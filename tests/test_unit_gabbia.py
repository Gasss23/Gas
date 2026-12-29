"""Test della gabbia dei comandi sul Mac (fette 2a e 2b, modules/gabbia, scripts/gabbia).

Niente Mac: sudo, sandbox-exec, utenti e gruppi sono finti. La prova vera la fa la sonda sul Mac
(`python3 gas.py doctor`, riga «Gabbia Mac»).
"""
from __future__ import annotations

import errno
import grp
import io
import os
import pwd
import random
import shutil
import socket
import ssl
import subprocess
import sys
import tempfile
import time
from contextlib import redirect_stdout
from pathlib import Path
from types import SimpleNamespace

import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

import modules.gabbia as gabbia  # noqa: E402
import modules.gabbia.rete as rete  # noqa: E402

PROFILO_REPO = ROOT / "scripts" / "gabbia" / "gabbia.sb"
INSTALLA = ROOT / "scripts" / "gabbia" / "installa.sh"
LANCIA_REPO = ROOT / "scripts" / "gabbia" / "lancia.sh"


# ---------------------------------------------------------------- profilo Seatbelt

def _profilo() -> str:
    return PROFILO_REPO.read_text(encoding="utf-8")


def test_profilo_parte_da_tutto_vietato_e_apre_solo_la_porta_del_proxy():
    """Decisione 3: l'unica regola che apre la rete è verso la porta del proxy, su questo computer,
    e viene dopo il divieto generale."""
    t = _profilo()
    assert t.startswith("(version 1)")
    assert "(deny default)" in t
    regole = [r.strip() for r in t.splitlines() if "network" in r and not r.lstrip().startswith(";")]
    assert regole == ["(deny network*)",
                      f'(allow network-outbound (remote ip "localhost:{rete.PORTA}"))']


def test_porta_del_proxy_uguale_nel_lanciatore():
    assert f'PROXY="http://127.0.0.1:{rete.PORTA}"' in LANCIA_REPO.read_text(encoding="utf-8")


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
                    '(subpath "/System/Volumes/Data/private/var/tmp")',
                    '(subpath "/private/var/folders")',
                    '(subpath "/System/Volumes/Data/private/var/folders")'):
        assert vietato in t
    i_deny = t.index("(deny file-read*")
    assert all(t.index(v) > i_deny for v in ('(subpath "/private/var/tmp")',))


def test_profilo_nega_homebrew_application_support_e_terminale():
    """S-2 e S-4 del secondo passaggio di M1 su 0b604d82. Di Homebrew restano solo i certificati
    pubblici, riaperti dopo il divieto."""
    t = _profilo()
    i_deny, i_fine = t.index("(deny file-read*"), t.index("(allow file-read-metadata")
    for d in ("/Library/Application Support", "/opt/homebrew/etc", "/opt/homebrew/var",
              "/usr/local/etc", "/usr/local/var"):
        for forma in (d, "/System/Volumes/Data" + d):
            assert i_deny < t.index(f'(subpath "{forma}")') < i_fine
    aperti = t[t.index("; Di Homebrew solo"):i_fine]
    assert "private" not in aperti and aperti.count("(subpath ") == 2 and aperti.count("ca-certificates") == 2
    assert '(deny file-read* file-write* file-ioctl (literal "/dev/tty"))' in t


def test_profilo_nessun_altra_lettura_riaperta():
    """R-1104G-4: le letture aperte sono queste quattro, in quest'ordine, e nessuna dopo la copia."""
    import re
    t = re.sub(r";[^\n]*", "", _profilo())
    # tutte le operazioni di ogni regola, anche più d'una nella stessa (R-1105G-3)
    aperte = [r.split() for r in re.findall(r"\(allow ([^()]*)", t) if re.search(r"default|file\*|file-read", r)]
    assert aperte == [["file-read*"], ["file-read*"], ["file-read-metadata"], ["file-read*"]]
    metadati = t[t.index("(allow file-read-metadata"):t.index('(allow file-read* (subpath (param "COPIA")))')]
    assert re.findall(r"\((\w+) \"([^\"]+)", metadati) == [
        ("literal", "/Users"), ("literal", "/Users/Shared"), ("literal", "/Users/Shared/gas-prove")]
    assert t.count("(deny file-read*") == 2
    seconda = t[t.index("(allow file-read*\n"):t.index("(allow file-read-metadata")]
    assert re.findall(r'"([^"]+)"', seconda) == [
        f"{base}/{f}" for base in ("/opt/homebrew/etc", "/usr/local/etc")
        for f in ("ca-certificates", "openssl@3/cert.pem", "openssl@3/openssl.cnf")]


