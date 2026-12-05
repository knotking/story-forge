"""The Story of Christmas: the Nativity as a shadow play, nineteen scenes, one for each one or two lines of narration.

A scene paints one frame back to front on the Stage `st`: the lit screen, the lights, far scenery (pale, soft, slow), near
scenery, the puppets, then the small lights in front. Every time comes from cues.py, which reads the narration, so the pictures
follow the words when the script changes. The people are dark paper; the angels and the star are pale paper over a glow."""
import math, random
from shadow import *
from puppets import *
from puppets import pose
from sfkit import DUR
from cast import *
import cues as C

DEEP = ((50, 84, 146), (8, 14, 44))                      # gels of this story: a deep night for pale figures to shine against,
DUSK = ((126, 100, 176), (30, 18, 66))                   # a violet evening,
FIELD = ((100, 142, 206), (12, 20, 58))                   # and the open fields under the stars
KNEEL = dict(legF=(86, 96), legB=(4, 104))
GSIT = dict(lean=-4, armF=(40, 60), armB=(20, 50), legF=(96, 14), legB=(70, 74))      # sitting on the ground


# ---------- helpers this story adds ----------
def talk(T, a, b): return abs(math.sin(T * 11.5)) * .9 if a < T < b else 0.0
def blink(T, k=0.0): return (T * .31 + k) % 1.0 < .035
def at(x, y, s, j, flip=False): return (x + (-j[0] if flip else j[0]) * s, y - j[1] * s)       # a joint's place on the screen
def kneeling(q, lean=10): return dict(pose(q), lean=lean, **KNEEL)


def puppet(st, x, y, q, look, s=1.0, flip=False, a=1.0, speak=0.0, prop=None, reach=560):
    """One of the people at (x, y); prop(p, joints) cuts what they hold with the same pen. Returns the joints."""
    with st.pen(x, y, s, flip=flip, a=a, reach=reach) as p:
        j = dressed(p, q, look, speak, blink(st.T, x * .013))
        if prop: prop(p, j)
    return j


def with_staff(top=400, crook=False): return lambda p, j: staff(p, j["handF"], top, crook)
def with_gift(kind): return lambda p, j: gift(p.at(j["handF"][0] + 8, j["handF"][1] + 2), kind)


def great_star(st, x, y, s=1.0, a=1.0, tail=2.6):
    """The star: a wide cold halo, long soft rays (the one pointing down the longest), and a bright cut star at the heart."""
    if a <= 0: return
    T = st.T; tw = .92 + .08 * math.sin(T * 2.3)
    st.glow(x, y, 430 * s * tw, (170, 204, 255), .34 * a); st.glow(x, y, 180 * s, (255, 244, 214), .7 * a)
    with st.pen(x, y, s, 22.5, reach=420, color=PALE, a=.22 * a, soft=5) as p: star(p, 210 * tw, 8, .07, 1.5)
    with st.pen(x, y, s, reach=760, color=PALE, a=.5 * a, soft=4) as p: star(p, 150, 8, .1, 2.2, tail=tail)
    with st.pen(x, y, s, reach=200, color=(255, 252, 238), a=a) as p: star(p, 48 * tw, 8, .34, 1.7)
    st.spark(x, y, 30 * s, (255, 255, 255), a)


def lit_angel(st, x, y, s=1.0, flap=0.0, q="bless", a=1.0, flip=False, sway=0.0, light=1.0):
    """An angel of pale paper with its own light around it. (x, y) is the hem of its robe."""
    if a <= 0: return
    st.glow(x, y - 250 * s, 430 * s, GOLD, .42 * a * light); st.glow(x, y - 270 * s, 190 * s, (255, 248, 226), .5 * a * light)
    with st.pen(x, y, s, flip=flip, reach=720, color=PALE, a=a) as p: angel(p, flap, q, sway=sway)


def motes(st, x, y, n=10, seed=1, rise=260, spread=200, a=1.0, size=1.0):
    st.embers(x, y, n, seed, rise, spread, GOLD, size, a)


def rider(p, seat, q, look, s=.72):
    dressed(p.at(seat[0] - 5, seat[1] - hip_height(q, look) * s + 5, s), q, look)


def camel_rider(st, x, y, s, dist, look, q=RIDE, flip=False, a=1.0):
    with st.pen(x, y, s, flip=flip, a=a, reach=720) as p: c = camel(p, dist); rider(p, c["seat"], q, look)


def donkey_mary(st, x, y, s, dist, still=False, q=RIDE):
    with st.pen(x, y, s, reach=620) as p:
        d = donkey(p.at(0, 0, 1.5), dist / 1.5, still, cloth=True); dressed(p.at(d["back"][0] * 1.5 - 6, d["back"][1] * 1.5 - hip_height(q, MARY) + 6), q, MARY)


def far_town(L, x0, x1, y, seed=1, s=.45, hill=None):
    town(L, x0, x1, y, seed, s, trees=True)
    L.at(0, y).poly([(x0 - 60, 4), (x1 + 60, 4), (x1 + 160, -400), (x0 - 160, -400)])


# ---------- 0. the title ----------
def _title_town(L):
    hills(L.at(0, 1010), 2000, 60, seed=2, wl=1300); far_town(L, 200, 1750, 962, seed=7, s=.5)


def s_title(st):
    t = st.t; st.backdrop(DEEP, lamp=(.5, .26)); st.stars(60, seed=2, ymax=700, a=.8); great_star(st, W / 2, 232, .8, ease(t / 1.6), tail=1.25)
    st.layer("frame", card_frame, width=W, color=(255, 232, 190), tone=.55); st.layer("town", _title_town, width=W)
    cream = (255, 236, 200)
    st.text(W / 2, 520, "THE STORY OF CHRISTMAS", 104, "puppet-bold", ease((t - .5) / .9), color=cream, spacing=7)
    with st.pen(W / 2, 612, reach=400, color=cream, a=ease((t - 1.0) / .7)) as p: flourish(p, 270)
    st.text(W / 2, 682, "a shadow play", 46, "puppet-italic", ease((t - 1.4) / .8), color=cream)


# ---------- 1. Nazareth: Mary at the well ----------
def _naz_far(L):
    hills(L.at(0, 770), 3000, 110, seed=3, wl=1300); far_town(L, 250, 1250, 704, seed=3, s=.42)
    for x in (1420, 1560, 2100): cypress(L.at(x, 720), 130)


def _naz_mid(L):
    hills(L.at(0, 860), 3000, 50, seed=5, wl=1500)
    house(L.at(420, 850), 250, 210, seed=2, upper=True); house(L.at(690, 856), 200, 150, seed=5, dome=True); house(L.at(1930, 852), 260, 230, seed=8)
    tree(L.at(980, 856, .8), "palm", seed=3); tree(L.at(1640, 856, .7), "round", seed=4); cypress(L.at(250, 850), 330)


