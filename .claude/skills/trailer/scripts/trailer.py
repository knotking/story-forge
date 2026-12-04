"""The trailer engine: real footage cut fast, with big moving type over and between it. Pillow and numpy only.

A story's film/video.py is a list of cards on a beat grid (see starter/video.py):

    from trailer import *
    B = Beats(128)                                   # the grid everything cuts on; music.py builds the same one
    def c_hook(t, T, D):                             # t: seconds into the card, T: into the film, D: the card's length
        img = cover(clip("robot", t), zoom=B.punch(T))        # a frame of real footage, filling the picture, nudged on each beat
        slam(img, "IT MADE THIS.", W / 2, 540, after(t, 0, 5), size=190)
        return img                                   # always a 1920x1080 RGB picture
    run_trailer([card(0, c_hook), card(B.snap(line(1)), c_next, trans="whip")])

What is here
  time      Beats(bpm, start): t(n), snap(t, div), next(t), pulse(T), punch(T), split(a, b, n);  after, ease, ease_out, back, lerp, clamp
  footage   clip(name, t) a frame of an extracted clip;  need(names) fail early if clips are missing;  picture(path) any image file;
            cover(im, w, h, zoom, cx, cy) fill a box, cropping;  kenburns(im, p, ...) a slow push on a still;  extract() is in footage.py
  cuts      whip, zoom_cut, flash_cut, wipe_cut, push_cut (two pictures and a progress 0..1); card(..., trans="whip" | "zoom" | "flash" |
            "wipe" | "push") uses them
  layout    split(img, tiles, ps) slanted panels side by side;  grid(img, tiles, cols, rows, ps) a wall of tiles;  framed(im, w, h) a card
  type      text() a cached piece of type;  slam, pop, slide, wipe_in (ways to bring a line on);  slab() type on a colour bar;
            lower_third() a label with a small line over it;  counter() a number that counts up;  typed() a line being typed;  put() anything
  finish    shade, band (darken behind type), backdrop, finish() vignette and film grain (run_trailer applies it; grain is off by default)

Rules that keep it fast and right: every card depends only on its times (frames are drawn on all cores at once, in any order);
pictures are 1920x1080 RGB; type and decoded clip frames are cached per process, so ask for the same text and size again and again
rather than a new size every frame (scale it with put(..., scale=) instead).
"""
import functools, math, os, sys
import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont
import sfkit
from sfkit import DUR, FPS, STORY, after, ease, line, line_end, word

W, H = 1920, 1080
REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", ".."))
CLIPS = os.path.join(STORY, "build", "clips")           # where footage.extract() puts the frames; build/ is never committed

INK = (16, 18, 24); PAPER = (244, 240, 230); CORAL = (255, 107, 74); GOLD = (255, 200, 60); TEAL = (40, 200, 190); WHITE = (255, 255, 255)


# ---------------------------------------------------------------- time
def clamp(x, a=0.0, b=1.0): return a if x < a else b if x > b else x
def lerp(a, b, p): return a + (b - a) * p
def ease_out(x): x = clamp(x); return 1 - (1 - x) ** 3
def back(x, k=1.9):
    """0 to 1 with a small overshoot: the pop of a label."""
    x = clamp(x) - 1; return 1 + (k + 1) * x ** 3 + k * x ** 2


class Beats:
    """The beat grid. Cuts, type and the music all take their times from one of these, so they land together."""
    def __init__(self, bpm=128, start=0.0):
        self.bpm = bpm; self.start = start; self.beat = 60.0 / bpm; self.bar = self.beat * 4

    def t(self, n): return self.start + n * self.beat                      # the second beat n falls on
    def index(self, T): return (T - self.start) / self.beat                # how many beats in (a fraction)
    def snap(self, T, div=1):
        """The nearest grid time to T. div=1 beats, 2 half beats, 4 sixteenths; div=.25 whole bars."""
        s = self.beat / div; return self.start + round((T - self.start) / s) * s
    def next(self, T, div=1):
        s = self.beat / div; return self.start + math.ceil((T - self.start) / s - 1e-6) * s
    def pulse(self, T, decay=6.0):
        """1 on each beat, dying away before the next: drive a flash or a zoom with it."""
        return math.exp(-((T - self.start) % self.beat) * decay) if T >= self.start else 0.0
    def punch(self, T, amount=.035): return 1 + amount * self.pulse(T)     # a zoom factor that kicks on the beat
    def split(self, a, b, n, div=1):
        """n + 1 grid times from a to b: where n equal shots start, and where the last one ends."""
        return [self.snap(a + (b - a) * i / n, div) for i in range(n + 1)]


