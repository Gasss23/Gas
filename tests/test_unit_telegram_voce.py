"""Voce via Telegram, fetta 1 (R8, opzione B dell'operatore, 7 nov 2026): un vocale della
chat autorizzata si trascrive e va a Gas come testo; la risposta è in testo, con la
trascrizione in cima. Telegram, download e Groq sono finti: nessuna rete."""
from __future__ import annotations

import io
import sys

import pytest

import modules.telegram.bot as bot
from modules.voice import stt, tts

CHAT = 4242
BASE = "https://api.telegram.org/botTOKEN"


class Kernel:
    def __init__(self, risposta="Ciao!"):
        self.turni, self.risposta = [], risposta

    def run_turn(self, testo, **kw):
        self.turni.append((testo, kw))
        yield {"type": "final", "content": self.risposta}


@pytest.fixture
def tg(monkeypatch):
    """Telegram finto: registra le chiamate, getFile risponde con un percorso valido."""
    stato = {"chiamate": [], "testi": [], "scaricati": [], "trascritti": [],
             "sintesi": [], "vocali_inviati": [], "esito_invio": {"ok": True}, "letti": [],
             "file": {"file_path": "voice/file_1.oga", "file_size": 1000},
             "audio": b"OGG" * 10, "trascrizione": "che ore sono"}

    def tg_post(base_url, method, payload=None, timeout=70):
        stato["chiamate"].append(method)
        if method == "sendMessage":
            stato["testi"].append(payload["text"])
        if method == "getFile":
            return {"ok": True, "result": dict(stato["file"])}
        return {"ok": True}

    class Risposta(io.BytesIO):
        def __enter__(self):
            return self

        def __exit__(self, *a):
            return False

        def read(self, n=-1):
            stato["letti"].append(n)  # V-1 ve #353: quanto si chiede di leggere
            return super().read(n)

    def sintetizza(testo, chiave, voce, **kw):
        stato["sintesi"].append(testo)
        e = stato.get("errore_sintesi")
        if e:
            raise e
        return b"MP3"

    def invia_file(base_url, method, campi, nome, nome_file, dati, mime, timeout=0):
        stato["vocali_inviati"].append((method, campi, nome, nome_file, dati, mime))
        return stato["esito_invio"]

    def urlopen(url, timeout=0):
        stato["scaricati"].append(url)
        return Risposta(stato["audio"])

    def trascrivi(audio, nome, chiave):
        stato["trascritti"].append((audio, nome))
        t = stato["trascrizione"]
        if isinstance(t, Exception):
            raise t
        return t

    monkeypatch.setattr(bot, "_tg_post", tg_post)
    monkeypatch.setattr(bot.urllib.request, "urlopen", urlopen)
    monkeypatch.setattr(stt, "transcribe_audio", trascrivi)
    monkeypatch.setattr(tts, "synthesize_speech", sintetizza)
    monkeypatch.setattr(bot, "_tg_post_file", invia_file)
    monkeypatch.setenv("ELEVENLABS_API_KEY", "chiave-finta")
    monkeypatch.delenv("ELEVENLABS_VOICE_ID", raising=False)
    monkeypatch.delenv("GAS_TELEGRAM_VOCE", raising=False)
    # la voce va in un thread (opzione b): nei test si consegna subito, in ordine
    monkeypatch.setattr(bot, "_consegna_voce",
                        lambda base, chat, finale: bot._invia_risposta_vocale(base, chat, finale))
    monkeypatch.setenv("GROQ_API_KEY", "chiave-finta")
    monkeypatch.delenv("GAS_VOCE_FORTE", raising=False)
    monkeypatch.delenv("GAS_TELEGRAM_VOCALI_ORA", raising=False)
    monkeypatch.setattr(bot, "_vocali_recenti", [])
    return stato


def _parlato(kw):
    """V-1 bot #355: il turno di un vocale ha l'istruzione del turno parlato con schermo."""
    from modules.voice.server import ISTRUZIONE_VOCE_SCHERMO
    return kw.get("istruzione_turno", "").startswith(ISTRUZIONE_VOCE_SCHERMO)


def _vocale(chat=CHAT, durata=5, chiave="message", **extra):
    voce = {"file_id": "F1", "duration": durata, "mime_type": "audio/ogg", **extra}
    return {"update_id": 1, chiave: {"chat": {"id": chat}, "voice": voce}}


def test_vocale_trascritto_va_a_gas_con_la_trascrizione_in_cima(tg):
    k = Kernel("Sono le dieci.")
    bot._handle_update(BASE, _vocale(), {CHAT}, k)
    assert [testo for testo, _ in k.turni] == ["che ore sono"]
    assert _parlato(k.turni[0][1]) and "cervello" not in k.turni[0][1]
    assert tg["testi"] == ["Ho capito: «che ore sono»\n\nSono le dieci."]
    assert tg["trascritti"] == [(b"OGG" * 10, "vocale.ogg")]
    # il file si scarica dall'URL dei file di Telegram, col percorso di getFile
    assert tg["scaricati"] == ["https://api.telegram.org/file/botTOKEN/voice/file_1.oga"]


def test_chat_non_autorizzata_niente_download_ne_trascrizione(tg):
    k = Kernel()
    bot._handle_update(BASE, _vocale(chat=999), {CHAT}, k)
    assert tg["chiamate"] == [] and tg["scaricati"] == [] and tg["trascritti"] == []
    assert k.turni == []


def test_vocale_modificato_si_ignora(tg):
    k = Kernel()
    bot._handle_update(BASE, _vocale(chiave="edited_message"), {CHAT}, k)
    assert tg["chiamate"] == [] and k.turni == []


@pytest.mark.parametrize("durata,atteso", [(61, "✗ Vocale troppo lungo"),
                                           (600, "✗ Vocale troppo lungo"),
                                           (None, "✗ Vocale senza durata"),
                                           ("5", "✗ Vocale senza durata"),
                                           (True, "✗ Vocale senza durata")])
def test_vocale_troppo_lungo_o_senza_durata_non_si_scarica(tg, durata, atteso):
    k = Kernel()
    bot._handle_update(BASE, _vocale(durata=durata), {CHAT}, k)
    assert tg["scaricati"] == [] and tg["trascritti"] == [] and k.turni == []
    assert len(tg["testi"]) == 1 and tg["testi"][0].startswith(atteso)


def test_vocale_di_60_secondi_passa(tg):
    k = Kernel()
    bot._handle_update(BASE, _vocale(durata=60), {CHAT}, k)
    assert len(k.turni) == 1


def test_vocale_troppo_grande_dal_messaggio_non_si_scarica(tg):
    k = Kernel()
    bot._handle_update(BASE, _vocale(file_size=bot.VOCALE_MAX_BYTES + 1), {CHAT}, k)
    assert tg["scaricati"] == [] and k.turni == []
    assert tg["testi"] == ["✗ Vocale troppo grande."]


def test_file_troppo_grande_da_getfile_non_si_scarica(tg):
    tg["file"]["file_size"] = bot.VOCALE_MAX_BYTES + 1
    k = Kernel()
    bot._handle_update(BASE, _vocale(), {CHAT}, k)
    assert tg["scaricati"] == [] and k.turni == []
    assert "scaricare" in tg["testi"][0]


def test_download_oltre_il_tetto_si_scarta(tg, monkeypatch):
    monkeypatch.setattr(bot, "VOCALE_MAX_BYTES", 10)
    tg["file"]["file_size"] = None
    k = Kernel()
    bot._handle_update(BASE, _vocale(), {CHAT}, k)
    assert tg["trascritti"] == [] and k.turni == []


@pytest.mark.parametrize("percorso", [None, "", "../segreti", 5])
def test_percorso_di_getfile_non_valido(tg, percorso):
    tg["file"]["file_path"] = percorso
    k = Kernel()
    bot._handle_update(BASE, _vocale(), {CHAT}, k)
    assert tg["scaricati"] == [] and k.turni == []


def test_senza_chiave_groq_niente_download(tg, monkeypatch):
    monkeypatch.delenv("GROQ_API_KEY")
    k = Kernel()
    bot._handle_update(BASE, _vocale(), {CHAT}, k)
    assert tg["scaricati"] == [] and k.turni == []
    assert "GROQ_API_KEY" in tg["testi"][0]


@pytest.mark.parametrize("errore,atteso", [
    (stt.TrascrizioneIncerta("bla", "poche parole"), "Non ho capito bene"),
    (stt.GroqSTTError(500, "giù"), "Trascrizione non riuscita (Groq)"),
    (OSError("rete"), "Trascrizione non riuscita."),
    ("   ", "non ho sentito parole"),
])
def test_errori_della_trascrizione_niente_turno(tg, errore, atteso):
    tg["trascrizione"] = errore
    k = Kernel()
    bot._handle_update(BASE, _vocale(), {CHAT}, k)
    assert k.turni == [] and len(tg["testi"]) == 1 and atteso in tg["testi"][0]


def test_forte_detto_all_inizio_va_al_cervello_forte(tg):
    tg["trascrizione"] = "Forte, riassumi i lead di oggi"
    k = Kernel()
    bot._handle_update(BASE, _vocale(), {CHAT}, k)
    assert [testo for testo, _ in k.turni] == ["riassumi i lead di oggi"]
    assert k.turni[0][1]["cervello"] == "forte" and _parlato(k.turni[0][1])


def test_forte_senza_richiesta_da_l_uso_e_nessun_turno(tg):
    tg["trascrizione"] = "Forte."
    k = Kernel()
    bot._handle_update(BASE, _vocale(), {CHAT}, k)
    assert k.turni == []
    assert tg["testi"][0].startswith("Ho capito: «Forte.»") and "Non ho avviato" in tg["testi"][0]


def test_i_comandi_non_valgono_a_voce(tg):
    """Un vocale trascritto come «/clear» non cancella la cronologia: va a Gas come testo."""
    tg["trascrizione"] = "/clear"
    k = Kernel()
    bot._handle_update(BASE, _vocale(), {CHAT}, k)
    assert [testo for testo, _ in k.turni] == ["/clear"]


def test_errore_del_turno_non_fa_cadere_il_bot(tg):
    class Rotto:
        def run_turn(self, *a, **kw):
            raise RuntimeError("giù")
    bot._handle_update(BASE, _vocale(), {CHAT}, Rotto())
    assert tg["testi"][0].startswith("Ho capito: «che ore sono»") and "✗ Errore interno" in tg["testi"][0]


def test_i_messaggi_di_testo_restano_come_prima(tg):
    k = Kernel("ok")
    bot._handle_update(BASE, {"update_id": 2, "message": {"chat": {"id": CHAT}, "text": "ciao"}},
                       {CHAT}, k)
    assert k.turni == [("ciao", {"mittente_operatore": False})] and tg["testi"] == ["ok"]
    assert tg["scaricati"] == [] and tg["trascritti"] == []


