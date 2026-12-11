# Diff della sessione — 2026-12-10 — R5: preparazione del server Netcup

Si riscrive a ogni sessione; la storia completa sta in git.

Rispetto a main 5ff8b57e, mergiato nel ramo il 10 dicembre (prima 7c5b2700).

| File | Cosa è cambiato e perché |
|---|---|
| `scripts/server/installa_server.sh` | Nuovo. Installazione idempotente del server da root: sicurezza, utenti, venv, servizi. Così il giorno dell'acquisto basta lanciarlo. |
| `scripts/server/allarme.sh` | Nuovo. Avviso Telegram se un servizio cade o non è attivo, al massimo uno all'ora per servizio. |
| `scripts/server/systemd/*.in` (7 file) | Nuovi. Modelli delle unità: bot sempre acceso, giro notturno col timer, ripresa al boot, allarme, controllo «uomo morto». |
| `tests/test_unit_server.py` | Nuovo. Test di sintassi, shellcheck, unità generate e allarme, con comandi finti. |
| `.github/workflows/ci.yml` | Un passo nuovo che lancia la suite del server. |
| `.claude/perimetro_review.txt` | `scripts/server/` entra nel perimetro di review: gira da root e come servizio. |
| `.claude/agents/memoria_revisore.md` | Righe delle review #939, #940 e #941 R5, scritte dal revisore. |
| `reports/guida_server_netcup.md` | Nuovo. La guida passo passo per l'operatore. |
| `reports/roadmap.md` | R5 e capitolo 8: messa in sicurezza e servizi «preparati»; il backup manca. |
| `reports/stato_progetto.md` | La PR R5, le riserve, la decisione su backup e Claude sul server, i prossimi passi. |
| `reports/ultimo_report.md`, `reports/handoff.md`, `reports/diff_sessione.md` | Report di fine task. |

Riallineato a main b7b7c169 (#461, #463) l'11 dicembre: il diff di sessione è contro quella base.
