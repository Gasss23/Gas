"""Bot Telegram come servizio launchd sul Mac (scripts/telegram/): plist, installa.sh,
spegni.sh, lucchetto «un solo bot» e SIGTERM come Ctrl-C in modules/telegram/bot.py.
launchctl, uname, plutil e pgrep sono finti (script in una cartella messa in testa al PATH):
il Mac vero non si prova qui."""
from __future__ import annotations

import os
import plistlib
import re
import shutil
import signal
import subprocess
import sys
import textwrap
import time
import types
from pathlib import Path

import pytest

import modules.telegram.bot as bot

REPO = Path(__file__).resolve().parents[1]
CARTELLA = REPO / "scripts" / "telegram"
PLIST = CARTELLA / "com.gas.telegram.plist"
INSTALLA = CARTELLA / "installa.sh"
SPEGNI = CARTELLA / "spegni.sh"
CHIAVE_FINTA = "123456789:AAFinta-chiave_del_bot_per_le_prove_000"


# ─────────────────────────────────────────────────────────── plist ──

def _plist() -> dict:
    with open(PLIST, "rb") as f:
        return plistlib.load(f)


def test_plist_valido_coi_segnaposto():
    p = _plist()
    assert p["Label"] == "com.gas.telegram"
    assert p["WorkingDirectory"] == "CARTELLA_GAS"
    assert p["StandardOutPath"] == p["StandardErrorPath"] == "HOME_UTENTE/Library/Logs/gas-telegram.log"
    assert p["RunAtLoad"] is True
    # riavvio solo dopo un'uscita anomala, mai a raffica
    assert p["KeepAlive"] == {"SuccessfulExit": False}
    assert p["ThrottleInterval"] >= 10
    assert p["EnvironmentVariables"]["PYTHONUNBUFFERED"] == "1"


def test_plist_avvia_python_come_processo_principale_con_caffeinate():
    shell, opzione, comando = _plist()["ProgramArguments"]
    assert (shell, opzione) == ("/bin/sh", "-c")
    # caffeinate aspetta il bot (-w $$) e python prende il posto della shell (exec): il SIGTERM
    # di launchd arriva al bot. Nessun percorso nella shell (la cartella è WorkingDirectory).
    assert comando == "/usr/bin/caffeinate -s -w $$ & exec ./.venv/bin/python gas.py telegram"
    assert "CARTELLA_GAS" not in comando and "HOME_UTENTE" not in comando


def test_plist_senza_chiavi_ne_segreti():
    testo = PLIST.read_text(encoding="utf-8")
    for vietata in ("TELEGRAM_", "TOKEN", "API_KEY", "PASSWORD", "SECRET", "ALLOWED"):
        assert vietata not in testo.upper(), vietata
    assert not re.search(r"\d{6,}:[A-Za-z0-9_-]{20,}", testo)  # forma di una chiave di bot
    assert not re.search(r"\b\d{1,3}(\.\d{1,3}){3}\b", testo)   # nessun indirizzo IP
    assert set(_plist()["EnvironmentVariables"]) == {"PATH", "PYTHONUNBUFFERED"}


@pytest.mark.parametrize("script", [INSTALLA, SPEGNI])
def test_script_sintassi_bash(script):
    r = subprocess.run(["bash", "-n", str(script)], capture_output=True, text=True)
    assert r.returncode == 0, r.stderr


# ─────────────────────────────────────────── funzioni di installa.sh ──

def _funzione(chiamata: str, **env: str) -> subprocess.CompletedProcess:
    """Carica installa.sh con `source` (solo le funzioni, niente launchctl) e lancia `chiamata`."""
    return subprocess.run(["bash", "-c", f'source "$1"; {chiamata}', "prova", str(INSTALLA)],
                          capture_output=True, text=True, env={**os.environ, **env})


@pytest.mark.parametrize("cartella", ["/Users/mario/Gas", "/Users/mario/I miei file/Gas-2.0_x"])
def test_cartella_ammessa(cartella):
    assert _funzione('cartella_ammessa "$C"', C=cartella).returncode == 0


@pytest.mark.parametrize("cartella", [
    "/Users/m/$(touch x)", "/Users/m/`id`", "/Users/m/a#b", "/Users/m/a&b", "/Users/m/a<b>",
    "/Users/m/a\\b", "/Users/m/a;b", "/Users/m/a'b", '/Users/m/a"b', "/Users/m/a\nb",
    "Gas/relativa", "",
])
def test_cartella_con_caratteri_pericolosi_rifiutata(cartella):
    assert _funzione('cartella_ammessa "$C"', C=cartella).returncode == 1


