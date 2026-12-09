"""The diagrams of this film: clouds of dots, the two tables (one column per company), bell curves and their overlap, a dartboard,
the soda can and its shadow, a cloud of points turning in space, a scatter of distances before and after a random projection
(computed here, see jl_demo), a dial, pendulums and the pattern of where they have been, a grid of market pairs with no values in it
(the paper's tables are in figures that could not be read), and the map. What they mean and where they break down is in ../research.md."""
import math, random
import numpy as np
import da2
from da2 import *
from kit import *
from cast import *

BLUE, CORAL, VIO, GOLD = "#8fc4e8", "#e8806a", "#b79ae8", "#f0c860"
SHARED = "#fff2c0"


def paste(img, sp, x=0, y=0): img.paste(sp, (int(x), int(y)), sp)


@static
def ground(kind="ink", dim=1.0):
    """A soft dark ground for a diagram or a number."""
    c0, c1, gc = {"ink": ("#1a1a1e", "#050506", "#4a4a52"), "teal": ("#10262a", "#04090a", "#2a6a62"), "amber": ("#2a2012", "#080603", "#8a6a22"), "violet": ("#201a30", "#06050a", "#5a4a8a"),
                  "cold": ("#141c2a", "#05070b", "#2a4a6a"), "stress": ("#2c1616", "#0a0506", "#8a3a2a"), "night": ("#101626", "#04050a", "#2a3a6a")}[kind]
    return da2._finish(backdrop(c0, c1, glow_at=(960, 500), glow_c=gc, glow_r=880, glow_k=.7), 0, dim)


@static
def study(blur=0, dim=1.0, dark=.55):
    """Mira's study, past midnight."""
    return room(wall="#566a78", pattern="stripes", floor="#4a3a30", rug="#3a4a66", window=("night", 1420), props=[("bookshelf", 330), ("desk", 900, {"s": 1.25}), ("lamp", 1130), ("clock", 640, {"y": 330}), ("armchair", 1640)],
                dark=dark, blur=blur, dim=dim)


# ------------------------------------------------------------------ clouds of dots
@static
def cloud_pts(seed, n=90, sx=1.0, sy=1.0, rho=0.0):
    R = random.Random(seed); out = []
    for i in range(n):
        a, b = R.gauss(0, 1), R.gauss(0, 1); out.append((a * sx, (rho * a + math.sqrt(1 - rho * rho) * b) * sy))
    return tuple(out)


def dots(img, pts, cx, cy, color, r=7, k=1.0, s=1.0, T=None, w=2.5):
    """A cloud of dots about (cx, cy); k: how many have arrived; T makes them drift a little."""
    n = len(pts) if k >= 1 else int(len(pts) * clamp(k))
    if n <= 0: return
    Q = [(cx + x * s + (2.2 * math.sin(T * 1.3 + i * 1.7) if T is not None else 0), cy + y * s + (2.2 * math.cos(T * 1.1 + i * 2.3) if T is not None else 0)) for i, (x, y) in enumerate(pts[:n])]
    xs = [q[0] for q in Q]; ys = [q[1] for q in Q]
    with Pen((min(xs) - r - 4, min(ys) - r - 4, max(xs) + r + 4, max(ys) + r + 4)).on(img) as p:
        for x, y in Q: p.ell((x - r, y - r, x + r, y + r), color, w)


def cross(img, x, y, color=CREAM, s=22, k=1.0):
    if k <= .01: return
    s *= ease(k)
    with Pen((x - s - 8, y - s - 8, x + s + 8, y + s + 8)).on(img) as p:
        p.line([(x - s, y), (x + s, y)], OUT, 11); p.line([(x, y - s), (x, y + s)], OUT, 11); p.line([(x - s, y), (x + s, y)], color, 5); p.line([(x, y - s), (x, y + s)], color, 5)


