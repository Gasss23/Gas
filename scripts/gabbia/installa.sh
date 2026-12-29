#!/bin/bash
# Installa la gabbia dei comandi di Gas sul Mac (fette 2a e 2b, reports/proposta_comandi_mac.md).
# Da lanciare UNA volta, dalla cartella di Gas, con la password dell'amministratore:
#
#   sudo bash scripts/gabbia/installa.sh <utente-di-gas>
#
# Cosa fa (idempotente: rilanciarlo non rompe niente, e va rilanciato dopo ogni modifica di
# gabbia.sb o di lancia.sh, altrimenti il doctor dà FAIL):
#   1. gruppo condiviso (default gasgabbia) con dentro l'utente di Gas;
#   2. utente separato nascosto, senza login (default _gasprove);
#   3. cartella madre /Users/Shared/gas-prove dell'utente di Gas, del gruppo, 2750
#      (l'utente separato non ci può scrivere: regola 6 del §5 della proposta);
#   4. profilo Seatbelt e lanciatore in "/Library/Application Support/Gas/" (gabbia.sb 644,
#      lancia 755), di root;
#   5. regola sudo in /etc/sudoers.d/gas-gabbia, controllata con visudo: l'utente di Gas può
#      lanciare come utente separato SOLO il lanciatore e kill -9 -1. Il lanciatore scrive da sé
#      profilo e parametri, quindi il «*» della regola lascia scegliere solo copia e comando (S-2).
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
# S-3 (secondo passaggio di M1 su 0b604d82): gli account di servizio cominciano con «_». In sudoers
# un nome come ALL vorrebbe dire «tutti», root compreso.
if ! [[ "$UTENTE" =~ ^_[A-Za-z0-9_-]{1,31}$ ]]; then
  echo "STOP: il nome dell'utente separato deve cominciare con «_»: '$UTENTE'" >&2
  exit 1
fi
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
LANCIA="$PROFILO_DIR/lancia"
MADRE="/Users/Shared/gas-prove"
REGOLA="/etc/sudoers.d/gas-gabbia"

# Segno della gabbia: il RealName di gruppo e utente. Un gruppo o un utente esistente si usa solo
# se ha questo segno (S-6, secondo passaggio di M1).
SEGNO="Gas gabbia"
nome_reale() {
  { dscl . -read "$1" RealName 2>/dev/null || true; } | tail -n 1 | sed 's/^ *//; s/^RealName: *//'
}
# Un numero fra 400 e 499 (account di servizio, nascosti dal login)?
di_servizio() {
  [[ "$1" =~ ^[0-9]+$ ]] && [ "$1" -ge 400 ] && [ "$1" -le 499 ]
}

# Primo numero libero fra 400 e 499 (account di servizio, nascosti dal login).
libero() {
  local usati
  usati="$(dscl . -list "$1" "$2" | awk '{print $2}')"
  for n in $(seq 400 499); do
    if ! grep -qx "$n" <<<"$usati"; then echo "$n"; return 0; fi
  done
  return 1
}

# 1. Gruppo. Se esiste già deve essere quello della gabbia (segno e gid 400-499): con
# GAS_GABBIA_GRUPPO=admin l'utente separato finirebbe fra gli amministratori (S-6).
if dscl . -read "/Groups/$GRUPPO" >/dev/null 2>&1; then
  GID_G="$({ dscl . -read "/Groups/$GRUPPO" PrimaryGroupID 2>/dev/null || true; } | awk '{print $2}')"
  if [ "$(nome_reale "/Groups/$GRUPPO")" != "$SEGNO" ] || ! di_servizio "$GID_G"; then
    echo "STOP: il gruppo '$GRUPPO' esiste già e non è quello della gabbia" >&2
    exit 1
  fi
else
  GID_G="$(libero /Groups PrimaryGroupID)"
  dseditgroup -o create -i "$GID_G" -r "$SEGNO" "$GRUPPO"
  echo "gruppo $GRUPPO creato (gid $GID_G)"
fi
dseditgroup -o edit -a "$OPERATORE" -t user "$GRUPPO"

# 2. Utente separato. Se esiste già, deve essere l'account di servizio della gabbia (segno e
# uid 400-499): mai un account vero, altrimenti la regola sudo darebbe i suoi poteri
# (R-1071-2, review #1072). Alla creazione il segno si scrive per primo, così un'installazione
# interrotta si completa rilanciando (S-6); gli attributi da account di servizio (gruppo, niente
# login, niente home, niente password, nascosto) si riscrivono a ogni giro.
if dscl . -read "/Users/$UTENTE" >/dev/null 2>&1; then
  if [ "$(nome_reale "/Users/$UTENTE")" != "$SEGNO" ]; then
    echo "STOP: l'utente '$UTENTE' esiste già e non è l'account di servizio della gabbia" >&2
    echo "(se è il resto di un'installazione interrotta: sudo dscl . -delete /Users/$UTENTE)" >&2
    exit 1
  fi
  UID_U="$({ dscl . -read "/Users/$UTENTE" UniqueID 2>/dev/null || true; } | awk '{print $2}')"
  if [ -z "$UID_U" ]; then
    UID_U="$(libero /Users UniqueID)"
    dscl . -create "/Users/$UTENTE" UniqueID "$UID_U"
  fi
  if ! di_servizio "$UID_U"; then
    echo "STOP: l'utente '$UTENTE' ha uid $UID_U, non da account di servizio (400-499)" >&2
    exit 1
  fi
else
  UID_U="$(libero /Users UniqueID)"
  dscl . -create "/Users/$UTENTE"
  dscl . -create "/Users/$UTENTE" RealName "$SEGNO"
  dscl . -create "/Users/$UTENTE" UniqueID "$UID_U"
  echo "utente $UTENTE creato (uid $UID_U)"
fi
dscl . -create "/Users/$UTENTE" PrimaryGroupID "$GID_G"
dscl . -create "/Users/$UTENTE" UserShell /usr/bin/false
dscl . -create "/Users/$UTENTE" NFSHomeDirectory /var/empty
dscl . -create "/Users/$UTENTE" Password '*'
dscl . -create "/Users/$UTENTE" IsHidden 1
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

# 4. Profilo Seatbelt e lanciatore
install -d -o root -g wheel -m 755 "$PROFILO_DIR"
install -o root -g wheel -m 644 "$QUI/gabbia.sb" "$PROFILO"
install -o root -g wheel -m 755 "$QUI/lancia.sh" "$LANCIA"

# 5. Regola sudo (controllata prima di installarla)
TMP_REGOLA="$(mktemp)"
trap 'rm -f "$TMP_REGOLA"' EXIT
cat > "$TMP_REGOLA" <<EOF
# Gas: gabbia dei comandi (scripts/gabbia/installa.sh, reports/proposta_comandi_mac.md).
# L'utente di Gas lancia come $UTENTE solo il lanciatore della gabbia e l'uccisione dei suoi processi.
$OPERATORE ALL=($UTENTE) NOPASSWD: /Library/Application\ Support/Gas/lancia *
$OPERATORE ALL=($UTENTE) NOPASSWD: /bin/kill -9 -1
EOF
visudo -cf "$TMP_REGOLA"
install -o root -g wheel -m 440 "$TMP_REGOLA" "$REGOLA"

echo "Gabbia installata. Controllo, come utente di Gas, dalla cartella di Gas:"
echo "  python3 gas.py doctor   (riga «Gabbia Mac»)"
