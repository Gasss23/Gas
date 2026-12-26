"""
HTTP voice endpoint per GAS — FASE 3, Fette 1+2+3.

Endpoint: POST /voice
  Body (testo):  JSON {"prompt": "<testo>"}
  Body (audio):  Content-Type audio/* oppure multipart/form-data con campo 'file'
  Auth:    Header "Authorization: Bearer <token>"

  Output testo (default):
    200:   JSON {"content": "<risposta>"}

  Output audio (se Accept: audio/mpeg o Accept: audio/*):
    200:   byte MP3 grezzi (Content-Type: audio/mpeg)
    502:   JSON {"error": "<msg>"}  — errore ElevenLabs (rete/quota)
    503:   JSON {"error": "<msg>"}  — TTS non disponibile (ELEVENLABS_API_KEY assente)

  Codici errore comuni:
    400:   JSON {"error": "<msg>"}  — prompt mancante/JSON invalido / audio vuoto o invalido
    401:   JSON {"error": "Unauthorized"}
    502:   JSON {"error": "<msg>"}  — errore Groq STT o ElevenLabs TTS (rete/quota)
    503:   JSON {"error": "<msg>"}  — STT/TTS non disponibile (chiave assente)
    500:   JSON {"error": "<msg>"}  — errore pipeline o kernel

Endpoint: POST /voce/sessione (R8 fetta 3, solo col token lungo)
  200: JSON {"token": "<token di sessione>", "scade_tra_s": <secondi>}; il token di sessione
       vale come Bearer per ogni richiesta fino alla scadenza (GAS_VOICE_SESSIONE_ORE).
  403: col token di sessione (una sessione non si rinnova da sé).
Endpoint: POST /voce/sessione/chiudi — chiude la sessione del Bearer (col token lungo: tutte).
  200: JSON {"chiuse": <n>}

Endpoint: GET /voce/conferma (V14, stesso Bearer)
  200: audio/mpeg di «Sì, signore?» con la voce attuale (ELEVENLABS_VOICE_ID), in cache per
       voce: un solo giro su ElevenLabs finché la voce non cambia. 503 senza chiave
       ElevenLabs, 502 se ElevenLabs fallisce: il client suona il bip.

Avvio: `python -m modules.voice.server` dalla cartella di Gas (carica il `.env` come la CLI).

Configurazione tramite variabili d'ambiente (da .env o export):
  GAS_VOICE_BIND      — bind address       (default: 127.0.0.1); fuori da 127.0.0.1 il server
                        parte SOLO con GAS_VOICE_RETE_PRIVATA=1 (tunnel privato dichiarato, R8)
                        e mai su tutte le interfacce («::» o equivalente IPv4); fuori da 127.0.0.1
                        solo un indirizzo IPv4 scritto per intero, mai un nome host né IPv6;
                        «localhost» vale come locale (dipende da /etc/hosts del computer)
  GAS_VOICE_MAX_FALLITI — tentativi con token sbagliato per IP in 10 minuti (default 10), poi
                        429 per 15 minuti a quell'IP, anche col token giusto (R8)
  GAS_VOICE_MAX_TESTO_ORA — richieste a TESTO al massimo nell'ultima ora (default 120), poi 429 (R8)
  GAS_VOICE_PORT      — porta TCP          (default: 8765)
  GAS_VOCE_LOG_TRASCRIZIONE — 1/on/si/sì/yes/true: ogni trascrizione del server voce (non i
                        vocali di Telegram) va in ~/.gas_trascrizioni/trascrizioni.log, fuori dalla
                        cartella di Gas (default spento). Spegnerlo ferma le scritture nuove ma NON
                        cancella il file né la copia .1: per cancellarli `rm -r ~/.gas_trascrizioni`
  GAS_VOICE_TOKEN     — token bearer       OBBLIGATORIO: assente/vuoto → il server non parte
  GAS_VOICE_SESSIONE_ORE — durata dei token di sessione in ore (default 12, al massimo 168)
  GAS_VOICE_SOLO_SESSIONE — 1/true/on/yes/si/sì: il token lungo vale SOLO per aprire e chiudere
                        sessioni (da accendere quando i client usano le sessioni; default spento)
  GROQ_API_KEY        — chiave Groq        OBBLIGATORIO per STT audio; assente → 503
  ELEVENLABS_API_KEY  — chiave ElevenLabs  OBBLIGATORIO per output audio; assente → 503
  ELEVENLABS_VOICE_ID — voice id           (default: JBFqnCBsd6RMkjVDRZzb, George premade)
  GAS_VOICE_MAX_TURNI_ORA — richieste PARLATE al massimo nell'ultima ora (default 60), poi
                        429; conta ogni chiamata alla trascrizione (Groq) e, dalla V12, ogni
                        richiesta a testo che chiede la risposta a voce (sintesi ElevenLabs)
  GAS_VOCE_FORTE      — 1/true/on/yes/si/sì: ogni richiesta della voce va al solo cervello
                        forte (default spento; forte fermo → errore dichiarato, mai i gratuiti)
  GAS_VOICE_STT_LOGPROB_MIN / GAS_VOICE_STT_NO_SPEECH_MAX — soglie della trascrizione
                        incerta (default -1.0 / 0.8): sotto/sopra → «Non ho capito bene, puoi
                        ripetere?» senza turno (V6). Risposte 200 della voce con il campo
                        "capito" = testo trascritto, mostrato dalla pagina.
  GAS_VOICE_STT_ECO_NO_SPEECH — soglia (default 0.9) oltre la quale un'eco corta del
                        prompt di Whisper (2-3 parole contigue, es. «Gas, forte, lead.») è
                        scartata come silenzio; i comandi brevi detti davvero stanno sotto.

Cervello forte dalla voce (V1, chat M2): «/forte <richiesta>» (testo) oppure, nel parlato
trascritto, «forte <richiesta>» / «Gas forte <richiesta>» all'inizio della frase.
«forte» parlato senza richiesta → 200 con l'istruzione d'uso da ascoltare (nessun turno);
«/forte» scritto senza richiesta → 400.

Sicurezza:
  - Nasce chiuso su 127.0.0.1. Aprire all'esterno SOLO settando GAS_VOICE_BIND.
  - Confronto token a TEMPO COSTANTE via hmac.compare_digest (mai ==).
  - Nessun segreto scritto nei log; ogni tentativo fallito viene loggato con IP + esito.
  - I byte audio (ingresso e uscita) non vengono loggati né scritti su disco; le chiavi non compaiono nei log.
  - CAVEAT PRIVACY (STT): l'audio dell'utente viene inviato ai server Groq (terza parte).
  - CAVEAT PRIVACY (TTS): il testo del kernel viene inviato ai server ElevenLabs (terza parte).
    Trade-off dichiarato: per un agente che tocca dati/lead, questo è egress di dati.
  - Kernel GasKernel istanziato UNA VOLTA all'avvio (stateful, storia condivisa).
  - Single-thread nativo: http.server.HTTPServer senza ThreadingMixIn, nessun lock.
  - Fail-safe §9: eccezione in run_turn → 500 + log in gas_debug.log, server vivo.
"""
from __future__ import annotations

import base64
import hmac
import ipaddress
import http.client
import json
import logging
import os
import re
import secrets
import unicodedata
import subprocess
import threading
import time
from datetime import datetime
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from typing import Any, Callable, Dict, List, Optional, Tuple

from modules.voice.stt import (GroqSTTError, TrascrizioneAllucinata, TrascrizioneIncerta,
                               parse_audio_body, transcribe_audio)
from modules.voice.tts import DEFAULT_VOICE_ID as _TTS_DEFAULT_VOICE_ID
from modules.voice.tts import (ElevenLabsTTSError, add_shared_voice, list_shared_voices,
                               list_voices, synthesize_speech)
from modules.voice import prova_voci

# Affidabilità (M1, 24-12: «non capisce cosa dico»): con GAS_VOCE_LOG_TRASCRIZIONE=1 ogni
# trascrizione di Groq finisce, col suo esito, in un file SOLO locale e solo del proprietario
# (~/.gas_trascrizioni/trascrizioni.log, permessi 600), mai nel log del server (lì resta la
# regola «solo il motivo, mai il parlato»). Spento di default: è parlato dell'operatore.
# V-1 bot #556: il file sta FUORI dalla cartella di Gas, così gli strumenti di Gas (read_file,
# cerca_testo, confinati alla root) non lo leggono mai; se per qualche ragione la cartella
# finisse dentro la root, non si scrive. Tetto: oltre _TRASCRIZIONI_MAX_BYTE il file passa a
# .1 (una sola copia vecchia).
_TRASCRIZIONI_FILE = Path(".gas_trascrizioni") / "trascrizioni.log"


def percorso_trascrizioni() -> Path:
    """Il file delle trascrizioni, nella cartella dell'utente (fuori da quella di Gas)."""
    return Path.home() / _TRASCRIZIONI_FILE
_TRASCRIZIONI_MAX_BYTE = 2 * 1024 * 1024
_TRASCRIZIONI_TESTO_MAX = 500


def _log_trascrizioni_acceso() -> bool:
    return os.environ.get("GAS_VOCE_LOG_TRASCRIZIONE", "").strip().lower() in (
        "1", "on", "si", "sì", "yes", "true")


def scrivi_trascrizione(root: Optional[Any], esito: str, testo: str, seguito: bool) -> bool:
    """Una riga in ~/.gas_trascrizioni/trascrizioni.log: ora, esito, seguito sì/no e il
    testo trascritto (una riga, al più _TRASCRIZIONI_TESTO_MAX caratteri). Solo con
    GAS_VOCE_LOG_TRASCRIZIONE acceso, e mai dentro la cartella di Gas (`root`): lì gli
    strumenti di Gas lo leggerebbero (V-1 bot #556). Fail-safe §9: True se scritta, mai
    eccezioni."""
    if not _log_trascrizioni_acceso():
        return False
    try:
        percorso = percorso_trascrizioni()
        if root is not None and percorso.resolve(strict=False).is_relative_to(
                Path(root).resolve(strict=False)):
            log.warning("trascrizioni non scritte: la cartella sarebbe dentro quella di Gas")
            return False
        percorso.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
        try:  # R-1061S-3: anche una cartella già esistente con permessi larghi si stringe
            os.chmod(percorso.parent, 0o700)
        except OSError:
            pass
        try:
            if percorso.stat().st_size > _TRASCRIZIONI_MAX_BYTE:
                os.replace(percorso, percorso.with_name(percorso.name + ".1"))
        except FileNotFoundError:
            pass
        # V-5 verifica esterna #556: niente caratteri di controllo (ESC, NUL…) che un `cat`
        # interpreterebbe
        pulito = "".join(c if c.isprintable() else " " for c in str(testo or ""))
        pulito = " ".join(pulito.split())[:_TRASCRIZIONI_TESTO_MAX]
        riga = "%s %s seguito=%s «%s»\n" % (datetime.now().isoformat(timespec="seconds"),
                                             " ".join(esito.split()), "sì" if seguito else "no",
                                             pulito)
        # R-1061S-2: niente symlink al posto del file; R-1061S-1: 600 anche se esisteva già.
        # V-3 verifica esterna #556: O_NONBLOCK, così un FIFO al posto del file non blocca il
        # server (a un thread solo); e si scrive solo in un file regolare
        fd = os.open(percorso, os.O_WRONLY | os.O_APPEND | os.O_CREAT
                     | getattr(os, "O_NOFOLLOW", 0) | getattr(os, "O_NONBLOCK", 0), 0o600)
        try:
            import stat as _stat
            if not _stat.S_ISREG(os.fstat(fd).st_mode):
                raise OSError("non è un file regolare")
            os.fchmod(fd, 0o600)
            os.write(fd, riga.encode("utf-8"))
        finally:
            os.close(fd)
        return True
    except Exception as exc:
        log.warning("trascrizione non scritta nel file locale (%s)", type(exc).__name__)
        return False

log = logging.getLogger(__name__)
# V7 (R-614-3-M2): i tempi sono informazione, non un problema: logger dedicato a INFO, che
# finisce nel file gas_debug.log (il terminale resta a WARNING; i tempi sono già nella pagina).
_log_tempi = logging.getLogger("gas.voce.tempi")
_log_tempi.setLevel(logging.INFO)

_ENDPOINT = "/voice"
# Audit 10 nov: tetti alla dimensione della richiesta (413)
_MAX_CORPO_BYTE = 10 * 1024 * 1024
_MAX_PROMPT_CHAR = 20_000

# V1 (chat M2): la barra di «/forte» non si detta e Whisper scrive «Forte, …»: la parola
# «forte» all'inizio del parlato (anche dopo «Gas», o «Gus» come lo trascrive Whisper)
# vale «/forte», anche dopo un saluto prima di «Gas» («Ehi Gas, forte …», V-2 ve #304).
# Parola intera: «fortemente…» o «forte» a metà frase restano testo normale. Limiti
# dichiarati: «Forte!» esclamazione, «forte-forte», «forte: …» vanno al forte (direzione
# sicura, costa budget: R-564-1-M2, V-1 ve #304); «Gas e forte …» o un saluto non in
# elenco restano normali (con GAS_VOCE_FORTE=1 vanno comunque al forte).
_PAROLA_FORTE = re.compile(
    # Audit 10 nov (B2): anche «Hey Jarvis, forte: …» e la parola ripetuta («Jarvis, Gas,
    # forte …») vanno al forte, mai ai gratuiti
    r"^[^\w/]*(?:(?:(?:ehi|ehy|hey|ok|okay|ciao|senti)\W+)?(?:gas|gus|jarvis)\b\W*)*forte(?!\w)(.*)$",
    re.IGNORECASE | re.DOTALL)
_USO_FORTE = "Uso: /forte <richiesta> (a voce: «forte <richiesta>»)"
# V2 (V-2 ve #304): a chi PARLA l'istruzione d'uso arriva come risposta da ascoltare
# (200, sintetizzata se il client vuole audio), non come errore 400. Nessun turno parte.
_USO_FORTE_PARLATO = ("Dopo «forte» dimmi cosa fare, per esempio: «Gas, forte: riassumi i lead "
                      "di oggi». Non ho avviato nessun lavoro.")
# V6: trascrizione incerta (stt.TrascrizioneIncerta) → si chiede di ripetere, nessun turno
_NON_HO_CAPITO = "Non ho capito bene, puoi ripetere?"
# V13 (prova sul Mac del 5 nov): «Hey Jarvis!» detto dentro la finestra d'ascolto arrivava
# al cervello come richiesta. Una trascrizione fatta SOLO della parola di attivazione (con
# un saluto e la punteggiatura) riceve una risposta fissa, senza turno.
# V14: niente «ok/okay» fra i saluti (V-1 bot #334: «Ok Gas.» può essere la conferma a una
# domanda di Gas e deve arrivare al cervello); la parola ripetuta («Hey Jarvis, Hey Jarvis»,
# Whisper la raddoppia spesso) vale ancora come sola attivazione (R-668-2-M2).
# 17/11 (diario del Mac): Whisper scrive «Hey Jarvis» anche come «Jarways» e simili; il forte
# l'ha preso per un nome e ha chiamato `ricorda` (un giro in più, ~3 s). Storpiature note.
_NOME_JARVIS = r"(?:jarvis|jarvys|jarwis|jarways|jarvais|giarvis|djarvis)"
_ATTIVAZIONE_UNA = rf"(?:(?:ehi|ehy|hey|ei|ciao)\W+)?(?:{_NOME_JARVIS}|gas|gus)"
_SOLO_ATTIVAZIONE = re.compile(
    rf"^[^\w]*{_ATTIVAZIONE_UNA}(?:\W+{_ATTIVAZIONE_UNA})*[^\w]*$", re.IGNORECASE)
_RISPOSTA_ATTIVAZIONE = "Dimmi."
# 17/11: la parola di attivazione in testa a una richiesta non va al cervello (lì sembra un
# nome da cercare). Si toglie «Hey/Ehi + Jarvis|Gas», «Jarvis» da solo (e storpiature), e
# «Gas»/«Gus» da solo solo se seguito da punteggiatura («Gas, che ore sono?»): «Gas ha
# detto…» resta com'è.
_PAROLA_IN_TESTA = re.compile(
    rf"^[^\w]*(?:(?:ehi|ehy|hey|ei|ciao)\W+(?:{_NOME_JARVIS}|gas|gus)\b|{_NOME_JARVIS}\b"
    r"|(?:gas|gus)(?=\s*[,.!?:;]))[\W_]*", re.IGNORECASE)


def togli_parola_in_testa(prompt: str) -> str:
    """La richiesta senza la parola di attivazione (anche ripetuta) all'inizio; se resta
    vuota, la richiesta com'era (la sola parola la gestisce _SOLO_ATTIVAZIONE)."""
    resto = prompt
    for _ in range(3):  # «Hey Jarvis, hey Jarvis, …»: Whisper la raddoppia spesso
        nuovo = _PAROLA_IN_TESTA.sub("", resto, count=1)
        if nuovo == resto:
            break
        resto = nuovo
    return resto.strip() or prompt
# V15 (contratto dell'operatore via M1, 5 nov, lato client la chat Mani): una trascrizione
# PARLATA fatta solo di «pausa», «standby» o «basta così» (anche con la parola di attivazione
# davanti, stessa normalizzazione del filtro «Dimmi.») non va al cervello: risposta fissa
# breve e intestazione «X-Gas-Comando: pausa»; il client chiude la conversazione e torna ad
# aspettare «Hey Jarvis» (non è uno standby profondo).
_SOLO_PAUSA = re.compile(
    rf"^[^\w]*(?:{_ATTIVAZIONE_UNA}\W+)*(?:pausa|stand[\s-]*by|basta(?:\s+cos[iì])?)[^\w]*$",
    re.IGNORECASE)
