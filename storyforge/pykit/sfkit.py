"""What a story drawn in Python builds on: the narration's timing, fonts, and the loop that turns a frame function into stills and a video.

    from sfkit import *
    def frame(n): ...            # returns a PIL image for frame number n (any size; it is fitted to SIZE)
    run(frame)                   # the last line of film/video.py

`python3 -m storyforge pyfilm <story> cast | stills 4,12 | render` runs video.py with that word as its argument; run() does the rest.
Every frame must depend only on its number (no state carried from one frame to the next): frames are drawn on all processor cores at once.
"""
import json, math, os, sys

STORY = os.environ.get("SF_STORY", os.getcwd())                 # the story's folder
BUILD = os.environ.get("SF_BUILD", os.getcwd())                 # where everything made is written (the working folder while drawing)
try: TIMING = json.load(open(os.path.join(BUILD, "timing.json")))
except (OSError, ValueError): TIMING = {"duration": 10.0, "lines": [], "words": []}
DUR = float(TIMING["duration"])                                 # the film's length in seconds
LINES = TIMING["lines"]                                         # [{"i", "text", "start", "seconds", "end"}]
FPS = 30


def line(i):
    """The second line number i (counted from 0) starts being spoken."""
    return LINES[min(i, len(LINES) - 1)]["start"] if LINES else 0.0


def line_end(i):
    return LINES[min(i, len(LINES) - 1)]["end"] if LINES else DUR


def word(w, nth=0, line_no=None, default=None):
    """The second the word is spoken (its nth time, or its nth time inside one line). If the script does not say it, `default`
    (or, with none given, an error that names the word, so a cue never silently fires at the wrong time)."""
    w = w.lower().strip(".,!?;:\"'"); hits = [t for x, t, l in TIMING["words"] if x == w and (line_no is None or l == line_no)]
    if nth < len(hits): return hits[nth]
    if default is not None: return default
    raise KeyError(f"the narration never says {w!r}" + (f" in line {line_no}" if line_no is not None else "") + (f" {nth + 1} times" if hits else ""))


def after(T, t0, speed=3.0):
    """0 before the moment t0, then growing: how far a pop-in has got at time T."""
    return (T - t0) * speed if T > t0 else 0.0


def ease(x):
    x = max(0.0, min(1.0, x)); return x * x * (3 - 2 * x)


FONTS = {"sans": ("DejaVuSans.ttf", "LiberationSans-Regular.ttf"), "sans-bold": ("DejaVuSans-Bold.ttf", "LiberationSans-Bold.ttf"),
         "serif": ("DejaVuSerif.ttf", "LiberationSerif-Regular.ttf"), "serif-bold": ("DejaVuSerif-Bold.ttf", "LiberationSerif-Bold.ttf"),
         "serif-italic": ("LiberationSerif-Italic.ttf", "DejaVuSerif.ttf"), "mono": ("DejaVuSansMono.ttf", "LiberationMono-Regular.ttf"),
         "old": ("C059-Bold.otf", "C059-Roman.otf", "DejaVuSerif-Bold.ttf"), "script": ("Z003-MediumItalic.otf", "LiberationSerif-Italic.ttf")}
_fonts = {}


def font(size, style="sans-bold"):
    """A font by style (sans, sans-bold, serif, serif-bold, serif-italic, mono, old, script), found on this computer; Pillow's own if none is."""
    from PIL import ImageFont
    key = (style, int(size))
    if key not in _fonts:
        f = None
        for name in FONTS.get(style, (style,)):
            try: f = ImageFont.truetype(name, int(size)); break
            except OSError:
                for root in ("/usr/share/fonts", "/usr/local/share/fonts", os.path.expanduser("~/.fonts"), "/Library/Fonts", "C:/Windows/Fonts"):
                    for dp, _, fs in os.walk(root) if os.path.isdir(root) else ():
                        if name in fs:
                            f = ImageFont.truetype(os.path.join(dp, name), int(size)); break
                    if f: break
            if f: break
        _fonts[key] = f or ImageFont.load_default(int(size))
    return _fonts[key]


_FRAME = None; _SIZE = (1920, 1080); _NEAREST = False


def _fit(im):
    from PIL import Image
    im = im.convert("RGB")
    return im if im.size == _SIZE else im.resize(_SIZE, Image.NEAREST if _NEAREST else Image.LANCZOS)


def _work(job):
    ns, folder = job
    for n in ns: _fit(_FRAME(n)).save(os.path.join(folder, f"{n:06d}.png"), compress_level=1)
    return len(ns)


def run(frame, dur=None, fps=FPS, size=(1920, 1080), cast=None, pixel=False, argv=None):
    """Do what was asked on the command line with this film.
    frame(n) -> PIL image of frame n.   cast() -> PIL image of the character sheet.   pixel=True keeps hard pixel edges when fitting to `size`."""
    global _FRAME, _SIZE, _NEAREST
    from PIL import Image, ImageDraw
    _FRAME, _SIZE, _NEAREST = frame, tuple(size), pixel
    argv = list(sys.argv[1:] if argv is None else argv); what = argv[0] if argv else "render"; dur = DUR if dur is None else dur; N = int(dur * fps)
    if what == "cast":
        if not cast: sys.exit("this film has no character sheet: pass cast=<function> to run()")
        im = cast().convert("RGB"); im.save("cast_sheet.png"); print("wrote", os.path.join(BUILD, "cast_sheet.png"), im.size); return
    if what == "stills":
        ts = [float(x) for a in argv[1:] for x in a.split(",") if x.strip()] or [dur * (i + 0.5) / 8 for i in range(8)]
        cols = min(4, len(ts)); rows = (len(ts) + cols - 1) // cols; tw, th = 640, round(640 * size[1] / size[0]); sheet = Image.new("RGB", (tw * cols, th * rows)); d = ImageDraw.Draw(sheet)
        for i, t in enumerate(ts):
            im = _fit(frame(min(N - 1, max(0, int(t * fps))))).resize((tw, th), Image.NEAREST if pixel else Image.LANCZOS)
            x, y = (i % cols) * tw, (i // cols) * th; sheet.paste(im, (x, y)); d.rectangle([x, y, x + 64, y + 18], fill=(0, 0, 0)); d.text((x + 4, y + 2), f"{t:.1f}s", fill=(255, 255, 255), font=font(13))
        sheet.save("stills.png"); print("wrote", os.path.join(BUILD, "stills.png"), f"({len(ts)} frames, read left to right)"); return
    if what != "render": sys.exit(f"unknown request {what!r}: use cast, stills or render")
    a = int(float(argv[argv.index("--from") + 1]) * fps) if "--from" in argv else 0; b = min(N, int(float(argv[argv.index("--to") + 1]) * fps)) if "--to" in argv else N
    import multiprocessing as mp, shutil, time
    folder = "frames"; shutil.rmtree(folder, ignore_errors=True); os.makedirs(folder); t0 = time.time(); P = max(1, min(os.cpu_count() or 4, 16))
    try: ctx = mp.get_context("fork")
    except ValueError: ctx = None
    if ctx and P > 1:
        with ctx.Pool(P) as pool: pool.map(_work, [(range(a + i, b, P), folder) for i in range(P)])
    else: _work((range(a, b), folder))
    json.dump({"fps": fps, "first": a, "frames": b - a, "size": list(size), "pixel": pixel, "whole": a == 0 and b == N}, open("frames.json", "w"))
    print(f"drew {b - a} frames in {time.time() - t0:.0f} s")
