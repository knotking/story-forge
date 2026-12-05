"""Things drawn only for this film, on top of the da2 engine: the timing helpers (by line id), burned-in captions, plates of type,
a plain green chip, a line chart, an evidence board with strings, and the sets (diner booth, data hall, harbour skyline)."""
import json, os
from da2 import *
import sfkit
from sfkit import DUR, LINES, TIMING

GREEN, GREEN_D, CREAM, REDC, INKC = "#6fbf3a", "#2f6a2a", "#f3ead8", "#d8423a", (38, 30, 24)

# ------------------------------------------------------------------ time, by the ids in script.json
_script = json.load(open(os.path.join(sfkit.STORY, "film", "script.json"), encoding="utf-8"))
IDS = {l["id"]: i for i, l in enumerate([l for l in _script["lines"] if (l if isinstance(l, str) else l.get("text"))]) if isinstance(l, dict) and l.get("id")}


def S(i): return line(IDS[i])                                   # the second line `i` starts
def E(i): return line_end(IDS[i])                               # ... and ends
def Wd(i, w, nth=0): return word(w, nth, line_no=IDS[i])        # the second a word of that line is spoken
def pop(T, t0, dur=.35): return ease((T - t0) / dur)            # 0 before t0, 1 soon after: how far something has appeared


# ------------------------------------------------------------------ captions and the standing notice (drawn after the camera)
NOTICE = "As of 4 December 2026. Investigations are ongoing; no charges against Nvidia."
SOURCES = "Sources: SEC, Nvidia filings, NYT, WSJ, Bloomberg, CNBC, NBC, Reuters reporting. Not financial advice."


def _chunks(s, width=44):
    """A sentence cut into caption-sized pieces of about equal length, at punctuation where it can."""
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
        cues[-1] = (cues[-1][0], l["end"] + .18, cues[-1][2])
    return cues


CUES = _cues()


@static
def _cap_sprite(s):
    size = 50; f = font(size, "sans-bold"); tw = int(f.getlength(s)); im = Image.new("RGBA", (tw + 80, 96), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 6, tw + 79, 90], 14, fill=(8, 7, 9, 178))
    d.text((40, 48), s, font=f, fill=(255, 255, 255, 255), anchor="lm", stroke_width=3, stroke_fill=(0, 0, 0, 255))
    return im


@static
def _notice_sprite():
    f = font(23, "sans"); tw = int(f.getlength(NOTICE)); im = Image.new("RGBA", (tw + 28, 38), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, tw + 27, 37], 6, fill=(8, 7, 9, 150)); d.text((14, 19), NOTICE, font=f, fill=(226, 218, 200, 235), anchor="lm")
    return im


def overlay(img, T):
    """Captions of the narration and the standing notice, on the finished frame."""
    if T < DUR - 1.0:
        n = _notice_sprite(); img.paste(n, (26, 22), n)
    for a, b, s in CUES:
        if a <= T < b:
            sp = _cap_sprite(s); img.paste(sp, (int(W / 2 - sp.width / 2), 946), sp); break
    return img


# ------------------------------------------------------------------ plates of type
@static
def _plate(rows, bg, border, pad, align, radius):
    """rows: ((text, size, style, colour, track), ...) -> an RGBA box of type."""
    ws = [text_w(r[0], r[1], r[2], r[4]) for r in rows]; hs = [r[1] * 1.32 for r in rows]
    w = int(max(ws) + 2 * pad); h = int(sum(hs) + 2 * pad * .8); p = Pen((0, 0, w, h))
    if bg is not None: p.rbox((2, 2, w - 2, h - 2), radius, bg, 3 if border else 0, border or OUT)
    y = pad * .8
    for r, tw, th in zip(rows, ws, hs):
        x = w / 2 if align == "m" else pad
        p.text(x, y + th / 2, r[0], r[1], r[2], r[3], "mm" if align == "m" else "lm", r[4]); y += th
    return p.image()


