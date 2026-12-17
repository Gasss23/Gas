"""R4: backup cifrato su iCloud Drive (modules/backup/cifrato.py). Offline: `security` e
`hdiutil` sono finti e registrano argomenti e stdin, così si prova che la password non
compare mai negli argomenti né nei messaggi."""
import json
import logging
import os
import shutil
import signal
import stat
import time
import sqlite3
import subprocess
import sys
from datetime import datetime
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import gas  # noqa: E402
from modules.backup import cifrato  # noqa: E402

PW = "una-password-lunga-42"


class _Mac:
    """Finti `security` e `hdiutil`: create copia la cartella sorgente in un «disco»
    riconosciuto dal CONTENUTO del file immagine; attach rimette nel punto di montaggio il
    disco del file che riceve (con i `collegamenti` simbolici al posto dei file indicati);
    isencrypted risponde come il vero `hdiutil` (provato sul Mac: esito su stdout,
    intestazione su stderr)."""
    def __init__(self, pw=PW, rc_security=0, rc_create=0, rc_attach=0, rc_detach=0):
        self.pw, self.rc = pw, {"security": rc_security, "create": rc_create,
                                "attach": rc_attach, "detach": rc_detach}
        self.chiamate, self.dischi, self.visto_in_sorgente = [], {}, None
        self.cifrata, self.collegamenti = True, {}

    def __call__(self, cmd, input=None, **kw):
        cmd = list(cmd)
        self.chiamate.append((cmd, input))
        if cmd[0] == "security":
            out = (self.pw + "\n").encode() if self.rc["security"] == 0 else b""
            return subprocess.CompletedProcess(cmd, self.rc["security"], out, b"")
        azione = cmd[1]
        if azione == "isencrypted":
            cifrata = self.cifrata and Path(cmd[-1]).read_bytes().startswith(b"IMMAGINE-CIFRATA")
            out = b"encrypted: YES\n" if cifrata else b"encrypted: NO\n"
            err = b"blocksize: 512\npassphrase-count: 1\n" if cifrata else b""
            return subprocess.CompletedProcess(cmd, self.rc.get("isencrypted", 0), out, err)
        if azione == "create" and self.rc["create"] == 0:
            src = Path(cmd[cmd.index("-srcfolder") + 1])
            self.visto_in_sorgente = sorted(p.name for p in src.iterdir())
            contenuto = b"IMMAGINE-CIFRATA:" + Path(cmd[-1]).name.encode()
            Path(cmd[-1]).write_bytes(contenuto)
            self.dischi[contenuto] = {p.name: p.read_bytes() for p in src.iterdir()}
        if azione == "attach" and self.rc["attach"] == 0:
            punto = Path(cmd[cmd.index("-mountpoint") + 1])
            for nome, dati in self.dischi.get(Path(cmd[-1]).read_bytes(), {}).items():
                (punto / nome).write_bytes(dati)
            for nome, bersaglio in self.collegamenti.items():
                (punto / nome).unlink(missing_ok=True)
                (punto / nome).symlink_to(bersaglio)
        return subprocess.CompletedProcess(cmd, self.rc.get(azione, 0), b"", b"")


@pytest.fixture
def ambiente(tmp_path, monkeypatch):
    root = tmp_path / "Gas"
    root.mkdir()
    with sqlite3.connect(str(root / ".gas_memory.db")) as c:
        c.execute("create table t(x)")
        c.execute("insert into t values ('diario')")
    (root / ".env").write_text("GEMINI_API_KEY=segreta\n")
    (root / ".gas_history.json").write_text(json.dumps([{"role": "user", "content": "ciao"}]))
    dest = tmp_path / "iCloud" / "Gas (copie cifrate)"
    monkeypatch.setenv("GAS_BACKUP_CIFRATO_DIR", str(dest))
    monkeypatch.delenv("GAS_BACKUP_CIFRATO_KEEP", raising=False)
    sistema = tmp_path / "tmp"
    sistema.mkdir()
    monkeypatch.setattr(cifrato.tempfile, "tempdir", str(sistema))
    # #462 MEDIA: Gas lavora solo dentro gas-lavoro-<uid>, privata
    temp = sistema / f"gas-lavoro-{os.getuid()}"
    temp.mkdir(mode=0o700)
    os.chmod(temp, 0o700)
    return root, dest, temp


def _nessun_segreto(mac, *testi):
    for cmd, _ in mac.chiamate:
        assert all(PW not in a for a in cmd), cmd
    for t in testi:
        assert PW not in str(t)


def test_backup_cifrato_password_solo_su_stdin_e_niente_chiaro(ambiente):
    root, dest, temp = ambiente
    mac = _Mac()
    finale, msg = cifrato.crea_backup_cifrato(root, esegui=mac,
                                              adesso=datetime(2026, 12, 10, 3, 0, 0))
    assert finale == dest / "gas-20261210-030000.dmg"
    assert finale.read_bytes() == b"IMMAGINE-CIFRATA:" + finale.name.encode()
    assert oct(finale.stat().st_mode & 0o777) == "0o600"
    assert msg == "salvati .gas_memory.db, .env, .gas_history.json"
    assert mac.visto_in_sorgente == [".env", ".gas_history.json", ".gas_memory.db"]
    create = [c for c in mac.chiamate if c[0][:2] == ["hdiutil", "create"]][0]
    assert create[1] == PW.encode() + b"\0"
    assert ["-encryption", "AES-256"] == create[0][3:5] and "-stdinpass" in create[0]
    sec = mac.chiamate[0][0]
    assert sec[:2] == ["security", "find-generic-password"] and cifrato.SERVIZIO_PORTACHIAVI in sec
    _nessun_segreto(mac, msg)
    assert list(dest.iterdir()) == [finale]  # nessun temporaneo, nessuna copia in chiaro
    assert list(temp.iterdir()) == []        # cartella di lavoro tolta
    # la memoria è una copia vera fatta da SQLite
    db = mac.dischi[finale.read_bytes()][".gas_memory.db"]
    copia = temp / "x.db"
    copia.write_bytes(db)
    with sqlite3.connect(str(copia)) as c:
        assert c.execute("select x from t").fetchall() == [("diario",)]


def test_backup_file_mancanti_detti_e_nessun_file(ambiente):
    root, dest, _ = ambiente
    (root / ".env").unlink()
    finale, msg = cifrato.crea_backup_cifrato(root, esegui=_Mac())
    assert finale and "mancavano: .env" in msg
    for nome in (".gas_memory.db", ".gas_history.json"):
        (root / nome).unlink()
    assert cifrato.crea_backup_cifrato(root, esegui=_Mac()) == (
        None, "nessun file da salvare (memoria, .env e cronologia assenti)")


@pytest.mark.parametrize("mac,parola", [
    (_Mac(rc_security=44), "non trovata nel Portachiavi"),
    (_Mac(pw="corta"), "più corta di 12"),
    (_Mac(pw="con\0nullo-lunga-abbastanza"), "carattere nullo"),
    (_Mac(pw="password-lunga-è"), "caratteri non ammessi"),
    (_Mac(pw="password\tcon-tab"), "caratteri non ammessi"),
    (_Mac(pw="password-lunga-è".encode().hex()), "caratteri non ammessi"),
    (_Mac(pw="0123456789abcdef"), "solo di cifre e lettere a-f"),
])
def test_password_mancante_o_debole_niente_hdiutil(ambiente, mac, parola):
    root, dest, _ = ambiente
    finale, msg = cifrato.crea_backup_cifrato(root, esegui=mac)
    assert finale is None and parola in msg
    assert all(c[0][0] == "security" for c in mac.chiamate)
    assert not dest.exists()


def test_password_esadecimale_ma_stampabile_accettata(ambiente):
    """Bot #452 V-1: una password tutta esadecimale che decodificata è ASCII stampabile
    non può venire dalla forma esadecimale di `security -w`: si accetta."""
    root, _, _ = ambiente
    pw = "Gas-backup-ok!".encode().hex()
    finale, msg = cifrato.crea_backup_cifrato(root, esegui=_Mac(pw=pw))
    assert finale is not None and msg.startswith("salvati")


def test_hdiutil_fallito_niente_file_e_niente_chiaro(ambiente):
    root, dest, temp = ambiente
    finale, msg = cifrato.crea_backup_cifrato(root, esegui=_Mac(rc_create=1))
    assert finale is None and "hdiutil create non riuscito" in msg
    assert not dest.exists() and list(temp.iterdir()) == []


