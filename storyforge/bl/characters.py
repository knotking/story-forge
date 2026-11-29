"""Characters: a little robot, a baker, and floating hearts. Colours come from a `look` (see castinfo.py)."""
from .kit import *
from ..castinfo import look_for

ROBO_D = mat("Robot_Dark", (0.03, 0.03, 0.04), 0.3, 0.3)
CHEEK = mat("Rosie_Cheek", (0.95, 0.40, 0.42), 0, 0.6)
HEART = mat("Heart", (1.0, 0.15, 0.35), 0, 0.4, 3)


def build_pip(name="Pip", look=None):
    c = look_for("robot", look)
    mats = [mat(name + "_Body", c["body"], 0.1, 0.3), mat(name + "_Accent", c["accent"], 0.2, 0.35), ROBO_D,
            mat(name + "_Eye", c["eyes"], 0, 0.2, 9), mat(name + "_Antenna", c["antenna"], 0, 0.3, 6)]
    root = empty(name)
    bm = bmesh.new()
    rbox(bm, (-0.2, 0.2), (-0.17, 0.17), (0.16, 0.54), 0, 0.07)
    rbox(bm, (-0.12, 0.12), (-0.185, -0.15), (0.26, 0.44), 1, 0.012)
    for sx in (-1, 1):
        add_cyl(bm, (sx * 0.235, 0, 0.13), 0.13, 0.08, seg=28, rot=Euler((0, math.radians(90), 0)), mi=2)
        add_cyl(bm, (sx * 0.28, 0, 0.13), 0.06, 0.02, seg=16, rot=Euler((0, math.radians(90), 0)), mi=1)
    add_cyl(bm, (0, 0, 0.56), 0.06, 0.06, seg=16, mi=2)
    body = obj(name + "_Body", bm, mats, parent=root)
    bm = bmesh.new()                                   # head, origin at the neck
    rbox(bm, (-0.24, 0.24), (-0.19, 0.19), (0.03, 0.34), 0, 0.08)
    rbox(bm, (-0.19, 0.19), (-0.205, -0.17), (0.08, 0.29), 2, 0.012)
    for sx in (-1, 1):
        add_ball(bm, (sx * 0.255, 0, 0.18), (0.03, 0.06, 0.06), mi=1, seg=12)
    add_cyl(bm, (0, 0, 0.42), 0.012, 0.18, seg=8, mi=2)
    add_ball(bm, (0, 0, 0.53), (0.04, 0.04, 0.04), mi=4, seg=12)
    head = obj(name + "_Head", bm, mats, parent=root); head.location = (0, 0, 0.57)
    eyes = []
    for sx in (1, -1):                                 # eyes and mouth are separate so they can blink and talk
        bm = bmesh.new(); add_ball(bm, (0, 0, 0), (0.045, 0.012, 0.058), mi=3, seg=16)
        e = obj(f"{name}_Eye_{'L' if sx > 0 else 'R'}", bm, mats, True, head); e.location = (sx * 0.085, -0.208, 0.20); eyes.append(e)
    bm = bmesh.new(); add_ball(bm, (0, 0, 0), (0.04, 0.008, 0.012), mi=3, seg=12)
    mouth = obj(name + "_Mouth", bm, mats, True, head); mouth.location = (0, -0.208, 0.115)
    arms = {}
    for sx, n in ((1, "L"), (-1, "R")):
        bm = bmesh.new()
        add_cyl(bm, (0, 0, -0.11), 0.028, 0.22, seg=10, mi=2); add_ball(bm, (0, 0, -0.24), (0.05, 0.05, 0.05), mi=1, seg=12)
        a = obj(name + "_Arm_" + n, bm, mats, parent=root); a.location = (sx * 0.24, 0, 0.44); a.rotation_euler = (math.radians(-25), 0, 0)
        arms[n] = a
    return dict(kind="robot", root=root, head=head, arms=arms, eyes=eyes, mouth=mouth, arm_rest=-25.0, arm_up=-170.0, hand=0.24)


