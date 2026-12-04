"""Anansi and the Pot of Wisdom: seventeen scenes of shadow theatre, one for each one or two lines of narration.

A scene paints one frame back to front on the Stage `st`: the lit screen, the lights, far scenery (pale, soft, slow), near
scenery, the puppets, then the small lights in front. st.t is seconds into the scene, st.T seconds into the film. Every time
comes from cues.py, which reads the narration, so the pictures follow the words when the script changes."""
import math, random
from shadow import *
from puppets import *
from sfkit import after, DUR
from cast import *
import cues as C


# ---------- helpers this story adds ----------
def mote(st, x, y, s=1.0, a=1.0):
    """One scrap of wisdom: a gold light."""
    st.spark(x, y, 30 * s, GOLD, a)


def flow(st, src, dst, t0, dur=1.6, n=7, seed=1, arc=170):
    """n motes leave src one after another from second t0 and fly to dst in an arc."""
    for i in range(n):
        u = rnd(seed * 100 + i, 3); k = (st.T - t0 - dur * .5 * i / n) / (dur * .5)
        if 0 < k < 1:
            e = ease(k); mx, my = (src[0] + dst[0]) / 2 + (u[0] - .5) * 140, min(src[1], dst[1]) - arc * (.5 + u[1])
            mote(st, (1 - e) ** 2 * src[0] + 2 * e * (1 - e) * mx + e * e * dst[0], (1 - e) ** 2 * src[1] + 2 * e * (1 - e) * my + e * e * dst[1], .7 + .5 * u[2], min(1, 5 * k, 5 * (1 - k) + .15))


def the_pot(st, x, y, s=1.0, glow=0.0, lid=False, rot=0.0):
    """The pot standing at (x, y), lit from inside by what it holds: the light shows through its cut-out band and above its mouth."""
    r = 42 * s; cx, cy = x - r * math.sin(math.radians(rot)), y - r * math.cos(math.radians(rot))
    if glow > 0:
        st.glow(cx, cy, r * 2.8, GOLD, .6 * glow); st.glow(cx, cy, r * 1.2, (255, 244, 200), .9 * glow)
        if not lid: st.glow(2 * cx - x, 2 * cy - y - r * .3, r * 1.7, GOLD, .7 * glow)
    with st.pen(x, y, s, rot, reach=150) as p: pot(p, 42, lid=lid)


def talk(T, a, b): return abs(math.sin(T * 11.5)) * .9 if a < T < b else 0.0
def blink(T, k=0.0): return (T * .31 + k) % 1.0 < .035
def at(x, y, s, j, flip=False): return (x + (-j[0] if flip else j[0]) * s, y - j[1] * s)       # a joint's place on the screen


# ---------- 0. the title ----------
def s_title(st):
    title_card(st, "ANANSI", "and the Pot of Wisdom", y=420, size=160)
    st.layer("web", lambda L: web(L.at(0, 0), 600, 8, 11, a0=-90, a1=0), tone=.5, width=W)
    y = lerp(-260, 560, ease(st.t / 3.4))
    with st.pen(W - 70, y, .5, 90, True, reach=700) as p: anansi(p, "crawl", dist=y + 300, mood="sly", gaze=(.2, 1), blink=blink(st.T))


# ---------- 1. Anansi on his web, the sun going down behind it ----------
def _web_far(L):
    hills(L.at(0, 850), 2800, 130, seed=3, wl=1100)
    for i, (x, s) in enumerate(((330, .30), (420, .24), (520, .32), (640, .22), (1650, .26), (1760, .3))): hut(L.at(x, 800 - (i % 2) * 8, s), seed=i)
    tree(L.at(820, 790, .34), "acacia", seed=4); tree(L.at(1500, 800, .3), "baobab", seed=2); tree(L.at(180, 800, .4), "acacia", seed=8)


def _web_frame(L):
    p = L.at(0, 0); r = random.Random(5)
    p.poly([(-40, -1100), (150, -1100), (170, -700), (130, -300), (190, 20), (-40, 20)])                       # a trunk down the left side
    p.curve([(120, -160), (500, -60), (1000, -90), (1500, -30), (2000, -70)], 90, 50)                           # a bough across the top
    p.curve([(1960, -1100), (1900, -700), (1930, -300), (1960, 0)], 120, 110)
    for k in range(34):
        x = r.random() * 1960; p.oval(x, -30 - r.random() * 80 - 60 * math.sin(x / 300), 90 + r.random() * 70, 34 + r.random() * 20, (r.random() - .5) * 30)
    for k in range(30):                                                                                         # leaves below: a dark floor
        x = r.random() * 1960; p.oval(x, -1010 + r.random() * 90 + 30 * math.sin(x / 200), 120 + r.random() * 90, 50 + r.random() * 30, (r.random() - .5) * 20)


def s_web(st):
    k = st.t / st.dur; st.backdrop("amber", "red", .25 * k, lamp=(.58, .46)); st.sun(1120, 470 + 50 * k, 215)
    st.layer("far", _web_far, x=st.t * 4, tone=.34, blur=2.5)
    st.layer("web", lambda L: web(L.at(1120, 500), 600, 17, 13, seed=4), x=3 * math.sin(st.T * .9), y=2 * math.sin(st.T * 1.3), tone=.78, width=W + 40)
    st.layer("frame", _web_frame, width=W)
    rear = span(st.T, C.wisest - .3, C.wisest + .4)
    with st.pen(1100, 470 + 2 * math.sin(st.T * 1.3), .95, lerp(8, 30, rear), True, reach=420) as p:
        anansi(p, "crawl", dist=18 * math.sin(st.T * 1.6), mood="happy" if rear > .5 else "sly", gaze=(1, -.4), t=st.T, flail=.32 * rear, talk=.4 * rear, blink=blink(st.T), nod=-10 * rear)
    st.dust(26, seed=2)


# ---------- 2. from village to village ----------
def _vil_far(L):
    hills(L.at(0, 780), 4600, 130, seed=6)
    for x, s, k in ((500, .5, "baobab"), (1500, .45, "acacia"), (2500, .5, "acacia"), (3300, .5, "baobab")): tree(L.at(x, 770, s), k, seed=int(x))