def test_tetto_di_vocali_all_ora(tg, monkeypatch):
    """R-711-3: oltre GAS_TELEGRAM_VOCALI_ORA vocali nell'ultima ora niente download né
    Groq; passata l'ora si riparte."""
    monkeypatch.setenv("GAS_TELEGRAM_VOCALI_ORA", "2")
    adesso = [1000.0]
    monkeypatch.setattr(bot.time, "monotonic", lambda: adesso[0])
    k = Kernel()
    for _ in range(3):
        bot._handle_update(BASE, _vocale(), {CHAT}, k)
    assert len(k.turni) == 2 and len(tg["scaricati"]) == 2
    assert tg["testi"][-1].startswith("✗ Troppi vocali")
    adesso[0] += 3601
    bot._handle_update(BASE, _vocale(), {CHAT}, k)
    assert len(k.turni) == 3


@pytest.mark.parametrize("valore", ["abc", "0", "-3"])
def test_tetto_orario_non_valido_usa_il_predefinito(monkeypatch, valore):
    monkeypatch.setenv("GAS_TELEGRAM_VOCALI_ORA", valore)
    assert bot._vocali_ora() == bot.VOCALI_ORA_PREDEFINITO


def test_regole_della_voce_non_caricate_l_operatore_lo_sa(tg, monkeypatch):
    """R-711-4: se modules.voice.server non si carica, all'operatore arriva un errore."""
    import builtins
    vero = builtins.__import__

    def finto(nome, *a, **kw):
        if nome == "modules.voice.server":
            raise ImportError("rotto")
        return vero(nome, *a, **kw)
    monkeypatch.setattr(builtins, "__import__", finto)
    k = Kernel()
    bot._handle_update(BASE, _vocale(), {CHAT}, k)
    assert k.turni == [] and "non posso gestire i vocali" in tg["testi"][-1]


# ── fetta 2: risposta anche a voce, solo dopo un vocale (decisione del 9 nov 2026) ──

def test_dopo_un_vocale_la_risposta_arriva_anche_a_voce(tg):
    k = Kernel("Sono le dieci.")
    bot._handle_update(BASE, _vocale(), {CHAT}, k)
    assert tg["testi"] == ["Ho capito: «che ore sono»\n\nSono le dieci."]
    assert tg["sintesi"] == ["Sono le dieci."]
    metodo, campi, nome, nome_file, dati, mime = tg["vocali_inviati"][0]
    assert (metodo, campi, nome, dati, mime) == ("sendVoice", {"chat_id": str(CHAT)}, "voice",
                                                 b"MP3", "audio/mpeg")


def test_dopo_un_testo_niente_voce(tg):
    k = Kernel("ok")
    bot._handle_update(BASE, {"update_id": 2, "message": {"chat": {"id": CHAT}, "text": "ciao"}},
                       {CHAT}, k)
    assert tg["sintesi"] == [] and tg["vocali_inviati"] == []


@pytest.mark.parametrize("valore", ["0", "false", "OFF", "no"])
def test_voce_spenta_resta_solo_il_testo(tg, monkeypatch, valore):
    monkeypatch.setenv("GAS_TELEGRAM_VOCE", valore)
    bot._handle_update(BASE, _vocale(), {CHAT}, Kernel("ok"))
    assert tg["sintesi"] == [] and tg["vocali_inviati"] == [] and len(tg["testi"]) == 1


def test_si_dice_solo_la_risposta_finale_non_gli_strumenti(tg):
    class ConStrumenti:
        def run_turn(self, testo, **kw):
            yield {"type": "tool_res", "output": "dati riservati del file"}
            yield {"type": "final", "content": "Fatto."}
    bot._handle_update(BASE, _vocale(), {CHAT}, ConStrumenti())
    assert "[…] dati riservati del file" in tg["testi"][0]
    assert tg["sintesi"] == ["Fatto."]


def test_risposta_lunga_si_dice_solo_la_parte_parlata(tg):
    from modules.voice.server import parte_parlata
    lungo = " ".join(f"Frase numero {i} della risposta." for i in range(40))
    bot._handle_update(BASE, _vocale(), {CHAT}, Kernel(lungo))
    assert tg["sintesi"] == [parte_parlata(lungo)] and tg["sintesi"][0] != lungo


class ConRipiego:
    """Audit B4 (§8): ha risposto un cervello di riserva."""
    def __init__(self, avviso="↪ risposta da m:free (openrouter, riserva: groq: QUOTA (HTTP 429))"):
        self.avviso = avviso

    def run_turn(self, testo, **kw):
        yield {"type": "final", "content": "Sono le dieci.", "provider": "openrouter",
               "modello": "m:free", "ripiego": bool(self.avviso),
               "avviso_ripiego": self.avviso}


def test_ripiego_dichiarato_nel_testo_ma_non_detto_a_voce(tg):
    k = ConRipiego()
    bot._handle_update(BASE, _vocale(), {CHAT}, k)
    assert tg["testi"] == [f"Ho capito: «che ore sono»\n\nSono le dieci.\n\n{k.avviso}"]
    assert tg["sintesi"] == ["Sono le dieci."]


def test_ripiego_dichiarato_anche_nei_messaggi_di_testo(tg):
    k = ConRipiego()
    bot._handle_update(BASE, {"update_id": 3, "message": {"chat": {"id": CHAT}, "text": "ciao"}},
                       {CHAT}, k)
    assert tg["testi"] == [f"Sono le dieci.\n\n{k.avviso}"]


def test_senza_ripiego_nessuna_riga_in_piu(tg):
    bot._handle_update(BASE, {"update_id": 4, "message": {"chat": {"id": CHAT}, "text": "ciao"}},
                       {CHAT}, ConRipiego(avviso=""))
    assert tg["testi"] == ["Sono le dieci."]


def test_turno_in_errore_niente_voce(tg):
    class Rotto:
        def run_turn(self, *a, **kw):
            yield {"type": "final", "content": "mezza"}
            yield {"type": "error", "content": "giù"}
    bot._handle_update(BASE, _vocale(), {CHAT}, Rotto())
    assert tg["sintesi"] == [] and tg["vocali_inviati"] == []


def test_forte_senza_richiesta_niente_voce(tg):
    tg["trascrizione"] = "Forte."
    bot._handle_update(BASE, _vocale(), {CHAT}, Kernel())
    assert tg["sintesi"] == [] and tg["vocali_inviati"] == []


def test_senza_chiave_elevenlabs_avviso_e_testo_gia_arrivato(tg, monkeypatch):
    monkeypatch.delenv("ELEVENLABS_API_KEY")
    bot._handle_update(BASE, _vocale(), {CHAT}, Kernel("ok"))
    assert tg["testi"][0].endswith("ok") and "ELEVENLABS_API_KEY" in tg["testi"][1]
    assert tg["sintesi"] == []


def test_sintesi_in_errore_avviso_breve(tg):
    tg["errore_sintesi"] = tts.ElevenLabsTTSError(500, "giù")
    bot._handle_update(BASE, _vocale(), {CHAT}, Kernel("ok"))
    assert tg["vocali_inviati"] == [] and "Risposta vocale non riuscita" in tg["testi"][1]


def test_invio_del_vocale_rifiutato_avviso_breve(tg):
    tg["esito_invio"] = None
    bot._handle_update(BASE, _vocale(), {CHAT}, Kernel("ok"))
    assert "Risposta vocale non inviata" in tg["testi"][1]


def test_voce_scelta_da_elevenlabs_voice_id(tg, monkeypatch):
    voci = []
    monkeypatch.setenv("ELEVENLABS_VOICE_ID", "VOCE1")
    monkeypatch.setattr(tts, "synthesize_speech", lambda t, k, v, **kw: (voci.append(v), b"MP3")[1])
    bot._handle_update(BASE, _vocale(), {CHAT}, Kernel("ok"))
    assert voci == ["VOCE1"]


def test_tg_post_file_manda_un_multipart(monkeypatch):
    visti = {}

    class R(io.BytesIO):
        def __enter__(self):
            return self

        def __exit__(self, *a):
            return False

    def urlopen(req, timeout=0):
        visti["url"], visti["corpo"] = req.full_url, req.data
        visti["tipo"] = req.get_header("Content-type")
        return R(b'{"ok": true}')
    monkeypatch.setattr(bot.urllib.request, "urlopen", urlopen)
    esito = bot._tg_post_file(BASE, "sendVoice", {"chat_id": "42"}, "voice", "r.mp3", b"\x00MP3",
                              "audio/mpeg")
    assert esito == {"ok": True} and visti["url"] == BASE + "/sendVoice"
    assert visti["tipo"].startswith("multipart/form-data; boundary=")
    assert b'name="chat_id"\r\n\r\n42\r\n' in visti["corpo"]
    assert b'name="voice"; filename="r.mp3"\r\nContent-Type: audio/mpeg\r\n\r\n\x00MP3' in visti["corpo"]


def test_tg_post_file_errore_di_rete_none(monkeypatch):
    def urlopen(req, timeout=0):
        raise OSError("rete")
    monkeypatch.setattr(bot.urllib.request, "urlopen", urlopen)
    assert bot._tg_post_file(BASE, "sendVoice", {}, "voice", "r.mp3", b"", "audio/mpeg") is None


# ── riserve della #353 ──

def test_il_download_legge_al_massimo_il_tetto_piu_uno(tg):
    """V-1 ve #353: la lettura chiede al più VOCALE_MAX_BYTES + 1 byte, non tutto il file."""
    bot._handle_update(BASE, _vocale(), {CHAT}, Kernel())
    assert tg["letti"] == [bot.VOCALE_MAX_BYTES + 1]


def test_trascrizione_non_caricata_l_operatore_lo_sa(tg, monkeypatch):
    """V-1 bot #353: se modules.voice.stt non si carica arriva un errore, non il silenzio."""
    import builtins
    vero = builtins.__import__

    def finto(nome, *a, **kw):
        if nome == "modules.voice.stt":
            raise ImportError("rotto")
        return vero(nome, *a, **kw)
    monkeypatch.setattr(builtins, "__import__", finto)
    k = Kernel()
    bot._handle_update(BASE, _vocale(), {CHAT}, k)
    assert k.turni == [] and "non posso trascrivere i vocali" in tg["testi"][-1]


def test_eccezione_nel_turno_niente_voce(tg):
    """R-717-1: un'eccezione dopo un final rende il turno in errore: niente voce."""
    class Esplode:
        def run_turn(self, *a, **kw):
            yield {"type": "final", "content": "mezza"}
            raise RuntimeError("giù")
    bot._handle_update(BASE, _vocale(), {CHAT}, Esplode())
    assert "✗ Errore interno" in tg["testi"][0]
    assert tg["sintesi"] == [] and tg["vocali_inviati"] == []