def ring(img, x, y, r, color, k=1.0, w=4, fill=None):
    if k <= .01: return
    with Pen((x - r - 8, y - r - 8, x + r + 8, y + r + 8)).on(img) as p:
        if fill: p.ell((x - r, y - r, x + r, y + r), fill, 0)
        p.arc((x - r, y - r, x + r, y + r), -90, -90 + 360 * clamp(k), color, w)


# ------------------------------------------------------------------ the two tables
@static
def ledger(cols=10, rows=9, cw=34, rh=26, color=BLUE, head="", paper="#efe6cf", hot=(), hot_color=GOLD, faded=(), hues=False, blend=0, seed=1):
    """A table on paper: one column per company, one row per day. hot: columns picked out; faded: columns greyed away;
    hues: every column's head in its own colour; blend: n > 0 fills each column with a random mix of n hues (a blended column)."""
    w = cols * cw + 24; h = rows * rh + 64; p = Pen((0, 0, w, h)); p.rect((2, 2, w - 2, h - 2), paper, 3); R = random.Random(seed)
    hue = lambda i, n: tuple(int(v) for v in mix(mix("#58c4b6", "#e8806a", (i * 7 % n) / max(1, n - 1)), "#f0c860", .5 * abs(math.sin(i * 1.9))))
    for c in range(cols):
        x0 = 12 + c * cw; hc = hot_color if c in hot else (hue(c, cols) if hues else color)
        if c in faded: hc = (206, 198, 180)
        p.rect((x0, 12, x0 + cw, 46), hc, 0)
        if c in hot: p.rect((x0, 46, x0 + cw, h - 12), mix(paper, hot_color, .45), 0)
        for r in range(rows):
            y = 52 + r * rh + rh / 2
            if blend: p.rect((x0 + 3, y - rh / 2 + 2, x0 + cw - 3, y + rh / 2 - 2), hue(R.randrange(blend), blend), 0)
            else:
                ln = (.3 + .7 * R.random()) * (cw - 14)
                p.line([(x0 + 7, y), (x0 + 7 + ln, y)], (200, 190, 170) if c in faded else (96, 84, 72), 3)
    for c in range(cols + 1): p.line([(12 + c * cw, 12), (12 + c * cw, h - 12)], (120, 108, 90), 1.5)
    p.line([(12, 46), (w - 12, 46)], OUT, 2.5); p.rect((12, 12, w - 12, h - 12), None, 2.5)
    if head: p.text(w / 2, 29, head, 19, "sans-bold", INKC, "mm", 2)
    return p.image()


A_COLS, B_COLS = 10, 24                                                      # how many columns the two tables are DRAWN with (not counts from the paper)


def table_a(**kw): return ledger(A_COLS, color=BLUE, seed=3, **kw)
def table_b(**kw): return ledger(B_COLS, color=CORAL, seed=5, **kw)


# ------------------------------------------------------------------ bell curves and their overlap
def bells(img, box, m1, s1, m2, s2, c1=BLUE, c2=CORAL, k=1.0, span=7.0, top=None, base=True):
    """Two bell curves in the box, the part they share lit. m, s: centre and spread in the curve's own units (the box is 2 * span wide)."""
    x0, y0, x1, y1 = box; xs = np.linspace(-span, span, 150); f = lambda m, s: np.exp(-.5 * ((xs - m) / s) ** 2) / s
    a, b = f(m1, s1), f(m2, s2); top = top or max(a.max(), b.max()) * 1.05; X = lambda v: x0 + (v + span) / (2 * span) * (x1 - x0); Y = lambda v: y1 - min(v, top) / top * (y1 - y0) * ease(k)
    P1 = [(X(x), Y(v)) for x, v in zip(xs, a)]; P2 = [(X(x), Y(v)) for x, v in zip(xs, b)]; PM = [(X(x), Y(v)) for x, v in zip(xs, np.minimum(a, b))]
    with Pen((x0 - 10, y0 - 10, x1 + 10, y1 + 12)).on(img) as p:
        p.poly([(x0, y1)] + P1 + [(x1, y1)], tuple(rgb(c1)) + (120,), 0); p.poly([(x0, y1)] + P2 + [(x1, y1)], tuple(rgb(c2)) + (120,), 0)
        p.poly([(x0, y1)] + PM + [(x1, y1)], SHARED, 0)
        p.line(P1, OUT, 9); p.line(P2, OUT, 9); p.line(P1, c1, 5); p.line(P2, c2, 5)
        if base: p.line([(x0, y1), (x1, y1)], GREY, 3)


