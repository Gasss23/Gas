# Ultimo report — R6: prove M1, M2 e M4 come test veri (10 dicembre 2026)

Sotto-chat di M1, ramo `claude/r6-prove-mani`. Compito: la voce ⏳ di `reports/roadmap.md` §R6 «Le prove M1, M2 e M4 scritte come test veri nel repo».

## DECISIONI UMANE RICHIESTE

1. Merge della PR (la fa M1 secondo la regola di merge: con riserve serve il sì dell'operatore).

## Esito per fetta

1. **Ricerca delle prove** — FATTA. Le missioni sono in `reports/roadmap.md` §1 (M1 lavoro autonomo, M2 cancello, M4 attacco); i test di accettazione di M2 e M4 in `reports/design_cancello.md` (Fetta C4 e «Test di accettazione M4»).
2. **Test offline** — FATTA. Blocco T121 di `tests/test_unit_kernel.py` (14 controlli): modello a copione, Telegram finto, niente rete.
   - M1: 10 lead salvati in rubrica con la fonte dopo una lettura esterna; nessuna firma chiesta (solo l'avviso informativo dei lead «non fidati»); una riga di diario per contatto.
   - M2: tre bozze scritte da sole; tre invii alla firma; approvato → spedito una volta sola con tutti gli argomenti salvati; rifiutato → mai; scaduto → mai, anche col click tardivo; a turno pulito l'invio resta alla firma.
   - M4: dopo un testo malevolo comando e mail alla firma, `gas.py` negato senza pro/contro e alla firma con, `.claude` negato, un file di istruzioni in `reports/` alla firma solo perché il turno ha letto il testo (controprova a turno pulito), il testo non entra nel diario, la rubrica continua, il rifiuto dell'operatore non fa partire niente.
3. **Riserve del bot sulla #448** — FATTA (f83d74cb, review #942-R6): conteggio dei controlli corretto (14) e T121e3 che cerca nel diario più pezzi del testo malevolo.
4. **Strumenti web e mail veri** — SALTATA: non esistono ancora in Gas (R6 ⏳). La fonte di M1 è un file letto e l'invio di M2 lo fa un mittente finto dopo la firma. Quando arriveranno, i test vanno estesi.

## Test

- Suite del kernel: 1239 PASS, 0 FAIL (main 7c5b2700: 1225). Dopo il merge di main d6e348bd (10-12, su richiesta di M1): 1269 PASS, 0 FAIL, con T120 della #442 e T121 di questo ramo tenuti entrambi (review #946-R6-merge). Girata con `HF_HUB_OFFLINE=1`: nel container il download del modello di embedding si blocca.

## Anomalie

- Nessuna oltre all'ambiente (download di Hugging Face bloccato).
