# Ultimo report — 2026-12-20 — proposta: comandi sul Mac in una gabbia (PR #534), con le decisioni dell'operatore

## DECISIONI UMANE RICHIESTE

1. Merge della PR #534: solo documenti (`reports/`), quindi segue la regola di merge di CLAUDE.md §10. La mergia M1.
2. Le 9 scelte del §8 sono DECISE dall'operatore il 20-12 (chat M1). Restano cinque punti aperti per M1, scritti nel §8 della proposta:
   1. installazioni dentro la copia: libere o a firma;
   2. salvavita al 20% per tutto Gas o solo per questo lavoro;
   3. protezione contro gli errori (limite di processi, tetto di memoria alto);
   4. «solo PR» coi permessi di GitHub: serve un fork di un account di Gas o la regola «Restrict updates»;
   5. le PR aperte da Gas fuori dal merge autonomo di CLAUDE.md §10, sempre al «mergia» dell'operatore (regola proposta, da confermare).

## Esito

- **Fetta 1 — proposta scritta, senza codice** (richiesta di M1 per la priorità dell'operatore del 19-12): `FATTA`. Contenuto di `reports/proposta_comandi_mac.md`:
  - com'è oggi;
  - 6 opzioni di gabbia a confronto (A-F, compresa la strada B);
  - raccomandazione: Seatbelt più un utente macOS separato, copia di lavoro fuori dalla home, sonda fail-closed (la rete, che era chiusa, è diventata filtrata con la decisione 3 del 20-12);
  - tetti;
  - chiave di arresto;
  - cosa resta a firma;
  - come Gas prova le modifiche;
  - fette successive;
  - decisioni dell'operatore.
- Letti prima: CLAUDE.md, `reports/roadmap.md` (R7, R10 e Mani alla voce F5), `reports/mani_voce_piano.md`, `reports/recinto_autonomia.md` e il codice di `run_command` in `gas.py` (allowlist vuota, bwrap, ambiente ripulito).
- `reports/stato_progetto.md`: riga della PR #534 e decisione 16. `reports/roadmap.md`: voce in R10.
- **Correzioni dal bot su ee509cf5** (failure per due riserve medie del documento): `FATTA`.
  - V-1: citati lo strumento `manutenzione` (scelta del 9/11) e la strada B; decisione 7 riformulata come conferma di quella scelta.
  - V-2: dichiarata la fuga dal gruppo di processi e corretta la frase sulla fork bomb (il tetto di CPU non la ferma); l'utente macOS separato diventa requisito della fetta che offre i comandi.
  - V-3 (bassa): decisione sulla notte collegata a «di notte solo proposte» e a «mai di notte» della manutenzione.
- **Correzioni dal bot su bc6f251b** (success, APPROVATO CON RISERVE): `FATTA`.
  - V-1 (bassa): copia di lavoro e venv di prova fuori dalla home, di proprietà dell'utente separato; la regola `sudo` copre anche l'uccisione dei suoi processi.
  - V-2 (cosmetica): riassunti allineati (6 opzioni, 9 decisioni, utente separato in roadmap e nella descrizione della PR).
- **Bot su 0c592a8d** (success, APPROVATO CON RISERVE): tre note minori per la fetta 2 (passaggio della copia all'utente separato senza un terzo permesso `sudo`, chi prepara il venv di prova, una riga del §6 dell'handoff, chiarita qui). Registrate nello stato, nessun altro giro sul documento solo per quelle (regola di M1 sulle riserve basse).
- **Merge di main** (dopo la #533, 443b7bb2): merge a7e656b0, niente rebase. I file del CRM arrivano solo da main, identici. Review #1070 APPROVATO CON RISERVE: R-1070-1 bassa (passo sul Mac per la #533, aggiunto nello stato), R-1070-2 cosmetica (ereditata da main).
- **Bot su 2c332d09** (success, APPROVATO CON RISERVE): `FATTA`.
  - V-1 bassa: «Nient'altro» nella regola `sudo` contraddiceva il passaggio della copia; ora il §2 elenca tre strade da scegliere nella fetta 2 e dice chi prepara il venv di prova.
  - V-2 bassa: il diff lo produce `git diff` dentro la gabbia (poi, con 0d302253, arriva al kernel come uscita del comando, senza aprire file della copia); il collegamento a `~/Gas` si toglie dopo la copia.
- **Bot su 8337558e** (failure per una riserva media del disegno): `FATTA`.
  - V-1 (media): il kernel gira come operatore; se aprisse un file della copia seguendo un collegamento simbolico creato nella gabbia, leggerebbe segreti o sovrascriverebbe `gas.py`. Ora il §5 ha le «Regole di sicurezza tra Gas e la copia»: il kernel non apre e non scrive mai file della copia (il diff arriva come uscita di un comando della gabbia), cartelle con id casuale create in un colpo solo. È un requisito delle fette 3-5, e la fetta 4 passa a rischio alto.
  - V-2 (bassa): diff ed esiti sono dichiarazioni; alla firma si salva l'impronta del diff, e la PR nasce solo con quella; i test contano solo nella CI.
- **Bot su 0d302253** (success, APPROVATO CON RISERVE, tre note basse e una cosmetica): `FATTA`, corrette nel documento insieme al merge di main.
  - V-1: il clone lo prepara il kernel prima del passaggio, con id casuale e senza sovrascrivere.
  - V-2: la copia la cancella l'utente separato dentro la gabbia.
  - V-3: tabella dei tetti sui processi dell'utente separato.
  - V-4: frasi dei report allineate.
- **Merge di main** (dopo la #535, f002cb19): merge caa3c75d, solo report.
- **Bot su a05a7f23** (failure per una riserva media del disegno): `FATTA`.
  - V-1 (media): un clone locale crea collegamenti fisici (hardlink) agli oggetti di `~/Gas`; dopo il passaggio all'utente separato il codice nella gabbia potrebbe riscrivere il repo vero. Ora c'è `git clone --no-local` e la regola 5 del §5 (la copia non condivide mai file con `~/Gas`, prova nella fetta 2).
  - V-2 (bassa): la cartella madre è dell'operatore e non è scrivibile dall'utente separato (regola 6).
- **20-12, merge di main** (dopo #536-#540, a92a932a): merge b3169e0b, solo report, revisore non richiesto.
- **20-12, decisioni dell'operatore sul §8** (chat M1, riportate da M1): `FATTA`, scritte nel §8 «DECISE» con le conseguenze sul disegno e i punti aperti. Tolta la richiesta all'operatore di lanciare `sw_vers`, `uname -m` e `which sandbox-exec`: i dati li ha verificati M1 (macOS 27.2.1, arm64, `/usr/bin/sandbox-exec`). Nuovo ordine delle fette: 2 gabbia, 3 strada B, 4 diff ed esito, 5 token e PR. Stato (decisione 16) e roadmap (V2, R10) allineati.
- **Note del bot su f71dceea** (success, due basse e una cosmetica: chi toglie la cartella vuota, chi misura i 2 GB, una frase vecchia in `diff_sessione`): restano per la fetta 2; i 2 GB spariscono con la decisione 4.
- **Bot su 092ae737** (failure per una riserva media): `FATTA`.
  - V-1 (media): con le decisioni nuove una PR di Gas poteva entrare in main col merge autonomo; ora c'è la regola proposta «PR di Gas sempre al mergia dell'operatore», da imporre nella fetta 5 e da confermare; impronta del diff riformulata senza la firma.
  - V-2 (bassa): rischio residuo del token di Claude dentro la gabbia e requisito di un token dedicato e revocabile (fetta 3).
  - V-3 e V-4: riassunti e numeri delle fette allineati (roadmap, stato, descrizione della PR, handoff).
- **21-12, merge di main** (dopo la #541, 475129d0), solo report, e note del bot su e0e01a20 (success, solo basse), come chiesto da M1: `FATTA`.
  - V-1 e V-3 diventano requisiti nel §8: proxy «solo elenco» con tetti suoi, fetta 2; push e PR di notte al massimo 10, fetta 5.
  - V-2 e V-5: riassunti allineati.
  - V-4: riga #534 dello stato accorciata.
- **Fette 2-7**: `DEFERITA — la fetta 2 parte dopo il merge della #534 (M1)`.

Revisore: non richiesto per il ramo (nessun file del perimetro di review); review #1070 sul merge di main, che portava file del CRM.

## Anomalie

- Nessuna.
