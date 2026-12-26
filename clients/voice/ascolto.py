#!/usr/bin/env python3
"""
clients/voice/ascolto.py — voce H24 sul Mac (R8, chat Mani).

Gas sempre in ascolto: microfono aperto, parola di attivazione in LOCALE con
openWakeWord (per ora il modello pronto «hey_jarvis»: «Ehi Gas» va addestrato in una
fetta a parte), poi bip, registrazione fino al silenzio, invio al server voce già
esistente (modules/voice/server.py, POST /voice) e risposta riprodotta: con la risposta
«a pezzi» del server (righe JSON, formato audio+pezzi) la prima frase suona appena arriva e le altre in
fila, mentre il server sintetizza le successive (fetta 39). Dopo la risposta
si torna ad aspettare la parola: i turni di seguito senza parola sono spenti di default
(GAS_VOICE_MAX_TURNI=1). Con GAS_VOICE_MAX_TURNI più alto resta una finestra di ascolto
(GAS_VOICE_FINESTRA, 10 s) per continuare senza ripetere la parola, fino a quei turni.
Mentre Gas parla si può interromperlo dicendo di nuovo la parola di attivazione (fetta
41): la frase si ferma, quelle in fila si scartano e si registra la nuova richiesta.
Grilletto SOLO la parola, con una soglia più alta (GAS_ASCOLTO_SOGLIA_INTERRUZIONE): con
le casse del Mac il microfono sente la voce di Gas, e il volume da solo la scambierebbe
per una domanda.

Uso (dalla root ~/Gas, venv attivo, dipendenze di clients/voice/requirements-ascolto.txt):
    python clients/voice/ascolto.py
Di solito parte da solo con launchd: vedi scripts/voce/LEGGIMI.md.

Privacy:
  - Prima della parola di attivazione l'audio resta SOLO in memoria e lo legge solo
    openWakeWord, in locale: niente rete, niente disco.
  - La richiesta registrata resta in memoria e va solo al server voce. Non si salva
    nessuna registrazione.
  - La risposta di Gas (la sua voce, non la tua) passa da un file temporaneo 0600 per
    afplay, uno per frase, cancellato subito dopo.
  - Nel log dell'ascolto solo gli eventi (attivazione, invio, codici di errore), mai l'audio né il
    token.
  - La verifica della voce (filtro addestrato con scripts/voce/registra_voce.py) si legge
    SOLO da .gas_voce/verifica/<modello>_verifier.pkl, file tuo non scrivibile da altri:
    openWakeWord lo carica con pickle, quindi mai da un percorso preso dall'ambiente.

Variabili d'ambiente (lette anche da .env nella root di Gas):
    GAS_VOICE_TOKEN        — token bearer del server voce  OBBLIGATORIO
    GAS_VOICE_URL          — URL del server voce (default http://127.0.0.1:<GAS_VOICE_PORT o
                             8765>, la porta del server voce). Fuori
                             dal Mac (host non locale) solo https, altrimenti non parte.
    GAS_VOICE_TIMEOUT      — secondi di attesa della risposta (default 600)
    GAS_VOICE_FINESTRA     — secondi di ascolto dopo la risposta (default 10)
    GAS_VOICE_SEGUITO_MAX  — secondi massimi di una richiesta di seguito, senza parola
                             (default 15): chi parla più a lungo non sta parlando a Gas
    GAS_VOICE_MAX_TURNI    — turni dopo la parola, il primo compreso (default 1: nessun seguito)
    GAS_ASCOLTO_MODELLO    — modello di openWakeWord (default hey_jarvis): il nome di un
                             modello pronto, oppure il nome di un modello addestrato da noi
                             in .gas_voce/modelli/<nome>.onnx (es. ehi_jarvis_it). Il nome si
                             pulisce (minuscole, spazi → _); un nome che non è né un modello
                             pronto né semplice ([a-z0-9_]), un file che manca o un modello
                             che openWakeWord non carica, ripiega su hey_jarvis con un avviso
                             nel log (col ripiego la verifica della voce è quella di hey_jarvis)
    GAS_ASCOLTO_SOGLIA     — soglia della parola di attivazione, 0-1 (default 0.7)
    GAS_ASCOLTO_SOGLIA_PER — modello per cui è scelta GAS_ASCOLTO_SOGLIA (la scrive
                             installa.sh accanto alla soglia 0.5 di ehi_jarvis_it): con un
                             altro modello in uso, ripiego compreso, vale la soglia predefinita.
                             Senza, GAS_ASCOLTO_SOGLIA vale per qualunque modello
    GAS_ASCOLTO_BLOCCHI_PAROLA — blocchi da 80 ms di fila sopra soglia per la parola, 1-5 (default 1)
    GAS_ASCOLTO_VOCE_RMS   — energia sopra cui c'è voce (default 200, campioni int16)
    GAS_ASCOLTO_SILENZIO   — secondi di silenzio che chiudono la richiesta (default 0.8)
    GAS_ASCOLTO_INTERRUZIONE — 0 = la parola non interrompe Gas mentre parla (default 1)
    GAS_ASCOLTO_CONFERMA   — 0 = dopo la parola solo il bip, senza «Sì, signore?» (default 1)
    GAS_ASCOLTO_SENTITO    — suono locale «ho sentito» a fine richiesta, prima dell'invio:
                             vuoto o 1/on/si/yes/true = Pop (default); 0/no/off/false/spento =
                             spento; un nome
                             semplice ([A-Za-z0-9_-]) di /System/Library/Sounds oppure un
                             percorso assoluto. Valore non valido o file mancante → spento,
                             con una riga nel log
    GAS_ASCOLTO_SOGLIA_INTERRUZIONE — soglia della parola mentre Gas parla, 0-1 (default 0.8;
                             con la verifica della voce attiva: la soglia della parola)
    GAS_ASCOLTO_BLOCCHI_INTERRUZIONE — blocchi di fila per interrompere Gas, 1-5 (default 3;
                             con la verifica della voce attiva: 1)
    GAS_ASCOLTO_FORMATO    — formato della risposta chiesto al server (default
                             audio+pezzi, le frasi in fila; vuoto = un solo MP3)
    GAS_ASCOLTO_VERIFICA   — 0 = niente verifica della voce anche se è stata addestrata
                             (default 1: attiva se c'è .gas_voce/verifica/<modello>_verifier.pkl)
    GAS_ASCOLTO_SOGLIA_VERIFICA — con la verifica attiva, soglia della parola al posto di
                             GAS_ASCOLTO_SOGLIA, 0-1 (default 0.6)
    GAS_ASCOLTO_SOGLIA_BASE — punteggio del modello della parola da cui il blocco passa
                             alla verifica, 0.05-0.9 (default 0.25)
    GAS_ASCOLTO_FASI       — modelli della parola sfalsati sulla griglia da 80 ms, 1-4
                             (default 4 con la verifica della voce attiva, 1 senza)

Tasto (affidabilità, M1 24-12): il segnale SIGUSR1 apre una conversazione senza la parola
di attivazione, come se fosse stata detta (conferma o bip, poi la richiesta). Dalla
scorciatoia del Mac: `launchctl kill SIGUSR1 gui/$(id -u)/com.gas.ascolto`. Solo nel primo
istante dell'avvio (prima che il tasto sia pronto, cioè prima di caricare i modelli) il
segnale ferma l'ascolto, e launchd lo riavvia.

Fail-safe §9: server giù o errore → bip di errore e si torna in ascolto; microfono che
cade → nuovo tentativo dopo qualche secondo; nessuna eccezione esce dal ciclo.
"""
from __future__ import annotations

import array
import atexit
import base64
import io
import json
import logging
import math
import os
import re
import shutil
import subprocess
import sys
import tempfile
import threading
import time
import urllib.error
import urllib.parse
import urllib.request
import wave
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Callable, Dict, Iterable, Iterator, List, Optional, Sequence, Tuple, Union

try:  # R8 fetta 4: token di sessione (stesso modulo per l'ascolto e la pagina)
    from clients.voice.sessione_voce import (CODICE_SCADUTA, PERCORSO_CHIUDI,
                                             PERCORSO_SESSIONE, SessioneVoce, corpo_json, rimetti_segnali_uscita,
                                             segnali_uscita_come_ctrl_c)
except ImportError:  # avviato come script: python clients/voice/ascolto.py
    from sessione_voce import (CODICE_SCADUTA, PERCORSO_CHIUDI,  # type: ignore
                               PERCORSO_SESSIONE, SessioneVoce, corpo_json, rimetti_segnali_uscita,
                               segnali_uscita_come_ctrl_c)

log = logging.getLogger("gas.ascolto")

_HERE = Path(__file__).resolve().parent
_GAS_ROOT = _HERE.parent.parent

FREQ = 16000                 # Hz, mono, int16: il formato di openWakeWord
BLOCCO = 1280                # campioni per blocco (80 ms)
SEC_BLOCCO = BLOCCO / FREQ
REGISTRAZIONE_MAX_S = 30.0   # una richiesta non dura più di così
# Fetta 43 parte 2 (operatore, 5 novembre): nella finestra dopo la risposta il microfono
# catturava la conversazione della stanza (4 richieste di fila da 30 s). Difese:
# - finestra senza voce prima di tornare ad aspettare la parola (era 40 s; ora
#   FINESTRA_PREDEFINITA_S, e i seguiti sono spenti di default: MAX_TURNI_PREDEFINITO);
# - i turni di seguito (senza parola) durano al massimo SEGUITO_MAX_S: una registrazione
#   che ci arriva NON si invia e la conversazione si chiude (quasi sempre è parlato della
#   stanza);
# - i turni di seguito portano «X-Gas-Seguito: 1»: il server (V15 di M2, PR #339) fa
#   decidere al cervello se il parlato è per Gas e, se no, risponde «X-Gas-Comando: fine»
#   senza voce; «X-Gas-Comando: pausa» chiude la conversazione («Va bene.» solo dopo
#   la parola, muta nel seguito);
# - nella finestra il rilevatore resta acceso: «Hey Jarvis, …» è un turno normale (V-1 bot #341);
# - un errore in un turno di seguito chiude la conversazione senza bip (R-675-5-M2).
FINESTRA_PREDEFINITA_S = 10.0
# V-1 bot #341 su 23d9c1c (= R-693-2): se la parola si sente a metà di un turno di seguito,
# della registrazione si tiene solo da poco prima della parola (openWakeWord la segnala a
# fine parola): il parlato della stanza detto prima non parte come richiesta normale.
PRIMA_DELLA_PAROLA_S = 1.5
# V-1 della verifica esterna su 562f137 (= R-680-2): la parola sentita nella finestra conta
# solo se la voce comincia entro questo tempo; una parola (o un falso positivo) sentita molto
# prima non rende «normale» il parlato che arriva dopo.
PAROLA_VALIDA_S = 2.0
SEGUITO_MAX_PREDEFINITO_S = 15.0
# Correzione del 10/11/2026 (log dell'operatore: Jarvis risponde senza essere chiamato):
# al massimo 2 turni di seguito dopo la parola (3 turni in tutto), finestra di 15 s.
# Sera del 10/11 (operatore: «a volte anche mentre parlo per cazzi miei mi risponde»,
# obiettivo zero risposte non richieste): i turni di seguito senza parola sono SPENTI di
# default (1 = solo la richiesta dopo «Hey Jarvis»); si riaccendono con GAS_VOICE_MAX_TURNI.
# La finestra (10 s) resta per chi li riaccende.
MAX_TURNI_PREDEFINITO = 1
# Stessa correzione: soglia predefinita della parola 0,6 (era 0,5) e parola valida solo se il
# rilevatore la sente in BLOCCHI_PAROLA_PREDEFINITO blocchi di fila (un picco isolato di
# 80 ms era la causa dei falsi «Hey Jarvis»). Nella finestra si ignora il primo mezzo
# secondo: è la coda dell'eco della voce di Gas nella stanza.
# Sera del 10/11: più severi (0,7 e 3 blocchi, cioè 240 ms di fila sopra soglia) — storico,
# superato dalla misura qui sotto.
# Notte dell'11-12/11 (operatore: «non risponde»; misura col modello vero su voci sintetiche,
# reports/voce_taratura_2026-11-12.md): i 3 blocchi di fila erano la causa. Con la pronuncia
# italiana il picco di «Hey Jarvis» dura 1-2 blocchi: 3 blocchi dimezzavano le chiamate
# riconosciute (35 → 19 su 81), mentre la soglia 0,5 → 0,7 quasi non le toccava (37 → 35).
# Le frasi comuni in italiano danno punteggio ~0 a qualunque soglia: i falsi «Hey Jarvis» dei
# giorni scorsi venivano dalla soglia 0,35 rimasta nel .env. Quindi soglia 0,7 e 1 blocco.
# Per tarare sulla voce vera: .venv/bin/python scripts/voce/taratura_parola.py.
SOGLIA_PREDEFINITA = 0.7
BLOCCHI_PAROLA_PREDEFINITO = 1
# Verifica della voce (passo 1 di reports/proposta_verifica_parlante.md, 17/11): misura sul
# Mac col modello vero, la voce dell'operatore dà a «hey_jarvis» solo 0,37-0,43 (soglia 0,7:
# quasi tutte le chiamate perse), e abbassare la sola soglia (0,35) faceva rispondere a TV e
# persone. Con il «custom verifier» di openWakeWord addestrato sulla sua voce
# (scripts/voce/registra_voce.py): ogni blocco in cui il modello della parola arriva a
# SOGLIA_BASE_PREDEFINITA passa al verificatore, e il punteggio diventa la SUA probabilità
# («è una persona registrata che dice la parola?»); sotto resta il punteggio del modello.
# La parola allora vale con SOGLIA_VERIFICA_PREDEFINITA al posto di GAS_ASCOLTO_SOGLIA
# (0,6 dal 23/11, V-1 bot #400: con le 4 fasi è la regolazione migliore della simulazione su
# tutti i numeri rispetto a 1 fase e 0,5 — vicino 89→96%, −12 dB 28→41%, falsi/ora sul
# parlato 2,0→1,3 e sulla TV 6,0→4,7; con 4 fasi e 0,5 i falsi salivano a 6,6/8,7,
# reports/voce_simulazione_2026-11-23/risultati/sweep5.txt); la soglia della
# verifica non scende mai sotto la soglia base, altrimenti un punteggio NON verificato
# (sotto la base) potrebbe attivare.
SOGLIA_BASE_PREDEFINITA = 0.25
SOGLIA_VERIFICA_PREDEFINITA = 0.6
# Simulazione del 23/11 (reports/voce_simulazione_2026-11-23/): il punteggio di «Hey Jarvis»
# dipende molto da dove cade la parola sulla griglia da 80 ms (stessa clip: 0,06-0,48). Con 4
# modelli sfalsati di 20 ms e il massimo, insieme alla soglia della verifica 0,6, si prendono
# più chiamate con meno falsi (numeri sopra). SOLO con la verifica della voce attiva (V-2 bot
# #400): senza, le 4 fasi alzano i falsi (soglia 0,7: parlato 33,9→45,9/ora), quindi 1 fase.
# Costo: 4 volte il calcolo del modello (ritardo in più < 80 ms).
FASI_PREDEFINITE = 4


