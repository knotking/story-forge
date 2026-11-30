"""The local model garden: open models that run on this computer's graphics card.

It answers three questions for the studio: what graphics card is here and how full is it, which open models would
fit on it, and which are downloaded and in use. Text and picture-reading models run through Ollama (https://ollama.com),
kept in the person's home folder and started by the studio on its own port, so nothing needs admin rights:

  ~/.local/share/storyforge/ollama/        the runner (bin/ollama)
  ~/.local/share/storyforge/ollama-models/ the downloaded models
  ~/.config/storyforge/models.json         which model is used for which job

Standard library only. Nothing here sends story text anywhere but to the runner on 127.0.0.1.
"""
import json, os, shutil, subprocess, threading, time, urllib.error, urllib.request

HOME = os.path.expanduser("~/.local/share/storyforge")
RUNNER_DIR = os.path.join(HOME, "ollama")
MODELS_DIR = os.path.join(HOME, "ollama-models")
CHOICES = os.path.expanduser("~/.config/storyforge/models.json")
PORT = int(os.environ.get("STORYFORGE_OLLAMA_PORT", "11435"))
BASE = f"http://127.0.0.1:{PORT}"
RUNNER_URL = "https://ollama.com/download/ollama-linux-amd64.tar.zst"

# What each model is for. "runner": "ollama" can be downloaded and used from the studio; the others are listed so the
# person can see what would fit, but are not wired in yet. `gb` is the download size (corrected from the registry when
# it can be reached); `need` is the graphics memory it takes while running, in GB (None = worked out from the size).
CATALOG = [
    dict(id="gemma4:12b", name="Gemma 4 · 12B", by="Google", job="text", sees=True, gb=7.9, runner="ollama", pick=True,
         note="The newest Gemma. Writes well and can look at pictures. The best all-round fit for a 16 GB card."),
    dict(id="gemma4:e4b", name="Gemma 4 · E4B", by="Google", job="text", sees=True, gb=6.6, runner="ollama",
         note="A lighter Gemma 4 that leaves more of the card free for Blender while it renders."),
    dict(id="gemma3:12b", name="Gemma 3 · 12B", by="Google", job="text", sees=True, gb=8.2, runner="ollama",
         note="The previous Gemma. Dependable and well tested."),
    dict(id="gemma3:4b", name="Gemma 3 · 4B", by="Google", job="text", sees=True, gb=3.4, runner="ollama",
         note="Small and quick. Fine for titles, captions and short rewrites."),
    dict(id="qwen3:14b", name="Qwen 3 · 14B", by="Alibaba", job="text", sees=False, gb=9.3, runner="ollama",
         note="Strong at following instructions and structured answers. Text only."),
    dict(id="phi4-mini", name="Phi-4 mini · 3.8B", by="Microsoft", job="text", sees=False, gb=2.5, runner="ollama",
         note="Very small. Answers almost instantly; simpler writing."),
    dict(id="gpt-oss:20b", name="gpt-oss · 20B", by="OpenAI", job="text", sees=False, gb=14.0, runner="ollama",
         note="A larger reasoning model, slightly bigger than this card's memory: it would run partly on ordinary memory, slowly."),
    dict(id="gemma4:26b", name="Gemma 4 · 26B", by="Google", job="text", sees=True, gb=17.0, runner="ollama",
         note="Better writing, but larger than this card's memory: it would spill into ordinary memory and run slowly."),
    dict(id="gemma4:31b", name="Gemma 4 · 31B", by="Google", job="text", sees=True, gb=19.5, runner="ollama",
         note="The largest Gemma 4. Needs a 24 GB card."),
    dict(id="kokoro", name="Kokoro · 82M", by="Hexgrad", job="voice", gb=0.4, need=1.5, runner=None,
         note="Natural-sounding speech from a tiny model. Would sit beside Piper as a voice engine."),
    dict(id="xtts-v2", name="XTTS v2", by="Coqui", job="voice", gb=1.9, need=4.0, runner=None,
         note="Can copy a voice from a short sample. Its licence does not allow commercial use."),
    dict(id="whisper-large-v3-turbo", name="Whisper large v3 turbo", by="OpenAI", job="hearing", gb=1.6, need=3.0, runner=None,
         note="Turns speech into text: dictation without the browser's cloud service, and words from attached sounds."),
    dict(id="musicgen-medium", name="MusicGen medium", by="Meta", job="music", gb=3.7, need=8.0, runner=None,
         note="Music from a description, with real instrument sounds. Its licence does not allow commercial use."),
    dict(id="stable-audio-open", name="Stable Audio Open", by="Stability AI", job="music", gb=4.9, need=9.0, runner=None,
         note="Music and sound effects from a description, up to about 47 seconds."),
    dict(id="flux1-schnell", name="FLUX.1 schnell", by="Black Forest Labs", job="pictures", gb=12.0, need=13.0, runner=None,
         note="Painted backdrops, posters and textures from a description. Fits with little room to spare."),
    dict(id="sdxl", name="Stable Diffusion XL", by="Stability AI", job="pictures", gb=6.9, need=9.0, runner=None,
         note="Backdrops and textures from a description; lighter than FLUX."),
    dict(id="trellis", name="TRELLIS", by="Microsoft", job="models3d", gb=6.0, need=15.0, runner=None,
         note="A 3D model from one picture. Needs nearly the whole card, so nothing else could run beside it."),
]
JOBS = {"text": "Writing and looking at pictures", "voice": "Voices", "hearing": "Hearing speech", "music": "Music",
        "pictures": "Backdrops and textures", "models3d": "3D models from a picture"}
