"""The people of this film, each defined once so they stay the same in every shot. Everyone is invented: no real person is drawn.
Sam, the child whose immune system the film follows, is seen as a newborn and a baby (swaddle(), baby(): drawn here, in a green
sleepsuit), as a toddler and at school age (chibi). The parents and the children's doctor are seen as chibi and as busts.
The immune cells (the Scout, the Keeper of memory, antibodies, germs) are in kit.py. sheet() is the character sheet."""
import math
from da2 import *
from kit import scout, keeper, germ, antibody_sp, plate, SM, GOLD, OWN

SKIN = "#d9a878"; HAIRC = "#3a2618"; SUIT = "#8fd0a0"; BLANKET = "#f3e6c8"

SAM = person("Sam, 5", age="child", skin=SKIN, hair=HAIRC, style="curly", outfit="shirt", top="#e8b23a", bottom="#3d6a9c", shoes="#8a2c2c")
TODDLER = aged(SAM, name="Sam, 2", top="#8fd0a0", bottom="#5a6a8a")
MOTHER = person("Sam's mother", skin=SKIN, hair="#2a1d14", style="bun", outfit="dress", top="#b8604a", accent="#f3e6c8", jaw="round")
FATHER = person("Sam's father", skin="#c99468", hair="#1e1612", style="short", outfit="shirt", top="#4a7a6a", bottom="#2b2a33", beard="full", jaw="square")
DOCTOR = person("The children's doctor", skin="#8a5a3c", hair="#1c1512", style="bun", outfit="coat", top="#f3efe6", bottom="#3a4a66", shirt="#9fc6d8", accent="#58c4b6", glasses=True, jaw="round")
FRIEND = person("A friend", age="child", skin="#f1c9a0", hair="#8a4a22", style="pigtails", outfit="dress", top="#d8674a", bottom="#4a3a2a")

# ------------------------------------------------------------------ the baby
# poses: points in units (the baby is about 100 long), facing right, the floor at y=0 and up negative
POSES = {
    "lie": dict(hip=(-20, -13), neck=(12, -14), head=(32, -19), armF=[(8, -16), (16, -30), (14, -42)], armB=[(8, -16), (22, -28), (26, -38)], legF=[(-20, -13), (-32, -34), (-44, -26)], legB=[(-20, -13), (-36, -28), (-48, -34)]),
    "tummy": dict(hip=(-22, -11), neck=(10, -22), head=(27, -40), armF=[(8, -20), (16, -6), (32, -4)], armB=[(8, -20), (20, -8), (36, -5)], legF=[(-22, -11), (-40, -8), (-56, -7)], legB=[(-22, -11), (-40, -12), (-54, -16)]),
    "sit": dict(hip=(0, -12), neck=(2, -42), head=(4, -63), armF=[(3, -38), (12, -28), (18, -18)], armB=[(3, -38), (-6, -28), (-8, -16)], legF=[(0, -10), (20, -8), (34, -7)], legB=[(0, -10), (16, -12), (28, -14)]),
    "crawl": dict(hip=(-18, -30), neck=(14, -33), head=(31, -46), armF=[(12, -30), (14, -16), (16, -3)], armB=[(12, -30), (20, -16), (24, -3)], legF=[(-18, -28), (-14, -5), (-36, -5)], legB=[(-18, -28), (-8, -5), (-30, -5)]),
    "stand": dict(hip=(0, -34), neck=(1, -62), head=(2, -83), armF=[(2, -58), (14, -60), (24, -66)], armB=[(2, -58), (12, -56), (22, -60)], legF=[(1, -32), (3, -16), (5, -3)], legB=[(-1, -32), (-4, -16), (-6, -3)]),
    "walk": dict(hip=(0, -34), neck=(2, -62), head=(4, -83), armF=[(2, -58), (16, -56), (26, -62)], armB=[(2, -58), (-12, -54), (-22, -58)], legF=[(1, -32), (6, -16), (10, -3)], legB=[(-1, -32), (-5, -16), (-9, -3)]),
    "curl": dict(hip=(-12, -26), neck=(6, -56), head=(22, -62), armF=[(8, -50), (20, -42), (24, -52)], armB=[(8, -50), (18, -40), (20, -48)], legF=[(-10, -24), (16, -30), (6, -10)], legB=[(-10, -24), (12, -34), (0, -12)]),
}


