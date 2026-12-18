#!/bin/bash
# Spegne il servizio launchd del bot Telegram di Gas sul Mac.
# Uso:  bash scripts/telegram/spegni.sh
# Toglie il servizio da launchd e il suo plist da ~/Library/LaunchAgents: non parte più
# nemmeno al prossimo accesso. Un bot acceso a mano in Terminal.app non lo tocca.
# Per riaccendere: bash scripts/telegram/installa.sh
set -uo pipefail
[ "$(uname -s)" = "Darwin" ] || { echo "STOP: questo script è solo per il Mac." >&2; exit 1; }
DOMINIO="gui/$(id -u)"
s=com.gas.telegram
# launchd manda il SIGTERM: il bot esce in ordine (Ctrl-C), poi, se serve, lo chiude lui.
launchctl bootout "$DOMINIO/$s" 2>/dev/null && echo "$s: spento" || echo "$s: già spento"
rm -f "$HOME/Library/LaunchAgents/$s.plist"
echo "Fatto: il bot Telegram non è più un servizio. Il log resta in ~/Library/Logs/gas-telegram.log."
