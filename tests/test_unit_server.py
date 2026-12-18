"""R5 — test degli script del server (scripts/server/): sintassi, shellcheck, unità di systemd
generate, allarme Telegram con curl/systemctl finti. Nessuna rete, nessun root: lo script di
installazione vero NON si esegue mai qui (solo `--solo-unita`, che non tocca il sistema)."""
import os
import re
import shutil
import subprocess
from pathlib import Path

import pytest

RADICE = Path(__file__).parent.parent
SERVER = RADICE / "scripts" / "server"
INSTALLA = SERVER / "installa_server.sh"
ALLARME = SERVER / "allarme.sh"
UNITA = ["gas-telegram.service", "gas-notte.service", "gas-notte.timer",
         "gas-sottofondo-riprendi.service", "gas-allarme@.service",
         "gas-controllo.service", "gas-controllo.timer"]
TOKEN = "123456:ABC_def-xyz"


def _bash(*args: str, env: dict | None = None) -> subprocess.CompletedProcess:
    return subprocess.run(["bash", *args], capture_output=True, text=True, timeout=60,
                          env={**os.environ, **(env or {})})


# ---------- sintassi ----------

@pytest.mark.parametrize("script", [INSTALLA, ALLARME], ids=lambda p: p.name)
def test_sintassi_bash(script: Path) -> None:
    r = _bash("-n", str(script))
    assert r.returncode == 0, r.stderr


@pytest.mark.parametrize("script", [INSTALLA, ALLARME], ids=lambda p: p.name)
def test_eseguibile(script: Path) -> None:
    assert os.access(script, os.X_OK), f"{script.name} deve essere eseguibile (systemd lo lancia)"


def test_shellcheck() -> None:
    sc = shutil.which("shellcheck")
    if not sc:
        pytest.skip("shellcheck non installato")
    r = subprocess.run([sc, "-S", "style", str(INSTALLA), str(ALLARME)],
                       capture_output=True, text=True, timeout=60)
    assert r.returncode == 0, r.stdout + r.stderr


def test_niente_segreti_negli_script() -> None:
    for f in [INSTALLA, ALLARME, *sorted((SERVER / "systemd").glob("*.in"))]:
        testo = f.read_text()
        assert "BEGIN OPENSSH PRIVATE KEY" not in testo, f.name
        for nome in ("TELEGRAM_BOT_TOKEN", "API_KEY"):
            assert f"{nome}=" not in testo.replace(f"{nome}=.+", ""), \
                f"{f.name}: nessun valore di {nome} scritto nello script"


def test_root_non_cambia_permessi_nella_casa_di_gas() -> None:
    """Da root, chown/chmod/install su percorsi dentro la casa di gas seguirebbero un
    collegamento messo lì da gas (es. .ssh → /etc): vanno fatti COME gas (sudo -u)."""
    for n, riga in enumerate(INSTALLA.read_text().splitlines(), 1):
        codice = riga.split("#", 1)[0]
        if re.search(r"\b(chown|chmod|install|tee|cp|mv|ln)\b", codice) and \
                re.search(r"\$(CASA_GAS|CARTELLA|chiave_deploy)", codice) and \
                "chmod 750 \"$CASA_GAS\"" not in codice:
            assert 'sudo -u "$GAS_UTENTE"' in codice, f"riga {n} da root nella casa di gas: {riga}"


def test_copia_di_root_controllata_prima_di_tutto() -> None:
    """R-939R5-2: prima di toccare il sistema lo script controlla che la sua copia (e i
    modelli delle unità) sia di root e non scrivibile da altri."""
    testo = INSTALLA.read_text()
    chiamata = testo.index("\ncontrolla_copia_root\n")
    assert chiamata < testo.index('passo "1.'), "il controllo va fatto prima del passo 1"
    assert chiamata > testo.index('[ "$(id -u)" -eq 0 ]'), "e solo nel percorso da root"
    # R-940R5-2: percorso vero (niente collegamenti) e controllo di ogni cartella sopra
    assert 'QUI="$(cd "$(dirname "$0")" && pwd -P)"' in testo
    corpo = testo[testo.index("controlla_copia_root() {"):]
    corpo = corpo[:corpo.index("\n}\n")]
    assert 'while [ "$d" != "/" ]' in corpo and 'd="$(dirname "$d")"' in corpo