def plate(img, x, y, rows, k=1.0, anchor="mm", bg=(14, 12, 13), border=(120, 108, 88), pad=22, align="m", rise=14, radius=10):
    """A dark box of type that fades up into place. rows: a string, or a list of strings or (text, size, style, colour[, track])."""
    if k <= 0.004: return
    if isinstance(rows, str): rows = [rows]
    R = tuple((r, 40, "sans-bold", CREAM, 0) if isinstance(r, str) else (tuple(r) + (0,))[:5] for r in rows)
    put(img, _plate(R, bg, border, pad, align, radius), x, y + (1 - ease(k)) * rise, anchor, alpha=clamp(k))


def big(img, x, y, s, size, color=CREAM, k=1.0, style="old", scale=1.0, anchor="mm"):
    """Large type with a hard shadow."""
    if k <= 0.004: return
    text(img, x + size * .035, y + size * .045, s, size, style, (0, 0, 0), anchor, alpha=.6 * k, scale=scale); text(img, x, y, s, size, style, color, anchor, alpha=k, scale=scale)


def money(v): return "$" + format(int(round(v)), ",")


def backdrop(c0="#0c1512", c1="#050607", glow_at=None, glow_c=GREEN_D):
    return _backdrop(c0, c1, glow_at, glow_c)


@static
def _backdrop(c0, c1, glow_at, glow_c):
    im = vgrad([(0, c0), (1, c1)]).copy(); p = Pen((0, 0, W, H))
    for x in range(0, W, 96): p.line([(x, 0), (x, H)], mix(c0, "#ffffff", .045), 1.5)
    for y in range(0, H, 96): p.line([(0, y), (W, y)], mix(c0, "#ffffff", .045), 1.5)
    sp = p.image(); im.paste(sp, (0, 0), sp)
    if glow_at: glow(im, glow_at[0], glow_at[1], 760, glow_c, .8)
    return im


# ------------------------------------------------------------------ the chip: a plain green chip, no maker's mark
@static
def chip(s=300, label="", body="#23282c", die=GREEN, dead=False):
    p = Pen((0, 0, s, s)); m = s * .12; pin = "#c9a23a" if not dead else "#77736a"; n = 9
    for i in range(n):
        c = m + (s - 2 * m) * (i + .5) / n; r = s * .022
        for box in ((c - r, s * .02, c + r, m + 4), (c - r, s - m - 4, c + r, s * .98), (s * .02, c - r, m + 4, c + r), (s - m - 4, c - r, s * .98, c + r)): p.rect(box, pin, max(1.5, s * .008))
    p.rbox((m, m, s - m, s - m), s * .05, body, max(3, s * .016)); d = die if not dead else "#6a6f68"
    a, b = s * .27, s * .73; p.rbox((a, a, b, b), s * .03, d, max(2.5, s * .012)); p.inside([(a, a), (b, a), (b, b), (a, b)], [([(b - s * .13, a), (b, a), (b, b), (a, b), (a, b - s * .1)], shade(d, .78))]); p.rbox((a, a, b, b), s * .03, None, max(2.5, s * .012))
    for i in range(4):
        q = m + s * .05 + i * s * .035; p.line([(q, a + i * s * .02 + s * .04), (a - s * .02, a + i * s * .02 + s * .04)], shade(d, .6), max(1.5, s * .008)); p.line([(s - q, b - i * s * .02 - s * .04), (b + s * .02, b - i * s * .02 - s * .04)], shade(d, .6), max(1.5, s * .008))
    p.ell((m + s * .04, m + s * .04, m + s * .08, m + s * .08), "#8a8f98", 0)
    if label:
        size = s * .13
        while text_w(label, size, "sans-bold") > (b - a) * .92 and size > 8: size -= 1
        p.text(s / 2, s / 2, label, size, "sans-bold", (16, 28, 12) if not dead else (40, 40, 40))
    return p.image()


