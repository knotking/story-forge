"""The shots of Giants of the Deep: The Secret Life of Whales. Run by make.py inside headless Blender; the kit is dockit.py (read its docstring).

Every figure on screen is in ../research.md with its source. The whales are grown in code (dockit.whale), so every shot keeps them
at a distance, in haze, from below or against the light. Camera looks along +Y, the surface is z = 0.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dockit import *


def shot_title():
    """The surface at dawn; the title and the hook alone for the first seconds, then a back rolls through the glitter and blows."""
    LOOK.update(exposure=-0.9, bloom=0.35)
    open_sea(sun_el=3.2, sun_az=5)
    title(CFG["title"], CFG["subtitle"], CFG["hook"], 0.3, L(0) + D(0) + 0.5, y=-0.75, dim=0.25)          # on the dark water, under the sun
    w = whale("blue", 27, tint=0.5); tb = L(1) + 0.15                                    # the blow comes on "a breath"
    place(w, 0, (-24, 95, -3.8), 0, 0); place(w, tb - 1.4, (-9, 95, -2.4), 0, 4); place(w, tb + 0.5, (-3.5, 95, -1.65), 0, 3.5)
    place(w, tb + 3.0, (3, 95, -1.55), 0, -3.5); place(w, END, (11, 95, -4.2), 0, -6)
    blow((3.0, 95, 0.2), tb, height=9.0, lean=(-0.5, 0.3), glow=4.0)
    camera((0, 0, 2.6), (0.8, 2.5, 2.5), (0, 95, -2.0), (-1.5, 95, -2.2), lens=62, fstop=5.6, focus=95, shake=0.06)


def shot_descent():
    """Under the surface, sinking through the shafts of light after the whale."""
    LOOK.update(exposure=-0.3)
    h = underwater(sun_az=6, sun_el=58, shafts=1.0, cell=5.5, density=0.03, sun=5.5, sky=0.5)
    w = whale("blue", 27, tint=0.6); glide(w, (-9, 36, -15), (6, 48, -30), pitch=-14); swim(w, period=6.0, amp=0.55)
    snow(box=((-14, -2, -40), (14, 34, -4)))
    camera((0, 0, -9), (0, 2, -21), (-2, 36, -12), (3, 46, -27), lens=32, fstop=2.8, focus=w, shake=0.06)
    sink(h, 1.0, END, 0.45)


def shot_blue():
    """The blue whale passing side on, the camera keeping pace; a diver and a 30 m bar ride with it."""
    underwater(density=0.027, shafts=0.9, sun_az=200)
    w = whale("blue", 30.0); glide(w, (-9, 44, -12), (5, 44, -11.6)); swim(w, period=6.5, amp=0.5)
    snow(box=((-30, -2, -24), (30, 42, -1)), n=2400)
    d = diver(); d.parent = w; K(d, "location", 0, (7, -5.5, 4.2)); K(d, "location", END, (2, -5.5, 4.6)); bubbles((0.5, 0, 0.2), n=30, rise=4.0).parent = d
    bar((-15, -1.5, -7.2), (15, -1.5, -7.2), "30 m", L(1) + 0.4, END - 0.4, size=1.5, tick=0.8, thick=0.06, parent=w)
    camera((-9, 0, -12.5), (5, 0.8, -12.3), (-9, 44, -11.6), (5, 44, -11.6), lens=29, focus=w, shake=0.05)
    lower_third("Blue whale", "Balaenoptera musculus", L(0) - 0.2, L(1) + D(1) * 0.55)
    figure("150 t", "and more: over 330,000 pounds", "NOAA Fisheries", W(1, 0.55), END - 0.4)


def shot_song():
    """A humpback hanging head-down in the haze, as singers do; faint rings of sound spread from it."""
    LOOK.update(exposure=-0.3)
    underwater(density=0.034, shafts=0.9, sun_az=40, sun_el=60, cell=5.0, sky=0.45)
    w = whale("humpback", 14.0, tint=0.45); place(w, 0, (2.5, 42, -15), 12, -40, 6); place(w, END, (2.9, 42, -15.9), 8, -43, 4); swim(w, period=9.0, amp=0.25)
    snow(box=((-12, -2, -28), (12, 36, -3)))
    camera((-1.5, 0, -13), (-0.8, 4.0, -13.4), (0.5, 42, -14.5), lens=38, focus=w, shake=0.05)
    rings((7.4, 41, -19.4), L(1) + 0.2, END - 2.6, reach=22, every=1.5, n=3, strength=0.5)
    lower_third("Humpback whale", "Megaptera novaeangliae", L(0) - 0.2, L(2) - 0.3)
    figure("30 km", "a song can carry about this far", "PBS Nature", W(2, 0.5), END - 0.4)


def shot_dive():
    """A sperm whale going straight down out of the last light."""
    LOOK.update(exposure=0.5, vignette=0.6)
    h = underwater(density=0.03, shafts=0.0, sun=0.8, sky=0.35, surface=False, sun_el=85, colour=(0.03, 0.2, 0.45)); sink(h, 1.5, END - 0.5, 0.12)
    w = whale("sperm", 16.0); place(w, 0, (-3, 30, -52), 20, -62, 0); place(w, END, (1.5, 33, -84), 20, -70, 0); linear(w); swim(w, period=5.0, amp=0.5)
    snow(box=((-10, -1, -92), (10, 24, -44)), n=2200, glow=0.02)
    camera((0, 0, -60), (0, 1.5, -68), (-1, 30, -55), (1, 33, -84), lens=30, focus=w, shake=0.05)
    lower_third("Sperm whale", "Physeter macrocephalus", L(0) - 0.2, L(1) + 2.4)
    figure("1,000 m +", "dives that can last more than an hour", "NOAA Fisheries", L(1) + 0.6, END - 0.4)


def shot_feed():
    """Krill in the light close to the lens; behind them a blue whale comes through the haze."""
    LOOK.update(exposure=-0.35)
    underwater(density=0.036, shafts=1.0, sun_az=20, sun_el=62, cell=4.0)
    krill(n=3000, centre=(-0.5, 9.5, -7.6), radius=(6.5, 4.0, 2.6))
    w = whale("blue", 26.0); glide(w, (34, 62, -13), (2, 34, -10.5)); swim(w, period=5.5, amp=0.6)
    snow(box=((-12, -2, -20), (12, 30, -2)), n=900)
    camera((0.6, 0, -8.6), (-0.4, 1.2, -8.4), (0.5, 12, -8.0), (1.5, 20, -8.6), lens=35, fstop=2.0, focus=13.0, shake=0.05)
    lower_third("Toothed whales", "Odontocetes: one animal at a time", L(1) - 0.2, L(2) - 0.4)
    lower_third("Baleen whales", "Mysticetes: krill strained through plates of keratin", L(2) + 0.2, END - 0.4)


def shot_calf():
    """Looking straight up from below: a mother and her calf cross the bright window of the surface."""
    LOOK.update(exposure=-0.7)
    underwater(density=0.02, shafts=0.8, sun_az=10, sun_el=74, waves=0.22, sky=0.5)
    m = whale("blue", 25.0, tint=0.35); glide(m, (-13, 9, -9.5), (3, 15, -9.0)); swim(m, period=6.5, amp=0.5)
    c = whale("blue", 7.5, name="calf", tint=0.35); glide(c, (-3.5, 5.5, -6.6), (12.5, 11.5, -6.0)); swim(c, period=3.2, amp=0.6, phase=1.0)
    snow(box=((-10, -2, -30), (10, 22, -4)), n=1200)
    camera((0, 0, -33), (0.8, 1, -32.2), (-2, 10.5, -7), (1, 12.5, -7), lens=32, focus=m, shake=0.05)
    figure("7 m", "long at birth", "American Cetacean Society", L(0) + 0.6, END - 0.4, x=-7.0, ax="LEFT", y=-2.7)
    figure("90 kg", "gained every day on its mother's milk", "NOAA Fisheries", L(1) + 0.6, END - 0.4, y=-2.7)


def shot_toll():
    """Whaling: a ship's hull slides across the window of the surface, over empty water."""
    LOOK.update(exposure=-0.9, saturation=0.75, vignette=0.6)
    underwater(density=0.022, shafts=0.6, sun_az=15, sun_el=70, sun=4.0, sky=0.5, waves=0.3)
    h = hull(); glide(h, (-26, 12, 0), (-4, 12, 0))
    snow(box=((-10, -2, -34), (10, 22, -4)), n=1000)
    camera((0, 0, -36), (0.5, 0.6, -36.6), (-4, 10.5, -1), (-2, 11, -2), lens=19, focus=30, shake=0.04)
    figure("2.9 million", "large whales killed by industrial whaling, 1900 to 1999", "Rocha, Clapham & Ivashchenko, Marine Fisheries Review, 2014", L(0) + 1.6, END - 0.4, x=-7.0, ax="LEFT", y=-2.6)
    figure("450", "humpbacks left in the western South Atlantic, mid-1950s", "Zerbini et al., Royal Society Open Science, 2019", W(1, 0.45), END - 0.4, y=-2.6)


