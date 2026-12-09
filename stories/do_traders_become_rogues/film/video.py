"""Do Traders Become Rogues? One draw function per shot; every start comes from the narration (S, E, Wd in kit.py look a line up by its
id in script.json). Every figure, date, name and claim on screen is from ../research.md: change the two together.
The film is about a real, living person and a real bank. He is shown only as a plain black silhouette with his name in type; the bank is
its name in type and a plain tower with no sign. Tom, Mina, the teacher and the pupils are invented. No quotation is put in anyone's mouth."""
import da2
from da2 import *
import sfkit
from sfkit import DUR
from cast import *
from kit import *
from pieces import *

da2.GRAIN = 0.0                                                             # no grain: it keeps the MP4 well under 100 MB

NAME, BANK = "JÉRÔME KERVIEL", "SOCIÉTÉ GÉNÉRALE"
REPORT = "Société Générale General Inspection, “Mission Green” report, May 2008"


def card(numeral, title, emblem):
    def s_card(img, t, T, D): chapter_card(img, t, D, numeral, title, emblem, fade=.4)
    return s_card


def C(i): return S(i) - 3.6                                                 # a chapter card: it ends just before its first line begins
def N(i): return S(i) - .3                                                  # ... and the chapter's first shot fades up here
def at(i, w, nth=0, lead=.25): return Wd(i, w, nth) - lead                  # a little before a word, so the picture is there as it is said
def P(i, w, nth=0, d=.45, lead=.25): return lambda T: pop(T, at(i, w, nth, lead), d)


def stamp(img, x, y, s, T, t0, size=70, color=RED, rot=-10):
    t = T - t0
    if t < 0: return
    sc = 1 + 1.2 * (1 - ease(t / .16)); sp = stamp_mark(s, color, size).rotate(rot, resample=Image.BICUBIC, expand=True)
    if sc > 1.01: sp = sp.resize((int(sp.width * sc), int(sp.height * sc)), Image.BICUBIC)
    put(img, sp, x, y, "mm", alpha=clamp(t / .1))


def head(img, s, k=1.0, y=120, color=CREAM, size=34): plate(img, 960, y, [SM(s, color, 7, size)], k, bg=None)
def named(img, x, y, k=1.0): plate(img, x, y, [SM(NAME, CREAM, 6, 34), IT("shown only as a silhouette", 28)], k, pad=18)
def sil(img, x, y, h, pose="stand", face=1, rim=AMB, T=0.0): figure(img, x, y, h, pose, face=face, rim=rim, T=T)


# ------------------------------------------------------------------ the cold open
def s_paris(img, t, T, D):
    img.paste(street(seed=7, lit=.4, skyline=True)); plate(img, 960, 930, [SM("SATURDAY 19 AND SUNDAY 20 JANUARY 2008", CREAM, 6, 36)], pop(t, .2, .5))


def s_floor(img, t, T, D):
    img.paste(floor_set()); sil(img, 930, 1040, 430, "lean", 1, "#ffd9a0", T); sil(img, 1450, 1040, 450, "stand", -1, "#ffd9a0", T + 1); sil(img, 640, 1050, 400, "stand", 1, "#9fc8ff", T + 2)
    plate(img, 560, 250, [SM("ONE TRADER’S RECORDS", CREAM, 6, 34)], P("o2", "one", 1)(T))


def s_fifty(img, t, T, D):
    img.paste(floor_set(blur=9, dim=.38)); head(img, "WHAT THEY FIND", pop(t, .15, .4), 150, AMB)
    stat(img, T, at("o3", "fifty"), "€50 BILLION", ["IN BETS ON EUROPE’S STOCK MARKETS"], "Société Générale, 24 January 2008 · its inspection report counts €49 billion in stock index futures", AMB, y=470, size=230)


@static
def approve_table():
    im = tabletop(kind="cloth", wood="#2f3a4a").copy(); place(im, folder("POSITIONS", seal=False, color="#8a9aa8"), 640, 560, -6); return im


def s_unapproved(img, t, T, D):
    img.paste(approve_table()); stamp(img, 700, 640, "NOT AUTHORISED", T, at("o4", "nobody"), 76)
    plate(img, 1400, 420, [SM("THE BANK’S ACCOUNT", CREAM, 6, 34), IT("the trades were outside his limits", 32), IT("and hidden from it", 32)], pop(t, .2, .5))


DAYS = ("SAT 19", "SUN 20", "MON 21", "TUE 22", "WED 23", "THU 24")


def s_loss(img, t, T, D):
    img.paste(ground("red")); t1 = at("o5", "four", 1); n = 2 + clamp((T - S("o5")) / max(.5, Wd("o5", "announces") - S("o5"))) * 4
    with Pen((200, 130, 1720, 300)).on(img) as p:
        for i, d in enumerate(DAYS):
            x = 300 + i * 264; on = i < n; last = i == 5 and on
            p.rbox((x - 112, 150, x + 112, 280), 14, REDC if last else ("#efe6cf" if on else (44, 40, 44)), 4); p.text(x, 215, d, 40, "sans-bold", CREAM if (last or not on) else (38, 30, 24), "mm", 3)
    text(img, 960, 330, "JANUARY 2008", 28, "sans-bold", GREY, "mm", 8)
    stat(img, T, t1, "€4.9 BILLION", ["LOSS ANNOUNCED BY " + BANK], "the bank’s announcement, Thursday 24 January 2008", REDC, y=610, size=230)


def s_how(img, t, T, D):
    img.paste(stage(cx=960, floor_y=900)); sil(img, 960, 900, 520, "stand", 1, "#ffe2a8", T); plate(img, 960, 190, [("HOW DOES THAT HAPPEN?", 76, "old", CREAM)], pop(t, .2, .5), bg=None)


@static
def title_base():
    im = backdrop("#1a2030", "#05060a", glow_at=(960, 640), glow_c="#8a5a2a", glow_r=820, glow_k=.7).copy(); return im


