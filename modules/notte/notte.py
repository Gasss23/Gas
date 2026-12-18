"""FASE 4.5 fetta 1 — giro autonomo ("Direttore", primo mattone).

`gas notte` legge un CATALOGO di compiti (YAML, scritto dall'operatore) e li
esegue uno alla volta col kernel, senza nessuno davanti. Lo avvia un timer del
sistema (launchd sul Mac, cron/systemd altrove): QUANDO girare lo decide il
timer, COSA fare lo decide il catalogo.

Invarianti di sicurezza:
- Il catalogo sta FUORI dalla cartella di Gas (default ~/.gas_notte.yaml):
  write_file è confinato alla root, quindi Gas non può riscriversi da solo i
  compiti notturni. Un catalogo dentro la root viene rifiutato.
- Ogni compito parte con una cronologia VUOTA e propria
  (.gas_notte/storia_<nome>.json): la conversazione dell'operatore
  (.gas_history.json) non entra nella finestra e non viene scritta dal giro, e
  la cronologia di un compito non entra nel successivo. Eccezione voluta (V-1 bot
  #222, 2026-10-20): un contatto scritto da un compito che ha letto testo di terzi
  resta «non fidato» e, finché è nel blocco di memoria, contamina i compiti dopo
  (le loro scritture non documentali vanno alla firma). I kernel del giro nascono con
  carica_storia=False (R-220-2, V-1 bot #176): la conversazione non viene
  nemmeno letta (né messa in quarantena se corrotta) né copiata negli snapshot.
  Eccezione (R-220-1): l'esito di
  un'azione parcheggiata e poi firmata su Telegram lo scrive il kernel del bot
  nella conversazione dell'operatore.
- Il cancello resta quello di sempre: le azioni irreversibili (o incerte dopo
  input non fidato) vengono parcheggiate e chieste in firma su Telegram (senza
  Telegram configurato la richiesta è revocata), mai eseguite da sole. Il tetto
  di 10 iterazioni vale anche qui (è dentro run_turn).
- Tetto di spesa (V-1 verifica esterna #160): il budget di run_turn è attivo
  solo con GAS_DAILY_TOKEN_BUDGET > 0, e di default è spento. Senza nessuno
  davanti non deve esserlo: se la variabile manca o vale 0, il giro la imposta
  per il SOLO processo notturno a BUDGET_NOTTE_DEFAULT_USD.
- Nel diario va SOLO una riga di metadati per compito (nome, esito, numero di
  tool, durata), MAI il testo della risposta: il diario finisce nel prompt di
  sistema tramite il pin di memoria, e la risposta del modello non è fidata.
  Il testo va nel riepilogo .gas_notte/ultimo_giro.md, che legge l'operatore.
- Tetto di tempo (R-220-3): ogni compito ha un tetto (GAS_NOTTE_MAX_SEC_COMPITO,
  default 900s) e il giro intero un altro (GAS_NOTTE_MAX_SEC_GIRO, default
  7200s). Il controllo di questi due tetti è COOPERATIVO: avviene tra un evento
  e l'altro di run_turn (il generatore viene chiuso, esito 'ko' per tempo) e
  prima di ogni compito (quelli rimasti vengono saltati con avviso). Una singola
  chiamata appesa non si interrompe così: la limita il timeout HTTP dei provider
  (GasKernel.PROVIDER_TIMEOUT_SEC) e quello dei comandi. Il tetto del COMPITO non
  è duro (R-226-2): tra due eventi possono passare fino a (1 + PROVIDER_MAX_RETRIES)
  tentativi x timeout per ogni rung della cascata: 4 rung remoti x 2 x 120s +
  Ollama 2 x 600s = ~36 min nel caso peggiore (R-227-2, V-1 bot #162), più
  l'eventuale attesa chiesta dal provider con Retry-After su una risposta
  ritentata (429, 5xx...; max 60s per ritentativo); il
  timeout HTTP vale per fase di rete, non per l'intera risposta, quindi è un
  ordine di grandezza, non un limite. Un compito può sforare il suo tetto.
- Tetto DURO del giro (R7 fetta 4 bis, V-1 bot #408): oltre GAS_NOTTE_MAX_SEC_GIRO
  + MARGINE_DURO_S (300 s) un timer manda su Telegram il testo fisso «INTERROTTO»
  e ferma il processo (`_giro_scaduto`), anche se un compito è appeso dentro una
  chiamata che rilascia il GIL (rete, sottoprocessi: R-889R7-3; codice C che lo
  tiene, per esempio una regex catastrofica, ritarda anche i timer). Se l'invio
  dell'avviso si appende (DNS, rete), un secondo timer ferma il processo dopo
  ATTESA_AVVISO_DURO_S (60 s, V-2 bot #408) e lo scrive sullo stderr (R-889R7-1):
  l'arresto non dipende dalla rete, l'avviso sì. Se quel secondo timer non si arma
  e il giro arriva in fondo col timer del tetto ancora appeso nell'avviso, il giro
  si ferma da sé dopo l'attesa (bot #427 V-1); se invece anche un compito resta
  appeso, il processo resta appeso (tre guasti insieme: dichiarato, R-895R7-3). LIMITI dichiarati: `claude -p` non
  viene fermato e può finire la richiesta in corso (R-866R7-1).
  Resoconto dell'arresto (V-3 bot #408, R7, 2026-12-06): prima dell'avviso, senza
  rete, il timer scrive un ultimo_giro.md MINIMO con i compiti già finiti (stesso
  formato del riepilogo normale, più l'avviso dell'arresto e il nome del compito
  fermato a metà), salvo che il giro abbia già scritto il suo; l'avviso
  «INTERROTTO» su Telegram elenca gli stessi compiti con i soli metadati (nome
  dal catalogo, esito, tool, durata), mai la risposta né l'errore del modello.
  Nel resoconto minimo mancano lo stato del mattino e quello dei lavori
  ricorrenti (stato_lavori.json è già salvato dopo ogni compito). Se il timer
  scatta mentre il giro sta scrivendo il proprio riepilogo, resta quello scritto
  per ultimo (file temporanei distinti, mai un file a metà). Se il timer scatta
  DOPO l'ultimo compito il giro finisce lo stesso «INTERROTTO», ora con l'elenco
  dei compiti. Se la scrittura del resoconto si appende (disco), il timer di
  sicurezza ferma il processo e l'avviso Telegram si perde (scelta dichiarata:
  prima il disco, che non dipende dalla rete, poi la rete).
  La riflessione di fine compito (fetta 2.6/2) parte solo se il compito è
  rimasto sotto il suo tetto, ma il suo tempo NON entra nella «durata» né nel
  tetto per compito: conta solo in quello del giro, che può sforare di una
  cascata intera (stesso caso peggiore, R-345-1) fino al tetto duro qui sopra.
- Riepilogo su Telegram (fetta 2): a fine giro (anche se il giro si è
  interrotto per un errore: testo fisso col solo tipo d'eccezione, o se un altro
  giro tiene ancora il lock: testo fisso «NON avviato») e a lock già
  rilasciato, se Telegram è configurato
  (TELEGRAM_BOT_TOKEN + TELEGRAM_ALLOWED_IDS) e GAS_NOTTE_TELEGRAM non vale
  "0", parte un messaggio breve per l'operatore. LISTA BIANCA (decisione
  dell'operatore del 2026-12-10, che sostituisce la regola del riassunto del 6-12):
  il messaggio si costruisce SOLO da codice deterministico con frasi fisse. Ci
  entrano solo: il nome del compito dal catalogo dell'operatore, se passa
  `_NOME_RE` (altrimenti «voce N»); l'esito come simbolo fisso (✅ fatto,
  ❌ fallito, ⏸ saltato); conteggi (tool, negate, in attesa di firma, lezioni,
  avvisi, durata) e i numeri del kernel (spesa, consumo del cervello forte, lead,
  firme in attesa). MAI testo prodotto dal modello o arrivato da terzi (risposta,
  errore, nomi di strumenti, testo degli avvisi), nemmeno filtrato.
  Il testo intero resta in .gas_notte/ultimo_giro.md.
  Un invio fallito viene solo loggato: non cambia l'exit code del giro.
- Riflessione automatica (FASE 2.6 fetta 2, decisione operatore 2026-10-15): a
  fine di ogni compito RIUSCITO (esito ok: niente seconda cascata quando i
  provider stanno già fallendo, V-1 bot #211; non scaduto per tempo,
  cronologia non vuota) il kernel
  del compito esegue rifletti(iniettabile=False): le lezioni vanno in
  QUARANTENA (entrano nel prompt solo con `gas lezioni approva <id>`) e il recap
  diventa 'recap_notte', MAI reiniettato nel prompt di sistema (stesso motivo
  della risposta: testo del modello senza nessuno davanti). Una chiamata LLM in
  più per compito, sotto lo stesso tetto di spesa; spegnibile con
  GAS_RIFLESSIONE_AUTO=0. Nel riepilogo e su Telegram va SOLO il numero di
  lezioni proposte, mai il loro testo.
- Un solo giro alla volta (lock su file). Un compito che fallisce viene
  registrato e si passa al successivo; il giro non solleva mai eccezioni (§9).
"""

from __future__ import annotations

import errno
import json
import logging
import math
import os
import re
import threading
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any, Callable, Dict, List, Optional, Tuple

try:
    import fcntl
except ImportError:  # Windows: niente lock, il giro resta comunque eseguibile
    fcntl = None  # type: ignore[assignment]

NOTTE_DIR = ".gas_notte"
RIEPILOGO = "ultimo_giro.md"
# R-394-1: scritto appena il giro parte; il bot Telegram lo usa per capire se un giro
# lanciato da lui è morto prima di arrivare qui (in quel caso nessuno ha avvisato).
AVVIO = "ultimo_avvio"
# R7 (M3, ripresa dopo un crash): compiti iniziati e non finiti. Un compito entra qui
# prima di partire ed esce quando finisce (anche ko o tempo scaduto); se il processo
# muore a metà (crash, kill, corrente) resta, e il giro dopo lo riprende (dopo gli altri).
IN_CORSO = "in_corso.json"
MAX_TENTATIVI = 3         # avvii interrotti dopo i quali il compito non si riprende più
NOTA_RIPRESA = ("\n\n[NOTA DEL KERNEL — RIPRESA] Il giro precedente si è interrotto a metà "
                "di questo compito. Prima di rifare qualcosa controlla cosa è già stato "
                "fatto (strumento `ricorda`, file già scritti) e non ripetere le azioni "
                "già eseguite.")
MAX_COMPITI = 10          # compiti eseguiti per giro, oltre si ignorano (avviso)
MAX_PROMPT_CHARS = 4000   # prompt di un compito
MAX_RISPOSTA_CHARS = 3000  # risposta riportata nel riepilogo, per compito
BUDGET_NOTTE_DEFAULT_USD = "1.0"  # tetto di spesa 24h se l'operatore non ne ha messo uno
MAX_SEC_COMPITO_DEFAULT = 900    # tetto di tempo per compito (env GAS_NOTTE_MAX_SEC_COMPITO)
MAX_SEC_GIRO_DEFAULT = 7200      # tetto di tempo del giro (env GAS_NOTTE_MAX_SEC_GIRO)
MIN_SEC = 30                     # sotto questo valore l'env viene alzato
MARGINE_DURO_S = 300             # R7 fetta 4: oltre il tetto del giro + margine, arresto duro
ATTESA_AVVISO_DURO_S = 60        # bot #408 V-2: avviso del tetto duro appeso → arresto lo stesso
ARRESTO_AVVISO_APPESO = ("avviso del tetto duro appeso: processo fermato dal timer di "
                         "sicurezza")  # R-889R7-1: traccia sullo stderr
