"""The places and recurring pictures of this film, drawn once and reused: the trading floor at night, grounds for numbers, the seesaw
(a bet and its hedge), the limit gauge, alarm bells, the court, a plain office tower (no logo), the tightrope, the glass castle, the
scales, a timeline. Nothing here carries a fact: every figure and name on screen is put there by video.py, from ../research.md."""
import math
import da2
from da2 import *
from cast import *
from kit import *

GOLD, BLUE, GLASS = "#f2c14a", "#7fb4e8", "#9fd0e8"


def paste(img, sp, x=0, y=0): img.paste(sp, (x, y), sp)


@static
def ground(kind="ink", dim=1.0):
    c0, c1, gc = {"red": ("#2c1616", "#0a0506", "#8a3a2a"), "cold": ("#141c2a", "#05070b", "#2a4a6a"), "calm": ("#10262a", "#04090a", "#2a6a62"),
                  "dawn": ("#2c2030", "#07050a", "#a86a3a"), "ink": ("#1a1a1e", "#050506", "#4a4a52"), "gold": ("#2a2212", "#080603", "#8a6a22")}[kind]
    return da2._finish(backdrop(c0, c1, glow_at=(960, 500), glow_c=gc, glow_r=880, glow_k=.7), 0, dim)


# ------------------------------------------------------------------ the trading floor
def _desk(p, x, y, s, glows, lit=True, hot=False):
    top = "#3a3f4c"; p.rect((x - 170 * s, y - 96 * s, x + 170 * s, y - 76 * s), top, 3); p.rect((x - 150 * s, y - 76 * s, x - 132 * s, y), shade(top, .7), 3); p.rect((x + 132 * s, y - 76 * s, x + 150 * s, y), shade(top, .7), 3)
    for i, mx in enumerate((-78, 78)):
        c = ("#ffd9a0" if hot else ("#8fe0c8", "#9fc8ff")[i]) if lit else "#20242e"
        p.rect((x + (mx - 6) * s, y - 122 * s, x + (mx + 6) * s, y - 96 * s), "#22252d", 2); p.rbox((x + (mx - 66) * s, y - 214 * s, x + (mx + 66) * s, y - 118 * s), 6 * s, "#15171d", 3); p.rect((x + (mx - 58) * s, y - 206 * s, x + (mx + 58) * s, y - 126 * s), c, 0)
        if lit:
            R = random.Random(int(x * 7 + mx + y)); pts = [(x + (mx - 52 + j * 13) * s, y - (166 + (R.random() - .5) * 56) * s) for j in range(9)]
            p.line(pts, shade(c, .45), max(2, 3 * s)); glows.append((x + mx * s, y - 166 * s, 150 * s, c, .32 if not hot else .6))


@static
def floor_set(blur=0, dim=1.0, hot=True, empty=False):
    """A bank's trading floor at night: rows of desks with lit screens, tall windows on a dark city. hot: one desk lit warm (the one being read)."""
    p = Pen((0, 0, W, H)); glows = []; wall = "#1c2434"; p.rect((0, 0, W, H), wall, 0)
    for i in range(5):                                                        # tall windows on the night city
        x0 = 90 + i * 360; p.rect((x0, 110, x0 + 300, 560), "#0b1020", 4); R = random.Random(i + 3)
        for b in range(5):
            bx = x0 + 8 + b * 58; bh = 120 + R.random() * 250; p.rect((bx, 556 - bh, bx + 50, 556), "#121a30", 0)
            for wy in range(int(556 - bh) + 12, 540, 26):
                for wx in (bx + 8, bx + 28):
                    if R.random() < .3: p.rect((wx, wy, wx + 10, wy + 12), "#f2c14a", 0)
        p.line([(x0 + 150, 110), (x0 + 150, 560)], OUT, 4)
    for i in range(4): p.rbox((200 + i * 420, 40, 460 + i * 420, 58), 8, "#cfd8e8", 3)   # strip lights
    p.rect((0, 640, W, H), "#252a36", 0); p.line([(0, 640), (W, 640)], OUT, 4)
    for i in range(-4, 24): p.line([(960 + (i * 120 - 960) * .8, 640), (960 + (i * 120 - 960) * 2.2, H)], "#1e222c", 3)
    for x in (260, 610, 960, 1310, 1660): _desk(p, x, 720, .62, glows, lit=not empty)
    for x in (330, 760, 1190, 1620): _desk(p, x, 960, 1.0, glows, lit=not empty or x == 1190, hot=hot and x == 1190)
    im = da2._pen_to_rgb(p)
    for gx, gy, gr, gc, gk in glows: glow(im, gx, gy, gr, gc, gk)
    return da2._finish(im, blur, dim)


