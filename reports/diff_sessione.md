# Diff della sessione — latenza voce, fetta 2 (2026-12-22)

| File | Cosa è cambiato | Perché |
|---|---|---|
| `clients/voice/ascolto.py` | `suono_sentito`, `suona_senza_aspettare`, `sentito_dall_ambiente`; `Ascolto(sentito=...)` chiamato in `turno()` prima dell'invio | Primo suono entro 1 s dalla fine della frase |
| `tests/test_unit_voce_ascolto.py` | 20 test nuovi (anche il collegamento in `main`) | Copertura |
| `scripts/voce/LEGGIMI.md` | Riga di `GAS_ASCOLTO_SENTITO` nella tabella delle regolazioni | Guida dell'operatore (V-4 della verifica esterna) |
| `.claude/agents/memoria_revisore.md` | Righe #1074-L, #1075-L, #1078-L, #1079-L | Memoria del revisore |
| `reports/bacheca.md`, `reports/stato_progetto.md` | Riga in bacheca, PR e riserve | Coordinamento e stato |
| `reports/ultimo_report.md`, `reports/handoff.md`, `reports/diff_sessione.md` | Log di sessione | Fine fetta |
