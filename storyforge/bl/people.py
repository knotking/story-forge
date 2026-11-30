"""Jointed characters: people (man, woman, boy, girl) and a cat. Every limb is its own part, so they can walk and gesture."""
import os
from .kit import *
from ..castinfo import look_for, shape_for

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

BODIES = {
    "adult": dict(thigh=0.42, shin=0.41, torso=0.50, sh=0.215, upper=0.27, fore=0.25, head=0.150, limb=0.055, tw=0.165),
    # natural adult proportions (a head about one seventh of the height), used when a real face is on the character
    "real": dict(thigh=0.46, shin=0.45, torso=0.56, sh=0.205, upper=0.30, fore=0.27, head=0.115, limb=0.05, tw=0.16),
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
    avatar = (look or {}).get("avatar"); measured = {}
    if avatar and not os.path.exists(os.path.join(REPO, "avatars", avatar, "avatar.json")): avatar = None
    if avatar:                                         # body measured from the photo, video or camera the face came from
        import json
        measured = json.load(open(os.path.join(REPO, "avatars", avatar, "avatar.json"))).get("body") or {}
        if measured.get("build") and "build" not in look: look = {**look, "build": measured["build"]}
    c = look_for(kind, look); sh = shape_for(kind, look); B = dict(BODIES["child" if kind in ("boy", "girl") else "adult"])
    k = {"slim": 0.86, "average": 1.0, "broad": 1.2}[sh["build"]]; B["tw"] *= k; B["limb"] *= (1 + (k - 1) * 0.6); B["sh"] *= (1 + (k - 1) * 0.7)
    if (avatar or sh.get("body") == "real") and kind not in ("boy", "girl"):
        B = {key: v * (k if key == "tw" else (1 + (k - 1) * 0.6) if key == "limb" else (1 + (k - 1) * 0.7) if key == "sh" else 1) for key, v in BODIES["real"].items()}
    fit = lambda got, usual: max(0.9, min(1.1, got / usual)) if got else 1.0      # measured limb lengths, kept within 10% of usual
    kl = fit(measured.get("leg"), (B["thigh"] + B["shin"]) / B["torso"]); ka = fit(measured.get("arm"), (B["upper"] + B["fore"]) / B["torso"])
    for key, f in (("thigh", kl), ("shin", kl), ("upper", ka), ("fore", ka)): B[key] *= f
    skirt = sh["outfit"] == "dress"; shorts = sh["outfit"] == "shorts"; style = sh["hair_style"]; extras = sh["extras"]; child = kind in ("boy", "girl")
    mats = [mat(name + "_Skin", c["skin"], 0, 0.55), mat(name + "_Top", c["top"], 0, 0.7), mat(name + "_Bottom", c["bottom"], 0, 0.7),
            mat(name + "_Shoes", c["shoes"], 0, 0.5), mat(name + "_Hair", c["hair"], 0, 0.6), mat("Face_Dark", (0.02, 0.015, 0.015), 0, 0.3),
            mat("Face_White", (0.95, 0.95, 0.95), 0, 0.3), mat("Face_Mouth", (0.35, 0.05, 0.06), 0, 0.4), mat(name + "_Accent", c["accent"], 0, 0.6),
            mat("Extra_Gold", (0.9, 0.62, 0.12), 1, 0.3)]
    SKIN, TOP, BOT, SHOE, HAIRM, DARK, WHITE, MOUTH, ACC, GOLD = range(10)
    hip = B["thigh"] + B["shin"] + 0.035; tw = B["tw"]; h = B["head"]; neck = hip + B["torso"] + 0.05; hx = h
    if avatar:                                         # shape the head to the real face's width
        from . import faces
        hx = max(h * 0.78, min(h * 1.05, h * 0.95 * faces.aspect(avatar) * 1.1))
    root = empty(name)

    def torso(bm):
        add_cyl(bm, (0, 0, B["torso"] / 2), tw * 0.92, B["torso"], r2=tw * 1.12, seg=20, mi=TOP)
        add_ball(bm, (0, 0, B["torso"]), (tw * 1.12, tw * 0.95, 0.07), mi=TOP, seg=16)
        add_ball(bm, (0, 0, 0), (tw * 0.95, tw * 0.85, 0.09), mi=TOP if skirt else BOT, seg=16)
        if skirt: add_cyl(bm, (0, 0, -0.10 if child else -0.16), tw * 1.75, 0.24 if child else 0.36, r2=tw * 0.95, seg=24, mi=TOP)
        add_cyl(bm, (0, 0, B["torso"] + 0.05), 0.05, 0.08, seg=10, mi=SKIN)
        for sx in (-1, 1): add_ball(bm, (sx * B["sh"], 0, B["torso"] - 0.03), (B["limb"] * 1.2,) * 3, mi=TOP, seg=10)
        if "backpack" in extras: add_box(bm, (-tw * 0.75, tw * 0.75), (tw * 0.7, tw * 0.7 + 0.13), (B["torso"] * 0.25, B["torso"] * 0.95), ACC)
        if "scarf" in extras:
            add_cyl(bm, (0, 0, B["torso"] + 0.045), 0.085, 0.06, seg=16, mi=ACC); add_box(bm, (0.02, 0.09), (-tw - 0.02, -tw + 0.02), (B["torso"] - 0.2, B["torso"] + 0.04), ACC)
    _part(name + "_Torso", mats, root, (0, 0, hip), torso)

    def head_(bm):
        add_ball(bm, (0, 0, h), (hx, h * 0.97, h * 1.04), mi=SKIN, seg=28)
        if not avatar: add_ball(bm, (0, -h * 0.95, h - 0.02), (0.017, 0.02, 0.017), mi=SKIN, seg=8)
        for sx in (-1, 1): add_ball(bm, (sx * hx * 0.98, 0.012, h - 0.01), (0.018, 0.028, 0.036), mi=SKIN, seg=8)
        if style not in ("bald", "balding"): add_ball(bm, (0, 0.032, h + 0.036), (hx * 1.05, h * 1.0, h * 0.95), mi=HAIRM, seg=24)
        if style == "balding": add_ball(bm, (0, 0.05, h - 0.005), (hx * 1.045, h * 0.9, h * 0.62), mi=HAIRM, seg=20)
        if style == "long": add_ball(bm, (0, 0.085, h - 0.09), (h * 0.98, h * 0.5, h * 1.3), mi=HAIRM, seg=18)
        if style == "pigtails":
            for sx in (-1, 1): add_ball(bm, (sx * h * 1.12, 0.03, h - 0.03), (0.055, 0.055, 0.085), mi=HAIRM, seg=12)
        if style == "bun": add_ball(bm, (0, 0.11, h + 0.13), (0.065, 0.065, 0.06), mi=HAIRM, seg=12)
        if style == "ponytail":
            add_ball(bm, (0, 0.15, h + 0.06), (0.04, 0.04, 0.04), mi=HAIRM, seg=10); add_ball(bm, (0, 0.19, h - 0.07), (0.045, 0.05, 0.14), mi=HAIRM, seg=12)
        if style == "curly":
            for i in range(26):
                a = i * 2.399; z = 0.25 + 0.75 * ((i * 7) % 26) / 26
                add_ball(bm, (h * 1.0 * math.cos(a) * (1 - z * z * 0.6) ** 0.5, 0.03 + h * 0.95 * math.sin(a) * (1 - z * z * 0.6) ** 0.5 * (0.6 if math.sin(a) < 0 else 1), h + 0.02 + h * z),
                         (0.05, 0.05, 0.05), mi=HAIRM, seg=8)
        if "beard" in extras: add_ball(bm, (0, -h * 0.72, h - 0.105), (h * 0.62, h * 0.4, h * 0.42), mi=HAIRM, seg=14)
        if "glasses" in extras:
            for sx in (-1, 1): add_cyl(bm, (sx * 0.055, -h * 0.97, h + 0.022), 0.04, 0.008, seg=20, rot=Euler((math.radians(90), 0, 0)), mi=DARK)
            add_box(bm, (-0.02, 0.02), (-h * 0.975, -h * 0.965), (h + 0.018, h + 0.026), DARK)
        if "hat" in extras:
            add_cyl(bm, (0, 0.01, h * 2 - 0.035), h * 1.55, 0.02, seg=28, mi=ACC); add_cyl(bm, (0, 0.01, h * 2 + 0.03), h * 0.95, 0.13, r2=h * 0.85, seg=24, mi=ACC)
        if "cap" in extras:
            add_ball(bm, (0, 0.015, h * 1.62), (h * 1.07, h * 1.05, h * 0.55), mi=ACC, seg=20); add_box(bm, (-h * 0.7, h * 0.7), (-h * 1.6, -h * 0.7), (h * 1.6, h * 1.63), ACC)
        if "crown" in extras:
            add_cyl(bm, (0, 0.01, h * 2 + 0.01), h * 0.72, 0.06, seg=20, mi=GOLD)
            for i in range(6):
                a = i * math.pi / 3; add_cyl(bm, (h * 0.68 * math.cos(a), 0.01 + h * 0.68 * math.sin(a), h * 2 + 0.07), 0.025, 0.07, r2=0.0, seg=6, mi=GOLD)
    head = _part(name + "_Head", mats, root, (0, 0, neck), head_)
    eyes = []; brows = []
    for sx in (1, -1):
        def eye(bm):
            add_ball(bm, (0, 0, 0), (0.027, 0.012, 0.034), mi=WHITE, seg=14); add_ball(bm, (0, -0.008, 0), (0.015, 0.008, 0.021), mi=DARK, seg=10)
        eyes.append(_part(f"{name}_Eye_{'L' if sx > 0 else 'R'}", mats, head, (sx * 0.055, -h * 0.9, h + 0.022), eye))
        brows.append(_part(f"{name}_Brow_{'L' if sx > 0 else 'R'}", mats, head, (sx * 0.055, -h * 0.9, h + 0.078),
                           lambda bm: add_ball(bm, (0, 0, 0), (0.032, 0.008, 0.007), mi=HAIRM, seg=8)))
    mouth = _part(name + "_Mouth", mats, head, (0, -h * 0.925, h - 0.068), lambda bm: add_ball(bm, (0, 0, 0), (0.028, 0.008, 0.008), mi=MOUTH, seg=12))
    if avatar:                                         # a real face from the webcam replaces the drawn one
        from .faces import face_mesh
        face, _ = face_mesh(name + "_Face", avatar, h, c["skin"]); face.parent = head
        for o in eyes + brows + [mouth]: o.hide_render = True; o.hide_viewport = True
    arms, forearms, legs, shins = {}, {}, {}, {}; bare = skirt or shorts
    for sx, n in ((1, "L"), (-1, "R")):
        arms[n] = _part(f"{name}_Arm_{n}", mats, root, (sx * B["sh"], 0, hip + B["torso"] - 0.03), lambda bm: _limb(bm, B["upper"], B["limb"], TOP))
        arms[n].rotation_euler = (0, math.radians(sx * 7), 0)
        forearms[n] = _part(f"{name}_Forearm_{n}", mats, arms[n], (0, 0, -B["upper"]), lambda bm: _limb(bm, B["fore"], B["limb"] * 0.85, SKIN, SKIN, B["limb"] * 0.95))
        legs[n] = _part(f"{name}_Leg_{n}", mats, root, (sx * tw * 0.52, 0, hip), lambda bm: _limb(bm, B["thigh"], B["limb"] * 1.25, SKIN if skirt else BOT))

        def shin(bm):
            _limb(bm, B["shin"] - 0.02, B["limb"] * 1.05, SKIN if bare else BOT)
            add_ball(bm, (0, -0.045, -B["shin"] + 0.01), (0.058, 0.11, 0.045), mi=SHOE, seg=12)
        shins[n] = _part(f"{name}_Shin_{n}", mats, legs[n], (0, 0, -B["thigh"]), shin)
    return dict(kind="person", root=root, head=head, arms=arms, forearms=forearms, legs=legs, shins=shins, eyes=eyes, brows=brows, mouth=mouth,
                arm_tilt={"L": 7.0, "R": -7.0}, hip=hip, thigh=B["thigh"], hand=B["fore"] + 0.02)


ANIMAL = {   # body radii, body height, head radius, snout length, ears, leg length, tail, overall scale
    "cat": dict(body=(0.115, 0.27, 0.115), z=0.25, head=0.1, snout=0.035, ears="pointy", leg=0.18, tail="long", scale=1.0),
    "dog": dict(body=(0.15, 0.34, 0.15), z=0.36, head=0.13, snout=0.09, ears="floppy", leg=0.27, tail="short", scale=1.0),
    "rabbit": dict(body=(0.11, 0.17, 0.12), z=0.19, head=0.085, snout=0.025, ears="long", leg=0.11, tail="pom", scale=1.0),
}


def build_animal(name, kind="cat", look=None):
    """A four-legged animal: cat, dog or rabbit."""
    c = look_for(kind, look); A = ANIMAL[kind]; bx, by, bz = A["body"]; z = A["z"]; hr = A["head"]
    mats = [mat(name + "_Fur", c["fur"], 0, 0.8), mat(name + "_Belly", c["belly"], 0, 0.8), mat(name + "_Eyes", c["eyes"], 0, 0.2, 1.5 if kind == "cat" else 0),
            mat("Face_Dark", (0.02, 0.015, 0.015), 0, 0.3), mat(name + "_Nose", (0.9, 0.45, 0.5) if kind != "dog" else (0.03, 0.03, 0.03), 0, 0.5)]
    root = empty(name)

    def body(bm):
        add_ball(bm, (0, 0, z), (bx, by, bz), mi=0, seg=20); add_ball(bm, (0, -0.02, z - bz * 0.3), (bx * 0.75, by * 0.75, bz * 0.7), mi=1, seg=14)
    _part(name + "_Body", mats, root, (0, 0, 0), body)

    def head_(bm):
        add_ball(bm, (0, -hr * 0.7, hr * 0.6), (hr * 1.05, hr * 0.95, hr * 0.95), mi=0, seg=20)
        add_ball(bm, (0, -hr * 1.45 - A["snout"] * 0.5, hr * 0.38), (hr * 0.5, hr * 0.35 + A["snout"], hr * 0.36), mi=1, seg=10)
        add_ball(bm, (0, -hr * 1.8 - A["snout"] * 1.4, hr * 0.46), (0.014 + hr * 0.05, 0.012, 0.012), mi=4, seg=8)
        for sx in (-1, 1):
            if A["ears"] == "pointy":
                add_cyl(bm, (sx * hr * 0.65, -hr * 0.6, hr * 1.6), hr * 0.42, hr * 0.9, r2=0.0, seg=4, mi=0)
            elif A["ears"] == "floppy":
                add_ball(bm, (sx * hr * 1.05, -hr * 0.55, hr * 0.45), (hr * 0.22, hr * 0.42, hr * 0.75), mi=4 if False else 0, seg=10)
            else:
                add_ball(bm, (sx * hr * 0.42, -hr * 0.45, hr * 2.3), (hr * 0.24, hr * 0.14, hr * 1.25), mi=0, seg=10)
                add_ball(bm, (sx * hr * 0.42, -hr * 0.56, hr * 2.3), (hr * 0.13, hr * 0.06, hr * 0.95), mi=4, seg=8)
    head = _part(name + "_Head", mats, root, (0, -by * 0.75, z + bz * 0.45), head_)
    eyes = []
    for sx in (1, -1):
        def eye(bm):
            add_ball(bm, (0, 0, 0), (hr * 0.23, 0.01, hr * 0.26), mi=2, seg=12); add_ball(bm, (0, -0.007, 0), (hr * 0.09, 0.006, hr * 0.2), mi=3, seg=8)
        eyes.append(_part(f"{name}_Eye_{'L' if sx > 0 else 'R'}", mats, head, (sx * hr * 0.45, -hr * 1.55, hr * 0.75), eye))
    legs = {}; L = A["leg"]
    for n, (sx, y) in {"FL": (1, -by * 0.62), "FR": (-1, -by * 0.62), "BL": (1, by * 0.62), "BR": (-1, by * 0.62)}.items():
        def leg(bm, back=n[0] == "B"):
            r = 0.032 * (1.5 if kind == "rabbit" and back else 1) * (1.25 if kind == "dog" else 1)
            add_cyl(bm, (0, 0, -L / 2), r, L, r2=r * 0.85, seg=8, mi=0); add_ball(bm, (0, -0.012, -L), (r * 1.15, r * 1.5, 0.024), mi=1, seg=8)
        legs[n] = _part(f"{name}_Leg_{n}", mats, root, (sx * bx * 0.6, y, L + 0.02), leg)

    def tail_(bm):
        if A["tail"] == "pom": add_ball(bm, (0, 0.02, 0), (0.05, 0.05, 0.05), mi=1, seg=10)
        else:
            for k in range(8 if A["tail"] == "long" else 5): add_ball(bm, (0, 0.03 * k, 0.045 * k), (0.026, 0.03, 0.03), mi=0 if k < 6 else 1, seg=8)
    tail = _part(name + "_Tail", mats, root, (0, by * 0.93, z + bz * 0.4), tail_)
    return dict(kind="cat", root=root, head=head, legs=legs, eyes=eyes, tail=tail)


def build_cat(name, look=None):
    return build_animal(name, "cat", look)
