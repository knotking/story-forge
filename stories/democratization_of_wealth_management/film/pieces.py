"""The recurring pictures of this film, drawn in code: the dark grounds, the wall with its water and its painted line (the high water
mark), the price chart, the door with its rope, the pot of coins, the record book and its computers, calendars, glasses, a balance.
Nothing here carries a figure of its own: every number on screen is put there by video.py, from ../research.md."""
import math
import da2
from da2 import *
from cast import *
from kit import *

GOLD, WATER, LEAF, VIOLET = "#f2c14a", "#4a9ad8", "#8fca7a", "#a98fd8"
MARKC = "#e8564a"                                                    # the red paint of the high water mark
AVGC = TEAL                                                          # the average line


def paste(img, sp, x=0, y=0): img.paste(sp, (x, y), sp)


@static
def ground(kind="ink", dim=1.0):
    """A soft dark ground for a number or a diagram. kind: stress (red-brown), cold (blue-grey), calm (green-teal), dawn (warm), ink, gold."""
    c0, c1, gc = {"stress": ("#2c1616", "#0a0506", "#8a3a2a"), "cold": ("#141c2a", "#05070b", "#2a4a6a"), "calm": ("#10262a", "#04090a", "#2a6a62"),
                  "dawn": ("#2c2030", "#07050a", "#a86a3a"), "ink": ("#1a1a1e", "#050506", "#4a4a52"), "gold": ("#2a2212", "#080603", "#8a6a22")}[kind]
    return da2._finish(backdrop(c0, c1, glow_at=(960, 500), glow_c=gc, glow_r=880, glow_k=.7), 0, dim)


def keyed(keys, x):
    """A value that eases from one (x, value) key to the next."""
    if x <= keys[0][0]: return keys[0][1]
    for (a, va), (b, vb) in zip(keys, keys[1:]):
        if x <= b: return lerp(va, vb, ease((x - a) / max(1e-6, b - a)))
    return keys[-1][1]


# ------------------------------------------------------------------ the wall, the water and the line
WX0, WX1, WY0, WY1 = 430, 1250, 150, 900
VMAX = 16000.0


def VY(v): return WY1 - (WY1 - WY0) * v / VMAX


