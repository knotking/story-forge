"""One Autumn in the Life of an Index Fund. One draw function per shot; every start comes from the narration (S, E, Wd in kit.py
look a line up by its id in script.json). Every figure on screen is from ../research.md: change the two together.
Walt is invented. No real person is drawn or named; companies and institutions appear as plain text only."""
from da2 import *
import sfkit
from sfkit import DUR
from cast import *
from kit import *

RIM = "#f2b04a"


def card(numeral, title, emblem):
    def s_card(img, t, T, D): chapter_card(img, t, D, numeral, title, emblem, fade=.4)
    return s_card


# ------------------------------------------------------------------ the cold open: 20 November
def den(blur=0, dim=1.0, dark=.55):
    return room(wall="#5a6e72", pattern="stripes", floor="#4a3a34", rug="#6e3b34", window=("night", 1360), props=[("bookshelf", 470), ("lamp", 1640), ("picture", 820)], dark=dark, blur=blur, dim=dim)


def s_open(img, t, T, D):
    img.paste(den(7, .8)); bust(img, WALT, 820, 1090, T=T, expr="worried", face=1, light=1)


@static
def statement_desk():
    im = tabletop().copy(); place(im, envelope("Walt"), 1420, 300, -8); place(im, coin(44, mark="1"), 1180, 620, 0); place(im, coin(40, mark="1"), 1262, 668, 0)
    place(im, statement(), 640, 500, 5, scale=1.0)
    return im


def s_statement(img, t, T, D):
    img.paste(statement_desk())
    plate(img, 1420, 760, [SM("WALT'S INDEX FUND"), SF("The statement, 20 November 2026", 34)], pop(t, .5))


def s_slam_open(img, t, T, D):
    img.paste(stage(cx=400)); chibi(img, WALT, 400, 880, h=330, T=T, expr="sad", arms="down", sil=RIM)
    t0 = Wd("o3", "eleven"); plate(img, 1230, 215, [SM("AN S&P 500 INDEX FUND  ·  ABOUT", CREAM, 4, 30)], pop(T, t0 - .5), bg=None)
    slam(img, MINUS + "11.6%", T - t0, color=DOWN, size=290, y=430, x=1230)
    plate(img, 1230, 660, [SM("FROM ITS 6 OCTOBER RECORD", CREAM, 5, 34), SM("TO 20 NOVEMBER 2026", GREY, 5, 28)], pop(T, t0 + .5), bg=None)


def s_title(img, t, T, D):
    img.paste(backdrop(glow_at=(960, 420)))
    big(img, 960, 290, "ONE AUTUMN", 200, CREAM, pop(t, .1)); big(img, 960, 480, "IN THE LIFE OF AN INDEX FUND", 88, GOLD, pop(t, .5))
    plate(img, 960, 640, [SM("THE FINANCIAL SHOCKS OF OCTOBER TO DECEMBER 2026", CREAM, 5, 32)], pop(t, 1.0), bg=None)
    plate(img, 960, 780, [SM("THE FACTS AS OF 7 DECEMBER 2026", GOLD, 5, 36)], pop(T, Wd("o4", "december") - .2))


# ------------------------------------------------------------------ I. The Summit
def s_home(img, t, T, D):
    img.paste(room(pattern="diamond", window=("night", 960), props=[("bookshelf", 430), ("armchair", 1380), ("lamp", 1560), ("picture", 1250)]))
    chibi(img, WALT, 880, 905, h=380, T=T, expr="smile", arms="hips")
    plate(img, 960, 190, [SF("A saver, not a trader", 46)], pop(T, Wd("a1", "saver") - .1))


@static
def jar_desk():
    im = tabletop().copy(); place(im, jar(), 620, 540, 0, scale=1.55)
    for x, y in ((240, 760), (300, 810), (980, 800)): place(im, coin(44, mark="1"), x, y, 0)
    return im


def s_jar(img, t, T, D):
    img.paste(jar_desk())
    for i in range(6):                                                                   # one coin a "month" drops into the jar
        tt = (t - .4 - i * .62) / .5
        if 0 < tt < 1: put(img, coin(40, mark="1"), 620 + (i % 3 - 1) * 26, lerp(70, 250, tt * tt))
    plate(img, 1370, 420, [SM("EVERY MONTH", GOLD), SF("a little money", 52), SF("into one index fund", 52)], pop(t, .5))


@static
def list_desk():
    im = tabletop(light=(1100, 380)).copy(); place(im, company_list(), 560, 500, -4, scale=.92)
    return im


def s_list(img, t, T, D):
    img.paste(list_desk())
    plate(img, 1370, 330, [SM("AN INDEX", GOLD), SF("a list of companies", 54)], pop(T, S("a3") + .4))
    plate(img, 1370, 640, [SM("THE ONE IN THIS STORY"), BG("S&P 500", GOLD, 150)], pop(T, Wd("a4", "s") - .15))


