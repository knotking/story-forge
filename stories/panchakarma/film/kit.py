"""Things drawn only for this film, on top of the da2 engine: timing by line id (S, E, Wd), burned-in captions, plates of type, soft
warm backdrops, a pinboard with cards, arrows, ticks and crosses, and the film's own vocabulary: brass vessels and bowls, sprigs of
herbs, a mortar, palm-leaf manuscripts, a flame, a steam box, a wooden treatment table with a draped figure, the oil pot of
shirodhara, a tray of instruments, a jar of pills, a hall with columns. Everything is a sketch of an idea: nothing here is a
drawing of a real object, place or person, and nothing graphic is shown. The people are in cast.py."""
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


def soft(c0="#3a2a22", c1="#120c0c", glow_at=(960, 500), glow_c="#a86a3a", glow_r=820, glow_k=.8):
    """This film's diagram ground: warm and soft, never black."""
    return backdrop(c0, c1, glow_at, glow_c, glow_r, glow_k)


def paste(img, sp, x=0, y=0): img.paste(sp, (x, y), sp)
def pen_to(im, p): sp = p.image(); im.paste(sp, (p.ox, p.oy), sp)


# ------------------------------------------------------------------ this film's vocabulary
BRASS, COPPER, CLAY, OIL, LEAF, WOOD, STEEL, CLOTH, DECOC = "#d2a23e", "#b8683a", "#b0623c", "#f0b93a", "#6fa85a", "#8a5630", "#b9c0c6", "#efe6d2", "#6a3d24"
VATA, PITTA, KAPHA = "#8fc4e8", "#f08a3c", "#7fc9a0"


def chord_o(p, box, a0, a1, w):
    """Only the outline of a chord."""
    p.d.chord(p.B(box), a0, a1, fill=None, outline=rgb(OUT), width=max(1, int(round(w * p.ss))))


def halfdisc(p, b, color, w):
    """The lower half of an ellipse (a bowl from the side), shaded on the right."""
    cx, cy, rx, ry = (b[0] + b[2]) / 2, (b[1] + b[3]) / 2, (b[2] - b[0]) / 2, (b[3] - b[1]) / 2
    pts = [(cx + rx * math.cos(math.radians(a)), cy + ry * math.sin(math.radians(a))) for a in range(0, 181, 6)]
    p.poly(pts, color, 0); p.inside(pts, [([(cx + rx * .35, cy), (cx + rx * 1.1, cy), (cx + rx * 1.1, cy + ry * 1.1), (cx + rx * .1, cy + ry * 1.1)], shade(color, .76))]); p.poly(pts, None, w)


def lota(p, x, y, s=1.0, color=BRASS, lid=False):
    """A round metal pot standing on (x, y), about 150 wide and 170 tall at s=1."""
    body = [(x - 34 * s, y), (x - 70 * s, y - 40 * s), (x - 72 * s, y - 86 * s), (x - 40 * s, y - 124 * s), (x - 30 * s, y - 150 * s), (x + 30 * s, y - 150 * s), (x + 40 * s, y - 124 * s), (x + 72 * s, y - 86 * s), (x + 70 * s, y - 40 * s), (x + 34 * s, y)]
    pts = smooth(body, 5); p.poly(pts, color, 0)
    p.inside(pts, [([(x + 22 * s, y - 160 * s), (x + 90 * s, y - 160 * s), (x + 90 * s, y + 5 * s), (x + 6 * s, y + 5 * s), (x + 40 * s, y - 70 * s)], shade(color, .76))])
    p.poly(pts, None, 5 * s); p.ell((x - 44 * s, y - 164 * s, x + 44 * s, y - 140 * s), lite(color, 1.12), 4.5 * s)
    if lid: p.chord((x - 38 * s, y - 186 * s, x + 38 * s, y - 126 * s), 180, 360, shade(color, .9), 4 * s); p.ell((x - 8 * s, y - 198 * s, x + 8 * s, y - 182 * s), color, 3.5 * s)
    else: p.ell((x - 34 * s, y - 160 * s, x + 34 * s, y - 144 * s), shade(color, .5), 0)
    p.arc((x - 56 * s, y - 108 * s, x - 6 * s, y - 30 * s), 130, 220, lite(color, 1.3), 5 * s)


