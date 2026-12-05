"""The cast of Anansi and the Pot of Wisdom: Anansi the spider and his son Ntikuma (one puppet at two sizes), the villagers
(the engine's people with their own looks), the great tree, the web, and the wisdom itself, which is light.

Every puppet is cut with a y-up pen: it stands at the pen's (0, 0), facing right."""
import math, random
from shadow import cast_sheet, lerp, clamp, ease, rnd, W, H, GROUND
from puppets import *

GOLD = (255, 224, 128)                                   # the colour of wisdom

FARMER = dict(hair="cone", dress="wrap", pattern="zigzag", build=1.08)
GRANDMA = dict(h=330, hair="wrap", dress="robe", pattern="diamonds", build=1.1, belly=.3)
CHILD = dict(h=240, head=1.28, hair="braids", dress="tunic", pattern="dots")
ELDER = dict(hair="cap", dress="robe", pattern="dots", beard=True)
WOMAN = dict(h=360, hair="bun", dress="robe", pattern="zigzag")


# ---------- Anansi ----------
def ik(a, b, l1, l2, bend=1):
    """A two-part limb from a toward b: returns (knee, end). bend picks the side the knee goes (+1 anticlockwise of the line)."""
    dx, dy = b[0] - a[0], b[1] - a[1]; dist = math.hypot(dx, dy) or 1e-6; d = max(abs(l1 - l2) + .01, min(l1 + l2 - .01, dist))
    base = math.atan2(dy, dx); al = math.acos(clamp((l1 * l1 + d * d - l2 * l2) / (2 * l1 * d), -1, 1))
    return (a[0] + l1 * math.cos(base + bend * al), a[1] + l1 * math.sin(base + bend * al)), (a[0] + dx / dist * d, a[1] + dy / dist * d)


def _leg(p, a, b, l1, l2, bend, w=6.0, claw=True):
    k, e = ik(a, b, l1, l2, bend); p.limb(a, k, w, w * .62); p.limb(k, e, w * .62, w * .3); p.disc(k[0], k[1], w * .2, 0)
    if claw: p.disc(e[0], e[1], w * .46)
    return e


def _eye(p, x, y, r, lid=None, low=None):
    """A round eye hole; lid=(c, tilt) closes it from above down to c*r above its middle (tilt in degrees), low the same from below."""
    pts = []
    for i in range(36):
        t = math.radians(i * 10); ex, ey = r * math.cos(t), r * math.sin(t)
        for cut, sg in ((lid, 1), (low, -1)):
            if cut:
                ph = math.radians(cut[1]); nx, ny = -math.sin(ph) * sg, math.cos(ph) * sg; dd = ex * nx + ey * ny - cut[0] * r
                if dd > 0: ex -= nx * dd; ey -= ny * dd
        pts.append((x + ex, y + ey))
    p.poly(pts, 0)


MOODS = {"calm": {}, "sly": dict(lid=(.3, 0)), "happy": dict(low=(.15, 0)), "angry": dict(lid=(.25, 24)), "sad": dict(lid=(.45, -20)),
         "wide": dict(big=1.22), "sleepy": dict(lid=(-.15, 0)), "dizzy": dict(big=1.1)}


def _head(p, mood="calm", gaze=(1, 0), talk=0.0, blink=False, R=36):
    m = MOODS[mood]; p.disc(0, 0, R); p.poly([(1, -R + 4), (5, -R - 11), (11, -R + 3)]); p.poly([(15, -R + 6), (22, -R - 8), (25, -R + 9)])      # fangs
    for k, (a, L) in enumerate(((-28, 20), (-12, 26), (4, 19))):                                                                                # a tuft
        r = math.radians(a + 90); p.curve([(R * math.cos(r) * .9, R * math.sin(r) * .9), ((R + L * .6) * math.cos(r) - 3, (R + L * .6) * math.sin(r)), ((R + L) * math.cos(r) - 9, (R + L) * math.sin(r) - 2)], 3.4, 1)
    g = math.hypot(*gaze) or 1; gx, gy = gaze[0] / g, gaze[1] / g
    for k, (ex, ey, er) in enumerate(((-7, 6, 12.5), (19, 5, 9.5))):
        er *= m.get("big", 1)
        if blink: p.line([(ex - er * .8, ey), (ex + er * .8, ey)], 2.2, 0); continue
        lid = m.get("lid"); low = m.get("low")
        if lid: lid = (lid[0], -lid[1] if k == 0 else lid[1])
        _eye(p, ex, ey, er, lid, low)
        if mood == "dizzy": p.ring(ex, ey, er * .55, 2.2, 255); p.disc(ex, ey, er * .14)
        else: p.disc(ex + gx * er * .42, ey + gy * er * .42 - (er * .15 if lid else 0), er * (.36 if "big" in m else .46))
    if mood in ("angry", "sad"): p.oval(10, -22 - talk * 2, 10, 3 + talk * 5, 0, 0, 20, 160) if mood == "angry" else p.oval(10, -22, 8, 2 + talk * 5, 0, 0)
    else: p.oval(9, -17, 11, 4.5 + talk * 7, 0, 0, 200, 340) if talk < .3 else p.oval(10, -20, 8, 2 + talk * 7, 0, 0)


