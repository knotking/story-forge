"""Pip and the Cookie Shop - scene script. Run through `python3 -m storyforge build pip_and_the_cookie_shop`.

`story.T[id]` is the second a voice line starts, `story.D[id]` how long it lasts, `story.END` the film length.
"""
from storyforge.bl.kit import *
from storyforge.bl.sets import cookie_shop
from storyforge.bl.sets.cookie_shop import *
from storyforge.bl.characters import *


def build(story):
    scene = story.scene; T, D, END = story.T, story.D, story.END
    S = cookie_shop.build(scene)
    spin, bgn, BASE_E = S["spin"], S["world_bg"], S["light_energy"]

    # make room in front of the door: slide table 2 and its chairs to the right
    for o in scene.collection.all_objects:
        if o.parent is None and (o.name.startswith(("Table_2", "Chair_2")) or o.name in ("Table_Plate_1", "Table_Cookie_1")):
            o.location.x += 1.7

    pip_actor = story.cast("pip"); rosie_actor = story.cast("rosie")       # looks come from "cast" in story.json
    pip, pip_head, pip_arm = pip_actor.root, pip_actor.head, pip_actor.arms
    rosie, rosie_arm = rosie_actor.root, rosie_actor.arms
    for line in ("p1", "p2"): pip_actor.say(line, nod=False)                # mouths move with the voices
    rosie_actor.say("r1", nod=False)
    pip_actor.express(T["n3"] + 2.0, "surprised"); pip_actor.express(T["r1"], "neutral")
    pip_actor.express(T["n5"] + 1.2, "happy"); rosie_actor.express(T["r1"], "happy")

    # door on a hinge
    hinge = empty("Door_Hinge", (2.26, 0.1, 0))
    for n in ("Door", "Door_Glass", "Door_Knob", "Open_Text"):
        o = get(n); mw = o.matrix_world.copy(); o.parent = hinge; o.matrix_parent_inverse = hinge.matrix_world.inverted()

    # ---------------------------------------------------------------- action
    tn1, tn2, tn3, tn4, tr1, tp1, tn5, tp2, tn6 = (T[k] for k in ("n1", "n2", "n3", "n4", "r1", "p1", "n5", "p2", "n6"))
    WIN = (-1.0, -1.05, 0)          # where Pip peeks in
    MEET_P = (-0.85, -1.6, 0); MEET_R = (0.4, -1.6, 0)

    # Pip
    loc(pip, 0, (-11.5, -1.7, 0)); rot(pip, 0, 90)
    loc(pip, tn2 - 0.4, (-11.5, -1.7, 0)); loc(pip, tn2 + D["n2"] + 0.3, (-1.0, -1.7, 0)); rot(pip, tn2 + D["n2"] + 0.3, 90)
    rot(pip, tn3 + 1.0, 180); loc(pip, tn3 + 0.3, (-1.0, -1.7, 0)); loc(pip, tn3 + 1.8, WIN)
    loc(pip, tr1 + 0.3, WIN); rot(pip, tr1 + 0.3, 180)
    rot(pip, tr1 + 1.3, 60); loc(pip, tr1 + 1.9, MEET_P)
    loc(pip, tp1 - 0.05, MEET_P)
    for k in range(5):                                   # happy hops while Pip talks
        tt = tp1 + 0.1 + k * 0.44
        loc(pip, tt, MEET_P); loc(pip, tt + 0.22, (MEET_P[0], MEET_P[1], 0.14))
    loc(pip, tp1 + 2.35, MEET_P)
    rot(pip, tp2 - 0.1, 60); rot(pip, tp2 + 1.3, 420)        # joyful spin
    loc(pip, tp2 - 0.1, MEET_P); loc(pip, tp2 + 0.6, (MEET_P[0], MEET_P[1], 0.22)); loc(pip, tp2 + 1.3, MEET_P)
    loc(pip, tn6 + 0.2, MEET_P); rot(pip, tn6 + 0.2, 420)
    loc(pip, tn6 + 1.6, (-0.75, -1.9, 0)); rot(pip, tn6 + 1.6, 360)
    # Pip head: looks around, tilts at the window
    rot(pip_head, 0, 0, 1)
    wiggle(pip_head, tn2 + 0.5, tn2 + D["n2"], 9, 1.3, axis=2)
    wiggle(pip_head, tn3 + 2.0, tn4 + 2.4, 14, 1.9, axis=1)
    wiggle(pip_head, tn6 + 2.0, END, 10, 1.6, axis=1)
    # Pip arms: reach for the cookie, wave at the end
    for a in pip_arm.values(): rot(a, tp1 + 2.0, -25, 0)
    rot(pip_arm["L"], tp1 + 2.8, -95, 0); rot(pip_arm["R"], tp1 + 2.8, -95, 0)
    rot(pip_arm["L"], tp2 - 0.2, -95, 0); rot(pip_arm["R"], tp2 - 0.2, -95, 0)
    rot(pip_arm["L"], tp2 + 0.5, -170, 0); rot(pip_arm["R"], tp2 + 0.5, -170, 0)
    rot(pip_arm["L"], tn6 + 0.5, -25, 0); rot(pip_arm["R"], tn6 + 0.5, -170, 0)
    wiggle(pip_arm["R"], tn6 + 1.8, END, 22, 0.7, axis=1)

    # Rosie
    loc(rosie, 0, (1.2, 2.75, 0.02)); rot(rosie, 0, 0)
    loc(rosie, tn4, (1.2, 2.75, 0.02)); loc(rosie, tn4 + 2.4, (1.75, 0.9, 0.02)); rot(rosie, tn4 + 2.4, 0)
    loc(rosie, tn4 + 3.2, (1.75, 0.9, 0.02)); loc(rosie, tr1 + 0.4, (1.7, -0.9, 0)); rot(rosie, tr1 + 0.4, 0)
    loc(rosie, tr1 + 2.0, MEET_R); rot(rosie, tr1 + 2.0, -60)
    loc(rosie, tn6 + 0.2, MEET_R); rot(rosie, tn6 + 0.2, -60)
    loc(rosie, tn6 + 1.6, (0.35, -1.9, 0)); rot(rosie, tn6 + 1.6, 0)
    rot(rosie_arm["R"], 0, -72, 0)                                       # carrying the cookie
    rot(rosie_arm["R"], tp1 + 2.0, -72, 0); rot(rosie_arm["R"], tp1 + 2.8, -100, 0)
    rot(rosie_arm["R"], tn5 + 0.6, -100, 0); rot(rosie_arm["R"], tn5 + 1.4, 0, 0)
    rot(rosie_arm["L"], tn6 + 1.0, 0, 0); rot(rosie_arm["L"], tn6 + 1.8, -165, 0)
    wiggle(rosie_arm["L"], tn6 + 1.9, END, 20, 0.8, axis=1, base=12)
    # door swings open, then closes
    rot(hinge, tn4 + 2.3, 0); rot(hinge, tn4 + 3.3, 105); rot(hinge, tr1 + 1.2, 105); rot(hinge, tr1 + 2.4, 0)

    # the gift cookie: carried by Rosie, handed to Pip, eaten
    gift = make_cookie("Gift_Cookie", 0.15, 0.045, 12, rosie)
    carry = Vector((-0.21, -0.36, 0.90))
    rz = Matrix.Rotation(math.radians(-60), 4, 'Z'); mw = Matrix.Translation(MEET_R) @ rz
    give = mw.inverted() @ Vector((MEET_P[0] + 0.27, MEET_P[1] - 0.15, 0.50))
    loc(gift, 0, carry); loc(gift, tp1 + 2.0, carry); loc(gift, tp1 + 2.9, give)
    scl(gift, tn5 + 0.9, 1.0); scl(gift, tn5 + 1.15, 0.72); scl(gift, tn5 + 1.9, 0.72); scl(gift, tn5 + 2.2, 0.0)
    rot(gift, tp1 + 2.0, 0, 0); rot(gift, tp1 + 2.9, 55, 0)
    # hearts pop out when Pip takes a bite
    for k in range(4):
        h = heart(f"Heart_{k}"); x = MEET_P[0] + (-0.25 + 0.17 * k); t0 = tn5 + 1.2 + 0.28 * k
        h.rotation_euler = (0, 0, math.radians(20))
        loc(h, t0, (x, MEET_P[1] - 0.1, 1.05)); scl(h, t0 - 0.05, 0.0); scl(h, t0 + 0.35, 1.0 + 0.2 * (k % 2))
        loc(h, t0 + 2.4, (x + 0.15 * (k - 1.5), MEET_P[1] - 0.1, 2.3)); scl(h, t0 + 1.9, 1.0); scl(h, t0 + 2.4, 0.0)

    # every light in the shop begins to glow, and evening falls
    g0, g1 = tn5 + 2.3, tn5 + 4.6
    for n, e in BASE_E.items():
        d = get(n).data; keyval(d, "energy", g0, e); keyval(d, "energy", g1, e * 3.2)
    sund = get("Sun").data; keyval(sund, "energy", g0, 1.5); keyval(sund, "energy", g1 + 1.5, 0.22)
    keyval(bgn.inputs["Strength"], "default_value", g0, 0.7); keyval(bgn.inputs["Strength"], "default_value", g1 + 1.5, 0.22)
    for m_, a, b in ((BULB, 5, 40), (SIGNTXT, 1.2, 6), (mat_get("Pip_Eye"), 9, 16)):
        s = bsdf(m_).inputs["Emission Strength"]; keyval(s, "default_value", g0, a); keyval(s, "default_value", g1, b)

    # rooftop cookie keeps spinning for the whole film
    spin.animation_data_clear()
    spin.rotation_euler = (0, 0, 0); spin.keyframe_insert("rotation_euler", index=2, frame=1)
    spin.rotation_euler = (0, 0, math.radians(72 * END)); spin.keyframe_insert("rotation_euler", index=2, frame=F(END))
    for fc in fcurves(spin):
        for kp in fc.keyframe_points: kp.interpolation = 'LINEAR'


    # ---- cameras (cut with timeline markers)


    for mk in list(scene.timeline_markers): scene.timeline_markers.remove(mk)
    c1 = camera("Cam1_Establish", 32, 0, [(0, (-9, -19, 8.5)), (tn2 - 0.3, (-3.5, -13.5, 3.0))], [(0, (0, 0.3, 2.9))])
    c2 = camera("Cam2_PipArrives", 35, tn2 - 0.3, [(tn2 - 0.3, (-4.6, -9.0, 1.5)), (tn3, (-3.6, -8.2, 1.4))],
                [(tn2 - 0.3, (-7.5, -1.7, 1.2)), (tn3, (-1.0, -1.7, 1.3))])
    c3 = camera("Cam3_AtWindow", 40, tn3 + 0.4, [(tn3 + 0.4, (1.4, -4.4, 1.5)), (tn4, (0.9, -3.6, 1.2))], [(tn3 + 0.4, (-1.0, -0.9, 0.95))])
    c4 = camera("Cam4_RosieSees", 28, tn4, [(tn4, (-0.2, 1.3, 1.95)), (tn4 + 2.6, (-0.5, 1.25, 1.9))], [(tn4, (-1.0, -1.0, 0.85))])
    c5 = camera("Cam5_Meeting", 35, tn4 + 2.3, [(tn4 + 2.3, (0.9, -6.6, 1.5)), (tp1, (0.1, -5.4, 1.25)), (tn5, (-0.1, -5.0, 1.2))],
                [(tn4 + 2.3, (0.8, -0.6, 1.15)), (tp1, (-0.2, -1.6, 0.9))])
    c6 = camera("Cam6_TheBite", 50, tn5 - 0.2, [(tn5 - 0.2, (-0.3, -4.3, 1.0)), (tn5 + 2.3, (-0.5, -3.9, 1.0))], [(tn5 - 0.2, (-0.55, -1.6, 0.75))])
    c7 = camera("Cam7_Glow", 32, tn5 + 2.3, [(tn5 + 2.3, (1.5, -8.0, 1.8)), (tn6, (0.6, -9.5, 2.3)), (END, (-1.0, -15.5, 4.6))],
                [(tn5 + 2.3, (0, -0.5, 1.9)), (END, (0, 0.2, 2.8))])
    scene.camera = c1
