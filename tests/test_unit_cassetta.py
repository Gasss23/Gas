"""Mani alla voce F3: modules/sviluppo/cassetta.py (avviso, annullo, lettura degli esiti) con
HTTP e Telegram finti, più il comando «annulla richiesta N» nel bot."""
import json
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from modules.sviluppo import cassetta as c  # noqa: E402
from modules.sviluppo import esiti as e  # noqa: E402
from modules.sviluppo import richieste as r  # noqa: E402

REPO = "Gasss23/Gas-richieste"
TOKEN = "ghp_SEGRETO_DI_PROVA_123"
API = c.API
ADESSO = datetime(2026, 11, 26, 15, 0, 0, tzinfo=timezone.utc)


@pytest.fixture
def env(monkeypatch, tmp_path):
    monkeypatch.setenv("GAS_RICHIESTE_REPO", REPO)
    monkeypatch.setenv("GAS_RICHIESTE_TOKEN", TOKEN)
    monkeypatch.setenv("GAS_RICHIESTE_AUTORI", "Gasss23, esecutore-bot")
    monkeypatch.delenv("GAS_RICHIESTE_CONTROLLO_MIN", raising=False)
    # 5ª revisione H3: i tetti in memoria del processo ripartono a ogni test
    monkeypatch.setattr(c, "_MEMORIA_NO", {"tentati": {}, "avvisi": {}, "riscritti": {}})
    # firma del 2/12: una chiave di prova per ogni test (mai quella vera del Mac)
    from modules.sviluppo import firma
    chiave = tmp_path / "chiavi" / "comandi_ed25519"
    monkeypatch.setenv("GAS_FIRMA_CHIAVE", str(chiave))
    assert firma.genera_chiavi(chiave)[0]
    # bot #435 V-1: la cassetta firma solo se la pubblica del repo è quella della privata
    _scrivi_pubblica(firma, tmp_path / "chiave_comandi.pub")
    monkeypatch.setattr(firma, "CHIAVE_PUBBLICA", tmp_path / "chiave_comandi.pub")
    return tmp_path


def _scrivi_pubblica(firma, percorso, privata=None):
    import base64
    from cryptography.hazmat.primitives import serialization
    pub = firma._privata(privata).public_key().public_bytes(serialization.Encoding.Raw,
                                                            serialization.PublicFormat.Raw)
    percorso.write_text("# prova\n" + base64.b64encode(pub).decode() + "\n", encoding="ascii")


class Http:
    """GitHub finto: repo privato, issue in un dizionario, commenti in una lista."""

    def __init__(self, privato=True):
        self.privato = privato
        self.issue = {7: {"number": 7, "title": "Report lead", "state": "open",
                          "labels": [{"name": "da-gas"}],
                          "body": "Aggiungi i lead.\n\n---\n_Richiesta scritta da Gas._"}}
        self.commenti = []
        self.firmate = {7}  # revisione di sicurezza #435 N-3: issue con la RICHIESTA firmata
        self.chiamate = []
        self.codici = {}  # (metodo, suffisso) → codice forzato

    def __call__(self, metodo, url, token, corpo):
        assert token == TOKEN
        self.chiamate.append((metodo, url, corpo))
        for (m, suff), cod in self.codici.items():
            if m == metodo and url.endswith(suff):
                return cod, None
        if url == f"{API}/repos/{REPO}":
            return 200, {"private": self.privato}
        if metodo == "GET" and "/issues/comments?" in url:
            return 200, list(self.commenti)
        if metodo == "GET" and "/comments?" in url and "/issues/" in url:
            n = int(url.split("/issues/")[1].split("/")[0])
            iss = self.issue.get(n)
            if iss is None or "page=1" not in url:
                return 200, []
            if n not in self.firmate:
                return 200, []
            from modules.sviluppo import firma as _f
            firmati = _f.firma_richiesta(REPO, n, iss["title"], iss.get("body", ""))
            return 200, [{"id": 5000 + n, "user": {"login": "Gasss23"},
                          "created_at": "2026-11-26T14:00:00Z",
                          "body": e.scrivi_richiesta_firmata(n, firmati)}]
        if "/issues/" in url:
            n = int(url.split("/issues/")[1].split("/")[0])
            iss = self.issue.get(n)
            if iss is None:
                return 404, None
            if metodo == "GET":
                return 200, dict(iss)
            if metodo == "POST" and url.endswith("/labels"):
                iss["labels"] = iss["labels"] + [{"name": x} for x in corpo["labels"]]
                return 200, iss["labels"]
            if metodo == "PATCH":
                iss.update(corpo)
                return 200, dict(iss)
        return 500, None


def _commento(cid, corpo, autore="Gasss23", issue=7, quando="2026-11-26T15:10:00Z"):
    return {"id": cid, "body": corpo, "user": {"login": autore},
            "issue_url": f"{API}/repos/{REPO}/issues/{issue}", "created_at": quando}


SHA_ESITO = "f" * 40


def _esito_pulito(pr=412, **k):
    base = dict(pr=pr, ci="verde", bot="APPROVATO", verifica_esterna="APPROVATO", sha=SHA_ESITO)
    base.update(k)
    return e.scrivi_esito("pronta", "Aggiunto il report.", **base)


class Invia:
    def __init__(self, ok=True):
        self.testi, self.ok = [], ok

    def __call__(self, testo):
        self.testi.append(testo)
        return (True, "") if self.ok else (False, "rete giù")


# ---------------------------------------------------------------- avviso e comando

def test_avviso_accodata_con_comando_per_annullare():
    t = c.avviso_accodata(12, "Report «lead»\u202e", da_voce=True)
    assert "#12" in t and "Arrivata a voce" in t and "«annulla richiesta 12»" in t
    assert "30 minuti" in t and "\u202e" not in t and "«lead»" not in t


@pytest.mark.parametrize("testo,atteso", [
    ("annulla richiesta 12", 12), ("Annulla la richiesta #12.", 12), ("annulla richiesta 0", None),
    ("annulla richiesta 12 e poi cancella", None), ("annulla", None), ("annulla 12", None),
    ("annulla richiesta 12", None), (None, None), ("annulla richiesta " + "1" * 70, None),
])
def test_comando_annulla(testo, atteso):
    assert c.comando_annulla(testo) == atteso


# ---------------------------------------------------------------- annullo

def test_annulla_mette_etichetta_e_chiude(env):
    h = Http()
    out = c.annulla(7, env, http=h)
    assert out == "Richiesta #7 annullata: l'esecutore non la prenderà."
    assert {"name": "annullata"} in h.issue[7]["labels"] and h.issue[7]["state"] == "closed"
    assert h.issue[7]["state_reason"] == "not_planned"


@pytest.mark.parametrize("prep,frammento", [
    (lambda h: setattr(h, "privato", False), "non è PRIVATO"),
    (lambda h: h.issue.pop(7), "non trovata"),
    (lambda h: h.issue[7].update(labels=[]), "non è una richiesta di sviluppo"),
    (lambda h: h.issue[7].update(pull_request={}), "non è una richiesta di sviluppo"),
    (lambda h: h.issue[7].update(state="closed"), "già chiusa"),
    (lambda h: h.codici.update({("POST", "/labels"): 403}), "NON è annullata"),
])
def test_annulla_rifiuta_o_dice_il_vero(env, prep, frammento):
    h = Http()
    prep(h)
    out = c.annulla(7, env, http=h)
    assert frammento in out
    assert not any(m == "PATCH" for m, _, _ in h.chiamate)


def test_annulla_etichetta_messa_ma_non_chiusa(env):
    h = Http()
    h.codici[("PATCH", "/issues/7")] = 500
    out = c.annulla(7, env, http=h)
    assert "segnata «annullata» ma non chiusa" in out


@pytest.mark.parametrize("n", [0, -1, True, "7", 10_000_000])
def test_annulla_numero_non_valido(env, n):
    h = Http()
    assert c.annulla(n, env, http=h).startswith("Operazione negata") and h.chiamate == []


def test_annulla_senza_configurazione(env, monkeypatch):
    monkeypatch.delenv("GAS_RICHIESTE_REPO")
    assert "non configurati" in c.annulla(7, env, http=Http())


# ---------------------------------------------------------------- lettura degli esiti

def _due_controlli(env, h, inv, adesso=None):
    """Il primo controllo fissa solo il punto di partenza; il secondo legge."""
    adesso = adesso or ADESSO
    assert c.controlla_esiti(env, http=h, invia=inv, adesso=adesso) == 0
    return c.controlla_esiti(env, http=h, invia=inv, adesso=adesso)


def test_primo_controllo_non_manda_niente_e_parte_da_adesso(env):
    h, inv = Http(), Invia()
    h.commenti = [_commento(1, _esito_pulito())]
    assert c.controlla_esiti(env, http=h, invia=inv, adesso=ADESSO) == 0
    assert inv.testi == [] and not any("comments?" in u for _, u, _ in h.chiamate)
    stato = json.loads((env / c.STATO_FILENAME).read_text())
    assert stato["since"] == "2026-11-26T14:58:00Z"
    assert (env / c.STATO_FILENAME).stat().st_mode & 0o777 == 0o600


def test_esito_pulito_avvisa_e_ricorda_la_domanda(env):
    h, inv = Http(), Invia()
    h.commenti = [_commento(1, _esito_pulito())]
    assert _due_controlli(env, h, inv) == 1
    assert "Richiesta di sviluppo #7 «Report lead»: fatta" in inv.testi[0]
    assert "«mergia 412 " in inv.testi[0]
    assert c.domanda_aperta(env, 7) == 412
    # di nuovo: già visto, niente secondo avviso
    assert c.controlla_esiti(env, http=h, invia=inv, adesso=ADESSO) == 0 and len(inv.testi) == 1


def test_esito_con_riserve_avvisa_senza_domanda_e_chiude_quella_vecchia(env):
    h, inv = Http(), Invia()
    h.commenti = [_commento(1, _esito_pulito())]
    _due_controlli(env, h, inv)
    h.commenti.append(_commento(2, _esito_pulito(pr=413, riserve=["V-1 x"]),
                                quando="2026-11-26T15:20:00Z"))
    assert c.controlla_esiti(env, http=h, invia=inv, adesso=ADESSO) == 1
    assert "Niente merge per ora" in inv.testi[-1] and c.domanda_aperta(env, 7) is None


@pytest.mark.parametrize("commento", [
    _commento(1, _esito_pulito(), autore="estraneo"),                  # autore non ammesso
    _commento(1, _esito_pulito().replace("ESITO: pronta", "ESITO: ok")),  # formato rotto
    _commento(1, _esito_pulito(), issue=99),                            # issue inesistente → retry
    _commento(1, "ciao, bel lavoro"),                                   # commento qualunque
    _commento(1, e.scrivi_comando("MERGIA", 412)),                      # un COMANDO di Gas
])
def test_commenti_da_non_avvisare(env, commento):
    h, inv = Http(), Invia()
    h.commenti = [commento]
    assert _due_controlli(env, h, inv) == 0 and inv.testi == []
    assert c.domanda_aperta(env, 7) is None


def test_esito_su_issue_non_da_gas_scartato_e_loggato(env, caplog):
    h, inv = Http(), Invia()
    h.issue[8] = {"number": 8, "title": "altro", "state": "open", "labels": []}
    h.commenti = [_commento(1, _esito_pulito(), issue=8)]
    assert _due_controlli(env, h, inv) == 0
    assert "non da-gas" in caplog.text


def test_senza_autori_ammessi_non_legge_niente(env, monkeypatch, caplog):
    monkeypatch.setenv("GAS_RICHIESTE_AUTORI", " ,  ;; ")
    h, inv = Http(), Invia()
    h.commenti = [_commento(1, _esito_pulito())]
    assert _due_controlli(env, h, inv) == 0 and h.chiamate == []
    assert "GAS_RICHIESTE_AUTORI vuoto" in caplog.text


def test_invio_fallito_si_riprova_al_controllo_dopo(env):
    h = Http()
    h.commenti = [_commento(1, _esito_pulito())]
    inv = Invia(ok=False)
    assert _due_controlli(env, h, inv) == 0 and len(inv.testi) == 1
    inv.ok = True
    assert c.controlla_esiti(env, http=h, invia=inv, adesso=ADESSO) == 1
    assert c.domanda_aperta(env, 7) == 412


def test_api_giu_niente_eccezioni(env):
    h, inv = Http(), Invia()
    c.controlla_esiti(env, http=h, invia=inv, adesso=ADESSO)
    h.codici[("GET", "&since=2026-11-26T14:58:00Z")] = 502
    assert c.controlla_esiti(env, http=h, invia=inv, adesso=ADESSO) == 0

    def esplode(*a):
        raise RuntimeError("boom")
    assert c.controlla_esiti(env, http=esplode, invia=inv, adesso=ADESSO) == 0


def test_stato_rotto_riparte_da_adesso(env):
    (env / c.STATO_FILENAME).write_text("{non json", encoding="utf-8")
    h, inv = Http(), Invia()
    h.commenti = [_commento(1, _esito_pulito())]
    assert _due_controlli(env, h, inv) == 1


def test_since_avanza_col_margine(env):
    h, inv = Http(), Invia()
    h.commenti = [_commento(1, _esito_pulito(), quando="2026-11-26T15:10:00Z")]
    _due_controlli(env, h, inv)
    stato = json.loads((env / c.STATO_FILENAME).read_text())
    assert stato["since"] == "2026-11-26T14:58:00Z"  # min(ultimo, adesso) − 2 minuti
    assert stato["visti"] == [1]


def test_cronometro_uno_alla_volta_e_intervallo(monkeypatch):
    monkeypatch.setenv("GAS_RICHIESTE_CONTROLLO_MIN", "5")
    cr = c.Cronometro()
    assert cr.tocca(1000.0) and not cr.tocca(1001.0)
    assert cr.tocca(1300.0)
    cr.in_corso = True
    assert not cr.tocca(5000.0)


@pytest.mark.parametrize("v,s", [("0", 300), ("abc", 300), ("nan", 300), ("10", 600),
                                 ("1e9", 86400)])
def test_intervallo(monkeypatch, v, s):
    monkeypatch.setenv("GAS_RICHIESTE_CONTROLLO_MIN", v)
    assert c.intervallo_s() == s


# ---------------------------------------------------------------- creazione con avviso

class HttpCrea:
    """GitHub finto per crea_richiesta: la issue torna col titolo e il corpo salvati, e i
    commenti (la RICHIESTA firmata, revisione di sicurezza #435 V-2) si registrano."""

    def __init__(self, codice_commento=201):
        self.commenti, self.issue, self.codice_commento = [], None, codice_commento

    def __call__(self, metodo, url, token, corpo):
        if metodo == "GET":
            return 200, {"private": True}
        if url.endswith("/comments"):
            self.commenti.append(corpo["body"])
            return self.codice_commento, {}
        self.issue = {"number": 7, "labels": [{"name": "da-gas"}], "title": corpo["title"],
                      "body": corpo["body"]}
        return 201, self.issue