def _naz_near(L):
    ground(L.at(0, GROUND), 2800, seed=2); tree(L.at(250, GROUND, 1.05), "round", seed=12); well(L.at(1420, GROUND)); rock(L.at(1790, GROUND), 150, 50, seed=3); reeds(L.at(1620, GROUND, .7), 6, seed=2, h=110)


def s_nazareth(st):
    T = st.T; cam = st.t * 12; st.backdrop("gold", "dawn", .35, lamp=(.62, .38)); st.sun(1500, 300, 100)
    st.layer("far", _naz_far, x=cam * .15, tone=.3, blur=3); st.layer("mid", _naz_mid, x=cam * .45, tone=.56, blur=1.2); st.layer("near", _naz_near, x=cam)
    for i in range(3):
        with st.pen(500 + i * 110 + st.t * 50, 210 + i * 44 + 14 * math.sin(T * 1.8 + i), .6) as p: bird(p, T * 9 + i)
    go = span(st.t, 0, st.dur - 1.6); x = lerp(520, 1150, go); d = x - 520
    puppet(st, x - cam, GROUND, mix(walk(d, 350, base="carry"), "carry", span(go, .93, 1)), MARY, prop=lambda p, j: jar(p.at(j["handF"][0] + 12, j["handF"][1] - 30, .72)))
    st.dust(18, seed=2)


# ---------- 2. the angel Gabriel ----------
def _gab_far(L):
    hills(L.at(0, 800), 2800, 110, seed=14, wl=1200); far_town(L, 500, 1300, 740, seed=5, s=.4)


def _gab_near(L):
    ground(L.at(0, GROUND), 2400, seed=6); house(L.at(1730, GROUND), 470, 500, seed=4, upper=True); tree(L.at(130, GROUND, .95), "round", seed=9); jar(L.at(1420, GROUND, 1.2))


def s_gabriel(st):
    T = st.T; app = span(T, C.S_GAB + .3, C.gabriel + .5); st.backdrop(DUSK, lamp=(.66, .5)); st.stars(40, seed=3, ymax=520, a=.7)
    ax, ay = lerp(330, 680, app), lerp(360, GROUND - 60, app) + 9 * math.sin(T * 1.3)
    st.rays(ax, ay - 300, 14, T * 4, v=int(26 * app), color=GOLD)
    st.layer("far", _gab_far, x=st.t * 2, tone=.34, blur=3); st.layer("near", _gab_near)
    st.glow(1190, GROUND - 190, 330, GOLD, .3 * app)
    startle = pulse(T, C.gabriel - .2, C.afraid + .2, .5); calm = span(T, C.afraid, C.afraid + 1.1); kn = span(T, C.jesus - .5, C.jesus + .6)
    q = mix(mix(mix("stand", "fear", .55 * startle), HEART, calm), PRAY, kn)
    puppet(st, 1190, GROUND, q, MARY, flip=True)
    lit_angel(st, ax, ay, .92, T * 2.2, "herald" if T < C.L[2] - .2 else "bless", a=span(T, C.S_GAB + .2, C.S_GAB + 1.2), sway=1 - app)
    motes(st, ax, ay - 40, 12, 3, 380, 320, app); st.dust(16, seed=4, color=GOLD, a=.5 * app)


# ---------- 3. Joseph the carpenter ----------
def _shop(L):
    p = L.at(0, 0)
    p.poly([(-20, 20), (120, 20), (140, -400), (112, -1100), (-20, -1100)]); p.poly([(1940, 20), (1810, 20), (1790, -500), (1816, -1100), (1940, -1100)])
    p.poly([(-20, 20), (1940, 20), (1940, -92), (-20, -78)]); p.limb((100, -150), (1840, -166), 15, 13)
    x, y = 430, -330; p.line([(x - 60, -160), (x - 60, y)], 2); p.line([(x + 60, -164), (x + 60, y - 6)], 2)                 # a saw on its strings
    p.poly([(x - 90, y), (x + 92, y - 6), (x + 92, y - 40), (x - 90, y - 26)])
    for k in range(18): p.poly([(x - 88 + k * 10, y - 27 - k * .8), (x - 83 + k * 10, y - 40 - k * .8), (x - 78 + k * 10, y - 28 - k * .8)])
    p.ring(x - 104, y - 12, 15, 5)
    x = 1240; p.line([(x, -164), (x, -260)], 2); p.poly([(x - 8, -260), (x + 8, -260), (x + 8, -420), (x + 110, -420), (x + 110, -436), (x - 8, -436)])     # a square
    p.limb((1480, -500), (1800, -500), 7)
    for i in range(3): jar(p.at(1540 + i * 100, -493, .8 + .1 * (i % 2)))
    ground(L.at(0, GROUND), 2000, seed=9, bump=2, tufts=False)
    for i in range(4): p.limb((190 + i * 34, -GROUND + 4), (220 + i * 30, -GROUND + 360 - i * 20), 6, 4)                    # planks by the wall


def s_joseph(st):
    T = st.T; fl = .94 + .06 * math.sin(T * 6); st.backdrop("amber", lamp=(.52, .5)); st.glow(900, 520, 620, (255, 214, 150), .3 * fl)
    st.layer("room", _shop, width=W)
    work = 1 - span(T, C.gentle - .5, C.gentle + .2); beat = max(0.0, math.sin(T * 5.2)) ** 2 * work
    q = mix(dict(lean=14, head=-8, armF=(70 + 56 * beat, 30), armB=(50, 30)), "stand", 1 - work)
    puppet(st, 700, GROUND, q, JOSEPH, prop=lambda p, j: mallet(p.at(j["handF"][0], j["handF"][1], 1, -70 - 40 * beat + 70 * (1 - work))))
    st.layer("bench", lambda L: bench(L.at(930, GROUND)), width=W)
    go = span(st.t, .2, 2.8); x = lerp(1720, 1420, go)
    puppet(st, x, GROUND, mix(walk(1720 - x, 350, base="carry"), "carry", span(go, .9, 1)), MARY, flip=True, prop=lambda p, j: jar(p.at(j["handF"][0] + 12, j["handF"][1] - 30, .72)))
    st.dust(22, seed=6)


# ---------- 4. the emperor's order ----------
def _dec_far(L):
    hills(L.at(0, 800), 2800, 90, seed=21, wl=1400); far_town(L, 700, 2100, 748, seed=9, s=.42)


def _dec_mid(L):
    hills(L.at(0, 868), 2800, 30, seed=22); house(L.at(960, 866), 300, 260, seed=3, upper=True); house(L.at(1300, 866), 230, 190, seed=6, dome=True); house(L.at(1720, 866), 320, 300, seed=12)
    tree(L.at(1130, 866, .8), "palm", seed=5); cypress(L.at(1510, 866), 360)