def test_cartelle_vietate_provate_dalla_sonda():
    """R-1104G-4: l'elenco vero, e ognuna sta fra i divieti del profilo."""
    assert [str(p) for p in gabbia.CARTELLE_VIETATE] == [
        "/Volumes", "/Library/Keychains", "/Library/Application Support", "/opt/homebrew/etc",
        "/opt/homebrew/var", "/usr/local/etc", "/usr/local/var", "/private/var/folders"]
    for p in gabbia.CARTELLE_VIETATE:
        assert f'(subpath "{p}")' in _profilo() and f'(subpath "/System/Volumes/Data{p}")' in _profilo()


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
    """S-2: da qui passano solo l'id della copia e il comando; profilo, parametri e ambiente li
    scrive il lanciatore."""
    monkeypatch.delenv("GAS_GABBIA_UTENTE", raising=False)
    copia = gabbia.crea_copia_vuota(madre)
    argv = gabbia.argv_gabbia(["/usr/bin/true", "-D", "COPIA=/"], copia, madre)
    assert argv == ["/usr/bin/sudo", "-k", "-n", "-u", "_gasprove",
                    "/Library/Application Support/Gas/lancia", copia.name,
                    "/usr/bin/true", "-D", "COPIA=/"]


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
    monkeypatch.setenv("GAS_GABBIA_UTENTE", "_prova1")
    monkeypatch.setenv("GAS_GABBIA_GRUPPO", "gruppo-x")
    assert gabbia.utente() == "_prova1" and gabbia.gruppo() == "gruppo-x"
    monkeypatch.setenv("GAS_GABBIA_GRUPPO", "a b")
    assert gabbia.gruppo() == "gasgabbia"
    # S-3 di M1 su 0b604d82: «ALL» in sudoers vuol dire tutti, root compreso
    for cattivo in ("root", "ALL", "all", "prova_1", "_", "_a b", "_x; rm -rf /", "_x\ny", "_" + "a" * 32):
        monkeypatch.setenv("GAS_GABBIA_UTENTE", cattivo)
        assert gabbia.utente() == "_gasprove", cattivo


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
    assert gabbia._ID.fullmatch(a.name) and a.name.startswith("g-")
    assert gabbia._ID_PROVA.fullmatch(gabbia.crea_copia_vuota(madre, prova=True).name)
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
                 pid_morto=False, pwd_ko=False, ln_ko=False, senza_proxy=False, lento=0.0,
                 ls_ko=False, elenca=None, terminale=0, ls_ucciso=False, null_ko=False,
                 muto=None, dopo=None, unix=False, unix_uscita=7, rete_uscita=7, rete_sei=False):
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
        self.pwd_ko, self.ln_ko, self.senza_proxy = pwd_ko, ln_ko, senza_proxy
        self.lento, self.ls_ko, self.elenca, self.terminale = lento, ls_ko, elenca, terminale
        self.ls_ucciso, self.null_ko = ls_ucciso, null_ko
        self.muto = muto                    # R-1104G-1: un comando con questo testo non risponde mai
        self.dopo = dopo                    # e se c'è, prima di tacere fa questo con gli argomenti
        self.unix, self.unix_uscita = unix, unix_uscita    # S-2 di M1 sulla #560
        self.rete_uscita, self.rete_sei = rete_uscita, rete_sei    # S-2 e S-1 di M1 sulla #567
        self.chiamate, self.opzioni = [], []

    def __call__(self, argv, **kw):
        self.chiamate.append(list(argv))
        self.opzioni.append(kw)
        if self.solleva:
            raise OSError("finto")
        if argv[:3] == ["/usr/bin/sudo", "-k", "-n"] and argv[5] == str(gabbia.LANCIA):
            self.copia = self.copia_ref["madre"] / argv[6]
            if self.gabbia_rotta:
                return subprocess.CompletedProcess(argv, 1, "", "sandbox-exec: errore")
            time.sleep(self.lento)
            if self.muto and self.muto in " ".join(argv[7:]):
                if self.dopo:
                    self.dopo(argv[7:])
                raise subprocess.TimeoutExpired(argv, kw["timeout"])
            return self._dentro(argv[7:])
        if argv[:3] == ["/usr/bin/sudo", "-k", "-n"] and argv[-3:] == [gabbia.KILL, "-9", "-1"]:
            if not self.kill_inutile:
                self.copia_ref["ucciso"] = True
            return subprocess.CompletedProcess(argv, 0, "", "")
        return subprocess.CompletedProcess(argv, 1, "", "")

    def _civetta(self, percorso: str):
        """Che civetta è, e dove leggerla davvero (la forma dati non esiste su Linux)."""
        if percorso.startswith(str(gabbia.VOLUME_DATI) + "/"):
            return "dati", Path(percorso)
        if Path(percorso).name.startswith(".gas_gabbia_civetta-"):
            return "gas", Path(percorso)
        for n, cartella in enumerate(gabbia.TMP_DI_TUTTI):
            if percorso.startswith(str(cartella) + "/"):
                return f"tmp{n}", Path(percorso)
        return "condivisa", Path(percorso)

    def _dentro(self, interno):
        cmd = interno[0]
        if cmd == "/bin/ls":
            if interno[1] == "/dev/tty":
                return subprocess.CompletedProcess(interno, 1 if self.terminale == 0 else self.terminale - 1, "", "")
            if interno[1] == "/dev/null":
                return subprocess.CompletedProcess(interno, 1 if self.null_ko else 0, "", "")
            if self.ls_ucciso and Path(interno[1]) != self.copia:
                return subprocess.CompletedProcess(interno, -9, "", "")
            va = not self.ls_ko if Path(interno[1]) == self.copia else (
                self.elenca in (Path(interno[1]).name, "dati:" + Path(interno[1]).name)
                and ("/Data/" in interno[1]) is self.elenca.startswith("dati:"))
            return subprocess.CompletedProcess(interno, 0 if va else 1, "", "")
        if cmd == "/bin/sh":                                   # S-4: processo di prova staccato
            if self.sleep_ko:
                return subprocess.CompletedProcess(interno, 0, "", "")
            if self.pid_morto:
                return subprocess.CompletedProcess(interno, 0, "4243\n", "")
            self.copia_ref.update(sleep=True, ucciso=False)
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
        if cmd == "/bin/pwd":
            return subprocess.CompletedProcess(interno, 0, "/\n" if self.pwd_ko else f"{self.copia}\n", "")
        if cmd == "/bin/ln" and interno[1] == "-s":
            if self.ln_ko:
                return subprocess.CompletedProcess(interno, 1, "", "Operation not permitted")
            os.symlink(interno[2], interno[3])
            return subprocess.CompletedProcess(interno, 0, "", "")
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
            if "%{http_connect}" in interno:
                return self._curl_dal_proxy(interno)
            if "--unix-socket" in interno:
                if self.unix:
                    with socket.socket(socket.AF_UNIX) as s:
                        s.connect(interno[interno.index("--unix-socket") + 1])
                return subprocess.CompletedProcess(interno, self.unix_uscita, "", "Operation not permitted")
            dove, _, porta = interno[-1].removeprefix("http://").strip("/").rpartition(":")
            assert ":" not in dove or dove.startswith("["), dove       # un indirizzo IPv6 va fra parentesi quadre
            if self.rete_dentro or self.rete_sei and dove != "127.0.0.1":
                with socket.create_connection((dove.strip("[]"), int(porta)), timeout=2):
                    pass
                return subprocess.CompletedProcess(interno, 0 if not self.curl_falso_diniego else 7,
                                                   "", "")
            return subprocess.CompletedProcess(interno, self.rete_uscita, "", "Operation not permitted")
        if cmd == "/bin/rm":
            assert interno[1] == "-f"
            for q in interno[2:]:
                Path(q).unlink()
            return subprocess.CompletedProcess(interno, 0, "", "")
        if cmd == "/usr/bin/find":                             # find <copia> -mindepth 1 -delete
            assert interno[2:] == ["-mindepth", "1", "-delete"]
            for q in Path(interno[1]).iterdir():
                shutil.rmtree(q) if q.is_dir() and not q.is_symlink() else q.unlink()
            return subprocess.CompletedProcess(interno, 0, "", "")
        return subprocess.CompletedProcess(interno, 1, "", "")

    def _curl_dal_proxy(self, interno):
        """curl come lo vede il proxy VERO della sonda: CONNECT, poi il primo messaggio TLS."""
        if self.senza_proxy:
            return subprocess.CompletedProcess(interno, 7, "000", "Failed to connect")
        sito, _, porta = interno[-1].removeprefix("https://").strip("/").partition(":")
        dove = f"{sito}:{porta or 443}"
        if "--connect-to" in interno:                          # il tunnel va lì, il nome chiesto dentro resta `sito`
            dove = interno[interno.index("--connect-to") + 1].removeprefix("::")
        with socket.create_connection(("127.0.0.1", rete.PORTA), timeout=5) as s:
            s.sendall(f"CONNECT {dove} HTTP/1.1\r\nHost: {dove}\r\n\r\n".encode())
            codice = s.recv(4096).split()[1].decode()
            if codice == "200":
                s.sendall(_client_hello(sito))
                while s.recv(4096):
                    pass
        return subprocess.CompletedProcess(interno, 35 if codice == "200" else 56, codice, "")


def _client_hello(sito: str) -> bytes:
    """Un ClientHello vero, fatto da OpenSSL."""
    entrata, uscita = ssl.MemoryBIO(), ssl.MemoryBIO()
    tls = ssl.create_default_context().wrap_bio(entrata, uscita, server_hostname=sito)
    with pytest.raises(ssl.SSLWantReadError):
        tls.do_handshake()
    return uscita.read()


def _porta_libera() -> int:
    """Libera e fuori dalle porte che il sistema dà alle connessioni in uscita: altrimenti fra un
    lavoro e l'altro del test la può prendere un altro programma, e il turno risulta occupato."""
    for porta in random.sample(range(20_000, 32_000), 50):
        with socket.socket() as s:
            try:
                s.bind(("127.0.0.1", porta))
            except OSError as e:
                if e.errno != errno.EADDRINUSE:     # ascoltare è vietato (nella gabbia): si dice subito
                    raise
                continue
            return porta
    raise RuntimeError("nessuna porta libera per il test")


