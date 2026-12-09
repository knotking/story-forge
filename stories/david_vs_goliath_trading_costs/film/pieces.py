"""The places and recurring pictures of this film, drawn once and reused: the dark grounds, Maya's trading room and its screen, the chart
of her own purchases (the picture that teaches the split), the row of time slots (the picture that teaches working backwards), paper
props (the order ticket, the bill, the paper's first page), the sea and the boat.
The charts are diagrams with no scale: they show the idea, not data. Every number on screen is put there by video.py, from ../research.md."""
import math
import da2
from da2 import *
from cast import *
from kit import *

IMP, TIM = "#f2b04a", "#7fb4e8"                  # amber: market impact (what you did); blue: market timing (what everyone else did)
GOLD, UPC, DOWNC = "#f2c14a", "#58c4b6", "#e8907a"


def paste(img, sp, x=0, y=0): img.paste(sp, (x, y), sp)


@static
def ground(kind="ink", dim=1.0):
    """A soft dark ground for a number or a chart. kind: stress (red-brown), cold (blue-grey), calm (green-teal), dawn (warm), ink, gold."""
    c0, c1, gc = {"stress": ("#2c1616", "#0a0506", "#8a3a2a"), "cold": ("#141c2a", "#05070b", "#2a4a6a"), "calm": ("#10262a", "#04090a", "#2a6a62"),
                  "dawn": ("#2c2030", "#07050a", "#a86a3a"), "ink": ("#1a1a1e", "#050506", "#4a4a52"), "gold": ("#2a2212", "#080603", "#8a6a22")}[kind]
    return da2._finish(backdrop(c0, c1, glow_at=(960, 500), glow_c=gc, glow_r=880, glow_k=.7), 0, dim)


def fill_alpha(img, pts, color, a):
    """A flat translucent shape (the shaded gap on a chart)."""
    if a <= .01 or len(pts) < 3: return
    xs = [q[0] for q in pts]; ys = [q[1] for q in pts]; x0, y0 = int(min(xs)), int(min(ys)); w = int(max(xs)) - x0 + 2; h = int(max(ys)) - y0 + 2
    m = Image.new("L", (w, h), 0); ImageDraw.Draw(m).polygon([(x - x0, y - y0) for x, y in pts], fill=int(255 * clamp(a))); img.paste(rgb(color), (x0, y0), m)


def dashed(p, a, b, color, w=3, dash=20, gap=13, k=1.0):
    L = math.hypot(b[0] - a[0], b[1] - a[1]); n = int(L * clamp(k) / (dash + gap))
    for i in range(n + 1):
        f0 = i * (dash + gap) / L; f1 = min(clamp(k), f0 + dash / L)
        if f1 > f0: p.line([along(a, b, f0), along(a, b, f1)], color, w)


def walk(seed, n, drift=0.0, vol=1.0):
    """A random-looking path that is the same on every frame: n+1 values starting at 0."""
    v = [0.0]
    for i in range(n): v.append(v[-1] + drift + (rnd(seed, i) - .5) * 2 * vol)
    return v


# ------------------------------------------------------------------ Maya's trading room
@static
def trading_room(time="day", blur=0, dim=1.0):
    win = {"day": "city", "dusk": "dusk"}[time]
    return room(wall="#46566a", pattern="stripes", floor="#2e2a30", rug="#2f4a5a", window=(win, 1500), props=[("bookshelf", 300, {"s": 1.05}), ("clock", 760, {"y": 300}), ("lamp", 1810)],
                dark=.15 if time == "day" else .45, blur=blur, dim=dim)


