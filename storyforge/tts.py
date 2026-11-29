"""Voice lines for a story. Engines: `flite` (system library, offline, robotic) and `piper` (natural, if installed).

A voice is configured in story.json, e.g.
    "voices": {"narrator": {"engine": "flite", "voice": "rms", "stretch": 1.12},
               "robot":    {"engine": "flite", "voice": "kal16", "pitch": 1.45},
               "host":     {"engine": "piper", "voice": "en_GB-alan-medium"}}
"""
import ctypes, json, os, shutil, subprocess, wave

FLITE_VOICES = ("rms", "slt", "awb", "kal", "kal16")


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


def piper_say(text, path, voice, data_dir=None, **_):
    exe = shutil.which("piper")
    if not exe:
        raise RuntimeError("voice engine 'piper' requested but the `piper` command is not installed")
    cmd = [exe, "-m", voice, "-f", path] + (["--data-dir", data_dir] if data_dir else [])
    subprocess.run(cmd, input=text.encode(), check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def seconds(path):
    with wave.open(path, "rb") as w:
        return w.getnframes() / w.getframerate()


def make_voices(cfg, out_dir):
    """Synthesize every line of a story config. Returns the manifest (also written to out_dir/manifest.json)."""
    os.makedirs(out_dir, exist_ok=True); flite = None; manifest = []
    for line in cfg["lines"]:
        vc = dict(cfg["voices"][line["voice"]]); engine = vc.pop("engine", "flite")
        path = os.path.join(out_dir, line["id"] + ".wav")
        if engine == "flite":
            flite = flite or Flite(); flite.say(line["text"], path, **vc)
        elif engine == "piper":
            piper_say(line["text"], path, **vc)
        else:
            raise ValueError(f"unknown voice engine {engine!r}")
        manifest.append({**line, "file": path, "seconds": round(seconds(path), 3)})
    json.dump(manifest, open(os.path.join(out_dir, "manifest.json"), "w"), indent=1)
    return manifest