# ---------- unità di systemd ----------

def _genera(dest: Path, **env: str) -> subprocess.CompletedProcess:
    return _bash(str(INSTALLA), "--solo-unita", str(dest), env=env)


def test_unita_generate_complete(tmp_path: Path) -> None:
    r = _genera(tmp_path / "u")
    assert r.returncode == 0, r.stderr
    nomi = sorted(p.name for p in (tmp_path / "u").iterdir())
    assert nomi == sorted(UNITA)
    for n in UNITA:
        testo = (tmp_path / "u" / n).read_text()
        assert not re.search(r"@[A-Z]+@", testo), f"segnaposto rimasto in {n}"


def test_unita_direttive_chiave(tmp_path: Path) -> None:
    assert _genera(tmp_path).returncode == 0
    tg = (tmp_path / "gas-telegram.service").read_text()
    for riga in ("User=gas", "WorkingDirectory=/home/gas/Gas",
                 "ExecStart=/home/gas/Gas/.venv/bin/python gas.py telegram",
                 "Restart=always", "OnFailure=gas-allarme@%n.service", "MemoryMax=4G",
                 "StartLimitIntervalSec=0", "KillMode=process",
                 # #503 V-1: tempo per chiudere la voce dopo il SIGTERM; codice 3 = un altro
                 # bot già acceso, non è un crollo (niente allarme)
                 "TimeoutStopSec=120", "SuccessExitStatus=3",
                 "WantedBy=multi-user.target"):
        assert riga in tg.splitlines(), f"manca «{riga}» nel servizio Telegram"
    notte = (tmp_path / "gas-notte.service").read_text().splitlines()
    assert "ExecStart=/home/gas/Gas/.venv/bin/python gas.py notte" in notte
    assert "OnFailure=gas-allarme@%n.service" in notte
    assert "SuccessExitStatus=2" in notte, "giro già in corso (exit 2) non è un guasto"
    timer = (tmp_path / "gas-notte.timer").read_text().splitlines()
    assert "OnCalendar=*-*-* 03:00:00" in timer and "Persistent=true" in timer
    allarme = (tmp_path / "gas-allarme@.service").read_text().splitlines()
    assert "ExecStart=/home/gas/Gas/scripts/server/allarme.sh caduto %i" in allarme
    ctl = (tmp_path / "gas-controllo.service").read_text().splitlines()
    assert "ExecStart=/home/gas/Gas/scripts/server/allarme.sh controlla gas-telegram.service" in ctl
    rip = (tmp_path / "gas-sottofondo-riprendi.service").read_text().splitlines()
    assert "ExecStart=/home/gas/Gas/.venv/bin/python gas.py sottofondo-riprendi" in rip
    # R-939R5-1: senza RemainAfterExit systemd ucciderebbe il compito appena ripreso
    assert "RemainAfterExit=yes" in rip and "Type=oneshot" in rip
    for n in ("gas-notte.service", "gas-sottofondo-riprendi.service",
              "gas-allarme@.service", "gas-controllo.service"):
        assert "PrivateTmp=true" in (tmp_path / n).read_text().splitlines(), n
    # R-940R5-1: col KillMode=process i compiti sopravvivono al riavvio del bot; una /tmp
    # privata verrebbe cancellata sotto di loro
    assert "PrivateTmp=true" not in tg.splitlines()


def test_unita_valori_personalizzati(tmp_path: Path) -> None:
    r = _genera(tmp_path, GAS_UTENTE="gasbot", GAS_ORA_NOTTE="02:30", GAS_MEMORIA_MAX="3500M")
    assert r.returncode == 0, r.stderr
    tg = (tmp_path / "gas-telegram.service").read_text()
    assert "User=gasbot" in tg and "/home/gasbot/Gas" in tg and "MemoryMax=3500M" in tg
    assert "OnCalendar=*-*-* 02:30:00" in (tmp_path / "gas-notte.timer").read_text()


