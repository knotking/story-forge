"""The Democratization of Wealth Management: a paper by Ravi Kashyap, explained through an invented small saver, Mira.
One draw function per shot; every start comes from the narration (S, E, Wd in kit.py look a line up by its id in script.json).
Every figure, quotation and claim on screen is from ../research.md: change the two together. The only money figures are the paper's own
example (10,000, 14,000, 4,000, 12,000 dollars, Section 2.2). No logo and no real person is drawn. Nothing here is financial advice."""
import da2
from da2 import *
import sfkit
from sfkit import DUR
from cast import *
from kit import *
from pieces import *

da2.GRAIN = 1.0                                                             # light grain: keeps the MP4 small


def card(numeral, title, emblem):
    def s_card(img, t, T, D): chapter_card(img, t, D, numeral, title, emblem, fade=.4)
    return s_card


def C(i): return S(i) - 3.3                                                 # a chapter card: it ends just before its first line begins
def N(i): return S(i) - .3                                                  # ... and the chapter's first shot fades up here
def at(i, w, nth=0, lead=.25): return Wd(i, w, nth) - lead                  # a little before a word, so the picture is there as it is said
def P(i, w, nth=0, d=.45, lead=.25): return lambda T: pop(T, at(i, w, nth, lead), d)


def lab(img, pt, at_, rows, k, color=CREAM, anchor="mm"):
    """A label with a leader line from the thing (pt) to the plate (at_)."""
    if k <= .01: return
    e = along(pt, at_, ease(k))
    with Pen((min(pt[0], e[0]) - 14, min(pt[1], e[1]) - 14, max(pt[0], e[0]) + 14, max(pt[1], e[1]) + 14)).on(img) as p:
        p.line([pt, e], OUT, 7); p.line([pt, e], color, 3); p.ell((pt[0] - 8, pt[1] - 8, pt[0] + 8, pt[1] + 8), color, 2.5)
    plate(img, at_[0], at_[1], rows, k, pad=18, anchor=anchor)


def stamp(img, x, y, s, T, t0, size=70, color=RED, rot=-10):
    """A rubber stamp that lands at t0 with a small scale-pop."""
    t = T - t0
    if t < 0: return
    sc = 1 + 1.2 * (1 - ease(t / .16)); sp = stamp_mark(s, color, size).rotate(rot, resample=Image.BICUBIC, expand=True)
    if sc > 1.01: sp = sp.resize((int(sp.width * sc), int(sp.height * sc)), Image.BICUBIC)
    put(img, sp, x, y, "mm", alpha=clamp(t / .1))


def head(img, s, k=1.0, y=110, color=CREAM, size=40, track=6):
    """The one heading of a diagram shot, at the top."""
    plate(img, 960, y, [SM(s, color, track, size)], k)


# ------------------------------------------------------------------ the cold open: Mira and the closed door
@static
def flat(blur=0, dim=1.0, dark=.45, window="night"):
    return room(wall="#7a6f92", pattern="dots", floor="#5a4636", rug="#8a4a3a", window=(window, 1420), props=[("bookshelf", 360), ("desk", 800, {"s": 1.25}), ("lamp", 1130), ("picture", 1060, {"y": 320})], dark=dark, blur=blur, dim=dim)


def s_saving(img, t, T, D):
    img.paste(flat()); glow(img, 1130, 520, 420, "#f2b04a", .45)
    L = pot(img, 560, 960, 230, 280, level=.34 + .06 * clamp(t / D)); f = (t * .55) % 1
    if f < .6: coin_at(img, 560, lerp(560, L(.36), ease(f / .6)), 20)
    chibi(img, MIRA, 900, 960, h=440, T=T, face=-1, expr="smile", arms="reach")


def s_finds(img, t, T, D):
    img.paste(flat(blur=10, dim=.55)); glow(img, 1380, 520, 620, "#9fc8ff", .42 + .05 * math.sin(T * 6))
    soft(img, MIRA, 560, 1100, h=900, T=T, face=1, expr="smile", light=1)
    with Pen((1040, 250, 1800, 800)).on(img) as p: p.rbox((1050, 260, 1790, 790), 18, (16, 24, 38), 5); p.rect((1050, 260, 1790, 330), (34, 48, 70), 4); p.ell((1076, 284, 1098, 306), REDC, 2); p.ell((1110, 284, 1132, 306), GOLD, 2)
    text(img, 1420, 410, "A FUND", 54, "old", CREAM, alpha=ease(t / .5)); k = P("o2", "paid")(T)
    plate(img, 1420, 560, [SM("THE MANAGER IS PAID", SKY, 5, 32), SM("FROM THE PROFITS", GOLD, 5, 40)], k, bg=None)
    plate(img, 1420, 710, [IT("he makes for the investors", 44, CREAM)], P("o2", "makes")(T), bg=None)


@static
def desk_form():
    im = tabletop("#5d3d22").copy()
    place(im, letter(["Name:  Mira", "I would like to invest", "my savings in your fund."], title="APPLICATION", signature="Mira", w=660, h=820), 820, 560, -5)
    for i, (x, y) in enumerate(((1420, 300), (1480, 350), (1390, 380))): place(im, coin(44, mark="1"), x, y, 0)
    return im


def s_form(img, t, T, D):
    img.paste(desk_form()); x = 1040 + 60 * math.sin(T * 3.1); y = 800 + 14 * math.sin(T * 6.2)
    with Pen((x - 40, y - 260, x + 300, y + 40)).on(img) as p: p.limb([(x, y), (x + 230, y - 210)], "#2a3a5a", 20, 4); p.poly([(x - 14, y + 16), (x + 6, y - 12), (x + 16, y + 2)], "#d8c8a8", 3)


@static
def desk_reply():
    im = tabletop("#5d3d22").copy()
    place(im, letter(["Name:  Mira", "I would like to invest", "my savings in your fund."], title="APPLICATION", signature="Mira", w=660, h=820), 520, 600, -9)
    place(im, letter(["Dear applicant,", "we regret that this fund", "is not open to small savers.", "With kind regards,"], title="THE FUND", signature="The office", w=700, h=840, seal=False), 1230, 560, 4)
    return im


def s_declined(img, t, T, D):
    img.paste(desk_reply()); stamp(img, 1300, 800, "NOT OPEN", T, at("o4", "not"), 84, RED, -9)


def s_door(img, t, T, D):
    img.paste(stage(cx=960, floor_y=900, spread=520)); door(img, 960, 900, 460, 660, 0, sign="PRIVATE FUND", rope=True)
    chibi(img, MIRA, 960 - 330, 1010, h=400, T=T, face=1, expr="worried", sil="#ffe2a8", rim_from=1)


@static
def title_base():
    im = backdrop("#1c2440", "#05060c", glow_at=(960, 900), glow_c="#c8884a", glow_r=700, glow_k=.8).copy()
    with Pen((300, 446, 1620, 456)).on(im) as p: p.line([(520, 450), (1400, 450)], (120, 104, 84), 2)
    return im


def s_title(img, t, T, D):
    img.paste(title_base()); k = ease(t / .5)
    big(img, 960, 150, "THE DEMOCRATIZATION", 112, CREAM, k); big(img, 960, 275, "OF WEALTH MANAGEMENT", 112, CREAM, ease((t - .25) / .5))
    plate(img, 960, 392, [IT("one paper’s design for a fund with a hedge fund’s fee and a mutual fund’s open door", 44, AMB)], pop(t, .9, .6), bg=None)
    door(img, 960, 1010, 330, 450, .15 + .55 * ease((t - 1.2) / 2.5)); chibi(img, MIRA, 610, 1010, h=330, T=T, face=1, expr="smile")
    with Pen((1180, 700, 1760, 1040)).on(img) as p:
        p.rect((1240, 720, 1700, 1030), "#7a5040", 5); wy = 900 + 5 * math.sin(T * 1.6); p.rect((1243, wy, 1697, 1027), WATER, 0); p.line([(1228, 800), (1712, 800)], OUT, 11); p.line([(1228, 800), (1712, 800)], MARKC, 6); p.rect((1240, 720, 1700, 1030), None, 5)


@static
def credit_paper():
    w, h = 1420, 500; p = Pen((0, 0, w, h)); p.rect((3, 3, w - 3, h - 3), "#efe8d6", 4)
    p.text(w / 2, 62, "A RESEARCH PAPER", 28, "sans-bold", (120, 60, 50), "mm", 10); p.text(w / 2, 150, "Ravi Kashyap", 76, "old", INKC, "mm")
    p.line([(w / 2 - 200, 210), (w / 2 + 200, 210)], (150, 140, 120), 3)
    p.text(w / 2, 268, "The Democratization of Wealth Management:", 46, "serif-bold", INKC, "mm"); p.text(w / 2, 330, "Hedged Mutual Fund Blockchain Protocol", 46, "serif-bold", INKC, "mm")
    p.text(w / 2, 420, "Research in International Business and Finance, July 2024, 102487", 36, "serif-italic", (70, 60, 52), "mm")
    return p.image()


