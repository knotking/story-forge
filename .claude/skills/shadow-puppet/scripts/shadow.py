"""Shadow-puppet theatre engine: a lit paper screen, layered silhouette scenery, a pen that cuts puppets, light, particles, captions.

A story's film/video.py is a list of scenes; each scene paints one frame, back to front, onto a Stage:

    from shadow import *                     # Stage things, GROUND, W, H, run_show, title_card, cast_sheet, lerp, clamp, ease
    from puppets import *                    # person, walk, POSES, mix, animals, trees, huts, pots, hills, ground, grass ...
    from sfkit import line, word, after, DUR

    def far(L):                              # a scenery layer: drawn once, then kept (L is a pen in screen pixels)
        hills(L.at(0, 760), 2600, 120, seed=3)
        tree(L.at(900, 720, .5), "acacia", seed=2)

    def s_village(st):                       # st.t = seconds into the scene, st.T = into the film, st.dur = the scene's length
        st.backdrop("amber")                                   # the lit screen (a colour gel)
        st.sun(1400, 330, 120)                                 # light goes on before the things that stand in front of it
        st.layer("far", far, x=st.t * 6, tone=.35, blur=3)     # far scenery: pale, soft, slow
        st.layer("ground", lambda L: ground(L.at(0, GROUND), 2400, seed=1), x=st.t * 20)
        with st.pen(600 + st.t * 60, GROUND) as p:             # a puppet: feet at (x, y), y-up inside the pen
            person(p, walk(st.t * 60), look={"hair": "wrap"})
        st.fireflies(20, seed=4)

    SCENES = [(0.0, s_title, "cut"), (line(1), s_village), (line(3), s_night, "curtain")]
    run_show(SCENES, cast=sheet)             # the last line; captions (the narration, in serif) are drawn for you

Everything is painted in order, like paper on paper: what is painted later is in front. A pen's holes (value 0) show whatever
was painted before, and its sheer values (1 to 254) are thin paper that lets some light through.
Each frame depends only on its time: nothing is remembered between frames, and anything random is seeded from fixed numbers.
"""
import math, random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageChops
import sfkit
from sfkit import font, ease

W, H, FPS, SS = 1920, 1080, 30, 2          # the screen, frames a second, and how much finer than the screen puppets are cut
GROUND = 900                               # the usual ground line: the dark earth below it is where the captions sit
INK = (17, 11, 10)                         # the colour of a shadow

sfkit.FONTS.update({"puppet": ("P052-Roman.otf", "C059-Roman.otf", "LiberationSerif-Regular.ttf", "DejaVuSerif.ttf"),
                    "puppet-italic": ("P052-Italic.otf", "C059-Italic.otf", "LiberationSerif-Italic.ttf", "DejaVuSerif.ttf"),
                    "puppet-bold": ("P052-Bold.otf", "C059-Bold.otf", "LiberationSerif-Bold.ttf", "DejaVuSerif-Bold.ttf")})

# colour gels: (the colour at the lamp, the colour at the edge of the screen)
GELS = {"amber": ((255, 218, 140), (188, 88, 26)), "gold": ((255, 234, 150), (228, 128, 24)), "dawn": ((255, 226, 196), (214, 108, 100)),
        "rose": ((255, 200, 190), (150, 50, 84)), "red": ((255, 148, 92), (126, 16, 14)), "ember": ((255, 176, 96), (70, 20, 16)),
        "teal": ((132, 222, 208), (10, 58, 82)), "night": ((104, 150, 214), (12, 20, 60)), "violet": ((218, 176, 236), (58, 28, 96)),
        "green": ((214, 236, 150), (38, 96, 52)), "storm": ((198, 204, 208), (46, 56, 70)), "parchment": ((252, 238, 208), (196, 154, 104)),
        "dark": ((60, 44, 40), (8, 5, 6))}


def clamp(x, a=0.0, b=1.0): return a if x < a else b if x > b else x
def lerp(a, b, k): return a + (b - a) * k
def mixc(a, b, k): return tuple(int(round(a[i] + (b[i] - a[i]) * k)) for i in range(3))
def span(T, a, b): return ease((T - a) / (b - a)) if b > a else float(T >= b)        # 0 before a, 1 after b, eased between
def pulse(T, a, b, fade=.3): return clamp(min((T - a) / fade, (b - T) / fade))        # 1 between a and b, with soft ends
def rnd(seed, n=1):
    """n fixed pseudo-random numbers in 0..1 for a seed: the same every frame and in every process."""
    r = random.Random(seed * 7919 + 13); return [r.random() for _ in range(n)] if n > 1 else r.random()


