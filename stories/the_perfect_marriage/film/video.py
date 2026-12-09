"""The Perfect Marriage. One draw function per shot; every start comes from the narration (S, E, Wd in kit.py look a line up by its id in
script.json). Everything said or shown is in ../research.md: change the two together.
Mira, Bea, Jules and Cora are invented. The paper's author is a name on a card. No logo is drawn. The diagrams are pictures of ideas:
the only computed one is the scatter of distances (pieces.jl_demo); the grids of market pairs carry no values."""
import da2
from da2 import *
import sfkit
from sfkit import DUR
from cast import *
from kit import *
from pieces import *

da2.GRAIN = 0.0                                                             # no grain: with grain the silent video alone was 91 MB; this keeps the MP4 well under 100 MB


def card(numeral, title, emblem):
    def s_card(img, t, T, D): chapter_card(img, t, D, numeral, title, emblem, fade=.4)
    return s_card


def C(i): return S(i) - 3.3                                                 # a chapter card: it ends just before its first line begins
def N(i): return S(i) - .3                                                  # ... and the chapter's first shot fades up here
def at(i, w, nth=0, lead=.25): return Wd(i, w, nth) - lead                  # a little before a word, so the picture is there as it is said
def P(i, w, nth=0, d=.45, lead=.25): return lambda T: pop(T, at(i, w, nth, lead), d)


def lab(img, pt, at_, rows, k, color=CREAM):
    """A label with a leader line from the thing (pt) to the plate (at_)."""
    if k <= .01: return
    e = along(pt, at_, ease(k))
    with Pen((min(pt[0], e[0]) - 14, min(pt[1], e[1]) - 14, max(pt[0], e[0]) + 14, max(pt[1], e[1]) + 14)).on(img) as p:
        p.line([pt, e], OUT, 7); p.line([pt, e], color, 3); p.ell((pt[0] - 8, pt[1] - 8, pt[0] + 8, pt[1] + 8), color, 2.5)
    plate(img, at_[0], at_[1], rows, k, pad=18)


def scaled(sp, s): return sp if s == 1 else _scaled(sp, s)


_SC = {}


def _scaled(sp, s):
    key = (id(sp), s)
    if key not in _SC: _SC[key] = sp.resize((int(sp.width * s), int(sp.height * s)), Image.LANCZOS)
    return _SC[key]


def sheet_at(img, sp, x, y, s=1.0, k=1.0, rot=0):
    """A table sprite centred on (x, y), with a drop shadow."""
    if k > .01: place(img, scaled(sp, s), x, y - (1 - ease(k)) * 16, rot, 1, 10, clamp(k))


CA = cloud_pts(1, 70, 1, .8, .3); CB = cloud_pts(2, 90, 1.1, .9, -.35); TIGHT = cloud_pts(3, 60, .33, .33); WIDE = cloud_pts(4, 90, 1.3, 1.1)


# ------------------------------------------------------------------ the cold open
def mira_and_tables(img, T, k, expr):
    img.paste(study(blur=7, dim=.72)); glow(img, 1240, 520, 560, "#ffcf8a", .3)
    calm(img, MIRA, 600, 1100, h=880, T=T, expr=expr, face=1, light=1)
    sheet_at(img, table_a(head="MARKET A"), 1230, 330, 1.15, k, -5); sheet_at(img, table_b(head="MARKET B"), 1400, 720, 1.0, pop(k, .35, .65), 4)


def s_desk(img, t, T, D): mira_and_tables(img, T, clamp(t / .5 + .55), "worried")


@static
def two_tables():
    im = tabletop().copy(); place(im, scaled(table_a(head="MARKET A"), 1.5), 400, 600, -3); place(im, scaled(table_b(head="MARKET B"), 1.5), 1350, 610, 2)
    return im


def s_tables(img, t, T, D):
    img.paste(two_tables())
    plate(img, 400, 150, [BG("566", BLUE, 92), SM("COMPANIES", CREAM, 6, 28)], P("o2", "five")(T), pad=16); plate(img, 1330, 200, [SM("FAR MORE", CORAL, 8, 48)], P("o2", "far")(T))
    plate(img, 960, 990, [IT("one column for each company · one row for each day", 34, CREAM)], pop(t, .2, .5))


def s_question(img, t, T, D):
    img.paste(ground("night")); calm(img, MIRA, 470, 1100, h=860, T=T, expr="worried", face=1, light=1)
    dots(img, CA, 1130, 440, BLUE, 10, 1, 120, T); dots(img, CB, 1530, 600, CORAL, 10, 1, 110, T)
    k = P("o4", "alike")(T); big(img, 1330, 500, "?", 240, CREAM, k, scale=1.3 - .3 * ease(k)); plate(img, 1330, 920, [SM("HOW ALIKE ARE THEY?", CREAM, 8, 40)], k)


def s_crowds(img, t, T, D):
    img.paste(ground("ink")); dots(img, CA, 520, 540, BLUE, 9, 1, 150, T); dots(img, CB, 1400, 540, CORAL, 9, 1, 140, T)
    i = int(t / 1.0); a = CA[(i * 7) % len(CA)]; b = CB[(i * 11) % len(CB)]; kk = clamp((t % 1.0) / .45) * clamp((1.0 - t % 1.0) / .2)
    ruler(img, (520 + a[0] * 150, 540 + a[1] * 150), (1400 + b[0] * 140, 540 + b[1] * 140), kk)
    plate(img, 960, 130, [SM("THE DISTANCE BETWEEN TWO CROWDS?", CREAM, 8, 44)], pop(t, .15, .5))
    plate(img, 960, 980, [IT("from which dot, to which dot?", 38, GREY)], pop(t, 1.4, .5), bg=None)


@static
def title_base():
    im = backdrop("#1c1a2c", "#050408", glow_at=(960, 660), glow_c="#8a5a2a", glow_r=860, glow_k=.7).copy()
    with Pen((200, 936, 1720, 946)).on(im) as p: p.line([(360, 940), (1560, 940)], (120, 104, 84), 2)
    return im


def s_title(img, t, T, D):
    img.paste(title_base()); k = ease(t / .5)
    big(img, 960, 200, "THE PERFECT MARRIAGE", 112, CREAM, k)
    plate(img, 960, 330, [IT("how to measure the distance between two crowds of numbers", 54, CREAM)], pop(t, .5, .6), bg=None)
    k1, k2, k3 = pop(t, 1.3, .5), pop(t, 1.9, .5), pop(t, 2.9, .5)
    if k2 > .01: lantern(img, 620, 520, 1.5 * (.8 + .2 * k2), k2, T)
    if k1 > .01: lens(img, 960, 600, 1.6, 1.0, k1)
    if k3 > .01: pendulum(img, 1300, 500, 200, swing(T, 2.4, 24), 1.5, VIO)
    for x, s, c, kk in ((620, "A FAITHFUL SHADOW", AMB, k2), (960, "OVERLAP", TEAL, k1), (1300, "MOVING TOGETHER", VIO, k3)): plate(img, x, 850, [SM(s, c, 5, 28)], kk, bg=None)
    big(img, 790, 620, "+", 90, GREY, min(k1, k2)); big(img, 1130, 620, "+", 90, GREY, k3)
    plate(img, 960, 990, [SM("TWO IDEAS, MARRIED  ·  AND A THIRD", GREY, 6, 26)], pop(t, 3.4, .6), bg=None)


@static
def credit_card():
    w, h = 1500, 560; p = Pen((0, 0, w, h)); p.rect((3, 3, w - 3, h - 3), PAPERC, 4); p.rect((18, 18, w - 18, h - 18), None, 2, (150, 130, 100))
    p.text(w / 2, 78, "FROM THE PAPER", 30, "sans-bold", "#7a2a22", "mm", 10)
    p.text(w / 2, 170, "The Perfect Marriage and Much More:", 60, "serif-bold", INKC); p.text(w / 2, 250, "Combining Dimension Reduction, Distance Measures and Covariance", 35, "serif-bold", INKC)
    p.line([(w / 2 - 240, 310), (w / 2 + 240, 310)], (150, 130, 100), 2)
    p.text(w / 2, 372, "Ravi Kashyap", 54, "serif", INKC); p.text(w / 2, 462, "Physica A: Statistical Mechanics and its Applications, 536 (2019)", 36, "serif-italic", (70, 56, 44))
    return p.image()


def s_credit(img, t, T, D):
    img.paste(ground("ink")); place(img, credit_card(), 960, 480 - (1 - ease(t / .5)) * 14, -1.2, 1, 14, clamp(t / .35 + .3))
    plate(img, 960, 900, [IT("Mira, Bea, Jules and Cora are invented for this film; no real person is drawn.", 34, GREY)], pop(t, 1.0, .6), bg=None)


# ------------------------------------------------------------------ I. Two points, two crowds
def s_ruler(img, t, T, D):
    img.paste(ground("cold")); a, b = (520, 600), (1400, 460)
    ruler(img, a, b, pop(T, at("a1", "ruler", lead=.6), .9))
    for (x, y), c, s in ((a, BLUE, "A"), (b, CORAL, "B")):
        glow(img, x, y, 110, c, .5); ring(img, x, y, 17, OUT, 1, 5, c); text(img, x, y - 70, s, 56, "serif-bold", CREAM)
    plate(img, 960, 160, [SM("TWO POINTS", CREAM, 8, 44)], pop(t, .1, .4)); plate(img, 960, 900, [SM("DISTANCE: EASY", GREEN, 8, 44)], P("a1", "ruler", lead=-.5)(T))