def fasi_predefinite(verifica: Optional["Verifica"]) -> int:
    """GAS_ASCOLTO_FASI se c'è; altrimenti 4 con la verifica della voce attiva, 1 senza."""
    pred = FASI_PREDEFINITE if verifica is not None and verifica.attiva else 1
    return int(_numero("GAS_ASCOLTO_FASI", pred, 1, 4))


# Con la verifica attiva il punteggio è la probabilità del verificatore, che quasi mai arriva
# a 0,8 per 3 blocchi di fila (simulazione: 4 chiamate su 180): l'interruzione era spenta di
# fatto. Senza valori nel .env vale la soglia della parola su 1 blocco: la voce di Gas è
# un'altra voce, che il verificatore scarta.
BLOCCHI_INTERRUZIONE_VERIFICA = 1
# Solo da qui (mai da un percorso preso dall'ambiente): il file lo carica openWakeWord con
# pickle, che esegue codice. Dentro: <modello>_verifier.pkl e <modello>_verifier.json.
CARTELLA_VERIFICA = Path(".gas_voce") / "verifica"
# Modelli della parola addestrati da noi (es. ehi_jarvis_it.onnx, «ehi jarvis» con accento
# italiano): solo da qui e solo per nome semplice, come il verificatore.
CARTELLA_MODELLI = Path(".gas_voce") / "modelli"
MODELLO_DI_RISERVA = "hey_jarvis"
_NOME_MODELLO_SEMPLICE = re.compile(r"[a-z0-9_]{1,40}")
# Bot #378 V-1: l'interruzione mentre Gas parla resta su 3 blocchi di fila (come dalla #371):
# lì il rischio è l'eco della voce di Gas, che la misura del 12/11 non copre. Il blocco unico
# vale per l'attesa della parola e per la finestra dopo un turno (spenta di default).
BLOCCHI_INTERRUZIONE_PREDEFINITO = 3
# Sera dell'11/11 (operatore: «a un certo punto ha smesso di rispondermi»): con 0,7 e 3
# blocchi le chiamate vere scartate non lasciavano traccia. Nell'attesa della parola (non
# nella finestra dopo un turno né mentre Gas parla) ogni salita del rilevatore da
# SOGLIA_QUASI in su che NON attiva si scrive nel log come «parola quasi sentita» (solo
# numeri), al massimo una riga ogni QUASI_PAUSA_S (le altre si contano nella riga dopo):
# serve a tarare soglia e blocchi sui dati veri (scripts/voce/diagnosi_ascolto.py).
SOGLIA_QUASI = 0.3
QUASI_PAUSA_S = 5.0
CODA_ECO_S = 0.5
# Prova dal vivo del 10/11/2026: 6 volte su 8 «Hey Jarvis, …» detto tutto d'un fiato andava
# perso, perché la richiesta cadeva mentre suonava «Sì, signore?» (audio buttato) e dopo
# restava solo silenzio. Ora, prima della conferma, si ascolta per SUBITO_S: se c'è già
# voce continua per SUBITO_VOCE_S, niente conferma e quei blocchi aprono la richiesta.
# R-753-1-M1: SUBITO_VOCE_S è più lunga della coda di «…vis» (rilevatore che scatta prima
# della fine della parola): una coda seguita da una pausa non salta la conferma.
SUBITO_S = 0.6
SUBITO_VOCE_S = 0.4
COMANDI = ("fine", "pausa")   # valori di X-Gas-Comando che il client conosce
# Riserva della #336 (eco): se la risposta di Gas contiene la parola di attivazione
# («…di' Hey Jarvis…»), le casse la mandano al microfono e Gas si interromperebbe da solo.
# Il testo della risposta arriva con la prima riga a pezzi («content»): se contiene la
# parola, per quella risposta l'interruzione si spegne (resta il Terminale o la fine).
PAROLA_NEL_TESTO = re.compile(r"\bjarvis\b|\b(?:hey|ehi|ehy)\s+gas\b", re.IGNORECASE)
ATTESA_VOCE_S = 5.0          # dopo la parola, se non parli entro questo tempo si torna in attesa
# Affidabilità (M1, 24-12, caso del 24-12 00:56: parola a 0,72, poi «torno ad aspettare» 8 s
# dopo senza «richiesta registrata»): i blocchi di silenzio ASSOLUTO (microfono che dà solo
# zeri, per esempio mentre o subito dopo che suona la conferma) non consumano l'attesa della
# voce: chi parla appena il microfono torna non si perde. Tetto: al massimo MUTO_ATTESA_MAX_S
# di zeri in più, poi la richiesta si perde col motivo «microfono muto».
MUTO_ATTESA_MAX_S = 5.0
INIZIO_VOCE_S = 0.24         # voce continua che apre un turno nella finestra (3 blocchi)
MICROFONO_MUTO_S = 10.0      # tutto a zero per così tanto → avviso (permesso del microfono?)
RIPROVA_MICROFONO_S = 5.0
PAUSA_ERRORI_MAX_S = 60.0    # pausa massima fra due tentativi col rilevatore in errore
# Volume (RMS, int16) sopra cui un blocco conta come voce. Era 500: sul MacBook Air
# dell'operatore (prova del 2026-11-05) dopo il bip la voce non passava («torno ad
# aspettare»); con 200 sì. In una stanza rumorosa si alza dal .env.
VOCE_RMS_PREDEFINITO = 200.0
# Fetta 41: soglia della parola di attivazione mentre Gas parla. Più alta di quella
# normale (SOGLIA_PREDEFINITA) perché il microfono sente anche la voce di Gas dalle casse.
# Sera del 10/11: 0,8, sempre sopra SOGLIA_PREDEFINITA (che è salita a 0,7).
SOGLIA_INTERRUZIONE_PREDEFINITA = 0.8
# R-757-1-M1: turni ammessi quando si interrompe Gas con la parola, anche se max_turni è
# più basso (1 = seguiti spenti): la richiesta più una interruzione con la nuova domanda.
TURNI_CON_INTERRUZIONE = 2
# Fetta 42: «Sì, signore?» detto da Jarvis dopo la parola, al posto del bip. L'audio lo
# prepara il server voce (GET /voce/conferma, cache per voce lato server, PR #335 di M2);
# il client lo scarica in sottofondo e lo tiene in memoria. Qualsiasi errore → bip.
CONFERMA_PERCORSO = "/voce/conferma"
CONFERMA_MAX_BYTE = 200 * 1024    # «Sì, signore?» è qualche decina di KB (R-671-3)
CONFERMA_TIMEOUT_S = 10.0
CONFERMA_RIPROVA_S = 60.0         # dopo un errore si riprova al più una volta al minuto
RIPRODUZIONE_MAX_S = 600.0   # una frase non suona più di così (come il vecchio timeout di afplay)
BUONI_PER_AZZERARE = 125     # blocchi buoni di fila (10 s) prima di dire «di nuovo a posto»
_BIP_OK = "/System/Library/Sounds/Tink.aiff"
_BIP_ERRORE = "/System/Library/Sounds/Basso.aiff"
# Latenza voce (22 dic, M1: «troppi secondi» prima della risposta): appena la richiesta è
# chiusa (cioè dopo GAS_ASCOLTO_SILENZIO di silenzio, 0,8 s di default) suona in locale un
# suono breve «ho sentito», senza aspettare server né cervello, così l'operatore sa subito che
# Gas sta rispondendo. GAS_ASCOLTO_SENTITO: vuoto = Pop; 0/no
# = spento; un nome dei suoni di sistema (Tink, Pop, Morse…) o un percorso assoluto.
_SUONI_SISTEMA = "/System/Library/Sounds"
SENTITO_PREDEFINITO = "Pop"
SENTITO_VOLUME = "0.5"       # afplay -v: metà volume, è solo un cenno
SENTITO_MAX_S = 3.0          # il suono non dura più di così (poi afplay si ferma)
_HOST_LOCALI = ("127.0.0.1", "localhost", "::1")

# Fetta 39 (chat Mani, richiesta di M1): risposta «a pezzi» del server voce (righe JSON
# della V7b): la prima frase suona appena arriva, le altre in fila mentre il server
# sintetizza. «audio+pezzi» è il formato di M2 per chi non ha uno schermo (istruzione
# della voce senza schermo, tutto il parlato diviso in frasi). Un server che non lo
# conosce risponde con un solo MP3, che si suona come prima.
# Il nome del formato si può cambiare con GAS_ASCOLTO_FORMATO (vuoto = un solo MP3, come prima).
FORMATO_PEZZI = "audio+pezzi"   # M2: senza schermo, tutto il parlato a frasi
RIGA_MAX = 8 * 1024 * 1024   # una riga NDJSON (una frase in MP3 base64) non supera questo

Blocco = Sequence[int]       # BLOCCO campioni int16
Risposta = Union[bytes, Iterable[bytes]]   # un MP3 intero, oppure gli MP3 delle frasi in fila
# (ok, risposta, motivo) oppure, dalla fetta 43 parte 2, (ok, risposta, motivo, comando):
# comando è «fine», «pausa» o "" (X-Gas-Comando del server).
Esito = Union[Tuple[bool, Optional[Risposta], str], Tuple[bool, Optional[Risposta], str, str]]
Invia = Callable[[bytes], Esito]


# ─────────────────────────────────────────── configurazione ──

def _carica_dotenv(root: Path) -> None:
    """Carica il .env con le STESSE regole del server voce e della CLI
    (gas._carica_dotenv: commenti in linea, virgolette, BOM, GAS_NO_DOTENV, la shell
    vince), così client e server leggono lo stesso token e la stessa porta (V-1 bot
    #323). Se gas.py non si importa, ripiego su un parser semplice."""
    try:
        if str(root) not in sys.path:
            sys.path.insert(0, str(root))
        from gas import _carica_dotenv as carica_come_gas
        carica_come_gas(root / ".env")
        return
    except Exception as e:  # §9: si prosegue col ripiego
        log.warning(".env: caricamento di gas.py non riuscito (%s), uso il ripiego",
                    type(e).__name__)
    _carica_dotenv_ripiego(root)


def _carica_dotenv_ripiego(root: Path) -> None:
    """Ripiego: .env dalla root senza sovrascrivere le variabili già presenti."""
    if os.environ.get("GAS_NO_DOTENV", "").strip().lower() in ("1", "true", "yes", "on"):
        return
    p = root / ".env"
    try:
        righe = p.read_text(encoding="utf-8-sig").splitlines()
    except OSError:
        return
    for riga in righe:
        riga = riga.strip()
        if not riga or riga.startswith("#") or "=" not in riga:
            continue
        k, _, v = riga.partition("=")
        k = k.strip()
        if k.startswith("export "):
            k = k[len("export "):].strip()
        v = v.strip()
        tra_virgolette = re.fullmatch(r"""(['"])(.*?)\1(?:\s+#.*)?""", v)
        if tra_virgolette:
            v = tra_virgolette.group(2)
        else:
            v = re.split(r"\s+#", v, maxsplit=1)[0].rstrip()
        if k and k not in os.environ:
            os.environ[k] = v


def _numero(nome: str, default: float, minimo: float, massimo: float) -> float:
    try:
        x = float(os.environ.get(nome, "") or default)
    except ValueError:
        return default
    if not math.isfinite(x):
        return default
    return min(max(x, minimo), massimo)


def _finestra_dall_ambiente() -> float:
    """GAS_VOICE_FINESTRA nei limiti 0–120 (V-1 bot su a269c12). Un numero fuori dai limiti
    si corregge con un avviso nel log (V-3 bot #347): la pagina web della voce, che usa la
    stessa variabile, non parte con un valore oltre 120."""
    finestra = _numero("GAS_VOICE_FINESTRA", FINESTRA_PREDEFINITA_S, 0, 120)
    grezzo = (os.environ.get("GAS_VOICE_FINESTRA") or "").strip()
    try:
        x = float(grezzo) if grezzo else finestra
    except ValueError:
        x = finestra
    if math.isfinite(x) and x != finestra:
        log.warning("GAS_VOICE_FINESTRA=%s fuori dai limiti 0–120: uso %g", grezzo, finestra)
    return finestra


def url_del_server() -> str:
    """GAS_VOICE_URL, oppure il server sul Mac alla porta GAS_VOICE_PORT (la stessa che
    usano il server voce e installa.sh: R-616-1), default 8765."""
    url = (os.environ.get("GAS_VOICE_URL") or "").strip().rstrip("/")
    if url:
        return url
    porta = "".join(c for c in os.environ.get("GAS_VOICE_PORT", "") if c.isdigit())
    return f"http://127.0.0.1:{porta or '8765'}"


def formato_richiesto() -> str:
    """GAS_ASCOLTO_FORMATO (default FORMATO_PEZZI). Solo lettere minuscole e «+», al
    massimo 40 caratteri; un valore diverso torna al default. Vuoto = niente formato (un
    solo MP3 con Accept: audio/mpeg, come prima della fetta 39)."""
    valore = os.environ.get("GAS_ASCOLTO_FORMATO")
    if valore is None:
        return FORMATO_PEZZI
    valore = valore.strip().lower()
    if re.fullmatch(r"[a-z+]{0,40}", valore):
        return valore
    log.warning("GAS_ASCOLTO_FORMATO non valido: uso %s", FORMATO_PEZZI)
    return FORMATO_PEZZI


def soglia_interruzione() -> Optional[float]:
    """Fetta 41: soglia della parola mentre Gas parla, o None se GAS_ASCOLTO_INTERRUZIONE
    è «0» (la parola allora non interrompe)."""
    if os.environ.get("GAS_ASCOLTO_INTERRUZIONE", "").strip() == "0":
        return None
    return _numero("GAS_ASCOLTO_SOGLIA_INTERRUZIONE", SOGLIA_INTERRUZIONE_PREDEFINITA,
                   0.05, 1.0)


