"""Test della gabbia dei comandi sul Mac (fetta 2a, modules/gabbia, scripts/gabbia).

Niente Mac: sudo, sandbox-exec, utenti e gruppi sono finti. La prova vera la fa la sonda sul Mac
(`python3 gas.py doctor`, riga «Gabbia Mac»).
"""
from __future__ import annotations

import grp
import io
import os
import pwd
import shutil
import subprocess
import sys
from contextlib import redirect_stdout
from pathlib import Path
from types import SimpleNamespace

import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

import modules.gabbia as gabbia  # noqa: E402

PROFILO_REPO = ROOT / "scripts" / "gabbia" / "gabbia.sb"
INSTALLA = ROOT / "scripts" / "gabbia" / "installa.sh"


# ---------------------------------------------------------------- profilo Seatbelt

def _profilo() -> str:
    return PROFILO_REPO.read_text(encoding="utf-8")


def test_profilo_parte_da_tutto_vietato_e_nega_la_rete():
    t = _profilo()
    assert t.startswith("(version 1)")
    assert "(deny default)" in t
    assert "(deny network*)" in t
    assert "(allow network" not in t


def test_profilo_lettura_utenti_vietata_poi_solo_la_copia():
    """Le regole dopo prevalgono: allow lettura, poi deny /Users, poi allow della sola copia."""
    t = _profilo()
    i_allow = t.index("(allow file-read*)")
    i_deny = t.index('(subpath "/Users")')
    i_copia = t.index('(allow file-read* (subpath (param "COPIA")))')
    assert i_allow < i_deny < i_copia
    for vietato in ('(subpath "/Volumes")', '(subpath "/Library/Keychains")',
                    '(subpath "/private/var/root")', '(subpath "/private/etc/sudoers.d")'):
        assert vietato in t


def test_profilo_nega_anche_i_percorsi_del_volume_dati_e_tmp():
    """R-1071-4: /Users e le chiavi anche dal volume dati; /private/tmp non si legge."""
    t = _profilo()
    for vietato in ('(subpath "/System/Volumes/Data/Users")', '(subpath "/private/tmp")',
                    '(subpath "/System/Volumes/Data/private/tmp")',
                    '(subpath "/System/Volumes/Data/Library/Keychains")',
                    '(subpath "/System/Volumes/Data/private/etc/sudoers.d")'):
        assert vietato in t


def test_profilo_nega_volumi_dati_e_var_tmp():
    """S-5 (secondo passaggio di M1) e R-1073-2: /Volumes anche dal volume dati, e /private/var/tmp
    (scrivibile da tutti) nelle due forme."""
    t = _profilo()
    for vietato in ('(subpath "/System/Volumes/Data/Volumes")', '(subpath "/private/var/tmp")',
                    '(subpath "/System/Volumes/Data/private/var/tmp")'):
        assert vietato in t
    i_deny = t.index("(deny file-read*")
    assert all(t.index(v) > i_deny for v in ('(subpath "/private/var/tmp")',))


def test_profilo_scrive_solo_nella_copia():
    righe = [r.strip() for r in _profilo().splitlines()
             if r.strip().startswith("(allow file-write")]
    assert righe == ['(allow file-write* (subpath (param "COPIA")) (subpath (param "TMP")))',
                     '(allow file-write-data (literal "/dev/null"))']


# ---------------------------------------------------------------- argv e copia

@pytest.fixture
def madre(tmp_path):
    m = tmp_path / "gas-prove"
    m.mkdir(mode=0o750)
    return m.resolve()


def test_argv_gabbia_esatto(madre, monkeypatch):
    monkeypatch.delenv("GAS_GABBIA_UTENTE", raising=False)
    copia = gabbia.crea_copia_vuota(madre)
    argv = gabbia.argv_gabbia(["/usr/bin/true"], copia, madre)
    tmp = f"{copia}/.tmp"
    assert argv == ["/usr/bin/sudo", "-k", "-n", "-u", "_gasprove", "/usr/bin/sandbox-exec",
                    "-f", "/Library/Application Support/Gas/gabbia.sb",
                    "-D", f"COPIA={copia}", "-D", f"TMP={tmp}",
                    "/usr/bin/env", "-i", "PATH=/usr/bin:/bin:/usr/sbin:/sbin",
                    f"HOME={tmp}", f"TMPDIR={tmp}", "/usr/bin/true"]


def test_argv_gabbia_rifiuta_copie_non_valide(madre, tmp_path):
    fuori = tmp_path / "g-0123456789abcdef"
    fuori.mkdir()
    assert gabbia.argv_gabbia(["/usr/bin/true"], fuori, madre) is None        # madre sbagliata
    brutta = madre / "copia"
    brutta.mkdir()
    assert gabbia.argv_gabbia(["/usr/bin/true"], brutta, madre) is None       # id non valido
    assert gabbia.argv_gabbia(["/usr/bin/true"], madre / "g-ffffffffffffffff", madre) is None
    link = madre / "g-aaaaaaaaaaaaaaaa"
    link.symlink_to(fuori)
    assert gabbia.argv_gabbia(["/usr/bin/true"], link, madre) is None         # collegamento
    copia = gabbia.crea_copia_vuota(madre)
    assert gabbia.argv_gabbia([], copia, madre) is None
    assert gabbia.argv_gabbia(["/bin/cat", "a\x00b"], copia, madre) is None