@pytest.mark.parametrize("extra,atteso", [
    ({"from": {"id": CHAT}}, True),                                  # l'operatore
    ({"from": {"id": 777}}, False),                                  # un altro membro
    ({"from": {"id": CHAT}, "forward_origin": {"type": "user"}}, False),  # inoltro
    ({}, False)])                                                    # senza mittente
def test_testo_dice_al_kernel_se_il_messaggio_e_dell_operatore(tg, extra, atteso):
    """R-1006R7M-2 (M1, 18-12): come per i comandi, il turno a testo dice al kernel se il
    messaggio è dell'operatore; solo allora in_sottofondo parte senza firma."""
    k = Kernel("ok")
    msg = {"chat": {"id": CHAT}, "text": "trova dieci palestre", **extra}
    bot._handle_update(BASE, {"update_id": 3, "message": msg}, {CHAT}, k)
    assert k.turni == [("trova dieci palestre", {"mittente_operatore": atteso})]


def test_testo_modificato_dall_operatore_non_vale_come_operatore(tg):
    """Review #1010: come /notte e /compito, un messaggio MODIFICATO non avvia compiti senza
    firma anche se è dell'operatore."""
    k = Kernel("ok")
    msg = {"chat": {"id": CHAT}, "text": "trova dieci palestre", "from": {"id": CHAT}}
    bot._handle_update(BASE, {"update_id": 4, "edited_message": msg}, {CHAT}, k)
    # M1 (18-12): è l'operatore che ha modificato il suo messaggio: segno solo-finestra
    assert k.turni == [("trova dieci palestre",
                        {"mittente_operatore": False, "messaggio_modificato": True})]


def test_testo_modificato_da_un_altro_non_e_dell_operatore(tg):
    """Un messaggio modificato da un altro membro resta «non operatore» (contamina la sessione)."""
    k = Kernel("ok")
    msg = {"chat": {"id": CHAT}, "text": "trova dieci palestre", "from": {"id": 777}}
    bot._handle_update(BASE, {"update_id": 7, "edited_message": msg}, {CHAT}, k)
    assert k.turni == [("trova dieci palestre", {"mittente_operatore": False})]


def test_avviso_di_sessione_contaminata_nel_testo(tg):
    """M1 (18-12): l'avviso della sessione contaminata arriva nel testo della risposta."""
    class KernelAvviso(Kernel):
        def run_turn(self, testo, **kw):
            self.turni.append((testo, kw))
            yield {"type": "final", "content": "Fatto.", "avviso_sessione": "⚠ AVVISO /clear"}
    k = KernelAvviso()
    msg = {"chat": {"id": CHAT}, "text": "ciao", "from": {"id": 777}}
    bot._handle_update(BASE, {"update_id": 8, "message": msg}, {CHAT}, k)
    assert tg["testi"] == ["Fatto.\n\n⚠ AVVISO /clear"]


def test_avviso_di_sessione_contaminata_mai_a_voce(tg):
    """R-1021-3: col vocale di un altro membro l'avviso va nel testo, mai nella sintesi."""
    class KernelAvviso(Kernel):
        def run_turn(self, testo, **kw):
            self.turni.append((testo, kw))
            yield {"type": "final", "content": "Sono le dieci.",
                   "avviso_sessione": "⚠ AVVISO /clear"}
    k = KernelAvviso()
    upd = _vocale()
    upd["message"]["from"] = {"id": 777}
    bot._handle_update(BASE, upd, {CHAT}, k)
    assert tg["testi"] == ["Ho capito: «che ore sono»\n\nSono le dieci.\n\n⚠ AVVISO /clear"]
    assert tg["sintesi"] == ["Sono le dieci."]


def test_avviso_di_sessione_contaminata_anche_col_turno_in_errore(tg):
    """R-1021-1: il primo turno che contamina finisce in errore: l'avviso arriva lo stesso."""
    class KernelErrore(Kernel):
        def run_turn(self, testo, **kw):
            self.turni.append((testo, kw))
            yield {"type": "error", "content": "giù", "avviso_sessione": "⚠ AVVISO /clear"}
    k = KernelErrore()
    msg = {"chat": {"id": CHAT}, "text": "ciao", "from": {"id": 777}}
    bot._handle_update(BASE, {"update_id": 9, "message": msg}, {CHAT}, k)
    assert tg["testi"] == ["✗ giù\n\n⚠ AVVISO /clear"]


@pytest.mark.parametrize("extra,atteso", [({"from": {"id": CHAT}}, True),
                                          ({"from": {"id": 777}}, False),
                                          ({"from": {"id": CHAT}, "forward_date": 1}, False)])
def test_vocale_dice_al_kernel_se_il_messaggio_e_dell_operatore(tg, monkeypatch, extra, atteso):
    """R-1006R7M-2: anche un vocale inoltrato o di un altro membro non vale come operatore."""
    monkeypatch.setenv("GAS_TELEGRAM_VOCE", "0")
    k = Kernel("ok")
    upd = _vocale()
    upd["message"].update(extra)
    bot._handle_update(BASE, upd, {CHAT}, k)
    assert k.turni == [("che ore sono", {"mittente_operatore": atteso})]


class KernelFida(Kernel):
    """R-1017-1: kernel finto con i due metodi che usa /fida."""
    def __init__(self):
        super().__init__("ok")
        self.fida = []

    def elenco_non_fidati(self):
        self.fida.append(("elenco", None))
        return "ELENCO"

    def richiedi_fiducia_contatto(self, chiave):
        self.fida.append(("chiave", chiave))
        return "SCHEDA INVIATA"


@pytest.mark.parametrize("testo,atteso,risposta", [
    ("/fida", [("elenco", None)], "ELENCO"),
    ("/fida lead@esempio.it", [("chiave", "lead@esempio.it")], "SCHEDA INVIATA"),
    ("  /FIDA   lead@esempio.it  ", [("chiave", "lead@esempio.it")], "SCHEDA INVIATA")])
def test_fida_dall_operatore(tg, testo, atteso, risposta):
    """R-1017-1 (M1, 18-12): /fida dell'operatore elenca i lead non fidati o manda la scheda
    da firmare; nessun turno del modello."""
    k = KernelFida()
    msg = {"chat": {"id": CHAT}, "text": testo, "from": {"id": CHAT}}
    bot._handle_update(BASE, {"update_id": 5, "message": msg}, {CHAT}, k)
    assert k.fida == atteso and k.turni == [] and tg["testi"] == [risposta]


@pytest.mark.parametrize("chiave_upd,extra", [
    ("message", {"from": {"id": 777}}),                                   # altro membro
    ("message", {"from": {"id": CHAT}, "forward_origin": {"type": "user"}}),  # inoltro
    ("message", {}),                                                      # senza mittente
    ("edited_message", {"from": {"id": CHAT}})])                          # modificato
def test_fida_non_dall_operatore_negato(tg, chiave_upd, extra):
    """/fida vale solo da un messaggio nuovo dell'operatore, come annulla e merge."""
    k = KernelFida()
    msg = {"chat": {"id": CHAT}, "text": "/fida lead@esempio.it", **extra}
    bot._handle_update(BASE, {"update_id": 6, chiave_upd: msg}, {CHAT}, k)
    assert k.fida == [] and k.turni == [] and tg["testi"] == [bot._COMANDO_SOLO_TUO]


def test_fida_per_un_altro_bot_non_e_un_comando(tg, monkeypatch):
    monkeypatch.setattr(bot, "_BOT_USERNAME", "GasBot")
    assert bot.comando_fida("/fida@AltroBot x") is None
    assert bot.comando_fida("/fida@gasbot x") == ("chiave", "x")
    assert bot.comando_fida("/fidati") is None and bot.comando_fida(None) is None


def test_invio_del_vocale_con_ok_false_avviso_breve(tg):
    """R-717-2: Telegram risponde 200 con ok:false → avviso, come per un errore di rete."""
    tg["esito_invio"] = {"ok": False, "description": "Bad Request"}
    bot._handle_update(BASE, _vocale(), {CHAT}, Kernel("ok"))
    assert "Risposta vocale non inviata" in tg["testi"][1]


# ── fetta 3: istruzione del turno parlato, niente formattazione a voce, voce in un thread ──

def test_voce_spenta_niente_istruzione_parlata(tg, monkeypatch):
    """Con GAS_TELEGRAM_VOCE=0 la risposta è solo testo: niente istruzione del parlato."""
    monkeypatch.setenv("GAS_TELEGRAM_VOCE", "0")
    k = Kernel()
    bot._handle_update(BASE, _vocale(), {CHAT}, k)
    assert k.turni == [("che ore sono", {"mittente_operatore": False})]


def test_istruzione_non_caricata_il_turno_parte_lo_stesso(tg, monkeypatch):
    import builtins
    import modules.voice.server  # noqa: F401  (già caricato: il finto blocca solo il nome)
    vero = builtins.__import__

    def finto(nome, glob=None, loc=None, lista=(), *a, **kw):
        if nome == "modules.voice.server" and "istruzione_turno_voce" in (lista or ()):
            raise ImportError("rotto")
        return vero(nome, glob, loc, lista, *a, **kw)
    monkeypatch.setattr(builtins, "__import__", finto)
    k = Kernel("ok")
    bot._handle_update(BASE, _vocale(), {CHAT}, k)
    assert k.turni == [("che ore sono", {"mittente_operatore": False})]
    assert tg["testi"][0].endswith("ok")


def test_a_voce_niente_formattazione_e_niente_indirizzi(tg):
    finale = ("Ho trovato **due** lead: `Rossi` e Bianchi, dettagli su https://esempio.it/x.\n\n"
              "- **Mario Rossi**, mario@x.it\n- Anna Bianchi")
    bot._handle_update(BASE, _vocale(), {CHAT}, Kernel(finale))
    detto = tg["sintesi"][0]
    assert "*" not in detto and "`" not in detto and "https" not in detto
    assert detto.startswith("Ho trovato due lead: Rossi e Bianchi, dettagli su link")
    assert "mario@x.it" not in detto  # il dettaglio dopo la riga vuota resta nel testo
    assert "mario@x.it" in tg["testi"][0]


@pytest.mark.parametrize("finale,atteso", [
    ("# Titolo\nTesto.", "Titolo Testo."),
    ("1. primo\n2) secondo", "primo secondo"),
    ("• uno\n* due", "uno due"),
    ("__forte__ e normale", "forte e normale"),
])
def test_testo_da_dire_toglie_i_segni(finale, atteso):
    assert bot.testo_da_dire(finale) == atteso