def put_chip(img, x, y, s=300, label="", T=0.0, k=1.0, glow_k=.6, dead=False, rot=0):
    """The chip with its glow, breathing a little."""
    if k <= 0.004: return
    if glow_k and not dead: glow(img, x, y, s * 1.5, GREEN, glow_k * k * (.82 + .18 * math.sin(T * 2.2)))
    sp = chip(int(s), label, dead=dead)
    if rot: sp = sp.rotate(rot, resample=Image.BICUBIC, expand=True)
    put(img, sp, x, y, "mm", alpha=clamp(k))


# ------------------------------------------------------------------ a line chart that draws itself
def chart(img, box, pts, k=1.0, color=GREEN, w=8, drop_from=None, drop_color=REDC, head=True):
    """pts: (x, y) in 0..1 of the box (y up). Drawn as far as k. From point index drop_from on, the line is drop_color."""
    x0, y0, x1, y1 = box; P = [(x0 + a * (x1 - x0), y1 - b * (y1 - y0)) for a, b in pts]
    seg = [math.dist(P[i], P[i + 1]) for i in range(len(P) - 1)]; total = sum(seg) * clamp(k); d = 0.0; done = [P[0]]; cols = []; hx, hy = P[0]
    for i, s_ in enumerate(seg):
        if d + s_ <= total: done.append(P[i + 1]); cols.append(i); hx, hy = P[i + 1]
        else:
            f = (total - d) / max(1e-6, s_); hx, hy = (P[i][0] + (P[i + 1][0] - P[i][0]) * f, P[i][1] + (P[i + 1][1] - P[i][1]) * f); done.append((hx, hy)); cols.append(i); break
        d += s_
    with Pen((x0 - 20, y0 - 30, x1 + 30, y1 + 20)).on(img) as p:
        for j in range(len(done) - 1):
            c = drop_color if drop_from is not None and cols[j] >= drop_from else color
            p.line([done[j], done[j + 1]], OUT, w + 6);
        for j in range(len(done) - 1):
            c = drop_color if drop_from is not None and cols[j] >= drop_from else color
            p.line([done[j], done[j + 1]], c, w)
        if head and k > 0: p.ell((hx - 13, hy - 13, hx + 13, hy + 13), "#ffffff", 4)
    return hx, hy


@static
def axes(box, rows=4, color=(70, 86, 78)):
    x0, y0, x1, y1 = box; p = Pen((0, 0, W, H))
    for i in range(rows + 1): y = y1 - (y1 - y0) * i / rows; p.line([(x0, y), (x1, y)], color, 2 if i else 4)
    p.line([(x0, y0), (x0, y1)], color, 4)
    return p.image()


# ------------------------------------------------------------------ the evidence board
@static
def corkboard(dim=1.0, blur=0):
    p = Pen((0, 0, W, H)); c = "#8a6238"; p.rect((0, 0, W, H), c, 0); R = random.Random(4)
    for _ in range(1400):
        x, y, r = R.random() * W, R.random() * H, 2 + R.random() * 5; p.ell((x - r, y - r, x + r, y + r), shade(c, .8 + R.random() * .35), 0)
    f = "#3a2616"
    for box in ((0, 0, W, 34), (0, H - 34, W, H), (0, 0, 34, H), (W - 34, 0, W, H)): p.rect(box, f, 3)
    im = Image.new("RGB", (W, H)); sp = p.image(); im.paste(sp, (0, 0), sp); im = ImageChops.multiply(im, Image.new("RGB", im.size, (170, 160, 165))); glow(im, 960, 420, 1100, "#ffcf8a", .4)
    if blur: im = blurred(im, blur)
    if dim != 1: im = im.point(lambda v: int(v * dim))
    return im


