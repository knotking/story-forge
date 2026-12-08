"""Things drawn only for this film, on top of the da2 engine: the timing helpers (by line id), burned-in captions, plates of type,
a dark grid backdrop, a pinboard with cards, and the small vocabulary of the diagrams (computers, numbered packets, gateways,
network clouds, a radio tower, a dish, a satellite, a van, a phone, arrows)."""
import json, os
from da2 import *
import sfkit
from sfkit import DUR, LINES

CYAN, AMB, CREAM, REDC, GREEN, GREY, INKC = "#58c4d6", "#f2b04a", "#f3ead8", "#d8423a", "#7fc96a", (190, 182, 166), (38, 30, 24)
PAPERC = "#e9dfc6"

# ------------------------------------------------------------------ time, by the ids in script.json
_script = json.load(open(os.path.join(sfkit.STORY, "film", "script.json"), encoding="utf-8"))
IDS = {l["id"]: i for i, l in enumerate(_script["lines"])}


def S(i): return line(IDS[i])                                   # the second line `i` starts
def E(i): return line_end(IDS[i])                               # ... and ends
def Wd(i, w, nth=0): return word(w, nth, line_no=IDS[i])        # the second a word of that line is spoken (an estimate)
def pop(T, t0, dur=.35): return ease((T - t0) / dur)            # 0 before t0, 1 soon after: how far something has appeared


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


def plate(img, x, y, rows, k=1.0, anchor="mm", bg=(14, 14, 18), border=(120, 112, 96), pad=22, align="m", rise=14, radius=10):
    """A dark box of type that fades up into place. rows: a string, or a list of strings or (text, size, style, colour[, track])."""
    if k <= 0.004: return
    if isinstance(rows, str): rows = [rows]
    R = tuple((r, 40, "sans-bold", CREAM, 0) if isinstance(r, str) else (tuple(r) + (0,))[:5] for r in rows)
    put(img, _plate(R, bg, border, pad, align, radius), x, y + (1 - ease(k)) * rise, anchor, alpha=clamp(k))


SM = lambda s, c=CREAM, tr=4, size=28: (s, size, "sans-bold", c, tr)          # a tracked heading row for a plate
SF = lambda s, size=36, c=CREAM: (s, size, "serif-bold", c)                   # a serif row
IT = lambda s, size=32, c=GREY: (s, size, "serif-italic", c)                  # an italic row


def big(img, x, y, s, size, color=CREAM, k=1.0, style="old", scale=1.0, anchor="mm"):
    """Large type with a hard shadow."""
    if k <= 0.004: return
    text(img, x + size * .035, y + size * .045, s, size, style, (0, 0, 0), anchor, alpha=.6 * k, scale=scale); text(img, x, y, s, size, style, color, anchor, alpha=k, scale=scale)


def backdrop(c0="#0d1822", c1="#05070a", glow_at=None, glow_c="#1d4a5a"):
    return _backdrop(c0, c1, glow_at, glow_c)


@static
def _backdrop(c0, c1, glow_at, glow_c):
    im = vgrad([(0, c0), (1, c1)]).copy(); p = Pen((0, 0, W, H))
    for x in range(0, W, 96): p.line([(x, 0), (x, H)], mix(c0, "#ffffff", .045), 1.5)
    for y in range(0, H, 96): p.line([(0, y), (W, y)], mix(c0, "#ffffff", .045), 1.5)
    sp = p.image(); im.paste(sp, (0, 0), sp)
    if glow_at: glow(im, glow_at[0], glow_at[1], 760, glow_c, .8)
    return im


