"""Testi WhatsApp delle proposte e link wa.me — deterministici, zero modelli.

Perché senza modello: i messaggi contengono nome e guadagni del cliente, e la regola dei
modelli (19 ottobre) vuole i dati dei clienti solo sui modelli forti. Un modello di testo
fisso non manda nulla a nessuno, costa zero e non inventa numeri.

Regole dei testi (anche per chi li modificherà):
  * mai promettere guadagni futuri: si citano solo i risultati GIÀ ottenuti dal cliente,
    seguiti dalla nota sul rischio (`GAS_CRM_NOTA_RISCHIO`, vuota = niente nota);
  * niente urgenza finta («ultimi posti», «solo oggi»): nei testi più insistenti si chiede
    di più (una chiamata), mai con l'inganno; nel «servizio nuovo» i tre livelli sono i testi
    approvati dall'operatore (decisioni 37 e 39), dal più diretto al più morbido;
  * sempre la riga per dire STOP: chi la scrive non riceve più nulla (il motore lo
    rispetta, vedi `opt_out`).
"""
from __future__ import annotations

import os
import re
from typing import Dict, Optional
from urllib.parse import quote

from modules.crm.store import formatta_euro_tondo

NOTA_RISCHIO_DEFAULT = "I risultati passati non garantiscono quelli futuri."
RIGA_STOP = "Se preferisci non ricevere più proposte, rispondi STOP."

# {tipo: {livello: testo}}. Segnaposto: {nome} {periodo} («a ottobre» / «questo mese»)
# {Periodo} (lo stesso con la maiuscola, dopo un punto) {risultato} («hai chiuso a +1.234 €» /
# «sei già a +1.234 €») {profitto} («+1.234 €») {servizio_nuovo} {servizio_attuale} {aumento}
_TESTI: Dict[str, Dict[int, str]] = {
    # Testi APPROVATI dall'operatore (decisioni 37 e 39 del 23/24-12, `reports/crm/decisioni.md`):
    # livello 1 = il suo testo (il principale), 2 e 3 = i due di riserva. Il servizio non si
    # nomina («Oro» da solo non dice niente al cliente): quale servizio proporre lo dice la lista
    # da approvare. Cambiarli = nuova approvazione e nuova VERSIONE_TESTI_APPROVATI.
    "cross_sell": {
        1: ("Ciao {nome}, come stai? Ho visto che {periodo} {risultato}: bene, sono contento! "
            "Ascolta, c'è una nuova opportunità di mercato che si sta rivelando veramente molto "
            "interessante. Ti va se te ne parlo? Ti spiego tutto, costi e rischi compresi."),
        2: ("Ciao {nome}! {Periodo} {risultato}: bel lavoro, e il merito è anche tuo che ci "
            "hai creduto dall'inizio. Ti scrivo per una cosa precisa: c'è un servizio tutto "
            "nuovo di cui volevo parlarti di persona, visto che seguo il tuo conto da vicino. "
            "Non ti chiedo di decidere niente: ti mando una pagina con come funziona, quanto "
            "serve per partire, costi e rischi, e la guardi quando vuoi. Te la mando?"),
        3: ("Ciao {nome}, ti faccio una domanda veloce, così capisco se ha senso parlartene: "
            "preferisci tenere tutto com'è o ti interessa affiancare qualcosa a quello che hai "
            "già? Te lo chiedo perché {periodo} {risultato} e c'è un servizio tutto nuovo che "
            "vorrei raccontarti, con costi e rischi. Rispondimi anche con una parola e ti dico "
            "come funziona, senza impegno."),
    },
    "aumento_capitale": {
        1: ("Ciao {nome}! 🚀 Con {servizio_attuale} {periodo} {risultato}. Hai mai pensato "
            "di aumentare il capitale su quello che già ti sta funzionando? Se vuoi ti faccio "
            "vedere come cambierebbe con {aumento} in più."),
        2: ("Ciao {nome}, {servizio_attuale} sta andando bene ({profitto} {periodo}). "
            "Valutiamo insieme un aumento di {aumento}? Ti preparo due conti chiari, senza "
            "impegno."),
        3: ("{nome}, parliamoci chiaro: {servizio_attuale} per te funziona ({profitto} "
            "{periodo}). Ti va una chiamata di 10 minuti per decidere se aumentare di "
            "{aumento}? Dimmi tu quando."),
    },
    "referral": {
        1: ("Ciao {nome}! 🙌 Sono contento che le cose vadano bene ({profitto} {periodo}). "
            "Hai un amico o un collega a cui potrebbe interessare? Se me lo presenti lo "
            "seguo io personalmente, come faccio con te."),
        2: ("Ciao {nome}, una domanda veloce: conosci qualcuno che vorrebbe iniziare come "
            "hai fatto tu? Mandami pure il suo contatto qui, lo chiamo io con calma."),
        3: ("{nome}, ti chiedo un favore: se pensi a una persona a cui farebbe comodo quello "
            "che stai facendo tu, presentamela. Basta il nome e il numero, al resto penso io."),
    },
}


# Testi NEUTRI (scelta manuale dell'operatore senza un profitto recente da citare): nessun
# numero, nessuna allusione ai risultati (né alle perdite: decisione dell'operatore, punto 3).
_TESTI_NEUTRI: Dict[str, str] = {
    "cross_sell": ("Ciao {nome}! 👋 Ti scrivo perché stiamo seguendo da vicino {servizio_nuovo} "
                   "e credo che possa interessarti, accanto a {servizio_attuale}. Ti va se ti "
                   "racconto in 5 minuti come funziona?"),
    "aumento_capitale": ("Ciao {nome}! Volevo sentire come ti stai trovando con "
                         "{servizio_attuale}. Se ti interessa, possiamo valutare insieme "
                         "un aumento di {aumento}: ti preparo due conti chiari, senza impegno."),
    "referral": ("Ciao {nome}! 🙌 Una domanda veloce: conosci qualcuno a cui potrebbe "
                 "interessare quello che stai facendo con noi? Se me lo presenti lo seguo io "
                 "personalmente."),
}


