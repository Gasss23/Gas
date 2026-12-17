# DIFF SESSIONE — 2026-12-15 — R4: riserve minori del backup cifrato (PR #482)

Questo file si riscrive a ogni sessione: la storia completa è in git. Base: origin/main d441e4d4 (il ramo è nato da d1297918, poi riallineato con 00d827c5 e f560ea84).

- `modules/backup/cifrato.py`. Riserve minori del backup cifrato:
  - `_avvisa_se_resta`: avviso se la cartella di lavoro resta, anche quando un segnale interrompe il `rmtree`;
  - `_togli_provvisorio_orfano`;
  - `_cartella_lavoro` riporta a 0700 una cartella troppo aperta, con fstat e fchmod;
  - `_esci` guarda i gestori installati;
  - la nota delle regole illeggibili dentro «nessun file da salvare»;
  - il commento S470-1 in `_prepara`.
- `tests/test_unit_backup_cifrato.py`: 11 test in più (70 → 81).
  - Test nuovi: le regole come collegamento, il ripristino con un collegamento, unlink e `rmtree` che falliscono insieme, l'avviso dopo un segnale, la riparazione a 0700 e il suo arresto quando la cartella cambia, l'orfano, i segnali durante la registrazione, il gestore di chi ci chiama.
  - Test più stretti: R-983R4-1, R-954R4-1 e R-954R4-2.
- `.claude/agents/memoria_revisore.md`: righe e lezioni delle review #985-R4 e #986-R4, più l'unione col lato di main nel merge della #468.
- `reports/stato_progetto.md`: le riserve chiuse dalla #482 al merge, le tre cosmetiche R-986R4 aperte, #468 e #484 tra le mergiate, le PR aperte ricontrollate (#481-#485), i verdetti su 9121bba6 e le 4 BASSE del secondo passaggio di M1.
- `reports/ultimo_report.md`, `reports/handoff.md`, `reports/diff_sessione.md`: log di sessione della #482.
