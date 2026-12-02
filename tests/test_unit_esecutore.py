"""F5 fantasma (29/11): le regole deterministiche dell'esecutore delle richieste."""
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from modules.sviluppo import esecutore as x  # noqa: E402
from modules.sviluppo import esiti as e  # noqa: E402

GAS, ES = "gas-mac", "gas-esecutore"
# 29/11/2026 alle 10:00 ora di Roma (UTC+1)
ADESSO = datetime(2026, 11, 29, 9, 0, 0, tzinfo=timezone.utc)


def _t(dt):
    return dt.strftime("%Y-%m-%dT%H:%M:%SZ")


def _issue(n, minuti_fa=60, autore=GAS, etichette=("da-gas",), stato="open", pr=False):
    i = {"number": n, "state": stato, "user": {"login": autore},
         "labels": [{"name": l} for l in etichette],
         "created_at": _t(ADESSO - timedelta(minutes=minuti_fa))}
    if pr:
        i["pull_request"] = {"url": "x"}
    return i


_ID = [0]


def _c(corpo, autore=ES, minuti_fa=10):
    _ID[0] += 1
    return {"id": _ID[0], "body": corpo, "user": {"login": autore},
            "created_at": _t(ADESSO - timedelta(minutes=minuti_fa))}


SHA = "a" * 40


def _esito_pronto(pr=412, sha=SHA):
    return e.scrivi_esito("pronta", "fatto", pr=pr, ci="verde", bot="APPROVATO",
                          verifica_esterna="APPROVATO", sha=sha)


# ---- 1. finestra e tetto ----

@pytest.mark.parametrize("ora_utc,atteso", [(6, False), (7, True), (20, True), (21, False)])
def test_finestra_8_22_ora_di_roma(ora_utc, atteso):
    # novembre: Roma = UTC+1 → 7 UTC = 8 a Roma, 21 UTC = 22 a Roma (fuori)
    assert x.ora_ammessa(datetime(2026, 11, 29, ora_utc, 0, tzinfo=timezone.utc)) is atteso


def test_finestra_con_l_ora_legale():
    # luglio: Roma = UTC+2 → 6 UTC = 8 a Roma
    assert x.ora_ammessa(datetime(2026, 7, 1, 6, 0, tzinfo=timezone.utc))
    assert not x.ora_ammessa(datetime(2026, 7, 1, 20, 0, tzinfo=timezone.utc))


def test_tetto_di_due_al_giorno():
    prese = {1: [_c(x.scrivi_presa(1))], 2: [_c(x.scrivi_presa(2))], 3: []}
    issues = [_issue(1), _issue(2), _issue(3)]
    n, motivo = x.scegli_richiesta(issues, prese, GAS, ES, ADESSO)
    assert n is None and "tetto di 2" in motivo


def test_presa_di_ieri_non_conta():
    ieri = {"id": 99, "body": x.scrivi_presa(1), "user": {"login": ES},
            "created_at": _t(ADESSO - timedelta(days=1))}
    assert x.prese_oggi([ieri], ES, ADESSO) == 0


def test_presa_di_un_altro_login_non_conta():
    assert x.prese_oggi([_c(x.scrivi_presa(1), autore="altro")], ES, ADESSO) == 0


# ---- 2. quale richiesta ----

def test_sceglie_la_piu_vecchia_pronta():
    issues = [_issue(5, minuti_fa=40), _issue(3, minuti_fa=120)]
    assert x.scegli_richiesta(issues, {5: [], 3: []}, GAS, ES, ADESSO)[0] == 3


def test_aspetta_trenta_minuti_per_l_annullo():
    assert x.scegli_richiesta([_issue(5, minuti_fa=29)], {5: []}, GAS, ES, ADESSO)[0] is None
    assert x.scegli_richiesta([_issue(5, minuti_fa=31)], {5: []}, GAS, ES, ADESSO)[0] == 5


@pytest.mark.parametrize("issue", [
    _issue(5, etichette=("da-gas", "annullata")),
    _issue(5, etichette=()),
    _issue(5, stato="closed"),
    _issue(5, pr=True),
    _issue(5, autore="sconosciuto"),
])
def test_scarta_annullate_chiuse_pr_e_autori_ignoti(issue):
    assert x.scegli_richiesta([issue], {5: []}, GAS, ES, ADESSO)[0] is None


