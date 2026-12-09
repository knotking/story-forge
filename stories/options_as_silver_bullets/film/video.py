"""Options as Silver Bullets: a paper by Ravi Kashyap, told as Nora's Friday afternoon. One draw function per shot; every start comes
from the narration (S, E, Wd in kit.py look a line up by its id in script.json). Every figure and claim on screen is in ../research.md:
change the two together. Nora, Felix and the owner are invented; the author is a name on a card, never a drawing; no logo is drawn.
Every wandering line is an illustration (a seeded random walk), not data, and the film says so on screen."""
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


def hd(img, s, t, color=CREAM, y=110, sub=None, size=38):
    """The heading of a diagram: there from the first frames."""
    plate(img, 960, y, [SM(s, color, 8, size)] + ([IT(sub, 30)] if sub else []), pop(t, .0, .3), bg=None)


def stamp(img, x, y, s, T, t0, size=70, color=RED, rot=-10):
    t = T - t0
    if t < 0: return
    sc = 1 + 1.2 * (1 - ease(t / .16)); sp = stamp_mark(s, color, size).rotate(rot, resample=Image.BICUBIC, expand=True)
    if sc > 1.01: sp = sp.resize((int(sp.width * sc), int(sp.height * sc)), Image.BICUBIC)
    put(img, sp, x, y, "mm", alpha=clamp(t / .1))


CB = (300, 270, 1640, 850)                                                  # the chart's box
ILLU = "an illustration, not data"


def axis(img, X, Y, k=1.0, level="5,000", lk=1.0, x_end="3 MONTHS", top="SHARES NORA CAN REACH", x_start="TODAY", level_note="PROMISED"):
    x0, y0, x1, y1 = CB
    if top: text(img, x0 - 8, y0 - 44, top, 28, "sans-bold", GREY, "lm", 4, alpha=k)
    text(img, x0, y1 + 40, x_start, 26, "sans-bold", GREY, "mm", 4, alpha=k); text(img, X(1), y1 + 40, x_end, 26, "sans-bold", GREY, "mm", 4, alpha=k)
    if lk > .01 and level:
        text(img, x1 + 26, Y(5000) - 16, level, 46, "sans-bold", REDC, "lm", alpha=clamp(lk)); text(img, x1 + 26, Y(5000) + 26, level_note, 24, "sans-bold", REDC, "lm", 3, alpha=clamp(lk))


# ------------------------------------------------------------------ the cold open: Friday afternoon
def s_open(img, t, T, D):
    img.paste(office(blur=7, dim=.8)); soft(img, NORA, 1180, 1090, h=820, T=T, expr="worried", face=-1)
    desk_edge(img, 940); phone(img, 520, 944, 1.5, T, ring=True)


@static
def desk_top():
    im = tabletop(kind="wood").copy()
    for i, (x, y, r) in enumerate(((560, 520, -14), (700, 500, -4), (840, 520, 8))): place(im, cert(330), x, y, r)
    place(im, paper("", [("NORA", 64, "old"), ("LENDING DESK", 34, "sans-bold")], 520, color="#e6d7b0"), 1380, 300, 4)
    return im


def s_desk(img, t, T, D):
    img.paste(desk_top()); k = P("o2", "fee")(T)
    for i in range(3): coin_at(img, 1250 + i * 120, 700 + 6 * math.sin(T * 2 + i), 62, clamp(k * 3 - i * .7))
    plate(img, 1370, 860, [SM("SHE LENDS SHARES, FOR A FEE", CREAM, 6, 34)], k)


def s_ask(img, t, T, D):
    img.paste(ground("cold")); soft(img, FELIX, 520, 1090, h=820, T=T, expr="smile", face=1, talk=True)
    hd(img, "THE CLIENT ASKS", t, GREY, y=150, size=30)
    plate(img, 1330, 330, [BG("5,000", AMB, 150), SM("SHARES", CREAM, 10, 34)], P("o3", "five")(T), pad=30)
    plate(img, 1130, 650, [BG("3", AMB, 120), SM("MONTHS", CREAM, 10, 30)], P("o3", "three")(T), pad=30)
    plate(img, 1540, 650, [SM("FEE", CREAM, 10, 30), SM("FIXED", AMB, 10, 54), SM("TODAY", CREAM, 10, 30)], P("o3", "fixed")(T), pad=30)


