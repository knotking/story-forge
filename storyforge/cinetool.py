"""The parts of a cinematic story that need more than the standard library: sound, stills and the MP4.

Run through `storyforge.cinematic.tool()` (uv supplies numpy, scipy, playwright and an ffmpeg binary), never imported.
    python cinetool.py <story folder> audio                    score + effects + narration -> build/audio.wav and build/audio.m4a
    python cinetool.py <story folder> stills 1,4.5,9           PNG stills -> build/stills/ and build/stills/sheet.jpg
    python cinetool.py <story folder> design                   the design sheet -> build/design/design-sheet.png
    python cinetool.py <story folder> render [--scale 0.5] [--from 3] [--to 8] [--workers 4] [--no-audio]
"""
import argparse, base64, glob, json, os, shutil, subprocess, sys, time

D = os.path.abspath(sys.argv[1]); NAME = os.path.basename(D.rstrip("/")); P = os.path.join(D, "cinematic"); BUILD = os.path.join(D, "build")
HTML = os.path.join(D, "page", "index.html")


def ffmpeg(*args, **kw):
    import imageio_ffmpeg
    return subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(), "-y", "-loglevel", "error", *args], check=True, **kw)


def ffmpeg_exe():
    import imageio_ffmpeg
    return imageio_ffmpeg.get_ffmpeg_exe()


class Page:
    """The built page in a hidden browser. The page draws any frame on request: renderAt(t)."""
    def __init__(self, scale=1.0):
        from playwright.sync_api import sync_playwright
        self.pw = sync_playwright().start(); extra = os.environ.get("CINEMATIC_CHROME_ARGS", "").split()
        try: self.b = self.pw.chromium.launch(args=extra)                     # Playwright's own Chromium, if it was ever downloaded
        except Exception: self.b = self.pw.chromium.launch(channel="chrome", args=extra)      # else the Chrome already on this computer
        self.p = self.b.new_page(viewport={"width": 1280, "height": 720})
        self.p.on("pageerror", lambda e: print("PAGE ERROR", e, flush=True))
        self.p.on("console", lambda m: print("console:", m.text, flush=True) if m.type in ("error", "warning") else None)
        self.p.goto(f"file://{HTML}?render=1&scale={scale}"); self.p.wait_for_function("window.__ready === true", timeout=120000)

    def grab(self, t, kind="image/jpeg"):
        d = self.p.evaluate("([t, kind]) => { renderAt(t); return document.getElementById('c').toDataURL(kind, 0.94); }", [t, kind])
        return base64.b64decode(d[d.index(",") + 1:])

    def close(self):
        self.b.close(); self.pw.stop()


def cmd_audio(a):
    os.makedirs(BUILD, exist_ok=True); wav = os.path.join(BUILD, "audio.wav")
    subprocess.run([sys.executable, os.path.join(P, "audio", "audio.py"), wav], check=True, cwd=P)
    ffmpeg("-i", wav, "-af", "loudnorm=I=-16:TP=-1.5:LRA=11", "-ar", "48000", "-c:a", "aac", "-b:a", "128k", os.path.join(BUILD, "audio.m4a"))
    print("sound ->", os.path.relpath(wav), "(nobody has listened to it: play the page to hear it)")


def poster(pg, t):
    """The picture the studio's home screen shows for the story."""
    tmp = os.path.join(BUILD, "poster.png"); open(tmp, "wb").write(pg.grab(t, "image/png"))
    ffmpeg("-i", tmp, "-vf", "scale=960:-1", "-q:v", "4", os.path.join(D, "page", "poster.jpg")); os.remove(tmp)