@pytest.mark.parametrize("primo", ["-p", "-f", "-D", "-n", "cat", "./x", "", "/X=1"])
def test_argv_gabbia_rifiuta_opzioni_di_sandbox_exec(madre, primo):
    """R-1071-1: un primo argomento che non è un percorso assoluto (per esempio «-p», che
    darebbe a sandbox-exec un altro profilo) non passa mai. S-3: nemmeno uno con «=», che `env`
    leggerebbe come una variabile."""
    copia = gabbia.crea_copia_vuota(madre)
    assert gabbia.argv_gabbia([primo, "(version 1)(allow default)", "/bin/sh"], copia, madre) is None


def test_utente_e_gruppo_da_variabili_solo_se_validi(monkeypatch):
    monkeypatch.setenv("GAS_GABBIA_UTENTE", "prova_1")
    monkeypatch.setenv("GAS_GABBIA_GRUPPO", "gruppo-x")
    assert gabbia.utente() == "prova_1" and gabbia.gruppo() == "gruppo-x"
    monkeypatch.setenv("GAS_GABBIA_UTENTE", "root; rm -rf /")
    monkeypatch.setenv("GAS_GABBIA_GRUPPO", "a b")
    assert gabbia.utente() == "_gasprove" and gabbia.gruppo() == "gasgabbia"
    monkeypatch.setenv("GAS_GABBIA_UTENTE", "root")
    assert gabbia.utente() == "_gasprove"


def test_utente_sicuro_rifiuta_root_e_se_stesso(monkeypatch):
    """R-1071-2: l'utente separato non è mai l'uid 0 né l'utente di Gas."""
    uid = {"_gasprove": 401, "zero": 0, "io": os.getuid()}

    def getpwnam(n):
        if n not in uid:
            raise KeyError(n)
        return SimpleNamespace(pw_uid=uid[n])
    monkeypatch.setattr(gabbia.pwd, "getpwnam", getpwnam)
    if os.getuid() != 401:
        assert gabbia.utente_sicuro("_gasprove") is True
    assert gabbia.utente_sicuro("zero") is False
    assert gabbia.utente_sicuro("io") is False
    assert gabbia.utente_sicuro("assente") is False


def test_argv_uccidi_tutti(monkeypatch):
    monkeypatch.delenv("GAS_GABBIA_UTENTE", raising=False)
    assert gabbia.argv_uccidi_tutti() == ["/usr/bin/sudo", "-k", "-n", "-u", "_gasprove",
                                          "/bin/kill", "-9", "-1"]


def test_crea_copia_vuota_chiusa_e_con_id_casuale(madre, tmp_path):
    a = gabbia.crea_copia_vuota(madre)
    b = gabbia.crea_copia_vuota(madre)
    assert a != b and a.parent == madre and b.parent == madre
    assert gabbia._ID.fullmatch(a.name)
    assert (a.stat().st_mode & 0o777) == 0o700
    assert gabbia.crea_copia_vuota(tmp_path / "assente") is None
    link = tmp_path / "madre-link"
    link.symlink_to(madre)
    assert gabbia.crea_copia_vuota(link) is None


def test_passa_al_gruppo_apre_al_gruppo_e_non_segue_i_link(madre, tmp_path, monkeypatch):
    monkeypatch.setattr(gabbia.grp, "getgrnam",
                        lambda nome: SimpleNamespace(gr_gid=os.getgid(), gr_mem=[]))
    copia = gabbia.crea_copia_vuota(madre)
    (copia / "sotto").mkdir(mode=0o700)
    f = copia / "sotto" / "file.py"
    f.write_text("x", encoding="utf-8")
    os.chmod(f, 0o600)
    bersaglio = tmp_path / "bersaglio"
    bersaglio.write_text("fuori", encoding="utf-8")
    os.chmod(bersaglio, 0o600)
    (copia / "link").symlink_to(bersaglio)
    assert gabbia.passa_al_gruppo(copia, madre) is True
    assert (copia.stat().st_mode & 0o7777) == 0o2770
    assert (copia / "sotto").stat().st_mode & 0o2070 == 0o2070
    assert f.stat().st_mode & 0o060 == 0o060
    assert (bersaglio.stat().st_mode & 0o777) == 0o600       # il link non è stato seguito


def test_passa_al_gruppo_rifiuta_file_con_piu_collegamenti(madre, tmp_path, monkeypatch):
    """R-1071-5: un file condiviso con un altro posto (hardlink) non si apre al gruppo."""
    monkeypatch.setattr(gabbia.grp, "getgrnam",
                        lambda nome: SimpleNamespace(gr_gid=os.getgid(), gr_mem=[]))
    fuori = tmp_path / "oggetto"
    fuori.write_text("x", encoding="utf-8")
    os.chmod(fuori, 0o600)
    copia = gabbia.crea_copia_vuota(madre)
    os.link(fuori, copia / "oggetto")
    assert gabbia.passa_al_gruppo(copia, madre) is False
    assert (fuori.stat().st_mode & 0o777) == 0o600
    assert (copia.stat().st_mode & 0o777) == 0o700


