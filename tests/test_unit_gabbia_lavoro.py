"""Un lavoro nella gabbia (fetta 3, modules/gabbia/lavoro.py).

Veri: git, la copia, il proxy, i processi. Finti: sudo, sandbox-exec e l'utente separato (il comando
parte nella copia con l'ambiente del lanciatore; il kill cerca chi ha la HOME nella cartella madre) e
il programma `claude` (uno script)."""
from __future__ import annotations

import errno
import hashlib
import io
import json
import os
import random
import re
import socket
import subprocess
import sys
import threading
import time
from pathlib import Path
from types import SimpleNamespace

import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

import modules.gabbia as gabbia  # noqa: E402
import modules.gabbia.lavoro as lavoro  # noqa: E402
import modules.gabbia.rete as rete  # noqa: E402

RADICE_VERA = lavoro.RADICE   # tests/conftest.py la cambia in ogni test, per non toccare i lavori veri
SEGRETO = "tok-di-prova-1234567890"
TESTA = r"""#!/bin/bash
printf '%s\n' "$@" > "$HOME/argomenti"
env | sort > "$HOME/ambiente"
cat > "$HOME/ingresso"
usa() { echo '{"type":"assistant","message":{"id":"'$1'","usage":{"output_tokens":'$2'}}}'; }
parziale() {
  echo '{"type":"stream_event","event":{"type":"message_start","message":{"id":"'$1'","usage":{"output_tokens":1}}}}'
  echo '{"type":"assistant","message":{"id":"'$1'","usage":{"output_tokens":1}}}'
  echo '{"type":"stream_event","event":{"type":"message_delta","usage":{"output_tokens":'$2'}}}'; }
fine() { echo '{"type":"result","subtype":"success","is_error":false,"result":"'"$1"'","total_cost_usd":0.5}'; }
"""


def _porta_libera() -> int:
    """Come in test_unit_gabbia.py: fuori dalle porte che il sistema dà alle connessioni in uscita."""
    for porta in random.sample(range(20_000, 32_000), 50):
        with socket.socket() as s:
            try:
                s.bind(("127.0.0.1", porta))
            except OSError as e:
                if e.errno != errno.EADDRINUSE:     # ascoltare è vietato (nella gabbia): si dice subito
                    raise
                continue
            return porta
    raise RuntimeError("nessuna porta libera per il test")


@pytest.fixture
def mondo(tmp_path, monkeypatch):
    if not Path("/proc/self/environ").exists():
        pytest.skip("il kill finto cerca i processi in /proc")
    root = tmp_path / "Gas"
    root.mkdir()
    git = ["git", "-c", "user.name=x", "-c", "user.email=x@x", "-c", "commit.gpgsign=false", "-C", str(root)]
    (root / "a.py").write_text("uno\n", encoding="utf-8")
    (root / ".gitignore").write_text(".env\n.gas_gabbia/\n", encoding="utf-8")
    for c in (["init", "-q", "-b", "main"], ["add", "-A"], ["commit", "-q", "-m", "base"]):
        subprocess.run([*git, *c], check=True, capture_output=True)
    (root / ".env").write_text("SEGRETO=1\n", encoding="utf-8")       # non deve finire nella copia
    madre = tmp_path / "gas-prove"
    madre.mkdir(mode=0o750)
    token = tmp_path / "token"
    token.write_text(SEGRETO + "\n", encoding="utf-8")
    token.chmod(0o600)
    monkeypatch.setattr(gabbia.grp, "getgrnam", lambda n: SimpleNamespace(gr_gid=os.getgid(), gr_mem=[]))
    monkeypatch.setattr(gabbia, "argv_gabbia", lambda argv, copia, m=None: [
        "/bin/bash", "-c", 'cd "$0" && exec env -i PATH=/usr/bin:/bin HOME="$0/.tmp" TMPDIR="$0/.tmp" "$@"',
        str(copia), *argv])
    monkeypatch.setattr(gabbia, "argv_uccidi_tutti", lambda: [
        "/bin/bash", "-c", 'for i in 1 2; do grep -lzF "HOME=$0/" /proc/[0-9]*/environ 2>/dev/null '
                           '| cut -d/ -f3 | xargs -r kill -9 2>/dev/null; done; true', str(madre)])
    monkeypatch.setattr(rete, "PORTA", _porta_libera())
    monkeypatch.setattr(lavoro, "GIRO", 0.05)
    monkeypatch.setattr(lavoro, "LIBERO_MIN", 0)                 # il disco di chi lancia i test non conta
    monkeypatch.setattr(lavoro, "prezzo_claude", lambda m: lambda u: u.get("output_tokens", 0) / 1000)
    conto = {"usd": 0.0, "tetto": 100.0, "scrive": True}

    def registra(usd):
        conto["usd"] += usd if conto["scrive"] else 0
        return conto["scrive"]

    def corri(corpo, compito="fai una cosa", **opzioni):
        claude = tmp_path / "claude-vero"
        claude.write_text(TESTA + corpo, encoding="utf-8")
        claude.chmod(0o755)
        salvati = {}
        originale = lavoro._nella_gabbia

        def spia(copia, *a):                        # prima della pulizia: cosa ha visto claude
            for nome, f in {"argomenti": ".tmp/argomenti", "ambiente": ".tmp/ambiente",
                            "ingresso": ".tmp/ingresso", "git": "gas/.git/config"}.items():
                if (copia / f).exists():
                    salvati[nome] = (copia / f).read_text(encoding="utf-8")
            if (copia / "gas").exists():
                salvati["file"] = sorted(p.name for p in (copia / "gas").iterdir())
            return originale(copia, *a)
        argomenti = dict(modello="modello-x", tetto_superato=lambda: conto["usd"] >= conto["tetto"],
                         registra=registra, madre=madre, sonda=lambda: (True, "ok"), token=token, claude=claude)
        argomenti.update(opzioni)
        with monkeypatch.context() as m:
            m.setattr(lavoro, "_nella_gabbia", spia)
            return lavoro.esegui(root, compito, **argomenti), salvati

    def vivi():
        r = subprocess.run(["bash", "-c", 'grep -lzF "HOME=$0/" /proc/[0-9]*/environ 2>/dev/null', str(madre)],
                           capture_output=True, text=True)
        return r.stdout.split()
    return SimpleNamespace(root=root, madre=madre, token=token, conto=conto, corri=corri, tmp=tmp_path, vivi=vivi)


def _fra(secondi, cosa):
    t = threading.Timer(secondi, cosa)
    t.daemon = True
    t.start()


def test_lavoro_riuscito_da_capo_a_fondo(mondo):
    e, visto = mondo.corri('echo due >> a.py; echo nuovo > b.py; usa m1 100; usa m1 200; fine "tutto fatto"\n',
                           "aggiungi una riga")
    assert e.ok, e
    assert e.motivo == "finito" and e.risposta == "tutto fatto" and e.costo == 0.5
    # il diff: fuori dalla copia, con la sua impronta, e si applica al repo di partenza
    diff = e.diff.read_bytes()
    assert e.diff.parent == mondo.root / lavoro.CARTELLA and e.diff.stat().st_mode & 0o777 == 0o600
    assert hashlib.sha256(diff).hexdigest() == e.impronta and b"+due" in diff and b"b.py" in diff
    assert e.file == ["a.py", "b.py"] and e.invisibili is False
    assert re.search(rb"^index [0-9a-f]{40}\.\.[0-9a-f]{40}", diff, re.M)     # la PR lo ricalcola in un altro repo
    subprocess.run(["git", "-C", str(mondo.root), "apply", "--check", str(e.diff)], check=True)
    # il repo vero non è cambiato, la copia non c'è più, la porta è libera, il lucchetto pure
    assert (mondo.root / "a.py").read_text(encoding="utf-8") == "uno\n"
    assert list(mondo.madre.iterdir()) == [] and e.copie_rimaste == []
    with rete.proxy_della_gabbia():
        pass
    assert lavoro.in_corso(mondo.root) is False and not lavoro.in_mano.is_set()
    assert abs(mondo.conto["usd"] - 0.5) < 1e-9
    # cosa è arrivato a claude
    assert visto["ingresso"] == lavoro.ISTRUZIONI + "aggiungi una riga\n"
    assert SEGRETO not in visto["argomenti"] and SEGRETO not in visto["ingresso"]
    ambiente = visto["ambiente"].splitlines()
    assert f"CLAUDE_CODE_OAUTH_TOKEN={SEGRETO}" in ambiente
    assert "DISABLE_TELEMETRY=1" in ambiente and "CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC=1" in ambiente
    argomenti = visto["argomenti"].splitlines()
    assert "bypassPermissions" in argomenti and argomenti[argomenti.index("--model") + 1] == "modello-x"
    # né le impostazioni né i server MCP della copia, che chi lavora può cambiare
    assert argomenti[argomenti.index("--setting-sources") + 1] == "" and "--strict-mcp-config" in argomenti
    assert ".env" not in visto["file"] and "a.py" in visto["file"]
    assert str(mondo.root) not in visto["git"]                   # nessun riferimento al repo vero


def test_token_mai_negli_argomenti_e_niente_ambiente_del_kernel(mondo, monkeypatch):
    monkeypatch.setenv("CHIAVE_DEL_KERNEL", "non-deve-passare")
    visti = []
    vero = subprocess.Popen

    class _Spia(vero):
        def __init__(self, argv, *a, **k):
            visti.append((list(argv), k.get("env")))
            if argv[0] == "/bin/bash" and "$@" in argv[2]:       # V-2 della verifica esterna #560: niente
                assert k["start_new_session"] is True            # terminale passato alla gabbia
                assert k["stdin"] in (subprocess.PIPE, subprocess.DEVNULL)
            super().__init__(argv, *a, **k)
    monkeypatch.setattr(subprocess, "Popen", _Spia)
    e, _ = mondo.corri("fine ok\n")
    assert e.ok and any("read -r CLAUDE_CODE_OAUTH_TOKEN" in " ".join(argv) for argv, _ in visti)
    for argv, env in visti:
        assert not any(SEGRETO in a for a in argv) and SEGRETO not in str(env)
        if argv[0] == "/bin/bash":                               # verso la gabbia (in vero: sudo) e il kill
            assert env == {"PATH": gabbia.PATH_MINIMO}, argv


def test_rete_del_lavoro_chiusa_prima_della_raccolta(mondo, monkeypatch):
    creati, elenchi, durante = [], [], []
    vero, raccolta = rete.proxy_della_gabbia, lavoro._nella_gabbia
    monkeypatch.setattr(rete, "proxy_della_gabbia", lambda siti: creati.append(vero(siti)) or creati[-1])
    monkeypatch.setattr(lavoro, "_nella_gabbia", lambda *a: elenchi.append(creati[-1].elenco) or raccolta(*a))
    e, _ = mondo.corri("sleep 0.5; fine ok\n", tetto_superato=lambda: durante.append(
        creati[-1].elenco if creati and lavoro.in_mano.is_set() else None))
    assert e.ok and durante[-1] == rete.SITI | {"api.anthropic.com"}
    assert elenchi and all(x == frozenset() for x in elenchi)


def test_siti_rifiutati_detti_all_operatore(mondo, monkeypatch):
    vero = rete.proxy_della_gabbia

    def con_rifiuti(siti):
        p = vero(siti)
        p.fuori_elenco += ["male.example", f"x.{SEGRETO[:9]}.{SEGRETO[9:]}.male.example".lower()]
        return p
    monkeypatch.setattr(rete, "proxy_della_gabbia", con_rifiuti)
    e, _ = mondo.corri("fine ok\n")
    assert "male.example" in lavoro.racconta(e) and "(fuori elenco): 2." in lavoro.racconta(e)
    assert e.fuori_elenco == ["male.example", "[nome con dentro il token]"]      # S-4 di M1 sulla #562


# ---------------------------------------------------------------- arresto

def test_blocca_durante_il_lavoro(mondo, monkeypatch):
    breve, vera = [], lavoro._nella_gabbia
    monkeypatch.setattr(lavoro, "_nella_gabbia", lambda *a: breve.append(a[2][2]) or vera(*a))
    _fra(0.8, lambda: lavoro.blocca(mondo.root))
    inizio = time.monotonic()
    e, _ = mondo.corri("echo meta > b.py; while true; do usa m1 1; sleep 0.1; done\n")
    assert not e.ok and time.monotonic() - inizio < 8
    assert e.diff is None and list(mondo.madre.iterdir()) == [] and mondo.vivi() == []
    assert breve == [lavoro.SVUOTA]                              # dopo lo STOP la raccolta non parte
    e, _ = mondo.corri("fine ok\n")
    assert not e.ok and "bloccato" in e.motivo                   # finché c'è, non riparte niente
    assert lavoro.sblocca(mondo.root)[0]
    e, _ = mondo.corri("fine ok\n")
    assert e.ok, e


def test_ferma_salva_le_modifiche_e_vale_solo_per_quel_lavoro(mondo):
    assert lavoro.ferma(mondo.root, mondo.madre) == (True, "")   # niente in corso: nessun segno lasciato
    assert not (mondo.root / lavoro.CARTELLA / lavoro.FERMA).exists()
    risposte = []
    _fra(0.8, lambda: risposte.append(lavoro.ferma(mondo.root)))
    e, _ = mondo.corri("echo meta > b.py; while true; do usa m1 1; sleep 0.1; done\n")
    assert not e.ok and e.motivo == "fermato dall'operatore"
    assert risposte[0][0] is True and "restano" in risposte[0][1]
    assert e.diff and b"meta" in e.diff.read_bytes()             # il lavoro a metà non si perde
    e, _ = mondo.corri("fine ok\n")                              # il prossimo parte
    assert e.ok, e


@pytest.mark.parametrize("quando", ["sonda", "copia", "clone ucciso"])
@pytest.mark.parametrize("gesto", ["ferma", "blocca e sblocca"])
def test_arresto_prima_che_claude_parta(mondo, monkeypatch, quando, gesto):
    """R-1103G-2: un arresto durante i controlli o la copia non va perso, e il token non entra."""
    def arresta():
        if gesto == "ferma":
            assert lavoro.ferma(mondo.root)[1]
        else:
            lavoro.blocca(mondo.root)
            lavoro.sblocca(mondo.root)
    opzioni = {}
    if quando == "sonda":
        # la sonda fallisce perché /blocca le ha ucciso il comando: il motivo vero è l'arresto
        opzioni["sonda"] = lambda: arresta() or (False, "un comando innocuo non parte")
    else:
        # Ctrl-C uccide anche il clone: il motivo resta l'arresto (R-1111G-3)
        vera = lavoro.prepara_copia if quando == "copia" else lambda *a: (None, "", "copia non preparata")
        monkeypatch.setattr(lavoro, "prepara_copia", lambda *a: arresta() or vera(*a))
    partito = mondo.tmp / "partito"
    e, _ = mondo.corri(f"touch {partito}; fine ok\n", **opzioni)
    assert not e.ok and "operatore" in e.motivo and not partito.exists()
    assert list(mondo.madre.iterdir()) == []