# ------------------------------------------------------------------ darts
@static
def dartboard(r=300):
    p = Pen((0, 0, 2 * r + 20, 2 * r + 20)); c = r + 10
    p.ell((c - r, c - r, c + r, c + r), "#2a2420", 5)
    for i, f in enumerate((.9, .72, .54, .36, .18)): p.ell((c - r * f, c - r * f, c + r * f, c + r * f), ("#d8cba8", "#3a332c")[i % 2], 3)
    for a in range(0, 360, 30): p.line([(c + math.cos(math.radians(a)) * r * .18, c + math.sin(math.radians(a)) * r * .18), (c + math.cos(math.radians(a)) * r * .9, c + math.sin(math.radians(a)) * r * .9)], (20, 16, 14), 2)
    p.ell((c - r * .07, c - r * .07, c + r * .07, c + r * .07), "#b3262e", 3)
    return p.image()


def _marks(seed, n, spread, off=(0, 0)):
    out = []
    for x, y in cloud_pts(seed, n * 3, spread, spread):
        x += off[0]; y += off[1]
        if x * x + y * y < .78 and len(out) < n: out.append((x, y))
    return out


BEGINNER = _marks(21, 16, .42); EXPERT = _marks(22, 16, .085, (.05, -.04))


def marks(img, pts, cx, cy, r, color, k=1.0, size=11):
    """Dart marks: small crosses, the first k of them."""
    n = int(len(pts) * clamp(k) + .001)
    if n <= 0: return
    with Pen((cx - r - 20, cy - r - 20, cx + r + 20, cy + r + 20)).on(img) as p:
        for x, y in pts[:n]:
            X, Y = cx + x * r, cy + y * r
            for w, c in ((9, OUT), (5, color)): p.line([(X - size, Y - size), (X + size, Y + size)], c, w); p.line([(X - size, Y + size), (X + size, Y - size)], c, w)


# ------------------------------------------------------------------ the can and its shadow
@static
def lamp_room(dim=1.0):
    """A dark room with a pale back wall to throw a shadow on, and a table."""
    p = Pen((0, 0, W, H)); p.rect((0, 0, W, H), "#15121a", 0)
    p.rect((560, 120, 1800, 800), "#cdbf9a", 5); p.rect((560, 120, 1800, 800), None, 5)
    p.poly([(0, 1080), (0, 860), (1920, 860), (1920, 1080)], "#2a2018", 0); p.rect((380, 820, 1540, 862), "#6b4524", 4); p.rect((380, 862, 1540, 884), shade("#6b4524", .7), 3)
    im = Image.new("RGB", (W, H)); sp = p.image(); im.paste(sp, (0, 0), sp)
    return da2._finish(im, 0, dim)


def can(img, x, y, s=1.0):
    """A plain drinks can standing on (x, y): no brand, no words."""
    w, h = 92 * s, 190 * s
    with Pen((x - w / 2 - 8, y - h - 26 * s, x + w / 2 + 8, y + 20 * s)).on(img) as p:
        p.ell((x - w / 2, y - 16 * s, x + w / 2, y + 12 * s), "#b8c0c8", 4)
        p.rect((x - w / 2, y - h, x + w / 2, y), "#d04a3a", 0); p.rect((x + w * .16, y - h, x + w / 2, y), shade("#d04a3a", .72), 0)
        p.rect((x - w / 2, y - h * .62, x + w / 2, y - h * .42), "#f3ead8", 0); p.rect((x + w * .16, y - h * .62, x + w / 2, y - h * .42), shade("#f3ead8", .78), 0)
        p.line([(x - w / 2, y - h), (x - w / 2, y)], OUT, 4); p.line([(x + w / 2, y - h), (x + w / 2, y)], OUT, 4); p.arc((x - w / 2, y - 16 * s, x + w / 2, y + 12 * s), 0, 180, OUT, 4)
        p.ell((x - w / 2, y - h - 14 * s, x + w / 2, y - h + 14 * s), "#c8d0d8", 4); p.ell((x - w * .2, y - h - 5 * s, x + w * .12, y - h + 5 * s), "#7a828a", 2)