@static
def office(blur=0, dim=1.0, dark=0.0):
    return room(wall="#8f98a6", pattern="none", floor="#4f525c", rug=None, window=("city", 520), props=[("desk", 1180, {"s": 1.25, "color": "#4a4f5c"}), ("cabinet", 1620, {"color": "#5a606c"}), ("clock", 960, {"y": 300})], blur=blur, dim=dim, dark=dark)


@static
def archive(blur=0, dim=1.0):
    """The middle office: filing cabinets and shelves of records."""
    return room(wall="#7f8794", pattern="stripes", floor="#4a4c54", rug=None, window=None, props=[("cabinet", 380, {"color": "#5a606c"}), ("cabinet", 620, {"color": "#6a707c"}), ("bookshelf", 1560, {"color": "#4a4f5c"}), ("desk", 1160, {"color": "#4a4f5c"}), ("clock", 960, {"y": 300})], dark=.25, blur=blur, dim=dim)


@static
def classroom(blur=0, dim=1.0):
    return room(wall="#c9b98a", pattern="none", floor="#8a6a48", rug=None, window=("day", 1500), props=[("blackboard", 800), ("bookshelf", 330), ("globe", 1250)], blur=blur, dim=dim)


@static
def court(blur=0, dim=1.0):
    """A plain courtroom: a high bench under one light, three dark judges' chairs. No emblem, no flag."""
    im = stage(cx=960, floor_y=880, spread=560, bg="#0e0c10", floor="#1a1518").copy()
    with Pen((300, 360, 1620, 900)).on(im) as p:
        for x in (700, 960, 1220): p.rbox((x - 70, 380, x + 70, 620), 20, "#2a1d18", 4)
        p.rect((360, 560, 1560, 840), "#5a3d28", 5); p.rect((340, 530, 1580, 566), "#6b4a30", 5)
        for x in (520, 960, 1400): p.rect((x - 150, 610, x + 150, 800), shade("#5a3d28", .82), 3)
    return da2._finish(im, blur, dim)


# ------------------------------------------------------------------ a bet and its hedge: the seesaw
def _rot(pt, c, a): x, y = pt[0] - c[0], pt[1] - c[1]; return (c[0] + x * math.cos(a) - y * math.sin(a), c[1] + x * math.sin(a) + y * math.cos(a))


def seesaw(img, cx, cy, tilt=0.0, left=None, right=None, half=520, k=1.0):
    """A plank on a pivot at (cx, cy); tilt in degrees (positive: the left end goes down). left/right: a block standing on that end:
    dict(label, sub, w, h, color, ghost (a dashed empty outline: a thing that is not really there), drop (0..1, how far it has landed), alpha)."""
    a = math.radians(-tilt); c = (cx, cy); blocks = []
    with Pen((cx - half - 260, cy - 620, cx + half + 260, cy + 190)).on(img) as p:
        p.poly([(cx, cy + 6), (cx - 70, cy + 150), (cx + 70, cy + 150)], "#5a606c", 5); p.poly([(cx, cy + 6), (cx + 70, cy + 150), (cx + 22, cy + 150)], shade("#5a606c", .75), 0); p.poly([(cx, cy + 6), (cx - 70, cy + 150), (cx + 70, cy + 150)], None, 5)
        p.line([(cx - half - 200, cy + 152), (cx + half + 200, cy + 152)], GREY, 4)
        for sg, b in ((-1, left), (1, right)):
            if not b or b.get("alpha", 1) <= .02: continue
            w, h = b.get("w", 220), b.get("h", 200); bx = cx + sg * (half - w / 2 - 20); d = (1 - ease(b.get("drop", 1))) * 420
            pts = [_rot(q, c, a) for q in ((bx - w / 2, cy - 14 - h - d), (bx + w / 2, cy - 14 - h - d), (bx + w / 2, cy - 14 - d), (bx - w / 2, cy - 14 - d))]
            if b.get("ghost"):
                for i in range(4):
                    p0, p1 = pts[i], pts[(i + 1) % 4]; n = max(4, int(math.dist(p0, p1) / 26))
                    for j in range(n):
                        if j % 2 == 0: p.line([along(p0, p1, j / n), along(p0, p1, (j + 1) / n)], b.get("color", GREY), 5)
            else:
                col = b.get("color", AMB); p.poly(pts, col, 5); p.poly([along(pts[0], pts[1], .72), pts[1], pts[2], along(pts[3], pts[2], .72)], shade(col, .78), 0); p.poly(pts, None, 5)
            blocks.append((b, _rot((bx, cy - 14 - h / 2 - d), c, a)))
        pl = [_rot(q, c, a) for q in ((cx - half, cy - 14), (cx + half, cy - 14), (cx + half, cy + 8), (cx - half, cy + 8))]; p.poly(pl, "#8a6238", 5)
        p.ell((cx - 16, cy - 20, cx + 16, cy + 12), "#3a3f4c", 4)
    for b, (tx, ty) in blocks:
        col = (30, 24, 20) if not b.get("ghost") else rgb(b.get("color", GREY)); al = b.get("alpha", 1)
        text(img, tx, ty - (18 if b.get("sub") else 0), b["label"], b.get("size", 40), "sans-bold", col, "mm", 2, alpha=al)
        if b.get("sub"): text(img, tx, ty + 28, b["sub"], 26, "sans-bold", col, "mm", 1, alpha=al * .9)


