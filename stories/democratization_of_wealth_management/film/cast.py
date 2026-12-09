"""The people of this film, each defined once so they stay the same in every shot. All are invented: no real person is drawn (the
paper's author appears only as a name on a card). Mira is a small saver; Leo joins the fund late; the manager runs a fund; the accountant
does a hedge fund's sums; the wealthy investor is who the closed funds are for. Adults in the realistic-toon style are drawn with soft(),
the engine's bust with the stern face taken off; the same people are chibi in the diagrams. sheet() is `pyfilm <story> cast`."""
import da2
from da2 import *

MIRA = person("Mira, a small saver", age="adult", skin="#c98d62", hair="#2a1d14", style="bun", top="#d8a23a", bottom="#3a4a66", shirt="#efe6d0", accent="#8a4a3a", outfit="shirt", jaw="round", eyes="#3a2a1c")
LEO = person("Leo, a latecomer", age="adult", skin="#f1c9a0", hair="#8a4a22", style="curly", top="#4f8f7a", bottom="#4a3a2a", shirt="#efe6d0", accent="#2f5a4c", outfit="shirt", jaw="narrow", eyes="#3a5a4a")
MANAGER = person("The fund manager", age="adult", skin="#e2b48c", hair="#3a2c24", style="parted", top="#39435e", bottom="#2b2a33", shirt="#e9e2d0", accent="#b3262e", outfit="suit", jaw="square", glasses=True)
ACCOUNTANT = person("The accountant", age="old", skin="#f1c9a0", hair="#c9c4bc", style="balding", top="#6a5a44", bottom="#3a342c", shirt="#efe6d0", accent="#3a5a4a", outfit="vest", jaw="narrow", glasses=True, moustache="neat")
WEALTHY = person("A wealthy investor", age="old", skin="#eac4a0", hair="#d8d2c8", style="swept", top="#2f2a3a", bottom="#22202a", shirt="#f3ead8", accent="#c9a23a", outfit="coat", jaw="broad")
SAVERS = [aged(MIRA, name="s1"), aged(LEO, name="s2"), person("s3", skin="#6e4630", hair="#1c1410", style="short", top="#b85a4a", bottom="#2f3440", outfit="shirt", jaw="round"),
          person("s4", skin="#f1c9a0", hair="#d8b060", style="long", top="#7a6ab0", bottom="#3a3444", outfit="dress", jaw="narrow"),
          person("s5", age="old", skin="#c98d62", hair="#b8b2a8", style="balding", top="#5a7a9a", bottom="#3a3a44", outfit="vest", jaw="round"),
          person("s6", skin="#e2b48c", hair="#2a1d14", style="pigtails", top="#d87a6a", bottom="#3a4a5a", outfit="shirt", jaw="round")]


def _soft_bust():
    """The engine's bust with a gentler face, made from its own source so the two stay in step: relaxed, thinner brows that do not
    slant inward, and eyes a little less narrowed. Nothing in the engine is changed. (The technique is from stories/why_we_meditate.)"""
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
    return cast_sheet("The cast (all invented)", [MIRA, LEO, MANAGER, ACCOUNTANT, WEALTHY],
                      extras=[("MIRA, SOFT FACE", cb(MIRA, expr="smile")), ("MIRA, WORRIED", cb(MIRA, expr="worried")), ("LEO, SOFT", cb(LEO, expr="smile")), ("MANAGER, SOFT", cb(MANAGER, expr="smile")), ("ACCOUNTANT, SOFT", cb(ACCOUNTANT, expr="worried"))])