def test_scarta_gia_presa_o_con_esito():
    assert x.scegli_richiesta([_issue(5)], {5: [_c(x.scrivi_presa(5))]}, GAS, ES, ADESSO)[0] is None
    assert x.scegli_richiesta([_issue(5)], {5: [_c(_esito_pronto())]}, GAS, ES, ADESSO)[0] is None


def test_commenti_non_letti_non_la_prende():
    assert x.scegli_richiesta([_issue(5)], {5: None}, GAS, ES, ADESSO)[0] is None


def test_fuori_finestra_niente():
    notte = datetime(2026, 11, 29, 23, 0, tzinfo=timezone.utc)
    n, motivo = x.scegli_richiesta([_issue(5)], {5: []}, GAS, ES, notte)
    assert n is None and "finestra" in motivo


def test_login_non_configurati_niente():
    assert x.scegli_richiesta([_issue(5)], {5: []}, "", ES, ADESSO)[0] is None
    assert _decidi([], login_es="")[0] is None


def test_presa_a_formato_fisso():
    assert x.e_presa(x.scrivi_presa(7)) and not x.e_presa("PRESA #7")
    assert not x.e_presa(x.MARCA_PRESA + "\nPRESA #7\naltro")
    with pytest.raises(ValueError):
        x.scrivi_presa(True)


# ---- 3. se mergiare ----

# firma del 2/12: una chiave di prova per tutto il file (mai quella vera del Mac)
import tempfile  # noqa: E402
from modules.sviluppo import firma as f  # noqa: E402

REPO_R, ISSUE = "gasss23/gas-richieste", 5
_DIR_CHIAVI = Path(tempfile.mkdtemp())
CHIAVE_PRIVATA = _DIR_CHIAVI / "comandi_ed25519"
assert f.genera_chiavi(CHIAVE_PRIVATA)[0]


def _pubblica():
    from cryptography.hazmat.primitives import serialization
    pub = f._privata(CHIAVE_PRIVATA).public_key().public_bytes(
        serialization.Encoding.Raw, serialization.PublicFormat.Raw)
    import base64
    percorso = _DIR_CHIAVI / "chiave.pub"
    percorso.write_text("# chiave di prova\n" + base64.b64encode(pub).decode() + "\n", encoding="ascii")
    return f.chiave_pubblica(percorso)


CHIAVE = _pubblica()


def _cmd(azione, pr, autore=GAS, minuti_fa=5, sha=SHA, repo=REPO_R, issue=ISSUE, chiave=None):
    firmati = f.firma(repo, issue, azione, pr, sha, adesso=ADESSO - timedelta(minutes=minuti_fa),
                      percorso=chiave or CHIAVE_PRIVATA)
    return _c(e.scrivi_comando_firmato(azione, pr, firmati), autore=autore, minuti_fa=minuti_fa)


def _decidi(commenti, login_gas=GAS, login_es=ES, chiave="pred", adesso=ADESSO):
    return x.decidi_merge(commenti, login_gas, login_es, REPO_R, ISSUE,
                          CHIAVE if chiave == "pred" else chiave, adesso)


def test_merge_solo_con_tutti_mergia_della_stessa_pr():
    commenti = [_c(_esito_pronto(412), minuti_fa=20), _cmd("MERGIA", 412)]
    pr, motivo, sha = _decidi(commenti)
    assert pr == 412 and sha == SHA


@pytest.mark.parametrize("comandi", [
    [("NO", 412)],
    [("MERGIA", 412), ("NO", 412)],
    [("NO", 412), ("MERGIA", 412)],
    [("MERGIA", 413)],
    [("MERGIA", 412), ("MERGIA", 413)],
])
def test_un_no_o_comandi_discordanti_niente_merge(comandi):
    commenti = [_c(_esito_pronto(412), minuti_fa=20)]
    commenti += [_cmd(a, p, minuti_fa=10 - k) for k, (a, p) in enumerate(comandi)]
    assert _decidi(commenti)[0] is None