# Modelli che l'operatore ha approvato per la lista (decisione 33: in lista vanno solo i
# messaggi nati da un modello approvato; quelli riscritti o corretti si approvano uno per uno
# nella scheda). La versione cambia quando cambiano i testi: le proposte nate con i testi di
# prima non risultano più approvate e restano fuori dalla lista.
VERSIONE_TESTI_APPROVATI = "d39"
MODELLI_APPROVATI: frozenset = frozenset(
    f"cross_sell:{liv}:{VERSIONE_TESTI_APPROVATI}" for liv in (1, 2, 3))


def modello_di(tipo: str, livello: int, profitto_cents: int) -> str:
    """Nome del modello che `componi` usa con questi argomenti: «cross_sell:1:d39» per i testi
    approvati, «referral:2:v1» per gli altri con un risultato, «referral:neutro:v1» per i
    neutri. Lo store lo salva sulla proposta; un testo riscritto lo perde."""
    if tipo not in _TESTI:
        raise KeyError(tipo)
    if profitto_cents <= 0:
        return f"{tipo}:neutro:v1"
    liv = min(max(int(livello), 1), 3)
    versione = VERSIONE_TESTI_APPROVATI if tipo == "cross_sell" else "v1"
    return f"{tipo}:{liv}:{versione}"


def nota_rischio() -> str:
    """Nota sul rischio in coda ai messaggi con numeri. Variabile assente → default;
    variabile presente ma vuota → nessuna nota (scelta esplicita dell'operatore)."""
    v = os.environ.get("GAS_CRM_NOTA_RISCHIO")
    return NOTA_RISCHIO_DEFAULT if v is None else v.strip()[:200]


def nome_breve(nome: str) -> str:
    """«Mario Rossi» → «Mario»; nome vuoto → stringa vuota."""
    parti = (nome or "").strip().split()
    return parti[0] if parti else ""


def periodo(mese_label: str, in_corso: bool) -> str:
    """«ottobre 2026» → «a ottobre» («ad aprile», «ad agosto»); mese in corso → «questo mese»."""
    if in_corso or not mese_label:
        return "questo mese"
    mese = mese_label.split(" ")[0]
    return ("ad " if mese.startswith("a") else "a ") + mese


def componi(tipo: str, livello: int, nome: str, mese_label: str, profitto_cents: int,
            servizio_nuovo: Optional[str] = None, servizio_attuale: Optional[str] = None,
            aumento_cents: Optional[int] = None, mese_in_corso: bool = False) -> str:
    """Testo del messaggio per (tipo, livello). Il mese in corso non è «chiuso»: si dice
    «questo mese sei già a…». Solleva KeyError su tipo sconosciuto."""
    liv = min(max(int(livello), 1), 3)
    modello = _TESTI[tipo][liv]
    if profitto_cents <= 0:
        corpo = _TESTI_NEUTRI[tipo].format(
            nome=nome_breve(nome) or "ciao",
            servizio_nuovo=servizio_nuovo or "un nuovo servizio",
            servizio_attuale=servizio_attuale or "il tuo servizio",
            aumento=formatta_euro_tondo(aumento_cents or 0),
        )
        return f"{corpo}\n\n{RIGA_STOP}"
    profitto = "+" + formatta_euro_tondo(profitto_cents)
    per = periodo(mese_label, mese_in_corso)
    corpo = modello.format(
        nome=nome_breve(nome) or "ciao",
        periodo=per,
        Periodo=per[:1].upper() + per[1:],
        risultato=("sei già a " if mese_in_corso else "hai chiuso a ") + profitto,
        profitto=profitto,
        servizio_nuovo=servizio_nuovo or "un nuovo servizio",
        servizio_attuale=servizio_attuale or "il tuo servizio",
        aumento=formatta_euro_tondo(aumento_cents or 0),
    )
    righe = [corpo]
    nota = nota_rischio()
    if nota:
        righe.append(nota)
    righe.append(RIGA_STOP)
    return "\n\n".join(righe)


def completa_testo(testo: str) -> str:
    """Testo scritto o corretto dall'operatore → con la nota sul rischio (se configurata) e
    la riga STOP in fondo, se mancano. L'invariante «sempre la riga per dire STOP» vale
    anche quando il testo non è quello del motore (V-1 bot #381)."""
    corpo = (testo or "").strip()
    nota = nota_rischio()
    if corpo.endswith(RIGA_STOP):
        corpo = corpo[: -len(RIGA_STOP)].rstrip()
    if nota and nota not in corpo:
        corpo = f"{corpo}\n\n{nota}"
    return f"{corpo}\n\n{RIGA_STOP}"


def link_whatsapp(telefono: Optional[str], testo: str) -> Optional[str]:
    """Link che apre WhatsApp sul numero col messaggio già scritto: l'operatore lo rilegge
    e preme invio. None se il numero manca o non è in formato internazionale."""
    if not telefono or not re.fullmatch(r"\+[0-9]{8,15}", telefono):  # cifre ASCII (R-803-6)
        return None
    return f"https://wa.me/{telefono[1:]}?text={quote(testo, safe='')}"