def test_eccezione_mai_crash_e_niente_testo(ambiente):
    root, _, temp = ambiente

    def _rotto(cmd, input=None, **kw):
        if cmd[0] == "security":
            return subprocess.CompletedProcess(cmd, 0, (PW + "\n").encode(), b"")
        raise OSError(f"segreto {PW} nel messaggio")

    finale, msg = cifrato.crea_backup_cifrato(root, esegui=_rotto)
    assert finale is None and msg == "backup cifrato non riuscito (OSError, dettagli nel log)"
    assert list(temp.iterdir()) == []


def test_rotazione_tiene_le_ultime(ambiente, monkeypatch):
    root, dest, _ = ambiente
    monkeypatch.setenv("GAS_BACKUP_CIFRATO_KEEP", "2")
    mac = _Mac()
    for ora in range(4):
        cifrato.crea_backup_cifrato(root, esegui=mac, adesso=datetime(2026, 12, 10, ora))
    (dest / "altro.txt").write_text("non mio")
    cifrato.crea_backup_cifrato(root, esegui=mac, adesso=datetime(2026, 12, 10, 9))
    assert sorted(p.name for p in dest.iterdir()) == [
        "altro.txt", "gas-20261210-030000.dmg", "gas-20261210-090000.dmg"]


def test_senza_destinazione(monkeypatch, tmp_path):
    monkeypatch.delenv("GAS_BACKUP_CIFRATO_DIR", raising=False)
    monkeypatch.setattr(cifrato, "ICLOUD_DRIVE", tmp_path / "manca")
    assert cifrato.crea_backup_cifrato(tmp_path, esegui=_Mac())[0] is None
    monkeypatch.setattr(cifrato, "ICLOUD_DRIVE", tmp_path)
    assert cifrato.cartella() == tmp_path / cifrato.NOME_CARTELLA


def test_ripristino_in_cartella_nuova(ambiente, tmp_path):
    root, dest, temp = ambiente
    mac = _Mac()
    finale, _ = cifrato.crea_backup_cifrato(root, esegui=mac)
    nuova = tmp_path / "ripristino"
    out, msg = cifrato.ripristina_backup_cifrato(finale, nuova, esegui=mac)
    assert out == nuova and "ripristinati .gas_memory.db, .env, .gas_history.json" in msg
    assert (nuova / ".env").read_text() == "GEMINI_API_KEY=segreta\n"
    attach = [c for c in mac.chiamate if c[0][:2] == ["hdiutil", "attach"]][0]
    assert attach[1] == PW.encode() + b"\0" and "-readonly" in attach[0]
    assert any(c[0][:2] == ["hdiutil", "detach"] for c in mac.chiamate)
    _nessun_segreto(mac, msg)
    assert list(temp.iterdir()) == []
    # mai sopra una cartella che c'è già
    assert cifrato.ripristina_backup_cifrato(finale, nuova, esegui=mac)[1].startswith(
        "la cartella di ripristino esiste già")


def test_ripristino_password_sbagliata_e_detach_fallito(ambiente, tmp_path):
    root, dest, temp = ambiente
    mac = _Mac()
    finale, _ = cifrato.crea_backup_cifrato(root, esegui=mac)
    out, msg = cifrato.ripristina_backup_cifrato(finale, tmp_path / "r1",
                                                 esegui=_Mac(rc_attach=1))
    assert out is None and "password sbagliata" in msg and not (tmp_path / "r1").exists()
    mac.rc["detach"] = 1  # immagine che resta montata: niente cancellazioni dentro
    out, _ = cifrato.ripristina_backup_cifrato(finale, tmp_path / "r2", esegui=mac)
    assert out is not None and len(list(temp.iterdir())) == 1


@pytest.mark.parametrize("guasto", ["non_cifrata", "codice_errore", "eccezione"])
def test_ripristino_immagine_non_cifrata_rifiutata(ambiente, tmp_path, guasto):
    """Seconda verifica claude.ai #452: un'immagine non cifrata (o che hdiutil non conferma
    cifrata) non si monta e la password non si legge nemmeno."""
    root, dest, temp = ambiente
    mac = _Mac()
    finale, _ = cifrato.crea_backup_cifrato(root, esegui=mac)
    if guasto == "non_cifrata":
        mac.cifrata = False
        esegui = mac
    elif guasto == "codice_errore":
        mac.rc["isencrypted"] = 1
        esegui = mac
    else:
        def esegui(cmd, input=None, **kw):
            if list(cmd)[:2] == ["hdiutil", "isencrypted"]:
                raise subprocess.TimeoutExpired(cmd, 1)
            return mac(cmd, input=input, **kw)
    prima = len(mac.chiamate)
    nuova = tmp_path / "ripristino"
    out, msg = cifrato.ripristina_backup_cifrato(finale, nuova, esegui=esegui)
    assert out is None and "non è cifrata" in msg and not nuova.exists()
    dopo = [c[0][:2] for c in mac.chiamate[prima:]]
    assert ["hdiutil", "attach"] not in dopo
    assert not any(c[0] == "security" for c in dopo)
    assert list(temp.iterdir()) == []


@pytest.mark.parametrize("quali", [(".env",), cifrato.FILE_SALVATI])
def test_ripristino_rifiuta_i_collegamenti(ambiente, tmp_path, quali):
    """Seconda verifica claude.ai #452 e R-933R4-2: un collegamento simbolico nell'immagine
    non porta qui un file qualsiasi del Mac. Gas non ne mette mai: la copia si rifiuta
    tutta, senza creare la cartella, e la risposta lo dice."""
    root, dest, temp = ambiente
    mac = _Mac()
    finale, _ = cifrato.crea_backup_cifrato(root, esegui=mac)
    fuori = tmp_path / "fuori.txt"
    fuori.write_text("FILE-QUALSIASI-DEL-MAC")
    mac.collegamenti = {n: str(fuori) for n in quali}
    nuova = tmp_path / "ripristino"
    out, msg = cifrato.ripristina_backup_cifrato(finale, nuova, esegui=mac)
    assert out is None and not nuova.exists()
    assert f"collegamenti ({', '.join(quali)})" in msg and "password" in msg
    assert any(c[0][:2] == ["hdiutil", "detach"] for c in mac.chiamate)
    assert list(temp.iterdir()) == []
    _nessun_segreto(mac, msg)


def test_ripristino_controllo_e_montaggio_sulla_stessa_copia(ambiente, tmp_path):
    """R-933R4-1: chi ha accesso a iCloud sostituisce il file tra il controllo e il
    montaggio (qui mentre si legge il Portachiavi). Si monta la copia privata già
    controllata, non il file sostituito."""
    root, dest, temp = ambiente
    mac = _Mac()
    finale, _ = cifrato.crea_backup_cifrato(root, esegui=mac)
    in_chiaro = b"IMMAGINE-IN-CHIARO"
    mac.dischi[in_chiaro] = {".env": b"ATTACCANTE=1\n"}

    def esegui(cmd, input=None, **kw):
        if list(cmd)[0] == "security":
            finale.write_bytes(in_chiaro)
        return mac(cmd, input=input, **kw)

    prima = len(mac.chiamate)
    nuova = tmp_path / "ripristino"
    out, msg = cifrato.ripristina_backup_cifrato(finale, nuova, esegui=esegui)
    assert out == nuova and (nuova / ".env").read_text() == "GEMINI_API_KEY=segreta\n"
    chiamate = [c[0] for c in mac.chiamate[prima:]]
    controllata = [c[-1] for c in chiamate if c[:2] == ["hdiutil", "isencrypted"]]
    montata = [c[-1] for c in chiamate if c[:2] == ["hdiutil", "attach"]]
    assert controllata == montata and len(montata) == 1
    assert Path(montata[0]).parent.parent == temp and Path(montata[0]) != finale
    assert list(temp.iterdir()) == []


def test_comando_solo_da_terminale(ambiente, monkeypatch, capsys):
    """Fuori dalla mano del modello: nessuno strumento «backup» nello schema; la CLI
    risponde all'uso sbagliato e passa la radice giusta."""
    root, _, _ = ambiente
    k = gas.GasKernel(root_dir=str(root), carica_storia=False)
    assert not any("backup" in t["function"]["name"] for t in k.tools_schema)
    assert gas.backup_cifrato_cmd(["cifrato", "x"], str(root)) == 1
    visti = []
    from modules import backup as _b
    monkeypatch.setattr(_b, "crea_backup_cifrato",
                        lambda r: (visti.append(r), (None, "prova"))[1])
    assert gas.backup_cifrato_cmd(["cifrato"], str(root)) == 1
    assert visti == [root.resolve()] and "[KO] backup cifrato: prova" in capsys.readouterr().out