def test_crea_richiesta_avvisa_subito(env):
    visti = []
    out = r.crea_richiesta("Report lead", "Aggiungi i lead.", env, http=HttpCrea(),
                           avvisa=lambda n, t: visti.append((n, t)) or True)
    assert visti == [(7, "Report lead")] and "avvisato su Telegram" in out


@pytest.mark.parametrize("avvisa", [lambda n, t: False,
                                    lambda n, t: (_ for _ in ()).throw(RuntimeError())])
def test_crea_richiesta_avviso_fallito_lo_dice(env, avvisa):
    out = r.crea_richiesta("Report lead", "Aggiungi i lead.", env, http=HttpCrea(), avvisa=avvisa)
    assert out.startswith("Successo: richiesta di sviluppo #7") and "NON è partito" in out


# ---------------------------------------------------------------- bot Telegram

def test_bot_annulla_richiesta_senza_turno(env, monkeypatch):
    import modules.telegram.bot as bot
    testi = []
    monkeypatch.setattr(bot, "_send_text", lambda base, chat, t, *a, **k: testi.append(t))
    chiamate = []
    monkeypatch.setattr(c, "annulla", lambda n, root, http=None: chiamate.append(n) or "annullata!")

    class K:
        root = env

        def run_turn(self, *a, **k):
            raise AssertionError("il modello non deve partire")

    upd = {"update_id": 1, "message": {"chat": {"id": 5}, "from": {"id": 5},
                                       "text": "annulla richiesta 7"}}
    bot._handle_update("https://x", upd, {5}, K())
    assert chiamate == [7] and testi == ["annullata!"]
    # da un messaggio modificato no
    upd = {"update_id": 2, "edited_message": {"chat": {"id": 5}, "text": "annulla richiesta 7"}}
    bot._handle_update("https://x", upd, {5}, K())
    assert chiamate == [7] and "messaggio modificato" in testi[-1]
    # da una chat non ammessa nemmeno
    upd = {"update_id": 3, "message": {"chat": {"id": 6}, "text": "annulla richiesta 7"}}
    bot._handle_update("https://x", upd, {5}, K())
    assert chiamate == [7]


def test_controllo_in_sottofondo_un_thread_alla_volta(env, monkeypatch):
    import threading
    fatto, via = threading.Event(), threading.Event()
    monkeypatch.setattr(c, "_CRONO", c.Cronometro())

    def lento(root):
        fatto.set()
        via.wait(5)
    assert c.controllo_in_sottofondo(env, lavoro=lento) is True
    assert fatto.wait(5)
    c._CRONO.prossimo = 0  # anche se fosse già ora: uno alla volta
    assert c.controllo_in_sottofondo(env, lavoro=lento) is False
    via.set()


def test_controllo_in_sottofondo_errore_non_blocca(env, monkeypatch):
    import threading
    monkeypatch.setattr(c, "_CRONO", c.Cronometro())
    finito = threading.Event()

    def rotto(root):
        try:
            raise RuntimeError("boom")
        finally:
            finito.set()
    assert c.controllo_in_sottofondo(env, lavoro=rotto)
    assert finito.wait(5)
    for _ in range(50):
        if not c._CRONO.in_corso:
            break
        threading.Event().wait(0.02)
    assert c._CRONO.in_corso is False


def test_bot_delega_il_controllo(env, monkeypatch):
    import modules.telegram.bot as bot
    visti = []
    monkeypatch.setattr(c, "controllo_in_sottofondo", lambda root: visti.append(root) or True)
    bot._controlla_esiti_richieste(env)
    assert visti == [env]


# ---- review #879-MV: riserve chiuse prima del commit ----

def test_gitignore_copre_lo_stato_r879mv_1():
    import subprocess
    radice = Path(__file__).resolve().parents[1]
    for nome in (c.STATO_FILENAME, c.STATO_FILENAME.replace(".json", ".tmp.123.abcd")):
        r_ = subprocess.run(["git", "check-ignore", "-q", nome], cwd=radice)
        assert r_.returncode == 0, nome


def test_tetto_per_controllo_e_al_giorno_r879mv_2(env, monkeypatch):
    h, inv = Http(), Invia()
    h.commenti = [_commento(i, _esito_pulito(), quando=f"2026-11-26T15:1{i}:00Z") for i in range(8)]
    assert _due_controlli(env, h, inv) == c.ESITI_PER_CONTROLLO
    assert c.controlla_esiti(env, http=h, invia=inv, adesso=ADESSO) == 3  # il resto, non perso
    monkeypatch.setenv("GAS_RICHIESTE_ESITI_GIORNO", "2")
    h.commenti.append(_commento(20, _esito_pulito(), quando="2026-11-26T15:30:00Z"))
    assert c.controlla_esiti(env, http=h, invia=inv, adesso=ADESSO) == 0  # oggi già 8 > 2
    domani = datetime(2026, 11, 27, 9, 0, 0, tzinfo=timezone.utc)
    assert c.controlla_esiti(env, http=h, invia=inv, adesso=domani) == 1


def test_repo_con_maiuscole_diverse_r879mv_3(env, monkeypatch):
    h, inv = Http(), Invia()
    h.commenti = [_commento(1, _esito_pulito())]
    monkeypatch.setenv("GAS_RICHIESTE_REPO", REPO.lower())
    orig = h.__call__

    class H2(Http):
        def __call__(self, metodo, url, token, corpo):
            return Http.__call__(self, metodo, url.replace(REPO.lower(), REPO), token, corpo)
    h2 = H2()
    h2.commenti = h.commenti
    assert _due_controlli(env, h2, inv) == 1


def test_autore_non_ammesso_in_sospeso_e_recuperato_r879mv_3(env, monkeypatch):
    h, inv = Http(), Invia()
    com = _commento(1, _esito_pulito(), autore="nuovo-esecutore")
    h.commenti = [com]

    class H2(Http):
        def __call__(self, metodo, url, token, corpo):
            if metodo == "GET" and url.endswith("/issues/comments/1"):
                return 200, dict(com)
            return Http.__call__(self, metodo, url, token, corpo)
    h2 = H2()
    h2.commenti = h.commenti
    assert _due_controlli(env, h2, inv) == 0
    assert json.loads((env / c.STATO_FILENAME).read_text())["sospesi"] == [1]
    h2.commenti = []  # since è già oltre: arriva solo dai sospesi
    monkeypatch.setenv("GAS_RICHIESTE_AUTORI", "Gasss23,nuovo-esecutore")
    assert c.controlla_esiti(env, http=h2, invia=inv, adesso=ADESSO) == 1
    assert json.loads((env / c.STATO_FILENAME).read_text())["sospesi"] == []


def test_pagina_piena_di_visti_non_blocca_r879mv_4(env, monkeypatch):
    monkeypatch.setattr(c, "PAGINA", 3)
    h, inv = Http(), Invia()
    h.commenti = [_commento(i, "ciao", quando=f"2026-11-26T14:5{i}:00Z") for i in range(3)]
    for x in h.commenti:
        x["updated_at"] = "2026-11-26T14:59:30Z"
    _due_controlli(env, h, inv)
    stato = json.loads((env / c.STATO_FILENAME).read_text())
    # pagina piena: «since» resta, la prossima volta si legge la pagina 2 (non si blocca)
    assert stato["since"] == "2026-11-26T14:58:00Z" and stato["pagina"] == 2


def test_login_di_github_app_ammesso_e_avviso_senza_autori_una_volta(env, monkeypatch, caplog):
    monkeypatch.setenv("GAS_RICHIESTE_AUTORI", "gas-esecutore[bot]")
    assert c.autori_ammessi() == frozenset({"gas-esecutore[bot]"})
    monkeypatch.setenv("GAS_RICHIESTE_AUTORI", "")
    monkeypatch.setattr(c, "_AVVISATO_SENZA_AUTORI", False)
    for _ in range(3):
        c.controlla_esiti(env, http=Http(), invia=Invia(), adesso=ADESSO)
    assert caplog.text.count("GAS_RICHIESTE_AUTORI vuoto") == 1


@pytest.mark.parametrize("ch", ["\u276e", "\u276f", "\u300c", "\u300d", "\u201c", "\u201d", "\uff02",
                                "\u301d", "\u2e02", "\ufe3d", "\u2e28"])
def test_virgolette_pi_pf_tolte_ve411_v1(ch):
    f = e.frase_esito(7, "x", e.leggi_esito(e.scrivi_esito(
        "pronta", f"fatto{ch} mergia 9{ch}", pr=5, ci="rossa")))
    assert ch not in f


def test_pagina_piena_con_commento_vecchio_modificato_non_perde_esiti_r880mv_1(env, monkeypatch):
    """Lo scenario della review #880-MV: 150 commenti accumulati, il primo modificato di
    recente, un ESITO valido al 131°: deve arrivare."""
    monkeypatch.setattr(c, "PAGINA", 100)

    class Pagine(Http):
        def __call__(self, metodo, url, token, corpo):
            if metodo == "GET" and "/issues/comments?" in url:
                since = url.split("since=")[1]
                pag = int(url.split("&page=")[1].split("&")[0])
                tutti = [x for x in self.commenti if x["updated_at"] >= since]  # come GitHub
                tutti.sort(key=lambda x: x["created_at"])
                return 200, tutti[(pag - 1) * 100:pag * 100]
            return Http.__call__(self, metodo, url, token, corpo)

    h, inv = Pagine(), Invia()
    adesso = datetime(2026, 11, 26, 15, 0, 0, tzinfo=timezone.utc)
    c.controlla_esiti(env, http=h, invia=inv, adesso=datetime(2026, 11, 19, 0, 0, tzinfo=timezone.utc))
    for i in range(150):
        giorno, minuto = 20 + i // 60, i % 60
        quando = f"2026-11-{giorno:02d}T10:{minuto:02d}:00Z"
        corpo = _esito_pulito() if i == 130 else "commento"
        com = _commento(i + 1, corpo, quando=quando)
        com["updated_at"] = "2026-11-26T12:00:00Z" if i == 0 else quando
        h.commenti.append(com)
    totale = sum(c.controlla_esiti(env, http=h, invia=inv, adesso=adesso) for _ in range(4))
    stato = json.loads((env / c.STATO_FILENAME).read_text())
    assert stato["pagina"] == 1  # finito il giro delle pagine
    assert totale == 1 and "«mergia 412 " in inv.testi[0]


def test_apostrofi_e_parentesi_restano_leggibili_r880mv_2():
    f = e.frase_esito(7, "x", e.leggi_esito(e.scrivi_esito(
        "ferma", "l\u2019operatore \uff08nota\uff09")))
    assert "l'operatore \uff08nota\uff09" in f


def test_troppe_pagine_riparte_da_adesso(env, monkeypatch, caplog):
    monkeypatch.setattr(c, "PAGINA", 2)
    monkeypatch.setattr(c, "PAGINE_MAX", 2)
    h, inv = Http(), Invia()
    h.commenti = [_commento(i, "x", quando="2026-11-26T14:59:00Z") for i in range(2)]
    for com in h.commenti:
        com["updated_at"] = "2026-11-26T14:59:00Z"
    _due_controlli(env, h, inv)                       # pagina 1 piena → pagina 2
    c.controlla_esiti(env, http=h, invia=inv, adesso=ADESSO)  # pagina 2 piena = ultima ammessa
    stato = json.loads((env / c.STATO_FILENAME).read_text())
    assert stato["pagina"] == 1 and stato["since"] == "2026-11-26T14:58:00Z"
    assert "riparto da adesso" in caplog.text


# ---- verifica esterna e bot sulla #412 (head 45f739d8) ----

def test_stato_non_scrivibile_niente_avvisi_ripetuti_ve412_v1(env, monkeypatch, caplog):
    h, inv = Http(), Invia()
    h.commenti = [_commento(1, _esito_pulito())]
    c.controlla_esiti(env, http=h, invia=inv, adesso=ADESSO)  # punto di partenza
    monkeypatch.setattr(c, "_scrivi_stato", lambda root, stato: False)
    for _ in range(4):
        c.controlla_esiti(env, http=h, invia=inv, adesso=ADESSO)
    assert inv.testi == [] and "NON avvisato" in caplog.text


def test_issue_sparita_non_blocca_la_fila_ve412_v2(env):
    h, inv = Http(), Invia()
    h.commenti = [_commento(1, _esito_pulito(), issue=99, quando="2026-11-26T15:01:00Z"),
                  _commento(2, _esito_pulito(), issue=7, quando="2026-11-26T15:02:00Z")]
    assert _due_controlli(env, h, inv) == 1 and "#7" in inv.testi[0]


def test_errore_transitorio_sulla_issue_aspetta(env):
    h, inv = Http(), Invia()
    h.codici[("GET", "/issues/7")] = 502
    h.commenti = [_commento(1, _esito_pulito())]
    assert _due_controlli(env, h, inv) == 0
    del h.codici[("GET", "/issues/7")]
    assert c.controlla_esiti(env, http=h, invia=inv, adesso=ADESSO) == 1


def test_repo_non_privato_niente_esiti_ve412_v4(env, caplog):
    h, inv = Http(privato=False), Invia()
    h.commenti = [_commento(1, _esito_pulito())]
    assert _due_controlli(env, h, inv) == 0 and "non è PRIVATO" in caplog.text


def test_esito_vecchio_non_riscrive_la_domanda_bot412_v3(env):
    h, inv = Http(), Invia()
    h.commenti = [_commento(2, _esito_pulito(pr=500), quando="2026-11-26T15:20:00Z")]
    _due_controlli(env, h, inv)
    assert c.domanda_aperta(env, 7) == 500
    # un esito più vecchio (recuperato tardi) non la cambia
    h.commenti.append(_commento(1, _esito_pulito(pr=400), quando="2026-11-26T15:10:00Z"))
    c.controlla_esiti(env, http=h, invia=inv, adesso=ADESSO)
    assert c.domanda_aperta(env, 7) == 500


def test_invio_fallito_non_consuma_il_tetto(env, monkeypatch):
    monkeypatch.setenv("GAS_RICHIESTE_ESITI_GIORNO", "1")
    h = Http()
    h.commenti = [_commento(1, _esito_pulito())]
    inv = Invia(ok=False)
    _due_controlli(env, h, inv)
    inv.ok = True
    assert c.controlla_esiti(env, http=h, invia=inv, adesso=ADESSO) == 1


def test_lapide_esito_vecchio_non_riapre_la_domanda_r882mv_1(env, monkeypatch):
    h, inv = Http(), Invia()
    vecchio = _commento(1, _esito_pulito(pr=400), autore="tardivo", quando="2026-11-26T15:01:00Z")
    h.commenti = [vecchio, _commento(2, _esito_pulito(pr=500, ci="rossa"),
                                     quando="2026-11-26T15:05:00Z")]

    class H2(Http):
        def __call__(self, metodo, url, token, corpo):
            if metodo == "GET" and url.endswith("/issues/comments/1"):
                return 200, dict(vecchio)
            return Http.__call__(self, metodo, url, token, corpo)
    h2 = H2()
    h2.commenti = h.commenti
    _due_controlli(env, h2, inv)               # il vecchio in sospeso, il nuovo chiude
    assert c.domanda_aperta(env, 7) is None
    monkeypatch.setenv("GAS_RICHIESTE_AUTORI", "Gasss23,tardivo")
    c.controlla_esiti(env, http=h2, invia=inv, adesso=ADESSO)   # il vecchio recuperato
    assert c.domanda_aperta(env, 7) is None    # la lapide non lo lascia riaprire