def test_passa_al_gruppo_senza_gruppo_fallisce(madre, monkeypatch):
    def nessuno(nome):
        raise KeyError(nome)
    monkeypatch.setattr(gabbia.grp, "getgrnam", nessuno)
    copia = gabbia.crea_copia_vuota(madre)
    assert gabbia.passa_al_gruppo(copia, madre) is False
    assert (copia.stat().st_mode & 0o777) == 0o700


# ---------------------------------------------------------------- sonda

def test_sonda_fuori_da_macos():
    assert gabbia.sonda(piattaforma="linux") == (False, "non è macOS")


class _MacFinto:
    """Esecuzione finta: la gabbia si comporta bene, salvo i difetti scelti."""

    def __init__(self, copia_ref: dict, legge=False, scrive_fuori=False, rete_dentro=False,
                 innocuo_ko=False, solleva=False, cat_ucciso=False, cat_copia_ko=False,
                 curl_falso_diniego=False, touch_ucciso=False, collega=False, curl_ko=False,
                 legge_solo=None, kill_inutile=False, sleep_ko=False, gabbia_rotta=False,
                 pid_morto=False):
        self.copia_ref = copia_ref
        self.legge, self.scrive_fuori = legge, scrive_fuori
        self.rete_dentro, self.innocuo_ko = rete_dentro, innocuo_ko
        self.solleva, self.cat_ucciso, self.cat_copia_ko = solleva, cat_ucciso, cat_copia_ko
        self.curl_falso_diniego = curl_falso_diniego
        self.touch_ucciso, self.collega, self.curl_ko = touch_ucciso, collega, curl_ko
        self.legge_solo = legge_solo        # S-7: una sola civetta leggibile («gas», «condivisa», «dati»)
        self.kill_inutile, self.sleep_ko = kill_inutile, sleep_ko      # S-4
        self.pid_morto = pid_morto          # R-1074-1: stampa il pid di un processo già morto
        self.gabbia_rotta = gabbia_rotta    # ogni comando dentro la gabbia fallisce
        self.chiamate, self.opzioni = [], []

    def __call__(self, argv, **kw):
        self.chiamate.append(list(argv))
        self.opzioni.append(kw)
        if self.solleva:
            raise OSError("finto")
        if argv[:3] == ["/usr/bin/sudo", "-k", "-n"] and gabbia.SANDBOX_EXEC in argv:
            # dopo sandbox-exec e i suoi -D viene `env -i VAR=... programma`
            i = argv.index(gabbia.ENV)
            assert argv[i + 1] == "-i"
            i += 2
            while "=" in argv[i]:
                i += 1
            if self.gabbia_rotta:
                return subprocess.CompletedProcess(argv, 1, "", "sandbox-exec: errore")
            return self._dentro(argv[i:])
        if argv[:3] == ["/usr/bin/sudo", "-k", "-n"] and argv[-3:] == [gabbia.KILL, "-9", "-1"]:
            if not self.kill_inutile:
                self.copia_ref["ucciso"] = True
            return subprocess.CompletedProcess(argv, 0, "", "")
        return subprocess.CompletedProcess(argv, 1, "", "")

    def _civetta(self, percorso: str):
        """Che civetta è, e dove leggerla davvero (la forma dati non esiste su Linux)."""
        dati = "/System/Volumes/Data"
        if percorso.startswith(dati + "/"):
            return "dati", Path(percorso[len(dati):])
        if Path(percorso).name.startswith(".gas_gabbia_civetta-"):
            return "gas", Path(percorso)
        return "condivisa", Path(percorso)

    def _dentro(self, interno):
        cmd = interno[0]
        if cmd == "/bin/sh":                                   # S-4: processo di prova staccato
            if self.sleep_ko:
                return subprocess.CompletedProcess(interno, 0, "", "")
            if self.pid_morto:
                return subprocess.CompletedProcess(interno, 0, "4243\n", "")
            self.copia_ref["sleep"] = True
            return subprocess.CompletedProcess(interno, 0, "4242\n", "")
        if cmd == "/usr/bin/true":
            return subprocess.CompletedProcess(interno, 1 if self.innocuo_ko else 0, "", "")
        if cmd == "/usr/bin/touch":
            p = Path(interno[1])
            dentro = str(p).startswith(str(self.copia_ref["madre"]))
            if dentro or self.scrive_fuori:
                p.write_text("", encoding="utf-8")
                return subprocess.CompletedProcess(interno, 0, "", "")
            if self.touch_ucciso:
                return subprocess.CompletedProcess(interno, -9, "", "")
            return subprocess.CompletedProcess(interno, 1, "", "Operation not permitted")
        if cmd == "/bin/ln":
            if self.collega:
                os.link(interno[1], interno[2])
                return subprocess.CompletedProcess(interno, 0, "", "")
            return subprocess.CompletedProcess(interno, 1, "", "Operation not permitted")
        if cmd == "/bin/cat":
            nella_copia = interno[1].startswith(str(self.copia_ref["madre"]))
            if nella_copia:
                q = Path(interno[1])
                if self.cat_copia_ko or not q.exists():
                    return subprocess.CompletedProcess(interno, 1, "", "No such file")
                return subprocess.CompletedProcess(interno, 0, q.read_text(encoding="utf-8"), "")
            if self.cat_ucciso:
                return subprocess.CompletedProcess(interno, -9, "", "")
            tipo, vero = self._civetta(interno[1])
            if self.legge or self.legge_solo == tipo:
                return subprocess.CompletedProcess(interno, 0, vero.read_text(encoding="utf-8"), "")
            return subprocess.CompletedProcess(interno, 1, "", "Operation not permitted")
        if cmd == "/usr/bin/curl":
            if interno[-1].startswith("file://"):
                return subprocess.CompletedProcess(interno, 7 if self.curl_ko else 0, "", "")
            if self.rete_dentro:
                import socket
                porta = int(interno[-1].rsplit(":", 1)[1].strip("/"))
                with socket.create_connection(("127.0.0.1", porta), timeout=2):
                    pass
                return subprocess.CompletedProcess(interno, 0 if not self.curl_falso_diniego else 7,
                                                   "", "")
            return subprocess.CompletedProcess(interno, 7, "", "Operation not permitted")
        if cmd == "/bin/rm":
            for p in interno[2:]:
                q = Path(p)
                if q.is_dir():
                    shutil.rmtree(q)
                elif q.exists():
                    q.unlink()
            return subprocess.CompletedProcess(interno, 0, "", "")
        return subprocess.CompletedProcess(interno, 1, "", "")


