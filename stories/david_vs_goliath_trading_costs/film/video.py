"""David vs Goliath: you against the markets. A film that explains one paper (Kashyap 2020, see ../research.md) to a newcomer.
One draw function per shot; every start comes from the narration (S, E, Wd in kit.py look a line up by its id in script.json).
Every figure, quote and claim on screen is from ../research.md: change the two together. The charts are diagrams with no scale.
Maya and the seller are invented; the giant is a metaphor for the market and nothing is ever done to it. No logo is drawn."""
import da2
from da2 import *
import sfkit
from sfkit import DUR
from cast import *
from kit import *
from pieces import *

da2.GRAIN = 1.0                                                             # light grain: keeps the MP4 small

PAPER_SRC = "Kashyap (2020)"
IMP_D, TIM_D = "#a8650a", "#2a66a8"                                         # the two colours, dark enough to read on paper


def card(numeral, title, emblem):
    def s_card(img, t, T, D): chapter_card(img, t, D, numeral, title, emblem, fade=.4)
    return s_card


def C(i): return S(i) - 3.3                                                 # a chapter card: it ends just before its first line begins
def N(i): return S(i) - .3                                                  # ... and the chapter's first shot fades up here
def at(i, w, nth=0, lead=.25): return Wd(i, w, nth) - lead                  # a little before a word, so the picture is there as it is said
def P(i, w, nth=0, d=.45, lead=.25): return lambda T: pop(T, at(i, w, nth, lead), d)


def stamp(img, x, y, s, T, t0, size=70, color=RED, rot=-10):
    """A rubber stamp that lands at t0 with a small scale-pop."""
    t = T - t0
    if t < 0: return
    sc = 1 + 1.2 * (1 - ease(t / .16)); sp = stamp_mark(s, color, size).rotate(rot, resample=Image.BICUBIC, expand=True)
    if sc > 1.01: sp = sp.resize((int(sp.width * sc), int(sp.height * sc)), Image.BICUBIC)
    put(img, sp, x, y, "mm", alpha=clamp(t / .1))


def head(img, rows, k=1.0, y=120, x=960):
    """The line of type at the top of a diagram."""
    plate(img, x, y, rows, k, bg=None)


def path(img, box, vals, k=1.0, color=CREAM, w=6, lo=None, hi=None, dot=True, split=None, color2=RED):
    """A line chart of vals inside box, drawn as far as k. split: values below this level are drawn in color2."""
    x0, y0, x1, y1 = box; lo = min(vals) if lo is None else lo; hi = max(vals) if hi is None else hi; n = len(vals) - 1
    Y = lambda v: y1 - (y1 - y0) * (v - lo) / ((hi - lo) or 1)
    m = max(1, int(n * clamp(k))); pts = [(x0 + (x1 - x0) * i / n, Y(vals[i])) for i in range(m + 1)]
    with Pen((x0 - 20, y0 - 20, x1 + 20, y1 + 20)).on(img) as p:
        if len(pts) > 1:
            p.line(pts, OUT, w + 5); p.line(pts, color, w)
            if split is not None:
                low = [q for q, v in zip(pts, vals) if v < split]
                if len(low) > 1: p.line(low, color2, w)
        if dot: p.ell((pts[-1][0] - 11, pts[-1][1] - 11, pts[-1][0] + 11, pts[-1][1] + 11), CREAM, 3)
    return pts[-1]


# ------------------------------------------------------------------ the cold open
def s_open(img, t, T, D):
    img.paste(trading_room()); maya_at_desk(img, T, line_k=clamp(t / 2.4 + .15), expr="worried" if T > at("o1", "problem") else "neutral")


@static
def order_table():
    im = tabletop(kind="felt", wood="#1f3a34").copy()
    place(im, ticket((("BUY", 56, "sans-bold"), ("100,000 SHARES", 70, "old"), ("before the closing bell", 42, "serif-italic")), w=760), 900, 520, -5); return im


def s_order(img, t, T, D):
    img.paste(order_table()); stamp(img, 1370, 290, "TODAY", T, at("o2", "before"), 84, RED, -12)
    source(img, "an invented order · its size is the one in the paper’s own example", pop(t, .8, .6), y=1010)


FAST = [0, 0, .1, .1, .42, .42, .5, .5, .86, .86, .93, .93, 1.3, 1.3]


def s_fast(img, t, T, D):
    img.paste(ground("stress")); box = (760, 300, 1700, 860); k = clamp(t / (D * .7))
    with Pen((box[0] - 20, box[1] - 20, box[2] + 20, box[3] + 60)).on(img) as p:
        p.line([(box[0], box[1]), (box[0], box[3]), (box[2], box[3])], GREY, 3)
        for i in range(3):                                                           # her three big buys, as blocks along the floor
            kk = clamp(k * 3.4 - i)
            if kk > 0: bx = box[0] + 130 + i * 300; h = 150 * ease(kk); p.rbox((bx, box[3] - 14 - h, bx + 150, box[3] - 14), 10, IMP, 4)
    path(img, (box[0], box[1] + 40, box[2] - 40, box[3] - 200), FAST, k, DOWNC, 8)
    calm(img, MAYA, 380, 1100, h=760, T=T, expr="worried", face=1)
    head(img, [SM("BUY FAST", IMP, 10, 50)], pop(t, .1, .4), y=130, x=1230); plate(img, 1230, 215, [IT("her own order pushes the price up", 40, CREAM)], P("o3", "pushes")(T), bg=None)
    text(img, box[0] - 14, box[1] + 10, "PRICE", 26, "sans-bold", GREY, "rm", 4)


DRIFT = [v + i * .16 for i, v in enumerate(walk(11, 40, 0, .5))]


def s_wait(img, t, T, D):
    img.paste(ground("cold")); box = (760, 300, 1700, 860); k = clamp(t / (D * .8) + .05)
    with Pen((box[0] - 20, box[1] - 20, box[2] + 20, box[3] + 20)).on(img) as p:
        p.line([(box[0], box[1]), (box[0], box[3]), (box[2], box[3])], GREY, 3); dashed(p, (box[0] + 10, box[3] - 120), (box[2], box[3] - 120), CREAM, 3)
    path(img, (box[0], box[1] + 40, box[2] - 40, box[3] - 120), DRIFT, k, TIM, 8, lo=0)
    calm(img, MAYA, 380, 1100, h=760, T=T, expr="neutral", face=1)
    head(img, [SM("WAIT", TIM, 10, 50)], pop(t, .1, .4), y=130, x=1230); plate(img, 1230, 215, [IT("the price can drift away on its own", 40, CREAM)], P("o4", "drift")(T), bg=None)
    text(img, box[0] - 14, box[1] + 10, "PRICE", 26, "sans-bold", GREY, "rm", 4)


def s_hers(img, t, T, D):
    img.paste(trading_room(blur=10, dim=.55)); calm(img, MAYA, 640, 1100, h=900, T=T, expr="worried", face=1)
    k = pop(t, .15, .5); place(img, bill((("HER OWN BUYING", "?", IMP_D), ("EVERYONE ELSE", "?", TIM_D)), w=560), 1400, 520 + (1 - k) * 30, 6, alpha=k)
    slam(img, "?", T - at("o5", "which"), size=300, y=880, color=IMP, x=1400)


@static
def title_base():
    im = backdrop("#221a2a", "#050408", glow_at=(1400, 620), glow_c="#8a3a3a", glow_r=820, glow_k=.8).copy(); return im


def s_title(img, t, T, D):
    img.paste(title_base()); giant(img, 1400, 1090, 730, T); crowd(img, 1100, n=13, h=150, seed=4, rim=DOWNC, T=T, x0=880)
    glow(img, 400, 1000, 260, IMP, .35); figure(img, 400, 1010, 250, "stand", face=1, rim=IMP, T=T)
    big(img, 960, 170, "DAVID vs GOLIATH", 156, CREAM, ease(t / .5))
    plate(img, 960, 310, [IT("you against the markets: who really moved the price?", 54, CREAM)], pop(t, .6, .6), bg=None)
    plate(img, 560, 560, [SM("WHAT YOU DID TO THE PRICE", IMP, 6, 30), SM("WHAT EVERYONE ELSE DID", TIM, 6, 30), SM("AND HOW TO TELL THEM APART", CREAM, 6, 30)], pop(t, 1.5, .6), bg=None, align="m")


@static
def credit_table():
    im = tabletop(wood="#4a3424").copy(); place(im, paper_page(), 520, 560, -4); return im


def s_credit(img, t, T, D):
    img.paste(credit_table()); x = 1340
    plate(img, x, 250, [SM("THE PAPER THIS FILM EXPLAINS", AMB, 6, 30)], pop(t, .2, .5))
    plate(img, x, 560, [SF("Ravi Kashyap", 64), IT("David vs Goliath (You against the Markets),", 36, CREAM), IT("A Dynamic Programming Approach to Separate", 36, CREAM), IT("the Impact and Timing of Trading Costs", 36, CREAM),
                        SM("PHYSICA A: STATISTICAL MECHANICS", GREY, 3, 26), SM("AND ITS APPLICATIONS, 545, 122848 · 2020", GREY, 3, 26)], pop(t, .5, .6), pad=30)
    source(img, "the page is a drawing, not the journal’s layout", pop(t, 1.2, .6), y=1010, x=x)


