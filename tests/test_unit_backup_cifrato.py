"""R4: backup cifrato su iCloud Drive (modules/backup/cifrato.py). Offline: `security` e
`hdiutil` sono finti e registrano argomenti e stdin, così si prova che la password non
compare mai negli argomenti né nei messaggi."""
import json
import os
import shutil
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
    temp = tmp_path / "tmp"
    temp.mkdir()
    monkeypatch.setattr(cifrato.tempfile, "tempdir", str(temp))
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
