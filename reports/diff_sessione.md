# Diff di sessione — 2026-12-20/21 — V1 fetta 1 (PR #542)

File toccati (`git diff --stat` contro main dopo l'ultimo merge di main nel ramo, 41d9e7f3):

- `gas.py`: `e_si_al_via`, `chiede_il_via` (solo parte detta e solo risposte con `CHIAVE_DETTO_A_VOCE`), `_via_voce` in run_turn, controllo `VIA_VOCE_MANCANTE` in `_in_sottofondo`, `annulla_via()` (bot #542 V-1/V-2); il via rifiuta «?» e cifre, «Vado?» deve chiudere la parte detta.
- `modules/voice/server.py`: `_PROGETTO_VOCE` nelle istruzioni del turno parlato, «a che punto sei?» risposto dal codice, risposta fissa al sì nel seguito; seguito non salvato o che chiede uno strumento → `annulla_via`; «a che punto sei?» dal codice solo fuori dal seguito; «Vado?» tagliato ridetto in coda (`_con_vado`), `_annulla_via` su pausa ed errore del seguito; senza schermo «Vado?» sempre ultimo (`_piano_col_vado`, `testo_tts_col_vado`), `RISPOSTA_VIA_SEGUITO_FIRMA`; `_CHIEDE_AVANZAMENTO` solo con complementi sui compiti; niente anticipo sulla frase col «Vado?».
- `modules/sottofondo/__init__.py`: `avanzamento()` (passi fatti, percentuale, coda, ultimo finito), passi in `/coda`.
- `tests/test_unit_kernel.py`: T105V1a–h, T105a adattato.
- `tests/test_unit_voice_server.py`: 10 test V1 (helper `_voce_a_pezzi` con `finale_extra`, `kernel_out`, `via_annullato`).
- `.claude/agents/memoria_revisore.md`: righe #1047-S … #1058-S.
- `reports/stato_progetto.md`: riga priorità V1-V5 e riga del ramo; `reports/roadmap.md`: V1 «fetta 1 in corso».
- `reports/ultimo_report.md`, `reports/handoff.md`, `reports/diff_sessione.md`: report di fine task.

Nota: questo file si riscrive a ogni sessione; la storia completa sta in git.
