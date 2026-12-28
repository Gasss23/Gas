"""Collection di pytest (F-mac-3 / R-190-1): `tests/test_unit_kernel.py` NON è un modulo
pytest ma uno script (`python tests/test_unit_kernel.py`, così lo lancia la CI) che esegue
tutta la suite all'import e chiude con sys.exit: raccolto da `pytest` senza target mandava
la sessione in INTERNALERROR. Si esclude dalla collection; resta eseguito come script.
"""
collect_ignore = ["test_unit_kernel.py"]

# Prova reale 2026-10-11: gas.main() ora carica il `.env` dell'operatore all'avvio.
# Nella suite pytest no: niente chiavi/token reali nei test (stessa linea di R-c4b1-1).
import os as _os
_os.environ["GAS_NO_DOTENV"] = "1"
# Decisione dell'operatore del 2026-11-23: GAS_SOLO_OPUS è acceso di default (tutto a Opus).
# Le suite provano la cascata dei cervelli, quindi lo spengono; il caso acceso lo provano
# i test che lo accendono da sé (kernel T119).
_os.environ["GAS_SOLO_OPUS"] = "0"
# Buongiorno a voce (18-12): acceso di default, cambierebbe le frasi attese dalle suite della
# voce; lo accendono da sé i test che lo provano.
_os.environ["GAS_VOCE_BUONGIORNO"] = "0"


# R-809-2: il kernel legge i clienti del CRM anche dalla cartella del repo
# (`gas._RADICE_REPO`, R-808-4). Sul Mac e sul VPS lì c'è il file VERO dei clienti: le suite
# pytest che costruiscono `GasKernel` (notte, manutenzione, voice_contesto…) non devono
# leggerlo, né ereditare un GAS_CRM_DB esportato dalla shell. La suite del kernel (script,
# non pytest) fa lo stesso da sé.
import sys as _sys

import pytest as _pytest


@_pytest.fixture(scope="session")
def _radice_repo_finta(tmp_path_factory):
    return tmp_path_factory.mktemp("repo_finto_crm")


@_pytest.fixture(autouse=True)
def _tetto_voce_isolato(monkeypatch, _radice_repo_finta):
    # R8, R-1057-1: il ~/.zshrc dell'operatore esporta il .env in ogni terminale; con un
    # tetto della voce lì dentro le suite consumerebbero il conto VERO di ~/Gas (condiviso col
    # server voce e col bot) e darebbero falsi rossi. Tetti spenti e conto in una cartella
    # finta: i test che provano il tetto lo accendono da sé, col loro file.
    monkeypatch.delenv("GAS_VOCE_TTS_CARATTERI_GIORNO", raising=False)
    monkeypatch.delenv("GAS_VOCE_STT_GIORNO", raising=False)
    # V-1 verifica esterna #556: con GAS_VOCE_LOG_TRASCRIZIONE nel .env esportato, le suite
    # scriverebbero frasi di prova nel file VERO delle trascrizioni (~/.gas_trascrizioni):
    # spento per tutti, i test delle trascrizioni lo accendono da sé con una HOME finta
    monkeypatch.delenv("GAS_VOCE_LOG_TRASCRIZIONE", raising=False)
    monkeypatch.setenv("GAS_VOCE_USO_FILE", str(_radice_repo_finta / ".gas_voce_uso.json"))


@_pytest.fixture(autouse=True)
def _crm_vero_isolato(monkeypatch, _radice_repo_finta):
    monkeypatch.delenv("GAS_CRM_DB", raising=False)
    # la copia cifrata del CRM non deve mai finire nell'iCloud vero dell'operatore (il suo
    # ~/.zshrc esporta il .env in ogni terminale): senza password resta spenta
    monkeypatch.delenv("GAS_CRM_BACKUP_PASSWORD", raising=False)
    monkeypatch.delenv("GAS_CRM_BACKUP_CIFRATO_DIR", raising=False)
    monkeypatch.delenv("GAS_CRM_SCHEDA_PASSWORD", raising=False)  # R-864-2: anche la scheda offline
    gas = _sys.modules.get("gas")
    if gas is not None and hasattr(gas, "_RADICE_REPO"):
        monkeypatch.setattr(gas, "_RADICE_REPO", _radice_repo_finta)


@_pytest.fixture(autouse=True)
def _gabbia_vera_isolata(monkeypatch, _radice_repo_finta):
    """R-1111G-2 e R-1121G-2: /ferma, /coda e «a che punto sei?» guardano la cartella dei lavori
    della gabbia nel repo. Sul Mac, con un lavoro vero in corso, le suite lanciate in ~/Gas non
    devono né vederlo né fermarlo. Isola solo quella cartella: un test che arrivasse a `lavoro._uccidi`
    o alla cartella madre vera li deve sostituire da sé (V-2 del bot su 25a12345)."""
    try:
        from modules.gabbia import lavoro
    except ImportError:  # suite lanciata senza la cartella di Gas nel percorso
        return
    monkeypatch.setattr(lavoro, "RADICE", _radice_repo_finta)


@_pytest.fixture(autouse=True)
def _avvisi_rete_del_bot_isolati(monkeypatch):
    """Bot su 35314194 (#474) V-2: `_avvisi_rete` del bot Telegram è globale e prima lo
    azzerava solo la fixture `rete`, quindi un test che lascia avvisi ricordati poteva tacere
    quelli del test dopo (conta l'ordine). Ogni test parte con la tabella vuota. Bot su
    032a780e (#479) V-1: anche lo username che `run_bot` scrive in `_BOT_USERNAME` torna com'era
    a fine test."""
    bot = _sys.modules.get("modules.telegram.bot")
    if bot is not None and hasattr(bot, "_avvisi_rete"):
        monkeypatch.setattr(bot, "_avvisi_rete", {})
    if bot is not None and hasattr(bot, "_avvisi_rete_persi"):
        monkeypatch.setattr(bot, "_avvisi_rete_persi", [0])
    if bot is not None and hasattr(bot, "_filtro_rete_rotto_detto"):
        monkeypatch.setattr(bot, "_filtro_rete_rotto_detto", [False])
    if bot is not None and hasattr(bot, "_BOT_USERNAME"):
        monkeypatch.setattr(bot, "_BOT_USERNAME", bot._BOT_USERNAME)
