"""Ready-made pictures for a whiteboard: icons, a person and a robot, each a few marker strokes.

Every picture is a function fn(b, ...) that draws on the board `b` in a box 100 units across centred on (0, 0), x right, y down
(so it reaches from about -50 to 50). Put one on a board with

    b.put(icons.bulb, (x, y), size, at=word("idea"), dur=1.2)                 # size = pixels across; dur = seconds to draw it
    b.put(icons.person, (x, y), 260, at=..., dur=1.5, pose="wave", mood="smile")

Angles are as on the board: 0 = right, 90 = down, 180 = left, 270 = up. A story's own pictures go in its film/cast.py, written
the same way; copy the nearest one from here and change it. ICONS at the end lists them all for a sheet.
"""
import math
from wb import INK, RED, BLUE, GREEN, ORANGE, GREY, YELLOW, HI_BLUE, HI_GREEN, HI_ORANGE, HI_PINK, arc_pts


def _pol(r, deg, c=(0, 0)):
    return (c[0] + r * math.cos(math.radians(deg)), c[1] + r * math.sin(math.radians(deg)))


# ---- ideas and marks ----
def bulb(b, color=ORANGE, lit=True):
    b.arc((0, -12), 28, 118, 422); b.path([(-13, 13), (-11, 28), (11, 28), (13, 13)])
    b.line((-10, 34), (10, 34)); b.line((-6, 40), (6, 40)); b.curve([(-8, -4), (-3, -14), (0, -4), (3, -14), (8, -4)], width=3)
    if lit:
        for a in (180, 225, 270, 315, 360): b.line(_pol(36, a, (0, -12)), _pol(47, a, (0, -12)), color=color)


def star(b, color=None):
    b.path([_pol(44 if i % 2 == 0 else 18, -90 + i * 36) for i in range(10)], color=color, closed=True)


def heart(b, color=RED):
    b.curve([(0, 36), (-34, 2), (-36, -22), (-18, -32), (0, -16), (18, -32), (36, -22), (34, 2), (0, 36)], color=color)


def check(b, color=GREEN):
    b.path([(-32, 2), (-10, 28), (36, -30)], color=color, width=8)


def cross_mark(b, color=RED):
    b.line((-28, -28), (28, 28), color=color, width=8); b.line((28, -28), (-28, 28), color=color, width=8)


def question(b, color=RED):
    b.text("?", (-17, 35), 100, color=color)


def exclaim(b, color=RED):
    b.text("!", (-3, 35), 100, color=color)


def warning(b, color=RED):
    b.path([(0, -40), (42, 34), (-42, 34)], color=color, closed=True); b.line((0, -16), (0, 10), color=color); b.dot((0, 22), 5, color=color)


def lightning(b, color=ORANGE):
    b.path([(8, -46), (-18, 4), (0, 4), (-10, 46), (22, -8), (4, -8)], color=color, closed=True)


def target(b, color=RED):
    b.circle((0, 0), 40); b.circle((0, 0), 25); b.circle((0, 0), 10, color=color); b.dot((0, 0), 5, color=color)


def cycle(b, n=3, color=BLUE, r=36):
    """n curved arrows chasing each other round a circle."""
    step = 360 / n
    for i in range(n):
        a0 = -90 + i * step + 14; a1 = a0 + step - 30; pts = arc_pts((0, 0), r, r, a0, a1); b.path(pts, color=color)
        e = pts[-1]; t = math.radians(a1 + 90); b.path([(e[0] - 11 * math.cos(t - .5), e[1] - 11 * math.sin(t - .5)), e, (e[0] - 11 * math.cos(t + .5), e[1] - 11 * math.sin(t + .5))], color=color)


# ---- things ----
def gear(b, color=None, teeth=8):
    pts = []
    for k in range(teeth):
        a = k * 360 / teeth; pts += [_pol(28, a - 13), _pol(39, a - 8), _pol(39, a + 8), _pol(28, a + 13)]
    b.path(pts, color=color, closed=True); b.circle((0, 0), 11, color=color)


