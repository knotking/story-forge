"""Things drawn only for this film, on top of the da2 engine: the timing helpers (by line id), burned-in captions, plates of type,
a dark grid backdrop, a pinboard with cards, and the small vocabulary of the pictures (padlocks, keys, the Keeper, an alphabet
ring, jars of paint, phones, computers, envelopes, arrows, ticks and crosses), with the small ciphers the pictures compute
(a Caesar shift, a keyword cipher, a one-time pad, an Enigma) so that every letter on screen is the real result."""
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


# ------------------------------------------------------------------ borrowed vocabulary (drawn through a Pen)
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


def cloud(p, cx, cy, rx, ry, fill="#16242e", edge=(96, 124, 138), w=4):
    """The soft outline of one network."""
    pts = [(cx + math.cos(a / 12 * 2 * math.pi) * rx * (1 + .07 * ((a * 5) % 3 - 1)), cy + math.sin(a / 12 * 2 * math.pi) * ry * (1 + .09 * ((a * 7) % 3 - 1))) for a in range(12)]
    p.blob(pts, fill, w, edge)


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



# ------------------------------------------------------------------ the small ciphers (so the letters on screen are real results)
FREQ = dict(zip("ABCDEFGHIJKLMNOPQRSTUVWXYZ", (8.167, 1.492, 2.782, 4.253, 12.702, 2.228, 2.015, 6.094, 6.966, 0.153, 0.772, 4.025, 2.406, 6.749, 7.507, 1.929, 0.095,
                                              5.987, 6.327, 9.056, 2.758, 0.978, 2.360, 0.150, 1.974, 0.074)))          # per cent of letters in English text (research.md, 7)
DEMO = "MEET AT DAWN"


def caesar(s, k=3): return "".join(chr((ord(c) - 65 + k) % 26 + 65) if c.isalpha() else c for c in s)
def keyword_cipher(s, key): return "".join(chr((ord(c) - 65 + ord(key[i % len(key)]) - 65) % 26 + 65) for i, c in enumerate(s))


_ROT = (("EKMFLGDQVZNTOWYHXUSPAIBRCJ", "Q"), ("AJDKSIRUXBLHWTMCQGZNPYFVOE", "E"), ("BDFHJLCPRTXVZNYEIWGAKMUSQO", "V")); _REF = "YRUHQSLDPXNGOKMIEBFZCWVJAT"


def enigma(text, start="AAA"):
    """Enigma I with rotors I-II-III, reflector B, rings at A and no plugboard. Returns (the letters lit, the windows after each press)."""
    pos = [ord(c) - 65 for c in start]; out = ""; wins = []
    for ch in text:
        if chr(pos[1] + 65) == _ROT[1][1]: pos[0] = (pos[0] + 1) % 26; pos[1] = (pos[1] + 1) % 26
        elif chr(pos[2] + 65) == _ROT[2][1]: pos[1] = (pos[1] + 1) % 26
        pos[2] = (pos[2] + 1) % 26; c = ord(ch) - 65
        for i in (2, 1, 0): c = (ord(_ROT[i][0][(c + pos[i]) % 26]) - 65 - pos[i]) % 26
        c = ord(_REF[c]) - 65
        for i in (0, 1, 2): c = (_ROT[i][0].index(chr((c + pos[i]) % 26 + 65)) - pos[i]) % 26
        out += chr(c + 65); wins.append("".join(chr(q + 65) for q in pos))
    return out, wins


assert enigma("AAAAA")[0] == "BDZGO" and caesar(DEMO) == "PHHW DW GDZQ"


# ------------------------------------------------------------------ this film's vocabulary
STEEL, BRASS, LEATHER, PUB, PRIV = "#8fa3b4", "#d2a23a", "#a8683a", "#7fc96a", "#e2574c"
COMMON, SEC_A, SEC_B, MIX_A, MIX_B, FINAL = "#f2c230", "#d8423a", "#3b74d8", "#f08a2c", "#5fae4a", "#8a5a3c"


def padlock(p, x, y, s=1.0, color=BRASS, lift=0.0, hole=True, metal="#c8ced4"):
    """A padlock whose body is centred on (x, y), 150 x 120 at s=1. lift: how far the shackle has sprung open (0 shut, about 40 open)."""
    top = y - 60 * s; r = 46 * s; ay = top - 26 * s - lift * s
    pts = [(x - r, top + 12 * s), (x - r, ay)] + [(x + math.cos(math.radians(a)) * r, ay + math.sin(math.radians(a)) * r) for a in range(180, 361, 15)] + [(x + r, top + 12 * s - lift * s)]
    p.line(pts, OUT, 30 * s); p.line(pts, metal, 18 * s)
    b = (x - 75 * s, y - 60 * s, x + 75 * s, y + 60 * s); p.rbox(b, 16 * s, color, 0)
    c = 9 * s; p.inside([(b[0], b[1]), (b[2] - c, b[1]), (b[2], b[1] + c), (b[2], b[3] - c), (b[2] - c, b[3]), (b[0], b[3])], [([(x + 34 * s, b[1]), (b[2], b[1]), (b[2], b[3]), (x + 18 * s, b[3])], shade(color, .76))])
    p.rbox(b, 16 * s, None, 5 * s)
    if hole: p.ell((x - 14 * s, y - 20 * s, x + 14 * s, y + 8 * s), OUT, 0); p.poly([(x - 7 * s, y), (x + 7 * s, y), (x + 11 * s, y + 34 * s), (x - 11 * s, y + 34 * s)], OUT, 0)