# ------------------------------------------------------------------ the limit
def gauge(img, x, y, w, h, level, limit=.42, label="RISK LIMIT", k=1.0, lk=1.0):
    """An upright tank of money at risk. limit: where the ceiling sits (0..1 of the height); level: how full (may pass the ceiling)."""
    lv = clamp(level, 0, 1.0) * ease(k); yl = y - h * limit; over = lv > limit + .005
    with Pen((x - w / 2 - 20, y - h - 20, x + w / 2 + 260, y + 20)).on(img) as p:
        p.rbox((x - w / 2, y - h, x + w / 2, y), 14, (30, 34, 44), 5)
        if lv > .01: p.rbox((x - w / 2 + 8, y - h * lv + 4, x + w / 2 - 8, y - 8), 8, REDC if over else GREEN, 3)
        if lk > .02:
            for i in range(9): p.line([(x - w / 2 - 14 + i * (w + 60) / 9, yl), (x - w / 2 - 14 + (i + .55) * (w + 60) / 9, yl)], CREAM, 6)
    if lk > .02: text(img, x + w / 2 + 60, yl, label, 34, "sans-bold", CREAM, "lm", 4, alpha=clamp(lk))


def limit_sign(img, x, y, r, k=1.0):
    """A round road-sign shape with the word LIMIT: a picture of the idea, not any country's real sign."""
    if k <= .02: return
    s = 1.4 - .4 * ease(k * 2)
    with Pen((x - r * 1.5, y - r * 1.5, x + r * 1.5, y + r * 3.4)).on(img) as p:
        p.rect((x - r * .08, y + r * .9, x + r * .08, y + r * 3.2), "#6a707c", 4); p.ell((x - r * s, y - r * s, x + r * s, y + r * s), "#f3ead8", 6); p.ell((x - r * s, y - r * s, x + r * s, y + r * s), None, r * .2, REDC)
    text(img, x, y, "LIMIT", r * .46, "sans-bold", (30, 24, 20), "mm", 2, alpha=clamp(k * 2))


def bell(p, x, y, s, c, sw=0.0):
    p.blob([(x - 30 * s + sw, y + 22 * s), (x - 22 * s + sw, y - 10 * s), (x + sw * .4, y - 36 * s), (x + 22 * s + sw, y - 10 * s), (x + 30 * s + sw, y + 22 * s)], c, max(2, 3 * s), n=5); p.ell((x - 7 * s + sw * 1.4, y + 20 * s, x + 7 * s + sw * 1.4, y + 34 * s), shade(c, .7) if isinstance(c, str) else c, max(2, 2.5 * s))


