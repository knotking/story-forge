"""The people of this film, each defined once so they stay the same in every shot. All are invented: no real person is drawn (the paper's
author appears as a name on a card). Maya is the student who lives the problem: one place short of the B her scholarship needs. Theo is the
classmate one place above her, with the last B. The professor posts the list. They are university students, so they are drawn chest-up in
the realistic-toon style with a softened face (calm()) for the drama, and as chibi figures for the diagrams and the comic beats.
sheet() is the character sheet (`pyfilm for_whom_the_bell_curve_tolls cast`)."""
import math
import da2
from da2 import *

MAYA = person("Maya", age="adult", skin="#c98d62", hair="#241a17", style="long", top="#d8a02a", bottom="#34405a", shirt="#f3ead8", accent="#8a2c2c", outfit="shirt", jaw="narrow", eyes="#3a2a20")
THEO = person("Theo", age="adult", skin="#f1c9a0", hair="#7a4a2a", style="curly", top="#3f8f6a", bottom="#3a3440", shirt="#e9e2d0", accent="#d8c8a8", outfit="shirt", jaw="round", glasses=True, eyes="#3a4a3a")
PROF = person("The professor", age="old", skin="#b57b52", hair="#c9c4bc", style="balding", top="#5a4a44", bottom="#2b2a33", shirt="#e9e2d0", accent="#7a3a34", outfit="vest", jaw="round", beard="full", glasses=True)
MATES = [person("A classmate", age="adult", skin=s, hair=h, style=st, top=t, bottom="#2f3440", outfit="shirt", jaw="round")
         for s, h, st, t in (("#f1c9a0", "#2a1d14", "short", "#6a7a9a"), ("#8a5a3c", "#1c1512", "bun", "#a8574a"), ("#e0b088", "#5a3a22", "side", "#7a6aa8"), ("#c98d62", "#2a1d14", "pigtails", "#5a8a9a"))]

A_C, B_C, C_C, F_C = "#f2c14a", "#58c4b6", "#7fa4d8", "#d8624a"          # the colours of the grades, the same in every chart
GRADE_C = {"A": A_C, "B": B_C, "C": C_C, "D": F_C, "F": F_C, "D/F": F_C}


def _soft_bust():
    """The engine's bust with a gentler face, made from its own source so the two stay in step (the way stories/why_we_meditate does it):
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
    """A bust with a face at ease (expr: smile, neutral, worried, surprised, sad)."""
    soft_bust(img, spec, cx, by, h=h, T=T, face=face, expr=expr, light=light, **kw)


def tile(img, x, y, letter, s=1.0, rot=0.0, k=1.0, fade=0.0, shadow=8):
    """A grade as a thing you could hold: a rounded card with the letter on it, in the grade's colour. fade: 0 to 1 washes it out."""
    if k <= .01: return
    place(img, _tile(letter, round(s * 20) / 20, round(fade * 10) / 10), x, y, rot, 1.0, shadow, clamp(k))


@static
def _tile(letter, s, fade):
    c = mix(GRADE_C[letter], (120, 118, 112), fade * .8); w, h = (150 if len(letter) == 1 else 220) * s, 180 * s; p = Pen((0, 0, w + 8, h + 8))
    p.rbox((4, 4, w + 4, h + 4), 22 * s, c, 5); p.rbox((16 * s + 4, 16 * s + 4, w - 16 * s + 4, h - 16 * s + 4), 14 * s, None, 3, shade(c, .7))
    p.text(w / 2 + 4, h / 2 + 2, letter, (118 if len(letter) == 1 else 92) * s, "serif-bold", mix(OUT, c, fade * .5), "mm"); return p.image()


def sheet():
    def cb(spec, **kw):
        def f(img, cx, cy):
            cell = img.crop((cx - 150, cy - 190, cx + 150, cy + 170)); calm(cell, spec, 150, 372, h=350, tilt=0, bob=False, blink=False, **kw); img.paste(cell, (cx - 150, cy - 190))
        return f
    def tiles(img, cx, cy):
        for i, g in enumerate(("A", "B", "C", "D/F")): tile(img, cx - 62 + (i % 2) * 124, cy - 70 + (i // 2) * 130, g, .6 if g != "D/F" else .5, (-6, 4, -3, 5)[i])
    def mates(img, cx, cy):
        for i, m in enumerate(MATES): chibi(img, m, cx - 120 + i * 80, cy + 160, h=230, T=1.0 + i, bob=False, blink=False)
    return cast_sheet("For Whom the Bell (Curve) Tolls: the cast", [MAYA, THEO, PROF],
                      extras=[("MAYA, AT EASE", cb(MAYA)), ("MAYA, WORRIED", cb(MAYA, expr="worried")), ("THEO, AT EASE", cb(THEO)), ("THE PROFESSOR", cb(PROF)), ("CLASSMATES", mates), ("THE GRADES", tiles)])