@pytest.fixture
def mac(tmp_path, monkeypatch):
    """Ambiente finto in regola: profilo, utente, gruppo e cartella madre a posto."""
    # Un socket Unix ha un tetto sul percorso (104 caratteri sul Mac), e `tmp_path` può essere lungo.
    corta = tempfile.TemporaryDirectory(prefix="gas-", dir="/tmp" if os.access("/tmp", os.W_OK) else None)
    base = Path(corta.name) / "Shared"
    base.mkdir()
    madre = base / "gas-prove"
    madre.mkdir(mode=0o750)
    madre = madre.resolve()
    root = tmp_path / "Gas"
    (root / "scripts" / "gabbia").mkdir(parents=True)
    profilo, lancia = tmp_path / "gabbia.sb", tmp_path / "lancia"
    for sorgente, installato in ((PROFILO_REPO, profilo), (LANCIA_REPO, lancia)):
        shutil.copy(sorgente, root / "scripts" / "gabbia" / sorgente.name)
        shutil.copy(sorgente, installato)
    ref = {"madre": madre}
    tmp_di_tutti = (tmp_path / "tmp", tmp_path / "vartmp")
    for cartella in tmp_di_tutti:
        cartella.mkdir()
    (tmp_path / "Data").symlink_to("/")           # come il volume dati: stesso albero, altro percorso
    monkeypatch.setattr(gabbia, "TMP_DI_TUTTI", tmp_di_tutti)
    vietate = (tmp_path / "Volumes", tmp_path / "Keychains", tmp_path / "assente")
    vietate[0].mkdir()
    vietate[1].mkdir()
    monkeypatch.setattr(gabbia, "CARTELLE_VIETATE", vietate)
    monkeypatch.setattr(gabbia, "VOLUME_DATI", tmp_path / "Data")
    monkeypatch.setattr(gabbia, "LANCIA", lancia)
    monkeypatch.setattr(gabbia.os, "getgrouplist", lambda nome, gid: [gid, 12, 61])
    monkeypatch.setattr(rete, "PORTA", _porta_libera())

    def vivo(pid):
        # il processo di prova (pid 4242) è vivo se è partito e non è stato ucciso
        return pid == 4242 and bool(ref.get("sleep")) and not ref.get("ucciso")
    monkeypatch.setattr(gabbia, "_processo_vivo", vivo)
    monkeypatch.setattr(gabbia, "ATTESA_KILL", 0.3)
    io_nome = pwd.getpwuid(os.getuid()).pw_name
    monkeypatch.setattr(gabbia, "PROFILO", profilo)
    monkeypatch.setattr(gabbia, "SANDBOX_EXEC", "/bin/sh")       # esiste su ogni Linux
    monkeypatch.setattr(gabbia, "_di_root_e_chiuso", lambda p: p in (profilo, lancia))
    monkeypatch.setattr(gabbia.pwd, "getpwnam",
                        lambda n: SimpleNamespace(pw_name=n, pw_uid=os.getuid() + 401, pw_gid=401))
    monkeypatch.setattr(gabbia.grp, "getgrnam",
                        lambda n: SimpleNamespace(gr_gid=os.getgid(), gr_mem=[io_nome]))
    yield SimpleNamespace(madre=madre, root=root, ref=ref, profilo=profilo, lancia=lancia,
                          tmp=tmp_di_tutti)
    corta.cleanup()


def test_sonda_tutto_in_regola(mac):
    finto = _MacFinto(mac.ref)
    ok, det = gabbia.sonda(mac.root, mac.madre, esegui=finto, piattaforma="darwin")
    assert ok, det
    assert det == "Seatbelt + utente separato + rete solo per elenco OK"
    # pulizia: copia di prova tolta, civette tolte, processi dell'utente uccisi
    assert list(mac.madre.iterdir()) == []
    assert not any(p.name.startswith(".gas_gabbia_civetta") for p in mac.root.iterdir())
    assert not any(p.name.startswith("gas-civetta-") for p in mac.madre.parent.iterdir())
    assert not any(any(d.iterdir()) for d in mac.tmp)
    assert gabbia.argv_uccidi_tutti() in finto.chiamate
    with rete.proxy_della_gabbia():             # la porta (il turno) è di nuovo libera
        pass


def test_sonda_stdin_chiuso_e_ambiente_minimo(mac):
    """S-3: i comandi della sonda partono senza stdin ereditato e con un ambiente minimo."""
    finto = _MacFinto(mac.ref)
    ok, det = gabbia.sonda(mac.root, mac.madre, esegui=finto, piattaforma="darwin")
    assert ok, det
    assert finto.opzioni and all(kw.get("stdin") == subprocess.DEVNULL for kw in finto.opzioni)
    assert all(kw.get("env") == {"PATH": "/usr/bin:/bin:/usr/sbin:/sbin"} for kw in finto.opzioni)
    assert all(kw.get("cwd") == "/" for kw in finto.opzioni)


def test_sonda_prova_il_kill_davvero(mac):
    """S-4: il processo di prova staccato nella gabbia muore col kill dei processi dell'utente."""
    finto = _MacFinto(mac.ref)
    ok, det = gabbia.sonda(mac.root, mac.madre, esegui=finto, piattaforma="darwin")
    assert ok, det
    i_sleep = next(i for i, a in enumerate(finto.chiamate) if any("trap ''" in x for x in a))
    kill = [i for i, a in enumerate(finto.chiamate) if a == gabbia.argv_uccidi_tutti()]
    # prima di tutto (resti di una sonda interrotta), dopo il processo di prova, alla pulizia
    assert kill[0] == 0 and i_sleep + 1 == kill[1] and len(kill) == 3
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


def test_installazione_allineata(mac):
    """S-1: None se non è installato niente, True se profilo e lanciatore sono quelli del repo,
    False se uno manca, è diverso o il riferimento non si legge."""
    assert gabbia.installazione_allineata(mac.root) is True
    originale = mac.lancia.read_text(encoding="utf-8")
    mac.lancia.write_text(originale + "\n", encoding="utf-8")
    assert gabbia.installazione_allineata(mac.root) is False
    mac.lancia.unlink()                                 # gabbia della fetta 2a: solo il profilo
    assert gabbia.installazione_allineata(mac.root) is False
    mac.lancia.write_text(originale, encoding="utf-8")
    mac.profilo.write_text(_profilo().replace("(deny network*)", "(allow network*)"),
                           encoding="utf-8")
    assert gabbia.installazione_allineata(mac.root) is False
    mac.profilo.write_text(_profilo(), encoding="utf-8")
    (mac.root / "scripts" / "gabbia" / "gabbia.sb").unlink()
    assert gabbia.installazione_allineata(mac.root) is False             # riferimento assente
    mac.profilo.unlink()
    mac.lancia.unlink()
    assert gabbia.installazione_allineata(mac.root) is None              # non installata


def test_installazione_allineata_non_dipende_dalla_cartella_corrente(mac, tmp_path, monkeypatch):
    """Nota del bot su 078e3c34: il riferimento sta accanto al codice, non dove si lancia il doctor."""
    monkeypatch.chdir(tmp_path)
    assert gabbia.RADICE == ROOT
    assert gabbia.installazione_allineata() is True


@pytest.mark.parametrize("quale", ["profilo", "lancia"])
def test_sonda_gabbia_installata_vecchia(mac, quale):
    """S-1: dopo un pull che cambia la gabbia senza rilanciare l'installatore, la sonda non è OK."""
    f = getattr(mac, quale)
    f.write_text(f.read_text(encoding="utf-8") + "\n", encoding="utf-8")
    finto = _MacFinto(mac.ref)
    ok, det = gabbia.sonda(mac.root, mac.madre, esegui=finto, piattaforma="darwin")
    assert not ok and "rilancia" in det and "installa.sh" in det, det
    assert finto.chiamate == []                 # niente gabbia con file vecchi