def _dec_near(L):
    ground(L.at(0, GROUND), 2400, seed=11, tufts=False); L.at(600, GROUND).poly([(-120, -4), (-120, 28), (-92, 28), (-92, 66), (92, 66), (92, 28), (120, 28), (120, -4)])


def s_decree(st):
    T = st.T; st.backdrop("parchment", "amber", .5, lamp=(.5, .4))
    st.layer("far", _dec_far, x=st.t * 2, tone=.28, blur=3); st.layer("mid", _dec_mid, x=st.t * 4, tone=.5, blur=1.4)
    st.layer("empire", lambda L: columns(L.at(250, GROUND), 590), tone=.74, blur=.6, width=W); st.layer("near", _dec_near, width=W)
    read = talk(T, C.L[4], C.E[4]); up = span(T, C.order - .4, C.order + .2) * (1 - span(T, C.everyone - .3, C.everyone + .3))
    puppet(st, 400, GROUND, "stand", dict(HERALD, pattern="dots"), s=.96, prop=lambda p, j: p.limb((j["handF"][0] + 6, 2), (j["handF"][0] + 10, 470), 3.4, 2.6) or p.poly([(j["handF"][0] + 2, 464), (j["handF"][0] + 10, 520), (j["handF"][0] + 18, 464)]))
    puppet(st, 600, GROUND - 66, mix("carry", "point", .8 * up), HERALD, speak=read, prop=lambda p, j: scroll(p.at(j["handB"][0] + 6, j["handB"][1] + 22)))
    for x, look, q, s in ((1090, TOWN_OLD, "think", .9), (1330, TOWN_WOMAN, "stand", .9), (1580, TOWN_MAN, "stand", .92), (1760, TOWN_WOMAN, HEART, .88)):      # the back row, paler
        puppet(st, x, GROUND - 16, q, look, s=s, flip=True, a=.58)
    turn = span(T, C.everyone + .9, C.everyone + 1.5) > .5
    puppet(st, 980, GROUND, mix("stand", "look_up", .6), TOWN_CHILD, flip=True)
    puppet(st, 1215, GROUND, mix("stand", "think", span(T, C.everyone, C.everyone + .8)), JOSEPH, flip=not turn)
    puppet(st, 1450, GROUND, mix("stand", HEART, span(T, C.everyone + .3, C.everyone + 1.2)), MARY, flip=True)
    st.dust(18, seed=8)


# ---------- 5. the long road to Bethlehem ----------
def _road_far(L):
    hills(L.at(0, 790), 4300, 150, seed=31, wl=1500); far_town(L, 2050, 2700, 700, seed=13, s=.36)


def _road_mid(L):
    hills(L.at(0, 860), 4300, 70, seed=32, wl=1100)
    for i, x in enumerate((300, 1150, 1500, 2300, 3100, 3600)): (tree(L.at(x, 852, .75), "palm", seed=i + 2) if i % 2 == 0 else cypress(L.at(x, 852), 300))
    tree(L.at(1900, 852, .7), "round", seed=3)


def _road_near(L):
    ground(L.at(0, GROUND), 4300, seed=14)
    for i, x in enumerate((180, 1500, 2500, 3400)): rock(L.at(x, GROUND), 120 + i * 24, 44, seed=i + 4)
    tree(L.at(2050, GROUND, 1.0), "palm", seed=16); reeds(L.at(3000, GROUND, .8), 7, seed=4, h=120)


def s_road(st):
    T = st.T; k = st.t / st.dur; cam = st.t * 120; st.backdrop("dawn", "teal", .45 + .5 * k, lamp=(.72, .52)); st.stars(40, seed=5, ymax=480, a=.2 + .6 * k)
    great_star(st, 1620, 190, .42, .35 + .45 * k, tail=1.4)
    st.layer("far", _road_far, x=cam * .1, tone=.28, blur=3, width=4400); st.layer("mid", _road_mid, x=cam * .38, tone=.54, blur=1.3, width=4400); st.layer("near", _road_near, x=cam, width=4400)
    donkey_mary(st, 760, GROUND, 1.0, cam)
    puppet(st, 1130, GROUND, walk(cam, 388, base=dict(lean=4, armF=(44, 46), armB=(-10, 12))), JOSEPH, prop=with_staff(410))
    st.dust(12, seed=10, a=.35)


# ---------- 6. no room at the inn ----------
def _inn_far(L):
    hills(L.at(0, 820), 2800, 60, seed=41); far_town(L, 0, 2300, 776, seed=21, s=.5)


def _inn_mid(L):
    town(L, -60, 1150, 876, seed=17, s=.95, trees=True)


def _inn(L):
    p = L.at(1110, GROUND)
    p.poly([(-8, -8), (0, 600), (900, 600), (900, -8)]); p.poly([(-12, 600), (-12, 616), (900, 616), (900, 600)]); p.poly([(-12, 616), (-8, 632), (10, 632), (14, 616)])
    p.poly([(470, 600), (470, 800), (900, 800), (900, 600)]); p.poly([(462, 800), (462, 814), (900, 814), (900, 800)])
    arch(p, 220, -8, 104, 366); arch(p, 600, 660, 22, 84)
    for x in (60, 420, 560, 700): arch(p, x, 410, 22, 84)
    for k in range(33): p.disc(22 + k * 26, 582, 3, 0)
    p.limb((90, 372), (350, 372), 5);
    for k in range(9): p.poly([(98 + k * 28, 372), (112 + k * 28, 346), (126 + k * 28, 372)])                       # an awning's fringe
    ground(L.at(0, GROUND), 2400, seed=16, tufts=False)


def s_inn(st):
    T = st.T; fl = .94 + .06 * math.sin(T * 7); st.backdrop("teal", "night", .5, lamp=(.3, .36)); st.stars(60, seed=7, ymax=560)
    great_star(st, 560, 170, .4, .7, tail=1.3)
    st.layer("far", _inn_far, x=st.t * 2, tone=.3, blur=3); st.glow(520, 760, 420, WARM, .3); st.layer("mid", _inn_mid, tone=.6, blur=1.2)
    with st.pen(1330, GROUND, reach=420, color=(255, 198, 112), a=.92) as p: arch(p, 0, -8, 106, 370, 255)        # the lit doorway and windows
    st.glow(1330, GROUND - 190, 380, (255, 190, 100), .7 * fl)
    for x, y in ((1170, 450), (1530, 450), (1670, 450), (1810, 450), (1710, 200)): st.glow(x, y, 80, (255, 200, 120), .95 * fl)
    st.layer("inn", _inn, width=W + 100)
    no = span(T, C.noroom - .5, C.noroom + .2); shake = 9 * math.sin((T - C.noroom) * 7) * pulse(T, C.noroom - .3, C.inn + .5, .3)
    q = mix("stand", dict(lean=4, head=-4 + shake, armF=(58, 30), armB=(-34, 20)), no)
    j = puppet(st, 1330, GROUND, q, INNKEEPER, s=.94, flip=True, speak=talk(T, C.noroom - .2, C.inn + .4) * .6)
    ask = span(st.t, .2, 1.2) * (1 - .6 * span(T, C.inn, C.inn + 1.0))
    puppet(st, 900, GROUND, mix("stand", mix("give", "sad", span(T, C.inn + .2, C.inn + 1.2)), max(ask, span(T, C.inn + .2, C.inn + 1.2))), JOSEPH)
    donkey_mary(st, 520, GROUND, 1.0, 0, still=True)
    st.fireflies(6, seed=3, color=(255, 220, 150), a=.4)