def build_rosie(name="Rosie", look=None):
    c = look_for("baker", look)
    mats = [mat(name + "_Dress", c["dress"], 0, 0.6), mat(name + "_Apron", c["apron"], 0, 0.5), mat(name + "_Skin", c["skin"], 0, 0.5),
            mat(name + "_Hair", c["hair"], 0, 0.5), ROBO_D, CHEEK]
    root = empty(name)
    bm = bmesh.new()
    add_cyl(bm, (0, 0, 0.50), 0.36, 0.96, r2=0.17, seg=32, mi=0)
    add_ball(bm, (0, 0, 0.98), (0.19, 0.16, 0.12), mi=0, seg=20)
    add_ball(bm, (0, -0.11, 0.62), (0.20, 0.16, 0.36), mi=1, seg=20)           # apron
    add_cyl(bm, (0, 0, 1.08), 0.06, 0.1, seg=12, mi=2)
    add_ball(bm, (0, 0, 1.27), (0.20, 0.20, 0.21), mi=2, seg=28)                # head
    add_ball(bm, (0, 0.035, 1.30), (0.212, 0.205, 0.215), mi=3, seg=28)         # hair
    add_ball(bm, (0, 0.2, 1.36), (0.09, 0.09, 0.09), mi=3, seg=14)              # bun
    for sx in (-1, 1):
        add_ball(bm, (sx * 0.125, -0.165, 1.215), (0.035, 0.012, 0.022), mi=5, seg=10)
    add_ball(bm, (0, -0.205, 1.25), (0.018, 0.018, 0.016), mi=2, seg=8)         # nose
    add_cyl(bm, (0, 0.0, 1.50), 0.16, 0.12, seg=24, mi=1)                       # chef hat band
    add_ball(bm, (0, 0.0, 1.63), (0.23, 0.23, 0.13), mi=1, seg=20)
    body = obj(name + "_Body", bm, mats, True, root)
    eyes = []
    for sx in (1, -1):
        bm = bmesh.new(); add_ball(bm, (0, 0, 0), (0.022, 0.014, 0.032), mi=4, seg=10)
        e = obj(f"{name}_Eye_{'L' if sx > 0 else 'R'}", bm, mats, True, root); e.location = (sx * 0.075, -0.185, 1.29); eyes.append(e)
    bm = bmesh.new(); add_ball(bm, (0, 0, 0), (0.04, 0.01, 0.012), mi=4, seg=10)
    mouth = obj(name + "_Mouth", bm, mats, True, root); mouth.location = (0, -0.196, 1.20)
    arms = {}
    for sx, n in ((1, "L"), (-1, "R")):
        bm = bmesh.new()
        add_cyl(bm, (0, 0, -0.17), 0.045, 0.34, seg=12, mi=0); add_ball(bm, (0, 0, -0.37), (0.055, 0.055, 0.055), mi=2, seg=12)
        a = obj(name + "_Arm_" + n, bm, mats, True, root); a.location = (sx * 0.21, 0, 0.97); a.rotation_euler = (0, math.radians(sx * 12), 0)
        arms[n] = a
    return dict(kind="baker", root=root, arms=arms, eyes=eyes, mouth=mouth, arm_tilt={"L": 12.0, "R": -12.0}, hand=0.37)


def heart(name):
    bm = bmesh.new()
    add_ball(bm, (-0.045, 0, 0.03), (0.06, 0.035, 0.06), seg=14); add_ball(bm, (0.045, 0, 0.03), (0.06, 0.035, 0.06), seg=14)
    add_cyl(bm, (0, 0, -0.045), 0.0, 0.13, r2=0.098, seg=16)
    for v in bm.verts: v.co.y *= 0.6 if abs(v.co.y) > 0.02 else 1
    return obj(name, bm, HEART, True)