def test_valore_env_come_gas(tmp_path):
    env = tmp_path / ".env"
    env.write_text("# commento\nexport TELEGRAM_BOT_TOKEN = 'abc' # nota\nTELEGRAM_BOT_TOKEN=seconda\n"
                   "TELEGRAM_ALLOWED_IDS=\n", encoding="utf-8")
    r = _funzione('valore_env TELEGRAM_BOT_TOKEN "$F"', F=str(env))
    assert (r.returncode, r.stdout) == (0, "abc")
    r = _funzione('valore_env TELEGRAM_ALLOWED_IDS "$F"', F=str(env))
    assert (r.returncode, r.stdout) == (0, "")
    assert _funzione('valore_env MANCA "$F"', F=str(env)).returncode == 1


# ─────────────────────────────────── installa.sh e spegni.sh, giro finto ──

_LAUNCHCTL_FINTO = """#!/bin/bash
echo "$*" >> "$FINTO_DIR/chiamate"
S="$FINTO_DIR/caricato"
case "$1" in
  print) [ -f "$S" ] || exit 113; printf '\\tstate = running\\n\\tpid = 4242\\n' ;;
  bootout) [ -f "$S" ] || exit 3; rm -f "$S" ;;
  bootstrap) touch "$S"; printf '%s\\n' "$FINTO_LOG_BOT" >> "$HOME/Library/Logs/gas-telegram.log" ;;
esac
"""


@pytest.fixture
def mac(tmp_path):
    """Una cartella di Gas finta con i due script, una home finta e i comandi del Mac finti."""
    gas = tmp_path / "Gas"
    (gas / "scripts" / "telegram").mkdir(parents=True)
    for nome in ("installa.sh", "spegni.sh", "com.gas.telegram.plist"):
        shutil.copy(CARTELLA / nome, gas / "scripts" / "telegram" / nome)
    (gas / "gas.py").write_text("# finto\n", encoding="utf-8")
    (gas / ".env").write_text(f"TELEGRAM_BOT_TOKEN={CHIAVE_FINTA}\nTELEGRAM_ALLOWED_IDS=4242\n"
                              "GAS_CLAUDE_BIN=/usr/local/bin/claude\n", encoding="utf-8")
    (gas / ".venv" / "bin").mkdir(parents=True)
    (gas / ".venv" / "bin" / "python").symlink_to(sys.executable)
    home = tmp_path / "home"
    home.mkdir()
    finti = tmp_path / "finti"
    finti.mkdir()
    comandi = {
        "launchctl": _LAUNCHCTL_FINTO,
        "uname": "#!/bin/bash\necho Darwin\n",
        "pgrep": '#!/bin/bash\n[ -n "${FINTO_PGREP:-}" ] || exit 1\nprintf "%s\\n" $FINTO_PGREP\n',
        "plutil": f'#!/bin/bash\nexec "{sys.executable}" -c "import plistlib,sys; plistlib.load(open(sys.argv[1],\'rb\'))" "$2"\n',
    }
    for nome, testo in comandi.items():
        (finti / nome).write_text(testo, encoding="utf-8")
        (finti / nome).chmod(0o755)
    env = {"PATH": f"{finti}:/usr/bin:/bin", "HOME": str(home), "FINTO_DIR": str(finti),
           "FINTO_LOG_BOT": "✓ gas telegram: connesso come @finto", "LANG": "C.UTF-8"}
    return types.SimpleNamespace(gas=gas, home=home, finti=finti, env=env)


def _lancia(mac, script="installa.sh", **extra):
    return subprocess.run(["bash", str(mac.gas / "scripts" / "telegram" / script)],
                          capture_output=True, text=True, env={**mac.env, **extra}, timeout=120)


def _chiamate(mac) -> str:
    f = mac.finti / "chiamate"
    return f.read_text(encoding="utf-8") if f.exists() else ""


def test_installa_scrive_il_plist_vero_e_carica_il_servizio(mac):
    (mac.finti / "caricato").touch()  # una copia vecchia del servizio, pid 4242
    r = _lancia(mac, FINTO_PGREP="4242")  # il solo `gas.py telegram` è quello del servizio
    assert r.returncode == 0, r.stdout + r.stderr
    assert "5/5" in r.stdout
    scritto = mac.home / "Library" / "LaunchAgents" / "com.gas.telegram.plist"
    with open(scritto, "rb") as f:
        p = plistlib.load(f)
    assert p["WorkingDirectory"] == str(mac.gas)
    assert p["StandardOutPath"] == f"{mac.home}/Library/Logs/gas-telegram.log"
    assert "CARTELLA_GAS" not in scritto.read_text() and "HOME_UTENTE" not in scritto.read_text()
    chiamate = _chiamate(mac).splitlines()
    assert any(c.startswith("bootout gui/") for c in chiamate)
    assert any(c.startswith("bootstrap gui/") and c.endswith(str(scritto)) for c in chiamate)
    assert [i for i, c in enumerate(chiamate) if c.startswith("bootout")][0] < \
        [i for i, c in enumerate(chiamate) if c.startswith("bootstrap")][0]
    log = mac.home / "Library" / "Logs" / "gas-telegram.log"
    assert oct(log.stat().st_mode & 0o777) == "0o600"
    # la chiave del bot non si stampa e non finisce nel plist
    assert CHIAVE_FINTA not in r.stdout + r.stderr + scritto.read_text()