def test_rotazione_non_tocca_mai_la_copia_nuova(ambiente, monkeypatch, caplog):
    """R-929R4-2 / R-930R4-2: le copie dal nome nel futuro (orologio sbagliato) non contano,
    non si cancellano e non fanno cancellare la copia appena fatta; R-929R4-3: una rotazione
    che fallisce non annulla il backup e lo dice nel log."""
    root, dest, _ = ambiente
    monkeypatch.setenv("GAS_BACKUP_CIFRATO_KEEP", "2")
    dest.mkdir(parents=True)
    for nome in ("gas-20991231-000000.dmg", "gas-20991230-000000.dmg"):
        (dest / nome).write_bytes(b"futuro")
    for ora in range(3):
        cifrato.crea_backup_cifrato(root, esegui=_Mac(), adesso=datetime(2026, 12, 10, ora))
    assert sorted(p.name for p in dest.iterdir()) == [
        "gas-20261210-010000.dmg", "gas-20261210-020000.dmg",
        "gas-20991230-000000.dmg", "gas-20991231-000000.dmg"]
    assert "2 copie con una data nel futuro" in caplog.text
    vero = cifrato.Path.iterdir
    monkeypatch.setattr(cifrato.Path, "iterdir", lambda self: (
        (_ for _ in ()).throw(PermissionError("x")) if self == dest else vero(self)))
    caplog.clear()
    finale2, msg = cifrato.crea_backup_cifrato(root, esegui=_Mac(),
                                               adesso=datetime(2026, 12, 10, 5))
    assert finale2 is not None and finale2.exists() and msg.startswith("salvati")
    assert "rotazione non riuscita: PermissionError" in caplog.text


def test_rotazione_keep_di_default_non_cancella_prima_del_tempo(ambiente):
    """R-930R4-3: col keep di default (14) e 8 copie vecchie non si cancella nulla."""
    root, dest, _ = ambiente
    dest.mkdir(parents=True)
    for giorno in range(1, 9):
        (dest / f"gas-202612{giorno:02d}-030000.dmg").write_bytes(b"vecchia")
    finale, _ = cifrato.crea_backup_cifrato(root, esegui=_Mac(),
                                            adesso=datetime(2026, 12, 10, 3))
    assert finale.exists() and len(list(dest.iterdir())) == 9


def test_rotazione_copia_bloccata_non_ferma_le_altre(ambiente, monkeypatch, caplog):
    """R-930R4-1: una copia vecchia che non si cancella (es. «Bloccata») non ferma le altre."""
    root, dest, _ = ambiente
    monkeypatch.setenv("GAS_BACKUP_CIFRATO_KEEP", "2")
    dest.mkdir(parents=True)
    for giorno in range(1, 6):
        (dest / f"gas-202612{giorno:02d}-030000.dmg").write_bytes(b"vecchia")
    bloccata = dest / "gas-20261201-030000.dmg"
    vero = cifrato.Path.unlink
    monkeypatch.setattr(cifrato.Path, "unlink", lambda self, *a, **k: (
        (_ for _ in ()).throw(PermissionError("x")) if self == bloccata else vero(self, *a, **k)))
    finale, msg = cifrato.crea_backup_cifrato(root, esegui=_Mac(),
                                              adesso=datetime(2026, 12, 10, 3))
    assert msg.startswith("salvati")
    assert sorted(p.name for p in dest.iterdir()) == [
        bloccata.name, "gas-20261205-030000.dmg", finale.name]
    assert "copia vecchia non cancellata (gas-20261201-030000.dmg): PermissionError" in caplog.text


def test_rotazione_margine_di_un_giorno(ambiente, monkeypatch):
    """R-931R4-1: una copia datata domani conta (e spinge fuori le vere più vecchie), una
    datata dopodomani no (resta e non conta), come nel CRM."""
    root, dest, _ = ambiente
    monkeypatch.setenv("GAS_BACKUP_CIFRATO_KEEP", "2")
    dest.mkdir(parents=True)
    for nome in ("gas-20261208-030000.dmg", "gas-20261209-030000.dmg",
                 "gas-20261211-000000.dmg", "gas-20261212-000000.dmg"):
        (dest / nome).write_bytes(b"x")
    finale, _ = cifrato.crea_backup_cifrato(root, esegui=_Mac(),
                                            adesso=datetime(2026, 12, 10, 3))
    assert sorted(p.name for p in dest.iterdir()) == [
        finale.name, "gas-20261211-000000.dmg", "gas-20261212-000000.dmg"]


def test_provvisori_vecchi_tolti_al_giro_dopo(ambiente):
    """Bot #452 V-2: il provvisorio di un'interruzione brusca si toglie al giro dopo; mai
    quello recente (backup in corso) né quello del processo stesso."""
    root, dest, _ = ambiente
    dest.mkdir(parents=True)
    vecchio = dest / ".gas-20261209-030000.dmg.tmp-1"
    recente = dest / ".gas-20261210-020000.dmg.tmp-2"
    mio = dest / f".gas-20261209-040000.dmg.tmp-{os.getpid()}"
    for p in (vecchio, recente, mio):
        p.write_bytes(b"cifrato")
    passato = datetime(2026, 12, 9).timestamp()
    os.utime(vecchio, (passato, passato))
    os.utime(mio, (passato, passato))
    finale, _ = cifrato.crea_backup_cifrato(root, esegui=_Mac(),
                                            adesso=datetime(2026, 12, 10, 3))
    assert finale.exists() and not vecchio.exists() and recente.exists() and mio.exists()


def test_radice_e_ripristino_di_default(ambiente, monkeypatch, tmp_path):
    """Bot #452 V-3: senza radice esplicita si salva la cartella di gas.py (non quella
    corrente); il ripristino di default va nella cartella Inizio."""
    from modules import backup as _b
    visti = []
    monkeypatch.setattr(_b, "crea_backup_cifrato",
                        lambda r: (visti.append(r), (None, "prova"))[1])
    monkeypatch.chdir(tmp_path)
    assert gas.backup_cifrato_cmd(["cifrato"]) == 1
    assert visti == [Path(gas.__file__).resolve().parent]
    casa = tmp_path / "casa"
    monkeypatch.setenv("HOME", str(casa))
    monkeypatch.setattr(_b, "ripristina_backup_cifrato",
                        lambda img, dest: (visti.append(dest), (None, "prova"))[1])
    assert gas.backup_cifrato_cmd(["ripristina", "x.dmg"]) == 1
    assert visti[-1].parent == casa and visti[-1].name.startswith("Gas-ripristino-")


def test_copia_fallita_niente_provvisori(ambiente, monkeypatch):
    root, dest, _ = ambiente
    monkeypatch.setattr(cifrato.os, "replace",
                        lambda a, b: (_ for _ in ()).throw(OSError("disco")))
    finale, msg = cifrato.crea_backup_cifrato(root, esegui=_Mac())
    assert finale is None and list(dest.iterdir()) == []


# ── Seconda verifica di sicurezza #452 (revisore indipendente, via M1): 3 BASSE ──

def _vecchia(p: Path, ore: float = 2) -> None:
    t = time.time() - ore * 3600
    os.utime(p, (t, t))


def test_cartelle_temporanee_vecchie_tolte_all_avvio(ambiente):
    """1. Le cartelle gas-backup-* e gas-ripristino-* lasciate da un processo ucciso si
    tolgono al giro dopo, se più vecchie di un'ora; mai quelle recenti, mai i
    collegamenti (né il loro bersaglio), mai un file."""
    root, dest, temp = ambiente
    fuori = temp.parent / "fuori"
    fuori.mkdir()
    (fuori / "da_non_toccare").write_text("x")
    vecchie = [temp / "gas-backup-aaaaaaaa", temp / "gas-ripristino-bbbbbbbb"]
    for d in vecchie:
        (d / "dati").mkdir(parents=True)
        (d / "dati" / ".env").write_text("GEMINI_API_KEY=in-chiaro\n")
        _vecchia(d)
    recente = temp / "gas-backup-cccccccc"
    recente.mkdir()
    link = temp / "gas-backup-linklink"
    link.symlink_to(fuori)
    os.utime(link, (time.time() - 7200, time.time() - 7200), follow_symlinks=False)
    file_ = temp / "gas-ripristino-filefile"
    file_.write_text("x")
    _vecchia(file_)
    finale, msg = cifrato.crea_backup_cifrato(root, esegui=_Mac())
    assert finale is not None, msg
    assert not any(d.exists() for d in vecchie)
    assert recente.exists() and link.is_symlink() and file_.exists()
    assert (fuori / "da_non_toccare").read_text() == "x"


