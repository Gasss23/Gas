# Diff della sessione — ingresso di `claude -p` reso inerte (2026-12-22)

| File | Cosa è cambiato | Perché |
|---|---|---|
| `brains/claude_cli.py` | `_inerte` (regex `(?<!\w)@(?=\S)` → «＠») dentro `_senza_codice`, «@» tolta anche in `_attributo`; `_di_nuovo_chiocciola` su testo, argomenti e anticipo; frase nel file di sistema | Fetta di sicurezza (verifica esterna sulla #545) |
| `tests/test_unit_claude_cli.py` | 12 test nuovi | Copertura |
| `.claude/agents/memoria_revisore.md` | Righe #1080-L, #1083-L | Memoria del revisore |
| `reports/bacheca.md`, `reports/stato_progetto.md` | Riga in bacheca, PR aperta | Coordinamento e stato |
| `reports/ultimo_report.md`, `reports/handoff.md`, `reports/diff_sessione.md` | Log di sessione | Fine fetta |
