# Ultimo report — Bot: R-991BOT-1 e forma fissa delle citazioni (15 dicembre 2026, PR #485)

Sotto-chat di M1, ramo `claude/bot-citazioni-r991` da main ffa92163 (riallineato a d441e4d4), PR #485. Compito (M1, 15-12, dopo la #480): la forma fissa delle citazioni nel prompt, R-991BOT-1 (chiusura decisa da M1, dal lato prudente) e il test sull'uid dell'orfano del backup. Poi M1 ha aggiunto 4 BASSE del suo secondo passaggio sulla #482.

## DECISIONI UMANE RICHIESTE

1. Merge della PR #485: tocca la macchina del bot (check neutral), quindi lo decide l'operatore.

## Esito per fetta

1. **R-991BOT-1**: FATTA (e18143b8, più f1bd0f7b per la V-1 del bot). `merge_autonomo` dice no se il testo GREZZO contiene:
   - `\r`, VT, FF, NEL, U+2028 o U+2029 seguiti da testo;
   - un commento HTML;
   - un tag che va a capo, aperto o chiuso.

   Il sì del bot non cambia. I segnaposto come `<file>` restano ammessi: sui 290 verdetti veri delle PR 400-482, la regola sul solo `<lettera` avrebbe tolto il merge autonomo al verdetto pulito della #459.
2. **Forma fissa delle citazioni nel prompt** (V-2 del bot sulla #480): FATTA (e18143b8).
   - I finding passati si citano come "V-1 della verifica esterna #478", mai a inizio riga, nemmeno dopo segni o tra virgolette.
   - Niente `<br>` o `<p>`.
   - Un test controlla che nessuna riga del prompt sembri un titolo (R-992BOT-1).
3. **Test sull'uid dell'orfano del backup**: DEFERITA. `_togli_provvisorio_orfano` arriva con la #482, non ancora mergiata. Andrà in una PR dopo il suo merge.
4. **4 BASSE del secondo passaggio di M1 sulla #482**: DEFERITA. Stessa PR del punto 3, dopo il merge della #482:
   - un SIGTERM tra `signal.signal` e `prima[sg]`;
   - avviso nel ripristino;
   - test mancanti;
   - una riga di docstring lunga.

## Test

- verifica_bot + gasmerge: 1051 passed su main (ffa92163, e d441e4d4 è solo documenti), 1103 passed sul ramo (+52). YAML valido.
- Mutanti uccisi:

  | Mutante | Test falliti |
  |---|---|
  | senza controllo | 13 al #992, 43 con i casi per tag |
  | controllo dopo la pulizia | 5 |
  | senza gli a capo strani | 7 |
  | `\r` qualsiasi | 2 |
  | senza commenti | 2 |
  | senza chiusure | 2 |
  | senza `\b` | 1 |
  | senza ul, senza h[1-6], senza details | 1, 2, 1 |
  | prompt con una riga-titolo | 1 |
  | senza il secondo controllo, sul testo pulito | 2 |

- Review:
  - #992-BOT: APPROVATO CON RISERVE. R-992BOT-1 BASSA è chiusa nel delta.
  - #993-BOT: APPROVATO.
  - #994-BOT: APPROVATO. È il delta sulla V-1 del bot su 32681e82: un tag spezzato da un invisibile; ora il controllo gira anche sul testo pulito.

## Anomalie

- Main si è mosso con la #484 (solo documenti, d441e4d4) e la PR era in conflitto nei report (V-1 MEDIA della verifica esterna). L'ho riallineata con 7b2cc863: stato unito, log di sessione del ramo tenuti.
- Un `cp` per i mutanti ha scritto per errore una copia di `scripts/bot_esito.py` in `/home/user/be992.bak`, fuori dal repo. L'ho tolta subito.