# ---------- the stable (three scenes share it) ----------
def stable_light(st, cx, s=1.0, warm=1.0, key="stable", back=True):
    """The warm room: amber lamp light inside the frame, against the cold night around it. Then the pale back sheet."""
    with st.pen(cx, GROUND, s, reach=1000, color=(255, 166, 66), a=.62 * warm, soft=int(22 * s) + 2) as p: p.poly([(-500, 0), (-500, 520), (0, 716), (500, 520), (500, 0)])
    st.glow(cx, GROUND - 250 * s, 640 * s, (255, 150, 60), .42 * warm); st.glow(cx + 200 * s, GROUND - 432 * s, 210 * s, (255, 228, 164), .95 * warm)
    if back: st.layer(key + " back", lambda L: stable_back(L.at(cx, GROUND, s)), tone=.42, blur=1.2, width=W)


def stable_roof(st, cx, s=1.0, key="stable"):
    st.layer(key + " front", lambda L: stable_front(L.at(cx, GROUND, s)), width=W)


def child_light(st, x, y, s=1.0, a=1.0):
    st.glow(x, y, 210 * s, GOLD, .75 * a); st.glow(x, y, 80 * s, (255, 250, 226), .8 * a)


def _stable_far(L):
    hills(L.at(0, 830), 2800, 90, seed=51, wl=1400); far_town(L, -100, 520, 790, seed=23, s=.4); far_town(L, 1500, 2100, 800, seed=29, s=.4)


def _stable_ground(L):
    ground(L.at(0, GROUND), 2400, seed=18)


def stable_night(st, sx, sy, s_star=.8, a_star=1.0, tail=2.2, gel2k=.0, lamp=None):
    st.backdrop(DEEP, "teal", gel2k, lamp=lamp or (sx / W, .2)); st.stars(70, seed=9, ymax=600); great_star(st, sx, sy, s_star, a_star, tail)
    st.layer("far", _stable_far, tone=.34, blur=3, width=W)


# ---------- 7. the child is born ----------
def s_birth(st):
    T = st.T; cx, s = 960, .97; born = span(T, C.born - .3, C.born + .7); lay = span(T, C.laid - .1, C.manger + .25)
    stable_night(st, cx, 84, .66, .45 + .55 * born, tail=1.9); stable_light(st, cx, s, .8 + .2 * born)
    with st.pen(655, GROUND, s * 1.25, a=.5, reach=420) as p: donkey(p, 0, True, graze=.25)
    with st.pen(1320, GROUND, s * 1.15, flip=True, a=.5, reach=420) as p: ox(p, graze=.55)
    st.layer("ground", _stable_ground, width=W)
    mq = mix(mix(kneeling(HEART), kneeling(CRADLE, 6), born), mix(kneeling("give", 16), PRAY, span(T, C.manger + .2, C.manger + 1.2)), lay)
    with st.pen(790, GROUND, s) as p: j = dressed(p, mq, MARY)
    hand = at(790, GROUND, s, j["handF"]); crib = (cx - 2 * 1.25 * s, GROUND - 80 * 1.25 * s)
    bx, by = lerp(hand[0] + 4, crib[0], lay), lerp(hand[1] + 8, crib[1], lay) - 46 * math.sin(math.pi * lay)
    child_light(st, bx + 6, by - 14, s, born)
    with st.pen(cx, GROUND, s * 1.25, reach=260) as p: manger(p, child=False)
    if born > 0:
        with st.pen(bx, by, s * 1.25, lerp(14, 0, lay), a=born, reach=120) as p: baby(p.at(0, 0) if lay < 1 else p)
    puppet(st, 1150, GROUND, mix("stand", dict(lean=10, head=-16, armF=(44, 46), armB=(-6, 12)), born), JOSEPH, s=s, flip=True, prop=with_staff(410))
    stable_roof(st, cx, s)
    motes(st, bx, by - 30, 9, 4, 300, 240, born * .9, .8); st.dust(14, seed=12, color=GOLD, a=.45 * born)


# ---------- 8. shepherds in the fields ----------
def _field_far(L):
    hills(L.at(0, 800), 3000, 120, seed=61, wl=1300); far_town(L, 1480, 1900, 730, seed=31, s=.3)


def _field_mid(L):
    hills(L.at(0, 866), 3000, 60, seed=62, wl=1000); tree(L.at(330, 850, .75), "round", seed=5); tree(L.at(1240, 856, .6), "round", seed=8); cypress(L.at(1900, 850), 260)


def _field_near(L):
    ground(L.at(0, GROUND), 2400, seed=22); rock(L.at(585, GROUND), 120, 62, seed=6); rock(L.at(1860, GROUND), 170, 54, seed=2)


FLOCK = ((1260, 1.5, False, 1.0, 2), (1480, 1.5, True, 0.0, 3), (1790, 1.45, False, .7, 5), (290, 1.5, True, 1.0, 7), (90, 1.4, False, 0, 8))


def field(st, wake=0.0, star_a=.7, star_s=.36, light=0.0):
    st.layer("far", _field_far, x=st.T * 0, tone=.32, blur=3); st.layer("mid", _field_mid, tone=.55, blur=1.3)
    st.fire(770, GROUND - 6, .8); st.layer("near", _field_near, width=W)
    with st.pen(770, GROUND) as p: logs(p, .8)
    for i, (x, s, flip, gz, seed) in enumerate(FLOCK):
        with st.pen(x, GROUND, s, flip=flip, reach=200) as p: sheep(p, 0, True, graze=gz * (1 - wake), seed=seed)
    with st.pen(1640, GROUND, 1.5, reach=160) as p: sheep(p, 0, True, graze=.3 * (1 - wake), seed=4, lamb=True)
    with st.pen(430, GROUND, 1.05, flip=True, reach=220) as p: beast(p, "dog", 0, still=True)


def s_field(st):
    T = st.T; st.backdrop(FIELD, lamp=(.5, .42)); st.stars(90, seed=11, ymax=640); great_star(st, 1650, 300, .36, .7, tail=1.3)
    field(st)
    puppet(st, 590, GROUND - 46, mix("sit", "think", .5), SHEP_OLD)
    puppet(st, 945, GROUND, GSIT, SHEP_BOY, flip=True)
    puppet(st, 1090, GROUND, dict(lean=6, armF=(40, 60), armB=(-8, 12)), SHEP_YOUNG, flip=True, prop=with_staff(400, True))


