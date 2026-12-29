# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-12-29 — hook che non eseguono codice del ramo scaricato (sotto-chat di M1; PR #571)

---

## §0 DECISIONI UMANE RICHIESTE

1. Merge della PR #571 (https://github.com/Gasss23/Gas/pull/571): dopo CI, bot, verifica esterna e secondo passaggio di M1. È la macchina di controllo: il bot può essere neutral e in quel caso decide l'operatore.
2. `.claude/commands/fine-task.md` (R-1151G-4 BASSA): aggiungere `-I` ai suoi quattro `python3 -c`? Decide M1. Raccomandazione: sì, nella prossima PR sulla macchina di controllo.

---

## §1 SCOPE & ESITO FETTE

- **Hook con Python isolato** (f14000d8): `FATTA`. `-I` in ogni `python3 -c` e `python -c` di `promemoria_end.sh` e `review_gate.sh`. Il difetto l'ha trovato il revisore nella #1136-G; la PR l'ha chiesta M1 il 29-12.
- **`scripts/hash_diff_staged.sh`**: `FATTA`, fuori dalla lettera della richiesta di M1. Lo lancia `review_gate.sh` e aveva lo stesso difetto, nel solo ripiego senza `sha256sum` e `shasum`.
- **Test**: moduli ostili veri nella radice, con e senza `jq`, con il solo `python`; un test rifiuta le chiamate future senza `-I`. In più, `LC_ALL=C` nella prima ricerca di `review_gate.sh`: un accento letto male non apre il gate (R-1151G-1).
- **Non cambiato**: i `python3 -c` che l'agente lancia a mano seguendo `.claude/commands/fine-task.md`. Non sono hook, e girano sul ramo dell'agente.
- **#570 mergiata** (b3ab3421, da M1): stato, storico, roadmap e bacheca aggiornati. La verifica esterna sulla sua testa è arrivata dopo il merge: APPROVATO CON RISERVE, nessuna ALTA o MEDIA (https://github.com/Gasss23/Gas/pull/570#issuecomment-8174968179). Le note basse sono corrette in un altro ramo, PR dopo.

---

## §2 GIT DIFF --STAT (sessione)

BASE = b3ab3421 (merge-base con main).

```
 .claude/agents/memoria_revisore.md |   3 +++
 .claude/hooks/promemoria_end.sh    |   6 ++++--
 .claude/hooks/review_gate.sh       |  15 +++++++++------
 reports/bacheca.md                 |   1 +
 reports/diff_sessione.md           |  13 +++++--------
 reports/handoff.md                 | n/d
 reports/roadmap.md                 |   2 +-
 reports/stato_progetto.md          |  22 ++++++++++++----------
 reports/stato_storico.md           |   8 ++++++++
 reports/ultimo_report.md           |  40 +++++++++++++++-------------------------
 scripts/hash_diff_staged.sh        |   3 ++-
 tests/test_unit_hooks.py           | 109 +++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
```