def blend_pose(a, b, k):
    k = clamp(k); A, B = POSES[a] if isinstance(a, str) else a, POSES[b] if isinstance(b, str) else b; out = {}
    for key in A:
        if isinstance(A[key], list): out[key] = [(p[0] + (q[0] - p[0]) * k, p[1] + (q[1] - p[1]) * k) for p, q in zip(A[key], B[key])]
        else: out[key] = (A[key][0] + (B[key][0] - A[key][0]) * k, A[key][1] + (B[key][1] - A[key][1]) * k)
    return out


def baby(img, x, y, s=300, pose="sit", T=0.0, face=1, expr="smile", suit=SUIT, skin=SKIN, hair=HAIRC, wiggle=1.0, eyes=True, fuzz=0.0, plain=None, sil=None):
    """Maya as a baby, about s px long, the floor at y. pose: a name in POSES or a pose dict (blend_pose). expr: smile, neutral, cry, sleep.
    fuzz: a coat of fine hair drawn along the body (0 to 1). plain: one colour for the whole figure (a diagram, before birth)."""
    u = s / 100.0; q = dict(POSES[pose]) if isinstance(pose, str) else dict(pose); ow = max(2.5, s / 70)
    if plain: suit = skin = plain
    w1 = math.sin(T * 3.1) * 3 * wiggle; w2 = math.cos(T * 2.3) * 3 * wiggle
    if pose == "lie": q["armF"] = q["armF"][:2] + [(q["armF"][2][0] + w1, q["armF"][2][1] + w2)]; q["legF"] = q["legF"][:2] + [(q["legF"][2][0] + w2, q["legF"][2][1] - w1)]; q["legB"] = q["legB"][:2] + [(q["legB"][2][0] - w1, q["legB"][2][1] + w2)]
    if pose == "crawl":
        sw = math.sin(T * 6) * 7 * wiggle
        q["armF"] = [q["armF"][0], (14 + sw * .5, -16), (16 + sw, -3)]; q["armB"] = [q["armB"][0], (20 - sw * .5, -16), (24 - sw, -3)]
        q["legF"] = [q["legF"][0], (-14 - sw, -5), (-36 - sw, -5)]; q["legB"] = [q["legB"][0], (-8 + sw, -5), (-30 + sw, -5)]
    if pose == "walk":
        sw = math.sin(T * 7) * 6 * wiggle; q["legF"] = [q["legF"][0], (4 + sw * .6, -16), (5 + sw, -3 - max(0, sw) * .3)]; q["legB"] = [q["legB"][0], (-3 - sw * .6, -16), (-4 - sw, -3 - max(0, -sw) * .3)]
        q["armF"] = [q["armF"][0], (16, -56 + w1), (26, -62 + w1 * 1.5)]; q["armB"] = [q["armB"][0], (-12, -54 - w1), (-22, -58 - w1 * 1.5)]
    P = lambda a: (x + face * a[0] * u, y + a[1] * u)
    p = Pen((x - 80 * u, y - 112 * u, x + 80 * u, y + 6 * u))
    sk2 = shade(skin, .8); su2 = shade(suit, .78)
    p.limb([P(a) for a in q["legB"]], su2, 12 * u, ow); p.limb([P(a) for a in q["armB"]], su2, 9 * u, ow)
    fx, fy = P(q["legB"][2]); p.ell((fx - 6.5 * u, fy - 6 * u, fx + 6.5 * u, fy + 6 * u), sk2, ow)
    hx, hy = P(q["armB"][2]); p.ell((hx - 5 * u, hy - 5 * u, hx + 5 * u, hy + 5 * u), sk2, ow * .8)
    p.limb([P(q["hip"]), P(q["neck"])], suit, 30 * u, ow)                                                  # the sleepsuit
    p.limb([P(a) for a in q["legF"]], suit, 12 * u, ow); fx, fy = P(q["legF"][2]); p.ell((fx - 6.5 * u, fy - 6 * u, fx + 6.5 * u, fy + 6 * u), skin, ow)
    cx, cy = P(q["head"]); r = 21 * u                                                                    # the head
    if not plain:
        p.ell((cx - face * r * .98 - 4 * u, cy - 2 * u, cx - face * r * .98 + 4 * u, cy + 8 * u), skin, ow * .8)
    p.ell((cx - r, cy - r, cx + r, cy + r), skin, 0); p.chord((cx - r, cy - r, cx + r, cy + r), 118, 242, sk2) if face > 0 else p.chord((cx - r, cy - r, cx + r, cy + r), -62, 62, sk2)
    p.ell((cx - r * .93 + face * r * .14, cy - r * .95, cx + r * .93 + face * r * .14, cy + r * .95), skin, 0); p.ell((cx - r, cy - r, cx + r, cy + r), None, ow)
    if not plain:
        p.blob([(cx - 7 * u, cy - r * .96), (cx - 2 * u, cy - r * 1.22), (cx + 3 * u, cy - r * 1.02), (cx + 7 * u, cy - r * 1.16), (cx + 8 * u, cy - r * .9), (cx, cy - r * .78)], hair, ow * .8)   # a tuft
    ex0 = cx + face * 6 * u; ey = cy + 3 * u
    if eyes:
        for sgn in (-1, 1):
            ex = ex0 + sgn * 8 * u
            if expr in ("sleep", "cry") or (((T + .7) % 3.7) < .08): p.line([(ex - 3.4 * u, ey + (0 if expr != "cry" else -1) * u), (ex + 3.4 * u, ey + u)], OUT, ow * .8)
            else: p.ell((ex - 3.1 * u, ey - 4 * u, ex + 3.1 * u, ey + 4 * u), OUT, 0); p.ell((ex - 2.1 * u, ey - 3.1 * u, ex + .2 * u, ey - .8 * u), (255, 255, 255), 0)
            if not plain: p.ell((ex - 3.4 * u + sgn * 2.4 * u, ey + 5.5 * u, ex + 3.4 * u + sgn * 2.4 * u, ey + 9 * u), mix(skin, "#e8806a", .45), 0)
        mx, my = ex0, cy + 12 * u
        if expr == "cry": p.ell((mx - 4.4 * u, my - 3.4 * u, mx + 4.4 * u, my + 4.6 * u), (92, 30, 30), ow * .7)
        elif expr == "smile": p.chord((mx - 5 * u, my - 5.5 * u, mx + 5 * u, my + 3.2 * u), 0, 180, (92, 30, 30), 0); p.arc((mx - 5 * u, my - 5.5 * u, mx + 5 * u, my + 3.2 * u), 0, 180, OUT, ow * .8); p.line([(mx - 4.8 * u, my - 1.1 * u), (mx + 4.8 * u, my - 1.1 * u)], OUT, ow * .8)
        elif expr == "o": p.ell((mx - 2.6 * u, my - 2.4 * u, mx + 2.6 * u, my + 2.8 * u), (92, 30, 30), ow * .7)
        else: p.arc((mx - 3.6 * u, my - 4 * u, mx + 3.6 * u, my + 1.4 * u), 25, 155, OUT, ow * .8)
    p.limb([P(a) for a in q["armF"]], suit, 9 * u, ow); hx, hy = P(q["armF"][2]); p.ell((hx - 5 * u, hy - 5 * u, hx + 5 * u, hy + 5 * u), skin, ow * .8)
    if fuzz > 0:                                                                                         # lanugo: short fine strokes around the body
        pts = [P(q["head"]), P(q["neck"]), P(q["hip"])] + [P(a) for a in q["legF"][1:]] + [P(a) for a in q["armF"][1:]]; c = mix(skin, "#fff4e0", .75)
        for i in range(int(150 * fuzz)):
            a, b = pts[i % len(pts)], pts[(i + 1) % len(pts)] if i % 7 < 3 else pts[i % len(pts)]
            f = rnd("fz", i); bx, by = a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f; ang = rnd("fa", i) * 6.283; rr = (15 + rnd("fr", i) * 8) * u * (1.4 if i % len(pts) == 0 else 1)
            x0, y0 = bx + math.cos(ang) * rr, by + math.sin(ang) * rr; p.line([(x0, y0), (x0 + math.cos(ang + .5) * 5 * u, y0 + math.sin(ang + .5) * 5 * u)], c, max(1.2, ow * .35))
    p.onto(img, sil, 1)
    return dict(head=(cx, cy), hand=(hx, hy), r=r)


