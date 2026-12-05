"""Voice lines for a story. Engines: `flite` (system library, offline, robotic), `piper` (natural, offline, if installed) and
`elevenlabs` (cloud; needs the person's key in ~/.config/storyforge/elevenlabs_key or ELEVENLABS_API_KEY).

A voice is configured in story.json, e.g.
    "voices": {"narrator": {"engine": "flite", "voice": "rms", "stretch": 1.12},
               "robot":    {"engine": "flite", "voice": "kal16", "pitch": 1.45},
               "host":     {"engine": "piper", "voice": "en_GB-alan-medium"}}
"""
import ctypes, json, os, shutil, subprocess, wave

FLITE_VOICES = ("rms", "slt", "awb", "kal", "kal16")
# Ready-made character voices built from the offline Flite voices by changing speed (stretch) and pitch.
PRESETS = {
    "Narrator (man)": {"engine": "flite", "voice": "rms", "stretch": 1.12, "pitch": 1.0},
    "Woman": {"engine": "flite", "voice": "slt", "stretch": 1.05, "pitch": 1.0},
    "Scottish man": {"engine": "flite", "voice": "awb", "stretch": 1.05, "pitch": 1.0},
    "Robot": {"engine": "flite", "voice": "kal16", "stretch": 1.0, "pitch": 1.45},
    "Child": {"engine": "flite", "voice": "slt", "stretch": 0.95, "pitch": 1.3},
    "Giant": {"engine": "flite", "voice": "rms", "stretch": 1.2, "pitch": 0.72},
    "Old man": {"engine": "flite", "voice": "awb", "stretch": 1.25, "pitch": 0.88},
    "Tiny creature": {"engine": "flite", "voice": "slt", "stretch": 0.9, "pitch": 1.65},
    "Deep robot": {"engine": "flite", "voice": "kal16", "stretch": 1.1, "pitch": 0.8},
}
# Natural voices (need the `piper` command and the named voice downloaded).
PIPER_PRESETS = {
    "Storyteller, British man (natural)": {"engine": "piper", "voice": "en_GB-alan-medium", "stretch": 1.08, "pitch": 1.0},
    "British woman (natural)": {"engine": "piper", "voice": "en_GB-jenny_dioco-medium", "stretch": 1.0, "pitch": 1.0},
    "American woman (natural)": {"engine": "piper", "voice": "en_US-amy-medium", "stretch": 1.0, "pitch": 1.0},
    "American man (natural)": {"engine": "piper", "voice": "en_US-ryan-medium", "stretch": 1.0, "pitch": 1.0},
    "Clear American voice (natural)": {"engine": "piper", "voice": "en_US-lessac-medium", "stretch": 1.0, "pitch": 1.0},
    "Northern English man (natural)": {"engine": "piper", "voice": "en_GB-northern_english_male-medium", "stretch": 1.0, "pitch": 1.0},
    "Child (natural)": {"engine": "piper", "voice": "en_US-amy-medium", "stretch": 0.95, "pitch": 1.28},
    "Little robot (natural)": {"engine": "piper", "voice": "en_US-lessac-medium", "stretch": 0.95, "pitch": 1.4},
    "Giant (natural)": {"engine": "piper", "voice": "en_US-ryan-medium", "stretch": 1.15, "pitch": 0.74},
}


def presets():
    have = set(piper_voices())
    cloud = {f"ElevenLabs: {v['name']}": {"engine": "elevenlabs", "voice": v["name"], "stretch": 1.0, "pitch": 1.0} for v in elevenlabs_voices()[:60]}
    from . import voicefiles                                # the person's own voice library comes first; other languages' voices follow the English ones
    other = {f"{c['name']}: {v['label']} (natural)": {"engine": "piper", "voice": v["voice"], "stretch": 1.0, "pitch": 1.0} for c in voicefiles.catalog() if c["code"] != "en" for v in c["voices"] if v["installed"]}
    return {**voicefiles.presets(), **cloud, **{k: v for k, v in PIPER_PRESETS.items() if v["voice"] in have}, **other, **PRESETS}