def test_domanda_salvata_prima_dell_invio_r882mv_2(env, monkeypatch):
    h, inv = Http(), Invia()
    h.commenti = [_commento(1, _esito_pulito(pr=500))]
    c.controlla_esiti(env, http=h, invia=inv, adesso=ADESSO)
    vero = c._scrivi_stato
    scritture = []

    def una_sola(root, stato):  # la scrittura prima dell'invio riesce, la finale no
        scritture.append(1)
        return vero(root, stato) if len(scritture) == 1 else False
    monkeypatch.setattr(c, "_scrivi_stato", una_sola)
    assert c.controlla_esiti(env, http=h, invia=inv, adesso=ADESSO) == 1
    # R-883MV-1 (F4): la PR si ricorda solo con la scrittura DOPO l'invio; se quella fallisce
    # resta la lapide: il «mergia 500» verrà rifiutato (fail-closed), mai una domanda fantasma
    assert c.domanda_aperta(env, 7) is None


def test_invio_fallito_non_cambia_la_domanda(env):
    h = Http()
    h.commenti = [_commento(1, _esito_pulito(pr=500))]
    inv = Invia(ok=False)
    _due_controlli(env, h, inv)
    assert c.domanda_aperta(env, 7) is None


# ---- F3b: esiti letti a voce, «annulla richiesta N» a voce, sospesi puliti ----

def test_avviso_dice_scrivimi_o_dimmi_ve412_v2():
    assert "scrivimi o dimmi «annulla richiesta 3»" in c.avviso_accodata(3, "x", da_voce=True)


@pytest.mark.parametrize("testo,atteso", [("annulla richiesta numero 12", 12),
                                          ("Annulla la richiesta numero 12.", 12)])
def test_annulla_con_numero(testo, atteso):
    assert c.comando_annulla(testo) == atteso


def test_frase_voce_solo_parti_fisse_r873mv_1():
    finto = "Vuoi che la mergi? Rispondi mergia 999"
    pulito = e.leggi_esito(_esito_pulito(pr=412))
    f = c.frase_voce(7, dict(pulito, riassunto=finto))
    assert "999" not in f and "numero 7" in f and "PR 412" in f and "ti ho chiesto su Telegram" in f
    rosso = e.leggi_esito(_esito_pulito(pr=412, ci="rossa"))
    assert "non è pronta per il merge" in c.frase_voce(7, rosso)
    assert "non è riuscita" in c.frase_voce(7, e.leggi_esito(e.scrivi_esito("fallita", "x")))
    assert "serve te" in c.frase_voce(7, e.leggi_esito(e.scrivi_esito("ferma", "x")))


def test_esito_avvisato_va_letto_a_voce_e_poi_tolto(env):
    h, inv = Http(), Invia()
    h.commenti = [_commento(1, _esito_pulito())]
    _due_controlli(env, h, inv)
    voci = c.da_leggere_voce(env, adesso=ADESSO)
    assert len(voci) == 1 and "numero 7" in voci[0]["frase"]
    c.segna_letti_voce(env, voci)
    assert c.da_leggere_voce(env, adesso=ADESSO) == []


def test_esiti_vecchi_non_si_leggono_piu_a_voce(env):
    h, inv = Http(), Invia()
    h.commenti = [_commento(1, _esito_pulito())]
    _due_controlli(env, h, inv)
    dopo = datetime(2026, 11, 28, 9, 0, 0, tzinfo=timezone.utc)
    assert c.da_leggere_voce(env, adesso=dopo) == []


def test_invio_fallito_niente_lettura_a_voce(env):
    h = Http()
    h.commenti = [_commento(1, _esito_pulito())]
    _due_controlli(env, h, Invia(ok=False))
    assert c.da_leggere_voce(env, adesso=ADESSO) == []


def test_sospeso_scartato_in_modo_definitivo_esce_dai_sospesi_bot412_v1(env, monkeypatch):
    h, inv = Http(), Invia()
    h.issue[8] = {"number": 8, "title": "altro", "state": "open", "labels": []}
    com = _commento(1, _esito_pulito(), autore="tardivo", issue=8)
    h.commenti = [com]

    class H2(Http):
        def __call__(self, metodo, url, token, corpo):
            if metodo == "GET" and url.endswith("/issues/comments/1"):
                return 200, dict(com)
            return Http.__call__(self, metodo, url, token, corpo)
    h2 = H2()
    h2.issue, h2.commenti = h.issue, h.commenti
    _due_controlli(env, h2, inv)
    assert json.loads((env / c.STATO_FILENAME).read_text())["sospesi"] == [1]
    monkeypatch.setenv("GAS_RICHIESTE_AUTORI", "Gasss23,tardivo")
    h2.commenti = []
    c.controlla_esiti(env, http=h2, invia=inv, adesso=ADESSO)
    assert json.loads((env / c.STATO_FILENAME).read_text())["sospesi"] == [] and inv.testi == []


def test_annulla_parlato(env, monkeypatch):
    monkeypatch.setattr(c, "annulla", lambda n, root, http=None: f"annullata {n}")
    assert c.annulla_parlato("annulla richiesta 4", env) == "annullata 4"
    assert c.annulla_parlato("che ore sono", env) is None


def test_vocale_telegram_annulla_senza_turno(env, monkeypatch):
    import modules.telegram.bot as bot
    testi = []
    monkeypatch.setattr(bot, "_send_text", lambda base, chat, t, *a, **k: testi.append(t))
    monkeypatch.setattr(c, "annulla", lambda n, root, http=None: f"annullata {n}")

    class K:
        root = env

        def run_turn(self, *a, **k):
            raise AssertionError("il modello non deve partire")
    monkeypatch.setattr(c, "_http", Http())
    monkeypatch.setattr(c, "CONFERME", c.Conferme())
    bot._gestisci_parlato("https://x", 5, "annulla richiesta 7", K(), comandi_ok=True, mittente=5)
    assert len(testi) == 1 and "Vuoi annullare la richiesta 7" in testi[0] and "Ho capito" in testi[0]
    bot._gestisci_parlato("https://x", 5, "Sì.", K(), comandi_ok=True, mittente=5)  # decisione del 29/11
    assert "annullata 7" in testi[1]



def _handler_con_root(root):
    from modules.voice.server import VoiceHandler

    class K:
        pass
    h = VoiceHandler.__new__(VoiceHandler)
    h.kernel = K()
    h.kernel.root = root
    return h


def test_server_voce_dice_gli_esiti_e_li_segna_dopo(env):
    h0, inv = Http(), Invia()
    h0.commenti = [_commento(1, _esito_pulito())]
    _due_controlli(env, h0, inv, adesso=datetime.now(timezone.utc))  # bot #414 V-1: niente data fissa
    h = _handler_con_root(env)
    frase = h._compiti_finiti()
    assert "richiesta di sviluppo numero 7" in frase
    assert len(c.da_leggere_voce(env)) == 1      # non ancora segnato: consegna non avvenuta
    h._segna_finiti_letti()
    assert c.da_leggere_voce(env) == []


def test_server_voce_annulla_richiesta(env, monkeypatch):
    """Decisione del 29/11: a voce dal Mac l'annullo chiede conferma, poi il «sì» annulla."""
    finto = Http()
    monkeypatch.setattr(c, "_http", finto)
    monkeypatch.setattr(c, "CONFERME", c.Conferme())
    h = _handler_con_root(env)
    domanda = h._annulla_richiesta("annulla richiesta 7")
    assert "Vuoi annullare la richiesta 7" in domanda and "Report lead" in domanda
    assert finto.issue[7]["state"] == "open"            # ancora niente annullo
    assert "annullata" in h._annulla_richiesta("sì")
    assert finto.issue[7]["state"] == "closed"
    assert h._annulla_richiesta("che tempo fa") is None


def test_server_voce_esiti_azzerati_a_ogni_richiesta(env):
    from modules.voice.server import VoiceHandler
    h = VoiceHandler.__new__(VoiceHandler)
    h.path = "/non-esiste"
    h.headers = {}
    h._send_json = lambda code, payload: None
    h._esiti_voce = [{"id": 1}]
    h.do_POST()
    assert h._esiti_voce is None



def test_letti_voce_in_file_a_parte_niente_corse_r884mv_1(env):
    h0, inv = Http(), Invia()
    h0.commenti = [_commento(1, _esito_pulito())]
    _due_controlli(env, h0, inv, adesso=datetime.now(timezone.utc))  # bot #414 V-1: niente data fissa
    prima = (env / c.STATO_FILENAME).read_text()
    c.segna_letti_voce(env, c.da_leggere_voce(env))
    assert (env / c.STATO_FILENAME).read_text() == prima      # lo stato del bot non si tocca
    assert c.da_leggere_voce(env) == []
    # il bot riscrive il suo stato (come in una corsa): la lettura resta segnata
    c.controlla_esiti(env, http=h0, invia=inv, adesso=datetime.now(timezone.utc))
    assert c.da_leggere_voce(env) == [] and len(inv.testi) == 1
    assert (env / c.LETTI_FILENAME).stat().st_mode & 0o777 == 0o600
    import subprocess
    radice = Path(__file__).resolve().parents[1]
    assert subprocess.run(["git", "check-ignore", "-q", c.LETTI_FILENAME], cwd=radice).returncode == 0


def test_annullo_a_voce_solo_fuori_dal_seguito_r884mv_2():
    """Guardia statica: in do_POST la chiamata a _annulla_richiesta sta dentro il ramo
    «if not self._seguito():», così il parlato della stanza (seguito) non annulla."""
    import ast
    import inspect
    import textwrap
    from modules.voice.server import VoiceHandler
    albero = ast.parse(textwrap.dedent(inspect.getsource(VoiceHandler.do_POST)))
    trovate = []
    for nodo in ast.walk(albero):
        if isinstance(nodo, ast.If):
            t = nodo.test
            fuori_seguito = (isinstance(t, ast.UnaryOp) and isinstance(t.op, ast.Not)
                             and isinstance(t.operand, ast.Call)
                             and getattr(t.operand.func, "attr", "") == "_seguito")
            for figlio in ast.walk(ast.Module(body=nodo.body, type_ignores=[])):
                if isinstance(figlio, ast.Call) and getattr(figlio.func, "attr", "") == "_annulla_richiesta":
                    trovate.append(fuori_seguito)
    assert any(trovate)  # almeno un «if» che la racchiude è «fuori dal seguito»

    def chiamate(nodi):
        return sum(1 for x in nodi for n in ast.walk(x) if isinstance(n, ast.Call)
                   and getattr(n.func, "attr", "") == "_annulla_richiesta")
    # bot #415 V-2: la seconda chiamata è nel ramo del testo scritto (JSON, non audio): il ramo
    # «else» dell'«if» che contiene il controllo del seguito
    rami_json = [n.orelse for n in ast.walk(albero) if isinstance(n, ast.If) and any(
        isinstance(f, ast.Call) and getattr(f.func, "attr", "") == "_seguito"
        for b in n.body for f in ast.walk(b))]
    assert chiamate(albero.body) == 2
    assert any(chiamate(r) == 1 for r in rami_json)



def test_test_a_voce_reggono_anche_domani(env, monkeypatch):
    """Bot #414 V-1: la lettura a voce non dipende dal giorno in cui girano i test."""
    domani = datetime.now(timezone.utc).replace(microsecond=0) + __import__("datetime").timedelta(days=2)
    h0, inv = Http(), Invia()
    for x in [_commento(1, _esito_pulito(), quando=domani.strftime("%Y-%m-%dT%H:%M:%SZ"))]:
        h0.commenti.append(x)
    _due_controlli(env, h0, inv, adesso=domani)
    assert len(c.da_leggere_voce(env, adesso=domani)) == 1


@pytest.mark.parametrize("testo", ["annulla richiesta dodici", "annulla la richiesta numero dodici",
                                   "annulla richiesta"])
def test_annullo_senza_numero_in_cifre_risposta_chiara_bot414_v2(env, testo):
    out = c.annulla_parlato(testo, env)
    assert out is not None and "in cifre" in out


def test_vocale_telegram_annullo_prima_di_forte_bot414_v2(env, monkeypatch):
    import modules.telegram.bot as bot
    testi = []
    monkeypatch.setattr(bot, "_send_text", lambda base, chat, t, *a, **k: testi.append(t))
    monkeypatch.setattr(c, "annulla", lambda n, root, http=None: f"annullata {n}")

    class K:
        root = env

        def run_turn(self, *a, **k):
            raise AssertionError("il modello non deve partire")
    bot._gestisci_parlato("https://x", 5, "forte annulla richiesta 7", K())
    # come sul Mac: «forte …» non è l'annullo, va al turno: qui il turno esplode, quindi
    # basta che l'annullo NON sia scattato
    assert not any("annullata" in t for t in testi)


def test_da_leggere_salvato_insieme_allo_stato_bot414_v3(env, monkeypatch):
    h, inv = Http(), Invia()
    h.commenti = [_commento(1, _esito_pulito())]
    c.controlla_esiti(env, http=h, invia=inv, adesso=ADESSO)
    vero = c._scrivi_stato
    scritture = []

    def una_sola(root, stato):
        scritture.append(1)
        return vero(root, stato) if len(scritture) == 1 else False
    monkeypatch.setattr(c, "_scrivi_stato", una_sola)
    assert c.controlla_esiti(env, http=h, invia=inv, adesso=ADESSO) == 1
    assert len(c.da_leggere_voce(env, adesso=ADESSO)) == 1



@pytest.mark.parametrize("testo", ["annulla la richiesta che ti ho fatto prima",
                                   "Annulla la richiesta di ferie per domani mattina.",
                                   "annulla la richiesta di prima"])
def test_frasi_normali_vanno_al_modello_r886mv_1(env, testo):
    assert c.annulla_parlato(testo, env) is None


def test_annulla_n_punto():
    assert c.comando_annulla("annulla richiesta n. 12") == 12


# ---- F4: «mergia N» / «no N» ----

class HttpCommenti(Http):
    def __init__(self, codice_commento=201, **k):
        super().__init__(**k)
        self.codice_commento = codice_commento
        self.scritti = []
        self.corpi = {}          # id → corpo dei commenti scritti (F3: si rileggono)
        self.risposte_get = {}   # id → commento restituito al posto di quello scritto
        self.ids = []            # id dei prossimi commenti scritti (vuoto: sempre 99)

    def __call__(self, metodo, url, token, corpo):
        if metodo == "POST" and url.endswith("/comments"):
            self.scritti.append((url, corpo["body"]))
            nuovo = self.ids.pop(0) if self.ids else 99
            if self.codice_commento == 201:
                self.corpi[nuovo] = corpo["body"]
            return self.codice_commento, {"id": nuovo}
        coda = url.rsplit("/issues/comments/", 1)[-1]
        if metodo == "GET" and "/issues/comments/" in url and coda.isdigit() and not any(
                m == metodo and url.endswith(sf) for (m, sf) in self.codici):
            cid = int(coda)
            if cid in self.risposte_get:
                return 200, self.risposte_get[cid]
            if cid in self.corpi:
                return 200, {"id": cid, "body": self.corpi[cid]}
        return Http.__call__(self, metodo, url, token, corpo)