def clock(b, color=None, hand_color=RED):
    b.circle((0, 0), 40, color=color)
    for a in (0, 90, 180, 270): b.line(_pol(32, a), _pol(37, a), color=color)
    b.line((0, 0), (0, -26), color=hand_color); b.line((0, 0), (17, 9), color=hand_color); b.dot((0, 0), 4)


def cloud(b, color=None):
    b.curve([(-38, 12), (-42, -6), (-24, -16), (-14, -34), (10, -32), (20, -18), (38, -14), (44, 6), (30, 16), (-20, 18)], color=color, closed=True)


def sun(b, color=ORANGE):
    b.circle((0, 0), 20, color=color)
    for a in range(0, 360, 45): b.line(_pol(28, a), _pol(42, a), color=color)


def tree(b, color=GREEN):
    b.curve([(-6, 14), (-30, 12), (-36, -10), (-22, -22), (-14, -40), (8, -42), (20, -26), (36, -14), (30, 10), (6, 14)], color=color)
    b.path([(-6, 14), (-7, 46)]); b.path([(6, 14), (7, 46)]); b.line((-14, 46), (14, 46))


def grass(b, color=GREEN):
    for x in (-36, -12, 12, 34):
        b.path([(x - 5, 28), (x, 44), (x + 1, 22), (x + 3, 44), (x + 9, 30)], color=color, width=4)


def mountain(b, color=None):
    b.path([(-46, 36), (-12, -30), (4, -4), (16, -20), (46, 36)], color=color); b.path([(-21, -12), (-14, -6), (-9, -14), (-3, -9)], color=color, width=3)
    b.line((-48, 36), (48, 36), color=color)


def house(b, color=None):
    b.path([(-38, -4), (0, -40), (38, -4)], color=color); b.path([(-28, -12), (-28, 40), (28, 40), (28, -12)], color=color)
    b.rect(-8, 14, 8, 40, color=color); b.rect(12, 2, 22, 12, color=color)


def stairs(b, color=None):
    b.path([(-46, 40), (-23, 40), (-23, 22), (0, 22), (0, 4), (23, 4), (23, -14), (46, -14)], color=color)


def flag(b, color=RED):
    b.line((-24, 46), (-24, -44)); b.curve([(-24, -42), (-4, -48), (14, -36), (34, -42)], color=color); b.line((34, -42), (34, -12), color=color)
    b.curve([(34, -12), (14, -6), (-4, -18), (-24, -12)], color=color)


def monitor(b, color=None):
    b.rrect(-42, -36, 42, 20, r=5, color=color); b.path([(-7, 21), (-9, 36)], color=color); b.path([(7, 21), (9, 36)], color=color); b.line((-22, 37), (22, 37), color=color)


def laptop(b, color=None):
    b.rrect(-30, -30, 30, 12, r=4, color=color); b.path([(-30, 13), (-44, 28), (44, 28), (30, 13)], color=color); b.line((-8, 22), (8, 22), color=color, width=3)


def phone(b, color=None):
    b.rrect(-19, -42, 19, 42, r=7, color=color); b.line((-6, -34), (6, -34), color=color, width=3); b.circle((0, 33), 3.5, color=color, width=3)


def chip(b, color=None):
    b.rect(-24, -24, 24, 24, color=color); b.rect(-11, -11, 11, 11, color=color)
    for k in (-14, 0, 14):
        b.line((k, -24), (k, -36), color=color, width=4); b.line((k, 24), (k, 36), color=color, width=4); b.line((-24, k), (-36, k), color=color, width=4); b.line((24, k), (36, k), color=color, width=4)


def book(b, color=None):
    b.curve([(0, -24), (-20, -32), (-42, -26)], color=color); b.line((-42, -26), (-42, 26), color=color); b.curve([(-42, 26), (-20, 20), (0, 28)], color=color)
    b.curve([(0, -24), (20, -32), (42, -26)], color=color); b.line((42, -26), (42, 26), color=color); b.curve([(42, 26), (20, 20), (0, 28)], color=color); b.line((0, -24), (0, 28), color=color)
    for y in (-12, 0, 12): b.line((-34, y - 4), (-9, y), color=color, width=3); b.line((9, y), (34, y - 4), color=color, width=3)