def shot_recovery():
    """Humpbacks far off in the shafts, climbing back toward the light."""
    LOOK.update(exposure=-0.35)
    underwater(density=0.028, shafts=1.0, sun_az=6, sun_el=58, cell=5.5, sun=5.5, sky=0.5)
    for i, (p0, p1, ph, ln) in enumerate([((-20, 46, -25), (-5, 48, -17), 0.0, 14.0), ((-6, 58, -30), (9, 61, -21), 1.5, 13.0), ((-30, 66, -19), (-16, 68, -12), 3.0, 14.5), ((8, 74, -20), (22, 76, -13), 4.2, 12.0)]):
        w = whale("humpback", ln, name=f"hump{i}", tint=0.5, detail=0); glide(w, p0, p1, pitch=None); swim(w, period=4.6, amp=0.6, phase=ph)
    snow(box=((-14, -2, -34), (14, 40, -4)))
    camera((0, 0, -24), (0, 2.5, -22), (-3, 55, -21), (0, 57, -16), lens=32, focus=50, shake=0.05)
    lower_third("1986", "The moratorium on commercial whaling takes effect", L(0) - 0.2, L(1) - 0.3)
    figure("93%", "of their number before whaling: western South Atlantic humpbacks", "Zerbini et al., Royal Society Open Science, 2019", L(1) + 0.5, L(2) - 0.3)
    lower_third("Blue whale", "Still listed as endangered", L(2), END - 0.4)