# ------------------------------------------------------------------ I. The giant
def s_old(img, t, T, D):
    img.paste(exterior(sky="sunset", hills=2, n_trees=0, sun=(960, 700), horizon=860, seed=2))
    giant(img, 1380, 900, 620, T, rim="#f6c56a", bars=False); figure(img, 500, 900, 190, "stand", face=1, rim="#f6c56a", T=T)


def s_market(img, t, T, D):
    img.paste(ground("stress")); giant(img, 960, 1100, 860, T); crowd(img, 1100, n=17, h=210, seed=2, rim=DOWNC, T=T)
    plate(img, 400, 300, [SM("THE GIANT", CREAM, 8, 34), SF("is the market", 50)], P("a3", "giant")(T)); plate(img, 1530, 300, [SM("EVERYONE ELSE", TIM, 8, 34), IT("buying and selling at once", 38, CREAM)], P("a3", "everyone")(T))


RUNGS = [(820, 4), (700, 3), (580, 3), (460, 2), (340, 2)]                       # five price levels, and how many sellers wait at each (a diagram)


def ladder(img, T, lvl, dimk=1.0):
    with Pen((640, 260, 1700, 880)).on(img) as p:
        p.line([(700, 860), (700, 290)], GREY, 3); p.poly([(700, 270), (688, 300), (712, 300)], GREY, 0)
        for i, (y, n) in enumerate(RUNGS):
            on = lvl >= i - .001; p.line([(760, y), (1640, y)], mix((70, 70, 78), CREAM, .6 if on else 0), 4)
            for j in range(n): person_icon(p, 1120 + j * 130, y - 44, 38, UPC if on else (84, 88, 100))
        f = clamp(lvl / 4); yb = lerp(RUNGS[0][0], RUNGS[-1][0], f) if lvl == int(lvl) else lerp(RUNGS[int(lvl)][0], RUNGS[min(4, int(lvl) + 1)][0], ease(lvl - int(lvl)))
        p.poly([(770, yb - 46), (960, yb - 46), (1000, yb - 12), (960, yb + 22), (770, yb + 22)], IMP, 4); p.text(866, yb - 12, "HER BID", 30, "sans-bold", OUT, "mm", 3)
    text(img, 700, 244, "PRICE", 26, "sans-bold", GREY, "mm", 4); text(img, 1440, 900, "SELLERS, WAITING AT THEIR PRICES", 26, "sans-bold", GREY, "mm", 4)


def s_bid(img, t, T, D):
    img.paste(ground("ink")); lvl = clamp((T - at("a4", "bid")) / (E("a4") - at("a4", "bid") + .4)) * 4 if T > at("a4", "bid") else 0
    ladder(img, T, lvl); chibi(img, MAYA, 360, 950, h=470, T=T, face=1, expr="worried", arms="up" if lvl > 0 else "hips")
    head(img, [SM("TO BUY A LOT, IN A HURRY: BID HIGHER", CREAM, 6, 38)], pop(t, .2, .5), y=110)


def term(img, T, t0, word_, color, quote, src, y=330):
    """A term arriving: the words large, the paper's own definition under them, and where it says so."""
    big(img, 960, y, word_, 150, color, pop(T, t0, .35), scale=1.25 - .25 * pop(T, t0, .3))
    plate(img, 960, y + 170, [IT(quote, 52, CREAM)], pop(T, t0 + .5, .5), bg=None); source(img, src, pop(T, t0 + .9, .5), y=y + 250)


FEET = [(330 + i * 160, 880 + (26 if i % 2 else -26), math.pi / 2) for i in range(9)]


def s_impact(img, t, T, D):
    img.paste(ground("gold")); footprints(img, FEET, clamp(t / 2.6 + .25), IMP, 1.5)
    head(img, [SM("THE PUSH FROM HER OWN BUYING", CREAM, 8, 38)], pop(t, .1, .4), y=170)
    term(img, T, at("a5", "market"), "MARKET IMPACT", IMP, "the price move caused by your own trades", PAPER_SRC + ", abstract: “price move caused by their actions”", y=400)


@static
def ticket_table():
    im = tabletop(kind="cloth", wood="#3a3040").copy()
    place(im, ticket((("STATION A  to  STATION B", 46, "sans-bold"), ("one journey · today’s fare", 40, "serif-italic")), head="TRAIN TICKET", color="#ecd9a8", w=780), 960, 500, 7); return im


def s_ticket(img, t, T, D):
    img.paste(ticket_table()); place(img, coin(mark=""), 520 + 3 * math.sin(T * 2), 820, 0); place(img, coin(r=38, mark=""), 610, 880 + 2 * math.sin(T * 2.3), 0)
    source(img, "the paper’s own picture of impact · " + PAPER_SRC + ", section 2.1", pop(t, .6, .6), y=1010)


