"""The places and recurring pictures of this film, drawn once and reused: the classroom and the corridor, the results list, the bell-curve
chart (the film's central diagram), the factories and their permits, the "value over time" chart, a balance, a mountain, small props.
The shares in the bell chart (top 20% A, next 30% B, then C, then D or F) are the paper's own example (End-note 7; see ../research.md);
the class of twenty, Maya's C and Theo's B are the film's example. Nothing else here carries a figure."""
import math
from statistics import NormalDist
import da2
from da2 import *
from cast import *
from kit import *

GOLD, VIOLET, BLUE, CHALK = "#f2c14a", "#a98fd8", "#7fb4e8", "#e4e4d6"
SLOT = (34, 38, 48)


def paste(img, sp, x=0, y=0): img.paste(sp, (x, y), sp)


@static
def ground(kind="ink", dim=1.0):
    """A soft dark ground for a number or a chart. kind: stress (red-brown), cold (blue-grey), calm (green-teal), dawn (warm), ink, gold, violet."""
    c0, c1, gc = {"stress": ("#2c1616", "#0a0506", "#8a3a2a"), "cold": ("#141c2a", "#05070b", "#2a4a6a"), "calm": ("#10262a", "#04090a", "#2a6a62"), "dawn": ("#2c2030", "#07050a", "#a86a3a"),
                  "ink": ("#1a1a1e", "#050506", "#4a4a52"), "gold": ("#2a2212", "#080603", "#8a6a22"), "violet": ("#1e1a30", "#06050a", "#5a4a8a")}[kind]
    return da2._finish(backdrop(c0, c1, glow_at=(960, 500), glow_c=gc, glow_r=880, glow_k=.7), 0, dim)


# ------------------------------------------------------------------ the rooms
BB = (760, 400, 2.0)                                                            # the blackboard: centre x, centre y, scale


@static
def classroom(blur=0, dim=1.0, dark=0.0, board="bell"):
    """The lecture room: a blackboard with a chalk bell curve, the professor's desk, a window. board: bell, blank, or words to chalk up."""
    im = room(wall="#a8b49a", pattern="none", floor="#7a5a3c", rug=None, window=("day", 1420), wainscot="#6e5c44",
              props=[("blackboard", BB[0], {"y": BB[1], "s": BB[2]}), ("desk", 1300, {"s": 1.1}), ("clock", 1190, {"y": 250}), ("bookshelf", 380, {"s": .9})], dark=dark).copy()
    x, y, s = BB
    with Pen((x - 160 * s, y - 100 * s, x + 160 * s, y + 100 * s)).on(im) as p:
        p.rect((x - 156 * s, y - 96 * s, x + 156 * s, y + 96 * s), "#2f3d38", 3)
        if board == "bell":
            pts = [(x + z * 92, y + 140 - 250 * math.exp(-z * z / 2)) for z in [i / 10 - 3 for i in range(61)]]
            p.line([(x - 280, y + 142), (x + 280, y + 142)], CHALK, 3); p.line(pts, CHALK, 5)
            for z in (-1.04, 0, .84): p.line([(x + z * 92, y + 140), (x + z * 92, y + 140 - 250 * math.exp(-z * z / 2))], CHALK, 2.5)
            for z, g in ((-1.8, "F"), (-.5, "C"), (.42, "B"), (1.5, "A")): p.text(x + z * 92, y + 166, g, 30, "serif-bold", CHALK)
        elif board != "blank":
            for i, l in enumerate(board.split("\n")): p.text(x, y - (len(board.split("\n")) - 1) * 55 + i * 110, l, 92, "script", CHALK)
    return da2._finish(im, blur, dim)


