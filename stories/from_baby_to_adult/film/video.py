"""The Gift of Life (from baby to adult). One draw function per shot; every start comes from the narration (S, E, Wd in kit.py look a line up by its id
in script.json). Every figure, age and claim on screen is from ../research.md: change the two together.
Maya is invented. The embryo, the organs and the animals are clean diagrams, not to scale, and are labelled as such."""
import da2
from da2 import *
import sfkit
from sfkit import DUR
from cast import *
from kit import *

da2.GRAIN = 1.0                                                             # a lighter grain than the engine's 2.0: it keeps the MP4 under 100 MB
PINK, PINK2, HEARTC, FLUID, AIRC = "#e8a48e", "#c47f70", "#e0483e", "#5aa0d0", "#f2b8a8"


def card(numeral, title, emblem):
    def s_card(img, t, T, D): chapter_card(img, t, D, numeral, title, emblem, fade=.4)
    return s_card


def paste(img, sp, x=0, y=0): img.paste(sp, (x, y), sp)
def C(i): return S(i) - 3.3                                                 # a chapter card: it ends just before its first line begins
def N(i): return S(i) - .3                                                  # ... and the chapter's first shot fades up here
def at(i, w, nth=0, lead=.25): return Wd(i, w, nth) - lead                  # a little before a word, so the picture is there as it is said


def lab(img, pt, at_, rows, k, color=CREAM):
    """A label with a leader line from the thing (pt) to the plate (at_)."""
    if k <= .01: return
    e = along(pt, at_, ease(k))
    with Pen((min(pt[0], e[0]) - 14, min(pt[1], e[1]) - 14, max(pt[0], e[0]) + 14, max(pt[1], e[1]) + 14)).on(img) as p:
        p.line([pt, e], OUT, 7); p.line([pt, e], color, 3); p.ell((pt[0] - 8, pt[1] - 8, pt[0] + 8, pt[1] + 8), color, 2.5)
    plate(img, at_[0], at_[1], rows, k, pad=18)


def note_small(img, s, k=1.0, y=1010):
    """The small print of a diagram, at the foot."""
    if k > .01: text(img, 960, y, s, 31, "serif-italic", GREY, alpha=clamp(k) * .95)


@static
def womb(dim=1.0):
    return da2._finish(backdrop("#3a1c2a", "#0c0507", glow_at=(960, 540), glow_c="#a8504a", glow_r=820, glow_k=.75), 0, dim)


@static
def slate(dim=1.0, c="#2a5a62"):
    return da2._finish(backdrop("#14262c", "#05090b", glow_at=(960, 500), glow_c=c, glow_r=860, glow_k=.7), 0, dim)


@static
def nursery(blur=0, dim=1.0, dark=0.0):
    return room(wall="#c8a070", pattern="dots", rug="#5a8a8a", window=("day", 1420), props=[("crib", 520), ("armchair", 1060), ("lamp", 1240), ("picture", 800, {"y": 330}), ("chest", 1650)], blur=blur, dim=dim, dark=dark)


@static
def livingroom(blur=0, dim=1.0, dark=0.0, window="day"):
    return room(wall="#c89a5a", pattern="diamond", rug="#a8322e", window=(window, 560), props=[("bookshelf", 1400), ("armchair", 980), ("lamp", 1180), ("picture", 800, {"y": 330})], blur=blur, dim=dim, dark=dark)


# ------------------------------------------------------------------ the cold open
def arms(img, cx, cy, s, T, expr="sleep", breath=0.0):
    """The newborn, held: two arms in the mother's dress and the wrapped baby across them."""
    u = s / 100.0; b = math.sin(T * 1.6) * 2 * u
    with Pen((0, cy - 10 * u, W, H)).on(img) as p:
        p.limb([(cx - 150 * u, cy + 150 * u), (cx - 66 * u, cy + 62 * u + b), (cx + 14 * u, cy + 52 * u + b)], shade(MOTHER["top"], .8), 40 * u, 5)
    swaddle(img, cx, cy + b, s, T, expr, rot=50, breath=breath)
    with Pen((0, cy - 10 * u, W, H)).on(img) as p:
        p.limb([(cx + 170 * u, cy + 150 * u), (cx + 62 * u, cy + 52 * u + b), (cx - 16 * u, cy + 30 * u + b)], MOTHER["top"], 40 * u, 5)
        p.ell((cx - 40 * u, cy + 12 * u + b, cx - 10 * u, cy + 42 * u + b), MOTHER["skin"], 5)


def s_breath(img, t, T, D):
    img.paste(nursery(blur=9, dim=.55)); glow(img, 1250, 380, 700, "#ffcf8a", .5)
    tb = Wd("o1", "breath"); cry = T > tb - .2; arms(img, 930, 520, 640, T, "cry" if cry else "sleep", breath=math.sin(clamp((T - tb + .2) / 1.2) * math.pi))
    for i in range(3):                                                                          # the breath
        k = clamp((T - tb - i * .22) / .9)
        if 0 < k < 1:
            with Pen((560, 100, 1100, 560)).on(img) as p: p.arc((930 - 130 * k - i * 30, 300 - 90 * k, 1060 - i * 30, 340 + 90 * k), 120, 240, mix("#fff4e0", "#c8a070", k), 7 * (1 - k) + 1)


def grip(img, T, k, cx=960, cy=560, s=1.0, old=False):
    """A grown finger and a newborn's hand; k: how far the small hand has closed (0 open, 1 holding on)."""
    sk = OLD["skin"] if old else MOTHER["skin"]; X = lambda a: cx + a * s; Y = lambda b: cy + b * s; k = ease(k); wob = math.sin(T * 2.1) * 4 * s
    with Pen((0, 0, W, H)).on(img) as p:
        p.limb([(X(760), Y(560)), (X(420), Y(330)), (X(170), Y(150))], SUIT, 170 * s, 6)                       # the small sleeve
        p.limb([(X(455), Y(362)), (X(395), Y(308))], shade(SUIT, .78), 176 * s, 0)
        p.ell((X(-10), Y(-20), X(250), Y(240)), SKIN, 6)                                                       # the palm
        p.limb([(X(40), Y(190)), (X(-60 - 30 * (1 - k)), Y(150 + 60 * (1 - k)))], SKIN, 62 * s, 6)             # the thumb, under the finger
        p.limb([(X(-1100), Y(40) + wob), (X(-60), Y(60) + wob * .4)], sk, 150 * s, 6)                          # the grown finger
        p.limb([(X(-1100), Y(92) + wob), (X(-80), Y(112) + wob * .4)], shade(sk, .8), 40 * s, 0)
        p.rbox((X(-150), Y(-12) + wob * .4, X(-30), Y(62) + wob * .4), 30 * s, mix(sk, "#ffffff", .35), 4)     # its nail
        if old:
            for i in range(3): p.arc((X(-520 - i * 26), Y(-20) + wob, X(-460 - i * 26), Y(130) + wob), 300, 60, shade(sk, .7), 3)
        for i in range(4):                                                                                    # four small fingers that close over it
            bx = X(40 + i * 56); open_ = [(bx, Y(40)), (bx + (i - 1.5) * 26 * s, Y(-110)), (bx + (i - 1.5) * 46 * s, Y(-210 + i * 8))]
            shut = [(bx, Y(40)), (bx - 30 * s, Y(-58) + wob * .4), (bx - 96 * s, Y(-30 + i * 6) + wob * .4)]
            pts = [(a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k) for a, b in zip(open_, shut)]
            p.limb(pts, SKIN if i % 2 == 0 else mix(SKIN, shade(SKIN, .8), .35), 52 * s, 6)


def s_grip(img, t, T, D):
    img.paste(nursery(blur=12, dim=.5)); glow(img, 700, 300, 800, "#ffcf8a", .45)
    grip(img, T, (T - at("o2", "closes")) / .9)


def s_everyone(img, t, T, D):
    img.paste(exterior(sky="dusk", hills=1, trees="pine", n_trees=0, clouds=4, sun=(960, 700), horizon=760))
    crowd(img, 800, n=22, h=150, seed=3, rim="#f0a05a", T=T, hats=False); crowd(img, 930, n=15, h=230, seed=5, rim="#f0a05a", T=T, hats=False); crowd(img, 1090, n=9, h=360, seed=8, rim="#f0a05a", T=T, hats=False)


def s_notice(img, t, T, D):
    img.paste(nursery(blur=9, dim=.55)); glow(img, 1250, 380, 700, "#ffcf8a", .5); arms(img, 930, 520, 640, T, "open")


@static
def title_base():
    im = backdrop("#2c2030", "#07050a", glow_at=(960, 470), glow_c="#a86a3a", glow_r=900, glow_k=.7).copy()
    with Pen((200, 720, 1720, 730)).on(im) as p: p.line([(260, 725), (1660, 725)], (120, 104, 84), 2)
    return im


def lineup(img, T, y=720, xs=(420, 690, 960, 1230, 1500), k=(1, 1, 1, 1, 1), sc=1.0, sil=None):
    """The same person five times: baby, child, teenager, adult, old."""
    if k[0] > 0: baby(img, xs[0], y, 150 * sc, "crawl", T, wiggle=.6, sil=sil)
    for i, (sp, h) in enumerate(((CHILD, 150), (TEEN, 215), (MAYA, 235), (OLD, 222))):
        if k[i + 1] > 0: chibi(img, sp, xs[i + 1], y, h=h * sc, T=T + i, expr="smile", sil=sil)


def s_title(img, t, T, D):
    img.paste(title_base()); k = ease(t / .5)
    big(img, 960, 300, "THE GIFT OF LIFE", 132, CREAM, k)
    plate(img, 960, 440, [IT("a story billions of years old, told again in every life", 54, CREAM)], pop(t, .5, .6), bg=None)
    lineup(img, T, 716, k=[1 if t > .7 + i * .3 else 0 for i in range(5)])
    plate(img, 960, 830, [SM("ONE LIFE, FROM THE FIRST CELL TO OLD AGE", AMB, 8, 30)], pop(t, 2.3, .6), bg=None)


# ------------------------------------------------------------------ I. Before birth
def cell(p, x, y, r, k=1.0, nucleus=True, c=PINK):
    if r * k < 1: return
    r = r * k; p.ell((x - r, y - r, x + r, y + r), c, max(2.5, r / 22)); p.chord((x - r * .93, y - r * .93, x + r * .93, y + r * .93), 20, 150, shade(c, .84))
    p.ell((x - r * .9, y - r * .98, x + r * .9, y + r * .78), c, 0)
    if nucleus: p.ell((x - r * .34, y - r * .36, x + r * .3, y + r * .28), shade(c, .72), max(2, r / 30))
    p.arc((x - r * .78, y - r * .8, x + r * .2, y + r * .2), 190, 250, lite(c, 1.18), max(2, r / 16))


def zona(p, x, y, r):
    p.ell((x - r, y - r, x + r, y + r), (70, 40, 52), 5); p.ell((x - r + 16, y - r + 16, x + r - 16, y + r - 16), (40, 20, 30), 3, (150, 96, 96))


def s_cell(img, t, T, D):
    img.paste(womb()); b = 1 + .012 * math.sin(T * 2)
    with Pen((560, 140, 1360, 940)).on(img) as p: zona(p, 960, 540, 330 * b); cell(p, 960, 540, 262 * b)
    k = pop(T, at("a1", "tenth"), .5)
    if k > 0:
        with Pen((600, 880, 1320, 960)).on(img) as p:
            x0, x1 = 960 - 262 * ease(k), 960 + 262 * ease(k); p.line([(x0, 920), (x1, 920)], CREAM, 4); p.line([(x0, 900), (x0, 940)], CREAM, 4); p.line([(x1, 900), (x1, 940)], CREAM, 4)
        plate(img, 960, 990, [("ABOUT 0.1 mm", 44, "sans-bold", CREAM, 3)], k, bg=None)
    plate(img, 330, 540, [SM("ONE CELL", AMB, 8, 34), IT("a fertilised egg", 36, CREAM)], pop(T, at("a1", "single"), .5))


