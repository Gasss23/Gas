# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-12-22 — testi di upsell col metodo di Jordan Belfort e invio gratuito con WhatsApp sul Mac (chat CRM, solo documenti)

---

## §0 DECISIONI UMANE RICHIESTE

1. **I tre testi nuovi** (`reports/crm/proposta_whatsapp_upsell.md`, sezione 3): approvarli o dire cosa cambiare.
2. **Invio gratuito** con WhatsApp sul Mac e Invio premuto dall'operatore: confermare. Far premere Invio a Gas va contro i termini di WhatsApp (rischio di blocco del numero di sempre).
3. Merge di questa PR secondo CLAUDE.md §10 (solo documenti).

---

## §1 SCOPE & ESITO FETTE

- **Testi rifatti col metodo di Belfort** (decisione 35): `FATTA`.
- **Invio gratuito con WhatsApp sul Mac** proposto, API di Meta come piano per dopo (decisione 36): `FATTA`.
- **Note del bot sulla #549 su 4e0b03cd corrette** (V-1…V-5 BASSE, V-6 COSMETICA): `FATTA`.
- **Merge di main dopo la #545** (conflitto, V-1 MEDIA del bot su 77ff0332) e «PR aperte» ripulita: `FATTA`.
- **Note BASSE del bot sulla #541** corrette: `FATTA`.
- **Stato e fatti sul Mac del 22-12**: `FATTA`.

---

## §2 GIT DIFF --STAT (sessione)

```
 .claude/agents/memoria_revisore.md      |   2 +
 reports/crm/decisioni.md                |   6 +
 reports/crm/domande.md                  |   2 +-
 reports/crm/guida_whatsapp_api.md       |   2 +
 reports/crm/proposta_whatsapp_upsell.md |  41 +++---
 reports/diff_sessione.md                |  19 ++-
 reports/handoff.md                      | n/d
 reports/stato_progetto.md               |  19 +--
 reports/ultimo_report.md                |  45 ++----
```

