"""LeRobot, the Singing Chess Champion - a little robot sings his way through a chess game with Grandpa."""
from storyforge.bl.kit import *
from storyforge.bl.sets import stage

TOP = 0.50                       # table top height
SQ = 0.07                        # one chess square
ROBO = (-0.66, 0.0)              # where LeRobot plays from (facing +X)
GRAN = (0.95, 0.0)               # where Grandpa sits (facing -X)


def square(col, row):
    """Centre of a board square: col 0..7 runs from LeRobot's side to Grandpa's, row 0..7 from the camera side back."""
    return ((col - 3.5) * SQ, (row - 3.5) * SQ, TOP + 0.012)


def furniture():
    wood = wood_mat("Chess_Wood", (0.50, 0.30, 0.14), (0.36, 0.20, 0.09))
    bm = bmesh.new(); add_cyl(bm, (0, 0, 0.006), 2.6, 0.012, seg=64); obj("Rug", bm, mat("Rug", "#c8553d", 0, 0.95))
    bm = bmesh.new(); add_cyl(bm, (0, 0, 0.014), 2.1, 0.006, seg=64); obj("Rug_Inner", bm, mat("Rug_Inner", "#f2cc8f", 0, 0.95))
    bm = bmesh.new()
    add_cyl(bm, (0, 0, TOP - 0.02), 0.46, 0.04, seg=48); add_cyl(bm, (0, 0, TOP / 2 - 0.02), 0.06, TOP - 0.04, seg=20)
    add_cyl(bm, (0, 0, 0.03), 0.26, 0.04, seg=32); obj("Chess_Table", bm, wood)
    bm = bmesh.new()
    add_cyl(bm, (GRAN[0] + 0.08, 0, 0.43), 0.21, 0.04, seg=32)
    for dx, dy in ((-0.13, -0.13), (0.13, -0.13), (-0.13, 0.13), (0.13, 0.13)): add_cyl(bm, (GRAN[0] + 0.08 + dx, dy, 0.205), 0.022, 0.41, seg=10)
    obj("Stool", bm, wood)
    light_m = mat("Board_Light", "#f3e6c8", 0, 0.4); dark_m = mat("Board_Dark", "#3d6b57", 0, 0.4)
    bm = bmesh.new(); add_box(bm, (-4.3 * SQ, 4.3 * SQ), (-4.3 * SQ, 4.3 * SQ), (TOP, TOP + 0.008), 2)
    for c in range(8):
        for r in range(8):
            x, y, _ = square(c, r); add_box(bm, (x - SQ / 2, x + SQ / 2), (y - SQ / 2, y + SQ / 2), (TOP + 0.008, TOP + 0.012), (c + r) % 2)
    obj("Chess_Board", bm, [light_m, dark_m, mat("Board_Edge", "#5a3a1c", 0, 0.5)])


def piece(name, col, row, colour, tall=0.085, crown=None):
    """A simple chess piece whose origin is its base, so it can be carried and tipped over."""
    bm = bmesh.new()
    add_cyl(bm, (0, 0, 0.008), 0.024, 0.016, seg=16); add_cyl(bm, (0, 0, tall / 2), 0.02, tall, r2=0.009, seg=16)
    add_ball(bm, (0, 0, tall), (0.017, 0.017, 0.017), seg=12)
    if crown == "king": add_box(bm, (-0.004, 0.004), (-0.004, 0.004), (tall, tall + 0.04), 1); add_box(bm, (-0.004, 0.004), (-0.014, 0.014), (tall + 0.022, tall + 0.03), 1)
    if crown == "knight": add_ball(bm, (0.012, 0, tall + 0.004), (0.022, 0.011, 0.012), 1, seg=10); add_ball(bm, (-0.004, 0, tall + 0.02), (0.006, 0.006, 0.014), 1, seg=8)
    o = obj(name, bm, [mat("Piece_" + colour, "#f7f3e8" if colour == "white" else "#2b2b33", 0.1, 0.3), mat("Piece_Gold", "#ffc93c", 0.6, 0.3)], True)
    o.location = square(col, row)
    return o