@static
def note(head, lines, w=460, color="#efe6cf", head_color="#7a2a22", size=30, pinned=True, foot="", foot_color=(60, 96, 50)):
    """A paper card for the board: a small tracked heading, then lines of serif (wrapped), an optional foot line, a pin."""
    rows = []
    for l in lines: rows += wrap(l, size, "serif-bold", w - 56)
    frows = wrap(foot, size * .82, "sans-bold", w - 56) if foot else []
    h = int(64 + (34 if head else 0) + len(rows) * size * 1.28 + (len(frows) * size * 1.1 + 16 if frows else 0)); p = Pen((0, 0, w, h + 16))
    p.rect((3, 16, w - 3, h + 13), color, 3); y = 44
    if head: p.text(28, y + 8, head, 21, "sans-bold", head_color, "lm", 3); p.line([(28, y + 28), (w - 28, y + 28)], shade(color, .7), 2); y += 46
    for r in rows: p.text(28, y + size * .5, r, size, "serif-bold", INKC, "lm"); y += size * 1.28
    if frows:
        y += 10
        for r in frows: p.text(28, y + size * .4, r, size * .82, "sans-bold", foot_color, "lm"); y += size * 1.1
    if pinned: p.ell((w / 2 - 13, 3, w / 2 + 13, 29), RED, 3); p.ell((w / 2 - 7, 8, w / 2 - 1, 14), lite(RED, 1.6), 0)
    return p.image()


def string(img, a, b, k=1.0, color="#b3262e", sag=40):
    """A red string from pin a to pin b, drawn as far as k, sagging a little."""
    if k <= 0.01: return
    n = 18; pts = []
    for i in range(int(n * clamp(k)) + 1):
        f = i / n; pts.append((a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f + math.sin(f * math.pi) * sag))
    if len(pts) < 2: return
    xs = [q[0] for q in pts]; ys = [q[1] for q in pts]
    with Pen((min(xs) - 10, min(ys) - 10, max(xs) + 10, max(ys) + 10)).on(img) as p:
        p.line(pts, (40, 12, 12), 7); p.line(pts, color, 4)


def stamp(img, x, y, s, T, t0, size=70, color=RED, rot=-10):
    """A rubber stamp that lands at t0 with a small scale-pop."""
    t = T - t0
    if t < 0: return
    sc = 1 + 1.2 * (1 - ease(t / .16)); sp = stamp_mark(s, color, size).rotate(rot, resample=Image.BICUBIC, expand=True)
    if sc > 1.01: sp = sp.resize((int(sp.width * sc), int(sp.height * sc)), Image.BICUBIC)
    put(img, sp, x, y, "mm", alpha=clamp(t / .1))


@static
def anon_photo(caption="", w=340, h=420):
    """A photograph of nobody in particular: a plain grey head-and-shoulders shape with no features."""
    def draw(p, box):
        x0, y0, x1, y1 = box; cx = (x0 + x1) / 2; bw = x1 - x0; bh = y1 - y0; c = (58, 54, 56)
        p.rect(box, (132, 126, 122), 0); p.ell((cx - bw * .2, y0 + bh * .16, cx + bw * .2, y0 + bh * .58), c, 0)
        p.blob([(cx - bw * .44, y1 + 30), (cx - bw * .4, y0 + bh * .78), (cx - bw * .14, y0 + bh * .64), (cx + bw * .14, y0 + bh * .64), (cx + bw * .4, y0 + bh * .78), (cx + bw * .44, y1 + 30)], c, 0)
        p.rect((x0 - 4, y1, x1 + 4, y1 + 60), "#efe8d6", 0)
    return photo.__wrapped__(draw, caption, w, h, None)