# ---------------------------------------------------------------- footage
class ClipsMissing(SystemExit): pass


@functools.lru_cache(maxsize=None)
def _count(name):
    d = os.path.join(CLIPS, name)
    n = len([f for f in os.listdir(d) if f.endswith(".jpg")]) if os.path.isdir(d) else 0
    if not n:
        sys.exit(f"the clip {name!r} has not been extracted (looked in {os.path.relpath(d, REPO)}).\n"
                 f"Run this first:  uv run --no-project --with imageio-ffmpeg python {os.path.relpath(os.path.join(STORY, 'film', 'clips.py'), REPO)}")
    return n


def need(names):
    """Stop now, with the command to run, if any of these clips has not been extracted. Call it once at the top of video.py."""
    for n in names: _count(n)


@functools.lru_cache(maxsize=48)
def _frame(name, n):
    im = Image.open(os.path.join(CLIPS, name, f"{n:04d}.jpg")); im.load(); return im.convert("RGB")


def clip(name, t, speed=1.0, loop=False):
    """The frame of clip `name` at t seconds into it (clips are stored at 30 frames a second). Past its end it holds the last frame, or loops."""
    N = _count(name); n = int(max(0.0, t) * speed * 30)
    return _frame(name, (n % N if loop else min(n, N - 1)) + 1)


def clip_len(name): return _count(name) / 30.0


@functools.lru_cache(maxsize=64)
def picture(path):
    """Any image file, by a path from the repository's top folder (or from the story's folder, or absolute)."""
    for base in (REPO, STORY, ""):
        p = os.path.join(base, path)
        if os.path.isfile(p):
            im = Image.open(p); im.load()
            if im.mode == "RGBA": bg = Image.new("RGB", im.size, INK); bg.paste(im, (0, 0), im); return bg
            return im.convert("RGB")
    sys.exit(f"the picture {path!r} is not there")


def cover(im, w=W, h=H, zoom=1.0, cx=.5, cy=.5, sharp=False):
    """Fill a w x h box with the picture, cropping what does not fit. zoom above 1 moves in; cx, cy (0..1) say where the middle of the crop sits."""
    iw, ih = im.size; s = max(w / iw, h / ih) * max(zoom, 1e-3); cw, ch = w / s, h / s
    x0 = clamp(cx * iw - cw / 2, 0, iw - cw); y0 = clamp(cy * ih - ch / 2, 0, ih - ch)
    if (iw, ih) == (w, h) and zoom == 1: return im.copy()
    return im.resize((int(w), int(h)), Image.LANCZOS if sharp else Image.BILINEAR, box=(x0, y0, x0 + cw, y0 + ch))


def kenburns(im, p, w=W, h=H, z0=1.0, z1=1.12, c0=(.5, .5), c1=(.5, .5)):
    """A still made to move: a slow push from zoom z0 to z1 while the centre drifts from c0 to c1. p is 0..1 through the shot."""
    p = clamp(p); return cover(im, w, h, lerp(z0, z1, p), lerp(c0[0], c1[0], p), lerp(c0[1], c1[1], p))


@functools.lru_cache(maxsize=16)
def backdrop(c0=INK, c1=(40, 30, 60), w=W, h=H):
    """A top-to-bottom gradient to put type on. Cached: paste or copy it."""
    a = np.linspace(0, 1, h)[:, None, None]; arr = (np.array(c0)[None, None, :] * (1 - a) + np.array(c1)[None, None, :] * a)
    return Image.fromarray(np.broadcast_to(arr, (h, w, 3)).astype(np.uint8))


