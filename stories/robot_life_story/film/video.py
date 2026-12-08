"""The Life of a Robot. One draw function per shot; every start comes from the narration (S, E, Wd in kit.py look a line up by its id
in script.json). Every date, number, product and company on screen is from ../research.md: change the two together.
The hero robot is invented; the real machines are named in plain type only and drawn as original designs of the general type."""
import da2
from da2 import *
import sfkit
from sfkit import DUR
from cast import *
from kit import *

SIMC = (88, 196, 214)


def card(numeral, title, emblem):
    def s_card(img, t, T, D): chapter_card(img, t, D, numeral, title, emblem, fade=.35)
    return s_card


def paste(img, sp, x=0, y=0): img.paste(sp, (x, y), sp)
def C(i): return S(i) - 2.6                                                 # a chapter card ends as its first line begins
def at(i, w, nth=0, lead=.25): return Wd(i, w, nth) - lead                  # a little before a word, so the picture is there as it is said


def heading(img, small, large, k=1.0, x=960, y=150, sub=None, color=AMB):
    rows = [SM(small, color, 8, 28), (large, 58, "old", CREAM)] + ([IT(sub, 34, CREAM)] if sub else [])
    plate(img, x, y + (20 if sub else 0), rows, k)


def lab(img, pt, at_, rows, k, color=CREAM):
    """A label with a leader line from the thing (pt) to the plate (at_)."""
    if k <= .01: return
    e = along(pt, at_, ease(k))
    with Pen((min(pt[0], e[0]) - 14, min(pt[1], e[1]) - 14, max(pt[0], e[0]) + 14, max(pt[1], e[1]) + 14)).on(img) as p:
        p.line([pt, e], OUT, 7); p.line([pt, e], color, 3); p.ell((pt[0] - 8, pt[1] - 8, pt[0] + 8, pt[1] + 8), color, 2.5)
    plate(img, at_[0], at_[1], rows, k, pad=18)


# ------------------------------------------------------------------ the two worlds
@static
def simfloor(hz=430, dim=1.0):
    """Simulation: a dark world with a glowing grid for a floor."""
    bg0 = "#082129"; im = vgrad([(0, "#03090c"), (hz / H, bg0), (1, "#0b2c37")]).copy(); p = Pen((0, 0, W, H)); g = mix(bg0, SIMC, .42)
    for i in range(-16, 17): p.line([(960 + i * 44, hz), (960 + i * 300, H)], g, 2)
    y, d = hz + 5.0, 7.0
    while y < H: p.line([(0, y), (W, y)], g, 2); d *= 1.33; y += d
    p.line([(0, hz), (W, hz)], SIMC, 3); paste(im, p.image()); glow(im, 960, hz, 900, "#58c4d6", .22)
    return da2._finish(im, 0, dim)


@static
def ground(sky="dawn", dim=1.0, blur=0):
    """The real world: open rough ground under a sky. Feet stand on y=838."""
    gc = "#2b241f"; im = exterior(sky=sky, hills=2, trees="bare", n_trees=3, ground=gc, clouds=3, seed=4, sun=(1560, 640) if sky == "dawn" else None).copy(); p = Pen((0, 0, W, H)); R = random.Random(11)
    for _ in range(46):
        x, y = R.random() * W, 850 + R.random() * 210; r = 8 + R.random() * 26; p.ell((x - r, y - r * .45, x + r, y + r * .45), shade(gc, .7 + R.random() * .9), 2)
    for x, w_, h_ in ((250, 150, 22), (640, 210, 30), (1010, 180, 34), (1420, 240, 26), (1760, 160, 30)):
        p.chord((x - w_ / 2, 846 - h_, x + w_ / 2, 846 + h_), 180, 360, lite(gc, 1.5), 3)
    for x in range(30, W, 61): p.line([(x, 868 + (x * 7) % 150), (x + 26, 868 + (x * 7) % 150)], lite(gc, 1.7), 3)
    paste(im, p.image()); return da2._finish(im, blur, dim)


def hero_walk(img, T, t0, t1, x0, x1, y=838, h=420, c=HERO, stumble=None, carry=False, face=1):
    """The hero walks from x0 (at t0) to x1 (at t1). stumble: the second it trips, falling to one knee. Returns where it is."""
    k = clamp((T - t0) / max(.01, t1 - t0)); x = lerp(x0, x1, k); ph = abs(x - x0) / (h * .37) * 2 * math.pi; pose = walk_pose(ph) if 0 < k < 1 else dict(STAND)
    if carry: pose.update(CARRY)
    if stumble is not None and T >= stumble:
        f = ease((T - stumble) / .42); pose = blend(pose, KNEEL, f); x += 46 * f * face; pose["lean"] += 1.6 * math.sin(T * 11) * f * clamp(1.6 - (T - stumble))
    with Pen((x - h * .8, y - h * 1.2, x + h * .95, y + 14)).on(img) as p:
        r = robot_side(p, x, y, h, pose, face, c)
        if carry: tote(p, r["hand"][0] + face * h * .06, r["hand"][1] + h * .1, h * .3, h * .19)
    return x


def sim_crowd(img, T, kind="robot", rows=4, y0=540, speed=5.5):
    """Rows of simulated copies walking in place on the grid."""
    with Pen((0, 380, W, 980)).on(img) as p:
        for r in range(rows):
            y = y0 + r * 122; n = 9 - r * 2
            for i in range(n):
                x = (i + .5) * W / n; ph = T * speed + rnd(r, i, kind) * 6.28
                if kind == "robot": robot_side(p, x, y, 120 + r * 52, walk_pose(ph), c=WIRE)
                else: dog(p, x, y, 1.5 + r * .62, ph, c=DOGW)


def faller(x, y, h, pose, fall):
    """The hero as a sprite whose corner is at (x - 1.1h, y - 1.3h), tipped forward about its feet by `fall` (0 upright, 1 flat)."""
    lay = Pen((x - h * 1.1, y - h * 1.3, x + h * 1.5, y + h * .2)); robot_side(lay, x, y, h, pose); sp = lay.image()
    if fall > 0: sp = sp.rotate(-86 * fall, resample=Image.BICUBIC, center=(h * 1.1 + h * .06, h * 1.3 - h * .1))
    return sp


# ------------------------------------------------------------------ the cold open
def s_step(img, t, T, D):
    img.paste(ground()); hero_walk(img, T, .5, Wd("c2", "stumbles"), 330, 900, stumble=Wd("c2", "stumbles"))
    k = strike(T, Wd("c2", "stumbles") + .1)
    if k > 0: flash(img, k * .25)


def s_thousand(img, t, T, D):
    img.paste(simfloor()); sim_crowd(img, T)
    n = int(1000 * ease((T - S("c3")) / (Wd("c3", "times") + .3 - S("c3"))))
    plate(img, 960, 190, [SM("WALKS IN SIMULATION", CYAN, 8, 30), BG(f"{n:,}", CREAM, 150)], pop(t, .1))
    plate(img, 960, 880, [SM("EVERY ONE OF THEM PERFECT", CREAM, 6, 30)], pop(T, at("c3", "perfectly")), pad=16)


def s_here(img, t, T, D):
    img.paste(ground()); hero_walk(img, T, -9, -8, 946, 946, stumble=-7)
    big(img, 960, 300, "JUST NEVER HERE.", 120, CREAM, pop(T, S("c4") + .05))


def s_title(img, t, T, D):
    img.paste(backdrop("#0f1a22", "#040506", glow_at=(960, 460))); k = ease(t / .35)
    big(img, 960, 390, "THE LIFE OF A ROBOT", 128, CREAM, k)
    plate(img, 960, 540, [IT("from first stumble to first job", 56, CREAM)], pop(t, .2), bg=None)
    plate(img, 960, 660, [SM("BUILD   ·   TRAIN   ·   SIM TO REAL   ·   DEPLOY", CYAN, 9, 36)], pop(t, .35), bg=None)
    plate(img, 960, 770, [IT("facts as of 8 December 2026", 34, CREAM)], pop(t, .6), bg=None)


# ------------------------------------------------------------------ I. Build
@static
def bench_base():
    im = workshop(props=(("shelf", 500, {"y": 400}), ("cabinet", 1560), ("bulb", 640, {"y": 250}), ("bulb", 1280, {"y": 250})), window=("night", 960)).copy(); p = Pen((0, 0, W, H)); wood = "#6a4a30"
    p.line([(960, 760), (960, 236)], OUT, 22); p.line([(960, 760), (960, 236)], "#4a5058", 14); p.line([(840, 240), (1080, 240)], OUT, 22); p.line([(840, 240), (1080, 240)], "#4a5058", 14)
    for x in (400, 1480): p.rect((x, 770, x + 44, 990), shade(wood, .7), 4)
    p.rect((330, 742, 1590, 782), wood, 4); p.rect((330, 782, 1590, 800), shade(wood, .7), 4)
    p.rbox((470, 706, 600, 742), 5, "#8a2c2c", 3.5); p.rect((520, 692, 550, 706), "#30343c", 3); p.rbox((1320, 716, 1470, 742), 4, "#3d6a9c", 3.5)
    for i in range(4): p.limb([(1180 + i * 26, 738), (1188 + i * 26, 690)], ("#f2b04a", "#c9ced6", "#f2b04a", "#c9ced6")[i], 7, 2.5)
    paste(im, p.image()); return im


def s_bench(img, t, T, D):
    img.paste(bench_base()); e = 1 - .7 * ease((t - .6) / (D - 1.2))
    with Pen((640, 150, 1280, 760)).on(img) as p: robot_front(p, 960, 738, 390, explode=e, chest=.15)
    figure(img, 500, 1010, 560, "lean", face=1, T=T, rim="#f2b04a"); figure(img, 1440, 1010, 540, "stand", face=-1, T=T + 1, rim="#f2b04a")


BX, BY, BH = 960, 928, 690
LBL = (("b2", "rigid", "upperL", (430, 380), "LINKS", "the rigid parts"), ("b2", "motors", "kneeR", (1500, 760), "ACTUATORS", "motors that move the joints"),
       ("b3", "joints", "elL", (410, 610), "ENCODERS", "where each joint is"), ("b3", "which", "pelvis", (430, 830), "INERTIAL UNIT", "which way is up, how it moves"),
       ("b3", "what", "visor", (1490, 250), "CAMERAS", "what is around it"), ("b4", "computer", "chest", (1510, 500), "COMPUTER", "runs the controller, many times a second"))