# ---------- the pen: cuts shapes out of black paper ----------
class Pen:
    """Draws filled shapes. A pen made by `.at(x, y, s, rot, flip)` has its own origin, size and turn, and is y-up: x is forward,
    y is up, so a puppet is written once standing at (0, 0) facing right and then put anywhere. v is the paper: 255 solid,
    0 a hole (lets the light through), between them sheer."""
    def __init__(self, draw, m=(1, 0, 0, 1, 0, 0), yup=False):
        self.d, self.m, self.yup = draw, m, yup; self.k = math.sqrt(abs(m[0] * m[3] - m[1] * m[2]))

    def P(self, x, y):
        a, b, c, d, e, f = self.m; return (a * x + c * y + e, b * x + d * y + f)

    def at(self, x, y, s=1.0, rot=0.0, flip=False):
        """A pen whose (0, 0) is at (x, y) here, scaled by s, turned rot degrees anticlockwise, mirrored if flip (facing left)."""
        r = math.radians(rot); co, si = math.cos(r) * s, math.sin(r) * s; fx = -1 if flip else 1; sy = 1 if self.yup else -1
        A = (fx * co, sy * fx * si, -si, sy * co, x, y); a, b, c, d, e, f = self.m
        return Pen(self.d, (a * A[0] + c * A[1], b * A[0] + d * A[1], a * A[2] + c * A[3], b * A[2] + d * A[3], a * A[4] + c * A[5] + e, b * A[4] + d * A[5] + f), True)

    def poly(self, pts, v=255):
        if len(pts) > 2: self.d.polygon([self.P(x, y) for x, y in pts], fill=v)

    def disc(self, x, y, r, v=255):
        cx, cy = self.P(x, y); r = r * self.k; self.d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=v)

    def oval(self, x, y, rx, ry, rot=0.0, v=255, a0=0, a1=360):
        """An ellipse turned rot degrees; a0..a1 draws only that part of it (a slice from the centre)."""
        r = math.radians(rot); co, si = math.cos(r), math.sin(r); n = 40; pts = [] if a1 - a0 >= 360 else [(x, y)]
        for i in range(n + 1):
            t = math.radians(a0 + (a1 - a0) * i / n); ex, ey = rx * math.cos(t), ry * math.sin(t); pts.append((x + ex * co - ey * si, y + ex * si + ey * co))
        self.poly(pts, v)

    def limb(self, a, b, ra, rb=None, v=255):
        """A tapered limb from a to b: round ends of radius ra and rb."""
        rb = ra if rb is None else rb; dx, dy = b[0] - a[0], b[1] - a[1]; L = math.hypot(dx, dy) or 1e-6; nx, ny = -dy / L, dx / L
        self.poly([(a[0] + nx * ra, a[1] + ny * ra), (b[0] + nx * rb, b[1] + ny * rb), (b[0] - nx * rb, b[1] - ny * rb), (a[0] - nx * ra, a[1] - ny * ra)], v)
        self.disc(a[0], a[1], ra, v); self.disc(b[0], b[1], rb, v)

    def line(self, pts, w=2.0, v=255):
        self.d.line([self.P(x, y) for x, y in pts], fill=v, width=max(1, int(round(w * self.k))), joint="curve")

    def curve(self, pts, w0, w1=None, v=255):
        """A line through pts that tapers from width w0 to w1 (a tail, a horn, a branch)."""
        w1 = w0 if w1 is None else w1; n = len(pts) - 1
        for i in range(n): self.limb(pts[i], pts[i + 1], lerp(w0, w1, i / n) / 2, lerp(w0, w1, (i + 1) / n) / 2, v)

    def ring(self, x, y, r, w=2.0, v=255):
        cx, cy = self.P(x, y); r = r * self.k; self.d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=v, width=max(1, int(round(w * self.k))))

    def diamond(self, x, y, rx, ry=None, v=0):
        ry = rx if ry is None else ry; self.poly([(x - rx, y), (x, y + ry), (x + rx, y), (x, y - ry)], v)