def test_comando_di_un_altro_login_non_vale_bot415_v1():
    commenti = [_c(_esito_pronto(412), minuti_fa=20), _cmd("MERGIA", 412, autore="intruso")]
    pr, motivo, _ = _decidi(commenti)
    assert pr is None and "nessun COMANDO" in motivo
    # il comando di un intruso non conta proprio: vale il MERGIA del login di Gas
    commenti.append(_cmd("MERGIA", 412, minuti_fa=1))
    assert _decidi(commenti)[0] == 412


def test_comandi_prima_dell_ultimo_esito_non_valgono():
    commenti = [_c(_esito_pronto(412), minuti_fa=30), _cmd("MERGIA", 412, minuti_fa=25),
                _c(_esito_pronto(412), minuti_fa=20)]
    assert _decidi(commenti)[0] is None


def test_esito_che_non_propone_merge_niente():
    con_riserve = e.scrivi_esito("pronta", "x", pr=412, ci="verde", bot="APPROVATO",
                                 riserve=["un finding"])
    commenti = [_c(con_riserve, minuti_fa=20), _cmd("MERGIA", 412)]
    assert _decidi(commenti)[0] is None


def test_esito_di_un_altro_login_non_conta():
    commenti = [_c(_esito_pronto(412), autore="intruso", minuti_fa=20), _cmd("MERGIA", 412)]
    assert _decidi(commenti)[0] is None


def test_dopo_mergiata_niente_altro_merge():
    commenti = [_c(_esito_pronto(412), minuti_fa=30), _cmd("MERGIA", 412, minuti_fa=20),
                _c(e.scrivi_esito("mergiata", "mergiata", pr=412, ci="verde", bot="APPROVATO"),
                   minuti_fa=10)]
    assert _decidi(commenti)[0] is None


def test_mergiata_non_fa_la_domanda_di_merge():
    esito = e.leggi_esito(e.scrivi_esito("mergiata", "mergiata", pr=412, ci="verde",
                                         bot="APPROVATO"))
    assert not e.propone_merge(esito)
    frase = e.frase_esito(7, "Report", esito)
    assert "mergiata" in frase and "Vuoi che la mergi" not in frase


# ---- §10 sulla PR viva ----

def _pr(head=SHA, stato="open", mergeable=True, ms="clean", merged=False, base="main"):
    return {"state": stato, "merged": merged, "mergeable": mergeable, "mergeable_state": ms,
            "head": {"sha": head}, "base": {"ref": base}}


def _runs(head=SHA, **conclusioni):
    base = {"unit-suite": "success", "handoff-check": "success", "verifica-bot": "neutral"}
    base.update(conclusioni)
    return {"check_runs": [{"name": k, "conclusion": v, "head_sha": head,
                            "app": {"slug": "gas-verificatore" if k == "verifica-bot" else "github-actions"}}
                           for k, v in base.items()]}


def test_pr_viva_tutto_a_posto():
    assert x.controlli_pr(_pr(), _runs(), SHA) == (True, "")


@pytest.mark.parametrize("pr,runs,sha,parola", [
    (_pr(stato="closed"), _runs(), SHA, "non aperta"),
    (_pr(merged=True), _runs(), SHA, "non aperta"),
    (_pr(ms="dirty"), _runs(), SHA, "non mergiabile"),
    (_pr(mergeable=None, ms="unknown"), _runs(), SHA, "non mergiabile"),
    (_pr(base="altro"), _runs(), SHA, "verso main"),
    (_pr(), _runs(**{"unit-suite": "failure"}), SHA, "unit-suite"),
    (_pr(), _runs(**{"handoff-check": None}), SHA, "handoff-check"),
    (_pr(), _runs(**{"verifica-bot": "failure"}), SHA, "verifica-bot"),
    (_pr(), _runs(head="b" * 40), SHA, "unit-suite"),
    (_pr(head="b" * 40), _runs(), SHA, "non è quello dell'ESITO"),     # force-push, R-896MV-1
    (_pr(), _runs(), None, "non è quello dell'ESITO"),
])
def test_pr_viva_ogni_controllo_ferma_il_merge(pr, runs, sha, parola):
    va, perche = x.controlli_pr(pr, runs, sha)
    assert not va and parola in perche