def s_body(img, t, T, D):
    img.paste(backdrop("#101a24", "#040506", glow_at=(960, 520))); F = front_points(BX, BY, BH)
    ka = pop(T, at("b2", "motors"), .5); blink = .5 + .5 * math.sin(T * 26) if T > at("b4", "computer") else .25
    with Pen((BX - 300, BY - BH * 1.12, BX + 300, BY + 12)).on(img) as p: robot_front(p, BX, BY, BH, chest=blink)
    if ka > 0:
        for key in ("shL", "shR", "elL", "elR", "hipL", "hipR", "kneeL", "kneeR"): glow(img, F[key][0], F[key][1], 62, AMB, ka * (.5 + .25 * math.sin(T * 3 + F[key][0])))
    for i, w, key, pos, a, b in LBL: lab(img, F[key], pos, [SM(a, AMB if a == "ACTUATORS" else CYAN, 5, 34), IT(b, 32, CREAM)], pop(T, at(i, w), .45))


PC = (("A HAND", "LEAP HAND", "Carnegie Mellon · 2023", "under $2,000", ("16 motors. Built in under four hours with a 3D printer and a screwdriver.",), "b6"),
      ("AN ARM", "SO-101", "Hugging Face · April 2025", "from about $100", ("In parts; it can be 3D-printed. Kits and built arms: $100 to about $500.",), "b7"),
      ("A DOG", "UNITREE Go2", "robot dog", "from $1,600", ("Another machine, another year: Boston Dynamics Spot, $74,500 in June 2020.",), "b8"),
      ("A HUMANOID", "UNITREE G1", "unveiled May 2024", "$16,000", ("List price then. Unitree’s page now says “from $13.5K”. Unitree H1: $90,000 base.",), "b9"))
PX = (262, 727, 1193, 1658)


@static
def pcard(i, full):
    kind, name, sub, price, foot, _ = PC[i]; w, h = 430, 730; p = Pen((0, 0, w, h)); p.rect((3, 3, w - 3, h - 3), PAPERC, 3.5)
    p.text(w / 2, 40, kind, 26, "sans-bold", (122, 42, 34), "mm", 6); p.rect((28, 66, w - 28, 316), "#16222a", 3)
    q = Pen((30, 68, w - 30, 314))
    if i == 0: hand(q, 205, 268, 1.02, .22)
    elif i == 1: q.rect((30, 286, w - 30, 314), "#4a3a2c", 3); arm(q, 170, 286, 1.55, (-20, 80, 48), .6)
    elif i == 2: q.rect((30, 290, w - 30, 314), "#22323a", 0); dog(q, 215, 290, 3.5, .9)
    else: q.rect((30, 300, w - 30, 314), "#22323a", 0); robot_front(q, 215, 300, 200, PLAIN)
    p.text(w / 2, 362, name, 44, "sans-bold", INKC); p.text(w / 2, 410, sub, 28, "serif-italic", (90, 76, 62))
    if full:
        p.line([(40, 440), (w - 40, 440)], shade(PAPERC, .7), 2); size = 76
        while text_w(price, size, "old") > w - 44: size -= 4
        p.text(w / 2, 496, price, size, "old", (122, 42, 34)); y = 566
        for f in foot:
            for l in wrap(f, 26, "serif-bold", w - 56): p.text(w / 2, y, l, 26, "serif-bold", INKC); y += 34
            y += 8
    im = p.image(); im.alpha_composite(q.image(), (30, 68)); return im


@static
def price_base():
    im = tabletop().copy(); plate(im, 960, 104, [SM("BODIES HAVE BECOME CHEAP ENOUGH TO BUY OR PRINT", CREAM, 5, 34)], 1); return im


def s_prices(img, t, T, D):
    img.paste(price_base())
    for i in range(4):
        k0 = pop(T, S("b5") + .2 + i * .45, .4); k1 = pop(T, S(PC[i][5]) + .15, .4); r = (-1.5, 1, -1, 1.5)[i]
        if k1 < 1: place(img, pcard(i, False), PX[i], 588, r, alpha=k0)
        if k1 > 0: place(img, pcard(i, True), PX[i], 588, r, shadow=0 if k1 < 1 else 10, alpha=k1)


def pcam(i, z=1.16):
    x = (-130, -60, 60, 130)[i]; return cam(z, z + .04, x, 30, x, 30)


# ------------------------------------------------------------------ II. Train
RL0, RLP = 250, 2.3                                                         # where a try starts, and how long one lasts


@static
def rl_base():
    im = backdrop("#101a24", "#040506", glow_at=(600, 560)).copy(); p = Pen((0, 0, W, H)); p.line([(110, 812), (900, 812)], OUT, 9); p.line([(110, 812), (900, 812)], (120, 140, 150), 4)
    for x in range(130, 900, 60): p.line([(x, 822), (x - 16, 842)], (70, 86, 96), 3)
    paste(im, p.image()); return im


def s_rl(img, t, T, D):
    img.paste(rl_base()); t0 = S("t2") + .3; n = max(0, int((T - t0) / RLP)); f = ((T - t0) % RLP) / RLP if T > t0 else 0; reach = min(RL0 + 150 + n * 70, 800); h = 330
    heading(img, "ONE WAY TO LEARN", "TRIAL AND ERROR", pop(t, .15), x=520, sub="reinforcement learning" if T > at("t2", "reinforcement") else None)
    x = lerp(RL0, reach, clamp(f / .55)); fall = ease((f - .55) / .16); a = 1 - ease((f - .9) / .1)
    put(img, faller(x, 810, h, walk_pose((x - RL0) / (h * .37) * 6.283) if f < .55 else walk_pose((reach - RL0) / (h * .37) * 6.283), fall), x - h * 1.1, 810 - h * 1.3, "lt", alpha=a)
    plate(img, 190, 880, [SM(f"TRY {n + 1}", CREAM, 5, 30)], pop(t, .3), pad=14)
    kr = pop(T, at("t3", "score"), .5)                                       # the reward: a score for the try
    if kr > 0:
        lvl = clamp(((reach if f >= .55 else lerp(RL0, reach, f / .55)) - RL0) / 560); bx = (990, 380, 1060, 800)
        with Pen((960, 350, 1090, 830)).on(img) as p:
            p.rbox(bx, 8, (20, 26, 30), 4); p.rbox((bx[0] + 7, bx[3] - 7 - (bx[3] - bx[1] - 14) * lvl, bx[2] - 7, bx[3] - 7), 4, GREEN, 0)
        plate(img, 1025, 310, [SM("REWARD", GREEN, 6, 34), IT("the score for a try", 30, CREAM)], kr, pad=16)
    kp = pop(T, at("t4", "neural"), .5)                                      # the policy: a neural network
    if kp > 0:
        with Pen((1220, 400, 1800, 800)).on(img) as p:
            p.rbox((1240, 420, 1780, 780), 16, (16, 24, 30), 4, (120, 140, 150)); L = [[(1330, 510 + i * 90) for i in range(3)], [(1510, 465 + i * 90) for i in range(4)], [(1690, 510 + i * 90) for i in range(3)]]
            for A, B_ in ((L[0], L[1]), (L[1], L[2])):
                for i, a_ in enumerate(A):
                    for j, b_ in enumerate(B_): p.line([a_, b_], mix((40, 60, 70), CYAN, .25 + .6 * (.5 + .5 * math.sin(T * 3 + i * 2.1 + j * 1.3))), 2.5)
            for col in L:
                for q in col: p.ell((q[0] - 17, q[1] - 17, q[0] + 17, q[1] + 17), CYAN, 3.5)
        plate(img, 1510, 330, [SM("THE POLICY", CYAN, 6, 34), IT("a neural network: senses in, a motion out", 30, CREAM)], kp, pad=16)
        arrow(img, (1230, 500), (1090, 500), CYAN, pop(T, at("t4", "motion"), .4), 7); plate(img, 1160, 448, [SM("MOTION", CYAN, 3, 24)], pop(T, at("t4", "motion"), .4), pad=10)
        arrow(img, (1090, 700), (1230, 700), GREEN, pop(T, at("t4", "adjusted"), .4), 7); plate(img, 1160, 752, [SM("ADJUST", GREEN, 3, 24)], pop(T, at("t4", "adjusted"), .4), pad=10)


