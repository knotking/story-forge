"""Jointed characters: people (man, woman, boy, girl) and a cat. Every limb is its own part, so they can walk and gesture."""
from .kit import *
from ..castinfo import look_for

BODIES = {
    "adult": dict(thigh=0.42, shin=0.41, torso=0.50, sh=0.215, upper=0.27, fore=0.25, head=0.150, limb=0.055, tw=0.165),
    "child": dict(thigh=0.24, shin=0.23, torso=0.33, sh=0.150, upper=0.18, fore=0.165, head=0.145, limb=0.044, tw=0.125),
}
HAIR = {"man": "short", "woman": "long", "boy": "short", "girl": "pigtails"}


def _part(name, mats, parent, location, build):
    bm = bmesh.new(); build(bm); o = obj(name, bm, mats, True, parent); o.location = location
    return o


def _limb(bm, length, r, mi, end_mi=None, end_r=None):
    add_cyl(bm, (0, 0, -length / 2), r, length, r2=r * 0.85, seg=12, mi=mi); add_ball(bm, (0, 0, 0), (r, r, r), mi=mi, seg=10)
    add_ball(bm, (0, 0, -length), ((end_r or r * 0.85),) * 3, mi=mi if end_mi is None else end_mi, seg=10)


def build_person(name, kind="man", look=None):
    c = look_for(kind, look); B = BODIES["child" if kind in ("boy", "girl") else "adult"]; skirt = kind in ("woman", "girl")
    mats = [mat(name + "_Skin", c["skin"], 0, 0.55), mat(name + "_Top", c["top"], 0, 0.7), mat(name + "_Bottom", c["bottom"], 0, 0.7),
            mat(name + "_Shoes", c["shoes"], 0, 0.5), mat(name + "_Hair", c["hair"], 0, 0.6), mat("Face_Dark", (0.02, 0.015, 0.015), 0, 0.3),
            mat("Face_White", (0.95, 0.95, 0.95), 0, 0.3), mat("Face_Mouth", (0.35, 0.05, 0.06), 0, 0.4)]
    SKIN, TOP, BOT, SHOE, HAIRM, DARK, WHITE, MOUTH = range(8)
    hip = B["thigh"] + B["shin"] + 0.035; tw = B["tw"]; h = B["head"]; neck = hip + B["torso"] + 0.05
    root = empty(name)

    def torso(bm):
        add_cyl(bm, (0, 0, B["torso"] / 2), tw * 0.92, B["torso"], r2=tw * 1.12, seg=20, mi=TOP)
        add_ball(bm, (0, 0, B["torso"]), (tw * 1.12, tw * 0.95, 0.07), mi=TOP, seg=16)
        add_ball(bm, (0, 0, 0), (tw * 0.95, tw * 0.85, 0.09), mi=TOP if skirt else BOT, seg=16)
        if skirt: add_cyl(bm, (0, 0, -0.10 if B is BODIES["child"] else -0.16), tw * 1.75, 0.24 if B is BODIES["child"] else 0.36, r2=tw * 0.95, seg=24, mi=TOP)
        add_cyl(bm, (0, 0, B["torso"] + 0.05), 0.05, 0.08, seg=10, mi=SKIN)
        for sx in (-1, 1): add_ball(bm, (sx * B["sh"], 0, B["torso"] - 0.03), (B["limb"] * 1.2,) * 3, mi=TOP, seg=10)
    _part(name + "_Torso", mats, root, (0, 0, hip), torso)

    def head_(bm):
        add_ball(bm, (0, 0, h), (h, h * 0.95, h * 1.02), mi=SKIN, seg=28)
        add_ball(bm, (0, 0.032, h + 0.036), (h * 1.05, h * 1.0, h * 0.95), mi=HAIRM, seg=24)
        add_ball(bm, (0, -h * 0.95, h - 0.02), (0.017, 0.02, 0.017), mi=SKIN, seg=8)
        for sx in (-1, 1): add_ball(bm, (sx * h * 0.98, 0.005, h - 0.01), (0.02, 0.03, 0.04), mi=SKIN, seg=8)
        style = HAIR[kind]
        if style == "long": add_ball(bm, (0, 0.085, h - 0.09), (h * 0.98, h * 0.5, h * 1.3), mi=HAIRM, seg=18)
        if style == "pigtails":
            for sx in (-1, 1): add_ball(bm, (sx * h * 1.12, 0.03, h - 0.03), (0.055, 0.055, 0.085), mi=HAIRM, seg=12)
    head = _part(name + "_Head", mats, root, (0, 0, neck), head_)
    eyes = []; brows = []
    for sx in (1, -1):
        def eye(bm):
            add_ball(bm, (0, 0, 0), (0.027, 0.012, 0.034), mi=WHITE, seg=14); add_ball(bm, (0, -0.008, 0), (0.015, 0.008, 0.021), mi=DARK, seg=10)
        eyes.append(_part(f"{name}_Eye_{'L' if sx > 0 else 'R'}", mats, head, (sx * 0.055, -h * 0.9, h + 0.022), eye))
        brows.append(_part(f"{name}_Brow_{'L' if sx > 0 else 'R'}", mats, head, (sx * 0.055, -h * 0.9, h + 0.078),
                           lambda bm: add_ball(bm, (0, 0, 0), (0.032, 0.008, 0.007), mi=HAIRM, seg=8)))
    mouth = _part(name + "_Mouth", mats, head, (0, -h * 0.925, h - 0.068), lambda bm: add_ball(bm, (0, 0, 0), (0.028, 0.008, 0.008), mi=MOUTH, seg=12))
    arms, forearms, legs, shins = {}, {}, {}, {}
    for sx, n in ((1, "L"), (-1, "R")):
        arms[n] = _part(f"{name}_Arm_{n}", mats, root, (sx * B["sh"], 0, hip + B["torso"] - 0.03), lambda bm: _limb(bm, B["upper"], B["limb"], TOP))
        arms[n].rotation_euler = (0, math.radians(sx * 7), 0)
        forearms[n] = _part(f"{name}_Forearm_{n}", mats, arms[n], (0, 0, -B["upper"]), lambda bm: _limb(bm, B["fore"], B["limb"] * 0.85, SKIN, SKIN, B["limb"] * 0.95))
        legs[n] = _part(f"{name}_Leg_{n}", mats, root, (sx * tw * 0.52, 0, hip), lambda bm: _limb(bm, B["thigh"], B["limb"] * 1.25, SKIN if skirt else BOT))

        def shin(bm):
            _limb(bm, B["shin"] - 0.02, B["limb"] * 1.05, SKIN if skirt else BOT)
            add_ball(bm, (0, -0.045, -B["shin"] + 0.01), (0.058, 0.11, 0.045), mi=SHOE, seg=12)
        shins[n] = _part(f"{name}_Shin_{n}", mats, legs[n], (0, 0, -B["thigh"]), shin)
    return dict(kind="person", root=root, head=head, arms=arms, forearms=forearms, legs=legs, shins=shins, eyes=eyes, brows=brows, mouth=mouth,
                arm_tilt={"L": 7.0, "R": -7.0})


