#!/bin/bash
# Installa la gabbia dei comandi di Gas sul Mac (fetta 2a, reports/proposta_comandi_mac.md).
# Da lanciare UNA volta, dalla cartella di Gas, con la password dell'amministratore:
#
#   sudo bash scripts/gabbia/installa.sh <utente-di-gas>
#
# Cosa fa (idempotente: rilanciarlo non rompe niente):
#   1. gruppo condiviso (default gasgabbia) con dentro l'utente di Gas;
#   2. utente separato nascosto, senza login (default _gasprove);
#   3. cartella madre /Users/Shared/gas-prove dell'utente di Gas, del gruppo, 2750
#      (l'utente separato non ci può scrivere: regola 6 del §5 della proposta);
#   4. profilo Seatbelt in "/Library/Application Support/Gas/gabbia.sb", di root, 644;
#   5. regola sudo in /etc/sudoers.d/gas-gabbia, controllata con visudo: l'utente di Gas può
#      lanciare come utente separato SOLO sandbox-exec e kill -9 -1. Col «*» finale la regola fissa
#      l'utente di destinazione, non il profilo (review #1071): la barriera è il comando costruito
#      da modules/gabbia, che rifiuta un programma che non sia un percorso assoluto.
# Non installa niente da Internet e non tocca il resto del sistema.
set -euo pipefail

if [ "$(id -u)" -ne 0 ]; then
  echo "STOP: serve sudo (sudo bash scripts/gabbia/installa.sh <utente-di-gas>)" >&2
  exit 1
fi
OPERATORE="${1:-}"
UTENTE="${GAS_GABBIA_UTENTE:-_gasprove}"
GRUPPO="${GAS_GABBIA_GRUPPO:-gasgabbia}"
NOME_OK='^[A-Za-z0-9_-]{1,32}$'
for nome in "$OPERATORE" "$UTENTE" "$GRUPPO"; do
  if ! [[ "$nome" =~ $NOME_OK ]]; then
    echo "STOP: nome non valido: '$nome'" >&2
    exit 1
  fi
done
# R-1071-2: l'utente separato non può essere root né l'utente di Gas.
if [ "$UTENTE" = "root" ] || [ "$UTENTE" = "$OPERATORE" ]; then
  echo "STOP: l'utente separato non può essere '$UTENTE'" >&2
  exit 1
fi
if ! id -u "$OPERATORE" >/dev/null 2>&1; then
  echo "STOP: l'utente di Gas '$OPERATORE' non esiste" >&2
  exit 1
fi
QUI="$(cd "$(dirname "$0")" && pwd)"
PROFILO_DIR="/Library/Application Support/Gas"
PROFILO="$PROFILO_DIR/gabbia.sb"
MADRE="/Users/Shared/gas-prove"
REGOLA="/etc/sudoers.d/gas-gabbia"

# Primo numero libero fra 400 e 499 (account di servizio, nascosti dal login).
libero() {
  local usati
  usati="$(dscl . -list "$1" "$2" | awk '{print $2}')"
  for n in $(seq 400 499); do
    if ! grep -qx "$n" <<<"$usati"; then echo "$n"; return 0; fi
  done
  return 1
}

# 1. Gruppo
if ! dscl . -read "/Groups/$GRUPPO" >/dev/null 2>&1; then
  GID_G="$(libero /Groups PrimaryGroupID)"
  dseditgroup -o create -i "$GID_G" -r "Gas gabbia" "$GRUPPO"
  echo "gruppo $GRUPPO creato (gid $GID_G)"
fi
GID_G="$(dscl . -read "/Groups/$GRUPPO" PrimaryGroupID | awk '{print $2}')"
dseditgroup -o edit -a "$OPERATORE" -t user "$GRUPPO"