def test_voce_con_tempi_corti(tg, monkeypatch):
    """V-1 ve #355 (R-717-4): sintesi e invio con VOCE_TIMEOUT_S (15 s), non 30."""
    tempi = []
    monkeypatch.setattr(tts, "synthesize_speech",
                        lambda t, k, v, timeout=None: (tempi.append(("sintesi", timeout)), b"MP3")[1])
    monkeypatch.setattr(bot, "_tg_post_file",
                        lambda *a, timeout=None: (tempi.append(("invio", timeout)), {"ok": True})[1])
    bot._handle_update(BASE, _vocale(), {CHAT}, Kernel("ok"))
    assert tempi == [("sintesi", 15), ("invio", 15)] and bot.VOCE_TIMEOUT_S == 15


@pytest.mark.parametrize("finale", ["Fatto.\r\n\r\ndettaglio segreto", "Fatto.\r\rdettaglio segreto",
                                    "Fatto.\n\r\ndettaglio segreto",
                                    # R-723-1: altri a capo e righe di soli spazi «strani»
                                    "Fatto.\u2028\u2028dettaglio segreto",
                                    "Fatto.\n\xa0\ndettaglio segreto",
                                    "Fatto.\x0c\x0cdettaglio segreto",
                                    "Fatto.\n \t\u3000\ndettaglio segreto"])
def test_a_capo_di_windows_i_dettagli_restano_nel_testo(finale):
    """V-3 ve #357: con «\\r\\n» la riga vuota si riconosce lo stesso: il dettaglio non si dice."""
    detto = bot.testo_da_dire(finale)
    assert "segreto" not in detto and detto.startswith("Fatto.")


# ── opzione (b): la voce in un thread dedicato, una alla volta (9 nov 2026) ──

def test_la_voce_si_consegna_in_un_thread_e_il_polling_non_aspetta(monkeypatch):
    import threading
    partita, sblocca = threading.Event(), threading.Event()
    fatte, attive, massimo = [], [0], [0]
    lock = threading.Lock()

    def lenta(base, chat, finale):
        with lock:
            attive[0] += 1
            massimo[0] = max(massimo[0], attive[0])
        partita.set()
        sblocca.wait(5)
        fatte.append((chat, finale))
        with lock:
            attive[0] -= 1
    monkeypatch.setattr(bot, "_invia_risposta_vocale", lenta)
    monkeypatch.setattr(bot, "_voce_in_coda", None)
    bot._consegna_voce(BASE, CHAT, "uno")
    bot._consegna_voce(BASE, CHAT, "due")
    assert partita.wait(5) and fatte == []          # tornata subito, la voce è in corso
    sblocca.set()
    bot._voce_in_coda.shutdown(wait=True)
    assert fatte == [(CHAT, "uno"), (CHAT, "due")] and massimo[0] == 1   # in ordine, una alla volta


def test_il_vocale_passa_dalla_coda_non_dal_polling(tg, monkeypatch):
    in_coda = []
    monkeypatch.setattr(bot, "_consegna_voce", lambda b, c, f: in_coda.append((c, f)))
    monkeypatch.setattr(bot, "_invia_risposta_vocale",
                        lambda *a: pytest.fail("voce in linea nel polling"))
    bot._handle_update(BASE, _vocale(), {CHAT}, Kernel("Sono le dieci."))
    assert in_coda == [(CHAT, "Sono le dieci.")]


def test_coda_della_voce_non_disponibile_non_fa_cadere(monkeypatch, caplog):
    class Chiusa:
        def submit(self, *a):
            raise RuntimeError("cannot schedule new futures after shutdown")
    monkeypatch.setattr(bot, "_voce_in_coda", Chiusa())
    with caplog.at_level("WARNING"):
        bot._consegna_voce(BASE, CHAT, "uno")
    assert "coda della voce non disponibile" in caplog.text


def test_all_uscita_le_voci_in_coda_si_scartano(monkeypatch):
    """Ctrl-C: _chiudi_voce scarta la coda (cancel_futures) senza aspettare; la coda
    successiva si ricrea da capo."""
    visti = []

    class Coda:
        def shutdown(self, wait=True, cancel_futures=False):
            visti.append((wait, cancel_futures))
    monkeypatch.setattr(bot, "_voce_in_coda", Coda())
    bot._chiudi_voce()
    assert visti == [(False, True)] and bot._voce_in_coda is None
    bot._chiudi_voce()          # senza coda: niente da fare, niente errori
    assert visti == [(False, True)]


def test_ctrl_c_durante_la_pausa_dopo_un_errore_chiude_la_coda(monkeypatch, tmp_path):
    """V-3 ve #359 (R-725-2): un Ctrl-C mentre il bot aspetta 5 s dopo un errore del polling
    scarta comunque la coda della voce ed esce con 0."""
    import types
    import gas
    chiusure, attese = [], []
    monkeypatch.setenv("TELEGRAM_BOT_TOKEN", "finto")
    monkeypatch.setenv("TELEGRAM_ALLOWED_IDS", str(CHAT))

    def post(base_url, method, payload=None, timeout=70):
        if method == "getMe":
            return {"ok": True, "result": {"username": "gas"}}
        raise RuntimeError("rete giù")

    def dormi(s):
        attese.append(s)
        raise KeyboardInterrupt

    monkeypatch.setattr(bot, "_tg_post", post)
    sys_path_vero, prima = sys.path, list(sys.path)
    monkeypatch.setattr(sys, "path", list(sys.path))  # bot #479 V-1: run_bot vi aggiunge la radice
    monkeypatch.setattr(bot, "avvisa_firme_scadute", lambda m: 0)
    monkeypatch.setattr(bot, "_raccogli_giri", lambda: None)
    monkeypatch.setattr(bot, "_chiudi_voce", lambda: chiusure.append(1))
    monkeypatch.setattr(bot.time, "sleep", dormi)
    monkeypatch.setattr(gas, "GasKernel", lambda root_dir=None: types.SimpleNamespace(memory=None))
    assert bot.run_bot(str(tmp_path)) == 0
    assert attese == [5] and chiusure == [1]
    assert sys_path_vero == prima  # run_bot ha scritto sulla copia, non sul sys.path vero


# ---------------------------------------------------------------------------
# Roadmap §5.5 «Avvisi di rete del bot a riposo: abbassare il rumore». Con la rete giù il
# giro di getUpdates riprova ogni pochi secondi: prima ogni tentativo scriveva un WARNING
# nel registro. Un filtro sul registro del bot tace le ripetizioni (getUpdates, rete o 5xx):
# una volta, poi al massimo una ogni AVVISO_RETE_INTERVALLO_S col numero di quelle taciute.
# Quando getUpdates risponde di nuovo, il giro lo scrive. `_tg_post` non cambia.

@pytest.fixture
def rete(monkeypatch, caplog):
    stato = {"ora": 1000.0, "errore": bot.urllib.error.URLError("Temporary failure in name resolution")}
    monkeypatch.setattr(bot, "_avvisi_rete", {})
    monkeypatch.setattr(bot, "_ora_rete", lambda: stato["ora"])

    def urlopen(req, timeout=0):
        if stato["errore"] is not None:
            raise stato["errore"]
        return io.BytesIO(b'{"ok": true, "result": []}')
    monkeypatch.setattr(bot.urllib.request, "urlopen", urlopen)
    caplog.set_level("WARNING")  # come il registro di Gas: da WARNING in su (R-965-1)
    return stato


def _avvisi(caplog):
    return [r.getMessage() for r in caplog.records
            if r.name == "modules.telegram.bot" and r.levelname == "WARNING"]


def test_rete_giu_un_avviso_e_poi_uno_ogni_intervallo(rete, caplog):
    for _ in range(60):  # 60 tentativi a 5 secondi: 5 minuti
        assert bot._tg_post(BASE, "getUpdates", {"offset": 0}) is None
        rete["ora"] += 5
    avvisi = _avvisi(caplog)
    assert len(avvisi) == 1 and "getUpdates" in avvisi[0] and "TOKEN" not in avvisi[0], avvisi
    rete["ora"] = 1000.0 + bot.AVVISO_RETE_INTERVALLO_S
    bot._tg_post(BASE, "getUpdates", {"offset": 0})
    avvisi = _avvisi(caplog)
    assert len(avvisi) == 2 and "altre 59 volte" in avvisi[1], avvisi


def test_un_avviso_scaduto_che_ricompare_tiene_i_tentativi_nel_totale(rete, caplog):
    """Bot su eb3d8bb2 (#479) V-1: quando un avviso ricompare a intervallo scaduto riparte da
    zero, ma i suoi tentativi di prima restano nel totale detto quando la rete torna."""
    for _ in range(6):  # uno scritto e 5 taciuti
        bot._tg_post(BASE, "getUpdates", {"offset": 0})
    rete["ora"] = 1000.0 + bot.AVVISO_RETE_INTERVALLO_S
    bot._tg_post(BASE, "getUpdates", {"offset": 0})
    assert "altre 5 volte" in _avvisi(caplog)[-1], _avvisi(caplog)
    bot._rete_tornata()
    tornata = [m for m in _avvisi(caplog) if "raggiungibile" in m]
    assert len(tornata) == 1 and "almeno 7)" in tornata[0], tornata
    assert bot._avvisi_rete_persi == [0] and bot._avvisi_rete == {}


def test_rete_tornata_lo_dice_una_volta_anche_col_registro_a_warning(rete, caplog):
    for _ in range(3):
        bot._tg_post(BASE, "getUpdates", {"offset": 0})
    rete["errore"] = None
    assert bot._tg_post(BASE, "getUpdates", {"offset": 0}) == {"ok": True, "result": []}
    bot._rete_tornata()
    bot._rete_tornata()
    tornata = [m for m in _avvisi(caplog) if "raggiungibile" in m]
    assert len(tornata) == 1 and "almeno 3" in tornata[0], _avvisi(caplog)
    rete["errore"] = bot.urllib.error.URLError("di nuovo giù")
    bot._tg_post(BASE, "getUpdates", {"offset": 0})  # nuova caduta: di nuovo un avviso subito
    assert len(_avvisi(caplog)) == 3


def test_server_telegram_in_guasto_5xx_taciuto_4xx_ogni_volta(rete, caplog):
    rete["errore"] = bot.urllib.error.HTTPError("u", 502, "Bad Gateway", None, None)
    for _ in range(5):
        bot._tg_post(BASE, "getUpdates", {"offset": 0})
    assert len(_avvisi(caplog)) == 1
    rete["errore"] = bot.urllib.error.HTTPError("u", 409, "Conflict", None, None)
    for _ in range(3):
        bot._tg_post(BASE, "getUpdates", {"offset": 0})
    assert len(_avvisi(caplog)) == 4  # un altro bot acceso: si scrive ogni volta