# ------------------------------------------------------------------ the pinboard
@static
def corkboard():
    p = Pen((0, 0, W, H)); c = "#8a6238"; p.rect((0, 0, W, H), c, 0); R = random.Random(4)
    for _ in range(1400):
        x, y, r = R.random() * W, R.random() * H, 2 + R.random() * 5; p.ell((x - r, y - r, x + r, y + r), shade(c, .8 + R.random() * .35), 0)
    f = "#3a2616"
    for box in ((0, 0, W, 34), (0, H - 34, W, H), (0, 0, 34, H), (W - 34, 0, W, H)): p.rect(box, f, 3)
    im = Image.new("RGB", (W, H)); sp = p.image(); im.paste(sp, (0, 0), sp); im = ImageChops.multiply(im, Image.new("RGB", im.size, (165, 158, 165))); glow(im, 960, 420, 1100, "#ffcf8a", .4)
    return im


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


# ------------------------------------------------------------------ the vocabulary of the diagrams (drawn through a Pen)
def computer(p, x, y, s=1.0, screen="#1c3b36", body="#cdbf9e", lit=None):
    """A chunky 1970s terminal, centred on x, standing on y. lit: a colour for the lines of text on its screen."""
    w = 3.5 * s
    p.rbox((x - 92 * s, y - 34 * s, x + 92 * s, y), 6 * s, shade(body, .8), w)                                   # the keyboard block
    for i in range(7): p.line([(x - 70 * s + i * 23 * s, y - 20 * s), (x - 58 * s + i * 23 * s, y - 20 * s)], shade(body, .5), 3 * s)
    p.rbox((x - 76 * s, y - 158 * s, x + 76 * s, y - 34 * s), 12 * s, body, w)
    p.inside([(x - 76 * s, y - 158 * s), (x + 76 * s, y - 158 * s), (x + 76 * s, y - 34 * s), (x - 76 * s, y - 34 * s)], [([(x + 44 * s, y - 158 * s), (x + 76 * s, y - 158 * s), (x + 76 * s, y - 34 * s), (x + 30 * s, y - 34 * s)], shade(body, .78))])
    p.rbox((x - 76 * s, y - 158 * s, x + 76 * s, y - 34 * s), 12 * s, None, w)
    p.rbox((x - 58 * s, y - 144 * s, x + 46 * s, y - 56 * s), 9 * s, screen, 3 * s)
    c = lit or mix(screen, "#9fe8c8", .55)
    for i, f in enumerate((.8, .5, .68)): p.line([(x - 46 * s, y - 126 * s + i * 20 * s), (x - 46 * s + 78 * s * f, y - 126 * s + i * 20 * s)], c, 4 * s)
    p.ell((x + 56 * s, y - 62 * s, x + 66 * s, y - 52 * s), "#d8423a", 1.5 * s)


def gateway(p, x, y, s=1.0, color="#3a4048", lamp=AMB):
    """A plain box with two arrows: it only passes packets along. Centred on (x, y)."""
    p.rbox((x - 62 * s, y - 46 * s, x + 62 * s, y + 46 * s), 10 * s, color, 4 * s)
    for sy, d in ((-16, 1), (16, -1)):
        p.line([(x - 34 * s, y + sy * s), (x + 34 * s, y + sy * s)], lamp, 5 * s)
        p.line([(x + d * 34 * s - d * 14 * s, y + (sy - 11) * s), (x + d * 34 * s, y + sy * s), (x + d * 34 * s - d * 14 * s, y + (sy + 11) * s)], lamp, 5 * s)


def cloud(p, cx, cy, rx, ry, fill="#16242e", edge=(96, 124, 138), w=4):
    """The soft outline of one network."""
    pts = [(cx + math.cos(a / 12 * 2 * math.pi) * rx * (1 + .07 * ((a * 5) % 3 - 1)), cy + math.sin(a / 12 * 2 * math.pi) * ry * (1 + .09 * ((a * 7) % 3 - 1))) for a in range(12)]
    p.blob(pts, fill, w, edge)


