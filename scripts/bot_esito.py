#!/usr/bin/env python3
"""Bot di verifica esterna (V-B vera) — logica deterministica del workflow verifica-bot.yml.

Due comandi, entrambi eseguiti dal workflow nella versione di MAIN (pull_request_target):

  smista  — legge i file della PR e decide se serve la verifica LLM (dosaggio dei costi):
            una PR che tocca SOLO reports/ si approva senza chiamare Claude; una PR che
            tocca la macchina del bot stesso non si approva MAI (merge all'operatore).
  esito   — legge il verdetto strutturato del bot, ricontrolla la head della PR e pubblica
            il CHECK RUN `verifica-bot` dell'App sullo SHA verificato (G-1 verifica chat
            #130: il ruleset richiede quel check, l'approvazione di un'App senza Contents
            write non conterebbe): success solo se il verdetto non è BOCCIATO e non c'è
            nessun finding ALTA/MEDIA; il verdetto integrale va anche in una review COMMENT.

La decisione sta qui e non nel modello: il modello produce un verdetto, questo script
decide. Esiti (evento → conclusione del check):
  APPROVE   → success    il sì del bot;
  COMMENT   → failure    NO nel merito (anche testo ambiguo o incoerente): DEFINITIVO per
                         quello SHA (G-2), un rilancio non lo ritira, serve un commit nuovo;
  RIPROVA   → cancelled  verifica non conclusa (head cambiata, verdetto assente, storico
                         del check illeggibile, strumenti_ok non true — R-196-1): nessun
                         giudizio, si può rilanciare;
  OPERATORE → neutral    macchina del bot con un sì del bot: decide l'operatore (neutral
                         non blocca il ruleset; `gasmerge --auto` vuole success, e dalla
                         voce 7a anche il titolo del merge autonomo: TITOLO_MERGE_AUTONOMO).
                         R-163-1: si valuta PRIMA il verdetto; solo un APPROVE della
                         macchina del bot diventa OPERATORE, un NO resta NO.
"""
from __future__ import annotations

import base64
import bisect
import json
import os
import re
import subprocess
import sys
import unicodedata
import zlib

VERDETTI = ("APPROVATO", "APPROVATO CON RISERVE", "BOCCIATO")
GRAVITA_BLOCCANTI = ("ALTA", "MEDIA")
GRAVITA = ("ALTA", "MEDIA", "BASSA", "COSMETICA")
NOME_CHECK = "verifica-bot"
CONCLUSIONE = {"APPROVE": "success", "COMMENT": "failure", "RIPROVA": "cancelled",
               "OPERATORE": "neutral"}
# Limite GitHub sul corpo di una review: 65536 caratteri. Margine per intestazione.
MAX_TESTO = 60000
MAX_CORPO = 65000
# L'API dei file di una PR restituisce al massimo 3000 file: oltre, l'elenco è parziale.
MAX_FILE_API = 3000

# R-158-1: file che definiscono il bot (workflow, decisione, protocollo, configurazione
# di Claude caricata dal bot). Un'approvazione sbagliata qui si autoalimenterebbe (es. un
# workflow `on: push` con environment verifica-bot riceverebbe la chiave dell'App):
# queste PR le mergia solo l'operatore. Riga con "/" finale = cartella.
MACCHINA_BOT = (
    ".github/",
    ".claude/verifica_esterna.md",
    ".claude/settings.json",
    ".claude/settings.local.json",
    # R-159-1: gli hook sono bash arbitrario (il bot gira con --setting-sources user e non
    # li carica, ma un domani basterebbe un flag per riattivarli col token nell'env).
    ".claude/hooks/",
    ".mcp.json",
    ".claude.json",
    # V-5 verifica esterna #130: la macchina che decide i merge (gate, gasmerge, perimetro,
    # revisore, fine-task) e i test che la proteggono. Per queste PR decide l'operatore.
    "scripts/",
    ".claude/perimetro_review.txt",
    ".claude/agents/revisore.md",
    ".claude/commands/fine-task.md",
    "tests/test_unit_verifica_bot.py",
    "tests/test_unit_gasmerge.py",
    "tests/test_unit_gate.py",
    "tests/test_unit_hooks.py",
    "tests/test_unit_handoff_check.py",
    # V-1 verifica esterna #419 (via M1, 29 nov): la macchina che MERGIA le richieste di
    # sviluppo (F5, PR #417/#419; la regola vale anche prima che i file arrivino su main).
    # Un'approvazione sbagliata qui darebbe all'esecutore merge senza il sì dell'operatore.
    # Review #909-MB: conta TUTTO il codice che gira nel processo che decide il merge
    # (`python -m modules.sviluppo.esecutore merge` carica anche modules/__init__.py e
    # tutto modules/sviluppo/, via __init__ e richieste.py): un test lo controlla.
    ".claude/esecutore_richieste.md",  # prompt fisso dell'esecutore: esegue i merge
    "modules/__init__.py",
    "modules/sviluppo/",               # esecutore (decidi_merge), esiti (COMANDO MERGIA/NO),
    #                                    cassetta (rispondi_merge), richieste, __init__
    "tests/test_unit_esecutore.py",
    "tests/test_unit_esiti.py",
    "tests/test_unit_cassetta.py",
    "tests/test_unit_richieste.py",
)
# G-4 verifica chat #130: senza verifica LLM passano SOLO i log di sessione (lista
# BIANCA). Stato, roadmap, raccomandazioni, setup e design contengono criteri e
# istruzioni: passano dal bot anche se sono .md (assorbe V-6 #130 bis).
LOG_DI_SESSIONE = ("reports/handoff.md", "reports/ultimo_report.md",
                   "reports/diff_sessione.md", "reports/ultima_risposta.md")
# Nomi base che contano in QUALSIASI cartella: un CLAUDE.md annidato diventa istruzioni;
# G-5 #130: un .gitattributes può nascondere file dal diff (`-diff`, `linguist-generated`).
NOMI_MACCHINA_BOT = ("CLAUDE.md", "CLAUDE.local.md", ".gitattributes")
# R-159-2: il repo è pubblico e la review anche. Un testo con forme di credenziali non si
# pubblica (prompt injection che fa leggere al bot il proprio ambiente).
_SEGRETO = re.compile(r"sk-ant-|gh[pousr]_[A-Za-z0-9]|github_pat_|-----BEGIN")

# R-158-2: la riga del verdetto è una riga che INIZIA con "VERIFICA ESTERNA" (un preambolo
# che la cita a metà frase non conta); tutte le righe così devono dire la stessa cosa.
# V-2 seconda verifica #130 + R-161-1: ogni riga che inizia con "VERIFICA ESTERNA" deve
# essere ESATTAMENTE nel formato del protocollo ("VERIFICA ESTERNA #N — ESITO", markdown a
# parte). Una lista di negazioni non finisce mai ("NON-APPROVATO", "NON È APPROVATO",
# "NEGATO / APPROVATO", "APPROVATO (ma io lo boccerei)"): fuori formato = COMMENT.
_RIGA_TITOLO = re.compile(r"^\W*VERIFICA ESTERNA\b[^\n]*$", re.M | re.I)
# Fix bot #329 (3 nov, verdetto su 7957a15 letto «ambiguo»): «- Verifica esterna su
# 3b92254: V-1, …» cita una verifica PASSATA per SHA, non è un titolo. Si esenta SOLO quella
# forma («verifica esterna [precedente] su <sha>: V-1, V-3 (BASSE); …»): ogni altra riga
# che comincia con «verifica esterna» resta
# un titolo e dev'essere canonica (review #671-M2: «**Verifica esterna**: BOCCIATO»,
# «Verifica esterna, esito: …», «Verifica esterna boccia la PR» restano NO).
# Review #672-M2 (R-672-1): lista BIANCA della coda, non una lista nera di parole di
# esito (che non finisce mai, vedi sopra): dopo «su <sha>:» solo id di finding, «e», «,»,
# «;» e gravità BASSE/COSMETICHE tra parentesi. «: KO», «: FAILED», «: V-1 (ALTA)» restano
# titoli fuori formato (NO).
_CITAZIONE_VERIFICA_PASSATA = re.compile(
    # R-673-1/2-M2: davanti solo segni di elenco (un'emoji «❌» resta un titolo); la coda
    # finisce con «(?:\.\s*)?$» (niente due \s* di fila: rallentamento quadratico).
    r"^[ \t>*_•-]*verifica esterna\s+(?:precedente\s+)?su\s+[0-9a-f]{7,40}\s*[:—–-]\s*"
    r"(?:(?:[VRF]-\d+|e|,|;|\((?:BASS[AE]|COSMETIC(?:A|HE))\))\s*)+(?:\.\s*)?$", re.I)
