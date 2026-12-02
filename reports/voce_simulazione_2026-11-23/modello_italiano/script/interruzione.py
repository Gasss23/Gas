"""Interruzione mentre Gas parla, col modello ehi_jarvis_it (R-854-3) e, per confronto,
hey_jarvis senza filtro della voce. Rilevatore VERO di clients/voice/ascolto.py (copia del
repo), regola VERA dell'interruzione (Ascolto._ascolta_mentre_suona: `blocchi` di fila sopra
`soglia`).

La voce di Gas esce dalle casse: voci piper it_IT (riccardo, paola: neurali, al posto di
ElevenLabs) ed espeak it+m1 (quella della simulazione del 23/11), filtro delle casse di un
portatile (180-7000 Hz), riverbero della stanza, al microfono a 0 dB (alta, come l'operatore
vicino) o -6 dB rispetto all'operatore vicino. L'operatore è espeak it+m3 (voce mai usata
nell'addestramento), 85% «ehi jarvis», 15% «hey jarvis», vicino / -6 / -12 dB.

  python interruzione.py genera <cartella_piper> <uscita>
      uscita/flussi/gas_<voce>_<livello>.npy  — solo Gas che parla (20 minuti a flusso)
      uscita/flussi/sopra_<voce>_<livello>.npy — 60 chiamate dette mentre Gas parla
      e .json con la verità a terra (chiamate, quanta voce di Gas c'è sotto ogni chiamata)
  python interruzione.py genera_quasi <cartella_piper> <uscita>
      uscita/flussi/quasi_<voce>_<livello>.npy — prova dura: Gas che dice solo quasi-omofoni
      («ehi gianni», «hey travis»…; 10 minuti a flusso)
  python interruzione.py frasi <cartella_piper> <repo> <file_json>
      ogni quasi-omofono detto da Gas, da solo: quante volte supera la soglia per 1/2/3 blocchi
  python interruzione.py tracce <repo> <uscita> <modello> [flusso...]
      punteggio di ogni blocco da 80 ms col rilevatore vero → uscita/tracce/<modello>/<f>.npz
  python interruzione.py griglia <uscita> <file_json>
      prese e auto-interruzioni all'ora per soglia × blocchi, per modello
  python interruzione.py vero <repo> <uscita> <modello> <soglia> <blocchi> [flusso...]
      la stessa misura col rilevatore vero DENTRO Ascolto._ascolta_mentre_suona (controllo
      che la griglia rigiochi il ciclo vero)
"""
from __future__ import annotations

import atexit
import hashlib
import json
import logging
import os
import shutil
import sys
import tempfile
from pathlib import Path

import numpy as np

QUI = Path(__file__).resolve().parent
sys.path.insert(0, str(QUI.parent.parent / "script"))   # lib_sim della simulazione del 23/11
os.environ["GAS_NO_DOTENV"] = "1"
logging.basicConfig(level=logging.ERROR)

import lib_sim as L  # noqa: E402

FREQ = L.FREQ
SB = 1280 / FREQ
MODELLO_IT = "ehi_jarvis_it"
LIVELLI = {"0dB": 0.0, "-6dB": -6.0}
VOCI_GAS = ["piper_riccardo", "piper_paola", "espeak_m1"]
DISTANZE_OP = ["vicino", "-6dB", "-12dB"]
MINUTI_SOLO = 20.0
CHIAMATE_PER_FLUSSO = 60
SOGLIE = [0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9]
BLOCCHI = [1, 2, 3]

