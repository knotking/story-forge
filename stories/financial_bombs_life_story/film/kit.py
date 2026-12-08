"""Things drawn only for this film, on top of the da2 engine: timing by line id, burned-in captions and the standing notice, plates
of type, the evidence board with its pinned chart, a trading floor, and the small props (a statement, a jar, barrels, a bank, a
plain chip, a ballot box, an office chair, a columned building). No logos, no flags, no likenesses of real people.

THE CHART is a sketch. Only its labelled points are figures from ../research.md; the line between them is drawn to be consistent
with the day moves the research gives (30 Oct about -2%, 5 Nov -4.4%, the week to 20 Nov -8.6%, 20 Nov -3.7%, November -3.0%,
4 Dec about -1.5%), and the paper says so on screen."""
import json, os, re
from da2 import *
import sfkit
from sfkit import DUR, LINES

CREAM, DOWN, UP, GOLD, INKC, GREY = "#f3ead8", "#e0483c", "#7fcf9a", "#f2b04a", (38, 30, 24), (190, 182, 166)
MINUS = "−"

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


# ------------------------------------------------------------------ captions and the standing notice (drawn after the camera)
NOTICE = "Facts as of 7 December 2026  ·  A report of what happened, not advice"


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
        cues[-1] = (cues[-1][0], l["end"] + .45, cues[-1][2])
    return cues


CUES = _cues()


@static
def _cap_sprite(s):
    f = font(46, "sans-bold"); tw = int(f.getlength(s)); im = Image.new("RGBA", (tw + 80, 92), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 6, tw + 79, 86], 14, fill=(8, 7, 9, 190))
    d.text((40, 46), s, font=f, fill=(255, 255, 255, 255), anchor="lm", stroke_width=3, stroke_fill=(0, 0, 0, 255))
    return im


@static
def _notice_sprite():
    f = font(23, "sans"); tw = int(f.getlength(NOTICE)); im = Image.new("RGBA", (tw + 28, 38), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, tw + 27, 37], 6, fill=(8, 7, 9, 160)); d.text((14, 19), NOTICE, font=f, fill=(226, 218, 200, 235), anchor="lm")
    return im


def overlay(img, T):
    """Captions of the narration and the standing notice, on the finished frame."""
    if .6 < T < DUR - 1.0:
        n = _notice_sprite(); img.paste(n, (26, 22), n)
    for a, b, s in CUES:
        if a <= T < b:
            sp = _cap_sprite(s); img.paste(sp, (int(W / 2 - sp.width / 2), 958), sp); break
    return img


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


SM = lambda s, c=CREAM, tr=4, size=26: (s, size, "sans-bold", c, tr)       # a small tracked heading row for a plate
SF = lambda s, size=36, c=CREAM: (s, size, "serif-bold", c)                # a serif row
BG = lambda s, c=CREAM, size=130: (s, size, "old", c)                      # a big figure


def big(img, x, y, s, size, color=CREAM, k=1.0, style="old", scale=1.0, anchor="mm"):
    if k <= 0.004: return
    text(img, x + size * .035, y + size * .045, s, size, style, (0, 0, 0), anchor, alpha=.6 * k, scale=scale); text(img, x, y, s, size, style, color, anchor, alpha=k, scale=scale)


def _fin(im, blur, dim):
    if blur: im = blurred(im, blur)
    if dim != 1: im = im.point(lambda v: int(v * dim))
    return im


@static
def backdrop(c0="#141a24", c1="#050607", glow_at=None, glow_c="#2a3a52"):
    im = vgrad([(0, c0), (1, c1)]).copy(); p = Pen((0, 0, W, H))
    for x in range(0, W, 96): p.line([(x, 0), (x, H)], mix(c0, "#ffffff", .045), 1.5)
    for y in range(0, H, 96): p.line([(0, y), (W, y)], mix(c0, "#ffffff", .045), 1.5)
    sp = p.image(); im.paste(sp, (0, 0), sp)
    if glow_at: glow(im, glow_at[0], glow_at[1], 760, glow_c, .8)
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
def note(head, lines, w=460, color="#efe6cf", head_color="#7a2a22", size=30, pinned=True, foot="", foot_color=(60, 96, 50)):
    """A paper card for the board: a small tracked heading, lines of serif (wrapped), an optional foot line, a pin."""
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


