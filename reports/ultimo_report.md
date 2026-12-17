# Ultimo report — 2026-12-15 — R6, riserve minori della memoria (#463, #467)

## Esito

FATTA. Ramo `claude/r6-riserve-minori` da main `79d2d668`, riallineato a main `d1297918`; PR #481 (https://github.com/Gasss23/Gas/pull/481) con l'etichetta `verifica`. Richiesta di M1 del 15-12: le riserve minori ancora aperte della memoria R6, senza toccare la decisione 9.

## Cosa ho fatto

1. **Tipi del pin solo noti** (R-930CN-2, R-957CN-1): una riga del diario mostra il suo tipo solo se è uno strumento offerto al modello (anche quelli dei soli turni di sottofondo o a testo) o un tipo del kernel e dei moduli; un nome inventato diventa «azione». Uno strumento chiamato come un tipo dei moduli (notte, crm_conversione, sospetto_*) è riservato.
2. **Esito solo dal kernel** (R-930CN-3, bot #447 V-1, #467 punto 4): l'etichetta è il tag subito dopo il separatore « | » del kernel, solo per le righe degli strumenti; [IN ATTESA] è riconosciuto. Le barre «|» negli argomenti si scrivono «¦» nel diario. Un'azione parcheggiata alla firma scrive [IN ATTESA] per ogni strumento, dal segnale del cancello e mai dal testo dell'output.
3. **contatto_id nel diario dei lead**: le righe di salva_contatto e imposta_stato_contatto riusciti portano l'id del lead, così `ricorda(contatto=...)` ritrova la storia anche quando nel diario la chiave è solo la sua lunghezza.
4. **Piccole**: U+FFFC fuori dal pin; segno «non fidato» anche sulla lapide scritta; nota giusta quando la rubrica è letta e il puntatore va verso un id assente; schema di ricorda con «blocco MEMORIA»; test dell'email oltre 80 caratteri e della catena di 11 lapidi.
5. Test T126a-f (con round-trip §7), T70g, T125a; aggiornati T21a, T21b2, T22g, T115b2, T124k. Review #985-CN e #986-CN APPROVATO CON RISERVE (BASSE, chiuse nella stessa fetta), #987-CN APPROVATO. Kernel 1365 (base 79d2d668) → 1378 PASS, 0 FAIL (+13); dopo il merge di main con #478 e #477 (review #988-CN-merge): 1380 PASS (main 1367 + 13). CRM e notte 520 passed; backup e voce 152 passed.

6. **Secondo passaggio di sicurezza di M1 sulla #481**: OK; corretta la MEDIA-BASSA (nelle righe col nome riservato un argomento «[OK]» falsava l'esito; test in T126a e round-trip in T126c; review #989-CN APPROVATO). Le due BASSE di M1 e la BASSA del bot su 50c3aa1c nello stato. Bot su 8cf5b9d6 V-1 BASSA: non riproducibile per il nome esatto, tenuta come irrigidimento (tutti i nomi «tool_nome_riservato» rimappati; review #990-CN). Kernel 1382 PASS.

## Cosa deve fare M1 / l'operatore

1. M1: verifica esterna e merge della PR col sì dell'operatore (riserve chiuse; la decisione 9 resta all'operatore).

## Anomalie

- Restano BASSE dichiarate (stato, voce «R6 pin-campi»): R-934CN-2, R-932CN-3, Mn e Cn nel pin, `ricorda` senza filtro nel risultato, canonico risolto prima dell'UPDATE, doppione «Azione già in attesa…», righe «approvata id=N» senza contatto_id. Righe del diario vecchie: possono ancora dare un'etichetta da « | [KO]» negli argomenti (solo l'etichetta).