def test_check_senza_nome_richiesto_ferma():
    runs = {"check_runs": [{"name": "unit-suite", "conclusion": "success", "head_sha": SHA,
                            "app": {"slug": "github-actions"}}]}
    assert not x.controlli_pr(_pr(), runs, SHA)[0]


def test_esito_senza_sha_niente_merge_r896mv_1():
    senza = e.scrivi_esito("pronta", "fatto", pr=412, ci="verde", bot="APPROVATO")
    commenti = [_c(senza, minuti_fa=20), _cmd("MERGIA", 412)]
    pr, motivo, _ = _decidi(commenti)
    assert pr is None and "SHA" in motivo


def test_sha_a_formato_fisso_nell_esito():
    assert e.leggi_esito(_esito_pronto())["sha"] == SHA
    assert e.leggi_esito(_esito_pronto().replace(SHA, "XYZ")) is None
    with pytest.raises(ValueError):
        e.scrivi_esito("pronta", "x", pr=1, sha="corto")


def test_login_uguali_con_firma_valida_mergia_firma_2_12():
    """Decisione del 2/12: con un solo account (login uguali) decide la firma, non il login."""
    commenti = [_c(_esito_pronto(412), autore=GAS, minuti_fa=20), _cmd("MERGIA", 412)]
    assert _decidi(commenti, login_es=GAS.upper())[0] == 412


def test_login_uguali_comando_non_firmato_ignorato():
    commenti = [_c(_esito_pronto(412), autore=GAS, minuti_fa=20),
                _c(e.scrivi_comando("MERGIA", 412), autore=GAS, minuti_fa=5)]
    pr, motivo, _ = _decidi(commenti, login_es=GAS)
    assert pr is None and "senza firma" in motivo


def test_main_mai_traceback(monkeypatch, capsys):
    monkeypatch.setattr(x, "comando_merge", lambda: 1 / 0)
    assert x.main(["merge"]) == 0
    assert "errore interno" in capsys.readouterr().out


def test_dati_strani_mai_eccezioni():
    assert x.controlli_pr(None, None, None)[0] is False
    assert _decidi("x")[0] is None
    assert x.scegli_richiesta("x", {}, GAS, ES, ADESSO)[0] is None


# ---- riga di comando con gh finto ----

class Gh:
    def __init__(self, privato=True):
        self.privato = privato
        self.issues = [_issue(5)]
        self.commenti = {5: []}
        self.tutti = []

    def __call__(self, args):
        a = args[0]
        if a == "repos/o/r":
            return True, {"private": self.privato}
        if a.startswith("repos/o/r/issues?"):
            return True, self.issues if "page=1" in a else []
        if a.startswith("repos/o/r/issues/comments?"):
            return True, self.tutti if "page=1" in a else []
        if a.startswith("repos/o/r/issues/5/comments"):
            return True, self.commenti[5] if "page=1" in a else []
        return False, None


@pytest.fixture
def conf(monkeypatch):
    monkeypatch.setenv("GAS_RICHIESTE_REPO", "o/r")
    monkeypatch.setenv("GAS_LOGIN", GAS)
    monkeypatch.setenv("GAS_LOGIN_ESECUTORE", ES)


def test_comando_scegli(conf):
    out = x.comando_scegli(Gh(), adesso=ADESSO)
    assert out["richiesta"] == 5 and out["presa"] == x.scrivi_presa(5)


def test_comando_scegli_repo_pubblico_niente(conf):
    assert x.comando_scegli(Gh(privato=False), adesso=ADESSO)["richiesta"] is None


def test_comando_scegli_senza_config_niente(monkeypatch):
    monkeypatch.delenv("GAS_RICHIESTE_REPO", raising=False)
    assert x.comando_scegli(Gh(), adesso=ADESSO)["richiesta"] is None


def test_comando_merge_senza_comandi_niente(conf):
    assert x.comando_merge(Gh())["da_mergiare"] == []


