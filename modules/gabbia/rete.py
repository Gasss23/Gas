"""Rete filtrata della gabbia (fetta 2b, decisione 3 dell'operatore del 20-12, §8 di
`reports/proposta_comandi_mac.md`): solo GitHub, registri dei pacchetti e documentazione.

Dentro la gabbia il profilo Seatbelt lascia uscire solo verso «localhost» sulla `PORTA` (127.0.0.1
e forse ::1). Lì ascolta, su tutti e due, un `ProxyFiltrante` in modalità «solo elenco», tenuto dal
kernel fuori dalla gabbia: guarda il nome del sito, lo risolve lui e rifiuta tutto il resto. La porta
è fissa e scritta nel profilo di root, quindi serve anche da turno: chi non la ottiene trova un
lavoro (o una sonda) già in corso.

L'elenco sta nel codice apposta: allargarlo è una PR, mai una variabile d'ambiente. Sono nomi
esatti, senza sottodomini.

Limiti dichiarati: il proxy filtra le destinazioni, non i dati. Verso i siti permessi (GitHub
compreso) un programma nella gabbia può anche scrivere, se ha un suo accesso: per questo il token di
Claude della gabbia è dedicato. `api.github.com` non c'è perché per lavorare non serve e renderebbe
quell'uscita più facile (S-1 del secondo passaggio di M1 sulla #561). Su GitHub, PyPI e npm
chiunque pubblica: quello che si scarica da lì non è fidato, e gira solo dentro la gabbia. Un
fornitore che accetta un'intestazione Host diversa dal nome TLS può servire anche altri suoi siti
(vedi `modules/web/proxy.py`).
"""
from __future__ import annotations

from typing import FrozenSet

from modules.web.proxy import ProxyFiltrante

PORTA = 47821                    # la stessa in scripts/gabbia/gabbia.sb e scripts/gabbia/lancia.sh

GITHUB: FrozenSet[str] = frozenset({
    "github.com", "codeload.github.com", "raw.githubusercontent.com",
    "objects.githubusercontent.com", "release-assets.githubusercontent.com"})
REGISTRI: FrozenSet[str] = frozenset({
    "pypi.org", "files.pythonhosted.org", "registry.npmjs.org"})
DOCUMENTAZIONE: FrozenSet[str] = frozenset({
    "docs.python.org", "packaging.python.org", "peps.python.org", "docs.pytest.org",
    "docs.github.com", "developer.mozilla.org", "nodejs.org", "developer.apple.com",
    "www.sqlite.org", "core.telegram.org", "code.claude.com", "platform.claude.com"})
SITI: FrozenSet[str] = GITHUB | REGISTRI | DOCUMENTAZIONE

# Tetti del lavoro nella gabbia: larghi, perché l'operatore non vuole tetti per comando
# (decisione 4); servono solo a fermare un programma impazzito. Quelli del browser (200 richieste,
# 20 MB, 60 secondi, 10 secondi di silenzio) fermerebbero un `pip install` o una risposta lunga.
MAX_RICHIESTE = 50_000
MAX_BYTE = 10_000_000_000
DURATA = 24 * 3600.0             # secondi
MAX_CONNESSIONI = 64
INATTIVITA = 900.0               # secondi di silenzio su una connessione aperta


def proxy_della_gabbia(siti: FrozenSet[str] = SITI, **extra: object) -> ProxyFiltrante:
    """Il proxy «solo elenco» sulla porta della gabbia, ancora da avviare. `avvia()` dà OSError se
    la porta è occupata: c'è già un lavoro o una sonda in corso."""
    return ProxyFiltrante(porta_fissa=PORTA, elenco=siti, max_richieste=MAX_RICHIESTE,
                          max_byte=MAX_BYTE, durata=DURATA, max_connessioni=MAX_CONNESSIONI,
                          inattivita=INATTIVITA, **extra)  # type: ignore[arg-type]
