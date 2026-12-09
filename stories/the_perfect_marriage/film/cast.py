"""The people of this film, each defined once. All are invented: no real person is drawn (the paper's author appears as a name on a card).
Mira is the adult who lives the problem: two markets of different sizes on her desk. She is drawn chest-up in the realistic-toon style
with a softened face (calm()). The three ideas are chibi characters, each carrying the thing that stands for the idea:
  Bea   a lens of two overlapping rings   overlap: the Bhattacharyya distance
  Jules a lantern                          a faithful shadow: the Johnson-Lindenstrauss Lemma
  Cora  a pendulum                         what moves together: covariance
Their initials are a memory aid only. sheet() is the character sheet (`pyfilm the_perfect_marriage cast`)."""
import math
import da2
from da2 import *

TEAL, AMB, ROSE = "#58c4b6", "#f2b04a", "#b79ae8"
MIRA = person("Mira", age="adult", skin="#c98d62", hair="#241a17", style="bun", top="#3f5a78", bottom="#2b2a33", shirt="#e9e2d0", accent="#b9873a", outfit="coat", jaw="narrow", eyes="#3a2a20")
BEA = person("Bea · overlap", age="adult", skin="#f1c9a0", hair="#7a3a22", style="long", top="#2f8f86", bottom="#24504c", shirt="#e9f2ee", accent="#58c4b6", outfit="dress", jaw="round")
JULES = person("Jules · shadow", age="adult", skin="#8a5a3c", hair="#1c1512", style="curly", top="#c8862a", bottom="#3a2c22", shirt="#f3e6c8", accent="#f2b04a", outfit="vest", jaw="round")
CORA = person("Cora · moving together", age="child", skin="#e0b088", hair="#2a1d14", style="pigtails", top="#7a5ac0", bottom="#3a2a4e", shirt="#efe6f8", accent="#b79ae8", outfit="shirt", jaw="round")


def _soft_bust():
    """The engine's bust with a gentler face, made from its own source so the two stay in step (the way why_we_meditate does it):
    relaxed, thinner brows that do not slant inward, and eyes a little less narrowed. Nothing in the engine is changed."""
    import inspect
    src = inspect.getsource(da2.bust)
    for old, new in (('"smile": (-71.3, -72.4)', '"smile": (-73.1, -72.3)'), ('(1.25 if spec["age"] != "child" and not dress else .8)', '.8'), ('else 1.75) * u', 'else 2.05) * u'),
                     ('dy = {"smile": -1.5,', 'dy = {"smile": -2.3,'), ('def bust(', 'def soft_bust(')):
        assert old in src, old
        src = src.replace(old, new)
    ns = {}; exec(src, da2.__dict__, ns); return ns["soft_bust"]


soft_bust = _soft_bust()


def calm(img, spec, cx, by, h=820, T=0.0, face=0, expr="smile", light=-1, **kw):
    """Mira's bust with a face at ease (expr: smile, neutral, worried, surprised)."""
    soft_bust(img, spec, cx, by, h=h, T=T, face=face, expr=expr, light=light, **kw)


# ------------------------------------------------------------------ the three things the ideas carry
def lens(img, x, y, s=1.0, sep=1.0, k=1.0, handle=True, color=TEAL, rot=0.0):
    """Bea's lens: two rings that overlap, on a handle; the shared part is lit. (x, y) is the middle of the pair. sep: 0 (one on the other) to 2 (apart)."""
    r = 46 * s; d = r * .62 * sep; m = 8 + (150 * s if rot else 0); bx = (x - d - r - m, y - r - m, x + d + r + m, y + r + 70 * s + 8)
    p = Pen(bx)
    if handle: p.limb([(x, y + r * .9), (x, y + r + 58 * s)], "#6b4524", 11 * s, 3)
    A = lambda cx: (cx - r, y - r, cx + r, y + r)
    p.ell(A(x - d), (150, 226, 214), 0); p.ell(A(x + d), (150, 226, 214), 0)
    if d < r:                                                                        # the lens-shaped shared part
        a = math.acos(d / r); h = r * math.sin(a); n = 14; pts = []
        for i in range(n + 1): t = -a + 2 * a * i / n; pts.append((x - d + r * math.cos(t), y + r * math.sin(t)))
        for i in range(n + 1): t = math.pi - a + 2 * a * i / n; pts.append((x + d + r * math.cos(t), y + r * math.sin(t)))
        p.poly(pts, "#fff2c0", 0)
    p.ell(A(x - d), None, 5 * s, shade(color, .55)); p.ell(A(x + d), None, 5 * s, shade(color, .55))
    p.ell(A(x - d), None, 3 * s + 2); p.ell(A(x + d), None, 3 * s + 2)
    sp = p.image()
    if rot: sp = sp.rotate(rot, resample=Image.BICUBIC, center=(x - int(math.floor(bx[0])), y + r + 58 * s - int(math.floor(bx[1]))))
    put(img, sp, bx[0], bx[1], "lt", alpha=k)


