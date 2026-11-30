# Ultimo report — 2026-11-30 — Voce: sha256 del modello valutato nei risultati (fetta 3)

Sotto-chat di M1 (session_01FgYcG4uNEqggobeJsbmE93), ramo `claude/voce-sha256-modello`, PR #430. Niente merge: decide l'operatore.

## DECISIONI UMANE RICHIESTE

1. Merge della PR #430 (https://github.com/Gasss23/Gas/pull/430): decide l'operatore. La PR tocca solo `reports/`. Revisore #911-VI APPROVATO.

## Esito per fetta

- **Fetta 3 — sha256 del modello nei risultati (V-3 2ª verifica esterna #405)**: FATTA (4069746e).
  - Il file consegnato `ehi_jarvis_it.onnx` (sha256 `88430a55…a86`) rifà identiche le 14 voci delle griglie di v7 su A e H, cioè 2 flussi × 7 soglie. Contro v6 le voci uguali sono 0 su 14.
  - Rifà identica anche la validazione: 0 falsi in 10,7 ore, quindi tasso sotto circa 0,28 all'ora al 95%.
  - `valuta.py` salva lo sha256 in tracce, griglie e validazione, e ha il comando `confronta`. Un `.onnx` si carica come sul Mac: col percorso, dalla #407, la valutazione avrebbe misurato hey_jarvis senza dirlo.
  - Non rifatti: B, C, D, G, `quasi_v7` e le 4 fasi.
  - Revisore #909-VI e #910-VI APPROVATO CON RISERVE (riserve chiuse nello stesso diff), #911-VI APPROVATO.
- **Fetta 1 (PR #422)** e **fetta 2 (PR #425)**: FATTE, verdi, fuori da questo ramo.

## Anomalie

- Restano 3 note COSMETICHE della #911-VI:
  - in `validazione` e in `quasi_prova` un modello pronto non scaricato dà ancora l'errore grezzo;
  - `tracce` crea la cartella prima di controllare il modello;
  - `griglia` senza flussi dà un messaggio fuorviante (ma si ferma).
