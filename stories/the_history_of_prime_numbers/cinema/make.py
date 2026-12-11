"""The History of Prime Numbers: a Cinema story (.claude/skills/cinema-skill). Standard library only; run from the repo root.

    python3 stories/the_history_of_prime_numbers/cinema/make.py voice            speak shots.json -> build/cinema/vo/*.wav, timing.json
    python3 .../make.py still <shot> [seconds ...] [--k 4|2|1]   test frames -> build/cinema/stills/  (seconds into the shot; default the hero moment)
    python3 .../make.py render [shot ...] [--k 4|2|1]            every frame -> build/cinema/frames_<k>k/<shot>/  (resumes: finished frames are kept)
    python3 .../make.py film [--k 4|2|1]                         sound + frames -> page/film.mp4, poster.jpg, index.html

shots.json holds the words; scene.py (run inside Blender) builds each shot and times everything from timing.json.
"""
import array, json, os, subprocess, sys, time, wave

HERE = os.path.dirname(os.path.abspath(__file__)); STORY = os.path.dirname(HERE); ROOT = os.path.dirname(os.path.dirname(STORY))
sys.path.insert(0, ROOT)
B = os.path.join(STORY, "build", "cinema"); PAGE = os.path.join(STORY, "page")
CFG = json.load(open(os.path.join(HERE, "shots.json"), encoding="utf-8"))
SIZES = {"4": (3840, 2160), "2": (1920, 1080), "1": (960, 540)}


def opt(args, name, default):
    if name not in args: return default
    i = args.index(name); args.pop(i); return args.pop(i)


def ffmpeg(*a):
    """ffmpeg from the system, or the one uv supplies with imageio-ffmpeg (as storyforge/pyfilm.py does)."""
    import shutil
    exe = shutil.which("ffmpeg") or subprocess.check_output(["uv", "run", "-q", "--with", "imageio-ffmpeg", "python", "-c",
                                                             "import imageio_ffmpeg; print(imageio_ffmpeg.get_ffmpeg_exe())"], text=True).strip()
    subprocess.check_call([exe, "-y", "-loglevel", "error", *a])


def timing():
    return json.load(open(os.path.join(B, "timing.json")))


def voice():
    from storyforge import tts
    os.makedirs(os.path.join(B, "vo"), exist_ok=True); fps = CFG["fps"]; out = {"fps": fps, "shots": []}; t0 = 0.0
    for sh in CFG["shots"]:
        t = CFG["lead"]; lines = []
        for i, text in enumerate(sh["say"]):
            p = os.path.join(B, "vo", f"{sh['id']}_{i}.wav"); tts.say(text, p, CFG["voice"]); d = tts.seconds(p)
            lines.append({"t": round(t, 3), "d": round(d, 3), "text": text}); t += d + CFG["gap"]
        frames = round((t - CFG["gap"] + CFG["tail"]) * fps)
        out["shots"].append({"id": sh["id"], "start": round(t0, 3), "frames": frames, "seconds": frames / fps, "lines": lines})
        print(f"{sh['id']:8s} {frames / fps:6.2f} s  {frames} frames   lines at " + ", ".join(f"{l['t']:.2f}" for l in lines)); t0 += frames / fps
    out["seconds"] = round(t0, 3); json.dump(out, open(os.path.join(B, "timing.json"), "w"), indent=1)
    print(f"film {t0:.1f} s, {round(t0 * fps)} frames")


def blender(shot, k, extra):
    w, h = SIZES[k]
    return subprocess.call(["blender", "-b", "--factory-startup", "-P", os.path.join(HERE, "scene.py"), "--", shot, str(w), str(h)] + extra)


def still(args):
    k = opt(args, "--k", "4"); shot = args[0]; os.makedirs(os.path.join(B, "stills"), exist_ok=True)
    blender(shot, k, ["still", os.path.join(B, "stills")] + args[1:])


def render(args):
    k = opt(args, "--k", "4"); T = timing()
    for sh in T["shots"]:
        if args and sh["id"] not in args: continue
        d = os.path.join(B, f"frames_{k}k", sh["id"]); os.makedirs(d, exist_ok=True); t = time.time()
        blender(sh["id"], k, ["anim", d]); n = len([f for f in os.listdir(d) if f.endswith(".png")])
        print(f"== {sh['id']}: {n}/{sh['frames']} frames, {time.time() - t:.0f} s", flush=True)