_flite = None


def say(text, path, vc):
    """Synthesize one piece of text with a voice config ({"engine", "voice", "stretch", "pitch", ...})."""
    global _flite
    vc = dict(vc); engine = vc.pop("engine", "flite")
    if engine == "flite":
        _flite = _flite or Flite(); _flite.say(text, path, **vc)
    elif engine == "piper":
        piper_say(text, path, **vc)
    elif engine == "elevenlabs":
        elevenlabs_say(text, path, **vc)
    else:
        raise ValueError(f"unknown voice engine {engine!r}")
    return path


class _Voice(ctypes.Structure):
    _fields_ = [("name", ctypes.c_char_p), ("features", ctypes.c_void_p)]


class Flite:
    def __init__(self):
        g = ctypes.RTLD_GLOBAL
        self.lib = ctypes.CDLL("libflite.so.1", mode=g)
        ctypes.CDLL("libflite_usenglish.so.1", mode=g); ctypes.CDLL("libflite_cmulex.so.1", mode=g)
        self.lib.flite_init()
        self.lib.flite_text_to_speech.restype = ctypes.c_float
        self.lib.flite_text_to_speech.argtypes = [ctypes.c_char_p, ctypes.c_void_p, ctypes.c_char_p]
        self.lib.flite_feat_set_float.argtypes = [ctypes.c_void_p, ctypes.c_char_p, ctypes.c_float]
        self.voices = {}

    def say(self, text, path, voice="rms", stretch=1.0, pitch=1.0, **_):
        if voice not in self.voices:
            lib = ctypes.CDLL(f"libflite_cmu_us_{voice}.so.1", mode=ctypes.RTLD_GLOBAL)
            fn = getattr(lib, f"register_cmu_us_{voice}"); fn.restype = ctypes.POINTER(_Voice); fn.argtypes = [ctypes.c_char_p]
            self.voices[voice] = fn(None)
        v = self.voices[voice]
        # a pitch shift is done by resampling, so stretch first to keep the spoken length the same
        self.lib.flite_feat_set_float(v.contents.features, b"duration_stretch", stretch * pitch)
        self.lib.flite_text_to_speech(text.encode(), v, path.encode())
        if pitch != 1.0:
            with wave.open(path, "rb") as w:
                p = w.getparams(); data = w.readframes(p.nframes)
            with wave.open(path, "wb") as w:
                w.setnchannels(p.nchannels); w.setsampwidth(p.sampwidth); w.setframerate(int(p.framerate * pitch)); w.writeframes(data)


PIPER_DIR = os.environ.get("STORYFORGE_PIPER_VOICES") or os.path.expanduser("~/.local/share/storyforge/piper-voices")


def piper_voices():
    """Names of the Piper voices downloaded on this machine."""
    if not shutil.which("piper") or not os.path.isdir(PIPER_DIR):
        return []
    return sorted(f[:-5] for f in os.listdir(PIPER_DIR) if f.endswith(".onnx") and os.path.exists(os.path.join(PIPER_DIR, f + ".json")))


def repitch(path, pitch):
    """Raise or lower a recording's pitch by changing its playback rate."""
    with wave.open(path, "rb") as w:
        p = w.getparams(); data = w.readframes(p.nframes)
    with wave.open(path, "wb") as w:
        w.setnchannels(p.nchannels); w.setsampwidth(p.sampwidth); w.setframerate(int(p.framerate * pitch)); w.writeframes(data)