def s_title(img, t, T, D):
    img.paste(title_base()); k = ease(t / .5)
    big(img, 960, 150, "DO TRADERS BECOME ROGUES?", 94, CREAM, k)
    plate(img, 960, 262, [IT("or do rogues become traders?", 58, CREAM)], pop(t, .5, .6), bg=None)
    plate(img, 960, 344, [SM("ONE TRADER  ·  ONE BANK  ·  A €4.9 BILLION LOSS", AMB, 6, 30)], pop(t, 1.0, .6), bg=None)
    tl = 9 + 7 * math.sin(t * .9)
    seesaw(img, 960, 640, tl, left={"label": "A BET", "w": 230, "h": 190, "color": REDC}, right={"label": "A HEDGE?", "ghost": True, "w": 270, "h": 170, "color": GREY}, half=400)
    plate(img, 960, 945, [SM("FROM A PAPER BY RAVI KASHYAP", AMB, 6, 26), IT("“Do Traders Become Rogues? Or Do Rogues Become Traders? The Om of Jerome and The Karma of Kerviel . . .”", 28, CREAM),
                          IT("Arizona State University Corporate and Business Law Journal, 2(1), 89-135 (2021)", 26)], pop(t, 1.8, .6), pad=16)


# ------------------------------------------------------------------ I. What a trader does
def s_job(img, t, T, D):
    img.paste(office()); glow(img, 1180, 560, 380, "#9fc8ff", .35); chibi(img, TOM, 880, 950, h=480, T=T, face=1, expr="smile", arms="hold")
    plate(img, 1480, 250, [SM("BUYS", GREEN, 10, 46)], P("a2", "buys")(T)); plate(img, 1480, 370, [SM("SELLS", REDC, 10, 46)], P("a2", "sells")(T)); plate(img, 1480, 520, [SM("WITH THE BANK’S MONEY", CREAM, 5, 32)], P("a2", "bank's")(T))
    plate(img, 330, 1000, [IT("Tom, an invented trader", 30, CREAM)], pop(t, .2, .5), pad=14)


def s_limit(img, t, T, D):
    img.paste(ground("cold")); gauge(img, 520, 930, 260, 700, .27 + .09 * math.sin(T * 1.4), .44, "RISK LIMIT", lk=P("a3", "risk")(T)); text(img, 520, 985, "MONEY AT RISK", 30, "sans-bold", GREY, "mm", 6)
    plate(img, 1340, 330, [SM("A CEILING ON THE MONEY", CREAM, 5, 34), SM("THAT MAY BE IN DANGER AT ONCE", CREAM, 5, 34)], P("a3", "ceiling")(T)); limit_sign(img, 1340, 600, 120, P("a3", "speed")(T))


def s_hedge(img, t, T, D):
    img.paste(ground("calm")); dl = pop(T, at("a5", "bet"), .5); dr = pop(T, at("a5", "opposite"), .5); head(img, "EVERY BET IS PAIRED", pop(t, .2, .4), 130)
    seesaw(img, 960, 720, 13 * ease(clamp((T - at("a5", "bet") - .35) / .5)) * (1 - ease(clamp((T - at("a5", "opposite") - .35) / .6))), left={"label": "A BET", "drop": dl, "alpha": dl} if dl > 0 else None,
           right={"label": "THE HEDGE", "sub": "an opposite bet", "w": 310, "size": 38, "color": TEAL, "drop": dr, "alpha": dr} if dr > 0 else None)


def s_level(img, t, T, D):
    img.paste(ground("calm")); a, b = P("a6", "loses")(T), P("a6", "gains")(T)
    seesaw(img, 960, 720, 3.2 * math.sin(T * 2.1), left={"label": "A BET", "sub": "loses" if a > .3 else None}, right={"label": "THE HEDGE", "sub": "gains" if b > .3 else None, "w": 310, "size": 38, "color": TEAL})
    big(img, 560, 330, "−", 170, REDC, a); big(img, 1360, 330, "+", 170, GREEN, b); head(img, "THE SEESAW STAYS LEVEL", P("a6", "seesaw")(T), 130)


@static
def def_table():
    im = tabletop(kind="cloth", wood="#2f3a4a").copy()
    place(im, note("ROGUE TRADER", ["an employee authorised to make trades for the employer . . .", "who makes unauthorised trades"], 1060, size=52, head_size=66, pinned=False, foot="the usual definition, as quoted in the paper (section 3.1)"), 960, 470, -2); return im


def s_def(img, t, T, D):
    img.paste(def_table()); stamp(img, 1180, 800, "NOT AUTHORISED", T, at("a8", "not"), 76, rot=-7)


# ------------------------------------------------------------------ II. The hidden bet
@static
def paper_sheet():
    return note("A RESEARCH PAPER", ["Do Traders Become Rogues? Or Do Rogues Become Traders?", "The Om of Jerome and The Karma of Kerviel . . ."], 1080, size=46, head_size=30, pinned=False,
                foot="Ravi Kashyap · Arizona State University Corporate and Business Law Journal, 2(1), 89-135 (2021)")


@static
def paper_table(dim=1.0):
    im = tabletop().copy(); place(im, paper_sheet(), 960, 400, -2, scale=1.15); return da2._finish(im, 0, dim)


def s_paper(img, t, T, D):
    img.paste(paper_table()); plate(img, 960, 940, [SM("IT STUDIES ONE CASE: " + NAME, CREAM, 5, 38)], P("b1", "one")(T))


def s_middle(img, t, T, D):
    img.paste(archive()); glow(img, 800, 600, 420, "#9fc8ff", .3); sil(img, 800, 950, 560, "stand", 1, "#9fc8ff", T); named(img, 1400, 330, pop(t, .2, .5))
    plate(img, 1400, 560, [SM("THE MIDDLE OFFICE", AMB, 6, 34), IT("where trades are recorded and checked", 32, CREAM)], P("b2", "middle")(T))


def s_desk(img, t, T, D):
    img.paste(floor_set()); sil(img, 1010, 1050, 470, "sit", 1, "#ffd9a0", T); named(img, 560, 300, pop(t, .15, .4))


def bet_chart(img, T, ka, kb, la=1.0, lb=1.0):
    y0, full = 880, 600
    with Pen((250, 200, 1700, 900)).on(img) as p:
        p.line([(300, y0), (1640, y0)], GREY, 4)
        for x, v, k, c in ((560, 30, ka, AMB), (1320, 49, kb, REDC)):
            if k > .01: h = full * v / 52 * ease(k); p.rect((x - 150, y0 - h, x + 150, y0), c, 5); p.rect((x + 70, y0 - h + 3, x + 147, y0 - 3), shade(c, .78), 0)
    for x, v, k, lk, num, when, what in ((560, 30, ka, la, "about €30 BILLION", "THROUGH 2007", "a bet that markets would fall"), (1320, 49, kb, lb, "€49 BILLION", "2 TO 18 JANUARY 2008", "a bet that markets would rise")):
        if k > .01:
            h = full * v / 52 * ease(k); text(img, x, y0 - h - 50, num, 56, "old", CREAM, "mm", alpha=clamp(k * 2.5 - 1.5))
        text(img, x, y0 + 44, when, 30, "sans-bold", CREAM, "mm", 4, alpha=clamp(lk)); text(img, x, y0 + 90, what, 30, "serif-italic", GREY, "mm", alpha=clamp(lk))