def note(k, t, start, colour):
    """A music note that pops out at second t, floats up and fades away."""
    bm = bmesh.new(); add_ball(bm, (0, 0, 0), (0.055, 0.03, 0.042), seg=12); add_box(bm, (0.04, 0.055), (-0.008, 0.008), (0, 0.19))
    add_box(bm, (0.055, 0.12), (-0.008, 0.008), (0.14, 0.19))
    o = obj(f"Note_{k}", bm, mat("Note_" + colour, colour, 0, 0.4, 2.5), True)
    drift = 0.35 * math.sin(k * 2.1); x, y, z = start
    scl(o, 0, 0); scl(o, max(0.02, t - 0.05), 0); scl(o, t + 0.2, 1); scl(o, t + 1.3, 1); scl(o, t + 1.6, 0)
    loc(o, t, (x, y, z)); loc(o, t + 0.8, (x + drift, y, z + 0.45)); loc(o, t + 1.6, (x - drift * 0.4, y, z + 0.95))
    rot(o, t, -18, 1); rot(o, t + 0.8, 18, 1); rot(o, t + 1.6, -12, 1)


def build(story):
    scene = story.scene; T, D, END = story.T, story.D, story.END
    stage.build(scene, floor=(0.93, 0.84, 0.68), horizon=(1.0, 0.86, 0.70), sky=(0.38, 0.62, 0.95))
    furniture()
    bot = story.cast("lerobot"); gran = story.cast("grandpa")

    knight = piece("White_Knight", 0, 0, "white", 0.09, "knight")
    for k, (c, r) in enumerate(((0, 3), (1, 2), (1, 5), (2, 4), (0, 6), (3, 6))): piece(f"White_{k}", c, r, "white", 0.065 if c else 0.085)
    king = piece("Black_King", 6, 1, "black", 0.10, "king")
    for k, (c, r) in enumerate(((7, 3), (6, 4), (6, 6), (5, 5), (7, 6), (4, 2))): piece(f"Black_{k}", c, r, "black", 0.065 if c < 7 else 0.085)

    notes = []                                                        # (second, where) for every sung note
    def sing(t0, t1, x=ROBO[0]):
        t = t0
        while t < t1:
            notes.append((t, (x + 0.1, -0.25, 1.38))); t += 0.5

    # n1: LeRobot rolls in humming; Grandpa is already at the board and waves him over
    gran.place(0, GRAN, facing=-90); gran.sit(0, 0.45, 0.1)
    roll0, roll1 = T["n1"] - 0.6, T["n1"] + D["n1"] - 0.4
    bot.place(0, (-6.0, 0.0), facing=90); bot.express(0.1, "happy"); bot.walk_to(roll0, roll1, ROBO, face_after=90)
    for k in range(4):
        f = (k + 1.2) / 5.5; notes.append((roll0 + f * (roll1 - roll0), (-6.0 + f * (ROBO[0] + 6.0) - 0.25, -0.25, 1.38)))
    gran.look_at(T["n1"] + 1.0, (-4, -1.5)); gran.wave(T["n1"] + 1.6, T["n1"] + 3.6, "L"); gran.look_ahead(T["n1"] + D["n1"] - 0.5)
    # g1: "Your move... and no singing this time!"
    gran.say("g1"); gran.point_at(T["g1"] + 0.1, T["g1"] + 1.3, arm="L"); gran.shake(T["g1"] + 2.0, 2)
    bot.nod(T["g1"] + 1.2, 1)
    # r1: he sings anyway
    bot.say("r1"); bot.raise_arm(T["r1"], "L"); bot.lower_arm(T["r1"] + D["r1"] - 0.2, "L"); sing(T["r1"] + 0.1, T["r1"] + D["r1"])
    gran.express(T["r1"] + 0.6, "surprised")
    # n2: he picks up his knight and dances it across the board
    grab, drop = T["n2"] + 0.6, T["n2"] + 2.3
    bot.hold(grab, knight, "R"); rot(bot.arms["R"], grab + 0.7, -100, 0)
    for k in range(4): rot(bot.root, grab + 0.5 + k * 0.3, 90 + (12 if k % 2 else -12)); bot.jump(grab + 0.5 + k * 0.3, 0.06, 0.28)
    rot(bot.root, drop, 90); bot.release(drop, knight, at=square(2, 1))
    gran.express(T["n2"], "neutral"); gran.look_at(T["n2"] + 1.0, (ROBO[0], -1.2))
    # r2: the winning song, and the black king topples
    def settle(t):                                                    # hold the pose until t so the dance starts crisply
        for arm in bot.arms.values(): rot(arm, t, bot.arm_rest, 0)
        rot(bot.root, t, 90)
    settle(T["r2"]); bot.say("r2"); bot.dance(T["r2"] + 0.1, T["r2"] + D["r2"]); sing(T["r2"] + 0.1, T["r2"] + D["r2"])
    fall = T["r2"] + D["r2"] * 0.62
    rot(king, fall, 0, 0); rot(king, fall + 0.35, 82, 0)
    gran.look_ahead(fall); gran.express(fall + 0.2, "surprised")
    # g2: Grandpa cannot believe it, then laughs
    gran.say("g2"); gran.raise_arm(T["g2"] + 1.0, "L"); gran.raise_arm(T["g2"] + 1.0, "R"); gran.lower_arm(T["g2"] + 2.0, "L"); gran.lower_arm(T["g2"] + 2.0, "R")
    gran.express(T["g2"] + 2.2, "happy"); bot.nod(T["g2"] + 2.6, 2)
    # n3: they celebrate together
    gran.clap(T["n3"] + 0.3, T["n3"] + 3.4); gran.nod(T["n3"] + 3.6, 2)
    settle(T["n3"] + 0.3); bot.dance(T["n3"] + 0.4, END - 0.3); sing(T["n3"] + 0.4, END - 1.2)
    colours = ("#ff5d8f", "#ffd23f", "#3fcbe1", "#7ae582")
    for k, (t, where) in enumerate(notes): note(k, t, where, colours[k % 4])

    camera("Cam1_Arrive", 32, 0, [(0, (-2.6, -7.5, 2.3)), (T["g1"], (-0.4, -5.2, 1.4))], [(0, (-2.6, 0, 0.8)), (T["g1"], (0.1, 0, 0.75))])
    camera("Cam2_Grandpa", 50, T["g1"], [(T["g1"], (-2.0, -1.7, 1.25)), (T["r1"], (-1.8, -1.6, 1.2))], [(T["g1"], (0.8, 0, 0.98))])
    camera("Cam3_Sing", 45, T["r1"] - 0.2, [(T["r1"] - 0.2, (1.5, -2.6, 1.0)), (T["n2"], (1.3, -2.3, 1.0))], [(T["r1"] - 0.2, (-0.6, 0, 1.0))])
    camera("Cam4_Knight", 45, T["n2"], [(T["n2"], (0.75, -1.9, 1.15)), (T["r2"], (0.55, -1.6, 1.05))], [(T["n2"], (-0.35, -0.1, 0.72))])
    camera("Cam5_Checkmate", 38, T["r2"], [(T["r2"], (1.7, -2.9, 1.15)), (T["g2"], (1.4, -2.5, 1.1))], [(T["r2"], (-0.35, 0, 0.9))])
    camera("Cam6_OhMy", 50, T["g2"], [(T["g2"], (-1.9, -1.9, 1.2)), (T["n3"], (-1.7, -1.7, 1.15))], [(T["g2"], (0.8, 0, 0.98))])
    camera("Cam7_Together", 35, T["n3"], [(T["n3"], (0.1, -4.4, 1.2)), (END, (0.1, -7.0, 2.2))], [(T["n3"], (0.1, 0, 0.85)), (END, (0.1, 0, 0.95))])