def s_credit(img, t, T, D):
    img.paste(ground("ink")); place(img, credit_paper(), 960, 400 - 12 * (1 - ease(t / .6)), -1.2, shadow=14, alpha=ease(t / .4))
    plate(img, 960, 800, [SM("A PROPOSED DESIGN  ·  NOT A PRODUCT", CREAM, 6, 38)], P("p2", "proposed")(T)); plate(img, 960, 910, [SM("NOT FINANCIAL ADVICE", AMB, 8, 38)], P("p2", "nothing")(T))


# ------------------------------------------------------------------ I. Two kinds of fund
def s_pot(img, t, T, D):
    img.paste(ground("gold")); L = pot(img, 960, 900, 380, 470, level=.3 + .32 * ease(t / D))
    for i, (sp, x) in enumerate(((SAVERS[2], 300), (SAVERS[3], 520), (MIRA, 1400))):
        if i < 2: chibi(img, sp, x, 930, h=330, T=T + i, face=1, expr="smile", arms="reach"); fly(img, (x + 60, 700), (960, 440), (t * .55 + i * .37) % 1.25, arc=170)
    chibi(img, MIRA, 1390, 930, h=330, T=T + 2, face=-1, expr="smile", arms="reach"); fly(img, (1330, 700), (960, 440), (t * .55 + .7) % 1.25, arc=170)
    chibi(img, MANAGER, 1690, 930, h=380, T=T, face=-1, arms="hips")
    head(img, "A FUND: MANY PEOPLE’S MONEY", P("a1", "pot")(T)); plate(img, 1690, 500, [SM("THE MANAGER", AMB, 5, 30), IT("invests it", 32, CREAM)], P("a1", "invested")(T))


def s_mutual(img, t, T, D):
    img.paste(exterior(sky="day", hills=1, trees="round", n_trees=3, horizon=900, clouds=3)); paste(img, facade())
    door(img, 1150, 900, 400, 600, ease((t - .3) / 1.6), sign="MUTUAL FUND"); x = lerp(220, 860, ease(t / D * 1.15))
    chibi(img, MIRA, x, 960, h=400, T=T, face=1, expr="smile", walk=x < 855)
    plate(img, 430, 200, [SM("ONE KIND MIRA CAN USE", CREAM, 5, 34)], P("a2", "one")(T))


def s_daily(img, t, T, D):
    img.paste(ground("calm")); days = ("MON", "TUE", "WED", "THU", "FRI"); head(img, "THE PRICE: WORKED OUT AGAIN, USUALLY EVERY DAY", pop(t, .2))
    for i, d in enumerate(days):
        k = pop(t, .5 + i * .62, .4); x = 340 + i * 310
        if k <= .01: continue
        with Pen((x - 140, 280, x + 140, 720)).on(img) as p:
            p.rbox((x - 130, 290 + (1 - ease(k)) * 20, x + 130, 700), 14, "#efe8d6", 5); p.rect((x - 130, 300, x + 130, 372), "#b3423a", 4); p.text(x, 336, d, 36, "sans-bold", CREAM, "mm", 6)
            hb = 70 + 150 * rnd(i, "bar"); p.rect((x - 46, 650 - hb, x + 46, 650), TEAL, 4); p.text(x, 650 - hb - 34, "PRICE", 26, "sans-bold", INKC, "mm", 3)
    plate(img, 960, 850, [SM("IN OR OUT, DAILY", TEAL, 8, 44)], P("a3", "in")(T)); source(img, "the paper, Section 2: mutual fund shares are bought and sold “periodically (usually daily)”", pop(t, 1.0, .6))


def s_mgmt(img, t, T, D):
    img.paste(ground("gold")); lv = .6 + .2 * math.sin(t * 1.5); L = pot(img, 620, 920, 400, 560, level=lv, bands=[(lv * .88, lv, REDC)])
    lab(img, (790, (L(lv) + L(lv * .88)) / 2), (1330, 330), [SM("MANAGEMENT FEE", REDC, 6, 40), IT("a slice of the whole pot", 38, CREAM)], P("a4", "slice")(T), REDC)
    plate(img, 1330, 640, [SM("WHETHER THE POT GROWS", CREAM, 4, 32), SM("OR NOT", CREAM, 4, 32)], P("a4", "whether")(T))
    source(img, "the paper, Section 2: management fees “do not directly depend on the growth in the value of the investments”", pop(t, 1.0, .6))


def s_hedge(img, t, T, D):
    img.paste(street(seed=3, lit=.4, blur=7, dim=.55)); paste(img, facade("#4a4250", 560, 1360, 100, 920, dark=.35)); door(img, 960, 920, 440, 640, 0, sign="HEDGE FUND", rope=True)
    plate(img, 1620, 300, [SM("THE OTHER KIND", CREAM, 6, 36)], pop(t, .3))


def s_perf(img, t, T, D):
    img.paste(ground("dawn")); lv = lerp(.42, .78, ease(t / 2.2)); fk = P("a6", "share")(T)
    L = pot(img, 620, 920, 400, 560, level=lv, bands=[(.42, lv, LEAF), (lerp(lv, lv - (lv - .42) * .28, fk), lv, REDC)])
    lab(img, (800, (L(.42) + L(lv)) / 2 + 20), (1330, 660), [SM("THE PROFIT", LEAF, 6, 38), IT("what the fund made for you", 34, CREAM)], P("a6", "performance", lead=.6)(T), LEAF)
    lab(img, (800, L(lv) + 18), (1330, 300), [SM("PERFORMANCE FEE", REDC, 6, 40), IT("a share of the profit", 38, CREAM)], fk, REDC)


def s_rules(img, t, T, D):
    img.paste(stage(cx=960, floor_y=900, spread=620, color="#e8d2a8")); door(img, 960, 900, 400, 520, 0, sign="HEDGE FUND", rope=True)
    chibi(img, MIRA, 430, 950, h=380, T=T, face=1, expr="sad"); chibi(img, WEALTHY, 1440, 950, h=420, T=T, face=-1, arms="hips", expr="smile")
    figure(img, 1640, 950, 430, "stand", hat="top", face=-1, rim="#e8d2a8", T=T); figure(img, 1790, 960, 400, "stand", hat="bowler", face=-1, rim="#e8d2a8", T=T + 1)
    plate(img, 960, 120, [SM("USUALLY KEPT FOR WEALTHY PEOPLE", CREAM, 5, 36), SM("AND LARGE INSTITUTIONS", CREAM, 5, 36)], P("a7", "wealthy", lead=.8)(T), )
    source(img, "background, not from the paper: US Securities and Exchange Commission, Investor.gov, “Hedge Funds”", pop(t, .8, .6))


def s_locked(img, t, T, D):
    img.paste(ground("cold")); months = "JAN FEB MAR APR MAY JUN JUL AUG SEP OCT NOV DEC".split()
    cells(img, 190, 300, 4, 3, 150, 110, months, {m: (AMB, pop(t, .5 + j * .35, .3)) for j, m in enumerate((2, 5, 8, 11))})
    plate(img, 510, 760, [SM("MONEY OUT:", CREAM, 5, 32), SM("A FEW TIMES A YEAR", AMB, 5, 38)], P("a8", "few", lead=.6)(T))
    k = P("a8", "price", lead=.5)(T)
    if k > .01:
        with Pen((1140, 280, 1740, 660)).on(img) as p:
            p.poly([(1180, 470), (1300, 320), (1700, 320), (1700, 620), (1300, 620)], "#d8c8a8", 5); p.ell((1262, 450, 1302, 490), (20, 24, 34), 4); p.rbox((1350, 400, 1650, 540), 10, (30, 34, 44), 4); p.text(1500, 470, "? ? ?", 70, "sans-bold", GREY, "mm", 8)
        plate(img, 1440, 760, [SM("THE FUND’S PRICE:", CREAM, 5, 32), SM("NOT PUBLIC", REDC, 5, 38)], k)
    source(img, "the paper, Sections 2 and 4: restricted redemptions, “perhaps at quarterly, or longer durations”", pop(t, 1.0, .6))


@static
def board_two():
    im = corkboard().copy(); place(im, note("", ["THE PAPER’S", "TWO ISSUES"], 440, color="#f4e2c0", size=44, pinned=True), 960, 250, -2)
    place(im, photo_of(MIRA, "a small saver", w=270, h=330), 230, 420, -7); place(im, folder("HOLDINGS", w=280, h=360, seal=True), 1700, 430, 6)
    return im


def s_two(img, t, T, D):
    img.paste(board_two()); k1, k2 = P("a9", "not")(T), P("a9", "outsiders")(T)
    string(img, (860, 330), (640, 560), k1); pinned(img, note("1", ["Not every investor", "is let in"], 520, size=44, head_size=40), 590, 700, -4, k1)
    string(img, (1060, 330), (1290, 560), k2); pinned(img, note("2", ["Outsiders cannot see", "what a fund holds"], 640, size=42, head_size=40), 1330, 700, 3, k2)
    source(img, "the paper, Section 2", pop(t, .8, .6), y=1030)


# ------------------------------------------------------------------ II. The line on the wall
@static
def office(blur=0, dim=1.0):
    return room(wall="#a8814e", pattern="diamond", floor="#6a4428", rug="#7a2e2a", window=("city", 1420), props=[("bookshelf", 380), ("desk", 900, {"s": 1.2}), ("lamp", 1180), ("clock", 700, {"y": 300})], blur=blur, dim=dim)


