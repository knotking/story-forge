"""Puppets and scenery for the shadow theatre: jointed people with poses and a walk, animals, trees, huts, pots, land.

Every function here cuts with a y-up pen (see shadow.Pen): the thing stands at the pen's (0, 0), usually its feet, facing right
(+x), with y going up. Put it on the stage with `with st.pen(x, y, s, rot, flip) as p: person(p, ...)` or, inside a scenery
layer, `tree(L.at(x, y, s), "acacia")`. Sizes are screen pixels at s = 1: a grown person is about 380 tall.

    person(p, pose, look, talk)      a jointed person; returns where its joints are, so a prop can be put in a hand
    walk(dist), POSES, mix(a, b, k)  poses: a walk cycle from the distance walked, named poses, and a blend between two
    beast, bird, tortoise, fish      animals (beast kinds: antelope, goat, dog)
    donkey, ox, sheep, camel         more animals, each its own function (camel returns where a rider sits)
    angel, star                      a winged figure and a many-pointed star, both meant to be cut in pale paper over a glow
    tree, hut, pot, lantern, logs, rock, cloud, reeds, grass, ground, hills, mountains
"""
import math, random
from shadow import lerp, clamp


def ang(a, L=1.0):
    """A step of length L at `a` degrees from straight down, positive swinging forward (toward +x): 0 hangs, 90 points ahead, 180 up."""
    r = math.radians(a); return (math.sin(r) * L, -math.cos(r) * L)


def add(a, b, k=1.0): return (a[0] + b[0] * k, a[1] + b[1] * k)


# ---------- people ----------
# A pose: lean (body tilt, forward +), head (nod up +), each arm (shoulder, elbow) and each leg (hip, knee) in degrees, bob (lift).
# Shoulder and hip angles are from hanging straight down, forward +. The elbow bends the forearm further forward/up, the knee
# bends the shin back. F is the limb on the audience's side, B the one behind.
STAND = dict(lean=2, head=0, armF=(8, 14), armB=(-12, 10), legF=(5, 0), legB=(-5, 0), bob=0)
POSES = {
    "stand": {},
    "point": dict(lean=5, armF=(84, 6), armB=(-14, 12)),
    "cheer": dict(lean=-4, head=14, armF=(152, 18), armB=(128, 26)),
    "carry": dict(lean=-3, armF=(34, 74), armB=(22, 82)),                   # both hands in front, holding something
    "bow": dict(lean=38, head=-12, armF=(24, 12), armB=(10, 14)),
    "sit": dict(lean=4, armF=(30, 40), armB=(20, 44), legF=(84, 84), legB=(74, 80)),
    "kneel": dict(lean=10, armF=(40, 30), armB=(20, 30), legF=(86, 96), legB=(4, 104)),
    "think": dict(lean=3, head=-8, armF=(36, 128), armB=(-6, 16)),             # hand to the chin
    "reach": dict(lean=-6, head=20, armF=(168, 4), armB=(-20, 10)),            # one hand up high
    "fear": dict(lean=-12, head=10, armF=(116, 62), armB=(100, 74), legF=(-2, 0), legB=(-12, 6)),
    "give": dict(lean=12, armF=(66, 18), armB=(54, 26)),
    "laugh": dict(lean=-12, head=18, armF=(24, 116), armB=(18, 108)),
    "sad": dict(lean=14, head=-22, armF=(4, 8), armB=(-4, 8)),
    "look_up": dict(lean=-5, head=28, armF=(10, 14), armB=(-10, 10)),
    "shade": dict(lean=-4, head=20, armF=(118, 96), armB=(-12, 10)),           # hand shading the eyes, looking up or far
}
LOOK = dict(h=380, build=1.0, head=1.0, hair="short", dress="robe", pattern="diamonds", beard=False, belly=0.0, rivets=True)


def pose(q):
    """A whole pose from a name or a part of one."""
    out = dict(STAND); out.update(POSES[q] if isinstance(q, str) else q); return out


def mix(a, b, k):
    """The pose k of the way (0..1) from pose a to pose b: how a puppet moves from one stance to another."""
    a, b = pose(a), pose(b); out = {}
    for key in a: out[key] = tuple(lerp(x, y, k) for x, y in zip(a[key], b[key])) if isinstance(a[key], tuple) else lerp(a[key], b[key], k)
    return out


def walk(dist, h=380, stride=26, swing=24, base=None):
    """The walking pose after `dist` pixels of walking (so feet do not slide): pass the same distance the puppet has moved,
    divided by its scale. base: another pose to walk in (arms carrying something, say); its arms are kept."""
    ph = dist * math.pi / (0.40 * h); s, c = math.sin(ph), math.cos(ph)
    q = dict(lean=6, head=0, legF=(stride * s, 34 * max(0, c)), legB=(-stride * s, 34 * max(0, -c)), armF=(-swing * s, 14), armB=(swing * s, 12), bob=0)
    if base is not None: b = pose(base); q.update(armF=b["armF"], armB=b["armB"], head=b["head"], lean=b["lean"] + 3)
    return q


