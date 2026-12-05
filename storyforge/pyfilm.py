"""Stories drawn in Python: a kind of story whose skill draws every frame in code (Pillow, numpy) and delivers a video.

Some skills make a narrated video by drawing each frame in Python instead of writing a web page. Such a skill says so in its
front matter (`draws: python`), and its stories keep their own code in a `film/` folder:

    stories/<name>/film/script.json   the narration: {"voice": {...}, "lines": ["One sentence.", ...]}  (see voice())
    stories/<name>/film/video.py      draws the frames; ends with sfkit.run(...)  (see pykit/sfkit.py)
    stories/<name>/film/music.py      optional: writes music.wav (music and sound effects under the voice)
    stories/<name>/film/*.py          anything else video.py imports (the cast, the sets)
    stories/<name>/page/              what the studio plays: index.html (a player), film.mp4, poster.jpg  - built, never edited

    python3 -m storyforge pyfilm <story> voice              speak the lines; writes build/film/vo.wav and timing.json, prints the times
    python3 -m storyforge pyfilm <story> cast               the character sheet -> build/film/cast_sheet.png
    python3 -m storyforge pyfilm <story> stills 4,12.5,30   a contact sheet of those seconds -> build/film/stills.png
    python3 -m storyforge pyfilm <story> render             every frame, the sound, the MP4 and the page  (--from 10 --to 20 for a part)

This file keeps to the standard library. The drawing runs in pyfilmtool.py through uv, which supplies Pillow, numpy and ffmpeg.
"""
import json, os, re, shutil, subprocess, sys, wave

HERE = os.path.dirname(os.path.abspath(__file__))
TOOL = os.path.join(HERE, "pyfilmtool.py")
KIT = os.path.join(HERE, "pykit")
NEEDS = ("pillow", "numpy", "imageio-ffmpeg")


def is_pyfilm(d):
    return os.path.isfile(os.path.join(d, "film", "video.py"))


def build_dir(d):
    b = os.path.join(d, "build", "film"); os.makedirs(b, exist_ok=True)
    return b


def skill_scripts(d):
    """The scripts folder of the skill this story is made with (its engine), or None."""
    from . import skillfiles
    try: kind = json.load(open(os.path.join(d, "story.json"))).get("kind") or ""
    except (OSError, ValueError): kind = ""
    p = os.path.join(skillfiles.SKILLS, kind, "scripts")
    return p if skillfiles.SKILL_NAME.match(kind) and os.path.isdir(p) else None


def settings(d):
    """What a person can change about a drawn film without code: {"voice": the narrator, "lines": how many lines it speaks, "first": the first line}."""
    try: s = json.load(open(os.path.join(d, "film", "script.json"), encoding="utf-8"))
    except (OSError, ValueError): return None
    lines = [l if isinstance(l, str) else str((l or {}).get("text") or "") for l in s.get("lines") or []]
    return {"voice": s.get("voice") or {}, "lines": len(lines), "first": lines[0] if lines else "", "others": sorted(s.get("voices") or {})}


def save_voice(d, voice):
    """Give the film another narrator: {"engine", "voice", "stretch", "pitch"}. The pictures follow the new timing when the film is made again."""
    if not isinstance(voice, dict) or not str(voice.get("voice") or "").strip(): raise ValueError("choose a voice first")
    if voice.get("engine") not in ("piper", "flite"): raise ValueError("the narrator of a drawn film is a Piper or Flite voice")
    p = os.path.join(d, "film", "script.json"); s = json.load(open(p, encoding="utf-8"))
    s["voice"] = {"engine": voice["engine"], "voice": str(voice["voice"]).strip()[:80], "stretch": round(min(1.8, max(0.6, float(voice.get("stretch") or 1))), 2),
                  "pitch": round(min(1.8, max(0.5, float(voice.get("pitch") or 1))), 2)}
    json.dump(s, open(p, "w", encoding="utf-8"), indent=2, ensure_ascii=False)
    return s["voice"]


def word_times(text, start, seconds):
    """Roughly when each word of a spoken line starts: the line's length shared out by the letters in each word, with a
    breath after punctuation. Good to about a fifth of a second, which is enough to pop a label on its word."""
    words = text.split(); weight = []
    for w in words:
        weight.append(len(re.sub(r"[^\w']", "", w)) + 1.5 + (4 if re.search(r"[.!?;:]$", w) else 2.5 if w.endswith((",", "—", "–")) else 0))
    total = sum(weight) or 1; t = start + 0.06; span = max(0.1, seconds - 0.16); out = []
    for w, k in zip(words, weight):
        clean = re.sub(r"[^\w']", "", w).lower()
        if clean: out.append([clean, round(t, 2)])
        t += span * k / total
    return out