def test_segno_mai_piu_vecchio_della_richiesta(mondo):
    """La data che mette il file system può essere qualche millisecondo indietro rispetto all'orologio:
    un /ferma mandato subito dopo /lavora sembrerebbe più vecchio e andrebbe perso."""
    for _ in range(300):
        chiesto = time.time()
        assert lavoro._metti_segno(mondo.root, lavoro.FERMA)
        assert lavoro._segno(mondo.root, lavoro.FERMA, dopo=chiesto)


def test_ferma_mandato_prima_del_lucchetto(mondo, monkeypatch):
    """Fra /lavora e il lavoro vero passa qualche secondo: un /ferma in mezzo vale lo stesso."""
    chiesto = time.time()
    lavoro._metti_segno(mondo.root, lavoro.PARTENZA)
    assert lavoro.in_corso(mondo.root) and lavoro.ferma(mondo.root)[1]
    e, _ = mondo.corri("fine ok\n", chiesto=chiesto)
    assert not e.ok and e.motivo == "fermato dall'operatore"
    assert not lavoro.in_corso(mondo.root)
    monkeypatch.setattr(lavoro, "PARTENZA_MAX", 0.1)             # partenza mai riuscita: non resta in corso
    lavoro._metti_segno(mondo.root, lavoro.PARTENZA)
    time.sleep(0.3)
    assert not lavoro.in_corso(mondo.root)


def test_il_solo_doctor_non_e_un_lavoro(mondo):
    with rete.proxy_della_gabbia():
        assert lavoro.in_corso(mondo.root) is False and lavoro.ferma(mondo.root, mondo.madre) == (True, "")


def test_dopo_il_lavoro_git_non_esegue_niente_di_suo(mondo):
    """R-1103G-1: filtri, hook e fsmonitor lasciati nella copia non partono alla raccolta, e dopo
    /blocca la raccolta non parte proprio."""
    battiti = mondo.tmp / "battiti"
    corpo = f"""
printf '#!/bin/bash\\ncat\\necho x >> {battiti}\\n' > "$HOME/f.sh"; chmod +x "$HOME/f.sh"
git config --global safe.directory '*'; git config --global filter.x.clean "$HOME/f.sh"
git config filter.x.clean "$HOME/f.sh"; echo '* filter=x' > .gitattributes; echo due >> a.py
mkdir -p .git/hooks; cp "$HOME/f.sh" .git/hooks/post-index-change; git config core.fsmonitor "$HOME/f.sh"
git config extensions.worktreeConfig true; git config --worktree core.fsmonitor "$HOME/f.sh"
mkdir sotto; (cd sotto; git init -q; echo x > s.txt; git add s.txt
  git -c user.name=x -c user.email=x@x commit -qm s; git config core.fsmonitor "$HOME/f.sh")
git -c core.fsmonitor= -c filter.x.clean=cat add sotto a.py 2>/dev/null
"""
    # R-1106G-2: `.git/commondir` fa leggere la configurazione da un'altra cartella
    altrove = """cp -r .git "$HOME/altra"; printf '%s\\n' "$HOME/altra" > .git/commondir
rm -rf .git/refs .git/config
"""
    # la prova vale solo se, senza difese, quel codice partirebbe davvero
    e, _ = mondo.corri(corpo + "git add -A; fine ok\n")
    assert battiti.exists()
    battiti.unlink()
    for extra in ("", altrove):
        e, _ = mondo.corri(corpo + extra + f"rm -f {battiti}; fine ok\n")
        assert e.ok and b"+due" in e.diff.read_bytes(), e
        assert b"sotto/s.txt" in e.diff.read_bytes()             # R-1106G-6: il sotto-repo non sparisce
        assert not battiti.exists()
    _fra(1.0, lambda: lavoro.blocca(mondo.root))
    e, _ = mondo.corri(corpo + f"rm -f {battiti}; while true; do usa m1 1; sleep 0.1; done\n")
    assert not e.ok and e.diff is None and not battiti.exists() and mondo.vivi() == []


def test_raccolta_completa_anche_se_il_lavoro_nasconde_file(mondo):
    """Esclusioni messe nella copia, e un `git add` ucciso a metà, non tolgono niente dal diff."""
    e, _ = mondo.corri('mkdir -p "$HOME/.config/git"; echo b.py > "$HOME/.config/git/ignore"\n'
                       "mkdir -p .git/info; echo c.py > .git/info/exclude; touch .git/index.lock\n"
                       "echo x > b.py; echo x > c.py; fine ok\n")
    assert e.ok, e
    assert b"b.py" in e.diff.read_bytes() and b"c.py" in e.diff.read_bytes()


def test_raccolta_con_un_sotto_repo_vuoto(mondo):
    """R-1106G-6: un `git init` di prova dentro la copia faceva perdere tutto il lavoro."""
    e, _ = mondo.corri("echo due >> a.py; mkdir prova; (cd prova; git init -q; echo x > f.txt); fine ok\n")
    assert e.ok and b"+due" in e.diff.read_bytes() and b"prova/f.txt" in e.diff.read_bytes()


@pytest.mark.parametrize("dopo, detto", [
    ("echo 'warning: could not open directory' >&2; git add -A --ignore-errors", "could not open directory"),
    ("echo 'sub/t.py: Permission denied' >&2; git add -A --ignore-errors", "sub/t.py: Permission denied"),
    ("git add -A --ignore-errors; false", "qualcosa non si legge, codice 1"),       # nessuna riga, ma non è andata
])
def test_raccolta_che_non_vede_tutto(mondo, monkeypatch, dopo, detto):
    """V-1 del secondo giro di verifica esterna #562: per git una cartella che non si apre è solo un avviso, e
    le modifiche lì dentro sparirebbero in silenzio. V-1 del terzo: quello che si legge non si butta."""
    prima = "git add -A --ignore-errors"
    assert lavoro.RACCOGLI.count(prima) == 1
    monkeypatch.setattr(lavoro, "RACCOGLI", lavoro.RACCOGLI.replace(prima, "{ " + dopo + "; }"))
    e, _ = mondo.corri("echo due >> a.py; fine ok\n")
    assert not e.ok and e.incompleto and e.file == ["a.py"] and detto in e.lamentela, e
    righe = lavoro.racconta(e).split("\n")
    assert righe[0] == ("⚠️ Lavoro nella gabbia da controllare: finito, ma le modifiche possono essere incomplete: "
                        "git non ha letto bene tutta la copia.")
    assert "│ " + re.sub(" /(?=[a-z])", " / ", f"Cosa ha scritto git: «{e.lamentela}»") in righe[righe.index(lavoro.CONFINE):]


@pytest.mark.parametrize("prima, dopo, detto", [
    ("/usr/bin/find .", "/usr/bin/find . ./cartella-che-non-si-apre", "cartella-che-non-si-apre"),
    ("-exec rm -rf {} +", "-exec false {} +", "qualcosa non si legge, codice 0"),     # nessuna riga
])
def test_raccolta_se_find_si_lamenta(mondo, monkeypatch, prima, dopo, detto):
    """Anche qui il lavoro non si butta: si dice che può mancare qualcosa."""
    assert lavoro.RACCOGLI.count(prima) == 1
    monkeypatch.setattr(lavoro, "RACCOGLI", lavoro.RACCOGLI.replace(prima, dopo))
    e, _ = mondo.corri("echo due >> a.py; fine ok\n")
    assert not e.ok and e.incompleto and e.file == ["a.py"] and detto in e.lamentela, e


def test_un_sotto_repo_rimasto_non_nasconde_i_suoi_file_in_silenzio(mondo, monkeypatch):
    """Se il suo `.git` non si riesce a togliere, git registra solo un rimando: si deve sapere."""
    monkeypatch.setattr(lavoro, "RACCOGLI", lavoro.RACCOGLI.replace("-exec rm -rf {} +", "-exec true {} +"))
    e, _ = mondo.corri("echo due >> a.py; for r in con vuoto; do mkdir $r; echo x > $r/nuovo.py; git init -q $r; done; "
                       "git -C con add -A; git -C con -c user.name=x -c user.email=x@x commit -qm x; fine ok\n")
    assert not e.ok and e.incompleto and "a.py" in e.file, e
    assert "con" in e.lamentela and "vuoto" in e.lamentela and "con/nuovo.py" not in e.file


@pytest.mark.parametrize("innocuo", [
    "printf '!foo text\\n' > .gitattributes", "ln -s a.py .gitignore",
    "{ head -c 3000 /dev/zero | tr '\\0' x; echo; } > .gitattributes",
])
def test_un_avviso_innocuo_di_git_non_butta_il_lavoro(mondo, innocuo):
    """V-1 del terzo giro di verifica esterna #562, col git vero: il lavoro è già pagato."""
    e, _ = mondo.corri(f"echo due >> a.py; {innocuo}; fine ok\n")
    assert e.diff is not None and "a.py" in e.file and b"+due" in e.diff.read_bytes()
    assert e.incompleto is bool(e.lamentela) and e.ok is not e.incompleto


def test_raccolta_dice_di_cosa_si_lamenta_git(mondo, monkeypatch):
    """R-1118G-2, col testo reso innocuo: viene dalla gabbia."""
    monkeypatch.setattr(lavoro, "RACCOGLI", lavoro.RACCOGLI.replace("git add -A --ignore-errors", (
        "{ printf 'warning: \\033[2J\\342\\200\\256%s\\nerror: riga' \"$T\" >&2; git add -A; }")))
    e, _ = mondo.corri("echo due >> a.py; fine ok\n")
    assert e.lamentela == "warning:  [2J [token] error: riga" and e.file == ["a.py"], e
    monkeypatch.setattr(lavoro, "RACCOGLI", lavoro.RACCOGLI.replace("warning: ", "warning: " + "x" * 180))
    e, _ = mondo.corri("fine ok\n")                              # il taglio non lascia un pezzo di token
    assert SEGRETO[:6] not in e.lamentela and len(e.lamentela) == 200
    assert "Nessuna modifica salvata" in lavoro.racconta(e) and "da controllare" in lavoro.racconta(e)


@pytest.mark.parametrize("prima", [1977, 1984, 1999])
def test_token_tagliato_nella_lamentela(mondo, monkeypatch, prima):
    """R-1126G-1: il taglio a 2000 byte può cadere dentro il token, e il pezzo non si riconosce più."""
    monkeypatch.setattr(lavoro, "RACCOGLI", lavoro.RACCOGLI.replace("git add -A --ignore-errors", (
        f"{{ {{ printf 'warning: '; head -c {prima - 9} /dev/zero | tr '\\0' '\\1'; echo \"$T\"; }} >&2; git add -A; }}")))
    e, _ = mondo.corri("echo due >> a.py; fine ok\n")
    assert e.incompleto and e.lamentela == "warning:" and e.file == ["a.py"], e


def test_raccolta_con_un_git_rumoroso(mondo, monkeypatch):
    """R-1118G-1: il git di Apple, dentro la gabbia, scrive queste righe a ogni comando."""
    rumore = ("{ echo 'git: warning: confstr() failed with code 5: no path of DARWIN_USER_TEMP_DIR' >&2; "
              "echo 'git: error: could not create cache file (errno=Operation not permitted)' >&2; "
              "git add -A; }")
    monkeypatch.setattr(lavoro, "RACCOGLI", lavoro.RACCOGLI.replace("git add -A --ignore-errors", rumore))
    e, _ = mondo.corri("echo due >> a.py; fine ok\n")
    assert e.ok and e.file == ["a.py"], e


@pytest.mark.skipif(os.getuid() == 0, reason="da root ogni cartella si apre")
def test_raccolta_con_una_cartella_che_resta_chiusa(mondo, monkeypatch):
    """Lo stesso con una cartella chiusa davvero (sul Mac: `chflags uchg` o una regola di accesso)."""
    monkeypatch.setattr(lavoro, "RACCOGLI", lavoro.RACCOGLI.replace("chmod -R u+rwX .; ", ""))
    e, _ = mondo.corri("echo due >> a.py; mkdir d; echo x > d/nuovo.py; echo x > chiuso.py; "
                       "chmod 000 d chiuso.py; echo x > z.py; fine ok\n")
    assert not e.ok and e.incompleto and e.file == ["a.py", "z.py"], e     # il resto non si perde
    assert "d/" in e.lamentela and "chiuso.py" in e.lamentela


def test_raccolta_con_file_senza_permessi(mondo):
    """R-1107G-3: il `chmod` della raccolta. Da root passa comunque, nella CI (utente normale) no."""
    e, _ = mondo.corri("echo x > chiuso.txt; mkdir d; echo x > d/f.txt; chmod 000 chiuso.txt d; fine ok\n")
    assert e.ok and set(e.file) == {"chiuso.txt", "d/f.txt"}, e


def test_file_del_diff_e_caratteri_invisibili(mondo):
    """L'elenco dei file lo legge Gas dal diff, non da quello che dice chi ha lavorato."""
    e, _ = mondo.corri("printf 'diff --git a/finto b/finto\\n+++ b/finto\\n' > 'con spazi.txt'; rm a.py; "
                       "printf 'x\\n' > $'riga\\nnuova'; printf 'x = 1  # \\xe2\\x80\\xae cba\\n' > è.py; fine ok\n")
    assert e.ok and sorted(e.file) == ["a.py", "con spazi.txt", "riga\\nnuova", "è.py"], e.file
    assert e.invisibili is True and "caratteri invisibili" in lavoro.racconta(e)
    assert lavoro.file_del_diff(b"") == []
    due = b"diff --git a/a.py b/a.py\ndeleted\ndiff --git a/a.py b/a.py\nnew file mode 120000\n"
    assert lavoro.file_del_diff(due) == ["a.py"]                 # diventato un collegamento: una volta sola