# 2. Utente separato. Se esiste già, deve essere un account di servizio (uid 400-499, senza
# login): mai un account vero, altrimenti la regola sudo darebbe i suoi poteri (R-1071-2).
if dscl . -read "/Users/$UTENTE" >/dev/null 2>&1; then
  UID_U="$(dscl . -read "/Users/$UTENTE" UniqueID | awk '{print $2}')"
  SHELL_U="$(dscl . -read "/Users/$UTENTE" UserShell | awk '{print $2}')"
  NOME_U="$(dscl . -read "/Users/$UTENTE" RealName | tail -n 1 | sed 's/^ *//; s/^RealName: *//')"
  GID_U="$(dscl . -read "/Users/$UTENTE" PrimaryGroupID | awk '{print $2}')"
  # review #1072: «nostro» solo col segno RealName e il gruppo della gabbia, non col solo uid
  if [ "$UID_U" -lt 400 ] || [ "$UID_U" -gt 499 ] || [ "$SHELL_U" != "/usr/bin/false" ] \
     || [ "$NOME_U" != "Gas gabbia" ] || [ "$GID_U" != "$GID_G" ]; then
    echo "STOP: l'utente '$UTENTE' esiste già e non è l'account di servizio della gabbia" >&2
    exit 1
  fi
else
  UID_U="$(libero /Users UniqueID)"
  dscl . -create "/Users/$UTENTE"
  dscl . -create "/Users/$UTENTE" UniqueID "$UID_U"
  dscl . -create "/Users/$UTENTE" PrimaryGroupID "$GID_G"
  dscl . -create "/Users/$UTENTE" UserShell /usr/bin/false
  dscl . -create "/Users/$UTENTE" NFSHomeDirectory /var/empty
  dscl . -create "/Users/$UTENTE" RealName "Gas gabbia"
  dscl . -create "/Users/$UTENTE" Password '*'
  dscl . -create "/Users/$UTENTE" IsHidden 1
  echo "utente $UTENTE creato (uid $UID_U)"
fi
dseditgroup -o edit -a "$UTENTE" -t user "$GRUPPO"

# 3. Cartella madre (R-1071-7: /Users/Shared è scrivibile da tutti, quindi niente collegamenti)
if [ -L "$MADRE" ] || { [ -e "$MADRE" ] && [ ! -d "$MADRE" ]; }; then
  echo "STOP: $MADRE esiste e non è una cartella vera" >&2
  exit 1
fi
if [ -d "$MADRE" ]; then
  # review #1072: una madre già esistente va bene solo se è dell'utente di Gas
  if [ "$(stat -f %Su "$MADRE")" != "$OPERATORE" ]; then
    echo "STOP: $MADRE esiste e non è dell'utente di Gas" >&2
    exit 1
  fi
else
  mkdir "$MADRE"
fi
chown -h "$OPERATORE:$GRUPPO" "$MADRE"
chmod -h -N "$MADRE"
chmod -h 2750 "$MADRE"

# 4. Profilo Seatbelt
install -d -o root -g wheel -m 755 "$PROFILO_DIR"
install -o root -g wheel -m 644 "$QUI/gabbia.sb" "$PROFILO"

# 5. Regola sudo (controllata prima di installarla)
TMP_REGOLA="$(mktemp)"
trap 'rm -f "$TMP_REGOLA"' EXIT
cat > "$TMP_REGOLA" <<EOF
# Gas: gabbia dei comandi (scripts/gabbia/installa.sh, reports/proposta_comandi_mac.md).
# L'utente di Gas lancia come $UTENTE solo la gabbia col profilo fisso e l'uccisione dei suoi processi.
$OPERATORE ALL=($UTENTE) NOPASSWD: /usr/bin/sandbox-exec -f /Library/Application\ Support/Gas/gabbia.sb *
$OPERATORE ALL=($UTENTE) NOPASSWD: /bin/kill -9 -1
EOF
visudo -cf "$TMP_REGOLA"
install -o root -g wheel -m 440 "$TMP_REGOLA" "$REGOLA"

echo "Gabbia installata. Controllo, come utente di Gas, dalla cartella di Gas:"
echo "  python3 gas.py doctor   (riga «Gabbia Mac»)"
