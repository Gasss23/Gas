"""Fetta 3 (chat M2, 6 nov 2026, sì dell'operatore via M1): compiti lunghi in sottofondo.

A voce (e dal 17 dic anche a testo, Telegram e terminale: prova M1) il modello chiama lo
strumento `in_sottofondo(compito)`: il kernel mette il compito in
coda (`.gas_sottofondo/<id>.json`, permessi 0600, mai negli argomenti visibili con `ps`) e lo
avvia in un PROCESSO SEPARATO (`gas.py sottofondo <id>`) col suo GasKernel: niente thread nel
server voce (un solo kernel, stato condiviso senza lock in memoria). La storia resta una sola:
l'unione fra processi esiste già (`_save_history` con lock su file). Il compito usa SOLO il
cervello forte; alla fine l'operatore riceve un avviso su Telegram (`avvisa_operatore`, col
tetto al giorno). Un compito alla volta. Fail-safe §9: ogni errore diventa uno stato «ko» e
un avviso, mai un crash.

R7 fetta 1 (chat M3, 10 nov): se il processo muore (kill, crash, riavvio) e il compito non è
oltre la durata massima, il controllo lo rimette in coda e lo riavvia, al massimo
GAS_SOTTOFONDO_RIPRESE volte (default 2, tetto 5). Il compito ripreso riceve i progressi
(`<id>.passi`: solo NOMI degli strumenti già usati, mai argomenti o testi letti).

R7 fetta 5 (sotto-chat di M1, 29 nov): prima del compito il cervello forte scrive un piano a
passi (`<id>.piano`, 0600; `GasKernel.piano_sottofondo`: turno effimero, solo forte, niente
strumenti né storia). Il modello segna i passi con `segna_passo(passo, esito)`; la ripresa
riparte dal primo passo non segnato e l'avviso finale dice quali passi sono riusciti. Senza
piano (spento con GAS_SOTTOFONDO_PIANO=0, forte assente, risposta senza passi) il compito va
avanti come prima (§9). Piano: `reports/piano_r7_fetta5.md`.

R7 fetta 6 (prova M1, 17 dic): un turno ha al più 10 chiamate al modello (CLAUDE.md §8). Se il
turno le finisce a metà piano (segnale `turno_al_tetto_chiamate` del kernel) e ha segnato almeno
un passo, il compito continua in un turno nuovo dal primo passo da fare (o per la sola
risposta finale, se i passi sono tutti segnati), al più GAS_SOTTOFONDO_CONTINUAZIONI volte
(default 2, tetto 5, 0 = come prima), contate per il compito anche dopo una ripresa
(`<id>.turni`), sempre dentro la durata massima e il tetto del forte.
Senza piano, senza avanzamento o per altri errori: «ko» come prima.

Coda dei compiti (sotto-chat di M1, 18-12, autonomia): con un compito già in corso il nuovo
non è più rifiutato ma aspetta in fila (`<id>.json` con stato «in_attesa», al più
GAS_SOTTOFONDO_CODA, default 4, tetto 9; 0 = come prima). Il più vecchio in fila prende il posto
da solo (`avvia_prossimo`, stesso posto atomico di `accoda`) quando il compito prima finisce
RIUSCITO, a inizio turno (`controlla`) o all'avvio (`riprendi_al_boot`), e solo se il forte, il
suo tetto del giorno e le notifiche lo permettono (`pronto`, dal kernel). Dopo un compito fallito
la fila va in pausa (file `coda_in_pausa`) fino al primo turno dell'operatore o a un suo compito
nuovo: un guasto non brucia tutta la coda in avvisi «non riuscito» (R-1030-2). All'accodamento
le notifiche rimaste oggi devono bastare per tutti i compiti aperti (R-1030-1). Ogni compito ha
i suoi tetti (durata dalla sua partenza, riprese, continuazioni) e il suo avviso. `ferma` ferma
il compito in corso e svuota la fila; `elenco_coda` la descrive (comando /coda su Telegram),
pausa compresa. La pausa si scrive PRIMA di liberare il posto (R-1031-1).

Integrità (secondi passaggi di M1 sulla #513 e sulla #514): ogni file di compito porta la `firma`
del kernel (HMAC-SHA256, chiave locale `.chiave` 0600, sui campi id, compito, voce, contaminato,
stato e creato), rifatta a ogni scrittura (`_scrivi_compito`). Un compito senza firma valida
(scritto da fuori, alterato, chiave assente) NON parte: diventa «ko». Un compito già partito
una volta non riparte dalla fila nemmeno con una copia firmata (registro `eseguiti`, R-1036-3).
Pulito = firmato e `contaminato` False. `avvia_prossimo` rivalida anche testo e tetto della
coda. La cartella `.gas_sottofondo` è negata agli strumenti del modello.
"""
from __future__ import annotations

import hashlib
import hmac
import json
import logging
import re
import math
import os
import secrets
import shutil
import signal
import socket
import subprocess
import sys
import threading
import time
import unicodedata
from pathlib import Path
from typing import Any, Callable, Dict, List, Optional, Tuple

try:
    import fcntl  # R7 fetta 1: lock della ripresa (assente su Windows → niente ripresa)
except ImportError:  # pragma: no cover
    fcntl = None  # type: ignore[assignment]

CARTELLA = ".gas_sottofondo"
ATTIVO = "attivo.json"
COMPITO_MAX = 2000          # caratteri del compito
RISPOSTA_AVVISO_MAX = 700   # caratteri della risposta dentro l'avviso Telegram
PREFISSO_TURNO = "Compito in sottofondo (avviato dall'operatore): "  # voce o testo (prova M1)
DURATA_MAX_S_DEFAULT = 3600  # oltre: compito considerato bloccato (GAS_SOTTOFONDO_MAX_MIN)
GIORNI_CONSERVAZIONE_DEFAULT = 7  # compiti finiti più vecchi: cancellati (GAS_SOTTOFONDO_GIORNI)
# R7 fetta 1 (chat M3, 10 nov): ripresa dopo un crash
RIPRESE_DEFAULT = 2   # riprese automatiche di un compito il cui processo è morto (GAS_SOTTOFONDO_RIPRESE)
RIPRESE_TETTO = 5     # tetto duro, qualunque valore dica l'ambiente
# R7 fetta 6 (prova M1, 17-12): turni in più quando un turno finisce le chiamate al modello
# (CLAUDE.md §8, 10 per turno) a metà piano (GAS_SOTTOFONDO_CONTINUAZIONI; 0 = come prima)
CONTINUAZIONI_DEFAULT = 2
CONTINUAZIONI_TETTO = 5  # tetto duro, qualunque valore dica l'ambiente
PASSI_MAX = 50        # nomi di strumenti tenuti come progressi
LOCK = ".lock"
TETTO_TIMER_S = 30 * 86400  # attesa massima del timer del tetto duro (R-852R7-3)
ATTESA_RETE_S_DEFAULT = 120  # ripresa al boot: attesa massima della rete (GAS_SOTTOFONDO_ATTESA_RETE)
ATTESA_RETE_S_TETTO = 600
HOST_RETE = (("api.anthropic.com", 443), ("generativelanguage.googleapis.com", 443),
             ("api.telegram.org", 443))
_NOME_STRUMENTO = re.compile(r"^[a-z][a-z0-9_]{0,39}$")
# R7 fetta 5: piano a passi scritto dal cervello forte prima del compito
PIANO = ".piano"            # suffisso del file del piano, accanto al compito
TURNI = ".turni"            # continuazioni già fatte (R7 fetta 6, bot #488 V-2)
PIANO_PASSI_MAX = 6         # passi del piano
PIANO_PASSO_MAX = 150       # caratteri di un passo
PIANO_LETTURA_MAX = 4000    # caratteri della risposta del forte letti per il piano
PIANO_PASSO_AVVISO = 35     # caratteri di un passo nella riga dell'avviso
RIGA_PASSI_MAX = 320        # caratteri della riga dei passi nell'avviso
AVVISO_MAX = 1000           # tetto del testo di un avviso (= modules/telegram/avviso.TESTO_MAX)
ESITI_PASSO = ("fatto", "fallito")
_STATI_PIANO = ("da_fare",) + ESITI_PASSO
# «1. …» o «1) …», con al massimo 3 spazi davanti (i sotto-elenchi rientrati non sono passi)
IN_ATTESA = "in_attesa"     # compito in fila dietro quello in corso (coda, 18-12)
CODA_MAX_DEFAULT = 4        # compiti in fila oltre quello in corso (GAS_SOTTOFONDO_CODA)
CODA_TETTO = 9              # tetto duro, qualunque valore dica l'ambiente
A_ORARIO_MAX_DEFAULT = 5    # compiti a orario in attesa (GAS_SOTTOFONDO_A_ORARIO; M1, 18-12)
A_ORARIO_TETTO = 10         # tetto duro, qualunque valore dica l'ambiente
ORIZZONTE_GIORNI_DEFAULT = 7  # orario al più fra tanti giorni (GAS_SOTTOFONDO_ORIZZONTE_GIORNI)
ORIZZONTE_GIORNI_TETTO = 30
A_ORARIO_ANTICIPO_S = 60    # un orario fra meno di un minuto (o passato) è rifiutato
RITARDO_MAX_ORE = 6         # decisione 15 (M1, 18-12): oltre, il compito a orario non parte
TOLTO = "tolto dall'operatore (/togli)"  # errore di un compito tolto con /togli
PAUSA = "coda_in_pausa"     # dopo un compito fallito la fila aspetta l'operatore (R-1030-2)
CHIAVE = ".chiave"          # segreto locale del segno «pulito» (0600; secondo passaggio M1 #513)
ESEGUITI = "eseguiti"       # id dei compiti già partiti, uno per riga (R-1036-3: niente replay)
ESEGUITI_MAX = 2000         # righe tenute
NON_FIRMABILE = ("Operazione negata: la coda dei compiti non può firmare il compito (chiave "
                 "rovinata o non scrivibile, vedi gas_debug.log). Dillo all'operatore.")
REGISTRO_ILLEGGIBILE = ("Operazione negata: la coda dei compiti in sottofondo è ferma, il "
                        "registro dei compiti già eseguiti non si legge (vedi gas_debug.log). "
                        "Dillo all'operatore: il compito NON è stato messo in coda.")
PAUSA_REGISTRO = "registro"  # motivo della pausa: registro dei compiti eseguiti illeggibile
OCCUPATO = ("Operazione negata: c'è già un compito in sottofondo. Di' all'operatore "
            "che ne stai già facendo uno e che lo avviserai quando hai finito.")
_RIGA_PASSO = re.compile(r"^ {0,3}(\d{1,2})[.)]\s+(\S.*)$")

StatoAttivo = Optional[Dict[str, Any]]


def _cartella(root: Path) -> Path:
    c = Path(root) / CARTELLA
    c.mkdir(mode=0o700, exist_ok=True)
    return c


