# Ultimo report — Bot: riserve minori e falso rosso della #479 (15 dicembre 2026)

Sotto-chat di M1, ramo `claude/bot-riserve-minori`, PR #480. Compiti (M1, 15-12):
1. le riserve minori aperte del bot;
2. poi, su segnalazione della chat del riallineamento, il falso rosso del bot sulla #479, «con un test, nella #480 se si riesce».

## DECISIONI UMANE RICHIESTE

1. Merge della PR #480: tocca la macchina del bot (check neutral), quindi lo decide l'operatore.
2. R-991BOT-1 BASSA, preesistente: una riga che non comincia con «VERIFICA ESTERNA» può nascondere un titolo dopo `<br>`, `</p>` o `\r`. Con un titolo APPROVATO e nessun finding, oggi dà merge autonomo sì.
   - Tocca la regola di merge: se chiuderla, e come, lo decide l'operatore.
   - Proposta del revisore: in `merge_autonomo` «no» se il testo contiene `\r` seguito da testo o un tag HTML.
   - Stessa famiglia: «V-1 (ALTA)» con altri prefissi prima di FINDING.
3. Restano aperte anche la lista bianca di `merge_autonomo` e i quadratici preesistenti della #446, che sono fail-closed. R-161-1 va in una PR piccola a parte.

## Esito per fetta

1. **Mutanti della regex rifattibili da fuori (verifica esterna #476, V-2)**: FATTA (d12956a4).
2. **Grassetto e NBSP nel filtro (bot #476, V-1, R-984BOT-1)**: FATTA (d12956a4).
3. **«Cerca di più» nel prompt (verifica esterna #473, V-2) e come riconoscere il proprio check (#974-BOT, cosmetica 1)**: FATTA (d12956a4).
4. **Falso rosso della #479 su 032a780e**: FATTA (a8002cb9).
   - Il bot leggeva «- Verifica esterna #478 V-1 (…): VERO» come un titolo fuori formato e dava «verdetto ambiguo».
   - Ora si esenta solo la forma a lista bianca: «verifica esterna #N» (o «PR #N», o «su <sha>»), un id di finding, una parentesi facoltativa, «: VERO», «: FALSO» o «: PARZIALE».
   - Una guardia in testa su tutta la riga rifiuta le parole di esito, un `\r` seguito da testo e i tag HTML.
   - Con una gravità ALTA o MEDIA nella riga, la citazione resta un titolo.
   - Con una citazione, `merge_autonomo` dice sempre no.
   - Il verdetto vero della #479 è diventato una fixture.
5. **La V-2 della #476 (macchina del bot)**: FATTA (punto 1).
6. **R-991BOT-1 e la regola di merge sui titoli nascosti fuori dalle citazioni**: DEFERITA. È una decisione dell'operatore (vedi sopra).

## Test

- verifica_bot + gasmerge: 1051 passed su main (d1297918, uguale a ffa92163, solo documenti), 1115 passed sul ramo (+64).
- Review:
  - #984-BOT e #985-BOT: APPROVATO CON RISERVE (primo commit).
  - Falso rosso della #479:
    - #986-BOT e #987-BOT: BOCCIATO (R-986BOT-1 ALTA, R-987BOT-1 MEDIA), chiuse;
    - #988, #989, #990 e #991-BOT: APPROVATO CON RISERVE. R-988BOT-1, R-989BOT-1 e R-990BOT-1 sono chiuse; R-988BOT-2, R-991BOT-1 e R-991BOT-2 BASSE e le cosmetiche sono nello stato.

## Anomalie

- La correzione ha richiesto sei giri di review: ogni giro trovava un'altra forma della stessa classe, cioè un a capo che GitHub disegna e la regex non vede.
  - Si è chiusa con una sola guardia su tutta la riga.
  - Resta fail-safe sul merge: con una citazione il merge autonomo è sempre no.
- Main si è mosso durante la fetta (#468, solo documenti, ffa92163). Il ramo è riallineato con 5f10e274:
  - stato e memoria uniti;
  - log di sessione del ramo tenuti.
- Bot su 78ff7991: failure «verdetto ambiguo», un falso rosso della stessa famiglia della #479.
  - Il verdetto vero è APPROVATO CON RISERVE con una V-1 BASSA: la lista bianca è più stretta delle forme che il bot scrive.
  - Il bot però cita quelle forme come esempi tra «», e `_RIGA_TITOLO` le legge come titoli.
  - Rimedio: un commit nuovo, questo fine-task, che porta nello stato anche i verdetti di 78ff7991 e quelli della #482 su 9121bba6.
  - Le correzioni possibili, cioè la forma fissa nel prompt oppure parentesi annidate e «» ammesse, vanno in una fetta dopo.
- Main si è mosso ancora con la #484 (solo documenti, d441e4d4): ramo riallineato con 1b134864, stato unito, log di sessione del ramo. Nello stato c'è anche il verdetto del bot su 88e455d3: neutral, APPROVATO CON RISERVE, con due BASSE. La V-2 la chiude la #485.