def s_cloud(img, t, T, D):
    img.paste(ground("cold")); k = pop(T, at("a2", "crowd", lead=.5), 1.6)
    if k < 1: glow(img, 960, 540, 110, BLUE, .5 * (1 - k)); ring(img, 960, 540, 17, OUT, 1, 5, BLUE)
    dots(img, cloud_pts(9, 150, 1.25, .8, .35), 960, 540, BLUE, 10, 1, 30 + 150 * ease(k), T)
    plate(img, 960, 150, [SM("ONE MARKET", CREAM, 8, 44)], pop(t, .1, .4))
    plate(img, 960, 950, [SM("NOT A POINT: A CLOUD OF NUMBERS", BLUE, 6, 42)], P("a2", "crowd")(T))


@static
def data_card(label, seed, color):
    w, h = 400, 330; p = Pen((0, 0, w, h + 16)); p.rect((3, 16, w - 3, h + 13), "#efe6cf", 3); R = random.Random(seed)
    for _ in range(46):
        x, y = w / 2 + R.gauss(0, 70), 150 + R.gauss(0, 42)
        if 30 < x < w - 30 and 60 < y < 240: p.ell((x - 7, y - 7, x + 7, y + 7), color, 2.5)
    p.line([(28, 262), (w - 28, 262)], (190, 176, 150), 2); p.text(w / 2, 298, label, 34, "sans-bold", INKC, "mm", 4)
    p.ell((w / 2 - 13, 3, w / 2 + 13, 29), RED, 3); p.ell((w / 2 - 7, 8, w / 2 - 1, 14), lite(RED, 1.6), 0)
    return p.image()


BOARD = [("MARKETS", 1, BLUE, 400, 300, -4, "markets"), ("HOSPITALS", 2, TEAL, 1520, 300, 3, "hospitals"), ("UNIVERSITIES", 3, VIO, 400, 770, 3, "universities"), ("CITIES", 4, CORAL, 1520, 770, -3, "cities")]


def board(img, T, ks, mid, src=1.0):
    img.paste(corkboard())
    for (label, seed, c, x, y, r, w), k in zip(BOARD, ks):
        string(img, (960 + (x - 960) * .3, 540 + (y - 540) * .3), (x + (960 - x) * .38, y + (540 - y) * .3), k); pinned(img, data_card(label, seed, c), x, y, r, k)
    pinned(img, note("", mid, 520, color="#f6ead0", size=46, pinned=True), 960, 540, -2, 1)
    plate(img, 960, 1010, [IT("the paper’s own examples of what could be compared · Abstract", 30, CREAM)], src, pad=14)


def s_habit(img, t, T, D): board(img, T, [P("a4", w)(T) for *_, w in BOARD], ["MORE AND MORE DATA", "to decide better"], pop(t, 1.2, .6))


def s_compare(img, t, T, D):
    img.paste(ground("night")); calm(img, MIRA, 470, 1100, h=860, T=T, expr="neutral", face=1, light=1)
    dots(img, CA, 1090, 480, BLUE, 10, 1, 105, T); dots(img, CB, 1590, 480, CORAL, 10, 1, 100, T)
    k = P("a6", "compare")(T); arrow(img, (1340, 480), (1250, 480), CREAM, k, 7, 22); arrow(img, (1340, 480), (1430, 480), CREAM, k, 7, 22)
    plate(img, 1340, 860, [SM("TO CHOOSE", CREAM, 8, 40), SM("FIRST COMPARE", AMB, 8, 40)], pop(t, .15, .5))


# ------------------------------------------------------------------ II. Why the easy answers fail
def s_avg(img, t, T, D):
    img.paste(ground("stress")); chip(img, "EASY ANSWER 1", REDC, pop(t, .05, .3)); k = pop(T, at("b1", "averages", lead=1.5), 1.1); s = lerp(125, 30, ease(k))
    a, b = (620, 520), (1300, 560); dots(img, CA, a[0], a[1], BLUE, 8, 1, s, T if k < .5 else None); dots(img, CB, b[0], b[1], CORAL, 8, 1, s, T if k < .5 else None)
    ruler(img, (a[0] + 40, a[1] + 4), (b[0] - 40, b[1] - 4), pop(T, at("b1", "averages", lead=.4), .7)); cross(img, a[0], a[1], CREAM, 34, k); cross(img, b[0], b[1], CREAM, 34, k)
    plate(img, 960, 930, [SM("COMPARE THE AVERAGES", CREAM, 8, 44)], pop(t, .15, .5))


def s_same_centre(img, t, T, D):
    img.paste(ground("stress")); chip(img, "EASY ANSWER 1", REDC)
    dots(img, WIDE, 760, 540, CORAL, 9, 1, 190, T); dots(img, TIGHT, 760, 540, BLUE, 9, 1, 120, T); cross(img, 760, 540, CREAM, 30, pop(t, .2, .4))
    lab(img, (760, 540), (1400, 250), [SM("THE SAME CENTRE", CREAM, 6, 36), IT("distance between the averages: none", 30, GREY)], P("b2", "centre")(T))
    lab(img, (800, 570), (1420, 520), [SM("ONE TIGHT", BLUE, 6, 36)], P("b2", "tight")(T), BLUE); lab(img, (1010, 700), (1440, 760), [SM("ONE SCATTERED", CORAL, 6, 36)], P("b2", "scattered")(T), CORAL)


TX0 = 250                                                                   # the left edge the two tables share in chapter II


def two_rows(img, T, kl, kx):
    sa, sb = scaled(table_a(head="MARKET A"), 1.35), scaled(table_b(head="MARKET B"), 1.35)
    place(img, sa, TX0 + sa.width / 2, 330, 0); place(img, sb, TX0 + sb.width / 2, 850, 0); cw = 34 * 1.35; x0 = TX0 + 12 * 1.35
    with Pen((TX0, 500, TX0 + sb.width, 660)).on(img) as p:
        for c in range(B_COLS):
            x = x0 + (c + .5) * cw
            if c < A_COLS:
                k = clamp(kl * A_COLS - c)
                if k > 0: p.line([(x, 520), (x, 520 + 110 * k)], OUT, 8); p.line([(x, 520), (x, 520 + 110 * k)], GREEN, 4)
            elif kx > 0 and clamp(kx * (B_COLS - A_COLS) - (c - A_COLS)) > 0:
                for a, b in (((x - 13, 596), (x + 13, 632)), ((x - 13, 632), (x + 13, 596))): p.line([a, b], OUT, 9); p.line([a, b], REDC, 5)


def s_columns(img, t, T, D):
    img.paste(ground("stress")); chip(img, "EASY ANSWER 2", REDC, pop(t, .05, .3)); two_rows(img, T, pop(T, at("b3", "column", lead=.3), 1.8), 0)
    plate(img, 1420, 330, [SM("LINE THEM UP", CREAM, 6, 40), SM("COLUMN BY COLUMN", GREEN, 6, 40)], pop(t, .2, .5))


def s_mismatch(img, t, T, D):
    img.paste(ground("stress")); chip(img, "EASY ANSWER 2", REDC); two_rows(img, T, 1, pop(T, at("b4", "same", lead=.5), 1.2))
    plate(img, 1420, 330, [BG("566", BLUE, 96), SM("COLUMNS", CREAM, 6, 30)], pop(t, .15, .4)); plate(img, 1240, 520, [SM("FAR MORE COLUMNS: NO PARTNER", REDC, 5, 34)], P("b4", "same", lead=-.3)(T))


def s_dimension(img, t, T, D):
    img.paste(ground("stress")); sa = scaled(table_a(head="MARKET A", hot=(4,)), 1.6); place(img, sa, 470, 560, 0)
    lab(img, (470 - sa.width / 2 + (12 + 4.5 * 34) * 1.6, 330), (560, 200), [SM("ONE COLUMN = ONE DIMENSION", GOLD, 5, 36)], P("b5", "dimension", lead=.6)(T), GOLD)
    k = P("b5", "same", lead=.9)(T)
    plate(img, 1360, 300, [SM("THE MEASURE NEEDS", CREAM, 6, 34), SM("THE SAME NUMBER", AMB, 6, 40), SM("ON BOTH SIDES", CREAM, 6, 34)], k)
    sheet_at(img, table_a(), 1140, 620, .55, k); sheet_at(img, table_b(), 1360, 860, .55, k); big(img, 1420, 610, "≠", 130, REDC, P("b5", "same", lead=.2)(T), "sans-bold")


KEPT = (3, 9, 15, 20); REST = tuple(c for c in range(B_COLS) if c not in KEPT)