# ---------------------------------------------------------------- cuts (a: the outgoing picture, b: the incoming one, p: 0..1)
def whip(a, b, p, direction=1):
    """A whip pan: both pictures fly sideways, smeared."""
    e = ease(p); off = int(e * W) * direction; out = Image.new("RGB", (W, H)); out.paste(a, (-off, 0)); out.paste(b, (direction * W - off, 0))
    k = math.sin(math.pi * clamp(p)); n = max(1, int(1 + 28 * k))
    return out.resize((W // n, H), Image.BILINEAR).resize((W, H), Image.BILINEAR) if n > 1 else out


def zoom_cut(a, b, p):
    """Punch through: the old picture rushes at the camera, the new one settles back from close."""
    if p < .5: return cover(a, zoom=1 + 1.6 * (p * 2) ** 2)
    q = (p - .5) * 2; return Image.blend(cover(b, zoom=1 + .5 * (1 - ease_out(q))), Image.new("RGB", (W, H), WHITE), .5 * (1 - q) ** 2)


def flash_cut(a, b, p): return Image.blend(b, Image.new("RGB", (W, H), WHITE), .85 * (1 - clamp(p)) ** 2)


def wipe_cut(a, b, p, slant=260):
    """A slanted edge sweeps across."""
    x = lerp(-slant, W + slant, ease(p)); m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).polygon([(0, 0), (x + slant, 0), (x - slant, H), (0, H)], fill=255)
    out = a.copy(); out.paste(b, (0, 0), m); ImageDraw.Draw(out).line([(x + slant, 0), (x - slant, H)], fill=WHITE, width=10); return out


def push_cut(a, b, p):
    off = int(ease_out(p) * H); out = Image.new("RGB", (W, H)); out.paste(a, (0, -off)); out.paste(b, (0, H - off)); return out


CUTS = {"whip": whip, "whip_back": lambda a, b, p: whip(a, b, p, -1), "zoom": zoom_cut, "flash": flash_cut, "wipe": wipe_cut, "push": push_cut}


# ---------------------------------------------------------------- type
FACES = {"black": ("Lato-Black.ttf", "NotoSans-Black.ttf", "DejaVuSans-Bold.ttf"), "bold": ("Lato-Bold.ttf", "DejaVuSans-Bold.ttf"),
         "regular": ("Lato-Regular.ttf", "DejaVuSans.ttf"), "mono": ("DejaVuSansMono-Bold.ttf", "LiberationMono-Bold.ttf")}


@functools.lru_cache(maxsize=None)
def face(size, weight="black"):
    for name in FACES.get(weight, (weight,)):
        try: return ImageFont.truetype(name, int(size))
        except OSError: pass
    return sfkit.font(size, "mono" if weight == "mono" else "sans-bold")


@functools.lru_cache(maxsize=512)
def text(s, size=160, fill=WHITE, weight="black", stroke=0, stroke_fill=INK, shadow=0, track=0):
    """A line of type as its own see-through picture, cached. shadow: how far a hard drop shadow sits (0 for none);
    track: extra space between letters, in pixels."""
    f = face(size, weight); pad = int(stroke + shadow + size * .12) + 4
    if track:
        ws = [f.getlength(ch) for ch in s]; tw = int(sum(ws) + track * (len(s) - 1))
    else: tw = int(f.getlength(s))
    asc, desc = f.getmetrics(); im = Image.new("RGBA", (tw + pad * 2, asc + desc + pad * 2), (0, 0, 0, 0)); d = ImageDraw.Draw(im)

    def draw(dx, dy, col, st=0, sf=None):
        if track:
            x = pad + dx
            for ch, cw in zip(s, ws): d.text((x, pad + dy), ch, font=f, fill=col, stroke_width=st, stroke_fill=sf); x += cw + track
        else: d.text((pad + dx, pad + dy), s, font=f, fill=col, stroke_width=st, stroke_fill=sf)
    if shadow: draw(shadow, shadow, stroke_fill + (255,), stroke, stroke_fill + (255,))
    draw(0, 0, tuple(fill) + (255,), stroke, tuple(stroke_fill) + (255,) if stroke else None)
    return im


def put(img, layer, x, y, anchor="mm", alpha=1.0, scale=1.0, rot=0.0):
    """Lay a see-through picture on the frame. anchor: two letters, l/m/r then t/m/b, saying which point of the layer sits at (x, y)."""
    if alpha <= .01 or scale <= .01: return
    if scale != 1: layer = layer.resize((max(1, int(layer.width * scale)), max(1, int(layer.height * scale))), Image.BILINEAR)
    if rot: layer = layer.rotate(rot, Image.BICUBIC, expand=True)
    if alpha < 1: layer = layer.copy(); layer.putalpha(layer.getchannel("A").point(lambda v: int(v * alpha)))
    ax = {"l": 0, "m": .5, "r": 1}[anchor[0]]; ay = {"t": 0, "m": .5, "b": 1}[anchor[1]]
    img.paste(layer, (int(x - layer.width * ax), int(y - layer.height * ay)), layer)


def slam(img, s, x, y, p, size=180, anchor="mm", **kw):
    """The line drops in from far too big and lands hard. p: 0..1 (after(t, t0, 5) is a good speed)."""
    if p <= 0: return
    q = ease_out(p); put(img, text(s, size, **kw), x, y, anchor, alpha=clamp(p * 3), scale=lerp(2.6, 1, q))


def pop(img, s, x, y, p, size=120, anchor="mm", **kw):
    """The line springs up from nothing with a small overshoot."""
    if p <= 0: return
    put(img, text(s, size, **kw), x, y, anchor, alpha=clamp(p * 4), scale=max(.02, back(p)))


def slide(img, s, x, y, p, size=120, dx=-160, dy=0, anchor="mm", **kw):
    """The line glides in from (dx, dy) away."""
    if p <= 0: return
    q = 1 - ease_out(p); put(img, text(s, size, **kw), x + dx * q, y + dy * q, anchor, alpha=clamp(p * 3))


def wipe_in(img, s, x, y, p, size=120, anchor="mm", **kw):
    """The line is uncovered from left to right."""
    if p <= 0: return
    L = text(s, size, **kw); cut = int(L.width * ease_out(p))
    if cut < 2: return
    ax = {"l": 0, "m": .5, "r": 1}[anchor[0]]; ay = {"t": 0, "m": .5, "b": 1}[anchor[1]]
    part = L.crop((0, 0, cut, L.height)); img.paste(part, (int(x - L.width * ax), int(y - L.height * ay)), part)


def typed(s, p, cursor="|", T=0.0):
    """The part of a line typed so far (p: 0..1), with a blinking cursor once it is done."""
    n = int(len(s) * clamp(p) + 1e-6); done = n >= len(s)
    return s[:n] + (cursor if not done or int(T * 3) % 2 == 0 else "")


def slab(img, s, x, y, p, size=96, bg=CORAL, fg=WHITE, skew=26, pad=(34, 12), anchor="l", weight="black"):
    """Type on a slanted colour bar: the bar sweeps in, then the words. (x, y) is the bar's left middle (anchor "l"), middle ("m") or right middle ("r").
    Returns the bar's box, so something else can be lined up with it."""
    L = text(s, size, fg, weight); f = face(size, weight); tw = int(f.getlength(s)); asc, desc = f.getmetrics()
    bw = tw + pad[0] * 2 + skew; bh = int(size * 1.12) + pad[1] * 2; x0 = x - {"l": 0, "m": bw / 2, "r": bw}[anchor]; y0 = y - bh / 2
    if p <= 0: return (x0, y0, x0 + bw, y0 + bh)
    q = ease_out(p * 1.6); w = bw * q
    ImageDraw.Draw(img).polygon([(x0 + skew, y0), (x0 + w + skew, y0), (x0 + w, y0 + bh), (x0, y0 + bh)], fill=bg)
    r = ease_out((p - .25) * 1.8)
    if r > 0:
        cut = int(L.width * r); part = L.crop((0, 0, cut, L.height))
        img.paste(part, (int(x0 + pad[0] + skew / 2 - (L.width - tw) / 2), int(y0 + bh / 2 - L.height / 2 - size * .02)), part)
    return (x0, y0, x0 + bw, y0 + bh)


def lower_third(img, title, sub, p, x=110, y=900, size=104, bg=CORAL, fg=WHITE, anchor="l", sub_size=34):
    """A label in a corner: a big word on a colour bar with a small line on a dark bar over it, so it reads on any footage.
    (x, y) is the big bar's left middle (anchor "l") or right middle ("r"). Keep the subject out of that corner."""
    if p <= 0: return
    box = slab(img, title, x, y, p, size, bg, fg, anchor=anchor)
    if sub: slab(img, sub, box[0] + 26 if anchor == "l" else box[2] - 2, box[1] - sub_size * .5 - 12, (p - .25) * 1.5, sub_size, INK, WHITE, skew=14, pad=(20, 9), anchor=anchor, weight="bold")


def counter(img, value, x, y, size=300, p=1.0, anchor="mm", **kw):
    """A whole number as big type. Count it up with value = lerp(0, 8, ease_out(p)); it kicks a little each time it changes if you pass p as the
    fraction of the way to the next number."""
    put(img, text(str(int(value)), size, **kw), x, y, anchor, scale=1 + .12 * (1 - clamp(p)))


# ---------------------------------------------------------------- layout
@functools.lru_cache(maxsize=64)
def _slant_mask(w, h, skew):
    m = Image.new("L", (w, h), 0); ImageDraw.Draw(m).polygon([(skew, 0), (w, 0), (w - skew, h), (0, h)], fill=255); return m


def split(img, tiles, ps, skew=110, gap=14, y0=0, y1=H):
    """Slanted panels side by side, each dropping in from above or below in turn. tiles: pictures (any size); ps: how far in each is (0..1).
    Each panel shows the middle of its picture: frame the subject there."""
    n = len(tiles); pw = (W + skew) / n; h = y1 - y0
    for i, (im, p) in enumerate(zip(tiles, ps)):
        if p <= 0: continue
        w = int(pw + skew - gap); tile = cover(im, w, h); m = _slant_mask(w, h, skew)
        dy = int((1 - ease_out(p)) * h * (1 if i % 2 else -1)); img.paste(tile, (int(i * pw - skew), y0 + dy), m)


@functools.lru_cache(maxsize=64)
def _round_mask(w, h, r):
    m = Image.new("L", (w, h), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, w - 1, h - 1], r, fill=255); return m