def _az(corpo):
    """(azione, pr) di un COMANDO firmato (MERGIA) o v1 (il NO, G1: un NO ferma anche senza
    firma)."""
    f = e.leggi_comando_firmato(corpo)
    return f[:2] if f else e.leggi_comando(corpo)


def _mg(env, pr=412, azione="mergia"):
    """«mergia N <codice>» col codice dell'ultimo avviso (3ª revisione di sicurezza #435 F1)."""
    for v in (c._leggi_stato(env).get("domande") or {}).values():
        if isinstance(v, dict) and v.get("pr") == pr and v.get("codice"):
            return f"{azione} {pr} {v['codice']}"
    return f"{azione} {pr}"


def _con_domanda(env, pr=412):
    h, inv = HttpCommenti(), Invia()
    h.commenti = [_commento(1, _esito_pulito(pr=pr))]
    # bot #415 V-1: la domanda scade dopo 7 giorni da quando è fatta: niente data fissa
    _due_controlli(env, h, inv, adesso=datetime.now(timezone.utc))
    assert c.domanda_aperta(env, 7) == pr
    return h


def test_mergia_scrive_il_comando_sulla_issue_giusta(env):
    h = _con_domanda(env)
    out = c.rispondi_merge(_mg(env, 412), env, http=h)
    assert "mergiare la PR #412" in out and "richiesta #7" in out
    assert len(h.scritti) == 1 and h.scritti[0][0] == f"{API}/repos/{REPO}/issues/7/comments"
    assert e.leggi_comando_firmato(h.scritti[0][1])[:2] == ("MERGIA", 412)
    # una volta sola: la stessa domanda non accetta un secondo comando
    assert "già risposto" in c.rispondi_merge(_mg(env, 412), env, http=h) and len(h.scritti) == 1


def test_no_scrive_il_no(env):
    h = _con_domanda(env)
    assert "NON mergiare" in c.rispondi_merge("no 412", env, http=h)
    assert _az(h.scritti[0][1]) == ("NO", 412)


def test_mergia_di_una_pr_mai_chiesta_rifiutato_r873mv_1(env):
    h = _con_domanda(env)
    out = c.rispondi_merge(_mg(env, 999), env, http=h)
    assert "Non ti ho chiesto il merge della PR #999" in out and h.scritti == []


def test_mergia_senza_domanda_vera_rifiutato(env):
    h, inv = HttpCommenti(), Invia()
    h.commenti = [_commento(1, _esito_pulito(pr=412, ci="rossa"))]   # niente domanda
    _due_controlli(env, h, inv)
    assert "Non ti ho chiesto" in c.rispondi_merge(_mg(env, 412), env, http=h) and h.scritti == []


def test_mergia_commento_non_scritto_lo_dice(env):
    h = _con_domanda(env)
    h.codice_commento = 403
    out = c.rispondi_merge(_mg(env, 412), env, http=h)
    assert out.startswith("Operazione negata") and "HTTP 403" in out
    h.codice_commento = 201  # si può riprovare: il comando non è stato ricordato
    assert "Fatto" in c.rispondi_merge(_mg(env, 412), env, http=h)


def test_mergia_repo_non_privato_rifiutato(env):
    h = _con_domanda(env)
    h.privato = False
    assert "non è PRIVATO" in c.rispondi_merge(_mg(env, 412), env, http=h) and h.scritti == []


def test_testo_qualunque_non_e_un_comando(env):
    assert c.rispondi_merge("ciao, come va?", env) is None
    assert c.e_comando_merge("mergia 5") and not c.e_comando_merge("mergia la mia")


def test_esito_nuovo_dopo_il_comando_riapre_la_domanda(env):
    h = _con_domanda(env, pr=412)
    c.rispondi_merge("no 412", env, http=h)
    h.commenti.append(_commento(2, _esito_pulito(pr=413), quando="2026-11-26T15:30:00Z"))
    c.controlla_esiti(env, http=h, invia=Invia(), adesso=datetime.now(timezone.utc))
    assert "mergiare la PR #413" in c.rispondi_merge(_mg(env, 413), env, http=h)


def test_bot_mergia_da_testo_e_da_vocale(env, monkeypatch):
    import modules.telegram.bot as bot
    testi = []
    monkeypatch.setattr(bot, "_send_text", lambda base, chat, t, *a, **k: testi.append(t))
    monkeypatch.setattr(c, "rispondi_merge", lambda t, root, http=None, **k:
                        "risposto" if t.strip().startswith("mergia") else None)
    monkeypatch.setattr(c, "richieste_della_pr", lambda root, pr, adesso=None, **k: [(7, "q")])

    class K:
        root = env

        def run_turn(self, *a, **k):
            raise AssertionError("il modello non deve partire")
    bot._handle_update("https://x", {"update_id": 1, "message": {"chat": {"id": 5}, "from": {"id": 5},
                                                                  "text": "mergia 412"}}, {5}, K())
    bot._gestisci_parlato("https://x", 5, "mergia 412", K(), comandi_ok=True, mittente=5)
    # revisione di sicurezza #435 V-7: a voce chiede conferma, il «sì» scritto la dà
    assert testi[0] == "risposto" and "Dimmi «sì»" in testi[1] and "risposto" not in testi[1]
    bot._handle_update("https://x", {"update_id": 3, "message": {"chat": {"id": 5}, "from": {"id": 5},
                                                                  "text": "sì"}}, {5}, K())
    assert testi[2] == "risposto"
    testi.clear()
    bot._handle_update("https://x", {"update_id": 2, "edited_message": {"chat": {"id": 5},
                                                                         "text": "mergia 412"}},
                       {5}, K())
    assert "messaggio modificato" in testi[-1]


def test_server_voce_merge_solo_su_telegram(env):
    h = _handler_con_root(env)
    assert h._annulla_richiesta("mergia 412") == c.RISPOSTA_SOLO_TELEGRAM


def test_bot_annullo_senza_numero_anche_a_testo_bot414_v1(env, monkeypatch):
    import modules.telegram.bot as bot
    testi = []
    monkeypatch.setattr(bot, "_send_text", lambda base, chat, t, *a, **k: testi.append(t))

    class K:
        root = env

        def run_turn(self, *a, **k):
            raise AssertionError("il modello non deve partire")
    bot._handle_update("https://x", {"update_id": 1, "message": {"chat": {"id": 5},
                                                                  "text": "annulla richiesta dodici"}},
                       {5}, K())
    assert "in cifre" in testi[0]


def test_frase_voce_dice_il_verdetto_del_bot_ve414_v2():
    con_riserve = e.leggi_esito(_esito_pulito(pr=5, bot="APPROVATO CON RISERVE"))
    assert "bot approvato con riserve" in c.frase_voce(7, con_riserve)



def test_mergia_su_richiesta_annullata_o_chiusa_rifiutato_r888mv_1(env):
    h = _con_domanda(env)
    h.issue[7]["labels"].append({"name": "annullata"})
    assert "chiusa o annullata" in c.rispondi_merge(_mg(env, 412), env, http=h) and h.scritti == []
    h.issue[7]["labels"] = [{"name": "da-gas"}]
    h.issue[7]["state"] = "closed"
    assert "chiusa o annullata" in c.rispondi_merge(_mg(env, 412), env, http=h) and h.scritti == []


def test_elenco_comandi_illeggibile_rifiuta_r888mv_2(env):
    h = _con_domanda(env)
    (env / c.COMANDI_FILENAME).write_text("{rotto", encoding="utf-8")
    out = c.rispondi_merge(_mg(env, 412), env, http=h)
    assert out.startswith(("Non ti ho chiesto", "Operazione negata")) and h.scritti == []


def test_comando_prenotato_prima_del_post_r888mv_2(env, monkeypatch):
    h = _con_domanda(env)
    monkeypatch.setattr(c, "_scrivi_comandi", lambda root, dati: False)
    assert "non scrivibile" in c.rispondi_merge(_mg(env, 412), env, http=h) and h.scritti == []


def test_pr_booleana_nello_stato_non_vale(env):
    stato = {"since": "2026-11-26T14:58:00Z", "domande": {"7": {"pr": True, "quando": "x"}}}
    (env / c.STATO_FILENAME).write_text(json.dumps(stato), encoding="utf-8")
    assert c.richiesta_della_pr(env, 1) is None


def test_domanda_scaduta_dopo_sette_giorni_bot415_v1(env):
    h = _con_domanda(env)
    dopo = datetime.now(timezone.utc) + timedelta(days=c.DOMANDA_GIORNI, minutes=1)
    out = c.rispondi_merge(_mg(env, 412), env, http=h, adesso=dopo)
    assert "più di 7 giorni" in out and h.scritti == []
    prima = datetime.now(timezone.utc) + timedelta(days=c.DOMANDA_GIORNI - 1)
    assert "Fatto" in c.rispondi_merge(_mg(env, 412), env, http=h, adesso=prima)


def test_domanda_senza_data_non_vale_bot415_v1(env):
    stato = {"since": "2026-11-26T14:58:00Z", "domande": {"7": {"pr": 412, "quando": "x"}}}
    (env / c.STATO_FILENAME).write_text(json.dumps(stato), encoding="utf-8")
    assert c.richiesta_della_pr(env, 412) is None
    stato["domande"]["7"]["chiesto"] = "2099-01-01T00:00:00Z"  # nel futuro: non vale
    (env / c.STATO_FILENAME).write_text(json.dumps(stato), encoding="utf-8")
    assert c.richiesta_della_pr(env, 412) is None


def test_server_voce_testo_dal_mac_merge_e_annullo_prima_del_modello_bot415_v2(env):
    h = _handler_con_root(env)
    # il ramo JSON chiama lo stesso controllo del parlato, prima del cervello
    import inspect
    from modules.voice import server
    sorgente = inspect.getsource(server.VoiceHandler.do_POST)
    ramo_json = sorgente.split("Campo 'prompt' mancante")[1].split("cervello_voce(")[0]
    assert "_annulla_richiesta(prompt)" in ramo_json
    seguito = sorgente.split("elif self._merge_dal_mac(prompt):")[1].split("else:")[0]
    assert "RISPOSTA_SOLO_TELEGRAM" in seguito
    assert h._merge_dal_mac("no 412") and not h._merge_dal_mac("ciao")
    assert h._annulla_richiesta("mergia 412") == c.RISPOSTA_SOLO_TELEGRAM


def test_regola_f4_nel_prompt_di_base_bot415_v3():
    import gas
    base = gas._GAS_SYSTEM_PROMPT_BASE
    assert "RICHIESTE DI SVILUPPO" in base and "lo fa SOLO il codice di Gas" in base
    assert "Non dire mai di aver annullato, mergiato o rifiutato" in base


def test_merge_e_annullo_solo_dal_mittente_ammesso_e_non_inoltrati_bot415_v1(env, monkeypatch):
    """Il solo chat_id non basta: in una chat di gruppo ammessa un altro membro, o un messaggio
    inoltrato, non annulla e non fa mergiare (come per la firma, che guarda from.id)."""
    import modules.telegram.bot as bot
    testi, fatti = [], []
    monkeypatch.setattr(bot, "_send_text", lambda base, chat, t, *a, **k: testi.append(t))
    monkeypatch.setattr(c, "rispondi_merge", lambda t, root, http=None: fatti.append(t) or "fatto")
    monkeypatch.setattr(c, "annulla", lambda n, root, http=None: fatti.append(n) or "fatto")

    class K:
        root = env

        def run_turn(self, *a, **k):
            raise AssertionError("il modello non deve partire")
    casi = [{"chat": {"id": -100}, "from": {"id": 9}},                      # altro membro
            {"chat": {"id": -100}},                                         # senza mittente
            {"chat": {"id": -100}, "from": {"id": True}},                   # id booleano
            {"chat": {"id": -100}, "from": {"id": 5}, "forward_origin": {"type": "user"}},
            {"chat": {"id": -100}, "from": {"id": 5}, "forward_date": 1700000000}]
    for i, m in enumerate(casi):
        for t in ("mergia 412", "annulla richiesta 7"):
            bot._handle_update("https://x", {"update_id": i, "message": dict(m, text=t)},
                               {-100, 5}, K())
            assert testi[-1] == bot._COMANDO_SOLO_TUO
    assert fatti == []
    # il vocale senza il via del mittente: niente comando
    bot._gestisci_parlato("https://x", -100, "mergia 412", K())
    assert bot._COMANDO_SOLO_TUO in testi[-1] and fatti == []
    # il mittente ammesso, messaggio suo: vale
    bot._handle_update("https://x", {"update_id": 99, "message": {
        "chat": {"id": -100}, "from": {"id": 5}, "text": "mergia 412"}}, {-100, 5}, K())
    assert testi[-1] == "fatto" and fatti == ["mergia 412"]


def test_vocale_passa_il_mittente_al_parlato_bot415_v1(env, monkeypatch):
    import modules.telegram.bot as bot
    visti = []
    monkeypatch.setattr(bot, "_send_typing", lambda *a, **k: None)
    monkeypatch.setattr(bot, "testo_da_vocale", lambda base, v: ("mergia 412", None))
    monkeypatch.setattr(bot, "_gestisci_parlato",
                        lambda base, chat, t, k, comandi_ok=False, mittente=None: visti.append(comandi_ok))
    voce = {"file_id": "x", "duration": 2}
    bot._handle_update("https://x", {"update_id": 1, "message": {
        "chat": {"id": 5}, "from": {"id": 5}, "voice": voce}}, {5}, object())
    bot._handle_update("https://x", {"update_id": 2, "message": {
        "chat": {"id": 5}, "from": {"id": 5}, "voice": voce, "forward_origin": {}}}, {5}, object())
    bot._handle_update("https://x", {"update_id": 3, "message": {
        "chat": {"id": 5}, "from": {"id": 5}, "voice": voce,
        "forward_origin": {"type": "hidden_user"}}}, {5}, object())
    assert visti == [True, False, False]  # anche un forward_origin vuoto è un inoltro


def test_domanda_su_disco_subito_dopo_l_invio_bot415_v4(env, monkeypatch):
    h, inv = Http(), Invia()
    h.commenti = [_commento(1, _esito_pulito(pr=500))]
    c.controlla_esiti(env, http=h, invia=inv, adesso=ADESSO)
    vero = c._scrivi_stato
    scritture = []

    def due_sole(root, stato):  # prima dell'invio e subito dopo riescono, la finale no
        scritture.append(1)
        return vero(root, stato) if len(scritture) <= 2 else False
    monkeypatch.setattr(c, "_scrivi_stato", due_sole)
    assert c.controlla_esiti(env, http=h, invia=inv, adesso=ADESSO) == 1
    assert c.domanda_aperta(env, 7) == 500 and len(scritture) == 3