def s_patterns(img, t, T, D):
    img.paste(ground("stress")); chip(img, "EASY ANSWER 3", REDC, pop(t, .05, .3)); k1, k2 = P("b6", "strongest", lead=.5)(T), P("b6", "drop", lead=.3, d=.8)(T)
    place(img, scaled(table_b(head="MARKET B"), 1.45), 960, 540, 0)
    if k1 > .01: place(img, scaled(table_b(head="MARKET B", hot=KEPT), 1.45), 960, 540, 0, 1, 0, k1)
    if k2 > .01: place(img, scaled(table_b(head="MARKET B", hot=KEPT, faded=REST), 1.45), 960, 540, 0, 1, 0, k2)
    plate(img, 960, 210, [SM("KEEP THE STRONGEST PATTERNS", GOLD, 6, 40)], k1); plate(img, 960, 880, [SM("DROP THE REST", GREY, 6, 40)], k2)


@static
def loss_table():
    im = tabletop().copy(); place(im, scaled(ledger(4, hot=(0, 1, 2, 3), seed=7, head="KEPT"), 1.5), 430, 560, -4); R = random.Random(8)
    for i in range(9): place(im, scaled(ledger(1 + i % 3, faded=(0, 1, 2), seed=20 + i), 1.3), 1180 + R.uniform(-230, 250), 560 + R.uniform(-160, 170), R.uniform(-60, 60))
    return im


def s_loss(img, t, T, D):
    img.paste(loss_table()); stamp(img, 1230, 540, "INFORMATION LOST", T, at("b7", "loses"), 76, RED, -8)
    plate(img, 960, 1000, [IT("the paper’s argument · sections 3.2 and 7.1", 30, CREAM)], pop(t, .4, .6), pad=14)


# ------------------------------------------------------------------ III. The first idea: overlap
def walk_in(t, x0, x1, dur=1.7):
    k = clamp(t / dur); return lerp(x0, x1, ease(k) * .25 + k * .75), k < .98


def s_bea(img, t, T, D):
    img.paste(stage(color="#bfeee6")); x, w = walk_in(t, 420, 900); bea(img, x, 880, 430, T, 1, walk=w)
    plate(img, 1400, 500, [SM("BEA", TEAL, 12, 76), IT("measures overlap", 44, CREAM)], pop(t, .25, .5))


BL, BR_ = (500, 520), (1420, 520)


def s_darts(img, t, T, D):
    img.paste(ground("teal")); db = dartboard(250); put(img, db, *BL); put(img, db, *BR_)
    marks(img, BEGINNER, BL[0], BL[1], 250, BLUE, clamp((T - at("c3", "beginner's", lead=.9)) / 1.6)); marks(img, EXPERT, BR_[0], BR_[1], 250, CORAL, clamp((T - at("c3", "expert's", lead=.5)) / 1.4))
    plate(img, BL[0], 870, [SM("A BEGINNER", BLUE, 8, 40)], pop(t, .15, .4)); plate(img, BR_[0], 870, [SM("AN EXPERT", CORAL, 8, 40)], P("c3", "expert's", lead=.6)(T))
    source(img, "the paper’s game of darts · section 4.1", pop(t, 1.0, .6))


def s_overlay(img, t, T, D):
    img.paste(ground("teal")); cx, cy, r = 660, 540, 330; put(img, dartboard(330), cx, cy); k = pop(t, .2, .8)
    ring(img, cx, cy, r * .74, BLUE, k, 6, tuple(rgb(BLUE)) + (70,)); ex, ey = cx + .05 * r, cy - .04 * r; ko = P("c5", "overlap", lead=.5)(T)
    ring(img, ex, ey, r * .2, CORAL, k, 6, tuple(rgb(mix(CORAL, SHARED, ko))) + (int(90 + 130 * ko),))
    marks(img, BEGINNER, cx, cy, r, BLUE, 1, 12); marks(img, EXPERT, cx, cy, r, CORAL, k, 12)
    bea(img, 1440, 960, 400, T, -1); plate(img, 1420, 260, [SM("ONE OVER THE OTHER", CREAM, 6, 36), SM("HOW MUCH DO THEY OVERLAP?", TEAL, 5, 38)], pop(t, .3, .5))


BB = (300, 250, 1620, 720)


def meter(img, v, k=1.0, x0=420, x1=1500, y=860):
    """The distance as a bar: v from 0 up; past 1 it runs off as an arrow (no limit)."""
    if k <= .01: return
    with Pen((x0 - 20, y - 40, x1 + 80, y + 40)).on(img) as p:
        p.rbox((x0, y - 18, x1, y + 18), 18, (30, 34, 40), 3)
        xe = x0 + (x1 - x0) * clamp(v)
        if v > .01: p.rbox((x0, y - 18, max(x0 + 36, xe), y + 18), 18, AMB, 3)
        if v >= 1: p.poly([(x1 + 10, y - 30), (x1 + 62, y), (x1 + 10, y + 30)], AMB, 3)
    text(img, x0 - 30, y, "DISTANCE", 34, "sans-bold", CREAM, "rm", 4, alpha=clamp(k))


def s_total(img, t, T, D):
    img.paste(ground("teal")); d = 1.7 * (1 - ease(clamp((T - S("c6") + .3) / max(.5, at("c6", "total") - S("c6") + .5))))
    bells(img, BB, -d, 1, d, 1, top=1.05); meter(img, d * d / 2 / 6, pop(t, .1, .4))
    plate(img, 960, 150, [SM("THE OVERLAP: TOTAL", SHARED, 8, 44)], P("c6", "total", lead=.1)(T)); big(img, 1640, 860, "0", 110, AMB, P("c6", "zero")(T))


def s_apart(img, t, T, D):
    img.paste(ground("teal")); d = 3.3 * ease(clamp(t / (D - .6)) ** 1.3); bells(img, BB, -d, 1, d, 1, top=1.05); meter(img, d * d / 2 / 4.2)
    plate(img, 960, 150, [SM("THE OVERLAP SHRINKS · THE DISTANCE GROWS", CREAM, 5, 40)], pop(t, .15, .5))
    plate(img, 1560, 950, [SM("NO LIMIT", AMB, 8, 40)], P("c7", "limit", lead=.5)(T), bg=None)


def s_name(img, t, T, D):
    img.paste(ground("teal")); bea(img, 330, 960, 440, T, 1)
    plate(img, 1150, 380, [SM("THE", CREAM, 10, 34), ("BHATTACHARYYA", 104, "old", TEAL), ("DISTANCE", 104, "old", TEAL)], pop(t, .1, .45), bg=None)
    plate(img, 1150, 650, [IT("a measure of how much two clouds of data overlap", 40, CREAM)], pop(t, .7, .5), bg=None)
    plate(img, 1150, 780, [SM("PROPOSED IN THE 1940s", AMB, 8, 40)], P("c8", "nineteen")(T))
    source(img, "cited in the paper as Bhattacharyya (1943; 1946) · section 3.1", pop(t, 1.2, .6))


def s_whole(img, t, T, D):
    img.paste(ground("teal")); dots(img, WIDE, 520, 520, CORAL, 8, 1, 150, T); dots(img, TIGHT, 520, 520, BLUE, 8, 1, 100, T); cross(img, 520, 520, CREAM, 26, 1)
    plate(img, 520, 930, [SM("THE SAME CENTRE", CREAM, 6, 34)], pop(t, .15, .4)); bells(img, (1010, 300, 1760, 700), 0, .55, 0, 2.2, span=6.5, k=pop(t, .1, .7))
    k = P("c9", "whole", lead=.3)(T); plate(img, 1385, 800, [SM("ONLY PART OVERLAPS", SHARED, 6, 34), SM("SO THE DISTANCE IS NOT ZERO", AMB, 5, 34)], k)
    plate(img, 1385, 180, [SM("WHOLE CLOUDS, NOT JUST CENTRES", TEAL, 5, 36)], P("c9", "not", lead=.2)(T))


# ------------------------------------------------------------------ IV. The second idea: a faithful shadow
def s_jules(img, t, T, D):
    img.paste(stage(color="#ffe2a8")); x, w = walk_in(t, 1520, 1040); jules(img, x, 880, 430, T, -1, walk=w)
    plate(img, 540, 500, [SM("JULES", AMB, 12, 76), IT("casts shadows", 44, CREAM)], pop(t, .25, .5))


CAN = (960, 822)


def can_scene(img, T, jx, lit=1.0, depth=1.9, labels=None):
    img.paste(lamp_room()); u = 4.3; lx, ly = jx + 27 * u, 1000 - 68 * u + 62 * 1.13
    if lit > 0: beam(img, (lx, ly), (1800, 130), (1800, 800), "#fff0c8", .2 * lit); sh = can_shadow(img, lx, ly, CAN[0], CAN[1], 1.3, depth, lit)
    else: sh = None
    can(img, CAN[0], CAN[1], 1.3); jules(img, jx, 1000, 430, T, 1, walk=labels == "walk", lit=lit)
    return sh


def s_can(img, t, T, D):
    x = lerp(60, 330, ease(clamp(t / 1.2))); can_scene(img, T, x, clamp(t / .8 + .3), labels="walk" if t < 1.2 else None)
    plate(img, 1180, 960, [SM("A CAN · A LAMP · A WALL", CREAM, 6, 36)], pop(t, .3, .5))