# ---------- 9. the angel of the Lord ----------
def s_angel(st):
    T = st.T; app = span(T, C.appeared - .5, C.appeared + .7); calm = span(T, C.afraid2 - .2, C.afraid2 + 1.0); tell = span(T, C.tonight - .2, C.tonight + .6)
    st.backdrop(FIELD, "gold", .1 * app, lamp=(.5, .42)); st.stars(90, seed=11, ymax=640); great_star(st, 1650, 300, lerp(.36, .56, tell), lerp(.7, 1, tell), tail=1.3 + .5 * tell)
    ax, ay = 830, lerp(300, 560, app) + 10 * math.sin(T * 1.2)
    st.rays(ax, ay - 290, 16, T * 3, v=int(30 * app), color=GOLD)
    field(st, wake=app)
    st.glow(760, GROUND - 160, 700, GOLD, .16 * app)
    fear = app * (1 - calm)
    puppet(st, 590, lerp(GROUND - 46, GROUND, calm), mix(mix("sit", "shade", fear), kneeling("look_up", -2), calm), SHEP_OLD)
    puppet(st, 945, GROUND, mix(mix(GSIT, "fear", fear), mix("look_up", "cheer", .35), calm), SHEP_BOY, flip=True)
    puppet(st, 1090, GROUND, mix(mix(dict(lean=6, armF=(40, 60), armB=(-8, 12)), dict(pose("shade"), armF=(40, 60)), fear), dict(pose("look_up"), armF=(40, 60)), calm), SHEP_YOUNG, flip=True, prop=with_staff(400, True))
    lit_angel(st, ax, ay, .9, T * 2.4, "herald" if T < C.tonight - .2 else "bless", a=span(T, C.appeared - .5, C.appeared + .3), sway=1 - app)
    motes(st, ax, ay - 60, 14, 6, 420, 380, app); st.dust(16, seed=14, color=GOLD, a=.5 * app)


# ---------- 10. a sky full of angels ----------
HOST = ((960, 560, .58, "herald"), (430, 500, .44, "horn"), (1490, 500, .44, "horn"), (700, 330, .34, "pray"), (1220, 330, .34, "pray"),
        (190, 300, .32, "herald"), (1730, 300, .32, "herald"), (960, 230, .28, "horn"), (480, 190, .25, "pray"), (1440, 190, .25, "pray"), (250, 640, .36, "pray"), (1670, 640, .36, "pray"))


def _host_near(L):
    hills(L.at(0, GROUND + 14), 2400, 60, seed=71, wl=1700); grass(L.at(0, GROUND - 20), 2000, 5, 18, 17)


def s_host(st):
    T = st.T; st.backdrop(DEEP, "gold", .05 * span(T, C.glory - .4, C.glory + 1), lamp=(.5, .2)); st.stars(70, seed=13, ymax=700, a=.8)
    st.rays(W / 2, -60, 22, T * 2.2, v=int(24 * span(st.t, 0, 1.6)), color=GOLD)
    for i, (x, y, s, q) in enumerate(sorted(HOST, key=lambda h: h[2])):
        a = span(T, C.S_HOST + i * .22, C.S_HOST + .9 + i * .22); yy = y + 8 * math.sin(T * 1.2 + i * 1.7) - 40 * (1 - a)
        lit_angel(st, x, yy, s, T * 2.6 + i, q, a=a * lerp(.72, 1, clamp((s - .25) / .3)), flip=x > 960 or (x == 960 and i % 2 == 0 and s < .5), light=.75)
    st.layer("near", _host_near, width=W)
    for x, look, q, flip in ((820, SHEP_OLD, kneeling("look_up", -4), False), (935, SHEP_BOY, "cheer", False), (1060, SHEP_YOUNG, "look_up", True)):
        puppet(st, x, GROUND - 22, q, look, s=.5, flip=flip)
    for x, flip, seed in ((640, False, 2), (720, True, 3), (1170, False, 5), (1250, True, 6)):
        with st.pen(x, GROUND - 20, .8, flip=flip, reach=200) as p: sheep(p, 0, True, seed=seed)
    st.dust(34, seed=16, color=GOLD, a=.7 * span(T, C.sky, C.glory)); motes(st, W / 2, 760, 12, 9, 520, 1500, span(T, C.glory, C.glory + 1))


# ---------- 11. the shepherds hurry to Bethlehem ----------
def _hurry_far(L):
    hills(L.at(0, 810), 4300, 110, seed=81, wl=1500); far_town(L, 1500, 2300, 742, seed=33, s=.42)


def _hurry_mid(L):
    hills(L.at(0, 866), 4300, 60, seed=82, wl=1100)
    for i, x in enumerate((500, 1300, 2200, 2900, 3700)): tree(L.at(x, 856, .7), "round" if i % 2 else "palm", seed=i + 11)


def _hurry_near(L):
    ground(L.at(0, GROUND), 4400, seed=24)
    for i, x in enumerate((700, 2100, 3300)): rock(L.at(x, GROUND), 130, 46, seed=i + 9)


def s_hurry(st):
    T = st.T; cam = st.t * 330; st.backdrop(FIELD, "teal", .4, lamp=(.8, .3)); st.stars(70, seed=15, ymax=600); great_star(st, 1560, 230, .6, 1, tail=1.6)
    st.layer("far", _hurry_far, x=cam * .08, tone=.32, blur=3, width=4500); st.layer("mid", _hurry_mid, x=cam * .36, tone=.55, blur=1.3, width=4500); st.layer("near", _hurry_near, x=cam, width=4500)
    for x, s, seed in ((250, 1.4, 2), (120, 1.3, 3)):
        with st.pen(x, GROUND, s, reach=200) as p: sheep(p, cam / s, seed=seed)
    puppet(st, 520, GROUND, walk(cam, 252, 32, base="carry"), SHEP_BOY, prop=lambda p, j: sheep(p.at(j["handF"][0] - 6, j["handF"][1] - 22, .9), 0, True, lamb=True))
    puppet(st, 760, GROUND, walk(cam + 60, 372, 32, 30), SHEP_OLD)
    puppet(st, 1010, GROUND, walk(cam + 150, 380, 34, base=dict(lean=10, armF=(60, 40), armB=(-20, 14), head=10)), SHEP_YOUNG, prop=with_staff(400, True))
    with st.pen(1240, GROUND - 6 * abs(math.sin(cam * .03)), 1.05, reach=220) as p: beast(p, "dog", cam / 1.05)


