"""Things drawn only for this film, on top of the da2 engine: timing by line id (S, E, Wd), burned-in captions, plates of type, soft
warm backdrops for the diagrams, a pinboard with cards, arrows, ticks, crosses, stamps, and the film's small vocabulary: antibodies
(Y shapes), the Scout (a first responder), the Keeper of memory (a memory cell), friendly-looking germs and gut microbes, a shield.
The cells are simple characters, not drawings of real cells. The people are in cast.py."""
import json, os, re
from da2 import *
import sfkit
from sfkit import DUR, LINES

AMB, CREAM, REDC, GREEN, GREY, INKC = "#f2b04a", "#f3ead8", "#d8423a", "#7fc96a", (190, 182, 166), (38, 30, 24)
ROSE, TEAL, SKY = "#e8907a", "#58c4b6", "#8fc4e8"
PAPERC = "#e9dfc6"

# ------------------------------------------------------------------ time, by the ids in script.json
_script = json.load(open(os.path.join(sfkit.STORY, "film", "script.json"), encoding="utf-8"))
_L = [l for l in _script["lines"] if (l if isinstance(l, str) else l.get("text"))]
IDS = {l["id"]: i for i, l in enumerate(_L) if isinstance(l, dict) and l.get("id")}


def S(i): return line(IDS[i])                                   # the second line `i` starts
def E(i): return line_end(IDS[i])                               # ... and ends


def _say_words(i):
    """When each word of line i is spoken, worked out on the words as the voice says them ("say"), the way pyfilm does for "text"."""
    l = _L[IDS[i]]; s = l.get("say") or l["text"]; words = s.split(); weight = []
    for w in words: weight.append(len(re.sub(r"[^\w']", "", w)) + 1.5 + (4 if re.search(r"[.!?;:]$", w) else 2.5 if w.endswith(",") else 0))
    total = sum(weight) or 1; t = S(i) + .06; span = max(.1, E(i) - S(i) - .16); out = []
    for w, k in zip(words, weight):
        out.append((re.sub(r"[^\w'-]", "", w).lower(), t)); t += span * k / total
    return out


def Wd(i, w, nth=0):
    """The second a word of that line is spoken (as written in "say": "eleven", not "11.6")."""
    hits = [t for x, t in _say_words(i) if x == w.lower()]
    if nth >= len(hits): raise KeyError(f"line {i} never says {w!r}")
    return hits[nth]


def pop(T, t0, dur=.35): return ease((T - t0) / dur)            # 0 before t0, 1 soon after


# ------------------------------------------------------------------ plates of type
@static
def _plate(rows, bg, border, pad, align, radius):
    ws = [text_w(r[0], r[1], r[2], r[4]) for r in rows]; hs = [r[1] * 1.32 for r in rows]
    w = int(max(ws) + 2 * pad); h = int(sum(hs) + 2 * pad * .8); p = Pen((0, 0, w, h))
    if bg is not None: p.rbox((2, 2, w - 2, h - 2), radius, bg, 3 if border else 0, border or OUT)
    y = pad * .8
    for r, tw, th in zip(rows, ws, hs):
        x = w / 2 if align == "m" else pad
        p.text(x, y + th / 2, r[0], r[1], r[2], r[3], "mm" if align == "m" else "lm", r[4]); y += th
    return p.image()


def plate(img, x, y, rows, k=1.0, anchor="mm", bg=(14, 12, 13), border=(120, 108, 88), pad=24, align="m", rise=14, radius=10):
    """A dark box of type that fades up into place. rows: a string, or a list of strings or (text, size, style, colour[, track])."""
    if k <= 0.004: return
    if isinstance(rows, str): rows = [rows]
    R = tuple((r, 40, "sans-bold", CREAM, 0) if isinstance(r, str) else (tuple(r) + (0,))[:5] for r in rows)
    put(img, _plate(R, bg, border, pad, align, radius), x, y + (1 - ease(k)) * rise, anchor, alpha=clamp(k))


SM = lambda s, c=CREAM, tr=4, size=28: (s, size, "sans-bold", c, tr)       # a small tracked heading row for a plate
SF = lambda s, size=36, c=CREAM: (s, size, "serif-bold", c)                # a serif row
IT = lambda s, size=32, c=GREY: (s, size, "serif-italic", c)                  # an italic row
BG = lambda s, c=CREAM, size=130: (s, size, "old", c)                      # a big figure