def can_shadow(img, lx, ly, cx, cy, s=1.0, depth=1.9, k=1.0, wall=(560, 120, 1800, 800)):
    """The can's shadow on the back wall, thrown by a lamp at (lx, ly): bigger, and pushed away from the lamp. Flat grey: a shadow has no inside."""
    if k <= .01: return None
    w, h = 92 * s, 190 * s; P = lambda x, y: (lx + (x - lx) * depth, ly + (y - ly) * depth - 150)
    a = P(cx - w / 2, cy - h); b = P(cx + w / 2, cy - h); c = P(cx + w / 2, cy); d = P(cx - w / 2, cy)
    x0, y0, x1, y1 = wall; lay = Image.new("L", (x1 - x0, y1 - y0), 0); dr = ImageDraw.Draw(lay); q = lambda pt: (pt[0] - x0, pt[1] - y0)
    dr.polygon([q(a), q(b), q(c), q(d)], fill=int(150 * clamp(k))); ew = (b[0] - a[0]); eh = ew * .16
    dr.ellipse([q(a)[0], q(a)[1] - eh, q(b)[0], q(b)[1] + eh], fill=int(150 * clamp(k))); dr.ellipse([q(d)[0], q(d)[1] - eh, q(c)[0], q(c)[1] + eh], fill=int(150 * clamp(k)))
    lay = lay.filter(ImageFilter.GaussianBlur(5)); img.paste((40, 34, 44), (x0, y0), lay)
    return ((a[0] + b[0]) / 2, (a[1] + d[1]) / 2, ew, d[1] - a[1])


# ------------------------------------------------------------------ points in space
SPACE = [(math.cos(i * 2.4) * (.3 + .7 * rnd(i, "r")), rnd(i, "y") * 2 - 1, math.sin(i * 2.4) * (.3 + .7 * rnd(i, "r"))) for i in range(26)]
PAIRS = [(0, 7), (3, 12), (5, 19), (9, 22), (14, 2)]


def space(img, T, cx=960, cy=470, s=300, floor=None, drop=0.0, color=GOLD, pairs=PAIRS, k=1.0, turn=.35):
    """A cloud of points turning in space, some pairs joined. floor: the y of a plane under it; drop (0 to 1) lets each point's shadow fall on it."""
    a = T * turn; ca, sa = math.cos(a), math.sin(a); V = []
    for x, y, z in SPACE:
        X = x * ca + z * sa; Z = -x * sa + z * ca; d = 1 / (1 + Z * .22); V.append((cx + X * s * d, cy + y * s * .62 * d - Z * 30, Z, cx + X * s * d * 1.02, (floor or 0) - Z * 62))
    n = int(len(V) * clamp(k) + .001)
    with Pen((cx - s * 1.5, cy - s, cx + s * 1.5, (floor or cy) + 130)).on(img) as p:
        if floor:
            p.poly([(cx - s * 1.35, floor + 80), (cx - s * 1.05, floor - 80), (cx + s * 1.05, floor - 80), (cx + s * 1.35, floor + 80)], (40, 44, 56), 3, (120, 126, 140))
            if drop > 0:
                for i, j in pairs:
                    if i < n and j < n: p.line([V[i][3:5], V[j][3:5]], mix((40, 44, 56), CREAM, clamp(drop * 2 - 1)), 3)
                for i, v in enumerate(V[:n]):
                    kk = clamp(drop * 1.6 - rnd(i, "d") * .6)
                    if kk > 0:
                        yy = lerp(v[1], v[4], ease(kk)); p.line([(v[0], v[1]), (v[3], yy)], (90, 96, 110), 1.5); r = 7; p.ell((v[3] - r, yy - r * .6, v[3] + r, yy + r * .6), mix((40, 44, 56), "#f3ead8", .8), 2)
        for i, j in pairs:
            if i < n and j < n: p.line([V[i][:2], V[j][:2]], CREAM, 3)
        for i in sorted(range(n), key=lambda i: -V[i][2]):
            v = V[i]; r = 12 * (1 - v[2] * .2); p.ell((v[0] - r, v[1] - r, v[0] + r, v[1] + r), color if v[2] < .2 else shade(color, .8), 3)