# Falso rosso #479 su 032a780e (15-12): nei CLAIM VERIFICATI il bot cita i finding di verifiche
# passate per numero di PR, «- Verifica esterna #478 V-1 (taglio …): VERO dalla lettura».
# Non è un titolo. Lista BIANCA (review #986-BOT, R-986BOT-1, come R-672-1): si esenta SOLO
# la riga che, dopo i segni d'elenco, dice «verifica esterna #<N>» (o «PR #N», o «su <sha>»),
# un id di finding, una parentesi facoltativa e poi «: VERO», «: FALSO» o «: PARZIALE», cioè
# il formato dei CLAIM del protocollo («ciascuno VERO/FALSO + prova»). Ogni altra forma
# («…: KO», «… boccia la PR», «…: FAILED») resta un titolo e dev'essere canonica.
# Guardia in testa, su TUTTA la riga (R-988BOT-1, R-989BOT-1, R-990BOT-1): niente parole di
# esito (approvat-, bocciat-, respint-, negat-), niente «\r» seguito da testo e niente tag HTML
# («<br>», «<p>», «</li>»…), cioè niente a capo che GitHub disegna e la regex non vede (un
# secondo titolo nascosto). Il «\r» finale del CRLF e «<=» restano ammessi.
# R-987BOT-1 (review #987-BOT): la parentesi e la coda accettano qualsiasi testo, quindi
# in `_decidi_verdetto` una citazione con una gravità bloccante («V-1 (ALTA): FALSO», «resta
# MEDIA») resta un titolo (NO, come R-672-1), e `merge_autonomo` dice «no» con una citazione.
_CITAZIONE_FINDING_PASSATO = re.compile(
    r"^(?![^\n]*(?:\r[^\n]|<[a-z/!?]|\b(?:approvat|bocciat|respint|negat)))"
    r"[ \t>*_•-]*verifica esterna\s+(?:(?:PR\s*)?#\d+|su\s+[0-9a-f]{7,40})\s+[VRF]-\d+"
    r"(?:\s*\([^()\n]*\))?\s*:\s*(?:VERO|FALSO|PARZIALE)\b", re.I)
_TITOLO_CANONICO = re.compile(
    r"VERIFICA ESTERNA(?:\s+(?:PR\s*)?#?\d+)?\s*[—–:-]\s*"
    r"(APPROVATO CON RISERVE|APPROVATO|BOCCIATO)\.?", re.I)
_FINDING_GRAVITA = re.compile(r"\b[A-Za-z]+-\d+\b[^\n(]*\(([^)\n]*)\)")
# Gravità bloccanti, anche in inglese o a parole (V-2 seconda verifica #130: CRITICAL,
# HIGH, blocker, importante passavano).
_GRAVI = (r"alta|media|grave|gravi|critic\w*|high|medium|severe|severa|major|blocker"
          r"|bloccant\w*|important\w*")
_PAROLA_BLOCCANTE = re.compile(r"\b(ALTA|MEDIA|HIGH|MEDIUM|CRITICAL|CRITICA|BLOCKER|BLOCCANTE)\b")
# Riga di finding nel formato del protocollo ("V-1 ...", anche F-/R-/G-) con una gravità
# bloccante scritta in minuscolo o a parole ("V-1 — grave: ...", "F-1 HIGH").
_FINDING_GRAVE_A_PAROLE = re.compile(
    # R-316-2: anche gli id alfabetici esentati da _RISERVA_REGISTRATA ("R-gate-wt-1").
    r"^\W*[VFRG]-(?:[A-Za-z0-9]+-)*\d+\b.*\b(" + _GRAVI + r")\b", re.M | re.I)
_BLOCCANTE_TECNICO = re.compile(  # R-672-2: solo termini di sistema
    r"\b(read|write|recv|send|socket|i/o|select|poll)[ \t]+bloccant[ei]\b", re.I)
# Fix bot #339 su 312cd86 (6 nov): «il testo viene letto ad alta voce» nella descrizione di
# V-1 (BASSA) era letto come gravità → failure definitivo. «ad alta voce» / «a voce alta» è
# un modo di dire, non una gravità: si toglie SOLO con «alta» minuscolo (un «ad ALTA voce»
# maiuscolo resta visto, nel dubbio blocca), solo nella regola a parole.
# R-687-1-M2: «a voce alta» vale solo a fine frase («… a voce alta priorità» resta gravità).
_ALTA_VOCE = re.compile(r"\b(?i:ad?)[ \t]+alta[ \t]+(?i:voce)\b"
                        r"|\b(?i:a)[ \t]+(?i:voce)[ \t]+alta(?=[ \t]*(?:[.,;:)!?]|$))", re.M)
# Fix bot #342 su bf4a93b (6 nov, scelta dell'operatore via M1): un verdetto che CITA una
# parola di gravità tra virgolette basse («alta», «R-xxx MEDIA …») ne parla, non la assegna.
# Nelle sole regole a parole (maiuscole e a parole) una citazione «…» breve (al massimo 80
# caratteri, una riga, chiusa) non conta; parentesi «(MEDIA)», campo strutturato e ogni
# parola fuori dalle virgolette restano visti. Citazioni annidate: si tolgono dall'interno.
# R-690-1-M2: niente \r dentro (un \r si legge come a capo). R-690-2-M2: una citazione che
# APRE la riga («V-1 — il difetto è grave» intera tra virgolette) non è esentata.
_CITAZIONE_BREVE = re.compile(r"«[^«»\r\n]{1,80}»")


_FINE_RIGA = re.compile(r"(\r\n|\r|\n)")


def _senza_citazioni_riga(riga: str) -> str:
    # R-691-1/2/3-M2: per riga (\n e \r), esente solo dopo la prima LETTERA della riga
    # (le cifre di «1. » sono un marcatore d'elenco), in tempo lineare.
    prima = re.search(r"[^\W\d_]", riga)
    if prima is None:
        return riga
    soglia = prima.start()
    for _ in range(5):  # annidamenti realistici: «… «a voce alta» …»
        nuova = _CITAZIONE_BREVE.sub(
            lambda m: "«…»" if m.start() > soglia else m.group(0), riga)
        if nuova == riga:
            break
        riga = nuova
    return riga


def _senza_citazioni_brevi(testo: str) -> str:
    pezzi = _FINE_RIGA.split(testo)
    return "".join(p if i % 2 else _senza_citazioni_riga(p) for i, p in enumerate(pezzi))


_APRE_GRAVE = re.compile(r"\s*(" + _GRAVI + r")\b", re.I)
# Bot #240: «V-1 (BASSA) — … non la considero più grave» bloccava come MEDIA. Una gravità
# a parole MINUSCOLA negata da «non» poco prima (al massimo 3 parole in mezzo) non conta
# per la regola a parole. Solo minuscolo: «non è ALTA», «NON grave», parole maiuscole e
# gravità tra parentesi restano viste come prima (nel dubbio blocca).
# Review #441: tra «non» e la gravità solo parole di una lista chiusa, senza punteggiatura
# («non la considero più grave», «non è grave»); «non mitigato: grave», «non autenticato:
# accesso critico» negano il difetto, non la gravità, e restano bloccanti.
# Fix bot #388 (cfa0156a): «Non bloccante: …» a inizio frase (V-1 BASSA) bloccava come MEDIA.
# Vale anche «Non» con la sola iniziale maiuscola; «NON» tutto maiuscolo resta bloccante.
_GRAVITA_NEGATA = re.compile(
    r"\b[Nn]on\s+(?:(?:è|era|sono|sia|più|la|lo|li|le|si|considero|ritengo|così|molto"
    r"|affatto|particolarmente|troppo|davvero|tanto|stato|stata)\s+){0,3}"
    r"(?:" + _GRAVI + r")\b")