def url_valido(url: str) -> Optional[str]:
    """Motivo se l'URL del server voce non va bene: il token viaggia in chiaro solo
    verso il Mac stesso; fuori serve https."""
    try:
        u = urllib.parse.urlsplit(url)
    except ValueError:
        return "URL non valido"
    if u.scheme not in ("http", "https") or not u.hostname:
        return "URL non valido (serve http:// o https://)"
    if u.scheme == "http" and u.hostname not in _HOST_LOCALI:
        return "fuori dal Mac serve https (il token non viaggia in chiaro)"
    return None


# ─────────────────────────────────────────── audio puro ──

def blocchi_per(secondi: float) -> int:
    """Quanti blocchi da 80 ms fanno `secondi` (conto intero: niente errori di somma)."""
    return max(1, int(round(secondi / SEC_BLOCCO)))


def rms(blocco: Blocco) -> float:
    """Energia media del blocco (radice della media dei quadrati)."""
    n = len(blocco)
    if not n:
        return 0.0
    return math.sqrt(sum(int(c) * int(c) for c in blocco) / n)


def in_wav(blocchi: List[Blocco]) -> bytes:
    """WAV in memoria (16 kHz, mono, 16 bit). Niente disco."""
    campioni = array.array("h", (int(c) for b in blocchi for c in b))
    if sys.byteorder != "little":
        campioni.byteswap()  # il WAV è little-endian
    buf = io.BytesIO()
    with wave.open(buf, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(FREQ)
        w.writeframes(campioni.tobytes())
    return buf.getvalue()


# ─────────────────────────────────────────── ciclo ──

class Ascolto:
    """Il ciclo dell'ascolto, con le parti esterne iniettate (microfono, rilevatore,
    invio, riproduzione, bip): nei test sono finte, nessun audio vero.
    I default del costruttore sono quelli dei test (seguiti accesi, soglie basse): i
    valori veri, più severi, li passa sempre `main` (*_PREDEFINITO/A)."""

    def __init__(self, blocchi: Iterator[Blocco], rilevatore: Callable[[Blocco], float],
                 invia: Invia, riproduci: Callable[[bytes], Optional[object]],
                 bip: Callable[[str], None], *,
                 svuota: Callable[[], None] = lambda: None,
                 azzera_rilevatore: Callable[[], None] = lambda: None,
                 soglia: float = 0.5, voce_rms: float = VOCE_RMS_PREDEFINITO, silenzio_s: float = 0.8,
                 finestra_s: float = 15.0, max_turni: int = 3,
                 seguito_max_s: float = SEGUITO_MAX_PREDEFINITO_S,
                 invia_seguito: Optional[Invia] = None,
                 soglia_interruzione: Optional[float] = 0.7,
                 conferma: Callable[[], Optional[bytes]] = lambda: None,
                 dorme: Callable[[float], None] = time.sleep,
                 blocchi_parola: int = 1, coda_eco_s: float = 0.0,
                 subito_s: float = 0.0,
                 blocchi_interruzione: Optional[int] = None,
                 sentito: Callable[[], None] = lambda: None,
                 tasto: Optional["Tasto"] = None) -> None:
        self.blocchi = blocchi
        # Affidabilità (M1, 24-12), fetta (c): il «tasto» (SIGUSR1 dalla scorciatoia del Mac)
        # apre una conversazione senza la parola di attivazione, come se fosse stata detta
        self.tasto = tasto
        self.da_tasto = False
        self.rilevatore = rilevatore
        self.invia = invia
        self.riproduci = riproduci
        self.bip = bip
        self.svuota = svuota
        self.azzera_rilevatore = azzera_rilevatore
        self.soglia = soglia
        self.voce_rms = voce_rms
        self.silenzio_s = silenzio_s
        self.finestra_s = finestra_s
        self.max_turni = max(1, int(max_turni))
        # blocchi di fila sopra soglia per la parola (main: BLOCCHI_PAROLA_PREDEFINITO; il
        # default 1 del costruttore è quello dei rilevatori finti dei test)
        self.blocchi_parola = max(1, int(blocchi_parola))
        # bot #378 V-1: blocchi di fila per interrompere Gas mentre parla (main:
        # BLOCCHI_INTERRUZIONE_PREDEFINITO; None = come la parola, il default dei test)
        self.blocchi_interruzione = (self.blocchi_parola if blocchi_interruzione is None
                                     else max(1, int(blocchi_interruzione)))
        self.coda_eco_s = max(0.0, float(coda_eco_s))
        # quanto si ascolta dopo la parola prima di «Sì, signore?» (main: SUBITO_S; il
        # default 0 del costruttore è quello dei test che si aspettano sempre la conferma)
        self.subito_s = max(0.0, float(subito_s))
        # None = la parola non interrompe Gas mentre parla (GAS_ASCOLTO_INTERRUZIONE=0)
        self.soglia_interruzione = soglia_interruzione
        # Fetta 42: l'audio di «Sì, signore?» (None = non pronto o spento → bip)
        self.conferma = conferma
        # latenza voce: suono locale «ho sentito» a fine richiesta (main: GAS_ASCOLTO_SENTITO)
        self.sentito = sentito
        self.dorme = dorme
        self.interrotto = False   # l'ultimo turno è stato interrotto dalla parola
        # Fetta 43 parte 2: i turni di seguito vanno al server con X-Gas-Seguito: 1
        self.invia_seguito = invia_seguito or invia
        self.seguito_max_s = seguito_max_s
        self.chiudi = False       # l'ultimo turno chiede di chiudere la conversazione
        self.parola_nella_finestra = False   # la parola è stata detta nella finestra
        self._errori_rilevatore = 0
        self._errori_parola = 0
        # Misura per tarare (solo numeri, mai audio): punteggio massimo della parola che ha
        # appena attivato e quante salite sopra soglia troppo corte sono state scartate
        # dall'attivazione precedente (falsi «Hey Jarvis» fermati dai blocchi di fila).
        self.punteggio_parola = 0.0
        self.picchi_scartati = 0
        # «parola quasi sentita»: blocchi letti (orologio del log a intervalli), blocco
        # dell'ultima riga scritta e salite taciute dal limite di una riga ogni QUASI_PAUSA_S
        self._blocchi_letti = 0
        self._ultimo_quasi: Optional[int] = None
        self._quasi_taciuti = 0
        self._quasi_taciuti_max = 0.0   # punteggio massimo fra le salite taciute
        self._sopra_finestra = 0   # V-1 ve #361: blocchi di fila sopra soglia nella finestra
        self._buoni_di_fila = 0
        self._muti = 0

    def _prossimo(self) -> Optional[Blocco]:
        try:
            b = next(self.blocchi)
        except StopIteration:
            self.flusso_finito = True
            return None
        self._blocchi_letti += 1
        # Microfono tutto a zero a lungo: di solito manca il permesso di macOS.
        if len(b) and not any(b):
            self._muti += 1
            if self._muti == blocchi_per(MICROFONO_MUTO_S):
                log.warning("microfono: solo silenzio assoluto da %d s — permesso del "
                            "microfono negato? (Impostazioni → Privacy → Microfono)",
                            int(MICROFONO_MUTO_S))
        else:
            self._muti = 0
        return b

    def aspetta_parola(self) -> bool:
        """Legge blocchi finché il rilevatore supera la soglia per `blocchi_parola` blocchi
        di fila. False a fine flusso. Un errore del rilevatore azzera il conto.
        Lascia in `punteggio_parola` il punteggio massimo della corsa che ha attivato e in
        `picchi_scartati` le corse sopra soglia troppo corte viste prima."""
        sopra = 0
        massimo = 0.0
        quasi = 0.0          # punteggio massimo della salita da SOGLIA_QUASI in su in corso
        quasi_blocchi = 0    # blocchi di quella salita
        quasi_sopra = 0      # bot #377 V-1: blocchi di fila sopra soglia più lunghi della salita
        self.picchi_scartati = 0
        self.da_tasto = False
        while True:
            b = self._prossimo()
            if b is None:
                return False
            if self.tasto is not None and self.tasto.premuto:
                self.tasto.premuto = False
                self.da_tasto = True
                self.punteggio_parola = 0.0
                return True
            try:
                punteggio = float(self.rilevatore(b))
            except Exception as e:  # §9: un errore del modello non ferma l'ascolto
                self._errore_rilevatore(e)
                if sopra:
                    self.picchi_scartati += 1
                sopra = 0
                massimo = 0.0
                quasi, quasi_blocchi, quasi_sopra = 0.0, 0, 0
                continue
            if punteggio >= SOGLIA_QUASI:
                quasi = max(quasi, punteggio)
                quasi_blocchi += 1
            elif quasi:
                self._segnala_quasi(quasi, quasi_blocchi, quasi_sopra)
                quasi, quasi_blocchi, quasi_sopra = 0.0, 0, 0
            if self._errori_rilevatore:
                # V-1 ve #328: il conto si azzera solo dopo BUONI_PER_AZZERARE blocchi buoni
                # di fila, così un rilevatore che sbaglia a intermittenza non scrive due
                # righe per blocco e prende comunque le pause.
                self._buoni_di_fila += 1
                if self._buoni_di_fila >= BUONI_PER_AZZERARE:
                    log.warning("rilevatore: di nuovo a posto dopo %d errori",
                                self._errori_rilevatore)
                    self._errori_rilevatore = 0
                    self._buoni_di_fila = 0
            if punteggio >= self.soglia:
                sopra += 1
                if punteggio >= SOGLIA_QUASI:  # bot #378 V-3: solo dentro una salita «quasi»
                    quasi_sopra = max(quasi_sopra, sopra)
                massimo = max(massimo, punteggio)
                if sopra >= self.blocchi_parola:
                    self.punteggio_parola = massimo
                    return True
            else:
                if sopra:
                    self.picchi_scartati += 1
                sopra = 0
                massimo = 0.0

    def _segnala_quasi(self, massimo: float, blocchi: int, sopra: int = 0) -> None:
        """Una salita del rilevatore da SOGLIA_QUASI in su finita senza attivare: una riga
        «parola quasi sentita» (solo numeri: punteggio massimo, blocchi, soglia in uso),
        al massimo una ogni QUASI_PAUSA_S; quelle taciute si contano nella riga dopo. Con
        una soglia della parola uguale o sotto SOGLIA_QUASI non scrive nulla (sarebbe
        rumore). Solo nell'attesa della parola (`aspetta_parola`): nella finestra dopo un
        turno e nell'interruzione mentre Gas parla le salite non si scrivono."""
        if self.soglia <= SOGLIA_QUASI:
            return
        if (self._ultimo_quasi is not None
                and self._blocchi_letti - self._ultimo_quasi < blocchi_per(QUASI_PAUSA_S)):
            self._quasi_taciuti += 1
            self._quasi_taciuti_max = max(self._quasi_taciuti_max, massimo)
            return
        # bot #377 V-1: delle taciute si scrive anche il punteggio massimo (chi ripete
        # «Hey Jarvis» dopo 2-3 s spesso lo dice più forte: è il dato che serve a tarare)
        taciute = ("%d, max %.2f" % (self._quasi_taciuti, self._quasi_taciuti_max)
                   if self._quasi_taciuti else "0")
        # bot #377 V-1: quanti blocchi di fila sono andati sopra la soglia (0 = soglia mai
        # raggiunta → è la soglia a fermarla; >0 = sono i blocchi di fila a fermarla)
        log.info("parola quasi sentita (punteggio max %.2f, %d blocchi da %.2f in su, "
                 "%d di fila sopra soglia, soglia %.2f per %d blocchi; altre taciute: %s)",
                 massimo, blocchi, SOGLIA_QUASI, sopra, self.soglia, self.blocchi_parola,
                 taciute)
        self._ultimo_quasi = self._blocchi_letti
        self._quasi_taciuti = 0
        self._quasi_taciuti_max = 0.0

    def _errore_rilevatore(self, e: Exception) -> None:
        """V-1 ve #323: un rilevatore che fallisce non deve scrivere una riga per blocco
        (12,5 al secondo, log senza rotazione). Si scrive al 1°, 2°, 4°, 8°… errore, e dal
        3° si fa una pausa crescente (0,5 s, 1 s, 2 s… fino a PAUSA_ERRORI_MAX_S) prima di
        riprovare, buttando l'audio arrivato nel frattempo. Gli errori si contano finché
        non passano BUONI_PER_AZZERARE blocchi buoni di fila (V-1 ve #328: anche a
        intermittenza)."""
        self._errori_rilevatore += 1
        self._buoni_di_fila = 0
        n = self._errori_rilevatore
        if n & (n - 1) == 0:  # potenza di 2
            log.warning("rilevatore: errore (%s), %d recenti", type(e).__name__, n)
        if n >= 3:
            try:
                # R-624-1: esponente limitato (2**1024 non entra in un float)
                self.dorme(min(PAUSA_ERRORI_MAX_S, 0.5 * 2 ** min(n - 3, 7)))
            except Exception as e2:  # §9
                log.warning("pausa del rilevatore fallita (%s)", type(e2).__name__)
            self._svuota()

    def _parola_nel_blocco(self, b: Blocco) -> bool:
        """V-1 bot #341: nella finestra il rilevatore resta acceso. True se la parola di
        attivazione è nel blocco; un errore del rilevatore vale «no» (§9).
        V-1 ve #361: come in `aspetta_parola`, la parola vale solo dopo `blocchi_parola`
        blocchi di fila sopra soglia (un picco isolato non apre un turno normale); il conto
        si azzera sotto soglia, su errore e quando la parola scatta."""
        try:
            sopra = float(self.rilevatore(b)) >= self.soglia
        except Exception as e:
            self._sopra_finestra = 0
            # R-681-1: l'errore resta «no», ma lascia traccia nel log (il primo e poi uno
            # ogni 100, per non riempirlo a ogni blocco).
            self._errori_parola += 1
            if self._errori_parola % 100 == 1:
                log.warning("rilevatore in errore nella finestra (%s), errori finora: %d",
                            type(e).__name__, self._errori_parola)
            return False
        if not sopra:
            self._sopra_finestra = 0
            return False
        self._sopra_finestra += 1
        if self._sopra_finestra < self.blocchi_parola:
            return False
        self._sopra_finestra = 0
        self.parola_nella_finestra = True
        return True

    def registra(self, iniziali: Optional[List[Blocco]] = None,
                 attesa_s: float = ATTESA_VOCE_S,
                 max_s: float = REGISTRAZIONE_MAX_S,
                 rileva_parola: bool = False,
                 subito: bool = False) -> Optional[List[Blocco]]:
        """Registra in memoria finché, dopo la voce, c'è `silenzio_s` di silenzio
        (massimo `max_s`). None se la voce non arriva entro `attesa_s` o
        se il flusso finisce prima della voce.
        `subito` (V-1 verifica esterna #368): `iniziali` viene da `_voce_subito` e può
        essere solo la coda di «…vis». Come dopo una parola nella finestra si tollera il
        silenzio fino ad `attesa_s`; se dopo quei blocchi non arriva altra voce continua
        (INIZIO_VOCE_S) torna None: niente mezzo secondo di coda a Whisper (risposte
        inventate come «Di niente»); chi chiama ripiega sulla conferma."""
        presi: List[Blocco] = list(iniziali or [])
        voce = len(presi) >= blocchi_per(INIZIO_VOCE_S)
        if not voce:
            presi = []
        # Affidabilità (M1, 24-12): perché la richiesta si perde, solo numeri per il log
        self.attesa_persa = {"esito": "", "blocchi": 0, "muti": 0, "forti": 0, "max": 0.0}
        muti_attesa = 0
        silenzio = attesa = 0
        max_silenzio, max_attesa = blocchi_per(self.silenzio_s), blocchi_per(attesa_s)
        # V-1 bot su 179d05c: dopo una parola sentita qui non c'è il bip, quindi chi aspetta
        # un attimo prima di parlare non deve vedersi chiudere la richiesta: finché dopo la
        # parola non c'è voce continua (INIZIO_VOCE_S) si tollera il silenzio fino ad
        # ATTESA_VOCE_S, come dopo la parola fuori dalla finestra.
        # R-702-1: la tolleranza ha un tetto suo (come l'attesa, R-616-2): dopo ATTESA_VOCE_S
        # dalla parola finisce comunque, anche se rumori brevi l'hanno tenuta viva.
        dopo_parola = subito and voce
        confermata = not dopo_parola
        forti_dopo = dal_la_parola = 0
        while len(presi) < blocchi_per(max_s):
            b = self._prossimo()
            if b is None:
                if not voce:
                    self.attesa_persa["esito"] = "flusso del microfono finito"
                break
            if rileva_parola and self._parola_nel_blocco(b):
                # «Hey Jarvis, …» detto nella finestra: è una richiesta con la parola, il
                # tetto torna quello normale (V-1 bot #341). Si butta il parlato di prima
                # della parola (V-1 bot su 23d9c1c): resta solo la parola e il dopo.
                rileva_parola = False
                max_s = REGISTRAZIONE_MAX_S
                tieni = max(0, blocchi_per(PRIMA_DELLA_PAROLA_S) - 1)
                presi = presi[-tieni:] if tieni else []
                if voce:
                    presi.append(b)
                    silenzio, dopo_parola, forti_dopo, dal_la_parola = 0, True, 0, 0
                    continue
            volume = rms(b)
            forte = volume >= self.voce_rms
            if not voce:
                st = self.attesa_persa
                st["blocchi"] += 1
                st["max"] = max(st["max"], volume)
                if forte:
                    st["forti"] += 1
                # R-615-6: la voce comincia con INIZIO_VOCE_S di fila, come nella finestra
                # (un clic non apre una richiesta); il silenzio prima non si manda.
                presi = presi + [b] if forte else []
                if len(presi) >= blocchi_per(INIZIO_VOCE_S):
                    voce = True
                    continue
                if len(b) and not any(b):
                    # microfono muto (solo zeri): non consuma l'attesa, fino a un tetto
                    st["muti"] += 1
                    muti_attesa += 1
                    if muti_attesa >= blocchi_per(MUTO_ATTESA_MAX_S):
                        st["esito"] = ("microfono muto (solo silenzio assoluto) per %.0f s"
                                       % MUTO_ATTESA_MAX_S)
                        return None
                    continue
                attesa += 1  # R-616-2: l'attesa conta ogni blocco, anche i rumori brevi
                if attesa >= max_attesa:
                    st["esito"] = "nessuna voce entro %.0f s" % attesa_s
                    return None
                continue
            presi.append(b)
            if dopo_parola:
                dal_la_parola += 1
                if dal_la_parola >= max_attesa:
                    dopo_parola = False
            if forte:
                silenzio = 0
                # V-2 ve #368 (2° giro): finché la richiesta non è confermata i blocchi forti
                # si contano anche dopo la tolleranza, così la voce che parte verso la fine
                # dei 5 s conferma la richiesta invece di farla scartare.
                if dopo_parola or not confermata:
                    forti_dopo += 1
                    if forti_dopo >= blocchi_per(INIZIO_VOCE_S):
                        dopo_parola = False
                        confermata = True
                continue
            forti_dopo = 0
            silenzio += 1
            if silenzio >= (max_attesa if dopo_parola else max_silenzio):
                break
        if not confermata:
            # difensivo (V-3 verifica esterna #555): l'unico chiamante con subito=True richiama
            # subito registra(), che riparte da zero, quindi oggi questo esito non arriva al log
            self.attesa_persa["esito"] = "dopo la parola solo un attimo di voce (non confermata)"
            return None
        return presi if voce else None

    def _motivo_perso(self) -> str:
        """Perché l'ultima `registra` non ha dato una richiesta: solo numeri (mai audio)."""
        st = getattr(self, "attesa_persa", None) or {}
        esito = st.get("esito") or "motivo sconosciuto"
        if not st.get("blocchi"):
            return esito
        soglia = self.voce_rms if self.voce_rms > 0 else 1.0
        return ("%s: %.1f s ascoltati, di cui %.1f s di silenzio assoluto, %d blocchi sopra "
                "la soglia della voce ma mai %d di fila, volume max %.1f× la soglia"
                % (esito, st["blocchi"] * SEC_BLOCCO, st.get("muti", 0) * SEC_BLOCCO,
                   st.get("forti", 0), blocchi_per(INIZIO_VOCE_S), st.get("max", 0.0) / soglia))

    def aspetta_voce(self) -> Optional[List[Blocco]]:
        """Finestra dopo la risposta: blocchi di inizio voce se parli entro
        `finestra_s` (INIZIO_VOCE_S di voce continua), altrimenti None."""
        if self.finestra_s <= 0:
            return None
        # coda dell'eco: i primi blocchi dopo la voce di Gas non aprono un turno
        for _ in range(blocchi_per(self.coda_eco_s) if self.coda_eco_s > 0 else 0):
            if self._prossimo() is None:
                return None
        self._sopra_finestra = 0   # V-1 ve #361: il conto riparte con la finestra
        di_fila: List[Blocco] = []
        da_parola: Optional[int] = None   # blocchi passati dall'ultima parola sentita
        for _ in range(blocchi_per(self.finestra_s)):
            b = self._prossimo()
            if b is None:
                return None
            if self._parola_nel_blocco(b):  # V-1 bot #341: il rilevatore resta acceso
                da_parola = 0
            elif da_parola is not None:
                da_parola += 1
                if da_parola > blocchi_per(PAROLA_VALIDA_S):
                    # parola troppo lontana dall'inizio della voce: non conta (R-680-2)
                    self.parola_nella_finestra = False
                    da_parola = None
            if rms(b) >= self.voce_rms:
                di_fila.append(b)
                if len(di_fila) >= blocchi_per(INIZIO_VOCE_S):
                    return di_fila
            else:
                di_fila = []
        return None

    def turno(self, blocchi: List[Blocco], seguito: bool = False) -> bool:
        """Invia la richiesta e riproduce la risposta: un MP3 intero, oppure (fetta 39)
        le frasi una dopo l'altra, ciascuna appena arriva. True se almeno un pezzo è
        stato suonato. Se la parola di attivazione arriva mentre Gas parla (fetta 41) la
        frase si ferma, la risposta si chiude (le frasi in fila si scartano e il server
        smette di sintetizzarle) e `self.interrotto` diventa True.
        Fetta 43 parte 2: `seguito` = turno nella finestra, senza parola. Se il server dice
        «fine» o «pausa», o se un turno di seguito non riesce, `self.chiudi` diventa True e
        la conversazione si chiude (senza bip nei turni di seguito)."""
        self.interrotto = False
        self.chiudi = False
        comando = ""
        # Velocità (notte del 9 nov): quanto passa da fine richiesta alla prima frase di Gas
        # (invio, server, prima frase pronta). Solo una riga INFO nel log dell'ascolto, per
        # misurare dal vero sul Mac dove si perde tempo; non cambia il comportamento.
        t0 = time.monotonic()
        try:
            self.sentito()  # subito, prima di server e cervello: «ho sentito»
        except Exception as e:  # §9: senza suono la richiesta parte lo stesso
            log.warning("suono «ho sentito» non riprodotto (%s)", type(e).__name__)
        try:
            esito = (self.invia_seguito if seguito else self.invia)(in_wav(blocchi))
            ok, risposta, motivo = esito[0], esito[1], esito[2]
            if len(esito) > 3 and esito[3] in COMANDI:
                comando = esito[3]
        except Exception as e:  # §9
            ok, risposta, motivo = False, None, f"errore ({type(e).__name__})"
        if comando == "fine":
            # Prova del 25/11: lo stesso «fine» arriva anche sul primo turno, quando la
            # trascrizione è vuota o una frase tipica di Whisper (richiesta troppo corta):
            # il log lo dice, invece di parlare di un seguito che non c'era.
            if seguito:
                log.info("turno di seguito non rivolto a Gas: chiudo la conversazione")
            else:
                log.info("richiesta scartata dal server (trascrizione vuota o non chiara, "
                         "di solito una richiesta troppo corta): torno in attesa")
            self.chiudi = True
            self._svuota()
            return False
        if comando == "pausa":
            log.info("pausa a voce: chiudo la conversazione")
            self.chiudi = True
        if not ok or not risposta:
            if seguito or comando == "pausa":
                # R-675-5-M2: un turno di seguito che non riesce (500 col forte spento, 429…)
                # chiude la conversazione in silenzio, mai bip a ripetizione.
                # R-679-3: la pausa muta (risposta giusta, senza voce) non è un errore ed è già
                # nel log; un errore vero si scrive sempre col suo motivo (R-707-3).
                if not (comando == "pausa" and ok):
                    log.warning("turno di seguito non riuscito: %s; chiudo la conversazione",
                                motivo)
                self.chiudi = True
            else:
                log.warning("turno non riuscito: %s", motivo)
                self._bip("errore")
            self._svuota()  # V-3 bot #323: il bip e l'audio rimasto non vanno al rilevatore
            return False
        pezzi = iter([risposta] if isinstance(risposta, (bytes, bytearray)) else risposta)
        suonati = 0
        interrompibile = True
        self._azzera()  # il rilevatore riparte pulito: ascolterà mentre Gas parla
        try:
            while True:
                try:
                    audio = next(pezzi)
                except StopIteration:
                    break
                except Exception as e:  # §9: risposta interrotta a metà
                    log.warning("risposta interrotta (%s)", type(e).__name__)
                    break
                if not audio:
                    continue
                if interrompibile and PAROLA_NEL_TESTO.search(getattr(pezzi, "testo", "") or ""):
                    interrompibile = False
                    log.info("la risposta contiene la parola di attivazione: niente "
                             "interruzione mentre Gas parla (eco delle casse)")
                suonati += 1
                if suonati == 1:
                    log.info("tempo: prima frase di Gas dopo %.2f s dalla fine della richiesta",
                             time.monotonic() - t0)
                try:
                    in_corso = self.riproduci(audio)
                except Exception as e:  # §9
                    log.warning("riproduzione fallita (%s)", type(e).__name__)
                    continue
                if self._ascolta_mentre_suona(in_corso, interrompibile=interrompibile):
                    self.interrotto = True
                    log.info("interrotto: parola di attivazione mentre Gas parlava")
                    break
        finally:
            chiudi = getattr(pezzi, "close", None)
            if chiudi is not None:  # la connessione si chiude: il server smette di sintetizzare
                try:
                    chiudi()
                except Exception as e:  # §9
                    log.warning("chiusura della risposta fallita (%s)", type(e).__name__)
            # Quello che il microfono ha sentito mentre Gas parlava è la sua voce:
            # non deve aprire un turno né attivare la parola.
            self._svuota()
        if suonati and getattr(pezzi, "errore_turno", False) is True:
            self._bip("errore")   # prima frase detta, poi il turno è fallito
        if suonati == 0:
            if seguito or comando == "pausa":
                if comando != "pausa":  # la pausa è già nel log
                    log.warning("turno di seguito senza voce: chiudo la conversazione")
                self.chiudi = True
            else:
                log.warning("turno non riuscito: risposta senza voce")
                self._bip("errore")
            self._svuota()
            return False
        return True

    def _ascolta_mentre_suona(self, in_corso: object, interrompibile: bool = True) -> bool:
        """Fetta 41: mentre la frase suona legge il microfono e cerca SOLO la parola di
        attivazione, con `soglia_interruzione`. True = parola sentita (frase fermata).
        `in_corso` è quello che dà `riproduci`: None se ha già suonato tutto (riproduzione
        bloccante), altrimenti un oggetto con `finita()` e `ferma()`. La frase si ferma
        sempre all'uscita (anche per un'eccezione), così afplay non resta acceso."""
        if in_corso is None:
            return False
        errori = 0
        # V-1 bot #371 e bot #378 V-1: la parola vale solo con `blocchi_interruzione`
        # blocchi di fila sopra soglia (3 di default): un picco isolato (voce di Gas o
        # stanza) non interrompe e non apre una richiesta. Il conto si azzera sotto soglia e
        # su errore.
        sopra = 0
        try:
            while True:
                try:
                    if in_corso.finita():  # type: ignore[attr-defined]
                        return False
                except Exception as e:  # §9: stato sconosciuto → la frase si ferma
                    log.warning("riproduzione: stato illeggibile (%s)", type(e).__name__)
                    return False
                b = self._prossimo()
                if b is None:
                    return False
                if self.soglia_interruzione is None or not interrompibile:
                    continue
                try:
                    punteggio = float(self.rilevatore(b))
                except Exception as e:  # §9: senza rilevatore Gas finisce di parlare
                    errori += 1
                    sopra = 0
                    if errori == 1:
                        log.warning("rilevatore in errore mentre Gas parla (%s)",
                                    type(e).__name__)
                    continue
                if punteggio >= self.soglia_interruzione:
                    sopra += 1
                    if sopra >= self.blocchi_interruzione:
                        return True
                else:
                    sopra = 0
        finally:
            try:
                in_corso.ferma()  # type: ignore[attr-defined]
            except Exception as e:  # §9
                log.warning("arresto della riproduzione fallito (%s)", type(e).__name__)

    def _voce_subito(self) -> Optional[List[Blocco]]:
        """Dopo la parola ascolta per `subito_s`: se c'è voce continua per SUBITO_VOCE_S
        (chi dice la richiesta d'un fiato) torna i blocchi letti, che aprono la richiesta;
        altrimenti None (si suona la conferma e quei blocchi si buttano).
        R-753-2-M1: se allo scadere la voce è appena partita, si continua a leggere finché
        non si decide (al massimo SUBITO_VOCE_S in più), così la conferma non le suona sopra."""
        if self.subito_s <= 0:
            return None
        servono = blocchi_per(SUBITO_VOCE_S)
        finestra = blocchi_per(self.subito_s)
        letti: List[Blocco] = []
        di_fila = 0
        while len(letti) < finestra or (di_fila and len(letti) < finestra + servono):
            b = self._prossimo()
            if b is None:
                return None
            letti.append(b)
            di_fila = di_fila + 1 if rms(b) >= self.voce_rms else 0
            if di_fila >= servono:
                return letti
        return None

    def _conferma_o_bip(self) -> None:
        """Fetta 42: dopo la parola Jarvis dice «Sì, signore?» (audio del server, in
        memoria); se non è pronto o qualcosa va storto, il bip di sempre. La conferma
        non si interrompe: è breve, e quello che il microfono sente intanto si butta."""
        try:
            audio = self.conferma()
        except Exception as e:  # §9
            log.warning("conferma non disponibile (%s)", type(e).__name__)
            audio = None
        if not audio:
            self._bip("ok")
            return
        try:
            in_corso = self.riproduci(audio)
        except Exception as e:  # §9
            log.warning("conferma non riprodotta (%s): bip", type(e).__name__)
            self._bip("ok")
            return
        self._ascolta_mentre_suona(in_corso, interrompibile=False)

    def _bip(self, tipo: str) -> None:
        try:
            self.bip(tipo)
        except Exception as e:  # §9
            log.warning("bip fallito (%s)", type(e).__name__)

    def _svuota(self) -> None:
        try:
            self.svuota()
        except Exception as e:  # §9
            log.warning("svuotamento del microfono fallito (%s)", type(e).__name__)

    def _azzera(self) -> None:
        try:
            self.azzera_rilevatore()
        except Exception as e:  # §9
            log.warning("azzeramento del rilevatore fallito (%s)", type(e).__name__)

    def conversazione(self) -> None:
        """Dopo la parola: «Sì, signore?» (o il bip), richiesta, risposta, poi la finestra
        per continuare."""
        if self.da_tasto:
            log.info("tasto: conversazione senza la parola di attivazione")
        else:
            log.info("parola di attivazione (punteggio %.2f, picchi corti scartati prima: %d)",
                     self.punteggio_parola, self.picchi_scartati)
        # col tasto niente «voce subito» (la parola non c'è): conferma o bip, poi la richiesta
        subito = None if self.da_tasto else self._voce_subito()
        if subito:
            # «Hey Jarvis, che ore sono» d'un fiato: niente conferma (coprirebbe la richiesta
            # e andrebbe buttata), si registra da qui. Non suona niente, quindi niente eco.
            log.info("voce subito dopo la parola: niente conferma, registro")
            richiesta = self.registra(subito, subito=True)
            if richiesta is None:
                # V-1 ve #368 (2° giro): richiesta brevissima («Hey Jarvis, pausa») o solo
                # la coda della parola: niente a Whisper, ma nemmeno silenzio. Si ripiega
                # su «Sì, signore?» e si ascolta di nuovo, così si sa che va ripetuta.
                log.info("dopo la parola solo un attimo di voce: chiedo con la conferma")
                self._conferma_o_bip()
                self._svuota()
                richiesta = self.registra()
        else:
            self._conferma_o_bip()
            self._svuota()  # il bip o la conferma non devono finire nella richiesta
            richiesta = self.registra()
        if richiesta is None:
            # Affidabilità (M1, 24-12): una richiesta persa dopo la parola dice SEMPRE perché
            log.info("richiesta persa dopo %s: %s",
                     "il tasto" if self.da_tasto else "la parola", self._motivo_perso())
        turni = 0
        seguito = False   # il primo turno viene dalla parola di attivazione
        while richiesta is not None:
            turni += 1
            # solo numeri (durata, voce, volume), mai l'audio: servono a tarare le soglie
            # quando una richiesta arriva corta o debole (prova del 10/11: 1,1 s → Whisper
            # ha capito «grazie»)
            volumi = [rms(b) for b in richiesta]
            forti = [v for v in volumi if v >= self.voce_rms]
            voce_s = len(forti) * SEC_BLOCCO
            picco = max(volumi, default=0.0)
            medio = sum(forti) / len(forti) if forti else 0.0
            # il volume come multiplo della soglia della voce (GAS_ASCOLTO_VOCE_RMS): dice
            # di quanto alzarla o abbassarla, e nel log non finisce nessun valore dell'audio
            log.info("richiesta registrata (%.1f s, voce %.1f s, volume medio %.1f× e max "
                     "%.1f× la soglia), invio%s", len(richiesta) * SEC_BLOCCO, voce_s,
                     medio / self.voce_rms if self.voce_rms > 0 else 0.0,
                     picco / self.voce_rms if self.voce_rms > 0 else 0.0,
                     " (di seguito)" if seguito else "")
            riuscito = self.turno(richiesta, seguito=seguito)
            if self.interrotto:
                # Fetta 41: come una parola nuova — bip, poi la nuova richiesta. I turni
                # NON ripartono da zero (R-668-1): se la voce di Gas dalle casse facesse
                # scattare la parola, le interruzioni di fila restano sotto max_turni.
                # R-757-1-M1: almeno UNA interruzione apre la nuova domanda anche coi turni di
                # seguito spenti (max_turni=1, default di main): «Hey Jarvis» detto mentre
                # Gas parla è la parola vera (soglia 0,8), non il parlato della stanza.
                if turni >= max(self.max_turni, TURNI_CON_INTERRUZIONE):
                    log.info("conversazione chiusa: tetto delle interruzioni raggiunto")
                    break
                self._azzera()
                self._bip("ok")
                self._svuota()
                seguito = False   # dopo la parola il turno non è «di seguito»
                richiesta = self.registra()
                if richiesta is None:  # R-1059S-2: anche dopo un'interruzione si dice perché
                    log.info("richiesta persa dopo l'interruzione: %s", self._motivo_perso())
                continue
            if self.chiudi or not riuscito:
                break
            if turni >= self.max_turni:
                log.info("conversazione chiusa: tetto dei turni senza ripetere la parola "
                         "raggiunto (GAS_VOICE_MAX_TURNI=%d)", self.max_turni)
                break
            self.parola_nella_finestra = False
            # R-680-1: il rilevatore ha appena sentito la voce di Gas (soglia dell'interruzione):
            # si azzera, così nella finestra (soglia normale, più bassa) quei residui non
            # valgono come parola.
            self._azzera()
            inizio = self.aspetta_voce()
            if inizio is None:
                # V-2 verifica esterna #555: il motivo vero (finestra spenta, microfono chiuso)
                if self.finestra_s <= 0:
                    log.info("conversazione chiusa: finestra di seguito spenta "
                             "(GAS_VOICE_FINESTRA=0)")
                elif getattr(self, "flusso_finito", False):
                    log.info("conversazione chiusa: il microfono si è chiuso nella finestra")
                else:
                    log.info("conversazione chiusa: nessuna voce nella finestra di %.0f s",
                             self.finestra_s)
                break
            richiesta = self.registra(
                inizio, rileva_parola=not self.parola_nella_finestra,
                max_s=REGISTRAZIONE_MAX_S if self.parola_nella_finestra else self.seguito_max_s)
            # V-1 bot #341: se nella finestra si è sentita la parola, il turno non è «di
            # seguito»: va al server senza X-Gas-Seguito, con gli strumenti e il tetto normale.
            seguito = not self.parola_nella_finestra
            if not seguito:
                log.info("parola di attivazione nella finestra: richiesta normale")
                # V-2 bot su a269c12: max_turni conta i turni «senza ripetere la parola»;
                # chi la ripete nella finestra riparte da zero (si incrementa al giro dopo).
                turni = 0
            if (seguito and richiesta is not None
                    and len(richiesta) >= blocchi_per(self.seguito_max_s)):
                # (a)+(b): parlato lungo senza parola = quasi sempre la stanza: non si invia
                log.info("parlato di %.0f s senza parola di attivazione: non lo invio, "
                         "chiudo la conversazione", self.seguito_max_s)
                break
        self._azzera()
        log.info("torno ad aspettare la parola di attivazione")

    def gira(self) -> None:
        """Ciclo principale: torna quando il flusso dei blocchi finisce."""
        if self.tasto is not None:
            # V-4 verifica esterna #555: un tasto premuto mentre il microfono non c'era (fra
            # un tentativo e l'altro) non apre una registrazione inattesa al ritorno
            self._spegni_tasto("prima che l'ascolto fosse pronto")
        while self.aspetta_parola():
            try:
                self.conversazione()
            except Exception as e:  # §9: un turno rotto non spegne l'ascolto
                log.warning("conversazione interrotta (%s)", type(e).__name__)
            finally:
                if self.tasto is not None:
                    # il tasto premuto durante la conversazione non ne apre un'altra, anche se
                    # la conversazione si è rotta (R-1062S-2)
                    self._spegni_tasto("durante la conversazione")

    def _spegni_tasto(self, quando: str) -> None:
        """Spegne il tasto; se era premuto lo dice nel log (V-2 verifica esterna #555 su
        d1b02482: una pressione scartata non sparisce in silenzio)."""
        if self.tasto is not None and self.tasto.premuto:
            self.tasto.premuto = False
            log.info("tasto premuto %s: ignorato (premilo di nuovo quando Gas aspetta)", quando)


# ─────────────────────────────────────────── parti vere (Mac) ──

class Tasto:
    """Fetta (c): il tasto premuto. R-1062S-1: il gestore del segnale fa SOLO un'assegnazione
    (niente Event né lock: un lock preso dal gestore mentre il ciclo lo tiene blocca l'ascolto
    per sempre). Lo legge e lo spegne il ciclo dell'ascolto; una pressione che arriva proprio
    fra la lettura e lo spegnimento si perde (si ripreme), mai uno stallo."""
    def __init__(self) -> None:
        self.premuto = False

    def premi(self, *_: object) -> None:
        self.premuto = True


def installa_tasto() -> Optional[Tasto]:
    """Fetta (c): SIGUSR1 preme il tasto, che apre una conversazione senza la parola. None se
    il segnale non c'è o non si può installare (§9: l'ascolto va lo stesso). Si installa come prima
    cosa in main (V-5 verifica esterna #555); prima di allora un SIGUSR1 ferma il processo e
    launchd lo riavvia (R-1062S-3)."""
    import signal
    sig = getattr(signal, "SIGUSR1", None)
    if sig is None:
        return None
    evento = Tasto()
    try:
        signal.signal(sig, evento.premi)
    except (ValueError, OSError) as e:
        log.warning("tasto non disponibile (%s): solo la parola di attivazione",
                    type(e).__name__)
        return None
    return evento


class _NienteRedirect(urllib.request.HTTPRedirectHandler):
    """R-615-2: nessun redirect, così il Bearer non va mai su un altro host."""
    def redirect_request(self, *a, **k):  # type: ignore[override]
        return None


# R-615-2: niente proxy di sistema (su macOS valgono anche per 127.0.0.1) e niente redirect.
_OPENER = urllib.request.build_opener(urllib.request.ProxyHandler({}), _NienteRedirect)


def _audio_da_base64(valore: object) -> Optional[bytes]:
    if not isinstance(valore, str) or not valore:
        return None
    return base64.b64decode(valore, validate=True)


class _Frasi:
    """Fetta 39: le frasi della risposta a pezzi, una alla volta (iteratore con `close`).
    Riserva della #336: `testo` è il testo intero della risposta («content» della prima
    riga), per sapere se Gas sta per dire la parola di attivazione."""

    def __init__(self, r) -> None:
        self.testo = ""
        # notte 11-12/11: il turno è fallito dopo che la prima frase era già partita in
        # anticipo (riga «errore_turno»): il chiamante suona il bip d'errore
        self.errore_turno = False
        self._gen = self._leggi(r)

    def __iter__(self) -> "_Frasi":
        return self

    def __next__(self) -> bytes:
        return next(self._gen)

    def close(self) -> None:
        self._gen.close()

    def _leggi(self, r) -> Iterator[bytes]:
        """Legge le righe JSON della risposta a pezzi (V7b) e dà l'MP3 di ogni frase appena
        la sua riga arriva. Si ferma su «fine», su «errore_voce» (il server ha smesso di
        sintetizzare) o a fine connessione. Una riga rotta o troppo lunga alza
        un'eccezione: il turno la prende (§9). La connessione si chiude sempre."""
        try:
            while True:
                riga = r.readline(RIGA_MAX + 1)
                if not riga:
                    return
                if len(riga) > RIGA_MAX:
                    raise ValueError("riga troppo lunga")
                riga = riga.strip()
                if not riga:
                    continue
                dati = json.loads(riga)
                if not isinstance(dati, dict):
                    raise ValueError("riga non valida")
                if not self.testo and isinstance(dati.get("content"), str):
                    self.testo = dati["content"]
                audio = _audio_da_base64(dati.get("audio"))
                if audio:
                    yield audio
                if dati.get("errore_voce"):
                    if dati.get("errore_turno"):
                        self.errore_turno = True
                        log.warning("turno fallito dopo la prima frase")
                    else:
                        log.warning("voce interrotta dal server a metà risposta")
                    return
                if dati.get("fine"):
                    return
        finally:
            r.close()


def _frasi_ndjson(r) -> _Frasi:
    """Fetta 39: le frasi della risposta a pezzi (vedi `_Frasi`)."""
    return _Frasi(r)


def _comando(r: object) -> str:
    """Fetta 43 parte 2: X-Gas-Comando della risposta, solo se è un comando conosciuto."""
    try:
        valore = (r.headers.get("X-Gas-Comando") or "").strip().lower()  # type: ignore[attr-defined]
    except Exception:
        return ""
    return valore if valore in COMANDI else ""


def apri_sessione(url: str, timeout: float = 10.0) -> Callable[[str], Tuple[int, Optional[Dict[str, Any]]]]:
    """R8 fetta 4: POST /voce/sessione col token lungo → (codice, JSON). Stesso opener (niente
    proxy né redirect: il token lungo non va mai su un altro host). 0 = rete (collegamento
    non riuscito); CODICE_SCADUTA = collegato ma il server non risponde entro `timeout`
    (bot #507 V-1 MEDIA: un server lento non è «rete giù», niente riapertura subito). `timeout` vale
    per ogni operazione del socket (collegamento, invio, ogni lettura), non in tutto: la
    scadenza TOTALE dell'apertura la mette SessioneVoce.token (APRI_TOTALE_S, bot #506 V-1)."""
    def _apri(token_lungo: str) -> Tuple[int, Optional[Dict[str, Any]]]:
        req = urllib.request.Request(f"{url}{PERCORSO_SESSIONE}", data=b"", method="POST",
                                     headers={"Authorization": f"Bearer {token_lungo}",
                                              "Content-Length": "0"})
        try:
            with _OPENER.open(req, timeout=timeout) as r:
                return r.status, corpo_json(r.read(4096))
        except urllib.error.HTTPError as e:
            e.close()
            return e.code, None
        except TimeoutError:
            # urllib avvolge in URLError ogni errore del collegamento e dell'invio: un
            # TimeoutError nudo viene dall'attesa della risposta, a collegamento riuscito
            return CODICE_SCADUTA, None
        except Exception:
            return 0, None
    return _apri


def chiudi_sessione(url: str, timeout: float = 3.0) -> Callable[[str], None]:
    """Bot #499 V-2: POST /voce/sessione/chiudi col token di SESSIONE (chiude solo quella).
    Stesso opener (niente proxy né redirect). Errori ignorati da SessioneVoce.chiudi."""
    def _chiudi(token_sessione: str) -> None:
        req = urllib.request.Request(f"{url}{PERCORSO_CHIUDI}", data=b"", method="POST",
                                     headers={"Authorization": f"Bearer {token_sessione}",
                                              "Content-Length": "0"})
        with _OPENER.open(req, timeout=timeout) as r:
            r.read(4096)
    return _chiudi


def _bearer(token: Union[str, SessioneVoce]) -> str:
    return token.token() if isinstance(token, SessioneVoce) else token


def _da_riprovare(token: Union[str, SessioneVoce], usato: str, codice: int) -> bool:
    """R8 fetta 4: 401 da ripetere UNA volta con un Bearer nuovo (SessioneVoce.da_riprovare)."""
    return codice == 401 and isinstance(token, SessioneVoce) and token.da_riprovare(usato)


def invia_al_server(url: str, token: Union[str, SessioneVoce], timeout: float,
                    formato: Optional[str] = None, seguito: bool = False) -> Invia:
    """POST /voice col WAV. Con un formato (default quello a pezzi, fetta 39) la
    risposta può essere a righe JSON (le frasi in fila), JSON con un solo audio, oppure
    audio/mpeg; senza formato solo audio/mpeg, come prima. Mai il token nei log.
    R8 fetta 4: `token` può essere una SessioneVoce (token di sessione, rinnovato da solo)."""
    formato = formato_richiesto() if formato is None else formato
    intestazioni = {
        "Content-Type": "audio/wav",
        "Accept": "audio/mpeg",
    }
    if formato:
        intestazioni["X-Gas-Formato"] = formato
    if seguito:  # fetta 43 parte 2: turno nella finestra, senza parola di attivazione
        intestazioni["X-Gas-Seguito"] = "1"

    def _invia(wav: bytes) -> Esito:
        for tentativo in range(2):
            usato = _bearer(token)
            req = urllib.request.Request(f"{url}/voice", data=wav, method="POST",
                                         headers={**intestazioni,
                                                  "Authorization": f"Bearer {usato}"})
            try:
                r = _OPENER.open(req, timeout=timeout)
                break
            except urllib.error.HTTPError as e:
                comando = _comando(e)
                e.close()
                if tentativo == 0 and _da_riprovare(token, usato, e.code):
                    continue
                return False, None, f"HTTP {e.code}", comando
            except Exception as e:  # rete, timeout
                if isinstance(token, SessioneVoce):
                    token.interrotta(usato, e)  # R-1008S-1: 401 a un audio lungo = connessione chiusa
                return False, None, f"server voce non raggiungibile ({type(e).__name__})", ""
        a_pezzi = False
        comando = _comando(r)
        try:
            tipo = (r.headers.get("Content-Type") or "").split(";")[0].strip().lower()
            if r.status != 200:
                return (False, None, f"risposta inattesa (HTTP {r.status}, {tipo or '?'})",
                        comando)
            if comando == "fine":  # V15: niente voce né testo, la conversazione si chiude
                return True, None, "", comando
            if tipo == "application/x-ndjson" and formato:
                a_pezzi = True  # la connessione resta aperta: la chiude _frasi_ndjson
                return True, _frasi_ndjson(r), "", comando
            if tipo.startswith("audio/"):
                return True, r.read(), "", comando
            if tipo == "application/json" and formato:
                dati = json.loads(r.read())
                audio = _audio_da_base64(dati.get("audio")) if isinstance(dati, dict) else None
                if audio:
                    return True, audio, "", comando
                return False, None, "risposta inattesa (senza voce)", comando
            return False, None, f"risposta inattesa (HTTP {r.status}, {tipo or '?'})", comando
        except Exception as e:  # corpo rotto o connessione caduta
            return False, None, f"risposta inattesa ({type(e).__name__})", comando
        finally:
            if not a_pezzi:
                r.close()
    return _invia


class RiproduzioneAfplay:
    """Fetta 41: una frase di Gas che suona con afplay in sottofondo, così intanto si
    ascolta il microfono. File temporaneo 0600 in una cartella propria, cancellato quando
    la frase finisce o si ferma (anche se afplay non parte)."""

    def __init__(self, audio: bytes, adesso: Callable[[], float] = time.monotonic) -> None:
        self._adesso = adesso
        self._cartella = tempfile.mkdtemp(prefix="gas-voce-")
        try:
            percorso = os.path.join(self._cartella, "risposta.mp3")
            fd = os.open(percorso, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
            with os.fdopen(fd, "wb") as f:
                f.write(audio)
            self._proc = subprocess.Popen(["afplay", percorso], stdout=subprocess.DEVNULL,
                                          stderr=subprocess.DEVNULL)
        except BaseException:
            shutil.rmtree(self._cartella, ignore_errors=True)
            raise
        self._inizio = adesso()

    def finita(self) -> bool:
        if self._proc.poll() is None and self._adesso() - self._inizio < RIPRODUZIONE_MAX_S:
            return False
        self.ferma()
        return True

    def ferma(self) -> None:
        """Ferma afplay (se suona ancora) e cancella il file. Si può chiamare più volte."""
        try:
            if self._proc.poll() is None:
                self._proc.terminate()
                try:
                    self._proc.wait(timeout=2)
                except subprocess.TimeoutExpired:
                    self._proc.kill()
                    self._proc.wait(timeout=2)
        finally:
            shutil.rmtree(self._cartella, ignore_errors=True)


def scarica_conferma(url: str, token: Union[str, SessioneVoce],
                     timeout: float = CONFERMA_TIMEOUT_S, _riprova: bool = True) -> Optional[bytes]:
    """Fetta 42: GET /voce/conferma → MP3 di «Sì, signore?», o None su QUALSIASI errore
    (HTTP 502/503, connessione chiusa dal server, timeout, tipo sbagliato, vuoto o troppo
    grande). Nessun redirect (il Bearer resta sull'host), mai il token nei log.
    R8 fetta 4: con una SessioneVoce, un 401 scarta la sessione e si riprova una volta."""
    usato = _bearer(token)
    req = urllib.request.Request(f"{url}{CONFERMA_PERCORSO}", method="GET", headers={
        "Authorization": f"Bearer {usato}", "Accept": "audio/mpeg"})
    try:
        with _OPENER.open(req, timeout=timeout) as r:
            tipo = (r.headers.get("Content-Type") or "").split(";")[0].strip().lower()
            if r.status != 200 or not tipo.startswith("audio/"):
                log.warning("conferma: risposta inattesa (HTTP %s, %s): bip", r.status,
                            tipo or "?")
                return None
            audio = r.read(CONFERMA_MAX_BYTE + 1)
    except urllib.error.HTTPError as e:
        e.close()
        if _riprova and _da_riprovare(token, usato, e.code):
            return scarica_conferma(url, token, timeout, _riprova=False)
        log.warning("conferma: HTTP %s dal server voce: bip", e.code)
        return None
    except Exception as e:  # rete, timeout, connessione chiusa a metà
        log.warning("conferma non scaricata (%s): bip", type(e).__name__)
        return None
    if not audio or len(audio) > CONFERMA_MAX_BYTE:
        log.warning("conferma: audio vuoto o troppo grande: bip")
        return None
    return audio


class Conferma:
    """Fetta 42: tiene in memoria l'audio di «Sì, signore?». Lo scarica in sottofondo
    (all'avvio e, se manca, dopo una richiesta, al più una volta ogni CONFERMA_RIPROVA_S),
    così l'attivazione non aspetta mai la rete: finché non c'è, si usa il bip."""

    def __init__(self, scarica: Callable[[], Optional[bytes]],
                 adesso: Callable[[], float] = time.monotonic,
                 in_sottofondo: bool = True) -> None:
        self._scarica = scarica
        self._adesso = adesso
        self._in_sottofondo = in_sottofondo
        self._audio: Optional[bytes] = None
        self._lock = threading.Lock()
        self._in_corso = False
        self._ultimo: Optional[float] = None
        self._avvia()

    def _avvia(self) -> None:
        with self._lock:
            if self._audio is not None or self._in_corso:
                return
            if self._ultimo is not None and self._adesso() - self._ultimo < CONFERMA_RIPROVA_S:
                return
            self._in_corso = True
            self._ultimo = self._adesso()
        if self._in_sottofondo:
            try:
                threading.Thread(target=self._prendi, name="gas-conferma",
                                 daemon=True).start()
            except Exception as e:  # §9 (R-671-5): si riprova al giro dopo
                log.warning("conferma: thread non avviato (%s)", type(e).__name__)
                with self._lock:
                    self._in_corso = False
        else:
            self._prendi()

    def _prendi(self) -> None:
        try:
            audio = self._scarica()
        except Exception as e:  # §9
            log.warning("conferma non scaricata (%s)", type(e).__name__)
            audio = None
        with self._lock:
            if audio:
                self._audio = audio
            self._in_corso = False

    def __call__(self) -> Optional[bytes]:
        with self._lock:
            audio = self._audio
        if audio is None:
            self._avvia()
        return audio


def conferma_attiva() -> bool:
    """Fetta 42: GAS_ASCOLTO_CONFERMA=0 → dopo la parola solo il bip."""
    return os.environ.get("GAS_ASCOLTO_CONFERMA", "").strip() != "0"


def riproduci_afplay(audio: bytes) -> RiproduzioneAfplay:
    """Avvia la frase di Gas e torna subito: il ciclo dell'ascolto la segue con `finita()`
    e la ferma con `ferma()` (fetta 41)."""
    return RiproduzioneAfplay(audio)


def suono_sentito(valore: Optional[str] = None) -> Optional[str]:
    """Il file del suono «ho sentito» da GAS_ASCOLTO_SENTITO, o None se spento o assente.
    Un nome vale solo se è un nome semplice (lettere, cifre, trattini): niente percorsi
    relativi; un percorso deve essere assoluto e un file che esiste."""
    v = (os.environ.get("GAS_ASCOLTO_SENTITO", "") if valore is None else valore).strip()
    if v.lower() in ("0", "no", "off", "false", "spento"):
        return None
    # V-2 ve #546: «acceso» come nelle altre variabili dell'ascolto (1/0) vale il Pop
    if not v or v.lower() in ("1", "on", "si", "sì", "yes", "true", "acceso"):
        v = SENTITO_PREDEFINITO
    if os.path.isabs(v):
        percorso = v
    elif re.fullmatch(r"[A-Za-z0-9_-]{1,40}", v):
        percorso = os.path.join(_SUONI_SISTEMA, f"{v}.aiff")
    else:
        log.warning("GAS_ASCOLTO_SENTITO non valido: suono «ho sentito» spento")
        return None
    if not os.path.isfile(percorso):
        # R-1074L-3: il motivo nel log (il valore lo sceglie l'operatore, niente segreti)
        log.warning("suono «ho sentito»: file %s non trovato, suono spento", percorso)
        return None
    return percorso


def suona_senza_aspettare(percorso: str) -> None:
    """Fa partire afplay e torna SUBITO (la richiesta parte intanto). Un thread lo aspetta
    al più SENTITO_MAX_S e poi lo ferma, così non restano processi."""
    proc = subprocess.Popen(["afplay", "-v", SENTITO_VOLUME, percorso],
                            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    def aspetta() -> None:
        try:
            proc.wait(timeout=SENTITO_MAX_S)
        except subprocess.TimeoutExpired:
            proc.kill()
            proc.wait()
    threading.Thread(target=aspetta, name="gas-sentito", daemon=True).start()


def sentito_dall_ambiente() -> Callable[[], None]:
    """Il callable da dare ad Ascolto: suona il suono «ho sentito», o non fa niente."""
    percorso = suono_sentito()
    if percorso is None:
        log.info("suono «ho sentito» spento")
        return lambda: None
    return lambda: suona_senza_aspettare(percorso)


def bip_di_sistema(tipo: str) -> None:
    suono = _BIP_OK if tipo == "ok" else _BIP_ERRORE
    if os.path.exists(suono):
        subprocess.run(["afplay", suono], check=False, timeout=5,
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


class Microfono:
    """Microfono con sounddevice (16 kHz, mono, int16, blocchi da 80 ms)."""

    def __init__(self) -> None:
        import sounddevice as sd  # solo sul Mac: clients/voice/requirements-ascolto.txt
        self._sd = sd
        self._stream = sd.InputStream(samplerate=FREQ, channels=1, dtype="int16",
                                      blocksize=BLOCCO)
        self._stream.start()

    def blocchi(self) -> Iterator[Blocco]:
        while True:
            dati, _ = self._stream.read(BLOCCO)
            yield dati[:, 0]

    def svuota(self) -> None:
        n = self._stream.read_available
        if n > 0:
            self._stream.read(n)

    def chiudi(self) -> None:
        try:
            self._stream.stop()
            self._stream.close()
        except Exception:
            pass


@dataclass
class Verifica:
    """Stato della verifica della voce (custom verifier di openWakeWord) deciso all'avvio."""
    stato: str = "assente"          # attiva | assente | spenta | non caricata
    persone: int = 0                # persone registrate (dal .json accanto al file)
    percorso: Optional[Path] = None
    soglia_base: float = SOGLIA_BASE_PREDEFINITA
    motivo: str = ""

    @property
    def attiva(self) -> bool:
        return self.stato == "attiva"

    def descrivi(self) -> str:
        if self.attiva:
            persone = ("%d person%s" % (self.persone, "a" if self.persone == 1 else "e")
                       if self.persone else "persone non note")
            return "attiva (%s, soglia base %.2f)" % (persone, self.soglia_base)
        if self.stato == "non caricata":
            return "non caricata (%s): ascolto senza verifica" % (self.motivo or "errore")
        return self.stato


def percorso_verificatore(modello: str, radice: Optional[Path] = None) -> Optional[Path]:
    """Il file del verificatore per `modello`, SOLO dentro CARTELLA_VERIFICA della root di
    Gas e solo per un nome di modello semplice (lettere minuscole, cifre, «_»): niente
    percorsi presi dall'ambiente, perché il file si carica con pickle. None = nome non
    ammesso."""
    if not _NOME_MODELLO_SEMPLICE.fullmatch(modello or ""):
        return None
    return (radice or _GAS_ROOT) / CARTELLA_VERIFICA / ("%s_verifier.pkl" % modello)


def _file_fidato(p: Path) -> Optional[str]:
    """Motivo per NON caricare il file con pickle: deve essere un file normale (non un
    collegamento) tuo, che nessun altro può scrivere, in una cartella tua che nessun altro
    può scrivere. None = va bene."""
    try:
        if p.is_symlink() or not p.is_file():
            return "non è un file normale"
        for q in (p, p.parent):
            st = q.stat()
            if hasattr(os, "getuid") and st.st_uid != os.getuid():
                return "%s non è tuo" % q.name
            if st.st_mode & 0o022:
                return "%s scrivibile da altri" % q.name
    except OSError as e:
        return type(e).__name__
    return None


def _persone_registrate(p: Path) -> int:
    """Persone del verificatore, dal .json scritto da scripts/voce/registra_voce.py
    (0 = non si sa; mai un errore)."""
    try:
        dati = json.loads(p.with_suffix(".json").read_text(encoding="utf-8"))
        persone = dati.get("persone") if isinstance(dati, dict) else None
        return len(persone) if isinstance(persone, list) else 0
    except (OSError, ValueError):
        return 0


def _modelli_pronti() -> set:
    """Nomi dei modelli pronti di openWakeWord (vuoto se il pacchetto non c'è: allora
    nessun nome è «pronto» e un nostro modello senza file ripiega su hey_jarvis)."""
    try:
        import openwakeword
        nomi = set(getattr(openwakeword, "MODELS", {}) or {})
        # R-866-1: anche i nomi dei file con la versione (alexa_v0.1, hey_jarvis_v0.1)
        try:
            for p in openwakeword.get_pretrained_model_paths("onnx"):
                nomi.add(os.path.splitext(os.path.basename(p))[0])
        except Exception:
            pass
        return nomi
    except Exception:
        return set()


_AVVISI_DATI: set = set()


def _avvisa_una_volta(formato: str, *argomenti: Any) -> None:
    """R-864-2: modello_della_parola si chiama all'avvio dal rilevatore e dal log di
    «ascolto pronto»: lo stesso avviso di ripiego si scrive una volta sola."""
    testo = formato % argomenti
    if testo not in _AVVISI_DATI:
        _AVVISI_DATI.add(testo)
        log.warning(testo)


def modello_della_parola(modello: str, radice: Optional[Path] = None) -> str:
    """Cosa passare a openWakeWord: il file .gas_voce/modelli/<modello>.onnx se c'è ed è
    fidato (modello addestrato da noi); se c'è ma non è fidato, hey_jarvis; se non c'è,
    il nome così com'è quando è un modello pronto, altrimenti hey_jarvis. Un nome non
    semplice (un percorso, maiuscole, vuoto) dà hey_jarvis: mai un file preso dall'ambiente.
    openWakeWord chiama il modello col nome del file senza .onnx, cioè `modello`: le
    previsioni e il verificatore restano sotto lo stesso nome."""
    if not _NOME_MODELLO_SEMPLICE.fullmatch(modello or ""):
        if modello in _modelli_pronti():
            # V-1 bot #407: un modello pronto col nome esatto del suo file (con la
            # versione, es. alexa_v0.1) passa com'è. V-1 bot su 0d433dfc: solo per i nomi
            # non semplici, così un nostro file con un nome semplice resta la prima scelta.
            return modello
        # V-1 bot #405 (f51a58c7): un percorso o un nome strano preso dall'ambiente non
        # arriva a openWakeWord: si ripiega sul modello pronto, l'ascolto resta acceso.
        _avvisa_una_volta("modello della parola: nome non valido in GAS_ASCOLTO_MODELLO "
                          "(%r: solo lettere minuscole, cifre e _): uso %s",
                          modello[:60], MODELLO_DI_RISERVA)
        return MODELLO_DI_RISERVA
    p = (radice or _GAS_ROOT) / CARTELLA_MODELLI / ("%s.onnx" % modello)
    try:
        assente = not (p.exists() or p.is_symlink())
    except OSError:
        assente = True
    if assente:
        # V-4 ve #405: un nostro modello senza file (installa.sh non rieseguito) non è un
        # modello pronto e openWakeWord si fermerebbe: si ripiega, l'ascolto resta acceso.
        if modello in _modelli_pronti() or modello == MODELLO_DI_RISERVA:
            return modello
        _avvisa_una_volta("modello della parola: %s non c'è in %s: uso %s",
                    p.name, CARTELLA_MODELLI, MODELLO_DI_RISERVA)
        return MODELLO_DI_RISERVA
    motivo = _file_fidato(p)
    if motivo:
        # R-854-2: il nome nudo non è un modello pronto e openWakeWord si fermerebbe:
        # si ripiega sul modello pronto, così l'ascolto resta acceso (§9).
        _avvisa_una_volta("modello della parola: %s non caricato (%s): uso %s",
                    p.name, motivo, MODELLO_DI_RISERVA)
        return MODELLO_DI_RISERVA
    return str(p)


def descrivi_modello(modello: str, usato: str) -> str:
    """R-855-1: per il log di avvio, il modello davvero in uso (`usato`, il risultato di
    modello_della_parola: file nostro o ripiego), non solo quello chiesto nel .env.
    R-864-2: riceve il risultato già calcolato, così l'avviso del ripiego non si ripete."""
    if usato == modello:
        return modello
    if usato == MODELLO_DI_RISERVA:
        # R-ve407-3 / V-1 bot su f8f1f66b: il nome chiesto viene dal .env e può avere
        # caratteri di controllo: %r e 60 caratteri, come l'avviso di ripiego
        return "%s (chiesto %r, non disponibile: ripiego)" % (usato, modello[:60])
    return "%s (dal file %s)" % (modello, Path(usato).name)


def nome_pulito(valore: str) -> str:
    """R-864-1: il nome di un modello come lo scrive l'operatore nel .env («Hey Jarvis»)
    pulito come lo cerca openWakeWord (hey_jarvis): minuscole, spazi → «_»."""
    return re.sub(r"\s+", "_", (valore or "").strip().lower())


def nome_in_uso(modello: str, usato: str) -> str:
    """Il nome del modello davvero in uso, dato il risultato di modello_della_parola: col
    ripiego è hey_jarvis, altrimenti il nome chiesto. Su questo nome si cercano la verifica
    della voce e la marca della soglia (V-1 bot su f66ab867, R-405-1)."""
    return MODELLO_DI_RISERVA if usato == MODELLO_DI_RISERVA else modello


def verifica_della_voce(modello: str, radice: Optional[Path] = None) -> Verifica:
    """Decide se usare la verifica della voce: «spenta» con GAS_ASCOLTO_VERIFICA=0,
    «assente» se il file non c'è (o il modello non ha un nome semplice), «non caricata»
    se il file non è fidato, altrimenti «attiva». Non carica niente: lo fa
    `rilevatore_con_verifica`."""
    soglia_base = _numero("GAS_ASCOLTO_SOGLIA_BASE", SOGLIA_BASE_PREDEFINITA, 0.05, 0.9)
    if os.environ.get("GAS_ASCOLTO_VERIFICA", "").strip() == "0":
        return Verifica("spenta", soglia_base=soglia_base)
    p = percorso_verificatore(modello, radice)
    try:
        if p is None or not (p.exists() or p.is_symlink()):
            return Verifica("assente", soglia_base=soglia_base)
    except OSError as e:
        # R-804-2: .gas_voce non attraversabile (PermissionError su Python 3.11/3.12):
        # l'ascolto parte lo stesso, senza verifica (§9: mai fermo all'avvio)
        log.warning("verifica della voce: cartella illeggibile (%s): ascolto senza verifica",
                    type(e).__name__)
        return Verifica("non caricata", percorso=p, soglia_base=soglia_base,
                        motivo=type(e).__name__)
    motivo = _file_fidato(p)
    if motivo:
        log.warning("verifica della voce: %s non caricato (%s): ascolto senza verifica",
                    p.name, motivo)
        return Verifica("non caricata", percorso=p, soglia_base=soglia_base, motivo=motivo)
    return Verifica("attiva", persone=_persone_registrate(p), percorso=p,
                    soglia_base=soglia_base)


def rilevatore_openwakeword(modello: str, verificatore: Optional[Path] = None,
                            soglia_base: float = SOGLIA_BASE_PREDEFINITA,
                            fasi: int = 1
                            ) -> Tuple[Callable[[Blocco], float], Callable[[], None]]:
    """(punteggio del blocco, azzera) col modello pronto di openWakeWord, in locale.
    Con `verificatore` (percorso già controllato da `verifica_della_voce`): quando il
    modello arriva a `soglia_base` il punteggio del blocco diventa la probabilità del
    verificatore (openwakeword/model.py, predict); sotto resta quello del modello.
    `fasi` > 1: altrettanti modelli sulla stessa voce, sfalsati di BLOCCO/fasi campioni
    (ritardo massimo < 80 ms); il punteggio è il massimo. Il punteggio di «Hey Jarvis»
    cambia molto con la posizione della parola sulla griglia da 80 ms (simulazione del
    23/11: stessa clip da 0,06 a 0,48), e la griglia del microfono è casuale."""
    import numpy as np
    from openwakeword.model import Model
    sorgente = modello_della_parola(modello)

    def nuovo() -> Any:
        if verificatore is None:
            return Model(wakeword_models=[sorgente], inference_framework="onnx")
        return Model(wakeword_models=[sorgente], inference_framework="onnx",
                     custom_verifier_models={modello: str(verificatore)},
                     custom_verifier_threshold=soglia_base)
    fasi = max(1, int(fasi))
    modelli = [nuovo() for _ in range(fasi)]
    coda = [np.zeros(2 * BLOCCO, dtype=np.int16) if fasi > 1 else None]

    def punteggio(b: Blocco) -> float:
        x = np.asarray(b, dtype=np.int16)
        if fasi == 1:
            risultati = modelli[0].predict(x)
            return float(max(risultati.values())) if risultati else 0.0
        c = np.concatenate([coda[0], x])[-2 * BLOCCO:]
        coda[0] = c
        meglio = 0.0
        for f, m in enumerate(modelli):
            ritardo = f * BLOCCO // fasi
            pezzo = c[len(c) - BLOCCO - ritardo: len(c) - ritardo]
            risultati = m.predict(pezzo)
            if risultati:
                meglio = max(meglio, float(max(risultati.values())))
        return meglio

    def azzera() -> None:
        for m in modelli:
            m.reset()
        if fasi > 1:
            coda[0] = np.zeros(2 * BLOCCO, dtype=np.int16)
    return punteggio, azzera


def rilevatore_con_verifica(modello: str, verifica: Verifica, fasi: int = 1
                            ) -> Tuple[Callable[[Blocco], float], Callable[[], None]]:
    """Il rilevatore con la verifica della voce se è attiva; se il file non si carica
    (rotto, versione diversa di scikit-learn…) avviso nel log, `verifica` passa a «non
    caricata» e si continua senza (§9: mai un crash per la verifica)."""
    extra: Dict[str, Any] = {"fasi": fasi} if fasi > 1 else {}
    if verifica.attiva:
        try:
            return rilevatore_openwakeword(modello, verificatore=verifica.percorso,
                                           soglia_base=verifica.soglia_base, **extra)
        except ImportError as e:
            if e.name in ("numpy", "openwakeword", "openwakeword.model"):
                raise   # manca openWakeWord stesso: non è colpa della verifica (main lo dice)
            log.warning("verifica della voce: file non caricato (%s): ascolto senza verifica",
                        type(e).__name__)
            verifica.stato, verifica.motivo = "non caricata", type(e).__name__
        except Exception as e:  # §9
            log.warning("verifica della voce: file non caricato (%s): ascolto senza verifica",
                        type(e).__name__)
            verifica.stato, verifica.motivo = "non caricata", type(e).__name__
    # R-819-1: il filtro non si è caricato (o non c'è): senza filtro le 4 fasi alzano i
    # falsi (V-2 bot #400), quindi 1 fase, salvo GAS_ASCOLTO_FASI esplicita nel .env
    if not (os.environ.get("GAS_ASCOLTO_FASI") or "").strip():
        extra = {}
    return rilevatore_openwakeword(modello, **extra)


def _modello_noto(nome: str, radice: Optional[Path] = None) -> bool:
    """R-891VI-1: `nome` è un modello che esiste: un modello pronto, hey_jarvis, un modello
    consegnato nel repo (clients/voice/modelli/<nome>.onnx, es. ehi_jarvis_it) o un file
    .gas_voce/modelli/<nome>.onnx. Si guarda solo se il file c'è, non lo si carica; ogni
    controllo ha il suo try (N-892VI-2: .gas_voce non attraversabile non salta il repo).
    Mai un errore."""
    if nome == MODELLO_DI_RISERVA or nome in _modelli_pronti():
        return True
    if not _NOME_MODELLO_SEMPLICE.fullmatch(nome or ""):
        return False
    for p in (_HERE / "modelli" / ("%s.onnx" % nome),
              (radice or _GAS_ROOT) / CARTELLA_MODELLI / ("%s.onnx" % nome)):
        try:
            if p.exists():
                return True
        except OSError:
            continue
    return False


def soglia_della_parola(modello: str = MODELLO_DI_RISERVA) -> float:
    """GAS_ASCOLTO_SOGLIA nei limiti per il modello in uso `modello`, o la predefinita.
    R-405-1 / V-1 bot su 05df3ae7: installa.sh scrive la soglia 0.5 del modello italiano con
    accanto GAS_ASCOLTO_SOGLIA_PER=ehi_jarvis_it; quella soglia vale solo con quel modello in
    uso. Col ripiego su hey_jarvis, o tornando a hey_jarvis a mano, vale la predefinita 0,7
    (hey_jarvis a 0,5 fa più falsi: parlato 33,9 → 37,9 all'ora, TV 54 → 62). Una soglia
    senza marca è scelta a mano e vale per qualunque modello. Si usa una variabile e non un
    commento nel .env: i commenti li toglie il caricamento del .env (gas._carica_dotenv),
    leggerli vorrebbe dire un secondo lettore del .env, con regole sue (prima riga, shell
    che vince, virgolette) da tenere uguali; la variabile passa dallo stesso caricamento e
    vale anche dalla shell."""
    per = nome_pulito(os.environ.get("GAS_ASCOLTO_SOGLIA_PER") or "")
    scelta = (os.environ.get("GAS_ASCOLTO_SOGLIA") or "").strip()
    if per and scelta and per != modello:
        try:
            numero = math.isfinite(float(scelta))
        except ValueError:
            numero = False
        if numero:
            # V-1 ve #422: una marca sbagliata (un refuso) vale «un altro modello»; solo in
            # quel caso l'avviso dice cosa scrivere. Niente consiglio (R-891VI-1, N-892VI-1):
            # - nel ripiego (modello in uso diverso da quello chiesto): la soglia è per il
            #   modello chiesto e non va spostata su hey_jarvis, refuso o no;
            # - se la marca nomina un modello che esiste (l'italiano lasciato a mano).
            chiesto = nome_pulito(os.environ.get("GAS_ASCOLTO_MODELLO") or MODELLO_DI_RISERVA)
            consiglio = ("" if modello != chiesto or _modello_noto(per) else
                         ". Se la soglia è per %s, scrivi GAS_ASCOLTO_SOGLIA_PER=%s"
                         % (modello, modello))
            _avvisa_una_volta("GAS_ASCOLTO_SOGLIA=%r è per %r (GAS_ASCOLTO_SOGLIA_PER) e il "
                              "modello in uso è %s: uso la soglia predefinita %.2f%s",
                              scelta[:20], per[:60], modello, SOGLIA_PREDEFINITA, consiglio)
        # V-2 ve #422: una soglia che non è un numero non vale comunque (predefinita, come
        # _numero), senza l'avviso «è per …», che sarebbe fuorviante
        return SOGLIA_PREDEFINITA
    return _numero("GAS_ASCOLTO_SOGLIA", SOGLIA_PREDEFINITA, 0.05, 0.99)


def _rilevatore_del_modello(modello: str
                            ) -> Tuple[Verifica, Callable[[Blocco], float], Callable[[], None]]:
    """Verifica della voce, fasi e rilevatore per il modello in uso `modello` (il nome
    dato da nome_in_uso: col ripiego hey_jarvis, così vale il filtro di hey_jarvis)."""
    verifica = verifica_della_voce(modello)
    punteggio, azzera = rilevatore_con_verifica(modello, verifica,
                                                fasi=fasi_predefinite(verifica))
    return verifica, punteggio, azzera


def _regolazioni(verifica: Optional[Verifica] = None,
                 modello: str = MODELLO_DI_RISERVA) -> Dict[str, Any]:
    """Le regolazioni dell'ascolto lette una volta dal .env/ambiente, nei limiti. Con la
    verifica della voce attiva la soglia della parola è GAS_ASCOLTO_SOGLIA_VERIFICA (una
    probabilità del verificatore), mai sotto la soglia base; anche quella dell'interruzione
    non scende sotto la base (sotto, il punteggio NON è verificato). Senza verifica vale
    soglia_della_parola del modello in uso `modello`."""
    interruzione = soglia_interruzione()
    blocchi_interruzione = BLOCCHI_INTERRUZIONE_PREDEFINITO
    if verifica is not None and verifica.attiva:
        soglia = max(_numero("GAS_ASCOLTO_SOGLIA_VERIFICA", SOGLIA_VERIFICA_PREDEFINITA,
                             0.05, 0.99), verifica.soglia_base)
        if interruzione is not None:
            if not (os.environ.get("GAS_ASCOLTO_SOGLIA_INTERRUZIONE") or "").strip():
                interruzione = soglia
            interruzione = max(interruzione, verifica.soglia_base)
        blocchi_interruzione = BLOCCHI_INTERRUZIONE_VERIFICA
    else:
        soglia = soglia_della_parola(modello)
    return {
        "soglia": soglia,
        "blocchi_parola": int(_numero("GAS_ASCOLTO_BLOCCHI_PAROLA",
                                      BLOCCHI_PAROLA_PREDEFINITO, 1, 5)),
        "voce_rms": _numero("GAS_ASCOLTO_VOCE_RMS", VOCE_RMS_PREDEFINITO, 10, 30000),
        "silenzio_s": _numero("GAS_ASCOLTO_SILENZIO", 0.8, 0.2, 5),
        "finestra_s": _finestra_dall_ambiente(),
        "seguito_max_s": _numero("GAS_VOICE_SEGUITO_MAX", SEGUITO_MAX_PREDEFINITO_S,
                                 3, REGISTRAZIONE_MAX_S),
        "max_turni": int(_numero("GAS_VOICE_MAX_TURNI", MAX_TURNI_PREDEFINITO, 1, 50)),
        "soglia_interruzione": interruzione,
        "blocchi_interruzione": int(_numero("GAS_ASCOLTO_BLOCCHI_INTERRUZIONE",
                                            blocchi_interruzione, 1, 5)),
    }


def _scrivi_regolazioni(r: Dict[str, Any], verifica: Optional[Verifica] = None) -> None:
    """V-1 bot #371 su 5b27586: all'avvio il log dice i valori IN USO (il .env vince sui
    predefiniti: una GAS_ASCOLTO_SOGLIA=0.6 rimasta nel .env annulla la soglia 0,7), e
    avvisa quando il .env rende la parola più facile dei predefiniti. Dice anche lo stato
    della verifica della voce: con la verifica attiva la soglia è quella della verifica."""
    verifica = verifica or Verifica()
    interr = r["soglia_interruzione"]
    log.info("regolazioni in uso: soglia %.2f, blocchi di fila %d, turni %d, finestra %g s, "
             "interruzione %s, voce %g, verifica della voce %s", r["soglia"],
             r["blocchi_parola"], r["max_turni"],
             r["finestra_s"], "spenta" if interr is None else "%.2f su %d blocchi"
             % (interr, r.get("blocchi_interruzione", BLOCCHI_INTERRUZIONE_PREDEFINITO)),
             r["voce_rms"], verifica.descrivi())
    piu_facile = []
    if verifica.attiva:
        if r["soglia"] < SOGLIA_VERIFICA_PREDEFINITA:
            piu_facile.append("GAS_ASCOLTO_SOGLIA_VERIFICA=%g (predefinito %g)"
                              % (r["soglia"], SOGLIA_VERIFICA_PREDEFINITA))
        if (os.environ.get("GAS_ASCOLTO_SOGLIA") or "").strip():
            log.info("GAS_ASCOLTO_SOGLIA non conta con la verifica della voce attiva: vale "
                     "GAS_ASCOLTO_SOGLIA_VERIFICA (%.2f)", r["soglia"])
    elif r["soglia"] < SOGLIA_PREDEFINITA:
        piu_facile.append("GAS_ASCOLTO_SOGLIA=%g (predefinito %g)"
                          % (r["soglia"], SOGLIA_PREDEFINITA))
    if r["blocchi_parola"] < BLOCCHI_PAROLA_PREDEFINITO:
        piu_facile.append("GAS_ASCOLTO_BLOCCHI_PAROLA=%d (predefinito %d)"
                          % (r["blocchi_parola"], BLOCCHI_PAROLA_PREDEFINITO))
    # R-815-2: col filtro della voce attivo il predefinito dei blocchi d'interruzione è 1
    blocchi_int_pred = (BLOCCHI_INTERRUZIONE_VERIFICA if verifica is not None
                        and verifica.attiva else BLOCCHI_INTERRUZIONE_PREDEFINITO)
    if r.get("blocchi_interruzione", blocchi_int_pred) < blocchi_int_pred and \
            (os.environ.get("GAS_ASCOLTO_BLOCCHI_INTERRUZIONE") or "").strip():
        piu_facile.append("GAS_ASCOLTO_BLOCCHI_INTERRUZIONE=%d (predefinito %d)"
                          % (r["blocchi_interruzione"], blocchi_int_pred))
    if r["max_turni"] > MAX_TURNI_PREDEFINITO:
        piu_facile.append("GAS_VOICE_MAX_TURNI=%d (predefinito %d)"
                          % (r["max_turni"], MAX_TURNI_PREDEFINITO))
    if piu_facile:
        log.warning("il .env rende l'ascolto più facile dei predefiniti: %s — toglile se "
                    "Jarvis risponde quando non lo chiami", ", ".join(piu_facile))


def main() -> int:
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    # V-5 verifica esterna #555: il gestore del tasto prima di tutto (caricamento dei modelli
    # compreso), così un SIGUSR1 nei primi secondi non ferma l'ascolto
    tasto = installa_tasto()
    _carica_dotenv(_GAS_ROOT)
    token = os.environ.get("GAS_VOICE_TOKEN", "").strip()
    if not token:
        log.error("GAS_VOICE_TOKEN non configurato (.env): l'ascolto non parte.")
        return 1
    url = url_del_server()
    motivo = url_valido(url)
    if motivo:
        log.error("GAS_VOICE_URL: %s — l'ascolto non parte.", motivo)
        return 1
    # R-864-1: «Hey Jarvis» o «hey jarvis» nel .env valgono hey_jarvis (filtro compreso)
    chiesto = nome_pulito(os.environ.get("GAS_ASCOLTO_MODELLO") or "hey_jarvis")
    usato = modello_della_parola(chiesto)
    # V-1 bot su f66ab867: verifica della voce, fasi e soglia sul modello davvero in uso
    modello = nome_in_uso(chiesto, usato)
    try:
        try:
            verifica, punteggio, azzera = _rilevatore_del_modello(modello)
        except Exception as e:
            if modello == MODELLO_DI_RISERVA or isinstance(e, ImportError):
                raise   # niente di meglio su cui ripiegare, o manca openWakeWord stesso
            # R-867-1: un modello che openWakeWord non carica (modello pronto non scaricato,
            # file rotto, versione di onnxruntime diversa) non ferma l'ascolto (§9)
            _avvisa_una_volta("modello della parola: %r non si carica (%s): uso %s",
                              chiesto[:60], type(e).__name__, MODELLO_DI_RISERVA)
            usato = modello = MODELLO_DI_RISERVA
            verifica, punteggio, azzera = _rilevatore_del_modello(modello)
    except Exception as e:
        log.error("openWakeWord non pronto (%s): installa con scripts/voce/installa.sh.",
                  type(e).__name__)
        return 1
    timeout = _numero("GAS_VOICE_TIMEOUT", 600, 5, 3600)
    # R8 fetta 4: il token lungo serve solo ad aprire la sessione (POST /voce/sessione)
    sessione = SessioneVoce(token, apri_sessione(url))
    atexit.register(sessione.chiudi, chiudi_sessione(url))  # bot #499 V-2, best-effort
    # launchd ferma l'ascolto col SIGTERM (e la finestra del Terminale chiusa col SIGHUP, se
    # lanciato a mano): diventa un Ctrl-C, così atexit chiude la sessione. Installato dentro il
    # try: un segnale appena dopo l'installazione esce comunque dalla strada ordinata
    sigterm = None
    try:
        sigterm = segnali_uscita_come_ctrl_c()
        invia = invia_al_server(url, sessione, timeout)
        invia_seguito = invia_al_server(url, sessione, timeout, seguito=True)
        conferma: Callable[[], Optional[bytes]] = lambda: None
        if conferma_attiva():
            try:
                conferma = Conferma(lambda: scarica_conferma(url, sessione))
            except Exception as e:  # §9 (R-671-5): senza conferma resta il bip
                log.warning("conferma non avviata (%s): solo bip", type(e).__name__)
        sentito = sentito_dall_ambiente()
        if tasto is not None:
            log.info("tasto pronto: launchctl kill SIGUSR1 gui/$(id -u)/com.gas.ascolto apre "
                     "una conversazione senza la parola")
        log.info("ascolto pronto: parola «%s», server %s", descrivi_modello(chiesto, usato), url)
        log.info("verifica della voce: %s", verifica.descrivi())
        regolazioni = _regolazioni(verifica, modello)
        _scrivi_regolazioni(regolazioni, verifica)
        while True:
            mic = None
            try:
                mic = Microfono()
                Ascolto(mic.blocchi(), punteggio, invia, riproduci_afplay, bip_di_sistema,
                        svuota=mic.svuota, azzera_rilevatore=azzera,
                        coda_eco_s=CODA_ECO_S, subito_s=SUBITO_S,
                        invia_seguito=invia_seguito, conferma=conferma,
                        sentito=sentito, tasto=tasto, **regolazioni).gira()
            except Exception as e:  # §9: microfono staccato o simili → si riprova
                log.warning("microfono non disponibile (%s): riprovo tra %d s",
                            type(e).__name__, int(RIPROVA_MICROFONO_S))
            finally:
                if mic is not None:
                    mic.chiudi()
            time.sleep(RIPROVA_MICROFONO_S)
    except KeyboardInterrupt:  # Ctrl-C, SIGTERM (launchd) o SIGHUP, anche fuori dal giro
        return 0
    finally:
        rimetti_segnali_uscita(sigterm)


if __name__ == "__main__":
    sys.exit(main())
