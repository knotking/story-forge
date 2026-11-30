"""The Christmas Chess Board Dance-Off - chess pieces come alive on Christmas Eve and dance instead of fighting."""
import random
from storyforge.bl.kit import *
from storyforge.bl.sets import stage

SQ = 1.2                                    # one board square, metres; the board spans -4.8 to 4.8


def chess_board():
    light = bmesh.new(); dark = bmesh.new()
    for i in range(8):
        for j in range(8):
            x = -4.8 + i * SQ; y = -4.8 + j * SQ
            add_box(light if (i + j) % 2 else dark, (x, x + SQ), (y, y + SQ), (0.0, 0.012))
    obj("Board_Light", light, mat("Board_Light", (0.93, 0.90, 0.82), 0, 0.35))
    obj("Board_Dark", dark, mat("Board_Dark", (0.10, 0.07, 0.06), 0, 0.3))
    rim = bmesh.new()
    add_box(rim, (-5.1, 5.1), (-5.1, -4.8), (0, 0.06)); add_box(rim, (-5.1, 5.1), (4.8, 5.1), (0, 0.06))
    add_box(rim, (-5.1, -4.8), (-4.8, 4.8), (0, 0.06)); add_box(rim, (4.8, 5.1), (-4.8, 4.8), (0, 0.06))
    m = mat("Board_Rim", (1.0, 0.78, 0.25), 0.6, 0.3, emit=0.05)
    obj("Board_Rim", rim, m)
    return m


def christmas_tree(x, y):
    rnd = random.Random(7); bm = bmesh.new(); tiers = 4
    add_cyl(bm, (x, y, 0.5), 0.35, 1.0, mi=1)
    for k in range(tiers):
        r = 2.6 - k * 0.55; z = 1.0 + k * 1.15
        add_cyl(bm, (x, y, z + 0.8), r, 1.6, r2=0.15, seg=24, mi=0)
    obj("Xmas_Tree", bm, [mat("Tree_Green", (0.05, 0.32, 0.12), 0, 0.8), mat("Tree_Trunk", (0.30, 0.18, 0.08), 0, 0.8)])
    cols = [(1.0, 0.1, 0.1), (1.0, 0.8, 0.1), (0.2, 0.5, 1.0), (1.0, 1.0, 1.0)]
    for c, col in enumerate(cols):
        b = bmesh.new()
        for k in range(tiers):
            r = 2.6 - k * 0.55; z = 1.0 + k * 1.15
            for n in range(7):
                a = rnd.uniform(0, 6.283); f = rnd.uniform(0.15, 0.9)       # f: 0 = tier bottom, 1 = tip
                rr = (r - (r - 0.15) * f) + 0.03
                add_ball(b, (x + rr * math.cos(a), y + rr * math.sin(a), z + 1.6 * f), (0.11, 0.11, 0.11))
        obj(f"Tree_Baubles_{c}", b, mat(f"Bauble_{c}", col, 0.2, 0.25, emit=2.5))
    s = bmesh.new(); add_ball(s, (x, y, 6.35), (0.32, 0.12, 0.32)); add_ball(s, (x, y, 6.35), (0.14, 0.14, 0.5))
    obj("Tree_Star", s, mat("Tree_Star", (1.0, 0.85, 0.2), 0.3, 0.3, emit=6.0))


def gift(name, x, y, size, col, ribbon=(1.0, 0.85, 0.2)):
    bm = bmesh.new(); h = size / 2
    add_box(bm, (x - h, x + h), (y - h, y + h), (0, size), 0)
    add_box(bm, (x - 0.08 * size, x + 0.08 * size), (y - h - 0.01, y + h + 0.01), (0, size + 0.01), 1)
    add_box(bm, (x - h - 0.01, x + h + 0.01), (y - 0.08 * size, y + 0.08 * size), (0, size + 0.01), 1)
    add_ball(bm, (x, y, size + 0.1 * size), (0.2 * size, 0.2 * size, 0.12 * size), 1)
    obj(name, bm, [mat(name + "_Paper", col, 0, 0.5), mat(name + "_Ribbon", ribbon, 0.3, 0.3)])