# Fix bot #411 (e6d30207) e #394 (73dbff1b): la gravità di un finding è la sua ETICHETTA.
# «V-1 (BASSA) — … (assert "riserve ALTA/MEDIA" not in f)» e «V-1 (BASSA) — … i termini
# gravi del bot» erano letti come MEDIA: parole del CORPO, non gravità. Una riga che APRE
# con «V-n (BASSA)» o «V-n (COSMETICA)» (segni d'elenco e grassetto ammessi davanti) è un
# finding minore SOLO se il campo strutturato dà a quell'id la stessa gravità. Nel suo
# corpo la regola a parole minuscole non vale più; restano bloccanti (fail-closed):
#   - una seconda etichetta in testa al corpo («V-1 (BASSA) — grave: …», «— Media —»);
#   - una parentesi che apre con una gravità («(media)», anche dentro una citazione);
#   - le parole di gravità MAIUSCOLE fuori dalle citazioni (il PROMPT del bot le riserva
#     alla gravità di un finding reale), anche GRAVE, SEVERE, MAJOR;
#   - «gravità media», «severity: high», «alta priorità» e un id con gravità («V-2 — media»),
#     in tutta la sezione FINDING;
#   - un secondo finding sulla stessa riga («… V-2: il difetto è grave»): da lì in poi si
#     legge come una riga a sé, con le regole di prima.
# Ogni altra riga (etichetta mancante o diversa dal campo, «(BASSA, x)», id F-/G-/R-)
# resta letta con tutte le regole di prima.
_ETICHETTA_MINORE = re.compile(
    # R-888-2: un solo quantificatore davanti all'id (due di fila erano quadratici).
    r"^[ \t>*_•#\d.)-]*(?P<id>V-\d+)\b\**[ \t]*\([ \t]*(?P<g>BASSA|COSMETICA)[ \t]*\)\**",
    re.I)
# Nel corpo di un finding minore sono citazioni anche "…", “…” e `…` (una riga, al
# massimo 80 caratteri, come «…»): ne parlano, non assegnano una gravità.
# Le coppie si fanno una dopo l'altra, senza tetto: una citazione oltre gli 80 caratteri
# resta intera e non sposta le coppie dopo (R-890-1 sulla via stretta).
_CITAZIONE_CORPO = re.compile(r"«[^«»\r\n]+»|\"[^\"\r\n]+\"|“[^“”\r\n]+”|`[^`\r\n]+`")
# R-894-1/2/3 (review #894-BOT, V-1 verifica esterna #424): le virgolette dritte e i
# backtick sono simmetrici e le coppie si indovinano. Nel dubbio non citano: sulla riga
# INTERA del finding (non pezzo per pezzo) devono essere in numero pari, senza una coppia
# vuota o di fila («""», «``»), senza la barra davanti e non dentro un tag o link «<…>»;
# una dritta in più deve stare attaccata al testo che cita («il carattere " resta MEDIA:
# vedi "f"» non cita niente fra le due prime). Le «…» e le “…” citano sempre.
_DUBBIO_DRITTE = re.compile(r'""|\\"|<[^<>\r\n]*"')
_DUBBIO_BACKTICK = re.compile(r"``|\\`|<[^<>\r\n]*`")
# Una dritta apre solo attaccata al testo dopo e chiude solo attaccata a quello prima.
_CITAZIONI_SENZA_DUBBI = re.compile(
    r"«[^«»\r\n]+»|“[^“”\r\n]+”|(?<![\w\"])\"(?=[^\s\"])[^\"\r\n]*(?<=[^\s\"])\"(?![\w\"])"
    r"|`[^`\r\n]+`")


def _citazioni_ammesse(riga: str) -> "re.Pattern[str] | None":
    """Le citazioni larghe che valgono su questa riga; None se una dritta o un backtick è
    in dubbio: allora il corpo si legge come su main (solo le «…» brevi, R-894-1/2/3)."""
    if (riga.count('"') % 2 or riga.count("`") % 2 or _DUBBIO_DRITTE.search(riga)
            or _DUBBIO_BACKTICK.search(riga)):
        return None
    return _CITAZIONI_SENZA_DUBBI
_VIRGOLETTE = "«»“”\"`'"
_SECONDA_ETICHETTA = re.compile(
    r"^[^\w" + _VIRGOLETTE + r"(\[\r\n]{0,20}(?:" + _GRAVI + r")\b[\s*_]*"
    r"(?:[^\w\s" + _VIRGOLETTE + r"]|$)", re.I)
_PARENTESI_GRAVE = re.compile(r"\([\s*_" + _VIRGOLETTE + r"]*(?:" + _GRAVI + r")\b", re.I)
_GRAVI_MAIUSCOLE = re.compile(
    r"\b(?:ALTA|MEDIA|GRAVE|GRAVI|CRITIC[A-ZÀ-Ý]*|HIGH|MEDIUM|SEVERE|SEVERA|MAJOR|BLOCKER"
    r"|BLOCCANT[A-Z]*|IMPORTANT[A-Z]*)(?![^\W\d_])")
_NOME_GRAVITA = r"(?:gravit[àa]|severit[àa]|severity|priorit[àa]|priority)"
_GRAVITA_DICHIARATA = re.compile(
    r"\b" + _NOME_GRAVITA + r"\W{0,4}(?:(?:è|e|is|=)\W{1,3})?(?:" + _GRAVI + r")\b"
    r"|\b(?:" + _GRAVI + r")[ \t]+" + _NOME_GRAVITA + r"\b", re.I)
_ID_CON_GRAVITA = re.compile(
    r"\b[VFG]-\d+\b[\s*_]*(?:[—–:=-][\s*_]*|è[ \t]+)?(?:" + _GRAVI + r")\b", re.I)
# R-888-1: un id seguito da un separatore (—, –, :, -, «,» o «è») apre un altro finding; si
# cerca sul testo GREZZO, anche dentro "…", “…” e `…` (lezione #690), non dentro le «…»
# brevi, già esenti su main. Con altri segni («V-2 → grave», «V-2; grave», «V-2 e grave»)
# il resto resta nel corpo del finding minore (residuo dichiarato, #889-BOT).
_INTESTAZIONE_ANNIDATA = re.compile(
    r"\b[VFG]-\d+\b\**[ \t]*(?:\([^()\r\n]*\)\**[ \t]*)?(?:[—–:,-]|è\b)", re.I)


def _senza_citazioni_corpo(corpo: str, regex: "re.Pattern[str] | None") -> str:
    """Il corpo senza le citazioni larghe di al massimo 80 caratteri (`regex` da
    `_citazioni_ammesse`, mai None qui)."""
    for _ in range(5):  # annidamenti realistici: "… «x» …"
        nuovo = regex.sub(lambda c: "«…»" if len(c.group(0)) <= 82 else c.group(0), corpo)
        if nuovo == corpo:
            break
        corpo = nuovo
    return corpo


def _maschera_citazioni_brevi(testo: str) -> str:
    """Le citazioni brevi «…» coperte da «……», stessa lunghezza (le posizioni restano)."""
    for _ in range(5):
        nuovo = _CITAZIONE_BREVE.sub(lambda c: "«" + "…" * (len(c.group(0)) - 2) + "»", testo)
        if nuovo == testo:
            break
        testo = nuovo
    return testo


def _id_minori(finding: list) -> dict[str, str]:
    """Id del campo strutturato con gravità BASSA o COSMETICA (tutte le voci dell'id
    uguali). Un id con anche una voce ALTA/MEDIA non c'è: blocca già il campo."""
    viste: dict[str, set[str]] = {}
    for f in finding:
        if isinstance(f, dict):
            chiave = _senza_invisibili(str(f.get("id", ""))).strip().upper()
            viste.setdefault(chiave, set()).add(str(f.get("gravita", "")))
    return {k: next(iter(g)) for k, g in viste.items()
            if k and len(g) == 1 and g <= {"BASSA", "COSMETICA"}}