def s_flat(img, t, T, D):
    sh = can_scene(img, T, 330)
    lab(img, (CAN[0] + 50, CAN[1] - 200), (1010, 210), [SM("THE CAN: SOLID", CREAM, 6, 34)], pop(t, .15, .4))
    if sh: lab(img, (sh[0] + sh[2] * .3, sh[1] - sh[3] * .2), (1500, 210), [SM("ITS SHADOW: FLAT", AMB, 6, 34)], P("d3", "flat", lead=.5)(T), AMB)
    plate(img, 1240, 960, [SM("A DIMENSION GONE · STILL CLEARLY A CAN", CREAM, 5, 34)], P("d3", "tells", lead=.6)(T))


def s_move(img, t, T, D):
    ph = math.sin(clamp(t / D) * math.pi * 2.0); x = 330 + 190 * ph; can_scene(img, T, x, 1, 1.9 - .35 * ph, labels="walk")
    plate(img, 1180, 960, [SM("THE SHADOW CHANGES · THE CAN DOES NOT", CREAM, 5, 36)], pop(t, .2, .5))


def s_1984(img, t, T, D):
    img.paste(ground("amber")); stat(img, T, at("d5", "nineteen"), "1984", ["JOHNSON AND LINDENSTRAUSS", "a lemma about squeezing dimensions"], "cited in the paper as Johnson & Lindenstrauss (1984) · section 3.2", AMB, y=420, size=300)


def s_points(img, t, T, D):
    img.paste(ground("amber")); space(img, T, 960, 540, 430, k=clamp(t / 1.2 + .3))
    plate(img, 420, 170, [SM("ANY SET OF POINTS", CREAM, 6, 40)], pop(t, .15, .4)); plate(img, 1420, 940, [SM("ANY NUMBER OF DIMENSIONS", AMB, 6, 40)], P("d6", "many")(T))


SCB = (1090, 230, 1690, 830)


def s_squeeze(img, t, T, D):
    img.paste(ground("amber")); space(img, T, 540, 360, 250, floor=830, drop=clamp((T - at("d7", "squeezed", lead=.5)) / 1.6))
    plate(img, 520, 965, [SM("SQUEEZED INTO FEWER DIMENSIONS", AMB, 4, 28)], P("d7", "squeezed", lead=.3)(T), pad=16)
    kk = clamp((T - at("d7", "distance", lead=.8)) / 2.2); k0 = pop(t, .2, .5); scatter(img, SCB, kk if k0 >= 1 else 0)
    text(img, (SCB[0] + SCB[2]) / 2, SCB[3] + 40, "DISTANCE BEFORE  →", 28, "sans-bold", GREY, "mm", 4, alpha=k0); text(img, SCB[0], SCB[1] - 36, "↑  DISTANCE AFTER", 28, "sans-bold", GREY, "lm", 4, alpha=k0)
    plate(img, 1390, 940, [SM("EVERY PAIR: BARELY CHANGED", CREAM, 5, 34)], P("d7", "barely", lead=.4)(T), pad=16)
    source(img, "each dot is one pair of points · a random projection computed for this film", pop(t, 1.5, .6), y=1046, x=1390)


FAN = [[(j * 7 + i * 5 + (i * i) % 3) % B_COLS for i in range(5)] for j in range(A_COLS)]


def s_blend(img, t, T, D):
    img.paste(ground("amber")); sb = scaled(ledger(B_COLS, rows=5, hues=True, seed=5), 1.3); place(img, sb, 960, 240, 0); kb = clamp((T - at("d8", "blend", lead=.6)) / 1.8)
    sa = scaled(ledger(A_COLS, rows=5, blend=7, seed=6), 1.3); cw = 34 * 1.3; xb = 960 - sb.width / 2 + 12 * 1.3; xa = 960 - sa.width / 2 + 12 * 1.3
    if kb > 0:
        with Pen((300, 340, 1620, 730)).on(img) as p:
            for j in range(A_COLS):
                kj = clamp(kb * A_COLS - j * .8)
                for c in FAN[j]:
                    if kj > 0: a = (xb + (c + .5) * cw, 350); b = (xa + (j + .5) * cw, 716); p.line([a, along(a, b, ease(kj))], mix(mix(TEAL, CORAL, (c * 7 % B_COLS) / (B_COLS - 1)), GOLD, .5 * abs(math.sin(c * 1.9))), 3)
        place(img, sa, 960, 840, 0, 1, 10, clamp(kb * 2))
    plate(img, 380, 540, [SM("MANY COLUMNS", CREAM, 6, 34)], pop(t, .15, .4)); plate(img, 380, 840, [SM("A FEW BLENDS", AMB, 6, 34)], pop(kb, .5, .3))
    kr = P("d8", "random", lead=.5)(T)
    if kr > .01: die(img, 1560, 600 - 30 * math.sin(kr * math.pi), 1.3 * kr, 20 + 340 * ease(kr), 5); plate(img, 1560, 740, [SM("AT RANDOM", AMB, 8, 36)], kr)


def s_asks(img, t, T, D):
    img.paste(stage(cx=560, color="#ffe2a8")); jules(img, 560, 880, 440, T, 1)
    k1, k2 = P("d9", "nothing", lead=.6)(T), P("d9", "lost", lead=1.0)(T)
    plate(img, 1330, 380, [SM("ASKS NOTHING", GREEN, 6, 44), SM("OF THE DATA", CREAM, 6, 36)], k1); tick(img, 1010, 380, GREEN, k1, 1.3)
    plate(img, 1330, 680, [SM("A LITTLE IS ALWAYS LOST", AMB, 5, 40), IT("the paper: “there is definitely some loss”", 32, CREAM)], k2)


def s_dartline(img, t, T, D):
    img.paste(ground("amber")); cx, cy, r, ly = 600, 420, 300, 960; put(img, dartboard(300), cx, cy); k = clamp((T - at("d10", "line", lead=1.0)) / 1.6)
    with Pen((cx - r - 30, ly - 30, cx + r + 30, ly + 30)).on(img) as p: p.line([(cx - r - 20, ly), (cx + r + 20, ly)], CREAM, 5)
    for pts, c in ((BEGINNER, BLUE), (EXPERT, CORAL)):
        marks(img, pts, cx, cy, r, c, 1, 11)
        if k > 0:
            with Pen((cx - r - 20, cy - r, cx + r + 20, ly + 30)).on(img) as p:
                for i, (x, y) in enumerate(pts):
                    kk = ease(clamp(k * 1.5 - rnd(i, c) * .5)); X = cx + x * r; Y = lerp(cy + y * r, ly, kk)
                    if kk > 0: p.line([(X, cy + y * r), (X, Y)], tuple(rgb(c)) + (90,), 2); p.ell((X - 9, Y - 9, X + 9, Y + 9), c, 3)
    plate(img, 1400, 330, [SM("THE WHOLE BOARD", CREAM, 6, 36), SM("SQUASHED ONTO A LINE", AMB, 6, 36)], pop(t, .2, .5))
    plate(img, 1400, 640, [SM("THE EXPERT STILL STANDS OUT", CORAL, 5, 36)], P("d10", "expert", lead=.6)(T))
    source(img, "the paper’s own example · section 4.1 · a picture, not a calculation", pop(t, 1.2, .6), x=1400, y=940)


# ------------------------------------------------------------------ V. The marriage
def s_together(img, t, T, D):
    img.paste(stage(color="#ffe9c0")); xb, wb = walk_in(t, 300, 780, 2.2); xj, wj = walk_in(t, 1620, 1140, 2.2); glow(img, 960, 600, 420, "#ffd9a0", .35 * ease(t / 2.4))
    bea(img, xb, 880, 420, T, 1, walk=wb); jules(img, xj, 880, 420, T, -1, walk=wj)
    plate(img, 960, 300, [SM("THE PAPER’S OWN STEP", GREY, 8, 30), SM("BRING THE TWO TOGETHER", CREAM, 8, 44)], pop(t, .2, .5))


def cast_down(img, T, k1, k2, k3, labels=True):
    """The big table in front of the lamp; its shadow, cast down to the width of the small one (k1); the small one beside it (k2); the same width (k3)."""
    sb = table_b(head="MARKET B"); sa = table_a(head="MARKET A"); sh = ledger(A_COLS, blend=7, seed=6, head="SHADOW OF B"); xs = 1500
    if k1 > 0: beam(img, (150, 470), (xs - sa.width / 2 - 6, 300), (xs - sa.width / 2 - 6, 640), "#fff0c8", .28 * k1)
    lantern(img, 150, 400, 1.3, 1, T); sheet_at(img, sb, 660, 470, 1.0, 1); sheet_at(img, sh, xs, 430, 1.0, k1); sheet_at(img, sa, xs, 820, 1.0, k2)
    if k3 > .01:
        with Pen((xs - 240, 560, xs + 240, 700)).on(img) as p:
            for sg in (-1, 1): x = xs + sg * (sa.width / 2 - 4); p.line([(x, 590), (x, 590 + 90 * ease(k3))], OUT, 8); p.line([(x, 590), (x, 590 + 90 * ease(k3))], GREEN, 4)
    if labels: plate(img, 660, 720, [SM("THE BIGGER MARKET", CORAL, 6, 34), IT("far more columns", 32, CREAM)], 1, pad=16)