NB: la riga di `reports/handoff.md` porta `n/d` (il suo conteggio non è misurabile mentre si scrive) e la riga di totale è tolta (regola «n/d», decisione dell'operatore del 24-10).

## §3 GIT LOG --ONELINE (sessione)

```
f14000d8 fix(hook): Python isolato (-I), i moduli nella radice del ramo non girano più al primo hook
```

NB: il commit di fine-task che contiene questo file non compare in questo log, per costruzione.

## §4 VERDETTO DEL REVISORE (per commit motore)

Commit f14000d8: review #1151-G su una prima versione, mai messa in un commit, e #1152-G su quella committata. Verdetti integrali; tolte solo le note per chi committa, che il revisore ha messo fuori dal verdetto.

Review #1151-G:

## VERDETTO: APPROVATO CON RISERVE

Review #1151-G — `python3 -I` negli hook, ramo `claude/hook-python-isolato` su main 5286da4b, in stage. 4 file, hash 150d4dfc1eed944720c6eb33010f75a3453895c6715187fd253de1d07c9bad8a, uguale prima e dopo la review. Nessuna riserva ALTA o MEDIA; tre BASSE e una COSMETICA.

**La correzione funziona.** Ho usato un ramo ostile vero, con `json/`, `re/`, `collections.py`, `hashlib.py`, `JSON/PP.pm` e `.jq` nella radice.
- Col codice vecchio il modulo ostile gira in `review_gate.sh` senza jq (sia con `python3` sia con `python`), in `promemoria_end.sh` e nell'impronta del diff.
- Col codice nuovo non gira mai.
- Con strace, gli hook nuovi non aprono nessuno dei moduli ostili. Del ramo leggono solo i file del perimetro, il marcatore e `.gitattributes`.

**Elementi esaminati**
- `.claude/hooks/promemoria_end.sh:21` — legge il payload con `python3 -I -c`. Rischio: codice del ramo eseguito a ogni fine turno. Esito: ok. Se Python fallisce resta il ripiego con grep, come prima.
- `.claude/hooks/review_gate.sh:103` — prova e lettura con `python3 -I`. Rischio: gate più permissivo con stub, locale strane o variabili `PYTHON*`. Esito: ok, vedi sotto.
- `.claude/hooks/review_gate.sh:111` — ripiego su `python -I`. Rischio: Python 2 non conosce `-I` e si passa a perl. Esito: riserva R-1151G-1.
- `.claude/hooks/review_gate.sh:138` — `gate_matcher.py` aveva già `-I`. Esito: ok.
- `scripts/hash_diff_staged.sh:18` — ripiego senza `sha256sum` e `shasum`. Rischio: impronta diversa o vuota. Esito: ok, stessa impronta; se Python fallisce è vuota e il gate resta chiuso.
- `tests/test_unit_hooks.py:3147` — costruisce un PATH ridotto. Esito: riserva R-1151G-2.
- `tests/test_unit_hooks.py:3221` — test statico sulle chiamate future. Esito: riserva R-1151G-3.

**Il gate diventa più permissivo?** Ho confrontato il gate vecchio e quello nuovo con diversi interpreti, locale e comandi.
- Con jq il codice non cambia.
- Con un `python3` o un `python` moderno non è mai più permissivo.
- È più severo con `PYTHONIOENCODING` strano, `PYTHONHOME` rotto o la locale C forzata. In diversi di questi casi quello vecchio lasciava passare il salvataggio.
- Con uno stub di `python3`, o senza nessun interprete, resta chiuso sui repo e sugli alberi di lavoro del progetto.
- L'unico peggioramento realistico è la R-1151G-1.

**Riserve**
- **R-1151G-1 BASSA** (`.claude/hooks/review_gate.sh:133`): il gate si apre se valgono insieme queste condizioni:
  - ci sono solo Python 2 e perl, senza jq né `python3`;
  - la locale è UTF-8;
  - un accento scritto `\u00f2` sta fra `git` e `commit`.

  Perl stampa un byte non valido e il `.` di grep non lo riconosce. Prima lo leggeva Python 2 e il gate bloccava. Il difetto c'era già quando si arrivava a perl. In pratica non si raggiunge, perché da quanto so Claude Code scrive gli accenti in UTF-8 e non come `\u…`. Rimedio di una riga, provato: `LC_ALL=C grep` alla riga 133. Chiude tutti i casi e i test del gate restano verdi (134 passed).
- **R-1151G-2 BASSA** (`tests/test_unit_hooks.py:3147`): con un collegamento rotto in una cartella del PATH, se la cartella è ripetuta o se un'altra ha un file con lo stesso nome, tre test cadono con `FileExistsError`. Riprodotto. Sul Mac è plausibile, per esempio con resti di Docker in `/usr/local/bin`. Rimedio provato: aggiungere `f.exists() and` alla condizione della riga sopra.
- **R-1151G-3 COSMETICA** (`tests/test_unit_hooks.py:3221`): il test dice «ogni interprete lanciato dagli hook ha -I», ma non vede queste forme:
  - `python3 'x.py'`, `python3 scripts/x.py`, `python3 <<E`, `printf x | python3`;
  - `python3` con due spazi, oppure seguito da `\` e a capo;
  - `python3.11 -c`.

  Dà falsi allarmi su `python3 -Ic`, `python3 -B -I` e sui messaggi che citano `python3 -c`: verso sicuro. Una regola più stretta è `(?<![\w.-])python[\d.]*(?![\w.-])(?! -I )`: vede tutte quelle forme e oggi non segnala niente negli hook.
- **R-1151G-4 BASSA** (`.claude/commands/fine-task.md:97`, `.claude/commands/fine-task.md:104` e le due righe che le seguono): quattro `python3 -c` senza `-I`, lanciati dall'agente nella radice del repo, di solito col token GitHub nell'ambiente. È lo stesso buco, fuori dagli hook e dall'incarico di M1. Va tracciata o chiusa in una fetta a parte.

**Altre strade per eseguire codice del ramo dagli hook**
- **jq:** ignora un `.jq` nella radice. Ok.
- **perl:** non carica `JSON/PP.pm` dalla radice con la versione provata (5.38). Le versioni prima della 5.26 cercano anche nella cartella corrente, ma dopo quelle di sistema.
- **`scrivi_rep.sh` e `session_end.sh`:** non lanciano Python; usano solo git, jq, sed e grep.
- **git:** i filtri di `.gitattributes` girano solo se sono già nella configurazione della macchina.
- **Gli hook stessi:** resta il limite già dichiarato alla riga 76 di `review_gate.sh`. Un ramo che cambia `.claude/hooks/` o `.claude/settings.json` fa girare il suo codice comunque, e `-I` non lo ferma.

**Rischio escluso, non verificato:**
- **macOS non provato:** `python3` di Xcode, bash 3.2, grep di sistema. Non mi aspetto problemi da `-I`, che esiste da Python 3.4.
- **Gestori di versioni** (pyenv, asdf): non ho verificato se sul Mac ce n'è uno che legge un file di versione dalla radice del ramo per scegliere quale `python3` lanciare. `-I` non lo impedirebbe.
- **Suite completa degli hook:** non rilanciata sul diff in stage. Ho lanciato i sei test nuovi, verdi, e in una copia con i rimedi i 134 del gate.

Review #1152-G:

## VERDETTO: APPROVATO CON RISERVE

Review #1152-G — hook, chiusura delle riserve R-1151G-1, R-1151G-2 e R-1151G-3. Ramo `claude/hook-python-isolato` su main b3ab3421, in stage. 4 file, +124/−9, hash 0db23a47d4093b67f7d590148450040f6137ec336014564c5890feb3b677d082, uguale prima e dopo la review. Le tre riserve sono chiuse. Ne resta una COSMETICA nuova, su codice che c'era già; resta aperta anche la R-1151G-4, che hai lasciato fuori.

`promemoria_end.sh` e `hash_diff_staged.sh` sono identici a quelli della #1151-G. Nel gate cambiano solo una riga e il suo commento.

**Elementi esaminati**
- `.claude/hooks/review_gate.sh:134` — la ricerca del salvataggio usa `LC_ALL=C grep`. Rischio: gate aperto da un accento rotto, oppure più permissivo in altri casi. Esito: ok, **R-1151G-1 chiusa**. Ho confrontato il gate di main con quello nuovo con jq, con `python3`, con uno stub più `python`, con Python 2 più perl e col solo perl. Non è mai più permissivo, e tutti i casi di accento rotto fra le due parole ora sono bloccati.
- `.claude/hooks/review_gate.sh:226` — ricerca dei cambi di cartella, senza `LC_ALL=C`. Esito: riserva R-1152G-1.
- `.claude/hooks/review_gate.sh:375` — confronto dei file in stage col perimetro. Rischio: un nome di file con un byte non valido che sfugge. Esito: ok, viene riconosciuto lo stesso.
- `tests/test_unit_hooks.py:3146` — PATH ridotto senza collegamenti rotti. Esito: ok, **R-1151G-2 chiusa**. Verde con un collegamento rotto, la cartella ripetuta e un file con lo stesso nome altrove.
- `tests/test_unit_hooks.py:3204` — test col solo perl e l'accento scritto `\u00f2`. Rischio: test che passa anche senza la correzione. Esito: ok, togliendo `LC_ALL=C` cade.
- `tests/test_unit_hooks.py:3233` — regola statica sulle chiamate a Python. Esito: ok, **R-1151G-3 chiusa**. Tolto `-I` dalla chiamata a `gate_matcher.py`, il test cade.

**Prove:** 7 test nuovi verdi, anche con `LC_ALL=C`; 159 test del gate e del promemoria verdi; 2 mutanti su 2 uccisi.

**Riserve**
- **R-1152G-1 COSMETICA** (`.claude/hooks/review_gate.sh:226`), preesistente e non peggiorata da questo diff. Le altre ricerche del gate (righe 203, 206, 210 e 226) non hanno `LC_ALL=C`.
  - **Quando succede:** col solo perl e gli accenti scritti `\u00f2`, un `cd` o un `git -C` verso «copiaò» viene letto come «copia». Se «copia» esiste ed è pulita, il gate controlla quella e lascia passare. Riprodotto.
  - **Perché è cosmetica:** serve una macchina senza jq né Python moderno, un JSON che da quanto so Claude Code non scrive così, e due cartelle con quei nomi.
  - **Rimedio, non provato:** `LC_ALL=C` anche su quelle quattro ricerche.

**Rischio escluso, non verificato:**
- **macOS non provato.** Se il Mac non ha la locale C.UTF-8, il test nuovo passa anche senza la correzione: lì non dà falsi rossi, ma non prova niente.
- **Suite completa degli hook** non rilanciata da me: è quella che stai facendo girare tu.

## §5 DELTA TEST DEL MOTORE

Nessuna modifica a `gas.py`, `brains/` e `modules/`. Prima = main (b3ab3421), dopo = albero di f14000d8.

- `tests/test_unit_hooks.py`: `215 passed` → `222 passed`.
- `tests/test_unit_handoff_check.py`, `tests/test_unit_verifica_bot.py`, `tests/test_unit_gasmerge.py`: `1212 passed`, invariati.
- Mutanti: tolto `-I` da ognuna delle cinque chiamate e `LC_ALL=C` dalla ricerca, tutti uccisi.
- Kernel non rilanciato: non usa i file toccati.

## §6 STATO CI

Run sul ramo al momento della scrittura (`gh api repos/Gasss23/Gas/actions/runs?branch=claude/hook-python-isolato`):

```
52454401492 verifica-bot f14000d8 completed skipped
52454395642 CI f14000d8 queued -
```

- f14000d8: run propria, in coda alla scrittura dell'handoff.
- Commit di questo giro: run non ancora disponibile alla scrittura dell'handoff.
- ea49c61e (testa della #570 al merge): CI verde; `verifica-bot` neutral.

## §7 RISERVE APERTE

- Da fare su questa testa: CI, bot, verifica esterna, secondo passaggio di M1.
- R-1151G-4 BASSA: quattro `python3 -c` senza `-I` in `.claude/commands/fine-task.md`, fuori dalla richiesta di M1.
- R-1152G-1 COSMETICA, preesistente: le altre ricerche di `review_gate.sh` senza `LC_ALL=C`.
- Limite già dichiarato: un ramo che cambia `.claude/hooks/` o `.claude/settings.json` fa girare il suo codice comunque.
- Le note basse della #570 sono corrette in un altro ramo; elenco nella sua riga in `reports/stato_progetto.md`, «Riserve aperte».
- Prove fatte su Linux, non sul Mac.