def s_bet07(img, t, T, D):
    img.paste(ground("ink")); head(img, "ONE-WAY BETS, WITH NO REAL HEDGE", pop(t, .15, .4), 110); bet_chart(img, T, clamp(.3 + .7 * (T - S("b5")) / (Wd("b5", "thirty") - S("b5"))), 0, 1, 0); source(img, REPORT, pop(t, .8, .6), 1030)


def s_gain(img, t, T, D):
    img.paste(ground("gold")); head(img, "THE 2007 BET IS CLOSED", 1, 150); coins(img, 250, 940, 16, .15 + t / 1.6, 1.3); coins(img, 1670, 940, 16, .15 + t / 1.6, 1.3)
    stat(img, T, at("b6", "one"), "+ €1.5 BILLION", ["A GAIN", "hidden, like the bet"], REPORT + " · the paper: “nearly 1.5 billion”", GREEN, y=470, size=210)


def s_bet08(img, t, T, D):
    img.paste(ground("ink")); head(img, "ONE-WAY BETS, WITH NO REAL HEDGE", 1, 110); bet_chart(img, T, 1, clamp((T - Wd("b7", "bet")) / max(.4, Wd("b7", "forty-nine") - Wd("b7", "bet"))), 1, P("b7", "january")(T)); source(img, REPORT, 1, 1030)


def s_hide(img, t, T, D):
    img.paste(ground("ink")); g = pop(T, at("c2", "fictitious"), .6); c2 = pop(T, S("c2") - .2, .4)
    if c2 < 1: head(img, "HOW DO YOU HIDE A BET THAT SIZE?", pop(t, .15, .4) * (1 - c2), 120, AMB, 40)
    if c2 > 0: plate(img, 960, 130, [SM("THE COURTS FOUND: FICTITIOUS TRADES", CREAM, 6, 36), IT("entered into the bank’s computers", 32)], c2)
    seesaw(img, 960, 720, 15 - 1.5 * math.sin(T * 1.3), left={"label": "€49 BILLION", "sub": "the real bet", "w": 400, "h": 300, "color": REDC, "size": 44},
           right={"label": "FICTITIOUS", "sub": "TRADES", "ghost": True, "w": 300, "h": 280, "color": CREAM, "alpha": g} if g > 0 else None)
    source(img, "Paris criminal court, 5 October 2010 · Paris court of appeal, 24 October 2012", c2, 1030)


@static
def monitor():
    p = Pen((0, 0, W, H)); p.rbox((230, 80, 1690, 910), 30, "#15171d", 6); p.rect((262, 112, 1658, 878), "#10243a", 3); p.rect((900, 910, 1020, 990), "#22252d", 5); p.rbox((700, 985, 1220, 1020), 10, "#22252d", 5)
    return p.image()


def s_screen(img, t, T, D):
    img.paste(ground("cold")); paste(img, monitor()); glow(img, 960, 500, 700, "#9fc8ff", .25)
    seesaw(img, 960, 660, 1.2 * math.sin(T * 2), left={"label": "A BET", "w": 250, "h": 230, "color": AMB}, right={"label": "HEDGE", "w": 250, "h": 230, "color": TEAL}, half=430)
    plate(img, 960, 190, [SM("WHAT THE SCREEN SHOWED", CREAM, 7, 36)], pop(t, .15, .4)); plate(img, 960, 830, [SM("LEVEL", GREEN, 12, 40)], P("c3", "level")(T), bg=None)


def s_real(img, t, T, D):
    img.paste(ground("red")); k = ease(clamp(t / .7)); n = P("c4", "nothing")(T)
    seesaw(img, 960, 720, 16 * k + (1 - k) * 0 + 1.2 * math.sin(T * 9) * (1 - clamp(t / 1.4)), left={"label": "€49 BILLION", "sub": "the real bet", "w": 400, "h": 300, "color": REDC, "size": 44}, right={"label": "NOTHING", "ghost": True, "w": 280, "h": 260, "color": GREY, "alpha": .35 + .65 * n})
    plate(img, 960, 130, [SM("WHAT WAS REAL", CREAM, 7, 36)], pop(t, .15, .4))


def s_alarms(img, t, T, D):
    img.paste(ground("ink")); t1 = at("c6", "seventy-four"); lit = int(74 * clamp(.12 + .88 * (T - S("c5")) / (t1 - S("c5"))))
    bells(img, 74, lit, T, box=(110, 190, 1070, 900), cols=11); head(img, "THE ALARMS DID RING", pop(t, .15, .4) * (1 - pop(T, t1, .3)), 110, AMB)
    stat(img, T, t1, "74", ["ALERTS", "none uncovered the hidden bets"], "", AMB, x=1490, y=420, size=330, unit_size=36, w=700)
    source(img, REPORT + " · the paper cites at least 93, an earlier count", pop(T, t1, .6), 1010)


def call_scene(img, T, k=1.0):
    img.paste(floor_set(blur=5, dim=.5, hot=False)); glow(img, 470, 620, 420, AMB, .3); sil(img, 470, 1010, 560, "stand", 1, AMB, T); tower(img, 1500, 940, 1.2, lit=.45)
    route(img, [(600, 520), (800, 380), (1050, 330), (1280, 400), (1390, 520)], clamp(k), color=AMB, r=7, gap=30)


def s_call(img, t, T, D):
    call_scene(img, T, (T - at("c7", "checked")) / 1.3); plate(img, 470, 250, [SM("A CONTROLLER", CREAM, 6, 34)], pop(t, .15, .4)); plate(img, 1500, 250, [SM("THE OTHER BANK", CREAM, 6, 30), SM("NAMED ON THE TRADES", CREAM, 6, 30)], P("c7", "other")(T))


@static
def record_table():
    im = tabletop(kind="cloth", wood="#3a3040").copy(); place(im, note("A SET OF TRADES", ["The other bank’s answer:"], 820, size=54, head_size=40, pinned=False), 960, 380, 3, scale=1.3); return im