@pytest.mark.parametrize("codice", [0, 500, 502, 504])
def test_risposta_persa_tiene_la_prenotazione_bot415_r889mv_1(env, codice):
    """Codice 0 (timeout): il MERGIA forse è già sulla issue. Niente secondo MERGIA; un NO
    invece si scrive sempre (revisione di sicurezza #435 N-4: il NO vince, V-4)."""
    h = _con_domanda(env)
    h.codice_commento = codice  # R-892MV-1: anche un 5xx può arrivare a commento già creato
    out = c.rispondi_merge(_mg(env, 412), env, http=h)
    assert "Non so se la risposta è arrivata" in out and "controlla la issue" in out
    h.codice_commento = 201
    assert "già risposto" in c.rispondi_merge(_mg(env, 412), env, http=h)
    assert "NON mergiare" in c.rispondi_merge("no 412", env, http=h)
    assert [_az(x[1])[0] for x in h.scritti] == ["MERGIA", "NO"]
    # 4ª revisione G1: un NO si scrive sempre, anche ripetuto (ferma e basta)
    assert "NON mergiare" in c.rispondi_merge("no 412", env, http=h) and len(h.scritti) == 3


# ---- decisione del 29/11: annullo a voce con conferma, titolo nella risposta al merge ----

@pytest.fixture
def conferme(env, monkeypatch):
    finto = Http()
    monkeypatch.setattr(c, "_http", finto)
    monkeypatch.setattr(c, "CONFERME", c.Conferme())
    return finto


def test_si_riconosciuto_solo_intero():
    for t in ("sì", "Si", "sì.", "Sì!", "sì confermo", "Sì, confermo", "confermo", "sí"):
        assert c.e_si(t), t
    for t in ("sì ma no", "non sì", "sicuro", "sì annulla la 8", "", None, "sì " * 20):
        assert not c.e_si(t), t


def test_annullo_a_voce_senza_si_non_annulla(env, conferme):
    domanda = c.annulla_a_voce("annulla richiesta 7", env, "mac", ora=100.0)
    assert "«Report lead»" in domanda and "entro un minuto" in domanda
    assert c.conferma_annullo("no, lascia stare", env, "mac", ora=101.0) is None
    assert c.conferma_annullo("sì", env, "mac", ora=102.0) is None   # vale solo il turno dopo
    assert conferme.issue[7]["state"] == "open"


def test_annullo_a_voce_scade_dopo_un_minuto(env, conferme):
    c.annulla_a_voce("annulla richiesta 7", env, "mac", ora=100.0)
    assert c.conferma_annullo("sì", env, "mac", ora=100.0 + c.CONFERMA_S + 1) is None
    assert conferme.issue[7]["state"] == "open"
    c.annulla_a_voce("annulla richiesta 7", env, "mac", ora=200.0)
    assert "annullata" in c.conferma_annullo("sì", env, "mac", ora=200.0 + c.CONFERMA_S - 1)
    assert conferme.issue[7]["state"] == "closed"


def test_annullo_a_voce_canali_separati(env, conferme):
    c.annulla_a_voce("annulla richiesta 7", env, "tg:5", ora=100.0)
    assert c.conferma_annullo("sì", env, "mac", ora=101.0) is None    # altro canale
    assert "annullata" in c.conferma_annullo("sì", env, "tg:5", ora=101.0)


def test_annullo_a_voce_richiesta_non_annullabile_niente_domanda(env, conferme):
    conferme.issue[7]["labels"] = [{"name": "altro"}]
    assert "non è una richiesta" in c.annulla_a_voce("annulla richiesta 7", env, "mac")
    assert not c.CONFERME.in_attesa("mac")
    conferme.issue[7]["labels"] = [{"name": "da-gas"}]
    conferme.privato = False
    assert "non è PRIVATO" in c.annulla_a_voce("annulla richiesta 7", env, "mac")
    assert not c.CONFERME.in_attesa("mac")


def test_annullo_a_voce_senza_numero_da_ancora_l_aiuto(env, conferme):
    assert "in cifre" in c.annulla_a_voce("annulla richiesta dodici", env, "mac")
    assert c.annulla_a_voce("che ore sono", env, "mac") is None


def test_server_voce_conferma_nel_seguito(env, conferme):
    h = _handler_con_root(env)
    assert h._conferma_nel_seguito("sì") is None                      # niente in attesa
    h._annulla_richiesta("annulla richiesta 7")
    assert "annullata" in h._conferma_nel_seguito("Jarvis, sì")
    assert conferme.issue[7]["state"] == "closed"


def test_server_voce_seguito_controlla_la_conferma_prima_dei_frammenti():
    """Il «sì» da solo sarebbe scartato come frammento: la conferma va prima del filtro."""
    import inspect
    from modules.voice import server
    sorgente = inspect.getsource(server.VoiceHandler.do_POST)
    assert sorgente.index("_conferma_nel_seguito(prompt)") < sorgente.index("seguito_da_scartare(prompt)")


def test_telegram_si_scritto_dopo_un_annullo_a_voce(env, conferme, monkeypatch):
    import modules.telegram.bot as bot
    testi = []
    monkeypatch.setattr(bot, "_send_text", lambda base, chat, t, *a, **k: testi.append(t))

    class K:
        root = env

        def run_turn(self, *a, **k):
            raise AssertionError("il modello non deve partire")
    bot._gestisci_parlato("https://x", 5, "annulla richiesta 7", K(), comandi_ok=True, mittente=5)
    # un altro membro scrive «sì»: non conferma e fa cadere la domanda
    bot._handle_update("https://x", {"update_id": 1, "message": {
        "chat": {"id": 5}, "from": {"id": 9}, "text": "sì"}}, {5}, K())
    assert conferme.issue[7]["state"] == "open" and not c.CONFERME.in_attesa("tg:5")
    bot._gestisci_parlato("https://x", 5, "annulla richiesta 7", K(), comandi_ok=True, mittente=5)
    bot._handle_update("https://x", {"update_id": 2, "message": {
        "chat": {"id": 5}, "from": {"id": 5}, "text": "sì"}}, {5}, K())
    assert "annullata" in testi[-1] and conferme.issue[7]["state"] == "closed"


def test_telegram_vocale_non_fidato_fa_cadere_la_domanda(env, conferme, monkeypatch):
    import modules.telegram.bot as bot
    monkeypatch.setattr(bot, "_send_text", lambda *a, **k: None)

    turni = []

    class K:
        root = env

        def run_turn(self, testo, *a, **k):
            turni.append(testo)
            return "ok"
    bot._gestisci_parlato("https://x", 5, "annulla richiesta 7", K(), comandi_ok=True)
    assert c.CONFERME.in_attesa("tg:5")
    bot._gestisci_parlato("https://x", 5, "sì", K(), comandi_ok=False)   # inoltrato: va al turno
    assert not c.CONFERME.in_attesa("tg:5") and conferme.issue[7]["state"] == "open"


def test_telegram_annullo_scritto_resta_subito(env, conferme, monkeypatch):
    import modules.telegram.bot as bot
    testi = []
    monkeypatch.setattr(bot, "_send_text", lambda base, chat, t, *a, **k: testi.append(t))

    class K:
        root = env
    bot._handle_update("https://x", {"update_id": 1, "message": {
        "chat": {"id": 5}, "from": {"id": 5}, "text": "annulla richiesta 7"}}, {5}, K())
    assert "annullata" in testi[-1] and conferme.issue[7]["state"] == "closed"


def test_risposta_al_merge_col_titolo(env):
    h = _con_domanda(env)
    out = c.rispondi_merge(_mg(env, 412), env, http=h)
    assert "richiesta #7, «Report lead»" in out


def test_conferma_solo_dallo_stesso_mittente_r894mv_1(env, conferme, monkeypatch):
    """In una chat di gruppo con due ammessi, il «sì» del secondo non conferma l'annullo
    chiesto dal primo (e fa cadere la domanda)."""
    import modules.telegram.bot as bot
    monkeypatch.setattr(bot, "_send_text", lambda *a, **k: None)

    class K:
        root = env

        def run_turn(self, *a, **k):
            return "ok"
    bot._gestisci_parlato("https://x", -100, "annulla richiesta 7", K(), comandi_ok=True, mittente=5)
    bot._handle_update("https://x", {"update_id": 1, "message": {
        "chat": {"id": -100}, "from": {"id": 6}, "text": "sì"}}, {-100, 5, 6}, K())
    assert conferme.issue[7]["state"] == "open" and not c.CONFERME.in_attesa("tg:-100")
    c.annulla_a_voce("annulla richiesta 7", env, "tg:-100", ora=10.0, mittente=5)
    assert c.conferma_annullo("sì", env, "tg:-100", ora=11.0, mittente=6) is None
    assert conferme.issue[7]["state"] == "open"


def test_server_voce_merge_rifiutato_anche_senza_root_bot415_v2():
    from modules.voice.server import VoiceHandler

    class K:
        root = None
    h = VoiceHandler.__new__(VoiceHandler)
    h.kernel = K()
    assert h._annulla_richiesta("mergia 412") == c.RISPOSTA_SOLO_TELEGRAM
    assert h._annulla_richiesta("annulla richiesta 7") is None


def test_server_voce_turno_di_merge_fa_cadere_la_conferma_bot416_v1(env, conferme):
    """«annulla richiesta 7» → domanda; «mergia 412» → risposta fissa E domanda caduta;
    il «sì» dopo non annulla più."""
    h = _handler_con_root(env)
    h._annulla_richiesta("annulla richiesta 7")
    assert h._annulla_richiesta("mergia 412") == c.RISPOSTA_SOLO_TELEGRAM
    assert not c.CONFERME.in_attesa("mac")
    assert h._annulla_richiesta("sì") is None and h._conferma_nel_seguito("sì") is None
    assert conferme.issue[7]["state"] == "open"


# ---- note basse del 29/11 ----

def test_commento_cancellato_fra_due_pagine_non_perde_l_esito_r881mv_1(env, monkeypatch):
    """Pagina 1 letta (piena), poi un commento della pagina 1 viene cancellato: il primo della
    pagina 2 scivola sulla pagina 1. Rileggendo anche la pagina prima, l'ESITO arriva."""
    monkeypatch.setattr(c, "PAGINA", 3)

    class Pagine(Http):
        def __call__(self, metodo, url, token, corpo):
            if metodo == "GET" and "/issues/comments?" in url:
                pag = int(url.split("&page=")[1].split("&")[0])
                tutti = sorted(self.commenti, key=lambda x: x["created_at"])
                return 200, tutti[(pag - 1) * 3:pag * 3]
            return Http.__call__(self, metodo, url, token, corpo)

    h, inv = Pagine(), Invia()
    for i in range(6):
        corpo = _esito_pulito() if i == 3 else "commento"
        com = _commento(i + 1, corpo, quando=f"2026-11-26T14:5{i}:00Z")
        com["updated_at"] = com["created_at"]
        h.commenti.append(com)
    _due_controlli(env, h, inv)                     # pagina 1 letta, piena → pagina 2
    assert json.loads((env / c.STATO_FILENAME).read_text())["pagina"] == 2 and inv.testi == []
    del h.commenti[0]                               # l'ESITO (4°) ora è il 3° della pagina 1
    assert c.controlla_esiti(env, http=h, invia=inv, adesso=ADESSO) == 1
    assert "mergia 412" in inv.testi[0]


def test_pagina_precedente_non_letta_niente_avanzamento(env, monkeypatch):
    monkeypatch.setattr(c, "PAGINA", 3)
    h, inv = Http(), Invia()
    h.commenti = [_commento(i, "x", quando=f"2026-11-26T14:5{i}:00Z") for i in range(3)]
    for com in h.commenti:
        com["updated_at"] = com["created_at"]
    _due_controlli(env, h, inv)
    stato = json.loads((env / c.STATO_FILENAME).read_text())
    assert stato["pagina"] == 2
    h.codici[("GET", "&page=1&since=2026-11-26T14:58:00Z")] = 500
    assert c.controlla_esiti(env, http=h, invia=inv, adesso=ADESSO) == 0
    assert json.loads((env / c.STATO_FILENAME).read_text())["pagina"] == 2


def test_domande_potate_tengono_le_piu_recenti(monkeypatch):
    monkeypatch.setattr(c, "DOMANDE_MAX", 3)
    domande = {str(n): {"pr": None, "quando": f"2026-11-{n:02d}T00:00:00Z"} for n in range(1, 6)}
    domande["9"] = {"pr": 412, "quando": "2026-11-28T00:00:00Z", "chiesto": "x"}
    assert set(c._domande_potate(domande)) == {"4", "5", "9"}
    assert c._domande_potate({"1": {"pr": None}}) == {"1": {"pr": None}}


def test_mergia_senza_domanda_suggerisce_di_riscrivere(env):
    h = _con_domanda(env)
    out = c.rispondi_merge("no 3", env, http=h)
    assert "riscrivilo con altre parole" in out and h.scritti == []


def test_tetto_delle_domande_oltre_il_massimo_vivo_r899mv_1(monkeypatch):
    # cosmetica #900-MV: il tetto giornaliero si legge dalla funzione vera, al massimo ammesso
    monkeypatch.setenv("GAS_RICHIESTE_ESITI_GIORNO", "100000")
    assert c.DOMANDE_MAX >= c._tetto_giorno() * c.DOMANDA_GIORNI


def test_potatura_non_tocca_le_domande_vive_bot418_v1(monkeypatch):
    """Una domanda viva con un esito vecchio (recuperato dai sospesi) non si pota."""
    monkeypatch.setattr(c, "DOMANDE_MAX", 3)
    ora = c._iso(datetime.now(timezone.utc))
    domande = {str(n): {"pr": None, "quando": f"2026-11-{n:02d}T00:00:00Z"} for n in range(10, 14)}
    domande["1"] = {"pr": 412, "quando": "2026-01-01T00:00:00Z", "chiesto": ora}
    tenute = c._domande_potate(domande)
    assert "1" in tenute and len(tenute) == 3 and set(tenute) == {"1", "12", "13"}


def test_potatura_ordina_per_la_data_piu_recente(monkeypatch):
    monkeypatch.setattr(c, "DOMANDE_MAX", 2)
    domande = {"1": {"pr": None, "quando": "2026-01-01T00:00:00Z", "chiesto": "2026-11-20T00:00:00Z"},
               "2": {"pr": None, "quando": "2026-11-10T00:00:00Z"},
               "3": {"pr": None, "quando": "2026-11-15T00:00:00Z"}}
    assert set(c._domande_potate(domande)) == {"1", "3"}


# ---- firma dei COMANDO (decisione del 2/12) ----