def s_cast_down(img, t, T, D):
    img.paste(ground("amber")); k3 = P("e2", "size", lead=.4)(T); cast_down(img, T, P("e2", "shadow", lead=.6, d=.8)(T), pop(t, .2, .5), k3)
    plate(img, 1190, 625, [SM("THE SAME", GREEN, 5, 28), SM("WIDTH", GREEN, 5, 28)], k3, pad=12)


def s_measure(img, t, T, D):
    img.paste(ground("teal")); sheet_at(img, table_a(head="MARKET A"), 400, 330, 1.0, 1); sheet_at(img, ledger(A_COLS, blend=7, seed=6, head="SHADOW OF B"), 400, 790, 1.0, 1)
    k = P("e4", "same", lead=.5)(T); plate(img, 400, 560, [SM("THE SAME NUMBER OF DIMENSIONS", GREEN, 4, 30)], k, pad=14)
    ko = P("e4", "overlap", lead=1.0, d=.9)(T); bells(img, (930, 300, 1770, 720), -1.15, 1, 1.15, 1.2, BLUE, CORAL, ko, span=6)
    if ko > .01: lens(img, 1350, 210, 1.1, 1, ko, False)
    plate(img, 1350, 850, [SM("NOW THE OVERLAP CAN BE MEASURED", TEAL, 4, 32)], ko, pad=16)


def s_matrimony(img, t, T, D):
    img.paste(stage(color="#ffe9c0")); glow(img, 960, 620, 460, "#ffd9a0", .4); jules(img, 760, 880, 420, T, 1); bea(img, 1160, 880, 420, T, -1)
    plate(img, 480, 330, [BG("1", AMB, 90), SM("SHADOW", AMB, 8, 36)], P("e5", "shadow", lead=.3)(T)); plate(img, 1440, 330, [BG("2", TEAL, 90), SM("OVERLAP", TEAL, 8, 36)], P("e5", "overlap", lead=.3)(T))
    plate(img, 960, 990, [("“perfectly harmonious matrimony”", 46, "serif-italic", CREAM), IT("the paper’s conclusion · section 9", 28, GREY)], P("e5", "perfectly", lead=.5)(T), pad=16)


def s_number(img, t, T, D):
    img.paste(ground("ink")); a, b = at("e6", "small"), at("e6", "large"); v = .5 + .04 * math.sin(T * 3)
    if T > a: v = lerp(v, .12, ease((T - a) / .7))
    if T > b: v = lerp(.12, .9, ease((T - b) / .8))
    dial(img, 960, 700, 340, v); plate(img, 960, 160, [SM("OUT COMES ONE NUMBER", CREAM, 8, 44)], pop(t, .15, .4))
    ka, kb = pop(T, a, .4), pop(T, b, .4)
    if ka > .01: ring(img, 300, 560, 60, BLUE, ka, 5, tuple(rgb(BLUE)) + (110,)); ring(img, 350, 560, 60, CORAL, ka, 5, tuple(rgb(CORAL)) + (110,))
    if kb > .01: ring(img, 1500, 560, 60, BLUE, kb, 5, tuple(rgb(BLUE)) + (110,)); ring(img, 1720, 560, 60, CORAL, kb, 5, tuple(rgb(CORAL)) + (110,))
    plate(img, 325, 720, [SM("SMALL", TEAL, 8, 40), IT("the two are alike", 32, CREAM)], ka); plate(img, 1610, 720, [SM("LARGE", CORAL, 8, 40), IT("the two differ", 32, CREAM)], kb)


def s_cora(img, t, T, D):
    img.paste(stage(color="#ffe9c0")); bea(img, 640, 880, 420, T, 1); jules(img, 900, 880, 420, T, 1); t0 = at("e7", "meet", lead=.6); x, w = walk_in(T - t0, 2040, 1300, 1.8)
    cora(img, x, 880, 340, T, -1, walk=w)
    plate(img, 760, 290, [SM("…AND MUCH MORE", CREAM, 8, 44)], pop(t, .15, .5)); plate(img, 1500, 440, [SM("CORA", VIO, 12, 70), IT("watches how things move", 40, CREAM)], P("e7", "cora", lead=.2)(T))


def rail(img, x0, x1, y):
    with Pen((x0 - 10, y - 14, x1 + 10, y + 14)).on(img) as p: p.limb([(x0, y), (x1, y)], "#6b4524", 14, 3)


def pair(img, T, xa, xb, y, L, opposite=True, s=1.8, amp=27):
    a = swing(T, 2.6, amp); rail(img, xa - 90, xb + 90, y)
    return big_pendulum(img, xa, y, L, a, VIO, s), big_pendulum(img, xb, y, L, -a if opposite else a, GOLD, s)


def s_pend(img, t, T, D):
    img.paste(ground("violet")); pair(img, T, 660, 1260, 170, 520)
    plate(img, 960, 960, [SM("TWO PENDULUMS · IN PERFECT OPPOSITION", CREAM, 5, 38)], pop(t, .2, .5))


def s_same_places(img, t, T, D):
    img.paste(ground("violet")); pair(img, T, 560, 1360, 110, 380, s=1.5); k = clamp(t / 3.2 + .12)
    visited(img, 560, 800, 420, 190, VIO, k); visited(img, 1360, 800, 420, 190, GOLD, k)
    plate(img, 960, 600, [SM("WHERE EACH", GREY, 6, 28), SM("HAS BEEN", GREY, 6, 28)], pop(t, .2, .4), bg=None)
    ko = P("e9", "overlap", lead=.4)(T)
    if ko > .01: lens(img, 960, 760, .9, .0 + (1 - ko) * 1.2, ko, False)
    plate(img, 960, 960, [SM("THE SAME PATTERN · OVERLAP TOTAL · DISTANCE 0", TEAL, 4, 36)], ko)


def dir_arrow(img, x, y, d, color):
    if abs(d) < .12: return
    s = 1 if d > 0 else -1; arrow(img, (x - s * 50, y), (x + s * 50, y), color, 1, 8, 24)


def s_leftright(img, t, T, D):
    img.paste(ground("violet")); (ax, ay), (bx, by) = pair(img, T, 660, 1260, 170, 520); v = math.cos(2 * math.pi * T / 2.6)
    dir_arrow(img, ax, ay + 90, v, VIO); dir_arrow(img, bx, by + 90, -v, GOLD)
    plate(img, 960, 960, [SM("ONE GOES LEFT · THE OTHER GOES RIGHT", CREAM, 5, 38)], pop(t, .2, .5))


def s_cov(img, t, T, D):
    img.paste(ground("violet")); pair(img, T, 330, 630, 350, 320, False, 1.4, 24); pair(img, T, 1290, 1590, 350, 320, True, 1.4, 24)
    plate(img, 960, 130, [SM("COVARIANCE", VIO, 14, 60)], pop(t, .1, .4)); plate(img, 960, 250, [IT("do two things move together, or apart?", 38, CREAM)], pop(t, .5, .5), bg=None)
    plate(img, 480, 880, [SM("TOGETHER", GREEN, 8, 42), IT("positive", 34, CREAM)], P("e11", "together", lead=.4)(T)); plate(img, 1440, 880, [SM("APART", CORAL, 8, 42), IT("negative", 34, CREAM)], P("e11", "apart", lead=.4)(T))


def trio(img, T, xs=(620, 960, 1280), y=880, h=400):
    bea(img, xs[0], y, h, T, 1); jules(img, xs[1], y, h, T, 1); cora(img, xs[2], y, h * .8, T, -1)


def s_formula(img, t, T, D):
    img.paste(stage(color="#ffe9c0")); glow(img, 960, 620, 460, "#ffd9a0", .35); trio(img, T)
    plate(img, 960, 290, [SM("DISTANCE AND COVARIANCE", CREAM, 8, 42), SM("EACH COMPLETES THE OTHER", VIO, 8, 36)], P("e12", "completes", lead=1.6)(T))
    plate(img, 960, 1000, [IT("the paper: “not a substitute for covariance but rather a very useful complement” · section 5.5, Proposition 6", 28, CREAM)], pop(t, .3, .6), pad=14)


# ------------------------------------------------------------------ VI. The test: six markets
def s_six(img, t, T, D):
    img.paste(ground("cold")); lantern(img, 330, 330, 1.5, 1, T); lens(img, 560, 560, 1.4, 1, 1); big(img, 440, 520, "+", 80, GREY)
    plate(img, 450, 800, [SM("THE METHOD", CREAM, 8, 38), SM("ON REAL DATA", AMB, 8, 38)], pop(t, .1, .4))
    stat(img, T, at("f1", "six"), "6", ["STOCK MARKETS", "compared in the paper"], "Kashyap · sections 7.1 to 7.5", SKY, x=1300, y=430, size=340, w=900)


PINS = [("AUS", "australia", (-250, -70)), ("HKG", "hong", (210, -60)), ("IND", "india", (-120, 110)), ("SGP", "singapore", (150, 100)), ("GBR", "united", (300, 30))]