def stamp(img, x, y, s, T, t0, size=70, color=RED, rot=-10):
    """A rubber stamp that lands at t0 with a small scale-pop."""
    t = T - t0
    if t < 0: return
    sc = 1 + 1.2 * (1 - ease(t / .16)); sp = stamp_mark(s, color, size).rotate(rot, resample=Image.BICUBIC, expand=True)
    if sc > 1.01: sp = sp.resize((int(sp.width * sc), int(sp.height * sc)), Image.BICUBIC)
    put(img, sp, x, y, "mm", alpha=clamp(t / .1))


# ------------------------------------------------------------------ the chart pinned to the board
# (day counted from 6 October, percent below the record close). Marked days are data; the rest is a consistent sketch.
PATH = [(0, 0), (1, -.9), (8, -1.6), (15, -.9), (23, -1.3), (24, -3.2), (29, -3.0), (30, -7.3), (35, -5.6), (38, -3.3), (42, -5.5), (44, -8.2),
        (45, -11.6), (49, -9.0), (55, -6.1), (58, -5.3), (59, -6.7)]
D_REC, D_OCT30, D_NOV5, D_LOW, D_DEC4 = 0, 24, 30, 45, 59
PAPER_BOX = (70, 96, 1250, 880)                                   # the chart paper on the board
PLOT = (215, 330, 1180, 770)                                      # the plot inside it: y0 is the record (0%), y1 is -14%


def cxy(day, pct): return PLOT[0] + (PLOT[2] - PLOT[0]) * day / 59.0, PLOT[1] + (PLOT[3] - PLOT[1]) * (-pct) / 14.0


def path_at(day):
    """The sketch's value on a (fractional) day."""
    for (d0, v0), (d1, v1) in zip(PATH, PATH[1:]):
        if d0 <= day <= d1: return v0 + (v1 - v0) * (day - d0) / max(1e-6, d1 - d0)
    return PATH[-1][1] if day > 0 else 0.0


@static
def chart_paper():
    x0, y0, x1, y1 = PAPER_BOX; p = Pen((0, 0, W, H)); p.rect((x0, y0, x1, y1), "#efe6cf", 3.5)
    p.text(x0 + 40, y0 + 48, "S&P 500  ·  PERCENT BELOW ITS 6 OCTOBER 2026 RECORD CLOSE", 27, "sans-bold", INKC, "lm", 2)
    p.line([(x0 + 40, y0 + 78), (x1 - 40, y0 + 78)], shade("#efe6cf", .7), 2)
    for pct, lab in ((0, "RECORD"), (-5, MINUS + "5%"), (-10, MINUS + "10%")):
        _, y = cxy(0, pct); p.line([(PLOT[0], y), (PLOT[2] + 30, y)], (150, 138, 118) if pct else (90, 80, 66), 2 if pct else 3); p.text(PLOT[0] - 14, y, lab, 22, "sans-bold", (96, 84, 70), "rm")
    p.line([(PLOT[0], PLOT[1] - 10), (PLOT[0], PLOT[3])], (90, 80, 66), 3)
    p.text(x0 + 40, y1 - 34, "A sketch: only the labelled points are reported figures. The line between them is drawn, not data.", 21, "serif-italic", (96, 84, 70), "lm")
    for px in (x0 + 60, x1 - 60): p.ell((px - 13, y0 - 10, px + 13, y0 + 16), RED, 3); p.ell((px - 7, y0 - 5, px - 1, y0 + 1), lite(RED, 1.6), 0)
    return p.image()