def s_tries(img, t, T, D):
    img.paste(stage(cx=700, floor_y=850)); P_ = .85; f = (t % P_) / P_; fall = ease((f - .3) / .25); h = 400; x = 700
    put(img, faller(x, 850, h, walk_pose(f * 5), fall), x - h * 1.1, 850 - h * 1.3, "lt", alpha=1 - ease((f - .88) / .12))
    n = int(t * 16)
    with Pen((1080, 250, 1820, 760)).on(img) as p:
        for i in range(min(n, 160)):
            g, j = divmod(i, 5); gx = 1110 + (g % 8) * 86; gy = 280 + (g // 8) * 110
            if j < 4: p.line([(gx + j * 14, gy), (gx + j * 14 + 3, gy + 70)], CREAM, 5)
            else: p.line([(gx - 10, gy + 56), (gx + 56, gy + 14)], REDC, 5)
    plate(img, 1450, 180, [SM("TRIES", CREAM, 8, 32)], 1, pad=14)
    plate(img, 960, 890, [SM("MORE TRIES THAN A REAL MACHINE COULD SURVIVE", CREAM, 5, 32)], pop(t, .5), pad=16)


def s_simworld(img, t, T, D):
    img.paste(simfloor()); sim_crowd(img, T)
    plate(img, 960, 190, [SM("SIMULATION", CYAN, 12, 60), IT("a physics world inside a computer", 40, CREAM)], pop(t, .1))
    plate(img, 960, 880, [SM("THOUSANDS OF COPIES OF THE ROBOT, ALL AT ONCE", CREAM, 5, 32)], pop(T, at("t5", "thousands")), pad=16)


def s_minutes(img, t, T, D):
    img.paste(simfloor()); sim_crowd(img, T, "dog", y0=600, rows=3, speed=8)
    plate(img, 960, 120, [SM("“LEARNING TO WALK IN MINUTES”  ·  2021", CYAN, 4, 34), IT("Rudin, Hoeller, Reist, Hutter  ·  ETH Zurich and NVIDIA", 32, CREAM)], pop(t, .15))
    plate(img, 520, 360, [("UNDER 4 MINUTES", 72, "old", CREAM), IT("a walking policy for flat ground", 36, CREAM)], pop(T, at("t6", "under")))
    plate(img, 1420, 360, [("20 MINUTES", 72, "old", CREAM), IT("for rough terrain", 36, CREAM)], pop(T, at("t6", "under") + 1.5))
    plate(img, 960, 900, [SM("THOUSANDS OF SIMULATED ANYmal ROBOTS ON ONE GRAPHICS CARD  ·  THEN RUN ON THE REAL ROBOT", CREAM, 2, 26)], pop(T, at("t6", "graphics")), pad=14)


TY = 760                                                                    # the table top in the teleoperation shots
UP_, DOWN_ = (5, 70, 40), (25, 95, 45)


def arm_pose(T, lag=0.0):
    k = .5 - .5 * math.cos((T - lag) * 1.7); k = ease(k); return tuple(lerp(a, b, k) for a, b in zip(UP_, DOWN_)), k


@static
def teleop_base():
    im = room(wall="#b88a52", pattern="stripes", floor="#6a4a30", rug=None, window=("day", 960), props=[("bookshelf", 400), ("lamp", 1600)]).copy(); p = Pen((0, 0, W, H)); wood = "#7a5a38"
    for x in (560, 1480): p.rect((x, TY + 30, x + 40, 1000), shade(wood, .7), 4)
    p.rect((480, TY, 1600, TY + 34), wood, 4)
    p.line([(1500, TY), (1470, TY - 150)], OUT, 8); p.line([(1500, TY), (1530, TY - 150)], OUT, 8); p.rbox((1440, TY - 210, 1560, TY - 140), 8, "#30343c", 4); p.ell((1418, TY - 196, 1452, TY - 156), "#58c4d6", 4)
    p.rbox((1085, TY - 42, 1127, TY), 4, "#d8423a", 3.5)
    paste(im, p.image()); return im


def s_teleop(img, t, T, D):
    img.paste(teleop_base()); a, k = arm_pose(T); b, kb = arm_pose(T, .22)
    figure(img, 640, 1040, 600, "lean", face=1, T=T)
    with Pen((640, 380, 1420, TY + 4)).on(img) as p:
        for i in range(12):
            x = 880 + i * 34; on = (int(T * 9) - i) % 12 < 3; p.line([(x, TY - 8), (x + 16, TY - 8)], AMB if on else (60, 50, 40), 5)
        arm(p, 820, TY, 2.0, a, c=LEAD, face=-1, handle=True); arm(p, 1300, TY, 2.0, b, 1 - kb, c=FOLLOW, face=-1)
    heading(img, "THE OTHER WAY TO LEARN", "COPYING PEOPLE", pop(t, .15), sub="imitation learning" if T > at("t7", "imitation") else None)
    plate(img, 480, 380, [SM("TELEOPERATION", CYAN, 6, 38), IT("a person steers the robot through a task", 34, CREAM)], pop(T, at("t8", "tele-operation", lead=.5)))


@static
def frame_card(i):
    p = Pen((0, 0, 170, 130)); p.rect((3, 3, 167, 127), "#16222a", 3.5, CREAM); q = Pen((6, 6, 164, 124)); q.rect((6, 104, 164, 124), "#4a3a2c", 0)
    arm(q, 110, 104, .62, tuple(lerp(a, b, i / 3) for a, b in zip(UP_, DOWN_)), .5, face=-1); q.rbox((44, 90, 60, 104), 2, "#d8423a", 2)
    im = p.image(); im.alpha_composite(q.image(), (6, 6)); return im


def s_learns(img, t, T, D):
    img.paste(backdrop("#1a1712", "#050404", glow_at=(520, 520), glow_c="#4a3a22"))
    for i in range(4): place(img, frame_card(i), 190 + i * 190, 400 + 8 * math.sin(T * 1.5 + i), (-3, 2, -2, 3)[i], alpha=pop(t, .1 + i * .15))
    plate(img, 475, 250, [SM("THE RECORDINGS BECOME TRAINING DATA", CREAM, 4, 30)], pop(t, .1), pad=16)
    arrow(img, (475, 500), (475, 610), AMB, pop(t, .7), 8)
    plate(img, 475, 720, [SM("THE POLICY", CYAN, 6, 40), IT("learns the same motions", 34, CREAM), IT("from camera pictures", 34, CREAM)], pop(t, .9))
    plate(img, 1380, 500, [SM("ONE RIG FOR THIS  ·  2023", AMB, 6, 30), ("ALOHA", 110, "old", CREAM), IT("Zhao and others: a two-armed teleoperation rig", 34, CREAM), IT("built from off-the-shelf parts for", 34, CREAM),
                           ("under $20,000", 86, "old", AMB), IT("its method: ACT, action chunking with transformers", 30)], pop(t, 1.3), pad=30)


@static
def pool_base():
    im = backdrop("#101a24", "#040506", glow_at=(520, 560)).copy(); p = Pen((0, 0, W, H)); p.ell((300, 370, 740, 810), (14, 40, 50), 5, SIMC)
    for i in range(22):
        a = i / 22 * 2 * math.pi; x, y = 520 + 400 * math.cos(a), 590 + 330 * math.sin(a); k = i % 3
        if k == 0: arm(p, x, y + 30, .5, (-20, 80, 48), .5)
        elif k == 1: dog(p, x, y + 26, .95, i)
        else: robot_side(p, x, y + 36, 78, walk_pose(i), c=PLAIN)
    paste(im, p.image()); return im


def s_pool(img, t, T, D):
    img.paste(pool_base())
    with Pen((120, 250, 920, 930)).on(img) as p:
        for i in range(22):
            a = i / 22 * 2 * math.pi; f = (T * .45 + rnd(i) * 1) % 1; x, y = 520 + 400 * math.cos(a) * (1 - f) * .86, 590 + 330 * math.sin(a) * (1 - f) * .86
            if f < .8: p.ell((x - 7, y - 7, x + 7, y + 7), AMB, 2)
    plate(img, 520, 590, [SM("ONE POOL", CYAN, 5, 30)], pop(t, .3), pad=12, bg=None)
    plate(img, 1380, 150, [SM("OPEN X-EMBODIMENT  ·  OCTOBER 2023", CYAN, 4, 32)], pop(t, .15))
    plate(img, 1380, 370, [("1,000,000+", 132, "old", CREAM), IT("recorded robot trajectories", 38, CREAM), IT("(a trajectory: one recorded run of a task)", 28)], pop(T, at("t9", "more")))
    plate(img, 1160, 620, [("22", 96, "old", AMB), IT("kinds of robot", 34, CREAM)], pop(T, at("t9", "twenty-two")), pad=20)
    plate(img, 1600, 620, [("21", 96, "old", AMB), IT("institutions", 34, CREAM)], pop(T, at("t9", "twenty-two") + .5), pad=20)
    plate(img, 1380, 835, [("about 50% better, on average,", 44, "serif-bold", GREEN), IT("than the same model trained on one robot’s data alone", 30, CREAM)], pop(T, E("t9") - .6), pad=18)


@static
def vla_base():
    im = backdrop("#101a24", "#040506", glow_at=(960, 560)).copy(); p = Pen((0, 0, W, H))
    p.rect((150, 290, 520, 550), "#1f2c34", 4, CREAM); p.rect((154, 480, 516, 546), "#5a4a38", 0); p.poly([(250, 480), (290, 400), (380, 400), (420, 480)], "#7fa6d8", 3.5); p.line([(310, 400), (335, 430), (360, 400)], OUT, 3.5)
    p.rbox((780, 400, 1140, 720), 22, (16, 24, 30), 5, SIMC)
    for i in range(3):
        for j in range(3): p.ell((850 + i * 90, 470 + j * 80, 890 + i * 90, 510 + j * 80), CYAN if (i + j) % 2 else (40, 80, 92), 3)
    p.rect((1330, 716, 1790, 740), "#4a3a2c", 3.5)
    paste(im, p.image())
    plate(im, 335, 255, [SM("A PICTURE", CREAM, 5, 26)], 1, pad=10, bg=None); plate(im, 335, 595, [SM("AND WORDS", CREAM, 5, 26)], 1, pad=10, bg=None)
    plate(im, 335, 668, [("“fold the shirt”", 40, "serif-italic", CREAM)], 1, pad=16); plate(im, 960, 366, [SM("THE MODEL", CYAN, 5, 26)], 1, pad=10, bg=None); plate(im, 1560, 366, [SM("MOTIONS", CREAM, 5, 26)], 1, pad=10, bg=None)
    return im


def s_vla(img, t, T, D):
    img.paste(vla_base()); a, k = arm_pose(T * 1.2)
    with Pen((1300, 380, 1800, 720)).on(img) as p: arm(p, 1620, 716, 1.8, a, 1 - k, face=-1)
    for a0, b0, d in (((540, 430), (760, 520), 0), ((540, 660), (760, 610), .2), ((1160, 560), (1310, 560), .5)): arrow(img, a0, b0, AMB, pop(t, .3 + d), 7)
    heading(img, "VISION-LANGUAGE-ACTION MODELS", "PICTURES AND WORDS IN, MOTIONS OUT", pop(t, .15))
    plate(img, 560, 862, [("pi-zero", 50, "old", CREAM), SF("Physical Intelligence  ·  31 October 2024", 32), IT("shown folding laundry", 30, CREAM)], pop(T, at("t10", "pie")), pad=16)
    plate(img, 1370, 862, [("Isaac GR00T N1", 50, "old", CREAM), SF("NVIDIA  ·  March 2025", 32), IT("an open model for humanoid robots", 30, CREAM)], pop(T, at("t10", "groot")), pad=16)


# ------------------------------------------------------------------ III. Sim to real
@static
def gap_base():
    im = simfloor().copy(); im.paste(ground().crop((1010, 0, W, H)), (1010, 0)); p = Pen((0, 0, W, H)); L = [(860, -10)]; R_ = [(1010, -10)]
    for i in range(12): L.append((860 + (18 if i % 2 else -14), i * 100 + 40)); R_.append((1010 + (-16 if i % 2 else 14), i * 100 + 70))
    p.poly(L + [(860, H + 10)] + [(1010, H + 10)] + R_[::-1], (4, 4, 6), 0); p.line(L + [(860, H + 10)], SIMC, 5); p.line(R_ + [(1010, H + 10)], OUT, 8)
    paste(im, p.image()); return im


GAPW = (("s2", "friction", "FRICTION"), ("s2", "motor", "MOTOR DELAYS"), ("s2", "sensor", "SENSOR NOISE"), ("s2", "all", "THE WEIGHT OF A CABLE"))


def s_gap(img, t, T, D):
    img.paste(gap_base()); tf = at("s3", "fail", lead=.1)
    with Pen((150, 330, 760, 860)).on(img) as p: robot_side(p, 440, 838, 400, walk_pose(T * 5.5), c=WIRE)
    hero_walk(img, T, tf - 1.6, tf, 1380, 1500, h=400, stumble=tf) if T > tf - 1.6 else hero_walk(img, T, 0, 1, 1380, 1380, h=400)
    plate(img, 440, 150, [SM("IN SIMULATION", CYAN, 8, 40)], pop(T, S("s1") + .1)); plate(img, 1480, 150, [SM("IN THE WORLD", AMB, 8, 40)], pop(T, at("s1", "world", lead=.6)))
    kg = pop(T, at("s3", "sim", lead=.5), .5)
    ko = 1 - pop(T, at("s3", "sim", lead=.9), .35)                              # the four words leave before the name arrives
    for n, (i, w, s) in enumerate(GAPW):
        plate(img, 935, 330 + n * 96, [SM(s, CREAM, 4, 32)], pop(T, at(i, w)) * ko, pad=16)
    plate(img, 935, 740, [SM("ALL A LITTLE WRONG", REDC, 6, 36)], pop(T, at("s2", "all")) * ko, pad=16)
    if T > tf + .2: cross(img, 1650, 420, 44, pop(T, tf + .2, .3))
    if kg > 0:
        plate(img, 935, 500, [SM("THE", CREAM, 8, 30), ("SIM-TO-REAL", 96, "old", CREAM), ("GAP", 120, "old", AMB)], kg, pad=30)
        arrow(img, (690, 760), (850, 760), AMB, kg, 8); arrow(img, (1180, 760), (1020, 760), AMB, kg, 8)


FLO = ("#3a6a78", "#6a5a3a", "#7a8894", "#4a6a3a", "#8a4a3a", "#5a4a7a", "#a89a6a", "#2a4a5a")


def tile(p, box, seed, T, real=False, kind="robot"):
    """One small simulated world. Its floor, slope, light, colours and the robot's load come from `seed`."""
    x0, y0, x1, y1 = box; w, h = x1 - x0, y1 - y0; r = lambda k: rnd("tile", seed, k); fy = y1 - h * .24
    if real:
        p.rect(box, "#e8b890", 0); p.poly([(x0, fy), (x1, fy), (x1, y1), (x0, y1)], "#2b241f", 0)
        for i in range(5): p.chord((x0 + w * (.1 + i * .2) - 22, fy - 9, x0 + w * (.1 + i * .2) + 22, fy + 9), 180, 360, "#4a3e34", 2)
        robot_side(p, x0 + w * .5, fy + 2, h * .62, walk_pose(T * 5.5)); p.rect(box, None, 5, AMB); return
    lightc = FLO[int(r(1) * 8)]; p.rect(box, mix("#06141a", lightc, .2 + .45 * r(2)), 0); slope = (r(3) - .5) * h * .2; flo = FLO[int(r(4) * 8)]
    F = [(x0, fy + slope), (x1, fy - slope), (x1, y1), (x0, y1)]; p.poly(F, flo, 0); tex = int(r(5) * 3)
    if tex == 0: p.inside(F, [([(x0, fy + slope + 8), (x1, fy - slope + 8), (x1, fy - slope + 15), (x0, fy + slope + 15)], lite(flo, 1.5))])
    elif tex == 1:
        for i in range(14): xx = x0 + w * rnd("d", seed, i); yy = fy + 14 + (y1 - fy - 20) * rnd("e", seed, i); p.ell((xx - 5, yy - 3, xx + 5, yy + 3), shade(flo, .6), 0)
    else: p.inside(F, [([(x0 + i * 46, y1), (x0 + i * 46 + 16, y1), (x0 + i * 46 + 56, fy - 30), (x0 + i * 46 + 40, fy - 30)], shade(flo, .72)) for i in range(-1, int(w / 46) + 1)])
    hh = h * (.52 + .16 * r(6)); xx = x0 + w * (.42 + .16 * r(9)); col = dict(WIRE, body=mix(WIRE["body"], FLO[int(r(7) * 8)], .55))
    if kind == "robot":
        m = 8 + 20 * r(8); u = hh / 100; p.rect((xx - 9 * u - m, fy - 73 * u, xx - 9 * u, fy - 73 * u + m * 1.2), (60, 70, 80), 2.5, SIMC)
        robot_side(p, xx, fy + 2, hh, walk_pose(T * (4 + 3 * r(10)) + seed[0] if isinstance(seed, tuple) else T * 5), c=col)
    else: dog(p, xx, fy + 2, hh / 62, T * 7, c=dict(DOGW, body=col["body"]))
    p.rect(box, None, 3, SIMC)


def tgrid(n=12, cols=4, x0=118, y0=196, w=400, h=200, gx=28, gy=18):
    return [(x0 + (i % cols) * (w + gx), y0 + (i // cols) * (h + gy), x0 + (i % cols) * (w + gx) + w, y0 + (i // cols) * (h + gy) + h) for i in range(n)]


def tiles(img, T, real_k=0.0, boxes=None, period=1.3, kind="robot"):
    boxes = boxes or tgrid()
    with Pen((boxes[0][0] - 8, boxes[0][1] - 8, boxes[-1][2] + 8, boxes[-1][3] + 8)).on(img) as p:
        for i, b in enumerate(boxes):
            if real_k > 0 and i == 6: tile(p, b, (i, 0), T, real=True)
            else: tile(p, b, (i, int((T + i * .41) / period)), T, kind=kind)


RW = (("friction", "FRICTION"), ("masses", "MASSES"), ("delays", "DELAYS"), ("lighting", "LIGHTING"), (None, "COLORS"))


def s_rand(img, t, T, D):
    img.paste(backdrop("#0d171d", "#040506")); kr = pop(T, at("s5", "real"), .3) if T > S("s5") else 0
    tiles(img, T, kr)
    plate(img, 960, 104, [SM("DOMAIN RANDOMIZATION", CYAN, 8, 40), IT("do not make the simulation perfect: make it varied", 34, CREAM)], pop(T, at("s4", "domain")), pad=16)
    if T > S("s5") - .2:
        if kr <= 0:
            for n, (w, s) in enumerate(RW):
                t0 = at("s5", w) if w else at("s5", "lighting") + .7; plate(img, 240 + n * 360, 884, [SM(s, AMB if T > t0 else (110, 104, 92), 5, 32)], pop(T, S("s5") - .1), pad=14)
        else:
            plate(img, 960, 884, [SM("THE REAL WORLD LOOKS LIKE ONE MORE VARIATION", AMB, 4, 32)], kr, pad=14)


def case(img, n, name, k):
    """The small title of one of the three cases."""
    plate(img, 80, 190, [SM(f"SIM TO REAL  ·  CASE {n} OF 3", AMB, 4, 24), (name, 84, "old", CREAM)], k, "lm", pad=20, align="l")


def s_dactyl(img, t, T, D):
    img.paste(stage(cx=800, floor_y=930, spread=520)); case(img, 1, "HANDS", pop(t, .1))
    with Pen((500, 250, 1100, 960)).on(img) as p: hand(p, 800, 850, 2.25, .34 + .06 * math.sin(T * 3), thing="block", spin=T * 50, wig=1)
    plate(img, 1470, 260, [SM("2018", AMB, 8, 40), ("OpenAI’s Dactyl", 60, "old", CREAM), IT("a Shadow Dexterous Hand turns a block in its fingers", 28, CREAM)], pop(T, at("h1", "dactyl", lead=.9)), pad=20)
    plate(img, 1470, 500, [SM("TRAINED ENTIRELY IN SIMULATION", CYAN, 4, 30)], pop(T, at("h1", "trained")), pad=16)
    plate(img, 1470, 740, [("about 100 years", 76, "old", CREAM), IT("of simulated experience,", 34, CREAM), IT("gathered in", 34, CREAM), ("about 50 hours", 76, "old", AMB)], pop(T, at("h1", "simulation")), pad=22)


def s_cube(img, t, T, D):
    img.paste(stage(cx=800, floor_y=930, spread=520)); case(img, 1, "HANDS", 1)
    with Pen((500, 250, 1100, 960)).on(img) as p: hand(p, 800, 850, 2.25, .34 + .06 * math.sin(T * 3), thing="cube", spin=12 * math.sin(T * 1.3), wig=1)
    plate(img, 1470, 180, [SM("OCTOBER 2019", AMB, 8, 36), IT("the same hand solves a Rubik’s Cube, one-handed", 30, CREAM)], pop(t, .15), pad=16)
    plate(img, 1470, 330, [IT("automatic domain randomization:", 30, CYAN), IT("the simulation gets harder as the policy improves", 30, CREAM)], pop(T, at("h3", "rubik's") + .8), pad=14)
    plate(img, 1470, 545, [("60%", 130, "old", CREAM), SM("SCRAMBLES NEEDING 15 TURNS", CREAM, 3, 32)], pop(T, at("h3", "sixty")), pad=20)
    plate(img, 1470, 800, [("20%", 130, "old", AMB), SM("THE HARDEST, 26 TURNS", AMB, 3, 32)], pop(T, at("h3", "twenty", 1)), pad=20)


@static
def actnet_base():
    im = backdrop("#101a24", "#040506", glow_at=(960, 600)).copy(); p = Pen((0, 0, W, H))
    p.line([(110, 800), (640, 800)], (120, 140, 150), 4); p.rect((1290, 430, 1810, 830), "#082129", 4, SIMC)
    for i in range(1, 6): p.line([(1290 + i * 87, 760), (1290 + i * 87 - (3 - i) * 30, 830)], mix("#082129", SIMC, .5), 2)
    p.line([(1290, 760), (1810, 760)], SIMC, 2.5)
    p.rbox((770, 500, 1150, 760), 18, (16, 24, 30), 4, (120, 140, 150)); L = [[(850, 580 + i * 100) for i in range(2)], [(960, 550 + i * 80) for i in range(3)], [(1070, 630)]]
    for A, B_ in ((L[0], L[1]), (L[1], L[2])):
        for a_ in A:
            for b_ in B_: p.line([a_, b_], mix((40, 60, 70), AMB, .6), 2.5)
    for col in L:
        for q in col: p.ell((q[0] - 15, q[1] - 15, q[0] + 15, q[1] + 15), AMB, 3.5)
    paste(im, p.image()); return im


def s_actnet(img, t, T, D):
    img.paste(actnet_base()); case(img, 2, "DOGS", pop(t, .1)); km = pop(T, at("d1", "measured")); kt = pop(T, at("d1", "taught")); ki = pop(T, at("d1", "inside"))
    with Pen((120, 480, 660, 820)).on(img) as p: dog(p, 380, 798, 5.6, T * 1.2, amp=.25)
    if km > 0:
        glow(img, 520, 625, 70, AMB, km * (.6 + .3 * math.sin(T * 5)))
        with Pen((150, 330, 620, 470)).on(img) as p:
            pts = [(170 + i * 7, 400 - 40 * math.sin(i * .25 + T * 2) * math.exp(-((i % 32) / 14.0))) for i in range(int(62 * km))]
            if len(pts) > 1: p.line(pts, AMB, 4)
        plate(img, 380, 290, [SM("THE REAL MOTORS, MEASURED", AMB, 4, 28)], km, pad=14)
    arrow(img, (660, 630), (760, 630), AMB, kt, 8); arrow(img, (1160, 630), (1280, 630), AMB, ki, 8)
    plate(img, 960, 420, [SM("AN “ACTUATOR NET”", AMB, 4, 30), IT("a small neural network", 30, CREAM), IT("that imitates the motor", 30, CREAM)], kt, pad=14)
    if ki > 0:
        with Pen((1300, 440, 1800, 780)).on(img) as p: dog(p, 1550, 760, 4.6, T * 7, c=DOGW)
        plate(img, 1550, 370, [SM("INSIDE THE SIMULATOR", CYAN, 4, 28), IT("one for each of the 12 joints", 30, CREAM)], ki, pad=14)
    plate(img, 960, 890, [SM("ANYmal  ·  ETH ZURICH  ·  2019", CREAM, 4, 30), IT("Hwangbo and others, Science Robotics: the policy trained there ran on the real robot", 28, CREAM)], pop(t, .5), pad=14)


@static
def snow_base():
    gc = "#b9c4d2"; im = exterior(sky="storm", hills=2, trees="pine", n_trees=7, ground=gc, clouds=4, seed=9).copy(); p = Pen((0, 0, W, H)); R = random.Random(5)
    for x, w_ in ((300, 380), (900, 520), (1500, 420)): p.blob([(x - w_ / 2, 880), (x - w_ / 4, 850), (x + w_ / 4, 856), (x + w_ / 2, 884), (x + w_ / 4, 930), (x - w_ / 4, 924)], "#4a382a", 3)
    for _ in range(30):
        x, y = R.random() * W, 850 + R.random() * 200; p.ell((x - 30, y - 8, x + 30, y + 8), lite(gc, 1.12), 0)
    paste(im, p.image()); return im


def s_snow(img, t, T, D):
    img.paste(snow_base()); x = lerp(400, 680, t / D)
    with Pen((x - 300, 520, x + 320, 880)).on(img) as p: dog(p, x, 858 + 4 * math.sin(T * 7), 6.2, T * 7)
    snow(img, T, n=120)
    plate(img, 1400, 230, [SM("2020", AMB, 8, 44), IT("Lee and others, Science Robotics", 32, CREAM)], pop(t, .15), pad=16)
    plate(img, 1400, 420, [SM("TRAINED ONLY IN SIMULATION", CYAN, 4, 30), IT("using only the robot’s sense of", 32, CREAM), IT("its own joints and body", 32, CREAM)], pop(T, at("d2", "trained")), pad=16)
    plate(img, 1400, 600, [SM("MUD AND SNOW IT HAD", CREAM, 3, 30), SM("NEVER MET IN TRAINING", CREAM, 3, 30)], pop(T, at("d2", "mud")), pad=14)


def s_humanoid(img, t, T, D):
    img.paste(backdrop("#101a24", "#040506", glow_at=(960, 600))); case(img, 3, "HUMANOIDS", pop(t, .1)); B = ((150, 420, 650, 760), (710, 420, 1210, 760), (1270, 420, 1770, 760))
    k = [pop(t, .3 + i * .8, .4) for i in range(3)]
    def panel(layer):
        p = Pen((140, 410, 1780, 770))
        if k[0] > 0:
            p.rect(B[0], "#082129", 0); p.poly([(150, 690), (650, 690), (650, 760), (150, 760)], mix("#082129", SIMC, .3), 0); robot_side(p, 400, 692, 230, walk_pose(T * 5.5), c=WIREP); p.rect(B[0], None, 4, SIMC)
        sp = p.image(); layer.paste(sp, (140, 410), sp)
    panel(img)
    if k[1] > 0:
        bs = [(710 + (i % 2) * 254, 420 + (i // 2) * 174, 710 + (i % 2) * 254 + 246, 420 + (i // 2) * 174 + 166) for i in range(4)]
        with Pen((700, 410, 1220, 770)).on(img) as p:
            for i, b in enumerate(bs): tile(p, b, (i + 20, int((T + i * .4) / 1.1)), T)
    if k[2] > 0:
        with Pen((1260, 410, 1780, 770)).on(img) as p:
            p.rect(B[2], "#e8b890", 0); p.poly([(1270, 690), (1770, 690), (1770, 760), (1270, 760)], "#2b241f", 0); robot_side(p, 1520, 692, 230, walk_pose(T * 5.5), c=PLAIN); p.rect(B[2], None, 5, AMB)
    for i, s in enumerate(("1  ·  LEARN IN SIMULATION", "2  ·  RANDOMIZE", "3  ·  THE REAL MACHINE")): plate(img, 400 + i * 560, 370, [SM(s, (CYAN, CYAN, AMB)[i], 3, 28)], k[i], pad=12)
    arrow(img, (655, 590), (705, 590), AMB, k[1], 8, 16); arrow(img, (1215, 590), (1265, 590), AMB, k[2], 8, 16)
    plate(img, 1200, 170, [SM("THE SAME RECIPE, NOW ON TWO LEGS", CREAM, 4, 32)], pop(t, .2), pad=16)
    plate(img, 960, 870, [IT("Small humanoids such as the Unitree G1 are sold to laboratories as platforms for it.", 34, CREAM)], pop(t, 2.6), pad=16)


def s_why(img, t, T, D):
    img.paste(ground()); ts = S("r1") + .9; hero_walk(img, T, S("r1") - .6, ts, 620, 900, stumble=ts)
    big(img, 1440, 330, "WHY?", 220, CREAM, pop(T, at("r1", "why", lead=.1)))


def s_floor(img, t, T, D):
    img.paste(gap_base())
    with Pen((150, 330, 760, 860)).on(img) as p: robot_side(p, 440, 838, 400, walk_pose(T * 5.5), c=WIRE)
    hero_walk(img, T, -9, -8, 1500, 1500, h=400, stumble=-7)
    plate(img, 440, 170, [SM("ITS SIMULATED FLOOR", CYAN, 6, 36), IT("always the same", 40, CREAM)], pop(t, .15)); plate(img, 1480, 170, [SM("THE REAL FLOOR", AMB, 6, 36), IT("never quite the same", 40, CREAM)], pop(t, .6))


def s_floors(img, t, T, D):
    img.paste(backdrop("#0d171d", "#040506")); tiles(img, T, period=.7)
    plate(img, 960, 104, [SM("TRAINED AGAIN, ON THOUSANDS OF DIFFERENT FLOORS", CYAN, 5, 36)], pop(t, .1), pad=16)


def s_walks(img, t, T, D):
    img.paste(ground()); hero_walk(img, T, S("r3"), S("r3") + 9.5, 380, 1500)
    plate(img, 960, 220, [("IT WALKS.", 130, "old", CREAM)], pop(t, .1), bg=None)


# ------------------------------------------------------------------ IV. LeRobot
def s_lerobot(img, t, T, D):
    img.paste(backdrop("#1a1712", "#050404", glow_at=(960, 420), glow_c="#4a3a22"))
    big(img, 960, 330, "LeRobot", 230, CREAM, pop(t, .15))
    plate(img, 960, 520, [SM("HUGGING FACE’S OPEN-SOURCE ROBOTICS LIBRARY", AMB, 6, 34)], pop(T, at("l1", "hugging")), bg=None)
    plate(img, 960, 640, [SM("UNVEILED MAY 2024", CREAM, 8, 44)], pop(T, at("l1", "unveiled")), pad=20)
    for i, s in enumerate(("shared data formats", "tools to record and view demonstrations", "ready-made learning methods")):
        plate(img, (330, 960, 1590)[i], 830, [IT(s, 32, CREAM)], pop(T, at("l1", "unveiled") + 1.2 + i * .35), pad=16)


def s_quote(img, t, T, D):
    img.paste(backdrop("#1a1712", "#050404", glow_at=(960, 500), glow_c="#4a3a22")); k = pop(T, at("l2", "described"), .6)
    plate(img, 960, 190, [SM("STARTED BY REMI CADENE", AMB, 8, 40), IT("who joined Hugging Face in March 2024, from Tesla", 34, CREAM)], pop(t, .15), pad=18)
    big(img, 960, 440, "“to robotics what the Transformers", 84, CREAM, k, "serif-italic"); big(img, 960, 560, "library is to NLP”", 84, CREAM, k, "serif-italic")
    plate(img, 960, 720, [IT("Remi Cadene, on LeRobot", 36, CREAM)], k, bg=None)
    plate(img, 960, 850, [SM("NLP: NATURAL LANGUAGE PROCESSING", CREAM, 4, 30)], pop(T, at("l2", "n")), pad=14)


@static
def loop_base():
    im = backdrop("#1a1712", "#050404", glow_at=(960, 480), glow_c="#4a3a22").copy(); p = Pen((0, 0, W, H)); wood = "#7a5a38"
    p.rect((330, 640, 1640, 672), wood, 4); p.rect((330, 672, 1640, 688), shade(wood, .7), 4); p.rbox((1090, 590, 1140, 640), 4, "#d8423a", 3.5)
    p.limb([(740, 656), (1330, 656)], "#30343c", 8, 3); p.rbox((960, 640, 1060, 672), 5, "#30343c", 3.5)
    paste(im, p.image()); return im


STEPS = (("record", "1  RECORD", "demonstrations"), ("train", "2  TRAIN", "a policy"), ("run", "3  RUN", "it on the arm"), ("share", "4  SHARE", "the dataset"))


def s_loop(img, t, T, D):
    img.paste(loop_base()); run = T > at("l4", "run"); a, k = arm_pose(T) if not run else (UP_, 0); b, kb = arm_pose(T, .22 if not run else 0)
    ko = 1 - pop(T, at("l4", "run"), .5)
    if ko > 0: fade_in(img, ko, lambda layer: figure(layer, 470, 960, 660, "lean", face=1, T=T, rim="#f2b04a"))
    with Pen((400, 220, 1500, 646)).on(img) as p: arm(p, 740, 640, 2.5, a, c=LEAD, face=-1, handle=True); arm(p, 1330, 640, 2.5, b, 1 - kb, c=FOLLOW, face=-1)
    plate(img, 640, 180, [SM("LEADER ARM", AMB, 6, 38), IT("a person moves it", 34, CREAM)], pop(T, at("l3", "leader", lead=.5)), pad=16)
    plate(img, 1330, 180, [SM("FOLLOWER ARM", CYAN, 6, 38), IT("low-cost: it copies the leader", 34, CREAM)], pop(T, at("l3", "follower", lead=.5)), pad=16)
    plate(img, 1660, 470, [SM("THE SO-101", CREAM, 4, 30), IT("from about $100", 32, CREAM), IT("in parts", 32, CREAM)], pop(T, at("l3", "follower") + 1.0), pad=14)
    if run: plate(img, 1330, 180, [SM("FOLLOWER ARM", CYAN, 6, 38), IT("now the policy moves it", 34, AMB)], pop(T, at("l4", "run"), .4), pad=16)
    for n, (w, a_, b_) in enumerate(STEPS):
        t0 = at("l4", w); on = T >= t0
        plate(img, 300 + n * 440, 830, [SM(a_, AMB if on else (120, 112, 98), 4, 36), IT(b_, 32, CREAM if on else (120, 112, 98))], pop(T, S("l4") - .4), pad=18, border=AMB if on else (120, 108, 88))
        if n: arrow(img, (300 + n * 440 - 250, 830), (300 + n * 440 - 190, 830), AMB if on else (120, 112, 98), pop(T, S("l4") - .4), 7, 16)


@static
def release_base():
    im = backdrop("#1a1712", "#050404", glow_at=(960, 560), glow_c="#4a3a22").copy(); p = Pen((0, 0, W, H))
    p.rbox((230, 420, 560, 800), 12, "#30343c", 4.5)
    for i in range(4):
        p.rbox((254, 446 + i * 86, 536, 512 + i * 86), 5, "#1c2026", 3)
        for j in range(5): p.line([(274 + j * 30, 464 + i * 86), (274 + j * 30, 494 + i * 86)], (88, 96, 108), 5)
        p.ell((500, 470 + i * 86, 518, 488 + i * 86), GREEN, 2)
    p.rbox((1040, 660, 1230, 760), 8, "#3d6a9c", 4.5)
    for j in range(6): p.line([(1062 + j * 30, 760), (1062 + j * 30, 776)], OUT, 5)
    p.rect((1000, 780, 1760, 804), "#7a5a38", 4)
    p.line([(1640, 780), (1620, 660)], OUT, 7); p.line([(1640, 780), (1660, 660)], OUT, 7); p.rbox((1590, 610, 1690, 664), 7, "#30343c", 4); p.ell((1574, 620, 1600, 652), "#58c4d6", 3.5)
    paste(im, p.image()); return im


def s_release(img, t, T, D):
    img.paste(release_base()); a, k = arm_pose(T)
    with Pen((1160, 400, 1640, 786)).on(img) as p: arm(p, 1420, 780, 1.8, a, 1 - k, face=-1)
    for i in range(9):
        f = ((T * .6 + i / 9) % 1); x = lerp(580, 1020, f)
        with Pen((570, 620, 1030, 710)).on(img) as p: p.ell((x - 8, 632, x + 8, 648), CYAN, 2); p.ell((1600 - x - 8, 682, 1600 - x + 8, 698), AMB, 2)
    plate(img, 620, 130, [SM("LeRobot 0.6", GREY, 4, 34), IT("7 July 2026", 34, GREY)], pop(t, .15), pad=16)
    plate(img, 1300, 130, [SM("LeRobot 0.7", AMB, 4, 44), IT("5 November 2026", 40, CREAM)], pop(t, .4), pad=20)
    arrow(img, (790, 130), (1040, 130), AMB, pop(t, .5), 7)
    plate(img, 395, 300, [SM("A REMOTE MACHINE", CYAN, 4, 32), IT("with a graphics card:", 32, CREAM), IT("it runs the policy", 32, CREAM)], pop(T, at("l5", "remote", lead=.6)), pad=14)
    plate(img, 1380, 300, [SM("A SMALL COMPUTER", AMB, 4, 32), IT("beside the robot:", 32, CREAM), IT("it handles cameras and motors", 32, CREAM)], pop(T, at("l5", "remote") + 1.6), pad=14)
    plate(img, 800, 585, [SM("MOTIONS", CYAN, 3, 28)], pop(T, at("l5", "remote")), pad=8, bg=None); plate(img, 800, 745, [SM("PICTURES", AMB, 3, 28)], pop(T, at("l5", "remote")), pad=8, bg=None)


def s_hub(img, t, T, D):
    img.paste(backdrop("#1a1712", "#050404", glow_at=(960, 420), glow_c="#4a3a22"))
    plate(img, 960, 150, [SM("HUGGING FACE SAYS ITS HUB NOW HOLDS", AMB, 6, 32)], pop(t, .15), bg=None)
    big(img, 960, 330, "almost 300 terabytes", 138, CREAM, pop(T, at("l6", "almost")))
    plate(img, 960, 500, [IT("of open robot data in LeRobot format", 44, CREAM)], pop(T, at("l6", "almost") + .5), bg=None)
    k = pop(T, E("l6") - 1.6)
    plate(img, 560, 760, [SM("HARDWARE AROUND IT", AMB, 5, 26), ("Pollen Robotics", 50, "old", CREAM), IT("acquired by Hugging Face in 2025", 30, CREAM)], k, pad=20)
    plate(img, 1360, 760, [SM("A SMALL DESKTOP ROBOT", AMB, 5, 26), ("Reachy Mini: $399 lite, $499 wireless", 44, "old", CREAM), IT("prices on Hugging Face’s own page", 30, CREAM)], k, pad=20)


# ------------------------------------------------------------------ V. Deployment
@static
def warehouse(dim=1.0, blur=0, door=True):
    im = Image.new("RGB", (W, H), rgb("#39434d")); p = Pen((0, 0, W, H)); p.rect((0, 0, W, 130), "#262d35", 0)
    for x in range(0, W, 240): p.line([(x, 0), (x + 120, 130)], "#1c2228", 8); p.line([(x + 240, 0), (x + 120, 130)], "#1c2228", 8)
    p.line([(0, 130), (W, 130)], OUT, 6); p.rect((0, 790, W, H), "#6b6a66", 0); p.line([(0, 790), (W, 790)], OUT, 5); p.rect((0, 930, W, 946), "#d9a441", 0)
    if door: p.rect((90, 300, 400, 790), "#f0c890", 5); p.poly([(90, 790), (400, 790), (560, H), (-60, H)], "#8a8676", 0)
    R = random.Random(3); cols = ("#3d6a9c", "#8a4a3a", "#5f8f86", "#a89a6a", "#3d6a9c")
    for rx in (560, 1010, 1460):
        for sy in (330, 470, 610, 750):
            p.rect((rx, sy, rx + 380, sy + 14), "#8a4a2c", 3)
            for i in range(3):
                if R.random() < .82: tote(p, rx + 68 + i * 122, sy, 104, 70, cols[int(R.random() * 5)])
        for ux in (rx, rx + 380): p.rect((ux - 8, 210, ux + 8, 790), "#f08a3c", 3)
    paste(im, p.image())
    if door: glow(im, 245, 560, 520, "#ffd9a0", .5)
    return da2._finish(im, blur, dim)


def s_job(img, t, T, D):
    img.paste(warehouse()); hero_walk(img, T, S("w1") - 3.2, S("w1") + 6, 150, 1120, y=940, h=470)


@static
def yard():
    im = exterior(sky="night", hills=1, trees="none", ground="#141a22", moon=(1560, 190), stars=90, clouds=2, seed=6, horizon=830).copy(); p = Pen((0, 0, W, H)); c = (34, 42, 58)
    for x, w_, h_ in ((180, 200, 420), (430, 150, 300), (1200, 230, 380)): p.rbox((x, 830 - h_, x + w_, 836), 26, c, 4); p.line([(x, 830 - h_ * .55), (x + w_, 830 - h_ * .55)], (40, 48, 60), 3)
    p.rect((700, 380, 760, 836), c, 4); p.limb([(380, 620), (700, 620)], c, 22, 3); p.limb([(760, 560), (1200, 560)], c, 22, 3); p.limb([(1430, 660), (1800, 660), (1800, 836)], c, 22, 3)
    for x in (640, 1100, 1700): p.line([(x, 836), (x, 520)], OUT, 8); p.ell((x - 16, 500, x + 16, 532), "#ffd98a", 3)
    paste(im, p.image())
    for x in (640, 1100, 1700): glow(im, x, 516, 300, "#f2b04a", .5)
    return im


def s_dogs(img, t, T, D):
    img.paste(yard()); x = lerp(620, 900, t / D)
    with Pen((x - 260, 600, x + 280, 900)).on(img) as p: dog(p, x, 884, 5.2, T * 6.5)
    glow(img, x + 280, 760, 170, "#bfe3ff", .35)
    plate(img, 960, 130, [SM("ROBOT DOGS WENT TO WORK FIRST", CREAM, 6, 38)], pop(t, .15), pad=16)
    plate(img, 520, 330, [SM("BOSTON DYNAMICS", AMB, 5, 28), ("Spot", 70, "old", CREAM), IT("sold commercially since June 2020", 32, CREAM)], pop(T, at("w2", "boston", lead=.5)), pad=20)
    plate(img, 1420, 330, [SM("ANYBOTICS", AMB, 5, 28), ("ANYmal", 70, "old", CREAM), IT("sold for industrial inspection", 32, CREAM)], pop(T, at("w2", "boston") + 2.2), pad=20)


def s_pilots(img, t, T, D):
    img.paste(warehouse(door=False)); x = hero_walk(img, T, S("w3"), S("w3") + 9, 420, 1250, y=940, h=470, c=PLAIN, carry=True)
    plate(img, 960, 190, [SM("HUMANOIDS  ·  AS OF 2026", AMB, 8, 36), ("in pilots and first paid industrial work", 54, "old", CREAM)], pop(t, .15), pad=20)
    plate(img, 960, 350, [IT("mostly moving totes and parts", 40, CREAM)], pop(T, at("w3", "mostly")), pad=16)


BP = ((370, 330), (960, 330), (1550, 330), (370, 700), (960, 700), (1550, 700))
BN = (("AGILITY ROBOTICS  ·  DIGIT", ["At a GXO logistics site, under a robots-as-a-service contract."], "Reported: more than 100,000 totes moved there."),
      ("FIGURE", ["A ten-month trial at BMW’s plant in Spartanburg."], "As reported."),
      ("NO UNIT COUNTS HERE", ["How many humanoids each company has at work: the published counts disagree."], ""),
      ("APPTRONIK  ·  APOLLO", ["Reported to be working with Mercedes-Benz."], ""),
      ("BOSTON DYNAMICS  ·  ATLAS", ["The electric Atlas: committed to Hyundai’s factories."], "As reported."),
      ("TESLA  ·  OPTIMUS", ["Developing a humanoid called Optimus."], ""))


@static
def board_base():
    im = corkboard().copy(); plate(im, 960, 96, [SM("HUMANOIDS AT WORK  ·  AS REPORTED IN 2026", CREAM, 6, 30)], 1); return im


def s_board(img, t, T, D):
    img.paste(board_base())
    K = (pop(T, S("w4") + .1), pop(T, S("w5") + .1), pop(T, E("w5") - .8), pop(T, at("w6", "app-tronic")), pop(T, at("w6", "boston")), pop(T, at("w6", "tesla")))
    for i, (h_, l, f) in enumerate(BN):
        if K[i] > 0:
            sp = note(h_, l, w=530, size=32, foot=f, foot_color=(122, 42, 34) if i == 0 else (70, 70, 70), head_size=27, color="#efe6cf" if i != 2 else "#d9d2c0")
            place(img, sp, BP[i][0], BP[i][1] - 150 + sp.height / 2, (-2, 1.5, -1.5, 2, -1, 1.5)[i], alpha=K[i])
    k = pop(T, at("w4", "more"))
    if k > 0 and T < S("w5"): plate(img, 1050, 330, [("100,000+", 120, "old", AMB), SM("TOTES  ·  AS REPORTED", CREAM, 5, 30)], k, pad=22)


def bcam(i, z=1.3): return cam(z, z + .05, BP[i][0] - 960, BP[i][1] - 500, BP[i][0] - 960, BP[i][1] - 500)


# ------------------------------------------------------------------ VI. Still open
def open_head(img, n, name, k, x=960, y=118):
    plate(img, x, y, [SM(f"STILL OPEN  ·  {n} OF 5", AMB, 6, 26), (name, 70, "old", CREAM)], k, pad=18)


@static
def data_base():
    im = backdrop("#101a24", "#040506", glow_at=(960, 600)).copy(); p = Pen((0, 0, W, H)); R = random.Random(2); cols = ("#e9dfc6", "#d8cfb8", "#cfc4a8", "#efe6d0")
    for i in range(62):
        y = 900 - i * 15; dx = (R.random() - .5) * 26; p.rect((250 + dx, y - 13, 690 + dx, y), cols[i % 4], 2.5)
    for i in range(3):
        y = 900 - i * 30; p.rbox((880, y - 26, 1080, y), 6, "#3d6a9c", 3.5); p.ell((1046, y - 19, 1060, y - 5), GREEN, 0)
    p.line([(150, 902), (1770, 902)], (120, 140, 150), 4); paste(im, p.image()); return im


def s_data(img, t, T, D):
    img.paste(data_base()); open_head(img, 1, "DATA", pop(t, .1), x=1330)
    plate(img, 470, 520, [SM("THE TEXT OF THE INTERNET", INKC, 4, 30), IT("what language models learned from", 30, INKC)], pop(T, at("o2", "language")), pad=16, bg=PAPERC, border=OUT)
    plate(img, 1330, 380, [SM("NO INTERNET OF ROBOT MOTION", REDC, 4, 34)], pop(T, at("o2", "but")), pad=16)
    plate(img, 1330, 600, [SM("THE LARGEST OPEN COLLECTIONS", CYAN, 4, 26), ("about a million trajectories", 46, "old", CREAM), ("hundreds of terabytes", 46, "old", CREAM)], pop(T, at("o2", "but") + .9), pad=18)
    plate(img, 1330, 800, [IT("every hour of it: recorded on a robot,", 32, CREAM), IT("or made in simulation", 32, CREAM)], pop(T, at("o2", "but") + 1.8), pad=14)


def s_ohands(img, t, T, D):
    img.paste(stage(cx=700, floor_y=930, spread=520)); open_head(img, 2, "HANDS", pop(t, .1), x=1400)
    with Pen((380, 250, 1020, 960)).on(img) as p:
        hand(p, 700, 850, 2.1, .3 + .12 * math.sin(T * 2.2), wig=1); w = 6 * math.sin(T * 2.2)
        C_ = [(520, 470 + w), (600, 430), (700, 452 - w), (800, 428), (890, 474 + w), (900, 560), (850, 640 - w), (790, 590), (720, 660 + w), (640, 600), (560, 650), (510, 570)]
        p.blob(C_, "#7fa6d8", 5); p.line(smooth([(600, 470), (640, 540), (620, 610)], 5, False), shade("#7fa6d8", .7), 4); p.line(smooth([(790, 468), (760, 540), (800, 600)], 5, False), shade("#7fa6d8", .7), 4)
    for n, (w_, s) in enumerate((("contact", "CONTACT WITH OBJECTS"), ("cloth", "SOFT THINGS LIKE CLOTH"), ("touch", "THE SENSE OF TOUCH"))): plate(img, 1400, 290 + n * 92, [SM(s, CREAM, 4, 32)], pop(T, at("o3", w_)), pad=16)
    plate(img, 1400, 580, [SM("HARD TO SIMULATE", REDC, 6, 36)], pop(T, at("o3", "hard")), pad=16)
    plate(img, 1400, 780, [IT("Walking transferred from simulation", 32, CREAM), IT("sooner than handling things did.", 32, CREAM), IT("ICRA 2026: a competition on", 32, CYAN), IT("handling garments at home.", 32, CYAN)], pop(T, at("o3", "hard") + .8), pad=16)


def s_reliab(img, t, T, D):
    img.paste(stage(cx=520, floor_y=900)); open_head(img, 3, "RELIABILITY", pop(t, .1), x=1300)
    with Pen((300, 330, 740, 912)).on(img) as p: robot_front(p, 520, 900, 480, chest=.5 + .5 * math.sin(T * 3))
    plate(img, 1300, 400, [("A DEMONSTRATION", 66, "old", CREAM), ("IS NOT A PRODUCT", 66, "old", AMB)], pop(T, at("o4", "demonstration", lead=.5)), pad=24)
    plate(img, 1300, 700, [SM("A CoRL 2026 WORKSHOP: AN OPEN CHALLENGE", CYAN, 3, 28), IT("systems “reliable enough to be trusted”", 42, CREAM), IT("across users, tasks and settings", 34, CREAM)], pop(T, at("o4", "not")), pad=18)


def s_remain(img, t, T, D):
    img.paste(backdrop("#0d171d", "#040506")); open_head(img, 4, "THE REMAINING GAP", pop(t, .1)); bs = tgrid(6, 3, 520, 330, 280, 170, 20, 18)
    tiles(img, T, boxes=bs, period=1.0)
    with Pen((490, 300, 1430, 720)).on(img) as p: p.rbox((498, 308, 1422, 710), 10, None, 4, SIMC)
    plate(img, 960, 760, [SM("WHAT THE DESIGNERS THOUGHT TO VARY", CYAN, 4, 28)], pop(T, at("o5", "randomization")), pad=14)
    Q = ((250, 420), (1670, 400), (300, 700), (1640, 690), (200, 880), (1730, 890))
    for i, (x, y) in enumerate(Q):
        k = pop(T, at("o5", "randomization") + 1.2 + i * .45, .3)
        if k > 0: plate(img, x, y, [("?", 110, "old", AMB)], k, pad=26, border=AMB)
    plate(img, 960, 880, [SM("THE REAL WORLD KEEPS ADDING CASES THEY DID NOT", AMB, 4, 28)], pop(T, at("o5", "randomization") + 2.0), pad=14)


def s_limits(img, t, T, D):
    img.paste(backdrop("#101a24", "#040506", glow_at=(960, 600))); open_head(img, 5, "THE PRACTICAL LIMITS", pop(t, .1)); X = (360, 960, 1560)
    K = [pop(T, at("o6", w)) for w in ("safety", "battery", "cost")]
    if K[0] > 0:
        fade_in(img, K[0], lambda layer: figure(layer, 270, 760, 330, "stand", face=1, T=T, color=(200, 190, 170)))
        with Pen((330, 380, 560, 772)).on(img) as p: robot_side(p, 450, 760, 300, STAND, face=-1, c=PLAIN)
    if K[1] > 0:
        lvl = .12 + .76 * (1 - ((T * .25) % 1))
        with Pen((780, 450, 1140, 720)).on(img) as p:
            p.rbox((800, 480, 1100, 690), 18, (20, 26, 30), 6, CREAM); p.rbox((1100, 545, 1126, 625), 6, CREAM, 3); p.rbox((818, 498, 818 + 264 * lvl, 672), 8, GREEN if lvl > .35 else REDC, 0)
    if K[2] > 0:
        with Pen((1400, 440, 1730, 740)).on(img) as p:
            p.poly([(1430, 520), (1530, 460), (1700, 460), (1700, 720), (1430, 720)], PAPERC, 5); p.ell((1500, 500, 1540, 540), (20, 26, 30), 4); p.text(1575, 630, "$", 170, "old", (122, 42, 34))
    for i, s in enumerate(("SAFETY AROUND PEOPLE", "BATTERY LIFE", "COST")): plate(img, X[i], 830, [SM(s, CREAM, 5, 34)], K[i], pad=16)
    plate(img, 960, 300, [IT("the practical limits on where robots can work", 36, CREAM)], pop(t, .4), bg=None)


# ------------------------------------------------------------------ the end
EW = (("built", "BUILT"), ("trained", "TRAINED"), ("carried", "ACROSS THE GAP"), ("put", "AT WORK"))


def s_end(img, t, T, D):
    img.paste(warehouse(door=False, dim=.8)); x = hero_walk(img, T, S("e1") - .5, S("e1") + 22, 330, 1500, y=940, h=470, carry=True)
    k2 = pop(T, S("e2") - .1, .8)
    for n, (w, s) in enumerate(EW): plate(img, 330 + n * 420, 210, [SM(s, AMB, 6, 36)], pop(T, at("e1", w)) * (1 - k2), pad=18)
    if k2 > 0:
        darken(img, 1 - .5 * k2); text(img, 960, 300, "The real world still has", 92, "old", CREAM, alpha=k2); text(img, 960, 420, "more to teach it.", 92, "old", AMB, alpha=pop(T, S("e2") + .9, .8))


COMP = (("BODIES", ("Boston Dynamics: Spot, Atlas", "Unitree: Go2, G1, H1", "ANYbotics: ANYmal", "Agility Robotics: Digit", "Figure", "Apptronik: Apollo", "Shadow Robot: the Shadow Dexterous Hand", "Tesla: Optimus")),
        ("BRAINS AND TOOLS", ("NVIDIA: Isaac simulators, GR00T", "Hugging Face: LeRobot", "Physical Intelligence: pi-zero", "Google DeepMind: Open X-Embodiment,", "    with partner laboratories", "OpenAI: the 2018 and 2019 hand results")),
        ("UNIVERSITIES", ("ETH Zurich", "Carnegie Mellon")))


def s_companies(img, t, T, D):
    img.paste(backdrop("#0d1218", "#030304")); k = ease(t / .6)
    text(img, 960, 120, "COMPANIES AND LABORATORIES NAMED IN THIS FILM", 40, "sans-bold", CREAM, track=5, alpha=k)
    for c, (h_, L) in enumerate(COMP):
        x = (110, 790, 1560)[c]; text(img, x, 230, h_, 32, "sans-bold", AMB, "lm", 6, alpha=k)
        for i, l in enumerate(L): text(img, x, 300 + i * 56, l, 34, "serif", CREAM, "lm", alpha=ease((t - .2 - i * .05) / .6))
    text(img, 960, 800, "Also named: Pollen Robotics, GXO, BMW, Mercedes-Benz and Hyundai.", 32, "serif", CREAM, alpha=ease((t - .6) / .6))
    text(img, 960, 880, "Named in plain type only. Every machine drawn here is an original design, not a likeness of any product.", 30, "serif-italic", GREY, alpha=ease((t - .8) / .6))


SRC = ("Sources: Carnegie Mellon (LEAP Hand, 2023); TechCrunch (Spot, 2020; SO-101, 2025); The Robot Report and unitree.com (G1); Interesting Engineering (Go2); Rudin and others (2021); "
       "Zhao and others (2023); Open X-Embodiment (2023); Physical Intelligence (2024); NVIDIA (2025); OpenAI (2018, 2019); Hwangbo and others (2019); Lee and others (2020); "
       "VentureBeat and InfoQ (LeRobot, 2024); Hugging Face; coverage of the LeRobot 0.6 and 0.7 releases (2026); industry reports on humanoid deployments (2026); "
       "the CoRL 2026 workshop and ICRA 2026 competition pages.")


def s_sources(img, t, T, D):
    img.paste(backdrop("#0b1218", "#030304")); k = ease(t / .6)
    text(img, 960, 170, "THE LIFE OF A ROBOT", 84, "old", CREAM, alpha=k)
    for i, l in enumerate(wrap(SRC, 32, "serif", 1560)): text(img, 960, 310 + i * 48, l, 32, "serif", CREAM, alpha=ease((t - .3) / .6))
    text(img, 960, 800, "Facts as of 8 December 2026. The hero robot is invented. No real person is drawn.", 34, "serif-italic", GREY, alpha=ease((t - .6) / .6))
    text(img, 960, 870, "The full list of sources is in the story’s research.md.", 30, "serif-italic", GREY, alpha=ease((t - .8) / .6))


# ------------------------------------------------------------------ the shot list
SHOTS = [
    shot(0, s_step, cam="in", grade="dawn", tag="REAL GROUND  ·  THE FIRST STEP"),
    shot(S("c3") - .3, s_thousand, cam="in", grade="cold", trans="flash", tag="IN SIMULATION"),
    shot(S("c4") - .25, s_here, cam=cam(1.08, 1.16, 0, 60, 0, 60), grade="dawn"),
    shot(E("c4") + 1.1, s_title, cam="still", grade="neutral", trans="flash", vig=.4),
    shot(C("b1"), card("I", "Build", "gear"), cam="still", grade="card", trans="black"),
    shot(S("b1"), s_bench, cam="in", grade="warm", trans="black", tag="THE BENCH"),
    shot(S("b2"), s_body, cam="still", grade="neutral"),
    shot(S("b3"), s_body, cam=cam(1.015, 1.03), grade="neutral"),
    shot(S("b4"), s_body, cam=cam(1.03, 1.05, 60, -30, 60, -30), grade="neutral"),
    shot(S("b5"), s_prices, cam="still", grade="warm", trans="dissolve"),
    shot(S("b6"), s_prices, cam=pcam(0), grade="warm"),
    shot(S("b7"), s_prices, cam=pcam(1), grade="warm"),
    shot(S("b8"), s_prices, cam=pcam(2), grade="warm"),
    shot(S("b9"), s_prices, cam=pcam(3), grade="warm"),
    shot(E("b9") - 1.2, s_prices, cam=cam(1.03, 1.0), grade="warm"),
    shot(C("t2"), card("II", "Train", "bolt"), cam="still", grade="card", trans="black"),
    shot(S("t2"), s_rl, cam="still", grade="neutral", trans="black"),
    shot(S("t3"), s_rl, cam=cam(1.015, 1.03), grade="neutral"),
    shot(S("t4"), s_rl, cam=cam(1.03, 1.05, 60, 0, 60, 0), grade="neutral"),
    shot(S("t5"), s_tries, cam="in", grade="tension"),
    shot(at("t5", "so"), s_simworld, cam="in", grade="cold", trans="flash"),
    shot(S("t6"), s_minutes, cam="still", grade="cold"),
    shot(S("t7"), s_teleop, cam="in", grade="warm", trans="dissolve"),
    shot(S("t8"), s_teleop, cam=cam(1.06, 1.1, -40, 0, -40, 0), grade="warm"),
    shot(at("t8", "and"), s_learns, cam="still", grade="warm"),
    shot(S("t9"), s_pool, cam="still", grade="neutral"),
    shot(S("t10"), s_vla, cam="still", grade="neutral"),
    shot(C("s1"), card("III", "Sim to Real", "wave"), cam="still", grade="card", trans="black"),
    shot(S("s1"), s_gap, cam="still", grade="neutral", trans="black"),
    shot(S("s2"), s_gap, cam=cam(1.015, 1.035), grade="neutral"),
    shot(S("s3"), s_gap, cam=cam(1.035, 1.05), grade="neutral"),
    shot(S("s4"), s_rand, cam="still", grade="neutral", trans="flash"),
    shot(S("s5"), s_rand, cam=cam(1.015, 1.03), grade="neutral"),
    shot(S("h1") - .5, s_dactyl, cam="in", grade="tension", trans="black"),
    shot(S("h3"), s_cube, cam="still", grade="tension"),
    shot(S("d1") - .5, s_actnet, cam="still", grade="neutral", trans="black"),
    shot(S("d2"), s_snow, cam="in", grade="storm", tag="OUTDOORS  ·  2020"),
    shot(S("u1") - .5, s_humanoid, cam="still", grade="neutral", trans="black"),
    shot(S("r1") - .6, s_why, cam="in", grade="sepia", trans="dissolve", tag="THE FIRST STEP, AGAIN"),
    shot(S("r2"), s_floor, cam="in", grade="neutral"),
    shot(S("r3"), s_floors, cam="still", grade="neutral", trans="flash"),
    shot(at("r3", "it", lead=.35), s_walks, cam="in", grade="dawn", tag="REAL GROUND"),
    shot(C("l1"), card("IV", "LeRobot", "star"), cam="still", grade="card", trans="black"),
    shot(S("l1"), s_lerobot, cam="in", grade="warm", trans="black"),
    shot(S("l2"), s_quote, cam="in", grade="warm"),
    shot(S("l3"), s_loop, cam="still", grade="warm"),
    shot(S("l4") - .4, s_loop, cam=cam(1.015, 1.03), grade="warm"),
    shot(S("l5"), s_release, cam="still", grade="warm"),
    shot(S("l6"), s_hub, cam="in", grade="warm"),
    shot(C("w1"), card("V", "Deployment", "tower"), cam="still", grade="card", trans="black"),
    shot(S("w1"), s_job, cam="right", grade="dawn", trans="black", tag="THE FIRST DAY AT WORK"),
    shot(S("w2"), s_dogs, cam="in", grade="night"),
    shot(S("w3"), s_pilots, cam="in", grade="neutral"),
    shot(S("w4"), s_board, cam=bcam(0, 1.22), grade="warm"),
    shot(S("w5"), s_board, cam=bcam(1, 1.22), grade="warm"),
    shot(S("w6") - .3, s_board, cam=cam(1.0, 1.03), grade="warm"),
    shot(C("o2"), card("VI", "Still Open", "bird"), cam="still", grade="card", trans="black"),
    shot(S("o2"), s_data, cam="still", grade="neutral", trans="black"),
    shot(S("o3"), s_ohands, cam="in", grade="tension"),
    shot(S("o4"), s_reliab, cam="in", grade="tension"),
    shot(S("o5"), s_remain, cam="still", grade="neutral"),
    shot(S("o6"), s_limits, cam="still", grade="neutral"),
    shot(S("e1") - .5, s_end, cam="in", grade="sunset", trans="dissolve"),
    shot(E("e2") + 1.8, s_companies, cam="still", grade="card", trans="black"),
    shot(E("e2") + 7.4, s_sources, cam="still", grade="card", trans="black"),
]

if __name__ == "__main__":
    frame = run_shots(SHOTS, cast=sheet, argv="frame")                     # the engine's frame, then the captions on top of it
    sfkit.run(lambda n: overlay(frame(n), n / FPS), dur=DUR, fps=FPS, size=(W, H), cast=sheet)