def test_installa_si_ferma_se_c_e_un_bot_acceso_a_mano(mac):
    r = _lancia(mac, FINTO_PGREP="777 778")
    assert r.returncode == 1
    assert "acceso a mano" in r.stderr and "777 778" in r.stderr
    assert "bootstrap" not in _chiamate(mac) and "bootout" not in _chiamate(mac)
    assert not (mac.home / "Library" / "LaunchAgents" / "com.gas.telegram.plist").exists()


def test_installa_si_ferma_se_il_bot_dice_errore(mac):
    r = _lancia(mac, FINTO_LOG_BOT="✗ gas telegram: impossibile connettersi all'API Telegram.")
    assert r.returncode == 1
    assert "impossibile connettersi" in r.stderr


@pytest.mark.parametrize("env_testo, parola", [
    ("TELEGRAM_ALLOWED_IDS=4242\n", "TELEGRAM_BOT_TOKEN"),
    ("TELEGRAM_BOT_TOKEN= # da mettere\nTELEGRAM_ALLOWED_IDS=4242\n", "TELEGRAM_BOT_TOKEN"),
    (f"TELEGRAM_BOT_TOKEN={CHIAVE_FINTA}\n", "TELEGRAM_ALLOWED_IDS"),
])
def test_installa_si_ferma_senza_chiave_o_chat(mac, env_testo, parola):
    (mac.gas / ".env").write_text(env_testo, encoding="utf-8")
    r = _lancia(mac)
    assert r.returncode == 1 and parola in r.stderr
    assert CHIAVE_FINTA not in r.stdout + r.stderr
    assert _chiamate(mac) == ""


def test_installa_si_ferma_senza_venv(mac):
    (mac.gas / ".venv" / "bin" / "python").unlink()
    r = _lancia(mac)
    assert r.returncode == 1 and ".venv" in r.stderr and _chiamate(mac) == ""


def test_installa_rifiuta_una_cartella_con_caratteri_pericolosi(mac, tmp_path):
    brutta = tmp_path / "Gas$(touch BUCATO)"
    shutil.move(str(mac.gas), str(brutta))
    r = subprocess.run(["bash", str(brutta / "scripts" / "telegram" / "installa.sh")],
                       capture_output=True, text=True, env=mac.env, timeout=60)
    assert r.returncode == 1 and "caratteri non ammessi" in r.stderr
    assert not list(tmp_path.rglob("BUCATO")) and _chiamate(mac) == ""


def test_installa_solo_sul_mac(mac):
    (mac.finti / "uname").write_text("#!/bin/bash\necho Linux\n", encoding="utf-8")
    r = _lancia(mac)
    assert r.returncode == 1 and "solo per il Mac" in r.stderr and _chiamate(mac) == ""


def test_spegni_toglie_servizio_e_plist(mac):
    agenti = mac.home / "Library" / "LaunchAgents"
    agenti.mkdir(parents=True)
    (agenti / "com.gas.telegram.plist").write_text("x", encoding="utf-8")
    (mac.finti / "caricato").touch()
    r = _lancia(mac, "spegni.sh")
    assert r.returncode == 0 and "spento" in r.stdout
    assert re.search(r"^bootout gui/\d+/com\.gas\.telegram$", _chiamate(mac), re.M)
    assert not (agenti / "com.gas.telegram.plist").exists()


# ──────────────────────────────────────────── lucchetto e SIGTERM ──

def test_secondo_bot_rifiutato_senza_toccare_la_rete(monkeypatch, tmp_path):
    fcntl = pytest.importorskip("fcntl")
    monkeypatch.setenv("TELEGRAM_BOT_TOKEN", "finto")
    monkeypatch.setenv("TELEGRAM_ALLOWED_IDS", "4242")
    chiamate = []
    monkeypatch.setattr(bot, "_tg_post", lambda *a, **k: chiamate.append(a) or None)
    fd = os.open(str(tmp_path / bot.LUCCHETTO_BOT), os.O_RDWR | os.O_CREAT, 0o600)
    try:
        os.write(fd, b"999")
        fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)  # «il primo bot»
        assert bot.run_bot(str(tmp_path)) == bot.USCITA_GIA_ACCESO == 3
        assert chiamate == []  # niente getMe: esce prima
    finally:
        os.close(fd)
    # lucchetto libero: ora parte (getMe finto fallito → 1) e poi lo lascia libero
    assert bot.run_bot(str(tmp_path)) == 1
    fd = os.open(str(tmp_path / bot.LUCCHETTO_BOT), os.O_RDWR)
    try:
        fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
    finally:
        os.close(fd)