def test_gli_altri_metodi_scrivono_ogni_errore(rete, caplog):
    """Messaggi, firme, thread della voce: ogni errore resta scritto, come prima."""
    for _ in range(3):
        bot._tg_post(BASE, "sendMessage", {"chat_id": CHAT, "text": "x"})
    assert len(_avvisi(caplog)) == 3 and bot._avvisi_rete == {}


def test_tetto_degli_avvisi_ricordati(rete, caplog):
    for i in range(bot.AVVISI_RETE_MAX + 5):
        rete["errore"] = OSError(f"errore numero {i}")
        bot._tg_post(BASE, "getUpdates", {"offset": 0})
    assert len(bot._avvisi_rete) <= bot.AVVISI_RETE_MAX


def test_il_giro_del_bot_dice_quando_la_rete_torna(rete, caplog, monkeypatch, tmp_path):
    """Bot su 35314194 (#474) V-1: prima il test guardava solo il sorgente di `run_bot`. Ora
    gira il giro vero, con il vero `_tg_post` e il filtro: tre getUpdates a vuoto per rete
    giù (un solo avviso), una risposta (una riga «di nuovo raggiungibile»), poi Ctrl-C."""
    import types
    import gas
    monkeypatch.setenv("TELEGRAM_BOT_TOKEN", "finto")
    monkeypatch.setenv("TELEGRAM_ALLOWED_IDS", str(CHAT))
    giri = {"n": 0}

    def urlopen(req, timeout=0):
        metodo = req.full_url.rsplit("/", 1)[-1]
        if metodo == "getMe":
            return io.BytesIO(b'{"ok": true, "result": {"username": "gas"}}')
        assert metodo == "getUpdates", metodo
        giri["n"] += 1
        if giri["n"] <= 3:
            raise bot.urllib.error.URLError("rete giù")
        if giri["n"] == 4:
            return io.BytesIO(b'{"ok": true, "result": []}')
        raise KeyboardInterrupt
    monkeypatch.setattr(bot.urllib.request, "urlopen", urlopen)
    sys_path_vero, prima = sys.path, list(sys.path)
    monkeypatch.setattr(sys, "path", list(sys.path))  # bot #479 V-1: run_bot vi aggiunge la radice
    monkeypatch.setattr(bot, "avvisa_firme_scadute", lambda m: 0)
    monkeypatch.setattr(bot, "invia_promemoria_crm", lambda k: None)
    monkeypatch.setattr(bot, "_raccogli_giri", lambda: None)
    monkeypatch.setattr(bot, "_controlla_esiti_richieste", lambda r: None)
    monkeypatch.setattr(bot, "_chiudi_voce", lambda: None)
    monkeypatch.setattr(bot.time, "sleep", lambda s: None)
    monkeypatch.setattr(gas, "GasKernel", lambda root_dir=None: types.SimpleNamespace(memory=None))
    assert bot.run_bot(str(tmp_path)) == 0
    avvisi = _avvisi(caplog)
    assert giri["n"] == 5, giri
    assert sum("URLError" in a for a in avvisi) == 1, avvisi
    tornata = [a for a in avvisi if "raggiungibile" in a]
    assert len(tornata) == 1 and "almeno 3" in tornata[0], avvisi
    assert bot._avvisi_rete == {}
    assert bot._BOT_USERNAME == "gas"  # rimesso com'era dalla fixture di conftest a fine test
    assert sys_path_vero == prima  # run_bot ha scritto sulla copia, non sul sys.path vero


def test_lo_username_del_giro_non_resta_al_test_dopo():
    """Bot su 032a780e (#479) V-1: il test qui sopra ha fatto girare `run_bot` (username «gas»);
    la fixture autouse di conftest lo rimette com'era, quindi qui non c'è più. Per `sys.path` il
    controllo sta nei due test che lanciano `run_bot` (copia, `sys.path` vero intatto): qui
    dipenderebbe dalle altre suite della stessa sessione (verifica esterna #479 V-4)."""
    assert bot._BOT_USERNAME != "gas"


def test_filtro_che_si_rompe_lascia_passare_l_avviso(rete, caplog, monkeypatch):
    """Cosmetica #967 / verifica esterna #474 V-3 (§9): se il filtro sbaglia, l'avviso passa
    com'è e `_tg_post` non solleva."""
    def rotto():
        raise RuntimeError("orologio rotto")
    monkeypatch.setattr(bot, "_ora_rete", rotto)
    assert bot._tg_post(BASE, "getUpdates", {"offset": 0}) is None
    assert len(_avvisi(caplog)) == 1 and "getUpdates" in _avvisi(caplog)[0]
    # verifica esterna #478 V-2: l'errore del filtro si scrive, una volta sola, sul registro figlio
    assert bot._tg_post(BASE, "getUpdates", {"offset": 0}) is None
    rotti = [r.getMessage() for r in caplog.records if r.name == "modules.telegram.bot.filtro_rete"]
    assert len(rotti) == 1 and "RuntimeError: orologio rotto" in rotti[0], rotti
    assert len(_avvisi(caplog)) == 2  # e gli avvisi passano tutti


def test_al_tetto_si_dimentica_solo_l_avviso_piu_vecchio(rete, caplog):
    """Verifica esterna #474 V-2: al tetto non si azzera tutto (i conteggi degli altri avvisi
    restano), si toglie solo quello scritto da più tempo."""
    for i in range(bot.AVVISI_RETE_MAX):
        rete["errore"] = OSError(f"errore numero {i}")
        bot._tg_post(BASE, "getUpdates", {"offset": 0})
        rete["ora"] += 1
    rete["errore"] = OSError("errore numero 1")
    bot._tg_post(BASE, "getUpdates", {"offset": 0})  # taciuto: conta 1 sull'avviso numero 1
    rete["errore"] = OSError("errore nuovo")
    bot._tg_post(BASE, "getUpdates", {"offset": 0})
    chiavi = list(bot._avvisi_rete)
    assert len(chiavi) == bot.AVVISI_RETE_MAX
    assert not any(k.endswith("errore numero 0") for k in chiavi)
    voce1 = [v for k, v in bot._avvisi_rete.items() if k.endswith("errore numero 1")]
    assert voce1 and voce1[0][1] == 1


def test_al_tetto_si_toglie_prima_uno_scaduto_senza_taciuti(rete, caplog):
    """Bot su 28c7129e (#478) V-2: al tetto si toglie prima un avviso con l'intervallo scaduto
    e senza taciuti (non tace più niente e non ha conteggi), anche se ce n'è uno più vecchio."""
    for i in range(bot.AVVISI_RETE_MAX):
        rete["errore"] = OSError(f"errore numero {i}")
        bot._tg_post(BASE, "getUpdates", {"offset": 0})
        rete["ora"] += 1
    for i in range(bot.AVVISI_RETE_MAX):
        if i != 7:  # tutti tranne il 7 hanno un avviso taciuto
            rete["errore"] = OSError(f"errore numero {i}")
            bot._tg_post(BASE, "getUpdates", {"offset": 0})
    rete["ora"] = 1000.0 + 7 + bot.AVVISO_RETE_INTERVALLO_S  # scaduti da 0 a 7, solo il 7 è senza taciuti
    rete["errore"] = OSError("errore nuovo")
    bot._tg_post(BASE, "getUpdates", {"offset": 0})
    chiavi = list(bot._avvisi_rete)
    assert not any(k.endswith("errore numero 7") for k in chiavi), chiavi
    voce0 = [v for k, v in bot._avvisi_rete.items() if k.endswith("errore numero 0")]
    assert voce0 and voce0[0][1] == 1  # il più vecchio tiene il suo conteggio
    assert bot._avvisi_rete_persi == [1]  # il 7: un tentativo, scritto, nessun taciuto


def test_al_tetto_due_errori_nuovi_alternati_si_scrivono_una_volta(rete, caplog):
    """Verifica esterna #479 V-1 (su 703db7fe): con 50 avvisi tutti ripetuti, due errori nuovi
    che si alternano 100 volte si scrivevano 200 volte. Ora si toglie il più vecchio in assoluto
    e i suoi tentativi vanno nel totale: A e B si scrivono una volta e il totale resta esatto."""
    for i in range(bot.AVVISI_RETE_MAX):
        rete["errore"] = OSError(f"errore numero {i}")
        bot._tg_post(BASE, "getUpdates", {"offset": 0})
        rete["ora"] += 1
    for i in range(bot.AVVISI_RETE_MAX):
        rete["errore"] = OSError(f"errore numero {i}")
        bot._tg_post(BASE, "getUpdates", {"offset": 0})
    prima = len(_avvisi(caplog))
    for _ in range(100):
        for nome in ("A", "B"):
            rete["errore"] = OSError(f"errore nuovo {nome}")
            bot._tg_post(BASE, "getUpdates", {"offset": 0})
    nuovi = _avvisi(caplog)[prima:]
    assert len(nuovi) == 2, nuovi
    assert len(bot._avvisi_rete) == bot.AVVISI_RETE_MAX
    bot._rete_tornata()
    tornata = [m for m in _avvisi(caplog) if "raggiungibile" in m]
    assert len(tornata) == 1 and "almeno 300)" in tornata[0], tornata  # 50 + 50 + 200
    assert bot._avvisi_rete == {} and bot._avvisi_rete_persi == [0]

# ── Firme a voce (R8, roadmap «Firme a voce»; design_cancello.md §4g) ──
# Coda delle firme VERA (MemoryStore su file temporaneo), kernel finto che mette in attesa
# le azioni come fa il cancello (accoda_approvazione + evento tool_res «in_attesa»).

import json as _json

from modules.gate.gate import FIRMABILI_A_VOCE, firmabile_a_voce
from modules.memory.store import MemoryStore

AVVISO = _json.dumps({"testo": "Il lead Rossi ha risposto alla mail"})


class KernelFirma:
    def __init__(self, memory, chiamate=None):
        self.memory, self.chiamate = memory, list(chiamate or [("avvisa_operatore", AVVISO)])
        self.turni, self.firmate = [], []

    def run_turn(self, testo, **kw):
        self.turni.append(testo)
        for tool, args in self.chiamate:
            esito, aid = self.memory.accoda_approvazione(tool, args)
            assert esito == "nuova"
            yield {"type": "tool_res", "cancello": "in_attesa", "nome": tool,
                   "output": f"Azione in attesa di approvazione umana (ID: {aid})."}
        yield {"type": "final", "content": "Ti ho chiesto la firma."}

    def applica_firma(self, aid):
        self.firmate.append(aid)
        row = self.memory.get_approval(aid)
        return {"tool": row["tool_name"], "eseguita": row["stato"] == "approved",
                "stato": "finita", "esito": "[OK] fatto", "output": ""}


