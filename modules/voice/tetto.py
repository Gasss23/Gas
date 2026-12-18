"""
Tetto giornaliero di consumo della voce (R8, «tetto di consumo per trascrizione e voce,
con risposta in solo testo se la quota finisce»).

Due conti al giorno (data locale), in `.gas_voce_uso.json` nella radice del repo:
  - `tts_caratteri`: caratteri mandati a ElevenLabs (a pagamento), tetto
    `GAS_VOCE_TTS_CARATTERI_GIORNO`;
  - `stt_richieste`: trascrizioni chieste a Groq, tetto `GAS_VOCE_STT_GIORNO`.

Spento di default: variabile assente, vuota o 0 = nessun tetto, e il file non si tocca
nemmeno. I numeri li sceglie l'operatore (decisione di M1, 18-12). Il consumo si segna
PRIMA della chiamata (conta anche se poi la chiamata fallisce), sotto un lock di file,
perché scrivono due processi (server voce e bot Telegram).

Quando un controllo fallisce si chiude: con un tetto acceso, un valore della variabile che
non è un intero non negativo o un file del conto illeggibile fermano la voce finché
l'operatore non li sistema (avviso nel log, anche nei giorni dopo); chi chiama ripiega sul
solo testo come per ogni errore di sintesi o di trascrizione. Mai eccezioni verso chi
chiama (§9). Il tetto raggiunto lascia un avviso nel log (gas_debug.log è a WARNING).
Il giorno si legge dentro il lucchetto e i conti si azzerano solo se il giorno salvato è
più vecchio (le date ISO si confrontano come stringhe): una chiamata in ritardo a cavallo
della mezzanotte non azzera i conti del giorno nuovo (R-1057-4).

Il file del conto è protetto dal cancello (livello 3): Gas non lo scrive.
"""
from __future__ import annotations

import fcntl
import json
import logging
import os
import tempfile
from datetime import date
from pathlib import Path
from typing import Optional

log = logging.getLogger(__name__)

ROOT = Path(__file__).resolve().parents[2]
FILE_USO = ".gas_voce_uso.json"
TTS = "tts_caratteri"
STT = "stt_richieste"
VARIABILI = {TTS: "GAS_VOCE_TTS_CARATTERI_GIORNO", STT: "GAS_VOCE_STT_GIORNO"}

MOTIVO_TTS = ("tetto giornaliero della voce raggiunto (GAS_VOCE_TTS_CARATTERI_GIORNO): "
              "per oggi rispondo solo in testo")
MOTIVO_STT = ("tetto giornaliero delle trascrizioni raggiunto (GAS_VOCE_STT_GIORNO): "
              "per oggi scrivimi")


def percorso() -> Path:
    """Il file del conto: `GAS_VOCE_USO_FILE` se impostata (test), se no nella radice."""
    v = os.environ.get("GAS_VOCE_USO_FILE", "").strip()
    return Path(v) if v else ROOT / FILE_USO


def tetto(voce: str) -> Optional[int]:
    """Il tetto di `voce`: 0 = nessun tetto; None = valore illeggibile (si chiude)."""
    nome = VARIABILI[voce]
    grezzo = os.environ.get(nome, "").strip()
    if not grezzo:
        return 0
    try:
        n = int(grezzo)
    except ValueError:
        n = -1
    if n < 0:
        log.warning("voce: %s=%r non è un intero non negativo: voce ferma finché non la "
                    "sistemi", nome, grezzo[:20])
        return None
    return n


def consuma(voce: str, quanto: int, oggi: Optional[str] = None) -> bool:
    """True se `quanto` sta nel tetto di oggi (e allora è già segnato); False a tetto
    raggiunto o col conto illeggibile. Senza tetto True e nessun file. Mai eccezioni."""
    limite = tetto(voce)
    if limite == 0:
        return True
    if limite is None:
        return False
    p = percorso()
    try:
        with open(f"{p}.lock", "a", encoding="utf-8") as lucchetto:
            fcntl.flock(lucchetto, fcntl.LOCK_EX)
            giorno = oggi or date.today().isoformat()  # dentro il lucchetto (R-1057-4)
            dati: dict = {}
            if p.exists():
                dati = json.loads(p.read_text(encoding="utf-8"))
                if not isinstance(dati, dict):
                    raise ValueError("il conto non è un oggetto")
            salvato = dati.get("giorno")
            if not isinstance(salvato, str) or salvato < giorno:
                dati = {"giorno": giorno}  # giorno nuovo: si riparte da zero
            usato = dati.get(voce, 0)
            if isinstance(usato, bool) or not isinstance(usato, int) or usato < 0:
                raise ValueError("conto non valido")
            if usato + max(0, int(quanto)) > limite:
                log.warning("voce: tetto di oggi raggiunto per %s (%d su %d)", voce, usato, limite)
                return False
            dati[voce] = usato + max(0, int(quanto))
            fd, tmp = tempfile.mkstemp(prefix=f"{p.name}.", suffix=".tmp", dir=str(p.parent))
            try:
                with os.fdopen(fd, "w", encoding="utf-8") as f:
                    json.dump(dati, f)
                os.replace(tmp, p)
            except BaseException:
                try:
                    os.unlink(tmp)
                except OSError:
                    pass
                raise
        return True
    except Exception as e:  # §9: col tetto acceso si chiude
        log.warning("voce: conto del consumo illeggibile (%s): voce ferma finché non "
                    "controlli o sposti %s", type(e).__name__, p.name)
        return False
