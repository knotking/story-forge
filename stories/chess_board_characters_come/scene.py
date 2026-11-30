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
    H, PERIOD = 12.0, 9.0                    # the flakes fall H metres every PERIOD seconds, then the loop repeats unseen
    for _ in range(700):                     # everywhere except the strip in front where the cameras stand
        x, y, z = rnd.uniform(-14, 14), rnd.uniform(-7, 13), rnd.uniform(0, H)
        if abs(x) < 6.5 and y < -1.2: continue
        r = rnd.uniform(0.02, 0.04)
        add_ball(bm, (x, y, z), (r, r, r), seg=6); add_ball(bm, (x, y, z + H), (r, r, r), seg=6)     # a second copy above keeps the fall seamless
    o = obj("Snowfall", bm, mat("Snow", (1, 1, 1), 0, 0.6, emit=1.5))
    t = 0.0
    while t < end + 1:
        o.location = (0, 0, 0); o.keyframe_insert("location", frame=F(t))
        o.location = (0, 0, -H); o.keyframe_insert("location", frame=F(t + PERIOD) - 1)
        t += PERIOD
    for fc in fcurves(o):
        for kp in fc.keyframe_points: kp.interpolation = 'LINEAR'


def build(story):
    scene = story.scene; T, D, END = story.T, story.D, story.END
    # Night: a near-black sky, dim blue moonlight, a softer key light on the faces, stars, a moon and a warm glow from the tree.
    h = stage.build(scene, floor=(0.86, 0.90, 0.98), horizon=(0.015, 0.02, 0.07), sky=(0.0, 0.003, 0.02))
    h["sun"].data.energy = 0.22; h["sun"].data.color = (0.55, 0.68, 1.0)
    h["key"].data.energy = 190; h["key"].data.color = (1.0, 0.88, 0.74)
    h["rim"].data.energy = 220; h["rim"].data.color = (0.45, 0.6, 1.0)
    rnd = random.Random(11); sb = bmesh.new()
    for _ in range(320):
        az = rnd.uniform(0.15, 2.99); el = rnd.uniform(0.07, 0.75); r = rnd.uniform(0.07, 0.17)       # a dome behind and above the tree
        add_ball(sb, (75 * math.cos(az) * math.cos(el), 75 * math.sin(az) * math.cos(el), 75 * math.sin(el)), (r, r, r), seg=6)
    obj("Stars", sb, mat("Stars", (1.0, 0.97, 0.88), 0, 0.5, emit=6.0))
    mb = bmesh.new(); add_ball(mb, (-24, 66, 30), (3.2, 3.2, 3.2), seg=24); obj("Moon", mb, mat("Moon", (1.0, 0.97, 0.85), 0, 0.6, emit=3.0))
    glow = bpy.data.lights.new("Tree_Glow", 'POINT'); glow.energy = 900; glow.color = (1.0, 0.72, 0.4); glow.shadow_soft_size = 1.5
    link(bpy.data.objects.new("Tree_Glow", glow)).location = (0, 4.6, 3.0)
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
    santa = story.cast("santa"); santa.place(0, (0.0, 4.6), facing=0)      # Santa waits under the tree
    SANTA_SPOT = (0.0, -2.3); PIP_SPOT = (-0.8, -1.5)
    # five more pieces: a second pawn, two bishops and two knights. They are the backing dancers (they do not sing).
    BACK = {"pop": (0.0, 1.2), "wbishop": (-4.2, 2.8), "wknight": (-2.2, 2.8), "bknight": (2.2, 2.8), "bbishop": (4.2, 2.8)}
    extras = {name: story.cast(name) for name in BACK}
    for name, xy, facing in (("pop", (-0.6, 3.0), 0), ("wbishop", (-4.2, 2.0), 90), ("wknight", (-1.8, 3.4), 90),
                             ("bknight", (1.8, 3.4), -90), ("bbishop", (4.2, 2.0), -90)):
        extras[name].place(0, xy, facing=facing)
    es = bsdf(rim).inputs["Emission Strength"]
    keyval(es, "default_value", 0, 0.05); keyval(es, "default_value", T["n1"] + 2.0, 0.05)
    keyval(es, "default_value", T["n1"] + D["n1"], 5.0)

    # n2: one by one they wake up, then the kings march to the middle
    for k, a in enumerate((pip, wq, bq, wk, bk, *extras.values())):
        t = T["n2"] + (0.25 * k if k < 5 else 0.3 + 0.25 * (k - 5))
        a.express(t, "surprised"); a.jump(t, 0.18, 0.4); a.express(t + 1.0, "neutral")
    pip.look_at(T["n2"] + 1.2, (-3, 0.6)); pip.look_at(T["n2"] + 2.2, (3, 0.6))
    wk.express(T["n2"] + 2.4, "angry"); bk.express(T["n2"] + 2.4, "angry")
    # the joke: kings can only move one square at a time, so they stomp forward one square, stop, glare, and go again
    ta = T["n2"] + 1.9; seg = (T["wk"] - 0.3 - ta) / 3
    for king, sx in ((wk, -1), (bk, 1)):
        for k, (x, y) in enumerate(((2.3, 0.2), (1.6, -0.2), (0.9, -0.6))):
            t0 = ta + k * seg + (0.15 if sx > 0 else 0.0)                      # the Black King is always a beat behind
            king.walk_to(t0, t0 + seg * 0.5, (sx * x, y), face_after=90 * -sx)
            king.jump(t0 + seg * 0.62, 0.12, 0.3)                              # a grumpy little stomp on each square
    wq.face_to(T["n2"] + 2.0, WK_FIGHT); bq.face_to(T["n2"] + 2.0, BK_FIGHT)

    # wk: the White King claims the board
    wk.say("wk"); wk.point_at(T["wk"] + 0.2, T["wk"] + D["wk"], BK_FIGHT)
    # bk: the Black King squares up
    bk.say("bk"); bk.raise_arm(T["bk"] + 0.3, "R"); bk.lower_arm(T["bk"] + D["bk"] - 0.2, "R"); wk.shake(T["bk"] + 1.0, 2)

    # p1: Santa, the peacemaker, strides out from under the tree and steps between the kings
    santa.express(T["wk"] + 1.0, "surprised")
    santa.walk_to(T["wk"] + 1.2, T["p1"] - 0.1, PIP_MID, face_after=0)
    santa.say("p1"); santa.raise_arm(T["p1"], "R"); santa.raise_arm(T["p1"], "L")
    santa.lower_arm(T["p1"] + 2.4, "R"); santa.lower_arm(T["p1"] + 2.4, "L")
    santa.express(T["p1"] + 2.6, "happy"); santa.jump(T["p1"] + D["p1"] - 0.5, 0.2, 0.4)
    pip.look_ahead(T["bk"]); pip.express(T["bk"], "surprised"); pip.express(T["p1"] + 2.0, "happy")
    pip.clap(T["p1"] + D["p1"] - 2.2, T["p1"] + D["p1"] - 0.2)
    for a in (wk, bk):                                                         # Santa's booming "Ho ho ho!" makes both kings jump out of their skins
        a.express(T["p1"] + 0.2, "surprised"); a.jump(T["p1"] + 0.25, 0.4, 0.5); a.look_at(T["p1"] + 0.2, PIP_MID)
        a.shake(T["p1"] + D["p1"] - 1.6, 2)                                     # and they shake their heads fast at the mention of coal

    # n3: everyone lines up facing the front and dances
    t0 = T["n3"]; t1 = T["n3"] + D["n3"]
    for a in (wk, bk): a.look_ahead(t0); a.express(t0 + 0.3, "happy")
    wk.walk_to(t0 + 0.1, t0 + 1.2, WK_DANCE, face_after=0); bk.walk_to(t0 + 0.1, t0 + 1.2, BK_DANCE, face_after=0)
    wq.walk_to(t0 + 0.1, t0 + 1.8, WQ_DANCE, face_after=0); bq.walk_to(t0 + 0.1, t0 + 1.8, BQ_DANCE, face_after=0)
    wq.express(t0 + 1.0, "happy"); bq.express(t0 + 1.0, "happy")
    for name, a in extras.items():
        a.express(t0 + 0.5, "happy"); a.walk_to(t0 + 0.1, t0 + 2.0, BACK[name], face_after=0); a.dance(t0 + 2.4, t1)
        a.clap(T["bk2"] + 1.0, T["bk2"] + D["bk2"])
    santa.walk_to(t0 + 0.1, t0 + 0.8, SANTA_SPOT, face_after=0); santa.dance(t0 + 1.1, T["s01"] - 0.2)     # Santa starts first and never stops
    pip.walk_to(t0 + 0.1, t0 + 2.6, PIP_SPOT, face_after=0); pip.dance(t0 + 3.0, t1); wk.dance(t0 + 1.4, t1); bk.dance(t0 + 1.4, t1); wq.dance(t0 + 2.0, t1); bq.dance(t0 + 2.0, t1)

    # bk2: the kings make friends
    wk.face_to(T["bk2"] - 0.3, BK_DANCE); bk.face_to(T["bk2"] - 0.3, WK_DANCE)
    bk.say("bk2"); bk.wave(T["bk2"] + D["bk2"] - 1.6, T["bk2"] + D["bk2"]); wk.nod(T["bk2"] + 1.6, 2)
    wq.clap(T["bk2"] + 1.0, T["bk2"] + D["bk2"]); bq.clap(T["bk2"] + 1.0, T["bk2"] + D["bk2"]); pip.clap(T["bk2"] + 1.0, T["bk2"] + D["bk2"])

    def bounce(a, t0, t1, step=0.6):
        t = t0
        while t < t1 - 0.4: a.jump(t, 0.1, 0.4); t += step

    # s01 to s30: the Christmas sing-along, about two minutes. Each line has one singer (who faces the front and
    # gestures) while the others do that line's dance move. The group takes a new formation for each carol.
    cast = {"pip": pip, "wking": wk, "bking": bk, "wqueen": wq, "bqueen": bq, "santa": santa, **extras}
    # Everyone sings, white and black taking turns (the voice of each line is set in story.json and must match this list).
    # The song is an original Latin-style Christmas number in four parts.
    SINGERS = ("pip wking wqueen bqueen bking pip santa bking "                                # verse 1: kings and queens in front
               "wknight bknight wbishop bbishop pop wknight bbishop pip "                      # verse 2: bishops, knights and pawns in front
               "santa bking wqueen bqueen "                                                    # round the tree: kings and queens in front again
               "pip bking santa wqueen bknight pop wking bqueen wbishop santa").split()        # the big finish: everybody close together
    FORMS = {8: {"pip": (-0.8, -1.3), "pop": (0.8, -1.3), "wknight": (-1.5, -0.6), "bknight": (1.5, -0.6), "wbishop": (-3.0, 0.3), "bbishop": (3.0, 0.3),
                 "wking": (-2.2, 2.8), "bking": (2.2, 2.8), "wqueen": (-4.2, 2.8), "bqueen": (4.2, 2.8)},                                   # the rows swap
             16: {"pip": (-0.8, -1.5), "pop": (0.8, -1.5), "wking": (-1.6, 0.4), "bking": (1.6, 0.4), "wqueen": (-3.0, -0.8), "bqueen": (3.0, -0.8),
                  "wknight": (-2.2, 2.8), "bknight": (2.2, 2.8), "wbishop": (-4.2, 2.8), "bbishop": (4.2, 2.8)},                            # and swap back
             20: {"pip": (-0.8, -1.3), "pop": (0.8, -1.3), "wking": (-1.6, -0.4), "bking": (1.6, -0.4), "wqueen": (-3.2, -0.4), "bqueen": (3.2, -0.4),
                  "wknight": (-2.4, 1.1), "bknight": (2.4, 1.1), "wbishop": (-4.0, 1.1), "bbishop": (4.0, 1.1)}}                            # two close rows
    wk.face(T["s01"] - 0.4, 0); bk.face(T["s01"] - 0.4, 0)
    for i, who in enumerate(SINGERS):
        lid = f"s{i + 1:02d}"; s = T[lid]; e = s + D[lid]
        for name, a in cast.items():
            go = s + 0.1
            if i in FORMS and name in FORMS[i] and math.dist(a.pos, FORMS[i][name]) > 0.05:
                to = FORMS[i][name]; far = math.dist(a.pos, to); dur = max(1.2, min(3.2, far / 1.4))
                if far > 2.0:                                       # a long walk: keep to the right, so the two rows pass without bumping
                    (x0, y0), (x1, y1) = a.pos, to; ux, uy = (x1 - x0) / far, (y1 - y0) / far
                    a.walk_to(s, s + dur / 2, ((x0 + x1) / 2 + 0.6 * uy, (y0 + y1) / 2 - 0.6 * ux)); a.walk_to(s + dur / 2, s + dur, to, face_after=0)
                else:
                    a.walk_to(s, s + dur, to, face_after=0)
                go = s + dur + 0.3
            if name == who: a.say(lid)
            if name == "santa":                                     # Santa dances through every line, even his own
                a.dance(s - 0.1, e + 0.1); continue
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
        a = cast[who]; x, y = a.pos; small = who in ("pip", "pop"); side = 1 if x >= 0 else -1; off = 0.7 if y < 0.6 else 0.0
        if i % 4 == 3:
            camera(f"CamS{i + 1:02d}_Wide", 30, s - 0.15, [(s - 0.15, (-1.5 * side, -8.6, 1.5)), (e + 0.3, (0, -7.6, 1.3))], [(s - 0.15, (0, 0, 1.15))])
        else:
            d = 3.6 if small else 4.4; h = 1.0 if small else 1.5
            camera(f"CamS{i + 1:02d}_{who}", 45, s - 0.15, [(s - 0.15, (x + off * side, y - d, h + 0.1)), (e + 0.3, (x + off * 0.6 * side, y - d + 0.5, h + 0.05))],
                   [(s - 0.15, (x, y, h - 0.1))])

    # n4: the ending. Everyone walks into one line, white next to black, with Santa in the middle (he dances until
    # the others arrive). e1: they stand upright and still, holding hands, while Santa says the last words.
    s = T["n4"]; LINE_Y, GAP = -0.6, 0.95
    ORDER = ["wbishop", "bknight", "wqueen", "bqueen", "pip", "santa", "pop", "wking", "bking", "wknight", "bbishop"]
    arrive = T["e1"] - 0.9
    for k, name in enumerate(ORDER):
        a = cast[name]; spot = ((k - 5) * (0.8 if name in ("pip", "pop") else GAP), LINE_Y)      # the pawns stand a little closer to Santa
        if name == "santa":
            a.dance(s, arrive - 1.6); a.walk_to(arrive - 1.4, arrive - 0.1, spot, face_after=0)
        else:
            a.walk_to(s + 0.1, min(arrive, s + 0.1 + max(1.5, math.dist(a.pos, spot) / 1.25)), spot, face_after=0)
        a.look_ahead(arrive); a.express(arrive, "happy")
        for n, out in (("L", -1), ("R", 1)):                       # arms a little out to the side, into the neighbour's hand
            if (k == 0 and n == "R") or (k == len(ORDER) - 1 and n == "L") or n not in a.arms: continue
            rot(a.arms[n], arrive, a.arm_tilt.get(n, 0.0), 1); rot(a.arms[n], arrive + 0.6, out * (60 if name in ("pip", "pop") else 30), 1)     # the small pawns reach up

    camera("Cam1_Board", 30, 0, [(0, (0, -15, 7.5)), (T["n2"], (0, -11.5, 4.2))], [(0, (0, 1.5, 1.6))])
    camera("Cam2_Awake", 32, T["n2"], [(T["n2"], (-1.2, -8.5, 1.7)), (T["wk"], (0, -6.0, 1.5))], [(T["n2"], (0, 1.0, 1.1)), (T["wk"], (0, -0.4, 1.2))])
    camera("Cam3_WhiteKing", 50, T["wk"], [(T["wk"], (2.5, -2.3, 1.65)), (T["bk"], (2.3, -2.0, 1.6))], [(T["wk"], (-0.9, -0.6, 1.4))])
    camera("Cam4_BlackKing", 50, T["bk"], [(T["bk"], (-2.5, -2.3, 1.65)), (T["p1"], (-2.3, -2.0, 1.6))], [(T["bk"], (0.9, -0.6, 1.4))])
    camera("Cam5_Santa", 40, T["p1"] - 0.6, [(T["p1"] - 0.6, (0.3, -6.2, 1.6)), (T["n3"], (0, -5.4, 1.55))], [(T["p1"] - 0.6, (0, -1.2, 1.45))])
    camera("Cam6_Dance", 30, T["n3"], [(T["n3"], (0, -8.5, 1.3)), (T["n3"] + D["n3"] / 2, (0, -7.0, 1.1))], [(T["n3"], (0, 0, 1.2))])
    mid = T["n3"] + D["n3"] / 2
    camera("Cam7_DanceSide", 35, mid, [(mid, (-5.2, -5.0, 1.2)), (T["bk2"], (-3.2, -6.0, 1.4))], [(mid, (0.2, 0, 1.1))])
    camera("Cam8_Friends", 50, T["bk2"] - 0.2, [(T["bk2"] - 0.2, (0.9, -2.7, 1.55)), (T["s01"], (1.0, -2.5, 1.5))], [(T["bk2"] - 0.2, (1.8, -0.2, 1.4))])
    camera("Cam9_Gather", 30, T["n4"], [(T["n4"], (0, -9.5, 3.4)), (T["e1"], (0, -10.5, 2.4))], [(T["n4"], (0, -0.3, 1.1))])
    e1 = T["e1"]; e1b = e1 + D["e1"]
    camera("Cam10_Hands", 40, e1 - 0.3, [(e1 - 0.3, (-3.6, -6.2, 1.35)), (e1b, (3.6, -6.2, 1.35))], [(e1 - 0.3, (-2.6, -0.6, 1.15)), (e1b, (2.6, -0.6, 1.15))])
    # The finale: "Merry Christmas" comes down over the line, melts away into white snow, and Santa's face appears out of the white.
    CUT = T["e2"] - 0.6; MELT = CUT - 1.2
    cam11 = camera("Cam11_Unity", 30, e1b + 0.2, [(e1b + 0.2, (0, -11.0, 1.9)), (CUT, (0, -12.0, 2.4))], [(e1b + 0.2, (0, -0.4, 1.6))])
    td = bpy.data.curves.new("Merry_Christmas", type='FONT'); td.body = "Merry Christmas"; td.size = 1.15; td.extrude = 0.06
    try: td.align_x = 'CENTER'
    except Exception: pass
    td.materials.append(mat("Merry_Text", (0.85, 0.05, 0.08), 0.1, 0.35, emit=1.2))
    text = link(bpy.data.objects.new("Merry_Christmas", td)); text.rotation_euler = (math.radians(90), 0, 0)
    loc(text, 0, (0, -1.6, 14)); loc(text, e1b + 0.4, (0, -1.6, 9.5)); loc(text, e1b + 1.8, (0, -1.6, 3.2)); loc(text, MELT, (0, -1.6, 3.2))
    scl(text, 0, 0.001); scl(text, e1b + 0.2, 0.001); scl(text, e1b + 0.4, 1.0)      # kept tiny until its moment, so it casts no shadow earlier
    scl(text, MELT, 1.0); scl(text, MELT + 0.9, 0.001)

    def white(name, parent=None, **size):                           # a white sheet whose see-through-ness can be animated
        m = mat(name, (1, 1, 1), 0, 0.9, emit=1.0, alpha=0.0); o = box(name, m=m, parent=parent, **size)
        try: o.visible_shadow = False
        except Exception: pass
        alpha = bsdf(m).inputs["Alpha"]; keyval(alpha, "default_value", 0, 0.0)
        return alpha
    a1 = white("White_Out", cam11, x=(-1.2, 1.2), y=(-0.8, 0.8), z=(-1.01, -1.0))             # in front of the wide camera: fades to white
    keyval(a1, "default_value", MELT, 0.0); keyval(a1, "default_value", CUT - 0.1, 1.0)
    cam12 = camera("Cam12_SantaFace", 60, CUT, [(CUT, (0, LINE_Y - 2.1, 1.9)), (END, (0, LINE_Y - 1.8, 1.9))], [(CUT, (0, LINE_Y, 1.86))])
    a2 = white("White_In", cam12, x=(-0.4, 0.4), y=(-0.3, 0.3), z=(-0.51, -0.5))               # in front of the close camera: clears to show Santa
    keyval(a2, "default_value", CUT - 1 / 24, 0.0); keyval(a2, "default_value", CUT, 1.0); keyval(a2, "default_value", CUT + 0.3, 1.0)
    keyval(a2, "default_value", CUT + 1.6, 0.0)
    a3 = white("White_Behind", x=(-6, 6), y=(0.6, 0.62), z=(0, 7))                             # a snowy white wall behind him for the last shot
    keyval(a3, "default_value", CUT - 1 / 24, 0.0); keyval(a3, "default_value", CUT, 1.0)
    santa.say("e2"); santa.nod(T["e2"] + D["e2"] - 0.2, 2)