# ---------- 12. they find the child ----------
def s_found(st):
    T = st.T; cx, s = 1090, .86; come = span(st.t, 0, 1.7); off = lerp(-300, 0, come); arr = span(come, .86, 1)
    stable_night(st, cx, 112, .78, 1, tail=1.9); stable_light(st, cx, s)
    with st.pen(1330, GROUND, s * 1.15, flip=True, a=.5, reach=420) as p: ox(p, graze=.4)
    st.layer("ground", _stable_ground, width=W)
    crib = (cx - 2 * 1.25 * s, GROUND - 80 * 1.25 * s); child_light(st, crib[0] + 6, crib[1] - 14, s)
    with st.pen(cx, GROUND, s * 1.25, reach=260) as p: manger(p)
    puppet(st, 1262, GROUND, PRAY, MARY, s=s, flip=True)
    puppet(st, 1400, GROUND, dict(lean=6, head=-8, armF=(44, 46), armB=(-6, 12)), JOSEPH, s=s, flip=True, prop=with_staff(410))
    d = (off + 300) / s
    puppet(st, 905 + off, GROUND, mix(walk(d, 372), kneeling(HEART), arr), SHEP_OLD, s=s)
    puppet(st, 745 + off, GROUND, mix(walk(d + 50, 380, base=dict(armF=(40, 60), armB=(-8, 12))), dict(lean=16, head=-14, armF=(40, 60), armB=(30, 80)), arr), SHEP_YOUNG, s=s, prop=with_staff(400, True))
    puppet(st, 560 + off, GROUND, mix(walk(d + 90, 252, base="carry"), "carry", arr), SHEP_BOY, s=s, prop=lambda p, j: sheep(p.at(j["handF"][0] - 6, j["handF"][1] - 22, .9), 0, True, lamb=True))
    with st.pen(400 + off, GROUND, 1.25, reach=200) as p: sheep(p, d / 1.25 * (1 - arr), arr > .5, seed=2)
    stable_roof(st, cx, s)
    motes(st, crib[0], crib[1] - 30, 9, 4, 300, 240, .9, .8); st.dust(12, seed=12, color=GOLD, a=.4)


# ---------- 13. wise men in the east ----------
def ridge_y(x): return 742 - 20 * math.sin(x / 520 + .6) - 10 * math.sin(x / 190)


def _east_far(L):
    hills(L.at(0, 800), 2800, 110, seed=91, wl=1700)


def _east_ridge(L):
    L.poly([(-100, 1200)] + [(x, ridge_y(x) + 4) for x in range(-100, 2140, 20)] + [(2100, 1200)])
    tree(L.at(1790, ridge_y(1790) + 10, .78), "palm", seed=4); tree(L.at(1880, ridge_y(1880) + 12, .6), "palm", seed=9)


def s_east(st):
    T = st.T; rise = span(T, C.S_EAST + .6, C.star + 1.2); st.backdrop("teal", "night", .55, lamp=(.4, .52)); st.stars(80, seed=17, ymax=640)
    st.moon(760, 520, 285); great_star(st, 1540, lerp(430, 180, rise), .72, .25 + .75 * rise, tail=1.8)
    st.layer("far", _east_far, x=st.t * 3, tone=.3, blur=3); st.layer("ridge", _east_ridge, width=W + 200)
    point = span(T, C.star - .2, C.star + .6) * (1 - span(T, C.followed, C.followed + .8))
    for i, look in enumerate((WISE_3, WISE_2, WISE_1)):
        x = 170 + i * 330 + st.t * 44; q = mix(RIDE, dict(RIDE, armF=(118, 8), head=14), point) if i == 2 else mix(RIDE, dict(RIDE, head=16), point)
        camel_rider(st, x, ridge_y(x) + 8, .76, (x - 170 - i * 330 + i * 70) / .76, look, q)
    st.dusk(170, .5)


# ---------- 14. the star stops ----------
def _follow_far(L):
    hills(L.at(0, 872), 2800, 56, seed=101, wl=1500)


def _follow_town(L):
    hills(L.at(0, 880), 2800, 20, seed=102); town(L, 930, 2100, 874, seed=37, s=.72)


def _follow_near(L):
    ground(L.at(0, GROUND), 2400, seed=26); tree(L.at(120, GROUND, 1.0), "palm", seed=19); rock(L.at(820, GROUND), 120, 40, seed=3)


def s_follow(st):
    T = st.T; go = span(T, C.S_FOLLOW - .6, C.stopped + .1); halt = span(T, C.stopped, C.stopped + 1.3); bx = 1330
    st.backdrop(DEEP, "teal", .6, lamp=(.5, .46)); st.stars(80, seed=19, ymax=620)
    great_star(st, lerp(640, bx, go), 236 - 50 * math.sin(math.pi * go), lerp(.6, .82, halt), 1, tail=lerp(1.5, 3.3, halt))
    st.layer("far", _follow_far, tone=.3, blur=3); st.glow(1500, 770, 520, WARM, .28); st.layer("town", _follow_town, tone=.58, blur=1.2, width=W + 300)
    stable_light(st, bx, .42, .7 + .3 * halt, back=False); st.layer("near", _follow_near, width=W); stable_roof(st, bx, .42)
    for i, look in enumerate((WISE_3, WISE_2, WISE_1)):
        x = 180 + i * 215 + st.t * 34; camel_rider(st, x, GROUND, .52, (st.t * 34 + i * 60) / .52, look, mix(RIDE, dict(RIDE, head=18), .6))
    motes(st, bx, GROUND - 120, 6, 5, 240, 160, halt * .8, .7)


# ---------- 15. gold, frankincense and myrrh ----------
def s_gifts(st):
    T = st.T; cx, s = 820, .86
    stable_night(st, cx, 112, .78, 1, tail=1.9, gel2k=.5, lamp=(.8, .5)); stable_light(st, cx, s)
    with st.pen(560, GROUND, s * 1.25, a=.5, reach=420) as p: donkey(p, 0, True, graze=.2)
    camel_rider_free = st.pen(1790, GROUND, .95, flip=True, a=.5, reach=720)
    with camel_rider_free as p: camel(p, 0, True)
    st.layer("ground", _stable_ground, width=W)
    crib = (790 - 2 * 1.25 * s, GROUND - 80 * 1.25 * s); child_light(st, crib[0] + 6, crib[1] - 14, s)
    with st.pen(790, GROUND, s * 1.25, reach=260) as p: manger(p)
    puppet(st, 640, GROUND, PRAY, MARY, s=s)
    puppet(st, 505, GROUND, dict(lean=6, head=-8, armF=(44, 46), armB=(-6, 12)), JOSEPH, s=s, prop=with_staff(410))
    for i, (x, look, kind, t0) in enumerate(((985, WISE_1, "gold", C.gold), (1175, WISE_2, "frankincense", C.frankincense), (1420, WISE_3, "myrrh", C.myrrh))):
        k = span(T, C.knelt - .3 + i * .45, C.knelt + .6 + i * .45)
        j = puppet(st, x, GROUND, mix(HOLD, kneeling("give", 12), k), look, s=s, flip=True, prop=with_gift(kind))
        hx, hy = at(x, GROUND, s, (j["handF"][0] + 8, j["handF"][1] + 22), True); st.spark(hx, hy, 46, GOLD, pulse(T, t0 - .15, t0 + 1.3, .35) * (.75 + .25 * math.sin(T * 9)))
    stable_roof(st, cx, s)
    motes(st, crib[0], crib[1] - 30, 9, 4, 300, 240, .9, .8); st.dust(12, seed=12, color=GOLD, a=.4)