def magnifier(b, color=None):
    b.circle((-8, -8), 26, color=color); b.line((11, 11), (38, 38), color=color, width=9); b.arc((-8, -8), 17, 190, 260, color=color, width=3)


def rocket(b, color=None, flame=ORANGE):
    b.curve([(-13, 18), (-15, -10), (0, -46), (15, -10), (13, 18)], color=color); b.line((-13, 18), (13, 18), color=color); b.circle((0, -12), 6, color=color)
    b.path([(-14, 0), (-28, 24), (-13, 18)], color=color); b.path([(14, 0), (28, 24), (13, 18)], color=color); b.curve([(-8, 22), (-3, 34), (0, 46), (3, 34), (8, 22)], color=flame)


def trophy(b, color=ORANGE):
    b.line((-22, -36), (22, -36), color=color); b.curve([(22, -36), (20, -12), (0, 4), (-20, -12), (-22, -36)], color=color)
    b.arc((-23, -22), 10, 80, 280, color=color); b.arc((23, -22), 10, 260, 460, color=color); b.line((0, 4), (0, 22), color=color); b.rect(-16, 22, 16, 32, color=color)


def coin(b, color=ORANGE):
    b.circle((0, 0), 36, color=color); b.text("$", (-11, 20), 56, color=color)


def battery(b, color=None, charge=3, fill=HI_GREEN):
    b.rrect(-38, -20, 30, 20, r=5, color=color); b.path([(31, -8), (39, -8), (39, 8), (31, 8)], color=color)
    for i in range(charge): b.shade((-32 + i * 20, -14, -16 + i * 20, 14), fill, pad=0)


def brain(b, color=None):
    b.curve([(-36, 4), (-38, -14), (-24, -30), (-6, -36), (14, -34), (32, -22), (40, -4), (34, 14), (18, 24), (2, 22), (-14, 28), (-30, 20)], color=color, closed=True)
    for c in ([(-6, -36), (-2, -18), (-14, -6)], [(14, -34), (10, -14), (24, -2)], [(-38, -6), (-24, -8), (-14, 6)], [(40, 0), (24, 6), (16, 22)], [(-6, 4), (4, 0), (6, 12)]):
        b.curve(c, color=color, width=3)


def dice(b, color=None):
    b.rrect(-30, -30, 30, 30, r=8, color=color)
    for p in ((-14, -14), (14, -14), (0, 0), (-14, 14), (14, 14)): b.dot(p, 5, color=color)


def weight(b, color=None):
    b.arc((0, -14), 13, 180, 360, ry=17, color=color); b.path([(-20, -12), (20, -12), (32, 36), (-32, 36)], color=color, closed=True); b.text("kg", (-14, 24), 32, color=color)


def lock(b, color=None):
    b.arc((0, -6), 16, 180, 360, ry=24, color=color); b.rrect(-25, -6, 25, 36, r=6, color=color); b.dot((0, 12), 5, color=color); b.line((0, 14), (0, 24), color=color)


def envelope(b, color=None):
    b.rect(-40, -26, 40, 26, color=color); b.path([(-40, -26), (0, 6), (40, -26)], color=color)


def globe(b, color=BLUE):
    b.circle((0, 0), 38, color=color); b.ellipse((0, 0), 16, 38, color=color, width=3); b.line((-38, 0), (38, 0), color=color, width=3)
    b.arc((0, -50), 40, 55, 125, color=color, width=3); b.arc((0, 50), 40, 235, 305, color=color, width=3)


def face(b, mood="smile", r=38, color=None):
    """A round face: mood is smile, sad, flat, wow or dizzy."""
    b.circle((0, 0), r, color=color); _face(b, 0, 0, r / 12.0, mood, color)


