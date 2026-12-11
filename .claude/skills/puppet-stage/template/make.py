"""A puppet cartoon's build tool (.claude/skills/puppet-stage). Standard library only; run it from anywhere:

    python3 stories/<name>/page/make.py voice [--estimate]   speak script.json -> timing.js, sound.mp3 (--estimate: no voice, lengths guessed from the words)
    python3 .../make.py sheets [who]                         the cast sheet and one character's pose sheet -> build/puppet/cast_sheet.png, pose_sheet.png
    python3 .../make.py sets [who]                           one still per set with a character for scale -> build/puppet/sets/sheet.jpg
    python3 .../make.py stills 1,4.5,9 | shots [n]           chosen seconds, or n moments of every shot -> build/puppet/stills/sheet_*.jpg
    python3 .../make.py check                                what stills cannot show: cut heads, swapped sides, sliding feet, quiet stretches
    python3 .../make.py render [--from 3 --to 8] [--workers 2]   every frame -> build/puppet/frames/ (finished frames are kept until the film changes: run it again to go on),
                                                             then the film -> film.mp4 and poster.jpg beside the page
    python3 .../make.py poster [seconds]                     only the poster

script.json holds the words and the voice; film.js (cast, sets, shots) times everything from the line ids. The pictures are taken by
shoot.py in a hidden Chrome, which uv runs with playwright, Pillow and an ffmpeg binary (imageio-ffmpeg); nothing is installed on the system.
"""
import array, hashlib, json, os, shutil, subprocess, sys, time, wave

HERE = os.path.dirname(os.path.abspath(__file__)); STORY = os.path.dirname(HERE); BUILD = os.path.join(STORY, "build", "puppet")
NEEDS = ("playwright", "imageio-ffmpeg", "pillow")


def repo():
    d = HERE
    while d != os.path.dirname(d):
        if os.path.isfile(os.path.join(d, "storyforge", "tts.py")): return d
        d = os.path.dirname(d)
    sys.exit("storyforge was not found above this folder")


def script():
    return json.load(open(os.path.join(HERE, "script.json"), encoding="utf-8"))


def opt(args, name, default=None):
    if name not in args: return default
    i = args.index(name); args.pop(i); return args.pop(i)


def uv(*args, wait=True):
    exe = shutil.which("uv")
    if not exe: sys.exit("uv is needed for the pictures and the video (https://docs.astral.sh/uv/).")
    cmd = [exe, "run", "--quiet", "--no-project"] + [x for n in NEEDS for x in ("--with", n)] + ["python", os.path.join(HERE, "shoot.py"), HERE, BUILD] + [str(a) for a in args]
    return subprocess.call(cmd) if wait else subprocess.Popen(cmd)