def s_safeguard(img, t, T, D):
    img.paste(office(blur=9, dim=.6)); soft(img, MANAGER, 560, 1100, h=900, T=T, face=1, expr="smile", talk=False)
    plate(img, 1380, 330, [SM("A PERFORMANCE FEE", CREAM, 5, 34), SM("NEEDS A SAFEGUARD", CREAM, 5, 34)], pop(t, .3))
    big(img, 1380, 560, "THE HIGH", 96, MARKC, P("b1", "high")(T)); big(img, 1380, 670, "WATER MARK", 96, MARKC, P("b1", "high")(T))


def s_flood(img, t, T, D):
    img.paste(wall_base("cold")); lv = keyed([(0, 5200), (2.0, 13200), (2.6, 13200), (D - .2, 4800)], t); water(img, lv, T)
    if t < 2.6: rain(img, T, n=200, k=.4)
    mark(img, 13200, (t - 2.5) / .8, color="#d8c8a8", label="THE HIGHEST LINE", size=30)
    figure(img, 1560, 902, 330, "stand", hat="flat", face=-1, rim="#9fc8ff", T=T)


def lvl(T):
    return keyed([(S("b3"), 0), (S("b4") + .2, 0), (E("b4") - .2, 10000), (S("b5") + .2, 10000), (E("b5"), 14000), (S("b8") + .3, 14000), (E("b8"), 12000), (S("b9") + .5, 12000),
                  (Wd("b9", "down") + .5, 11300), (Wd("b9", "until") - .2, 13700), (E("b9") - .2, 14500), (E("b9") + 30, 14500)], T)


def tank(img, T, who=True, upto="b10"):
    """The paper's example on the wall: the water is the value of one investment."""
    img.paste(wall_base("ink")); n = IDS[upto]; lv = lvl(T); bands = []
    if S("b6") - .2 < T < S("b8") + .2:
        bk = pop(T, at("b6", "four"), .4) * (1 - pop(T, S("b8") - .4, .5))
        if bk > .05: bands = [(10000, 14000, mix(WATER, GOLD, bk)), (lerp(14000, 12900, pop(T, at("b6", "part"), .5)), 14000, mix(WATER, REDC, bk))]
    water(img, lv, T, bands)
    tick(img, 10000, "$10,000", pop(T, at("b4", "ten"), .3)); tick(img, 14000, "$14,000", pop(T, at("b5", "fourteen"), .3), MARKC if T > S("b7") else CREAM); tick(img, 12000, "$12,000", pop(T, at("b8", "twelve"), .3))
    if T > S("b7") - .2: mark(img, 14000, (T - S("b7") + .1) / .7)
    if who: chibi(img, SAVERS[3], 1440, 930, h=320, T=T, face=-1, expr="smile" if lv >= 13900 else "worried" if T > S("b8") else "neutral")


def s_tank_in(img, t, T, D):
    tank(img, T); plate(img, 1585, 330, [SM("AN INVESTOR PUTS IN", CREAM, 4, 30), BG("$10,000", CREAM, 84)], P("b4", "ten")(T))


def s_tank_grow(img, t, T, D):
    tank(img, T); plate(img, 1585, 330, [SM("IT GROWS TO", CREAM, 4, 30), BG("$14,000", GOLD, 84)], P("b5", "fourteen")(T))


def s_tank_profit(img, t, T, D):
    tank(img, T); chibi(img, MANAGER, 1720, 930, h=340, T=T, face=-1, arms="hold")
    lab(img, (1240, VY(11500)), (1585, 470), [SM("THE PROFIT", GOLD, 5, 30), BG("$4,000", GOLD, 76)], P("b6", "four")(T), GOLD)
    lab(img, (1240, VY(13500)), (1585, 215), [SM("THE FEE", REDC, 5, 30), IT("a part of the profit", 34, CREAM)], P("b6", "part")(T), REDC)


def s_hwm(img, t, T, D):
    img.paste(ground("stress")); stat(img, T, at("b7", "fourteen"), "$14,000", ["THE HIGH WATER MARK", "the highest value the investment has reached"], "the paper’s example, Section 2.2, and its end-note 10", MARKC, size=280, unit_size=42)


def s_tank_fall(img, t, T, D):
    tank(img, T); plate(img, 1585, 400, [SM("THE VALUE FALLS TO", CREAM, 4, 30), BG("$12,000", SKY, 84)], P("b8", "twelve")(T))


def s_tank_nofee(img, t, T, D):
    tank(img, T); k = P("b9", "no")(T) * (1 - pop(T, at("b9", "passes"), .4))
    plate(img, 840, VY(8000), [SM("BELOW THE LINE: NO FEE", CREAM, 6, 40)], k)
    plate(img, 1585, 400, [SM("ABOVE THE LINE AGAIN:", CREAM, 4, 28), SM("THE FEE RETURNS", MARKC, 4, 34)], P("b9", "passes")(T))


def s_twice(img, t, T, D):
    img.paste(office(blur=9, dim=.6)); soft(img, MANAGER, 560, 1100, h=900, T=T, face=1, expr="neutral")
    k = pop(t, .3)
    for i in range(2):
        x = 1220 + i * 320
        with Pen((x - 130, 260, x + 130, 640)).on(img) as p: p.rect((x - 90, 330, x + 90, 620), mix((30, 34, 44), GOLD, k), 5); p.text(x, 475, "GAIN", 40, "sans-bold", OUT, "mm", 4)
        coin_at(img, x, 280, 30, GOLD, "", k if i == 0 else k * (1 - .7 * P("b10", "twice")(T)))
    cross(img, 1540, 280, 46, P("b10", "twice")(T))
    plate(img, 1380, 760, [SM("THE SAME GAIN", CREAM, 6, 36), SM("IS NEVER PAID FOR TWICE", MARKC, 6, 36)], P("b10", "never")(T)); source(img, "the paper, end-note 10", pop(t, .8), x=1380, y=880)


# ------------------------------------------------------------------ III. Why it is hard
def s_one(img, t, T, D):
    img.paste(wall_base("ink")); water(img, 14500, T); tick(img, 14000, "$14,000", 1, MARKC); mark(img, 14000, 1); chibi(img, SAVERS[3], 1500, 930, h=330, T=T, face=-1, expr="smile")
    plate(img, 1585, 420, [SM("ONE INVESTOR", CREAM, 5, 34), SM("ONE LINE", MARKC, 5, 34), IT("easy", 40, CREAM)], pop(t, .25))


ARR = ((.07, 2), (.2, 3), (.34, 4), (.5, 1), (.63, 5), (.86, 0))


def s_arrive(img, t, T, D):
    img.paste(chart_base()); u = clamp(t / (D - 1.0)); curve(img, price, 0, u)
    for a, i in ARR:
        if u > a: x, y = CXY(a, price(a)); k = pop(u, a, .05); chibi(img, SAVERS[i], x, y - 2, h=150 * (.6 + .4 * k), T=T + i, bob=False); dot(img, a, price, GOLD, 11, k)
    head(img, "PEOPLE ARRIVE EVERY DAY, AT DIFFERENT PRICES", P("c2", "people")(T), y=100)
    source(img, "a drawing, not data: the price rises, falls and recovers as in the paper’s example", pop(t, .8), y=1010)


def s_onemark(img, t, T, D):
    img.paste(chart_base()); curve(img, price, 0, .5); hline(img, 14000, (t - .3) / .8, MARKC, "ONE MARK FOR EVERYBODY", size=32)
    for a, i in ARR[:3]: x, y = CXY(a, price(a)); chibi(img, SAVERS[i], x, y - 2, h=150, T=T + i, bob=False)


def leo_u(T): return keyed([(S("c5") - .2, .5), (Wd("c5", "though") - .2, .74)], T)


def s_leo(img, t, T, D):
    img.paste(chart_base()); u = leo_u(T); curve(img, price, 0, u); hline(img, 14000, 1, MARKC, "THE MARK", size=30)
    k = P("c4", "twelve")(T)
    if k > .01: x, y = rider(img, LEO, u, price, T, h=190 * (.6 + .4 * k), face=1, expr="smile", walk=.5 < u < .74); dot(img, .5, price, AVGC, 13, k)
    lab(img, CXY(.5, 12000), (960, 780), [SM("LEO JOINS AT $12,000", AVGC, 4, 32)], k, AVGC)
    if u > .51: x0 = CXY(.8, 0)[0]; brace(img, x0, CXY(0, 12000)[1], CXY(0, price(u))[1], LEAF, 1); plate(img, x0 + 34, CXY(0, 13000)[1], [SM("HIS GAIN", LEAF, 4, 30)], pop(T, S("c5") + .6), anchor="lm", pad=12)
    stamp(img, 1480, 760, "NO FEE", T, at("c5", "no"), 84, RED, -8)
    source(img, "an illustration of the paper’s Section 4.2 (one mark for the whole fund), using the levels of its example", pop(t, .8), y=1010)