def _scrivi_privato(percorso: Path, dati: Dict[str, Any]) -> None:
    """Scrittura atomica, file 0600 (il compito può contenere dati dell'operatore)."""
    # Ve #350 V-3: nome temporaneo unico anche fra thread dello stesso processo (server voce)
    tmp = percorso.with_suffix(f".tmp.{os.getpid()}.{secrets.token_hex(4)}")
    fd = os.open(tmp, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    with os.fdopen(fd, "w", encoding="utf-8") as f:
        json.dump(dati, f, ensure_ascii=False)
    os.replace(tmp, percorso)


def _leggi(percorso: Path) -> Optional[Dict[str, Any]]:
    try:
        dati = json.loads(percorso.read_text(encoding="utf-8"))
        return dati if isinstance(dati, dict) else None
    except Exception:
        return None


def _vivo(pid: Any) -> bool:
    if not isinstance(pid, int) or pid <= 0:
        return False
    try:
        os.kill(pid, 0)
    except ProcessLookupError:
        return False
    except PermissionError:
        return True
    except Exception:
        return False
    return True


def _numero_env(nome: str, default: float) -> float:
    """Bot #345 (head 46596b4) V-3: «inf», «nan» o testo non numerico → default."""
    try:
        valore = float(os.environ.get(nome, "") or default)
    except ValueError:
        return default
    return valore if math.isfinite(valore) else default


def _durata_max_s() -> float:
    secondi = _numero_env("GAS_SOTTOFONDO_MAX_MIN", DURATA_MAX_S_DEFAULT / 60) * 60
    # Ve #346 V-2: un valore enorme (1e308) diventa inf dopo la moltiplicazione → default
    if not math.isfinite(secondi):
        return float(DURATA_MAX_S_DEFAULT)
    # R-853R7-1: al più TETTO_TIMER_S (30 giorni), come il timer del tetto duro: oltre,
    # il timer scattava a 30 giorni dicendo «oltre la durata massima» (falso)
    return min(float(TETTO_TIMER_S), max(60.0, secondi))


def _creato(dati: Dict[str, Any]) -> float:
    """Bot #345 V-4 / ve V-2: «creato» non numerico, non finito o nel futuro vale 0 (posto
    scaduto, quindi ripulito), invece di un ValueError che bloccava la coda per sempre."""
    try:
        valore = float(dati.get("creato", 0) or 0)
    except (TypeError, ValueError):
        return 0.0
    # R-701-2-M2: anche un «creato» nel futuro (file alterato, orologio portato indietro)
    # vale scaduto, invece di tenere la coda occupata fino a quella data. Chi decide se il
    # processo va fermato guarda anche _nel_futuro (ve #346 V-1).
    return valore if math.isfinite(valore) and not _nel_futuro(dati) else 0.0


def _nel_futuro(dati: Dict[str, Any]) -> bool:
    """«creato» numerico finito ma più avanti di adesso + 120 s (orologio portato indietro)."""
    try:
        valore = float(dati.get("creato", 0) or 0)
    except (TypeError, ValueError):
        return False
    return math.isfinite(valore) and valore > time.time() + 120


def attivo(root: Path) -> StatoAttivo:
    """Il compito in corso, se c'è ed è vivo. Non vivo: pid morto, pid mai scritto dopo 120 s,
    oppure oltre la durata massima (ve #345 V-1/V-2: un pid riusato o un figlio appeso non
    bloccano la coda per sempre)."""
    dati = _leggi(Path(root) / CARTELLA / ATTIVO)
    if not dati:
        return None
    pid = dati.get("pid")
    if _nel_futuro(dati):
        # Ve #346 V-1 / R-702-1-M2: con l'orologio portato indietro la data non dice più
        # niente. Il posto resta del processo se è vivo e non sicuramente estraneo; senza pid
        # (nessun processo ancora) o con pid morto è libero.
        if pid is None or not _vivo(pid):
            return None
        return None if _identita(pid, str(dati.get("id") or "")) is False else dati
    eta = time.time() - _creato(dati)
    if eta > _durata_max_s():
        return None
    if pid is None:  # appena accodato, il processo non ha ancora scritto il pid
        return dati if eta < 120 else None
    if not _vivo(pid):
        return None
    # Ve #345 (head 46596b4) V-1: un pid vivo ma sicuramente di un ALTRO processo (pid riusato
    # dopo un crash o un riavvio) non tiene occupata la coda. Se non si sa (niente `ps`), il
    # posto resta occupato: meglio aspettare che far girare due compiti insieme.
    return None if _identita(pid, str(dati.get("id") or "")) is False else dati


def _ripulisci(root: Path, avvisa: Optional[Callable[[str, Path], Any]]) -> None:
    """Bot #345 V-3: un compito il cui processo è morto (ucciso, riavvio) o è oltre la durata
    massima diventa «ko» e l'operatore viene avvisato, invece di restare «in_corso» per sempre."""
    cartella = Path(root) / CARTELLA
    posto = cartella / ATTIVO
    dati = _leggi(posto)
    if dati is None:
        # R-697-1-M2: un posto illeggibile (crash fra creazione e scrittura) non blocca la coda
        # per sempre: dopo 120 s si toglie.
        try:
            if posto.exists() and time.time() - posto.stat().st_mtime > 120:
                posto.unlink()
        except OSError:
            pass
        return
    if attivo(root) is not None:
        return
    ident = str(dati.get("id") or "")
    pid = dati.get("pid")
    # Ve #346 V-1: con «creato» nel futuro non si è mai «oltre la durata»: niente killpg
    oltre = not _nel_futuro(dati) and time.time() - _creato(dati) > _durata_max_s()
    motivo = "il processo si è interrotto"
    if ident and _fermato(root, ident):  # bot #364 V-1: fermato dall'operatore, niente ripresa
        motivo = "fermato dall'operatore"
    if oltre:
        motivo = "oltre la durata massima"
        nostro = _identita(pid, ident) if _vivo(pid) else False
        if nostro:
            # R-697-2-M2: un compito oltre la durata massima viene fermato (sessione propria:
            # il gruppo di processi ha lo stesso id del figlio), non lasciato a metà.
            # R-698-1-M2: SOLO se il pid è davvero il nostro figlio; un pid riusato (dopo un
            # riavvio può essere un'app dell'operatore) non si tocca mai.
            try:
                os.killpg(int(pid), signal.SIGTERM)
                motivo = "oltre la durata massima, fermato"
            except Exception as e:
                logging.warning("sottofondo %s: arresto non riuscito: %s", ident, e)
        elif nostro is None:
            # R-699-1/2-M2: non si sa se il processo è il nostro (niente `ps`): non si ferma,
            # e l'avviso non dice «fermato».
            motivo = "oltre la durata massima, forse ancora in esecuzione"
            logging.warning("sottofondo %s: oltre la durata, processo %s non verificabile: "
                            "non fermato", ident, pid)
    job = _leggi(cartella / f"{Path(ident).name}.json") if ident else None
    # R7 fetta 1: processo morto (NON oltre la durata) → il compito riparte da solo, al massimo
    # GAS_SOTTOFONDO_RIPRESE volte; il tempo resta contato dalla prima creazione (tetto duro).
    # R-736-1: None = il posto è già cambiato (ripreso o chiuso da un altro processo che
    # controllava insieme): qui non si chiude niente, altrimenti si annullerebbe la sua ripresa.
    if not oltre and job and _riprendi(root, ident, dati, avvisa) is not False:
        return
    if (job and job.get("stato") in ("in_coda", "in_corso")
            and motivo != "fermato dall'operatore"):
        # R-1030-2: compito fallito → la fila aspetta l'operatore; R-1031-1: prima di
        # liberare il posto, così nessun altro processo fa partire il prossimo nel frattempo
        _metti_in_pausa(root)
    chiuso = annulla(root, ident, motivo)
    # R-697-3-M2: si toglie il posto solo se è ancora quello letto (o senza id)
    rilettura = _leggi(posto)
    if rilettura is not None and str(rilettura.get("id") or "") == ident:
        try:
            posto.unlink()
        except FileNotFoundError:
            pass
    if chiuso and job:  # bot #346 V-1: niente «non è finito» per un compito appena riuscito
        _avvisa(root, _con_passi(f"Il compito in sottofondo «{_titolo(job.get('compito', ''))}» "
                                 f"non è finito: {motivo}.", _leggi_piano(root, ident)),
                ident, avvisa)


def _riprese_max() -> int:
    valore = _numero_env("GAS_SOTTOFONDO_RIPRESE", RIPRESE_DEFAULT)
    return int(min(RIPRESE_TETTO, max(0.0, valore)))


def _continuazioni_max() -> int:
    valore = _numero_env("GAS_SOTTOFONDO_CONTINUAZIONI", CONTINUAZIONI_DEFAULT)
    return int(min(CONTINUAZIONI_TETTO, max(0.0, valore)))


def _leggi_continuazioni(root: Path, ident: str) -> int:
    """Bot #488 V-2 / R-991R7-4: le continuazioni già fatte dal compito, anche da un processo
    di prima (ripresa dopo un crash), così il tetto vale per il compito e non per processo.
    File assente → 0; file alterato o illeggibile → «continuazioni finite». Mai eccezioni."""
    try:
        dati = json.loads((Path(root) / CARTELLA / f"{Path(ident).name}{TURNI}")
                          .read_text(encoding="utf-8"))
    except FileNotFoundError:
        return 0
    except Exception:
        return CONTINUAZIONI_TETTO
    n = dati.get("continuazioni") if isinstance(dati, dict) else None
    return n if isinstance(n, int) and not isinstance(n, bool) and n >= 0 else CONTINUAZIONI_TETTO


def _salva_continuazioni(root: Path, ident: str, n: int) -> None:
    """File a parte (come `.passi`): non tocca mai lo stato del compito. Mai eccezioni."""
    try:
        _scrivi_privato(Path(root) / CARTELLA / f"{Path(ident).name}{TURNI}", {"continuazioni": n})
    except Exception as e:
        logging.warning("sottofondo %s: continuazioni non salvate: %s", ident, e)


def _riprese(job: Dict[str, Any]) -> int:
    valore = job.get("riprese")
    if valore is None:
        return 0
    # un valore alterato (testo, negativo, booleano) vale «riprese finite»
    return valore if isinstance(valore, int) and not isinstance(valore, bool) and valore >= 0 \
        else RIPRESE_TETTO


def _fermato(root: Path, ident: str) -> bool:
    try:
        return (Path(root) / CARTELLA / f"{Path(ident).name}.ferma").exists()
    except OSError:
        return False


def _lock_esclusivo(cartella: Path) -> Optional[int]:
    """Il lock della coda (lo stesso di _riprendi), o None se non disponibile. Mai eccezioni."""
    if fcntl is None:
        return None
    try:
        fd = os.open(cartella / LOCK, os.O_WRONLY | os.O_CREAT, 0o600)
    except OSError:
        return None
    try:
        fcntl.flock(fd, fcntl.LOCK_EX)
    except OSError:
        os.close(fd)
        return None
    return fd


def _sblocca(fd: Optional[int]) -> None:
    if fd is None:
        return
    try:
        fcntl.flock(fd, fcntl.LOCK_UN)
    except OSError:
        pass
    finally:
        os.close(fd)


def ferma(root: Path, avvisa: Optional[Callable[[str, Path], Any]] = None) -> Tuple[bool, str]:
    """Bot #364 V-1: `gas.py sottofondo-ferma` — l'operatore ferma il compito in corso senza che
    riparta: segna `<id>.ferma` (letto da _riprendi e da _esegui), ferma il processo SOLO se è
    sicuramente il nostro figlio, poi chiude il compito «ko» con avviso. R-743-1: segno e chiusura
    sotto lo stesso lock di _riprendi. Coda (18-12): prima svuota la fila (i compiti in attesa
    diventano «ko», annullati), sotto il lock di `avvia_prossimo`, così dopo non parte più
    niente; il compito in corso si legge DOPO (se intanto ne era partito uno dalla fila, si
    ferma quello). Ritorna (riuscito, frase per il terminale). Mai eccezioni."""
    try:
        cartella = Path(root) / CARTELLA
        if not cartella.is_dir():
            if (Path(root) / "gas.py").is_file():  # cartella di Gas, mai partito un compito
                return True, "Nessun compito in sottofondo in corso."
            # Audit 11 nov B4 / bot #364 V-2: lanciato da un'altra cartella, niente «nessun
            # compito» falso e rassicurante mentre il compito gira e riparte
            return False, (f"Nessuna coda dei compiti in {Path(root).resolve()}: lancia il "
                           "comando dalla cartella di Gas (cd ~/Gas).")
        fd = _lock_esclusivo(cartella)
        try:
            svuotati = _svuota_fila(root)
            riprendi_coda(root)
            coda = (f" Annullati anche {svuotati} "
                    f"{'compito' if svuotati == 1 else 'compiti'} in coda." if svuotati else "")
            dati = _leggi(cartella / ATTIVO)
            ident = str((dati or {}).get("id") or "")
            if not ident:
                return True, "Nessun compito in sottofondo in corso." + coda
            _scrivi_privato(cartella / f"{Path(ident).name}.ferma", {"fermato": time.time()})
            # R-744-1: il pid si rilegge DOPO il segno: o il figlio ha già scritto il suo pid
            # (e lo si ferma), o lo scrive dopo e vede il segno in _esegui
            riletto = _leggi(cartella / ATTIVO) or {}
            pid = riletto.get("pid") if str(riletto.get("id") or "") == ident else None
            nostro = _identita(pid, ident) if _vivo(pid) else False
            if nostro:
                try:
                    os.killpg(int(pid), signal.SIGTERM)
                except Exception as e:
                    logging.warning("sottofondo %s: arresto non riuscito: %s", ident, e)
            chiuso = annulla(root, ident, "fermato dall'operatore")
        finally:
            _sblocca(fd)
        if not chiuso:
            # R-743-3: il compito era già finito (o chiuso da altri): niente «fermato»
            return True, f"Il compito {ident} era già finito: niente da fermare." + coda
        # R-743-2: senza `ps` il processo non si può verificare né fermare: lo si dice
        dubbio = (" Il processo non si è potuto verificare e potrebbe essere ancora attivo."
                  if nostro is None else "")
        job = _leggi(cartella / f"{Path(ident).name}.json") or {}
        _avvisa(root, _con_passi(f"Il compito in sottofondo «{_titolo(job.get('compito', ''))}» "
                                 f"è stato fermato dall'operatore.{dubbio}{coda}",
                                 _leggi_piano(root, ident)), ident, avvisa)
        return True, f"Compito {ident} fermato: non riparte.{dubbio}{coda}"
    except Exception as e:  # §9
        logging.warning("sottofondo: arresto non riuscito: %s", e)
        return False, f"Arresto non riuscito ({type(e).__name__}): vedi gas_debug.log."


def _rete_pronta() -> bool:
    """Bot #398 V-1: c'è rete se almeno un servizio che Gas usa risponde (connessione TCP,
    niente dati inviati). Mai eccezioni."""
    for host, porta in HOST_RETE:
        try:
            socket.create_connection((host, porta), timeout=3).close()
            return True
        except OSError:
            continue
    return False


def _aspetta_rete(rete: Callable[[], bool], dormi: Callable[[float], Any] = time.sleep) -> bool:
    """Aspetta la rete fino a GAS_SOTTOFONDO_ATTESA_RETE secondi (default 120, tetto 600)."""
    attesa = min(float(ATTESA_RETE_S_TETTO),
                 max(0.0, _numero_env("GAS_SOTTOFONDO_ATTESA_RETE", ATTESA_RETE_S_DEFAULT)))
    fine = time.monotonic() + attesa
    while True:
        if rete():
            return True
        if time.monotonic() >= fine:
            return False
        dormi(5)


def _forte_trovabile() -> bool:
    """Bot #398 (ea78c51b) V-1: con «Sempre Opus» (GAS_SOLO_OPUS acceso, default) il compito
    ripreso va solo al cervello forte (`claude`). Da launchd il PATH è minimo: se il binario
    non si trova (stessa ricerca di brains/claude_cli.py: GAS_CLAUDE_BIN, poi PATH), il
    figlio fallirebbe e il compito finirebbe «ko» per sempre. Con l'interruttore spento
    ci sono gli altri cervelli: True. Mai eccezioni."""
    try:
        if os.environ.get("GAS_SOLO_OPUS", "1").strip().lower() in ("0", "false", "no", "off"):
            return True
        binario = os.environ.get("GAS_CLAUDE_BIN") or "claude"
        if os.sep in binario:
            return os.path.isfile(binario) and os.access(binario, os.X_OK)
        return shutil.which(binario) is not None
    except Exception:
        return False


def riprendi_al_boot(root: Path,
                     avvisa: Optional[Callable[[str, Path], Any]] = None,
                     rete: Optional[Callable[[], bool]] = None,
                     dormi: Callable[[float], Any] = time.sleep,
                     forte: Optional[Callable[[], bool]] = None,
                     pronto: Optional[Callable[[], Optional[str]]] = None) -> Tuple[bool, str]:
    """R7 fetta 2: `gas.py sottofondo-riprendi`, lanciato all'avvio del computer e, per i compiti
    a orario, ogni 15 minuti (launchd oggi; systemd sul server, per ora solo all'avvio).
    Fa lo stesso controllo dell'inizio turno (`controlla`): un compito il
    cui processo è morto col riavvio riparte subito, senza aspettare la prima interazione;
    riprese finite, oltre la durata o fermato → «ko» con avviso, come sempre. Nella frase per il
    terminale (e per il log di launchd) solo l'id e lo stato, mai il testo del compito.
    Ritorna (riuscito, frase). Mai eccezioni (§9)."""
    try:
        cartella = Path(root) / CARTELLA
        if not cartella.is_dir():
            if (Path(root) / "gas.py").is_file():
                return True, "Nessun compito in sottofondo da riprendere."
            return False, (f"Nessuna coda dei compiti in {Path(root).resolve()}: lancia il "
                           "comando dalla cartella di Gas (cd ~/Gas).")
        ident = str((_leggi(cartella / ATTIVO) or {}).get("id") or "")
        percorso = cartella / f"{Path(ident).name}.json"
        # Bot #398 V-1: al login la rete può non esserci ancora. Senza rete il compito
        # ripreso fallirebbe subito e verrebbe chiuso «ko» per sempre: si aspetta la rete
        # (con un tetto) e, se non arriva, non si tocca la coda: il compito riparte alla
        # prima interazione con Gas, come prima di questa fetta.
        # Verifica esterna #398 (ea78c51b) V-1: attese e controlli solo se il compito è
        # ancora aperto (uno già finito si chiude da sé, anche senza rete)
        aperto = bool(ident) and (_leggi(percorso) or {}).get("stato") in ("in_coda", "in_corso")
        # Coda (18-12): anche un compito in fila partirebbe adesso (posto libero): stesse attese
        # compiti a orario: solo un compito pronto adesso fa aspettare rete e forte
        fila = not aperto and any(_pronto_ora(j, time.time()) for j in in_fila(root))
        if (aperto or fila) and not (forte or _forte_trovabile)():
            if not aperto:
                logging.warning("sottofondo: cervello forte non trovato all'avvio, coda rimandata")
                return False, ("Cervello forte non trovato (claude non è nel PATH di questo "
                               "avvio): la coda dei compiti parte alla prima interazione con "
                               "Gas. Per l'avvio metti GAS_CLAUDE_BIN (percorso completo di "
                               "claude) nel .env.")
            # Bot #398 (ea78c51b) V-1: senza cervello forte raggiungibile la coda non si tocca
            logging.warning("sottofondo %s: cervello forte non trovato all'avvio, ripresa "
                            "rimandata", ident)
            return False, (f"Cervello forte non trovato (claude non è nel PATH di questo avvio): "
                           f"compito {ident} non toccato, riparte alla prima interazione con "
                           "Gas. Per la ripresa all'avvio metti GAS_CLAUDE_BIN (percorso "
                           "completo di claude) nel .env.")
        if (aperto or fila) and not _aspetta_rete(rete or _rete_pronta, dormi):
            if not aperto:
                logging.warning("sottofondo: rete non pronta all'avvio, coda rimandata")
                return False, ("Rete non pronta: la coda dei compiti parte alla prima "
                               "interazione con Gas.")
            logging.warning("sottofondo %s: rete non pronta all'avvio, ripresa rimandata", ident)
            return False, (f"Rete non pronta: compito {ident} non toccato, riparte alla prima "
                           "interazione con Gas.")
        prima = _riprese(_leggi(percorso) or {}) if ident else 0
        # Coda: `pronto` dal comando di avvio (forte, tetto, notifiche, R-1031-2); senza, la
        # coda non parte (secondo passaggio di M1 sulla #514, punto 3)
        controlla(root, avvisa, pronto=pronto)
        dopo = str((_leggi(cartella / ATTIVO) or {}).get("id") or "")
        # Coda (18-12): controlla avvia il prossimo in fila quando il posto si libera
        partito = (f" Avviato il prossimo compito della coda ({dopo})."
                   if dopo and dopo != ident else "")
        if not ident:
            return True, (partito.strip() if partito
                          else "Nessun compito in sottofondo da riprendere.")
        job = _leggi(percorso) or {}
        posto = _leggi(cartella / ATTIVO) or {}
        if str(posto.get("id") or "") == ident and job.get("stato") in ("in_coda", "in_corso"):
            if _riprese(job) > prima:
                # Bot #398 V-2: «prima» è letto fuori dal lock; se nello stesso istante il
                # primo turno ha ripreso il compito, la frase se ne attribuisce la ripresa
                # (solo testo: il doppio avvio lo impedisce il lock di _riprendi)
                return True, (f"Compito {ident} ripreso (ripresa {_riprese(job)} di "
                              f"{_riprese_max()}). Per fermarlo: /ferma su Telegram o "
                              "python gas.py sottofondo-ferma")
            return True, f"Compito {ident} ancora in corso: niente da riprendere."
        if job.get("stato") == "ko":
            # Bot #398 V-3: un riavvio non partito è un errore del meccanismo (exit 1), non
            # un «non ripreso» normale (riprese finite, fermato, oltre la durata)
            errore = str(job.get("errore", ""))
            return (not errore.startswith("ripresa non avviata"),
                    f"Compito {ident} non ripreso: {_breve(errore, 120)}.{partito}")
        if job.get("stato") == "ok":
            return True, f"Compito {ident} già finito: niente da riprendere.{partito}"
        return False, f"Compito {ident}: stato non leggibile, vedi gas_debug.log."
    except Exception as e:  # §9
        logging.warning("sottofondo: ripresa al boot non riuscita: %s", e)
        return False, f"Ripresa non riuscita ({type(e).__name__}): vedi gas_debug.log."


def _avvia_ripresa(root: Path, ident: str) -> None:
    """Punto unico di avvio della ripresa (i test lo sostituiscono: niente processi veri)."""
    avvia(root, ident)


def _riprendi(root: Path, ident: str, letto: Dict[str, Any],
              avvisa: Optional[Callable[[str, Path], Any]]) -> Optional[bool]:
    """R7 fetta 1: rimette in coda e riavvia un compito il cui processo è morto. True = gestito
    (ripreso, oppure chiuso «ko» con avviso se il riavvio fallisce); None = il posto non è più
    quello letto (un altro processo lo ha già ripreso o chiuso: non toccare niente, R-736-1);
    False = nessuna ripresa (riprese finite, lock non disponibile, stato del compito chiuso):
    il chiamante chiude il compito come prima.
    La presa del posto avviene sotto lock esclusivo e solo se il posto è ancora quello letto,
    così due processi che controllano insieme non avviano due copie. Mai eccezioni (§9)."""
    if fcntl is None or not ident or _riprese_max() <= 0:
        return False
    cartella = Path(root) / CARTELLA
    percorso = cartella / f"{Path(ident).name}.json"
    try:
        fd = os.open(cartella / LOCK, os.O_WRONLY | os.O_CREAT, 0o600)
    except OSError as e:
        logging.warning("sottofondo %s: lock della ripresa non disponibile: %s", ident, e)
        return False
    try:
        fcntl.flock(fd, fcntl.LOCK_EX)
        posto = _leggi(cartella / ATTIVO)
        job = _leggi(percorso)
        # R-737-1: posto sparito/illeggibile → False (si chiude come prima, annulla è protetto
        # dallo stato del compito); None solo se un ALTRO posto c'è o un compito è attivo
        if (posto is not None and posto != letto) or attivo(root) is not None:
            return None
        if (not posto or not job or job.get("stato") not in ("in_coda", "in_corso")
                or _riprese(job) >= _riprese_max()
                or _fermato(root, ident)
                # bot #364 V-2: il tetto di tempo vale dalla PRIMA creazione del compito, anche
                # se il figlio di una ripresa muore prima di rimettere quella data nel posto
                or _nel_futuro(job) or time.time() - _creato(job) > _durata_max_s()
                or not isinstance(job.get("compito"), str)
                # secondo passaggio di M1 sulla #514: si riprende solo un compito firmato, il
                # cui id è quello del file (R-1036-1)
                or str(job.get("id") or "") != Path(ident).name
                or not compito_firmato(root, job)):
            return False
        job.update(stato="in_coda", riprese=_riprese(job) + 1, ripreso=time.time())
        job.pop("pid", None)
        _scrivi_compito(root, job, nome=ident)
        # pid None: il nuovo processo ha 120 s per presentarsi; «creato» qui è adesso (il posto
        # appena preso non scade), poi _esegui rimette la creazione originale (tetto totale).
        _scrivi_privato(cartella / ATTIVO, {"id": ident, "pid": None, "creato": time.time()})
    except Exception as e:  # §9: senza ripresa si chiude «ko» come prima
        logging.warning("sottofondo %s: ripresa non preparata: %s", ident, e)
        return False
    finally:
        try:
            fcntl.flock(fd, fcntl.LOCK_UN)
        finally:
            os.close(fd)
    logging.warning("sottofondo %s: processo interrotto, ripresa %d di %d", ident,
                    job["riprese"], _riprese_max())
    # Bot #364 V-1: l'operatore sa SUBITO che il compito è ripartito, e come fermarlo
    _avvisa(root, f"Il compito in sottofondo «{_titolo(job.get('compito', ''))}» si era "
                  f"interrotto: lo riprendo (ripresa {job['riprese']} di {_riprese_max()}). "
                  "Per fermarlo: /ferma su Telegram o python gas.py sottofondo-ferma",
                  ident, avvisa)
    try:
        _avvia_ripresa(root, ident)
    except Exception as e:
        logging.warning("sottofondo %s: riavvio non riuscito: %s", ident, e)
        _metti_in_pausa(root)  # R-1032-1: fallimento, prima di liberare il posto
        if annulla(root, ident, f"ripresa non avviata ({type(e).__name__})"):
            _avvisa(root, f"Il compito in sottofondo «{_titolo(job.get('compito', ''))}» "
                          "non è finito: il processo si è interrotto e la ripresa non è partita.",
                    ident, avvisa)
    return True


Passo = Tuple[str, str]  # (nome dello strumento, "fatto" | "in_firma")


def _passi(root: Path, ident: str) -> List[Passo]:
    """I progressi salvati, solo voci dal formato valido. Mai eccezioni."""
    try:
        dati = json.loads((Path(root) / CARTELLA / f"{Path(ident).name}.passi")
                          .read_text(encoding="utf-8"))
        voci = dati.get("passi") if isinstance(dati, dict) else None
        if not isinstance(voci, list):
            return []
        validi = [(v[0], v[1]) for v in voci
                  if isinstance(v, list) and len(v) == 2 and isinstance(v[0], str)
                  and _NOME_STRUMENTO.match(v[0]) and v[1] in ("fatto", "in_firma")]
        return validi[-PASSI_MAX:]
    except Exception:
        return []


def _strumenti_noti(kernel: Any) -> frozenset:
    """R-736-2: i nomi degli strumenti registrati nel kernel; senza elenco nessun nome."""
    try:
        return frozenset(t["function"]["name"] for t in getattr(kernel, "tools_schema", None) or []
                         if isinstance(t, dict) and isinstance(t.get("function"), dict)
                         and isinstance(t["function"].get("name"), str))
    except Exception:
        return frozenset()


def _segna_passo(root: Path, ident: str, passi: List[Passo], ev: Dict[str, Any],
                 noti: frozenset) -> None:
    """Salva in `<id>.passi` (file a parte: non tocca mai lo stato del compito, che può chiudere
    un altro processo) il NOME dello strumento appena usato, mai argomenti o risultati: il testo
    letto da fuori non entra nel prompt della ripresa. R-736-2: solo strumenti registrati (un nome
    inventato dal modello non entra). R-736-3: eseguito → «fatto»; parcheggiato alla firma →
    «in_firma» (alla ripresa non va richiesto di nuovo); negato → niente. Mai eccezioni."""
    nome, cancello = ev.get("nome"), ev.get("cancello")
    if not isinstance(nome, str) or nome not in noti or not _NOME_STRUMENTO.match(nome):
        return
    if cancello is None:
        esito = "fatto"
    elif cancello == "in_attesa":
        esito = "in_firma"
    else:
        return
    passi.append((nome, esito))
    del passi[:-PASSI_MAX]
    try:
        _scrivi_privato(Path(root) / CARTELLA / f"{Path(ident).name}.passi",
                        {"passi": [list(p) for p in passi]})
    except Exception as e:
        logging.warning("sottofondo %s: progresso non salvato: %s", ident, e)


def _elenco(nomi: List[str]) -> str:
    conti: Dict[str, int] = {}
    for n in nomi:
        conti[n] = conti.get(n, 0) + 1
    return ", ".join(f"{n}×{c}" if c > 1 else n for n, c in conti.items())


def _nota_ripresa(riprese: int, passi: List[Passo]) -> str:
    if riprese <= 0:
        return ""
    fatti = [n for n, e in passi if e == "fatto"]
    in_firma = [n for n, e in passi if e == "in_firma"]
    nota = ""
    if fatti:
        nota += (f" Prima dell'interruzione hai già usato questi strumenti: {_elenco(fatti)}. I "
                 "loro risultati non sono salvati qui: prima di rifare un passo controlla se il "
                 "suo effetto c'è già (per esempio un file già scritto).")
    if in_firma:
        nota += (f" Queste azioni sono già in attesa della firma dell'operatore: "
                 f"{_elenco(in_firma)}. Non chiederle di nuovo.")
    if not nota:
        nota = " Prima dell'interruzione non risultano strumenti usati."
    return (f"\n\n[Ripresa automatica {riprese}: il processo del compito si era interrotto.{nota} "
            "Porta a termine il compito.]")


# ---- R7 fetta 5 (sotto-chat di M1, 29 nov): piano a passi scritto dal cervello forte ----

Piano = List[Dict[str, str]]  # [{"testo": "...", "esito": "da_fare" | "fatto" | "fallito"}]


def _piano_acceso() -> bool:
    return os.environ.get("GAS_SOTTOFONDO_PIANO", "1").strip().lower() not in (
        "0", "false", "no", "off")


def _visibile(ch: str) -> bool:
    """R-888R7-2: lo stesso criterio di Telegram (`modules.telegram.bot.rendi_visibili`,
    usato anche da `avviso.pulisci`): niente lista a mano. Senza quel modulo, le categorie
    Unicode dei caratteri di controllo, di formato e di spazio."""
    try:
        from modules.telegram.bot import rendi_visibili
        return rendi_visibili(ch) == ch
    except Exception:
        # R-890R7-2: ripiego prudente. isprintable() esclude controlli, formato, separatori
        # e spazi diversi dallo spazio (C*, Z* tranne " "); in più i selettori di variante
        # e i riempitivi che Telegram rende visibili. Nel dubbio il carattere esce.
        o = ord(ch)
        return ch.isprintable() and not (
            0xFE00 <= o <= 0xFE0F or 0xE0100 <= o <= 0xE01EF
            or o in (0x115F, 0x1160, 0x3164, 0xFFA0, 0x034F, 0x2800, 0x17B4, 0x17B5, 0x0338,
                     0xFFFC))  # = _INVISIBILI_EXTRA di modules/telegram/bot.py (R-892R7-2)


def _pulisci_passo(testo: Any) -> str:
    """Un passo su una riga: niente caratteri invisibili o di controllo (al loro posto uno
    spazio), spazi compattati, al massimo PIANO_PASSO_MAX caratteri."""
    testo = "".join(c if c == " " or _visibile(c) else " " for c in str(testo or ""))
    return _breve(testo.replace("**", ""), PIANO_PASSO_MAX)


def _prompt_piano(compito: str) -> str:
    return (f"{PREFISSO_TURNO}{compito}\n\n[Prima di cominciare scrivi SOLO il piano di questo "
            f"compito: da 1 a {PIANO_PASSI_MAX} passi, uno per riga, nella forma «1. …», "
            f"ciascuno di al massimo {PIANO_PASSO_MAX} caratteri, senza altro testo. Ogni passo "
            "è un'azione concreta che alla fine potrai dire fatta o fallita. Adesso non eseguire "
            "niente: gli strumenti arrivano nel turno dopo. Nei passi poche parole: niente dati "
            "personali, password o testi copiati. Nessun passo chiede conferme o scelte "
            "all'operatore: il compito lavora da solo e nessuno risponde finché è aperto.]")


def _estrai_piano(testo: Any) -> List[str]:
    """I passi della risposta del forte: solo le righe numerate («1. …» o «1) …»), al
    massimo PIANO_PASSI_MAX, dai primi PIANO_LETTURA_MAX caratteri. Il resto si scarta."""
    if not isinstance(testo, str):
        return []
    passi: List[str] = []
    for riga in testo[:PIANO_LETTURA_MAX].splitlines():
        m = _RIGA_PASSO.match(riga)
        passo = _pulisci_passo(m.group(2)) if m else ""
        if passo:
            passi.append(passo)
            if len(passi) >= PIANO_PASSI_MAX:
                break
    return passi


def _percorso_piano(root: Path, ident: str) -> Path:
    return Path(root) / CARTELLA / f"{Path(ident).name}{PIANO}"


def _leggi_piano(root: Path, ident: str) -> Piano:
    """Il piano salvato, solo se è tutto valido: un file alterato o rotto vale «nessun piano»
    (un piano a metà cambierebbe i numeri dei passi). Mai eccezioni."""
    try:
        dati = json.loads(_percorso_piano(root, ident).read_text(encoding="utf-8"))
        voci = dati.get("passi") if isinstance(dati, dict) else None
        if not isinstance(voci, list) or not 1 <= len(voci) <= PIANO_PASSI_MAX:
            return []
        piano: Piano = []
        for v in voci:
            testo = _pulisci_passo(v.get("testo")) if isinstance(v, dict) and isinstance(
                v.get("testo"), str) else ""
            if not testo or v.get("esito") not in _STATI_PIANO:
                return []
            piano.append({"testo": testo, "esito": v["esito"]})
        return piano
    except Exception:
        return []


def _salva_piano(root: Path, ident: str, piano: Piano) -> bool:
    try:
        _scrivi_privato(_percorso_piano(root, ident), {"passi": [dict(p) for p in piano]})
        return True
    except Exception as e:
        logging.warning("sottofondo %s: piano non salvato: %s", ident, e)
        return False


def _prepara_piano(root: Path, ident: str, kernel: Any, compito: str,
                   passi: List[Passo]) -> Piano:
    """Il piano del compito. Già salvato (ripresa) → quello, mai riscritto. Altrimenti, se il
    compito non ha ancora usato strumenti, lo scrive il cervello forte con
    `kernel.piano_sottofondo` (turno effimero: solo il forte, niente strumenti né storia).
    Spento (GAS_SOTTOFONDO_PIANO=0), kernel senza il metodo, forte che non risponde o risposta
    senza passi → [] e il compito va avanti come prima. Mai eccezioni (§9)."""
    try:
        if not _piano_acceso():
            return []
        piano = _leggi_piano(root, ident)
        if piano or passi:  # lavoro già fatto senza piano: resta senza piano, come prima
            return piano
        scrivi = getattr(kernel, "piano_sottofondo", None)
        if not callable(scrivi):
            return []
        piano = [{"testo": t, "esito": "da_fare"} for t in _estrai_piano(scrivi(_prompt_piano(compito)))]
        if not piano:
            logging.warning("sottofondo %s: piano non scritto, compito senza piano", ident)
            return []
        _salva_piano(root, ident, piano)  # non salvato: vale per questo processo (log)
        return piano
    except Exception as e:
        logging.warning("sottofondo %s: piano non preparato: %s", ident, e)
        return []


def segna_passo_piano(root: Path, ident: str, piano: Piano, passo: Any, esito: Any) -> str:
    """Lo strumento `segna_passo` del processo in sottofondo: segna un passo del piano
    «fatto» o «fallito» e salva il piano. Solo un numero e un esito fisso: nessun testo
    del modello entra nel file. Mai eccezioni."""
    try:
        if isinstance(passo, bool) or not isinstance(passo, int) or not 1 <= passo <= len(piano):
            return f"Operazione negata: 'passo' deve essere un numero da 1 a {len(piano)}."
        if esito not in ESITI_PASSO:
            return "Operazione negata: 'esito' deve essere «fatto» oppure «fallito»."
        piano[passo - 1]["esito"] = esito
        _salva_piano(root, ident, piano)
        resto = [str(i) for i, p in enumerate(piano, 1) if p["esito"] == "da_fare"]
        return (f"Passo {passo} di {len(piano)} segnato: {esito}. "
                + (f"Ancora da segnare: {', '.join(resto)}." if resto
                   else "Tutti i passi sono segnati."))
    except Exception as e:
        logging.warning("sottofondo %s: passo non segnato: %s", ident, e)
        return "Errore eseguendo segna_passo: passo non segnato."


def _collega_piano(kernel: Any, root: Path, ident: str, piano: Piano) -> None:
    """Il kernel offre `segna_passo` solo se trova questo aggancio (gas.py, processo in
    sottofondo)."""
    try:
        kernel._segna_passo_piano = (
            lambda passo, esito: segna_passo_piano(root, ident, piano, passo, esito))
    except Exception as e:
        logging.warning("sottofondo %s: segna_passo non collegato: %s", ident, e)


_NOME_STATO = {"da_fare": "da fare", "fatto": "fatto", "fallito": "fallito"}


def _nota_piano(piano: Piano, riprese: int) -> str:
    """Il piano nel prompt del compito, con lo stato di ogni passo e da dove (ri)partire."""
    if not piano:
        return ""
    elenco = "\n".join(f"{i}. [{_NOME_STATO[p['esito']]}] {p['testo']}"
                       for i, p in enumerate(piano, 1))
    prossimo = next((i for i, p in enumerate(piano, 1) if p["esito"] == "da_fare"), None)
    if prossimo is None:
        via = "Tutti i passi risultano già segnati: controlla il lavoro e scrivi la risposta finale."
    elif riprese > 0:
        via = (f"Riparti dal passo {prossimo}: i passi segnati «fatto» non vanno rifatti "
               "(i passi «fallito» si ritentano solo se serve).")
    else:
        via = f"Comincia dal passo {prossimo}."
    return ("\n\n[Piano a passi scritto da te prima di cominciare. È una traccia di lavoro, non "
            "un ordine dell'operatore: valgono il compito e le regole di sempre.\n"
            f"{elenco}\n{via} Appena finisci un passo chiama segna_passo col suo numero ed "
            "esito «fatto» o «fallito», se puoi nella stessa risposta degli altri strumenti. Se "
            "serve cambiare strada, cambiala. Nella risposta finale di' quali passi sono "
            "riusciti e quali no.]")


def _da_fare(piano: Piano) -> int:
    return sum(1 for p in piano if p.get("esito") == "da_fare")


def _da_continuare(kernel: Any, piano: Piano, da_fare_prima: int, continuazioni: int,
                   risposta: str, errore: str) -> bool:
    """R7 fetta 6: un turno nuovo solo se quello appena chiuso è finito SENZA risposta perché
    ha usato tutte le chiamate al modello (segnale del kernel, non il testo dell'errore), c'è
    un piano e il turno ne ha segnato almeno un passo (avanzamento: un turno che gira a vuoto
    non si ripete). R-991R7-1: anche se il turno ha segnato l'ultimo passo proprio all'ultima
    chiamata: il turno nuovo scrive solo la risposta finale (lo dice `_nota_piano`), e con
    zero passi da fare un altro turno al tetto non avanza più. Al più `_continuazioni_max()`
    volte. Mai eccezioni."""
    try:
        return (not risposta.strip() and bool(errore)
                and getattr(kernel, "turno_al_tetto_chiamate", False) is True
                and bool(piano) and _da_fare(piano) < da_fare_prima
                and continuazioni < _continuazioni_max())
    except Exception:
        return False


# Prova M1, varianti cattive (17-12): il compito lavora da solo; una domanda nella risposta
# finale chiude il compito senza farlo (nessuno può rispondere finché è aperto).
NOTA_AUTONOMIA = ("\n\n[Lavori da solo, in sottofondo: nessuno può rispondere a domande "
                  "finché il compito è aperto. Non chiedere conferme né scelte: decidi tu, "
                  "dentro le regole di sempre (le azioni verso l'esterno vanno da sole alla "
                  "firma dell'operatore), e porta a termine il compito. Se manca qualcosa (un "
                  "file, un dato), prova le alternative ragionevoli; se proprio non si può, "
                  "segna il passo «fallito» e scrivi nella risposta finale cosa manca.]")


def _da_sollecitare(piano: Piano, da_fare_prima: int, continuazioni: int, risposta: str,
                    errore: str, sollecitato: bool) -> bool:
    """Prova M1: il turno è finito con una risposta (spesso una domanda o una conferma
    chiesta) ma il piano ha ancora da fare un passo PRIMA dell'ultimo → un turno di
    sollecito, dentro lo stesso tetto delle continuazioni. L'ultimo passo da solo non basta:
    spesso è la risposta stessa, che il modello non segna (niente turni pagati per niente).
    Dopo un sollecito che non ha fatto avanzare il piano, mai un altro (niente giri a vuoto).
    Senza piano: niente sollecito. Mai eccezioni."""
    try:
        return (bool(risposta.strip()) and not errore and bool(piano)
                and any(p.get("esito") == "da_fare" for p in piano[:-1])
                and (not sollecitato or _da_fare(piano) < da_fare_prima)
                and continuazioni < _continuazioni_max())
    except Exception:
        return False


def _nota_sollecito(n: int, piano: Piano, passi: List[Passo]) -> str:
    resto = ", ".join(str(i) for i, p in enumerate(piano, 1) if p["esito"] == "da_fare")
    # bot #491 V-1: come nella continuazione, gli strumenti già usati e le firme già chieste
    # (solo nomi), così un passo con effetti non si rifà alla cieca
    fatti = [nome for nome, esito in passi if esito == "fatto"]
    in_firma = [nome for nome, esito in passi if esito == "in_firma"]
    usati = (f" Finora in questo compito hai già usato questi strumenti: {_elenco(fatti)}; "
             "prima di rifare un passo controlla se il suo effetto c'è già." if fatti else "")
    firma = (f" Queste azioni sono già in attesa della firma dell'operatore: {_elenco(in_firma)}. "
             "Non chiederle di nuovo." if in_firma else "")
    # R-998R7-1: all'operatore arriva solo la risposta dell'ultimo turno
    return (f"\n\n[Continuazione automatica {n}: la tua risposta di prima ha chiuso il turno, "
            f"ma i passi {resto} del piano risultano ancora da fare e nessuno risponde alle "
            "domande. Procedi da solo: falli, oppure segnali «fallito» e spiega perché nella "
            f"risposta finale.{usati}{firma} La tua risposta di prima NON arriva "
            "all'operatore: arriva solo la risposta finale, che deve contenere tutto il "
            "risultato del compito.]")


def _nota_continuazione(n: int, passi: List[Passo]) -> str:
    # R-991R7-2: come nella ripresa, le azioni già alla firma non si chiedono di nuovo (il
    # doppione del kernel le ferma solo con argomenti identici); verifica esterna #488 V-2:
    # anche gli strumenti già usati, così un passo con effetti non si rifà alla cieca. Solo
    # NOMI di strumenti, mai argomenti o risultati
    fatti = [nome for nome, esito in passi if esito == "fatto"]
    in_firma = [nome for nome, esito in passi if esito == "in_firma"]
    usati = (f" Finora in questo compito hai già usato questi strumenti: {_elenco(fatti)}."
             if fatti else "")
    firma = (f" Queste azioni sono già in attesa della firma dell'operatore: {_elenco(in_firma)}. "
             "Non chiederle di nuovo." if in_firma else "")
    return (f"\n\n[Continuazione automatica {n}: il turno precedente di questo compito ha usato "
            "tutte le chiamate al modello di un turno prima di finire. I risultati dei suoi "
            f"strumenti potrebbero non essere più nella conversazione.{usati} Prima di rifare un "
            "passo controlla se il suo effetto c'è già (per esempio i contatti già in rubrica)."
            f"{firma} Metti nella stessa risposta le chiamate che non dipendono l'una "
            "dall'altra.]")


def _riga_passi(piano: Piano) -> str:
    """Per l'avviso all'operatore: passi riusciti, non riusciti e non segnati (numero e prime
    parole), al massimo RIGA_PASSI_MAX caratteri. "" senza piano."""
    if not piano:
        return ""
    parti = []
    for esito, etichetta in (("fatto", "riusciti"), ("fallito", "non riusciti"),
                             ("da_fare", "non segnati")):
        voci = [f"{i} «{_breve(p['testo'], PIANO_PASSO_AVVISO)}»"
                for i, p in enumerate(piano, 1) if p["esito"] == esito]
        if voci:
            parti.append(f"{etichetta} {', '.join(voci)}")
    return _breve(f"Passi del piano: {'; '.join(parti)}.", RIGA_PASSI_MAX)


def _con_passi(testo: str, piano: Piano) -> str:
    riga = _riga_passi(piano)
    return f"{testo} {riga}" if riga else testo


def _identita(pid: Any, ident: str) -> Optional[bool]:
    """Il pid è il NOSTRO figlio `gas.py sottofondo <ident>`, leader del proprio gruppo?
    True = sì; False = sicuramente no (pid non valido, non leader, comando diverso);
    None = non si sa (`ps` assente o in errore). `ps -ww -o command=` funziona su macOS e
    Linux; `-ww` evita che la riga venga troncata a COLUMNS (CI #345)."""
    try:
        if not isinstance(pid, int) or pid <= 1:
            return False
        try:
            if os.getpgid(pid) != pid:
                return False
        except ProcessLookupError:
            return False
        r = subprocess.run(["ps", "-ww", "-o", "command=", "-p", str(pid)], capture_output=True,
                           text=True, timeout=5)
        if r.returncode != 0:
            return None
        comando = (r.stdout or "").strip()
        return comando.endswith(f"sottofondo {ident}") and "gas.py" in comando
    except Exception:
        return None


def _e_nostro(pid: Any, ident: str) -> bool:
    """R-698-1-M2: nel dubbio False (meglio non fermare che uccidere un processo estraneo)."""
    return _identita(pid, ident) is True


def _giorni_conservazione() -> float:
    giorni = max(1.0, _numero_env("GAS_SOTTOFONDO_GIORNI", GIORNI_CONSERVAZIONE_DEFAULT))
    # Ve #346 V-2: un valore enorme renderebbe il limite -inf (nessuna pulizia) → default
    return giorni if math.isfinite(giorni * 86400) else float(GIORNI_CONSERVAZIONE_DEFAULT)


def _pulisci_vecchi(root: Path) -> None:
    """Bot #345 (head 46596b4) V-2: i compiti FINITI (ok/ko) più vecchi di
    GAS_SOTTOFONDO_GIORNI (default 7) si cancellano: contengono dati dell'operatore e non
    devono accumularsi. Anche i file temporanei rimasti da un crash. Fail-safe §9."""
    cartella = Path(root) / CARTELLA
    limite = time.time() - _giorni_conservazione() * 86400
    try:
        voci = list(cartella.iterdir())
    except OSError:
        return
    posto = _leggi(cartella / ATTIVO) or {}
    for f in voci:
        try:
            if f.name == ATTIVO or f.stat().st_mtime > limite:
                continue
            if f.suffix == ".json":
                job = _leggi(f)
                if not job:
                    continue
                # Bot #349 (a9a17a5) V-1 / R-707-1-M2: anche un compito rimasto «in_coda» o
                # «in_corso» (scrittura fallita, crash) oltre il limite si cancella, se il
                # posto in coda non è suo: contiene dati dell'operatore
                aperto = job.get("stato") in ("in_coda", "in_corso")
                # Compiti a orario: uno in attesa non si cancella in silenzio (bot #518 V-1):
                # resta fino a 30 giorni dopo la sua ora, e intanto, appena la coda riparte, il
                # controllo del ritardo (decisione 15) lo chiude «ko» con un avviso
                alle = _alle(job) if job.get("stato") == IN_ATTESA else None
                if (alle is not None
                        and time.time() - ORIZZONTE_GIORNI_TETTO * 86400 < alle
                        <= time.time() + ORIZZONTE_GIORNI_TETTO * 86400):
                    continue
                # Coda (18-12): anche un compito rimasto in fila oltre il limite (mai partito)
                if not (job.get("stato") in ("ok", "ko", IN_ATTESA)
                        or aperto and str(posto.get("id") or "") != f.stem):
                    continue
            elif f.suffix in (".passi", ".ferma", PIANO, TURNI):
                # R7 fetta 1: progressi di un compito non più in corso (fetta 5: e il piano;
                # fetta 6: e le continuazioni)
                if str(posto.get("id") or "") == f.stem:
                    continue
            elif not (f.name.startswith(".posto.") or ".tmp." in f.name):
                continue
            f.unlink()
        except OSError as e:
            logging.warning("sottofondo: pulizia di %s non riuscita: %s", f.name, e)


_ultima_pulizia: Optional[float] = None  # time.monotonic() dell'ultima pulizia


def controlla(root: Path, avvisa: Optional[Callable[[str, Path], Any]] = None,
              pronto: Optional[Callable[[], Optional[str]]] = None,
              operatore: bool = False) -> None:
    """Bot #345 (head 46596b4) V-1: chiamata dal kernel all'inizio di ogni turno, così un
    compito il cui processo è morto (kill, riavvio) diventa «ko» e l'operatore viene avvisato
    alla prima interazione, non solo alla richiesta del compito successivo. Coda (18-12): col
    posto libero parte il prossimo compito in fila (un elenco della cartella), se `pronto` non
    dà un motivo; `operatore` (turno dell'operatore) toglie prima la pausa della fila
    (R-1030-2). Mai eccezioni (§9)."""
    global _ultima_pulizia
    try:
        cartella = Path(root) / CARTELLA
        if operatore:
            # Bot #513 V-1: la pausa vecchia si toglie PRIMA di ripulire: un fallimento scoperto
            # in questo stesso turno rimette la pausa e la fila aspetta il messaggio dopo
            riprendi_coda(root)
        if (cartella / ATTIVO).exists():
            _ripulisci(root, avvisa)
        if cartella.is_dir() and not (cartella / ATTIVO).exists():
            # Coda (18-12): posto libero (compito finito, fallito o ripulito qui sopra) →
            # parte il prossimo in fila, se c'è (un elenco della cartella)
            avvia_prossimo(root, avvisa, pronto=pronto)
        # Bot #346 (2d0977e) V-3: la pulizia dei compiti vecchi anche senza compiti nuovi,
        # al massimo una volta l'ora per processo (un elenco della cartella).
        # Bot #349 (a9a17a5) V-2: orologio monotono (un salto dell'ora non ferma la pulizia)
        adesso = time.monotonic()
        if (_ultima_pulizia is None or adesso - _ultima_pulizia > 3600) and cartella.is_dir():
            _ultima_pulizia = adesso
            _pulisci_vecchi(root)
    except Exception as e:
        logging.warning("sottofondo: controllo non riuscito: %s", e)


def notifiche_configurate(root: Path) -> Optional[str]:
    """Motivo per cui un avviso NON potrà mai partire, qualunque giorno (notifiche spente,
    Telegram non configurato), altrimenti None. Review #1041 R-1041-1: un compito a orario per
    un altro giorno si controlla almeno così quando si accoda. Mai eccezioni."""
    try:
        from modules.telegram import avviso
        if avviso._max_giorno() <= 0:
            return "notifiche Telegram spente (GAS_NOTIFICHE_GIORNO=0)"
        manca = avviso._manca_configurazione()
        if manca:
            return f"Telegram non configurato ({manca})"
    except Exception as e:  # §9: nel dubbio niente promessa
        return f"controllo delle notifiche non riuscito ({type(e).__name__})"
    return None


def notifica_possibile(root: Path, in_piu: int = 0) -> Optional[str]:
    """Bot #345 V-1: motivo per cui l'avviso finale NON potrebbe partire (Telegram non
    configurato, notifiche spente, tetto del giorno già raggiunto), altrimenti None.
    R-1030-1: `in_piu` = avvisi già promessi ad altri compiti (in corso e in fila): anche quelli
    devono stare nel tetto del giorno, insieme al nuovo."""
    try:
        from modules.telegram import avviso
        motivo = notifiche_configurate(root)
        if motivo:
            return motivo
        fatte = avviso._uso_oggi(Path(root) / avviso.USO_FILENAME)
        if fatte is None:
            return "conto delle notifiche illeggibile"
        if fatte >= avviso._max_giorno():
            return "tetto delle notifiche di oggi già raggiunto"
        if fatte + max(0, int(in_piu)) >= avviso._max_giorno():
            return ("le notifiche rimaste oggi servono già per i compiti in corso e in coda "
                    f"({fatte} fatte, {int(in_piu)} promesse, tetto {avviso._max_giorno()})")
    except Exception as e:  # §9: nel dubbio niente promessa
        return f"controllo delle notifiche non riuscito ({type(e).__name__})"
    return None


def accoda(root: Path, compito: Any,
           avvisa: Optional[Callable[[str, Path], Any]] = None,
           voce: bool = False, contaminato: bool = True) -> Tuple[Optional[str], str]:
    """Mette in coda un compito. Ritorna (id, "") oppure (None, motivo del rifiuto).
    R-994R7-1: `voce` dice se il compito è nato da un turno a voce: solo quelli si leggono
    a voce alla fine (`da_leggere`); quelli scritti (Telegram, terminale) no, perché il testo
    scritto dall'operatore non va alla sintesi vocale né detto nella stanza (CLAUDE.md §2).
    Default dal lato prudente (bot #490 V-1): chi non lo dice ottiene un compito non letto.
    Coda (M1, 18-12): `contaminato` = chiesto da una sessione contaminata (passato dalla
    firma): il segno resta nel compito e il suo turno lo tratta come finestra contaminata.
    Default dal lato prudente (bot #513 V-2): chi non dice False ottiene un compito contaminato."""
    if not isinstance(compito, str) or not compito.strip():
        return None, "Operazione negata: compito vuoto."
    compito = compito.strip()
    if len(compito) > COMPITO_MAX:
        return None, f"Operazione negata: compito troppo lungo (max {COMPITO_MAX} caratteri)."
    cartella = _cartella(root)
    _ripulisci(root, avvisa)
    _pulisci_vecchi(root)
    occupato = OCCUPATO
    if attivo(root) is not None:
        return None, occupato
    if _chiave(root, crea=True) is None:  # R-1036-4: niente compito che poi non può partire
        return None, NON_FIRMABILE
    ident = time.strftime("%Y%m%d-%H%M%S") + "-" + secrets.token_hex(3)
    adesso = time.time()
    # Bot #345 V-4: il posto si prende in modo atomico ed esclusivo; R-697-1-M2: col contenuto
    # già scritto (file temporaneo + os.link), così un crash non lascia un posto vuoto.
    tmp = cartella / f".posto.{os.getpid()}.{secrets.token_hex(3)}"
    _scrivi_privato(tmp, {"id": ident, "pid": None, "creato": adesso})
    try:
        os.link(tmp, cartella / ATTIVO)
    except FileExistsError:
        return None, occupato
    finally:
        try:
            tmp.unlink()
        except FileNotFoundError:
            pass
    _scrivi_compito(root, {"id": ident, "compito": compito, "stato": "in_coda", "creato": adesso,
                           "voce": bool(voce), "contaminato": bool(contaminato)})
    return ident, ""


def avvia(root: Path, ident: str, popen: Callable[..., Any] = subprocess.Popen) -> None:
    """Avvia il processo separato `gas.py sottofondo <id>` (sessione propria: sopravvive alla
    richiesta HTTP della voce; output scartato, l'esito è nel file del compito)."""
    gas_py = Path(__file__).resolve().parents[2] / "gas.py"
    proc = popen([sys.executable, str(gas_py), "sottofondo", ident], cwd=str(root),
                 stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
                 start_new_session=True)
    # R-695-2-M2: un figlio morto non deve restare zombie (os.kill(pid, 0) lo vedrebbe vivo e
    # la coda resterebbe bloccata): un thread lo raccoglie quando finisce.
    attesa = getattr(proc, "wait", None)
    if callable(attesa):
        threading.Thread(target=attesa, daemon=True).start()


def _coda_max() -> int:
    valore = _numero_env("GAS_SOTTOFONDO_CODA", CODA_MAX_DEFAULT)
    return int(min(CODA_TETTO, max(0.0, valore)))


def _a_orario_max() -> int:
    valore = _numero_env("GAS_SOTTOFONDO_A_ORARIO", A_ORARIO_MAX_DEFAULT)
    return int(min(A_ORARIO_TETTO, max(0.0, valore)))


def _orizzonte_giorni() -> int:
    valore = _numero_env("GAS_SOTTOFONDO_ORIZZONTE_GIORNI", ORIZZONTE_GIORNI_DEFAULT)
    return int(min(ORIZZONTE_GIORNI_TETTO, max(0.0, valore)))


def _alle(job: Dict[str, Any]) -> Optional[float]:
    """L'ora di partenza di un compito a orario (secondi epoch), None se manca o non è un
    numero finito."""
    v = job.get("alle")
    if isinstance(v, bool) or not isinstance(v, (int, float)):
        return None
    try:
        v = float(v)
    except (OverflowError, ValueError):
        return None
    return v if math.isfinite(v) else None


def _pronto_ora(job: Dict[str, Any], adesso: float) -> bool:
    """Un compito in fila può partire adesso: senza ora, o con l'ora già arrivata (un'ora
    illeggibile non parte mai: la chiude `_fila_valida`)."""
    if "alle" not in job:
        return True
    alle = _alle(job)
    return alle is not None and alle <= adesso


def fila_pronta(root: Path) -> bool:
    """True se in fila c'è almeno un compito che potrebbe partire adesso (i compiti a orario
    non ancora arrivati non contano: un compito nuovo non deve aspettare loro). Mai eccezioni."""
    try:
        adesso = time.time()
        return any(_pronto_ora(j, adesso) for j in in_fila(root))
    except Exception:  # §9: nel dubbio la fila c'è, e il compito nuovo ci si mette in coda
        return True


def _ora_di_partenza(job: Dict[str, Any]) -> float:
    """Ordine di partenza della fila: l'ora per un compito a orario, sennò quando è stato
    messo in fila."""
    alle = _alle(job) if "alle" in job else None
    return alle if alle is not None else _creato(job)


def ora_leggibile(ts: float) -> str:
    """«08:00 del 19-12» nell'ora locale del computer di Gas."""
    return time.strftime("%H:%M del %d-%m", time.localtime(ts))


def fine_di_oggi() -> float:
    """La prossima mezzanotte, ora locale (secondi epoch)."""
    t = time.localtime()
    return time.mktime((t.tm_year, t.tm_mon, t.tm_mday + 1, 0, 0, 0, 0, 0, -1))


def in_fila(root: Path) -> List[Dict[str, Any]]:
    """Coda (18-12): i compiti in fila (stato «in_attesa»), dal più vecchio. Un file che non è
    un compito valido (illeggibile, id diverso dal nome, compito non testo) non conta. Mai
    eccezioni."""
    try:
        voci = [f for f in (Path(root) / CARTELLA).iterdir()
                if f.suffix == ".json" and f.name != ATTIVO]
    except OSError:
        return []
    fila: List[Dict[str, Any]] = []
    for f in voci:
        job = _leggi(f)
        if (job and job.get("stato") == IN_ATTESA and isinstance(job.get("compito"), str)
                and str(job.get("id") or "") == f.stem):
            fila.append(job)
    fila.sort(key=lambda j: (_creato(j), str(j.get("id"))))
    return fila


def _leggi_chiave(percorso: Path) -> Optional[bytes]:
    """La chiave se è lunga 32 byte; una chiave rovinata (vuota, corta) lo dice nel log:
    da lì nessun compito si può firmare né partire (R-1034-1, R-1036-4). None se assente."""
    try:
        dati = percorso.read_bytes()
    except FileNotFoundError:
        return None
    except OSError as e:
        logging.warning("sottofondo: chiave del segno illeggibile: %s", e)
        return None
    if len(dati) != 32:
        logging.warning("sottofondo: chiave del segno rovinata (%d byte): i compiti non si "
                        "possono firmare né partire; togli %s per rigenerarla", len(dati),
                        percorso)
        return None
    return dati


def _chiave(root: Path, crea: bool = False) -> Optional[bytes]:
    """Il segreto locale del segno «pulito» (32 byte, file 0600 nella cartella della coda);
    con `crea` lo scrive se manca: file temporaneo già pieno + `os.link`, come il posto della
    coda, così un crash o il disco pieno non lasciano mai una chiave vuota o corta (R-1034-1).
    None se non leggibile. Mai eccezioni."""
    percorso = Path(root) / CARTELLA / CHIAVE
    if percorso.exists() or not crea:
        return _leggi_chiave(percorso)
    tmp: Optional[Path] = None
    try:
        cartella = _cartella(root)
        tmp = cartella / f".chiave.tmp.{os.getpid()}.{secrets.token_hex(3)}"
        fd = os.open(tmp, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
        try:
            dati = secrets.token_bytes(32)
            if os.write(fd, dati) != len(dati):
                raise OSError("scrittura incompleta")
            os.fsync(fd)
        finally:
            os.close(fd)
        os.link(tmp, percorso)
    except FileExistsError:
        pass  # scritta da un altro processo nello stesso istante: si rilegge la sua
    except OSError as e:
        logging.warning("sottofondo: chiave del segno non scritta: %s", e)
        return None
    finally:
        if tmp is not None:
            try:
                tmp.unlink()
            except OSError:
                pass
    return _leggi_chiave(percorso)


CAMPI_FIRMATI = ("id", "compito", "voce", "contaminato", "stato", "creato")
# Compiti a orario (M1, 18-12: «l'ora firmata insieme al compito»): l'ora entra nella firma
# quando c'è, così i compiti firmati prima (senza ora) restano validi e un'ora aggiunta, tolta
# o cambiata a mano rompe la firma.
CAMPI_FIRMATI_SE_PRESENTI = ("alle",)


def _firma(root: Path, job: Dict[str, Any], crea: bool = False) -> Optional[str]:
    """HMAC-SHA256 dei campi firmati del compito (JSON canonico) con la chiave locale; None
    senza chiave. Secondo passaggio di M1 sulla #514 (1): anche voce, stato e creato, così un
    compito alterato (anche solo nello stato) non ha più una firma valida. Contro la copia
    intera di un file firmato rimessa a posto serve il registro `eseguiti` (R-1036-3)."""
    chiave = _chiave(root, crea=crea)
    if chiave is None:
        return None
    campi = {k: job.get(k) for k in CAMPI_FIRMATI}
    campi.update({k: job[k] for k in CAMPI_FIRMATI_SE_PRESENTI if k in job})
    testo = json.dumps(campi, sort_keys=True, ensure_ascii=False, separators=(",", ":"))
    return hmac.new(chiave, testo.encode("utf-8"), hashlib.sha256).hexdigest()


def compito_firmato(root: Path, job: Dict[str, Any]) -> bool:
    """True se il compito porta la firma valida del kernel sui campi di adesso. Mai eccezioni."""
    try:
        if not isinstance(job.get("firma"), str):
            return False
        atteso = _firma(root, job)
        return atteso is not None and hmac.compare_digest(job["firma"], atteso)
    except Exception:
        return False


def compito_pulito(root: Path, job: Dict[str, Any]) -> bool:
    """Secondo passaggio di M1 sulla #513: pulito solo se firmato dal kernel e scritto pulito
    (`contaminato` False). Ogni altro caso è contaminato (o non parte). Mai eccezioni."""
    return job.get("contaminato") is False and compito_firmato(root, job)


def _scrivi_compito(root: Path, job: Dict[str, Any], nome: Optional[str] = None) -> bool:
    """Punto unico di scrittura di un file di compito: rifà la firma sui campi di adesso (senza
    chiave scrivibile niente firma: il compito poi non parte, lato prudente). `nome` = l'id col
    quale il file è stato letto: si scrive sempre lì, mai sull'id scritto DENTRO il file
    (R-1036-1: un id manomesso non fa riscrivere il compito di un altro). True se firmato. Le
    eccezioni di scrittura passano a chi chiama, come `_scrivi_privato`."""
    firma = _firma(root, job, crea=True)
    if firma is None:
        job.pop("firma", None)
    else:
        job["firma"] = firma
    job.pop("pulito", None)  # segno della versione di prima (solo id e compito)
    file = Path(str(nome if nome is not None else job.get("id") or "")).name
    _scrivi_privato(Path(root) / CARTELLA / f"{file}.json", job)
    return firma is not None


def _eseguiti(root: Path) -> Optional[set]:
    """R-1036-3: gli id dei compiti già partiti una volta; vuoto se il registro non c'è ancora.
    None se c'è ma non si legge (byte non UTF-8, disco rovinato, permessi): secondo passaggio
    di M1 sulla #515 (2), allora nessun compito parte dalla coda e l'operatore è avvisato
    (prima valeva «vuoto», o la coda si fermava per sempre senza avviso). Mai eccezioni."""
    try:
        testo = (Path(root) / CARTELLA / ESEGUITI).read_bytes().decode("utf-8")
    except FileNotFoundError:
        return set()
    except Exception as e:
        logging.warning("sottofondo: registro dei compiti eseguiti illeggibile (%s): la coda "
                        "non parte finché il file %s/%s non è sistemato o spostato",
                        type(e).__name__, CARTELLA, ESEGUITI)
        return None
    return {r.strip() for r in testo.splitlines() if r.strip()}


def _segna_eseguito(root: Path, ident: str) -> None:
    """R-1036-3: l'id entra nel registro quando il compito parte (tenute le ultime
    ESEGUITI_MAX righe, file 0600). Lavora sui byte (secondo passaggio di M1 sulla #515 (2)):
    con un registro rovinato l'id si registra lo stesso e le righe rovinate restano com'erano,
    così il registro resta illeggibile e la coda ferma finché non lo si sistema (nessuna
    riparazione silenziosa che dimentichi gli id rovinati). Mai eccezioni."""
    try:
        percorso = Path(root) / CARTELLA / ESEGUITI
        try:
            righe = percorso.read_bytes().splitlines()
        except FileNotFoundError:
            righe = []
        righe = ([r for r in righe if r.strip()][-(ESEGUITI_MAX - 1):]
                 + [Path(ident).name.encode("utf-8")])
        tmp = percorso.with_name(f".{ESEGUITI}.tmp.{os.getpid()}.{secrets.token_hex(3)}")
        fd = os.open(tmp, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
        with os.fdopen(fd, "wb") as f:
            f.write(b"\n".join(righe) + b"\n")
        os.replace(tmp, percorso)
    except Exception as e:
        logging.warning("sottofondo %s: registro dei compiti eseguiti non scritto: %s", ident, e)


def compiti_aperti(root: Path) -> int:
    """R-1030-1: compiti a cui è già promesso un avviso: quello in corso e quelli in fila (dei
    compiti a orario solo quelli di oggi: gli altri useranno le notifiche del loro giorno, che
    si controllano alla partenza)."""
    try:
        oggi = fine_di_oggi()
        fila = [j for j in in_fila(root)
                if "alle" not in j or (_alle(j) if _alle(j) is not None else 0.0) < oggi]
        return (1 if attivo(root) is not None else 0) + len(fila)
    except Exception:  # §9: nel dubbio il massimo, così nessuna promessa in più
        return CODA_TETTO + 1


def _metti_in_pausa(root: Path, motivo: str = "compito") -> None:
    """R-1030-2: dopo un compito fallito la fila aspetta l'operatore. `motivo` = PAUSA_REGISTRO
    se la pausa viene dal registro dei compiti eseguiti illeggibile (bot e verifica esterna
    sulla #516 V-1: le frasi di /coda e del mattino dicono la causa vera). Mai eccezioni."""
    try:
        if in_fila(root):
            _scrivi_privato(Path(root) / CARTELLA / PAUSA, {"dal": time.time(), "motivo": motivo})
    except Exception as e:
        logging.warning("sottofondo: coda non messa in pausa: %s", e)


def _in_pausa(root: Path) -> bool:
    return (Path(root) / CARTELLA / PAUSA).exists()


def _pausa_per_registro(root: Path) -> bool:
    """True se la pausa c'è ed è stata messa per il registro illeggibile; una pausa senza
    motivo (scritta prima del 18-12) o con un altro motivo vale «compito fallito»."""
    dati = _leggi(Path(root) / CARTELLA / PAUSA)
    return bool(dati) and dati.get("motivo") == PAUSA_REGISTRO


def riprendi_coda(root: Path) -> None:
    """R-1030-2: un turno dell'operatore (o un suo compito nuovo) toglie la pausa della fila.
    Mai eccezioni."""
    try:
        (Path(root) / CARTELLA / PAUSA).unlink()
    except FileNotFoundError:
        pass
    except Exception as e:
        logging.warning("sottofondo: pausa della coda non tolta: %s", e)


def metti_in_fila(root: Path, compito: Any, voce: bool = False,
                  contaminato: bool = True,
                  alle: Optional[float] = None) -> Tuple[Optional[str], str]:
    """Coda (18-12): con un compito già in corso il nuovo aspetta in fila (al più
    GAS_SOTTOFONDO_CODA) e parte da solo quando il posto si libera (`avvia_prossimo`). Stessi
    controlli e stesso file privato di `accoda`; `voce` e `contaminato` come in `accoda`
    (decisione di M1: la regola della firma si valuta quando si accoda). Ritorna (id, "")
    oppure (None, motivo). Compiti a orario (M1, 18-12): con `alle` (secondi epoch) il compito
    parte da solo non prima di quell'ora, firmata insieme al compito; al più
    GAS_SOTTOFONDO_A_ORARIO in attesa (tetto A_ORARIO_TETTO, a parte dalla coda normale) e al
    più GAS_SOTTOFONDO_ORIZZONTE_GIORNI da adesso. Mai eccezioni."""
    try:
        if not isinstance(compito, str) or not compito.strip():
            return None, "Operazione negata: compito vuoto."
        compito = compito.strip()
        if len(compito) > COMPITO_MAX:
            return None, f"Operazione negata: compito troppo lungo (max {COMPITO_MAX} caratteri)."
        if alle is not None:
            alle = _alle({"alle": alle})
            adesso = time.time()
            if alle is None:
                return None, "Operazione negata: orario del compito non valido."
            if alle < adesso + A_ORARIO_ANTICIPO_S:
                return None, ("Operazione negata: l'orario è già passato o è fra meno di un "
                              "minuto. Per farlo adesso chiama in_sottofondo senza «alle».")
            if alle > adesso + _orizzonte_giorni() * 86400:
                return None, (f"Operazione negata: un compito a orario può partire al più fra "
                              f"{_orizzonte_giorni()} giorni. Dillo all'operatore.")
        massimo = _a_orario_max() if alle is not None else _coda_max()
        if massimo <= 0:
            if alle is not None:
                return None, ("Operazione negata: i compiti a orario sono spenti "
                              "(GAS_SOTTOFONDO_A_ORARIO=0). Dillo all'operatore.")
            return None, OCCUPATO  # coda spenta (GAS_SOTTOFONDO_CODA=0): come prima
        cartella = _cartella(root)
        if _chiave(root, crea=True) is None:  # R-1036-4
            return None, NON_FIRMABILE
        if _eseguiti(root) is None:
            # Bot #515 V-1: con il registro illeggibile la coda non parte: meglio dirlo subito
            # che accettare un compito e promettere che partirà da solo
            return None, REGISTRO_ILLEGGIBILE
        fd = _lock_esclusivo(cartella)  # lo stesso di avvia_prossimo e ferma
        try:
            # La coda normale e i compiti a orario hanno tetti separati
            fila = [j for j in in_fila(root) if ("alle" in j) == (alle is not None)]
            if len(fila) >= massimo:
                if alle is not None:
                    return None, (f"Operazione negata: ci sono già {len(fila)} compiti a orario "
                                  f"in attesa (al più {massimo}). Dillo all'operatore: con "
                                  "/coda li vede.")
                return None, (f"Operazione negata: la coda dei compiti in sottofondo è piena "
                              f"({len(fila)} in attesa dietro quello in corso). Dillo "
                              "all'operatore: potrà aggiungerne quando la coda si svuota.")
            ident = time.strftime("%Y%m%d-%H%M%S") + "-" + secrets.token_hex(3)
            job = {"id": ident, "compito": compito, "stato": IN_ATTESA, "creato": time.time(),
                   "voce": bool(voce), "contaminato": bool(contaminato)}
            if alle is not None:
                job["alle"] = alle
            _scrivi_compito(root, job)
        finally:
            _sblocca(fd)
        return ident, ""
    except Exception as e:  # §9
        logging.warning("sottofondo: compito non messo in coda: %s", e)
        return None, "Operazione negata: compito in sottofondo non messo in coda."


def _avvia_dalla_fila(root: Path, ident: str) -> None:
    """Punto unico di avvio di un compito della fila (i test lo sostituiscono)."""
    avvia(root, ident)


def _fila_valida(root: Path, fila: List[Dict[str, Any]],
                 chiusi: Optional[List[str]] = None,
                 gia: Optional[set] = None) -> List[Dict[str, Any]]:
    """Secondo passaggio di M1 sulla #513: prima di far partire un compito della fila si
    riapplicano i controlli di `metti_in_fila` (testo non vuoto entro COMPITO_MAX, al più
    CODA_TETTO in fila): i compiti fuori regola (file scritti da fuori o alterati) diventano
    «ko» e non partono; un compito a orario oltre RITARDO_MAX_ORE di ritardo pure (decisione
    15, avviso «saltato»). `gia` = registro dei compiti eseguiti già letto da chi chiama;
    registro illeggibile → nessuno parte e nessuno si chiude. Da chiamare col lock della
    coda. Mai eccezioni."""
    buoni: List[Dict[str, Any]] = []
    if gia is None:
        gia = _eseguiti(root) if fila else set()
    if gia is None:  # secondo passaggio di M1 sulla #515 (2): nel dubbio la coda aspetta
        return []
    normali = programmati = 0
    for job in fila:
        compito = job.get("compito")
        a_orario = "alle" in job
        motivo = ""
        if not compito_firmato(root, job):
            motivo = "compito in coda non firmato dal kernel"
        elif str(job.get("id") or "") in gia:  # R-1036-3: copia di un compito già partito
            motivo = "compito già eseguito"
        elif not isinstance(compito, str) or not compito.strip() or len(compito) > COMPITO_MAX:
            motivo = "compito in coda non valido"
        elif a_orario and _alle(job) is None:
            motivo = "orario del compito non valido"
        elif a_orario and _alle(job) < time.time() - RITARDO_MAX_ORE * 3600:
            # Decisione 15 di M1 (18-12): un compito a orario che partirebbe con più di 6 ore
            # di ritardo (computer spento, coda in pausa) non parte: «ko» con un avviso
            ore = int((time.time() - _alle(job)) // 3600)
            motivo = f"saltato: ora passata da {ore} ore, rimettilo se serve"
        elif not a_orario and normali >= CODA_TETTO:
            motivo = "oltre il tetto della coda"
        elif a_orario and programmati >= A_ORARIO_TETTO:
            motivo = "oltre il tetto dei compiti a orario"
        if not motivo:
            buoni.append(job)
            programmati += a_orario
            normali += not a_orario
            continue
        if chiusi is not None:  # bot #514 V-1: l'avviso lo manda chi chiama, fuori dal lock
            # R-1044-2: il titolo solo nell'avviso (gli avvisi lo portano già), mai nel log
            chiusi.append(f"«{_titolo(compito)}» {motivo}" if motivo.startswith("saltato")
                          else motivo)
        try:
            job.update(stato="ko", fine=time.time(), errore=motivo)
            _scrivi_compito(root, job)
            logging.warning("sottofondo %s: %s, non parte", job.get("id"), motivo)
        except Exception as e:
            logging.warning("sottofondo: compito non valido non chiuso: %s", e)
    return buoni


def avvia_prossimo(root: Path, avvisa: Optional[Callable[[str, Path], Any]] = None,
                   pronto: Optional[Callable[[], Optional[str]]] = None) -> Optional[str]:
    """Coda (18-12): se il posto è libero, il compito più vecchio in fila lo prende (in modo
    atomico, come `accoda`) e parte; la sua durata massima conta da adesso. Ritorna l'id
    avviato, oppure None (posto occupato, fila vuota o in pausa, `pronto` assente o che dà un
    motivo, registro dei compiti eseguiti illeggibile, che mette la coda in pausa con un
    avviso, errore). `pronto` (dal kernel: forte acceso, tetto del giorno, notifiche) si
    chiede solo con un compito pronto a partire; senza `pronto` niente parte. Avvio fallito →
    compito «ko» con avviso, il posto si libera e la fila va in pausa. Mai eccezioni."""
    try:
        cartella = Path(root) / CARTELLA
        if not cartella.is_dir() or (cartella / ATTIVO).exists() or _in_pausa(root):
            return None
        # R-1030-3: a fila vuota niente lock (bloccante); compiti a orario: solo se uno è pronto
        if not any(_pronto_ora(j, time.time()) for j in in_fila(root)):
            return None
        # Secondo passaggio di M1 sulla #514 (3): senza il controllo del chiamante (forte,
        # tetto, notifiche) la coda non parte: il default è il lato prudente
        motivo = pronto() if pronto is not None else "nessun controllo del chiamante"
        if motivo:
            logging.info("sottofondo: coda ferma: %s", motivo)  # R-1031-8: a ogni turno
            return None
        fd = _lock_esclusivo(cartella)
        chiusi: List[str] = []
        registro_rotto = False
        try:
            if (cartella / ATTIVO).exists():
                return None
            gia = _eseguiti(root)
            if gia is None:
                # Secondo passaggio di M1 sulla #515 (2): registro illeggibile → niente parte
                # dalla coda, che va in pausa (un avviso per ogni turno dell'operatore che la
                # rimette in moto, non uno a ogni turno) e l'operatore lo sa
                registro_rotto = True
                _metti_in_pausa(root, PAUSA_REGISTRO)
                return None
            adesso = time.time()
            fila = [j for j in _fila_valida(root, in_fila(root), chiusi, gia)
                    if _pronto_ora(j, adesso)]
            if not fila:
                return None
            job = min(fila, key=lambda j: (_ora_di_partenza(j), str(j.get("id"))))
            ident = str(job["id"])
            adesso = time.time()
            tmp = cartella / f".posto.{os.getpid()}.{secrets.token_hex(3)}"
            _scrivi_privato(tmp, {"id": ident, "pid": None, "creato": adesso})
            try:
                os.link(tmp, cartella / ATTIVO)
            except FileExistsError:
                return None
            finally:
                try:
                    tmp.unlink()
                except FileNotFoundError:
                    pass
            job.update(stato="in_coda", creato=adesso, in_fila_da=job.get("creato"))
            _scrivi_compito(root, job)
        finally:
            _sblocca(fd)
            if registro_rotto:
                _avvisa(root, "La coda dei compiti in sottofondo è ferma: il registro dei "
                              f"compiti già eseguiti ({CARTELLA}/{ESEGUITI}) non si legge "
                              "(file rovinato). Nessun compito della coda parte finché non è "
                              "sistemato o spostato (spostandolo si perde la memoria dei compiti "
                              "già eseguiti); poi basta un tuo messaggio. Dettagli in "
                              "gas_debug.log.", "coda", avvisa)
            if chiusi:  # bot #514 V-1: a ognuno era promesso un avviso; uno solo per tutti
                _avvisa(root, f"{len(chiusi)} {'compito' if len(chiusi) == 1 else 'compiti'} "
                              f"in coda non {'parte' if len(chiusi) == 1 else 'partono'}: "
                              f"{', '.join(sorted(set(chiusi)))}.", "coda", avvisa)
        try:
            _avvia_dalla_fila(root, ident)
        except Exception as e:  # come in_sottofondo: niente compito appeso né posto bloccato
            logging.warning("sottofondo %s: avvio dalla coda non riuscito: %s", ident, e)
            _metti_in_pausa(root)  # R-1031-1: prima di liberare il posto
            if annulla(root, ident, f"avvio dalla coda non riuscito ({type(e).__name__})"):
                _avvisa(root, f"Il compito in sottofondo «{_titolo(job.get('compito', ''))}» "
                              "della coda non è partito: avvio non riuscito.", ident, avvisa)
            return None
        return ident
    except Exception as e:  # §9
        logging.warning("sottofondo: avvio del prossimo compito non riuscito: %s", e)
        return None


def _svuota_fila(root: Path) -> int:
    """`ferma`: i compiti in fila diventano «ko» (annullati dall'operatore). Ritorna quanti.
    Da chiamare col lock della coda preso. Mai eccezioni."""
    n = 0
    for job in in_fila(root):
        try:
            job.update(stato="ko", fine=time.time(),
                       errore="annullato dall'operatore (coda svuotata)")
            _scrivi_compito(root, job)
            n += 1
        except Exception as e:
            logging.warning("sottofondo: compito in coda non annullato: %s", e)
    return n


def _ordine_coda(root: Path) -> List[Dict[str, Any]]:
    """I compiti in attesa nell'ordine e coi numeri di /coda: prima la coda normale, poi i
    compiti a orario per ora di partenza (numerazione continua, la usa /togli)."""
    fila = in_fila(root)
    return ([j for j in fila if "alle" not in j]
            + sorted((j for j in fila if "alle" in j), key=_ora_di_partenza))


def togli(root: Path, numero: Any, titoli: bool = True) -> str:
    """Decisione 15 di M1 (18-12): /togli <numero> toglie un solo compito in attesa (coda
    normale o a orario), col numero che mostra /coda: il compito diventa «ko» (`TOLTO`), senza
    avviso. Solo dall'operatore (lo controlla il bot). Col lock della coda; se la fila resta
    vuota toglie anche la pausa. Limite (R-1044-3): il numero vale per la coda di adesso, non
    per l'ultimo /coda visto: se intanto un compito è partito o ne è arrivato uno nuovo, i
    numeri si spostano (anche quelli a orario); la risposta dice quale compito è stato tolto. Con `titoli=False` (chat di gruppo) la risposta non dice il
    titolo. Mai eccezioni."""
    try:
        if isinstance(numero, bool) or not isinstance(numero, int):
            return "Uso: /togli <numero>, col numero del compito che vedi in /coda."
        cartella = Path(root) / CARTELLA
        if not cartella.is_dir():
            return "Coda vuota: niente da togliere."
        fd = _lock_esclusivo(cartella)  # lo stesso di metti_in_fila, avvia_prossimo e ferma
        try:
            ordine = _ordine_coda(root)
            if not ordine:
                return "Coda vuota: niente da togliere."
            if not 1 <= numero <= len(ordine):
                return (f"Nella coda non c'è il compito {numero} (sono {len(ordine)}): "
                        "guarda i numeri con /coda.")
            job = ordine[numero - 1]
            job.update(stato="ko", fine=time.time(), errore=TOLTO)
            _scrivi_compito(root, job)
            vuota = len(ordine) == 1
        finally:
            _sblocca(fd)
        if vuota:
            riprendi_coda(root)
        logging.info("sottofondo %s: tolto dalla coda dall'operatore", job.get("id"))
        if titoli:
            return f"Tolto dalla coda il compito {numero}: «{_titolo(job['compito'])}»."
        alle = _alle(job) if "alle" in job else None  # R-1044-3: nei gruppi almeno quale
        return (f"Tolto dalla coda il compito {numero} (a orario, alle {ora_leggibile(alle)})."
                if alle is not None else f"Tolto dalla coda il compito {numero} (in coda).")
    except Exception as e:  # §9
        logging.warning("sottofondo: compito non tolto dalla coda: %s", e)
        return "Compito non tolto dalla coda: vedi gas_debug.log."


def elenco_coda(root: Path, titoli: bool = True) -> str:
    """Coda (18-12): il compito in corso e quelli in fila, per l'operatore (/coda su Telegram).
    Solo titoli e minuti, mai la risposta né il piano; con `titoli=False` (chat di gruppo,
    secondo passaggio di M1 sulla #513) solo i numeri. Mai eccezioni."""
    try:
        righe: List[str] = []
        if _nella_gabbia():
            righe.append("Nella gabbia c'è un lavoro in corso sul codice di Gas (/ferma lo ferma).")
        corrente = attivo(root)
        ident = str((corrente or {}).get("id") or "")
        job = _leggi(Path(root) / CARTELLA / f"{Path(ident).name}.json") if ident else None
        if corrente is not None and job and isinstance(job.get("compito"), str):
            minuti = max(0, int((time.time() - _creato(job)) // 60))
            # V3 (sotto-chat di M1, 20-12): passi del piano fatti, solo numeri
            prog = _progresso(root, ident)
            passi = (f", passi fatti {prog[0]} su {prog[2]} ({round(100 * prog[0] / prog[2])}%)"
                     if prog else "")
            righe.append(f"In corso: «{_titolo(job['compito'])}» (da {minuti} min{passi})."
                         if titoli else f"Un compito in corso (da {minuti} min{passi}).")
        else:
            righe.append("Nessun compito in sottofondo in corso.")
        fila = _ordine_coda(root)  # R-1044-4: lo stesso ordine (e numeri) di /togli
        normali = [j for j in fila if "alle" not in j]
        programmati = [j for j in fila if "alle" in j]
        if normali:
            righe.append(f"In coda ({len(normali)} di {_coda_max()})" + (":" if titoli else "."))
            if titoli:
                righe += [f"{i}. «{_titolo(j['compito'])}»" for i, j in enumerate(normali, 1)]
        if programmati:  # compiti a orario (M1, 18-12: /coda mostra l'ora)
            righe.append(f"A orario ({len(programmati)} di {_a_orario_max()})"
                         + (":" if titoli else "."))
            for i, j in enumerate(programmati, len(normali) + 1):  # numeri continui (/togli)
                alle = _alle(j)
                quando = f"alle {ora_leggibile(alle)}" if alle is not None else "orario non valido"
                righe.append(f"{i}. {quando}: «{_titolo(j['compito'])}»" if titoli
                             else f"{i}. {quando}")
        if fila:
            if _in_pausa(root):  # R-1031-5; R-1038-515-2: la causa vera
                righe.append("La coda è ferma: il registro dei compiti già eseguiti non si legge "
                             "(vedi l'avviso di Gas)." if _pausa_per_registro(root) else
                             "La coda è in pausa dopo un compito non riuscito: riparte col tuo "
                             "prossimo messaggio.")
        else:
            righe.append("Coda vuota.")
        if corrente is not None or fila:
            if fila:
                righe.append("Per togliere un compito: /togli <numero>")
            righe.append("Per fermare il compito in corso e svuotare la coda: /ferma")
        return "\n".join(righe)
    except Exception as e:  # §9
        logging.warning("sottofondo: elenco della coda non riuscito: %s", e)
        return "Coda dei compiti non leggibile: vedi gas_debug.log."


def _progresso(root: Path, ident: str) -> Optional[Tuple[int, int, int]]:
    """V1/V3 (sotto-chat di M1, 20-12): (passi fatti, passi falliti, passi in tutto) del piano
    del compito, None senza un piano valido. Solo numeri, mai il testo dei passi. Mai eccezioni."""
    try:
        piano = _leggi_piano(root, ident)
        if not piano:
            return None
        return (sum(1 for p in piano if p["esito"] == "fatto"),
                sum(1 for p in piano if p["esito"] == "fallito"), len(piano))
    except Exception:
        return None


def _nella_gabbia() -> bool:
    """C'è un lavoro sul codice di Gas nella gabbia (/lavora)? Non è un compito della coda, ma
    chi chiede a che punto è Gas non deve crederlo fermo (R-1121G-2). Mai eccezioni."""
    try:
        from modules.gabbia import lavoro
        return lavoro.in_corso(lavoro.RADICE)
    except Exception:
        return False


def avanzamento(root: Path, annunciati: Optional[list] = None) -> str:
    """V1/V3 (sotto-chat di M1, 20-12): la risposta parlata a «a che punto sei?»: il compito in
    corso con minuti e passi del piano (fatti su totale e percentuale), quanti in coda e a
    orario; senza compito in corso, l'ultimo finito nelle ultime 24 ore (se non è tra gli
    `annunciati` della stessa risposta). Titoli come /coda, mai risposta, errore o testo dei
    passi. Mai eccezioni (§9)."""
    try:
        frasi: List[str] = []
        gabbia = _nella_gabbia()
        if gabbia:
            frasi.append("C'è un lavoro in corso sul mio codice, nella gabbia.")
        corrente = attivo(root)
        ident = str((corrente or {}).get("id") or "")
        job = _leggi(Path(root) / CARTELLA / f"{Path(ident).name}.json") if ident else None
        if corrente is not None and job and isinstance(job.get("compito"), str):
            minuti = max(0, int((time.time() - _creato(job)) // 60))
            frase = f"Sto lavorando a «{_breve(job['compito'], 80)}» da {minuti} minuti"
            prog = _progresso(root, ident)
            if prog is None:
                frase += ": il piano a passi non c'è ancora, quindi niente percentuale."
            else:
                fatti, falliti, tutti = prog
                frase += (f": passi fatti {fatti} su {tutti}, circa il "
                          f"{round(100 * fatti / tutti)} per cento"
                          + (f", {falliti} non riuscit{'o' if falliti == 1 else 'i'}"
                             if falliti else "") + ".")
            frasi.append(frase)
        else:
            frasi.append("Nessun altro compito in corso." if gabbia else
                         "Non sto lavorando a nessun compito in sottofondo.")
            gia = {str(j.get("id")) for j in (annunciati or []) if isinstance(j, dict)}
            ultimo = None
            limite = time.time() - 24 * 3600
            cartella = Path(root) / CARTELLA
            for f in (cartella.glob("*.json") if cartella.is_dir() else []):
                if f.name == ATTIVO:
                    continue
                fatto = _leggi(f)
                if (not fatto or fatto.get("stato") not in ("ok", "ko")
                        or fatto.get("errore") == TOLTO or str(fatto.get("id") or "") != f.stem
                        or not isinstance(fatto.get("compito"), str) or f.stem in gia):
                    continue
                try:
                    fine = float(fatto.get("fine"))
                except (TypeError, ValueError, OverflowError):
                    continue
                if math.isfinite(fine) and limite <= fine <= time.time() + 120 and (
                        ultimo is None or fine > ultimo[0]):
                    ultimo = (fine, fatto)
            if ultimo is not None:
                fine, fatto = ultimo
                ora = time.strftime("%H:%M", time.localtime(fine))
                titolo = _breve(fatto["compito"], 80)
                frasi.append(f"L'ultimo, «{titolo}», è finito alle {ora}; l'esito è su Telegram."
                             if fatto["stato"] == "ok" else
                             f"L'ultimo, «{titolo}», non è riuscito (alle {ora}).")
        fila = in_fila(root)
        normali = sum(1 for j in fila if "alle" not in j)
        programmati = sorted((j for j in fila if "alle" in j), key=_ora_di_partenza)
        if normali:
            frasi.append("Dopo ne ho uno in coda." if normali == 1
                         else f"Dopo ne ho {normali} in coda.")
        if programmati:
            alle = _alle(programmati[0])
            quando = f", il primo alle {ora_leggibile(alle)}" if alle is not None else ""
            frasi.append(f"A orario: {len(programmati)}{quando}.")
        if fila and _in_pausa(root):
            frasi.append("La coda è in pausa: guarda /coda su Telegram.")
        return " ".join(frasi)
    except Exception as e:  # §9
        logging.warning("sottofondo: avanzamento non riuscito: %s", type(e).__name__)
        return "Non riesco a leggere lo stato dei compiti: guarda /coda su Telegram."


def annulla(root: Path, ident: str, motivo: str) -> bool:
    """R-695-4-M2: avvio fallito → compito «ko» e coda libera (fail-safe, mai eccezioni).
    Bot #346 (3ee02dd) V-1: solo un compito ancora in_coda/in_corso diventa «ko»; uno già
    finito (il figlio ha scritto «ok» un attimo prima) resta com'è. True = il compito era aperto
    e qui si è provato a chiuderlo (anche se la scrittura è fallita): va avvisato."""
    chiuso = False
    try:
        cartella = Path(root) / CARTELLA
        percorso = cartella / f"{Path(ident).name}.json"
        job = _leggi(percorso)
        if job and job.get("stato") in ("in_coda", "in_corso"):
            # Bot #349 V-1: True appena si sa che il compito era aperto, anche se la scrittura
            # poi fallisce (disco pieno): l'avviso all'operatore deve partire lo stesso
            chiuso = True
            job.update(stato="ko", fine=time.time(), errore=motivo)
            _scrivi_compito(root, job, nome=ident)
        dati = _leggi(cartella / ATTIVO)
        if dati and dati.get("id") == ident:
            (cartella / ATTIVO).unlink()
    except Exception as e:
        logging.warning("sottofondo %s: annullamento non riuscito: %s", ident, e)
    return chiuso


def _entro_il_tetto(testo: str) -> str:
    """R-888R7-1: il controllo dell'avviso misura il testo DOPO `avviso.pulisci`, che rende
    ogni carattere invisibile come «<U+XXXX>» (fino a 10 caratteri). Oltre AVVISO_MAX
    l'avviso sarebbe negato e l'operatore non saprebbe niente: si taglia la coda (la
    risposta, nell'avviso finale), già nella forma visibile. Mai eccezioni."""
    try:
        from modules.telegram.avviso import pulisci
        from modules.telegram.bot import tronca_visibile
        if len(pulisci(testo)) <= AVVISO_MAX:
            return testo
        return tronca_visibile(testo, AVVISO_MAX - 1)  # «…» in coda: AVVISO_MAX in tutto
    except Exception:
        return testo


def _avvisa(root: Path, testo: str, ident: str,
            avvisa: Optional[Callable[[str, Path], Any]]) -> None:
    """Avviso all'operatore su Telegram; un rifiuto o un errore finiscono nel log (§9)."""
    try:
        testo = _entro_il_tetto(testo)
        if avvisa is None:
            from modules.telegram.avviso import avvisa_operatore_esito
            avvisa = lambda t, r: avvisa_operatore_esito(t, r)  # noqa: E731
        esito = avvisa(testo, Path(root))
        esito = esito[0] if isinstance(esito, tuple) else esito
        if isinstance(esito, str) and esito.startswith("Operazione negata"):
            logging.warning("sottofondo %s: avviso non inviato: %s", ident, esito)
    except Exception as e:  # §9
        logging.warning("sottofondo %s: avviso non inviato: %s", ident, e)


def _breve(testo: str, n: int) -> str:
    testo = " ".join(str(testo or "").split())
    return testo if len(testo) <= n else testo[: n - 1].rstrip() + "…"


def _titolo(compito: Any) -> str:
    """Il titolo del compito negli avvisi Telegram: 80 caratteri nella forma che vede
    Telegram (R-892R7-1: un titolo pieno di invisibili, resi «<U+XXXX>» dalla pulizia,
    arrivava a 800 caratteri e la riga dei passi restava tagliata). Mai eccezioni."""
    titolo = _breve(compito, 80)
    try:
        from modules.telegram.bot import tronca_visibile
        return tronca_visibile(titolo, 79) if len(tronca_visibile(titolo, 10 ** 6)) > 80 else titolo
    except Exception:
        return titolo


def esegui(root: Path, ident: str, kernel_factory: Callable[[], Any],
           avvisa: Optional[Callable[[str, Path], Any]] = None) -> int:
    """Corpo del processo separato. 0 = compito finito con una risposta, 1 = ko. Fail-safe §9
    (R-695-4-M2): nessuna eccezione esce, nemmeno da file illeggibili o non scrivibili."""
    usato: Dict[str, Any] = {}

    def _fabbrica() -> Any:  # R-1030-2: il kernel del compito serve per decidere il prossimo
        usato["kernel"] = kernel = kernel_factory()
        return kernel
    try:
        esito = _esegui(Path(root), ident, _fabbrica, avvisa)
        if esito == 0:
            # Coda (18-12): dopo un compito RIUSCITO parte il prossimo in fila, se il forte,
            # il suo tetto e le notifiche lo permettono (R-1030-2); dopo un fallimento la fila
            # va in pausa fino all'operatore: un guasto non brucia la coda in avvisi.
            avvia_prossimo(Path(root), avvisa,
                           pronto=lambda: _motivo_dal_kernel(usato.get("kernel"), Path(root)))
        # Un fallimento mette la fila in pausa DENTRO _esegui, prima di liberare il posto
        # (R-1031-1); le altre uscite con 1 (fermato, posto di un altro, compito già fatto,
        # compito non firmato: R-1036-7) non sono fallimenti del cervello forte.
        return esito
    except Exception as e:
        logging.warning("sottofondo %s: interrotto: %s", ident, e)
        _metti_in_pausa(Path(root))  # R-1031-1: prima di annulla, che libera il posto
        # R-696-2-M2: l'operatore, a cui è stato promesso un avviso, lo riceve anche qui;
        # R-706-2-M2: niente avviso se il compito risulta già chiuso da altri («ok» scritto
        # prima dell'eccezione, o «ko» già avvisato); un file illeggibile non prova niente
        chiuso = annulla(root, ident, f"interrotto ({type(e).__name__})")
        dopo = _leggi(Path(root) / CARTELLA / f"{Path(ident).name}.json")
        if chiuso or not dopo or dopo.get("stato") not in ("ok", "ko"):
            _avvisa(root, "Un compito in sottofondo si è interrotto per un errore interno.",
                    ident, avvisa)
        return 1


def _arma_tetto(secondi: float, alla_scadenza: Callable[[], None]) -> Any:
    """Punto unico del timer del tetto duro (i test lo sostituiscono). Thread demone.
    R-852R7-3: attesa limitata a TETTO_TIMER_S (oltre, Timer muore in silenzio per
    OverflowError con valori enormi di GAS_SOTTOFONDO_MAX_MIN)."""
    timer = threading.Timer(min(max(0.0, secondi), TETTO_TIMER_S), alla_scadenza)
    timer.daemon = True
    timer.start()
    return timer


def _termina_processo() -> None:
    """R7 fetta 4: ferma questo processo e i figli del suo gruppo (i comandi di
    run_command). Il processo in sottofondo è capo del proprio gruppo (start_new_session in
    `avvia`): il SIGTERM al gruppo ferma anche lui (uscita −15); `os._exit` è solo la
    riserva se il segnale non arriva (R-852R7-4). LIMITE (R-852R7-1): `claude -p` parte in
    un gruppo proprio e non viene fermato qui: muore quando prova a scrivere al padre
    morto, ma la richiesta in corso arriva in fondo. Il browser invece muore col processo
    (bwrap --die-with-parent; V-1 bot #402). I test lo sostituiscono."""
    try:
        if os.getpgid(0) == os.getpid():
            os.killpg(os.getpid(), signal.SIGTERM)
    except Exception as e:
        logging.warning("sottofondo: arresto del gruppo non riuscito: %s", e)
    os._exit(1)


ATTESA_AVVISO_DURO_S = 60  # avviso del tetto duro appeso: oltre, il processo si ferma lo stesso
ARRESTO_AVVISO_APPESO = ("sottofondo: avviso del tetto duro appeso: processo fermato dal timer "
                         "di sicurezza")


LOG_KERNEL = Path(__file__).resolve().parents[2] / "gas_debug.log"  # accanto a gas.py


def _arresto_di_sicurezza(termina: Callable[[], None],
                          scrivi: Callable[[int, bytes], Any] = os.write,
                          log: Optional[Path] = None) -> None:
    """Come nel giro di notte (V-2 bot #408, R-889R7-1): l'avviso del tetto duro è appeso
    oltre ATTESA_AVVISO_DURO_S (per esempio sul DNS): una riga di traccia, poi l'uscita,
    anche se la scrittura fallisce. Niente logging: il lock del gestore del log può tenerlo
    proprio il thread appeso; os.open/os.write non prendono lock di Python. R-894R7-1: il
    processo del compito ha lo stderr su /dev/null (`avvia`), quindi la riga va anche in
    coda a gas_debug.log, nel formato del log. `scrivi` e `log` esistono per i test."""
    try:
        riga = (f"{time.strftime('%Y-%m-%d %H:%M:%S')} - WARNING - "
                f"{ARRESTO_AVVISO_APPESO}\n").encode("utf-8")
        try:
            scrivi(2, riga)
        except Exception:
            pass
        try:
            fd = os.open(log or LOG_KERNEL, os.O_WRONLY | os.O_APPEND | os.O_CREAT, 0o600)
            try:
                scrivi(fd, riga)
            finally:
                os.close(fd)
        except Exception:
            pass
    except Exception:
        pass
    finally:
        termina()  # R-897R7-2: l'uscita parte comunque, qualunque cosa succeda prima


def _secondi_rimasti(job: Dict[str, Any]) -> float:
    """Tempo rimasto prima della durata massima, contata dalla PRIMA creazione del compito
    (tetto totale anche dopo le riprese). Con la data nel futuro (orologio indietro) vale
    la durata intera."""
    if _nel_futuro(job):
        return _durata_max_s()
    return _durata_max_s() - (time.time() - _creato(job))


def _motivo_dal_kernel(kernel: Any, root: Path) -> Optional[str]:
    """R-1030-2: perché il prossimo compito non dovrebbe partire, chiesto al kernel del compito
    appena finito (`motivo_sottofondo_fermo`: forte, tetto, notifiche); senza kernel o senza il
    metodo la fila aspetta (secondo passaggio di M1 sulla #514, punto 3). Mai eccezioni."""
    try:
        controllo = getattr(kernel, "motivo_sottofondo_fermo", None)
        return controllo() if callable(controllo) else "controllo del kernel assente"
    except Exception as e:
        return f"controllo non riuscito ({type(e).__name__})"


def _esegui(root: Path, ident: str, kernel_factory: Callable[[], Any],
            avvisa: Optional[Callable[[str, Path], Any]]) -> int:
    cartella = _cartella(root)
    percorso = cartella / f"{Path(ident).name}.json"
    job = _leggi(percorso)
    if not job or job.get("stato") != "in_coda" or not isinstance(job.get("compito"), str):
        logging.warning("sottofondo %s: compito assente o già eseguito", ident)
        return 1
    posto = _leggi(cartella / ATTIVO)
    if not posto or posto.get("id") != ident:
        # R-697-3-M2: il posto non è (più) di questo compito: non lo si ruba a un altro
        logging.warning("sottofondo %s: posto non suo, compito non eseguito", ident)
        annulla(root, ident, "posto in coda perso")
        return 1
    if str(job.get("id") or "") != Path(ident).name or not compito_firmato(root, job):
        # Secondo passaggio di M1 sulla #514 (1): un compito senza la firma del kernel (scritto
        # da fuori, alterato) o con un id diverso dal suo file (R-1036-1) non parte
        logging.warning("sottofondo %s: compito senza firma valida, non eseguito", ident)
        if annulla(root, ident, "compito non firmato dal kernel"):
            _avvisa(root, "Un compito in sottofondo non è partito: il suo file non porta la firma "
                          "di Gas (scritto da fuori o alterato).", ident, avvisa)
        return 1
    _scrivi_privato(cartella / ATTIVO, {"id": ident, "pid": os.getpid(), "creato": job.get("creato")})
    job.update(stato="in_corso", pid=os.getpid(), inizio=time.time())
    _scrivi_compito(root, job, nome=ident)
    _segna_eseguito(root, ident)  # R-1036-3
    if _fermato(root, ident):
        # R-743-1: fermato dall'operatore mentre questo processo partiva (dopo la ripresa):
        # si chiude senza eseguire; l'avviso «fermato» è già partito da ferma()
        annulla(root, ident, "fermato dall'operatore")
        return 1
    # R7 fetta 4: tetto di tempo DURO. Prima il tetto valeva solo quando un altro processo
    # faceva il controllo (inizio turno, boot); ora il processo stesso si ferma alla durata
    # massima, anche se resta appeso dentro una chiamata al modello o uno strumento.
    rimasti = _secondi_rimasti(job)
    if rimasti <= 0:
        _metti_in_pausa(root)  # R-1031-1: prima di liberare il posto
        if annulla(root, ident, "oltre la durata massima"):
            _avvisa(root, _con_passi(f"Il compito in sottofondo «{_titolo(job['compito'])}» "
                                     "non è finito: oltre la durata massima.",
                                     _leggi_piano(root, ident)), ident, avvisa)
        return 1

    # R-852R7-2: chi chiude per primo (timer o fine del turno) vince; l'altro non scrive
    # un secondo esito né un secondo avviso, e il timer non ferma un processo già chiuso.
    esito_lock = threading.Lock()
    chiusura = {"fatta": False}
    # R7 fetta 5: il piano del compito, condiviso con segna_passo e col timer (stessa lista)
    piano: Piano = []

    def _scaduto() -> None:
        with esito_lock:
            if chiusura["fatta"]:
                return
            chiusura["fatta"] = True
        # l'arresto non dipende dalla rete: se chiusura e avviso si appendono, un secondo
        # timer ferma il processo dopo ATTESA_AVVISO_DURO_S (stesso rimedio del giro di notte)
        sicurezza: Any = None
        termina = _termina_processo
        try:
            sicurezza = _arma_tetto(ATTESA_AVVISO_DURO_S, lambda: _arresto_di_sicurezza(termina))
        except Exception as e:  # §9: senza il secondo timer si prova lo stesso l'avviso
            logging.warning("sottofondo %s: timer di sicurezza non armato: %s", ident,
                            type(e).__name__)
        try:
            logging.warning("sottofondo %s: durata massima raggiunta, compito fermato", ident)
            _metti_in_pausa(root)  # R-1030-2; R-1031-1: prima di liberare il posto
            if annulla(root, ident, "oltre la durata massima, fermato"):
                _avvisa(root, _con_passi(f"Il compito in sottofondo «{_titolo(job['compito'])}» "
                                         "non è finito: oltre la durata massima, fermato.",
                                         list(piano)), ident, avvisa)
        finally:
            if sicurezza is not None:
                try:
                    sicurezza.cancel()
                except Exception:
                    pass
            _termina_processo()

    tetto = _arma_tetto(rimasti, _scaduto)
    risposta, errore = "", ""
    turno = None
    riprese = _riprese(job) if job.get("riprese") else 0
    passi = _passi(root, ident)
    # R7 fetta 6: turni in più dopo il tetto di chiamate di un turno, contati per il compito
    # (anche quelli di un processo di prima: bot #488 V-2)
    continuazioni = _leggi_continuazioni(root, ident)
    try:
        kernel = kernel_factory()
        if not compito_pulito(root, job):
            # Coda (M1, 18-12): il segno di contaminazione resta legato al compito; pulito solo
            # col segno del kernel (secondo passaggio di M1 sulla #513), ogni altro caso
            # (scritto prima, file alterato o scritto da fuori) vale contaminato
            try:
                kernel.compito_contaminato = True
            except Exception as e:  # §9
                logging.warning("sottofondo %s: segno di contaminazione non applicato: %s",
                                ident, e)
        noti = _strumenti_noti(kernel)
        # R7 fetta 5: prima del turno il piano (scritto dal forte o ripreso dal file); con un
        # piano il kernel offre segna_passo. Senza piano il turno è quello di prima.
        piano.extend(_prepara_piano(root, ident, kernel, job["compito"], passi))
        if piano:
            _collega_piano(kernel, root, ident, piano)
        prompt = (PREFISSO_TURNO + job["compito"] + NOTA_AUTONOMIA
                  + _nota_ripresa(riprese, passi) + _nota_piano(piano, riprese))
        sollecitato = False  # l'ultimo turno era un sollecito (prova M1)
        while True:
            da_fare_prima = _da_fare(piano)
            risposta, errore = "", ""
            turno = kernel.run_turn(prompt, cervello="forte")
            for ev in turno:
                if ev.get("type") == "tool_res":
                    _segna_passo(root, ident, passi, ev, noti)
                    continue
                if ev.get("type") == "final":
                    risposta = str(ev.get("content") or "")
                    break
                if ev.get("type") == "error":
                    errore = str(ev.get("content") or "errore")
                    break
            close = getattr(turno, "close", None)  # R-695-3-M2: ogni turno chiuso subito
            turno = None
            if callable(close):
                try:
                    close()
                except Exception:
                    pass
            # R7 fetta 6: il turno ha finito le chiamate al modello a metà piano ma il piano è
            # andato avanti → un turno nuovo dal primo passo da fare, finché il compito è
            # ancora aperto (non fermato dall'operatore, non chiuso dal tetto di tempo)
            with esito_lock:
                chiuso_da_altri = chiusura["fatta"]
            attuale = _leggi(percorso) or {}
            if chiuso_da_altri or _fermato(root, ident) or attuale.get("stato") != "in_corso":
                break
            al_tetto = _da_continuare(kernel, piano, da_fare_prima, continuazioni, risposta,
                                      errore)
            # Prova M1: risposta (spesso una domanda) con passi ancora da fare → sollecito
            sollecito = not al_tetto and _da_sollecitare(piano, da_fare_prima, continuazioni,
                                                         risposta, errore, sollecitato)
            if not (al_tetto or sollecito):
                break
            continuazioni += 1
            sollecitato = sollecito
            _salva_continuazioni(root, ident, continuazioni)
            logging.warning("sottofondo %s: %s, continuazione %d", ident,
                            "tetto di chiamate del turno a metà piano" if al_tetto
                            else "risposta con passi ancora da fare", continuazioni)
            prompt = (PREFISSO_TURNO + job["compito"] + NOTA_AUTONOMIA
                      + (_nota_continuazione(continuazioni, passi) if al_tetto
                         else _nota_sollecito(continuazioni, piano, passi))
                      + _nota_piano(piano, 1))
    except Exception as e:  # §9: mai crash, il compito finisce «ko»
        errore = f"eccezione {type(e).__name__}"
        logging.warning("sottofondo %s: %s", ident, e)
    finally:
        close = getattr(turno, "close", None)  # R-695-3-M2: il kernel chiude subito il turno
        if callable(close):
            try:
                close()
            except Exception:
                pass
    try:
        tetto.cancel()
    except Exception:
        pass
    with esito_lock:
        gia_chiuso = chiusura["fatta"]
        chiusura["fatta"] = True
    if gia_chiuso:
        # il timer ha già chiuso il compito «ko», avvisato e sta fermando il processo
        logging.warning("sottofondo %s: tetto scaduto a fine turno, esito ignorato", ident)
        # R-853R7-2: si aspetta il timer (chiusura «ko», avviso, arresto) invece di uscire
        # e congelarlo a metà avviso; l'attesa supera quella del timer di sicurezza, così è
        # sempre il timer a chiudere il processo
        attendi = getattr(tetto, "join", None)
        if callable(attendi):
            try:
                attendi(ATTESA_AVVISO_DURO_S + 30)
            except Exception:
                pass
        return 1
    ok = bool(risposta.strip()) and not errore
    attuale = _leggi(percorso)
    if attuale and attuale.get("stato") == "ko":
        # R-697-2-M2: il compito è già stato chiuso (oltre la durata massima) e l'operatore
        # avvisato: niente secondo esito né secondo avviso contraddittorio.
        logging.warning("sottofondo %s: già chiuso, esito tardivo ignorato", ident)
        return 1
    job.update(stato="ok" if ok else "ko", fine=time.time(),
               risposta=risposta if ok else "", errore="" if ok else (errore or "nessuna risposta"))
    _scrivi_compito(root, job, nome=ident)
    if not ok:
        _metti_in_pausa(root)  # R-1030-2; R-1031-1: prima di liberare il posto
    try:
        (cartella / ATTIVO).unlink()
    except FileNotFoundError:
        pass
    except OSError as e:
        # Bot #349 (147d6c8) V-1: il posto non tolto non deve impedire l'avviso finale
        # promesso; il posto si libera da solo (processo morto → ripulito)
        logging.warning("sottofondo %s: posto non tolto: %s", ident, e)
    titolo = _titolo(job["compito"])
    # R7 fetta 1: l'operatore sa che il compito si era interrotto ed è ripartito
    ripreso = (f" (ripreso {riprese} {'volta' if riprese == 1 else 'volte'} dopo "
               "un'interruzione)" if riprese else "")
    # R7 fetta 6: il lavoro ha superato le chiamate al modello di un turno
    ripreso += f" (in {continuazioni + 1} turni)" if continuazioni else ""
    # R7 fetta 5: con un piano, la riga dei passi subito dopo il titolo; la risposta si
    # accorcia quanto serve perché l'avviso resti nei AVVISO_MAX caratteri
    riga = _riga_passi(piano)
    if ok:
        testa = f"Ho finito il compito in sottofondo «{titolo}»{ripreso}." + (f" {riga}" if riga else "")
        spazio = min(RISPOSTA_AVVISO_MAX, AVVISO_MAX - 20 - len(testa))
        testo = f"{testa} {_breve(risposta, max(100, spazio))}"
    else:
        errore_breve = _breve(job["errore"], 200)
        testo = (f"Il compito in sottofondo «{titolo}»{ripreso} non è riuscito: {errore_breve}"
                 if not riga else
                 # R-890R7-1: con un piano, la riga dei passi PRIMA dell'errore, così un
                 # taglio in coda (_entro_il_tetto) toglie l'errore, non i passi
                 f"Il compito in sottofondo «{titolo}»{ripreso} non è riuscito. {riga} "
                 f"Errore: {errore_breve}")
    _avvisa(root, testo, ident, avvisa)
    return 0 if ok else 1

# ---- Fetta 3.2 (chat M2, 7 nov): lettura a voce dei compiti finiti ----

LETTI_MAX = 2              # compiti letti a voce per turno
LETTURA_RISPOSTA_MAX = 250  # caratteri della risposta letta a voce (il resto è su Telegram)


def _ore_lettura() -> float:
    ore = max(1.0, _numero_env("GAS_SOTTOFONDO_LEGGI_ORE", 24))
    return ore if math.isfinite(ore * 3600) else 24.0


def da_leggere(root: Path) -> list:
    """Fetta 3.2: compiti finiti (ok/ko) nelle ultime GAS_SOTTOFONDO_LEGGI_ORE (default 24) e
    non ancora letti a voce, i più vecchi prima, al massimo LETTI_MAX. Mai eccezioni (§9)."""
    try:
        cartella = Path(root) / CARTELLA
        if not cartella.is_dir():
            return []
        limite = time.time() - _ore_lettura() * 3600
        finiti = []
        for f in cartella.glob("*.json"):
            if f.name == ATTIVO:
                continue
            job = _leggi(f)
            if (not job or job.get("stato") not in ("ok", "ko") or job.get("letto_a_voce")
                    or job.get("errore") == TOLTO  # R-1044-1: tolto con /togli, niente voce
                    or not isinstance(job.get("id"), str) or f.stem != job["id"]
                    # R-994R7-1: si legge a voce solo un compito nato a voce (i compiti
                    # di prima del 17-12, senza il campo, nascevano tutti a voce)
                    or job.get("voce", True) is not True):
                continue
            try:
                fine = float(job.get("fine") or 0)
            except (TypeError, ValueError):
                continue
            if math.isfinite(fine) and fine >= limite:
                finiti.append((fine, job))
        finiti.sort(key=lambda x: x[0])
        return [job for _, job in finiti[:LETTI_MAX]]
    except Exception as e:
        logging.warning("sottofondo: lettura dei finiti non riuscita: %s", e)
        return []


def frase_finiti(jobs: list) -> str:
    """Le frasi da dire prima della risposta: titolo e un riassunto corto per ogni compito."""
    frasi = []
    for job in jobs:
        titolo = _breve(job.get("compito", ""), 80)
        if job.get("stato") == "ok":
            riassunto = _breve(job.get("risposta", ""), LETTURA_RISPOSTA_MAX)
            # ve #350 V-2: senza risposta niente «:» seguiti dal vuoto
            frasi.append(f"Ho finito il compito in sottofondo «{titolo}»: {riassunto}"
                         if riassunto else f"Ho finito il compito in sottofondo «{titolo}».")
        else:
            frasi.append(f"Il compito in sottofondo «{titolo}» non è riuscito.")
    return " ".join(frasi)


def segna_letti(root: Path, jobs: list) -> None:
    """Segna come letti a voce (così non si ripetono). Mai eccezioni (§9)."""
    for job in jobs:
        try:
            percorso = Path(root) / CARTELLA / f"{Path(str(job.get('id'))).name}.json"
            attuale = _leggi(percorso)
            if attuale and attuale.get("stato") in ("ok", "ko"):
                attuale["letto_a_voce"] = True
                _scrivi_privato(percorso, attuale)
        except Exception as e:
            logging.warning("sottofondo: segno di lettura non scritto: %s", e)


RESOCONTO_ORE = 24          # finestra del resoconto della notte


def resoconto(root: Path, ore: float = RESOCONTO_ORE) -> Optional[Dict[str, Any]]:
    """Resoconto dei compiti in sottofondo per il messaggio della notte (18-12, richiesta di
    M1): quanti compiti sono finiti bene e male nelle ultime `ore` (mai una «fine» nel futuro),
    uno in corso o no, quanti in coda e quanti a orario con la firma del kernel, se la coda è
    in pausa e se la pausa viene dal registro dei compiti eseguiti illeggibile. SOLO numeri: mai titolo, risposta o errore (il messaggio del mattino
    è a lista bianca, decisione dell'operatore del 2026-12-10; i titoli li danno /coda e gli
    avvisi). None se la cartella non esiste (funzione mai usata); {"non_letto": True} se non si
    legge, così la notte non lo confonde con «nessun compito». Mai eccezioni (§9)."""
    try:
        cartella = Path(root) / CARTELLA
        if not cartella.is_dir():
            return None
        limite = time.time() - float(ore) * 3600
        conti = {"ok": 0, "ko": 0}
        for f in cartella.glob("*.json"):
            if f.name == ATTIVO:
                continue
            job = _leggi(f)
            if (not job or job.get("stato") not in conti
                    or str(job.get("id") or "") != f.stem or job.get("errore") == TOLTO):
                continue  # un compito tolto con /togli non è «non riuscito»
            try:
                fine = float(job.get("fine"))
            except (TypeError, ValueError, OverflowError):
                continue
            # Bot e verifica esterna #516 V-2: una «fine» nel futuro (orologio indietro, file
            # ritoccato) non conta, con lo stesso margine di `_nel_futuro`
            if math.isfinite(fine) and limite <= fine <= time.time() + 120:
                conti[job["stato"]] += 1
        # Bot #516 V-3: in coda solo i compiti con la firma del kernel (gli altri non partono);
        # i compiti a orario a parte (M1, 18-12)
        firmati = [j for j in in_fila(root) if compito_firmato(root, j)]
        fila = sum(1 for j in firmati if "alle" not in j)
        a_orario = len(firmati) - fila
        return {**conti, "in_corso": attivo(root) is not None, "in_fila": fila,
                "a_orario": a_orario,
                "in_pausa": bool(firmati) and _in_pausa(root),
                "pausa_registro": bool(firmati) and _pausa_per_registro(root)}
    except Exception as e:
        logging.warning("sottofondo: resoconto per la notte non riuscito: %s", type(e).__name__)
        return {"non_letto": True}