def _vil_mid(L):
    hills(L.at(0, 850), 4600, 50, seed=8, wl=1500)
    for i, (x, s) in enumerate(((420, .6), (640, .5), (1620, .55), (1820, .62), (2700, .55), (3500, .6))): hut(L.at(x, 868, s), seed=i + 3)
    tree(L.at(1100, 862, .8), "palm", seed=3); tree(L.at(2300, 866, .75), "acacia", seed=5)


def _vil_near(L):
    ground(L.at(0, GROUND), 4600, seed=2); tree(L.at(250, GROUND, 1.0), "round", seed=3)


def _vil_huts(L):                                                            # just behind the players, and a little paler, so they read in front of it
    hut(L.at(1010, GROUND + 6, 1.2), seed=1); hut(L.at(1830, GROUND + 6, 1.3), seed=2); tree(L.at(1440, GROUND + 6, 1.15), "acacia", seed=11); hut(L.at(2760, GROUND + 6, 1.2), seed=5)


def s_village(st):
    st.backdrop("gold", lamp=(.5, .4)); st.sun(1450, 330, 100); cam = st.t * 185; ax = 640
    st.layer("far", _vil_far, x=cam * .12, tone=.3, blur=3, width=4700); st.layer("mid", _vil_mid, x=cam * .4, tone=.58, blur=1.2, width=4700)
    st.layer("huts", _vil_huts, x=cam, tone=.72, blur=.6, width=4700); st.layer("near", _vil_near, x=cam, width=4700)
    px, py = ax + 160 * .9, GROUND - 70 * .9; s0 = st.T - st.t
    for i, (wx, look, flip) in enumerate(((1235, ELDER, True), (2060, WOMAN, True), (2180, CHILD, True))):
        x = wx - cam; given = span(st.t, (wx - ax - 520) / 185, (wx - ax - 250) / 185)
        with st.pen(x, GROUND, flip=flip) as p: j = person(p, mix("give" if i < 2 else "cheer", "sad", span(given, .6, 1)), look, blink=blink(st.T, i * .3))
        flow(st, at(x, GROUND, 1, j["head"], flip), (px, py - 110), s0 + (wx - ax - 520) / 185, 1.5, 6, seed=i + 1)
    the_pot(st, px, py, 1.15, .35 + .25 * st.t / st.dur)
    with st.pen(ax, GROUND, .9) as p: anansi(p, dist=cam / .9, hands={"a": (125, 150), "b": (118, 92), "d": (132, 120)}, mood="sly", gaze=(1, .1), t=st.T, blink=blink(st.T))
    st.dust(20, seed=5)


# ---------- 3. the farmer and the grandmother ----------
def _farm_mid(L):
    hills(L.at(0, 840), 2800, 70, seed=12, wl=1300)
    for i in range(9): maize(L.at(140 + i * 250, 852, .5), 6, seed=i, spread=230)
    tree(L.at(1700, 850, .7), "baobab", seed=6)


def _farm_near(L):
    ground(L.at(0, GROUND), 2400, seed=4); maize(L.at(130, GROUND), 5, seed=3, spread=230); maize(L.at(1830, GROUND), 5, seed=7, spread=200); stool(L.at(1560, GROUND))


def s_farm(st):
    st.backdrop("gold", "amber", .5, lamp=(.5, .36)); st.sun(960, 350, 150)
    st.layer("far", lambda L: hills(L.at(0, 790), 2800, 110, seed=10), x=st.t * 3, tone=.28, blur=3); st.layer("mid", _farm_mid, x=st.t * 6, tone=.55, blur=1.2); st.layer("near", _farm_near)
    T = st.T; turn = T > C.grandmother - .35; hop = 26 * math.sin(math.pi * clamp((T - C.grandmother + .5) / .4))
    pot_xy = (960 + (-28 if turn else 28), GROUND - 318 - hop); took1, took2 = span(T, C.rain + .8, C.rain + 1.8), span(T, C.songs + .8, C.songs + 1.8)
    with st.pen(470, GROUND) as p: j = person(p, mix("stand", "think", took1), FARMER, blink=blink(T)); hoe(p, j["handB"])
    fh = at(470, GROUND, 1, j["head"]); cl = pulse(T, C.rain - .5, C.rain + 1.6, .4)
    if cl > 0:                                                               # what the farmer knows: a small cloud and its rain
        with st.pen(470, 300, reach=260, a=.5 * cl) as p: cloud(p, 300, 255, seed=2)
        with st.pen(470, 280, reach=260, a=.45 * cl) as p:
            for i in range(9): yy = -30 - ((T * 160 + i * 53) % 150); p.line([(-110 + i * 28, yy), (-118 + i * 28, yy - 26)], 2.4)
    flow(st, fh, pot_xy, C.rain - .1, 1.8, 7, seed=11)
    with st.pen(1560, GROUND - 62, flip=True) as p: j = person(p, mix(mix("sit", "give", .5), "sit", took2), GRANDMA, talk=talk(T, C.grandmother, C.songs + .9), blink=blink(T, .4))
    gh = at(1560, GROUND - 62, 1, j["head"], True); flow(st, (gh[0] - 30, gh[1] - 10), pot_xy, C.songs - .1, 1.9, 8, seed=12, arc=260)
    full = .45 + .2 * took1 + .2 * took2; the_pot(st, pot_xy[0], pot_xy[1] + 44, 1.1, full)
    with st.pen(960, GROUND - hop, .92, flip=not turn) as p:
        anansi(p, hands={"a": (70, 318), "a_bend": 1, "c": (-2, 322), "c_bend": 1}, mood="happy" if took1 > .5 and not turn or took2 > .5 else "sly", gaze=(1, .1), t=T, blink=blink(T, .2))
    st.dust(22, seed=6)


# ---------- 4. the tortoise and the birds ----------
def _river_mid(L):
    hills(L.at(0, 850), 2800, 60, seed=21, wl=1200)
    for i, x in enumerate((260, 700, 1180, 1500, 2050)): reeds(L.at(x, 868, .8), 10, seed=i, spread=200)
    tree(L.at(930, 860, .9), "palm", seed=6); tree(L.at(1800, 860, .7), "palm", seed=9)


def _river_near(L):
    p = L.at(0, GROUND); ground(p, 2400, seed=6, tufts=False); r = random.Random(9)
    for k in range(70): x, y, w = r.random() * 2300, -22 - r.random() * 150, 40 + r.random() * 130; p.line([(x, y), (x + w, y)], 2.4, 0)     # water: slits of light
    rock(L.at(520, GROUND + 4), 300, 96, seed=2); reeds(L.at(150, GROUND), 9, seed=4); reeds(L.at(1780, GROUND), 8, seed=6)