def s_rulers(img, t, T, D):
    img.paste(ground("ink")); sp = mini_tanks(); n = 40; m = int(clamp(t / 2.6) * n)
    for r in range(4):
        row = sp.crop((240, 240 + r * 144, 1700, 240 + (r + 1) * 144)); k = clamp((t + .5) / 1.6 * 4 - r)
        if k > 0: w = int(1460 * k); img.paste(row.crop((0, 0, w, 144)), (240, 240 + r * 144), row.crop((0, 0, w, 144)))
    head(img, "A SEPARATE MARK FOR EVERY PERSON, EVERY DEPOSIT", pop(t, .1), y=130)


def s_accountant(img, t, T, D):
    img.paste(office(blur=9, dim=.62)); soft(img, ACCOUNTANT, 540, 1100, h=900, T=T, face=1, expr="smile")
    months = "J F M A M J J A S O N D".split(); cells(img, 1010, 330, 6, 2, 110, 110, months, {m: (AMB, pop(T, at("c7", "every") + j * .22, .3)) for j, m in enumerate((2, 5, 8, 11))}, size=34)
    plate(img, 1370, 230, [SM("A HEDGE FUND’S ACCOUNTANTS", CREAM, 4, 30)], pop(t, .3)); plate(img, 1370, 680, [SM("THE SUMS: EVERY FEW MONTHS", AMB, 4, 34)], P("c7", "only")(T))
    source(img, "the paper, Section 4: “every quarter - or other such infrequent intervals”", pop(t, .8), x=1370, y=800)


def s_everyday(img, t, T, D):
    img.paste(ground("stress")); n = int(clamp(t / 3.2) * 28.99)
    cells(img, 230, 260, 7, 4, 130, 130, [str(i + 1) for i in range(28)], {i: (REDC, pop(t, i * 3.2 / 28, .2)) for i in range(28)}, size=34)
    chibi(img, ACCOUNTANT, 1560, 940, h=440, T=T * 1.6, face=-1, expr="surprised", arms="up")
    plate(img, 1540, 300, [SM("FOR EVERYONE, DAILY:", CREAM, 4, 30), SM("THE SUMS, EVERY DAY", REDC, 4, 36)], P("c8", "every")(T))


# ------------------------------------------------------------------ IV. A book everyone can read
NODES = ((330, 260), (960, 170), (1590, 260), (1650, 800), (960, 930), (270, 800))


def net(img, T, t, kb=1.0, links=1.0, bw=620):
    img.paste(ground("cold")); c = (960, 550)
    for i, q in enumerate(NODES):
        link(img, along(q, c, .16), along(q, c, .62), clamp(links * 6 - i), SKY, T + i * .3)
    for i, q in enumerate(NODES): put(img, node(1.15), q[0], q[1] + 3 * math.sin(T * 1.4 + i), "mm", alpha=clamp(t / .4 - i * .15 + .6))
    place(img, book(bw, int(bw * .6), 6, hi=(3, 9)), 960, 550, 0, shadow=14, alpha=clamp(kb))


def s_chain(img, t, T, D):
    net(img, T, t, 1, t / 2.2); plate(img, 960, 550, [("A BLOCKCHAIN", 64, "old", CREAM)], P("d1", "blockchain")(T), bg=(14, 12, 13))


def s_book(img, t, T, D):
    net(img, T, t + 2, 1, 1)
    plate(img, 960, 330, [SM("ONE RECORD BOOK, KEPT BY MANY COMPUTERS", CREAM, 4, 32)], P("d2", "record")(T))
    k1 = P("d2", "anyone")(T); eye(img, 470, 550, 1.2, k1); plate(img, 470, 640, [SM("ANYONE CAN READ", SKY, 4, 30)], k1)
    k2 = P("d2", "no")(T); padlock(img, 1450, 540, 1.1, k2); plate(img, 1450, 640, [SM("NO QUIET REWRITING", GOLD, 4, 30)], k2)


@static
def contract_page():
    w, h = 980, 520; p = Pen((0, 0, w, h)); p.rect((3, 3, w - 3, h - 3), (20, 28, 40), 5, SKY); p.rect((3, 3, w - 3, 70), (34, 48, 70), 4, SKY); p.text(34, 37, "the agreement, as a program", 28, "mono", SKY, "lm")
    for i, (a, b, c) in enumerate((("IF", "the value is above the mark", CREAM), ("THEN", "take the agreed fee", LEAF), ("ELSE", "take nothing", ROSE))):
        p.text(60, 160 + i * 120, a, 50, "mono", AMB, "lm"); p.text(250, 160 + i * 120, b, 42, "mono", c, "lm")
    return p.image()


def s_contract(img, t, T, D):
    img.paste(ground("cold")); place(img, contract_page(), 820, 560, 0, shadow=14, alpha=ease(t / .4)); gear(img, 1530, 470, 110, T, AMB); gear(img, 1680, 640, 70, -T * 1.57 + .3, SKY, 8)
    head(img, "A SMART CONTRACT", P("d3", "smart", lead=.5)(T), size=46); plate(img, 1590, 830, [IT("it runs by itself", 40, CREAM)], P("d3", "automatically", lead=.6)(T), bg=None)
    source(img, "a sketch of the idea, not the paper’s code · the definition is in the paper’s end-note 9", pop(t, .8), y=1010)


def s_open(img, t, T, D):
    img.paste(flat(blur=10, dim=.6, dark=.1, window="day")); soft(img, MIRA, 520, 1100, h=900, T=T, face=1, expr="smile")
    place(img, book(780, 470, 6, hi=(2,), hc=REDC, labels=((2, "fee"),)), 1350, 520, -2, shadow=14)
    x, y = 1150 + 30 * math.sin(T * 1.2), 440 + 10 * math.cos(T * 1.5)
    with Pen((x - 90, y - 90, x + 170, y + 170)).on(img) as p: p.limb([(x + 54, y + 54), (x + 140, y + 140)], "#5a3a22", 18, 4); p.ell((x - 74, y - 74, x + 74, y + 74), None, 12, OUT); p.ell((x - 70, y - 70, x + 70, y + 70), None, 6, GOLD)
    plate(img, 1350, 850, [SM("EVERY FEE, WORKED OUT IN THE OPEN", CREAM, 4, 32)], P("d4", "open")(T))


def s_catch(img, t, T, D):
    img.paste(ground("stress")); n = 1 + int(clamp((T - S("d6") + .6) / 3.6) * 9.99)
    place(img, book(760, 480, 6, hi=tuple(range(n)), hc=AMB, seed=5), 600, 520, 0, shadow=14)
    L = pot(img, 1500, 760, 260, 330, level=.8 - .055 * n)
    for i in range(3): fly(img, (1500, 420), (940, 420), ((T * .9 + i * .33) % 1) if T > S("d6") - .5 else 0, 18, GOLD, 90)
    plate(img, 600, 180, [SM("BUT THERE IS A CATCH", CREAM, 6, 34)], pop(t, .2) * (1 - pop(T, S("d6") - .2)))
    plate(img, 600, 180, [SM("EVERY SUM · EVERY STORED NUMBER", CREAM, 4, 32)], P("d6", "every")(T)); plate(img, 1500, 880, [SM("COSTS MONEY", REDC, 8, 44)], P("d6", "costs")(T))
    source(img, "the paper, Section 4.1: on-chain calculations “can be extremely costly - in terms of gas fees”", pop(t, 1.2), y=1010)


def s_impossible(img, t, T, D):
    img.paste(ground("ink")); paste(img, mini_tanks()); darken(img, .45)
    plate(img, 960, 430, [SF("“extremely hard and can be deemed", 56), SF("almost impossible”", 56)], pop(t, .3), pad=34)
    stamp(img, 1320, 690, "ALMOST IMPOSSIBLE", T, at("d7", "almost"), 70, RED, -6)
    source(img, "the paper, Section 2.2, on tracking this in a smart contract “with the current state of blockchain technology”", pop(t, .8), y=1000)


# ------------------------------------------------------------------ V. One average for everyone
def s_idea(img, t, T, D):
    img.paste(ground("calm")); bulb(img, 960, 250, 70, clamp(t / .6), T); k2 = pop(T, S("e2") - .1, .6)
    for i in range(6):
        x = 260 + i * 280; y = 640 + 8 * math.sin(T * 1.3 + i)
        with Pen((x - 110, y - 150, x + 110, y + 150)).on(img) as p: p.rbox((x - 100, y - 140, x + 100, y + 140), 10, mix("#efe8d6", (40, 44, 50), k2 * .75), 4)
        chibi(img, SAVERS[i], x, y + 80, h=170, T=T + i, bob=False)
        if k2 > .05: cross(img, x, y, 60, pop(T, S("e2") + i * .18, .3), (90, 96, 104), 10)
    head(img, "THE PAPER’S CENTRAL IDEA", pop(t, .2), y=400, color=AMB); plate(img, 960, 900, [SM("DO NOT REMEMBER EVERY PERSON’S STORY", CREAM, 5, 36)], P("e2", "remember", lead=.5)(T))


DEPS = ((.37, 22), (.43, 13), (.5, 26), (.57, 16), (.63, 11))                    # deposits made below the mark: (when, size of the dot = the amount)
AVG = sum(price(u) * r * r for u, r in DEPS) / sum(r * r for u, r in DEPS)     # their average price, weighted by amount (no figure is shown)