def _vista_riga(riga: str, minori: dict[str, str], trovate: set[str]) -> tuple[str, str]:
    """(riga per la regola a parole, riga per le maiuscole). Riga di un finding minore:
    la regola a parole vede solo l'etichetta, le maiuscole etichetta e corpo senza
    citazioni; ogni altro finding sulla riga («… V-2: …») si rilegge come una riga a sé,
    sul testo grezzo e con le regole di prima (R-888-1)."""
    m = _ETICHETTA_MINORE.match(riga)
    if m is None or minori.get(m.group("id").upper()) != m.group("g").upper():
        return riga, _senza_citazioni_riga(riga)
    if _PARENTESI_GRAVE.search(riga, m.end()):
        trovate.add("MEDIA")
    # Un passaggio solo sulla riga (tempo lineare anche con molti id annidati). Gli id
    # dentro una citazione breve «…» non aprono un finding: le regole di prima la esentano
    # già (#342, residuo dichiarato R-691-4); dentro "…", “…” e `…` invece sì.
    grezzo = riga[m.end():]
    ammesse = _citazioni_ammesse(grezzo)  # R-894-3: deciso sulla riga intera
    tagli = [a.start() for a in _INTESTAZIONE_ANNIDATA.finditer(_maschera_citazioni_brevi(grezzo))]
    pezzi = [grezzo[i:j] for i, j in zip([0, *tagli], [*tagli, len(grezzo)])]
    # R-889-1: un finding annidato che comincia DENTRO una citazione "…", “…” o `…` della
    # riga non è mai minore: tagliarla accoppierebbe la sua chiusura con la citazione dopo.
    # R-895-1: le coppie si guardano con TUTTE e due le regole (quella semplice e quella
    # della pulizia, che accoppia le dritte «attaccate»): ognuna dà span che non si
    # sovrappongono, e basta stare dentro uno span di una delle due.
    elenchi = [[(c.start(), c.end()) for c in r.finditer(grezzo)]
               for r in (_CITAZIONE_CORPO, ammesse) if r is not None]
    inizi = [[a for a, _ in el] for el in elenchi]

    def _in_citazione(pos: int) -> bool:
        for el, ii in zip(elenchi, inizi):
            j = bisect.bisect_right(ii, pos) - 1
            if j >= 0 and el[j][0] < pos < el[j][1]:
                return True
        return False

    parole: list[str] = []
    maiuscole: list[str] = []
    for k, pezzo in enumerate(pezzi):
        e = m if k == 0 else _ETICHETTA_MINORE.match(pezzo)
        if k and e is not None and _in_citazione(tagli[k - 1]):
            e = None
        if e is None or minori.get(e.group("id").upper()) != e.group("g").upper():
            parole.append(pezzo)  # finding annidato senza etichetta minore: regole di prima
            maiuscole.append(_senza_citazioni_riga(pezzo))
            continue
        dopo = pezzo if k == 0 else pezzo[e.end():]
        if ammesse is None:  # dubbio sulla riga: come su main (l'etichetta non ha «»)
            corpo = _senza_citazioni_riga(e.group(0) + dopo)[len(e.group(0)):]
        else:
            corpo = _senza_citazioni_corpo(dopo, ammesse)
        if _SECONDA_ETICHETTA.match(dopo) or _GRAVI_MAIUSCOLE.search(corpo):
            trovate.add("MEDIA")
        parole.append(e.group(0))
        maiuscole.append(e.group(0) + corpo)
    return "\n".join(parole), "\n".join(maiuscole)


def _viste_per_riga(testo: str, minori: dict[str, str]) -> tuple[str, str, set[str]]:
    """(testo per la regola a parole, testo per le maiuscole, gravità già trovate nei
    corpi dei finding minori). Le righe che non sono finding minori restano come prima."""
    pezzi = _FINE_RIGA.split(testo)
    parole: list[str] = []
    maiuscole: list[str] = []
    trovate: set[str] = set()
    for i, riga in enumerate(pezzi):
        if i % 2:
            parole.append(riga)
            maiuscole.append(riga)
            continue
        p, mm = _vista_riga(riga, minori, trovate)
        parole.append(p)
        maiuscole.append(mm)
    return "".join(parole), "".join(maiuscole), trovate


def solo_reports(files: list[str]) -> bool:
    """True se OGNI path (compresi i vecchi nomi dei rename) è un log di sessione della
    lista bianca LOG_DI_SESSIONE (G-4 #130). Tutto il resto passa dal bot."""
    if not files or len(files) >= MAX_FILE_API:
        return False
    return all(f in LOG_DI_SESSIONE for f in files)


def stato_elenco(files: list[str]) -> str:
    """R-163-1: "ok" se l'elenco dei file è verificabile, "vuoto" (API illeggibile: si può
    rilanciare) o "troncato" (oltre il limite dell'API: un rilancio non cambia nulla).
    R-164-3: il conto include i vecchi nomi dei rename, quindi "troncato" può scattare
    poco prima dei 3000 file reali: errore dal lato prudente (NO, mai un sì)."""
    if not files:
        return "vuoto"
    if len(files) >= MAX_FILE_API:
        return "troncato"
    return "ok"


def tocca_macchina_bot(files: list[str]) -> bool:
    """True se un path (anche vecchio nome di un rename) cade in MACCHINA_BOT. Elenco
    vuoto o troncato dall'API = non verificabile = sì (prudenza)."""
    if not files or len(files) >= MAX_FILE_API:
        return True
    # Audit 11 nov B2: confronto senza maiuscole (come modules/gate/gate.py): sul disco del
    # Mac, case-insensitive, `.Claude/hooks/x.sh` È .claude/hooks/x.sh.
    nomi = {n.casefold() for n in NOMI_MACCHINA_BOT}
    voci = [v.casefold() for v in MACCHINA_BOT]
    for f in (str(x).casefold() for x in files):
        if f.rsplit("/", 1)[-1] in nomi:
            return True
        for voce in voci:
            if (f.startswith(voce) if voce.endswith("/") else f == voce):
                return True
    return False


def _dopo_finding(testo: str) -> str:
    """Testo da "FINDING:" in poi (FINDING, NON VERIFICATO, RACCOMANDAZIONE): le citazioni
    di verifiche passate in Metodo/CLAIM non contano. Senza la sezione: tutto il testo."""
    m = re.search(r"^\W*FINDING:", testo, re.M)
    return testo[m.end():] if m else testo


# R-161-1 (PR #149, due falsi NO): una riserva GIÀ registrata nel repo, citata col suo id
# di revisione e la gravità tra parentesi ("R-203-1 (ALTA, preesistente)"), non è un
# finding di questa PR. Si toglie SOLO la parentesi della citazione e l'id resta (#205
# B-1: con l'id le regex delle righe di finding vedono ancora il resto della riga);
# niente parentesi annidate (#205 B-2: "R-1-1 (x, V-2 (ALTA))" resta intera e blocca).
# B1 (falso rosso su #193): anche gli id con parti alfabetiche ("R-gate-worktree-1 (ALTA,
# preesistente)"), purché inizino con R- e finiscano con -<cifre>; "R-7" resta fuori.
# R-316-3: un primo segmento V/F/G ("R-V-1 (ALTA)") e' un finding travestito, non conta.
_RISERVA_REGISTRATA = re.compile(
    r"\b(R-(?![VFGvfg]-)[A-Za-z0-9]+(?:-[A-Za-z0-9]+)*-\d+)\b\s*\([^()\n]*\)")
# B1 (falso rosso su #196: "il fix chiude il fail-open ALTA documentato" nella
# RACCOMANDAZIONE): dopo NON VERIFICATO/RACCOMANDAZIONE una parola maiuscola nuda nella
# prosa non è un finding. Lì contano solo le forme da finding (id + gravità tra parentesi,
# righe V-/F-/R-/G-); dentro FINDING resta tutto come prima (nel dubbio blocca).
# R-316-1: solo un'INTESTAZIONE ("NON VERIFICATO:", "**RACCOMANDAZIONE**:"), non un punto
# elenco che comincia con quelle parole; e niente taglio se dopo ricompare un FINDING.
_CODA_NON_FINDING = re.compile(r"^[*_#> ]*(?:NON VERIFICATO|RACCOMANDAZIONE)[*_ ]*:", re.M)


# Falso rosso #464 (fd716857, 11-12): il bot chiude la lista con «Nessun finding ALTA o
# MEDIA.» e quelle due parole maiuscole venivano lette come gravità (check failure con
# solo BASSE e COSMETICHE). Si toglie SOLO una riga che è per intero quella frase:
# - davanti: segni d'elenco, grassetto e un numero d'elenco di cifre ASCII col suo punto o
#   parentesi («1.», «2)»; non «1 » né «١.») (bot #469 V-1, R-979BOT-1);
# - «Nessun»/«Nessuna», poi «finding»/«riserva»/«riserve» e «di gravità», facoltativi;
# - una o due gravità ALTA/MEDIA unite da «/», «o», «e», «né» (non la virgola: «ALTA,
#   MEDIA» si può leggere «non ALTA, ma MEDIA»);
# - dopo: «rilevato/trovato/emerso» (anche al femminile e al plurale) e «in questa PR»,
#   facoltativi, poi il punto finale facoltativo.
# Tra le parole valgono anche lo spazio unificatore (U+00A0) e quello stretto (U+202F),
# che non sono invisibili per `_invisibile`, anche in testa alla riga; il grassetto può
# chiudersi subito dopo il numero d'elenco («**1.** Nessun…», «1. **Nessun…**»)
# (R-984BOT-1).
# Ogni pezzo facoltativo in mezzo comincia con uno spazio e una parola fissa; il numero
# d'elenco finisce con «.» o «)» e il punto finale è obbligatorio dentro il suo gruppo (bot
# #476 V-1): così la ricerca resta lineare (R-956BOT-1: «[ \t]*\.?[ \t*_]*» senza punto
# era quadratica). Qualsiasi altra cosa sulla riga («…, ma V-5 è MEDIA»,
# «tranne V-2») la lascia intera e letta con le regole di prima (nel dubbio blocca).
# «NESSUN» tutto maiuscolo resta bloccante, come «NON» in _GRAVITA_NEGATA.
_SP = "[ \t\u00a0\u202f]"
_RIGA_NESSUN_GRAVE = re.compile(
    rf"^[ \t\u00a0\u202f>*_•-]*(?:[0-9]{{1,3}}[.)][ \t\u00a0\u202f*_]*)?[Nn]essun[ao]?"
    rf"(?:{_SP}+(?:finding|riserva|riserve))?(?:{_SP}+di{_SP}+gravit[àa])?{_SP}+"
    rf"(?:ALTA|MEDIA)(?:{_SP}*(?:/|o|e|né){_SP}*(?:ALTA|MEDIA))?"
    rf"(?:{_SP}+(?:rilevat|trovat|emers)[oaie])?(?:{_SP}+in{_SP}+questa{_SP}+PR)?"
    rf"(?:{_SP}*\.)?[ \t\u00a0\u202f*_]*\r?$",
    re.M)