def screen(img, x, y, w, h, T, k=1.0, seed=5, color=UPC, speed=.5, stand=True, drift=.12):
    """A desk monitor with a moving price line; (x, y) is the middle of the glass. k: how far the line has been drawn."""
    with Pen((x - w / 2 - 14, y - h / 2 - 14, x + w / 2 + 14, y + h / 2 + 90)).on(img) as p:
        if stand: p.rect((x - 16, y + h / 2, x + 16, y + h / 2 + 52), "#2a2d36", 3); p.rbox((x - 90, y + h / 2 + 46, x + 90, y + h / 2 + 66), 8, "#2a2d36", 3)
        p.rbox((x - w / 2 - 10, y - h / 2 - 10, x + w / 2 + 10, y + h / 2 + 10), 12, "#22252e", 4); p.rect((x - w / 2, y - h / 2, x + w / 2, y + h / 2), "#0c1420", 2)
        for i in range(1, 4): p.line([(x - w / 2 + 6, y - h / 2 + i * h / 4), (x + w / 2 - 6, y - h / 2 + i * h / 4)], (28, 40, 56), 1.5)
        n = 46; v = walk(seed, n, drift, 1.0); off = T * speed; lo, hi = min(v), max(v); pts = []
        for i in range(int(n * clamp(k)) + 1):
            j = min(n, i); val = v[j] + .8 * math.sin(off * 3 + i * .7) * (i / n)
            pts.append((x - w / 2 + 10 + (w - 20) * i / n, y + h / 2 - 12 - (h - 24) * (val - lo + 1) / (hi - lo + 2)))
        if len(pts) > 1: p.line(pts, color, 4); p.ell((pts[-1][0] - 7, pts[-1][1] - 7, pts[-1][0] + 7, pts[-1][1] + 7), CREAM, 2)


def desk(img, x, y, w=560):
    """Maya's desk from the front, its top at y."""
    with Pen((x - w / 2 - 10, y - 10, x + w / 2 + 10, y + 180)).on(img) as p:
        p.rect((x - w / 2 + 24, y + 20, x - w / 2 + 50, y + 170), "#3a2a20", 3); p.rect((x + w / 2 - 50, y + 20, x + w / 2 - 24, y + 170), "#3a2a20", 3)
        p.rbox((x - w / 2, y, x + w / 2, y + 26), 6, "#6b4a30", 4); p.rect((x - w / 2 + 6, y + 18, x + w / 2 - 6, y + 26), shade("#6b4a30"), 0)


def maya_at_desk(img, T, k=1.0, expr="neutral", arms="hold", line_k=1.0, color=UPC, speed=.5, x=880):
    chibi(img, MAYA, x - 170, 940, h=430, T=T, face=1, expr=expr, arms=arms)
    desk(img, x + 150, 760); screen(img, x + 170, 610, 330, 210, T, line_k, color=color, speed=speed)


# ------------------------------------------------------------------ the chart of her own purchases
LV = [.20, .36, .27, .52, .43, .36, .63, .80]                                    # where each of her eight buys landed, above the price she decided at (a diagram: no scale)
UPS = [i for i in range(len(LV)) if LV[i] > (LV[i - 1] if i else 0)]              # the buys that landed higher than the one before
DOWNS = [i for i in range(len(LV)) if i and LV[i] < LV[i - 1]]
CHART = (330, 250, 1590, 880)


def chart_xy(box=CHART):
    x0, y0, x1, y1 = box; yd = y1 - (y1 - y0) * .2; top = y0 + (y1 - y0) * .06
    xs = [x0 + (x1 - x0) * (.14 + .76 * i / (len(LV) - 1)) for i in range(len(LV))]; ys = [yd - (yd - top) * l for l in LV]
    return xs, ys, yd


