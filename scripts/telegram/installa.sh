#!/bin/bash
# Bot Telegram di Gas come servizio launchd sul Mac: parte da solo all'accesso e dopo ogni
# riavvio, senza Terminal.app. Uso (dalla cartella di Gas):  bash scripts/telegram/installa.sh
# Spegnere:  bash scripts/telegram/spegni.sh   (vedi scripts/telegram/LEGGIMI.md)
#
# Cosa fa, nell'ordine (si FERMA al primo errore):
#   1. controlla che sia un Mac, che la cartella abbia solo caratteri ammessi, che nel .env
#      ci siano TELEGRAM_BOT_TOKEN e TELEGRAM_ALLOWED_IDS (senza stamparli) e che .venv ci sia;
#      se manca GAS_CLAUDE_BIN e `claude` c'è, lo AGGIUNGE in coda al .env (come la voce);
#   2. si ferma se c'è un bot acceso a mano (`gas.py telegram`): due bot sulla stessa chiave
#      si rubano i messaggi (HTTP 409);
#   3. scrive il plist in ~/Library/LaunchAgents con la cartella vera di Gas;
#   4. lo carica con launchctl (prima toglie la copia vecchia);
#   5. controllo finale: il servizio gira e il bot si è collegato a Telegram.
# La chiave del bot non finisce mai nel plist: gas.py la legge dal .env.
set -euo pipefail

QUI="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
GAS="$(cd "$QUI/../.." && pwd)"
AGENTI="$HOME/Library/LaunchAgents"
SERVIZIO=com.gas.telegram
LOG="$HOME/Library/Logs/gas-telegram.log"

stop() { echo "STOP: $*" >&2; exit 1; }