# ------------------------------------------------------------------ sets
@static
def diner():
    """The booth, at night: returns (back, front); the three seated figures go between the two."""
    p = Pen((0, 0, W, H)); wall = "#5a3a30"; p.rect((0, 0, W, H), wall, 0)
    for x in range(0, W, 120): p.line([(x, 0), (x, 640)], shade(wall, .86), 3)
    p.rect((0, 640, W, 700), shade(wall, .6), 3)                                                    # dado rail
    p.rect((0, 700, W, H), "#3a2a26", 0)
    for i in range(-2, 22):                                                                         # checker floor
        for j in range(3):
            if (i + j) % 2 == 0: p.poly([(i * 110 + j * 30, 900 + j * 62), (i * 110 + 110 + j * 30, 900 + j * 62), (i * 110 + 140 + j * 30, 962 + j * 62), (i * 110 + 30 + j * 30, 962 + j * 62)], "#2a2422", 0)
            else: p.poly([(i * 110 + j * 30, 900 + j * 62), (i * 110 + 110 + j * 30, 900 + j * 62), (i * 110 + 140 + j * 30, 962 + j * 62), (i * 110 + 30 + j * 30, 962 + j * 62)], "#8a7a66", 0)
    p.line([(0, 900), (W, 900)], OUT, 4)
    wx0, wy0, wx1, wy1 = 420, 130, 1500, 600; p.rect((wx0 - 16, wy0 - 16, wx1 + 16, wy1 + 16), "#2a1c16", 3)
    im = Image.new("RGB", (W, H)); sp = p.image(); im.paste(sp, (0, 0), sp)
    sky = vgrad([(0, "#0b1226"), (.7, "#1c2a52"), (1, "#3a3a6a")], wx1 - wx0, wy1 - wy0); im.paste(sky, (wx0, wy0))
    q = Pen((0, 0, W, H)); R = random.Random(7)
    for _ in range(40): x, y = wx0 + R.random() * (wx1 - wx0), wy0 + R.random() * 220; q.ell((x - 2, y - 2, x + 2, y + 2), "#dfe6ff", 0)
    for i in range(9):                                                                               # far buildings and a car park
        bx = wx0 + i * 124 + R.random() * 30; bh = 60 + R.random() * 130; q.rect((bx, wy1 - 70 - bh, bx + 96, wy1 - 70), "#0c1020", 0)
        for _ in range(4): x, y = bx + 10 + R.random() * 70, wy1 - 60 - bh + R.random() * (bh - 30); q.rect((x, y, x + 9, y + 12), "#d8a84a", 0)
    q.rect((wx0, wy1 - 70, wx1, wy1), "#10131c", 0)
    for lx in (640, 1240): q.line([(lx, wy1 - 20), (lx, wy1 - 200)], "#0a0a10", 6); q.ell((lx - 14, wy1 - 214, lx + 14, wy1 - 190), "#ffc968", 0)
    for x in (wx0 + (wx1 - wx0) / 3, wx0 + 2 * (wx1 - wx0) / 3): q.rect((x - 8, wy0, x + 8, wy1), "#2a1c16", 2)
    q.rect((wx0, wy0, wx1, wy1), None, 4)
    for bx, s in ((300, 1), (1620, -1)):                                                              # the two benches of the booth, red vinyl
        c = "#8a2a26"; x0, x1 = (bx, bx + 300) if s > 0 else (bx - 300, bx)
        q.rbox((bx - 20 if s > 0 else bx - 90, 470, bx + 90 if s > 0 else bx + 20, 905), 26, c, 4); q.rbox((x0, 752, x1, 812), 14, lite(c, 1.15), 4); q.rect((x0 + 10, 812, x1 - 10, 902), shade(c, .6), 4)
        for yy in range(520, 740, 70): q.line([(bx - 6 if s > 0 else bx - 76, yy), (bx + 76 if s > 0 else bx + 6, yy)], shade(c, .7), 3)
    q.line([(960, 0), (960, 150)], OUT, 5); q.poly([(880, 222), (910, 150), (1010, 150), (1040, 222)], "#b8322a", 4); q.ell((930, 206, 990, 240), "#fff1c4", 3)
    sp = q.image(); im.paste(sp, (0, 0), sp); glow(im, 640, wy1 - 202, 150, "#f29a3a", .7); glow(im, 1240, wy1 - 202, 150, "#f29a3a", .7)
    im = ImageChops.multiply(im, Image.new("RGB", im.size, (150, 140, 160))); cone(im, 960, 220, 800, 110, 1100, "#ffd9a0", .55); glow(im, 960, 224, 260, "#ffd9a0", .9)
    f = Pen((0, 0, W, H)); t = "#c9b79a"                                                              # the table, in front of their knees
    f.rbox((640, 716, 1280, 746), 10, t, 4); f.rect((930, 746, 990, 890), "#4a4038", 4); f.rbox((860, 884, 1060, 906), 8, "#3a322c", 4)
    for cx in (800, 1010, 1150): f.rbox((cx - 22, 676, cx + 22, 718), 5, "#efe6d6", 3); f.arc((cx + 14, 684, cx + 42, 710), -90, 90, OUT, 4)
    f.poly([(880, 700), (960, 694), (968, 716), (886, 718)], "#f6f0e2", 3); f.rbox((902, 700, 930, 712), 2, GREEN, 2); f.line([(936, 702), (958, 700)], INKC, 2); f.line([(936, 708), (956, 707)], INKC, 2)
    return im, f.image()