def test_lucchetto_inutilizzabile_il_bot_parte_lo_stesso(monkeypatch, tmp_path):
    """§9: se il file del lucchetto non si può aprire, il bot parte comunque (con un avviso)."""
    monkeypatch.setenv("TELEGRAM_BOT_TOKEN", "finto")
    monkeypatch.setenv("TELEGRAM_ALLOWED_IDS", "4242")
    monkeypatch.setattr(bot, "_tg_post", lambda *a, **k: None)
    assert bot._prendi_lucchetto_bot(tmp_path / "manca") is None
    assert bot.run_bot(str(tmp_path / "manca")) == 1  # arriva a getMe (finto, fallito)


def test_sigterm_esce_in_ordine_e_rimette_il_gestore(monkeypatch, tmp_path):
    import gas
    monkeypatch.setenv("TELEGRAM_BOT_TOKEN", "finto")
    monkeypatch.setenv("TELEGRAM_ALLOWED_IDS", "4242")
    chiusure = []

    def post(base_url, method, payload=None, timeout=70):
        if method == "getMe":
            return {"ok": True, "result": {"username": "gas"}}
        os.kill(os.getpid(), signal.SIGTERM)  # launchd che spegne il servizio
        time.sleep(1)  # il gestore interrompe qui
        raise AssertionError("SIGTERM non arrivato")

    monkeypatch.setattr(bot, "_tg_post", post)
    monkeypatch.setattr(sys, "path", list(sys.path))  # run_bot vi aggiunge la radice
    monkeypatch.setattr(bot, "avvisa_firme_scadute", lambda m: 0)
    monkeypatch.setattr(bot, "invia_promemoria_crm", lambda k: None)
    monkeypatch.setattr(bot, "_raccogli_giri", lambda: None)
    monkeypatch.setattr(bot, "_controlla_esiti_richieste", lambda r: None)
    monkeypatch.setattr(bot, "_chiudi_voce", lambda: chiusure.append(1))
    monkeypatch.setattr(gas, "GasKernel", lambda root_dir=None: types.SimpleNamespace(memory=None))
    assert signal.getsignal(signal.SIGTERM) is signal.SIG_DFL
    assert bot.run_bot(str(tmp_path)) == 0
    assert chiusure == [1]
    assert signal.getsignal(signal.SIGTERM) is signal.SIG_DFL


_BOT_FINTO = textwrap.dedent("""
    import sys, time, types
    sys.path.insert(0, sys.argv[1])
    gas = types.ModuleType("gas")
    gas.GasKernel = lambda root_dir=None: types.SimpleNamespace(memory=None)
    sys.modules["gas"] = gas
    import modules.telegram.bot as bot
    def post(base_url, method, payload=None, timeout=70):
        if method == "getMe":
            return {"ok": True, "result": {"username": "finto"}}
        time.sleep(0.2)
        return {"ok": True, "result": []}
    bot._tg_post = post
    bot.avvisa_firme_scadute = lambda m: 0
    bot.invia_promemoria_crm = lambda k: 0
    bot._controlla_esiti_richieste = lambda r: None
    sys.exit(bot.run_bot(sys.argv[2]))
""")


def test_due_processi_il_secondo_esce_e_il_primo_si_ferma_col_sigterm(tmp_path):
    """Dal vero, con due processi: il secondo bot esce con 3 e un messaggio chiaro; il SIGTERM
    al primo (come launchd) lo fa uscire con 0, dalla strada del Ctrl-C."""
    pytest.importorskip("fcntl")
    script = tmp_path / "bot_finto.py"
    script.write_text(_BOT_FINTO, encoding="utf-8")
    radice = tmp_path / "Gas"
    radice.mkdir()
    env = {**os.environ, "GAS_NO_DOTENV": "1", "PYTHONUNBUFFERED": "1",
           "TELEGRAM_BOT_TOKEN": "finto", "TELEGRAM_ALLOWED_IDS": "4242"}
    cmd = [sys.executable, str(script), str(REPO), str(radice)]
    primo = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True,
                             env=env, cwd=str(tmp_path))
    try:
        uscita = []
        scadenza = time.monotonic() + 30
        while time.monotonic() < scadenza:
            riga = primo.stdout.readline()
            if not riga:
                break
            uscita.append(riga)
            if "In ascolto" in riga:
                break
        assert any("In ascolto" in r for r in uscita), "".join(uscita)
        secondo = subprocess.run(cmd, capture_output=True, text=True, env=env, cwd=str(tmp_path),
                                 timeout=30)
        assert secondo.returncode == 3, secondo.stdout + secondo.stderr
        assert "già acceso" in secondo.stdout and f"processo {primo.pid}" in secondo.stdout
        assert "connesso" not in secondo.stdout
        time.sleep(0.5)  # il primo è nel giro di getUpdates
        primo.send_signal(signal.SIGTERM)
        resto, _ = primo.communicate(timeout=30)
        assert primo.returncode == 0, "".join(uscita) + resto
        assert "interruzione ricevuta" in resto
    finally:
        if primo.poll() is None:
            primo.kill()
            primo.wait()