def s_river(st):
    st.backdrop("green", lamp=(.56, .38)); T = st.T
    st.layer("far", lambda L: (hills(L.at(0, 800), 2800, 120, seed=20), tree(L.at(400, 790, .5), "palm", seed=2), tree(L.at(1400, 780, .45), "palm", seed=4)), x=st.t * 3, tone=.28, blur=3)
    st.layer("mid", _river_mid, x=st.t * 7, tone=.55, blur=1.2); st.layer("near", _river_near)
    pot_xy = (900, GROUND - 4); took1, took2 = span(T, C.patience + .6, C.patience + 1.6), span(T, C.secrets + 1.0, C.sky + .6)
    with st.pen(520, GROUND - 88) as p: tortoise(p.at(0, 0, 1.25), 0, tuck=took1)
    flow(st, (590, GROUND - 170), (pot_xy[0], pot_xy[1] - 120), C.patience - .2, 1.9, 7, seed=21, arc=150)
    for i in range(3):
        bx = lerp(-120, 2050, ((T - C.S_RIVER) / (C.S_POT - C.S_RIVER + .6) * 1.15 + i * .16) % 1.15); by = 230 + i * 58 + 22 * math.sin(T * 1.7 + i * 2)
        with st.pen(bx, by, .95 - i * .1) as p: bird(p, T * 9 + i * 1.3)
        flow(st, (bx, by + 16), (pot_xy[0], pot_xy[1] - 120), C.secrets - .2 + i * .5, 1.5, 3, seed=30 + i, arc=40)
    the_pot(st, pot_xy[0], pot_xy[1], 1.3, .7 + .15 * took1 + .15 * took2)
    look_up = span(T, C.secrets - .5, C.secrets)
    with st.pen(1120, GROUND, .92, flip=True) as p:
        anansi(p, hands={"a": (150, 170 + 60 * look_up), "b": (140, 120), "c": (120, 200 + 130 * look_up), "c_bend": 1}, mood="sly", gaze=(1, -.3 + 1.2 * look_up), nod=-18 * look_up, t=T, blink=blink(T))
    st.fireflies(10, seed=8, color=(240, 255, 190), a=.6)


# ---------- 5. the pot is filled, sealed, and hugged ----------
def _room(L):
    p = L.at(0, 0); r = random.Random(2)
    p.poly([(-20, 20), (130, 20), (150, -400), (120, -1100), (-20, -1100)]); p.poly([(1940, 20), (1800, 20), (1780, -500), (1810, -1100), (1940, -1100)])     # the wall posts
    p.poly([(-20, 20), (1940, 20), (1940, -96), (-20, -80)]); p.limb((100, -150), (1840, -168), 15, 13)                                                      # the roof and a beam
    for x, L_, k in ((330, 150, 0), (520, 230, 1), (1330, 180, 0), (1480, 260, 1), (1650, 140, 0)):                                                           # gourds and bundles on strings
        p.line([(x, -160), (x, -160 - L_)], 2.2); (p.oval(x, -160 - L_ - 34, 26, 36) if k == 0 else pot(p.at(x, -160 - L_ - 74, .8)))
        if k == 0: p.disc(x, -160 - L_ - 4, 11)
    p.limb((1500, -560), (1800, -560), 7); [pot(p.at(1560 + i * 96, -553, .62 + .1 * (i % 2))) for i in range(3)]                                            # a shelf of small pots
    ground(L.at(0, GROUND), 2000, seed=9, bump=2, tufts=False)
    for i in range(4): p.limb((210 + i * 34, -GROUND + 4), (236 + i * 30, -GROUND + 330 - i * 16), 5, 3)                                                      # firewood by the wall


def s_pot(st):
    T = st.T; hug = span(T, C.L[5] - .5, C.L[5] + .3); seal = span(T, C.sealed - .35, C.sealed + .1); fl = .9 + .06 * math.sin(T * 7) + .04 * math.sin(T * 17)
    st.backdrop("ember", lamp=(.4, .62), dim=.9 + .1 * fl); st.glow(760, 700, 700, (255, 170, 80), .34 * fl)
    st.layer("room", _room, width=W)
    if seal < 1:                                                             # the wisdom swirls down into the mouth of the pot
        for i in range(22):
            u = rnd(500 + i, 3); k = ((T - C.S_POT) * .42 + u[0]) % 1.0; a = k * 9 + u[1] * 6.28; rr = 330 * (1 - k) ** 1.4
            mote(st, 760 + rr * math.cos(a), GROUND - 250 - 380 * (1 - k) + rr * .25 * math.sin(a), .6 + .5 * u[2], min(1, 6 * k, 3 * (1 - k)) * (1 - seal))
    the_pot(st, 760, GROUND, 2.45, 1.0 if seal < 1 else .78 + .12 * math.sin(T * 3), lid=seal >= 1)
    if 0 < seal < 1:
        with st.pen(760 + 150 * (1 - seal), GROUND - 216 - 150 * (1 - seal), 2.45, 24 * (1 - seal), reach=120) as p: p.oval(0, 0, 29, 10, 0, 255, 0, 180); p.disc(0, 12, 5)
    ax = lerp(1010, 905, hug); mine = T > C.L[5]
    hands = {"a": (lerp(196, 150, hug), lerp(196, 230, hug) - 26 * (1 - seal) * (seal > 0)), "b": (lerp(150, 138, hug), lerp(120, 70, hug)), "c": (lerp(170, 60, hug), lerp(250, 150, hug)), "d": (lerp(150, 120, hug), 150), "a_bend": 1}
    with st.pen(ax, GROUND, 1.22, flip=True, reach=600) as p:
        anansi(p, hands=hands, mood="happy" if mine and T < C.noone else "sly", gaze=(1, -.5), t=T, talk=talk(T, C.L[5], C.said - .1) + talk(T, C.noone - .1, C.E[5]), blink=blink(T), nod=-8 * hug)
    st.embers(240, GROUND - 40, 5, seed=3, rise=200, spread=60, a=.5)