def test_cartella_di_ripristino_ancora_montata_mai_tolta(ambiente, monkeypatch):
    root, dest, temp = ambiente
    montata = temp / "gas-ripristino-dddddddd"
    (montata / "punto").mkdir(parents=True)
    _vecchia(montata)
    monkeypatch.setattr(cifrato.os.path, "ismount", lambda p: str(p).endswith("punto"))
    cifrato._pulisci_temporanee_vecchie(temp)
    assert montata.exists()


def test_sigterm_diventa_eccezione_e_pulisce(ambiente):
    """1. Con SIGTERM durante il backup la cartella temporanea (con i file in chiaro) si
    cancella comunque, perché il segnale diventa un'eccezione e il `finally` gira."""
    root, dest, temp = ambiente
    vecchio = signal.signal(signal.SIGTERM, signal.SIG_DFL)  # R-953R4-1

    class _Ucciso(_Mac):
        def __call__(self, cmd, input=None, **kw):
            if cmd[:2] == ["hdiutil", "create"]:
                signal.raise_signal(signal.SIGTERM)
            return super().__call__(cmd, input=input, **kw)

    try:
        with pytest.raises(SystemExit):
            cifrato.crea_backup_cifrato(root, esegui=_Ucciso())
        assert list(temp.iterdir()) == []
        assert signal.getsignal(signal.SIGTERM) is signal.SIG_DFL  # gestore di prima rimesso
    finally:
        signal.signal(signal.SIGTERM, vecchio)


def test_provvisorio_non_segue_i_collegamenti(ambiente):
    """2. Il provvisorio in iCloud si crea con O_EXCL|O_NOFOLLOW: un collegamento messo
    al suo posto non viene seguito (il bersaglio resta com'era) e non viene tolto."""
    root, dest, temp = ambiente
    dest.mkdir(parents=True)
    bersaglio = temp.parent / "bersaglio.txt"
    bersaglio.write_text("ORIGINALE")
    adesso = datetime(2026, 12, 10, 3)
    trappola = dest / f".gas-20261210-030000.dmg.tmp-{os.getpid()}"
    trappola.symlink_to(bersaglio)
    finale, msg = cifrato.crea_backup_cifrato(root, esegui=_Mac(), adesso=adesso)
    assert finale is None and "non riuscito" in msg
    assert bersaglio.read_text() == "ORIGINALE" and trappola.is_symlink()
    assert not (dest / "gas-20261210-030000.dmg").exists()


def test_provvisorio_creato_0600_con_i_byte_dell_immagine(ambiente):
    root, dest, temp = ambiente
    finale, _ = cifrato.crea_backup_cifrato(root, esegui=_Mac(), adesso=datetime(2026, 12, 10, 4))
    assert finale.read_bytes().startswith(b"IMMAGINE-CIFRATA")
    assert stat.S_IMODE(finale.stat().st_mode) == 0o600


def test_ripristino_fallito_a_meta_toglie_solo_quello_che_ha_creato(ambiente, tmp_path,
                                                                    monkeypatch):
    """3. Se la copia si ferma a metà, la cartella creata da questa chiamata (con dentro
    il .env in chiaro) e le cartelle superiori create al volo si tolgono; quelle che
    c'erano già restano. Le cartelle create sono 0700."""
    root, dest, temp = ambiente
    mac = _Mac()
    finale, _ = cifrato.crea_backup_cifrato(root, esegui=mac)
    esistente = tmp_path / "esistente"
    esistente.mkdir()
    (esistente / "mio.txt").write_text("resta")
    nuova = esistente / "a" / "b" / "ripristino"
    vera = cifrato.shutil.copyfile
    chiamate = []

    def _copia(src, dst, *a, **k):
        chiamate.append(dst)
        if len(chiamate) == 3:  # dopo la copia privata e il primo file
            raise OSError("disco pieno")
        return vera(src, dst, *a, **k)
    monkeypatch.setattr(cifrato.shutil, "copyfile", _copia)
    out, msg = cifrato.ripristina_backup_cifrato(finale, nuova, esegui=mac)
    assert out is None and "non riuscito" in msg
    assert not (esistente / "a").exists()
    assert (esistente / "mio.txt").read_text() == "resta"


def test_ripristino_cartelle_create_0700(ambiente, tmp_path):
    root, dest, temp = ambiente
    mac = _Mac()
    finale, _ = cifrato.crea_backup_cifrato(root, esegui=mac)
    nuova = tmp_path / "su" / "giu" / "ripristino"
    out, msg = cifrato.ripristina_backup_cifrato(finale, nuova, esegui=mac)
    assert out == nuova, msg
    for d in (tmp_path / "su", tmp_path / "su" / "giu", nuova):
        assert stat.S_IMODE(d.stat().st_mode) == 0o700, d


@pytest.mark.parametrize("dove", ["Documents", "Desktop", "Library/Mobile Documents/x"])
def test_ripristino_mai_in_una_cartella_sincronizzata(ambiente, tmp_path, monkeypatch, dove):
    """3. (bot #452 V-1) .env e memoria in chiaro mai dentro Documenti, Scrivania o
    iCloud Drive: il ripristino si rifiuta prima di aprire l'immagine."""
    root, dest, temp = ambiente
    mac = _Mac()
    finale, _ = cifrato.crea_backup_cifrato(root, esegui=mac)
    casa = tmp_path / "casa"
    (casa / dove).mkdir(parents=True)
    monkeypatch.setenv("HOME", str(casa))
    prima = len(mac.chiamate)
    out, msg = cifrato.ripristina_backup_cifrato(finale, casa / dove / "rip", esegui=mac)
    assert out is None and "sincronizzata" in msg
    assert not (casa / dove / "rip").exists() and len(mac.chiamate) == prima


class _MacScambio(_Mac):
    """Durante l'attach (dopo `security`) qualcuno crea la cartella di destinazione:
    `come` = «link» verso una cartella viva, oppure «cartella» vera con un suo file."""
    def __init__(self, dest, viva, come):
        super().__init__()
        self.dest, self.viva, self.come = dest, viva, come

    def __call__(self, cmd, input=None, **kw):
        if cmd[:2] == ["hdiutil", "attach"]:
            if self.come == "link":
                self.dest.parent.mkdir(parents=True, exist_ok=True)
                self.dest.symlink_to(self.viva)
            else:
                self.dest.mkdir(parents=True)
                (self.dest / "suo.txt").write_text("di altri")
        return super().__call__(cmd, input=input, **kw)


@pytest.mark.parametrize("come", ["link", "cartella"])
def test_ripristino_dest_nata_nel_frattempo_mai_riusata(ambiente, tmp_path, come):
    """B-951R4-1: se la cartella di destinazione nasce durante il ripristino (anche come
    collegamento verso i file vivi di Gas), il ripristino fallisce: niente copiato dentro,
    niente tolto. Qui le superiori le crea chi fa lo scambio; quelle create da noi sono in
    test_ripristino_superiori_nostre_mai_tolte_con_dentro_altro."""
    root, dest, temp = ambiente
    viva = tmp_path / "viva"
    viva.mkdir()
    (viva / ".env").write_text("VIVO\n")
    nuova = tmp_path / "x" / "y" / "rip"
    mac = _MacScambio(nuova, viva, come)
    finale, _ = cifrato.crea_backup_cifrato(root, esegui=mac, adesso=datetime(2026, 12, 10, 5))
    out, msg = cifrato.ripristina_backup_cifrato(finale, nuova, esegui=mac)
    assert out is None and "non riuscito" in msg, msg
    assert (viva / ".env").read_text() == "VIVO\n" and sorted(p.name for p in viva.iterdir()) == [".env"]
    if come == "link":
        assert nuova.is_symlink()
    else:
        assert (nuova / "suo.txt").read_text() == "di altri"
        assert sorted(p.name for p in nuova.iterdir()) == ["suo.txt"]


def test_ripristino_risolve_i_collegamenti_prima_dei_punti(ambiente, tmp_path, monkeypatch):
    """R-951R4-2: «casa/link/../rip» con link verso Documents/sub scrive in Documents/rip:
    va rifiutato."""
    root, dest, temp = ambiente
    mac = _Mac()
    finale, _ = cifrato.crea_backup_cifrato(root, esegui=mac)
    casa = tmp_path / "casa"
    (casa / "Documents" / "sub").mkdir(parents=True)
    (casa / "link").symlink_to(casa / "Documents" / "sub")
    monkeypatch.setenv("HOME", str(casa))
    out, msg = cifrato.ripristina_backup_cifrato(finale, Path(str(casa / "link") + "/../rip"),
                                                 esegui=mac)
    assert out is None and "sincronizzata" in msg
    assert not (casa / "Documents" / "rip").exists()