RISPOSTA_PAUSA = "Va bene."
COMANDO_PAUSA = "pausa"
# V15: «X-Gas-Seguito: 1» = turno nella finestra di conversazione, SENZA parola di
# attivazione (il client lo dice). Il cervello decide prima se il parlato è rivolto a Gas;
# se no (persone che parlano fra loro, TV) risponde solo col segno fisso: niente voce,
# niente testo al client, «X-Gas-Comando: fine» (il client chiude la conversazione).
SEGNO_NON_PER_ME = "[NON_PER_ME]"
COMANDO_FINE = "fine"
# V15 (V-1 bot #339, sì di M1): nel seguito il forte ha chiesto uno strumento (che non c'è):
# invece di chiudere in silenzio Gas dice come ottenere l'azione.
RISPOSTA_SERVE_ATTIVAZIONE = "Per farlo ripetimelo dicendo prima Hey Jarvis."
# V1 (sotto-chat di M1, 20-12): nel seguito il sì al «Vado?» di Gas non avvia niente (turno
# effimero, nessuno strumento: scelta A dell'operatore, R-675-1-M2): invece del turno effimero,
# che non può avviare niente, risposta fissa che dice come farlo partire.
RISPOSTA_VIA_SEGUITO = ("Per farlo partire dimmi «Hey Jarvis, vai»: senza la parola di "
                        "attivazione non avvio lavori.")
# V-1 verifica esterna #542 su 2c3a11da: con un seguito nella conversazione recente (parlato
# senza parola di attivazione, R-682-1-M2) il compito va alla firma su Telegram anche dopo
# «Hey Jarvis, vai»: la frase fissa lo dice, invece di promettere un avvio diretto
RISPOSTA_VIA_SEGUITO_FIRMA = ("Per farlo partire dimmi «Hey Jarvis, vai». Visto che abbiamo "
                              "parlato senza la parola di attivazione, ti chiederò la conferma "
                              "su Telegram.")
# V1/V3 (sotto-chat di M1, 20-12): «a che punto sei?» lo risponde il codice dallo stato dei
# compiti in sottofondo (sottofondo.avanzamento), senza turno del cervello: niente stato
# inventato. Solo la domanda intera (al più qualche parola dopo: «… col compito»).
_CHIEDE_AVANZAMENTO = re.compile(
    r"^[^\w]*(?:(?:e|allora|quindi|ok|senti|dimmi)\W+)*"
    r"(?:a\s+che\s+punto\s+(?:sei|siamo|stai)(?:\s+arrivat[oaie])?"
    r"|come\s+(?:va|procede|sta\s+andando)\s+(?:il|col|con\s+il)\s+(?:compito|lavoro|progetto))"
    # V-1 verifica esterna #542 su 25924cc8: niente complementi liberi («con il cliente Rossi»,
    # «del sito di Marco» vanno al cervello): solo quelli che parlano dei compiti in sottofondo
    r"(?:\s+(?:col|coi|con\s+(?:il|i|la|le))\s+(?:compit[oi]|lavor[oi]|progett[oi]|ricerc[ae]))?"
    r"(?:\s+in\s+sottofondo)?[^\w]*$", re.IGNORECASE)


def chiede_avanzamento(prompt: str) -> bool:
    """V1/V3: vero se la frase (senza la parola di attivazione) chiede a che punto sono i
    compiti in sottofondo. Mai eccezioni."""
    try:
        return bool(_CHIEDE_AVANZAMENTO.match(togli_parola_in_testa(str(prompt or ""))))
    except Exception:
        return False
# R-675-3-M2: anche le varianti senza parentesi o in minuscolo («NON_PER_ME», «non per me»),
# ma solo se la risposta è SOLO il segno: «Non per me è un problema, …» resta una risposta.
# V-2 ve #339: il segno esatto con le parentesi vale anche se il modello aggiunge altro dopo
# («[NON_PER_ME] (parlato fra persone)»): quel testo non va letto ad alta voce.
# V-2 bot #339 su be60a21 (sì dell'operatore via M1): nel seguito il segno tra parentesi
# chiude OVUNQUE stia («Non è rivolto a me [NON_PER_ME] (era la TV).»), anche scritto con
# spazi («[NON PER ME]», R-676-1-M2): quel testo non va mai letto ad alta voce. Le forme
# senza parentesi valgono solo come risposta intera.
_NON_PER_ME = re.compile(
    r"\[\s*non[_\s-]+per[_\s-]+me\s*\]|^\W*non[_\s-]+per[_\s-]+me\W*$", re.IGNORECASE)
ISTRUZIONE_SEGUITO = (
    "Questa frase è stata captata dal microfono nella finestra di conversazione, SENZA che "
    "l'operatore dicesse la parola di attivazione: può essere rivolta a te oppure no "
    "(persone che parlano fra loro, la TV, una telefonata). "
    # Filtro più severo (10 nov, richiesta dell'operatore via M1): nel dubbio, silenzio.
    "È rivolta a te SOLO se è chiaramente una domanda o una richiesta per te, oppure il "
    "seguito diretto di quello che vi siete appena detti. NON è rivolta a te se parla di te "
    "in terza persona («Gas ha detto…»), se si rivolge a un'altra persona, se è un commento "
    "a voce alta, una frase lasciata a metà, un pezzo di dialogo, di notiziario o di "
    "pubblicità, un testo letto ad alta voce. NEL DUBBIO NON è rivolta a te. "
    f"Se NON è chiaramente rivolta a te, rispondi SOLO con {SEGNO_NON_PER_ME} e "
    "nient'altro, senza usare strumenti. "
    "Se è rivolta a te, rispondi normalmente, ma sappi che in questo turno NON hai "
    "strumenti: se ti chiede un'azione (scrivere, salvare, cercare, ricordare) non dire mai "
    "di averla fatta; rispondi che per farla deve ripeterla dicendo prima la parola di "
    "attivazione.")
# Filtro più severo, lato server (10 nov, via M1): nel seguito una trascrizione senza parole
# o di UNA parola sola che non è una risposta breve plausibile («Mamma.», «Allora…», «Forte!»
# dalla TV) chiude la conversazione SENZA chiamare il cervello: niente attesa né spesa. Le
# risposte brevi in elenco (es. «Sì.» a una domanda di Gas) vanno al cervello come prima.
_RISPOSTE_BREVI_SEGUITO = frozenset((
    "sì", "si", "no", "ok", "okay", "certo", "esatto", "giusto", "perfetto", "grazie", "vai",
    "fallo", "dai", "confermo", "annulla", "aspetta", "ripeti", "cosa", "come", "quando",
    "dove", "perché", "perche", "chi", "quale", "quanto", "quanti",
    # R-744-1-M2: le parole che Gas stesso invita a dire («C'è altro, chiedimi se vuoi il
    # resto.») e le risposte brevi a una sua domanda (giorni, numeri)
    "continua", "prosegui", "procedi", "avanti", "altro", "resto", "ancora", "dimmi", "bene",
    "male", "fatto", "stop", "fermo", "oggi", "domani", "ieri", "dopodomani", "lunedì",
    "martedì", "mercoledì", "giovedì", "venerdì", "sabato", "domenica", "uno", "una", "due",
    "tre", "quattro", "cinque", "sei", "sette", "otto", "nove", "dieci", "tutti", "tutto",
    "nessuno", "entrambi", "primo", "prima", "secondo", "seconda", "ultimo", "ultima",
    # V-3 bot #365 e R-746-1-M2: altre risposte brevi comuni, momenti del giorno, numeri
    "sicuro", "sicura", "certamente", "assolutamente", "volentieri", "forse", "davvero",
    "scusa", "scusi", "stasera", "stanotte", "domattina", "mezzogiorno", "mezzanotte",
    "adesso", "ora", "subito", "dopo", "presto", "tardi", "sempre", "mai", "niente", "nulla",
    "undici", "dodici", "tredici", "quattordici", "quindici", "sedici", "diciassette",
    "diciotto", "diciannove", "venti", "trenta", "quaranta", "cinquanta", "sessanta",
    "cento", "mille"))


def _senza_accenti(testo: str) -> str:
    """V-3 bot #365: «Perchè»/«perché», «Lunedi»/«lunedì» e le forme NFD contano uguali."""
    return "".join(c for c in unicodedata.normalize("NFKD", testo)
                   if not unicodedata.combining(c))


_RISPOSTE_BREVI_NORM = frozenset(_senza_accenti(p) for p in _RISPOSTE_BREVI_SEGUITO)


# Filtro 2 (11 nov, operatore via M1): nel seguito una frase fatta SOLO di intercalari
# («Ehm, allora…», «Mah, boh», «Beh insomma») è parlato della stanza, non una richiesta.
_INTERCALARI = frozenset((
    "ehm", "eh", "ehh", "mh", "mhm", "mm", "mmm", "uhm", "um", "uh", "ah", "oh", "boh", "mah",
    "beh", "bah", "allora", "cioe", "insomma", "tipo", "vabbe", "vabbeh", "dunque", "praticamente",
    "comunque", "quindi"))
# V-1 bot #373: «niente» e «nulla» NON sono intercalari: da soli sono risposte valide a
# «C'è altro?» (_RISPOSTE_BREVI_SEGUITO, V-3 bot #365 / R-746-1-M2)


def seguito_da_scartare(trascrizione: str) -> bool:
    """Vero se nel seguito la trascrizione è un frammento da non mandare al cervello: nessuna
    parola, solo intercalari (filtro 2), oppure una sola parola fuori da
    _RISPOSTE_BREVI_SEGUITO e non numerica."""
    parole = re.findall(r"\w+", _senza_accenti(trascrizione.lower()))
    if not parole:
        return True
    if all(p in _INTERCALARI for p in parole):
        return True
    # limite dichiarato (R-744-1-M2): un nome proprio da solo («Marco.») si scarta
    return (len(parole) == 1 and parole[0] not in _RISPOSTE_BREVI_NORM
            and not parole[0].isdigit())
# V14 (chat M2, «Sì, signore?» deciso dall'operatore; contratto con la chat Mani via M1):
# GET /voce/conferma → audio/mpeg della frase detta con la voce attuale, suonato dal client
# H24 al posto del bip dopo la parola di attivazione. In cache in memoria: un solo giro su
# ElevenLabs per voce (la chiave della cache contiene l'id della voce, quindi se la voce
# cambia si rigenera). ElevenLabs assente o in errore → 503/502 pulito, il client usa il bip.
_ENDPOINT_CONFERMA = "/voce/conferma"
CONFERMA_TIMEOUT_S = 5.0  # V15 (V-2 bot #335): la conferma non può tenere il server 30 s
CONFERMA_PAUSA_ERRORE_S = 60.0
FRASE_CONFERMA = "Sì, signore?"


# V3 (chat M2): con «X-Gas-Formato: audio+testo» (pagina del browser) la risposta è JSON
# con il testo intero (a schermo) e l'audio della sola parte parlata, corta: le prime
# frasi, entro _PARLATO_MAX_CHAR. Il resto si legge.
_FORMATO_AUDIO_TESTO = "audio+testo"
# V7b (chat M2): come «audio+testo», ma la risposta arriva a righe JSON (NDJSON) mentre la
# voce viene sintetizzata frase per frase: la pagina comincia a parlare dopo la prima frase.
_FORMATO_PEZZI = "audio+testo+pezzi"
# V10 (chat M2, «voce senza schermo»): per il client H24 del Mac (clients/voice/ascolto.py),
# che non ha uno schermo. Stesse righe NDJSON di _FORMATO_PEZZI, ma il turno usa
# ISTRUZIONE_VOCE (niente dettaglio da leggere) e si dice TUTTA la risposta divisa in frasi,
# entro _PARLATO_VOCE_MAX_CHAR, senza «Il resto è a schermo».
_FORMATO_PEZZI_VOCE = "audio+pezzi"
# 10 nov (risposte più brevi e veloci, via M1): 1500 → 800, meno attesa di sintesi
_PARLATO_VOCE_MAX_CHAR = 800
# V-1 bot #330: senza schermo un taglio deve sentirsi (nessuno legge «content»)
_PARLATO_VOCE_RESTO = "C'è altro, chiedimi se vuoi il resto."
_PARLATO_MAX_FRASI = 3
_PARLATO_MAX_CHAR = 400
_PARLATO_RESTO = " Il resto è a schermo."
_FINE_FRASE = re.compile(r"(?<=[.!?…])\s+")
_ABBREVIAZIONE = re.compile(r"(?:^|\s)(?:dott|dr|sig|sigg|sig\.ra|ing|avv|prof|arch|geom|"
                            r"rag|ecc|es|pag|n|nr|tel|art|cap|vs)\.$", re.IGNORECASE)


# V6 (chat M2, «capire meglio»): le frasi brevi non devono perdere il filo, e la richiesta
# è una trascrizione che può storpiare qualche parola.
_CONTESTO_VOCE = (
    "Brevità non vuol dire perdere il filo: rispondi a quello che l'operatore intende, "
    "tenendo conto di quello che vi siete detti prima in questa conversazione. La sua "
    "frase arriva da una trascrizione vocale e può avere parole storpiate (per esempio "
    "«Gus» per «Gas»): se una parola non torna, interpretala dal contesto; se la "
    "richiesta resta ambigua, fai una sola domanda per chiarire invece di indovinare. "
    # C1, voce rapida (ordine dell'operatore via M1, 6 nov): niente risposte fuori tema
    "Rispondi solo all'ultima cosa che l'operatore ha detto: il resto della conversazione è "
    "contesto, non argomenti da riprendere né domande ancora da sistemare.")
# V1 «dalla conversazione al progetto» (priorità dell'operatore del 20-12, roadmap §0): un
# obiettivo o un lavoro lungo detto a voce diventa un compito in sottofondo solo dopo domande,
# piano breve e «Vado?». Il sì lo controlla anche il kernel (gas.e_si_al_via/chiede_il_via):
# senza, in_sottofondo è negato. «A che punto sei?» lo risponde il codice (_avanzamento).
_PROGETTO_VOCE = (
    "Eccezione per gli obiettivi e i lavori lunghi (più passaggi, da fare in sottofondo con "
    "in_sottofondo): se manca qualcosa di importante fai UNA domanda alla volta finché "
    "l'obiettivo è chiaro; poi ripeti il piano in breve, al massimo 4 passi in due frasi, e "
    "termina con «Vado?». Chiama in_sottofondo SOLO quando l'ultimo messaggio dell'operatore è "
    "un sì a quel «Vado?», mai nello stesso turno del piano, e scrivi nel compito l'obiettivo e "
    "i passi concordati. Se l'operatore cambia qualcosa, ripeti il piano e richiedi «Vado?». "
    "Non dire mai che un lavoro è partito se in_sottofondo non ha risposto «Compito avviato» "
    "o «Compito messo in coda».")
# V3: istruzione per i soli turni PARLATI (gas.py `run_turn(istruzione_turno=...)`: vale per
# quel turno, nel messaggio system, fuori dalla cronologia). Il testo scritto resta com'è.
# V13 (chat M2, prova di Jarvis sul Mac del 5 nov, decisione dell'operatore): risposte a
# voce più corte, al massimo 2 frasi, senza premesse; niente «… sì o no?» in coda a ogni
# risposta (a voce stanca), domanda solo se serve per fare quello che è stato chiesto.
ISTRUZIONE_VOCE = (
    "Stai parlando a voce con l'operatore, in una conversazione rapida. Rispondi con UNA "
    "frase breve (una ventina di parole); una seconda solo se indispensabile, mai più di due, "
    "senza premesse, senza ripetere la domanda, senza "
    "elenchi né formattazione. Dai subito un parere o una proposta "
    "concreta (anche «no, meglio così»). "
    "Non chiudere con domande né con offerte («vuoi che…?», «sì o no?»): fai una domanda "
    "solo se senza la risposta non puoi fare quello che ti è stato chiesto. Se il risultato è lungo, "
    "riassumilo in una frase."
    + " " + _CONTESTO_VOCE + " " + _PROGETTO_VOCE)
# V4 (V-1 bot #311): con la pagina del browser c'è uno schermo: prima le frasi da dire,
# poi, dopo una riga vuota, il dettaglio da leggere (non viene detto a voce).
ISTRUZIONE_VOCE_SCHERMO = (
    "Stai parlando a voce con l'operatore, in una conversazione rapida, e lui ha anche uno "
    "schermo. Apri con UNA frase breve da dire a voce (una ventina di parole); una seconda "
    "solo se indispensabile, mai più di due, senza premesse né elenchi né formattazione: "
    "dai subito un parere o una proposta concreta (anche «no, meglio così»). "
    "Non chiudere con domande né con offerte («vuoi che…?», «sì o no?»): fai una domanda "
    "solo se senza la risposta non puoi fare quello che ti è stato chiesto. Se servono "
    "dettagli (dati, elenchi, analisi, testo lungo), scrivili DOPO una riga vuota: quella "
    "parte non viene letta a voce, l'operatore la legge a schermo."
    + " " + _CONTESTO_VOCE + " " + _PROGETTO_VOCE)
_PARAGRAFO = re.compile(r"\n[ \t]*\n")
# V-1 verifica esterna #542 su 0d2454f8: se il taglio del parlato lascia fuori il «Vado?» che
# chiude la parte detta (quella che conta per gas.chiede_il_via), il «Vado?» si dice lo stesso
# in coda: il via non si apre mai su una domanda che l'operatore non ha sentito.
_VADO = "Vado?"


def _vado_nella_frase(frase: str) -> bool:
    """Vero se la frase chiude con «Vado?» (stessa regola del kernel). Mai eccezioni."""
    try:
        from gas import _DOMANDA_VIA
        return bool(_DOMANDA_VIA.search(frase.strip()))
    except Exception:
        return False