# ---------- 6. into the forest by night ----------
def _trunks(L, seed, n, w, y, crown=True, tall=1000):
    r = random.Random(seed)
    for i in range(n):
        x = (i + r.random() * .7) * 3900 / n; ww = w * (.6 + r.random() * .9); p = L.at(x, y); lean = (r.random() - .5) * 60
        p.poly([(-ww * .8, -10), (-ww * .5, 60), (-ww * .42 + lean, tall), (ww * .42 + lean, tall), (ww * .5, 60), (ww * .8, -10)])
        if r.random() < .6: s = r.choice((-1, 1)); branches(p, lean * .5, 380 + r.random() * 200, s * (50 + r.random() * 20), 130 + r.random() * 90, ww * .5, 2, r, 34, .66)
    if crown:
        for k in range(60): x = r.random() * 3900; L.at(0, 0).oval(x, -r.random() * 150 - 40 * math.sin(x / 260), 120 + r.random() * 100, 50 + r.random() * 40, (r.random() - .5) * 30)


def _forest_near(L):
    ground(L.at(0, GROUND), 3900, seed=13); great_tree(L.at(2560, GROUND), 1100)
    for i, x in enumerate((240, 980, 1700, 3100)): reeds(L.at(x, GROUND, .8), 8, seed=20 + i, h=130, spread=170); rock(L.at(x + 260, GROUND), 110 + i * 20, 46, seed=i)


def _forest_front(L):
    r = random.Random(7)
    for x in (1500, 3900): L.at(x, 1100).poly([(-110, 0), (-70, 300), (-80, 1200), (70, 1200), (60, 300), (120, 0)])
    for i in range(5):
        p = L.at(300 + i * 1100, 1090)
        for k in range(9): a = math.radians(-70 + k * 17 + r.random() * 8); Lf = 300 + r.random() * 140; p.poly([(-12, 0), (math.sin(a) * Lf * .5 - 22, math.cos(a) * Lf * .55), (math.sin(a) * Lf, math.cos(a) * Lf * .8), (math.sin(a) * Lf * .5 + 22, math.cos(a) * Lf * .45), (12, 0)])


def s_forest(st):
    T = st.T; cam = st.t * 150; st.backdrop("teal", lamp=(.24, .26)); st.stars(50, seed=5, ymax=520, a=.8); st.moon(430, 250, 80, crescent=True)
    st.layer("far", lambda L: _trunks(L, 1, 26, 24, 830), x=cam * .15, tone=.26, blur=3.5, width=4000); st.layer("mid", lambda L: _trunks(L, 2, 13, 46, 870), x=cam * .42, tone=.55, blur=1.4, width=4000)
    st.layer("near", _forest_near, x=cam, width=4000)
    ax = 660 + 40 * math.sin(st.t * .5); back = pulse(T, C.L[6] + 1.3, C.L[6] + 2.3, .2); px, py = ax + 40 * .9, GROUND - 318 * .9
    the_pot(st, px, py + 40, 1.05, .8)
    with st.pen(ax, GROUND - 5 * abs(math.sin(cam * .02)), .9) as p:
        anansi(p, dist=cam / .9, hands={"a": (72, 318), "a_bend": 1, "c": (2, 322), "c_bend": 1}, mood="sly", gaze=(-1 if back > .5 else 1, 0), nod=6 * back, t=T, blink=blink(T))
    st.fireflies(22, seed=9); st.layer("front", _forest_front, x=cam * 1.9, blur=5, tone=.92, width=6200)


# ---------- 7. the tallest tree: the pot on his belly ----------
TX = 1250                                                                    # where the great tree stands in the next scenes


def _tree_set(L):
    ground(L.at(0, GROUND), 2400, seed=15); great_tree(L.at(TX, GROUND), 1200); reeds(L.at(300, GROUND, .9), 8, seed=31, h=120); rock(L.at(1820, GROUND), 190, 60, seed=5)


def _climber(st, h, s=.8, load="belly", flail=0.0, mood="sad", x0=TX, y0=GROUND, ts=1.0, dist=None, w=250, gaze=(1, .3)):
    """Anansi on the great tree's left face, h pixels (of the tree) above its foot. ts: the tree's own scale in this shot."""
    x = x0 + trunk_edge(h, w) * ts; y = y0 - h * ts; wob = 5 * math.sin(st.T * 9) * (flail > 0)
    ly, lx = (42, -25) if load == "belly" else (228, -86)                    # where the strapped pot is, in his own measure
    if load: st.glow(x - ly * s + wob, y - lx * s, 60 * s, GOLD, .7)
    with st.pen(x + wob, y, s, 90, reach=520) as p: anansi(p, "crawl", dist=h * ts / s if dist is None else dist, load=load, flail=flail, mood=mood, gaze=gaze, t=st.T, blink=blink(st.T))


def s_tree(st):
    T = st.T; st.backdrop("teal", "night", .4, lamp=(.3, .26)); st.stars(70, seed=6, ymax=640); st.moon(520, 250, 96)
    st.layer("far", lambda L: _trunks(L, 5, 22, 24, 840), x=300, tone=.26, blur=3.5, width=4000); st.layer("mid", lambda L: _trunks(L, 6, 9, 40, 874, False), x=200 + st.t * 3, tone=.5, blur=1.4, width=4000)
    st.layer("tree", _tree_set, width=W + 400)
    go = span(T, C.climb - .75, C.climb - .45)
    if go < 1:
        hop = 40 * math.sin(math.pi * go); st.glow(910 + 88 * .9, GROUND - 130 * .9 - hop, 60, GOLD, .7)
        with st.pen(910 + 60 * go, GROUND - hop, .9) as p:
            j = anansi(p, hands={"a": (118, 162), "b": (112, 100), "d": (128, 128), "c": (100, 200)}, mood="sly", gaze=(.5, 1), nod=20, t=T, blink=blink(T)); pot(p.at(92, 88, .85))
            p.line([(60, 150), (126, 160)], 2.2, 0); p.line([(58, 120), (130, 126)], 2.2, 0)
    else:
        k = span(T, C.climb - .45, C.S_FALL + .6); _climber(st, 330 + 250 * k + 10 * math.sin(T * 7), .78, flail=.12)
    st.fireflies(14, seed=10)