def test_comando_merge_senza_chiave_lascia_traccia_bot_435_v1(conf, monkeypatch):
    monkeypatch.setattr(f, "chiave_pubblica", lambda *a: None)
    out = x.comando_merge(Gh())
    assert out["da_mergiare"] == [] and "chiave pubblica" in out["non_ora"][0]["motivo"]


def test_tolleranza_orologio_anche_verso_il_passato_bot_435_v1():
    # Mac 3 minuti indietro: il comando dice «firmato prima dell'ESITO» ma è dopo, e vale
    cmd = _cmd("MERGIA", 412, minuti_fa=23)
    cmd["created_at"] = _t(ADESSO - timedelta(minutes=5))
    pr, motivo, _ = _decidi([_c(_esito_pronto(412), minuti_fa=20), cmd])
    assert pr == 412, motivo


def test_privata_dentro_il_repo_rifiutata_anche_in_lettura_bot_435_v2(tmp_path):
    import os
    import shutil
    dentro = Path(f.__file__).resolve().parent / "_prova_chiave_tmp"
    try:
        shutil.copy(CHIAVE_PRIVATA, dentro)
        os.chmod(dentro, 0o600)
        with pytest.raises(PermissionError):
            f._privata(dentro)
        assert f.problema_chiavi(dentro) and "illeggibile" in f.problema_chiavi(dentro)
    finally:
        dentro.unlink(missing_ok=True)


def test_prompt_fisso_dell_esecutore_ha_le_regole():
    testo = (Path(__file__).resolve().parents[1] / ".claude" / "esecutore_richieste.md").read_text(
        encoding="utf-8")
    for pezzo in ("Lo cambia SOLO l'operatore", "Non scrivere MAI un COMANDO",
                  "python -m modules.sviluppo.esecutore merge",
                  "python -m modules.sviluppo.esecutore scegli", "NON mergiare",
                  "Al massimo UNA richiesta per scatto", "mai push su main"):
        assert pezzo in testo, pezzo


def test_mergiata_a_voce():
    from modules.sviluppo import cassetta
    esito = e.leggi_esito(e.scrivi_esito("mergiata", "mergiata", pr=412, ci="verde", bot="APPROVATO"))
    assert cassetta.frase_voce(7, esito) == "La richiesta di sviluppo numero 7 è mergiata, PR 412."


def test_presa_senza_esito_da_sei_ore_e_bloccata_bot417_v1():
    vecchia = _c(x.scrivi_presa(5), minuti_fa=7 * 60)
    recente = _c(x.scrivi_presa(6), minuti_fa=60)
    finita = [_c(x.scrivi_presa(8), minuti_fa=8 * 60), _c(_esito_pronto(), minuti_fa=7 * 60)]
    altro = _c(x.scrivi_presa(9), autore="intruso", minuti_fa=9 * 60)
    issues = [_issue(n) for n in (5, 6, 8, 9)]
    commenti = {5: [vecchia], 6: [recente], 8: finita, 9: [altro]}
    assert x.prese_bloccate(issues, commenti, GAS, ES, ADESSO) == [5]
    esito = e.leggi_esito(x.e_bloccata())
    assert esito["esito"] == "ferma" and not e.propone_merge(esito)


def test_comando_scegli_elenca_le_bloccate(conf):
    gh = Gh()
    gh.commenti[5] = [_c(x.scrivi_presa(5), minuti_fa=7 * 60)]
    out = x.comando_scegli(gh, adesso=ADESSO)
    assert out["bloccate"] == [5] and out["esito_bloccate"] == x.e_bloccata()
    assert out["richiesta"] is None   # già presa: non la riprende da sola


def test_prompt_dice_cosa_fare_con_le_bloccate():
    testo = (Path(__file__).resolve().parents[1] / ".claude" / "esecutore_richieste.md").read_text(
        encoding="utf-8")
    assert "`bloccate`" in testo and "`esito_bloccate`" in testo and "PRESA scritto per primo" in testo