def snow(end):
    rnd = random.Random(3); bm = bmesh.new()
    for _ in range(420):                     # only behind and beside the board, so no flake drifts past a close-up
        x, y = rnd.uniform(-13, 13), rnd.uniform(-6, 12)
        if abs(x) < 6.5 and y < 5.2: continue
        add_ball(bm, (x, y, rnd.uniform(0.6, 12)), (0.035, 0.035, 0.035), seg=6)
    o = obj("Snowfall", bm, mat("Snow", (1, 1, 1), 0, 0.6, emit=1.5))
    loc(o, 0, (0, 0, 2.0)); loc(o, end + 1, (0.8, 0, -1.5))


def build(story):
    scene = story.scene; T, D, END = story.T, story.D, story.END
    stage.build(scene, floor=(0.86, 0.90, 0.98), horizon=(0.10, 0.10, 0.28), sky=(0.01, 0.02, 0.09))
    rim = chess_board(); christmas_tree(0, 7.6); snow(END)
    gift("Gift_Red", -3.4, 6.6, 1.3, (0.80, 0.08, 0.10)); gift("Gift_Green", 3.3, 6.5, 1.1, (0.08, 0.50, 0.20))
    gift("Gift_Blue", -1.9, 5.9, 0.7, (0.15, 0.30, 0.80), (1, 1, 1)); gift("Gift_Gold", 2.0, 5.9, 0.6, (0.95, 0.75, 0.15), (0.8, 0.1, 0.1))

    wk = story.cast("wking"); bk = story.cast("bking"); wq = story.cast("wqueen"); bq = story.cast("bqueen"); pip = story.cast("pip")
    WK_FIGHT = (-0.9, -0.6); BK_FIGHT = (0.9, -0.6); PIP_MID = (0.0, -1.5)
    WK_DANCE = (-1.8, -0.2); BK_DANCE = (1.8, -0.2); WQ_DANCE = (-3.4, 1.4); BQ_DANCE = (3.4, 1.4)

    # n1: the pieces stand frozen on their squares while the board starts to glow
    wk.place(0, (-3.0, 0.6), facing=90); wq.place(0, (-3.0, 3.0), facing=90)
    bk.place(0, (3.0, 0.6), facing=-90); bq.place(0, (3.0, 3.0), facing=-90)
    pip.place(0, (0.6, 1.8), facing=0)
    es = bsdf(rim).inputs["Emission Strength"]
    keyval(es, "default_value", 0, 0.05); keyval(es, "default_value", T["n1"] + 2.0, 0.05)
    keyval(es, "default_value", T["n1"] + D["n1"], 5.0)

    # n2: one by one they wake up, then the kings march to the middle
    for k, a in enumerate((pip, wq, bq, wk, bk)):
        t = T["n2"] + 0.25 * k
        a.express(t, "surprised"); a.jump(t, 0.18, 0.4); a.express(t + 1.0, "neutral")
    pip.look_at(T["n2"] + 1.2, (-3, 0.6)); pip.look_at(T["n2"] + 2.2, (3, 0.6))
    wk.express(T["n2"] + 2.4, "angry"); bk.express(T["n2"] + 2.4, "angry")
    wk.walk_to(T["n2"] + 1.9, T["wk"] - 0.2, WK_FIGHT, face_after=90)
    bk.walk_to(T["n2"] + 1.9, T["wk"] - 0.2, BK_FIGHT, face_after=-90)
    wq.face_to(T["n2"] + 2.0, WK_FIGHT); bq.face_to(T["n2"] + 2.0, BK_FIGHT)

    # wk: the White King claims the board
    wk.say("wk"); wk.point_at(T["wk"] + 0.2, T["wk"] + D["wk"], BK_FIGHT)
    # bk: the Black King squares up
    bk.say("bk"); bk.raise_arm(T["bk"] + 0.3, "R"); bk.lower_arm(T["bk"] + D["bk"] - 0.2, "R"); wk.shake(T["bk"] + 1.0, 2)

    # p1: the little pawn runs in between them
    pip.look_ahead(T["bk"]); pip.express(T["bk"], "surprised")
    pip.walk_to(T["bk"] + 0.2, T["p1"] - 0.1, PIP_MID, face_after=0)
    pip.say("p1"); pip.raise_arm(T["p1"], "R"); pip.raise_arm(T["p1"], "L")
    pip.lower_arm(T["p1"] + 1.4, "R"); pip.lower_arm(T["p1"] + 1.4, "L")
    pip.express(T["p1"] + 1.6, "happy"); pip.jump(T["p1"] + D["p1"] - 0.5, 0.2, 0.4)
    for a in (wk, bk):
        a.express(T["p1"] + 0.2, "surprised"); a.look_at(T["p1"] + 0.2, PIP_MID)

    # n3: everyone lines up facing the front and dances
    t0 = T["n3"]; t1 = T["n3"] + D["n3"]
    for a in (wk, bk): a.look_ahead(t0); a.express(t0 + 0.3, "happy")
    wk.walk_to(t0 + 0.1, t0 + 1.2, WK_DANCE, face_after=0); bk.walk_to(t0 + 0.1, t0 + 1.2, BK_DANCE, face_after=0)
    wq.walk_to(t0 + 0.1, t0 + 1.8, WQ_DANCE, face_after=0); bq.walk_to(t0 + 0.1, t0 + 1.8, BQ_DANCE, face_after=0)
    wq.express(t0 + 1.0, "happy"); bq.express(t0 + 1.0, "happy")
    pip.dance(t0 + 0.6, t1); wk.dance(t0 + 1.4, t1); bk.dance(t0 + 1.4, t1); wq.dance(t0 + 2.0, t1); bq.dance(t0 + 2.0, t1)

    # bk2: the kings make friends
    wk.face_to(T["bk2"] - 0.3, BK_DANCE); bk.face_to(T["bk2"] - 0.3, WK_DANCE)
    bk.say("bk2"); bk.wave(T["bk2"] + D["bk2"] - 1.6, T["bk2"] + D["bk2"]); wk.nod(T["bk2"] + 1.6, 2)
    wq.clap(T["bk2"] + 1.0, T["bk2"] + D["bk2"]); bq.clap(T["bk2"] + 1.0, T["bk2"] + D["bk2"]); pip.clap(T["bk2"] + 1.0, T["bk2"] + D["bk2"])

    def bounce(a, t0, t1, step=0.6):
        t = t0
        while t < t1 - 0.4: a.jump(t, 0.1, 0.4); t += step

    # s01 to s30: the Christmas sing-along, about two minutes. Each line has one singer (who faces the front and
    # gestures) while the others do that line's dance move. The group takes a new formation for each carol.
    cast = {"pip": pip, "wking": wk, "bking": bk, "wqueen": wq, "bqueen": bq}
    SINGERS = ("pip wking wqueen bqueen bking pip wking bking "                        # Jingle Bells
               "wqueen bqueen wking bking pip wqueen bqueen pip "                      # Deck the Halls
               "wking bking wqueen bqueen "                                            # O Christmas Tree
               "pip bking wking wqueen bqueen pip wking bking wqueen pip").split()     # We Wish You a Merry Christmas
    FORMS = {8: {"pip": (0, -1.5), "wking": (-1.5, -0.6), "bking": (1.5, -0.6), "wqueen": (-3.0, 0.3), "bqueen": (3.0, 0.3)},     # a V
             16: {"pip": (0, -1.5), "wking": (-1.6, 0.4), "bking": (1.6, 0.4), "wqueen": (-3.0, -0.8), "bqueen": (3.0, -0.8)},   # a half circle
             20: {"pip": (0, -0.9), "wking": (-1.6, -0.4), "bking": (1.6, -0.4), "wqueen": (-3.2, -0.4), "bqueen": (3.2, -0.4)}}  # one line
    wk.face(T["s01"] - 0.4, 0); bk.face(T["s01"] - 0.4, 0)
    for i, who in enumerate(SINGERS):
        lid = f"s{i + 1:02d}"; s = T[lid]; e = s + D[lid]
        for name, a in cast.items():
            go = s + 0.1
            if i in FORMS and math.dist(a.pos, FORMS[i][name]) > 0.05:
                a.walk_to(s, s + 1.6, FORMS[i][name], face_after=0); go = s + 1.9
            if name == who: a.say(lid)
            if e - go < 1.3: continue                               # too short for a move
            if name == who:                                         # the singer gestures while singing
                if i % 2: a.wave(go, e - 0.1)
                else:
                    a.raise_arm(go, "R"); a.raise_arm(go, "L"); a.lower_arm(e - 0.3, "R"); a.lower_arm(e - 0.3, "L")
                bounce(a, go + 0.2, e - 0.3)
            elif i % 4 == 0: a.clap(go, e); bounce(a, go + 0.3, e)              # clap and bounce
            elif i % 4 == 1:                                                    # twirl on the spot
                third = (e - go - 0.1) / 3
                for k in range(3): a.face(go + k * third, a.facing + 120, third)
            elif i % 4 == 2: a.dance(go, e)                                     # side-to-side dance
            else:                                                               # arms up and jump
                a.raise_arm(go, "R"); a.raise_arm(go, "L"); bounce(a, go + 0.3, e - 0.3, 0.5)
                a.lower_arm(e - 0.3, "R"); a.lower_arm(e - 0.3, "L")
        # the shot: a wide view every fourth line, otherwise a close view of the singer
        a = cast[who]; x, y = a.pos; small = who == "pip"; side = 1 if x >= 0 else -1
        if i % 4 == 3:
            camera(f"CamS{i + 1:02d}_Wide", 30, s - 0.15, [(s - 0.15, (-1.5 * side, -8.6, 1.5)), (e + 0.3, (0, -7.6, 1.3))], [(s - 0.15, (0, 0, 1.15))])
        else:
            d = 3.6 if small else 4.4; h = 1.0 if small else 1.4
            camera(f"CamS{i + 1:02d}_{who}", 45, s - 0.15, [(s - 0.15, (x + 0.7 * side, y - d, h + 0.1)), (e + 0.3, (x + 0.4 * side, y - d + 0.5, h + 0.05))],
                   [(s - 0.15, (x, y, h - 0.1))])

    # n4: a ring dance round little Pip until morning
    s = T["n4"]; CX, CY, R = 0.0, 0.2, 2.6
    ring = lambda deg: (CX + R * math.cos(math.radians(deg)), CY + R * math.sin(math.radians(deg)))
    pip.walk_to(s + 0.1, s + 1.5, (CX, CY), face_after=0); pip.dance(s + 1.7, END + 1.0)
    step = (END + 0.8 - (s + 1.8)) / 3
    for a, deg in ((wq, 150), (wk, 215), (bk, 325), (bq, 30)):
        a.walk_to(s + 0.1, s + 1.8, ring(deg))
        for k in range(3): a.walk_to(s + 1.8 + k * step, s + 1.8 + (k + 1) * step, ring(deg + 60 * (k + 1)))

    camera("Cam1_Board", 30, 0, [(0, (0, -15, 7.5)), (T["n2"], (0, -11.5, 4.2))], [(0, (0, 1.5, 1.6))])
    camera("Cam2_Awake", 32, T["n2"], [(T["n2"], (-1.2, -8.5, 1.7)), (T["wk"], (0, -6.0, 1.5))], [(T["n2"], (0, 1.0, 1.1)), (T["wk"], (0, -0.4, 1.2))])
    camera("Cam3_WhiteKing", 50, T["wk"], [(T["wk"], (2.5, -2.3, 1.65)), (T["bk"], (2.3, -2.0, 1.6))], [(T["wk"], (-0.9, -0.6, 1.4))])
    camera("Cam4_BlackKing", 50, T["bk"], [(T["bk"], (-2.5, -2.3, 1.65)), (T["p1"], (-2.3, -2.0, 1.6))], [(T["bk"], (0.9, -0.6, 1.4))])
    camera("Cam5_Pip", 40, T["p1"] - 0.6, [(T["p1"] - 0.6, (0.3, -5.6, 1.1)), (T["n3"], (0, -4.8, 1.0))], [(T["p1"] - 0.6, (0, -1.2, 1.0))])
    camera("Cam6_Dance", 30, T["n3"], [(T["n3"], (0, -8.5, 1.3)), (T["n3"] + D["n3"] / 2, (0, -7.0, 1.1))], [(T["n3"], (0, 0, 1.2))])
    mid = T["n3"] + D["n3"] / 2
    camera("Cam7_DanceSide", 35, mid, [(mid, (-5.2, -5.0, 1.2)), (T["bk2"], (-3.2, -6.0, 1.4))], [(mid, (0.2, 0, 1.1))])
    camera("Cam8_Friends", 50, T["bk2"] - 0.2, [(T["bk2"] - 0.2, (0.3, -2.6, 1.55)), (T["s01"], (0.4, -2.3, 1.5))], [(T["bk2"] - 0.2, (1.8, -0.2, 1.4))])
    camera("Cam9_Morning", 30, T["n4"], [(T["n4"], (0, -9.0, 3.6)), (END, (0, -14, 7.0))], [(T["n4"], (0, 0.5, 1.2)), (END, (0, 1.5, 1.8))])