def test_ripristino_sincronizzata_senza_badare_alle_maiuscole(ambiente, tmp_path, monkeypatch):
    """R-951R4-3: sul Mac (APFS) «~/documents» è Documenti: rifiutato anche in minuscolo."""
    root, dest, temp = ambiente
    mac = _Mac()
    finale, _ = cifrato.crea_backup_cifrato(root, esegui=mac)
    casa = tmp_path / "casa"
    casa.mkdir()
    monkeypatch.setenv("HOME", str(casa))
    out, msg = cifrato.ripristina_backup_cifrato(finale, casa / "documents" / "rip", esegui=mac)
    assert out is None and "sincronizzata" in msg


def test_provvisorio_mai_sopra_un_file_che_c_e_gia(ambiente):
    """R-951R4-4: O_EXCL ferma anche un file normale (o un hardlink) col nome del
    provvisorio, non solo un collegamento."""
    root, dest, temp = ambiente
    dest.mkdir(parents=True)
    altro = dest / f".gas-20261210-030000.dmg.tmp-{os.getpid()}"
    altro.write_text("ALTRO")
    finale, msg = cifrato.crea_backup_cifrato(root, esegui=_Mac(),
                                              adesso=datetime(2026, 12, 10, 3))
    assert finale is None and altro.read_text() == "ALTRO"


def test_provvisorio_tolto_se_la_copia_si_ferma(ambiente, monkeypatch):
    """R-951R4-4: se la copia dei byte nel provvisorio fallisce, il provvisorio (creato da
    noi) si toglie."""
    root, dest, temp = ambiente
    monkeypatch.setattr(cifrato.shutil, "copyfileobj",
                        lambda *a, **k: (_ for _ in ()).throw(OSError("disco pieno")))
    finale, msg = cifrato.crea_backup_cifrato(root, esegui=_Mac())
    assert finale is None and list(dest.iterdir()) == []


def test_ripristino_pulisce_le_temporanee_vecchie(ambiente, tmp_path):
    root, dest, temp = ambiente
    mac = _Mac()
    finale, _ = cifrato.crea_backup_cifrato(root, esegui=mac)
    vecchia = temp / "gas-backup-zzzzzzzz"
    vecchia.mkdir()
    _vecchia(vecchia)
    out, msg = cifrato.ripristina_backup_cifrato(finale, tmp_path / "rip2", esegui=mac)
    assert out is not None, msg
    assert not vecchia.exists()


def test_sighup_diventa_eccezione_come_sigterm(ambiente):
    vecchio = signal.signal(signal.SIGHUP, signal.SIG_DFL)  # R-953R4-1
    try:
        with pytest.raises(SystemExit):
            with cifrato._sigterm_come_eccezione():
                signal.raise_signal(signal.SIGHUP)
        assert signal.getsignal(signal.SIGHUP) is signal.SIG_DFL
    finally:
        signal.signal(signal.SIGHUP, vecchio)


def test_ripristino_superiori_nostre_mai_tolte_con_dentro_altro(ambiente, tmp_path,
                                                                monkeypatch):
    """R-952R4-2: superiori create da noi, poi `dest` nata (di altri) prima della nostra
    mkdir: il ripristino fallisce e le superiori si tolgono solo con rmdir, quindi la
    cartella di altri e il suo file restano."""
    root, dest, temp = ambiente
    mac = _Mac()
    finale, _ = cifrato.crea_backup_cifrato(root, esegui=mac)
    nuova = tmp_path / "p" / "q" / "rip"
    vera = cifrato._crea_superiori_0700

    def _e_poi_altri(d, create):
        vera(d, create)
        d.mkdir()
        (d / "suo.txt").write_text("di altri")
    monkeypatch.setattr(cifrato, "_crea_superiori_0700", _e_poi_altri)
    out, msg = cifrato.ripristina_backup_cifrato(finale, nuova, esegui=mac)
    assert out is None and "non riuscito" in msg
    assert (nuova / "suo.txt").read_text() == "di altri"


def test_ripristino_superiore_non_creata_toglie_quelle_gia_fatte(ambiente, tmp_path,
                                                                 monkeypatch):
    """R-952R4-2: se la mkdir di una superiore fallisce a metà, quelle già create da
    questa chiamata si tolgono (l'elenco si aggiorna solo dopo ogni mkdir riuscita)."""
    root, dest, temp = ambiente
    mac = _Mac()
    finale, _ = cifrato.crea_backup_cifrato(root, esegui=mac)
    esistente = tmp_path / "esistente"
    esistente.mkdir()
    nuova = esistente / "a" / "b" / "rip"
    vera = Path.mkdir

    def _mkdir(self, *a, **k):
        if self == nuova.parent:
            raise PermissionError("negato")
        return vera(self, *a, **k)
    monkeypatch.setattr(Path, "mkdir", _mkdir)
    out, msg = cifrato.ripristina_backup_cifrato(finale, nuova, esegui=mac)
    assert out is None and "non riuscito" in msg
    assert list(esistente.iterdir()) == []


def test_segnale_ignorato_resta_ignorato(ambiente):
    """R-952R4-1: con `nohup` SIGHUP è ignorato: il backup non lo trasforma in uscita."""
    vecchio = signal.signal(signal.SIGHUP, signal.SIG_IGN)
    try:
        with cifrato._sigterm_come_eccezione():
            assert signal.getsignal(signal.SIGHUP) is signal.SIG_IGN
            signal.raise_signal(signal.SIGHUP)
        assert signal.getsignal(signal.SIGHUP) is signal.SIG_IGN
    finally:
        signal.signal(signal.SIGHUP, vecchio)


def test_percorso_con_nul_rifiutato_senza_eccezioni(ambiente):
    root, dest, temp = ambiente
    mac = _Mac()
    finale, _ = cifrato.crea_backup_cifrato(root, esegui=mac)
    out, msg = cifrato.ripristina_backup_cifrato(finale, Path("/tmp/a\0b"), esegui=mac)
    assert out is None


def test_pulizia_mai_fuori_dalla_cartella_di_lavoro(ambiente):
    """#462 MEDIA (secondo passaggio): una cartella gas-backup-* di altri nella cartella
    temporanea di sistema non si tocca mai, anche se vecchia; dentro la cartella di lavoro
    si tolgono solo i nomi fatti da mkdtemp."""
    root, dest, temp = ambiente
    sistema = temp.parent
    altrui = [sistema / "gas-backup-mio-progetto", sistema / "gas-ripristino-abcdefgh",
              temp / "gas-backup-mio-progetto"]
    for d in altrui:
        d.mkdir()
        (d / "importante.txt").write_text("mio")
        _vecchia(d)
    finale, msg = cifrato.crea_backup_cifrato(root, esegui=_Mac())
    assert finale is not None, msg
    for d in altrui:
        assert (d / "importante.txt").read_text() == "mio", d


@pytest.mark.parametrize("come", ["link", "file", "altri"])
def test_cartella_di_lavoro_non_sicura_rifiutata(ambiente, monkeypatch, come):
    """#462 MEDIA: la cartella di lavoro deve essere una cartella vera, dell'utente, 0700:
    se no backup e ripristino si fermano, senza scrivere niente."""
    root, dest, temp = ambiente
    mac = _Mac()
    finale, _ = cifrato.crea_backup_cifrato(root, esegui=mac)
    altrove = temp.parent / "altrove"
    altrove.mkdir(mode=0o700)  # R-954R4-1: 0700, così a fermare il «link» è solo il controllo
    os.chmod(altrove, 0o700)   # sul collegamento, non i permessi del bersaglio
    if come == "link":
        temp.rmdir()
        temp.symlink_to(altrove)
    elif come == "file":
        temp.rmdir()
        temp.write_text("")
        os.chmod(temp, 0o600)
    else:
        vero = os.getuid()
        monkeypatch.setattr(cifrato.os, "getuid", lambda: vero + 1)
        (temp.parent / f"gas-lavoro-{vero + 1}").mkdir(mode=0o700)
    out, msg = cifrato.crea_backup_cifrato(root, esegui=_Mac(),
                                           adesso=datetime(2026, 12, 10, 6))
    assert out is None and "cartella di lavoro" in msg, msg
    out, msg = cifrato.ripristina_backup_cifrato(finale, temp.parent.parent / "rip9",
                                                 esegui=mac)
    assert out is None and "cartella di lavoro" in msg, msg
    assert list(altrove.iterdir()) == []


