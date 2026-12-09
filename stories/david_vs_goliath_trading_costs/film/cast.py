"""The people of this film, each defined once so they stay the same in every shot. All of them are invented: no real person is drawn
(the paper's author appears only as a name on a card).
Maya is a trader with one large order to fill. She is drawn chest-up in the realistic-toon style (calm() is the engine's bust with the
stern face taken off) and as a small full figure for wide and comic beats. The seller is whoever is on the other side of her trades.
The giant is the market: an original towering silhouette made of price bars, with no face, armour or weapon. It is a metaphor for
"everyone else", as the paper frames it, and nothing is ever done to it. sheet() is the character sheet (`pyfilm <story> cast`)."""
import math
import da2
from da2 import *

MAYA = person("Maya, a trader", age="adult", skin="#c98d62", hair="#241a18", style="bun", top="#2f6f7a", bottom="#262a36", shirt="#efe7d6", accent="#e0a23a", outfit="coat", jaw="narrow", eyes="#3a2a1e")
SELLER = person("A seller", age="adult", skin="#f1c9a0", hair="#8a5a34", style="parted", top="#7a4a5a", bottom="#2b2a33", shirt="#e9e2d0", accent="#58c4b6", outfit="vest", jaw="round", glasses=True)
GIANT_C = (11, 13, 22)


def _soft_bust():
    """The engine's bust with a gentler face, made from its own source so the two stay in step: relaxed, thinner brows that do not
    slant inward, and eyes a little less narrowed. Nothing in the engine is changed."""
    import inspect
    src = inspect.getsource(da2.bust)
    for old, new in (('"smile": (-71.3, -72.4)', '"smile": (-73.1, -72.3)'), ('(1.25 if spec["age"] != "child" and not dress else .8)', '.8'), ('else 1.75) * u', 'else 2.05) * u'),
                     ('dy = {"smile": -1.5,', 'dy = {"smile": -2.3,'), ('def bust(', 'def soft_bust(')):
        assert old in src, old
        src = src.replace(old, new)
    ns = {}; exec(src, da2.__dict__, ns); return ns["soft_bust"]


soft_bust = _soft_bust()


def calm(img, spec, cx, by, h=820, T=0.0, face=0, expr="smile", light=-1, **kw):
    """A bust with a face at ease (the softened engine bust)."""
    soft_bust(img, spec, cx, by, h=h, T=T, face=face, expr=expr, light=light, **kw)


# ------------------------------------------------------------------ the giant: the market, everyone else
_HALF = [(4, -83), (13, -82), (30, -77), (37, -66), (40, -48), (41, -30), (36, -27), (31, -31), (29, -52), (25, -60), (23, -44), (22, -30), (23, -12), (24, 0), (7, 0), (5, -16), (0, -31)]


@static
def _giant(h, rim, bars, seed):
    u = h / 100.0; w = int(92 * u); hh = int(104 * u); cx = w / 2; by = hh - 2 * u
    pts = [(cx + a * u, by + b * u) for a, b in _HALF] + [(cx - a * u, by + b * u) for a, b in reversed(_HALF[:-1])]
    mask = Image.new("L", (w * 2, hh * 2), 0); d = ImageDraw.Draw(mask)
    d.polygon([(x * 2, y * 2) for x, y in smooth(pts, 5)], fill=255); d.ellipse([(cx - 9.5 * u) * 2, (by - 101 * u) * 2, (cx + 9.5 * u) * 2, (by - 80 * u) * 2], fill=255)
    mask = mask.resize((w, hh), Image.LANCZOS)
    body = Image.new("RGB", (w, hh), GIANT_C)
    if bars:                                                               # the giant is made of everyone else's trades: rows of small price bars
        d = ImageDraw.Draw(body); R = random.Random(seed); step = max(7, int(2.6 * u)); row = max(26, int(10.5 * u))
        for ry in range(int(by - 80 * u), int(by), row):
            lvl = ry + row * .5
            for x in range(4, w - 4, step):
                up = R.random() < .5; lvl += (R.random() - .5) * row * .22; lvl = min(max(lvl, ry + row * .25), ry + row * .75); bh = (R.random() * .22 + .06) * row
                c = mix(GIANT_C, "#58c4b6" if up else "#e8907a", .34 + R.random() * .22)
                d.line([(x + step * .3, lvl - bh * .8), (x + step * .3, lvl + bh * .8)], fill=c, width=1); d.rectangle([x, lvl - bh / 2, x + step * .62, lvl + bh / 2], fill=c)
    sp = body.convert("RGBA"); sp.putalpha(mask)
    if rim:
        a = mask; sh = ImageChops.offset(a, int(-.9 * u) or -3, int(.5 * u) or 2); edge = ImageChops.subtract(a, sh); sp.paste(rgb(rim) + (255,), (0, 0), edge); sp.putalpha(a)
    return sp


def giant(img, x, y, h=900, T=0.0, rim="#e8907a", bars=True, k=1.0, seed=3):
    """The market as a towering figure, feet at (x, y), h px tall, breathing slowly. k: opacity. Two dim lights where eyes would be."""
    sp = _giant(int(h), rim, bars, seed); yy = y + math.sin(T * .9) * h * .004
    put(img, sp, x, yy + 2 * h / 100, "mb", alpha=k)
    if k > .5:
        for sg in (-1, 1): glow(img, x + sg * h * .034, yy - h * .9, h * .035, "#ffd9a0", .5 + .2 * math.sin(T * 1.3))


def sheet():
    def gi(**kw):
        def f(img, cx, cy): giant(img, cx, cy + 165, 330, T=1.0, **kw)
        return f
    def cb(spec, **kw):
        def f(img, cx, cy):
            cell = img.crop((cx - 150, cy - 190, cx + 150, cy + 170)); calm(cell, spec, 150, 372, h=350, tilt=0, bob=False, blink=False, **kw); img.paste(cell, (cx - 150, cy - 190))
        return f
    def fig(img, cx, cy): figure(img, cx, cy + 160, 300, "stand", rim="#e0a23a", T=1.0)
    return cast_sheet("David vs Goliath: the cast", [MAYA, SELLER],
                      extras=[("MAYA AT EASE", cb(MAYA)), ("MAYA WORRIED", cb(MAYA, expr="worried")), ("MAYA, FAR OFF", fig), ("THE GIANT", gi()), ("GIANT, PLAIN", gi(bars=False, rim="#7fb4e8")), ("SELLER AT EASE", cb(SELLER))])