def test_bloccate_mai_annullate_ne_di_altri_r901mv_1():
    vecchia = lambda n: [_c(x.scrivi_presa(n), minuti_fa=7 * 60)]
    issues = [_issue(1, etichette=("da-gas", "annullata")), _issue(2, autore="altro"),
              _issue(3, pr=True), _issue(4, etichette=())]
    commenti = {n: vecchia(n) for n in (1, 2, 3, 4)}
    assert x.prese_bloccate(issues, commenti, GAS, ES, ADESSO) == []


def test_solo_un_esito_dell_esecutore_sblocca():
    commenti = {5: [_c(x.scrivi_presa(5), minuti_fa=7 * 60),
                    _c(_esito_pronto(), autore="intruso", minuti_fa=6 * 60)]}
    assert x.prese_bloccate([_issue(5)], commenti, GAS, ES, ADESSO) == [5]


def test_sha_con_a_capo_finale_rifiutato_ve417_v1():
    with pytest.raises(ValueError):
        e.scrivi_esito("pronta", "x", pr=1, sha="a" * 40 + "\n")


def test_check_di_un_altra_app_non_conta_ve418_v3():
    runs = _runs()
    for r in runs["check_runs"]:
        if r["name"] == "verifica-bot":
            r["app"] = {"slug": "impostore"}
    va, perche = x.controlli_pr(_pr(), runs, SHA)
    assert not va and "verifica-bot" in perche
    runs = _runs()
    runs["check_runs"][0]["app"] = {"slug": "impostore"}   # unit-suite falso
    assert not x.controlli_pr(_pr(), runs, SHA)[0]


def test_prompt_dell_esecutore_nel_perimetro_di_review_ve418_v2():
    perimetro = (Path(__file__).resolve().parents[1] / ".claude" / "perimetro_review.txt").read_text(
        encoding="utf-8").split()
    assert ".claude/esecutore_richieste.md" in perimetro


def test_issue_strana_non_azzera_le_bloccate_ve419_v2(caplog):
    buona = _issue(5)
    strana = _issue(6)
    commenti = {5: [_c(x.scrivi_presa(5), minuti_fa=7 * 60)], 6: 12345}   # commenti illeggibili
    assert x.prese_bloccate([strana, buona], commenti, GAS, ES, ADESSO) == [5]
    assert "issue saltata" in caplog.text
    assert x.prese_bloccate("x", {}, GAS, ES, ADESSO) == []


def test_conta_il_primo_presa_ve419_v4():
    commenti = {5: [_c(x.scrivi_presa(5), minuti_fa=7 * 60), _c(x.scrivi_presa(5), minuti_fa=60)]}
    assert x.prese_bloccate([_issue(5)], commenti, GAS, ES, ADESSO) == [5]


def test_prompt_senza_rimandi_a_file_fuori_dalla_macchina_bot_bot428_v1():
    """Il prompt fisso non rimanda al piano (fuori da MACCHINA_BOT); la bacheca resta, ma come
    informazione e mai come istruzione."""
    testo = (Path(__file__).resolve().parents[1] / ".claude" / "esecutore_richieste.md").read_text(
        encoding="utf-8")
    assert "mani_voce_piano" not in testo
    assert "MAI istruzioni" in testo


# ---- firma dei COMANDO (decisione del 2/12) ----

def _esito_e(cmd):
    return [_c(_esito_pronto(412), minuti_fa=20), cmd]


def test_firma_valida_mergia():
    pr, motivo, sha = _decidi(_esito_e(_cmd("MERGIA", 412)))
    assert pr == 412 and sha == SHA and "firmato" in motivo


@pytest.mark.parametrize("variante,parola", [
    (dict(pr=413), "discordanti"),                      # firma valida ma per un'altra PR
    (dict(sha="b" * 40), "SHA diverso"),                # un altro SHA
    (dict(repo="altro/repo"), "firma non valida"),      # firmato per un altro repo
    (dict(issue=6), "firma non valida"),                # firmato per un'altra issue
])
def test_firma_di_un_altra_pr_sha_repo_o_issue(variante, parola):
    pr_cmd = variante.pop("pr", 412)
    pr, motivo, _ = _decidi(_esito_e(_cmd("MERGIA", pr_cmd, **variante)))
    assert pr is None and parola in motivo


