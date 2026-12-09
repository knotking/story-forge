"""Props and diagrams drawn only for this film: the grounds, Nora's office, share certificates, a ticket, a telephone, small icons
(shop shelf, factory, umbrella, price tag) and the chart of a wandering line against a fixed line that the whole film is built on.
Every wandering line here is an ILLUSTRATION made with a seeded random walk; none is data from the paper (see ../research.md)."""
import functools
import da2
from da2 import *
from kit import *

SILVER = "#c9d2dc"; PAPER = "#efe6cf"; BLUE = "#7fb0e0"


def paste(img, sp, x=0, y=0): img.paste(sp, (int(x), int(y)), sp)


@static
def ground(kind="ink", dim=1.0):
    """A soft dark ground for a number or a chart. kind: stress (red-brown), cold (blue-grey), calm (green-teal), dawn (warm), ink, gold."""
    c0, c1, gc = {"stress": ("#2c1616", "#0a0506", "#8a3a2a"), "cold": ("#141c2a", "#05070b", "#2a4a6a"), "calm": ("#10262a", "#04090a", "#2a6a62"),
                  "dawn": ("#2c2030", "#07050a", "#a86a3a"), "ink": ("#1a1a1e", "#050506", "#4a4a52"), "gold": ("#2a2212", "#080603", "#8a6a22")}[kind]
    return da2._finish(backdrop(c0, c1, glow_at=(960, 500), glow_c=gc, glow_r=880, glow_k=.7), 0, dim)


@static
def office(blur=0, dim=1.0, dark=0.0):
    return room(wall="#7f9496", pattern="stripes", floor="#5a5a62", rug="#34504e", window=("dusk", 520), props=[("desk", 1180, {"s": 1.25}), ("chair", 1430), ("cabinet", 1640), ("clock", 960, {"y": 290}), ("bookshelf", 200)],
                blur=blur, dim=dim, dark=dark)


def desk_edge(img, y=930):
    """The near edge of Nora's desk across the foot of a close shot."""
    with Pen((0, y - 6, W, H)).on(img) as p:
        p.rect((-10, y, W + 10, H + 10), "#5a3a22", 5); p.rect((-10, y, W + 10, y + 26), "#7a5230", 4)


# ------------------------------------------------------------------ paper things
@static
def cert(w=150, color=PAPER, label="SHARE", dim=False):
    """A share certificate: a sheet with a border, a heading, lines and a seal."""
    h = int(w * 1.28); p = Pen((0, 0, w + 6, h + 6)); c = color if not dim else mix(color, (40, 40, 48), .62)
    p.rect((3, 3, w + 3, h + 3), c, 3); p.rect((3 + w * .08, 3 + w * .08, 3 + w * .92, 3 + h - w * .08), None, 2, shade(c, .6))
    p.text(3 + w / 2, 3 + h * .22, label, w * .17, "serif-bold", shade(c, .3), "mm", w * .012)
    for i in range(3): p.line([(3 + w * .2, 3 + h * (.4 + i * .1)), (3 + w * .8, 3 + h * (.4 + i * .1))], shade(c, .62), 2)
    p.ell((3 + w * .38, 3 + h * .7, 3 + w * .62, 3 + h * .7 + w * .24), "#b3262e" if not dim else (90, 60, 60), 2)
    return p.image()