def piper_say(text, path, voice, stretch=1.0, pitch=1.0, data_dir=None, noise=None, noise_w=None, **_):
    """`noise` (Piper default 0.667) adds variety to the tone and `noise_w` (default 0.8) to the rhythm of speech;
    a little above the defaults (about 0.85 and 1.0) sounds livelier and less flat."""
    exe = shutil.which("piper")
    if not exe:
        raise RuntimeError("voice engine 'piper' requested but the `piper` command is not installed")
    data_dir = data_dir or PIPER_DIR
    if not os.path.exists(os.path.join(data_dir, voice + ".onnx")):
        raise RuntimeError(f"Piper voice {voice!r} is not downloaded (looked in {data_dir}); installed: {', '.join(piper_voices()) or 'none'}")
    cmd = [exe, "-m", voice, "--data-dir", data_dir, "-f", path, "--length-scale", f"{stretch * pitch:.3f}"]
    lively = (["--noise-scale", f"{float(noise):.3f}"] if noise is not None else []) + (["--noise-w", f"{float(noise_w):.3f}"] if noise_w is not None else [])
    if os.path.exists(path): os.remove(path)
    r = subprocess.run(cmd + lively, input=text.encode(), stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    if lively and (r.returncode or not os.path.exists(path)):      # an older Piper without these options: speak plainly instead
        print("[storyforge] this Piper does not accept the liveliness options; speaking plainly: " + r.stdout.decode(errors="replace")[-160:])
        r =subprocess.run(cmd, input=text.encode(), stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    if r.returncode or not os.path.exists(path):
        raise RuntimeError("piper failed: " + r.stdout.decode(errors="replace")[-300:])
    if pitch != 1.0:
        repitch(path, pitch)


ELEVEN_KEY_FILE = os.path.expanduser("~/.config/storyforge/elevenlabs_key")
ELEVEN_CACHE = os.path.expanduser("~/.cache/storyforge/elevenlabs")
_eleven = {"at": 0.0, "voices": [], "error": ""}


def elevenlabs_key():
    """The person's ElevenLabs key: the ELEVENLABS_API_KEY environment variable, or the first line of
    ~/.config/storyforge/elevenlabs_key (a file only they write; it is never shown, logged or committed)."""
    key = os.environ.get("ELEVENLABS_API_KEY", "").strip()
    if not key and os.path.isfile(ELEVEN_KEY_FILE):
        key = (open(ELEVEN_KEY_FILE).read().strip().splitlines() or [""])[0].strip()
    return key


def _eleven_call(url, body=None, timeout=120, form=None):
    """One request to ElevenLabs. `body` is sent as JSON; `form` as an upload: [(field, value)] where a value is text or (file name, bytes)."""
    import urllib.request, urllib.error, uuid
    key = elevenlabs_key()
    if not key: raise RuntimeError("ElevenLabs is not set up: put your key in ~/.config/storyforge/elevenlabs_key")
    data = json.dumps(body).encode() if body is not None else None; kind = "application/json"
    if form is not None:
        edge = uuid.uuid4().hex; kind = "multipart/form-data; boundary=" + edge; data = b""
        for field, v in form:
            head = f'--{edge}\r\nContent-Disposition: form-data; name="{field}"'
            if isinstance(v, tuple): data += (head + f'; filename="{v[0]}"\r\nContent-Type: audio/wav\r\n\r\n').encode() + v[1] + b"\r\n"
            else: data += (head + "\r\n\r\n" + str(v) + "\r\n").encode()
        data += f"--{edge}--\r\n".encode()
    req = urllib.request.Request(url, data, {"xi-api-key": key, "Content-Type": kind})
    try:
        return urllib.request.urlopen(req, timeout=timeout).read()
    except urllib.error.HTTPError as e:
        try: d = json.loads(e.read().decode(errors="replace")).get("detail"); why = (d.get("message") or d.get("status")) if isinstance(d, dict) else str(d)
        except Exception: why = ""
        hint = {401: "the key was not accepted", 402: "the account has no credit left for this", 429: "too many requests or the monthly quota is used up"}.get(e.code, "")
        raise RuntimeError(f"ElevenLabs refused the request ({e.code}{', ' + hint if hint else ''}){': ' + str(why)[:200] if why else ''}") from None
    except urllib.error.URLError as e:
        raise RuntimeError(f"ElevenLabs could not be reached ({e.reason})") from None


def elevenlabs_voices(fresh=False):
    """The voices in the person's ElevenLabs account as [{"id", "name"}], or [] when no key is set or the list cannot be
    fetched (the reason is then in elevenlabs_problem()). Remembered for ten minutes."""
    import time
    if not elevenlabs_key():
        _eleven.update(voices=[], error=""); return []
    if not fresh and time.time() - _eleven["at"] < 600: return _eleven["voices"]
    out = []; token = None; _eleven["at"] = time.time()
    try:
        for _ in range(5):
            d = json.loads(_eleven_call("https://api.elevenlabs.io/v2/voices?page_size=100" + (f"&next_page_token={token}" if token else ""), timeout=20))
            out += [{"id": v["voice_id"], "name": v.get("name") or v["voice_id"]} for v in d.get("voices", [])]
            token = d.get("next_page_token")
            if not d.get("has_more") or not token: break
        _eleven.update(voices=sorted(out, key=lambda v: v["name"].lower()), error="")
    except Exception as e:
        _eleven.update(voices=[], error=str(e))
    return _eleven["voices"]


def elevenlabs_problem():
    return _eleven["error"]


def elevenlabs_say(text, path, voice, model="eleven_multilingual_v2", pitch=1.0, stretch=1.0, **_):
    """Cloud voices from ElevenLabs. `voice` is a voice name or id from the person's account. The text is sent to ElevenLabs
    and uses their credits, so each spoken line is kept in a cache and only made again when its words or voice change."""
    import hashlib, shutil as _sh
    vid = next((v["id"] for v in elevenlabs_voices() if voice in (v["id"], v["name"])), voice)
    speed = round(max(0.7, min(1.2, 1.0 / (stretch or 1.0))), 2)
    tag = hashlib.sha256(json.dumps([text, vid, model, speed]).encode()).hexdigest()[:32]; kept = os.path.join(ELEVEN_CACHE, tag + ".wav")
    if os.path.isfile(kept):
        _sh.copyfile(kept, path)
    else:
        body = {"text": text, "model_id": model}
        if speed != 1.0: body["voice_settings"] = {"speed": speed}
        pcm = _eleven_call(f"https://api.elevenlabs.io/v1/text-to-speech/{vid}?output_format=pcm_22050", body)
        if len(pcm) < 200: raise RuntimeError("ElevenLabs returned no sound for this line")
        with wave.open(path, "wb") as w:
            w.setnchannels(1); w.setsampwidth(2); w.setframerate(22050); w.writeframes(pcm[:len(pcm) // 2 * 2])
        os.makedirs(ELEVEN_CACHE, exist_ok=True); _sh.copyfile(path, kept)
    if pitch != 1.0: repitch(path, pitch)


# ---- ElevenLabs beyond reading lines: a voice made to order for a character. Each of these uses the person's ElevenLabs account
# (credits, and a place among their voices), so the studio only calls them when the person presses the button for it.

def elevenlabs_design(description, text=""):
    """Voices invented from a description ("a gruff old sea captain, slow and warm"). Returns [{"id", "file", "seconds"}]: a few
    tries to listen to, kept as MP3 files in the cache. Nothing is added to the account until elevenlabs_keep(id, ...)."""
    import base64
    description = " ".join(str(description).split())
    if len(description) < 20: raise ValueError("describe the voice in a sentence: who is speaking, their age, accent and manner")
    body = {"voice_description": description[:1000]}
    if 100 <= len(text or "") <= 1000: body["text"] = text
    else: body["auto_generate_text"] = True
    d = json.loads(_eleven_call("https://api.elevenlabs.io/v1/text-to-voice/design", body, timeout=180)); out = []
    os.makedirs(os.path.join(ELEVEN_CACHE, "design"), exist_ok=True)
    for p in d.get("previews", []):
        gid = "".join(c for c in str(p.get("generated_voice_id", "")) if c.isalnum())[:64]
        if not gid or not p.get("audio_base_64"): continue
        f = os.path.join(ELEVEN_CACHE, "design", gid + ".mp3"); open(f, "wb").write(base64.b64decode(p["audio_base_64"]))
        out.append({"id": gid, "file": f, "seconds": p.get("duration_secs")})
    if not out: raise RuntimeError("ElevenLabs returned no voices for that description")
    return out


def elevenlabs_keep(generated_id, name, description):
    """Add a designed voice to the person's ElevenLabs account under `name`. Returns its voice id, ready for {"engine": "elevenlabs", "voice": id}."""
    d = json.loads(_eleven_call("https://api.elevenlabs.io/v1/text-to-voice", {"voice_name": str(name)[:80], "voice_description": " ".join(str(description).split())[:1000],
                                                                             "generated_voice_id": generated_id}))
    _eleven["at"] = 0.0
    return d["voice_id"]


def elevenlabs_clone(name, wavs, description=""):
    """An instant copy of a real voice from recordings (paths of WAV files; a minute or more of clean speech works best), added to the
    person's account. Only for the person's own voice or one they have permission to copy: the studio asks them to confirm that first."""
    form = [("name", str(name)[:80])] + ([("description", str(description)[:500])] if description else [])
    for w in wavs: form.append(("files", (os.path.basename(w), open(w, "rb").read())))
    if len(form) < 2 or not any(isinstance(v, tuple) for _, v in form): raise ValueError("choose at least one recording of the voice")
    d = json.loads(_eleven_call("https://api.elevenlabs.io/v1/voices/add", form=form, timeout=300))
    _eleven["at"] = 0.0
    return d["voice_id"]


def elevenlabs_shared(search="", page_size=12):
    """Voices other people share in the ElevenLabs voice library, matching the search words: [{"id", "owner", "name", "description", "preview", "free"}]."""
    import urllib.parse
    q = urllib.parse.urlencode({"page_size": max(1, min(30, int(page_size))), **({"search": str(search)[:80]} if search else {"featured": "true"})})
    d = json.loads(_eleven_call("https://api.elevenlabs.io/v1/shared-voices?" + q, timeout=30))
    return [{"id": v["voice_id"], "owner": v["public_owner_id"], "name": v.get("name") or v["voice_id"], "description": (v.get("description") or "")[:200],
             "about": ", ".join(x for x in (v.get("gender"), v.get("age"), v.get("accent"), v.get("use_case")) if x), "preview": v.get("preview_url"),
             "free": bool(v.get("free_users_allowed"))} for v in d.get("voices", [])]


def elevenlabs_add_shared(owner, voice_id, name):
    """Add a voice from the shared library to the person's account. Returns its voice id there."""
    ok = lambda x: "".join(c for c in str(x) if c.isalnum())[:80]
    d = json.loads(_eleven_call(f"https://api.elevenlabs.io/v1/voices/add/{ok(owner)}/{ok(voice_id)}", {"new_name": str(name)[:80]}, timeout=60))
    _eleven["at"] = 0.0
    return d["voice_id"]


def seconds(path):
    with wave.open(path, "rb") as w:
        return w.getnframes() / w.getframerate()


def make_voices(cfg, out_dir, base="."):
    """Synthesize every line of a story config. Returns the manifest (also written to out_dir/manifest.json).
    A line with "file": "sounds/x.wav" (a recording, relative to the story folder `base`) is used as it is instead."""
    import shutil
    os.makedirs(out_dir, exist_ok=True); manifest = []
    for line in cfg["lines"]:
        if line["voice"] not in cfg["voices"]:
            raise KeyError(f"line {line['id']!r} uses voice {line['voice']!r}, which is not defined under \"voices\"")
        path = os.path.join(out_dir, line["id"] + ".wav")
        if line.get("file"):
            src = os.path.join(base, line["file"])
            if not os.path.exists(src): raise FileNotFoundError(f"line {line['id']!r} uses the recording {line['file']!r}, which is missing")
            shutil.copyfile(src, path)
        else:
            say(line["text"], path, cfg["voices"][line["voice"]])
        manifest.append({**line, "file": path, "seconds": round(seconds(path), 3)})
    json.dump(manifest, open(os.path.join(out_dir, "manifest.json"), "w"), indent=1)
    return manifest