def s_fare(img, t, T, D):
    img.paste(ground("cold")); n = 3 + int(clamp((T - at("a7", "more")) / 2.2) * 9) if T > at("a7", "more") else 3; f = ease(clamp((T - at("a7", "fare")) / 1.6))
    tx = lerp(560, 660, clamp(t / D))
    with Pen((200, 260, 1760, 900)).on(img) as p:
        p.line([(260, 760), (1660, 760)], GREY, 6)
        for i in range(24): p.line([(280 + i * 60, 748), (280 + i * 60, 772)], (110, 108, 100), 4)
        for x, s in ((330, "A"), (1590, "B")): p.rect((x - 80, 600, x + 80, 748), "#3a4658", 4); p.poly([(x - 100, 600), (x, 540), (x + 100, 600)], "#6a4a3a", 4); p.text(x, 676, s, 60, "old", CREAM, "mm")
        p.rbox((tx, 640, tx + 330, 744), 18, "#2f6f7a", 5)
        for i in range(4): p.rbox((tx + 24 + i * 76, 660, tx + 80 + i * 76, 706), 6, "#bfe0ff", 3)
        for i in range(2): p.ell((tx + 50 + i * 190, 730, tx + 100 + i * 190, 780), "#22252e", 4)
        for i in range(n): person_icon(p, 470 + (i % 6) * 62, 560 - (i // 6) * 96, 30, IMP if i >= 3 else CREAM)
        gx = 1180; p.rbox((gx, 330, gx + 70, 600), 10, (24, 25, 30), 4); h = 60 + 190 * f; p.rbox((gx + 8, 592 - h, gx + 62, 592), 6, DOWNC, 3)
    text(img, 1215, 296, "THE FARE", 28, "sans-bold", CREAM, "mm", 4)
    plate(img, 620, 250, [SM("MORE PEOPLE WANT THE JOURNEY", IMP, 5, 30)], P("a7", "more")(T)); plate(img, 1470, 420, [SM("THE FARE RISES", DOWNC, 5, 30)], P("a7", "fare")(T))
    plate(img, 960, 940, [SM("EVERYONE ON BOARD PAYS IT", CREAM, 6, 34)], P("a7", "everyone")(T))


def s_crowd(img, t, T, D):
    img.paste(trading_room()); maya_at_desk(img, T, arms="down", color=TIM, speed=1.6, expr="neutral"); crowd(img, 1110, n=15, h=190, seed=7, rim=TIM, T=T * 2)
    head(img, [SM("SHE DOES NOTHING. THE PRICE STILL MOVES.", CREAM, 5, 34)], P("a8", "moves")(T), y=110, x=760)


def s_timing(img, t, T, D):
    img.paste(ground("cold")); giant(img, 960, 1150, 430, T, rim=TIM, k=.6); crowd(img, 1100, n=17, h=170, seed=2, rim=TIM, T=T)
    head(img, [SM("THE MOVES SHE DID NOT MAKE", CREAM, 8, 38)], pop(t, .1, .4), y=150)
    term(img, T, at("a9", "market"), "MARKET TIMING", TIM, "the price move caused by everyone else", PAPER_SRC + ", abstract")


# ------------------------------------------------------------------ II. The bill
def s_close(img, t, T, D):
    img.paste(trading_room("dusk")); maya_at_desk(img, T, expr="worried", arms="hips", color=DOWNC, speed=.2)


def s_paper(img, t, T, D):
    img.paste(ground("ink")); buys(img, T=T, dots=0, dec=clamp(t / .8 + .3), plan=clamp((T - at("b2", "one")) / 1.4))
    head(img, [SM("ON PAPER", CREAM, 10, 44), IT("every share at the price she decided on", 40, GREY)], pop(t, .1, .5), y=130)


def s_real(img, t, T, D):
    img.paste(ground("ink")); buys(img, T=T, dots=clamp((T - at("b3", "paid")) / (E("b3") - at("b3", "paid") - .3)) * 8, plan=1)
    head(img, [SM("IN REALITY", DOWNC, 10, 44), IT("a different price for each slice", 40, GREY)], pop(t, .1, .5), y=130)


def s_shortfall(img, t, T, D):
    img.paste(ground("ink")); buys(img, T=T, dots=8, plan=1, gap=P("b4", "gap", d=.8)(T))
    head(img, [SM("IMPLEMENTATION SHORTFALL", DOWNC, 6, 50), IT("the gap between the paper plan and the real result", 40, CREAM)], P("b4", "implementation")(T), y=130)
    source(img, "a diagram, no scale · the name is Perold’s (1988), as the paper cites it · " + PAPER_SRC + ", section 3.3", pop(t, 1.0, .6), y=1010)


@static
def bill_table():
    im = tabletop(kind="felt", wood="#2a3340").copy()
    place(im, bill((("PAPER PLAN", "one price", None), ("REAL RESULT", "many prices", None), ("SHORTFALL", "the gap", "#a8322e")), foot="reason: not stated", w=680), 800, 530, -5); return im


def s_why(img, t, T, D):
    img.paste(bill_table()); stamp(img, 1400, 420, "HOW MUCH", T, at("b5", "how"), 70, (60, 96, 50), -8); stamp(img, 1400, 680, "WHY?", T, at("b5", "why"), 120, RED, 8)


TRAIL = [(250 + i * 78, 960 - i * 8 + (20 if i % 2 else -20), math.pi / 2 - .1) for i in range(5)]


def s_foot(img, t, T, D):
    img.paste(ground("stress")); sh = math.sin(T * 1.1) * 26
    giant(img, 1400 + sh, 1090, 800, T); footprints(img, TRAIL, clamp(t / 1.5 + .3), IMP, 1.0); glow(img, 700, 900, 220, IMP, .25); figure(img, 700, 960, 300, "walk", face=1, rim=IMP, T=T * .8)
    plate(img, 520, 330, [SM("HER OWN FOOTSTEPS?", IMP, 6, 40)], P("b6", "her")(T)); plate(img, 1000, 520, [SM("OR THE GIANT, SHIFTING ITS WEIGHT?", TIM, 5, 34)], P("b6", "giant")(T))


@static
def models_table():
    im = tabletop(wood="#3c2c22").copy()
    place(im, note("1998", ["Bertsimas and Lo", "“Optimal control of", "execution costs”"], 520, size=38, head_size=34, pinned=False), 470, 420, -6)
    place(im, note("2001", ["Almgren and Chriss", "“Optimal execution of", "portfolio transactions”"], 560, size=38, head_size=34, pinned=False), 660, 760, 4); return im


def s_models(img, t, T, D):
    img.paste(models_table()); k = P("b7", "do")(T)
    pinned(img, note("THE PAPER’S POINT", ["They do not show a trader", "how she is doing", "against everyone else."], 720, color="#f6e58a", size=42, head_size=30, pinned=False, foot="Kashyap (2020), section 2.2"), 1380, 520, 5, k)
    source(img, "two of the earlier models the paper builds on", pop(t, .6, .6), y=1020, x=600)


# ------------------------------------------------------------------ III. The split
@static
def felt(): return tabletop(kind="felt", wood="#23363a").copy()


def s_split(img, t, T, D):
    img.paste(felt()); k = ease(clamp((T - at("c1", "split")) / .9)); dx = lerp(262, 400, k); r = 6 * k
    place(img, note("MARKET IMPACT", ["the price move", "your own trades caused"], 520, size=42, head_size=40, pinned=False, head_color=IMP_D), 960 - dx, 560, r)
    place(img, note("MARKET TIMING", ["the price move", "everyone else caused"], 520, size=42, head_size=40, pinned=False, head_color=TIM_D), 960 + dx, 560, -r)
    head(img, [SM("ONE BILL, SPLIT IN TWO", CREAM, 8, 44)], pop(t, .2, .5), y=170)


def s_follow(img, t, T, D):
    img.paste(ground("ink")); buys(img, T=T, dots=clamp(t / (D - .8)) * 8)
    head(img, [SM("MAYA’S OWN PURCHASES, IN ORDER", CREAM, 6, 40)], pop(t, .1, .5), y=130)


def s_jump(img, t, T, D):
    img.paste(ground("ink")); t0 = at("c3", "higher"); buys(img, T=T, dots=8, up=clamp((T - t0) / (E("c3") - t0)))
    head(img, [SM("LANDS HIGHER THAN HER LAST BUY", CREAM, 6, 38)], P("c3", "higher")(T), y=110); plate(img, 960, 190, [SM("THAT JUMP = HER IMPACT", IMP, 6, 38)], P("c3", "jump")(T), bg=None)
    source(img, "a diagram, no scale · " + PAPER_SRC + ", sections 2.1 and 3.4", pop(t, 1.0, .6), y=1010)


def s_fall(img, t, T, D):
    img.paste(ground("ink")); buys(img, T=T, dots=8, up=1, down=clamp((T - at("c4", "falls")) / 1.4))
    head(img, [SM("THE PRICE FALLS", TIM, 6, 38)], pop(t, .1, .4), y=110); plate(img, 960, 190, [SM("SHE IS NOT CHARGED", CREAM, 6, 38)], P("c4", "not")(T), bg=None)


def s_sides(img, t, T, D):
    img.paste(ground("calm")); chibi(img, MAYA, 520, 930, h=460, T=T, face=1, expr="neutral", arms="hold"); chibi(img, SELLER, 1400, 930, h=460, T=T, face=-1, expr="worried" if T > at("c5", "falling") else "neutral", arms="hold")
    text(img, 520, 985, "THE BUYER", 30, "sans-bold", GREY, "mm", 5); text(img, 1400, 985, "THE SELLER", 30, "sans-bold", GREY, "mm", 5)
    k = ease(clamp((T - at("c5", "falling")) / 1.2)); y = lerp(430, 640, k)
    with Pen((840, 360, 1080, 760)).on(img) as p:
        p.line([(960, 420), (960, y)], OUT, 14); p.line([(960, 420), (960, y)], TIM, 8); p.poly([(960, y + 40), (930, y), (990, y)], TIM, 4)
    text(img, 960, 390, "THE PRICE", 28, "sans-bold", CREAM, "mm", 4)
    head(img, [SM("EVERY TRADE HAS TWO SIDES", CREAM, 8, 42)], P("c5", "every")(T), y=130); plate(img, 1400, 330, [SM("A FALL IS THE SELLER’S IMPACT", IMP, 5, 30)], P("c5", "seller's")(T))
    source(img, PAPER_SRC + ", section 2.1", pop(t, 1.0, .6), y=1040)


def s_left(img, t, T, D):
    img.paste(ground("ink")); x0, x1, y0, y1 = 330, 1590, 440, 600; xm = lerp(x0, x1, .56); k = ease(clamp((T - at("c6", "left")) / 1.0))
    with Pen((x0 - 20, y0 - 20, x1 + 20, y1 + 20)).on(img) as p:
        p.rbox((x0, y0, x1, y1), 14, (24, 25, 30), 4, CREAM); p.rbox((x0 + 8, y0 + 8, xm, y1 - 8), 8, IMP, 3)
        if k > .02: p.rbox((xm + 8, y0 + 8, lerp(xm + 30, x1 - 8, k), y1 - 8), 8, TIM, 3)
    text(img, 960, 370, "THE WHOLE BILL: IMPLEMENTATION SHORTFALL", 32, "sans-bold", CREAM, "mm", 5)
    text(img, (x0 + xm) / 2, 660, "HER IMPACT", 36, "sans-bold", IMP, "mm", 5); text(img, (xm + x1) / 2, 660, "MARKET TIMING", 36, "sans-bold", TIM, "mm", 5, alpha=k)
    plate(img, (xm + x1) / 2, 740, [IT("everything left over", 42, CREAM)], k, bg=None); source(img, "a diagram: the proportions are not data", pop(t, .8, .6), y=1010)


def s_subtract(img, t, T, D):
    img.paste(ground("ink")); y = 430
    plate(img, 400, y, [SM("MARKET TIMING", TIM, 5, 40)], pop(t, .1, .4), pad=30); text(img, 660, y, "=", 80, "old", CREAM, "mm", alpha=pop(t, .3, .4))
    plate(img, 900, y, [SM("SHORTFALL", DOWNC, 5, 40)], pop(t, .4, .4), pad=30); text(img, 1110, y, "−", 80, "old", CREAM, "mm", alpha=pop(t, .6, .4))
    plate(img, 1420, y, [SM("MARKET IMPACT", IMP, 5, 40)], pop(t, .7, .4), pad=30)
    plate(img, 960, 640, [IT("not measured directly: worked out from the other two", 46, CREAM)], P("c7", "found")(T), bg=None); source(img, PAPER_SRC + ", sections 2 and 3.4", pop(t, 1.0, .6), y=740)


def jump_arrow(img, x, k=1.0):
    if k <= .01: return
    with Pen((x - 60, 250, x + 60, 470)).on(img) as p: p.line([(x, 450), (x, 450 - 130 * ease(k))], OUT, 16); p.line([(x, 450), (x, 450 - 130 * ease(k))], DOWNC, 10); p.poly([(x, 280 + 130 * (1 - ease(k))), (x - 34, 330 + 130 * (1 - ease(k))), (x + 34, 330 + 130 * (1 - ease(k)))], DOWNC, 4)
    text(img, x + 80, 330, "THE PRICE JUMPS", 28, "sans-bold", DOWNC, "lm", 4, alpha=k)


BX = lambda i: 300 + (i + .5) * 165


def s_simple(img, t, T, D):
    img.paste(ground("ink")); hot = T > at("c9", "only")
    blocks(img, 8, lambda i: "bought" if i < 2 else ("now+" if hot else "now") if i == 2 else "pending"); jump_arrow(img, BX(2), pop(t, .3, .5))
    for x, s in ((BX(.5), "BOUGHT"), (BX(2), "NOW"), (BX(5), "STILL TO BUY")): text(img, x, 650, s, 26, "sans-bold", GREY, "mm", 4)
    head(img, [SM("THE SIMPLE VERSION", CREAM, 8, 42)], pop(t, .1, .4), y=120); plate(img, 960, 790, [IT("the jump is charged only to the shares bought in that moment", 44, CREAM)], P("c9", "only")(T), bg=None)
    source(img, PAPER_SRC + ", section 3.4", pop(t, 1.0, .6), y=1010)


def s_full(img, t, T, D):
    img.paste(ground("ink")); n = 0 if T < at("c10", "every") else 1 + int(clamp((T - at("c10", "every")) / 1.6) * 5.99)
    blocks(img, 8, lambda i: "bought" if i < 2 else "now+" if i == 2 else ("pending+" if i - 2 <= n and n else "pending")); jump_arrow(img, BX(2), 1)
    for x, s in ((BX(.5), "BOUGHT"), (BX(2), "NOW"), (BX(5), "STILL TO BUY")): text(img, x, 650, s, 26, "sans-bold", GREY, "mm", 4)
    head(img, [SM("THE FULLER VERSION", CREAM, 8, 42)], pop(t, .1, .4), y=120); plate(img, 960, 790, [IT("charged to every share she still has to buy", 44, CREAM)], P("c10", "every")(T), bg=None)
    source(img, "the paper calls this “a more realistic approach” · " + PAPER_SRC + ", section 3.5", P("c10", "because")(T), y=1010)


def s_zero(img, t, T, D):
    img.paste(ground("calm")); a = ease(clamp((T - at("c11", "impact")) / .9)); b = ease(clamp((T - at("c11", "timing")) / .9)); y = 560
    with Pen((380, 240, 1400, 880)).on(img) as p:
        if a > .02: p.rbox((560, y - 250 * a, 820, y), 8, IMP, 4)
        if b > .02: p.rbox((940, y, 1200, y + 250 * b), 8, TIM, 4)
        p.line([(420, y), (1340, y)], CREAM, 5)
    text(img, 690, y + 50, "ALL TRADERS’ IMPACT", 28, "sans-bold", IMP, "mm", 3, alpha=a); text(img, 1070, y - 44, "ALL TRADERS’ TIMING", 28, "sans-bold", TIM, "mm", 3, alpha=b)
    text(img, 380, y, "0", 50, "old", CREAM, "mm")
    with Pen((400, 870, 1360, 960)).on(img) as p:
        for i in range(12): person_icon(p, 470 + i * 74, 915, 30, IMP if i % 2 == 0 else TIM)
    text(img, 880, 990, "EVERY TRADER, BUYERS AND SELLERS", 26, "sans-bold", GREY, "mm", 4)
    big(img, 1620, y, "= 0", 190, CREAM, P("c11", "zero")(T))
    head(img, [SM("TRADING COSTS ARE A ZERO SUM GAME", CREAM, 6, 40)], pop(t, .1, .4), y=120)
    source(img, "Theorem 1: in any time interval, across all participants · " + PAPER_SRC + ", section 3.6 · a diagram", pop(t, 1.0, .6), y=1046)


def s_mirror(img, t, T, D):
    img.paste(ground("calm")); chibi(img, MAYA, 470, 900, h=440, T=T, face=1, expr="smile", arms="hold"); chibi(img, SELLER, 1450, 900, h=440, T=T, face=-1, expr="smile", arms="hold")
    k = pop(t, .2, .5); plate(img, 470, 300, [SM("HER IMPACT", IMP, 6, 38)], k); plate(img, 1450, 300, [SM("HIS TIMING", TIM, 6, 38)], P("c12", "other")(T))
    arrow(img, (660, 300), (1260, 300), CREAM, clamp((T - at("c12", "is")) / .6), 7, 26)
    plate(img, 960, 990, [IT("“the impact for the buyer shows up as timing for the seller and vice versa”", 38, CREAM)], pop(t, 1.0, .6), bg=None); source(img, PAPER_SRC + ", section 3.6", pop(t, 1.3, .6), y=1045)


# ------------------------------------------------------------------ IV. The plan
MINI = (1050, 560, 1790, 700)


def s_plan(img, t, T, D):
    img.paste(trading_room(blur=9, dim=.6)); calm(img, MAYA, 560, 1100, h=880, T=T, expr="neutral", face=1)
    plate(img, 1420, 330, [SM("THE SECOND IDEA", AMB, 8, 32), SF("How much to buy,", 54), SF("and when?", 54)], pop(t, .2, .5), pad=30)
    slots(img, 6, "dim", box=MINI, k=clamp(t / 1.6)); bells(img, MINI, pop(t, 1.2, .5), "OPEN", "CLOSE")


@static
def bellman_table():
    im = tabletop(wood="#4a3424").copy()
    place(im, note("DYNAMIC PROGRAMMING", ["Break a big problem", "into smaller ones,", "and solve them in turn."], 760, size=52, head_size=44, pinned=False, foot="developed by Richard Bellman"), 660, 540, -4); return im


def s_bellman(img, t, T, D):
    img.paste(bellman_table()); stat(img, T, at("d2", "nineteen"), "1950s", ["WHEN THE METHOD", "WAS DEVELOPED"], "", AMB, x=1440, y=440, size=190, unit_size=34)
    source(img, PAPER_SRC + ", footnote 9", pop(t, .8, .6), y=1010)


def back_arrow(img, k, y=330, x0=1640, x1=300, color=IMP, label=None):
    arrow(img, (x0, y), (x1, y), color, k, 8, 28)
    if label: text(img, (x0 + x1) / 2, y - 44, label, 28, "sans-bold", color, "mm", 5, alpha=clamp(k * 2))


def s_last(img, t, T, D):
    img.paste(ground("ink")); on = T > at("d3", "last"); slots(img, 6, lambda i: "lit" if i == 5 and on else "dim"); bells(img)
    plate(img, 1560, 300, [SM("SOLVE THIS ONE FIRST", IMP, 5, 32)], P("d3", "last")(T)); back_arrow(img, clamp((T - at("d3", "first")) / 1.2), y=880, x0=1440, label="THEN WORK BACKWARDS")
    head(img, [SM("THE TRICK", CREAM, 10, 44)], pop(t, .1, .4), y=130)


STOPS = [(330, "HOME"), (740, "BUS"), (1150, "TRAIN"), (1560, "ARRIVE")]


def s_journey(img, t, T, D):
    img.paste(ground("dawn")); y = 640
    with Pen((200, 380, 1720, 760)).on(img) as p:
        dashed(p, (260, y + 50), (1660, y + 50), GREY, 5, 26, 16)
        x = STOPS[0][0]; p.rect((x - 70, y - 90, x + 70, y + 40), "#6a5a4a", 4); p.poly([(x - 90, y - 90), (x, y - 160), (x + 90, y - 90)], "#8a3a34", 4); p.rect((x - 18, y - 30, x + 18, y + 40), "#3a2a20", 3)
        x = STOPS[1][0]; p.rbox((x - 100, y - 80, x + 100, y + 20), 16, "#c9a23a", 4); p.rbox((x - 84, y - 64, x + 30, y - 20), 6, "#bfe0ff", 3); p.ell((x - 70, y, x - 26, y + 44), "#22252e", 4); p.ell((x + 30, y, x + 74, y + 44), "#22252e", 4)
        x = STOPS[2][0]; p.rbox((x - 120, y - 90, x + 120, y + 16), 18, "#2f6f7a", 4)
        for i in range(3): p.rbox((x - 100 + i * 70, y - 70, x - 50 + i * 70, y - 26), 6, "#bfe0ff", 3)
        for i in range(2): p.ell((x - 86 + i * 120, y - 4, x - 42 + i * 120, y + 40), "#22252e", 4)
        x = STOPS[3][0]; p.line([(x - 30, y + 44), (x - 30, y - 170)], CREAM, 8); p.poly([(x - 26, y - 170), (x + 90, y - 136), (x - 26, y - 100)], IMP, 4)
    for x, s in STOPS: text(img, x, y + 110, s, 30, "sans-bold", IMP if s == "ARRIVE" else CREAM, "mm", 5)
    t0 = at("d4", "backwards", lead=.5)
    for i in range(3):
        k = clamp((T - t0 - i * .8) / .7); a, b = STOPS[3 - i][0], STOPS[2 - i][0]; arrow(img, (a - 120, 400), (b + 120, 400), IMP, k, 7, 24)
        text(img, (a + b) / 2, 350, ("DECIDE THIS LEG FIRST", "THEN THIS", "THEN THIS")[i], 26, "sans-bold", IMP, "mm", 4, alpha=clamp(k * 2))
    head(img, [SM("PLAN THE JOURNEY BACKWARDS", CREAM, 8, 42)], pop(t, .1, .4), y=130); plate(img, 960, 880, [IT("start from the moment you must arrive", 44, CREAM)], P("d4", "moment")(T), bg=None)


def s_slots(img, t, T, D):
    img.paste(ground("ink")); slots(img, 8, "dim", k=clamp(t / (D - .9) + .12)); bells(img, k=pop(t, .2, .5))
    head(img, [SM("MAYA’S TIME, CUT INTO SLOTS", CREAM, 8, 42)], pop(t, .1, .4), y=150); source(img, "eight are drawn here; the paper’s example uses twenty", pop(t, .8, .6), y=1010)


def s_nochoice(img, t, T, D):
    img.paste(ground("ink")); f = .86 * ease(clamp((T - at("d6", "buy")) / .9)); slots(img, 8, lambda i: "lit" if i == 7 else "dim", lambda i: f if i == 7 else None); bells(img)
    plate(img, 1500, 300, [SM("THE LAST SLOT", IMP, 6, 34), IT("no choice: buy whatever is left", 38, CREAM)], P("d6", "no")(T)); head(img, [SM("START AT THE END", CREAM, 8, 42)], pop(t, .1, .4), y=130)
    source(img, PAPER_SRC + ", section 4.1", pop(t, 1.0, .6), y=1010)


def s_before(img, t, T, D):
    img.paste(ground("ink")); a = .44 + .22 * math.sin((T - S("d7")) * 1.7); slots(img, 8, lambda i: "lit" if i == 6 else "done" if i == 7 else "dim", lambda i: a if i == 6 else (.9 - a) if i == 7 else None); bells(img)
    b6, b7 = slot_box(6, 8), slot_box(7, 8); text(img, b6[2] - 4, 380, "HOW MUCH NOW?", 30, "sans-bold", IMP, "rm", 3, alpha=P("d7", "now")(T)); text(img, b7[2], 310, "HOW MUCH TO LEAVE?", 30, "sans-bold", UPC, "rm", 3, alpha=P("d7", "leave")(T))
    head(img, [SM("ONE STEP BACK: A SMALLER QUESTION", CREAM, 6, 40)], pop(t, .1, .4), y=130)


def s_back(img, t, T, D):
    img.paste(ground("ink")); f = clamp((T - S("d8")) / (E("d8") - S("d8"))); cur = 5 - int(f * 5.99)
    slots(img, 8, lambda i: "lit" if i == cur else "done" if i > cur else "dim", lambda i: .5 if i > cur else (.3 + .2 * abs(math.sin(T * 3))) if i == cur else None); bells(img)
    back_arrow(img, clamp(f * 1.15), y=330, x0=1640, x1=300, label="AGAIN, AND AGAIN"); head(img, [SM("ALL THE WAY TO THE OPENING BELL", CREAM, 6, 40)], P("d8", "all")(T), y=130)


def s_frac(img, t, T, D):
    img.paste(ground("gold"))
    for x, n, frac, word_, w_ in ((520, 2, "1/2", "BUY HALF", "half"), (1400, 3, "1/3", "BUY A THIRD", "third")):
        on = T > at("d9", "two" if n == 2 else "three"); bx = (x - 70 * n, 330, x + 70 * n, 560)
        slots(img, n, lambda i: "lit" if i == 0 and on else "dim", lambda i: 1 / n * 1.6 if i == 0 and on else None, box=bx, k=clamp(t / .6 + .4))
        text(img, x, 280, f"{'TWO' if n == 2 else 'THREE'} SLOTS LEFT", 34, "sans-bold", CREAM if on else GREY, "mm", 5)
        big(img, x, 720, frac, 190, IMP, P("d9", w_)(T)); text(img, x, 850, word_ + " OF WHAT IS LEFT", 32, "sans-bold", CREAM, "mm", 4, alpha=P("d9", w_)(T))
    head(img, [SM("THE SIMPLE VERSION: THE ANSWER", CREAM, 6, 38)], pop(t, .1, .4), y=130)
    source(img, "Proposition 2, under the paper’s simplest price rule · " + PAPER_SRC + ", section 4.1", pop(t, 1.0, .6), y=1010)


def s_equal(img, t, T, D):
    img.paste(ground("gold")); k = clamp(t / 1.4 + .2); slots(img, 8, "done", lambda i: .5 * ease(clamp(k * 8 - i))); bells(img)
    big(img, 960, 230, "EQUAL SLICES", 130, CREAM, P("d10", "equal")(T)); source(img, "the same answer as Bertsimas and Lo (1998) · " + PAPER_SRC + ", section 4.1", pop(t, .8, .6), y=1010)


KNOT = [(960 + 300 * math.sin(i * 2.4 + rnd(i, "k") * 2) * (.5 + .5 * rnd(i, "r")), 560 + 240 * math.cos(i * 1.7 + rnd(i, "q") * 2) * (.5 + .5 * rnd(i, "s"))) for i in range(26)]


def s_noformula(img, t, T, D):
    img.paste(ground("stress")); calm(img, MAYA, 430, 1100, h=780, T=T, expr="worried", face=1); pts = smooth([(x + 300, y) for x, y in KNOT], 6, closed=False); m = max(2, int(len(pts) * clamp(t / 2.2 + .15)))
    with Pen((900, 260, 1640, 860)).on(img) as p: p.line(pts[:m], OUT, 11); p.line(pts[:m], CREAM, 5)
    head(img, [SM("THE FULLER VERSION", CREAM, 8, 40)], pop(t, .1, .4), y=120, x=1260); plate(img, 1260, 900, [SM("NO NEAT FORMULA", DOWNC, 6, 38)], P("d11", "no")(T))
    source(img, "each step needs a numerical solution · " + PAPER_SRC + ", section 4.2", pop(t, .9, .6), y=1010, x=1260)


FAN = [walk(100 + j, 30, 0, 1.0) for j in range(34)]


def fan(img, box, k, n=34, alpha=1.0, T=0.0):
    x0, y0, x1, y1 = box; ym = (y0 + y1) / 2; sc = (y1 - y0) / 26
    with Pen((x0 - 10, y0 - 10, x1 + 10, y1 + 10)).on(img) as p:
        for j in range(n):
            v = FAN[j]; m = max(1, int(30 * clamp(k * 1.15 - j / n * .15))); c = mix((40, 50, 70), (UPC, TIM, CREAM, DOWNC)[j % 4], .55 * alpha)
            p.line([(x0 + (x1 - x0) * i / 30, ym - v[i] * sc) for i in range(m + 1)], c, 3)
        p.ell((x0 - 12, ym - 12, x0 + 12, ym + 12), CREAM, 3)


def s_sim(img, t, T, D):
    img.paste(ground("cold")); fan(img, (300, 300, 1640, 860), clamp(t / 3.0 + .25))
    head(img, [SM("SIMULATE MANY POSSIBLE PRICE PATHS", CREAM, 6, 38)], pop(t, .1, .4), y=120)
    k = clamp((T - at("d12", "solves")) / 1.6); back_arrow(img, k, y=230, x0=1640, x1=300, label="SOLVE EACH ONE BACKWARDS")
    source(img, PAPER_SRC + ", section 5.1", pop(t, 1.0, .6), y=1010)


def s_rule(img, t, T, D):
    img.paste(ground("ink")); a = P("d12", "price", 1)(T); b = P("d12", "shares")(T); c = P("d12", "buy")(T)
    plate(img, 400, 400, [SM("THE PRICE NOW", CREAM, 5, 34)], a, pad=30); plate(img, 400, 660, [SM("THE SHARES STILL LEFT", CREAM, 5, 34)], b, pad=30)
    arrow(img, (620, 425), (800, 500), CREAM, a, 6, 22); arrow(img, (700, 635), (800, 580), CREAM, b, 6, 22)
    with Pen((790, 400, 1150, 680)).on(img) as p: p.rbox((806, 420, 1134, 660), 26, (40, 34, 20), 6, IMP)
    text(img, 970, 510, "THE FITTED", 34, "sans-bold", IMP, "mm", 3); text(img, 970, 570, "RULE", 54, "sans-bold", IMP, "mm", 8)
    arrow(img, (1150, 540), (1300, 540), IMP, c, 7, 24); plate(img, 1560, 540, [SM("BUY THIS MUCH", IMP, 5, 36), SM("NOW", IMP, 8, 44)], c, pad=30, border=rgb(IMP))
    head(img, [SM("…AND FIT A RULE TO THE ANSWERS", CREAM, 6, 38)], pop(t, .1, .4), y=150); source(img, "a least-squares fit across the simulated paths · " + PAPER_SRC + ", section 5.1", pop(t, .8, .6), y=1010)


TOP, BOT = (560, 200, 1640, 400), (560, 640, 1640, 840)


def s_adapt(img, t, T, D):
    img.paste(ground("calm")); slots(img, 8, "dim", lambda i: .5, box=TOP); k = pop(t, .2, .5)
    slots(img, 8, "done", lambda i: clamp(.5 + .34 * math.sin(T * 1.5 + i * 1.3) * clamp(t / 1.5)), box=BOT)
    v = [math.sin(i * .5 + T * 1.5) + .5 * math.sin(i * 1.3 - T) for i in range(40)]; path(img, (560, 450, 1640, 590), v, 1, TIM, 5, lo=-1.6, hi=1.6, dot=False)
    text(img, 500, 300, "A FIXED TIMETABLE", 32, "sans-bold", GREY, "rm", 4); text(img, 500, 740, "THE ADAPTIVE RULE", 32, "sans-bold", UPC, "rm", 4, alpha=k); text(img, 500, 520, "THE MARKET MOVES", 28, "sans-bold", TIM, "rm", 4)
    source(img, "a diagram · “the execution amounts change … as the market moves” · " + PAPER_SRC + ", section 5.2", pop(t, .8, .6), y=1010)


# ------------------------------------------------------------------ V. The test
def s_test(img, t, T, D):
    img.paste(ground("cold"));
    with Pen((380, 150, 1540, 900)).on(img) as p: p.rbox((400, 170, 1520, 800), 22, "#22252e", 6); p.rect((430, 200, 1490, 770), "#0a121c", 3); p.rect((920, 800, 1000, 860), "#2a2d36", 4); p.rbox((780, 850, 1140, 884), 10, "#2a2d36", 4)
    fan(img, (470, 240, 1450, 730), clamp(t / 2.5 + .2), alpha=.9)
    stamp(img, 960, 480, "SIMULATION", T, at("e1", "simulation"), 110, AMB, -7); plate(img, 960, 970, [SM("NOT A LIVE MARKET", CREAM, 8, 40)], P("e1", "not")(T))


def s_setup(img, t, T, D):
    img.paste(ground("ink"))
    for x, y, w_, nth, num, unit in ((520, 270, "one", 0, "100,000", "SHARES TO BUY"), (1400, 270, "twenty", 0, "20", "TIME SLOTS"), (520, 680, "fifty", 0, "50", "THE STARTING PRICE"), (1400, 680, "fifty", 1, "50,000", "SIMULATED PRICE PATHS")):
        stat(img, T, at("e2", w_, nth), num, unit, "", AMB if (x < 960) == (y < 500) else CREAM, x=x, y=y, size=170, unit_size=36, w=760)
    source(img, "the paper’s test · " + PAPER_SRC + ", section 5.2", pop(t, .6, .6), y=1020)


def s_mean1(img, t, T, D):
    img.paste(ground("gold")); slots(img, 8, "done", lambda i: .5, box=(520, 70, 1400, 250), k=clamp(t / .8 + .3)); text(img, 960, 296, "EQUAL SLICES", 34, "sans-bold", UPC, "mm", 8, alpha=pop(t, .1, .4))
    stat(img, T, at("e3", "five"), "5,262,583", ["average total cost of the 100,000 shares"], PAPER_SRC + ", section 5.2 · a mean over 50,000 simulated paths · no currency is given", CREAM, y=570, size=230)


def s_mean2(img, t, T, D):
    img.paste(ground("gold"))
    stat(img, T, S("e4") - 2, "5,262,583", ["EQUAL SLICES"], "", CREAM, x=500, y=400, size=150, unit_size=38, w=820)
    stat(img, T, at("e4", "adaptive"), "5,264,706", ["THE PAPER’S ADAPTIVE RULE"], "", UPC, x=1420, y=400, size=150, unit_size=38, w=820)
    plate(img, 960, 720, [SM("ABOUT THE SAME", CREAM, 10, 50)], P("e4", "same")(T)); source(img, "average total cost · the paper’s word is “comparable” · " + PAPER_SRC + ", section 5.2", pop(t, .6, .6), y=1010)


def s_var(img, t, T, D):
    img.paste(ground("cold")); k1 = clamp((T - S("e6")) / .9 + (1 if T > S("e6") else 0) * 0); k0 = clamp(t / .9)
    bars(img, [("EQUAL\nSLICES", 1120457643), ("THE PAPER’S\nRULE", 769801363)], [k0, clamp((T - at("e6", "variance")) / .9)], box=(330, 380, 1010, 820), fmt="{:,.0f}", colors=[(150, 146, 138), UPC], label_size=30, value_size=36, gap=.5)
    head(img, [SM("THE SCATTER OF THE TOTAL COST", CREAM, 6, 40), IT("the variance: how widely the cost swings from one simulated run to the next", 36, GREY)], pop(t, .1, .5), y=140)
    stat(img, T, at("e6", "thirty-one"), "−31%", ["ABOUT 31% LOWER"], "", UPC, x=1440, y=520, size=230, unit_size=40)
    source(img, "769,801,363 against 1,120,457,643 · " + PAPER_SRC + ", section 5.2 · the percentage is this film’s arithmetic", pop(t, .8, .6), y=1020)


def s_steady(img, t, T, D):
    img.paste(ground("calm")); text(img, 960, 330, "NOT CHEAPER ON AVERAGE", 70, "sans-bold", GREY, "mm", 6, alpha=pop(t, .1, .4))
    big(img, 960, 560, "STEADIER", 230, UPC, P("e7", "steadier")(T), scale=1.2 - .2 * P("e7", "steadier", d=.3)(T)); plate(img, 960, 790, [IT("in this simulated test", 46, CREAM)], pop(t, .5, .5), bg=None)


NOTES = [(440, 300, -5, "THE SAMPLE", "148,812 institutional orders", "Kashyap (2020), section 2.1", ""), (1480, 310, 4, "WHERE FROM", "70+ countries", "17 of them with at least 1,000 orders each", "seventy"),
         (500, 800, 3, "WHAT IT SHOWS", "How prices move back after an order ends", "", None), (1440, 810, -3, "THE DATA", "Confidential: not published", "footnote 4", None)]


@static
def orders_board():
    im = corkboard().copy(); place(im, note("", ["REAL ORDERS"], 420, color="#f4e2c0", size=54, pinned=True), 960, 540, -2); return im


def s_board(img, t, T, D):
    img.paste(orders_board())
    for x, y, r, hd, body, foot, w_ in NOTES:
        k = P("e8", w_)(T) if w_ else pop(t, .15 if y < 500 else 1.4, .5)
        string(img, (960 + (x - 960) * .3, 540 + (y - 540) * .3), (x + (960 - x) * .35, y + (540 - y) * .3), k); pinned(img, note(hd, [body], 540, size=42, foot=foot, head_size=26), x, y, r, k)


def swing(n, amp): return [amp * (math.sin(i * .42) * .7 + (rnd(i, amp) - .5) * .9) + i * amp * .045 for i in range(n)]


def s_vol(img, t, T, D):
    img.paste(ground("ink"))
    for x0, name, amp, c in ((170, "A CALMER MARKET", .35, UPC), (1010, "A MORE VOLATILE MARKET", 1.0, DOWNC)):
        box = (x0, 330, x0 + 740, 800); v = swing(26, amp); back = [v[-1] - (v[-1] - v[0]) * .55 * (1 - math.exp(-i / 3)) + (rnd(i, "b", amp) - .5) * amp * .3 for i in range(10)]
        with Pen((box[0] - 10, box[1] - 10, box[2] + 10, box[3] + 60)).on(img) as p:
            p.line([(box[0], box[1]), (box[0], box[3]), (box[2], box[3])], GREY, 3); xo = box[0] + 740 * .72; p.line([(xo, box[1] + 20), (xo, box[3])], (90, 90, 98), 3)
        k = clamp(t / 2.6 + .15); path(img, (box[0], box[1] + 40, box[0] + 740 * .72, box[3] - 40), v, clamp(k * 1.4), c, 6, lo=-2.2, hi=2.6, dot=False)
        if k * 1.4 > 1: path(img, (box[0] + 740 * .72, box[1] + 40, box[2] - 10, box[3] - 40), back, clamp((k * 1.4 - 1) / .4), CREAM, 5, lo=-2.2, hi=2.6, dot=False)
        text(img, box[0] + 370, 280, name, 32, "sans-bold", c, "mm", 5); text(img, box[0] + 266, 840, "DURING THE ORDER", 24, "sans-bold", GREY, "mm", 3); text(img, box[0] + 640, 840, "AFTER", 24, "sans-bold", GREY, "mm", 3)
    head(img, [SM("BIGGER SWINGS, BIGGER BOUNCE BACK", CREAM, 6, 40)], P("e9", "bounced")(T), y=130)
    source(img, "a diagram, not the paper’s data (its figures are not reproduced here) · " + PAPER_SRC + ", section 2.1", pop(t, .8, .6), y=1010)


# ------------------------------------------------------------------ VI. The honest part
def s_desks(img, t, T, D):
    img.paste(trading_room()); maya_at_desk(img, T, expr="smile", arms="hold", color=UPC, x=700); k = clamp((T - at("f1", "slice")) / 1.6)
    with Pen((1040, 110, 1870, 350)).on(img) as p:
        p.rbox((1054, 130, 1856, 330), 16, (14, 12, 13), 3, (120, 108, 88)); p.rbox((1080, 160, 1080 + 300 * (1 - k) + 40, 300), 12, IMP, 5)
        for i in range(5):
            kk = clamp(k * 5 - i)
            if kk > 0: x = lerp(1380, 1460 + i * 76, ease(kk)); p.rbox((x, 180, x + 56, 280), 8, IMP, 4)
    plate(img, 1450, 390, [SM("ONE LARGE ORDER, IN SLICES", CREAM, 5, 28)], P("f1", "algorithms")(T))


@static
def after_table():
    im = tabletop(kind="felt", wood="#2a3340").copy()
    place(im, bill((("SHORTFALL", "the whole gap", None), ("YOUR IMPACT", "your doing", IMP_D), ("MARKET TIMING", "everyone else", TIM_D)), title="AFTER THE TRADE", w=760), 960, 520, -3); return im


def s_after(img, t, T, D):
    img.paste(after_table()); source(img, "what the split is for · " + PAPER_SRC + ", section 2.1", pop(t, .8, .6), y=1020)


BELOW = [3.2 - i * .12 + (rnd(i, "z") - .5) * .9 for i in range(40)]


def s_model(img, t, T, D):
    img.paste(ground("stress")); box = (360, 300, 1560, 880); z = box[3] - (box[3] - box[1]) * (0 - -2.5) / 6.5; t0 = S("f4")
    with Pen((box[0] - 20, box[1] - 20, box[2] + 20, box[3] + 20)).on(img) as p: p.line([(box[0], box[1]), (box[0], box[3])], GREY, 3); dashed(p, (box[0], z), (box[2], z), CREAM, 4)
    text(img, box[0] - 16, z, "ZERO", 28, "sans-bold", CREAM, "rm", 4); text(img, box[0] - 16, box[1] + 10, "PRICE", 26, "sans-bold", GREY, "rm", 4)
    path(img, box, BELOW, clamp((T - t0) / (E("f4") - t0) + .08) if T > t0 else .08, CREAM, 7, lo=-2.5, hi=4, split=0, color2="#ff5a4a")
    big(img, 960, 160, "BUT IT IS A MODEL", 100, CREAM, pop(t, .1, .4)); plate(img, 1330, 800, [SM("A PRICE BELOW ZERO?", "#ff7a6a", 5, 34)], P("f4", "below")(T))
    source(img, "“Prices can be negative under the benchmark law of motion” · " + PAPER_SRC + ", section 4 · a diagram", pop(T, t0 + .5, .6), y=1010)


def s_assume(img, t, T, D):
    img.paste(ground("ink")); k = clamp(t / 2.0 + .1); n = 60; pts = [(230 + 620 * i / n, 720 - 330 * math.exp(-((i / n - .5) * 5.2) ** 2 / 2)) for i in range(n + 1)]; m = max(1, int(n * k))
    with Pen((200, 340, 880, 760)).on(img) as p:
        p.line([(230, 722), (850, 722)], GREY, 3)
        if k > 0: p.line(pts[:m + 1], OUT, 11); p.line(pts[:m + 1], IMP, 6)
    text(img, 540, 800, "PRICE SHOCKS: A BELL CURVE", 30, "sans-bold", IMP, "mm", 4, alpha=clamp(k * 2))
    b = P("f5", "volume")(T); plate(img, 1180, 470, [SM("VOLUME", CREAM, 6, 38)], b, pad=30); plate(img, 1620, 470, [SM("PRICES", CREAM, 6, 38)], b, pad=30)
    u = P("f5", "unrelated")(T)
    with Pen((1290, 430, 1510, 510)).on(img) as p:
        if b > .5: dashed(p, (1310, 470), (1500, 470), GREY, 5, 16, 14)
        if u > .2: p.line([(1380, 440), (1420, 500)], RED, 8); p.line([(1420, 440), (1380, 500)], RED, 8)
    text(img, 1400, 600, "ASSUMED UNRELATED", 30, "sans-bold", CREAM, "mm", 4, alpha=u)
    head(img, [SM("WHAT THE MODEL ASSUMES", CREAM, 8, 42)], pop(t, .1, .4), y=150); source(img, "the paper lists both as things to improve · " + PAPER_SRC + ", section 7", pop(t, .8, .6), y=1010)


def s_early(img, t, T, D):
    img.paste(ground("ink")); slots(img, 8, lambda i: "done" if i >= 5 else "dim", lambda i: .5 if i >= 5 else None); bells(img)
    for i in range(5):
        b = slot_box(i, 8); text(img, (b[0] + b[2]) / 2, 560, "?", 120, "old", mix(DOWNC, (60, 60, 66), i / 6), "mm", alpha=pop(t, .2 + i * .15, .4))
    plate(img, 560, 300, [SM("MANY SLOTS STILL AHEAD", DOWNC, 5, 32), IT("the fitted rule is least reliable", 36, CREAM)], P("f6", "least")(T)); plate(img, 1470, 300, [SM("NEAR THE END", UPC, 5, 32), IT("most reliable", 36, CREAM)], pop(t, .3, .5))
    source(img, "“the difficulty in predicting optimal executions as the number of remaining time periods increases” · footnote 18", pop(t, .8, .6), y=1010)


@static
def conf_table():
    im = tabletop(wood="#3c2c22").copy(); place(im, folder("TRADE DATA", seal=False, color="#9a8a6a"), 800, 560, -6); return im


def s_conf(img, t, T, D):
    img.paste(conf_table()); stamp(img, 860, 640, "CONFIDENTIAL", T, at("f7", "confidential"), 84, RED, -14)
    plate(img, 1470, 520, [IT("the simulation data and software:", 36, CREAM), IT("“available upon request”", 36, CREAM)], pop(t, .5, .5)); source(img, PAPER_SRC + ", footnote 4", pop(t, .8, .6), y=1010, x=1470)


def s_weapon(img, t, T, D):
    img.paste(ground("stress")); giant(img, 1420, 1100, 860, T); glow(img, 420, 980, 240, IMP, .3); figure(img, 420, 1000, 260, "stand", face=1, rim=IMP, T=T)
    plate(img, 760, 200, [SM("THE PAPER, ON ITS OWN TOOLS", AMB, 6, 30)], pop(t, .15, .4))
    plate(img, 760, 400, [SF("“any weapon might prove", 58), SF("to be insufficient”", 58), IT("Kashyap (2020), introduction", 34)], P("f8", "any")(T), pad=34)


# ------------------------------------------------------------------ the close
def s_cant(img, t, T, D):
    bg = ground("stress").copy(); giant(bg, 1330, 1120, 900, T); img.paste(blurred(bg, 7)); calm(img, MAYA, 600, 1100, h=900, T=T, expr="neutral", face=1)


STEPS = [(340 + i * 150, 820 - i * 34 + (30 if i % 2 else -30), math.pi / 2 - .22) for i in range(9)]


def s_footprint(img, t, T, D):
    img.paste(ground("gold")); footprints(img, STEPS, clamp(t / 2.4 + .2), IMP, 1.7, .6)
    plate(img, 960, 250, [SF("“what we can control is the market impact", 50), SF("due to our trades”", 50), IT("Kashyap (2020), section 2.1", 32)], P("k2", "control")(T), pad=30)


def s_boat(img, t, T, D):
    img.paste(sea_base("storm")); giant(img, 1500, 640, 520, T, rim=TIM, bars=False, k=.5); waves(img, T, 590); boat(img, 640, 760, 1.1, T, wake=clamp((T - at("k3", "vessel")) / 1.2)); waves(img, T + 3, 860, rows=3, color=(18, 32, 54))
    plate(img, 640, 250, [SM("IMPACT: HER VESSEL", IMP, 6, 34)], P("k3", "impact")(T)); plate(img, 1400, 880, [SM("TIMING: THE TURBULENT SEA", TIM, 6, 34)], P("k3", "timing")(T))
    source(img, "the paper’s closing picture · " + PAPER_SRC + ", section 7", pop(t, .8, .6), y=1040)


def s_end(img, t, T, D):
    img.paste(sea_base("dawn")); waves(img, T, 600, color=(40, 50, 84), amp=.6); boat(img, 330 + t * 10, 935, .8, T, wake=0); waves(img, T + 3, 950, rows=2, color=(26, 34, 60), amp=.6)
    darken(img, 1 - .45 * ease(t / .8))
    for i, l in enumerate(("Know which waves are your own,", "and you can steer.")): text(img, 960, 400 + i * 96, l, 72, "old", "#efe6d0", "mm", alpha=ease((t - .4 - i * .6) / .9))
    text(img, 960, 620, "DAVID vs GOLIATH · YOU AGAINST THE MARKETS", 30, "serif", "#efe6d0", "mm", 10, alpha=ease((t - 2.2) / .9) * .8)


SRC = ["Kashyap, R. (2020). David vs Goliath (You against the Markets), A Dynamic Programming Approach to Separate",
       "the Impact and Timing of Trading Costs. Physica A: Statistical Mechanics and its Applications, 545, 122848."]
NOTES_END = [("Every number in this film is from that paper (sections 2.1 and 5.2). “About 31% lower” is this film’s arithmetic on its two variances.", CREAM),
             ("The test is a simulation in the paper, not live trading. The paper’s method is a model, with the limits it lists itself.", CREAM),
             ("The charts are diagrams with no scale, not data. Maya is invented; no real person is drawn. The giant is a metaphor for the market.", GREY),
             ("This film explains a research paper. It is not financial advice.", AMB)]


def s_sources(img, t, T, D):
    img.paste(backdrop("#1a1622", "#040406")); k = ease(t / .6)
    text(img, 960, 150, "DAVID vs GOLIATH", 84, "old", CREAM, alpha=k); text(img, 960, 250, "THE SOURCE", 28, "sans-bold", AMB, "mm", 10, alpha=k)
    for i, l in enumerate(SRC): text(img, 960, 330 + i * 52, l, 33, "serif", CREAM, alpha=ease((t - .3) / .6))
    for i, (l, c) in enumerate(NOTES_END): text(img, 960, 560 + i * 74, l, 30 if i < 3 else 40, "serif-italic", c, alpha=ease((t - .6 - i * .2) / .6))


SHOTS = [
    shot(0, s_open, cam="in", grade="neutral", tag="THE OPENING BELL"),
    shot(S("o2") - .3, s_order, cam=cam(1.0, 1.06, 0, 0, 40, 0), grade="warm"),
    shot(S("o3") - .3, s_fast, cam="still", grade="neutral"),
    shot(S("o4") - .3, s_wait, cam="still", grade="neutral"),
    shot(S("o5") - .3, s_hers, cam="in", grade="tension"),
    shot(E("o5") + 1.0, s_title, cam="still", grade="neutral", trans="black", vig=.4),
    shot(N("a1"), s_credit, cam=cam(1.0, 1.04), grade="warm", trans="black"),

    shot(C("a2"), card("I", "The Giant", "tower"), cam="still", grade="card", trans="black"),
    shot(N("a2"), s_old, cam="in", grade="sunset", trans="black", tag="THE OLD STORY"),
    shot(S("a3") - .3, s_market, cam=cam(1.0, 1.05), grade="neutral", trans="dissolve"),
    shot(S("a4") - .3, s_bid, cam="still", grade="neutral"),
    shot(S("a5") - .3, s_impact, cam="still", grade="neutral"),
    shot(S("a6") - .3, s_ticket, cam="in", grade="warm"),
    shot(S("a7") - .3, s_fare, cam="still", grade="neutral"),
    shot(S("a8") - .3, s_crowd, cam="in", grade="cold"),
    shot(S("a9") - .3, s_timing, cam="still", grade="neutral"),

    shot(C("b1"), card("II", "The Bill", "wave"), cam="still", grade="card", trans="black"),
    shot(N("b1"), s_close, cam="in", grade="warm", trans="black", tag="THE CLOSING BELL"),
    shot(S("b2") - .3, s_paper, cam="still", grade="neutral"),
    shot(S("b3") - .3, s_real, cam="still", grade="neutral"),
    shot(S("b4") - .3, s_shortfall, cam=cam(1.0, 1.03), grade="neutral"),
    shot(S("b5") - .3, s_why, cam="in", grade="warm"),
    shot(S("b6") - .3, s_foot, cam="still", grade="tension"),
    shot(S("b7") - .3, s_models, cam=cam(1.0, 1.05, 0, 0, 30, 0), grade="warm"),

    shot(C("c1"), card("III", "The Split", "bolt"), cam="still", grade="card", trans="black"),
    shot(N("c1"), s_split, cam="in", grade="warm", trans="black"),
    shot(S("c2") - .3, s_follow, cam="still", grade="neutral"),
    shot(S("c3") - .3, s_jump, cam="still", grade="neutral"),
    shot(S("c4") - .3, s_fall, cam=cam(1.015, 1.03), grade="neutral"),
    shot(S("c5") - .3, s_sides, cam="still", grade="neutral"),
    shot(S("c6") - .3, s_left, cam="still", grade="neutral"),
    shot(S("c7") - .3, s_subtract, cam="still", grade="neutral"),
    shot(S("c9") - .3, s_simple, cam="still", grade="neutral"),
    shot(S("c10") - .3, s_full, cam=cam(1.015, 1.03), grade="neutral"),
    shot(S("c11") - .3, s_zero, cam="still", grade="neutral"),
    shot(S("c12") - .3, s_mirror, cam="still", grade="neutral"),

    shot(C("d1"), card("IV", "The Plan", "gear"), cam="still", grade="card", trans="black"),
    shot(N("d1"), s_plan, cam="in", grade="neutral", trans="black"),
    shot(S("d2") - .3, s_bellman, cam=cam(1.0, 1.05, 0, 0, 30, 0), grade="warm"),
    shot(S("d3") - .3, s_last, cam="still", grade="neutral"),
    shot(S("d4") - .3, s_journey, cam="still", grade="neutral"),
    shot(S("d5") - .3, s_slots, cam="still", grade="neutral"),
    shot(S("d6") - .3, s_nochoice, cam=cam(1.015, 1.03), grade="neutral"),
    shot(S("d7") - .3, s_before, cam=cam(1.03, 1.045), grade="neutral"),
    shot(S("d8") - .3, s_back, cam=cam(1.045, 1.0), grade="neutral"),
    shot(S("d9") - .3, s_frac, cam="still", grade="neutral"),
    shot(S("d10") - .3, s_equal, cam="still", grade="neutral"),
    shot(S("d11") - .3, s_noformula, cam="in", grade="neutral"),
    shot(S("d12") - .3, s_sim, cam="still", grade="neutral"),
    shot(at("d12", "fits", lead=.5), s_rule, cam="still", grade="neutral"),
    shot(S("d13") - .3, s_adapt, cam="still", grade="neutral"),

    shot(C("e1"), card("V", "The Test", "star"), cam="still", grade="card", trans="black"),
    shot(N("e1"), s_test, cam="in", grade="neutral", trans="black"),
    shot(S("e2") - .3, s_setup, cam="still", grade="neutral"),
    shot(S("e3") - .3, s_mean1, cam="still", grade="neutral"),
    shot(S("e4") - .3, s_mean2, cam="still", grade="neutral"),
    shot(S("e5") - .3, s_var, cam="still", grade="neutral"),
    shot(S("e7") - .3, s_steady, cam="in", grade="neutral"),
    shot(S("e8") - .3, s_board, cam=cam(1.0, 1.04), grade="warm"),
    shot(S("e9") - .3, s_vol, cam="still", grade="neutral"),

    shot(C("f1"), card("VI", "The Honest Part", "flame"), cam="still", grade="card", trans="black"),
    shot(N("f1"), s_desks, cam="in", grade="neutral", trans="black"),
    shot(S("f2") - .3, s_after, cam="in", grade="warm"),
    shot(S("f3") - .3, s_model, cam="still", grade="neutral"),
    shot(S("f5") - .3, s_assume, cam="still", grade="neutral"),
    shot(S("f6") - .3, s_early, cam="still", grade="neutral"),
    shot(S("f7") - .3, s_conf, cam="in", grade="warm"),
    shot(S("f8") - .3, s_weapon, cam=cam(1.0, 1.05), grade="tension"),

    shot(C("k1"), card("", "What She Can Steer", "wave"), cam="still", grade="card", trans="black"),
    shot(N("k1"), s_cant, cam="in", grade="tension", trans="black"),
    shot(S("k2") - .3, s_footprint, cam="still", grade="neutral"),
    shot(S("k3") - .3, s_boat, cam="in", grade="storm", trans="dissolve"),
    shot(S("k4") - .4, s_end, cam="in", grade="dawn", trans="dissolve"),
    shot(E("k4") + 5.5, s_sources, cam="still", grade="card", trans="black"),
]

if __name__ == "__main__":
    run_shots(SHOTS, cast=sheet)