# label: (day, date, detail, colour, placement) ; placement "top" hangs the label in the band above the plot with a leader line
MARKS = [(D_REC, "6 OCT", "record close", INKC, "top-l"), (D_OCT30, "30 OCT", "about " + MINUS + "2% that day", (150, 40, 34), "top"),
         (D_NOV5, "5 NOV", MINUS + "4.4% that day", (150, 40, 34), "left"), (D_LOW, "20 NOV", "6,910.39  ·  " + MINUS + "11.6%", (150, 40, 34), "left"),
         (D_DEC4, "4 DEC", "+5.55% from the low", (40, 104, 62), "top-r")]


def chart(img, day, since=None, T=0.0):
    """The paper, the line as far as `day`, and the labels of the marked days reached. `since`: when each label's day was reached is
    not tracked; labels simply appear with the line."""
    sp = chart_paper(); img.paste(sp, (0, 0), sp)
    pts = [cxy(d, v) for d, v in PATH if d <= day]
    if day < PATH[-1][0] and day > 0: pts.append(cxy(day, path_at(day)))
    with Pen((PLOT[0] - 30, PLOT[1] - 150, PLOT[2] + 60, PLOT[3] + 60)).on(img) as p:
        for d, date, detail, col, where in MARKS:
            if d > day + .01: continue
            x, y = cxy(d, path_at(d))
            if where.startswith("top"):
                ly = PLOT[1] - 96; p.line([(x, y - 14), (x, ly + 62)], (120, 108, 90), 2)
                an = {"top-l": "lm", "top": "mm", "top-r": "rm"}[where]; tx = x - 8 if where == "top-l" else x + 22 if where == "top-r" else x
                p.text(tx, ly, date, 30, "sans-bold", INKC, an, 1); p.text(tx, ly + 36, detail, 25, "serif-bold", col, an)
            else:
                p.text(x - 26, y + 8, date, 30, "sans-bold", INKC, "rm", 1); p.text(x - 26, y + 44, detail, 25, "serif-bold", col, "rm")
        if len(pts) > 1: p.line(pts, OUT, 12); p.line(pts, "#c0392f", 7)
        for d, *_ in MARKS:
            if d <= day + .01: x, y = cxy(d, path_at(d)); p.ell((x - 11, y - 11, x + 11, y + 11), "#f6efdc", 4)
        hx, hy = pts[-1]; r = 9 + 2 * math.sin(T * 5); p.ell((hx - r, hy - r, hx + r, hy + r), "#c0392f", 3)


# ------------------------------------------------------------------ the trading floor
@static
def trading_floor(red=.75, seed=3, blur=0, dim=1.0):
    """A dark hall: a board of anonymous price cells (no names) on the back wall, rows of desks with lit screens."""
    im = vgrad([(0, "#0a0d16"), (.62, "#111827"), (1, "#07080c")]).copy(); p = Pen((0, 0, W, H)); R = random.Random(seed)
    bx0, by0, bx1, by1 = 250, 120, 1670, 560; p.rect((bx0 - 18, by0 - 18, bx1 + 18, by1 + 18), "#1c2030", 4); p.rect((bx0, by0, bx1, by1), "#07090f", 3)
    cols, rows = 12, 6; cw = (bx1 - bx0) / cols; ch = (by1 - by0) / rows
    for r in range(rows):
        for c in range(cols):
            x, y = bx0 + c * cw, by0 + r * ch; dn = R.random() < red; col = DOWN if dn else UP
            p.rect((x + 8, y + 12, x + cw * .42, y + 24), (70, 78, 98), 0); p.rect((x + 8, y + 34, x + cw * .3, y + 42), (48, 54, 70), 0)
            tx, ty = x + cw * .74, y + ch * .5; s = 11
            p.poly([(tx - s, ty - s * .6), (tx + s, ty - s * .6), (tx, ty + s)] if dn else [(tx - s, ty + s * .6), (tx + s, ty + s * .6), (tx, ty - s)], col, 0)
            p.rect((x + 8, y + ch - 20, x + 8 + (cw - 20) * (.25 + R.random() * .7), y + ch - 12), shade(col, .7), 0)
    for c in range(1, cols): p.line([(bx0 + c * cw, by0), (bx0 + c * cw, by1)], "#141826", 2)
    for r in range(1, rows): p.line([(bx0, by0 + r * ch), (bx1, by0 + r * ch)], "#141826", 2)
    p.poly([(0, H), (W, H), (1500, 640), (420, 640)], "#0c0f18", 0); p.line([(0, 640), (W, 640)], OUT, 3)
    for row, (y, s) in enumerate(((700, .7), (790, .9), (900, 1.15))):                                       # desks with screens
        n = 7 - row
        for i in range(n):
            x = 140 + (W - 280) * (i + .5) / n + (R.random() - .5) * 40; w_ = 150 * s; h_ = 86 * s
            p.rect((x - w_ * .7, y, x + w_ * .7, y + 26 * s), "#161a26", 3); p.rect((x - w_ * .4, y - h_, x + w_ * .4, y - 8), "#0a0c12", 3)
            p.rect((x - w_ * .4 + 6, y - h_ + 6, x + w_ * .4 - 6, y - 14), mix("#10202c", DOWN if R.random() < red else UP, .32), 0)
    sp = p.image(); im.paste(sp, (0, 0), sp); glow(im, 960, 340, 900, DOWN if red > .5 else UP, .22); glow(im, 960, 60, 700, "#9fb8e0", .18)
    return _fin(im, blur, dim)


