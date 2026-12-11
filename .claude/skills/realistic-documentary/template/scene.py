"""The shots of this documentary. Run by make.py inside headless Blender; the kit is dockit.py (read its docstring first).

One function per shot of shots.json, named shot_<id>. Time everything from L(i), D(i), W(i, f) and END, never typed-in seconds.
Camera looks along +Y, Z is up, the sea surface is z = 0, units are metres. Every figure shown must be in ../research.md.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dockit import *


def shot_title():
    """The surface at dawn. The title and the hook stand alone for the first seconds (this shot's "lead" is 3 s), then a back rolls and blows."""
    LOOK.update(exposure=-0.9, bloom=0.35)
    open_sea(sun_el=3.2, sun_az=5)
    title(CFG["title"], CFG.get("subtitle"), CFG["hook"], 0.3, L(0) + D(0) + 0.5, y=-0.75, dim=0.25)       # on the dark water, under the sun
    w = whale("blue", 27, tint=0.5); tb = L(1) + 0.15
    place(w, 0, (-24, 95, -3.8), 0, 0); place(w, tb - 1.4, (-9, 95, -2.4), 0, 4); place(w, tb + 0.5, (-3.5, 95, -1.65), 0, 3.5)
    place(w, tb + 3.0, (3, 95, -1.55), 0, -3.5); place(w, END, (11, 95, -4.2), 0, -6)
    blow((3.0, 95, 0.2), tb, height=9.0, lean=(-0.5, 0.3), glow=4.0)
    camera((0, 0, 2.6), (0.8, 2.5, 2.5), (0, 95, -2.0), (-1.5, 95, -2.2), lens=62, fstop=5.6, focus=95, shake=0.06)


def shot_under():
    """Under the surface: shafts of light, drifting specks, a whale far enough away to be a shape."""
    LOOK.update(exposure=-0.3)
    underwater(sun_az=6, sun_el=58, cell=5.5, density=0.03, sun=5.5, sky=0.5)
    w = whale("blue", 27, tint=0.6); glide(w, (-12, 40, -15), (6, 44, -17)); swim(w, period=6.0, amp=0.55)
    snow(box=((-14, -2, -30), (14, 36, -3)))
    camera((0, 0, -13), (0.6, 2, -13.5), (-3, 40, -15), (2, 42, -16), lens=32, focus=w, shake=0.06)
    lower_third("Blue whale", "Balaenoptera musculus", L(0) - 0.2, END - 0.5)


def shot_close():
    """Flukes against the low sun, then the title again with the credits."""
    LOOK.update(exposure=-0.9, bloom=0.35)
    open_sea(sun_el=2.6, sun_az=12)
    w = whale("humpback", 14.0, tint=0.4); t = 0.2; x, y = 12.5, 66
    for dt, cz, pitch, dy in ((0, -1.7, -10, -4.0), (1.3, -2.0, -32, -1.6), (2.4, -3.3, -60, 0.0), (3.4, -5.4, -78, 0.8), (4.8, -11.5, -86, 1.0), (6.0, -16, -86, 1.0)):
        place(w, t + dt, (x, y + dy, cz), 90, pitch)                    # heading 90: diving away from us, so the flukes open toward the lens
    camera((0, 0, 2.2), (0.4, 1.5, 2.2), (7, 70, 0.4), lens=85, fstop=5.6, focus=70, shake=0.05)
    t2 = L(0) + D(0) + 1.5
    title(CFG["title"], CFG.get("subtitle"), None, t2, END + 2, y=-1.55, size=1.0, dim=0.3)
    credit(CFG["credits"], t2 + 0.8, y=-3.45)


def shot_sheet():
    """Not in the film: the whales in clear water, to judge a model before trusting it.  DOC_FN=sheet python3 make.py still under 1"""
    underwater(density=0.008, shafts=0.6)
    a = whale("blue"); place(a, 0, (0, 40, -4), 0); b = whale("humpback"); place(b, 0, (-12, 40, -15), 0); c = whale("sperm"); place(c, 0, (10, 40, -15), 0)
    camera((0, 0, -13), (0, 0, -13), (0, 40, -13), lens=28, focus=40, shake=0)


run(globals())
