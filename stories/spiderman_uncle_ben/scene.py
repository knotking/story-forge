"""Spider-Man and Uncle Ben - young Peter tells his uncle about his powers in the park at dusk, and gets some advice."""
from storyforge.bl.kit import *
from storyforge.bl.sets import park


def build(story):
    scene = story.scene; T, D, END = story.T, story.D, story.END
    park.build(scene, time="evening")
    peter = story.cast("peter"); ben = story.cast("ben")
    PETE = (-0.7, -1.0); BEN = (0.9, -0.8)

    # n1: Ben waits on the lawn; Peter runs in along the path
    ben.place(0, BEN, facing=0); ben.look_at(T["n1"] + 1.5, (-5, -1.5)); ben.face_to(T["n1"] + 2.2, PETE, 0.6)
    peter.place(0, (-7.0, -1.7), facing=90); peter.express(0, "happy")
    peter.walk_to(T["n1"] + 0.6, T["n1"] + D["n1"] + 0.2, PETE, face_after=90)
    ben.look_ahead(T["n1"] + D["n1"]); ben.express(T["n1"] + D["n1"] - 0.5, "happy")
    # p1: Peter bursts out with his news
    peter.jump(T["p1"], 0.2, 0.4); peter.say("p1")
    peter.raise_arm(T["p1"] + 1.8, "R"); peter.raise_arm(T["p1"] + 2.1, "L")
    peter.lower_arm(T["p1"] + D["p1"] - 0.1, "R"); peter.lower_arm(T["p1"] + D["p1"] - 0.1, "L")
    ben.express(T["p1"] + 1.6, "surprised")
    # b1: Ben believes him, and asks a question
    ben.express(T["b1"], "happy"); ben.say("b1"); ben.nod(T["b1"] + 0.3, 1); ben.express(T["b1"] + 2.0, "neutral")
    # p2: Peter is not sure
    peter.express(T["p2"], "neutral"); peter.say("p2"); peter.look_at(T["p2"] + 0.1, (-1.5, -4)); peter.look_ahead(T["p2"] + 1.3)
    peter.express(T["p2"] + 1.4, "happy")
    # b2: the lesson
    ben.shake(T["b2"] - 0.5, 1); ben.say("b2"); ben.raise_arm(T["b2"] + 1.6, "R", 60); ben.lower_arm(T["b2"] + D["b2"] + 0.2, "R")
    peter.express(T["b2"] + 1.0, "surprised")
    # p3: Peter promises
    peter.express(T["p3"], "neutral"); peter.say("p3"); peter.nod(T["p3"] + D["p3"] - 0.4, 2); peter.express(T["p3"] + 1.5, "happy")
    ben.express(T["p3"] + 1.5, "happy"); ben.nod(T["p3"] + D["p3"] + 0.1, 1)
    # n2: they turn to the camera; Peter jumps for joy and waves
    peter.face(T["n2"] + 0.3, 0); ben.face(T["n2"] + 0.5, 0)
    peter.jump(T["n2"] + 1.2, 0.35, 0.5); peter.wave(T["n2"] + 2.0, END); ben.look_at(T["n2"] + 1.4, PETE)

    PH = (PETE[0], PETE[1], 1.05); BH = (BEN[0], BEN[1], 1.5)                 # head heights
    camera("Cam1_Park", 32, 0, [(0, (-3.5, -10, 3.0)), (T["p1"], (-0.5, -7.5, 1.6))], [(0, (-4.5, -1.5, 0.9)), (T["p1"], (0.1, -0.9, 1.0))])
    camera("Cam2_Peter", 50, T["p1"] - 0.3, [(T["p1"] - 0.3, (3.3, -2.4, 1.6)), (T["b1"], (3.0, -2.2, 1.5))], [(T["p1"] - 0.3, PH)])
    camera("Cam3_Ben", 50, T["b1"] - 0.2, [(T["b1"] - 0.2, (-2.9, -2.6, 1.3)), (T["p2"], (-2.7, -2.4, 1.3))], [(T["b1"] - 0.2, BH)])
    camera("Cam4_Peter_Close", 70, T["p2"] - 0.2, [(T["p2"] - 0.2, (2.6, -3.0, 1.2)), (T["b2"], (2.5, -2.8, 1.2))], [(T["p2"] - 0.2, PH)])
    camera("Cam5_Ben_Close", 70, T["b2"] - 0.6, [(T["b2"] - 0.6, (-2.6, -3.2, 1.5)), (T["p3"], (-2.0, -2.7, 1.5))], [(T["b2"] - 0.6, BH)])
    camera("Cam6_Promise", 55, T["p3"] - 0.2, [(T["p3"] - 0.2, (3.2, -2.0, 1.5)), (T["n2"], (2.9, -1.9, 1.4))], [(T["p3"] - 0.2, PH)])
    camera("Cam7_Hero", 35, T["n2"] + 0.2, [(T["n2"] + 0.2, (0.1, -5.0, 1.1)), (END, (0.1, -8.5, 2.4))], [(T["n2"] + 0.2, (0.1, -0.9, 1.0)), (END, (0.1, -0.9, 1.3))])