@static
def jl_demo():
    """A real random projection, computed once for the scatter chart: 28 points in 600 dimensions, multiplied by a random normal matrix
    down to 60 (the kind of map Lemma 1 of the paper describes). Returns, for every pair, (distance before, distance after), scaled to 0..1.
    A demonstration made for this film, not a figure from the paper; no number from it is shown."""
    R = np.random.default_rng(11); n, d, k = 28, 600, 60
    X = R.normal(size=(n, d)) * R.uniform(.25, 1.6, size=(n, 1)); Y = X @ (R.normal(size=(d, k)) / math.sqrt(k)); out = []
    for i in range(n):
        for j in range(i + 1, n): out.append((float(np.linalg.norm(X[i] - X[j])), float(np.linalg.norm(Y[i] - Y[j]))))
    m = max(max(a, b) for a, b in out) * 1.05
    return tuple((a / m, b / m) for a, b in out)


def scatter(img, box, k=1.0, color=GOLD):
    """Distance before (across) against distance after (up) for every pair of jl_demo: the dots hug the line of no change."""
    x0, y0, x1, y1 = box; D = jl_demo(); n = int(len(D) * clamp(k))
    with Pen((x0 - 12, y0 - 12, x1 + 12, y1 + 12)).on(img) as p:
        p.rect(box, (20, 22, 28), 3, GREY); p.line([(x0, y1), (x1, y0)], (150, 160, 176), 3)
        for a, b in D[:n]: X, Y = x0 + a * (x1 - x0), y1 - b * (y1 - y0); p.ell((X - 6, Y - 6, X + 6, Y + 6), color, 2)


# ------------------------------------------------------------------ a dial: one number
def dial(img, cx, cy, r, v, k=1.0):
    """A half-round dial; v from 0 (left: alike) to 1 (right: different)."""
    if k <= .01: return
    with Pen((cx - r - 20, cy - r - 20, cx + r + 20, cy + 40)).on(img) as p:
        p.chord((cx - r, cy - r, cx + r, cy + r), 180, 360, (26, 28, 34), 5, GREY)
        for i in range(11):
            a = math.pi * (1 - i / 10); p.line([(cx + math.cos(a) * r * .82, cy - math.sin(a) * r * .82), (cx + math.cos(a) * r * .94, cy - math.sin(a) * r * .94)], mix(TEAL, CORAL, i / 10), 7)
        a = math.pi * (1 - clamp(v)); p.line([(cx, cy), (cx + math.cos(a) * r * .74, cy - math.sin(a) * r * .74)], OUT, 13); p.line([(cx, cy), (cx + math.cos(a) * r * .74, cy - math.sin(a) * r * .74)], CREAM, 7)
        p.ell((cx - 20, cy - 20, cx + 20, cy + 20), CREAM, 4)


# ------------------------------------------------------------------ pendulums and where they have been
def big_pendulum(img, x, y, L, ang, color, s=1.8):
    return pendulum(img, x, y, L, ang, s, color)