def s_fund(img, t, T, D):
    img.paste(backdrop(glow_at=(960, 560))); k = ease(t / (D * .62)); n = int(k * 500); x0, y0, s = 385, 300, 46
    plate(img, 960, 170, [SM("AN INDEX FUND", GOLD), SF("holds every company on the list", 46)], pop(t, .3), bg=None)
    with Pen((x0 - 40, y0 - 40, x0 + 25 * s + 40, y0 + 12 * s + 60)).on(img) as p:
        p.rbox((x0 - 26, y0 - 26, x0 + 25 * s + 22, y0 + 12 * s + 40), 18, (20, 24, 32), 5, (150, 138, 112))
        for i in range(n):                                                               # 500 squares in 20 rows of 25, squeezed to fit
            cx = x0 + (i % 25) * s; cy = y0 + (i // 25) * (s * .62); p.rect((cx + 5, cy + 4, cx + s - 5, cy + s * .62 - 4), mix("#6a7890", GOLD, .25 + .5 * rnd(i)), 2)


def s_record(img, t, T, D):
    img.paste(corkboard()); chart(img, 0, T=T)
    pinned(img, note("6 OCTOBER 2026", ["The S&P 500 sets its record close."], w=500, size=40), 1570, 330, 3, pop(t, .4))
    stamp(img, 1570, 640, "RECORD", T, Wd("a6", "record"), 84, (46, 110, 66), -8)


# ------------------------------------------------------------------ II. Borrowing Costs and Oil
def arrow(img, x0, x1, y, color, k=1.0, w=12):
    if k <= .01: return
    xe = lerp(x0, x1, ease(k)); d = 1 if x1 > x0 else -1
    with Pen((min(x0, x1) - 50, y - 50, max(x0, x1) + 50, y + 50)).on(img) as p:
        p.line([(x0, y), (xe - d * 20, y)], OUT, w + 8); p.poly([(xe, y), (xe - d * 46, y - 30), (xe - d * 46, y + 30)], color, 5); p.line([(x0, y), (xe - d * 40, y)], color, w)


def s_yield_def(img, t, T, D):
    img.paste(backdrop("#1c1a22", "#060506", glow_at=(960, 600), glow_c="#4a3a22"))
    with Pen((0, 800, W, 830)).on(img) as p: p.line([(200, 812), (1720, 812)], (90, 80, 66), 5)
    figure(img, 430, 810, 430, "stand", face=1, T=T, rim=RIM); figure(img, 1490, 810, 430, "stand", face=-1, T=T + 1.1, rim=RIM)
    plate(img, 430, 872, [SM("A LENDER")], pop(t, .2)); plate(img, 1490, 872, [SM("A BORROWER")], pop(t, .2))
    arrow(img, 600, 1320, 470, GREY, (t - .3) / .8); plate(img, 960, 400, [SM("A LOAN")], pop(t, .6), bg=None)
    t0 = Wd("b2", "interest") - .2; arrow(img, 1320, 600, 640, GOLD, (T - t0) / .8)
    plate(img, 960, 560, [SM("INTEREST", GOLD, 4, 30)], pop(T, t0 + .2), bg=None)
    plate(img, 960, 210, [("YIELD", 110, "old", GOLD), SF("the interest a borrower pays", 44)], pop(T, t0 + .5), bg=None)


@static
def yield_desk():
    im = tabletop().copy()
    place(im, newspaper("MARKET NOTES", "10-YEAR TREASURY YIELD REACHES 5.364%", "The highest since 2002", "7 OCTOBER 2026", w=700, h=900), 540, 500, 6, scale=.9)
    return im


def s_yield(img, t, T, D):
    img.paste(yield_desk())
    plate(img, 1400, 400, [SM("10-YEAR US TREASURY YIELD", CREAM, 3, 26), SM("7 OCTOBER 2026", GOLD, 3, 26), BG("5.36%", GOLD, 180), SM("(5.364%)", GREY, 3, 24)], pop(T, Wd("b3", "five") - .2))
    stamp(img, 1400, 760, "HIGHEST SINCE 2002", T, Wd("b4", "highest"), 50, RED, -5)


def s_oil(img, t, T, D):
    img.paste(backdrop("#2a1c12", "#070505", glow_at=(480, 640), glow_c="#8a4a1a"))
    with Pen((60, 790, 940, 830)).on(img) as p: p.line([(80, 808), (900, 808)], (110, 84, 56), 6)
    put(img, barrel(330, "#4a4038"), 470, 760, "mb"); put(img, barrel(360), 290, 810, "mb"); put(img, barrel(360, "#5a3a30"), 650, 810, "mb")
    t0 = Wd("b6", "one") - .2
    plate(img, 1330, 400, [SM("US CRUDE OIL (WTI)", CREAM, 3, 28), SM("LATE OCTOBER 2026", GOLD, 3, 26), BG("$104", GOLD, 230), SM("A BARREL", CREAM, 6, 30), SM("BRENT CRUDE: $112 A BARREL", GREY, 3, 24)], pop(T, t0))


# ------------------------------------------------------------------ III. The Results
def s_floor(img, t, T, D):
    img.paste(trading_floor()); crowd(img, 1090, n=13, h=240, seed=4, rim="#c8d4f0", T=T, hats=False)
    plate(img, 960, 340, [SM("30 OCTOBER 2026", GOLD, 5, 30), SF("Results from big technology", 54), SF("companies disappoint", 54)], pop(T, Wd("c1", "results") - .2))


@static
def results_desk():
    im = tabletop().copy(); place(im, folder("CASE 03: RESULTS"), 400, 520, -6, scale=.95)
    return im


def s_results(img, t, T, D):
    img.paste(results_desk())
    pinned(img, note("ALPHABET  ·  30 OCT 2026", ["Its worst day in more than 20 years."], w=640, size=46, pinned=False), 1310, 300, 3, pop(t, .25))
    pinned(img, note("AMAZON", ["Missed on earnings."], w=430, size=34, pinned=False), 1090, 660, -4, pop(t, 1.3))
    pinned(img, note("INTEL", ["Its outlook fell short."], w=430, size=34, pinned=False), 1580, 690, 5, pop(t, 1.9))


def s_oct30(img, t, T, D):
    img.paste(corkboard()); chart(img, lerp(0, D_OCT30 - 1, ease(t / 1.6)) + ease((T - Wd("c4", "fell")) / .5), T=T)
    plate(img, 1570, 330, [SM("S&P 500  ·  30 OCT 2026", CREAM, 3, 25), SM("ABOUT", GOLD, 6, 30), BG(MINUS + "2%", DOWN, 170)], pop(T, Wd("c4", "about") - .2))


# ------------------------------------------------------------------ IV. The Fifth of November
@static
def vote_desk():
    im = tabletop(light=(900, 380)).copy(); place(im, ballot_box(), 470, 500, 0, scale=1.5)
    return im


def s_vote(img, t, T, D):
    img.paste(vote_desk())
    plate(img, 1340, 320, [SM("3 NOVEMBER 2026", GOLD, 5, 30), SF("The midterm elections", 56)], pop(t, .4))
    pinned(img, note("THE RESULT", ["Democrats won."], w=460, size=50, pinned=False), 1340, 640, -3, pop(T, S("d2") + .1))


@static
def data_hall():
    """Racks down an aisle; the far rows are only dashed outlines: a build-out that may come more slowly."""
    im = vgrad([(0, "#070a10"), (.6, "#0d141c"), (1, "#05070a")]).copy(); p = Pen((0, 0, W, H)); R = random.Random(11)
    p.rect((0, 800, W, H), "#0a0e14", 0); p.line([(0, 800), (W, 800)], OUT, 4)
    for i in range(9):
        x = 110 + i * 195; built = i < 5; top = 430
        if built:
            p.rect((x, top, x + 150, 800), "#161e28", 4)
            for r in range(9):
                y = top + 22 + r * 40; p.rect((x + 12, y, x + 138, y + 26), "#0c1218", 2)
                for j in range(4):
                    if R.random() < .75: p.ell((x + 24 + j * 28, y + 8, x + 34 + j * 28, y + 18), "#f2c45a" if R.random() < .3 else "#cfe0f0", 0)
        else:
            for a, b in (((x, top), (x + 150, top)), ((x + 150, top), (x + 150, 800)), ((x, top), (x, 800))):
                n = 12
                for q in range(0, n, 2): p.line([(lerp(a[0], b[0], q / n), lerp(a[1], b[1], q / n)), (lerp(a[0], b[0], (q + 1) / n), lerp(a[1], b[1], (q + 1) / n))], (96, 110, 130), 3.5)
    sp = p.image(); im.paste(sp, (0, 0), sp); glow(im, 560, 600, 700, "#4a6a8a", .3)
    return im


def s_datahall(img, t, T, D):
    img.paste(data_hall())
    plate(img, 960, 240, [SM("WHAT INVESTORS FEARED", GOLD, 5, 30), SF("A slower build-out of AI data centers", 52)], pop(t, .15))


def s_nov5(img, t, T, D):
    img.paste(corkboard()); chart(img, lerp(D_OCT30, D_NOV5 - 1, ease(t / 1.2)) + ease((T - Wd("d3", "index") + .7) / .6), T=T)
    plate(img, 1570, 330, [SM("5 NOVEMBER 2026", GOLD, 5, 30), SF("Two days after", 46), SF("the elections", 46)], pop(T, Wd("d3", "november") - .2))


def s_slam44(img, t, T, D):
    img.paste(trading_floor(red=.93, seed=5, blur=5, dim=.5)); crowd(img, 1090, n=13, h=240, seed=6, rim=DOWN, T=T, hats=False)
    slam(img, MINUS + "4.4%", T - Wd("d3", "four") + .1, color=DOWN, size=380, y=400)
    plate(img, 960, 700, [SM("S&P 500  ·  5 NOVEMBER 2026", CREAM, 5, 36)], pop(t, .5), bg=None)


def s_worst(img, t, T, D):
    img.paste(den(7, .75)); bust(img, WALT, 600, 1090, T=T, expr="worried", face=1, light=1)
    plate(img, 1370, 420, [SM("S&P 500  ·  5 NOVEMBER 2026", GOLD, 3, 26), SF("Its worst day", 62), SF("since April 2025", 62)], pop(T, Wd("d4", "worst") - .2))


# ------------------------------------------------------------------ V. A Resignation (an empty chair; nobody is drawn)
def s_chair(img, t, T, D):
    img.paste(stage(cx=1330)); put(img, office_chair(), 1330, 880, "mb")
    plate(img, 600, 430, [SM("NVIDIA  ·  12 NOVEMBER 2026", GOLD, 4, 30), SF("The chief executive", 60), SF("resigns", 60)], pop(t, .5))


def s_reinstated(img, t, T, D):
    img.paste(stage(cx=1330)); put(img, office_chair(), 1330, 880, "mb"); crowd(img, 1090, n=8, h=250, seed=9, rim="#ffe2a8", T=T, hats=False, x0=820, x1=1900)
    plate(img, 600, 400, [SM("NVIDIA  ·  23 NOVEMBER 2026", GOLD, 4, 30), SF("The board reinstates", 56), SF("the chief executive", 56)], pop(t, .4))
    stamp(img, 600, 690, "REINSTATED", T, Wd("e2", "reinstated"), 64, (86, 170, 110), -7)


# ------------------------------------------------------------------ VI. The Low
def s_low(img, t, T, D):
    img.paste(corkboard()); chart(img, lerp(D_NOV5, D_LOW - 1, ease(t / 1.8)) + ease((T - Wd("f2", "fell")) / .6), T=T)
    plate(img, 1570, 320, [SM("S&P 500  ·  20 NOV 2026", CREAM, 3, 25), BG(MINUS + "3.7%", DOWN, 140), SM("THAT DAY", CREAM, 6, 26)], pop(T, Wd("f2", "three") - .2))
    plate(img, 1570, 690, [SM("THE CLOSE", GOLD, 6, 26), BG("6,910.39", CREAM, 104)], pop(T, Wd("f2", "six") - .2))


def s_slam116(img, t, T, D):
    img.paste(trading_floor(red=.96, seed=8, blur=6, dim=.42)); crowd(img, 1090, n=13, h=240, seed=2, rim=DOWN, T=T, hats=False)
    slam(img, MINUS + "11.6%", T - Wd("f3", "eleven") + .1, color=DOWN, size=340, y=400)
    plate(img, 960, 700, [SM("BELOW THE 6 OCTOBER RECORD CLOSE", CREAM, 5, 36), SM("S&P 500  ·  20 NOVEMBER 2026", GREY, 5, 28)], pop(T, Wd("f3", "below") - .2), bg=None)


@static
def correction_desk():
    im = tabletop().copy(); place(im, note("A NAME FOR IT", ["Correction:", "a fall of 10% or more."], w=780, size=66, pinned=False), 600, 400, -4)
    return im


def s_correction(img, t, T, D):
    img.paste(correction_desk()); x0, x1, y = 1180, 1700, 520
    with Pen((1120, 300, 1860, 760)).on(img) as p:                                        # a scale from the record down, with the 10% line
        p.rbox((1130, 310, 1850, 750), 14, (14, 12, 13), 4, (120, 108, 88)); p.text(1490, 362, "FROM THE RECORD", 26, "sans-bold", CREAM, "mm", 5)
        p.rbox((x0, y - 26, x1, y + 26), 8, (44, 40, 40), 4); k = ease(t / 1.6); xe = x0 + (x1 - x0) * 11.6 / 13.0 * k
        p.rbox((x0 + 5, y - 21, max(x0 + 12, xe), y + 21), 5, DOWN, 0); xt = x0 + (x1 - x0) * 10 / 13.0
        p.line([(xt, y - 60), (xt, y + 60)], GOLD, 6); p.text(xt, y - 86, MINUS + "10%", 40, "sans-bold", GOLD, "mm"); p.text(x0, y - 86, "0", 34, "sans-bold", CREAM, "mm")
        if k > .95: p.text(x0 + (x1 - x0) * 11.6 / 13.0, y + 100, MINUS + "11.6%", 52, "sans-bold", DOWN, "mm"); p.text(1490, y + 170, "20 NOVEMBER 2026", 26, "sans-bold", GREY, "mm", 5)
    stamp(img, 620, 740, "CORRECTION", T, Wd("f4", "correction"), 84, RED, -6)


# ------------------------------------------------------------------ VII. A Bank and a Jobs Number
def s_bank(img, t, T, D):
    img.paste(night_city()); put(img, columned(940, 600, sign="BANK", lit="#2a2e3a"), 960, 812, "mb"); glow(img, 960, 520, 620, "#3a4a7a", .35)
    plate(img, 960, 170, [SM("LATE NOVEMBER 2026", GOLD, 5, 30), SF("A bank fails", 56)], pop(T, Wd("g1", "bank") - .2))
    stamp(img, 960, 590, "FAILED", T, Wd("g1", "failed"), 110, RED, -8)
    plate(img, 960, 872, [SF("United Fidelity Bank", 54)], pop(T, Wd("g1", "united") - .2))


@static
def bank_desk():
    im = tabletop().copy(); place(im, folder("CASE 07: A BANK"), 400, 520, -6, scale=.95)
    return im


def s_bankfile(img, t, T, D):
    img.paste(bank_desk())
    pinned(img, note("FAILED  ·  LATE NOVEMBER 2026", ["United Fidelity Bank"], w=640, size=52, pinned=False), 1330, 230, 2, pop(t, .15))
    plate(img, 1330, 500, [SM("ASSETS", CREAM, 6, 26), SM("JUST UNDER", GOLD, 6, 30), BG("$6 BILLION", GOLD, 110)], pop(T, Wd("g1", "six") - .3))
    pinned(img, note("", ["First Citizens took it over. The largest US bank failure in more than two and a half years."], w=640, size=32, pinned=False), 1330, 800, -2, pop(T, E("g1") - .3))


def s_jobs(img, t, T, D):
    img.paste(backdrop("#161a22", "#050506", glow_at=(960, 420), glow_c="#3a3040")); crowd(img, 1090, n=15, h=250, seed=12, rim="#8a94b0", T=T, hats=False)
    plate(img, 960, 170, [SM("THE JOBS NUMBER", GOLD, 6, 34)], pop(t, .4), bg=None)
    slam(img, MINUS + "6,000", T - Wd("g3", "six") + .1, color=DOWN, size=330, y=430)
    plate(img, 960, 710, [SM("JOBS  ·  THE US ECONOMY  ·  NOVEMBER 2026", CREAM, 5, 34)], pop(T, Wd("g3", "jobs", 1) - .3), bg=None)


# ------------------------------------------------------------------ VIII. December Fourth
@static
def filing_desk():
    im = tabletop().copy()
    place(im, letter(("Quarterly report", "(Form 10-Q)", "to be filed late."), title="NOTICE OF LATE FILING", hand=False, small=7), 560, 520, -5, scale=.98); place(im, chip(250), 1090, 250, 10)
    return im


def s_filing(img, t, T, D):
    img.paste(filing_desk())
    plate(img, 1420, 560, [SM("NVIDIA  ·  4 DECEMBER 2026", GOLD, 4, 28), SF("Its quarterly report", 50), SF("(the 10-Q) will be late", 50)], pop(t, .5))
    stamp(img, 590, 720, "LATE", T, Wd("h1", "late"), 120, RED, -9)


def s_weak(img, t, T, D):
    img.paste(corkboard())
    n1 = note("NVIDIA DISCLOSED  ·  4 DEC 2026", ["“Material weaknesses”", "in its internal controls over financial reporting."], w=760, size=46)
    n2 = note("NVIDIA SAID", ["This did not cause a misstatement of its earlier financial statements."], w=720, size=42, color="#e4eedb", head_color="#2e6e42")
    pinned(img, n1, 500, 420, -3, pop(T, S("h2") + .2)); k = pop(T, S("h3") + .2); pinned(img, n2, 1400, 560, 3, k)
    string(img, (490, 420 - n1.height / 2 + 18), (1408, 560 - n2.height / 2 + 18), (T - S("h3") - .3) / .6, sag=-46)


# ------------------------------------------------------------------ IX. The Bounce
def s_bounce(img, t, T, D):
    img.paste(corkboard()); chart(img, lerp(D_LOW, D_DEC4, ease((t - .3) / 2.6)), T=T)
    plate(img, 1570, 330, [SM("S&P 500", CREAM, 5, 28), SM("20 NOV TO 4 DEC 2026", GOLD, 3, 25), BG("+5.55%", UP, 132)], pop(T, Wd("i2", "five") - .2))


# ------------------------------------------------------------------ X. Still Ahead
def s_fed(img, t, T, D):
    img.paste(night_city(seed=9)); put(img, columned(1000, 620, sign="FEDERAL RESERVE"), 700, 812, "mb"); glow(img, 700, 560, 640, "#f2b04a", .2)
    t0 = Wd("j1", "december") - .2
    place(img, calendar_page("DEC", "8", 270, 310), 1450, 400, -4, alpha=pop(T, t0)); place(img, calendar_page("DEC", "9", 270, 310), 1720, 430, 5, alpha=pop(T, t0 + .5))
    plate(img, 1585, 690, [SM("THE FEDERAL RESERVE MEETS", CREAM, 3, 26), SM("8 AND 9 DECEMBER 2026", GOLD, 3, 26)], pop(T, t0 + .2))


def s_odds(img, t, T, D):
    img.paste(backdrop(glow_at=(960, 460), glow_c="#4a3a22")); t0 = Wd("j2", "ninety-four") - .2; k = ease((T - t0) / 1.4); x0, x1, y = 380, 1540, 640
    plate(img, 960, 180, [SM("WHAT MARKETS PRICED IN  ·  AS OF 7 DECEMBER 2026", CREAM, 4, 30)], pop(t, .3), bg=None)
    big(img, 960, 410, f"{94.9 * k:.1f}%" if k < 1 else "94.9%", 270, GOLD, pop(T, t0))
    with Pen((x0 - 10, y - 50, x1 + 10, y + 50)).on(img) as p:
        p.rbox((x0, y - 34, x1, y + 34), 10, (40, 38, 44), 4, (150, 138, 112)); p.rbox((x0 + 6, y - 28, x0 + 6 + (x1 - x0 - 12) * .949 * max(.01, k), y + 28), 6, GOLD, 0)
    plate(img, 960, 790, [SF("chance of a quarter-point rise in interest rates", 44), SM("AT THE 9 DECEMBER DECISION", GREY, 4, 26)], pop(T, Wd("j2", "chance") - .2), bg=None)


def s_unknown(img, t, T, D):
    img.paste(stage(cx=640)); place(img, calendar_page("DEC", "9", 330, 380), 640, 520, -3)
    t0 = Wd("j3", "not") - .3; slam(img, "?", T - t0, color=GOLD, size=420, y=440, x=1320)
    plate(img, 1320, 760, [SM("THE DECISION", CREAM, 6, 30), SM("NOT KNOWN WHEN THIS FILM WAS MADE", GOLD, 3, 26)], pop(T, t0 + .3))


# ------------------------------------------------------------------ XI. What It Did to an Index Fund
def s_question(img, t, T, D):
    img.paste(room(pattern="diamond", window=("night", 960), props=[("bookshelf", 430), ("armchair", 1380), ("lamp", 1560), ("picture", 1250)], blur=7, dim=.8))
    bust(img, WALT, 640, 1090, T=T, expr="neutral", face=1)
    plate(img, 1380, 420, [SF("What did all this do", 56), SF("to Walt's index fund?", 56, GOLD)], pop(t, .4))


BAR_A, BAR_B = (160, 300, 1760, 410), (160, 620, 1760, 730)


def s_weights(img, t, T, D):
    img.paste(backdrop(glow_at=(700, 400))); x0, x1 = BAR_A[0], BAR_A[2]
    text(img, x0, 250, "AN ORDINARY S&P 500 INDEX FUND: EACH COMPANY IN PROPORTION TO ITS SIZE", 30, "sans-bold", CREAM, "lm", 2, alpha=pop(T, S("k2") + .3))
    t3 = Wd("k3", "ten") - .2; weight_bar(img, BAR_A, "size", hi=pop(T, t3, .6))
    k3 = pop(T, Wd("k3", "thirty-seven") - .2); xe = x0 + (x1 - x0) * .37
    if pop(T, t3) > 0:
        with Pen((x0 - 10, 416, xe + 10, 450)).on(img) as p: p.line([(x0, 420), (x0, 438), (xe, 438), (xe, 420)], GOLD, 5)
    text(img, x0, 492, "THE TEN LARGEST", 34, "sans-bold", GOLD, "lm", 3, alpha=pop(T, t3)); big(img, x0 + 400, 492, "ABOUT 37%", 84, GOLD, k3, "old", anchor="lm")
    text(img, x1, 492, "S&P 500 fund SPY, holdings of 18 Nov 2026", 26, "serif-italic", GREY, "rm", alpha=k3)
    k4 = pop(T, S("k4") + .3)
    if k4 > 0:
        text(img, x0, 570, "AN EQUAL-WEIGHT FUND: THE SAME COMPANIES, EACH GIVEN THE SAME SHARE", 30, "sans-bold", CREAM, "lm", 2, alpha=k4)
        t5 = Wd("k5", "ten") - .2; fade_in(img, k4, lambda im: weight_bar(im, BAR_B, "equal", hi=pop(T, t5, .6))); k5 = pop(T, Wd("k5", "two") - .2); xe = x0 + (x1 - x0) * .027
        if pop(T, t5) > 0:
            with Pen((x0 - 10, 736, xe + 10, 770)).on(img) as p: p.line([(x0, 740), (x0, 758), (xe, 758), (xe, 740)], GOLD, 5)
        text(img, x0, 812, "THE TEN LARGEST", 34, "sans-bold", GOLD, "lm", 3, alpha=pop(T, t5)); big(img, x0 + 400, 812, "ABOUT 2.7%", 84, GOLD, k5, "old", anchor="lm")
        text(img, x1, 812, "Equal-weight S&P 500 fund RSP", 26, "serif-italic", GREY, "rm", alpha=k5)


def s_week(img, t, T, D):
    img.paste(backdrop("#1a1416", "#060505", glow_at=(960, 500), glow_c="#4a2222")); base = 330; u = 44
    plate(img, 960, 170, [SM("THE WORST WEEK  ·  THE WEEK TO 20 NOVEMBER 2026", CREAM, 4, 30)], pop(t, .3), bg=None)
    with Pen((280, base - 8, 1640, base + 8)).on(img) as p: p.line([(300, base), (1620, base)], CREAM, 5)
    ta = Wd("k6", "eight") - .25; tb = Wd("k6", "six", 1) - .25
    text(img, 620, base - 44, "THE ORDINARY FUND", 32, "sans-bold", CREAM, "mm", 3, alpha=pop(t, .5)); text(img, 1300, base - 44, "THE EQUAL-WEIGHT FUND", 32, "sans-bold", CREAM, "mm", 3, alpha=pop(T, Wd("k6", "equal-weight") - .3))
    column(img, 620, base, 8.6 * u, 230, DOWN, (T - ta) / .9); column(img, 1300, base, 6.2 * u, 230, "#d8884a", (T - tb) / .9)
    big(img, 620, base + 8.6 * u + 78, MINUS + "8.6%", 110, DOWN, pop(T, ta + .5), "old"); big(img, 1300, base + 6.2 * u + 78, MINUS + "6.2%", 110, "#e89a5a", pop(T, tb + .5), "old")


def s_balance(img, t, T, D):
    img.paste(corkboard())
    pinned(img, note("FOR BALANCE", ["Over the five years before this, the ordinary fund had beaten the equal-weight one."], w=980, size=58), 960, 480, -2, pop(t, .3))


def s_year(img, t, T, D):
    img.paste(backdrop("#121c18", "#050606", glow_at=(960, 560), glow_c="#22442e")); base = 770; u = 23
    plate(img, 960, 170, [SM("2026 SO FAR  ·  THE YEAR THROUGH 4 DECEMBER", CREAM, 4, 30)], pop(t, .3), bg=None)
    with Pen((380, base - 8, 1540, base + 8)).on(img) as p: p.line([(400, base), (1520, base)], CREAM, 5)
    ta = Wd("k8", "six") - .25; tb = Wd("k9", "sixteen") - .25
    text(img, 700, base + 52, "S&P 500", 36, "sans-bold", CREAM, "mm", 3, alpha=pop(t, .5)); text(img, 1220, base + 52, "THE EQUAL-WEIGHT FUND (RSP)", 32, "sans-bold", CREAM, "mm", 2, alpha=pop(T, S("k9") + .1))
    column(img, 700, base, 6.77 * u, 230, UP, (T - ta) / .9, down=False); column(img, 1220, base, 16.1 * u, 230, "#5fb0c8", (T - tb) / .9, down=False)
    big(img, 700, base - 6.77 * u - 76, "+6.77%", 110, UP, pop(T, ta + .5), "old"); big(img, 1220, base - 16.1 * u - 76, "+16.1%", 110, "#7fd0e8", pop(T, tb + .5), "old")


# ------------------------------------------------------------------ the close
def s_report(img, t, T, D):
    img.paste(room(pattern="diamond", window=("night", 960), props=[("bookshelf", 430), ("armchair", 1380), ("lamp", 1560), ("picture", 1250)]))
    chibi(img, WALT, 620, 905, h=380, T=T, expr="neutral", arms="hold", face=1)
    plate(img, 1290, 300, [SF("A report of what happened.", 50)], pop(T, Wd("z1", "report") - .2))
    plate(img, 1290, 440, [SF("Not advice.", 50, GOLD)], pop(T, Wd("z1", "advice") - .3)); plate(img, 1290, 580, [SF("Not a forecast.", 50, GOLD)], pop(T, Wd("z1", "forecast") - .3))


def s_end(img, t, T, D):
    img.paste(den(5, .9, dark=.7))
    end_card(img, "One autumn, in the long life of one index fund.", t, D, sub="FACTS AS OF 7 DECEMBER 2026  ·  NOT ADVICE", size=58)
    text(img, 960, 880, "Read for this film: CNBC, NBC News, Yahoo Finance, Halo Investing, Prime Capital Financial, CFO Dive, TheStreet Pro, 24/7 Wall St, FedSmith", 26, "serif-italic", CREAM, "mm", alpha=pop(t, 2.6, .8))


def C(prev): return E(prev) + .95                                # a chapter card starts just after the line before it
def A(nxt): return S(nxt) - .2                                   # ... and the chapter starts just before its first line


SHOTS = [
    shot(0, s_open, cam="in", grade="night", tag="20 NOVEMBER 2026"),
    shot(S("o2") - .3, s_statement, cam="left", grade="warm"),
    shot(S("o3") - .3, s_slam_open, cam="in", grade="tension"),
    shot(S("o4") - .3, s_title, cam="still", grade="neutral", trans="black", vig=.4),
    shot(C("o4"), card("I", "The Summit", "sun"), cam="still", grade="card", trans="black"),
    shot(A("a1"), s_home, cam="in", grade="warm", trans="black", tag="WALT · A SAVER"),
    shot(S("a2") - .3, s_jar, cam="right", grade="warm"),
    shot(S("a3") - .3, s_list, cam=cam(1.0, 1.03), grade="warm"),
    shot(S("a4") - .3, s_list, cam=cam(1.03, 1.06), grade="warm"),
    shot(S("a5") - .3, s_fund, cam="in", grade="neutral"),
    shot(S("a6") - .3, s_record, cam="in", grade="warm", tag="6 OCTOBER 2026"),
    shot(C("a6"), card("II", "Borrowing Costs and Oil", "flame"), cam="still", grade="card", trans="black"),
    shot(A("b2"), s_yield_def, cam="in", grade="neutral", trans="black"),
    shot(S("b3") - .3, s_yield, cam=cam(1.0, 1.035), grade="warm", tag="7 OCTOBER 2026"),
    shot(S("b4") - .3, s_yield, cam=cam(1.035, 1.06), grade="warm", tag="7 OCTOBER 2026"),
    shot(S("b6") - .3, s_oil, cam="in", grade="neutral", tag="LATE OCTOBER 2026"),
    shot(C("b6"), card("III", "The Results", "gear"), cam="still", grade="card", trans="black"),
    shot(A("c1"), s_floor, cam="in", grade="cold", trans="black", tag="30 OCTOBER 2026"),
    shot(S("c3") - .3, s_results, cam="left", grade="warm"),
    shot(S("c4") - .3, s_oct30, cam="in", grade="warm", tag="30 OCTOBER 2026"),
    shot(C("c4"), card("IV", "The Fifth of November", "bolt"), cam="still", grade="card", trans="black"),
    shot(A("d1"), s_vote, cam="right", grade="warm", trans="black", tag="3 NOVEMBER 2026"),
    shot(Wd("d2", "investors") - .3, s_datahall, cam="in", grade="cold"),
    shot(S("d3") - .3, s_nov5, cam="in", grade="warm", tag="5 NOVEMBER 2026"),
    shot(Wd("d3", "four") - .1, s_slam44, cam="in", grade="tension", trans="flash"),
    shot(S("d4") - .3, s_worst, cam="in", grade="night"),
    shot(C("d4"), card("V", "A Resignation", "tower"), cam="still", grade="card", trans="black"),
    shot(A("e1"), s_chair, cam="in", grade="tension", trans="black", tag="12 NOVEMBER 2026"),
    shot(S("e2") - .3, s_reinstated, cam="out", grade="tension", tag="23 NOVEMBER 2026"),
    shot(C("e2"), card("VI", "The Low", "wave"), cam="still", grade="card", trans="black"),
    shot(A("f2"), s_low, cam="in", grade="warm", trans="black", tag="20 NOVEMBER 2026"),
    shot(Wd("f3", "eleven") - .1, s_slam116, cam="in", grade="tension", trans="flash"),
    shot(S("f4") - .3, s_correction, cam="right", grade="warm"),
    shot(C("f4"), card("VII", "A Bank and a Jobs Number", "star"), cam="still", grade="card", trans="black"),
    shot(A("g1"), s_bank, cam="in", grade="night", trans="black", tag="LATE NOVEMBER 2026"),
    shot(Wd("g1", "with") - .3, s_bankfile, cam="left", grade="warm"),
    shot(S("g3") - .3, s_jobs, cam="in", grade="tension"),
    shot(C("g3"), card("VIII", "December Fourth", "bolt"), cam="still", grade="card", trans="black"),
    shot(A("h1"), s_filing, cam="right", grade="warm", trans="black", tag="4 DECEMBER 2026"),
    shot(S("h2") - .3, s_weak, cam=cam(1.0, 1.03), grade="warm"),
    shot(S("h3") - .3, s_weak, cam=cam(1.03, 1.055), grade="warm"),
    shot(C("h3"), card("IX", "The Bounce", "bird"), cam="still", grade="card", trans="black"),
    shot(A("i2"), s_bounce, cam="in", grade="warm", trans="black", tag="20 NOV TO 4 DEC 2026"),
    shot(C("i2"), card("X", "Still Ahead", "sun"), cam="still", grade="card", trans="black"),
    shot(A("j1"), s_fed, cam="in", grade="night", trans="black", tag="8 AND 9 DECEMBER 2026"),
    shot(S("j2") - .3, s_odds, cam="still", grade="neutral"),
    shot(S("j3") - .3, s_unknown, cam="in", grade="tension"),
    shot(C("j3"), card("XI", "What It Did to an Index Fund", "star"), cam="still", grade="card", trans="black"),
    shot(A("k1"), s_question, cam="in", grade="warm", trans="black"),
    shot(S("k2") - .3, s_weights, cam=cam(1.0, 1.02), grade="neutral"),
    shot(S("k4") - .3, s_weights, cam=cam(1.02, 1.04), grade="neutral"),
    shot(S("k6") - .3, s_week, cam="still", grade="neutral"),
    shot(S("k7") - .3, s_balance, cam="in", grade="warm"),
    shot(S("k8") - .3, s_year, cam=cam(1.0, 1.02), grade="neutral"),
    shot(S("k9") - .3, s_year, cam=cam(1.02, 1.04), grade="neutral"),
    shot(S("z1") - .5, s_report, cam="in", grade="warm", trans="dissolve"),
    shot(S("z2") - .4, s_end, cam="still", grade="night", trans="dissolve"),
]

if __name__ == "__main__":
    frame = run_shots(SHOTS, cast=sheet, argv="frame")                     # the engine's frame, then captions and the notice on top of it
    sfkit.run(lambda n: overlay(frame(n), n / FPS), dur=DUR, fps=FPS, size=(W, H), cast=sheet)
