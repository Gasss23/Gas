"""Valutazione testa a testa col rilevatore VERO dell'ascolto (clients/voice/ascolto.py di
una copia del repo: rilevatore_openwakeword, 1 o 4 fasi) e il VERO ciclo Ascolto.gira.

  python valuta.py tracce <repo> <flussi> <tracce> <modello> <fasi> <flusso...>
      punteggio di ogni blocco da 80 ms col rilevatore vero → <tracce>/<tag>_f<fasi>/<flusso>.npz
      (con lo sha256 del file .onnx valutato: V-3 della 2ª verifica esterna #405)
  python valuta.py griglia <repo> <flussi> <tracce> <tag> <fasi> <soglie> <flusso...>
      rigioca le tracce nel ciclo vero (Ascolto.gira) per ogni soglia (come sim_ascolto.py)
  python valuta.py validazione <dati> <modello...>
      falsi all'ora su validation_set_features (~11 h di audio generico, caratteristiche pronte)
  python valuta.py confronta <griglia_nuova.json> <griglia_pubblicata.json...>
      le voci della griglia nuova (con sha256) uguali a quelle già pubblicate? Prova il legame
      fra un file .onnx e griglie scritte prima che lo sha256 si salvasse

Un modello nostro (<percorso>.onnx) si carica come sul Mac: copiato in .gas_voce/modelli di una
radice temporanea e chiamato per nome (modello_della_parola). Dalla #407 un percorso passato
per nome NON arriva a openWakeWord: l'ascolto ripiega su hey_jarvis, e la valutazione
misurerebbe hey_jarvis senza dirlo. Lo sha256 del file valutato va nelle tracce, nella griglia
e nella validazione, così ogni risultato si lega al suo file .onnx.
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

os.environ["GAS_NO_DOTENV"] = "1"
logging.basicConfig(level=logging.ERROR)


def _ascolto(repo: str):
    sys.path.insert(0, repo)
    from clients.voice import ascolto as a
    return a


def tag_di(modello: str) -> str:
    return Path(modello).stem if modello.endswith(".onnx") else modello


def file_del_modello(modello: str) -> Path:
    """Il file .onnx che si valuta: il nostro, o quello del modello pronto di openWakeWord
    (per nome, «hey_jarvis», o col nome del file, «hey_jarvis_v0.1»)."""
    if modello.endswith(".onnx"):
        return Path(modello)
    import openwakeword
    for p in openwakeword.get_pretrained_model_paths("onnx"):
        stem = Path(p).stem
        if stem == modello or stem.startswith(modello + "_v"):
            return Path(p)
    raise SystemExit("modello pronto %r non trovato in openWakeWord" % modello)


def sha256_di(p: Path) -> str:
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def prepara(a, modello: str, dati: bytes = b"") -> str:
    """Il nome da passare a rilevatore_openwakeword. Un nostro file (`dati`, già letti per
    l'impronta) va in .gas_voce/modelli di una radice temporanea, tolta all'uscita, come lo
    installa scripts/voce/installa.sh. Si controlla, anche con python -O, che l'ascolto usi
    davvero quel file e non il ripiego; per un modello pronto, che non lo prenda da un file
    locale con lo stesso nome (lo sha256 sarebbe di un altro file)."""
    radice = Path(tempfile.mkdtemp(prefix="gas_valuta_"))
    atexit.register(shutil.rmtree, radice, True)
    a._GAS_ROOT = radice
    if not modello.endswith(".onnx"):
        usato = a.modello_della_parola(modello)
        if usato != modello:
            raise SystemExit("l'ascolto non usa il modello pronto %s ma %s" % (modello, usato))
        return modello
    nome = Path(modello).stem
    m = radice / ".gas_voce" / "modelli"
    m.mkdir(parents=True)
    os.chmod(radice / ".gas_voce", 0o700)
    os.chmod(m, 0o700)
    f = m / f"{nome}.onnx"
    f.write_bytes(dati or Path(modello).read_bytes())
    os.chmod(f, 0o600)
    usato = a.modello_della_parola(nome)
    if usato != str(f):
        raise SystemExit("l'ascolto non usa %s ma %s" % (modello, usato))
    return nome


def tracce(repo, flussi, cartella, modello, fasi, nomi):
    a = _ascolto(repo)
    fasi = int(fasi)
    d = Path(cartella) / f"{tag_di(modello)}_f{fasi}"
    d.mkdir(parents=True, exist_ok=True)
    try:
        dati = file_del_modello(modello).read_bytes()
    except OSError as e:   # modello pronto elencato ma non scaricato, file che manca
        raise SystemExit("file del modello %s non leggibile (%s): scaricalo o controlla il "
                         "percorso" % (modello, type(e).__name__))
    impronta = hashlib.sha256(dati).hexdigest()
    nome_modello = prepara(a, modello, dati if modello.endswith(".onnx") else b"")
    for nome in nomi:
        x = np.load(Path(flussi) / f"{nome}.npy")
        punteggio, _ = a.rilevatore_openwakeword(nome_modello, fasi=fasi)
        n = len(x) // a.BLOCCO
        raw = np.array([punteggio(x[i * a.BLOCCO:(i + 1) * a.BLOCCO]) for i in range(n)], np.float32)
        np.savez(d / f"{nome}.npz", raw=raw, sha256=impronta)
        print(d.name, nome, n, "blocchi, sha256", impronta, flush=True)


def esegui(a, x, gt, raw, soglia, blocchi_parola=1):
    class Ascolto2(a.Ascolto):
        def __init__(self, *k, **kw):
            super().__init__(*k, **kw)
            self.attivazioni = []

        def conversazione(self):
            self.attivazioni.append((self._blocchi_letti, self.punteggio_parola))
            super().conversazione()

    ref = [None]
    stato = {"zero_fino": -1}

    def punteggio(b):   # traccia registrata; dopo il reset 5 blocchi a zero (come Model.reset)
        i = ref[0]._blocchi_letti - 1
        return 0.0 if i <= stato["zero_fino"] or i >= len(raw) else float(raw[i])

    def azzera():
        stato["zero_fino"] = ref[0]._blocchi_letti + 4
    blocchi = iter([x[i:i + 1280] for i in range(0, len(x) - 1279, 1280)])
    asc = Ascolto2(blocchi, punteggio, lambda wav: (True, b"mp3", ""), lambda audio: None,
                   lambda t: None, azzera_rilevatore=azzera, soglia=soglia,
                   blocchi_parola=blocchi_parola, coda_eco_s=a.CODA_ECO_S,
                   subito_s=a.SUBITO_S, finestra_s=10.0, max_turni=1,
                   soglia_interruzione=0.8, blocchi_interruzione=3)
    ref[0] = asc
    asc.gira()
    sb = a.SEC_BLOCCO
    chiamate = gt["chiamate"]
    prese = [None] * len(chiamate)
    falsi = 0
    for blk, _p in asc.attivazioni:
        t = blk * sb
        for j, c in enumerate(chiamate):
            if c["inizio"] - 0.1 <= t <= c["fine"] + 1.2 and prese[j] is None:
                prese[j] = t - c["fine"]
                break
        else:
            falsi += 1
    per = {}
    for c, p in zip(chiamate, prese):
        tot, ok = per.get(c["distanza"], (0, 0))
        per[c["distanza"]] = (tot + 1, ok + (p is not None))
    lat = [p for p in prese if p is not None]
    return {"per_distanza": per, "falsi": falsi, "ore": gt["durata_s"] / 3600,
            "latenza_med": float(np.median(lat)) if lat else None}


def griglia(repo, flussi, cartella, tag, fasi, soglie, nomi):
    a = _ascolto(repo)
    soglie = [float(s) for s in soglie.split(",")]
    out = {}
    impronte = set()
    for nome in nomi:
        x = np.load(Path(flussi) / f"{nome}.npy")
        gt = json.load(open(Path(flussi) / f"{nome}.json"))
        tr = np.load(Path(cartella) / f"{tag}_f{fasi}" / f"{nome}.npz")
        raw = tr["raw"]
        impronte.add(str(tr["sha256"]) if "sha256" in tr.files else "non registrato")
        for s in soglie:
            out[f"{nome}|{s}"] = esegui(a, x, gt, raw, s)
    # tracce di file diversi sotto lo stesso tag: risultati senza legame, ci si ferma
    if len(impronte) != 1:   # R-910VI-1: anche con python -O
        raise SystemExit("tracce di modelli diversi sotto %s: %s" % (tag, impronte))
    print(json.dumps({"tag": tag, "fasi": int(fasi), "sha256": impronte.pop(), "ris": out}))


def validazione(dati, modelli):
    import onnxruntime as ort
    from numpy.lib.stride_tricks import sliding_window_view
    v = np.load(Path(dati) / "feat" / "validation_set_features.npy").astype(np.float32)
    w = sliding_window_view(v, (16, 96))[:, 0]
    ore = len(v) * 0.08 / 3600
    for m in modelli:
        m = str(file_del_modello(m))
        so = ort.SessionOptions()
        so.intra_op_num_threads = 1
        s = ort.InferenceSession(m, so)
        nin = s.get_inputs()[0].name
        p = np.array([s.run(None, {nin: w[i:i + 1]})[0][0, 0] for i in range(len(w))], np.float32)
        r = {"modello": Path(m).stem, "sha256": sha256_di(Path(m)), "ore": round(ore, 2)}
        for soglia in (0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9):
            sopra = p >= soglia
            r[str(soglia)] = round(float((sopra[1:] & ~sopra[:-1]).sum() + sopra[0]) / ore, 2)
        print(json.dumps(r), flush=True)


def confronta(nuova: str, pubblicate) -> None:
    n = json.load(open(nuova))
    pub: dict = {}
    for f in pubblicate:
        pub.update(json.load(open(f))["ris"])
    uguali = diverse = mancanti = 0
    for k, v in sorted(n["ris"].items()):
        p = pub.get(k)
        if p is None:
            mancanti += 1
            continue
        lat_v, lat_p = v.get("latenza_med"), p.get("latenza_med")
        stessa = (v["per_distanza"] == p["per_distanza"] and v["falsi"] == p["falsi"]
                  and abs(v["ore"] - p["ore"]) < 1e-6
                  and (lat_v == lat_p or (lat_v is not None and lat_p is not None
                                          and abs(lat_v - lat_p) < 1e-9)))
        uguali += stessa
        diverse += not stessa
        if not stessa:
            print("DIVERSA", k, "nuova", v, "pubblicata", p)
    print(json.dumps({"sha256": n.get("sha256"), "uguali": uguali, "diverse": diverse,
                      "mancanti": mancanti}))


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "tracce":
        tracce(*sys.argv[2:7], sys.argv[7:])
    elif cmd == "griglia":
        griglia(*sys.argv[2:8], sys.argv[8:])
    elif cmd == "validazione":
        validazione(sys.argv[2], sys.argv[3:])
    elif cmd == "confronta":
        confronta(sys.argv[2], sys.argv[3:])