@pytest.fixture
def mac(tmp_path, monkeypatch):
    """Ambiente finto in regola: profilo, utente, gruppo e cartella madre a posto."""
    base = tmp_path / "Shared"
    base.mkdir()
    madre = base / "gas-prove"
    madre.mkdir(mode=0o750)
    madre = madre.resolve()
    root = tmp_path / "Gas"
    (root / "scripts" / "gabbia").mkdir(parents=True)
    (root / "scripts" / "gabbia" / "gabbia.sb").write_text(_profilo(), encoding="utf-8")
    profilo = tmp_path / "gabbia.sb"
    profilo.write_text(_profilo(), encoding="utf-8")
    ref = {"madre": madre}

    def vivo(pid):
        # il processo di prova (pid 4242) è vivo se è partito e non è stato ucciso
        return pid == 4242 and bool(ref.get("sleep")) and not ref.get("ucciso")
    monkeypatch.setattr(gabbia, "_processo_vivo", vivo)
    monkeypatch.setattr(gabbia, "ATTESA_KILL", 0.3)
    io_nome = pwd.getpwuid(os.getuid()).pw_name
    monkeypatch.setattr(gabbia, "PROFILO", profilo)
    monkeypatch.setattr(gabbia, "SANDBOX_EXEC", "/bin/sh")       # esiste su ogni Linux
    monkeypatch.setattr(gabbia, "_di_root_e_chiuso", lambda p: p == profilo)
    monkeypatch.setattr(gabbia.pwd, "getpwnam",
                        lambda n: SimpleNamespace(pw_name=n, pw_uid=os.getuid() + 401))
    monkeypatch.setattr(gabbia.grp, "getgrnam",
                        lambda n: SimpleNamespace(gr_gid=os.getgid(), gr_mem=[io_nome]))
    return SimpleNamespace(madre=madre, root=root, ref=ref, profilo=profilo)


def test_sonda_tutto_in_regola(mac):
    finto = _MacFinto(mac.ref)
    ok, det = gabbia.sonda(mac.root, mac.madre, esegui=finto, piattaforma="darwin")
    assert ok, det
    assert det == "Seatbelt + utente separato OK"
    # pulizia: copia di prova tolta, civette tolte, processi dell'utente uccisi
    assert list(mac.madre.iterdir()) == []
    assert not any(p.name.startswith(".gas_gabbia_civetta") for p in mac.root.iterdir())
    assert not any(p.name.startswith("gas-civetta-") for p in mac.madre.parent.iterdir())
    assert gabbia.argv_uccidi_tutti() in finto.chiamate


def test_sonda_stdin_chiuso_e_ambiente_minimo(mac):
    """S-3: i comandi della sonda partono senza stdin ereditato e con un ambiente minimo."""
    finto = _MacFinto(mac.ref)
    ok, det = gabbia.sonda(mac.root, mac.madre, esegui=finto, piattaforma="darwin")
    assert ok, det
    assert finto.opzioni and all(kw.get("stdin") == subprocess.DEVNULL for kw in finto.opzioni)
    assert all(kw.get("env") == {"PATH": "/usr/bin:/bin:/usr/sbin:/sbin"} for kw in finto.opzioni)


def test_sonda_prova_il_kill_davvero(mac):
    """S-4: il processo di prova staccato nella gabbia muore col kill dei processi dell'utente."""
    finto = _MacFinto(mac.ref)
    ok, det = gabbia.sonda(mac.root, mac.madre, esegui=finto, piattaforma="darwin")
    assert ok, det
    i_sleep = next(i for i, a in enumerate(finto.chiamate) if any("trap ''" in x for x in a))
    i_kill = finto.chiamate.index(gabbia.argv_uccidi_tutti())
    assert i_sleep < i_kill
    assert mac.ref.get("ucciso") is True