@pytest.mark.parametrize("env", [
    {"GAS_ORA_NOTTE": "25:00"},
    {"GAS_ORA_NOTTE": "3:00"},
    {"GAS_UTENTE": "gas;rm -rf /"},
    {"GAS_UTENTE": "Gas"},
    {"ADMIN_UTENTE": "gas"},
    {"GAS_MEMORIA_MAX": "4G|x"},
    {"GAS_MEMORIA_MAX": "0G"},
    {"SWAP_GB": "64"},
    {"GAS_FUSO": "../../etc/passwd"},
    {"GAS_FUSO": "Roma"},
])
def test_valori_non_validi_rifiutati(tmp_path: Path, env: dict) -> None:
    r = _genera(tmp_path / "u", **env)
    assert r.returncode != 0 and "STOP" in r.stderr, (env, r.stderr)
    assert not (tmp_path / "u").exists(), "con un valore non valido non si scrive nulla"


@pytest.mark.skipif(os.geteuid() == 0, reason="da root lo script partirebbe davvero")
def test_senza_root_si_ferma() -> None:
    r = _bash(str(INSTALLA))
    assert r.returncode != 0 and "root" in r.stderr


# ---------- allarme ----------

class Banco:
    """Cartella di Gas finta + curl e systemctl finti nel PATH."""

    def __init__(self, base: Path) -> None:
        self.base = base
        self.cartella = base / "Gas"
        self.cartella.mkdir()
        self.bin = base / "bin"
        self.bin.mkdir()
        self.log_curl = base / "curl_argv.txt"
        self.stdin_curl = base / "curl_stdin.txt"
        (self.bin / "curl").write_text(
            "#!/usr/bin/env bash\n"
            f"printf '%s\\n' \"$*\" >> '{self.log_curl}'\n"
            f"cat >> '{self.stdin_curl}'\n"
            "exit \"${CURL_FINTO_RC:-0}\"\n")
        (self.bin / "systemctl").write_text(
            "#!/usr/bin/env bash\nexit \"${SYSTEMCTL_FINTO_RC:-0}\"\n")
        for f in ("curl", "systemctl"):
            (self.bin / f).chmod(0o755)

    def env(self, testo: str) -> None:
        (self.cartella / ".env").write_text(testo)

    def lancia(self, *args: str, **extra: str) -> subprocess.CompletedProcess:
        return _bash(str(ALLARME), *args, env={
            "PATH": f"{self.bin}:{os.environ['PATH']}",
            "GAS_CARTELLA": str(self.cartella),
            "GAS_ALLARME_SEGNI": str(self.base / "segni"),
            **extra})

    def chiamate(self) -> list[str]:
        return self.log_curl.read_text().splitlines() if self.log_curl.exists() else []


@pytest.fixture
def banco(tmp_path: Path) -> Banco:
    b = Banco(tmp_path)
    b.env(f'export TELEGRAM_BOT_TOKEN="{TOKEN}"\nTELEGRAM_ALLOWED_IDS=111,222\n')
    return b


def test_allarme_caduto_invia_a_tutti_senza_token_in_argv(banco: Banco) -> None:
    r = banco.lancia("caduto", "gas-telegram.service")
    assert r.returncode == 0, r.stderr
    argv = banco.chiamate()
    assert len(argv) == 2
    assert all(TOKEN not in a for a in argv), "il token non deve finire nella riga di comando"
    assert "chat_id=111" in argv[0] and "chat_id=222" in argv[1]
    assert all("gas-telegram.service" in a for a in argv)
    assert f"https://api.telegram.org/bot{TOKEN}/sendMessage" in banco.stdin_curl.read_text()


def test_allarme_nome_servizio_non_valido(banco: Banco) -> None:
    r = banco.lancia("caduto", "x;rm -rf /")
    assert r.returncode == 2 and not banco.chiamate()


def test_allarme_modo_sconosciuto(banco: Banco) -> None:
    r = banco.lancia("boh", "gas-telegram.service")
    assert r.returncode == 2 and not banco.chiamate()


