"""Resa dei testi: come rispondono i clienti a ciascun testo dei messaggi (decisione 44).

Sola lettura, zero token, nessun dato personale nell'uscita: solo i nomi dei testi e i conteggi.

LIMITE (V-1 di bot e verifica esterna sulla #563): i testi NON vanno a clienti simili. Il
motore sceglie il livello, e quindi il testo, dai «no» e dai silenzi recenti del cliente
(`motore.py`, `finestra_insistenza_giorni`): il testo 3 va a chi non ne ha, il testo 1 a chi
ne ha uno, il testo 2 a chi ne ha due o più. La percentuale misura il testo INSIEME al suo
gruppo, quindi da sola non dice quale testo è migliore: l'uscita lo scrive. Un confronto alla
pari chiederebbe testi diversi a clienti simili, scelti a caso: decisione dell'operatore.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, List, Optional

from modules.crm.messaggi import VERSIONE_TESTI_APPROVATI
from modules.crm.motore import Regole
from modules.crm.store import CRMStore

# nomi dei testi approvati per l'operatore (decisioni 37 e 39; ordine in
# reports/crm/proposta_whatsapp_upsell.md: livello 1 = testo 3, 2 = testo 1, 3 = testo 2)
NOMI_TESTI: Dict[str, str] = {
    f"cross_sell:1:{VERSIONE_TESTI_APPROVATI}":
        "servizio nuovo, testo 3 (il tuo, principale; a chi non ha «no» né silenzi recenti)",
    f"cross_sell:2:{VERSIONE_TESTI_APPROVATI}":
        "servizio nuovo, testo 1 (a chi ha un «no» o un silenzio recente)",
    f"cross_sell:3:{VERSIONE_TESTI_APPROVATI}":
        "servizio nuovo, testo 2 (a chi ha due o più «no» o silenzi recenti)",
}
NOMI_TIPI: Dict[str, str] = {
    "cross_sell": "servizio nuovo",
    "referral": "presenta un amico",
    "aumento_capitale": "aumento del capitale",
}
SCRITTO_A_MANO = ("senza testo riconosciuto (riscritto o corretto a mano o da Opus, o nato "
                  "prima che il CRM segnasse il testo usato)")
MINIMO_PER_GIUDICARE = 10   # sotto queste risposte (o silenzi) la percentuale non dice niente
MOLTO_INCERTA_SOTTO = 30    # V-2 del bot sulla #563: a 10 esiti e 30% l'errore è ±28 punti


def nome_testo(modello: str) -> str:
    """Nome leggibile di un modello («cross_sell:1:d39» → «servizio nuovo, testo 3 …»)."""
    if modello in NOMI_TESTI or modello == SCRITTO_A_MANO:
        return NOMI_TESTI.get(modello, modello)
    parti = modello.split(":")
    tipo = NOMI_TIPI.get(parti[0], parti[0])
    if len(parti) >= 2 and parti[1] == "neutro":
        return f"{tipo}, testo senza numeri"
    if len(parti) >= 2 and parti[1].isdigit():
        versione = f" (versione {parti[2]})" if len(parti) >= 3 else ""
        return f"{tipo}, livello {parti[1]}{versione}"
    return tipo


@dataclass
class Resa:
    modello: str
    inviate: int = 0
    accettate: int = 0
    rifiutate: int = 0
    senza_risposta: int = 0
    in_attesa: int = 0
    superate: int = 0

    @property
    def nome(self) -> str:
        return nome_testo(self.modello)

    @property
    def chiuse(self) -> int:
        return self.accettate + self.rifiutate + self.senza_risposta

    @property
    def tasso_si_pct(self) -> Optional[int]:
        """«Sì» sui messaggi con un esito (quelli in attesa esclusi), in percentuale
        arrotondata; None se gli esiti sono troppo pochi per giudicare."""
        if self.chiuse < MINIMO_PER_GIUDICARE:
            return None
        return (self.accettate * 100 + self.chiuse // 2) // self.chiuse


def resa_testi(store: CRMStore) -> List[Resa]:
    """Una riga per testo, solo proposte segnate come inviate (`inviata_il` presente: quelle
    ripristinate dall'invio automatico l'hanno azzerata; V-2 della verifica esterna sulla #563:
    la scheda segna inviata già quando apre il link di WhatsApp, e l'invio automatico lascia
    «inviata» anche con esito incerto, quindi qualcuna può non essere partita). «Superate»
    dopo l'invio oggi non nascono (motore e STOP superano solo quelle da approvare): la colonna
    c'è per completezza e si mostra solo se non è vuota. Il testo si riconosce dalla colonna
    `modello` della proposta, che si perde quando il testo cambia (riscritto a mano o da
    Opus, corretto al momento dell'invio): quelle finiscono in SCRITTO_A_MANO. Conta lo
    stato attuale: «senza risposta» poi accettata è un sì."""
    per: Dict[str, Resa] = {}
    for p in store.proposte():
        if not p.get("inviata_il"):
            continue
        chiave = str(p.get("modello") or SCRITTO_A_MANO)
        r = per.setdefault(chiave, Resa(chiave))
        r.inviate += 1
        stato = p.get("stato")
        if stato == "accettata":
            r.accettate += 1
        elif stato == "rifiutata":
            r.rifiutate += 1
        elif stato == "senza_risposta":
            r.senza_risposta += 1
        elif stato == "inviata":
            r.in_attesa += 1
        elif stato == "superata":
            r.superate += 1
    return sorted(per.values(), key=lambda r: (-r.inviate, r.modello))


def testo_resa(store: CRMStore, finestra_giorni: Optional[int] = None) -> str:
    """Il riassunto per l'operatore: un testo per riga, coi conteggi e la percentuale di sì.
    `finestra_giorni` è quella del motore per i «no» recenti (default: dalle regole)."""
    righe = resa_testi(store)
    if not righe:
        return "Nessun messaggio inviato finora: la resa dei testi non si può ancora calcolare."
    giorni = Regole.da_env().finestra_insistenza_giorni if finestra_giorni is None else finestra_giorni
    out = ["Resa dei testi (messaggi segnati come inviati: anche quelli aperti dalla scheda col "
           "bottone «invia» e quelli dell'invio automatico con esito incerto, che forse non sono "
           "partiti; «sì» = proposta accettata; la percentuale è sui messaggi con un esito, "
           "silenzi compresi: si calcola diversamente dal «tasso di sì» della dashboard, che "
           "conta solo le risposte e tutti i testi insieme, quindi i due numeri non si "
           "confrontano).",
           f"ATTENZIONE: ogni testo va a un gruppo diverso di clienti (il testo dipende dai «no» e "
           f"dai silenzi degli ultimi {giorni} giorni), quindi le percentuali non dicono da sole "
           f"quale testo è migliore: dicono come risponde ciascun gruppo al suo testo. Per un "
           f"confronto alla pari servirebbero testi diversi a clienti simili, scelti a caso "
           f"(da decidere con l'operatore).",
           ""]
    for r in righe:
        if r.tasso_si_pct is None:
            tasso = f"troppo pochi per dirlo (servono {MINIMO_PER_GIUDICARE} risposte o silenzi)"
        else:
            tasso = (f"{r.tasso_si_pct}% di sì su risposte e silenzi "
                     f"({r.accettate} sì su {r.chiuse})")
            if r.chiuse < MOLTO_INCERTA_SOTTO:
                tasso += (f", ancora molto incerta: sotto {MOLTO_INCERTA_SOTTO} esiti può "
                          f"sbagliare anche di 30 punti")
        inviati = "1 inviato" if r.inviate == 1 else f"{r.inviate} inviati"
        superate = f", {r.superate} superati" if r.superate else ""
        out.append(f"- {r.nome}: {inviati}, {r.accettate} sì, {r.rifiutate} no, "
                   f"{r.senza_risposta} senza risposta, {r.in_attesa} in attesa{superate} "
                   f"→ {tasso}")
    return "\n".join(out)
