"""The people of this film, each defined once so they stay the same in every shot. All three are invented: no real person is drawn,
and the paper's author appears only as a name on a card.
Nora runs a securities lending desk (the paper's "intermediary"). Felix manages a fund and wants to borrow shares (an "end borrower").
The owner looks after a pension fund's shares (a "beneficial owner"). Adults are drawn chest-up in the realistic-toon style with the
engine's stern face softened (soft()), and as chibi figures in the diagrams and the ticket-booth analogy.
sheet() is the character sheet (`pyfilm options_as_silver_bullets cast`)."""
import da2
from da2 import *

NORA = person("Nora, lending desk", age="adult", skin="#c98d62", hair="#2a1d14", style="bun", outfit="coat", top="#2f6f6a", bottom="#2b2a33", shirt="#efe6d0", accent="#d8a03a", jaw="round", eyes="#3a2a1c")
FELIX = person("Felix, a borrower", age="adult", skin="#f1c9a0", hair="#7a4a2a", style="side", outfit="suit", top="#4a4f7a", bottom="#2b2a33", shirt="#e9e2d0", accent="#a8322e", jaw="narrow", glasses=True)
OWNER = person("An owner (a pension fund)", age="old", skin="#e2b48a", hair="#c9c4bc", style="balding", outfit="vest", top="#6a5a3a", bottom="#3a3430", shirt="#efe6d0", accent="#5a7a4a", jaw="broad", moustache="walrus")
SELLER = person("A ticket seller", age="adult", skin="#6e4630", hair="#1c1410", style="curly", outfit="shirt", top="#a8322e", bottom="#2b2a33", shirt="#efe6d0", accent="#d8c8a8", jaw="round")


def _soft_bust():
    """The engine's bust with a gentler face, made from its own source so the two stay in step: relaxed, thinner brows that do not
    slant inward, and eyes a little less narrowed. Nothing in the engine is changed. (The method of why_we_meditate/film/cast.py.)"""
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
    return cast_sheet("Options as Silver Bullets: the cast", [NORA, FELIX, OWNER, SELLER],
                      extras=[("NORA, SOFT FACE", cb(NORA, expr="smile")), ("NORA, WORRIED", cb(NORA, expr="worried")), ("FELIX, SOFT FACE", cb(FELIX, expr="smile")), ("FELIX, WORRIED", cb(FELIX, expr="worried")),
                              ("OWNER, SOFT FACE", cb(OWNER, expr="neutral"))])