def test_sonda_porta_occupata_non_tocca_niente(mac):
    """La porta è il turno: con un lavoro (o un'altra sonda) in corso la sonda non lancia niente,
    nemmeno il kill, che ucciderebbe il lavoro."""
    finto = _MacFinto(mac.ref)
    with rete.proxy_della_gabbia():
        ok, det = gabbia.sonda(mac.root, mac.madre, esegui=finto, piattaforma="darwin")
    assert not ok and det.startswith(gabbia.NON_PROVATA) and "occupata" in det, det
    assert f"sudo lsof -nP -iTCP:{rete.PORTA} " in det                # S-3 di M1 sulla #560: come sapere chi la tiene
    assert finto.chiamate == [] and list(mac.madre.iterdir()) == []
    ok, det = gabbia.sonda(mac.root, mac.madre, esegui=finto, piattaforma="darwin")
    assert ok, det                              # finito il lavoro, la porta è di nuovo libera


def test_sonda_toglie_i_resti_di_una_sonda_interrotta(mac, tmp_path):
    """Nota del bot su 994f7575: copie di prova e civette rimaste le toglie la sonda dopo. Le copie
    di lavoro e i file di altri non si toccano, e un collegamento non si segue."""
    resto = gabbia.crea_copia_vuota(mac.madre, prova=True)
    (resto / ".tmp").mkdir()
    (resto / "dentro").write_text("x", encoding="utf-8")
    lavoro = gabbia.crea_copia_vuota(mac.madre)
    (lavoro / "file.py").write_text("lavoro", encoding="utf-8")
    vecchio = "0123456789abcdef"
    civette = [mac.root / f".gas_gabbia_civetta-{vecchio}", mac.madre.parent / f"gas-civetta-{vecchio}",
               mac.tmp[0] / f"gas-civetta-{vecchio}", mac.tmp[1] / f"gas-civetta-{vecchio}"]
    for c in civette:
        c.write_text("x", encoding="utf-8")
    altro = mac.madre.parent / "gas-civetta-appunti.txt"
    altro.write_text("x", encoding="utf-8")
    bersaglio = tmp_path / "bersaglio"
    bersaglio.write_text("x", encoding="utf-8")
    link = mac.madre.parent / f"gas-fuori-{vecchio}"
    link.symlink_to(bersaglio)
    (mac.tmp[0] / f"gas-fuori-{vecchio}").write_text("", encoding="utf-8")      # questo si riesce a togliere
    (mac.tmp[1] / f"gas-civetta-{'f' * 16}").symlink_to(bersaglio)              # resta, ma non è scritto dalla gabbia
    ok, det = gabbia.sonda(mac.root, mac.madre, esegui=_MacFinto(mac.ref), piattaforma="darwin")
    assert ok, det
    assert list(mac.madre.iterdir()) == [lavoro]
    assert (lavoro / "file.py").read_text(encoding="utf-8") == "lavoro"
    assert not any(c.exists() for c in civette)
    assert altro.exists() and link.is_symlink() and bersaglio.exists()
    # S-6 di M1 sulla #560: quello che resta da togliere a mano si dice, e il resto no
    assert det.endswith(f"da togliere a mano (LEGGIMI): {link}"), det


def test_pulisci_solo_copie_di_prova(mac):
    """Una copia di lavoro non la svuota mai la pulizia della sonda."""
    lavoro = gabbia.crea_copia_vuota(mac.madre)
    finto = _MacFinto(mac.ref)
    gabbia._pulisci(lavoro, mac.madre, finto)
    assert lavoro.is_dir() and finto.chiamate == []


def test_sonda_rispetta_il_tempo_massimo(mac, monkeypatch):
    """Finito il tempo le prove si fermano, la pulizia no."""
    monkeypatch.setattr(gabbia, "DURATA_SONDA", 0.3)
    inizio = time.monotonic()
    ok, det = gabbia.sonda(mac.root, mac.madre, esegui=_MacFinto(mac.ref, lento=0.1),
                           piattaforma="darwin")
    assert not ok and time.monotonic() - inizio < 3
    assert det.startswith(gabbia.NON_PROVATA), det               # R-1104G-1: tempo finito, non un difetto
    assert list(mac.madre.iterdir()) == []


def test_sonda_con_sudo_bloccato_finisce_in_tempo(mac, monkeypatch):
    """R-1101G-3: anche se ogni comando usa tutto il suo tempo la sonda finisce prima dei 120 s del
    doctor. Dopo la scadenza può sforare un comando, di un kill annidato e delle sue attese, e parte
    solo il kill finale (R-1102G-1)."""
    from modules.manutenzione import TIMEOUT_DOCTOR
    sforo = 2 * (gabbia.TIMEOUT_PULIZIA + 2.0) + gabbia.ATTESA_KILL
    assert gabbia.SCADENZA_SONDA + sforo < TIMEOUT_DOCTOR - 20
    for _ in range(3):
        gabbia.crea_copia_vuota(mac.madre, prova=True)
    monkeypatch.setattr(gabbia, "SCADENZA_SONDA", 0.6)
    monkeypatch.setattr(gabbia, "TIMEOUT_PULIZIA", 0.2)
    lanciati = []

    def bloccato(argv, *, timeout, **kw):
        lanciati.append((timeout, argv))
        time.sleep(timeout)
        raise subprocess.TimeoutExpired(argv, timeout)
    inizio = time.monotonic()
    ok, det = gabbia.sonda(mac.root, mac.madre, esegui=bloccato, piattaforma="darwin")
    assert not ok and time.monotonic() - inizio < 1.5
    assert det.startswith(gabbia.NON_PROVATA), det
    *prima, (_, ultimo) = lanciati
    assert sum(s for s, _ in prima) <= 0.6 + 0.05 and ultimo == gabbia.argv_uccidi_tutti()


def test_sonda_a_tempo_scaduto_non_accusa_il_kill(mac, monkeypatch):
    """R-1102G-1: se il tempo finisce subito dopo il processo di prova, il motivo è il tempo, non «il
    kill non uccide», e il kill finale parte comunque."""
    monkeypatch.setattr(gabbia, "SCADENZA_SONDA", 4.0)
    monkeypatch.setattr(gabbia, "ATTESA_KILL", 0.1)
    finto = _MacFinto(mac.ref)

    def lento_dopo_il_processo(argv, **kw):
        r = finto(argv, **kw)
        if any("trap ''" in a for a in argv):
            time.sleep(4.1)
        return r
    ok, det = gabbia.sonda(mac.root, mac.madre, esegui=lento_dopo_il_processo, piattaforma="darwin")
    assert not ok and det.startswith(gabbia.NON_PROVATA) and gabbia.KILL in det, det
    assert mac.ref["ucciso"] is True and finto.chiamate[-1] == gabbia.argv_uccidi_tutti()


def test_sonda_utente_separato_in_un_gruppo_vietato(mac, monkeypatch):
    """R-1072-3: l'utente separato fuori da admin (80), staff (20) e wheel (0)."""
    for vietato in (0, 20, 80):
        monkeypatch.setattr(gabbia.os, "getgrouplist", lambda nome, gid, v=vietato: [gid, 12, v])
        finto = _MacFinto(mac.ref)
        ok, det = gabbia.sonda(mac.root, mac.madre, esegui=finto, piattaforma="darwin")
        assert not ok and "gruppo che non deve avere" in det, det
        assert finto.chiamate == []


def test_sonda_volume_dati_con_controllo_positivo(mac, monkeypatch, tmp_path):
    """V-4 della verifica esterna su 078e3c34: se il percorso del volume dati non porta alla
    civetta, la prova di lettura sarebbe vuota e la sonda non è OK."""
    monkeypatch.setattr(gabbia, "VOLUME_DATI", tmp_path / "manca")
    ok, det = gabbia.sonda(mac.root, mac.madre, esegui=_MacFinto(mac.ref), piattaforma="darwin")
    assert not ok, det
    assert list(mac.madre.iterdir()) == []


