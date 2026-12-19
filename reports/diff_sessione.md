# Diff di sessione — 2026-12-18 — tetto giornaliero di consumo della voce (PR #526)

File toccati (`git diff --stat daaad1a9..HEAD`, base = main dopo il merge della #509, entrata nel ramo col merge 8e01b3c1):

- `modules/voice/tetto.py` (nuovo): due conti al giorno (caratteri a ElevenLabs, trascrizioni a Groq) con tetti da variabile d'ambiente, spenti di default; lucchetto di file e scrittura atomica; si chiude col conto illeggibile; il conto riparte a ogni giorno diverso da oggi.
- `modules/voice/tts.py`, `modules/voice/stt.py`: rifiuto senza chiamata (429) a tetto raggiunto.
- `modules/gate/gate.py`: `.gas_voce_uso` vietato in lettura e scrittura (livello 3).
- `tests/conftest.py`: tetti spenti e conto finto in tutte le suite pytest.
- `tests/test_unit_voice_tts.py`, `tests/test_unit_voice_stt.py`, `tests/test_unit_gate.py`: test del tetto e del divieto.
- `.gitignore`: file del conto, temporanei e lucchetto.
- `.claude/agents/memoria_revisore.md`: righe #1057, #1058, #1059, #1064, #1065, #1066.
- `reports/roadmap.md`: R8, meccanismo del tetto fatto.
- `reports/stato_progetto.md`: #524 tra le mergiate con le note del bot, ramo nuovo tra le aperte; dopo i merge di main: #518/#519, #507 e #509 tra le mergiate (riserve tra le aperte, passi sul Mac per ascolto, pagina e server voce), riga doppia della #504 tolta, riserve del bot su b1265bec.
- `reports/ultimo_report.md`, `reports/handoff.md`, `reports/diff_sessione.md`: report di fine task.

- Merge di main (#503, #518, #519) nel ramo (9ccba0e1, review #1064): conflitti solo in report e memoria del revisore.
- Merge di main (#507) nel ramo (44e5e921, review #1065): conflitti solo in stato e memoria del revisore.
- Merge di main (#509) nel ramo (8e01b3c1, review #1066): conflitti solo in stato e memoria del revisore.

Nota: questo file si riscrive a ogni sessione; la storia completa sta in git.