def tower(p, x, y, s=1.0, c="#9aa6ae"):
    """A radio mast standing on (x, y), with waves."""
    p.line([(x - 34 * s, y), (x, y - 170 * s), (x + 34 * s, y)], OUT, 11 * s); p.line([(x - 34 * s, y), (x, y - 170 * s), (x + 34 * s, y)], c, 6 * s)
    for f in (.3, .55, .78): p.line([(x - 34 * s * (1 - f), y - 170 * s * f), (x + 34 * s * (1 - f), y - 170 * s * f)], c, 4 * s)
    p.ell((x - 9 * s, y - 186 * s, x + 9 * s, y - 168 * s), AMB, 3 * s)
    for r in (34, 58, 82):
        p.arc((x - r * s, y - 177 * s - r * s, x + r * s, y - 177 * s + r * s), -50, 50, AMB, 4 * s); p.arc((x - r * s, y - 177 * s - r * s, x + r * s, y - 177 * s + r * s), 130, 230, AMB, 4 * s)


def dish(p, x, y, s=1.0, c="#b8c0c6"):
    """A ground dish standing on (x, y), looking up and to the right."""
    p.poly([(x - 30 * s, y), (x, y - 70 * s), (x + 30 * s, y)], "#5a646c", 3.5 * s)
    p.chord((x - 78 * s, y - 150 * s, x + 62 * s, y - 10 * s), 110, 290, c, 0); p.arc((x - 78 * s, y - 150 * s, x + 62 * s, y - 10 * s), 110, 290, OUT, 4 * s)
    p.line([(x - 32 * s, y - 146 * s), (x + 16 * s, y - 14 * s)], OUT, 4 * s); p.line([(x - 8 * s, y - 80 * s), (x + 44 * s, y - 108 * s)], OUT, 5 * s); p.ell((x + 38 * s, y - 116 * s, x + 54 * s, y - 100 * s), AMB, 3 * s)


def satellite(p, x, y, s=1.0):
    """A satellite centred on (x, y): a body and two panels."""
    for d in (-1, 1):
        p.rect((x + d * 30 * s, y - 20 * s, x + d * 104 * s, y + 20 * s), "#3d6a9c", 3.5 * s)
        for i in (1, 2): p.line([(x + d * (30 + i * 24.6) * s, y - 20 * s), (x + d * (30 + i * 24.6) * s, y + 20 * s)], OUT, 2 * s)
    p.rbox((x - 30 * s, y - 30 * s, x + 30 * s, y + 30 * s), 7 * s, "#c9b06a", 4 * s); p.line([(x, y + 30 * s), (x, y + 52 * s)], OUT, 4 * s); p.chord((x - 22 * s, y + 40 * s, x + 22 * s, y + 84 * s), 180, 360, "#d8dde2", 3 * s)


def van(p, x, y, s=1.0, c="#9db0b8"):
    """A box van standing on (x, y), with an aerial."""
    p.line([(x - 30 * s, y - 96 * s), (x - 30 * s, y - 170 * s)], OUT, 4 * s); p.ell((x - 36 * s, y - 180 * s, x - 24 * s, y - 168 * s), AMB, 2.5 * s)
    p.rbox((x - 110 * s, y - 100 * s, x + 60 * s, y - 16 * s), 8 * s, c, 4 * s); p.poly([(x + 60 * s, y - 80 * s), (x + 96 * s, y - 76 * s), (x + 116 * s, y - 46 * s), (x + 116 * s, y - 16 * s), (x + 60 * s, y - 16 * s)], shade(c, .82), 4 * s)
    p.poly([(x + 68 * s, y - 70 * s), (x + 92 * s, y - 68 * s), (x + 106 * s, y - 46 * s), (x + 68 * s, y - 46 * s)], "#27404a", 2.5 * s)
    for wx in (-64, 72): p.ell((x + (wx - 22) * s, y - 38 * s, x + (wx + 22) * s, y + 6 * s), "#1c1a1c", 4 * s); p.ell((x + (wx - 8) * s, y - 24 * s, x + (wx + 8) * s, y - 8 * s), "#8a8f98", 0)


def phone(p, x, y, s=1.0, screen="#1c3b46"):
    """A phone centred on (x, y)."""
    p.rbox((x - 46 * s, y - 86 * s, x + 46 * s, y + 86 * s), 14 * s, "#c9c2b4", 4 * s); p.rbox((x - 36 * s, y - 70 * s, x + 36 * s, y + 62 * s), 6 * s, screen, 2.5 * s); p.ell((x - 6 * s, y + 68 * s, x + 6 * s, y + 80 * s), "#5a646c", 0)


