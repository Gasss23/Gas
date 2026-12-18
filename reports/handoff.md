# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-12-18 — Voce più rapida, fetta 1: tempi per fase

---

## §0 DECISIONI UMANE RICHIESTE

1. Merge della PR del ramo `claude/voce-tempi` secondo CLAUDE.md §10: tocca `.github/workflows/ci.yml`, quindi verifica-bot neutral e decide l'operatore.
2. Dopo il merge, sul Mac: `git pull` in `~/Gas` e riavvio del server voce; dopo qualche giorno d'uso `python3 -m modules.voice.tempi --ultimi 50` e output all'agente.

---

## §1 SCOPE & ESITO FETTE

- **Fetta 1 — Riga TEMPI VOCE per turno nel server voce**: `FATTA`
- **Fetta 1 — Riepilogo `python -m modules.voice.tempi`**: `FATTA`
- **Correzioni delle riserve (bot #509 V-1/V-2, verifica esterna V-1/V-3, R-1026S-1/2)**: `FATTA`
- **Fetta 2 — Attaccare la fase più lenta**: `DA FARE — dopo i numeri veri`

---

## §2 GIT DIFF --STAT (sessione)

```
 .claude/agents/memoria_revisore.md |   3 +++
 .github/workflows/ci.yml           |   2 +-
 modules/voice/server.py            | 113 ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++-
 modules/voice/tempi.py             | 137 +++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
 reports/diff_sessione.md           |  16 ++++++++--------
 reports/handoff.md                 | n/d
 reports/stato_progetto.md          |   2 ++
 reports/ultimo_report.md           |  23 ++++++++++-------------
 tests/test_unit_voice_tempi.py     | 301 +++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
```

NB: la riga di `reports/handoff.md` porta `n/d` (il suo conteggio non è misurabile mentre si scrive) e la riga di totale è tolta (regola «n/d», decisione dell'operatore del 2026-10-24).

## §3 GIT LOG --ONELINE (sessione)

```
82aae700 fix(voce): anticipo contato solo se è il primo audio, formato json a testo (bot #509 V-1/V-2, R-1026S-1/2)
9354b60a docs(fine-task): report della fetta 1 dei tempi della voce
0d54739b feat(voce): tempi per fase di ogni turno parlato e riepilogo (R8 risposta più rapida, fetta 1)
```

NB: il commit di fine-task che contiene questo file non compare in questo log, per costruzione.

## §4 VERDETTO DEL REVISORE (per commit motore)

Commit 0d54739b (`modules/voice/`, `tests/test_unit_voice_tempi.py`, `.github/workflows/ci.yml`): verdetto integrale:

## VERDETTO: APPROVATO CON RISERVE

Ho letto CLAUDE.md (§5, §8, §9), lo stato del progetto (righe del ramo e «Da fare sul Mac» nel diff) e la coda di .claude/agents/memoria_revisore.md, tutto dal worktree. Ho esaminato il diff staged (5 file, +506/−2). Non ho trovato antipattern del Wall of Shame: nessun taglio della history, nessuna simulazione di tool, `_get_window` e cap non toccati.

**Elementi esaminati**
- `modules/voice/server.py:828` — la riga TEMPI VOCE si scrive dentro `_chiudi_tempi`, subito dopo la vecchia riga «tempi voce (…)», che resta intatta. Rischi esaminati: riga doppia o mancante, misure di un'altra richiesta. Esito: ok. `_tempi=None` garantisce una sola riga per richiesta. Gli istanti nuovi si azzerano a ogni POST (`modules/voice/server.py:1150`). Senza fasi misurate non si scrive niente.
- `modules/voice/server.py:835-862` — `_scrivi_tempi_voce`. Rischi esaminati: input del client grezzo nel log, crash. Esito: ok.
  - Il formato passa da una lista bianca (`modules/voice/server.py:729`); se non è nella lista diventa mp3/json, quindi l'intestazione del client non finisce mai nel log.
  - Provider e modello passano da `_nome_sicuro`: niente caratteri strani, al massimo 60 caratteri.
  - L'ingresso è fisso (audio/testo). Non ci sono testi né token.
  - Il try/except logga un warning in gas_debug.log e il turno prosegue (§9). Il test con `riga_tempi_voce` rotta lo conferma.
- `modules/voice/server.py:506` e `modules/voice/server.py:495` — `t_audio` viene scritto dal filo della sintesi senza lock, `t_frase` sotto `_lock`; il turno li legge senza lock. Rischio esaminato: thread-safety. Esito: ok. Sono assegnazioni atomiche di float sotto GIL e il caso peggiore è None, cioè «-» nel log, mai un crash. Nel percorso «usata» la lettura avviene dopo l'invio dell'anticipo o dopo `prendi()`. Anche `_segna_primo_audio` controlla e poi scrive senza lock, ma dopo `_prendi_risposta` il filo dell'anticipo non scrive più: innocuo.
- `modules/voice/server.py:845` — la condizione `usata = … (_frase_anticipata is not None or ant.usata)`. Rischio esaminato: copertura dei test. Esito: **riserva**. Il mio mutante che toglie `or ant.usata` **sopravvive** a tests/test_unit_voice_tempi.py: il ramo «audio anticipato preso dalla risposta a pezzi senza invio subito» (es. frase con la parola di attivazione) non è coperto.
- `modules/voice/server.py:1394-1395` — provider e modello presi dall'evento final del kernel (vengono da `_info_ripiego` in `gas.py:909`). Esito: ok, solo nomi. Nessuna chiamata di rete in più in tutto il diff.
- Punti di inizio e fine delle misure. Esito: ok.
  - `primo_audio` parte da `_t0`. Nei casi mp3, JSON audio+testo e testo vale «audio pronto»; nell'anticipo vale «audio inviato»: piccola differenza di definizione, accettabile.
  - Con l'anticipo, `cervello_prima_frase` = `t_frase − _t_cervello0`.
  - In caso di errore del cervello, `cervello_prima_frase` vale «-».
- `modules/voice/tempi.py:36` — regex ancorata a « - INFO - TEMPI VOCE» con coppie `[a-z_]+=\S+`. Rischi esaminati: backtracking e righe false. Esito: ok. La divisione su «=» è deterministica, quindi niente backtracking catastrofico. Le righe con fasi non numeriche si scartano. Le rotazioni .3/.2/.1 corrispondono a `backupCount=3` di `gas.py:72`. File illeggibile → avviso e il file si salta.
- `.github/workflows/ci.yml:138` — file di test aggiunto al passo della suite voce, senza `paths-ignore`. Esito: ok.

**Riserve**
- R-1026S-1 BASSA: manca un test per il ramo `ant.usata` (anticipo preso dai pezzi senza invio subito), vedi `modules/voice/server.py:845`; il mutante sopravvive.
- R-1026S-2 COSMETICA: con una richiesta a testo e `X-Gas-Formato: audio+pezzi` la riga dice `formato=audio+pezzi`, ma la risposta è JSON solo testo (`modules/voice/server.py:854`).

**Test rilanciati**: tests/test_unit_voice_tempi.py 12 passed; tests/test_unit_voice_server.py 331 passed (5 min 14 s). Mutante mio: 1, sopravvissuto (sopra).

**Rischi esclusi (non verificati)**
- Comportamento sul Mac con log vero e client veri: non riproducibile qui.
- Righe TEMPI VOCE false iniettate tramite testo multilinea loggato da altro codice: non cercate in tutto il repo. Impatto solo sulle statistiche.
- Suite voice_stt e manutenzione: non rilanciate. Il diff non le tocca; l'esecutore le dà verdi.

**Memoria**: ho aggiunto la riga `#1026-S` e una lezione in coda a /tmp/claude-0/-home-user-Gas/bbb95bff-21f7-5fb1-9612-e74ec6e464ca/scratchpad/wttempi/.claude/agents/memoria_revisore.md. Il file è modificato ma NON in stage e NON committato: hai chiesto di non stageare nulla, e la modalità automatica ha bloccato `scripts/commit_memoria_revisore.sh`. La riga va committata dal chiamante insieme al resto.

Commit 82aae700 (`modules/voice/server.py`, `tests/test_unit_voice_tempi.py`): review #1030-S, verdetto integrale:

## VERDETTO: APPROVATO CON RISERVE

Review numerata **#1030-S**. I numeri #1026-S…#1029-S sono già occupati, quindi questo non si sovrappone a nessuno. Diff staged: 2 file, +48/−1, sha256 del diff 30e0cc89. Copia del diff in /tmp/claude-0/-home-user-Gas/bbb95bff-21f7-5fb1-9612-e74ec6e464ca/scratchpad/dtempi2.diff.

Letture obbligatorie fatte dal worktree: CLAUDE.md, reports/stato_progetto.md (riga 87, voce del ramo), memoria del revisore.

Elementi del diff esaminati:
- `modules/voice/server.py:846-848` — `usata` ora dipende da `_frase_anticipata` (anticipo inviato subito) oppure dal flag `_anticipo_primo`, non più da `ant.usata`. Rischio esaminato: col prefisso dei compiti finiti l'anticipo veniva contato anche se il primo audio sentito era l'annuncio. La lettura usa `getattr(..., False)`, quindi non c'è AttributeError se si arriva da un altro ingresso. L'anticipo inviato subito resta il primo audio anche se il prefisso arriva dopo: corretto. Esito: ok.
- `modules/voice/server.py:1718-1719` — il flag si accende solo se `prendi()` restituisce l'audio per `i == 0`. Col prefisso la frase anticipata sta in posizione `n_prefisso` (vedi `modules/voice/server.py:1688`), quindi con i > 0 il flag resta spento. Rischio teorico: una frase del prefisso identica alla frase anticipata, caso trascurabile. Esito: ok.
- `modules/voice/server.py:1168` — il flag si azzera in do_POST, accanto a `_frase_anticipata`. Rischio esaminato: un flag rimasto acceso dalla richiesta precedente. Lo stato è per richiesta, quindi nessun residuo. Esito: ok.
- `modules/voice/server.py:859-860` — formato `audio+pezzi` con richiesta a testo scrive `formato=json`. Controllato il chiamante `modules/voice/server.py:1454-1456`: a testo `_vuole_righe_senza_schermo()` è False e il ramo TTS esclude `_FORMATO_PEZZI_VOCE`, quindi la risposta è davvero JSON (coerente con V11). Esito: ok.
- `tests/test_unit_voice_tempi.py:166-177` e `tests/test_unit_voice_tempi.py:181-193` — coprono il ramo «anticipo preso dai pezzi» (anticipo=si, prima frase sotto 200 ms) e il caso col prefisso (anticipo=no, prima frase ≥ 400 ms). Esito: ok. R-1026S-1 è chiusa.
- `tests/test_unit_voice_tempi.py:204-209` — test della riga formato=json. Ho provato io il mutante che toglie il ramo json in server.py: il test fallisce (1 failed, 14 passed), quindi è ucciso. Esito: ok. R-1026S-2 è chiusa.

Esecuzione: `tests/test_unit_voice_tempi.py` + `tests/test_unit_voice_server.py` danno 346 passed, 0 failed. Il file server.py è stato ripristinato dopo il mutante e il diff staged è invariato.

Riserve:
- **BASSA (verifica esterna V-2, da tracciare in stato_progetto.md, oggi assente)**: i due `final` del kernel non passano da `_info_ripiego` (`gas.py:6798`, `gas.py:6983`), quindi in quei turni la riga TEMPI VOCE scrive provider e modello «-». Ho controllato che le righe esistano a HEAD. Non è introdotta da questo diff.
- **Da aggiornare in stato_progetto.md (riga 87)**: segnare chiuse R-1026S-1 e R-1026S-2 e citare il nuovo numero #1030-S.

Mutanti del chiamante (tornare a `ant.usata`, togliere il flag): dichiarati uccisi, non li ho rifatti.

Cosa NON ho verificato:
- Comportamento sul Mac con un `gas_debug.log` vero: non riproducibile in dev.
- Ordine reale di arrivo dell'anticipo rispetto al prefisso col client H24 vero: verificato solo coi test e il kernel finto.

Memoria: aggiunta la riga `#1030-S` in coda a /tmp/claude-0/-home-user-Gas/bbb95bff-21f7-5fb1-9612-e74ec6e464ca/scratchpad/wttempi/.claude/agents/memoria_revisore.md. Non è stageata né committata, come richiesto (lo script commit_memoria_revisore.sh non è stato lanciato). Nessuna lezione nuova.

## §5 DELTA TEST DEL MOTORE

- Nessuna modifica a `gas.py`; suite del kernel non rieseguita.
- `tests/test_unit_voice_tempi.py` nuovo: 12 passed. voice_server + voice_tempi + voice_stt + manutenzione: 575 passed (esecutore). voice_server 331 passed (revisore).
- Dopo 82aae700: voice_tempi 15 passed; voice_server + voice_tempi 346 passed (revisore #1030-S). Mutanti: tornare a `ant.usata` e togliere il flag `_anticipo_primo` fanno fallire un test ciascuno; togliere il ramo json fa fallire il suo.

## §6 STATO CI

Run sul ramo alla scrittura (`gh api repos/Gasss23/Gas/actions/runs?branch=claude/voce-tempi`):

```
50252496019 verifica-bot 9354b60a completed success
50252493527 verifica-bot 9354b60a completed skipped
50252459738 CI 9354b60a completed success
```

- 82aae700 e il nuovo commit di fine-task: run non ancora disponibili alla scrittura dell'handoff.

## §7 RISERVE APERTE

- R-1026S-1 e R-1026S-2: CHIUSE in 82aae700 (con bot #509 V-1/V-2/V-3 e verifica esterna V-1/V-3).
- Verifica esterna #509 V-2 BASSA: i `final` del kernel a `gas.py:6798` e `gas.py:6983` non passano da `_info_ripiego`: in quei turni provider e modello valgono «-».
- Non verificato: Mac con Groq, ElevenLabs e Claude veri; rete verso il telefono non misurata.