# ---------- 16. the stable under the star ----------
def _all_far(L):
    hills(L.at(0, 810), 2800, 120, seed=111, wl=1500); far_town(L, 150, 620, 760, seed=41, s=.34); far_town(L, 1400, 1950, 764, seed=43, s=.34)


def _all_mid(L):
    hills(L.at(0, 872), 2800, 44, seed=112, wl=1300); tree(L.at(215, 866, .66), "palm", seed=6); cypress(L.at(80, 866), 280); tree(L.at(1800, 866, .6), "round", seed=3); tree(L.at(1905, 866, .7), "palm", seed=12)


def s_all(st):
    T = st.T; cx, s = 960, .6; st.backdrop(DEEP, "teal", .3, lamp=(.5, .24)); st.stars(90, seed=21, ymax=640)
    st.rays(cx, 190, 16, T * 1.6, v=14, color=PALE); great_star(st, cx, 190, 1.0, 1, tail=2.3)
    st.layer("far", _all_far, tone=.3, blur=3); st.layer("mid", _all_mid, tone=.5, blur=1.4)
    for i, (x, y, flip) in enumerate(((560, 430, False), (1360, 430, True), (300, 330, False), (1620, 330, True))):
        lit_angel(st, x, y + 7 * math.sin(T * 1.2 + i * 2), .3 if i < 2 else .22, T * 2.4 + i, ("pray", "pray", "horn", "horn")[i], a=.92 if i < 2 else .75, flip=flip, light=.7)
    stable_light(st, cx, s, key="all")
    with st.pen(800, GROUND, s * 1.2, a=.5, reach=420) as p: donkey(p, 0, True, graze=.25)
    with st.pen(1150, GROUND, s * 1.1, flip=True, a=.5, reach=420) as p: ox(p, graze=.5)
    for x, sc in ((1700, .6), (1840, .56)):
        with st.pen(x, GROUND - 4, sc, flip=True, a=.5, reach=720) as p: camel(p, 0, True)
    st.layer("ground", _stable_ground, width=W)
    crib = (cx - 2 * s, GROUND - 80 * s); child_light(st, crib[0] + 4, crib[1] - 10, s * 1.1)
    with st.pen(cx, GROUND, s, reach=260) as p: manger(p)
    puppet(st, 866, GROUND, mix(PRAY, kneeling(HEART), span(T, C.heart - 1.2, C.heart)), MARY, s=s)
    puppet(st, 1062, GROUND, dict(lean=6, head=-8, armF=(44, 46), armB=(-6, 12)), JOSEPH, s=s, flip=True, prop=with_staff(410))
    puppet(st, 590, GROUND, kneeling(HEART), SHEP_OLD, s=s); puppet(st, 490, GROUND, dict(lean=10, head=-8, armF=(40, 60), armB=(-8, 12)), SHEP_YOUNG, s=s, prop=with_staff(400, True)); puppet(st, 410, GROUND, "carry", SHEP_BOY, s=s)
    for x, flip, gz, seed, lamb in ((300, False, 0, 2, False), (200, True, 1, 3, False), (120, False, .4, 5, True)):
        with st.pen(x, GROUND, .86, flip=flip, reach=200) as p: sheep(p, 0, True, graze=gz, seed=seed, lamb=lamb)
    for x, look, kind, q in ((1335, WISE_1, "gold", kneeling("give", 12)), (1440, WISE_2, "frankincense", kneeling("give", 12)), (1550, WISE_3, "myrrh", HOLD)):
        puppet(st, x, GROUND, q, look, s=s, flip=True, prop=with_gift(kind))
    stable_roof(st, cx, s, key="all")
    motes(st, crib[0], crib[1] - 20, 8, 4, 260, 200, .9, .7); st.dust(22, seed=18, color=GOLD, a=.55)


# ---------- 17. every year, when the nights are longest ----------
WX0, WY0, WX1, WY1 = 600, 120, 1240, 560                     # the window
ROOFS = ((660, 190, 96), (850, 160, 124), (1030, 200, 90), (1200, 170, 116))
TOWN_Y = 532


def _today_town(L):
    for i, (x, w, h) in enumerate(ROOFS): pitched(L.at(x, TOWN_Y), w, h, seed=i + 2)
    for x in (752, 1118): tree(L.at(x, TOWN_Y + 2, .42), "pine", h=330)


def _today_room(L):
    p = L.at(0, 0)
    for a, b in (((WX0 - 14, WY0 - 14), (WX1 + 14, WY0 - 14)), ((WX0 - 14, WY0 - 14), (WX0 - 14, WY1)), ((WX1 + 14, WY0 - 14), (WX1 + 14, WY1))): p.limb((a[0], -a[1]), (b[0], -b[1]), 14)
    p.limb(((WX0 + WX1) / 2, -WY0), ((WX0 + WX1) / 2, -WY1), 6); p.limb((WX0, -(WY0 + 150)), (WX1, -(WY0 + 150)), 6)
    p.poly([(WX0 - 56, -WY1), (WX1 + 56, -WY1), (WX1 + 56, -WY1 - 24), (WX0 - 56, -WY1 - 24)])
    for sg, x in ((1, WX0 - 34), (-1, WX1 + 34)):                                                               # curtains, drawn back
        p.poly([(x - sg * 30, -WY0 + 44), (x + sg * 70, -WY0 + 44), (x + sg * 52, -330), (x + sg * 6, -470), (x + sg * 30, -WY1 - 110), (x - sg * 30, -WY1 - 110)], 150)
        p.limb((x - sg * 14, -462), (x + sg * 22, -474), 6)
    p.limb((WX0 - 90, -WY0 + 48), (WX1 + 90, -WY0 + 48), 5)
    ground(L.at(0, GROUND), 2000, seed=31, bump=1, tufts=False)
    q = L.at(985, GROUND); q.poly([(-44, 60), (44, 60), (44, 72), (-44, 72)]); q.limb((-34, 62), (-40, 0), 5, 4); q.limb((34, 62), (40, 0), 5, 4); q.limb((-36, 26), (36, 26), 2.5)      # a stool to stand on
    xmas_tree(L.at(1640, GROUND), 640)
    for x, w, h in ((1440, 80, 66), (1820, 76, 60), (1890, 54, 84)):                                             # presents under the tree
        q = L.at(x, GROUND); q.poly([(-w / 2, 0), (w / 2, 0), (w / 2, h), (-w / 2, h)]); q.line([(0, 0), (0, h)], 5, 0); q.line([(-w / 2, h * .55), (w / 2, h * .55)], 5, 0); q.ring(-9, h + 8, 9, 3); q.ring(9, h + 8, 9, 3)