def kindi(p, x, y, s=1.0, color=BRASS):
    """A pot with a spout (for pouring oil or water), standing on (x, y)."""
    p.limb([(x + 56 * s, y - 60 * s), (x + 104 * s, y - 84 * s), (x + 126 * s, y - 128 * s)], color, 15 * s, 4.5 * s); lota(p, x, y, s, color)


def bowl(p, x, y, s=1.0, color=BRASS, fill=OIL):
    """A wide bowl on (x, y), about 190 wide, with something in it (fill=None: empty)."""
    b = (x - 95 * s, y - 150 * s, x + 95 * s, y + 6 * s)
    halfdisc(p, b, color, 5 * s)
    p.ell((x - 95 * s, y - 92 * s, x + 95 * s, y - 52 * s), lite(color, 1.1), 5 * s)
    if fill: p.ell((x - 80 * s, y - 86 * s, x + 80 * s, y - 58 * s), fill, 3 * s); p.arc((x - 60 * s, y - 82 * s, x + 10 * s, y - 62 * s), 180, 260, lite(fill, 1.3), 3 * s)
    p.rbox((x - 34 * s, y - 2 * s, x + 34 * s, y + 10 * s), 4 * s, shade(color, .8), 4 * s)


def cup(p, x, y, s=1.0, color=BRASS, fill=DECOC):
    """A small straight tumbler on (x, y), about 80 wide and 110 tall."""
    pts = [(x - 40 * s, y - 110 * s), (x + 40 * s, y - 110 * s), (x + 30 * s, y), (x - 30 * s, y)]
    p.poly(pts, color, 0); p.inside(pts, [([(x + 10 * s, y - 112 * s), (x + 44 * s, y - 112 * s), (x + 44 * s, y), (x + 4 * s, y)], shade(color, .76))]); p.poly(pts, None, 4.5 * s)
    p.ell((x - 40 * s, y - 120 * s, x + 40 * s, y - 100 * s), fill or shade(color, .5), 4 * s)


def sprig(p, x, y, s=1.0, deg=0.0, color=LEAF, n=4):
    """A sprig of leaves, its cut end at (x, y), growing up when deg=0, about 170 long."""
    a = math.radians(deg); c, sn = math.cos(a), math.sin(a)
    R = lambda dx, dy: (x + (dx * c - dy * sn) * s, y + (dx * sn + dy * c) * s)
    p.line([R(0, 0), R(4, -60), R(-2, -120), R(4, -168)], OUT, 8 * s); p.line([R(0, 0), R(4, -60), R(-2, -120), R(4, -168)], shade(color, .6), 4 * s)
    for i in range(n):
        yy = -30 - i * 130 / n; d = 1 if i % 2 else -1
        p.blob([R(2, yy), R(d * 22, yy - 26), R(d * 58, yy - 30), R(d * 34, yy - 4)], color if i % 2 else shade(color, .85), 3.5 * s); p.line([R(2, yy), R(d * 46, yy - 24)], shade(color, .6), 2 * s)
    p.blob([R(4, -164), R(-12, -190), R(4, -216), R(18, -190)], color, 3.5 * s)


def mortar(p, x, y, s=1.0, color="#8a8478"):
    """A stone mortar and pestle on (x, y)."""
    p.limb([(x + 10 * s, y - 70 * s), (x + 78 * s, y - 168 * s)], "#c8b89a", 20 * s, 4.5 * s)
    pts = [(x - 80 * s, y - 96 * s), (x + 80 * s, y - 96 * s), (x + 52 * s, y), (x - 52 * s, y)]
    p.poly(pts, color, 0); p.inside(pts, [([(x + 20 * s, y - 100 * s), (x + 90 * s, y - 100 * s), (x + 90 * s, y), (x + 8 * s, y)], shade(color, .76))]); p.poly(pts, None, 5 * s)
    p.ell((x - 80 * s, y - 108 * s, x + 80 * s, y - 84 * s), lite(color, 1.15), 4.5 * s)