# ------------------------------------------------------------------ small props (RGBA sprites)
@static
def statement(w=620, h=800):
    """Walt's fund statement: a heading, greeked rows, a small falling line. The only figure on it is the one the film reports."""
    p = Pen((0, 0, w, h)); c = "#f1ead6"; p.rect((3, 3, w - 3, h - 3), c, 3.5); p.rect((3, 3, w - 3, 96), "#2f4a5a", 3.5)
    p.text(w / 2, 50, "INDEX FUND STATEMENT", 34, "sans-bold", CREAM, "mm", 3)
    p.text(40, 140, "S&P 500 index fund", 32, "serif-bold", INKC, "lm"); p.text(40, 184, "20 November 2026", 26, "serif", INKC, "lm")
    p.line([(40, 214), (w - 40, 214)], shade(c, .7), 2)
    bx = (40, 240, w - 40, 500); p.rect(bx, "#e6dcc2", 2.5); pts = []
    for d, v in PATH:
        if d <= D_LOW: pts.append((bx[0] + 24 + (bx[2] - bx[0] - 48) * d / 45.0, bx[1] + 34 + (bx[3] - bx[1] - 70) * (-v) / 11.6))
    p.line(pts, OUT, 9); p.line(pts, "#c0392f", 5); p.ell((pts[-1][0] - 9, pts[-1][1] - 9, pts[-1][0] + 9, pts[-1][1] + 9), "#c0392f", 3)
    p.text(40, 536, "Since the 6 October record:", 26, "serif", INKC, "lm"); p.text(40, 578, "about " + MINUS + "11.6%", 38, "sans-bold", (170, 40, 34), "lm")
    R = random.Random(9)
    for i in range(6):
        y = 630 + i * 27; p.line([(40, y), (40 + (w - 220) * (.5 + R.random() * .5), y)], (150, 140, 124), 3); p.line([(w - 130, y), (w - 40, y)], (150, 140, 124), 3)
    return p.image()