def visited(img, cx, y, w, h, color, k=1.0, n=13):
    """Where a pendulum has been: how often it was at each place across its swing (most often near the two ends, where it slows)."""
    if k <= .01: return
    with Pen((cx - w / 2 - 8, y - h - 8, cx + w / 2 + 8, y + 8)).on(img) as p:
        bw = w / n
        for i in range(n):
            a, b = -1 + 2 * i / n, -1 + 2 * (i + 1) / n; f = (math.asin(b) - math.asin(a)) / math.pi; hh = h * min(1, f / .2) * ease(clamp(k * 1.3 - .3 * rnd(i, "v")))
            p.rect((cx - w / 2 + i * bw + 2, y - hh, cx - w / 2 + (i + 1) * bw - 2, y), color, 3)
        p.line([(cx - w / 2 - 4, y), (cx + w / 2 + 4, y)], GREY, 3)


# ------------------------------------------------------------------ a grid of pairs of markets (no values: the paper's tables could not be read)
CODES = ("AUS", "GBR", "HKG", "IND", "SGP", "· · ·")


@static
def _grid(cell, title, sub, labels=True):
    n = 6; w = cell * (n + 1) + 24; h = cell * (n + 1) + 24 + (86 if title else 0); p = Pen((0, 0, w, h)); oy = 86 if title else 0
    p.rbox((2, 2, w - 2, h - 2), 12, (16, 16, 20), 3, (120, 108, 88))
    if title: p.text(w / 2, 34, title, 30, "sans-bold", CREAM, "mm", 4)
    if sub: p.text(w / 2, 68, sub, 22, "serif-italic", GREY, "mm")
    for i in range(n):
        if labels: p.text(12 + cell * (i + 1.5), oy + 12 + cell * .5, CODES[i], cell * .3, "sans-bold", GREY, "mm"); p.text(12 + cell * .5, oy + 12 + cell * (i + 1.5), CODES[i], cell * .3, "sans-bold", GREY, "mm")
        for j in range(n):
            x, y = 12 + cell * (j + 1), oy + 12 + cell * (i + 1)
            p.rbox((x + 4, y + 4, x + cell - 4, y + cell - 4), 6, (30, 30, 36) if i == j else (52, 54, 62), 0)
    return p.image()


def grid6(img, x, y, cell=74, title="", sub="", hi=None, k=1.0, hk=0.0, color=GOLD, dim=1.0, labels=True):
    """A six-by-six grid of market pairs centred on (x, y). hi=("AUS", "SGP") lights that pair (both cells); the tiles carry no values."""
    if k <= .01: return
    sp = _grid(cell, title, sub, labels); oy = 86 if title else 0; px, py = int(x - sp.width / 2), int(y - sp.height / 2)
    put(img, sp, x, y + (1 - ease(k)) * 14, "mm", alpha=clamp(k) * dim)
    if hi and hk > .01:
        i, j = CODES.index(hi[0]), CODES.index(hi[1])
        with Pen((px, py, px + sp.width, py + sp.height)).on(img) as p:
            for a, b in ((i, j), (j, i)):
                cx, cy = px + 12 + cell * (b + 1.5), py + oy + 12 + cell * (a + 1.5); r = (cell / 2 - 4) * (1.25 - .25 * ease(hk))
                p.rbox((cx - r, cy - r, cx + r, cy + r), 6, color, 3)


# ------------------------------------------------------------------ the map (drawn roughly by hand: coasts are schematic)
def LL(lon, lat): return ((lon + 22) * 10.2, (62 - lat) * 9.6)