ARRESTO_FINE_GIRO = ("giro scaduto e avviso del tetto duro ancora appeso: processo fermato "
                     "a fine giro")  # bot #427 V-1, R-895R7-2: il doppio guasto
TETTO_DURO_NOTTE = "tetto di tempo duro del giro superato: processo fermato"
TETTO_TIMER_NOTTE_S = 30 * 86400  # attesa massima del timer (R-866R7-3: niente OverflowError)
GIRO_OCCUPATO = "giro_occupato"  # valore di `interrotto` quando il lock è già preso
GIORNI_LEAD_FERMO = 7            # lead attivo senza aggiornamenti da tanti giorni = fermo
STRUMENTI_MAX_NOMI = 4           # nomi di strumenti per compito nel riepilogo su disco, poi «+N»
STATO_LAVORI = "stato_lavori.json"  # R7 fetta 3: stato dei lavori ricorrenti
KO_DI_FILA_PAUSA = 3             # ko di fila dopo i quali un lavoro va «da non ritentare»
GIORNI_PAUSA = 7                 # giorni di pausa di un lavoro «da non ritentare»
STATI_LAVORO = ("fatto", "in_sospeso", "fallito", "da_non_ritentare")
_NOME_RE = re.compile(r"[a-z0-9_-]{1,40}")
# Lista bianca del messaggio del mattino (decisione dell'operatore del 2026-12-10): l'esito
# è uno di questi simboli fissi; un valore sconosciuto conta come fallito (fail-closed).
ESITI_MATTINO = {"ok": "✅ fatto", "ko": "❌ fallito", "saltato": "⏸ saltato"}
SOTTOFONDO_ORE = 24             # finestra della sezione «Compiti in sottofondo» (18-12)
SOTTOFONDO_TITOLO_MAX = 200     # oltre (o su più righe): titolo non mostrato (difesa)
_TIPO_ERRORE_RE = re.compile(r"[A-Za-z_][A-Za-z0-9_]{0,60}")  # nome del tipo d'eccezione
_NEGATA = "Operazione negata"
_IN_ATTESA = "Azione in attesa di approvazione umana"  # gas.py _parcheggia_e_notifica


def catalogo_default() -> Path:
    """Path del catalogo: env GAS_NOTTE_CATALOGO, altrimenti ~/.gas_notte.yaml."""
    raw = os.environ.get("GAS_NOTTE_CATALOGO", "").strip()
    return Path(raw).expanduser() if raw else Path.home() / ".gas_notte.yaml"


def _dentro(path: Path, root: Path) -> bool:
    try:
        path.relative_to(root)
        return True
    except ValueError:
        return False


_CHIAVI_COMPITO = frozenset({"nome", "prompt", "attivo", "cervello"})


def _somiglia_cervello(chiave: str) -> bool:
    """R-ve269-1: una chiave sconosciuta che sembra «cervello» (maiuscole, refusi)."""
    import difflib
    k = str(chiave).strip().casefold()
    return k.startswith("cerv") or difflib.SequenceMatcher(None, k, "cervello").ratio() >= 0.75


def carica_catalogo(path: Path, root: Path) -> Tuple[List[Dict[str, str]], List[str]]:
    """Legge e valida il catalogo. Ritorna (compiti attivi validi, avvisi).

    Formato:
        compiti:
          - nome: rassegna_lead        # [a-z0-9_-], max 40, unico
            prompt: "Fai il punto sui lead attivi ..."
            attivo: true               # opzionale, default true
            cervello: forte            # opzionale: solo il cervello forte (R2), mai i gratuiti

    Mai eccezioni: ogni problema diventa un avviso e la voce viene saltata."""
    avvisi: List[str] = []
    try:
        path = path.expanduser().resolve()
        root = root.resolve()
    except Exception as e:
        return [], [f"catalogo non risolvibile: {e}"]
    if _dentro(path, root):
        return [], [f"catalogo rifiutato: {path} sta dentro la cartella di Gas "
                    "(Gas potrebbe riscriverselo da solo). Spostalo fuori, "
                    "es. ~/.gas_notte.yaml"]
    if not path.is_file():
        return [], [f"catalogo assente: {path}"]
    try:
        import yaml
        dati = yaml.safe_load(path.read_text(encoding="utf-8"))
    except Exception as e:
        return [], [f"catalogo illeggibile ({type(e).__name__}): {path}"]
    voci = dati.get("compiti") if isinstance(dati, dict) else None
    if not isinstance(voci, list):
        return [], ["catalogo senza lista 'compiti'"]

    compiti: List[Dict[str, str]] = []
    visti: set = set()
    for i, v in enumerate(voci, start=1):
        if not isinstance(v, dict):
            avvisi.append(f"voce {i}: non è un oggetto, saltata")
            continue
        nome, prompt, attivo = v.get("nome"), v.get("prompt"), v.get("attivo", True)
        ignote = [str(k) for k in v if k not in _CHIAVI_COMPITO]
        if not isinstance(nome, str) or not _NOME_RE.fullmatch(nome):
            avvisi.append(f"voce {i}: nome mancante o non valido "
                          "(solo a-z 0-9 _ -, max 40), saltata")
            continue
        if nome in visti:
            avvisi.append(f"voce {i}: nome '{nome}' duplicato, saltata")
            continue
        visti.add(nome)
        if attivo is not True and attivo is not False:
            avvisi.append(f"compito '{nome}': attivo deve essere true/false, saltato")
            continue
        if not attivo:
            continue
        if not isinstance(prompt, str) or not prompt.strip():
            avvisi.append(f"compito '{nome}': prompt mancante, saltato")
            continue
        if len(prompt) > MAX_PROMPT_CHARS:
            avvisi.append(f"compito '{nome}': prompt oltre {MAX_PROMPT_CHARS} caratteri, saltato")
            continue
        if ignote:
            # R-ve269-1 e V-1 ve #269 (4° giro, scelta dell'operatore «sì V-1»): QUALUNQUE
            # chiave sconosciuta («cervelo», «brain: forte», «modello: forte»…) fa saltare
            # il compito: un vincolo scritto male non deve farlo finire ai gratuiti.
            forse = " (forse 'cervello'?)" if any(_somiglia_cervello(k) for k in ignote) else ""
            avvisi.append(f"compito '{nome}': chiavi sconosciute {ignote}{forse}, saltato "
                          "(valide: nome, prompt, attivo, cervello)")
            continue
        cervello = v.get("cervello")
        # V-2 ve #269: un campo presente ma vuoto (null, ~) non è «nessun vincolo»
        if "cervello" in v and cervello != "forte":
            # Fail-closed: un valore sbagliato non deve far finire il lavoro ai gratuiti
            avvisi.append(f"compito '{nome}': cervello può essere solo 'forte', saltato")
            continue
        voce = {"nome": nome, "prompt": prompt.strip()}
        if cervello:
            voce["cervello"] = cervello
        compiti.append(voce)
    if len(compiti) > MAX_COMPITI:
        avvisi.append(f"{len(compiti)} compiti attivi: eseguiti solo i primi {MAX_COMPITI}")
        compiti = compiti[:MAX_COMPITI]
    return compiti, avvisi


def _env_secondi(nome: str, default: int) -> int:
    """Intero da env, FAIL-SAFE: assente/non valido → default; sotto MIN_SEC → MIN_SEC."""
    raw = os.environ.get(nome, "").strip()
    if not raw:
        return default
    try:
        return max(MIN_SEC, int(raw))
    except ValueError:
        logging.warning("notte: %s=%r non è un intero valido, uso %d", nome, raw, default)
        return default


def riflessione_auto_attiva() -> bool:
    """FASE 2.6 fetta 2: riflessione automatica (fine compito notturno e `clear`
    nel REPL). Accesa di default; la spegne SOLO GAS_RIFLESSIONE_AUTO=0."""
    return os.environ.get("GAS_RIFLESSIONE_AUTO", "").strip() != "0"


def _rifletti_compito(kernel: Any, nome: str) -> Dict[str, Any]:
    """Riflessione di fine compito: ritorna solo metadati (ok, numero di lezioni
    proposte). Mai eccezioni (§9); il motivo di un fallimento va nel log."""
    try:
        r = kernel.rifletti(iniettabile=False)
        if not isinstance(r, dict) or not r.get("ok"):
            errore = r.get("errore") if isinstance(r, dict) else type(r).__name__
            logging.warning("notte: riflessione di %s non eseguita: %s", nome, errore)
            return {"ok": False, "lezioni": 0}
        return {"ok": True, "lezioni": len(r.get("lezioni") or [])}
    except Exception as e:
        logging.warning("notte: riflessione di %s fallita: %s", nome, e)
        return {"ok": False, "lezioni": 0}


def _nomi_strumenti(kernel: Any) -> frozenset:
    """Nomi degli strumenti nello schema del kernel (`tools_schema`). Un nome di tool scelto
    dal modello va su Telegram solo se è qui. Kernel senza schema → vuoto. Mai eccezioni."""
    try:
        return frozenset(t["function"]["name"] for t in getattr(kernel, "tools_schema", None) or []
                         if isinstance(t.get("function", {}).get("name"), str))
    except Exception:
        return frozenset()


def _testo_strumenti(strumenti: Any) -> str:
    """«ricorda, salva_contatto ×2, +1»: al massimo STRUMENTI_MAX_NOMI nomi, i più usati.
    «altri» = nomi fuori dallo schema (mai mostrati). Vuoto se non ce n'è."""
    if not isinstance(strumenti, dict) or not strumenti:
        return ""
    noti = sorted(((n, v) for n, v in strumenti.items() if n != "altri"),
                  key=lambda x: (-x[1], x[0]))
    parti = [n if v == 1 else f"{n} ×{v}" for n, v in noti[:STRUMENTI_MAX_NOMI]]
    resto = len(noti) - STRUMENTI_MAX_NOMI
    if resto > 0:
        parti.append(f"+{resto}")
    if strumenti.get("altri"):
        parti.append(f"altri ×{strumenti['altri']}")
    return ", ".join(parti)


def _nome_voce(nome: Any, numero: int) -> str:
    """Nome del compito per Telegram: quello del catalogo dell'operatore solo se passa il
    controllo stretto `_NOME_RE` (a-z 0-9 _ -, max 40), altrimenti «voce N», dove N è la
    posizione nel messaggio (ordine di esecuzione, non il numero nel catalogo). Mai eccezioni."""
    return nome if isinstance(nome, str) and _NOME_RE.fullmatch(nome) else f"voce {numero}"


def _conteggio(v: Any) -> int:
    """Un conteggio per Telegram: solo interi non negativi (bool e altro → 0)."""
    return v if isinstance(v, int) and not isinstance(v, bool) and v > 0 else 0


def _intero(v: Any) -> Optional[int]:
    """Un numero intero del kernel per Telegram (bool e altro → None, «non letto»)."""
    return v if isinstance(v, int) and not isinstance(v, bool) else None


def _simbolo(e: Dict[str, Any]) -> str:
    """Esito come simbolo fisso; un esito sconosciuto (o non stringa) vale ❌ (fail-closed)."""
    esito = e.get("esito")
    return ESITI_MATTINO.get(esito, ESITI_MATTINO["ko"]) if isinstance(esito, str) \
        else ESITI_MATTINO["ko"]