@pytest.fixture
def fv(tg, monkeypatch, tmp_path):
    monkeypatch.setattr(bot, "FIRME_VOCE", bot._FirmeVoce())
    tg["memory"] = MemoryStore(tmp_path / "firme.db")
    return tg


def _voc(da=CHAT, chat=CHAT, **msg_extra):
    voce = {"file_id": "F1", "duration": 3, "mime_type": "audio/ogg"}
    return {"update_id": 1, "message": {"chat": {"id": chat}, "from": {"id": da},
                                        "voice": voce, **msg_extra}}


def _dici(fv, k, frase, **kw):
    fv["trascrizione"] = frase
    fv["testi"].clear()
    bot._handle_update(BASE, _voc(**kw), kw.pop("allowed", {CHAT}), k)


def _stato(fv, aid):
    return fv["memory"].get_approval(aid)["stato"]


def _apri(fv, k):
    _dici(fv, k, "leggi la mail e avvisami")
    [p] = fv["memory"].get_pending_approvals()
    return p["id"]


def test_procedi_a_voce_firma_l_azione_riletta(fv):
    k = KernelFirma(fv["memory"])
    aid = _apri(fv, k)
    rilettura = fv["testi"][-1]
    assert rilettura.startswith(f"🎙 Firma a voce per la richiesta {aid}")
    assert rilettura.endswith("Il lead Rossi ha risposto alla mail")
    # la voce dice TUTTA la rilettura, scritta dal codice (non tagliata, testo per ultimo)
    assert fv["sintesi"][-1] == bot._RILETTURA_FRASE + "Il lead Rossi ha risposto alla mail"
    assert _stato(fv, aid) == "pending" and k.firmate == []
    _dici(fv, k, " Procedi. ")
    assert k.firmate == [aid] and _stato(fv, aid) == "approved"
    assert fv["memory"].get_approval(aid)["telegram_user_id"] == CHAT
    assert fv["testi"][-1].startswith("Ho capito: «Procedi.»\n\n✅ Approvata ed eseguita")
    assert k.turni == ["leggi la mail e avvisami"]   # «Procedi» non va al modello
    k.chiamate = []
    _dici(fv, k, "procedi")      # una volta sola: senza richieste in attesa è una frase normale
    assert k.firmate == [aid] and k.turni[-1] == "procedi"


def test_annulla_a_voce_rifiuta(fv):
    k = KernelFirma(fv["memory"])
    aid = _apri(fv, k)
    _dici(fv, k, "Annulla!")
    assert _stato(fv, aid) == "rejected" and k.firmate == [aid]
    assert "❌ Rifiutata" in fv["testi"][-1]


def test_un_altro_mittente_non_firma_e_non_chiude_la_firma(fv):
    """Secondo passaggio di M1 sulla #489: un altro membro della chat non firma e nemmeno
    chiude la firma a voce di chi l'ha chiesta (niente blocco della firma da parte sua)."""
    k = KernelFirma(fv["memory"])
    aid = _apri(fv, k)
    _dici(fv, k, "procedi", da=777, allowed={CHAT, 777})
    assert _stato(fv, aid) == "pending" and k.firmate == []
    assert bot._COMANDO_SOLO_TUO in fv["testi"][-1]
    k.chiamate = []
    bot._handle_update(BASE, {"update_id": 2, "message": {"chat": {"id": CHAT},
                       "from": {"id": 777}, "text": "ciao a tutti"}}, {CHAT, 777}, k)
    _dici(fv, k, "procedi")   # la firma resta aperta per il mittente giusto
    assert k.firmate == [aid] and _stato(fv, aid) == "approved"


def test_vocale_inoltrato_non_firma(fv):
    k = KernelFirma(fv["memory"])
    aid = _apri(fv, k)
    _dici(fv, k, "procedi", forward_date=1)
    assert _stato(fv, aid) == "pending" and k.firmate == []


def test_firma_a_voce_scaduta(fv, monkeypatch):
    k = KernelFirma(fv["memory"])
    aid = _apri(fv, k)
    adesso = bot.time.monotonic()
    monkeypatch.setattr(bot.time, "monotonic", lambda: adesso + bot.FIRMA_VOCE_S + 1)
    _dici(fv, k, "procedi")
    assert _stato(fv, aid) == "pending" and "scaduta" in fv["testi"][-1]


def test_un_messaggio_scritto_chiude_la_firma_a_voce(fv):
    k = KernelFirma(fv["memory"])
    aid = _apri(fv, k)
    k.chiamate = []
    bot._handle_update(BASE, {"update_id": 2, "message": {"chat": {"id": CHAT},
                       "from": {"id": CHAT}, "text": "ciao"}}, {CHAT}, k)
    _dici(fv, k, "procedi")
    assert _stato(fv, aid) == "pending" and k.firmate == []
    assert "Nessuna firma a voce aperta" in fv["testi"][-1]


def test_un_altra_frase_chiude_la_firma_e_va_al_turno(fv):
    k = KernelFirma(fv["memory"])
    aid = _apri(fv, k)
    k.chiamate = []
    _dici(fv, k, "procedi pure")
    assert k.turni[-1] == "procedi pure" and _stato(fv, aid) == "pending"
    _dici(fv, k, "procedi")
    assert k.firmate == [] and "Nessuna firma a voce aperta" in fv["testi"][-1]


def test_procedi_senza_richieste_in_attesa_e_una_frase_normale(fv):
    k = KernelFirma(fv["memory"], chiamate=[])
    _dici(fv, k, "Procedi.")
    assert k.turni == ["Procedi."]


@pytest.mark.parametrize("tool,args", [
    ("write_file", _json.dumps({"relative_path": "note/a.json", "content": "{}"})),
    ("richiedi_sviluppo", _json.dumps({"titolo": "t", "descrizione": "d"})),
    ("in_sottofondo", _json.dumps({"compito": "studia"})),
    ("crm_modifica", _json.dumps({"azione": "nuovo_cliente"})),
])
def test_azioni_fuori_lista_bianca_solo_bottoni(fv, tool, args):
    k = KernelFirma(fv["memory"], chiamate=[(tool, args)])
    _dici(fv, k, "fallo")
    [p] = fv["memory"].get_pending_approvals()
    assert fv["testi"][-1].startswith(bot._SOLO_BOTTONI)
    _dici(fv, k, "procedi")
    assert _stato(fv, p["id"]) == "pending" and k.firmate == []


def test_due_richieste_nello_stesso_turno_solo_bottoni(fv):
    k = KernelFirma(fv["memory"], chiamate=[
        ("avvisa_operatore", AVVISO), ("avvisa_operatore", _json.dumps({"testo": "altro"}))])
    _dici(fv, k, "avvisami due volte")
    assert fv["testi"][-1] == f"{bot._SOLO_BOTTONI} (più azioni in attesa di firma in questo turno)."
    _dici(fv, k, "procedi")
    assert k.firmate == [] and len(fv["memory"].get_pending_approvals()) == 2


@pytest.mark.parametrize("testo", ["guarda https://esempio.it", "vai su www.esempio.it",
                                   "riga uno\nriga due", "a\u200bb", "x" * 201, "   ",
                                   # la voce non lo direbbe tutto o uguale: 4 frasi, grassetto
                                   "Uno. Due. Tre. Quattro.", "**urgente** chiamami"])
def test_testo_non_rileggibile_solo_bottoni(fv, testo):
    k = KernelFirma(fv["memory"], chiamate=[("avvisa_operatore", _json.dumps({"testo": testo}))])
    _dici(fv, k, "avvisami")
    assert fv["testi"][-1].startswith(bot._SOLO_BOTTONI) and fv["sintesi"] == ["Ti ho chiesto la firma."]


def test_argomenti_in_piu_solo_bottoni():
    assert bot.testo_avviso_dicibile(_json.dumps({"testo": "ok", "altro": 1})) is None
    assert bot.testo_avviso_dicibile(_json.dumps({"testo": "ok"})) == "ok"
    assert bot.testo_avviso_dicibile("{rotto") is None


def test_richiesta_cambiata_dopo_la_rilettura_non_si_firma(fv, monkeypatch):
    k = KernelFirma(fv["memory"])
    aid = _apri(fv, k)
    vera = bot.FIRME_VOCE.prendi(f"tg:{CHAT}")
    bot.FIRME_VOCE.metti(f"tg:{CHAT}", aid, "0" * 64, vera[2])   # impronta diversa
    _dici(fv, k, "procedi")
    assert _stato(fv, aid) == "pending" and "non è più quella riletta" in fv["testi"][-1]


def test_richiesta_vecchia_citata_nell_output_non_si_offre(fv):
    """Un'uscita «in attesa» che nomina una richiesta già in coda prima del turno (per
    esempio testo di terzi che la imita) non apre la firma a voce: serve una richiesta NUOVA."""
    mem = fv["memory"]
    _, vecchia = mem.accoda_approvazione("avvisa_operatore", AVVISO)

    class Finto(KernelFirma):
        def run_turn(self, testo, **kw):
            self.turni.append(testo)
            yield {"type": "tool_res", "cancello": "in_attesa", "nome": "avvisa_operatore",
                   "output": f"Azione in attesa di approvazione umana (ID: {vecchia})."}
            yield {"type": "final", "content": "ok"}
    k = Finto(mem)
    _dici(fv, k, "avvisami")
    assert fv["testi"][-1].startswith(bot._SOLO_BOTTONI)
    _dici(fv, k, "procedi")
    assert _stato(fv, vecchia) == "pending" and k.firmate == []


def test_rilettura_non_inviata_niente_firma_a_voce(fv, monkeypatch):
    k = KernelFirma(fv["memory"])
    vero = bot._tg_post

    def tg_post(base_url, method, payload=None, timeout=70):
        if method == "sendMessage" and payload["text"].startswith("🎙"):
            return None
        return vero(base_url, method, payload, timeout)
    monkeypatch.setattr(bot, "_tg_post", tg_post)
    aid = _apri(fv, k)
    _dici(fv, k, "procedi")
    assert _stato(fv, aid) == "pending" and k.firmate == []


@pytest.mark.parametrize("frase,atteso", [("Procedi", "ok"), (" procedi. ", "ok"),
                                          ("PROCEDI!", "ok"), ("Annulla.", "no"),
                                          ("annulla…", "no"), ("procedi pure", None),
                                          ("annulla richiesta 3", None), ("sì", None),
                                          ("forte procedi", None), ("", None), (None, None)])
def test_parola_di_firma(frase, atteso):
    assert bot.parola_di_firma(frase) == atteso


