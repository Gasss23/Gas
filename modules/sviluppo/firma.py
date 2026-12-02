"""Firma digitale dei COMANDO dell'operatore (decisione dell'operatore del 2/12, sostituisce il
requisito dei «due login GitHub diversi», R-896MV-2).

Sul Mac Gas tiene una chiave privata Ed25519 (`~/.config/gas/comandi_ed25519`, permessi 600, MAI
fuori dal Mac); nel repo c'è solo la chiave pubblica (`modules/sviluppo/chiave_comandi.pub`, dentro
il perimetro di review e dentro MACCHINA_BOT con il prefisso `modules/sviluppo/`). Ogni COMANDO che
Gas scrive sulla issue porta una firma sul MESSAGGIO CANONICO:

    gas-comando v2
    repo=<owner/nome del repo delle richieste, minuscolo>
    issue=<numero della issue>
    comando=MERGIA|NO
    pr=<numero della PR>
    sha=<40 cifre esadecimali: la testa della PR scritta nell'ESITO della domanda>
    quando=<AAAA-MM-GGTHH:MM:SSZ>
    nonce=<32 cifre esadecimali casuali>

L'esecutore accetta il COMANDO solo se la firma è valida con la chiave pubblica del repo, il repo e
la issue sono quelli dove l'ha letto, lo SHA è quello dell'ultimo ESITO (e quindi, con i controlli
§10, la testa viva della PR), `quando` sta dopo l'ESITO e dentro FIRMA_GIORNI, e il nonce non è già
stato usato in un altro COMANDO della stessa issue. Tutto il resto: ignorato e scritto nel motivo.
Fail-closed e fail-safe §9: nessuna eccezione esce dalle funzioni di verifica.
"""
from __future__ import annotations

import base64
import os
import re
import secrets
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any, Dict, Optional, Tuple

FIRMA_GIORNI = 7  # come la scadenza delle domande (cassetta.DOMANDA_GIORNI)
ANTICIPO_MAX = timedelta(minutes=5)  # orologi diversi: un «quando» poco nel futuro si accetta
CHIAVE_PRIVATA_DEFAULT = "~/.config/gas/comandi_ed25519"
CHIAVE_PUBBLICA = Path(__file__).resolve().parent / "chiave_comandi.pub"
_SHA = re.compile(r"[0-9a-f]{40}")
_NONCE = re.compile(r"[0-9a-f]{32}")
_ISO = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}Z")
_REPO = re.compile(r"[a-z0-9_.-]{1,100}/[a-z0-9_.-]{1,100}")
_B64_FIRMA = re.compile(r"[A-Za-z0-9+/]{86}==")  # 64 byte in base64


def messaggio(repo: str, issue: int, comando: str, pr: int, sha: str, quando: str,
              nonce: str) -> bytes:
    """Il messaggio canonico. ValueError se un campo non è nel formato fisso."""
    repo = (repo or "").lower()
    if not _REPO.fullmatch(repo):
        raise ValueError("repo non valido")
    for n in (issue, pr):
        if isinstance(n, bool) or not isinstance(n, int) or not 0 < n <= 9_999_999:
            raise ValueError("numero non valido")
    if comando not in ("MERGIA", "NO"):
        raise ValueError("comando non valido")
    if not (isinstance(sha, str) and _SHA.fullmatch(sha)):
        raise ValueError("sha non valido")
    if not (isinstance(quando, str) and _ISO.fullmatch(quando)):
        raise ValueError("quando non valido")
    if not (isinstance(nonce, str) and _NONCE.fullmatch(nonce)):
        raise ValueError("nonce non valido")
    return (f"gas-comando v2\nrepo={repo}\nissue={issue}\ncomando={comando}\npr={pr}\n"
            f"sha={sha}\nquando={quando}\nnonce={nonce}").encode("ascii")


# ---------------------------------------------------------------- chiavi

def _percorso_privata() -> Path:
    return Path(os.environ.get("GAS_FIRMA_CHIAVE") or CHIAVE_PRIVATA_DEFAULT).expanduser()