def bells(img, n, lit, T, box=(140, 200, 1000, 900), cols=11, on=AMB, off=(60, 64, 76)):
    x0, y0, x1, y1 = box; rows = math.ceil(n / cols); dx = (x1 - x0) / cols; dy = (y1 - y0) / rows; s = min(dx, dy) / 86
    with Pen((x0 - 20, y0 - 20, x1 + 20, y1 + 20)).on(img) as p:
        for i in range(n):
            cx = x0 + (i % cols + .5) * dx; cy = y0 + (i // cols + .5) * dy; l = i < lit
            bell(p, cx, cy, s, on if l else off, math.sin(T * 24 + i * 1.7) * 3 * s if l and (int(T * 2 + i * .37) % 3 == 0) else 0)


# ------------------------------------------------------------------ a plain tower (the bank, with no logo or sign) and a wall with a gate
def tower(img, x, y, s=1.0, lit=.4, color="#3a4458", seed=2):
    with Pen((x - 130 * s, y - 520 * s, x + 130 * s, y + 6)).on(img) as p:
        p.rect((x - 110 * s, y - 500 * s, x + 110 * s, y), color, 5); p.rect((x + 60 * s, y - 496 * s, x + 107 * s, y - 3), shade(color, .78), 0); R = random.Random(seed)
        for r in range(11):
            for c in range(5):
                wx = x - 92 * s + c * 38 * s; wy = y - 478 * s + r * 40 * s; p.rect((wx, wy, wx + 26 * s, wy + 26 * s), GOLD if R.random() < lit else "#1c2434", 2)
        p.rect((x - 26 * s, y - 44 * s, x + 26 * s, y), "#1c2434", 4)


# ------------------------------------------------------------------ the tightrope
def rope(img, y, xw, sag=46, x0=-20, x1=W + 20):
    pts = []
    for i in range(41):
        x = x0 + (x1 - x0) * i / 40; d = 1 - min(1, abs(x - xw) / 900); pts.append((x, y + sag * d * d))
    with Pen((0, y - 12, W, y + sag + 14)).on(img) as p: p.line(pts, OUT, 11); p.line(pts, "#c9a66a", 6)
    return y + sag


def pole(img, x, y, T, w=330):
    a = math.sin(T * 1.7) * .09
    with Pen((x - w - 12, y - 70, x + w + 12, y + 70)).on(img) as p: p.line([(x - w * math.cos(a), y - w * math.sin(a)), (x + w * math.cos(a), y + w * math.sin(a))], OUT, 12); p.line([(x - w * math.cos(a), y - w * math.sin(a)), (x + w * math.cos(a), y + w * math.sin(a))], "#d8c8a8", 6)


# ------------------------------------------------------------------ rules: stacks of paper, and the glass castle
def stack(img, x, y, n, k=1.0, w=230, c="#efe6cf"):
    m = int(n * clamp(k) + .999)
    with Pen((x - w / 2 - 14, y - n * 13 - 30, x + w / 2 + 14, y + 8)).on(img) as p:
        for i in range(m): o = (rnd(x, i) - .5) * 12; p.rect((x - w / 2 + o, y - (i + 1) * 13, x + w / 2 + o, y - i * 13), c if i % 2 else shade(c, .92), 2.5)
    return y - m * 13


def castle(img, x, y, crack=0.0, s=1.0, k=1.0):
    """Three towers of glass blocks, each taller and more intricate than the last. crack: 0 whole, 1 cracked through."""
    with Pen((x - 520 * s, y - 640 * s, x + 520 * s, y + 10)).on(img) as p:
        for ti, (tx, rows, cols) in enumerate(((-330, 3, 2), (0, 5, 3), (330, 8, 4))):
            kk = clamp(k * 3 - ti)
            if kk <= 0: continue
            bw = 62 * s; bh = 62 * s
            for r in range(int(rows * kk + .999)):
                for c in range(cols):
                    bx = x + tx * s + (c - cols / 2) * bw; by = y - (r + 1) * bh; col = mix(GLASS, "#ffffff", .25 * ((r + c) % 2)); p.rect((bx, by, bx + bw, by + bh), col, 3, (60, 96, 120)); p.line([(bx + 10 * s, by + bh - 12 * s), (bx + bw - 14 * s, by + 10 * s)], "#ffffff", 3)
            if kk >= 1:
                top = y - rows * bh
                for c in range(cols + 1):
                    if c % 2 == 0 or cols < 3: bx = x + tx * s + (c - cols / 2) * bw - 14 * s; p.rect((bx, top - 30 * s, bx + 28 * s, top), GLASS, 3, (60, 96, 120))
        if crack > .01:
            pts = [(x + 300 * s, y - 500 * s), (x + 350 * s, y - 420 * s), (x + 310 * s, y - 330 * s), (x + 372 * s, y - 250 * s), (x + 330 * s, y - 150 * s), (x + 388 * s, y - 70 * s), (x + 350 * s, y)]
            m = max(2, int(len(pts) * clamp(crack) + .999)); p.line(pts[:m], (40, 60, 80), 7); p.line(pts[:m], "#ffffff", 3)
            if crack > .5:
                for a, b in (((x + 350 * s, y - 420 * s), (x + 430 * s, y - 380 * s)), ((x + 372 * s, y - 250 * s), (x + 270 * s, y - 210 * s)), ((x + 330 * s, y - 150 * s), (x + 420 * s, y - 180 * s))): p.line([a, b], (40, 60, 80), 6); p.line([a, b], "#ffffff", 2.5)


# ------------------------------------------------------------------ the scales
def scales(img, cx, cy, tilt, left=("MODELS", BLUE), right=("MORALS", GOLD), arm=330):
    """A balance; tilt in degrees (positive: the left pan sinks)."""
    a = math.radians(tilt); L = (cx - arm * math.cos(a), cy + arm * math.sin(a)); R = (cx + arm * math.cos(a), cy - arm * math.sin(a))
    with Pen((cx - arm - 220, cy - 80, cx + arm + 220, cy + 520)).on(img) as p:
        p.rect((cx - 12, cy, cx + 12, cy + 440), "#8a7a5a", 5); p.poly([(cx - 130, cy + 480), (cx - 60, cy + 430), (cx + 60, cy + 430), (cx + 130, cy + 480)], "#8a7a5a", 5)
        p.line([L, R], OUT, 18); p.line([L, R], "#c9a23a", 10); p.ell((cx - 20, cy - 20, cx + 20, cy + 20), "#c9a23a", 5)
        for (px, py), (lab_, col) in ((L, left), (R, right)):
            for dx in (-110, 110): p.line([(px, py), (px + dx, py + 230)], OUT, 4)
            p.chord((px - 130, py + 170, px + 130, py + 290), 0, 180, col, 5)
    for (px, py), (lab_, col) in ((L, left), (R, right)): text(img, px, py + 340, lab_, 44, "sans-bold", col, "mm", 6)
    return L, R


# ------------------------------------------------------------------ a timeline
def timeline(img, marks, ks, x0=200, x1=1720, y=560, years=(2008, 2021.5), color=AMB, upto=1.0, drop=170):
    """marks: [(year, rows)]; ks: how far each has arrived. Labels alternate above and below the line."""
    X = lambda yr: x0 + (x1 - x0) * (yr - years[0]) / (years[1] - years[0])
    with Pen((x0 - 30, y - 30, x1 + 30, y + 30)).on(img) as p:
        p.rbox((x0, y - 8, x1, y + 8), 8, (40, 44, 56), 3); xe = lerp(x0 + 16, x1, clamp(upto)); p.rbox((x0, y - 8, xe, y + 8), 8, color, 3)
    for i, ((yr, rows), k) in enumerate(zip(marks, ks)):
        if k <= .01: continue
        x = X(yr); up = i % 2 == 0; yy = y - drop if up else y + drop
        with Pen((x - 16, min(y, yy) - 16, x + 16, max(y, yy) + 16)).on(img) as p: p.line([(x, y), (x, lerp(y, yy + (70 if up else -70), ease(k)))], CREAM, 3); p.ell((x - 11, y - 11, x + 11, y + 11), CREAM, 3)
        plate(img, min(max(x, 330), 1590), yy, rows, k, pad=16)


def desk_icon(img, x, y, s=1.0, c="#8fe0c8"):
    with Pen((x - 190 * s, y - 230 * s, x + 190 * s, y + 10)).on(img) as p:
        g = []; _desk(p, x, y, s, g)


def coins(img, x, y, n, k=1.0, s=1.0):
    m = int(n * clamp(k) + .999)
    with Pen((x - 60 * s, y - n * 16 * s - 30, x + 60 * s, y + 20)).on(img) as p:
        for i in range(m): p.ell((x - 46 * s, y - 20 * s - i * 16 * s, x + 46 * s, y + 8 * s - i * 16 * s), GOLD, 3.5)


def scribble(img, x, y, w, h, k=1.0, seed=1, color=GREY):
    """A tangle of line (complexity) that untangles into one straight line as k goes to 1."""
    pts = []
    for i in range(60):
        f = i / 59; tx = x - w / 2 + w * f; ty = y; ang = f * 17 + seed; mx = x + math.cos(ang * 1.3) * w * .42 * math.sin(f * 9 + 1); my = y + math.sin(ang) * h * .5
        pts.append((lerp(mx, tx, ease(k)), lerp(my, ty, ease(k))))
    with Pen((x - w / 2 - 20, y - h / 2 - 20, x + w / 2 + 20, y + h / 2 + 20)).on(img) as p: p.line(pts, OUT, 11); p.line(pts, mix(color, TEAL, ease(k)), 6)
