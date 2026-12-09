"""The people of this film, each defined once. All three are INVENTED: no real person is drawn anywhere in the film.
The real trader the paper studies appears only as a plain black silhouette (da2.figure) with his name in type; the bank appears only as
its name in type. Tom is "a trader on any desk", Mina is "a risk manager", Ms. Okoye is "a teacher"; kids are two pupils.
soft() is the engine's bust with the stern face taken off (relaxed brows), as in why_we_meditate. sheet() is the character sheet."""
import math
import da2
from da2 import *

TOM = person("Tom, a trader (invented)", age="adult", skin="#e3b58c", hair="#5a3a22", style="side", top="#e9e6df", bottom="#2b2f3a", shirt="#e9e6df", accent="#3a6a9a", outfit="shirt", jaw="round", eyes="#3a2a1c")
MINA = person("Mina, a risk manager (invented)", age="adult", skin="#b9825a", hair="#1f1814", style="bun", top="#3f6f6a", bottom="#2b2a33", shirt="#e9e2d0", accent="#d8c8a8", outfit="coat", jaw="narrow", glasses=True, eyes="#2a1c14")
TEACHER = person("Ms. Okoye, a teacher (invented)", age="adult", skin="#6e4630", hair="#1a1410", style="curly", top="#a8584a", bottom="#2b2a33", accent="#e8d8a8", outfit="dress", jaw="round")
KID_A = person("A pupil (invented)", age="child", skin="#f1c9a0", hair="#7a4a2a", style="pigtails", top="#d8a23a", bottom="#3a4a66", outfit="shirt")
KID_B = person("Another pupil (invented)", age="child", skin="#c98d62", hair="#2a1d14", style="short", top="#5a8a5a", bottom="#3a3a44", outfit="shirt")


def _soft_bust():
    """The engine's bust with a gentler face, made from its own source so the two stay in step. Nothing in the engine is changed."""
    import inspect
    src = inspect.getsource(da2.bust)
    for old, new in (('"smile": (-71.3, -72.4)', '"smile": (-73.1, -72.3)'), ('(1.25 if spec["age"] != "child" and not dress else .8)', '.8'), ('else 1.75) * u', 'else 2.05) * u'),
                     ('dy = {"smile": -1.5,', 'dy = {"smile": -2.3,'), ('def bust(', 'def soft_bust(')):
        assert old in src, old
        src = src.replace(old, new)
    ns = {}; exec(src, da2.__dict__, ns); return ns["soft_bust"]


soft = _soft_bust()


def sheet():
    def cb(spec, **kw):
        def f(img, cx, cy):
            cell = img.crop((cx - 150, cy - 190, cx + 150, cy + 170)); soft(cell, spec, 150, 372, h=350, tilt=0, bob=False, blink=False, **kw); img.paste(cell, (cx - 150, cy - 190))
        return f
    def sil(pose):
        def f(img, cx, cy):
            glow(img, cx, cy, 190, "#f2b04a", .5); figure(img, cx, cy + 150, 300, pose, face=1, rim="#f2b04a", T=.3)
        return f
    return cast_sheet("Do Traders Become Rogues? The cast (all invented)", [TOM, MINA, TEACHER, KID_A, KID_B],
                      extras=[("TOM, SOFT FACE", cb(TOM, expr="smile")), ("TOM, WORRIED", cb(TOM, expr="worried")), ("MINA, SOFT FACE", cb(MINA, expr="smile")), ("MINA, WORRIED", cb(MINA, expr="worried")),
                              ("REAL TRADER: SILHOUETTE", sil("stand")), ("SEATED", sil("sit"))])