# ---------- 8. he slips, and slides, and tumbles down ----------
def _fall_h(T):
    """How high he is on the trunk through the scene: three tries, each ending lower than he hoped."""
    a, b, c, d = C.again, C.slipped, C.slid, C.tumbled
    if T < a: return lerp(330, 560, span(T, C.S_FALL - .4, a)), .1
    if T < a + .3: return lerp(560, 380, ((T - a) / .3) ** 2), .8
    if T < b: return lerp(380, 600, span(T, a + .3, b)), .15
    if T < b + .3: return lerp(600, 430, ((T - b) / .3) ** 2), 1.0
    if T < c: return lerp(430, 560, span(T, b + .3, c)), .2
    if T < d: return lerp(560, 400, clamp((T - c) / .45) ** 2), .9
    return 400, 1.0


def s_fall(st):
    T = st.T; st.backdrop("night", "teal", .5, lamp=(.3, .3)); st.stars(60, seed=7, ymax=700); st.moon(430, 300, 130); ts = 1.5; y0 = GROUND + 330
    st.layer("far", lambda L: _trunks(L, 5, 16, 40, 900), x=500, tone=.24, blur=5, width=4000)
    st.layer("tree", lambda L: (ground(L.at(0, GROUND + 60), 2400, seed=15), great_tree(L.at(TX, y0, ts), 1200)), width=W + 400)
    h, fl = _fall_h(T); dt = T - C.tumbled
    if dt < 0: _climber(st, h, 1.15, flail=fl, mood="wide" if fl > .5 else "sad", y0=y0, ts=ts)
    else:                                                                    # off the tree: over he goes, and lands on his back
        k = clamp(dt / .55); x1 = TX + trunk_edge(400) * ts; y1 = y0 - 400 * ts; gy = GROUND + 60
        x = lerp(x1, 700, k); y = lerp(y1, gy - 190, k * k) - 120 * math.sin(math.pi * k) * (1 - k); land = clamp((dt - .55) / .25); bounce = 22 * math.sin(math.pi * land) * (land < 1)
        st.glow(x - 30, y - bounce + 30, 70, GOLD, .7)
        with st.pen(x, y - bounce, 1.15, 90 + 100 * ease(k) + 8 * math.sin(T * 5) * (k >= 1), reach=560) as p:
            anansi(p, "crawl", load="belly", flail=1.0 if k < 1 else .55, mood="wide" if k < 1 else "dizzy", t=T * (1 if k < 1 else .45), gaze=(0, 1))
        if 0 < land:
            for i in range(8): u = rnd(800 + i, 3); a = clamp(1 - (dt - .55) / 1.2); st.spark(700 + (u[0] - .5) * 520 * (1 - a * .6), gy - 30 - u[1] * 90 * (1 - a), 30 + 30 * u[2], (220, 230, 220), .25 * a)
    st.fireflies(10, seed=11, box=(0, 300, 1000, 800))


# ---------- 9. Ntikuma: tie it on your back ----------
def _son_set(L):
    ground(L.at(0, GROUND), 2400, seed=17); great_tree(L.at(1640, GROUND, 1.25), 1100)


def s_son(st):
    T = st.T; st.backdrop("teal", lamp=(.36, .34)); st.stars(60, seed=8, ymax=620); st.moon(300, 220, 84)
    st.layer("far", lambda L: _trunks(L, 8, 22, 24, 840), x=900, tone=.26, blur=3.5, width=4000); st.layer("mid", lambda L: _trunks(L, 9, 9, 40, 874, False), x=640, tone=.5, blur=1.4, width=4000)
    st.layer("tree", _son_set, width=W + 400)
    heard = T > C.father - .2; daze = 1 - span(T, C.followed, C.watching)
    the_pot(st, 1330, GROUND - 8, 1.25, .8, lid=True, rot=-78)
    with st.pen(1010, GROUND, .95, flip=heard) as p:
        anansi(p, mood="dizzy" if daze > .5 else "wide" if heard and T < C.why + .6 else "sad" if not heard else "sly", gaze=(1, -.1), t=T, nod=(-12 + 8 * math.sin(T * 2)) * daze + 12 * span(T, C.back - .2, C.back + .3),
               hands={"a": (60, 300), "a_bend": 1} if daze > .5 else ({"a": (64, 210), "a_bend": 1} if T > C.back else {}), blink=blink(T), feet=True)
    if daze > .2:
        for i in range(4): a = T * 4 + i * 1.57; st.spark(1010 + 30 + 70 * math.cos(a), GROUND - 330 + 20 * math.sin(a), 16, (255, 250, 220), daze)
    nx = lerp(250, 640, span(T, C.followed - .5, C.watching + .3)); hid = 1 - span(T, C.L[9], C.followed - .3); say = talk(T, C.father, C.called - .1) + talk(T, C.why - .1, C.E[10])
    point = span(T, C.father - .2, C.father + .2) * (1 - span(T, C.back - .3, C.back)); hop = 26 * abs(math.sin((T - C.father) * 7)) * pulse(T, C.father, C.father + .45, .1)
    hands = {"a": (lerp(96, 168, point), lerp(170, 236, point))}
    if T > C.back - .3: hands = {"a": (-20, 330), "a_bend": 1, "c": (40, 320), "c_bend": 1}                      # both hands over his shoulder: on your back!
    with st.pen(nx, GROUND + 170 * hid - hop, .62) as p:
        anansi(p, dist=(nx - 250) / .62, kid=True, mood="wide" if T < C.watching else "happy", gaze=(1, .3), talk=say, hands=hands, t=T, blink=blink(T, .5))
    st.layer("bush", lambda L: (rock(L.at(250, GROUND + 8), 300, 150, seed=3), reeds(L.at(120, GROUND), 9, seed=40, h=200), reeds(L.at(400, GROUND), 7, seed=41, h=150)), width=W)
    st.fireflies(14, seed=12)


# ---------- 10. up he goes, as easily as walking ----------
HT = 3600                                                                    # the height of the sheet the whole tree is cut on


def _whole_tree(L):
    ground(L.at(0, HT - 180), 2400, seed=15); great_tree(L.at(TX, HT - 180), 3500, seed=4); reeds(L.at(300, HT - 180, .9), 8, seed=31, h=120)