def swaddle(img, x, y, s=300, T=0.0, expr="sleep", rot=0, breath=0.0):
    """A newborn wrapped in a blanket, lying along x, about s px long, head to the right; (x, y) is the middle."""
    u = s / 100.0; ow = max(3, s / 75); p = Pen((x - 70 * u, y - 50 * u, x + 70 * u, y + 50 * u)); b = 1 + .03 * math.sin(T * 2.2) + .05 * breath
    p.blob([(x - 52 * u, y + 2 * u), (x - 30 * u, y - 20 * u * b), (x + 6 * u, y - 24 * u * b), (x + 24 * u, y - 14 * u), (x + 24 * u, y + 14 * u), (x + 6 * u, y + 24 * u * b), (x - 30 * u, y + 20 * u * b)], BLANKET, ow)
    p.line([(x + 20 * u, y - 15 * u), (x - 8 * u, y + 4 * u), (x + 16 * u, y + 17 * u)], shade(BLANKET, .7), ow * .7); p.line([(x - 8 * u, y + 4 * u), (x - 40 * u, y + 6 * u)], shade(BLANKET, .7), ow * .7)
    cx, cy, r = x + 36 * u, y, 20 * u
    p.ell((cx - r, cy - r, cx + r, cy + r), SKIN, 0); p.chord((cx - r, cy - r, cx + r, cy + r), 20, 160, shade(SKIN, .8)); p.ell((cx - r * .95, cy - r * 1.02, cx + r * .95, cy + r * .82), SKIN, 0); p.ell((cx - r, cy - r, cx + r, cy + r), None, ow)
    p.chord((cx - r * 1.04, cy - r * 1.04, cx + r * 1.04, cy + r * 1.04), -70, 70, "#9fc6d8", ow)                # a small cap
    for sgn in (-1, 1):
        ey = cy + sgn * 8 * u; ex = cx - 2 * u
        if expr == "open": p.ell((ex - 4 * u, ey - 3.1 * u, ex + 4 * u, ey + 3.1 * u), OUT, 0); p.ell((ex + .6 * u, ey - 2.2 * u, ex + 3 * u, ey + .2 * u), (255, 255, 255), 0)
        else: p.line([(ex, ey - 3.4 * u), (ex + 1.2 * u, ey + 3.4 * u)], OUT, ow * .8)
        p.ell((ex - 9 * u, ey - 3.4 * u + sgn * 2 * u, ex - 5 * u, ey + 3.4 * u + sgn * 2 * u), mix(SKIN, "#e8806a", .45), 0)
    mx, my = cx - 12 * u, cy
    if expr == "cry": p.ell((mx - 4 * u, my - 4.6 * u, mx + 4 * u, my + 4.6 * u), (92, 30, 30), ow * .7)
    else: p.arc((mx - 4 * u, my - 3.6 * u, mx + 2 * u, my + 3.6 * u), 100, 260, OUT, ow * .8)
    if rot: p.rotate(rot, x, y)
    p.onto(img)