def _senza_vado(paragrafo: str) -> str:
    """Il paragrafo senza il «Vado?» finale, chiuso da un punto (V-5 verifica esterna #542:
    niente «Milano, Il resto…»; R-1056S-1: niente virgoletta d'apertura rimasta sola)."""
    from gas import _DOMANDA_VIA
    base = _DOMANDA_VIA.sub("", paragrafo.strip()).strip().rstrip(" ,;:«\"'“(").strip()
    return base + "." if base and base[-1] not in ".!?…" else base


def _con_vado(testo: str, parlato: str) -> bool:
    """Vero se il primo paragrafo di `testo` chiude con «Vado?» (stessa regola del kernel) e
    `parlato` non lo dice in coda. Mai eccezioni: in dubbio False."""
    try:
        from gas import _DOMANDA_VIA
        primo = _PARAGRAFO.split(testo.strip(), maxsplit=1)[0]
        return bool(_DOMANDA_VIA.search(primo.strip())
                    and not _DOMANDA_VIA.search(parlato.strip()))
    except Exception:
        return False

# V13 (chat M2): data e ora LOCALI della macchina che fa girare il server (il Mac) scritte
# nell'istruzione del turno parlato, così «che ore sono» non costa un giro dello strumento
# data_ora (un giro = una chiamata in più al cervello, secondi di attesa a voce).
_GIORNI = ("lunedì", "martedì", "mercoledì", "giovedì", "venerdì", "sabato", "domenica")
_MESI = ("gennaio", "febbraio", "marzo", "aprile", "maggio", "giugno", "luglio", "agosto",
         "settembre", "ottobre", "novembre", "dicembre")


def ora_per_voce(adesso: Optional[datetime] = None) -> str:
    """V13: la frase con data e ora locali (fuso della macchina) per l'istruzione del turno
    parlato. `adesso` solo per i test; deve avere il fuso (aware)."""
    ora = adesso if adesso is not None else datetime.now().astimezone()
    fuso = ora.tzname() or ora.strftime("UTC%z")
    # V-2 bot #334: «ore 1:30», senza lo zero iniziale che il modello potrebbe ripetere.
    # V-1 bot #334: il system prompt di base dice «per data e ora usa data_ora»: qui si dice
    # esplicitamente che per questo turno vale l'ora scritta, senza lo strumento.
    return (f"Adesso è {_GIORNI[ora.weekday()]} {ora.day} {_MESI[ora.month - 1]} {ora.year}, "
            f"ore {ora.hour}:{ora:%M} (ora locale, fuso {fuso}). In questo turno, per l'ora o "
            "la data rispondi con questa e NON usare data_ora: vale al posto dell'indicazione "
            "generale di usarlo.")


def istruzione_turno_voce(schermo: bool, adesso: Optional[datetime] = None) -> str:
    """V3/V4 + V13: l'istruzione del turno parlato (con o senza schermo) più data e ora."""
    base = ISTRUZIONE_VOCE_SCHERMO if schermo else ISTRUZIONE_VOCE
    return f"{base} {ora_per_voce(adesso)}"


def _dividi_frasi(testo: str) -> List[str]:
    """Frasi di un testo già su una riga; «Dott. Rossi» non è una fine frase (R-574-4-M2)."""
    frasi: List[str] = []
    for pezzo in (f for f in _FINE_FRASE.split(testo) if f):
        if frasi and _ABBREVIAZIONE.search(frasi[-1]):
            frasi[-1] = f"{frasi[-1]} {pezzo}"
        else:
            frasi.append(pezzo)
    return frasi


def frasi_parlate(testo: str) -> List[str]:
    """V7b: la parte parlata (vedi parte_parlata) divisa in frasi, da sintetizzare una alla
    volta. Unite di nuovo con uno spazio danno esattamente parte_parlata(testo)."""
    return _dividi_frasi(parte_parlata(testo))


def _piano_col_vado(testo: str) -> Optional[Tuple[str, bool]]:
    """V-1 bot #542 su 2c3a11da: se il primo paragrafo di `testo` chiude con «Vado?» (quello
    che conta per gas.chiede_il_via), ritorna (primo paragrafo senza il «Vado?», c'è altro
    dopo). Chi parla senza schermo dice allora solo quel paragrafo e chiude con «Vado?»: la
    domanda a cui risponde il sì è sempre l'ultima cosa detta. Altrimenti None."""
    if not _con_vado(testo, ""):
        return None
    try:
        from gas import _DOMANDA_VIA
        pezzi = _PARAGRAFO.split(testo.strip(), maxsplit=1)
        base = _senza_vado(pezzi[0])
        return base, len(pezzi) == 2 and bool(pezzi[1].strip())
    except Exception:
        return None


def testo_tts_col_vado(testo: str) -> str:
    """Il testo da sintetizzare tutto (risposta audio senza formato, nessuno schermo): con un
    «Vado?» che chiude il primo paragrafo si dice solo quello, chiuso dal «Vado?» (V-1 bot
    #542 su 2c3a11da). Altrimenti il testo com'è."""
    piano = _piano_col_vado(testo)
    if piano is None:
        return testo
    base, altro = piano
    return " ".join(x for x in (base, _PARLATO_VOCE_RESTO if altro else "", _VADO) if x)


def frasi_voce(testo: str) -> List[str]:
    """V10: tutta la risposta da dire a voce (senza schermo), divisa in frasi. Tetto
    _PARLATO_VOCE_MAX_CHAR: si tengono le frasi intere che ci stanno; se già la prima è più
    lunga si taglia all'ultimo spazio. Col taglio il parlato arriva a _PARLATO_VOCE_MAX_CHAR
    più l'avviso (800 + 1 + 37 caratteri, V-2 bot #330 su ae3258e). Mai «Il resto è a schermo» (qui uno schermo non c'è):
    se qualcosa resta fuori si aggiunge _PARLATO_VOCE_RESTO (V-1 bot #330), così il taglio
    si sente. V-1 bot #542 su 2c3a11da: con un «Vado?» che chiude il primo paragrafo si dice
    solo quel paragrafo e il «Vado?» è sempre l'ultima frase."""
    piano = _piano_col_vado(testo)
    if piano is not None:
        base, altro = piano
        frasi = _frasi_voce_tetto(base) if base else []
        if altro and _PARLATO_VOCE_RESTO not in frasi:
            frasi.append(_PARLATO_VOCE_RESTO)
        return frasi + [_VADO]
    return _frasi_voce_tetto(testo)


def _frasi_voce_tetto(testo: str) -> List[str]:
    """frasi_voce senza la regola del «Vado?»: frasi intere entro _PARLATO_VOCE_MAX_CHAR."""
    testo = " ".join(testo.split())
    tutte = _dividi_frasi(testo)
    frasi: List[str] = []
    lunghezza = 0
    for f in tutte:
        nuova = lunghezza + len(f) + (1 if frasi else 0)
        if nuova > _PARLATO_VOCE_MAX_CHAR:
            break
        frasi.append(f)
        lunghezza = nuova
    if not frasi and testo:  # prima frase già troppo lunga: taglio all'ultimo spazio
        # R-660-2-M2: si guarda anche il carattere subito dopo il tetto, così una parola che
        # finisce proprio al tetto (seguita da uno spazio) non si perde
        testa = testo[:_PARLATO_VOCE_MAX_CHAR + 1]
        frasi = [testo if len(testo) <= _PARLATO_VOCE_MAX_CHAR
                 else testa.rsplit(" ", 1)[0] if " " in testa
                 else testo[:_PARLATO_VOCE_MAX_CHAR]]
    if testo and " ".join(frasi) != testo:
        frasi.append(_PARLATO_VOCE_RESTO)
    return frasi


# Velocità (9 nov, decisione dell'operatore via M1): le frasi fisse del server si sintetizzano
# una volta sola per processo e voce, poi l'MP3 viene dalla memoria (niente attesa né costo
# ElevenLabs per «Dimmi.», «Non ho capito…», «Il resto è a schermo.»…). Entra in cache solo un
# testo IDENTICO a una di queste costanti del codice (o a una delle sue frasi, come le dividono
# le risposte a pezzi: bot #356 V-1), quindi mai una risposta del modello o una richiesta
# dell'operatore, qualunque sia la provenienza (bot #356 V-2).
_FRASI_FISSE_INTERE = (
    _RISPOSTA_ATTIVAZIONE, RISPOSTA_PAUSA, RISPOSTA_SERVE_ATTIVAZIONE, _NON_HO_CAPITO,
    _USO_FORTE_PARLATO, _PARLATO_VOCE_RESTO, _PARLATO_RESTO.strip(),
)
_FRASI_FISSE = frozenset(_FRASI_FISSE_INTERE) | frozenset(
    p for f in _FRASI_FISSE_INTERE for p in _dividi_frasi(f))
_CACHE_FRASI_MAX = 32
_cache_frasi: Dict[Tuple[Any, str, str], bytes] = {}


def _voce_tts() -> str:
    return (os.environ.get("ELEVENLABS_VOICE_ID") or _TTS_DEFAULT_VOICE_ID).strip() or _TTS_DEFAULT_VOICE_ID


# Stesso controllo del client (clients/voice/ascolto.py, PAROLA_NEL_TESTO): una prima frase
# che contiene la parola di attivazione non parte in anticipo.
_PAROLA_NELLA_FRASE = re.compile(r"\bjarvis\b|\b(?:hey|ehi|ehy)\s+gas\b", re.IGNORECASE)


class AnticipoVoce:
    """Voce rapida (chat M2, 11 nov, M1 per l'operatore: «streaming della prima frase»).
    Il kernel passa a `testo(t, finito)` il testo della risposta mentre il cervello forte lo
    scrive (brains/claude_cli.py, `su_testo`). Appena la prima frase è intera, la sua voce si
    prepara in un filo a parte, mentre la CLI finisce e il turno si chiude. È solo un ANTICIPO:
    a voce va SOLO se la stessa frase, identica, è anche la prima frase della risposta finale
    (`prendi`); altrimenti (strumenti, risposta cambiata, cervello di riserva) si butta. Una
    sola frase per turno; nessun anticipo nei seguiti (il parlato della stanza non va mai a
    ElevenLabs prima di sapere che era per Gas)."""

    def __init__(self, api_key: str, voice_id: str,
                 pronto: Optional[Callable[[str, bytes], None]] = None) -> None:
        self._api_key = api_key
        self._voice_id = voice_id
        # Notte 11-12/11 (M1, «voglio la versione migliore»): `pronto(frase, audio)` appena
        # la voce della prima frase è pronta, così il server la manda SUBITO al client senza
        # aspettare la fine del turno (circa 2 s prima sul Mac). Solo senza schermo.
        self._pronto = pronto
        self._lock = threading.Lock()
        self._frase: Optional[str] = None
        self._filo: Optional[threading.Thread] = None
        self._audio: Optional[bytes] = None
        self._errore: Optional[BaseException] = None
        # R8 fetta 1 (misura): istanti (monotonic) della prima frase scelta e della sua voce
        # pronta, e se l'audio anticipato è andato davvero a voce (riga TEMPI VOCE)
        self.t_frase: Optional[float] = None
        self.t_audio: Optional[float] = None
        self.usata = False

    def testo(self, t: str, finito: bool) -> None:
        with self._lock:
            if self._frase is not None:
                return
            # V-1 bot #374 (87c5ff3): mai più testo di quello che il percorso normale direbbe.
            # Solo il PRIMO paragrafo (come parte_parlata) e solo una frase entro il tetto
            # della parte parlata; altrimenti nessun anticipo per questo turno.
            pezzi = _PARAGRAFO.split(t.lstrip(), maxsplit=1)
            paragrafo_finito = finito or len(pezzi) == 2
            frasi = _dividi_frasi(" ".join(pezzi[0].split()))
            if not frasi or (len(frasi) < 2 and not paragrafo_finito):
                if len(" ".join(pezzi[0].split())) > _PARLATO_MAX_CHAR:
                    self._frase = ""  # frase già oltre il tetto: niente anticipo
                return  # la prima frase non è ancora sicuramente finita
            if len(frasi[0]) > _PARLATO_MAX_CHAR:
                self._frase = ""  # oltre il tetto della parte parlata: niente anticipo
                return
            if _vado_nella_frase(frasi[0]):
                # V-2 verifica esterna #542: la frase col «Vado?» la riscrive la risposta finale
                # (_senza_vado): anticiparla la farebbe sentire due volte
                self._frase = ""
                return
            self._frase = frasi[0]
            self.t_frase = time.monotonic()
            self._filo = threading.Thread(target=self._sintetizza, daemon=True,
                                          name="anticipo-voce")
            self._filo.start()

    def _sintetizza(self) -> None:
        try:
            self._audio = sintesi(self._frase or "", self._api_key, self._voice_id)
        except BaseException as exc:  # §9: l'errore si dà a chi usa l'anticipo, mai qui
            self._errore = exc
            return
        self.t_audio = time.monotonic()
        if self._pronto is not None and self._audio:
            try:
                self._pronto(self._frase or "", self._audio)
            except Exception as exc:  # §9: l'invio anticipato fallito non ferma il turno
                log.warning("voce anticipata non inviata (%s)", type(exc).__name__)

    def prendi(self, frase: str) -> Optional[bytes]:
        """L'audio anticipato se `frase` è proprio la frase anticipata (una volta sola);
        None se non c'è anticipo per lei. Gli errori della sintesi risalgono come quelli di
        `sintesi` (ElevenLabsTTSError, OSError)."""
        with self._lock:
            if not self._frase or self._frase != frase or self._filo is None:
                return None
            filo, self._filo = self._filo, None
        filo.join()  # la sintesi ha già il suo timeout (tts.py)
        if self._errore is not None:
            if isinstance(self._errore, (ElevenLabsTTSError, OSError)):
                raise self._errore
            raise OSError(f"anticipo voce fallito ({type(self._errore).__name__})")
        if self._audio:
            self.usata = True
        return self._audio


def sintesi(frase: str, api_key: str, voice_id: str) -> bytes:
    """synthesize_speech con la cache delle frasi fisse. La chiave contiene la funzione di
    sintesi stessa (cambia nei test) e la voce; mai in cache un audio vuoto. Gli errori di
    ElevenLabs passano al chiamante come prima."""
    if frase not in _FRASI_FISSE:
        return synthesize_speech(frase, api_key, voice_id)
    chiave = (synthesize_speech, voice_id, frase)
    audio = _cache_frasi.get(chiave)
    if audio is None:
        audio = synthesize_speech(frase, api_key, voice_id)
        if audio:
            if len(_cache_frasi) >= _CACHE_FRASI_MAX:
                _cache_frasi.clear()
            _cache_frasi[chiave] = audio
    return audio


def parte_parlata(testo: str) -> str:
    """Le prime frasi di `testo` da dire a voce (≤ _PARLATO_MAX_FRASI frasi e
    ≤ _PARLATO_MAX_CHAR caratteri); se il testo è più lungo aggiunge «Il resto è a
    schermo.». Testo corto → identico. V4: si dice solo il primo paragrafo (il dettaglio
    dopo la riga vuota, chiesto da ISTRUZIONE_VOCE_SCHERMO, si legge a schermo)."""
    pezzi = _PARAGRAFO.split(testo.strip(), maxsplit=1)
    if len(pezzi) == 2 and pezzi[1].strip():
        if _con_vado(testo, ""):
            # R-1055S-2: il «Vado?» che chiude la parte detta va DOPO «Il resto è a schermo.»:
            # l'operatore sente l'avviso e la domanda resta l'ultima cosa detta
            base = _senza_vado(pezzi[0])
            primo = parte_parlata(base) if base else ""
            primo = primo if primo.endswith(_PARLATO_RESTO) else primo + _PARLATO_RESTO
            return (primo + " " + _VADO).strip()
        primo = parte_parlata(pezzi[0])
        return primo if primo.endswith(_PARLATO_RESTO) else primo + _PARLATO_RESTO
    testo = " ".join(testo.split())  # R-574-4-M2: a capo e spazi doppi non contano
    frasi = _dividi_frasi(testo)
    parlato = ""
    for f in frasi[:_PARLATO_MAX_FRASI]:
        prova = f"{parlato} {f}".strip()
        if len(prova) > _PARLATO_MAX_CHAR:
            break
        parlato = prova
    if not parlato:  # prima frase già troppo lunga: taglio all'ultimo spazio
        parlato = testo[:_PARLATO_MAX_CHAR].rsplit(" ", 1)[0] if len(testo) > _PARLATO_MAX_CHAR else testo
    if parlato == testo:
        return parlato
    parlato += _PARLATO_RESTO
    return parlato + " " + _VADO if _con_vado(testo, parlato) else parlato


# V4 (V-2 ve #311): tetto LATO SERVER alle richieste a voce, oltre a quello della pagina: un
# client diverso o rotto non fa partire turni senza fine. GAS_VOICE_MAX_TURNI_ORA (default
# 60) richieste a voce (chiamate a Groq, V5) nell'ultima ora, poi 429 finché la finestra non scorre.
_MAX_TURNI_ORA_DEFAULT = 60


def _max_turni_ora() -> int:
    try:
        n = int(os.environ.get("GAS_VOICE_MAX_TURNI_ORA") or _MAX_TURNI_ORA_DEFAULT)
    except ValueError:
        log.warning("GAS_VOICE_MAX_TURNI_ORA non numerica: uso %d", _MAX_TURNI_ORA_DEFAULT)
        return _MAX_TURNI_ORA_DEFAULT
    return n if n > 0 else _MAX_TURNI_ORA_DEFAULT