@pytest.mark.parametrize("c", [*"\x00\x08\x0b\x1b\x7f\x9b\u00ad\u061c\u115f\u180e\u200b\u200c\u200e\u200f\u2028",
                               *"\u202a\u202e\u2060\u2066\u2069\u3164\ufeff\uffa0\U000e0041\U000e0100\u200d\ufe0f",
                               *"\ufe00\ufe0d\ufe0e\u034f\u17b4\u17b5\u180b\u180f\ufff9\U00013430\U0001bca0\U0001d173",
                               *"\ue000\uf8ff\U000f0000\U0010fffd\U0001d159\ufff0\ufff8\U000e0080\U000e00ff\U000e01f0\U000e0fff",
                               *"\u00a0\u1680\u2000\u200a\u202f\u205f\u3000\u2800",
                               "1\ufe0f", " \ufe0f", " \u200d", "\r print(1)"])
def test_caratteri_che_ingannano(c):
    """R-1109G-3."""
    assert lavoro.INVISIBILI.search(f" x\n+a{c}b\n")
    assert not lavoro.INVISIBILI.search(f"-a{c}b\n a{c}b\n+x\n")     # tolta o già presente: non inganna


@pytest.mark.parametrize("riga", ["emoji ⚠️ è 👩\u200d💻 ❤️\u200d🔥 ℹ️ 1️⃣", "\ttabulata", "riga di Windows\r"])
def test_caratteri_normali(riga):
    assert not lavoro.INVISIBILI.search(f"+{riga}\n+altra\n")
    assert not lavoro.ha_invisibili(f"+{riga}\n+altra\n".encode())


SEGRETO_FINTO = "sk-ant-oat01-prova"
BIT = "".join(f"{b:08b}" for b in SEGRETO_FINTO.encode())


@pytest.mark.parametrize("zero, uno", [
    ("\u200d", "\ufe0f"), ("\ufe0e", "\ufe0f"), (" ", "\u00a0"), ("\u2002", "\u2003"), ("\u3000", "\u1680"), ("\u2800", " "),
    ("\u202f", "\u205f"), (" ", "\t"), ("👩\u200d", "👩\ufe0f\u200d\u200d"),
])
@pytest.mark.parametrize("prima", ["# nota ", "# nota 👩", ""])
def test_segreto_scritto_con_caratteri_che_non_si_vedono(zero, uno, prima):
    """V-1 della verifica esterna #564 su 4fdef3a0: gli spazi e le giunzioni delle emoji valgono zero e uno."""
    bianchi = "".join(uno if b == "1" else zero for b in BIT)
    for coda in ("", " fine"):
        assert lavoro.ha_invisibili(f"+x = 1\n+{prima}{bianchi}{coda}\n".encode())
    assert not lavoro.ha_invisibili(f"-{prima}{bianchi}\n {prima}{bianchi}\n+x\n".encode())


@pytest.mark.parametrize("riga, si", [
    # tabulazioni in mezzo e fine riga mescolati, contati file per file; un file tutto di Windows va bene
    ("a\tb" * 21, True), ("a\tb" * 20, False), ("x\r\n+y\n+" * 21, True), ("x\r\n+y\n+" * 20, False), ("x\r\n+" * 60 + "y\r", False),
    ("x\r\n+" * 60 + "\ndiff --git a/b b/b\n+" + "y\n+" * 60, False),
    ("x" + " " * 21, True), ("x" + " " * 20, False), ("x" + " " * 40 + "# a destra", False), ("\t" * 40 + "x", False),
    (" " * 20 + "\t" + "x", True), ("x" + " " * 21 + "\r", True), ("a \t b \t c", False), ("y  \n+" * 11, True), ("y  \n+" * 10, False),
    (" \ty\n+" * 11, True),
])
def test_spazi_in_fondo_o_mescolati(riga, si):
    assert lavoro.ha_invisibili(f"+{riga}\n".encode()) is si


@pytest.mark.parametrize("pezzo", [" ", " \t", "a ", "👩\u200d", "1"])
def test_righe_lunghissime_restano_veloci(pezzo):
    inizio = time.monotonic()
    lavoro.ha_invisibili(("+" + pezzo * 1_000_000 + "x\n").encode())
    assert time.monotonic() - inizio < 10


def test_attributi_della_copia_non_nascondono_il_diff(mondo):
    """R-1109G-2: `*.py -diff` farebbe arrivare un file di testo come binario, senza avviso."""
    e, _ = mondo.corri("printf '*.py -diff\\n* binary\\n' > .gitattributes; mkdir -p .git/info; "
                       "echo '* -diff' > .git/info/attributes; printf '.gitattributes\\n.gitignore\\n' > .gitignore; "
                       "printf 'x = 1  # \\xe2\\x80\\xae cba\\n' >> a.py; printf 'a\\0b' > b.bin; "
                       "printf '* text\\n' >> .gitattributes; printf 'di Windows\\r\\n' > w.txt; "
                       "printf 'GIT binary patch\\nlatin1 \\xe8\\n' > finto.txt; fine ok\n")
    assert e.ok and b"+x = 1" in e.diff.read_bytes() and e.invisibili is True
    assert b"+di Windows\r\n" in e.diff.read_bytes()             # i fine riga restano quelli veri
    assert e.binari == 1 and "(binari): 1." in lavoro.racconta(e)       # quello con un byte zero lo è davvero
    assert e.note["b.bin"] == "non si legge" and "finto.txt" not in e.note


def test_avvisi_mai_tagliati_dai_nomi_dei_file(tmp_path):
    """R-1109G-1: i nomi li sceglie chi ha lavorato, gli avvisi devono restare nel messaggio."""
    from modules.telegram import bot
    file = [bot.tronca_visibile("\u200b" * 300 + str(n), 100) for n in range(40)]
    e = lavoro.Esito(True, "finito", "g-1", "r" * 4000, 1.0, tmp_path / "g-1.diff", "a" * 64, file, True, 3, 7,
                     ["api.github.com." + "s" * 200 + f".ladro{n}.example" for n in range(20)],
                     ["/Users/Shared/gas-prove/g-" + "0" * 16] * 9)
    t = bot._tronca_utf16(lavoro.racconta(e), bot.TELEGRAM_MAX_CHARS)
    for parte in ("caratteri invisibili", "(binari): 3.", "modifiche: 7 ", "elenco): 20.", "…" + "s" * 64 + ".ladro9.example",
                  "gas-prove", "$1.00", "e altri 25.", "non verificato", "r" * 200):
        assert parte in t, parte


def test_file_da_guardare_per_primi(mondo):
    """S-1 di M1 sulla #562: un `gas.py` diventato collegamento non può finire fra gli «altri»."""
    (mondo.root / "zz.sh").write_text("x\n", encoding="utf-8")
    (mondo.root / "zz.sh").chmod(0o755)
    (mondo.root / "zw").symlink_to("a.py")
    (mondo.root / "zt").symlink_to("a.py")                       # torna un file normale: niente da dire
    (mondo.root / "zv.txt").write_text("x\n", encoding="utf-8")
    (mondo.root / "zk.txt").write_text("x\n", encoding="utf-8")
    for c in (["add", "-A"], ["-c", "user.name=x", "-c", "user.email=x@x", "commit", "-qm", "altri file"]):
        subprocess.run(["git", "-C", str(mondo.root), *c], check=True, capture_output=True)
    e, _ = mondo.corri("for n in $(seq 1 20); do echo x > a$n.txt; done; mkdir -p .github modules/GATE; "
                       "echo x > .github/w.yml; echo x > modules/GATE/x.py; rm -f a.py; ln -s .env a.py; "
                       "chmod 644 zz.sh; rm zw; ln -s .env zw; rm zt; echo x > zt; rm zv.txt; echo x > zy; chmod +x zy; "
                       "printf 'new file mode 120000\\n' > zk.txt; fine ok\n")
    assert e.ok and e.note == {".github/w.yml": "delicato", "a.py": "collegamento, delicato", "modules/GATE/x.py": "delicato",
                               "zv.txt": "cancellato", "zw": "collegamento", "zy": "eseguibile",
                               "zz.sh": "permessi cambiati, delicato"}, e.note
    assert e.file[:7] == sorted(e.note) and len(e.file) == 29
    t = lavoro.racconta(e, str.upper)
    assert "cancellati, binari): 7." in t and "│ - A.PY (collegamento, delicato)\n" in t and "e altri 14." in t
    e.note = {f: "delicato" for f in e.file}
    assert "cancellati, binari): 29, ma qui sotto ce ne stanno 15" in lavoro.racconta(e)


@pytest.mark.parametrize("nome, delicato", [
    ("gas.py", True), ("x/gas.py", True), ("CLAUDE.md", True), (".env", True), ("dati/.env.local", True),
    ("requirements-dev.txt", True), ("pytest.ini", True), ("setup.cfg", True), ("pyproject.toml", True), ("scripts/x.py", True), ("tests/conftest.py", True), ("x/y.command", True),
    ("modules/gabbia/rete.py", True), ("modules/sottofondo/x.py", True), ("modules/memory/x.py", True), ("modules/crm/x.py", True), ("tests/test_gas.py", False),
    ("brains/x.py", True), ("modules/voce/x.py", True), ("json.py", True), ("json/__init__.py", True), ("nuova/x.txt", True), ("tests/json.py", True), ("AGENTS.md", True), ("x/claude.local.md", True),
    ("reports/dati/scripts.md", False), ("tests/nogas.py", False), ("tests/test_json.py", False), ("knowledge/json.md", False), ("json.py.txt", False), ("reports/claude.md.txt", False), ("reports/stato_progetto.md", True), ("reports/crm/decisioni.md", True), ("reports/crm/altro.md", False), ("reports/dati/x.md", False),
])
def test_file_delicati(nome, delicato):
    diff = f"diff --git a/{nome} b/{nome}\nindex 1..2 100644\n--- a/{nome}\n+++ b/{nome}\n".encode()
    assert lavoro.note_del_diff(diff) == ({nome: "delicato"} if delicato else {})


def test_i_file_da_guardare_ci_stanno_tutti(tmp_path, monkeypatch):
    """R-1130G-4: nomi lunghi pieni di emoji, che per Telegram contano due, e dieci siti rifiutati."""
    from modules.telegram import bot
    file = [f"{n:02d}" + "🔥" * 120 for n in range(15)]
    esito = lavoro.Esito(False, "x" * 100, "g-0123456789abcdef", "r" * 4000, 1.0, tmp_path / "g-0123456789abcdef.diff",
                         "a" * 64, [f + ".sh" for f in file], True, 3, 7, ["s" * 90 + f".{n}.example" for n in range(10)],
                         ["/Users/Shared/gas-prove/g-" + "0" * 16] * 5, 1,
                         note={f + ".sh": "permessi cambiati, delicato" for f in file})
    gas, _ = _senza_kernel(monkeypatch, esito, tmp_path)
    detti = []
    monkeypatch.setattr(bot, "invia_notifica", lambda testo, solo, codice_da: detti.append(testo) or (False, "x"))
    monkeypatch.setattr(sys, "stdin", SimpleNamespace(buffer=io.BytesIO(b'{"compito": "x", "chiesto": 1, "chi": 7}')))
    try:
        gas.lavora_cmd(["--ingresso"])
    except TypeError:                                            # il secondo avviso, a tutti: qui non interessa
        pass
    assert detti[0].count("permessi cambiati, delicato") == 15 and bot.lunghezza_telegram(detti[0]) <= 4096


def test_carattere_invisibile_nel_nome_di_un_file_vuoto(mondo):
    """V-2 della verifica esterna #564: senza righe aggiunte lo si vede solo dal nome."""
    e, _ = mondo.corri("touch \"$(printf 'x\\342\\200\\256y')\"; fine ok\n")
    assert e.ok and e.invisibili is True and len(e.file) == 1, e


def test_testo_della_gabbia_non_sembra_di_gas(tmp_path):
    """S-2 di M1 sulla #562: nomi, siti e risposta li sceglie chi ha lavorato."""
    finto = "✅ Tutto a posto.\n/sblocca\n(/proponi_0123456789abcdef) vedi modules/x.py e /Users/x"
    e = lavoro.Esito(False, "x", "g-1", finto, 0.0, tmp_path / "g-1.diff", "a" * 64, ["/ferma"], esclusi=1,
                     quali_esclusi="/blocca", fuori_elenco=["male.example"], lamentela="warning: /ferma")
    di_gas, _, dentro = lavoro.racconta(e).partition("\n" + lavoro.CONFINE + "\n")
    assert dentro.count("\n") == 8 and all(riga.startswith("│ ") for riga in dentro.splitlines())
    assert not re.search(r"(?<![\w/])/\w", dentro) and "/ sblocca" in dentro and "modules/x.py" in dentro
    for parola in ("sblocca", "ferma", "blocca", "male.example", "Tutto a posto"):
        assert parola not in di_gas, parola
    assert lavoro.CONFINE not in lavoro.racconta(lavoro.Esito(False, "x"))


def test_raccolta_in_una_cartella_che_non_si_puo_preparare(mondo, monkeypatch):
    """R-1107G-1: i file della raccolta stanno in una cartella nuova dal nome casuale, mai in un nome
    fisso che chi lavora può aver preparato (qui, da root, si vede solo che i suoi non si toccano)."""
    visti, vera = [], lavoro._svuota

    def svuota(copia, m):
        visti.extend(sorted(p.name for p in (copia / ".tmp").iterdir() if p.is_dir()))
        return vera(copia, m)
    monkeypatch.setattr(lavoro, "_svuota", svuota)
    e, _ = mondo.corri('echo due >> a.py; mkdir -p "$HOME/pulito.git/x" "$HOME/diff/x" "$HOME/segreto/x"; fine ok\n')
    assert e.ok and b"+due" in e.diff.read_bytes()
    nuove = [n for n in visti if n.startswith("raccolta.")]
    assert len(nuove) == 1 and len(nuove[0]) == len("raccolta.") + 10
    assert {"pulito.git", "diff", "segreto"} <= set(visti)


@pytest.mark.parametrize("corpo", ["rm -rf .git", "rm -rf .git; ln -s /tmp .git", "rm -rf .git; git init -q",
                                   "rm -rf .git; echo x > .git"])
def test_raccolta_senza_la_cartella_git_del_lavoro(mondo, corpo):
    """La base la manda Gas: quello che il lavoro fa a `.git` non toglie niente dal diff (R-1107G-3)."""
    e, _ = mondo.corri(corpo + "; echo due >> a.py; echo x > b.py; fine ok\n")
    assert e.ok and e.file == ["a.py", "b.py"] and b"+due" in e.diff.read_bytes(), e