# risposte tipiche di Gas (niente «jarvis»: con la parola nel testo l'interruzione è spenta,
# PAROLA_NEL_TESTO) più le frasi della simulazione del 23/11
RISPOSTE = [
    "certo signore, ci penso io", "sono le dieci e un quarto", "ho mandato la mail a marco",
    "domani hai tre appuntamenti, il primo alle nove con il commercialista",
    "il cliente nuovo ha risposto, vuole un preventivo entro venerdì",
    "ho segnato il promemoria per stasera alle otto", "va bene, lo faccio subito",
    "oggi a milano ci sono dodici gradi e cielo coperto, domani pioggia",
    "nella casella ci sono quattro mail nuove, due sono di giulia",
    "il rapporto della notte è pronto, nessun errore", "non ho trovato il file che cerchi",
    "ti ricordo che la bolletta della luce scade lunedì",
    "ho aggiornato la scheda del cliente con il numero di telefono nuovo",
    "la riunione è spostata a giovedì pomeriggio alle tre",
    "ecco il riepilogo: tre lead attivi, uno da richiamare domani mattina",
    "sto cercando, dammi un attimo", "fatto, ho salvato tutto", "vuoi che lo legga ad alta voce",
    "il treno per roma parte alle sette e quaranta dal binario quattro",
    "secondo il calendario sei libero dopo le cinque", "ho chiesto conferma a luca su telegram",
    "il servizio è tornato attivo dopo il riavvio", "ehi, ho trovato quello che cercavi",
    "gervasio ha pagato la fattura di ottobre", "sì, ci sono, dimmi pure",
    "la partita è finita due a uno", "non posso farlo senza la tua firma",
    "ho letto la pagina: parla dei nuovi prezzi dell'abbonamento",
    "il computer del cliente si è bloccato di nuovo, ti mando i dettagli",
    "buona notte, a domani", "il pacco arriva mercoledì tra le dieci e le dodici",
    "giacomo ha chiesto se puoi chiamarlo appena hai un minuto",
    "ho spostato l'appuntamento con harvey alla settimana prossima",
    "la batteria del mac è al venti per cento", "ecco cosa ho trovato sul sito",
]


def _rng(*chiave) -> np.random.Generator:
    return np.random.default_rng(int(hashlib.sha1(repr(chiave).encode()).hexdigest()[:8], 16))


_PIPER: dict = {}


