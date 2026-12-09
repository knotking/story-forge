"""Things drawn only for this film, on top of the da2 engine (the helpers are the ones stories/why_we_meditate uses): timing by line id
(S, E, Wd), plates of type, soft dark backdrops, a pinboard with cards and string, arrows, stat() (one number, what it counts and where the
paper says it) and bars(). The people are in cast.py; the diagrams are in pieces.py; the shots are in video.py."""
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


# ------------------------------------------------------------------ numbers that teach: one number, its unit, its year, its source
def stat(img, T, t0, num, unit, src="", color=AMB, x=960, y=430, size=250, head=None, head_color=None, unit_size=46, w=1500):
    """A big number that pops in at t0 with what it counts under it (one or two lines) and, small, who measured it and when."""
    t = T - t0
    if head: plate(img, x, y - size * .62 - 40, [SM(head, head_color or CREAM, 8, 30)], pop(T, t0 - .5, .4), bg=None)
    if t < 0: return
    k = clamp(t / .22); sc = 1.45 - .45 * ease(k) + .04 * math.sin(clamp((t - .22) / .3) * math.pi)
    while text_w(num, size, "old") > w and size > 80: size -= 10
    text(img, x + size * .03, y + size * .04, num, size, "old", (0, 0, 0), "mm", alpha=.6 * k, scale=sc); text(img, x, y, num, size, "old", color, "mm", alpha=k, scale=sc)
    rows = [unit] if isinstance(unit, str) else list(unit); yy = y + size * .58 + 24
    for i, r in enumerate(rows): text(img, x, yy + i * unit_size * 1.3, r, unit_size, "sans-bold", CREAM, "mm", 2, alpha=ease((t - .3 - i * .15) / .4))
    if src: text(img, x, yy + len(rows) * unit_size * 1.3 + 26, src, 30, "serif-italic", GREY, "mm", alpha=ease((t - .6) / .5) * .95)


def source(img, s, k=1.0, y=1012, x=960):
    """Who measured it and when, small at the foot."""
    if k > .01: text(img, x, y, s, 30, "serif-italic", GREY, "mm", alpha=clamp(k) * .95)


def bars(img, items, ks, box=(360, 300, 1560, 800), vmax=None, fmt="{:g}%", colors=None, label_size=30, value_size=44, gap=.38, base=True):
    """Vertical bars. items: [(label, value)]; ks: how far each bar has grown (0 to 1), a list or one number. The value sits on each bar."""
    x0, y0, x1, y1 = box; n = len(items); vmax = vmax or max(v for _, v in items) * 1.12; bw = (x1 - x0) / (n + (n - 1) * gap)
    if not isinstance(ks, (list, tuple)): ks = [ks] * n
    with Pen((x0 - 20, y0 - 20, x1 + 20, y1 + 20)).on(img) as p:
        if base: p.line([(x0 - 10, y1), (x1 + 10, y1)], GREY, 3)
        for i, ((lab_, v), k) in enumerate(zip(items, ks)):
            if k <= .01: continue
            bx = x0 + i * bw * (1 + gap); h = (y1 - y0) * v / vmax * ease(k); c = (colors[i] if colors else AMB)
            p.rect((bx, y1 - h, bx + bw, y1), c, 4); p.rect((bx + bw * .72, y1 - h + 3, bx + bw - 3, y1 - 2), shade(c, .78), 0)
    for i, ((lab_, v), k) in enumerate(zip(items, ks)):
        if k <= .01: continue
        bx = x0 + i * bw * (1 + gap) + bw / 2; h = (y1 - y0) * v / vmax * ease(k)
        text(img, bx, y1 - h - value_size * .8, fmt.format(v), value_size, "sans-bold", CREAM, "mm", alpha=clamp(k * 2 - .8))
        for j, l in enumerate(str(lab_).split("\n")): text(img, bx, y1 + 34 + j * label_size * 1.2, l, label_size, "sans-bold", GREY, "mm", 1, alpha=clamp(k * 2))


def chip(img, s, color, k=1.0, x=110, y=84):
    """A small coloured label in the top left: which benefit bucket or which option this shot belongs to."""
    if k <= .01: return
    tw = text_w(s, 28, "sans-bold", 6); sp = _chip(s, tuple(rgb(color)), int(tw)); put(img, sp, x - (1 - ease(k)) * 30, y, "lm", alpha=clamp(k))


@static
def _chip(s, color, tw):
    p = Pen((0, 0, tw + 74, 60)); p.rbox((3, 3, tw + 71, 57), 27, (14, 12, 13), 3, color); p.ell((18, 20, 38, 40), color, 0); p.text(50, 30, s, 28, "sans-bold", color, "lm", 6); return p.image()
