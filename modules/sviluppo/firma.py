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
    esito=<id del commento ESITO a cui si risponde>
    quando=<AAAA-MM-GGTHH:MM:SSZ>
    nonce=<32 cifre esadecimali casuali>

L'esecutore accetta il COMANDO solo se la firma è valida con la chiave pubblica del repo, il repo e
la issue sono quelli dove l'ha letto, lo SHA è quello dell'ultimo ESITO (e quindi, con i controlli
§10, la testa viva della PR), l'id dell'ESITO è quello dell'ULTIMO ESITO (revisione di sicurezza
#435 V-5: niente copie fra un ciclo e l'altro, anche con commenti cancellati), `quando` non è
nel futuro e sta dentro FIRMA_GIORNI, e il nonce non è già stato usato in un altro COMANDO della
stessa issue. Tutto il resto: ignorato e scritto nel motivo. Il formato v2 non è mai andato in uso
(la chiave pubblica del repo è vuota), quindi il campo `esito` entra senza cambiare versione.

Revisione di sicurezza #435 V-2: anche la RICHIESTA è firmata. Subito dopo aver creato la issue,
Gas scrive un commento RICHIESTA con la firma su

    gas-richiesta v1
    repo=<owner/nome, minuscolo>
    issue=<numero>
    titolo=<sha256 esadecimale del titolo della issue>
    corpo=<sha256 esadecimale del corpo della issue>

e l'esecutore prende solo issue con una RICHIESTA firmata valida per il titolo e il corpo di ADESSO
(una issue modificata dopo la firma non vale più).

LIMITE (revisione di sicurezza #435 V-1): la firma ferma gli errori di un esecutore che segue il
prompt; un esecutore ingannato può mergiare da solo qualunque PR con i check verdi chiamando l'API
di GitHub. La barriera vera è il ruleset di main (vedi reports/mani_voce_piano.md §7).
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

# revisione di sicurezza #435 F5: cryptography si carica QUI, all'import del modulo, così la
# guardia sui moduli caricati dalla macchina dei merge (test #909-MB) vede da dove viene; un
# pacchetto «cryptography» nella radice del repo verrebbe preso per primo e la guardia lo
# segnala. Se manca, il modulo si carica lo stesso e ogni operazione con le chiavi è negata.
try:
    from cryptography.hazmat.primitives import serialization
    from cryptography.hazmat.primitives.asymmetric.ed25519 import (Ed25519PrivateKey,
                                                                   Ed25519PublicKey)
    _CRYPTO_ERRORE: Optional[BaseException] = None
except ImportError as _e:  # pragma: no cover - dipende dall'ambiente
    serialization = Ed25519PrivateKey = Ed25519PublicKey = None  # type: ignore[assignment]
    _CRYPTO_ERRORE = _e


def _crypto() -> None:
    """Solleva ImportError se cryptography non c'è (chi chiama lo trasforma in un diniego)."""
    if _CRYPTO_ERRORE is not None:
        raise ImportError("cryptography non disponibile") from _CRYPTO_ERRORE

FIRMA_GIORNI = 7  # come la scadenza delle domande (cassetta.DOMANDA_GIORNI)
ANTICIPO_MAX = timedelta(minutes=5)  # orologi diversi: un «quando» poco nel futuro si accetta
ESITO_ID_MAX = 10 ** 15  # gli id dei commenti di GitHub sono interi positivi
CHIAVE_PRIVATA_DEFAULT = "~/.config/gas/comandi_ed25519"
CHIAVE_PUBBLICA = Path(__file__).resolve().parent / "chiave_comandi.pub"
_SHA = re.compile(r"[0-9a-f]{40}")
_NONCE = re.compile(r"[0-9a-f]{32}")
_ISO = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}Z")
_REPO = re.compile(r"[a-z0-9_.-]{1,100}/[a-z0-9_.-]{1,100}")
_B64_FIRMA = re.compile(r"[A-Za-z0-9+/]{86}==")  # 64 byte in base64
_HASH = re.compile(r"[0-9a-f]{64}")


def _numero(n: Any, massimo: int = 9_999_999) -> bool:
    return not isinstance(n, bool) and isinstance(n, int) and 0 < n <= massimo


def messaggio(repo: str, issue: int, comando: str, pr: int, sha: str, esito: int,
              quando: str, nonce: str) -> bytes:
    """Il messaggio canonico. ValueError se un campo non è nel formato fisso."""
    repo = (repo or "").lower()
    if not _REPO.fullmatch(repo):
        raise ValueError("repo non valido")
    for n in (issue, pr):
        if not _numero(n):
            raise ValueError("numero non valido")
    if not _numero(esito, ESITO_ID_MAX):
        raise ValueError("id dell'ESITO non valido")
    if comando not in ("MERGIA", "NO"):
        raise ValueError("comando non valido")
    if not (isinstance(sha, str) and _SHA.fullmatch(sha)):
        raise ValueError("sha non valido")
    if not (isinstance(quando, str) and _ISO.fullmatch(quando)):
        raise ValueError("quando non valido")
    if not (isinstance(nonce, str) and _NONCE.fullmatch(nonce)):
        raise ValueError("nonce non valido")
    return (f"gas-comando v2\nrepo={repo}\nissue={issue}\ncomando={comando}\npr={pr}\n"
            f"sha={sha}\nesito={esito}\nquando={quando}\nnonce={nonce}").encode("ascii")


def impronta(testo: Any) -> str:
    """sha256 esadecimale del testo (UTF-8); ValueError se non è una stringa."""
    if not isinstance(testo, str):
        raise ValueError("testo non valido")
    import hashlib
    return hashlib.sha256(testo.encode("utf-8")).hexdigest()