# R8 fetta 1 (chat M2, sicurezza): C1 — tetto ai tentativi con token sbagliato per IP;
# C2 — tetto alle richieste a testo. Soglie proposte all'operatore in
# reports/proposta_voce_sicura.md; tutte e due configurabili.
_MAX_FALLITI_DEFAULT = 10  # tentativi falliti per IP in _FALLITI_FINESTRA_S, poi blocco
_FALLITI_FINESTRA_S = 600.0
_FALLITI_BLOCCO_S = 900.0
_FALLITI_MAX_IP = 1024  # IP ricordati al massimo (memoria limitata; piena → esce il più vecchio)
_MAX_TESTO_ORA_DEFAULT = 120


def _intero_env(nome: str, default: int) -> int:
    """Intero positivo da env; vuoto, non numerico o <= 0 → default (con avviso se scritto male)."""
    grezzo = os.environ.get(nome, "").strip()
    if not grezzo:
        return default
    try:
        n = int(grezzo)
    except ValueError:
        log.warning("%s non numerica: uso %d", nome, default)
        return default
    return n if n > 0 else default


def _bind_locale(bind: str) -> bool:
    """R8: indirizzo raggiungibile solo dal computer stesso (loopback IP o «localhost»; mai un
    nome host qualsiasi, anche se comincia con «127.», R-720-3-M2)."""
    b = bind.strip().lower()
    if b == "localhost":
        return True
    try:
        # solo IPv4 (bot #358 V-2): HTTPServer è solo IPv4, «::1» lo farebbe cadere all'avvio
        ip = ipaddress.ip_address(b)
        return isinstance(ip, ipaddress.IPv4Address) and ip.is_loopback
    except ValueError:
        return False


def _bind_tutte_le_interfacce(bind: str) -> bool:
    """R8 (bot #358 V-1): indirizzo «non specificato» (tutte le interfacce, IPv4 o IPv6): anche
    dentro un tunnel esporrebbe il server in chiaro sulle interfacce pubbliche."""
    try:
        return ipaddress.ip_address(bind.strip()).is_unspecified
    except ValueError:
        return False


def _bind_ip_letterale(bind: str) -> bool:
    """R8 (R-727-1-M2, R-728-1/2-M2): fuori da 127.0.0.1 si accetta solo un indirizzo IPv4
    scritto per intero (il server, HTTPServer, è solo IPv4). Un nome host, una forma abbreviata
    («0», «0x0»…) o un IPv6 (anche «IPv4 dentro IPv6», che secondo la versione di Python sfugge
    al controllo «tutte le interfacce») verrebbero risolti dal socket in un altro indirizzo, o
    farebbero cadere l'avvio con un errore non gestito."""
    try:
        return isinstance(ipaddress.ip_address(bind.strip()), ipaddress.IPv4Address)
    except ValueError:
        return False


def _env_acceso(nome: str) -> bool:
    return os.environ.get(nome, "").strip().lower() in ("1", "true", "on", "yes", "si", "sì")


def _voce_tutta_forte() -> bool:
    """GAS_VOCE_FORTE acceso: regole di _env_flag in gas.py (1/true/on/yes/si) più «sì»
    con l'accento (nota #565-M2: scritto in italiano, non deve restare spento in silenzio)."""
    return os.environ.get("GAS_VOCE_FORTE", "").strip().lower() in ("1", "true", "on", "yes", "si", "sì")


def cervello_voce(prompt: str, parlato: bool) -> tuple[Optional[str], str]:
    """(cervello, richiesta) per una richiesta della voce: «forte» solo cervello forte,
    «uso» prefisso senza richiesta (fail-closed: mai ai gratuiti), None turno normale.
    «/forte» vale sempre; la parola parlata solo se `parlato` (testo trascritto)."""
    from brains.router import prefisso_forte
    if not prompt.strip():
        return "uso", ""  # V-3 ve #304: fail-closed anche fuori dal gestore
    cervello, prompt = prefisso_forte(prompt)
    if cervello is None and parlato:
        m = _PAROLA_FORTE.match(prompt)
        if m:
            richiesta = re.sub(r"^\W+", "", m.group(1)).strip()
            if not richiesta:
                return "uso", ""
            cervello, prompt = "forte", richiesta
    if cervello is None and _voce_tutta_forte():
        cervello = "forte"
    return cervello, prompt


# R8 fetta 3 (B1 di reports/proposta_voce_sicura.md; deciso da M1 su delega dell'operatore
# il 17-12, l'operatore può cambiarlo): token di SESSIONE a scadenza. Il token lungo
# (GAS_VOICE_TOKEN) apre una sessione con POST /voce/sessione e riceve un token breve, casuale,
# valido GAS_VOICE_SESSIONE_ORE ore (default 12, al massimo 168) e solo nella memoria del
# server: un riavvio li revoca tutti, POST /voce/sessione/chiudi ne chiude uno (o tutti, col
# token lungo). Il token breve vale per ogni richiesta ma non apre altre sessioni: chi lo copia
# lo usa al più fino alla scadenza. Il token lungo resta valido come oggi finché i client non
# si aggiornano; con GAS_VOICE_SOLO_SESSIONE=1 vale solo per aprire e chiudere sessioni.
_ENDPOINT_SESSIONE = "/voce/sessione"
_ENDPOINT_SESSIONE_CHIUDI = "/voce/sessione/chiudi"
_SESSIONE_ORE_DEFAULT = 12
_SESSIONE_ORE_MAX = 168
_SESSIONI_MAX = 32  # sessioni ricordate al massimo; con tutte vive la nuova si rifiuta (429)
# R-998-1 (review del 17-12): una sessione scaduta si ricorda ancora per un giorno, così chi la
# usa riceve «sessione scaduta» e il tentativo non conta per il blocco dell'IP (sul Mac tutti i
# client arrivano da 127.0.0.1: un client col token vecchio bloccherebbe anche gli altri)
_SESSIONE_RICORDO_S = 86400.0
# Riserve della #496 (bot, verifica esterna, secondo passaggio di M1): al più
# _APERTURE_ORA sessioni nuove all'ora (oltre: 429, non conta per il blocco dell'IP); con
# _SESSIONI_MAX sessioni VIVE la nuova si rifiuta invece di far uscire una viva.
_APERTURE_ORA = 20


def _ricordo_fino(valore: float) -> float:
    """Fino a quando si ricorda una sessione: dalla scadenza, o dalla chiusura per una chiusa
    (valore negativo), più il giorno di ricordo."""
    return abs(valore) + _SESSIONE_RICORDO_S


def _ora_sessioni() -> float:
    """Orologio delle sessioni: tempo di orologio (time.time), non monotonic. Bot #496 V-1: su
    macOS il monotonic non avanza mentre il Mac dorme, e «12 ore» sarebbero 12 ore di Mac
    sveglio. Un orologio spostato all'indietro allunga la sessione di quanto è stato spostato."""
    return time.time()


def _sessione_secondi() -> float:
    return 3600.0 * min(_intero_env("GAS_VOICE_SESSIONE_ORE", _SESSIONE_ORE_DEFAULT),
                        _SESSIONE_ORE_MAX)


def _token_ok(received: str, expected: str) -> bool:
    """Confronto a tempo costante. False se uno dei due è vuoto."""
    if not received or not expected:
        return False
    return hmac.compare_digest(received.encode("utf-8"), expected.encode("utf-8"))


# R8 «risposta più rapida», fetta 1 (misurare, M1 2026-12-18): UNA riga per turno nel
# gas_debug.log (logger gas.voce.tempi) con i millisecondi per fase, per scoprire quale fase
# pesa davvero. Solo numeri, nomi di fase e nomi di cervello/modello: mai testo dell'utente,
# della risposta o token. «-» = fase assente (testo invece di audio, errore, niente voce).
# La legge `python -m modules.voice.tempi` (mediana, 90° percentile, massimo).
TEMPI_VOCE_PREFISSO = "TEMPI VOCE"
FASI_TEMPI_VOCE = ("stt", "cervello_prima_frase", "cervello", "tts_prima_frase",
                   "primo_audio", "totale")
_FORMATI_NOTI = frozenset({"audio+testo", "audio+testo+pezzi", "audio+pezzi"})
_NOME_NON_SICURO = re.compile(r"[^A-Za-z0-9._:/+-]")


def _ms(secondi: Optional[float]) -> str:
    if secondi is None or not isinstance(secondi, (int, float)) or secondi < 0:
        return "-"
    return str(int(round(secondi * 1000)))


def _nome_sicuro(nome: Any, lunghezza: int = 60) -> str:
    """Un nome (provider, modello, formato) adatto a una riga di log: niente spazi né
    caratteri strani, lunghezza capata; «-» se manca."""
    if not isinstance(nome, str) or not nome.strip():
        return "-"
    return _NOME_NON_SICURO.sub("_", nome.strip())[:lunghezza]


def riga_tempi_voce(secondi: Dict[str, Optional[float]], formato: str, ingresso: str,
                    esito: int, anticipo: bool = False, provider: Optional[str] = None,
                    modello: Optional[str] = None) -> str:
    """La riga TEMPI VOCE: fasi in FASI_TEMPI_VOCE (secondi → ms interi, «-» se assenti),
    poi formato della risposta, ingresso (audio/testo), codice HTTP, se la prima voce è
    venuta dall'anticipo, provider e modello. PURA."""
    parti = [TEMPI_VOCE_PREFISSO]
    parti += [f"{fase}={_ms(secondi.get(fase))}" for fase in FASI_TEMPI_VOCE]
    parti += [f"formato={_nome_sicuro(formato)}", f"ingresso={_nome_sicuro(ingresso)}",
              f"esito={int(esito)}", f"anticipo={'si' if anticipo else 'no'}",
              f"provider={_nome_sicuro(provider)}", f"modello={_nome_sicuro(modello)}"]
    return " ".join(parti)