NB: regola «n/d» — il conteggio di `reports/handoff.md` non è misurabile al momento della scrittura; riga di totale tolta. Base: cb8b424f (merge-base con main dopo la #545 di un'altra chat). Il merge di main 258c4a43 porta nel ramo `brains/claude_cli.py`, il suo test e altri file identici a main: per questo non compaiono qui (review #1085-CRM).

## §3 GIT LOG --ONELINE (sessione)

```
f9d07061 stato e report: riserve della #549 (bot su 77ff0332) e della review #1085-CRM
824830d4 stato: PR aperte ripulita dopo il merge di main (R-1085CRM-1), riserve della #549 e della review #1085-CRM; report aggiornati
6668f6dc chore(revisore): memoria review #1085 — APPROVATO CON RISERVE
258c4a43 Merge di main (dopo la #545) nella #549
77ff0332 fine-task: handoff aggiornato dopo il bot sulla #549
fd317975 CRM: correzioni dal bot sulla #549 (testi senza tono da consiglio personale, costi e rischi nel testo 2, canale da confermare, riga doppia nello stato)
4e0b03cd fine-task: handoff della sessione (testi alla Belfort, invio gratuito)
d5055877 report di fine task: testi alla Belfort e invio gratuito
d536e4e3 stato: #541 mergiata, decisioni 35-36, fatti sul Mac del 22-12
52bd403e CRM: testi di upsell col metodo di Jordan Belfort, invio gratuito con WhatsApp sul Mac (decisioni 35-36); note del bot sulla #541; fatti sul Mac del 22-12
```

NB: il commit di fine-task che contiene questo file non compare in questo log, per costruzione.

## §4 VERDETTO DEL REVISORE (per commit motore)

Nessun diff motore della chat CRM. Il merge di main 258c4a43 portava nel diff staged file del perimetro (identici a main), quindi è passato dal revisore. Verdetto integrale della review #1085-CRM:

## VERDETTO: APPROVATO CON RISERVE

Review #1085-CRM. È un merge di origin/main cb8b424f (la #545) in `claude/nifty-galileo-3k7kbm` 77ff0332 (PR #549, chat CRM), con base 5af76b4d. Lo SHA-256 del diff staged, calcolato con `scripts/hash_diff_staged.sh` prima di scrivere la memoria, è 9242a212. Il worktree è uguale all'indice, `ls-files -u` è vuoto e in nessuno dei 14 file coinvolti ci sono marcatori `<<<<<<<`, `=======` o `>>>>>>>`.

**Punto 1, file del perimetro identici a main: sì.** Per ogni file ho confrontato blob e modo nell'indice con origin/main.
- `brains/claude_cli.py`, `tests/test_unit_claude_cli.py` e `.claude/agents/memoria_revisore.md` coincidono con origin/main.
- Anche `reports/bacheca.md` e `reports/sonde_iniezione_voce.md`/`.py` coincidono con main.
- Il ramo non aveva toccato la memoria dopo la base, quindi prendere la versione di main non fa perdere righe: il controllo con `comm` non trova nessuna riga di HEAD che manchi.

**Punto 2, file diversi da main.** Tra i file staged, solo stato e proposta. Gli altri che differiscono da main (decisioni, domande, guida_whatsapp_api, handoff, ultimo_report, diff_sessione) sono uguali a HEAD e non sono nel diff staged. Nello stato non manca nessun identificativo (#N, R-…, SHA, URL) di base, HEAD o main. Nessuna riga doppia per la #545 o la #546 (una in «PR aperte», una in «Riserve»). Le intestazioni sono integre (10 sezioni) e c'è una sola riga «Ultimo aggiornamento».

**Punto 3, cifre dei deal e nomi di broker: nessuno.** Ho cercato sia nelle righe aggiunte sia nel contenuto completo degli 8 file staged. Le uniche righe con «deal» o «broker» sono descrizioni generiche del codice, già presenti su main.

**Elementi del diff esaminati**
- `brains/claude_cli.py:569` — classe `_ProcessoPronto`, cuore della #545. Rischio: il merge porta nel ramo codice diverso da quello revisionato. Esito: ok, blob uguale a main. È stato revisionato da #1071-L a #1084-L.
- `tests/test_unit_claude_cli.py:975` — `test_pronto_non_avviato_non_rompe_la_risposta`. Rischio: albero incoerente dopo il merge. Esito: ok, blob uguale a main, rilanciato qui con 107 passati.
- `brains/claude_cli.py:321` (contesto) — `_ingresso_rifiutato`, uguale a main. Esito: ok.
- `reports/stato_progetto.md:105` — riga nuova «#534, #543, #546 e #545 (fino a cb8b424f)». Rischio: dare per mergiate PR che non lo sono. Esito: ok. Via API: 534 → bb472038, 543 → e57012d0, 546 → 5af76b4d, 545 → cb8b424f, tutte mergiate.
- `reports/stato_progetto.md:120` — sezione «PR aperte». Rischio: contraddizione aperta/mergiata. Esito: riserva R-1085CRM-1.
- `reports/stato_progetto.md:157` — riga #545 delle riserve. Rischio: riserve di main perse col `--ours` sull'handoff. Esito: ok, ogni voce del §7 dell'handoff di main c'è; riserva cosmetica R-1085CRM-2.
- `reports/stato_progetto.md:295` — pull e riavvio del server voce dopo la #545 (il CRM l'aveva tralasciata, V-1 MEDIA del bot su 77ff0332). Esito: ok, la riga viene da main.
- `reports/crm/proposta_whatsapp_upsell.md:32` — esempio del principio 2 cambiato da «ci credo per il tuo profilo» a «ci credo davvero». Esito: il contenuto va bene, chiude la V-2 BASSA del bot su 77ff0332 (pullrequestreview-6465719453), e «per il tuo profilo» resta solo nell'avvertenza della riga 38. Riserva R-1085CRM-3.

**Riserve**
- **R-1085CRM-1 BASSA.** «PR aperte» (righe 120-123 dello stato) tiene ancora:
  - la #534 come in attesa di merge;
  - la #545 con «Dopo il merge…» e «cinque giri, l'ultimo #1077-L»;
  - la #543 come «aperte su GitHub»;
  - la #546 segnata «mergiata».

  Questo contraddice la riga 105 e l'API. Sono la V-3 COSMETICA del bot sulla #549 su 77ff0332 e le V-1/V-2 COSMETICHE del bot sulla #545 su 72fe5767, ancora da correggere. Correzione: togliere le quattro righe, lasciare #542 e #413, aggiungere la #549 (manca già in HEAD). Le note basse della #534 («bot su f71dceea») vanno spostate in «Riserve aperte». Conviene farlo prima del prossimo giro del bot.
- **R-1085CRM-2 COSMETICA.** La riga #545 delle riserve non cita i verdetti del bot su 1bd3b82f (pullrequestreview-6460414218) né quello sull'head mergiato 72fe5767 (pullrequestreview-6460685750). Le loro BASSE ripetono riserve già registrate e le COSMETICHE riguardano lo stato stesso: nessuna riserva va persa, manca solo la fonte.
- **R-1085CRM-3 COSMETICA.** La modifica alla proposta non nasce da un conflitto: il blob di main è uguale alla base c70666a5, quindi main non ha toccato il file. È una modifica nuova dentro il commit di merge, va scritta nel messaggio del merge e nell'handoff.

**Cosa non ho verificato**
- Non ho ri-revisionato il contenuto di `brains/claude_cli.py`: qui ho controllato solo che sia identico a main, la logica è stata revisionata nella #545.
- Non ho riletto i documenti CRM della #549 oltre alla riga cambiata.
- Nulla è stato verificato sul Mac. Tutto è stato fatto nel container.

**Memoria.** Ho aggiunto due righe in coda a `/home/user/Gas/.claude/agents/memoria_revisore.md`, solo nel worktree e non nell'indice. Se le metti in staging, il diff staged cambia rispetto al 9242a212 che ho controllato. Le due righe sono:
1. La riga contatore che inizia con `#1085-CRM — 2026-12-22 — APPROVATO CON RISERVE — merge staged di origin/main cb8b424f (#545) in claude/nifty-galileo-3k7kbm 77ff0332 …` e finisce con `… Riga NON in staging (merge in corso).`
2. La lezione: `- 2026-12-22 — In un merge di main, un file del solo ramo (blob di main = base) che nell'indice differisce da HEAD non è risoluzione ma una modifica nuova dentro il commit di merge: farla dichiarare nel messaggio del merge (`git log -p` non mostra i merge di default) o portarla in un commit a sé.`

Per vedere esattamente cosa ho aggiunto: `git diff -- .claude/agents/memoria_revisore.md`. Non ho lanciato `scripts/commit_memoria_revisore.sh`: con un merge in corso git rifiuta il commit di un solo file, e tu hai chiesto di metterla in staging tu.

Il numero #1085 era libero su tutti i rami remoti; il #1086-L è già usato su `claude/cli-ingresso-inerte`.

## §5 DELTA TEST DEL MOTORE

Nessuna modifica della chat CRM a gas.py/tests/. Il merge porta da main `tests/test_unit_claude_cli.py` (identico a main); il revisore lo ha rilanciato nel container: 107 passati.

## §6 STATO CI

Run del branch `claude/nifty-galileo-3k7kbm` (PR #549) alla scrittura:

- 4e0b03cd: handoff-check success, verifica-bot success (APPROVATO CON RISERVE: V-1…V-5 BASSE, V-6 COSMETICA, corrette in fd317975).
- 77ff0332: handoff-check success, verifica-bot failure (V-1 MEDIA conflitto con main dopo la #545, risolto col merge 258c4a43; V-2 BASSA e V-3 COSMETICA corrette).
- Commit successivi e commit di fine-task (questo handoff): run non ancora disponibili alla scrittura.

## §7 RISERVE APERTE

- Bot sulla #541 su 6bb2720e: V-1 BASSA (testo 3 che cominciava con una variabile), V-2 BASSA (riservatezza dei dati con l'API non detta nella guida) — corrette in 52bd403e.
- Bot sulla #549 su 4e0b03cd: V-1 BASSA (riga doppia della #541), V-2 BASSA (canale dato per deciso), V-3 BASSA (testo 2 senza costi e rischi; regole proposte tolte), V-4 BASSA (frasi da consiglio personale d'investimento, chiusura presuntiva), V-5 BASSA (#546 non segnata mergiata), V-6 COSMETICA (§6 dell'handoff) — corrette in fd317975.
- Bot sulla #549 su 77ff0332: V-1 MEDIA (conflitto con main) risolta col merge 258c4a43; V-2 BASSA (esempio «per il tuo profilo») corretta; V-3 COSMETICA (#546 in «PR aperte») corretta.
- Review #1085-CRM: R-1085CRM-1 BASSA corretta; R-1085CRM-2 COSMETICA aperta (la riga #545 delle riserve non cita due verdetti del bot); R-1085CRM-3 COSMETICA dichiarata nel messaggio del merge.
- Restano quelle nello stato (V-1 BASSA della #539 sull'handoff di allora, R-1068CRM-1, R-1069CRM-1/2, V-1 BASSA e V-3 COSMETICA del bot sulla #533, V-2 COSMETICA della #493: stato oltre le 100 righe).