def voice(d):
    """Speak film/script.json and write build/film/vo.wav (the whole narration) and timing.json (when each line and word starts).

    script.json: {"voice": {"engine": "piper", "voice": "en_GB-alan-medium", "stretch": 1, "pitch": 1},     the narrator
                  "voices": {"kid": {...}},                                                                  optional: other speakers
                  "lead": 0.6, "gap": 0.35, "tail": 1.5,                                                     silences, in seconds
                  "lines": ["A sentence.", {"text": "Another.", "voice": "kid", "gap": 0.8}, ...]}          one sentence per line
    A line may carry "file": "sounds/x.wav" to use a recording from the story's sounds folder instead of a made voice."""
    from . import tts
    p = os.path.join(d, "film", "script.json")
    if not os.path.isfile(p): sys.exit(f"no narration yet: write {os.path.relpath(p)} first")
    s = json.load(open(p, encoding="utf-8")); b = build_dir(d); vd = os.path.join(b, "vo"); shutil.rmtree(vd, ignore_errors=True); os.makedirs(vd)
    voices = {"": s.get("voice") or {"engine": "piper", "voice": (tts.piper_voices() or ["en_GB-alan-medium"])[0]}, **(s.get("voices") or {})}
    gap = float(s.get("gap", 0.35)); t = float(s.get("lead", 0.6)); lines = []; words = []; chunks = []; rate = None
    for i, raw in enumerate(s.get("lines") or []):
        l = {"text": raw} if isinstance(raw, str) else dict(raw); text = " ".join(str(l.get("text") or "").split())
        if not text: continue
        f = os.path.join(vd, f"{i:03d}.wav")
        if l.get("file"): shutil.copyfile(os.path.join(d, l["file"]), f)
        else:
            if l.get("voice", "") not in voices: sys.exit(f"line {i + 1} uses the voice {l['voice']!r}, which is not under \"voices\" in script.json")
            tts.say(l.get("say") or text, f, voices[l.get("voice", "")])          # "say" spells a word the way it should sound; "text" is what was meant
        with wave.open(f) as w:
            if w.getsampwidth() != 2: sys.exit(f"line {i + 1}: only 16-bit sound can be used")
            r, ch, n = w.getframerate(), w.getnchannels(), w.getnframes(); pcm = w.readframes(n)
        if ch == 2: pcm = b"".join(pcm[k:k + 2] for k in range(0, len(pcm), 4))              # keep the left channel
        if rate is None: rate = r
        if r != rate: sys.exit(f"line {i + 1} is at {r} Hz but the lines before it are at {rate} Hz; use voices of one kind in a film")
        secs = n / r; lines.append({"i": len(lines), "text": text, "start": round(t, 3), "seconds": round(secs, 3), "end": round(t + secs, 3)})
        words += [[w_, t_, len(lines) - 1] for w_, t_ in word_times(text, t, secs)]; chunks.append((t, pcm)); t += secs + float(l.get("gap", gap))
    if not lines: sys.exit("script.json has no lines to speak")
    dur = round(lines[-1]["end"] + float(s.get("tail", 1.5)), 3); out = bytearray(int(dur * rate) * 2)
    for t0, pcm in chunks:
        a = int(t0 * rate) * 2; out[a:a + len(pcm)] = pcm[:len(out) - a]
    with wave.open(os.path.join(b, "vo.wav"), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(rate); w.writeframes(bytes(out))
    json.dump({"duration": dur, "lines": lines, "words": words}, open(os.path.join(b, "timing.json"), "w"), indent=1)
    for l in lines: print(f"  line {l['i']:>2}  {l['start']:6.2f} to {l['end']:6.2f} s  {l['text'][:64]}")
    print(f"{len(lines)} lines, film length {dur:.1f} s -> {os.path.relpath(os.path.join(b, 'timing.json'))}  (word times are estimates; nobody can hear the voice from here)")
    return dur


def tool(d, *args):
    """Run pyfilmtool.py through uv (which supplies Pillow, numpy and ffmpeg) for this story."""
    uv = shutil.which("uv")
    if not uv: sys.exit("uv is needed to draw this kind of story (https://docs.astral.sh/uv/).")
    if not is_pyfilm(d): sys.exit(f"{d} has no film/video.py, so there is nothing to draw yet")
    cmd = [uv, "run", "--quiet", "--no-project"] + [x for n in NEEDS for x in ("--with", n)] + ["python", TOOL, d, skill_scripts(d) or "-", KIT] + [str(a) for a in args]
    code = subprocess.run(cmd).returncode
    if code: sys.exit(code)