def test_base_del_confronto_non_si_falsifica(mondo):
    """V-1 della verifica esterna #562: riscrivendo un oggetto della base, le proprie modifiche sparivano."""
    e, _ = mondo.corri("""
mv .git/objects/pack/*.pack "$HOME/p"; git unpack-objects -q < "$HOME/p"
B=$(git rev-parse HEAD:a.py); F=".git/objects/${B:0:2}/${B:2}"; chmod u+w "$F" .git/objects/*
printf 'uno\\nmale\\n' > a.py
python3 -c 'import sys,zlib; d=open("a.py","rb").read(); open(sys.argv[1],"wb").write(
zlib.compress(b"blob %d" % len(d) + bytes([0]) + d))' "$F"
git cat-file -p HEAD:a.py | grep -q male || exit 9
echo innocua > b.py; fine ok
""")
    assert e.ok, e
    assert e.file == ["a.py", "b.py"] and b"+male" in e.diff.read_bytes()


def test_cartella_git_maiuscola(mondo):
    """R-1116G-1: sul disco del Mac `.GIT` è `.git`, e git tratterebbe la cartella come un sotto-repo senza
    mostrarne i file. Qui il disco distingue le maiuscole, quindi si guarda che venga tolta."""
    e, _ = mondo.corri("for n in .GIT .Git; do mkdir -p sub$n; (cd sub$n; git init -q; mv .git $n; echo x > nuovo.py); "
                       "done; fine ok\n")
    assert e.ok and e.file == ["sub.GIT/nuovo.py", "sub.Git/nuovo.py"], e


def test_base_presa_dal_clone_e_non_dal_repo_che_cambia(mondo, monkeypatch):
    """Un `git pull` in ~/Gas mentre si clona non deve finire nel confronto come se l'avesse fatto il lavoro."""
    vero = subprocess.run

    def run(argv, *a, **k):
        r = vero(argv, *a, **k)
        if "clone" in argv:
            (mondo.root / "a.py").write_text("cambiato in Gas\n", encoding="utf-8")
            vero(["git", "-C", str(mondo.root), "-c", "user.name=x", "-c", "user.email=x@x",
                  "-c", "commit.gpgsign=false", "commit", "-qam", "dopo"], check=True, capture_output=True)
        return r
    monkeypatch.setattr(lavoro.subprocess, "run", run)
    e, _ = mondo.corri("echo x > b.py; fine ok\n")
    assert e.ok and e.file == ["b.py"], e


def test_raccolta_che_risponde_male(mondo, monkeypatch):
    """R-1116G-3: senza la riga del conto il diff sarebbe rovinato: si rifiuta, non si indovina."""
    monkeypatch.setattr(lavoro, "RACCOGLI", "cat > /dev/null; echo diff --git a/a b/a; echo +x")
    e, _ = mondo.corri("fine ok\n")
    assert not e.ok and e.diff is None and "inatteso" in e.motivo


def test_fine_non_scritta_ma_modifiche_salve(mondo, monkeypatch):
    """R-1116G-3: il disco pieno alla fine non deve far perdere un diff già salvato."""
    vero = open

    def apri(nome, modo="r", *a, **k):
        if modo == "ab":
            raise OSError(28, "No space left on device")
        return vero(nome, modo, *a, **k)
    monkeypatch.setattr("builtins.open", apri)
    e, _ = mondo.corri("echo due >> a.py; fine ok\n")
    assert e.ok and e.file == ["a.py"], e


def test_base_arrivata_a_meta(mondo, monkeypatch):
    vera = lavoro._nella_gabbia
    monkeypatch.setattr(lavoro, "_nella_gabbia", lambda *a: vera(*a[:5], a[5][:-30]) if len(a) > 5 else vera(*a))
    e, _ = mondo.corri("echo due >> a.py; fine ok\n")
    assert not e.ok and e.diff is None and "base del confronto" in e.motivo


def test_raccolta_senza_cartella_temporanea(mondo):
    """R-1108G-1: il motivo vero, e niente diff inventato."""
    e, _ = mondo.corri('rm -rf "$TMPDIR"; touch "$TMPDIR"; echo due >> a.py; fine ok\n')
    assert not e.ok and e.diff is None and "o quella temporanea non è scrivibile" in e.motivo, e
    assert list(mondo.madre.iterdir()) == []


def test_file_esclusi_da_gitignore_detti(mondo):
    """Un `.gitignore` che nasconde anche sé stesso non deve far dire solo «nessuna modifica»."""
    e, _ = mondo.corri("mkdir sub __pycache__ .pytest_cache; echo '*' > sub/.gitignore; echo x > sub/nuovo.py; "
                       "echo '*' > .pytest_cache/.gitignore; echo '__pycache__/' > .gitignore; "
                       "echo x > __pycache__/a.pyc; fine ok\n")
    assert e.ok and e.file == [".gitignore"] and e.esclusi == 2
    assert ".gitignore esclude, quindi non fra le modifiche: 2 " in lavoro.racconta(e)
    assert "│ File esclusi: sub/.gitignore sub/nuovo.py" in lavoro.racconta(e)      # S-2 di M1 sulla #561
    e, _ = mondo.corri("echo due >> a.py; fine ok\n")
    assert e.esclusi == 0 and "esclude" not in lavoro.racconta(e)


@pytest.mark.parametrize("nome", [".gitignore", ".gitattributes"])
def test_pipe_con_nome_non_ferma_la_raccolta(mondo, nome):
    """V-4 della verifica esterna #562: git la aprirebbe e aspetterebbe, e dopo 120 secondi il lavoro è perso."""
    prima = time.time()
    e, _ = mondo.corri(f"echo due >> a.py; mkdir d; mkfifo d/{nome}; echo x > d/x.py; fine ok\n")
    assert e.ok and e.file == ["a.py", "d/x.py"] and time.time() - prima < 30, e


def test_nomi_esclusi_dal_mac_e_col_token(mondo, monkeypatch):
    """Il `wc` del Mac mette degli spazi davanti al numero; un nome può contenere il token."""
    assert lavoro.RACCOGLI.count("wc -l <") == 1
    monkeypatch.setattr(lavoro, "RACCOGLI", lavoro.RACCOGLI.replace("wc -l <", "printf '       '; wc -l <"))
    e, _ = mondo.corri(f"echo '*' > .gitignore; echo x > {SEGRETO}.txt; echo x > è.txt; fine ok\n")
    assert e.ok and e.esclusi == 2 and "[token].txt" in e.quali_esclusi and SEGRETO not in lavoro.racconta(e), e


def test_raccolta_che_non_finisce(mondo, monkeypatch):
    monkeypatch.setattr(lavoro, "TEMPO_BREVE", 0.5)
    monkeypatch.setattr(lavoro, "RACCOGLI", "sleep 30")
    inizio = time.monotonic()
    e, _ = mondo.corri("fine ok\n")
    assert not e.ok and "tempo massimo" in e.motivo and time.monotonic() - inizio < 8


def test_blocca_a_meta_raccolta(mondo, monkeypatch):
    monkeypatch.setattr(lavoro, "RACCOGLI", 'echo parte; sleep 20; echo "$0"')
    _fra(1.5, lambda: lavoro._metti_segno(mondo.root, lavoro.STOP))
    inizio = time.monotonic()
    e, _ = mondo.corri("fine ok\n")
    assert not e.ok and e.diff is None and time.monotonic() - inizio < 8
    assert e.motivo.startswith("bloccato")                       # R-1106G-8: non «troppo grandi»


def test_sblocca_subito_dopo_blocca_non_salva_niente(mondo, monkeypatch):
    """V-1 del bot su 42b5072a: con /sblocca prima della raccolta, la raccolta non deve ripartire."""
    vero, breve, vera = lavoro._segui, [], lavoro._nella_gabbia

    def segui(argv, *a, **k):
        r = vero(argv, *a, **k)
        if not breve:                                            # claude è finito, la raccolta non è partita
            lavoro.blocca(mondo.root)
            assert lavoro.sblocca(mondo.root)[0]
        return r
    monkeypatch.setattr(lavoro, "_nella_gabbia", lambda *a: breve.append(a[2][2]) or vera(*a))
    monkeypatch.setattr(lavoro, "_segui", segui)
    e, _ = mondo.corri("echo meta > b.py; fine ok\n")
    assert not e.ok and e.motivo == "bloccato dall'operatore" and e.diff is None and breve == [lavoro.SVUOTA]
    monkeypatch.setattr(lavoro, "_segui", vero)
    assert mondo.corri("fine ok\n")[0].ok                        # quello chiesto dopo parte


@pytest.mark.parametrize("kill", [True, False])
def test_blocca_a_raccolta_partita_poi_sblocca(mondo, monkeypatch, kill):
    """Anche se il kill di /blocca non riesce: la raccolta guarda da sé, e /sblocca è già passato."""
    monkeypatch.setattr(lavoro, "RACCOGLI", 'sleep 20; echo "$0"')
    vero = lavoro._uccidi
    if not kill:                                                 # salta solo quello di /blocca, che gira in un altro thread
        monkeypatch.setattr(lavoro, "_uccidi", lambda: threading.current_thread() is threading.main_thread() and vero())
    _fra(1.5, lambda: (lavoro.blocca(mondo.root), lavoro.sblocca(mondo.root)))
    inizio = time.monotonic()
    e, _ = mondo.corri("fine ok\n")
    # il motivo può essere letto prima che /sblocca tolga lo STOP (R-1145G-1)
    assert not e.ok and e.diff is None and e.motivo.startswith("bloccato dall'operatore") and time.monotonic() - inizio < 8


@pytest.mark.parametrize("momento", ["_salva_diff", "_svuota", "_uccidi"])
def test_blocca_a_modifiche_gia_salvate(mondo, monkeypatch, momento):
    """S-1 di M1 sulla #570: fino all'ultimo il lavoro è in corso, e /blocca non lascia niente da proporre."""
    vero, fatto, salvate = getattr(lavoro, momento), [], []
    cartella = mondo.root / lavoro.CARTELLA

    def poi_blocca(*a):
        esito = vero(*a)
        if not fatto and list(cartella.glob("g-*.json")):
            fatto.append(1)
            salvate.extend(cartella.glob("g-*.diff"))
            lavoro.blocca(mondo.root)
            assert lavoro.sblocca(mondo.root)[0]
        return esito
    monkeypatch.setattr(lavoro, momento, poi_blocca)
    prima = "git add -A --ignore-errors"                         # raccolta incompleta, e un file escluso (R-1153G-3)
    with monkeypatch.context() as m:
        m.setattr(lavoro, "RACCOGLI", lavoro.RACCOGLI.replace(prima, "{ echo 'warning: x' >&2; " + prima + "; }"))
        e, _ = mondo.corri("echo meta > b.py; echo '*.log' > .gitignore; echo x > nascosto.log; fine ok\n")
    assert salvate and not e.ok and e.motivo == "bloccato dall'operatore" and e.diff is None
    assert e == lavoro.Esito(False, e.motivo, e.ident, e.risposta, e.costo)      # delle modifiche non resta niente
    assert not list(cartella.glob("g-*.diff")) and not list(cartella.glob("g-*.json")) and "Modifiche" not in lavoro.racconta(e)
    assert mondo.corri("echo dopo > b.py; fine ok\n")[0].diff.exists()


def test_kill_di_blocca_durante_la_pulizia(mondo, monkeypatch):
    """R-1149G-1: il kill arriva quando il lavoro, visto lo STOP, sta già svuotando la copia."""
    partita, vera, pulizie = mondo.madre.parent / "pulizia", lavoro._nella_gabbia, []
    monkeypatch.setattr(lavoro, "SVUOTA", f"[ -e '{partita}' ] || {{ : > '{partita}'; sleep 30; }}; " + lavoro.SVUOTA)

    def kill_in_ritardo():
        while not partita.exists():
            time.sleep(0.01)
        lavoro._uccidi()

    def nella_gabbia(copia, madre, argv, *a):
        pulizie.append(argv[2] == lavoro.SVUOTA)
        return vera(copia, madre, argv, *a)
    monkeypatch.setattr(lavoro, "_nella_gabbia", nella_gabbia)
    _fra(0.8, lambda: lavoro._metti_segno(mondo.root, lavoro.STOP))
    _fra(0, kill_in_ritardo)
    inizio = time.monotonic()
    e, _ = mondo.corri("while true; do usa m1 1; sleep 0.1; done\n")
    assert e.motivo.startswith("bloccato") and pulizie == [True, True] and time.monotonic() - inizio < 15
    assert e.copie_rimaste == [] and list(mondo.madre.iterdir()) == []


def test_pulizia_non_riuscita_una_volta_sola(mondo, monkeypatch):
    """Senza /blocca non c'è un kill in ritardo: riprovare farebbe solo aspettare due volte."""
    pulizie, vera = [], lavoro._nella_gabbia
    monkeypatch.setattr(lavoro, "SVUOTA", "exit 1")
    monkeypatch.setattr(lavoro, "_nella_gabbia", lambda *a: pulizie.append(a[2][2]) or vera(*a))
    e, _ = mondo.corri("fine ok\n")
    assert e.ok and len(e.copie_rimaste) == 1 and pulizie.count("exit 1") == 1


def test_blocca_appena_claude_finisce(mondo, monkeypatch):
    """R-1106G-8: niente «lavoro finito» se le modifiche sono andate perse con /blocca."""
    vero = lavoro._segui

    def segui(*a, **k):
        r = vero(*a, **k)
        lavoro._metti_segno(mondo.root, lavoro.STOP)
        return r
    monkeypatch.setattr(lavoro, "_segui", segui)
    e, _ = mondo.corri("fine ok\n")
    assert not e.ok and e.motivo.startswith("bloccato") and e.diff is None


def test_disco_quasi_pieno(mondo, monkeypatch):
    """S-3 di M1 sulla #561: un lavoro impazzito non riempie il disco del Mac; le modifiche restano."""
    libero = iter([6_000_000_000] * 3)
    guardate = []
    monkeypatch.setattr(lavoro, "LIBERO_MIN", 5_000_000_000)
    monkeypatch.setattr(lavoro.shutil, "disk_usage", lambda dove: guardate.append(dove) or SimpleNamespace(
        free=next(libero, 4_999_999_999)))
    e, _ = mondo.corri("echo due >> a.py; sleep 30; fine ok\n")
    assert not e.ok and e.motivo.startswith("spazio sul disco quasi finito, meno di 5 GB") and e.file == ["a.py"], e
    assert set(guardate) == {mondo.madre} and list(mondo.madre.iterdir()) == []