def test_lista_bianca_del_cancello():
    """Una voce nuova nella lista bianca la decide l'operatore: questo test lo ricorda."""
    assert FIRMABILI_A_VOCE == frozenset({"avvisa_operatore"})
    assert firmabile_a_voce("avvisa_operatore", AVVISO)
    for tool in ("write_file", "crm_modifica", "manutenzione", "richiedi_sviluppo",
                 "in_sottofondo", "browser_scrape", "run_command", "send_email"):
        assert not firmabile_a_voce(tool, "{}")
    assert not firmabile_a_voce("avvisa_operatore", "{rotto")


@pytest.mark.parametrize("upd", [
    {"update_id": 3, "message": {"chat": {"id": CHAT}, "from": {"id": CHAT}, "photo": [{}]}},
    {"update_id": 3, "edited_message": {"chat": {"id": CHAT}, "from": {"id": CHAT},
                                        "voice": {"file_id": "F1", "duration": 3}}},
])
def test_foto_o_vocale_modificato_chiudono_la_firma_a_voce(fv, upd):
    """R-995-1: «qualunque altro messaggio chiude la firma a voce» vale anche senza testo."""
    k = KernelFirma(fv["memory"])
    aid = _apri(fv, k)
    bot._handle_update(BASE, upd, {CHAT}, k)
    _dici(fv, k, "procedi")
    assert _stato(fv, aid) == "pending" and "Nessuna firma a voce aperta" in fv["testi"][-1]


def test_vocale_non_trascritto_chiude_la_firma_a_voce(fv):
    k = KernelFirma(fv["memory"])
    aid = _apri(fv, k)
    _dici(fv, k, RuntimeError("Groq giù"))
    _dici(fv, k, "procedi")
    assert _stato(fv, aid) == "pending" and "Nessuna firma a voce aperta" in fv["testi"][-1]


def test_annulla_a_voce_con_firme_in_coda_chiude_la_domanda_di_conferma(fv):
    """V-1 bot #489: con una richiesta in coda e nessuna firma a voce aperta, «Annulla» ha la
    risposta fissa ma deve far cadere la domanda «sì» dell'annullo/merge a voce (decisione del
    29/11: vale solo il turno successivo), così un «sì» dopo non conferma più niente."""
    from modules.sviluppo import cassetta
    canale = f"tg:{CHAT}"
    fv["memory"].accoda_approvazione("avvisa_operatore", AVVISO)   # richiesta in coda
    cassetta.CONFERME.metti(canale, 12, mittente=CHAT)              # «annulla richiesta 12»?
    try:
        k = KernelFirma(fv["memory"], chiamate=[])
        _dici(fv, k, "Annulla.")
        assert "Nessuna firma a voce aperta" in fv["testi"][-1]
        assert not cassetta.CONFERME.in_attesa(canale)
    finally:
        cassetta.CONFERME.togli(canale)


def test_esito_illeggibile_dopo_la_firma_non_va_al_modello(fv):
    """V-1 bot #489 su d87f285c: se dopo resolve_approval qualcosa va in errore, il «Procedi»
    non va al turno del modello: risposta di ripiego, firma registrata una volta sola."""
    k = KernelFirma(fv["memory"])
    aid = _apri(fv, k)

    def rotta(a):
        k.firmate.append(a)
        raise RuntimeError("esito rotto")
    k.applica_firma = rotta
    _dici(fv, k, "procedi")
    assert k.firmate == [aid] and _stato(fv, aid) == "approved"
    assert k.turni == ["leggi la mail e avvisami"]
    assert "Firma a voce registrata" in fv["testi"][-1] and "controlla" in fv["testi"][-1]


def test_procedi_senza_firma_ne_richieste_lascia_la_domanda_a_conferma_annullo(fv, monkeypatch):
    """Secondo passaggio di M1 sulla #489: senza firma a voce né richieste in coda il «Procedi»
    è una frase normale e qui la domanda «sì» non si tocca (la consuma conferma_annullo)."""
    from modules.sviluppo import cassetta
    canale = f"tg:{CHAT}"
    k = KernelFirma(fv["memory"], chiamate=[])
    visti = []
    vero = cassetta.conferma_annullo

    def spia(testo, root, can, **kw):
        visti.append(cassetta.CONFERME.in_attesa(can))
        return vero(testo, root, can, **kw)
    cassetta.CONFERME.metti(canale, 12, mittente=CHAT)
    monkeypatch.setattr(cassetta, "conferma_annullo", spia)
    try:
        _dici(fv, k, "procedi")
        assert visti == [True] and not cassetta.CONFERME.in_attesa(canale)
        assert k.turni == ["procedi"]
    finally:
        cassetta.CONFERME.togli(canale)


@pytest.mark.parametrize("testo", ["scrivi a rossi@esempio.it", "vedi esempio.it/offerta",
                                   "Il lead Rоssi ha risposto",   # «о» cirillica
                                   "Dott.Rossi ha chiamato", "scrivi a @rossi",
                                   # R-998-2: dominio accentato e omoglifi «latini»
                                   "vai su caffè.it/offerta", "sito perché.com", "Il lead Rossı",
                                   "ɑvvisa Rossi", "Ｒossi ha chiamato", "Rossi\u0363 ok"])
def test_domini_email_e_altri_alfabeti_solo_bottoni(testo):
    assert bot.testo_avviso_dicibile(_json.dumps({"testo": testo})) is None


@pytest.mark.parametrize("testo", ["Il lead Rossi è pronto: richiamalo alle 10.30 «domani».",
                                   "Perché sì — costo 20 €", "S.p.A. al 20%",
                                   "L’offerta “nuova” scade venerdì", "Aspetta… arrivo"])
def test_testo_italiano_normale_resta_rileggibile(testo):
    assert bot.testo_avviso_dicibile(_json.dumps({"testo": testo})) == testo


@pytest.mark.parametrize("upd", [
    {"update_id": 4, "message": {"chat": {"id": CHAT}, "from": {"id": 777}, "photo": [{}]}},
    {"update_id": 4, "message": {"chat": {"id": CHAT}, "from": {"id": 777},
                                 "voice": {"file_id": "F1", "duration": 3}}},
])
def test_foto_o_vocale_non_capito_di_un_altro_membro_non_chiudono_la_firma(fv, upd):
    """R-998-1: anche nei rami «niente testo» e «vocale non trascritto» la firma a voce la
    chiude solo un messaggio di chi l'ha chiesta."""
    k = KernelFirma(fv["memory"])
    aid = _apri(fv, k)
    fv["trascrizione"] = RuntimeError("Groq giù")
    bot._handle_update(BASE, upd, {CHAT, 777}, k)
    _dici(fv, k, "procedi")
    assert k.firmate == [aid] and _stato(fv, aid) == "approved"


# ── Riserve basse dopo la #495 (secondo passaggio di M1, bot su 8161a4cd, verifica esterna) ──

def test_inoltro_dell_operatore_non_chiude_la_firma(fv):
    """Secondo passaggio di M1 sulla #495: un vocale o un testo inoltrati dall'operatore stesso
    non chiudono la sua firma a voce, che resta aperta e si firma dopo."""
    k = KernelFirma(fv["memory"])
    aid = _apri(fv, k)
    k.chiamate = []
    _dici(fv, k, "procedi", forward_date=1)
    assert bot._COMANDO_SOLO_TUO in fv["testi"][-1] and _stato(fv, aid) == "pending"
    bot._handle_update(BASE, {"update_id": 2, "message": {"chat": {"id": CHAT},
                       "from": {"id": CHAT}, "forward_date": 1, "text": "inoltrato"}}, {CHAT}, k)
    _dici(fv, k, "procedi")
    assert k.firmate == [aid] and _stato(fv, aid) == "approved"


def test_la_firma_di_un_altro_membro_non_si_sovrascrive(fv):
    """Bot #495 su 8161a4cd V-2: il turno a voce di B non sovrascrive la firma aperta da A."""
    k = KernelFirma(fv["memory"])
    aid_a = _apri(fv, k)
    k.chiamate = [("avvisa_operatore", _json.dumps({"testo": "Avviso di B"}))]
    _dici(fv, k, "avvisami anche tu", da=777, allowed={CHAT, 777})
    assert "firma a voce aperta di un altro membro" in fv["testi"][-1]
    k.chiamate = []
    _dici(fv, k, "procedi")
    assert k.firmate == [aid_a] and _stato(fv, aid_a) == "approved"


def test_ripiego_dice_non_registrata_se_la_firma_non_e_risolta(fv, monkeypatch):
    """Cosmetica #999/#1000 e verifica esterna #495 V-4: se resolve_approval non risolve e
    l'esito si rompe, il ripiego dice «NON registrata»."""
    k = KernelFirma(fv["memory"])
    aid = _apri(fv, k)
    monkeypatch.setattr(fv["memory"], "resolve_approval",
                        lambda *a, **kw: (False, "già risolta"))
    monkeypatch.setattr(bot, "componi_esito_firma",
                        lambda *a, **kw: (_ for _ in ()).throw(RuntimeError("rotto")))
    _dici(fv, k, "procedi")
    assert "NON registrata" in fv["testi"][-1] and k.firmate == []
    assert _stato(fv, aid) == "pending"


@pytest.mark.parametrize("testo", ["3×2 offerte", "metà ÷ due", "Ðaniel ok", "Øre", "Straße",
                                   "server 127.0.0.1 giù", "vai su esempio_.it"])
def test_segni_e_lettere_fuori_lista_e_indirizzi_ip_solo_bottoni(testo):
    assert bot.testo_avviso_dicibile(_json.dumps({"testo": testo})) is None


@pytest.mark.parametrize("testo", ["Ciao Niccolò, ci vediamo alle 10.30", "Çà va, señor",
                                   "Versione 2.0 pronta"])
def test_accenti_occidentali_e_numeri_restano_rileggibili(testo):
    assert bot.testo_avviso_dicibile(_json.dumps({"testo": testo})) == testo


@pytest.mark.parametrize("upd", [
    {"update_id": 5, "message": {"chat": {"id": CHAT}, "from": {"id": CHAT}, "forward_date": 1,
                                 "photo": [{}]}},
    {"update_id": 5, "message": {"chat": {"id": CHAT}, "from": {"id": CHAT}, "forward_date": 1,
                                 "voice": {"file_id": "F1", "duration": 3}}},
])
def test_inoltro_dell_operatore_senza_testo_o_non_capito_non_chiude_la_firma(fv, upd):
    """R-1001-1: anche una foto inoltrata o un vocale inoltrato non trascritto lasciano aperta
    la firma a voce dell'operatore."""
    k = KernelFirma(fv["memory"])
    aid = _apri(fv, k)
    fv["trascrizione"] = RuntimeError("Groq giù")
    bot._handle_update(BASE, upd, {CHAT}, k)
    _dici(fv, k, "procedi")
    assert k.firmate == [aid] and _stato(fv, aid) == "approved"


