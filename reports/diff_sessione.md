# Diff della sessione — 2026-12-10 — R9 «piccole» (PR #454)

Si riscrive a ogni sessione; la storia completa sta in git.

| File | Cosa è cambiato e perché |
|---|---|
| `gas.py` | Nuove `_testo_eccezione` e `_attributo_sicuro`, usate negli except dei provider di `rifletti` e `run_turn`, in `_motivo_forte` e nella rete di `rifletti`. Un errore dal testo o dagli attributi difettosi non ferma più la cascata e non fa crashare la CLI (§9). Messaggio del recap non fidato più preciso. |
| `tests/test_unit_kernel.py` | T80R9a-g e T115R9a-d, con round-trip §7. Intestazione di T116 rimessa a posto. |
| `reports/roadmap.md` | R9 «Piccole»: voci chiuse e voce rimasta (R-202-1). |
| `reports/stato_progetto.md` | PR #454 e riserva R-941R9-1. |
| `.claude/agents/memoria_revisore.md` | Righe delle review #939, #940 e #941 R9. |
| `reports/ultimo_report.md`, `reports/handoff.md`, `reports/diff_sessione.md` | Report di fine task. |