def test_r1018tg1_dopo_il_primo_sigterm_gli_altri_si_ignorano():
    """R-1018TG-1: il primo SIGTERM diventa un Ctrl-C e mette SIG_IGN, così un secondo
    SIGTERM non interrompe l'uscita in ordine."""
    import signal as _signal
    from modules.telegram import bot
    prima = _signal.getsignal(_signal.SIGTERM)
    _signal.signal(_signal.SIGTERM, _signal.SIG_DFL)
    try:
        vecchio = bot._sigterm_come_ctrl_c()
        assert vecchio is not None
        gestore = _signal.getsignal(_signal.SIGTERM)
        with pytest.raises(KeyboardInterrupt):
            gestore(_signal.SIGTERM, None)
        assert _signal.getsignal(_signal.SIGTERM) is _signal.SIG_IGN
    finally:
        _signal.signal(_signal.SIGTERM, prima)


def test_r1018tg3_exit_timeout_copre_la_chiusura_della_voce():
    import plistlib
    from modules.telegram import bot
    with open(PLIST, "rb") as f:
        dati = plistlib.load(f)
    assert dati["ExitTimeOut"] >= 2 * bot.VOCE_TIMEOUT_S + 70



def test_v1_ve503_senza_cartella_il_lucchetto_sta_nella_cartella_di_gas(monkeypatch, tmp_path):
    """Verifica esterna #503 V-1: `gas.py telegram` lanciato da un'altra cartella prende il
    lucchetto nella cartella di Gas (dove sta gas.py), non in quella corrente."""
    from modules.telegram import bot
    viste = []

    def finto(radice):
        viste.append(radice)
        return False
    monkeypatch.setattr(bot, "_prendi_lucchetto_bot", finto)
    monkeypatch.chdir(tmp_path)
    assert bot.run_bot() == bot.USCITA_GIA_ACCESO
    assert viste == [REPO]
    viste.clear()
    assert bot.run_bot(str(tmp_path)) == bot.USCITA_GIA_ACCESO   # cartella data: quella
    assert viste == [tmp_path.resolve()]


# ────────────────── bot #503 V-1: conferma dell'offset all'uscita in ordine ──

def _giro_finto(monkeypatch, post, gestisci=None):
    """Prepara _giro_del_bot con trasporto, kernel e lavori del minuto finti."""
    import gas
    monkeypatch.setenv("TELEGRAM_BOT_TOKEN", "finto")
    monkeypatch.setenv("TELEGRAM_ALLOWED_IDS", "4242")
    monkeypatch.setattr(bot, "_tg_post", post)
    monkeypatch.setattr(sys, "path", list(sys.path))
    monkeypatch.setattr(bot, "avvisa_firme_scadute", lambda m: 0)
    monkeypatch.setattr(bot, "invia_promemoria_crm", lambda k: None)
    monkeypatch.setattr(bot, "_raccogli_giri", lambda: None)
    monkeypatch.setattr(bot, "_controlla_esiti_richieste", lambda r: None)
    monkeypatch.setattr(bot, "_chiudi_voce", lambda: None)
    monkeypatch.setattr(bot.time, "sleep", lambda s: None)
    monkeypatch.setattr(gas, "GasKernel", lambda root_dir=None: types.SimpleNamespace(memory=None))
    if gestisci is not None:
        monkeypatch.setattr(bot, "_handle_update", gestisci)


def _post_con_lotti(lotti, chiamate, conferma=lambda: {"ok": True, "result": []}):
    """getMe riuscito; le getUpdates lunghe danno i lotti in fila, poi Ctrl-C; quella di
    conferma (timeout 0) risponde con `conferma()`."""
    coda = list(lotti)

    def post(base_url, method, payload=None, timeout=70):
        chiamate.append((method, dict(payload or {}), timeout))
        if method == "getMe":
            return {"ok": True, "result": {"username": "gas"}}
        if (payload or {}).get("timeout") == 0:
            return conferma()
        if coda:
            lotto = coda.pop(0)
            if isinstance(lotto, BaseException):
                raise lotto
            return {"ok": True, "result": [{"update_id": u} for u in lotto]}
        raise KeyboardInterrupt
    return post