class VoiceHandler(BaseHTTPRequestHandler):
    """Handler HTTP per POST /voice. Kernel e token iniettati dal runner prima del bind."""

    kernel: Any = None
    token: str = ""
    # Audit 10 nov (B1): socket del client. Il server è a un thread: una connessione muta o
    # un corpo che non arriva (anche senza token) non blocca la voce oltre questi secondi
    timeout = 60
    _capito: Optional[str] = None  # V6: trascrizione della richiesta in corso (per istanza)
    _tempi: Optional[Dict[str, float]] = None  # V7: secondi per pezzo della richiesta in corso
    _t0: float = 0.0
    # R8 fetta 1 (riga TEMPI VOCE): inizio del turno di Gas, secondi fino alla risposta
    # pronta, istante del primo audio pronto, cervello che ha risposto (solo nomi)
    _t_cervello0: Optional[float] = None
    _prima_frase_s: Optional[float] = None
    _t_primo_audio: Optional[float] = None
    _provider: Optional[str] = None
    _modello: Optional[str] = None
    _parlato: bool = False  # V11: la richiesta in corso è a voce (audio), non a testo
    turni_parlati: List[float] = []  # V4/V5: istanti delle chiamate a Groq (tetto orario)
    prove_voci: List[float] = []  # V8: istanti delle prove di voce ElevenLabs (tetto orario)
    # V8 (R-624-1-M2): id delle voci mostrate dall'ultimo elenco (già filtrate: niente
    # cloni); la prova accetta solo queste, non un id qualunque scritto a mano
    voci_ammesse: frozenset = frozenset()
    # V14: («voce», frase) e MP3 di «Sì, signore?»; una sola voce in cache (None = vuota)
    conferma_cache: Optional[Tuple[Tuple[str, str], bytes]] = None
    # V15 (V-2 bot #335): ultimo fallimento della conferma (chiave, istante): per
    # CONFERMA_PAUSA_ERRORE_S non si richiama ElevenLabs (server a un thread: niente attese
    # ripetute con ElevenLabs giù), il client suona il bip.
    conferma_errore: Optional[Tuple[Tuple[str, str], float]] = None
    _comando: Optional[str] = None  # V15: X-Gas-Comando della risposta in corso
    # V8b: voci della libreria mostrate dall'ultima ricerca {id: (proprietario, nome)};
    # si aggiungono all'account solo queste
    libreria_ammesse: Dict[str, Any] = {}
    aggiunte_voci: List[float] = []  # V8b: istanti delle aggiunte all'account (tetto orario)
    # R8 fetta 1 (C1): per IP, istanti dei tentativi falliti e fine del blocco (monotonic)
    falliti: Dict[str, List[float]] = {}
    bloccati: Dict[str, float] = {}
    turni_testo: List[float] = []  # R8 fetta 1 (C2): istanti delle richieste a testo
    # R8 fetta 3 (B1): token di sessione → scadenza (orologio, _ora_sessioni), solo in
    # memoria; una sessione CHIUSA ha valore negativo (−istante della chiusura): mai viva,
    # nemmeno con l'orologio spostato all'indietro (R-1005S-1)
    sessioni: Dict[str, float] = {}
    aperture: List[float] = []  # istanti (orologio) delle ultime sessioni aperte, tetto orario
    _token_lungo: bool = False  # la richiesta in corso usa GAS_VOICE_TOKEN (non una sessione)
    _sessione: Optional[str] = None  # token di sessione della richiesta in corso
    _scaduta: bool = False  # il Bearer è una sessione che c'era ma è scaduta (R-998-1)

    def log_message(self, fmt: str, *args: Any) -> None:
        log.info(fmt, *args)

    def _segna(self, pezzo: str, inizio: float) -> None:
        """V7: secondi spesi in un pezzo della richiesta (trascrizione, cervello, voce)."""
        if self._tempi is not None:
            self._tempi[pezzo] = round(time.monotonic() - inizio, 2)

    def _chiudi_tempi(self, code: int) -> Optional[Dict[str, float]]:
        """V7: tempi della richiesta + totale nel server; una riga INFO nel solo
        gas_debug.log (logger gas.voce.tempi) per ogni richiesta che ha speso qualcosa.
        Solo numeri."""
        if self._tempi is None or not self._tempi:
            return None
        fine = time.monotonic()
        tempi = dict(self._tempi, server=round(fine - self._t0, 2))
        self._tempi = None  # una sola volta per richiesta
        _log_tempi.info("tempi voce (%s): %s", code,
                        " ".join(f"{k}={v:.2f}s" for k, v in tempi.items()))
        self._scrivi_tempi_voce(code, tempi, fine)
        return tempi

    def _segna_primo_audio(self) -> None:
        """R8 fetta 1: istante del PRIMO audio pronto della richiesta (una volta sola)."""
        if self._t_primo_audio is None:
            self._t_primo_audio = time.monotonic()

    def _scrivi_tempi_voce(self, code: int, tempi: Dict[str, float], fine: float) -> None:
        """R8 fetta 1: la riga TEMPI VOCE (riga_tempi_voce) nel gas_debug.log. La prima frase
        è quella anticipata se la sua voce è andata davvero al client (inviata subito o
        presa dalla risposta a pezzi); altrimenti la risposta intera, pronta a fine turno.
        Fail-safe §9: un errore qui si logga e il turno prosegue."""
        try:
            ant = getattr(self, "_anticipo", None)
            # bot #509 V-1: l'anticipo conta solo se è stato davvero il PRIMO audio (inviato
            # subito, o preso dai pezzi come prima frase): con l'annuncio dei compiti finiti
            # davanti (prefisso) il primo audio sentito è l'annuncio, non la frase anticipata
            usata = ant is not None and ant.t_frase is not None and (
                getattr(self, "_frase_anticipata", None) is not None
                or getattr(self, "_anticipo_primo", False))
            prima: Optional[float] = self._prima_frase_s
            tts: Optional[float] = tempi.get("voce")
            if usata and self._t_cervello0 is not None:
                prima = ant.t_frase - self._t_cervello0
                tts = (ant.t_audio - ant.t_frase) if ant.t_audio is not None else None
            primo = (self._t_primo_audio - self._t0
                     if self._t_primo_audio is not None else None)
            formato = self._formato()
            if formato not in _FORMATI_NOTI:
                formato = "mp3" if self._wants_audio() else "json"
            elif formato == _FORMATO_PEZZI_VOCE and not self._parlato:
                formato = "json"  # R-1026S-2: a testo questo formato riceve solo JSON (V11)
            _log_tempi.info("%s", riga_tempi_voce(
                {"stt": tempi.get("trascrizione"), "cervello_prima_frase": prima,
                 "cervello": tempi.get("cervello"), "tts_prima_frase": tts,
                 "primo_audio": primo, "totale": fine - self._t0},
                formato, "audio" if self._parlato else "testo", code, anticipo=usata,
                provider=self._provider, modello=self._modello))
        except Exception as exc:  # §9: la misura non rompe mai il turno
            log.warning("riga TEMPI VOCE non scritta (%s)", type(exc).__name__)

    def _invia_anticipo(self, frase: str, audio: bytes) -> None:
        """Dal filo della sintesi anticipata: se il turno non ha ancora risposto, apre la
        risposta NDJSON e manda subito la voce della prima frase (riga {"audio", "anticipo"}).
        Il resto (content, altre frasi, fine) lo manda `_do_pezzi_response` a turno finito,
        senza ripetere questa frase se la risposta finale comincia con lei."""
        if _PAROLA_NELLA_FRASE.search(frase):
            # il client decide se Gas si può interrompere dal testo intero (eco delle casse,
            # riserva #336), che qui non c'è ancora: la frase con la parola aspetta il turno
            return
        with self._risposta_lock:
            if getattr(self, "_risposta_stato", "chiusa") != "attesa":
                return
            self._risposta_stato = "chiusa"  # se l'invio fallisce non si riprova
            self.send_response(200)
            self.send_header("Content-Type", "application/x-ndjson; charset=utf-8")
            self.end_headers()
            riga = {"audio": base64.b64encode(audio).decode("ascii"), "anticipo": True}
            self.wfile.write(json.dumps(riga).encode("utf-8") + b"\n")
            self.wfile.flush()
            self._risposta_stato = "anticipata"
            self._frase_anticipata = frase
            self._segna("prima_voce", self._t0)
            self._segna_primo_audio()

    def _prendi_risposta(self) -> bool:
        """Il turno prende la risposta: da qui il filo della sintesi non manda più nulla.
        True se la prima frase è già partita (intestazioni NDJSON già inviate)."""
        lock = getattr(self, "_risposta_lock", None)
        if lock is None:
            return False
        with lock:
            anticipata = self._risposta_stato == "anticipata"
            self._risposta_stato = "chiusa" if not anticipata else "anticipata"
            return anticipata

    def _send_json(self, code: int, payload: Dict[str, Any]) -> None:
        if self._prendi_risposta():
            # la prima frase è già partita a NDJSON: l'errore (o la risposta senza voce)
            # viaggia come riga, poi la fine
            tempi = self._chiudi_tempi(code)
            righe: List[Dict[str, Any]] = []
            if code >= 400:
                # revisore #799 R2: «errore_turno» fa suonare al client il bip d'errore
                # (prima, col 500, suonava; ora la prima frase è già partita)
                righe.append({"errore_voce": str(payload.get("error") or "Errore"),
                              "errore_turno": True})
            else:
                righe.append({k: v for k, v in payload.items() if k != "audio"})
            righe.append({"fine": True, **({"tempi": tempi} if tempi else {})})
            try:
                for r in righe:
                    self.wfile.write(json.dumps(r, ensure_ascii=False).encode("utf-8") + b"\n")
                self.wfile.flush()
            except OSError as exc:
                log.warning("voce anticipata: client chiuso (%s)", type(exc).__name__)
            return
        tempi = self._chiudi_tempi(code)
        if tempi is not None:
            payload = dict(payload, tempi=tempi)
        body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def _send_audio(self, data: bytes, tipo: str = "audio/mpeg") -> None:
        if self._prendi_risposta():  # revisore #799 R3: mai dopo un anticipo (formato a righe)
            self._send_json(500, {"error": "risposta audio dopo la prima frase anticipata"})
            return
        tempi = self._chiudi_tempi(200)
        self.send_response(200)
        self.send_header("Content-Type", tipo)
        if tempi is not None:  # V7: con l'MP3 grezzo i tempi viaggiano in un'intestazione
            self.send_header("X-Gas-Tempi", ";".join(f"{k}={v}" for k, v in tempi.items()))
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def _wants_audio(self) -> bool:
        """True se il client dichiara Accept: audio/mpeg o audio/* (non audio generico */*).
        Retrocompatibile: senza header (o Accept: application/json) → False → risposta JSON."""
        accept = self.headers.get("Accept", "")
        return "audio/mpeg" in accept or "audio/*" in accept

    def _check_auth(self) -> bool:
        """Verifica il token bearer. Logga ogni fallimento con IP; MAI il token ricevuto."""
        # bot #496 V-4: lo stato della richiesta si azzera PRIMA di ogni uscita
        self._token_lungo, self._sessione, self._scaduta = False, None, False
        hdr = self.headers.get("Authorization", "")
        parts = hdr.split(" ", 1)
        if len(parts) != 2 or parts[0].lower() != "bearer":
            log.warning("AUTH FAIL ip=%s motivo=header_mancante_o_malformato", self.client_address[0])
            return False
        ricevuto = parts[1].strip()
        if _token_ok(ricevuto, self.token):
            self._token_lungo = True
            return True
        # R8 fetta 3: un token di sessione non scaduto (confronto a tempo costante con TUTTE)
        adesso = _ora_sessioni()
        trovato, scaduta = None, False
        for tok, scade in type(self).sessioni.items():
            if _token_ok(ricevuto, tok):
                if scade > adesso:
                    trovato = tok
                else:
                    scaduta = True
        if trovato is not None:
            self._sessione = trovato
            return True
        if scaduta:
            self._scaduta = True
            log.warning("AUTH FAIL ip=%s motivo=sessione_scaduta", self.client_address[0])
            return False
        log.warning("AUTH FAIL ip=%s motivo=token_non_valido", self.client_address[0])
        return False

    def _host_ammesso(self) -> bool:
        """R8 (R-731-1-M2, DNS rebinding): una pagina web su un dominio qualsiasi può far
        risolvere il suo nome sul computer e parlare al server come se fosse «locale». Il
        browser però manda il nome del dominio nell'header Host: si accettano solo
        «localhost» o un indirizzo IP (l'unico modo di arrivare davvero al server); un nome
        di dominio riceve 403 prima del controllo del token e non conta per il blocco. Una
        richiesta senza Host (client non browser, HTTP/1.0) passa al controllo del token."""
        host = (self.headers.get("Host") or "").strip().lower()
        if not host:
            return True
        if host.startswith("["):
            nome = host[1:host.find("]")] if "]" in host else host
        elif host.count(":") == 1:
            nome = host.split(":", 1)[0]
        else:
            nome = host
        if nome == "localhost":
            return True
        try:
            ipaddress.ip_address(nome)
            return True
        except ValueError:
            log.warning("HOST RIFIUTATO ip=%s", self.client_address[0])
            return False

    def _autorizza(self) -> bool:
        """R8 fetta 1 (C1): controllo del token con tetto ai tentativi falliti per IP. Manda da sé
        la risposta di rifiuto (403 se l'Host è un nome di dominio, 429 se l'IP è bloccato,
        401 se il token è sbagliato) e dice se
        la richiesta può proseguire. Un IP bloccato riceve 429 anche col token giusto, finché il
        blocco non scade: chi indovina non può sapere quando ha indovinato. Nel log solo IP ed
        esito, mai il token."""
        if not self._host_ammesso():
            self._send_json(403, {"error": "Host non ammesso"})
            return False
        cls = type(self)
        ip = str(self.client_address[0])
        adesso = time.monotonic()
        # sempre copie riassegnate sulla classe del server: mai un dict condiviso con
        # VoiceHandler o con altri server nello stesso processo (test)
        bloccati = {k: v for k, v in cls.bloccati.items() if v > adesso}
        falliti = {k: v for k, v in cls.falliti.items() if v and adesso - v[-1] < _FALLITI_FINESTRA_S}
        if ip in bloccati:
            cls.bloccati, cls.falliti = bloccati, falliti
            log.warning("AUTH BLOCCATO ip=%s", ip)
            self._send_json(429, {"error": "Troppi tentativi non autorizzati: riprova più tardi."})
            return False
        if self._check_auth():
            cls.bloccati, cls.falliti = bloccati, falliti
            if (self._token_lungo and _env_acceso("GAS_VOICE_SOLO_SESSIONE")
                    and self.path not in (_ENDPOINT_SESSIONE, _ENDPOINT_SESSIONE_CHIUDI)):
                # R8 fetta 3: token giusto ma usato fuori posto: non è un tentativo, non conta
                log.warning("AUTH TOKEN LUNGO FUORI SESSIONE ip=%s", ip)
                self._send_json(401, {"error": ("Il token lungo serve solo ad aprire una "
                                                f"sessione ({_ENDPOINT_SESSIONE}).")})
                return False
            return True
        if self._scaduta:
            # R-998-1: token di una sessione scaduta (ancora ricordata): non è un tentativo
            cls.bloccati, cls.falliti = bloccati, falliti
            self._send_json(401, {"error": f"Sessione scaduta: riaprila ({_ENDPOINT_SESSIONE})."})
            return False
        parti = self.headers.get("Authorization", "").split(" ", 1)
        if len(parti) != 2 or parti[0].lower() != "bearer" or not parti[1].strip():
            # bot #358 V-1: senza «Bearer <token>» non si sta provando un token, quindi non
            # conta per il blocco. Una pagina web qualsiasi può mandare al server locale
            # richieste senza header (img, fetch no-cors) ma non può aggiungere Authorization
            # senza preflight, che qui fallisce: così non può bloccare la voce dell'operatore.
            cls.bloccati, cls.falliti = bloccati, falliti
            self._send_json(401, {"error": "Unauthorized"})
            return False
        recenti = [t for t in falliti.pop(ip, []) if adesso - t < _FALLITI_FINESTRA_S] + [adesso]
        if len(recenti) >= _intero_env("GAS_VOICE_MAX_FALLITI", _MAX_FALLITI_DEFAULT):
            # memoria piena (R-720-4-M2, bot #358): esce il blocco che scade per primo, mai
            # si smette di bloccare l'IP che ha appena raggiunto la soglia
            if len(bloccati) >= _FALLITI_MAX_IP:
                del bloccati[min(bloccati, key=bloccati.__getitem__)]
            bloccati[ip] = adesso + _FALLITI_BLOCCO_S
            log.warning("AUTH BLOCCO ip=%s per %d s", ip, int(_FALLITI_BLOCCO_S))
            cls.bloccati, cls.falliti = bloccati, falliti
            self._send_json(429, {"error": "Troppi tentativi non autorizzati: riprova più tardi."})
            return False
        if len(falliti) >= _FALLITI_MAX_IP:
            # memoria piena: esce l'IP col tentativo più vecchio, l'IP nuovo si conta sempre
            del falliti[min(falliti, key=lambda k: falliti[k][-1])]
        falliti[ip] = recenti
        cls.bloccati, cls.falliti = bloccati, falliti
        self._send_json(401, {"error": "Unauthorized"})
        return False

    def _apri_sessione(self) -> None:
        """R8 fetta 3: nuovo token di sessione, SOLO col token lungo (un token di sessione non
        si rinnova da sé). Nel log solo IP e durata, mai il token."""
        if not self._token_lungo:
            self._send_json(403, {"error": "Una sessione si apre solo col token lungo."})
            return
        cls = type(self)
        adesso = _ora_sessioni()
        durata = _sessione_secondi()
        # secondo passaggio di M1 sulla #496: tetto alle aperture (una raffica col token lungo
        # non riempie la memoria né fa girare le sessioni); 429 che non conta per il blocco
        # R-1005S-2: con l'orologio spostato all'indietro un'apertura «nel futuro» non conta
        aperture = [t for t in cls.aperture if 0.0 <= adesso - t < 3600.0]
        if len(aperture) >= _APERTURE_ORA:
            cls.aperture = aperture
            log.warning("SESSIONE RIFIUTATA ip=%s motivo=troppe_aperture", self.client_address[0])
            self._send_json(429, {"error": (f"Troppe sessioni aperte nell'ultima ora "
                                            f"({_APERTURE_ORA}): riprova più tardi.")})
            return
        sessioni = {k: v for k, v in cls.sessioni.items() if _ricordo_fino(v) > adesso}
        vive = sum(1 for v in sessioni.values() if v > adesso)
        if vive >= _SESSIONI_MAX:
            # verifica esterna #496: mai far uscire una sessione VIVA di un altro client
            cls.sessioni, cls.aperture = sessioni, aperture
            log.warning("SESSIONE RIFIUTATA ip=%s motivo=sessioni_piene", self.client_address[0])
            # verifica esterna #498 V-3: col token lungo /voce/sessione/chiudi le chiude TUTTE
            self._send_json(429, {"error": (f"Già {_SESSIONI_MAX} sessioni aperte: aspetta che "
                                            "una scada, oppure chiudile tutte col token lungo "
                                            f"({_ENDPOINT_SESSIONE_CHIUDI}).")})
            return
        # escono solo scadute o chiuse (con vive < _SESSIONI_MAX ce n'è sempre una), per prima
        # quella che si dimenticherebbe prima (bot #498 V-1: una chiusa vale −istante, quindi
        # il minimo sul valore faceva uscire la chiusa più RECENTE, la più probabile da riusare).
        # R-1012S-1: le vive in fondo comunque, anche se l'orologio è tornato indietro (una
        # chiusa «nel futuro» si ricorderebbe più a lungo di una viva)
        while len(sessioni) >= _SESSIONI_MAX:
            del sessioni[min(sessioni, key=lambda k: (sessioni[k] > adesso,
                                                      _ricordo_fino(sessioni[k])))]
        tok = secrets.token_hex(32)
        sessioni[tok] = adesso + durata
        cls.sessioni, cls.aperture = sessioni, aperture + [adesso]
        log.warning("SESSIONE APERTA ip=%s durata=%d s (attive %d)", self.client_address[0],
                    int(durata), vive + 1)
        self._send_json(200, {"token": tok, "scade_tra_s": int(durata)})

    def _chiudi_sessione(self) -> None:
        """R8 fetta 3: col token di sessione chiude quella sessione; col token lungo le chiude
        tutte (revoca). Nel log solo IP e quante, mai il token."""
        cls = type(self)
        adesso = _ora_sessioni()
        # bot #496 V-1 (91e76beb): una sessione chiusa resta ricordata come SCADUTA per il giorno
        # di ricordo, così chi la riusa riceve «sessione scaduta» e non fa bloccare l'IP
        sessioni = dict(cls.sessioni)
        if self._token_lungo:
            vive = [k for k, v in sessioni.items() if v > adesso]
        else:
            vive = [k for k in (self._sessione,) if k and sessioni.get(k, 0) > adesso]
        for k in vive:
            sessioni[k] = -adesso  # R-1005S-1: chiusa per sempre, non «scade adesso»
        chiuse = len(vive)
        cls.sessioni = sessioni
        if self._token_lungo:
            # R-1005S-3: «chiudi tutte» (revoca col token lungo) azzera anche il tetto alle
            # aperture, così dopo una revoca i client possono riaprire subito
            cls.aperture = []
        log.warning("SESSIONE CHIUSA ip=%s chiuse=%d", self.client_address[0], chiuse)
        self._send_json(200, {"chiuse": chiuse})

    def end_headers(self) -> None:
        """V15: un comando per il client (oggi solo «pausa») viaggia in X-Gas-Comando, in ogni
        formato di risposta (JSON, MP3, NDJSON)."""
        if self._comando:
            self.send_header("X-Gas-Comando", self._comando)
        super().end_headers()

    def do_POST(self) -> None:
        self._comando = None
        self._t0 = time.monotonic()
        self._tempi = {}
        self._t_cervello0 = self._prima_frase_s = self._t_primo_audio = None
        self._provider = self._modello = None
        self._capito = None  # V-3 bot #318: mai il «capito» di un'altra richiesta (keep-alive)
        self._finiti_jobs = None  # R-711-3-M2: mai i compiti di un'altra richiesta
        self._esiti_voce = None  # F3b: idem per gli esiti delle richieste di sviluppo
        self._anticipo: Optional[AnticipoVoce] = None  # voce rapida: mai quello di un'altra
        # Prima frase subito (notte 11-12/11): stato della risposta condiviso col filo della
        # sintesi anticipata. «attesa» = nessuna risposta ancora; «anticipata» = intestazioni
        # NDJSON e prima frase già partite; «chiusa» = il turno ha preso la risposta.
        self._risposta_lock = threading.Lock()
        self._risposta_stato = "attesa"
        self._frase_anticipata: Optional[str] = None
        self._anticipo_primo = False  # bot #509 V-1: la prima frase dei pezzi era l'anticipo
        self._parlato = False
        if self.path in (_ENDPOINT_SESSIONE, _ENDPOINT_SESSIONE_CHIUDI):  # R8 fetta 3
            if not self._autorizza():
                return
            try:
                n = int(self.headers.get("Content-Length", 0) or 0)
            except ValueError:
                n = -1
            if not 0 <= n <= 4096:
                self._send_json(400, {"error": "Content-Length non valido"})
                return
            self._tempi = None
            if n:
                self.rfile.read(n)  # corpo ignorato (keep-alive pulito)
            if self.path == _ENDPOINT_SESSIONE:
                self._apri_sessione()
            else:
                self._chiudi_sessione()
            return
        if self.path in ("/voci/prova", "/voci/aggiungi"):  # V8/V8b: prova o aggiunta di una voce
            if not self._autorizza():
                return
            try:
                n = int(self.headers.get("Content-Length", 0) or 0)
            except ValueError:
                n = -1
            if not 0 <= n <= 4096:
                self._send_json(400, {"error": "Content-Length non valido"})
                return
            self._tempi = None
            corpo = self.rfile.read(n) if n else b""
            (self._prova_voce if self.path == "/voci/prova" else self._aggiungi_voce)(corpo)
            return
        if self.path != _ENDPOINT:
            self._send_json(404, {"error": "Not Found"})
            return

        if not self._autorizza():
            return

        try:
            length = int(self.headers.get("Content-Length", 0) or 0)
        except ValueError:
            self._send_json(400, {"error": "Content-Length non valido"})
            return
        if length > _MAX_CORPO_BYTE:  # audit 10 nov: tetto prima di leggere
            self._send_json(413, {"error": "Richiesta troppo grande"})
            return
        raw = self.rfile.read(length) if length > 0 else b""
        # V-2 bot #322: il caricamento dell'audio dalla pagina è «rete», non tempo del server
        self._t0 = time.monotonic()

        content_type = self.headers.get("Content-Type", "")
        ct_base = content_type.split(";")[0].strip().lower()
        is_audio = ct_base.startswith("audio/") or ct_base == "multipart/form-data"

        self._parlato = is_audio
        if is_audio:
            # V4 (V-2 ve #311, R-580-2-M2): tetto orario delle richieste a voce controllato PRIMA
            # della trascrizione, così oltre il tetto non si spende nemmeno Groq
            tetto = _max_turni_ora()
            if len(self._turni_recenti()) >= tetto:
                self._send_json(429, {"error": (
                    f"Troppe richieste a voce nell'ultima ora ({tetto}, GAS_VOICE_MAX_TURNI_ORA): "
                    "nessun lavoro avviato. Riprova più tardi o scrivi.")})
                return
            prompt = self._do_stt(raw, content_type)
            if prompt is None:
                return  # risposta (errore o «non ho capito») già inviata
            self._capito = prompt  # V6: la pagina mostra «Ho capito: …»
            if _SOLO_PAUSA.match(prompt):  # V15: «pausa»/«standby»: nessun turno, il client si ferma
                self._comando = COMANDO_PAUSA
                self._annulla_via()  # V-2 verifica esterna #542: «basta» chiude anche il «Vado?»
                if self._seguito():
                    # V-2 bot #339 su 312cd86: nel seguito «basta!» può venire dalla stanza o
                    # dalla TV: la conversazione si chiude lo stesso, ma senza voce
                    self._send_json(200, {"content": "", "pausa": True})
                    return
                self._rispondi_senza_turno(RISPOSTA_PAUSA, "pausa")
                return
            if _SOLO_ATTIVAZIONE.match(prompt):  # V13: solo «Hey Jarvis»: nessun turno
                # Bot #350 V-5: anche la sola parola di attivazione dice i compiti finiti
                # (i turni dopo sono seguiti, dove non si leggono)
                finiti = "" if self._seguito() else self._compiti_finiti()
                self._rispondi_senza_turno(_RISPOSTA_ATTIVAZIONE, "attivazione", prefisso=finiti)
                return
            if self._seguito():
                # decisione del 29/11: il «sì» di conferma prima del filtro dei frammenti
                # (un «sì» da solo sarebbe scartato come parlato della stanza)
                confermato = self._conferma_nel_seguito(prompt)
                if confermato is not None:
                    self._rispondi_senza_turno(confermato, "annulla")
                    return
                if self._via_nel_seguito(prompt):  # V1: il sì al «Vado?» senza attivazione
                    self._rispondi_senza_turno(RISPOSTA_VIA_SEGUITO_FIRMA if self._seguito_in_finestra()
                                               else RISPOSTA_VIA_SEGUITO, "via")
                    return
            # V1/V3: «a che punto sei?» dallo stato vero. V-1 bot #542 su 8de18abb: solo con la
            # parola di attivazione; nel seguito la frase passa dal filtro del parlato della
            # stanza come tutte (R-675-1-M2), mai lo stato dei compiti a chi parla nella stanza
            if not self._seguito() and chiede_avanzamento(prompt):
                finiti = self._compiti_finiti()  # prima: segna i finiti già detti
                self._rispondi_senza_turno(self._avanzamento(), "avanzamento", prefisso=finiti)
                return
            if self._seguito() and seguito_da_scartare(prompt):
                # filtro più severo (10 nov): frammento della stanza → chiude, nessun turno
                log.info("seguito scartato senza cervello: frammento")
                self._chiudi_seguito()
                return
            if not self._seguito():
                # 17/11: mai «Jarways» come nome al cervello. Nel seguito no (R-806-1): lì il
                # vocativo «Jarvis, …» è il segno più forte che la frase è per Gas
                prompt = togli_parola_in_testa(prompt)
                # Mani alla voce F3b: «annulla richiesta N» dopo la parola di attivazione (mai
                # nel seguito, parlato della stanza): risponde il codice, nessun turno
                annullo = self._annulla_richiesta(prompt)
                if annullo is not None:
                    self._rispondi_senza_turno(annullo, "annulla")
                    return
            elif self._merge_dal_mac(prompt):
                # bot #415 V-2: nel seguito l'annullo no (parlato della stanza), ma «mergia N»
                # riceve lo stesso la risposta fissa invece di arrivare al modello
                from modules.sviluppo.cassetta import RISPOSTA_SOLO_TELEGRAM
                self._rispondi_senza_turno(RISPOSTA_SOLO_TELEGRAM, "annulla")
                return
        else:
            try:
                data: Dict[str, Any] = json.loads(raw) if raw else {}
            except (json.JSONDecodeError, ValueError):
                self._send_json(400, {"error": "Body JSON non valido"})
                return

            # Audit 10 nov (B5): JSON valido ma di forma sbagliata ([] o {"prompt": 123})
            # → 400, non una connessione chiusa senza risposta
            if not isinstance(data, dict) or not isinstance(data.get("prompt") or "", str):
                self._send_json(400, {"error": "Body JSON non valido"})
                return
            prompt = (data.get("prompt") or "").strip()
            if not prompt:
                self._send_json(400, {"error": "Campo 'prompt' mancante o vuoto"})
                return
            if len(prompt) > _MAX_PROMPT_CHAR:
                self._send_json(413, {"error": f"Testo troppo lungo (oltre {_MAX_PROMPT_CHAR} caratteri)"})
                return
            # bot #415 V-2: anche il testo scritto dal client del Mac passa dall'annullo e dal
            # rifiuto del merge, prima del modello (come su Telegram)
            annullo = self._annulla_richiesta(prompt)
            if annullo is not None:
                self._rispondi_senza_turno(annullo, "annulla")
                return

        # R-ve269-2 + V1: «/forte», «forte …» parlato o GAS_VOCE_FORTE → solo forte, mai ai gratuiti
        cervello, prompt = cervello_voce(prompt, parlato=is_audio)
        if cervello == "uso":
            if not is_audio:
                self._send_json(400, {"error": _USO_FORTE})
            elif self._seguito():  # V-1 ve #339: «forte» captato dalla stanza: niente voce
                self._chiudi_seguito()
            else:
                self._rispondi_senza_turno(_USO_FORTE_PARLATO, "uso")
            return

        testo_ora: Optional[float] = None
        if not is_audio:
            # R8 fetta 1 (C2): tetto orario anche alle richieste a testo (ogni turno spende il
            # cervello); controllato prima del turno, così oltre il tetto non parte nessun lavoro.
            # Controllato PRIMA di V12 (un testo rifiutato qui non consuma il tetto voce,
            # R-720-1-M2) ma contato DOPO, solo se anche V12 lascia passare (R-722-1-M2)
            tetto_testo = _intero_env("GAS_VOICE_MAX_TESTO_ORA", _MAX_TESTO_ORA_DEFAULT)
            adesso = time.monotonic()
            testi = [t for t in type(self).turni_testo if adesso - t < 3600]
            if len(testi) >= tetto_testo:
                type(self).turni_testo = testi
                self._send_json(429, {"error": (
                    f"Troppe richieste a testo nell'ultima ora ({tetto_testo}, "
                    "GAS_VOICE_MAX_TESTO_ORA): nessun lavoro avviato. Riprova più tardi.")})
                return
            type(self).turni_testo = testi
            testo_ora = adesso

        if (not is_audio and self._sintesi_a_testo()
                and os.environ.get("ELEVENLABS_API_KEY", "").strip()):
            # V12 (R-663-1-M2, decisione dell'operatore): anche una richiesta a TESTO che chiede
            # la risposta a voce spende ElevenLabs, quindi conta nel tetto orario; controllata
            # prima del turno, così oltre il tetto non parte nessun lavoro. Senza chiave
            # ElevenLabs non si spende nulla e non conta (R-665-3-M2, come i rifiuti locali V5)
            tetto = _max_turni_ora()
            if len(self._turni_recenti()) >= tetto:
                self._send_json(429, {"error": (
                    f"Troppe richieste a voce nell'ultima ora ({tetto}, GAS_VOICE_MAX_TURNI_ORA): "
                    "nessun lavoro avviato. Riprova più tardi o chiedi la risposta solo a testo.")})
                return
            type(self).turni_parlati = self._turni_recenti() + [time.monotonic()]

        if testo_ora is not None:
            type(self).turni_testo = type(self).turni_testo + [testo_ora]

        t_cervello: Optional[float] = None
        try:
            result_content: Optional[str] = None
            strumento_negato = False  # V15: turno effimero che chiedeva uno strumento
            # R-1006R7M-2: al server voce (col token) parla l'operatore
            kw: Dict[str, Any] = {"mittente_operatore": True}
            if cervello == "forte":
                kw["cervello"] = "forte"
            if is_audio:  # V3/V4: risposte a voce corte, col dettaglio a schermo se c'è
                kw["istruzione_turno"] = istruzione_turno_voce(self._vuole_audio_testo())
                if self._seguito():  # V15: prima decidere se il parlato è per Gas
                    kw["istruzione_turno"] += " " + ISTRUZIONE_SEGUITO
                    # R-675-1-M2: parlato della stanza (terzi, TV) = possibili dati personali:
                    # solo il cervello forte, mai i gratuiti (CLAUDE.md §2); forte fermo →
                    # errore dichiarato e il client chiude la conversazione. NB: la trascrizione
                    # (Groq Whisper) riceve l'audio anche qui, come per tutta la voce: rischio
                    # accettato dall'operatore il 6 nov (V-2 bot #339, R-684-2-M2)
                    kw["cervello"] = "forte"
                    # R-675-1-M2 (scelta A dell'operatore): turno effimero nel kernel: nessuno
                    # strumento offerto, niente storia condivisa del parlato della stanza
                    kw["effimero"] = True
            t_cervello = time.monotonic()
            self._t_cervello0 = t_cervello
            if is_audio:  # voce rapida (fetta 2): profilo del turno parlato nel kernel
                kw["voce"] = True
                chiave_tts = os.environ.get("ELEVENLABS_API_KEY", "").strip()
                if (chiave_tts and not self._seguito()
                        and self._formato() in (_FORMATO_PEZZI, _FORMATO_PEZZI_VOCE)):
                    # voce rapida: la prima frase si sintetizza mentre il cervello finisce
                    # Revisore #799 (MEDIA): con compiti finiti da annunciare la risposta
                    # comincia con loro (prefisso): niente invio anticipato in quel caso
                    subito = (self._vuole_righe_senza_schermo()
                              and not self._compiti_finiti())
                    self._anticipo = AnticipoVoce(
                        chiave_tts, _voce_tts(),
                        pronto=self._invia_anticipo if subito else None)
                    kw["su_testo_voce"] = self._anticipo.testo
            turno = self.kernel.run_turn(prompt, **kw)
            try:
                for event in turno:
                    etype = event.get("type")
                    if etype == "final":
                        result_content = event.get("content", "")
                        strumento_negato = bool(event.get("strumento_negato"))
                        self._segna("cervello", t_cervello)
                        # R8 fetta 1: risposta pronta; chi ha risposto (solo i nomi, §8)
                        self._prima_frase_s = time.monotonic() - t_cervello
                        self._provider = event.get("provider")
                        self._modello = event.get("modello")
                        break
                    elif etype == "error":
                        self._segna("cervello", t_cervello)
                        if is_audio and self._seguito():
                            # V-2 verifica esterna #542: il seguito forse cambiava il piano e
                            # non è arrivato: il «Vado?» di prima non vale più
                            self._annulla_via()
                        self._send_json(500, {"error": event.get("content", "Errore pipeline")})
                        return
                    # type="tool_res": consumato in silenzio
            finally:
                # R-677-1-M2: il kernel chiude il turno (e il turno effimero rimette la storia
                # vera) SUBITO, non quando il generatore viene raccolto
                close = getattr(turno, "close", None)
                if callable(close):
                    close()
        except Exception as exc:
            if t_cervello is not None:  # R-614-1-M2: anche un cervello che si rompe ha un tempo
                self._segna("cervello", t_cervello)
            log.warning("run_turn eccezione: %s", exc)
            self._send_json(500, {"error": "Errore interno del kernel"})
            return

        if result_content is None:
            if t_cervello is not None:  # V-2 ve #322: turno finito senza final né error (V-3 bot: tipo)
                self._segna("cervello", t_cervello)
            self._send_json(500, {"error": "Nessuna risposta dal kernel"})
            return

        if is_audio and self._seguito() and strumento_negato:
            # R-1049S-2: il seguito chiedeva di fare qualcosa (forse un piano cambiato) e non entra
            # nella storia: il «Vado?» di prima non vale più
            self._annulla_via()
            self._rispondi_senza_turno(RISPOSTA_SERVE_ATTIVAZIONE, "serve_attivazione")
            return

        if is_audio and self._seguito() and (_NON_PER_ME.search(result_content)
                                             or not result_content.strip()):
            # V15: parlato non rivolto a Gas: niente voce né testo (privacy della stanza)
            log.info("turno di seguito non rivolto a Gas: conversazione chiusa")
            self._chiudi_seguito()
            return

        if is_audio and self._seguito():
            # V15 punto 1 (sì dell'operatore via M1, V-1 (a) bot #339): il seguito rivolto a
            # Gas entra nella storia vera (il turno effimero non l'ha scritta), così il
            # seguito dopo lo ricorda. Il generatore è già chiuso: storia vera ripristinata.
            registra = getattr(self.kernel, "registra_seguito", None)
            salvato = False
            if callable(registra):
                try:
                    salvato = bool(registra(prompt, result_content))
                    if not salvato:
                        log.warning("seguito rivolto a Gas non salvato nella storia")
                except Exception as exc:  # §9: la risposta parte lo stesso
                    log.warning("registra_seguito eccezione: %s", exc)
            if not salvato:
                # R-1050S-2: seguito con risposta ma forse non nella storia: il «Vado?» di prima
                # non vale più (come R-1049S-2)
                self._annulla_via()

        # Fetta 3.2: compiti in sottofondo finiti, solo nei turni a voce di attivazione
        finiti = self._compiti_finiti() if (is_audio and not self._seguito()) else ""

        if self._vuole_audio_testo() or self._vuole_righe_senza_schermo():
            self._do_audio_testo_response(result_content, prefisso=finiti)
        elif self._wants_audio() and self._formato() != _FORMATO_PEZZI_VOCE:
            parlato = testo_tts_col_vado(result_content)  # V-1 bot #542 su 2c3a11da
            self._do_tts_response(f"{finiti} {parlato}".strip() if finiti else parlato)
        else:
            if finiti:
                result_content = f"{finiti}\n\n{result_content}"
            out: Dict[str, Any] = {"content": result_content}
            if self._capito is not None:
                out["capito"] = self._capito
            self._send_json(200, out)
            # R-711-2-M2: a testo il client lo mostra; segnati DOPO l'invio riuscito
            self._segna_finiti_letti()

    def _merge_dal_mac(self, prompt: str) -> bool:
        """True se il testo è «mergia N» / «no N» (bot #415 V-2). Fail-safe §9: False."""
        try:
            from modules.sviluppo import cassetta
            return cassetta.e_comando_merge(prompt, getattr(self.kernel, "root", None))
        except Exception as exc:
            log.warning("controllo del merge a voce non riuscito: %s", exc)
            return False

    def _annulla_richiesta(self, prompt: str) -> Optional[str]:
        """F3b: il testo da dire se il parlato è «annulla richiesta N», altrimenti None.
        Fail-safe §9: un errore dà None e il turno parte normale."""
        try:
            from modules.sviluppo import cassetta
            if cassetta.e_comando_merge(prompt, getattr(self.kernel, "root", None)):
                # F4: il merge a voce dal Mac NO (audio della stanza): solo su Telegram. Bot #415
                # V-2 su 5284e098: prima del controllo su root, così vale anche senza root.
                # Bot #416 V-1: anche questo turno fa cadere una domanda di annullo in attesa
                cassetta.CONFERME.togli("mac")
                return cassetta.RISPOSTA_SOLO_TELEGRAM
            root = getattr(self.kernel, "root", None)
            if root is None:
                return None
            # decisione del 29/11: l'annullo a voce chiede conferma; il «sì» vale solo nel
            # turno successivo (ogni turno consuma la domanda in attesa)
            confermato = cassetta.conferma_annullo(prompt, root, "mac")
            if confermato is not None:
                return confermato
            return cassetta.annulla_a_voce(prompt, root, "mac")
        except Exception as exc:
            log.warning("annullo a voce non riuscito: %s", exc)
            return None

    def _conferma_nel_seguito(self, prompt: str) -> Optional[str]:
        """Decisione del 29/11: il «sì» che conferma un annullo arriva di solito nel seguito
        (senza parola di attivazione). Solo se una domanda è in attesa; la consuma comunque.
        Nel seguito NON si apre mai un annullo nuovo. Fail-safe §9: None."""
        try:
            root = getattr(self.kernel, "root", None)
            from modules.sviluppo import cassetta
            if not cassetta.CONFERME.in_attesa("mac"):
                return None
            if root is None:
                cassetta.CONFERME.togli("mac")  # il turno la consuma comunque
                return None
            return cassetta.conferma_annullo(togli_parola_in_testa(prompt), root, "mac")
        except Exception as exc:
            log.warning("conferma dell'annullo non riuscita: %s", exc)
            return None

    def _seguito_in_finestra(self) -> bool:
        """Vero se nella finestra del kernel c'è un seguito a voce (in_sottofondo andrà alla
        firma). Fail-safe §9: in dubbio True (si annuncia la firma, mai un avvio diretto)."""
        try:
            from gas import _ha_seguito_voce
            finestra = getattr(self.kernel, "_get_window", None)
            messaggi = finestra() if callable(finestra) else getattr(self.kernel, "history", [])
            return _ha_seguito_voce(messaggi or [])
        except Exception:
            return True

    def _annulla_via(self) -> None:
        """R-1049S-2 / V-2 verifica esterna #542: il «Vado?» rimasto nella storia non vale più
        (kernel.annulla_via). Fail-safe §9: mai eccezioni."""
        annulla = getattr(self.kernel, "annulla_via", None)
        if callable(annulla):
            try:
                annulla()
            except Exception as exc:
                log.warning("annulla_via eccezione: %s", type(exc).__name__)

    def _via_nel_seguito(self, prompt: str) -> bool:
        """V1: nel seguito l'operatore dice solo «sì» e l'ultima risposta di Gas chiedeva
        «Vado?». Fail-safe §9: False."""
        try:
            from gas import chiede_il_via, e_si_al_via
            return (e_si_al_via(prompt) and chiede_il_via(getattr(self.kernel, "history", None))
                    and not getattr(self.kernel, "_via_annullato", False))
        except Exception as exc:
            log.warning("controllo del via nel seguito non riuscito: %s", type(exc).__name__)
            return False

    def _avanzamento(self) -> str:
        """V1/V3: la risposta a «a che punto sei?» dallo stato dei compiti in sottofondo (i
        compiti finiti già detti in questa risposta non si ripetono). Fail-safe §9."""
        try:
            from modules import sottofondo
            root = getattr(self.kernel, "root", None)
            if root is None:
                return "Non riesco a leggere lo stato dei compiti: guarda /coda su Telegram."
            log.info("avanzamento dei compiti: risposta fissa, senza cervello")
            return sottofondo.avanzamento(root, annunciati=getattr(self, "_finiti_jobs", None))
        except Exception as exc:
            log.warning("avanzamento dei compiti non letto: %s", type(exc).__name__)
            return "Non riesco a leggere lo stato dei compiti: guarda /coda su Telegram."

    def _compiti_finiti(self) -> str:
        """Fetta 3.2 (chat M2, 7 nov): la frase sui compiti in sottofondo finiti e non ancora
        letti (al massimo 2, ultime 24 ore), da dire PRIMA della risposta; "" se non ce ne
        sono. Chiamata solo nei turni a voce di attivazione (mai nel seguito: parlato della
        stanza). Fail-safe §9: un errore dà "" e la risposta parte com'è."""
        try:
            from modules import sottofondo
            root = getattr(self.kernel, "root", None)
            if root is None:
                return ""
            jobs = sottofondo.da_leggere(root)
            frase = sottofondo.frase_finiti(jobs) if jobs else ""
            # Ve #350 V-1: segnati letti solo DOPO la consegna (_segna_finiti_letti): se la
            # sintesi fallisce o il client chiude, li si ridice alla prossima attivazione
            self._finiti_jobs = jobs or None
            # Mani alla voce F3b: anche gli esiti delle richieste di sviluppo (solo parti fisse)
            esiti_voce = []
            try:
                from modules.sviluppo import cassetta
                esiti_voce = cassetta.da_leggere_voce(root)
            except Exception as exc:  # §9: i compiti in sottofondo si dicono lo stesso
                log.warning("esiti delle richieste non letti a voce: %s", exc)
            self._esiti_voce = esiti_voce or None
            frasi = [frase.strip()] if frase.strip() else []
            frasi += [x["frase"] for x in esiti_voce]
            # Buongiorno a voce (M1, 18-12): prima di tutto, una volta al giorno; calcolato una
            # volta per richiesta (R-1046-1: mai a metà di una risposta già partita)
            if getattr(self, "_saluto", None) is None:
                from modules.voice import buongiorno
                # bot #520 V-3: i compiti detti uno per uno qui sotto non si contano due volte
                self._saluto = buongiorno.frase(root, getattr(self.kernel, "memory", None),
                                                annunciati=jobs)
            self._buongiorno = bool(self._saluto)
            return " ".join(([self._saluto] if self._saluto else []) + frasi).strip()
        except Exception as exc:
            log.warning("compiti finiti non letti a voce: %s", exc)
            return ""

    def _segna_finiti_letti(self) -> None:
        """Ve #350 V-1: i compiti detti in questa risposta diventano «letti» solo ora che la
        consegna è riuscita. Una volta sola; mai eccezioni (§9)."""
        jobs = getattr(self, "_finiti_jobs", None)
        self._finiti_jobs = None
        esiti_voce = getattr(self, "_esiti_voce", None)
        self._esiti_voce = None
        # R-1047-1: la cache del saluto vale per una richiesta sola (con più richieste sulla
        # stessa istanza il saluto già detto non si ripete); azzerata qui, a consegna fatta
        self._saluto = None
        if getattr(self, "_buongiorno", False):  # buongiorno a voce: detto, non si ripete oggi
            self._buongiorno = False
            try:
                from modules.voice import buongiorno
                buongiorno.segna_detto(getattr(self.kernel, "root", None))
            except Exception as exc:  # §9
                log.warning("segno del buongiorno non scritto: %s", exc)
        if jobs:
            try:
                from modules import sottofondo
                sottofondo.segna_letti(getattr(self.kernel, "root", None), jobs)
            except Exception as exc:
                log.warning("segno di lettura dei compiti non scritto: %s", exc)
        if esiti_voce:  # F3b
            try:
                from modules.sviluppo import cassetta
                cassetta.segna_letti_voce(getattr(self.kernel, "root", None), esiti_voce)
            except Exception as exc:
                log.warning("segno di lettura degli esiti non scritto: %s", exc)

    def _rispondi_senza_turno(self, testo: str, segno: str, prefisso: str = "") -> None:
        """Risposta parlata fissa senza lavoro del kernel («uso», «non ho capito», «dimmi»), nel
        formato chiesto dal client; `segno` è il campo JSON che la distingue. `prefisso`:
        compiti finiti da dire prima (fetta 3.2, solo per «dimmi»)."""
        if self._vuole_audio_testo() or self._vuole_righe_senza_schermo():
            self._do_audio_testo_response(testo, {segno: True}, prefisso=prefisso)
        elif self._wants_audio() and os.environ.get("ELEVENLABS_API_KEY", "").strip():
            self._do_tts_response(f"{prefisso} {testo}".strip() if prefisso else testo)
        else:  # V-2 bot #318: senza TTS il messaggio arriva lo stesso, come testo (mai un 503)
            if prefisso:
                testo = f"{prefisso}\n\n{testo}"
            out: Dict[str, Any] = {"content": testo, segno: True}
            if self._capito is not None:
                out["capito"] = self._capito
            self._send_json(200, out)
            self._segna_finiti_letti()  # R-711-2-M2: dopo l'invio riuscito

    def _turni_recenti(self) -> List[float]:
        """Istanti delle richieste a voce (chiamate a Groq) e, dalla V12, delle richieste a testo
        con risposta a voce, nell'ultima ora (tetto GAS_VOICE_MAX_TURNI_ORA)."""
        adesso = time.monotonic()
        return [t for t in self.turni_parlati if adesso - t < 3600]

    def _chiudi_seguito(self) -> None:
        """V15: chiude la conversazione senza voce né testo (X-Gas-Comando: fine)."""
        self._comando = COMANDO_FINE
        self._send_json(200, {"content": "", "fine": True})

    def _seguito(self) -> bool:
        """V15: il client dice che il turno è nella finestra di conversazione, senza parola
        di attivazione (X-Gas-Seguito: 1). Vale solo per il parlato."""
        return self._parlato and self.headers.get("X-Gas-Seguito", "").strip() == "1"

    def _formato(self) -> str:
        return self.headers.get("X-Gas-Formato", "").strip().lower()

    def _vuole_audio_testo(self) -> bool:
        return self._formato() in (_FORMATO_AUDIO_TESTO, _FORMATO_PEZZI)

    def _sintesi_a_testo(self) -> bool:
        """V12: la richiesta (a testo) chiede una risposta sintetizzata da ElevenLabs: gli
        stessi rami della risposta finale che chiamano la sintesi."""
        return self._vuole_audio_testo() or (
            self._wants_audio() and self._formato() != _FORMATO_PEZZI_VOCE)

    def _vuole_righe_senza_schermo(self) -> bool:
        """V10: il client H24 chiede le righe NDJSON ma non ha uno schermo. V11 (V-1 bot #330
        su ae3258e): solo per le richieste a voce, che passano dal tetto orario; una richiesta a
        testo con questo formato riceve solo il testo (JSON), mai la sintesi ElevenLabs."""
        return self._formato() == _FORMATO_PEZZI_VOCE and self._parlato

    def _do_audio_testo_response(self, text: str, extra: Optional[Dict[str, Any]] = None,
                                 prefisso: str = "") -> None:
        """V3: JSON {"content": testo intero, "audio": base64 MP3 della parte parlata}.
        Senza chiave ElevenLabs o con errore TTS la risposta arriva lo stesso, solo testo
        (+ "errore_voce"): a schermo si legge, mai un 503 al posto della risposta.
        Fetta 3.2 (bot #350 V-1): `prefisso` (compiti finiti) si dice per primo FUORI dal
        limite della parte parlata, così non toglie spazio alla risposta; a schermo è il
        primo paragrafo."""
        out: Dict[str, Any] = {"content": f"{prefisso}\n\n{text}" if prefisso else text,
                               **(extra or {})}
        if self._capito is not None:  # V6: quello che Whisper ha sentito, per la pagina
            out["capito"] = self._capito
        api_key = os.environ.get("ELEVENLABS_API_KEY", "").strip()
        # Bot #352 (f6de3e6) V-1, regola unica: con uno schermo i compiti sono consegnati
        # quando il testo arriva (anche se la voce fallisce); senza schermo solo se detti.
        # R-711-2-M2: il segno parte sempre DOPO l'invio riuscito.
        schermo = not self._vuole_righe_senza_schermo()
        consegnati = False
        if not (text.strip() or prefisso):  # R-710-1-M2: col prefisso si sintetizza lo stesso
            pass
        elif not api_key:
            out["errore_voce"] = "TTS non disponibile: ELEVENLABS_API_KEY non configurata"
            consegnati = schermo
        else:
            voice_id = _voce_tts()
            prima = _dividi_frasi(" ".join(prefisso.split())) if prefisso else []

            def resto(frasi: List[str]) -> List[str]:  # R-711-3-M2: niente lambda
                return frasi if text.strip() else []
            if self._formato() == _FORMATO_PEZZI:
                self._do_pezzi_response(out, prima + resto(frasi_parlate(text)), api_key,
                                        voice_id, n_prefisso=len(prima), schermo=True)
                return
            if self._vuole_righe_senza_schermo():  # V10: tutto a voce, frase per frase
                self._do_pezzi_response(out, prima + resto(frasi_voce(text)), api_key,
                                        voice_id, n_prefisso=len(prima))
                return
            t = time.monotonic()
            try:
                parlato = " ".join(prima + ([parte_parlata(text)] if text.strip() else []))
                out["audio"] = base64.b64encode(
                    sintesi(parlato, api_key, voice_id)).decode("ascii")
                self._segna_primo_audio()
            except ElevenLabsTTSError as exc:
                log.warning("ElevenLabs TTS error status=%s: %s", exc.status, exc.message)
                out["errore_voce"] = f"Errore TTS ElevenLabs: {exc.message}"
            except OSError as exc:
                log.warning("ElevenLabs TTS network error: %s", exc)
                out["errore_voce"] = "Errore di rete verso ElevenLabs TTS"
            finally:  # R-614-1-M2: anche un TTS fallito o in timeout ha il suo tempo
                self._segna("voce", t)
            consegnati = True  # ramo MP3 unico: formato con schermo, il testo arriva sempre
        self._send_json(200, out)
        if consegnati:
            self._segna_finiti_letti()

    def _do_pezzi_response(self, primo: Dict[str, Any], frasi: List[str], api_key: str,
                           voice_id: str, n_prefisso: int = 0, schermo: bool = False) -> None:
        """V7b: risposta a righe JSON (NDJSON), una sintesi per frase.
        Riga 1: `primo` (content, capito, …) + "audio" della prima frase + "pezzi" (frasi
        totali). Poi una riga {"audio": …} per ogni frase successiva, appena pronta. Ultima
        riga {"fine": true, "tempi": …}. Un errore TTS a metà → riga {"errore_voce": …} e
        stop (il testo è già a schermo). Il client che chiude la connessione ferma la
        sintesi (niente spesa per frasi che nessuno ascolta)."""
        if self._prendi_risposta():
            # prima frase già partita (anticipo): intestazioni già inviate; la frase non si
            # ripete se la risposta finale comincia proprio con lei
            # la prima frase della risposta sta dopo l'eventuale prefisso (compiti finiti
            # arrivati durante il turno): si toglie lì, mai il prefisso
            if len(frasi) > n_prefisso and frasi[n_prefisso] == self._frase_anticipata:
                frasi = frasi[:n_prefisso] + frasi[n_prefisso + 1:]
            if not frasi:
                frasi = [""]  # una riga col solo testo (content), senza voce
        else:
            self.send_response(200)
            self.send_header("Content-Type", "application/x-ndjson; charset=utf-8")
            self.end_headers()  # HTTP/1.0: niente Content-Length, la fine è la chiusura

        def riga(obj: Dict[str, Any]) -> bool:
            try:
                self.wfile.write(json.dumps(obj, ensure_ascii=False).encode("utf-8") + b"\n")
                self.wfile.flush()
                return True
            except OSError as exc:  # pagina chiusa o interrotta: si smette di sintetizzare
                log.warning("voce a pezzi: client chiuso (%s)", type(exc).__name__)
                return False

        t_tutta = time.monotonic()
        aperto = True
        for i, frase in enumerate(frasi):
            uscita: Dict[str, Any] = dict(primo, pezzi=len(frasi)) if i == 0 else {}
            t = time.monotonic()
            errore: Optional[str] = None
            try:
                if frase:
                    audio = (self._anticipo.prendi(frase)
                             if self._anticipo is not None else None)
                    if audio is None:
                        audio = sintesi(frase, api_key, voice_id)
                    elif i == 0:
                        self._anticipo_primo = True
                    uscita["audio"] = base64.b64encode(audio).decode("ascii")
                    self._segna_primo_audio()
            except ElevenLabsTTSError as exc:
                log.warning("ElevenLabs TTS error status=%s: %s", exc.status, exc.message)
                errore = f"Errore TTS ElevenLabs: {exc.message}"
            except OSError as exc:
                log.warning("ElevenLabs TTS network error: %s", exc)
                errore = "Errore di rete verso ElevenLabs TTS"
            if i == 0:
                self._segna("voce", t)  # tempo fino alla prima frase: quello che si sente
            if errore is not None:
                uscita["errore_voce"] = errore
            aperto = riga(uscita)
            if aperto and ((schermo and i == 0)
                           or (errore is None and n_prefisso and i + 1 == n_prefisso)):
                # ve #350 V-1: con lo schermo i compiti arrivano con la prima riga (content),
                # anche se la voce fallisce; senza schermo quando ne sono state dette le frasi
                self._segna_finiti_letti()
            if errore is not None or not aperto:
                break
        self._segna("voce_tutta", t_tutta)
        tempi = self._chiudi_tempi(200)
        if aperto:
            riga({"fine": True, **({"tempi": tempi} if tempi else {})})

    def _do_tts_response(self, text: str) -> None:
        """Sintetizza text via ElevenLabs e invia i byte MP3. Invia l'errore HTTP se fallisce.
        Se text è vuoto salta la chiamata ElevenLabs e risponde JSON vuoto (mai crash)."""
        api_key = os.environ.get("ELEVENLABS_API_KEY", "").strip()
        if not api_key:
            self._send_json(503, {"error": "TTS non disponibile: ELEVENLABS_API_KEY non configurata"})
            return

        if not text:
            self._send_json(200, {"content": ""})
            return

        voice_id = (os.environ.get("ELEVENLABS_VOICE_ID") or _TTS_DEFAULT_VOICE_ID).strip() or _TTS_DEFAULT_VOICE_ID

        t = time.monotonic()
        try:
            audio = sintesi(text, api_key, voice_id)
            self._segna("voce", t)
            self._segna_primo_audio()
        except ElevenLabsTTSError as exc:
            self._segna("voce", t)  # R-614-1-M2
            log.warning("ElevenLabs TTS error status=%s: %s", exc.status, exc.message)
            self._send_json(502, {"error": f"Errore TTS ElevenLabs: {exc.message}"})
            return
        except OSError as exc:
            self._segna("voce", t)  # R-614-1-M2
            log.warning("ElevenLabs TTS network error: %s", exc)
            self._send_json(502, {"error": "Errore di rete verso ElevenLabs TTS"})
            return

        self._send_audio(audio)
        self._segna_finiti_letti()  # ve #350 V-1: solo a sintesi e invio riusciti

    def _do_stt(self, raw: bytes, content_type: str) -> Optional[str]:
        """Trascrive audio → testo via Groq Whisper.
        Invia la risposta HTTP di errore e ritorna None se qualcosa va storto."""
        api_key = os.environ.get("GROQ_API_KEY", "").strip()
        if not api_key:
            self._send_json(503, {"error": "STT non disponibile: GROQ_API_KEY non configurata"})
            return None

        if not raw:
            self._send_json(400, {"error": "Audio vuoto"})
            return None

        try:
            audio_bytes, filename = parse_audio_body(raw, content_type)
        except ValueError as exc:
            self._send_json(400, {"error": f"Audio non valido: {exc}"})
            return None

        # V5 (R-581-2-M2, R-585-1-M2): conta per GAS_VOICE_MAX_TURNI_ORA ogni chiamata a Groq,
        # subito prima di farla: anche «forte» senza richiesta e le trascrizioni vuote o
        # fallite spendono, quindi contano; i rifiuti locali (chiave assente, audio vuoto o
        # non valido) no, così l'errore utile (503/400) resta visibile.
        type(self).turni_parlati = self._turni_recenti() + [time.monotonic()]
        t = time.monotonic()
        try:
            text = transcribe_audio(audio_bytes, filename, api_key)
        except TrascrizioneAllucinata as exc:
            self._segna("trascrizione", t)
            scrivi_trascrizione(getattr(self.kernel, "root", None), "scartata: allucinazione",
                                exc.testo, self._seguito())
            # Allucinazioni 10 nov (operatore via M1): «Grazie.», «Sottotitoli…», solo
            # punteggiatura su audio corto o debole non sono richieste: silenzio, nessun turno
            # (niente memoria), con o senza parola di attivazione. Nel log solo l'esito.
            log.info("trascrizione scartata in silenzio: frase tipica di Whisper")
            self._chiudi_seguito()
            return None
        except TrascrizioneIncerta as exc:
            self._segna("trascrizione", t)
            # V6: Groq ha risposto ma il testo è probabilmente sbagliato: si chiede di
            # ripetere invece di rispondere a caso. Nel log solo il motivo, mai il parlato.
            log.info("trascrizione scartata: %s", exc.motivo)
            scrivi_trascrizione(getattr(self.kernel, "root", None),
                                "scartata: %s" % exc.motivo, exc.testo, self._seguito())
            if self._seguito():  # R-676-3 (review Mani): rumore della stanza → chiude, niente voce
                self._chiudi_seguito()
                return None
            self._capito = exc.testo
            self._rispondi_senza_turno(_NON_HO_CAPITO, "non_capito")
            return None
        except GroqSTTError as exc:
            self._segna("trascrizione", t)
            if exc.status == 400:
                self._send_json(400, {"error": f"Formato audio non accettato da Groq: {exc.message}"})
            else:
                self._send_json(502, {"error": f"Errore Groq STT: {exc.message}"})
            return None
        except OSError as exc:
            self._segna("trascrizione", t)
            log.warning("Groq STT network error: %s", exc)
            self._send_json(502, {"error": "Errore di rete verso Groq STT"})
            return None

        self._segna("trascrizione", t)
        scrivi_trascrizione(getattr(self.kernel, "root", None), "ok" if text else "vuota",
                            text or "", self._seguito())
        if not text:
            # R-676-3 + allucinazioni 10 nov: trascrizione vuota (silenzio) → chiude in
            # silenzio anche con la parola di attivazione, niente errore né voce
            log.info("trascrizione scartata in silenzio: vuota")
            self._chiudi_seguito()
            return None

        return text

    def _method_not_allowed(self) -> None:
        self._send_json(405, {"error": "Method Not Allowed"})

    # ── V8 (chat M2): «prova voci» — elenco delle voci e prova con una frase fissa ──

    def do_GET(self) -> None:
        self._comando = None
        self._t0 = time.monotonic()
        self._tempi = None
        if self.path == _ENDPOINT_CONFERMA:  # V14
            if not self._autorizza():
                return
            self._conferma()
            return
        if self.path not in ("/voci/elenco", "/voci/libreria"):
            self._method_not_allowed()
            return
        if not self._autorizza():
            return
        if self.path == "/voci/libreria":
            self._libreria()
            return
        api_key = os.environ.get("ELEVENLABS_API_KEY", "").strip()
        attuale = (os.environ.get("ELEVENLABS_VOICE_ID") or _TTS_DEFAULT_VOICE_ID).strip() or _TTS_DEFAULT_VOICE_ID
        out: Dict[str, Any] = {"voci": [], "attuale": attuale, "frasi": list(prova_voci.FRASI_PROVA),
                               "piper": prova_voci.piper_disponibile() is not None}
        type(self).voci_ammesse = frozenset()  # R-625-2-M2: valgono solo le voci di questo elenco
        if not api_key:
            out["errore"] = "ELEVENLABS_API_KEY non configurata: niente voci ElevenLabs"
        else:
            try:
                out["voci"] = prova_voci.ordina_voci(list_voices(api_key), attuale)
                type(self).voci_ammesse = frozenset(v["id"] for v in out["voci"])
            except ElevenLabsTTSError as exc:
                log.warning("ElevenLabs elenco voci status=%s: %s", exc.status, exc.message)
                out["errore"] = f"Elenco voci ElevenLabs non disponibile: {exc.message}"
            except OSError as exc:
                log.warning("ElevenLabs elenco voci rete: %s", exc)
                out["errore"] = "Errore di rete verso ElevenLabs"
        self._send_json(200, out)

    def _conferma(self) -> None:
        """V14: GET /voce/conferma — «Sì, signore?» in MP3 con la voce attuale, dalla cache se
        c'è già per quella voce (nessuna spesa), altrimenti un giro su ElevenLabs e in cache.
        La cache tiene una sola voce: cambiando voce la vecchia frase si butta."""
        api_key = os.environ.get("ELEVENLABS_API_KEY", "").strip()
        if not api_key:
            self._send_json(503, {"error": "Conferma non disponibile: ELEVENLABS_API_KEY non configurata"})
            return
        voice_id = (os.environ.get("ELEVENLABS_VOICE_ID") or _TTS_DEFAULT_VOICE_ID).strip() or _TTS_DEFAULT_VOICE_ID
        chiave = (voice_id, FRASE_CONFERMA)
        cache = type(self).conferma_cache
        if cache is not None and cache[0] == chiave:
            self._send_audio(cache[1])
            return
        errore = type(self).conferma_errore
        if (errore is not None and errore[0] == chiave
                and time.monotonic() - errore[1] < CONFERMA_PAUSA_ERRORE_S):
            self._send_json(502, {"error": "Conferma non disponibile (errore recente di ElevenLabs)"})
            return
        try:
            audio = synthesize_speech(FRASE_CONFERMA, api_key, voice_id,
                                      timeout=CONFERMA_TIMEOUT_S)
        except ElevenLabsTTSError as exc:
            log.warning("ElevenLabs conferma status=%s: %s", exc.status, exc.message)
            audio, motivo = b"", f"Errore TTS ElevenLabs: {exc.message}"
        except (OSError, http.client.HTTPException) as exc:  # R-669-1-M2: anche IncompleteRead
            log.warning("ElevenLabs conferma rete: %s", exc)
            audio, motivo = b"", "Errore di rete verso ElevenLabs TTS"
        else:
            motivo = "Errore TTS ElevenLabs: audio vuoto"
        if not audio:  # mai in cache una risposta vuota: il client ripiega sul bip
            type(self).conferma_errore = (chiave, time.monotonic())
            self._send_json(502, {"error": motivo})
            return
        type(self).conferma_errore = None
        type(self).conferma_cache = (chiave, audio)
        self._send_audio(audio)

    def _libreria(self) -> None:
        """V8b: GET /voci/libreria — le migliori voci della libreria condivisa (da aggiungere
        all'account per provarle in italiano), con l'anteprima pubblica e l'avviso su costi e
        limiti. Un errore (piano senza libreria, API diversa) torna nel JSON, mai un crash."""
        type(self).libreria_ammesse = {}
        out: Dict[str, Any] = {"voci": [], "avviso": prova_voci.AVVISO_LIBRERIA}
        api_key = os.environ.get("ELEVENLABS_API_KEY", "").strip()
        if not api_key:
            out["errore"] = "ELEVENLABS_API_KEY non configurata"
            self._send_json(200, out)
            return
        try:
            voci = prova_voci.ordina_libreria(list_shared_voices(api_key, prova_voci.FILTRI_LIBRERIA))
        except ElevenLabsTTSError as exc:
            log.warning("ElevenLabs libreria status=%s: %s", exc.status, exc.message)
            out["errore"] = (f"Libreria ElevenLabs non disponibile ({exc.message}). Se il messaggio "
                             "parla di piano o permessi, il tuo piano non la include.")
            self._send_json(200, out)
            return
        except OSError as exc:
            log.warning("ElevenLabs libreria rete: %s", exc)
            out["errore"] = "Errore di rete verso ElevenLabs"
            self._send_json(200, out)
            return
        type(self).libreria_ammesse = {v["id"]: (v["proprietario"], v["nome"]) for v in voci}
        out["voci"] = voci
        self._send_json(200, out)

    def _aggiungi_voce(self, raw: bytes) -> None:
        """V8b: POST /voci/aggiungi {"voce": id} — aggiunge all'account una voce della
        libreria appena mostrata (mai un id qualunque). Tetto 5 aggiunte/ora: ogni aggiunta
        cambia l'account (e probabilmente occupa uno spazio voce: da verificare)."""
        try:
            voce = (json.loads(raw) if raw else {}).get("voce")
        except (ValueError, AttributeError):
            self._send_json(400, {"error": "Body JSON non valido"})
            return
        voce_info = type(self).libreria_ammesse.get(voce) if isinstance(voce, str) else None
        if voce_info is None:
            self._send_json(409, {"error": "Voce non nella libreria mostrata: ricarica la pagina"})
            return
        api_key = os.environ.get("ELEVENLABS_API_KEY", "").strip()
        if not api_key:
            self._send_json(503, {"error": "ELEVENLABS_API_KEY non configurata"})
            return
        adesso = time.monotonic()
        recenti = [t for t in type(self).aggiunte_voci if adesso - t < 3600]
        if len(recenti) >= 5:
            self._send_json(429, {"error": "Troppe voci aggiunte nell'ultima ora (5): riprova più tardi."})
            return
        type(self).aggiunte_voci = recenti + [adesso]
        proprietario, nome = voce_info
        try:
            nuovo = add_shared_voice(api_key, proprietario, voce, f"Gas - {nome}")
        except ElevenLabsTTSError as exc:
            log.warning("ElevenLabs aggiunta voce status=%s: %s", exc.status, exc.message)
            if exc.status == 200:   # V-2 bot #326: ha risposto «ok» senza un id leggibile
                self._send_json(502, {"error": "Esito incerto: ElevenLabs ha risposto ma senza l'id "
                                               "della voce. Controlla l'account prima di riprovare."})
                return
            self._send_json(502, {"error": f"ElevenLabs non ha aggiunto la voce: {exc.message}"})
            return
        except OSError as exc:
            log.warning("ElevenLabs aggiunta voce rete: %s", exc)
            self._send_json(502, {"error": "Errore di rete verso ElevenLabs"})
            return
        self._send_json(200, {"id": nuovo, "nome": nome})

    def _prova_voce(self, raw: bytes) -> None:
        """POST /voci/prova {"voce": id | "piper", "frase": 0..N-1} → audio della frase
        fissa con quella voce. Tetto proprio (GAS_VOICE_MAX_PROVE_ORA, default 40/ora):
        ogni prova spende caratteri ElevenLabs."""
        try:
            data = json.loads(raw) if raw else {}
            voce = data.get("voce")
            frase = data.get("frase", 0)
        except (ValueError, AttributeError):
            self._send_json(400, {"error": "Body JSON non valido"})
            return
        if not isinstance(frase, int) or isinstance(frase, bool) or not 0 <= frase < len(prova_voci.FRASI_PROVA):
            self._send_json(400, {"error": "Frase di prova non valida"})
            return
        if voce != prova_voci.PIPER and not prova_voci.voce_valida(voce):
            self._send_json(400, {"error": "Voce non valida"})
            return
        if voce != prova_voci.PIPER and voce not in type(self).voci_ammesse:
            self._send_json(409, {"error": "Voce non nell'elenco: ricarica la pagina «prova voci» "
                                           "(si provano solo le voci elencate, mai cloni)"})
            return
        testo = prova_voci.FRASI_PROVA[frase]
        if voce == prova_voci.PIPER:
            modello = prova_voci.piper_disponibile()
            if modello is None:
                self._send_json(503, {"error": "Piper non disponibile: servono il comando "
                                               "«piper» e GAS_PIPER_MODEL nel .env"})
                return
            try:
                audio = prova_voci.sintetizza_piper(testo, modello)
            except (OSError, subprocess.SubprocessError) as exc:
                log.warning("Piper errore: %s", type(exc).__name__)
                self._send_json(502, {"error": "Piper non è riuscito a parlare"})
                return
            self._send_audio(audio, "audio/wav")
            return
        # V-3 bot #326: il tetto conta solo le prove con ElevenLabs; Piper (locale e gratis) no
        adesso = time.monotonic()
        recenti = [t for t in type(self).prove_voci if adesso - t < 3600]
        try:
            tetto = max(1, int(os.environ.get("GAS_VOICE_MAX_PROVE_ORA", "") or 40))
        except ValueError:
            tetto = 40
        if len(recenti) >= tetto:
            self._send_json(429, {"error": f"Troppe prove di voce nell'ultima ora ({tetto}, "
                                           "GAS_VOICE_MAX_PROVE_ORA). Riprova più tardi."})
            return
        api_key = os.environ.get("ELEVENLABS_API_KEY", "").strip()
        if not api_key:
            self._send_json(503, {"error": "TTS non disponibile: ELEVENLABS_API_KEY non configurata"})
            return
        type(self).prove_voci = recenti + [adesso]
        try:
            audio = synthesize_speech(testo, api_key, voce)
        except ElevenLabsTTSError as exc:
            log.warning("ElevenLabs prova voce status=%s: %s", exc.status, exc.message)
            self._send_json(502, {"error": f"Errore TTS ElevenLabs: {exc.message}"})
            return
        except OSError as exc:
            log.warning("ElevenLabs prova voce rete: %s", exc)
            self._send_json(502, {"error": "Errore di rete verso ElevenLabs TTS"})
            return
        self._send_audio(audio)

    do_PUT = _method_not_allowed
    do_DELETE = _method_not_allowed
    do_PATCH = _method_not_allowed