class _Cut:
    """`with` block behind Stage.pen: a sheet of paper the size of the puppet, cut by a Pen, then laid on the picture."""
    def __init__(self, img, x, y, s, rot, flip, reach, ss, color, a=1.0, soft=0):
        self.img, self.color, self.ss, self.a, self.soft = img, color, ss, a, soft; R = reach * s
        self.x0, self.y0 = int(max(0, math.floor(x - R))), int(max(0, math.floor(y - R * 1.45)))
        x1, y1 = int(min(img.width, math.ceil(x + R))), int(min(img.height, math.ceil(y + R * .55)))
        self.size = (max(1, x1 - self.x0), max(1, y1 - self.y0)); self.c = Image.new("L", (self.size[0] * ss, self.size[1] * ss), 0)
        self.pen = Pen(ImageDraw.Draw(self.c), (ss, 0, 0, ss, -self.x0 * ss, -self.y0 * ss)).at(x, y, s, rot, flip)

    def __enter__(self): return self.pen

    def __exit__(self, *exc):
        m = self.c.reduce(self.ss) if self.ss > 1 else self.c
        if self.soft: m = m.filter(ImageFilter.GaussianBlur(self.soft))
        if self.a < 1: m = m.point(lambda v: int(v * self.a))
        self.img.paste(self.color, (self.x0, self.y0), m)


# ---------- the lit screen ----------
_CACHE = {}


def _cached(key, make):
    if key not in _CACHE: _CACHE[key] = make()
    return _CACHE[key]