def _gravita_nel_testo(testo: str, minori: dict[str, str] | None = None) -> set[str]:
    """Gravità citate nel testo libero: "V-1 (media)", "F-2 (MEDIA-BASSA)" e ogni parola
    ALTA/MEDIA maiuscola dopo FINDING ("V-1 — MEDIA — x"). Le citazioni di riserve già
    registrate ("R-203-1 (ALTA, ...)") non contano (R-161-1). `minori` = `_id_minori()`
    del campo strutturato: nelle righe «V-n (BASSA|COSMETICA)» che concordano col campo
    decide l'etichetta (fix bot #411/#394, vedi `_ETICHETTA_MINORE`)."""
    minori = minori or {}
    testo = _RIGA_NESSUN_GRAVE.sub("", testo)
    sezione = _RISERVA_REGISTRATA.sub(r"\1", _dopo_finding(testo))
    # Senza sezione FINDING non si sa dove finiscono i finding: tutto il testo conta.
    coda = _CODA_NON_FINDING.search(sezione) if re.search(r"^\W*FINDING:", testo, re.M) else None
    if coda and re.search(r"^\W*FINDING", sezione[coda.start():], re.M):
        coda = None
    finding = sezione[:coda.start()] if coda else sezione
    parole_finding, vista, trovate = _viste_per_riga(finding, minori)
    # HIGH, CRITICAL, BLOCKER... contano come MEDIA (bloccanti) anche se fuori vocabolario.
    trovate |= {p if p in GRAVITA_BLOCCANTI else "MEDIA" for p in _PAROLA_BLOCCANTE.findall(vista)}
    if _GRAVITA_DICHIARATA.search(vista) or _ID_CON_GRAVITA.search(vista):
        trovate.add("MEDIA")
    # V-1 bot #424 su 56ef6481: l'etichetta decide solo nella sezione FINDING; la coda
    # (NON VERIFICATO, RACCOMANDAZIONE) si legge con le regole di prima, come su main
    # («RACCOMANDAZIONE: V-1 (BASSA) — grave: bypass» resta un NO).
    # R-442-1: «non è la più grave» nega il primato, non la gravità: non si toglie
    pulita = _GRAVITA_NEGATA.sub(
        lambda m: m.group(0) if re.search(r"\b(?:la|lo|le|li)\s+più\b", m.group(0)) else "",
        parole_finding + sezione[len(finding):])
    # Fix bot #336 (5 nov): «Microfono.blocchi fa una read bloccante» era letto come
    # MEDIA. «bloccante» detto di una primitiva di sistema (read, write, socket, I/O…) è il
    # termine tecnico, non una gravità; ogni altro uso a parole resta bloccante.
    if _FINDING_GRAVE_A_PAROLE.search(_ALTA_VOCE.sub("voce", _BLOCCANTE_TECNICO.sub(
            r"\1", _senza_citazioni_brevi(pulita)))):
        trovate.add("MEDIA")
    # R-159-3: tra parentesi conta la gravità che APRE la parentesi ("(alta)", "(MEDIA-BASSA)"),
    # non una parola qualsiasi ("(test saltati)", "(in media 3 ms)", "(parte multimediale)").
    for gruppo in _FINDING_GRAVITA.findall(sezione):
        m = re.match(r"\s*(ALTA|MEDIA|BASSA|COSMETICA)\b", gruppo, re.I)
        if m:
            trovate.add(m.group(1).upper())
        elif _APRE_GRAVE.match(gruppo):
            trovate.add("MEDIA")
    return trovate


# R-569-2: caratteri che si vedono vuoti ma non sono Cf (stessi intervalli di
# modules/gate/gate.py `_INVISIBILI_NON_CF`: questo script gira da solo nel workflow).
_INVISIBILI_NON_CF: tuple[tuple[int, int], ...] = (
    (0x034F, 0x034F), (0x115F, 0x1160), (0x17B4, 0x17B5), (0x180B, 0x180F),
    (0x2800, 0x2800), (0x3164, 0x3164), (0xFE00, 0xFE0F), (0xFFA0, 0xFFA0),
    (0xE0100, 0xE01EF),
)
# R-569-1: override e isolamento bidi riordinano quello che l'operatore legge rispetto
# a quello che le regex vedono («(\u202eATLA\u202c)» si legge «(ALTA)»): restano un NO.
_BIDI = frozenset(range(0x202A, 0x202F)) | frozenset(range(0x2066, 0x206A))


# V-2 bot #305: come nel gate (gate.py `_CATEGORIE_INVISIBILI`) anche non assegnati,
# uso privato, surrogati e separatori di riga/paragrafo; dei controlli Cc restano fuori
# solo a capo, ritorno e tab, che servono alle regex sulle righe.
_CATEGORIE_INVISIBILI = frozenset({"Cf", "Cn", "Co", "Cs", "Zl", "Zp"})


def _invisibile(c: str) -> bool:
    o = ord(c)
    categoria = unicodedata.category(c)
    return (categoria in _CATEGORIE_INVISIBILI or (categoria == "Cc" and c not in "\n\r\t")
            or any(a <= o <= b for a, b in _INVISIBILI_NON_CF))


def _senza_invisibili(testo: str) -> str:
    """V-2 seconda verifica #130: "ME\u200bDIA" sfuggiva a ogni regex. I caratteri
    invisibili (`_invisibile`) si tolgono prima di decidere. Bot #297: bocciare ogni Cf
    faceva fallire anche il bot che citava un caso di prova con U+200B."""
    return "".join(c for c in testo if not _invisibile(c))


# Parole di gravità SENZA confini di parola: servono solo vicino a un invisibile tolto.
_GRAVITA_NUDA = re.compile(_GRAVI, re.I)


def _invisibili_su_gravita(testo: str) -> bool:
    """V-1 bot #305 e review #571: togliere un invisibile può incollare la gravità alla
    parola vicina («BASSA<U+200B>MEDIA», «ALTA<U+2800>x») e nessuna lettura fissa copre
    tutte le combinazioni. Se un invisibile tolto tocca o spezza una parola di gravità
    (anche dentro un'altra parola), il verdetto è ambiguo: nel dubbio NO."""
    pulito: list[str] = []
    tagli: list[int] = []  # posizioni nel testo pulito dove è stato tolto un invisibile
    for c in testo:
        if _invisibile(c):
            tagli.append(len(pulito))
        else:
            pulito.append(c)
    if not tagli:
        return False
    for m in _GRAVITA_NUDA.finditer("".join(pulito)):
        i = bisect.bisect_left(tagli, m.start())
        if i < len(tagli) and tagli[i] <= m.end():
            return True
    return False


def _mostra_invisibili(testo: str) -> str:
    """Nella review pubblica ogni carattere invisibile diventa «<U+XXXX>»: niente testo
    nascosto o riordinato davanti all'operatore."""
    return "".join(f"<U+{ord(c):04X}>" if _invisibile(c) else c for c in testo)