def build_cat(name, look=None):
    c = look_for("cat", look)
    mats = [mat(name + "_Fur", c["fur"], 0, 0.8), mat(name + "_Belly", c["belly"], 0, 0.8), mat(name + "_Eyes", c["eyes"], 0, 0.2, 1.5),
            mat("Face_Dark", (0.02, 0.015, 0.015), 0, 0.3), mat(name + "_Nose", (0.9, 0.45, 0.5), 0, 0.5)]
    root = empty(name)

    def body(bm):
        add_ball(bm, (0, 0, 0.25), (0.115, 0.27, 0.115), mi=0, seg=20); add_ball(bm, (0, -0.02, 0.215), (0.085, 0.2, 0.08), mi=1, seg=14)
    _part(name + "_Body", mats, root, (0, 0, 0), body)

    def head_(bm):
        add_ball(bm, (0, -0.07, 0.06), (0.105, 0.095, 0.095), mi=0, seg=20); add_ball(bm, (0, -0.15, 0.035), (0.05, 0.035, 0.035), mi=1, seg=10)
        add_ball(bm, (0, -0.182, 0.045), (0.014, 0.01, 0.01), mi=4, seg=8)
        for sx in (-1, 1):
            add_cyl(bm, (sx * 0.065, -0.06, 0.16), 0.042, 0.09, r2=0.0, seg=4, mi=0); add_cyl(bm, (sx * 0.065, -0.075, 0.155), 0.024, 0.06, r2=0.0, seg=4, mi=4)
    head = _part(name + "_Head", mats, root, (0, -0.2, 0.3), head_)
    eyes = []
    for sx in (1, -1):
        def eye(bm):
            add_ball(bm, (0, 0, 0), (0.024, 0.01, 0.027), mi=2, seg=12); add_ball(bm, (0, -0.007, 0), (0.008, 0.006, 0.021), mi=3, seg=8)
        eyes.append(_part(f"{name}_Eye_{'L' if sx > 0 else 'R'}", mats, head, (sx * 0.045, -0.155, 0.075), eye))
    legs = {}
    for n, (sx, y) in {"FL": (1, -0.17), "FR": (-1, -0.17), "BL": (1, 0.17), "BR": (-1, 0.17)}.items():
        def leg(bm):
            add_cyl(bm, (0, 0, -0.09), 0.032, 0.18, r2=0.027, seg=8, mi=0); add_ball(bm, (0, -0.012, -0.18), (0.036, 0.046, 0.024), mi=1, seg=8)
        legs[n] = _part(f"{name}_Leg_{n}", mats, root, (sx * 0.07, y, 0.2), leg)

    def tail_(bm):
        for k in range(8): add_ball(bm, (0, 0.03 * k, 0.045 * k), (0.026, 0.03, 0.03), mi=0 if k < 6 else 1, seg=8)
    tail = _part(name + "_Tail", mats, root, (0, 0.25, 0.3), tail_)
    return dict(kind="cat", root=root, head=head, legs=legs, eyes=eyes, tail=tail)