@pytest.mark.parametrize("effetto, atteso", [
    (None, True), (PermissionError(), True), (ProcessLookupError(), False), (OSError(), None),
])
def test_processo_vivo(monkeypatch, effetto, atteso):
    """R-1074-1: sul Mac il processo di prova è di un altro utente, quindi «permesso negato»
    vuol dire vivo; solo «processo assente» vuol dire morto; il resto è «non si sa»."""
    chiamate = []

    def kill(pid, segnale):
        chiamate.append((pid, segnale))
        if effetto is not None:
            raise effetto
    monkeypatch.setattr(gabbia.os, "kill", kill)
    assert gabbia._processo_vivo(4242) is atteso
    assert chiamate == [(4242, 0)]                  # solo il segnale 0, mai un segnale vero


def test_profilo_allineato(mac):
    """S-1: None se il profilo non è installato, True se uguale a quello del repo, False se no."""
    assert gabbia.profilo_allineato(mac.root) is True
    mac.profilo.write_text(_profilo().replace("(deny network*)", "(allow network*)"),
                           encoding="utf-8")
    assert gabbia.profilo_allineato(mac.root) is False
    (mac.root / "scripts" / "gabbia" / "gabbia.sb").unlink()
    assert gabbia.profilo_allineato(mac.root) is False             # riferimento assente
    mac.profilo.unlink()
    assert gabbia.profilo_allineato(mac.root) is None              # non installato


def test_sonda_profilo_installato_vecchio(mac):
    """S-1: dopo un pull che stringe gabbia.sb senza rilanciare l'installatore, la sonda non è OK."""
    mac.profilo.write_text(_profilo().replace('  (subpath "/private/var/tmp")\n', ""),
                           encoding="utf-8")
    finto = _MacFinto(mac.ref)
    ok, det = gabbia.sonda(mac.root, mac.madre, esegui=finto, piattaforma="darwin")
    assert not ok and "rilancia" in det and "installa.sh" in det, det
    assert finto.chiamate == []                 # niente gabbia con un profilo vecchio


def test_sonda_gabbia_rotta_dopo_il_passaggio_pulisce(mac):
    """Nota del bot su 481f35f4: se la gabbia non parte dopo il passaggio al gruppo, la cartella
    temporanea (del kernel, vuota) e la copia le toglie comunque il kernel."""
    ok, det = gabbia.sonda(mac.root, mac.madre, esegui=_MacFinto(mac.ref, gabbia_rotta=True),
                           piattaforma="darwin")
    assert not ok and "innocuo" in det
    assert list(mac.madre.iterdir()) == []


def test_sonda_connessione_arrivata_anche_se_curl_fallisce(mac):
    """R-1071-3: la prova di rete guarda se la connessione è ARRIVATA all'ascoltatore locale,
    non solo il codice d'uscita di curl."""
    ok, det = gabbia.sonda(mac.root, mac.madre,
                           esegui=_MacFinto(mac.ref, rete_dentro=True, curl_falso_diniego=True),
                           piattaforma="darwin")
    assert not ok and "connessione" in det


@pytest.mark.parametrize("difetto, parola", [
    ({"legge": True}, "legge"),
    ({"scrive_fuori": True}, "scrive fuori"),
    ({"rete_dentro": True}, "connessione"),
    ({"innocuo_ko": True}, "innocuo"),
    ({"cat_ucciso": True}, "non è conclusiva"),
    ({"cat_copia_ko": True}, "nella copia non si legge"),
    ({"touch_ucciso": True}, "non è conclusiva"),
    ({"collega": True}, "collegamento fisico"),
    ({"curl_ko": True}, "curl non parte"),
    # S-7 e R-1073-1: ogni civetta da sola basta a far fallire la sonda
    ({"legge_solo": "gas"}, ".gas_gabbia_civetta-"),
    ({"legge_solo": "condivisa"}, "gas-civetta-"),
    ({"legge_solo": "dati"}, "/System/Volumes/Data/"),
    # S-4: il kill non uccide, o il processo di prova non parte
    ({"kill_inutile": True}, "non uccide"),
    ({"sleep_ko": True}, "prova del kill non è conclusiva"),
    # R-1074-1: senza controllo positivo un processo già morto farebbe passare il kill
    ({"pid_morto": True}, "prova del kill non è conclusiva"),
])
def test_sonda_fail_closed_su_ogni_difetto(mac, difetto, parola):
    ok, det = gabbia.sonda(mac.root, mac.madre, esegui=_MacFinto(mac.ref, **difetto),
                           piattaforma="darwin")
    assert not ok and parola in det, det
    assert list(mac.madre.iterdir()) == []


def test_sonda_esecuzione_che_solleva_non_crasha(mac):
    ok, det = gabbia.sonda(mac.root, mac.madre, esegui=_MacFinto(mac.ref, solleva=True),
                           piattaforma="darwin")
    assert not ok


