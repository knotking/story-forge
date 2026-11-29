"""Luna and the Lost Kitten - a girl meets a kitten in the park. Shows walking, talking, looking and expressions."""
from storyforge.bl.kit import *
from storyforge.bl.sets import park


def build(story):
    scene = story.scene; T, D, END = story.T, story.D, story.END
    park.build(scene)
    luna = story.cast("luna"); miso = story.cast("miso")
    STOP = (-0.6, -1.3); CAT_OUT = (1.7, 0.4); CAT_NEAR = (0.25, -1.85)

    # n1: Luna strolls in along the path
    luna.place(0, (-8.5, -1.7), facing=90)
    luna.walk_to(T["n1"] - 0.6, T["n1"] + D["n1"] + 0.3, STOP)
    # n2: she stops and listens, then looks toward the bench
    luna.express(T["n2"] + 1.0, "surprised"); luna.look_at(T["n2"] + 1.2, (2.6, 1.6))
    # c1: the kitten hops out from behind the bench
    miso.place(0, (3.4, 2.4), facing=-120)
    miso.walk_to(T["c1"] - 0.4, T["c1"] + D["c1"] + 0.5, CAT_OUT); miso.say("c1"); miso.jump(T["c1"], 0.12, 0.3)
    luna.look_ahead(T["c1"] + 0.2); luna.face_to(T["c1"] + 0.2, CAT_OUT)
    # l1: Luna greets it
    luna.express(T["l1"], "happy"); luna.say("l1"); luna.wave(T["l1"] + 0.2, T["l1"] + 1.6)
    # n3: the kitten pads over and rubs against her leg
    miso.walk_to(T["n3"], T["n3"] + D["n3"] - 0.6, CAT_NEAR, face_after=90)
    luna.look_ahead(T["n3"] + 0.8); luna.face_to(T["n3"] + 0.8, CAT_NEAR, 0.6); luna.nod(T["n3"] + D["n3"] - 0.5, 1)
    # l2: she promises to help
    luna.say("l2"); luna.nod(T["l2"] + D["l2"] - 0.3, 2)
    # n4: off they go together
    luna.walk_to(T["n4"] + 0.3, END + 1.0, (9.5, -1.9))
    miso.walk_to(T["n4"] + 0.6, END + 1.0, (9.0, -1.2))

    camera("Cam1_Park", 32, 0, [(0, (-3.5, -11, 3.2)), (T["n2"], (-1.5, -8.5, 1.6))], [(0, (-5, -1.5, 0.9)), (T["n2"], (-0.6, -1.3, 0.75))])
    camera("Cam2_Luna", 55, T["n2"] + 0.8, [(T["n2"] + 0.8, (-1.9, -4.6, 1.0)), (T["c1"], (-1.6, -4.2, 0.95))], [(T["n2"] + 0.8, (-0.6, -1.3, 0.85))])
    camera("Cam3_Kitten", 50, T["c1"] - 0.5, [(T["c1"] - 0.5, (0.4, -2.2, 0.45)), (T["l1"], (0.6, -1.9, 0.4))], [(T["c1"] - 0.5, (2.2, 0.9, 0.3)), (T["l1"], (1.7, 0.4, 0.28))])
    camera("Cam4_Hello", 50, T["l1"], [(T["l1"], (2.5, 1.3, 0.8)), (T["n3"], (2.3, 1.1, 0.8))], [(T["l1"], (-0.5, -1.3, 0.72))])
    camera("Cam5_Together", 40, T["n3"], [(T["n3"], (1.6, -5.2, 0.9)), (T["n4"], (0.6, -4.4, 0.8))], [(T["n3"], (0.3, -0.6, 0.5)), (T["n3"] + 2.5, (-0.4, -1.2, 0.6))])
    camera("Cam6_Away", 32, T["n4"] + 0.2, [(T["n4"] + 0.2, (1.5, -8.5, 1.5)), (END, (0, -12, 3.6))], [(T["n4"] + 0.2, (0.5, -1.4, 0.7)), (END, (4.5, -1.2, 1.0))])