def genera_chiavi(percorso: Optional[Path] = None) -> Tuple[bool, str]:
    """Crea la coppia di chiavi (una volta sola: non sovrascrive). (ok, testo per l'operatore)."""
    from cryptography.hazmat.primitives import serialization
    from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
    p = (Path(percorso) if percorso else _percorso_privata()).resolve()
    if _dentro_il_repo(p):
        # R-911MV-2: la chiave privata non deve mai poter finire nel repo
        return False, f"Percorso {p} dentro il repo di Gas: la chiave privata va fuori (~/.config/gas)."
    if p.exists():
        return False, (f"La chiave privata esiste già in {p}: non la sovrascrivo. Per rifarla, "
                       "spostala a mano e rilancia (poi aggiorna la chiave pubblica nel repo).")
    if not p.parent.exists():
        # R-911MV-2: 700 solo sulla cartella creata qui, mai su una che c'era già (es. /tmp)
        p.parent.mkdir(parents=True)
        os.chmod(p.parent, 0o700)
    chiave = Ed25519PrivateKey.generate()
    grezza = chiave.private_bytes(serialization.Encoding.Raw, serialization.PrivateFormat.Raw,
                                  serialization.NoEncryption())
    fd = os.open(p, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
    with os.fdopen(fd, "w", encoding="ascii") as f:
        f.write(base64.b64encode(grezza).decode("ascii") + "\n")
    pub = base64.b64encode(chiave.public_key().public_bytes(
        serialization.Encoding.Raw, serialization.PublicFormat.Raw)).decode("ascii")
    return True, (f"Chiave privata scritta in {p} (permessi 600: non esce mai da questo Mac).\n"
                  f"Chiave pubblica da mettere nel repo, in modules/sviluppo/chiave_comandi.pub "
                  f"(una riga sola, con una PR e il revisore):\n{pub}")


def _dentro_il_repo(p: Path) -> bool:
    repo = Path(__file__).resolve().parents[2]
    return p == repo or repo in p.parents


def _privata(percorso: Optional[Path] = None):
    from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
    p = (Path(percorso) if percorso else _percorso_privata()).resolve()
    if _dentro_il_repo(p):
        # bot #435 V-2: anche in lettura, una chiave privata dentro il repo non si usa
        raise PermissionError("chiave privata dentro il repo di Gas: va fuori (~/.config/gas)")
    if (p.stat().st_mode & 0o077) != 0:
        raise PermissionError("chiave privata leggibile da altri: permessi da rimettere a 600")
    grezza = base64.b64decode(p.read_text(encoding="ascii").strip(), validate=True)
    return Ed25519PrivateKey.from_private_bytes(grezza)


def chiave_pubblica(percorso: Optional[Path] = None):
    """La chiave pubblica del repo, oppure None (file mancante, vuoto o rotto)."""
    try:
        from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PublicKey
        testo = Path(percorso or CHIAVE_PUBBLICA).read_text(encoding="ascii")
        righe = [r.strip() for r in testo.splitlines() if r.strip() and not r.startswith("#")]
        if len(righe) != 1:
            return None
        grezza = base64.b64decode(righe[0], validate=True)
        return Ed25519PublicKey.from_public_bytes(grezza) if len(grezza) == 32 else None
    except Exception:
        return None


def problema_chiavi(percorso: Optional[Path] = None) -> Optional[str]:
    """None se il Mac può firmare comandi che l'esecutore accetterà: la chiave privata si legge e
    la sua pubblica è quella del repo. Altrimenti il motivo, in parole per l'operatore (bot #435
    V-1: senza questo controllo la cassetta direbbe «Fatto» e l'esecutore ignorerebbe il comando).
    Distingue la libreria mancante (verifica esterna #435 V-2). Mai eccezioni."""
    try:
        from cryptography.hazmat.primitives import serialization
    except ImportError:
        return ("manca la libreria cryptography sul Mac: installala con "
                "«pip install -r requirements.txt»")
    try:
        privata = _privata(percorso)
    except Exception as e:
        return (f"chiave privata mancante o illeggibile sul Mac ({type(e).__name__}): si crea "
                "con «python gas.py firma-chiavi»")
    try:
        pubblica = chiave_pubblica()
        if pubblica is None:
            return ("la chiave pubblica non è ancora nel repo (modules/sviluppo/chiave_comandi.pub): "
                    "l'esecutore ignorerebbe il comando")
        raw = (serialization.Encoding.Raw, serialization.PublicFormat.Raw)
        if privata.public_key().public_bytes(*raw) != pubblica.public_bytes(*raw):
            return ("la chiave privata del Mac non corrisponde alla chiave pubblica del repo: "
                    "l'esecutore ignorerebbe il comando")
        return None
    except Exception as e:
        return f"chiavi non controllabili ({type(e).__name__})"


# ---------------------------------------------------------------- firma e verifica

def firma(repo: str, issue: int, comando: str, pr: int, sha: str,
          adesso: Optional[datetime] = None, percorso: Optional[Path] = None) -> Dict[str, str]:
    """I campi firmati da scrivere nel COMANDO. Solleva se la chiave manca o un campo non va:
    chi chiama (rispondi_merge) lo trasforma in un «Operazione negata»."""
    quando = (adesso or datetime.now(timezone.utc)).astimezone(timezone.utc).strftime(
        "%Y-%m-%dT%H:%M:%SZ")
    nonce = secrets.token_hex(16)
    msg = messaggio(repo, issue, comando, pr, sha, quando, nonce)
    f = base64.b64encode(_privata(percorso).sign(msg)).decode("ascii")
    return {"sha": sha, "quando": quando, "nonce": nonce, "firma": f}


def verifica(campi: Dict[str, Any], repo: str, issue: int, comando: str, pr: int,
             sha_atteso: str, dopo: datetime, adesso: datetime, chiave: Any,
             nonce_visti: set) -> Tuple[bool, str]:
    """(True, "") solo se la firma è valida per QUESTO repo, issue, comando, PR e SHA, `quando`
    sta fra `dopo` (l'ESITO, -ANTICIPO_MAX) e adesso (+ANTICIPO_MAX) e dentro FIRMA_GIORNI, e il nonce è nuovo.
    Aggiunge il nonce a `nonce_visti` anche quando la firma non va (un riuso conta comunque)."""
    try:
        if chiave is None:
            return False, "chiave pubblica dei comandi assente o rotta"
        sha, quando, nonce, f = (campi.get(k) for k in ("sha", "quando", "nonce", "firma"))
        if not (isinstance(f, str) and _B64_FIRMA.fullmatch(f)):
            return False, "firma assente o fuori formato"
        if sha != sha_atteso:
            return False, "SHA diverso da quello dell'ultimo ESITO"
        if not (isinstance(nonce, str) and _NONCE.fullmatch(nonce)):
            return False, "nonce fuori formato"
        riuso = nonce in nonce_visti
        nonce_visti.add(nonce)
        if riuso:
            return False, "nonce già usato"
        msg = messaggio(repo, issue, comando, pr, sha, quando, nonce)
        t = datetime.strptime(quando, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)
        # bot #435 V-1: la stessa tolleranza fra orologi anche verso il passato (Mac indietro);
        # una copia di un comando vecchio la ferma comunque il nonce (R-911MV-1)
        if t < dopo - ANTICIPO_MAX or t > adesso + ANTICIPO_MAX or adesso - t > timedelta(days=FIRMA_GIORNI):
            return False, "firma fuori tempo (prima dell'ESITO, nel futuro o scaduta)"
        chiave.verify(base64.b64decode(f, validate=True), msg)
        return True, ""
    except Exception as e:  # firma non valida (InvalidSignature) o dati strani
        return False, f"firma non valida ({type(e).__name__})"


def main(argv: list) -> int:
    """`python gas.py firma-chiavi`: SOLO sul Mac, una volta. Nessun argomento ammesso."""
    if argv:
        print("Uso: python gas.py firma-chiavi   (crea la coppia di chiavi dei COMANDO, una volta)")
        return 2
    try:
        ok, testo = genera_chiavi()
    except ImportError:  # verifica esterna #435 V-2: la causa vera, non un errore generico
        ok, testo = False, ("Chiavi non create: manca la libreria cryptography "
                            "(«pip install -r requirements.txt»).")
    except Exception as e:  # R-911MV-2: un messaggio, mai un traceback
        ok, testo = False, f"Chiavi non create ({type(e).__name__}: {e})."
    print(testo)
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