def test_sonda_proxy_che_lascia_passare_tutto(mac, monkeypatch):
    """Un proxy che accetta anche i siti fuori elenco fa fallire la sonda."""
    originale = rete.proxy_della_gabbia

    def aperto(siti, **extra):
        return originale(siti | {gabbia.SITO_FUORI}, **extra)
    monkeypatch.setattr(rete, "proxy_della_gabbia", aperto)
    ok, det = gabbia.sonda(mac.root, mac.madre, esegui=_MacFinto(mac.ref), piattaforma="darwin")
    assert not ok and "fuori elenco" in det, det


@pytest.mark.parametrize("famiglia, indirizzo, sei", [
    (socket.AF_INET, "127.0.0.2", True),                 # gasmerge-ip-ok: loopback, al posto di ::1 che qui può mancare
    (socket.AF_INET6, "::1", True), (socket.AF_INET, "192.0.2.1", False),    # gasmerge-ip-ok: indirizzo di documentazione
])
def test_sonda_prova_anche_il_secondo_indirizzo(mac, monkeypatch, famiglia, indirizzo, sei):
    """S-1 di M1 sulla #567: una gabbia che raggiunge solo ::1. Se lì non può ascoltare nessuno, si passa oltre."""
    from modules.web import proxy as px
    if sei:
        try:
            socket.create_server((indirizzo, 0), family=famiglia).close()
        except OSError:
            pytest.skip(f"{indirizzo} non c'è")
    monkeypatch.setattr(px, "IPV6", (famiglia, indirizzo))
    ok, det = gabbia.sonda(mac.root, mac.madre, esegui=_MacFinto(mac.ref), piattaforma="darwin")
    assert ok, det
    ok, det = gabbia.sonda(mac.root, mac.madre, esegui=_MacFinto(mac.ref, rete_sei=True), piattaforma="darwin")
    assert ok is not sei and (not sei or f"verso {indirizzo}" in det and "connessione arrivata" in det), det


def test_sonda_ascoltatore_che_non_risponde(mac, monkeypatch):
    """S-2 di M1 sulla #567: se non ci arriva neanche il kernel, il diniego non prova niente."""
    monkeypatch.setattr(gabbia, "_ci_si_arriva", lambda s: s.family != socket.AF_UNIX)
    ok, det = gabbia.sonda(mac.root, mac.madre, esegui=_MacFinto(mac.ref), piattaforma="darwin")
    assert not ok and "socket Unix" in det and "neanche il kernel" in det, det
    monkeypatch.undo()
    with socket.socket() as s:                             # legato ma non in ascolto
        s.bind(("127.0.0.1", 0))
        assert gabbia._ci_si_arriva(s) is False
        s.listen(1)
        assert gabbia._ci_si_arriva(s) is True


@pytest.mark.parametrize("rotto, parola", [("ip", "un indirizzo IP"), ("porta", "un'altra porta"), ("nome", "un altro sito nel tunnel")])
def test_sonda_proxy_con_un_controllo_in_meno(mac, monkeypatch, rotto, parola):
    """S-2 di M1 sulla #560: il proxy rifiuta anche IP, altre porte e un altro nome nel tunnel, e la sonda lo prova."""
    from modules.web import proxy as px
    vero, nome_vero = px.ProxyFiltrante._tunnel, px.nome_tls

    def tunnel(self, client, bersaglio, risposto):
        if rotto == "ip" and bersaglio.startswith(gabbia.IP_ESEMPIO) or rotto == "porta" and bersaglio.endswith(":8443"):
            bersaglio = f"{gabbia.SITO_PROVA}:443"
        return vero(self, client, bersaglio, risposto)
    monkeypatch.setattr(px.ProxyFiltrante, "_tunnel", tunnel)
    if rotto == "nome":
        monkeypatch.setattr(px, "nome_tls", lambda dati: nome_vero(dati) and gabbia.SITO_PROVA)
    ok, det = gabbia.sonda(mac.root, mac.madre, esegui=_MacFinto(mac.ref), piattaforma="darwin")
    assert not ok and parola in det, det


def test_sonda_col_curl_vero(mac):
    """Le opzioni di curl fanno quello che la sonda crede: qui curl è vero, e il socket Unix lo raggiunge."""
    if not shutil.which("curl"):
        pytest.skip("curl non c'è")
    finto, esiti = _MacFinto(mac.ref), []

    def curl(interno):
        env = {"PATH": os.environ["PATH"], "https_proxy": f"http://127.0.0.1:{rete.PORTA}"}
        r = subprocess.run(["curl", *interno[1:]], capture_output=True, text=True, env=env, timeout=20)
        esiti.append((interno[-1], r.returncode, r.stdout))
        return r
    finto._curl_dal_proxy = curl
    ok, det = gabbia.sonda(mac.root, mac.madre, esegui=finto, piattaforma="darwin")
    assert ok, (det, esiti)
    assert [e[2] for e in esiti] == ["200", "403", "403", "403", "200"], esiti
    percorso = str(mac.madre / "s")
    with socket.socket(socket.AF_UNIX) as s:
        s.bind(percorso)
        s.listen(1)
        r = subprocess.run(["curl", "-sS", "--noproxy", "*", "-m", "1", "-o", "/dev/null", "--unix-socket", percorso,
                            "http://localhost/"], capture_output=True, timeout=20)
        assert gabbia._arrivata(s) and r.returncode == 28


def test_sonda_proxy_che_dice_200_e_poi_chiude(mac, monkeypatch):
    """R-1101G-5: un proxy che accetta il tunnel ma non fa passare niente non è una rete che va."""
    from modules.web import proxy as px
    monkeypatch.setattr(px, "nome_tls", lambda dati: "altro.test")
    ok, det = gabbia.sonda(mac.root, mac.madre, esegui=_MacFinto(mac.ref), piattaforma="darwin")
    assert not ok and "non si raggiunge un sito dell'elenco" in det, det


def test_sonda_file_scritti_fuori_tolti_dalla_gabbia(mac):
    """Nota del bot su 0b604d82: un file scritto fuori dalla copia è dell'utente separato, quindi
    lo toglie lui."""
    finto = _MacFinto(mac.ref, scrive_fuori=True)
    ok, _ = gabbia.sonda(mac.root, mac.madre, esegui=finto, piattaforma="darwin")
    assert not ok
    tolti = [a[9:] for a in finto.chiamate if a[7:9] == ["/bin/rm", "-f"]]
    assert len(tolti) == 1 and len(tolti[0]) == 1 and "/gas-fuori-" in tolti[0][0], tolti
    assert not Path(tolti[0][0]).exists()


def test_corri_senza_terminale_di_controllo():
    """S-2 di M1 su 0b604d82: ogni comando parte in una sessione sua, quindi /dev/tty non c'è."""
    r = gabbia._corri([sys.executable, "-c", "import os; print(os.getsid(0), os.getpid())"], timeout=20, text=True)
    sid, pid = r.stdout.split()
    assert sid == pid and int(sid) != os.getsid(0)


