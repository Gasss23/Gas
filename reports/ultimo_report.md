# Ultimo report — Bot: riserve minori (15 dicembre 2026)

Sotto-chat di M1, ramo `claude/bot-riserve-minori` da main d1297918, PR #480. Compito (M1, 15-12): le riserve minori aperte della mia area. Questa PR copre il bot; il backup va in una PR separata.

## DECISIONI UMANE RICHIESTE

1. Merge della PR #480: tocca la macchina del bot (check neutral), quindi lo decide l'operatore.
2. Restano aperte voci che toccano la regola di merge e quindi le decide l'operatore: la lista bianca di `merge_autonomo` e i quadratici preesistenti della #446, che sono fail-closed. R-161-1 va in una PR piccola a parte.

## Esito per fetta

1. **Mutanti della regex rifattibili da fuori (verifica esterna #476, V-2)**: FATTA (d12956a4). Le righe di prova ora sono costanti di modulo, `_FORME_TOLTE` e `_FORME_BLOCCANTI`. `test_mutanti_della_regex_si_vedono` prova 11 mutanti costruiti dal pattern vivo. È stata aggiunta la riga «Nessun finding ALTA o MEDIA?».
2. **Grassetto e NBSP nel filtro (bot sull'head finale della #476, V-1, R-984BOT-1)**: FATTA. Il filtro ora toglie anche «**1.** Nessun…», «1. **Nessun…**» e le righe con NBSP in testa.
3. **«Cerca di più» nel prompt (verifica esterna #473, V-2)**: FATTA.
4. **Come riconoscere il proprio check (#974-BOT, cosmetica 1)**: FATTA.
5. **Commento sulla linearità (bot #476, V-1 COSMETICA)**: FATTA.

## Test

- verifica_bot + gasmerge: main d1297918 1051 passed → ramo 1066 passed (+15). YAML valido.
- Review:
  - #984-BOT: APPROVATO CON RISERVE. R-984BOT-1 e R-984BOT-2 chiuse.
  - #985-BOT: APPROVATO CON RISERVE. R-985BOT-1 è una COSMETICA sui test, nello stato: le opzioni nuove U+202F in testa e U+00A0/U+202F/`_` dopo il numero non hanno un caso di prova.

## Anomalie

- La fetta era pronta prima del merge della #477. L'ho tenuta come patch nella scratchpad per non bloccare il commit della #477 col gate di review, poi l'ho riapplicata sopra main d1297918; la riga di memoria #984-BOT è stata ripresa con un cherry-pick.