@static
def data_hall(blur=0, dim=1.0):
    """A hall of server racks with green lights, seen down the aisle."""
    im = vgrad([(0, "#060a10"), (.6, "#0b1418"), (1, "#05080a")]).copy(); p = Pen((0, 0, W, H)); R = random.Random(11); vx, vy = 960, 470
    p.poly([(0, H), (W, H), (1180, 640), (740, 640)], "#0e171a", 0)
    for i in range(1, 9): xb = W * i / 9; p.line([(740 + 440 * i / 9, 640), (xb + (xb - 960) * .9, H)], "#16242a", 3)
    for side in (-1, 1):
        for i in range(5, -1, -1):
            f0 = 1 - i / 6.4; f1 = 1 - (i + 1) / 6.4; xa = vx + side * (240 + 760 * f0); xb = vx + side * (240 + 760 * f1 + 22 * f1)
            ya0 = vy - 520 * f0; ya1 = vy + 600 * f0; yb0 = vy - 520 * f1; yb1 = vy + 600 * f1
            c = mix("#141c22", "#0a0e12", i / 6); p.poly([(xa, ya0), (xb, yb0), (xb, yb1), (xa, ya1)], c, 3)
            for r in range(13):
                g = (r + .8) / 14; y0 = ya0 + (ya1 - ya0) * g; y1 = yb0 + (yb1 - yb0) * g; p.line([(xa, y0), (xb, y1)], shade(c, .6), 2)
                for j in range(3):
                    if R.random() < .7:
                        u = .2 + j * .26 + R.random() * .08; lx = xa + (xb - xa) * u; ly = y0 + (y1 - y0) * u - 9 * f0; r_ = 2.5 + 3.5 * f0
                        p.ell((lx - r_, ly - r_, lx + r_, ly + r_), GREEN if R.random() < .82 else "#f2b04a", 0)
    for i in range(4): f0 = 1 - i / 4.4; p.rect((vx - 150 * f0, vy - 500 * f0 - 8, vx + 150 * f0, vy - 500 * f0 + 4 * f0 + 2), "#cfe8d8", 0)
    sp = p.image(); im.paste(sp, (0, 0), sp); glow(im, vx, vy, 620, "#2f6a2a", .55); glow(im, vx, 60, 700, "#9fd8b0", .25)
    return _fin(im, blur, dim)


def _fin(im, blur, dim):
    if blur: im = blurred(im, blur)
    if dim != 1: im = im.point(lambda v: int(v * dim))
    return im