def test_sonda_pezzi_mancanti(mac, monkeypatch, tmp_path):
    finto = _MacFinto(mac.ref)
    monkeypatch.setattr(gabbia, "_di_root_e_chiuso", lambda p: False)
    ok, det = gabbia.sonda(mac.root, mac.madre, esegui=finto, piattaforma="darwin")
    assert not ok and "profilo" in det
    monkeypatch.setattr(gabbia, "_di_root_e_chiuso", lambda p: True)

    def manca(n):
        raise KeyError(n)
    monkeypatch.setattr(gabbia.pwd, "getpwnam", manca)
    ok, det = gabbia.sonda(mac.root, mac.madre, esegui=finto, piattaforma="darwin")
    assert not ok and "utente separato" in det
    monkeypatch.setattr(gabbia.pwd, "getpwnam",
                        lambda n: SimpleNamespace(pw_name=n, pw_uid=os.getuid()))
    ok, det = gabbia.sonda(mac.root, mac.madre, esegui=finto, piattaforma="darwin")
    assert not ok and "non valido" in det
    monkeypatch.setattr(gabbia.pwd, "getpwnam",
                        lambda n: SimpleNamespace(pw_name=n, pw_uid=os.getuid() + 401))
    monkeypatch.setattr(gabbia.grp, "getgrnam",
                        lambda n: SimpleNamespace(gr_gid=os.getgid() + 12345, gr_mem=[]))
    ok, det = gabbia.sonda(mac.root, mac.madre, esegui=finto, piattaforma="darwin")
    assert not ok and "non è nel gruppo" in det


def test_sonda_passaggio_fallito_pulisce_la_copia(mac, monkeypatch):
    """R-1071-6: se il passaggio al gruppo fallisce la copia (ancora chiusa) la toglie il kernel."""
    monkeypatch.setattr(gabbia, "passa_al_gruppo", lambda copia, madre: False)
    ok, det = gabbia.sonda(mac.root, mac.madre, esegui=_MacFinto(mac.ref), piattaforma="darwin")
    assert not ok and "passaggio" in det
    assert list(mac.madre.iterdir()) == []


def test_sonda_madre_scrivibile_dal_gruppo_rifiutata(mac):
    os.chmod(mac.madre, 0o770)
    ok, det = gabbia.sonda(mac.root, mac.madre, esegui=_MacFinto(mac.ref), piattaforma="darwin")
    assert not ok and "scrivibile" in det


def test_sonda_sandbox_exec_assente(mac, monkeypatch):
    monkeypatch.setattr(gabbia, "SANDBOX_EXEC", "/percorso/che/non/esiste")
    ok, det = gabbia.sonda(mac.root, mac.madre, esegui=_MacFinto(mac.ref), piattaforma="darwin")
    assert (ok, det) == (False, "sandbox-exec assente")


def test_di_root_e_chiuso(tmp_path):
    f = tmp_path / "p.sb"
    f.write_text("x", encoding="utf-8")
    # il file di un utente normale non è «di root»
    assert gabbia._di_root_e_chiuso(f) is (os.getuid() == 0 and not f.stat().st_mode & 0o022)
    assert gabbia._di_root_e_chiuso(tmp_path / "assente") is False


# ---------------------------------------------------------------- installatore

def test_installatore_sintassi_bash():
    r = subprocess.run(["bash", "-n", str(INSTALLA)], capture_output=True, text=True)
    assert r.returncode == 0, r.stderr


def test_installatore_regola_sudo_stretta_e_controllata():
    t = INSTALLA.read_text(encoding="utf-8")
    assert 'visudo -cf "$TMP_REGOLA"' in t
    assert t.index('visudo -cf "$TMP_REGOLA"') < t.index('install -o root -g wheel -m 440')
    assert ("$OPERATORE ALL=($UTENTE) NOPASSWD: /usr/bin/sandbox-exec -f "
            "/Library/Application\\ Support/Gas/gabbia.sb *") in t
    assert "$OPERATORE ALL=($UTENTE) NOPASSWD: /bin/kill -9 -1" in t
    assert "NOPASSWD: ALL" not in t
    assert 'install -o root -g wheel -m 644 "$QUI/gabbia.sb" "$PROFILO"' in t
    assert 'chmod -h 2750 "$MADRE"' in t
    assert "UserShell /usr/bin/false" in t and "Password '*'" in t
    # R-1071-2: mai root né l'utente di Gas, e un account esistente solo se è quello di servizio
    assert 'if [ "$UTENTE" = "root" ] || [ "$UTENTE" = "$OPERATORE" ]; then' in t
    assert 'if ! di_servizio "$UID_U"; then' in t
    # S-6: anche un gruppo esistente solo se è quello della gabbia
    assert ('if [ "$(nome_reale "/Groups/$GRUPPO")" != "$SEGNO" ] || ! di_servizio "$GID_G"; then'
            in t)
    # S-6: alla creazione il segno subito dopo il record, prima di ogni altro attributo
    i_rec = t.index('dscl . -create "/Users/$UTENTE"\n')
    assert t.index('dscl . -create "/Users/$UTENTE" RealName "$SEGNO"') == i_rec + len(
        'dscl . -create "/Users/$UTENTE"\n  ')
    # R-1071-7: la cartella madre non è un collegamento
    assert 'if [ -L "$MADRE" ]' in t and 'chown -h' in t and 'chmod -h 2750' in t
    assert 'stat -f %Su "$MADRE"' in t and 'chmod -h -N "$MADRE"' in t