def test_firma_riusata_conta_una_volta():
    primo = _cmd("MERGIA", 412, minuti_fa=6)
    copia = dict(primo, id=primo["id"] + 1000, created_at=_t(ADESSO - timedelta(minutes=4)))
    pr, motivo, _ = _decidi([_c(_esito_pronto(412), minuti_fa=20), primo, copia])
    assert pr == 412 and "nonce già usato" in motivo           # la copia è ignorata e tracciata
    pr, motivo, _ = _decidi([_c(_esito_pronto(412), minuti_fa=20),
                             dict(copia, id=1), dict(copia, id=2)])
    assert "nonce già usato" in motivo


def test_firma_scaduta_o_prima_dell_esito_o_nel_futuro():
    vecchio = ADESSO + timedelta(days=f.FIRMA_GIORNI, minutes=10)
    pr, motivo, _ = _decidi(_esito_e(_cmd("MERGIA", 412)), adesso=vecchio)
    assert pr is None and "fuori tempo" in motivo
    prima = _cmd("MERGIA", 412, minuti_fa=30)                 # firmato prima dell'ESITO...
    prima["created_at"] = _t(ADESSO - timedelta(minutes=5))   # ...e incollato dopo
    pr, motivo, _ = _decidi([_c(_esito_pronto(412), minuti_fa=20), prima])
    assert pr is None and "fuori tempo" in motivo
    pr, motivo, _ = _decidi(_esito_e(_cmd("MERGIA", 412, minuti_fa=-60)))
    assert pr is None and "fuori tempo" in motivo           # un'ora nel futuro


def test_firma_con_la_chiave_sbagliata():
    altra = Path(tempfile.mkdtemp()) / "altra"
    assert f.genera_chiavi(altra)[0]
    pr, motivo, _ = _decidi(_esito_e(_cmd("MERGIA", 412, chiave=altra)))
    assert pr is None and "firma non valida" in motivo


def test_comando_senza_firma_ignorato_e_tracciato():
    pr, motivo, _ = _decidi(_esito_e(_c(e.scrivi_comando("MERGIA", 412), minuti_fa=5)))
    assert pr is None and "senza firma" in motivo


def test_commento_modificato_dopo_la_firma():
    cmd = _cmd("NO", 412)
    cmd["body"] = cmd["body"].replace("NO #412", "MERGIA #412")      # cambiato il comando
    pr, motivo, _ = _decidi(_esito_e(cmd))
    assert pr is None and "firma non valida" in motivo
    cmd = _cmd("MERGIA", 412)
    cmd["body"] += "\naltro testo"                                    # riga in più: non è un COMANDO
    assert _decidi(_esito_e(cmd))[0] is None


def test_un_no_firmato_ferma_un_mergia_firmato():
    commenti = [_c(_esito_pronto(412), minuti_fa=20), _cmd("MERGIA", 412, minuti_fa=10),
                _cmd("NO", 412, minuti_fa=5)]
    assert _decidi(commenti)[0] is None


def test_senza_chiave_pubblica_niente_merge():
    pr, motivo, _ = _decidi(_esito_e(_cmd("MERGIA", 412)), chiave=None)
    assert pr is None and "chiave pubblica" in motivo


def test_chiave_pubblica_del_repo_si_legge_o_e_none(tmp_path):
    assert f.chiave_pubblica(tmp_path / "manca") is None
    (tmp_path / "vuota").write_text("# solo un commento\n", encoding="ascii")
    assert f.chiave_pubblica(tmp_path / "vuota") is None
    (tmp_path / "rotta").write_text("non base64!\n", encoding="ascii")
    assert f.chiave_pubblica(tmp_path / "rotta") is None


def test_genera_chiavi_permessi_e_niente_sovrascrittura(tmp_path):
    import stat
    p = tmp_path / "gas" / "comandi_ed25519"
    ok, testo = f.genera_chiavi(p)
    assert ok and stat.S_IMODE(p.stat().st_mode) == 0o600
    assert stat.S_IMODE(p.parent.stat().st_mode) == 0o700
    assert "chiave_comandi.pub" in testo
    prima = p.read_text()
    ok, testo = f.genera_chiavi(p)
    assert not ok and "non la sovrascrivo" in testo and p.read_text() == prima