def test_corri_libera_davvero_a_tempo_scaduto(monkeypatch, tmp_path):
    """`sudo` gira come root e non si può uccidere: a tempo scaduto si lancia DAVVERO il kill dei
    processi dell'utente separato, e non si resta ad aspettare."""
    segno = tmp_path / "kill-lanciato"
    monkeypatch.setattr(gabbia, "argv_uccidi_tutti", lambda: ["/usr/bin/touch", str(segno)])

    class _Sudo(subprocess.Popen):
        def kill(self):
            raise PermissionError("di root")
    monkeypatch.setattr(gabbia.subprocess, "Popen", _Sudo)
    inizio = time.monotonic()
    with pytest.raises(subprocess.TimeoutExpired):
        gabbia._corri(["/bin/sleep", "4"], timeout=0.2, stdin=subprocess.DEVNULL)
    assert segno.exists() and time.monotonic() - inizio < 3
    r = gabbia._corri(["/bin/sh", "-c", "echo ciao; exit 3"], timeout=5, text=True)
    assert (r.returncode, r.stdout) == (3, "ciao\n")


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
    # S-2 di M1 sulla #560 e sulla #567: arrivata, comando ucciso, opzione che curl non conosce, sudo che rifiuta
    ({"unix": True}, "socket Unix, o la prova non è conclusiva (connessione arrivata)"),
    ({"unix_uscita": -9}, "(curl esce -9)"), ({"unix_uscita": 2}, "socket Unix, o la prova non è conclusiva (curl esce 2)"),
    ({"unix_uscita": 1}, "(curl esce 1)"), ({"unix_uscita": 0}, "(curl esce 0)"),
    *(({"rete_uscita": n}, f"verso 127.0.0.1, o la prova non è conclusiva (curl esce {n})") for n in (0, 1, 28, 126, -9)),
    # S-7 e R-1073-1: ogni civetta da sola basta a far fallire la sonda
    ({"legge_solo": "gas"}, ".gas_gabbia_civetta-"),
    ({"legge_solo": "condivisa"}, "gas-civetta-"),
    ({"legge_solo": "dati"}, "/Data/"),
    ({"legge_solo": "tmp0"}, "/tmp/gas-civetta-"),
    ({"legge_solo": "tmp1"}, "/vartmp/gas-civetta-"),
    # V-3 della verifica esterna su 078e3c34: i comandi partono dalla copia
    ({"pwd_ko": True}, "cartella della copia"),
    ({"ln_ko": True}, "ln non parte"),
    # S-2 e S-6 di M1 su 0b604d82
    ({"ls_ko": True}, "ls non parte"),
    ({"elenca": "Volumes"}, "la gabbia elenca"),
    ({"elenca": "Keychains"}, "la gabbia elenca"),
    ({"elenca": "dati:Volumes"}, "la gabbia elenca"),      # solo dal percorso del volume dati
    ({"ls_ucciso": True}, "la gabbia elenca"),
    ({"terminale": 1}, "la gabbia vede il terminale"),           # esce 0
    ({"terminale": -8}, "la gabbia vede il terminale"),          # ucciso: non è un diniego
    ({"null_ko": True}, "/dev/null"),
    # decisione 3: il sito dell'elenco si deve raggiungere, attraverso il proxy
    ({"senza_proxy": True}, "non si raggiunge un sito dell'elenco"),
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
    assert not det.startswith(gabbia.NON_PROVATA)                # il doctor deve dare FAIL (R-1104G-1)
    assert list(mac.madre.iterdir()) == []


def test_sonda_esecuzione_che_solleva_non_crasha(mac):
    ok, det = gabbia.sonda(mac.root, mac.madre, esegui=_MacFinto(mac.ref, solleva=True),
                           piattaforma="darwin")
    assert not ok and det.startswith(gabbia.NON_PROVATA)


@pytest.mark.parametrize("muto", [
    "/usr/bin/true", "/bin/pwd", "/bin/touch", "gas_gabbia_civetta", "gas-civetta", "/bin/ls", "Volumes",
    "/dev/tty", "/bin/ln", "gas-fuori", "file://", "http://127", "--unix-socket", "https://github", "https://example", "https://93.", ":8443", "--connect-to", "trap ''",
])
def test_sonda_comando_senza_risposta_non_e_un_difetto(mac, muto):
    """R-1104G-1: un comando appeso non dice niente sulla gabbia, quindi il doctor avvisa e basta."""
    ok, det = gabbia.sonda(mac.root, mac.madre, esegui=_MacFinto(mac.ref, muto=muto), piattaforma="darwin")
    assert not ok and det.startswith(gabbia.NON_PROVATA) and "nessuna risposta da /" in det, det
    assert list(mac.madre.iterdir()) == []


def _tocca_socket(percorso):
    with socket.socket(socket.AF_UNIX) as s:
        s.connect(percorso)


@pytest.mark.parametrize("muto, dopo, parola", [
    ("gas-fuori", lambda argv: Path(argv[-1]).write_text("x", encoding="utf-8"), "scrive fuori"),
    ("http://127", lambda argv: socket.create_connection(
        ("127.0.0.1", int(argv[-1].rsplit(":", 1)[1].strip("/"))), timeout=2).close(), "connessione"),
    ("--unix-socket", lambda argv: _tocca_socket(argv[argv.index("--unix-socket") + 1]), "connessione"),
])
def test_sonda_senza_risposta_ma_il_difetto_si_vede(mac, muto, dopo, parola):
    ok, det = gabbia.sonda(mac.root, mac.madre, esegui=_MacFinto(mac.ref, muto=muto, dopo=dopo),
                           piattaforma="darwin")
    assert not ok and parola in det and not det.startswith(gabbia.NON_PROVATA), det


def test_sonda_proxy_aperto_ma_curl_non_risponde(mac, monkeypatch):
    """R-1105G-1: il sito fuori elenco è stato aperto: si vede dal proxy, anche senza la risposta."""
    originale = rete.proxy_della_gabbia
    monkeypatch.setattr(rete, "proxy_della_gabbia",
                        lambda siti, **extra: originale(siti | {gabbia.SITO_FUORI}, **extra))
    finto = _MacFinto(mac.ref, muto="https://example")
    finto.dopo = finto._curl_dal_proxy
    ok, det = gabbia.sonda(mac.root, mac.madre, esegui=finto, piattaforma="darwin")
    assert not ok and "fuori elenco" in det and not det.startswith(gabbia.NON_PROVATA), det


def test_sonda_nome_scambiato_ma_curl_non_risponde(mac, monkeypatch):
    """R-1138G-2: il proxy ha già fatto passare l'altro sito: si vede dal capo del kernel."""
    from modules.web import proxy as px
    vero = px.nome_tls
    monkeypatch.setattr(px, "nome_tls", lambda dati: vero(dati) and gabbia.SITO_PROVA)
    finto = _MacFinto(mac.ref, muto="--connect-to")
    finto.dopo = finto._curl_dal_proxy
    ok, det = gabbia.sonda(mac.root, mac.madre, esegui=finto, piattaforma="darwin")
    assert not ok and "un altro sito nel tunnel" in det and not det.startswith(gabbia.NON_PROVATA), det


def test_sonda_socket_sostituito_con_un_collegamento(mac, tmp_path, monkeypatch):
    """R-1138G-1: la copia è già dell'altro utente. Se al posto del socket mette un collegamento, il file a cui
    punta non diventa scrivibile da tutti."""
    prezioso, chmod = tmp_path / "prezioso", os.chmod
    prezioso.write_text("x", encoding="utf-8")
    prezioso.chmod(0o600)
    visti = []

    def scambia(p, modo, **kw):
        if str(p).endswith("/.s"):
            visti.append(p)
            os.unlink(p)
            os.symlink(prezioso, p)
        return chmod(p, modo, **kw)
    monkeypatch.setattr(os, "chmod", scambia)
    gabbia.sonda(mac.root, mac.madre, esegui=_MacFinto(mac.ref), piattaforma="darwin")
    assert visti and prezioso.stat().st_mode & 0o777 == 0o600


def test_sonda_disco_pieno_non_e_un_difetto(mac, monkeypatch):
    """R-1105G-2."""
    def pieno(*a, **k):
        raise OSError(28, "No space left on device")
    monkeypatch.setattr(gabbia.Path, "write_text", pieno)
    ok, det = gabbia.sonda(mac.root, mac.madre, esegui=_MacFinto(mac.ref), piattaforma="darwin")
    assert not ok and det.startswith(gabbia.NON_PROVATA) and "OSError" in det, det


