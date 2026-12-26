#!/bin/bash -p
# Lanciatore della gabbia di Gas (fetta 2b; S-2 del secondo passaggio di M1 sulla #544).
#
#   lancia <id-della-copia> <programma> [argomenti...]
#
# Installato da scripts/gabbia/installa.sh in "/Library/Application Support/Gas/lancia" (di root,
# 755: né Gas né l'utente separato lo possono cambiare). È l'unico programma, oltre a
# «kill -9 -1», che la regola sudo lascia lanciare all'utente di Gas come utente separato. Il
# profilo, i parametri della gabbia e l'ambiente li scrive lui: chi lo chiama sceglie solo l'id di
# una copia e il comando da farci girare, quindi non può passare un altro profilo né «-D COPIA=/».
#
# «bash -p»: niente file di avvio né funzioni prese dall'ambiente.
# Dopo ogni modifica va rilanciato installa.sh (il doctor confronta l'impronta SHA-256).
set -euo pipefail
export PATH=/usr/bin:/bin:/usr/sbin:/sbin LC_ALL=C

MADRE="/Users/Shared/gas-prove"
PROFILO="/Library/Application Support/Gas/gabbia.sb"
PROXY="http://127.0.0.1:47821"   # la porta è la stessa di gabbia.sb e di modules/gabbia/rete.py

stop() {
  echo "gabbia: $1" >&2
  exit 64
}

ID="${1:-}"
PROGRAMMA="${2:-}"
# g- = copia di lavoro, p- = copia di prova della sonda (modules/gabbia)
[[ "$ID" =~ ^[gp]-[0-9a-f]{16}$ ]] || stop "id della copia non valido"
# Un programma con «=» env lo leggerebbe come una variabile.
[[ "$PROGRAMMA" == /* && "$PROGRAMMA" != *=* ]] || stop "il programma va indicato con un percorso assoluto"
COPIA="$MADRE/$ID"
if [ -L "$COPIA" ] || [ ! -d "$COPIA" ]; then
  stop "copia assente"
fi
shift
cd "$COPIA"
# GIT_CONFIG_NOSYSTEM: la configurazione di sistema del git di Homebrew sta in una cartella vietata, e
# git si fermerebbe (R-1104G-3).
exec /usr/bin/sandbox-exec -f "$PROFILO" -D "COPIA=$COPIA" -D "TMP=$COPIA/.tmp" \
  /usr/bin/env -i "PATH=$PATH" "HOME=$COPIA/.tmp" "TMPDIR=$COPIA/.tmp" \
  "HTTPS_PROXY=$PROXY" "https_proxy=$PROXY" "HTTP_PROXY=$PROXY" "http_proxy=$PROXY" \
  GIT_CONFIG_NOSYSTEM=1 \
  "$@"
