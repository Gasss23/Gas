# Diff di sessione — 2026-12-18 — buongiorno a voce (PR #520)

File toccati (`git diff --stat 87a7faab..HEAD`, base = main dopo il merge della #517):

- `modules/voice/buongiorno.py` (nuovo): frase del buongiorno (firme in attesa, compiti in sottofondo; solo numeri e frasi fisse), una volta al giorno con segno dopo la consegna, interruttore `GAS_VOCE_BUONGIORNO`.
- `modules/voice/server.py`: innesto in `_compiti_finiti` (saluto davanti ai compiti finiti, calcolato una volta per richiesta) e in `_segna_finiti_letti` (segno dopo la consegna).
- `tests/test_unit_voice_server.py`: 8 test del buongiorno.
- `tests/conftest.py`: buongiorno spento nelle suite pytest.
- `.gitignore`: il file del segno.
- `.claude/agents/memoria_revisore.md`: righe #1046, #1047.
- `reports/stato_progetto.md`: #517 tra le mergiate, #518/#519/#520 tra le aperte, riserve (#520, bot e verifica esterna della #519), nome giusto del servizio launchd della voce (`com.gas.voce.server`), passi sul Mac.
- `reports/bacheca.md`: riga per la chat voce.
- `reports/ultimo_report.md`, `reports/handoff.md`, `reports/diff_sessione.md`: report di fine task.

Nota: questo file si riscrive a ogni sessione; la storia completa sta in git.