_LANDS = [
    [(-9, 36), (-9, 43), (-2, 43.5), (-4, 48), (1, 50), (4, 52), (8, 54), (8, 57), (11, 56), (12, 54), (20, 55), (24, 59), (30, 60), (28, 70), (60, 74), (100, 78), (140, 74), (170, 70), (170, 60), (142, 54), (135, 45), (129, 42),
     (127, 37), (122, 39), (121, 31), (118, 24), (110, 21), (108, 18), (109, 12), (105, 9), (100, 13), (99, 8), (103, 1.5), (101, 3), (98, 8), (97, 16), (94, 18), (91, 22), (87, 21), (80, 15), (77.5, 8), (73, 17), (72, 21),
     (67, 24), (62, 25), (57, 26), (52, 28), (48, 30), (51, 25), (56, 24), (59, 22), (52, 16), (44, 12.5), (43, 14), (39, 21), (35, 28), (34, 31), (36, 36), (28, 36.5), (27, 40), (23, 38), (20, 40), (19, 42), (13, 45.5),
     (15, 41), (18, 40), (16, 38), (12, 42), (8, 44), (3, 43), (0, 39), (-5, 36)],
    [(-6, 35.5), (10, 37), (11, 33), (20, 32), (32, 31), (34, 28), (37, 21), (43, 12), (51, 11.5), (42, -1), (40, -10), (35, -20), (32, -28), (26, -34), (19, -34.5), (14, -22), (12, -6), (9, 3), (4, 6), (-8, 4.5), (-16, 12), (-17, 21), (-10, 29)],
    [(-5.5, 50), (1, 51), (1.5, 52.8), (-0.5, 54), (-2, 56), (-2, 57.5), (-4, 58.5), (-6, 57), (-5, 55), (-3, 54), (-4.5, 52.5), (-3, 51.5)],
    [(-10, 52), (-6, 52.2), (-6, 55), (-8, 55.2), (-10, 54)],
    [(114, -22), (114, -33), (118, -35), (124, -33), (131, -31.5), (136, -35), (140, -38), (147, -38.5), (150, -37), (153, -28), (146, -19), (142, -11), (141, -17), (136, -12), (130, -12), (126, -14), (122, -18)],
    [(95.5, 5.5), (98, 3.5), (104, -2), (106, -6), (102, -4), (98, 0)], [(109, 1), (111, -3), (116, -4), (118, 1), (117, 6.5), (113, 3)], [(105.5, -6.5), (114, -7.2), (114, -8.5), (106, -7.5)],
    [(130, 33), (135, 34), (140, 35.5), (141.5, 40), (140, 41.5), (138, 37.5), (133, 35.5)], [(80, 9.5), (81.8, 7.5), (81, 6), (80, 6.5)],
    [(131, -1), (141, -2.6), (147, -6), (150, -10), (143, -9), (138, -8), (133, -4)], [(44, -16), (49.5, -12.5), (50, -16), (47, -25), (44, -23)], [(120, 18), (122, 18), (124, 13), (126, 7), (122, 7), (120, 13)]]
MARKETS = {"AUS": (151, -33.9, "AUSTRALIA"), "HKG": (114.2, 22.3, "HONG KONG"), "IND": (72.9, 19.0, "INDIA"), "SGP": (103.8, 1.35, "SINGAPORE"), "GBR": (-0.1, 51.5, "UNITED KINGDOM")}


@static
def world():
    return map_base(lands=[[LL(*q) for q in L] for L in _LANDS], seas=[("INDIAN OCEAN", 960, 760, 34), ("PACIFIC OCEAN", 1640, 560, 26)], compass=(250, 880), grid=True)


# ------------------------------------------------------------------ small things
def tick(img, x, y, color=GREEN, k=1.0, s=1.0):
    if k <= .01: return
    with Pen((x - 40 * s, y - 40 * s, x + 44 * s, y + 40 * s)).on(img) as p:
        pts = [(x - 22 * s, y), (x - 6 * s, y + 18 * s), (x + 26 * s, y - 22 * s)]; n = along(pts[1], pts[2], clamp(k * 2 - 1)); q = [pts[0], along(pts[0], pts[1], clamp(k * 2))] + ([n] if k > .5 else [])
        p.line(q, OUT, 15 * s); p.line(q, color, 8 * s)