def person(p, q="stand", look=None, talk=0.0, blink=False, rods=False):
    """A jointed person standing at the pen's origin, facing right. q: a pose (a name, or a dict from walk()/mix()).
    look: h (height: 380 a grown-up, 250 a child), build (1 = average), head (size: 1.25 for a child), hair (short, afro, bun,
    wrap, cap, crown, cone, braids, bald), dress (robe, wrap, tunic, none), pattern (diamonds, dots, zigzag, None: the cut-outs
    in the cloth), beard, belly. talk 0..1 opens the mouth; blink closes the eye; rods draws the puppeteer's sticks.
    Returns the joints in the pen's coordinates: hip, shoulder, handF, handB, head, top, footF, footB."""
    q = pose(q); lk = dict(LOOK); lk.update(look or {}); u = lk["h"] / 100.0; b = lk["build"]
    TH, SH, UA, FA, TO = 24 * u, 23 * u, 15.5 * u, 14.5 * u, 29 * u

    def leg(a): k = ang(a[0], TH); return k, add(k, ang(a[0] - a[1], SH))
    kF, fF = leg(q["legF"]); kB, fB = leg(q["legB"]); hy = -min(fF[1], fB[1]) + 3 * u + q["bob"] * u; hip = (0.0, hy)
    kF, fF, kB, fB = add(hip, kF), add(hip, fF), add(hip, kB), add(hip, fB)
    le = math.radians(q["lean"]); up = (math.sin(le), math.cos(le)); fw = (math.cos(le), -math.sin(le))
    sh = add(hip, up, TO * .92); neck = add(hip, up, TO)
    def arm(a): e = add(sh, ang(a[0], UA)); return e, add(e, ang(a[0] + a[1], FA)), a[0] + a[1]
    eF, hF, dF = arm(q["armF"]); eB, hB, dB = arm(q["armB"])
    hrot = -q["lean"] * .5 + q["head"]; hs = lk["head"] * u; hr = math.radians(hrot)
    headc = (neck[0] + (.5 * math.cos(hr) - 11 * math.sin(hr)) * hs, neck[1] + (.5 * math.sin(hr) + 11 * math.cos(hr)) * hs)
    robe = lk["dress"] == "robe"

    if rods:
        for j, dx in ((hF, 26), (hB, -14), (add(hip, up, TO * .5), -4)): p.line([j, (j[0] + dx * u * .2, -60 * u)], .55 * u, 150)

    def limb2(a, k, e, r0, r1, r2):
        p.limb(a, k, r0, r1); p.limb(k, e, r1, r2)

    def foot(a):
        p.poly([(a[0] - 3 * u, a[1] - 3 * u), (a[0] - 2.8 * u, a[1] + 1.4 * u), (a[0] + 2.2 * u, a[1] + 1.8 * u), (a[0] + 8.4 * u, a[1] - 1.5 * u), (a[0] + 9 * u, a[1] - 3 * u)])

    def hand(h, d, r=2.3):
        p.disc(h[0], h[1], r * u); p.limb(h, add(h, ang(d, 3.4 * u)), r * .85 * u, 1.1 * u); p.limb(h, add(h, ang(d + 62, 2.6 * u)), .9 * u, .6 * u)

    # behind: the far arm and leg
    limb2(sh, eB, hB, 2.7 * u * b, 2.2 * u, 1.7 * u); hand(hB, dB, 2.0)
    limb2(hip, kB, fB, 4.6 * u * b, 3.3 * u, 2.1 * u); foot(fB)
    if robe: limb2(hip, kF, fF, 4.8 * u * b, 3.5 * u, 2.2 * u); foot(fF)
    # the body
    prof = ((0, 5.4), (.45, 4.7), (.8, 6.2), (.95, 5.4), (1.0, 3.0))
    front = [add(add(hip, up, TO * k), fw, (w * b + lk["belly"] * 7 * math.sin(math.pi * min(1, k / .8))) * u) for k, w in prof]
    back = [add(add(hip, up, TO * k), fw, -w * b * u) for k, w in prof]
    p.poly(front + back[::-1]); p.disc(hip[0], hip[1], 5.4 * u * b)
    waist = add(hip, up, TO * .36); hem_y = None
    if lk["dress"] in ("robe", "tunic", "wrap"):
        hem_y = {"robe": 11 * u, "tunic": hy - 15 * u, "wrap": hy - 23 * u}[lk["dress"]]; fl = {"robe": 11.5, "tunic": 8, "wrap": 9}[lk["dress"]] * u * (.8 + .2 * b)
        sway = (fF[0] - fB[0]) * .12; top = waist if lk["dress"] == "wrap" else add(hip, up, TO * .8); tw = (4.9 if lk["dress"] == "wrap" else 6.2) * b * u
        hem = [(hip[0] - fl + min(0, sway), hem_y), (hip[0] + fl + max(0, sway), hem_y)]
        p.poly([add(top, fw, -tw), add(top, fw, tw + lk["belly"] * 5 * u), (hip[0] + 6 * u * b + lk["belly"] * 3 * u, hy), hem[1], hem[0], (hip[0] - 6 * u * b, hy)])
        n = int((hem[1][0] - hem[0][0] - 4 * u) // (3.8 * u)); pat = lk["pattern"]
        for i in range(n):                                                   # the cut-out border along the hem
            x = hem[0][0] + 3.6 * u + i * 3.8 * u; y = hem_y + 3.4 * u
            if pat == "diamonds": p.diamond(x, y, 1.1 * u, 1.7 * u)
            elif pat == "dots": p.disc(x, y, .95 * u, 0)
            elif pat == "zigzag": p.poly([(x - 1.6 * u, y - 1.4 * u), (x, y + 1.6 * u), (x + 1.6 * u, y - 1.4 * u), (x, y - .2 * u)], 0)
        if pat and hem_y + 8 * u < hy - 4 * u: p.line([(hem[0][0] + 2.4 * u, hem_y + 6.4 * u), (hem[1][0] - 2.4 * u, hem_y + 6.4 * u)], .7 * u, 0)
        if pat and lk["dress"] != "wrap":                                    # a sash, and a few beads at the neck
            p.line([add(waist, fw, -4.6 * b * u), add(waist, fw, (4.6 * b + lk["belly"] * 5) * u)], .8 * u, 0)
            for k in (.62, .70, .78): c = add(add(hip, up, TO * k), fw, (2.4 + (k - .62) * 9) * b * u); p.disc(c[0], c[1], .75 * u, 0)
    if not robe: limb2(hip, kF, fF, 4.8 * u * b, 3.5 * u, 2.2 * u); foot(fF)
    if lk["rivets"] and not robe and (hem_y is None or kF[1] < hem_y - 2 * u): p.disc(kF[0], kF[1], .8 * u, 0)

    # the head, in its own pen so it can nod
    h = p.at(neck[0], neck[1], hs, hrot); o = talk * 1.9
    h.limb((0, -3), (.5, 5), 3.0, 2.7)
    h.poly([(-4, 17.5), (2, 19), (6.6, 16), (8.1, 12.8), (7.9, 11.6), (10.7, 9.2), (8.5, 8.3), (9.0, 7.3), (7.2, 6.8), (8.6, 6.3 - o), (7.5, 3.4 - o), (3.4, 2.5 - o), (-2, 5), (-6, 10)])
    h.disc(.3, 11.3, 7.7)
    if not blink: h.oval(5.1, 12.2, 1.75, .85, 14, 0)
    hair = lk["hair"]
    if hair == "short": h.oval(-1.2, 13.2, 8.3, 7.6, 20)
    elif hair == "afro": h.disc(-1.4, 14.6, 10.6)
    elif hair == "bun": h.oval(-1.2, 13.2, 8.3, 7.6, 20); h.disc(-7.5, 18.5, 4.2)
    elif hair == "wrap":
        h.oval(-2.4, 17.2, 9.6, 6.6, 24); h.disc(-9.6, 21.5, 3.4); h.poly([(-10, 22), (-15, 26), (-12, 20)])
        for k in (0, 1): h.line([(-7 + k * 4.6, 13.2 + k * 1.2), (1 + k * 4.2, 21.6 - k * 1.4)], .7, 0)
    elif hair == "cap":
        h.poly([(-7.6, 14), (-6.4, 21.4), (5.4, 22), (7.4, 15.8)])
        for k in range(5): h.diamond(-4.4 + k * 2.3, 18.3 + k * .25, .7, 1.2)
    elif hair == "crown":
        h.poly([(-7.6, 14), (-9, 24), (-5, 20), (-2.4, 25.5), (.4, 20.6), (3.6, 25.5), (5.2, 20.6), (8.6, 23.6), (7.4, 15.8)]); h.diamond(.4, 17.8, 1.2, 1.6)
    elif hair == "cone": h.poly([(-15, 15.4), (-1, 25), (14.5, 16.6), (0, 18.2)])
    elif hair == "braids":
        h.oval(-1.2, 13.2, 8.3, 7.6, 20)
        for k in range(3): bx, by = -7.5 - k * .6, 9 - k * 4.4; h.limb((-6, 14), (bx, by), 1.3, 1.0); h.disc(bx, by - 1.4, 1.5)
    if lk["beard"]: h.poly([(8.2, 5.6 - o), (9.6, 1 - o), (6, -5.5 - o), (1.6, 2.6 - o)])
    h.ring(-2.2, 8.6, 1.5, .55, 0) if hair in ("wrap", "bun", "braids") else None      # an earring

    # in front: the near arm
    limb2(sh, eF, hF, 2.9 * u * b, 2.3 * u, 1.8 * u); hand(hF, dF)
    if lk["rivets"]: p.disc(sh[0], sh[1], .85 * u, 0); p.disc(eF[0], eF[1], .7 * u, 0)
    return dict(hip=hip, shoulder=sh, handF=hF, handB=hB, head=headc, top=(headc[0], headc[1] + 9 * hs), footF=fF, footB=fB, neck=neck)


# ---------- animals ----------
BEASTS = {"antelope": dict(L=150, leg=52, body=27, neck=78, head=15, horns=True, tail=40),
          "goat": dict(L=110, leg=30, body=25, neck=40, head=13, horns=True, tail=14),
          "dog": dict(L=118, leg=36, body=20, neck=34, head=14, horns=False, tail=58)}


def beast(p, kind="antelope", dist=0.0, graze=0.0, still=False):
    """A four-legged animal standing at the origin, facing right. dist: pixels walked (drives the legs); graze 0..1 lowers the head."""
    K = BEASTS[kind]; L, U, bd = K["L"], K["leg"], K["body"]; ph = 0 if still else dist * math.pi / (U * 1.3); feet = []
    for i, (x, off, hind) in enumerate(((L * .34, 0, 0), (L * .30, math.pi, 0), (-L * .36, math.pi * .5, 1), (-L * .40, math.pi * 1.5, 1))):
        a = 0 if still else 20 * math.sin(ph + off); k = 0 if still else 34 * max(0, math.cos(ph + off))
        if still: a = (4, -5, 3, -6)[i]
        d1, d2 = (ang(a - 20, U), ang(a + 12 + k * .4, U)) if hind else (ang(a + 5, U), ang(a - 4 - k, U))
        feet.append((x, d1, add(d1, d2)))
    hy = -min(f[2][1] for f in feet) + 4
    for x, d1, d2 in feet:
        a, k, e = (x, hy), (x + d1[0], hy + d1[1]), (x + d2[0], hy + d2[1])
        p.limb(a, k, bd * .34, bd * .17); p.limb(k, e, bd * .16, bd * .1); p.poly([(e[0] - 4, e[1] - 4), (e[0] - 3, e[1] + 2), (e[0] + 3, e[1] + 2), (e[0] + 6, e[1] - 4)])
    by = hy + bd * .25
    p.oval(0, by, L * .5, bd, 0); p.disc(L * .34, by + 2, bd * 1.02); p.disc(-L * .36, by + 3, bd * .98)
    th = math.radians(lerp(58, -48, graze)); nb = (L * .42, by + bd * .45); hd = (nb[0] + math.cos(th) * K["neck"], nb[1] + math.sin(th) * K["neck"])
    p.limb(nb, hd, bd * .62, K["head"] * .62); p.disc(hd[0], hd[1], K["head"] * .8)
    mz = (hd[0] + math.cos(th - 1.25) * K["head"] * 1.9, hd[1] + math.sin(th - 1.25) * K["head"] * 1.9)
    p.limb(hd, mz, K["head"] * .74, K["head"] * .38); p.disc(hd[0] + 2, hd[1] + 2, K["head"] * .17, 0)
    hp = p.at(hd[0], hd[1], K["head"] / 15.0, math.degrees(th) - 58)
    hp.poly([(-6, 6), (-20, 15), (-9, 12)])                                                       # ear
    if K["horns"] and kind == "antelope":
        for k in (0, 1): hp.curve([(-3 + k * 5, 8), (-10 + k * 5, 34), (-4 + k * 5, 60), (-14 + k * 6, 88)], 5.5, 1.2)
    elif K["horns"]: hp.curve([(-2, 8), (-8, 24), (-20, 30)], 5, 1.2); hp.poly([(12, -18), (9, -34), (4, -17)])      # short horn, beard
    if kind == "dog": hp.poly([(-2, 8), (-4, 26), (7, 10)])
    sw = 0 if still else 8 * math.sin(ph * .5)
    if kind == "dog": p.curve([(-L * .5, by + 8), (-L * .62, by + 26), (-L * .58 + sw, by + K["tail"])], 7, 2)
    else: p.curve([(-L * .5, by + 10), (-L * .6, by + 2), (-L * .6 + sw, by - K["tail"] * .7)], 6, 1.5)


def bird(p, flap=0.0, v=255):
    """A bird in flight at the origin (its body's middle), facing right. flap: any number; the wings beat as it grows (time * 8)."""
    a = math.sin(flap); p.oval(0, 0, 27, 9.5, 6, v); p.disc(24, 6, 7.5, v); p.poly([(30, 8), (42, 4.5), (30, 2.5)], v)
    p.poly([(-22, 2), (-52, 10), (-48, 0), (-54, -8), (-22, -5)], v); p.disc(26, 7.5, 1.5, 0)
    for k, (dx, vv) in enumerate(((-7, int(v * .72)), (0, v))):
        tip = (dx - 20 - 8 * a, 5 + 62 * a + (0 if k else -6 * a)); mid = (dx - 30, 3 + 20 * a)
        p.poly([(dx + 14, 4), (dx + 4, 6 + 30 * a), tip, (tip[0] - 6, tip[1] - 12 * a - 5), mid, (dx - 14, 0)], vv)


def tortoise(p, dist=0.0, tuck=0.0):
    """A tortoise at the origin, facing right; its shell is cut with a pattern. tuck 0..1 pulls the head in."""
    ph = dist * math.pi / 26
    for i, x in enumerate((38, 26, -30, -42)):
        a = 16 * math.sin(ph + i * math.pi * .5 + (math.pi if i % 2 else 0)); f = ang(a, 24); p.limb((x, 26), (x + f[0], 26 + f[1] + 2), 8.5, 6.5)
    p.oval(0, 24, 66, 54, 0, 255, 0, 180); p.poly([(-70, 26), (70, 26), (60, 15), (-60, 15)])
    for x, y, r in ((0, 46, 12), (-30, 38, 9.5), (30, 38, 9.5), (-50, 29, 5.5), (50, 29, 5.5), (-15, 62, 5), (15, 62, 5)):
        p.poly([(x + r * math.cos(math.radians(60 * k)), y + r * .82 * math.sin(math.radians(60 * k))) for k in range(6)], 0)
    hx = lerp(96, 66, tuck); p.limb((56, 26), (hx - 6, 40), 8.5, 7.5); p.oval(hx, 43, 14.5, 10.5, 12); p.disc(hx + 5, 46, 1.9, 0); p.poly([(-64, 22), (-86, 15), (-62, 16)])


def fish(p, wig=0.0):
    """A fish at the origin (its middle), facing right. wig: any number; the tail beats as it grows."""
    a = math.sin(wig) * 12; p.oval(0, 0, 46, 19); p.poly([(-36, 0), (-70, 22 + a), (-58, a * .4), (-70, -22 + a)]); p.poly([(-6, 16), (-22, 34), (10, 17)]); p.poly([(-2, -17), (-16, -29), (8, -17)])
    p.disc(28, 5, 3.4, 0)
    for k in range(3): p.oval(8 - k * 15, 0, 5, 11, 0, 0, -70, 70); p.oval(5 - k * 15, 0, 5, 11, 0, 255, -70, 70)


def _legs(p, L, U, bd, dist=0.0, still=False, thick=1.0, hoof=1.0):
    """Four legs under a body of length L (each leg two parts of length U) that walk as dist grows. Returns the hips' height."""
    ph = 0 if still else dist * math.pi / (U * 1.3); feet = []
    for i, (x, off, hind) in enumerate(((L * .34, 0, 0), (L * .30, math.pi, 0), (-L * .36, math.pi * .5, 1), (-L * .40, math.pi * 1.5, 1))):
        a = (4, -5, 3, -6)[i] if still else 20 * math.sin(ph + off); k = 0 if still else 34 * max(0, math.cos(ph + off))
        d1, d2 = (ang(a - 20, U), ang(a + 12 + k * .4, U)) if hind else (ang(a + 5, U), ang(a - 4 - k, U))
        feet.append((x, d1, add(d1, d2)))
    hy = -min(f[2][1] for f in feet) + 4 * hoof
    for x, d1, d2 in feet:
        a, k, e = (x, hy), (x + d1[0], hy + d1[1]), (x + d2[0], hy + d2[1]); w = bd * thick
        p.limb(a, k, w * .34, w * .17); p.limb(k, e, w * .16, w * .1)
        p.poly([(e[0] - 4 * hoof, e[1] - 4 * hoof), (e[0] - 3 * hoof, e[1] + 2), (e[0] + 3 * hoof, e[1] + 2), (e[0] + 6 * hoof, e[1] - 4 * hoof)])
    return hy


def donkey(p, dist=0.0, still=False, graze=0.0, cloth=False):
    """A donkey at the origin, facing right: long ears, a bristly mane, a tufted tail. dist: pixels walked; graze 0..1 lowers the
    head; cloth lays a patterned blanket on its back. Returns its `back` (where a rider sits) and its `head`."""
    L, U, bd = 150, 42, 29; hy = _legs(p, L, U, bd, dist, still); by = hy + bd * .28
    p.oval(0, by, L * .5, bd); p.disc(L * .34, by + 2, bd * 1.0); p.disc(-L * .36, by + 3, bd * .98); p.oval(0, by - bd * .5, L * .34, bd * .6)
    th = math.radians(lerp(46, -42, graze)); nb = (L * .42, by + bd * .4); hd = (nb[0] + math.cos(th) * 60, nb[1] + math.sin(th) * 60)
    p.limb(nb, hd, bd * .66, 13); mz = (hd[0] + math.cos(th - 1.2) * 42, hd[1] + math.sin(th - 1.2) * 42)
    p.limb(hd, mz, 14.5, 9.5); p.disc(hd[0] + 3, hd[1] + 1, 2.4, 0)
    hp = p.at(hd[0], hd[1], 1, math.degrees(th) - 46)
    hp.poly([(-9, 6), (-22, 50), (-12, 56), (-2, 12)]); hp.poly([(0, 9), (-6, 54), (5, 58), (9, 10)])                    # the ears
    for k in range(7):                                                                                                  # the mane
        q = k / 6; c = (lerp(nb[0], hd[0], q) - 14 * math.sin(th), lerp(nb[1], hd[1], q) + 14 * math.cos(th)); p.poly([(c[0] - 7, c[1] - 6), (c[0] - 6, c[1] + 9), (c[0] + 5, c[1] + 2)])
    sw = 0 if still else 7 * math.sin(dist * .06)
    p.curve([(-L * .5, by + 12), (-L * .6, by - 4), (-L * .6 + sw, by - 34)], 5, 2.4); p.oval(-L * .6 + sw, by - 44, 5, 13, sw)
    if cloth:
        p.poly([(-34, by + bd - 3), (30, by + bd - 3), (36, by - 10), (-40, by - 10)]); p.line([(-33, by - 3), (30, by - 3)], 1.6, 0)
        for k in range(6): p.diamond(-27 + k * 10.6, by + 8, 3, 5)
    return dict(back=(-2, by + bd - 2), head=hd)


def ox(p, dist=0.0, still=True, graze=0.0):
    """An ox at the origin, facing right: heavy shoulders, a low head, curved horns, a dewlap."""
    L, U, bd = 190, 38, 42; hy = _legs(p, L, U, bd, dist, still, thick=.8, hoof=1.3); by = hy + bd * .2
    p.oval(0, by, L * .5, bd); p.disc(L * .32, by + 4, bd * 1.08); p.disc(-L * .36, by + 2, bd * .98); p.oval(L * .26, by + bd * .8, 34, 20, -8)      # the hump
    th = math.radians(lerp(8, -40, graze)); nb = (L * .44, by + bd * .3); hd = (nb[0] + math.cos(th) * 54, nb[1] + math.sin(th) * 54)
    p.limb(nb, hd, bd * .78, 21); p.poly([(nb[0] - 6, by - bd * .7), (nb[0] + 30, by - bd * .62), (hd[0] - 4, hd[1] - 22)])                           # dewlap
    mz = (hd[0] + math.cos(th - 1.0) * 40, hd[1] + math.sin(th - 1.0) * 40); p.limb(hd, mz, 21, 15); p.disc(hd[0] + 6, hd[1] + 3, 2.8, 0)
    hp = p.at(hd[0], hd[1], 1, math.degrees(th) - 8)
    hp.curve([(-2, 14), (8, 34), (26, 44), (40, 38)], 10, 2); hp.curve([(-12, 12), (-10, 36), (2, 50), (16, 52)], 9, 2); hp.poly([(-10, 6), (-34, 2), (-12, -4)])   # horns, an ear
    p.curve([(-L * .5, by + 16), (-L * .57, by - 6), (-L * .56, by - 50)], 6, 3); p.oval(-L * .56, by - 60, 6, 14)
    return dict(head=hd, back=(0, by + bd))


def sheep(p, dist=0.0, still=False, graze=0.0, seed=1, lamb=False):
    """A woolly sheep at the origin, facing right. graze 0..1 puts its head down to the grass; lamb=True is a small one."""
    L, U, bd = (70, 17, 19) if lamb else (96, 20, 29); r = random.Random(seed * 41 + 3); hy = _legs(p, L, U, bd, dist, still, thick=.62, hoof=.8); by = hy + bd * .5
    p.oval(0, by, L * .5, bd * .9)
    n = 15
    for k in range(n):                                                                                                  # the fleece: a ring of curls
        a = 2 * math.pi * k / n; rr = bd * (.34 + r.random() * .12); p.disc(math.cos(a) * L * .46, by + math.sin(a) * bd * .74, rr)
    for k in range(5): a = r.random() * 6.28; cx, cy = (r.random() - .5) * L * .5, by + (r.random() - .5) * bd * .7; p.oval(cx, cy, bd * .16, bd * .1, math.degrees(a), 0, 0, 200); p.oval(cx, cy - 1.5, bd * .16, bd * .1, math.degrees(a), 255, 0, 200)
    th = math.radians(lerp(30, -58, graze)); nb = (L * .44, by + bd * .2); hd = (nb[0] + math.cos(th) * bd * .8, nb[1] + math.sin(th) * bd * .8)
    p.limb(nb, hd, bd * .5, bd * .34); mz = (hd[0] + math.cos(th - 1.0) * bd * .62, hd[1] + math.sin(th - 1.0) * bd * .62); p.limb(hd, mz, bd * .34, bd * .22)
    p.disc(hd[0] - math.cos(th) * bd * .2, hd[1] + bd * .22, bd * .3); p.disc(hd[0] + bd * .1, hd[1] + bd * .06, bd * .06, 0)
    hp = p.at(hd[0], hd[1], bd / 29.0, math.degrees(th) - 30); hp.poly([(-7, 3), (-22, -3), (-9, -6)])                    # an ear
    p.oval(-L * .56, by + bd * .1, bd * .2, bd * .32, 20)


def camel(p, dist=0.0, still=False, saddle=True):
    """A one-humped camel at the origin, facing right, about 330 tall at the head. saddle: a patterned cloth with tassels over
    the hump. Returns `seat` (the top of the hump or saddle, where a rider sits) and `head`."""
    L, U, bd = 176, 78, 36; hy = _legs(p, L, U, bd, dist, still, thick=.62, hoof=1.5); by = hy + bd * .3
    p.oval(0, by, L * .52, bd); p.disc(L * .36, by + 2, bd * .96); p.disc(-L * .38, by + 2, bd * .92)
    p.poly([(-L * .36, by + bd * .7), (-22, by + bd * 1.75), (4, by + bd * 1.95), (28, by + bd * 1.72), (L * .34, by + bd * .7)]); p.disc(2, by + bd * 1.5, bd * .62)   # the hump
    nod = 0 if still else 5 * math.sin(dist * math.pi / (U * 1.3) * 2)
    neck = [(L * .44, by + 6), (L * .62, by - 6), (L * .76, by + 24), (L * .78 + nod, by + 78), (L * .8 + nod, by + 120)]; p.curve(neck, bd * 1.05, 17)
    hx, hy2 = neck[-1]; p.oval(hx + 14, hy2 + 6, 26, 13, -14); p.limb((hx + 22, hy2 + 2), (hx + 42, hy2 - 8), 10, 8.5); p.poly([(hx + 34, hy2 - 14), (hx + 46, hy2 - 20), (hx + 48, hy2 - 10)])
    p.poly([(hx - 4, hy2 + 14), (hx - 14, hy2 + 28), (hx + 4, hy2 + 17)]); p.disc(hx + 16, hy2 + 9, 2.4, 0)
    sw = 0 if still else 6 * math.sin(dist * .05); p.curve([(-L * .54, by + 12), (-L * .62, by - 6), (-L * .62 + sw, by - 44)], 5, 2); p.oval(-L * .62 + sw, by - 52, 4, 10)
    top = by + bd * 1.95
    if saddle:
        p.poly([(-44, by + bd * 1.2), (-20, top + 8), (22, top + 8), (46, by + bd * 1.2), (52, by - 4), (-50, by - 4)]); p.line([(-45, by + 6), (47, by + 6)], 1.8, 0)
        for k in range(7): p.diamond(-39 + k * 13, by + 22, 3.6, 6.4)
        for k in range(8): x = -47 + k * 13.6; p.limb((x, by - 4), (x, by - 18), 1.3, 2.6)
        for k in range(5): p.disc(-28 + k * 14, by + bd * 1.25, 2.2, 0)
        top += 8
    return dict(seat=(0, top), head=(hx + 14, hy2 + 6))


def star(p, r=60, points=8, inner=.36, long=1.0, tail=0.0):
    """A star centred on the origin: `points` rays, every other one shorter (by `long`, 1 = all the same); tail > 0 stretches
    the ray that points straight down to tail * r. Cut it in pale paper over a glow: st.pen(x, y, color=(255, 246, 214))."""
    pts = []
    for k in range(points * 2):
        a = math.pi / 2 + math.pi * k / points; rr = r * inner if k % 2 else r * (1 if (k // 2) % 2 == 0 else 1 / max(long, 1e-6))
        if tail and k == points: rr = r * tail
        pts.append((math.cos(a) * rr, math.sin(a) * rr))
    p.poly(pts)


def angel(p, flap=0.0, pose="bless", h=380, halo=True, sway=0.0):
    """An angel hovering at the origin (the hem of its robe), facing right, about h tall with wings rising above that. Meant to
    be cut in pale paper over a glow, so that it shines against the dark puppets:
        st.glow(x, y - 200, 300, (255, 236, 180), .7)
        with st.pen(x, y, color=(255, 246, 220)) as p: angel(p, st.T * 3)
    flap: any number, the wings beat slowly as it grows. pose: bless (one hand raised), herald (both arms open wide), pray
    (hands together), horn (blowing a long trumpet). sway (-1..1) blows the hem of the robe back. Returns hand and head."""
    u = h / 100.0; a = math.sin(flap); root = (-5 * u, 73 * u)
    for k, (base, v, sc) in enumerate(((104, 150, .92), (128, 255, 1.0))):                                              # the far wing, then the near one
        wp = p.at(root[0] - (3 * u if k == 0 else 0), root[1], u * sc, base + 9 * a - (0 if k else 4))
        spine = [(0, 0), (14, 5), (30, 7), (46, 5), (60, 0)]; wp.curve(spine, 8, 3, v)
        for i in range(11):                                                                                             # the long feathers, fanning toward the tip
            q = i / 10; x = 6 + 54 * q; ln = lerp(26, 60, q ** .8); rot = lerp(96, 28, q ** 1.3); rr = math.radians(rot)
            wp.oval(x + math.cos(rr) * ln * .5, 4 * math.sin(math.pi * q) + math.sin(rr) * ln * .5, ln * .56, 4.6, rot, v)
        for i in range(8): q = i / 7; x = 4 + 44 * q; wp.oval(x + 2, 9 + 5 * math.sin(math.pi * q), 9, 5.5, 60 - 20 * q, v)      # the short ones over them
        if k:
            for i in range(6): q = i / 5; wp.oval(8 + 40 * q, 13 + 5 * math.sin(math.pi * q), 2.6, 1.1, 64 - 20 * q, 0)
    bk = sway * 8 * u                                                                                                   # the robe: a long bell, its hem trailing
    hem = [(13 * u - bk * .2, 2 * u), (7 * u - bk * .4, -2 * u), (0 - bk * .6, 2 * u), (-7 * u - bk * .8, -3 * u), (-14 * u - bk, 1 * u), (-20 * u - bk * 1.2, -4 * u)]
    p.poly([(-5.5 * u, 77 * u), (4.5 * u, 77 * u), (7 * u, 56 * u), (9 * u, 30 * u)] + hem + [(-13 * u - bk * .6, 26 * u), (-8 * u, 54 * u)])
    for k in range(5): p.diamond(lerp(9 * u - bk * .3, -15 * u - bk, k / 4), 8.5 * u, 1.1 * u, 1.8 * u)
    p.line([(-7.6 * u, 52 * u), (7 * u, 54 * u)], .9 * u, 0)                                                            # a girdle
    hc = (1.5 * u, 87.5 * u); p.limb((0, 76 * u), (1 * u, 82 * u), 2.8 * u, 2.4 * u)
    if halo: p.ring(hc[0], hc[1] + .5 * u, 12.5 * u, 1.3 * u)
    p.disc(hc[0], hc[1], 7.2 * u); p.poly([(hc[0] + 5 * u, hc[1] + 3 * u), (hc[0] + 9 * u, hc[1] - .5 * u), (hc[0] + 6.4 * u, hc[1] - 1.6 * u), (hc[0] + 6.6 * u, hc[1] - 5 * u), (hc[0] + 2 * u, hc[1] - 6.6 * u)])
    p.oval(hc[0] - 3.4 * u, hc[1] - 1 * u, 6.4 * u, 9 * u, 14); p.oval(hc[0] - 6.5 * u, hc[1] - 9 * u, 4 * u, 7 * u, 24)       # hair falling behind
    sh = (1 * u, 73 * u)
    def arm(e, hnd, sleeve=True):
        p.limb(sh, e, 2.8 * u, 2.2 * u); p.limb(e, hnd, 2.2 * u, 1.5 * u); p.disc(hnd[0], hnd[1], 2 * u)
        if sleeve: m = ((e[0] + hnd[0]) / 2, (e[1] + hnd[1]) / 2); p.poly([e, (lerp(e[0], hnd[0], .8), lerp(e[1], hnd[1], .8)), (m[0] - 1 * u, m[1] - 13 * u), (e[0] - 4 * u, e[1] - 5 * u)])
    lift = 1.2 * u * a
    if pose == "herald": hF, hB = (23 * u, 92 * u + lift), (19 * u, 60 * u - lift); arm((11 * u, 60 * u), hB); arm((13 * u, 80 * u), hF)
    elif pose == "pray": hF = hB = (15 * u, 76 * u); arm((10 * u, 64 * u), (15.5 * u, 75 * u), False); arm((11 * u, 63 * u), hF)
    elif pose == "horn":
        hF, hB = (22 * u, 86.5 * u), (14 * u, 85 * u); arm((9 * u, 76 * u), hB, False); arm((13 * u, 74 * u), hF)
        p.limb((8 * u, 85.6 * u), (44 * u, 96 * u), .9 * u, 1.3 * u); p.poly([(42 * u, 93.8 * u), (53 * u, 93.6 * u), (50 * u, 103.4 * u), (41.6 * u, 97.4 * u)])
    else: hF, hB = (25 * u, 88 * u + lift), (14 * u, 58 * u); arm((9 * u, 62 * u), hB); arm((14 * u, 74 * u), hF)
    return dict(handF=hF, handB=hB, head=hc, top=(hc[0], hc[1] + 13 * u))


# ---------- trees and plants ----------
def branches(p, x, y, a, L, w, depth, r, spread=30, shrink=.72, tips=None):
    """A branching limb from (x, y), `a` degrees from straight up, length L, width w, forking `depth` times. r: a random.Random.
    Returns the tips (collected in `tips`)."""
    tips = [] if tips is None else tips; ex, ey = x + math.sin(math.radians(a)) * L, y + math.cos(math.radians(a)) * L
    p.limb((x, y), (ex, ey), w / 2, w * shrink / 2)
    if depth <= 0: tips.append((ex, ey)); return tips
    n = 2 if r.random() < .7 else 3
    for i in range(n):
        da = (i - (n - 1) / 2) * spread * (.8 + r.random() * .5) + (r.random() - .5) * 14
        branches(p, ex, ey, a + da, L * (shrink + r.random() * .14), w * shrink, depth - 1, r, spread, shrink, tips)
    return tips


def tree(p, kind="acacia", h=420, seed=1):
    """A tree rooted at the origin, about h tall. kinds: acacia (flat umbrella crown), round, baobab, palm, pine, bare."""
    r = random.Random(seed * 31 + 5)
    if kind in ("acacia", "round", "bare"):
        flat = kind == "acacia"; lean = (r.random() - .5) * 14; w = h * (.055 if flat else .07)
        p.poly([(-w * 1.5, -6), (-w * .5, h * .12), (w * .5, h * .12), (w * 1.6, -6)])                              # the foot of the trunk
        tips = branches(p, 0, 0, lean, h * (.44 if flat else .36), w, 3 if kind != "bare" else 4, r, 40 if flat else 30, .7)
        if kind == "bare": return
        for tx, ty in tips:
            if flat:
                for k in range(2): p.oval(tx + (r.random() - .5) * h * .16, ty + h * (.012 + k * .03), h * (.17 + r.random() * .09), h * (.028 + r.random() * .014), (r.random() - .5) * 6)
            else: p.disc(tx, ty, h * (.12 + r.random() * .06))
        for tx, ty in tips[::2]:                                                                                   # light through the leaves
            if not flat: p.oval(tx + (r.random() - .5) * h * .18, ty + (r.random() - .5) * h * .14, h * (.006 + r.random() * .009), h * (.005 + r.random() * .006), r.random() * 90, 0)
    elif kind == "baobab":
        w = h * .16; p.poly([(-w * 1.25, -6), (-w * .92, h * .2), (-w * .8, h * .56), (-w * .5, h * .64), (w * .5, h * .64), (w * .8, h * .56), (w * .92, h * .2), (w * 1.25, -6)])
        for i in range(6):
            a = -62 + i * 25 + (r.random() - .5) * 12
            for tx, ty in branches(p, (i - 2.5) * w * .26, h * .6, a, h * (.16 + r.random() * .05), w * .34, 2, r, 44, .62):
                p.disc(tx, ty, h * .014 + r.random() * h * .01)
    elif kind == "palm":
        bend = (r.random() - .3) * h * .3; pts = [(bend * (k / 8) ** 2, h * .86 * k / 8) for k in range(9)]; p.curve(pts, h * .055, h * .032); tx, ty = pts[-1]
        for i in range(8):
            a = math.radians(-78 + i * 34 + (r.random() - .5) * 10); L = h * (.34 + r.random() * .08); prev = (tx, ty)
            for k in range(1, 9):
                q = k / 8; cur = (tx + math.sin(a) * L * q, ty + math.cos(a) * L * q * .62 - L * .5 * q * q)
                p.limb(prev, cur, h * .008, h * .006); dx, dy = cur[0] - prev[0], cur[1] - prev[1]
                p.poly([prev, (cur[0] - dy * .1 - dx * .5, cur[1] - L * .16 * (1.1 - q)), cur]); prev = cur
        for k in range(3): p.disc(tx - 10 + k * 11, ty - 12, h * .017)                                            # coconuts
    elif kind == "pine":
        p.limb((0, 0), (0, h * .5), h * .03, h * .02)
        for k in range(5):
            y0 = h * (.16 + k * .16); w = h * (.24 - k * .04)
            p.poly([(-w, y0), (-w * .5, y0 + h * .05), (-w * .62, y0 + h * .06), (0, y0 + h * .26), (w * .62, y0 + h * .06), (w * .5, y0 + h * .05), (w, y0)])


def grass(p, w, seed=1, h=26, gap=11):
    """A strip of grass blades along the pen's x axis, from 0 to w."""
    r = random.Random(seed * 17 + 3); x = 0.0
    while x < w:
        hh = h * (.35 + r.random() * .9); le = (r.random() - .5) * hh * .9; p.poly([(x - 2.2, -2), (x + le, hh), (x + 2.2, -2)]); x += gap * (.4 + r.random() * 1.2)


def reeds(p, n=9, seed=1, h=170, spread=120):
    """A clump of reeds with seed heads, rooted at the origin."""
    r = random.Random(seed * 13 + 1)
    for i in range(n):
        x = (r.random() - .5) * spread; hh = h * (.55 + r.random() * .5); le = (r.random() - .5) * 50; top = (x + le, hh)
        p.curve([(x, -4), (x + le * .3, hh * .5), top], 4.4, 1.8)
        if r.random() < .6: p.limb(add(top, (-le * .06, -hh * .16)), add(top, (-le * .012, -hh * .03)), 4.6)
        else: p.poly([(x - 3, 0), (x - le * .9 - 16, hh * .62), (x + 3, 0)])


def rock(p, w=120, h=70, seed=1):
    r = random.Random(seed * 19 + 7); n = 9
    p.poly([(-w / 2 - 6, -8)] + [(-w / 2 * math.cos(math.pi * k / n) , h * math.sin(math.pi * k / n) ** .7 * (.78 + r.random() * .3)) for k in range(n + 1)] + [(w / 2 + 6, -8)])


def cloud(p, w=320, v=70, seed=1):
    """A sheer cloud centred on the origin (v: how solid; 255 is a black storm cloud)."""
    r = random.Random(seed * 23 + 11); n = 7
    c = [((k / (n - 1) - .5) * w * .8, (r.random() - .3) * w * .06, w * (.10 + .09 * math.sin(math.pi * (k + .5) / n) + r.random() * .03)) for k in range(n)]
    for x, y, rr in c: p.disc(x, y, rr, v)
    p.poly([(-w * .46, c[0][1]), (w * .46, c[-1][1]), (w * .44, -w * .1), (-w * .44, -w * .1)], v); p.limb((-w * .4, -w * .1), (w * .4, -w * .1), w * .035, v=v)


# ---------- land ----------
def _wave(x, seed, wl):
    a, b, c = (random.Random(seed * 101 + k).random() * 6.28 for k in range(3))
    return .5 * math.sin(x / wl * 6.283 + a) + .3 * math.sin(x / (wl * .43) * 6.283 + b) + .2 * math.sin(x / (wl * .19) * 6.283 + c)


def hills(p, w, amp=120, seed=1, wl=900, depth=900, x0=-100):
    """Rolling hills along the pen's x axis from x0 to w, rising up to about amp above it, filled to `depth` below."""
    p.poly([(x0, -depth)] + [(x, amp * (.5 + .5 * _wave(x, seed, wl))) for x in range(int(x0), int(w) + 24, 24)] + [(w, -depth)])


def mountains(p, w, amp=300, seed=1, peaks=7, depth=900):
    """A jagged range from 0 to w."""
    r = random.Random(seed * 29 + 3); pts = [(-80, -depth), (-80, amp * .2)]; x = -80.0
    while x < w + 80:
        x += w / peaks * (.3 + r.random() * .5); pts.append((x, amp * (.55 + r.random() * .45))); x += w / peaks * (.3 + r.random() * .5); pts.append((x, amp * (.12 + r.random() * .3)))
    p.poly(pts + [(x, -depth)])


def ground(p, w, seed=1, bump=7, depth=400, x0=-100, tufts=True):
    """The dark earth: from the pen's x axis down, with a slightly uneven top and tufts of grass."""
    p.poly([(x0, -depth)] + [(x, bump * _wave(x, seed, 520)) for x in range(int(x0), int(w) + 16, 16)] + [(w, -depth)])
    if tufts: grass(p.at(x0, 2), w - x0, seed, 20, 13)


# ---------- things ----------
def hut(p, w=230, h=250, door=True, seed=1):
    """A round hut with a thatched roof, standing at the origin. The door is a hole: light shows through it."""
    ww = w * .39; wh = h * .46; p.poly([(-ww, -4), (-ww * .96, wh), (ww * .96, wh), (ww, -4)])
    r = random.Random(seed); roof = [(-w * .56, wh - h * .05)]; n = 13
    for k in range(n): x = -w * .56 + w * 1.12 * (k + .5) / n; roof += [(x - w * .02, wh - h * (.1 + r.random() * .03)), (x + w * .022, wh - h * .045)]
    p.poly(roof + [(w * .56, wh - h * .05), (w * .07, h * .96), (0, h * 1.04), (-w * .07, h * .96)]); p.limb((0, h * .98), (0, h * 1.1), 3.2, 1.6)
    for k in range(3): p.line([(-w * (.42 - k * .13), wh + h * (.06 + k * .15)), (w * (.42 - k * .13), wh + h * (.06 + k * .15))], 1.6, 0)
    if door: dx = w * .1; p.poly([(dx - w * .09, -4), (dx - w * .09, wh * .55), (dx - w * .05, wh * .72), (dx, wh * .78), (dx + w * .05, wh * .72), (dx + w * .09, wh * .55), (dx + w * .09, -4)], 0)
    for k in range(7):
        x = -ww * .82 + k * ww * .2
        if not door or abs(x - w * .1) > w * .13: p.poly([(x - 6, wh * .84), (x, wh * .94), (x + 6, wh * .84)], 0)
    p.disc(-ww * .5, wh * .5, w * .035, 0)


def pot(p, r=42, band=True, lid=False):
    """A round clay pot standing at the origin, about 2.1 r tall, with a cut-out band."""
    p.poly([(-r * .42, 0), (-r * .5, r * .12), (r * .5, r * .12), (r * .42, 0)]); p.oval(0, r * .98, r * 1.08, r * .92)
    p.poly([(-r * .56, r * 1.6), (-r * .5, r * 1.92), (-r * .74, r * 2.06), (r * .74, r * 2.06), (r * .5, r * 1.92), (r * .56, r * 1.6)])
    if lid: p.oval(0, r * 2.06, r * .7, r * .24, 0, 255, 0, 180); p.disc(0, r * 2.34, r * .12)
    if band:
        for k in range(-3, 4): p.diamond(k * r * .27, r * 1.0, r * .09, r * .17)
        for y in (r * 1.3, r * .7):
            hw = r * 1.08 * math.sqrt(max(0, 1 - ((y - r * .98) / (r * .92)) ** 2)) - r * .12; p.line([(-hw, y), (hw, y)], r * .045, 0)


def lantern(p, s=1.0):
    """A lantern hanging from the origin (it hangs below it). Its window is a hole: put a glow behind it first."""
    p.limb((0, 0), (0, -16 * s), 1.4 * s); p.poly([(-15 * s, -26 * s), (0, -14 * s), (15 * s, -26 * s)]); p.poly([(-13 * s, -26 * s), (-16 * s, -62 * s), (16 * s, -62 * s), (13 * s, -26 * s)])
    p.poly([(-9 * s, -30 * s), (-11.5 * s, -58 * s), (11.5 * s, -58 * s), (9 * s, -30 * s)], 0); p.line([(0, -30 * s), (0, -58 * s)], 1.3 * s); p.poly([(-12 * s, -62 * s), (-8 * s, -68 * s), (8 * s, -68 * s), (12 * s, -62 * s)])


def logs(p, s=1.0):
    """Firewood and a ring of stones at the origin: cut it, then light it with st.fire(x, y)."""
    p.limb((-46 * s, 4 * s), (40 * s, 22 * s), 7 * s, 6 * s); p.limb((46 * s, 4 * s), (-38 * s, 24 * s), 7 * s, 6 * s); p.limb((-30 * s, 2 * s), (34 * s, 4 * s), 6 * s)
    for k in (-62, -38, 44, 66): p.oval(k * s, 2 * s, 12 * s, 8 * s)
