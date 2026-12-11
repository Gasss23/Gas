#!/usr/bin/env bash
# R5 — allarme «se cade» del server di Gas: un messaggio Telegram all'operatore.
#
#   allarme.sh caduto <servizio>      lo chiama systemd (OnFailure) quando un servizio cade
#   allarme.sh controlla <servizio>   «uomo morto»: se il servizio non è attivo, avvisa
# In tutti e due i modi: al massimo un avviso all'ora per servizio (il bot riparte ogni 30
# secondi e a ogni crollo systemd chiama l'allarme). L'ora conta solo dopo un invio riuscito.
#
# Token e destinatari vengono dal .env di Gas, letti riga per riga: il .env NON si esegue.
# Il token non finisce mai nella riga di comando (curl lo legge da stdin, invisibile a `ps`).
# Nel messaggio solo il nome del servizio e della macchina, mai il contenuto dei registri.
set -u

QUI="$(cd "$(dirname "$0")" && pwd)"
CARTELLA="${GAS_CARTELLA:-$(cd "$QUI/../.." && pwd)}"
ENV_FILE="$CARTELLA/.env"
SEGNI="${GAS_ALLARME_SEGNI:-$HOME/.gas_allarme}"
PAUSA_S=3600

leggi_env() {
  # ultima riga «NOME=valore» (anche con «export » davanti), senza virgolette ai bordi
  local riga
  riga="$(grep -E "^[[:space:]]*(export[[:space:]]+)?$1=" "$ENV_FILE" 2>/dev/null | tail -n 1)" || true
  riga="${riga#*=}"
  riga="${riga%$'\r'}"
  riga="${riga#\"}"; riga="${riga%\"}"
  riga="${riga#\'}"; riga="${riga%\'}"
  printf '%s' "$riga"
}

modo="${1:-}"
servizio="${2:-}"
case "$servizio" in
  ''|*[!A-Za-z0-9@._-]*) echo "allarme: nome del servizio non valido" >&2; exit 2 ;;
esac
macchina="$(hostname 2>/dev/null || echo server)"

case "$modo" in
  caduto)
    testo="⚠️ Gas: il servizio $servizio è finito con un errore su $macchina. Controlla con: journalctl -u $servizio"
    ;;
  controlla)
    if systemctl is-active --quiet "$servizio"; then
      exit 0
    fi
    testo="⚠️ Gas: il servizio $servizio non è attivo su $macchina. Controlla con: systemctl status $servizio"
    ;;
  *)
    echo "uso: allarme.sh caduto|controlla <servizio>" >&2
    exit 2
    ;;
esac

segno="$SEGNI/$servizio"
if [ -f "$segno" ]; then
  eta=$(( $(date +%s) - $(stat -c %Y "$segno" 2>/dev/null || echo 0) ))
  if [ "$eta" -lt "$PAUSA_S" ]; then
    exit 0
  fi
fi

token="$(leggi_env TELEGRAM_BOT_TOKEN)"
ids="$(leggi_env TELEGRAM_ALLOWED_IDS)"
if [ -z "$token" ] || [ -z "$ids" ]; then
  echo "allarme: TELEGRAM_BOT_TOKEN o TELEGRAM_ALLOWED_IDS mancanti in $ENV_FILE" >&2
  exit 1
fi
case "$token" in
  *[!A-Za-z0-9:_-]*) echo "allarme: TELEGRAM_BOT_TOKEN non valido" >&2; exit 1 ;;
esac

inviati=0
for id in $(printf '%s' "$ids" | tr ',' ' '); do   # come il bot: separati da virgole
  case "$id" in
    ''|*[!0-9-]*) continue ;;
  esac
  if printf 'url = "https://api.telegram.org/bot%s/sendMessage"\n' "$token" \
      | curl -fsS --max-time 15 -o /dev/null -K - \
          --data-urlencode "chat_id=$id" --data-urlencode "text=$testo"; then
    inviati=$((inviati + 1))
  else
    echo "allarme: invio a $id fallito" >&2
  fi
done
if [ "$inviati" -gt 0 ]; then
  mkdir -p "$SEGNI" 2>/dev/null && touch "$segno" 2>/dev/null
  exit 0
fi
exit 1