def _abdomen(p, kid=False):
    """The round back half, cut with its pattern. Drawn standing on its point: its tip (the spinneret) is at the bottom."""
    p.oval(0, 0, 64, 80); p.poly([(-16, -70), (0, -96), (16, -70)])
    if kid:
        p.disc(0, 4, 10, 0)
        for k in range(6): a = math.radians(k * 60 + 30); p.disc(34 * math.cos(a), 4 + 40 * math.sin(a), 7, 0)
        return
    p.diamond(0, 4, 22, 33, 0); p.diamond(0, 4, 12, 19, 255); p.diamond(0, 4, 4.5, 7.5, 0)
    for s in (1, -1):
        p.poly([(-24, 4 + s * 42), (0, 4 + s * 64), (24, 4 + s * 42), (17, 4 + s * 37), (0, 4 + s * 53), (-17, 4 + s * 37)], 0)
        p.disc(s * 40, 4, 6.5, 0); p.disc(s * 34, 34, 4.6, 0); p.disc(s * 34, -26, 4.6, 0)


def _gait(dist, off, A=48):
    """Where a foot is in its step after the body has gone dist: (x offset, lift). It stands still on the ground, then swings."""
    u = (dist / (2 * A / .6) + off) % 1.0
    if u < .6: return A * (1 - 2 * u / .6), 0.0
    v = (u - .6) / .4; return -A + 2 * A * v, 22 * math.sin(math.pi * v)


