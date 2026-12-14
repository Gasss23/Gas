# Ultimo report — Bot: più forme di «Nessun finding ALTA o MEDIA.» e merge autonomo «no» (14 dicembre 2026)

Sotto-chat di M1, ramo `claude/bot-nessun-finding-forme` da main a7daa949, PR #476. Compito (M1, 14-12): le due riserve BASSE del bot sulla #469, cioè la V-1 su 05e31774 (più forme della frase) e R-976BOTM-1 (test sul «no» al merge autonomo).

## DECISIONI UMANE RICHIESTE

1. Merge della PR #476. Tocca la macchina del bot (check neutral), quindi lo decide l'operatore.
2. Facoltativo, per l'operatore (macchina del bot): nel prompt del bot, con APPROVATO, chiedere «FINDING: nessuno» senza la frase. È il suggerimento della review #979-BOT e non è in questa fetta.

## Esito per fetta

1. **Più forme della frase**: FATTA (8f737e12). `_RIGA_NESSUN_GRAVE` ora accetta in più:
   - il numero d'elenco «1.» o «2)», con cifre ASCII e col suo segno;
   - gli spazi U+00A0 e U+202F;
   - «di gravità»;
   - in coda, facoltativi, «rilevato/trovato/emerso» e «in questa PR».

   Ogni altro testo sulla riga resta bloccante. La regex resta lineare.
2. **«No» al merge autonomo con la frase**: FATTA (8f737e12). `merge_autonomo` dà False se la frase sta su una riga intera, in qualsiasi punto del testo. Prima, se la frase stava prima di «FINDING:», dava True, già prima della #469. Il cambio va solo verso il «no».

## Test

- Test nuovi in `TestNessunFindingGrave`:
  - forme che non contano;
  - forme con altro testo che restano bloccanti;
  - tempo lineare;
  - «no» al merge autonomo con la frase prima e dopo «FINDING:», anche con un invisibile dentro;
  - «sì» senza la frase.
- verifica_bot + gasmerge: main a7daa949 1020 passed, ramo 1051 passed (+31: casi parametrizzati nuovi).
- Mutanti uccisi (7): numero d'elenco tolto; `[.)]` facoltativo; `\d`; desinenza facoltativa; controllo tolto da `merge_autonomo`; filtro applicato in `merge_autonomo`; ricerca sul testo con gli invisibili.
- Review:
  - #979-BOT: APPROVATO CON RISERVE. La BASSA R-979BOT-1 e due cosmetiche sono chiuse prima del commit.
  - #980-BOT: APPROVATO, con una cosmetica sul commento, che è nello stato.

- Merge di main a20f0521 (#475) il 14-12: conflitti in memoria, stato e log di sessione (regola 3). Review #981-BOT-merge: APPROVATO CON RISERVE. Kernel 1365 PASS, 0 FAIL; verifica_bot + gasmerge 1051 passed. La V-2 della verifica esterna #476 è nello stato (richiesta di M1). R-981BOTM-1, cioè i verdetti finali della #475 mancanti nello stato, è chiusa in questo fine task.

## Anomalie

- Nessuna. La lentezza di `merge_autonomo` su testi enormi (circa 3 s su 2,8 MB) c'era già su main e non nasce da questa fetta.