def keeper(img, x, y, s=1.0, T=0.0, age="adult", expr="smile", lift=0.0):
    """The Keeper: the film's own character, a padlock with a face. age: child (leather), young (brass), adult (steel)."""
    color = {"child": LEATHER, "young": BRASS, "adult": STEEL}[age]; y = y + 3 * s * math.sin(T * math.pi)
    with Pen((x - 100 * s, y - 190 * s, x + 100 * s, y + 80 * s)).on(img) as p:
        padlock(p, x, y, s, color, lift, hole=False, metal="#b9c0c6" if age != "child" else "#7a5a3a")
        blink = (T % 3.7) < .09
        for d in (-1, 1):
            ex = x + d * 30 * s; ey = y - 14 * s
            if blink: p.line([(ex - 10 * s, ey), (ex + 10 * s, ey)], OUT, 5 * s)
            else: p.ell((ex - 11 * s, ey - 13 * s, ex + 11 * s, ey + 13 * s), OUT, 0); p.ell((ex - 2 * s, ey - 9 * s, ex + 6 * s, ey - 1 * s), "#ffffff", 0)
        if expr == "smile": p.arc((x - 20 * s, y + 2 * s, x + 20 * s, y + 34 * s), 20, 160, OUT, 5 * s)
        else: p.ell((x - 8 * s, y + 16 * s, x + 8 * s, y + 34 * s), OUT, 0)
        for d in (-1, 1): p.ell((x + d * 50 * s - 9 * s, y + 6 * s, x + d * 50 * s + 9 * s, y + 18 * s), mix(color, "#e2574c", .45), 0)


@static
def key_sp(color=PUB, s=1.0, deg=0):
    """A key lying flat, its ring on the left, 260 x 100 at s=1; deg turns it."""
    w, h = int(270 * s), int(110 * s); p = Pen((0, 0, w, h)); c = 55 * s
    p.rect((80 * s, c - 11 * s, 250 * s, c + 11 * s), color, 4 * s)
    for tx, th in ((196, 30), (222, 22), (246, 34)): p.rect(((tx - 10) * s, c + 9 * s, (tx + 8) * s, c + (9 + th) * s), color, 4 * s)
    p.ell((8 * s, c - 44 * s, 96 * s, c + 44 * s), color, 4 * s); p.ell((34 * s, c - 18 * s, 70 * s, c + 18 * s), (14, 16, 20), 4 * s)
    im = p.image()
    return im.rotate(deg, resample=Image.BICUBIC, expand=True) if deg else im


@static
def eye_sp(s=1.0, color=CREAM):
    w, h = int(190 * s), int(120 * s); p = Pen((0, 0, w, h)); cx, cy = w / 2, h / 2
    p.blob([(cx - 86 * s, cy), (cx - 40 * s, cy - 40 * s), (cx + 40 * s, cy - 40 * s), (cx + 86 * s, cy), (cx + 40 * s, cy + 40 * s), (cx - 40 * s, cy + 40 * s)], color, 5 * s)
    p.ell((cx - 30 * s, cy - 30 * s, cx + 30 * s, cy + 30 * s), "#3a6a8a", 4 * s); p.ell((cx - 13 * s, cy - 13 * s, cx + 13 * s, cy + 13 * s), OUT, 0); p.ell((cx - 2 * s, cy - 14 * s, cx + 10 * s, cy - 2 * s), "#ffffff", 0)
    return p.image()


def tick(img, x, y, r=34, k=1.0, color=GREEN, w=11):
    """A tick centred on (x, y)."""
    if k <= 0.01: return
    r = r * (1.6 - .6 * ease(k)); pts = [(x - r, y), (x - r * .3, y + r * .7), (x + r, y - r * .8)]
    with Pen((x - r - 16, y - r - 16, x + r + 16, y + r + 16)).on(img) as p: p.line(pts, OUT, w + 6); p.line(pts, color, w)