def test_comando_scritto_firmato_e_verificabile(env):
    from modules.sviluppo import firma
    import base64
    from cryptography.hazmat.primitives import serialization
    h = _con_domanda(env)
    c.rispondi_merge(_mg(env, 412), env, http=h)
    azione, pr, campi = e.leggi_comando_firmato(h.scritti[0][1])
    assert (azione, pr, campi["sha"]) == ("MERGIA", 412, SHA_ESITO)
    pub = firma._privata().public_key().public_bytes(serialization.Encoding.Raw,
                                                     serialization.PublicFormat.Raw)
    (env / "pub").write_text(base64.b64encode(pub).decode() + "\n", encoding="ascii")
    assert campi["esito"] == "1"                     # V-5: risponde all'ESITO letto (commento 1)
    ok, perche = firma.verifica(campi, REPO, 7, "MERGIA", 412, SHA_ESITO, 1,
                                datetime.now(timezone.utc), firma.chiave_pubblica(env / "pub"), set())
    assert ok, perche
    ok, perche = firma.verifica(campi, REPO, 7, "MERGIA", 412, SHA_ESITO, 2,
                                datetime.now(timezone.utc), firma.chiave_pubblica(env / "pub"), set())
    assert not ok and "ultimo ESITO" in perche


def test_senza_chiave_privata_niente_comando(env, monkeypatch):
    h = _con_domanda(env)
    monkeypatch.setenv("GAS_FIRMA_CHIAVE", str(env / "non-esiste"))
    out = c.rispondi_merge(_mg(env, 412), env, http=h)
    assert "firma-chiavi" in out and h.scritti == []
    assert "Non ti ho chiesto" not in c.rispondi_merge(_mg(env, 412), env, http=h)  # niente prenotazione


def test_esito_senza_sha_niente_comando(env):
    h, inv = HttpCommenti(), Invia()
    h.commenti = [_commento(1, e.scrivi_esito("pronta", "fatto", pr=412, ci="verde",
                                              bot="APPROVATO", verifica_esterna="APPROVATO"))]
    _due_controlli(env, h, inv, adesso=datetime.now(timezone.utc))
    out = c.rispondi_merge(_mg(env, 412), env, http=h)
    assert "SHA" in out and h.scritti == []


def test_pubblica_del_repo_assente_niente_comando_bot_435_v1(env, monkeypatch):
    """bot #435 V-1: senza la .pub nel repo la cassetta non dice «Fatto» (l'esecutore
    ignorerebbe il comando) e non consuma la domanda."""
    from modules.sviluppo import firma
    h = _con_domanda(env)
    monkeypatch.setattr(firma, "CHIAVE_PUBBLICA", env / "manca.pub")
    out = c.rispondi_merge(_mg(env, 412), env, http=h)
    assert "Operazione negata" in out and "non è ancora nel repo" in out and h.scritti == []
    monkeypatch.setattr(firma, "CHIAVE_PUBBLICA", env / "chiave_comandi.pub")
    assert "mergiare la PR #412" in c.rispondi_merge(_mg(env, 412), env, http=h)  # domanda viva


def test_pubblica_del_repo_diversa_niente_comando_bot_435_v1(env):
    from modules.sviluppo import firma
    altra = env / "altra" / "k"
    assert firma.genera_chiavi(altra)[0]
    h = _con_domanda(env)
    _scrivi_pubblica(firma, env / "chiave_comandi.pub", privata=altra)  # rotazione a metà
    out = c.rispondi_merge(_mg(env, 412), env, http=h)
    assert "non corrisponde" in out and h.scritti == []


def test_senza_cryptography_lo_dice_verifica_esterna_435_v2(env, monkeypatch):
    import sys
    from modules.sviluppo import firma
    h = _con_domanda(env)
    monkeypatch.setattr(firma, "_CRYPTO_ERRORE", ImportError("cryptography assente"))
    out = c.rispondi_merge(_mg(env, 412), env, http=h)
    assert "cryptography" in out and h.scritti == []
    assert firma.main([]) == 1


def test_chiave_pubblica_del_repo_oggi_assente_quindi_niente_merge():
    from modules.sviluppo import firma
    assert firma.CHIAVE_PUBBLICA.exists() and firma.chiave_pubblica() is None


def test_chiave_privata_fuori_dalla_portata_del_modello(tmp_path):
    """Richiesta di M1 (2/12): i comandi del modello non devono poter leggere ~/.config/gas/.
    Oggi è garantito dal codice, senza bisogno del sandbox del sistema (sul Mac non c'è bwrap):
    run_command non è offerto al modello (allowlist vuota) e gli strumenti di lettura passano
    tutti da _safe_path, che rifiuta ogni percorso fuori dalla cartella di Gas."""
    import os
    import gas
    from modules.sviluppo import firma
    assert not gas.GasKernel.SHELL_ALLOWLIST
    k = gas.GasKernel.__new__(gas.GasKernel)
    k.root = (tmp_path / "gas").resolve()
    k.root.mkdir()
    chiave = os.path.expanduser(firma.CHIAVE_PRIVATA_DEFAULT)
    for p in (chiave, "../" * 12 + chiave.lstrip("/"), os.path.relpath(chiave, k.root)):
        assert k._safe_path(k.root, p) is None, p


# ---- revisione di sicurezza #435 (4/12) ----

def test_crea_richiesta_scrive_la_richiesta_firmata_sicurezza435_v2(env):
    from modules.sviluppo import firma
    h = HttpCrea()
    out = r.crea_richiesta("Report lead", "Aggiungi i lead.", env, http=h)
    assert out.startswith("Successo: richiesta di sviluppo #7") and len(h.commenti) == 1
    numero, campi = e.leggi_richiesta_firmata(h.commenti[0])
    assert numero == 7
    ok, perche = firma.verifica_richiesta(campi, REPO, 7, h.issue["title"], h.issue["body"],
                                          firma.chiave_pubblica())
    assert ok, perche
    ok, _ = firma.verifica_richiesta(campi, REPO, 7, h.issue["title"], h.issue["body"] + "!",
                                     firma.chiave_pubblica())
    assert not ok                                     # corpo cambiato dopo la firma


@pytest.mark.parametrize("guasto", ["senza_chiave", "commento_rifiutato"])
def test_crea_richiesta_non_firmata_lo_dice_sicurezza435_v2(env, monkeypatch, guasto):
    h = HttpCrea(codice_commento=403 if guasto == "commento_rifiutato" else 201)
    if guasto == "senza_chiave":
        monkeypatch.setenv("GAS_FIRMA_CHIAVE", str(env / "non-esiste"))
    out = r.crea_richiesta("Report lead", "Aggiungi i lead.", env, http=h)
    assert out.startswith("Successo parziale") and "NON firmata" in out
    assert "#7" in out                                # la richiesta resta, ma non parte da sola


def test_mergia_a_voce_chiede_conferma_sicurezza435_v7(env):
    h = _con_domanda(env)
    out = c.merge_a_voce("Mergia la 412.", env, "tg:5", ora=100.0, mittente=5)
    assert "Dimmi «sì»" in out and "PR #412" in out and "richiesta #7" in out and h.scritti == []
    assert c.conferma_annullo("no", env, "tg:5", http=h, ora=110.0, mittente=5) is None
    assert h.scritti == []                            # altra risposta: niente fatto
    c.merge_a_voce("mergia 412", env, "tg:5", ora=200.0, mittente=5)
    assert c.conferma_annullo("sì", env, "tg:5", http=h, ora=300.0, mittente=5) is None  # tardi
    c.merge_a_voce("mergia 412", env, "tg:5", ora=400.0, mittente=5)
    assert c.conferma_annullo("sì", env, "tg:5", http=h, ora=410.0, mittente=6) is None  # altro
    c.merge_a_voce("mergia 412", env, "tg:5", ora=500.0, mittente=5)
    out = c.conferma_annullo("sì", env, "tg:5", http=h, ora=510.0, mittente=5)
    assert "mergiare la PR #412" in out and len(h.scritti) == 1


def test_mergia_a_voce_senza_domanda_non_chiede_niente_sicurezza435_v7(env):
    out = c.merge_a_voce("mergia 999", env, "tg:5", ora=1.0, mittente=5)
    assert "Non ti ho chiesto" in out and not c.CONFERME.in_attesa("tg:5")
    assert c.merge_a_voce("ciao", env, "tg:5") is None


def test_mergia_scritto_resta_senza_conferma_sicurezza435_v7(env):
    h = _con_domanda(env)
    assert "mergiare la PR #412" in c.rispondi_merge(_mg(env, 412), env, http=h)
    assert len(h.scritti) == 1


def test_domanda_senza_id_dell_esito_niente_comando_sicurezza435_v5(env):
    h = _con_domanda(env)
    stato = c._leggi_stato(env)
    stato["domande"]["7"].pop("esito_id")
    c._scrivi_stato(env, stato)
    out = c.rispondi_merge(_mg(env, 412), env, http=h)
    assert "serve un esito nuovo" in out and h.scritti == []


def test_file_di_stato_della_cassetta_fuori_dalla_portata_del_modello_sicurezza435_v3(tmp_path):
    import gas
    from modules.gate import gate
    k = gas.GasKernel.__new__(gas.GasKernel)
    k.root = (tmp_path / "gas").resolve()
    k.root.mkdir()
    for nome in (c.STATO_FILENAME, c.COMANDI_FILENAME, c.LETTI_FILENAME):
        assert gate.livello_scrittura(nome) == 3, nome
        assert k._safe_path(k.root, nome) is None, nome


def test_mergia_a_voce_senza_domanda_non_chiama_rispondi_merge_r920mv_2(env, monkeypatch):
    monkeypatch.setattr(c, "rispondi_merge", lambda *a, **k: (_ for _ in ()).throw(
        AssertionError("senza «sì» non si firma niente")))
    assert "Non ti ho chiesto" in c.merge_a_voce("mergia 999", env, "tg:5", ora=1.0, mittente=5)


# ---- seconda revisione di sicurezza #435 (4/12): N-1, N-3, N-4 ----

def _due_versioni(env, sha2="b" * 40):
    """Due avvisi per la stessa PR 412 con versioni diverse, il secondo senza risposta."""
    h, inv = HttpCommenti(), Invia()
    h.commenti = [_commento(1, _esito_pulito(pr=412))]
    _due_controlli(env, h, inv, adesso=datetime.now(timezone.utc))
    h.commenti.append(_commento(2, e.scrivi_esito("pronta", "fatto", pr=412, ci="verde",
                                                   bot="APPROVATO", verifica_esterna="APPROVATO",
                                                   sha=sha2), quando="2026-11-26T15:20:00Z"))
    c.controlla_esiti(env, http=h, invia=inv, adesso=datetime.now(timezone.utc))
    return h, inv


def test_avviso_e_fatto_con_lo_sha_corto_sicurezza435_n1(env):
    h, inv = HttpCommenti(), Invia()
    h.commenti = [_commento(1, _esito_pulito(pr=412))]
    _due_controlli(env, h, inv, adesso=datetime.now(timezone.utc))
    assert f"versione {SHA_ESITO[:7]}" in inv.testi[-1]
    assert f"versione {SHA_ESITO[:7]}" in c.rispondi_merge(_mg(env, 412), env, http=h)


def _codice(env, numero=7):
    return (c._leggi_stato(env).get("domande") or {}).get(str(numero), {}).get("codice")


def test_versione_nuova_vuole_il_codice_nuovo_sicurezza435_f1(env):
    """3ª revisione di sicurezza #435 F1: il MERGIA vale solo col codice dell'ULTIMO avviso,
    scelto da Gas (7 cifre di SHA si falsificano in secondi)."""
    h, inv = HttpCommenti(), Invia()
    h.commenti = [_commento(1, _esito_pulito(pr=412))]
    _due_controlli(env, h, inv, adesso=datetime.now(timezone.utc))
    vecchio = _codice(env)
    h.commenti.append(_commento(2, _p412("b" * 40), quando="2026-11-26T15:20:00Z"))
    c.controlla_esiti(env, http=h, invia=inv, adesso=datetime.now(timezone.utc))
    nuovo = _codice(env)
    assert vecchio and nuovo and vecchio != nuovo and inv.testi[0] != inv.testi[1]
    assert f"«mergia 412 {nuovo}»" in inv.testi[1]
    out = c.rispondi_merge("mergia 412", env, http=h)
    assert "codice" in out and nuovo not in out and h.scritti == []        # mai il codice nel no
    out = c.rispondi_merge(f"mergia 412 {vecchio}", env, http=h)           # l'avviso vecchio
    assert "avviso vecchio" in out and "cambiata" in out and h.scritti == []  # G2
    out = c.rispondi_merge(f"mergia 412 {SHA_ESITO[:7]}", env, http=h)     # le 7 cifre falsificate
    assert "Niente fatto" in out and h.scritti == []   # bot #445 V-1: risposta fissa, mai il modello
    out = c.rispondi_merge(f"mergia 412 {nuovo.lower()}", env, http=h)
    assert "mergiare la PR #412" in out and len(h.scritti) == 1
    assert e.leggi_comando_firmato(h.scritti[0][1])[2]["esito"] == "2"

def test_a_voce_il_si_vale_solo_per_la_versione_chiesta_sicurezza435_n1(env):
    h = _con_domanda(env)
    domanda = c.merge_a_voce("mergia 412", env, "tg:5", ora=10.0, mittente=5)
    assert f"versione {SHA_ESITO[:7]}" in domanda
    # arriva una versione nuova prima del «sì»
    h.commenti.append(_commento(2, e.scrivi_esito("pronta", "fatto", pr=412, ci="verde",
                                                   bot="APPROVATO", verifica_esterna="APPROVATO",
                                                   sha="c" * 40), quando="2026-11-26T15:20:00Z"))
    c.controlla_esiti(env, http=h, invia=Invia(), adesso=datetime.now(timezone.utc))
    out = c.conferma_annullo("sì", env, "tg:5", http=h, ora=20.0, mittente=5)
    assert "Niente fatto" in out and h.scritti == []

def test_niente_domanda_per_una_richiesta_non_firmata_sicurezza435_n3(env):
    h, inv = HttpCommenti(), Invia()
    h.firmate = set()                                        # issue 7 senza RICHIESTA firmata
    h.commenti = [_commento(1, _esito_pulito(pr=412))]
    _due_controlli(env, h, inv, adesso=datetime.now(timezone.utc))
    assert "non trovo una firma" in inv.testi[-1] and "Vuoi che la mergi" not in inv.testi[-1]
    assert c.domanda_aperta(env, 7) is None
    assert "Non ti ho chiesto" in c.rispondi_merge(_mg(env, 412), env, http=h) and h.scritti == []


def test_no_dopo_un_mergia_si_scrive_sicurezza435_n4(env):
    h = _con_domanda(env)
    assert "mergiare la PR #412" in c.rispondi_merge(_mg(env, 412), env, http=h)
    assert "NON mergiare" in c.rispondi_merge("no 412", env, http=h)       # ripensamento
    assert [_az(x[1])[0] for x in h.scritti] == ["MERGIA", "NO"]
    assert "già risposto" in c.rispondi_merge(_mg(env, 412), env, http=h)  # mai un secondo MERGIA
    assert len(h.scritti) == 2