def _carica_env() -> None:
    """Carica il `.env` accanto a gas.py come fa la CLI di Gas (V-1 bot #304: senza,
    GAS_VOCE_FORTE scritto nel `.env` restava spento senza segnale). Stesse regole di
    gas._carica_dotenv (la shell vince, GAS_NO_DOTENV=1 lo spegne). Fail-safe §9."""
    try:
        from gas import _carica_dotenv
        _carica_dotenv()
    except Exception as exc:  # gas.py assente o rotto: si prosegue con l'ambiente
        log.warning(".env non caricato dal server voce: %s", type(exc).__name__)


def run_server(root_dir: Optional[str] = None) -> int:
    """Avvia il server HTTP voice. Blocca fino a KeyboardInterrupt.
    Exit code: 0 = uscita pulita, 1 = configurazione mancante."""

    # V2 (V-3 ve #304): import e kernel richiedono qualche secondo, prima di ogni altra riga
    print("… gas voice: avvio in corso (carico Gas, qualche secondo)…", flush=True)
    root = Path(root_dir or os.getcwd()).resolve()
    import sys as _sys
    _sys.path.insert(0, str(root if (root / "gas.py").exists() else root.parent))
    _carica_env()

    token = os.environ.get("GAS_VOICE_TOKEN", "").strip()
    if not token:
        print("✗ gas voice: GAS_VOICE_TOKEN non configurato (fail-closed).")
        print("  Genera un token casuale e impostalo: export GAS_VOICE_TOKEN=$(openssl rand -hex 32)")
        return 1

    bind = (os.environ.get("GAS_VOICE_BIND") or "127.0.0.1").strip() or "127.0.0.1"
    try:
        port = int(os.environ.get("GAS_VOICE_PORT") or "8765")
    except ValueError:
        print("✗ gas voice: GAS_VOICE_PORT non è un numero intero valido.")
        return 1

    if _bind_tutte_le_interfacce(bind):
        # bot #358 V-1: mai su tutte le interfacce, nemmeno con la rete privata dichiarata
        print(f"✗ gas voice: GAS_VOICE_BIND={bind} ascolterebbe su tutte le interfacce, anche pubbliche.")
        print("  Usa 127.0.0.1 oppure l'indirizzo del tunnel privato (con GAS_VOICE_RETE_PRIVATA=1).")
        return 1

    if not _bind_locale(bind) and not _bind_ip_letterale(bind):
        # R-727-1-M2: un nome host o una forma abbreviata potrebbe legarsi a tutte le interfacce
        print(f"✗ gas voice: GAS_VOICE_BIND={bind} non è un indirizzo IPv4 scritto per intero.")
        print("  Fuori da 127.0.0.1 usa l'indirizzo IPv4 del tunnel privato, non un nome né IPv6.")
        return 1

    if not _bind_locale(bind) and not _env_acceso("GAS_VOICE_RETE_PRIVATA"):
        # R8 fetta 1 (fail-closed): fuori da 127.0.0.1 il traffico è in chiaro (token, audio,
        # risposte); si parte solo dentro una rete privata cifrata dichiarata (tunnel)
        print(f"✗ gas voice: GAS_VOICE_BIND={bind} non è locale e la connessione è in chiaro.")
        print("  Usa un tunnel privato (es. Tailscale) e dichiaralo con GAS_VOICE_RETE_PRIVATA=1,")
        print("  oppure resta su 127.0.0.1. Vedi reports/proposta_voce_sicura.md.")
        return 1

    # Audit 10 nov: prima la porta, poi il kernel. Con la porta occupata un messaggio chiaro
    # e uscita 1, invece di un traceback dopo secondi di caricamento (launchd in loop)
    try:
        server = HTTPServer((bind, port), VoiceHandler)
    except OSError as exc:
        print(f"✗ gas voice: non riesco ad ascoltare su {bind}:{port} ({exc.strerror or exc}).")
        print("  Un altro server voce è già acceso? Oppure cambia GAS_VOICE_PORT.")
        return 1

    try:
        from gas import GasKernel  # import pigro: non richiede gas.py al semplice import del modulo

        kernel = GasKernel(root_dir=str(root))
    except BaseException:
        server.server_close()
        raise

    VoiceHandler.kernel = kernel
    VoiceHandler.token = token

    print(f"✓ gas voice: in ascolto su http://{bind}:{port}{_ENDPOINT}")
    if _voce_tutta_forte():
        print("  GAS_VOCE_FORTE acceso: ogni richiesta va al solo cervello forte.")
    print("  Ctrl-C per uscire.")

    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\n✓ gas voice: interruzione ricevuta, uscita.")
    finally:
        server.server_close()

    return 0


if __name__ == "__main__":  # avvio: python -m modules.voice.server (dalla cartella di Gas)
    import sys as _sys
    _sys.exit(run_server())