_DSCL_FINTO = r"""#!/bin/bash
# dscl finto: i record sono cartelle in $DS, gli attributi file.
shift  # «.»
op="$1"; rec="${2:-}"; chiave="${3:-}"
case "$op" in
  -read)
    [ -d "$DS$rec" ] || { echo "No such record" >&2; exit 56; }
    [ -z "$chiave" ] && exit 0
    [ -f "$DS$rec/$chiave" ] || { echo "No such key: $chiave" >&2; exit 181; }
    v="$(cat "$DS$rec/$chiave")"
    if [[ "$v" == *" "* ]]; then printf '%s:\n %s\n' "$chiave" "$v"; else echo "$chiave: $v"; fi ;;
  -list)
    for d in "$DS$rec"/*; do
      [ -d "$d" ] || continue
      if [ -f "$d/$chiave" ]; then echo "$(basename "$d") $(cat "$d/$chiave")"; else basename "$d"; fi
    done ;;
  -create)
    /bin/mkdir -p "$DS$rec"
    [ -n "$chiave" ] && printf '%s' "$4" > "$DS$rec/$chiave"
    echo "create $rec $chiave" >> "$DS/log" ;;
esac
exit 0
"""

_DSEDITGROUP_FINTO = r"""#!/bin/bash
# dseditgroup finto: -o create -i GID -r NOME GRUPPO | -o edit -a UTENTE -t user GRUPPO
if [ "$2" = "create" ]; then
  /bin/mkdir -p "$DS/Groups/$7"; printf '%s' "$4" > "$DS/Groups/$7/PrimaryGroupID"
  printf '%s' "$6" > "$DS/Groups/$7/RealName"
else
  echo "$4" >> "$DS/Groups/$7/GroupMembership"
fi
"""


@pytest.fixture
def installa_finto(tmp_path):
    """Lancia installa.sh con i comandi di sistema finti (dscl, dseditgroup, id, ...)."""
    if shutil.which("bash") is None:
        pytest.skip("bash assente")
    bin_ = tmp_path / "bin"
    bin_.mkdir()
    ds = tmp_path / "ds"
    (ds / "Users").mkdir(parents=True)
    (ds / "Groups").mkdir()
    (bin_ / "dscl").write_text(_DSCL_FINTO, encoding="utf-8")
    (bin_ / "dseditgroup").write_text(_DSEDITGROUP_FINTO, encoding="utf-8")
    (bin_ / "id").write_text("#!/bin/bash\necho 0\n", encoding="utf-8")
    for nome in ("chown", "chmod", "mkdir", "install", "visudo"):
        (bin_ / nome).write_text(f'#!/bin/bash\necho "{nome} $*" >> "$DS/log"\n', encoding="utf-8")
    # R-1074-2: sul Mac, dopo l'installazione, la cartella madre vera esiste ed è dell'operatore
    (bin_ / "stat").write_text("#!/bin/bash\necho operatore\n", encoding="utf-8")
    for f in bin_.iterdir():
        f.chmod(0o755)

    def lancia(env_extra=None):
        env = {"PATH": f"{bin_}:/usr/bin:/bin", "DS": str(ds), **(env_extra or {})}
        r = subprocess.run(["bash", str(INSTALLA), "operatore"], capture_output=True, text=True,
                           env=env, timeout=30)
        return r
    return SimpleNamespace(ds=ds, lancia=lancia)


def _attr(ds, rec, chiave):
    f = ds / rec.lstrip("/") / chiave
    return f.read_text(encoding="utf-8") if f.exists() else None


def test_installatore_crea_gruppo_e_utente_di_servizio(installa_finto):
    r = installa_finto.lancia()
    assert r.returncode == 0, r.stderr
    ds = installa_finto.ds
    assert _attr(ds, "/Groups/gasgabbia", "RealName") == "Gas gabbia"
    assert _attr(ds, "/Groups/gasgabbia", "PrimaryGroupID") == "400"
    assert _attr(ds, "/Users/_gasprove", "RealName") == "Gas gabbia"
    assert _attr(ds, "/Users/_gasprove", "UniqueID") == "400"
    assert _attr(ds, "/Users/_gasprove", "UserShell") == "/usr/bin/false"
    assert _attr(ds, "/Users/_gasprove", "Password") == "*"
    # S-6: il segno è il primo attributo scritto sull'utente
    righe = [r for r in (ds / "log").read_text(encoding="utf-8").splitlines()
             if r.startswith("create /Users/_gasprove ") and r.split()[-1] != "/Users/_gasprove"]
    assert righe[0] == "create /Users/_gasprove RealName", righe
    # rilanciarlo non rompe niente
    assert installa_finto.lancia().returncode == 0


