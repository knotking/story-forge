"""The camera of a puppet cartoon: opens the page in a hidden Chrome, asks it for frames, and joins them with ffmpeg.
Run by make.py through uv (playwright, Pillow, imageio-ffmpeg); never imported. Arguments: <page folder> <build folder> <command> ..."""
import json, os, subprocess, sys, time

PAGE, BUILD = sys.argv[1], sys.argv[2]; W, H = 1920, 1080


def ffmpeg(*args):
    import imageio_ffmpeg
    subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(), "-y", "-loglevel", "error", *args], check=True)


def opt(args, name, default=None):
    if name not in args: return default
    i = args.index(name); args.pop(i); return args.pop(i)


class Browser:
    """One hidden browser showing the page. WebGL runs in software when there is no graphics card to use, so frames are the same everywhere."""
    def __init__(self):
        from playwright.sync_api import sync_playwright
        self.pw = sync_playwright().start(); extra = (os.environ.get("PUPPET_CHROME_ARGS") or "--use-angle=swiftshader --enable-unsafe-swiftshader --ignore-gpu-blocklist").split()
        try: self.b = self.pw.chromium.launch(args=extra)                         # Playwright's own Chromium, if it was ever downloaded
        except Exception: self.b = self.pw.chromium.launch(channel="chrome", args=extra)      # else the Chrome already on this computer
        self.p = self.b.new_page(viewport={"width": W, "height": H}, device_scale_factor=1); self.errors = []
        self.p.on("pageerror", lambda e: (self.errors.append(str(e)), print("PAGE ERROR", e, flush=True)))
        self.p.on("console", lambda m: print("console:", m.text, flush=True) if m.type == "error" else None)

    def open(self, query):
        self.p.goto("file://" + os.path.join(PAGE, "index.html") + "?" + query); self.p.wait_for_function("window.PuppetStage && PuppetStage.ready === true", timeout=60000)
        if self.errors: raise SystemExit("the page has an error: " + self.errors[0])
        return self.p.evaluate("PuppetStage.info")

    def frame(self, n, path, quality=93):
        shot = self.p.evaluate("(n) => renderAt(n)", n); tmp = path + ".part"
        self.p.screenshot(path=tmp, type="jpeg", quality=quality, clip={"x": 0, "y": 0, "width": W, "height": H}); os.replace(tmp, path); return shot

    def close(self):
        self.b.close(); self.pw.stop()