def s_map(img, t, T, D):
    img.paste(world())
    for code, w, (dx, dy) in PINS:
        lon, lat, name = MARKETS[code]; x, y = LL(lon, lat); k = P("f2", w, lead=.35)(T); pin(img, x, y, k)
        plate(img, x + dx, y + dy, [SM(code, AMB, 8, 40), SM(name, CREAM, 4, 24)], pop(k, .6, .4), pad=14)
    plate(img, 620, 1000, [IT("five of the six markets, as the paper’s text names them", 32, CREAM)], pop(t, .3, .6), pad=14)


@static
def calendar(n=5, label="2014"):
    w, h = 940, 250; p = Pen((0, 0, w, h)); p.rect((3, 3, w - 3, h - 3), "#efe6cf", 3); p.text(40, 50, label, 52, "serif-bold", INKC, "lm")
    for i, m in enumerate("JFMAMJJASOND"):
        x = 30 + i * 74; on = i < n; p.rect((x, 100, x + 66, 210), GOLD if on else (222, 212, 190), 3); p.text(x + 33, 155, m, 44, "sans-bold", INKC if on else (150, 140, 120))
    return p.image()


@static
def file_base():
    im = tabletop().copy(); place(im, folder("SIX MARKETS", 560, 720), 380, 560, -7)
    return im


def s_file(img, t, T, D):
    img.paste(file_base()); k1 = P("f3", "closing", lead=.5)(T); k2 = P("f3", "january", lead=.5)(T)
    pinned(img, note("WHAT IS COMPARED", ["Daily closing prices"], 560, size=50, pinned=False, foot="most securities in each market"), 1240, 300, 3, max(k1, pop(t, .2, .4) * .0))
    if k2 > .01: place(img, calendar(), 1250, 660, -3, 1, 10, k2)
    plate(img, 1250, 880, [SM("1 JANUARY TO 28 MAY 2014", CREAM, 5, 38)], pop(k2, .6, .4)); plate(img, 960, 1010, [IT("Kashyap · section 7.1", 30, CREAM)], pop(t, .3, .6), pad=14)


def s_566(img, t, T, D):
    img.paste(ground("cold")); sheet_at(img, table_a(head="MARKET A"), 400, 500, 1.5, 1, -3); plate(img, 400, 840, [SM("MIRA’S SMALLER TABLE", BLUE, 6, 34)], pop(t, .1, .4))
    stat(img, T, at("f4", "five"), "566", ["SECURITIES IN SINGAPORE", "the fewest of the six markets"], "Kashyap · section 7.1", SKY, x=1290, y=430, size=300, w=900)


def s_years(img, t, T, D):
    img.paste(ground("cold")); x0, x1 = 520, 1640; k1 = P("f5", "two", lead=.8, d=1.0)(T); k2 = P("f5", "five", lead=.8, d=.8)(T); m = (x1 - x0) / 26.0
    plate(img, 960, 150, [SM("HOW MUCH PRICE HISTORY?", CREAM, 8, 44)], pop(t, .1, .4))
    with Pen((x0 - 20, 280, x1 + 90, 800)).on(img) as p:
        for i in range(27): p.line([(x0 + i * m, 300), (x0 + i * m, 760)], (60, 66, 80) if i % 12 else (120, 126, 140), 2 if i % 12 else 4)
        if k1 > 0: xe = x0 + 26 * m * ease(k1); p.rect((x0, 360, xe, 460), GOLD, 4); k1 >= 1 and p.poly([(x1 + 12, 350), (x1 + 76, 410), (x1 + 12, 470)], GOLD, 4)
        if k2 > 0: p.rect((x0, 580, x0 + 5 * m * ease(k2), 680), SKY, 4)
    text(img, x0 - 30, 410, "NEEDED", 34, "sans-bold", CREAM, "rm", 4, alpha=pop(t, .2, .4)); text(img, x0 - 30, 630, "IN THE PAPER", 34, "sans-bold", CREAM, "rm", 4, alpha=pop(t, .2, .4))
    text(img, x0 + 30, 410, "MORE THAN 2 YEARS", 44, "sans-bold", INKC, "lm", 3, alpha=clamp(k1 * 2 - 1)); text(img, x0 + 5 * m + 30, 630, "ABOUT 5 MONTHS", 44, "sans-bold", CREAM, "lm", 3, alpha=clamp(k2 * 2 - 1))
    text(img, x0 + 12 * m, 790, "1 YEAR", 26, "sans-bold", GREY, "mm", 3, alpha=k1); text(img, x0 + 24 * m, 790, "2 YEARS", 26, "sans-bold", GREY, "mm", 3, alpha=k1)
    source(img, "Kashyap · section 7.1 · prices from 1 January to 28 May 2014", pop(t, 1.0, .6), y=940)


SAMPLE = (1, 4, 6, 10, 13, 17, 19, 22)


def s_trim(img, t, T, D):
    img.paste(ground("cold")); plate(img, 960, 140, [SM("FIRST, A SHORTCUT: TRIM EACH MARKET", CREAM, 6, 42)], pop(t, .1, .4))
    k1, k2 = P("f6", "pattern-keeping", lead=.9)(T), P("f6", "random", lead=.6)(T)
    sheet_at(img, table_b(), 500, 480, .95, 1); sheet_at(img, table_b(), 1420, 480, .95, 1)
    sheet_at(img, table_b(hot=KEPT, faded=REST), 500, 480, .95, k1); plate(img, 500, 800, [SM("THE PATTERN-KEEPING TOOL", GOLD, 4, 32), IT("principal component analysis", 30, CREAM)], k1)
    sheet_at(img, ledger(B_COLS, color=CORAL, seed=5, hot=SAMPLE, hot_color=SKY, faded=tuple(c for c in range(B_COLS) if c not in SAMPLE)), 1420, 480, .95, k2)
    plate(img, 1420, 800, [SM("A RANDOM SAMPLE", SKY, 4, 32), SM("OF COMPANIES", SKY, 4, 32)], k2)
    if k2 > .01: die(img, 960, 480, 1.1 * k2, 25, 3)
    big(img, 960, 800, "or", 60, GREY, k2, "serif-italic")


def wobble(img, t, T, six):
    img.paste(ground("stress")); plate(img, 960, 110, [SM("WITH THE PATTERN TOOL, THE ANSWER WOBBLED", CREAM, 5, 40)], 1 if six else pop(t, .1, .4))
    grid6(img, 520, 570, 82, "2 DIGITS OF DETAIL", "the closest pair", ("AUS", "SGP"), 1 if six else pop(t, .15, .4), P("f8", "australia", 0, lead=.4)(T))
    grid6(img, 1400, 570, 82, "6 DIGITS OF DETAIL", "the closest pair", ("AUS", "HKG"), 1, P("f8", "australia", 1, lead=.4)(T) if six else 0, dim=1 if six else .3)
    plate(img, 520, 960, [SM("AUSTRALIA – SINGAPORE", GOLD, 4, 32)], P("f8", "australia", 0, lead=.2)(T), pad=14)
    if six: plate(img, 1400, 960, [SM("AUSTRALIA – HONG KONG", GOLD, 4, 32)], P("f8", "australia", 1, lead=.2)(T), pad=14)
    source(img, "closing prices, full sample · section 7.1 · the grids show which pair, not the paper’s values", 1, y=1040)


def s_wobble2(img, t, T, D): wobble(img, t, T, False)
def s_wobble6(img, t, T, D): wobble(img, t, T, True)


def steady(img, t, T, hi):
    img.paste(ground("amber")); lantern(img, 150, 40, 1.0, 1, T); plate(img, 1000, 120, [SM("WITH THE RANDOM SHADOW: STEADIER", CREAM, 5, 40)], 1 if hi else pop(t, .1, .4))
    for i in range(5):
        k = 1 if hi else pop(t, .15 + i * .35, .4); lit = i in (0, 4)
        hk = (P("f9", "first", lead=.6)(T) if i == 0 else P("f9", "fifth", lead=.6)(T)) if (hi and lit) else 0
        grid6(img, 230 + i * 365, 520, 46, f"RUN {i + 1}", "", ("AUS", "IND"), k, hk, dim=1 if (lit or not hi) else .45, labels=False)
    if hi:
        plate(img, 230, 800, [SM("AUSTRALIA – INDIA", GOLD, 3, 28), SM("CLOSEST", CREAM, 6, 24)], P("f9", "first", lead=.4)(T), pad=14)
        plate(img, 230 + 4 * 365, 800, [SM("AUSTRALIA – INDIA", GOLD, 3, 28), SM("CLOSEST AGAIN", CREAM, 6, 24)], P("f9", "fifth", lead=.4)(T), pad=14)
    plate(img, 960, 800, [IT("each run blends the columns afresh", 32, GREY)], 1 if hi else pop(t, 1.6, .5), bg=None)
    source(img, "closing prices, a random sample of companies · section 7.1 · the grids show which pair, not the paper’s values", 1, y=1010)


def s_steady1(img, t, T, D): steady(img, t, T, False)
def s_steady2(img, t, T, D): steady(img, t, T, True)