@static
def pkt(label="1", w=120, color=PAPERC, ink=INKC, mark=None, edge=None):
    """A packet: a small numbered envelope. mark: "x" (a red cross over it), "torn" (a rip through it), "ghost" (only a dashed outline)."""
    h = int(w * .7); p = Pen((0, 0, w + 8, h + 8)); b = (4, 4, w + 4, h + 4); lw = max(2.5, w * .032)
    if mark == "ghost":
        for i in range(0, w, 16): p.line([(4 + i, 4), (4 + min(w, i + 8), 4)], REDC, lw); p.line([(4 + i, h + 4), (4 + min(w, i + 8), h + 4)], REDC, lw)
        for i in range(0, h, 16): p.line([(4, 4 + i), (4, 4 + min(h, i + 8))], REDC, lw); p.line([(w + 4, 4 + i), (w + 4, 4 + min(h, i + 8))], REDC, lw)
        p.text(w / 2 + 4, h / 2 + 4, label, h * .56, "sans-bold", REDC); return p.image()
    p.rect(b, color, lw, edge or OUT); p.line([(5, 5), (w / 2 + 4, h * .46), (w + 3, 5)], shade(color, .74), lw * .8)
    p.text(w / 2 + 4, h * .62 + 4, label, h * (.5 if len(label) < 3 else .3), "sans-bold", ink)
    if mark == "torn":
        z = [(w * .58, 2), (w * .46, h * .22), (w * .6, h * .42), (w * .44, h * .64), (w * .58, h * .82), (w * .48, h + 6)]
        p.line(z, OUT, lw * 3.2); p.line(z, (30, 34, 40), lw * 2)
    if mark == "x": p.line([(w * .16, h * .14), (w * .9, h * .96)], REDC, lw * 2.2); p.line([(w * .9, h * .14), (w * .16, h * .96)], REDC, lw * 2.2)
    return p.image()


@static
def slip(label="GOT 1", w=150, h=None, color="#bfe6b0"):
    """An acknowledgement: a small green note with a tick."""
    h = h or int(w * .42); p = Pen((0, 0, w + 8, h + 8)); p.rbox((4, 4, w + 4, h + 4), 8, color, 3)
    p.line([(18, h * .55), (28, h * .8), (44, h * .3)], (36, 110, 50), 5); p.text(w * .62 + 4, h / 2 + 4, label, h * .48, "sans-bold", (24, 60, 30))
    return p.image()


def arrow(img, a, b, color=CREAM, k=1.0, w=6, head=20):
    """A straight arrow from a towards b, drawn as far as k."""
    if k <= 0.01: return
    k = clamp(k); e = (a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k); ang = math.atan2(b[1] - a[1], b[0] - a[0])
    with Pen((min(a[0], e[0]) - 40, min(a[1], e[1]) - 40, max(a[0], e[0]) + 40, max(a[1], e[1]) + 40)).on(img) as p:
        p.line([a, e], OUT, w + 5); p.line([a, e], color, w)
        p.poly([(e[0] + math.cos(ang) * head, e[1] + math.sin(ang) * head), (e[0] + math.cos(ang + 2.4) * head, e[1] + math.sin(ang + 2.4) * head), (e[0] + math.cos(ang - 2.4) * head, e[1] + math.sin(ang - 2.4) * head)], color, 3)


def cross(img, x, y, r=34, k=1.0, w=11):
    """A red cross centred on (x, y)."""
    if k <= 0.01: return
    r = r * (1.6 - .6 * ease(k))
    with Pen((x - r - 14, y - r - 14, x + r + 14, y + r + 14)).on(img) as p:
        for q in ([(x - r, y - r), (x + r, y + r)], [(x + r, y - r), (x - r, y + r)]): p.line(q, OUT, w + 6); p.line(q, REDC, w)


def along(a, b, f): return (a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f)