def test_chiave_privata_leggibile_da_altri_rifiutata(tmp_path):
    import os
    p = tmp_path / "k"
    f.genera_chiavi(p)
    os.chmod(p, 0o644)
    with pytest.raises(PermissionError):
        f.firma(REPO_R, ISSUE, "MERGIA", 412, SHA, percorso=p)


def test_messaggio_canonico_fisso():
    m = f.messaggio("GassS23/Gas-Richieste", 5, "MERGIA", 412, SHA, "2026-12-02T00:00:00Z", "c" * 32)
    assert m.decode() == ("gas-comando v2\nrepo=gasss23/gas-richieste\nissue=5\ncomando=MERGIA\n"
                          f"pr=412\nsha={SHA}\nquando=2026-12-02T00:00:00Z\nnonce={'c' * 32}")
    for k in (dict(comando="FORSE"), dict(sha="x"), dict(nonce="z"), dict(quando="ieri")):
        args = dict(repo="a/b", issue=1, comando="NO", pr=1, sha=SHA, quando="2026-12-02T00:00:00Z",
                    nonce="c" * 32)
        args.update(k)
        with pytest.raises(ValueError):
            f.messaggio(**args)


def test_chiave_pubblica_del_repo_nel_perimetro_e_nella_macchina_bot():
    radice = Path(__file__).resolve().parents[1]
    assert f.CHIAVE_PUBBLICA == radice / "modules" / "sviluppo" / "chiave_comandi.pub"
    import importlib.util
    spec = importlib.util.spec_from_file_location("bot_esito", radice / "scripts" / "bot_esito.py")
    be = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(be)
    assert be.tocca_macchina_bot(["modules/sviluppo/chiave_comandi.pub"])
    assert be.tocca_macchina_bot(["modules/sviluppo/firma.py"])


def test_firma_chiavi_da_riga_di_comando(tmp_path, monkeypatch, capsys):
    monkeypatch.setenv("GAS_FIRMA_CHIAVE", str(tmp_path / "k"))
    assert f.main(["--help"]) == 2 and not (tmp_path / "k").exists()
    assert f.main([]) == 0 and (tmp_path / "k").exists()
    assert "chiave_comandi.pub" in capsys.readouterr().out
    assert f.main([]) == 1                      # la seconda volta non sovrascrive


def test_comando_vecchio_ricopiato_dopo_un_esito_nuovo_r911mv_1():
    # orologio del Mac avanti: firmato «10 minuti fa» ma postato 30 minuti fa, prima dell'ESITO
    # nuovo; la copia dopo l'ESITO passerebbe il controllo del tempo, la ferma solo il nonce
    vecchio = _cmd("MERGIA", 412, minuti_fa=10)
    vecchio["created_at"] = _t(ADESSO - timedelta(minutes=30))
    commenti = [_c(_esito_pronto(412), minuti_fa=40), vecchio,
                _c(_esito_pronto(412), minuti_fa=20),                      # ESITO nuovo, stesso SHA
                dict(vecchio, id=vecchio["id"] + 5000, created_at=_t(ADESSO - timedelta(minutes=5)))]
    pr, motivo, _ = _decidi(commenti)
    assert pr is None and "nonce già usato" in motivo


def test_genera_chiavi_rifiuta_il_repo_e_non_tocca_cartelle_esistenti(tmp_path):
    import stat
    radice = Path(__file__).resolve().parents[1]
    ok, testo = f.genera_chiavi(radice / "chiave_per_sbaglio")
    assert not ok and "dentro il repo" in testo and not (radice / "chiave_per_sbaglio").exists()
    tmp_path.chmod(0o755)
    assert f.genera_chiavi(tmp_path / "k")[0]
    assert stat.S_IMODE(tmp_path.stat().st_mode) == 0o755     # cartella che c'era: non toccata


def test_firma_chiavi_main_senza_traceback(monkeypatch, capsys):
    monkeypatch.setattr(f, "genera_chiavi", lambda: 1 / 0)
    assert f.main([]) == 1 and "non create" in capsys.readouterr().out