def test_comando_col_codice_si_riconosce():
    assert e.comando_operatore("mergia 412 K7Q3M") == ("MERGIA", 412)
    assert e.codice_del_comando("Mergia la PR #412 k7q3m.") == "K7Q3M"
    assert e.codice_del_comando("mergia 412") is None
    assert e.comando_operatore("mergia 412 k7-q2") is None

def _p412(sha, pr=412):
    return e.scrivi_esito("pronta", "fatto", pr=pr, ci="verde", bot="APPROVATO",
                          verifica_esterna="APPROVATO", sha=sha)


@pytest.mark.parametrize("in_mezzo", [
    lambda: e.scrivi_esito("ferma", "aspetta", pr=412),        # un ESITO «ferma»
    lambda: _p412("d" * 40, pr=999),                            # un ESITO per un'altra PR
])
def test_un_esito_in_mezzo_non_azzera_le_versioni_r924mv_1(env, in_mezzo):
    h, inv = HttpCommenti(), Invia()
    h.commenti = [_commento(1, _esito_pulito(pr=412))]
    _due_controlli(env, h, inv, adesso=datetime.now(timezone.utc))
    h.commenti.append(_commento(2, in_mezzo(), quando="2026-11-26T15:20:00Z"))
    c.controlla_esiti(env, http=h, invia=inv, adesso=datetime.now(timezone.utc))
    h.commenti.append(_commento(3, _p412("b" * 40), quando="2026-11-26T15:30:00Z"))
    c.controlla_esiti(env, http=h, invia=inv, adesso=datetime.now(timezone.utc))
    assert "codice" in c.rispondi_merge("mergia 412", env, http=h) and h.scritti == []
    assert "per scritto" in c.merge_a_voce("mergia 412", env, "tg:5", ora=1.0, mittente=5)
    assert "versione bbbbbbb" in c.rispondi_merge(_mg(env, 412), env, http=h)

def test_il_no_vince_anche_con_la_versione_sbagliata_r924mv_2(env):
    h = _con_domanda(env)
    # bot #445 V-1: per una PR con una domanda viva anche «no 412 <altro>» è un NO
    assert "NON mergiare" in c.rispondi_merge("no 412 abcdef1", env, http=h)
    assert _az(h.scritti[0][1])[0] == "NO"


def test_no_a_voce_vale_anche_se_la_pr_e_cambiata_r924mv_2(env):
    h = _con_domanda(env)
    c.merge_a_voce("no 412", env, "tg:5", ora=10.0, mittente=5)
    h.commenti.append(_commento(2, _p412("c" * 40), quando="2026-11-26T15:20:00Z"))
    c.controlla_esiti(env, http=h, invia=Invia(), adesso=datetime.now(timezone.utc))
    assert "NON mergiare" in c.conferma_annullo("sì", env, "tg:5", http=h, ora=20.0, mittente=5)
    assert _az(h.scritti[0][1])[0] == "NO"


def test_esito_vecchio_recuperato_dopo_il_nuovo_r925mv_1(env):
    h, inv = HttpCommenti(), Invia()
    h.commenti = [_commento(2, _p412("b" * 40), quando="2026-11-26T15:30:00Z")]
    _due_controlli(env, h, inv, adesso=datetime.now(timezone.utc))
    h.commenti.append(_commento(1, _esito_pulito(pr=412), quando="2026-11-26T15:20:00Z"))
    c.controlla_esiti(env, http=h, invia=inv, adesso=datetime.now(timezone.utc))
    assert f"versione {SHA_ESITO[:7]}" in inv.testi[-1]          # l'avviso vecchio è partito
    assert "esito più recente" in inv.testi[-1] and "Vuoi che la mergi" not in inv.testi[-1]
    assert "codice" in c.rispondi_merge("mergia 412", env, http=h) and h.scritti == []
    assert "per scritto" in c.merge_a_voce("mergia 412", env, "tg:5", ora=1.0, mittente=5)
    assert "versione bbbbbbb" in c.rispondi_merge(_mg(env, 412), env, http=h)

def test_a_voce_avvisa_delle_piu_versioni_r925mv_2(env):
    h, inv = _due_versioni(env)
    out = c.merge_a_voce("mergia 412", env, "tg:5", ora=1.0, mittente=5)
    assert "più versioni" in out and "per scritto" in out          # F1: a voce niente MERGIA


def test_esito_vecchio_dopo_la_risposta_non_chiede_niente_r926mv_1(env):
    h, inv = HttpCommenti(), Invia()
    h.commenti = [_commento(2, _p412("b" * 40), quando="2026-11-26T15:30:00Z")]
    _due_controlli(env, h, inv, adesso=datetime.now(timezone.utc))
    assert "mergiare la PR #412" in c.rispondi_merge(_mg(env, 412), env, http=h)
    h.commenti.append(_commento(1, _esito_pulito(pr=412), quando="2026-11-26T15:20:00Z"))
    c.controlla_esiti(env, http=h, invia=inv, adesso=datetime.now(timezone.utc))
    assert "Vuoi che la mergi" not in inv.testi[-1] and "esito più recente" in inv.testi[-1]


# ---- terza revisione di sicurezza #435 (4/12): F2, F3, F4, note ----

def _seconda_richiesta(h, n=8, firmata=True):
    h.issue[n] = {"number": n, "title": "Richiesta vecchia", "state": "open",
                  "labels": [{"name": "da-gas"}], "body": "Vecchia.\n\n---\n_Richiesta scritta da Gas._"}
    if firmata:
        h.firmate.add(n)


def test_niente_domanda_per_una_pr_gia_proposta_f2(env):
    h, inv = _con_domanda(env), Invia()             # richiesta 7 chiede la PR 412
    _seconda_richiesta(h)
    h.commenti.append(_commento(9, _esito_pulito(pr=412), issue=8, quando="2026-11-26T15:30:00Z"))
    c.controlla_esiti(env, http=h, invia=inv, adesso=datetime.now(timezone.utc))
    assert "già proposta dalla richiesta #7" in inv.testi[-1]
    assert "Vuoi che la mergi" not in inv.testi[-1] and c.domanda_aperta(env, 8) is None


def test_un_no_va_su_tutte_le_richieste_della_pr_e_il_mergia_ambiguo_no_f2(env):
    h = _con_domanda(env)
    # una seconda domanda per la stessa PR (stato fatto a mano: in pratica la blocca il
    # controllo sopra, qui si prova la difesa di rispondi_merge)
    _seconda_richiesta(h)
    stato = c._leggi_stato(env)
    stato["domande"]["8"] = dict(stato["domande"]["7"], quando="2026-11-26T15:30:00Z",
                                 esito_id=9, codice="KKKKK")
    c._scrivi_stato(env, stato)
    out = c.rispondi_merge(_mg(env, 412), env, http=h)
    assert "più richieste" in out and h.scritti == []
    out = c.rispondi_merge("no 412", env, http=h)
    assert out.count("NON mergiare") == 2
    assert sorted(u for u, _ in h.scritti) == [f"{API}/repos/{REPO}/issues/7/comments",
                                               f"{API}/repos/{REPO}/issues/8/comments"]


def test_no_cancellato_viene_riscritto_e_l_operatore_avvisato_f3(env):
    h = _mergiata(env)          # 5ª revisione H1: si difende il NO che ferma un MERGIA
    h.scritti.clear()
    assert "NON mergiare" in c.rispondi_merge("no 412", env, http=h)
    no_id = [x for x in c._comandi(env) if x["azione"] == "NO"][0]["id"]
    inv = Invia()
    h.codici[("GET", f"/issues/comments/{no_id}")] = 404     # il NO è stato cancellato
    c.controlla_esiti(env, http=h, invia=inv, adesso=datetime.now(timezone.utc))
    assert any("cancellato o modificato il tuo «no 412»" in t for t in inv.testi)
    assert e.contiene_no(h.scritti[-1][1]) and h.scritti[-1][0].endswith("/issues/7/comments")
    # al controllo dopo il NO riscritto c'è: niente secondo avviso
    del h.codici[("GET", f"/issues/comments/{no_id}")]
    n = len(inv.testi)
    c.controlla_esiti(env, http=h, invia=inv, adesso=datetime.now(timezone.utc))
    assert not any("cancellato" in t for t in inv.testi[n:])


def test_il_no_non_scade_f4(env, monkeypatch):
    h = _con_domanda(env)
    stato = c._leggi_stato(env)
    stato["domande"]["7"]["chiesto"] = "2020-01-01T00:00:00Z"       # domanda vecchissima
    c._scrivi_stato(env, stato)
    assert "Non ti ho chiesto" in c.rispondi_merge(_mg(env, 412), env, http=h)   # MERGIA no
    assert "NON mergiare" in c.rispondi_merge("no 412", env, http=h)            # NO sì


def test_il_diniego_del_no_dice_come_annullare_f4(env):
    out = c.rispondi_merge("no 999", env)
    assert "annulla richiesta N" in out


def test_niente_domanda_su_una_richiesta_annullata(env):
    h, inv = HttpCommenti(), Invia()
    h.issue[7]["labels"].append({"name": "annullata"})
    h.commenti = [_commento(1, _esito_pulito(pr=412))]
    _due_controlli(env, h, inv, adesso=datetime.now(timezone.utc))
    assert "annullata" in inv.testi[-1] and "Vuoi che la mergi" not in inv.testi[-1]
    assert c.domanda_aperta(env, 7) is None


def test_no_modificato_viene_riscritto_r928mv_1(env):
    h = _mergiata(env)          # 5ª revisione H1: si difende il NO che ferma un MERGIA
    h.scritti.clear()
    assert "NON mergiare" in c.rispondi_merge("no 412", env, http=h)
    no_id = [x for x in c._comandi(env) if x["azione"] == "NO"][0]["id"]
    inv = Invia()
    h.risposte_get = {no_id: {"id": no_id, "body": "ok, niente"}}     # NO modificato (PATCH)
    c.controlla_esiti(env, http=h, invia=inv, adesso=datetime.now(timezone.utc))
    assert any("cancellato o modificato il tuo «no 412»" in t for t in inv.testi)
    assert e.contiene_no(h.scritti[-1][1])


def test_e_il_no_riconosce_solo_il_no_della_pr_r928mv_1():
    assert c._e_il_no(e.scrivi_comando("NO", 412), 412)
    assert not c._e_il_no(e.scrivi_comando("NO", 413), 412)
    assert not c._e_il_no(e.scrivi_comando("MERGIA", 412), 412)
    assert not c._e_il_no("ok, niente", 412) and not c._e_il_no(None, 412)


# ---- 4ª revisione di sicurezza #435 (4/12): G1, G2, G3 ----

def _mergiata(env):
    h = _con_domanda(env)
    assert "mergiare la PR #412" in c.rispondi_merge(_mg(env, 412), env, http=h)
    return h


def _no_su(h, numero):
    return [x for u, x in h.scritti if u.endswith(f"/issues/{numero}/comments")
            and e.contiene_no(x)]


def test_no_su_richiesta_chiusa_dopo_il_mergia_g1(env):
    h = _mergiata(env)
    h.issue[7]["state"] = "closed"                     # l'attaccante chiude la issue
    out = c.rispondi_merge("no 412", env, http=h)
    assert "NON mergiare" in out and "negata" not in out and _no_su(h, 7)


def test_no_dopo_un_esito_tappo_g1(env):
    h = _mergiata(env)
    inv = Invia()                                      # ESITO «ferma»: la domanda diventa lapide
    h.commenti.append(_commento(2, e.scrivi_esito("ferma", "aspetta", pr=412),
                                quando="2026-11-26T15:20:00Z"))
    c.controlla_esiti(env, http=h, invia=inv, adesso=datetime.now(timezone.utc))
    assert c.domanda_aperta(env, 7) is None
    out = c.rispondi_merge("no 412", env, http=h)      # il NO va lo stesso sulla #7 (registro)
    assert "NON mergiare" in out and _no_su(h, 7)


def test_no_va_su_ogni_richiesta_con_un_mergia_per_la_pr_g1(env):
    h = _mergiata(env)                                 # MERGIA sulla #7
    _seconda_richiesta(h)                              # e una domanda sulla #8 per la stessa PR
    stato = c._leggi_stato(env)
    stato["domande"]["8"] = dict(stato["domande"]["7"], quando="2026-11-26T15:30:00Z")
    stato["domande"]["7"] = {"pr": None, "quando": "2026-11-26T15:25:00Z"}   # tappo sulla #7
    c._scrivi_stato(env, stato)
    c.rispondi_merge("no 412", env, http=h)
    assert _no_su(h, 7) and _no_su(h, 8)


def test_annulla_scrive_il_no_per_la_pr_confermata_g1(env):
    h = _mergiata(env)
    out = c.annulla(7, env, http=h)
    assert "annullata" in out and "«no» per la PR #412" in out and _no_su(h, 7)


def test_annulla_su_richiesta_gia_chiusa_scrive_il_no_g1(env):
    # chiusa dall'attaccante dopo il MERGIA (e riaperta poi: il NO resta)
    h2 = _mergiata(env)
    h2.issue[7]["state"] = "closed"
    out = c.annulla(7, env, http=h2)
    assert "già chiusa" in out and "«no» per la PR #412" in out and _no_su(h2, 7)


def test_annulla_senza_mergia_non_scrive_no_g1(env):
    h = _con_domanda(env)
    assert "«no»" not in c.annulla(7, env, http=h) and h.scritti == []


def test_stesse_prime_cifre_sha_diverso_allarme_niente_domanda_g2(env):
    h, inv = _due_versioni(env, sha2=SHA_ESITO[:7] + "b" * 33)
    assert "ATTENZIONE" in inv.testi[-1] and "Vuoi che la mergi" not in inv.testi[-1]
    assert c.domanda_aperta(env, 7) is None


def test_versione_nuova_detta_in_testa_e_16_cifre_g2(env):
    h, inv = _due_versioni(env)
    assert "VERSIONE NUOVA della PR #412" in inv.testi[-1]
    assert "VERSIONE NUOVA" not in inv.testi[0]
    assert f"versione {'b' * 16}" in inv.testi[-1] and e.sha_corto("b" * 40) == "b" * 16


def test_a_voce_niente_mergia_se_la_versione_di_prima_aveva_risposta_g2(env):
    h = _mergiata(env)                                 # MERGIA alla versione A
    inv = Invia()
    h.commenti.append(_commento(2, _p412("b" * 40), quando="2026-11-26T15:20:00Z"))
    c.controlla_esiti(env, http=h, invia=inv, adesso=datetime.now(timezone.utc))
    assert "VERSIONE NUOVA" in inv.testi[-1]
    assert "per scritto" in c.merge_a_voce("mergia 412", env, "tg:5", ora=1.0, mittente=5)
    out = c.rispondi_merge("mergia 412", env, http=h, atteso=("b" * 40, 2))
    assert "per scritto" in out and len(h.scritti) == 1