def s_spectrum(img, t, T, D):
    img.paste(ground("cold")); arrow(img, (330, 620), (1600, 620), GREY, pop(t, .1, .7), 8, 26)
    text(img, 330, 690, "OVERLAP THE MOST", 30, "sans-bold", GREY, "lm", 4, alpha=pop(t, .3, .4)); text(img, 1600, 690, "FURTHEST APART", 30, "sans-bold", GREY, "rm", 4, alpha=pop(t, .3, .4))
    kp, kv = P("f10", "prices", lead=.5)(T), P("f10", "volumes", lead=.8)(T)
    if kv > .01: ring(img, 440, 420, 80, BLUE, kv, 5, tuple(rgb(BLUE)) + (110,)); ring(img, 500, 420, 80, CORAL, kv, 5, tuple(rgb(CORAL)) + (110,))
    if kp > .01: ring(img, 1300, 420, 80, BLUE, kp, 5, tuple(rgb(BLUE)) + (110,)); ring(img, 1560, 420, 80, CORAL, kp, 5, tuple(rgb(CORAL)) + (110,))
    plate(img, 470, 820, [SM("TRADING VOLUMES", TEAL, 6, 40)], kv); plate(img, 1430, 820, [SM("PRICES", CORAL, 8, 44)], kp)
    plate(img, 960, 150, [SM("ACROSS THE SIX MARKETS", CREAM, 8, 40)], pop(t, .1, .4)); source(img, "Kashyap · section 7.5", pop(t, 1.0, .6), y=980)


# ------------------------------------------------------------------ VII. Where it goes, and where it stops
def s_notonly(img, t, T, D): board(img, T, [1, 1, 1, 1], ["NOT ONLY", "FOR MARKETS"])


def heart(img, x, y, r, c=REDC):
    with Pen((x - r * 1.3, y - r * 1.2, x + r * 1.3, y + r * 1.5)).on(img) as p:
        pts = [(x, y + r * 1.1), (x - r * 1.05, y - .05 * r), (x - r * .95, y - r * .75), (x - r * .45, y - r * .95), (x, y - r * .45), (x + r * .45, y - r * .95), (x + r * .95, y - r * .75), (x + r * 1.05, y - .05 * r)]
        p.blob(pts, c, 4, n=5)


def drop(img, x, y, r, c=SKY):
    with Pen((x - r * 1.2, y - r * 1.8, x + r * 1.2, y + r * 1.3)).on(img) as p: p.blob([(x, y - r * 1.6), (x + r * .8, y), (x + r * .6, y + r * .8), (x, y + r * 1.05), (x - r * .6, y + r * .8), (x - r * .8, y)], c, 4, n=5)


def s_medical(img, t, T, D):
    img.paste(ground("teal")); sheet_at(img, ledger(7, color=TEAL, seed=31, head="REGION A"), 480, 600, 1.25, pop(t, .1, .4)); sheet_at(img, ledger(15, color=VIO, seed=32, head="REGION B"), 1300, 600, 1.25, pop(t, .25, .4))
    k = P("g2", "heart", lead=.5)(T); b = 1 + .12 * abs(math.sin(T * 5)) ** 4
    if k > .01: heart(img, 760, 200, 44 * b * k); drop(img, 1180, 200, 40 * k)
    plate(img, 760, 300, [SM("HEART RATE", REDC, 6, 34)], k, bg=None); plate(img, 1180, 300, [SM("BLOOD SUGAR", SKY, 6, 34)], P("g2", "blood", lead=.4)(T), bg=None)
    plate(img, 960, 900, [SM("A DIFFERENT NUMBER OF PEOPLE IN EACH REGION", CREAM, 4, 34), IT("one column for each person · one row for each day", 30, GREY)], P("g2", "regions", lead=1.2)(T), pad=16)
    source(img, "the paper’s biological example · section 6.2 · a sketch of a use, not a study", pop(t, 1.0, .6), y=1030)


def s_short(img, t, T, D):
    img.paste(ground("cold")); plate(img, 960, 170, [SM("THE LIMITS THE PAPER NAMES", CREAM, 8, 42)], pop(t, .1, .4)); place(img, calendar(), 960, 500, -2, 1.2, 12, clamp(t / .4 + .2))
    plate(img, 960, 800, [SM("ABOUT FIVE MONTHS", GOLD, 8, 44), SM("A SHORT HISTORY", CREAM, 8, 36)], P("g3", "five", lead=.5)(T)); source(img, "Kashyap · sections 7.1 and 8", pop(t, 1.0, .6), y=980)


def s_shift(img, t, T, D):
    img.paste(ground("amber")); plate(img, 960, 140, [SM("EVERY SHADOW: A FRESH RANDOM BLEND", CREAM, 5, 40)], pop(t, .1, .4))
    for i, v in enumerate((.43, .49, .40)):
        k = pop(t, .2 + i * .5, .4); x = 430 + i * 530; dial(img, x, 640, 200, v + .012 * math.sin(T * 4 + i), k); plate(img, x, 740, [SM(f"RUN {i + 1}", AMB, 8, 32)], k); die(img, x, 330, .8 * k, 15 * (i - 1), (3, 5, 6)[i]) if k > .01 else None
    plate(img, 960, 920, [SM("THE DISTANCE SHIFTS A LITTLE EACH TIME", AMB, 5, 36)], P("g5", "shifts", lead=.8)(T))


def s_flip(img, t, T, D):
    img.paste(ground("amber")); plate(img, 960, 120, [SM("NEARLY TIED PAIRS CAN SWAP PLACES", CREAM, 5, 40)], pop(t, .1, .4))
    grid6(img, 540, 540, 70, "RUN 1", "the closest pair", ("AUS", "SGP"), pop(t, .15, .4), pop(t, .5, .4)); grid6(img, 1380, 540, 70, "RUN 5", "the closest pair", ("AUS", "GBR"), pop(t, .3, .4), P("g5", "swap", lead=.9)(T))
    plate(img, 540, 900, [SM("AUSTRALIA – SINGAPORE", GOLD, 4, 30)], pop(t, .6, .4), pad=14); plate(img, 1380, 900, [SM("AUSTRALIA – UNITED KINGDOM", GOLD, 4, 30)], P("g5", "swap", lead=.7)(T), pad=14)
    arrow(img, (880, 540), (1040, 540), CREAM, P("g5", "swap", lead=1.0)(T), 8, 24)
    source(img, "the paper’s example: volatility of trading volume · section 7.5 · which pair, not the paper’s values", 1, y=1010)


def s_period(img, t, T, D):
    img.paste(ground("cold")); plate(img, 960, 150, [SM("THE ANSWER BELONGS TO ITS PERIOD", CREAM, 6, 42)], pop(t, .1, .4))
    place(img, calendar(), 960, 520, 0, 1.0, 12, clamp(t / .4 + .2)); k = P("g6", "another", lead=.4)(T)
    for sg in (-1, 1):
        if k > .01: place(img, calendar(0, "another year"), 960 + sg * 980, 520, 0, 1.0, 12, k * .5); big(img, 960 + sg * 730, 540, "?", 170, AMB, k)
    plate(img, 960, 830, [SM("ANOTHER YEAR COULD TELL A DIFFERENT STORY", AMB, 5, 36)], k); source(img, "Kashyap · section 8: recompute as new data arrives", pop(t, 1.0, .6), y=990)


def s_notadvice(img, t, T, D):
    img.paste(study(blur=9, dim=.6)); calm(img, MIRA, 470, 1100, h=860, T=T, expr="neutral", face=1, light=1)
    for i, (w, s, c, ok) in enumerate((("illustrations", "ILLUSTRATIONS OF A METHOD", GREEN, True), ("ranking", "NOT A RANKING OF MARKETS", CREAM, False), ("financial", "NOT FINANCIAL ADVICE", AMB, False))):
        k = P("g7", w, lead=.5)(T); y = 300 + i * 230; plate(img, 1420, y, [SM(s, c, 4, 34)], k, pad=24); (tick if ok else xmark)(img, 925, y, GREEN if ok else REDC, k, 1.2)


# ------------------------------------------------------------------ the close
def s_still(img, t, T, D): mira_and_tables(img, T, 1, "neutral")


def s_lamp(img, t, T, D):
    img.paste(ground("amber")); cast_down(img, T, pop(t, .1, .7), 1, P("h2", "same", lead=.5)(T)); plate(img, 1190, 625, [SM("THE SAME", GREEN, 5, 28), SM("SIZE", GREEN, 5, 28)], P("h2", "same", lead=.5)(T), pad=14)
    plate(img, 660, 940, [SM("A LAMP", AMB, 10, 50)], pop(t, .15, .4))


def s_lens(img, t, T, D):
    img.paste(ground("teal")); d = 1.9 - .9 * ease(t / D); bells(img, (420, 380, 1500, 800), -d, 1, d, 1.15, span=6.5); lens(img, 960, 210, 1.7, .6 + d * .35, 1, False)
    plate(img, 960, 940, [SM("A LENS", TEAL, 10, 50)], pop(t, .15, .4))


def s_pendulum(img, t, T, D):
    img.paste(ground("violet")); pair(img, T, 640, 1180, 150, 480, int((T - S("h4")) / 2.6) % 2 == 1); plate(img, 960, 940, [SM("A PENDULUM", VIO, 10, 50)], pop(t, .15, .4))
    plate(img, 1560, 420, [IT("together,", 44, CREAM), IT("or apart?", 44, CREAM)], P("h4", "whether", lead=.3)(T), bg=None)