def _parti_conteggi(e: Dict[str, Any]) -> List[str]:
    """«N tool» e la durata in secondi (solo se è un numero finito e non negativo)."""
    parti = [f"{_conteggio(e.get('tool'))} tool"]
    durata = e.get("durata")
    try:
        if (isinstance(durata, (int, float)) and not isinstance(durata, bool)
                and math.isfinite(durata) and 0 <= durata < 10 ** 9):
            parti.append(f"{float(durata):.1f}s")
    except (OverflowError, ValueError):  # R-944R7-4: un intero enorme non fa perdere il messaggio
        pass
    return parti


def _esegui_compito(kernel: Any, compito: Dict[str, str], notte_dir: Path,
                    max_sec: float = MAX_SEC_COMPITO_DEFAULT,
                    al_termine: Optional[Callable[[], None]] = None) -> Dict[str, Any]:
    """Esegue UN compito su un kernel nuovo, con cronologia vuota e propria.
    Oltre max_sec (controllo tra un evento e l'altro) il turno viene chiuso ed
    esito='ko'. Mai eccezioni: un errore diventa esito 'ko'. V-1 bot #234:
    `al_termine` si chiama appena il turno è chiuso, PRIMA della riflessione e del
    diario, così un crash in quel momento non fa riprendere un compito già finito."""
    nome = compito["nome"]
    esito: Dict[str, Any] = {"nome": nome, "esito": "ko", "tool": 0,
                             "risposta": "", "errore": "", "negate": 0, "in_attesa": 0,
                             "strumenti": {}}
    noti = _nomi_strumenti(kernel)
    t0 = time.monotonic()
    gen = None
    scaduto = False
    try:
        kernel.history = []
        kernel.db_path = notte_dir / f"storia_{nome}.json"
        prompt = compito["prompt"] + (NOTA_RIPRESA if compito.get("ripresa") else "")
        gen = (kernel.run_turn(prompt, cervello="forte") if compito.get("cervello") == "forte"
               else kernel.run_turn(prompt))
        for ev in gen:
            tipo = ev.get("type") if isinstance(ev, dict) else None
            if tipo == "tool_res":
                esito["tool"] += 1
                # nome scelto dal modello: va su Telegram SOLO se è nello schema del kernel
                n = ev.get("nome")
                chiave = n if isinstance(n, str) and n in noti else "altri"
                esito["strumenti"][chiave] = esito["strumenti"].get(chiave, 0) + 1
                out = str(ev.get("output", ""))
                if "cancello" in ev:
                    # R-222-2: l'esito lo dice il kernel, non l'inizio del testo (un
                    # file che comincia con «Operazione negata» non conta più)
                    cancello = ev.get("cancello")
                else:  # kernel senza la chiave (vecchio o finto): prefisso del testo
                    cancello = ("negata" if out.startswith(_NEGATA) else
                                "in_attesa" if out.startswith(_IN_ATTESA) else None)
                if cancello == "negata":
                    esito["negate"] += 1
                elif cancello == "in_attesa":
                    esito["in_attesa"] += 1
            elif tipo == "final":
                esito["esito"] = "ok"
                esito["risposta"] = str(ev.get("content", ""))
            elif tipo == "error":
                esito["errore"] = str(ev.get("content", ""))
            if tipo not in ("final", "error") and time.monotonic() - t0 > max_sec:
                logging.warning("notte: compito %s oltre il tetto di %ss, interrotto",
                                nome, int(max_sec))
                esito["errore"] = (f"tempo scaduto: oltre {int(max_sec)}s, "
                                   "compito interrotto")
                scaduto = True
                break
    except Exception as e:
        logging.warning("notte: compito %s fallito: %s", nome, e)
        esito["esito"] = "ko"
        esito["errore"] = f"eccezione {type(e).__name__} (dettagli in gas_debug.log)"
    finally:
        if gen is not None and hasattr(gen, "close"):
            try:
                gen.close()  # GeneratorExit dentro run_turn: i suoi finally girano
            except Exception as e:
                logging.warning("notte: chiusura turno %s: %s", nome, e)
    esito["durata"] = round(time.monotonic() - t0, 1)
    if al_termine is not None:
        try:
            al_termine()
        except Exception as e:
            logging.warning("notte: fine del compito %s non registrata: %s", nome, e)
    if (esito["esito"] == "ok" and not scaduto and time.monotonic() - t0 < max_sec
            and riflessione_auto_attiva() and getattr(kernel, "history", None)):
        esito["riflessione"] = _rifletti_compito(kernel, nome)
    try:
        kernel._diario_log(
            "notte",
            f"compito={nome} ; esito={esito['esito']} ; tool={esito['tool']} ; "
            f"durata={esito['durata']}s",
            fonte="kernel")
    except Exception as e:
        logging.warning("notte: diario non scritto per %s: %s", nome, e)
    return esito


def _componi_riepilogo(inizio: str, catalogo: Path, esiti: List[Dict[str, Any]],
                       avvisi: List[str], stato: Optional[Dict[str, Any]] = None,
                       lavori: Optional[List[str]] = None) -> str:
    ok = sum(1 for e in esiti if e["esito"] == "ok")
    righe = [f"# Giro notturno di Gas — {inizio}", "",
             f"Catalogo: `{catalogo}` — compiti eseguiti: {len(esiti)}, ok: {ok}, "
             f"ko: {len(esiti) - ok}", ""]
    righe_stato = righe_stato_mattino(stato)
    if righe_stato:
        righe += ["## Stato (calcolato dal kernel)", ""] + [f"- {r}" for r in righe_stato] + [""]
    if avvisi:
        righe += ["## Avvisi", ""] + [f"- {a}" for a in avvisi] + [""]
    if lavori:  # R7 fetta 3
        righe += ["## Lavori ricorrenti (stato)", ""] + [f"- {r}" for r in lavori] + [""]
    for e in esiti:
        ripreso = " — ripreso dopo un'interruzione" if e.get("ripreso") else ""  # R-406-3
        righe += [f"## {e['nome']} — {e['esito'].upper()} "
                  f"({e['tool']} tool, {e.get('durata', 0)}s){ripreso}", ""]
        strumenti = _testo_strumenti(e.get("strumenti"))
        if strumenti:
            righe += [f"Strumenti usati: {strumenti}", ""]
        if e.get("negate") or e.get("in_attesa"):
            righe += [f"Azioni bloccate dal cancello o negate: {e.get('negate', 0)} · "
                      f"in attesa della tua firma su Telegram: {e.get('in_attesa', 0)}", ""]
        if e["errore"]:
            righe += [f"Errore: {e['errore']}", ""]
        rif = e.get("riflessione")
        if rif:
            if not rif["ok"]:
                testo_rif = "Riflessione non riuscita (dettagli in gas_debug.log)"
            elif rif["lezioni"]:
                testo_rif = (f"Riflessione: {rif['lezioni']} lezioni proposte, in attesa del "
                             f"tuo sì (`python3 gas.py lezioni lista`)")
            else:  # V-3 bot #211: niente «0 lezioni … in attesa del tuo sì»
                testo_rif = "Riflessione: nessuna lezione nuova"
            righe += [testo_rif, ""]
        if e["risposta"]:
            testo = e["risposta"]
            if len(testo) > MAX_RISPOSTA_CHARS:
                testo = testo[:MAX_RISPOSTA_CHARS] + "\n…[troncato]"
            righe += ["Risposta (testo del modello, NON verificato):", "", testo, ""]
    righe.append("Azioni rischiose: mai eseguite da sole. Quelle «in attesa» aspettano la "
                 "tua firma su Telegram (`python3 gas.py telegram`); quelle negate non "
                 "sono state eseguite.")
    return "\n".join(righe) + "\n"


def componi_messaggio_telegram(inizio: str, esiti: List[Dict[str, Any]],
                               avvisi: List[str], solo_conteggi: bool = False,
                               lezioni_in_attesa: Optional[int] = None,
                               stato: Optional[Dict[str, Any]] = None,
                               saltati: Optional[List[Any]] = None,
                               sottofondo: Optional[Dict[str, Any]] = None) -> str:
    """Riepilogo breve del giro per Telegram, a LISTA BIANCA (decisione dell'operatore del
    2026-12-10): frasi fisse, nome del compito solo se passa `_NOME_RE` (sennò «voce N»),
    esito come simbolo fisso (ESITI_MATTINO), conteggi e numeri del kernel. Mai la risposta,
    l'errore, i nomi degli strumenti né il testo degli avvisi. Con `solo_conteggi` (testo
    oltre il limite di Telegram) restano i soli totali. `saltati` = nomi dei compiti del
    catalogo che il giro non ha eseguito (tetto di tempo, pausa «da non ritentare», crash
    ripetuti): una riga «⏸ saltato» ciascuno (R-944R7-1).
    `lezioni_in_attesa` = TUTTE le lezioni ancora da decidere (anche di giri o clear
    precedenti, R-345-3); None se non contate → solo quelle proposte stanotte.
    `sottofondo` = dati di `modules.sottofondo.resoconto`: sezione dei compiti in sottofondo
    delle ultime 24 ore (`righe_sottofondo`; coi soli conteggi, senza titoli)."""
    ok = sum(1 for e in esiti if e.get("esito") == "ok")
    saltati = list(saltati or [])
    righe = [f"Gas — giro notturno del {inizio}",
             f"Compiti eseguiti: {len(esiti)} · ok: {ok} · ko: {len(esiti) - ok}"
             + (f" · saltati: {len(saltati)}" if saltati else "")]
    righe += righe_stato_mattino(stato) + [""]  # solo numeri del kernel, mai nomi
    nuove = sum(_conteggio(e["riflessione"].get("lezioni")) for e in esiti
                if isinstance(e.get("riflessione"), dict) and e["riflessione"].get("ok"))
    # R-359-1: lista_lezioni dà [] anche a DB rotto: mai meno di quelle di stanotte.
    lezioni = nuove if lezioni_in_attesa is None else max(nuove, _conteggio(lezioni_in_attesa))
    di_cui = f" (di cui {nuove} di stanotte)" if 0 < nuove < lezioni else ""
    riga_lezioni = (["", f"Lezioni da approvare: {lezioni}{di_cui} — python3 gas.py lezioni lista"]
                    if lezioni else [])
    riga_avvisi = ["", f"Avvisi: {len(avvisi)} (dettagli nel riepilogo)"] if avvisi else []
    fine = ["", f"Risposte e dettagli (testo NON verificato): {NOTTE_DIR}/{RIEPILOGO}"]
    sezione = righe_sottofondo(sottofondo, titoli=not solo_conteggi)
    riga_sottofondo = [""] + sezione if sezione else []
    if solo_conteggi:
        return "\n".join(righe + riga_sottofondo + riga_avvisi + riga_lezioni + fine)
    for i, e in enumerate(esiti, 1):
        parti = _parti_conteggi(e)
        if _conteggio(e.get("in_attesa")):
            parti.append(f"in attesa della tua firma: {_conteggio(e.get('in_attesa'))}")
        if _conteggio(e.get("negate")):
            parti.append(f"negate: {_conteggio(e.get('negate'))}")
        if e.get("errore"):
            parti.append("errore (dettagli nel riepilogo)")
        rif = e.get("riflessione")
        if isinstance(rif, dict) and rif.get("ok") and _conteggio(rif.get("lezioni")):
            parti.append(f"lezioni proposte: {_conteggio(rif.get('lezioni'))}")
        elif isinstance(rif, dict) and not rif.get("ok"):
            parti.append("riflessione non riuscita")
        righe.append(f"{_simbolo(e)} {_nome_voce(e.get('nome'), i)} ({', '.join(parti)})")
    for j, nome in enumerate(saltati, len(esiti) + 1):
        righe.append(f"{ESITI_MATTINO['saltato']} {_nome_voce(nome, j)}")
    return "\n".join(righe + riga_sottofondo + riga_avvisi + riga_lezioni + fine)


