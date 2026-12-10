# Ultimo report — 2026-12-06 e 2026-12-10 — Coda notte voce 7a: regola di merge autonomo nel codice e fine-task allineato

## Esito

FATTA. Sotto-chat di M1 (il turno di notte automatico è fermo da fine ottobre). PR #446 con l'etichetta `verifica`: tocca la macchina del bot, quindi il check sarà neutral e il merge lo decide l'operatore. Nessuna regola cambiata.

## Cosa ho fatto

1. **Bot** (`scripts/bot_esito.py`): `merge_autonomo()` e `TITOLO_MERGE_AUTONOMO`. Il titolo del check `verifica-bot` dice «merge autonomo consentito» solo per un `APPROVATO` senza finding (né nel campo strutturato, né come etichetta, gravità o riserva a parole nel testo) o per i soli log di sessione. Il titolo lo scrive lo script, mai il modello. Nella review del bot c'è la riga «Merge autonomo (CLAUDE.md §10): consentito / NO».
2. **`gasmerge --auto`**: oltre al success vuole quel titolo sull'ultimo check dell'App; con riserve si ferma («il merge lo decide l'operatore»). Gli altri controlli (ruleset, App, G-2, head) sono invariati.
3. **`fine-task.md`**: §4 e passo 4 rimandano al perimetro di review invece che solo a gas.py/brains/modules/tests. La parte «non mergiare» era già allineata dal 20 ottobre.
4. **`CLAUDE.md` §10**, `reports/setup_verifica_bot.md` e `reports/roadmap.md` (R3 e §5.9): descrivono il codice nuovo.
5. Review #922-CN–#926-CN (APPROVATO CON RISERVE, riserve chiuse giro per giro) e #928-CN (APPROVATO: R-926CN-1 chiusa con due casi di test). Test bot + gasmerge 923 → 1001 passed.
6. **10-12, su richiesta di M1**: merge di main 94f01b80 (#443) nel ramo, unico conflitto la memoria del revisore. Review #929-CN APPROVATO. Suite bot, gasmerge, handoff-check, hook 1260 passed.
7. **Verdetto del bot sul commit di codice ca40e7f3** (pushato prima dei report): BOCCIATO per V-1 MEDIA handoff non aggiornato, V-2 BASSA R-926CN-1 non nello stato, V-3 BASSA roadmap. Tutte chiuse da questo fine-task.
8. `reports/coda_notte.md` (7a in «Fatte»), `reports/stato_progetto.md` (riserve aperte), `reports/bacheca.md` (notizia per le altre chat).
9. **Verifica esterna della #446** su 90a68e25 (10-12): APPROVATO CON RISERVE ([commento](https://github.com/Gasss23/Gas/pull/446#issuecomment-7570741363)). V-1 MEDIA: PR non mergiabile, main era andato avanti con la #439 → chiusa col secondo merge qui sotto. V-2 BASSA: lista nera con residui (prosa libera senza parole chiave), già dichiarata come limite; proposta una lista bianca in una fetta futura. V-3 BASSA: la decisione sul `.gas_history.json` resta all'operatore.
10. **Secondo merge di main 7c5b2700 (#439, riallineamento dei documenti)** (10-12): conflitti solo nei report; lo stato è la versione snella di main con la #446 tra le PR aperte, la decisione sul `.gas_history.json` e le riserve del bot. Nessun file del perimetro: revisore non richiesto.

## Cosa deve decidere l'operatore (via M1)

1. Merge della PR #446 (macchina del bot: decide l'operatore).
2. `git add .gas_history.json` nel passo 4 di `fine-task.md` non fa nulla, perché il file è in `.gitignore`. Toglierlo, oppure forzarlo con `git add -f` (ma la cronologia contiene conversazioni), cambia la regola scritta in CLAUDE.md §3: non l'ho toccato.

## Anomalie

- Conseguenza pratica da sapere: dopo il merge, i check pubblicati prima non hanno il titolo nuovo, quindi `gasmerge --auto` si ferma finché il bot non viene rilanciato.
- Riserve preesistenti nel classificatore del bot (regex che crescono col quadrato su testi patologici, fail-closed) scritte in `reports/stato_progetto.md`.