def test_secondo_segnale_non_interrompe_la_pulizia(ambiente):
    """#462 BASSA 2: al primo segnale il gestore passa a SIG_IGN, così un secondo
    SIGTERM durante i `finally` non ferma la pulizia delle copie in chiaro."""
    vecchio = signal.signal(signal.SIGTERM, signal.SIG_DFL)
    pulito = []
    try:
        with pytest.raises(SystemExit):
            with cifrato._sigterm_come_eccezione():
                try:
                    signal.raise_signal(signal.SIGTERM)
                finally:
                    signal.raise_signal(signal.SIGTERM)  # secondo, durante la pulizia
                    pulito.append(True)
        assert pulito == [True]
        assert signal.getsignal(signal.SIGTERM) is signal.SIG_DFL
    finally:
        signal.signal(signal.SIGTERM, vecchio)


def test_ripristino_ucciso_durante_attach_stacca_prima_di_cancellare(ambiente, tmp_path,
                                                                     monkeypatch):
    """#462 BASSA 3: se il segnale arriva mentre `hdiutil attach` ha già montato, il
    `finally` vede il punto montato: prima stacca, poi cancella la cartella di lavoro."""
    root, dest, temp = ambiente

    class _UccisoInAttach(_Mac):
        montato = False

        def __call__(self, cmd, input=None, **kw):
            r = super().__call__(cmd, input=input, **kw)
            if cmd[:2] == ["hdiutil", "attach"]:
                self.montato = True
                signal.raise_signal(signal.SIGTERM)
            if cmd[:2] == ["hdiutil", "detach"]:
                self.montato = False
            return r

    mac = _UccisoInAttach()
    finale, _ = cifrato.crea_backup_cifrato(root, esegui=mac)  # crea non monta
    vera_rmtree = cifrato.shutil.rmtree
    montato_al_rmtree = []

    def _rmtree(p, *a, **k):
        montato_al_rmtree.append(mac.montato)
        return vera_rmtree(p, *a, **k)
    monkeypatch.setattr(cifrato.shutil, "rmtree", _rmtree)
    monkeypatch.setattr(cifrato.os.path, "ismount",
                        lambda p: mac.montato and str(p).endswith("punto"))
    vecchio = signal.signal(signal.SIGTERM, signal.SIG_DFL)
    try:
        with pytest.raises(SystemExit):
            cifrato.ripristina_backup_cifrato(finale, tmp_path / "rip8", esegui=mac)
    finally:
        signal.signal(signal.SIGTERM, vecchio)
    assert any(c[0][:2] == ["hdiutil", "detach"] for c in mac.chiamate)
    assert montato_al_rmtree and not any(montato_al_rmtree)
    assert list(temp.iterdir()) == []


def test_regole_fisse_salvate_e_ripristinate(ambiente, tmp_path):
    """R-948R6M-2 (decisione di M1, 11-12): gas_regole.md entra nel backup cifrato."""
    root, dest, temp = ambiente
    (root / "gas_regole.md").write_text("## Chi non contattare\n- Rossi\n")
    mac = _Mac()
    finale, msg = cifrato.crea_backup_cifrato(root, esegui=mac)
    assert msg == "salvati .gas_memory.db, .env, .gas_history.json, gas_regole.md"
    assert "gas_regole.md" in mac.visto_in_sorgente
    assert list(dest.iterdir()) == [finale]  # nessuna copia in chiaro accanto
    nuova = tmp_path / "ripristino"
    out, msg2 = cifrato.ripristina_backup_cifrato(finale, nuova, esegui=mac)
    assert out == nuova and "gas_regole.md" in msg2
    assert (nuova / "gas_regole.md").read_text() == "## Chi non contattare\n- Rossi\n"
    assert oct((nuova / "gas_regole.md").stat().st_mode & 0o777) == "0o600"
    _nessun_segreto(mac, msg)


def test_regole_fisse_assenti_non_sono_mancanti(ambiente):
    root, dest, _ = ambiente
    finale, msg = cifrato.crea_backup_cifrato(root, esegui=_Mac())
    assert finale and "gas_regole" not in msg and "mancavano" not in msg


def test_solo_regole_fisse_non_fanno_un_backup(ambiente):
    """Verifica esterna #470 V-1: senza memoria, .env e cronologia resta «nessun file
    da salvare» anche se gas_regole.md c'è; nessuna immagine creata."""
    root, dest, _ = ambiente
    for nome in (".gas_memory.db", ".env", ".gas_history.json"):
        (root / nome).unlink()
    (root / "gas_regole.md").write_text("regole\n")
    mac = _Mac()
    assert cifrato.crea_backup_cifrato(root, esegui=mac) == (
        None, "nessun file da salvare (memoria, .env e cronologia assenti)")
    assert not any(c[0][:2] == ["hdiutil", "create"] for c in mac.chiamate)
    assert not dest.exists() or list(dest.iterdir()) == []


def test_regole_fisse_collegamento_non_ripristinato(ambiente, tmp_path):
    """Come per gli altri file: un collegamento nell'immagine ferma il ripristino."""
    root, dest, _ = ambiente
    (root / "gas_regole.md").write_text("regole\n")
    mac = _Mac()
    finale, _ = cifrato.crea_backup_cifrato(root, esegui=mac)
    mac.collegamenti = {"gas_regole.md": tmp_path / "altro"}
    out, msg = cifrato.ripristina_backup_cifrato(finale, tmp_path / "rip", esegui=mac)
    assert out is None and "collegamenti" in msg and "gas_regole.md" in msg


def test_regole_fisse_illeggibili_non_fanno_perdere_il_resto(ambiente, monkeypatch):
    """R-958R4-1: un gas_regole.md illeggibile si salta e lo si dice; memoria, .env e
    cronologia si salvano lo stesso."""
    root, dest, _ = ambiente
    (root / "gas_regole.md").write_text("regole\n")
    vera = cifrato.shutil.copyfile

    def copia(src, dst, *a, **kw):
        if Path(src).name == "gas_regole.md":
            Path(dst).write_text("## Chi non con")  # R-959R4-1: metà file, poi l'errore
            raise OSError("errore di I/O")
        return vera(src, dst, *a, **kw)
    monkeypatch.setattr(cifrato.shutil, "copyfile", copia)
    mac = _Mac()
    finale, msg = cifrato.crea_backup_cifrato(root, esegui=mac)
    assert finale is not None
    assert msg.startswith("salvati .gas_memory.db, .env, .gas_history.json")
    assert "non salvati perché non leggibili: gas_regole.md" in msg and "mancavano" not in msg
    assert "gas_regole.md" not in mac.visto_in_sorgente


def test_regole_fisse_chmod_fallita_non_fa_perdere_il_resto(ambiente, monkeypatch):
    """Secondo passaggio di M1 su #470, BASSA 2: se fallisce la chmod a 0600 del file
    delle regole, si salta solo quel file (tolto dalla copia) e il resto si salva."""
    root, dest, _ = ambiente
    (root / "gas_regole.md").write_text("regole\n")
    vera = cifrato.os.chmod

    def chmod(p, *a, **kw):
        if Path(p).name == "gas_regole.md":
            raise PermissionError("chmod negata")
        return vera(p, *a, **kw)
    monkeypatch.setattr(cifrato.os, "chmod", chmod)
    mac = _Mac()
    finale, msg = cifrato.crea_backup_cifrato(root, esegui=mac)
    assert finale is not None
    assert msg.startswith("salvati .gas_memory.db, .env, .gas_history.json")
    assert "non salvati perché non leggibili: gas_regole.md" in msg and "mancavano" not in msg
    assert "gas_regole.md" not in mac.visto_in_sorgente


def test_regole_illeggibili_non_sotto_mancavano(ambiente, monkeypatch):
    """S470-4 (secondo passaggio di M1 su #470): un file obbligatorio assente e le regole
    fisse illeggibili finiscono in due note diverse, non tutte sotto «mancavano»."""
    root, dest, _ = ambiente
    (root / ".env").unlink()
    (root / "gas_regole.md").write_text("regole\n")
    vera = cifrato.shutil.copyfile

    def copia(src, dst, *a, **kw):
        if Path(src).name == "gas_regole.md":
            raise PermissionError("negato")
        return vera(src, dst, *a, **kw)
    monkeypatch.setattr(cifrato.shutil, "copyfile", copia)
    finale, msg = cifrato.crea_backup_cifrato(root, esegui=_Mac())
    assert finale is not None
    assert msg == ("salvati .gas_memory.db, .gas_history.json (mancavano: .env; "
                   "non salvati perché non leggibili: gas_regole.md)")