def buys(img, box=CHART, T=0.0, dots=8.0, dec=1.0, up=0.0, down=0.0, gap=0.0, axis=1.0, dec_label="THE PRICE WHEN SHE DECIDED", tags=True, plan=0.0):
    """The teaching chart. A dashed line: the price when she decided. Dots: her buys in order, joined by steps. up / down: how far the
    rising jumps (amber: counted as her impact) and the falls (blue: not charged) have been marked, 0 to 1. gap: the shaded shortfall.
    plan: the 'paper plan', every share bought at the decision price (a row of ghost dots on the dashed line)."""
    x0, y0, x1, y1 = box; xs, ys, yd = chart_xy(box); n = len(LV); shown = int(min(n, math.floor(dots + 1e-6)))
    if gap > .01 and shown:
        pts = [(xs[0], yd)]; prev = yd
        for i in range(shown): pts += [(xs[i], prev), (xs[i], ys[i])]; prev = ys[i]
        pts += [(xs[shown - 1] + 60, prev), (xs[shown - 1] + 60, yd)]; fill_alpha(img, pts, DOWNC, .3 * gap)
    with Pen((x0 - 20, y0 - 20, x1 + 20, y1 + 20)).on(img) as p:
        if axis > .01: p.line([(x0, y0 + 10), (x0, y1), (x1, y1)], mix((20, 20, 24), GREY, axis), 3)
        dashed(p, (x0 + 14, yd), (x1 - 10, yd), CREAM, 3.5, k=dec)
        if plan > .01:
            for i in range(n):
                kk = clamp(plan * n - i)
                if kk > 0: r = 13 * ease(kk); p.ell((xs[i] - r, yd - r, xs[i] + r, yd + r), None, 3.5, mix((30, 30, 34), CREAM, .8))
        prev = yd
        for i in range(shown):
            c = (150, 146, 138)
            p.line([(xs[i - 1] if i else xs[0], prev), (xs[i], prev)], c, 4); p.line([(xs[i], prev), (xs[i], ys[i])], c, 4); prev = ys[i]
        prev = yd
        for i in range(shown):                                                                 # the marked jumps, over the grey steps
            if i in UPS:
                kk = clamp(up * len(UPS) - UPS.index(i))
                if kk > 0: e = lerp(prev, ys[i], ease(kk)); p.line([(xs[i], prev), (xs[i], e)], OUT, 15); p.line([(xs[i], prev), (xs[i], e)], IMP, 9)
            elif i in DOWNS:
                kk = clamp(down * len(DOWNS) - DOWNS.index(i))
                if kk > 0: e = lerp(prev, ys[i], ease(kk)); p.line([(xs[i], prev), (xs[i], e)], OUT, 15); p.line([(xs[i], prev), (xs[i], e)], TIM, 9)
            prev = ys[i]
        for i in range(n):
            kk = clamp(dots - i)
            if kk > 0: r = 15 * (1.5 - .5 * ease(kk)) if kk < 1 else 15; p.ell((xs[i] - r, ys[i] - r, xs[i] + r, ys[i] + r), CREAM, 4)
    if tags:
        if axis > .5: text(img, x0 - 14, y0 + 24, "PRICE", 26, "sans-bold", GREY, "rm", 4, alpha=axis); text(img, x1, y1 + 34, "TIME", 26, "sans-bold", GREY, "rm", 4, alpha=axis)
        if dec > .6 and dec_label: text(img, x1 - 16, yd + 34, dec_label, 28, "sans-bold", CREAM, "rm", 3, alpha=clamp(dec * 2.5 - 1.5))


# ------------------------------------------------------------------ the row of time slots
SLOTS = (240, 420, 1680, 700)


def slot_box(i, n, box=SLOTS):
    x0, y0, x1, y1 = box; w = (x1 - x0) / n; return (x0 + i * w + 9, y0, x0 + (i + 1) * w - 9, y1)


def slots(img, n, state, fill=None, box=SLOTS, k=1.0, nums=False):
    """n time slots in a row. state(i): 'dim', 'lit' (being solved now), 'done' (already solved). fill(i): 0..1, how many shares are bought
    in the slot (a bar from the floor of the box), or None. k: how many of the boxes have appeared (0 to 1)."""
    with Pen((box[0] - 14, box[1] - 14, box[2] + 14, box[3] + 14)).on(img) as p:
        for i in range(n):
            kk = clamp(k * n - i)
            if kk <= 0: continue
            x0, y0, x1, y1 = slot_box(i, n, box); st = state(i) if callable(state) else state
            edge = {"dim": (96, 96, 104), "lit": IMP, "done": UPC}[st]; bg = {"dim": (24, 25, 30), "lit": (58, 44, 20), "done": (18, 42, 42)}[st]
            p.rbox((x0, lerp(y1, y0, ease(kk)), x1, y1), 12, bg, 5 if st != "dim" else 3, edge)
            f = fill(i) if fill else None
            if f and kk >= 1:
                c = {"dim": (120, 116, 108), "lit": IMP, "done": UPC}[st]; top = y1 - 12 - (y1 - y0 - 24) * clamp(f)
                p.rbox((x0 + 14, top, x1 - 14, y1 - 12), 6, c, 3)


def bells(img, box=SLOTS, k=1.0, a="OPENING BELL", b="CLOSING BELL"):
    text(img, box[0] + 6, box[3] + 44, a, 26, "sans-bold", GREY, "lm", 4, alpha=k); text(img, box[2] - 6, box[3] + 44, b, 26, "sans-bold", GREY, "rm", 4, alpha=k)