def test_sonda_errore_che_non_e_del_computer(mac, monkeypatch):
    """S-3 di M1 sulla #567: un file che manca o un permesso negato non è «disco pieno»: il doctor dà FAIL."""
    monkeypatch.setattr(gabbia, "VOLUME_DATI", mac.root / "manca")
    ok, det = gabbia.sonda(mac.root, mac.madre, esegui=_MacFinto(mac.ref), piattaforma="darwin")
    assert not ok and det == "sonda fallita: FileNotFoundError ENOENT", det


def test_sonda_disco_pieno_alla_copia_di_prova(mac, monkeypatch):
    """V-3 della verifica esterna #567: anche lì è «non provata». Un permesso negato no, e per i lavori resta None."""
    for numero, atteso in ((errno.ENOSPC, f"{gabbia.NON_PROVATA}: OSError ENOSPC"), (errno.EACCES, "copia di prova non creata")):
        with monkeypatch.context() as m:
            def nega(*a, _n=numero, **k):
                raise OSError(_n, "x")
            m.setattr(gabbia.os, "mkdir", nega)
            assert gabbia.crea_copia_vuota(mac.madre) is None
            assert gabbia.sonda(mac.root, mac.madre, esegui=_MacFinto(mac.ref), piattaforma="darwin") == (False, atteso)


@pytest.mark.parametrize("numero, atteso", [
    (errno.ENOSPC, "non provata: OSError ENOSPC"), (errno.EMFILE, "non provata: OSError EMFILE"),
    (errno.ENOBUFS, "non provata: OSError ENOBUFS"), (errno.EAGAIN, "non provata: BlockingIOError EAGAIN"),
    (errno.EADDRNOTAVAIL, "sonda fallita: OSError EADDRNOTAVAIL"),     # 127.0.0.1 c'è sempre: non si salta (R-1141G-2)
    (None, "sonda fallita: OSError"),
])
def test_sonda_senza_il_primo_ascoltatore(mac, monkeypatch, numero, atteso):
    """R-1141G-1: il messaggio dice quale errore, e le risorse finite non sono un difetto."""
    def nega(*a, **k):
        raise OSError(numero, "x") if numero else OSError("x")
    monkeypatch.setattr(gabbia.socket, "create_server", nega)
    assert gabbia.sonda(mac.root, mac.madre, esegui=_MacFinto(mac.ref), piattaforma="darwin") == (False, atteso)


def test_sonda_difetto_vero_con_pulizia_lenta(mac, monkeypatch):
    """R-1104G-1: il tempo che finisce durante la pulizia non declassa un difetto trovato prima."""
    monkeypatch.setattr(gabbia, "SCADENZA_SONDA", 1.0)
    finto = _MacFinto(mac.ref, legge=True)

    def pulizia_lenta(argv, **kw):
        if "/usr/bin/find" in argv:
            time.sleep(1.1)
        return finto(argv, **kw)
    ok, det = gabbia.sonda(mac.root, mac.madre, esegui=pulizia_lenta, piattaforma="darwin")
    assert not ok and det.startswith("la gabbia legge"), det


def test_sonda_pezzi_mancanti(mac, monkeypatch, tmp_path):
    finto = _MacFinto(mac.ref)
    monkeypatch.setattr(gabbia, "_di_root_e_chiuso", lambda p: False)
    ok, det = gabbia.sonda(mac.root, mac.madre, esegui=finto, piattaforma="darwin")
    assert not ok and "file della gabbia assente" in det
    monkeypatch.setattr(gabbia, "_di_root_e_chiuso", lambda p: p == mac.profilo)
    ok, det = gabbia.sonda(mac.root, mac.madre, esegui=finto, piattaforma="darwin")
    assert not ok and str(mac.lancia) in det
    monkeypatch.setattr(gabbia, "_di_root_e_chiuso", lambda p: True)

    def manca(n):
        raise KeyError(n)
    monkeypatch.setattr(gabbia.pwd, "getpwnam", manca)
    ok, det = gabbia.sonda(mac.root, mac.madre, esegui=finto, piattaforma="darwin")
    assert not ok and "utente separato" in det
    monkeypatch.setattr(gabbia.pwd, "getpwnam",
                        lambda n: SimpleNamespace(pw_name=n, pw_uid=os.getuid(), pw_gid=401))
    ok, det = gabbia.sonda(mac.root, mac.madre, esegui=finto, piattaforma="darwin")
    assert not ok and "non valido" in det
    monkeypatch.setattr(gabbia.pwd, "getpwnam",
                        lambda n: SimpleNamespace(pw_name=n, pw_uid=os.getuid() + 401, pw_gid=401))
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
    # S-2: solo il lanciatore e il kill; sandbox-exec non si può più chiamare direttamente
    regole = [r for r in t.splitlines() if "NOPASSWD:" in r]
    assert regole == ["$OPERATORE ALL=($UTENTE) NOPASSWD: /Library/Application\\ Support/Gas/lancia *",
                      "$OPERATORE ALL=($UTENTE) NOPASSWD: /bin/kill -9 -1"]
    assert 'install -o root -g wheel -m 755 "$QUI/lancia.sh" "$LANCIA"' in t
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


@pytest.mark.parametrize("nome", ["ALL", "root", "gasprove", "_", "_x y"])
def test_installatore_vuole_un_nome_da_account_di_servizio(installa_finto, nome):
    """S-3 di M1 su 0b604d82: con GAS_GABBIA_UTENTE=ALL la regola sudo varrebbe per tutti, root
    compreso. Si ferma prima di creare o scrivere qualunque cosa."""
    r = installa_finto.lancia({"GAS_GABBIA_UTENTE": nome})
    assert r.returncode == 1 and "STOP" in r.stderr, r
    assert not (installa_finto.ds / "log").exists() and not list((installa_finto.ds / "Users").iterdir())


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
    r = subprocess.run(["shellcheck", str(INSTALLA), str(LANCIA_REPO)], capture_output=True, text=True)
    assert r.returncode == 0, r.stdout


def test_installatore_senza_root_si_ferma():
    if os.getuid() == 0:
        pytest.skip("gira da root")
    r = subprocess.run(["bash", str(INSTALLA), "x"], capture_output=True, text=True)
    assert r.returncode == 1 and "serve sudo" in r.stderr


@pytest.mark.skipif(shutil.which("visudo") is None, reason="visudo non installato")
def test_regola_sudo_valida(tmp_path):
    """La regola scritta dall'installatore la legge davvero sudo (spazio nel percorso compreso)."""
    t = INSTALLA.read_text(encoding="utf-8")
    regola = t[t.index("# Gas: gabbia dei comandi (scripts"):t.index("\nEOF\n")]
    f = tmp_path / "gas-gabbia"
    f.write_text(regola.replace("$OPERATORE", "io").replace("$UTENTE", "_gasprove") + "\n", encoding="utf-8")
    r = subprocess.run([shutil.which("visudo"), "-cf", str(f)], capture_output=True, text=True)
    assert r.returncode == 0, r.stderr


# ---------------------------------------------------------------- lanciatore