def _present(p, j):
    q = p.at(j["handF"][0] + 28, j["handF"][1] - 16); q.poly([(-26, 0), (26, 0), (26, 46), (-26, 46)]); q.line([(0, 0), (0, 46)], 4, 0); q.line([(-26, 24), (26, 24)], 4, 0); q.ring(-8, 53, 8, 3); q.ring(8, 53, 8, 3)


def s_today(st):
    T = st.T; st.backdrop("night", lamp=(.48, .2)); st.stars(46, seed=23, ymax=400, a=.9); great_star(st, 770, 205, .34, .95, tail=1.2)
    with st.pen(0, 0, reach=2400, color=(206, 220, 242)) as p: p.poly([(400, -TOWN_Y + 10), (1400, -TOWN_Y + 10), (1400, -700), (400, -700)])      # snow on the ground outside
    for i, (x, w, h) in enumerate(ROOFS):
        for k in (-1, 1): st.glow(x + k * w * .24, TOWN_Y - h * .42 - 22, 40, (255, 206, 120), .95)
    st.layer("town", _today_town, tone=.62, width=W)
    with st.pen(0, 0, reach=2400, color=(226, 236, 250)) as p:                                                  # snow on the roofs
        for x, w, h in ROOFS: p.poly([(x - w / 2 - 22, -TOWN_Y + h - 4), (x, -TOWN_Y + h + w * .36), (x + w / 2 + 22, -TOWN_Y + h - 4), (x, -TOWN_Y + h + w * .36 - 15)])
    st.snow(230, seed=7, wind=16, fall=64, a=1.0); st.snow(120, seed=8, wind=-8, fall=44, a=.8); view = st.img.crop((WX0, WY0, WX1, WY1))
    fl = .93 + .05 * math.sin(T * 8.3) + .02 * math.sin(T * 19); lit = span(T, C.candles - .35, C.candles + .25)
    st.backdrop("ember", "amber", .5, lamp=(.52, .6), dim=.84 + .12 * lit); st.img.paste(view, (WX0, WY0))
    cxx, cyy = 1090, WY1 - 24 - 96 * 1.3
    st.glow(cxx, cyy - 14, 330, (255, 196, 110), .6 * lit * fl); st.glow(cxx, cyy - 12, 90, (255, 236, 180), .9 * lit * fl)
    for i, (x, y) in enumerate(tree_lights(640)):
        tw = .7 + .3 * math.sin(T * 2.2 + i * 1.9); st.glow(1640 + x, GROUND - y, 54, ((255, 214, 120), (255, 150, 110), (255, 236, 190))[i % 3], tw)
    st.glow(1640, GROUND - 640 * .955, 90, GOLD, .9)
    st.layer("room", _today_room, width=W)
    with st.pen(cxx, WY1 - 24, 1.3, reach=140) as p: candle(p)
    if lit > 0:
        with st.pen(cxx, cyy, 1.3 * lit, 4 * math.sin(T * 6), reach=80, color=(255, 214, 120), soft=1) as p: p.poly([(0, 0), (-7, 12), (-3, 28), (0, 40 * fl), (4, 26), (7, 12)])
        with st.pen(cxx, cyy, 1.3 * lit, reach=60, color=(255, 250, 226)) as p: p.oval(0, 11, 3.2, 8)
    for i, (x, y) in enumerate(tree_lights(640)): st.spark(1640 + x, GROUND - y, 16, (255, 240, 200), .5 + .5 * math.sin(T * 2.2 + i * 1.9))
    reach_ = pulse(T, C.candles - 1.5, C.candles + .6, .5); giving = span(T, C.gifts - .5, C.gifts + .3); near = span(T, C.gather - .3, C.remember + .3)
    gx = lerp(400, 800, near); moving = pulse(T, C.gather - .3, C.remember + .3, .3)
    puppet(st, gx, GROUND, mix(mix("stand", "laugh", .5 * giving), walk(gx - 400, 340), moving), GRAN)
    puppet(st, 985, GROUND - 72, mix(mix("stand", dict(pose("reach"), armF=(128, 10), lean=4, head=14), reach_), "cheer", giving * .7), GIRL)
    fx = lerp(1400, 1215, span(T, C.sing - .4, C.gifts - .3))
    puppet(st, fx, GROUND, mix(walk(1400 - fx, 392, base=HOLD), mix(HOLD, "give", giving), span(T, C.gifts - .7, C.gifts - .3)), FATHER, flip=True, prop=_present)
    st.dust(14, seed=20, color=GOLD, a=.35 * lit)


# ---------- 18. the last card ----------
def s_end(st):
    T = st.T; st.backdrop(DEEP, lamp=(.5, .24)); st.stars(60, seed=2, ymax=700, a=.8); great_star(st, W / 2, 226, .8, 1, tail=1.25)
    st.layer("frame", card_frame, width=W, color=(255, 232, 190), tone=.55); st.layer("town", _title_town, width=W); cream = (255, 236, 200)
    st.text(W / 2, 520, "Peace on earth.", 112, "puppet-italic", span(T, C.L[18] - .1, C.L[18] + .7), color=cream)
    k = span(T, C.merry, C.merry + .8)
    with st.pen(W / 2, 622, reach=400, color=cream, a=k) as p: flourish(p, 260)
    st.text(W / 2, 712, "MERRY CHRISTMAS", 66, "puppet-bold", k, color=cream, spacing=12)
    st.snow(46, seed=9, wind=10, fall=46, a=.55)


SCENES = [(C.S_TITLE, s_title), (C.S_NAZ, s_nazareth, "curtain"), (C.S_GAB, s_gabriel), (C.S_JOS, s_joseph), (C.S_DECREE, s_decree), (C.S_ROAD, s_road), (C.S_INN, s_inn),
          (C.S_BIRTH, s_birth, "fade"), (C.S_FIELD, s_field, "fade"), (C.S_ANGEL, s_angel, "cut"), (C.S_HOST, s_host), (C.S_HURRY, s_hurry), (C.S_FOUND, s_found),
          (C.S_EAST, s_east, "fade"), (C.S_FOLLOW, s_follow), (C.S_GIFTS, s_gifts), (C.S_ALL, s_all), (C.S_TODAY, s_today, "fade"), (C.S_END, s_end)]

if __name__ == "__main__":
    run_show(SCENES, cast=sheet, no_caption=(18,))