# ------------------------------------------------------------------ paper props
@static
def ticket(lines, head="ORDER TICKET", w=720, color="#f1e7cc", foot=""):
    h = 150 + len(lines) * 84 + (60 if foot else 0); p = Pen((0, 0, w, h)); p.rbox((3, 3, w - 3, h - 3), 10, color, 4)
    p.rect((3, 3, w - 3, 86), "#2f6f7a", 4); p.text(w / 2, 46, head, 40, "sans-bold", "#f3ead8", "mm", 10)
    for i in range(14): p.ell((w * (i + .5) / 14 - 7, h - 12, w * (i + .5) / 14 + 7, h + 6), (40, 32, 26), 0)
    y = 140
    for s, size, style in lines: p.text(w / 2, y, s, size, style, INKC, "mm", 2 if style == "sans-bold" else 0); y += 84
    if foot: p.text(w / 2, y - 6, foot, 26, "serif-italic", (96, 84, 70), "mm")
    return p.image()


@static
def bill(rows, title="THE BILL", w=600, foot="", h=None):
    """A till receipt. rows: (left, right, colour or None)."""
    h = h or 190 + len(rows) * 92 + (70 if foot else 0); p = Pen((0, 0, w, h + 30)); pts = [(4, 4), (w - 4, 4), (w - 4, h)]
    z = 16
    for i in range(z, -1, -1): pts.append((4 + (w - 8) * i / z, h + (22 if i % 2 else 0)))
    p.poly(pts, "#f4efe2", 4); p.text(w / 2, 62, title, 52, "old", INKC, "mm", 4); dashed(p, (30, 118), (w - 30, 118), (120, 110, 100), 3, 12, 9)
    y = 176
    for left, right, c in rows:
        p.text(36, y, left, 31, "sans-bold", c or INKC, "lm", 1); p.text(w - 36, y, right, 34, "mono", c or INKC, "rm"); y += 92
    if foot: dashed(p, (30, y - 34), (w - 30, y - 34), (120, 110, 100), 3, 12, 9); p.text(w / 2, y + 12, foot, 28, "serif-italic", (96, 84, 70), "mm")
    return p.image()


TITLE_ROWS = ["David vs Goliath", "(You against the Markets),", "A Dynamic Programming Approach", "to Separate the Impact and Timing", "of Trading Costs"]


@static
def paper_page(w=700, h=930):
    """The paper as a plain drawn page (not a copy of the journal's layout): its title, its author, where it was published."""
    p = Pen((0, 0, w, h)); p.rect((3, 3, w - 3, h - 3), "#f3eee0", 4)
    p.text(w / 2, 62, "PHYSICA A · 545 (2020) 122848", 22, "sans-bold", (110, 100, 90), "mm", 4); p.line([(50, 96), (w - 50, 96)], (150, 140, 128), 2)
    y = 160
    for i, r in enumerate(TITLE_ROWS): p.text(w / 2, y, r, 44 if i == 0 else 31, "serif-bold", INKC, "mm"); y += 60 if i == 0 else 46
    p.text(w / 2, y + 30, "Ravi Kashyap", 36, "serif-italic", INKC, "mm"); y += 100
    da2._greek(p, 60, y, w - 60, h - 60, 21, 3)
    return p.image()


# ------------------------------------------------------------------ the sea
@static
def sea_base(sky="storm"):
    im = exterior(sky=sky, hills=0, n_trees=0, clouds=4, sea=True, seed=3, horizon=560).copy(); return im


def waves(img, T, y0=600, rows=6, color=(26, 44, 70), k=1.0, amp=1.0):
    with Pen((0, y0 - 60, W, H)).on(img) as p:
        for r in range(rows):
            y = y0 + r * (H - y0) / rows; a = (10 + r * 7) * amp; c = mix(color, (10, 16, 30), r / rows * .5); pts = [(-20, H + 10)]
            for x in range(-20, W + 60, 40): pts.append((x, y + a * math.sin(x / (120 + r * 30) + T * (1.2 + r * .15) + r * 1.7) + a * .4 * math.sin(x / 47 + T * 2.1 + r)))
            pts.append((W + 20, H + 10)); p.poly(pts, c, 3)