BY_ID = {m["id"]: m for m in CATALOG}

_pulls = {}          # model id -> {"status", "percent", "done", "error"}
_sizes = {}          # model id -> real download size in GB, from the registry
_lock = threading.Lock()
_proc = None


def gpu():
    """The graphics card: {"name", "total", "used", "free"} in GB, or None when there is no NVIDIA card to ask."""
    exe = shutil.which("nvidia-smi")
    if not exe: return None
    try:
        row = subprocess.run([exe, "--query-gpu=name,memory.total,memory.used,memory.free", "--format=csv,noheader,nounits"],
                             capture_output=True, text=True, timeout=5).stdout.strip().splitlines()[0]
        name, total, used, free = [x.strip() for x in row.split(",")]
        return {"name": name, "total": round(int(total) / 1024, 1), "used": round(int(used) / 1024, 1), "free": round(int(free) / 1024, 1)}
    except Exception:
        return None


def runner_gb():
    """Graphics memory the model runner really holds right now, in GB (the runner's own report can be far too low)."""
    exe_ = shutil.which("nvidia-smi")
    if not exe_: return 0.0
    try:
        rows = subprocess.run([exe_, "--query-compute-apps=name,used_memory", "--format=csv,noheader,nounits"], capture_output=True, text=True, timeout=5).stdout.splitlines()
        return round(sum(int(r.rsplit(",", 1)[1]) for r in rows if "ollama" in r.lower() or "llama-server" in r.lower()) / 1024, 1)
    except Exception:
        return 0.0


def need_gb(m):
    """Graphics memory a model takes while running: its file size plus room for the text it is working on."""
    return m["need"] if m.get("need") else round(_sizes.get(m["id"], m["gb"]) * 1.1 + 1.2, 1)


def fit(m, card):
    """'fits', 'tight' (fits only with most of the card free), 'too_big', or 'unknown' without a card."""
    if not card: return "unknown"
    need = need_gb(m)
    return "fits" if need <= card["total"] * 0.8 else "tight" if need <= card["total"] * 0.97 else "too_big"


def exe():
    p = os.path.join(RUNNER_DIR, "bin", "ollama")
    return p if os.path.isfile(p) else None


def call(path, body=None, timeout=10, method=None):
    req = urllib.request.Request(BASE + path, json.dumps(body).encode() if body is not None else None,
                                 {"Content-Type": "application/json"}, method=method or ("POST" if body is not None else "GET"))
    with urllib.request.urlopen(req, timeout=timeout) as r:
        raw = r.read()
    return json.loads(raw) if raw.strip() else {}


def running():
    try: call("/api/version", timeout=1.5); return True
    except Exception: return False


def start():
    """Start the runner if it is installed and not yet answering. Returns True when it is up."""
    global _proc
    if running(): return True
    if not exe(): return False
    with _lock:
        if _proc is None or _proc.poll() is not None:
            os.makedirs(MODELS_DIR, exist_ok=True)
            env = {**os.environ, "OLLAMA_HOST": f"127.0.0.1:{PORT}", "OLLAMA_MODELS": MODELS_DIR, "OLLAMA_KEEP_ALIVE": "10m"}
            log = open(os.path.join(HOME, "ollama.log"), "ab")
            _proc = subprocess.Popen([exe(), "serve"], env=env, stdout=log, stderr=log, stdin=subprocess.DEVNULL, start_new_session=True)
    for _ in range(40):
        if running(): return True
        time.sleep(0.25)
    return False


def choices(new=None):
    """Which model does which job, e.g. {"helper": "gemma4:12b"}."""
    c = json.load(open(CHOICES)) if os.path.isfile(CHOICES) else {}
    if new is not None:
        c.update(new); c = {k: v for k, v in c.items() if v}
        os.makedirs(os.path.dirname(CHOICES), exist_ok=True); json.dump(c, open(CHOICES, "w"), indent=1)
    return c