def _titolo_sottofondo(v: Dict[str, Any]) -> Optional[str]:
    """Il titolo dato dal modulo sottofondo (solo compiti puliti, già pulito) se è un testo
    di una riga entro SOTTOFONDO_TITOLO_MAX; ogni altro valore → None (fail-closed)."""
    t = v.get("titolo")
    if (not isinstance(t, str) or not t.strip() or len(t) > SOTTOFONDO_TITOLO_MAX
            or any(c in t for c in "\n\r\t")):
        return None
    return t


def righe_sottofondo(dati: Optional[Dict[str, Any]], titoli: bool = True) -> List[str]:
    """Sezione «Compiti in sottofondo» del messaggio del mattino (18-12, richiesta di M1),
    a LISTA BIANCA come il resto: frasi fisse, conteggi interi, esito come simbolo fisso
    (ESITI_MATTINO; un esito che non è ok/ko non si elenca), titolo solo se il modulo
    sottofondo lo dà (compito pulito, scritto da una sessione senza testo esterno: parole
    dell'operatore) e passa `_titolo_sottofondo`, sennò «compito N (titolo non mostrato)».
    Mai la risposta né l'errore. Con `titoli` False solo i numeri. Niente da dire (nessun
    compito finito, in corso o in coda) o dati non dict → []."""
    if not isinstance(dati, dict):
        return []
    if dati.get("non_letto") is True:
        return ["Compiti in sottofondo: non letti (dettagli in gas_debug.log)"]
    ok, ko, fila = (max(0, _intero(dati.get(k)) or 0) for k in ("ok", "ko", "in_fila"))
    in_corso = dati.get("in_corso") is True
    if not (ok or ko or fila or in_corso):
        return []
    righe = [f"Compiti in sottofondo, ultime {SOTTOFONDO_ORE} ore: "
             f"riusciti {ok} · non riusciti {ko}"]
    voci = dati.get("voci") if titoli else None
    if isinstance(voci, list):
        voci = [v for v in voci if isinstance(v, dict) and v.get("esito") in ("ok", "ko")]
        if len(voci) < ok + ko and voci:
            righe.append(f"… e altri {ok + ko - len(voci)} prima")
        for i, v in enumerate(voci, 1):
            titolo = _titolo_sottofondo(v)
            nome = f"«{titolo}»" if titolo else f"compito {i} (titolo non mostrato)"
            righe.append(f"{ESITI_MATTINO[v['esito']]}: {nome}")
    adesso = (f"Adesso: {'1 in corso' if in_corso else 'nessuno in corso'} · in coda: {fila}")
    if fila and dati.get("in_pausa") is True:
        adesso += (" — coda in pausa dopo un compito non riuscito: riparte col tuo prossimo "
                   "messaggio")
    righe.append(adesso)
    if in_corso or fila:
        righe.append("Per vederli o fermarli: /coda e /ferma")
    return righe


def _resoconto_sottofondo(root: Path) -> Dict[str, Any]:
    """Dati dei compiti in sottofondo per il mattino (`modules.sottofondo.resoconto`).
    Cartella assente → {} (nessuna sezione); errore → {"non_letto": True}. Mai eccezioni."""
    try:
        from modules.sottofondo import resoconto
        return resoconto(root, ore=SOTTOFONDO_ORE) or {}
    except Exception as e:
        logging.warning("notte: compiti in sottofondo non letti: %s", type(e).__name__)
        return {"non_letto": True}


def _giorni_fa(ts: Any, adesso: datetime) -> Optional[float]:
    """Giorni passati da un timestamp ISO della memoria; None se illeggibile."""
    try:
        t = datetime.fromisoformat(str(ts))
        if t.tzinfo is None:
            t = t.replace(tzinfo=timezone.utc)
        return (adesso - t).total_seconds() / 86400
    except (TypeError, ValueError):
        return None


CODA_LOG_TOKEN = 65536  # byte finali del log dei token controllati dal resoconto


def _tetto_applicato() -> float:
    """V-2 verifica esterna #241: il tetto mostrato è quello che applica
    _budget_superato (stessa lettura e stessi limiti); ripiego _env_budget."""
    try:
        from gas import _env_float
        return _env_float("GAS_DAILY_TOKEN_BUDGET", 0.0, min_val=0.0, max_val=100_000.0)
    except Exception:
        return _env_budget()


def _righe_illeggibili_log(root: Any) -> int:
    """Righe non JSON del log dei token DENTRO la finestra di 24 ore di _daily_cost_usd
    (V-1 bot #241), cercate negli ultimi CODA_LOG_TOKEN byte: contano solo quelle dopo
    l'ultima riga valida più vecchia di 24 ore (il log è in sola aggiunta, quindi in
    ordine di tempo). Una riga finale senza a capo è in scrittura e non conta.
    Log assente (o root ignota) → 0; log che non si apre → -1. Mai eccezioni.
    Limite dichiarato: oltre 64 KB di log nelle 24 ore le righe più vecchie non si vedono."""
    if root is None:
        return 0
    try:
        from gas import TOKEN_LOG_FILENAME
        path = Path(root) / TOKEN_LOG_FILENAME
        if not path.exists():
            return 0
        with open(path, "rb") as f:
            f.seek(0, os.SEEK_END)
            fine = f.tell()
            f.seek(max(0, fine - CODA_LOG_TOKEN))
            coda = f.read()
        righe = coda.split(b"\n")
        righe = righe[:-1]  # l'ultimo pezzo è vuoto o una riga ancora in scrittura
        if fine > CODA_LOG_TOKEN:
            righe = righe[1:]  # la prima è probabilmente tagliata a metà
        # stesso formato e stessa soglia di _daily_cost_usd (ts UTC "%Y-%m-%dT%H:%M:%S")
        soglia = (datetime.now(timezone.utc) - timedelta(days=1)).strftime("%Y-%m-%dT%H:%M:%S")
        rotte = 0
        for r in righe:
            if not r.strip():
                continue
            try:
                d = json.loads(r)
            except ValueError:
                d = None
            if not isinstance(d, dict):
                rotte += 1
            elif d.get("ts") and str(d["ts"]) < soglia:
                # riga valida fuori finestra: le rotte prima sono vecchie. Ts assente =
                # dentro la finestra (R-459-3: nel dubbio non si azzera)
                rotte = 0
        return rotte
    except Exception as e:
        logging.warning("notte: log dei token non controllato: %s", type(e).__name__)
        return -1


def stato_mattino(kernel: Any) -> Dict[str, Any]:
    """R1 «resoconto di spesa e stato»: numeri calcolati dal kernel a fine giro, senza
    modello e senza token: spesa delle ultime 24 ore e tetto, lead attivi e fermi,
    firme in attesa. SOLO conteggi (mai nomi o testo dei lead: vanno su Telegram).
    Ogni voce è indipendente e fail-safe (§9): se non si legge vale None."""
    stato: Dict[str, Any] = {"spesa": None, "tetto": _tetto_applicato() or None,
                             "log_illeggibili": 0, "lead_attivi": None, "lead_fermi": None,
                             "firme_in_attesa": None}
    stato.update(_consumo_forte(getattr(kernel, "root", None)))
    try:
        costo = getattr(kernel, "_daily_cost_usd", None)
        if callable(costo):
            v = float(costo())
            stato["spesa"] = v if math.isfinite(v) else None
            # V-1 verifica esterna #241: _daily_cost_usd salta le righe rotte (e dà 0.0
            # a log illeggibile): «$0.00» non deve rassicurare se il log è rovinato.
            stato["log_illeggibili"] = _righe_illeggibili_log(getattr(kernel, "root", None))
    except Exception as e:
        logging.warning("notte: spesa non letta per il resoconto: %s", type(e).__name__)
    mem = getattr(kernel, "memory", None)
    if mem is None or not getattr(mem, "available", True):
        return stato
    # R-453-1: se conta_approvazioni fallisce, lead e firme restano «non letti».
    # R-454-1: i lead si leggono con leggi_contatti (None su errore), così anche un DB
    # bloccato FRA le due letture non diventa «Lead attivi: 0».
    try:
        conta = mem.conta_approvazioni()
    except Exception as e:
        conta = None
        logging.warning("notte: firme non contate per il resoconto: %s", type(e).__name__)
    if conta is None:
        return stato
    stato["firme_in_attesa"] = int(conta.get("in_attesa", 0))
    try:
        from modules.memory import STATI_CHIUSI
        contatti = mem.leggi_contatti()  # R-454-1: None = non letti, mai «0 lead»
        if contatti is None:
            return stato
        attivi = [c for c in contatti if c.get("stato") not in STATI_CHIUSI]
        adesso = datetime.now(timezone.utc)
        giorni = [_giorni_fa(c.get("aggiornato_il"), adesso) for c in attivi]
        stato["lead_attivi"] = len(attivi)
        # data illeggibile = fermo (nel dubbio si segnala, non si nasconde)
        stato["lead_fermi"] = sum(1 for g in giorni if g is None or g >= GIORNI_LEAD_FERMO)
    except Exception as e:
        logging.warning("notte: lead non contati per il resoconto: %s", type(e).__name__)
    return stato


def _consumo_forte(root: Any) -> Dict[str, Any]:
    """Consumo di oggi del cervello forte (conto di Claude, R2: nel log dei token il suo
    prezzo è 0, quindi la «spesa» da sola segnerebbe $0.00 con «Sempre Opus»). Ritorna
    {"forte_usato": float|None, "forte_tetto": float} se il forte è acceso
    (GAS_CLAUDE_CLI) o il conto ha un consumo o è illeggibile; altrimenti {}. Solo
    lettura, senza modello. Mai eccezioni."""
    if root is None:
        return {}
    try:
        from gas import _env_flag, _leggi_uso_claude_cli, _tetto_claude_cli_usd
        usato = _leggi_uso_claude_cli(Path(root))
        if not (_env_flag("GAS_CLAUDE_CLI") or usato is None or usato > 0):
            return {}
        return {"forte_usato": usato, "forte_tetto": _tetto_claude_cli_usd()}
    except Exception as e:
        logging.warning("notte: consumo del forte non letto: %s", type(e).__name__)
        return {}


def _dollari(v: Any) -> Optional[float]:
    """Numero finito come float, altrimenti None (V-1 verifica esterna #241: mai
    «$nan» o «$inf» nel resoconto, anche se lo stato arriva da altrove)."""
    if isinstance(v, bool) or not isinstance(v, (int, float)):
        return None
    try:
        return float(v) if math.isfinite(v) else None
    except OverflowError:  # R-515-1: int fuori dal range dei float (es. 10**400)
        return None