def drop(p, x, y, s=1.0, color=OIL):
    """A drop of oil, its point at the top, about 30 tall."""
    p.blob([(x, y - 18 * s), (x + 9 * s, y), (x + 8 * s, y + 10 * s), (x, y + 15 * s), (x - 8 * s, y + 10 * s), (x - 9 * s, y)], color, 3 * s)


@static
def manuscript(title="", w=560, color="#d8c08a", lines=4, tag="#7a2a22"):
    """A palm-leaf manuscript: a stack of long narrow leaves between two boards, tied with a cord, greeked writing on the top leaf.
    A sketch: no real manuscript is copied."""
    h = int(w * .3); p = Pen((0, 0, w + 20, h + 90)); x0, y0 = 10, 14
    p.rbox((x0, y0 + h * .52, x0 + w, y0 + h), 8, "#6b3d22", 4)
    for i in range(4): p.rect((x0 + 6, y0 + h * .2 + i * h * .09, x0 + w - 6, y0 + h * .56 + i * h * .09), shade(color, .78 + .05 * i), 2.5)
    p.rbox((x0 + 4, y0, x0 + w - 4, y0 + h * .46), 5, color, 4); R = random.Random(len(title) + w)
    for i in range(lines):
        yy = y0 + h * .09 + i * h * .085; xx = x0 + 28
        while xx < x0 + w - 40:
            ww = 10 + R.random() * 26
            if abs(xx - (x0 + w * .28)) > 22 and abs(xx - (x0 + w * .72)) > 22: p.line([(xx, yy), (xx + ww * .5, yy - 3 + R.random() * 6), (xx + ww, yy)], (74, 52, 34), 2.6)
            xx += ww + 8
    for fx in (.28, .72):
        cx = x0 + w * fx; p.ell((cx - 9, y0 + h * .19, cx + 9, y0 + h * .27), "#3a2414", 2.5); p.line([(cx, y0 - 6), (cx, y0 + h + 2)], "#a8322e", 4)
    if title:
        tw = text_w(title, 30, "sans-bold", 3) + 40; p.rbox((x0 + w / 2 - tw / 2, y0 + h + 14, x0 + w / 2 + tw / 2, y0 + h + 66), 8, tag, 3.5); p.text(x0 + w / 2, y0 + h + 40, title, 30, "sans-bold", CREAM, "mm", 3)
    return p.image()


def table(p, x, y, w=760, s=1.0, color=WOOD):
    """A wooden treatment table seen from the side, its top surface at y, centred on x; legs reach about 190*s below."""
    p.rect((x - w / 2 + 40 * s, y + 30 * s, x - w / 2 + 76 * s, y + 190 * s), shade(color, .7), 4.5 * s); p.rect((x + w / 2 - 76 * s, y + 30 * s, x + w / 2 - 40 * s, y + 190 * s), shade(color, .7), 4.5 * s)
    p.rbox((x - w / 2, y, x + w / 2, y + 40 * s), 8 * s, color, 5 * s); p.rect((x - w / 2 + 8 * s, y + 24 * s, x + w / 2 - 8 * s, y + 38 * s), shade(color, .78), 0); p.rbox((x - w / 2, y, x + w / 2, y + 40 * s), 8 * s, None, 5 * s)
    p.rbox((x - w / 2 - 10 * s, y - 18 * s, x - w / 2 + 16 * s, y + 44 * s), 6 * s, color, 4.5 * s); p.rbox((x + w / 2 - 16 * s, y - 18 * s, x + w / 2 + 10 * s, y + 44 * s), 6 * s, color, 4.5 * s)


