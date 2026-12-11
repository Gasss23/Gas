#!/usr/bin/env bash
# R5 — prepara il server di Gas (Netcup KVM x86, Debian 12/13 o Ubuntu 24.04+). Guida passo
# passo: reports/guida_server_netcup.md. Si lancia come root e si può rilanciare (idempotente):
# ogni passo controlla prima se è già fatto.
#
# Cosa fa: aggiornamenti automatici, fail2ban, muro di rete (solo la porta SSH), utente
# amministratore con chiave, accesso SSH solo con chiave e niente root, utente «gas» senza
# privilegi, memoria di scambio, recinto bwrap, copia del repo, ambiente Python, servizi
# systemd (bot Telegram sempre acceso, giro notturno col timer, ripresa al boot, allarme se
# cade, controllo «uomo morto»).
#
# NIENTE SEGRETI QUI: le chiavi stanno nel .env di Gas sul server, che riempie l'operatore.
# L'unica chiave che lo script crea è la chiave di deploy del repo, che resta sul server
# (si stampa solo la parte pubblica, da aggiungere su GitHub in sola lettura).
#
# Variabili (tutte facoltative tranne CHIAVE_SSH al primo giro):
#   CHIAVE_SSH=/percorso/chiave.pub   chiave pubblica dell'operatore per l'utente amministratore
#   ADMIN_UTENTE=amministratore       utente che entra in SSH e usa sudo
#   GAS_UTENTE=gas                    utente che fa girare Gas (niente sudo, niente SSH)
#   GAS_REPO_URL=git@github.com:Gasss23/Gas.git
#   GAS_ORA_NOTTE=03:00               orario del giro notturno
#   SWAP_GB=4                         memoria di scambio (0 = non crearla)
#   GAS_MEMORIA_MAX=4G                tetto di RAM per i servizi di Gas
#   GAS_FUSO=Europe/Rome              fuso orario del server (giro notturno, promemoria)
#
# Solo per i test: `installa_server.sh --solo-unita CARTELLA` scrive i file di systemd
# generati in CARTELLA e non tocca il sistema (non serve root).
set -euo pipefail

QUI="$(cd "$(dirname "$0")" && pwd -P)"
ADMIN_UTENTE="${ADMIN_UTENTE:-amministratore}"
GAS_UTENTE="${GAS_UTENTE:-gas}"
CHIAVE_SSH="${CHIAVE_SSH:-}"
GAS_REPO_URL="${GAS_REPO_URL:-git@github.com:Gasss23/Gas.git}"
GAS_ORA_NOTTE="${GAS_ORA_NOTTE:-03:00}"
SWAP_GB="${SWAP_GB:-4}"
GAS_MEMORIA_MAX="${GAS_MEMORIA_MAX:-4G}"
GAS_FUSO="${GAS_FUSO:-Europe/Rome}"
CASA_GAS="/home/$GAS_UTENTE"
CARTELLA="$CASA_GAS/Gas"
UNITA=(gas-telegram.service gas-notte.service gas-notte.timer gas-sottofondo-riprendi.service
       gas-allarme@.service gas-controllo.service gas-controllo.timer)

stop() { echo "STOP: $*" >&2; exit 1; }
passo() { printf '\n== %s\n' "$*"; }

controlla_valori() {
  local u
  for u in "$ADMIN_UTENTE" "$GAS_UTENTE"; do
    [[ "$u" =~ ^[a-z_][a-z0-9_-]{0,31}$ ]] || stop "nome utente non valido: $u"
  done
  [ "$ADMIN_UTENTE" != "$GAS_UTENTE" ] || stop "ADMIN_UTENTE e GAS_UTENTE devono essere diversi"
  [[ "$GAS_ORA_NOTTE" =~ ^([01][0-9]|2[0-3]):[0-5][0-9]$ ]] || stop "GAS_ORA_NOTTE va scritto HH:MM"
  [[ "$SWAP_GB" =~ ^([0-9]|1[0-6])$ ]] || stop "SWAP_GB va da 0 a 16"
  [[ "$GAS_MEMORIA_MAX" =~ ^[1-9][0-9]*[MG]$ ]] || stop "GAS_MEMORIA_MAX come 4G o 3500M"
  [[ "$GAS_FUSO" =~ ^[A-Za-z_]+(/[A-Za-z_]+)+$ ]] || stop "GAS_FUSO come Europe/Rome"
}

