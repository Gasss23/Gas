"""Buongiorno a voce (sotto-chat di M1, 18-12, richiesta di M1: «un passo che dia
all'operatore un vantaggio visibile»).

Alla prima attivazione vocale della giornata (ora locale), prima della risposta, Gas dice da
solo cosa è successo mentre l'operatore era via: firme in attesa su Telegram e compiti in
sottofondo delle ultime 24 ore (riusciti, non riusciti, in corso, in coda). Solo numeri e
frasi fisse, come il messaggio del mattino della notte (lista bianca, decisione
dell'operatore del 2026-12-10): mai titoli, risposte o testo di terzi. Niente da dire →
nessuna frase. Detto una volta al giorno: il segno si scrive solo dopo la consegna riuscita
(come i compiti finiti letti a voce). Interruttore: GAS_VOCE_BUONGIORNO=0 lo spegne.

Fail-safe §9: ogni errore dà "" e la risposta parte com'è.
"""

from __future__ import annotations

import logging
import os
import time
from pathlib import Path
from typing import Any, List, Optional

log = logging.getLogger(__name__)

STATO = ".gas_voce_buongiorno"  # data (AAAA-MM-GG) dell'ultimo buongiorno detto


def acceso() -> bool:
    """Acceso di default; GAS_VOCE_BUONGIORNO=0 lo spegne."""
    return os.environ.get("GAS_VOCE_BUONGIORNO", "1").strip() != "0"


def _oggi() -> str:
    return time.strftime("%Y-%m-%d")


def gia_detto(root: Any) -> bool:
    """True se oggi il buongiorno è già stato detto (nel dubbio, file illeggibile: no)."""
    try:
        return (Path(root) / STATO).read_text(encoding="utf-8").strip() == _oggi()
    except Exception:
        return False


def _intero(v: Any) -> int:
    """Un conteggio del kernel come intero non negativo (bool e altro → 0)."""
    return max(0, v) if isinstance(v, int) and not isinstance(v, bool) else 0


def _firme_in_attesa(memoria: Any) -> Optional[int]:
    """Firme in attesa dalla memoria; None se non si leggono."""
    try:
        if memoria is None or not getattr(memoria, "available", True):
            return None
        conta = memoria.conta_approvazioni()
        return _intero(conta.get("in_attesa")) if isinstance(conta, dict) else None
    except Exception as e:
        log.warning("buongiorno: firme non contate: %s", type(e).__name__)
        return None


def _compiti(root: Any) -> Optional[dict]:
    """Conteggi dei compiti in sottofondo (modules.sottofondo.resoconto); None se niente."""
    try:
        from modules import sottofondo
        dati = sottofondo.resoconto(Path(root))
        return dati if isinstance(dati, dict) and not dati.get("non_letto") else None
    except Exception as e:
        log.warning("buongiorno: compiti in sottofondo non letti: %s", type(e).__name__)
        return None


def _plurale(n: int, uno: str, tanti: str) -> str:
    return f"{n} {uno if n == 1 else tanti}"


def frase(root: Any, memoria: Any = None) -> str:
    """La frase del buongiorno da dire prima della risposta, oppure "" (spento, già detto
    oggi, niente da dire, errore). Solo frasi fisse e numeri. Mai eccezioni."""
    try:
        if root is None or not acceso() or gia_detto(root):
            return ""
        parti: List[str] = []
        firme = _firme_in_attesa(memoria)
        if firme:
            parti.append(f"Hai {_plurale(firme, 'firma', 'firme')} in attesa su Telegram.")
        dati = _compiti(root) or {}
        ok, ko = _intero(dati.get("ok")), _intero(dati.get("ko"))
        fila = _intero(dati.get("in_fila")) + _intero(dati.get("a_orario"))
        if ok or ko:
            parti.append("Compiti in sottofondo nelle ultime 24 ore: "
                         f"{_plurale(ok, 'riuscito', 'riusciti')}, "
                         f"{_plurale(ko, 'non riuscito', 'non riusciti')}.")
        if dati.get("in_corso") is True:
            parti.append("Uno è in corso.")
        if fila:
            parti.append(f"In coda: {fila}.")
        return ("Buongiorno. " + " ".join(parti)) if parti else ""
    except Exception as e:  # §9
        log.warning("buongiorno: frase non composta: %s", type(e).__name__)
        return ""


def segna_detto(root: Any) -> None:
    """Il buongiorno di oggi è stato consegnato: non si ripete fino a domani. Scrittura
    atomica; mai eccezioni."""
    try:
        percorso = Path(root) / STATO
        tmp = percorso.with_name(f".{STATO}.tmp.{os.getpid()}")
        tmp.write_text(_oggi() + "\n", encoding="utf-8")
        os.replace(tmp, percorso)
    except Exception as e:
        log.warning("buongiorno: segno di oggi non scritto: %s", type(e).__name__)