def s_norecord(img, t, T, D):
    img.paste(record_table()); stamp(img, 960, 780, "NO RECORD", T, S("c8") + .1, 120, rot=-6)


# ------------------------------------------------------------------ III. What the courts decided
def s_court(img, t, T, D):
    img.paste(court()); crowd(img, 1090, n=11, h=250, seed=3, T=T, hats=False); plate(img, 960, 250, [("GUILTY", 120, "old", CREAM)], P("d1", "found")(T), bg=None)


def s_charges(img, t, T, D):
    img.paste(court(blur=8, dim=.4)); head(img, "GUILTY OF", 1, 150, AMB, 40)
    for y, w, s in ((300, "breach", "BREACH OF TRUST"), (480, "forgery", "FORGERY"), (660, "unauthorised", "UNAUTHORISED USE OF THE BANK’S COMPUTERS")):
        plate(img, 960, y, [SM(s, CREAM, 6, 44)], P("d1", w, lead=.5)(T), pad=30)
    source(img, "Paris criminal court, 5 October 2010", pop(t, .3, .5), 900)


def s_sentence(img, t, T, D):
    img.paste(court(blur=10, dim=.3)); head(img, "THE SENTENCE", 1, 130)
    stat(img, T, at("d2", "five"), "5 YEARS", ["IN PRISON", "two of them suspended"], "", CREAM, x=470, y=440, size=150, unit_size=38, w=760)
    stat(img, T, at("d2", "four"), "€4.9 BILLION", ["TO REPAY TO THE BANK"], "", REDC, x=1380, y=440, size=128, unit_size=38, w=900)
    source(img, "Paris criminal court, 5 October 2010 · upheld by the Paris court of appeal, 24 October 2012", pop(t, .6, .6), 960)


def two_sides(img, T, a, b, la, lb, foot=None, fk=0.0):
    img.paste(ground("cold")); glow(img, 480, 640, 420, AMB, .3 * a); sil(img, 480, 960, 560, "stand", 1, AMB, T); tower(img, 1440, 960, 1.15, lit=.4)
    plate(img, 480, 230, la, a); plate(img, 1440, 230, lb, b)
    text(img, 480, 1010, NAME, 26, "sans-bold", GREY, "mm", 5); text(img, 1440, 1010, BANK, 26, "sans-bold", GREY, "mm", 5)
    if foot: plate(img, 960, 600, foot, fk, pad=20)


def s_two(img, t, T, D):
    two_sides(img, T, pop(T, S("d3") - .1, .4), P("d4", "denies")(T), [SM("HE HAS ALWAYS SAID", AMB, 6, 30), SF("his superiors knew", 44)], [SM("THE BANK", SKY, 6, 30), SF("denies it", 44)],
              [SM("THE CRIMINAL COURTS FOUND", CREAM, 5, 28), SF("the bank did not know", 40)], P("d4", "criminal")(T))


def s_bank(img, t, T, D):
    img.paste(ground("cold")); tower(img, 520, 1060, 1.0, lit=.15, color="#2a3244", seed=5); tower(img, 1400, 1060, 1.1, lit=.15, color="#2a3244", seed=7); glow(img, 960, 700, 520, "#9fc8ff", .3); tower(img, 960, 1070, 1.45, lit=.5)
    plate(img, 960, 170, [("AND THE BANK?", 80, "old", CREAM)], pop(t, .15, .4), bg=None)


def s_fine(img, t, T, D):
    img.paste(ground("cold")); tower(img, 170, 1090, .78, lit=.35, seed=4); tower(img, 400, 1090, .6, lit=.2, color="#2a3244", seed=6); tower(img, 1750, 1090, .78, lit=.35, seed=9); tower(img, 1520, 1090, .6, lit=.2, color="#2a3244", seed=3); head(img, "FRANCE’S BANKING REGULATOR · 2008", 1, 150)
    stat(img, T, at("d6", "four"), "€4 MILLION", ["FINE AND REPRIMAND", "for serious shortcomings in internal controls"], "French Banking Commission (Commission bancaire), 4 July 2008 · the legal maximum then was €5 million", SKY, y=470, size=220)


TS = lambda s: (s, 27, "sans-bold", AMB, 3)
TI = lambda s: (s, 31, "serif-italic", CREAM)


def s_tl1(img, t, T, D):
    img.paste(ground("ink")); head(img, "THE CRIMINAL CASE", pop(t, .15, .4), 110); k = P("d7", "upheld")(T)
    timeline(img, [(2008.07, [TS("JANUARY 2008"), TI("the loss is announced")]), (2010.76, [TS("OCTOBER 2010"), TI("guilty: 5 years, 2 suspended")]), (2012.81, [TS("OCTOBER 2012"), TI("appeal court: upheld")]),
                   (2014.21, [TS("MARCH 2014 · HIGHEST COURT"), TI("conviction upheld"), TI("damages cancelled")])], [pop(t, .2, .4), pop(t, .5, .4), pop(t, .8, .4), k], years=(2007.3, 2015.6), upto=.62 + .38 * k)
    source(img, "Cour de cassation, 19 March 2014 · it sent the question of damages to another court", k, 1010)


@static
def gate_set():
    im = exterior(sky="dawn", hills=1, trees="round", n_trees=3, horizon=820, seed=5).copy()
    with Pen((0, 380, W, 880)).on(im) as p:
        p.rect((-10, 430, 760, 850), "#6a6e78", 5); p.rect((1060, 430, W + 10, 850), "#6a6e78", 5); p.rect((-10, 410, 760, 440), "#4a4e58", 4); p.rect((1060, 410, W + 10, 440), "#4a4e58", 4)
        p.rect((720, 400, 780, 850), "#565a64", 5); p.rect((1040, 400, 1100, 850), "#565a64", 5); p.poly([(780, 470), (880, 500), (880, 850), (780, 850)], "#3a3f4a", 5)
    return im


def s_release(img, t, T, D):
    img.paste(gate_set()); sil(img, lerp(930, 1330, ease(t / D)), 950, 420, "walk", 1, "#f0a05a", T * 1.5)
    plate(img, 560, 250, [SM("RELEASED WITH", CREAM, 5, 30), SM("AN ELECTRONIC TAG", CREAM, 5, 30)], P("d8", "released")(T)); plate(img, 1300, 250, [SM("LESS THAN FIVE MONTHS", CREAM, 5, 30), SM("IN PRISON", CREAM, 5, 30)], P("d8", "less")(T))
    source(img, "RTÉ and AFP, 8 September 2014 · reports of the time served range from 110 to about 150 days", pop(t, .6, .6), 1005)