def _conferme(chiamate):
    return [(p, t) for m, p, t in chiamate if m == "getUpdates" and p.get("timeout") == 0]


def test_v1_bot503_ctrl_c_a_meta_update_conferma_l_offset(monkeypatch, tmp_path, caplog):
    chiamate, gestiti = [], []

    def gestisci(base_url, upd, allowed, kernel):
        gestiti.append(upd["update_id"])
        if upd["update_id"] == 41:
            raise KeyboardInterrupt  # SIGTERM o Ctrl-C mentre Gas risponde al 41
    _giro_finto(monkeypatch, _post_con_lotti([[40, 41, 42]], chiamate), gestisci)
    with caplog.at_level("WARNING", logger=bot.log.name):
        assert bot._giro_del_bot(str(tmp_path)) == 0
    assert gestiti == [40, 41]  # il 42 non è stato preso: tornerà, ed è giusto
    conferme = _conferme(chiamate)
    assert conferme == [({"offset": 42, "timeout": 0, "limit": 1}, bot.CONFERMA_OFFSET_TIMEOUT_S)]
    assert bot.CONFERMA_OFFSET_TIMEOUT_S <= 10
    assert "update 41 interrotto" in caplog.text


def test_v1_bot503_conferma_fallita_l_uscita_prosegue(monkeypatch, tmp_path, caplog):
    chiamate = []

    def gestisci(base_url, upd, allowed, kernel):
        raise KeyboardInterrupt
    _giro_finto(monkeypatch, _post_con_lotti([[7]], chiamate, conferma=lambda: None), gestisci)
    with caplog.at_level("WARNING", logger=bot.log.name):
        assert bot._giro_del_bot(str(tmp_path)) == 0
    assert [p["offset"] for p, _ in _conferme(chiamate)] == [8]
    assert "conferma degli update all'uscita non riuscita" in caplog.text


@pytest.mark.parametrize("errore", [KeyboardInterrupt, RuntimeError])
def test_v1_bot503_conferma_che_si_rompe_l_uscita_prosegue(monkeypatch, tmp_path, errore):
    """Anche un secondo Ctrl-C durante la conferma (o un errore del trasporto) non ferma
    l'uscita in ordine."""
    chiamate = []

    def rotta():
        raise errore("giù")

    def gestisci(base_url, upd, allowed, kernel):
        raise KeyboardInterrupt
    _giro_finto(monkeypatch, _post_con_lotti([[7]], chiamate, conferma=rotta), gestisci)
    assert bot._giro_del_bot(str(tmp_path)) == 0
    assert len(_conferme(chiamate)) == 1


def test_v1_bot503_nessun_update_preso_nessuna_conferma(monkeypatch, tmp_path):
    chiamate = []
    _giro_finto(monkeypatch, _post_con_lotti([[]], chiamate), lambda *a: None)
    assert bot._giro_del_bot(str(tmp_path)) == 0
    assert _conferme(chiamate) == []
    assert [m for m, _, _ in chiamate].count("getUpdates") == 2


def test_v1_bot503_ctrl_c_nel_long_poll_dopo_gli_update_conferma_senza_avviso(
        monkeypatch, tmp_path, caplog):
    chiamate, gestiti = [], []
    _giro_finto(monkeypatch, _post_con_lotti([[5, 6]], chiamate),
                lambda b, u, a, k: gestiti.append(u["update_id"]))
    with caplog.at_level("WARNING", logger=bot.log.name):
        assert bot._giro_del_bot(str(tmp_path)) == 0
    assert gestiti == [5, 6]
    assert [p["offset"] for p, _ in _conferme(chiamate)] == [7]
    assert "interrotto" not in caplog.text


def test_v1_bot503_ctrl_c_nella_pausa_dopo_un_errore_conferma(monkeypatch, tmp_path, caplog):
    """R-725-2: Ctrl-C nella pausa di 5 s dopo un errore del giro; l'update finito in errore
    non risulta «interrotto» e l'offset si conferma lo stesso."""
    chiamate = []

    def gestisci(base_url, upd, allowed, kernel):
        raise RuntimeError("guasto")

    def pausa(s):
        raise KeyboardInterrupt
    _giro_finto(monkeypatch, _post_con_lotti([[9]], chiamate), gestisci)
    monkeypatch.setattr(bot.time, "sleep", pausa)
    with caplog.at_level("WARNING", logger=bot.log.name):
        assert bot._giro_del_bot(str(tmp_path)) == 0
    assert [p["offset"] for p, _ in _conferme(chiamate)] == [10]
    assert "interrotto" not in caplog.text