@static
def jar(w=360, h=460, label="INDEX FUND"):
    p = Pen((0, 0, w, h)); g = (190, 214, 220)
    p.rbox((30, 70, w - 30, h - 6), 44, mix(g, "#6b4524", .55), 5); p.rbox((60, 18, w - 60, 78), 12, "#8a8478", 5)
    R = random.Random(2)
    for i in range(26):                                                                   # coins already inside
        x = 70 + R.random() * (w - 190); y = h - 60 - (i // 5) * 26 - R.random() * 10; p.ell((x, y, x + 54, y + 24), "#c9a23a", 3)
    p.rect((64, 190, w - 64, 262), "#efe6cf", 3); p.text(w / 2, 226, label, 30, "sans-bold", INKC, "mm", 2)
    p.line([(54, 110), (54, h - 60)], (230, 240, 240), 5)
    return p.image()


@static
def company_list(w=560, h=860):
    """The index as a paper list: numbered rows of anonymous companies (bars, no names)."""
    p = Pen((0, 0, w, h)); c = "#f1ead6"; p.rect((3, 3, w - 3, h - 3), c, 3.5); p.text(w / 2, 56, "THE INDEX", 40, "old", INKC, "mm")
    p.text(w / 2, 100, "A LIST OF COMPANIES", 20, "sans-bold", (110, 96, 80), "mm", 5); p.line([(34, 126), (w - 34, 126)], INKC, 3); R = random.Random(6)
    for i in range(21):
        y = 158 + i * 33; p.text(60, y, str(i + 1), 20, "mono", (110, 96, 80), "rm"); p.line([(78, y), (78 + (w - 150) * (.35 + R.random() * .6), y)], (120, 108, 92), 8)
    p.text(w / 2, h - 30, ". . .", 30, "serif-bold", (110, 96, 80), "mm")
    return p.image()


@static
def barrel(h=300, color="#3a5560"):
    w = int(h * .68); p = Pen((0, 0, w, h)); p.rbox((6, 6, w - 6, h - 6), 16, color, 5)
    p.inside([(6, 6), (w - 6, 6), (w - 6, h - 6), (6, h - 6)], [([(w * .62, 0), (w, 0), (w, h), (w * .62, h)], shade(color, .72))])
    for f in (.3, .68): p.line([(6, h * f), (w - 6, h * f)], OUT, 5); p.line([(8, h * f + 7), (w - 8, h * f + 7)], shade(color, .6), 3)
    p.rbox((6, 6, w - 6, h - 6), 16, None, 5); p.ell((w * .2, 16, w * .38, 30), shade(color, .5), 2.5)
    return p.image()


@static
def chip(s=300, body="#23282c", die="#8f98a4"):
    """A plain chip of no particular make: no mark, no colours of any maker."""
    p = Pen((0, 0, s, s)); m = s * .12; n = 9
    for i in range(n):
        c = m + (s - 2 * m) * (i + .5) / n; r = s * .022
        for box in ((c - r, s * .02, c + r, m + 4), (c - r, s - m - 4, c + r, s * .98), (s * .02, c - r, m + 4, c + r), (s - m - 4, c - r, s * .98, c + r)): p.rect(box, "#c9a23a", max(1.5, s * .008))
    p.rbox((m, m, s - m, s - m), s * .05, body, max(3, s * .016)); a, b = s * .27, s * .73
    p.rbox((a, a, b, b), s * .03, die, max(2.5, s * .012)); p.inside([(a, a), (b, a), (b, b), (a, b)], [([(b - s * .13, a), (b, a), (b, b), (a, b), (a, b - s * .1)], shade(die, .78))]); p.rbox((a, a, b, b), s * .03, None, max(2.5, s * .012))
    p.ell((m + s * .04, m + s * .04, m + s * .08, m + s * .08), "#8a8f98", 0)
    return p.image()


@static
def ballot_box(w=420, h=400):
    """A plain ballot box and a folded paper: grey and cream only."""
    p = Pen((0, 0, w, h)); c = "#8a8f98"; p.poly([(30, 150), (w - 30, 150), (w - 60, 96), (60, 96)], lite(c, 1.15), 4.5); p.rect((30, 150, w - 30, h - 8), c, 4.5)
    p.inside([(30, 150), (w - 30, 150), (w - 30, h - 8), (30, h - 8)], [([(w * .66, 150), (w, 150), (w, h), (w * .66, h)], shade(c, .75))]); p.rect((30, 150, w - 30, h - 8), None, 4.5)
    p.rbox((w * .3, 114, w * .7, 128), 5, OUT, 0); p.poly([(w * .4, 118), (w * .44, 14), (w * .64, 22), (w * .6, 118)], "#f1ead6", 4)
    p.line([(w * .47, 44), (w * .58, 48)], (120, 108, 92), 4); p.line([(w * .46, 66), (w * .58, 70)], (120, 108, 92), 4)
    p.rect((w * .3, 210, w * .7, 300), "#f1ead6", 3); p.text(w / 2, 255, "BALLOTS", 28, "sans-bold", INKC, "mm", 3)
    return p.image()


@static
def office_chair(h=420, color="#2a2630"):
    w = int(h * .7); p = Pen((0, 0, w, h)); cx = w / 2
    p.rbox((cx - w * .34, 8, cx + w * .34, h * .52), 34, color, 5); p.inside([(cx - w * .34, 8), (cx + w * .34, 8), (cx + w * .34, h * .52), (cx - w * .34, h * .52)], [([(cx + w * .1, 0), (w, 0), (w, h), (cx + w * .1, h)], shade(color, .7))]); p.rbox((cx - w * .34, 8, cx + w * .34, h * .52), 34, None, 5)
    p.rect((cx - 12, h * .52, cx + 12, h * .62), shade(color, .6), 4); p.rbox((cx - w * .42, h * .6, cx + w * .42, h * .7), 14, lite(color, 1.25), 5)
    for s in (-1, 1): p.limb([(cx + s * w * .42, h * .64), (cx + s * w * .46, h * .5), (cx + s * w * .34, h * .46)], shade(color, .8), 14, 3)
    p.rect((cx - 9, h * .7, cx + 9, h * .88), "#5a5660", 4)
    for s in (-1, -.4, .4, 1): p.limb([(cx, h * .88), (cx + s * w * .42, h * .95)], "#3a3640", 12, 3); p.ell((cx + s * w * .42 - 11, h * .94, cx + s * w * .42 + 11, h * .94 + 22), OUT, 0)
    return p.image()


@static
def columned(w=900, h=560, color="#161c2e", sign="", lit="#f2c45a", windows=True):
    """A columned public building at night, of no particular city: steps, columns, a pediment; an optional plain sign."""
    p = Pen((0, 0, w, h)); c = color
    p.poly([(w * .04, h * .3), (w * .5, 8), (w * .96, h * .3)], lite(c, 1.25), 5); p.rect((w * .06, h * .3, w * .94, h * .4), lite(c, 1.4), 5)
    p.rect((w * .09, h * .4, w * .91, h * .86), shade(c, .8), 5)
    if windows:
        for i in range(6): x = w * (.165 + i * .134); p.rect((x - 22, h * .5, x + 22, h * .74), lit, 3)
    for i in range(7): x = w * (.1 + i * .134); p.rect((x - 20, h * .4, x + 20, h * .86), lite(c, 1.55), 4.5); p.line([(x + 10, h * .41), (x + 10, h * .85)], c, 5)
    for i, f in enumerate((.86, .905, .95)): p.rect((w * (.06 - i * .025), h * f, w * (.94 + i * .025), h * (f + .05)), lite(c, 1.3 - i * .08), 4)
    if sign:
        size = 40
        while text_w(sign, size, "serif-bold", 6) > w * .8 and size > 14: size -= 2
        p.text(w / 2, h * .35, sign, size, "serif-bold", (226, 214, 186), "mm", 6)
    return p.image()


@static
def night_city(seed=5, blur=0, dim=1.0):
    """A plain night sky with a low dark skyline, for the bank and the Federal Reserve shots."""
    im = sky_image("night", stars=70, seed=seed).copy(); p = Pen((0, 0, W, H)); R = random.Random(seed); x = -20
    while x < W:
        bw = 90 + R.random() * 120; bh = 120 + R.random() * 240; p.rect((x, 800 - bh, x + bw, 800), mix("#0a0f1c", "#141c30", R.random()), 2.5)
        for _ in range(int(bh * bw / 5200)): wx, wy = x + 8 + R.random() * (bw - 22), 800 - bh + 10 + R.random() * (bh - 30); p.rect((wx, wy, wx + 9, wy + 13), "#b08a40", 0)
        x += bw + 5
    p.rect((0, 800, W, H), "#0a0c14", 0); p.line([(0, 800), (W, 800)], OUT, 4)
    sp = p.image(); im.paste(sp, (0, 0), sp)
    return _fin(im, blur, dim)


@static
def calendar_page(month="DEC", day="9", w=300, h=340, mark=None):
    p = Pen((0, 0, w, h)); p.rbox((4, 4, w - 4, h - 4), 12, "#f1ead6", 4.5); p.rbox((4, 4, w - 4, 96), 12, "#8a2c2c", 4.5); p.rect((4, 60, w - 4, 96), "#8a2c2c", 0); p.line([(4, 96), (w - 4, 96)], OUT, 4.5)
    p.text(w / 2, 52, month, 44, "sans-bold", CREAM, "mm", 6); size = 170
    while text_w(day, size, "old") > w - 50: size -= 8
    p.text(w / 2, 214, day, size, "old", INKC, "mm")
    for x in (w * .28, w * .72): p.rbox((x - 9, -4, x + 9, 34), 6, "#5a5660", 3)
    return p.image()


# ------------------------------------------------------------------ bars
def weight_bar(img, box, kind, hi=0.0, k=1.0, T=0.0):
    """A fund as one long bar cut into its holdings. kind "size": ten big blocks are 37% of the bar, then ever thinner slivers;
    kind "equal": slivers all alike, with the first 2.7% of the bar marked as the ten largest. Only the 37% and the 2.7% are figures;
    the widths of the single blocks are drawn, not data. hi: 0..1, how
    strongly the ten largest are lit."""
    x0, y0, x1, y1 = box; Wd_ = x1 - x0
    with Pen((x0 - 8, y0 - 8, x1 + 8, y1 + 8)).on(img) as p:
        p.rect(box, "#3c4658", 4)
        if kind == "size":
            ws = [.062, .055, .05, .044, .037, .033, .027, .023, .021, .018]; x = x0
            for i, f in enumerate(ws):
                p.rect((x, y0, x + Wd_ * f, y1), mix("#6a7890", GOLD, hi), 2.5); x += Wd_ * f
            f = .012
            while x < x1 - 2:
                w_ = max(2.2, Wd_ * f); p.line([(x, y0), (x, y1)], OUT, 1.6); x += w_; f *= .965
        else:
            n = 185                                                                 # 500 lines would be a grey smear: every sliver is the same width
            for i in range(1, n): x = x0 + Wd_ * i / n; p.line([(x, y0), (x, y1)], OUT, 1.4)
            p.rect((x0, y0, x0 + Wd_ * .027, y1), mix("#6a7890", GOLD, hi), 2.5)
        p.rect(box, None, 4)


def column(img, x, y0, h, w, color, k=1.0, down=True):
    """A bar from the baseline y0, growing down (a fall) or up (a rise) to h px."""
    hh = h * ease(k)
    if hh < 2: return
    with Pen((x - w / 2 - 6, y0 - (0 if down else hh) - 6, x + w / 2 + 6, y0 + (hh if down else 0) + 6)).on(img) as p:
        box = (x - w / 2, y0, x + w / 2, y0 + hh) if down else (x - w / 2, y0 - hh, x + w / 2, y0)
        p.rect(box, color, 4.5); p.inside([(box[0], box[1]), (box[2], box[1]), (box[2], box[3]), (box[0], box[3])], [([(x + w * .18, box[1]), (box[2], box[1]), (box[2], box[3]), (x + w * .18, box[3])], shade(color, .75))]); p.rect(box, None, 4.5)