def s_cut(img, t, T, D):
    img.paste(ground("gold")); head(img, "2016 · THE DAMAGES, TRIED AGAIN", pop(t, .15, .4), 110); k = pop(t, .3, .5); c = P("d9", "cut")(T)
    big(img, 960, 290, "€4.9 BILLION", 130, mix(CREAM, GREY, c * .6), k)
    if c > 0:
        with Pen((480, 260, 1440, 320)).on(img) as p: p.line([(520, 296), (520 + 880 * c, 286)], OUT, 16); p.line([(520, 296), (520 + 880 * c, 286)], REDC, 9)
    stat(img, T, at("d9", "one"), "€1 MILLION", ["WHAT HE OWES THE BANK"], "Versailles court of appeal, 23 September 2016 · it cited “multiple errors committed by the bank” (Reuters)", AMB, y=620, size=210)


def s_tl2(img, t, T, D):
    img.paste(ground("ink")); head(img, "LATER RULINGS", pop(t, .15, .4), 110)
    timeline(img, [(2016.73, [TS("SEPTEMBER 2016"), TI("damages cut to €1 million")]), (2018.72, [TS("SEPTEMBER 2018"), TI("request to reopen the case: refused")]),
                   (2018.97, [TS("DECEMBER 2018"), TI("appeal court: dismissal was justified"), TI("(a 2016 labour award is reversed)")]), (2021.21, [TS("MARCH 2021"), TI("highest court: his appeal"), TI("on the dismissal is rejected")])],
             [pop(t, .2, .4), pop(t, .6, .4), pop(t, 1.0, .4), pop(t, 1.5, .4)], years=(2015.6, 2022.2), upto=clamp(.2 + t / 2.2), drop=190)
    source(img, "AFP, Reuters, Bloomberg; Paris court of appeal, 19 December 2018; Cour de cassation, 17 March 2021", pop(t, .8, .6), 1010)


# ------------------------------------------------------------------ IV. The paper's question
def question(img, T, k1, k2, kd=1.0):
    img.paste(ground("dawn")); chibi(img, TOM, 290, 800, h=360, T=T, face=1, expr="neutral"); figure(img, 1630, 800, 380, "stand", face=-1, T=T, color=rgb(REDC))
    text(img, 290, 850, "A TRADER", 32, "sans-bold", CREAM, "mm", 6); text(img, 1630, 850, "A ROGUE", 32, "sans-bold", REDC, "mm", 6)
    plate(img, 1500, 950, [IT("the paper’s definition: someone “not limited", 30, CREAM), IT("by the limits” they are meant to work under", 30, CREAM)], kd, pad=14)
    arrow(img, (520, 480), (1400, 480), CREAM, k1, 8, 26); plate(img, 960, 380, [("DO TRADERS BECOME ROGUES?", 50, "old", CREAM)], k1, bg=None)
    arrow(img, (1400, 640), (520, 640), AMB, k2, 8, 26); plate(img, 960, 730, [("OR DO ROGUES BECOME TRADERS?", 50, "old", AMB)], k2, bg=None)


def s_question(img, t, T, D): question(img, T, P("e2", "do")(T), P("e2", "or")(T), pop(t, .6, .5))


def s_which(img, t, T, D):
    img.paste(floor_set(blur=9, dim=.45, hot=False)); soft(img, TOM, 960, 1100, h=800, T=T, expr="worried")
    plate(img, 400, 330, [SM("DOES THE JOB", CREAM, 5, 34), SM("MAKE THE RULE-BREAKER?", CREAM, 5, 34)], P("e3", "job")(T)); plate(img, 1520, 330, [SM("OR DOES THE RULE-BREAKER", AMB, 5, 34), SM("CHOOSE THE JOB?", AMB, 5, 34)], P("e3", "or")(T))


def s_pressure(img, t, T, D):
    img.paste(floor_set(dim=.75, hot=False)); chibi(img, TOM, 640, 1030, h=500, T=T, face=1, expr="worried", arms="hold"); arrow(img, (1420, 900), (1420, 330), AMB, clamp(t / 2.2), 16, 44); text(img, 1420, 950, "PROFIT TARGET", 30, "sans-bold", AMB, "mm", 6)
    plate(img, 960, 190, [SM("“TREMENDOUS PRESSURE TO GENERATE PROFITS”", CREAM, 4, 36), IT("the paper, section 6", 30)], P("e5", "tremendous")(T))


def s_winlose(img, t, T, D):
    img.paste(corkboard()); place(img, note("", ["A FORBIDDEN BET . . ."], 760, color="#f4e2c0", size=48), 960, 250, -2)
    a, b = P("e6", "wins")(T), P("e6", "loses")(T); string(img, (860, 330), (560, 480), a); string(img, (1060, 330), (1360, 480), b)
    pinned(img, note(". . . WINS", ["It is often overlooked."], 620, size=50, head_size=44, head_color="#2a6a3a"), 520, 640, -4, a); pinned(img, note(". . . LOSES", ["“It is then said that the trader has turned rogue.”"], 660, size=46, head_size=44), 1400, 660, 3, b)
    source(img, "the paper, section 3.1", pop(t, .6, .6), 1030)


def s_rope(img, t, T, D):
    img.paste(floor_set(blur=7, dim=.42, hot=False)); x = lerp(620, 900, t / D); y = rope(img, 620, x); pole(img, x, y - 190, T); chibi(img, MINA, x, y + 8, h=430, T=T, face=1, expr="worried", arms="hold", walk=True)
    plate(img, 1400, 250, [SM("A RISK MANAGER", CREAM, 6, 34), IT("the paper’s picture: “a slow walk on a tight rope”", 30, CREAM)], P("e8", "risk")(T)); plate(img, 330, 1000, [IT("Mina, an invented risk manager", 30, CREAM)], pop(t, .2, .5), pad=14)


def s_rope2(img, t, T, D):
    img.paste(floor_set(blur=12, dim=.32, hot=False)); y = rope(img, 800, 960, 60); pole(img, 960, y - 250, T, 420); chibi(img, MINA, 960, y + 10, h=570, T=T, face=0, expr="worried", arms="hold")
    plate(img, 400, 300, [SM("PAID FROM THE PROFITS", CREAM, 5, 32), SM("THAT RISK PRODUCES", CREAM, 5, 32)], P("e9", "pay")(T)); plate(img, 1520, 300, [SM("DONE WELL,", CREAM, 5, 32), SM("NOBODY SEES IT", CREAM, 5, 32)], P("e9", "nobody")(T))
    source(img, "the paper, section 4.4", pop(t, .6, .6), 1040)