def big(img, x, y, s, size, color=CREAM, k=1.0, style="old", scale=1.0, anchor="mm"):
    if k <= 0.004: return
    text(img, x + size * .035, y + size * .045, s, size, style, (0, 0, 0), anchor, alpha=.6 * k, scale=scale); text(img, x, y, s, size, style, color, anchor, alpha=k, scale=scale)


def _fin(im, blur, dim):
    if blur: im = blurred(im, blur)
    if dim != 1: im = im.point(lambda v: int(v * dim))
    return im


@static
def backdrop(c0="#2a1a2c", c1="#0a0608", glow_at=None, glow_c="#7a3a4a", glow_r=760, glow_k=.8):
    """A soft dark ground for a diagram: a vertical gradient and one glow."""
    im = vgrad([(0, c0), (1, c1)]).copy()
    if glow_at: glow(im, glow_at[0], glow_at[1], glow_r, glow_c, glow_k)
    return im


# ------------------------------------------------------------------ the evidence board
@static
def corkboard(dim=1.0, blur=0):
    p = Pen((0, 0, W, H)); c = "#8a6238"; p.rect((0, 0, W, H), c, 0); R = random.Random(4)
    for _ in range(1400):
        x, y, r = R.random() * W, R.random() * H, 2 + R.random() * 5; p.ell((x - r, y - r, x + r, y + r), shade(c, .8 + R.random() * .35), 0)
    f = "#3a2616"
    for box in ((0, 0, W, 34), (0, H - 34, W, H), (0, 0, 34, H), (W - 34, 0, W, H)): p.rect(box, f, 3)
    im = Image.new("RGB", (W, H)); sp = p.image(); im.paste(sp, (0, 0), sp); im = ImageChops.multiply(im, Image.new("RGB", im.size, (170, 160, 165))); glow(im, 760, 420, 1100, "#ffcf8a", .4)
    return _fin(im, blur, dim)


@static
def note(head, lines, w=460, color="#efe6cf", head_color="#7a2a22", size=30, pinned=True, foot="", foot_color=(60, 96, 50), head_size=34):
    """A paper card for the board: a heading (a date, a name), lines of serif (wrapped), an optional foot line, a pin."""
    rows = []
    for l in lines: rows += wrap(l, size, "serif-bold", w - 56)
    frows = wrap(foot, size * .86, "sans-bold", w - 56) if foot else []
    hh = head_size * 1.5 + 14 if head else 0
    h = int(58 + hh + len(rows) * size * 1.28 + (len(frows) * size * 1.14 + 16 if frows else 0)); p = Pen((0, 0, w, h + 16))
    p.rect((3, 16, w - 3, h + 13), color, 3); y = 44
    if head: p.text(28, y + head_size * .5, head, head_size, "sans-bold", head_color, "lm", 1); p.line([(28, y + head_size * 1.3), (w - 28, y + head_size * 1.3)], shade(color, .7), 2); y += hh
    for r in rows: p.text(28, y + size * .5, r, size, "serif-bold", INKC, "lm"); y += size * 1.28
    if frows:
        y += 10
        for r in frows: p.text(28, y + size * .4, r, size * .86, "sans-bold", foot_color, "lm"); y += size * 1.14
    if pinned: p.ell((w / 2 - 13, 3, w / 2 + 13, 29), RED, 3); p.ell((w / 2 - 7, 8, w / 2 - 1, 14), lite(RED, 1.6), 0)
    return p.image()


def pinned(img, sprite, x, y, rot, k=1.0):
    """A note that arrives on the board: fades in and settles."""
    if k <= .004: return
    place(img, sprite, x, y - (1 - ease(k)) * 18, rot, shadow=10, alpha=clamp(k))


def string(img, a, b, k=1.0, color="#b3262e", sag=40):
    if k <= 0.01: return
    n = 18; pts = []
    for i in range(int(n * clamp(k)) + 1):
        f = i / n; pts.append((a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f + math.sin(f * math.pi) * sag))
    if len(pts) < 2: return
    xs = [q[0] for q in pts]; ys = [q[1] for q in pts]
    with Pen((min(xs) - 10, min(ys) - 10, max(xs) + 10, max(ys) + 10)).on(img) as p:
        p.line(pts, (40, 12, 12), 7); p.line(pts, color, 4)