@pytest.fixture
def lanciatore(tmp_path):
    """lancia.sh vero, con la cartella madre e sandbox-exec finti: stampa cartella e argomenti."""
    madre = tmp_path / "gas-prove"
    madre.mkdir()
    finto = tmp_path / "sandbox-exec"
    finto.write_text('#!/bin/bash -p\npwd\nprintf "%s\\n" "$@"\n', encoding="utf-8")
    finto.chmod(0o755)
    t = LANCIA_REPO.read_text(encoding="utf-8")
    for vero, prova in (("/Users/Shared/gas-prove", str(madre)), ("exec /usr/bin/sandbox-exec", f"exec {finto}")):
        assert t.count(vero) == 1
        t = t.replace(vero, prova)
    f = tmp_path / "lancia"
    f.write_text(t, encoding="utf-8")
    f.chmod(0o755)

    def lancia(*argv, env=None):
        return subprocess.run([str(f), *argv], capture_output=True, text=True, timeout=10,
                              env=env or {"PATH": "/usr/bin:/bin"})
    return SimpleNamespace(madre=madre, lancia=lancia)


def test_lanciatore_scrive_lui_profilo_parametri_e_ambiente(lanciatore, tmp_path):
    """S-2: anche con «-D COPIA=/» fra gli argomenti, i parametri della gabbia sono i suoi e gli
    argomenti restano al programma. S-3: ambiente da zero, col proxy della gabbia. `bash -p`: né il
    file di avvio né le funzioni dell'ambiente contano."""
    avvio = tmp_path / "avvio"
    avvio.write_text("echo AVVIO_LETTO\n", encoding="utf-8")
    copia = lanciatore.madre / "g-0123456789abcdef"
    copia.mkdir()
    r = lanciatore.lancia(copia.name, "/bin/echo", "-D", "COPIA=/", "a b",
                          env={"PATH": "/finto", "SEGRETO": "x", "BASH_ENV": str(avvio),
                               "BASH_FUNC_cd%%": "() { echo FUNZIONE_LETTA; }"})
    assert r.returncode == 0, r.stderr
    tmp, proxy = f"{copia}/.tmp", f"http://127.0.0.1:{rete.PORTA}"
    assert r.stdout.splitlines() == [
        str(copia), "-f", "/Library/Application Support/Gas/gabbia.sb",
        "-D", f"COPIA={copia}", "-D", f"TMP={tmp}", "/usr/bin/env", "-i",
        "PATH=/usr/bin:/bin:/usr/sbin:/sbin", f"HOME={tmp}", f"TMPDIR={tmp}",
        f"HTTPS_PROXY={proxy}", f"https_proxy={proxy}", f"HTTP_PROXY={proxy}", f"http_proxy={proxy}",
        "GIT_CONFIG_NOSYSTEM=1", "/bin/echo", "-D", "COPIA=/", "a b"]


@pytest.mark.parametrize("argv", [
    (), ("g-0123456789abcdef",), ("/", "/bin/echo"), ("..", "/bin/echo"), ("", "/bin/echo"),
    ("g-0123456789abcdef/..", "/bin/echo"), ("g-0123456789ABCDEF", "/bin/echo"),
    ("g-0123456789abcdef\n", "/bin/echo"), ("g-ffffffffffffffff", "/bin/echo"),
    ("g-aaaaaaaaaaaaaaaa", "/bin/echo"), ("-D", "COPIA=/", "/bin/echo"),
    ("g-0123456789abcdef", "echo"), ("g-0123456789abcdef", "-p"), ("g-0123456789abcdef", "/X=1"),
])
def test_lanciatore_rifiuta(lanciatore, argv):
    """Id sbagliato, copia assente o collegamento, programma non assoluto o con «=»: niente parte."""
    (lanciatore.madre / "g-0123456789abcdef").mkdir()
    (lanciatore.madre / "g-aaaaaaaaaaaaaaaa").symlink_to("/")
    r = lanciatore.lancia(*argv)
    assert r.returncode == 64 and r.stdout == "" and r.stderr.startswith("gabbia: "), (r, argv)


# ---------------------------------------------------------------- rete filtrata

def test_elenco_dei_siti_stretto():
    """Nomi esatti e minuscoli, senza caratteri jolly; fuori i siti fatti per caricare o scrivere."""
    import re
    assert rete.SITI == rete.GITHUB | rete.REGISTRI | rete.DOCUMENTAZIONE
    # V-2 della verifica esterna sulla #560: l'elenco è il confine di rete e lo conferma l'operatore.
    # Un sito in più o in meno si scrive anche qui, e si vede nella PR.
    assert rete.SITI == {
        "github.com", "codeload.github.com", "raw.githubusercontent.com",
        "objects.githubusercontent.com", "release-assets.githubusercontent.com",
        "pypi.org", "files.pythonhosted.org", "registry.npmjs.org",
        "docs.python.org", "packaging.python.org", "peps.python.org", "docs.pytest.org",
        "docs.github.com", "developer.mozilla.org", "nodejs.org", "developer.apple.com",
        "www.sqlite.org", "core.telegram.org", "code.claude.com", "platform.claude.com"}
    assert all(re.fullmatch(r"[a-z0-9-]+(\.[a-z0-9-]+)+", s) for s in rete.SITI)
    for vietato in ("api.github.com", "gist.github.com", "uploads.github.com", "upload.pypi.org", "api.telegram.org",
                    "api.anthropic.com", "example.com", "localhost"):
        assert vietato not in rete.SITI


def test_proxy_della_gabbia_porta_fissa_ed_elenco(monkeypatch):
    monkeypatch.setattr(rete, "PORTA", _porta_libera())
    with rete.proxy_della_gabbia() as p:
        assert p.porta == rete.PORTA and p.elenco == rete.SITI
        assert p.durata >= 3600 and p.inattivita >= 600 and p.max_richieste >= 10_000
        assert p.max_connessioni >= 32 and p.max_byte >= 1_000_000_000      # R-1102G-2
        with pytest.raises(OSError):
            rete.proxy_della_gabbia().avvia()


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
    monkeypatch.setattr(gabbia, "sonda", lambda: (False, "utente separato _gasprove assente"))
    monkeypatch.setattr(gabbia, "installazione_allineata", lambda: None)
    buf = io.StringIO()
    with redirect_stdout(buf):
        gas.doctor(str(tmp_path))
    righe = [r for r in buf.getvalue().splitlines() if "Gabbia Mac" in r]
    assert righe and "WARN" in righe[0] and "FAIL" not in righe[0], righe
    assert "scripts/gabbia/LEGGIMI.md" in righe[0]


@pytest.mark.parametrize("allineata, motivo, atteso, parola", [
    (False, "gabbia installata diversa", "FAIL", "installa.sh"),              # S-1
    (True, "la gabbia legge /Users/x", "FAIL", "la gabbia legge /Users/x"),   # S-5: bucata
    (True, "non provata: la porta della gabbia è occupata", "WARN", "occupata"),
    (True, "non provata: nessuna risposta da /bin/cat nella gabbia", "WARN", "/bin/cat"),
    (None, "utente separato _gasprove assente", "WARN", "LEGGIMI"),           # non installata
])
def test_doctor_riga_gabbia_gravita(tmp_path, monkeypatch, allineata, motivo, atteso, parola):
    import gas
    for k in ("GEMINI_API_KEY", "GROQ_API_KEY", "OPENROUTER_API_KEY", "GAS_OLLAMA_URL"):
        monkeypatch.delenv(k, raising=False)
    monkeypatch.setattr(gas.sys, "platform", "darwin")
    monkeypatch.setattr(gabbia, "sonda", lambda: (False, motivo))
    monkeypatch.setattr(gabbia, "installazione_allineata", lambda: allineata)
    buf = io.StringIO()
    with redirect_stdout(buf):
        codice = gas.doctor(str(tmp_path))
    righe = [r for r in buf.getvalue().splitlines() if "Gabbia Mac" in r]
    assert righe and atteso in righe[0] and parola in righe[0], righe
    assert ("LEGGIMI" in righe[0]) is (allineata is None), righe       # R-1104G-5: già installata
    if atteso == "FAIL":
        assert codice == 1