def load(path):
    with wave.open(path, "rb") as w:
        assert w.getsampwidth() == 2, path
        a = array.array("h", w.readframes(w.getnframes()))
        if w.getnchannels() == 2: a = array.array("h", [(a[i] + a[i + 1]) // 2 for i in range(0, len(a) - 1, 2)])
        return w.getframerate(), a


def voice(args):
    """Speak every line, lay the lines end to end with their pauses, mix quiet music under them, and write the times the page reads."""
    cfg = script(); fps = cfg.get("fps", 30); estimate = "--estimate" in args; vo = os.path.join(BUILD, "vo"); os.makedirs(vo, exist_ok=True)
    vc = cfg.get("voice") or {"engine": "piper", "voice": "en_US-ryan-medium", "stretch": 1.3, "pitch": 1.0}
    if not estimate:
        sys.path.insert(0, repo()); from storyforge import tts
    t = cfg.get("lead", 0.6); lines = []; ids = set()
    for i, l in enumerate(cfg["lines"]):
        lid = l.get("id") or f"l{i + 1}"; text = l["text"]
        if lid in ids or lid == "end": sys.exit(f"script.json: the line id {lid} is used twice or is the word 'end'")
        ids.add(lid); p = os.path.join(vo, lid + ".wav"); key = hashlib.sha1(json.dumps([text, vc], sort_keys=True).encode()).hexdigest()
        if estimate: d = max(1.2, len(text.split()) / 2.5 * vc.get("stretch", 1.0) + 0.3)
        else:
            if not (os.path.exists(p) and os.path.exists(p + ".key") and open(p + ".key").read() == key):
                tts.say(text, p, vc); open(p + ".key", "w").write(key)
            d = tts.seconds(p)
        lines.append({"id": lid, "t": round(t, 3), "d": round(d, 3), "text": text}); t += d + l.get("gap", cfg.get("gap", 0.45))
    end = lines[-1]["t"] + lines[-1]["d"] + cfg.get("tail", 1.5); frames = round(end * fps); seconds = frames / fps
    out = {"title": cfg.get("title", ""), "hook": cfg.get("hook", ""), "name": os.path.basename(STORY), "fps": fps, "seconds": seconds, "frames": frames,
           "poster": cfg.get("poster", 1.5), "lines": lines, "env": "", "sound": None, "made": int(time.time())}
    if not estimate:
        sr = None; buf = None
        for l in lines:
            r, a = load(os.path.join(vo, l["id"] + ".wav"))
            if sr is None: sr = r; buf = array.array("f", bytes(4 * int((seconds + 0.2) * sr)))
            assert r == sr, "the voices must share one sample rate"; o = int(l["t"] * sr)
            for j, v in enumerate(a):
                if o + j < len(buf): buf[o + j] += v / 32768.0
        # how loud the voice is in each frame, 0 to 9: the mouths follow it
        step = sr / fps; rms = []
        for f in range(frames):
            c = buf[int(f * step):int((f + 1) * step)]; rms.append((sum(v * v for v in c) / max(1, len(c))) ** 0.5)
        top = sorted(rms)[int(len(rms) * 0.92)] or 1.0; out["env"] = "".join(str(min(9, int(9.99 * min(1.0, v / top) ** 0.7))) for v in rms)
        m = cfg.get("music")
        if m:
            from storyforge import music
            mp = os.path.join(BUILD, "music.wav"); music.synth_music(mp, seconds + 0.5, style=m.get("style", "playful")); r, a = load(mp); k = r / sr; n = len(buf); fade = int(2.5 * sr); vol = m.get("volume", 0.2)
            for j in range(n):
                q = int(j * k)
                if q >= len(a): break
                buf[j] += a[q] / 32768.0 * vol * min(1.0, j / (0.8 * sr), (n - j) / fade)
        g = min(1.0, 0.95 / max(1e-6, max(abs(v) for v in buf))); wav = os.path.join(BUILD, "sound.wav")
        with wave.open(wav, "wb") as w:
            w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes(array.array("h", [int(v * g * 32767) for v in buf]).tobytes())
        out["sound"] = "sound.mp3"
    json.dump(out, open(os.path.join(BUILD, "timing.json"), "w"), indent=1)
    open(os.path.join(HERE, "timing.js"), "w", encoding="utf-8").write("// written by make.py voice from script.json: do not edit\nwindow.TIMING = " + json.dumps(out, ensure_ascii=False, indent=1) + ";\n")
    if not estimate and uv("mp3"): sys.exit("the sound could not be packed as sound.mp3")
    for l in lines: print(f"{l['id']:8s} {l['t']:7.2f} s  {l['d']:5.2f} s  {len(l['text'].split()):2d} words  {l['text'][:70]}")
    print(f"film {seconds:.1f} s, {frames} frames" + ("  (lengths are guesses: no voice was made)" if estimate else "  (nobody has listened to it: play the page)"))


def fresh_frames():
    """Frames are kept between runs so a stopped render can go on; when the film itself has changed they are old pictures, so they are removed."""
    import hashlib
    h = hashlib.sha256()
    for n in ("film.js", "timing.js", "puppet.js", "stage.js", "player.js", "index.html", "three.min.js"):
        with open(os.path.join(HERE, n), "rb") as f: h.update(f.read())
    d = os.path.join(BUILD, "frames"); os.makedirs(d, exist_ok=True); mark = os.path.join(d, "source.txt"); now = h.hexdigest()
    was = open(mark).read().strip() if os.path.exists(mark) else ""
    if was != now:
        old = [n for n in os.listdir(d) if n.startswith("f_")]
        for n in old: os.remove(os.path.join(d, n))
        if old: print(f"the film has changed since {len(old)} kept frames were made: they were removed")
        with open(mark, "w") as f: f.write(now)


def render(args):
    fresh_frames()
    workers = int(opt(args, "--workers", 2)); a = opt(args, "--from"); b = opt(args, "--to"); part = ["--from", a or "0"] + (["--to", b] if b else [])
    procs = [uv("frames", *part, "--part", f"{i}/{workers}", wait=False) for i in range(workers)]
    if any(p.wait() for p in procs): sys.exit("a frame failed: read the lines above, then run render again (finished frames are kept)")
    if a or b: return uv("clip", *part)                    # a part: a silent clip in build/puppet/, to check motion
    return uv("film")


if __name__ == "__main__":
    a = sys.argv[1:]; cmd = a.pop(0) if a else ""
    if cmd == "voice": voice(a)
    elif cmd == "render": sys.exit(render(a))
    elif cmd in ("sheets", "sets", "stills", "check", "poster"): sys.exit(uv(cmd, *a))
    else: print(__doc__)