def test_ripristino_solo_regole_rifiutato(ambiente, tmp_path):
    """S470-3: come la creazione, il ripristino rifiuta un'immagine con le sole regole fisse
    (Gas non fa copie così) e non lascia file nella cartella di destinazione."""
    root, dest, _ = ambiente
    (root / "gas_regole.md").write_text("## Chi non contattare\n- Rossi\n")
    mac = _Mac()
    finale, _ = cifrato.crea_backup_cifrato(root, esegui=mac)
    contenuto = finale.read_bytes()
    mac.dischi[contenuto] = {"gas_regole.md": mac.dischi[contenuto]["gas_regole.md"]}
    nuova = tmp_path / "ripristino"
    out, msg = cifrato.ripristina_backup_cifrato(finale, nuova, esegui=mac)
    assert out is None and "solo le regole fisse" in msg
    assert not nuova.exists()
    # con anche un file obbligatorio il ripristino va
    mac.dischi[contenuto][".env"] = b"GEMINI_API_KEY=segreta\n"
    out, msg = cifrato.ripristina_backup_cifrato(finale, nuova, esegui=mac)
    assert out == nuova and "gas_regole.md" in msg and ".env" in msg


def test_regole_non_tolte_fermano_il_backup(ambiente, monkeypatch, caplog):
    """R-962R4-1: se la chmod delle regole fallisce e il file non si riesce nemmeno a
    togliere, non deve finire nell'immagine (sarebbe a metà o con permessi sbagliati): il
    backup si ferma con un KO, senza creare l'immagine."""
    root, dest, temp = ambiente
    (root / "gas_regole.md").write_text("regole\n")
    vera_chmod, vero_unlink = cifrato.os.chmod, Path.unlink

    def chmod(p, *a, **kw):
        if Path(p).name == "gas_regole.md":
            raise PermissionError("chmod negata")
        return vera_chmod(p, *a, **kw)

    def unlink(self, *a, **kw):
        if self.name == "gas_regole.md":
            raise PermissionError("unlink negato")
        return vero_unlink(self, *a, **kw)
    vero_lstat = cifrato.os.lstat

    def lstat(p, *a, **kw):
        # R-983R4-1: anche il controllo dopo l'unlink fallisce (non «inesistente»): con
        # `os.path.lexists` al posto di `_esiste_ancora` il backup andrebbe avanti.
        if Path(p).name == "gas_regole.md" and Path(p).parent.name == "dati":
            raise PermissionError("lstat negato")
        return vero_lstat(p, *a, **kw)
    monkeypatch.setattr(cifrato.os, "chmod", chmod)
    monkeypatch.setattr(Path, "unlink", unlink)
    monkeypatch.setattr(cifrato.os, "lstat", lstat)
    mac = _Mac()
    with caplog.at_level(logging.WARNING, logger=cifrato.log.name):
        finale, msg = cifrato.crea_backup_cifrato(root, esegui=mac)
    assert "il backup si ferma" in caplog.text
    assert finale is None and msg.startswith("backup cifrato non riuscito (PermissionError")
    assert not any(c[0][:2] == ["hdiutil", "create"] for c in mac.chiamate)
    assert not dest.exists() or list(dest.iterdir()) == []
    # Qui `rmtree` (che usa os.unlink, non Path.unlink) pulisce la cartella di lavoro. Con un
    # unlink che fallisce davvero la copia resterebbe lì, nella cartella privata 0700 (R-982R4-1,
    # preesistente): il punto di questo test è che non finisce nell'immagine.
    assert list(temp.iterdir()) == []


def test_esiste_ancora_chiuso_nel_dubbio(tmp_path, monkeypatch):
    """R-982R4-2: solo «non esiste» dà False; un errore diverso nel controllo conta come
    «c'è ancora», così il backup si ferma invece di andare avanti."""
    f = tmp_path / "gas_regole.md"
    assert cifrato._esiste_ancora(f) is False
    f.write_text("x")
    assert cifrato._esiste_ancora(f) is True
    (tmp_path / "rotto").symlink_to(tmp_path / "manca")
    assert cifrato._esiste_ancora(tmp_path / "rotto") is True
    vero = cifrato.os.lstat

    def lstat(p, *a, **kw):
        if Path(p).name == "gas_regole.md":
            raise PermissionError("negato")
        return vero(p, *a, **kw)
    monkeypatch.setattr(cifrato.os, "lstat", lstat)
    assert cifrato._esiste_ancora(f) is True


def test_facoltativi_mai_db():
    """R-962R4-2: i facoltativi si copiano con `copyfile`; un `.db` va copiato con l'API di
    backup di SQLite, quindi non può essere facoltativo."""
    assert cifrato.FILE_FACOLTATIVI <= set(cifrato.FILE_SALVATI)
    assert not any(n.endswith(".db") for n in cifrato.FILE_FACOLTATIVI)


def test_cartella_di_lavoro_troppo_aperta_riportata_a_0700(ambiente, caplog):
    """Secondo passaggio claude.ai su #462, BASSA 2: una gas-lavoro-<uid> dell'utente con
    permessi larghi bloccava il backup per sempre; ora si riporta a 0700 e si va avanti."""
    root, dest, temp = ambiente
    os.chmod(temp, 0o755)
    with caplog.at_level(logging.WARNING, logger=cifrato.log.name):
        finale, msg = cifrato.crea_backup_cifrato(root, esegui=_Mac())
    assert finale is not None, msg
    assert stat.S_IMODE(os.lstat(temp).st_mode) == 0o700
    assert "riportata a 0700" in caplog.text


def test_cartella_di_lavoro_del_backup_dentro_gas_lavoro(ambiente):
    """R-954R4-2: la cartella con le copie in chiaro nasce dentro gas-lavoro-<uid>, mai
    direttamente nella cartella temporanea di sistema (mutante «mkdtemp senza dir»)."""
    root, dest, temp = ambiente
    mac = _Mac()
    finale, _ = cifrato.crea_backup_cifrato(root, esegui=mac)
    assert finale is not None
    sorgente = next(Path(c[0][c[0].index("-srcfolder") + 1]) for c in mac.chiamate
                    if c[0][:2] == ["hdiutil", "create"])
    assert sorgente.parent.parent == temp and sorgente.parent.name.startswith("gas-backup-")


def test_avviso_se_la_cartella_di_lavoro_resta(ambiente, monkeypatch, caplog):
    """Secondo passaggio di M1 su #477, BASSA 1: se la cartella di lavoro non si toglie, il
    log lo dice."""
    root, dest, temp = ambiente
    monkeypatch.setattr(cifrato.shutil, "rmtree", lambda *a, **kw: None)
    with caplog.at_level(logging.WARNING, logger=cifrato.log.name):
        finale, _ = cifrato.crea_backup_cifrato(root, esegui=_Mac())
    assert finale is not None
    assert "non si è tolta del tutto" in caplog.text
    assert any(p.name.startswith("gas-backup-") for p in temp.iterdir())


def test_nessun_file_da_salvare_cita_le_regole_illeggibili(ambiente, monkeypatch):
    """Secondo passaggio di M1 su #477, BASSA 3: con le sole regole presenti ma illeggibili
    il messaggio «nessun file da salvare» le cita."""
    root, dest, _ = ambiente
    for nome in (".gas_memory.db", ".env", ".gas_history.json"):
        (root / nome).unlink()
    (root / "gas_regole.md").write_text("regole\n")
    vera = cifrato.shutil.copyfile

    def copia(src, dst, *a, **kw):
        if Path(src).name == "gas_regole.md":
            raise PermissionError("negato")
        return vera(src, dst, *a, **kw)
    monkeypatch.setattr(cifrato.shutil, "copyfile", copia)
    assert cifrato.crea_backup_cifrato(root, esegui=_Mac()) == (
        None, "nessun file da salvare (memoria, .env e cronologia assenti; "
              "non salvati perché non leggibili: gas_regole.md)")


class _MacGuardaSorgente(_Mac):
    """Al `hdiutil create` guarda com'è davvero `gas_regole.md` nella cartella sorgente."""
    modo = None

    def __call__(self, cmd, input=None, **kw):
        if list(cmd)[:2] == ["hdiutil", "create"]:
            src = Path(cmd[list(cmd).index("-srcfolder") + 1]) / "gas_regole.md"
            self.modo = os.lstat(src).st_mode
        return super().__call__(cmd, input=input, **kw)