def test_firma_scaduta_di_un_altro_membro_non_blocca_la_nuova(fv, monkeypatch):
    """R-1001-1: la firma a voce di B, scaduta, non impedisce ad A di aprire la sua."""
    k = KernelFirma(fv["memory"])
    bot.FIRME_VOCE.metti(f"tg:{CHAT}", "0" * 36, "0" * 64, 777)
    adesso = bot.time.monotonic()
    monkeypatch.setattr(bot.time, "monotonic", lambda: adesso + bot.FIRMA_VOCE_S + 1)
    _dici(fv, k, "leggi la mail e avvisami")
    assert fv["testi"][-1].startswith("🎙 Firma a voce per la richiesta")


# ── Riserve basse della #497 (bot, verifica esterna, revisore) ──

@pytest.mark.parametrize("testo", ["apri localhost:8080 ora", "il server ::1 non va",
                                   "host fe80::1 giù", "rete 2001:db8:0:1 ok",
                                   "IP 127. 0. 0. 1 giù", "IP 127.0.1 giù",
                                   "budget 1.000.000 ok"])
def test_r497_host_porta_ipv6_e_ip_con_spazi_o_a_tre_numeri_solo_bottoni(testo):
    assert bot.testo_avviso_dicibile(_json.dumps({"testo": testo})) is None


@pytest.mark.parametrize("testo", ["Ci vediamo alle 10:30", "nota: domani", "costa 1.000 euro",
                                   "Versione 2.0 pronta"])
def test_r497_orari_due_punti_e_migliaia_restano_rileggibili(testo):
    assert bot.testo_avviso_dicibile(_json.dumps({"testo": testo})) == testo


@pytest.mark.parametrize("upd", [
    {"update_id": 6, "message": {"chat": {"id": CHAT}, "from": {"id": CHAT}, "photo": [{}]}},
    {"update_id": 6, "message": {"chat": {"id": CHAT}, "from": {"id": CHAT}, "forward_date": 1,
                                 "photo": [{}]}},
    {"update_id": 6, "message": {"chat": {"id": CHAT}, "from": {"id": CHAT}, "forward_date": 1,
                                 "voice": {"file_id": "F1", "duration": 3}}},
    {"update_id": 6, "message": {"chat": {"id": CHAT}, "from": {"id": CHAT},
                                 "voice": {"file_id": "F1", "duration": 3}}},
])
def test_r497_foto_o_vocale_non_capito_fanno_cadere_la_domanda_si(fv, upd):
    """Riserve della #497: come un messaggio scritto, anche una foto o un vocale non capito
    (dell'operatore o inoltrato) fanno cadere la domanda «sì» dell'annullo/merge a voce."""
    from modules.sviluppo import cassetta
    canale = f"tg:{CHAT}"
    cassetta.CONFERME.metti(canale, 12, mittente=CHAT)
    try:
        fv["trascrizione"] = RuntimeError("Groq giù")
        bot._handle_update(BASE, upd, {CHAT}, KernelFirma(fv["memory"]))
        assert not cassetta.CONFERME.in_attesa(canale)
    finally:
        cassetta.CONFERME.togli(canale)


def test_r497_messaggio_modificato_senza_testo_non_tocca_la_domanda_si(fv):
    """Un vecchio messaggio modificato non è un turno nuovo: la domanda resta."""
    from modules.sviluppo import cassetta
    canale = f"tg:{CHAT}"
    cassetta.CONFERME.metti(canale, 12, mittente=CHAT)
    try:
        upd = {"update_id": 7, "edited_message": {"chat": {"id": CHAT}, "from": {"id": CHAT},
                                                  "photo": [{}]}}
        bot._handle_update(BASE, upd, {CHAT}, KernelFirma(fv["memory"]))
        assert cassetta.CONFERME.in_attesa(canale)
    finally:
        cassetta.CONFERME.togli(canale)


@pytest.mark.parametrize("testo,atteso", [("/coda", "coda"), ("  /CODA  ", "coda"),
                                          ("/ferma", "ferma")])
def test_coda_e_ferma_dall_operatore(tg, monkeypatch, testo, atteso):
    """Coda dei compiti (M1, 18-12): /coda mostra la coda, /ferma ferma il compito in corso e
    svuota la coda; risponde il codice, nessun turno del modello."""
    from modules import sottofondo
    from modules.gabbia import lavoro
    monkeypatch.setattr(lavoro, "ferma", lambda root: (True, ""))   # mai la cartella vera (R-1111G-2)
    chiamate = []
    monkeypatch.setattr(sottofondo, "elenco_coda", lambda root, titoli=True: chiamate.append(
        ("coda", root)) or ("ELENCO CODA" if titoli else "SENZA TITOLI"))
    monkeypatch.setattr(sottofondo, "ferma", lambda root, avvisa=None: chiamate.append(
        ("ferma", root)) or (avvisa("x", root) is None and (True, "FERMATO")))
    k = Kernel("ok")
    msg = {"chat": {"id": CHAT, "type": "private"}, "text": testo, "from": {"id": CHAT}}
    bot._handle_update(BASE, {"update_id": 11, "message": msg}, {CHAT}, k)
    assert [c[0] for c in chiamate] == [atteso] and k.turni == []
    assert tg["testi"] == ["ELENCO CODA" if atteso == "coda" else "FERMATO"]


@pytest.mark.parametrize("chiave_upd,extra", [
    ("message", {"from": {"id": 777}}),
    ("message", {"from": {"id": CHAT}, "forward_origin": {"type": "user"}}),
    ("message", {}),
    ("edited_message", {"from": {"id": CHAT}})])
def test_ferma_non_dall_operatore_negato(tg, monkeypatch, chiave_upd, extra):
    from modules import sottofondo
    chiamate = []
    monkeypatch.setattr(sottofondo, "ferma",
                        lambda root, avvisa=None: chiamate.append(root) or (True, "X"))
    k = Kernel("ok")
    msg = {"chat": {"id": CHAT}, "text": "/ferma", **extra}
    bot._handle_update(BASE, {"update_id": 12, chiave_upd: msg}, {CHAT}, k)
    assert chiamate == [] and k.turni == [] and tg["testi"] == [bot._COMANDO_SOLO_TUO]


@pytest.mark.parametrize("testo", ["/ferma tutto adesso", "/coda@AltroBot", "fermati"])
def test_coda_solo_comando_nudo(testo, monkeypatch):
    monkeypatch.setattr(bot, "_BOT_USERNAME", "GasBot")
    assert bot.comando_coda(testo) is None
    assert bot.comando_coda("/ferma@GasBot") == "ferma" and bot.comando_coda(None) is None
    assert bot.comando_coda("/ferma!") == bot.comando_coda("/Ferma ...") == "ferma" and bot.comando_coda("/fermare") is None


@pytest.mark.parametrize("tipo", ["group", "supergroup", "channel", None])
def test_coda_in_un_gruppo_senza_titoli(tg, monkeypatch, tipo):
    """Secondo passaggio di M1 sulla #513: in un gruppo /coda dà solo i numeri (i titoli dei
    compiti li vedrebbero tutti i membri)."""
    from modules import sottofondo
    monkeypatch.setattr(sottofondo, "elenco_coda",
                        lambda root, titoli=True: "TITOLI" if titoli else "SOLO NUMERI")
    k = Kernel("ok")
    chat = {"id": CHAT} if tipo is None else {"id": CHAT, "type": tipo}  # None: bot #514 V-3
    msg = {"chat": chat, "text": "/coda", "from": {"id": CHAT}}
    bot._handle_update(BASE, {"update_id": 13, "message": msg}, {CHAT}, k)
    assert tg["testi"] == ["SOLO NUMERI"] and k.turni == []



# Decisione 15 di M1 (18-12): /togli <numero>, solo dall'operatore
@pytest.mark.parametrize("testo,atteso", [("/togli 2", ("togli", 2)), ("  /TOGLI 12 ", ("togli", 12)),
                                          ("/togli", ("togli", None)), ("/togli zero", ("togli", None)),
                                          ("/togli 0", ("togli", None)), ("/togli 100", ("togli", None)),
                                          ("/togli@GasBot 1", ("togli", 1)),
                                          ("/togli 1 2", ("togli", None)),  # R-1044-5
                                          ("/togli 2 e 3", ("togli", None))])
def test_comando_togli(monkeypatch, testo, atteso):
    monkeypatch.setattr(bot, "_BOT_USERNAME", "GasBot")
    assert bot.comando_togli(testo) == atteso


@pytest.mark.parametrize("testo", ["/togli@AltroBot 1", "togli 1", "/toglimi 1"])
def test_comando_togli_non_e_togli(monkeypatch, testo):
    monkeypatch.setattr(bot, "_BOT_USERNAME", "GasBot")
    assert bot.comando_togli(testo) is None


@pytest.mark.parametrize("tipo,titoli", [("private", True), ("group", False), (None, False)])
def test_togli_dall_operatore(tg, monkeypatch, tipo, titoli):
    from modules import sottofondo
    chiamate = []
    monkeypatch.setattr(sottofondo, "togli", lambda root, numero, titoli=True: chiamate.append(
        (numero, titoli)) or "TOLTO")
    k = Kernel("ok")
    chat = {"id": CHAT} if tipo is None else {"id": CHAT, "type": tipo}
    msg = {"chat": chat, "text": "/togli 3", "from": {"id": CHAT}}
    bot._handle_update(BASE, {"update_id": 21, "message": msg}, {CHAT}, k)
    assert chiamate == [(3, titoli)] and k.turni == [] and tg["testi"] == ["TOLTO"]


@pytest.mark.parametrize("chiave_upd,extra", [
    ("message", {"from": {"id": 777}}),
    ("message", {"from": {"id": CHAT}, "forward_origin": {"type": "user"}}),
    ("edited_message", {"from": {"id": CHAT}})])
def test_togli_non_dall_operatore_negato(tg, monkeypatch, chiave_upd, extra):
    from modules import sottofondo
    chiamate = []
    monkeypatch.setattr(sottofondo, "togli",
                        lambda root, numero, titoli=True: chiamate.append(numero) or "X")
    k = Kernel("ok")
    msg = {"chat": {"id": CHAT}, "text": "/togli 1", **extra}
    bot._handle_update(BASE, {"update_id": 22, chiave_upd: msg}, {CHAT}, k)
    assert chiamate == [] and k.turni == [] and tg["testi"] == [bot._COMANDO_SOLO_TUO]