def sound(T):
    """Voice lines at their times plus quiet music -> build/cinema/sound.wav (mono, 22050 Hz like the voices)."""
    from storyforge import music
    sr = None; buf = None
    def load(p):
        with wave.open(p, "rb") as w:
            assert w.getsampwidth() == 2
            a = array.array("h", w.readframes(w.getnframes()))
            if w.getnchannels() == 2: a = array.array("h", [(a[i] + a[i + 1]) // 2 for i in range(0, len(a), 2)])
            return w.getframerate(), a
    for sh in T["shots"]:
        for i, l in enumerate(sh["lines"]):
            r, a = load(os.path.join(B, "vo", f"{sh['id']}_{i}.wav"))
            if sr is None: sr = r; buf = array.array("f", bytes(4 * int((T["seconds"] + 0.5) * sr)))
            assert r == sr; o = int((sh["start"] + l["t"]) * sr)
            for j, v in enumerate(a):
                if o + j < len(buf): buf[o + j] += v / 32768.0
    m = CFG.get("music")
    if m:
        mp = os.path.join(B, "music.wav"); music.synth_music(mp, T["seconds"] + 0.5, style=m["style"]); r, a = load(mp); step = r / sr
        n = len(buf); fade = int(2.5 * sr)
        for j in range(n):
            k = int(j * step)
            if k >= len(a): break
            buf[j] += a[k] / 32768.0 * m["volume"] * min(1.0, j / (0.8 * sr), (n - j) / fade)
    peak = max(1e-6, max(abs(v) for v in buf)); g = min(1.0, 0.95 / peak)
    out = os.path.join(B, "sound.wav")
    with wave.open(out, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes(array.array("h", [int(v * g * 32767) for v in buf]).tobytes())
    return out


def film(args):
    k = opt(args, "--k", "4"); T = timing(); fps = T["fps"]; lst = os.path.join(B, f"frames_{k}k.txt"); missing = 0
    with open(lst, "w") as f:
        for sh in T["shots"]:
            for n in range(1, sh["frames"] + 1):
                p = os.path.join(B, f"frames_{k}k", sh["id"], f"f_{n:04d}.png")
                if not os.path.exists(p): missing += 1; continue
                f.write(f"file '{p}'\nduration {1 / fps:.6f}\n")
    if missing: print(f"{missing} frames are missing: run render first"); return 1
    snd = sound(T); os.makedirs(PAGE, exist_ok=True); mp4 = os.path.join(PAGE, "film.mp4")
    ffmpeg(*["-f", "concat", "-safe", "0", "-r", str(fps), "-i", lst, "-i", snd,
                           "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "16", "-preset", "slow", "-r", str(fps),
                           "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "-shortest", mp4])
    hero = os.path.join(B, f"frames_{k}k", "title", f"f_{min(T['shots'][0]['frames'], round((T['shots'][0]['lines'][2]['t']) * fps)):04d}.png")
    ffmpeg(*["-i", hero, "-vf", "scale=1920:-2", "-q:v", "3", os.path.join(PAGE, "poster.jpg")])
    v = int(time.time()); name = os.path.basename(STORY); title = CFG["title"]
    open(os.path.join(PAGE, "index.html"), "w", encoding="utf-8").write(f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{title}</title>
<style>html,body{{margin:0;height:100%;background:#07060a;color:#ddd;font:14px/1.4 system-ui,sans-serif;overflow:hidden}}
video{{display:block;width:100vw;height:100vh;object-fit:contain;background:#000}}
#bar{{position:fixed;right:12px;top:10px;opacity:.0;transition:opacity .3s}}body:hover #bar{{opacity:.9}}
#bar a{{color:#fff;background:#000a;border:1px solid #fff5;border-radius:8px;padding:5px 11px;text-decoration:none}}</style></head>
<body><video id="v" src="film.mp4?v={v}" poster="poster.jpg?v={v}" controls playsinline preload="metadata"></video>
<div id="bar"><a href="film.mp4" download="{name}.mp4">&#11015; Download video</a></div>
<script>const v=document.getElementById('v');v.addEventListener('click',e=>{{if(e.offsetY<v.clientHeight-60){{e.preventDefault();v.paused?v.play():v.pause();}}}});
addEventListener('keydown',e=>{{if(e.key===' '){{e.preventDefault();v.paused?v.play():v.pause();}}}});</script></body></html>
""")
    print(mp4)


if __name__ == "__main__":
    a = sys.argv[1:]; cmd = a.pop(0) if a else ""
    sys.exit({"voice": lambda: voice(), "still": lambda: still(a), "render": lambda: render(a), "film": lambda: film(a)}.get(cmd, lambda: print(__doc__))())