def test_allarme_senza_token_esce_con_errore(banco: Banco) -> None:
    banco.env("TELEGRAM_ALLOWED_IDS=111\n")
    r = banco.lancia("caduto", "gas-telegram.service")
    assert r.returncode == 1 and not banco.chiamate()


def test_allarme_env_non_viene_eseguito(banco: Banco, tmp_path: Path) -> None:
    trappola = tmp_path / "eseguito"
    banco.env(f"TELEGRAM_BOT_TOKEN=$(touch {trappola})\nTELEGRAM_ALLOWED_IDS=111\n"
              f"touch {trappola}\n")
    r = banco.lancia("caduto", "gas-telegram.service")
    assert not trappola.exists(), "il .env non deve mai essere eseguito"
    assert r.returncode == 1 and not banco.chiamate(), "token con caratteri strani rifiutato"


def test_allarme_id_non_numerici_saltati(banco: Banco) -> None:
    banco.env(f"TELEGRAM_BOT_TOKEN={TOKEN}\nTELEGRAM_ALLOWED_IDS=abc, -100123\n")
    r = banco.lancia("caduto", "gas-notte.service")
    assert r.returncode == 0
    assert len(banco.chiamate()) == 1 and "chat_id=-100123" in banco.chiamate()[0]


def test_allarme_invio_fallito_esce_con_errore(banco: Banco) -> None:
    r = banco.lancia("caduto", "gas-telegram.service", CURL_FINTO_RC="22")
    assert r.returncode != 0 and "fallito" in r.stderr


def test_controlla_servizio_attivo_non_avvisa(banco: Banco) -> None:
    r = banco.lancia("controlla", "gas-telegram.service", SYSTEMCTL_FINTO_RC="0")
    assert r.returncode == 0 and not banco.chiamate()


def test_controlla_servizio_spento_avvisa_una_volta_all_ora(banco: Banco) -> None:
    r1 = banco.lancia("controlla", "gas-telegram.service", SYSTEMCTL_FINTO_RC="3")
    assert r1.returncode == 0 and len(banco.chiamate()) == 2
    r2 = banco.lancia("controlla", "gas-telegram.service", SYSTEMCTL_FINTO_RC="3")
    assert r2.returncode == 0 and len(banco.chiamate()) == 2, "secondo avviso entro l'ora: no"
    segno = banco.base / "segni" / "gas-telegram.service"
    vecchio = segno.stat().st_mtime - 3700
    os.utime(segno, (vecchio, vecchio))
    banco.lancia("controlla", "gas-telegram.service", SYSTEMCTL_FINTO_RC="3")
    assert len(banco.chiamate()) == 4, "passata l'ora, nuovo avviso"


def test_allarme_punto_e_virgola_non_separa(banco: Banco) -> None:
    """Come il bot (modules/telegram/bot.py): gli id si separano solo con la virgola."""
    banco.env(f"TELEGRAM_BOT_TOKEN={TOKEN}\nTELEGRAM_ALLOWED_IDS=111;222\n")
    r = banco.lancia("caduto", "gas-telegram.service")
    assert r.returncode == 1 and not banco.chiamate()


def test_caduto_al_massimo_uno_all_ora(banco: Banco) -> None:
    """Il bot riparte ogni 30 secondi e ogni crollo chiama l'allarme: un messaggio all'ora."""
    for _ in range(3):
        assert banco.lancia("caduto", "gas-telegram.service").returncode == 0
    assert len(banco.chiamate()) == 2, "un solo giro di invii (due destinatari)"
    banco.lancia("caduto", "gas-notte.service")
    assert len(banco.chiamate()) == 4, "l'ora si conta per servizio"


def test_invio_fallito_non_consuma_l_ora(banco: Banco) -> None:
    r = banco.lancia("caduto", "gas-telegram.service", CURL_FINTO_RC="7")
    assert r.returncode == 1
    assert not (banco.base / "segni" / "gas-telegram.service").exists()
    banco.lancia("caduto", "gas-telegram.service")
    assert len(banco.chiamate()) == 4, "dopo un invio fallito si riprova subito"