def messaggio_richiesta(repo: str, issue: int, titolo: str, corpo: str) -> bytes:
    """Il messaggio canonico della RICHIESTA (V-2): `titolo` e `corpo` sono le impronte sha256."""
    repo = (repo or "").lower()
    if not _REPO.fullmatch(repo):
        raise ValueError("repo non valido")
    if not _numero(issue):
        raise ValueError("numero non valido")
    for h in (titolo, corpo):
        if not (isinstance(h, str) and _HASH.fullmatch(h)):
            raise ValueError("impronta non valida")
    return (f"gas-richiesta v1\nrepo={repo}\nissue={issue}\ntitolo={titolo}\n"
            f"corpo={corpo}").encode("ascii")


# ---------------------------------------------------------------- chiavi

def _percorso_privata() -> Path:
    return Path(os.environ.get("GAS_FIRMA_CHIAVE") or CHIAVE_PRIVATA_DEFAULT).expanduser()


def genera_chiavi(percorso: Optional[Path] = None) -> Tuple[bool, str]:
    """Crea la coppia di chiavi (una volta sola: non sovrascrive). (ok, testo per l'operatore)."""
    _crypto()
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
    _crypto()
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
        _crypto()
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
    if _CRYPTO_ERRORE is not None:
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

def firma(repo: str, issue: int, comando: str, pr: int, sha: str, esito: int,
          adesso: Optional[datetime] = None, percorso: Optional[Path] = None) -> Dict[str, str]:
    """I campi firmati da scrivere nel COMANDO. Solleva se la chiave manca o un campo non va:
    chi chiama (rispondi_merge) lo trasforma in un «Operazione negata»."""
    quando = (adesso or datetime.now(timezone.utc)).astimezone(timezone.utc).strftime(
        "%Y-%m-%dT%H:%M:%SZ")
    nonce = secrets.token_hex(16)
    msg = messaggio(repo, issue, comando, pr, sha, esito, quando, nonce)
    f = base64.b64encode(_privata(percorso).sign(msg)).decode("ascii")
    return {"sha": sha, "esito": str(esito), "quando": quando, "nonce": nonce, "firma": f}


def firma_richiesta(repo: str, issue: int, titolo: str, corpo: str,
                    percorso: Optional[Path] = None) -> Dict[str, str]:
    """I campi firmati del commento RICHIESTA (V-2) per il titolo e il corpo della issue COSÌ
    come GitHub li ha salvati. Solleva se la chiave manca o un campo non va."""
    ht, hc = impronta(titolo), impronta(corpo)
    msg = messaggio_richiesta(repo, issue, ht, hc)
    f = base64.b64encode(_privata(percorso).sign(msg)).decode("ascii")
    return {"titolo": ht, "corpo": hc, "firma": f}


def verifica_richiesta(campi: Dict[str, Any], repo: str, issue: int, titolo: Any, corpo: Any,
                       chiave: Any) -> Tuple[bool, str]:
    """(True, "") solo se la firma della RICHIESTA è valida per QUESTO repo e issue e per il
    titolo e il corpo ATTUALI della issue. Mai eccezioni."""
    try:
        if chiave is None:
            return False, "chiave pubblica dei comandi assente o rotta"
        f = campi.get("firma")
        if not (isinstance(f, str) and _B64_FIRMA.fullmatch(f)):
            return False, "firma della richiesta assente o fuori formato"
        if campi.get("titolo") != impronta(titolo) or campi.get("corpo") != impronta(corpo):
            return False, "titolo o corpo della richiesta cambiati dopo la firma"
        msg = messaggio_richiesta(repo, issue, campi["titolo"], campi["corpo"])
        chiave.verify(base64.b64decode(f, validate=True), msg)
        return True, ""
    except Exception as e:  # firma non valida (InvalidSignature) o dati strani
        return False, f"firma della richiesta non valida ({type(e).__name__})"


def verifica(campi: Dict[str, Any], repo: str, issue: int, comando: str, pr: int,
             sha_atteso: str, esito_atteso: int, adesso: datetime, chiave: Any,
             nonce_visti: set) -> Tuple[bool, str]:
    """(True, "") solo se la firma è valida per QUESTO repo, issue, comando, PR, SHA e id
    dell'ULTIMO ESITO, `quando` non è oltre adesso (+ANTICIPO_MAX) ed è dentro FIRMA_GIORNI, e il
    nonce è nuovo. Revisione di sicurezza #435 V-5: niente limite all'indietro sull'ora: l'id
    dell'ESITO si conosce solo dopo l'ESITO, quindi un comando che lo porta è per forza nato
    dopo, e un orologio del Mac indietro non fa più ignorare comandi buoni.
    Aggiunge il nonce a `nonce_visti` anche quando la firma non va (un riuso conta comunque)."""
    try:
        if chiave is None:
            return False, "chiave pubblica dei comandi assente o rotta"
        sha, esito, quando, nonce, f = (campi.get(k) for k in
                                        ("sha", "esito", "quando", "nonce", "firma"))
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
        if not _numero(esito_atteso, ESITO_ID_MAX) or esito != str(esito_atteso):
            return False, "il comando non risponde all'ultimo ESITO"
        msg = messaggio(repo, issue, comando, pr, sha, esito_atteso, quando, nonce)
        t = datetime.strptime(quando, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)
        if t > adesso + ANTICIPO_MAX or adesso - t > timedelta(days=FIRMA_GIORNI):
            return False, "firma fuori tempo (nel futuro o scaduta)"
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