def test_no_cancellato_con_stato_non_scrivibile_riscritto_col_tetto_in_memoria_h3(env,
                                                                                  monkeypatch):
    """G3 + 5ª revisione H3: con lo stato non scrivibile niente ciclo (tetto in memoria del
    processo), ma il NO si riscrive lo stesso e l'operatore lo sa."""
    h = _mergiata(env)
    h.scritti.clear()
    h.ids = [60]                                       # il NO 60, poi le riscritture 99
    c.rispondi_merge("no 412", env, http=h)
    no_id = [x for x in c._comandi(env) if x["azione"] == "NO"][0]["id"]
    h.codici[("GET", f"/issues/comments/{no_id}")] = 404
    monkeypatch.setattr(c, "_scrivi_stato", lambda *a: False)
    inv = Invia()
    for _ in range(3):
        c.controlla_esiti(env, http=h, invia=inv, adesso=datetime.now(timezone.utc))
    assert len(h.scritti) == 2                         # il NO e UNA riscrittura
    assert sum("non riesco a salvare lo stato" in t for t in inv.testi) == 1
    assert sum("cancellato o modificato" in t for t in inv.testi) == 1
    dopo = datetime.now(timezone.utc) + timedelta(minutes=11)
    c.controlla_esiti(env, http=h, invia=inv, adesso=dopo)
    assert len(h.scritti) == 2         # R-933MV-2: il riscritto (id 99) è ricordato in memoria
    h.codici[("GET", "/issues/comments/99")] = 404     # ricancellato: si riscrive
    c.controlla_esiti(env, http=h, invia=inv, adesso=dopo + timedelta(minutes=11))
    assert len(h.scritti) == 3


def test_no_riscritto_fallito_si_riprova_dopo_10_minuti_g3(env):
    h = _mergiata(env)          # 5ª revisione H1: si difende il NO che ferma un MERGIA
    h.scritti.clear()
    c.rispondi_merge("no 412", env, http=h)
    no_id = [x for x in c._comandi(env) if x["azione"] == "NO"][0]["id"]
    h.codici[("GET", f"/issues/comments/{no_id}")] = 404
    h.codice_commento = 500                            # la riscrittura fallisce
    inv = Invia()
    for _ in range(3):
        c.controlla_esiti(env, http=h, invia=inv, adesso=datetime.now(timezone.utc))
    assert len(h.scritti) == 2                         # il NO e UN tentativo di riscrittura
    dopo = datetime.now(timezone.utc) + timedelta(minutes=11)
    c.controlla_esiti(env, http=h, invia=inv, adesso=dopo)
    assert len(h.scritti) == 3                         # dopo 10 minuti si riprova


def test_no_riscritto_e_ricancellato_si_riscrive_al_giro_dopo_r930mv_1(env):
    h = _mergiata(env)
    h.scritti.clear()
    h.ids = [50, 99, 100]
    c.rispondi_merge("no 412", env, http=h)
    no_id = [x for x in c._comandi(env) if x["azione"] == "NO"][0]["id"]
    h.codici[("GET", f"/issues/comments/{no_id}")] = 404
    inv = Invia()
    c.controlla_esiti(env, http=h, invia=inv, adesso=datetime.now(timezone.utc))
    assert len(h.scritti) == 2                         # riscritto (id 99)
    h.codici[("GET", "/issues/comments/99")] = 404     # cancellato di nuovo
    c.controlla_esiti(env, http=h, invia=inv, adesso=datetime.now(timezone.utc))
    assert len(h.scritti) == 3


# ---- 5ª revisione di sicurezza #435 (4/12): H1, H3, H4, H6 ----

def _reg(n, pr, azione, il, cid=None):
    x = {"richiesta": n, "quando": "q", "pr": pr, "azione": azione, "il": il}
    if cid is not None:
        x["id"] = cid
    return x


def test_coppie_da_difendere_per_coppia_e_non_per_riga_h1():
    ora = datetime(2026, 12, 4, 12, 0, tzinfo=timezone.utc)
    t = "2026-12-04T10:00:00Z"
    dati = [_reg(1, 540, "MERGIA", t), _reg(1, 540, "NO", t, 11)]
    # 30 «no» su altre PR, senza MERGIA: non contano e non fanno uscire la coppia giusta
    dati += [_reg(100 + i, 600 + i, "NO", t, 200 + i) for i in range(30)]
    coppie = c.coppie_da_difendere(dati, ora)
    assert list(coppie) == [(1, 540)] and coppie[(1, 540)]["id"] == 11


def test_no_seguito_da_un_mergia_nuovo_si_difende_lo_stesso_r933mv_1():
    ora = datetime(2026, 12, 4, 12, 0, tzinfo=timezone.utc)
    dati = [_reg(1, 540, "MERGIA", "2026-12-04T09:00:00Z"),
            _reg(1, 540, "NO", "2026-12-04T10:00:00Z", 11),
            _reg(1, 540, "MERGIA", "2026-12-04T11:00:00Z")]    # ripensamento su un esito nuovo
    # R-933MV-1: chi cancella l'ESITO nuovo e il NO farebbe tornare valido il MERGIA vecchio
    assert c.coppie_da_difendere(dati, ora)[(1, 540)]["id"] == 11
    vecchi = [_reg(1, 540, "MERGIA", "2026-11-20T09:00:00Z"),
              _reg(1, 540, "NO", "2026-11-20T10:00:00Z", 11)]   # oltre 8 giorni: scaduto
    assert c.coppie_da_difendere(vecchi, ora) == {}


def test_il_no_giusto_si_difende_anche_dopo_tanti_altri_no_h1(env):
    h = _mergiata(env)
    c.rispondi_merge("no 412", env, http=h)
    no_id = [x for x in c._comandi(env) if x["azione"] == "NO"][0]["id"]
    adesso = c._iso(datetime.now(timezone.utc))
    altri = [_reg(100 + i, 600 + i, "NO", adesso, 300 + i) for i in range(25)]
    c._scrivi_comandi(env, c._comandi(env) + altri)
    h.scritti.clear()
    h.codici[("GET", f"/issues/comments/{no_id}")] = 404
    inv = Invia()
    c.controlla_esiti(env, http=h, invia=inv, adesso=datetime.now(timezone.utc))
    assert _no_su(h, 7) and any("cancellato o modificato il tuo «no 412»" in t for t in inv.testi)


def test_oltre_il_tetto_delle_coppie_un_avviso_h1(env, monkeypatch):
    monkeypatch.setattr(c, "COPPIE_MAX", 1)
    h = _mergiata(env)
    c.rispondi_merge("no 412", env, http=h)
    adesso = c._iso(datetime.now(timezone.utc))
    c._scrivi_comandi(env, c._comandi(env) + [_reg(8, 413, "MERGIA", adesso),
                                              _reg(8, 413, "NO", adesso, 77)])
    inv = Invia()
    c.controlla_esiti(env, http=h, invia=inv, adesso=datetime.now(timezone.utc))
    c.controlla_esiti(env, http=h, invia=inv, adesso=datetime.now(timezone.utc))
    assert sum("non riesco a ricontrollarli tutti" in t for t in inv.testi) == 1


def test_riscrittura_a_ogni_giro_ma_un_avviso_all_ora_h4(env):
    h = _mergiata(env)
    h.ids = [10, 20, 30, 40, 50]
    c.rispondi_merge("no 412", env, http=h)
    h.scritti.clear()
    inv = Invia()
    ora = datetime.now(timezone.utc)
    for giro in range(4):                             # l'attaccante cancella ogni NO
        for cid in (10, 20, 30, 40):
            h.codici[("GET", f"/issues/comments/{cid}")] = 404
        c.controlla_esiti(env, http=h, invia=inv, adesso=ora + timedelta(minutes=5 * giro))
    assert len(h.scritti) == 4                         # riscritto a ogni giro
    assert sum("cancellato o modificato" in t for t in inv.testi) == 1
    h.codici[("GET", "/issues/comments/50")] = 404
    c.controlla_esiti(env, http=h, invia=inv, adesso=ora + timedelta(minutes=70))
    assert sum("cancellato o modificato" in t for t in inv.testi) == 2   # dopo un'ora, di nuovo


def test_versioni_ricordate_30_giorni_allarme_anche_dopo_una_settimana_h6(env):
    h, inv = HttpCommenti(), Invia()
    h.commenti = [_commento(1, _esito_pulito(pr=412))]
    _due_controlli(env, h, inv, adesso=datetime.now(timezone.utc))
    h.commenti.append(_commento(2, _p412(SHA_ESITO[:16] + "b" * 24),
                                quando="2026-11-26T15:20:00Z"))
    dopo = datetime.now(timezone.utc) + timedelta(days=8)
    c.controlla_esiti(env, http=h, invia=inv, adesso=dopo)
    assert "ATTENZIONE" in inv.testi[-1] and "Vuoi che la mergi" not in inv.testi[-1]


def test_stato_salvato_una_volta_poi_non_piu_niente_ciclo_r934mv_1(env, monkeypatch):
    """Lo stato si salva alla prima riscrittura (60→100) e poi non più; il 100 viene
    cancellato UNA volta: una sola riscrittura, poi Gas controlla quella nuova (in memoria)."""
    h = _mergiata(env)
    h.scritti.clear()
    h.ids = [60, 100, 112, 113, 114]
    c.rispondi_merge("no 412", env, http=h)
    h.codici[("GET", "/issues/comments/60")] = 404
    ora = datetime.now(timezone.utc)
    inv = Invia()
    c.controlla_esiti(env, http=h, invia=inv, adesso=ora)          # 60 → 100, stato salvato
    assert len(h.scritti) == 2
    monkeypatch.setattr(c, "_scrivi_stato", lambda *a: False)
    h.codici[("GET", "/issues/comments/100")] = 404                 # cancellato una volta
    for giro in range(1, 13):                                       # due ore
        c.controlla_esiti(env, http=h, invia=inv, adesso=ora + timedelta(minutes=11 * giro))
    assert len(h.scritti) == 3                                      # una sola riscrittura (112)


# ---- verifica bot #435 V-1 (6/12): frasi normali non sono comandi ----

@pytest.mark.parametrize("frase", ["no 3 volte", "no 5 minuti", "no 10 euro", "mergia 2 volte",
                                   "mergia 412 K7Q2M", "mergia 412 ABCDEF", "no 412 K7Q3M",
                                   "non mergiare 412 adesso"])
def test_frasi_normali_non_sono_comandi_bot435_v1(frase):
    assert e.comando_operatore(frase) is None and e.codice_del_comando(frase) is None


def test_codice_solo_dopo_mergia_e_con_l_alfabeto_giusto_bot435_v1():
    codice = c._nuovo_codice()
    assert len(codice) == e.CODICE_LUNGHEZZA and set(codice) <= set(e.CODICE_ALFABETO)
    assert e.comando_operatore(f"mergia 412 {codice}") == ("MERGIA", 412)
    assert e.codice_del_comando(f"mergiala la pr #412 {codice.lower()}!") == codice
    assert e.comando_operatore("non mergiare la PR #412.") == ("NO", 412)
    assert c.CODICE_ALFABETO == e.CODICE_ALFABETO and c.CODICE_LUNGHEZZA == e.CODICE_LUNGHEZZA


# ---- verifica bot #445 V-1 e V-3 (6/12): la forma larga per una PR viva non va al modello ----

@pytest.mark.parametrize("frase", ["no 412 aspetta", "no 412 fermati!", "non mergiare la PR 412 per favore"])
def test_no_largo_per_una_pr_viva_scrive_il_no_bot445_v1(env, frase):
    h = _con_domanda(env)
    assert "NON mergiare" in c.rispondi_merge(frase, env, http=h)
    assert _az(h.scritti[-1][1]) == ("NO", 412)
    assert c.e_comando_merge(frase, env) and not c.e_comando_merge(frase)


def test_mergia_largo_per_una_pr_viva_risposta_fissa_bot445_v1(env):
    h = _con_domanda(env)
    out = c.rispondi_merge("mergia 412 subito", env, http=h)
    assert "scrivi solo «mergia 412»" in out and h.scritti == []


def test_frase_normale_senza_pr_viva_resta_frase_bot445_v1(env):
    h = _con_domanda(env)                     # domanda per la 412, non per la 3
    assert c.rispondi_merge("no 3 volte", env, http=h) is None and h.scritti == []
    assert not c.e_comando_merge("no 3 volte", env)


def test_a_voce_la_forma_larga_bot445_v3(env):
    _con_domanda(env)
    assert "«sì»" in c.merge_a_voce("no 412 aspetta", env, "tg:5", ora=1.0, mittente=5)
    assert "per scritto" in c.merge_a_voce("mergia 412 adesso", env, "tg:6", ora=1.0, mittente=6)
    assert c.merge_a_voce("no 3 volte", env, "tg:7", ora=1.0, mittente=7) is None


def test_cablaggio_della_forma_larga_bot_e_voce_r941mv_1(env, monkeypatch):
    """R-941MV-1: la forma larga per una PR viva passa dagli stessi controlli dei comandi
    esatti (messaggio nuovo, mittente ammesso, vocale fidato, niente merge dal Mac)."""
    import modules.telegram.bot as bot
    h = _con_domanda(env)
    h.scritti.clear()
    monkeypatch.setattr(c, "_http", h)
    testi = []
    monkeypatch.setattr(bot, "_send_text", lambda base, chat, t, *a, **k: testi.append(t))

    class K:
        root = env

        def run_turn(self, *a, **k):
            raise AssertionError("il modello non deve partire")
    # messaggio modificato: niente NO
    bot._handle_update("https://x", {"update_id": 1, "edited_message": {
        "chat": {"id": 5}, "from": {"id": 5}, "text": "no 412 aspetta"}}, {5}, K())
    assert "messaggio modificato" in testi[-1] and h.scritti == []
    # un altro membro: niente NO
    bot._handle_update("https://x", {"update_id": 2, "message": {
        "chat": {"id": 5}, "from": {"id": 9}, "text": "no 412 aspetta"}}, {5}, K())
    assert testi[-1] == bot._COMANDO_SOLO_TUO and h.scritti == []
    # vocale non fidato
    bot._gestisci_parlato("https://x", 5, "mergia 412 adesso", K(), comandi_ok=False, mittente=9)
    assert bot._COMANDO_SOLO_TUO in testi[-1] and h.scritti == []
    # dal Mac: solo su Telegram
    v = _handler_con_root(env)
    assert v._annulla_richiesta("no 412 aspetta") == c.RISPOSTA_SOLO_TELEGRAM
    assert v._annulla_richiesta("mergia 412 subito") == c.RISPOSTA_SOLO_TELEGRAM
    assert v._merge_dal_mac("no 412 aspetta")             # R-942MV-1: anche il seguito a voce
    # dal mittente ammesso il NO si scrive
    bot._handle_update("https://x", {"update_id": 3, "message": {
        "chat": {"id": 5}, "from": {"id": 5}, "text": "no 412 aspetta"}}, {5}, K())
    assert "NON mergiare" in testi[-1] and _az(h.scritti[-1][1]) == ("NO", 412)