# R-615-3 (copiata da scripts/voce/installa.sh): lista BIANCA. La cartella di Gas e la home
# finiscono nel sed e nel plist (XML): fuori da lettere, cifre, / . _ - e spazio ci
# sarebbero # & < > $( ), backtick, \ e simili.
CONSENTITI='^[A-Za-z0-9/._ -]+$'
cartella_ammessa() { [[ "$1" == /* && "$1" =~ $CONSENTITI ]]; }

# Copiata da scripts/voce/installa.sh (V-1/V-2 bot #328): il .env si legge come lo legge Gas
# (gas._carica_dotenv): vale la PRIMA riga della chiave, spazi tolti intorno a chiave e
# valore, `export ` davanti ammesso, virgolette tolte (anche con « # commento» dopo), su un
# valore senza virgolette « #» apre un commento; righe con virgolette non chiuse ignorate.
# Stampa il valore ed esce con 0 se la chiave c'è (anche vuota), con 1 se non c'è.
_spazi_via() { local s="$1"; s="${s#"${s%%[![:space:]]*}"}"; s="${s%"${s##*[![:space:]]}"}"; printf '%s' "$s"; }
valore_env() {
  local cercata="$1" file="${2:-$GAS/.env}" riga chiave valore q i resto n=0
  [ -f "$file" ] || return 1
  while IFS= read -r riga || [ -n "$riga" ]; do
    n=$((n + 1))
    [ "$n" -eq 1 ] && riga="${riga#$'\xef\xbb\xbf'}"
    riga="$(_spazi_via "$riga")"
    [ -z "$riga" ] && continue
    [[ "$riga" == \#* ]] && continue
    [[ "$riga" == "export "* ]] && riga="$(_spazi_via "${riga#export }")"
    [[ "$riga" == *=* ]] || continue
    chiave="$(_spazi_via "${riga%%=*}")"
    [ "$chiave" = "$cercata" ] || continue
    valore="$(_spazi_via "${riga#*=}")"
    q="${valore:0:1}"
    if [ "$q" = '"' ] || [ "$q" = "'" ]; then
      for ((i = 1; i < ${#valore}; i++)); do
        [ "${valore:i:1}" = "$q" ] || continue
        resto="${valore:i+1}"
        if [ -z "$resto" ] || [[ "$resto" =~ ^[[:space:]]+# ]]; then
          printf '%s' "${valore:1:i-1}"
          return 0
        fi
      done
      continue  # virgolette non chiuse: Gas ignora la riga
    fi
    for ((i = 0; i < ${#valore}; i++)); do
      if [[ "${valore:i:1}" == [[:space:]] && "${valore:i}" =~ ^[[:space:]]+# ]]; then
        valore="${valore:0:i}"
        break
      fi
    done
    printf '%s' "$(_spazi_via "$valore")"
    return 0
  done < "$file"
  return 1
}

# Il numero del processo del servizio, se launchd lo sta facendo girare (vuoto se no).
pid_servizio() {
  launchctl print "gui/$(id -u)/$SERVIZIO" 2>/dev/null \
    | awk '$1 == "pid" && $2 == "=" { print $3; exit }' || true
}

# I bot accesi fuori dal servizio: processi `gas.py telegram` tranne quello di launchd.
bot_a_mano() {
  local servizio p
  servizio="$(pid_servizio)"
  for p in $(pgrep -f 'gas\.py telegram' 2>/dev/null || true); do
    [ "$p" = "$servizio" ] && continue
    [ "$p" = "$$" ] && continue
    echo "$p"
  done
}

# Caricato con `source` (prove in tests/), lo script definisce solo le funzioni qui sopra.
if [[ "${BASH_SOURCE[0]}" != "$0" ]]; then
  return 0
fi

# 1. controlli
[ "$(uname -s)" = "Darwin" ] || stop "questo script è solo per il Mac."
cartella_ammessa "$GAS" \
  || stop "la cartella di Gas ($GAS) ha caratteri non ammessi: usa solo lettere, cifre, / . _ - e spazi."
cartella_ammessa "$HOME" \
  || stop "la tua cartella home ($HOME) ha caratteri non ammessi: il log del servizio non si può scrivere lì."
[ -f "$GAS/gas.py" ] || stop "non trovo gas.py in $GAS."
[ -f "$GAS/.env" ] || stop "manca $GAS/.env."
CHIAVE_BOT="$(valore_env TELEGRAM_BOT_TOKEN || true)"
[ -n "$CHIAVE_BOT" ] || stop "TELEGRAM_BOT_TOKEN non è nel .env (o è vuoto): aggiungilo (il bot non parte senza)."
[[ "$CHIAVE_BOT" != \#* ]] \
  || stop "TELEGRAM_BOT_TOKEN nel .env comincia con #: sembra un commento. Scrivi la chiave vera."
unset CHIAVE_BOT
CHAT="$(valore_env TELEGRAM_ALLOWED_IDS || true)"
[[ "$CHAT" =~ [0-9] ]] \
  || stop "TELEGRAM_ALLOWED_IDS non è nel .env (o non ha numeri): aggiungi il tuo chat_id (il bot non risponde a nessuno senza)."
unset CHAT
[ -x "$GAS/.venv/bin/python" ] \
  || stop "manca $GAS/.venv: crealo (per esempio con bash scripts/voce/installa.sh) e riprova."
"$GAS/.venv/bin/python" -c 'import sys; sys.exit(0 if sys.version_info >= (3, 11) else 1)' \
  || stop "serve Python 3.11 o più nel .venv."
# Come per la voce (V-1 bot #323): sotto launchd il PATH è minimo e il bot non troverebbe
# `claude` (con GAS_SOLO_OPUS acceso i messaggi vanno solo a Claude Opus: senza, Gas si ferma).
if CLAUDE_NEL_ENV="$(valore_env GAS_CLAUDE_BIN)"; then
  if [[ "$CLAUDE_NEL_ENV" != /* ]]; then
    echo "AVVISO: nel .env GAS_CLAUDE_BIN è vuoto o non è un percorso intero: dal servizio il cervello forte potrebbe non partire. Scrivi il percorso di \`claude\` (\`which claude\`)."
  fi
else
  CLAUDE_BIN="$(command -v claude 2>/dev/null || true)"
  if [[ "$CLAUDE_BIN" == /* && "$CLAUDE_BIN" =~ $CONSENTITI ]]; then
    printf '\n# Aggiunto da scripts/telegram/installa.sh: sotto launchd il PATH non trova claude.\nGAS_CLAUDE_BIN=%s\n' \
      "$CLAUDE_BIN" >> "$GAS/.env"
    echo "     GAS_CLAUDE_BIN=$CLAUDE_BIN aggiunto al .env (cervello forte dal servizio)."
  else
    echo "AVVISO: non trovo il percorso di \`claude\`: scrivi tu GAS_CLAUDE_BIN=<percorso> nel .env, se no dal servizio il cervello forte non partirà."
  fi
fi
echo "1/5 controlli: OK"

# 2. niente bot accesi a mano (il servizio vecchio, se c'è, lo toglie il passo 4)
A_MANO="$(bot_a_mano | tr '\n' ' ')"
[ -z "${A_MANO// /}" ] \
  || stop "c'è già un bot acceso a mano (processi: ${A_MANO% }). Chiudilo (Ctrl-C nella sua finestra, oppure: pkill -f \"gas.py telegram\") e rilancia questo script."
echo "2/5 nessun bot acceso a mano: OK"

# 3. plist con la cartella vera (il log nasce leggibile solo da te: ci sono i chat_id)
mkdir -p "$AGENTI" "$(dirname "$LOG")"
[ -e "$LOG" ] || : > "$LOG"
chmod 600 "$LOG"
sed -e "s#CARTELLA_GAS#$GAS#g" -e "s#HOME_UTENTE#$HOME#g" "$QUI/$SERVIZIO.plist" > "$AGENTI/$SERVIZIO.plist"
plutil -lint "$AGENTI/$SERVIZIO.plist" >/dev/null || stop "plist $SERVIZIO non valido."
echo "3/5 plist in $AGENTI: OK"

# 4. carica (togliendo prima la copia vecchia). bootout è asincrono (prova di M1, 02-11):
# si aspetta che sparisca, poi bootstrap con due tentativi in più.
DOMINIO="gui/$(id -u)"
launchctl bootout "$DOMINIO/$SERVIZIO" 2>/dev/null || true
ANDATO=no
# verifica esterna #503 V-2 (anche bot V-1): con una voce in chiusura l'uscita in ordine può
# durare fino all'ExitTimeOut del plist (120 s), quindi si aspetta 1300 giri da 0,1 s: almeno
# 130 s, un po' di più per il tempo di launchctl print (bot #503 V-2)
ATTESA_BOOTOUT="${GAS_TELEGRAM_ATTESA_BOOTOUT:-1300}"
for _ in $(seq 1 "$ATTESA_BOOTOUT"); do
  if ! launchctl print "$DOMINIO/$SERVIZIO" >/dev/null 2>&1; then ANDATO=si; break; fi
  sleep 0.1
done
[ "$ANDATO" = si ] || stop "il servizio vecchio non si spegne (launchctl bootout): aspetta qualche secondo e rilancia."
# bot #503 V-2: il conto degli avvisi ripetuti riparte da zero, così il primo avvio dopo
# l'installazione scrive sempre il suo errore (il passo 5 lo cerca nel log)
rm -f "$GAS/.gas_telegram.avvisi.json"
INIZIO_LOG="$(wc -c < "$LOG" | tr -d ' ')"
CARICATO=no
for tentativo in 1 2 3; do
  if launchctl bootstrap "$DOMINIO" "$AGENTI/$SERVIZIO.plist"; then CARICATO=si; break; fi
  if [ "$tentativo" -lt 3 ]; then
    echo "   non ancora caricato: riprovo tra 1 s (tentativo $((tentativo + 1)) di 3)."
    sleep 1
  fi
done
[ "$CARICATO" = si ] || stop "launchctl non carica $SERVIZIO (3 tentativi)."
echo "4/5 servizio caricato: OK"

# 5. controllo finale: nel log nuovo «connesso come» (getMe riuscito) o un «✗» del bot.
ESITO=""
for _ in $(seq 1 30); do
  NUOVO="$(tail -c +"$((INIZIO_LOG + 1))" "$LOG" 2>/dev/null || true)"
  case "$NUOVO" in
    *"✗ gas telegram"*) ESITO=errore; break ;;
    *"connesso come"*) ESITO=ok; break ;;
  esac
  sleep 1
done
[ "$ESITO" != errore ] \
  || stop "il bot non è partito: $(printf '%s\n' "$NUOVO" | grep -m1 '✗ gas telegram'). Dettagli in $LOG"
[ "$ESITO" = ok ] || stop "il bot non si è collegato a Telegram in 30 s: guarda $LOG"
# …e deve essere ancora acceso subito dopo (uno che parte e cade).
sleep 2
# R-615-7: output salvato prima (con pipefail un SIGPIPE di grep -q darebbe un falso «non gira»)
STATO="$(launchctl print "$DOMINIO/$SERVIZIO" 2>/dev/null || true)"
case "$STATO" in
  *"state = running"*) ;;
  *) stop "il servizio si è fermato dopo l'avvio: guarda $LOG" ;;
esac
echo "5/5 bot Telegram acceso come servizio: riparte da solo dopo ogni riavvio del Mac."
echo "Dopo un git pull che lo tocca: launchctl kickstart -k $DOMINIO/$SERVIZIO"