@static
def harbour(blur=0, dim=1.0):
    """A city of towers across the water at night; the middle tower is the company's."""
    im = sky_image("night", stars=90, seed=3).copy(); p = Pen((0, 0, W, H)); R = random.Random(21); hz = 720; glows = []
    x = -30
    while x < W:
        bw = 80 + R.random() * 110; bh = 150 + R.random() * 330; c = mix("#0d1424", "#1a2440", R.random())
        if 800 < x + bw / 2 < 1120: x += bw + 6; continue
        p.rect((x, hz - bh, x + bw, hz), c, 2.5)
        for _ in range(int(bh * bw / 2600)):
            wx, wy = x + 8 + R.random() * (bw - 22), hz - bh + 10 + R.random() * (bh - 30); p.rect((wx, wy, wx + 9, wy + 13), "#e0b050" if R.random() < .8 else "#9fd0ff", 0)
        x += bw + 6
    p.rect((850, hz - 540, 1070, hz), "#141e36", 4)
    for r in range(15):
        for cc in range(6):
            if R.random() < .62: p.rect((868 + cc * 33, hz - 520 + r * 33, 888 + cc * 33, hz - 500 + r * 33), "#f2c45a", 0)
    p.poly([(850, hz - 540), (960, hz - 600), (1070, hz - 540)], "#0f1628", 4); p.line([(960, hz - 600), (960, hz - 660)], OUT, 5); glows.append((960, hz - 664, 60, "#ff5a4a", .9))
    p.rect((0, hz, W, H), "#0a1020", 0); p.line([(0, hz), (W, hz)], OUT, 3)
    for j in range(10):
        yy = hz + 14 + j * j * 3.4 + j * 12
        for xx in range(int(R.random() * 220) - 110, W, 200 + j * 26): p.line([(xx, yy), (xx + 60 + j * 12, yy)], "#2a3a6a" if R.random() < .7 else "#b88a3a", 3)
    p.rect((0, 890, W, H), "#07090f", 0); p.line([(0, 890), (W, 890)], OUT, 4)                         # the quay in the foreground
    for xx in range(60, W, 240): p.rect((xx, 850, xx + 16, 890), "#07090f", 3); p.line([(xx + 8, 862), (xx + 248, 862)], "#07090f", 4)
    sp = p.image(); im.paste(sp, (0, 0), sp); glow(im, 960, hz - 280, 520, "#f2b04a", .22)
    for g in glows: glow(im, *g)
    return _fin(im, blur, dim)


@static
def gfx_card(w=900):
    """A graphics card of no particular make: a shroud, two fans, a bracket, a gold edge connector."""
    h = int(w * .46); p = Pen((0, 0, w, h)); p.rect((w * .05, h * .16, w * .97, h * .86), "#17301f", 4)                 # the board
    p.rect((w * .2, h * .86, w * .62, h * .97), "#c9a23a", 3)
    for i in range(18): x = w * .2 + (w * .42) * (i + .5) / 18; p.line([(x, h * .87), (x, h * .96)], shade("#c9a23a", .6), 2)
    p.rect((w * .01, h * .04, w * .06, h * .97), "#9aa0a8", 4)
    for i in range(3): p.rect((w * .022, h * (.2 + i * .2), w * .048, h * (.3 + i * .2)), "#2a2e34", 2)
    p.rbox((w * .09, h * .08, w * .96, h * .8), h * .07, "#2b3036", 5); p.inside([(w * .09, h * .08), (w * .96, h * .08), (w * .96, h * .8), (w * .09, h * .8)], [([(w * .6, h * .08), (w * .96, h * .08), (w * .96, h * .8), (w * .5, h * .8)], shade("#2b3036", .78))]); p.rbox((w * .09, h * .08, w * .96, h * .8), h * .07, None, 5)
    for cx in (w * .31, w * .72):
        r = h * .29; p.ell((cx - r, h * .44 - r, cx + r, h * .44 + r), "#14171a", 4)
        for a in range(0, 360, 40): ca, sa = math.cos(math.radians(a)), math.sin(math.radians(a)); p.line([(cx + ca * r * .2, h * .44 + sa * r * .2), (cx + math.cos(math.radians(a + 28)) * r * .86, h * .44 + math.sin(math.radians(a + 28)) * r * .86)], "#3a4048", h * .05)
        p.ell((cx - r * .2, h * .44 - r * .2, cx + r * .2, h * .44 + r * .2), GREEN, 3)
    p.rect((w * .47, h * .12, w * .56, h * .17), GREEN, 2)
    return p.image()
