"""Cinematic stories: hand-drawn 2D animation, drawn in code on a canvas and played as one web page.

  stories/<name>/cinematic/src/     beats.json (title, length, cue times, narration) and the drawing code, joined in name order
  stories/<name>/cinematic/audio/   audio.py (score and sound effects) and audiolib.py (the synth)
  stories/<name>/page/index.html    the built page: the whole film in one file, with its sound inside. The studio plays this.
  stories/<name>/build/             audio, stills, review sheets and the MP4 (never committed)

This module runs on the system Python with the standard library only. Sound, pictures and video need numpy, scipy,
a browser driver and ffmpeg; `tool()` runs `cinetool.py` through uv, which fetches those the first time.
"""
import base64, hashlib, json, os, re, shutil, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
TOOL = os.path.join(HERE, "cinetool.py")
NEEDS = ("numpy", "scipy", "playwright", "imageio-ffmpeg")
DEFAULT_VOICE = {"engine": "piper", "voice": "en_GB-alan-medium", "stretch": 1.08, "pitch": 1.0}


def proj(d):
    return os.path.join(d, "cinematic")


def is_cinematic(d):
    return os.path.isfile(os.path.join(proj(d), "src", "beats.json"))


def beats(d):
    return json.load(open(os.path.join(proj(d), "src", "beats.json"), encoding="utf-8"))


def cue_time(b, at):
    """A time in seconds from a number, a cue name, or a cue name with an offset ("lift+0.5")."""
    if isinstance(at, (int, float)): return float(at)
    m = re.fullmatch(r"\s*([A-Za-z_][\w-]*?)?\s*([+-]\s*\d+(?:\.\d+)?)?\s*", str(at))
    if not m or (m.group(1) and m.group(1) not in b.get("cues", {})):
        try: return float(at)
        except ValueError: raise ValueError(f"narration time {at!r} is neither seconds nor a cue in beats.json")
    return float(b["cues"][m.group(1)] if m.group(1) else 0) + float((m.group(2) or "0").replace(" ", ""))


def voice_file(d, line, vc):
    key = hashlib.sha1(json.dumps([line["text"], vc], sort_keys=True).encode()).hexdigest()[:12]
    return os.path.join(d, "build", "voice", key + ".wav")


def narration(d, b=None):
    """The spoken lines with their start time and length. Length is the recording's when it exists, else a guess from the words."""
    from . import tts
    b = b or beats(d); out = []
    for line in b.get("narration") or []:
        vc = line.get("voice") or b.get("voice") or DEFAULT_VOICE; f = voice_file(d, line, vc); have = os.path.isfile(f)
        out.append({"t": round(cue_time(b, line.get("at", 0)), 3), "d": round(tts.seconds(f) if have else len(line["text"]) / 14 + 0.4, 3),
                    "text": line["text"], "file": f if have else None})
    return out


def voices(d):
    """Synthesize the narration lines that are missing or changed. Returns the lines with their lengths."""
    from . import tts
    b = beats(d); lines = b.get("narration") or []
    os.makedirs(os.path.join(d, "build", "voice"), exist_ok=True)
    for line in lines:
        vc = line.get("voice") or b.get("voice") or DEFAULT_VOICE
        if vc.get("engine") == "piper" and vc.get("voice") not in tts.piper_voices():
            vc = {"engine": "flite", "voice": "rms", "stretch": 1.12, "pitch": 1.0}; print(f"note: the Piper voice is not installed here, so the offline voice reads: {line['text'][:40]}")
        f = voice_file(d, line, line.get("voice") or b.get("voice") or DEFAULT_VOICE)
        if not os.path.isfile(f): tts.say(line["text"], f, vc)
    out = narration(d, b)
    json.dump(out, open(os.path.join(d, "build", "voice", "manifest.json"), "w"), indent=1)
    return out


def build(d):
    """Join src/*.js behind the beats into page/index.html, with the sound inside when build/audio.m4a exists."""
    b = beats(d); src = os.path.join(proj(d), "src")
    try: title = json.load(open(os.path.join(d, "story.json"))).get("title") or b.get("title")
    except (OSError, ValueError): title = b.get("title")
    said = [{k: n[k] for k in ("t", "d", "text")} for n in narration(d, b)]
    files = sorted(f for f in os.listdir(src) if f.endswith(".js"))
    js = "'use strict';\nconst B = " + json.dumps({**b, "narration": said}) + ";\n" + "\n".join(
        f"// ===== {f}\n" + re.sub(r"^'use strict';\s*", "", open(os.path.join(src, f), encoding="utf-8").read()) for f in files)
    js = re.sub(r"</script", r"<\\/script", js, flags=re.I)
    m4a = os.path.join(d, "build", "audio.m4a"); audio = ""
    if os.path.isfile(m4a):
        audio = '<audio id="snd" preload="auto" src="data:audio/mp4;base64,' + base64.b64encode(open(m4a, "rb").read()).decode() + '"></audio>'
    esc = lambda s: str(s).replace("&", "&amp;").replace("<", "&lt;")
    html = f"""<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title or 'Animation')}</title>
<style>html,body{{margin:0;height:100%;background:#07060a;overflow:hidden}}
canvas{{display:block;width:100vw;height:100vh;object-fit:contain;cursor:pointer}}
#ui{{position:fixed;left:12px;bottom:10px;font:14px/1.4 system-ui,sans-serif;color:#ddd;text-shadow:0 1px 2px #000;user-select:none}}</style></head>
<body><canvas id="c" width="1920" height="1080"></canvas><div id="ui"></div>{audio}
<script>{js}</script></body></html>"""
    out = os.path.join(d, "page", "index.html"); os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, "w", encoding="utf-8").write(html)
    print(f"built {os.path.relpath(out)}  {len(html) // 1024} KB  ({', '.join(files)})" + ("  (with sound)" if audio else "  (silent: run `cine <story> audio` for sound)"))
    return out


def tool(d, *args):
    """Run cinetool.py (sound, stills, video) through uv, which supplies numpy, scipy, the browser driver and ffmpeg."""
    uv = shutil.which("uv")
    if not uv: sys.exit("uv is needed for a cinematic story's sound and pictures (https://docs.astral.sh/uv/). The page itself was built without it.")
    cmd = [uv, "run", "--quiet", "--no-project"] + [x for n in NEEDS for x in ("--with", n)] + ["python", TOOL, d] + [str(a) for a in args]
    code = subprocess.run(cmd).returncode
    if code: sys.exit(code)
