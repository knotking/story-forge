"""The cast of The Story of Christmas: Mary and Joseph, the shepherds, the wise men and the townsfolk (the engine's people, dressed
for first-century Judea with head cloths cut here), the stable and its manger, flat-roofed houses, and the things of the last scene.
The angels, the star, the donkey, the ox, the sheep and the camels are in the engine's puppets.py.

Every puppet is cut with a y-up pen: it stands at the pen's (0, 0), facing right. Mary, Joseph and the child are plain
silhouettes: a profile and nothing more."""
import math, random
from shadow import cast_sheet, lerp, clamp, ease, rnd, W, H, GROUND
from puppets import *
from puppets import LOOK, pose

GOLD = (255, 226, 140)                                   # holy light
PALE = (255, 246, 220)                                   # the paper the angels and the star are cut from
WARM = (255, 190, 100)                                   # lamp light

MARY = dict(h=350, build=.92, cloth="veil", pattern="dots", plain=True)
JOSEPH = dict(h=388, build=1.05, cloth="cloth", beard=True, pattern="zigzag", plain=True)
SHEP_OLD = dict(h=372, cloth="cloth", beard=True, dress="tunic", pattern="zigzag", build=1.06)
SHEP_YOUNG = dict(h=380, cloth="hood", dress="tunic", pattern="diamonds", build=.96)
SHEP_BOY = dict(h=252, head=1.24, hair="short", dress="tunic", pattern="dots")
WISE_1 = dict(h=392, hair="crown", beard=True, pattern="diamonds", belly=.25, build=1.05)
WISE_2 = dict(h=380, cloth="turban", pattern="zigzag", build=1.04)
WISE_3 = dict(h=404, cloth="tallcap", beard=True, pattern="dots", build=.94)
INNKEEPER = dict(h=372, hair="cap", beard=True, belly=.65, build=1.1, pattern="dots")
HERALD = dict(h=392, cloth="helmet", dress="tunic", pattern="diamonds", build=1.08)
TOWN_MAN = dict(h=380, cloth="cloth", pattern="diamonds")
TOWN_WOMAN = dict(h=352, cloth="veil", pattern="zigzag", build=.95)
TOWN_OLD = dict(h=350, cloth="hood", beard=True, pattern="dots", belly=.3)
TOWN_CHILD = dict(h=240, head=1.26, hair="short", dress="tunic", pattern="dots")
GRAN = dict(h=340, hair="bun", pattern="dots", build=1.08, belly=.2)                 # the family of the last scene
FATHER = dict(h=392, hair="short", dress="none", pattern=None, build=1.05)
GIRL = dict(h=236, head=1.28, hair="braids", dress="tunic", pattern="diamonds")

HEART = dict(lean=7, head=-12, armF=(28, 112), armB=(18, 104))                        # hands on the heart, head bowed
PRAY = dict(lean=10, head=-10, armF=(40, 96), armB=(34, 100), legF=(86, 96), legB=(4, 104))      # kneeling, hands together
RIDE = dict(lean=2, armF=(30, 40), armB=(20, 44), legF=(80, 95), legB=(72, 90))       # sitting on an animal's back
CRADLE = dict(lean=4, head=-16, armF=(32, 84), armB=(24, 90))                         # holding a baby
HOLD = dict(lean=3, armF=(40, 70), armB=(28, 78))                                     # holding a gift in front


def hip_height(q, look):
    """How high a person's hips are above their feet in this pose: for sitting them on a back or a bench."""
    q = pose(q); u = dict(LOOK, **{k: v for k, v in look.items() if k in LOOK})["h"] / 100.0; lo = 0
    for a in (q["legF"], q["legB"]): lo = min(lo, -math.cos(math.radians(a[0])) * 24 * u - math.cos(math.radians(a[0] - a[1])) * 23 * u)
    return -lo + 3 * u + q["bob"] * u