def lantern(img, x, y, s=1.0, lit=1.0, T=0.0, ring=True):
    """Jules's lantern, hanging from (x, y): a ring, a cap, a glass with a flame."""
    if lit > 0: glow(img, x, y + 62 * s, 210 * s, "#ffcf7a", lit * (.62 + .06 * math.sin(T * 7)))
    with Pen((x - 50 * s, y - 14 * s, x + 50 * s, y + 124 * s)).on(img) as p:
        if ring: p.ell((x - 12 * s, y - 8 * s, x + 12 * s, y + 16 * s), None, 4 * s)
        p.poly([(x - 30 * s, y + 34 * s), (x - 16 * s, y + 14 * s), (x + 16 * s, y + 14 * s), (x + 30 * s, y + 34 * s)], "#3a2c22", 3)
        p.rbox((x - 26 * s, y + 34 * s, x + 26 * s, y + 98 * s), 6 * s, mix("#3a3426", "#ffe9a8", clamp(lit)), 3)
        f = 1 + .12 * math.sin(T * 11)
        if lit > 0: p.blob([(x, y + 48 * s - 6 * s * f), (x + 9 * s, y + 74 * s), (x, y + 88 * s), (x - 9 * s, y + 74 * s)], "#ff9a2a", 2)
        p.line([(x - 26 * s, y + 34 * s), (x - 26 * s, y + 98 * s)], OUT, 3); p.line([(x + 26 * s, y + 34 * s), (x + 26 * s, y + 98 * s)], OUT, 3)
        p.rbox((x - 32 * s, y + 98 * s, x + 32 * s, y + 114 * s), 4 * s, "#3a2c22", 3)


def pendulum(img, x, y, L=120, ang=0.0, s=1.0, color=ROSE, bar=True):
    """Cora's pendulum hanging from (x, y), swung ang degrees (positive to the right). Returns the bob's centre."""
    a = math.radians(ang); bx, by = x + math.sin(a) * L, y + math.cos(a) * L; r = 20 * s
    with Pen((x - L - r - 20, y - 16, x + L + r + 20, y + L + r + 8)).on(img) as p:
        if bar: p.limb([(x - 26 * s, y), (x + 26 * s, y)], "#6b4524", 9 * s, 3)
        p.line([(x, y), (bx, by)], OUT, 3.5 * s)
        p.ell((bx - r, by - r, bx + r, by + r), color, 4); p.chord((bx - r, by - r, bx + r, by + r), -50, 110, shade(color, .75)); p.ell((bx - r, by - r, bx + r, by + r), None, 4)
        p.ell((bx - r * .5, by - r * .55, bx - r * .1, by - r * .15), lite(color, 1.5), 0)
    return bx, by


def swing(T, period=2.4, amp=26, phase=0.0): return amp * math.sin(2 * math.pi * T / period + phase)


# ------------------------------------------------------------------ the three ideas, each with its thing
def bea(img, x, y, h=360, T=0.0, face=1, expr="smile", walk=False, sep=1.0, **kw):
    fd = face or 1; u = h / 100
    chibi(img, BEA, x, y, h=h, T=T, face=face, expr=expr, walk=walk, arms="reach", **kw)
    s = h / 360 * .9; lens(img, x + fd * 27 * u, y - 69 * u - 96 * s, s, sep, rot=-fd * 28)


def jules(img, x, y, h=360, T=0.0, face=-1, expr="smile", walk=False, lit=1.0, **kw):
    fd = face or 1; u = h / 100
    lantern(img, x + fd * 27 * u, y - 68 * u, h / 360 * .95, lit, T)
    chibi(img, JULES, x, y, h=h, T=T, face=face, expr=expr, walk=walk, arms="reach", **kw)


def cora(img, x, y, h=300, T=0.0, face=1, expr="smile", walk=False, **kw):
    fd = face or 1; u = h / 100
    chibi(img, CORA, x, y, h=h, T=T, face=face, expr=expr, walk=walk, arms="reach", **kw)
    pendulum(img, x + fd * 27 * u, y - 67 * u, 34 * u, swing(T, 1.8, 24), h / 300 * .8)


def sheet():
    def cell(fn):
        def f(img, cx, cy): fn(img, cx, cy)
        return f
    def mira(expr):
        def f(img, cx, cy):
            c = img.crop((cx - 150, cy - 190, cx + 150, cy + 170)); calm(c, MIRA, 150, 372, h=350, tilt=0, bob=False, blink=False, expr=expr); img.paste(c, (cx - 150, cy - 190))
        return f
    return cast_sheet("The Perfect Marriage: the cast", [MIRA, BEA, JULES, CORA],
                      extras=[("MIRA, AT EASE", mira("smile")), ("MIRA, PUZZLED", mira("worried")), ("BEA", cell(lambda im, cx, cy: bea(im, cx - 20, cy + 160, 300, 1.0, tilt=0, bob=False))),
                              ("JULES", cell(lambda im, cx, cy: jules(im, cx + 20, cy + 160, 300, 1.0, tilt=0, bob=False))), ("CORA", cell(lambda im, cx, cy: cora(im, cx - 20, cy + 160, 270, 1.0, tilt=0, bob=False))),
                              ("THEIR THINGS", cell(lambda im, cx, cy: (lens(im, cx - 90, cy - 60, .8), lantern(im, cx + 60, cy - 150, .9, 1, 0), pendulum(im, cx + 10, cy + 40, 90, 20, .9))))])