def _cluster(n):
    if n == 1: return [(0, 0, 262)]
    if n == 2: return [(-128, 0, 150), (128, 0, 150)]
    if n == 4: return [(-112, -112, 122), (112, -112, 122), (-112, 112, 122), (112, 112, 122)]
    out = []
    for i in range(n):
        a = i * 2.399963; rr = 205 * math.sqrt((i + .5) / n); out.append((rr * math.cos(a), rr * math.sin(a), 262 / math.sqrt(n) * 1.08))
    return out


def s_divide(img, t, T, D):
    img.paste(womb()); t2 = at("a3", "divides"); t4 = S("a4") + .1; t8 = at("a4", "again", 0); t16 = at("a4", "again", 1)
    stages = [(1, -99), (2, t2), (4, t4), (8, t8), (16, t16)]; i = max(j for j, (n, a) in enumerate(stages) if T >= a); n, a = stages[i]; k = ease((T - a) / .55)
    prev = _cluster(stages[i - 1][0]) if i else None; cur = _cluster(n)
    with Pen((560, 140, 1360, 940)).on(img) as p:
        zona(p, 960, 540, 332)
        for j, (cx, cy, r) in enumerate(cur):
            if prev and k < 1: px, py, pr = prev[j * len(prev) // len(cur)]; cx, cy, r = lerp(px, cx, k), lerp(py, cy, k), lerp(pr * .8, r, k)
            cell(p, 960 + cx, 540 + cy, r * (1 + .015 * math.sin(T * 2 + j)), nucleus=n <= 8)
    plate(img, 330, 540, [BG(str(n), CREAM, 150), SM("CELL" if n == 1 else "CELLS", AMB, 8, 34)], 1)
    fl = strike(T, a, .3) if i else 0
    if fl > 0: flash(img, fl * .12)


def embryo(img, cx, cy, s, T, tail=1.0, arches=0.0, heart=1.0, lit=None, buds=1.0, eye=True):
    """The embryo as a clean diagram, facing left, about 2s tall. tail: 1 long, 0 gone. arches: 0 none, 1 there. lit: 'arches' or 'tail' glows."""
    u = s / 100.0; X = lambda a: cx + a * u; Y = lambda b: cy + b * u; tl = clamp(tail)
    tip = (lerp(12, -52, tl), lerp(84, 50, tl)); mid = (lerp(22, -14, tl), lerp(88, 92, tl)); under = (lerp(8, -30, tl), lerp(74, 70, tl))
    body = [(-25, -94), (22, -82), (62, -36), (72, 24), (50, 74), (26, 92), mid, tip, under, (4, 62), (22, 34), (10, 6), (-14, 30), (-34, 14), (-22, -8), (-44, -14), (-70, -36), (-62, -74)]
    beat = .5 + .5 * math.sin(T * 7.2) ** 8
    if lit == "tail": glow(img, X(mid[0]), Y(mid[1]), 150 * u, AMB, .5 + .2 * math.sin(T * 4))
    if lit == "arches": glow(img, X(-26), Y(2), 120 * u, AMB, .5 + .2 * math.sin(T * 4))
    if heart > 0: glow(img, X(-14), Y(22), (70 + 30 * beat) * u, HEARTC, .55 * heart)
    with Pen((cx - 110 * u, cy - 115 * u, cx + 100 * u, cy + 115 * u)).on(img) as p:
        B = smooth([(X(a), Y(b)) for a, b in body], 6); p.poly(B, PINK, 0)
        p.inside(B, [(smooth([(X(a), Y(b)) for a, b in [(40, -70), (80, -36), (86, 30), (60, 90), (20, 110), (30, 80), (52, 40), (56, -10), (40, -44)]], 5), PINK2)]); p.poly(B, None, max(3, u * 2.2))
        for i in range(9):                                                                                 # the segments along the back
            a = -.5 + i * .27; x, y = 30 + 30 * math.cos(a), 12 + 62 * math.sin(a); p.line([(X(x), Y(y)), (X(x + 7 * math.cos(a)), Y(y + 7 * math.sin(a)))], shade(PINK, .62), max(2, u * 1.6))
        if buds > 0:
            for (a, b) in ((14, 40), (30, 76)): p.ell((X(a - 9 * buds), Y(b - 6 * buds), X(a + 9 * buds), Y(b + 6 * buds)), lite(PINK, 1.08), max(2.5, u * 1.8))
        if heart > 0: r = (11 + 2.5 * beat) * u; p.ell((X(-14) - r, Y(22) - r, X(-14) + r, Y(22) + r), HEARTC, max(2.5, u * 1.8))
        if eye: p.ell((X(-50), Y(-50), X(-38), Y(-38)), (60, 30, 36), 0)
        if arches > 0:
            for i in range(4):
                ax, ay = -42 + i * 9.5, -8 + i * 3.2; c = AMB if lit == "arches" else lite(PINK, 1.12)
                p.limb([(X(ax), Y(ay - 8 * arches)), (X(ax - 3), Y(ay)), (X(ax + 1), Y(ay + 9 * arches))], c, 6.4 * u, max(2.5, u * 1.6))
    return dict(arches=(X(-27), Y(-2)), tail=(X(tip[0]), Y(tip[1])), heart=(X(-14), Y(22)), base=(X(mid[0]), Y(mid[1])))


def s_heart(img, t, T, D):
    img.paste(womb()); e = embryo(img, 960, 560, 300, T, tail=1, arches=0, heart=pop(T, at("a5", "heart"), .8), buds=0, eye=False)
    lab(img, e["heart"], (1480, 420), [SM("THE HEART", ROSE, 8, 34), IT("a simple tube, already beating", 34, CREAM)], pop(T, at("a5", "begins"), .5))
    note_small(img, "diagram, not to scale")


def s_embryo(img, t, T, D):
    img.paste(womb()); ka = pop(T, at("a6", "folds"), .6); e = embryo(img, 960, 560, 330, T, tail=1, arches=ka, lit="arches" if ka > 0 and T < at("a6", "tail") else "tail" if T > at("a6", "tail") else None)
    lab(img, e["arches"], (400, 330), [SM("FOLDS IN THE NECK", AMB, 6, 32), IT("pharyngeal arches", 36, CREAM)], ka)
    lab(img, e["tail"], (420, 880), [SM("A SHORT TAIL", AMB, 6, 32)], pop(T, at("a6", "tail"), .5))
    note_small(img, "diagram, not to scale")


def fish(p, cx, cy, s, lit=1.0):
    """A plain fish, facing left, with the bars that carry its gills picked out."""
    X = lambda a: cx + a * s; Y = lambda b: cy + b * s; c = "#6f9fb0"
    p.poly([(X(150), Y(0)), (X(235), Y(-70)), (X(215), Y(0)), (X(235), Y(70))], shade(c, .85), 4)
    B = smooth([(X(-200), Y(0)), (X(-130), Y(-62)), (X(0), Y(-84)), (X(120), Y(-40)), (X(170), Y(0)), (X(120), Y(40)), (X(0), Y(84)), (X(-130), Y(62))], 6); p.poly(B, c, 0)
    p.inside(B, [([(X(-220), Y(30)), (X(200), Y(30)), (X(200), Y(100)), (X(-220), Y(100))], shade(c, .8))]); p.poly(B, None, 4.5)
    p.poly([(X(-20), Y(-82)), (X(40), Y(-130)), (X(80), Y(-66))], shade(c, .85), 4); p.ell((X(-160), Y(-34), X(-134), Y(-8)), OUT, 0); p.ell((X(-156), Y(-30), X(-146), Y(-20)), (255, 255, 255), 0)
    for i in range(4): p.arc((X(-118 + i * 24), Y(-50), X(-78 + i * 24), Y(50)), 100, 260, mix(shade(c, .6), AMB, lit), 7 if lit > .5 else 4)


def s_fish(img, t, T, D):
    img.paste(slate()); k = pop(t, .1, .5)
    with Pen((300, 200, 1300, 800)).on(img) as p: fish(p, 820 + 10 * math.sin(T * 1.3), 500 + 6 * math.sin(T * 2), 1.9, pop(T, at("a7", "gills"), .6))
    lab(img, (682, 500), (1400, 300), [SM("IN A FISH", SKY, 8, 32), IT("these bars carry the gills", 36, CREAM)], pop(T, at("a7", "folds"), .5))
    note_small(img, "diagram, not to scale")


def profile(p, cx, cy, s, fill="#3a2a34", w=4, outline=OUT):
    """A plain head in profile, facing left; returns the outline."""
    pts = [(-10, -200), (70, -180), (120, -110), (124, -20), (96, 60), (70, 110), (72, 200), (-50, 200), (-52, 132), (-96, 124), (-118, 96), (-112, 62), (-122, 44), (-110, 22), (-134, -6), (-106, -36), (-110, -90), (-84, -160)]
    B = smooth([(cx + a * s, cy + b * s) for a, b in pts], 5); p.poly(B, fill, w, outline); return B


def s_become(img, t, T, D):
    img.paste(womb()); embryo(img, 470, 560, 210, T, tail=1, arches=1, lit="arches")
    arrow(img, (700, 540), (900, 540), AMB, pop(t, .3, .6))
    cx, cy, s = 1300, 540, 1.75
    with Pen((960, 150, 1640, 940)).on(img) as p: profile(p, cx, cy, s)
    kj, ke, kt = pop(T, at("a8", "jaw"), .5), pop(T, at("a8", "bones"), .5), pop(T, at("a8", "throat"), .5)
    with Pen((960, 150, 1640, 940)).on(img) as p:
        if kj > 0: p.limb([(cx - 96 * s, cy + 96 * s), (cx - 20 * s, cy + 100 * s), (cx + 40 * s, cy + 40 * s)], mix("#3a2a34", AMB, kj), 26 * s, 3)
        if ke > 0: r = 15 * s * ke; p.ell((cx + 48 * s - r, cy + 2 * s - r, cx + 48 * s + r, cy + 2 * s + r), ROSE, 3)
        if kt > 0: p.limb([(cx + 6 * s, cy + 128 * s), (cx + 12 * s, cy + 190 * s)], mix("#3a2a34", TEAL, kt), 30 * s, 3)
    lab(img, (cx - 60 * s, cy + 100 * s), (1050, 900), [SM("JAW", AMB, 8, 34)], kj)
    lab(img, (cx + 48 * s, cy + 2 * s), (1700, 330), [SM("EAR BONES", ROSE, 8, 34)], ke)
    lab(img, (cx + 10 * s, cy + 160 * s), (1700, 860), [SM("THROAT", TEAL, 8, 34)], kt)
    plate(img, 470, 900, [SM("NEVER GILLS", CREAM, 8, 32)], pop(t, .5, .5))


def s_tail(img, t, T, D):
    img.paste(womb()); k = ease((T - at("a9", "shrinks")) / 2.2); e = embryo(img, 960, 540, 330, T, tail=1 - k, arches=1 - k * .6, lit="tail")
    lab(img, e["base"], (420, 860), [SM("TAILBONE", AMB, 8, 34), IT("what remains of the tail", 34, CREAM)], pop(T, at("a9", "tailbone"), .5))
    note_small(img, "diagram, not to scale")


def s_lanugo(img, t, T, D):
    img.paste(womb()); glow(img, 960, 540, 520, "#e8907a", .35); k1 = pop(T, at("a10", "coat"), 1.0); k2 = ease((T - at("a10", "sheds")) / 2.0)
    with Pen((500, 80, 1420, 1000)).on(img) as p: p.ell((520, 100, 1400, 980), (58, 28, 38), 6, (150, 96, 96))
    baby(img, 960, 880, 640, "curl", T, face=-1, expr="sleep", plain=PINK, fuzz=k1 * (1 - .85 * k2), wiggle=0)
    plate(img, 330, 300, [SM("FINE HAIR", AMB, 8, 32), IT("lanugo", 38, CREAM)], k1)
    note_small(img, "diagram, not to scale")


def lung(p, cx, cy, s, side, air, b=1.0):
    """One lung (side -1: on the left of the picture). air: how far it has filled, 0 fluid to 1 air."""
    X = lambda a: cx + side * a * s * b; Y = lambda v: cy + v * s * b
    B = smooth([(X(30), Y(-190)), (X(110), Y(-150)), (X(190), Y(-20)), (X(215), Y(130)), (X(170), Y(210)), (X(60), Y(190)), (X(26), Y(90)), (X(20), Y(-60))], 6)
    p.poly(B, FLUID, 0); top = cy - 200 * s * b; lvl = top + 420 * s * b * air
    p.inside(B, [([(cx - 300 * s, top - 20), (cx + 300 * s, top - 20), (cx + 300 * s, lvl), (cx - 300 * s, lvl)], AIRC), ([(X(150), Y(-200)), (X(240), Y(-200)), (X(240), Y(230)), (X(120), Y(230)), (X(170), Y(100))], shade(FLUID if air < .5 else AIRC, .82))])
    for a0, a1, v in ((40, 120, -60), (40, 150, 40), (60, 130, 120)): p.line([(X(a0), Y(v)), (X(a1), Y(v + 30))], shade(FLUID if (cy + v * s - top) / (420 * s) > air else AIRC, .7), 4)
    p.poly(B, None, 5)


def s_lungs(img, t, T, D):
    img.paste(slate(c="#3a4a6a")); ta = S("a12") + .2; air = ease((T - ta) / 2.4); b = 1 + (.035 * math.sin((T - ta) * 2.6) if T > ta else 0)
    with Pen((500, 120, 1420, 980)).on(img) as p:
        p.limb([(960, 150), (960, 330)], "#d8c0b0", 44, 5); p.limb([(960, 330), (900, 400)], "#d8c0b0", 34, 5); p.limb([(960, 330), (1020, 400)], "#d8c0b0", 34, 5)
        lung(p, 940, 560, 1.5, -1, air, b); lung(p, 980, 560, 1.5, 1, air, b)
    plate(img, 330, 420, [SM("BEFORE BIRTH", SKY, 8, 32), IT("full of fluid", 38, CREAM)], pop(T, at("a11", "lungs"), .5) * (1 - pop(T, ta, .5)))
    plate(img, 1590, 420, [SM("THE FIRST BREATHS", ROSE, 8, 32), IT("air", 38, CREAM)], pop(T, at("a12", "air"), .5))
    fl = strike(T, ta, .5)
    if fl > 0: flash(img, fl * .2)
    note_small(img, "diagram, not to scale")


def s_born(img, t, T, D):
    img.paste(nursery(blur=9, dim=.6)); glow(img, 1250, 380, 700, "#ffcf8a", .55); arms(img, 930, 520, 640, T, "cry" if t < 1.0 else "sleep", breath=math.sin(T * 3) * .5)


# ------------------------------------------------------------------ II. The first year
def s_arrive(img, t, T, D):
    img.paste(nursery()); chibi(img, FATHER, 1130, 925, h=450, T=T + 1, face=-1, expr="smile")
    chibi(img, MOTHER, 880, 925, h=430, T=T, face=1, expr="smile", arms="cradle"); swaddle(img, 884, 925 - 430 * .44 + math.sin(T * math.pi) * 3, 150, T, rot=14)


def s_reflex(img, t, T, D):
    img.paste(nursery(blur=12, dim=.5)); glow(img, 700, 300, 800, "#ffcf8a", .45); grip(img, T, (T - at("b2", "fingers")) / .8)
    plate(img, 400, 880, [SM("THE GRASP REFLEX", AMB, 8, 34), IT("there from the first day", 36, CREAM)], pop(T, at("b2", "grip"), .5))


@static
def monkey_tree():
    im = exterior(sky="sunset", hills=2, trees="round", n_trees=5, clouds=3, sun=(1420, 640), horizon=900, seed=7).copy(); p = Pen((0, 0, W, H))
    p.limb([(-40, 640), (500, 610), (1100, 650), (1500, 600)], BLACK, 44, 0); p.limb([(1100, 650), (1380, 760)], BLACK, 26, 0); p.limb([(-40, 300), (120, 660)], BLACK, 90, 0)
    for x, y, r in ((1480, 560, 90), (1560, 640, 70), (1400, 520, 60), (240, 520, 80), (120, 450, 100), (330, 600, 50)): p.ell((x - r, y - r * .7, x + r, y + r * .7), BLACK, 0)
    paste(im, p.image()); return im


def monkey(p, x, y, s, T=0.0, baby_=True):
    """A monkey sitting on a branch at (x, y), in black, with her infant holding on to her front."""
    X = lambda a: x + a * s; Y = lambda b: y + b * s; c = BLACK; sw = math.sin(T * 1.2) * 10
    p.line([(X(-40), Y(-10)), (X(-90), Y(60)), (X(-80 + sw), Y(170)), (X(-40 + sw * 1.6), Y(210))], c, 16 * s)             # the tail
    p.blob([(X(-50), Y(0)), (X(-58), Y(-90)), (X(-20), Y(-150)), (X(30), Y(-140)), (X(50), Y(-70)), (X(40), Y(0))], c, 0)
    p.ell((X(-28), Y(-222), X(52), Y(-142)), c, 0); p.ell((X(30), Y(-196), X(74), Y(-160)), c, 0); p.ell((X(-40), Y(-204), X(-16), Y(-176)), c, 0)     # head, muzzle, ear
    p.limb([(X(20), Y(-10)), (X(84), Y(-30)), (X(80), Y(4))], c, 24 * s, 0); p.limb([(X(10), Y(-124)), (X(70), Y(-80)), (X(96), Y(-110))], c, 20 * s, 0)
    if baby_:
        p.blob([(X(40), Y(-104)), (X(74), Y(-112)), (X(92), Y(-70)), (X(78), Y(-30)), (X(46), Y(-36))], c, 0); p.ell((X(60), Y(-150), X(108), Y(-102)), c, 0); p.ell((X(96), Y(-134), X(118), Y(-112)), c, 0)
        p.limb([(X(60), Y(-96)), (X(30), Y(-112)), (X(6), Y(-100))], c, 11 * s, 0); p.limb([(X(66), Y(-50)), (X(36), Y(-56)), (X(14), Y(-44))], c, 11 * s, 0)


def s_monkey(img, t, T, D):
    img.paste(monkey_tree()); lay = Pen((500, 200, 1300, 900)); monkey(lay, 880, 628, 1.7, T); sp = silhouette(lay.image(), "#f6c56a", 1, 5); img.paste(sp, (lay.ox, lay.oy), sp)
    note_small(img, "a likeness, not a proven cause", pop(t, 1.2, .6), 1020)


BRAIN = [(-150, -6), (-128, -74), (-62, -118), (20, -128), (96, -104), (146, -44), (150, 22), (112, 56), (60, 50), (10, 74), (-52, 66), (-70, 36), (-126, 34)]


def brain(p, cx, cy, s, fill="#e6a8a0", w=5, front=None, lines=True, outline=OUT):
    """A brain from the side, its front to the left. front: a colour for the front part."""
    X = lambda a: cx + a * s; Y = lambda b: cy + b * s
    p.limb([(X(40), Y(60)), (X(52), Y(130))], shade(fill, .8) if fill else None, 34 * s, w) if fill else None
    if fill: p.ell((X(52), Y(36), X(140), Y(104)), shade(fill, .86), w, outline)
    B = smooth([(X(a), Y(b)) for a, b in BRAIN], 6); p.poly(B, fill, 0)
    if fill: p.inside(B, [([(X(-160), Y(30)), (X(160), Y(-10)), (X(160), Y(90)), (X(-160), Y(90))], shade(fill, .86))])
    if front: p.inside(B, [(smooth([(X(-160), Y(-90)), (X(-70), Y(-130)), (X(-46), Y(-40)), (X(-66), Y(50)), (X(-160), Y(50))], 5), front)])
    p.poly(B, None, w, outline)
    if lines:
        for pts in ([(-110, -40), (-70, -70), (-30, -52), (10, -84)], [(-90, 4), (-40, -14), (0, 8), (50, -20), (100, -6)], [(40, -100), (60, -60), (104, -56)], [(-46, 40), (0, 36), (30, 50)], [(-66, -104), (-50, -70)], [(90, 20), (120, 30)]):
            p.line(smooth([(X(a), Y(b)) for a, b in pts], 5, False), shade(fill or "#e6a8a0", .64), max(2, 3.2 * s))


def wiring(img, cx, cy, s, T, n=26, seed=1, keep=None, color="#fff1c8"):
    """Short links that light up between points inside the brain. keep: a function (i) -> strength 0 to 1 for link i (pruning)."""
    with Pen((cx - 170 * s, cy - 140 * s, cx + 170 * s, cy + 90 * s)).on(img) as p:
        for i in range(n):
            a = rnd(seed, i, 1) * 6.283; rr = math.sqrt(rnd(seed, i, 2)); x0, y0 = cx + (rr * 120 * math.cos(a) - 4) * s, cy + (rr * 78 * math.sin(a) - 30) * s
            b = rnd(seed, i, 3) * 6.283; L = (36 + rnd(seed, i, 4) * 44) * s; x1, y1 = x0 + L * math.cos(b), y0 + L * math.sin(b) * .7
            k = keep(i) if keep else clamp(math.sin(T * (1.6 + rnd(seed, i, 5) * 2) + rnd(seed, i, 6) * 6.283) * 1.4)
            if k > .04:
                c = mix("#b87a74", color, clamp(k)); p.line([(x0, y0), (x1, y1)], c, max(1.5, 3.4 * s * (.5 + .5 * k)))
                for q in ((x0, y0), (x1, y1)): p.ell((q[0] - 4.4 * s, q[1] - 4.4 * s, q[0] + 4.4 * s, q[1] + 4.4 * s), c, 0)


def s_brain(img, t, T, D):
    img.paste(slate(c="#5a3a4a"))
    with Pen((960, 200, 1800, 900)).on(img) as p: brain(p, 1380, 520, 2.1, fill=(52, 44, 52), outline=(150, 132, 140), w=3, lines=False)
    with Pen((200, 200, 960, 900)).on(img) as p: brain(p, 600, 600, 2.1 * .63)
    wiring(img, 600, 600, 2.1 * .63, T)
    plate(img, 600, 870, [SM("AT BIRTH", AMB, 8, 34)], pop(t, .3, .5)); plate(img, 1380, 870, [SM("ADULT", CREAM, 8, 34)], pop(t, .5, .5))
    plate(img, 960, 170, [("ABOUT A QUARTER OF ITS ADULT SIZE", 44, "sans-bold", CREAM, 3)], pop(T, at("b6", "quarter"), .5))
    note_small(img, "diagram: a quarter of the volume is about two thirds of the width")


def crate(img, x, y, w=230, h=200):
    with Pen((x - w / 2 - 6, y - h - 6, x + w / 2 + 6, y + 6)).on(img) as p:
        p.rect((x - w / 2, y - h, x + w / 2, y), "#7a9a6a", 5); p.rect((x - w / 2, y - h, x + w / 2, y - h + 34), shade("#7a9a6a", .8), 5); p.ell((x - 24, y - h * .55, x + 24, y - h * .55 + 48), "#f2c14a", 4)


def blocks(img, x, y):
    with Pen((x - 120, y - 130, x + 130, y + 6)).on(img) as p:
        p.rect((x - 100, y - 60, x - 40, y), "#d8674a", 4); p.rect((x - 30, y - 60, x + 30, y), "#5b8fd6", 4); p.rect((x - 66, y - 120, x - 6, y - 60), "#f2c14a", 4); p.ell((x + 50, y - 56, x + 106, y), "#5aa06a", 4)


def s_roll(img, t, T, D):
    img.paste(nursery()); blocks(img, 1420, 960); baby(img, 900, 960, 380, blend_pose("lie", "tummy", (T - at("b7", "rolls")) / .9), T, wiggle=.6)


def s_sit(img, t, T, D):
    img.paste(nursery()); blocks(img, 1420, 960); baby(img, 900, 960, 380, blend_pose("tummy", "sit", (T - S("b8") + .2) / .9), T)


def s_crawl(img, t, T, D):
    img.paste(nursery()); blocks(img, 1420, 960); baby(img, lerp(560, 1100, clamp(t / D)), 960, 380, "crawl", T)


def s_stand(img, t, T, D):
    img.paste(nursery()); crate(img, 1250, 960); k = (T - at("b10", "pulls")) / 1.4
    baby(img, 1090, 960, 380, blend_pose("crawl", "stand", k), T, wiggle=0, expr="o" if k < 1 else "smile")


# ------------------------------------------------------------------ III. First steps, first words
def s_walk(img, t, T, D):
    img.paste(livingroom()); crate(img, 470, 960); chibi(img, MOTHER, 1500, 950, h=450, T=T, face=-1, expr="smile", arms="reach")
    t0 = at("c1", "lets"); k = clamp((T - t0) / max(1, D - (t0 - (T - t)) - .6)); x = lerp(620, 1280, k)
    baby(img, x, 960, 380, "walk" if 0 < k < 1 else "stand", T, wiggle=1 if 0 < k < 1 else 0)


@static
def window_base():
    im = slate().copy(); x0, x1, y = 300, 1620, 640; X = lambda m: x0 + (x1 - x0) * m / 24
    with Pen((0, 0, W, H)).on(im) as p:
        p.rbox((x0, y - 16, x1, y + 16), 16, (40, 52, 58), 3); p.rbox((X(8.2), y - 22, X(17.6), y + 22), 20, AMB, 4)
        for m in (0, 6, 12, 18, 24): p.line([(X(m), y + 30), (X(m), y + 54)], CREAM, 4); p.text(X(m), y + 88, str(m), 40, "sans-bold", CREAM)
        p.text(960, y + 150, "MONTHS OF AGE", 28, "sans-bold", GREY, "mm", 8)
    return im


def s_window(img, t, T, D):
    img.paste(window_base()); X = lambda m: 300 + 1320 * m / 24
    baby(img, lerp(X(8.2), X(17.6), ease(t / D)), 600, 200, "walk", T)
    plate(img, 960, 210, [SM("FIRST STEPS ALONE", AMB, 8, 34), ("ABOUT 8 TO 18 MONTHS", 60, "old", CREAM)], pop(T, at("c2", "eight"), .5))
    note_small(img, "World Health Organization, windows of achievement (2006)", pop(t, .8, .6))


AFRICA = [(720, 262), (830, 215), (935, 208), (1000, 250), (1110, 250), (1165, 385), (1225, 440), (1305, 452), (1245, 560), (1195, 650), (1205, 760), (1150, 865), (1050, 968), (975, 950), (945, 850), (925, 740),
          (915, 650), (892, 580), (835, 572), (760, 578), (675, 560), (622, 480), (645, 372)]
LAETOLI = (1150, 628)


def _prints(p, box):
    x0, y0, x1, y1 = box; p.rect(box, "#8a8078", 0)
    for i in range(5):
        for s in (-1, 1):
            cx = (x0 + x1) / 2 + s * 34 + i * 6; cy = y1 - 40 - i * 62 - (16 if s > 0 else 0)
            if cy < y0 + 20: continue
            p.ell((cx - 15, cy - 30, cx + 15, cy + 22), "#4a433e", 2); p.ell((cx - 10, cy - 46, cx + 10, cy - 30), "#4a433e", 0)


@static
def africa_map():
    im = map_base(lands=[AFRICA, [(1280, 770), (1318, 760), (1312, 850), (1276, 880)]], names=[("AFRICA", 900, 430, 56)], seas=[("ATLANTIC OCEAN", 520, 760, 34), ("INDIAN OCEAN", 1480, 700, 34)], compass=(1720, 250)).copy()
    place(im, photo(_prints, "Footprints in ash", 400, 500), 390, 420, -7); paperclip(im, 360, 190, 1.2); return im


def s_map(img, t, T, D):
    img.paste(africa_map()); tp = at("c3", "tanzania")
    route(img, [(980, 780), (1040, 720), (1100, 670), LAETOLI], (T - tp - .5) / 1.6); pin(img, LAETOLI[0], LAETOLI[1], (T - tp) / .4)
    plate(img, 1420, 560, [SM("LAETOLI, TANZANIA", (122, 42, 34), 6, 30)], pop(T, tp + .3, .5), bg=PAPERC, border=(74, 52, 30))
    plate(img, 1420, 900, [SM("FOOTPRINTS OF UPRIGHT WALKERS", (122, 42, 34), 4, 26), ("ABOUT 3.6 MILLION YEARS OLD", 44, "old", INKC)], pop(T, at("c3", "three"), .5), bg=PAPERC, border=(74, 52, 30))


def s_again(img, t, T, D):
    img.paste(livingroom()); crate(img, 470, 960); te = at("c5", "each"); k = (T - te) / 1.1
    x = 900 + 300 * clamp((T - te - 1.1) / 3)
    baby(img, x, 960, 380, blend_pose("sit", "stand", k) if T < te + 1.1 else "walk", T, expr="o" if k < 0 else "smile", wiggle=1 if k > 1 else .3)


def bubble(img, x, y, s, k=1.0, size=64, tail=-1, color="#fbf6ea"):
    """A speech bubble whose tail points down toward the speaker (tail -1: to the left, 1: to the right)."""
    if k <= .01: return
    w = text_w(s, size, "sans-bold") + 80; h = size * 1.9; sc = .7 + .3 * ease(k)
    lay = Pen((x - w / 2 - 8, y - h / 2 - 8, x + w / 2 + 8, y + h / 2 + 60)); lay.poly([(x + tail * 20, y + h / 2 - 6), (x + tail * 70, y + h / 2 + 50), (x + tail * 64, y + h / 2 - 6)], color, 5)
    lay.rbox((x - w / 2, y - h / 2, x + w / 2, y + h / 2), h / 2.4, color, 5); lay.rect((x + tail * 24, y + h / 2 - 9, x + tail * 60, y + h / 2 - 4), color, 0); lay.text(x, y, s, size, "sans-bold", INKC)
    sp = lay.image()
    if sc < .995: sp = sp.resize((max(1, int(sp.width * sc)), max(1, int(sp.height * sc))), Image.BICUBIC)
    put(img, sp, x, y + 20, "mm", alpha=clamp(k * 2))


def s_words(img, t, T, D):
    img.paste(livingroom(blur=5, dim=.8)); k1 = pop(T, at("c7", "first"), .35); k2 = pop(T, at("c7", "pairs"), .35)
    with Pen((1180, 800, 1360, 960)).on(img) as p: p.ell((1200, 820, 1340, 960), "#d8674a", 6); p.arc((1216, 836, 1300, 920), 190, 260, "#f3b0a0", 7)
    chibi(img, aged(CHILD, name="Maya, 2"), 800, 960, h=520, T=T, face=1, expr="smile", talk=(k1 > 0 and k1 < 1) or (k2 > 0 and T < at("c7", "pairs") + 1.2), arms="point", head=.5)
    if k2 <= 0: bubble(img, 1080, 330, "ball!", k1, 84)
    else: bubble(img, 1120, 330, "more ball!", k2, 84)


def s_voices(img, t, T, D):
    img.paste(livingroom()); a = int(T * .7) % 2 == 0
    chibi(img, MOTHER, 560, 950, h=470, T=T, face=1, expr="smile", talk=a); chibi(img, FATHER, 1400, 950, h=490, T=T + 1, face=-1, expr="smile", talk=not a, arms="wave")
    chibi(img, aged(CHILD, name="Maya, 2"), 980, 965, h=300, T=T, face=-1 if a else 1, expr="surprised", head=.5)
    for x, on, tl in ((760, a, -1), (1200, not a, 1)):
        if on:
            k = clamp((T * .7 % 1) * 4)
            with Pen((x - 110, 300, x + 110, 470)).on(img) as p:
                p.poly([(x + tl * 30, 420), (x + tl * 78, 462), (x + tl * 64, 420)], "#fbf6ea", 4); p.rbox((x - 100, 310, x + 100, 424), 40, "#fbf6ea", 4)
                for j in range(3): p.line([(x - 60, 342 + j * 26), (x - 60 + (120 - j * 30) * k, 342 + j * 26)], (120, 104, 84), 7)


# ------------------------------------------------------------------ IV. Childhood
@static
def park(blur=0, dim=1.0):
    im = exterior(sky="day", hills=2, trees="round", n_trees=6, ground="#5a8a4a", clouds=4, sun=(1500, 200), horizon=820, seed=3).copy()
    return da2._finish(im, blur, dim)


def s_long(img, t, T, D):
    img.paste(park()); x = lerp(300, 1150, clamp(t / D))
    with Pen((0, 700, W, 1000)).on(img) as p:
        bx = x + 330; by = 900 - abs(math.sin(T * 4)) * 150; p.ell((bx - 44, 966, bx + 44, 984), (50, 80, 44), 0); p.ell((bx - 44, by - 44, bx + 44, by + 44), "#d8674a", 5)
    chibi(img, FRIEND, x - 230, 975, h=330, T=T + .5, face=1, walk=True, expr="smile"); chibi(img, CHILD, x, 980, h=330, T=T, face=1, walk=True, expr="smile", arms="reach")


def s_energy(img, t, T, D):
    img.paste(slate(c="#5a4a2a")); glow(img, 640, 420, 260, AMB, .5 + .2 * math.sin(T * 3)); chibi(img, CHILD, 640, 930, h=620, T=T, expr="smile")
    k = ease((T - at("d2", "forty")) / 1.2); x0, x1, y0, y1 = 1240, 1380, 250, 890
    with Pen((x0 - 10, y0 - 10, x1 + 10, y1 + 10)).on(img) as p:
        p.rbox((x0, y0, x1, y1), 18, (40, 52, 58), 4); yy = y1 - (y1 - y0) * .43 * k
        if k > .02: p.rbox((x0, yy, x1, y1), 18, AMB, 4)
    plate(img, 1310, 180, [SM("HER BODY'S ENERGY", CREAM, 6, 30)], pop(t, .3, .5), bg=None)
    lab(img, (1380, 890 - 640 * .22), (1640, 560), [SM("THE BRAIN", AMB, 8, 32), ("OVER 40%", 60, "old", CREAM)], pop(T, at("d2", "forty") + .3, .5))
    note_small(img, "at its peak in childhood: about 43% of the day's energy (Kuzawa and others, 2014)", pop(T, at("d2", "forty") + .8, .6))


@static
def doorway(dim=1.0):
    im = room(wall="#c89a5a", pattern="stripes", rug=None, props=[("picture", 520, {"y": 330}), ("lamp", 1560)]).copy()
    with Pen((0, 0, W, H)).on(im) as p:
        p.rect((860, 60, 1000, 1000), "#e9dfc6", 5); p.rect((860, 60, 884, 1000), shade("#e9dfc6", .8), 0); p.line([(884, 60), (884, 1000)], OUT, 3)
    return da2._finish(im, 0, dim)


FLOOR = 1000
MARKS = ((1, 300), (2, 352), (3, 392), (4, 424), (5, 452), (6, 478), (8, 528), (10, 574), (11, 606), (12, 646), (13, 684), (14, 708), (15, 718))       # age, height in px above the floor (one invented child)


def marks(img, upto, new=None, k=1.0):
    """The pencil marks on the door frame, up to an age; `new` (an age) is drawn as far as k."""
    with Pen((880, 200, 1000, 760)).on(img) as p:
        for a, h in MARKS:
            if a > upto: break
            kk = k if a == new else 1
            if kk > 0: p.line([(896, FLOOR - h), (896 + 70 * kk, FLOOR - h)], INKC, 4)
            if kk > .7: p.text(988, FLOOR - h - 16, str(a), 22, "script", INKC, "rm")


def s_marks(img, t, T, D):
    img.paste(doorway()); n = min(6, 1 + int(clamp(t / (D - 1)) * 6)); h = dict(MARKS)[n]
    marks(img, n, n, (clamp(t / (D - 1)) * 6) % 1 * 3 if n < 6 or t < D - 1 else 1)
    if n < 2: baby(img, 1130, FLOOR, 300, "stand", T, face=-1, wiggle=0)
    else: chibi(img, aged(CHILD, name="Maya, 2") if n < 4 else CHILD, 1130, FLOOR, h=h * 1.02, T=T, face=-1, expr="smile", head=.5 if n < 4 else None, bob=False)
    plate(img, 1500, 240, [SM("AGE", AMB, 8, 30), BG(str(n), CREAM, 130)], 1)


def s_play(img, t, T, D):
    img.paste(livingroom()); tc, tw = at("d4", "copy"), at("d4", "why"); copy = tc <= T < tw; why = T >= tw
    chibi(img, FATHER, 1420, 950, h=500, T=T + 1, face=-1, expr="smile", arms="up" if copy else "down", talk=why and T > tw + .9)
    chibi(img, CHILD, 900, 965, h=340, T=T, face=1, expr="smile", arms="up" if copy else "point" if why else "hold", talk=why and T < tw + .9)
    if T < tc:
        chibi(img, FRIEND, 520, 965, h=340, T=T + .4, face=1, expr="smile", arms="reach")
        with Pen((500, 500, 1000, 900)).on(img) as p: f = (T * .9) % 1; bx = lerp(600, 840, f); by = 760 - math.sin(f * math.pi) * 150; p.ell((bx - 40, by - 40, bx + 40, by + 40), "#d8674a", 5)
    if why: bubble(img, 1010, 480, "why?", pop(T, tw, .3), 80)


def s_grin(img, t, T, D):
    img.paste(park(blur=10, dim=.75)); x, y, h = 960, 1730, 1400; u = h / 100; chibi(img, CHILD, x, y, h=h, T=T, expr="smile", tilt=0, bob=False)
    hy = y + (-100 + 21) * u; my = hy + 12.2 * u; gap = pop(T, at("d5", "fall"), .3)
    with Pen((x - 90, my - 30, x + 90, my + 40)).on(img) as p:
        for i in range(-3, 3):
            if i == -1 and gap > .5: continue
            p.rbox((x + i * 24 + 1, my - 1.2 * u + 2, x + i * 24 + 23, my - 1.2 * u + 26), 5, "#fbf6ea", 2.5)
    if gap > .5:
        ty = my + 60 + 700 * clamp((T - at("d5", "fall") - .15) / .9) ** 2
        with Pen((x - 60, ty - 20, x + 20, ty + 30)).on(img) as p: p.rbox((x - 40, ty, x - 16, ty + 26), 5, "#fbf6ea", 3)


def teeth(p, cx, cy, n, r, size, k=1.0):
    """A row of n teeth round an arch, seen from above; k: how many of them are in yet."""
    for i in range(n):
        if i >= n * k: break
        a = math.pi * (1.0 + (i + .5) / n); x, y = cx + r * math.cos(a), cy + r * 1.25 * math.sin(a) + r * .5; s = size * (1.25 if abs(i - (n - 1) / 2) > n * .28 else 1)
        p.rbox((x - s / 2, y - s / 2, x + s / 2, y + s / 2), s * .3, "#fbf6ea", 3.5)


def s_teeth(img, t, T, D):
    img.paste(slate(c="#3a4a6a")); k20 = pop(T, at("d5", "twenty"), .9); k32 = pop(T, at("d5", "thirty-two"), .9)
    with Pen((160, 240, 1760, 760)).on(img) as p:
        teeth(p, 560, 500, 10, 150, 40, k20); teeth(p, 560, 640, 10, 150, 40, k20)
        teeth(p, 1360, 470, 16, 200, 44, k32); teeth(p, 1360, 650, 16, 200, 44, k32)
    arrow(img, (850, 560), (1060, 560), AMB, pop(T, at("d5", "making"), .5))
    plate(img, 560, 860, [BG("20", CREAM, 120), SM("MILK TEETH", AMB, 8, 30)], k20, bg=None); plate(img, 1360, 880, [BG("32", CREAM, 120), SM("ADULT TEETH", AMB, 8, 30)], k32, bg=None)
    note_small(img, "diagram: upper and lower rows, counting wisdom teeth")


# ------------------------------------------------------------------ V. Adolescence
def s_signal(img, t, T, D):
    img.paste(slate(c="#4a3a6a")); cx, cy, s = 620, 560, 2.0; bx, by = cx + 12 * s, cy - 84 * s; sx, sy = bx - 6 * s * .68, by + 62 * s * .68
    with Pen((300, 120, 960, 1000)).on(img) as p: profile(p, cx, cy, s); brain(p, bx, by, s * .68)
    for i in range(3):
        k = ((T * .8 + i / 3) % 1)
        with Pen((sx - 150, sy - 150, sx + 150, sy + 150)).on(img) as p: p.ell((sx - 130 * k, sy - 130 * k, sx + 130 * k, sy + 130 * k), None, 6 * (1 - k) + 1, mix(AMB, "#3a2a34", k))
    glow(img, sx, sy, 90, AMB, .7 + .3 * math.sin(T * 5))
    with Pen((sx - 20, sy - 20, sx + 20, sy + 20)).on(img) as p: p.ell((sx - 13, sy - 13, sx + 13, sy + 13), AMB, 4)
    lab(img, (sx, sy), (1330, 330), [SM("A SIGNAL FROM THE BRAIN", AMB, 6, 32)], pop(T, at("e1", "signal"), .5))
    plate(img, 1330, 640, [SM("PUBERTY USUALLY BEGINS", CREAM, 6, 30), ("GIRLS: 8 TO 13", 58, "old", CREAM), ("BOYS: 9 TO 14", 58, "old", GREY)], pop(T, at("e1", "eight"), .5))
    note_small(img, "diagram, not to scale")


def s_spurt(img, t, T, D):
    img.paste(doorway()); f = clamp(t / (D - 1.2)) * 3; n = (11, 12, 13, 13)[int(f)]; hgt = dict(MARKS)
    marks(img, n, n if f < 3 else None, (f % 1) * 3)
    h = lerp(hgt[n - 1] if n > 11 else hgt[10], hgt[n], ease((f % 1) * 2) if f < 3 else 1)
    chibi(img, aged(TEEN, name="Maya, 12", style="pigtails"), 1175, FLOOR, h=h * 1.02, T=T, face=-1, expr="smile", bob=False)
    plate(img, 1600, 480, [SM("IN HER FASTEST YEAR", AMB, 6, 30), ("UP TO 9 cm", 76, "old", CREAM)], pop(T, at("e2", "nine"), .5))


@static
def bedroom(blur=8, dim=.75):
    return room(wall="#6a7a9a", pattern="stripes", rug="#3d6a9c", window=("night", 1320), props=[("bed", 560), ("desk", 1560), ("lamp", 1000), ("picture", 880, {"y": 330})], dark=.45, blur=blur, dim=dim)


def s_teen(img, t, T, D):
    img.paste(bedroom()); glow(img, 1000, 420, 520, "#f2b04a", .35); bust(img, TEEN, 880, 1090, h=840, T=T, face=1, expr="neutral", light=1)


def s_prune(img, t, T, D):
    img.paste(slate(c="#4a3a6a")); tp, tr = at("e4", "pruned"), at("e4", "remain")
    with Pen((300, 150, 1300, 950)).on(img) as p: brain(p, 800, 560, 2.9, lines=False)
    def keep(i):
        if i % 2: return 1 - ease((T - tp - (i % 7) * .12) / .8)
        return .55 + .45 * ease((T - tr) / .8) * (.75 + .25 * math.sin(T * 9 + i))
    wiring(img, 800, 560, 2.9, T, n=40, seed=4, keep=keep)
    plate(img, 1540, 400, [SM("PRUNED AWAY", GREY, 8, 32), IT("connections little used", 34, CREAM)], pop(T, tp, .5))
    plate(img, 1540, 680, [SM("FASTER", AMB, 8, 32), IT("the ones that remain", 34, CREAM)], pop(T, tr, .5))
    note_small(img, "diagram, not to scale")


# ------------------------------------------------------------------ VI. Adulthood
BONE = "#efe6cf"


def s_plates(img, t, T, D):
    img.paste(slate()); k = ease((T - at("f1", "close")) / 1.4); x = 640
    for y in (352, 748):
        if k < 1: glow(img, x, y, 150, TEAL, .6 * (1 - k))
    with Pen((440, 140, 840, 960)).on(img) as p:
        p.limb([(x, 300), (x, 800)], BONE, 84, 5); p.limb([(x + 24, 330), (x + 24, 770)], shade(BONE, .86), 22, 0)
        for y, s in ((250, -1), (850, 1)):
            p.ell((x - 100, y - 62, x + 4, y + 62), BONE, 5); p.ell((x - 4, y - 62, x + 100, y + 62), BONE, 5); p.rect((x - 46, y - 40 - s * 30, x + 46, y + 40 - s * 30), BONE, 0)
        for y in (352, 748):
            hh = lerp(13, 2.5, k); p.rbox((x - 47, y - hh, x + 47, y + hh), 3, mix(TEAL, shade(BONE, .7), k), 2.5 * (1 - k) + .5)
    lab(img, (x + 47, 352), (1300, 330), [SM("GROWTH PLATE", TEAL, 8, 32), IT("cartilage, where the bone lengthens", 34, CREAM)], pop(T, at("f1", "growth"), .5) * (1 - k))
    lab(img, (x + 47, 352), (1300, 330), [SM("CLOSED", AMB, 8, 32), IT("hardened into bone", 34, CREAM)], k)
    plate(img, 1300, 700, [SM("GIRLS: ABOUT 13 TO 15", CREAM, 4, 34), SM("BOYS: ABOUT 15 TO 17", GREY, 4, 34)], pop(T, at("f1", "adult"), .5))
    note_small(img, "a long bone; diagram, not to scale")


def s_adult(img, t, T, D):
    img.paste(livingroom(blur=9, dim=.72, window="city")); glow(img, 1180, 420, 520, "#f2b04a", .35); bust(img, MAYA, 1040, 1090, h=850, T=T, face=-1, expr="smile", light=1)


def s_front(img, t, T, D):
    img.paste(slate(c="#5a4a2a")); k = ease((T - at("f2", "last")) / 1.2)
    with Pen((300, 150, 1300, 950)).on(img) as p: brain(p, 800, 560, 2.9, front=mix("#c8a0a8", AMB, k))
    lab(img, (470, 470), (1500, 330), [SM("THE FRONT PART", AMB, 8, 32), IT("planning", 38, CREAM)], pop(t, .3, .5))
    plate(img, 1500, 700, [SM("AMONG THE LAST TO SETTLE", CREAM, 5, 30)], pop(T, at("f2", "last"), .5))
    note_small(img, "diagram, not to scale")


@static
def years_base():
    im = slate().copy(); x0, x1, y = 300, 1620, 600
    with Pen((0, 0, W, H)).on(im) as p:
        for i in range(132):
            f = i / 131; k = clamp(1.25 - f * 1.15); p.rect((x0 + (x1 - x0) * f, y - 22, x0 + (x1 - x0) * (f + 1 / 131) + 1, y + 22), mix((40, 52, 58), AMB, k), 0)
        for a in (10, 15, 20, 25, 30, 35): xx = x0 + (x1 - x0) * (a - 10) / 25; p.line([(xx, y + 34), (xx, y + 58)], CREAM, 4); p.text(xx, y + 94, str(a), 40, "sans-bold", CREAM)
        p.text(960, y + 160, "AGE", 28, "sans-bold", GREY, "mm", 8)
    return im


def s_nobirthday(img, t, T, D):
    img.paste(years_base()); x = 300 + 1320 * (25 - 10) / 25; k = pop(T, at("f3", "single"), .4)
    if k > 0:
        with Pen((x - 60, 440, x + 60, 580)).on(img) as p: p.text(x, 510, "?", 110 * (.6 + .4 * ease(k)), "old", CREAM)
    plate(img, 960, 300, [SM("THE BRAIN, STILL MATURING", AMB, 8, 32), ("NO SHARP FINISH LINE", 60, "old", CREAM)], pop(t, .3, .5))
    note_small(img, "“mature at 25” is a rule of thumb, not a switch", pop(t, 1.0, .6))


def s_trillion(img, t, T, D):
    img.paste(womb()); z = lerp(1.0, .16, ease(t / (D * .8)))
    with Pen((0, 0, W, H)).on(img) as p:
        for i in range(260):
            a = i * 2.399963; rr = 150 * math.sqrt(i) * z; x, y = 960 + rr * math.cos(a), 540 + rr * math.sin(a) * .8; r = 118 * z
            if -r < x < W + r and -r < y < H + r: cell(p, x, y, r, nucleus=r > 26, c=AMB if i == 0 else PINK)
    slam(img, "30 TRILLION", T - at("f5", "thirty", lead=0), sub="CELLS, ROUGHLY", size=250, y=500, dark=.62)


def s_turn(img, t, T, D):
    img.paste(livingroom(blur=9, dim=.7, window="dusk")); glow(img, 1180, 420, 520, "#f2b04a", .4); bust(img, MID, 900, 1090, h=850, T=T, face=1, expr="neutral", light=1)


@static
def page(blur):
    im = tabletop().copy(); sp = letter(("Dear Maya,", "thank you for the long letter, and for the", "photographs of the children. They have grown", "so much since the summer that I hardly knew", "them. Come and see us when the days are", "longer; the garden will be at its best."), signature="with love", w=900, h=880, small=0)
    place(im, sp, 960, 550, -4); return blurred(im, blur) if blur else im


def s_print(img, t, T, D):
    tb = at("f7", "small"); k = ease((T - tb) / 1.2); img.paste(page(0) if k <= 0 else Image.blend(page(0), page(7), k) if k < 1 else page(7))
    g = ease((T - tb - .9) / .8)
    if g > 0:
        cx, cy, r = lerp(2200, 1040, g), 560 + 10 * math.sin(T * 1.3), 190
        for dx in (-210, 210):
            m = Image.new("L", (2 * r, 2 * r), 0); ImageDraw.Draw(m).ellipse([6, 6, 2 * r - 6, 2 * r - 6], fill=255); x0, y0 = int(cx + dx - r), int(cy - r)
            img.paste(page(0).crop((x0, y0, x0 + 2 * r, y0 + 2 * r)), (x0, y0), m)
        with Pen((cx - 460, cy - 220, cx + 900, cy + 220)).on(img) as p:
            for dx in (-210, 210): p.ell((cx + dx - r, cy - r, cx + dx + r, cy + r), None, 14, (60, 44, 36))
            p.arc((cx - 40, cy - 60, cx + 40, cy + 20), 200, 340, (60, 44, 36), 14); p.line([(cx + 210 + r, cy - 30), (cx + 860, cy - 110)], (60, 44, 36), 14)


def s_old(img, t, T, D):
    img.paste(livingroom(blur=9, dim=.72, window="dusk")); glow(img, 560, 380, 620, "#f08a4b", .4); bust(img, OLD, 1040, 1090, h=850, T=T, face=-1, expr="smile", light=-1)


@static
def hill(blur=0, dim=1.0):
    return exterior(sky="sunset", hills=2, trees="round", n_trees=4, ground="#2a1c2a", clouds=4, sun=(960, 690), horizon=860, seed=5, blur=blur, dim=dim)


def s_same(img, t, T, D):
    img.paste(hill()); lineup(img, T, 960, xs=(330, 640, 960, 1280, 1590), sc=1.75)


# ------------------------------------------------------------------ VII. The echo
def lizard(p, cx, cy, s, c):
    X = lambda a: cx + a * s; Y = lambda b: cy + b * s
    p.line(smooth([(X(60), Y(0)), (X(130), Y(20)), (X(190), Y(-10)), (X(230), Y(10))], 6, False), c, 16 * s)
    for a, b in ((-50, 30), (50, 30)): p.limb([(X(a), Y(0)), (X(a - 14), Y(b)), (X(a - 40), Y(b + 6))], c, 14 * s, 0)
    p.blob([(X(-150), Y(-4)), (X(-110), Y(-26)), (X(0), Y(-34)), (X(80), Y(-16)), (X(80), Y(12)), (X(0), Y(26)), (X(-110), Y(14))], c, 0); p.ell((X(-128), Y(-16), X(-116), Y(-4)), "#e9dfc6", 0)


@static
def old_sheet(i):
    """One of three sketches for the sheet of 'old drawings' (invented for this film: an idea shown in order to cross it out)."""
    p = Pen((0, 0, 360, 420)); ink = (84, 60, 40)
    if i == 0: fish(p, 180, 170, .7, 0)
    elif i == 1: lizard(p, 170, 180, .72, ink)
    else: monkey(p, 170, 290, .92, 0, baby_=False)
    im = p.image()
    if i != 1: a = im.getchannel("A"); im = Image.new("RGBA", im.size, ink + (0,)); im.putalpha(a)
    q = Pen((0, 0, 360, 420)); q.text(180, 370, ("a fish", "a reptile", "an ape")[i], 44, "script", ink); im.alpha_composite(q.image()); return im


@static
def sheet_base():
    im = tabletop().copy(); p = Pen((0, 0, W, H)); p.rect((230, 150, 1690, 900), "#e4d4a8", 4); p.rect((250, 170, 1670, 880), None, 2, (120, 96, 60))
    p.text(960, 240, "An old idea: the embryo replays its ancestors", 50, "script", (84, 60, 40))
    for x in (760, 1160): p.line([(x - 40, 560), (x + 40, 560)], (84, 60, 40), 5); p.poly([(x + 40, 546), (x + 66, 560), (x + 40, 574)], (84, 60, 40), 0)
    paste(im, p.image()); return im


def s_haeckel(img, t, T, D):
    img.paste(sheet_base())
    for i, w in enumerate(("fish", "reptile", "ape")): put(img, old_sheet(i), 540 + i * 420, 560, "mm", alpha=pop(T, at("g2", w), .4))


def s_nottrue(img, t, T, D):
    img.paste(sheet_base())
    for i in range(3): put(img, old_sheet(i), 540 + i * 420, 560, "mm")
    tn = at("g3", "not", lead=.1); stamp(img, 960, 540, "NOT TRUE", T, tn, size=150, rot=-9)
    plate(img, 960, 970, [SM("THE DRAWINGS WERE INACCURATE", CREAM, 6, 30)], pop(T, at("g3", "inaccurate"), .5))


def stamp(img, x, y, s, T, t0, size=70, color=RED, rot=-10):
    """A rubber stamp that lands at t0 with a small scale-pop."""
    t = T - t0
    if t < 0: return
    sc = 1 + 1.2 * (1 - ease(t / .16)); sp = stamp_mark(s, color, size).rotate(rot, resample=Image.BICUBIC, expand=True)
    if sc > 1.01: sp = sp.resize((int(sp.width * sc), int(sp.height * sc)), Image.BICUBIC)
    put(img, sp, x, y, "mm", alpha=clamp(t / .1))


def s_echo(img, t, T, D):
    img.paste(womb(dim=.55)); embryo(img, 960, 540, 300, T, tail=1, arches=1); darken(img, .3)
    t5 = S("g5") - .05
    big(img, 960, 300 if T >= t5 else 520, "WE DO NOT REPLAY OUR ANCESTORS.", 70, GREY if T >= t5 else CREAM, pop(t, .25, .5), style="old")
    if T >= t5: slam(img, "WE CARRY ECHOES", T - t5, sub="OF THEM", size=190, y=560, color=AMB)


RECIPE = ("Take what already works.", "Keep nearly all of it.", "Change one small step.", "Pass it on.", "Begin again.")


@static
def recipe_base():
    im = tabletop().copy(); place(im, letter(RECIPE, title="THE RECIPE", w=760, h=900, small=0), 800, 560, -3); return im


def s_recipe(img, t, T, D):
    img.paste(recipe_base()); ink = (160, 40, 36)
    for i, (s, x, y, t0) in enumerate((("changed", 1450, 380, at("g6", "changes")), ("changed again", 1520, 560, at("g6", "little")), ("and again...", 1490, 740, at("g6", "time", lead=.1)))):
        k = pop(T, t0, .5)
        if k > 0:
            text(img, x, y, s, 70, "script", ink, alpha=k)
            with Pen((1040, y - 60, 1300, y + 60)).on(img) as p: p.line([(1290, y), (1290 - 90 * ease(k), y - 8 + i * 6)], ink, 5)


def _baby_photo(p, box):
    x0, y0, x1, y1 = box; bw, bh = int(x1 - x0), int(y1 - y0); im = Image.new("RGB", (bw, bh), (120, 104, 86)); glow(im, bw // 2, bh // 3, bw * .8, "#e8d8b0", .5)
    baby(im, bw // 2 - 10, bh - 24, bh * .8, "sit", T=1.0); p.im.paste(im.resize((bw * p.ss, bh * p.ss), Image.LANCZOS), (int(x0 * p.ss), int(y0 * p.ss)))


CARDS = ((430, 290, -3, "g7", "arches", "BEFORE BIRTH · WEEK 4", "Arches in the neck", "they become jaw, ear bones, throat"),
         (430, 790, 2.5, "g7", "tail", "BEFORE BIRTH · WEEKS 4 TO 7", "A short tail", "what remains is the tailbone"),
         (1490, 290, 3, "g8", "coat", "BEFORE BIRTH", "A coat of fine hair", "mostly shed before birth"),
         (1490, 790, -2.5, "g8", "goosebumps", "ALL LIFE LONG", "Goosebumps", "for fur we no longer have"))


@static
def board_base():
    im = corkboard().copy(); place(im, photo(_baby_photo, "Maya", 400, 480), 960, 540, 2); return im


def s_board(img, t, T, D):
    img.paste(board_base())
    for x, y, r, i, w, head, body, foot in CARDS:
        k = pop(T, at(i, w), .45)
        string(img, (960 + (x - 960) * .2, 540 + (y - 540) * .3), (x + (960 - x) * .42, y + (540 - y) * .3), k)
        pinned(img, note(head, [body], 520, size=44, foot=foot, head_size=24), x, y, r, k)
    with Pen((930, 290, 990, 350)).on(img) as p: p.ell((947, 300, 973, 326), RED, 3)


def bands(p, x0, x1, y, k=1.0):
    cs = ("#d8423a", "#f2b04a", "#f2e05a", "#7fc96a", "#58a0d6"); w = (x1 - x0) / 5
    for i, c in enumerate(cs):
        if i < 5 * k: p.rect((x0 + i * w, y - 13, x0 + (i + 1) * w, y + 13), c, 3)


def s_hox(img, t, T, D):
    img.paste(slate(c="#3a5a4a")); km, kf = pop(T, at("g9", "mouse"), .5), pop(T, at("g9", "fly"), .5); kb = clamp((T - at("g9", "head")) / 1.0)
    baby(img, 430, 600, 330, "crawl", T, face=-1, plain="#d8b0a0", wiggle=0)
    with Pen((0, 250, W, 760)).on(img) as p:
        bands(p, 300, 560, 660, kb)
        if km > 0:                                                                                          # a mouse, head to the left
            c = "#a8a098"; x, y = 960, 560; p.line(smooth([(x + 110, y + 10), (x + 190, y + 30), (x + 250, y - 10)], 6, False), OUT, 13); p.line(smooth([(x + 110, y + 10), (x + 190, y + 30), (x + 250, y - 10)], 6, False), "#d8a8a0", 7)
            p.blob([(x - 150, y + 14), (x - 96, y - 30), (x, y - 62), (x + 100, y - 30), (x + 120, y + 30), (x, y + 44), (x - 100, y + 40)], c, 5); p.ell((x - 100, y - 82, x - 52, y - 30), shade(c, .85), 5); p.ell((x - 118, y - 12, x - 104, y + 2), OUT, 0)
            bands(p, 820, 1100, 660, km)
        if kf > 0:                                                                                          # a fly, head to the left
            x, y = 1490, 560; p.blob([(x - 30, y - 30), (x + 60, y - 110), (x + 150, y - 90), (x + 60, y - 24)], (200, 220, 230), 4)
            p.ell((x - 20, y - 30, x + 150, y + 36), "#6a5a4a", 5); p.ell((x - 70, y - 36, x, y + 34), "#8a7a5a", 5); p.ell((x - 120, y - 26, x - 62, y + 26), "#7a3a2a", 5)
            for a in (-40, 20, 80): p.line([(x + a * .5, y + 30), (x + a * .5 - 16, y + 70)], OUT, 5)
            for a in (20, 62, 104): p.line([(x + a, y - 28), (x + a - 6, y + 34)], OUT, 3)
            bands(p, 1370, 1640, 660, kf)
    plate(img, 430, 760, [SM("A PERSON", CREAM, 8, 30)], kb, bg=None); plate(img, 960, 760, [SM("A MOUSE", CREAM, 8, 30)], km, bg=None); plate(img, 1505, 760, [SM("A FLY", CREAM, 8, 30)], kf, bg=None)
    plate(img, 960, 180, [SM("HOX GENES", AMB, 8, 34), IT("the same family of genes lays out head to tail", 38, CREAM)], pop(T, at("g9", "genes"), .5))
    note_small(img, "diagram, not to scale; colours stand for the order along the body, not for single genes")


TX0, TX1, TY = 180, 1740, 620


@static
def deep_base():
    im = backdrop("#101a2a", "#04060a", glow_at=(960, 560), glow_c="#2a3a5a").copy()
    with Pen((0, 0, W, H)).on(im) as p:
        p.text(TX0, TY + 80, "3.5 BILLION YEARS AGO", 30, "sans-bold", CREAM, "lm", 3); p.text(TX1, TY + 80, "TODAY", 30, "sans-bold", CREAM, "rm", 3)
        for i in range(8): xx = TX0 + (TX1 - TX0) * i / 7; p.line([(xx, TY + 26), (xx, TY + 44)], GREY, 3)
    note_small(im, "each tick is half a billion years"); return im


def timeline(img, k):
    with Pen((TX0 - 20, TY - 30, TX1 + 20, TY + 30)).on(img) as p:
        p.rbox((TX0, TY - 14, TX1, TY + 14), 14, (30, 40, 56), 3); x = lerp(TX0 + 30, TX1, ease(k)); p.rbox((TX0, TY - 14, x, TY + 14), 14, TEAL, 3)


def s_deep(img, t, T, D):
    img.paste(deep_base()); timeline(img, t / (D - 1))
    plate(img, 960, 330, [SM("LIFE ON EARTH", TEAL, 8, 34), ("AT LEAST 3.5 BILLION YEARS", 72, "old", CREAM)], pop(T, at("g10", "three"), .5), bg=None)


def s_sliver(img, t, T, D):
    img.paste(deep_base()); timeline(img, 1); k = pop(T, at("g11", "three"), .5)
    glow(img, TX1, TY, 80, AMB, k * (.7 + .3 * math.sin(T * 5)))
    with Pen((TX1 - 12, TY - 40, TX1 + 12, TY + 40)).on(img) as p: p.line([(TX1 - 1, TY - 30), (TX1 - 1, TY + 30)], AMB, 3)
    lab(img, (TX1 - 1, TY - 30), (1380, 330), [SM("OUR SPECIES", AMB, 8, 34), ("ABOUT 300,000 YEARS", 64, "old", CREAM)], k)
    plate(img, 960, 860, [IT("on this line: thinner than a hair, less than a hundredth of one percent", 38, CREAM)], pop(T, at("g11", "three") + 1.2, .6), bg=None)


def s_built(img, t, T, D):
    img.paste(womb()); glow(img, 960, 540, 520, "#e8907a", .35 + .08 * math.sin(T * 1.6))
    with Pen((500, 80, 1420, 1000)).on(img) as p: p.ell((520, 100, 1400, 980), (58, 28, 38), 6, (150, 96, 96))
    baby(img, 960, 880, 640, "curl", T, face=-1, expr="sleep", plain=PINK, wiggle=0)


# ------------------------------------------------------------------ VIII. Everyone, everywhere
@static
def globe_base(dim=1.0):
    im = backdrop("#0e1530", "#03040a", glow_at=(960, 540), glow_c="#2a4a8a", glow_r=700).copy(); R = random.Random(3)
    with Pen((0, 0, W, H)).on(im) as p:
        for _ in range(140): x, y, r = R.random() * W, R.random() * H, .8 + R.random() * 1.6; p.ell((x - r, y - r, x + r, y + r), (200, 210, 240), 0)
        p.ell((960 - 400, 540 - 400, 960 + 400, 540 + 400), "#17325a", 6)
        for i in range(1, 6): w = 400 * math.sin(i * math.pi / 6) if i != 3 else 400; yy = 540 - 400 * math.cos(i * math.pi / 6); p.line([(960 - w, yy), (960 + w, yy)], "#2a5a8a", 2.5)
        for i in range(1, 4): w = 400 * i / 4; p.ell((960 - w, 140, 960 + w, 940), None, 2.5, "#2a5a8a")
        p.line([(960, 140), (960, 940)], "#2a5a8a", 2.5); p.ell((960 - 400, 540 - 400, 960 + 400, 540 + 400), None, 6)
    return da2._finish(im, 0, dim)


def births(img, T, n=46, k=1.0):
    """Small lights that come on all over the globe, one after another, and fade: no place in particular."""
    with Pen((540, 120, 1380, 960)).on(img) as p:
        for i in range(n):
            a = rnd("ga", i) * 6.283; rr = 370 * math.sqrt(rnd("gr", i)); x, y = 960 + rr * math.cos(a), 540 + rr * math.sin(a); ph = (T * (.45 + rnd("gs", i) * .3) + rnd("gp", i)) % 1
            if ph < .6:
                f = ph / .6; p.ell((x - 26 * f, y - 26 * f, x + 26 * f, y + 26 * f), None, 3 * (1 - f) + .6, mix("#ffe2a8", "#17325a", f)); r = 6 * (1 - f) + 2; p.ell((x - r, y - r, x + r, y + r), mix("#ffe2a8", "#17325a", f * .8), 0)


def s_world(img, t, T, D):
    img.paste(globe_base()); births(img, T)


def s_births(img, t, T, D):
    img.paste(globe_base()); births(img, T); ts = at("h3", "three", lead=0)
    slam(img, "360,000", T - ts, sub="BABIES BORN EVERY DAY", size=330, y=500, dark=.5)
    note_small(img, "about four every second · United Nations projection for 2026 (World Population Prospects 2024)", pop(T, ts + .8, .6))


def s_billion(img, t, T, D):
    s_everyone(img, t, T, D); ts = at("h5", "eight", lead=0)
    slam(img, "8 BILLION +", T - ts, sub="PEOPLE ALIVE", size=230, y=380, dark=.35)
    plate(img, 960, 640, [IT("about 8.3 billion in 2026: a United Nations projection", 36, CREAM)], pop(T, ts + .8, .6))


@static
def road():
    im = hill().copy()
    with Pen((0, 0, W, H)).on(im) as p: p.poly([(-40, 1080), (-40, 985), (700, 930), (1250, 884), (1500, 866), (1520, 872), (1300, 915), (900, 990), (700, 1080)], "#5a4038", 4)
    return im


def s_road(img, t, T, D):
    img.paste(road()); d = t * 26; rim = "#f6c56a"
    for sp, x, h, kw in ((OLD, 1420, 150, {}), (MAYA, 1200, 215, {}), (TEEN, 960, 250, {}), (CHILD, 700, 205, {})):
        xx = x + d * h / 250; chibi(img, sp, xx, 1010 - (xx - 300) * .09, h=h * 1.15, T=T + x, face=1, walk=True, sil=rim, rim_from=1)
    baby(img, 380 + d, 1012, 190, "crawl", T, sil=rim)


def s_children(img, t, T, D):
    img.paste(livingroom()); crate(img, 470, 960); chibi(img, MAYA, 1480, 950, h=470, T=T, face=-1, expr="smile", arms="reach")
    baby(img, lerp(660, 1220, clamp(t / D)), 960, 360, "walk", T, suit="#8fc4e8", hair="#3a2618")


@static
def friends_base():
    im = tabletop().copy(); place(im, photo_of(FRIEND, "then", 460, 560, expr="smile"), 620, 540, -6); place(im, photo_of(aged(FRIEND, age="old", hair="#b9b4ac", glasses=True, name="friend, old"), "now", 460, 560, expr="smile"), 1300, 560, 5); return im


def s_friends(img, t, T, D):
    img.paste(friends_base()); arrow(img, (880, 560), (1040, 560), CREAM, pop(t, .4, .6))


def s_mirror(img, t, T, D):
    img.paste(room(wall="#7a5a6a", pattern="fleur", rug=None, props=[("lamp", 400), ("cabinet", 1560)], blur=5, dim=.7)); box = (640, 110, 1280, 990)
    glass = Image.new("RGB", (640, 880), (0, 0, 0)); glass.paste(livingroom(blur=12, dim=.8).crop((640, 110, 1280, 990)))
    fade_in(glass, .3 * (.6 + .4 * math.sin(T * .8)), lambda lay: chibi(lay, CHILD, 150, 840, h=330, T=T, expr="smile"))
    bust(glass, OLD, 330, 890, h=760, T=T, expr="smile", light=-1)
    m = Image.new("L", (640, 880), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, 639, 879], 300, fill=255); img.paste(glass, box[:2], m)
    with Pen((600, 70, 1320, 1030)).on(img) as p: p.rbox((632, 102, 1288, 998), 306, None, 26, "#c9a23a"); p.rbox((618, 88, 1302, 1012), 316, None, 5); p.rbox((646, 116, 1274, 984), 294, None, 4)


def s_never(img, t, T, D):
    img.paste(doorway()); marks(img, 15); glow(img, 930, 560, 560, "#ffcf8a", .25 + .1 * math.sin(T * .9))


# ------------------------------------------------------------------ the close
def s_chain(img, t, T, D):
    img.paste(exterior(sky="dawn", hills=2, trees="none", clouds=3, sun=(360, 760), horizon=860, seed=9, ground="#2a2430")); n = 13
    for i in range(n):                                                                                     # the far ones first
        f = i / (n - 1); x = lerp(330, 1180, f ** .8); h = lerp(46, 400, f ** 1.6); y = lerp(866, 990, f ** 1.3); a = lerp(.25, 1, f)
        for dx, sk in ((-.2, False), (.2, True)):
            fade_in(img, a * pop(T, at("k2", "parents") + (n - 1 - i) * .16, .4), lambda lay, x=x, y=y, h=h, dx=dx, sk=sk, i=i: figure(lay, x + dx * h, y, h, "stand", face=1, T=T + i, coat=not sk, skirt=sk, rim="#ffd9a0", rim_from=-1))
    chibi(img, MOTHER, 1400, 1000, h=400, T=T, face=1, expr="smile"); chibi(img, FATHER, 1560, 1000, h=420, T=T + 1, face=-1, expr="smile"); chibi(img, CHILD, 1485, 1030, h=270, T=T + 2, expr="smile")


@static
def night():
    return exterior(sky="night", hills=2, trees="none", clouds=0, stars=260, horizon=900, seed=4, ground="#0a0c16")


def s_stars(img, t, T, D):
    img.paste(night()); sx, sy = 520, 300; glow(img, sx, sy, 420 + 30 * math.sin(T * 2), "#ffe2a8", .9); glow(img, sx, sy, 120, "#ffffff", .9)
    ex, ey = 1400, 620
    with Pen((0, 0, W, H)).on(img) as p:
        for i in range(36):
            f = (T * .16 + rnd("sf", i)) % 1; q = rnd("sq", i) - .5; x = lerp(sx, ex, f) + q * 300 * math.sin(f * math.pi); y = lerp(sy, ey, f) - 220 * math.sin(f * math.pi) * (.6 + q); r = 5 + 4 * rnd("sr", i)
            p.ell((x - r, y - r, x + r, y + r), mix("#ffe2a8", TEAL if i % 2 else ROSE, .5 + .5 * f), 0)
    chibi(img, MAYA, ex, 960, h=440, T=T, face=-1, sil="#ffe2a8", rim_from=-1)
    plate(img, 900, 800, [SM("CARBON", TEAL, 8, 34)], pop(T, at("k3", "carbon"), .5)); plate(img, 900, 890, [SM("OXYGEN", ROSE, 8, 34)], pop(T, at("k3", "oxygen"), .5))
    lab(img, (sx + 60, sy + 40), (560, 620), [SM("MADE INSIDE STARS", AMB, 8, 32)], pop(T, at("k3", "stars"), .5))


def s_person(img, t, T, D):
    img.paste(hill()); w = [at("k4", "grow"), at("k4", "grow"), at("k4", "learn"), at("k4", "love"), at("k4", "old")]
    lineup(img, T, 960, xs=(330, 640, 960, 1280, 1590), sc=1.75, k=[1 if T > a else 0 for a in w])
    kh = pop(T, w[3] + .1, .4)
    if kh > 0:
        with Pen((1210, 330, 1350, 470)).on(img) as p: s = 44 * ease(kh); x, y = 1280, 420; p.blob([(x, y + s * .9), (x - s, y - s * .1), (x - s * .55, y - s * .8), (x, y - s * .35), (x + s * .55, y - s * .8), (x + s, y - s * .1)], "#e0483e", 4)


def s_gift(img, t, T, D):
    img.paste(nursery(blur=12, dim=.5)); glow(img, 700, 300, 800, "#ffcf8a", .5); grip(img, T, (T - S("k5") - .2) / 1.4, old=True)


def s_thanks(img, t, T, D):
    img.paste(night()); glow(img, 960, 900, 900, "#f0a05a", .35); lineup(img, T, 1030, xs=(330, 640, 960, 1280, 1590), sc=1.2, sil="#f0a05a")
    te = E("k6") - S("k6") + 1.0
    if t > te: end_card(img, "The gift of life.", t - te, D, sub="WORTH NOTICING  ·  WORTH A THANK YOU", size=110, dim=.42)


SRC = ("Sources: UNSW Embryology; Endowment for Human Development; MedlinePlus; Cleveland Clinic; Stanford Medicine Children’s Health; MSD Manual; "
       "World Health Organization (motor milestones, 2006); Smithsonian Human Origins; NIDCD; NIMH; Nemours KidsHealth; Harvard Health; National Eye Institute; "
       "Graham and Richardson (2012); Futagi and others (2012); Bianconi and others (2013); Kuzawa and others (2014); Hatton and others (2023); Santos and others (2024); "
       "Understanding Evolution, University of California, Berkeley; Scientific American; United Nations, World Population Prospects 2024, read through Our World in Data; NASA.")


def s_sources(img, t, T, D):
    img.paste(backdrop("#1a1420", "#050406")); k = ease(t / .6)
    text(img, 960, 150, "THE GIFT OF LIFE", 80, "old", CREAM, alpha=k)
    for i, l in enumerate(wrap(SRC, 31, "serif", 1600)): text(img, 960, 280 + i * 47, l, 31, "serif", CREAM, alpha=ease((t - .3) / .6))
    text(img, 960, 800, "Facts checked on 8 December 2026. Population figures are United Nations projections for 2026.", 32, "serif-italic", GREY, alpha=ease((t - .6) / .6))
    text(img, 960, 860, "Maya is invented; no real person is drawn. Diagrams are not to scale. The full list is in the story’s research.md.", 32, "serif-italic", GREY, alpha=ease((t - .8) / .6))


SHOTS = [
    shot(0, s_breath, cam="in", grade="warm", tag="THE FIRST MINUTE"),
    shot(S("o2") - .3, s_grip, cam=cam(1.0, 1.07, 0, 0, -30, 0), grade="warm"),
    shot(S("o3") - .3, s_everyone, cam="left", grade="sunset", trans="dissolve"),
    shot(S("o4") - .3, s_notice, cam=cam(1.06, 1.16, 120, -20, 120, -20), grade="warm", trans="dissolve"),
    shot(E("o4") + 1.0, s_title, cam="still", grade="neutral", trans="black", vig=.4),
    shot(C("a1"), card("I", "Before Birth", "sun"), cam="still", grade="card", trans="black"),
    shot(N("a1"), s_cell, cam="in", grade="neutral", trans="black", tag="DAY 1"),
    shot(S("a3") - .3, s_divide, cam="still", grade="neutral", tag="THE FIRST DAYS"),
    shot(S("a5") - .4, s_heart, cam="in", grade="neutral", trans="dissolve", tag="ABOUT DAY 22"),
    shot(S("a6") - .3, s_embryo, cam="still", grade="neutral", trans="dissolve", tag="WEEKS 4 TO 5"),
    shot(S("a7") - .3, s_fish, cam="in", grade="cold"),
    shot(S("a8") - .3, s_become, cam="still", grade="neutral"),
    shot(S("a9") - .3, s_tail, cam="in", grade="neutral", tag="BY ABOUT WEEK 7"),
    shot(S("a10") - .3, s_lanugo, cam="in", grade="neutral", trans="dissolve", tag="THE MIDDLE MONTHS"),
    shot(S("a11") - .3, s_lungs, cam="still", grade="neutral", trans="dissolve", tag="NINE MONTHS"),
    shot(E("a12") + .5, s_born, cam="in", grade="warm", trans="flash", tag="AGE 0"),
    shot(C("b1"), card("II", "The First Year", "star"), cam="still", grade="card", trans="black"),
    shot(N("b1"), s_arrive, cam="in", grade="warm", trans="black", tag="AGE 0"),
    shot(S("b2") - .3, s_reflex, cam=cam(1.0, 1.06, 0, 0, -30, 0), grade="warm"),
    shot(S("b5") - .3, s_monkey, cam="right", grade="sunset", trans="dissolve"),
    shot(S("b6") - .3, s_brain, cam="still", grade="neutral", trans="dissolve"),
    shot(S("b7") - .5, s_roll, cam="in", grade="warm", tag="THE FIRST YEAR"),
    shot(S("b8") - .4, s_sit, cam=cam(1.05, 1.09), grade="warm", tag="THE FIRST YEAR"),
    shot(S("b9") - .4, s_crawl, cam="right", grade="warm", tag="THE FIRST YEAR"),
    shot(S("b10") - .4, s_stand, cam=cam(1.04, 1.1, 60, 30, 60, 30), grade="warm", tag="THE FIRST YEAR"),
    shot(C("c1"), card("III", "First Steps, First Words", "bird"), cam="still", grade="card", trans="black"),
    shot(N("c1"), s_walk, cam="right", grade="warm", trans="black", tag="AGE 1"),
    shot(S("c2") - .3, s_window, cam="still", grade="neutral"),
    shot(S("c3") - .3, s_map, cam=cam(1.0, 1.08, 0, 0, 120, 60), grade="neutral", trans="dissolve"),
    shot(S("c5") - .3, s_again, cam="in", grade="warm", tag="AGE 1"),
    shot(S("c7") - .3, s_words, cam="in", grade="warm", tag="AGE 1 TO 2"),
    shot(S("c8") - .3, s_voices, cam="still", grade="warm", tag="AGE 2"),
    shot(C("d1"), card("IV", "Childhood", "sun"), cam="still", grade="card", trans="black"),
    shot(N("d1"), s_long, cam="right", grade="dawn", trans="black", tag="AGE 6"),
    shot(S("d2") - .3, s_energy, cam="still", grade="neutral"),
    shot(S("d3") - .3, s_marks, cam=cam(1.0, 1.05, 0, -40, 0, -60), grade="warm", trans="dissolve"),
    shot(S("d4") - .3, s_play, cam="in", grade="warm"),
    shot(S("d5") - .3, s_grin, cam="in", grade="dawn", tag="AGE 6"),
    shot(at("d5", "twenty", lead=.5), s_teeth, cam="still", grade="neutral"),
    shot(C("e1"), card("V", "Adolescence", "bolt"), cam="still", grade="card", trans="black"),
    shot(N("e1"), s_signal, cam="in", grade="neutral", trans="black", tag="AGE 11"),
    shot(S("e2") - .3, s_spurt, cam=cam(1.0, 1.05, 0, -60, 0, -90), grade="warm", tag="AGE 11 TO 13"),
    shot(E("e2") + .7, s_teen, cam="in", grade="night", tag="AGE 14"),
    shot(at("e4", "many", lead=.4), s_prune, cam="still", grade="neutral", trans="dissolve"),
    shot(C("f1"), card("VI", "Adulthood", "tower"), cam="still", grade="card", trans="black"),
    shot(N("f1"), s_plates, cam="still", grade="neutral", trans="black", tag="AGE 15"),
    shot(E("f1") + .6, s_adult, cam="in", grade="warm", tag="AGE 25"),
    shot(at("f2", "front", lead=.5), s_front, cam="still", grade="neutral", trans="dissolve"),
    shot(S("f3") - .3, s_nobirthday, cam="still", grade="neutral"),
    shot(S("f5") - .3, s_trillion, cam="still", grade="neutral", trans="dissolve"),
    shot(S("f6") - .3, s_turn, cam="out", grade="sunset", tag="AGE 45"),
    shot(S("f7") - .3, s_print, cam="in", grade="warm"),
    shot(S("f8") - .3, s_old, cam="in", grade="sunset", tag="AGE 80"),
    shot(S("f9") - .3, s_same, cam="left", grade="sunset", trans="dissolve"),
    shot(C("g2"), card("VII", "The Echo", "wave"), cam="still", grade="card", trans="black"),
    shot(N("g2"), s_haeckel, cam="in", grade="sepia", trans="black"),
    shot(S("g3") - .3, s_nottrue, cam=cam(1.06, 1.1), grade="neutral"),
    shot(S("g4") - .3, s_echo, cam="in", grade="neutral", trans="dissolve"),
    shot(S("g6") - .3, s_recipe, cam="in", grade="warm"),
    shot(S("g7") - .3, s_board, cam=cam(1.05, 1.09, -50, 0, -50, 0), grade="warm"),
    shot(S("g8") - .3, s_board, cam=cam(1.05, 1.09, 50, 0, 50, 0), grade="warm"),
    shot(S("g9") - .3, s_hox, cam="still", grade="neutral", trans="dissolve"),
    shot(S("g10") - .3, s_deep, cam="still", grade="cold", trans="dissolve"),
    shot(S("g11") - .3, s_sliver, cam=cam(1.0, 1.1, 0, 0, 90, 0), grade="cold"),
    shot(S("g12") - .3, s_built, cam="in", grade="neutral", trans="dissolve"),
    shot(C("h2"), card("VIII", "Everyone, Everywhere", "star"), cam="still", grade="card", trans="black"),
    shot(N("h2"), s_world, cam="in", grade="neutral", trans="black"),
    shot(S("h3") - .3, s_births, cam="still", grade="neutral"),
    shot(S("h5") - .3, s_billion, cam="left", grade="sunset"),
    shot(at("h5", "somewhere", lead=.2), s_road, cam="right", grade="sunset", trans="dissolve"),
    shot(S("h6") - .3, s_children, cam="in", grade="warm", tag="A GENERATION LATER"),
    shot(S("h7") - .3, s_friends, cam="in", grade="warm"),
    shot(S("h8") - .3, s_mirror, cam="in", grade="warm"),
    shot(S("h9") - .3, s_never, cam=cam(1.0, 1.1, 0, -40, 0, -80), grade="warm", trans="dissolve"),
    shot(C("k2"), card("", "The Gift", "sun"), cam="still", grade="card", trans="black"),
    shot(N("k2"), s_chain, cam="left", grade="dawn", trans="black"),
    shot(S("k3") - .3, s_stars, cam="in", grade="night", trans="dissolve"),
    shot(S("k4") - .3, s_person, cam="still", grade="sunset", trans="dissolve"),
    shot(S("k5") - .4, s_gift, cam=cam(1.0, 1.07, 0, 0, -30, 0), grade="warm", trans="dissolve"),
    shot(S("k6") - .3, s_thanks, cam="in", grade="night", trans="dissolve"),
    shot(E("k6") + 5.6, s_sources, cam="still", grade="card", trans="black"),
]

if __name__ == "__main__":
    run_shots(SHOTS, cast=sheet)
