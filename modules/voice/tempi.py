"""Riepilogo dei tempi della voce (R8 «risposta più rapida», fetta 1: misurare).

Il server voce (modules/voice/server.py, `riga_tempi_voce`) scrive nel gas_debug.log una
riga per turno:

    ... - INFO - TEMPI VOCE stt=812 cervello_prima_frase=2310 cervello=4120 ...

Questo comando legge le ultime N righe (anche dai file ruotati gas_debug.log.1/.2/.3) e
stampa per ogni fase mediana, 90° percentile e massimo, in millisecondi. Solo libreria
standard, sola lettura, nessuna chiamata di rete.

Uso (dalla cartella di Gas):
    python -m modules.voice.tempi                     # gas_debug.log, ultimi 50 turni
    python -m modules.voice.tempi percorso/del.log --ultimi 100
"""

from __future__ import annotations

import argparse
import math
import re
import statistics
import sys
from collections import Counter
from pathlib import Path
from typing import Dict, Iterable, List, Optional, Sequence

# Stessi nomi del server (modules/voice/server.py, FASI_TEMPI_VOCE): copiati qui per non
# importare il server (e le sue dipendenze) solo per leggere un file.
FASI: tuple = ("stt", "cervello_prima_frase", "cervello", "tts_prima_frase",
               "primo_audio", "totale")
ULTIMI_DEFAULT = 50
LOG_DEFAULT = Path(__file__).resolve().parents[2] / "gas_debug.log"
# Solo le righe INFO del formato di gas.py («data - INFO - TEMPI VOCE …»): un testo
# qualunque che contiene «TEMPI VOCE» in un'altra riga non conta.
_RIGA = re.compile(r" - INFO - TEMPI VOCE((?: [a-z_]+=\S+)+)\s*$")
_VALORE_MS = re.compile(r"^\d{1,9}$")


def leggi_riga(riga: str) -> Optional[Dict[str, str]]:
    """I campi di una riga TEMPI VOCE ({nome: valore}); None se la riga non lo è o è rotta
    (nessuna fase con un valore valido)."""
    m = _RIGA.search(riga)
    if not m:
        return None
    campi: Dict[str, str] = {}
    for pezzo in m.group(1).split():
        nome, _, valore = pezzo.partition("=")
        campi[nome] = valore
    validi = [f for f in FASI if f in campi
              and (campi[f] == "-" or _VALORE_MS.match(campi[f]))]
    if not validi or any(f in campi and f not in validi for f in FASI):
        return None
    return campi


def _file_del_log(percorso: Path) -> List[Path]:
    """Il log e le sue rotazioni, dal più vecchio al più recente."""
    ruotati = [percorso.with_name(f"{percorso.name}.{i}") for i in (3, 2, 1)]
    return [p for p in ruotati + [percorso] if p.is_file()]


def leggi_turni(righe: Iterable[str], ultimi: int = ULTIMI_DEFAULT) -> List[Dict[str, str]]:
    """Gli ultimi `ultimi` turni validi, in ordine."""
    turni = [c for c in (leggi_riga(r) for r in righe) if c is not None]
    return turni[-ultimi:] if ultimi > 0 else []


def percentile(valori: Sequence[int], p: float) -> int:
    """Percentile «nearest rank» (il valore osservato in posizione ⌈p·n⌉)."""
    ordinati = sorted(valori)
    k = max(1, math.ceil(p / 100 * len(ordinati)))
    return ordinati[k - 1]


def statistiche(turni: Sequence[Dict[str, str]]) -> Dict[str, Dict[str, float]]:
    """Per fase: n (turni con la fase), mediana, p90, massimo. Fasi senza valori: n=0."""
    out: Dict[str, Dict[str, float]] = {}
    for fase in FASI:
        valori = [int(t[fase]) for t in turni if _VALORE_MS.match(t.get(fase, "-"))]
        if not valori:
            out[fase] = {"n": 0}
            continue
        out[fase] = {"n": len(valori), "mediana": statistics.median(valori),
                     "p90": percentile(valori, 90), "max": max(valori)}
    return out


def riepilogo(turni: Sequence[Dict[str, str]], origine: str = "") -> str:
    """Il testo da stampare."""
    if not turni:
        return f"Nessuna riga TEMPI VOCE{' in ' + origine if origine else ''}."
    righe = [f"Ultimi {len(turni)} turni{' (' + origine + ')' if origine else ''}, "
             "tempi in millisecondi:",
             f"{'fase':<22}{'turni':>6}{'mediana':>10}{'p90':>9}{'max':>9}"]
    for fase, s in statistiche(turni).items():
        if not s["n"]:
            righe.append(f"{fase:<22}{0:>6}{'-':>10}{'-':>9}{'-':>9}")
            continue
        righe.append(f"{fase:<22}{int(s['n']):>6}{round(s['mediana']):>10}"
                     f"{int(s['p90']):>9}{int(s['max']):>9}")
    for campo in ("formato", "provider", "anticipo"):
        conta = Counter(t.get(campo, "-") for t in turni)
        righe.append(f"{campo}: " + ", ".join(f"{k}={v}" for k, v in conta.most_common()))
    return "\n".join(righe)


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = argparse.ArgumentParser(
        prog="python -m modules.voice.tempi",
        description="Mediana, 90° percentile e massimo dei tempi della voce per fase.")
    parser.add_argument("log", nargs="?", default=str(LOG_DEFAULT),
                        help="file di log (default: gas_debug.log accanto a gas.py)")
    parser.add_argument("--ultimi", type=int, default=ULTIMI_DEFAULT,
                        help=f"quanti turni recenti (default {ULTIMI_DEFAULT})")
    args = parser.parse_args(argv)
    if args.ultimi < 1:
        print("--ultimi deve essere almeno 1", file=sys.stderr)
        return 2
    percorso = Path(args.log)
    file_log = _file_del_log(percorso)
    if not file_log:
        print(f"Log non trovato: {percorso}", file=sys.stderr)
        return 1
    righe: List[str] = []
    for f in file_log:
        try:
            with open(f, encoding="utf-8", errors="replace") as fh:
                righe.extend(fh)
        except OSError as exc:
            print(f"{f.name} non leggibile ({type(exc).__name__}): saltato", file=sys.stderr)
    print(riepilogo(leggi_turni(righe, args.ultimi), percorso.name))
    return 0


if __name__ == "__main__":
    sys.exit(main())