def cmd_stills(a):
    times = [float(x) for x in a.times.split(",") if x.strip()]; d = os.path.join(BUILD, "stills")
    shutil.rmtree(d, ignore_errors=True); os.makedirs(d); pg = Page(a.scale)
    for i, t in enumerate(times): open(os.path.join(d, f"s{i:02d}_{t:.2f}s.png"), "wb").write(pg.grab(t, "image/png"))
    if not os.path.isfile(os.path.join(D, "page", "poster.jpg")): poster(pg, times[len(times) // 2])
    pg.close(); cols = min(4, len(times))
    ffmpeg("-pattern_type", "glob", "-i", os.path.join(d, "s*.png"), "-vf", f"scale=640:-1,tile={cols}x{-(-len(times) // cols)}:padding=6:color=white", "-frames:v", "1", os.path.join(d, "sheet.jpg"))
    print(f"stills -> {os.path.relpath(d)}/ (sheet.jpg is {cols} across, in the order given; open it with the Read tool)")


def cmd_design(a):
    d = os.path.join(BUILD, "design"); os.makedirs(d, exist_ok=True); pg = Page()
    if not pg.p.evaluate("!!window.renderDesign"): pg.close(); sys.exit("no design sheet: define window.renderDesign in cinematic/src/90_design.js")
    data = pg.p.evaluate("window.renderDesign()"); pg.close()
    f = os.path.join(d, "design-sheet.png"); open(f, "wb").write(base64.b64decode(data[data.index(",") + 1:]))
    print("design sheet ->", os.path.relpath(f))


def cmd_seg(a):
    """One worker: draw frames f0..f1 and pipe them into one video segment."""
    pg = Page(a.scale); fps = a.fps
    ff = subprocess.Popen([ffmpeg_exe(), "-y", "-loglevel", "error", "-f", "image2pipe", "-framerate", str(fps), "-c:v", "mjpeg", "-i", "-",
                           "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-pix_fmt", "yuv420p", "-r", str(fps), a.out], stdin=subprocess.PIPE)
    for f in range(a.f0, a.f1):
        ff.stdin.write(pg.grab(f / fps))
        if (f - a.f0 + 1) % (fps * 5) == 0: print(f"  worker {a.w}: {f - a.f0 + 1}/{a.f1 - a.f0} frames", flush=True)
    ff.stdin.close(); code = ff.wait(); pg.close(); sys.exit(code)


def cmd_render(a):
    pg = Page(a.scale); V = pg.p.evaluate("window.VIDEO"); b = json.load(open(os.path.join(P, "src", "beats.json")))
    poster(pg, b.get("poster", V["duration"] * 0.4)); pg.close()
    fps = V["fps"]; f0 = round(a.start * fps); f1 = round((a.to if a.to is not None else V["duration"]) * fps); n = f1 - f0
    whole = a.scale == 1 and f0 == 0 and a.to is None
    out = os.path.join(BUILD, NAME + ".mp4" if whole else f"{NAME}-draft.mp4")
    tmp = os.path.join(BUILD, "segments"); shutil.rmtree(tmp, ignore_errors=True); os.makedirs(tmp)
    workers = a.workers or max(1, min(6, (os.cpu_count() or 2) - 1)); per = -(-n // workers); T0 = time.time(); jobs = []
    print(f"rendering {n} frames ({n / fps:.1f} s) at {round(V['width'] * a.scale)}x{round(V['height'] * a.scale)}, {fps} fps, {workers} workers", flush=True)
    for w in range(workers):
        s, e = f0 + w * per, min(f1, f0 + (w + 1) * per)
        if s < e:
            seg = os.path.join(tmp, f"seg{w}.mp4")
            jobs.append((seg, subprocess.Popen([sys.executable, __file__, D, "_seg", "--w", str(w), "--f0", str(s), "--f1", str(e), "--fps", str(fps), "--scale", str(a.scale), "--out", seg])))
    if any(j.wait() for _, j in jobs): sys.exit("a render worker failed; see above")
    open(os.path.join(tmp, "list.txt"), "w").write("\n".join(f"file '{s}'" for s, _ in jobs)); silent = os.path.join(tmp, "video.mp4")
    ffmpeg("-f", "concat", "-safe", "0", "-i", os.path.join(tmp, "list.txt"), "-c", "copy", silent)
    wav = os.path.join(BUILD, "audio.wav")
    if os.path.isfile(wav) and not a.no_audio:
        ffmpeg("-i", silent, "-ss", f"{f0 / fps:.3f}", "-t", f"{n / fps:.3f}", "-i", wav, "-af", "loudnorm=I=-16:TP=-1.5:LRA=11", "-ar", "48000",
               "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", out)
    else: ffmpeg("-i", silent, "-c", "copy", "-movflags", "+faststart", out)
    shutil.rmtree(tmp, ignore_errors=True)
    rev = os.path.join(BUILD, "review"); shutil.rmtree(rev, ignore_errors=True); os.makedirs(rev)       # one tile per second, 6 across, 5 rows = 30 s a sheet
    ffmpeg("-i", out, "-vf", f"fps=1,scale=480:-1,tile=6x{max(1, min(5, -(-n // fps // 6)))}:padding=4:color=white", os.path.join(rev, "contact-%02d.jpg"))
    print(f"done in {time.time() - T0:.0f} s -> {os.path.relpath(out)} ({os.path.getsize(out) / 1e6:.1f} MB)")
    print(f"review sheets -> {os.path.relpath(rev)}/ ({len(glob.glob(os.path.join(rev, '*.jpg')))} sheet(s); tile n is second n, left to right, top to bottom)")


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("story"); sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("audio").set_defaults(fn=cmd_audio); sub.add_parser("design").set_defaults(fn=cmd_design)
    p = sub.add_parser("stills"); p.add_argument("times"); p.add_argument("--scale", type=float, default=1.0); p.set_defaults(fn=cmd_stills)
    p = sub.add_parser("render"); p.add_argument("--scale", type=float, default=1.0); p.add_argument("--from", dest="start", type=float, default=0.0)
    p.add_argument("--to", type=float); p.add_argument("--workers", type=int, default=0); p.add_argument("--no-audio", action="store_true"); p.set_defaults(fn=cmd_render)
    p = sub.add_parser("_seg"); p.add_argument("--w", type=int); p.add_argument("--f0", type=int); p.add_argument("--f1", type=int); p.add_argument("--fps", type=int)
    p.add_argument("--scale", type=float); p.add_argument("--out"); p.set_defaults(fn=cmd_seg)
    if not os.path.isfile(HTML): sys.exit(f"{HTML} is missing: build the page first")
    a = ap.parse_args(); a.fn(a)


if __name__ == "__main__":
    main()