def test_v1_bot503_exit_timeout_copre_voce_e_conferma():
    """Tetto dell'uscita: voce in chiusura (2×VOCE_TIMEOUT_S + 70 s) più la conferma (al
    peggio connessione + lettura, 2×CONFERMA_OFFSET_TIMEOUT_S) dentro i 120 s del plist."""
    assert _plist()["ExitTimeOut"] >= (2 * bot.VOCE_TIMEOUT_S + 70
                                       + 2 * bot.CONFERMA_OFFSET_TIMEOUT_S)


# ─────────────────────── bot #503 V-2: tetto delle righe ripetute nel log ──

def test_v2_bot503_getme_che_fallisce_si_scrive_una_volta_all_ora(
        monkeypatch, tmp_path, capsys, caplog):
    avvisi = tmp_path / bot.AVVISI_BOT
    risposta = {"me": None}

    def post(base_url, method, payload=None, timeout=70):
        if method == "getMe":
            if risposta["me"] is None:
                bot.log.warning("Telegram %s URLError: %s", "getMe", "rete giù")
            return risposta["me"]
        raise KeyboardInterrupt
    _giro_finto(monkeypatch, post)
    monkeypatch.setattr(bot, "_su_terminale", lambda: False)
    with caplog.at_level("WARNING", logger=bot.log.name):
        assert bot._giro_del_bot(str(tmp_path), avvisi) == 1
        primo = capsys.readouterr().out
        assert "impossibile connettersi" in primo and "taciute" not in primo
        assert caplog.text.count("getMe URLError") == 1
        for _ in range(3):  # tre riavvii del servizio entro l'ora: silenzio
            assert bot._giro_del_bot(str(tmp_path), avvisi) == 1
        assert capsys.readouterr().out == ""
        assert caplog.text.count("getMe URLError") == 1
        # passata l'ora: si riscrive, col numero di quelle taciute
        dati = bot._leggi_avvisi(avvisi)
        dati[bot.AVVISO_GETME][0] -= bot.AVVISO_RIPETUTO_INTERVALLO_S + 1
        bot._scrivi_avvisi(avvisi, dati)
        assert bot._giro_del_bot(str(tmp_path), avvisi) == 1
        assert "altre 3 volte, taciute" in capsys.readouterr().out
        assert caplog.text.count("getMe URLError") == 2
        # torna la rete: una riga e il conto riparte da zero
        risposta["me"] = {"ok": True, "result": {"username": "gas"}}
        assert bot._giro_del_bot(str(tmp_path), avvisi) == 0
        assert "getMe di nuovo raggiungibile" in caplog.text
    assert bot.AVVISO_GETME not in bot._leggi_avvisi(avvisi)
    assert bot.log.filters and not any(isinstance(f, bot._TaciGetMe) for f in bot.log.filters)


def test_v2_bot503_gia_acceso_una_volta_all_ora_e_poi_il_riassunto(monkeypatch, tmp_path, capsys):
    fcntl = pytest.importorskip("fcntl")
    monkeypatch.setenv("TELEGRAM_BOT_TOKEN", "finto")
    monkeypatch.setenv("TELEGRAM_ALLOWED_IDS", "4242")
    monkeypatch.setattr(bot, "_tg_post", lambda *a, **k: None)
    monkeypatch.setattr(bot, "_su_terminale", lambda: False)
    fd = os.open(str(tmp_path / bot.LUCCHETTO_BOT), os.O_RDWR | os.O_CREAT, 0o600)
    try:
        fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)  # il bot acceso a mano
        assert bot.run_bot(str(tmp_path)) == 3
        assert "già acceso" in capsys.readouterr().out
        for _ in range(4):  # il servizio riprova ogni 30 s: niente righe
            assert bot.run_bot(str(tmp_path)) == 3
        assert capsys.readouterr().out == ""
    finally:
        os.close(fd)
    assert bot.run_bot(str(tmp_path)) == 1  # lucchetto libero, getMe finto fallito
    out = capsys.readouterr().out
    assert "lucchetto di nuovo libero (avvii rifiutati dall'ultimo avviso: 5)" in out
    assert bot.AVVISO_GIA_ACCESO not in bot._leggi_avvisi(tmp_path / bot.AVVISI_BOT)


def test_v2_bot503_a_terminale_si_scrive_sempre(monkeypatch, tmp_path, capsys):
    """Lanciato a mano (terminale) il bot scrive ogni volta e non tocca il conto."""
    monkeypatch.setenv("TELEGRAM_BOT_TOKEN", "finto")
    monkeypatch.setenv("TELEGRAM_ALLOWED_IDS", "4242")
    monkeypatch.setattr(bot, "_tg_post", lambda *a, **k: None)
    monkeypatch.setattr(bot, "_su_terminale", lambda: True)
    avvisi = tmp_path / bot.AVVISI_BOT
    for _ in range(3):
        assert bot._giro_del_bot(str(tmp_path), avvisi) == 1
        assert "impossibile connettersi" in capsys.readouterr().out
    assert not avvisi.exists()