def con_storico(evento: str, motivo: str, precedenti: list[str] | None) -> tuple[str, str]:
    """G-2 verifica chat #130: un NO sullo stesso SHA resta NO. `precedenti` sono le
    conclusioni dei check `verifica-bot` già pubblicati dall'App su quello SHA (None =
    storico illeggibile: niente sì alla cieca)."""
    # R-163-1: anche il sì sulla macchina del bot (OPERATORE) cede a un NO precedente.
    if evento not in ("APPROVE", "OPERATORE"):
        return evento, motivo
    if precedenti is None:
        return "RIPROVA", "storico del check verifica-bot non leggibile: niente sì alla cieca"
    if "failure" in precedenti:
        return "COMMENT", ("su questo SHA il bot ha già detto NO: un rilancio non ritira il"
                           " verdetto (G-2), serve un commit nuovo")
    return evento, motivo


def contiene_segreti(verdetto: object) -> bool:
    """V-2 #130: forme di credenziali in QUALSIASI campo del verdetto (testo, id e
    descrizioni dei finding finiscono tutti nella review pubblica)."""
    try:
        grezzo = json.dumps(verdetto, ensure_ascii=False)
        # Anche con gli invisibili tolti: "gh\u200bp_..." non deve passare. V-1 bot #305:
        # anche stringa per stringa, perché json.dumps scrive i controlli come «\u001b»;
        # review #573: in una lista e non in un dict ricostruito, dove due chiavi ripulite
        # si fonderebbero. R-574-1: un annidamento oltre il tetto di Python non è un crash.
        # V-1 ve #309: anche senza le citazioni «<U+XXXX>» che il PROMPT chiede al bot.
        return bool(_SEGRETO.search(grezzo) or _SEGRETO.search(_senza_invisibili(grezzo))
                    or any(_SEGRETO.search(_senza_citazioni(s)) for s in _stringhe(verdetto)))
    except (TypeError, ValueError, RecursionError):
        return True


_CITAZIONE_INVISIBILE = re.compile(r"<U\+[0-9A-F]{4,6}>", re.I)


def _senza_citazioni(testo: str) -> str:
    """Testo senza invisibili veri né citazioni «<U+XXXX>»: «gh<U+200B>p_...» è una
    credenziale come «gh\u200bp_...»."""
    return _CITAZIONE_INVISIBILE.sub("", _senza_invisibili(testo))


def _stringhe(valore: object) -> list[str]:
    """Tutte le stringhe di un valore JSON, chiavi comprese."""
    if isinstance(valore, str):
        return [valore]
    if isinstance(valore, list):
        return [s for v in valore for s in _stringhe(v)]
    if isinstance(valore, dict):
        return [s for k, v in valore.items() for s in _stringhe(k) + _stringhe(v)]
    return []


def decidi(verdetto: dict | None, head_analizzata: str, head_attuale: str,
           doc_only: bool = False, macchina_bot: bool | None = False,
           elenco: str = "ok") -> tuple[str, str]:
    """Ritorna (evento, motivo). evento ∈ CONCLUSIONE (vedi docstring del modulo).
    macchina_bot None = informazione mancante; elenco = stato_elenco() dei file della PR.
    R-163-1: "non verificabile" (elenco, macchina_bot mancante) non è mai neutral, e la
    macchina del bot trasforma in OPERATORE solo un APPROVE."""
    if not head_analizzata or not head_attuale:
        return "RIPROVA", "head della PR non verificabile"
    # R-164-1: un NO definitivo (troncato) solo sullo SHA ancora in testa alla PR.
    if head_analizzata != head_attuale:
        return "RIPROVA", (f"head cambiata durante la verifica ({head_analizzata[:12]} → "
                           f"{head_attuale[:12]}): serve una nuova verifica")
    if elenco == "troncato":
        return "COMMENT", (f"elenco dei file troncato dall'API (≥{MAX_FILE_API}): PR non"
                           " verificabile, va spezzata")
    if elenco != "ok":
        return "RIPROVA", "elenco dei file della PR non leggibile: serve una nuova verifica"
    if macchina_bot is None:
        return "RIPROVA", "non si sa se la PR tocca la macchina del bot: serve una nuova verifica"
    evento, motivo = _decidi_verdetto(verdetto, head_analizzata, head_attuale, doc_only)
    if macchina_bot and evento == "APPROVE":
        return "OPERATORE", ("la PR tocca la macchina del bot (workflow, decisione, protocollo):"
                             f" il merge lo decide l'operatore ({motivo})")
    return evento, motivo


def _decidi_verdetto(verdetto: dict | None, head_analizzata: str, head_attuale: str,
                     doc_only: bool) -> tuple[str, str]:
    """Il giudizio sul verdetto, senza la macchina del bot."""
    if not head_analizzata or not head_attuale:
        return "RIPROVA", "head della PR non verificabile"
    if head_analizzata != head_attuale:
        return "RIPROVA", (f"head cambiata durante la verifica ({head_analizzata[:12]} → "
                           f"{head_attuale[:12]}): serve una nuova verifica")
    if doc_only:
        return "APPROVE", "solo log di sessione: approvata senza verifica LLM (dosaggio)"
    if not isinstance(verdetto, dict):
        return "RIPROVA", "verifica non eseguita o verdetto illeggibile"
    # R-196-1: un verdetto dato senza aver letto diff e CI (Bash/gh rotti, terza prova #142)
    # non è un giudizio: né sì né NO definitivo. Campo assente o non True = alla cieca.
    if verdetto.get("strumenti_ok") is not True:
        return "RIPROVA", ("il bot non ha potuto leggere diff e CI della PR (strumenti non"
                           " disponibili): verifica non conclusa, nessun giudizio alla cieca")
    esito = verdetto.get("verdetto")
    testo = verdetto.get("testo")
    finding = verdetto.get("finding")
    if esito not in VERDETTI or not isinstance(testo, str) or not testo.strip() \
            or not isinstance(finding, list):
        return "COMMENT", "verdetto strutturato incompleto"
    if contiene_segreti(verdetto):
        return "COMMENT", "il verdetto contiene forme di credenziali: non pubblicato"
    if any(ord(c) in _BIDI for c in testo):
        return "COMMENT", "controlli bidi nel testo: verdetto ambiguo"
    if _invisibili_su_gravita(testo):
        return "COMMENT", "caratteri invisibili attaccati a una gravità: verdetto ambiguo"
    # V-2 bot #305: togliere un invisibile può togliere anche un confine di parola fuori
    # dalle gravità («V-1<U+200B>x (alta)» → «V-1x (alta)»): le gravità si cercano anche
    # sul testo così com'è.
    grezzo = testo
    testo = _senza_invisibili(testo)
    righe = []
    for riga in _RIGA_TITOLO.findall(testo):
        if _CITAZIONE_VERIFICA_PASSATA.match(riga) or (
                _CITAZIONE_FINDING_PASSATO.match(riga)
                and not _gravita_nel_testo("FINDING:\n" + riga) & set(GRAVITA_BLOCCANTI)):
            continue  # fix bot #329 e #479: citazione di una verifica passata (R-987BOT-1)
        m = _TITOLO_CANONICO.fullmatch(riga.strip().strip("*_>`# ").strip())
        if not m:
            return "COMMENT", "riga del verdetto fuori dal formato del protocollo: verdetto ambiguo"
        righe.append(m.group(1).upper())
    if not righe or any(r != esito for r in righe):
        return "COMMENT", "il testo del verdetto non coincide con il campo verdetto"
    gravita_strutturate: set[str] = set()
    for f in finding:
        if not isinstance(f, dict) or f.get("gravita") not in GRAVITA:
            return "COMMENT", "finding con gravità mancante o non valida"
        gravita_strutturate.add(f["gravita"])
    if esito == "BOCCIATO":
        return "COMMENT", "verdetto BOCCIATO"
    if esito == "APPROVATO CON RISERVE" and not finding:
        return "COMMENT", "APPROVATO CON RISERVE senza finding elencati: verdetto incoerente"
    minori = _id_minori(finding)
    bloccanti = (gravita_strutturate | _gravita_nel_testo(testo, minori)
                 | _gravita_nel_testo(grezzo, minori)) & set(GRAVITA_BLOCCANTI)
    if bloccanti:
        return "COMMENT", ("finding " + "/".join(sorted(bloccanti))
                           + ": da aggiustare (con test) prima del merge")
    return "APPROVE", f"verdetto {esito} senza finding ALTA/MEDIA"


ETICHETTE = {"APPROVE": "APPROVATA (check verifica-bot: success)",
             "COMMENT": "NON approvata (check verifica-bot: failure, definitivo su questo SHA)",
             "RIPROVA": "verifica NON conclusa (check verifica-bot: cancelled, si può rilanciare)",
             "OPERATORE": "sì del bot sulla macchina del bot: decide l'operatore"
                          " (check verifica-bot: neutral)"}
