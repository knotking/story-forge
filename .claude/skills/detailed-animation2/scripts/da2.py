"""Detailed Animation2 engine: narrated life stories in a dark cel-vector cartoon style, every frame drawn with Pillow.

A story's film/video.py does `from da2 import *`, writes one draw function per shot and ends with `run_shots(SHOTS, cast=sheet)`.
Everything takes 1080p coordinates (1920x1080, origin top left); shapes are drawn at twice the size and scaled down.

THE SHOT LIST
    def s_room(img, t, T, D):           # img: the 1920x1080 RGB frame to draw on; t: seconds into this shot; T: seconds into the film; D: this shot's length
        img.paste(room(pattern="diamond", props=[("stove", 420), ("crib", 1100)]))
        chibi(img, BOY, 900, 900, h=300, T=T, expr="smile")
    SHOTS = [shot(0, s_room, cam="in", grade="warm", tag="SMILJAN · 1856"),
             shot(line(2), s_next, cam="left", grade="night", trans="dissolve"), ...]
    run_shots(SHOTS, cast=sheet)        # the last line of video.py
  shot(start, draw, cam="in", grade="neutral", trans="cut", tag=None, vig=None)
    start   seconds, always from sfkit: line(i), word("lightning"), line_end(i) + 0.3; never a typed-in number (except 0)
    cam     "in" (push 100->106%), "out", "left", "right", "up", "down" (pans of about 60 px), "in-fast", "still" (a 1.5% drift),
            or cam(z0, z1, x0=0, y0=0, x1=0, y1=0) (zooms; offsets of the view's centre in px). Every shot moves.
    grade   a name in GRADES: neutral, warm, night, tension, sepia, sunset, storm, fire, cold, dawn, card; or a dict like GRADES' values
    trans   how the shot arrives: "cut", "black" (dip to black), "dissolve" (15 frames, the shot before keeps playing under it),
            "flash" (white flash with a scale-pop)
    tag     a location label, boxed in the top right, e.g. "SMILJAN · 1856" (drawn after the camera, so it does not move)
  A frame must depend only on its numbers (t, T): frames are drawn in parallel. `random` is re-seeded for every frame.

DRAWING
  OUT                                   the outline colour #1a1410
  shade(c, k=.75, amb=None), lite(c, k=1.2), mix(a, b, k), rgb(c)    colours; shade() is THE shadow tone of a fill
  ease(x), lerp(a, b, k), clamp(x), smooth(pts, n=6, closed=True)    easing; a smooth curve through points
  rnd(*keys)                            a random number 0..1 that depends only on its arguments (never use random.random() for layout)
  Pen(box)                              a supersampled drawing layer over box=(x0, y0, x1, y1) of the frame, in frame coordinates:
    .poly(pts, fill, w=3)  .blob(pts, fill, w=3) (smoothed)  .ell(box, fill, w=3)  .rbox(box, r, fill, w=3)  .rect(box, fill, w=3)
    .line(pts, fill=OUT, w=4) (round caps and joins)  .limb(pts, fill, w, ow=3) (a thick outlined line)  .arc(box, a0, a1, fill=OUT, w=4)
    .chord(box, a0, a1, fill, w=0)  .text(x, y, s, size, style="serif", fill=OUT, anchor="mm", track=0)
    .inside(region_pts, [(pts, fill), ...])   flat shapes clipped to a region: how a shadow tone is laid on a form
    .image() -> RGBA at 1080p scale     .onto(img)  pastes the layer on the frame.   `with Pen(box).on(img) as p:` does it at the end.
  put(img, sprite, x, y, anchor="mm")   paste an RGBA sprite.   place(img, sprite, x, y, rot=0, scale=1, shadow=10): tilted, with a drop shadow
  text(img, x, y, s, size=40, style="serif", fill="#fff", anchor="mm", track=0, alpha=1, scale=1)   styles are sfkit's: sans, sans-bold,
        serif, serif-bold, serif-italic, mono, old, script.   text_w(s, size, style, track), wrap(s, size, style, width) -> lines
  @static                               decorator: a function whose result is drawn once per process and reused (arguments are the key).
                                        Use it for everything in a shot that does not move; never draw on what it returns (paste it).

CHARACTERS   (one spec, two styles)
  person(name, age="adult", skin=SKIN_LIGHT, hair="#2a1d14", style="short", top=, bottom=, shirt=, accent=, outfit="suit",
         moustache=None, beard=None, glasses=False, hat=None, jaw="square", build=1.0, eyes=) -> spec;  aged(spec, **changes) -> a variant
     age: child | adult | old.   style: short, parted, side, swept, balding, bald, curly, bun, long, pigtails
     outfit: suit, coat, vest, shirt, dress.   moustache: neat, handlebar, walrus.   beard: full, goatee, chops.
     hat: top, bowler, flat, headscarf.   jaw: square, narrow, round, broad.
  chibi(img, spec, x, y, h=300, T=0, face=0, expr="neutral", talk=False, walk=False, arms="down", tilt=0, sil=None, head=None)
     full body, feet at (x, y). face: -1 left, 0 front, 1 right. expr: neutral, smile, worried, angry, sad, surprised.
     arms: down, up, wave, point, hold, hips, reach, back, cradle.   walk=True runs the 4-frame cycle (slide x yourself).
     head: the head's share of the height (default .42 for a child, .36 otherwise).
  bust(img, spec, cx, by, h=820, T=0, face=0, expr="neutral", talk=False, tilt=0, light=-1, sil=None)
     chest-up, bottom edge at y=by, centred on cx. light: -1 lit from the left (shadow on the right), 1 from the right.
  Both bob, blink and tilt by themselves from T; talk=True flaps the mouth (use speaking(T, i): True while line i is spoken).
  sil=True draws the figure pure black; sil="#ff8a1f" adds a rim light of that colour (rim_from=-1 left, 1 right).
  figure(img, x, y, h=420, pose="stand", hat=None, face=1, rim=None, T=0, coat=True, skirt=False)   a black adult silhouette;
     pose: stand, walk, dig, arms_up, sit, lean.     crowd(img, y, n=14, h=260, seed=1, rim=None, T=0, hats=True)   a row of dark heads

SETS   (each returns a cached 1920x1080 image: `img.paste(room(...))`; all take blur=0 and dim=1 for the backdrop of a bust)
  room(wall="#c89a5a", pattern="diamond", floor="#7a4a2a", rug="#a8322e", window=None, props=(), wainscot=None, dark=0, beams=False)
     pattern: dots, diamond, stripes, fleur, brick, planks, none.   window: (kind, x) with kind night, storm, day, dusk, city; window_box(x) is its glass
     props: [(kind, x), (kind, x, {"y": 880, "s": 1.2, "color": "#..."})], standing on the back wall's floor line (y=760) unless "y" is given.
     kinds are PROPS' keys: stove, bed, crib, bookshelf, desk, table, chair, armchair, lamp, oil_lamp, candle, workbench, cabinet, wardrobe,
     chest, shelf, clock, picture, mirror, door, fireplace, coil, motor, blackboard, hatstand, washstand, crate, barrel, globe, bulb.
     dark: 0 to 1, how far the room sinks into night (lamps, stoves and candles still glow)
  workshop(wall="#5d4a42", props=(...), window=("night", 960), ...)   a laboratory: brick, beams, floorboards, hanging bulbs
  street(seed=1, lit=.45, lamps=(380, 1500), moon=True, snow=False, skyline=False)   night terraces, lit windows, street lamps
  stage(cx=960, color="#ffe2a8", floor_y=860, spread=420, bg="#0b0a0e")              near-black, one top-down light cone
  exterior(sky="sunset", hills=2, trees="pine", n_trees=9, ground="#1a1420", sun=None, moon=None, stars=None, clouds=3, sea=False, seed=1)
     sky: sunset, storm, night, dusk, dawn, day, fire.  SKIES holds the gradients; sky_image(name) is the bare sky.
  tabletop(wood="#6b4524", kind="wood")   a table from above (kind: wood, cloth, felt), for inserts
  parchment(seed=1), map_base(lands, names=(), seas=(), compass=(1700, 880))   see MAP

INSERTS   (cached RGBA sprites; put them on a tabletop with place(img, sprite, x, y, rot=12))
  newspaper(name, headline, sub="", date="", w=760, h=980)      envelope(name, w=620, h=380, stamp=True)
  photo(draw=None, caption="", w=380, h=460, stamp=None)        draw(pen, box) paints the picture area; photo_of(spec) makes a sepia portrait
  folder(label, w=640, h=820, seal=True)      coin(r=46, color="#c9a23a", mark="5")      banknote(value="1", w=420, h=190)
  letter(lines, title="", signature="", w=640, h=840)  (also for contracts: seal=True adds a wax seal)
  torn(sprite, edge="bottom", seed=1)         stamp_mark(text, color="#b3262e", size=64)

MAP
  img.paste(map_base(lands=[[(x, y), ...], ...], names=[("NEW YORK", x, y, 30)], seas=[("ATLANTIC OCEAN", x, y, 40)]))
  route(img, pts, k)  a dotted route drawn as far as k (0 to 1);  pin(img, x, y, k=1)  a red pin that drops in;  paperclip(img, x, y)

CARDS AND TYPE
  chapter_card(img, t, D, numeral="II", title="The Turning Field", emblem="bolt")     emblem: bolt, flame, gear, bird, star, tower, sun, wave
  location_tag(img, s, k=1)             (shot(tag=...) does this for you)
  slam(img, s, t, sub=None, color="#f3ead8", size=420, y=520, x=960)    a giant date or number with a scale-pop; t is seconds since it hits
  end_card(img, s, t, D, sub=None)      a closing line (dims what is already drawn)
  caption(img, s, k=1, y=960)           a small serif-italic line at the foot

LIGHT, GRADE AND EFFECTS   (drawn on the frame, after the set)
  glow(img, x, y, r, color="#f2b04a", k=1)   a soft additive light.   cone(img, cx, top, bottom, w0, w1, color, k=1)   a light cone
  fade_in(img, k, draw)   anything at opacity k: draw(layer) draws it (ghosts, things that appear softly)
  darken(img, k)   flash(img, k, color="#fff")   tint(img, color, k)   sepia(img, k=1)   blurred(img, r)   ghost(img, sprite, x, y, k=.4)
  fire(img, x, y, w, h, T, seed=0)           flat cartoon fire rooted along y, w wide, about h tall
  lightning(img, x0, y0, x1, y1, seed=1, k=1, w=6) and strike(T, t0) -> how bright a strike at t0 is now (use it for k and for flash)
  rain(img, T, n=260, slant=.22, k=.5)   snow(img, T, n=160)   smoke(img, x, y, T, n=6, rise=260, size=46, color="#4a4450", seed=0)
  arc(img, p0, p1, T, seed=0, color="#bfe3ff", w=4)   a crackling electric arc    sparks(img, x, y, T, t0, n=14, seed=0)
  bulb(img, x, y, r=46, k=1, T=0)            a glass bulb, lit to k (0 dark, 1 full)

RUNNING
  run_shots(SHOTS, cast=None, dur=None)   works out the shot a frame is in, applies camera, tag, grade, vignette, transition and grain,
                                          and hands the frame function to sfkit.run (so `pyfilm <story> cast | stills | render` work)
  Every run also writes shots.txt beside the stills (build/film/shots.txt): each shot's start, end and middle, and a ready list of
  middles to paste after `stills`.
  cast_sheet(title, specs, extras=())     every character as chibi and bust with a label -> the image film/cast.py's sheet() returns
  speaking(T, i)                          True while narration line i is being spoken

SPEED   A frame costs what moves in it. Sets and inserts are cached per process (a set is drawn once, about half a second, then
  pasted in a few ms); characters and effects are redrawn every frame on a layer no bigger than they are. Keep anything of your own
  that does not move in a @static function, draw moving things through a Pen over a small box, and a film of 2.5 minutes renders in
  three to five minutes on 16 cores. Grain is held for two frames and kept light so the MP4 stays small.
"""
import math, random, functools, hashlib
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageChops, ImageEnhance, ImageOps

try:
    import sfkit
    from sfkit import line, line_end, word, after, font
except ImportError:                                   # outside story-forge: no narration timing, Pillow's own font
    sfkit = None
    from PIL import ImageFont
    def font(size, style="sans"): return ImageFont.load_default(int(size))
    def line(i): return 0.0
    def line_end(i): return 0.0
    def word(w, nth=0, line_no=None, default=None): return default or 0.0
    def after(T, t0, speed=3.0): return (T - t0) * speed if T > t0 else 0.0

W, H, FPS, SS = 1920, 1080, 30, 2
OUT = (26, 20, 16)
BLACK = (9, 7, 7)
SKIN_LIGHT, SKIN_MID, SKIN_DEEP = "#f1c9a0", "#c98d62", "#6e4630"
AMBER, NAVY, RED, FIRE_O, FIRE_Y = "#f2b04a", "#121a2e", "#b3262e", "#ff8a1f", "#ffd34a"


# ------------------------------------------------------------------ colour and numbers
def rgb(c):
    if isinstance(c, str):
        h = c.lstrip("#"); h = "".join(ch * 2 for ch in h) if len(h) == 3 else h; return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))
    return tuple(int(v) for v in c[:3])


def mix(a, b, k):
    a, b = rgb(a), rgb(b); return tuple(int(round(a[i] + (b[i] - a[i]) * k)) for i in range(3))


def shade(c, k=0.75, amb=None):
    """The one shadow tone of a fill: darker by a quarter, leaning a little toward the ambient colour (cool by default)."""
    r, g, b = rgb(c); s = (r * k, g * k, b * k * (0.95 if amb is None else 1))
    if amb is not None: s = tuple(s[i] * 0.86 + rgb(amb)[i] * k * 0.14 for i in range(3))
    return tuple(int(max(0, min(255, v))) for v in s)


def lite(c, k=1.2):
    return tuple(int(max(0, min(255, v * k + (k - 1) * 30))) for v in rgb(c))


def clamp(x, a=0.0, b=1.0): return a if x < a else b if x > b else x
def ease(x): x = clamp(x); return x * x * (3 - 2 * x)
def lerp(a, b, k): return a + (b - a) * k
def _h(*a): return int(hashlib.md5(repr(a).encode()).hexdigest()[:8], 16)          # a stable hash (Python's own changes between runs)
def _rnd(*a): return (_h(*a) % 100000) / 100000.0                                   # a stable random number 0..1 from its arguments
rnd = _rnd                                                                          # public: rnd(i, "anything") is the same on every frame and in every process


def smooth(pts, n=6, closed=True):
    """A smooth curve through the points (Catmull-Rom), as a list of points."""
    P = [tuple(p) for p in pts]; m = len(P); out = []
    if m < 3: return P
    for i in (range(m) if closed else range(m - 1)):
        p0 = P[(i - 1) % m] if (closed or i > 0) else P[0]; p1 = P[i]; p2 = P[(i + 1) % m]; p3 = P[(i + 2) % m] if (closed or i + 2 < m) else P[-1]
        for j in range(n):
            t = j / n; t2 = t * t; t3 = t2 * t
            out.append(tuple(0.5 * (2 * p1[k] + (-p0[k] + p2[k]) * t + (2 * p0[k] - 5 * p1[k] + 4 * p2[k] - p3[k]) * t2 + (-p0[k] + 3 * p1[k] - 3 * p2[k] + p3[k]) * t3) for k in (0, 1)))
    if not closed: out.append(P[-1])
    return out


def _frz(v):
    if isinstance(v, dict): return tuple(sorted((k, _frz(x)) for k, x in v.items()))
    if isinstance(v, (list, tuple)): return tuple(_frz(x) for x in v)
    if callable(v): return getattr(v, "__qualname__", repr(v))
    return v


def static(fn):
    """Draw once per process, reuse after: the result of fn(*args) is kept, keyed on the arguments (lists and dicts are fine)."""
    memo = {}
    @functools.wraps(fn)
    def wrapped(*a, **k):
        key = (_frz(a), _frz(k))
        if key not in memo: memo[key] = fn(*a, **k)
        return memo[key]
    wrapped.memo = memo
    return wrapped