def s_nothers(img, t, T, D):
    img.paste(ground("stress")); k = pop(T, at("o4", "take"), 1.6)
    hd(img, "THE SHARES SHE LENDS", t)
    def dx(i):
        if i < 3: return (0, 1.0)
        kk = clamp(k * 1.5 - (i - 3) * .06); return (ease(kk) * 700, 1 - ease(kk))
    with Pen((300, 220, 1260, 720)).on(img) as p:
        for i in range(10): bx = 760 - 475 + (i % 5) * 194; by = 250 + (i // 5) * 240; p.rbox((bx + 3, by + 3, bx + 173, by + 221), 8, None, 3, (96, 70, 70))
    cert_row(img, 760, 250, 10, lit=3, w=170, gap=24, cols=5, dx=dx)
    plate(img, 1560, 300, [SM("HERS", CREAM, 8, 34), IT("a few", 30)], pop(t, .1, .3)); plate(img, 1560, 500, [SM("NOT HERS", REDC, 8, 34), IT("borrowed from their owners", 30)], P("o4", "not")(T))
    arrow(img, (1300, 660), (1800, 660), REDC, k * 1.4); plate(img, 960, 860, [SM("THE OWNERS CAN TAKE THEM BACK, ANY DAY", REDC, 5, 34)], P("o4", "take")(T))


def s_worth(img, t, T, D):
    img.paste(office(blur=12, dim=.55)); soft(img, NORA, 780, 1150, h=1000, T=T, expr="worried", face=1, light=1)
    slam(img, "?", T - at("o5", "worth"), size=460, y=480, color=AMB, x=1450)
    plate(img, 1450, 850, [SM("WHAT IS A PROMISE WORTH", CREAM, 6, 32)], pop(t, .15, .4))


@static
def title_base():
    im = backdrop("#12222c", "#05080a", glow_at=(960, 760), glow_c="#3a6a7a", glow_r=820, glow_k=.7).copy()
    return im


def s_title(img, t, T, D):
    img.paste(title_base()); k = ease(t / .5)
    box = (360, 560, 1560, 930); x0, y0, x1, y1 = box; kk = clamp(t / 4.2); h = hero()
    Xf = lambda f: x0 + (x1 - x0) * f
    Yf = lambda v: y1 - (y1 - y0) * v / 11000
    with Pen((x0 - 20, y0 - 20, x1 + 20, y1 + 20)).on(img) as p:
        x = x0
        while x < x1: p.line([(x, Yf(5000)), (min(x + 26, x1), Yf(5000))], mix(REDC, (20, 20, 24), .25), 5); x += 42
        m = max(2, int(kk * 91)); pts = [(Xf(i / 91), Yf(h[i])) for i in range(m + 1)]; p.line(pts, OUT, 11); p.line(pts, SILVER, 6)
        e = pts[-1]; p.ell((e[0] - 12, e[1] - 12, e[0] + 12, e[1] + 12), SILVER, 4)
    big(img, 960, 200, "OPTIONS AS SILVER BULLETS", 104, CREAM, k)
    plate(img, 960, 330, [IT("what is a promise worth? the option hidden inside a loan of shares", 50, CREAM)], pop(t, .6, .6), bg=None)
    plate(img, 960, 1000, [SM("THE LOAN  ·  THE PROMISE  ·  THE OPTION INSIDE  ·  THE LIMITS", AMB, 6, 26)], pop(t, 1.6, .6), bg=None)


@static
def credit_table():
    im = tabletop(kind="cloth", wood="#22343a").copy()
    place(im, paper("THE PAPER THIS FILM FOLLOWS", [("Ravi Kashyap", 60, "old"), ("“Options as Silver Bullets: Valuation of Term Loans, Inventory Management, Emissions Trading and Insurance Risk Mitigation using Option Theory”", 40, "serif-bold"),
                                                       ("Annals of Operations Research, 2022 (edited version)", 36, "serif-italic")], 1240, foot="Nora and her client are invented. The charts are illustrations."), 960, 520, -2)
    return im


def s_credit(img, t, T, D):
    img.paste(credit_table())


# ------------------------------------------------------------------ I. The business of lending shares
def s_bet(img, t, T, D):
    img.paste(ground("cold")); hd(img, "A BET THAT A PRICE WILL FALL", t)
    v = walk(31, 92, 8800, .55, -1.9); k = clamp(t / (D - .8))
    X, Y = chart(img, (760, 290, 1700, 850), [(v, BLUE, k, 7)], ymax=11000)
    text(img, 760, 250, "THE SHARE'S PRICE", 26, "sans-bold", GREY, "lm", 4); text(img, 1230, 890, ILLU, 26, "serif-italic", GREY, "mm")
    chibi(img, FELIX, 400, 930, h=520, T=T, face=1, arms="point", expr="smile")


STEPS = (("borrow", "BORROW", "a share"), ("sell", "SELL", "it today"), ("buy", "BUY IT BACK", "later, for less"), ("return", "RETURN", "the share"))


def s_short(img, t, T, D):
    img.paste(ground("cold")); hd(img, "HOW THE BET IS MADE", t, sub="short selling, in four steps")
    for i, (w, a, b) in enumerate(STEPS):
        x = 300 + i * 440; k = P("a3", w)(T)
        plate(img, x, 560, [("%d" % (i + 1), 70, "old", AMB), SM(a, CREAM, 6, 34), IT(b, 30)], 1, pad=28)
        if k < 1: plate(img, x, 560, [("%d" % (i + 1), 70, "old", (60, 56, 50)), SM(a, (70, 68, 64), 6, 34), IT(b, 30, (60, 58, 54))], 1 - k, pad=28, rise=0)
        if k > .05:
            if i in (0, 3): put(img, cert(150), x, 330 - 8 * (1 - ease(k)), "mm", alpha=clamp(k))
            elif i == 1: coin_at(img, x - 40, 330, 58, k); coin_at(img, x + 50, 330, 58, k)
            else: coin_at(img, x, 330, 40, k)
        if i < 3: arrow(img, (x + 185, 560), (x + 270, 560), GREY, P("a3", STEPS[i + 1][0])(T), w=5, head=16)
    plate(img, 960, 860, [IT("sold high, bought back low: the difference is the gain. If the price rises instead, it is a loss.", 32, CREAM)], pop(T, E("a3") - .6, .5), bg=None)


ST = ((330, "OWNERS", "pension funds and others", OWNER), (960, "NORA'S DESK", "the go-between", NORA), (1590, "BORROWERS", "who bet on a fall", FELIX))


def flow(img, t, T, show=(1, 1, 1), lanes=(0, 0), hi=None):
    """The business: owners, the desk in the middle, borrowers; shares travel right along the top, fees travel left along the foot."""
    img.paste(ground("ink"))
    for i, (x, name, sub, spec) in enumerate(ST):
        k = show[i]
        if k <= .01: continue
        dimmed = hi is not None and hi != i
        fade_in(img, clamp(k) * (.45 if dimmed else 1), lambda L, x=x, spec=spec, i=i: chibi(L, spec, x, 700, h=440, T=T, face=(1, 0, -1)[i], expr="smile" if not dimmed else "neutral", arms="hold" if i == 1 else "down"))
        plate(img, x, 800, [SM(name, AMB if i == 1 else CREAM, 6, 34), IT(sub, 28)], k * (.5 if dimmed else 1))
    for j, (xa, xb) in enumerate(((520, 780), (1140, 1400))):
        if lanes[0] > j:
            arrow(img, (xa, 470), (xb, 470), CREAM, 1, w=5, head=16); f = (T * .45 + j * .3) % 1; put(img, cert(70), xa + (xb - xa) * f, 400, "mm", alpha=math.sin(f * math.pi) ** .5)
            text(img, (xa + xb) / 2, 510, "SHARES", 24, "sans-bold", CREAM, "mm", 6)
        if lanes[1] > j:
            arrow(img, (xb, 620), (xa, 620), AMB, 1, w=5, head=16); f = (T * .45 + j * .3) % 1; coin_at(img, xb + (xa - xb) * f, 668, 24, math.sin(f * math.pi) ** .5)
            text(img, (xa + xb) / 2, 585, "FEES", 24, "sans-bold", AMB, "mm", 6)


def s_between(img, t, T, D):
    k = P("a4", "nora's")(T); flow(img, t, T, show=(.6, max(k, .0), .6), hi=1 if k > .5 else None)
    hd(img, "SOMEONE HAS TO FIND THE SHARES", t, y=150)
    if k < .98: text(img, 960, 520, "?", 260, "old", GREY, "mm", alpha=(1 - k) * pop(t, .0, .3))


def s_owners(img, t, T, D):
    flow(img, t, T, lanes=(1 if T > at("a5", "lending") else 0, 1 if T > at("a5", "earn") else 0), hi=0)
    plate(img, 330, 180, [SM("THEY LEND THEIR SHARES", CREAM, 5, 28), IT("to earn a little extra", 28)], P("a5", "lending")(T))


def s_borrowers(img, t, T, D):
    flow(img, t, T, lanes=(2, 2 if T > at("a6", "pay") else 1), hi=2)
    plate(img, 1590, 180, [SM("THEY PAY A DAILY FEE", AMB, 5, 28)], P("a6", "pay")(T))


def wall(img, t, T, D):
    """A dim wall of certificates behind the big number, there from the first frame."""
    cert_row(img, 960, 90, 40, lit=0, w=130, gap=40, cols=10); darken(img, .2); plate(img, 960, 150, [SM("THE WHOLE BUSINESS", CREAM, 8, 30)], pop(t, .0, .3), bg=None)


def recap(img, t, T, D):
    for i, (a, b) in enumerate((("10,000", "IN REACH"), ("5,000", "PROMISED"), ("1 YEAR", "THE TERM"), ("1,000", "IF SHORT"))):
        plate(img, 420 + i * 360, 170, [(a, 50, "old", SILVER), SM(b, GREY, 5, 22)], pop(t, .0, .3), pad=18)
    t0 = at("e3", "two")
    if T < t0: plate(img, 960, 520, [IT("for that promise, the paper's formula gives…", 52, CREAM)], pop(t, .1, .4) * clamp((t0 - T) / .25), bg=None)


def numshot(kind, i, w, num, unit, src, color=AMB, head=None, extra=None, nth=0, **kw):
    def s_num(img, t, T, D):
        img.paste(ground(kind))
        if extra: extra(img, t, T, D)
        stat(img, T, at(i, w, nth), num, unit, src, color, head=head, **kw)
    return s_num


# ------------------------------------------------------------------ II. A promise is different
FEEV = tuple(5400 + 1500 * math.sin(i * .55) * math.sin(i * .13 + 1) + (rnd("fee", i) - .5) * 2600 for i in range(60))


def s_loose(img, t, T, D):
    img.paste(ground("stress")); hd(img, "AN ORDINARY LOAN", t)
    v = FEEV; k = clamp((T - at("b2", "fee")) / 2.2 + .25)
    X, Y = chart(img, (220, 330, 900, 760), [(v, AMB, k, 7)], ymax=9000, ymin=2000)
    text(img, 220, 290, "THE FEE", 28, "sans-bold", GREY, "lm", 5); plate(img, 560, 860, [SM("CAN CHANGE EVERY DAY", AMB, 5, 32)], P("b2", "fee")(T)); text(img, 560, 800, ILLU, 24, "serif-italic", GREY, "mm")
    kc = pop(T, at("b2", "called"), .9); put(img, cert(300), 1380 - 0 * kc, 520, "mm"); stamp(img, 1380, 520, "CALLED BACK", T, at("b2", "called") + .2, 58)
    plate(img, 1380, 860, [SM("THE SHARES: AT ANY TIME", REDC, 5, 32)], P("b2", "called")(T))


def calendar(img, x, y, months, lit, k=1.0, cw=150, color=AMB, broken=None, names=None):
    """A row of month sheets; the first `lit` fill as k goes to 1; `broken` (a fraction of the row) is where a plan snaps."""
    with Pen((x - 20, y - 20, x + months * (cw + 16) + 20, y + cw * 1.2 + 20)).on(img) as p:
        for m in range(months):
            bx = x + m * (cw + 16); on = clamp(k * lit - m) if m < lit else 0
            p.rbox((bx, y, bx + cw, y + cw * 1.15), 10, mix((40, 44, 54), color, on * .85), 4); p.rect((bx, y, bx + cw, y + cw * .26), mix((70, 74, 86), shade(color, .7), on), 4)
            for r in range(3):
                for c in range(5): p.ell((bx + 20 + c * (cw - 40) / 4 - 6, y + cw * .46 + r * cw * .22 - 6, bx + 20 + c * (cw - 40) / 4 + 6, y + cw * .46 + r * cw * .22 + 6), (20, 20, 26), 0)
    for m in range(months): text(img, x + m * (cw + 16) + cw / 2, y + cw * .13, (names[m] if names else "MONTH %d" % (m + 1)), 20, "sans-bold", CREAM, "mm", 2)


def s_recall(img, t, T, D):
    img.paste(ground("stress")); soft(img, FELIX, 420, 1090, h=800, T=T, expr="worried", face=1)
    plate(img, 1290, 190, [SM("A PLAN BUILT FOR MONTHS", CREAM, 6, 32)], pop(t, .05, .3)); calendar(img, 890, 290, 5, 5, clamp(t / 1.2), cw=140)
    kw = pop(T, at("b3", "wreck"), .4); x0 = 890; xb = x0 + 1.4 * 156
    with Pen((x0 - 10, 520, x0 + 5 * 156 + 10, 640)).on(img) as p:
        p.line([(x0, 570), (xb, 570)], OUT, 14); p.line([(x0, 570), (xb, 570)], GREEN, 8)
        if kw < .5: p.line([(xb, 570), (x0 + 5 * 156 - 16, 570)], OUT, 14); p.line([(xb, 570), (x0 + 5 * 156 - 16, 570)], GREEN, 8)
        else:
            for i in range(8): xa = xb + 30 + i * 66; p.line([(xa, 570 + 22 * kw + i * 3), (xa + 34, 570 + 22 * kw + i * 3 + 8)], mix(GREEN, (40, 40, 44), .6), 6)
    stamp(img, 890 + 1.4 * 156 + 40, 440, "RECALL", T, at("b3", "recall"), 76)
    plate(img, 1290, 760, [SM("THE SHARES GO BACK. THE PLAN BREAKS.", REDC, 5, 30)], kw)


def contract(w=640, h=840):
    return letter(["Shares: a fixed number", "Term: a fixed time", "Fee: fixed today"], title="TERM LOAN", signature="Nora", w=w, h=h, seal=True, hand=False, small=6)


@static
def contract_table(blur=0, dim=1.0):
    im = tabletop(kind="felt", wood="#2a4038").copy(); place(im, contract(), 640, 560, -5); return da2._finish(im, blur, dim)


def s_firmer(img, t, T, D):
    img.paste(contract_table()); plate(img, 1370, 380, [SM("SOMETHING FIRMER", CREAM, 8, 34)], pop(t, .1, .35)); plate(img, 1370, 560, [("A TERM LOAN", 96, "old", AMB)], P("b4", "term")(T), pad=34)


def s_promise(img, t, T, D):
    img.paste(contract_table()); plate(img, 1370, 200, [SM("A TERM LOAN IS A PROMISE", AMB, 6, 34)], pop(t, .05, .3))
    for i, (w, nth, s) in enumerate((("many", 0, "THIS MANY SHARES"), ("long", 0, "FOR THIS LONG"), ("fee", 0, "AT THIS FEE"))):
        plate(img, 1370, 400 + i * 180, [SM(s, CREAM, 8, 44)], P("b5", w, nth)(T), pad=34)


def s_months(img, t, T, D):
    img.paste(ground("gold")); hd(img, "HOW LONG A TERM LOAN CAN RUN", t)
    calendar(img, 960 - 3 * 206 + 8, 300, 6, 6, (pop(T, at("b6", "three"), .5) * 3 + pop(T, at("b6", "six"), .7) * 3) / 6, cw=190)
    stat(img, T, at("b6", "three"), "3 to 6", ["MONTHS"], "the paper, section 3.1 · “can be arranged for three to six months”", AMB, y=700, size=170, unit_size=40)


def s_must(img, t, T, D):
    img.paste(ground("ink")); hd(img, "THE SAME CONTRACT, TWO SIDES", t)
    chibi(img, FELIX, 170, 900, h=400, T=T, face=1, expr="smile"); chibi(img, NORA, 1750, 900, h=400, T=T, face=-1, expr="worried", arms="hold")
    kf = P("b7", "fewer")(T); km = P("b7", "must")(T)
    cert_row(img, 640, 330, 10, lit=10 - int(4 * ease(kf)), w=84, gap=12, cols=5); cert_row(img, 1280, 330, 10, lit=10, w=84, gap=12, cols=5)
    plate(img, 640, 700, [SM("THE BORROWER", GREY, 6, 26), SM("MAY TAKE FEWER", CREAM, 5, 34)], kf); plate(img, 1280, 700, [SM("NORA", GREY, 6, 26), SM("MUST HAVE THEM ALL", AMB, 5, 34)], km)
    source(img, "the paper, section 3.1", pop(t, .6, .5))


def s_pay(img, t, T, D):
    img.paste(office(blur=10, dim=.6)); soft(img, NORA, 640, 1090, h=860, T=T, expr="worried", face=1)
    k = P("b8", "pay")(T); plate(img, 1370, 330, [SM("IF SHE CANNOT DELIVER", CREAM, 6, 34)], pop(t, .1, .35))
    for i in range(4): coin_at(img, 1220 + i * 100 + ease(k) * 60, 560 + ease(k) * (40 + i * 6), 44, clamp(k * 2 - i * .2))
    plate(img, 1370, 760, [SM("THE CONTRACT MAKES HER PAY", REDC, 6, 36)], k)


def s_supply(img, t, T, D):
    img.paste(ground("stress")); hd(img, "THE SUPPLY SHE CAN REACH", t, sub="the paper calls it her availability")
    h = hero(); k = clamp(t / (D - .6)) * .6; X, Y = chart(img, CB, [(h, SILVER, k, 8)]); axis(img, X, Y, 1, lk=0)
    plate(img, 1230, 380, [SM("RISES AND FALLS EVERY DAY", CREAM, 6, 32)], P("b9", "rises")(T)); text(img, 960, 960, ILLU, 28, "serif-italic", GREY, "mm")


def s_charge(img, t, T, D):
    img.paste(office(blur=10, dim=.6)); soft(img, NORA, 700, 1090, h=880, T=T, expr="neutral", face=1)
    tag_icon(img, 1380, 170, 1.9, "?", rot=6 * math.sin(T * 1.7)); plate(img, 1380, 900, [SM("WHAT SHOULD SHE CHARGE?", CREAM, 6, 34)], pop(t, .1, .35))


def s_scale(img, t, T, D):
    img.paste(ground("ink")); kl = P("b11", "little")(T); km = P("b11", "much")(T); hd(img, "THE PRICE OF THE PROMISE", t)
    tilt = 9 * ease(kl) - 18 * ease(km) + 1.2 * math.sin(T * 1.3); a = math.radians(tilt); cx, cy, L = 960, 400, 430
    ex = (cx - math.cos(a) * L, cy + math.sin(a) * L), (cx + math.cos(a) * L, cy - math.sin(a) * L)
    with Pen((380, 240, 1540, 700)).on(img) as p:
        p.poly([(cx - 70, 660), (cx, 400), (cx + 70, 660)], "#56606e", 5); p.limb([ex[0], ex[1]], SILVER, 16, 4); p.ell((cx - 20, cy - 20, cx + 20, cy + 20), AMB, 4)
        for e in ex: p.line([e, (e[0], e[1] + 110)], SILVER, 4); p.chord((e[0] - 120, e[1] + 50, e[0] + 120, e[1] + 170), 0, 180, "#8a9aa8", 4)
    plate(img, 440, 830, [SM("TOO LITTLE", REDC, 8, 40), IT("one bad month eats the profit", 32, CREAM)], kl, pad=28); plate(img, 1480, 830, [SM("TOO MUCH", REDC, 8, 40), IT("the client walks away", 32, CREAM)], km, pad=28)
    if km > .3: figure(img, 1640 + 200 * clamp((T - at("b11", "much")) / 3), 740, 300, "walk", face=1, T=T * 1.6, rim="#f3ead8")
    text(img, 960, 1010, "the film's own framing of the gap the paper describes", 26, "serif-italic", GREY, "mm", alpha=pop(t, .5, .5))


@static
def method_board():
    im = corkboard().copy(); place(im, note("", ["HOW DO YOU PRICE", "A TERM LOAN?"], 600, color="#f4e2c0", size=46, pinned=True), 960, 250, -2); return im


def s_nomethod(img, t, T, D):
    img.paste(method_board()); k1 = P("b12", "ten")(T); k2 = P("b12", "no")(T)
    string(img, (800, 330), (560, 560), k1); pinned(img, note("ON OFFER FOR", ["at least ten to eleven years"], 640, size=46, foot="the paper, section 3.2", head_size=26), 500, 680, -4, k1)
    string(img, (1120, 330), (1380, 560), k2); pinned(img, note("A PRICING METHOD?", ["“no rigorous work”, to the paper's awareness"], 660, size=44, foot="the paper, section 3.2", head_size=26), 1420, 690, 3, k2)


# ------------------------------------------------------------------ III. The option inside
def s_optword(img, t, T, D):
    img.paste(ground("dawn")); t = T - S("c1") + .3; big(img, 960, 170, "THE PAPER'S IDEA", 84, CREAM, pop(t, .0, .3))
    plate(img, 960, 280, [IT("starts with something that looks unrelated", 44, GREY)], pop(t, .1, .4), bg=None)
    k = P("c1", "option")(T); big(img, 960, 520, "AN OPTION", 200, AMB, k, scale=1.3 - .3 * ease(k))
    for i, (w, s) in enumerate((("small", "A SMALL PAYMENT"), ("right", "FOR A RIGHT"), ("no", "NO DUTY TO USE IT"))):
        plate(img, 400 + i * 560, 800, [SM(s, CREAM, 6, 36)], P("c2", w)(T), pad=30)


def booth(img, T, buyer_expr="smile", fee=0.0, tk=1.0, hold=True):
    img.paste(street(seed=7, lit=.55, lamps=(300, 1620), skyline=True, blur=5, dim=.75))
    with Pen((1010, 330, 1630, 940)).on(img) as p:
        p.rect((1040, 420, 1600, 930), "#5a2a2a", 5); p.rect((1090, 500, 1550, 760), "#f2d08a", 5); p.poly([(1010, 420), (1630, 420), (1580, 340), (1060, 340)], "#a8322e", 5)
        p.text(1320, 382, "TICKETS", 44, "sans-bold", "#f3ead8", "mm", 12); p.rect((1040, 760, 1600, 800), "#7a4a3a", 5)
    cell = img.crop((1090, 500, 1550, 760)); soft(cell, SELLER, 230, 300, h=280, T=T, expr="smile", face=-1, bob=False); img.paste(cell, (1090, 500))
    chibi(img, FELIX, 780, 940, h=430, T=T, face=1, expr=buyer_expr, arms="reach" if hold else "down")
    if fee > 0: coin_at(img, lerp(880, 1180, ease(fee)), 720 - 60 * math.sin(clamp(fee) * math.pi), 30, 1 if fee < 1 else 0)
    if tk > 0: place(img, ticket(), 340, 260, -6, scale=.9, alpha=clamp(tk))


def s_ticket(img, t, T, D):
    booth(img, T, fee=clamp((T - at("c3", "fee")) / 1.1), tk=pop(t, .05, .3))
    plate(img, 340, 440, [SM("A SMALL FEE HOLDS IT", AMB, 5, 30)], P("c3", "fee")(T))


def s_choice(img, t, T, D):
    img.paste(ground("dawn")); place(img, ticket(), 960, 300, -3, scale=.95); kb = P("c4", "buy")(T); kw = P("c4", "walk")(T)
    arrow(img, (800, 450), (520, 640), GREEN, kb * 1.3); arrow(img, (1120, 450), (1400, 640), GREY, kw * 1.3)
    plate(img, 460, 760, [SM("YOU MAY BUY IT", GREEN, 6, 40)], kb, pad=30); plate(img, 1460, 760, [SM("OR WALK AWAY", CREAM, 6, 40)], kw, pad=30)
    plate(img, 960, 940, [IT("a right, not a duty", 40, CREAM)], pop(T, E("c4") - .2, .5), bg=None)


def s_seller(img, t, T, D):
    img.paste(ground("dawn")); soft(img, SELLER, 520, 1090, h=820, T=T, expr="smile", face=1); hd(img, "WHOEVER SOLD YOU THAT RIGHT", t, GREY, y=140, size=30)
    kk = P("c5", "keeps")(T); kc = P("c5", "carries")(T); coin_at(img, 1320, 330, 70, kk)
    plate(img, 1320, 480, [SM("KEEPS THE FEE", AMB, 8, 42)], kk, pad=30); plate(img, 1320, 760, [SM("CARRIES THE RISK", REDC, 8, 42)], kc, pad=30)


def s_insure(img, t, T, D):
    img.paste(ground("calm")); umbrella_icon(img, 360, 700, 1.25); plate(img, 360, 800, [SM("LIKE INSURANCE", TEAL, 8, 36)], P("c6", "insurance")(T))
    v = walk(find("late", start=8000, vol=.8), 92, 8000, .8); ft = first_touch(v, 5000) / 91; t0 = at("c6", "pays"); t1 = Wd("c6", "below") + .5
    k = clamp((T - (S("c6") - .3)) / max(.1, t1 - S("c6") + .3)) * (ft + .02) if T < t1 else ft + .02 + clamp((T - t1) / 2.5) * (1 - ft - .02)
    X, Y = chart(img, (780, 300, 1700, 820), [(v, SILVER, k, 7)], level=5000, ymax=11000)
    text(img, 800, Y(5000) + 34, "A SET LINE", 26, "sans-bold", REDC, "lm", 4)
    if k >= ft: burst(img, X(ft), Y(5000), clamp((T - t1) / .7)); coin_at(img, X(ft), Y(5000) + 80, 44, pop(T, t1, .3)); plate(img, X(ft), Y(5000) + 180, [SM("IT PAYS OUT", AMB, 6, 32)], pop(T, t1, .4))
    text(img, 1240, 870, ILLU, 26, "serif-italic", GREY, "mm"); hd(img, "ONE COMMON KIND OF OPTION", t)


def s_again(img, t, T, D):
    img.paste(contract_table(blur=6, dim=.7)); soft(img, NORA, 620, 1090, h=840, T=T, expr="neutral", face=1)
    plate(img, 1380, 300, [SM("NORA'S PROMISE, AGAIN", CREAM, 6, 32)], pop(t, .1, .35)); k = pop(T, S("c9") - .1, .45)
    coin_at(img, 1380, 520, 76, k); plate(img, 1380, 700, [SM("AN EXTRA FEE, TODAY", AMB, 6, 38)], k, pad=28)


def hero_k(T, t0, t_touch, t_end):
    """How far the hero line is drawn: up to just before the touch by t_touch - 1, on the touch at t_touch, to its end by t_end."""
    ft = first_touch(hero(), 5000) / 91
    if T < t_touch - 1:
        a = min(3.2, (t_touch - 1 - t0) * .5); f = (ft - .07) * .6                    # quick at first, so the frame is not empty, then a crawl
        return clamp((T - t0) / a) * f if T < t0 + a else f + clamp((T - t0 - a) / max(.1, t_touch - 1 - t0 - a)) * (ft - .07 - f)
    if T < t_touch: return ft - .07 + (T - t_touch + 1) * .07
    return ft + clamp((T - t_touch) / max(.1, t_end - t_touch)) * (1 - ft)


def s_payout(img, t, T, D):
    img.paste(ground("stress")); hd(img, "WHEN DOES SHE PAY OUT?", t); tt = Wd("c10", "below")
    k = hero_k(T, S("c10") - .3, tt, E("c10") + 1.0); X, Y = chart(img, CB, [(hero(), SILVER, k, 8)], level=5000); axis(img, X, Y)
    ft = first_touch(hero(), 5000) / 91
    if T >= tt: burst(img, X(ft), Y(5000), clamp((T - tt) / .7)); plate(img, X(ft) - 40, Y(5000) + 150, [SM("SUPPLY BELOW THE PROMISE", REDC, 5, 30), SM("SHE PAYS", AMB, 8, 44)], pop(T, tt, .4), pad=24)
    text(img, 960, 960, ILLU, 28, "serif-italic", GREY, "mm")


def s_hidden(img, t, T, D):
    img.paste(contract_table()); k = P("c11", "hidden")(T)
    if k > .02: glow(img, 640, 600, 520, "#ffd98a", .55 * k); place(img, ticket("OPTION", "PAYS BELOW 5,000 SHARES", 560, 250, "#f0d890"), 640, 600, -5, scale=.6 + .4 * ease(k), alpha=clamp(k))
    plate(img, 1380, 250, [SM("HIDDEN INSIDE THE LOAN", CREAM, 6, 34)], k); plate(img, 1380, 440, [("AN OPTION", 100, "old", AMB)], P("c11", "option")(T) if T < at("c11", "hidden") else 1, pad=30)
    plate(img, 1380, 660, [SM("NORA IS THE ONE SELLING IT", CREAM, 6, 32)], P("c11", "selling")(T))
    plate(img, 1380, 860, [IT("the paper's name for the simplest version:", 26), IT("an “American down-and-in binary put option”", 28, CREAM), IT("section 4.2", 24)], pop(T, E("c11") - .3, .5), bg=None)


ROWS = (("WHAT WANDERS", "a price", "her supply of shares"), ("THE SET LINE", "a level set in advance", "the shares she promised"), ("HOW LONG", "the option's life", "the term of the loan"))


def s_priceit(img, t, T, D):
    img.paste(ground("gold")); hd(img, "PRICE THE PROMISE LIKE THE OPTION", t, AMB)
    plate(img, 760, 250, [SM("AN OPTION", GREY, 8, 30)], pop(t, .1, .3), bg=None); plate(img, 1440, 250, [SM("NORA'S TERM LOAN", GREY, 8, 30)], pop(t, .1, .3), bg=None)
    for i, (a, b, c) in enumerate(ROWS):
        k = pop(T, S("c12") + .1 + i * 1.3, .45); y = 380 + i * 160
        plate(img, 280, y, [SM(a, AMB, 5, 30)], k, bg=None); plate(img, 760, y, [SF(b, 38)], k, pad=24); plate(img, 1440, y, [SF(c, 38)], k, pad=24); arrow(img, (1030, y), (1130, y), AMB, k, w=5, head=14)
    source(img, "the paper, section 4.2 · it cites option-pricing methods going back to Black and Scholes (1973) and Merton (1973)", pop(T, E("c12") - .2, .6), y=900)


# ------------------------------------------------------------------ IV. A line and a limit
def s_line(img, t, T, D):
    img.paste(ground("cold")); hd(img, "HER SUPPLY, DAY BY DAY", T - S("d1") + .3)
    k = hero_k(T, S("d1") - .3, Wd("d3", "touches"), E("d3") + .6); lk = pop(T, at("d2", "flat"), 1.2)
    X, Y = chart(img, CB, [(hero(), SILVER, k, 8)], level=5000, level_k=lk); axis(img, X, Y, 1, lk=lk)
    plate(img, 1180, 330, [SM("A LINE THAT WANDERS", SILVER, 6, 30)], pop(T, S("d1") + .8, .4))
    text(img, 960, 960, ILLU, 28, "serif-italic", GREY, "mm")
    return X, Y


def s_touch(img, t, T, D):
    X, Y = s_line(img, t, T, D); tt = Wd("d3", "touches"); ft = first_touch(hero(), 5000) / 91
    if T >= tt: burst(img, X(ft), Y(5000), clamp((T - tt) / .7)); flash(img, .35 * (1 - clamp((T - tt) / .25)))
    plate(img, X(ft) - 60, Y(5000) + 130, [SM("NORA IS SHORT", REDC, 6, 34)], P("d3", "short")(T)); plate(img, X(ft) - 60, Y(5000) + 215, [SM("SHE PAYS", AMB, 8, 40)], P("d3", "pays")(T))


def calm_seeds(first, n, vol=.6): return tuple([s for s in range(first, first + 400) if max(walk(s, 92, 8300.0, vol)) < 11800][:n])


FAN = calm_seeds(40, 16)


def fan(img, k, box=CB, seeds=FAN, start=8300.0, vol=.6, hit=REDC, miss=(170, 176, 186), w=4, n=92, level=5000, ymax=12000.0):
    """Many possible paths drawn together as far as k; a path that touches the level turns red and stops there."""
    ser = []; dots = []
    for s in seeds:
        v = walk(s, n, start, vol); ft = first_touch(v, level)
        if ft is None: ser.append((v, miss, k, w))
        else:
            kk = min(k, ft / (n - 1)); ser.append((v[:ft + 1], hit, kk / max(1e-6, ft / (n - 1)), w, ft / (n - 1)))
            if k >= ft / (n - 1): dots.append((ft / (n - 1), level, hit, 9))
    return chart(img, box, ser, level=level, ymax=ymax, dots=dots)


def s_average(img, t, T, D):
    img.paste(ground("cold")); hd(img, "ALL THE PATHS THE LINE MIGHT TAKE", t)
    k = clamp(t / max(1.0, Wd("d4", "paths") - S("d4") + .8)); X, Y = fan(img, k); axis(img, X, Y)
    plate(img, 520, 965, [SM("RED: SHE PAYS", REDC, 5, 28)], pop(t, 1.2, .4)); plate(img, 1180, 965, [SM("THE AVERAGE COST = THE OPTION'S VALUE", AMB, 5, 28)], P("d4", "average")(T))
    text(img, 960, 1040, ILLU + " · the paper, section 4.2", 24, "serif-italic", GREY, "mm")


def s_longer(img, t, T, D):
    img.paste(ground("cold")); hd(img, "A LONGER PROMISE COSTS MORE", t, AMB)
    v = walk(find("late", n=184, vol=.62), 184, 8300, .62); k = clamp(t / (D - .5)); X, Y = chart(img, CB, [(v, SILVER, k, 7)], level=5000)
    axis(img, X, Y, x_end="TWICE AS LONG"); xm = X(.5)
    with Pen((xm - 6, CB[1], xm + 6, CB[3])).on(img) as p: p.line([(xm, CB[1] + 10), (xm, CB[3])], GREY, 3)
    text(img, xm, CB[3] + 40, "3 MONTHS", 26, "sans-bold", GREY, "mm", 4); plate(img, X(.75), 340, [SM("MORE TIME TO FALL", CREAM, 6, 30)], P("d5", "more", 1)(T))
    ft = first_touch(v, 5000) / 183
    if k >= ft: burst(img, X(ft), Y(5000), clamp((k - ft) * 6))
    text(img, 960, 960, ILLU, 28, "serif-italic", GREY, "mm")


DIP = next(s for s in range(1, 4000) if 5800 < min(walk(s, 92, 8300, .5)) < 6600 and max(walk(s, 92, 8300, .5)) < 10500 and .45 < walk(s, 92, 8300, .5).index(min(walk(s, 92, 8300, .5))) / 91 < .8)


def s_cushion(img, t, T, D):
    img.paste(ground("cold")); hd(img, "A THINNER CUSHION COSTS MORE", t, AMB)
    v = walk(DIP, 92, 8300, .5); lo = tuple(x * 6000 / 8300 for x in v); k = clamp(t / (D - .8))
    X, Y = chart(img, CB, [(v, (120, 126, 136), k, 5), (lo, SILVER, k, 8)], level=5000); axis(img, X, Y)
    with Pen((CB[0] - 70, Y(8300) - 10, CB[0] - 10, Y(5000) + 10)).on(img) as p:
        p.line([(CB[0] - 56, Y(8300)), (CB[0] - 56, Y(5000))], (150, 156, 166), 8); p.line([(CB[0] - 24, Y(6000)), (CB[0] - 24, Y(5000))], AMB, 10)
    text(img, CB[0] - 76, Y(7300), "THICK", 24, "sans-bold", (150, 156, 166), "rm", 3); text(img, CB[0] - 76, Y(5500), "THIN", 24, "sans-bold", AMB, "rm", 3)
    plate(img, 800, 740, [SM("STARTS CLOSER TO THE EDGE", CREAM, 6, 30)], P("d6", "closer")(T))
    ft = first_touch(lo, 5000)
    if ft is not None and k >= ft / 91: burst(img, X(ft / 91), Y(5000), clamp((k - ft / 91) * 6))
    text(img, 960, 960, ILLU, 28, "serif-italic", GREY, "mm")


def s_jumpy(img, t, T, D):
    img.paste(ground("cold")); hd(img, "A JUMPIER SUPPLY COSTS MORE", t, AMB)
    calm = walk(find("no", vol=.22), 92, 8300, .22); wild = walk(find("mid", vol=1.5), 92, 8300, 1.5); k = clamp(t / 2.6)
    X, Y = chart(img, CB, [(calm, (120, 126, 136), k, 5), (wild, SILVER, k, 8)], level=5000, ymax=12500); axis(img, X, Y, level="5,000")
    ft = first_touch(wild, 5000) / 91
    if k >= ft: burst(img, X(ft), Y(5000), clamp((k - ft) * 4))
    text(img, 960, 960, ILLU, 28, "serif-italic", GREY, "mm")


# ------------------------------------------------------------------ V. What the numbers say
@static
def sim_table():
    im = tabletop(kind="cloth", wood="#2a3440").copy(); place(im, folder("THE EXAMPLE", seal=False, color="#8a9aa8"), 520, 560, -7)
    return im


def s_invented(img, t, T, D):
    img.paste(sim_table()); pinned(img, paper("THE PAPER'S TEST", [("Invented numbers,", 60, "old"), ("run through its formula and a simulation.", 40, "serif-bold")], 820, foot="the paper, sections 6.1 and 7"), 1300, 420, 3, pop(t, .05, .3))
    stamp(img, 1320, 800, "NOT MARKET DATA", T, at("e1", "not"), 64)


def s_example(img, t, T, D):
    img.paste(ground("gold")); t = T - S("e2") + .3; hd(img, "THE PAPER'S EXAMPLE", t); x0, x1, yb, yt = 380, 720, 900, 260
    k10 = pop(t, .1, 1.2); k5 = P("e2", "five")(T); ky = P("e2", "year")(T); kp = P("e2", "one")(T)
    with Pen((x0 - 20, yt - 20, x1 + 20, yb + 20)).on(img) as p:
        p.rbox((x0, yt, x1, yb), 14, (36, 34, 30), 5)
        if k10 > .02: h = (yb - yt - 16) * ease(k10); p.rbox((x0 + 8, yb - 8 - h, x1 - 8, yb - 8), 8, SILVER, 3); p.rect((x0 + (x1 - x0) * .72, yb - 8 - h + 3, x1 - 11, yb - 11), shade(SILVER, .78), 0)
        if k5 > .02:
            x = x0 - 14; ym = (yb + yt) / 2
            while x < x0 - 14 + (x1 - x0 + 28) * ease(k5): p.line([(x, ym), (x + 22, ym)], REDC, 7); x += 36
    plate(img, 1000, 330, [BG("10,000", SILVER, 96), SM("SHARES IN REACH", CREAM, 6, 28)], P("e2", "ten")(T), pad=22); plate(img, 1000, 590, [BG("5,000", REDC, 96), SM("PROMISED", CREAM, 6, 28)], k5, pad=22)
    plate(img, 1480, 330, [BG("1", AMB, 96), SM("YEAR", CREAM, 6, 28)], ky, pad=22); plate(img, 1480, 590, [BG("1,000", AMB, 96), SM("TO PAY IF SHORT", CREAM, 6, 28)], kp, pad=22)
    source(img, "the paper, section 7.1 · its baseline · “currency units” · its other settings are in research.md", pop(t, .6, .5), y=1000)


def barshot(i, head, items, words, src, colors, vmax, sub=None, i2=None):
    def s_bars(img, t, T, D):
        img.paste(ground("gold")); t = T - S(i) + .3; hd(img, head, t, sub=sub)
        ks = [1 if w is None else pop(T, at(w[0], w[1], w[2]), .7) for w in words]
        bars(img, items, ks, box=(560, 330, 1360, 820), vmax=vmax, fmt="{:.0f}", colors=colors, label_size=30, value_size=56, gap=.5 if len(items) > 2 else .8)
        source(img, src, pop(t, .6, .5), y=1000)
    return s_bars


def s_monte(img, t, T, D):
    img.paste(ground("cold")); hd(img, "MORE REALISTIC CONTRACTS", t)
    k = clamp(t / max(1.0, Wd("e8", "averages") - S("e8"))); X, Y = fan(img, k, seeds=calm_seeds(100, 40), w=3)
    plate(img, 480, 965, [SM("NO NEAT FORMULA", REDC, 6, 30)], P("e8", "no")(T)); plate(img, 1220, 965, [SM("THOUSANDS OF POSSIBLE FUTURES, AVERAGED", AMB, 5, 28)], P("e8", "thousands")(T))
    text(img, 960, 1040, ILLU + " · Monte-Carlo simulation, the paper's section 7.2", 24, "serif-italic", GREY, "mm")


HIST = walk(77, 261, 8300, .5, .02)


def s_history(img, t, T, D):
    img.paste(ground("calm")); hd(img, "A RULE OF THUMB: REPLAY THE PAST", t, y=90)
    kc = P("e10", "cut")(T); kr = pop(T, at("e10", "replay"), 1.6); top = (200, 190, 1720, 470)
    X, Y = chart(img, top, [(HIST, SILVER, 1, 5)], ymax=max(HIST) * 1.1, ymin=min(HIST) * .8)
    text(img, top[0], top[1] - 30, "TEN YEARS OF HISTORY", 26, "sans-bold", GREY, "lm", 4)
    if kc > .02:
        with Pen((top[0], top[1], top[2], top[3] + 4)).on(img) as p:
            for j in range(1, 10):
                if kc * 10 < j: continue
                x = X(j / 10); yy = top[1]
                while yy < top[3]: p.line([(x, yy), (x, min(yy + 14, top[3]))], AMB, 4); yy += 26
    if kr > .02:
        low = (500, 580, 1420, 900); ser = []
        for j in range(10):
            seg = HIST[j * 26:j * 26 + 27]; seg = tuple(v * 8300 / seg[0] for v in seg); ser.append((seg, mix(SILVER, AMB, j / 9 * .7), clamp(kr * 1.6 - j * .06), 4))
        chart(img, low, ser, ymax=11500, ymin=5200); text(img, low[0], low[1] - 30, "TEN POSSIBLE FUTURES", 26, "sans-bold", AMB, "lm", 4)
    source(img, "a “heuristic” · the paper, section 6 · this picture is an illustration", pop(t, .6, .5), y=1000)


# ------------------------------------------------------------------ VI. The same picture, elsewhere
def s_silver(img, t, T, D):
    img.paste(ground("ink")); k = pop(t, .05, .4); big(img, 960, 330, "SILVER BULLETS?", 170, SILVER, k, scale=1.2 - .2 * ease(k))
    plate(img, 960, 600, [IT("“silver bullets for combating uncertainty”", 52, CREAM), IT("the paper, section 2", 28)], pop(T, S("f2") - .1, .5), bg=None)
    plate(img, 960, 850, [SM("THE SAME PICTURE FITS ELSEWHERE", AMB, 6, 34)], P("f2", "same")(T))


GEN = walk(find("mid", vol=.9), 92, 8300, .9)


def s_same(img, t, T, D):
    img.paste(ground("ink")); hd(img, "THE SAME PICTURE", t); ft = first_touch(GEN, 5000) / 91; tp = at("f2", "payment")
    k = clamp((T - (at("f2", "wandering") - .3)) / max(.5, tp - at("f2", "wandering") + .3)) * ft if T < tp else ft + clamp((T - tp) / 3) * (1 - ft)
    lk = pop(T, at("f2", "fixed"), .7); X, Y = chart(img, CB, [(GEN, SILVER, max(k, .03), 8)], level=5000, level_k=lk)
    plate(img, 1250, 330, [SM("A WANDERING LINE", SILVER, 6, 32)], pop(t, .1, .35)); plate(img, 1400, Y(5000) - 70, [SM("A FIXED LINE", REDC, 6, 32)], lk)
    if T >= tp: burst(img, X(ft), Y(5000), clamp((T - tp) / .7)); coin_at(img, X(ft), Y(5000) + 70, 40, pop(T, tp, .3)); plate(img, X(ft), Y(5000) + 160, [SM("A PAYMENT WHEN THEY CROSS", AMB, 6, 32)], pop(T, tp, .4))


SHOPV = tuple(5000 + 2600 * math.sin(i / 91 * 9.5 + .4) * (.55 + .45 * math.sin(i / 91 * 3.1)) + (rnd("shop", i) - .5) * 700 for i in range(92))


def s_shop(img, t, T, D):
    img.paste(ground("dawn")); shelf_icon(img, 330, 760, 1.25, .6); plate(img, 330, 860, [SM("A SHOP", CREAM, 8, 34)], pop(t, .05, .3))
    k = clamp(t / (D - .6)); X, Y = chart(img, (760, 280, 1650, 820), [(SHOPV, SILVER, max(k, .03), 7)], level=5000, level_k=pop(T, at("f3", "stock"), .7), ymax=12500, ymin=-2500)
    text(img, 760, 240, "DEMAND WANDERS", 28, "sans-bold", SILVER, "lm", 4); ks = P("f3", "stock")(T)
    text(img, 1680, Y(5000) - 16, "STOCK ON", 24, "sans-bold", REDC, "lm", 2, alpha=ks); text(img, 1680, Y(5000) + 16, "THE SHELF", 24, "sans-bold", REDC, "lm", 2, alpha=ks)
    plate(img, 1240, 340, [SM("TOO LITTLE STOCK", AMB, 5, 28), IT("sales are lost", 26)], P("f3", "little")(T), pad=16); plate(img, 1240, 760, [SM("TOO MUCH STOCK", AMB, 5, 28), IT("goods are left over", 26)], P("f3", "much")(T), pad=16)
    source(img, "the paper, section 5.1, inventory management · " + ILLU, pop(t, .6, .5), y=1000)


FACV = tuple(3200 + 3600 * (i / 91) ** 1.2 + 500 * math.sin(i / 91 * 14) + (rnd("fac", i) - .5) * 500 for i in range(92))


def s_factory(img, t, T, D):
    img.paste(ground("stress")); k = clamp(t / (D - .8)); factory_icon(img, 330, 760, 1.2, T, .5 + k); plate(img, 330, 860, [SM("A FACTORY", CREAM, 8, 34)], pop(t, .05, .3))
    X, Y = chart(img, (760, 280, 1720, 820), [(FACV, SILVER, max(k, .03), 7)], level=7000, level_k=pop(T, at("f4", "ceiling"), .7), ymax=9500, ymin=500)
    text(img, 760, 240, "DEMAND, AND WITH IT EMISSIONS", 28, "sans-bold", SILVER, "lm", 4); plate(img, 1080, Y(7000) - 50, [SM("A CEILING ON DEMAND", REDC, 5, 26)], P("f4", "ceiling")(T), pad=14)
    kw = P("f4", "warns")(T); warn_icon(img, 1560, 560, 1.0, kw); plate(img, 1560, 700, [SM("AN EMISSIONS LIMIT IS NEAR", AMB, 5, 26)], kw, pad=14)
    source(img, "the paper, section 5.2, emissions trading · " + ILLU, pop(t, .6, .5), y=1000)


INSV = tuple(3000 + 900 * math.sin(i / 91 * 11) + (rnd("ins", i) - .5) * 900 + (4200 * math.exp(-((i - 62) / 9.0) ** 2)) for i in range(92))


def s_insurer(img, t, T, D):
    img.paste(ground("calm")); umbrella_icon(img, 330, 740, 1.2); plate(img, 330, 860, [SM("AN INSURER", CREAM, 8, 34)], pop(t, .05, .3))
    ft = first_touch(INSV, 6000, up=True) / 91; tp = at("f5", "pay"); k = clamp(t / max(.5, tp - S("f5") + .3)) * ft if T < tp else ft + clamp((T - tp) / 2.5) * (1 - ft)
    X, Y = chart(img, (760, 280, 1720, 820), [(INSV, SILVER, max(k, .03), 7)], level=6000, ymax=9500, ymin=500)
    text(img, 760, 240, "CLAIMS WANDER", 28, "sans-bold", SILVER, "lm", 4); text(img, 1710, Y(6000) - 30, "A CEILING", 26, "sans-bold", REDC, "rm", 4)
    if T >= tp: burst(img, X(ft), Y(6000), clamp((T - tp) / .7)); coin_at(img, X(ft) - 370, Y(6000) - 150, 40, pop(T, tp, .3)); plate(img, X(ft) - 370, Y(6000) - 70, [SM("A CONTRACT CAN PAY", AMB, 5, 28)], pop(T, tp, .4), pad=14)
    source(img, "the paper, section 5.3, insurance risk mitigation · " + ILLU, pop(t, .6, .5), y=1000)


def s_sketch(img, t, T, D):
    img.paste(ground("ink")); hd(img, "INVENTORY  ·  EMISSIONS  ·  INSURANCE", t)
    shelf_icon(img, 400, 620, .95, .6); factory_icon(img, 960, 620, .95, T, .8); umbrella_icon(img, 1520, 610, .95)
    stamp(img, 960, 470, "SKETCHES", T, at("f6", "sketches"), 110, rot=-7)
    plate(img, 960, 800, [SM("TESTED WITH DATA: NONE OF THE THREE", REDC, 6, 34)], P("f6", "none")(T), pad=26); source(img, "the paper, section 5 · it hopes to develop them “in subsequent papers”", pop(t, .6, .5), y=950)


# ------------------------------------------------------------------ VII. What it does not solve
JUMP = walk(find("no", vol=.3, first=50), 92, 8300, .3)
JUMP2 = tuple(v if i < 55 else v * .52 for i, v in enumerate(JUMP))


def s_jump(img, t, T, D):
    img.paste(ground("stress")); hd(img, "LIMIT 1: REAL SUPPLY CAN JUMP", t, REDC); tj = at("g2", "jump")
    k1 = clamp(t / 3.2); k2 = clamp((T - (tj - 1.2)) / 1.2) * .6 + clamp((T - tj) / 1.6) * .4 if T > tj - 1.2 else 0
    X, Y = chart(img, CB, [(JUMP2, REDC, k2, 8), (JUMP, SILVER, k1, 6)], level=5000); axis(img, X, Y)
    plate(img, 700, 330, [SM("THE MODEL: A SMOOTH DRIFT", CREAM, 6, 28)], P("g2", "smoothly")(T)); plate(img, 1330, 780, [SM("REAL SUPPLY: A SUDDEN DROP", REDC, 6, 28)], pop(T, tj, .4))
    source(img, "the paper, section 8 · " + ILLU, pop(t, .6, .5), y=1000)


def s_unrelated(img, t, T, D):
    img.paste(ground("stress")); hd(img, "LIMIT 2: TREATED AS UNRELATED", t, REDC); kn = P("g3", "not")(T)
    for i, name in enumerate(("PRICES", "FEES", "SUPPLY")):
        x = 380 + i * 580; v = walk(200 + i, 60, 6000, 1.2); chart(img, (x - 200, 330, x + 200, 600), [(v, SILVER, clamp(t / 2.5 + .2), 5)], ymax=10000, ymin=2500)
        plate(img, x, 680, [SM(name, CREAM, 8, 34)], pop(t, .05, .3))
        if i < 2: string(img, (x + 150, 690), (x + 430, 690), kn, color="#d8a03a", sag=50)
    plate(img, 960, 860, [IT("more realistic, the paper says: some of them move together", 38, CREAM)], kn, bg=None)
    source(img, "the paper, section 8 · " + ILLU, pop(t, .6, .5), y=1000)


@static
def data_table():
    im = tabletop(kind="cloth", wood="#3a2a2a").copy(); place(im, folder("TEST DATA", seal=False, color="#b08a4a"), 560, 560, 6); return im


def s_simdata(img, t, T, D):
    img.paste(data_table()); stamp(img, 560, 640, "SIMULATED", T, at("g4", "simulated"), 84)
    plate(img, 1330, 200, [SM("LIMIT 3: THE DATA", REDC, 8, 34)], pop(t, .05, .3))
    pinned(img, paper("WHY?", [("Real lending data “is difficult to obtain”.", 46, "serif-bold")], 760, foot="the paper, section 2"), 1330, 560, -3, P("g4", "hard", lead=.8)(T))


@static
def verdict_board():
    im = corkboard().copy(); place(im, note("THE PAPER'S OWN WARNING", ["“extreme caution should be the rule rather than the exception”"], 760, size=40, foot="section 3.3", head_size=24), 960, 270, -2); return im


def s_verdict(img, t, T, D):
    img.paste(verdict_board())
    for x, y, r, w, s, c in ((420, 700, -4, "proposed", ["A PROPOSED WAY", "OF PRICING"], "#f4e2c0"), (960, 760, 2, "proven", ["NOT A PROVEN", "RECIPE"], "#f6ead0"), (1500, 700, 4, "financial", ["NOT FINANCIAL", "ADVICE"], "#f4d8c8")):
        pinned(img, note("", s, 480, color=c, size=46), x, y, r, P("g6", w)(T))


# ------------------------------------------------------------------ the close: back to Friday afternoon
def s_back(img, t, T, D):
    img.paste(office()); chibi(img, NORA, 900, 940, h=440, T=T, face=1, expr="neutral", arms="hips")


def s_unknown(img, t, T, D):
    img.paste(office(blur=10, dim=.55)); soft(img, NORA, 520, 1090, h=820, T=T, expr="neutral", face=1); h = hero()[:40]; box = (1000, 300, 1760, 760)
    with Pen((960, 250, 1800, 800)).on(img) as p: p.rbox((964, 254, 1796, 796), 14, (14, 12, 13), 3, (120, 108, 88))
    X, Y = chart(img, box, [(h, SILVER, 1, 7, .45)], level=5000, ymax=11000)
    with Pen(box).on(img) as p:
        for j, (dy, c) in enumerate(((-150, .5), (-40, .8), (90, .8), (200, .5))):
            kk = clamp(t / 1.5 - j * .15); e = (X(.45) + (X(1) - X(.45)) * kk, Y(h[-1]) + dy * kk); x = 0
            for i in range(8):
                if i % 2 == 0 and kk > 0: a = along((X(.45), Y(h[-1])), e, i / 8); b = along((X(.45), Y(h[-1])), e, (i + 1) / 8); p.line([a, b], mix((40, 44, 54), SILVER, c), 5)
    text(img, X(.8), 330, "?", 120, "old", AMB, "mm", alpha=pop(t, .6, .4)); plate(img, 1380, 860, [SM("WHAT WILL HER SUPPLY DO?", CREAM, 6, 30)], pop(t, .1, .35))


def s_sees(img, t, T, D):
    img.paste(contract_table()); glow(img, 640, 600, 520, "#ffd98a", .5); place(img, ticket("OPTION", "PAYS BELOW 5,000 SHARES", 560, 250, "#f0d890"), 640, 600, -5)
    plate(img, 1380, 330, [SM("NOT ONLY SHARES", CREAM, 6, 36)], P("k3", "not")(T), pad=28); plate(img, 1380, 600, [SM("A PROMISE", AMB, 8, 44), SM("WITH AN OPTION INSIDE", AMB, 6, 34)], P("k3", "promise")(T), pad=28)


def s_price(img, t, T, D):
    img.paste(office(blur=10, dim=.6)); soft(img, NORA, 700, 1090, h=880, T=T, expr="smile", face=1)
    tag_icon(img, 1380, 170, 1.9, "", rot=5 * math.sin(T * 1.7)); k = P("k4", "price")(T)
    plate(img, 1380, 560, [SM("A PRICE", OUT, 6, 40)], k, bg=None); plate(img, 1380, 900, [SM("WHAT SHE CAN SEE, SHE CAN PRICE", CREAM, 6, 32)], k)


def s_end(img, t, T, D):
    img.paste(office(blur=7, dim=.8)); soft(img, NORA, 1180, 1090, h=820, T=T, expr="smile", face=-1)
    desk_edge(img, 940); phone(img, 520, 944, 1.5, T, ring=T < S("k5") + .5, lift=ease((T - S("k5") - .6) / .7))
    te = E("k5") - S("k5") + 2.2
    if t > te: end_card(img, "Options as Silver Bullets", t - te, D, sub="A PROMISE HAS A PRICE", size=110, dim=.4)


SRC = ("Ravi Kashyap, “Options as Silver Bullets: Valuation of Term Loans, Inventory Management, Emissions Trading and Insurance Risk Mitigation using Option Theory”, "
       "Annals of Operations Research, 2022 (edited version). Every number in this film is from that paper: sections 3.1, 3.2 and 7.1.")


def s_sources(img, t, T, D):
    img.paste(backdrop("#10201f", "#040606")); k = ease(t / .6)
    text(img, 960, 130, "OPTIONS AS SILVER BULLETS", 76, "old", CREAM, alpha=k); text(img, 960, 215, "SOURCE", 26, "sans-bold", AMB, "mm", 10, alpha=k)
    for i, l in enumerate(wrap(SRC, 36, "serif", 1560)): text(img, 960, 300 + i * 54, l, 36, "serif", CREAM, alpha=ease((t - .3) / .6))
    for i, (s, c) in enumerate((("This film is not financial advice. The paper proposes a model and tests it on simulated data; it is not a proven result.", AMB),
                               ("Nora, Felix and the owner are invented; no real person is drawn. Nora's deal is invented. No company is named or shown.", GREY),
                               ("Every wandering line on screen is an illustration, not data. The explanation of short selling and of options is standard background.", GREY),
                               ("The narration is a computer voice. What was left out, and what could not be read, is in the story's research.md.", GREY))):
        text(img, 960, 640 + i * 62, s, 30, "serif-italic", c, alpha=ease((t - .6 - i * .2) / .6))


GOLDS = [AMB, "#d8a03a", "#f2c66a"]
SHOTS = [
    shot(0, s_open, cam="in", grade="neutral", tag="FRIDAY AFTERNOON"),
    shot(S("o2") - .3, s_desk, cam="right", grade="warm"),
    shot(S("o3") - .3, s_ask, cam="still", grade="neutral"),
    shot(S("o4") - .3, s_nothers, cam="still", grade="neutral"),
    shot(S("o5") - .3, s_worth, cam="in", grade="tension"),
    shot(E("o5") + 1.0, s_title, cam="still", grade="neutral", trans="black", vig=.4),
    shot(S("a1") - .3, s_credit, cam="in", grade="neutral", trans="dissolve"),

    shot(C("a2"), card("I", "The Business of Lending Shares", "gear"), cam="still", grade="card", trans="black"),
    shot(N("a2"), s_bet, cam="still", grade="neutral", trans="black"),
    shot(S("a3") - .3, s_short, cam="still", grade="neutral"),
    shot(S("a4") - .3, s_between, cam="still", grade="neutral"),
    shot(S("a5") - .3, s_owners, cam=cam(1.0, 1.05, 0, 0, -50, 0), grade="neutral"),
    shot(S("a6") - .3, s_borrowers, cam=cam(1.0, 1.05, 0, 0, 50, 0), grade="neutral"),
    shot(S("a7") - .3, numshot("gold", "a7", "two", "$2 TRILLION", ["SHARES AND BONDS OUT ON LOAN", "worldwide, “around”"], "the paper, section 3.2 (its Figure 2)", AMB, extra=wall, size=220, y=500), cam="still", grade="neutral"),

    shot(C("b2"), card("II", "A Promise Is Different", "wave"), cam="still", grade="card", trans="black"),
    shot(N("b2"), s_loose, cam="still", grade="neutral", trans="black"),
    shot(S("b3") - .3, s_recall, cam="still", grade="neutral"),
    shot(S("b4") - .3, s_firmer, cam="in", grade="neutral"),
    shot(S("b5") - .3, s_promise, cam=cam(1.03, 1.0), grade="neutral"),
    shot(S("b6") - .3, s_months, cam="still", grade="neutral"),
    shot(S("b7") - .3, s_must, cam="still", grade="neutral"),
    shot(S("b8") - .3, s_pay, cam="in", grade="storm"),
    shot(S("b9") - .3, s_supply, cam="still", grade="neutral"),
    shot(S("b10") - .3, s_charge, cam="in", grade="neutral"),
    shot(S("b11") - .3, s_scale, cam="still", grade="neutral"),
    shot(S("b12") - .3, s_nomethod, cam=cam(1.0, 1.04), grade="warm"),

    shot(C("c1"), card("III", "The Option Inside", "star"), cam="still", grade="card", trans="black"),
    shot(N("c1"), s_optword, cam="still", grade="neutral", trans="black"),
    shot(S("c2") - .3, s_optword, cam=cam(1.015, 1.0), grade="neutral"),
    shot(S("c3") - .3, s_ticket, cam="in", grade="night", tag="A TICKET BOOTH"),
    shot(S("c4") - .3, s_choice, cam="still", grade="neutral"),
    shot(S("c5") - .3, s_seller, cam="still", grade="neutral"),
    shot(S("c6") - .3, s_insure, cam="still", grade="neutral"),
    shot(S("c8") - .3, s_again, cam="in", grade="neutral", trans="dissolve"),
    shot(S("c10") - .3, s_payout, cam="still", grade="neutral"),
    shot(S("c11") - .3, s_hidden, cam=cam(1.0, 1.04), grade="neutral"),
    shot(S("c12") - .3, s_priceit, cam="still", grade="neutral"),

    shot(C("d1"), card("IV", "A Line and a Limit", "bolt"), cam="still", grade="card", trans="black"),
    shot(N("d1"), s_line, cam="still", grade="neutral", trans="black"),
    shot(S("d2") - .3, s_line, cam=cam(1.0, 1.03), grade="neutral"),
    shot(S("d3") - .3, s_touch, cam=cam(1.03, 1.06), grade="neutral"),
    shot(S("d4") - .3, s_average, cam="still", grade="neutral", trans="dissolve"),
    shot(S("d5") - .3, s_longer, cam="still", grade="neutral"),
    shot(S("d6") - .3, s_cushion, cam="still", grade="neutral"),
    shot(S("d7") - .3, s_jumpy, cam="still", grade="neutral"),

    shot(C("e1"), card("V", "What the Numbers Say", "tower"), cam="still", grade="card", trans="black"),
    shot(N("e1"), s_invented, cam="in", grade="neutral", trans="black"),
    shot(S("e2") - .3, s_example, cam="still", grade="neutral"),
    shot(at("e2", "year") - .4, s_example, cam=cam(1.015, 1.0), grade="neutral"),
    shot(S("e3") - .3, numshot("gold", "e3", "two", "226", ["THE VALUE OF THE PROMISE", "225.83 in the paper's example"], "the paper, section 7.1 · from its formula, on invented inputs · “currency units”", AMB, size=300, extra=recap, y=520), cam="still", grade="neutral"),
    shot(S("e4") - .3, barshot("e4", "START CLOSER TO THE PROMISE", [("10,000\nin reach", 225.83), ("6,000\nin reach", 694.81)], [None, ("e4", "six", 1)], "the paper, section 7.1 · 225.83 and 694.81", [GOLDS[1], REDC], 800), cam="still", grade="neutral"),
    shot(S("e5") - .3, barshot("e5", "HOW JUMPY THE SUPPLY IS", [("HALF THE\nSWINGS", 3.43), ("THE\nEXAMPLE", 225.83), ("HALF AS\nLARGE AGAIN", 508.56)], [("e5", "three", 0), None, ("e6", "five", 0)], "the paper, section 7.1 · volatility of availability 50%, 100%, 150%: 3.43, 225.83, 508.56", [TEAL, GOLDS[1], REDC], 600), cam="still", grade="neutral"),
    shot(S("e6") - .3, barshot("e5", "HOW JUMPY THE SUPPLY IS", [("HALF THE\nSWINGS", 3.43), ("THE\nEXAMPLE", 225.83), ("HALF AS\nLARGE AGAIN", 508.56)], [("e5", "three", 0), None, ("e6", "five", 0)], "the paper, section 7.1 · volatility of availability 50%, 100%, 150%: 3.43, 225.83, 508.56", [TEAL, GOLDS[1], REDC], 600), cam=cam(1.015, 1.0), grade="neutral"),
    shot(S("e8") - .3, s_monte, cam="still", grade="neutral", trans="dissolve"),
    shot(S("e10") - .3, s_history, cam="still", grade="neutral"),

    shot(C("f1"), card("VI", "The Same Picture, Elsewhere", "sun"), cam="still", grade="card", trans="black"),
    shot(N("f1"), s_silver, cam="still", grade="neutral", trans="black"),
    shot(at("f2", "wandering") - .5, s_same, cam="still", grade="neutral"),
    shot(S("f3") - .3, s_shop, cam="still", grade="neutral"),
    shot(S("f4") - .3, s_factory, cam="still", grade="neutral"),
    shot(S("f5") - .3, s_insurer, cam="still", grade="neutral"),
    shot(S("f6") - .3, s_sketch, cam="still", grade="neutral"),

    shot(C("g2"), card("VII", "What It Does Not Solve", "flame"), cam="still", grade="card", trans="black"),
    shot(N("g2"), s_jump, cam="still", grade="neutral", trans="black"),
    shot(S("g3") - .3, s_unrelated, cam="still", grade="neutral"),
    shot(S("g4") - .3, s_simdata, cam="in", grade="neutral"),
    shot(S("g6") - .3, s_verdict, cam=cam(1.0, 1.04), grade="warm"),

    shot(S("k1") - 1.3, s_back, cam="in", grade="neutral", trans="black", tag="FRIDAY AFTERNOON"),
    shot(S("k2") - .3, s_unknown, cam="still", grade="neutral"),
    shot(S("k3") - .3, s_sees, cam=cam(1.0, 1.04), grade="neutral"),
    shot(S("k4") - .3, s_price, cam="in", grade="neutral"),
    shot(S("k5") - .3, s_end, cam="in", grade="neutral"),
    shot(E("k5") + 7.6, s_sources, cam="still", grade="card", trans="black"),
]

if __name__ == "__main__":
    run_shots(SHOTS, cast=sheet)