def cert_row(img, x, y, n, lit=None, w=90, gap=10, cols=5, k=1.0, dx=None):
    """n certificates in rows of `cols`, centred on x, the top row at y; the first `lit` are bright, the rest dimmed.
    dx(i) can shift a certificate sideways (leaving)."""
    lit = n if lit is None else lit; h = int(w * 1.28) + 6; tw = cols * (w + gap) - gap
    for i in range(n):
        if i / max(1, n) > k + 1e-6 and k < 1: continue
        cx = x - tw / 2 + (i % cols) * (w + gap); cy = y + (i // cols) * (h + gap); sh = dx(i) if dx else (0, 1.0)
        if sh[1] <= .01: continue
        put(img, cert(w, dim=i >= lit), cx + sh[0], cy, "lt", alpha=sh[1])


@static
def ticket(title="CONCERT", sub="HELD UNTIL FRIDAY", w=520, h=230, color="#e8c070", small=""):
    p = Pen((0, 0, w + 6, h + 6)); p.rbox((3, 3, w + 3, h + 3), 18, color, 4)
    for yy in (3, h + 3): p.ell((w * .72 - 16, yy - 16, w * .72 + 16, yy + 16), (20, 18, 20), 0)
    for i in range(9): p.line([(w * .72, 26 + i * (h - 46) / 9), (w * .72, 26 + (i + .5) * (h - 46) / 9)], shade(color, .5), 3)
    p.text(w * .36 + 3, h * .36, title, h * .27, "old", shade(color, .22), "mm"); ss = h * .115
    while text_w(sub, ss, "sans-bold", 3) > w * .62 and ss > 12: ss -= 1
    p.text(w * .36 + 3, h * .66, sub, ss, "sans-bold", shade(color, .32), "mm", 3)
    if small: p.text(w * .36 + 3, h * .84, small, h * .095, "serif-italic", shade(color, .32), "mm")
    p.ell((w * .86 - h * .13 + 3, h * .37, w * .86 + h * .13 + 3, h * .63), None, 4, shade(color, .45)); p.ell((w * .86 - h * .05 + 3, h * .45, w * .86 + h * .05 + 3, h * .55), shade(color, .45), 0)
    return p.image()


@static
def paper(head, rows, w=900, foot="", sizes=(40, 34), color=PAPER, pin=False, head_color="#7a2a22"):
    """A sheet of paper with a small heading, wrapped serif rows ((text, size, style) or plain strings) and a foot line."""
    R = []
    for r in rows:
        s, size, style = (r, sizes[0], "serif-bold") if isinstance(r, str) else r
        for l in wrap(s, size, style, w - 110): R.append((l, size, style))
        R.append(("", size * .35, style))
    h = int(96 + (46 if head else 0) + sum(r[1] * 1.3 for r in R) + (56 if foot else 0)); p = Pen((0, 0, w + 6, h + 22)); p.rect((3, 18, w + 3, h + 16), color, 3); y = 62
    if head: p.text(56, y, head, 26, "sans-bold", head_color, "lm", 5); p.line([(56, y + 26), (w - 50, y + 26)], shade(color, .7), 2); y += 62
    for l, size, style in R:
        if l: p.text(56, y + size * .5, l, size, style, INKC, "lm")
        y += size * 1.3
    if foot: p.text(56, y + 20, foot, sizes[1] * .8, "sans-bold", (60, 96, 50), "lm", 1)
    if pin: p.ell((w / 2 - 13, 5, w / 2 + 13, 31), RED, 3)
    return p.image()


# ------------------------------------------------------------------ small things that move
def phone(img, x, y, s=1.0, T=0.0, ring=True, lift=0.0):
    """A desk telephone standing on y; ring=True shakes the handset and sends out arcs; lift raises the handset (0 to 1)."""
    sh = math.sin(T * 38) * 5 * s if ring and (T * 1.1) % 1 < .55 else 0
    with Pen((x - 190 * s, y - 330 * s, x + 420 * s, y + 10)).on(img) as p:
        p.rbox((x - 120 * s, y - 96 * s, x + 120 * s, y), 20 * s, "#2c3440", 5); p.rbox((x - 70 * s, y - 78 * s, x + 70 * s, y - 20 * s), 8 * s, "#46566a", 3)
        for i in range(3):
            for j in range(2): p.ell((x - 46 * s + i * 36 * s, y - 70 * s + j * 24 * s, x - 30 * s + i * 36 * s, y - 56 * s + j * 24 * s), "#c9d2dc", 2)
        hy = y - 118 * s - lift * 120 * s; hx = x + sh + lift * 130 * s
        p.limb([(hx - 112 * s, hy + 4 * s), (hx - 96 * s, hy - 26 * s), (hx + 96 * s, hy - 26 * s), (hx + 112 * s, hy + 4 * s)], "#1c2230", 30 * s, 4)
        if ring and (T * 1.1) % 1 < .55:
            for sg in (-1, 1):
                for r in (50, 82): p.arc((x + sg * 150 * s - r * s, y - 190 * s - r * s, x + sg * 150 * s + r * s, y - 190 * s + r * s), 300 if sg > 0 else 120, 60 if sg > 0 else 240, AMB, 6)


def shelf_icon(img, x, y, s=1.0, full=.6):
    """A shop shelf: three boards with boxes; `full` is how much stock stands on it."""
    with Pen((x - 190 * s, y - 330 * s, x + 190 * s, y + 20 * s)).on(img) as p:
        p.rect((x - 170 * s, y - 310 * s, x + 170 * s, y), "#3a2c22", 5)
        for r in range(3):
            by = y - 20 * s - r * 100 * s; p.rect((x - 170 * s, by, x + 170 * s, by + 14 * s), "#7a5230", 4)
            for c in range(5):
                if (r * 5 + c) / 15 < full:
                    bx = x - 150 * s + c * 62 * s; col = ("#d88a3a", "#58c4b6", "#e8c070")[(r + c) % 3]; p.rect((bx, by - 62 * s, bx + 48 * s, by), col, 3); p.rect((bx + 34 * s, by - 60 * s, bx + 46 * s, by - 2), shade(col), 0)


def factory_icon(img, x, y, s=1.0, T=0.0, smoke_k=1.0):
    if smoke_k > .05: smoke(img, x + 96 * s, y - 300 * s, T, n=5, rise=int(170 * s), size=int(40 * s * smoke_k), color="#6a6470", seed=3)
    with Pen((x - 200 * s, y - 320 * s, x + 200 * s, y + 10)).on(img) as p:
        p.rect((x + 70 * s, y - 300 * s, x + 122 * s, y - 120 * s), "#8a5a4a", 5)
        p.poly([(x - 180 * s, y), (x - 180 * s, y - 150 * s), (x - 90 * s, y - 210 * s), (x - 90 * s, y - 150 * s), (x, y - 210 * s), (x, y - 150 * s), (x + 180 * s, y - 150 * s), (x + 180 * s, y)], "#56606e", 5)
        for i in range(3): p.rect((x - 150 * s + i * 100 * s, y - 100 * s, x - 100 * s + i * 100 * s, y - 50 * s), "#f2d08a", 3)


def umbrella_icon(img, x, y, s=1.0, color="#58c4b6"):
    with Pen((x - 200 * s, y - 330 * s, x + 200 * s, y + 20 * s)).on(img) as p:
        p.line([(x, y - 250 * s), (x, y - 30 * s)], OUT, 14 * s); p.line([(x, y - 250 * s), (x, y - 30 * s)], "#c9d2dc", 7 * s); p.arc((x - 44 * s, y - 60 * s, x, y), 0, 180, OUT, 14 * s); p.arc((x - 44 * s, y - 60 * s, x, y), 0, 180, "#c9d2dc", 7 * s)
        p.chord((x - 180 * s, y - 310 * s, x + 180 * s, y - 60 * s), 180, 360, color, 5)
        for i in range(3): cx = x - 120 * s + i * 120 * s; p.chord((cx - 60 * s, y - 215 * s, cx + 60 * s, y - 155 * s), 180, 360, (26, 26, 30), 0); p.arc((cx - 60 * s, y - 215 * s, cx + 60 * s, y - 155 * s), 180, 360, OUT, 5)
        p.chord((x + 20 * s, y - 304 * s, x + 176 * s, y - 62 * s), 270, 360, shade(color), 0); p.arc((x - 180 * s, y - 310 * s, x + 180 * s, y - 60 * s), 180, 360, OUT, 5)


def tag_icon(img, x, y, s=1.0, mark="?", rot=0.0, color="#e8c070"):
    """A price tag hanging from a string at (x, y)."""
    p = Pen((x - 170 * s, y - 20, x + 170 * s, y + 330 * s))
    p.line([(x, y), (x, y + 70 * s)], "#c9d2dc", 4)
    p.poly([(x - 90 * s, y + 120 * s), (x, y + 56 * s), (x + 90 * s, y + 120 * s), (x + 90 * s, y + 300 * s), (x - 90 * s, y + 300 * s)], color, 5); p.ell((x - 14 * s, y + 84 * s, x + 14 * s, y + 112 * s), (26, 26, 30), 3)
    p.text(x, y + 212 * s, mark, 120 * s, "old", shade(color, .25), "mm")
    p.rotate(rot, x, y); p.onto(img)


def coin_at(img, x, y, r=34, k=1.0, mark="$"):
    if k > .02: put(img, coin(r, mark=mark), x, y, "mm", alpha=clamp(k))


def warn_icon(img, x, y, s=1.0, k=1.0):
    if k <= .02: return
    sc = 1 + .5 * (1 - ease(k))
    with Pen((x - 90 * s * sc, y - 90 * s * sc, x + 90 * s * sc, y + 80 * s * sc)).on(img) as p:
        p.poly([(x, y - 76 * s * sc), (x + 80 * s * sc, y + 62 * s * sc), (x - 80 * s * sc, y + 62 * s * sc)], "#f2b04a", 6); p.text(x, y + 14 * s * sc, "!", 96 * s * sc, "sans-bold", OUT, "mm")


# ------------------------------------------------------------------ the wandering line
@functools.lru_cache(None)
def walk(seed, n=92, start=8300.0, vol=.9, drift=0.0, jump_at=None, jump=1.0):
    """An illustrative random walk that can never go below zero (each day multiplies the last by a random factor)."""
    R = random.Random(seed * 7919 + 13); v = start; out = [v]
    for i in range(1, n):
        v *= math.exp((drift - vol * vol / 2) / 252 + vol * math.sqrt(1 / 252) * R.gauss(0, 1))
        if jump_at and i == jump_at: v *= jump
        out.append(v)
    return tuple(out)


def first_touch(vals, level, up=False):
    for i, v in enumerate(vals):
        if (v >= level) if up else (v <= level): return i
    return None


@functools.lru_cache(None)
def find(cond, n=92, start=8300.0, vol=.9, drift=0.0, first=1):
    """The first seed whose walk meets cond: 'no' (never touches 5,000), 'late' (touches in the last third), 'mid', 'early'."""
    for seed in range(first, first + 4000):
        v = walk(seed, n, start, vol, drift); i = first_touch(v, 5000)
        if cond == "no" and i is None and min(v) > 5600 and max(v) < 11500: return seed
        if cond == "late" and i is not None and .62 < i / n < .8 and max(v) < 11500: return seed
        if cond == "mid" and i is not None and .4 < i / n < .6 and max(v) < 11500: return seed
        if cond == "early" and i is not None and .12 < i / n < .3 and max(v) < 11500: return seed
    raise ValueError(cond)


@functools.lru_cache(None)
def hero():
    """The line the film keeps coming back to: Nora's supply over three months, dipping under 5,000 about two thirds of the way."""
    ctrl = [8300, 8750, 8050, 8500, 7600, 7950, 7050, 7350, 6450, 5750, 4720, 5250, 5950, 6450]; R = random.Random(11); out = []
    for i in range(92):
        f = i / 91 * (len(ctrl) - 1); a = int(min(f, len(ctrl) - 2)); u = f - a; u = u * u * (3 - 2 * u)
        out.append(ctrl[a] + (ctrl[a + 1] - ctrl[a]) * u + (R.random() - .5) * 330 * (0 if i == 0 else 1))
    return tuple(out)


def chart(img, box, series=(), level=None, level_k=1.0, ymax=11000.0, ymin=0.0, axes=True, level_color=REDC, dots=()):
    """Lines on axes. series: [(values, colour, k, width[, span])]: each line is drawn as far as k (0 to 1) and spans the first `span`
    of the width (default 1). level: a flat dashed line at that value, drawn as far as level_k. dots: [(fx, value, colour, r)].
    Returns (X, Y): X(f) the pixel of a fraction of the width, Y(v) the pixel of a value."""
    x0, y0, x1, y1 = box
    X = lambda f: x0 + (x1 - x0) * f
    Y = lambda v: y1 - (y1 - y0) * (min(max(v, ymin), ymax) - ymin) / (ymax - ymin)
    with Pen((x0 - 24, y0 - 24, x1 + 24, y1 + 24)).on(img) as p:
        if axes: p.line([(x0, y0), (x0, y1), (x1, y1)], (150, 144, 132), 4)
        if level is not None and level_k > .01:
            xe = X(clamp(level_k)); x = x0
            while x < xe: p.line([(x, Y(level)), (min(x + 26, xe), Y(level))], level_color, 6); x += 42
        for s in series:
            vals, color, k, w = s[:4]; span = s[4] if len(s) > 4 else 1.0; n = len(vals)
            if k <= .004: continue
            f = clamp(k) * (n - 1); m = int(f); pts = [(X(i / (n - 1) * span), Y(vals[i])) for i in range(m + 1)]
            if m < n - 1 and f - m > .01: pts.append((X((m + (f - m)) / (n - 1) * span), Y(vals[m] + (vals[m + 1] - vals[m]) * (f - m))))
            if len(pts) < 2: continue
            p.line(pts, OUT, w + 5); p.line(pts, color, w); e = pts[-1]
            if k < .999: p.ell((e[0] - w * 1.6, e[1] - w * 1.6, e[0] + w * 1.6, e[1] + w * 1.6), color, 3)
        for fx, v, color, r in dots: p.ell((X(fx) - r, Y(v) - r, X(fx) + r, Y(v) + r), color, 4)
    return X, Y


def burst(img, x, y, k, color=REDC, r=90):
    """A small flash of rays where the lines touch; k goes 0 to 1 and it fades."""
    if k <= 0 or k >= 1: return
    with Pen((x - r - 10, y - r - 10, x + r + 10, y + r + 10)).on(img) as p:
        for i in range(10):
            a = i * math.pi / 5 + .3; r0 = r * (.25 + .5 * k); r1 = r * (.5 + .5 * k)
            p.line([(x + math.cos(a) * r0, y + math.sin(a) * r0), (x + math.cos(a) * r1, y + math.sin(a) * r1)], mix(color, (20, 16, 16), k * .7), 7 * (1 - k) + 2)
