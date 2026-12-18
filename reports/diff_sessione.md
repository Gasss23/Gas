# Diff di sessione — 2026-12-18 — R8 fetta 4 (client con token di sessione)

File toccati (`git diff --stat 1ec9cf8e..HEAD`):

- `clients/voice/sessione_voce.py` (nuovo): `SessioneVoce`, apertura/rinnovo/scarto della sessione, `connessione_interrotta`.
- `clients/voice/ascolto.py`: `apri_sessione`, retry su 401 in `invia_al_server` e `scarica_conferma`, scarto su connessione chiusa; `main` usa la sessione.
- `clients/voice/browser_server.py`: stessa logica nel proxy della pagina (`_proxy_voice`, `_inoltra_semplice`), `apri_sessione`.
- `tests/test_unit_voice_server.py`: test unitari e contro il server vero (fetta 4, R-1008S-1/2).
- `.claude/agents/memoria_revisore.md`: righe #1008-S e #1010-S con le lezioni.
- `reports/lavoro_parallelo.md`: permesso di fetta di M1 su `clients/voice/` e `scripts/voce/`.
- `reports/proposta_voce_sicura.md`: fetta 4 fatta, ordine di accensione.
- `reports/roadmap.md`: riga R8 aggiornata.
- `reports/stato_progetto.md`: riga del ramo con review e riserve.
- `reports/ultimo_report.md`, `reports/handoff.md`, `reports/diff_sessione.md`: report di fine task.

Nota: questo file si riscrive a ogni sessione; la storia completa sta in git.