def s_pushback(img, t, T, D):
    img.paste(ground("cold"))
    with Pen((300, 560, 1640, 900)).on(img) as p: p.rect((440, 690, 800, 880), "#4a5266", 5); p.rect((1160, 760, 1480, 880), "#4a5266", 5); p.line([(300, 882), (1640, 882)], GREY, 4)
    chibi(img, TOM, 620, 690, h=360, T=T, face=1, expr="smile", arms="hips"); coins(img, 880, 870, 12, P("e10", "more")(T)); chibi(img, MINA, 1320, 760, h=340, T=T + 1, face=-1, expr="worried")
    plate(img, 620, 140, [SM("PAID MORE", GOLD, 6, 34)], P("e10", "more")(T)); plate(img, 620, 232, [SM("ASSUMED TO KNOW MORE", GOLD, 6, 30)], P("e10", "assumed")(T), anchor="mm")
    plate(img, 1340, 330, [SM("THE WATCHERS OFTEN", CREAM, 5, 32), SM("DO NOT PUSH BACK", CREAM, 5, 32)], P("e10", "watchers")(T)); source(img, "the paper, section 4.4 · its view of the norm, not a measurement", pop(t, .6, .6), 1010)


def s_rules(img, t, T, D):
    img.paste(ground("ink")); head(img, "EACH ROUND OF BANKING RULES: MORE COMPLEX", pop(t, .15, .4), 130)
    for i, (x, n, name) in enumerate(((480, 8, "BASEL I"), (960, 19, "BASEL II"), (1440, 36, "BASEL III"))):
        k = pop(t, .2 + i * .9, .9); stack(img, x, 860, n, k); text(img, x, 910, name, 36, "sans-bold", CREAM, "mm", 6, alpha=clamp(k * 3))
    source(img, "the Basel accords on banking rules · the paper, section 4.5 · the stacks are a picture, not page counts", pop(t, .6, .6), 1010)


def s_glass(img, t, T, D):
    img.paste(ground("cold")); glow(img, 960, 600, 700, GLASS, .25); castle(img, 960, 930, clamp((T - at("e12", "easy")) / .7), 1.0, clamp(.5 + t / 1.6))
    plate(img, 960, 150, [("A GLASS CASTLE?", 84, "old", CREAM)], P("e12", "glass")(T), bg=None); source(img, "the paper’s image, section 4.5: more complex rules “are generally easier to break”", pop(t, .6, .6), 1020)


def s_barings(img, t, T, D):
    img.paste(corkboard()); k = P("e13", "one")(T); string(img, (700, 420), (1060, 560), k)
    pinned(img, note("26 FEBRUARY 1995", ["Barings Bank", "collapses"], 560, size=56, head_size=34), 520, 430, -4, pop(t, .1, .4))
    pinned(img, note("NICK LEESON, A TRADER IN SINGAPORE", ["ran both the trading and the bookkeeping"], 760, size=48, head_size=28, foot="the paper, section 4.8"), 1300, 620, 3, k)


def s_money(img, t, T, D):
    img.paste(ground("gold")); a, b, c = P("e15", "profits")(T), P("e15", "losses")(T), P("e15", "incentive")(T); chibi(img, TOM, 960, 800, h=400, T=T, face=0, expr="smile" if b < .5 else "neutral")
    coins(img, 360, 800, 11, a); arrow(img, (460, 640), (790, 640), GREEN, a, 12, 34); plate(img, 420, 330, [SM("PROFITS", GREEN, 8, 40), IT("the trader shares them", 32, CREAM)], a)
    tower(img, 1560, 810, .8, lit=.3); arrow(img, (1130, 640), (1430, 640), REDC, b, 12, 34); plate(img, 1500, 230, [SM("LOSSES", REDC, 8, 40), IT("the trader does not", 32, CREAM)], b)
    plate(img, 960, 950, [SM("“EVERY INCENTIVE TO TAKE RISKIER BETS”", CREAM, 4, 34), IT("the paper, section 6, on trading with other people’s capital", 28)], c)


# ------------------------------------------------------------------ V. What the paper proposes
SIGNS = [(420, 270, -5, "cancelled", "Trades that keep being cancelled"), (1500, 280, 4, "partners", "Trading partners nobody can name"), (430, 800, 3, "explanations", "Explanations nobody understands"), (1500, 810, -3, "holiday", "A trader who never takes a holiday")]


@static
def signs_board():
    im = corkboard().copy(); place(im, note("", ["WARNING", "SIGNS"], 430, color="#f4e2c0", size=64), 960, 520, -2); return im


def s_signs0(img, t, T, D):
    img.paste(signs_board()); plate(img, 960, 930, [IT("from the paper’s section 5: a mock “guide”, offered as a checklist for auditors", 32, CREAM)], pop(t, .5, .5), pad=16)


def s_signs(img, t, T, D):
    img.paste(signs_board())
    for x, y, r, w, s in SIGNS:
        k = P("f3", w, lead=.5)(T); string(img, (960 + (x - 960) * .3, 520 + (y - 520) * .35), (x + (960 - x) * .35, y + (520 - y) * .3), k); pinned(img, note("", [s], 520, size=46), x, y, r, k)


def s_smaller(img, t, T, D):
    img.paste(ground("calm")); k = P("f4", "smaller")(T); gauge(img, 480, 930, 260, 700, .2 + .05 * math.sin(T * 1.4), lerp(.72, .34, k), "LIMIT")
    plate(img, 1340, 330, [SM("SMALLER BETS", TEAL, 8, 44)], k); plate(img, 1340, 600, [SM("SHARE THE PROFITS?", CREAM, 5, 34), SM("THEN ANSWER FOR THE LOSSES", CREAM, 5, 34)], P("f4", "answer")(T)); source(img, "the paper, section 6", pop(t, .6, .6), 1020)


def s_simple(img, t, T, D):
    img.paste(ground("calm")); k = clamp((T - at("f5", "simpler")) / 1.3); scribble(img, 960, 480, 1300, 520, k); plate(img, 960, 850, [SM("SIMPLER  ·  MORE OPEN", TEAL, 10, 48)], P("f5", "simpler")(T), bg=None)
    source(img, "“design social systems that minimize complexity . . . with public transparency” · the paper, section 6", pop(t, .4, .6), 1010)