def sheet():
    def ex(pose, expr="smile"):
        def f(img, cx, cy): baby(img, cx, cy + 110, 230, pose, T=1.0, expr=expr)
        return f
    def sw(img, cx, cy): swaddle(img, cx - 10, cy + 40, 240, T=1.0)
    def sc(img, cx, cy): scout(img, cx, cy + 20, 80, 1.0)
    def kp(img, cx, cy): keeper(img, cx, cy + 20, 80, 1.0)
    def gm(img, cx, cy):
        for i, dx in enumerate((-110, 0, 110)): germ(img, cx + dx, cy + 30, 38, 1.0, kind=i, color=("#b48ad8", "#8fc46a", "#e89a8a")[i], seed=i)
    def ab(img, cx, cy): put(img, antibody_sp(GOLD, 1.6), cx - 70, cy + 20); put(img, antibody_sp(OWN, 1.6), cx + 70, cy + 20)
    return cast_sheet("Tiny Defenders: the cast", [TODDLER, SAM, MOTHER, FATHER, DOCTOR, FRIEND],
                      extras=[("NEWBORN SAM", sw), ("BABY SAM", ex("sit")), ("THE SCOUT", sc), ("THE KEEPER", kp), ("GERMS", gm), ("ANTIBODIES", ab)])
