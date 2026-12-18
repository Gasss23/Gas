# Diff di sessione — 2026-12-18 — tetto giornaliero di consumo della voce (PR #526)

File toccati (`git diff --stat 1bec0e71..HEAD`, base = main dopo il merge della #524):

- `modules/voice/tetto.py` (nuovo): due conti al giorno (caratteri a ElevenLabs, trascrizioni a Groq) con tetti da variabile d'ambiente, spenti di default; lucchetto di file e scrittura atomica; si chiude col conto illeggibile; il conto riparte a ogni giorno diverso da oggi.
- `modules/voice/tts.py`, `modules/voice/stt.py`: rifiuto senza chiamata (429) a tetto raggiunto.
- `modules/gate/gate.py`: `.gas_voce_uso` vietato in lettura e scrittura (livello 3).
- `tests/conftest.py`: tetti spenti e conto finto in tutte le suite pytest.
- `tests/test_unit_voice_tts.py`, `tests/test_unit_voice_stt.py`, `tests/test_unit_gate.py`: test del tetto e del divieto.
- `.gitignore`: file del conto, temporanei e lucchetto.
- `.claude/agents/memoria_revisore.md`: righe #1057, #1058, #1059.
- `reports/roadmap.md`: R8, meccanismo del tetto fatto.
- `reports/stato_progetto.md`: #524 tra le mergiate con le note del bot, ramo nuovo tra le aperte.
- `reports/ultimo_report.md`, `reports/handoff.md`, `reports/diff_sessione.md`: report di fine task.

Nota: questo file si riscrive a ogni sessione; la storia completa sta in git.