def righe_stato_mattino(stato: Optional[Dict[str, Any]]) -> List[str]:
    """Righe brevi del resoconto (riepilogo e Telegram). Voce None o non finita →
    «non letta»; tetto non finito o negativo → «tetto non letto», mai «nessun tetto»."""
    if not stato:
        return []
    spesa, tetto = _dollari(stato.get("spesa")), stato.get("tetto")
    tetto_f = _dollari(tetto)
    if tetto is None or tetto_f == 0:  # R-515-2: "" o [] non sono «nessun tetto»
        r_tetto = " (nessun tetto)"
    elif tetto_f is not None and tetto_f > 0:
        r_tetto = f" su un tetto di ${tetto_f:.2f}"
    else:
        r_tetto = " (tetto non letto)"
    if spesa is None:
        r_spesa = "Spesa ultime 24 ore: non letta"
    else:
        r_spesa = f"Spesa ultime 24 ore: ${spesa:.2f}{r_tetto}"
    rotte = _intero(stato.get("log_illeggibili")) or 0  # R-944R7-3: solo interi
    if spesa is not None and rotte:
        r_spesa += (" — ATTENZIONE: log dei token illeggibile, spesa forse sottostimata"
                    if rotte < 0 else
                    f" — ATTENZIONE: {rotte} righe illeggibili nel log dei token, "
                    "spesa forse sottostimata")
    righe_forte = []
    if "forte_tetto" in stato:
        usato, tetto_forte = _dollari(stato.get("forte_usato")), _dollari(stato.get("forte_tetto"))
        r_tf = f" su un tetto di ${tetto_forte:.2f}" if tetto_forte is not None else ""
        righe_forte = [f"Claude (cervello forte) oggi: conto illeggibile, forte fermo{r_tf}"
                       if usato is None else
                       f"Claude (cervello forte) oggi: ${usato:.2f}{r_tf} (equivalente API, "
                       "indicativo)"]
    attivi, fermi = _intero(stato.get("lead_attivi")), _intero(stato.get("lead_fermi"))
    r_lead = ("Lead attivi: non letti" if attivi is None else
              f"Lead attivi: {attivi} (fermi da {GIORNI_LEAD_FERMO}+ giorni: "
              f"{'non letti' if fermi is None else fermi})")
    firme = _intero(stato.get("firme_in_attesa"))
    r_firme = f"Firme in attesa: {'non lette' if firme is None else firme}"
    return [r_spesa] + righe_forte + [r_lead, r_firme]


def _stampa_sicura(testo: str) -> None:
    """R-267-1: print che non solleva mai (stdout chiuso, pipe rotta, disco pieno):
    chiamata dal `finally` del giro, un'eccezione qui sostituirebbe l'exit code."""
    try:
        print(testo, flush=True)
    except Exception:
        pass


def _firma_notturna(kernel: Any) -> None:
    """Decisione operatore 2026-10-19: le firme chieste di notte scadono dopo 24 ore
    (env GAS_APPROVAL_TIMEOUT_NOTTE_SECS), non dopo 30 minuti. Mai eccezioni: un
    kernel che non accetta l'attributo resta col default di giorno (più corto, quindi
    più prudente)."""
    try:
        from modules.memory import approval_timeout_notte_secs
        kernel.approval_timeout_secs = approval_timeout_notte_secs()
    except Exception as e:
        logging.warning("notte: scadenza notturna delle firme non impostata: %s", e)


def _chiudi_firme_scadute(root: Path) -> int:
    """C5: a fine giro chiude le richieste di firma scadute senza risposta (restano
    nel DB per audit) e ritorna quante: il numero va negli avvisi del mattino, al
    posto di un messaggio a parte. Mai eccezioni (§9): errore → 0."""
    try:
        from modules.memory import MemoryStore, default_db_path
        # R-381-3: come gas doctor, niente DB creato come effetto collaterale.
        if not default_db_path(root).exists():
            return 0
        mem = MemoryStore(default_db_path(root))
        if not mem.available:
            return 0
        return len(mem.scadi_approvazioni())
    except Exception as e:
        logging.warning("notte: firme scadute non controllate: %s", e)
        return 0


def _lezioni_in_attesa(kernel: Any) -> Optional[int]:
    """R-345-3: quante lezioni aspettano ancora il sì dell'operatore. Mai eccezioni:
    kernel o memoria assenti/rotti → None (il messaggio conta solo quelle di stanotte)."""
    try:
        mem = getattr(kernel, "memory", None)
        if mem is None:
            return None
        return len(mem.lista_lezioni("proposta"))
    except Exception as e:
        logging.warning("notte: lezioni in attesa non contate: %s", e)
        return None


def componi_messaggio_interrotto(ora: str, esiti: List[Dict[str, Any]],
                                 compito_fermato: Optional[str] = None,
                                 riepilogo: bool = False,
                                 solo_conteggi: bool = False) -> str:
    """V-3 bot #408: avviso del tetto duro con i compiti già finiti. Solo metadati del
    kernel e nomi del catalogo che passano `_NOME_RE` (sennò «voce N»), con la stessa lista
    bianca del messaggio del mattino. Con `solo_conteggi` niente righe per compito."""
    righe = [f"Gas — giro notturno INTERROTTO alle {ora}: {TETTO_DURO_NOTTE}. "
             "Dettagli in gas_debug.log."]
    if compito_fermato:
        righe.append(f"Compito fermato a metà: {_nome_voce(compito_fermato, len(esiti) + 1)} "
                     "(il giro dopo lo riprende).")
    if esiti:
        ok = sum(1 for e in esiti if _simbolo(e) == ESITI_MATTINO["ok"])
        righe += ["", f"Compiti finiti prima dell'arresto: {len(esiti)} · ok: {ok} · "
                      f"ko: {len(esiti) - ok}"]
        if not solo_conteggi:
            for i, e in enumerate(esiti, 1):
                righe.append(f"{_simbolo(e)} {_nome_voce(e.get('nome'), i)} "
                             f"({', '.join(_parti_conteggi(e))})")
    else:
        righe.append("Nessun compito finito prima dell'arresto.")
    if riepilogo:
        righe += ["", f"Risposte e dettagli (testo NON verificato): {NOTTE_DIR}/{RIEPILOGO}"]
    return "\n".join(righe)


def _notifica_telegram(inizio: str, esiti: List[Dict[str, Any]], avvisi: List[str],
                       interrotto: Optional[str] = None,
                       lezioni_in_attesa: Optional[int] = None,
                       stato: Optional[Dict[str, Any]] = None,
                       compito_fermato: Optional[str] = None,
                       riepilogo: bool = False,
                       saltati: Optional[List[Any]] = None,
                       sottofondo: Optional[Dict[str, Any]] = None) -> None:
    """Compone e invia il riepilogo del mattino. Mai eccezioni: anche un errore nel
    comporre il messaggio è solo loggato e non cambia l'esito del giro (R-238-2).
    `interrotto` = nome del tipo d'eccezione se il giro si è fermato prima della
    fine, oppure GIRO_OCCUPATO se non è partito per il lock già preso: in entrambi
    i casi parte un testo fisso, così il silenzio non si confonde con «Telegram
    spento» (V-1 bot #169, V-1 bot #170). Col tetto duro (`interrotto` =
    TETTO_DURO_NOTTE) il testo elenca anche i compiti già finiti (`esiti`), il compito
    fermato a metà e, se `riepilogo`, dove sta il resoconto (V-3 bot #408)."""
    if os.environ.get("GAS_NOTTE_TELEGRAM", "").strip() == "0":
        return
    try:
        from modules.telegram.bot import TELEGRAM_MAX_CHARS, invia_notifica, lunghezza_telegram
        if interrotto is not None:
            if interrotto == TETTO_DURO_NOTTE:
                testo = componi_messaggio_interrotto(inizio, esiti, compito_fermato, riepilogo)
                if lunghezza_telegram(testo) > TELEGRAM_MAX_CHARS:  # mai oltre il limite
                    testo = componi_messaggio_interrotto(inizio, esiti, compito_fermato,
                                                         riepilogo, solo_conteggi=True)
            elif interrotto == GIRO_OCCUPATO:
                # V-1 bot #170: il silenzio col lock occupato non è distinguibile da
                # «Telegram spento»; un giro appeso lascerebbe muti anche i successivi.
                testo = (f"Gas — giro notturno NON avviato alle {inizio}: un altro giro "
                         "è ancora in corso. Se succede più notti di fila, controlla "
                         "gas_debug.log.")
            else:  # R-944R7-2: solo un identificatore Python, sennò una parola fissa
                tipo = (interrotto if isinstance(interrotto, str)
                        and _TIPO_ERRORE_RE.fullmatch(interrotto) else "errore")
                testo = (f"Gas — giro notturno INTERROTTO alle {inizio}: {tipo}. "
                         "Dettagli in gas_debug.log.")
        else:
            testo = componi_messaggio_telegram(inizio, esiti, avvisi,
                                               lezioni_in_attesa=lezioni_in_attesa,
                                               stato=stato, saltati=saltati,
                                               sottofondo=sottofondo)
        if interrotto is None and lunghezza_telegram(testo) > TELEGRAM_MAX_CHARS:
            # V-1 verifica esterna #169: meglio i soli conteggi che nessun messaggio.
            testo = componi_messaggio_telegram(inizio, esiti, avvisi, solo_conteggi=True,
                                               lezioni_in_attesa=lezioni_in_attesa,
                                               stato=stato, saltati=saltati,
                                               sottofondo=sottofondo)
        inviato, motivo = invia_notifica(testo)
    except Exception as e:
        logging.warning("notte: riepilogo Telegram non inviato: %s", type(e).__name__)
        _stampa_sicura(f"Riepilogo Telegram NON inviato: errore {type(e).__name__} "
                       "(dettagli in gas_debug.log)")
        return
    # Prova reale 2026-10-11: il messaggio non è arrivato e il motivo stava solo in
    # gas_debug.log. Ora si vede a schermo e nel log del timer (launchd.log).
    # `motivo` è un testo fisso di bot.py (mai token né ID).
    if not inviato:
        logging.warning("notte: riepilogo Telegram non inviato: %s", motivo)
        _stampa_sicura(f"Riepilogo Telegram NON inviato: {motivo}")
    else:
        _stampa_sicura("Riepilogo Telegram inviato.")


def _ora_locale() -> str:
    return datetime.now(timezone.utc).astimezone().strftime("%Y-%m-%d %H:%M")


def _env_budget() -> float:
    """GAS_DAILY_TOKEN_BUDGET come float; assente o non valido → 0.0 (spento)."""
    try:
        v = float(os.environ.get("GAS_DAILY_TOKEN_BUDGET", "").strip() or 0.0)
    except ValueError:
        return 0.0
    return v if math.isfinite(v) else 0.0


def _scrivi_atomico(path: Path, testo: str, suffisso: str = "") -> None:
    """Scrive `testo` in `path` passando da un file temporaneo e os.replace. `suffisso`
    distingue il temporaneo di un altro thread dello stesso processo (il timer del tetto
    duro, V-3 bot #408): due scritture insieme non si mescolano mai nello stesso file."""
    tmp = path.with_name(f".{path.name}.tmp.{os.getpid()}{suffisso}")
    tmp.write_text(testo, encoding="utf-8")
    os.replace(tmp, path)


