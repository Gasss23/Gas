# R7 fetta 5 — piano scritto dal modello (sotto-chat di M1, 2026-11-29)

**Oggi.** Un compito in sottofondo gira in un solo turno del cervello forte. Dopo un crash la
ripresa sa solo quali strumenti erano stati usati (`<id>.passi`), non a che punto del lavoro
era arrivato.

## Cosa cambia

1. **Il piano prima di cominciare.** Nel processo in sottofondo, prima del turno vero, il kernel
   fa un turno «effimero» col solo cervello forte (`GasKernel.piano_sottofondo`): nessuno
   strumento offerto, niente traccia nella storia, e la conversazione salvata non entra (il
   piano nasce dal solo compito: niente eco di testi letti da fuori, perché il piano torna nel
   prompt di ogni ripresa). Risposta attesa: da 1 a 6 righe «1. …».
2. **Tetti.** Al massimo 6 passi, 150 caratteri a passo; dalla risposta si leggono al massimo
   4000 caratteri. Righe che non sono passi numerati: scartate. Niente passi validi → niente
   piano.
3. **Dove sta.** `.gas_sottofondo/<id>.piano` (JSON, 0600, scrittura atomica come gli altri
   file del compito; mai negli argomenti del processo). Si cancella con il compito
   (stessa pulizia di `.passi` e `.ferma`).
4. **I passi fatti.** Nuovo strumento `segna_passo(passo, esito)`, offerto SOLO nel processo in
   sottofondo e solo se c'è un piano. Argomenti: un numero e «fatto»/«fallito», nient'altro (il
   cancello nega argomenti liberi; nel diario solo quei due valori). Cancello: SAFE
   (scrive solo lo stato del piano del compito in corso).
5. **La ripresa.** Il prompt della ripresa riporta il piano con lo stato di ogni passo e dice
   da quale ripartire (il primo non segnato). Il piano non si riscrive: si riusa quello salvato.
   Un compito ripreso che aveva già usato strumenti senza piano resta senza piano (come oggi).
6. **L'avviso finale.** Su Telegram una riga in più: passi riusciti, non riusciti, non segnati
   (numero e prime parole), anche negli avvisi di chiusura (tetto di tempo, crash senza riprese,
   fermato). La risposta si accorcia quanto serve per stare nei 1000 caratteri dell'avviso,
   misurati come li misura Telegram, dopo che gli invisibili diventano «<U+XXXX>» (R-888R7-1:
   oltre, si taglia la coda invece di perdere l'avviso; vale per ogni avviso del sottofondo).
   Dai passi escono gli stessi invisibili che Telegram renderebbe visibili (R-888R7-2).

## Fail-safe e confini

- Piano non scritto (forte spento, tetto, risposta vuota o senza passi, errore): il compito va
  avanti come oggi, senza `segna_passo`. Mai un crash (§9).
- Il piano lo scrive solo il forte: `cervello="forte"` + turno effimero = solo `claude-cli`
  nella cascata (regola dei modelli, CLAUDE.md §2). Senza forte niente piano, mai un gratuito.
- `GAS_SOTTOFONDO_PIANO=0` spegne il piano (default acceso).
- Chi non usa il sottofondo: niente cambia (strumento mai offerto fuori dal processo in
  sottofondo, negato se chiamato lo stesso).
- Il piano è testo del modello: nel prompt va marcato come traccia di lavoro, non come ordine
  dell'operatore. Nasce dal compito più i pin del messaggio system (come ogni turno), mai dalla
  conversazione salvata; poi entra nella storia condivisa insieme al turno vero, come il compito.

## Limiti dichiarati

- Un `segna_passo` da solo in una risposta consuma una delle 10 chiamate del turno: il prompt
  chiede di segnarlo insieme agli altri strumenti.
- I passi li segna il modello: un passo dimenticato risulta «non segnato», non «fatto».
- `segna_passo` è SAFE anche a finestra contaminata (R-888R7-4): una pagina letta può far
  segnare «fatto» un passo che non lo è; alla ripresa quel passo non si rifà e l'avviso lo dà
  per riuscito. Non è un'azione verso l'esterno (il modello potrebbe dire il falso anche nella
  risposta finale) e alla firma ogni passo chiederebbe una firma.
- Costo (R-888R7-5): almeno una chiamata in più al forte per compito (il piano), più quella che
  consuma un `segna_passo` arrivato da solo (di solito l'ultimo). Tutto dentro il tetto del
  giorno e dentro il tetto di tempo del compito (il timer è già armato). Bot #426 V-1: con
  meno del 10% del tetto del forte rimasto (o il conto illeggibile) il piano non si scrive,
  così non lascia fermo il compito vero (`GasKernel.PIANO_MARGINE_TETTO`).
- Con `GAS_SOTTOFONDO_PIANO=0` non si scrive né si usa un piano; gli avvisi di chiusura
  riportano comunque i passi di un piano già salvato prima dello spegnimento.

## Test

Unitari del modulo (lettura del piano, tetti, file 0600, segna_passo, ripresa, avviso, pulizia,
interruttore) e round-trip agentico col kernel vero e il forte finto: piano → strumento →
`segna_passo` → risposta finale, il ciclo non si ferma dopo la prima chiamata (CLAUDE.md §7).
