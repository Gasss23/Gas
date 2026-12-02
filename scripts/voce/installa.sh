#!/bin/bash
# R8 voce H24 — installa in un colpo solo l'ascolto sempre attivo di Gas sul Mac.
# Uso (dalla cartella di Gas):  bash scripts/voce/installa.sh [--italiano]
# Spegnere tutto:               bash scripts/voce/spegni.sh   (vedi scripts/voce/LEGGIMI.md)
#
# Cosa fa, nell'ordine (si FERMA al primo errore, senza toccare niente dopo):
#   1. controlla che sia un Mac e che GAS_VOICE_TOKEN sia nel .env (senza stamparlo);
#      se manca GAS_CLAUDE_BIN e `claude` c'è, lo AGGIUNGE in coda al .env;
#   2. usa .venv (lo crea se manca) e installa requirements.txt + requirements-ascolto.txt;
#   3. scarica il modello pronto della parola di attivazione (hey_jarvis) di openWakeWord;
#   3b. copia il modello italiano ehi_jarvis_it in .gas_voce/modelli e, se il .env non sceglie
#       già un modello, lo sceglie (con GAS_ASCOLTO_SOGLIA=0.5 e la marca
#       GAS_ASCOLTO_SOGLIA_PER=ehi_jarvis_it); se c'è il filtro della voce fatto per hey_jarvis,
#       solo con --italiano;
#   4. scrive i due plist in ~/Library/LaunchAgents con la cartella vera di Gas;
#   5. li carica con launchctl (prima toglie le copie vecchie);
#   6. controllo finale: i due servizi girano e il server voce risponde su 127.0.0.1.
set -euo pipefail

QUI="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
GAS="$(cd "$QUI/../.." && pwd)"
AGENTI="$HOME/Library/LaunchAgents"
SERVIZI=(com.gas.voce.server com.gas.ascolto)

stop() { echo "STOP: $*" >&2; exit 1; }

# --italiano: scelta esplicita del modello italiano anche se c'è il filtro hey_jarvis (passo 3b).
ITALIANO=no
for arg in "$@"; do
  case "$arg" in
    --italiano) ITALIANO=si ;;
    *) stop "opzione sconosciuta: $arg (l'unica è --italiano)." ;;
  esac
done

# V-1/V-2 bot #328: il .env si legge come lo legge Gas (gas._carica_dotenv): vale la PRIMA
# riga della chiave, spazi tolti intorno a chiave e valore, `export ` davanti ammesso,
# virgolette tolte (anche con « # commento» dopo), su un valore senza virgolette « #»
# apre un commento; righe con virgolette non chiuse ignorate. Stampa il valore ed esce
# con 0 se la chiave c'è (anche vuota), con 1 se non c'è.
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

# 1. controlli
[ "$(uname -s)" = "Darwin" ] || stop "questo script è solo per il Mac."
# R-615-3: lista BIANCA. La cartella finisce nel sed e nella shell del plist (cd "..."):
# fuori da lettere, cifre, / . _ - e spazio ci sarebbero $( ), backtick, \, & e simili.
CONSENTITI='^[A-Za-z0-9/._ -]+$'
[[ "$GAS" =~ $CONSENTITI ]] \
  || stop "la cartella di Gas ($GAS) ha caratteri non ammessi: usa solo lettere, cifre, / . _ - e spazi."
[ -f "$GAS/gas.py" ] || stop "non trovo gas.py in $GAS."
[ -f "$GAS/.env" ] || stop "manca $GAS/.env."
# V-4 bot #323 su 3672964: un token vuoto o col solo commento non vale (prima riga, V-1 bot #328).
TOKEN_VOCE="$(valore_env GAS_VOICE_TOKEN || true)"
[ -n "$TOKEN_VOCE" ] \
  || stop "GAS_VOICE_TOKEN non è nel .env (o è vuoto): aggiungilo (il server voce non parte senza)."