# Coda notte voce 7a (roadmap R3): la regola di merge autonomo di CLAUDE.md §10 nel codice.
# Il success vale anche per APPROVATO CON RISERVE con note BASSE o COSMETICHE, ma l'agente
# mergia da solo SOLO un APPROVATO senza nessun finding o una PR di soli log di sessione.
# Questo è il TITOLO del check in quei soli casi: lo scrive lo script, mai il modello (il
# testo del verdetto sta nel summary), e `scripts/gasmerge.sh --auto` vuole esattamente lui.
# Solo ASCII, così il confronto in bash non dipende dalla codifica del terminale.
TITOLO_MERGE_AUTONOMO = "APPROVATA (check verifica-bot: success), merge autonomo consentito"
# Un'etichetta di finding (V-1, F-2, G-3, B-4) nella sezione FINDING del testo, con un
# trattino qualsiasi, anche Unicode (‐ ‑ ‒ – — ― − ﹘ ﹣ －), o senza (V1) — R-922CN-1. Spazi di
# qualsiasi tipo e quanti si vuole, come `\s*[-]?\s*`, ma con il secondo `\s*` solo dopo il
# trattino: due `\s*` di fila crescevano col quadrato (R-923CN-1), un tetto lasciava passare
# «V    1» o «V\n1» (R-924CN-1). Stesso linguaggio, tempo lineare.
_ETICHETTA_FINDING = re.compile(
    r"\b[VFGB]\s*(?:[-\u2010-\u2015\u2212\uFE58\uFE63\uFF0D]\s*)?\d+\b", re.I)
# Una gravità dopo FINDING (anche sotto NON VERIFICATO e RACCOMANDAZIONE): parola maiuscola, o
# tra parentesi in qualsiasi forma («- (BASSA) nota», «Nota minore (cosmetica)») — R-922CN-1.
_GRAVITA_DOPO_FINDING = re.compile(r"\b(?:ALTA|MEDIA|BASSA|COSMETICA)\b"
                                   r"|\(\s*(?i:alta|media|bassa|cosmetica)\b")
# Una riserva detta a parole, senza etichetta né gravità maiuscola (R-923CN-3).
_RISERVA_A_PAROLE = re.compile(r"\b(?:riserv[ae]|not[ae])\s+minor[ei]\b"
                               r"|\bgravit[àa][^\w\n]{0,5}(?:bassa|cosmetica|minore)\b", re.I)
# Riga che apre una sezione: solo sulla riga (`[^\w\n]*`), così la ricerca resta lineare anche
# su migliaia di righe fatte di soli segni; trova la stessa riga di `^\W*` (R-923CN-1).
_APRE_FINDING = re.compile(r"^[^\w\n]*FINDING:", re.M)
_RIAPRE_FINDING = re.compile(r"^[^\w\n]*FINDING", re.M)


def _dopo_finding_lineare(testo: str) -> str | None:
    """Come `_dopo_finding`, con la ricerca lineare: il testo da "FINDING:" in poi, None se
    la riga FINDING non c'è."""
    m = _APRE_FINDING.search(testo)
    return testo[m.end():] if m else None


def _taglio_coda(dopo: str) -> int:
    """Dove finisce la sezione FINDING nel testo `dopo` "FINDING:": all'intestazione NON
    VERIFICATO / RACCOMANDAZIONE, salvo che dopo ricompaia un FINDING (R-316-1, come
    `_gravita_nel_testo`). Senza coda: la lunghezza intera."""
    coda = _CODA_NON_FINDING.search(dopo)
    if coda and not _RIAPRE_FINDING.search(dopo, coda.start()):
        return coda.start()
    return len(dopo)


# R-991BOT-1 (review #991-BOT, decisione di M1 del 15-12, dal lato prudente): un titolo può
# nascondersi in una riga che non comincia con «VERIFICA ESTERNA», dopo un a capo che la regex
# delle righe non vede (`\r`, VT, FF, NEL, U+2028, U+2029 seguiti da testo) o dopo un tag HTML
# che va a capo, aperto o chiuso («nota<br>VERIFICA ESTERNA #N — BOCCIATO»), o un commento
# HTML. Con uno di questi nel testo GREZZO il merge lo decide l'operatore. Restano ammessi i
# segnaposto come «<file>» o «<nome>» (frequenti nei verdetti), «<U+200B>» e i tag in riga («<b>»).
_A_CAPO_NASCOSTO = re.compile(
    r"[\r\v\f\x85\u2028\u2029][^\n]|<!--"
    r"|</?(?:br|p|div|li|ul|ol|dl|dt|dd|h[1-6]|hr|pre|table|caption|thead|tbody|tfoot|tr|td|th"
    r"|blockquote|details|summary|figure|figcaption|section|article|header|footer|nav|aside"
    r"|main|address)\b", re.I)


def merge_autonomo(evento: str, verdetto: dict | None, doc_only: bool) -> bool:
    """CLAUDE.md §10 (decisione dell'operatore del 2026-10-08): True solo se il sì del bot
    (APPROVE, già passato dallo storico G-2) viene da una PR di soli log di sessione oppure
    da un verdetto APPROVATO senza nessun finding: né nel campo strutturato, né come
    gravità citata nel testo (`_gravita_nel_testo`), né come etichetta V-/F-/G-/B- nella
    sezione FINDING, né come parola di gravità o riserva a parole dopo FINDING (anche sotto
    NON VERIFICATO o RACCOMANDAZIONE). È una lista nera: ogni dubbio → False, il merge lo
    decide l'operatore (anche una gravità negata, «nessun finding ALTA»). Mai eccezioni."""
    if evento != "APPROVE":
        return False
    if doc_only:
        return True
    if not isinstance(verdetto, dict) or verdetto.get("verdetto") != "APPROVATO":
        return False
    if verdetto.get("finding") != []:
        return False
    testo = verdetto.get("testo")
    if not isinstance(testo, str):
        return False
    if _A_CAPO_NASCOSTO.search(testo):  # R-991BOT-1: sul testo grezzo, prima della pulizia
        return False
    testo = _senza_invisibili(testo)
    if _A_CAPO_NASCOSTO.search(testo):  # V-1 bot #485: un tag spezzato da un invisibile
        return False
    # R-976BOTM-1: «Nessun finding ALTA o MEDIA.» non blocca il sì (`_gravita_nel_testo` la
    # toglie), ma è una gravità negata: il merge lo decide l'operatore, dovunque sia la riga
    # (anche prima di «FINDING:», dove `_GRAVITA_DOPO_FINDING` non guarda).
    if _RIGA_NESSUN_GRAVE.search(testo) or _gravita_nel_testo(testo):
        return False
    # R-987BOT-1: una citazione di finding passati (fix #479) ha una coda libera dopo VERO o
    # FALSO («: FALSO, KO, non mergiare»): il sì resta, il merge lo decide l'operatore.
    if any(_CITAZIONE_FINDING_PASSATO.match(r) for r in _RIGA_TITOLO.findall(testo)):
        return False
    # Le etichette si cercano nella sezione FINDING così com'è (senza la riga FINDING: in tutto
    # il testo): R-925CN-1, un'etichetta dentro la parentesi di una riserva («R-12-3 (V-1)») conta.
    # Gravità e parole si cercano dopo FINDING, togliendo le riserve già registrate («R-203-1
    # (BASSA, preesistente)»), come `_gravita_nel_testo` (R-161-1, R-923CN-4). R-924CN-3: una
    # sola passata della sostituzione (preesistente e cara su «R-» ripetuto), divisa al taglio.
    dopo = _dopo_finding_lineare(testo)
    if dopo is None:
        sezione, coda = testo, _RISERVA_REGISTRATA.sub(r"\1", testo)
    else:
        taglio = _taglio_coda(dopo)
        sezione = dopo[:taglio]
        coda = (_RISERVA_REGISTRATA.sub(r"\1", sezione)
                + _RISERVA_REGISTRATA.sub(r"\1", dopo[taglio:]))
    return not (_ETICHETTA_FINDING.search(sezione) or _GRAVITA_DOPO_FINDING.search(coda)
                or _RISERVA_A_PAROLE.search(coda))


