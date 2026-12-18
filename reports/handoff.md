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
- **Fetta 2 — Attaccare la fase più lenta**: `DA FARE — dopo i numeri veri`

---

## §2 GIT DIFF --STAT (sessione)

```
 .claude/agents/memoria_revisore.md |   2 ++
 .github/workflows/ci.yml           |   2 +-
 modules/voice/server.py            | 104 +++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++-
 modules/voice/tempi.py             | 137 +++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
 reports/diff_sessione.md           |  16 ++++++++--------
 reports/handoff.md                 | n/d
 reports/stato_progetto.md          |   2 ++
 reports/ultimo_report.md           |  22 +++++++++-------------
 tests/test_unit_voice_tempi.py     | 263 +++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
```

NB: la riga di `reports/handoff.md` porta `n/d` (il suo conteggio non è misurabile mentre si scrive) e la riga di totale è tolta (regola «n/d», decisione dell'operatore del 2026-10-24).

## §3 GIT LOG --ONELINE (sessione)

```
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

## §5 DELTA TEST DEL MOTORE

- Nessuna modifica a `gas.py`; suite del kernel non rieseguita.
- `tests/test_unit_voice_tempi.py` nuovo: 12 passed. voice_server + voice_tempi + voice_stt + manutenzione: 575 passed (esecutore). voice_server 331 passed (revisore).

## §6 STATO CI

Nessuna run sul ramo alla scrittura dell'handoff (primo push con il commit di fine-task).

## §7 RISERVE APERTE

- R-1026S-1 BASSA: manca un test per il ramo `ant.usata` (`modules/voice/server.py:845`).
- R-1026S-2 COSMETICA: richiesta a testo con formato a pezzi scrive `formato=audio+pezzi` (`modules/voice/server.py:854`).
- Non verificato: Mac con Groq, ElevenLabs e Claude veri; rete verso il telefono non misurata.
