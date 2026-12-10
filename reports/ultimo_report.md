# Ultimo report — 2026-12-10 — R6 C-pin: testo di terzi del diario fuori dal promemoria

## Esito

FATTA. Sotto-chat di M1. PR #447 con l'etichetta `verifica`. Nessuna regola cambiata.

## Cosa ho fatto

1. **Pin della memoria** (`gas.py`, `_riga_diario_pin` in `_memoria_pin_varianti`): in «Ultime azioni» ogni riga del diario mostra solo il tipo, se ha la forma di un identificativo, e l'esito [OK]/[KO]. Mai argomenti né altro testo, che possono venire da terzi (F-diario-args, F-args-pin, fetta C-pin di `reports/design_cancello.md`).
2. **Diario immutabile**: la pulizia è in lettura, quindi copre anche il testo di terzi scritto prima del segno [NON FIDATO]. I dettagli restano nel diario e si chiedono con `ricorda`, che contamina il turno.
3. **Invariati**: righe [NON FIDATO], contaminazione del turno, `_pin_non_fidato`, variante anonima per i cervelli non forti.
4. **Test**: T123 (era T120: rinominato al merge di main, dove T120 è il salvavita R2) (funzione pura, righe vecchie con testo di terzi in pin pieno e anonimo, diario immutato, round-trip §7). Aggiornati 9 controlli che si aspettavano le descrizioni nel pin; T65b/T65d ora provano la neutralizzazione sui campi dei lead (prima sarebbero diventati vuoti). Kernel 1225 → 1234 PASS, 0 FAIL.
5. Review #930-CN APPROVATO CON RISERVE (R-930CN-1 MEDIA test vuoti, chiusa; R-930CN-3/4 chiuse) e #931-CN APPROVATO.
6. `reports/roadmap.md` (R6), `reports/stato_progetto.md`, `reports/bacheca.md` (notizia: il pin cambia formato).

## Cosa deve decidere l'operatore (via M1)

1. Merge della PR #447.
2. Pin più povero (R-930CN-5): il cervello forte non vede più nel pin quale file ha scritto, quale passo del piano ha segnato, gli esiti della notte e le conversioni CRM; per saperlo chiama `ricorda`, che contamina il turno. Va bene così, oppure si mostrano per ogni tipo solo campi controllati dal kernel (numeri, stati fissi)?

## Anomalie

- Restano BASSE: un tipo inventato dal modello in forma di identificativo passa nel pin (R-930CN-2, proposta lista bianca dei tipi); la `prossima_azione` dei lead è ancora testo libero nel pin pieno (R-930CN-6: C-pin chiusa a metà). In `reports/stato_progetto.md`.
- Nel container il modello di embedding non si scarica: suite del kernel con `HF_HUB_OFFLINE=1` (T30e in SKIP).