@static
def ring_sp(R=330, r=250, fill="#e9dfc6", ink=INKC, size=34, letters="ABCDEFGHIJKLMNOPQRSTUVWXYZ", edge=OUT):
    """A ring of the alphabet, each letter standing on the circle (A at the top), as on a cipher disc."""
    n = len(letters); d = 2 * R + 12; c = d / 2; p = Pen((0, 0, d, d)); p.ell((c - R, c - R, c + R, c + R), fill, 5, edge); p.ell((c - r, c - r, c + r, c + r), (0, 0, 0, 0), 4, edge)
    for i in range(n):
        a = math.radians(-90 + (i + .5) * 360 / n); p.line([(c + math.cos(a) * r, c + math.sin(a) * r), (c + math.cos(a) * R, c + math.sin(a) * R)], shade(fill, .7), 2)
    im = p.image(); hole = Image.new("L", im.size, 0); ImageDraw.Draw(hole).ellipse([c - r + 2, c - r + 2, c + r - 2, c + r - 2], fill=255)
    im.paste((0, 0, 0, 0), (0, 0), hole); m = (R + r) / 2
    for i, ch in enumerate(letters):
        q = Pen((0, 0, size * 2, size * 2)); q.text(size, size, ch, size, "sans-bold", ink); a = -90 + i * 360 / n
        sp = q.image().rotate(-(a + 90), resample=Image.BICUBIC); x = c + math.cos(math.radians(a)) * m; y = c + math.sin(math.radians(a)) * m
        im.alpha_composite(sp, (int(x - size), int(y - size)))
    return im


def turned(sp, deg):
    """A sprite turned about its centre (same size)."""
    return sp.rotate(deg, resample=Image.BICUBIC) if abs(deg) > .01 else sp


def jar(img, x, y, color, s=1.0, k=1.0, lock=False):
    """A glass jar of paint standing on (x, y), 150 x 190 at s=1."""
    if k <= .01: return
    p = Pen((x - 90 * s, y - 215 * s, x + 90 * s, y + 8 * s)); b = (x - 70 * s, y - 170 * s, x + 70 * s, y)
    p.rbox(b, 18 * s, (30, 36, 44), 5 * s); p.rbox((b[0] + 9 * s, b[1] + 38 * s, b[2] - 9 * s, b[3] - 9 * s), 12 * s, color, 0)
    p.rect((x + 26 * s, b[1] + 40 * s, x + 58 * s, b[3] - 12 * s), shade(color, .76), 0); p.rect((x - 54 * s, b[1] + 50 * s, x - 44 * s, b[3] - 40 * s), lite(color, 1.25), 0)
    p.rbox(b, 18 * s, None, 5 * s); p.rbox((x - 78 * s, y - 200 * s, x + 78 * s, y - 166 * s), 8 * s, "#b9c0c6", 5 * s)
    if lock: padlock(p, x, y - 76 * s, .42 * s, "#f3ead8")
    put(img, p.image(), x - 90 * s, y - 215 * s + (1 - ease(k)) * 14, "lt", alpha=clamp(k))


@static
def paper(rows, w=640, h=820, greek=10):
    """A typed document: rows of (text, size, style) centred at the top, then lines that stand for small print."""
    import da2
    p = Pen((0, 0, w, h)); p.rect((3, 3, w - 3, h - 3), PAPERC, 3); y = 64
    for s, size, style in rows:
        for l in wrap(s, size, style, w - 80): p.text(w / 2, y + size * .5, l, size, style, INKC); y += size * 1.3
        y += 10
    p.line([(w * .2, y + 4), (w * .8, y + 4)], INKC, 2); y += 34
    if greek and y < h - 90: da2._greek(p, 56, y, w - 56, h - 56, seed=greek)
    return p.image()


@static
def cells(rows, cw=92, ch=96, gap=10, lit=None):
    """Rows of letter cells. rows: [(letters, fill, ink)]; lit: how many columns are lit (the rest are dim)."""
    n = max(len(r[0]) for r in rows); w = n * (cw + gap) + gap; h = len(rows) * (ch + gap) + gap; p = Pen((0, 0, w, h))
    for j, (s, fill, ink) in enumerate(rows):
        for i, c in enumerate(s):
            on = lit is None or i < lit; x = gap + i * (cw + gap); y = gap + j * (ch + gap)
            p.rbox((x, y, x + cw, y + ch), 10, fill if on else (26, 30, 38), 3, OUT if on else (60, 68, 78))
            if on and c != " ": p.text(x + cw / 2, y + ch / 2, c, ch * .6, "mono", ink)
    return p.image()


def scramble(n, *keys, alphabet="ABCDEFGHJKLMNPQRSTUVWXYZ0123456789#%&$@"):
    """n characters that stand for scrambled data, fixed by the keys."""
    return "".join(alphabet[int(rnd(i, *keys) * len(alphabet)) % len(alphabet)] for i in range(n))