def componi_corpo(evento: str, motivo: str, verdetto: dict | None, modello: str,
                  falliti: str, autonomo: bool = False) -> str:
    righe = ["## 🤖 Verifica esterna automatica (V-B)", ""]
    righe.append(f"**Esito:** {ETICHETTE.get(evento, 'NON approvata')} — {motivo}")
    if evento == "APPROVE":  # voce 7a: la regola di merge di CLAUDE.md §10, detta in chiaro
        righe.append("**Merge autonomo (CLAUDE.md §10):** "
                     + ("consentito" if autonomo else
                        "NO, ci sono riserve: il merge lo decide l'operatore"))
    if modello:
        righe.append(f"**Modello:** `{modello}`")
    if falliti:
        righe.append(f"**Cambio modello:** falliti prima `{falliti}` (cascata dichiarata)")
    if isinstance(verdetto, dict) and contiene_segreti(verdetto):
        righe += ["", "[verdetto NON pubblicato: contiene forme di credenziali — V-2 #130]"]
    elif isinstance(verdetto, dict):
        elenco = verdetto.get("finding")
        minori = [f for f in (elenco if isinstance(elenco, list) else [])
                  if isinstance(f, dict) and f.get("gravita") in ("BASSA", "COSMETICA")]
        if evento == "APPROVE" and minori:
            righe += ["", "**Riserve minori da aggiustare dopo il merge:**"]
            righe += [_mostra_invisibili(f"- {f.get('id', '?')} ({f.get('gravita')}):"
                                         f" {f.get('descrizione', '')}") for f in minori]
        testo = verdetto.get("testo")
        if isinstance(testo, str) and testo.strip():
            # V-3 bot #305: il tetto dopo l'escape, che allunga il testo.
            testo = _mostra_invisibili(testo)
            if len(testo) > MAX_TESTO:
                testo = testo[:MAX_TESTO] + "\n…[TRONCATO: verdetto oltre il limite di GitHub]"
            righe += ["", "<details><summary>Verdetto integrale</summary>", "", "```",
                      testo.replace("```", "ʼʼʼ"), "```", "</details>"]
    corpo = "\n".join(righe)
    if len(corpo) > MAX_CORPO:
        corpo = corpo[:MAX_CORPO] + "\n…[TRONCATO: corpo oltre il limite di GitHub]"
    return corpo


def _gh(*args: str, input_text: str | None = None) -> str:
    return subprocess.run(["gh", *args], check=True, capture_output=True, text=True,
                          input=input_text).stdout


def _output(**kv: str) -> None:
    percorso = os.environ.get("GITHUB_OUTPUT")
    righe = "".join(f"{k}={v}\n" for k, v in kv.items())
    if percorso:
        with open(percorso, "a", encoding="utf-8") as fh:
            fh.write(righe)
    print(righe, end="")


def cmd_smista() -> int:
    repo, pr = os.environ["REPO"], os.environ["PR"]
    head = _gh("api", f"repos/{repo}/pulls/{pr}", "--jq", ".head.sha").strip()
    elenco = _gh("api", "--paginate", f"repos/{repo}/pulls/{pr}/files",
                 "--jq", ".[] | .filename, (.previous_filename // empty)")
    files = [r for r in elenco.split("\n") if r]
    _output(head=head, solo_reports="true" if solo_reports(files) else "false",
            macchina_bot="true" if tocca_macchina_bot(files) else "false",
            elenco=stato_elenco(files))
    return 0


_SLUG = re.compile(r"[a-z0-9][a-z0-9-]{0,99}")


def _conclusioni_precedenti(repo: str, sha: str, slug: str) -> list[str] | None:
    """Conclusioni dei check `verifica-bot` già pubblicati dalla NOSTRA App su `sha`
    (filter=all: anche quelli superati da un rilancio). None = non leggibile."""
    if not _SLUG.fullmatch(slug) or not re.fullmatch(r"[0-9a-f]{40}", sha):
        return None
    try:
        grezzo = _gh("api", "--paginate",
                     f"repos/{repo}/commits/{sha}/check-runs"
                     f"?check_name={NOME_CHECK}&filter=all&per_page=100",
                     "--jq", f'.check_runs[] | select(.app.slug == "{slug}")'
                             ' | (.conclusion // "")')
    except subprocess.CalledProcessError:
        return None
    return [r for r in grezzo.split("\n") if r]


# Fix #335 (5 nov): GitHub scarta un output di job che contiene il valore di un secret
# («Skip output 'verdetto' since it may contain secret») e il verdetto arrivava vuoto
# (RIPROVA a ogni rilancio) se una parola del testo coincideva con un secret. Il job
# «verifica» passa il verdetto compresso (gzip) e in base64: il valore in chiaro non
# compare nell'output. Tetto alla decompressione: un verdetto vero è di pochi KB.
VERDETTO_MAX_BYTE = 1_000_000


def leggi_verdetto(compresso: str, in_chiaro: str = "") -> dict | None:
    """Il verdetto strutturato dal campo compresso (base64 di gzip), oppure in chiaro se il
    compresso manca. Illeggibile, troppo grande o non JSON → None (RIPROVA, mai un sì)."""
    grezzo = in_chiaro
    if compresso.strip():
        try:
            dati = base64.b64decode(compresso.strip(), validate=True)
            d = zlib.decompressobj(wbits=16 + zlib.MAX_WBITS)
            testo = d.decompress(dati, VERDETTO_MAX_BYTE + 1)
            if len(testo) > VERDETTO_MAX_BYTE or d.unconsumed_tail or not d.eof:
                return None
            grezzo = testo.decode("utf-8")
        except (ValueError, zlib.error, UnicodeDecodeError):
            return None
    try:
        verdetto = json.loads(grezzo) if grezzo.strip() else None
    except (json.JSONDecodeError, RecursionError):
        return None
    return verdetto if isinstance(verdetto, dict) else None


def cmd_esito() -> int:
    repo, pr = os.environ["REPO"], os.environ["PR"]
    head_analizzata = os.environ.get("HEAD_ANALIZZATA", "")
    doc_only = os.environ.get("SOLO_REPORTS") == "true"
    # R-163-1: solo "true"/"false" esatti; tutto il resto = non verificabile (RIPROVA).
    macchina_bot = {"true": True, "false": False}.get(os.environ.get("MACCHINA_BOT", ""))
    elenco = os.environ.get("ELENCO_FILE", "")
    verdetto = leggi_verdetto(os.environ.get("VERDETTO_GZ", ""),
                              os.environ.get("VERDETTO_JSON", ""))
    try:
        head_attuale = _gh("api", f"repos/{repo}/pulls/{pr}", "--jq", ".head.sha").strip()
    except subprocess.CalledProcessError:
        head_attuale = ""
    evento, motivo = decidi(verdetto, head_analizzata, head_attuale, doc_only, macchina_bot,
                            elenco)
    if evento in ("APPROVE", "OPERATORE"):
        evento, motivo = con_storico(evento, motivo, _conclusioni_precedenti(
            repo, head_analizzata, os.environ.get("APP_SLUG", "")))
    autonomo = merge_autonomo(evento, verdetto, doc_only)
    corpo = componi_corpo(evento, motivo, verdetto, os.environ.get("MODELLO", ""),
                          os.environ.get("MODELLI_FALLITI", ""), autonomo)
    titolo = TITOLO_MERGE_AUTONOMO if autonomo else ETICHETTE[evento][:200]
    if not head_analizzata:
        print(f"nessuno SHA analizzato: check non pubblicabile ({motivo})", file=sys.stderr)
        return 1
    # G-1: il check run è il sì/no che il ruleset richiede; va pubblicato PRIMA della
    # review (se la review fallisce, il gate è comunque al suo posto).
    check = {"name": NOME_CHECK, "head_sha": head_analizzata, "status": "completed",
             "conclusion": CONCLUSIONE[evento],
             "output": {"title": titolo, "summary": corpo}}
    _gh("api", "-X", "POST", f"repos/{repo}/check-runs", "--input", "-",
        input_text=json.dumps(check))
    # La review resta un COMMENTO legato al commit verificato (testo per l'operatore).
    richiesta = {"event": "COMMENT", "body": corpo, "commit_id": head_analizzata}
    _gh("api", "-X", "POST", f"repos/{repo}/pulls/{pr}/reviews", "--input", "-",
        input_text=json.dumps(richiesta))
    print(f"check {NOME_CHECK} {CONCLUSIONE[evento]}: {motivo}")
    return 0


def main(argv: list[str]) -> int:
    comandi = {"smista": cmd_smista, "esito": cmd_esito}
    if len(argv) != 2 or argv[1] not in comandi:
        print("uso: bot_esito.py smista|esito", file=sys.stderr)
        return 2
    return comandi[argv[1]]()


if __name__ == "__main__":
    sys.exit(main(sys.argv))