controlla_copia_root() {
  # Da root si eseguono questo script e i modelli delle unità: devono essere di root e non
  # scrivibili da altri, se no gas (o chiunque) potrebbe decidere cosa gira da root.
  local f d="$QUI"
  # Anche ogni cartella sopra (R-940R5-2): se una fosse scrivibile da gas, potrebbe scambiare
  # la copia tra questo controllo e il passo 12. Va bene /root/server, non /tmp né /home/gas.
  while [ "$d" != "/" ]; do
    d="$(dirname "$d")"
    [ "$(stat -c %u "$d")" = 0 ] || stop "$d non è di root: metti gli script in /root/server"
    [ -z "$(find "$d" -maxdepth 0 -perm /022)" ] || stop "$d è scrivibile da altri: metti gli script in /root/server"
  done
  for f in "$QUI" "$QUI/systemd" "$QUI/$(basename "$0")" "$QUI"/systemd/*.in; do
    [ "$(stat -c %u "$f")" = 0 ] || stop "$f non è di root: ricopia gli script come dice la guida"
    [ -z "$(find "$f" -maxdepth 0 -perm /022)" ] || stop "$f è scrivibile da altri: chmod go-w"
  done
}

genera_unita() {  # $1 = cartella di destinazione
  local dest="$1" u
  mkdir -p "$dest"
  for u in "${UNITA[@]}"; do
    sed -e "s|@UTENTE@|$GAS_UTENTE|g" -e "s|@CARTELLA@|$CARTELLA|g" \
        -e "s|@ORA@|$GAS_ORA_NOTTE|g" -e "s|@MEMORIA@|$GAS_MEMORIA_MAX|g" \
        "$QUI/systemd/$u.in" > "$dest/$u.nuovo"
    if grep -q '@[A-Z]*@' "$dest/$u.nuovo"; then
      rm -f "$dest/$u.nuovo"
      stop "segnaposto non sostituito in $u"
    fi
    mv "$dest/$u.nuovo" "$dest/$u"
  done
}

if [ "${1:-}" = "--solo-unita" ]; then
  controlla_valori
  genera_unita "${2:?serve la cartella di destinazione}"
  exit 0
fi

[ "$(id -u)" -eq 0 ] || stop "lancialo come root (sudo bash $0)"
cd /   # i comandi «sudo -u gas» non devono partire da una cartella che gas non può leggere
[ -r /etc/os-release ] || stop "sistema non riconosciuto"
# shellcheck disable=SC1091
. /etc/os-release
case "${ID:-}:${ID_LIKE:-}" in
  debian:*|ubuntu:*|*:*debian*) ;;
  *) stop "serve Debian o Ubuntu (trovato: ${ID:-?})" ;;
esac
controlla_valori
controlla_copia_root
export DEBIAN_FRONTEND=noninteractive

passo "1. Pacchetti, fuso orario e aggiornamenti automatici"
apt-get update -q
apt-get install -y -q git python3 python3-venv python3-pip ufw fail2ban python3-systemd \
  unattended-upgrades bubblewrap curl ca-certificates sudo
[ -e "/usr/share/zoneinfo/$GAS_FUSO" ] || stop "fuso orario sconosciuto: $GAS_FUSO"
timedatectl set-timezone "$GAS_FUSO"
cat > /etc/apt/apt.conf.d/20auto-upgrades <<'EOF'
APT::Periodic::Update-Package-Lists "1";
APT::Periodic::Unattended-Upgrade "1";
EOF
# Riavvio automatico dopo gli aggiornamenti che lo chiedono, dopo il giro notturno
cat > /etc/apt/apt.conf.d/52gas-riavvio <<'EOF'
Unattended-Upgrade::Automatic-Reboot "true";
Unattended-Upgrade::Automatic-Reboot-Time "04:30";
EOF
systemctl enable --now unattended-upgrades >/dev/null 2>&1 || true

passo "2. fail2ban (blocca chi sbaglia l'accesso SSH)"
cat > /etc/fail2ban/jail.d/gas-sshd.conf <<'EOF'
[sshd]
enabled = true
backend = systemd
maxretry = 5
findtime = 10m
bantime = 1h
EOF
systemctl enable fail2ban >/dev/null 2>&1
systemctl restart fail2ban

passo "3. Utente amministratore ($ADMIN_UTENTE) e utente di Gas ($GAS_UTENTE)"
if ! id "$ADMIN_UTENTE" >/dev/null 2>&1; then
  useradd -m -s /bin/bash -G sudo "$ADMIN_UTENTE"
  echo "  creato $ADMIN_UTENTE: dagli una password per sudo con: passwd $ADMIN_UTENTE"
fi
usermod -aG sudo "$ADMIN_UTENTE"
if ! id "$GAS_UTENTE" >/dev/null 2>&1; then
  useradd -m -s /bin/bash "$GAS_UTENTE"
  passwd -l "$GAS_UTENTE" >/dev/null
fi
# Gas non deve mai avere sudo
if id -nG "$GAS_UTENTE" | tr ' ' '\n' | grep -qx sudo; then
  gpasswd -d "$GAS_UTENTE" sudo >/dev/null
fi
chmod 750 "$CASA_GAS"

passo "4. Chiave SSH dell'amministratore"
casa_admin="$(getent passwd "$ADMIN_UTENTE" | cut -d: -f6)"
install -d -m 700 -o "$ADMIN_UTENTE" -g "$ADMIN_UTENTE" "$casa_admin/.ssh"
chiavi="$casa_admin/.ssh/authorized_keys"
touch "$chiavi"; chown "$ADMIN_UTENTE:$ADMIN_UTENTE" "$chiavi"; chmod 600 "$chiavi"
if [ -n "$CHIAVE_SSH" ]; then
  [ -r "$CHIAVE_SSH" ] || stop "CHIAVE_SSH non leggibile: $CHIAVE_SSH"
  riga="$(head -n 1 "$CHIAVE_SSH")"
  [[ "$riga" =~ ^(ssh-ed25519|ssh-rsa|ecdsa-sha2-nistp(256|384|521)|sk-ssh-ed25519@openssh.com)\ [A-Za-z0-9+/=]+ ]] \
    || stop "CHIAVE_SSH non sembra una chiave pubblica SSH"
  grep -qxF "$riga" "$chiavi" || printf '%s\n' "$riga" >> "$chiavi"
fi

passo "5. SSH solo con chiave, niente root, solo $ADMIN_UTENTE"
if grep -qE '^(ssh-|ecdsa-|sk-)' "$chiavi"; then
  cat > /etc/ssh/sshd_config.d/10-gas.conf <<EOF
PermitRootLogin no
PasswordAuthentication no
KbdInteractiveAuthentication no
PubkeyAuthentication yes
AllowUsers $ADMIN_UTENTE
EOF
  if sshd -t; then
    systemctl try-reload-or-restart ssh 2>/dev/null || systemctl try-reload-or-restart sshd
    echo "  FATTO. PRIMA di chiudere questa finestra prova da un'altra: ssh $ADMIN_UTENTE@<indirizzo>"
  else
    rm -f /etc/ssh/sshd_config.d/10-gas.conf
    stop "configurazione SSH non valida: tolta, niente cambiato"
  fi
else
  echo "  SALTATO: $ADMIN_UTENTE non ha ancora una chiave (rilancia con CHIAVE_SSH=...). Niente blocco dell'accesso."
fi

passo "6. Muro di rete: solo SSH in entrata"
ufw default deny incoming >/dev/null
ufw default allow outgoing >/dev/null
ufw allow OpenSSH >/dev/null 2>&1 || ufw allow 22/tcp >/dev/null
ufw --force enable >/dev/null
ufw status | head -n 5

passo "7. Memoria di scambio (${SWAP_GB} GB)"
if [ "$SWAP_GB" -gt 0 ] && ! swapon --show=NAME --noheadings | grep -q .; then
  fallocate -l "${SWAP_GB}G" /swapfile || dd if=/dev/zero of=/swapfile bs=1M count=$((SWAP_GB * 1024))
  chmod 600 /swapfile
  mkswap /swapfile >/dev/null
  swapon /swapfile
  grep -q '^/swapfile ' /etc/fstab || echo '/swapfile none swap sw 0 0' >> /etc/fstab
else
  echo "  già presente o non richiesta"
fi

passo "8. Recinto bwrap (GAS_SANDBOX_MODE=os_strict ha bisogno degli user namespace)"
# Ubuntu 24.04+ li limita con AppArmor: su una macchina dedicata a Gas si permettono (scelta
# dichiarata nella guida). Su Debian la chiave non esiste e non serve.
if sysctl -n kernel.apparmor_restrict_unprivileged_userns >/dev/null 2>&1; then
  echo 'kernel.apparmor_restrict_unprivileged_userns = 0' > /etc/sysctl.d/60-gas-bwrap.conf
  sysctl -q -p /etc/sysctl.d/60-gas-bwrap.conf
fi
if sudo -u "$GAS_UTENTE" bwrap --unshare-all --ro-bind / / /bin/true >/dev/null 2>&1; then
  echo "  bwrap OK"
else
  echo "  ATTENZIONE: bwrap non parte: il recinto stretto di Gas resterà chiuso (fail-closed)"
fi

passo "9. Copia del repo per $GAS_UTENTE"
# Nella casa di gas tutto si fa COME gas: da root un collegamento messo lì (es. .ssh → /etc)
# farebbe cambiare proprietario o permessi a file di sistema.
sudo -u "$GAS_UTENTE" install -d -m 700 "$CASA_GAS/.ssh"
chiave_deploy="$CASA_GAS/.ssh/id_ed25519"
if [ ! -f "$chiave_deploy" ]; then
  sudo -u "$GAS_UTENTE" ssh-keygen -q -t ed25519 -N "" -C "gas-server-deploy" -f "$chiave_deploy"
fi
if ! sudo -u "$GAS_UTENTE" ssh-keygen -F github.com -f "$CASA_GAS/.ssh/known_hosts" >/dev/null 2>&1; then
  # Le chiavi di github.com dall'elenco ufficiale, scaricato in HTTPS (niente fiducia alla cieca)
  chiavi_github="$(curl -fsS --max-time 30 https://api.github.com/meta | python3 -c '
import json, sys
for k in json.load(sys.stdin).get("ssh_keys", []):
    print("github.com " + k)')" || stop "non riesco a scaricare le chiavi di github.com da api.github.com"
  grep -q '^github.com ssh-ed25519 ' <<<"$chiavi_github" || stop "elenco delle chiavi di github.com vuoto o strano"
  printf '%s\n' "$chiavi_github" | sudo -u "$GAS_UTENTE" tee -a "$CASA_GAS/.ssh/known_hosts" >/dev/null
  echo "  chiavi di github.com registrate (dall'elenco ufficiale in HTTPS)"
fi
if [ -d "$CARTELLA/.git" ]; then
  sudo -u "$GAS_UTENTE" git -C "$CARTELLA" pull --ff-only || echo "  ATTENZIONE: git pull non riuscito (modifiche locali?)"
elif sudo -u "$GAS_UTENTE" git clone -q "$GAS_REPO_URL" "$CARTELLA"; then
  echo "  repo copiato in $CARTELLA"
else
  echo "  REPO NON COPIATO: aggiungi su GitHub questa chiave di deploy (sola lettura), poi rilancia lo script:"
  sudo -u "$GAS_UTENTE" cat "$chiave_deploy.pub"
  exit 0
fi

passo "10. Ambiente Python"
if [ ! -x "$CARTELLA/.venv/bin/python" ]; then
  sudo -u "$GAS_UTENTE" python3 -m venv "$CARTELLA/.venv"
fi
sudo -u "$GAS_UTENTE" "$CARTELLA/.venv/bin/pip" install -q --upgrade pip
sudo -u "$GAS_UTENTE" "$CARTELLA/.venv/bin/pip" install -q -r "$CARTELLA/requirements.txt"

passo "11. File delle chiavi (.env)"
[ ! -L "$CARTELLA/.env" ] || stop "$CARTELLA/.env è un collegamento: deve essere un file vero"
[ ! -e "$CARTELLA/.env" ] || [ -f "$CARTELLA/.env" ] || stop "$CARTELLA/.env non è un file normale"
if [ ! -e "$CARTELLA/.env" ]; then
  sudo -u "$GAS_UTENTE" install -m 600 /dev/null "$CARTELLA/.env"
  echo "  creato vuoto: riempilo come dice la guida (passo 6), poi rilancia lo script"
fi
sudo -u "$GAS_UTENTE" chmod 600 "$CARTELLA/.env" || stop "$CARTELLA/.env deve appartenere a $GAS_UTENTE"

passo "12. Servizi di systemd"
genera_unita /etc/systemd/system
systemctl daemon-reload
systemctl enable gas-telegram.service gas-sottofondo-riprendi.service gas-notte.timer gas-controllo.timer >/dev/null
if sudo -u "$GAS_UTENTE" grep -qE '^[[:space:]]*(export[[:space:]]+)?TELEGRAM_BOT_TOKEN=.+' "$CARTELLA/.env"; then
  systemctl restart gas-telegram.service
  systemctl start gas-notte.timer gas-controllo.timer
  echo "  avviati. Stato: systemctl status gas-telegram"
else
  echo "  abilitati ma NON avviati: nel .env manca TELEGRAM_BOT_TOKEN"
fi

passo "Fatto"
echo "Controllo finale (guida, passo 8): sudo -u $GAS_UTENTE bash -c 'cd $CARTELLA && .venv/bin/python gas.py doctor'"