def dressed(p, q="stand", look=None, talk=0.0, blink=False):
    """The engine's person with this story's head cloths. look["cloth"]: veil (a woman's long veil), cloth (a man's head cloth with
    its band), hood, turban, tallcap, helmet (a Roman soldier's). look["plain"] leaves out the eye and the rivets: a pure silhouette."""
    lk = dict(look or {}); cloth = lk.pop("cloth", None); plain = lk.pop("plain", False); q = pose(q)
    if cloth: lk.setdefault("hair", "bald")
    if plain: lk["rivets"] = False
    j = person(p, q, lk, talk, blink or plain); full = dict(LOOK); full.update(lk); u = full["h"] / 100.0
    h = p.at(j["neck"][0], j["neck"][1], full["head"] * u, -q["lean"] * .5 + q["head"])
    if cloth == "veil":
        h.poly([(7.4, 16.6), (5.4, 19.8), (0, 21.2), (-5.5, 19.8), (-9.2, 15.5), (-10.5, 8), (-11.5, -2), (-14.5, -15), (-5, -17), (-2.5, -6), (-3, 3), (-1.5, 9), (3.2, 14.6)])
    elif cloth in ("cloth", "hood"):
        h.poly([(7.8, 16.2), (5.6, 20), (0, 21.4), (-5.6, 20), (-9.4, 15.6), (-10.6, 8), (-13, -4), (-6, -9), (-2.6, 0), (-2, 8), (3.4, 14.4)])
        if cloth == "cloth": h.line([(-9.2, 16.4), (7.4, 17.5)], .8, 0); h.curve([(-9, 16.4), (-12.5, 12), (-12, 7)], 1.4, .8)
        else: h.poly([(-5, 19.8), (-13, 22), (-9.6, 15)])
    elif cloth == "turban":
        h.oval(-.6, 18.6, 10.8, 6.6, 8); h.oval(-1.5, 22.6, 7.4, 4.6, -6); h.diamond(6.2, 19.4, 1.3, 1.8); h.curve([(4, 24), (6, 31), (2, 37)], 2.6, .6); h.line([(-9, 17), (3, 23.5)], .6, 0)
        h.poly([(-8, 14), (-12, 4), (-6, 6), (-4, 12)])
    elif cloth == "tallcap":
        h.poly([(-7.8, 14), (-8.2, 24), (-4, 30.5), (2.5, 32), (6.4, 28.5), (4, 26.4), (7.8, 16.2)]); h.line([(-7.6, 17.6), (7.2, 19)], .8, 0)
        for k in range(4): h.disc(-4.6 + k * 3.1, 22 + k * .3, .75, 0)
        h.poly([(-7.6, 15), (-11.5, 5), (-6, 7), (-4, 12)])
    elif cloth == "helmet":
        h.oval(-.4, 15.4, 9.2, 7.4, 8, 255, -10, 200); h.poly([(-9, 14.6), (-12.4, 8.4), (-7, 9.6)]); h.poly([(2.4, 13.6), (4, 6.8), (6, 12.4)])
        h.poly([(-9.6, 19), (-8, 26.5), (-2, 29.4), (4.6, 27.6), (7.6, 21.6), (4, 21.6), (0, 22.4), (-5, 21.2)])
        for k in range(6): h.line([(-6.6 + k * 2.4, 22.2), (-7.4 + k * 2.6, 27.4)], .45, 0)
    return j


def staff(p, hand, top=400, crook=False, w=3.6):
    """A walking staff standing through a hand; crook=True bends its top into a shepherd's hook."""
    x = hand[0]; p.limb((x - 4, 2), (x, top), w, w * .8)
    if crook: p.curve([(x, top), (x + 5, top + 26), (x + 28, top + 36), (x + 46, top + 18), (x + 40, top - 4)], w * 2, w * 1.3)


def jar(p, s=1.0):
    """A water jar with two handles, standing at the origin."""
    p.poly([(-12 * s, 0), (12 * s, 0), (15 * s, 5 * s), (-15 * s, 5 * s)]); p.oval(0, 34 * s, 26 * s, 31 * s); p.poly([(-9 * s, 58 * s), (-11 * s, 80 * s), (-15 * s, 84 * s), (15 * s, 84 * s), (11 * s, 80 * s), (9 * s, 58 * s)])
    for sg in (-1, 1): p.ring(sg * 17 * s, 62 * s, 9 * s, 2.6 * s)
    for k in range(-2, 3): p.diamond(k * 8.4 * s, 36 * s, 2.4 * s, 4.4 * s)