def s_keep(img, t, T, D):
    img.paste(chart_base(ticks=((14000, "$14,000"),))); curve(img, price, 0, .34); hline(img, 14000, (t - .2) / .7, MARKC, "THE FUND’S ONE HIGH WATER MARK", size=32)
    with Pen((380, 250, 500, 370)).on(img) as p: p.ell((390, 260, 490, 360), MARKC, 5); p.text(440, 308, "1", 64, "old", CREAM, "mm")


def s_avg(img, t, T, D):
    img.paste(chart_base(ticks=((14000, "$14,000"),))); curve(img, price, 0, lerp(.34, .68, clamp(t / 2.4))); hline(img, 14000, 1, MARKC, "THE MARK", size=28)
    ka = P("e4", "average")(T)
    for j, (u, r) in enumerate(DEPS):
        k = pop(t, .5 + j * .42, .3); x, y = CXY(u, price(u))
        if ka > .01 and k > .5:
            with Pen((x - 8, min(y, CXY(0, AVG)[1]) - 8, x + 8, max(y, CXY(0, AVG)[1]) + 8)).on(img) as p: p.line([(x, y), (x, lerp(y, CXY(0, AVG)[1], ka))], AVGC, 3)
        dot(img, u, price, GOLD, r, k)
    hline(img, AVG, ka, AVGC, None, dash=True, u0=.3, u1=.8)
    with Pen((380, 250, 500, 370)).on(img) as p: p.ell((390, 260, 490, 360), AVGC, 5); p.text(440, 308, "2", 64, "old", OUT, "mm")
    plate(img, 1180, 720, [SM("THE AVERAGE PRICE PAID", AVGC, 4, 34), IT("by all the money that came in below the mark", 34, CREAM), IT("(weighted by amount)", 30, GREY)], ka)
    plate(img, 800, 300, [SM("DEPOSITS BELOW THE MARK", GOLD, 4, 28)], pop(t, .6) * (1 - ka))
    source(img, "the paper, Section 4.3: a weighted average for the money that entered below the high water mark · a drawing, not data", pop(t, .8), y=1010)


def s_pays(img, t, T, D):
    img.paste(ground("calm")); base, top = 860, 240; ym, ya = 430, 600
    for j, (x, name, sub, yl, c, lbl, i, w0) in enumerate(((560, "MONEY ALREADY IN", "pays only above the mark", ym, MARKC, "THE MARK", "e5", "already"), (1360, "MONEY THAT CAME IN BELOW", "pays on gains above the average", ya, AVGC, "THE AVERAGE", "e6", "arrived"))):
        k = P(i, w0, lead=.6)(T)
        if k <= .01: continue
        yt = lerp(base, top, ease(k))
        with Pen((x - 330, top - 30, x + 330, base + 20)).on(img) as p:
            p.rect((x - 130, yt, x + 130, base), (58, 78, 104), 5)
            if yt < yl: p.rect((x - 130, yt, x + 130, yl), GOLD, 5)
            p.line([(x - 300, base), (x + 300, base)], GREY, 4)
            p.line([(x - 250, yl), (x + 310, yl)], OUT, 12); p.line([(x - 250, yl), (x + 310, yl)], c, 7)
        text(img, x + 150, yl - 30, lbl, 26, "sans-bold", c, "lm", 3, alpha=k)
        if k > .9: text(img, x, (top + yl) / 2, "FEE", 44, "sans-bold", OUT, "mm", 6, alpha=clamp(k * 10 - 9))
        plate(img, x, 940, [SM(name, CREAM, 4, 30), IT(sub, 34, c)], k)
    source(img, "the paper, Sections 4.3 and 4.3.1 · a drawing of the rule, not data", pop(t, .8), y=1040)


def s_leo2(img, t, T, D):
    img.paste(chart_base()); u = keyed([(S("e7") + .2, .5), (E("e7") + .2, .74)], T); curve(img, price, 0, u); hline(img, 14000, 1, MARKC, "THE MARK", size=28); hline(img, 12000, 1, AVGC, "THE AVERAGE: LEO’S $12,000", dash=True, u0=.3, u1=.95, size=28, above=False, lx=CXY(.98, 0)[0])
    x, y = rider(img, LEO, u, price, T, h=190, face=1, expr="neutral", walk=.5 < u < .74)
    if u > .52: fly(img, (x, y - 200), (1740, 600), ((T * .8) % 1), 20, GOLD, 120)
    chibi(img, MANAGER, 1760, 860, h=300, T=T, face=-1, arms="hold")
    stamp(img, 800, 770, "NO FREE RIDE", T, at("e7", "free"), 74, "#3f9a72", -5)


@static
def few_base():
    im = ground("calm").copy(); sp = mini_tanks(cols=5, rows=4, x0=150, y0=250); im.paste(sp, (0, 0), sp); darken(im, 1.0)
    return im


@static
def notebook():
    w, h = 680, 520; p = Pen((0, 0, w, h)); p.rbox((3, 3, w - 3, h - 3), 12, "#efe8d6", 5); p.rect((3, 3, w - 3, 90), "#2f7a6a", 5); p.text(w / 2, 48, "WHAT THE FUND STORES", 28, "sans-bold", CREAM, "mm", 4)
    for i, s in enumerate(("the high water mark", "the average price", "the amount below the mark")): p.text(50, 170 + i * 120, "•", 50, "sans-bold", (47, 122, 106), "mm"); p.text(90, 170 + i * 120, s, 36, "serif-bold", INKC, "lm"); p.line([(40, 220 + i * 120), (w - 40, 220 + i * 120)], (190, 180, 160), 2)
    return p.image()


def s_few(img, t, T, D):
    img.paste(few_base()); k = P("e8", "instead")(T)
    if k > .01: img.paste((8, 10, 12), (130, 230, 900, 850), Image.new("L", (770, 620), int(150 * k))); cross(img, 510, 540, 230, k, REDC, 22); plate(img, 510, 900, [SM("NOT THOUSANDS", REDC, 6, 36)], k)
    place(img, notebook(), 1380, 520, 2, shadow=14, alpha=pop(t, .2)); plate(img, 1380, 900, [SM("A FEW NUMBERS", AVGC, 6, 40)], P("e8", "few")(T))
    source(img, "the paper, Section 4.3.1", pop(t, .8), y=1030)


def s_match(img, t, T, D):
    img.paste(ground("gold")); tilt = 5 * math.exp(-t * .9) * math.cos(t * 3.2); pans = balance(img, 960, 880, tilt, 1.0)
    for (x, y), s, c in zip(pans, ("TRADITIONAL FUNDS", "THE AVERAGE METHOD"), (CREAM, AVGC)):
        for j in range(3): coin_at(img, x - 50 + j * 50, y - 24, 26, GOLD)
        plate(img, x, y + 110, [SM(s, c, 4, 30)], pop(t, .4))
    plate(img, 960, 170, [SF("“mathematically identical, in terms of", 44), SF("aggregate fees and proceeds”", 44)], P("e9", "total", lead=.6)(T), pad=26)
    source(img, "the paper’s own claim, Section 2.2 · stated with formulas and tables, not tested on a running fund", pop(t, .8), y=1030)


def u2(T): return keyed([(S("e10") + .5, .18), (Wd("e10", "dips") + .7, .45), (Wd("e10", "partly") + .2, .45), (Wd("e10", "someone") - .1, .7), (Wd("e11", "charged") - .2, .7), (E("e11") + .3, 1.0)], T)


AV2 = 13300


def chart2(img, T, t):
    img.paste(chart_base("ink", ticks=())); u = u2(T); curve(img, price2, 0, u)
    av = lerp(AV2, price2(.7), pop(T, at("e11", "two"), .9)); hline(img, av, 1, AVGC, "THE AVERAGE", dash=True, u0=.05, u1=.98, size=28, lx=CXY(.42, 0)[0])
    k = pop(T, Wd("e10", "dips") + .6, .3); x0, y0 = CXY(.45, price2(.45))
    if k > .01:
        dot(img, .45, price2, GOLD, 16, k); plate(img, x0, y0 + 60, [SM("JOINS HERE", GOLD, 4, 26)], k * (1 - pop(T, S("e11") - .2)), pad=10)
    kl = pop(T, at("e10", "someone"), .3); x1, y1 = CXY(.7, price2(.7))
    if kl > .01:
        dot(img, .7, price2, ROSE, 16, kl); plate(img, x1 + 10, y1 + 60, [SM("LEAVES HERE, WITH A GAIN", ROSE, 4, 26)], kl * (1 - pop(T, S("e11") - .2)), pad=10)
    return x1, y1, av


def s_blind(img, t, T, D):
    chart2(img, T, t); head(img, "THE AVERAGE’S BLIND SPOT", pop(t, .25), y=100)
    stamp(img, 1300, 330, "FEE MISSED", T, at("e10", "missed"), 76, RED, -7)
    source(img, "the paper, Section 4.3 (point 3) · a drawing, not data", pop(t, .8), y=1010)