def s_climb(st):
    T = st.T; k = span(T, C.up - .9, C.S_TOP + .7); cam = 2350 * k ** 1.25; st.backdrop("teal", "night", .4 + .6 * k, lamp=(.3, .3))
    st.stars(110, seed=14, ymax=1080, a=.5 + .5 * k); st.moon(520, 250 + cam * .09, 96)
    st.layer("far", lambda L: _trunks(L, 5, 22, 24, 2760, False, 3000), x=300, y=cam * .32 - 1920, tone=.26, blur=3.5, width=2600, height=3000)
    st.layer("clouds", lambda L: [cloud(L.at(x, y), w, 255, seed=i) for i, (x, y, w) in enumerate(((300, 300, 520), (1500, 520, 640), (800, 820, 420), (1750, 120, 380)))], y=cam * .5 - 1050, tone=.2, blur=6, width=W)
    st.layer("tree", _whole_tree, y=cam - (HT - H), width=W + 100, height=HT)
    with st.pen(700, GROUND + cam, .55, reach=500) as p: anansi(p, kid=True, mood="happy", gaze=(.6, 1), nod=24, hands={"a": (70, 330 + 20 * math.sin(T * 9)), "a_bend": 1}, t=T)
    h = 330 + cam + 360 * k; _climber(st, h, .8, load="back", mood="happy", y0=GROUND + cam, dist=h / .8, gaze=(1, .2))
    st.fireflies(12, seed=13, a=1 - k); st.dusk(260, .6)


# ---------- 11. at the very top, among the stars ----------
def _top(L):
    p = L.at(0, 0); r = random.Random(11)
    p.curve([(560, -1100), (640, -900), (700, -760), (860, -690), (1080, -668), (1330, -650), (1500, -610)], 120, 26)       # the topmost bough
    p.curve([(700, -760), (600, -640), (470, -560), (380, -470)], 50, 12); p.curve([(1330, -650), (1460, -700), (1560, -790)], 30, 10)
    for x, y in ((380, -470), (470, -560), (1500, -610), (1560, -790), (300, -520), (1600, -700)):
        for k in range(4): p.oval(x + (r.random() - .5) * 150, y + (r.random() - .5) * 70, 80 + r.random() * 60, 28 + r.random() * 18, (r.random() - .5) * 40)
    for k in range(46): x = r.random() * 1960; p.oval(x, -1020 + r.random() * 150 + 70 * math.sin(x / 250), 130 + r.random() * 110, 54 + r.random() * 36, (r.random() - .5) * 26)


def s_top(st):
    T = st.T; k1, k2 = span(T, C.thought - .3, C.still), span(T, C.still, C.child + .9)
    if k2 <= 0: st.backdrop("night", "violet", .75 * k1, lamp=(.54, .36))
    else: st.backdrop(tuple(mixc(GELS["night"][i], GELS["violet"][i], .75) for i in (0, 1)), "red", k2, lamp=(.54, .36))
    st.stars(130, seed=15, ymax=900); st.moon(1040, 380 + st.t * 3, 250, color=mixc((255, 248, 226), (255, 196, 160), k2))
    st.layer("far", lambda L: hills(L.at(0, 1010), 2800, 90, seed=40, wl=700), x=st.t * 3, tone=.3, blur=3)
    st.layer("top", _top, width=W)
    come = span(T, C.S_TOP, C.stopped - .5)
    if come < 1:
        x = lerp(640, 930, come); st.glow(x - 60, 520, 60, GOLD, .7)
        with st.pen(x, 690 - 22 * come, .78, 12, reach=520) as p: anansi(p, "crawl", dist=x * 1.3, load="back", mood="happy", t=T, gaze=(1, .4))
    else:
        the_pot(st, 1230, 652, 1.2, .9, lid=True)
        think = span(T, C.L[13], C.L[13] + .5); mood = "calm" if T < C.L[13] else "sad" if T < C.child else "angry"
        with st.pen(940, 672, .86) as p:
            anansi(p, mood=mood, gaze=(1, .6) if T < C.L[13] else (1, -.5) if T < C.still else (-.5, -1), t=T, nod=lerp(14, -10, think), blink=blink(T),
                   hands={"a": (lerp(96, 62, think), lerp(170, 226, think)), "a_bend": 1} if k2 < .6 else {"a": (110, 250 + 8 * math.sin(T * 22)), "c": (124, 290 + 8 * math.sin(T * 22 + 1)), "a_bend": 1, "c_bend": 1})
    st.dusk(200, .5)


# ---------- 12. in a rage, he hurls the pot ----------
def _hurl_set(L):
    p = L.at(0, 0); r = random.Random(13)
    p.curve([(300, -1100), (360, -800), (430, -560), (520, -470), (700, -432), (860, -420)], 150, 22); p.curve([(430, -560), (330, -430), (240, -330)], 60, 14)
    for x, y in ((240, -330), (120, -420), (60, -560), (860, -420), (40, -250), (330, -250)):
        for k in range(5): p.oval(x + (r.random() - .5) * 190, y + (r.random() - .5) * 90, 90 + r.random() * 70, 30 + r.random() * 20, (r.random() - .5) * 40)
    for k in range(40): x = r.random() * 1960; p.oval(x, -1030 + r.random() * 120 + 50 * math.sin(x / 210), 130 + r.random() * 110, 50 + r.random() * 30, (r.random() - .5) * 26)


def s_hurl(st):
    T = st.T; dt = T - C.hurled; shake = pulse(T, C.rage - .2, C.hurled, .15); flash = math.exp(-max(0, dt) * 5) * (dt > 0)
    st.backdrop("red", lamp=(.34, .3), dim=1 + .12 * flash); st.stars(60, seed=16, ymax=700, a=.6, color=(255, 220, 200)); st.moon(560, 290, 130, color=(255, 214, 180))
    st.layer("far", lambda L: (hills(L.at(0, 930), 2800, 150, seed=42, wl=800), [tree(L.at(200 + i * 330, 900 + 20 * (i % 2), .5), "round", seed=i) for i in range(8)]), x=st.t * 3, tone=.34, blur=3)
    st.layer("set", _hurl_set, width=W)
    ax, ay, s = 700, 436, .6; hx, hy = ax + 40 * s, ay - 372 * s
    if dt < 0: the_pot(st, hx + 5 * math.sin(T * 31) * shake, hy + 60 * s - 30 * span(T, C.rage - .3, C.hurled) + 4 * math.sin(T * 27) * shake, .9, .9, lid=True)
    else:
        x0, y0 = hx, hy - 40; path = lambda q: (x0 + 560 * q, y0 - 300 * q + 520 * q * q)
        for i in range(1, 12):
            q = dt - i * .07
            if q > 0: xx, yy = path(q); mote(st, xx + rnd(i + int(T * 15), 1) * 20, yy, .6, .8 * (1 - i / 12))
        px, py = path(dt); the_pot(st, px, py, .9, 1.0, lid=True, rot=-dt * 340)
    thrown = span(T, C.hurled - .1, C.hurled + .12)
    hands = {"a": (lerp(72, 190, thrown), lerp(330, 250, thrown) + 5 * math.sin(T * 30) * shake), "c": (lerp(6, 170, thrown), lerp(334, 290, thrown)), "a_bend": 1, "c_bend": 1, "b": (120, 200), "d": (130, 230)}
    with st.pen(ax + 4 * math.sin(T * 33) * shake, ay, s, -8 * thrown) as p: anansi(p, mood="angry", hands=hands, gaze=(1, lerp(.4, -.6, thrown)), talk=.8 * shake, t=T, nod=-14 * thrown)
    st.dusk(180, .5)