def test_regole_tramite_collegamento_salvate_come_file(ambiente, tmp_path):
    """S470-1 e secondo passaggio di M1 su #477, BASSA 2: `is_file()` segue i collegamenti,
    ed è voluto (Gas legge le regole anche così): nell'immagine va il contenuto, come file
    vero 0600, il file dell'operatore resta com'era, e il ripristino dà un file 0600, mai
    un collegamento (R-985R4-3)."""
    root, dest, _ = ambiente
    fuori = tmp_path / "regole-altrove.md"
    fuori.write_text("## Chi non contattare\n- Rossi\n")
    os.chmod(fuori, 0o644)
    (root / "gas_regole.md").symlink_to(fuori)
    mac = _MacGuardaSorgente()
    finale, msg = cifrato.crea_backup_cifrato(root, esegui=mac)
    assert finale is not None and "gas_regole.md" in msg
    assert stat.S_ISREG(mac.modo) and stat.S_IMODE(mac.modo) == 0o600
    assert stat.S_IMODE(os.stat(fuori).st_mode) == 0o644
    nuova = tmp_path / "rip-link"
    out, _ = cifrato.ripristina_backup_cifrato(finale, nuova, esegui=mac)
    assert out == nuova
    assert not (nuova / "gas_regole.md").is_symlink()
    assert (nuova / "gas_regole.md").read_text() == "## Chi non contattare\n- Rossi\n"
    assert stat.S_IMODE(os.lstat(nuova / "gas_regole.md").st_mode) == 0o600


def test_ripristino_sole_regole_come_collegamento_rifiutato(ambiente, tmp_path):
    """Secondo passaggio di M1 su #477, BASSA 4: un'immagine con le sole regole, e per di più
    come collegamento, si ferma al controllo dei collegamenti, prima di copiare qualcosa."""
    root, dest, _ = ambiente
    (root / "gas_regole.md").write_text("regole\n")
    mac = _Mac()
    finale, _ = cifrato.crea_backup_cifrato(root, esegui=mac)
    contenuto = finale.read_bytes()
    mac.dischi[contenuto] = {"gas_regole.md": b"regole\n"}
    mac.collegamenti = {"gas_regole.md": str(tmp_path / "altro")}
    nuova = tmp_path / "rip-solo-link"
    out, msg = cifrato.ripristina_backup_cifrato(finale, nuova, esegui=mac)
    assert out is None and "collegamenti (gas_regole.md)" in msg
    assert not nuova.exists()


def test_provvisorio_orfano_col_mio_pid_tolto(ambiente):
    """Bot #462 su b3e8235d, V-2: un provvisorio vecchio col mio PID (processo morto, PID
    riusato) non blocca più il backup: si toglie. Uno recente resta (O_EXCL)."""
    root, dest, _ = ambiente
    dest.mkdir(parents=True, exist_ok=True)
    adesso = datetime(2026, 12, 15, 3)
    orfano = dest / f".gas-20261215-030000.dmg.tmp-{os.getpid()}"
    orfano.write_bytes(b"vecchio")
    t = time.time() - cifrato.PROVVISORIO_VECCHIO_S - 60
    os.utime(orfano, (t, t))
    finale, msg = cifrato.crea_backup_cifrato(root, esegui=_Mac(), adesso=adesso)
    assert finale is not None, msg
    assert not orfano.exists()


def test_segnale_durante_la_registrazione_ignora_gli_altri(monkeypatch):
    """Secondo passaggio claude.ai su #462, BASSA 1: se il primo segnale arriva mentre i
    gestori si stanno registrando (`prima` ancora vuoto), `_esci` mette comunque SIG_IGN."""
    vecchio = signal.signal(signal.SIGTERM, signal.SIG_DFL)
    vero = signal.signal

    def registra(sg, gestore):
        r = vero(sg, gestore)
        if sg == signal.SIGTERM and callable(gestore) and gestore not in (
                signal.SIG_IGN, signal.SIG_DFL):
            signal.raise_signal(signal.SIGTERM)  # arriva prima che `prima` sia scritto
        return r
    monkeypatch.setattr(cifrato.signal, "signal", registra)
    try:
        with pytest.raises(SystemExit):
            with cifrato._sigterm_come_eccezione():
                pass
        assert signal.getsignal(signal.SIGTERM) is signal.SIG_IGN
    finally:
        vero(signal.SIGTERM, vecchio)


def test_unlink_e_rmtree_che_falliscono_insieme(ambiente, monkeypatch, caplog):
    """R-985R4-2 (secondo passaggio di M1 su #477, BASSA 4): chmod e unlink delle regole
    falliscono e anche il rmtree non toglie niente: backup KO, nel log sia «il backup si
    ferma» sia «non si è tolta del tutto», e la copia in chiaro resta nella cartella di
    lavoro privata (residuo dichiarato, tolto al giro dopo)."""
    root, dest, temp = ambiente
    (root / "gas_regole.md").write_text("regole\n")
    vera_chmod, vero_unlink = cifrato.os.chmod, Path.unlink

    def chmod(p, *a, **kw):
        if Path(p).name == "gas_regole.md":
            raise PermissionError("chmod negata")
        return vera_chmod(p, *a, **kw)

    def unlink(self, *a, **kw):
        if self.name == "gas_regole.md":
            raise PermissionError("unlink negato")
        return vero_unlink(self, *a, **kw)
    monkeypatch.setattr(cifrato.os, "chmod", chmod)
    monkeypatch.setattr(Path, "unlink", unlink)
    monkeypatch.setattr(cifrato.shutil, "rmtree", lambda *a, **kw: None)
    with caplog.at_level(logging.WARNING, logger=cifrato.log.name):
        finale, msg = cifrato.crea_backup_cifrato(root, esegui=_Mac())
    assert finale is None and msg.startswith("backup cifrato non riuscito (PermissionError")
    assert "il backup si ferma" in caplog.text and "non si è tolta del tutto" in caplog.text
    assert list(temp.glob("gas-backup-*/dati/gas_regole.md"))


def test_avviso_anche_se_un_segnale_interrompe_il_rmtree(ambiente, monkeypatch, caplog):
    """R-985R4-1: un segnale (SystemExit) durante il rmtree non salta l'avviso."""
    root, dest, temp = ambiente

    def rmtree(*a, **kw):
        raise SystemExit(143)
    monkeypatch.setattr(cifrato.shutil, "rmtree", rmtree)
    with caplog.at_level(logging.WARNING, logger=cifrato.log.name):
        with pytest.raises(SystemExit):
            cifrato.crea_backup_cifrato(root, esegui=_Mac())
    assert "non si è tolta del tutto" in caplog.text


def test_segnale_non_tocca_il_gestore_di_chi_ci_chiama():
    """Cosmetica (a) della review #985-R4, e #953: se chi ci chiama gestisce SIGHUP con un
    suo gestore, al SIGTERM `_esci` mette SIG_IGN solo sui gestori suoi: quello di SIGHUP
    resta com'era."""
    if not hasattr(signal, "SIGHUP"):
        pytest.skip("niente SIGHUP")
    def suo(signum, frame):  # noqa: ARG001
        pass
    vecchio_term = signal.signal(signal.SIGTERM, signal.SIG_DFL)
    vecchio_hup = signal.signal(signal.SIGHUP, suo)
    try:
        with pytest.raises(SystemExit):
            with cifrato._sigterm_come_eccezione():
                signal.raise_signal(signal.SIGTERM)
        assert signal.getsignal(signal.SIGHUP) is suo
    finally:
        signal.signal(signal.SIGTERM, vecchio_term)
        signal.signal(signal.SIGHUP, vecchio_hup)


def test_riparazione_si_ferma_se_la_cartella_cambia(ambiente, monkeypatch):
    """Cosmetica (b) della review #985-R4: se tra lstat e apertura la cartella di lavoro
    cambia (fstat dice un'altra cartella), non si ripara: il backup si ferma."""
    root, dest, temp = ambiente
    os.chmod(temp, 0o755)
    vero = cifrato.os.fstat

    def fstat(fd):
        st = vero(fd)
        return os.stat_result((st.st_mode, st.st_ino + 1) + tuple(st)[2:])
    monkeypatch.setattr(cifrato.os, "fstat", fstat)
    finale, msg = cifrato.crea_backup_cifrato(root, esegui=_Mac())
    assert finale is None and "cartella di lavoro" in msg
    assert stat.S_IMODE(os.lstat(temp).st_mode) == 0o755