def s_full(img, t, T, D):
    x1, y1, av = chart2(img, T, t); head(img, "THE FULLEST VERSION", pop(t, .25), y=100)
    plate(img, 620, 330, [SM("+ 2 NUMBERS TRACKED", AVGC, 4, 30), IT("the average comes down to the price", 30, CREAM)], P("e11", "two")(T))
    kh = P("e11", "hands")(T); L = pot(img, 1730, 600, 180, 210, level=.45 + .2 * kh) if kh > .01 else None
    if 0 < kh: fly(img, (1500, 300), (1730, 380), ((T * .9) % 1) if T < Wd("e11", "charged") else 0, 18, GOLD, 70); plate(img, 1730, 680, [SM("FEES HANDED BACK", GOLD, 2, 22), SM("TO THE FUND", GOLD, 2, 22)], kh, pad=12)
    plate(img, 1160, 790, [SM("CHARGED AGAIN AS THE PRICE IMPROVES", CREAM, 4, 28)], P("e11", "charged")(T), pad=14)
    source(img, "the paper, Section 4.3.3: the fees are “ploughed back” · a drawing, not data", pop(t, .8), y=1010)


# ------------------------------------------------------------------ VI. The daily routine
def s_seven(img, t, T, D):
    img.paste(ground("calm")); cx, cy, r = 1440, 520, 270; t0 = at("f1", "seven"); lit = int(max(0, T - t0) / .45) % 7 if T > t0 else -1
    with Pen((cx - r - 70, cy - r - 70, cx + r + 70, cy + r + 70)).on(img) as p:
        p.ell((cx - r, cy - r, cx + r, cy + r), None, 5, (70, 96, 96))
        for i in range(7):
            a = -math.pi / 2 + i * 2 * math.pi / 7; x, y = cx + r * math.cos(a), cy + r * math.sin(a); on = T > t0 and i <= (int((T - t0) / .45) if T - t0 < 3.2 else 7)
            p.ell((x - 46, y - 46, x + 46, y + 46), AVGC if i == lit else (40, 70, 70) if on else (26, 34, 36), 5); p.text(x, y - 2, str(i + 1), 46, "old", OUT if i == lit else CREAM, "mm")
    text(img, cx, cy, "EACH", 30, "sans-bold", GREY, "mm", 6); text(img, cx, cy + 44, "ROUND", 30, "sans-bold", GREY, "mm", 6)
    stat(img, T, t0, "7 STEPS", ["REPEATED AT REGULAR INTERVALS", "perhaps once a day"], "the paper, Algorithm 1, Section 3 (and Section 4)", AMB, x=600, y=440, size=190, unit_size=36, w=900)