# ---------- 13. it bursts, and the wisdom flies out on the wind ----------
def _burst_set(L):
    ground(L.at(0, GROUND), 2400, seed=17); great_tree(L.at(1560, GROUND, 1.2), 1100); reeds(L.at(150, GROUND), 8, seed=50, h=150); rock(L.at(1130, GROUND), 150, 50, seed=8)


def s_burst(st):
    T = st.T; dt = T - C.burst; hit = dt >= 0; gold = span(T, C.burst, C.burst + 1.6); bx, by = 880, GROUND - 30
    st.backdrop("red", "gold", gold, lamp=(.46, .7 - .2 * gold)); st.stars(40, seed=17, ymax=560, a=1 - gold)
    st.layer("far", lambda L: _trunks(L, 8, 22, 24, 840), x=1200, tone=.26, blur=3.5, width=4000); st.layer("set", _burst_set, width=W + 400)
    if not hit:
        q = clamp(1 + dt / .5); the_pot(st, bx - 120 * (1 - q), lerp(-140, by, q * q), 1.3, 1.0, lid=True, rot=-200 * q)
    else:
        st.glow(bx, by - 40, 520 * (1 - math.exp(-dt * 6)) + 200, GOLD, .85 * math.exp(-dt * .9) + .15)
        for i in range(9):                                                   # the pieces of the pot
            u = rnd(900 + i, 4); vx, vy = (u[0] - .5) * 900, -(260 + u[1] * 520); tl = -2 * vy / 1500; q = min(dt, tl)
            with st.pen(bx + vx * q, by + vy * q + 750 * q * q, 1.3, (u[2] - .5) * 1400 * q, reach=60) as p: shard(p, i)
        wind = max(0.0, T - C.wind + .5)
        for i in range(90):                                                  # the wisdom: out in a ring, then away on the wind
            u = rnd(1000 + i, 5); a = u[0] * 6.283; rr = (160 + 520 * u[1]) * (1 - math.exp(-dt * (1.6 + u[2])))
            x = bx + rr * math.cos(a) + wind ** 1.7 * (260 + 380 * u[3]); y = by - 60 - abs(rr * math.sin(a)) * .9 - 30 * dt * u[4] + 50 * math.sin(T * 1.5 + u[2] * 9) * min(1, wind) - wind * 60 * u[1]
            mote(st, x, y, .55 + .7 * u[4], clamp(dt * 6) * (.55 + .45 * math.sin(T * 5 + i)))
    back = span(T, C.burst - .1, C.burst + .25); hop = 50 * math.sin(math.pi * clamp(dt / .5)) if hit else 0; reach = span(T, C.wind - .6, C.wind + .2)
    hands = {"a": (lerp(96, 60, back) + 80 * reach, lerp(170, 300, back) + 30 * reach), "c": (lerp(120, 20, back) + 70 * reach, lerp(214, 310, back)), "a_bend": 1, "c_bend": 1}
    with st.pen(470 - 70 * back, GROUND - hop, .58) as p: anansi(p, kid=True, mood="wide" if T < C.wind else "happy", gaze=(1, .2 + reach), hands=hands, t=T, nod=10 * reach, blink=blink(T))
    if hit: st.shade(.85 * math.exp(-dt * 7), (255, 244, 210))


# ---------- 14. across rivers and hills ----------
def _wind_mid2(L):
    hills(L.at(0, 800), 4600, 150, seed=52, wl=1300)
    for i, (x, s) in enumerate(((500, .3), (590, .26), (700, .32), (1900, .28), (2010, .32), (3200, .3), (3320, .26))): hut(L.at(x, 800 + (i % 3) * 6, s), seed=i)
    for x, k in ((1100, "baobab"), (1500, "acacia"), (2600, "acacia"), (3700, "baobab")): tree(L.at(x, 790, .4), k, seed=int(x))


def _wind_mid(L):
    p = L.at(0, 860); hills(p, 4600, 70, seed=54, wl=1700); r = random.Random(4)
    for k in range(110): x = 900 + r.random() * 900 + (k % 3) * 40; y = -20 - r.random() * 200; p.line([(x - y * .9, y), (x - y * .9 + 30 + r.random() * 90, y)], 2.2, 0)      # a river running to the front
    for x in (300, 2300, 2900, 3900): tree(L.at(x, 870, .8), "palm", seed=int(x))
    hut(L.at(2560, 874, .6), seed=7); hut(L.at(2720, 878, .5), seed=8)


def _wind_near(L):
    ground(L.at(0, GROUND), 4600, seed=19); hut(L.at(2350, GROUND, 1.15), seed=4); tree(L.at(1120, GROUND, 1.1), "acacia", seed=21); tree(L.at(3300, GROUND, 1.0), "round", seed=6)


