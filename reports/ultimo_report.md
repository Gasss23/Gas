# Ultimo report — 2026-11-30 — Bot di verifica: codice tra backtick nei finding minori (via stretta)

Sotto-chat di M1 (session_01FgYcG4uNEqggobeJsbmE93), ramo `claude/bot-codice-citato`, PR #429. Lavoro «fantasma» della notte del 29/11: niente merge.

## DECISIONI UMANE RICHIESTE

1. **Scegliere fra questa PR (A, via stretta, scelta di M1) e l'alternativa B «la gravità si legge dall'etichetta» (PR #424)**: toccano le stesse righe, si mergia UNA sola. Pro e contro in `reports/stato_progetto.md` (riga «Bot di verifica, falsi rossi del classificatore») e nella descrizione della PR.
2. Il file è nella macchina del bot: check `verifica-bot` neutral, il merge lo decide l'operatore (CLAUDE.md §10).

## Esito per fetta

- **A — via stretta**: FATTA. In un finding `V-n (BASSA|COSMETICA)` con la stessa gravità nel campo strutturato, il codice tra backtick (una riga, al massimo 80 caratteri) non conta come gravità. Le «…» restano come prima, le virgolette dritte e alte non si esentano (#342), dopo il primo id di finding sulla riga non si esenta più niente. Zero test esistenti cambiati. Revisore #890-BOT (R-890-1/2/3: backtick accoppiati male dopo un tratto scartato, tratti dopo un altro id, test delle parentesi) → #891-BOT (R-891-1/2: backtick di fila, test delle parentesi) → #892-BOT (R-892-1: backtick con la barra, tag HTML, link) → **#893-BOT APPROVATO**. Dopo il primo id di finding sulla riga e con backtick «dubbi» non si esenta niente.
- **#411 (e6d30207)**: NON chiuso (limite dichiarato, fissato da un test): il bot aveva usato virgolette DRITTE.
- **#394 (73dbff1b)**: NON chiuso (decisione dell'operatore, fissato da un test).
- **B — alternativa**: PR #424, pronta e non mergiata (R-889-1 chiusa; R-894-1/2/3/4 BASSE aperte, da chiudere solo se l'operatore la sceglie).
- **C — macchina dei merge in `MACCHINA_BOT`**: PR #428 (V-1 MEDIA della verifica esterna #419; priorità di M1).

## Anomalie

- Il bot ha dato failure «finding MEDIA» sulla #429 (ac84b3da) con un verdetto di sole BASSE: «come bloccante» minuscolo in V-2 (BASSA). È un falso rosso della stessa famiglia, che la via stretta non chiude e la #424 sì. NO definitivo su quello SHA: questo commit di report fa ripartire il bot. Le due note BASSE del bot sono registrate come R-429B-1 e R-429B-2 (`reports/stato_progetto.md`).
- Verifica esterna #429 (https://github.com/Gasss23/Gas/pull/429#issuecomment-7280908039): APPROVATO CON RISERVE, nessun finding ALTA/MEDIA.

- Mutante equivalente non ucciso: l'a capo dentro il backtick (il testo si divide già per righe).
- Limite cosmetico (#893-BOT): un backtick spaiato su una riga si accoppia, nel Markdown, con il primo della riga dopo dello stesso paragrafo; qui no.
- Sui 401 verdetti veri del bot (PR #300-#414) questa PR non cambia nessun esito: nessun falso rosso chiuso, nessun NO nuovo.