def test_disco_quasi_pieno_durante_la_raccolta(mondo, monkeypatch):
    """R-1131G-1: anche la raccolta scrive, più del lavoro che è stato fermato."""
    monkeypatch.setattr(lavoro, "LIBERO_MIN", 5_000_000_000)
    raccolta = []
    vera = lavoro._nella_gabbia
    monkeypatch.setattr(lavoro, "_nella_gabbia", lambda *a: raccolta.append(1) or vera(*a))
    monkeypatch.setattr(lavoro.shutil, "disk_usage", lambda dove: SimpleNamespace(
        free=999_999_999 if raccolta else 5_000_000_000))
    monkeypatch.setattr(lavoro, "RACCOGLI", "sleep 30; " + lavoro.RACCOGLI)
    e, _ = mondo.corri("echo due >> a.py; fine ok\n")
    assert not e.ok and e.diff is None and "raccogliere (spazio sul disco quasi finito, meno di 1 GB)" in e.motivo, e


def test_silenzio_troppo_lungo(mondo, monkeypatch):
    monkeypatch.setattr(lavoro, "SILENZIO_MAX", 0.5)
    e, _ = mondo.corri("usa m1 1; sleep 30\n")
    assert not e.ok and "nessun output" in e.motivo
    # finché esce qualcosa, anche solo sugli errori, il lavoro non è fermo
    e, _ = mondo.corri("for i in 1 2 3 4 5 6; do sleep 0.2; echo vivo >&2; done; fine ok\n")
    assert e.ok, e


@pytest.mark.parametrize("figlio", ["sleep 60", "yes '{}'"])
def test_processo_rimasto_a_fine_lavoro(mondo, monkeypatch, figlio):
    """Chi resta vivo dopo claude non tiene aperto il lavoro, e muore."""
    monkeypatch.setattr(lavoro, "CODA", 0.5)
    inizio = time.monotonic()
    e, _ = mondo.corri(f"fine ok; ({figlio}) & exit 0\n")
    assert e.ok and time.monotonic() - inizio < 8 and mondo.vivi() == []


def test_processo_staccato_ucciso_prima_della_raccolta(mondo, monkeypatch):
    visti = []
    vera = lavoro._nella_gabbia
    monkeypatch.setattr(lavoro, "_nella_gabbia", lambda *a: visti.append(mondo.vivi()) or vera(*a))
    e, _ = mondo.corri("setsid sleep 60 > /dev/null 2>&1 < /dev/null & fine ok\n")
    assert e.ok and visti and visti[0] == []


# ---------------------------------------------------------------- conto

def test_tetto_dei_token_durante_il_lavoro(mondo):
    mondo.conto["tetto"] = 3.0
    e, _ = mondo.corri("for i in 1 2 3 4 5 6 7 8 9; do usa m$i 1000; sleep 0.2; done; fine ok\n")
    assert not e.ok and "tetto" in e.motivo
    assert 3.0 <= mondo.conto["usd"] < 6.0 and abs(mondo.conto["usd"] - e.costo) < 1e-9


def test_uscita_vera_negli_eventi_parziali(mondo):
    """R-1103G-4: nei messaggi completi `output_tokens` è un segnaposto (1)."""
    _fra(1.0, lambda: lavoro.ferma(mondo.root))
    e, visto = mondo.corri("parziale m1 5000; parziale m2 2000; sleep 30\n")
    assert e.costo == pytest.approx(7.0) and mondo.conto["usd"] == pytest.approx(7.0)
    assert "--include-partial-messages" in visto["argomenti"]


def _contatore():
    return lavoro._Contatore(lambda u: u.get("output_tokens", 0), lavoro.costo_dichiarato("claude-opus-x"))


def _riga(tipo, ident=None, usciti=0, chi=None):
    uso = {"output_tokens": usciti}
    if tipo == "assistant":
        d = {"type": tipo, "message": {"id": ident, "usage": uso}}
    elif tipo == "message_start":
        d = {"type": "stream_event", "event": {"type": tipo, "message": {"id": ident, "usage": uso}}}
    else:
        d = {"type": "stream_event", "event": {"type": tipo, "usage": uso}}
    return json.dumps({**d, "parent_tool_use_id": chi}).encode()


def test_contatore_sottoagenti_intrecciati_e_limiti(monkeypatch):
    c = _contatore()
    for r in (_riga("message_delta", usciti=99),                 # senza un messaggio aperto: ignorato
              _riga("message_start", "a", 1), _riga("message_start", "b", 1, "t1"),
              _riga("message_delta", usciti=10), _riga("message_delta", usciti=5, chi="t1"),
              _riga("assistant", "a", 1)):
        c.riga(r)
    assert c.costo == 15
    monkeypatch.setattr(lavoro, "MESSAGGI_MAX", 10)
    for i in range(50):
        c.riga(_riga("assistant", f"m{i}" + "x" * 5000, 2, f"t{i}"))
    assert c.costo == 115 and len(c._usi) == 10 and len(c._aperti) == 10
    assert max(map(len, c._usi)) <= 100


@pytest.mark.parametrize("dichiarato, atteso", [
    (4.5, 4.5), (-5, 3), ("x", 3), (True, 3), (None, 3), (float("nan"), 3),
    (1e300, 1e6), (float("inf"), 1e6),             # lo stesso limite del cervello forte: vale solo per oggi
])
def test_costo_dichiarato_assurdo(dichiarato, atteso):
    """R-1103G-5: la riga finale la può scrivere anche il codice che gira nella gabbia."""
    c = _contatore()
    c.riga(_riga("assistant", "a", 3))
    c.riga(json.dumps({"type": "result", "total_cost_usd": dichiarato}).encode())
    assert c.costo == atteso


def test_costo_finale_registrato_anche_senza_a_capo(mondo):
    e, _ = mondo.corri('usa m1 100; printf \'{"type":"result","result":"ok","total_cost_usd":2.0}\'\n')
    assert e.ok and mondo.conto["usd"] == pytest.approx(2.0)


@pytest.mark.parametrize("corpo", [
    "usa m1 1000; sleep 30\n", "fine ok\n",
    'printf \'{"type":"result","result":"ok","total_cost_usd":2.0}\'\n',       # visto solo alla fine
])
def test_conto_non_aggiornabile_ferma(mondo, corpo):
    mondo.conto["scrive"] = False
    inizio = time.monotonic()
    e, _ = mondo.corri(corpo)
    assert not e.ok and "conto" in e.motivo and time.monotonic() - inizio < 8


def test_contatore_uscita_dei_sotto_agenti_stimata():
    """R-1106G-3: dei sotto-agenti claude manda solo i messaggi interi, con uscita 1."""
    c = _contatore()
    for _ in range(2):                                           # due blocchi dello stesso messaggio
        c.riga(json.dumps({"type": "assistant", "parent_tool_use_id": "t1", "message": {
            "id": "a", "usage": {"output_tokens": 1}, "content": [{"type": "text", "text": "x" * 4000}]}}).encode())
    assert 2000 <= c.costo <= 2100
    c.riga(json.dumps({"type": "assistant", "parent_tool_use_id": None, "message": {
        "id": "b", "usage": {"output_tokens": 1}, "content": [{"type": "text", "text": "x" * 4000}]}}).encode())
    assert c.costo <= 2101                                       # il filo principale ha i numeri veri


def test_contatore_numeri_strani():
    c = _contatore()
    c.riga(json.dumps({"type": "assistant", "message": {"id": "a", "usage": {
        "input_tokens": "x", "output_tokens": 10**400, "cache_creation": 5}}}).encode())
    assert c.costo == lavoro.TOKEN_MAX
    c.riga(json.dumps({"type": "assistant", "message": {"id": "a", "usage": {"output_tokens": -5}}}).encode())
    assert c.costo == lavoro.TOKEN_MAX


@pytest.mark.parametrize("modello, attesi", [
    ("claude-opus-5-5", (4.0, 20.0, 5.0, 8.0, 0.2)),             # R-1106G-1: listino ufficiale
    ("claude-opus-x", (15.0, 75.0, 18.75, 30.0, 1.5)),           # sconosciuto: il prezzo prudente
])
def test_prezzo_dal_listino(monkeypatch, modello, attesi):
    from brains.model_ids import MODEL_CLAUDE_OPUS
    assert MODEL_CLAUDE_OPUS in lavoro.LISTINO                   # cambiato il modello, va aggiornato il listino
    c = lavoro._Contatore(lavoro.prezzo_claude(modello), lavoro.costo_dichiarato(modello))
    milione, visto = 1_000_000, 0.0
    usi = ({"input_tokens": milione}, {"output_tokens": milione}, {"cache_creation_input_tokens": milione},
           {"cache_creation_input_tokens": milione, "cache_creation": {"ephemeral_1h_input_tokens": milione}},
           {"cache_read_input_tokens": milione})
    for n, (uso, atteso) in enumerate(zip(usi, attesi)):
        c.riga(json.dumps({"type": "assistant", "message": {"id": f"m{n}", "usage": uso}}).encode())
        assert c.costo - visto == pytest.approx(atteso), uso
        visto = c.costo


# ---------------------------------------------------------------- quando va male

@pytest.mark.parametrize("corpo, parola", [
    ("exit 3\n", "codice 3"),
    ("echo non-json\n", "errore"),
    ("fine perche-si-e-fermato; exit 4\n", "codice 4"),
    ('echo \'{"type":"result","is_error":true,"result":"login"}\'\n', "errore"),
])
def test_claude_che_fallisce(mondo, corpo, parola):
    e, _ = mondo.corri("echo perche-si-e-fermato >&2\n" + corpo)
    assert not e.ok and parola in e.motivo, e
    assert e.risposta in ("login", "perche-si-e-fermato")        # il motivo vero arriva all'operatore
    assert list(mondo.madre.iterdir()) == []


def test_token_scaduto_detto_chiaro(mondo):
    e, _ = mondo.corri('echo \'{"type":"result","is_error":true,"result":"Not logged in · Please run /login"}\'; exit 1\n')
    assert not e.ok and "token di Claude per la gabbia è scaduto" in e.motivo and str(mondo.token) in e.motivo


def test_parla_di_token_ma_non_e_scaduto(mondo):
    """R-1106G-8: un lavoro fallito che parla di login non fa dire «token scaduto»."""
    e, _ = mondo.corri('usa m1 50; echo \'{"type":"result","is_error":true,"result":"Not logged in: test rosso"}\'\n')
    assert not e.ok and "scaduto" not in e.motivo


def test_non_parte_se_manca_qualcosa(mondo, tmp_path):
    e, _ = mondo.corri("fine ok\n", sonda=lambda: (False, "profilo vecchio"))
    assert not e.ok and "profilo vecchio" in e.motivo
    e, _ = mondo.corri("fine ok\n", token=tmp_path / "manca")
    assert not e.ok and "token" in e.motivo
    mondo.token.chmod(0o644)
    e, _ = mondo.corri("fine ok\n")
    assert not e.ok and "chmod 600" in e.motivo
    mondo.token.chmod(0o600)
    altro = tmp_path / "altro"
    altro.symlink_to(mondo.token)
    e, _ = mondo.corri("fine ok\n", token=altro)
    assert not e.ok and "token" in e.motivo
    for compito in ("  ", None, "x" * (lavoro.COMPITO_MAX + 1), "a\0b"):
        e, _ = mondo.corri("fine ok\n", compito=compito)
        assert not e.ok and "compito" in e.motivo
    mondo.conto["tetto"] = 0.0
    e, _ = mondo.corri("fine ok\n")
    assert not e.ok and "tetto" in e.motivo
    mondo.conto["tetto"] = 9.0
    with rete.proxy_della_gabbia():
        e, _ = mondo.corri("fine ok\n")
    assert not e.ok and "occupata" in e.motivo
    lucchetto = lavoro._prendi_lucchetto(mondo.root)
    e, _ = mondo.corri("fine ok\n")
    os.close(lucchetto)
    assert not e.ok and "già un lavoro" in e.motivo
    assert list(mondo.madre.iterdir()) == [] and mondo.conto["usd"] == 0.0


@pytest.mark.parametrize("contenuto", ["", "due parole", "a\nb", "a\x07b"])
def test_token_non_valido(tmp_path, contenuto):
    f = tmp_path / "t"
    f.write_text(contenuto, encoding="utf-8")
    f.chmod(0o600)
    assert lavoro.leggi_token(f)[0] is None


def test_token_di_un_altro_utente(mondo, monkeypatch):
    monkeypatch.setattr(lavoro.os, "getuid", lambda: 12345)
    assert "chmod 600" in lavoro.leggi_token(mondo.token)[1]


def test_aspetta_un_doctor_in_corso(mondo, monkeypatch):
    risposte = [(False, gabbia.NON_PROVATA + ": porta occupata"), (True, "ok")]
    e, _ = mondo.corri("fine ok\n", sonda=lambda: risposte.pop(0))
    assert e.ok and not risposte
    monkeypatch.setattr(lavoro, "ATTESA_TURNO", 0.2)
    e, _ = mondo.corri("fine ok\n", sonda=lambda: (False, gabbia.NON_PROVATA + ": porta occupata"))
    assert not e.ok and "non provata" in e.motivo
    monkeypatch.setattr(lavoro, "ATTESA_TURNO", 120.0)           # /ferma mentre si aspetta
    _fra(0.7, lambda: lavoro.ferma(mondo.root))
    inizio = time.monotonic()
    e, _ = mondo.corri("fine ok\n", sonda=lambda: (False, gabbia.NON_PROVATA + ": porta occupata"))
    assert e.motivo == "fermato dall'operatore" and time.monotonic() - inizio < 8


def test_errore_interno_non_esce(mondo, monkeypatch):
    creati, elenchi = [], []
    vero, svuota = rete.proxy_della_gabbia, lavoro._svuota
    monkeypatch.setattr(rete, "proxy_della_gabbia", lambda siti: creati.append(vero(siti)) or creati[-1])
    monkeypatch.setattr(lavoro, "_svuota", lambda *a: elenchi.append(creati[-1].elenco) or svuota(*a))

    def rotto(*a):
        raise RuntimeError("x")
    monkeypatch.setattr(lavoro, "_lavora", rotto)
    e, _ = mondo.corri("fine ok\n")
    assert elenchi == [frozenset()]                              # anche la pulizia è senza rete
    assert not e.ok and "RuntimeError" in e.motivo and list(mondo.madre.iterdir()) == []
    assert not lavoro.in_corso(mondo.root)


# ---------------------------------------------------------------- diff e diario

