"""Buongiorno a voce (sotto-chat di M1, 18-12, richiesta di M1: «un passo che dia
all'operatore un vantaggio visibile»).

Alla prima attivazione vocale della giornata (ora locale), prima della risposta, Gas dice da
solo cosa è successo mentre l'operatore era via: firme in attesa su Telegram e compiti in
sottofondo delle ultime 24 ore (riusciti, non riusciti, in corso, in coda). Solo numeri e
frasi fisse, come il messaggio del mattino della notte (lista bianca, decisione
dell'operatore del 2026-12-10): mai titoli, risposte o testo di terzi. Niente da dire →
nessuna frase. Detto una volta al giorno: il segno si scrive solo dopo la consegna riuscita
(come i compiti finiti letti a voce). Interruttore: GAS_VOCE_BUONGIORNO=0 lo spegne.

Limiti dichiarati (review #1046): il «giorno» è la data locale, quindi la prima attivazione
dopo mezzanotte (anche falsa, con la stanza vuota) consuma il saluto, come per i compiti finiti
«consegnato» non vuol dire «ascoltato»; se il segno non si scrive il saluto si ripete a ogni
attivazione. Il server lo calcola una volta per richiesta: dove la prima chiamata arriva dopo il
turno (formati senza voce rapida), i conti comprendono anche quello che il turno ha appena
creato (una firma, un compito).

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


def _ore() -> int:
    try:
        from modules import sottofondo
        return int(sottofondo.RESOCONTO_ORE)
    except Exception:
        return 24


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


def frase(root: Any, memoria: Any = None, annunciati: Any = None) -> str:
    """La frase del buongiorno da dire prima della risposta, oppure "" (spento, già detto
    oggi, niente da dire, errore). Solo frasi fisse e numeri. `annunciati` = i compiti finiti
    che la stessa risposta dice uno per uno subito dopo (bot #520 V-3): non si contano due
    volte. Un compito già letto a voce prima (per esempio la sera) resta nel conto delle 24
    ore (limite dichiarato). Mai eccezioni."""
    try:
        if root is None or not acceso() or gia_detto(root):
            return ""
        parti: List[str] = []
        firme = _firme_in_attesa(memoria)
        if firme:
            parti.append(f"Hai {_plurale(firme, 'firma', 'firme')} in attesa su Telegram.")
        dati = _compiti(root) or {}
        ok, ko = _intero(dati.get("ok")), _intero(dati.get("ko"))
        adesso, ore = time.time(), _ore()
        for job in annunciati if isinstance(annunciati, list) else []:
            esito = job.get("stato") if isinstance(job, dict) else None
            # R-1048-1: si toglie solo un compito che il conto comprende (stessa finestra di
            # `resoconto`: fine nelle ultime ore e non oltre 120 s nel futuro)
            try:
                fine = float(job.get("fine"))
            except (TypeError, ValueError, OverflowError, AttributeError):
                continue
            if not (adesso - ore * 3600 <= fine <= adesso + 120):
                continue
            if esito == "ok":
                ok = max(0, ok - 1)
            elif esito == "ko":
                ko = max(0, ko - 1)
        fila, a_orario = _intero(dati.get("in_fila")), _intero(dati.get("a_orario"))
        if ok or ko:
            parti.append(f"Compiti in sottofondo nelle ultime {_ore()} ore: "
                         f"{_plurale(ok, 'riuscito', 'riusciti')}, "
                         f"{_plurale(ko, 'non riuscito', 'non riusciti')}.")
        if dati.get("in_corso") is True:
            parti.append("Uno è in corso.")
        if fila:
            parti.append(f"In coda: {fila}.")
        if a_orario:  # compiti a orario (dopo la #518): a parte, come nel messaggio del mattino
            parti.append(f"A orario: {a_orario}.")
        if (fila or a_orario) and dati.get("in_pausa") is True:  # R-1046-3
            parti.append("La coda è ferma: con /coda vedi perché.")
        return ("Buongiorno. " + " ".join(parti)) if parti else ""
    except Exception as e:  # §9
        log.warning("buongiorno: frase non composta: %s", type(e).__name__)
        return ""


def segna_detto(root: Any) -> None:
    """Il buongiorno di oggi è stato consegnato: non si ripete fino a domani. Scrittura
    atomica; mai eccezioni."""
    tmp = None
    try:
        percorso = Path(root) / STATO
        tmp = percorso.with_name(f"{STATO}.tmp.{os.getpid()}")  # R-1046-4: un solo punto
        tmp.write_text(_oggi() + "\n", encoding="utf-8")
        os.replace(tmp, percorso)
    except Exception as e:
        log.warning("buongiorno: segno di oggi non scritto: %s", type(e).__name__)
        try:
            if tmp is not None:
                tmp.unlink()
        except Exception:
            pass