def s_price(img, t, T, D):
    img.paste(ground("ink")); k1, k2, k3 = P("f2", "worth")(T), P("f2", "divide")(T), P("f2", "price")(T)
    if k1 > .01: pot(img, 330, 640, 300, 360, level=.7 * ease(k1)); plate(img, 330, 730, [SM("WHAT THE FUND", CREAM, 4, 28), SM("IS WORTH", CREAM, 4, 28)], k1)
    big(img, 660, 470, "÷", 150, GREY, k2)
    for i in range(12):
        kk = pop(T, at("f2", "divide") + .3 + i * .06, .2); coin_at(img, 860 + (i % 4) * 84, 380 + (i // 4) * 84, 34, AVGC, "T", kk)
    plate(img, 986, 730, [SM("THE NUMBER", AVGC, 4, 28), SM("OF TOKENS (SHARES)", AVGC, 4, 28)], pop(T, at("f2", "shares"), .4))
    big(img, 1320, 470, "=", 150, GREY, k3)
    if k3 > .01:
        with Pen((1400, 330, 1840, 620)).on(img) as p: p.poly([(1420, 470), (1520, 360), (1820, 360), (1820, 580), (1520, 580)], AMB, 5); p.ell((1484, 452, 1520, 488), (20, 18, 16), 4); p.text(1670, 440, "TODAY’S", 38, "sans-bold", OUT, "mm", 3); p.text(1670, 500, "PRICE", 46, "sans-bold", OUT, "mm", 5)
    source(img, "the paper, Section 3, steps 1 to 3", pop(t, .8), y=1000)


def s_feetok(img, t, T, D):
    img.paste(ground("ink"))
    for i in range(12): coin_at(img, 420 + (i % 4) * 96, 360 + (i // 4) * 96, 40, AVGC, "T")
    for j in range(3):
        k = pop(T, at("f3", "creating") + j * .3, .35); f = pop(T, at("f3", "creating") + 1.0 + j * .25, .8)
        if k > .01: coin_at(img, lerp(880 + j * 96, 1360, f), lerp(456, 600 - j * 6, f), 40 * (1.5 - .5 * k), GOLD, "T", k)
    chibi(img, MANAGER, 1520, 930, h=420, T=T, face=-1, arms="hold", expr="smile")
    head(img, "FEES ARE PAID IN A FEW NEW TOKENS", P("f3", "fees", lead=.1)(T), y=150); plate(img, 564, 730, [SM("THE FUND’S TOKENS", AVGC, 4, 28)], pop(t, .3)); source(img, "the paper, Section 3, steps 4 to 6", pop(t, .8), y=1010)


def s_doors(img, t, T, D):
    img.paste(ground("dawn")); door(img, 960, 900, 400, 560, ease(t / 1.4))
    for sg, c, s, w0 in ((-1, LEAF, "IN", "enter"), (1, ROSE, "OUT", "leave")):
        k = P("f4", w0, lead=.9)(T); x = 960 + sg * 520
        if k <= .01: continue
        arrow(img, (x - sg * 30 if sg < 0 else 960 + 250, 620), (960 - 250 if sg < 0 else x + sg * 30, 620), c, k, 12, 30)
        with Pen((x - 150, 240, x + 150, 520)).on(img) as p:
            p.rbox((x - 60, 260, x + 60, 500), 12, (30, 34, 44), 5); f = .35 + .3 * (.5 + .5 * math.sin(T * 1.7 + sg)); p.rbox((x - 52, 492 - 224 * f, x + 52, 492), 8, c, 0)
            p.line([(x - 90, 300), (x + 90, 300)], OUT, 10); p.line([(x - 90, 300), (x + 90, 300)], CREAM, 5)
        text(img, x + 104, 300, "LIMIT", 26, "sans-bold", CREAM, "lm", 4, alpha=k); text(img, x, 560, s, 40, "sans-bold", c, "mm", 8, alpha=k)
    head(img, "A LIMIT ON WHAT MAY ENTER OR LEAVE EACH TIME", P("f4", "limit")(T), y=120, size=36); source(img, "the paper, Sections 2.2 and 3 (step 7)", pop(t, .8), y=1010)


def s_queue(img, t, T, D):
    img.paste(exterior(sky="day", hills=1, trees="round", n_trees=2, horizon=900, clouds=2)); paste(img, facade(x0=1180, x1=1900)); door(img, 1540, 900, 360, 560, 1)
    mv = (t * 46) % 190
    for j, i in enumerate((0, 2, 3, 4, 5)):
        x = 1300 - j * 230 + mv * .0 + 60 * ease(clamp(t / D)); chibi(img, SAVERS[i], x, 960, h=330, T=T + j, face=1, expr="smile", walk=t < D * .9)
        if j < 3: plate(img, x, 560, [SM(("1ST", "2ND", "3RD")[j], AMB if j == 0 else CREAM, 4, 34)], pop(T, at("f5", "first") + j * .3), pad=12)
    head(img, "NEW MONEY WAITS IN A QUEUE: FIRST COME, FIRST SERVED", P("f5", "queue")(T), y=130, size=34); source(img, "the paper, Section 2.2", pop(t, .8), y=1012)


GL = ((420, 330, 420), (800, 250, 320), (1150, 290, 480), (1500, 210, 260))


def s_prorata(img, t, T, D):
    img.paste(ground("cold")); f = .62 * ease((T - at("f6", "everyone")) / 2.0)
    for x, w, h in GL: glass(img, x, 800, w, h, f, WATER, 1.0)
    text(img, 300, 800 - 420 * .96 - 34, "ASKED FOR", 24, "sans-bold", CREAM, "lm", 4, alpha=pop(t, .4))
    head(img, "TOO MANY WANT OUT AT ONCE?", pop(t, .25), y=110, size=38)
    plate(img, 960, 900, [SM("EVERYONE GETS THE SAME PERCENTAGE OF WHAT THEY ASKED FOR", WATER, 3, 30)], P("f6", "same")(T))
    plate(img, 960, 990, [IT("meant to stop a panic from draining the fund · the paper, Sections 2.2 and 3", 32, GREY)], pop(T, S("f7") - .1), bg=None)


def s_treasury(img, t, T, D):
    img.paste(ground("gold")); k = P("f8", "treasury")(T); ka = P("f8", "absorbs")(T); g = ease(ka)
    with Pen((220, 250, 900, 860)).on(img) as p:
        p.line([(240, 840), (880, 840)], GREY, 4); p.rect((300, 380, 500, 840), (70, 90, 120), 5); p.rect((620, 520, 820, 840), (70, 90, 120), 5)
        if g > .01: p.rect((620, lerp(520, 380, g), 820, 520), GOLD, 5)
        xx = 250
        while xx < 880: p.line([(xx, 380), (xx + 18, 380)], CREAM, 3); xx += 32
    text(img, 400, 880, "EXPECTED", 26, "sans-bold", GREY, "mm", 4); text(img, 720, 880, "THE SALE", 26, "sans-bold", GREY, "mm", 4); plate(img, 720, 300, [SM("THE DIFFERENCE", GOLD, 4, 26)], ka, pad=10)
    L = pot(img, 1440, 820, 320, 400, level=.7 - .15 * g, lid=False); plate(img, 1440, 300, [SM("THE TREASURY", GOLD, 6, 40), IT("a shared reserve", 34, CREAM)], k)
    if 0 < ka < 1 or (ka >= 1 and T < at("f8", "absorbs") + 2.2):
        for i in range(3): fly(img, (1300, 420), (720, 450), ((T * .9 + i * .33) % 1), 20, GOLD, 120)
    source(img, "the paper, Sections 2.2 and 3: the treasury finances shortfalls or collects surplus amounts from “slippage”", pop(t, .8), y=1010)


# ------------------------------------------------------------------ VII. What it shows, and what it does not
@static
def desk_tables():
    im = tabletop("#4f3a26").copy()
    place(im, folder("NUMERICAL RESULTS", w=520, h=680, seal=False), 330, 560, -7)
    place(im, sheet_table("DEPOSITS AND WITHDRAWALS", seed=2), 900, 500, 4); place(im, sheet_table("FEES: THE FALL AND RISE", seed=5, hi=((6, 3), (7, 3))), 1420, 600, -5)
    place(im, note("", ["Figures 2 to 10:", "tables of scenarios"], 440, size=36, pinned=False, foot="Section 6 of the paper"), 1500, 180, 3)
    return im


def s_tables(img, t, T, D):
    img.paste(desk_tables()); plate(img, 640, 985, [SM("WORKED TABLES OF SCENARIOS", CREAM, 4, 30)], P("g2", "worked")(T)); plate(img, 1420, 985, [SM("THE DIP: WITHOUT AND WITH THE FIX", LEAF, 3, 28)], P("g2", "dip", lead=.6)(T))


def s_onpaper(img, t, T, D):
    img.paste(desk_tables()); darken(img, .7); stamp(img, 960, 420, "ILLUSTRATIONS ON PAPER", T, at("g3", "illustrations"), 86, RED, -5)
    plate(img, 960, 720, [SM("NOT RESULTS FROM A RUNNING FUND", CREAM, 6, 40)], P("g3", "not")(T)); source(img, "the paper, Section 6: the fund value is “simulated”; some fee entries use “a random percentage value”", pop(t, .8), y=1010)


@static
def board_limits():
    im = corkboard().copy(); place(im, note("", ["THE PAPER’S OWN LIMITS"], 620, color="#f4e2c0", size=44, pinned=True), 960, 150, -1); return im


LIM = {"g4": ((540, 600, -3, "testing", "STILL TO BE TESTED", "The methods need testing as software", "Sections 4.4 and 7"), (1380, 640, 3, "stop", "A HUMAN DECIDES", "Some steps stop and wait for a decision", "Section 3")),
       "g5": ((540, 640, 3, "averages", "APPROXIMATIONS", "Averages are approximations", "Section 7"), (1380, 600, -3, "choice", "OFF THE BLOCKCHAIN", "The choice of investments stays outside it", "Sections 4.1 and 7"))}


def limits(i):
    def s_limits(img, t, T, D):
        img.paste(board_limits())
        for x, y, r, w0, hd, body, foot in LIM[i]:
            k = pop(T, at(i, w0, lead=.6), .45); string(img, (960 + (x - 960) * .4, 215), (x + (960 - x) * .2, y - 150), k, sag=24); pinned(img, note(hd, [body], 700, size=46, foot=foot, head_size=32), x, y, r, k)
    return s_limits


def s_stable(img, t, T, D):
    img.paste(ground("stress")); a = 7 * math.sin(T * 2.3) + 3 * math.sin(T * 5.1); x = 520 + a * 3
    with Pen((250, 200, 800, 900)).on(img) as p:
        p.poly([(440, 880), (600, 880), (560, 640), (480, 640)], (70, 74, 86), 5); p.ell((x - 170, 300, x + 170, 640), "#8fb8a8", 6); p.ell((x - 130, 340, x + 130, 600), None, 3, shade("#8fb8a8", .7)); p.text(x, 470, "1 = 1 ?", 60, "sans-bold", shade("#8fb8a8", .4), "mm")
        p.rotate(a, 520, 640)
    plate(img, 1300, 300, [SM("DEPOSITS, AT FIRST:", CREAM, 4, 30), SM("“STABLE COINS”", "#8fb8a8", 5, 44)], P("g6", "stable", lead=.6)(T))
    plate(img, 1300, 590, [SF("“a topic of significant concern”", 46)], P("g6", "significant", lead=.7)(T), pad=26); source(img, "the paper, Section 7, on the stability of stable coins", pop(t, .8), x=1300, y=720)


def s_design(img, t, T, D):
    img.paste(blueprint()); plate(img, 960, 190, [("THIS IS A DESIGN", 84, "old", CREAM)], P("g7", "design", lead=.5)(T), bg=(14, 28, 52), border=(200, 222, 246), pad=30)


def s_risk(img, t, T, D):
    img.paste(flat(blur=10, dim=.5)); soft(img, MIRA, 520, 1100, h=900, T=T, face=1, expr="worried", light=1)
    lv = lerp(.72, .22, ease((T - at("g8", "lost")) / 1.6)); pot(img, 1130, 900, 250, 330, level=lv); arrow(img, (1130, 420), (1130, 520), REDC, pop(T, at("g8", "lost")), 12, 28)
    plate(img, 1590, 400, [SM("MONEY IN ANY FUND", CREAM, 4, 32), SM("CAN BE LOST", REDC, 6, 44)], P("g8", "lost", lead=.7)(T)); plate(img, 1590, 660, [SM("CRYPTO ADDS RISKS", CREAM, 4, 32), SM("OF ITS OWN", CREAM, 4, 32)], P("g8", "crypto")(T))
    source(img, "a general caution added by this film · not financial advice", pop(t, .8), x=1400, y=1010)


# ------------------------------------------------------------------ the close
def s_answer(img, t, T, D):
    img.paste(stage(cx=960, floor_y=900, spread=560)); door(img, 960, 900, 460, 660, .12 + .5 * ease(t / D), sign="A FUND FOR EVERYONE?")
    chibi(img, MIRA, 600, 1000, h=400, T=T, face=1, expr="smile"); plate(img, 1500, 420, [SM("AN ANSWER,", CREAM, 5, 38), SM("ON PAPER", AMB, 5, 46)], P("k1", "answer")(T))


PAN = ((340, "AN OPEN DOOR, A DAILY PRICE", "like a mutual fund", "k2", LEAF), (960, "A FEE TIED TO REAL GAINS", "like a hedge fund", "k3", GOLD), (1580, "ONE LINE ON THE WALL", "shared by everyone", "k4", MARKC))


def s_three(img, t, T, D):
    img.paste(ground("dawn"))
    for j, (x, s, sub, i, c) in enumerate(PAN):
        k = pop(T, S(i) - .1, .5)
        with Pen((x - 280, 150, x + 280, 760)).on(img) as p: p.rbox((x - 270, 160, x + 270, 750), 18, (22, 22, 30), 5, mix((70, 70, 80), c, k))
        if j == 0: door(img, x, 700, 240, 360, .25 + .6 * k, lit="#ffe2a8")
        elif j == 1: lv = .45 + .25 * k; pot(img, x, 710, 250, 330, level=lv, bands=[(.45, lv, LEAF), (lv - .07 * k, lv, REDC)])
        else:
            with Pen((x - 200, 260, x + 200, 720)).on(img) as p:
                p.rect((x - 170, 280, x + 170, 710), "#7a5040", 5); wy = 520 + 6 * math.sin(T * 1.6); p.rect((x - 167, wy, x + 167, 707), WATER, 0)
                if k > .01: p.line([(x - 186, 400), (x - 186 + 372 * ease(k), 400)], OUT, 12); p.line([(x - 186, 400), (x - 186 + 372 * ease(k), 400)], MARKC, 7)
                p.rect((x - 170, 280, x + 170, 710), None, 5)
        if k < .99: img.paste((6, 6, 10), (x - 272, 158, x + 272, 752), Image.new("L", (544, 594), int(170 * (1 - k))))
        plate(img, x, 850, [SM(s, c, 3, 28), IT(sub, 36, CREAM)], k, pad=16)


def s_end(img, t, T, D):
    img.paste(exterior(sky="dawn", hills=2, trees="round", n_trees=4, sun=(1300, 700), horizon=850, clouds=3)); door(img, 1300, 850, 200, 300, .7, lit="#ffe2a8"); chibi(img, MIRA, 520, 960, h=420, T=T, face=1, expr="smile")
    te = E("k5") - S("k5") + 1.0
    if t > te: end_card(img, "The Democratization of Wealth Management", t - te, D, sub="A DESIGN ON PAPER  ·  STILL TO BE TESTED IN THE REAL WORLD", size=84, dim=.36)
    else: plate(img, 960, 200, [SM("WHETHER IT WORKS IN THE REAL WORLD", CREAM, 5, 34), SM("IS STILL TO BE SHOWN", AMB, 5, 34)], P("k5", "whether", lead=.1)(T))


SRC = ("Source: Ravi Kashyap, “The Democratization of Wealth Management: Hedged Mutual Fund Blockchain Protocol”, Research in International Business and Finance, "
       "July 2024, 102487. The film follows Sections 2 to 8 of the paper and its end-notes 9, 10 and 14. The dollar figures (10,000, 14,000, 4,000, 12,000) are the paper’s "
       "own example in Section 2.2. Background that is not from the paper: US Securities and Exchange Commission, Investor.gov, “Hedge Funds” (who may invest).")


def s_sources(img, t, T, D):
    img.paste(backdrop("#141a2c", "#040508")); k = ease(t / .6)
    text(img, 960, 120, "THE DEMOCRATIZATION OF WEALTH MANAGEMENT", 60, "old", CREAM, alpha=k)
    for i, l in enumerate(wrap(SRC, 32, "serif", 1600)): text(img, 960, 240 + i * 50, l, 32, "serif", CREAM, alpha=ease((t - .3) / .6))
    text(img, 960, 640, "NOT FINANCIAL ADVICE", 46, "sans-bold", AMB, "mm", 8, alpha=ease((t - .6) / .6))
    text(img, 960, 720, "This is a proposed design in a research paper, not a product. Investments, including those on blockchains, can lose money.", 31, "serif-italic", AMB, alpha=ease((t - .6) / .6))
    text(img, 960, 790, "The charts and the wall are drawings, not data. The paper’s tables and formulas are not reproduced here.", 30, "serif-italic", GREY, alpha=ease((t - .8) / .6))
    text(img, 960, 840, "Mira, Leo and every other figure are invented; no real person is drawn. No organisation is endorsed; no logo is shown.", 30, "serif-italic", GREY, alpha=ease((t - 1.0) / .6))
    text(img, 960, 890, "What the film says, section by section, is in the story’s research.md.", 30, "serif-italic", GREY, alpha=ease((t - 1.0) / .6))


SHOTS = [
    shot(0, s_saving, cam="in", grade="warm", tag="MIRA’S FLAT · LATE EVENING"),
    shot(S("o2") - .3, s_finds, cam=cam(1.0, 1.05), grade="night"),
    shot(S("o3") - .3, s_form, cam="in", grade="warm"),
    shot(S("o4") - .3, s_declined, cam=cam(1.0, 1.06, 0, 0, 40, 10), grade="warm"),
    shot(S("o5") - .3, s_door, cam="in", grade="tension"),
    shot(E("o5") + 1.0, s_title, cam="still", grade="neutral", trans="black", vig=.4),
    shot(S("p1") - .3, s_credit, cam="still", grade="neutral", trans="dissolve"),

    shot(C("a1"), card("I", "Two Kinds of Fund", "tower"), cam="still", grade="card", trans="black"),
    shot(N("a1"), s_pot, cam="in", grade="neutral", trans="black"),
    shot(S("a2") - .3, s_mutual, cam="right", grade="dawn", tag="OPEN TO EVERYONE"),
    shot(S("a3") - .3, s_daily, cam="still", grade="neutral"),
    shot(S("a4") - .3, s_mgmt, cam="still", grade="neutral"),
    shot(S("a5") - .3, s_hedge, cam="in", grade="night", tag="BY INVITATION"),
    shot(S("a6") - .3, s_perf, cam="still", grade="neutral"),
    shot(S("a7") - .3, s_rules, cam=cam(1.0, 1.04), grade="tension"),
    shot(S("a8") - .3, s_locked, cam="still", grade="neutral"),
    shot(S("a9") - .3, s_two, cam=cam(1.0, 1.04), grade="warm"),

    shot(C("b1"), card("II", "The Line on the Wall", "wave"), cam="still", grade="card", trans="black"),
    shot(N("b1"), s_safeguard, cam="in", grade="warm", trans="black"),
    shot(S("b2") - .3, s_flood, cam="still", grade="storm", tag="AFTER THE FLOOD"),
    shot(S("b3") - .3, s_tank_in, cam="still", grade="neutral", tag="THE PAPER’S EXAMPLE · SECTION 2.2"),
    shot(S("b5") - .3, s_tank_grow, cam=cam(1.0, 1.03, 0, 0, 0, -20), grade="neutral"),
    shot(S("b6") - .3, s_tank_profit, cam="still", grade="neutral"),
    shot(S("b7") - .3, s_hwm, cam="still", grade="neutral"),
    shot(S("b8") - .3, s_tank_fall, cam="still", grade="neutral"),
    shot(S("b9") - .3, s_tank_nofee, cam=cam(1.0, 1.03), grade="neutral"),
    shot(S("b10") - .3, s_twice, cam="in", grade="warm"),

    shot(C("c1"), card("III", "Why It Is Hard", "gear"), cam="still", grade="card", trans="black"),
    shot(N("c1"), s_one, cam="still", grade="neutral", trans="black"),
    shot(S("c2") - .3, s_arrive, cam="still", grade="neutral"),
    shot(S("c3") - .3, s_onemark, cam=cam(1.0, 1.03), grade="neutral"),
    shot(S("c4") - .3, s_leo, cam="still", grade="neutral"),
    shot(S("c5") - .3, s_leo, cam=cam(1.03, 1.08, 30, 0, 60, -10), grade="neutral"),
    shot(S("c6") - .3, s_rulers, cam="still", grade="neutral"),
    shot(S("c7") - .3, s_accountant, cam="in", grade="warm", tag="A HEDGE FUND’S BACK OFFICE"),
    shot(S("c8") - .3, s_everyday, cam="still", grade="neutral"),

    shot(C("d1"), card("IV", "A Book Everyone Can Read", "star"), cam="still", grade="card", trans="black"),
    shot(N("d1"), s_chain, cam="in", grade="neutral", trans="black"),
    shot(S("d2") - .3, s_book, cam="still", grade="neutral"),
    shot(S("d3") - .3, s_contract, cam="still", grade="neutral"),
    shot(S("d4") - .3, s_open, cam="in", grade="dawn"),
    shot(S("d5") - .3, s_catch, cam="still", grade="neutral"),
    shot(S("d7") - .3, s_impossible, cam=cam(1.0, 1.04), grade="neutral"),

    shot(C("e1"), card("V", "One Average for Everyone", "bolt"), cam="still", grade="card", trans="black"),
    shot(N("e1"), s_idea, cam="still", grade="neutral", trans="black"),
    shot(S("e3") - .3, s_keep, cam="still", grade="neutral"),
    shot(S("e4") - .3, s_avg, cam="still", grade="neutral"),
    shot(S("e5") - .3, s_pays, cam="still", grade="neutral"),
    shot(S("e7") - .3, s_leo2, cam=cam(1.0, 1.04, 0, 0, 30, 0), grade="neutral"),
    shot(S("e8") - .3, s_few, cam="still", grade="neutral"),
    shot(S("e9") - .3, s_match, cam="still", grade="neutral"),
    shot(S("e10") - .3, s_blind, cam="still", grade="neutral"),
    shot(S("e11") - .3, s_full, cam="still", grade="neutral"),

    shot(C("f1"), card("VI", "The Daily Routine", "sun"), cam="still", grade="card", trans="black"),
    shot(N("f1"), s_seven, cam="still", grade="neutral", trans="black"),
    shot(S("f2") - .3, s_price, cam="still", grade="neutral"),
    shot(S("f3") - .3, s_feetok, cam="still", grade="neutral"),
    shot(S("f4") - .3, s_doors, cam="still", grade="neutral"),
    shot(S("f5") - .3, s_queue, cam="right", grade="dawn"),
    shot(S("f6") - .3, s_prorata, cam="still", grade="neutral"),
    shot(S("f7") - .3, s_prorata, cam=cam(1.015, 1.04), grade="neutral"),
    shot(S("f8") - .3, s_treasury, cam="still", grade="neutral"),

    shot(C("g1"), card("VII", "What It Shows, and What It Does Not", "flame"), cam="still", grade="card", trans="black"),
    shot(N("g1"), s_tables, cam="in", grade="warm", trans="black"),
    shot(S("g3") - .3, s_onpaper, cam="still", grade="warm"),
    shot(S("g4") - .3, limits("g4"), cam=cam(1.0, 1.04), grade="warm"),
    shot(S("g5") - .3, limits("g5"), cam=cam(1.04, 1.0), grade="warm"),
    shot(S("g6") - .3, s_stable, cam="still", grade="neutral"),
    shot(S("g7") - .3, s_design, cam="in", grade="neutral"),
    shot(S("g8") - .3, s_risk, cam=cam(1.0, 1.04), grade="night"),

    shot(C("k1"), card("", "On Paper", "sun"), cam="still", grade="card", trans="black"),
    shot(N("k1"), s_answer, cam="in", grade="tension", trans="black"),
    shot(S("k2") - .3, s_three, cam=cam(1.0, 1.02), grade="neutral"),
    shot(S("k3") - .2, s_three, cam=cam(1.02, 1.035), grade="neutral"),
    shot(S("k4") - .2, s_three, cam=cam(1.035, 1.05), grade="neutral"),
    shot(S("k5") - .3, s_end, cam="in", grade="dawn", trans="dissolve"),
    shot(E("k5") + 7.0, s_sources, cam="still", grade="card", trans="black"),
]

if __name__ == "__main__":
    run_shots(SHOTS, cast=sheet)