def _leggi_in_corso(notte_dir: Path) -> Dict[str, Dict[str, Any]]:
    """R7: i compiti rimasti a metà nei giri precedenti, {nome: {tentativi, inizio}}.
    Mai eccezioni: file assente → {}; illeggibile o rovinato → {} e avviso nel log
    (un registro rotto non deve fermare il giro)."""
    path = notte_dir / IN_CORSO
    try:
        dati = json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        return {}
    except Exception as e:
        logging.warning("notte: %s illeggibile (%s): nessuna ripresa", IN_CORSO, e)
        return {}
    if not isinstance(dati, dict):
        return {}
    pulito: Dict[str, Dict[str, Any]] = {}
    for nome, v in dati.items():
        t = v.get("tentativi") if isinstance(v, dict) else None
        # V-4 verifica esterna #234: niente bool (True è un int) né numeri assurdi
        sospetto = isinstance(v, dict) and v.get("sospetto") is True
        # R-419-1: tentativi 0 ammesso solo per un compito «sospetto» (saltato dopo
        # MAX_TENTATIVI interruzioni: riparte da capo ma in coda, dopo gli altri)
        if (isinstance(nome, str) and _NOME_RE.fullmatch(nome) and type(t) is int
                and (0 < t <= 1000 or (t == 0 and sospetto))):  # V-2 #234: sospetto anche t>0
            pulito[nome] = {"tentativi": t, "inizio": str(v.get("inizio", ""))[:40]}
            if sospetto:
                pulito[nome]["sospetto"] = True
    return pulito


def _scrivi_in_corso(notte_dir: Path, in_corso: Dict[str, Dict[str, Any]]) -> None:
    """R7: salva il registro dei compiti in corso (scrittura atomica). Mai eccezioni:
    se non si scrive, il giro va avanti senza ripresa (avviso nel log)."""
    try:
        _scrivi_atomico(notte_dir / IN_CORSO, json.dumps(in_corso, ensure_ascii=False))
    except Exception as e:
        logging.warning("notte: %s non scritto (%s): ripresa non garantita", IN_CORSO, e)


def _ordina_riprese(compiti: List[Dict[str, Any]], in_corso: Dict[str, Dict[str, Any]],
                    avvisi: List[str], a_mano: bool = False, pota: bool = True
                    ) -> Tuple[List[Dict[str, Any]], int]:
    """R7: i compiti rimasti a metà ripartono DOPO quelli mai interrotti (prima chi
    è stato interrotto una volta, poi chi 2+ volte), marcati `ripresa`. Oltre
    MAX_TENTATIVI avvii interrotti il compito si salta (avviso) e il suo conto si
    azzera, così il giro dopo ci riprova da capo invece di saltarlo per sempre;
    R-419-1: resta però segnato «sospetto» e riparte in coda, dopo gli altri, finché
    non finisce una volta senza far cadere Gas.
    R-406-1: ritorna anche quanti compiti sono stati saltati (contano come ko per
    l'exit code); `a_mano` (gas notte <nome>, /compito) = l'operatore lo chiede
    esplicitamente: si rilancia lo stesso. R-406-2: in un giro completo le voci di
    compiti che non sono più tra quelli attivi del catalogo si tolgono; R-407-1: solo
    se il catalogo è stato letto senza avvisi (`pota`), così un catalogo assente o
    rovinato per un momento non cancella i conti dei crash."""
    nomi = {c["nome"] for c in compiti}
    if not a_mano and pota:
        for vecchio in [n for n in in_corso if n not in nomi]:
            del in_corso[vecchio]
    ripresi: List[Dict[str, Any]] = []
    altri: List[Dict[str, Any]] = []
    in_coda: List[Dict[str, Any]] = []  # V-1 bot #234: ripresi già falliti 2+ volte
    saltati = 0
    for c in compiti:
        info = in_corso.get(c["nome"])
        if info is None:
            altri.append(c)
        elif info["tentativi"] == 0:  # R-419-1: sospetto, riparte da capo ma in coda
            in_coda.append(c)
        elif info.get("sospetto") and info["tentativi"] < MAX_TENTATIVI:
            # V-2 verifica #234 (4° giro): un sospetto ricaduto resta in coda, ripreso
            in_coda.append({**c, "ripresa": True, "rilancio_a_mano": False,
                            "interruzioni": info["tentativi"]})
        elif info["tentativi"] >= MAX_TENTATIVI and not a_mano:
            avvisi.append(f"compito '{c['nome']}' interrotto {info['tentativi']} volte di "
                          "fila: saltato in questo giro, controlla gas_debug.log")
            in_corso[c["nome"]] = {"tentativi": 0, "inizio": info.get("inizio", ""),
                                   "sospetto": True}
            saltati += 1
        else:
            # V-2 bot #234: l'avviso «ripreso» lo scrive il giro quando il compito parte
            # davvero (kernel avviato, tempo rimasto), non qui.
            voce = {**c, "ripresa": True,
                    "rilancio_a_mano": info["tentativi"] >= MAX_TENTATIVI,
                    "interruzioni": info["tentativi"]}
            # V-1 bot #234: interrotto una volta → tra i ripresi; 2+ volte → in coda.
            (in_coda if info["tentativi"] >= 2 else ripresi).append(voce)
    # V-1 verifica esterna #234 (3° giro, MEDIA) e R-419-1: i compiti mai interrotti
    # (e mai sospetti) partono SEMPRE per primi; poi i ripresi (interrotti una volta),
    # infine quelli già falliti 2+ volte e i sospetti. Un compito che fa cadere Gas
    # costa agli altri solo la prima notte, quando non si sa ancora che crasha.
    return altri + ripresi + in_coda, saltati


def _impronta(prompt: str) -> str:
    """R7 fetta 3: impronta del prompt; se l'operatore lo cambia, la pausa decade."""
    import hashlib
    return hashlib.sha256(prompt.encode("utf-8")).hexdigest()[:16]


def _leggi_stato_lavori(notte_dir: Path) -> Dict[str, Dict[str, Any]]:
    """R7 fetta 3: lo stato dei lavori ricorrenti, {nome: {stato, ultimo, ko_di_fila,
    fino_a, impronta}}. Mai eccezioni: assente → {}; illeggibile o rovinato → {} con
    avviso nel log (un registro rotto non ferma il giro: al peggio si ritenta)."""
    try:
        dati = json.loads((notte_dir / STATO_LAVORI).read_text(encoding="utf-8"))
    except FileNotFoundError:
        return {}
    except Exception as e:
        logging.warning("notte: %s illeggibile (%s): stato dei lavori azzerato", STATO_LAVORI, e)
        return {}
    if not isinstance(dati, dict):
        return {}
    pulito: Dict[str, Dict[str, Any]] = {}
    for nome, v in dati.items():
        if not (isinstance(nome, str) and _NOME_RE.fullmatch(nome) and isinstance(v, dict)
                and v.get("stato") in STATI_LAVORO):
            continue
        ko = v.get("ko_di_fila")
        fino = v.get("fino_a")
        pulito[nome] = {
            "stato": v["stato"],
            "ultimo": str(v.get("ultimo", ""))[:40],
            "ko_di_fila": ko if type(ko) is int and 0 <= ko <= 1000 else 0,
            # review #839-F3 R-839-1: solo date plausibili (oltre la pausa massima da
            # adesso → 0, la pausa non vale): una data enorme non arriva a fromtimestamp
            "fino_a": (float(fino) if isinstance(fino, (int, float)) and not isinstance(fino, bool)
                       and math.isfinite(fino)
                       and 0 <= fino <= time.time() + GIORNI_PAUSA * 86400 + 60 else 0.0),
            "impronta": str(v.get("impronta", ""))[:16],
        }
        if v.get("esterno") is True:
            pulito[nome]["esterno"] = True
        est = v.get("esterni_di_fila")
        if type(est) is int and 0 < est <= 1000:
            pulito[nome]["esterni_di_fila"] = est
    return pulito


def _scrivi_stato_lavori(notte_dir: Path, lavori: Dict[str, Dict[str, Any]]) -> None:
    """Scrittura atomica; mai eccezioni (avviso nel log)."""
    try:
        _scrivi_atomico(notte_dir / STATO_LAVORI, json.dumps(lavori, ensure_ascii=False))
    except Exception as e:
        logging.warning("notte: %s non scritto (%s)", STATO_LAVORI, e)


def _in_pausa(c: Dict[str, Any], lavori: Dict[str, Dict[str, Any]], adesso: float) -> bool:
    """Un lavoro «da non ritentare» resta fermo fino a `fino_a`, salvo prompt cambiato.
    Una data oltre GIORNI_PAUSA da adesso (orologio portato indietro, file alterato) non
    vale: il lavoro si ritenta invece di restare fermo per sempre."""
    info = lavori.get(c["nome"])
    return bool(info and info["stato"] == "da_non_ritentare"
                and info["impronta"] == _impronta(c["prompt"])
                and adesso < info["fino_a"] <= adesso + GIORNI_PAUSA * 86400 + 60)


def _aggiorna_lavoro(lavori: Dict[str, Dict[str, Any]], c: Dict[str, Any],
                     esito: Dict[str, Any], adesso: float) -> None:
    """R7 fetta 3: ok senza firme in sospeso → «fatto»; ok con azioni in attesa della
    firma → «in_sospeso»; ko → «fallito», e dopo KO_DI_FILA_PAUSA ko di fila
    «da_non_ritentare» per GIORNI_PAUSA giorni (avviso nel riepilogo)."""
    prima = lavori.get(c["nome"], {})
    impronta = _impronta(c["prompt"])
    ko_prima = prima.get("ko_di_fila", 0) if prima.get("impronta") == impronta else 0
    voce: Dict[str, Any] = {"ultimo": _ora_locale(), "impronta": impronta, "fino_a": 0.0}
    if esito.get("esito") != "ok" and _ko_esterno(esito):
        # verifica esterna #399 V-1: provider giù, budget o cervello forte fermo non
        # dicono niente del lavoro: «fallito», ma il conto dei ko di fila non cambia
        # (tre notti di guasto non mettono in pausa tutti i lavori)
        esterni = (prima.get("esterni_di_fila", 0) if prima.get("impronta") == impronta else 0) + 1
        voce.update(stato="fallito", ko_di_fila=ko_prima, esterno=True, esterni_di_fila=esterni)
        if (prima.get("stato") == "da_non_ritentare" and prima.get("impronta") == impronta
                and prima.get("fino_a", 0) > adesso):
            # R-843-1: un guasto esterno durante la pausa (rilancio a mano) non la toglie;
            # R-845R7-1: controllato PRIMA della soglia, così vale anche per una pausa nata
            # da guasti esterni (niente pausa allungata né avviso ripetuto)
            voce.update(stato="da_non_ritentare", fino_a=prima["fino_a"])
        elif esterni >= ESTERNI_DI_FILA_PAUSA:  # verifica esterna #399 (3b188028) V-1
            voce.update(stato="da_non_ritentare", fino_a=adesso + GIORNI_PAUSA * 86400)
    elif esito.get("esito") == "ok":
        voce.update(stato="in_sospeso" if esito.get("in_attesa") else "fatto", ko_di_fila=0)
    else:
        ko = ko_prima + 1
        voce["ko_di_fila"] = ko
        if ko >= KO_DI_FILA_PAUSA:
            voce.update(stato="da_non_ritentare", fino_a=adesso + GIORNI_PAUSA * 86400)
        else:
            voce["stato"] = "fallito"
    lavori[c["nome"]] = voce


def _giorno(ts: float) -> str:
    """gg/mm di una data; mai eccezioni (review #839-F3 R-839-1)."""
    try:
        return datetime.fromtimestamp(ts).strftime("%d/%m")
    except (OverflowError, OSError, ValueError):
        return "?"


# Inizi dei testi d'errore del kernel (gas.py run_turn) che vengono da fuori del lavoro.
_ERRORI_ESTERNI = ("Pipeline esausta", "Budget giornaliero esaurito", "Cervello forte fermo",
                   "Questa richiesta contiene dati di clienti",
                   # review #844-MERGE R-844M-1: «Sempre Opus» (GAS_SOLO_OPUS, PR #397)
                   "Rispondo solo con Claude Opus")