def _face(b, x, y, k, mood, color=None):
    if mood == "dizzy":
        for sx in (-1, 1):
            b.line((x + sx * 4.4 * k - 2 * k, y - 4 * k), (x + sx * 4.4 * k + 2 * k, y), color=color, width=3); b.line((x + sx * 4.4 * k + 2 * k, y - 4 * k), (x + sx * 4.4 * k - 2 * k, y), color=color, width=3)
    else:
        b.dot((x - 4.2 * k, y - 2.2 * k), 1.5 * k, color=color); b.dot((x + 4.2 * k, y - 2.2 * k), 1.5 * k, color=color)
    if mood == "smile": b.arc((x, y + 1.5 * k), 5 * k, 25, 155, color=color, width=3.5)
    elif mood == "sad" or mood == "dizzy": b.arc((x, y + 8.5 * k), 5 * k, 215, 325, color=color, width=3.5)
    elif mood == "wow": b.circle((x, y + 5 * k), 2.2 * k, color=color, width=3.5)
    else: b.line((x - 4 * k, y + 5 * k), (x + 4 * k, y + 5 * k), color=color, width=3.5)


# ---- a person ----
_ARMS = {"down": ((-15, -3), (-17, 12)), "up": ((-18, -26), (-24, -44)), "out": ((-19, -17), (-36, -20)), "wave": ((-17, -24), (-27, -40)),
         "chin": ((-15, -6), (-7, -22)), "hip": ((-20, -4), (-9, 6)), "shrug": ((-17, -10), (-26, -21)), "fwd": ((-11, -3), (-3, 9))}
_POSES = {"stand": ("down", "down", ((-9, 30), (-11, 48)), ((9, 30), (11, 48))), "wave": ("down", "wave", ((-9, 30), (-11, 48)), ((9, 30), (11, 48))),
          "cheer": ("up", "up", ((-10, 30), (-14, 48)), ((10, 30), (14, 48))), "point": ("down", "out", ((-9, 30), (-11, 48)), ((9, 30), (11, 48))),
          "think": ("hip", "chin", ((-9, 30), (-11, 48)), ((9, 30), (11, 48))), "shrug": ("shrug", "shrug", ((-9, 30), (-11, 48)), ((9, 30), (11, 48))),
          "walk": ("fwd", "down", ((-9, 29), (-20, 45)), ((11, 28), (17, 47))), "run": ("fwd", "out", ((-14, 24), (-28, 34)), ((14, 26), (12, 47)))}


def person(b, pose="stand", mood="smile", color=None, shirt=None, hair=None):
    """A stick-plus person, feet at about y = 48. pose: stand, wave, cheer, point, think, shrug, walk, run. mood: smile, sad, flat, wow, dizzy.
    shirt: a highlighter colour to fill the body with. hair: "short", "long" or "spiky"."""
    la, ra, ll, rl = _POSES[pose]
    b.circle((0, -35), 12, color=color); _face(b, 0, -35, 1.0, mood, color)
    if hair == "short": b.arc((0, -36), 13, 190, 350, color=color, width=7)
    elif hair == "long": b.curve([(-13, -22), (-15, -40), (0, -50), (15, -40), (13, -22)], color=color, width=6)
    elif hair == "spiky": b.path([(-11, -42), (-8, -52), (-4, -46), (0, -54), (4, -46), (8, -52), (11, -42)], color=color, width=4)
    b.path([(-8, -21), (8, -21), (6, 10), (-6, 10)], color=color, closed=True)
    if shirt: b.shade((-7, -20, 7, 9), shirt, width=9, pad=0)
    for side, arm in ((-1, la), (1, ra)):
        e, h = _ARMS[arm]; b.curve([(side * 8, -19), (-side * e[0], e[1]), (-side * h[0], h[1])], color=color)
    for hip, (k, f) in ((-4, ll), (4, rl)):
        b.curve([(hip, 10), k, f], color=color); b.line(f, (f[0] + 7, f[1] + 1), color=color)


# ---- a robot on two legs ----
_RLEGS = {"stand": ((0, 0), (0, 0)), "shuffle": ((9, 6), (-7, 8)), "walk": ((26, 14), (-20, 30)), "stride": ((34, 10), (-26, 30)),
          "wobble": ((26, 30), (-20, 4)), "fall": ((30, 50), (-8, 20)), "stairs": ((58, 72), (-6, 8))}