@pytest.mark.parametrize("contenuto", ["non json{", "[1, 2]", '{"getMe": "x"}'])
def test_v2_bot503_file_del_conto_rovinato_si_scrive(monkeypatch, tmp_path, capsys, contenuto):
    monkeypatch.setenv("TELEGRAM_BOT_TOKEN", "finto")
    monkeypatch.setenv("TELEGRAM_ALLOWED_IDS", "4242")
    monkeypatch.setattr(bot, "_tg_post", lambda *a, **k: None)
    monkeypatch.setattr(bot, "_su_terminale", lambda: False)
    avvisi = tmp_path / bot.AVVISI_BOT
    avvisi.write_text(contenuto, encoding="utf-8")
    assert bot._giro_del_bot(str(tmp_path), avvisi) == 1
    assert "impossibile connettersi" in capsys.readouterr().out


def test_v2_bot503_conto_non_scrivibile_si_scrive_tutto(monkeypatch, tmp_path, capsys):
    """§9: se il file del conto non si può scrivere, il bot scrive tutto come prima."""
    monkeypatch.setenv("TELEGRAM_BOT_TOKEN", "finto")
    monkeypatch.setenv("TELEGRAM_ALLOWED_IDS", "4242")
    monkeypatch.setattr(bot, "_tg_post", lambda *a, **k: None)
    monkeypatch.setattr(bot, "_su_terminale", lambda: False)
    avvisi = tmp_path / "manca" / bot.AVVISI_BOT
    for _ in range(2):
        assert bot._giro_del_bot(str(tmp_path), avvisi) == 1
        assert "impossibile connettersi" in capsys.readouterr().out


def test_v2_bot503_installa_azzera_il_conto(mac):
    conto = mac.gas / bot.AVVISI_BOT
    conto.write_text('{"getMe": [9999999999, 3]}', encoding="utf-8")
    r = _lancia(mac)
    assert r.returncode == 0, r.stdout + r.stderr
    assert not conto.exists()


def test_v1_bot503_offset_gia_confermato_da_telegram_nessuna_conferma(monkeypatch, tmp_path):
    """Dopo l'update 5 la getUpdates successiva (offset 6) è riuscita: Telegram l'ha già tolto,
    quindi un Ctrl-C nel long-poll seguente non manda una seconda conferma."""
    chiamate = []
    _giro_finto(monkeypatch, _post_con_lotti([[5], []], chiamate), lambda *a: None)
    assert bot._giro_del_bot(str(tmp_path)) == 0
    assert [p["offset"] for m, p, _ in chiamate if m == "getUpdates"] == [0, 6, 6]
    assert _conferme(chiamate) == []


@pytest.mark.parametrize("modo", ["http", "json"])
def test_v1_bot529_un_4xx_di_getme_non_si_tace_mai(monkeypatch, tmp_path, capsys, caplog, modo):
    """Bot #529 V-1 (decisione di M1): dopo un avviso di rete giù entro l'ora, una chiave
    revocata (HTTP 401, o JSON ok=false con error_code 401) si scrive SUBITO, nel log e a
    schermo, e non entra nel conto della caduta di rete. Mutante: tacere anche i 4xx."""
    avvisi = tmp_path / bot.AVVISI_BOT
    risposta = {"me": None, "quattro": False}

    def post(base_url, method, payload=None, timeout=70):
        if method == "getMe":
            if risposta["quattro"]:
                if modo == "http":
                    bot.log.warning("Telegram %s HTTP %d: %s", "getMe", 401, "Unauthorized")
                    return None
                return {"ok": False, "error_code": 401, "description": "Unauthorized"}
            bot.log.warning("Telegram %s URLError: %s", "getMe", "rete giù")
            return None
        raise KeyboardInterrupt
    _giro_finto(monkeypatch, post)
    monkeypatch.setattr(bot, "_su_terminale", lambda: False)
    with caplog.at_level("WARNING", logger=bot.log.name):
        assert bot._giro_del_bot(str(tmp_path), avvisi) == 1      # rete giù: scritto
        capsys.readouterr()
        risposta["quattro"] = True
        for _ in range(2):                                         # entro l'ora: 401 sempre
            assert bot._giro_del_bot(str(tmp_path), avvisi) == 1
            assert "rifiuta il bot" in capsys.readouterr().out
        if modo == "http":
            assert caplog.text.count("getMe HTTP 401") == 2
    conto = bot._leggi_avvisi(avvisi)[bot.AVVISO_GETME]
    assert conto[1] == 0                      # i 401 non contano come la caduta di rete
    assert not any(isinstance(f, bot._TaciGetMe) for f in bot.log.filters)