def _real_size(mid):
    """Ask the registry how big a model's download is (a few hundred bytes of JSON; no story data is sent)."""
    name, _, tag = mid.partition(":")
    try:
        req = urllib.request.Request(f"https://registry.ollama.ai/v2/library/{name}/manifests/{tag or 'latest'}",
                                     headers={"Accept": "application/vnd.docker.distribution.manifest.v2+json"})
        man = json.load(urllib.request.urlopen(req, timeout=8))
        _sizes[mid] = round(sum(l.get("size", 0) for l in man.get("layers", [])) / 1e9, 1) or BY_ID[mid]["gb"]
    except Exception:
        _sizes.setdefault(mid, BY_ID[mid]["gb"])


def learn_sizes():
    for m in CATALOG:
        if m.get("runner") == "ollama" and m["id"] not in _sizes: _real_size(m["id"])


def view():
    """Everything the garden page shows."""
    card = gpu(); have = {}; loaded = {}; up = running()
    if up:
        try:
            have = {x["name"]: x for x in call("/api/tags").get("models", [])}
            loaded = {x["name"]: x for x in call("/api/ps").get("models", [])}
        except Exception: pass
    def find(d, mid): return d.get(mid) or d.get(mid + ":latest")
    held = runner_gb() if loaded else 0.0; share = held / len(loaded) if loaded else 0.0
    out = []
    for m in CATALOG:
        h = find(have, m["id"]); l = find(loaded, m["id"]); p = _pulls.get(m["id"])
        out.append({**{k: m.get(k) for k in ("id", "name", "by", "job", "note", "sees", "pick")}, "gb": round(h["size"] / 1e9, 1) if h else _sizes.get(m["id"], m["gb"]),
                    "need": need_gb(m), "fit": fit(m, card), "can": m.get("runner") == "ollama", "installed": bool(h),
                    "loaded": bool(l), "vram": max(round(l.get("size_vram", 0) / 1e9, 1), round(share, 1)) if l else 0,
                    "pull": p if p and not p.get("done") else None, "error": (p or {}).get("error")})
    return {"gpu": card, "runner": {"installed": bool(exe()), "running": up}, "jobs": JOBS, "models": out, "use": choices(),
            "disk_free": round(shutil.disk_usage(os.path.expanduser("~")).free / 1e9)}


def pull(mid):
    """Download a model in the background; progress shows up in view()."""
    if mid not in BY_ID or BY_ID[mid].get("runner") != "ollama": raise ValueError("this model cannot be downloaded from the studio yet")
    if not start(): raise RuntimeError("the model runner is not installed on this computer")
    with _lock:
        if _pulls.get(mid) and not _pulls[mid].get("done"): return
        _pulls[mid] = {"status": "starting", "percent": 0, "done": False, "error": ""}

    def work():
        st = _pulls[mid]
        try:
            req = urllib.request.Request(BASE + "/api/pull", json.dumps({"model": mid, "stream": True}).encode(), {"Content-Type": "application/json"})
            with urllib.request.urlopen(req, timeout=3600) as r:
                for line in r:
                    if not line.strip(): continue
                    ev = json.loads(line)
                    if ev.get("error"): raise RuntimeError(ev["error"])
                    st["status"] = ev.get("status", "")
                    if ev.get("total") and ev["total"] > 50e6: st["percent"] = round(100 * ev.get("completed", 0) / ev["total"])
            st["percent"] = 100
            if not choices().get("helper"): choices({"helper": mid})          # the first model downloaded becomes the helper
        except Exception as e:
            st["error"] = str(e)[:300]
        st["done"] = True
    threading.Thread(target=work, daemon=True).start()


def remove(mid):
    if mid not in BY_ID: raise ValueError("unknown model")
    if start(): call("/api/delete", {"model": mid}, method="DELETE")
    if choices().get("helper") == mid: choices({"helper": ""})


def helper():
    """The model used for quick writing jobs, or None when none is downloaded."""
    mid = choices().get("helper")
    if not mid or not exe(): return None
    return mid


def ask(prompt, system=None, images=None, as_json=False, model=None, timeout=180):
    """One question to a local model; returns its answer as text. `images` is a list of base64 strings (for models that see)."""
    mid = model or helper()
    if not mid: raise RuntimeError("no local model is downloaded yet (see the Models tab on the home screen)")
    if not start(): raise RuntimeError("the model runner could not be started")
    msgs = ([{"role": "system", "content": system}] if system else []) + [{"role": "user", "content": prompt, **({"images": images} if images else {})}]
    body = {"model": mid, "messages": msgs, "stream": False, "think": False, "keep_alive": "10m", "options": {"temperature": 0.7}}
    if as_json: body["format"] = "json"
    try:
        r = call("/api/chat", body, timeout=timeout)
    except urllib.error.HTTPError as e:
        detail = e.read().decode(errors="replace")[:300]
        if "think" in detail and "think" in body:                 # a model without a thinking mode: ask again without the switch
            body.pop("think"); r = call("/api/chat", body, timeout=timeout)
        else:
            raise RuntimeError(f"the local model refused the request: {detail}") from None
    return (r.get("message") or {}).get("content", "").strip()
