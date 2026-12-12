"""A Realistic documentary (.claude/skills/realistic-documentary). Standard library only; run from anywhere.

    python3 stories/<name>/page/make.py voice                          speak shots.json -> build/doc/vo/*.wav, timing.json (prints each shot's length)
    python3 .../make.py still <shot> [seconds ...] [--h 1080|720|540|360]   test frames -> build/doc/stills/ (seconds into the shot; default the middle)
    python3 .../make.py time [shot ...] [--h 1080] [--n 3]             render n frames in a row per shot, print seconds per frame and the full-film estimate
    python3 .../make.py render [shot ...] [--h 1080]                   every frame -> build/doc/frames_<h>/<shot>/ (resumes: finished frames are kept)
    python3 .../make.py film [--h 1080]                                sound + frames -> page/film.mp4, poster.jpg, index.html

shots.json holds the words; scene.py (run inside headless Blender, with dockit.py as its kit) builds each shot and times
everything from timing.json. Renders go one at a time: never start `render` while another video is rendering.
"""
import array, json, math, os, random, shutil, subprocess, sys, time, wave

HERE = os.path.dirname(os.path.abspath(__file__)); STORY = os.path.dirname(HERE); ROOT = os.path.dirname(os.path.dirname(STORY))
sys.path.insert(0, ROOT)
B = os.path.join(STORY, "build", "doc"); PAGE = HERE
CFG = json.load(open(os.path.join(HERE, "shots.json"), encoding="utf-8"))
SIZES = {"1080": (1920, 1080), "720": (1280, 720), "540": (960, 540), "360": (640, 360)}


def opt(args, name, default):
    if name not in args: return default
    i = args.index(name); args.pop(i); return args.pop(i)


def ffmpeg(*a):
    """ffmpeg from the system, or the one uv supplies with imageio-ffmpeg (as storyforge/pyfilm.py does)."""
    exe = shutil.which("ffmpeg") or subprocess.check_output(["uv", "run", "-q", "--no-project", "--with", "imageio-ffmpeg", "python", "-c",
                                                             "import imageio_ffmpeg; print(imageio_ffmpeg.get_ffmpeg_exe())"], text=True).strip()
    subprocess.check_call([exe, "-y", "-loglevel", "error", *a])


def timing():
    p = os.path.join(B, "timing.json")
    if not os.path.exists(p): sys.exit("no timing yet: run `make.py voice` first")
    return json.load(open(p))


def voice():
    from storyforge import tts
    os.makedirs(os.path.join(B, "vo"), exist_ok=True); fps = CFG["fps"]; out = {"fps": fps, "shots": []}; t0 = 0.0
    for sh in CFG["shots"]:
        t = sh.get("lead", CFG["lead"]); lines = []
        for i, text in enumerate(sh["say"]):
            p = os.path.join(B, "vo", f"{sh['id']}_{i}.wav"); tts.say(text, p, CFG["voice"]); d = tts.seconds(p)
            lines.append({"t": round(t, 3), "d": round(d, 3), "text": text}); t += d + CFG["gap"]
        frames = round((t - CFG["gap"] + sh.get("tail", CFG["tail"])) * fps)
        out["shots"].append({"id": sh["id"], "start": round(t0, 3), "frames": frames, "seconds": frames / fps, "lines": lines})
        print(f"{sh['id']:10s} {frames / fps:6.2f} s  {frames} frames   lines at " + ", ".join(f"{l['t']:.2f}" for l in lines)); t0 += frames / fps
    out["seconds"] = round(t0, 3); json.dump(out, open(os.path.join(B, "timing.json"), "w"), indent=1)
    print(f"film {t0:.1f} s, {round(t0 * fps)} frames")


def blender(shot, h, extra):
    w, hh = SIZES[h]
    return subprocess.call(["blender", "-b", "--factory-startup", "-P", os.path.join(HERE, "scene.py"), "--", shot, str(w), str(hh)] + extra)


