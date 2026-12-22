# Diff della sessione — latenza voce, fetta 1 (2026-12-22)

| File | Cosa è cambiato | Perché |
|---|---|---|
| `brains/claude_cli.py` | `_ProcessoPronto` (processo `claude -p` avviato prima della chiamata, solo a voce), ingresso `--input-format stream-json`, system prompt di Gas nel blocco `<sistema_gas_CODICE>` in testa all'ingresso, tentativo a freddo se il pronto muore senza uscita, `pronto=si/no` nel log dei tempi | Avvio a freddo a ogni turno a voce |
| `tests/test_unit_claude_cli.py` | 19 test nuovi (`claude` finto come processo vero) | Copertura del pre-avvio e delle riserve |
| `.claude/agents/memoria_revisore.md` | Righe #1071-L, #1072-L, #1073-L | Memoria del revisore |
| `reports/bacheca.md` | Riga sui file toccati | Coordinamento con la chat voce (#542) |
| `reports/stato_progetto.md` | PR aperta e riserve (chiuse) | Stato |
| `reports/ultimo_report.md`, `reports/handoff.md`, `reports/diff_sessione.md` | Log di sessione | Fine fetta |