# ------------------------------------------------------------------ the pen: supersampled outlined shapes
class Pen:
    """A drawing layer over box=(x0, y0, x1, y1) of the frame. Coordinates are the frame's; the layer is kept at SS times the size."""

    def __init__(self, box=(0, 0, W, H), ss=SS, bg=(0, 0, 0, 0)):
        x0, y0, x1, y1 = (int(math.floor(box[0])), int(math.floor(box[1])), int(math.ceil(box[2])), int(math.ceil(box[3])))
        self.ox, self.oy, self.w, self.h, self.ss = x0, y0, max(1, x1 - x0), max(1, y1 - y0), ss
        self.im = Image.new("RGBA", (self.w * ss, self.h * ss), bg); self.d = ImageDraw.Draw(self.im); self._img = None

    def P(self, pts): s = self.ss; return [((x - self.ox) * s, (y - self.oy) * s) for x, y in pts]
    def B(self, box): s = self.ss; x0, y0, x1, y1 = box; return [(min(x0, x1) - self.ox) * s, (min(y0, y1) - self.oy) * s, (max(x0, x1) - self.ox) * s, (max(y0, y1) - self.oy) * s]

    def poly(self, pts, fill=None, w=3, outline=OUT):
        P = self.P(pts)
        if fill is not None: self.d.polygon(P, fill=_c(fill))
        if w: self.d.line(P + P[:2], fill=_c(outline), width=max(1, int(round(w * self.ss))), joint="curve")

    def blob(self, pts, fill=None, w=3, outline=OUT, n=6): self.poly(smooth(pts, n), fill, w, outline)
    def rect(self, box, fill=None, w=3, outline=OUT): x0, y0, x1, y1 = box; self.poly([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill, w, outline)

    def ell(self, box, fill=None, w=3, outline=OUT):
        b = self.B(box)
        if b[2] - b[0] < 1 or b[3] - b[1] < 1: return
        self.d.ellipse(b, fill=None if fill is None else _c(fill), outline=_c(outline) if w else None, width=max(1, int(round(w * self.ss))) if w else 0)

    def rbox(self, box, r=10, fill=None, w=3, outline=OUT):
        self.d.rounded_rectangle(self.B(box), radius=r * self.ss, fill=None if fill is None else _c(fill), outline=_c(outline) if w else None, width=max(1, int(round(w * self.ss))) if w else 0)

    def line(self, pts, fill=OUT, w=4):
        P = self.P(pts); ww = max(1, int(round(w * self.ss))); r = ww / 2
        self.d.line(P, fill=_c(fill), width=ww, joint="curve")
        if ww > 2:
            for x, y in (P[0], P[-1]): self.d.ellipse([x - r, y - r, x + r, y + r], fill=_c(fill))

    def limb(self, pts, fill, w=20, ow=3, outline=OUT):
        """A thick rounded line with an outline: an arm, a leg, a pipe."""
        if ow: self.line(pts, outline, w + 2 * ow)
        self.line(pts, fill, w)

    def arc(self, box, a0, a1, fill=OUT, w=4):
        self.d.arc(self.B(box), a0, a1, fill=_c(fill), width=max(1, int(round(w * self.ss))))

    def chord(self, box, a0, a1, fill, w=0, outline=OUT):
        self.d.chord(self.B(box), a0, a1, fill=_c(fill), outline=_c(outline) if w else None, width=int(w * self.ss) if w else 0)

    def text(self, x, y, s, size=30, style="serif", fill=OUT, anchor="mm", track=0):
        m = _text_mask(s, int(size * self.ss), style, track * self.ss)
        px, py = _anchor((x - self.ox) * self.ss, (y - self.oy) * self.ss, m.size, anchor)
        self.im.paste(_c(fill) + (255,), (px, py), m)

    def inside(self, region, shapes):
        """Flat shapes clipped to the region polygon: lays a shadow tone on a form without crossing its outline."""
        R = self.P(region); x0 = max(0, int(min(q[0] for q in R)) - 2); y0 = max(0, int(min(q[1] for q in R)) - 2)
        x1 = min(self.im.width, int(max(q[0] for q in R)) + 3); y1 = min(self.im.height, int(max(q[1] for q in R)) + 3)
        if x1 <= x0 or y1 <= y0: return
        mask = Image.new("L", (x1 - x0, y1 - y0), 0); ImageDraw.Draw(mask).polygon([(x - x0, y - y0) for x, y in R], fill=255)
        for pts, fill in shapes:
            lay = Image.new("L", mask.size, 0); ImageDraw.Draw(lay).polygon([(x - x0, y - y0) for x, y in self.P(pts)], fill=255)
            self.im.paste(_c(fill) + (255,), (x0, y0), ImageChops.multiply(mask, lay))

    def rotate(self, deg, cx, cy):
        """Turn everything drawn so far about the frame point (cx, cy)."""
        bb = self.im.getbbox()
        if abs(deg) < 0.01 or not bb: return
        mx, my = int((bb[2] - bb[0]) * .12) + 8, int((bb[3] - bb[1]) * .12) + 8                    # only the drawn part is turned: much faster
        bb = (max(0, bb[0] - mx), max(0, bb[1] - my), min(self.im.width, bb[2] + mx), min(self.im.height, bb[3] + my))
        part = self.im.crop(bb).rotate(deg, resample=Image.BICUBIC, center=((cx - self.ox) * self.ss - bb[0], (cy - self.oy) * self.ss - bb[1]))
        self.im = Image.new("RGBA", self.im.size, (0, 0, 0, 0)); self.im.paste(part, bb[:2]); self.d = ImageDraw.Draw(self.im)

    def over(self, other):
        """Lay another pen of the same box on top of this one."""
        self.im.alpha_composite(other.im); self.d = ImageDraw.Draw(self.im)

    def image(self):
        return self.im.reduce(self.ss) if self.ss != 1 else self.im          # an exact box filter: the supersampling

    def onto(self, img, sil=None, rim_from=-1):
        sp = self.image()
        if sil: sp = silhouette(sp, None if sil is True else sil, rim_from)
        img.paste(sp, (self.ox, self.oy), sp)

    def on(self, img): self._img = img; return self
    def __enter__(self): return self
    def __exit__(self, *e):
        if e[0] is None and self._img is not None: self.onto(self._img)


def _c(c): return rgb(c) if isinstance(c, str) else tuple(int(v) for v in c)


def silhouette(sprite, rim=None, rim_from=-1, width=5):
    """A sprite turned pure black, with an optional rim light of colour `rim` along the edge that faces rim_from (-1 left, 1 right)."""
    a = sprite.getchannel("A"); out = Image.new("RGBA", sprite.size, BLACK + (0,)); out.putalpha(a)
    if rim:
        sh = ImageChops.offset(a, int(rim_from * width), int(width * 0.4))          # the shape, pushed away from the light
        if rim_from < 0: ImageDraw.Draw(sh).rectangle([sprite.width - width, 0, sprite.width, sprite.height], fill=0)
        else: ImageDraw.Draw(sh).rectangle([0, 0, width, sprite.height], fill=0)
        edge = ImageChops.subtract(a, sh); out.paste(rgb(rim) + (255,), (0, 0), edge); out.putalpha(a)
    return out


def put(img, sprite, x, y, anchor="mm", alpha=1.0):
    """Paste an RGBA sprite with (x, y) at its anchor (l/m/r then t/m/b)."""
    px, py = _anchor(x, y, sprite.size, anchor)
    m = sprite.getchannel("A") if sprite.mode == "RGBA" else None
    if alpha < 1 and m is not None: m = m.point(lambda v: int(v * alpha))
    img.paste(sprite, (px, py), m)


def _anchor(x, y, size, anchor):
    w, h = size
    return int(round(x - {"l": 0, "m": w / 2, "r": w}[anchor[0]])), int(round(y - {"t": 0, "m": h / 2, "b": h}[anchor[1]]))


def place(img, sprite, x, y, rot=0, scale=1.0, shadow=10, alpha=1.0):
    """Lay a sprite (a newspaper, a photograph) centred on (x, y), tilted rot degrees, with a soft drop shadow."""
    sp = sprite
    if scale != 1: sp = sp.resize((max(1, int(sp.width * scale)), max(1, int(sp.height * scale))), Image.LANCZOS)
    if rot: sp = sp.rotate(rot, resample=Image.BICUBIC, expand=True)
    px, py = int(x - sp.width / 2), int(y - sp.height / 2)
    if shadow:
        a = sp.getchannel("A").resize((max(1, sp.width // 4), max(1, sp.height // 4))).filter(ImageFilter.GaussianBlur(max(1, shadow / 5))).resize(sp.size)
        img.paste((0, 0, 0), (px + shadow, py + int(shadow * 1.3)), a.point(lambda v: int(v * 0.5 * alpha)))
    m = sp.getchannel("A")
    if alpha < 1: m = m.point(lambda v: int(v * alpha))
    img.paste(sp, (px, py), m)


# ------------------------------------------------------------------ text
@static
def _text_mask(s, size, style, track):
    f = font(size, style); pad = int(size * 0.35) + 2
    if track:
        ws = [f.getlength(ch) for ch in s]; wtot = sum(ws) + track * (len(s) - 1)
    else: wtot = f.getlength(s)
    asc, desc = f.getmetrics()
    m = Image.new("L", (int(wtot) + 2 * pad, asc + desc + 2 * pad), 0); d = ImageDraw.Draw(m)
    if track:
        x = pad
        for ch, cw in zip(s, ws): d.text((x, pad), ch, font=f, fill=255); x += cw + track
    else: d.text((pad, pad), s, font=f, fill=255)
    return m


def text_w(s, size, style="serif", track=0):
    return font(int(size), style).getlength(s) + track * max(0, len(s) - 1)


def wrap(s, size, style, width):
    out = []; cur = ""
    for wd in s.split():
        if cur and text_w(cur + " " + wd, size, style) > width: out.append(cur); cur = wd
        else: cur = (cur + " " + wd).strip()
    return out + ([cur] if cur else [])


def text(img, x, y, s, size=40, style="serif", fill="#ffffff", anchor="mm", track=0, alpha=1.0, scale=1.0):
    """Text on the frame. anchor: l/m/r then t/m/b. track: extra px between letters (spaced capitals). alpha fades it; scale pops it."""
    if alpha <= 0.004 or not s: return
    m = _text_mask(s, int(size), style, track)
    if scale != 1: m = m.resize((max(1, int(m.width * scale)), max(1, int(m.height * scale))), Image.BICUBIC)
    if alpha < 1: m = m.point(lambda v: int(v * alpha))
    img.paste(_c(fill), _anchor(x, y, m.size, anchor), m)


# ------------------------------------------------------------------ light
@static
def _glow_sprite(r, color):
    y, x = np.mgrid[-r:r, -r:r].astype(np.float32); a = np.clip(1 - np.sqrt(x * x + y * y) / r, 0, 1) ** 2
    return Image.fromarray((a[..., None] * np.array(color, np.float32)).astype(np.uint8), "RGB")


def glow(img, x, y, r, color=AMBER, k=1.0):
    """A soft additive pool of light (a lamp, a window, a fire's glow)."""
    r = max(8, int(r / 8) * 8)
    if k <= 0.01: return
    sp = _glow_sprite(r, rgb(color)); x0, y0 = int(x - r), int(y - r)
    bx = (max(0, x0), max(0, y0), min(img.width, x0 + 2 * r), min(img.height, y0 + 2 * r))
    if bx[2] <= bx[0] or bx[3] <= bx[1]: return
    sp = sp.crop((bx[0] - x0, bx[1] - y0, bx[2] - x0, bx[3] - y0))
    if k != 1: sp = sp.point(lambda v: min(255, int(v * k)))
    img.paste(ImageChops.screen(img.crop(bx), sp), bx[:2])


@static
def _cone_layer(cx, top, bottom, w0, w1, color):
    m = Image.new("L", (W // 4, H // 4), 0); d = ImageDraw.Draw(m)
    d.polygon([((cx - w0 / 2) / 4, top / 4), ((cx + w0 / 2) / 4, top / 4), ((cx + w1 / 2) / 4, bottom / 4), ((cx - w1 / 2) / 4, bottom / 4)], fill=150)
    d.ellipse([(cx - w1 / 2) / 4, (bottom - w1 * 0.11) / 4, (cx + w1 / 2) / 4, (bottom + w1 * 0.11) / 4], fill=190)
    m = m.filter(ImageFilter.GaussianBlur(5)).resize((W, H), Image.BILINEAR)
    g = Image.linear_gradient("L").resize((W, H)).point(lambda v: 255 - int(v * 0.35))            # brighter at the lamp
    return Image.merge("RGB", [ImageChops.multiply(m, g).point(lambda v, c=c: int(v * c / 255)) for c in rgb(color)])


def cone(img, cx=960, top=-40, bottom=860, w0=120, w1=820, color="#ffe2a8", k=1.0):
    """A top-down light cone with its pool on the floor (a gradient: light is allowed one)."""
    lay = _cone_layer(int(cx), int(top), int(bottom), int(w0), int(w1), rgb(color))
    if k != 1: lay = lay.point(lambda v: min(255, int(v * k)))
    img.paste(ImageChops.screen(img, lay))


def darken(img, k):
    """Multiply the frame by k (0 black, 1 unchanged)."""
    if k < 0.999: img.paste(img.point(lambda v: int(v * max(0.0, k))))


def flash(img, k, color="#ffffff"):
    """Blend the frame toward a colour: a lightning flash, an explosion's white frame."""
    if k > 0.004: img.paste(Image.blend(img, Image.new("RGB", img.size, rgb(color)), clamp(k)))


def tint(img, color, k=1.0):
    """Multiply the frame toward a colour (an ambient wash): k=1 is a full multiply."""
    c = rgb(color); luts = []
    for ch in c: f = 1 - k + k * ch / 255; luts += [min(255, int(v * f)) for v in range(256)]
    img.paste(img.point(luts))


def sepia(img, k=1.0):
    """The memory look: desaturate and multiply with #d8b98a."""
    g = ImageOps.colorize(img.convert("L"), (20, 14, 10), (236, 204, 156))
    img.paste(g if k >= 1 else Image.blend(img, g, k))


def blurred(img, r=6):
    """A blurred copy (do this to a set inside a @static function, or pass blur= to the set)."""
    s = img.resize((img.width // 2, img.height // 2), Image.BILINEAR).filter(ImageFilter.GaussianBlur(r / 2)); return s.resize(img.size, Image.BILINEAR)


def ghost(img, sprite, x, y, k=0.4, anchor="mb"):
    """A faded ghost of a sprite (a memory of someone)."""
    put(img, sprite, x, y, anchor, alpha=k)


def fade_in(img, k, draw):
    """Draw something at opacity k (0 to 1): draw(layer) draws it on a copy of the frame, which is then blended in. For ghosts and
    for anything that should appear or vanish softly: fade_in(img, .35, lambda im: chibi(im, BROTHER, 900, 900))."""
    if k <= 0.004: return
    if k >= 1: draw(img); return
    tmp = img.copy(); draw(tmp); img.paste(Image.blend(img, tmp, clamp(k)))


def vgrad(stops, w=W, h=H):
    """A vertical gradient image from [(0, colour), (.6, colour), (1, colour)] (skies, windows)."""
    ys = np.linspace(0, 1, h, dtype=np.float32); pos = [s[0] for s in stops]; cols = np.array([rgb(s[1]) for s in stops], np.float32)
    col = np.stack([np.interp(ys, pos, cols[:, i]) for i in range(3)], 1)
    return Image.fromarray(np.repeat(col[:, None, :], w, 1).astype(np.uint8), "RGB")


# ------------------------------------------------------------------ characters
def person(name, age="adult", skin=SKIN_LIGHT, hair="#2a1d14", style="short", top="#3a4a66", bottom="#2b2a33", shirt="#e9e2d0", accent="#8a2c2c",
           outfit="suit", moustache=None, beard=None, glasses=False, hat=None, jaw="square", build=1.0, eyes="#2a1d14", shoes="#201812"):
    """A character, defined once. chibi() and bust() both draw from this, so the two styles stay one person."""
    return dict(name=name, age=age, skin=skin, hair=hair, style=style, top=top, bottom=bottom, shirt=shirt, accent=accent, outfit=outfit,
                moustache=moustache, beard=beard, glasses=glasses, hat=hat, jaw=jaw, build=build, eyes=eyes, shoes=shoes)


def aged(spec, **changes):
    """The same person at another age or in other clothes: aged(TESLA, name="Old Tesla", age="old", hair="#9a9590")."""
    s = dict(spec); s.update(changes); return s


def speaking(T, i):
    """True while narration line i is being spoken (for talk=)."""
    return line(i) <= T < line_end(i)


def _blink(spec, T): return ((T + _rnd(spec["name"]) * 4) % (3.4 + _rnd(spec["name"], 2) * 1.4)) < 0.075
_MOUTH = (0, 1, 2, 1, 0, 2, 1, 2, 0, 1)
def _talk(talk, T): return _MOUTH[int(T * 9) % len(_MOUTH)] if talk else None


def _top_arc(cx, cy, rx, ry, a0=200, a1=340, n=9):
    return [(cx + rx * math.cos(math.radians(a0 + (a1 - a0) * i / (n - 1))), cy + ry * math.sin(math.radians(a0 + (a1 - a0) * i / (n - 1)))) for i in range(n)]


def chibi(img, spec, x, y, h=300, T=0.0, face=0, expr="neutral", talk=False, walk=False, arms="down", tilt=None, sil=None, rim_from=-1, head=None, bob=True, blink=True):
    """The chibi version, full body, feet at (x, y), h px tall. See the file's docstring for the options."""
    u = h / 100.0; child = spec["age"] == "child"; hs = (head or (0.42 if child else 0.36)) / 0.42
    skin, hair, top, bot = spec["skin"], spec["hair"], spec["top"], spec["bottom"]; dress = spec["outfit"] == "dress"
    ow = max(2.5, h / 62)                                                    # outline: 4 to 6 px at the usual sizes
    f = int(T * 7) % 4 if walk else -1
    by = (math.sin(T * math.pi) * 0.9 * u if bob else 0) - (1.6 * u if f in (1, 3) else 0)
    if tilt is None: tilt = math.sin(T * 0.9 + _rnd(spec["name"], 3) * 6) * 2.5
    p = Pen((x - 62 * u, y - 132 * u, x + 62 * u, y + 5 * u))
    X = lambda a: x + a * u
    Y = lambda b: y + b * u
    hx, hy = X(0), Y(-100 + 21 * hs) + by; rx, ry = 23 * u * hs, 21 * u * hs
    nk = hy + ry * 0.86                                                     # where the head meets the body
    sd = 1 if face >= 0 else -1                                             # the shadow falls on the far side
    # back hair
    if spec["style"] == "long" and not spec["hat"]:
        p.blob([(hx - rx * 1.08, hy - ry * .2), (hx - rx * 1.15, hy + ry * 1.2), (hx, hy + ry * 1.45), (hx + rx * 1.15, hy + ry * 1.2), (hx + rx * 1.08, hy - ry * .2), (hx, hy - ry)], hair, ow)
    if spec["style"] == "pigtails":
        for s in (-1, 1): p.blob([(hx + s * rx * .95, hy), (hx + s * rx * 1.5, hy + ry * .3), (hx + s * rx * 1.35, hy + ry * 1.1), (hx + s * rx * 1.0, hy + ry * .7)], hair, ow)
    # legs
    step = {0: (5, -5), 2: (-5, 5)}.get(f, (0, 0)); lift = {0: (0, 2.5), 2: (2.5, 0)}.get(f, (0, 0)); fd = face if face else 1
    for i, s in enumerate((-1, 1)):
        fxp = X(s * 6.5 + step[i] * fd); fy = Y(-5 - lift[i])
        p.limb([(X(s * 6), Y(-24) + by), (fxp, fy)], shade(bot) if (walk and step[i] * fd < 0) or (dress) else bot, 9.5 * u if not dress else 6 * u, ow)
        p.ell((fxp - 7 * u + fd * 1.5 * u, fy - 1.5 * u, fxp + 7 * u + fd * 1.5 * u, fy + 5.5 * u), spec["shoes"], ow)
    # arms behind the body (the far arm)
    sh_y = nk + 5 * u
    hands = _chibi_arms(arms, T, face, u, walk, f)
    def arm(s):
        hxp, hyp = hands[s]; sx = X(s * 11.5)
        p.limb([(sx, sh_y), (sx + (hxp * u - s * 11.5 * u) * .55 + s * 2 * u, sh_y + (hyp * u) * .5 + 2 * u), (X(hxp), sh_y + hyp * u)], top, 6.6 * u, ow)
        p.ell((X(hxp) - 3.8 * u, sh_y + hyp * u - 3.8 * u, X(hxp) + 3.8 * u, sh_y + hyp * u + 3.8 * u), skin, ow * .8)
    front = arms in ("hold", "cradle", "point", "reach", "hips")
    if not front: arm(-1); arm(1)
    # body
    bt, bb = nk - 2 * u, Y(-21) + by
    if dress:
        bb = Y(-9) + by * .5
        body = [(X(-10.5), bt), (X(10.5), bt), (X(13), bt + 16 * u), (X(20), bb), (X(-20), bb), (X(-13), bt + 16 * u)]
    else:
        body = [(X(-11), bt), (X(11), bt), (X(14), bb), (X(-14), bb)]
    p.poly(body, top, 0)
    p.inside(body, [([(X(sd * 5), bt), (X(sd * 22), bt), (X(sd * 22), bb), (X(sd * 8), bb)], shade(top))])
    if spec["outfit"] in ("suit", "coat", "vest") and not dress:
        p.poly([(X(-4), bt), (X(4), bt), (X(0), bt + 13 * u)], spec["shirt"], ow * .6)
        if spec["outfit"] == "vest": p.line([(X(0), bt + 13 * u), (X(0), bb)], OUT, ow * .6)
        else: p.poly([(X(-1.6), bt + 2 * u), (X(1.6), bt + 2 * u), (X(1.2), bt + 10 * u), (X(0), bt + 12 * u), (X(-1.2), bt + 10 * u)], spec["accent"], ow * .5)
    elif dress:
        p.line([(X(-12.5), bt + 16 * u), (X(12.5), bt + 16 * u)], spec["accent"], 2.4 * u)
        p.poly([(X(-5), bt), (X(5), bt), (X(0), bt + 6 * u)], spec["shirt"], ow * .6)
    p.poly(body, None, ow)
    if not dress: p.line([(X(-13.5), bb - 1 * u), (X(13.5), bb - 1 * u)], shade(bot, .6), 2 * u)        # belt
    if front: arm(-1); arm(1)
    # head, on its own layer so it can tilt
    q = Pen((x - 62 * u, y - 132 * u, x + 62 * u, y + 5 * u))
    fx = face * 5.5 * u * hs
    hb = (hx - rx, hy - ry, hx + rx, hy + ry)
    for s in (-1, 1):
        if face != s: q.ell((hx - s * rx * 1.0 - 3.5 * u, hy - 1 * u, hx - s * rx * 1.0 + 3.5 * u, hy + 8 * u), skin, ow * .8)      # ears
    q.ell(hb, skin, 0); q.chord(hb, -62, 62, shade(skin)) if sd > 0 else q.chord(hb, 118, 242, shade(skin))
    q.ell((hx - rx * .93 + sd * -rx * .14, hy - ry * .95, hx + rx * .93 + sd * -rx * .14, hy + ry * .95), skin, 0)                   # leaves a crescent of shadow
    q.ell(hb, None, ow)
    _chibi_hair(q, spec, hx, hy, rx, ry, fx, ow, u * hs)
    es = u * hs; ey = hy + 3.5 * es; big = 1.25 if expr == "surprised" else 1.0
    blink = blink and _blink(spec, T)
    for s in (-1, 1):
        ex = hx + fx + s * 8.6 * es
        if blink or expr == "sleep": q.line([(ex - 3.6 * es, ey + es), (ex + 3.6 * es, ey + es)], OUT, ow * .9)
        else:
            q.ell((ex - 3.3 * es * big, ey - 4.3 * es * big, ex + 3.3 * es * big, ey + 4.3 * es * big), OUT, 0)
            q.ell((ex - 2.2 * es, ey - 3.3 * es, ex + 0.2 * es, ey - 0.9 * es), (255, 255, 255), 0)
        br = {"worried": (-2.2, 0), "sad": (-2.4, 0.4), "angry": (2.2, 1.5), "surprised": (0, -2.5)}.get(expr)
        if br:
            q.line([(ex - s * 4.4 * es, ey - 7.4 * es + (br[1] + br[0]) * es), (ex + s * 4.4 * es, ey - 7.4 * es + br[1] * es)], mix(hair, OUT, .5), ow * .9)
        if child: q.ell((ex - 3.6 * es + s * 2.5 * es, ey + 6 * es, ex + 3.6 * es + s * 2.5 * es, ey + 9.6 * es), mix(skin, "#e8806a", .45), 0)
    if spec["glasses"]:
        for s in (-1, 1): q.ell((hx + fx + s * 8.6 * es - 6 * es, ey - 6 * es, hx + fx + s * 8.6 * es + 6 * es, ey + 6 * es), None, ow * .6)
        q.line([(hx + fx - 2.6 * es, ey), (hx + fx + 2.6 * es, ey)], OUT, ow * .6)
    my = hy + 12.2 * es; mx = hx + fx; m = _talk(talk, T)
    if spec["beard"]:
        q.blob([(hx - rx * .86, hy + 4 * es), (hx - rx * .7, hy + ry * .78), (hx, hy + ry * 1.12), (hx + rx * .7, hy + ry * .78), (hx + rx * .86, hy + 4 * es), (mx + 7 * es, my - 2.5 * es), (mx, my - 4 * es), (mx - 7 * es, my - 2.5 * es)], hair, ow * .8)
    if spec["moustache"]:
        mw = 8.5 if spec["moustache"] == "walrus" else 6.5
        q.blob([(mx, my - 5 * es), (mx + mw * es, my - 2.6 * es), (mx + (mw - 1) * es, my - (0 if spec["moustache"] != "handlebar" else 4) * es), (mx, my - 2.2 * es), (mx - (mw - 1) * es, my - (0 if spec["moustache"] != "handlebar" else 4) * es), (mx - mw * es, my - 2.6 * es)], hair, ow * .6)
        my += 1.8 * es
    if m in (1, 2):
        q.ell((mx - 3.4 * es, my - (1.4 + m) * es, mx + 3.4 * es, my + (1.2 + m * 1.2) * es), (92, 30, 30), ow * .7)
    elif expr == "surprised": q.ell((mx - 2.4 * es, my - 2 * es, mx + 2.4 * es, my + 3 * es), (92, 30, 30), ow * .7)
    elif expr in ("sad", "angry", "worried"): q.arc((mx - 4.5 * es, my - .5 * es, mx + 4.5 * es, my + 6 * es), 200, 340, OUT, ow * .9)
    elif expr == "smile":
        q.chord((mx - 5.5 * es, my - 6 * es, mx + 5.5 * es, my + 3.6 * es), 0, 180, (92, 30, 30), 0); q.arc((mx - 5.5 * es, my - 6 * es, mx + 5.5 * es, my + 3.6 * es), 0, 180, OUT, ow * .8)
        q.line([(mx - 5.3 * es, my - 1.2 * es), (mx + 5.3 * es, my - 1.2 * es)], OUT, ow * .8)
    else: q.arc((mx - 4 * es, my - 4.5 * es, mx + 4 * es, my + 1.6 * es), 25, 155, OUT, ow * .9)
    _chibi_hat(q, spec, hx, hy, rx, ry, ow, u * hs)
    q.rotate(-tilt, hx, nk)
    p.over(q); p.onto(img, sil, rim_from)


def _chibi_arms(arms, T, face, u, walk, f):
    """Hand positions (x from the centre line, y below the shoulder), in units, for the left (-1) and right (1) arm."""
    fd = face if face else 1; sw = {0: 5, 2: -5}.get(f, 0) if walk else 0
    H = {-1: (-17, 25), 1: (17, 25)}
    if walk: H = {-1: (-16 - sw * fd, 24), 1: (16 + sw * fd, 24)}
    if arms == "up": H = {-1: (-21, -22), 1: (21, -22)}
    elif arms == "wave": H = {-fd: (-fd * 17, 25), fd: (fd * (22 + 3 * math.sin(T * 9)), -18 + 2 * math.cos(T * 9))}
    elif arms == "point": H = {-fd: (-fd * 17, 25), fd: (fd * 31, 1)}
    elif arms == "reach": H = {-fd: (-fd * 17, 25), fd: (fd * 27, -14)}
    elif arms == "hold": H = {-1: (-6 + fd * 9, 12), 1: (6 + fd * 9, 12)}
    elif arms == "cradle": H = {-1: (5, 15), 1: (-5, 18)}
    elif arms == "hips": H = {-1: (-13, 17), 1: (13, 17)}
    elif arms == "back": H = {-1: (-9, 24), 1: (9, 24)}
    return H


def _chibi_hair(q, spec, hx, hy, rx, ry, fx, ow, e):
    st, hair = spec["style"], spec["hair"]
    if spec["hat"] == "headscarf" or st == "bald": return
    if st == "balding":
        for s in (-1, 1): q.blob([(hx + s * rx * .72, hy - ry * .62), (hx + s * rx * 1.08, hy - ry * .15), (hx + s * rx * 1.05, hy + ry * .3), (hx + s * rx * .86, hy + ry * .05)], hair, ow * .8)
        return
    top = _top_arc(hx, hy, rx * 1.07, ry * 1.09, 193, 347, 11)
    px = fx * 0.6
    fr = {"short": [(.80, -.22), (.45, -.50), (0, -.44), (-.45, -.50), (-.80, -.22)],
          "side": [(.84, -.12), (.50, -.58), (-.20, -.66), (-.62, -.42), (-.84, -.20)],
          "swept": [(.84, -.10), (.60, -.60), (0, -.50), (-.60, -.60), (-.84, -.10)],
          "curly": [(.82, -.18), (.42, -.40), (0, -.48), (-.42, -.40), (-.82, -.18)]}.get(st, [(.86, -.02), (.60, -.46), (.12, -.80), (-.12, -.80), (-.60, -.46), (-.86, -.02)])   # parted, long, bun, pigtails
    inner = [(hx + px + a * rx, hy + b * ry) for a, b in fr]
    q.poly(smooth(top + [(hx + rx * 1.06, hy + inner[0][1] - hy)] + inner + [(hx - rx * 1.06, hy + inner[-1][1] - hy)], 4), hair, ow)
    if st == "curly":
        for i, (cx, cy) in enumerate(_top_arc(hx, hy, rx * 1.02, ry * 1.04, 190, 350, 8)): q.ell((cx - 6 * e, cy - 6 * e, cx + 6 * e, cy + 6 * e), hair, ow * .8)
        q.ell((hx - rx * .8, hy - ry * 1.0, hx + rx * .8, hy - ry * .35), hair, 0)
    if st == "bun": q.ell((hx - 8 * e, hy - ry - 11 * e, hx + 8 * e, hy - ry + 3 * e), hair, ow)
    q.arc((hx - rx * .7, hy - ry * .98, hx + rx * .3, hy - ry * .2), 200, 262, lite(hair, 1.5), ow * .7)                              # the one highlight


def _chibi_hat(q, spec, hx, hy, rx, ry, ow, e):
    hat = spec["hat"]; col = spec["accent"]
    if hat == "headscarf":
        q.poly(smooth(_top_arc(hx, hy, rx * 1.1, ry * 1.12, 170, 370, 13) + [(hx + rx * .72, hy + ry * .2), (hx + rx * .6, hy - ry * .42), (hx, hy - ry * .62), (hx - rx * .6, hy - ry * .42), (hx - rx * .72, hy + ry * .2)], 4), col, ow)
        q.blob([(hx - 4 * e, hy + ry * .98), (hx + 4 * e, hy + ry * .98), (hx + 6 * e, hy + ry * 1.25), (hx - 6 * e, hy + ry * 1.25)], col, ow * .8)
    elif hat == "top":
        q.rect((hx - rx * .62, hy - ry * 1.95, hx + rx * .62, hy - ry * .8), "#1e1c22", ow); q.rbox((hx - rx * 1.05, hy - ry * .95, hx + rx * 1.05, hy - ry * .72), 3 * e, "#1e1c22", ow)
        q.rect((hx - rx * .62, hy - ry * 1.12, hx + rx * .62, hy - ry * .95), col, 0)
    elif hat == "bowler":
        q.chord((hx - rx * .78, hy - ry * 1.65, hx + rx * .78, hy - ry * .2), 180, 360, "#2a2622", ow); q.rbox((hx - rx * 1.1, hy - ry * .98, hx + rx * 1.1, hy - ry * .78), 3 * e, "#2a2622", ow)
    elif hat == "flat":
        q.blob([(hx - rx * 1.0, hy - ry * .7), (hx - rx * .7, hy - ry * 1.2), (hx + rx * .5, hy - ry * 1.25), (hx + rx * 1.25, hy - ry * .78), (hx + rx * .4, hy - ry * .7)], col, ow)


_JAW = {"square": (14.8, 8.2, -39.5), "narrow": (11.6, 5.2, -37.4), "round": (14.2, 7.0, -39.5), "broad": (16.2, 9.4, -39.8)}


def bust(img, spec, cx, by, h=820, T=0.0, face=0, expr="neutral", talk=False, tilt=None, light=-1, sil=None, rim_from=-1, bob=True, blink=True):
    """The realistic-toon version, chest-up: bottom edge at y=by, centred on cx, h px from chest to crown."""
    u = h / 100.0; skin, hair, top = spec["skin"], spec["hair"], spec["top"]; old = spec["age"] == "old"; b = spec["build"]
    ow = max(3, h / 165); thin = ow * .62; sh = -light                                 # sh: the side the shadow falls on
    bb = math.sin(T * math.pi) * 0.35 * u if bob else 0
    if tilt is None: tilt = math.sin(T * 0.8 + _rnd(spec["name"], 3) * 6) * 2.2
    box = (cx - 60 * u, by - 122 * u, cx + 60 * u, by + 2)
    p = Pen(box); q = Pen(box)
    X = lambda a: cx + a * u
    Y = lambda v: by + v * u + bb
    jw, cw, chin = _JAW.get(spec["jaw"], _JAW["square"]); dress = spec["outfit"] == "dress"; sb = b * (0.8 if dress else 1.0)
    # back hair
    if spec["style"] == "long" and spec["hat"] != "headscarf":
        p.blob([(X(-20), Y(-82)), (X(-25), Y(-52)), (X(-23), Y(-24)), (X(23), Y(-24)), (X(25), Y(-52)), (X(20), Y(-82)), (X(0), Y(-92))], hair, ow)
    # torso
    Yb = lambda v: by + v * u + bb * .4
    torso = [(X(-9), Yb(-32)), (X(-27 * sb), Yb(-28.5)), (X(-42 * sb), Yb(-22)), (X(-48 * sb), Yb(-8)), (X(-50 * sb), by + 4), (X(50 * sb), by + 4), (X(48 * sb), Yb(-8)), (X(42 * sb), Yb(-22)), (X(27 * sb), Yb(-28.5)), (X(9), Yb(-32))]
    tor = smooth(torso[:4], 5, False) + smooth(torso[6:], 5, False); tor = tor[:len(tor) // 2] + [torso[4], torso[5]] + tor[len(tor) // 2:]
    p.poly(tor, top, 0)
    p.inside(tor, [([(X(sh * 17), Yb(-34)), (X(sh * 60), Yb(-34)), (X(sh * 60), by + 6), (X(sh * 27), by + 6)], shade(top))])
    of = spec["outfit"]
    if of in ("suit", "coat", "vest"):
        p.poly([(X(-9), Yb(-32.5)), (X(9), Yb(-32.5)), (X(0), Yb(-3 if of != "coat" else -10))], spec["shirt"], thin)
        if of == "vest":
            p.poly([(X(-9.5), Yb(-31)), (X(-4), Yb(-14)), (X(0), Yb(-4)), (X(4), Yb(-14)), (X(9.5), Yb(-31)), (X(17), Yb(-22)), (X(15), by + 4), (X(-15), by + 4), (X(-17), Yb(-22))], spec["bottom"], thin)
        p.poly([(X(-2.3), Yb(-30)), (X(2.3), Yb(-30)), (X(3), Yb(-26)), (X(-3), Yb(-26))], spec["accent"], thin)                     # the knot
        p.poly([(X(-2.6), Yb(-26)), (X(2.6), Yb(-26)), (X(3.8), Yb(-9)), (X(0), Yb(-5)), (X(-3.8), Yb(-9))], spec["accent"], thin)
        if of != "vest":
            for s in (-1, 1):                                                                                                         # lapels
                p.poly([(X(s * 9), Yb(-32.5)), (X(s * 17.5), Yb(-23)), (X(s * 10.5), Yb(-19)), (X(s * 1.2), Yb(-2 if of != "coat" else -9)), (X(0), Yb(-3 if of != "coat" else -10))], shade(top, .86) if s != sh else shade(top, .68), thin)
            if of == "coat":
                for k in range(2): p.ell((X(-1.6), Yb(-6 + k * 5) - 1.6 * u, X(1.6), Yb(-6 + k * 5) + 1.6 * u), shade(top, .5), thin)
                p.line([(X(0), Yb(-10)), (X(0), by + 4)], OUT, thin)
    elif of == "shirt":
        p.line([(X(0), Yb(-31)), (X(0), by + 4)], OUT, thin)
        for k in range(3): p.ell((X(-1.2), Yb(-24 + k * 8) - 1.2 * u, X(1.2), Yb(-24 + k * 8) + 1.2 * u), shade(top, .5), 0)
    elif dress:
        p.blob([(X(-11), Yb(-32)), (X(11), Yb(-32)), (X(13), Yb(-25)), (X(0), Yb(-20)), (X(-13), Yb(-25))], spec["shirt"], thin)       # a lace collar
        p.ell((X(-2.6), Yb(-25.5), X(2.6), Yb(-20.5)), spec["accent"], thin)                                                         # brooch
        p.line([(X(-30 * sb), Yb(-10)), (X(-12), Yb(-2)), (X(12), Yb(-2)), (X(30 * sb), Yb(-10))], shade(top, .6), thin)
    p.poly(tor, None, ow)
    # neck
    nw = 7.2 * jw / 14.8 + (1.2 if b > 1.05 else 0)
    neck = [(X(-nw), Y(-46)), (X(nw), Y(-46)), (X(nw + 1.2), Yb(-29.5)), (X(0), Yb(-27)), (X(-nw - 1.2), Yb(-29.5))]
    p.poly(neck, skin, 0); p.inside(neck, [([(X(-nw - 2), Y(-47)), (X(nw + 2), Y(-47)), (X(nw + 2), Y(-36.5)), (X(sh * 2), Y(-34.5)), (X(-nw - 2), Y(-37))], shade(skin))]); p.poly(neck, None, ow)
    if of in ("suit", "coat", "vest", "shirt"):                                                                                       # collar
        for s in (-1, 1): p.poly([(X(s * (nw + 1.6)), Yb(-35.5)), (X(s * 1.2), Yb(-30.5)), (X(s * 5.2), Yb(-25.5)), (X(s * (nw + 3.2)), Yb(-30))], spec["shirt"] if of != "shirt" else lite(top, 1.1), thin)
    # ---- head (own layer: it tilts)
    fx = face * 2.3 * u; hc = Y(-64)
    for s in (-1, 1):
        if face != s: q.ell((X(-s * 18.3) - 2.8 * u, Y(-66.5), X(-s * 18.3) + 2.8 * u, Y(-56.5)), skin, ow)
    R = [(0, -88.5), (9.5, -87.3), (15.6, -81), (17.6, -71), (17.5, -62), (16.6, -54.5), (jw, -46.6), (cw, chin - 0.6), (0, chin + 0.4)]
    if old or spec["jaw"] == "narrow": R[5] = (16.0 - (0.9 if old else 0), -54.5)
    face_pts = smooth([(X(a), Y(v)) for a, v in R] + [(X(-a), Y(v)) for a, v in R[-2:0:-1]], 5)
    q.poly(face_pts, skin, 0)
    shapes = [([(X(sh * 19), Y(-74)), (X(sh * 13.4), Y(-67)), (X(sh * 12.2), Y(-58)), (X(sh * 10.2), Y(-50)), (X(sh * 4.5), Y(-42.5)), (X(sh * 1.5), Y(chin + 2)), (X(sh * 20), Y(chin + 2))], shade(skin))]
    if old:                                                                                                                           # a hollow under the lit cheekbone
        shapes.append((smooth([(X(-sh * 17), Y(-57)), (X(-sh * 12.4), Y(-55.5)), (X(-sh * 10.6), Y(-49.5)), (X(-sh * 13.5), Y(-45.5)), (X(-sh * 18), Y(-48))], 4), shade(skin, .88)))
    q.inside(face_pts, shapes)
    # nose: a defined line on the shadow side, with a wedge of shadow
    ns = face if face else sh
    q.poly([(X(0) + fx + ns * 1.0 * u, Y(-66)), (X(0) + fx + ns * 4.0 * u, Y(-54.2)), (X(0) + fx + ns * 0.4 * u, Y(-52.6))], shade(skin), 0)
    q.line([(X(0) + fx + ns * 1.3 * u, Y(-67.5)), (X(0) + fx + ns * 2.0 * u, Y(-60)), (X(0) + fx + ns * 4.2 * u, Y(-54.6)), (X(0) + fx + ns * 3.2 * u, Y(-52.6)), (X(0) + fx + ns * 0.3 * u, Y(-52.2))], OUT, thin * 1.15)
    q.arc((X(0) + fx - ns * 4.2 * u, Y(-55.5), X(0) + fx - ns * 1.0 * u, Y(-52)), 30 if ns > 0 else 60, 120 if ns > 0 else 150, OUT, thin)
    # eyes: narrowed almonds under a heavy lid
    ey = Y(-65.2); ew = 4.1 * u; eh = (2.5 if expr == "surprised" else 1.25 if expr == "angry" else 1.75) * u; blink = blink and _blink(spec, T)
    brow_col = mix(hair, OUT, .35) if rgb(hair)[0] < 150 else shade(hair, .6)
    for s in (-1, 1):
        ex = X(s * 7.7) + fx
        if blink: q.line([(ex - ew, ey + .3 * u), (ex, ey + .9 * u), (ex + ew, ey + .3 * u)], OUT, thin * 1.3)
        else:
            eye = smooth([(ex - ew, ey + .25 * u), (ex - ew * .35, ey - eh), (ex + ew * .45, ey - eh), (ex + ew, ey + .1 * u), (ex + ew * .4, ey + eh * .85), (ex - ew * .45, ey + eh * .85)], 4)
            q.poly(eye, (244, 238, 226), 0)
            ix = ex + face * 0.9 * u
            q.inside(eye, [([(ix - 1.9 * u, ey - 3 * u), (ix + 1.9 * u, ey - 3 * u), (ix + 1.9 * u, ey + 3 * u), (ix - 1.9 * u, ey + 3 * u)], spec["eyes"])])
            q.ell((ix - 1.0 * u, ey - 1.05 * u, ix - 0.1 * u, ey - 0.15 * u), (255, 255, 255), 0)
            q.poly(eye, None, thin * .8)
            q.line([(ex - ew * 1.08, ey + .35 * u), (ex - ew * .35, ey - eh), (ex + ew * .45, ey - eh), (ex + ew * 1.08, ey + .1 * u)], OUT, thin * 1.5)       # the lid
        if old: q.line([(ex - ew * .7, ey + eh + 1.4 * u), (ex + ew * .6, ey + eh + 1.7 * u)], shade(skin, .62), thin * .8)                                   # under-eye line
        bi, bo = {"angry": (-67.6, -72.2), "worried": (-73.2, -70.2), "sad": (-73.0, -69.8), "surprised": (-74.5, -75), "smile": (-71.3, -72.4)}.get(expr, (-71.0, -72.2))
        bt = 1.9 * u * (1.25 if spec["age"] != "child" and not dress else .8)
        q.poly([(ex - s * 4.6 * u, Y(bi)), (ex + s * 1 * u, Y((bi + bo) / 2 - .9)), (ex + s * 5.4 * u, Y(bo + 1.2)), (ex + s * 5.2 * u, Y(bo + 2.1)), (ex + s * 1 * u, Y((bi + bo) / 2 + .6)), (ex - s * 4.4 * u, Y(bi) + bt)], brow_col, thin * .7)
    if old:
        for k in range(2): q.line([(X(-8 + k), Y(-77 - k * 3.2)), (X(0), Y(-77.6 - k * 3.2)), (X(8 - k), Y(-77 - k * 3.2))], shade(skin, .62), thin * .8)
        for s in (-1, 1): q.line([(X(s * 5.2) + fx, Y(-53)), (X(s * 7.2) + fx, Y(-49)), (X(s * 6.6) + fx, Y(-45.5))], shade(skin, .62), thin * .9)
    if spec["glasses"]:
        for s in (-1, 1): q.ell((X(s * 7.7) + fx - 5.6 * u, ey - 4.6 * u, X(s * 7.7) + fx + 5.6 * u, ey + 4.8 * u), None, thin)
        q.line([(X(-2.1) + fx, ey - .5 * u), (X(2.1) + fx, ey - .5 * u)], OUT, thin)
    # beard under the mouth, moustache over it
    mx = X(0) + fx * 1.05; my = Y(-46.6 if not spec["moustache"] else -45.8); m = _talk(talk, T)
    if spec["beard"] == "full":
        q.blob([(X(-16.6), Y(-60)), (X(-jw - .6), Y(-46)), (X(-cw - 1), Y(chin + 2)), (X(0), Y(chin + 6)), (X(cw + 1), Y(chin + 2)), (X(jw + .6), Y(-46)), (X(16.6), Y(-60)), (X(11), Y(-51)), (mx + 6 * u, my - 3.6 * u), (mx, my - 4.6 * u), (mx - 6 * u, my - 3.6 * u), (X(-11), Y(-51))], hair, ow * .8)
        q.blob([(mx - 4.4 * u, my - .6 * u), (mx, my - 1.3 * u), (mx + 4.4 * u, my - .6 * u), (mx, my + 2.2 * u)], shade(skin, .9), 0)
    elif spec["beard"] == "goatee":
        q.blob([(mx - 4.6 * u, my + 2 * u), (mx + 4.6 * u, my + 2 * u), (X(cw * .8), Y(chin + 1)), (X(0), Y(chin + 4.5)), (X(-cw * .8), Y(chin + 1))], hair, ow * .8)
    elif spec["beard"] == "chops":
        for s in (-1, 1): q.blob([(X(s * 17.4), Y(-66)), (X(s * 13.4), Y(-64)), (X(s * 11.2), Y(-52)), (X(s * 8.6), Y(-46)), (X(s * (cw + 1.5)), Y(chin + .6)), (X(s * (jw + .9)), Y(-45.6)), (X(s * 17.2), Y(-54))], hair, ow * .8)
    if m in (1, 2):
        mo = smooth([(mx - 4.2 * u, my), (mx, my - (.5 + m * .35) * u), (mx + 4.2 * u, my), (mx, my + (.9 + m * 1.5) * u)], 4)
        q.poly(mo, (84, 28, 30), 0)
        if m == 2: q.inside(mo, [([(mx - 5 * u, my - 2 * u), (mx + 5 * u, my - 2 * u), (mx + 5 * u, my + .5 * u), (mx - 5 * u, my + .5 * u)], (240, 234, 220))])
        q.poly(mo, None, thin)
    elif expr == "surprised": q.ell((mx - 2.4 * u, my - 1.6 * u, mx + 2.4 * u, my + 2.8 * u), (84, 28, 30), thin)
    else:
        dy = {"smile": -1.5, "sad": 1.3, "worried": .9, "angry": 1.1}.get(expr, .35)
        q.line([(mx - 5 * u, my + dy * u), (mx - 2.2 * u, my - dy * .15 * u), (mx + 2.2 * u, my - dy * .15 * u), (mx + 5 * u, my + dy * u)], OUT, thin * 1.25)
        if not spec["beard"]: q.line([(mx - 2 * u, my + 2.9 * u), (mx + 2 * u, my + 2.9 * u)], shade(skin, .7), thin)                    # under the lower lip
    ms = spec["moustache"]
    if ms:
        nb = Y(-51.3)
        if ms == "walrus": mp = [(mx, nb), (mx + 5 * u, nb + .6 * u), (mx + 9.6 * u, nb + 6.4 * u), (mx + 5.6 * u, nb + 6.2 * u), (mx, nb + 4.6 * u), (mx - 5.6 * u, nb + 6.2 * u), (mx - 9.6 * u, nb + 6.4 * u), (mx - 5 * u, nb + .6 * u)]
        elif ms == "handlebar": mp = [(mx, nb + .3 * u), (mx + 5 * u, nb + 1.2 * u), (mx + 9.5 * u, nb - 1.2 * u), (mx + 6.5 * u, nb + 4 * u), (mx, nb + 3.4 * u), (mx - 6.5 * u, nb + 4 * u), (mx - 9.5 * u, nb - 1.2 * u), (mx - 5 * u, nb + 1.2 * u)]
        else: mp = [(mx, nb + .4 * u), (mx + 4.4 * u, nb + 1.2 * u), (mx + 7.4 * u, nb + 4.2 * u), (mx + 3.6 * u, nb + 3.9 * u), (mx, nb + 3.0 * u), (mx - 3.6 * u, nb + 3.9 * u), (mx - 7.4 * u, nb + 4.2 * u), (mx - 4.4 * u, nb + 1.2 * u)]
        q.blob(mp, hair, thin * 1.1, n=4)
    q.poly(face_pts, None, ow)
    _bust_hair(q, spec, X, Y, fx, ow, thin, u)
    q.rotate(-tilt, cx, Y(-42))
    p.over(q); p.onto(img, sil, rim_from)


def _bust_hair(q, spec, X, Y, fx, ow, thin, u):
    st, hair, hat = spec["style"], spec["hair"], spec["hat"]
    if hat == "headscarf":
        col = spec["accent"]
        q.blob([(X(-18.5), Y(-58)), (X(-21.5), Y(-74)), (X(-15), Y(-90)), (X(0), Y(-94)), (X(15), Y(-90)), (X(21.5), Y(-74)), (X(18.5), Y(-58)), (X(16.2), Y(-66)), (X(12), Y(-79)), (X(0), Y(-83.5)), (X(-12), Y(-79)), (X(-16.2), Y(-66))], col, ow)
        q.blob([(X(-12), Y(-79)), (X(0), Y(-83.5)), (X(12), Y(-79)), (X(6), Y(-82.5)), (X(0), Y(-86)), (X(-6), Y(-82.5))], hair, thin)       # a little hair under it
        for s in (-1, 1): q.blob([(X(s * 18.5), Y(-60)), (X(s * 16.4), Y(-52)), (X(s * 11), Y(-41)), (X(s * 3), Y(-36)), (X(s * 9), Y(-35)), (X(s * 17.5), Y(-44))], col, ow)
        q.ell((X(-3.4), Y(-38.5), X(3.4), Y(-32.5)), shade(col), thin)
        return
    if st not in ("bald", "balding"):
        outer = [(-18.6, -63), (-19.6, -76), (-15.6, -87), (-7.4, -92.3), (0, -93), (7.4, -92.3), (15.6, -87), (19.6, -76), (18.6, -63)]
        inner = {"short": [(16.4, -68), (14.6, -78.5), (7, -82.5), (0, -83.2), (-7, -82.5), (-14.6, -78.5), (-16.4, -68)],
                 "side": [(16.4, -67), (14.4, -78), (5, -84), (-6.6, -85.4), (-10.4, -80.4), (-15, -77.5), (-16.4, -67)],
                 "swept": [(16.6, -66), (14.8, -80.5), (8.4, -86.6), (0, -84.6), (-8.4, -86.6), (-14.8, -80.5), (-16.6, -66)],
                 "curly": [(16.4, -68), (13.6, -78), (6.6, -80.5), (0, -82.5), (-6.6, -80.5), (-13.6, -78), (-16.4, -68)]}.get(st, [(16.4, -66), (14.6, -76), (8.4, -82.6), (1.6, -87), (-1.6, -87), (-8.4, -82.6), (-14.6, -76), (-16.4, -66)])
        pts = [(X(a), Y(v)) for a, v in outer] + [(X(a) + fx * .5, Y(v)) for a, v in inner]
        q.poly(smooth(pts, 4), hair, ow)
        if st in ("parted", "long", "bun", "pigtails", "swept"): q.line([(X(0) + fx * .5, Y(-86.5 if st != "swept" else -84.6)), (X(0.4) + fx * .25, Y(-92))], OUT, thin)
        if st == "curly":
            for a, v in outer[1:-1]: q.ell((X(a) - 4.6 * u, Y(v) - 4.6 * u, X(a) + 4.6 * u, Y(v) + 4.6 * u), hair, thin)
            q.ell((X(-15), Y(-90), X(15), Y(-84)), hair, 0)
        if st == "bun": q.ell((X(-7.5), Y(-102.5), X(7.5), Y(-90.5)), hair, ow)
        q.arc((X(-15), Y(-91), X(4), Y(-70)), 195, 262, lite(hair, 1.45), thin * 1.4)                                                 # the one highlight
        q.arc((X(-1), Y(-91), X(15.4), Y(-72)), 290, 338, shade(hair, .7), thin * 1.2)
    elif st == "balding":
        for s in (-1, 1): q.blob([(X(s * 15.4), Y(-80)), (X(s * 19.4), Y(-74)), (X(s * 19.6), Y(-62)), (X(s * 17.2), Y(-60.5)), (X(s * 16.2), Y(-70))], hair, ow * .8)
    if hat == "top":
        q.rect((X(-13.6), Y(-118), X(13.6), Y(-86)), "#1e1c22", ow); q.rect((X(-13.6), Y(-92), X(13.6), Y(-87)), spec["accent"], 0)
        q.rbox((X(-23), Y(-87.5), X(23), Y(-82.5)), 2 * u, "#1e1c22", ow)
    elif hat == "bowler":
        q.chord((X(-17), Y(-110), X(17), Y(-62)), 180, 360, "#2a2622", ow); q.rbox((X(-24), Y(-87.5), X(24), Y(-82.5)), 2 * u, "#2a2622", ow)
    elif hat == "flat":
        q.blob([(X(-20), Y(-82)), (X(-17), Y(-93)), (X(4), Y(-97)), (X(20), Y(-90)), (X(27), Y(-82)), (X(8), Y(-83.5))], spec["accent"], ow)


# ------------------------------------------------------------------ black silhouettes
def figure(img, x, y, h=420, pose="stand", hat=None, face=1, rim=None, T=0.0, coat=True, skirt=False, rim_from=None, color=BLACK):
    """A pure-black adult (realistic proportions), feet at (x, y). pose: stand, walk, dig, arms_up, sit, lean. rim: a rim-light colour."""
    u = h / 100.0; p = Pen((x - 60 * u, y - 122 * u, x + 60 * u, y + 3 * u)); c = color; s = face
    X = lambda a: x + a * u * s
    Y = lambda b: y + b * u
    f = int(T * 6) % 4; bob = math.sin(T * math.pi) * .4 * u
    hip, sho, lean = (0, -50), (0, -83), 0
    if pose == "dig": lean = 16 + 8 * math.sin(T * 3.2)
    elif pose == "lean": lean = 9
    elif pose == "sit": hip = (-4, -34)
    sho = (hip[0] + math.sin(math.radians(lean)) * 33, hip[1] - math.cos(math.radians(lean)) * 33)
    P = lambda a, b: (X(a), Y(b) + bob)
    if pose == "walk":
        st = {0: (9, -9), 1: (3, -3), 2: (-9, 9), 3: (-3, 3)}[f]
        legs = [[(hip[0], hip[1]), (st[0] * .6 + 1, -26), (st[0], 0)], [(hip[0], hip[1]), (st[1] * .6 + 1, -26), (st[1], 0)]]
    elif pose == "sit": legs = [[hip, (13, -33), (14, 0)], [hip, (9, -32), (10, 0)]]
    elif pose == "dig": legs = [[hip, (8, -27), (11, 0)], [hip, (-6, -25), (-11, 0)]]
    else: legs = [[hip, (4, -25), (5, 0)], [hip, (-4, -25), (-5, 0)]]
    for L in legs:
        p.limb([(X(a), Y(b) + (bob if i == 0 else 0)) for i, (a, b) in enumerate(L)], c, 8 * u, 0); p.ell((X(L[2][0]) - 6 * u + s * 3 * u, Y(-3), X(L[2][0]) + 6 * u + s * 3 * u, Y(1)), c, 0)
    p.limb([P(*hip), P(*sho)], c, 19 * u, 0)                                                         # torso
    if coat: p.poly([P(hip[0] - 10, hip[1] + 2), P(sho[0] - 9.5, sho[1] + 6), P(sho[0] + 9.5, sho[1] + 6), P(hip[0] + 11, hip[1] + 2), P(hip[0] + 13, hip[1] + 21), P(hip[0] - 12, hip[1] + 21)], c, 0)
    if skirt: p.poly([P(hip[0] - 9, hip[1] - 12), P(hip[0] + 9, hip[1] - 12), P(hip[0] + 19, -4), P(hip[0] - 19, -4)], c, 0)
    hd = (sho[0] + math.sin(math.radians(lean)) * 12 + 1, sho[1] - math.cos(math.radians(lean)) * 12)
    if pose == "arms_up": arms = [[(sho[0] - 8, sho[1] + 2), (-17, sho[1] - 12), (-21, sho[1] - 30)], [(sho[0] + 8, sho[1] + 2), (17, sho[1] - 12), (21, sho[1] - 30)]]
    elif pose == "dig":
        hx, hy = sho[0] + 14, sho[1] + 26 + 4 * math.sin(T * 3.2)
        arms = [[(sho[0] - 6, sho[1] + 3), (sho[0] + 6, sho[1] + 17), (hx, hy)], [(sho[0] + 7, sho[1] + 3), (sho[0] + 13, sho[1] + 14), (hx + 6, hy + 9)]]
        p.limb([P(hx - 8, hy - 14), P(hx + 22, hy + 30)], c, 2.4 * u, 0); p.poly([P(hx + 19, hy + 27), P(hx + 27, hy + 25), P(hx + 33, hy + 39), P(hx + 24, hy + 42)], c, 0)          # the spade
    elif pose == "walk":
        sw = {0: 8, 1: 3, 2: -8, 3: -3}[f]; arms = [[(sho[0] - 7, sho[1] + 3), (-8 - sw * .5, sho[1] + 20), (-7 - sw, sho[1] + 36)], [(sho[0] + 7, sho[1] + 3), (8 + sw * .5, sho[1] + 20), (7 + sw, sho[1] + 36)]]
    elif pose == "sit": arms = [[(sho[0] - 7, sho[1] + 3), (-6, sho[1] + 20), (6, sho[1] + 30)], [(sho[0] + 7, sho[1] + 3), (10, sho[1] + 19), (15, sho[1] + 29)]]
    else: arms = [[(sho[0] - 8, sho[1] + 3), (sho[0] - 10, sho[1] + 20), (sho[0] - 9, sho[1] + 37)], [(sho[0] + 8, sho[1] + 3), (sho[0] + 10, sho[1] + 20), (sho[0] + 9, sho[1] + 37)]]
    for A in arms: p.limb([P(*q) for q in A], c, 6.4 * u, 0)
    p.limb([P(sho[0], sho[1] + 1), P(*hd)], c, 6 * u, 0)                                              # neck
    p.ell((P(*hd)[0] - 7 * u, P(*hd)[1] - 9 * u, P(*hd)[0] + 7 * u, P(*hd)[1] + 8 * u), c, 0)
    hx, hy = P(*hd)
    if hat == "top": p.rect((hx - 6.6 * u, hy - 24 * u, hx + 6.6 * u, hy - 6 * u), c, 0); p.rect((hx - 11 * u, hy - 8 * u, hx + 11 * u, hy - 5.6 * u), c, 0)
    elif hat == "bowler": p.chord((hx - 7.6 * u, hy - 16 * u, hx + 7.6 * u, hy + 2 * u), 180, 360, c); p.rect((hx - 11 * u, hy - 7.6 * u, hx + 11 * u, hy - 5.4 * u), c, 0)
    elif hat == "flat": p.blob([(hx - 8 * u, hy - 6 * u), (hx - 6 * u, hy - 11 * u), (hx + 5 * u, hy - 11.5 * u), (hx + s * 13 * u, hy - 6 * u)], c, 0)
    sp = p.image()
    if rim: sp = silhouette(sp, rim, rim_from if rim_from is not None else -face)
    img.paste(sp, (p.ox, p.oy), sp)


def crowd(img, y, n=14, h=260, seed=1, rim=None, T=0.0, hats=True, x0=-60, x1=W + 60, rim_from=0):
    """A row of pure-black heads and shoulders along the bottom (their feet out of frame): y is the shoulder line's base."""
    p = Pen((0, y - h * 1.25, W, min(H, y + 4)))
    for i in range(n):
        r = lambda k: _rnd(seed, i, k)
        cx = x0 + (x1 - x0) * (i + .5 + (r(1) - .5) * .7) / n; s = h * (0.82 + r(2) * .36); b = math.sin(T * (1.2 + r(3)) + r(4) * 6) * 3
        top = y - s + b
        p.blob([(cx - s * .46, y + 6), (cx - s * .43, top + s * .52), (cx - s * .2, top + s * .4), (cx + s * .2, top + s * .4), (cx + s * .43, top + s * .52), (cx + s * .46, y + 6)], BLACK, 0)
        p.ell((cx - s * .17, top, cx + s * .17, top + s * .42), BLACK, 0)
        k = r(5)
        if hats and k < .3: p.rect((cx - s * .15, top - s * .2, cx + s * .15, top + s * .1), BLACK, 0); p.rect((cx - s * .26, top + s * .05, cx + s * .26, top + s * .1), BLACK, 0)
        elif hats and k < .6: p.chord((cx - s * .19, top - s * .1, cx + s * .19, top + s * .3), 180, 360, BLACK); p.rect((cx - s * .27, top + s * .08, cx + s * .27, top + s * .13), BLACK, 0)
        elif hats and k < .75: p.blob([(cx - s * .2, top + s * .1), (cx - s * .28, top - s * .02), (cx, top - s * .16), (cx + s * .28, top - s * .02), (cx + s * .2, top + s * .1)], BLACK, 0)
    sp = p.image()
    if rim: sp = silhouette(sp, rim, rim_from or -1, 4)
    if rim and not rim_from:                                                                           # lit from above and behind: a rim along the tops
        a = sp.getchannel("A"); edge = ImageChops.subtract(a, ImageChops.offset(a, 0, 5)); ImageDraw.Draw(edge).rectangle([0, 0, W, 5], fill=0)
        sp.paste(rgb(rim) + (255,), (0, 0), edge); sp.putalpha(a)
    img.paste(sp, (p.ox, p.oy), sp)


# ------------------------------------------------------------------ sets
def _finish(im, blur=0, dim=1.0):
    im = im.convert("RGB")
    if blur: im = blurred(im, blur)
    if dim != 1: im = im.point(lambda v: int(v * dim))
    return im


def _pen_to_rgb(p, bg=None):
    im = p.image(); out = Image.new("RGB", im.size, (0, 0, 0)) if bg is None else bg.copy(); out.paste(im, (0, 0), im); return out


BACK = (260, 120, 1660, 760)                       # the room's back wall; its foot (y=760) is where furniture stands
VP = (960, 430)                                    # the vanishing point


def window_box(x=960, w=280, h=330, y=200):
    """The glass of a room's window centred on x (to flash lightning in it, or to put a pigeon on its sill)."""
    return (x - w // 2, y, x + w // 2, y + h)


SKIES = {"sunset": [(0, "#3b2a5e"), (.45, "#8a4a7a"), (.72, "#f08a4b"), (1, "#f6c56a")], "dusk": [(0, "#1c1f44"), (.5, "#5a3e7a"), (.82, "#c8654f"), (1, "#f0a05a")],
         "storm": [(0, "#0e1220"), (.6, "#232c44"), (1, "#3a4258")], "night": [(0, "#0a0f20"), (.7, "#121a2e"), (1, "#1f2a48")],
         "dawn": [(0, "#33406e"), (.55, "#b9879a"), (1, "#f7d59a")], "day": [(0, "#5b8fc4"), (.7, "#a9cbe0"), (1, "#dfeadf")],
         "fire": [(0, "#160a0c"), (.55, "#4a1512"), (.85, "#b3401c"), (1, "#f08a2b")], "city": [(0, "#0a0f20"), (.7, "#16203a"), (1, "#3a3550")]}


@static
def sky_image(name="sunset", w=W, h=H, stars=None, seed=1):
    """The bare gradient sky (cached). stars: how many (None: some at night and in storms' gaps)."""
    im = vgrad(SKIES[name], w, h); n = stars if stars is not None else {"night": 140, "city": 60, "dusk": 30}.get(name, 0)
    if n:
        d = ImageDraw.Draw(im); R = random.Random(seed)
        for _ in range(n):
            x, y = R.random() * w, R.random() ** 1.6 * h * .8; r = R.choice((1, 1, 1.5, 2)); c = int(150 + R.random() * 100); d.ellipse([x - r, y - r, x + r, y + r], fill=(c, c, int(c * .92)))
    return im


def _window(p, x, kind, glows, w=280, h=330, y=200, curtains=None, sill=True, panes=(2, 2)):
    bx = window_box(x, w, h, y); x0, y0, x1, y1 = bx
    p.rect((x0 - 16, y0 - 16, x1 + 16, y1 + 16), "#4a3222", 3)
    sky = sky_image({"day": "day", "dusk": "dusk", "storm": "storm", "city": "city"}.get(kind, "night"), 64, 64, 0).resize((p.ss * w, p.ss * h), Image.BILINEAR)
    p.im.paste(sky, (int((x0 - p.ox) * p.ss), int((y0 - p.oy) * p.ss))); R = random.Random(x * 7 + 1)
    if kind == "night": p.ell((x0 + w * .58, y0 + h * .14, x0 + w * .58 + 54, y0 + h * .14 + 54), "#f3ead0", 0); p.ell((x0 + w * .58 + 14, y0 + h * .14 - 6, x0 + w * .58 + 62, y0 + h * .14 + 42), mix("#0a0f20", "#121a2e", .3), 0)
    if kind == "city":
        for i in range(9):
            bw = 26 + R.random() * 30; bxx = x0 + i * w / 8.5 - 10; bh = h * (.25 + R.random() * .5)
            p.rect((max(x0, bxx), y1 - bh, min(x1, bxx + bw), y1), "#0d1222", 0)
            for _ in range(int(bh / 18)):
                wx = bxx + 4 + R.random() * (bw - 10); wy = y1 - bh + 6 + R.random() * (bh - 12)
                if x0 + 2 < wx < x1 - 8: p.rect((wx, wy, wx + 5, wy + 7), "#f2c45a", 0)
    if kind == "storm":
        for i in range(4): p.ell((x0 - 30 + i * w * .3, y0 - 20 + (i % 2) * 34, x0 + w * .45 + i * w * .3, y0 + 70 + (i % 2) * 34), "#1a2032", 0)
    if kind == "day": p.ell((x0 + 30, y0 + 40, x0 + 150, y0 + 84), "#f2f2ea", 0); p.rect((x0, y1 - 60, x1, y1), "#6f9a5c", 0)
    if kind == "dusk": p.rect((x0, y1 - 46, x1, y1), "#1c1626", 0)
    p.rect((x0 - 16, y0 - 16, x0, y1 + 16), "#4a3222", 0); p.rect((x1, y0 - 16, x1 + 16, y1 + 16), "#4a3222", 0); p.rect((x0 - 16, y0 - 16, x1 + 16, y0), "#4a3222", 0); p.rect((x0 - 16, y1, x1 + 16, y1 + 16), "#4a3222", 0)
    for i in range(1, panes[0]): p.line([(x0 + w * i / panes[0], y0), (x0 + w * i / panes[0], y1)], "#4a3222", 9)
    for i in range(1, panes[1]): p.line([(x0, y0 + h * i / panes[1]), (x1, y0 + h * i / panes[1])], "#4a3222", 9)
    p.rect(bx, None, 3); p.rect((x0 - 16, y0 - 16, x1 + 16, y1 + 16), None, 3)
    if sill: p.rect((x0 - 30, y1 + 16, x1 + 30, y1 + 34), "#5a3d28", 3)
    if curtains:
        for s in (-1, 1):
            cx = x0 - 22 if s < 0 else x1 + 22
            p.poly([(cx - s * 26, y0 - 34), (cx + s * 62, y0 - 34), (cx + s * 40, y0 + h * .5), (cx + s * 58, y1 + 40), (cx - s * 26, y1 + 40)], curtains, 3)
            p.line([(cx + s * 12, y0 - 20), (cx + s * 4, y1 + 30)], shade(curtains), 5)
        p.rect((x0 - 60, y0 - 46, x1 + 60, y0 - 30), "#3a2a1a", 3)
    if kind == "day": glows.append((x, y0 + h / 2, 330, "#fff1c8", .35))
    if kind == "dusk": glows.append((x, y0 + h / 2, 300, "#f08a4b", .3))


def _pattern(p, kind, wall, box, step=92):
    x0, y0, x1, y1 = box; c = shade(wall, .84); c2 = lite(wall, 1.07)
    if kind == "dots":
        for j, yy in enumerate(range(y0 + 44, y1 - 10, step)):
            for xx in range(x0 + 40 + (j % 2) * step // 2, x1 - 10, step): p.ell((xx - 7, yy - 7, xx + 7, yy + 7), c, 0)
    elif kind == "diamond":
        for j, yy in enumerate(range(y0 + 40, y1 - 10, step // 2)):
            for xx in range(x0 + 46 + (j % 2) * step // 2, x1 - 10, step):
                p.poly([(xx, yy - 17), (xx + 12, yy), (xx, yy + 17), (xx - 12, yy)], c, 0); p.ell((xx - 3, yy - 3, xx + 3, yy + 3), c2, 0)
    elif kind == "stripes":
        for xx in range(x0 + 30, x1, 70): p.rect((xx, y0, xx + 26, y1), c, 0); p.line([(xx + 46, y0), (xx + 46, y1)], c2, 3)
    elif kind == "fleur":
        for j, yy in enumerate(range(y0 + 50, y1 - 20, step)):
            for xx in range(x0 + 50 + (j % 2) * step // 2, x1 - 20, step):
                p.ell((xx - 5, yy - 20, xx + 5, yy + 4), c, 0); p.ell((xx - 17, yy - 8, xx - 5, yy + 8), c, 0); p.ell((xx + 5, yy - 8, xx + 17, yy + 8), c, 0); p.rect((xx - 9, yy + 6, xx + 9, yy + 11), c, 0); p.ell((xx - 3, yy + 13, xx + 3, yy + 21), c, 0)
    elif kind == "brick":
        for j, yy in enumerate(range(y0, y1, 40)):
            p.line([(x0, yy), (x1, yy)], c, 3)
            for xx in range(x0 + (j % 2) * 55, x1, 110):
                p.line([(xx, yy), (xx, min(y1, yy + 40))], c, 3)
                if _rnd(xx, yy) < .16: p.rect((xx + 3, yy + 3, min(x1, xx + 107), min(y1, yy + 37)), shade(wall, .9), 0)
    elif kind == "planks":
        for xx in range(x0, x1, 96):
            p.line([(xx, y0), (xx, y1)], c, 3)
            if _rnd(xx) < .5: p.ell((xx + 34, y0 + 80 + _rnd(xx, 2) * 380, xx + 52, y0 + 104 + _rnd(xx, 2) * 380), c, 0)


@static
def room(wall="#c89a5a", pattern="diamond", floor="#7a4a2a", rug="#a8322e", window=None, props=(), wainscot=None, dark=0.0, beams=False,
         ceiling=None, curtains=None, blur=0, dim=1.0):
    """The deep one-point-perspective room. See the file's docstring. Returns a cached image: paste it, do not draw on it."""
    p = Pen((0, 0, W, H)); x0, y0, x1, y1 = BACK; glows = []; side = shade(wall, .74); ceil = ceiling or shade(wall, .5)
    p.rect((0, 0, W, H), ceil, 0)
    p.poly([(0, 0), (x0, y0), (x0, y1), (0, H)], side, 0); p.poly([(W, 0), (x1, y0), (x1, y1), (W, H)], shade(wall, .66), 0)
    p.rect(BACK, wall, 0); _pattern(p, pattern, wall, BACK)
    if wainscot:
        p.rect((x0, y1 - 170, x1, y1), wainscot, 0); p.line([(x0, y1 - 170), (x1, y1 - 170)], OUT, 3)
        for xx in range(x0 + 70, x1, 140): p.line([(xx, y1 - 160), (xx, y1)], shade(wainscot, .8), 3)
        p.poly([(0, H - 250 - 150), (x0, y1 - 170), (x0, y1), (0, H)], shade(wainscot, .74), 0); p.poly([(W, H - 250 - 150), (x1, y1 - 170), (x1, y1), (W, H)], shade(wainscot, .66), 0)
        p.line([(0, H - 400), (x0, y1 - 170)], OUT, 3); p.line([(W, H - 400), (x1, y1 - 170)], OUT, 3)
    p.poly([(x0, y1), (x1, y1), (W, H), (0, H)], floor, 0)
    for i in range(1, 12):                                                             # floorboards run to the vanishing point
        xa = x0 + (x1 - x0) * i / 12; xb = -700 + (W + 1400) * i / 12; p.line([(xa, y1), (xb, H + 4)], shade(floor, .82), 3)
    if beams:
        for i in range(1, 6):
            xa = x0 + (x1 - x0) * i / 6; xb = (W) * i / 6 + (i - 3) * 190; p.poly([(xa - 12, y0), (xa + 12, y0), (xb + 34, 0), (xb - 34, 0)], shade(ceil, .7), 3)
    p.rect((x0, y1 - 22, x1, y1), shade(wall, .5), 3)                                  # skirting
    p.line([(0, 0), (x0, y0)], OUT, 3); p.line([(W, 0), (x1, y0)], OUT, 3); p.line([(0, H), (x0, y1)], OUT, 3); p.line([(W, H), (x1, y1)], OUT, 3); p.rect(BACK, None, 3)
    if window: _window(p, window[1], window[0], glows, curtains=curtains, **(window[2] if len(window) > 2 else {}))
    if rug:
        rg = [(520, 818), (1400, 818), (1560, 985), (360, 985)]; p.poly(rg, rug, 3)
        p.poly([(560, 836), (1360, 836), (1492, 966), (428, 966)], None, 4, lite(rug, 1.25)); p.poly([(830, 868), (1090, 868), (1130, 936), (790, 936)], shade(rug, .8), 0)
    for pr in sorted(props, key=lambda q: (q[2] if len(q) > 2 else {}).get("y", y1)):
        o = dict(pr[2]) if len(pr) > 2 else {}; PROPS[pr[0]](p, pr[1], o.pop("y", y1), o.pop("s", 1.0), glows, **o)
    im = _pen_to_rgb(p)
    if dark: im = Image.blend(im, ImageChops.multiply(im, Image.new("RGB", im.size, (62, 70, 112))), clamp(dark))
    for gx, gy, gr, gc, gk in glows: glow(im, gx, gy, gr, gc, gk * (1 + dark * .5))
    return _finish(im, blur, dim)


def workshop(wall="#5d4a42", props=(("workbench", 620), ("shelf", 520, {"y": 400}), ("coil", 1320), ("cabinet", 1560), ("bulb", 960, {"y": 250})), window=("night", 960), floor="#4a3a34",
             pattern="brick", dark=0.25, blur=0, dim=1.0, **kw):
    """A workshop or laboratory: a room in brick with beams, bare boards and a tall many-paned window."""
    if window and len(window) == 2: window = (window[0], window[1], {"w": 420, "h": 380, "y": 170, "panes": (4, 3), "sill": False})
    return room(wall=wall, pattern=pattern, floor=floor, rug=kw.pop("rug", None), window=window, props=props, beams=True, dark=dark, blur=blur, dim=dim, **kw)


# ---- furniture and props for rooms: fn(pen, x, y, s, glows, **options); (x, y) is the middle of the foot
def _S(x, y, s): return (lambda a: x + a * s), (lambda b: y + b * s)


def _p_stove(p, x, y, s, glows, color="#3a3632", **k):
    X, Y = _S(x, y, s)
    p.rect((X(-28), Y(-560), X(28), Y(-300)), shade(color, .8), 3)                                         # the flue
    p.rbox((X(-95), Y(-310), X(95), Y(-30)), 14 * s, color, 4); p.rect((X(-105), Y(-330), X(105), Y(-300)), lite(color, 1.2), 3)
    p.rect((X(-80), Y(-30), X(-56), Y(0)), color, 3); p.rect((X(56), Y(-30), X(80), Y(0)), color, 3)
    p.rbox((X(-58), Y(-240), X(58), Y(-110)), 10 * s, "#1c1410", 3); p.rbox((X(-46), Y(-228), X(46), Y(-122)), 8 * s, FIRE_O, 3)
    p.blob([(X(-36), Y(-124)), (X(-24), Y(-186)), (X(-8), Y(-150)), (X(4), Y(-208)), (X(20), Y(-156)), (X(34), Y(-190)), (X(40), Y(-124))], FIRE_Y, 0)
    for i in (-1, 0, 1): p.line([(X(i * 28), Y(-228)), (X(i * 28), Y(-122))], "#1c1410", 5 * s)
    p.inside([(X(-95), Y(-310)), (X(95), Y(-310)), (X(95), Y(-30)), (X(-95), Y(-30))], [([(X(60), Y(-300)), (X(95), Y(-300)), (X(95), Y(-34)), (X(60), Y(-34))], shade(color))])
    glows.append((X(0), Y(-170), 380 * s, FIRE_O, .55))


def _p_bed(p, x, y, s, glows, color="#b9483c", wood="#5a3d28", **k):
    X, Y = _S(x, y, s)
    p.rbox((X(-230), Y(-250), X(-190), Y(0)), 8, wood, 4); p.rbox((X(190), Y(-170), X(230), Y(0)), 8, wood, 4)
    p.rbox((X(-225), Y(-235), X(-60), Y(-90)), 16, wood, 4)
    p.rect((X(-200), Y(-120), X(205), Y(-40)), "#e8dcc4", 3); p.rbox((X(-185), Y(-165), X(-70), Y(-112)), 20, "#f4ecd8", 3)
    p.poly([(X(-60), Y(-128)), (X(205), Y(-128)), (X(205), Y(-30)), (X(-60), Y(-30))], color, 3)
    p.inside([(X(-60), Y(-128)), (X(205), Y(-128)), (X(205), Y(-30)), (X(-60), Y(-30))], [([(X(-60), Y(-64)), (X(205), Y(-64)), (X(205), Y(-30)), (X(-60), Y(-30))], shade(color))])
    p.line([(X(-60), Y(-112)), (X(205), Y(-112))], lite(color, 1.25), 5)


def _p_crib(p, x, y, s, glows, color="#8a5e34", **k):
    X, Y = _S(x, y, s)
    p.blob([(X(-120), Y(-6)), (X(-60), Y(8)), (X(60), Y(8)), (X(120), Y(-6)), (X(60), Y(-2)), (X(-60), Y(-2))], shade(color, .7), 3)       # rockers
    p.rbox((X(-105), Y(-125), X(105), Y(-18)), 10, color, 4)
    for i in range(-3, 4): p.line([(X(i * 28), Y(-112)), (X(i * 28), Y(-30))], shade(color, .7), 5)
    p.poly([(X(-112), Y(-125)), (X(-104), Y(-215)), (X(-20), Y(-215)), (X(-40), Y(-125))], shade(color, .86), 4)                              # the hood
    p.rbox((X(-30), Y(-150), X(98), Y(-112)), 14, "#f4ecd8", 3)


def _p_bookshelf(p, x, y, s, glows, color="#5a3d28", rows=4, **k):
    X, Y = _S(x, y, s); p.rect((X(-120), Y(-470), X(120), Y(0)), color, 4); R = random.Random(int(x))
    for r in range(rows):
        yt = -455 + r * (440 / rows); yb = yt + 440 / rows - 14
        p.rect((X(-106), Y(yt), X(106), Y(yb)), shade(color, .55), 3); xx = -102
        while xx < 92:
            bw = 12 + R.random() * 16; bh = (yb - yt) * (.62 + R.random() * .33)
            if R.random() < .12: xx += bw; continue
            p.rect((X(xx), Y(yb - bh), X(xx + bw), Y(yb)), R.choice(["#8a2c2c", "#3f5a4a", "#b08a3c", "#3a4a66", "#6b4a6e", "#c8b890"]), 2); xx += bw
    p.rect((X(-128), Y(-486), X(128), Y(-466)), lite(color, 1.15), 3)


def _p_desk(p, x, y, s, glows, color="#6b4524", **k):
    X, Y = _S(x, y, s)
    p.rect((X(-170), Y(-150), X(-70), Y(0)), color, 4); p.rect((X(110), Y(-150), X(150), Y(0)), shade(color), 4)
    for i in range(3): p.rect((X(-158), Y(-138 + i * 44), X(-82), Y(-104 + i * 44)), lite(color, 1.12), 3); p.ell((X(-126), Y(-127 + i * 44), X(-114), Y(-115 + i * 44)), "#c9a23a", 2)
    p.rect((X(-190), Y(-172), X(170), Y(-148)), lite(color, 1.15), 4)
    p.rect((X(-40), Y(-182), X(70), Y(-172)), "#efe6cf", 2); p.rect((X(84), Y(-204), X(104), Y(-172)), "#2a2622", 2); p.line([(X(94), Y(-204)), (X(110), Y(-250))], "#e8e0d0", 4)


def _p_table(p, x, y, s, glows, color="#6b4524", cloth=None, **k):
    X, Y = _S(x, y, s)
    for a in (-130, 118): p.rect((X(a), Y(-150), X(a + 16), Y(0)), shade(color), 3)
    p.rect((X(-160), Y(-172), X(160), Y(-148)), lite(color, 1.12), 4)
    if cloth: p.poly([(X(-160), Y(-172)), (X(160), Y(-172)), (X(150), Y(-110)), (X(-150), Y(-110))], cloth, 3)


def _p_chair(p, x, y, s, glows, color="#5a3d28", **k):
    X, Y = _S(x, y, s)
    p.rect((X(-42), Y(-230), X(-30), Y(0)), color, 3); p.rect((X(30), Y(-230), X(42), Y(0)), color, 3)
    p.rect((X(-42), Y(-225), X(42), Y(-195)), color, 3); p.rect((X(-42), Y(-170), X(42), Y(-150)), color, 3); p.rect((X(-50), Y(-112), X(50), Y(-94)), lite(color, 1.15), 3)


def _p_armchair(p, x, y, s, glows, color="#6e3b34", **k):
    X, Y = _S(x, y, s)
    p.rbox((X(-110), Y(-260), X(110), Y(-60)), 36, color, 4); p.rbox((X(-140), Y(-170), X(-84), Y(-10)), 22, lite(color, 1.1), 4); p.rbox((X(84), Y(-170), X(140), Y(-10)), 22, shade(color), 4)
    p.rbox((X(-88), Y(-120), X(88), Y(-56)), 18, lite(color, 1.18), 4); p.rect((X(-90), Y(-60), X(90), Y(-12)), shade(color), 4)
    p.rect((X(-120), Y(-12), X(-96), Y(0)), "#2a2622", 2); p.rect((X(96), Y(-12), X(120), Y(0)), "#2a2622", 2)


def _p_lamp(p, x, y, s, glows, color="#f2b04a", **k):
    X, Y = _S(x, y, s)
    p.rect((X(-7), Y(-330), X(7), Y(-12)), "#3a2a1a", 3); p.ell((X(-44), Y(-18), X(44), Y(6)), "#3a2a1a", 3)
    p.poly([(X(-38), Y(-420)), (X(38), Y(-420)), (X(70), Y(-320)), (X(-70), Y(-320))], color, 4); p.line([(X(-62), Y(-334)), (X(62), Y(-334))], shade(color), 5)
    glows.append((X(0), Y(-350), 430 * s, color, .7))


def _p_oil_lamp(p, x, y, s, glows, color="#f2b04a", **k):
    X, Y = _S(x, y, s)
    p.blob([(X(-26), Y(0)), (X(-30), Y(-22)), (X(-12), Y(-40)), (X(12), Y(-40)), (X(30), Y(-22)), (X(26), Y(0))], "#b08a3c", 3)
    p.blob([(X(-14), Y(-40)), (X(-22), Y(-76)), (X(-10), Y(-118)), (X(10), Y(-118)), (X(22), Y(-76)), (X(14), Y(-40))], "#fbe7ae", 3)
    p.blob([(X(-6), Y(-50)), (X(0), Y(-92)), (X(6), Y(-50))], FIRE_O, 0); glows.append((X(0), Y(-80), 330 * s, color, .75))


def _p_candle(p, x, y, s, glows, **k):
    X, Y = _S(x, y, s)
    p.ell((X(-22), Y(-10), X(22), Y(4)), "#b08a3c", 3); p.rect((X(-8), Y(-70), X(8), Y(-6)), "#efe6cf", 3)
    p.blob([(X(-7), Y(-72)), (X(0), Y(-108)), (X(7), Y(-72)), (X(0), Y(-66))], FIRE_Y, 2, FIRE_O); glows.append((X(0), Y(-90), 260 * s, AMBER, .7))


def _p_workbench(p, x, y, s, glows, color="#6a4a30", **k):
    X, Y = _S(x, y, s)
    for a in (-200, 180): p.rect((X(a), Y(-160), X(a + 22), Y(0)), shade(color), 3)
    p.rect((X(-190), Y(-70), X(190), Y(-56)), shade(color, .8), 3); p.rect((X(-225), Y(-186), X(225), Y(-158)), lite(color, 1.12), 4)
    p.rect((X(-180), Y(-230), X(-110), Y(-186)), "#4a5560", 3); p.ell((X(-160), Y(-246), X(-130), Y(-216)), "#8a9aa6", 3)                   # a vice
    p.rbox((X(-40), Y(-250), X(40), Y(-186)), 8, "#7a3a2a", 3)                                                                        # a wound coil
    for i in range(-3, 4): p.line([(X(i * 10), Y(-248)), (X(i * 10), Y(-188))], "#c9853a", 3)
    p.blob([(X(96), Y(-186)), (X(92), Y(-226)), (X(110), Y(-262)), (X(128), Y(-226)), (X(124), Y(-186))], "#9fc3c9", 3)                  # a flask
    p.line([(X(-90), Y(-196)), (X(-60), Y(-190))], "#c9c0b0", 6); p.rect((X(150), Y(-200), X(205), Y(-186)), "#3a3632", 2)


def _p_cabinet(p, x, y, s, glows, color="#5a3d28", **k):
    X, Y = _S(x, y, s); p.rect((X(-90), Y(-380), X(90), Y(0)), color, 4)
    for a in (-80, 4): p.rect((X(a), Y(-366), X(a + 76), Y(-200)), "#2c3a44", 3); p.line([(X(a + 12), Y(-350)), (X(a + 40), Y(-260))], "#56707a", 5)
    for a in (-80, 4): p.rect((X(a), Y(-186), X(a + 76), Y(-14)), lite(color, 1.1), 3); p.ell((X(a + 60 if a < 0 else a + 8), Y(-106), X(a + 70 if a < 0 else a + 18), Y(-96)), "#c9a23a", 2)
    p.rect((X(-98), Y(-396), X(98), Y(-378)), lite(color, 1.15), 3)


def _p_wardrobe(p, x, y, s, glows, color="#5a3d28", **k):
    X, Y = _S(x, y, s); p.rect((X(-120), Y(-500), X(120), Y(0)), color, 4)
    for a in (-108, 6): p.rect((X(a), Y(-480), X(a + 102), Y(-40)), lite(color, 1.1), 3); p.rect((X(a + 16), Y(-460), X(a + 86), Y(-280)), shade(color, .9), 3)
    p.ell((X(-12), Y(-260), X(-2), Y(-240)), "#c9a23a", 2); p.ell((X(4), Y(-260), X(14), Y(-240)), "#c9a23a", 2); p.rect((X(-130), Y(-520), X(130), Y(-498)), lite(color, 1.18), 3)


def _p_chest(p, x, y, s, glows, color="#6a4a30", **k):
    X, Y = _S(x, y, s); p.rbox((X(-110), Y(-130), X(110), Y(0)), 10, color, 4); p.line([(X(-110), Y(-88)), (X(110), Y(-88))], OUT, 3)
    for a in (-70, 70): p.rect((X(a - 9), Y(-130), X(a + 9), Y(0)), "#3a3632", 2)
    p.rect((X(-12), Y(-100), X(12), Y(-70)), "#c9a23a", 3)


def _p_shelf(p, x, y, s, glows, color="#5a3d28", **k):
    X, Y = _S(x, y, s); p.rect((X(-150), Y(0), X(150), Y(14)), color, 3); R = random.Random(int(x) + 3)
    for a in range(-130, 130, 44):
        hh = 40 + R.random() * 44; c = R.choice(["#9fc3c9", "#b08a3c", "#7a8a5a", "#c9c0b0", "#8a4a3a"])
        p.rbox((X(a), Y(-hh), X(a + 30), Y(0)), 6, c, 3); p.rect((X(a + 6), Y(-hh - 8), X(a + 24), Y(-hh)), shade(c, .6), 2)
    for a in (-120, 120): p.poly([(X(a - 5), Y(14)), (X(a + 5), Y(14)), (X(a), Y(44))], shade(color), 2)


def _p_clock(p, x, y, s, glows, hour=10.15, **k):
    X, Y = _S(x, y, s); yc = -420 if y >= 700 else 0
    p.ell((X(-48), Y(yc - 48), X(48), Y(yc + 48)), "#5a3d28", 4); p.ell((X(-38), Y(yc - 38), X(38), Y(yc + 38)), "#efe6cf", 3)
    a1 = math.radians(hour % 1 * 360 - 90); a2 = math.radians(int(hour) * 30 - 90)
    p.line([(X(0), Y(yc)), (X(30 * math.cos(a1)), Y(yc + 30 * math.sin(a1)))], OUT, 4); p.line([(X(0), Y(yc)), (X(19 * math.cos(a2)), Y(yc + 19 * math.sin(a2)))], OUT, 5)


def _p_picture(p, x, y, s, glows, color="#6f7f6a", w=150, h=190, **k):
    X, Y = _S(x, y, s); yc = -400 if y >= 700 else 0
    p.rect((X(-w / 2), Y(yc - h / 2), X(w / 2), Y(yc + h / 2)), "#b08a3c", 4); p.rect((X(-w / 2 + 14), Y(yc - h / 2 + 14), X(w / 2 - 14), Y(yc + h / 2 - 14)), color, 3)
    p.ell((X(-20), Y(yc - 34), X(20), Y(yc + 6)), shade(color, .6), 0); p.chord((X(-36), Y(yc + 2), X(36), Y(yc + 90)), 180, 360, shade(color, .6))


def _p_mirror(p, x, y, s, glows, **k):
    X, Y = _S(x, y, s); yc = -410 if y >= 700 else 0
    p.ell((X(-70), Y(yc - 100), X(70), Y(yc + 100)), "#b08a3c", 4); p.ell((X(-56), Y(yc - 86), X(56), Y(yc + 86)), "#9fb6bd", 3); p.line([(X(-26), Y(yc - 40)), (X(8), Y(yc - 66))], "#d6e4e6", 7)


def _p_door(p, x, y, s, glows, color="#5a3d28", open=False, **k):
    X, Y = _S(x, y, s); p.rect((X(-112), Y(-470), X(112), Y(0)), shade(color, .6), 4)
    if open: p.rect((X(-98), Y(-456), X(98), Y(0)), "#f2c46a", 0); p.poly([(X(-98), Y(-456)), (X(-20), Y(-430)), (X(-20), Y(22)), (X(-98), Y(0))], color, 4); glows.append((X(20), Y(-230), 360 * s, AMBER, .6)); return
    p.rect((X(-98), Y(-456), X(98), Y(0)), color, 3)
    for (a, b, c, d) in ((-80, -436, -8, -250), (8, -436, 80, -250), (-80, -226, -8, -20), (8, -226, 80, -20)): p.rect((X(a), Y(b), X(c), Y(d)), lite(color, 1.1), 3)
    p.ell((X(66), Y(-244), X(86), Y(-224)), "#c9a23a", 3)


def _p_fireplace(p, x, y, s, glows, color="#8a7a6a", **k):
    X, Y = _S(x, y, s); p.rect((X(-170), Y(-290), X(170), Y(0)), color, 4); p.rect((X(-190), Y(-312), X(190), Y(-284)), lite(color, 1.12), 4)
    p.poly([(X(-110), Y(0)), (X(-110), Y(-170)), (X(-70), Y(-216)), (X(70), Y(-216)), (X(110), Y(-170)), (X(110), Y(0))], "#1c1410", 4)
    p.blob([(X(-80), Y(0)), (X(-60), Y(-90)), (X(-30), Y(-50)), (X(0), Y(-140)), (X(30), Y(-60)), (X(62), Y(-100)), (X(80), Y(0))], FIRE_O, 3)
    p.blob([(X(-44), Y(0)), (X(-28), Y(-50)), (X(0), Y(-90)), (X(28), Y(-44)), (X(44), Y(0))], FIRE_Y, 0); p.rect((X(-70), Y(-12), X(70), Y(0)), "#3a2a1a", 3)
    glows.append((X(0), Y(-90), 460 * s, FIRE_O, .65))


def _p_coil(p, x, y, s, glows, **k):
    """A resonant coil: a tall wound column with a metal ball on top."""
    X, Y = _S(x, y, s); p.rect((X(-80), Y(-40), X(80), Y(0)), "#3a3632", 4); p.rbox((X(-58), Y(-110), X(58), Y(-38)), 10, "#7a3a2a", 4)
    for i in range(-4, 5): p.line([(X(i * 12), Y(-106)), (X(i * 12), Y(-42))], "#c9853a", 3)
    p.rect((X(-26), Y(-370), X(26), Y(-108)), "#b9763a", 4)
    for i in range(16): p.line([(X(-26), Y(-120 - i * 16)), (X(26), Y(-128 - i * 16))], "#7a4a22", 3)
    p.inside([(X(-26), Y(-370)), (X(26), Y(-370)), (X(26), Y(-108)), (X(-26), Y(-108))], [([(X(10), Y(-370)), (X(26), Y(-370)), (X(26), Y(-108)), (X(10), Y(-108))], shade("#b9763a", .7))])
    p.rect((X(-26), Y(-370), X(26), Y(-108)), None, 4)
    p.ell((X(-48), Y(-450), X(48), Y(-366)), "#a9b4bc", 4); p.arc((X(-34), Y(-438), X(20), Y(-390)), 190, 270, "#e6eef2", 6)


def _p_motor(p, x, y, s, glows, color="#4a5560", **k):
    """A dynamo or motor on a wooden base."""
    X, Y = _S(x, y, s); p.rect((X(-120), Y(-26), X(120), Y(0)), "#6a4a30", 4)
    p.rbox((X(-88), Y(-170), X(88), Y(-24)), 30, color, 4); p.ell((X(-64), Y(-150), X(40), Y(-46)), shade(color), 4); p.ell((X(-36), Y(-122), X(12), Y(-74)), "#c9853a", 3)
    p.rect((X(88), Y(-108), X(132), Y(-88)), "#a9b4bc", 3); p.ell((X(122), Y(-134), X(150), Y(-62)), "#3a3632", 3)
    for i in range(3): p.line([(X(-70 + i * 14), Y(-170)), (X(-70 + i * 14), Y(-186))], OUT, 5)


def _p_blackboard(p, x, y, s, glows, **k):
    X, Y = _S(x, y, s); yc = -380 if y >= 700 else 0
    p.rect((X(-170), Y(yc - 110), X(170), Y(yc + 110)), "#6a4a30", 4); p.rect((X(-156), Y(yc - 96), X(156), Y(yc + 96)), "#2f3d38", 3)
    p.ell((X(-110), Y(yc - 60), X(-10), Y(yc + 40)), None, 3, "#d8d8cc"); p.line([(X(-60), Y(yc - 10)), (X(-24), Y(yc - 46))], "#d8d8cc", 3)
    for i in range(3): p.line([(X(30), Y(yc - 50 + i * 34)), (X(130 - i * 20), Y(yc - 50 + i * 34))], "#d8d8cc", 3)


def _p_hatstand(p, x, y, s, glows, **k):
    X, Y = _S(x, y, s); p.rect((X(-6), Y(-400), X(6), Y(-10)), "#3a2a1a", 3); p.poly([(X(-50), Y(0)), (X(0), Y(-30)), (X(50), Y(0))], "#3a2a1a", 3)
    for a in (-1, 1): p.line([(X(0), Y(-380)), (X(a * 40), Y(-410))], "#3a2a1a", 7)
    p.rect((X(22), Y(-470), X(62), Y(-420)), "#1e1c22", 3); p.rect((X(8), Y(-424), X(76), Y(-412)), "#1e1c22", 3)
    p.poly([(X(-52), Y(-400)), (X(-22), Y(-400)), (X(-16), Y(-190)), (X(-66), Y(-190))], "#3a3a44", 3)


def _p_washstand(p, x, y, s, glows, **k):
    X, Y = _S(x, y, s); p.rect((X(-80), Y(-170), X(80), Y(0)), "#5a3d28", 4); p.rect((X(-90), Y(-186), X(90), Y(-168)), "#d8d2c4", 3)
    p.chord((X(-60), Y(-240), X(60), Y(-150)), 0, 180, "#efe9dc", 3); p.blob([(X(40), Y(-190)), (X(34), Y(-240)), (X(50), Y(-270)), (X(66), Y(-240)), (X(62), Y(-190))], "#efe9dc", 3)


def _p_crate(p, x, y, s, glows, color="#7a5a38", **k):
    X, Y = _S(x, y, s); p.rect((X(-70), Y(-120), X(70), Y(0)), color, 4); p.line([(X(-70), Y(-120)), (X(70), Y(0))], shade(color, .7), 8); p.rect((X(-70), Y(-120), X(70), Y(-98)), lite(color, 1.1), 3); p.rect((X(-70), Y(-22), X(70), Y(0)), lite(color, 1.1), 3)


def _p_barrel(p, x, y, s, glows, color="#7a5a38", **k):
    X, Y = _S(x, y, s); p.blob([(X(-52), Y(0)), (X(-66), Y(-80)), (X(-52), Y(-160)), (X(52), Y(-160)), (X(66), Y(-80)), (X(52), Y(0))], color, 4)
    for b in (-130, -30): p.line([(X(-58), Y(b)), (X(58), Y(b))], "#3a3632", 8)


def _p_globe(p, x, y, s, glows, **k):
    X, Y = _S(x, y, s); p.rect((X(-6), Y(-40), X(6), Y(0)), "#3a2a1a", 3); p.ell((X(-34), Y(-8), X(34), Y(6)), "#3a2a1a", 3)
    p.ell((X(-52), Y(-140), X(52), Y(-36)), "#5a86a0", 4); p.blob([(X(-30), Y(-110)), (X(-4), Y(-124)), (X(10), Y(-96)), (X(-10), Y(-70)), (X(-30), Y(-84))], "#9aa86a", 2); p.blob([(X(18), Y(-80)), (X(36), Y(-90)), (X(34), Y(-60))], "#9aa86a", 2)


def _p_bulb(p, x, y, s, glows, k=1.0, **kw):
    """A bare bulb on a flex from the ceiling: y is the bulb's height."""
    X, Y = _S(x, y, s); p.line([(X(0), -10), (X(0), Y(-34))], OUT, 4); p.rect((X(-10), Y(-36), X(10), Y(-16)), "#3a3632", 3)
    p.blob([(X(-12), Y(-16)), (X(-24), Y(12)), (X(0), Y(36)), (X(24), Y(12)), (X(12), Y(-16))], mix("#5a5648", "#ffe9a8", k), 3); glows.append((X(0), Y(10), 420 * s, "#ffd98a", .75 * k))


PROPS = {"stove": _p_stove, "bed": _p_bed, "crib": _p_crib, "bookshelf": _p_bookshelf, "desk": _p_desk, "table": _p_table, "chair": _p_chair, "armchair": _p_armchair,
         "lamp": _p_lamp, "oil_lamp": _p_oil_lamp, "candle": _p_candle, "workbench": _p_workbench, "cabinet": _p_cabinet, "wardrobe": _p_wardrobe, "chest": _p_chest,
         "shelf": _p_shelf, "clock": _p_clock, "picture": _p_picture, "mirror": _p_mirror, "door": _p_door, "fireplace": _p_fireplace, "coil": _p_coil, "motor": _p_motor,
         "blackboard": _p_blackboard, "hatstand": _p_hatstand, "washstand": _p_washstand, "crate": _p_crate, "barrel": _p_barrel, "globe": _p_globe, "bulb": _p_bulb}


@static
def street(seed=1, lit=0.45, lamps=(380, 1500), moon=True, snow=False, skyline=False, ground_y=800, blur=0, dim=1.0):
    """A night street: brick terraces with coloured doors and lit windows, street lamps, cobbles. Characters stand at about y=900."""
    im = sky_image("night", seed=seed).copy(); p = Pen((0, 0, W, H)); R = random.Random(seed); glows = []
    if moon: p.ell((1480, 70, 1580, 170), "#f3ead0", 0); glows.append((1530, 120, 260, "#c8d0f0", .35))
    if skyline:
        xx = -20
        while xx < W:
            bw = 70 + R.random() * 120; bh = 240 + R.random() * 330; p.rect((xx, ground_y - 250 - bh, xx + bw, ground_y), "#0e1426", 0)
            for _ in range(int(bh / 40)):
                if R.random() < .5: wx = xx + 8 + R.random() * (bw - 22); wy = ground_y - 250 - bh + 12 + R.random() * (bh - 40); p.rect((wx, wy, wx + 8, wy + 12), "#d8a84a", 0)
            xx += bw + 4
    xx = -60; n = 0
    while xx < W:
        bw = 300 + R.randrange(0, 3) * 30; top = ground_y - 470 - R.randrange(0, 3) * 26; c = R.choice(["#4a3038", "#3d2c36", "#52343a", "#3a3040", "#47383a"])
        p.rect((xx, top, xx + bw, ground_y), c, 3)
        for j in range(int((ground_y - top) / 34)):                                             # brick courses
            yy = top + j * 34; p.line([(xx, yy), (xx + bw, yy)], shade(c, .82), 2)
            for bx in range(int(xx) + (j % 2) * 40, int(xx + bw), 80): p.line([(bx, yy), (bx, yy + 34)], shade(c, .82), 2)
        p.poly([(xx - 10, top), (xx + bw + 10, top), (xx + bw - 14, top - 60), (xx + 14, top - 60)], "#1a1c2c", 3)       # roof
        p.rect((xx + bw * .7, top - 112, xx + bw * .7 + 44, top - 44), shade(c, .8), 3)                                    # chimney
        dx = xx + (40 if n % 2 else bw - 130); dc = R.choice(["#8a2c2c", "#2c5a4a", "#2c3f6a", "#7a5a2a", "#4a2c5a"])
        p.rect((dx - 10, ground_y - 222, dx + 100, ground_y), shade(c, .6), 3); p.rect((dx, ground_y - 212, dx + 90, ground_y), dc, 3)
        p.rect((dx + 12, ground_y - 196, dx + 78, ground_y - 120), shade(dc), 2); p.ell((dx + 70, ground_y - 106, dx + 82, ground_y - 94), "#c9a23a", 2)
        p.text(dx + 45, ground_y - 238, str(R.randrange(2, 60)), 22, "serif-bold", "#c9b88a")
        wins = [(xx + 40, top + 50), (xx + bw - 130, top + 50), ((xx + bw - 130) if n % 2 else (xx + 40), ground_y - 200)]
        for wx, wy in wins:
            on = R.random() < lit; p.rect((wx - 8, wy - 8, wx + 98, wy + 128), shade(c, .6), 3); p.rect((wx, wy, wx + 90, wy + 120), "#f2c45a" if on else "#141a2c", 3)
            p.line([(wx + 45, wy), (wx + 45, wy + 120)], shade(c, .5), 5); p.line([(wx, wy + 56), (wx + 90, wy + 56)], shade(c, .5), 5)
            if on: glows.append((wx + 45, wy + 60, 170, "#f2b04a", .5)); p.poly([(wx, wy), (wx + 30, wy), (wx + 22, wy + 120), (wx, wy + 120)], "#d8964a", 0)
            p.rect((wx - 12, wy + 126, wx + 102, wy + 138), shade(c, .5), 2)
        xx += bw; n += 1
    p.rect((0, ground_y, W, ground_y + 44), "#2a2c3a", 3); p.rect((0, ground_y + 44, W, H), "#1a1c2a", 0)
    for j in range(6):
        yy = ground_y + 60 + j * j * 7 + j * 22; p.line([(0, yy), (W, yy)], "#262a3c", 3)
        for bx in range(-100, W + 100, 150): p.line([(bx + (j % 2) * 75, yy), (bx + (j % 2) * 75 - (960 - bx) * .03, yy + 30 + j * 14)], "#262a3c", 3)
    for lx in lamps:
        p.rect((lx - 7, ground_y - 330, lx + 7, ground_y + 30), "#14121a", 3); p.rect((lx - 16, ground_y + 10, lx + 16, ground_y + 34), "#14121a", 3)
        p.poly([(lx - 22, ground_y - 392), (lx + 22, ground_y - 392), (lx + 15, ground_y - 330), (lx - 15, ground_y - 330)], "#ffc968", 3); p.poly([(lx - 28, ground_y - 392), (lx + 28, ground_y - 392), (lx, ground_y - 420)], "#14121a", 3)
        glows.append((lx, ground_y - 360, 400, "#f29a3a", .8)); glows.append((lx, ground_y + 60, 300, "#f29a3a", .22))
    if snow:
        p.rect((0, ground_y - 6, W, ground_y + 10), "#d8dcec", 0)
    sp = p.image(); im.paste(sp, (0, 0), sp)
    for g in glows: glow(im, *g)
    return _finish(im, blur, dim)


@static
def stage(cx=960, color="#ffe2a8", floor_y=860, spread=420, bg="#0b0a0e", floor="#16131a", blur=0, dim=1.0):
    """Tension: near-black, one lamp overhead, a cone of light and its pool on the floor. Stand the figure at (cx, floor_y)."""
    p = Pen((0, 0, W, H)); p.rect((0, 0, W, H), bg, 0); p.rect((0, floor_y - 90, W, H), floor, 0); p.line([(0, floor_y - 90), (W, floor_y - 90)], shade(floor, .6), 3)
    p.line([(cx, -10), (cx, 46)], OUT, 5); p.poly([(cx - 46, 86), (cx - 22, 44), (cx + 22, 44), (cx + 46, 86)], "#2a2622", 3); p.ell((cx - 16, 78, cx + 16, 104), "#fff1c4", 2)
    im = _pen_to_rgb(p); cone(im, cx, 80, floor_y + 30, 70, spread * 2, color, 1.0); glow(im, cx, 92, 150, color, .9)
    return _finish(im, blur, dim)


@static
def exterior(sky="sunset", hills=2, trees="pine", n_trees=9, ground="#1a1420", sun=None, moon=None, stars=None, clouds=3, sea=False, seed=1, horizon=800, blur=0, dim=1.0):
    """A far place: a gradient sky, silhouetted hills and trees, dark ground from y=horizon down. trees: pine, round, bare, palm, none."""
    im = sky_image(sky, stars=stars, seed=seed).copy(); R = random.Random(seed); p = Pen((0, 0, W, H)); top = rgb(SKIES[sky][0][1]); low = rgb(SKIES[sky][-1][1])
    if sun: glow(im, sun[0], sun[1], 520, lite(low, 1.1), .8); p.ell((sun[0] - 70, sun[1] - 70, sun[0] + 70, sun[1] + 70), lite(low, 1.25), 0)
    if moon: glow(im, moon[0], moon[1], 300, "#c8d0f0", .4); p.ell((moon[0] - 50, moon[1] - 50, moon[0] + 50, moon[1] + 50), "#f3ead0", 0)
    for i in range(clouds):
        cx, cy = R.random() * W, 90 + R.random() * 330; cw = 260 + R.random() * 360; cc = mix(top, low, .28 if sky not in ("storm", "night") else .12)
        if sky == "storm": cc = mix("#0e1220", "#3a4258", .25 + R.random() * .2)
        for k in range(5): p.ell((cx - cw / 2 + k * cw / 5.5, cy - 26 - (k % 2) * 22, cx - cw / 2 + k * cw / 5.5 + cw / 3, cy + 30), cc, 0)
        p.rbox((cx - cw / 2, cy, cx + cw / 2 + cw / 8, cy + 34), 17, cc, 0)
    for hgt in range(hills):
        k = (hgt + 1) / (hills + 1); col = mix(mix(top, low, .5), ground, .35 + .5 * k); base = horizon - (hills - hgt) * 70 + 40
        pts = [(-20, H)] + [(xx, base - 60 * math.sin(xx / (230 + hgt * 90) + R.random() * .2 + hgt * 2 + seed) - 40 * math.sin(xx / 97 + hgt)) for xx in range(-20, W + 80, 80)] + [(W + 20, H)]
        p.poly(smooth(pts, 4), col, 3 if hgt == hills - 1 else 0)
    if sea:
        p.rect((0, horizon, W, H), mix(ground, low, .18), 0)
        for j in range(9):
            yy = horizon + 16 + j * j * 4 + j * 12
            for xx in range(int(R.random() * 200) - 100, W, 240 + j * 30): p.line([(xx, yy), (xx + 70 + j * 10, yy)], mix(ground, low, .5), 3)
    else: p.poly([(-10, horizon), (W + 10, horizon), (W + 10, H + 10), (-10, H + 10)], ground, 3)
    if trees and trees != "none" and not sea:
        for i in range(n_trees):
            tx = (i + .2 + R.random() * .6) * W / n_trees; th = 150 + R.random() * 170; ty = horizon + 8 + R.random() * 16; _tree(p, trees, tx, ty, th, ground)
    sp = p.image(); im.paste(sp, (0, 0), sp)
    return _finish(im, blur, dim)


def _tree(p, kind, x, y, h, c):
    if kind == "pine":
        p.rect((x - h * .04, y - h * .3, x + h * .04, y), c, 0)
        for k in range(4): w = h * (.3 - k * .055); yy = y - h * (.18 + k * .2); p.poly([(x - w, yy), (x + w, yy), (x, yy - h * .34)], c, 0)
    elif kind == "round":
        p.rect((x - h * .035, y - h * .5, x + h * .035, y), c, 0)
        for dx, dy, r in ((0, -.72, .26), (-.17, -.6, .2), (.17, -.6, .2), (0, -.52, .22)): p.ell((x + (dx - r) * h, y + (dy - r) * h, x + (dx + r) * h, y + (dy + r) * h), c, 0)
    elif kind == "palm":
        p.line([(x, y), (x + h * .06, y - h * .5), (x - h * .02, y - h * .9)], c, h * .05)
        for a in range(0, 360, 51): p.line([(x - h * .02, y - h * .9), (x - h * .02 + math.cos(math.radians(a)) * h * .3, y - h * .9 + math.sin(math.radians(a)) * h * .16 + h * .06)], c, h * .04)
    else:
        p.line([(x, y), (x, y - h * .6)], c, h * .05)
        for s in (-1, 1):
            p.line([(x, y - h * .4), (x + s * h * .2, y - h * .72), (x + s * h * .28, y - h * .92)], c, h * .03); p.line([(x + s * h * .2, y - h * .72), (x + s * h * .36, y - h * .76)], c, h * .02)
        p.line([(x, y - h * .6), (x + h * .04, y - h)], c, h * .03)


@static
def tabletop(wood="#6b4524", kind="wood", light=(700, 380), blur=0, dim=1.0):
    """A table seen from above, lit by one lamp off to a side. kind: wood (planks), cloth, felt."""
    p = Pen((0, 0, W, H)); p.rect((0, 0, W, H), wood, 0); R = random.Random(5)
    if kind == "wood":
        for yy in range(0, H, 180):
            p.line([(0, yy), (W, yy)], shade(wood, .62), 5)
            for _ in range(7):
                gx = R.random() * W; gy = yy + 20 + R.random() * 140; gl = 120 + R.random() * 320; p.line([(gx, gy), (gx + gl * .5, gy + 5 * (R.random() - .5)), (gx + gl, gy)], shade(wood, .86), 3)
            kx = R.random() * W; p.ell((kx, yy + 60, kx + 46, yy + 88), shade(wood, .8), 0); p.ell((kx + 12, yy + 68, kx + 34, yy + 80), shade(wood, .66), 0)
            p.line([(R.random() * W, yy), (R.random() * W, yy)], OUT, 1)
    elif kind == "cloth":
        for xx in range(0, W, 120): p.rect((xx, 0, xx + 60, H), shade(wood, .9), 0)
        for yy in range(0, H, 120): p.line([(0, yy), (W, yy)], lite(wood, 1.12), 6)
    im = _pen_to_rgb(p); im = ImageChops.multiply(im, Image.new("RGB", im.size, (150, 140, 150))); glow(im, light[0], light[1], 1100, "#ffcf8a", .55)
    return _finish(im, blur, dim)


@static
def parchment(seed=1, w=W, h=H, color="#d9c08c"):
    """Old paper, edge to edge: blotches, darker edges, a ruled border."""
    R = np.random.default_rng(seed); n = R.normal(0, 1, (h // 24 + 2, w // 24 + 2)).astype(np.float32)
    n = np.asarray(Image.fromarray(((n - n.min()) / (n.max() - n.min()) * 255).astype(np.uint8)).resize((w, h), Image.BICUBIC), np.float32) / 255
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32); e = np.minimum(np.minimum(xx, w - xx) / (w * .16), np.minimum(yy, h - yy) / (h * .2)).clip(0, 1) ** .6
    k = (0.80 + 0.2 * n) * (0.66 + 0.34 * e); im = Image.fromarray((k[..., None] * np.array(rgb(color), np.float32)).clip(0, 255).astype(np.uint8), "RGB")
    d = ImageDraw.Draw(im); c = shade(color, .52)
    d.rectangle([36, 36, w - 36, h - 36], outline=c, width=4); d.rectangle([48, 48, w - 48, h - 48], outline=c, width=1)
    for fx in (w / 3, 2 * w / 3): d.line([(fx, 0), (fx, h)], fill=shade(color, .8), width=2)
    d.line([(0, h / 2), (w, h / 2)], fill=shade(color, .8), width=2)
    return im


@static
def map_base(lands=(), names=(), seas=(), compass=(1700, 870), seed=1, grid=True, blur=0, dim=1.0):
    """A parchment map. lands: polygons as lists of points (smoothed coasts); names: (text, x, y, size) in spaced serif capitals;
    seas: the same in italic, for water. Draw route() and pin() on top of it each frame."""
    im = parchment(seed).copy(); p = Pen((0, 0, W, H)); ink = (74, 52, 30)
    if grid:
        for xx in range(160, W, 220): p.line([(xx, 50), (xx + 40, H - 50)], (150, 124, 82), 1.5)
        for yy in range(150, H, 190): p.arc((-600, yy - 2600, W + 600, yy + 60), 60, 120, (150, 124, 82), 1.5)
    for L in lands:
        pts = smooth(L, 5)
        p.poly(pts, (196, 168, 112), 0); p.poly(pts, None, 4, ink)
        cxm = sum(q[0] for q in L) / len(L); cym = sum(q[1] for q in L) / len(L)
        p.poly([(cxm + (x - cxm) * 1.035, cym + (y - cym) * 1.045) for x, y in pts], None, 1.5, (120, 96, 60))                     # a second, faint coast line
    for s, x, y, size in seas: p.text(x, y, s, size, "serif-italic", (96, 110, 120), "mm", size * .35)
    for nm in names:
        s, x, y = nm[0], nm[1], nm[2]; size = nm[3] if len(nm) > 3 else 28; p.text(x, y, s, size, "serif-bold", ink, "mm", size * .28)
    if compass:
        cx, cy = compass; p.ell((cx - 70, cy - 70, cx + 70, cy + 70), None, 3, ink); p.ell((cx - 54, cy - 54, cx + 54, cy + 54), None, 1.5, ink)
        for a in range(0, 360, 45):
            r = 92 if a % 90 == 0 else 60; ca, sa = math.cos(math.radians(a)), math.sin(math.radians(a))
            p.poly([(cx + ca * r, cy + sa * r), (cx - sa * 11, cy + ca * 11), (cx + sa * 11, cy - ca * 11)], (150, 60, 44) if a == 270 else (214, 190, 140), 2, ink)
        p.text(cx, cy - 116, "N", 34, "serif-bold", ink)
    sp = p.image(); im.paste(sp, (0, 0), sp)
    return _finish(im, blur, dim)


def route(img, pts, k=1.0, color="#7a2a22", r=5.5, gap=26):
    """A dotted route along the points, drawn as far as k (0 to 1). Give it a few points; it curves through them."""
    P = smooth(pts, 12, False) if len(pts) > 2 else list(pts); seg = [math.dist(P[i], P[i + 1]) for i in range(len(P) - 1)]; total = sum(seg) * clamp(k)
    if total <= 0: return
    xs = [q[0] for q in P]; ys = [q[1] for q in P]
    with Pen((min(xs) - 12, min(ys) - 12, max(xs) + 12, max(ys) + 12)).on(img) as p:
        d = 0.0; i = 0; acc = 0.0
        while d <= total and i < len(seg):
            while i < len(seg) and d > acc + seg[i]: acc += seg[i]; i += 1
            if i >= len(seg): break
            f = (d - acc) / max(1e-6, seg[i]); x = P[i][0] + (P[i + 1][0] - P[i][0]) * f; y = P[i][1] + (P[i + 1][1] - P[i][1]) * f
            p.ell((x - r, y - r, x + r, y + r), color, 0); d += gap


def route_point(pts, k):
    """Where the route's head is at k (for a little ship or a dot that travels along it)."""
    P = smooth(pts, 12, False) if len(pts) > 2 else list(pts); seg = [math.dist(P[i], P[i + 1]) for i in range(len(P) - 1)]; d = sum(seg) * clamp(k)
    for i, s in enumerate(seg):
        if d <= s: f = d / max(1e-6, s); return (P[i][0] + (P[i + 1][0] - P[i][0]) * f, P[i][1] + (P[i + 1][1] - P[i][1]) * f)
        d -= s
    return P[-1]


def pin(img, x, y, k=1.0, color=RED):
    """A red map pin whose point lands on (x, y); k (0 to 1) drops it in."""
    if k <= 0: return
    dy = -(1 - ease(k)) * 160
    with Pen((x - 40, y - 120 + dy, x + 50, y + 16)).on(img) as p:
        if k >= 1: p.ell((x - 14, y - 5, x + 22, y + 7), (60, 44, 30), 0)
        p.line([(x, y + dy), (x, y - 56 + dy)], (60, 60, 66), 4); p.ell((x - 22, y - 98 + dy, x + 22, y - 54 + dy), color, 3); p.ell((x - 12, y - 90 + dy, x - 2, y - 80 + dy), lite(color, 1.5), 0)


def paperclip(img, x, y, s=1.0, rot=0):
    """A wire paperclip over the top edge of a photograph at (x, y)."""
    with Pen((x - 30 * s, y - 50 * s, x + 30 * s, y + 60 * s)).on(img) as p:
        c = (170, 176, 186)
        p.line([(x - 10 * s, y + 40 * s), (x - 10 * s, y - 28 * s), (x + 10 * s, y - 28 * s), (x + 10 * s, y + 30 * s), (x - 2 * s, y + 30 * s), (x - 2 * s, y - 14 * s)], OUT, 7 * s)
        p.line([(x - 10 * s, y + 40 * s), (x - 10 * s, y - 28 * s), (x + 10 * s, y - 28 * s), (x + 10 * s, y + 30 * s), (x - 2 * s, y + 30 * s), (x - 2 * s, y - 14 * s)], c, 3.4 * s)


# ------------------------------------------------------------------ inserts: paper things for a table-top (cached RGBA sprites)
PAPER, INK = "#e9dfc6", (52, 40, 30)


def _greek(p, x0, y0, x1, y1, lh=16, seed=1, color=(120, 104, 84)):
    """Lines that stand for small print."""
    R = random.Random(seed); y = y0
    while y < y1 - 4:
        x = x0; end = x1 - (R.random() * (x1 - x0) * .5 if R.random() < .16 else 0)
        while x < end - 14: wl = min(end - x, 16 + R.random() * 50); p.line([(x, y), (x + wl, y)], color, 2.4); x += wl + 8
        y += lh


@static
def newspaper(name="THE DAILY RECORD", headline="HEADLINE", sub="", date="", w=760, h=980, picture=None):
    """A newspaper front page. picture(pen, box) can draw the engraving; otherwise a grey block stands in."""
    p = Pen((0, 0, w, h)); p.rect((3, 3, w - 3, h - 3), PAPER, 3)
    p.text(w / 2, 62, name, 56, "old", INK); p.line([(34, 104), (w - 34, 104)], INK, 4); p.line([(34, 112), (w - 34, 112)], INK, 1.5)
    if date: p.text(w / 2, 132, date, 17, "serif", INK, track=3)
    p.line([(34, 152), (w - 34, 152)], INK, 1.5); y = 168
    size = 78
    while size > 30 and max(text_w(l, size, "serif-bold") for l in wrap(headline, size, "serif-bold", w - 90)) > w - 70 or len(wrap(headline, size, "serif-bold", w - 90)) > 3: size -= 4
    for l in wrap(headline, size, "serif-bold", w - 90): p.text(w / 2, y + size * .55, l, size, "serif-bold", INK); y += size * 1.08
    if sub:
        for l in wrap(sub, 27, "serif-italic", w - 120): p.text(w / 2, y + 22, l, 27, "serif-italic", INK); y += 34
    y += 22; p.line([(34, y), (w - 34, y)], INK, 2); y += 18
    pb = (34, y, w * .56, min(h - 60, y + 300)); p.rect(pb, (150, 140, 124), 2.5)
    if picture: picture(p, pb); p.rect(pb, None, 2.5)
    _greek(p, w * .56 + 22, y + 6, w - 34, pb[3], seed=2)
    c3 = (w - 68 - 44) / 3
    for i in range(3): _greek(p, 34 + i * (c3 + 22), pb[3] + 26, 34 + i * (c3 + 22) + c3, h - 34, seed=3 + i)
    for i in (1, 2): p.line([(34 + i * (c3 + 22) - 11, pb[3] + 20), (34 + i * (c3 + 22) - 11, h - 34)], INK, 1.2)
    return p.image()


@static
def envelope(name="Mr. Someone", w=620, h=380, stamp=True, second=""):
    """An envelope with a handwritten name."""
    p = Pen((0, 0, w, h)); c = "#e6d6b0"; p.rect((3, 3, w - 3, h - 3), c, 3.5)
    p.line([(4, 4), (w / 2, h * .52), (w - 4, 4)], shade(c, .78), 3); p.line([(4, h - 4), (w * .36, h * .42)], shade(c, .86), 2); p.line([(w - 4, h - 4), (w * .64, h * .42)], shade(c, .86), 2)
    size = 64
    while text_w(name, size, "script") > w - 110 and size > 26: size -= 4
    p.text(w / 2, h * .56, name, size, "script", (40, 34, 60))
    if second: p.text(w / 2, h * .56 + size * .9, second, size * .6, "script", (40, 34, 60))
    if stamp:
        p.rect((w - 104, 24, w - 28, 112), "#a8483c", 2.5); p.ell((w - 86, 44, w - 46, 92), "#e6c8a8", 2); p.arc((w - 150, 28, w - 60, 118), 0, 360, (70, 60, 60), 2)
    return p.image()


@static
def photo(draw=None, caption="", w=380, h=460, stamp=None, tone="#cdb48a"):
    """A photograph with a white border. draw(pen, box) paints the picture; stamp: red text stamped across it."""
    p = Pen((0, 0, w, h)); p.rect((3, 3, w - 3, h - 3), "#efe8d6", 3); box = (26, 26, w - 26, h - (84 if caption else 26)); p.rect(box, tone, 2.5)
    if draw: draw(p, box); p.rect(box, None, 2.5)
    if caption: p.text(w / 2, h - 46, caption, 30, "script", INK)
    im = p.image()
    if stamp: s = stamp_mark(stamp, size=int(w * .82 / (len(stamp) * .84 + 1))).rotate(-14, resample=Image.BICUBIC, expand=True); im.paste(s, ((w - s.width) // 2, (h - s.height) // 2 - 10), s)
    return im


def photo_of(spec, caption="", w=380, h=460, stamp=None, expr="neutral"):
    """A sepia portrait photograph of a character (cached)."""
    return _photo_of(_frz(spec), caption, w, h, stamp, expr)


@static
def _photo_of(fspec, caption, w, h, stamp, expr):
    spec = dict(fspec)
    def draw(p, box):
        x0, y0, x1, y1 = box; bw, bh = int(x1 - x0), int(y1 - y0); im = Image.new("RGB", (bw, bh), (150, 130, 104)); glow(im, bw // 2, bh // 3, bw * .8, "#e8d8b0", .5)
        bust(im, spec, bw // 2, bh + 4, h=bh * 1.02, T=1.0, expr=expr, tilt=0, bob=False); sepia(im, 1.0)
        p.im.paste(im.resize((bw * p.ss, bh * p.ss), Image.LANCZOS), (int(x0 * p.ss), int(y0 * p.ss)))
    return photo.__wrapped__(draw, caption, w, h, stamp)


@static
def stamp_mark(text="VOID", color=RED, size=64):
    """A rubber stamp: boxed capitals, a little worn."""
    tw = int(text_w(text, size, "sans-bold", size * .12)); w, h = tw + size, int(size * 1.7); p = Pen((0, 0, w, h))
    p.rbox((4, 4, w - 4, h - 4), 8, None, size * .09, color); p.text(w / 2, h / 2, text, size, "sans-bold", color, track=size * .12)
    im = p.image(); R = np.random.default_rng(3); n = Image.fromarray((R.random((h // 3 + 1, w // 3 + 1)) > .16).astype(np.uint8) * 255).resize((w, h), Image.BILINEAR)
    im.putalpha(ImageChops.multiply(im.getchannel("A"), n.point(lambda v: 150 + v * 105 // 255))); return im


@static
def folder(label="CASE FILE", w=640, h=820, seal=True, color="#b08a4a"):
    """A card folder with a tab, a label and a wax seal."""
    p = Pen((0, 0, w, h)); p.poly([(3, 60), (w * .34, 60), (w * .4, 4), (w * .72, 4), (w * .78, 60), (w - 3, 60), (w - 3, h - 3), (3, h - 3)], color, 3.5)
    p.rect((16, 76, w - 16, h - 16), None, 2, shade(color, .8)); p.rect((w * .2, h * .2, w * .8, h * .36), PAPER, 3)
    size = 46
    while text_w(label, size, "mono") > w * .54 and size > 18: size -= 3
    p.text(w / 2, h * .28, label, size, "mono", INK)
    for i in range(3): p.line([(w * .2, h * (.46 + i * .06)), (w * (.74 - i * .12), h * (.46 + i * .06))], shade(color, .7), 3)
    if seal: _seal(p, w * .7, h * .78, 62)
    return p.image()


def _seal(p, x, y, r, color=RED):
    pts = [(x + math.cos(a / 14 * 2 * math.pi) * r * (1 + .09 * ((a * 7) % 3 - 1)), y + math.sin(a / 14 * 2 * math.pi) * r * (1 + .09 * ((a * 5) % 3 - 1))) for a in range(14)]
    p.blob(pts, color, 3); p.ell((x - r * .62, y - r * .62, x + r * .62, y + r * .62), shade(color), 2.5); p.text(x, y - 2, "✦", r * .7, "sans", lite(color, 1.3))


@static
def coin(r=46, color="#c9a23a", mark="5"):
    p = Pen((0, 0, 2 * r + 8, 2 * r + 8)); c = r + 4
    p.ell((4, 4, 2 * r + 4, 2 * r + 4), color, 3); p.chord((4, 4, 2 * r + 4, 2 * r + 4), 20, 150, shade(color)); p.ell((4 + r * .2, 4 + r * .2, 2 * r + 4 - r * .2, 2 * r + 4 - r * .2), lite(color, 1.08), 2)
    p.text(c, c - 1, mark, r * .95, "serif-bold", shade(color, .5)); p.ell((4, 4, 2 * r + 4, 2 * r + 4), None, 3)
    return p.image()


@static
def banknote(value="1", w=420, h=190, color="#9bb08a"):
    p = Pen((0, 0, w, h)); p.rect((3, 3, w - 3, h - 3), color, 3); p.rect((16, 16, w - 16, h - 16), None, 2, shade(color, .6))
    p.ell((w / 2 - 52, h / 2 - 62, w / 2 + 52, h / 2 + 62), lite(color, 1.12), 2.5, shade(color, .5)); p.ell((w / 2 - 20, h / 2 - 38, w / 2 + 20, h / 2 + 2), shade(color, .6), 0); p.chord((w / 2 - 36, h / 2, w / 2 + 36, h / 2 + 80), 180, 360, shade(color, .6))
    for cx in (52, w - 52): p.text(cx, h / 2, value, 62, "serif-bold", shade(color, .45))
    return p.image()


@static
def letter(lines=("Dear Sir,",), title="", signature="", w=640, h=840, seal=False, hand=True, small=4):
    """A handwritten letter, or (hand=False, a title, seal=True) a contract. `small` rows of faint writing follow the lines."""
    p = Pen((0, 0, w, h)); p.rect((3, 3, w - 3, h - 3), PAPER, 3); y = 70; ink = (40, 34, 60) if hand else INK
    p.line([(4, h * .34), (w - 4, h * .34)], shade(PAPER, .9), 2); p.line([(4, h * .67), (w - 4, h * .67)], shade(PAPER, .9), 2)        # folds
    if title:
        size = 44
        while text_w(title, size, "old") > w - 90 and size > 20: size -= 3
        p.text(w / 2, y, title, size, "old", INK); p.line([(w * .2, y + 38), (w * .8, y + 38)], INK, 2); y += 86
    for l in lines:
        for ll in wrap(l, 40 if hand else 27, "script" if hand else "serif", w - 110): p.text(56, y, ll, 40 if hand else 27, "script" if hand else "serif", ink, "lm"); y += 50 if hand else 38
        y += 6
    for i in range(small):
        if y > h - 220: break
        if hand:
            pts = [(56 + j * 14, y + math.sin(j * 1.9 + i * 2.3) * 6 + math.sin(j * .7 + i) * 3) for j in range(int((w - 120 - (i % 3) * 60) / 14))]; p.line(pts, mix(ink, PAPER, .25), 2.2)
        else: _greek(p, 56, y, w - 56, y + 4, seed=i + 11)
        y += 44 if hand else 30
    if signature: p.text(w - 70, h - 130, signature, 60, "script", ink, "rm"); p.line([(w * .46, h - 92), (w - 60, h - 92)], ink, 2)
    if seal: _seal(p, 120, h - 130, 58)
    return p.image()


def torn(sprite, edge="bottom", seed=1, depth=26):
    """A copy of a sprite with one edge torn off (bottom, top, left or right)."""
    return _torn(sprite.tobytes(), sprite.size, edge, seed, depth)


@static
def _torn(data, size, edge, seed, depth):
    sp = Image.frombytes("RGBA", size, data); w, h = size; R = random.Random(seed); m = Image.new("L", size, 255); d = ImageDraw.Draw(m)
    n = (w if edge in ("bottom", "top") else h) // 18 + 2; js = [depth * (.3 + R.random() * .9) for _ in range(n)]
    if edge == "bottom": d.polygon([(0, h)] + [(i * 18, h - js[i]) for i in range(n)] + [(w, h)], fill=0)
    elif edge == "top": d.polygon([(0, 0)] + [(i * 18, js[i]) for i in range(n)] + [(w, 0)], fill=0)
    elif edge == "left": d.polygon([(0, 0)] + [(js[i], i * 18) for i in range(n)] + [(0, h)], fill=0)
    else: d.polygon([(w, 0)] + [(w - js[i], i * 18) for i in range(n)] + [(w, h)], fill=0)
    out = sp.copy(); out.putalpha(ImageChops.multiply(sp.getchannel("A"), m))
    edge_band = ImageChops.subtract(m.filter(ImageFilter.MaxFilter(3)), m.filter(ImageFilter.MinFilter(7)))                            # the torn fibre: a pale rim
    out.paste((250, 246, 236, 255), (0, 0), ImageChops.multiply(edge_band, out.getchannel("A"))); return out


# ------------------------------------------------------------------ cards and type
def _emblem(p, kind, x, y, s, c):
    if kind == "bolt": p.poly([(x + 6 * s, y - 30 * s), (x - 16 * s, y + 4 * s), (x - 2 * s, y + 4 * s), (x - 8 * s, y + 30 * s), (x + 16 * s, y - 6 * s), (x + 2 * s, y - 6 * s)], c, 0)
    elif kind == "flame": p.blob([(x, y - 30 * s), (x + 12 * s, y - 6 * s), (x + 16 * s, y + 14 * s), (x, y + 28 * s), (x - 16 * s, y + 14 * s), (x - 8 * s, y - 4 * s)], c, 0); p.blob([(x, y - 4 * s), (x + 6 * s, y + 14 * s), (x, y + 22 * s), (x - 6 * s, y + 14 * s)], (0, 0, 0), 0)
    elif kind == "gear":
        for a in range(0, 360, 45): ca, sa = math.cos(math.radians(a)), math.sin(math.radians(a)); p.line([(x + ca * 16 * s, y + sa * 16 * s), (x + ca * 27 * s, y + sa * 27 * s)], c, 8 * s)
        p.ell((x - 20 * s, y - 20 * s, x + 20 * s, y + 20 * s), c, 0); p.ell((x - 8 * s, y - 8 * s, x + 8 * s, y + 8 * s), (0, 0, 0), 0)
    elif kind == "bird": p.blob([(x - 30 * s, y - 6 * s), (x - 10 * s, y - 14 * s), (x, y - 2 * s), (x + 10 * s, y - 14 * s), (x + 30 * s, y - 6 * s), (x + 12 * s, y - 4 * s), (x, y + 12 * s), (x - 12 * s, y - 4 * s)], c, 0)
    elif kind == "star": p.poly([(x + math.cos(math.radians(a * 36 - 90)) * (28 if a % 2 == 0 else 11) * s, y + math.sin(math.radians(a * 36 - 90)) * (28 if a % 2 == 0 else 11) * s) for a in range(10)], c, 0)
    elif kind == "tower":
        p.poly([(x - 14 * s, y + 30 * s), (x - 5 * s, y - 8 * s), (x + 5 * s, y - 8 * s), (x + 14 * s, y + 30 * s)], None, 3 * s, c); p.chord((x - 22 * s, y - 30 * s, x + 22 * s, y + 6 * s), 180, 360, c)
        p.line([(x - 11 * s, y + 16 * s), (x + 8 * s, y + 4 * s)], c, 2 * s); p.line([(x + 11 * s, y + 16 * s), (x - 8 * s, y + 4 * s)], c, 2 * s)
    elif kind == "sun":
        p.ell((x - 13 * s, y - 13 * s, x + 13 * s, y + 13 * s), c, 0)
        for a in range(0, 360, 30): ca, sa = math.cos(math.radians(a)), math.sin(math.radians(a)); p.line([(x + ca * 19 * s, y + sa * 19 * s), (x + ca * 29 * s, y + sa * 29 * s)], c, 3.4 * s)
    elif kind == "wave":
        for k in (-1, 0, 1): p.line([(x - 30 * s + i * 6 * s, y + k * 13 * s + math.sin(i * 1.05) * 5 * s) for i in range(11)], c, 3.4 * s)


@static
def _card_sprite(numeral, title, emblem, color):
    p = Pen((0, 0, W, 460)); c = rgb(color)
    _emblem(p, emblem, W / 2, 70, 1.25, c)
    p.line([(W / 2 - 150, 150), (W / 2 - 24, 150)], mix(c, (0, 0, 0), .45), 2); p.line([(W / 2 + 24, 150), (W / 2 + 150, 150)], mix(c, (0, 0, 0), .45), 2); p.poly([(W / 2, 143), (W / 2 + 7, 150), (W / 2, 157), (W / 2 - 7, 150)], c, 0)
    if numeral: p.text(W / 2 + 8, 206, f"CHAPTER {numeral}" if len(numeral) < 6 else numeral, 34, "serif", mix(c, (0, 0, 0), .2), "mm", 15)
    size = 96
    while text_w(title, size, "old") > W - 300 and size > 40: size -= 6
    p.text(W / 2, 330, title, size, "old", c)
    return p.image()


def chapter_card(img, t, D, numeral="I", title="", emblem="bolt", color="#e8dcc0", fade=0.5):
    """A chapter card: black, a small emblem, CHAPTER II in tracked capitals, the title in an old-style serif; it fades in and out."""
    img.paste((0, 0, 0), (0, 0, W, H)); k = min(ease(t / fade), ease((D - t) / fade))
    put(img, _card_sprite(numeral, title, emblem, color), W / 2, 540 + 10 * (1 - ease(t / 1.2)), "mm", alpha=k)


@static
def _tag_sprite(s):
    tw = int(text_w(s, 26, "serif-bold", 7)); p = Pen((0, 0, tw + 64, 64))
    p.rect((3, 3, tw + 61, 61), (16, 13, 11), 0); p.rect((3, 3, tw + 61, 61), None, 2, (222, 208, 176)); p.rect((9, 9, tw + 55, 55), None, 1, (150, 138, 112))
    p.text((tw + 64) / 2 + 3, 31, s, 26, "serif-bold", (232, 220, 190), "mm", 7)
    return p.image()


def location_tag(img, s, k=1.0):
    """A small boxed label in the top right: SMILJAN · 1856."""
    if k > 0.01: sp = _tag_sprite(s); put(img, sp, W - 70 + (1 - ease(k)) * 30, 64, "rt", alpha=clamp(k))


def slam(img, s, t, sub=None, color="#f3ead8", size=420, y=520, style="old", dark=0.0, x=W / 2):
    """A giant date or number that slams in with a scale-pop. t: seconds since it hits (nothing before 0)."""
    if t < 0: return
    if dark: darken(img, 1 - dark * clamp(t * 8))
    while text_w(s, size, style) > W - 160 and size > 80: size -= 20
    k = clamp(t / 0.22); sc = 1.9 - 0.9 * ease(k) + 0.07 * math.sin(clamp((t - .22) / .3) * math.pi) + 0.012 * t
    text(img, x + 8, y + 10, s, size, style, (0, 0, 0), "mm", alpha=.55 * k, scale=sc); text(img, x, y, s, size, style, color, "mm", alpha=k, scale=sc)
    if sub: text(img, x, y + size * .62, sub, 44, "serif", color, "mm", 14, alpha=ease((t - .35) * 3))


def end_card(img, s, t, D, sub=None, color="#efe6d0", dim=0.42, size=64):
    """A closing line over what is already drawn (which it dims): the last shot."""
    darken(img, 1 - (1 - dim) * ease(t / 0.8)); L = wrap(s, size, "old", W - 420); y = 540 - (len(L) - 1) * size * .65
    for i, l in enumerate(L): text(img, W / 2, y + i * size * 1.3, l, size, "old", color, "mm", alpha=ease((t - .4 - i * .5) / .9))
    if sub: text(img, W / 2, y + len(L) * size * 1.3 + 30, sub, 30, "serif", color, "mm", 10, alpha=ease((t - 1.2 - len(L) * .5) / .9) * .8)


def caption(img, s, k=1.0, y=960, size=44):
    """A small serif-italic line at the foot of the frame, on a soft dark band."""
    if k <= 0.01: return
    tw = text_w(s, size, "serif-italic"); band = Image.new("RGB", (int(tw + 120), int(size * 1.9)), (0, 0, 0))
    img.paste(band, (int(W / 2 - band.width / 2), int(y - band.height / 2)), Image.new("L", band.size, int(150 * clamp(k))))
    text(img, W / 2, y, s, size, "serif-italic", "#efe6d0", "mm", alpha=clamp(k))


# ------------------------------------------------------------------ effects
def fire(img, x, y, w, h, T, seed=0, glow_k=0.8, outline=True):
    """Flat cartoon fire: three layers of tongues (red-orange, orange, yellow), re-cut twelve times a second. Rooted on y, centred on x."""
    fr = int(T * 12); n = max(3, int(w / 120))
    if glow_k: glow(img, x, y - h * .35, max(w, h) * 1.1, FIRE_O, glow_k * (.85 + .15 * math.sin(T * 17)))
    with Pen((x - w / 2 - 50, y - h * 1.3, x + w / 2 + 50, y + 8)).on(img) as p:
        for li, (col, ws, hs) in enumerate((("#d9431c", 1.0, 1.0), (FIRE_O, .84, .76), (FIRE_Y, .6, .5))):
            pts = [(x - w / 2 * ws, y)]; m = n * 2
            for i in range(m + 1):
                fxp = x - w / 2 * ws + w * ws * i / m; env = math.sin(math.pi * (i + .5) / (m + 1)) ** .6
                peak = i % 2 == 1; r = _rnd(seed, li, i, fr); r2 = _rnd(seed, li, i, fr // 2)
                hh = h * hs * env * ((.6 + .5 * r) if peak else (.34 + .16 * r2)); lean = math.sin(T * 4 + i * 1.7 + li) * w * .03
                if peak: pts += [(fxp - w * ws / m * .32, y - hh * .62), (fxp + lean, y - hh), (fxp + w * ws / m * .3 + lean * .3, y - hh * .6)]
                else: pts.append((fxp, y - hh))
            pts.append((x + w / 2 * ws, y))
            p.poly(smooth(pts, 4, False) + [(x + w / 2 * ws, y + 6), (x - w / 2 * ws, y + 6)], col, 3 if (li == 0 and outline) else 0)


def strike(T, t0, dur=0.55):
    """How bright a lightning strike that hits at t0 is at time T: a hard flash, a flicker, a decay (0 when it is not striking)."""
    t = T - t0
    if t < 0 or t > dur: return 0.0
    return (1.0 if t < .07 else .25 if t < .12 else .85 if t < .2 else max(0.0, 1 - (t - .2) / (dur - .2)) * .6)


def lightning(img, x0, y0, x1, y1, seed=1, k=1.0, w=6, color="#cfd8ff", branches=3):
    """A lightning bolt from (x0, y0) down to (x1, y1). k: its brightness (use strike(T, t0)); nothing is drawn at 0."""
    if k <= 0.02: return
    R = random.Random(seed)
    def path(a, b, rough):
        pts = [a, b]
        for _ in range(4):
            out = [pts[0]]
            for i in range(len(pts) - 1):
                (ax, ay), (bx, by_) = pts[i], pts[i + 1]; d = math.dist(pts[i], pts[i + 1]) * rough
                out += [((ax + bx) / 2 + (R.random() - .5) * d, (ay + by_) / 2 + (R.random() - .5) * d * .4), pts[i + 1]]
            pts = out
        return pts
    main = path((x0, y0), (x1, y1), .34); paths = [(main, w)]
    for _ in range(branches):
        i = R.randrange(3, len(main) - 3); ax, ay = main[i]; L = math.dist((x0, y0), (x1, y1)) * (.2 + R.random() * .25); a = math.atan2(y1 - y0, x1 - x0) + (R.random() - .5) * 1.5
        paths.append((path((ax, ay), (ax + math.cos(a) * L, ay + math.sin(a) * L), .4), w * .5))
    xs = [q[0] for pp, _ in paths for q in pp]; ys = [q[1] for pp, _ in paths for q in pp]
    glow(img, (x0 + x1) / 2, (y0 + y1) / 2, math.dist((x0, y0), (x1, y1)) * .7, color, .5 * k)
    with Pen((min(xs) - 30, min(ys) - 30, max(xs) + 30, max(ys) + 30)).on(img) as p:
        for pp, ww in paths: p.line(pp, mix(color, "#6a78d8", .5), ww * 2.4)
        for pp, ww in paths: p.line(pp, (255, 255, 255) if k > .5 else rgb(color), ww)


def rain(img, T, n=260, slant=0.22, k=0.5, color="#aab8d8", seed=0, speed=1.9, length=46):
    """Rain streaks across the whole frame."""
    m = Image.new("L", (W, H), 0); d = ImageDraw.Draw(m); a = int(255 * k)
    for i in range(n):
        ph = (_rnd(seed, i, 1) + T * speed * (.8 + .4 * _rnd(seed, i, 2))) % 1; x = _rnd(seed, i, 3) * (W + 400) - 200 + ph * slant * H; y = ph * (H + 200) - 100; L = length * (.6 + _rnd(seed, i, 4) * .8)
        d.line([(x, y), (x + slant * L, y + L)], fill=int(a * (.5 + .5 * _rnd(seed, i, 5))), width=2 if i % 3 else 3)
    img.paste(rgb(color), (0, 0), m)


def snow(img, T, n=160, k=0.85, seed=0, speed=0.12):
    """Slow snow across the whole frame."""
    m = Image.new("L", (W, H), 0); d = ImageDraw.Draw(m)
    for i in range(n):
        ph = (_rnd(seed, i, 1) + T * speed * (.6 + .8 * _rnd(seed, i, 2))) % 1; r = 2 + _rnd(seed, i, 4) * 4
        x = _rnd(seed, i, 3) * W + math.sin(T * (.6 + _rnd(seed, i, 5)) + i) * 26; y = ph * (H + 40) - 20; d.ellipse([x - r, y - r, x + r, y + r], fill=int(255 * k * (.5 + .5 * _rnd(seed, i, 6))))
    img.paste((236, 238, 246), (0, 0), m)


def smoke(img, x, y, T, n=6, rise=260, size=46, color="#4a4450", seed=0, drift=40, period=3.0, outline=2.5):
    """Puffs that rise from (x, y), swell and thin out: smoke (dark) or steam (pale, outline=0)."""
    with Pen((x - size * 2.4 - abs(drift), y - rise - size * 2.2, x + size * 2.4 + abs(drift), y + size)).on(img) as p:
        puffs = []
        for i in range(n):
            ph = (T / period + i / n + _rnd(seed, i) * .2) % 1; r = size * (.35 + ph * .9) * (1 - max(0, ph - .75) * 3.2)
            if r > 2: puffs.append((ph, x + drift * ph + math.sin(T * 1.3 + i * 2.1) * size * .3 * ph, y - rise * ph, r))
        for ph, px, py, r in sorted(puffs, reverse=True): p.ell((px - r, py - r, px + r, py + r), mix(color, lite(color, 1.35), ph * .6), outline)


def arc(img, p0, p1, T, seed=0, color="#bfe3ff", w=4, rough=0.3, k=1.0):
    """A crackling electric arc between two points, re-cut fifteen times a second."""
    if k <= 0.02: return
    lightning(img, p0[0], p0[1], p1[0], p1[1], seed=_h(seed, int(T * 15)), k=k, w=w, color=color, branches=1)


def sparks(img, x, y, T, t0, n=14, seed=0, color=FIRE_Y, reach=220, life=0.7):
    """Sparks thrown from (x, y) at time t0, falling as they fade."""
    t = T - t0
    if t < 0 or t > life: return
    with Pen((x - reach - 20, y - reach - 20, x + reach + 20, y + reach * 1.3)).on(img) as p:
        for i in range(n):
            a = _rnd(seed, i) * math.tau; v = reach * (.5 + _rnd(seed, i, 2) * .9) / life; px = x + math.cos(a) * v * t; py = y + math.sin(a) * v * t + 520 * t * t
            tx = px - math.cos(a) * 22 * (1 - t / life); ty = py - math.sin(a) * 22 * (1 - t / life) - 14 * t
            p.line([(tx, ty), (px, py)], mix(color, "#ffffff", .5) if i % 3 == 0 else color, max(1.5, 5 * (1 - t / life)))


def bulb(img, x, y, r=46, k=1.0, T=0.0, base="#8a8478"):
    """A glass bulb, standing base-down with its centre at (x, y), lit to k (0 dark, 1 full) with a filament."""
    kk = clamp(k) * (.93 + .07 * math.sin(T * 23))
    if kk > .02: glow(img, x, y, r * 7 * (.5 + .5 * kk), "#ffd98a", kk)
    with Pen((x - r * 1.4, y - r * 1.5, x + r * 1.4, y + r * 2.4)).on(img) as p:
        g = mix("#3a3a36", "#fff0b8", kk)
        p.blob([(x - r * .42, y + r * 1.25), (x - r * .5, y + r * .82), (x - r * 1.0, y + r * .1), (x - r * .72, y - r * .78), (x, y - r * 1.12), (x + r * .72, y - r * .78), (x + r * 1.0, y + r * .1), (x + r * .5, y + r * .82), (x + r * .42, y + r * 1.25)], g, max(2.5, r / 12))
        p.line([(x - r * .26, y + r * 1.1), (x - r * .3, y + r * .1), (x - r * .12, y - r * .2), (x, y + r * .06), (x + r * .12, y - r * .2), (x + r * .3, y + r * .1), (x + r * .26, y + r * 1.1)], mix(OUT, "#ffffff", kk), max(2, r / 16))
        p.arc((x - r * .78, y - r * .9, x + r * .3, y + r * .3), 185, 262, mix(g, "#ffffff", .7), max(2, r / 12))
        p.rect((x - r * .44, y + r * 1.22, x + r * .44, y + r * 1.9), base, max(2.5, r / 12))
        for i in range(1, 3): p.line([(x - r * .44, y + r * (1.22 + i * .22)), (x + r * .44, y + r * (1.22 + i * .22))], OUT, max(1.5, r / 22))
        p.rect((x - r * .2, y + r * 1.9, x + r * .2, y + r * 2.12), shade(base, .5), max(2, r / 14))


# ------------------------------------------------------------------ grade, camera, the frame loop
GRADES = {  # tint: multiply colour; amt: how much of it; sat: saturation; con: contrast; lift: colour added to the blacks; vig: vignette depth
    "neutral": dict(tint="#ffffff", amt=0, sat=1.0, con=1.04, lift=(6, 5, 6), vig=.5),
    "warm": dict(tint="#ffd9a0", amt=.55, sat=1.08, con=1.06, lift=(14, 7, 3), vig=.58),
    "night": dict(tint="#8ea2e0", amt=.6, sat=.9, con=1.08, lift=(3, 5, 14), vig=.66),
    "tension": dict(tint="#c8b8b0", amt=.5, sat=.7, con=1.2, lift=(4, 3, 4), vig=.8),
    "sepia": dict(tint="#d8b98a", amt=1.0, sat=.14, con=1.02, lift=(18, 12, 6), vig=.62),
    "sunset": dict(tint="#ffc9a0", amt=.4, sat=1.12, con=1.05, lift=(12, 5, 10), vig=.55),
    "storm": dict(tint="#93a4c4", amt=.7, sat=.72, con=1.12, lift=(4, 6, 12), vig=.7),
    "fire": dict(tint="#ffb070", amt=.5, sat=1.15, con=1.14, lift=(12, 3, 0), vig=.7),
    "cold": dict(tint="#b8d0e8", amt=.6, sat=.8, con=1.05, lift=(6, 9, 14), vig=.6),
    "dawn": dict(tint="#ffe0c4", amt=.35, sat=1.0, con=1.0, lift=(14, 10, 12), vig=.45),
    "card": dict(tint="#ffffff", amt=0, sat=1.0, con=1.0, lift=(0, 0, 0), vig=.35)}


@static
def _lut(tint, amt, con, lift):
    out = []
    for c, l in zip(rgb(tint), lift):
        f = 1 - amt + amt * c / 255
        out += [int(clamp(l + (clamp(((v * f) - 128) * con + 128, 0, 255)) * (255 - l) / 255, 0, 255)) for v in range(256)]
    return out


@static
def _vignette(depth):
    y, x = np.mgrid[0:H // 4, 0:W // 4].astype(np.float32); d = np.sqrt(((x - W / 8) / (W / 8)) ** 2 + ((y - H / 8) / (H / 8)) ** 2) / 1.414
    v = 1 - depth * np.clip((d - .32) / .68, 0, 1) ** 1.7
    m = Image.fromarray((v * 255).astype(np.uint8), "L").resize((W, H), Image.BICUBIC); return Image.merge("RGB", (m, m.point(lambda a: int(a * .985)), m.point(lambda a: int(a * .97))))


@static
def _grain(i, amount):
    R = np.random.default_rng(1000 + i); n = R.normal(128, amount, (H // 2, W // 2)).clip(0, 255).astype(np.uint8)
    return Image.fromarray(n, "L").resize((W, H), Image.BILINEAR).convert("RGB")


GRAIN = 2.0          # the grain's strength (standard deviation in levels of 255, before it is softened); 0 turns it off
GRAIN_LIVE = False   # False: the grain is a fixed texture laid on each shot under the camera, which costs the video little.
                     # True: it changes every two frames, like film; that roughly doubles the size of the MP4.


def grade(img, g="neutral", vig=None):
    """Colour-grade a frame for its mood, and vignette it. Returns the new frame."""
    g = GRADES[g] if isinstance(g, str) else {**GRADES["neutral"], **g}
    if abs(g["sat"] - 1) > .01: img = ImageEnhance.Color(img).enhance(g["sat"])
    img = img.point(_lut(g["tint"], g["amt"], g["con"], tuple(g["lift"])))
    return ImageChops.multiply(img, _vignette(round(g["vig"] if vig is None else vig, 2)))


def cam(z0=1.0, z1=1.06, x0=0, y0=0, x1=0, y1=0):
    """A camera move for shot(cam=...): zoom from z0 to z1 while the view's centre goes from (x0, y0) to (x1, y1) px off the middle."""
    return (z0, z1, x0, y0, x1, y1)


CAMS = {"in": cam(1.0, 1.06), "out": cam(1.07, 1.0), "left": cam(1.07, 1.07, 34, 0, -34, 0), "right": cam(1.07, 1.07, -34, 0, 34, 0), "up": cam(1.07, 1.07, 0, 22, 0, -22),
        "down": cam(1.07, 1.07, 0, -22, 0, 22), "in-fast": cam(1.0, 1.13), "still": cam(1.0, 1.015), "none": cam(1.0, 1.0)}


def _camera(img, c, k, pop=0.0):
    z0, z1, x0, y0, x1, y1 = CAMS[c] if isinstance(c, str) else c
    z = (z0 + (z1 - z0) * k) * (1 + pop); cx = W / 2 + x0 + (x1 - x0) * k; cy = H / 2 + y0 + (y1 - y0) * k
    if abs(z - 1) < 1e-4 and abs(cx - W / 2) < .01 and abs(cy - H / 2) < .01: return img
    if abs(z0 - z1) < 1e-6 and not pop:                                    # a pure pan moves by whole pixels: the video codec then follows it almost for free
        big = img.resize((int(round(W * z)), int(round(H * z))), Image.BICUBIC)
        ox = int(round(clamp((big.width - W) / 2 + (cx - W / 2) * z, 0, big.width - W))); oy = int(round(clamp((big.height - H) / 2 + (cy - H / 2) * z, 0, big.height - H)))
        return big.crop((ox, oy, ox + W, oy + H))
    w, h = W / z, H / z; cx = clamp(cx, w / 2, W - w / 2); cy = clamp(cy, h / 2, H - h / 2)
    return img.resize((W, H), Image.BICUBIC, box=(cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2))


def shot(start, draw, cam="in", grade="neutral", trans="cut", tag=None, vig=None):
    """One entry of SHOTS. See the file's docstring."""
    return dict(start=float(start), draw=draw, cam=cam, grade=grade, trans=trans, tag=tag, vig=vig)


def run_shots(SHOTS, cast=None, dur=None, argv=None):
    """The last line of film/video.py. SHOTS: a list of shot(...) (or (start, draw) pairs). Finds the shot each frame is in, draws it,
    moves the camera, adds the location tag, grades, applies the transition and the grain, and gives the frame function to sfkit.run."""
    S = sorted([s if isinstance(s, dict) else shot(*s) for s in SHOTS], key=lambda s: s["start"])
    DUR = dur if dur is not None else (sfkit.DUR if sfkit else S[-1]["start"] + 5)
    for i, s in enumerate(S): s["end"] = S[i + 1]["start"] if i + 1 < len(S) else DUR
    short = [(round(s["start"], 2), s["draw"].__name__) for s in S if s["end"] - s["start"] < 0.5]
    if short: print("note: shots shorter than half a second:", short)
    try:                                                                                            # the shot list with each shot's middle, for `stills`
        with open("shots.txt", "w") as f:
            for i, s in enumerate(S): f.write(f"{i + 1:3d}  {s['start']:7.2f} to {s['end']:7.2f}  mid {(s['start'] + s['end']) / 2:7.2f}  {s['draw'].__name__}\n")
            f.write("mids: " + ",".join(f"{(s['start'] + s['end']) / 2:.1f}" for s in S) + "\n")
    except OSError: pass

    def render(i, T, n):
        s = S[i]; t = T - s["start"]; D = max(.01, s["end"] - s["start"]); random.seed(n * 7919 + i)
        img = Image.new("RGB", (W, H), (0, 0, 0)); r = s["draw"](img, t, T, D)
        if isinstance(r, Image.Image): img = r.convert("RGB")
        k = clamp(t / D); k = .5 * k + .5 * ease(k)                                                 # eased, but never quite at rest
        pop = .05 * (1 - ease(t / .3)) if s["trans"] == "flash" else 0
        if GRAIN and not GRAIN_LIVE: img = ImageChops.add(img, _grain(i % 5, GRAIN), 1, -128)
        img = _camera(img, s["cam"], k, pop)
        if s["tag"]: location_tag(img, s["tag"], min(ease((t - .25) / .5), ease((D - t) / .3)))
        return grade(img, s["grade"], s["vig"])

    def frame(n):
        T = n / FPS; i = max([j for j, s in enumerate(S) if T >= s["start"]] or [0]); s = S[i]; t = T - s["start"]
        img = render(i, T, n); tr = s["trans"]
        if i > 0 and tr == "dissolve" and t < .5: img = Image.blend(render(i - 1, T, n), img, ease(t / .5))
        a = 0.0
        if i > 0 and tr == "black" and t < .2: a = 1 - t / .2
        if i + 1 < len(S) and S[i + 1]["trans"] == "black" and s["end"] - T < .2: a = max(a, 1 - (s["end"] - T) / .2)
        if T < .5: a = max(a, 1 - T / .5)
        if DUR - T < 1.2: a = max(a, 1 - (DUR - T) / 1.2)
        if a > 0: img = Image.blend(img, Image.new("RGB", (W, H), (0, 0, 0)), clamp(ease(a)))
        if i > 0 and tr == "flash" and t < .3: img = Image.blend(img, Image.new("RGB", (W, H), (255, 255, 255)), clamp((1 - t / .3) ** 1.6 * .92))
        if GRAIN and GRAIN_LIVE: img = ImageChops.add(img, _grain((n // 2) % 5, GRAIN), 1, -128)                   # held for two frames
        return img

    if sfkit is None or argv == "frame": return frame
    sfkit.run(frame, dur=DUR, fps=FPS, size=(W, H), cast=cast, argv=argv)


def cast_sheet(title, specs, extras=(), cols=None):
    """The character sheet: every spec as a chibi (front, and walking in profile) and as a bust (neutral, and speaking), with its name
    and its colours. extras: [(label, draw(img, cx, cy))] for props drawn 300 px wide around (cx, cy). Returns the image."""
    n = len(specs); cols = cols or (2 if n > 1 else 1); rows = (n + cols - 1) // cols; cw = 960; ch = 560
    er = (len(extras) + 5) // 6; im = Image.new("RGB", (cw * cols, 110 + rows * ch + er * 400), (30, 25, 22))
    text(im, 60, 58, title, 50, "old", "#e8dcc0", "lm"); text(im, cw * cols - 60, 62, "CHARACTER SHEET", 22, "serif", "#a89a80", "rm", 8)
    for i, sp in enumerate(specs):
        x0 = (i % cols) * cw; y0 = 110 + (i // cols) * ch; d = ImageDraw.Draw(im); d.rectangle([x0 + 12, y0 + 8, x0 + cw - 12, y0 + ch - 8], fill=(46, 38, 33), outline=(90, 76, 62), width=2)
        chibi(im, sp, x0 + 120, y0 + 425, h=300, T=1.0, tilt=0, bob=False, blink=False); chibi(im, sp, x0 + 300, y0 + 425, h=300, T=0.02, face=1, walk=True, tilt=0, bob=False, blink=False, expr="smile")
        for j, kw in enumerate((dict(T=1.0), dict(T=.12, face=1, talk=True, expr="worried"))):
            cell = im.crop((x0 + 410 + j * 268, y0 + 30, x0 + 410 + j * 268 + 260, y0 + 436)); bust(cell, sp, 130, 408, h=372, tilt=0, bob=False, blink=False, **kw); im.paste(cell, (x0 + 410 + j * 268, y0 + 30))
        d = ImageDraw.Draw(im); d.line([(x0 + 30, y0 + 446), (x0 + cw - 30, y0 + 446)], fill=(90, 76, 62), width=2)
        text(im, x0 + 34, y0 + 486, sp["name"], 34, "old", "#e8dcc0", "lm"); text(im, x0 + 34, y0 + 524, f"{sp['age']} · {sp['style']} hair · {sp['outfit']}" + (f" · {sp['moustache']} moustache" if sp["moustache"] else ""), 19, "serif-italic", "#a89a80", "lm")
        for j, key in enumerate(("skin", "hair", "top", "bottom", "shirt", "accent")):
            d.rectangle([x0 + cw - 76 - (5 - j) * 40, y0 + 470, x0 + cw - 76 - (5 - j) * 40 + 32, y0 + 502], fill=rgb(sp[key]), outline=OUT, width=2)
    for i, (label, fn) in enumerate(extras):
        cx = 160 + (i % 6) * 320; cy = 110 + rows * ch + (i // 6) * 400 + 180; fn(im, cx, cy); text(im, cx, cy + 190, label, 22, "serif", "#a89a80", "mm", 4)
    return im