def sheet(items, path, cols=2, cell=(960, 540)):
    """A contact sheet: each picture with its label burned in at the top left."""
    from PIL import Image, ImageDraw, ImageFont
    try: font = ImageFont.truetype("DejaVuSans-Bold.ttf", 26)
    except Exception: font = ImageFont.load_default()
    rows = -(-len(items) // cols); im = Image.new("RGB", (cols * cell[0] + (cols + 1) * 6, rows * cell[1] + (rows + 1) * 6), "white"); d = ImageDraw.Draw(im)
    for i, (label, p) in enumerate(items):
        x = 6 + (i % cols) * (cell[0] + 6); y = 6 + (i // cols) * (cell[1] + 6); im.paste(Image.open(p).convert("RGB").resize(cell, Image.LANCZOS), (x, y))
        w = d.textlength(label, font=font); d.rectangle([x, y, x + w + 16, y + 36], fill="black"); d.text((x + 8, y + 4), label, fill="white", font=font)
    im.save(path, quality=90); print(path)


def cmd_sheets(a):
    b = Browser(); os.makedirs(BUILD, exist_ok=True)
    for kind, name in (("cast", "cast_sheet.png"), ("poses" + ("&who=" + a[0] if a else ""), "pose_sheet.png")):
        b.open("sheet=" + kind); p = os.path.join(BUILD, name); b.p.screenshot(path=p, full_page=True); print(p)
    b.close()


def cmd_sets(a):
    b = Browser(); info = b.open("render=1"); d = os.path.join(BUILD, "sets"); os.makedirs(d, exist_ok=True); items = []
    for s in info["sets"]:
        b.open("set=" + s + ("&who=" + a[0] if a else "")); p = os.path.join(d, s + ".jpg"); b.p.screenshot(path=p, type="jpeg", quality=92); items.append((s, p))
    b.close(); sheet(items, os.path.join(d, "sheet.jpg"))


def cmd_stills(a):
    b = Browser(); info = b.open("render=1"); fps = info["fps"]; d = os.path.join(BUILD, "stills"); os.makedirs(d, exist_ok=True)
    for f in os.listdir(d): os.remove(os.path.join(d, f))
    if a and a[0] == "shots":
        n = int(a[1]) if len(a) > 1 else 3; times = []
        for s in info["shots"]:
            L = s["end"] - s["start"]; times += [s["start"] + L * (0.5 if n == 1 else 0.06 + 0.88 * i / (n - 1)) for i in range(n)]
    else: times = [float(x) for x in ",".join(a).split(",") if x]
    items = []
    for t in times:
        fr = min(info["frames"] - 1, round(t * fps)); p = os.path.join(d, f"s_{t:07.2f}.jpg"); shot = b.frame(fr, p); items.append((f"{t:.2f} s  {shot}", p))
    b.close()
    for i in range(0, len(items), 6): sheet(items[i:i + 6], os.path.join(d, f"sheet_{i // 6 + 1:02d}.jpg"))


def cmd_check(a):
    b = Browser(); b.open("render=1"); out = b.p.evaluate("PuppetStage.check()"); b.close()
    for line in out: print("check:", line)
    print(f"{len(out)} thing(s) to look at" if out else "check: nothing found (still look at the stills)")


def span(a, info):
    f0 = round(float(opt(a, "--from", 0)) * info["fps"]); t1 = opt(a, "--to"); f1 = min(info["frames"], round(float(t1) * info["fps"])) if t1 else info["frames"]; return f0, f1


def cmd_frames(a):
    part = opt(a, "--part", "0/1"); i, n = (int(x) for x in part.split("/")); b = Browser(); info = b.open("render=1"); f0, f1 = span(a, info)
    d = os.path.join(BUILD, "frames"); os.makedirs(d, exist_ok=True); t = time.time(); done = 0
    for f in range(f0, f1):
        p = os.path.join(d, f"f_{f:05d}.jpg")
        if f % n != i or (os.path.exists(p) and os.path.getsize(p) > 0): continue
        b.frame(f, p); done += 1
        if done % 100 == 0: print(f"worker {i}: frame {f} of {f1}, {done / (time.time() - t):.1f} frames a second", flush=True)
    b.close(); print(f"worker {i}: {done} new frames in {time.time() - t:.0f} s", flush=True)


def join(info, f0, f1, out, sound):
    d = os.path.join(BUILD, "frames"); missing = [f for f in range(f0, f1) if not os.path.exists(os.path.join(d, f"f_{f:05d}.jpg"))]
    if missing: raise SystemExit(f"{len(missing)} frames are missing (first {missing[0]}): run render again")
    args = ["-framerate", str(info["fps"]), "-start_number", str(f0), "-i", os.path.join(d, "f_%05d.jpg")]
    if sound: args += ["-i", sound, "-c:a", "aac", "-b:a", "160k", "-ar", "48000"]
    ffmpeg(*args, "-frames:v", str(f1 - f0), "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "17", "-preset", "medium", "-r", str(info["fps"]), "-movflags", "+faststart", out); print(out)


def cmd_film(a):
    info = json.load(open(os.path.join(BUILD, "timing.json"))); wav = os.path.join(BUILD, "sound.wav")
    join(info, 0, info["frames"], os.path.join(PAGE, "film.mp4"), wav if os.path.exists(wav) else None)
    fr = min(info["frames"] - 1, round(info.get("poster", 1.5) * info["fps"]))
    ffmpeg("-i", os.path.join(BUILD, "frames", f"f_{fr:05d}.jpg"), "-vf", "scale=960:-2", "-q:v", "3", os.path.join(PAGE, "poster.jpg"))


def cmd_clip(a):
    info = json.load(open(os.path.join(BUILD, "timing.json"))); f0, f1 = span(a, info); join(info, f0, f1, os.path.join(BUILD, f"clip_{f0}_{f1}.mp4"), None)


def cmd_poster(a):
    b = Browser(); info = b.open("render=1"); t = float(a[0]) if a else json.load(open(os.path.join(BUILD, "timing.json"))).get("poster", 1.5)
    tmp = os.path.join(BUILD, "poster_full.jpg"); b.frame(min(info["frames"] - 1, round(t * info["fps"])), tmp); b.close()
    ffmpeg("-i", tmp, "-vf", "scale=960:-2", "-q:v", "3", os.path.join(PAGE, "poster.jpg")); print(os.path.join(PAGE, "poster.jpg"))


def cmd_mp3(a):
    ffmpeg("-i", os.path.join(BUILD, "sound.wav"), "-c:a", "libmp3lame", "-b:a", "128k", os.path.join(PAGE, "sound.mp3"))


if __name__ == "__main__":
    a = sys.argv[3:]; cmd = a.pop(0)
    {"sheets": cmd_sheets, "sets": cmd_sets, "stills": cmd_stills, "check": cmd_check, "frames": cmd_frames, "film": cmd_film, "clip": cmd_clip, "poster": cmd_poster, "mp3": cmd_mp3}[cmd](a)