# Gas prende «GAS_VOICE_TOKEN= # da mettere» come il token «# da mettere»: un valore che
# comincia con # è quasi sempre un commento rimasto lì, quindi ci si ferma e lo si dice.
[[ "$TOKEN_VOCE" != \#* ]] \
  || stop "GAS_VOICE_TOKEN nel .env comincia con #: Gas lo prenderebbe come token, ma sembra un commento. Scrivi il token vero."
unset TOKEN_VOCE
# V-1 bot #323: sotto launchd il PATH è minimo e il server voce non troverebbe `claude`
# (cervello forte dalla voce: mai i gratuiti, ma il forte non partirebbe). Se nel .env
# manca GAS_CLAUDE_BIN e `claude` c'è, si aggiunge col suo percorso assoluto.
# R-624-3: una riga vuota non si raddoppia (gas._carica_dotenv terrebbe la prima, vuota):
# si avvisa. V-1/V-2 bot #328: vale la prima riga, letta come la legge Gas.
if CLAUDE_NEL_ENV="$(valore_env GAS_CLAUDE_BIN)"; then
  if [ -z "$CLAUDE_NEL_ENV" ] || [[ "$CLAUDE_NEL_ENV" == \#* ]]; then
    echo "AVVISO: nel .env GAS_CLAUDE_BIN è vuoto (o è solo un commento): dalla voce il cervello forte non partirà (mai i gratuiti). Scrivi il percorso di \`claude\` (\`which claude\`)."
  elif [[ "$CLAUDE_NEL_ENV" != /* ]]; then
    echo "AVVISO: nel .env GAS_CLAUDE_BIN non è un percorso assoluto: sotto launchd il cervello forte dalla voce potrebbe non partire. Scrivi il percorso intero (\`which claude\`)."
  fi
else
  CLAUDE_BIN="$(command -v claude 2>/dev/null || true)"
  if [[ "$CLAUDE_BIN" == /* && "$CLAUDE_BIN" =~ $CONSENTITI ]]; then
    printf '\n# Aggiunto da scripts/voce/installa.sh: sotto launchd il PATH non trova claude.\nGAS_CLAUDE_BIN=%s\n' \
      "$CLAUDE_BIN" >> "$GAS/.env"
    echo "     GAS_CLAUDE_BIN=$CLAUDE_BIN aggiunto al .env (cervello forte dalla voce)."
  elif [ -n "$CLAUDE_BIN" ] && [[ "$CLAUDE_BIN" != /* ]]; then
    # R-625-2: `command -v` può dare un alias o una funzione, non un percorso
    echo "AVVISO: \`claude\` non è un percorso assoluto ($CLAUDE_BIN: alias o funzione?): scrivi tu GAS_CLAUDE_BIN=<percorso> nel .env, se no dalla voce il cervello forte non partirà."
  elif [ -n "$CLAUDE_BIN" ]; then
    echo "AVVISO: \`claude\` è in un percorso con caratteri non ammessi ($CLAUDE_BIN): scrivi tu GAS_CLAUDE_BIN nel .env, se no dalla voce il cervello forte non partirà."
  else
    echo "AVVISO: \`claude\` non trovato: dalla voce il cervello forte non partirà (mai i gratuiti). Scrivi GAS_CLAUDE_BIN=<percorso> nel .env."
  fi
fi
echo "1/6 controlli: OK"

# 2. venv e dipendenze
cd "$GAS"
if [ ! -f .venv/bin/activate ]; then
  python3 -m venv .venv || stop "non riesco a creare .venv."
fi
# shellcheck disable=SC1091
source .venv/bin/activate
# V-3 ve #323: requirements.txt fissa versioni che vogliono Python 3.11 o più.
python -c 'import sys; sys.exit(0 if sys.version_info >= (3, 11) else 1)' \
  || stop "serve Python 3.11 o più nel .venv ($(python --version 2>&1)): installane uno nuovo, cancella .venv e riprova."
python -m pip install -q -r requirements.txt -r clients/voice/requirements-ascolto.txt \
  || stop "installazione delle dipendenze fallita."
echo "2/6 dipendenze: OK"

# 3. modello della parola di attivazione (in locale, nella cartella di openWakeWord)
python - <<'PY' || stop "download del modello di openWakeWord fallito."
import openwakeword.utils
openwakeword.utils.download_models(["hey_jarvis_v0.1"])
PY
echo "3/6 modello hey_jarvis: OK"

# 3b. modello «ehi jarvis» con accento italiano (clients/voice/modelli/LEGGIMI.md): copiato
# nella cartella fidata .gas_voce/modelli (700, file 600), l'unica da cui ascolto.py lo carica.
# Si sceglie nel .env (con la soglia 0.5 dei suoi numeri) solo se il .env non sceglie già un
# modello E (V-1 bot #405) se non c'è il filtro della voce fatto per hey_jarvis, che col
# modello italiano si spegnerebbe: in quel caso decide l'operatore, con --italiano.
mkdir -p "$GAS/.gas_voce/modelli"
chmod 700 "$GAS/.gas_voce" "$GAS/.gas_voce/modelli"
install -m 600 "$GAS/clients/voice/modelli/ehi_jarvis_it.onnx" "$GAS/.gas_voce/modelli/ehi_jarvis_it.onnx" \
  || stop "non riesco a copiare il modello ehi_jarvis_it in .gas_voce/modelli."
FILTRO="$GAS/.gas_voce/verifica/hey_jarvis_verifier.pkl"
# R-405-1: GAS_ASCOLTO_SOGLIA_PER=ehi_jarvis_it accanto alla soglia 0.5 dice ad ascolto.py
# che quella soglia vale solo col modello italiano: col ripiego su hey_jarvis (file che
# manca o non si carica) vale la soglia predefinita 0.7.
# R-888VI-1: il blocco nuovo ha un'intestazione sua, così la migrazione qui sotto riconosce
# solo i blocchi scritti prima della marca (e una marca tolta a mano non torna).
INTESTAZIONE_VECCHIA="# Aggiunto da scripts/voce/installa.sh: parola di attivazione con accento italiano."
INTESTAZIONE_IT="# Aggiunto da scripts/voce/installa.sh (dal 29/11): parola di attivazione con accento italiano."
# R-889VI-1: il commento della migrazione resta nel .env: se c'è, la migrazione è già stata
# fatta e una marca tolta poi a mano non torna.
COMMENTO_MARCA="# Aggiunto da scripts/voce/installa.sh: GAS_ASCOLTO_SOGLIA=0.5 vale solo col modello italiano."
if valore_env GAS_ASCOLTO_MODELLO >/dev/null; then
  echo "     GAS_ASCOLTO_MODELLO è già nel .env: lo lascio com'è (il modello italiano è ehi_jarvis_it)."
  # .env scritto da questo script prima della marca: le sue tre righe di fila, intatte
  if ! valore_env GAS_ASCOLTO_SOGLIA_PER >/dev/null \
      && ! grep -qxF "$COMMENTO_MARCA" "$GAS/.env" \
      && [ "$(valore_env GAS_ASCOLTO_SOGLIA)" = "0.5" ] \
      && awk -v c="$INTESTAZIONE_VECCHIA" '{ r[NR] = $0 } END {
           for (i = 1; i + 2 <= NR; i++)
             if (r[i] == c && r[i+1] == "GAS_ASCOLTO_MODELLO=ehi_jarvis_it" &&
                 r[i+2] == "GAS_ASCOLTO_SOGLIA=0.5") exit 0
           exit 1 }' "$GAS/.env"; then
    printf '\n%s\nGAS_ASCOLTO_SOGLIA_PER=ehi_jarvis_it\n' "$COMMENTO_MARCA" >> "$GAS/.env"
    echo "     GAS_ASCOLTO_SOGLIA_PER=ehi_jarvis_it aggiunto al .env: la soglia 0.5 vale solo col modello italiano."
  fi
elif [ -f "$FILTRO" ] && [ "$ITALIANO" != si ]; then
  echo "AVVISO: hai il filtro della tua voce, fatto per hey_jarvis: resto su hey_jarvis. Per passare al modello italiano (senza filtro: risponde a chiunque dica «ehi Jarvis») rilancia: bash scripts/voce/installa.sh --italiano"
else
  printf '\n%s\nGAS_ASCOLTO_MODELLO=ehi_jarvis_it\n' "$INTESTAZIONE_IT" >> "$GAS/.env"
  echo "     GAS_ASCOLTO_MODELLO=ehi_jarvis_it scritto nel .env."
  # V-1 ve #405: i numeri del modello italiano sono misurati a soglia 0,5 (quella
  # predefinita è 0,7, tarata su hey_jarvis). Una soglia già scelta resta com'è.
  if valore_env GAS_ASCOLTO_SOGLIA >/dev/null; then
    echo "     GAS_ASCOLTO_SOGLIA è già nel .env: la lascio (per il modello italiano è misurata 0.5)."
  else
    printf 'GAS_ASCOLTO_SOGLIA=0.5\nGAS_ASCOLTO_SOGLIA_PER=ehi_jarvis_it\n' >> "$GAS/.env"
    echo "     GAS_ASCOLTO_SOGLIA=0.5 scritto nel .env (soglia misurata per il modello italiano, solo per lui: GAS_ASCOLTO_SOGLIA_PER)."
  fi
  if [ -f "$FILTRO" ]; then
    echo "AVVISO: col modello italiano il filtro della tua voce (fatto per hey_jarvis) resta spento: Jarvis risponde a chiunque dica «ehi Jarvis». Per riaverlo: nel .env GAS_ASCOLTO_MODELLO=hey_jarvis (la soglia 0.5 marcata per ehi_jarvis_it non vale più)."
  fi
fi
echo "3b/6 modello italiano ehi_jarvis_it: OK"

# 4. plist con la cartella vera
mkdir -p "$AGENTI" "$GAS/.gas_voce"
chmod 700 "$GAS/.gas_voce"
for s in "${SERVIZI[@]}"; do
  sed "s#CARTELLA_GAS#$GAS#g" "$QUI/$s.plist" > "$AGENTI/$s.plist"
  plutil -lint "$AGENTI/$s.plist" >/dev/null || stop "plist $s non valido."
done
echo "4/6 plist in $AGENTI: OK"

# 5. carica (togliendo prima le copie vecchie, se ci sono)
DOMINIO="gui/$(id -u)"
for s in "${SERVIZI[@]}"; do
  launchctl bootout "$DOMINIO/$s" 2>/dev/null || true
done
# Prova dal vero di M1 (2026-11-02): bootout è asincrono. Alla seconda esecuzione il
# servizio vecchio c'è ancora e bootstrap dà «Bootstrap failed: 5: Input/output error».
# Si aspetta che sparisca (launchctl print fallisce), al massimo 5 s per servizio…
for s in "${SERVIZI[@]}"; do
  ANDATO=no
  for _ in $(seq 1 50); do
    if ! launchctl print "$DOMINIO/$s" >/dev/null 2>&1; then ANDATO=si; break; fi
    sleep 0.1
  done
  [ "$ANDATO" = si ] \
    || stop "$s non si spegne (launchctl bootout): aspetta qualche secondo e rilancia lo script."
done
# …poi bootstrap, con due tentativi in più a distanza di un secondo.
for s in "${SERVIZI[@]}"; do
  CARICATO=no
  for tentativo in 1 2 3; do
    if launchctl bootstrap "$DOMINIO" "$AGENTI/$s.plist"; then CARICATO=si; break; fi
    if [ "$tentativo" -lt 3 ]; then
      echo "   $s non ancora caricato: riprovo tra 1 s (tentativo $((tentativo + 1)) di 3)."
      sleep 1
    fi
  done
  [ "$CARICATO" = si ] || stop "launchctl non carica $s (3 tentativi)."
done
echo "5/6 servizi caricati: OK"

# 6. controllo finale
sleep 5
for s in "${SERVIZI[@]}"; do
  # R-615-7: output salvato prima (con pipefail un SIGPIPE di grep -q darebbe un falso «non gira»)
  STATO="$(launchctl print "$DOMINIO/$s" 2>/dev/null || true)"
  case "$STATO" in
    *"state = running"*) ;;
    *) stop "$s non gira: guarda $GAS/.gas_voce/${s#com.gas.}.log" ;;
  esac
done
# R-615-1: senza GAS_VOICE_PORT nel .env grep esce con 1: `|| true`, se no set -e ferma
# lo script in silenzio (porta di default 8765). V-2 bot #323: vale la PRIMA riga, come
# per il server e per l'ascolto (gas._carica_dotenv).
# R-622-1: un commento in linea («9001 # era 8765») si toglie prima di tenere le cifre.
# V-1 bot #328: la porta si legge con valore_env, come il token (prima riga, regole di Gas).
PORTA="$(valore_env GAS_VOICE_PORT || true)"
PORTA="${PORTA//[^0-9]/}"
# V-3 ve #323: il server può metterci qualche secondo ad ascoltare: si riprova per 30 s.
PRONTO=no
for _ in $(seq 1 30); do
  if nc -z 127.0.0.1 "${PORTA:-8765}" 2>/dev/null; then PRONTO=si; break; fi
  sleep 1
done
[ "$PRONTO" = si ] \
  || stop "il server voce non risponde su 127.0.0.1:${PORTA:-8765}: guarda $GAS/.gas_voce/voce.server.log"
# …e i servizi devono essere ancora accesi dopo l'attesa (uno che parte e cade subito).
for s in "${SERVIZI[@]}"; do
  STATO="$(launchctl print "$DOMINIO/$s" 2>/dev/null || true)"
  case "$STATO" in
    *"state = running"*) ;;
    *) stop "$s si è fermato dopo l'avvio: guarda $GAS/.gas_voce/${s#com.gas.}.log" ;;
  esac
done
if [ -n "$(valore_env GAS_VOICE_URL || true)" ]; then
  echo "AVVISO: nel .env c'è GAS_VOICE_URL: l'ascolto manda le richieste lì, ma questo controllo ha guardato solo il server sul Mac."
fi
echo "6/6 tutto acceso: dì «Hey Jarvis» e aspetta il bip."
echo "La prima volta macOS chiede il permesso del microfono: rispondi «Consenti»."