def xmark(img, x, y, color=REDC, k=1.0, s=1.0):
    if k <= .01: return
    with Pen((x - 40 * s, y - 40 * s, x + 40 * s, y + 40 * s)).on(img) as p:
        for a, b in (((x - 22 * s, y - 22 * s), (x + 22 * s, y + 22 * s)), ((x - 22 * s, y + 22 * s), (x + 22 * s, y - 22 * s))): e = along(a, b, clamp(k)); p.line([a, e], OUT, 15 * s); p.line([a, e], color, 8 * s)


def die(img, x, y, s=1.0, rot=0, n=5):
    """A die: the film's sign for 'at random'."""
    p = Pen((0, 0, 100, 100)); p.rbox((6, 6, 94, 94), 16, "#f3ead8", 4)
    for dx, dy in {1: [(0, 0)], 3: [(-1, -1), (0, 0), (1, 1)], 5: [(-1, -1), (1, -1), (0, 0), (-1, 1), (1, 1)], 6: [(-1, -1), (1, -1), (-1, 0), (1, 0), (-1, 1), (1, 1)]}[n]: p.ell((50 + dx * 24 - 9, 50 + dy * 24 - 9, 50 + dx * 24 + 9, 50 + dy * 24 + 9), OUT, 0)
    place(img, p.image(), x, y, rot, s, shadow=8)


def stamp(img, x, y, s, T, t0, size=70, color=RED, rot=-10):
    """A rubber stamp that lands at t0 with a small scale-pop."""
    t = T - t0
    if t < 0: return
    sc = 1 + 1.2 * (1 - ease(t / .16)); sp = stamp_mark(s, color, size).rotate(rot, resample=Image.BICUBIC, expand=True)
    if sc > 1.01: sp = sp.resize((int(sp.width * sc), int(sp.height * sc)), Image.BICUBIC)
    put(img, sp, x, y, "mm", alpha=clamp(t / .1))


def ruler(img, a, b, k=1.0, color="#e8d8a0"):
    """A ruler laid from a towards b, as far as k."""
    if k <= .01: return
    e = along(a, b, ease(k)); ang = math.atan2(b[1] - a[1], b[0] - a[0]); nx, ny = -math.sin(ang), math.cos(ang); L = math.dist(a, e)
    with Pen((min(a[0], e[0]) - 40, min(a[1], e[1]) - 40, max(a[0], e[0]) + 40, max(a[1], e[1]) + 40)).on(img) as p:
        p.poly([(a[0] - nx * 4, a[1] - ny * 4), (e[0] - nx * 4, e[1] - ny * 4), (e[0] + nx * 30, e[1] + ny * 30), (a[0] + nx * 30, a[1] + ny * 30)], color, 4)
        for i in range(int(L / 24) + 1):
            q = (a[0] + math.cos(ang) * i * 24, a[1] + math.sin(ang) * i * 24); ln = 16 if i % 5 == 0 else 9; p.line([(q[0] - nx * 2, q[1] - ny * 2), (q[0] + nx * ln, q[1] + ny * ln)], OUT, 2.5)


def beam(img, a, b0, b1, color="#ffe2a8", k=.35):
    """A flat wedge of light from a to the edge b0..b1."""
    if k <= .01: return
    xs = [a[0], b0[0], b1[0]]; ys = [a[1], b0[1], b1[1]]; x0, y0, x1, y1 = int(min(xs)), int(min(ys)), int(max(xs)) + 1, int(max(ys)) + 1
    lay = Image.new("L", (max(1, (x1 - x0) // 2), max(1, (y1 - y0) // 2)), 0); ImageDraw.Draw(lay).polygon([((x - x0) / 2, (y - y0) / 2) for x, y in (a, b0, b1)], fill=int(255 * clamp(k)))
    lay = lay.filter(ImageFilter.GaussianBlur(3)).resize((x1 - x0, y1 - y0)); img.paste(rgb(color), (x0, y0), lay)