def resting(p, x, y, L=600, s=1.0, face=1, sheet_c=CLOTH, sil="#2a2019"):
    """Someone resting on their back under a sheet, lying on the surface y, centred on x: a dark head in profile on a pillow and a
    draped shape. face=1: the head is at the right end."""
    f = face; hx = x + f * L * .40
    p.rbox((hx - 56 * s, y - 30 * s, hx + 62 * s, y), 12 * s, "#c9b48a", 4 * s)                                        # the pillow
    X = lambda d: x + f * d * L
    body = [(X(-.5), y), (X(-.49), y - 42 * s), (X(-.42), y - 62 * s), (X(-.3), y - 44 * s), (X(-.1), y - 56 * s), (X(.08), y - 72 * s), (X(.22), y - 78 * s), (X(.3), y - 60 * s), (X(.31), y)]
    pts = smooth(body, 5); p.poly(pts, sheet_c, 0)
    p.inside(pts, [([(X(-.5), y - 16 * s), (X(.31), y - 22 * s), (X(.31), y + 4), (X(-.5), y + 4)], shade(sheet_c, .8))]); p.poly(pts, None, 4.5 * s)
    for d in (-.2, 0, .16): p.line([(X(d), y - 46 * s), (X(d + .03), y - 14 * s)], shade(sheet_c, .66), 2.5 * s)
    p.ell((hx - 30 * s, y - 86 * s, hx + 34 * s, y - 26 * s), sil, 4 * s)                                                # the head
    p.blob([(hx - 4 * s, y - 86 * s), (hx + f * 8 * s, y - 100 * s), (hx + f * 16 * s, y - 84 * s)], sil, 0)             # the nose, pointing up
    p.limb([(X(.3), y - 34 * s), (hx - f * 22 * s, y - 40 * s)], sil, 22 * s, 0)                                        # the neck


def hand(p, x, y, s=1.0, deg=0.0, skin="#c99468", sleeve=CLOTH, flip=1, arm=230):
    """A hand reaching down from a sleeve: the fingertips at (x, y), the arm going up and away at deg (0 = straight up)."""
    a = math.radians(deg); c, sn = math.cos(a), math.sin(a)
    R = lambda dx, dy: (x + (dx * flip * c - dy * sn) * s, y + (dx * flip * sn + dy * c) * s)
    p.limb([R(0, -70), R(0, -arm)], sleeve, 62 * s, 4.5 * s); p.limb([R(0, -52), R(0, -86)], skin, 44 * s, 4 * s)
    p.blob([R(-24, -70), R(-26, -30), R(-16, -4), R(0, 2), R(16, -4), R(26, -30), R(24, -70)], skin, 4 * s)
    p.limb([R(24, -50), R(40, -26)], skin, 14 * s, 3.5 * s)
    for dx in (-9, 3, 14): p.line([R(dx, -6), R(dx, -30)], shade(skin, .7), 2.5 * s)


def steam_box(p, x, y, s=1.0, color=WOOD, sil="#2a2019"):
    """A wooden steam cabinet standing on (x, y), about 300 wide and 330 tall, a seated person's head above its lid (a silhouette)."""
    p.ell((x - 44 * s, y - 440 * s, x + 44 * s, y - 348 * s), sil, 4 * s); p.limb([(x, y - 356 * s), (x, y - 318 * s)], sil, 30 * s, 0)
    p.rbox((x - 70 * s, y - 334 * s, x + 70 * s, y - 310 * s), 10 * s, CLOTH, 4 * s)                                    # a towel at the neck
    p.rbox((x - 150 * s, y - 320 * s, x + 150 * s, y), 10 * s, color, 5.5 * s); p.rect((x + 60 * s, y - 314 * s, x + 144 * s, y - 6 * s), shade(color, .78), 0)
    for i in range(1, 5): p.line([(x - 146 * s, y - 320 * s + i * 64 * s), (x + 146 * s, y - 320 * s + i * 64 * s)], shade(color, .6), 3 * s)
    p.rbox((x - 150 * s, y - 320 * s, x + 150 * s, y), 10 * s, None, 5.5 * s); p.rbox((x - 164 * s, y - 336 * s, x + 164 * s, y - 310 * s), 6 * s, shade(color, .88), 5 * s)
    p.ell((x - 126 * s, y - 180 * s, x - 102 * s, y - 156 * s), BRASS, 3.5 * s); p.rect((x - 170 * s, y - 14 * s, x + 170 * s, y + 6 * s), shade(color, .66), 4.5 * s)