def _grain(size):
    w, h = size; rng = np.random.default_rng(7)
    def octave(div, amp):
        a = (rng.random((h // div + 2, w // div + 2)) * 255).astype(np.uint8)
        return (np.asarray(Image.fromarray(a).resize((w, h), Image.BICUBIC), np.float32) / 255 - .5) * amp
    g = octave(120, .10) + octave(30, .06) + octave(6, .04) + (rng.random((h, w)).astype(np.float32) - .5) * .06
    im = Image.fromarray(np.clip(234 + g * 255, 0, 255).astype(np.uint8)); d = ImageDraw.Draw(im); r = random.Random(3)
    for _ in range(w * h // 1800):                                                       # paper fibres
        x, y, a, L = r.random() * w, r.random() * h, r.random() * math.pi, 10 + r.random() * 46
        d.line([x, y, x + math.cos(a) * L, y + math.sin(a) * L], fill=234 + r.choice((-17, -11, 9, 13)), width=1)
    return Image.merge("RGB", [im.filter(ImageFilter.GaussianBlur(.6))] * 3)


def screen_image(gel="amber", gel2=None, k=0.0, lamp=(.5, .42), size=(W, H), dim=1.0, spread=1.0):
    """The lit paper screen as a picture: bright at the lamp, the gel's deep colour at the edges, with paper grain.
    gel2 and k blend toward a second gel; lamp is where the light sits (fractions of the screen); spread widens the bright part."""
    w, h = size; sw, sh = w // 8, h // 8; c0, c1 = GELS[gel] if isinstance(gel, str) else gel
    if gel2 is not None and k > 0:
        d0, d1 = GELS[gel2] if isinstance(gel2, str) else gel2; c0, c1 = mixc(c0, d0, k), mixc(c1, d1, k)
    y, x = np.mgrid[0:sh, 0:sw].astype(np.float32); d = np.hypot((x / sw - lamp[0]) * w / h, (y / sh - lamp[1])) / (1.02 * spread)
    kk = np.clip(d, 0, 1) ** 1.2; kk = kk * kk * (3 - 2 * kk); hot = np.exp(-(d / .34) ** 2) * .22
    a = np.array(c0, np.float32) * (1 - kk[..., None]) + np.array(c1, np.float32) * kk[..., None]; a += (255 - a) * hot[..., None]
    im = Image.fromarray(np.clip(a * dim, 0, 255).astype(np.uint8), "RGB").resize((w, h), Image.BICUBIC)
    return ImageChops.multiply(im, _cached(("grain", size), lambda: _grain(size)))


def _vignette():
    y, x = np.mgrid[0:H // 4, 0:W // 4].astype(np.float32); d = np.hypot((x / (W / 4) - .5) * 1.06, (y / (H / 4) - .5) * 1.18) * 2
    v = 1 - np.clip(d - .62, 0, 1) ** 1.7 * .78
    return Image.merge("RGB", [Image.fromarray((v * 255).astype(np.uint8)).resize((W, H), Image.BICUBIC)] * 3)


def _blob():
    y, x = np.ogrid[-128:128, -128:128]; d = np.sqrt(x * x + y * y) / 128.0
    return Image.fromarray((np.clip(1 - d, 0, 1) ** 2.3 * 255).astype(np.uint8))


def _text_mask(text, size, style, spacing=0):
    f = font(size, style); d0 = ImageDraw.Draw(Image.new("L", (4, 4)))
    if spacing:
        ws = [d0.textlength(ch, font=f) + spacing for ch in text]; w = int(sum(ws)) + 8; asc, desc = f.getmetrics()
        im = Image.new("L", (w, asc + desc + 8), 0); d = ImageDraw.Draw(im); x = 4
        for ch, cw in zip(text, ws): d.text((x, 4), ch, font=f, fill=255); x += cw
        return im
    l, t, r, b = d0.textbbox((0, 0), text, font=f); asc, desc = f.getmetrics()
    im = Image.new("L", (r - l + 8, asc + desc + 8), 0); ImageDraw.Draw(im).text((4 - l, 4), text, font=f, fill=255); return im


def _wrap(text, f, width):
    d0 = ImageDraw.Draw(Image.new("L", (4, 4)))
    if d0.textlength(text, font=f) <= width: return [text]
    words = text.split(); best = None
    for i in range(1, len(words)):                       # two lines, as even as they can be
        a, b = " ".join(words[:i]), " ".join(words[i:]); la, lb = d0.textlength(a, font=f), d0.textlength(b, font=f)
        if best is None or max(la, lb) < best[0]: best = (max(la, lb), [a, b])
    return best[1]


def caption(img, text, a=1.0, y=None, size=46):
    """The narration at the bottom in an elegant serif: cream letters with a soft dark shadow, one or two lines."""
    if a <= 0 or not text: return
    def make():
        f = font(size, "puppet-italic"); rows = _wrap(text, f, W - 420); lh = int(size * 1.28); hh = lh * len(rows) + 40
        m = Image.new("L", (W, hh), 0); d = ImageDraw.Draw(m)
        for i, r in enumerate(rows): d.text((W / 2, 20 + i * lh + lh / 2), r, font=f, fill=255, anchor="mm")
        sh = m.filter(ImageFilter.GaussianBlur(7)).point(lambda v: min(255, v * 3)); rgba = Image.new("RGBA", (W, hh), (8, 5, 5, 0)); rgba.putalpha(sh.point(lambda v: int(v * .82)))
        top = Image.new("RGBA", (W, hh), (255, 238, 204, 0)); top.putalpha(m); rgba.alpha_composite(top); return rgba
    strip = _cached(("cap", text, size), make); yy = int((H - 62 if y is None else y) - strip.height / 2)
    if a < 1: strip = strip.copy(); strip.putalpha(strip.getchannel("A").point(lambda v: int(v * a)))
    img.paste(strip, (0, yy), strip)


def _curtain_half():
    cw = 1010; x = np.arange(cw, dtype=np.float32); y = np.arange(H, dtype=np.float32)[:, None]
    fold = .5 + .5 * np.sin(x / 31.0 + 1.6 * np.sin(x / 83.0)); fold = fold ** 1.5; shade = (.30 + .70 * fold) * (1 - .35 * (y / H) ** 2) * (.72 + .28 * np.minimum(1, y / 160))
    a = np.stack([shade * 150, shade * 22, shade * 26], -1); a[:, -16:, :] = np.array([196, 150, 62]) * (.55 + .45 * fold[-16:, None]) * .8      # gold edge
    a[:, -19:-16, :] = 20
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8), "RGB")


def curtain(img, k):
    """Two heavy red curtains drawn across the picture from the wings: k = 0 open, 1 closed."""
    if k <= 0: return
    left = _cached("curtain", _curtain_half); k = clamp(k); x = int((k - 1) * 990) - 20
    img.paste(left, (x, 0)); img.paste(left.transpose(Image.FLIP_LEFT_RIGHT), (W - 1010 - x, 0))


# ---------- the stage: one frame being painted ----------
class Stage:
    def __init__(self, T=0.0, t=0.0, dur=1.0, name="", size=(W, H)):
        self.T, self.t, self.dur, self.name = T, t, dur, name; self.img = Image.new("RGB", size, (0, 0, 0)); self.ink = INK

    # -- the screen and its light --
    def backdrop(self, gel="amber", gel2=None, k=0.0, lamp=(.5, .42), dim=1.0, spread=1.0):
        """Light the screen through a colour gel (see GELS). gel2 and k (0..1) blend toward another: the mood changing."""
        self.img.paste(screen_image(gel, gel2, k, lamp, self.img.size, dim, spread))

    def glow(self, x, y, r, color=(255, 236, 190), a=1.0, add=False):
        """Soft light of radius r around (x, y), laid over what is already painted. Paint it before the things it shines behind."""
        r = int(r)
        if a <= 0 or r < 2: return
        g = _cached("blob", _blob).resize((2 * r, 2 * r), Image.BILINEAR)
        spr = Image.merge("RGB", [g.point(lambda v, c=c: int(v * c * a / 255)) for c in color]); box = (int(x - r), int(y - r))
        reg = self.img.crop((box[0], box[1], box[0] + 2 * r, box[1] + 2 * r))
        self.img.paste((ImageChops.add if add else ImageChops.screen)(reg, spr), box)

    def disc(self, x, y, r, color=(255, 246, 220), bite=None):
        """A flat bright disc (the moon, the sun). bite=(dx, dy, r2) cuts a second circle out of it: a crescent."""
        s = 4; n = int(r * 2 + 4); m = Image.new("L", (n * s, n * s), 0); d = ImageDraw.Draw(m); c = n * s / 2
        d.ellipse([c - r * s, c - r * s, c + r * s, c + r * s], fill=255)
        if bite: bx, by, br = bite; d.ellipse([c + (bx - br) * s, c + (by - br) * s, c + (bx + br) * s, c + (by + br) * s], fill=0)
        self.img.paste(color, (int(x - n / 2), int(y - n / 2)), m.reduce(s))

    def moon(self, x, y, r=90, color=(255, 248, 226), crescent=False, a=1.0):
        self.glow(x, y, r * 4.2, color, .42 * a); self.glow(x, y, r * 1.9, color, .5 * a)
        self.disc(x, y, r, mixc((0, 0, 0), color, a) if a < 1 else color, bite=(r * .42, -r * .12, r * .92) if crescent else None)
        if not crescent:
            for i, (dx, dy, rr) in enumerate(((-.3, -.25, .2), (.25, .2, .26), (-.12, .42, .12), (.38, -.36, .1))):      # faint seas
                with self.pen(x + dx * r, y + dy * r, reach=r, color=mixc(color, (120, 110, 100), .5), a=.22 * a) as p: p.disc(0, 0, rr * r)

    def sun(self, x, y, r=120, color=(255, 244, 206), a=1.0):
        self.glow(x, y, r * 5, color, .5 * a); self.glow(x, y, r * 2.2, color, .7 * a); self.disc(x, y, r, color)

    def rays(self, x, y, n=14, turn=0.0, r=1500, v=34, color=(255, 240, 200), width=.5):
        """A fan of pale light rays from (x, y), turned by `turn` degrees: for a title, a sunrise, a wonder."""
        size = self.img.size; m = Image.new("L", (size[0] // 2, size[1] // 2), 0); d = ImageDraw.Draw(m)
        for i in range(n):
            a0 = math.radians(turn + 360 * i / n); a1 = a0 + math.radians(360 / n * width)
            d.polygon([(x / 2, y / 2), (x / 2 + math.cos(a0) * r, y / 2 + math.sin(a0) * r), (x / 2 + math.cos(a1) * r, y / 2 + math.sin(a1) * r)], fill=v)
        self.img.paste(color, (0, 0), m.resize(size, Image.BILINEAR).filter(ImageFilter.GaussianBlur(3)))

    def shade(self, a, color=(0, 0, 0)):
        """Darken (or tint) the whole picture so far by a (0..1): a lamp dimming, a red flash."""
        if a > 0: self.img.paste(Image.blend(self.img, Image.new("RGB", self.img.size, color), clamp(a)))

    def dusk(self, h=300, a=.7, color=(6, 4, 5)):
        """Darken the bottom h pixels, deepest at the edge: a floor of shadow for the captions when a scene has no ground."""
        w, hh = self.img.size; g = Image.linear_gradient("L").resize((w, int(h))).point(lambda v: int(v * a)); self.img.paste(color, (0, hh - int(h)), g)

    # -- paper --
    def pen(self, x=0.0, y=0.0, s=1.0, rot=0.0, flip=False, reach=560, ss=SS, color=None, a=1.0, soft=0):
        """`with st.pen(x, y, s, rot, flip) as p:` cuts a puppet whose origin (its feet) is at (x, y). reach is how far from the
        origin it can extend at s=1 (make it larger for a wide thing). color: paper other than black; a: how solid; soft: blur."""
        return _Cut(self.img, x, y, s, rot, flip, reach, ss, self.ink if color is None else color, a, soft)

    def layer(self, key, fn, x=0.0, y=0.0, tone=1.0, blur=0.0, width=None, height=None, color=None):
        """A sheet of scenery, cut once by fn(L) and kept for the whole scene (L is a pen in screen pixels: use L.at(x, y) for
        each thing). x, y slide it (parallax: far layers move less); tone below 1 makes it paler, blur softer: farther from
        the screen. The sheet is 800 wider than the screen unless width says otherwise; height makes a tall one, to climb past."""
        w = int(width or self.img.width + 800); hh = int(height or self.img.height)
        def make():
            c = Image.new("L", (w * SS, hh * SS), 0); fn(Pen(ImageDraw.Draw(c), (SS, 0, 0, SS, 0, 0))); m = c.reduce(SS)
            if blur: m = m.filter(ImageFilter.GaussianBlur(blur))
            return m.point(lambda v: int(v * tone)) if tone < 1 else m
        m = _cached(("layer", self.name, key, w, hh, tone, blur), make); self.img.paste(self.ink if color is None else color, (int(round(-x)), int(round(y))), m)

    def text(self, x, y, text, size=60, style="puppet", a=1.0, color=None, spacing=0, anchor="mm"):
        """Words on the screen, cut like the puppets (ink by default). anchor: first letter l/m/r, second t/m/b."""
        if a <= 0: return
        m = _cached(("text", text, size, style, spacing), lambda: _text_mask(text, size, style, spacing))
        if a < 1: m = m.point(lambda v: int(v * a))
        ox = {"l": 0, "m": m.width / 2, "r": m.width}[anchor[0]]; oy = {"t": 0, "m": m.height / 2, "b": m.height}[anchor[1]]
        self.img.paste(self.ink if color is None else color, (int(x - ox), int(y - oy)), m)

    # -- small lights --
    def spark(self, x, y, r=10, color=(255, 236, 170), a=1.0):
        """A point of light with a halo: a firefly, a star, an ember."""
        if a <= 0 or not (-r < x < self.img.width + r and -r < y < self.img.height + r): return
        self.glow(x, y, r, color, a * .8); self.glow(x, y, max(3, r * .3), mixc(color, (255, 255, 255), .5), a, add=True)

    def stars(self, n=70, seed=1, ymax=560, a=1.0, color=(255, 246, 224)):
        for i in range(n):
            u = rnd(seed * 1000 + i, 5); tw = .55 + .45 * math.sin(self.T * (1 + u[2] * 2.4) + u[3] * 30)
            self.spark(u[0] * self.img.width, u[1] * ymax, 5 + u[4] * 9, color, a * tw * (.5 + .5 * u[4]))

    def fireflies(self, n=24, seed=1, box=(0, 360, W, GROUND - 20), color=(214, 255, 150), size=1.0, a=1.0):
        for i in range(n):
            u = rnd(seed * 1000 + i, 6); T = self.T
            x = lerp(box[0], box[2], u[0]) + 60 * math.sin(T * (.3 + u[2] * .5) + u[3] * 9) + 24 * math.sin(T * 1.3 + u[4] * 20)
            y = lerp(box[1], box[3], u[1]) + 36 * math.sin(T * (.4 + u[4] * .5) + u[5] * 9)
            self.spark(x, y, (12 + u[5] * 12) * size, color, a * clamp(.2 + 1.1 * math.sin(T * (.9 + u[3] * 1.2) + u[0] * 40)))

    def embers(self, x, y, n=18, seed=2, rise=320, spread=90, color=(255, 170, 70), size=1.0, a=1.0):
        """Sparks rising from (x, y), each on its own endless loop."""
        for i in range(n):
            u = rnd(seed * 1000 + i, 4); life = 1.6 + u[1] * 2.2; k = ((self.T + u[0] * 9) / life) % 1.0
            ex = x + (u[2] - .5) * spread * (.3 + k) + 14 * math.sin(k * 9 + u[3] * 20); ey = y - k ** .8 * rise * (.5 + u[3] * .6)
            self.spark(ex, ey, (7 + u[2] * 8) * size, color, a * (1 - k) ** 1.4)

    def fire(self, x, y, size=1.0, seed=5):
        """A fire's light at (x, y): flickering glows, flame tongues of light, and embers. Cut the logs with a pen (see puppets.logs)."""
        T = self.T; f = .82 + .12 * math.sin(T * 9.1 + seed) + .06 * math.sin(T * 23.7)
        self.glow(x, y - 30 * size, 330 * size * f, (255, 150, 60), .55); self.glow(x, y - 30 * size, 130 * size * f, (255, 214, 130), .8)
        for i, (col, hh, ww, dx) in enumerate((((255, 150, 50), 118, 34, -14), ((255, 150, 50), 96, 30, 20), ((255, 196, 90), 92, 26, 2), ((255, 238, 190), 54, 15, 0))):
            ph = T * (6.3 + i * 1.7) + i * 2.1 + seed; hh = hh * (.86 + .14 * math.sin(ph * 1.3)); sway = 16 * math.sin(ph) + 7 * math.sin(ph * 2.3)
            side = lambda sg: [(sway * q * q + sg * ww * math.sin(math.pi * min(1, q * 1.08)) ** .8 * (1 - q * .55), hh * q) for q in (k / 9 for k in range(10))]
            with self.pen(x + dx * size, y, size, reach=170, color=col, soft=1.2) as p: p.poly(side(-1) + side(1)[::-1])
        self.embers(x, y - 50 * size, 14, seed, 300 * size, 80 * size)

    def dust(self, n=40, seed=3, color=(255, 240, 200), a=.5, drift=(14, -6)):
        """Slow motes hanging in the lamp light."""
        w, h = self.img.size
        for i in range(n):
            u = rnd(seed * 1000 + i, 4)
            x = (u[0] * w + self.T * drift[0] * (.4 + u[2])) % w; y = (u[1] * h * .8 + self.T * drift[1] * (.4 + u[3]) + 20 * math.sin(self.T * .6 + u[2] * 20)) % (h * .8)
            self.spark(x, y, 4 + u[3] * 6, color, a * (.4 + .6 * u[2]))

    def snow(self, n=120, seed=4, color=(255, 255, 255), wind=30, fall=90, a=.9):
        w, h = self.img.size
        for i in range(n):
            u = rnd(seed * 1000 + i, 4); sp = .5 + u[2]
            self.spark((u[0] * w + self.T * wind * sp + 26 * math.sin(self.T * 1.1 + u[3] * 20)) % w, (u[1] * h + self.T * fall * sp) % h, 4 + u[2] * 7, color, a * (.5 + .5 * u[3]))

    def rain(self, n=140, seed=6, a=.5, slant=.28, speed=1500, color=(214, 226, 236)):
        w, h = self.img.size; m = Image.new("L", (w, h), 0); d = ImageDraw.Draw(m)
        for i in range(n):
            u = rnd(seed * 1000 + i, 3); y = (u[1] * h + self.T * speed * (.7 + .6 * u[2])) % (h + 80) - 40; x = (u[0] * (w + 400) - 200) - y * slant; L = 34 + 30 * u[2]
            d.line([x, y, x - L * slant, y + L], fill=int(255 * a * (.5 + .5 * u[2])), width=2)
        self.img.paste(color, (0, 0), m)


# ---------- cards ----------
def card_frame(L, w=W, h=H):
    """An ornamental border, cut as thin lines: two rules and a small diamond flourish in each corner."""
    for inset, wd in ((54, 5), (70, 2)):
        L.line([(inset, inset), (w - inset, inset), (w - inset, h - inset), (inset, h - inset), (inset, inset)], wd)
    for cx, cy in ((54, 54), (w - 54, 54), (54, h - 54), (w - 54, h - 54)):
        L.poly([(cx - 26, cy), (cx, cy - 26), (cx + 26, cy), (cx, cy + 26)]); L.poly([(cx - 12, cy), (cx, cy - 12), (cx + 12, cy), (cx, cy + 12)], 0)
    for i in range(1, 24):
        for yy in (54, h - 54): L.poly([(w * i / 24 - 7, yy), (w * i / 24, yy - 7), (w * i / 24 + 7, yy), (w * i / 24, yy + 7)])


def flourish(p, w=260):
    """A small ornament for under a title (the pen's origin is its middle)."""
    p.limb((-w, 0), (-18, 0), .8, 2.4); p.limb((18, 0), (w, 0), 2.4, .8); p.diamond(0, 0, 13, 13, 255); p.diamond(0, 0, 5, 5, 0)
    for s in (-1, 1): p.diamond(s * 34, 0, 6, 6, 255); p.disc(s * (w + 12), 0, 3.5)


def title_card(st, title, sub="", gel="amber", t=None, y=430, size=118, rays=True):
    """A title on the lit screen inside an ornamental border: the letters fade in as ink, then the rule and the smaller line."""
    t = st.t if t is None else t; st.backdrop(gel, lamp=(.5, .44), spread=1.1)
    if rays: st.rays(W / 2, H * .44, 16, st.T * 3.0, v=26)
    st.layer("card frame", card_frame, width=W, tone=.9)
    st.text(W / 2, y, title, size, "puppet-bold", ease(t / .9), spacing=size * .05)
    with st.pen(W / 2, y + size * .86, reach=400, a=ease((t - .5) / .7)) as p: flourish(p, 250)
    if sub: st.text(W / 2, y + size * 1.52, sub, int(size * .40), "puppet-italic", ease((t - .9) / .8))


def cast_sheet(title, items, cols=5, gel="parchment", cell=(384, 470)):
    """A sheet to check the puppets on. items = [(label, draw(p)), ...] or (label, draw, scale): draw gets a pen whose origin is
    the feet, facing right. Returns the picture."""
    rows = (len(items) + cols - 1) // cols; size = (cols * cell[0], 130 + rows * cell[1]); st = Stage(size=size); st.img.paste(screen_image(gel, size=size, lamp=(.5, .4), spread=1.6))
    st.text(size[0] / 2, 66, title, 54, "puppet-bold", spacing=3)
    for i, it in enumerate(items):
        label, fn = it[0], it[1]; s = it[2] if len(it) > 2 else 1.0
        cx = (i % cols + .5) * cell[0]; gy = 130 + (i // cols) * cell[1] + cell[1] - 76
        with st.pen(cx, gy + 3, reach=cell[0] / 2, a=.5) as p: p.limb((-cell[0] * .4, 0), (cell[0] * .4, 0), 1.5)
        with st.pen(cx, gy, s, reach=max(cell) / s) as p: fn(p)
        st.text(cx, gy + 40, label, 26, "puppet-italic")
    return st.img


# ---------- the show ----------
def run_show(SCENES, cast=None, captions=True, no_caption=(), dur=None, curtains=True, argv=None):
    """SCENES = [(start_seconds, scene_fn), ...] or (start, scene_fn, how): how the scene arrives - "dissolve" (the default),
    "cut", "fade" (through the dark) or "curtain" (the curtains close on the scene before and open on this one).
    scene_fn(st) paints one frame on a Stage. The narration is drawn as captions unless captions=False; no_caption lists line
    numbers to leave out (a line spoken over a title card). The film opens and closes with the curtains unless curtains=False.
    The last line of a story's film/video.py; story-forge runs it as `pyfilm <story> cast | stills 4,12.5 | render`."""
    DUR = sfkit.DUR if dur is None else dur; S = sorted([(s[0], s[1], s[2] if len(s) > 2 else "dissolve") for s in SCENES], key=lambda s: s[0]); vig = _vignette()
    LEN = {"dissolve": .6, "fade": .45, "curtain": .7}

    def paint(i, T):
        s0, fn, _ = S[i]; s1 = S[i + 1][0] if i + 1 < len(S) else DUR; st = Stage(T, T - s0, s1 - s0, fn.__name__); fn(st); return st.img

    def frame(n):
        T = n / FPS; i = max([j for j, s in enumerate(S) if T >= s[0]] or [0]); s0, _, how = S[i]; t = T - s0; img = paint(i, T)
        nxt = S[i + 1] if i + 1 < len(S) else None; cur = 0.0
        if i > 0 and how == "dissolve" and t < LEN[how]: img = Image.blend(paint(i - 1, T), img, ease(t / LEN[how]))
        if i > 0 and how == "fade" and t < LEN[how]: img = Image.blend(Image.new("RGB", img.size), img, ease(t / LEN[how]))
        if i > 0 and how == "curtain" and t < LEN[how]: cur = 1 - ease(t / LEN[how])
        if nxt and nxt[2] == "fade" and nxt[0] - T < LEN["fade"]: img = Image.blend(Image.new("RGB", img.size), img, ease((nxt[0] - T) / LEN["fade"]))
        if nxt and nxt[2] == "curtain" and nxt[0] - T < LEN["curtain"]: cur = ease(1 - (nxt[0] - T) / LEN["curtain"])
        if curtains: cur = max(cur, 1 - ease((T - .15) / 1.3), ease(1 - (DUR - .25 - T) / 1.4))
        else: img = Image.blend(Image.new("RGB", img.size), img, clamp(min(T / .5, (DUR - T) / 1.2)))
        img = ImageChops.multiply(img, vig); curtain(img, cur)
        if captions:
            for l in sfkit.LINES:
                if l["i"] not in no_caption: caption(img, l["text"], pulse(T, l["start"] - .05, l["end"] + .3, .2))
        return img
    sfkit.run(frame, dur=DUR, fps=FPS, size=(W, H), cast=cast, argv=argv)