_RARMS = {"down": ((5, 15), (4, 28)), "up": ((10, -11), (8, -27)), "out": ((15, 3), (28, -2)), "fwd": ((11, 12), (22, 18)), "back": ((-2, 14), (-12, 22))}


def robot(b, pose="stand", arms=None, eyes="dots", lean=0.0, color=None, accent=BLUE, joints=True):
    """A walking robot, feet at about y = 46, facing right (flip=True in put() faces it left).
    pose (the legs): stand, shuffle, walk, stride, wobble, fall, stairs. arms: (left, right) from down, up, out, fwd, back.
    eyes: dots, happy, x, wide. lean: degrees it tips forward about its feet."""
    arms = arms or {"walk": ("back", "fwd"), "stride": ("back", "fwd"), "wobble": ("up", "out"), "fall": ("up", "up"), "stairs": ("back", "fwd")}.get(pose, ("down", "down"))
    with b.at((0, 46), rot=lean):
        with b.at((0, -46)):
            b.rrect(-14, -50, 14, -30, r=5, color=color); b.line((0, -50), (0, -58), color=color, width=4); b.dot((0, -60), 4, color=accent)
            for sx in (-1, 1):
                x = sx * 6 + 1
                if eyes == "x": b.line((x - 3, -44), (x + 3, -38), color=color, width=3); b.line((x + 3, -44), (x - 3, -38), color=color, width=3)
                elif eyes == "happy": b.arc((x, -39), 3.5, 190, 350, color=color, width=3.5)
                elif eyes == "wide": b.circle((x, -41), 3.6, color=color, width=3)
                else: b.dot((x, -41), 3.4, color=color)
            b.arc((1, -37), 5, 30, 150, color=color, width=3) if eyes != "x" else b.zigzag((-5, -34), (7, -34), amp=1.5, n=3, color=color, width=3)
            b.line((0, -30), (0, -26), color=color)
            b.rrect(-17, -26, 17, 6, r=5, color=color); b.circle((0, -11), 6, color=accent)
            for sx, arm in ((-1, arms[0]), (1, arms[1])):
                e, h = _RARMS[arm]; s = (sx * 17, -19); e = (s[0] + (e[0] if sx > 0 else e[0] - 10), s[1] + e[1]); h = (s[0] + (h[0] if sx > 0 else h[0] - 8), s[1] + h[1])
                b.path([s, e, h], color=color); b.arc(h, 4, 300 if sx > 0 else 240, 300 + 250 if sx > 0 else 240 + 250, color=color, width=3.5)
            for hipx, (thigh, bend) in ((-8, _RLEGS[pose][1]), (8, _RLEGS[pose][0])):               # the far leg first, then the near one
                a = math.radians(thigh); k = (hipx + 19 * math.sin(a), 6 + 19 * math.cos(a)); a2 = math.radians(thigh - bend); f = (k[0] + 19 * math.sin(a2), k[1] + 19 * math.cos(a2))
                b.path([(hipx, 6), k, f], color=color)
                if joints: b.circle(k, 3.6, color=accent, width=3.5)
                b.path([(f[0] - 5, f[1]), (f[0] + 11, f[1]), (f[0] + 11, f[1] - 4)], color=color)


ICONS = [("bulb", bulb), ("star", star), ("heart", heart), ("check", check), ("cross_mark", cross_mark), ("question", question), ("exclaim", exclaim),
         ("warning", warning), ("lightning", lightning), ("target", target), ("cycle", cycle), ("gear", gear), ("clock", clock), ("cloud", cloud), ("sun", sun),
         ("tree", tree), ("grass", grass), ("mountain", mountain), ("house", house), ("stairs", stairs), ("flag", flag), ("monitor", monitor),
         ("laptop", laptop), ("phone", phone), ("chip", chip), ("book", book), ("magnifier", magnifier), ("rocket", rocket), ("trophy", trophy),
         ("coin", coin), ("battery", battery), ("brain", brain), ("dice", dice), ("weight", weight), ("lock", lock), ("envelope", envelope), ("globe", globe),
         ("face", face), ("person", person), ("robot", robot)]