def s_wind(st):
    T = st.T; k = st.t / st.dur; cam = st.t * 210; st.backdrop("dawn", "gold", .6 * k, lamp=(.62, .5)); st.sun(1250, 640 - 110 * k, 120)
    st.layer("far", lambda L: mountains(L.at(0, 760), 4600, 260, seed=50, peaks=12), x=cam * .06, tone=.22, blur=3.5, width=4700)
    st.layer("mid2", _wind_mid2, x=cam * .2, tone=.4, blur=2, width=4700); st.layer("mid", _wind_mid, x=cam * .5, tone=.66, blur=1, width=4700)
    for i in range(3):
        with st.pen(700 + i * 120 + st.t * 60, 220 + i * 50 + 18 * math.sin(T * 1.9 + i), .7) as p: bird(p, T * 9 + i)
    st.layer("near", _wind_near, x=cam, width=4700)
    for i, (wx, look, q) in enumerate(((1640, WOMAN, "reach"), (2620, FARMER, "shade"), (2770, CHILD, "cheer"))):
        with st.pen(wx - cam, GROUND, flip=i == 0) as p: person(p, mix("stand", q, span(st.t, .4 + i, 1.2 + i)), look, blink=blink(T, i * .3))
    for i in range(80):                                                      # the wisdom, a river of light on the wind
        u = rnd(2000 + i, 5); x = (u[0] * 2500 + T * (300 + 160 * u[2])) % 2500 - 250; drop = u[4] < .22
        y = 330 + 120 * math.sin(x / 280 + u[1] * 6.283 + T * .7) + (u[3] - .5) * 230 + (max(0, x - 500) * .42 * u[3] if drop else 0)
        mote(st, x, y, .5 + .7 * u[3], .5 + .5 * math.sin(T * 4 + i))


# ---------- 15. no one has all of it ----------
def _share_near(L):
    ground(L.at(0, GROUND), 2400, seed=23); hut(L.at(250, GROUND, 1.2), seed=2); hut(L.at(1700, GROUND, 1.3), seed=6); tree(L.at(1320, GROUND, 1.2), "acacia", seed=31)


def s_share(st):
    T = st.T; st.backdrop("gold", lamp=(.5, .5)); st.sun(960, 560, 190); st.rays(960, 560, 18, T * 2, v=18)
    st.layer("far", lambda L: (hills(L.at(0, 800), 2800, 110, seed=60), tree(L.at(700, 790, .5), "baobab", seed=3)), x=st.t * 3, tone=.3, blur=3)
    st.layer("near", _share_near)
    st.layer("web", lambda L: web(L.at(1340, 250), 230, 11, 7, seed=8), tone=.6, width=W)
    with st.pen(1330, 262, .36, 20, True, reach=700) as p: anansi(p, "crawl", dist=10 * math.sin(T * 1.5), mood="calm", gaze=(1, -1), t=T, blink=blink(T))
    with st.pen(1420, 300, .2, -30, reach=900) as p: anansi(p, "crawl", kid=True, mood="happy", gaze=(-1, -1), t=T)
    folk = ((480, FARMER, "reach", False, 0), (700, GRANDMA, "give", False, .5), (905, CHILD, "cheer", False, 1.0), (1130, ELDER, "give", True, 1.5), (1500, WOMAN, "reach", True, .8))
    hold = []
    for i, (x, look, q, flip, t0) in enumerate(folk):
        k = span(st.t, t0 * .5, t0 * .5 + 1.0)
        with st.pen(x, GROUND, flip=flip) as p: j = person(p, mix("stand", q, k), look, blink=blink(T, i * .21), talk=talk(T, C.L[17] + i, C.L[17] + i + .7) * .6)
        hold.append((at(x, GROUND, 1, j["handF"], flip), k))
    with st.pen(1010, GROUND, flip=True) as p: tortoise(p.at(0, 0, .8), st.t * 6)
    swap = span(T, C.L[17] + 1.6, C.L[17] + 3.0)                              # the child and the elder hand each other what they know
    for i, ((hx, hy), k) in enumerate(hold):
        x, y = hx + (10 if not folk[i][3] else -10), hy - 26
        if i in (2, 3): ox, oy = hold[5 - i][0]; e = swap; x = lerp(x, ox, e); y = lerp(y, oy - 26, e) - 90 * math.sin(math.pi * e) * (1 if i == 2 else -.4)
        mote(st, x, y + 5 * math.sin(T * 3 + i), 1.25, k * (.8 + .2 * math.sin(T * 5 + i * 2)))
    st.dust(30, seed=9, color=GOLD, a=.7)


# ---------- 16. the last card ----------
def s_end(st):
    T = st.T; st.backdrop("amber", lamp=(.5, .44), spread=1.1); st.rays(W / 2, H * .44, 16, T * 3.0, v=26); st.layer("frame", card_frame, width=W, tone=.9)
    st.text(W / 2, 350, "Everyone has a little,", 88, "puppet-italic", span(T, C.L[18] - .1, C.L[18] + .6))
    st.text(W / 2, 472, "and we are wisest when we share it.", 88, "puppet-italic", span(T, C.wisest2 - .3, C.wisest2 + .5))
    k = span(T, C.the_end, C.the_end + .8)
    with st.pen(W / 2, 600, reach=400, a=k) as p: flourish(p, 260)
    st.text(W / 2, 700, "THE END", 64, "puppet-bold", k, spacing=14); st.text(W / 2, 778, "an Akan tale from Ghana, retold in shadows", 36, "puppet-italic", span(T, C.the_end + .5, C.the_end + 1.3))
    with st.pen(400, 1009, .72) as p: anansi(p, mood="happy", hands={"a": (130, 250), "a_bend": 1}, gaze=(1, .5), t=T, blink=blink(T))
    with st.pen(1520, 1009, .44, flip=True) as p: anansi(p, kid=True, mood="happy", hands={"a": (130, 260), "a_bend": 1}, gaze=(1, .5), t=T)
    mote(st, 400 + 132 * .72, 1009 - 268 * .72 + 3 * math.sin(T * 3), 1.2, .9); mote(st, 1520 - 132 * .44, 1009 - 280 * .44 + 3 * math.sin(T * 3 + 1), 1.0, .9)
    st.dust(34, seed=10, color=GOLD, a=.8, drift=(18, -10))


SCENES = [(C.S_TITLE, s_title), (C.S_WEB, s_web, "curtain"), (C.S_VILLAGE, s_village), (C.S_FARM, s_farm), (C.S_RIVER, s_river), (C.S_POT, s_pot, "fade"),
          (C.S_FOREST, s_forest, "fade"), (C.S_TREE, s_tree), (C.S_FALL, s_fall, "cut"), (C.S_SON, s_son), (C.S_CLIMB, s_climb), (C.S_TOP, s_top),
          (C.S_HURL, s_hurl, "cut"), (C.S_BURST, s_burst, "cut"), (C.S_WIND, s_wind), (C.S_SHARE, s_share), (C.S_END, s_end)]

if __name__ == "__main__":
    run_show(SCENES, cast=sheet, no_caption=(18,))