def still(args):
    h = opt(args, "--h", "540"); shot = args[0]; os.makedirs(os.path.join(B, "stills"), exist_ok=True)
    return blender(shot, h, ["still", os.path.join(B, "stills")] + args[1:])


def render(args):
    h = opt(args, "--h", "1080"); T = timing()
    for sh in T["shots"]:
        if args and sh["id"] not in args: continue
        d = os.path.join(B, f"frames_{h}", sh["id"]); os.makedirs(d, exist_ok=True); t = time.time()
        blender(sh["id"], h, ["anim", d]); n = len([f for f in os.listdir(d) if f.endswith(".png")])
        print(f"== {sh['id']}: {n}/{sh['frames']} frames, {time.time() - t:.0f} s", flush=True)


def timeit(args):
    """Seconds per frame for each shot (n frames in a row from the middle, the first one left out: it carries the scene build), and the estimate."""
    h = opt(args, "--h", "1080"); n = int(opt(args, "--n", "3")); T = timing(); total = 0.0; rows = []
    for sh in T["shots"]:
        if args and sh["id"] not in args: continue
        d = os.path.join(B, "timing_frames", sh["id"]); shutil.rmtree(d, ignore_errors=True); os.makedirs(d)
        blender(sh["id"], h, ["time", d, str(n + 1)])
        try: spf = json.load(open(os.path.join(d, "time.json")))["spf"]
        except Exception: print(f"{sh['id']}: no timing (see the Blender output above)"); continue
        rows.append((sh["id"], sh["frames"], spf)); total += sh["frames"] * spf
    for i, f, s in rows: print(f"{i:10s} {s:6.2f} s per frame x {f:4d} frames = {f * s / 60:5.1f} min")
    if rows: print(f"estimate for these shots at {h}p: {total / 60:.0f} minutes (while nothing else is rendering)")