def boat(img, x, y, s, T, wake=0.0):
    """A small sailing boat with one figure in it, rocking. wake: 0 to 1, the waves it makes itself (amber)."""
    rock = math.sin(T * 1.2) * 4; y = y + math.sin(T * 1.2 + .8) * 8 * s
    if wake > .01:
        with Pen((x - 560 * s, y - 30 * s, x + 40 * s, y + 150 * s)).on(img) as p:
            for i in range(4):
                kk = clamp(wake * 4 - i)
                if kk > 0:
                    d = (90 + i * 110) * s; e = .5 + .5 * math.sin(T * 3 - i)
                    p.arc((x - 80 * s - d, y + 20 * s - d * .16, x - 80 * s + d * .2, y + 20 * s + d * .16 + 40 * s), 60, 180, mix(IMP, (30, 30, 40), .15 + i * .15 + .1 * e), 6 * s * kk)
    p = Pen((x - 190 * s, y - 330 * s, x + 190 * s, y + 70 * s))
    p.line([(x - 10 * s, y - 10 * s), (x - 10 * s, y - 300 * s)], "#3a2a20", 9 * s)
    p.poly([(x, y - 290 * s), (x + 130 * s, y - 60 * s), (x, y - 60 * s)], "#f3ead8", 4); p.poly([(x - 20 * s, y - 250 * s), (x - 100 * s, y - 60 * s), (x - 20 * s, y - 60 * s)], IMP, 4)
    p.ell((x + 46 * s, y - 104 * s, x + 74 * s, y - 76 * s), MAYA["skin"], 3); p.rbox((x + 40 * s, y - 78 * s, x + 80 * s, y - 16 * s), 10 * s, MAYA["top"], 3); p.ell((x + 50 * s, y - 116 * s, x + 70 * s, y - 98 * s), MAYA["hair"], 3)
    p.blob([(x - 170 * s, y - 34 * s), (x + 176 * s, y - 34 * s), (x + 120 * s, y + 44 * s), (x - 120 * s, y + 44 * s)], "#7a4a30", 5, n=3); p.line([(x - 150 * s, y - 10 * s), (x + 156 * s, y - 10 * s)], shade("#7a4a30", .7), 5 * s)
    p.rotate(rock, x, y); p.onto(img)


# ------------------------------------------------------------------ small pictures
def footprint(p, x, y, s, rot, color, w=3):
    c, sn = math.cos(rot), math.sin(rot)
    def R(a, b): return (x + (a * c - b * sn) * s, y + (a * sn + b * c) * s)
    sole = [R(a, b) for a, b in ((-12, -26), (0, -34), (12, -26), (14, -6), (8, 8), (-8, 8), (-14, -6))]; heel = [R(a, b) for a, b in ((-9, 16), (9, 16), (10, 30), (0, 36), (-10, 30))]
    p.blob(sole, color, w, n=4); p.blob(heel, color, w, n=4)


def footprints(img, pts, k, color=IMP, s=1.0, glow_k=.5):
    """A trail of footprints along pts (x, y, direction in radians), appearing in turn as k goes to 1."""
    n = len(pts)
    for i, (x, y, r) in enumerate(pts):
        if clamp(k * n - i) > .3 and glow_k: glow(img, x, y, 70 * s, color, glow_k * clamp(k * n - i))
    with Pen((min(q[0] for q in pts) - 80, min(q[1] for q in pts) - 80, max(q[0] for q in pts) + 80, max(q[1] for q in pts) + 80)).on(img) as p:
        for i, (x, y, r) in enumerate(pts):
            if clamp(k * n - i) > .3: footprint(p, x, y, s, r, color)


def person_icon(p, cx, cy, s, c, w=3):
    p.ell((cx - s * .34, cy - s, cx + s * .34, cy - s * .32), c, w); p.rbox((cx - s * .5, cy - s * .24, cx + s * .5, cy + s), s * .3, c, w)


def blocks(img, n, state, box=(300, 470, 1620, 610), label=None):
    """Her order as n blocks of shares in a row. state(i): 'bought' (ticked, grey), 'now', 'pending', each optionally with '+' (charged: amber)."""
    x0, y0, x1, y1 = box; w = (x1 - x0) / n
    with Pen((x0 - 10, y0 - 10, x1 + 10, y1 + 10)).on(img) as p:
        for i in range(n):
            st = state(i); hot = st.endswith("+"); st = st.rstrip("+"); bx = (x0 + i * w + 8, y0, x0 + (i + 1) * w - 8, y1)
            if st == "bought": p.rbox(bx, 10, (52, 54, 60), 3, (96, 96, 104)); cx, cy = (bx[0] + bx[2]) / 2, (y0 + y1) / 2; p.line([(cx - 20, cy), (cx - 6, cy + 16), (cx + 22, cy - 16)], (150, 150, 156), 6)
            else: p.rbox(bx, 10, IMP if hot else (30, 32, 40), 5 if st == "now" else 3, CREAM if st == "now" else ((96, 96, 104) if not hot else OUT))