@static
def corridor(blur=0, dim=1.0, names=("MAYA",)):
    """The corridor outside: a notice board with the results list on the back wall, a door, a window."""
    im = room(wall="#b9b3a2", pattern="none", floor="#6a6258", rug=None, window=("day", 1450), wainscot="#7a7466", props=[("door", 430, {"s": 1.05}), ("clock", 1180, {"y": 230})]).copy()
    with Pen((730, 200, 1170, 700)).on(im) as p: p.rect((740, 210, 1160, 690), "#8a6238", 5); p.rect((756, 226, 1144, 674), "#a87a48", 3)
    sp = results_sheet(names); sp = sp.resize((int(sp.width * .46), int(sp.height * .46)), Image.LANCZOS); im.paste(sp, (960 - sp.width // 2, 450 - sp.height // 2), sp)
    return da2._finish(im, blur, dim)


# ------------------------------------------------------------------ the results list: a class of twenty, graded on the paper's example curve
RANK_GRADE = ["A"] * 4 + ["B"] * 6 + ["C"] * 7 + ["D", "D", "F"]             # top 20%, next 30%, next 35%, last 15% (inside the paper's ranges)
ROW0, ROWH = 168, 39


@static
def results_sheet(names=("MAYA",)):
    """The list on the wall. Rank 10 is Theo (the last B) and rank 11 is Maya (the first C); other names are grey bars."""
    w, h = 760, 980; p = Pen((0, 0, w, h)); p.rect((3, 3, w - 3, h - 3), "#efe6cf", 3)
    p.text(w / 2, 58, "FINAL GRADES", 46, "old", INKC); p.text(w / 2, 112, "graded on a curve  ·  a class of twenty", 25, "serif-italic", (90, 76, 60)); p.line([(60, 142), (w - 60, 142)], INKC, 2)
    for i, g in enumerate(RANK_GRADE):
        y = ROW0 + i * ROWH; nm = {9: "THEO", 10: "MAYA"}.get(i)
        if nm in names: p.rect((44, y - 2, w - 44, y + ROWH - 6), "#f6d98a" if nm == "MAYA" else "#bfe6dc", 0)
        p.text(92, y + 15, str(i + 1), 24, "sans-bold", (110, 96, 78), "rm")
        if nm in names: p.text(124, y + 15, nm, 26, "sans-bold", INKC, "lm", 3)
        else: p.rbox((124, y + 6, 330 + da2._rnd(i, 7) * 170, y + 24), 8, (176, 164, 140), 0)
        p.rbox((w - 150, y, w - 70, y + ROWH - 8), 8, GRADE_C[g], 2.5); p.text(w - 110, y + 15, g, 25, "serif-bold", OUT)
    return p.image()


# ------------------------------------------------------------------ the bell: the central diagram
BX0, BX1, BTOP, BBASE = 250, 1670, 240, 760
Z0, Z1 = -2.9, 2.9
ZC, ZB, ZA = NormalDist().inv_cdf(.15), NormalDist().inv_cdf(.50), NormalDist().inv_cdf(.80)        # where D/F ends, C ends, B ends
BANDS = [("D/F", Z0, ZC), ("C", ZC, ZB), ("B", ZB, ZA), ("A", ZA, Z1)]
ZDOT = [NormalDist().inv_cdf((i + .5) / 20) for i in range(20)]                                      # twenty students, lowest score first
I_MAYA, I_THEO = 9, 10                                                                               # the top C and the bottom B


def zx(z): return BX0 + (BX1 - BX0) * (z - Z0) / (Z1 - Z0)
def bell_y(z): return BBASE - (BBASE - BTOP) * math.exp(-z * z / 2)
def band_mid(g): a, b = {n: (a, b) for n, a, b in BANDS}[g]; return zx((max(a, -2.2) + min(b, 2.2)) / 2)


def bell(img, ks, line_k=1.0, dots=0.0, names=0.0, tiles=1.0, pct=None, T=0.0):
    """The bell curve cut into grade bands. ks: {grade: 0..1}, how far each band is filled; line_k: how far the curve is drawn;
    dots: how many of the twenty students have arrived (0..1); names: Maya and Theo's dots lit and labelled; pct: {grade: (text, k)} above a band."""
    with Pen((BX0 - 20, BTOP - 20, BX1 + 20, BBASE + 30)).on(img) as p:
        for g, a, b in BANDS:
            k = ks.get(g, 0)
            if k <= .01: continue
            n = max(4, int((b - a) * 14)); zs = [a + (b - a) * i / n for i in range(n + 1)]
            p.poly([(zx(a), BBASE)] + [(zx(z), BBASE - (BBASE - bell_y(z)) * ease(k)) for z in zs] + [(zx(b), BBASE)], mix(SLOT, GRADE_C[g], .25 + .75 * ease(k)), 3)
        n = int(120 * clamp(line_k))
        if n > 1: pts = [(zx(Z0 + (Z1 - Z0) * i / 120), bell_y(Z0 + (Z1 - Z0) * i / 120)) for i in range(n + 1)]; p.line(pts, OUT, 11); p.line(pts, CREAM, 6)
        p.line([(BX0 - 10, BBASE), (BX1 + 10, BBASE)], CREAM, 4)
        for i, z in enumerate(ZDOT):
            kd = clamp(dots * 20 - (19 - i if i > 9 else i) * .9) if dots < 1 else 1
            if kd <= .01: continue
            me = names > .01 and i in (I_MAYA, I_THEO); r = (13 + 9 * names * (1 + .15 * math.sin(T * 5))) if me else 13
            c = (MAYA["top"] if i == I_MAYA else THEO["top"]) if me else (232, 224, 208)
            p.ell((zx(z) - r, BBASE - 34 - r - (1 - ease(kd)) * 40, zx(z) + r, BBASE - 34 + r - (1 - ease(kd)) * 40), c, 3.5)
    for g, a, b in BANDS:
        k = ks.get(g, 0) * tiles
        if k > .01: tile(img, band_mid(g), BBASE + 96, g, .62, 0, k, shadow=5)
    for g, (s, k) in (pct or {}).items():
        if k > .01: big(img, band_mid(g) + (60 if g == "A" else 0), (bell_y(1.25) - 90) if g == "A" else BTOP - 78, s, 92, GRADE_C[g], k, scale=1.3 - .3 * ease(k))
    text(img, BX0, BBASE + 196, "LOWER SCORES", 26, "sans-bold", GREY, "lm", 5); text(img, BX1, BBASE + 196, "HIGHER SCORES", 26, "sans-bold", GREY, "rm", 5)
    with Pen((BX0 + 280, BBASE + 180, BX1 - 300, BBASE + 212)).on(img) as p:
        p.line([(BX0 + 300, BBASE + 196), (BX1 - 330, BBASE + 196)], GREY, 3); p.poly([(BX1 - 310, BBASE + 196), (BX1 - 334, BBASE + 184), (BX1 - 334, BBASE + 208)], GREY, 0, GREY)


# ------------------------------------------------------------------ small props
def heart(img, x, y, r, c=ROSE, w=5, k=1.0):
    if k <= .01: return
    r *= ease(k)
    with Pen((x - r - 10, y - r - 10, x + r + 10, y + r + 10)).on(img) as p:
        p.blob([(x, y + r * .95), (x - r * .95, y - r * .05), (x - r * .88, y - r * .62), (x - r * .45, y - r * .88), (x, y - r * .45), (x + r * .45, y - r * .88), (x + r * .88, y - r * .62), (x + r * .95, y - r * .05)], c, w, n=5)
        p.ell((x - r * .62, y - r * .6, x - r * .3, y - r * .3), lite(c, 1.3), 0)


def money(img, x, y, r=46, k=1.0, rot=0):
    if k > .01: place(img, coin(r, mark="$"), x, y, rot, ease(k) * .4 + .6, 6, clamp(k))


@static
def permit(w=170, h=120):
    """A plain allowance: a slip of paper with a small cloud on it. No real scheme's form is copied."""
    p = Pen((0, 0, w, h)); p.rect((3, 3, w - 3, h - 3), "#e9f0e2", 3); p.text(w / 2, 28, "PERMIT", 22, "sans-bold", (60, 90, 60), "mm", 4)
    for dx, dy, r in ((-24, 12, 20), (0, 2, 26), (26, 12, 20)): p.ell((w / 2 + dx - r, 70 + dy - r, w / 2 + dx + r, 70 + dy + r), (150, 156, 164), 0)
    p.rect((w / 2 - 40, 78, w / 2 + 40, 100), (150, 156, 164), 0); return p.image()


def factory(img, x, y, s, T, smoky=1.0, seed=0, color="#5a5660"):
    """A factory, its foot at (x, y); smoky: 0 (a wisp) to 1 (thick smoke)."""
    for i, cx in enumerate((x - 150 * s, x - 70 * s)):
        smoke(img, cx, y - 400 * s, T, n=3 + int(5 * smoky), rise=200 + 160 * smoky, size=24 + 44 * smoky, color=mix("#8a8a94", "#3a3640", smoky), seed=seed + i, drift=60)
    with Pen((x - 240 * s, y - 420 * s, x + 240 * s, y + 6)).on(img) as p:
        for cx in (x - 150 * s, x - 70 * s): p.rect((cx - 24 * s, y - 400 * s, cx + 24 * s, y - 150 * s), shade(color, .8), 4); p.rect((cx - 28 * s, y - 410 * s, cx + 28 * s, y - 384 * s), "#8a3a34", 3)
        p.rect((x - 220 * s, y - 190 * s, x + 220 * s, y), color, 5)
        p.poly([(x - 10 * s, y - 190 * s), (x - 10 * s, y - 270 * s), (x + 66 * s, y - 190 * s), (x + 66 * s, y - 270 * s), (x + 142 * s, y - 190 * s), (x + 142 * s, y - 270 * s), (x + 220 * s, y - 190 * s)], shade(color, .85), 4)
        for i in range(4): p.rect((x - 190 * s + i * 100 * s, y - 140 * s, x - 130 * s + i * 100 * s, y - 80 * s), "#f2d08a", 3)
        p.rect((x - 30 * s, y - 70 * s, x + 30 * s, y), shade(color, .6), 3)


def balance(img, x, y, s, tilt):
    """A balance; tilt in degrees, positive: the right pan sinks. Returns the two pans' centres (where to stand things)."""
    a = math.radians(tilt); L = 330 * s; lx, ly = x - L * math.cos(a), y - 230 * s + L * math.sin(a); rx, ry = x + L * math.cos(a), y - 230 * s - L * math.sin(a)
    ry, ly = y - 230 * s + L * math.sin(a), y - 230 * s - L * math.sin(a); c = (190, 176, 150)
    with Pen((x - 480 * s, y - 330 * s, x + 480 * s, y + 250 * s)).on(img) as p:
        p.limb([(x, y - 250 * s), (x, y + 200 * s)], (150, 140, 120), 22 * s, 4); p.rbox((x - 150 * s, y + 190 * s, x + 150 * s, y + 230 * s), 14 * s, (150, 140, 120), 4)
        p.limb([(lx, ly), (rx, ry)], c, 16 * s, 4); p.ell((x - 16 * s, y - 246 * s, x + 16 * s, y - 214 * s), GOLD, 3)
        for px, py in ((lx, ly), (rx, ry)):
            p.line([(px, py), (px - 120 * s, py + 250 * s)], GREY, 3); p.line([(px, py), (px + 120 * s, py + 250 * s)], GREY, 3); p.chord((px - 140 * s, py + 190 * s, px + 140 * s, py + 310 * s), 0, 180, c, 4)
    return (lx, ly + 250 * s), (rx, ry + 250 * s)


def book(img, x, y, s=1.0, k=1.0):
    """An open notebook lying flat, seen from the front."""
    if k <= .01: return
    with Pen((x - 100 * s, y - 50 * s, x + 100 * s, y + 20 * s)).on(img) as p:
        for sg in (-1, 1):
            p.poly([(x, y - 30 * s), (x + sg * 90 * s, y - 42 * s), (x + sg * 94 * s, y + 6 * s), (x, y + 14 * s)], "#f3ead8", 3)
            for i in range(3): p.line([(x + sg * 14 * s, y - 20 * s + i * 11 * s), (x + sg * 78 * s, y - 28 * s + i * 11 * s)], (150, 140, 120), 2)


def medal(img, x, y, s=1.0, rot=0):
    p = Pen((0, 0, 160 * s, 240 * s)); cx = 80 * s
    p.poly([(cx - 40 * s, 4), (cx - 6 * s, 4), (cx + 14 * s, 120 * s), (cx - 20 * s, 120 * s)], "#8a2c2c", 3); p.poly([(cx + 40 * s, 4), (cx + 6 * s, 4), (cx - 14 * s, 120 * s), (cx + 20 * s, 120 * s)], "#3a4a8a", 3)
    p.ell((cx - 58 * s, 110 * s, cx + 58 * s, 226 * s), GOLD, 4); p.ell((cx - 40 * s, 128 * s, cx + 40 * s, 208 * s), None, 3, shade(GOLD, .7)); p.text(cx, 168 * s, "1", 60 * s, "serif-bold", shade(GOLD, .5))
    place(img, p.image(), x, y, rot, 1, 8)


@static
def credit_card():
    """The paper's citation, exactly as its own text gives it. A plain card: no logo, no portrait, no e-mail address."""
    w, h = 1500, 560; p = Pen((0, 0, w, h)); p.rect((3, 3, w - 3, h - 3), "#efe6cf", 4); p.rect((18, 18, w - 18, h - 18), None, 2, (150, 130, 100))
    p.text(w / 2, 70, "A RESEARCH PAPER", 28, "sans-bold", (122, 42, 34), "mm", 10); p.text(w / 2, 150, "Ravi Kashyap", 72, "old", INKC)
    p.line([(w * .3, 205), (w * .7, 205)], (150, 130, 100), 2)
    for i, l in enumerate(("“For Whom the Bell (Curve) Tolls: A to F, Trade Your Grade Based on", "the Net Present Value of Friendships with Financial Incentives”")): p.text(w / 2, 262 + i * 54, l, 34, "serif-bold", INKC)
    p.text(w / 2, 400, "The Journal of Private Equity, 22(3), 64–81", 40, "serif-italic", INKC); p.text(w / 2, 462, "2019", 40, "serif", INKC)
    return p.image()


# ------------------------------------------------------------------ value over time: a sketch after the captions of the paper's Figures 3 and 4
CX0, CX1, CY0, CY1 = 330, 1330, 830, 250                                      # the chart's corners: origin (CX0, CY0), top right (CX1, CY1)
CURVES = {"grade": (lambda u: .86 * math.exp(-3.2 * u), C_C), "friend": (lambda u: .13 * math.exp(1.9 * u), ROSE), "money": (lambda u: .11 * math.exp(1.62 * u), GOLD)}


def cpt(name, u): return (CX0 + (CX1 - CX0) * u, CY0 + (CY1 - CY0) * CURVES[name][0](u))


def axes(img, k=1.0):
    if k <= .01: return
    with Pen((CX0 - 30, CY1 - 50, CX1 + 60, CY0 + 30)).on(img) as p:
        p.line([(CX0, CY1 - 30), (CX0, CY0), (CX1 + 40, CY0)], CREAM, 5)
        p.poly([(CX1 + 56, CY0), (CX1 + 34, CY0 - 12), (CX1 + 34, CY0 + 12)], CREAM, 0, CREAM); p.poly([(CX0, CY1 - 46), (CX0 - 12, CY1 - 24), (CX0 + 12, CY1 - 24)], CREAM, 0, CREAM)
    text(img, CX0 + 30, CY1 - 26, "VALUE", 28, "sans-bold", GREY, "lm", 6, alpha=k); text(img, CX1 + 30, CY0 + 50, "TIME", 28, "sans-bold", GREY, "rm", 6, alpha=k); text(img, CX0, CY0 + 50, "TODAY", 28, "sans-bold", GREY, "lm", 6, alpha=k)


def curve(img, name, k, w=8):
    """One of the three lines, drawn as far as k."""
    if k <= .01: return
    n = max(2, int(60 * clamp(k))); pts = [cpt(name, i / 60) for i in range(n + 1)]; xs = [q[0] for q in pts]; ys = [q[1] for q in pts]
    with Pen((min(xs) - 12, min(ys) - 12, max(xs) + 12, max(ys) + 12)).on(img) as p: p.line(pts, OUT, w + 5); p.line(pts, CURVES[name][1], w)


# ------------------------------------------------------------------ a mountain (the paper's picture of a course, section 4)
@static
def mountain():
    im = exterior(sky="dawn", hills=1, trees="none", n_trees=0, sun=(1500, 560), horizon=940, clouds=3).copy()
    with Pen((0, 0, W, H)).on(im) as p:
        pk = [(260, 950), (700, 520), (860, 600), (1080, 180), (1300, 520), (1420, 470), (1720, 950)]; c = "#3a3448"
        p.poly(pk, c, 5); p.poly([(1080, 180), (1300, 520), (1420, 470), (1720, 950), (1180, 950), (1120, 520)], shade(c, .78), 0); p.poly(pk, None, 5)
        p.poly([(1080, 180), (1000, 330), (1050, 300), (1090, 350), (1130, 300), (1165, 318)], "#e8e4ee", 4)
        p.line(PATH, mix(c, "#f3ead8", .45), 5)
    return im


PATH = [(420, 940), (640, 800), (800, 760), (900, 640), (1010, 560), (1040, 420), (1075, 260)]


def on_path(k):
    k = clamp(k) * (len(PATH) - 1); i = min(int(k), len(PATH) - 2); return along(PATH[i], PATH[i + 1], k - i)


def compass(img, x, y, r, T, k=1.0):
    """A compass whose needle hunts for north and settles."""
    if k <= .01: return
    a = math.radians(-90 + 46 * math.sin(T * 1.7) * math.exp(-.0 * T) * (.35 + .65 * abs(math.sin(T * .43))))
    with Pen((x - r - 16, y - r - 16, x + r + 16, y + r + 16)).on(img) as p:
        p.ell((x - r, y - r, x + r, y + r), "#d9c08c", 6); p.ell((x - r * .86, y - r * .86, x + r * .86, y + r * .86), "#efe6cf", 3)
        for i in range(12): b = i * math.pi / 6; p.line([(x + math.cos(b) * r * .72, y + math.sin(b) * r * .72), (x + math.cos(b) * r * .84, y + math.sin(b) * r * .84)], INKC, 3)
        p.text(x, y - r * .56, "N", r * .2, "serif-bold", INKC)
        n = (x + math.cos(a) * r * .62, y + math.sin(a) * r * .62); s_ = (x - math.cos(a) * r * .5, y - math.sin(a) * r * .5); q = (math.cos(a + math.pi / 2) * r * .08, math.sin(a + math.pi / 2) * r * .08)
        p.poly([n, (x + q[0], y + q[1]), (x - q[0], y - q[1])], "#b3262e", 3); p.poly([s_, (x + q[0], y + q[1]), (x - q[0], y - q[1])], "#4a5560", 3); p.ell((x - 9, y - 9, x + 9, y + 9), GOLD, 3)


def person_icons(img, n, lit, box=(420, 300, 1500, 760), cols=10, on=AMB, off=(70, 74, 86), k=1.0):
    """n small figures in rows; the first `lit` of them are coloured."""
    x0, y0, x1, y1 = box; rows = math.ceil(n / cols); dx = (x1 - x0) / cols; dy = (y1 - y0) / rows; s = min(dx * .42, dy * .37)
    with Pen((x0 - 10, y0 - 10, x1 + 10, y1 + 10)).on(img) as p:
        for i in range(n):
            if i / n > k: break
            cx = x0 + (i % cols + .5) * dx; cy = y0 + (i // cols + .5) * dy; c = on if i < lit else off
            p.ell((cx - s * .34, cy - s, cx + s * .34, cy - s * .32), c, 3); p.rbox((cx - s * .5, cy - s * .24, cx + s * .5, cy + s), s * .3, c, 3)


def swap_arrows(img, x, y, r, k, color=CREAM):
    """Two curved arrows chasing each other round a point: an exchange."""
    if k <= .01: return
    with Pen((x - r - 30, y - r - 30, x + r + 30, y + r + 30)).on(img) as p:
        for a0 in (200, 20):
            a1 = a0 + 140 * ease(k); p.arc((x - r, y - r * .6, x + r, y + r * .6), a0, a1, OUT, 11); p.arc((x - r, y - r * .6, x + r, y + r * .6), a0, a1, color, 6)
            e = math.radians(a1); ex, ey = x + math.cos(e) * r, y + math.sin(e) * r * .6; d = e + math.pi / 2
            p.poly([(ex + math.cos(d) * 26, ey + math.sin(d) * 18), (ex + math.cos(d + 2.5) * 20, ey + math.sin(d + 2.5) * 20), (ex + math.cos(d - 2.5) * 20, ey + math.sin(d - 2.5) * 20)], color, 3)