def tts_piper(cartella: str, nome: str, testo: str, velocita: float) -> np.ndarray:
    from piper import PiperVoice
    from piper.config import SynthesisConfig
    from scipy.signal import resample_poly
    chiave = hashlib.sha1(f"piper|{nome}|{testo}|{velocita:.3f}".encode()).hexdigest()[:16]
    p = L.CACHE / f"{chiave}.npy"
    if p.exists():
        return np.load(p)
    if nome not in _PIPER:
        _PIPER[nome] = PiperVoice.load(f"{cartella}/{nome}.onnx")
    v = _PIPER[nome]
    pezzi = [c.audio_int16_array.astype(np.float32)
             for c in v.synthesize(testo, SynthesisConfig(length_scale=velocita))]
    x = np.concatenate(pezzi) if pezzi else np.zeros(1, np.float32)
    sr = v.config.sample_rate
    if sr != FREQ:
        x = resample_poly(x, FREQ // 100, sr // 100).astype(np.float32)
    np.save(p, x)
    return x


# prova dura: Gas che dice i quasi-omofoni della simulazione (quelli senza «jarvis», che
# spegnerebbe l'interruzione) e saluti con un nome, come nelle risposte vere
QUASI_DI_GAS = [q for q in L.QUASI_OMOFONI if "jarvis" not in q] + [
    "ehi marco, ti ho mandato il file", "hey giulia ha risposto", "ehi, ci sei",
    "ehi gianni è arrivato", "hey travis ha scritto in inglese", "ehi, già fatto",
    "service ok", "giàrdino", "ehi giorgio", "hey jarno",
]


def frase_di_gas(cartella: str, voce: str, rng: np.random.Generator,
                 frasi=None) -> np.ndarray:
    testo = str(rng.choice(frasi or (RISPOSTE + L.FRASI_IT + L.FRASI_TV)))
    if voce == "espeak_m1":
        x = L.tts(testo, "it+m1", int(rng.integers(150, 190)), 50)
    else:
        nome = {"piper_riccardo": "it_IT-riccardo-x_low", "piper_paola": "it_IT-paola-medium"}[voce]
        x = tts_piper(cartella, nome, testo, float(rng.uniform(0.9, 1.15)))
    return L.normalizza(x)


def dalle_casse(x: np.ndarray, livello_db: float, seme: int) -> np.ndarray:
    """Casse di un portatile (passa-banda 180-7000 Hz) e stanza (RT60 0,4 s, come «-6dB»)."""
    from scipy.signal import butter, fftconvolve, sosfilt
    sos = butter(4, [180, 7000], btype="bandpass", fs=FREQ, output="sos")
    y = sosfilt(sos, x)
    y = fftconvolve(y, L.rir(0.4, 4.0, seme % 5))[: len(x) + int(0.4 * FREQ)]
    return (L.normalizza(y) * 10 ** (livello_db / 20)).astype(np.float32)


def gas_parla(cartella: str, voce: str, livello: str, secondi: float, rng,
              frasi=None) -> np.ndarray:
    """`secondi` di Gas che parla: frasi con le pause tra una frase e l'altra della
    risposta a pezzi (0,3-0,8 s)."""
    out, n = [], 0
    while n < secondi * FREQ:
        x = dalle_casse(frase_di_gas(cartella, voce, rng, frasi), LIVELLI[livello],
                        int(rng.integers(5)))
        out.append(x)
        out.append(np.zeros(int(rng.uniform(0.3, 0.8) * FREQ), np.float32))
        n += len(x) + len(out[-1])
    return np.concatenate(out)[: int(secondi * FREQ)]


def operatore(rng) -> np.ndarray:
    """Come voce_operatore(valutazione=True) di script/sim_registra.py."""
    testo = "ehi jarvis" if rng.random() < 0.85 else "hey jarvis"
    vel = int(rng.choice([162, 167, 172, 177, 182, 187]))
    pit = int(rng.choice([42, 46, 50, 54, 58]))
    return L.normalizza(L.tts(testo, "it+m3", vel, pit),
                        L.RMS_VICINO * 10 ** (rng.uniform(-2, 2) / 20))


def _scrivi_json(p, dati, indent=0) -> None:
    with open(p, "w", encoding="utf-8") as f:
        json.dump(dati, f, indent=indent, ensure_ascii=False)


def _leggi_json(p) -> dict:
    with open(p, encoding="utf-8") as f:
        return json.load(f)


def _salva(uscita: Path, nome: str, y: np.ndarray, gt: dict) -> None:
    y = y + L.rosa(len(y), L.RMS_STANZA, 99)
    np.save(uscita / f"{nome}.npy", L.a_int16(y))
    gt["durata_s"] = len(y) / FREQ
    _scrivi_json(uscita / f"{nome}.json", gt)
    print(nome, "%.1f min" % (len(y) / FREQ / 60), len(gt.get("chiamate", [])), "chiamate",
          flush=True)


def genera_quasi(cartella: str, uscita: str) -> None:
    """quasi_<voce>_<livello>: 10 minuti di Gas che dice solo QUASI_DI_GAS."""
    d = Path(uscita) / "flussi"
    d.mkdir(parents=True, exist_ok=True)
    for voce in VOCI_GAS:
        for livello in LIVELLI:
            rng = _rng("quasi", voce, livello)
            _salva(d, f"quasi_{voce}_{livello}",
                   gas_parla(cartella, voce, livello, 10 * 60, rng, QUASI_DI_GAS), {})


def genera(cartella: str, uscita: str) -> None:
    d = Path(uscita) / "flussi"
    d.mkdir(parents=True, exist_ok=True)
    for voce in VOCI_GAS:
        for livello in LIVELLI:
            rng = _rng("solo", voce, livello)
            _salva(d, f"gas_{voce}_{livello}", gas_parla(cartella, voce, livello,
                                                          MINUTI_SOLO * 60, rng), {})
            rng = _rng("sopra", voce, livello)
            pezzi, n, chiamate = [], 0, []
            for k in range(CHIAMATE_PER_FLUSSO):
                g = gas_parla(cartella, voce, livello, 8.0, rng)
                dist = DISTANZE_OP[k % len(DISTANZE_OP)]
                x = L.a_distanza(operatore(rng), dist, k)
                o = int(rng.uniform(2, 5) * FREQ)
                fine_dir = len(x) - int(L.DISTANZE[dist][1] * FREQ)
                # quanta voce di Gas c'è sotto la chiamata (blocchi da 20 ms sopra -40 dB)
                sotto = g[o:o + fine_dir]
                e = np.sqrt((sotto[: len(sotto) // 320 * 320].reshape(-1, 320) ** 2).mean(1))
                coperta = float((e > L.RMS_VICINO * 10 ** (-40 / 20)).mean()) if len(e) else 0.0
                g[o:o + len(x)] += x[: len(g) - o]
                chiamate.append({"inizio": (n + o) / FREQ, "fine": (n + o + fine_dir) / FREQ,
                                 "distanza": dist, "coperta": round(coperta, 3)})
                pezzi.append(g)
                n += len(g)
            _salva(d, f"sopra_{voce}_{livello}", np.concatenate(pezzi), {"chiamate": chiamate})


def _ascolto(repo: str):
    if repo not in sys.path:
        sys.path.insert(0, repo)
    from clients.voice import ascolto as a
    return a


_RADICE: dict = {}


def _radice_col_modello(repo: str) -> Path:
    """Una sola radice temporanea per esecuzione, col modello italiano in .gas_voce/modelli
    (cartella 700, file 600, come lo installa installa.sh), tolta all'uscita."""
    if "p" not in _RADICE:
        radice = Path(tempfile.mkdtemp(prefix="gas_interruzione_"))
        atexit.register(shutil.rmtree, radice, True)
        m = radice / ".gas_voce" / "modelli"
        m.mkdir(parents=True)
        os.chmod(radice / ".gas_voce", 0o700)
        os.chmod(m, 0o700)
        f = m / f"{MODELLO_IT}.onnx"
        f.write_bytes((Path(repo) / "clients/voice/modelli" / f"{MODELLO_IT}.onnx").read_bytes())
        os.chmod(f, 0o600)
        _RADICE["p"] = radice
    return _RADICE["p"]


def rilevatore(repo: str, modello: str):
    """Il rilevatore vero dell'ascolto. ehi_jarvis_it: dal file in .gas_voce/modelli di una
    radice temporanea, come sul Mac (modello_della_parola); hey_jarvis: modello pronto."""
    a = _ascolto(repo)
    sorgente = None
    if modello == MODELLO_IT:
        radice = _radice_col_modello(repo)
        f = radice / ".gas_voce" / "modelli" / f"{MODELLO_IT}.onnx"
        a._GAS_ROOT = radice
        assert a.modello_della_parola(modello) == str(f), "il modello italiano non è in uso"
        sorgente = f
    else:
        import openwakeword
        sorgente = next(Path(p) for p in openwakeword.get_pretrained_model_paths("onnx")
                        if Path(p).name.startswith(modello))
    a.SHA256_IN_USO = hashlib.sha256(sorgente.read_bytes()).hexdigest()
    return a, a.rilevatore_openwakeword(modello, fasi=1)


def _flussi(uscita: str, nomi) -> list:
    return list(nomi) or sorted(p.stem for p in (Path(uscita) / "flussi").glob("*.npy"))


def tracce(repo: str, uscita: str, modello: str, nomi) -> None:
    d = Path(uscita) / "tracce" / modello
    d.mkdir(parents=True, exist_ok=True)
    for nome in _flussi(uscita, nomi):
        x = np.load(Path(uscita) / "flussi" / f"{nome}.npy")
        a, (punteggio, _) = rilevatore(repo, modello)
        n = len(x) // 1280
        raw = np.array([punteggio(x[i * 1280:(i + 1) * 1280]) for i in range(n)], np.float32)
        # V-3 della 2ª verifica esterna #405: l'impronta del file .onnx valutato resta con i
        # punteggi, così i risultati si legano al modello
        np.savez(d / f"{nome}.npz", raw=raw, sha256=a.SHA256_IN_USO)
        print(modello, nome, n, "blocchi, massimo %.3f" % raw.max(), flush=True)


def _finestre(gt: dict, n: int):
    """Finestra di ogni chiamata (da 0,1 s prima dell'inizio a 1,2 s dopo la fine della
    parola, come script/interr_f4.py) e maschera di tutte le finestre."""
    maschera = np.zeros(n, bool)
    finestre = []
    for c in gt.get("chiamate", []):
        i0, i1 = int((c["inizio"] - 0.1) / SB), int((c["fine"] + 1.2) / SB) + 1
        maschera[i0:i1] = True
        finestre.append((i0, i1))
    return finestre, maschera


def _scatti(s: np.ndarray, soglia: float, blocchi: int) -> list:
    """Blocchi in cui l'interruzione scatta, con la regola di _ascolta_mentre_suona (conto
    dei blocchi di fila sopra soglia, che riparte da zero dopo uno scatto: Gas si ferma)."""
    out, sopra = [], 0
    for i, v in enumerate(s):
        if v >= soglia:
            sopra += 1
            if sopra >= blocchi:
                out.append(i)
                sopra = 0
        else:
            sopra = 0
    return out


def misura(raw: np.ndarray, gt: dict, soglia: float, blocchi: int):
    finestre, maschera = _finestre(gt, len(raw))
    scatti = _scatti(raw, soglia, blocchi)
    prese = [any(i0 <= i < i1 for i in scatti) for i0, i1 in finestre]
    falsi = sum(1 for i in scatti if not maschera[i])
    return prese, falsi


def griglia(uscita: str, file_json: str) -> None:
    uscita = Path(uscita)
    ris: dict = {"soglie": SOGLIE, "blocchi": BLOCCHI, "modelli": {}}
    for dm in sorted((uscita / "tracce").iterdir()):
        r: dict = {}
        impronte = {str(np.load(f)["sha256"]) for f in dm.glob("*.npz")}
        assert len(impronte) == 1, "tracce di modelli diversi in %s" % dm
        ris.setdefault("sha256", {})[dm.name] = impronte.pop()
        for s in SOGLIE:
            for b in BLOCCHI:
                ore_solo = falsi_solo = 0.0
                ore_quasi = falsi_quasi = 0.0
                ore_sopra = falsi_sopra = 0.0
                prese: dict = {}
                per_flusso: dict = {}
                for f in sorted(dm.glob("*.npz")):
                    raw = np.load(f)["raw"]
                    gt = _leggi_json(uscita / "flussi" / f"{f.stem}.json")
                    p, falsi = misura(raw, gt, s, b)
                    ore = len(raw) * SB / 3600
                    if f.stem.startswith("quasi_"):
                        ore_quasi += ore
                        falsi_quasi += falsi
                        per_flusso[f.stem] = round(falsi / ore, 2)
                        continue
                    if f.stem.startswith("gas_"):
                        ore_solo += ore
                        falsi_solo += falsi
                        per_flusso[f.stem] = round(falsi / ore, 2)
                        continue
                    ore_sopra += ore
                    falsi_sopra += falsi
                    livello = f.stem.rsplit("_", 1)[1]
                    for c, ok in zip(gt["chiamate"], p):
                        tipo = ("pausa" if c["coperta"] < 0.2 else
                                "sopra" if c["coperta"] > 0.8 else "a_metà")
                        for chiave in (f"{livello}|{c['distanza']}", f"{livello}|tutte",
                                       f"tipo|{tipo}", "tutte"):
                            v = prese.setdefault(chiave, [0, 0])
                            v[0] += int(ok)
                            v[1] += 1
                r[f"{s}|{b}"] = {
                    "auto_ora_gas_solo": round(falsi_solo / max(ore_solo, 1e-9), 2),
                    "ore_gas_solo": round(ore_solo, 2),
                    "auto_ora_quasi_omofoni": round(falsi_quasi / max(ore_quasi, 1e-9), 2),
                    "ore_quasi_omofoni": round(ore_quasi, 2),
                    "auto_ora_per_flusso": per_flusso,
                    "scatti_fuori_chiamata_ora_sopra": round(falsi_sopra / max(ore_sopra, 1e-9), 2),
                    "prese": prese,
                }
        ris["modelli"][dm.name] = r
    _scrivi_json(file_json, ris, indent=1)
    for m, r in ris["modelli"].items():
        print("==", m)
        for s in SOGLIE:
            for b in BLOCCHI:
                x = r[f"{s}|{b}"]
                pr = x["prese"]

                def pc(k):
                    a_, t_ = pr.get(k, [0, 0])
                    return "%3.0f%%" % (100 * a_ / t_) if t_ else "  - "
                print("soglia %.1f su %d: prese tutte %s | 0dB v/-6/-12 %s %s %s | -6dB v/-6/-12 "
                      "%s %s %s | pausa %s sopra %s | auto/ora %.2f (fuori chiamata %.2f)" % (
                          s, b, pc("tutte"), pc("0dB|vicino"), pc("0dB|-6dB"), pc("0dB|-12dB"),
                          pc("-6dB|vicino"), pc("-6dB|-6dB"), pc("-6dB|-12dB"),
                          pc("tipo|pausa"), pc("tipo|sopra"), x["auto_ora_gas_solo"],
                          x["scatti_fuori_chiamata_ora_sopra"]) +
                      " | quasi-omofoni/ora %.2f" % x["auto_ora_quasi_omofoni"])


def vero(repo: str, uscita: str, modello: str, soglia: float, blocchi: int, nomi) -> None:
    """Rilevatore vero dentro Ascolto._ascolta_mentre_suona: la frase «suona» finché il
    flusso non finisce; a ogni interruzione si annota il blocco e si riparte (Gas che
    riprende a parlare). Stampa gli scatti, da confrontare con quelli della griglia."""
    for nome in _flussi(uscita, nomi):
        x = np.load(Path(uscita) / "flussi" / f"{nome}.npy")
        a, (punteggio, _azzera) = rilevatore(repo, modello)
        blocchi_it = iter([x[i:i + 1280] for i in range(0, len(x) - 1279, 1280)])

        class Suona:
            def finita(self):
                return False

            def ferma(self):
                pass
        asc = a.Ascolto(blocchi_it, punteggio, lambda w: (True, b"", ""), lambda au: None,
                        lambda t: None, soglia_interruzione=float(soglia),
                        blocchi_interruzione=int(blocchi))
        scatti = []
        while asc._ascolta_mentre_suona(Suona()):
            scatti.append(asc._blocchi_letti - 1)
        raw = np.load(Path(uscita) / "tracce" / modello / f"{nome}.npz")["raw"]
        attesi = _scatti(raw, float(soglia), int(blocchi))
        print("%s %s soglia %s su %s: scatti veri %d, dalla griglia %d, uguali: %s" % (
            modello, nome, soglia, blocchi, len(scatti), len(attesi), scatti == attesi),
            flush=True)


def frasi(cartella: str, repo: str, file_json: str) -> None:
    """Ogni frase di QUASI_DI_GAS detta da Gas (3 voci × 2 livelli × 3 velocità), con 1 s
    di silenzio prima e dopo: corsa più lunga di blocchi sopra 0,5 / 0,7 / 0,8 per modello."""
    out: dict = {}
    for modello in (MODELLO_IT, "hey_jarvis"):
        for testo in QUASI_DI_GAS:
            corse = {0.5: [], 0.7: [], 0.8: []}
            for voce in VOCI_GAS:
                for livello in LIVELLI:
                    for k, vel in enumerate((0.9, 1.0, 1.15)):
                        if voce == "espeak_m1":
                            x = L.tts(testo, "it+m1", int(150 + 20 * k), 50)
                        else:
                            nome = {"piper_riccardo": "it_IT-riccardo-x_low",
                                    "piper_paola": "it_IT-paola-medium"}[voce]
                            x = tts_piper(cartella, nome, testo, vel)
                        x = dalle_casse(L.normalizza(x), LIVELLI[livello], k)
                        pad = np.zeros(FREQ, np.float32)
                        y = np.concatenate([pad, x, pad])
                        y = L.a_int16(y + L.rosa(len(y), L.RMS_STANZA, k))
                        a, (punteggio, _) = rilevatore(repo, modello)
                        out.setdefault("sha256", {})[modello] = a.SHA256_IN_USO
                        raw = np.array([punteggio(y[i:i + 1280])
                                        for i in range(0, len(y) - 1279, 1280)])
                        for t in corse:
                            best = run = 0
                            for v in raw:
                                run = run + 1 if v >= t else 0
                                best = max(best, run)
                            corse[t].append(best)
            out.setdefault("frasi", {}).setdefault(modello, {})[testo] = {
                str(t): {"prove": len(c), "almeno_1": sum(v >= 1 for v in c),
                         "almeno_2": sum(v >= 2 for v in c), "almeno_3": sum(v >= 3 for v in c)}
                for t, c in corse.items()}
            r = out["frasi"][modello][testo]["0.8"]
            print("%-14s %-40s 0.8: >=1 %2d/18  >=2 %2d/18  >=3 %2d/18" % (
                modello, testo, r["almeno_1"], r["almeno_2"], r["almeno_3"]), flush=True)
    _scrivi_json(file_json, out, indent=1)


if __name__ == "__main__":
    cmd, *arg = sys.argv[1:]
    if cmd == "genera":
        genera(*arg[:2])
    elif cmd == "genera_quasi":
        genera_quasi(*arg[:2])
    elif cmd == "frasi":
        frasi(*arg[:3])
    elif cmd == "tracce":
        tracce(arg[0], arg[1], arg[2], arg[3:])
    elif cmd == "griglia":
        griglia(*arg[:2])
    elif cmd == "vero":
        vero(arg[0], arg[1], arg[2], float(arg[3]), int(arg[4]), arg[5:])
    else:
        sys.exit(__doc__)
