"""Counting Stars with Bolt - a sleepy boy and his robot count stars at the bedroom window, then both fall asleep."""
from storyforge.bl.kit import *
from storyforge.bl import acting
from storyforge.bl.sets import bedroom
from storyforge.bl.sets.common import light

acting.MOODS.setdefault("asleep", ((1, 1, 0.07), (0.7, 1, 0.7), -4))     # eyes shut; blinking keeps them shut


def step_down(a, t, xy, dur=0.4):
    """Hop off the window step onto the floor at xy."""
    a.place(t, a.pos); a.z0 = 0.0
    loc(a.root, t + dur * 0.5, ((a.pos[0] + xy[0]) / 2, (a.pos[1] + xy[1]) / 2, STEP + 0.08)); loc(a.root, t + dur, (xy[0], xy[1], 0.0))
    a.pos = tuple(xy)


STEP = 0.4


def build(story):
    scene = story.scene; T, D, END = story.T, story.D, story.END
    room = bedroom.build(scene)
    milo = story.cast("milo"); bolt = story.cast("bolt")
    M_WIN = (0.35, 2.45); B_WIN = (1.25, 2.45); M_FLOOR = (0.2, 1.5); B_FLOOR = (1.1, 1.5)
    M_BEDSIDE = (-1.3, 1.5); B_BED = (-1.15, 1.85)

    # a step under the window so they can both see out, and a soft glow from the night sky on their faces
    box("Star_Step", (-0.15, 1.85), (2.05, 2.95), (0, STEP), mat("Star_Step", "#2a9d8f", 0, 0.6))
    light("Star_Glow", 'AREA', (0.8, 4.6, 2.0), 90, (0.7, 0.8, 1.0), size=2.0, aim=(0.8, 2.4, 1.3))
    box("Star_Block", (0.95, 1.55), (2.15, 2.75), (STEP, STEP + 0.15), mat("Star_Block", "#e76f51", 0, 0.6))     # Bolt is shorter
    moon = get("Room_Moon"); loc(moon, 0, (0, 0, -0.55)); loc(moon, T["m2"], (0, 0, 0.05))

    # n1: both stand on the step, looking out at the sky
    milo.z0 = STEP; bolt.z0 = STEP + 0.15
    milo.place(0, M_WIN, facing=180); bolt.place(0, B_WIN, facing=180)
    milo.look_at(T["n1"] + 2.6, (-0.6, 6.0)); milo.look_at(T["n1"] + 4.4, (1.6, 6.0)); bolt.look_at(T["n1"] + 3.4, (2.2, 6.0))
    # m1: Milo points at the stars and turns to Bolt
    milo.look_ahead(T["m1"] - 0.2); bolt.look_ahead(T["m1"] - 0.2)
    milo.express(T["m1"] - 0.3, "happy"); milo.say("m1"); milo.raise_arm(T["m1"] + 0.1, "R", -125); milo.lower_arm(T["m1"] + 2.3, "R")
    milo.look_at(T["m1"] + 2.6, B_WIN); bolt.look_at(T["m1"] + 0.6, M_WIN); bolt.express(T["m1"] + 1.0, "happy")
    # b1: Bolt counts, nodding at each star
    bolt.look_ahead(T["b1"] - 0.1); bolt.say("b1", nod=False); bolt.nod(T["b1"] + D["b1"] * 0.45, 3)
    bolt.raise_arm(T["b1"] + 0.2, "L", -120); bolt.lower_arm(T["b1"] + D["b1"] + 0.2, "L")
    milo.look_ahead(T["b1"] + 0.6)
    # n2: they count on and on; Milo starts to droop
    milo.raise_arm(T["n2"] + 0.2, "R", -125); milo.lower_arm(T["n2"] + 1.6, "R"); milo.nod(T["n2"] + 0.5, 3)
    bolt.nod(T["n2"] + 0.8, 3); milo.express(T["n2"] + D["n2"] - 0.4, "neutral")
    # m2: Milo turns round, very sleepy
    milo.face(T["m2"] - 0.5, 20, 0.5); milo.say("m2"); milo.express(T["m2"] + 2.6, "sleepy", 0.5)
    milo.raise_arm(T["m2"] + 3.0, "L", -150); milo.lower_arm(T["m2"] + 4.2, "L")          # a stretch
    bolt.face(T["m2"] + 2.4, -60, 0.6); bolt.express(T["m2"] + 2.4, "neutral")
    # b2: Bolt agrees it is bedtime
    bolt.face(T["b2"] - 0.3, -25, 0.3); bolt.look_at(T["b2"], M_WIN); bolt.say("b2"); bolt.express(T["b2"] + 0.3, "sleepy", 0.5)
    milo.look_at(T["b2"] + 0.2, B_WIN); milo.nod(T["b2"] + D["b2"] - 0.5, 2)
    # n3: Milo climbs into bed, Bolt rolls over beside him and powers down
    t = T["n3"] - 0.4
    milo.look_ahead(t); step_down(milo, t, M_FLOOR); milo.walk_to(t + 0.45, t + 1.9, M_BEDSIDE); milo.face(t + 1.9, -90, 0.25)
    lie = t + 2.2
    milo.face(lie, 0, 0.3)
    loc(milo.root, lie, (*M_BEDSIDE, 0.0)); loc(milo.root, lie + 0.45, (-2.0, 1.45, 0.8)); loc(milo.root, lie + 0.9, (-2.3, 1.45, 0.7))
    rot(milo.root, lie, 0, 0); rot(milo.root, lie + 0.9, -90, 0)
    milo.express(lie + 1.0, "asleep", 0.6)
    bm = bmesh.new(); add_ball(bm, (-2.3, 1.5, 0.58), (0.45, 0.78, 0.33), seg=24)          # the blanket humps up over him
    cover = obj("Bed_Cover", bm, mat("Room_Blanket", "#d9534f", 0, 0.8), True)
    scl(cover, lie + 0.8, (1, 1, 0.55)); scl(cover, lie + 1.5, (1, 1, 1))
    bolt.look_ahead(t + 0.4); step_down(bolt, t + 0.5, B_FLOOR); bolt.walk_to(t + 1.0, t + 3.2, B_BED, face_after=-35)
    bolt.look_at(t + 3.4, (-2.3, 2.4))
    off = T["n3"] + D["n3"] - 0.6
    bolt.look_ahead(off, 0.5); bolt.express(off, "asleep", 0.8); rot(bolt.head, off + 0.3, 0, 0); rot(bolt.head, off + 1.3, 16, 0)
    for m_, a, b in (("Bolt_Eye", 9, 1.2), ("Bolt_Antenna", 6, 0.6)):
        s = bsdf(mat_get(m_)).inputs["Emission Strength"]; keyval(s, "default_value", off, a); keyval(s, "default_value", off + 1.2, b)
    # n4: the lamp goes down for the night
    lamp = room["lamp"].data; keyval(lamp, "energy", T["n4"], 160); keyval(lamp, "energy", T["n4"] + 3.0, 35)
    s = bsdf(mat_get("Room_Lamp_Shade")).inputs["Emission Strength"]; keyval(s, "default_value", T["n4"], 4.0); keyval(s, "default_value", T["n4"] + 3.0, 1.0)
    fill = room["fill"].data; keyval(fill, "energy", T["n4"], 260); keyval(fill, "energy", END, 130)

    FACES = (0.8, 2.45, 1.42)
    camera("Cam1_Room", 35, 0, [(0, (1.4, -4.2, 1.4)), (T["n1"] + 2.6, (1.0, -3.0, 1.4))], [(0, (0.4, 2.4, 1.1))])
    camera("Cam2_Window", 40, T["n1"] + 2.6, [(T["n1"] + 2.6, (0.8, 5.4, 1.7)), (T["m1"], (0.8, 5.0, 1.6))], [(T["n1"] + 2.6, FACES)])
    camera("Cam3_Milo", 55, T["m1"], [(T["m1"], (0.0, 5.0, 1.55)), (T["b1"], (0.15, 4.7, 1.5))], [(T["m1"], (0.45, 2.45, 1.4))])
    camera("Cam4_Bolt", 55, T["b1"] - 0.2, [(T["b1"] - 0.2, (1.6, 5.0, 1.45)), (T["n2"], (1.5, 4.7, 1.4))], [(T["b1"] - 0.2, (1.2, 2.45, 1.4))])
    camera("Cam5_Counting", 40, T["n2"], [(T["n2"], (0.8, 4.9, 1.5)), (T["m2"], (0.8, 5.5, 1.75))], [(T["n2"], FACES)])
    camera("Cam6_Sleepy", 50, T["m2"] - 0.6, [(T["m2"] - 0.6, (0.9, -0.9, 1.5)), (T["b2"], (0.7, -0.4, 1.45))], [(T["m2"] - 0.6, (0.5, 2.45, 1.3))])
    camera("Cam7_Bedtime", 50, T["b2"], [(T["b2"], (-0.8, 1.5, 1.5)), (T["n3"] - 0.4, (-0.7, 1.6, 1.5))], [(T["b2"], (1.1, 2.45, 1.38))])
    camera("Cam8_ToBed", 30, T["n3"] - 0.4, [(T["n3"] - 0.4, (0.6, -4.2, 2.3)), (T["n4"], (-0.6, -2.4, 2.2))], [(T["n3"] - 0.4, (-0.6, 1.6, 0.8)), (T["n4"], (-1.7, 1.7, 0.7))])
    camera("Cam9_Goodnight", 45, T["n4"], [(T["n4"], (-1.5, -0.2, 2.3)), (END, (-1.3, -0.9, 2.6))], [(T["n4"], (-1.9, 2.0, 0.75))])