def anansi(p, mode="up", dist=0.0, hands=None, mood="calm", gaze=(1, 0), talk=0.0, blink=False, t=0.0, kid=False, load=None, flail=0.0, nod=0.0, feet=True):
    """Anansi. mode "up": standing upright on two legs with two more trailing, four arms free; "crawl": on all eight, the way he
    climbs (turn the pen to put him on a trunk). dist: pixels walked. hands: {"a": (x, y), ...} where arms a, b (near) and c, d (far)
    reach, in his own coordinates (and "a_bend": 1 to turn that elbow up); the others sway. mood: calm, sly, happy, angry, sad, wide, sleepy, dizzy. gaze: where the eyes
    look. load: "belly" or "back" straps the pot on (crawl). flail 0..1 throws the legs about (slipping). kid: Ntikuma's pattern.
    Returns the hand positions and the head's place."""
    hands = hands or {}; R = 41 if kid else 36
    if mode == "crawl":
        bh = 50 if load == "belly" else 0; ty = 86 + bh
        legs = [(-18, -240, 160, 215, -1), (-10, -186, 140, 190, -1), (-14, -128, 120, 165, -1), (-6, -72, 95, 120, -1),
                (10, 80, 95, 125, 1), (16, 130, 115, 150, 1), (12, 178, 130, 175, 1), (20, 228, 150, 200, 1)]
        order = [0, 2, 5, 7, 1, 3, 4, 6]                                         # the far four first
        if load == "back": pot(p.at(-124, ty + 98, .85, -90)); p.line([(-104, ty + 30), (-98, ty + 136), (-92, ty + 30)], 2.5); p.line([(-72, ty + 30), (-66, ty + 132), (-60, ty + 30)], 2.5)
        for n, i in enumerate(order):
            bx, fx, l1, l2, bend = legs[i]; gx, lift = _gait(dist, (i % 2) * .5 + (i // 4) * .12, 30)
            tx, tyy = fx + gx, lift
            if flail > 0: tx = lerp(tx, fx * .9 + 40 * math.sin(t * 13 + i * 1.9), flail); tyy = lerp(tyy, 90 + bh + 90 * math.sin(t * 11 + i * 2.6), flail)
            _leg(p, (bx, ty + 4), (tx, tyy), l1 + bh * .2, l2 + bh * .2, bend, 7.4 if n >= 4 else 6.4)
        if load == "belly":
            pot(p.at(-60, 42, .8, -90)); p.line([(-34, 6), (-26, ty + 30), (-16, 6)], 2.5); p.line([(-6, 8), (0, ty + 30), (8, 8)], 2.5)
        _abdomen(p.at(-80, ty + 14, .85, -80), kid); p.oval(0, ty, 46, 32)
        hp = p.at(54, ty - 26, R / 36.0, nod); _head(hp, mood, gaze, talk, blink)
        return dict(head=(54, ty - 26))
    # upright
    rear = []
    for i, (fx, l1, l2, off) in enumerate(((-200, 168, 238, .25), (-142, 150, 216, .75))):
        gx, lift = _gait(dist, off); rear.append(((-16, 186), (fx + gx, lift), l1, l2))
    for a, b, l1, l2 in rear: _leg(p, a, b, l1, l2, -1, 6.2)
    sway = lambda k: (5 * math.sin(t * 1.7 + k * 2), 6 * math.sin(t * 2.1 + k * 1.3))
    rest = {"a": (96, 170), "b": (72, 112), "c": (120, 214), "d": (110, 146)}; base = {"a": (22, 218), "b": (24, 188), "c": (22, 218), "d": (24, 188)}; out = {}
    def arm(k):
        tgt = hands.get(k) or add(rest[k], sway("abcd".index(k)))
        out[k] = _leg(p, base[k], tgt, 82, 82, hands.get(k + "_bend", -1), 5.4)
    arm("c"); arm("d")
    _abdomen(p.at(-48, 118, 1, -18), kid); p.oval(4, 196, 36, 44, -8)
    if feet:
        for i, (fx, bend, off) in enumerate(((-30, -1, 0), (42, 1, .5))):
            gx, lift = _gait(dist, off); _leg(p, (-2, 162), (fx + gx, lift), 96, 100, bend, 7); p.limb((fx + gx - 2, lift), (fx + gx + 16, lift), 3.6, 2.4)
    hp = p.at(30, 262, R / 36.0, nod); _head(hp, mood, gaze, talk, blink)
    arm("a"); arm("b"); out["head"] = (30, 262)
    return out


# ---------- the web, the great tree ----------
def web(p, r=520, spokes=15, rings=12, seed=3, a0=0, a1=360):
    """A spider's web centred on the pen's origin, cut as thin threads (a0..a1 keeps only a part of it: a corner web)."""
    rr = random.Random(seed); angs = [a0 + (a1 - a0) * (k + (rr.random() - .5) * .5) / spokes for k in range(spokes + (0 if a1 - a0 >= 360 else 1))]
    ends = [r * (.82 + rr.random() * .4) for _ in angs]
    for a, e in zip(angs, ends): p.line([(0, 0), (e * math.cos(math.radians(a)), e * math.sin(math.radians(a)))], 2.2)
    n = len(angs); pairs = n if a1 - a0 >= 360 else n - 1
    for k in range(1, rings + 1):
        q = (k / rings) ** 1.25
        for i in range(pairs):
            a, b = math.radians(angs[i]), math.radians(angs[(i + 1) % n] + (360 if i == n - 1 else 0)); ra, rb = ends[i] * q, ends[(i + 1) % n] * q
            A, B = (ra * math.cos(a), ra * math.sin(a)), (rb * math.cos(b), rb * math.sin(b)); am = (a + b) / 2; rm = (ra + rb) / 2 * .9
            p.line([A, (rm * math.cos(am), rm * math.sin(am)), B], 1.5)


def _tree_w(y, w=250): return w * (.5 + .5 * math.exp(-y / 520)) * (1 + .03 * math.sin(y / 97)) / 2
def _tree_c(y): return 14 * math.sin(y / 420) + 8 * math.sin(y / 170)


def trunk_edge(y, w=250, side=-1):
    """How far the great tree's bark is from the pen's x axis at height y (side -1: its left face), for a climber to hold on to."""
    return _tree_c(y) + side * _tree_w(y, w)


def great_tree(p, h=1400, w=250, seed=4, crown=False):
    """The tallest tree in the forest, rooted at the origin: a huge trunk with buttress roots, boughs, hanging vines; h is how
    much of it is cut (it usually runs off the top of the picture). crown adds the leafy top."""
    r = random.Random(seed); n = int(h // 60); wd = lambda y: _tree_w(y, w); cx = _tree_c
    p.poly([(cx(k * 60) - wd(k * 60), k * 60) for k in range(n + 1)] + [(cx(k * 60) + wd(k * 60), k * 60) for k in range(n, -1, -1)])
    for s in (-1, 1):                                                                           # buttress roots
        p.poly([(s * w * .34, -10), (s * w * 1.15, -10), (s * w * .8, 30), (s * w * .52, 120), (s * w * .42, 300), (s * w * .2, 300)])
        p.poly([(s * w * .9, -10), (s * w * 1.7, -10), (s * w * 1.2, 16)])
    y = 380
    while y < h - 100:                                                                          # boughs with leaves and vines
        s = 1 if r.random() < .5 else -1; L = 220 + r.random() * 240; a = s * (58 + r.random() * 24)
        tips = branches(p, cx(y) + s * wd(y) * .7, y, a, L, 44 + r.random() * 16, 2, r, 36, .66)
        for tx, ty in tips:
            for k in range(3): p.oval(tx + (r.random() - .5) * 110, ty + (r.random() - .3) * 50, 70 + r.random() * 50, 26 + r.random() * 16, (r.random() - .5) * 30)
            if r.random() < .7: vl = 120 + r.random() * 260; p.curve([(tx, ty), (tx + 10, ty - vl * .5), (tx - 6, ty - vl)], 3.6, 1.4); p.oval(tx - 6, ty - vl, 6, 11)
        y += 250 + r.random() * 260
    for k in range(int(h // 46)):                                                               # bark: thin slits of light
        y = 40 + r.random() * (h - 80); x = cx(y) + (r.random() - .5) * wd(y) * 1.5; L = 30 + r.random() * 70
        p.line([(x, y), (x + (r.random() - .5) * 6, y + L)], 1.6, 0)
    if crown:
        for k in range(26):
            a = r.random() * math.pi; rr = 260 + r.random() * 240; p.oval(cx(h) + rr * math.cos(a), h - 60 + rr * math.sin(a) * .55, 120 + r.random() * 80, 50 + r.random() * 30, (r.random() - .5) * 30)


def shard(p, k=0):
    """A piece of the broken pot."""
    pts = [[(-30, -10), (-8, 26), (26, 12), (18, -22)], [(-22, -18), (-26, 14), (4, 24), (24, -6)], [(-14, -12), (0, 20), (18, -10)], [(-26, 0), (-6, 16), (22, 6), (10, -16), (-12, -14)]][k % 4]
    p.poly(pts); p.diamond(0, 2, 3.4, 5.4) if k % 2 == 0 else None


def hoe(p, hand):
    """The farmer's hoe, held in a hand (pass the joint)."""
    p.limb((hand[0] - 26, hand[1] - 150), (hand[0] + 22, hand[1] + 120), 3.2, 2.6); p.poly([(hand[0] + 14, hand[1] + 108), (hand[0] + 62, hand[1] + 86), (hand[0] + 70, hand[1] + 100), (hand[0] + 24, hand[1] + 126)])


def maize(p, n=7, seed=1, h=250, spread=260):
    """A stand of maize, rooted at the origin."""
    r = random.Random(seed)
    for i in range(n):
        x = (i / (n - 1) - .5) * spread + (r.random() - .5) * 20; hh = h * (.7 + r.random() * .4); p.curve([(x, -4), (x + 4, hh * .6), (x - 3, hh)], 6, 2.4)
        for k in range(4):
            y = hh * (.25 + k * .18); s = 1 if (k + i) % 2 else -1; L = 60 + r.random() * 40
            p.poly([(x, y - 5), (x + s * L * .55, y + L * .42), (x + s * L, y + L * .08), (x + s * L * .5, y + L * .2), (x, y + 6)])
        p.oval(x - 3, hh + 12, 5, 16)


def stool(p):
    p.poly([(-38, 62), (38, 62), (30, 50), (-30, 50)]); p.limb((-26, 52), (-34, 0), 5, 4); p.limb((26, 52), (34, 0), 5, 4); p.limb((-30, 22), (30, 22), 2.5)


# ---------- the cast sheet ----------
def sheet():
    def with_pot(p): h = anansi(p, hands={"a": (118, 150), "b": (112, 96), "d": (126, 120)}, mood="sly"); pot(p.at(150, 84, 1.0))
    return cast_sheet("Anansi and the Pot of Wisdom", [
        ("Anansi", lambda p: anansi(p.at(30, 0, .82))), ("walking, sly", lambda p: anansi(p.at(30, 0, .82), dist=70, mood="sly")),
        ("with the pot", lambda p: with_pot(p.at(10, 0, .82))), ("angry", lambda p: anansi(p.at(30, 0, .82), mood="angry", hands={"a": (90, 330), "c": (130, 320), "b": (110, 230), "d": (140, 240)}, talk=.8)),
        ("dizzy", lambda p: anansi(p.at(30, 0, .82), mood="dizzy")),
        ("crawling", lambda p: anansi(p.at(0, 0, .66), "crawl", dist=20)), ("pot on his belly", lambda p: anansi(p.at(0, 0, .66), "crawl", load="belly", mood="sad")),
        ("pot on his back", lambda p: anansi(p.at(0, 0, .66), "crawl", load="back", mood="happy")),
        ("Ntikuma", lambda p: anansi(p.at(10, 0, .5), kid=True, mood="wide", hands={"a": (150, 250)})), ("the pot", lambda p: pot(p, 56)),
        ("farmer", lambda p: hoe(p, person(p, "stand", FARMER)["handF"])), ("grandmother", lambda p: person(p, "give", GRANDMA, talk=.7)),
        ("child", lambda p: person(p, "cheer", CHILD)), ("elder", lambda p: person(p, "think", ELDER)), ("tortoise", lambda p: tortoise(p.at(0, 0, 1.3))),
    ])