@static
def wall_base(kind="ink", brick="#8a5a44"):
    im = ground(kind).copy(); p = Pen((WX0 - 40, WY0 - 20, WX1 + 40, WY1 + 70)); R = random.Random(7); bh, bw = 50, 124
    p.rect((WX0, WY0, WX1, WY1), brick, 0)
    for r in range(int((WY1 - WY0) / bh)):
        y = WY0 + r * bh; x = WX0 - (bw // 2 if r % 2 else 0)
        while x < WX1:
            a, b = max(WX0, x), min(WX1, x + bw)
            if b - a > 6 and R.random() < .3: p.rect((a, y, b, y + bh), shade(brick, .82 + R.random() * .3), 0)
            x += bw
    for r in range(int((WY1 - WY0) / bh) + 1):
        y = WY0 + r * bh; p.line([(WX0, y), (WX1, y)], shade(brick, .62), 2); x = WX0 + (bw // 2 if r % 2 else bw)
        while x < WX1 and r < int((WY1 - WY0) / bh): p.line([(x, y), (x, y + bh)], shade(brick, .62), 2); x += bw
    p.rect((WX0, WY0, WX1, WY1), None, 6); p.rect((WX0 - 40, WY1, WX1 + 40, WY1 + 50), "#3a3038", 5)
    p.onto(im); return im


def water(img, level, T, bands=(), k=1.0):
    """The water against the wall, up to `level` (in the units of VY). bands: [(lo, hi, colour)] layers of it shown in another colour."""
    if level <= 20: return
    y = VY(level); p = Pen((WX0, y - 14, WX1, WY1))
    top = [(x, y + 5 * math.sin(x * .02 + T * 2.2) + 3 * math.sin(x * .047 - T * 1.3)) for x in range(WX0 + 4, WX1 - 3, 16)] + [(WX1 - 4, y)]
    pts = [(WX0 + 4, WY1 - 3)] + top + [(WX1 - 4, WY1 - 3)]
    p.poly(pts, WATER, 0)
    sh = [([(WX0, VY(lo)), (WX1, VY(lo)), (WX1, VY(hi) - 14), (WX0, VY(hi) - 14)] if hi >= level - 1 else [(WX0, VY(lo)), (WX1, VY(lo)), (WX1, VY(hi)), (WX0, VY(hi))], c) for lo, hi, c in bands if hi > lo]
    if sh: p.inside(pts, sh)
    p.line(top, lite(WATER, 1.5), 4)
    put(img, p.image(), WX0, int(math.floor(y - 14)), "lt", alpha=.82 * k)


def mark(img, v, k=1.0, color=MARKC, label="HIGH WATER MARK", dash=False, size=28):
    """A line painted across the wall at v, drawn as far as k, with its name at the right."""
    if k <= .01: return
    y = VY(v); x1 = lerp(WX0 + 8, WX1 - 6, ease(clamp(k * 1.6)))
    with Pen((WX0 - 10, y - 14, WX1 + 10, y + 14)).on(img) as p:
        if dash:
            x = WX0 + 8
            while x < x1: p.line([(x, y), (min(x + 34, x1), y)], OUT, 12); p.line([(x, y), (min(x + 34, x1), y)], color, 7); x += 58
        else: p.line([(WX0 + 8, y), (x1, y)], OUT, 13); p.line([(WX0 + 8, y), (x1, y)], color, 8)
    if label: plate(img, WX1 + 26, y, [SM(label, color, 4, size)], (k - .5) / .5, anchor="lm", pad=14)


def tick(img, v, s, k=1.0, color=CREAM, size=44):
    """A value on the scale at the left of the wall."""
    if k <= .01: return
    y = VY(v)
    with Pen((WX0 - 70, y - 8, WX0 + 4, y + 8)).on(img) as p: p.line([(WX0 - 56, y), (WX0 - 8, y)], OUT, 9); p.line([(WX0 - 56, y), (WX0 - 8, y)], color, 5)
    text(img, WX0 - 74, y, s, size, "sans-bold", color, "rm", alpha=clamp(k))


# ------------------------------------------------------------------ the price chart
CB = (330, 210, 1590, 850); VR = (9000.0, 16200.0)
PATH = [(0, 10000), (.26, 14000), (.5, 12000), (.74, 14000), (1, 15300)]          # the paper's example levels: 10,000, 14,000, 12,000, back past 14,000
PATH2 = [(0, 13400), (.18, 14400), (.45, 10900), (.7, 12500), (1, 14900)]         # a dip and a partial recovery (no figures shown)


def _path(keys, u, wig=150):
    u = clamp(u)
    for (a, va), (b, vb) in zip(keys, keys[1:]):
        if u <= b:
            f = (u - a) / (b - a); return lerp(va, vb, (1 - math.cos(math.pi * f)) / 2) + wig * math.sin(f * math.pi) * math.sin(u * 61)
    return keys[-1][1]


def price(u): return _path(PATH, u)
def price2(u): return _path(PATH2, u, 120)
def CXY(u, v): x0, y0, x1, y1 = CB; return (x0 + (x1 - x0) * u, y1 - (y1 - y0) * (v - VR[0]) / (VR[1] - VR[0]))


@static
def chart_base(kind="ink", ticks=((10000, "$10,000"), (12000, "$12,000"), (14000, "$14,000")), ylab="THE FUND’S PRICE"):
    im = ground(kind).copy(); x0, y0, x1, y1 = CB
    with Pen((x0 - 30, y0 - 40, x1 + 40, y1 + 30)).on(im) as p:
        p.line([(x0, y0 - 20), (x0, y1), (x1 + 20, y1)], GREY, 4)
        for v, s in ticks: y = CXY(0, v)[1]; p.line([(x0 - 14, y), (x0, y)], GREY, 4); p.line([(x0 + 6, y), (x1, y)], (52, 52, 58), 2)
    for v, s in ticks: text(im, x0 - 26, CXY(0, v)[1], s, 34, "sans-bold", GREY, "rm")
    text(im, x0 + 4, y0 - 52, ylab, 26, "sans-bold", GREY, "lm", 5); text(im, x1 + 16, y1 + 40, "TIME", 26, "sans-bold", GREY, "rm", 5)
    return im


def curve(img, fn, u0, u1, color=CREAM, w=7, n=150):
    if u1 - u0 < .004: return
    m = max(2, int(n * (u1 - u0))); pts = [CXY(u0 + (u1 - u0) * i / m, fn(u0 + (u1 - u0) * i / m)) for i in range(m + 1)]
    xs = [q[0] for q in pts]; ys = [q[1] for q in pts]
    with Pen((min(xs) - 12, min(ys) - 12, max(xs) + 12, max(ys) + 12)).on(img) as p: p.line(pts, OUT, w + 6); p.line(pts, color, w)


def hline(img, v, k=1.0, color=MARKC, label=None, dash=False, u0=0.0, u1=1.0, size=28, above=True, lx=None):
    """A level line across the chart, drawn as far as k; its label sits on the line at the right (or at lx)."""
    if k <= .01: return
    xa, y = CXY(u0, v); xb = lerp(xa, CXY(u1, v)[0], ease(clamp(k * 1.6)))
    with Pen((xa - 10, y - 12, CXY(u1, v)[0] + 10, y + 12)).on(img) as p:
        if dash:
            x = xa
            while x < xb: p.line([(x, y), (min(x + 30, xb), y)], OUT, 11); p.line([(x, y), (min(x + 30, xb), y)], color, 6); x += 52
        else: p.line([(xa, y), (xb, y)], OUT, 11); p.line([(xa, y), (xb, y)], color, 6)
    if label: plate(img, lx or CXY(u1, v)[0] - 8, y + (-34 if above else 34), [SM(label, color, 4, size)], (k - .5) / .5, anchor="rm", pad=12)


def dot(img, u, fn, color=GOLD, r=15, k=1.0):
    if k <= .01: return
    x, y = CXY(u, fn(u)); rr = r * (1.5 - .5 * ease(k))
    with Pen((x - rr - 6, y - rr - 6, x + rr + 6, y + rr + 6)).on(img) as p: p.ell((x - rr, y - rr, x + rr, y + rr), color, 4)


def rider(img, spec, u, fn, T, h=170, **kw):
    """A small person standing on the price curve."""
    x, y = CXY(u, fn(u)); chibi(img, spec, x, y - 4, h=h, T=T, **kw); return x, y


def brace(img, x, ya, yb, color=LEAF, k=1.0, w=6):
    """A vertical double-headed measure between two heights."""
    if k <= .01: return
    yb2 = lerp(ya, yb, ease(k))
    with Pen((x - 26, min(ya, yb2) - 10, x + 26, max(ya, yb2) + 10)).on(img) as p:
        p.line([(x, ya), (x, yb2)], OUT, w + 5); p.line([(x, ya), (x, yb2)], color, w)
        for yy in (ya, yb2): p.line([(x - 18, yy), (x + 18, yy)], OUT, w + 5); p.line([(x - 18, yy), (x + 18, yy)], color, w)


# ------------------------------------------------------------------ the door
def door(img, x, y, w=420, h=640, k=0.0, sign=None, rope=False, wood="#6b3a2a", lit="#ffe2a8", sign_color=GOLD, stone="#3f3338"):
    """A grand double door standing on y, centred on x. k: 0 shut, 1 open (light pours out). rope=True puts a rope across it."""
    k = clamp(k)
    if k > .02: glow(img, x, y - h * .5, w * 1.5, lit, .55 * k)
    with Pen((x - w / 2 - 70, y - h - 130, x + w / 2 + 70, y + 20)).on(img) as p:
        p.rect((x - w / 2 - 36, y - h - 36, x + w / 2 + 36, y), stone, 5); p.rect((x - w / 2 - 56, y - h - 60, x + w / 2 + 56, y - h - 36), lite(stone, 1.15), 5)
        p.rect((x - w / 2, y - h, x + w / 2, y), mix("#120e0d", lit, k), 4)
        lw = (w / 2) * (1 - .8 * ease(k))
        for sg in (-1, 1):
            xo = x + sg * w / 2; xi = xo - sg * lw; a, b = min(xo, xi), max(xo, xi); p.rect((a, y - h, b, y), wood if sg < 0 else shade(wood, .86), 4)
            if lw > 40:
                m = lw * .15
                for f0, f1 in ((.06, .46), (.54, .94)): p.rect((a + m, y - h + h * f0, b - m, y - h + h * f1), shade(wood, .74), 3)
            hx = xi + sg * min(20, lw * .5); p.ell((hx - 9, y - h * .47 - 9, hx + 9, y - h * .47 + 9), GOLD, 3)
        if sign:
            tw = text_w(sign, 30, "sans-bold", 5) / 2 + 30; p.rbox((x - tw, y - h - 124, x + tw, y - h - 66), 8, "#16110f", 4, sign_color); p.text(x, y - h - 95, sign, 30, "sans-bold", sign_color, "mm", 5)
    if rope:
        xa, xb, yy = x - w * .5 - 14, x + w * .5 + 14, y + 16
        with Pen((xa - 30, yy - 200, xb + 30, yy + 14)).on(img) as p:
            pts = [(xa + (xb - xa) * i / 16, yy - 150 + 46 * math.sin(i / 16 * math.pi)) for i in range(17)]
            p.line(pts, OUT, 18); p.line(pts, "#b3262e", 11)
            for px in (xa, xb): p.limb([(px, yy), (px, yy - 150)], GOLD, 12, 4); p.ell((px - 15, yy - 178, px + 15, yy - 148), GOLD, 4); p.ell((px - 26, yy - 8, px + 26, yy + 10), shade(GOLD, .8), 4)


@static
def facade(color="#b8a07a", x0=620, x1=1680, top=120, base=900, windows=True, dark=0.0):
    """A plain building front (an RGBA sprite the size of the frame) for a door to stand in."""
    p = Pen((0, 0, W, H)); c = mix(color, "#0c0a10", dark)
    p.rect((x0, top, x1, base), c, 5); p.rect((x0 - 20, top - 30, x1 + 20, top), shade(c, .8), 5); p.rect((x0 - 30, base, x1 + 30, base + 26), shade(c, .7), 5)
    if windows:
        for wx in (x0 + 110, x1 - 110):
            p.rect((wx - 60, top + 110, wx + 60, top + 330), mix("#2a3a52", "#f2d08a", .0 if dark < .3 else .55), 5); p.line([(wx, top + 110), (wx, top + 330)], OUT, 4); p.line([(wx - 60, top + 220), (wx + 60, top + 220)], OUT, 4)
    return p.image()


# ------------------------------------------------------------------ the pot of coins
def pot(img, x, y, w=300, h=340, level=.5, color=GOLD, bands=(), lid=False):
    """A glass jar of coins standing on y. level: 0 to 1. bands: [(lo, hi, colour)] slices of the contents (0 to 1 of the jar) in another colour.
    Returns a function from a level (0 to 1) to its height on screen."""
    L = lambda v: y - 10 - (h - 34) * clamp(v)
    with Pen((x - w / 2 - 20, y - h - 54, x + w / 2 + 20, y + 16)).on(img) as p:
        p.rbox((x - w / 2, y - h, x + w / 2, y), 34, (38, 48, 60), 0)
        if level > .01:
            p.rbox((x - w / 2 + 9, L(level), x + w / 2 - 9, y - 9), 22, color, 0)
            if level > .08: p.rect((x - w / 2 + 9, L(level), x + w / 2 - 9, L(level) + 24), color, 0)
            for lo, hi, c in bands:
                if hi > lo + .004: p.rect((x - w / 2 + 9, L(min(hi, level)), x + w / 2 - 9, L(lo)), c, 0)
            yy = y - 30
            while yy > L(level) + 6: p.line([(x - w / 2 + 12, yy), (x + w / 2 - 12, yy)], (0, 0, 0), 1.5); yy -= 20
            p.line([(x - w / 2 + 10, L(level)), (x + w / 2 - 10, L(level))], OUT, 3)
        p.rbox((x - w / 2, y - h, x + w / 2, y), 34, None, 6)
        p.rect((x - w / 2 + 26, y - h - 30, x + w / 2 - 26, y - h), (58, 70, 84), 5)
        if lid: p.rbox((x - w / 2 + 14, y - h - 50, x + w / 2 - 14, y - h - 26), 8, "#8a6a4a", 5)
        p.line([(x - w / 2 + 24, y - h + 46), (x - w / 2 + 24, y - 70)], (160, 180, 200), 5)
    return L


@static
def _coin(r=22, color=GOLD, mark=""):
    p = Pen((0, 0, 2 * r + 8, 2 * r + 8)); c = r + 4
    p.ell((4, 4, 2 * r + 4, 2 * r + 4), color, 4); p.ell((c - r * .62, c - r * .62, c + r * .62, c + r * .62), None, 2, shade(color, .7))
    if mark: p.text(c, c, mark, r * 1.0, "sans-bold", shade(color, .45), "mm")
    return p.image()


def coin_at(img, x, y, r=22, color=GOLD, mark="", k=1.0):
    if k > .01: put(img, _coin(r, color, mark), x, y, "mm", alpha=clamp(k))


def fly(img, a, b, f, r=20, color=GOLD, arc=120, mark=""):
    """A coin part of the way (f: 0 to 1) along a hop from a to b."""
    if 0 < f < 1: coin_at(img, lerp(a[0], b[0], f), lerp(a[1], b[1], f) - arc * math.sin(f * math.pi), r, color, mark)


# ------------------------------------------------------------------ the record book and its computers
@static
def book(w=760, h=470, rows=7, hi=(), hc=GOLD, seed=1, labels=()):
    """An open record book: two pages of ruled rows (grey bars stand for entries). hi: rows shown in colour. labels: {(row): text} as a tuple of pairs."""
    p = Pen((0, 0, w, h + 20)); R = random.Random(seed); lab = dict(labels)
    p.rbox((4, 14, w - 4, h + 14), 14, "#3a2a22", 5); p.rect((22, 6, w / 2, h - 4), PAPERC, 4); p.rect((w / 2, 6, w - 22, h - 4), shade(PAPERC, .93), 4)
    rh = (h - 70) / rows
    for side in (0, 1):
        x0 = 22 + 34 if side == 0 else w / 2 + 30; x1 = w / 2 - 28 if side == 0 else w - 22 - 34
        for r in range(rows):
            y = 46 + r * rh; i = side * rows + r; p.line([(x0, y + rh * .5), (x1, y + rh * .5)], shade(PAPERC, .8), 2)
            if i in lab: p.text(x0, y, lab[i], rh * .62, "sans-bold", hc if i in hi else INKC, "lm", 1)
            else:
                ln = (x1 - x0) * (.45 + R.random() * .5); p.rbox((x0, y - rh * .2, x0 + ln, y + rh * .2), 4, hc if i in hi else (150, 140, 124), 0)
    p.line([(w / 2, 6), (w / 2, h - 4)], OUT, 5)
    return p.image()


@static
def node(s=1.0, lit=True):
    """A small computer holding its own copy of the book."""
    w, h = int(150 * s), int(150 * s); p = Pen((0, 0, w, h))
    p.rbox((6 * s, 6 * s, 144 * s, 104 * s), 10 * s, "#2a3444", 4); p.rect((18 * s, 18 * s, 132 * s, 92 * s), "#9fc8e8" if lit else "#3a4658", 3)
    p.rect((40 * s, 34 * s, 75 * s, 78 * s), PAPERC, 2.5); p.rect((75 * s, 34 * s, 110 * s, 78 * s), shade(PAPERC, .9), 2.5)
    for i in range(3): p.line([(46 * s, (44 + i * 11) * s), (69 * s, (44 + i * 11) * s)], (120, 110, 96), 2); p.line([(81 * s, (44 + i * 11) * s), (104 * s, (44 + i * 11) * s)], (120, 110, 96), 2)
    p.rect((64 * s, 104 * s, 86 * s, 124 * s), "#2a3444", 4); p.rbox((36 * s, 122 * s, 114 * s, 140 * s), 6 * s, "#2a3444", 4)
    return p.image()


def link(img, a, b, k=1.0, color=SKY, T=0.0, w=4):
    if k <= .01: return
    e = along(a, b, ease(k))
    with Pen((min(a[0], e[0]) - 14, min(a[1], e[1]) - 14, max(a[0], e[0]) + 14, max(a[1], e[1]) + 14)).on(img) as p:
        p.line([a, e], OUT, w + 4); p.line([a, e], color, w)
        if k >= 1: f = (T * .6) % 1; q = along(a, b, f); p.ell((q[0] - 8, q[1] - 8, q[0] + 8, q[1] + 8), lite(color, 1.3), 2)


def eye(img, x, y, s=1.0, k=1.0, color=CREAM):
    if k <= .01: return
    with Pen((x - 50 * s, y - 34 * s, x + 50 * s, y + 34 * s)).on(img) as p:
        p.blob([(x - 44 * s, y), (x, y - 26 * s), (x + 44 * s, y), (x, y + 26 * s)], color, 4, n=6); p.ell((x - 15 * s, y - 15 * s, x + 15 * s, y + 15 * s), "#3a5a7a", 3); p.ell((x - 6 * s, y - 6 * s, x + 6 * s, y + 6 * s), OUT, 0)


def padlock(img, x, y, s=1.0, k=1.0, color=GOLD):
    if k <= .01: return
    with Pen((x - 44 * s, y - 60 * s, x + 44 * s, y + 44 * s)).on(img) as p:
        p.arc((x - 24 * s, y - 52 * s, x + 24 * s, y + 4 * s), 180, 360, OUT, 16 * s); p.arc((x - 24 * s, y - 52 * s, x + 24 * s, y + 4 * s), 180, 360, (170, 176, 186), 8 * s)
        p.line([(x - 24 * s, y - 24 * s), (x - 24 * s, y - 8 * s)], (170, 176, 186), 8 * s); p.line([(x + 24 * s, y - 24 * s), (x + 24 * s, y - 8 * s)], (170, 176, 186), 8 * s)
        p.rbox((x - 36 * s, y - 14 * s, x + 36 * s, y + 38 * s), 8 * s, color, 4); p.ell((x - 7 * s, y + 2 * s, x + 7 * s, y + 16 * s), OUT, 0)


def gear(img, x, y, r=70, T=0.0, color=AMB, teeth=10):
    with Pen((x - r - 20, y - r - 20, x + r + 20, y + r + 20)).on(img) as p:
        pts = []
        for i in range(teeth * 4):
            a = T * .8 + i * math.pi / (teeth * 2); rr = r * (1.0 if (i % 4) in (0, 1) else .78); pts.append((x + math.cos(a) * rr, y + math.sin(a) * rr))
        p.poly(pts, color, 4); p.ell((x - r * .36, y - r * .36, x + r * .36, y + r * .36), (20, 18, 20), 4)


# ------------------------------------------------------------------ calendars, glasses, a balance
def cells(img, x0, y0, cols, rows, cw, ch, labels=None, marks=None, gap=10, base=(44, 48, 58), size=26):
    """A grid of calendar cells. labels: one text per cell (or None); marks: {index: (colour, k)} cells lit to k."""
    marks = marks or {}
    with Pen((x0 - 6, y0 - 6, x0 + cols * (cw + gap) + 6, y0 + rows * (ch + gap) + 6)).on(img) as p:
        for i in range(cols * rows):
            x = x0 + (i % cols) * (cw + gap); y = y0 + (i // cols) * (ch + gap); c, k = marks.get(i, (None, 0))
            p.rbox((x, y, x + cw, y + ch), 8, mix(base, c, clamp(k)) if c else base, 3)
            if labels and labels[i]: p.text(x + cw / 2, y + ch / 2, labels[i], size, "sans-bold", OUT if (c and k > .5) else GREY, "mm", 2)


def glass(img, x, y, w, h, fill, color=WATER, ask=1.0):
    """A glass standing on y, filled to `fill` (0 to 1) of its height; `ask` is the dashed line of what was asked for."""
    with Pen((x - w / 2 - 14, y - h - 14, x + w / 2 + 14, y + 14)).on(img) as p:
        X = lambda f, sg: x + sg * (w * .38 + w * .12 * f)
        quad = lambda f0, f1: [(X(f0, -1), y - h * f0), (X(f1, -1), y - h * f1), (X(f1, 1), y - h * f1), (X(f0, 1), y - h * f0)]
        p.poly(quad(0, 1), (36, 46, 58), 0)
        if fill > .01: p.poly(quad(.02, clamp(fill)), color, 0); p.line([(X(fill, -1) + 4, y - h * fill), (X(fill, 1) - 4, y - h * fill)], lite(color, 1.5), 4)
        p.poly(quad(0, 1), None, 5)
        ya = y - h * ask * .96; xx = X(ask, -1) + 6
        while xx < X(ask, 1) - 8: p.line([(xx, ya), (min(xx + 16, X(ask, 1) - 6), ya)], CREAM, 3); xx += 28


def balance(img, x, y, tilt=0.0, s=1.0, color=GOLD):
    """A pair of scales on a stand at (x, y is the foot); tilt in degrees. Returns the two pan positions."""
    a = math.radians(tilt); L = 330 * s; top = (x, y - 420 * s); pans = []
    with Pen((x - L - 150 * s, y - 470 * s, x + L + 150 * s, y + 20)).on(img) as p:
        p.limb([(x, y - 10), top], color, 16 * s, 4); p.rbox((x - 110 * s, y - 22 * s, x + 110 * s, y + 6), 8, shade(color, .8), 5)
        e = [(x - sg * L * math.cos(a), top[1] + sg * L * math.sin(a)) for sg in (1, -1)]
        p.limb(e, color, 12 * s, 4); p.ell((x - 18 * s, top[1] - 18 * s, x + 18 * s, top[1] + 18 * s), color, 4)
        for q in e:
            py = q[1] + 190 * s; p.line([q, (q[0] - 100 * s, py)], OUT, 4); p.line([q, (q[0] + 100 * s, py)], OUT, 4)
            p.chord((q[0] - 120 * s, py - 50 * s, q[0] + 120 * s, py + 50 * s), 0, 180, shade(color, .85), 4); pans.append((q[0], py))
    return pans


@static
def sheet_table(title="", w=520, h=640, rows=9, cols=5, seed=1, hi=()):
    """A page with a table on it: ruled cells with grey bars for entries (no figures are legible, on purpose)."""
    p = Pen((0, 0, w, h)); R = random.Random(seed); p.rect((3, 3, w - 3, h - 3), "#efe8d6", 3)
    if title: p.text(w / 2, 46, title, 24, "sans-bold", INKC, "mm", 2)
    x0, y0, x1, y1 = 34, 84, w - 34, h - 40; rh = (y1 - y0) / rows; cw = (x1 - x0) / cols
    p.rect((x0, y0, x1, y0 + rh), (196, 184, 160), 0)
    for r in range(rows + 1): p.line([(x0, y0 + r * rh), (x1, y0 + r * rh)], (120, 110, 96), 2)
    for c in range(cols + 1): p.line([(x0 + c * cw, y0), (x0 + c * cw, y1)], (120, 110, 96), 2)
    for r in range(rows):
        for c in range(cols):
            ln = cw * (.3 + R.random() * .45); cx = x0 + c * cw + cw / 2; cy = y0 + r * rh + rh / 2
            p.rbox((cx - ln / 2, cy - 5, cx + ln / 2, cy + 5), 3, (176, 70, 60) if (r, c) in hi else (120, 112, 100) if r else (70, 62, 54), 0)
    return p.image()


@static
def blueprint():
    """A blueprint sheet: the door, the pot and the wall with its line, as white line drawings on blue."""
    im = vgrad([(0, "#1d3f6e"), (1, "#122a4c")]).copy(); c = (200, 222, 246)
    with Pen((0, 0, W, H)).on(im) as p:
        for x in range(0, W, 60): p.line([(x, 0), (x, H)], (44, 82, 130), 1 if x % 240 else 2)
        for y in range(0, H, 60): p.line([(0, y), (W, y)], (44, 82, 130), 1 if y % 240 else 2)
        p.rect((60, 60, W - 60, H - 60), None, 3, c)
        p.rect((240, 330, 560, 820), None, 4, c); p.line([(400, 330), (400, 820)], c, 4); p.line([(200, 820), (600, 820)], c, 4)                 # the door
        p.arc((240, 250, 560, 410), 180, 360, c, 4)
        p.rbox((800, 420, 1120, 820), 34, None, 4, c); p.line([(812, 640), (1108, 640)], c, 3); p.line([(812, 560), (1108, 560)], c, 3)          # the pot
        p.rect((1340, 330, 1700, 820), None, 4, c)                                                                                                  # the wall
        for i in range(1, 7): p.line([(1340, 330 + i * 70), (1700, 330 + i * 70)], (120, 160, 210), 2)
        p.line([(1320, 470), (1720, 470)], (255, 200, 190), 5)
        pts = [(1340 + i * 20, 600 + 8 * math.sin(i * .9)) for i in range(19)]; p.line(pts, c, 4)
    for x, s in ((400, "THE OPEN DOOR"), (960, "THE FEE ON GAINS"), (1520, "THE SHARED LINE")): text(im, x, 880, s, 26, "sans-bold", c, "mm", 5)
    return im


def cross(img, x, y, r=60, k=1.0, color=REDC, w=14):
    if k <= .01: return
    with Pen((x - r - 14, y - r - 14, x + r + 14, y + r + 14)).on(img) as p:
        e = ease(clamp(k * 2)); p.line([(x - r, y - r), (x - r + 2 * r * e, y - r + 2 * r * e)], OUT, w + 6); p.line([(x - r, y - r), (x - r + 2 * r * e, y - r + 2 * r * e)], color, w)
        if k > .5: e = ease(clamp(k * 2 - 1)); p.line([(x + r, y - r), (x + r - 2 * r * e, y - r + 2 * r * e)], OUT, w + 6); p.line([(x + r, y - r), (x + r - 2 * r * e, y - r + 2 * r * e)], color, w)


@static
def mini_tanks(cols=10, rows=4, x0=250, y0=250, cw=128, ch=128, seed=3):
    """Many small walls, each with its own water and its own line and its own person: a mark for every person and every deposit. RGBA, frame-sized;
    cell i's top-left is returned by mini_xy(i)."""
    p = Pen((0, 0, W, H)); R = random.Random(seed)
    for i in range(cols * rows):
        x = x0 + (i % cols) * (cw + 16); y = y0 + (i // cols) * (ch + 16); lv = .25 + R.random() * .45; mk = min(.92, lv + .08 + R.random() * .25)
        p.rect((x, y, x + cw, y + ch), "#6a4a3c", 3); p.rect((x + 2, y + ch * (1 - lv), x + cw - 2, y + ch - 2), WATER, 0); p.line([(x + 4, y + ch * (1 - mk)), (x + cw - 4, y + ch * (1 - mk))], MARKC, 5)
        sk = ("#f1c9a0", "#c98d62", "#6e4630", "#e2b48c")[int(R.random() * 4)]; p.ell((x + cw - 44, y + ch - 46, x + cw - 8, y + ch - 10), sk, 3)
        p.rect((x, y, x + cw, y + ch), None, 3)
    return p.image()