def load(p):
    with wave.open(p, "rb") as w:
        assert w.getsampwidth() == 2
        a = array.array("h", w.readframes(w.getnframes()))
        if w.getnchannels() == 2: a = array.array("h", [(a[i] + a[i + 1]) // 2 for i in range(0, len(a), 2)])
        return w.getframerate(), a


def bed(n, sr, kind):
    """A quiet room tone made in code: 'underwater' is a deep muffled rumble that swells slowly, 'surf' a brighter wash of sea air."""
    rnd = random.Random(7); out = array.array("f", bytes(4 * n)); lo = 0.0; lo2 = 0.0; k = 0.012 if kind == "underwater" else 0.09
    for j in range(n):
        x = rnd.uniform(-1, 1); lo += k * (x - lo); lo2 += k * (lo - lo2)
        swell = 0.6 + 0.4 * math.sin(j / sr * 2 * math.pi / 9.0) * math.sin(j / sr * 2 * math.pi / 23.0 + 1.0)
        out[j] = lo2 * swell
    peak = max(1e-6, max(abs(v) for v in out))
    for j in range(n): out[j] /= peak
    return out


def sound(T):
    """Voice lines at their times, quiet music and a room tone -> build/doc/sound.wav (mono, at the voices' sample rate)."""
    from storyforge import music
    sr = None; buf = None
    for sh in T["shots"]:
        for i, l in enumerate(sh["lines"]):
            r, a = load(os.path.join(B, "vo", f"{sh['id']}_{i}.wav"))
            if sr is None: sr = r; buf = array.array("f", bytes(4 * int((T["seconds"] + 0.5) * sr)))
            assert r == sr; o = int((sh["start"] + l["t"]) * sr)
            for j, v in enumerate(a):
                if o + j < len(buf): buf[o + j] += v / 32768.0
    n = len(buf); fade = int(2.5 * sr); env = lambda j: min(1.0, j / (1.5 * sr), (n - j) / fade)
    m = CFG.get("music")
    if m and m.get("volume"):
        mp = os.path.join(B, "music.wav"); music.synth_music(mp, T["seconds"] + 0.5, style=m["style"]); r, a = load(mp); step = r / sr
        for j in range(n):
            k = int(j * step)
            if k >= len(a): break
            buf[j] += a[k] / 32768.0 * m["volume"] * env(j)
    b = CFG.get("bed")
    if b and b.get("volume"):
        tone = bed(n, sr, b.get("kind", "underwater"))
        for j in range(n): buf[j] += tone[j] * b["volume"] * env(j)
    peak = max(1e-6, max(abs(v) for v in buf)); g = min(1.0, 0.95 / peak)
    out = os.path.join(B, "sound.wav")
    with wave.open(out, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes(array.array("h", [int(v * g * 32767) for v in buf]).tobytes())
    return out


PLAYER = """<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{title}</title>
<style>html,body{{margin:0;height:100%;background:#05080b;color:#ddd;font:14px/1.4 system-ui,sans-serif;overflow:hidden}}
video{{display:block;width:100vw;height:100vh;object-fit:contain;background:#000}}
#bar{{position:fixed;right:12px;top:10px;opacity:.0;transition:opacity .3s}}body:hover #bar{{opacity:.9}}
#bar a{{color:#fff;background:#000a;border:1px solid #fff5;border-radius:8px;padding:5px 11px;text-decoration:none}}</style></head>
<body><video id="v" src="film.mp4?v={v}" poster="poster.jpg?v={v}" controls playsinline preload="metadata"></video>
<div id="bar"><a href="film.mp4" download="{name}.mp4">&#11015; Download video</a></div>
<script>const v=document.getElementById('v');v.addEventListener('click',e=>{{if(e.offsetY<v.clientHeight-60){{e.preventDefault();v.paused?v.play():v.pause();}}}});
addEventListener('keydown',e=>{{if(e.key===' '){{e.preventDefault();v.paused?v.play():v.pause();}}}});</script></body></html>
"""


def film(args):
    h = opt(args, "--h", "1080"); T = timing(); fps = T["fps"]; lst = os.path.join(B, f"frames_{h}.txt"); missing = 0
    with open(lst, "w") as f:
        for sh in T["shots"]:
            for n in range(1, sh["frames"] + 1):
                p = os.path.join(B, f"frames_{h}", sh["id"], f"f_{n:04d}.png")
                if not os.path.exists(p): missing += 1; continue
                f.write(f"file '{p}'\nduration {1 / fps:.6f}\n")
    if missing: print(f"{missing} frames are missing: run render first"); return 1
    snd = sound(T); mp4 = os.path.join(PAGE, "film.mp4")
    ffmpeg("-f", "concat", "-safe", "0", "-r", str(fps), "-i", lst, "-i", snd, "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "22", "-maxrate", "1850k", "-bufsize", "3700k", "-preset", "slow",   # this film is 234 s: the cap keeps the MP4 under 60 MB
           "-r", str(fps), "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", "-shortest", mp4)
    first = T["shots"][0]; at = CFG.get("poster_at", min(first["seconds"] - 0.5, 3.0))                  # the title, a few seconds in
    hero = os.path.join(B, f"frames_{h}", first["id"], f"f_{max(1, min(first['frames'], round(at * fps) + 1)):04d}.png")
    ffmpeg("-i", hero, "-vf", "scale=1920:-2", "-q:v", "3", os.path.join(PAGE, "poster.jpg"))
    title = CFG["title"] + (": " + CFG["subtitle"] if CFG.get("subtitle") else "")
    open(os.path.join(PAGE, "index.html"), "w", encoding="utf-8").write(PLAYER.format(title=title.replace("&", "&amp;").replace("<", "&lt;"), v=int(time.time()), name=os.path.basename(STORY)))
    print(mp4)


if __name__ == "__main__":
    a = sys.argv[1:]; cmd = a.pop(0) if a else ""
    sys.exit({"voice": voice, "still": lambda: still(a), "time": lambda: timeit(a), "render": lambda: render(a), "film": lambda: film(a)}.get(cmd, lambda: print(__doc__))())
