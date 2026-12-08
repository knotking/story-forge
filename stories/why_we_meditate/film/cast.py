"""The people of this film, each defined once so they stay the same in every shot. Sam is invented: no real person is drawn.
Sam is an ordinary overloaded adult (phone, deadlines, poor sleep). He is drawn chest-up in the realistic-toon style (calm() is the
engine's bust with the stern face taken off: relaxed brows, a slight smile, eyes that can stay closed) and full-figure sitting
cross-legged (sitter(), drawn here). sheet() is the character sheet (`pyfilm why_we_meditate cast`)."""
import math
import da2
from da2 import *

SKIN = "#d2a074"; HAIRC = "#2b211c"
SAM = person("Sam, 38", age="adult", skin=SKIN, hair=HAIRC, style="short", top="#4a5f7a", bottom="#2f3440", shirt="#e9e2d0", accent="#8a4a3a", outfit="shirt", jaw="round", eyes="#4a3626")
SAM_NIGHT = aged(SAM, name="Sam, 3 a.m.", top="#6a7078")                       # a grey T-shirt in bed
SAM_CALM = aged(SAM, name="Sam, some weeks on", top="#5f8f84")                # a soft green shirt, in the morning
COLLEAGUE = person("A colleague", skin="#f1c9a0", hair="#7a4a2a", style="bun", outfit="coat", top="#6a4a5a", bottom="#2b2a33", accent="#d8c8a8", jaw="narrow")
TEACHER = person("A teacher", age="old", skin="#b57b52", hair="#c9c4bc", style="bun", outfit="dress", top="#7a5a3a", accent="#d8c8a8", jaw="round")
CUSHION = "#8a3a34"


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


def calm(img, spec, cx, by, h=820, T=0.0, face=0, expr="smile", closed=False, light=-1, **kw):
    """Sam's bust with a face at ease. closed=True keeps the eyes shut (the engine's blink, held), for the moments of practice."""
    old = da2._blink
    if closed: da2._blink = lambda spec, T: True; kw["blink"] = True
    try: soft_bust(img, spec, cx, by, h=h, T=T, face=face, expr=expr, light=light, **kw)
    finally: da2._blink = old


def sitter(img, x, y, s=420, T=0.0, spec=None, breath=0.0, closed=True, expr="calm", sil=None, cushion=CUSHION, slump=0.0, phone=False):
    """Sam sitting cross-legged, facing us, about s px tall, the floor at y. breath: -1 (out) to 1 (in) widens and lifts the chest.
    slump: 0 upright, 1 hunched over. phone=True puts a lit phone in his hands."""
    spec = spec or SAM; u = s / 100.0; ow = max(3, s / 85); skin, hair, top, bot = spec["skin"], spec["hair"], spec["top"], spec["bottom"]
    lift = breath * 1.3 - slump * 7; wd = 1 + breath * .035
    P = lambda a, b: (x + a * u, y + b * u)
    p = Pen((x - 62 * u, y - 112 * u, x + 62 * u, y + 8 * u))
    if cushion: p.ell((x - 44 * u, y - 13 * u, x + 44 * u, y + 5 * u), cushion, ow); p.chord((x - 44 * u, y - 13 * u, x + 44 * u, y + 5 * u), 20, 160, shade(cushion, .75))
    p.limb([P(-13, -15), P(-42, -11), P(-6, -5)], shade(bot, .82), 15 * u, ow)                                   # the far leg
    p.limb([P(13, -15), P(42, -11), P(6, -5)], bot, 15 * u, ow)
    p.ell((x - 14 * u, y - 10 * u, x - 0 * u, y - 1 * u), skin, ow * .8); p.ell((x + 0 * u, y - 10 * u, x + 14 * u, y - 1 * u), shade(skin, .86), ow * .8)   # feet
    sy = -56 - lift                                                                                            # the shoulders
    tor = [P(-21 * wd, sy), P(-24 * wd, sy + 16), P(-18, -12), P(18, -12), P(24 * wd, sy + 16), P(21 * wd, sy), P(8, sy - 4), P(-8, sy - 4)]
    p.blob(tor, top, ow, n=5); p.inside(smooth(tor, 5), [([P(8, sy - 8), P(30, sy - 8), P(30, -8), P(13, -8)], shade(top))]); p.blob(tor, None, ow, n=5)
    hy = -18 if not phone else -30
    for sgn in (-1, 1):                                                                                        # arms, hands on the knees (or holding a phone)
        hand = P(sgn * (33 if not phone else 7), hy)
        p.limb([P(sgn * 21 * wd, sy + 5), P(sgn * (33 if not phone else 28), sy + 26), hand], top if sgn < 0 else shade(top), 10.5 * u, ow)
        p.ell((hand[0] - 5.6 * u, hand[1] - 5.6 * u, hand[0] + 5.6 * u, hand[1] + 5.6 * u), skin if sgn < 0 else shade(skin, .86), ow * .8)
    if phone: p.rbox((x - 6 * u, y + (hy - 9) * u, x + 6 * u, y + (hy + 9) * u), 2 * u, "#1c2230", ow * .8); p.rbox((x - 4.6 * u, y + (hy - 7.4) * u, x + 4.6 * u, y + (hy + 7.4) * u), 1.2 * u, "#bfe0ff", 0)
    hx, hyy = P(0, sy - 27 + slump * 5); rx, ry = 16.5 * u, 19 * u                                                # the head
    p.limb([P(0, sy - 2), (hx, hyy + ry * .7)], skin, 10 * u, ow)
    for sgn in (-1, 1): p.ell((hx + sgn * rx - 3.4 * u, hyy - 2 * u, hx + sgn * rx + 3.4 * u, hyy + 7 * u), skin, ow * .8)
    p.ell((hx - rx, hyy - ry, hx + rx, hyy + ry), skin, 0); p.chord((hx - rx, hyy - ry, hx + rx, hyy + ry), -62, 62, shade(skin, .8)); p.ell((hx - rx * .96 - rx * .12, hyy - ry * .97, hx + rx * .84, hyy + ry * .97), skin, 0)
    p.ell((hx - rx, hyy - ry, hx + rx, hyy + ry), None, ow)
    p.chord((hx - rx * 1.07, hyy - ry * 1.12, hx + rx * 1.07, hyy + ry * .2), 190, 350, hair, ow)                 # hair
    ey = hyy + 2.5 * u + slump * 2 * u
    for sgn in (-1, 1):
        ex = hx + sgn * 7 * u
        if closed: p.arc((ex - 3.6 * u, ey - 3.4 * u, ex + 3.6 * u, ey + 2.2 * u), 20, 160, OUT, ow * .8)
        else: p.ell((ex - 2.3 * u, ey - 3 * u, ex + 2.3 * u, ey + 3 * u), OUT, 0); p.ell((ex - 1.6 * u, ey - 2.3 * u, ex + .1 * u, ey - .5 * u), (255, 255, 255), 0)
        b0, b1 = (-7.6, -6.6) if expr != "worried" else (-9.2, -6.2)
        p.line([(ex - sgn * 3.6 * u, ey + b0 * u), (ex + sgn * 3.8 * u, ey + b1 * u)], mix(hair, OUT, .3), ow * .85)
    my = hyy + 11 * u
    if expr == "worried": p.arc((hx - 4.2 * u, my - .6 * u, hx + 4.2 * u, my + 4.6 * u), 200, 340, OUT, ow * .8)
    else: p.arc((hx - 4.6 * u, my - 4.4 * u, hx + 4.6 * u, my + 1.4 * u), 25, 155, OUT, ow * .8)
    p.onto(img, sil, 1)
    return dict(head=(hx, hyy), chest=P(0, sy + 18))