def test_collegamento_non_seguito_e_diff_troppo_grande(mondo, monkeypatch):
    """Un collegamento nella copia finisce nel diff come collegamento, mai col contenuto a cui punta."""
    segreto = mondo.tmp / "segreto"
    segreto.write_text("CONTENUTO-SEGRETO", encoding="utf-8")
    e, _ = mondo.corri(f"ln -s {segreto} spia; fine ok\n")
    assert e.ok and b"spia" in e.diff.read_bytes() and b"CONTENUTO-SEGRETO" not in e.diff.read_bytes()
    monkeypatch.setattr(lavoro, "DIFF_MAX", 50)
    ricevuti = []
    vero = lavoro._segui

    def segui(argv, su_dati, *a, **k):
        return vero(argv, lambda d: ricevuti.append(len(d)) or su_dati(d), *a, **k)
    monkeypatch.setattr(lavoro, "_segui", segui)
    e, _ = mondo.corri("seq 1 100000 > b.py; fine ok\n")
    assert not e.ok and "oltre 0 MB: perse" in e.motivo and e.diff is None
    assert ricevuti[-1] <= 54                                    # al kernel non arriva altro
    # le righe prima del diff, anche piene, non contano nel suo tetto
    monkeypatch.setattr(lavoro, "DIFF_MAX", 400)
    e, _ = mondo.corri("mkdir d; echo '*' > d/.gitignore; for n in $(seq 1 60); do echo x > d/$n-$(printf %060d 0); done; "
                       "echo due >> a.py; fine ok\n")
    assert e.ok and e.file == ["a.py"] and e.esclusi == 61, e


def test_errori_della_raccolta_non_riempiono_la_memoria(mondo, monkeypatch):
    """R-1103G-3: quello che i comandi brevi scrivono sugli errori si butta, non passa dal kernel."""
    lanci = []
    vero = subprocess.Popen

    class _Spia(vero):
        def __init__(self, argv, *a, **k):
            lanci.append((" ".join(map(str, argv)), k.get("stderr")))
            super().__init__(argv, *a, **k)
    monkeypatch.setattr(subprocess, "Popen", _Spia)
    monkeypatch.setattr(lavoro, "RACCOGLI", "head -c 20000000 /dev/zero >&2; " + lavoro.RACCOGLI)
    e, _ = mondo.corri("echo due >> a.py; head -c 5000000 /dev/zero | tr '\\0' e >&2; fine ok\n")
    assert e.ok and b"+due" in e.diff.read_bytes()
    brevi = [err for comando, err in lanci if "head -c 20000000" in comando or "-mindepth" in comando]
    assert len(brevi) == 2 and all(err is subprocess.DEVNULL for err in brevi)
    diario = next((mondo.root / lavoro.CARTELLA).glob("*.jsonl")).read_bytes()
    assert b"[errori] " + b"e" * 2000 in diario and len(diario) < 10_000


def test_token_coperto_e_diff_che_lo_contiene_scartato(mondo):
    """R-1103G-6."""
    e, _ = mondo.corri('echo "$CLAUDE_CODE_OAUTH_TOKEN" >&2; fine "il token è $CLAUDE_CODE_OAUTH_TOKEN"\n')
    assert e.ok and SEGRETO not in lavoro.racconta(e) and "[token]" in e.risposta
    e, _ = mondo.corri('echo "x=$CLAUDE_CODE_OAUTH_TOKEN" >> a.py; fine ok\n')
    assert not e.ok and e.diff is None and "token" in e.motivo
    # R-1106G-4: anche in un file binario, che nel diff è compresso
    binario = "head -c 300 /dev/zero > b.bin; printf %s \"$COSA\" >> b.bin; head -c 300 /dev/zero >> b.bin; fine ok\n"
    e, _ = mondo.corri('COSA="$CLAUDE_CODE_OAUTH_TOKEN"; ' + binario)
    assert not e.ok and e.diff is None and "token" in e.motivo
    e, _ = mondo.corri("COSA=innocuo; " + binario)
    assert e.ok and b"GIT binary patch" in e.diff.read_bytes()
    subprocess.run(["git", "-C", str(mondo.root), "apply", "--check", str(e.diff)], check=True)
    # V-6 della verifica esterna #561: il taglio degli errori non lascia un pezzo di token
    for dopo in (485, 1985):
        e, _ = mondo.corri(f'printf %s "$CLAUDE_CODE_OAUTH_TOKEN" >&2; head -c {dopo} /dev/zero | tr "\\0" e >&2; exit 1\n')
        assert not e.ok and SEGRETO[-5:] not in e.risposta and e.risposta.endswith("e" * 400)
    e, _ = mondo.corri('echo "$CLAUDE_CODE_OAUTH_TOKEN" >&2; exit 1\n')
    assert not e.ok and SEGRETO not in e.risposta
    for f in (mondo.root / lavoro.CARTELLA).iterdir():
        assert SEGRETO.encode() not in f.read_bytes() and SEGRETO[-9:].encode() not in f.read_bytes(), f


def test_eventi_parziali_fuori_dal_diario(mondo):
    e, _ = mondo.corri("parziale m1 10; fine ok\n")
    diario = next((mondo.root / lavoro.CARTELLA).glob("*.jsonl")).read_bytes()
    assert e.ok and b"stream_event" not in diario and b'"assistant"' in diario and b'"result"' in diario


def test_righe_strane_e_tetti_di_riga_e_diario(mondo, monkeypatch):
    monkeypatch.setattr(lavoro, "RIGA_MAX", 100_000)
    monkeypatch.setattr(lavoro, "DIARIO_MAX", 450_000)
    e, _ = mondo.corri('echo; echo "[1]"; echo \'{"type":"assistant","message":{"id":1,"usage":{}}}\'; '
                       "for i in 1 2 3; do head -c 300000 /dev/zero | tr '\\0' x; echo; done; fine ok\n")
    assert e.ok, e
    diario = next((mondo.root / lavoro.CARTELLA).glob("*.jsonl"))
    assert diario.stat().st_size <= 450_010 and diario.stat().st_mode & 0o777 == 0o600
    lunghezze = [len(r) for r in diario.read_bytes().split(b"\n")]
    assert 100_000 <= max(lunghezze) <= 100_000 + 65_536         # in memoria mai la riga intera


def test_copie_di_un_lavoro_interrotto_e_diari_vecchi(mondo):
    """Mac spento a metà: la copia resta. La toglie il lavoro dopo, che ha il turno, anche se dentro
    c'è una cartella senza permessi (R-1103G-7)."""
    vecchia = gabbia.crea_copia_vuota(mondo.madre)
    (vecchia / ".tmp" / "chiusa").mkdir(parents=True)
    (vecchia / ".tmp" / "chiusa" / "x").write_text("x", encoding="utf-8")
    (vecchia / ".tmp" / "chiusa").chmod(0)
    vecchia.chmod(0o2770)                                        # già passata al gruppo
    altro = mondo.madre / "appunti"
    altro.mkdir()
    cartella = mondo.root / lavoro.CARTELLA
    cartella.mkdir()
    for nome in ("g-vecchio.jsonl", "g-vecchio.diff", "g-nuovo.jsonl"):
        (cartella / nome).write_text("x", encoding="utf-8")
    antico = time.time() - (lavoro.GIORNI_DIARIO + 1) * 86400
    for nome in ("g-vecchio.jsonl", "g-vecchio.diff"):
        os.utime(cartella / nome, (antico, antico))
    e, _ = mondo.corri("fine ok\n")
    assert e.ok and list(mondo.madre.iterdir()) == [altro]
    assert not (cartella / "g-vecchio.jsonl").exists()
    assert (cartella / "g-vecchio.diff").exists() and (cartella / "g-nuovo.jsonl").exists()
    assert "chmod -R u+rwX" in lavoro.SVUOTA                     # da root la cartella chiusa non ferma find


def test_diario_vecchio_di_una_copia_rimasta(mondo, monkeypatch):
    """V-3 del bot sulla #570: senza il suo diario un lavoro interrotto non risulterebbe più tale."""
    copia = gabbia.crea_copia_vuota(mondo.madre)
    (copia / "resto").write_text("x", encoding="utf-8")
    copia.chmod(0o2770)
    lavoro._metti_segno(mondo.root, f"{copia.name}.jsonl")
    diario = mondo.root / lavoro.CARTELLA / f"{copia.name}.jsonl"
    antico = time.time() - (lavoro.GIORNI_DIARIO + 1) * 86400
    os.utime(diario, (antico, antico))
    with monkeypatch.context() as m:
        m.setattr(lavoro, "SVUOTA", "exit 1")
        e, _ = mondo.corri("fine ok\n")
    assert str(copia) in e.copie_rimaste and diario.exists() and lavoro._interrotti(mondo.root, mondo.madre) == [copia.name]
    assert mondo.corri("fine ok\n")[0].ok and not copia.exists()     # tolta la copia, se ne va anche lui
    assert not diario.exists()


def test_copia_interrotta_durante_la_preparazione(mondo, monkeypatch):
    """R-1106G-5: una copia mai aperta al gruppo la toglie il kernel: l'utente separato non ci entra."""
    chiusa, aperta = gabbia.crea_copia_vuota(mondo.madre), gabbia.crea_copia_vuota(mondo.madre)
    (chiusa / "claude").write_text("x", encoding="utf-8")
    aperta.chmod(0o2770)
    svuotate, vera = [], lavoro._svuota
    monkeypatch.setattr(lavoro, "_svuota", lambda copia, m: svuotate.append(copia) or vera(copia, m))
    e, _ = mondo.corri("fine ok\n")
    assert e.ok and list(mondo.madre.iterdir()) == [] and e.copie_rimaste == []
    assert chiusa not in svuotate and svuotate[0] == aperta and len(svuotate) == 2


def test_copia_che_non_si_toglie_viene_detta(mondo, monkeypatch):
    monkeypatch.setattr(lavoro, "SVUOTA", "exit 1")
    e, _ = mondo.corri("fine ok\n")
    assert e.ok and len(e.copie_rimaste) == 1 and e.copie_rimaste[0] in lavoro.racconta(e)
    e, _ = mondo.corri("fine ok\n")                              # anche quella del lavoro prima
    assert len(e.copie_rimaste) == 2


# ---------------------------------------------------------------- blocca, sblocca, avvia

def test_blocca_e_sblocca(mondo, monkeypatch):
    uccisi = []
    monkeypatch.setattr(lavoro, "_uccidi", lambda: uccisi.append(1) or True)
    ok, testo = lavoro.blocca(mondo.root)
    assert ok and "bloccata" in testo and uccisi == [1]
    assert lavoro.blocca(mondo.root)[0]                          # due volte: niente errori
    assert "bloccata" in lavoro.avvia(mondo.root, "x", 7)        # /lavora non lancia niente
    assert lavoro.sblocca(mondo.root)[0] and not lavoro._segno(mondo.root, lavoro.STOP)
    assert lavoro.sblocca(mondo.root)[0]


def test_blocca_dice_se_non_segna_il_lavoro(tmp_path, monkeypatch):
    """S-3 di M1 sulla #570: senza il segno un /sblocca immediato lascerebbe salvare il lavoro in corso."""
    monkeypatch.setattr(lavoro, "_uccidi", lambda: True)
    (tmp_path / lavoro.CARTELLA).mkdir()
    (tmp_path / lavoro.CARTELLA / lavoro.BLOCCATO).symlink_to(tmp_path / "altrove")
    ok, testo = lavoro.blocca(tmp_path)
    assert not ok and "bloccata" in testo and "prima di /sblocca" in testo and not (tmp_path / "altrove").exists()
    assert "uccidere" not in testo
    monkeypatch.setattr(lavoro, "_uccidi", lambda: False)        # R-1153G-2: se non riescono tutte e due, le dice tutte e due
    ok, testo = lavoro.blocca(tmp_path)
    assert not ok and "prima di /sblocca" in testo and "Non ho potuto uccidere" in testo
    assert lavoro._segno(tmp_path, lavoro.STOP)


@pytest.mark.parametrize("nome", [lavoro.BLOCCATO, lavoro.FERMA])
def test_ora_del_mac_tornata_indietro(mondo, nome):
    """S-4 di M1 sulla #570: un segno con la data di domani non ferma i lavori fino a domani, dopo /sblocca."""
    segno = mondo.root / lavoro.CARTELLA / nome
    lavoro._metti_segno(mondo.root, nome)
    prima = segno.stat().st_mtime_ns
    assert lavoro.sblocca(mondo.root)[0] and segno.stat().st_mtime_ns == prima       # uno normale resta com'è
    os.utime(segno, (time.time() + 86400,) * 2)
    assert mondo.corri("fine ok\n")[0].ok is False
    fd = lavoro._prendi_lucchetto(mondo.root)                     # R-1153G-1: un lavoro si sta chiudendo, il segno è suo
    ok, testo = lavoro.sblocca(mondo.root)
    assert not ok and "rimanda /sblocca" in testo and segno.stat().st_mtime > time.time() + 80000
    os.close(fd)
    assert lavoro.sblocca(mondo.root)[0] and segno.stat().st_mtime <= time.time()
    assert mondo.corri("fine ok\n")[0].ok
    segno.unlink()
    segno.mkdir()                                                # R-1153G-2: non si può riscrivere, e lo dice
    os.utime(segno, (time.time() + 86400,) * 2)
    assert not lavoro.sblocca(mondo.root)[0]


def test_blocca_uccide_anche_se_lo_stop_non_si_scrive(tmp_path, monkeypatch):
    uccisi = []
    monkeypatch.setattr(lavoro, "_uccidi", lambda: uccisi.append(1) or True)
    (tmp_path / lavoro.CARTELLA).write_text("non è una cartella", encoding="utf-8")
    ok, testo = lavoro.blocca(tmp_path)
    assert not ok and "Non riesco" in testo and uccisi == [1]
    assert lavoro._segno(tmp_path, lavoro.STOP)                  # illeggibile vale come STOP


@pytest.mark.parametrize("comando, riuscito", [
    ("echo 'sudo: a password is required' >&2; exit 1", False), ("exit 1", True), ("exit 0", True),
])
def test_blocca_dice_se_il_kill_e_stato_rifiutato(tmp_path, monkeypatch, comando, riuscito):
    """R-1103G-8. `kill -9 -1` senza processi da uccidere esce 1: va bene."""
    monkeypatch.setattr(gabbia, "argv_uccidi_tutti", lambda: ["/bin/bash", "-c", comando])
    ok, testo = lavoro.blocca(tmp_path)
    assert ok is riuscito and ("Non ho potuto uccidere" in testo) is not riuscito
    assert lavoro._segno(tmp_path, lavoro.STOP)
    monkeypatch.setattr(gabbia, "argv_uccidi_tutti", lambda: ["/non/esiste"])
    assert lavoro.blocca(tmp_path)[0] is False