def dhara(p, x, y, s=1.0, T=0.0, flow=1.0):
    """The oil pot of shirodhara hanging from a stand: the pot's wick tip at (x, y); a thin stream of oil falls flow*260*s below it."""
    p.limb([(x + 210 * s, y + 470 * s), (x + 210 * s, y - 250 * s), (x, y - 250 * s)], shade(WOOD, .8), 16 * s, 4.5 * s); p.rect((x + 150 * s, y + 462 * s, x + 270 * s, y + 482 * s), shade(WOOD, .7), 4.5 * s)
    for d in (-1, 1): p.line([(x, y - 246 * s), (x + d * 66 * s, y - 120 * s)], "#3a2414", 4 * s)
    if flow > 0: sw = math.sin(T * 1.2) * 3 * s; p.line([(x, y), (x + sw * .4, y + 130 * flow * s), (x + sw, y + 260 * flow * s)], OUT, 11 * s); p.line([(x, y), (x + sw * .4, y + 130 * flow * s), (x + sw, y + 260 * flow * s)], OIL, 6 * s)
    b = (x - 84 * s, y - 170 * s, x + 84 * s, y - 2 * s)
    halfdisc(p, b, CLAY, 5 * s); p.ell((x - 84 * s, y - 100 * s, x + 84 * s, y - 72 * s), lite(CLAY, 1.15), 4.5 * s)
    p.ell((x - 70 * s, y - 96 * s, x + 70 * s, y - 76 * s), OIL, 3 * s); p.ell((x - 9 * s, y - 10 * s, x + 9 * s, y + 6 * s), "#e8dcc0", 3 * s)


def tray(p, x, y, w=620, s=1.0, color=COPPER):
    """A flat metal tray seen from a little above, centred on (x, y)."""
    p.ell((x - w / 2, y - 70 * s, x + w / 2, y + 70 * s), color, 5.5 * s); p.ell((x - w / 2 + 26 * s, y - 52 * s, x + w / 2 - 26 * s, y + 52 * s), lite(color, 1.14), 3.5 * s)


def horn(p, x, y, s=1.0):
    """A cupping horn lying on (x, y)."""
    p.blob([(x - 90 * s, y - 6 * s), (x - 30 * s, y - 34 * s), (x + 40 * s, y - 52 * s), (x + 86 * s, y - 40 * s), (x + 92 * s, y - 8 * s), (x + 50 * s, y + 4 * s), (x - 20 * s, y + 6 * s)], "#e6d8b8", 4.5 * s)
    p.ell((x + 70 * s, y - 46 * s, x + 100 * s, y - 2 * s), "#5a4630", 4 * s); p.line([(x - 40 * s, y - 20 * s), (x + 30 * s, y - 38 * s)], "#b8a888", 3 * s)


def gourd(p, x, y, s=1.0):
    """A dried bottle gourd standing on (x, y)."""
    p.blob([(x - 44 * s, y - 8 * s), (x - 54 * s, y - 50 * s), (x - 26 * s, y - 86 * s), (x - 20 * s, y - 120 * s), (x, y - 138 * s), (x + 20 * s, y - 120 * s), (x + 26 * s, y - 86 * s), (x + 54 * s, y - 50 * s), (x + 44 * s, y - 8 * s), (x, y + 2 * s)], "#d8b060", 4.5 * s)
    p.line([(x, y - 138 * s), (x + 8 * s, y - 158 * s)], "#6a4a2a", 7 * s); p.arc((x - 38 * s, y - 70 * s, x + 8 * s, y - 14 * s), 120, 220, "#f0d090", 4 * s)