def bowl(img, x, y, s=1.0, ring=0.0):
    """A singing bowl on a small cushion; ring: 0 to 1, soft rings of sound leaving it."""
    with Pen((x - 150 * s, y - 220 * s, x + 150 * s, y + 30 * s)).on(img) as p:
        for i in range(3):
            k = (ring * 1.6 - i * .3)
            if 0 < k < 1: r = (70 + 130 * k) * s; p.arc((x - r, y - 60 * s - r * .5, x + r, y - 60 * s + r * .5), 200, 340, mix("#f2d08a", "#2a2018", k), 5 * (1 - k) + 1)
        p.ell((x - 82 * s, y - 16 * s, x + 82 * s, y + 20 * s), "#7a3a34", 4)
        p.chord((x - 70 * s, y - 110 * s, x + 70 * s, y + 6 * s), 0, 180, "#c9a23a", 4); p.chord((x + 10 * s, y - 100 * s, x + 66 * s, y + 2 * s), 0, 180, shade("#c9a23a", .75), 0)
        p.ell((x - 70 * s, y - 64 * s, x + 70 * s, y - 40 * s), "#8a6a22", 4)


def sheet():
    def ex(**kw):
        def f(img, cx, cy): sitter(img, cx, cy + 150, 290, T=1.0, **kw)
        return f
    def bw(img, cx, cy): bowl(img, cx, cy + 110, 1.2)
    def cb(spec, **kw):
        def f(img, cx, cy):
            cell = img.crop((cx - 150, cy - 190, cx + 150, cy + 170)); calm(cell, spec, 150, 372, h=350, tilt=0, bob=False, blink=False, **kw); img.paste(cell, (cx - 150, cy - 190))
        return f
    return cast_sheet("Why We Meditate: the cast", [SAM, SAM_NIGHT, SAM_CALM, COLLEAGUE, TEACHER],
                      extras=[("SAM, AT EASE", cb(SAM_CALM)), ("EYES CLOSED", cb(SAM_CALM, closed=True)), ("SITTING", ex(spec=SAM_CALM)), ("HUNCHED, PHONE", ex(spec=SAM_NIGHT, slump=1, closed=False, expr="worried", phone=True, cushion=None)), ("BREATH IN", ex(spec=SAM_CALM, breath=1)), ("SINGING BOWL", bw)])