# verifica esterna #399 (3b188028) V-1: un guasto «esterno» può dipendere dal prompt (ogni
# notte uguale): dopo tanti di fila il lavoro va in pausa lo stesso, con lo stesso avviso
ESTERNI_DI_FILA_PAUSA = 14


# Bot #399 (3b188028) V-1: «Pipeline esausta» (e gli altri errori col dettaglio dei motivi)
# copre anche motivi che nascono dal lavoro stesso (gas.py run_turn: tetto di chiamate per
# turno, risposta vuota, 10 iterazioni senza risposta finale). Con uno di questi nel
# dettaglio il ko conta come un ko vero, anche se insieme c'è un guasto di provider
# (R-847R7-2: compromesso dichiarato in reports/setup_notte.md).
_MOTIVI_DEL_LAVORO = ("chiamate al modello per turno", "risposta vuota",
                      "iterazioni senza risposta finale")


def _ko_esterno(esito: Dict[str, Any]) -> bool:
    errore = str(esito.get("errore", ""))
    # R-847R7-1: il dettaglio dei motivi c'è anche in «Rispondo solo con Claude Opus…» e in
    # «Questa richiesta contiene dati di clienti…» (gas.py, ramo _solo_forte_lead): il
    # controllo vale per ogni errore, non solo per «Pipeline esausta»
    if any(m in errore for m in _MOTIVI_DEL_LAVORO):
        return False
    return errore.startswith(_ERRORI_ESTERNI)


def _volte(info: Dict[str, Any]) -> str:
    """Perché un lavoro è fermo: ko veri di fila, oppure guasti esterni di fila."""
    if info.get("esterno") and info.get("esterni_di_fila", 0) >= ESTERNI_DI_FILA_PAUSA:
        return f"{info['esterni_di_fila']} volte di fila per guasti esterni"
    return f"{info['ko_di_fila']} volte di fila"


_ETICHETTE_LAVORO = {"fatto": "fatto", "in_sospeso": "in sospeso (aspetta la tua firma)",
                     "fallito": "fallito", "da_non_ritentare": "da non ritentare"}


def righe_lavori(compiti_catalogo: List[Dict[str, Any]],
                 lavori: Dict[str, Dict[str, Any]]) -> List[str]:
    """Una riga per lavoro attivo del catalogo: nome, stato, ultimo giro. Solo metadati
    del kernel (mai testo del modello)."""
    righe = []
    for c in compiti_catalogo:
        info = lavori.get(c["nome"])
        if not info:
            righe.append(f"{c['nome']}: mai eseguito")
            continue
        testo = f"{c['nome']}: {_ETICHETTE_LAVORO[info['stato']]} (ultimo giro {info['ultimo']})"
        if info["stato"] == "fallito":
            if info.get("esterno"):
                testo += (" per un guasto esterno (provider, budget o cervello forte), non "
                          f"contato ({info.get('esterni_di_fila', 1)} di fila)")
            testo += f", ko di fila: {info['ko_di_fila']}"
        elif info["stato"] == "da_non_ritentare":
            fino = _giorno(info["fino_a"])
            testo += (f", fallito {_volte(info)}: fermo fino al {fino} "
                      f"(rilancialo a mano: python3 gas.py notte {c['nome']})")
        righe.append(testo)
    return righe


def _arma_tetto_giro(secondi: float, alla_scadenza: Callable[[], None]) -> Any:
    """R7 fetta 4: timer demone del tetto DURO del giro (i test lo sostituiscono).
    R-866R7-3: attesa limitata a TETTO_TIMER_NOTTE_S (30 giorni, molto oltre ogni giro)."""
    timer = threading.Timer(min(max(0.0, secondi), TETTO_TIMER_NOTTE_S), alla_scadenza)
    timer.daemon = True
    timer.start()
    return timer


def _termina_giro() -> None:
    """Uscita immediata del processo del giro (i test la sostituiscono). Il lock del giro
    (flock) lo libera il sistema all'uscita; il compito a metà resta in in_corso.json e
    il giro dopo lo riprende (per ultimo se è già caduto altre volte) o lo salta dopo
    MAX_TENTATIVI interruzioni. LIMITI dichiarati (R-866R7-1/4): i figli non vengono
    fermati qui — `claude -p` ha una sessione propria e può finire la richiesta in corso
    (il browser invece muore col processo: bwrap --die-with-parent); un compito che si
    appende sempre consuma il giro per MAX_TENTATIVI notti prima di essere saltato."""
    os._exit(1)


def _arresto_di_sicurezza(termina: Callable[[], None],
                          scrivi: Callable[[int, bytes], Any] = os.write,
                          motivo: str = ARRESTO_AVVISO_APPESO) -> None:
    """R-889R7-1: l'avviso del tetto duro è appeso oltre ATTESA_AVVISO_DURO_S: una riga
    sullo stderr (launchd.log; per il giro lanciato da Telegram .gas_notte/telegram_giro.log,
    R-891R7-3), poi l'uscita, anche se la scrittura fallisce. Niente logging: il lock del
    gestore del log può tenerlo proprio il thread appeso; os.write non prende lock di Python.
    `scrivi` esiste per i test (bot #427 V-2: niente patch di os.write per tutto il processo)."""
    try:
        scrivi(2, f"notte: {motivo}\n".encode("utf-8"))
    except Exception:
        pass
    termina()


def _nuova_guardia() -> Dict[str, Any]:
    """R-866R7-2: stato condiviso tra il timer del tetto duro e la fine normale del giro:
    chi chiude per primo vince (un solo avviso, niente uscita a metà riepilogo).
    V-3 bot #408: il giro ci mette anche i dati del resoconto dell'arresto (`esiti` è la
    stessa lista che riempie il giro; `riepilogo_scritto` = ultimo_giro.md già scritto)."""
    return {"lock": threading.Lock(), "chiuso": False, "compito": None,
            "esiti": None, "avvisi": None, "inizio": None, "catalogo": None,
            "notte_dir": None, "riepilogo_scritto": False}


def _riepilogo_arresto(guardia: Dict[str, Any],
                       compito: Optional[str] = None) -> Tuple[List[Dict[str, Any]], bool]:
    """V-3 bot #408: al tetto duro scrive un ultimo_giro.md minimo coi compiti già finiti,
    senza rete e senza modello. Ritorna (compiti finiti, riepilogo presente su disco).
    Non sovrascrive il riepilogo completo se il giro l'ha già scritto. `compito` = il
    compito fermato a metà, letto una volta sola da chi chiama (#921: file e avviso
    nominano lo stesso). Mai eccezioni."""
    try:
        fatti = list(guardia.get("esiti") or [])  # copia: il giro può ancora aggiungere
    except Exception:
        fatti = []
    notte_dir = guardia.get("notte_dir")
    if notte_dir is None:
        return fatti, False
    try:
        with guardia["lock"]:
            if guardia.get("riepilogo_scritto"):
                return fatti, True
        dove = (f"; il compito '{compito}' era a metà: resta in {IN_CORSO} e il giro dopo "
                "lo riprende" if compito else "; tutti i compiti erano già finiti")
        riga = (f"giro INTERROTTO alle {_ora_locale()}: {TETTO_DURO_NOTTE}{dove}. "
                "Stato del mattino non calcolato.")
        avvisi = list(guardia.get("avvisi") or []) + [riga]
        testo = _componi_riepilogo(guardia.get("inizio") or _ora_locale(),
                                   guardia.get("catalogo") or Path("?"), fatti, avvisi)
        _scrivi_atomico(Path(notte_dir) / RIEPILOGO, testo, suffisso=".arresto")
        return fatti, True
    except Exception as e:  # §9: l'arresto avviene comunque
        logging.warning("notte: riepilogo del tetto duro non scritto: %s", type(e).__name__)
        return fatti, False


def _giro_scaduto(guardia: Optional[Dict[str, Any]] = None) -> None:
    """Il giro è oltre `GAS_NOTTE_MAX_SEC_GIRO` + MARGINE_DURO_S: un compito è appeso dentro
    una chiamata (modello o strumento) e il controllo tra un evento e l'altro non arriva
    mai. Ordine (R-921R7-2): timer di sicurezza armato, resoconto su disco, avviso
    «INTERROTTO» coi compiti già finiti (solo metadati), arresto del processo."""
    guardia = guardia if guardia is not None else _nuova_guardia()
    with guardia["lock"]:
        if guardia["chiuso"]:
            return  # il giro è già finito da solo
        guardia["chiuso"] = True
    sicurezza: Any = None
    try:
        # V-2 bot #408: l'arresto non dipende dalla rete. Se l'invio dell'avviso si appende
        # (per esempio sul DNS, dove il timeout di urlopen non vale), un secondo timer ferma
        # il processo dopo ATTESA_AVVISO_DURO_S.
        termina = _termina_giro
        sicurezza = _arma_tetto_giro(ATTESA_AVVISO_DURO_S,
                                     lambda: _arresto_di_sicurezza(termina))
    except Exception as e:  # §9: senza il secondo timer si prova lo stesso l'avviso
        logging.warning("notte: timer di sicurezza del tetto duro non armato: %s",
                        type(e).__name__)
    try:
        # R-866R7-4: il nome viene dal catalogo dell'operatore (mai testo del modello)
        logging.warning("notte: %s (compito in corso: %s)", TETTO_DURO_NOTTE,
                        guardia.get("compito") or "nessuno")
        _stampa_sicura(f"Giro notturno interrotto: {TETTO_DURO_NOTTE}")
        # V-3 bot #408: prima il resoconto su disco (niente rete), poi l'avviso coi compiti
        compito = guardia.get("compito")  # letto una volta: file e avviso coincidono
        fatti, c_e_riepilogo = _riepilogo_arresto(guardia, compito)
        _notifica_telegram(_ora_locale(), fatti, [], TETTO_DURO_NOTTE,
                           compito_fermato=compito, riepilogo=c_e_riepilogo)
    except Exception as e:  # §9: l'arresto avviene comunque
        logging.warning("notte: avviso del tetto duro non inviato: %s", type(e).__name__)
    finally:
        if sicurezza is not None:
            try:
                sicurezza.cancel()
            except Exception:
                pass
        _termina_giro()