def gift(p, kind="gold", s=1.0):
    """What a wise man carries, standing at the origin: gold (a small chest), frankincense (a lidded jar), myrrh (a slender flask)."""
    if kind == "gold":
        p.poly([(-22 * s, 0), (22 * s, 0), (22 * s, 22 * s), (-22 * s, 22 * s)]); p.oval(0, 22 * s, 23 * s, 15 * s, 0, 255, 0, 180); p.line([(-20 * s, 21 * s), (20 * s, 21 * s)], 1.4 * s, 0)
        for k in (-1, 0, 1): p.diamond(k * 12 * s, 10 * s, 3 * s, 5 * s)
    elif kind == "frankincense":
        p.poly([(-9 * s, 0), (9 * s, 0), (11 * s, 4 * s), (-11 * s, 4 * s)]); p.oval(0, 20 * s, 17 * s, 17 * s); p.oval(0, 36 * s, 12 * s, 7 * s, 0, 255, 0, 180); p.disc(0, 45 * s, 3.6 * s)
        for k in range(-1, 2): p.disc(k * 8 * s, 20 * s, 2.2 * s, 0)
    else:
        p.poly([(-8 * s, 0), (8 * s, 0), (10 * s, 4 * s), (-10 * s, 4 * s)]); p.oval(0, 16 * s, 13 * s, 14 * s); p.limb((0, 26 * s), (0, 46 * s), 4 * s, 3 * s); p.poly([(-7 * s, 46 * s), (7 * s, 46 * s), (4 * s, 52 * s), (-4 * s, 52 * s)]); p.disc(0, 55 * s, 3 * s)
        p.diamond(0, 16 * s, 3 * s, 6 * s)


def baby(p, s=1.0):
    """The child: a small swaddled shape, its head toward +x, lying at the origin."""
    p.oval(-4 * s, 13 * s, 34 * s, 13 * s, 5); p.disc(30 * s, 20 * s, 10.5 * s)
    for k in range(3): p.line([(-22 * s + k * 15 * s, 3 * s), (-14 * s + k * 15 * s, 25 * s)], 1.5 * s, 0)


def manger(p, s=1.0, child=True, seed=3):
    """A feeding trough on crossed legs, full of straw; child=True lays the baby in it. Its rim is about 78 s above the ground."""
    r = random.Random(seed)
    for x in (-46, 46): p.limb((x * s - 20 * s, 0), (x * s + 20 * s, 62 * s), 4.6 * s); p.limb((x * s + 20 * s, 0), (x * s - 20 * s, 62 * s), 4.6 * s)
    p.poly([(-78 * s, 78 * s), (-62 * s, 38 * s), (62 * s, 38 * s), (78 * s, 78 * s)])
    for k in range(5): p.line([(-52 * s + k * 26 * s, 44 * s), (-56 * s + k * 28 * s, 72 * s)], 1.6 * s, 0)
    for k in range(26):
        x = (-76 + k * 6 + r.random() * 5) * s; p.poly([(x - 2.5 * s, 74 * s), (x + (r.random() - .5) * 26 * s, (88 + r.random() * 16) * s), (x + 2.5 * s, 74 * s)])
    if child: baby(p.at(-2 * s, 80 * s, s))