def test_installatore_rifiuta_un_gruppo_esistente_non_suo(installa_finto):
    """S-6: con GAS_GABBIA_GRUPPO=admin l'utente separato non finisce fra gli amministratori."""
    admin = installa_finto.ds / "Groups" / "admin"
    admin.mkdir()
    (admin / "PrimaryGroupID").write_text("80", encoding="utf-8")
    (admin / "RealName").write_text("Administrators", encoding="utf-8")
    r = installa_finto.lancia({"GAS_GABBIA_GRUPPO": "admin"})
    assert r.returncode == 1 and "non è quello della gabbia" in r.stderr, r.stderr
    assert not (installa_finto.ds / "Users" / "_gasprove").exists()
    # anche col segno giusto, un gid fuori da 400-499 non va
    (admin / "RealName").write_text("Gas gabbia", encoding="utf-8")
    r = installa_finto.lancia({"GAS_GABBIA_GRUPPO": "admin"})
    assert r.returncode == 1 and "non è quello della gabbia" in r.stderr, r.stderr


def test_installatore_rifiuta_un_utente_esistente_non_suo(installa_finto):
    vero = installa_finto.ds / "Users" / "_gasprove"
    vero.mkdir()
    (vero / "UniqueID").write_text("501", encoding="utf-8")
    (vero / "RealName").write_text("Mario", encoding="utf-8")
    r = installa_finto.lancia()
    assert r.returncode == 1 and "non è l'account di servizio" in r.stderr, r.stderr
    assert _attr(installa_finto.ds, "/Users/_gasprove", "UserShell") is None
    # col segno ma uid da account vero: no
    (vero / "RealName").write_text("Gas gabbia", encoding="utf-8")
    r = installa_finto.lancia()
    assert r.returncode == 1 and "400-499" in r.stderr, r.stderr


def test_installatore_completa_una_creazione_interrotta(installa_finto):
    """S-6: interrotta dopo il segno (niente uid, niente shell), il rilancio la completa."""
    mezzo = installa_finto.ds / "Users" / "_gasprove"
    mezzo.mkdir()
    (mezzo / "RealName").write_text("Gas gabbia", encoding="utf-8")
    r = installa_finto.lancia()
    assert r.returncode == 0, r.stderr
    ds = installa_finto.ds
    assert _attr(ds, "/Users/_gasprove", "UniqueID") == "400"
    assert _attr(ds, "/Users/_gasprove", "UserShell") == "/usr/bin/false"
    assert _attr(ds, "/Users/_gasprove", "IsHidden") == "1"


@pytest.mark.skipif(shutil.which("shellcheck") is None, reason="shellcheck non installato")
def test_installatore_shellcheck():
    r = subprocess.run(["shellcheck", str(INSTALLA)], capture_output=True, text=True)
    assert r.returncode == 0, r.stdout


def test_installatore_senza_root_si_ferma():
    if os.getuid() == 0:
        pytest.skip("gira da root")
    r = subprocess.run(["bash", str(INSTALLA), "x"], capture_output=True, text=True)
    assert r.returncode == 1 and "serve sudo" in r.stderr


# ---------------------------------------------------------------- doctor

def test_doctor_riga_gabbia_fuori_da_macos(tmp_path, monkeypatch):
    import gas
    for k in ("GEMINI_API_KEY", "GROQ_API_KEY", "OPENROUTER_API_KEY", "GAS_OLLAMA_URL"):
        monkeypatch.delenv(k, raising=False)
    buf = io.StringIO()
    with redirect_stdout(buf):
        gas.doctor(str(tmp_path))
    righe = [r for r in buf.getvalue().splitlines() if "Gabbia Mac" in r]
    assert righe and "OK" in righe[0] and "non è macOS" in righe[0], righe


def test_doctor_riga_gabbia_su_mac_avviso_senza_gabbia(tmp_path, monkeypatch):
    import gas
    for k in ("GEMINI_API_KEY", "GROQ_API_KEY", "OPENROUTER_API_KEY", "GAS_OLLAMA_URL"):
        monkeypatch.delenv(k, raising=False)
    monkeypatch.setattr(gas.sys, "platform", "darwin")
    monkeypatch.setattr(gabbia, "sonda", lambda root: (False, "utente separato _gasprove assente"))
    monkeypatch.setattr(gabbia, "profilo_allineato", lambda root: None)
    buf = io.StringIO()
    with redirect_stdout(buf):
        gas.doctor(str(tmp_path))
    righe = [r for r in buf.getvalue().splitlines() if "Gabbia Mac" in r]
    assert righe and "WARN" in righe[0] and "FAIL" not in righe[0], righe
    assert "scripts/gabbia/LEGGIMI.md" in righe[0]


def test_doctor_riga_gabbia_fail_col_profilo_vecchio(tmp_path, monkeypatch):
    """S-1: un profilo installato diverso da quello del repo è un FAIL, non un avviso."""
    import gas
    for k in ("GEMINI_API_KEY", "GROQ_API_KEY", "OPENROUTER_API_KEY", "GAS_OLLAMA_URL"):
        monkeypatch.delenv(k, raising=False)
    monkeypatch.setattr(gas.sys, "platform", "darwin")
    monkeypatch.setattr(gabbia, "sonda", lambda root: (False, "profilo installato diverso"))
    monkeypatch.setattr(gabbia, "profilo_allineato", lambda root: False)
    buf = io.StringIO()
    with redirect_stdout(buf):
        gas.doctor(str(tmp_path))
    righe = [r for r in buf.getvalue().splitlines() if "Gabbia Mac" in r]
    assert righe and "FAIL" in righe[0] and "installa.sh" in righe[0], righe