def arrow(img, a, b, color=CREAM, k=1.0, w=6, head=20):
    """A straight arrow from a towards b, drawn as far as k."""
    if k <= 0.01: return
    k = clamp(k); e = (a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k); ang = math.atan2(b[1] - a[1], b[0] - a[0])
    with Pen((min(a[0], e[0]) - 40, min(a[1], e[1]) - 40, max(a[0], e[0]) + 40, max(a[1], e[1]) + 40)).on(img) as p:
        p.line([a, e], OUT, w + 5); p.line([a, e], color, w)
        p.poly([(e[0] + math.cos(ang) * head, e[1] + math.sin(ang) * head), (e[0] + math.cos(ang + 2.4) * head, e[1] + math.sin(ang + 2.4) * head), (e[0] + math.cos(ang - 2.4) * head, e[1] + math.sin(ang - 2.4) * head)], color, 3)


def along(a, b, f): return (a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f)


# ------------------------------------------------------------------ captions of the narration (drawn after the camera)
def _chunks(s, width=46):
    words = s.split(); n = max(1, -(-len(s) // width)); out = []
    for k in range(n, 0, -1):
        if k == 1: out.append(" ".join(words)); break
        target = len(" ".join(words)) / k; best = None
        for i in range(1, len(words)):
            L = len(" ".join(words[:i])); cost = abs(L - target) - (target * .28 if words[i - 1][-1] in ",;:.?!" else 0)
            if best is None or cost < best[0]: best = (cost, i)
        out.append(" ".join(words[:best[1]])); words = words[best[1]:]
    return out


def _cues():
    cues = []
    for l in LINES:
        ch = _chunks(l["text"]); tot = sum(len(c) + 2 for c in ch); t = l["start"]
        for c in ch:
            d = l["seconds"] * (len(c) + 2) / tot; cues.append((t, t + d, c)); t += d
        cues[-1] = (cues[-1][0], l["end"] + .3, cues[-1][2])
    return cues


CUES = _cues()


@static
def _cap_sprite(s):
    size = 44; f = font(size, "sans-bold"); tw = int(f.getlength(s)); im = Image.new("RGBA", (tw + 72, 84), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 4, tw + 71, 80], 12, fill=(8, 7, 9, 184))
    d.text((36, 42), s, font=f, fill=(255, 255, 255, 255), anchor="lm", stroke_width=3, stroke_fill=(0, 0, 0, 255))
    return im


def overlay(img, T):
    for a, b, s in CUES:
        if a <= T < b:
            sp = _cap_sprite(s); img.paste(sp, (int(W / 2 - sp.width / 2), 968), sp); break
    return img


def stamp(img, x, y, s, T, t0, size=70, color=RED, rot=-10):
    """A rubber stamp that lands at t0 with a small scale-pop."""
    t = T - t0
    if t < 0: return
    sc = 1 + 1.2 * (1 - ease(t / .16)); sp = stamp_mark(s, color, size).rotate(rot, resample=Image.BICUBIC, expand=True)
    if sc > 1.01: sp = sp.resize((int(sp.width * sc), int(sp.height * sc)), Image.BICUBIC)
    put(img, sp, x, y, "mm", alpha=clamp(t / .1))


def tick(img, x, y, r=34, k=1.0, color=GREEN, w=11):
    if k <= 0.01: return
    r = r * (1.6 - .6 * ease(k)); pts = [(x - r, y), (x - r * .3, y + r * .7), (x + r, y - r * .8)]
    with Pen((x - r - 16, y - r - 16, x + r + 16, y + r + 16)).on(img) as p: p.line(pts, OUT, w + 6); p.line(pts, color, w)


def cross(img, x, y, r=34, k=1.0, w=11, color=REDC):
    if k <= 0.01: return
    r = r * (1.6 - .6 * ease(k))
    with Pen((x - r - 14, y - r - 14, x + r + 14, y + r + 14)).on(img) as p:
        for q in ([(x - r, y - r), (x + r, y + r)], [(x + r, y - r), (x - r, y + r)]): p.line(q, OUT, w + 6); p.line(q, color, w)


# ------------------------------------------------------------------ this film's vocabulary
GOLD, OWN, SCOUTC, KEEPC, GERMC, MILK = "#f2c14a", "#58c4b6", "#f29a4a", "#5a8fd6", "#b48ad8", "#fbf3dc"


def antibody(p, x, y, s=1.0, color=GOLD, deg=0.0):
    """One antibody: a small Y, its foot at (x, y) pointing down when deg=0, about 60 tall at s=1."""
    a = math.radians(deg); c, sn = math.cos(a), math.sin(a)
    R = lambda dx, dy: (x + (dx * c - dy * sn) * s, y + (dx * sn + dy * c) * s)
    for pts in ([R(0, 0), R(0, -30)], [R(0, -30), R(-20, -58)], [R(0, -30), R(20, -58)]): p.line(pts, OUT, 15 * s)
    for pts in ([R(0, 0), R(0, -30)], [R(0, -30), R(-20, -58)], [R(0, -30), R(20, -58)]): p.line(pts, color, 8 * s)


@static
def antibody_sp(color=GOLD, s=1.0, deg=0):
    d = int(150 * s); p = Pen((0, 0, d, d)); antibody(p, d / 2, d / 2 + 30 * s, s, color); im = p.image()
    return im.rotate(deg, resample=Image.BICUBIC) if deg else im


def _face(p, x, y, r, T, expr="smile", look=0.0, seed=0.0, cheeks=None):
    blink = ((T + seed) % 3.9) < .09
    for d in (-1, 1):
        ex = x + d * r * .34 + look * r * .1; ey = y - r * .12
        if blink or expr == "sleep": p.line([(ex - r * .12, ey), (ex + r * .12, ey)], OUT, max(3, r * .06))
        else: p.ell((ex - r * .12, ey - r * .15, ex + r * .12, ey + r * .15), OUT, 0); p.ell((ex - r * .02, ey - r * .11, ex + r * .07, ey - r * .02), "#ffffff", 0)
        if cheeks: p.ell((x + d * r * .58 - r * .11, y + r * .1, x + d * r * .58 + r * .11, y + r * .24), cheeks, 0)
    w = max(3, r * .06)
    if expr == "smile": p.arc((x - r * .24, y - r * .02, x + r * .24, y + r * .36), 20, 160, OUT, w)
    elif expr == "o": p.ell((x - r * .09, y + r * .14, x + r * .09, y + r * .34), OUT, 0)
    elif expr == "think": p.line([(x - r * .16, y + r * .26), (x + r * .16, y + r * .22)], OUT, w)
    else: p.line([(x - r * .16, y + r * .24), (x + r * .16, y + r * .24)], OUT, w)


def scout(img, x, y, r=90, T=0.0, expr="smile", look=0.0, k=1.0, arms=True, seed=0.0):
    """The Scout: a first responder (the innate team). A soft orange blob with little arms and a headband, centred on (x, y)."""
    if k <= .01: return
    y = y + r * .05 * math.sin(T * 2.4 + seed); p = Pen((x - r * 1.7, y - r * 1.5, x + r * 1.7, y + r * 1.5)); b = (x - r * 1.06, y - r * .96, x + r * 1.06, y + r * .96); ow = max(4, r * .055)
    if arms:
        for d in (-1, 1):
            a = [(x + d * r * .9, y + r * .15), (x + d * r * 1.34, y - r * .05 + r * .12 * math.sin(T * 3 + d + seed))]; p.limb(a, SCOUTC, r * .22, max(2.5, r * .04))
    p.ell(b, SCOUTC, ow); p.chord(b, -62, 62, shade(SCOUTC, .8)); p.ell((b[0] - r * .06, b[1] + r * .05, b[2] - r * .12, b[3] - r * .05), SCOUTC, 0); p.ell(b, None, ow)
    p.line([(x - r * .88, y - r * .52), (x + r * .88, y - r * .52)], OUT, r * .2); p.line([(x - r * .86, y - r * .52), (x + r * .86, y - r * .52)], "#f3ead8", r * .11)
    _face(p, x, y + r * .05, r, T, expr, look, seed, mix(SCOUTC, "#e2574c", .5))
    put(img, p.image(), x - r * 1.7, y - r * 1.5, "lt", alpha=clamp(k))


def keeper(img, x, y, r=90, T=0.0, expr="smile", look=0.0, k=1.0, book=True, color=KEEPC, seed=1.3):
    """The Keeper of memory: a memory cell (the learning team). A round blue cell with a small notebook, centred on (x, y)."""
    if k <= .01: return
    y = y + r * .05 * math.sin(T * 2.1 + seed); p = Pen((x - r * 1.7, y - r * 1.5, x + r * 1.7, y + r * 1.6)); b = (x - r, y - r, x + r, y + r)
    p.ell(b, color, max(4, r * .055)); p.chord(b, -62, 62, shade(color, .8)); p.ell((x - r * .93 - r * .06, y - r * .95, x + r * .93 - r * .06, y + r * .95), color, 0); p.ell(b, None, max(4, r * .055))
    p.arc((x - r * .78, y - r * .8, x + r * .2, y + r * .2), 190, 250, lite(color, 1.3), r * .07)
    _face(p, x, y, r, T, expr, look, seed, mix(color, "#e2574c", .4))
    if book:
        bx, by = x + r * .78, y + r * .62; w = r * .34
        p.rbox((bx - w, by - w * 1.15, bx + w, by + w * 1.15), 4, "#f3ead8", max(3, r * .045)); p.rect((bx - w, by - w * 1.15, bx - w * .6, by + w * 1.15), "#c8553c", max(2, r * .035))
        for i in range(3): p.line([(bx - w * .3, by - w * .6 + i * w * .55), (bx + w * .65, by - w * .6 + i * w * .55)], (120, 108, 88), max(2, r * .03))
    put(img, p.image(), x - r * 1.7, y - r * 1.5, "lt", alpha=clamp(k))


def germ(img, x, y, r=50, T=0.0, color=GERMC, kind=0, k=1.0, expr="o", seed=0.0, spin=True):
    """A germ as a small silly character (never frightening): kind 0 a knobbly virus, 1 a capsule, 2 a fuzzy ball. Centred on (x, y)."""
    if k <= .01: return
    y = y + r * .08 * math.sin(T * 2.7 + seed); p = Pen((x - r * 1.7, y - r * 1.7, x + r * 1.7, y + r * 1.7)); ow = max(3, r * .07); a0 = (T * .35 + seed) if spin else seed
    if kind == 0:
        for i in range(8):
            a = a0 + i * 6.283 / 8; q = (x + math.cos(a) * r * 1.28, y + math.sin(a) * r * 1.28)
            p.line([(x + math.cos(a) * r * .8, y + math.sin(a) * r * .8), q], OUT, r * .24); p.line([(x + math.cos(a) * r * .8, y + math.sin(a) * r * .8), q], shade(color, .8), r * .1); p.ell((q[0] - r * .15, q[1] - r * .15, q[0] + r * .15, q[1] + r * .15), lite(color, 1.15), ow * .8)
        p.ell((x - r, y - r, x + r, y + r), color, ow)
    elif kind == 1:
        p.rbox((x - r * 1.3, y - r * .72, x + r * 1.3, y + r * .72), r * .7, color, ow)
    else:
        for i in range(16):
            a = a0 + i * 6.283 / 16; p.line([(x + math.cos(a) * r * .8, y + math.sin(a) * r * .8), (x + math.cos(a) * r * 1.22, y + math.sin(a) * r * 1.22)], shade(color, .7), r * .12)
        p.ell((x - r, y - r, x + r, y + r), color, ow)
    _face(p, x, y, r * .95, T, expr, 0, seed + 2)
    put(img, p.image(), x - r * 1.7, y - r * 1.7, "lt", alpha=clamp(k))


def shield(p, x, y, s=1.0, color=GOLD, w=6, fill_k=1.0, dash=False):
    """A shield outline centred on (x, y), about 200 wide and 240 tall at s=1. fill_k: how solid it is (it fades as the borrowed shield fades)."""
    pts = [(x - 100 * s, y - 110 * s), (x, y - 130 * s), (x + 100 * s, y - 110 * s), (x + 96 * s, y + 10 * s), (x + 60 * s, y + 84 * s), (x, y + 124 * s), (x - 60 * s, y + 84 * s), (x - 96 * s, y + 10 * s)]
    c = rgb(color); p.poly(pts, c + (int(70 * fill_k),), 0); p.line(pts + pts[:1], OUT, (w + 5) * s); p.line(pts + pts[:1], c + (int(60 + 195 * fill_k),), w * s)


def soft(c0="#3a2a22", c1="#120c0c", glow_at=(960, 500), glow_c="#a86a3a", glow_r=820, glow_k=.8):
    """This film's diagram ground: warm and soft, never black."""
    return backdrop(c0, c1, glow_at, glow_c, glow_r, glow_k)
