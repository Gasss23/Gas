# Ultimo report — CI: unit-suite su ubuntu-24.04 (10 dicembre 2026)

Sotto-chat di M1, ramo `claude/ci-runner-fissato`, PR #450. Compito urgente di M1: sbloccare la CI.

## DECISIONI UMANE RICHIESTE

1. Merge della PR #450: tocca `.github/` (macchina del bot), quindi `verifica-bot` dà `neutral` e il merge lo decide l'operatore. Si mergia con `unit-suite` verde sul ramo e «Image: ubuntu-24.04» nel log.
2. R-939CI-2: `verifica-bot.yml` installa socat e ripgrep via apt su `ubuntu-latest`, esposto allo stesso guasto. È la macchina del bot: decide l'operatore se fissare anche lì.

## Esito per fetta

1. **Diagnosi** — FATTA. Su alcuni runner `ubuntu-26.04` con immagine 20261207.23.1 il file delle sorgenti apt è vuoto (actions/runner-images#15501). `playwright install --with-deps chromium` esce con 100 e cadono le suite voce e web. Il guasto è a intermittenza, non su tutti i runner (prima avevo scritto a M1 «tutte le PR»: corretto).
2. **Correzione** — FATTA (58541dc0, 43a5a13f). Il job `unit-suite`, l'unico che installa Chromium, gira su `ubuntu-24.04`, per cui il passo di bubblewrap è già scritto. Il nome del check non cambia, nessun `paths-ignore`.
3. **Bacheca e stato** — FATTA. Notizia in `reports/bacheca.md`; voce aperta in `reports/stato_progetto.md` per tornare a `ubuntu-latest` quando la issue è chiusa.

## Test

- Nessun codice del motore toccato. La prova è la run CI del ramo (§6 dell'handoff).