def stable_front(p, w=1000, h=520):
    """The stable's timber frame and thatched roof, open at the front: posts at +-w/2, a beam at h, a gable above it. Its
    lantern is a hole: put a glow behind it (at (+.2 w, h - 70) from the origin) before this is cut."""
    r = random.Random(4)
    for sg in (-1, 1):
        x = sg * w / 2; p.poly([(x - 20, -8), (x - 15, h * .5), (x - 17, h + 12), (x + 17, h + 12), (x + 14, h * .5), (x + 21, -8)])
        p.limb((x - sg * 8, h - 150), (x - sg * 150, h - 4), 9, 8)                                                  # a brace
    p.limb((-w / 2 - 60, h), (w / 2 + 60, h), 15, 14); peak = h + w * .2
    p.limb((0, h), (0, peak - 20), 9, 8); p.limb((-w * .22, h), (0, h + w * .09), 6, 6); p.limb((w * .22, h), (0, h + w * .09), 6, 6)
    for sg in (-1, 1):                                                                                              # the thatch, with a ragged eave
        a, b = (sg * (w / 2 + 130), h - 26), (0, peak); n = 22
        p.poly([a, (a[0], a[1] + 16), (0, peak + 48), (0, peak - 8)])
        for k in range(n):
            q = (k + r.random() * .6) / n; x, y = lerp(a[0], b[0], q), lerp(a[1], b[1], q); p.poly([(x - 14, y + 6), (x + sg * (r.random() * 8), y - 26 - r.random() * 22), (x + 14, y + 6)])
        for k in range(9): q = (k + .5) / 9; x, y = lerp(a[0], b[0], q), lerp(a[1], b[1], q) + 24; p.line([(x - 26, y - sg * 26 * (peak - a[1]) / (b[0] - a[0]) * sg), (x + 26, y + sg * 26 * (peak - a[1]) / (b[0] - a[0]) * sg)], 1.5, 0)
    p.oval(0, peak + 34, 40, 20)
    lx = w * .2; p.line([(lx, h), (lx, h - 26)], 2.4); lantern(p.at(lx, h - 22, 1.5))


def stable_back(p, w=1000, h=520):
    """What stands at the back of the stable, on its own paler sheet: a rail fence and a heap of hay."""
    r = random.Random(9)
    for y in (70, 132): p.limb((-w / 2, y), (w / 2, y + 4), 7, 7)
    for k in range(9): x = -w / 2 + (k + .5) * w / 9; p.limb((x, 0), (x + 3, 168), 8, 6)
    for sg, ww, hh in ((-1, 300, 150), (1, 240, 120)):
        cx = sg * w * .33; p.oval(cx, 0, ww / 2, hh, 0, 255, 0, 180)
        for k in range(30): a = math.radians(r.random() * 180); p.limb((cx + math.cos(a) * ww * .46, math.sin(a) * hh * .92), (cx + math.cos(a) * ww * .56, math.sin(a) * hh * 1.1 + 6), 2, 1)


def arch(p, x, y, hw, hh, v=0):
    """An arched opening (a door or a window) standing on (x, y), hw half as wide and hh tall."""
    p.poly([(x - hw, y), (x - hw, y + hh - hw)] + [(x - hw * math.cos(math.radians(a)), y + hh - hw + hw * math.sin(math.radians(a))) for a in range(15, 180, 15)] + [(x + hw, y + hh - hw), (x + hw, y)], v)