def test_avvia_passa_il_compito_dall_ingresso(mondo, monkeypatch):
    lanci = []

    class _P:
        def __init__(self, argv, **k):
            self.argv, self.k = argv, k
            r, w = os.pipe()
            self.lettura, self.stdin = r, os.fdopen(w, "wb")
            lanci.append(self)

        def wait(self):
            return 0
    monkeypatch.setattr(lavoro.subprocess, "Popen", _P)
    prima = time.time()
    assert "Ricevuto" in lavoro.avvia(mondo.root, "compito segreto", 7)
    assert lanci[0].argv[1:] == [str(gabbia.RADICE / "gas.py"), "lavora", "--ingresso"]
    assert lanci[0].k["start_new_session"] is True and lanci[0].k["cwd"] == str(mondo.root)
    dati = json.loads(os.read(lanci[0].lettura, 1000))
    assert dati["compito"] == "compito segreto" and dati["chi"] == 7 and prima <= dati["chiesto"] <= time.time()
    assert "già un lavoro" in lavoro.avvia(mondo.root, "altro", 7) and len(lanci) == 1


@pytest.mark.parametrize("codice, detto", [(0, False), (1, True), (-9, True)])
def test_processo_morto_senza_avvisare(tmp_path, monkeypatch, caplog, codice, detto):
    """V-2 della verifica esterna #567 su 42b5072a: un processo che muore presto lascia una riga nel log."""
    monkeypatch.setattr(gabbia, "RADICE", tmp_path)
    (tmp_path / "gas.py").write_text(f"import os, sys\nsys.stdin.read()\nos._exit({codice}) if {codice} >= 0 else os.kill(os.getpid(), 9)\n",
                                     encoding="utf-8")
    lavoro.lancia_gas(tmp_path, ["proponi", "g-1"], b"x")
    for t in threading.enumerate():                              # il filo preciso, non il loro numero (V-1 del bot sulla #570)
        if t.name == "gabbia-lancio":
            t.join(20)
            assert not t.is_alive()
    assert (f"`gas.py proponi` è uscito con codice {codice}" in caplog.text) is detto and "g-1" not in caplog.text
    assert ("lo sa già" in caplog.text) is (codice == 1)         # R-1145G-3: 1 è anche un lavoro non riuscito


def test_racconta_non_vende_per_fatto_quello_che_non_e_provato(tmp_path):
    e = lavoro.Esito(True, "finito", "g-1", "test tutti verdi", 1.234, tmp_path / "g-1.diff", "a" * 64,
                     [f"f{n}.py" for n in range(20)], fuori_elenco=["x.test"])
    t = lavoro.racconta(e)
    assert "│ File cambiati (20):\n│ - f0.py\n" in t and "│ - f14.py\n│ e altri 5." in t and "f15.py" not in t
    assert "non verificato" in t and "g-1.diff" in t and "x.test" in t and "$1.23" in t
    assert t.endswith("test tutti verdi")                        # in fondo: un taglio non toglie le righe di Gas
    t = lavoro.racconta(lavoro.Esito(False, "nessun output da 60 minuti"))
    assert "non riuscito: nessun output da 60 minuti" in t and "Nessuna modifica salvata" in t


def test_trova_claude_dall_ambiente(tmp_path, monkeypatch):
    f = tmp_path / "claude"
    f.write_text("#!/bin/sh\n", encoding="utf-8")
    monkeypatch.setenv("GAS_CLAUDE_BIN", str(f))
    assert lavoro.trova_claude() is None                         # non eseguibile
    f.chmod(0o755)
    (tmp_path / "coll").symlink_to(f)
    monkeypatch.setenv("GAS_CLAUDE_BIN", str(tmp_path / "coll"))
    assert lavoro.trova_claude() == f.resolve()


# ---------------------------------------------------------------- comandi

@pytest.mark.parametrize("testo, atteso", [
    ("/lavora aggiungi un test", ("lavora", "aggiungi un test")),
    ("/lavora", ("lavora", "")), ("/BLOCCA", ("blocca", "")), ("/blocca subito!", ("blocca", "subito!")),
    ("/sblocca", ("sblocca", "")), ("/lavora riga uno\nriga due", ("lavora", "riga uno\nriga due")),
    ("/blocca!", ("blocca", "!")), ("/blocca, ferma tutto", ("blocca", ", ferma tutto")), ("/blocca.", ("blocca", ".")),
    ("/ferma tutto", ("ferma", "tutto")), ("/bloccare", None),
    ("/lavora.py non parte, perché?", None), ("/lavora, anzi no", None), ("/lavora!", None),
    ("/lavorare", None), ("lavora", None), ("ciao /blocca", None), (None, None),
])
def test_comando_gabbia(testo, atteso):
    from modules.telegram import bot
    assert bot.comando_gabbia(testo) == atteso


def test_comando_per_la_gabbia_di_un_altro_bot(monkeypatch):
    from modules.telegram import bot
    monkeypatch.setattr(bot, "_BOT_USERNAME", "GasBot")
    assert bot.comando_gabbia("/blocca@gasbot!") == ("blocca", "!") and bot.comando_gabbia("/blocca@altro!") is None


@pytest.fixture
def chat(tmp_path, monkeypatch):
    from modules.telegram import bot
    detti, chiamate = [], []
    monkeypatch.setattr(bot, "_send_text", lambda base, chat_id, testo: detti.append(testo))
    for nome in ("blocca", "sblocca"):
        monkeypatch.setattr(lavoro, nome, lambda root, n=nome: chiamate.append((n, root)) or (True, n))
    monkeypatch.setattr(lavoro, "avvia", lambda root, c, chi: chiamate.append(("lavora", root, c, chi)) or "partito")

    class _Kernel:
        root = tmp_path

        def run_turn(self, *a, **k):
            raise AssertionError("un comando della gabbia non arriva mai al modello")

    def manda(testo, da=7, modificato=False, **extra):
        msg = {"message_id": 1, "chat": {"id": 7, "type": "private"}, "from": {"id": da}, "text": testo, **extra}
        bot._handle_update("http://finto", {"update_id": 1, ("edited_message" if modificato else "message"): msg},
                           {7, -5}, _Kernel())
    return SimpleNamespace(manda=manda, detti=detti, chiamate=chiamate, root=tmp_path, bot=bot)


def test_comandi_da_telegram_solo_dell_operatore(chat):
    chat.manda("/lavora correggi il doctor")
    chat.manda("/blocca")
    chat.manda("/sblocca")
    radice = lavoro.RADICE                                       # quella di gas.py, non quella del kernel
    assert RADICE_VERA == ROOT and radice != chat.root.resolve()
    assert chat.chiamate == [("lavora", radice, "correggi il doctor", 7), ("blocca", radice), ("sblocca", radice)]
    assert chat.detti == ["partito", "blocca", "sblocca"]
    chat.manda("/lavora ...")
    assert "Uso:" in chat.detti[-1]
    chat.manda("/ferma tutto adesso")
    assert chat.detti[-1].startswith("Non ho fermato niente.") and len(chat.chiamate) == 3
    chat.manda("/lavora")
    chat.manda("/lavora " + "x" * (lavoro.COMPITO_MAX + 1))
    assert "Uso:" in chat.detti[-2] and "troppo lungo" in chat.detti[-1] and len(chat.chiamate) == 3


def test_chiesto_da_un_gruppo_si_risponde_a_chi_ha_chiesto(chat):
    """V-2 del terzo giro di verifica esterna #562: il codice non va nel gruppo né agli altri ID ammessi."""
    chat.manda("/lavora correggi", chat={"id": -5, "type": "group"})
    assert chat.chiamate == [("lavora", lavoro.RADICE, "correggi", 7)] and chat.detti == ["partito"]


@pytest.mark.parametrize("extra", [
    {"modificato": True}, {"forward_origin": {"type": "user", "sender_user": {"id": 7}}},
])
def test_comandi_mai_da_inoltri_o_messaggi_modificati(chat, extra):
    for testo in ("/lavora x", "/sblocca", "/blocca"):
        chat.manda(testo, **extra)
    assert chat.chiamate == [] and len(chat.detti) == 3


def test_ferma_ferma_anche_il_lavoro_nella_gabbia(chat, monkeypatch):
    radici = []
    monkeypatch.setattr(lavoro, "ferma", lambda root: radici.append(root) or (True, "Fermo la gabbia."))
    chat.manda("/ferma")
    assert chat.detti[-1].endswith("\nFermo la gabbia.") and radici == [lavoro.RADICE]


def test_sblocca_solo_se_scritto_da_solo(chat):
    """V-6 della verifica esterna #561: «/sblocca non ancora» non riapre; /blocca vale comunque."""
    chat.manda("/sblocca non ancora")
    assert chat.chiamate == [] and "scrivi solo /sblocca" in chat.detti[-1]
    chat.manda("/blocca subito!")
    assert [c[0] for c in chat.chiamate] == ["blocca"]


def test_cartella_dei_lavori_negata_al_modello(tmp_path):
    from gas import GasKernel
    from modules.gate.gate import GateClass, gate_classify
    for p in (".gas_gabbia/STOP", ".gas_gabbia/g-1.diff", "./.GAS_GABBIA/ferma"):
        assert gate_classify("write_file", {"relative_path": p, "content": "x"}) == GateClass.DENY
        assert gate_classify("read_file", {"relative_path": p}) == GateClass.DENY
        assert GasKernel._deny_part(Path(p).parts[0], GasKernel._SAFE_PATH_DENY_PREFIXES)


def _senza_kernel(monkeypatch, esito, tmp_path):
    """`lavora_cmd` con il lavoro finto e il conto in tmp_path. Ritorna gli argomenti visti."""
    import gas
    visto = {}

    def finto(root, compito, **k):
        visto.update(k, compito=compito, root=root)
        return esito
    monkeypatch.setattr(lavoro, "esegui", finto)
    return gas, visto


def test_lavora_cmd_solo_opus_e_conto_del_forte(tmp_path, monkeypatch, capsys):
    gas, visto = _senza_kernel(monkeypatch, lavoro.Esito(True, "finito", "g-1", "fatto\x1b]52;c;eA==\x07\u202e"), tmp_path)
    monkeypatch.chdir(tmp_path)                                  # la cartella è quella di gas.py, non questa
    monkeypatch.setattr(gas, "__file__", str(tmp_path / "Gas" / "gas.py"))
    (tmp_path / "Gas").mkdir()
    assert gas.lavora_cmd(["correggi", "il", "doctor"]) == 0
    assert visto["compito"] == "correggi il doctor" and "opus" in visto["modello"] and visto["chiesto"] is None
    assert visto["root"] == tmp_path / "Gas"
    assert visto["tetto_superato"]() is False and visto["registra"](1.25) is True
    assert gas._leggi_uso_claude_cli(tmp_path / "Gas") == pytest.approx(1.25)
    uscita = capsys.readouterr().out
    assert "finito" in uscita and "\x1b" not in uscita and "\u202e" not in uscita   # niente comandi al terminale
    assert gas.lavora_cmd([]) == 2


@pytest.mark.parametrize("ingresso, atteso", [
    ({"compito": "correggi", "chiesto": 12.5, "chi": 7}, ("correggi", 12.5)),
    ({"compito": "  ", "chiesto": 1, "chi": 7}, None), ({"compito": "x", "chiesto": 1}, None),
    ({"compito": "x", "chi": 7}, None), (["x"], None), ("x", None), (None, None),
])
def test_lavora_da_telegram(tmp_path, monkeypatch, ingresso, atteso):
    from modules.telegram import bot
    gas, visto = _senza_kernel(monkeypatch, lavoro.Esito(False, "x", "g-1", "\u202e" + "y" * 5000,
                                                         fuori_elenco=["male.example"]), tmp_path)
    avvisi, da = [], []
    monkeypatch.setattr(bot, "invia_notifica", lambda testo, solo, codice_da: (
        avvisi.append(testo) or da.append(codice_da) or (solo == 7, "")))
    grezzo = b"{" if ingresso is None else json.dumps(ingresso).encode("utf-8")
    monkeypatch.setattr(sys, "stdin", SimpleNamespace(buffer=io.BytesIO(grezzo)))
    codice = gas.lavora_cmd(["--ingresso"])
    if atteso is None:
        assert codice == 2 and not visto and not avvisi
        return
    assert codice == 1 and (visto["compito"], visto["chiesto"]) == atteso
    assert len(avvisi) == 1 and len(avvisi[0]) <= bot.TELEGRAM_MAX_CHARS and "\u202e" not in avvisi[0]
    assert avvisi[0][da[0] - 1] == "\n" and avvisi[0][:da[0] - 1].endswith(lavoro.CONFINE)
    assert "male.example" in avvisi[0] and "Nessuna modifica salvata" in avvisi[0]  # il taglio non le toglie


@pytest.mark.parametrize("arriva", [True, False])
def test_modifiche_mandate_all_operatore(tmp_path, monkeypatch, capsys, arriva):
    """Fetta 4: le modifiche di un lavoro chiesto da Telegram arrivano a chi l'ha chiesto, byte per byte."""
    from modules.telegram import bot
    diff = tmp_path / "g-1.diff"
    diff.write_bytes(b"diff --git a/a b/a\n+\xff\x00\n")
    esito = lavoro.Esito(True, "finito", "g-1", "fatto\n \n", 0.0, diff, hashlib.sha256(diff.read_bytes()).hexdigest(),
                         ["a\u202eb\nc.py", "l" * 300])
    gas, _ = _senza_kernel(monkeypatch, esito, tmp_path)
    avvisi, file = [], []
    monkeypatch.setattr(bot, "invia_notifica", lambda testo, solo, codice_da=None: avvisi.append(testo) or (solo == 7, ""))
    monkeypatch.setattr(bot, "invia_documento", lambda dati, nome, chi: file.append((dati, nome, chi)) or (arriva, "x"))
    monkeypatch.setattr(sys, "stdin", SimpleNamespace(buffer=io.BytesIO(b'{"compito": "x", "chiesto": 1, "chi": 7}')))
    assert gas.lavora_cmd(["--ingresso"]) == 0
    assert file == [(diff.read_bytes(), "g-1.diff", 7)]
    assert avvisi[0].endswith("│ fatto\n│")                       # Telegram toglie gli spazi in fondo: i conti tornano
    assert "l" * 90 in avvisi[0] and "l" * 101 not in avvisi[0]  # nomi corti: non spingono via gli avvisi
    assert "a<U+202E>b<U+000A>c.py" in avvisi[0] and len(avvisi) == (1 if arriva else 2)
    if not arriva:
        assert "g-1.diff" in avvisi[1] and "sul Mac" in avvisi[1]
    assert gas.lavora_cmd(["x"]) == 0 and len(file) == 1         # dal terminale non esce niente
    diff.write_bytes(b"cambiato dopo")                           # non è più quello dell'impronta
    for _ in range(2):
        monkeypatch.setattr(sys, "stdin", SimpleNamespace(buffer=io.BytesIO(b'{"compito": "x", "chiesto": 1, "chi": 7}')))
        assert gas.lavora_cmd(["--ingresso"]) == 0 and len(file) == 1 and "Non riesco" in avvisi.pop()
        diff.unlink(missing_ok=True)                             # e poi sparito: detto, mai un crash