def shot_close():
    """Flukes against the low sun as a humpback dives away from us, then the title once more with the credits."""
    LOOK.update(exposure=-0.9, bloom=0.35)
    open_sea(sun_el=2.6, sun_az=12)
    w = whale("humpback", 14.0, tint=0.4); t = 0.2; x, y = 12.5, 66
    for dt, cz, pitch, dy in ((0, -1.7, -10, -4.0), (1.3, -2.0, -32, -1.6), (2.4, -3.3, -60, 0.0), (3.4, -5.4, -78, 0.8), (4.8, -11.5, -86, 1.0), (6.0, -16, -86, 1.0)):
        place(w, t + dt, (x, y + dy, cz), 90, pitch)
    kb = w.data.shape_keys.key_blocks["beat"]
    for dt, v in ((0, 0.0), (2.0, 0.5), (3.6, 0.1), (5.0, -0.3)): kb.value = v; kb.keyframe_insert("value", frame=fr(t + dt))
    camera((0, 0, 2.2), (0.4, 1.5, 2.2), (7, 70, 0.4), lens=85, fstop=5.6, focus=70, shake=0.05)
    t2 = L(1) + D(1) + 0.6
    title(CFG["title"], CFG["subtitle"], None, t2, END + 2, y=-1.55, size=1.0, dim=0.3)
    credit(CFG["credits"], t2 + 0.8, y=-3.45)


def shot_sheet():
    """Not in the film: the whales in clear water, to judge their shapes.  DOC_FN=sheet python3 make.py still blue 1"""
    underwater(density=0.008, shafts=0.6)
    a = whale("blue"); place(a, 0, (0, 40, -4), 0); b = whale("humpback"); place(b, 0, (-12, 40, -15), 0); c = whale("sperm"); place(c, 0, (10, 40, -15), 0)
    d = whale("humpback"); place(d, 0, (-10, 25, -22), -50, 10, 20); e = whale("blue"); place(e, 0, (8, 30, -24), 215, 0, -15)
    camera((0, 0, -13), (0, 0, -13), (0, 40, -13), lens=28, focus=40, shake=0)


run(globals())