def framed(im, w, h, r=18, zoom=1.0, cx=.5, cy=.5):
    """The picture cut to a w x h card with round corners (a see-through picture for put())."""
    t = cover(im, w, h, zoom, cx, cy).convert("RGBA"); t.putalpha(_round_mask(w, h, r)); return t


def grid(img, tiles, cols, rows, ps, box=(70, 70, W - 70, H - 70), gap=18, r=16):
    """A wall of tiles, cols x rows, inside box; tile i pops in as ps[i] goes 0..1. Returns each cell's box (x0, y0, x1, y1) for labels."""
    x0, y0, x1, y1 = box; cw = (x1 - x0 - gap * (cols - 1)) / cols; ch = (y1 - y0 - gap * (rows - 1)) / rows; cells = []
    for i, im in enumerate(tiles):
        cx = x0 + (i % cols) * (cw + gap); cy = y0 + (i // cols) * (ch + gap); cells.append((cx, cy, cx + cw, cy + ch)); p = ps[i] if i < len(ps) else 1
        if p <= 0 or im is None: continue
        put(img, framed(im, int(cw), int(ch), r), cx + cw / 2, cy + ch / 2, scale=max(.02, back(p, 1.2)), alpha=clamp(p * 4))
    return cells


# ---------------------------------------------------------------- finish
def shade(img, a, color=INK):
    """Darken (or tint) the whole picture: a = 0 nothing, 1 solid."""
    return Image.blend(img, Image.new("RGB", img.size, color), clamp(a)) if a > 0 else img


@functools.lru_cache(maxsize=32)
def _band_mask(y0, y1, soft, a):
    arr = np.zeros((H, 1), np.float32); ys = np.arange(H)
    arr[:, 0] = np.clip(np.minimum((ys - y0) / max(soft, 1), (y1 - ys) / max(soft, 1)), 0, 1) * a * 255
    return Image.fromarray(np.broadcast_to(arr.astype(np.uint8), (H, W)).copy(), "L")


def band(img, y0, y1, a=.6, soft=120, color=INK):
    """A soft dark band across the picture from y0 to y1, to carry type over busy footage."""
    img.paste(Image.new("RGB", (W, H), color), (0, 0), _band_mask(int(y0), int(y1), int(soft), round(a, 2)))


@functools.lru_cache(maxsize=4)
def _vignette(strength):
    y, x = np.mgrid[0:H // 4, 0:W // 4]; d = np.hypot((x - W / 8) / (W / 8), (y - H / 8) / (H / 8)) / math.sqrt(2)
    v = (1 - strength * np.clip(d - .35, 0, 1) ** 1.6 * 2.2).clip(0, 1) * 255
    return Image.fromarray(v.astype(np.uint8), "L").resize((W, H), Image.BILINEAR).convert("RGB")


def finish(img, T, grain=3.0, vignette=.5):
    """The last coat on every frame: darker corners and soft moving film grain, so footage from different sources sits together.
    Grain costs file size (it never compresses well): 3 is a light coat, 0 turns it off."""
    if vignette: img = ImageChops.multiply(img, _vignette(vignette))
    if grain:
        g = 3; rng = np.random.default_rng(int(T * FPS) + 11)
        n = rng.normal(128, grain * 2, (H // g + 1, W // g + 1)).clip(0, 255).astype(np.uint8)
        n = Image.fromarray(n, "L").resize((W + g, H + g), Image.BILINEAR).crop((0, 0, W, H))            # soft clumps, not single pixels
        img = Image.fromarray(np.clip(np.asarray(img, np.int16) + (np.asarray(n, np.int16)[:, :, None] - 128), 0, 255).astype(np.uint8))
    return img


# ---------------------------------------------------------------- the runner
def card(start, fn, trans=None, tlen=.2):
    """One card of the trailer: fn(t, T, D) -> a 1920x1080 RGB picture, starting at `start` seconds. trans: how it arrives
    (None is a hard cut; "whip", "whip_back", "zoom", "flash", "wipe", "push"), over `tlen` seconds."""
    return {"start": float(start), "fn": fn, "trans": trans, "tlen": tlen}


def run_trailer(cards, dur=None, grain=0.0, vignette=.5, **kw):
    """Hand the cards to story-forge: stills, or every frame. The last line of video.py.
    grain is off unless asked for: moving grain makes the MP4 about fifteen times bigger (grain=3 is a light coat). vignette: darker corners."""
    cards = sorted(cards, key=lambda c: c["start"]); total = DUR if dur is None else dur
    for i, c in enumerate(cards): c["end"] = cards[i + 1]["start"] if i + 1 < len(cards) else total

    def draw(i, T):
        c = cards[i]; img = c["fn"](T - c["start"], T, c["end"] - c["start"])
        return img if img.size == (W, H) and img.mode == "RGB" else img.convert("RGB").resize((W, H))

    def frame(n):
        T = n / FPS; i = max((k for k, c in enumerate(cards) if c["start"] <= T + 1e-6), default=0); c = cards[i]; img = draw(i, T)
        if c["trans"] and i > 0 and T - c["start"] < c["tlen"]: img = CUTS[c["trans"]](draw(i - 1, T), img, (T - c["start"]) / c["tlen"])
        return finish(img, T, grain, vignette)
    sfkit.run(frame, dur=total, **kw)
