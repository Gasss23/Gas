# Diff della sessione — ingresso di `claude -p` reso inerte (2026-12-22)

| File | Cosa è cambiato | Perché |
|---|---|---|
| `brains/claude_cli.py` | `_inerte` (regex `(?<!\w)@(?=\S)` → «＠») dentro `_senza_codice`, «@» tolta anche in `_attributo`; `_di_nuovo_chiocciola` su testo, argomenti e anticipo; frase nel file di sistema | Fetta di sicurezza (verifica esterna sulla #545) |
| `brains/claude_cli.py` (26-12) | Regex `(?<![A-Za-z0-9])@` | S-1 ALTA del secondo passaggio (U+001C-U+001F, U+0085 dopo la «@») |
| `reports/sonde_ingresso_cli.py` | Sonda con API finta e CLI vera | Prova rilanciabile |
| `tests/test_unit_claude_cli.py` | 12 test nuovi; poi casi a capo/tab/。/virgolette/NBSP e 3 test della strada voce della #545 | Copertura; secondo passaggio di M1 (S-2, S-3) |
| merge di `origin/main` (#545, #546) | Conflitti risolti: tenuti entrambi i gruppi di test, report del ramo | Riallineamento (S-2) |
| `.claude/agents/memoria_revisore.md` | Righe #1080-L, #1083-L, #1086-L | Memoria del revisore |
| `reports/bacheca.md`, `reports/stato_progetto.md` | Riga in bacheca, PR aperta | Coordinamento e stato |
| `reports/ultimo_report.md`, `reports/handoff.md`, `reports/diff_sessione.md` | Log di sessione | Fine fetta |