def lancet(p, x, y, s=1.0, deg=0.0):
    """A small steel instrument lying at (x, y)."""
    a = math.radians(deg); c, sn = math.cos(a), math.sin(a)
    R = lambda dx, dy: (x + (dx * c - dy * sn) * s, y + (dx * sn + dy * c) * s)
    p.limb([R(-80, 0), R(10, 0)], "#6b3d22", 14 * s, 3.5 * s); p.poly([R(10, -8), R(70, -5), R(96, 0), R(70, 5), R(10, 8)], STEEL, 3.5 * s)


def pot(p, x, y, s=1.0, color=CLAY):
    """A clay water pot with a cloth cover, on (x, y)."""
    lota(p, x, y, s, color); p.chord((x - 52 * s, y - 196 * s, x + 52 * s, y - 128 * s), 180, 360, CLOTH, 4 * s); p.line([(x - 50 * s, y - 160 * s), (x + 50 * s, y - 160 * s)], "#a8322e", 5 * s)


@static
def jar_sp(label, color="#7a5a8a", w=230, h=330, cap="#e8e0d0"):
    p = Pen((0, 0, w + 10, h + 10)); p.rbox((20, 60, w - 10, h), 26, color, 5)
    p.inside([(20, 60), (w - 10, 60), (w - 10, h), (20, h)], [([(w * .68, 60), (w, 60), (w, h), (w * .6, h)], shade(color, .76))]); p.rbox((20, 60, w - 10, h), 26, None, 5)
    p.rbox((40, 8, w - 30, 66), 10, cap, 5); p.rect((34, 130, w - 24, 250), "#f3ead8", 4)
    rows = label.split("|"); n = len(rows)
    fs = min(34, (w - 78) / (max(len(r) for r in rows) * .62))
    for i, r in enumerate(rows): p.text(w / 2 + 5, 190 + (i - (n - 1) / 2) * fs * 1.3, r, fs, "sans-bold", INKC)
    return p.image()


def hall(p, x, y, w=560, h=380, color="#d8c8a8", label=""):
    """A public building with columns, its floor line at y, centred on x."""
    p.rect((x - w / 2, y - 26, x + w / 2, y), shade(color, .8), 5); p.rect((x - w / 2 + 24, y - h * .62, x + w / 2 - 24, y - 26), shade(color, .9), 5)
    n = 6
    for i in range(n): cx = x - w / 2 + 60 + i * (w - 120) / (n - 1); p.rect((cx - 17, y - h * .6, cx + 17, y - 28), color, 4)
    p.rect((x - w / 2 + 6, y - h * .72, x + w / 2 - 6, y - h * .6), color, 5); p.poly([(x - w / 2 - 6, y - h * .72), (x, y - h), (x + w / 2 + 6, y - h * .72)], color, 5)
    if label: p.text(x, y - h * .66, label, 30, "sans-bold", INKC, "mm", 4)


def flame(img, x, y, w, h, T, seed=0):
    fire(img, x, y, w, h, T, seed)


def panel(img, box, k=1.0, fill=(24, 18, 16), edge=(120, 108, 88), r=18):
    """A dark rounded panel that fades in: the ground for a picture with a label."""
    if k <= .01: return
    p = Pen((box[0] - 6, box[1] - 6, box[2] + 6, box[3] + 6)); p.rbox(box, r, fill, 3.5, edge); put(img, p.image(), box[0] - 6, box[1] - 6, "lt", alpha=clamp(k))


def small(img, s, k=1.0, y=930, x=960, size=28):
    """The small print of a picture: its source, or that it is a sketch."""
    if k > .01: plate(img, x, min(y, 925), [(s, size, "serif-italic", (214, 206, 190))], k, bg=(20, 16, 15), border=None, pad=9, rise=0)
