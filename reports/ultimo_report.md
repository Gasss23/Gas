# Ultimo report — 2026-12-19 — proposta: comandi sul Mac in una gabbia (PR #534)

## DECISIONI UMANE RICHIESTE

1. Le 9 scelte del §8 di `reports/proposta_comandi_mac.md`:
   1. gabbia;
   2. dove lavora Gas;
   3. rete;
   4. numeri dei tetti;
   5. nomi della chiave di arresto;
   6. come il diff diventa PR;
   7. comandi fuori dalla copia;
   8. se vale anche di notte;
   9. quando fare la strada B (`claude -p` nella copia).

   Ognuna ha una raccomandazione. Prima della fetta 2 servono anche `sw_vers`, `uname -m` e `which sandbox-exec` lanciati sul Mac.
2. Merge della PR #534: solo documenti (`reports/`), quindi segue la regola di merge di CLAUDE.md §10. La mergia M1.

## Esito

- **Fetta 1 — proposta scritta, senza codice** (richiesta di M1 per la priorità dell'operatore del 19-12): `FATTA`. Contenuto di `reports/proposta_comandi_mac.md`:
  - com'è oggi;
  - 6 opzioni di gabbia a confronto (A-F, compresa la strada B);
  - raccomandazione: Seatbelt più un utente macOS separato, copia di lavoro fuori dalla home, nessuna rete, sonda fail-closed;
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
- **Fette 2-7**: `DEFERITA — aspettano le decisioni dell'operatore`.

Revisore: non richiesto per il ramo (nessun file del perimetro di review); review #1070 sul merge di main, che portava file del CRM.

## Anomalie

- Nessuna.