def s_scales(img, t, T, D):
    img.paste(ground("dawn")); tl = 13 * ease(clamp((T - at("f6", "too")) / 1.2)) + .8 * math.sin(T * 1.6); scales(img, 960, 330, tl)
    plate(img, 960, 150, [IT("“Mathematically Sophisticated Models or Merely Superior Morals?”", 44, CREAM)], pop(t, .2, .5), bg=None); source(img, "the title of the paper’s section 6 · it questions an “over dependence on very complex mathematical models”", pop(t, .6, .6), 1010)


def s_class(img, t, T, D):
    img.paste(classroom()); chibi(img, TEACHER, 640, 950, h=480, T=T, face=1, expr="smile", talk=(T * .6) % 1 < .6, arms="point"); chibi(img, KID_A, 1130, 980, h=330, T=T, face=-1, expr="smile"); chibi(img, KID_B, 1380, 985, h=330, T=T + 1, face=-1, expr="neutral")
    plate(img, 1280, 270, [SM("ETHICS, TAUGHT EARLY", CREAM, 6, 36)], P("f7", "ethics")(T)); plate(img, 1280, 390, [SM("LEADERS WHO SET THE EXAMPLE", CREAM, 6, 32)], P("f7", "leaders")(T))


def s_answer(img, t, T, D):
    img.paste(classroom(blur=9, dim=.3)); plate(img, 960, 260, [SM("THE PAPER’S OWN ANSWER", AMB, 8, 32)], pop(t, .15, .4), bg=None)
    big(img, 960, 450, "“the rogue must have been created", 74, CREAM, P("f8", "rogue")(T)); big(img, 960, 570, "long before he became a trader.”", 74, CREAM, P("f8", "long")(T))
    plate(img, 960, 730, [IT("Kashyap (2021), section 6 · an argument, not a finding about any one person", 32)], P("f8", "long")(T), bg=None)


def s_essay(img, t, T, D):
    img.paste(paper_table()); stamp(img, 960, 850, "AN ESSAY, NOT AN EXPERIMENT", T, at("g1", "essay"), 64, rot=-3)


def s_args(img, t, T, D):
    img.paste(paper_table(dim=.55)); plate(img, 620, 840, [("ARGUMENTS", 70, "old", GREEN), IT("yes", 40, CREAM)], P("g2", "arguments")(T), pad=34); plate(img, 1320, 840, [("MEASUREMENTS", 70, "old", REDC), IT("no", 40, CREAM)], P("g2", "not")(T), pad=34)


def s_two2(img, t, T, D):
    two_sides(img, T, P("g4", "man")(T), P("g4", "bank")(T), [SM("HE SAYS", AMB, 6, 30), SF("he was not alone", 44)], [SM("THE BANK SAYS", SKY, 6, 30), SF("he was", 44)],
              [IT("criminal courts, 2010 to 2014: he acted alone", 28, CREAM), IT("regulator, 2008, and civil court, 2016: the bank’s controls failed", 28, CREAM)], pop(T, E("g4") - 1.6, .5))


# ------------------------------------------------------------------ the close
def s_there(img, t, T, D):
    img.paste(ground("ink")); gauge(img, 400, 930, 240, 700, .96, .3, "THE LIMIT"); bells(img, 30, 30 * P("k2", "alarms")(T), T, box=(1000, 330, 1760, 800), cols=6)
    plate(img, 620, 130, [SM("THE LIMIT WAS THERE", CREAM, 6, 36)], pop(t, .2, .4)); plate(img, 1380, 220, [SM("THE ALARMS RANG", AMB, 6, 36)], P("k2", "alarms")(T))


def s_onecheck(img, t, T, D):
    call_scene(img, T, t / 1.5); plate(img, 960, 190, [("ONE PERSON · ONE FACT, CHECKED", 60, "old", CREAM)], P("k3", "one")(T), bg=None)


def s_q2(img, t, T, D): question(img, T, pop(t, .1, .5), P("k4", "or")(T), 0)


def s_end(img, t, T, D):
    img.paste(classroom(blur=10, dim=.32)); plate(img, 960, 200, [IT("the paper’s reply: look earlier", 46, CREAM)], pop(t, .2, .5), bg=None)
    for y, w, s in ((400, "teach", "WHAT WE TEACH"), (560, "reward", "WHAT WE REWARD"), (720, "ask", "WHAT WE CHOOSE NOT TO ASK")): plate(img, 960, y, [(s, 66, "old", CREAM)], P("k5", w, lead=.6)(T), bg=None)


SRC = [("THE PAPER", ["Ravi Kashyap (2021). “Do Traders Become Rogues? Or Do Rogues Become Traders? The Om of Jerome and The Karma of Kerviel . . .”", "Arizona State University Corporate and Business Law Journal, 2(1), 89-135. An essay: it argues, it does not measure.",
                      "“Rogue”, “Om” and “Karma” are the paper’s words; it does not define the last two."]),
       ("THE CASE", ["Société Générale: its announcement of 24 January 2008; its General Inspection’s “Mission Green” report, May 2008;", "its published account of the case. French Banking Commission, decision of 4 July 2008.",
                     "Paris criminal court (2010) · Paris court of appeal (2012, 2018) · Cour de cassation (2014, 2021) · Versailles court of appeal (2016),", "as reported by Reuters, AFP, AP, Bloomberg and others. Barings: Encyclopaedia Britannica; National Library of Singapore."]),
       ("THIS FILM", ["Tom, Mina, the teacher and the pupils are invented. The trader is shown only as a silhouette; no real person and no logo is drawn.", "Where his account and the bank’s differ, both are given. The voice is a computer’s."])]


def s_sources(img, t, T, D):
    img.paste((8, 7, 8), (0, 0, W, H)); k = ease(t / .6); text(img, 960, 86, "SOURCES", 40, "sans-bold", AMB, "mm", 14, alpha=k); y = 160
    for hd, rows in SRC:
        text(img, 960, y, hd, 26, "sans-bold", CREAM, "mm", 8, alpha=k); y += 44
        for r in rows: text(img, 960, y, r, 27, "serif", GREY, "mm", alpha=k); y += 40
        y += 34
    plate(img, 960, 990, [SM("FACTS AS OF 8 DECEMBER 2026  ·  NOT FINANCIAL ADVICE", CREAM, 6, 30)], pop(t, .8, .6), pad=18)


