# Diff della sessione — 2026-12-17 — Firme a voce: riserve basse della #489

Ramo `claude/voce-firme-basse`, base origin/main 57bb9871. Si riscrive a ogni sessione; la storia completa sta in git.

- `modules/telegram/bot.py`:
  - la firma a voce la chiude solo il suo mittente (`prendi_di`/`togli_di`);
  - risposta di ripiego dopo `resolve_approval`;
  - «Procedi» senza firma né richieste in coda non tocca la domanda «sì»;
  - filtro del testo letto a voce: domini, email, alfabeto.
- `tests/test_unit_telegram_voce.py`: test nuovi su:
  - altro membro (testo, foto, vocale non capito);
  - esito illeggibile;
  - spia su `conferma_annullo`;
  - domini, email e omoglifi;
  - casi italiani che restano rileggibili.
- `reports/design_cancello.md`: §4g aggiornata.
- `reports/roadmap.md`: R8, riga di ElevenLabs corretta e riga delle firme a voce.
- `reports/stato_progetto.md`: #487 e #489 tolte dalle PR aperte, riserve della #489 aggiornate.
- `reports/ultimo_report.md`, `reports/handoff.md`, `reports/diff_sessione.md`: report di fine task.
- `.claude/agents/memoria_revisore.md`: righe #998, #999 e #1000.