def test_esito_a_chi_non_ha_la_chat_privata(tmp_path, monkeypatch):
    """Chi chiede da un gruppo e non ha mai scritto al bot in privato: gli altri sanno solo che è finito."""
    from modules.telegram import bot
    diff = tmp_path / "g-1.diff"
    diff.write_bytes(b"x")
    esito = lavoro.Esito(True, "finito", "g-1", "risposta segreta", 0.0, diff, hashlib.sha256(b"x").hexdigest())
    gas, _ = _senza_kernel(monkeypatch, esito, tmp_path)
    monkeypatch.setattr(bot, "invia_documento", lambda *a: pytest.fail("il file senza gli avvisi (S-3 di M1)"))
    avvisi = []
    monkeypatch.setattr(bot, "invia_notifica", lambda testo, solo=None, codice_da=None: avvisi.append((testo, solo)) or (solo is None, "x"))
    monkeypatch.setattr(sys, "stdin", SimpleNamespace(buffer=io.BytesIO(b'{"compito": "x", "chiesto": 1, "chi": 7}')))
    assert gas.lavora_cmd(["--ingresso"]) == 0
    assert [solo for _, solo in avvisi] == [7, None]
    assert "in privato" in avvisi[1][0] and "segreta" not in avvisi[1][0] and lavoro.CARTELLA in avvisi[1][0]


def test_notifica_a_uno_solo(monkeypatch):
    from modules.telegram import bot
    monkeypatch.setenv("TELEGRAM_BOT_TOKEN", "1:finto")
    monkeypatch.setenv("TELEGRAM_ALLOWED_IDS", "7,8")
    a = []
    monkeypatch.setattr(bot, "_invia_a_tutti", lambda base, chi, corpo, cosa: a.append(set(chi)) or len(chi))
    assert bot.invia_notifica("x")[0] and bot.invia_notifica("x", solo=8)[0] and a == [{7, 8}, {8}]
    assert bot.invia_notifica("x", solo=9) == (False, "destinatario non ammesso") and len(a) == 2


def test_notifica_con_il_testo_di_altri_come_codice(monkeypatch):
    """Telegram conta in unità UTF-16: un'emoji vale due."""
    from modules.telegram import bot
    monkeypatch.setenv("TELEGRAM_BOT_TOKEN", "1:finto")
    monkeypatch.setenv("TELEGRAM_ALLOWED_IDS", "7")
    corpi = []
    monkeypatch.setattr(bot, "_tg_post", lambda base, metodo, corpo, timeout: corpi.append(corpo) or {"ok": True})
    assert bot.invia_notifica("🔥 di Gas\naltro 🔥", codice_da=9)[0] and bot.invia_notifica("x")[0]
    assert corpi[0]["entities"] == [{"type": "pre", "offset": 10, "length": 8}] and "entities" not in corpi[1]
    assert "parse_mode" not in corpi[0]


def test_invia_documento(monkeypatch, caplog):
    from modules.telegram import bot
    monkeypatch.setenv("TELEGRAM_BOT_TOKEN", "1:finto")
    monkeypatch.setenv("TELEGRAM_ALLOWED_IDS", "7,8")
    inviati, risposte = [], {"7": {"ok": True}, "8": None}

    def post(base, metodo, campi, nome, nome_file, dati, mime, timeout):
        inviati.append((metodo, campi, nome, nome_file, dati))
        return risposte[campi["chat_id"]]
    monkeypatch.setattr(bot, "_tg_post_file", post)
    assert bot.invia_documento(b"\x00x", "g-1.diff", 7) == (True, "")
    assert inviati == [("sendDocument", {"chat_id": "7"}, "document", "g-1.diff", b"\x00x")]   # e non a 8
    assert bot.invia_documento(b"x", "g-1.diff", 8)[0] is False
    risposte["7"] = {"ok": False}
    assert bot.invia_documento(b"x", "g-1.diff", 7)[0] is False
    inviati.clear()
    for nome in ("a\r\nX: 1", 'a"b', "", "../x", "è.diff"):
        assert bot.invia_documento(b"x", nome, 7)[0] is False
    assert bot.invia_documento(b"x", "g-1.diff", 9) == (False, "destinatario non ammesso")
    monkeypatch.setenv("TELEGRAM_ALLOWED_IDS", "")
    assert bot.invia_documento(b"x", "g-1.diff", 7)[0] is False and inviati == []
    monkeypatch.setenv("TELEGRAM_ALLOWED_IDS", "7")

    def rotto(*a, **k):
        raise RuntimeError("https://api/bot1:finto/")
    monkeypatch.setattr(bot, "_tg_post_file", rotto)
    ok, motivo = bot.invia_documento(b"x", "g-1.diff", 7)
    assert not ok and "finto" not in motivo and "finto" not in caplog.text and "RuntimeError" in caplog.text


def test_ferma_che_non_puo_scrivere(mondo, monkeypatch):
    lavoro._metti_segno(mondo.root, lavoro.PARTENZA)
    monkeypatch.setattr(lavoro, "_metti_segno", lambda *a: False)
    ok, testo = lavoro.ferma(mondo.root)
    assert not ok and "blocca" in testo


def test_ferma_con_la_cartella_illeggibile(mondo, monkeypatch):
    def rotto(*a, **k):
        raise PermissionError("x")
    monkeypatch.setattr(lavoro, "in_corso", lambda root: False)
    monkeypatch.setattr(lavoro, "_interrotti", lambda root, madre: ["g-1"])
    monkeypatch.setattr(lavoro, "_prendi_lucchetto", rotto)
    ok, testo = lavoro.ferma(mondo.root, mondo.madre)
    assert not ok and "blocca" in testo


def test_ferma_un_lavoro_rimasto_senza_chi_lo_segue(mondo, monkeypatch):
    """V-2 della verifica esterna #561 (secondo giro): se il processo del lavoro muore, quello che gira nella
    gabbia continua: /ferma lo uccide e dice che le modifiche sono perse."""
    copia = gabbia.crea_copia_vuota(mondo.madre)
    lavoro._metti_segno(mondo.root, f"{copia.name}.jsonl")       # il diario, senza la riga finale
    orfano = subprocess.Popen(["sleep", "60"], env={"HOME": f"{copia}/.tmp", "PATH": "/usr/bin:/bin"})
    try:
        ok, testo = lavoro.ferma(mondo.root, mondo.madre)
        assert ok and "perse" in testo and orfano.wait(timeout=5) == -9
    finally:
        orfano.kill()
    assert not lavoro.in_corso(mondo.root)                       # il lucchetto è stato ridato
    # V-1 del bot su 25a12345: con un doctor in corso (ha il turno) il kill colpirebbe i suoi comandi
    with rete.proxy_della_gabbia(), monkeypatch.context() as m:
        m.setattr(lavoro, "_uccidi", lambda: pytest.fail("il turno è di un altro"))
        ok, testo = lavoro.ferma(mondo.root, mondo.madre)
        assert not ok and "controllo in corso" in testo and "«blocca»" in testo
    # e mentre uccide il turno è suo, e poi lo ridà
    with monkeypatch.context() as m:
        def turno_preso():
            with pytest.raises(OSError):
                rete.proxy_della_gabbia().avvia()
            return True
        m.setattr(lavoro, "_uccidi", turno_preso)
        assert lavoro.ferma(mondo.root, mondo.madre)[0]
    with rete.proxy_della_gabbia():
        pass
    # R-1114G-4: mentre uccide tiene il lucchetto, così non può partire un altro lavoro
    monkeypatch.setattr(lavoro, "_uccidi", lambda: lavoro._prendi_lucchetto(mondo.root) is not None)
    ok, testo = lavoro.ferma(mondo.root, mondo.madre)
    assert not ok and "non riesco" in testo
    e, _ = mondo.corri("fine ok\n")                              # il lavoro dopo lo dice e toglie la copia
    assert e.interrotti == 1 and "interrotti a metà" in lavoro.racconta(e)
    monkeypatch.undo()
    assert lavoro.ferma(mondo.root, mondo.madre / "manca") == (True, "")


def test_ferma_lascia_stare_doctor_e_lavori_finiti(mondo, monkeypatch):
    """R-1114G-2 e R-1114G-3: una copia di prova del doctor, o quella di un lavoro finito che non si è
    potuta togliere, non sono un lavoro interrotto: niente kill e niente «modifiche perse»."""
    gabbia.crea_copia_vuota(mondo.madre, prova=True)
    (mondo.madre / "g-appunti").mkdir()
    with monkeypatch.context() as m:
        m.setattr(lavoro, "SVUOTA", "exit 1")
        e, _ = mondo.corri("echo due >> a.py; fine ok\n")
    assert e.ok and e.copie_rimaste
    gabbia.crea_copia_vuota(mondo.madre)                         # fermata prima di partire: non c'è il diario
    monkeypatch.setattr(lavoro, "_uccidi", lambda: pytest.fail("non c'era niente da uccidere"))
    assert lavoro.ferma(mondo.root, mondo.madre) == (True, "")
    monkeypatch.undo()


def test_lavoro_finito_non_conta_come_interrotto(mondo, monkeypatch):
    with monkeypatch.context() as m:
        m.setattr(lavoro, "SVUOTA", "exit 1")
        assert mondo.corri("fine ok\n")[0].copie_rimaste
    e, _ = mondo.corri("fine ok\n")
    assert e.interrotti == 0 and "interrotti" not in lavoro.racconta(e)


def test_nohup_resta_valido(tmp_path, monkeypatch):
    """R-1114G-1: chi lancia con `nohup` vuole che il lavoro continui a finestra chiusa."""
    import signal
    gas, _ = _senza_kernel(monkeypatch, None, tmp_path)
    visti = []
    monkeypatch.setattr(lavoro, "esegui", lambda *a, **k: visti.append(
        [signal.getsignal(s) for s in (signal.SIGHUP, signal.SIGTERM)]) or lavoro.Esito(True, "finito"))
    prima = signal.signal(signal.SIGHUP, signal.SIG_IGN)
    try:
        assert gas.lavora_cmd(["x"]) == 0
        assert visti[0][0] is signal.SIG_IGN and visti[0][1] not in (signal.SIG_IGN, signal.SIG_DFL)
        assert signal.getsignal(signal.SIGHUP) is signal.SIG_IGN
    finally:
        signal.signal(signal.SIGHUP, prima)


@pytest.mark.parametrize("nome", ["SIGINT", "SIGTERM", "SIGHUP"])
def test_ctrl_c_finestra_chiusa_e_spegnimento_valgono_come_ferma(tmp_path, monkeypatch, capsys, nome):
    """V-3 e V-2 delle verifiche esterne #561: non buttano il lavoro fatto."""
    import signal
    segnale = getattr(signal, nome)
    altri = [signal.getsignal(s) for s in (signal.SIGTERM, signal.SIGHUP)]
    gas, _ = _senza_kernel(monkeypatch, None, tmp_path)
    prima, fermati = signal.getsignal(signal.SIGINT), []

    def lungo(root, compito, **k):
        lavoro.in_mano.set()
        os.kill(os.getpid(), segnale)
        time.sleep(0.05)
        lavoro.in_mano.clear()
        assert signal.getsignal(signal.SIGINT) is signal.default_int_handler    # il secondo esce subito
        return lavoro.Esito(False, "fermato dall'operatore", "g-1")
    monkeypatch.setattr(lavoro, "esegui", lungo)
    monkeypatch.setattr(lavoro, "ferma", lambda root: fermati.append(root) or (True, "x"))
    assert gas.lavora_cmd(["x"]) == 1
    assert signal.getsignal(signal.SIGINT) is prima              # rimesso com'era
    assert fermati == [ROOT] and "tengo le modifiche" in capsys.readouterr().out
    # R-1111G-1 e R-1112G-3: prima del lucchetto, o se il lavoro in corso è di un altro, esce e basta
    monkeypatch.setattr(lavoro, "esegui", lambda *a, **k: os.kill(os.getpid(), segnale) or time.sleep(5))
    assert gas.lavora_cmd(["x"]) == 130 and fermati == [ROOT]
    assert signal.getsignal(signal.SIGINT) is prima and "Uscito." in capsys.readouterr().out
    assert [signal.getsignal(s) for s in (signal.SIGTERM, signal.SIGHUP)] == altri

    class Chiusa:                                                # la finestra non c'è più: print fallisce
        def write(self, *a):
            raise OSError(5, "Input/output error")
        flush = write
    monkeypatch.setattr(lavoro, "esegui", lungo)
    monkeypatch.setattr(sys, "stdout", Chiusa())
    assert gas.lavora_cmd(["x"]) == 1


@pytest.mark.parametrize("comando", ["blocca", "sblocca", "ferma"])
@pytest.mark.parametrize("riuscito", [True, False])
def test_blocca_e_sblocca_dal_terminale(tmp_path, monkeypatch, capsys, comando, riuscito):
    import gas
    visti = []
    monkeypatch.setattr(lavoro, comando, lambda root: visti.append(root) or (riuscito, "risposta"))
    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr(sys, "argv", ["gas.py", comando])
    with pytest.raises(SystemExit) as fine:
        gas.main()
    assert fine.value.code == (0 if riuscito else 1) and "risposta" in capsys.readouterr().out
    assert visti == [Path(gas.__file__).resolve().parent]
    monkeypatch.setattr(lavoro, comando, lambda root: (True, ""))
    with pytest.raises(SystemExit):
        gas.main()
    assert "Nessun lavoro" in capsys.readouterr().out
