# Diff della sessione — 2026-12-10 — PR #452 (R4): seconda verifica di sicurezza e correzione del ripristino

> Si riscrive a ogni sessione; la storia completa sta in git. Il diff qui sotto è quello dell'intero ramo rispetto a main (BASE dopo il merge di main = 564788b8). In questa sessione sono cambiati solo i file segnati con **(oggi)**.

| File | Cosa è cambiato | Perché |
|---|---|---|
| `modules/backup/cifrato.py` **(oggi)** | Il ripristino lavora su una copia privata dell'immagine, chiede `hdiutil isencrypted` e rifiuta le copie non cifrate o con collegamenti simbolici | Seconda verifica claude.ai #452 (MEDIA e BASSA), R-933R4-1/2 |
| `tests/test_unit_backup_cifrato.py` **(oggi)** | Finto `hdiutil` che riconosce i dischi dal contenuto; test per non cifrata (3 guasti), collegamenti, file scambiato; da 24 a 30 test | CLAUDE.md §7, i test nuovi falliscono sul codice di prima |
| `reports/setup_backup_cifrato.md` **(oggi)** | Ripristino mai in iCloud, Scrivania o Documenti; doppio clic senza password = copia sostituita; cosa fare con i collegamenti (chiavi e dati esposti); Limiti aggiornati | Seconda verifica claude.ai #452, R-934R4-1 |
| `reports/stato_progetto.md` **(oggi)** | Riga R4 con la seconda verifica, cosmetiche #934; #440 e #450 segnate mergiate (dal merge di main) | Istituzione A |
| `.claude/agents/memoria_revisore.md` **(oggi)** | Review #933-R4, #934-R4 e quella del merge, più le righe di main al merge | Memoria del revisore |
| `reports/ultimo_report.md`, `reports/handoff.md`, `reports/diff_sessione.md` **(oggi)** | Report di fine task | `/fine-task` |
| `modules/backup/__init__.py`, `gas.py`, `.github/workflows/ci.yml`, `reports/roadmap.md` | Backup cifrato, comando `gas backup cifrato/ripristina`, passo CI, voce R4 | Sessioni R4 precedenti (invariati oggi) |
