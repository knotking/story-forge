"""For Whom the Bell (Curve) Tolls. One draw function per shot; every start comes from the narration (S, E, Wd in kit.py look a line up by
its id in script.json). Every claim and figure on screen is from ../research.md: change the two together.
Maya, Theo and the professor are invented. The paper's author appears as a name on a card. The grade trade is the paper's thought
experiment ("purely hypothetical"); the film says so and does not recommend it."""
import da2
from da2 import *
import sfkit
from sfkit import DUR
from cast import *
from kit import *
from pieces import *

da2.GRAIN = 0.0                                                             # no grain: with a light grain the silent video alone was 87 MB; this keeps the MP4 well under 100 MB

TITLE = "FOR WHOM THE BELL (CURVE) TOLLS"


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


def stamp(img, x, y, s, T, t0, size=70, color=RED, rot=-10):
    """A rubber stamp that lands at t0 with a small scale-pop."""
    t = T - t0
    if t < 0: return
    sc = 1 + 1.2 * (1 - ease(t / .16)); sp = stamp_mark(s, color, size).rotate(rot, resample=Image.BICUBIC, expand=True)
    if sc > 1.01: sp = sp.resize((int(sp.width * sc), int(sp.height * sc)), Image.BICUBIC)
    put(img, sp, x, y, "mm", alpha=clamp(t / .1))


def float_y(T, a=10, w=1.6, ph=0.0): return a * math.sin(T * w + ph)


# ------------------------------------------------------------------ the cold open: results day
def s_hall(img, t, T, D):
    img.paste(corridor())
    for i, (m, x) in enumerate(zip(MATES, (690, 830, 1090, 1240))): chibi(img, m, x, 880 + (i % 2) * 36, h=330, T=T + i, face=1 if x < 960 else -1, expr=("smile", "neutral", "smile", "worried")[i])
    x = lerp(1760, 1480, ease(t / (D * .8))); chibi(img, MAYA, x, 990, h=420, T=T, face=-1, walk=x > 1482, expr="worried")


def s_need(img, t, T, D):
    img.paste(corridor(blur=10, dim=.6)); calm(img, MAYA, 720, 1090, h=880, T=T, expr="worried", face=1)
    pinned(img, note("SCHOLARSHIP", ["Condition: keep a grade of B or above"], 540, size=42, head_size=30), 1400, 400, 4, pop(t, .25, .4)); tile(img, 1400, 760 + float_y(T), "B", 1.2, -5, P("o2", "b")(T))


def s_list(img, t, T, D):
    img.paste(corkboard(dim=.8)); sp = results_sheet(); y0 = 50; place(img, sp, 960, y0 + 490, 0, 1, 12)
    k = P("o3", "c", d=.7)(T); ry = y0 + ROW0 + 10 * ROWH + 15
    if k > .01:
        with Pen((560, ry - 50, 1360, ry + 50)).on(img) as p: p.arc((590, ry - 30, 1330, ry + 30), -90, -90 + 360 * ease(k), "#b3262e", 6)
    plate(img, 290, 380, [SM("NEEDED", GREY, 6, 30), ("B", 120, "serif-bold", B_C)], pop(t, .3, .4), pad=30); plate(img, 290, 700, [SM("GOT", GREY, 6, 30), ("C", 120, "serif-bold", C_C)], k, pad=30)
    tile(img, 1600, 540 + float_y(T), "C", 1.5, 7, k)


def s_runout(img, t, T, D):
    img.paste(ground("cold")); t0 = at("o4", "b"); t1 = E("o4") - .3
    for i in range(6):
        x = 300 + i * 200; chibi(img, MATES[i % 4], x, 900 + (i % 2) * 24, h=270, T=T + i, face=0, expr="smile", arms="up")
        tile(img, x, 400, "B", .95, (-3, 2, -2, 3, -1, 2)[i], pop(t, .1 + i * .06, .3)); stamp(img, x, 476, "TAKEN", T, lerp(t0, t1, i / 5), size=32, rot=-10)
    with Pen((1420, 300, 1580, 500)).on(img) as p: p.rbox((1430, 314, 1570, 486), 20, None, 4, (110, 116, 130))
    text(img, 1500, 400, "?", 90, "serif-bold", (110, 116, 130)); chibi(img, MAYA, 1610, 960, h=380, T=T, face=-1, expr="worried", arms="reach")
    plate(img, 800, 180, [SM("THE B GRADES: ALL TAKEN", CREAM, 6, 40)], pop(T, t1 - .2, .4))


def s_how(img, t, T, D):
    img.paste(corridor(blur=14, dim=.4)); calm(img, MAYA, 800, 1100, h=920, T=T, expr="sad", face=1); slam(img, "?", T - at("o5", "run"), size=420, y=470, color=AMB, x=1450)


