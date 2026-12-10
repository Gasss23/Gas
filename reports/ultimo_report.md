# Ultimo report — 2026-12-10 — R5: preparazione del server Netcup

## DECISIONI UMANE RICHIESTE

1. Merge della PR #451 (https://github.com/Gasss23/Gas/pull/451). Tocca `scripts/` e `.github/`, quindi il bot dà neutral e il merge lo decide l'operatore.
2. R5, backup fuori dal server, **da decidere all'acquisto** (M1, 10-12). Raccomandazione: backup cifrato verso lo storage del fornitore o verso il Mac. Lo script per ora non lo fa.
3. R5, Claude sul server, **da decidere all'acquisto** (M1, 10-12). Raccomandazione: sì, perché con `GAS_SOLO_OPUS` acceso, senza Claude, Gas sul server si ferma.

## Esito

Fetta unica: **R5, preparazione del server** (chiesta da M1) — **FATTA**.

- `scripts/server/installa_server.sh`: installazione idempotente da root su Debian/Ubuntu. Fa:
  - aggiornamenti automatici con riavvio alle 04:30, fail2ban, ufw con solo SSH;
  - amministratore con chiave, SSH senza root né password (applicato solo con la chiave presente e dopo `sshd -t`);
  - utente `gas` senza sudo;
  - swap, fuso orario `Europe/Rome`, sysctl per bwrap;
  - chiave di deploy, chiavi di github.com da api.github.com in HTTPS;
  - clone o pull, venv, `.env` con permessi 600;
  - unità systemd.
  - Tutte le operazioni nella casa di gas girano come gas.
  - Lo script parte solo se la sua copia e ogni cartella sopra sono di root e non scrivibili da altri.
- `scripts/server/systemd/` (7 modelli):
  - bot Telegram sempre acceso (`Restart=always`, ogni 30 s, non si arrende mai, `KillMode=process`);
  - giro notturno col timer `Persistent` alle 03:00;
  - ripresa dei compiti al boot (`RemainAfterExit`);
  - allarme `OnFailure`;
  - controllo «uomo morto» ogni 15 minuti.
- `scripts/server/allarme.sh`: messaggio Telegram, al massimo uno all'ora per servizio, e l'ora conta solo dopo un invio riuscito. Il token passa a curl da stdin e il `.env` non viene mai eseguito.
- `tests/test_unit_server.py`: 33 passed, 1 skipped (il test «senza root» qui salta perché il container gira da root). Copre sintassi, shellcheck, unità generate, valori non validi e allarme con curl e systemctl finti. Aggiunto il passo nella CI.
- `scripts/server/` aggiunto al perimetro di review.
- Guida per l'operatore: `reports/guida_server_netcup.md`.
- Aggiornati la roadmap (R5 e capitolo 8) e lo stato del progetto.
- Su richiesta di M1, guida e stato segnano backup e Claude sul server come «da decidere all'acquisto», con la raccomandazione (ef521f09).
- Verifica esterna #451: APPROVATO CON RISERVE, solo BASSE, portate nella guida (prova del crollo, limiti dell'allarme) e nello stato (cf6e9518).

Revisore:
- #939-R5 BOCCIATO, con 2 MEDIA corrette: la ripresa al boot sarebbe stata uccisa da systemd; l'aggiornamento passava da `/tmp`, dando a gas una strada verso root.
- #940-R5 APPROVATO CON RISERVE, con 2 BASSE corrette.
- #941-R5 APPROVATO.

## Anomalie

- Shellcheck non c'è nel container: l'ho installato via pip nella scratchpad, solo per il controllo locale. In CI c'è già sul runner.
- Nessuna prova su una VPS vera: qui systemd non è il processo 1. `KillMode`, `RemainAfterExit`, `PrivateTmp` e `timedatectl` vanno provati sul server il primo giorno.
- Nessuna modifica a `gas.py`. La suite del kernel non l'ho lanciata qui: la lancia la CI.