def house(p, w=220, h=200, seed=1, door=True, dome=False, upper=False, windows=True):
    """A flat-roofed house of the Judean hills, standing at the origin: thick walls, a parapet, small arched windows (holes:
    light shows through), roof-beam ends, sometimes a dome or an upper room."""
    r = random.Random(seed * 53 + 1)
    p.poly([(-w / 2 - 5, -8), (-w / 2, h), (w / 2, h), (w / 2 + 5, -8)]); p.poly([(-w / 2 - 6, h), (-w / 2 - 6, h + 10), (w / 2 + 6, h + 10), (w / 2 + 6, h)])
    for x in (-w / 2, w / 2): p.poly([(x - 10, h + 10), (x - 7, h + 22), (x + 7, h + 22), (x + 10, h + 10)])
    if dome: dx = w * .14; p.oval(dx, h + 10, w * .27, w * .23, 0, 255, 0, 180); p.limb((dx, h + 10 + w * .23), (dx, h + 10 + w * .31), 2.4, 1)
    if upper:
        ux, uw, uh = -w * .2, w * .44, h * .44; p.poly([(ux - uw / 2, h), (ux - uw / 2, h + uh), (ux + uw / 2, h + uh), (ux + uw / 2, h)]); p.poly([(ux - uw / 2 - 5, h + uh), (ux - uw / 2 - 5, h + uh + 8), (ux + uw / 2 + 5, h + uh + 8), (ux + uw / 2 + 5, h + uh)])
        arch(p, ux, h + uh * .3, uw * .13, uh * .46)
    dx = (r.random() - .5) * w * .4
    if door: arch(p, dx, -8, min(20, w * .1), min(84, h * .5))
    if windows:
        n = max(1, int(w // 84))
        for k in range(n):
            x = -w / 2 + w * (k + .5) / n + (r.random() - .5) * w * .08; y = h * (.56 + r.random() * .1)
            if not door or abs(x - dx) > 34 or y > h * .5 + 20: arch(p, x, y, 8 + r.random() * 3, 30)
    for k in range(int((w - 16) // 24)): p.disc(-w / 2 + 16 + k * 24, h - 9, 2.1, 0)


def cypress(p, h=300):
    p.limb((0, 0), (0, h * .2), h * .02); p.poly([(0, h * .08)] + [(-h * .085 * math.sin(math.pi * k / 10) ** .7, h * (.08 + .92 * k / 10)) for k in range(1, 10)] + [(0, h)] + [(h * .085 * math.sin(math.pi * k / 10) ** .7, h * (.08 + .92 * k / 10)) for k in range(9, 0, -1)])


def town(L, x0, x1, y, seed=1, s=1.0, step=150, trees=True):
    """A row of flat-roofed houses from x0 to x1 along the line y, cut on a scenery sheet (L is the layer's pen)."""
    r = random.Random(seed * 71 + 5); x = x0
    while x < x1:
        w = (130 + r.random() * 150) * s; h = (110 + r.random() * 170) * s
        house(L.at(x, y + 6 * s, 1), w, h, seed=int(x) + seed, door=r.random() < .6, dome=r.random() < .22, upper=r.random() < .3)
        if trees and r.random() < .34: (tree(L.at(x + w * .7, y + 4, s * (.7 + r.random() * .3)), "palm", seed=int(x)) if r.random() < .6 else cypress(L.at(x + w * .7, y + 4, s), 300 + r.random() * 120))
        x += w * (.62 + r.random() * .5) + step * s * r.random() * .5


def well(p):
    """A stone well with a winding post and a bucket."""
    p.poly([(-70, 0), (-62, 74), (62, 74), (70, 0)]); p.poly([(-72, 74), (-72, 86), (72, 86), (72, 74)])
    for k in range(5): p.line([(-52 + k * 26, 20 + (k % 2) * 22), (-36 + k * 26, 20 + (k % 2) * 22)], 1.6, 0)
    for x in (-56, 56): p.limb((x, 84), (x, 214), 6, 5)
    p.limb((-70, 214), (70, 214), 6, 6); p.line([(8, 214), (8, 150)], 2); p.poly([(-4, 150), (-1, 122), (17, 122), (20, 150)]); p.poly([(-78, 214), (-92, 228), (-64, 232), (-56, 220)])


def bench(p):
    """Joseph's workbench with a plank on it, and shavings on the floor."""
    p.poly([(-150, 128), (150, 128), (150, 148), (-150, 148)]); p.limb((-128, 130), (-138, 0), 9, 8); p.limb((128, 130), (138, 0), 9, 8); p.limb((-132, 48), (132, 48), 5)
    p.poly([(-176, 148), (124, 148), (124, 160), (-176, 160)])                                                     # the plank
    for k, x in enumerate((-60, -20, 44, 92, 176, 210)): p.ring(x, 9, 8 + k % 3 * 2, 2.2)                          # curls of wood


def mallet(p, s=1.0):
    """A mallet held at the origin, its head up."""
    p.limb((0, -12 * s), (0, 62 * s), 3.2 * s); p.poly([(-24 * s, 56 * s), (24 * s, 56 * s), (24 * s, 86 * s), (-24 * s, 86 * s)])


def scroll(p, s=1.0):
    """An open scroll held at the origin (its middle)."""
    p.poly([(-17 * s, -38 * s), (17 * s, -38 * s), (17 * s, 38 * s), (-17 * s, 38 * s)], 215); p.limb((-21 * s, 40 * s), (21 * s, 40 * s), 5 * s); p.limb((-21 * s, -40 * s), (21 * s, -40 * s), 5 * s)
    for k in range(6): p.line([(-11 * s, (26 - k * 10) * s), (11 * s, (26 - k * 10) * s)], 1.5 * s)


def columns(p, h=560):
    """Two stone columns and the lintel they carry, with a hanging banner: the empire's corner of the square."""
    for x in (-120, 120):
        p.poly([(x - 34, 0), (x - 34, 18), (x - 24, 26), (x - 21, h - 24), (x - 32, h - 10), (x - 32, h), (x + 32, h), (x + 32, h - 10), (x + 21, h - 24), (x + 24, 26), (x + 34, 18), (x + 34, 0)])
        for k in (-1, 0, 1): p.line([(x + k * 11, 40), (x + k * 11, h - 40)], 1.6, 0)
    p.poly([(-176, h), (176, h), (176, h + 46), (-176, h + 46)]); p.poly([(-190, h + 46), (190, h + 46), (0, h + 130)]); p.oval(0, h + 76, 20, 14, 0, 0)
    p.poly([(-46, h), (46, h), (46, h - 150), (0, h - 186), (-46, h - 150)]); p.ring(0, h - 76, 26, 4, 0); p.diamond(0, h - 76, 9, 13)


def xmas_tree(p, h=560):
    """A decorated fir tree of our own time, standing at the origin in a small tub, a star on its top. tree_lights(h) gives
    where its lights go."""
    p.poly([(-h * .07, 0), (h * .07, 0), (h * .055, h * .09), (-h * .055, h * .09)]); p.limb((0, h * .08), (0, h * .2), h * .02)
    for k in range(5):
        y0 = h * (.14 + k * .15); w = h * (.30 - k * .048)
        p.poly([(-w, y0), (-w * .52, y0 + h * .06), (-w * .64, y0 + h * .07), (0, y0 + h * .3), (w * .64, y0 + h * .07), (w * .52, y0 + h * .06), (w, y0)])
    for x, y in tree_lights(h): p.disc(x, y, h * .013, 0)
    star(p.at(0, h * .955), h * .06, 5, .42)


def tree_lights(h=560):
    out = []
    for k in range(5):
        y0 = h * (.14 + k * .15); w = h * (.30 - k * .048); n = 5 - k if k < 4 else 1
        for i in range(n): q = (i + .5) / n; out.append(((q - .5) * 1.5 * w, y0 + h * .035 + h * .02 * math.sin(q * 7 + k)))
    return out


def candle(p, s=1.0):
    """A candle in a small holder, standing at the origin; its wick is 96 s above it (light it with a glow there)."""
    p.poly([(-26 * s, 0), (26 * s, 0), (20 * s, 8 * s), (-20 * s, 8 * s)]); p.ring(26 * s, 12 * s, 9 * s, 2.6 * s); p.poly([(-9 * s, 8 * s), (9 * s, 8 * s), (9 * s, 86 * s), (-9 * s, 86 * s)]); p.line([(0, 86 * s), (0, 94 * s)], 1.6 * s)


def pitched(p, w=240, h=170, seed=1):
    """A house of our own time, with a pitched roof, a chimney and windows (holes)."""
    r = random.Random(seed); p.poly([(-w / 2, -6), (-w / 2, h), (w / 2, h), (w / 2, -6)]); p.poly([(-w / 2 - 22, h - 4), (0, h + w * .36), (w / 2 + 22, h - 4)])
    p.poly([(w * .22, h + w * .1), (w * .22, h + w * .38), (w * .34, h + w * .38), (w * .34, h)])
    for k in range(2):
        x = -w * .24 + k * w * .48; y = h * (.38 + r.random() * .1); p.poly([(x - 20, y), (x + 20, y), (x + 20, y + 44), (x - 20, y + 44)], 0); p.line([(x, y), (x, y + 44)], 3); p.line([(x - 20, y + 22), (x + 20, y + 22)], 3)


# ---------- the cast sheet ----------
def sheet():
    def mary_on_donkey(p):
        d = donkey(p.at(0, 0, 1.5), 30, cloth=True); bx, by = d["back"][0] * 1.5, d["back"][1] * 1.5; dressed(p.at(bx - 6, by - hip_height(RIDE, MARY) + 6), RIDE, MARY)
    def wise_on_camel(p):
        c = camel(p.at(0, 0, 1.0), 40); dressed(p.at(c["seat"][0] - 4, c["seat"][1] - hip_height(RIDE, WISE_2) * .7 + 4, .7), RIDE, WISE_2)
    def with_(look, q, thing):
        def f(p): j = dressed(p, q, look); thing(p, j)
        return f
    return cast_sheet("The Story of Christmas", [
        ("Mary", lambda p: dressed(p, HEART, MARY)), ("Mary, with the child", with_(MARY, CRADLE, lambda p, j: baby(p.at(j["handF"][0] - 16, j["handF"][1] - 4, .8, 12)))),
        ("Joseph", with_(JOSEPH, "stand", lambda p, j: staff(p, j["handF"], 400))), ("the angel Gabriel", lambda p: angel(p.at(0, 20, .78), .6)),
        ("angel with a horn", lambda p: angel(p.at(-20, 20, .78), 2.0, "horn")),
        ("the manger", lambda p: manger(p, 1.5)), ("donkey", lambda p: donkey(p.at(0, 0, 1.3))), ("ox", lambda p: ox(p.at(0, 0, 1.25))), ("on the road", lambda p: mary_on_donkey(p.at(0, 0, .8))),
        ("old shepherd", with_(SHEP_OLD, "look_up", lambda p, j: staff(p, j["handF"], 400, True))),
        ("young shepherd", lambda p: dressed(p, "shade", SHEP_YOUNG)), ("shepherd boy", lambda p: dressed(p, "cheer", SHEP_BOY)),
        ("sheep and lamb", lambda p: (sheep(p.at(-70, 0, 1.5), 10), sheep(p.at(90, 0, 1.5), 0, lamb=True, graze=1))),
        ("wise man, gold", with_(WISE_1, HOLD, lambda p, j: gift(p.at(j["handF"][0] + 10, j["handF"][1] + 2), "gold"))),
        ("wise man, frankincense", with_(WISE_2, HOLD, lambda p, j: gift(p.at(j["handF"][0] + 6, j["handF"][1] + 2), "frankincense"))),
        ("wise man, myrrh", with_(WISE_3, "kneel", lambda p, j: gift(p.at(j["handF"][0] + 6, j["handF"][1] + 2), "myrrh"))),
        ("on a camel", lambda p: wise_on_camel(p.at(-20, 0, .82))), ("innkeeper", lambda p: dressed(p, "point", INNKEEPER)),
        ("the emperor's herald", with_(HERALD, "carry", lambda p, j: scroll(p.at(j["handF"][0] + 8, j["handF"][1] + 20)))), ("townsfolk", lambda p: (dressed(p.at(-70, 0, .8), "stand", TOWN_WOMAN), dressed(p.at(70, 0, .8), "think", TOWN_OLD))),
        ("the stable", lambda p: (stable_back(p.at(0, 0, .3)), stable_front(p.at(0, 0, .3)))), ("house", lambda p: house(p, 230, 220, seed=3, upper=True)),
        ("the star", lambda p: star(p.at(0, 200), 120, 8, .2, 2.0, tail=1.7)), ("today", lambda p: (dressed(p.at(-90, 0, .8), "stand", GRAN), dressed(p.at(20, 0, .8), "cheer", GIRL), dressed(p.at(110, 0, .8), "give", FATHER))),
        ("tree and candle", lambda p: (xmas_tree(p.at(-40, 0, .62)), candle(p.at(120, 0, 1.2)))),
    ])