def esegui_notte(root_dir: Optional[str] = None, catalogo: Optional[Path] = None,
                 kernel_factory: Optional[Callable[[str], Any]] = None,
                 solo: Optional[str] = None) -> int:
    """Un giro completo (R1: con `solo` = nome, il solo compito del catalogo con quel
    nome esatto; nome assente o non attivo → avviso ed exit 1; R7: i compiti rimasti
    a metà per un crash ripartono dopo gli altri, oltre MAX_TENTATIVI si saltano → exit 1).
    Exit code: 0 tutti i compiti ok (o nessuno attivo),
    1 almeno un compito ko, saltato per tempo, catalogo non valido o giro
    interrotto da un errore (anche un lock che fallisce per un motivo diverso dal
    lock occupato), 2 un altro giro è in corso. A fine giro, a lock rilasciato,
    parte il messaggio Telegram: riepilogo, «INTERROTTO alle …» o «NON avviato»."""
    root = Path(root_dir or os.getcwd()).resolve()
    catalogo = (catalogo or catalogo_default()).expanduser()
    notte_dir = root / NOTTE_DIR
    lock_f = None
    da_notificare: Optional[Tuple[Any, ...]] = None
    tetto_duro: Any = None
    guardia: Optional[Dict[str, Any]] = None
    try:
        notte_dir.mkdir(parents=True, exist_ok=True)
        try:
            (notte_dir / AVVIO).write_text(_ora_locale() + "\n", encoding="utf-8")
        except Exception as e:
            logging.warning("notte: marcatore di avvio non scritto: %s", e)
        if fcntl is not None:
            lock_f = open(notte_dir / "lock", "w")
            try:
                fcntl.flock(lock_f.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
            except OSError as e:
                # V-2 bot #171: «un altro giro in corso» solo se il lock è davvero
                # occupato; ENOLCK/EINVAL (fs senza flock) vanno come giro interrotto.
                if e.errno not in (errno.EAGAIN, errno.EWOULDBLOCK):
                    raise
                _stampa_sicura("Un altro giro notturno è già in corso: esco.")
                logging.warning("notte: giro NON avviato, lock occupato da un altro giro")
                da_notificare = (_ora_locale(), [], [], GIRO_OCCUPATO)
                return 2
        inizio = _ora_locale()
        compiti, avvisi = carica_catalogo(catalogo, root)
        if solo is not None:
            compiti = [c for c in compiti if c["nome"] == solo]
            if not compiti:
                nome_vis = solo if _NOME_RE.fullmatch(str(solo)) else "(nome non valido)"
                avvisi.append(f"compito '{nome_vis}' non trovato tra i compiti attivi del catalogo")
        catalogo_ko = bool(avvisi) and not compiti  # solo il catalogo decide l'exit code
        # bot #399 V-1: nella sezione dello stato TUTTI i compiti attivi, anche quelli che
        # _ordina_riprese salta per crash ripetuti
        da_mostrare = list(compiti)
        in_corso = _leggi_in_corso(notte_dir)  # R7: ripresa dei compiti rimasti a metà
        letto = dict(in_corso)
        compiti, saltati_r7 = _ordina_riprese(compiti, in_corso, avvisi,
                                              a_mano=solo is not None, pota=not avvisi)
        if in_corso != letto:
            _scrivi_in_corso(notte_dir, in_corso)  # conto azzerato dei compiti saltati
        # R7 fetta 3: stato dei lavori ricorrenti. In un giro completo un lavoro
        # «da non ritentare» resta fermo (avviso); `gas notte <nome>` lo rilancia sempre.
        lavori = _leggi_stato_lavori(notte_dir)
        if solo is None and not avvisi:  # come R-407-1: si pota solo a catalogo sano
            for vecchio in [n for n in lavori if n not in {c["nome"] for c in compiti}]:
                del lavori[vecchio]
        adesso = time.time()
        if solo is None:
            for c in [c for c in compiti if _in_pausa(c, lavori, adesso)]:
                fino = _giorno(lavori[c["nome"]]["fino_a"])
                avvisi.append(f"compito '{c['nome']}' da non ritentare (fallito "
                              f"{_volte(lavori[c['nome']])}): fermo fino "
                              f"al {fino}; per rilanciarlo: python3 gas.py notte {c['nome']}")
            compiti = [c for c in compiti if not _in_pausa(c, lavori, adesso)]
        if _env_budget() <= 0.0:
            os.environ["GAS_DAILY_TOKEN_BUDGET"] = BUDGET_NOTTE_DEFAULT_USD
            avvisi.append(f"GAS_DAILY_TOKEN_BUDGET non impostato: tetto di spesa del giro "
                          f"= {BUDGET_NOTTE_DEFAULT_USD} USD/24h (impostalo nel .env)")
        for a in avvisi:
            logging.warning("notte: %s", a)
        if kernel_factory is None:
            from gas import GasKernel
            # R-220-2: il compito non tocca la conversazione dell'operatore.
            kernel_factory = lambda r: GasKernel(root_dir=r, carica_storia=False)  # noqa: E731
        max_compito = _env_secondi("GAS_NOTTE_MAX_SEC_COMPITO", MAX_SEC_COMPITO_DEFAULT)
        max_giro = _env_secondi("GAS_NOTTE_MAX_SEC_GIRO", MAX_SEC_GIRO_DEFAULT)
        t_giro = time.monotonic()
        # R7 fetta 4: tetto DURO. Il tetto del giro e quello del compito si controllano tra un
        # evento e l'altro; un compito appeso dentro una chiamata li scavalca. Oltre il tetto
        # del giro più un margine il processo si ferma da solo, con l'avviso «INTERROTTO».
        guardia = _nuova_guardia()
        esiti: List[Dict[str, Any]] = []
        # V-3 bot #408: i dati per il resoconto dell'arresto (stesse liste del giro)
        guardia.update(esiti=esiti, avvisi=avvisi, inizio=inizio, catalogo=catalogo,
                       notte_dir=notte_dir)
        tetto_duro = _arma_tetto_giro(max_giro + MARGINE_DURO_S,
                                      lambda: _giro_scaduto(guardia))
        tempo_finito = False
        kernel: Any = None
        for i, c in enumerate(compiti):
            resta = max_giro - (time.monotonic() - t_giro)
            if resta <= 0:
                saltati = [x["nome"] for x in compiti[i:]]
                avvisi.append(f"tetto di tempo del giro ({max_giro}s) raggiunto: "
                              f"saltati {len(saltati)} compiti ({', '.join(saltati)})")
                logging.warning("notte: %s", avvisi[-1])
                tempo_finito = True
                break
            try:
                kernel = kernel_factory(str(root))
                _firma_notturna(kernel)
            except Exception as e:
                logging.warning("notte: kernel non creato per %s: %s", c["nome"], e)
                esiti.append({"nome": c["nome"], "esito": "ko", "tool": 0, "durata": 0,
                              "risposta": "", "errore": "kernel non avviato (gas_debug.log)"})
                continue
            if c.get("ripresa"):  # V-2 bot #234: avviso solo per una ripresa vera
                extra = (f" (rilanciato a mano dopo {c.get('interruzioni')} interruzioni)"
                         if c.get("rilancio_a_mano") else "")
                avvisi.append(f"compito '{c['nome']}' ripreso: il giro precedente si era "
                              f"interrotto a metà{extra}")
                logging.warning("notte: %s", avvisi[-1])  # R-416-1: anche nella scatola nera
            if guardia is not None:
                guardia["compito"] = c["nome"]
            info_prima = in_corso.get(c["nome"], {})
            prima = info_prima.get("tentativi", 0)
            in_corso[c["nome"]] = {"tentativi": prima + 1, "inizio": _ora_locale()}
            if info_prima.get("sospetto"):  # V-2 #234: resta sospetto finché non finisce bene
                in_corso[c["nome"]]["sospetto"] = True
            _scrivi_in_corso(notte_dir, in_corso)
            def _finito(nome: str = c["nome"]) -> None:
                in_corso.pop(nome, None)  # finito (anche ko): non è un crash
                _scrivi_in_corso(notte_dir, in_corso)
            esito_c = _esegui_compito(kernel, c, notte_dir, min(max_compito, resta),
                                      al_termine=_finito)
            if c.get("ripresa"):
                esito_c["ripreso"] = True
            esiti.append(esito_c)
            if c["nome"] in in_corso:  # rete di sicurezza: al_termine non è stato chiamato
                _finito()
            pausa_prima = lavori.get(c["nome"], {}).get("fino_a", 0.0)
            _aggiorna_lavoro(lavori, c, esito_c, time.time())
            _scrivi_stato_lavori(notte_dir, lavori)
            info_l = lavori[c["nome"]]
            if info_l["stato"] == "da_non_ritentare" and info_l["fino_a"] != pausa_prima:
                # bot #399 V-2: il conto reale (dopo una pausa basta un ko per la successiva);
                # R-843-1: nessun avviso se la pausa in corso è solo rimasta com'era
                avvisi.append(f"compito '{c['nome']}' fallito {_volte(info_l)}: da non "
                              f"ritentare per {GIORNI_PAUSA} giorni (si "
                              f"rilancia a mano con python3 gas.py notte {c['nome']})")
                logging.warning("notte: %s", avvisi[-1])
        if guardia is not None:  # R-867R7 (cosmetica): finiti i compiti, nessuno è «in corso»
            guardia["compito"] = None
        scadute = _chiudi_firme_scadute(root)
        if scadute:
            avvisi.append(f"{scadute} richiesta/e di firma scaduta/e senza risposta: "
                          f"chiuse, NON eseguite")
            logging.warning("notte: %s", avvisi[-1])  # R-417-1: anche in gas_debug.log
        stato = stato_mattino(kernel)
        testo = _componi_riepilogo(inizio, catalogo, esiti, avvisi, stato,
                                   righe_lavori(da_mostrare, lavori))
        try:
            _scrivi_atomico(notte_dir / RIEPILOGO, testo)
            if guardia is not None:  # V-3 bot #408: il timer non lo sovrascrive più
                with guardia["lock"]:
                    guardia["riepilogo_scritto"] = True
        except Exception as e:
            logging.warning("notte: riepilogo non scritto: %s", e)
        _stampa_sicura(testo)
        # inviato a lock rilasciato (V-2 #169)
        eseguiti = {e.get("nome") for e in esiti}
        saltati_nomi = [c["nome"] for c in da_mostrare if c["nome"] not in eseguiti]
        da_notificare = (inizio, esiti, avvisi, None, _lezioni_in_attesa(kernel), stato,
                         None, False, saltati_nomi, _resoconto_sottofondo(root))
        if saltati_r7:  # R-406-1: un salto per crash ripetuti è un ko, anche se era l'unico
            return 1
        if not compiti:
            return 1 if catalogo_ko else 0
        if tempo_finito:
            return 1
        return 0 if all(e["esito"] == "ok" for e in esiti) else 1
    except Exception as e:
        logging.warning("notte: giro interrotto: %s", e)
        _stampa_sicura(f"Giro notturno interrotto: {type(e).__name__} (dettagli in gas_debug.log)")
        # Solo il nome del tipo: il messaggio dell'eccezione può contenere testo non fidato.
        da_notificare = (_ora_locale(),
                         [], [], type(e).__name__)
        return 1
    finally:
        if tetto_duro is not None:
            try:
                tetto_duro.cancel()
            except Exception:
                pass
            if guardia is not None:
                with guardia["lock"]:
                    gia_scaduto = guardia["chiuso"]
                    guardia["chiuso"] = True
                if gia_scaduto:
                    # R-866R7-2: il timer è già partito: niente secondo avviso; si aspetta
                    # che finisca il suo (poi ferma il processo). R-867R7-1: l'attesa supera
                    # quella del timer di sicurezza (bot #408 V-2), così è sempre il timer a
                    # chiudere il processo, anche con l'avviso appeso, mai un ritorno normale
                    da_notificare = None
                    try:
                        tetto_duro.join(ATTESA_AVVISO_DURO_S + 30)
                        vivo = getattr(tetto_duro, "is_alive", None)
                        if callable(vivo) and vivo():
                            # Bot #427 V-1: doppio guasto (timer di sicurezza non armato e
                            # avviso ancora appeso dopo l'attesa): ci si ferma qui, mai un
                            # ritorno normale con il giro scaduto
                            _arresto_di_sicurezza(_termina_giro, motivo=ARRESTO_FINE_GIRO)
                    except Exception:
                        pass
        if lock_f is not None:
            try:
                lock_f.close()
            except Exception:
                pass
        if da_notificare is not None:
            _notifica_telegram(*da_notificare)