def s_final(img, t, T, D):
    img.paste(study(blur=7, dim=.8)); glow(img, 1240, 520, 560, "#ffcf8a", .3); calm(img, MIRA, 560, 1100, h=880, T=T, expr="smile", face=1, light=1); trio(img, T, (1120, 1400, 1680), 1010, 330)
    end_card(img, "Not a final answer: a better way to ask the question.", t - .3, D, dim=.5)


SRC = ["Source: Ravi Kashyap, “The Perfect Marriage and Much More: Combining Dimension Reduction,",
       "Distance Measures and Covariance”, Physica A: Statistical Mechanics and its Applications, 536 (2019).",
       "",
       "Also named, as the paper cites them: Bhattacharyya (1943; 1946) · Johnson & Lindenstrauss (1984).",
       "The paper’s data: six stock markets, daily prices and trading volumes, 1 January to 28 May 2014.",
       "Its results are illustrations of the method.",
       "",
       "The darts and the soda can are the paper’s own examples. The lamp, the lens and the pendulum are this film’s pictures.",
       "The scatter of distances was computed for this film. The grids show which pair the paper names, not its values."]


def s_sources(img, t, T, D):
    img.paste(backdrop("#1c1a2c", "#050408")); k = ease(t / .6); text(img, 960, 120, "THE PERFECT MARRIAGE", 76, "old", CREAM, alpha=k)
    for i, l in enumerate(SRC): text(img, 960, 240 + i * 50, l, 28, "serif", CREAM, alpha=ease((t - .3) / .6))
    text(img, 960, 770, "This film explains a method. It is not financial advice, and it ranks no market.", 36, "serif-italic", AMB, alpha=ease((t - .6) / .6))
    text(img, 960, 830, "Mira, Bea, Jules and Cora are invented; no real person is drawn. No logo is shown. The narration is a computer voice.", 28, "serif-italic", GREY, alpha=ease((t - .8) / .6))
    text(img, 960, 884, "What was left out, and what could not be read in the paper’s figures, is listed in the story’s research.md.", 28, "serif-italic", GREY, alpha=ease((t - 1.0) / .6))


SHOTS = [
    shot(0, s_desk, cam="in", grade="night", tag="PAST MIDNIGHT"),
    shot(S("o2") - .3, s_tables, cam=cam(1.0, 1.05, -30, 0, 30, 0), grade="warm"),
    shot(S("o4") - .3, s_question, cam="in", grade="night"),
    shot(S("o5") - .3, s_crowds, cam="still", grade="neutral"),
    shot(E("o5") + 1.0, s_title, cam="still", grade="neutral", trans="black", vig=.4),
    shot(S("p1") - .5, s_credit, cam="in", grade="warm", trans="dissolve"),

    shot(C("a1"), card("I", "Two Points, Two Crowds", "star"), cam="still", grade="card", trans="black"),
    shot(N("a1"), s_ruler, cam="in", grade="neutral", trans="black"),
    shot(S("a2") - .3, s_cloud, cam="still", grade="neutral"),
    shot(S("a4") - .3, s_habit, cam=cam(1.02, 1.07), grade="warm"),
    shot(S("a6") - .3, s_compare, cam="in", grade="night"),

    shot(C("b1"), card("II", "Why the Easy Answers Fail", "gear"), cam="still", grade="card", trans="black"),
    shot(N("b1"), s_avg, cam="still", grade="neutral", trans="black"),
    shot(S("b2") - .3, s_same_centre, cam="in", grade="neutral"),
    shot(S("b3") - .3, s_columns, cam="still", grade="neutral"),
    shot(S("b4") - .3, s_mismatch, cam=cam(1.0, 1.05, 0, 0, 40, 20), grade="neutral"),
    shot(S("b5") - .3, s_dimension, cam="still", grade="neutral"),
    shot(S("b6") - .3, s_patterns, cam="in", grade="neutral"),
    shot(S("b7") - .3, s_loss, cam="right", grade="warm"),

    shot(C("c1"), card("III", "The First Idea: Overlap", "sun"), cam="still", grade="card", trans="black"),
    shot(N("c1"), s_bea, cam="in", grade="neutral", trans="black"),
    shot(S("c3") - .3, s_darts, cam="still", grade="neutral"),
    shot(S("c5") - .3, s_overlay, cam="in", grade="neutral"),
    shot(S("c6") - .3, s_total, cam="still", grade="neutral"),
    shot(S("c7") - .3, s_apart, cam=cam(1.0, 1.03), grade="neutral"),
    shot(S("c8") - .3, s_name, cam="in", grade="neutral"),
    shot(S("c9") - .3, s_whole, cam="still", grade="neutral"),

    shot(C("d1"), card("IV", "The Second Idea: A Faithful Shadow", "flame"), cam="still", grade="card", trans="black"),
    shot(N("d1"), s_jules, cam="in", grade="neutral", trans="black"),
    shot(S("d2") - .3, s_can, cam="still", grade="warm"),
    shot(S("d3") - .3, s_flat, cam="in", grade="warm"),
    shot(S("d4") - .3, s_move, cam="still", grade="warm"),
    shot(S("d5") - .3, s_1984, cam="still", grade="neutral"),
    shot(S("d6") - .3, s_points, cam="in", grade="neutral"),
    shot(S("d7") - .3, s_squeeze, cam="still", grade="neutral"),
    shot(S("d8") - .3, s_blend, cam="still", grade="neutral"),
    shot(S("d9") - .3, s_asks, cam="in", grade="neutral"),
    shot(S("d10") - .3, s_dartline, cam="still", grade="neutral"),

    shot(C("e1"), card("V", "The Marriage", "bird"), cam="still", grade="card", trans="black"),
    shot(N("e1"), s_together, cam="in", grade="neutral", trans="black"),
    shot(S("e2") - .3, s_cast_down, cam="still", grade="neutral"),
    shot(S("e4") - .3, s_measure, cam="still", grade="neutral"),
    shot(S("e5") - .3, s_matrimony, cam="in", grade="warm"),
    shot(S("e6") - .3, s_number, cam="still", grade="neutral"),
    shot(S("e7") - .3, s_cora, cam="still", grade="neutral"),
    shot(S("e8") - .3, s_pend, cam="in", grade="neutral"),
    shot(S("e9") - .3, s_same_places, cam="still", grade="neutral"),
    shot(S("e10") - .3, s_leftright, cam=cam(1.04, 1.08), grade="neutral"),
    shot(S("e11") - .3, s_cov, cam="still", grade="neutral"),
    shot(S("e12") - .3, s_formula, cam="in", grade="warm"),

    shot(C("f1"), card("VI", "The Test: Six Markets", "wave"), cam="still", grade="card", trans="black"),
    shot(N("f1"), s_six, cam="still", grade="neutral", trans="black"),
    shot(S("f2") - .3, s_map, cam="still", grade="warm"),
    shot(S("f3") - .3, s_file, cam="left", grade="warm"),
    shot(S("f4") - .3, s_566, cam="still", grade="neutral"),
    shot(S("f5") - .3, s_years, cam="still", grade="neutral"),
    shot(S("f6") - .3, s_trim, cam="still", grade="neutral"),
    shot(S("f8") - .3, s_wobble2, cam="still", grade="neutral"),
    shot(at("f8", "six", lead=.7), s_wobble6, cam=cam(1.0, 1.04, 0, 0, 40, 0), grade="neutral"),
    shot(S("f9") - .3, s_steady1, cam="still", grade="neutral"),
    shot(at("f9", "australia", lead=.6), s_steady2, cam=cam(1.0, 1.04), grade="neutral"),
    shot(S("f10") - .3, s_spectrum, cam="still", grade="neutral"),

    shot(C("g1"), card("VII", "Where It Goes, and Where It Stops", "tower"), cam="still", grade="card", trans="black"),
    shot(N("g1"), s_notonly, cam=cam(1.08, 1.02), grade="warm", trans="black"),
    shot(S("g2") - .3, s_medical, cam="still", grade="neutral"),
    shot(S("g3") - .3, s_short, cam="in", grade="neutral"),
    shot(S("g5") - .3, s_shift, cam="still", grade="neutral"),
    shot(at("g5", "two", lead=.6), s_flip, cam="still", grade="neutral"),
    shot(S("g6") - .3, s_period, cam="in", grade="neutral"),
    shot(S("g7") - .3, s_notadvice, cam="in", grade="night"),

    shot(S("h1") - 1.6, s_still, cam="in", grade="night", trans="black", tag="STILL PAST MIDNIGHT"),
    shot(S("h2") - .3, s_lamp, cam="still", grade="neutral"),
    shot(S("h3") - .3, s_lens, cam="in", grade="neutral"),
    shot(S("h4") - .3, s_pendulum, cam="still", grade="neutral"),
    shot(S("h5") - .3, s_final, cam="in", grade="night"),
    shot(E("h5") + 2.4, s_sources, cam="still", grade="neutral", trans="black", vig=.3),
]

if __name__ == "__main__":
    run_shots(SHOTS, cast=sheet)