@static
def title_base():
    flat = (16, 18, 28); a = Image.new("RGB", (W, H), flat); bell(a, {g: 1 for g in GRADE_C}, 1, 1.0, 0, 1.0)
    crop = a.crop((BX0 - 30, BTOP - 30, BX1 + 30, BBASE + 160)); s = .66; crop = crop.resize((int(crop.width * s), int(crop.height * s)), Image.LANCZOS)
    im = Image.new("RGB", (W, H), flat); im.paste(crop, (960 - crop.width // 2, 440)); glow(im, 960, 700, 900, "#3a4a8a", .35); return im


def s_title(img, t, T, D):
    img.paste(title_base()); k = ease(t / .5); size = 112
    while text_w(TITLE, size, "old") > 1720: size -= 4
    big(img, 960, 170, TITLE, size, CREAM, k)
    plate(img, 960, 300, [IT("what if you could trade your grade?", 60, CREAM)], pop(t, .6, .6), bg=None)
    plate(img, 960, 385, [SM("A THOUGHT EXPERIMENT ABOUT GRADES, FRIENDS AND MONEY", AMB, 6, 28)], pop(t, 1.3, .6), bg=None)
    plate(img, 960, 1010, [SM("THE CURVE  ·  THE TRADE  ·  THE WORTH  ·  THE LESSON", GREY, 6, 26)], pop(t, 2.0, .6), bg=None)


def s_credit(img, t, T, D):
    img.paste(ground("ink")); place(img, credit_card(), 960, 460 - (1 - ease(t / .5)) * 14, -1.2, 1, 14, clamp(t / .35 + .3))
    plate(img, 960, 880, [IT("Maya, Theo and the professor are invented for this film; no real person is drawn.", 34, GREY)], pop(t, 1.0, .6), bg=None)


# ------------------------------------------------------------------ I. The curve
def s_course(img, t, T, D):
    img.paste(classroom()); chibi(img, PROF, 1130, 900, h=400, T=T, face=-1, arms="point", expr="smile", talk=(T * .7) % 1 < .5)
    chibi(img, THEO, 330, 1000, h=400, T=T + 1, face=1); chibi(img, MAYA, 560, 1010, h=400, T=T, face=1, expr="smile")


def s_shared(img, t, T, D):
    img.paste(ground("ink")); order = ["A"] * 4 + ["B"] * 6 + ["C"] * 7 + ["D/F"] * 3; t0 = S("a2") - .25; t1 = at("a2", "before")
    for i, g in enumerate(order):
        x = 330 + (i % 10) * 140; y = 380 + (i // 10) * 230; k = pop(T, lerp(t0, t1, i / 19), .3)
        with Pen((x - 62, y - 72, x + 62, y + 72)).on(img) as p: p.rbox((x - 54, y - 64, x + 54, y + 64), 14, SLOT, 3)
        tile(img, x, y - (1 - ease(k)) * 30, g, .58 if g != "D/F" else .44, 0, k, shadow=5)
    plate(img, 960, 150, [SM("TWENTY PLACES IN THIS CLASS", GREY, 6, 30)], pop(t, .2, .4), bg=None); plate(img, 960, 850, [SM("SHARED OUT BEFORE THE EXAM", CREAM, 6, 42)], P("a2", "before")(T))


def bellshot(mode):
    def s_bell(img, t, T, D):
        img.paste(ground("ink")); ks = {"A": P("a3", "twenty", d=.7)(T), "B": P("a3", "thirty", d=.7)(T), "C": P("a4", "c", d=.7)(T), "D/F": P("a4", "bottom", d=.7)(T)}
        dots = (T - S("a5") + .2) / 2.6 if mode in ("name", "edge") else 0; names = pop(T, S("a6") - .1, .6) if mode == "edge" else 0
        pct = {"A": ("20%", ks["A"]), "B": ("30%", ks["B"])} if mode == "share" else None
        bell(img, ks, pop(T, S("a3") - .3, 1.1), clamp(dots), names, 1.0, pct, T)
        if mode == "share":
            plate(img, 420, 170, [SM("THE PAPER'S EXAMPLE OF A CURVE", CREAM, 5, 30)], pop(T, S("a3") - .1, .4)); source(img, "top 20% A · next 30% B · then C · then D or F · the paper, End-note 7", pop(T, S("a3") + .6, .6), y=1040)
        elif mode == "name":
            plate(img, 960, 150, [SM("MOST IN THE MIDDLE", CREAM, 6, 38)], P("a5", "middle")(T))
            for x in (400, 1530): plate(img, x, 540, [SM("FEW", CREAM, 6, 34)], P("a5", "few")(T))
            source(img, "the bell curve · twenty students, one dot each (the film's class)", pop(t, .6, .6), y=1040)
        else:
            lab(img, (zx(ZDOT[I_MAYA]), BBASE - 34), (650, 470), [SM("MAYA", MAYA["top"], 6, 34), IT("the first C", 32, CREAM)], names); lab(img, (zx(ZDOT[I_THEO]), BBASE - 34), (1270, 470), [SM("THEO", THEO["top"], 6, 34), IT("the last B", 32, CREAM)], pop(T, S("a6") + .3, .6))
            plate(img, 960, 160, [("ONE STUDENT’S B  =  ANOTHER STUDENT’S C", 56, "old", CREAM)], P("a6", "one")(T))
    return s_bell


def s_fair(img, t, T, D):
    img.paste(classroom(blur=9, dim=.75)); calm(img, PROF, 700, 1090, h=880, T=T, expr="smile", face=1)
    plate(img, 1400, 420, [SM("THE CURVE WAS BUILT WITH", CREAM, 5, 32), ("GOOD INTENTIONS", 60, "old", AMB)], P("a7", "good")(T), pad=30)


def s_good(img, t, T, D):
    img.paste(ground("gold")); k1 = P("a8", "scarce")(T); k2 = P("a8", "stops")(T)
    for i in range(3): money(img, 207 + i * 113, 290, 44, pop(t, .15 + i * .1, .3))
    person_icons(img, 12, 3, box=(150, 370, 830, 730), cols=6, on=GOLD, k=clamp(t / 1.0)); plate(img, 490, 820, [SM("SCARCE MONEY,", CREAM, 5, 34), SM("MANY STUDENTS", CREAM, 5, 34)], k1)
    if k2 > .01:
        for i, g in enumerate(("C", "B", "A")): tile(img, 1210 + i * 170, 640 - i * 130, g, .8, 0, pop(T, at("a8", "stops") + i * .2, .3), fade=.35)
        arrow(img, (1130, 760), (1130 + 420 * 1.0, 760 - 330), CREAM, pop(T, at("a8", "stops") + .3, .8), w=7, head=24)
        with Pen((1100, 230, 1760, 270)).on(img) as p: p.rbox((1110, 238, 1750, 262), 10, REDC, 4)
    plate(img, 1430, 820, [SM("GRADES DRIFTING HIGHER:", CREAM, 5, 34), SM("HELD BACK", CREAM, 5, 34)], k2)
    source(img, "the paper, section 2 · grade inflation: End-note 4 · the pictures are not counts", pop(t, .8, .6), y=1030)


def s_but(img, t, T, D):
    img.paste(classroom(blur=10, dim=.5, dark=.4)); calm(img, MAYA, 1260, 1100, h=900, T=T, expr="worried", face=-1, light=1)
    plate(img, 520, 330, [SM("GOOD INTENTIONS", CREAM, 6, 40)], pop(t, .3, .4)); plate(img, 520, 560, [SM("CONSEQUENCES", REDC, 6, 44), SM("NOBODY INTENDED", REDC, 6, 44)], P("a9", "consequences")(T), pad=30)


# ------------------------------------------------------------------ II. What nobody intended
@static
def three_board():
    im = corkboard().copy(); place(im, note("", ["UNINTENDED", "CONSEQUENCES"], 560, color="#f4e2c0", size=50, pinned=True), 960, 330, -2); return im


def s_three(img, t, T, D):
    img.paste(three_board())
    for i, x in enumerate((430, 960, 1490)):
        k = pop(t, .5 + i * .35, .35); string(img, (960 + (x - 960) * .3, 430), (x, 600), k); pinned(img, note("", [str(i + 1)], 260, size=150, pinned=True), x, 740, (-5, 2, 4)[i], k)


def s_chase(img, t, T, D):
    img.paste(classroom(blur=5, dim=.72)); book(img, 400, 940, 1.7); plate(img, 400, 820, [SM("THE LEARNING", GREY, 6, 28)], pop(t, .9, .4))
    x = lerp(760, 1240, t / D); chibi(img, MAYA, x, 960, h=420, T=T * 1.3, face=1, walk=True, arms="reach", expr="neutral")
    tile(img, x + 300, 560 + float_y(T, 14, 3), "A", 1.0, 8); plate(img, x + 300, 720, [SM("THE GRADE", GOLD, 6, 28)], pop(t, .5, .4))
    plate(img, 960, 150, [SM("1 · THE GRADE, NOT THE LEARNING", CREAM, 5, 40)], pop(t, .25, .4))


def s_rivals(img, t, T, D):
    img.paste(classroom(blur=6, dim=.7)); chibi(img, MATES[0], 740, 950, h=450, T=T, face=-1, expr="angry", arms="hold"); chibi(img, MATES[1], 1180, 950, h=450, T=T + 1.3, face=1, expr="angry", arms="hold")
    plate(img, 960, 150, [SM("2 · CLASSMATES BECOME RIVALS", CREAM, 5, 40)], pop(t, .25, .4))


def s_study(img, t, T, D):
    img.paste(ground("cold")); chibi(img, MATES[2], 290, 930, h=400, T=T, face=1, expr="smile", arms="hold"); chibi(img, MATES[3], 590, 930, h=400, T=T + 1, face=-1, expr="smile", arms="point")
    book(img, 440, 760, 1.1)
    pinned(img, note("A STUDY THE PAPER CITES", ["Students were most likely to help when the test was not graded on a curve."], 860, size=50, head_size=28, pinned=False, foot="Bell, Grekul, Lamba, Minas and Harrell, 1995"), 1300, 470, 2, pop(t, .3, .45))
    source(img, "as cited in the paper, section 2 · it also found more help between friends, and with frequent contact", pop(t, 1.0, .6), y=1030)


@static
def lose_table():
    im = tabletop(kind="cloth", wood="#3a4450").copy()
    place(im, letter(lines=["Your award continues while you keep a grade of B or above in every course."], title="SCHOLARSHIP", hand=False, seal=True, w=640, h=760), 600, 590, -6); return im


def s_lose(img, t, T, D):
    img.paste(lose_table()); tile(img, 1230, 470, "C", 1.5, 8); k = P("b5", "lose", d=1.4)(T)
    for i in range(3): money(img, 1180 + i * 120 + ease(k) * 760, 830 + (i % 2) * 30, 50)
    stamp(img, 640, 640, "AT RISK", T, at("b5", "lose"), size=76); plate(img, 1330, 150, [SM("3 · MISS ONE GRADE,", CREAM, 5, 38), SM("LOSE THE MONEY", CREAM, 5, 38)], pop(t, .25, .4))


FIXES = [(400, 500, -4, "curve", "DROP THE CURVE"), (960, 440, 2, "grades", "DROP THE GRADES"), (1520, 510, -2, "loosen", "LOOSEN THE TIE BETWEEN GRADES AND MONEY")]


def s_fixes(img, t, T, D):
    img.paste(ground("calm"))
    for x, y, r, w, s in FIXES:
        k = P("b6", w)(T)
        if k < .99 and t > .1:
            with Pen((x - 250, y - 110, x + 250, y + 110)).on(img) as p: p.rbox((x - 235, y - 95, x + 235, y + 95), 10, mix((20, 44, 46), (90, 110, 108), pop(t, .1, .4)), 3, (120, 140, 136)); p.text(x, y, "?", 90, "old", (120, 140, 136))
        pinned(img, note("", [s], 470, size=50, pinned=False), x, y, r, k)
    plate(img, 960, 150, [SM("THE SIMPLE FIXES", CREAM, 8, 40)], pop(t, .3, .4)); source(img, "the paper lists these itself: “a much more effortless solution” · section 3.2", pop(t, .8, .6), y=1000)


def s_stranger(img, t, T, D):
    img.paste(stage()); tile(img, 760, 600 + float_y(T), "C", 1.3, -6); tile(img, 1160, 600 + float_y(T, ph=2), "B", 1.3, 6); swap_arrows(img, 960, 600, 330, pop(t, .4, 1.4), AMB)
    plate(img, 960, 930, [IT("something stranger", 48, CREAM)], pop(t, .5, .5), bg=None)


# ------------------------------------------------------------------ III. The grade trade
@static
def hypo_table():
    im = tabletop().copy(); place(im, folder("THE GRADE TRADE", seal=False), 600, 570, -7)
    place(im, note("A THOUGHT EXPERIMENT", ["What if students could trade their grades?"], 660, size=52, head_size=30, pinned=False), 1340, 400, 4); return im


def s_hypo(img, t, T, D):
    img.paste(hypo_table()); stamp(img, 1300, 760, "PURELY HYPOTHETICAL", T, at("c1", "purely"), size=60); source(img, "the paper’s own words · section 7 and End-note 11", pop(t, .8, .6), y=1000)


@static
def factory_sky(): return exterior(sky="day", hills=1, trees="round", n_trees=3, horizon=850, clouds=2, ground="#2a3a2e")


def s_factories(img, t, T, D):
    img.paste(factory_sky()); factory(img, 360, 850, .9, T, .12, 3, "#6a7a8a"); factory(img, 1560, 850, .9, T, 1.0, 7, "#6a5a58")
    k = pop(T, at("c2", "sell"), 1.2); sp = permit()
    for i in range(3):
        if i: place(img, sp, 760, 330 + i * 150, -3 + i * 2, 1, 6)
        place(img, sp, 1160, 330 + i * 150, 3 - i * 2, 1, 6)
    px, py = lerp(760, 1160, ease(k)), 330 - 150 * ease(k) - 60 * math.sin(math.pi * ease(k)); place(img, sp, px, py, -3 + 8 * ease(k), 1.08, 10)
    if k < .05: plate(img, 760, 232, [SM("SPARE", GREEN, 6, 26)], pop(T, at("c2", "less"), .4), pad=12)
    if k > .01: money(img, lerp(1160, 760, ease(k)), 850 + 40 * math.sin(math.pi * ease(k)), 44, clamp(k * 4))
    plate(img, 360, 940, [SM("POLLUTES LESS", CREAM, 6, 34)], P("c2", "less")(T)); plate(img, 1560, 940, [SM("POLLUTES MORE", CREAM, 6, 34)], P("c2", "more")(T))
    source(img, "emissions trading, in outline · standard background; the paper says only that pollution is traded", pop(t, .8, .6), y=1035)


def s_whynot(img, t, T, D):
    img.paste(ground("violet")); k1 = pop(t, .15, .4); k2 = P("c4", "grade")(T)
    if k1 > .01: place(img, permit(), 480, 430 + float_y(T), -5, 2.2, 12, k1)
    plate(img, 960, 150, [IT("the paper asks:", 44, CREAM)], pop(t, .2, .4), bg=None)
    tile(img, 1440, 430 + float_y(T, ph=2), "B", 1.7, 5, k2); big(img, 960, 430, "?", 260, AMB, P("c4", "why")(T))
    plate(img, 960, 760, [("IF WE TRADE POLLUTION, WHY NOT A GRADE?", 54, "old", CREAM)], P("c4", "why")(T)); plate(img, 960, 880, [IT("“only when someone badly needs a higher grade”", 40, CREAM)], P("c4", "badly")(T), bg=None)
    source(img, "the paper’s question · section 3.2", pop(t, .8, .6), y=1010)


def s_theo(img, t, T, D):
    img.paste(classroom(blur=9, dim=.75)); calm(img, THEO, 760, 1090, h=880, T=T, face=1); tile(img, 1420, 430 + float_y(T), "B", 1.6, 6, pop(t, .3, .4))
    plate(img, 1420, 730, [SM("THE LAST B", B_C, 8, 44), IT("no scholarship depends on it", 36, CREAM)], P("c5", "last")(T), pad=28)


def s_swap(img, t, T, D):
    img.paste(ground("calm")); k = ease(pop(T, at("c6", "swap"), 1.7)); a = math.sin(math.pi * k)
    chibi(img, MAYA, 520, 900, h=420, T=T, face=1, expr="smile" if k > .8 else "worried", arms="up" if .1 < k < .95 else "down"); chibi(img, THEO, 1400, 900, h=420, T=T + 1, face=-1, expr="smile", arms="up" if .1 < k < .95 else "down")
    tile(img, lerp(520, 1400, k), 330 - a * 130, "C", 1.0, -4 + 8 * k); tile(img, lerp(1400, 520, k), 330 + a * 110, "B", 1.0, 4 - 8 * k)
    plate(img, 960, 130, [SM("A GRADE SWAP", CREAM, 8, 40), IT("in the paper’s market", 34)], pop(t, .3, .4))
    plate(img, 520, 990, [SM("MAYA HOLDS THE B", CREAM, 5, 32)], P("c6", "she")(T)); plate(img, 1400, 990, [SM("THEO HOLDS THE C", CREAM, 5, 32)], P("c6", "he")(T))


def s_pool(img, t, T, D):
    img.paste(stage(cx=1300, spread=470)); chibi(img, MAYA, 1150, 870, h=360, T=T, face=1, expr="smile"); chibi(img, THEO, 1450, 870, h=360, T=T + 1, face=-1, expr="smile")
    tile(img, 1150, 420 + float_y(T, 6), "B", .7, -4); tile(img, 1450, 420 + float_y(T, 6, ph=2), "C", .7, 4)
    plate(img, 440, 360, [SM("A DARK POOL", GREY, 6, 34), IT("in finance: trades kept out of sight", 32)], pop(t, .3, .4)); plate(img, 440, 640, [SM("THE LIGHT POOL", AMB, 6, 46), IT("every trade in the open", 38, CREAM)], P("c7", "light")(T), pad=30)
    source(img, "the paper, section 3 · End-note 12", pop(t, .8, .6), x=440, y=800)


@static
def licence_table():
    im = tabletop(kind="felt", wood="#2f4a3a").copy()
    place(im, letter(lines=["The holder has shown that a scholarship depends on this grade."], title="LICENCE TO BUY", hand=False, seal=True, w=700, h=780), 700, 580, -4)
    place(im, note("WHO MAY SELL", ["Any student with a higher grade"], 520, size=44, head_size=28, pinned=False), 1440, 380, 5); return im


def s_licence(img, t, T, D):
    img.paste(licence_table()); stamp(img, 820, 700, "NEED PROVEN", T, at("c8", "prove"), size=70); source(img, "the paper’s licence to trade · section 3.1", pop(t, .8, .6), y=1000)


RETURNS = [("GOODWILL AND FRIENDSHIP", ROSE), ("A SHARE OF THE MONEY SAVED", GOLD), ("THE SWAP IS REVERSED", TEAL)]


def s_gets(img, t, T, D):
    img.paste(ground("calm")); chibi(img, THEO, 400, 950, h=480, T=T, face=1, expr="smile"); tile(img, 400, 330 + float_y(T, 6), "C", .9, -4)
    plate(img, 1200, 150, [SM("WHAT THEO GETS", CREAM, 8, 40)], pop(T, S("c9") - .1, .4)); t1 = at("c10", "goodwill")
    for i, (s, c) in enumerate(RETURNS):
        y = 360 + i * 210; k = pop(T, S("c9") + .5 + i * .3, .35); on = i == 0 and T >= t1
        if k <= .01: continue
        with Pen((760, y - 90, 1710, y + 90)).on(img) as p: p.rbox((770, y - 80, 1700, y + 80), 20, mix(SLOT, c, .22 if on else 0), 4, c if on else (90, 96, 110))
        text(img, 850, y, str(i + 1), 90, "old", c if on else (120, 126, 140), alpha=k)
        if on: text(img, 930, y, s, 32, "sans-bold", CREAM, "lm", 2, alpha=pop(T, t1, .4)); heart(img, 1630, y, 44 * (1 + .08 * math.sin(T * 5)), ROSE, 5, pop(T, t1, .4))


def s_share(img, t, T, D):
    img.paste(ground("gold")); chibi(img, MAYA, 260, 1000, h=360, T=T, face=1, expr="smile"); chibi(img, THEO, 1660, 1000, h=360, T=T + 1, face=-1, expr="smile")
    k = pop(T, at("c11", "share"), 1.6); money(img, lerp(420, 1500, ease(k)), 900 - 70 * math.sin(math.pi * ease(k)), 40, clamp(k * 5))
    plate(img, 960, 130, [SM("2 · A SHARE OF THE MONEY SAVED", GOLD, 6, 38)], pop(t, .25, .4))
    stat(img, T, at("c11", "less"), "LESS THAN 1%", ["OF THE SCHOLARSHIP AMOUNT"], "the paper’s ceiling for the money part · section 3", GOLD, y=450, size=200, unit_size=44, w=1300)


def s_reverse(img, t, T, D):
    img.paste(ground("ink")); x0, x1, y = 300, 1660, 730; M = [(380, "RESULTS DAY"), (1030, "THE NEED ENDS"), (1580, "GRADUATION")]; t2 = at("c13", "reversed"); k2 = pop(T, t2, .5)
    up = clamp((T - S("c13")) / max(.1, t2 - S("c13"))) * .52 + k2 * .3 + clamp((T - t2 - .5) / 2) * .18
    with Pen((x0 - 20, y - 30, x1 + 20, y + 30)).on(img) as p:
        p.rbox((x0, y - 8, x1, y + 8), 8, (40, 44, 56), 3); p.rbox((x0, y - 8, lerp(x0 + 20, x1, clamp(up)), y + 8), 8, TEAL, 3)
        for x, _ in M: p.ell((x - 13, y - 13, x + 13, y + 13), CREAM, 3)
    for x, s in M: text(img, x, y + 56, s, 28, "sans-bold", CREAM, "mm", 4)
    for j, (nm, spec) in enumerate((("MAYA", MAYA), ("THEO", THEO))):
        yy = 320 + j * 180; text(img, 150, yy, nm, 34, "sans-bold", spec["top"], "lm", 5)
        tile(img, 705, yy, "BC"[j], .72, (-3, 3)[j], pop(t, .3 + j * .15, .35)); tile(img, 1305, yy, "CB"[j], .72, (3, -3)[j], pop(T, t2 + j * .15, .35))
    swap_arrows(img, 380, 425, 90, pop(t, .3, .8), AMB); swap_arrows(img, 1030, 425, 90, pop(T, t2, .8), AMB)
    plate(img, 705, 622, [IT("swapped", 34, CREAM)], pop(t, .5, .4), bg=None); plate(img, 1305, 622, [IT("each takes back their own", 34, CREAM)], k2, bg=None)
    plate(img, 960, 130, [SM("3 · THE SWAP IS REVERSED", TEAL, 6, 38)], pop(t, .25, .4)); source(img, "sections 3 and 3.1 · it can be before graduation: section 3.2", pop(t, .8, .6), y=900)


# ------------------------------------------------------------------ IV. What is a grade worth?
def s_deal(img, t, T, D):
    img.paste(classroom(blur=10, dim=.7)); calm(img, THEO, 900, 1090, h=880, T=T, expr="neutral"); tile(img, 1480, 470 + float_y(T), "C", 1.4, 6); slam(img, "?", T - at("d1", "good"), size=300, y=470, color=AMB, x=380)


NPV_X = (720, 970, 1220, 1470)


def s_npv(img, t, T, D):
    img.paste(ground("gold")); y = 640; ta = at("d3", "add")
    with Pen((300, y - 20, 1660, y + 20)).on(img) as p:
        p.line([(330, y), (1600, y)], CREAM, 5); p.poly([(1624, y), (1598, y - 13), (1598, y + 13)], CREAM, 0, CREAM)
        for x in (330,) + NPV_X: p.line([(x, y - 14), (x, y + 14)], CREAM, 4)
    text(img, 330, y + 52, "TODAY", 30, "sans-bold", AMB, "mm", 5); text(img, 1600, y + 52, "THE YEARS AHEAD", 30, "sans-bold", GREY, "rm", 5)
    for i, x in enumerate(NPV_X):
        k = pop(t, .15 + i * .2, .35); m = ease(pop(T, ta + i * .35, .9)); px = lerp(x, 330 + (i - 1.5) * 34, m); py = lerp(y - 100, y - 110 - i * 26, m) - 90 * math.sin(math.pi * m)
        if i % 2 == 0: money(img, px, py, 46, k)
        else: heart(img, px, py, 52, ROSE, 5, k)
    plate(img, 960, 60, [SM("A TOOL FROM FINANCE", GREY, 8, 28)], pop(T, S("d2") - .1, .4), bg=None); plate(img, 960, 170, [("NET PRESENT VALUE", 92, "old", CREAM)], P("d2", "net")(T), bg=None)
    plate(img, 960, 290, [IT("everything the future will bring, added up …", 44, CREAM)], P("d3", "add")(T), bg=None)
    plate(img, 560, 860, [SM("… AND WHAT THAT IS WORTH TODAY", AMB, 5, 38)], P("d3", "worth")(T))
    source(img, "net present value, in everyday words · the paper, End-note 21", pop(t, .8, .6), y=1030)


CHART_ROWS = [("grade", "A GRADE", "loses value", ("d5", "loses"), 1.9), ("friend", "A FRIENDSHIP", "usually gains", ("d6", "gains"), 1.5), ("money", "MONEY", "wisely invested, can grow", ("d7", "grow"), 1.5)]


def s_chart(img, t, T, D):
    img.paste(ground("ink")); axes(img, pop(T, S("d4") - .2, .6)); plate(img, 1000, 110, [SM("THE PAPER’S THREE ASSUMPTIONS", CREAM, 6, 36)], pop(T, S("d4"), .4))
    for j, (name, head, sub, (i, w), dur) in enumerate(CHART_ROWS):
        k = clamp((T - at(i, w)) / dur); c = CURVES[name][1]; yy = 340 + j * 200; curve(img, name, k)
        if k > 0:
            x, y = cpt(name, ease(k) if k < 1 else 1)
            if name == "grade": tile(img, x, y - 50, "B", .42, 0, 1, fade=k, shadow=4)
            elif name == "friend": heart(img, x, y - 44, 34, ROSE, 4)
            else: money(img, x + 46, y + 34, 30)
        kk = pop(T, at(i, w), .4)
        plate(img, 1640, yy, [SM(head, c, 5, 34), IT(sub, 32, CREAM)], kk, pad=22)
        if kk <= .01: text(img, 1640, yy, str(j + 1), 80, "old", (70, 74, 86), alpha=pop(T, S("d4") + .3 + j * .25, .4))
    source(img, "a sketch after the paper’s Figures 3 and 4 · no scale: these are assumptions, not data", pop(T, S("d4") + .8, .6), y=1030)


def s_assume(img, t, T, D):
    s_chart(img, t, T, D); darken(img, 1 - .45 * pop(t, 0, .4)); stamp(img, 900, 540, "ASSUMPTIONS, NOT MEASUREMENTS", T, at("d10", "assumptions"), size=62, rot=-6)


def s_scale(img, t, T, D):
    img.paste(ground("dawn")); k = pop(T, at("d8", "receives"), 1.6); (lx, ly), (rx, ry) = balance(img, 960, 560, 1.0, 9 * ease(k) + .6 * math.sin(T * 1.4))
    tile(img, lx, ly - 96, "B", .9, -3, 1, fade=.75 * pop(T, at("d8", "fades"), 1.2), shadow=4); heart(img, rx - 60, ry - 62, 58 * (1 + .06 * math.sin(T * 4)), ROSE, 5, pop(t, .3, .4)); money(img, rx + 66, ry - 52, 46, pop(t, .45, .4))
    plate(img, 380, 950, [SM("WHAT THEO GIVES UP", CREAM, 5, 30), IT("a grade: it fades", 34, C_C)], P("d8", "fades")(T)); plate(img, 1540, 950, [SM("WHAT HE RECEIVES", CREAM, 5, 30), IT("friendship and money: they grow", 34, GOLD)], P("d8", "grow")(T))
    plate(img, 960, 120, [("WORTH FAR MORE TO THE ONE WHO GIVES", 56, "old", CREAM)], P("d9", "worth")(T))
    source(img, "by the paper’s reckoning, from its three assumptions · section 3", P("d9", "worth")(T), y=200)


def s_compass(img, t, T, D):
    img.paste(ground("violet")); compass(img, 520, 540, 270, T, pop(t, .1, .4))
    plate(img, 1300, 440, [IT("“If we have trouble accepting", 44, CREAM), IT("the first two axioms, we must", 44, CREAM), IT("question our moral compass.”", 44, CREAM)], pop(t, .4, .5), pad=34); source(img, "the paper, section 3", pop(t, 1.0, .6), x=1300, y=640)


# ------------------------------------------------------------------ V. Would it work?
def s_onpaper(img, t, T, D):
    img.paste(stage())
    def ghosts(layer):
        chibi(layer, MAYA, 800, 860, h=380, T=T, face=1); chibi(layer, THEO, 1120, 860, h=380, T=T + 1, face=-1); tile(layer, 800, 400, "B", .7, -4); tile(layer, 1120, 400, "C", .7, 4)
    fade_in(img, .32, ghosts)
    plate(img, 960, 170, [SM("THE MARKET EXISTS ONLY ON PAPER", CREAM, 6, 40)], P("e1", "market")(T)); plate(img, 960, 960, [IT("the paper does not claim to know how it would go", 38, CREAM)], pop(t, 1.0, .5), bg=None)


def s_lopsided(img, t, T, D):
    img.paste(ground("cold")); person_icons(img, 14, 0, box=(150, 320, 900, 720), cols=7, k=clamp(t / .5)); person_icons(img, 3, 0, box=(1250, 420, 1650, 620), cols=3, k=clamp(t / .5) * 1.2)
    if T > at("e2", "many"): person_icons(img, 14, 14, box=(150, 320, 900, 720), cols=7, on=C_C, k=clamp((T - at("e2", "many")) / .9))
    if T > at("e2", "few"): person_icons(img, 3, 3, box=(1250, 420, 1650, 620), cols=3, on=B_C, k=clamp((T - at("e2", "few")) / .4) * 1.2)
    plate(img, 525, 830, [SM("MANY BUYERS", CREAM, 8, 42)], P("e2", "many")(T)); plate(img, 1450, 830, [SM("FEW SELLERS", CREAM, 8, 42)], P("e2", "few")(T))
    plate(img, 960, 150, [SM("THE PAPER’S OWN GUESS", AMB, 6, 36)], pop(t, .25, .4)); source(img, "“it would seem on the surface”, before any trial · section 3.2 · the picture is not a count", pop(t, .8, .6), y=1010)


@static
def cert_table():
    im = tabletop(wood="#5a3d28").copy(); place(im, letter(lines=["gave up a grade", "to help a fellow student"], title="CERTIFICATE", hand=True, seal=True, small=0, w=780, h=600), 680, 520, -5); return im


def s_cert(img, t, T, D):
    img.paste(cert_table()); pinned(img, note("THE PAPER’S COMPARISON", ["“perhaps, no less than blood or organ donors”"], 600, size=44, head_size=26, pinned=False, foot="section 3.2"), 1420, 640, 4, P("e3", "blood", lead=.6)(T))


BOARD = [(410, 290, -5, "e4", "right", "IS THIS RIGHT?"), (1510, 300, 4, "e4", "employers", "WOULD EMPLOYERS FEEL DECEIVED?"), (390, 820, 3, "e6", "practical", "PRACTICAL OBSTACLES"), (960, 880, -2, "e6", "legal", "LEGAL OBSTACLES"), (1530, 820, -4, "e6", "moral", "MORAL OBSTACLES")]


@static
def trade_board():
    im = corkboard().copy(); place(im, note("THE GRADE TRADE", ["Questions the paper", "raises itself"], 560, color="#f4e2c0", size=44, head_size=36, pinned=True, foot="purely hypothetical · section 7", foot_color=(150, 40, 36)), 960, 520, -2); return im


def s_board(img, t, T, D):
    img.paste(trade_board())
    for x, y, r, i, w, s in BOARD:
        k = P(i, w)(T); string(img, (960 + (x - 960) * .56, 500 + (y - 500) * .5), (x + (960 - x) * .3, y + (500 - y) * .3), k, sag=24); pinned(img, note("", [s], 440, size=42), x, y, r, k)


def s_warn(img, t, T, D):
    img.paste(ground("stress")); k1 = pop(t, .3, .4); k2 = P("e7", "consequences")(T)
    plate(img, 960, 170, [SM("THE PAPER’S WARNING", AMB, 6, 36)], pop(t, .15, .4))
    plate(img, 420, 420, [SM("A SOLUTION", TEAL, 6, 40)], k1, pad=30); arrow(img, (628, 420), (738, 420), CREAM, pop(T, at("e7", "brings"), .5)); plate(img, 975, 420, [SM("NEW PROBLEMS", REDC, 6, 40)], k2, pad=30)
    arrow(img, (1215, 420), (1325, 420), CREAM, pop(T, at("e7", "consequences") + .5, .5)); plate(img, 1560, 420, [SM("AND SO ON …", GREY, 6, 36)], pop(T, at("e7", "consequences") + .8, .4), pad=30)
    plate(img, 960, 720, [IT("“… the uncertain world, we live, trade and grade in”", 46, CREAM)], pop(T, E("e7") - .6, .6), bg=None); source(img, "the paper, section 6", pop(t, .8, .6), y=820)


# ------------------------------------------------------------------ VI. The real lesson
def s_why(img, t, T, D):
    img.paste(classroom(blur=8, dim=.75)); calm(img, PROF, 1180, 1090, h=880, T=T, expr="neutral", face=-1, light=1)
    plate(img, 480, 400, [SM("WHY DESIGN A MARKET", CREAM, 5, 36), SM("THAT IS HYPOTHETICAL?", AMB, 5, 36)], pop(t, .3, .4), pad=30)


def s_simpler(img, t, T, D):
    img.paste(classroom(board="something\nsimpler")); chibi(img, PROF, 330, 930, h=420, T=T, face=1, arms="point", expr="smile"); chibi(img, MAYA, 1180, 960, h=400, T=T, face=-1, expr="smile"); chibi(img, THEO, 1400, 980, h=400, T=T + 1, face=-1)


def s_cutoff(img, t, T, D):
    img.paste(ground("ink")); person_icons(img, 9, 9, box=(420, 300, 1500, 560), cols=9, on=TEAL, k=clamp(t / .8)); person_icons(img, 3, 0, box=(420, 660, 780, 860), cols=3, k=clamp(t / .8))
    with Pen((280, 590, 1640, 630)).on(img) as p:
        for i in range(22): p.line([(300 + i * 60, 610), (336 + i * 60, 610)], AMB, 6)
    text(img, 290, 610, "CUTOFF", 30, "sans-bold", AMB, "rm", 5)
    plate(img, 960, 140, [SM("GRADES AND RANKINGS SHOULD NOT DECIDE", CREAM, 5, 34), IT("the job · the place · the scholarship", 38, CREAM)], P("f3", "decide")(T)); plate(img, 1240, 760, [SM("ONLY A SIMPLE CUTOFF", AMB, 6, 40), IT("above the line, all the same", 34, CREAM)], P("f3", "beyond")(T), pad=28)
    source(img, "the paper’s suggestion · section 7", pop(t, .8, .6), y=1010)


def s_feedback(img, t, T, D):
    img.paste(classroom(blur=6, dim=.7)); chibi(img, MAYA, 380, 960, h=460, T=T, face=1, expr="smile"); chibi(img, PROF, 700, 960, h=470, T=T + 1, face=1, arms="point", expr="smile")
    pinned(img, note("YOUR PAPER", ["Strong: the method", "Weak: the last step", "Next: practise this"], 640, size=46, head_size=30, pinned=False), 1340, 420, 3, pop(t, .3, .4)); plate(img, 1340, 760, [SM("A GRADE AS A GUIDE:", CREAM, 5, 34), SM("WHERE TO IMPROVE", TEAL, 6, 40)], P("f4", "weak")(T), pad=26)


@static
def equity_table():
    im = tabletop(kind="felt", wood="#3a3a2a").copy(); tile(im, 420, 420, "A", 1.5, -8); place(im, letter(lines=[], title="CERTIFICATE", hand=False, seal=True, small=5, w=560, h=420), 960, 560, 4); medal(im, 1500, 440, 1.5, 6); return im


def s_equity(img, t, T, D):
    img.paste(equity_table()); plate(img, 960, 860, [("PERSONAL EQUITY", 76, "old", CREAM), IT("yours to hold, privately", 40, AMB)], P("f5", "personal")(T), pad=30); source(img, "“personal equity or private equity” · the paper, sections 1 and 7", P("f5", "personal")(T), y=1000)


def hikers(img, T, t, hero=False):
    for i, k in enumerate((.12, .3, .47, .66, .84)):
        x, y = on_path(k + t * .012); me = hero and i == 2
        if me:
            gx, gy = on_path(.2); figure(img, gx, gy, 120, "stand", face=1, coat=False, color=(120, 112, 140)); arrow(img, (gx + 30, gy - 70), (x - 34, y - 70), AMB, pop(T, at("f7", "yourself"), .7), w=5, head=16)
        figure(img, x, y, 120, "walk", face=1, T=T * 1.5 + i, coat=False, rim="#f0b070" if me or not hero else None)


def s_mountain(img, t, T, D):
    img.paste(mountain()); hikers(img, T, T - S("f6")); plate(img, 400, 300, [SM("A COURSE", CREAM, 8, 40), IT("the students are hikers", 36, CREAM)], P("f6", "mountain")(T), pad=26); source(img, "the paper’s picture · section 4", pop(t, .8, .6), y=990)


def s_yourself(img, t, T, D):
    img.paste(mountain()); hikers(img, T, T - S("f6"), hero=True); plate(img, 400, 300, [SM("THE REAL COMPETITION:", CREAM, 5, 34), ("YOURSELF", 80, "old", AMB)], P("f7", "yourself")(T), pad=28)
    lab(img, on_path(.2), (560, 640), [IT("where you were", 32, CREAM)], pop(T, at("f7", "yourself") + .3, .5))


def s_infinite(img, t, T, D):
    img.paste(ground("dawn")); k = pop(T, at("f8", "step"), 1.3)
    with Pen((240, 600, 1140, 900)).on(img) as p: p.poly([(260, 880), (260, 800), (700, 800), (700, 660), (1120, 660), (1120, 880)], (58, 52, 72), 5)
    text(img, 480, 846, "0", 70, "old", GREY); text(img, 910, 720, "1", 70, "old", CREAM)
    x = lerp(480, 910, ease(k)); y = 800 - 140 * ease(clamp((x - 640) / 90)); figure(img, x, y, 280, "walk" if 0 < k < 1 else "stand", face=1, T=T * 1.6, coat=False, rim="#f0b070")
    ti = T - at("f8", "infinite"); slam(img, "∞", ti, color=AMB, size=380, y=380, x=1500, style="sans-bold")
    plate(img, 1500, 640, [SM("PROGRESS, AS A PERCENTAGE", CREAM, 5, 32)], pop(ti, .3, .4)); plate(img, 600, 260, [("from 0 to 1:   (1 − 0) / 0", 56, "serif-italic", CREAM)], P("f8", "percentage")(T), pad=28)
    source(img, "the paper’s “infinite progress benchmark” · section 4 · stated there as a limit", pop(t, .8, .6), y=1010)


def s_markets(img, t, T, D):
    img.paste(ground("gold")); plate(img, 960, 140, [SM("HOW MARKETS THINK", AMB, 8, 44)], pop(T, S("f10") - .1, .4)); ks = [P("f10", "value")(T), P("f10", "incentives")(T), P("f10", "no")(T)]
    for j, (x, rows) in enumerate(((370, ["VALUE CHANGES", "WITH TIME"]), (960, ["INCENTIVES CHANGE", "BEHAVIOUR"]), (1550, ["NO RULE WORKS", "EXACTLY AS PLANNED"]))):
        k = ks[j]
        with Pen((x - 220, 270, x + 220, 610)).on(img) as p:
            p.rbox((x - 200, 290, x + 200, 590), 24, SLOT, 4, (110, 104, 88))
            if k <= .01: p.text(x, 440, str(j + 1), 120, "old", (70, 74, 86)); continue
            if j == 0:
                for f, c in ((lambda u: .85 * math.exp(-2.6 * u), C_C), (lambda u: .14 * math.exp(1.8 * u), ROSE)):
                    pts = [(x - 150 + 300 * i / 30, 560 - 230 * f(i / 30)) for i in range(int(30 * clamp((T - at("f10", "value")) / 1.2)) + 1)]
                    if len(pts) > 1: p.line(pts, OUT, 10); p.line(pts, c, 6)
            elif j == 2:
                for i in range(7): p.line([(x - 150 + i * 44, 520 - i * 30), (x - 126 + i * 44, 520 - i * 30 - 16)], GREY, 4)
                kk = clamp((T - at("f10", "no")) / 1.2); pts = [(x - 150 + 300 * i / 30, 520 - 200 * i / 30 + 70 * math.sin(i / 30 * math.pi * 1.5) * (i / 30)) for i in range(int(30 * kk) + 1)]
                if len(pts) > 1: p.line(pts, OUT, 10); p.line(pts, REDC, 6)
        if k <= .01: continue
        if j == 1:
            money(img, x - 110, 440, 40, k); arrow(img, (x - 50, 440), (x + 40, 440), CREAM, pop(T, at("f10", "incentives") + .3, .5)); figure(img, x + 120 + 14 * math.sin(T * 3), 530, 190, "walk", face=1, T=T * 2, coat=False, color=rgb(TEAL))
        plate(img, x, 720, [SM(r, CREAM, 5, 32) for r in rows], k, pad=22)


# ------------------------------------------------------------------ results day, again
def s_back(img, t, T, D):
    img.paste(corridor(names=("MAYA", "THEO"))); chibi(img, MAYA, 1200, 950, h=420, T=T, face=-1, expr="sad")
    x = lerp(1800, 1480, ease(t / (D * .85))); chibi(img, THEO, x, 980, h=420, T=T + 1, face=-1, walk=x > 1482)


def s_nopool(img, t, T, D):
    img.paste(stage())
    def ghosts(layer): tile(layer, 780, 760, "B", 1.0, -6); tile(layer, 1140, 760, "C", 1.0, 6); swap_arrows(layer, 960, 760, 300, 1, GREY)
    fade_in(img, .28, ghosts)
    plate(img, 960, 300, [("NO LIGHT POOL EXISTS", 84, "old", CREAM)], P("k2", "no")(T), bg=None); plate(img, 960, 500, [SM("THIS FILM DOES NOT SUGGEST", AMB, 6, 38), SM("THAT ANYONE SHOULD TRADE A GRADE", AMB, 6, 38)], P("k2", "film")(T), pad=30)


def s_whatfor(img, t, T, D):
    img.paste(corridor(blur=10, dim=.6)); calm(img, MAYA, 740, 1090, h=880, T=T, expr="neutral", face=1); tile(img, 1420, 400 + float_y(T), "C", 1.5, 6)
    plate(img, 1420, 720, [SM("A THOUGHT EXPERIMENT", GREY, 6, 30), ("WHAT IS A GRADE FOR?", 58, "old", CREAM)], P("k3", "what")(T), pad=28)


def s_still(img, t, T, D):
    img.paste(corridor(blur=6, dim=.72)); chibi(img, MAYA, 720, 960, h=460, T=T, face=1, expr="neutral"); chibi(img, THEO, 1220, 960, h=460, T=T + 1, face=-1)
    tile(img, 720, 350 + float_y(T, 6), "C", 1.0, -4, P("k4", "c")(T)); tile(img, 1220, 350 + float_y(T, 6, ph=2), "B", 1.0, 4, P("k4", "b")(T))


def pair(img, T, k=1.0, x=960, y=960, h=440):
    chibi(img, MAYA, x - 130, y, h=h, T=T, face=1, expr="smile", arms="hold"); chibi(img, THEO, x + 130, y, h=h, T=T + 1, face=-1, expr="smile", arms="hold"); book(img, x, y - h * .36, h / 300, k)


def s_notes(img, t, T, D):
    img.paste(classroom(board="blank")); x = lerp(1560, 1090, ease(t / (D * .6))); k = P("k5", "opens")(T)
    chibi(img, MAYA, 830, 960, h=440, T=T, face=1, expr="smile" if k > .5 else "sad", arms="hold" if k > .5 else "down"); chibi(img, THEO, x, 960, h=440, T=T + 1, face=-1, walk=x > 1092, expr="smile", arms="hold" if k > .5 else "down")
    book(img, 960, 800, 1.45, k)


def s_coop(img, t, T, D):
    img.paste(classroom(blur=4, dim=.82, board="blank"))
    for i, (m, x) in enumerate(zip(MATES, (360, 560, 1360, 1560))): chibi(img, m, x, 950 + (i % 2) * 30, h=380, T=T + i, face=1 if x < 960 else -1, expr="smile")
    pair(img, T); plate(img, 960, 150, [("“CO-OPERATE MORE THAN WE COMPETE”", 60, "old", CREAM)], P("k6", "co-operate")(T)); source(img, "the paper, section 7", P("k6", "co-operate")(T), y=240)


def s_end(img, t, T, D):
    img.paste(classroom(blur=8, dim=.8, board="blank")); pair(img, T, y=1000, h=470); te = E("k7") - S("k7") + 1.3; out = 1 - pop(t, te - .3, .4)
    plate(img, 960, 170, [("THE GRADE IS A LABEL.", 80, "old", CREAM)], P("k7", "label")(T) * out, pad=26); plate(img, 960, 330, [("THE LEARNING IS THE POINT.", 80, "old", AMB)], P("k7", "point")(T) * out, pad=26)
    if t > te: end_card(img, "For Whom the Bell (Curve) Tolls", t - te, D, sub="A THOUGHT EXPERIMENT · NOT A RECOMMENDATION", size=78, dim=.22)


SRC = ["The paper: Kashyap, R. (2019). For Whom the Bell (Curve) Tolls: A to F, Trade Your Grade Based on the Net Present Value of Friendships with Financial Incentives. The Journal of Private Equity, 22(3), 64–81.",
       "Every claim in this film is from that paper (sections 2 to 7 and its end-notes), listed line by line in the story’s research.md. The curve’s shares (top 20% A, next 30% B) and “less than 1%” are the paper’s. "
       "The class of twenty, Maya’s C and Theo’s B are the film’s. Emissions trading is described in outline from standard background. The charts are the film’s own drawings, not the paper’s figures."]


def s_sources(img, t, T, D):
    img.paste(backdrop("#1c1a2c", "#050408")); k = ease(t / .6); text(img, 960, 110, TITLE, 70, "old", CREAM, alpha=k); y = 220
    for para in SRC:
        for l in wrap(para, 30, "serif", 1600): text(img, 960, y, l, 30, "serif", CREAM, alpha=ease((t - .3) / .6)); y += 46
        y += 26
    text(img, 960, 660, "The grade trade is a thought experiment that the paper itself calls purely hypothetical.", 38, "serif-italic", AMB, alpha=ease((t - .6) / .6))
    text(img, 960, 720, "This film does not recommend trading grades. It is not financial advice.", 38, "serif-italic", AMB, alpha=ease((t - .6) / .6))
    text(img, 960, 830, "Maya, Theo and the professor are invented; no real person is drawn. No logo is shown. The narration is a computer voice.", 29, "serif-italic", GREY, alpha=ease((t - .8) / .6))
    text(img, 960, 880, "What was left out, and what could not be read in the paper’s figures and formulas, is listed in research.md.", 29, "serif-italic", GREY, alpha=ease((t - 1.0) / .6))


SHOTS = [
    shot(0, s_hall, cam="in", grade="neutral", tag="RESULTS DAY"),
    shot(S("o2") - .3, s_need, cam=cam(1.0, 1.06), grade="neutral"),
    shot(S("o3") - .3, s_list, cam=cam(1.0, 1.05, 0, 0, 0, 30), grade="warm"),
    shot(S("o4") - .3, s_runout, cam="still", grade="neutral"),
    shot(S("o5") - .3, s_how, cam="in", grade="tension"),
    shot(E("o5") + 1.8, s_title, cam="still", grade="neutral", trans="black", vig=.4),
    shot(S("p1") - .3, s_credit, cam=cam(1.0, 1.03), grade="neutral", trans="dissolve"),

    shot(C("a1"), card("I", "The Curve", "wave"), cam="still", grade="card", trans="black"),
    shot(N("a1"), s_course, cam="in", grade="warm", trans="black", tag="THE COURSE · BEFORE THE EXAM"),
    shot(S("a2") - .3, s_shared, cam="still", grade="neutral"),
    shot(S("a3") - .3, bellshot("share"), cam="still", grade="neutral"),
    shot(S("a4") - .3, bellshot("share"), cam=cam(1.0, 1.03), grade="neutral"),
    shot(S("a5") - .3, bellshot("name"), cam="still", grade="neutral", trans="dissolve"),
    shot(S("a6") - .3, bellshot("edge"), cam=cam(1.0, 1.07, 0, 0, 0, 20), grade="neutral"),
    shot(S("a7") - .3, s_fair, cam="in", grade="warm"),
    shot(S("a8") - .3, s_good, cam="still", grade="neutral"),
    shot(S("a9") - .3, s_but, cam="in", grade="storm"),

    shot(C("b1"), card("II", "What Nobody Intended", "bolt"), cam="still", grade="card", trans="black"),
    shot(N("b1"), s_three, cam=cam(1.02, 1.07), grade="warm", trans="black"),
    shot(S("b2") - .3, s_chase, cam="right", grade="neutral"),
    shot(S("b3") - .3, s_rivals, cam="in", grade="storm"),
    shot(S("b4") - .3, s_study, cam="still", grade="neutral"),
    shot(S("b5") - .3, s_lose, cam="in", grade="cold"),
    shot(S("b6") - .3, s_fixes, cam="still", grade="neutral"),
    shot(S("b7") - .3, s_stranger, cam="in", grade="tension"),

    shot(C("c1"), card("III", "The Grade Trade", "star"), cam="still", grade="card", trans="black"),
    shot(N("c1"), s_hypo, cam="in", grade="warm", trans="black"),
    shot(S("c2") - .3, s_factories, cam=cam(1.0, 1.03), grade="neutral"),
    shot(S("c4") - .3, s_whynot, cam="still", grade="neutral"),
    shot(S("c5") - .3, s_theo, cam="in", grade="warm", tag="THEO · ONE PLACE ABOVE MAYA"),
    shot(S("c6") - .3, s_swap, cam="still", grade="neutral"),
    shot(S("c7") - .3, s_pool, cam=cam(1.0, 1.05, 0, 0, 40, 0), grade="neutral"),
    shot(S("c8") - .3, s_licence, cam="in", grade="neutral"),
    shot(S("c9") - .3, s_gets, cam="still", grade="neutral"),
    shot(S("c10") - .3, s_gets, cam=cam(1.0, 1.04, 0, 0, 60, -40), grade="neutral"),
    shot(S("c11") - .3, s_share, cam="still", grade="neutral"),
    shot(S("c13") - .3, s_reverse, cam="still", grade="neutral"),

    shot(C("d1"), card("IV", "What Is a Grade Worth?", "sun"), cam="still", grade="card", trans="black"),
    shot(N("d1"), s_deal, cam="in", grade="warm", trans="black"),
    shot(S("d2") - .3, s_npv, cam="still", grade="neutral"),
    shot(S("d3") - .3, s_npv, cam=cam(1.0, 1.03, 0, 0, -20, 0), grade="neutral"),
    shot(S("d4") - .3, s_chart, cam="still", grade="neutral", trans="dissolve"),
    shot(S("d5") - .3, s_chart, cam=cam(1.0, 1.02), grade="neutral"),
    shot(S("d6") - .3, s_chart, cam=cam(1.02, 1.035), grade="neutral"),
    shot(S("d7") - .3, s_chart, cam=cam(1.035, 1.05), grade="neutral"),
    shot(S("d8") - .3, s_scale, cam="still", grade="neutral"),
    shot(S("d9") - .3, s_scale, cam=cam(1.0, 1.04), grade="neutral"),
    shot(S("d10") - .3, s_assume, cam="still", grade="neutral"),
    shot(S("d11") - .3, s_compass, cam="in", grade="neutral"),

    shot(C("e1"), card("V", "Would It Work?", "gear"), cam="still", grade="card", trans="black"),
    shot(N("e1"), s_onpaper, cam="in", grade="tension", trans="black"),
    shot(S("e2") - .3, s_lopsided, cam="still", grade="neutral"),
    shot(S("e3") - .3, s_cert, cam="in", grade="warm"),
    shot(S("e4") - .3, s_board, cam=cam(1.0, 1.04), grade="warm"),
    shot(S("e6") - .3, s_board, cam=cam(1.04, 1.08), grade="warm"),
    shot(S("e7") - .3, s_warn, cam="still", grade="neutral"),

    shot(C("f1"), card("VI", "The Real Lesson", "flame"), cam="still", grade="card", trans="black"),
    shot(N("f1"), s_why, cam="in", grade="warm", trans="black"),
    shot(S("f2") - .3, s_simpler, cam="in", grade="warm"),
    shot(S("f3") - .3, s_cutoff, cam="still", grade="neutral"),
    shot(S("f4") - .3, s_feedback, cam="in", grade="warm"),
    shot(S("f5") - .3, s_equity, cam="in", grade="neutral"),
    shot(S("f6") - .3, s_mountain, cam=cam(1.0, 1.05, 0, 20, 0, -10), grade="dawn", trans="dissolve"),
    shot(S("f7") - .3, s_yourself, cam=cam(1.05, 1.1, 0, -10, -20, -30), grade="dawn"),
    shot(S("f8") - .3, s_infinite, cam="still", grade="neutral"),
    shot(S("f10") - .3, s_markets, cam="still", grade="neutral"),
    shot(at("f10", "incentives", lead=.6), s_markets, cam=cam(1.0, 1.03), grade="neutral"),

    shot(C("k1"), card("", "Results Day, Again", "sun"), cam="still", grade="card", trans="black"),
    shot(N("k1"), s_back, cam="in", grade="neutral", trans="black", tag="RESULTS DAY"),
    shot(S("k2") - .3, s_nopool, cam="still", grade="tension"),
    shot(S("k3") - .3, s_whatfor, cam="in", grade="neutral"),
    shot(S("k4") - .3, s_still, cam="still", grade="neutral"),
    shot(S("k5") - .3, s_notes, cam="in", grade="warm", tag="THE NEXT MORNING"),
    shot(S("k6") - .3, s_coop, cam=cam(1.0, 1.04), grade="warm"),
    shot(S("k7") - .3, s_end, cam="in", grade="warm"),
    shot(E("k7") + 6.3, s_sources, cam="still", grade="card", trans="black"),
]

if __name__ == "__main__":
    run_shots(SHOTS, cast=sheet)