T0 = E("o6") + .9
SHOTS = [
    shot(0, s_paris, cam="in", grade="night", tag="PARIS"),
    shot(S("o2") - .3, s_floor, cam="in", grade="tension", tag="INSIDE THE BANK"),
    shot(S("o3") - .3, s_fifty, cam="still", grade="neutral"),
    shot(S("o4") - .3, s_unapproved, cam="in", grade="cold"),
    shot(S("o5") - .3, s_loss, cam="still", grade="neutral"),
    shot(E("o5") + .5, s_how, cam="in", grade="tension"),
    shot(T0, s_title, cam="still", grade="neutral", trans="black"),

    shot(C("a2"), card("I", "What a Trader Does", "gear"), cam="still", grade="card", trans="black"),
    shot(N("a2"), s_job, cam="in", grade="neutral", trans="black", tag="ANY BANK · A TRADING DESK"),
    shot(S("a3") - .3, s_limit, cam="still", grade="neutral"),
    shot(S("a5") - .3, s_hedge, cam="still", grade="neutral", trans="dissolve"),
    shot(S("a6") - .3, s_level, cam=cam(1.0, 1.04), grade="neutral"),
    shot(S("a8") - .3, s_def, cam=cam(1.0, 1.07), grade="cold"),

    shot(C("b1"), card("II", "The Hidden Bet", "flame"), cam="still", grade="card", trans="black"),
    shot(N("b1"), s_paper, cam="in", grade="warm", trans="black"),
    shot(S("b2") - .3, s_middle, cam="in", grade="cold", tag=BANK + " · 2000"),
    shot(S("b3") - .3, s_desk, cam="in", grade="tension", tag="2005 · A TRADING DESK"),
    shot(S("b5") - .3, s_bet07, cam="still", grade="neutral"),
    shot(S("b6") - .3, s_gain, cam="still", grade="neutral"),
    shot(S("b7") - .3, s_bet08, cam="still", grade="neutral"),
    shot(S("c1") - .3, s_hide, cam=cam(1.0, 1.04), grade="neutral"),
    shot(S("c3") - .3, s_screen, cam="in", grade="neutral"),
    shot(S("c4") - .3, s_real, cam="still", grade="neutral"),
    shot(S("c5") - .3, s_alarms, cam="still", grade="neutral"),
    shot(S("c7") - .3, s_call, cam="in", grade="neutral", tag="JANUARY 2008"),
    shot(S("c8") - .3, s_norecord, cam="in", grade="cold"),

    shot(C("d1"), card("III", "What the Courts Decided", "tower"), cam="still", grade="card", trans="black"),
    shot(N("d1"), s_court, cam="in", grade="tension", trans="black", tag="PARIS · 5 OCTOBER 2010"),
    shot(at("d1", "breach", lead=.35), s_charges, cam="still", grade="neutral", trans="dissolve"),
    shot(S("d2") - .3, s_sentence, cam="still", grade="neutral"),
    shot(S("d3") - .3, s_two, cam=cam(1.05, 1.07, -110, 0, -110, 0), grade="neutral"),
    shot(S("d4") - .3, s_two, cam=cam(1.07, 1.0, -110, 0, 0, 0), grade="neutral"),
    shot(S("d5") - .3, s_bank, cam="in", grade="night"),
    shot(S("d6") - .3, s_fine, cam="still", grade="neutral"),
    shot(S("d7") - .3, s_tl1, cam="still", grade="neutral"),
    shot(S("d8") - .3, s_release, cam="right", grade="dawn", tag="8 SEPTEMBER 2014"),
    shot(S("d9") - .3, s_cut, cam="still", grade="neutral"),
    shot(S("d10") - .3, s_tl2, cam="still", grade="neutral"),

    shot(C("e2"), card("IV", "The Paper’s Question", "star"), cam="still", grade="card", trans="black"),
    shot(N("e2"), s_question, cam="still", grade="neutral", trans="black"),
    shot(S("e3") - .3, s_which, cam="in", grade="neutral"),
    shot(S("e5") - .3, s_pressure, cam="in", grade="tension"),
    shot(S("e6") - .3, s_winlose, cam=cam(1.0, 1.04), grade="warm"),
    shot(S("e8") - .3, s_rope, cam="right", grade="neutral"),
    shot(S("e9") - .3, s_rope2, cam="in", grade="neutral"),
    shot(S("e10") - .3, s_pushback, cam="still", grade="neutral"),
    shot(S("e11") - .3, s_rules, cam="still", grade="neutral"),
    shot(S("e12") - .3, s_glass, cam="in", grade="neutral"),
    shot(S("e13") - .3, s_barings, cam=cam(1.0, 1.05), grade="warm"),
    shot(S("e15") - .3, s_money, cam="still", grade="neutral"),

    shot(C("f2"), card("V", "What the Paper Proposes", "sun"), cam="still", grade="card", trans="black"),
    shot(N("f2"), s_signs0, cam="in", grade="warm", trans="black"),
    shot(S("f3") - .3, s_signs, cam=cam(1.06, 1.0), grade="warm"),
    shot(S("f4") - .3, s_smaller, cam="still", grade="neutral"),
    shot(S("f5") - .3, s_simple, cam="still", grade="neutral"),
    shot(S("f6") - .3, s_scales, cam="still", grade="neutral"),
    shot(S("f7") - .3, s_class, cam="in", grade="warm", tag="LONG BEFORE ANY TRADING FLOOR"),
    shot(S("f8") - .3, s_answer, cam="in", grade="sepia", trans="dissolve"),
    shot(S("g1") - .3, s_essay, cam="in", grade="warm"),
    shot(S("g2") - .3, s_args, cam="still", grade="warm"),
    shot(S("g4") - .3, s_two2, cam=cam(1.0, 1.04), grade="neutral"),

    shot(C("k2"), card("", "One Question", "bird"), cam="still", grade="card", trans="black"),
    shot(N("k2"), s_there, cam="still", grade="neutral", trans="black"),
    shot(S("k3") - .3, s_onecheck, cam="in", grade="neutral"),
    shot(S("k4") - .3, s_q2, cam="still", grade="neutral"),
    shot(S("k5") - .3, s_end, cam="in", grade="warm", trans="dissolve"),
    shot(E("k5") + 1.6, s_sources, cam="still", grade="card", trans="black"),
]

if __name__ == "__main__":
    run_shots(SHOTS, cast=sheet)
