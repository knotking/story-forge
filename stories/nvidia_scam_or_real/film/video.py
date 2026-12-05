"""NVIDIA: Scam, or the Real Thing?  One draw function per shot; every start comes from the narration (S, E, Wd in kit.py look a line
up by its id in script.json). Every fact on screen is from the fact sheet in ../sources.md: change the two together.
Nobody speaks but the narrator; the only quoted words are the four from the Senate testimony."""
from da2 import *
import sfkit
from sfkit import DUR
from cast import *
from kit import *

RIM = "#f2b04a"
SM = lambda s, c=CREAM, tr=5: (s, 24, "sans-bold", c, tr)                  # a small tracked heading row for a plate
SF = lambda s, size=34, c=CREAM: (s, size, "serif-bold", c)                # a serif row


# ------------------------------------------------------------------ the cold open
def s_booth(img, t, T, D):
    back, front = diner(); img.paste(back)
    figure(img, 452, 900, 400, "sit", face=1, T=T + .7, rim=RIM, rim_from=1); figure(img, 548, 900, 430, "sit", face=1, T=T, rim=RIM, rim_from=1)
    figure(img, 1372, 900, 430, "sit", face=-1, T=T + 1.3, rim=RIM, rim_from=-1)
    put(img, front, 0, 0, "lt")
    for cx in (800, 1150): smoke(img, cx, 672, T, n=3, rise=80, size=13, color="#d8d0c8", outline=0, seed=cx, drift=10)
    plate(img, 960, 372, [SM("FOUNDED 1993", GREEN), SF("Jensen Huang  ·  Chris Malachowsky  ·  Curtis Priem")], pop(T, Wd("hook0", "founders")))


def s_five(img, t, T, D):
    img.paste(backdrop(glow_at=(960, 520))); put_chip(img, 960, 230, 210, T=T)
    k = ease(t / 1.5); v = 5e12 * k
    big(img, 960, 500, money(v) if k < 1 else "$5,000,000,000,000", 150, CREAM)
    plate(img, 960, 700, [("THE FIRST COMPANY WORTH $5 TRILLION", 44, "sans-bold", GREEN, 4), SM("OCTOBER 2025")], pop(T, S("hook1") + 1.5), bg=None)


def scam_q(line_id):
    def s_scam(img, t, T, D):
        img.paste(stage()); put_chip(img, 960, 640, 280, T=T, glow_k=.45); crowd(img, 1090, n=13, h=250, seed=4, rim="#ffe2a8", T=T, hats=False)
        slam(img, "SCAM?", T - Wd(line_id, "scam"), color=REDC, size=280, y=290)
    return s_scam


def s_title(img, t, T, D):
    img.paste(backdrop("#0d1712", "#040505", glow_at=(470, 520))); k = ease(t / .35)
    put_chip(img, 470, 520, 440, T=T, k=k, glow_k=.8)
    big(img, 1220, 300, "NVIDIA", 230, CREAM, k); big(img, 1220, 520, "SCAM,", 170, REDC, pop(t, .15)); big(img, 1220, 690, "OR THE REAL THING?", 82, GREEN, pop(t, .3))
    plate(img, 1220, 820, [SM("WHAT IS PROVEN  ·  WHAT IS ALLEGED  ·  A VERDICT", (190, 182, 166), 4)], pop(t, .45), bg=None)


def card(numeral, title, emblem):
    def s_card(img, t, T, D): chapter_card(img, t, D, numeral, title, emblem, fade=.35)
    return s_card


# ------------------------------------------------------------------ I. Thirty days from dead
@static
def nv1_desk():
    im = tabletop().copy(); place(im, note("FIRST CHIP  ·  1995", ["The NV1"], w=400, size=52, pinned=False), 1330, 380, -5)
    place(im, coin(54, mark="$"), 1180, 700, 0); place(im, coin(44, mark="$"), 1290, 760, 0); place(im, chip(430, "NV1"), 640, 500, 8)
    return im


def s_nv1(img, t, T, D):
    img.paste(nv1_desk()); stamp(img, 760, 700, "FLOPPED", T, Wd("f2", "flopped"), 92, RED, -10)


def s_month(img, t, T, D):
    img.paste(room(wall="#566a70", pattern="stripes", floor="#4a3a34", rug=None, window=("night", 420), props=[("desk", 560), ("lamp", 250)], dark=.55))
    chibi(img, YOUNG, 900, 900, h=330, T=T, face=1, expr="worried", arms="hips")
    k = 1 - .92 * ease(t / (D * .7)); x0, x1, y0 = 1130, 1690, 420
    with Pen((1060, 240, 1760, 720)).on(img) as p:
        p.rbox((1070, 250, 1750, 710), 16, (14, 12, 13), 4, (120, 108, 88)); p.text(1410, 320, "MONEY LEFT", 34, "sans-bold", CREAM, "mm", 8)
        p.rbox((x0, y0, x1, y0 + 80), 10, (40, 36, 36), 4); c = mix(REDC, GREEN, clamp((k - .15) * 1.6))
        p.rbox((x0 + 6, y0 + 6, x0 + 6 + (x1 - x0 - 12) * k, y0 + 74), 6, c, 0)
    kk = pop(T, Wd("d1", "month") - .15)
    big(img, 1410, 580, "ABOUT 1 MONTH", 68, REDC, kk, "sans-bold"); text(img, 1410, 656, "from running out of money", 30, "serif-italic", CREAM, alpha=kk)


@static
def sega_desk():
    im = tabletop().copy()
    for i, (x, y, r) in enumerate(((560, 640, -14), (640, 600, -4), (720, 650, 9))): place(im, banknote("$", w=480, h=216), x, y, r)
    for x, y in ((380, 380), (470, 330), (880, 380)): place(im, coin(50, mark="$"), x, y, 0)
    place(im, note("THE RESCUE", ["A Sega executive, Shoichiro Irimajiri, backs Nvidia."], w=560, size=36, pinned=False), 1380, 330, 4)
    return im


def s_sega(img, t, T, D):
    img.paste(sega_desk()); k = ease(t / 1.3)
    plate(img, 1380, 600, [SM("INVESTMENT"), (money(5e6 * k), 96, "old", CREAM)], 1)
    plate(img, 1380, 790, [("BOUGHT ABOUT SIX MONTHS", 40, "sans-bold", GREEN, 2)], pop(T, S("d2") + D * .55))


def s_riva(img, t, T, D):
    img.paste(backdrop("#0e1a12", "#050706", glow_at=(1100, 700))); k = ease(t / (D * .6)); n = int(k * 60)
    for i in range(n):
        cx = 560 + (i % 12) * 106; cy = 520 + (i // 12) * 84; put(img, chip(78), cx, cy)
    big(img, 1140, 240, "ABOUT " + format(int(round(1e6 * k / 1000) * 1000), ","), 120, CREAM)
    plate(img, 1140, 380, [SM("UNITS SOLD IN FOUR MONTHS  ·  RIVA 128  ·  1997", GREEN)], 1, bg=None)
    kk = pop(T, Wd("d3", "saved") - .1); chibi(img, YOUNG, 290, 900, h=340, T=T, face=1, expr="smile" if kk > .3 else "neutral", arms="up" if kk > .3 else "down")


# ------------------------------------------------------------------ II. The crypto secret
def s_970(img, t, T, D):
    img.paste(backdrop("#121418", "#060607", glow_at=(600, 480), glow_c="#2a3a4a")); place(img, gfx_card(840), 590, 470, -4, shadow=16)
    ks = ease((T - Wd("c1", "split")) / .5); x0, x1, y0, y1 = 1100, 1680, 400, 490; cut = x0 + (x1 - x0) * .875; gap = 26 * ks
    plate(img, 1400, 300, [SM("ADVERTISED AS"), ("4 GB", 84, "old", CREAM)], 1, bg=None)
    with Pen((x0 - 20, y0 - 10, x1 + 60, y1 + 100)).on(img) as p:
        p.rbox((x0, y0, cut - 3, y1), 8, GREEN, 4); p.rbox((cut + 3 + gap, y0 + 14 * ks, x1 + gap, y1 + 14 * ks), 8, mix(GREEN, "#f2b04a", ks), 4)
    if ks > .05:
        text(img, (x0 + cut) / 2, y1 + 50, "3.5 GB", 44, "sans-bold", CREAM, alpha=ks); text(img, (cut + x1) / 2 + gap, y1 + 64, "0.5 GB", 44, "sans-bold", "#f2b04a", alpha=ks)
        text(img, 1400, y1 + 130, "how the memory was split", 30, "serif-italic", CREAM, alpha=ks)
    plate(img, 960, 810, [("GTX 970  ·  U.S. CLASS ACTIONS SETTLED, 2016  ·  $30 PER CARD", 34, "sans-bold", CREAM, 2)], pop(T, S("c1") + 1.2))


@static
def sec_desk(dim=1.0):
    im = tabletop().copy()
    doc = letter(("In the matter of: Nvidia", "Failed to disclose that crypto mining was a significant driver of “gaming” revenue growth.", "Period: fiscal 2018"),
                 title="SECURITIES AND EXCHANGE COMMISSION", w=760, h=900, hand=False, small=7)
    place(im, doc, 700, 600, 4); place(im, folder("FISCAL 2018", w=460, h=590, seal=False), 1480, 560, -8)
    for x, y in ((1260, 250), (1350, 300)): place(im, coin(46, mark="◆"), x, y, 0)
    return im if dim == 1 else im.point(lambda v: int(v * dim))


def s_secdoc(img, t, T, D):
    img.paste(sec_desk()); stamp(img, 820, 720, "SEC ORDER · MAY 2022", T, S("c2") + .55, 50, RED, -9)


def s_cryptobar(img, t, T, D):
    img.paste(backdrop("#14120c", "#060605", glow_at=(600, 700), glow_c="#4a3a12")); bx0, bx1, base, top = 420, 700, 850, 250
    g = ease(t / .7); k = ease((t - .9) / .7); y = base - (base - top) * g; mid = base - (base - top) * .58
    img.paste(axes((300, 200, 820, 850), 4), (0, 0), axes((300, 200, 820, 850), 4))
    with Pen((bx0 - 10, top - 10, bx1 + 10, base + 10)).on(img) as p:
        p.rect((bx0, y, bx1, base), GREEN, 5)
        if k > 0 and y < mid:
            yy = mid - (mid - y) * k; p.rect((bx0, yy, bx1, mid), "#e0a030", 5)
            for i in range(-6, 14):
                a = (bx0, mid - i * 40); b = (bx1, mid - i * 40 - 280); pts = [q for q in (a, b)]
                p.inside([(bx0, yy), (bx1, yy), (bx1, mid), (bx0, mid)], [([(a[0], a[1]), (b[0], b[1]), (b[0], b[1] + 14), (a[0], a[1] + 14)], shade("#e0a030", .7))])
            p.rect((bx0, yy, bx1, mid), None, 5)
    text(img, 560, 895, "illustration: shares not to scale", 24, "serif-italic", (170, 164, 150))
    plate(img, 1330, 250, [SM("“GAMING” REVENUE GROWTH"), SM("FISCAL 2018", (190, 182, 166))], 1, bg=None)
    plate(img, 1330, 470, [SM("THE SEC SAID", "#f0b040"), ("CRYPTO MINING", 70, "old", "#f0b040"), SF("was a significant driver")], pop(t, 1.0))
    plate(img, 1330, 720, [("...AND THAT NVIDIA FAILED TO DISCLOSE IT", 34, "sans-bold", CREAM, 2)], pop(t, 2.2), border=(180, 60, 50))


def s_penalty(img, t, T, D):
    img.paste(sec_desk(dim=.38)); slam(img, "$5.5 MILLION", t - .1, color=CREAM, size=180, y=330)
    plate(img, 960, 520, [SM("PENALTY PAID  ·  WITHOUT ADMITTING OR DENYING THE FINDINGS", "#f0b040", 4)], pop(t, .7))
    k = pop(T, Wd("c3", "without") + .4)
    if k > 0: fade_in(img, k, lambda im: place(im, note("DECEMBER 2024", ["The Supreme Court dismisses Nvidia's appeal: an investor lawsuit over the same period goes on."], w=820, size=32, foot="Not decided on the merits.", foot_color=(120, 40, 34)), 960, 745, -2))


# ------------------------------------------------------------------ III. The money loop
def s_boom(img, t, T, D):
    img.paste(data_hall()); put_chip(img, 960, 470, 250, T=T * 2, glow_k=.9); big(img, 960, 760, "THE AI BOOM", 110, CREAM, pop(t, .25))


VAL = [(0, .04), (.14, .07), (.28, .12), (.42, .24), (.56, .44), (.68, .58), (.78, .69), (.89, .864), (1, .95)]


def s_value(img, t, T, D):
    img.paste(backdrop("#0c1512", "#050607", glow_at=(900, 500))); box = (130, 250, 1080, 840); ax = axes(box, 4); img.paste(ax, (0, 0), ax)
    k = ease(t / min(2.4, D * .8)); chart(img, box, VAL, k)
    plate(img, 130, 190, [SM("NVIDIA'S MARKET VALUE"), ("illustration, not to scale", 24, "serif-italic", (170, 164, 150))], 1, bg=None, align="l", anchor="lm")
    X = lambda a: box[0] + a * (box[2] - box[0]); Y = lambda b: box[3] - b * (box[3] - box[1])
    for a, b, y, rows in ((.78, .69, 690, [("$4 TRILLION", 46, "old", CREAM), SM("JULY 2025  ·  THE FIRST", GREEN, 3)]), (.89, .864, 500, [("$5 TRILLION", 46, "old", CREAM), SM("OCTOBER 2025  ·  THE FIRST", GREEN, 3)]),
                          (1, .95, 300, [("ABOVE $5.5 TRILLION", 46, "old", CREAM), SM("THE PEAK  ·  2026", GREEN, 3)])):
        kk = ease((k - a * .96) * 14)
        if kk > 0:
            with Pen((X(a) - 10, min(y, Y(b)) - 10, 1210, max(y, Y(b)) + 10)).on(img) as p: p.line([(X(a) + 16, Y(b)), (1180, y)], (150, 160, 150), 2.5)
            plate(img, 1180, y, rows, kk, anchor="lm", align="l", pad=18)


def s_sales(img, t, T, D):
    img.paste(backdrop("#0e1a12", "#050706", glow_at=(960, 300))); t0 = Wd("a3", "1158") - .15
    plate(img, 960, 150, [SM("AND THE SALES ARE REAL", GREEN, 8)], 1, bg=None)
    slam(img, "$115.8 BILLION", T - t0, color=CREAM, size=170, y=300)
    plate(img, 960, 460, [SM("REVENUE  ·  QUARTER ENDED 25 OCTOBER 2026", (200, 192, 176), 4)], pop(T, t0 + .4), bg=None)
    g = ease((T - t0 - .7) / .8); base = 880
    with Pen((560, 520, 1080, 890)).on(img) as p:
        p.rect((600, base - 155 * min(1, g * 2), 780, base), "#4a6a4a", 5); p.rect((850, base - 310 * g, 1030, base), GREEN, 5); p.line([(570, base), (1070, base)], (150, 160, 150), 4)
    if g > .5:
        text(img, 690, base - 190, "a year earlier", 30, "serif-italic", CREAM, alpha=g); text(img, 940, base - 345, "this quarter", 30, "serif-italic", CREAM, alpha=g)
    plate(img, 1400, 700, [("ABOUT DOUBLE", 60, "old", CREAM), SM("A YEAR EARLIER", GREEN)], pop(T, t0 + 1.5))


def _arc_pts(a, m, b, n=40):
    return [((1 - f) ** 2 * a[0] + 2 * (1 - f) * f * m[0] + f * f * b[0], (1 - f) ** 2 * a[1] + 2 * (1 - f) * f * m[1] + f * f * b[1]) for f in (i / n for i in range(n + 1))]


@static
def loop_base():
    im = backdrop("#12140c", "#060605", glow_at=(960, 520), glow_c="#3a3a16").copy(); p = Pen((0, 0, W, H))
    for a, m, b, c in (((640, 420), (960, 150), (1280, 420), "#e0b040"), ((1280, 640), (960, 910), (640, 640), GREEN)):
        P = _arc_pts(a, m, b); p.line(P, OUT, 16); p.line(P, shade(c, .5), 9); q = P[-1]; r = P[-4]; ang = math.atan2(q[1] - r[1], q[0] - r[0])
        p.poly([(q[0] + math.cos(ang) * 34, q[1] + math.sin(ang) * 34), (q[0] + math.cos(ang + 2.3) * 30, q[1] + math.sin(ang + 2.3) * 30), (q[0] + math.cos(ang - 2.3) * 30, q[1] + math.sin(ang - 2.3) * 30)], c, 4)
    p.rbox((1310, 380, 1570, 680), 14, "#1c2228", 5)                                           # the customer: a rack of servers
    for i in range(6):
        y = 400 + i * 45; p.rbox((1328, y, 1552, y + 34), 5, "#2b3036", 3)
        for j in range(3): p.ell((1342 + j * 22, y + 11, 1354 + j * 22, y + 23), GREEN if (i + j) % 3 else "#f2b04a", 0)
        p.line([(1430, y + 17), (1538, y + 17)], "#14171a", 4)
    sp = p.image(); im.paste(sp, (0, 0), sp)
    return im


def s_loop(img, t, T, D):
    img.paste(loop_base()); put_chip(img, 480, 530, 290, T=T, glow_k=.5)
    for i in range(4):                                                                             # money one way, chips the other, round and round
        f = (T * .28 + i / 4) % 1; x, y = _arc_pts((640, 420), (960, 150), (1280, 420))[int(f * 40)]; put(img, coin(26, mark="$"), x, y)
        x, y = _arc_pts((1280, 640), (960, 910), (640, 640))[int(f * 40)]; put(img, chip(56), x, y)
    plate(img, 960, 118, [SM("WHAT CRITICS POINT TO", "#e0b040"), ("CIRCULAR FINANCING", 54, "old", CREAM)], pop(t, .1), pad=16)
    plate(img, 480, 730, [SM("NVIDIA")], 1); plate(img, 1440, 730, [SM("ITS CUSTOMERS")], 1)
    plate(img, 960, 238, [SM("INVESTS IN THEM", "#e0b040")], pop(T, Wd("a4", "invests")), bg=None); plate(img, 960, 826, [SM("THEY BUY ITS CHIPS", GREEN)], pop(T, Wd("a4", "buy")), bg=None)
    k = pop(T, Wd("a4", "invests") + .5)
    if k > 0: fade_in(img, k, lambda im: place(im, note("FOR EXAMPLE: OPENAI", ["A stated intention to invest up to $100 billion."], w=560, size=31, foot="A letter of intent, not a final deal.", pinned=False), 960, 540, 0))


@static
def board_replies():
    im = corkboard().copy()
    place(im, note("THE CRITIC", ["Investor Michael Burry argues that big buyers understate how fast the chips wear out (depreciation)."], w=720, size=40), 520, 500, -3)
    return im


def s_unfounded(img, t, T, D):
    img.paste(board_replies()); k = pop(t, .25)
    if k > 0:
        string(img, (530, 318), (1400, 372), ease(t / .5), sag=70)
        fade_in(img, k, lambda im: place(im, note("NVIDIA'S REPLY", ["Nvidia has called such allegations unfounded."], w=720, size=40, head_color="#2f6a2a", foot="Others note: old chips keep being rented out.", foot_color=(60, 60, 60)), 1400, 540, 3))


# ------------------------------------------------------------------ IV. The trouble at the top
def _press_pic(p, box):
    x0, y0, x1, y1 = box; p.rect(box, (120, 112, 100), 0); R = random.Random(5); x = x0
    while x < x1 - 20: bw = 30 + R.random() * 40; bh = 60 + R.random() * (y1 - y0 - 90); p.rect((x, y1 - bh, min(x1, x + bw), y1), (64, 58, 54), 0); x += bw + 4


@static
def report_desk():
    im = tabletop().copy()
    place(im, newspaper("NEWS REPORT", "A CLOSE RELATIONSHIP", "As reported by the New York Times", "29 OCTOBER 2026", picture=_press_pic), 640, 640, 6, scale=.92)
    return im


def s_report(img, t, T, D):
    img.paste(report_desk())
    k1 = pop(T, Wd("k1", "jensen") - .2); k2 = pop(T, Wd("k1", "alice") - .2)
    if k1 > 0: fade_in(img, k1, lambda im: (place(im, photo_of(JENSEN, "Jensen Huang"), 1290, 430, -6), paperclip(im, 1270, 215)))
    if k2 > 0: fade_in(img, k2, lambda im: (place(im, anon_photo("Alice Huang"), 1640, 520, 5), place(im, note("", ["No relation."], w=250, size=32, pinned=False), 1640, 800, -3)))


def s_megaspeed(img, t, T, D):
    img.paste(harbour()); figure(img, 560, 890, 290, "stand", face=1, T=T, rim=RIM, rim_from=1, coat=False, skirt=True)
    plate(img, 1420, 420, [("MEGASPEED", 60, "old", CREAM), SF("A Singapore cloud company"), SF("that bought Nvidia hardware")], pop(t, .15))
    plate(img, 480, 400, [SM("ALICE HUANG"), SF("its then-former chief executive", 30), ("no relation to Jensen Huang", 26, "serif-italic", (200, 192, 176))], pop(t, .5))


def s_ack(img, t, T, D):
    img.paste(stage(blur=7, dim=.75)); bust(img, JENSEN, 620, 1090, h=800, T=T, face=1, expr="sad", light=1)
    plate(img, 1340, 480, [SM("JENSEN HUANG", GREEN), ("acknowledged an affair.", 60, "serif-bold", CREAM)], pop(t, .2), bg=None)


LANDS = [[(420, -60), (1600, -60), (1540, 110), (1450, 220), (1340, 300), (1220, 352), (1125, 366), (1045, 348), (1005, 398), (1058, 470), (1088, 560), (1040, 640), (962, 660), (902, 600), (852, 562),
          (822, 622), (850, 700), (888, 768), (884, 800), (852, 790), (802, 700), (772, 580), (742, 470), (682, 400), (602, 330), (482, 250), (380, 120)],
         [(1452, 250), (1482, 270), (1472, 330), (1446, 320), (1438, 280)], [(1090, 398), (1132, 394), (1140, 426), (1100, 440)],
         [(1180, 640), (1300, 600), (1372, 680), (1330, 800), (1220, 840), (1150, 760)], [(640, 640), (722, 690), (822, 800), (902, 900), (880, 932), (780, 880), (680, 760)],
         [(1500, 430), (1542, 450), (1530, 540), (1500, 520)], [(1560, 620), (1622, 640), (1600, 700), (1552, 680)]]
ROUTE = [(884, 800), (1000, 716), (1120, 580), (1190, 440), (1170, 300), (1120, 230)]


def s_map(img, t, T, D):
    img.paste(map_base(lands=LANDS, names=[("CHINA", 1010, 130, 60), ("SINGAPORE", 1030, 822, 26)], seas=[("SOUTH CHINA SEA", 1330, 520, 28)], compass=(1740, 770)))
    t4 = S("k4"); k = ease((T - t4 - .5) / 3.4); route(img, ROUTE, k); pin(img, 884, 800, clamp((T - t4) / .4))
    if 0 < k < 1: x, y = route_point(ROUTE, k); put(img, chip(70), x, y)
    plate(img, 400, 470, [SM("U.S. OFFICIALS SUSPECT", "#f08070"), SF("Megaspeed diverted"), SF("Nvidia chips to China,"), SF("breaching export rules.")], pop(T, t4 + .2), align="l")
    stamp(img, 1420, 330, "ALLEGED", T, Wd("k4", "suspect") + .2, 96, RED, -11)
    plate(img, 1500, 640, [SM("WALL STREET JOURNAL ESTIMATE"), ("NEARLY $12 BILLION", 62, "old", CREAM), SF("of chips, March 2024 to June 2025", 28)], pop(T, S("k5") + .2))


@static
def board_base(): return corkboard().copy()


def s_denies(img, t, T, D):
    img.paste(board_base()); plate(img, 960, 150, [SM("THE OTHER SIDE", CREAM, 10)], 1)
    place(img, note("MEGASPEED", ["Denies wrongdoing."], w=640, size=58), 560, 460, -4)
    k = pop(T, Wd("k6", "beijing") - .25)
    if k > 0: fade_in(img, k, lambda im: place(im, note("BEIJING", ["Called the spying suggestions a smear."], w=720, size=50), 1340, 600, 3))


@static
def police_desk():
    im = tabletop().copy(); place(im, folder("SINGAPORE POLICE", w=540, h=690, seal=False, color="#7a8aa0"), 1340, 540, 6); place(im, anon_photo("Alice Huang", 400, 500), 600, 500, -5)
    return im


def s_notcharged(img, t, T, D):
    img.paste(police_desk()); k = pop(T, Wd("k7", "insufficient") - .2)
    if k > 0: fade_in(img, k, lambda im: place(im, note("FINDING", ["Insufficient evidence."], w=470, size=42, pinned=False), 1350, 640, 3))
    stamp(img, 610, 610, "NOT CHARGED", T, Wd("k7", "charged") - .25, 50, "#24487a", -12)


def s_resign(img, t, T, D):
    img.paste(stage()); tr = Wd("k8", "returned") - .3; back = T >= tr
    with Pen((840, 560, 1080, 880)).on(img) as p:                                                    # the empty chair
        c = "#2a2a30"; p.rbox((880, 580, 1040, 760), 22, c, 5); p.rbox((862, 748, 1058, 792), 12, lite(c, 1.3), 5); p.rect((950, 792, 970, 842), "#14141a", 4)
        p.line([(880, 862), (960, 842), (1040, 862)], "#14141a", 9); p.ell((868, 856, 892, 878), "#14141a", 0); p.ell((1028, 856, 1052, 878), "#14141a", 0)
    if back:
        x = lerp(1560, 1190, ease((T - tr) / 1.4)); chibi(img, JENSEN, x, 878, h=370, T=T, face=-1, walk=x > 1192)
    big(img, 960, 190, "12 NOVEMBER 2026", 84, CREAM, 1 - pop(T, tr, .3) if back else pop(t, .1))
    plate(img, 960, 310, [("RESIGNS AS CHIEF EXECUTIVE", 44, "sans-bold", REDC, 3)], (1 - pop(T, tr, .3)) if back else pop(t, .3), bg=None)
    if back:
        big(img, 960, 190, "LATER THAT MONTH", 84, CREAM, pop(T, tr + .3)); plate(img, 960, 310, [("RETURNS TO THE JOB", 44, "sans-bold", GREEN, 3)], pop(T, tr + .45), bg=None)


@static
def doj_desk():
    im = tabletop().copy(); place(im, folder("MEGASPEED", w=560, h=700), 560, 580, -5)
    return im


def s_doj(img, t, T, D):
    img.paste(doj_desk()); plate(img, 560, 200, [SM("U.S. JUSTICE DEPARTMENT"), ("CRIMINAL INVESTIGATION", 40, "sans-bold", CREAM, 2)], pop(t, .15))
    k = pop(T, Wd("k9", "subpoenaed") - .3)
    if k > 0: fade_in(img, k, lambda im: place(im, letter(("To: Nvidia", "Called as: a witness"), title="SUBPOENA", w=560, h=640, hand=False, small=6), 1340, 500, 5))
    t2 = Wd("k9", "target") - .5; stamp(img, 1350, 600, "NOT A TARGET", T, t2, 58, "#24487a", -9); plate(img, 1350, 850, [SM("OFFICIALS HAVE SAID", CREAM, 4)], pop(T, t2 + .2))


def s_congress(img, t, T, D):
    img.paste(room(wall="#4a3528", pattern="none", wainscot="#33221a", floor="#2a1f1a", rug=None, props=[("door", 1500)], dark=.1, blur=8, dim=.9))
    bust(img, JENSEN, 560, 1090, h=800, T=T, face=1, expr="neutral", light=-1)
    plate(img, 1360, 250, [SM("HE SAID HE GAVE AWAY", (200, 192, 176), 3), SM("NO SENSITIVE INFORMATION", (200, 192, 176), 3)], pop(t, .5), bg=None)
    k = pop(T, Wd("k10", "should") - .25, .4)
    big(img, 1360, 440, "“should have been", 78, CREAM, k, "serif-italic"); big(img, 1360, 540, "more careful”", 78, CREAM, k, "serif-italic")
    plate(img, 1360, 680, [SM("JENSEN HUANG  ·  SENATE TESTIMONY", GREEN, 4)], k)


@static
def nt_desk():
    im = tabletop().copy()
    place(im, letter(("Notification of late filing", "Filer: Nvidia", "Quarterly report: delayed"), title="FORM NT 10-Q", w=660, h=840, hand=False, small=8), 640, 600, -4)
    return im


def s_nt10q(img, t, T, D):
    img.paste(nt_desk()); stamp(img, 610, 720, "NT 10-Q · 4 DEC 2026", T, S("k11") + .6, 42, RED, 8)
    plate(img, 1400, 440, [SM("ITS FIRST LATE QUARTERLY FILING"), ("SINCE 2006", 110, "old", CREAM)], pop(T, Wd("k11", "first") - .2))


def s_weak(img, t, T, D):
    img.paste(backdrop("#191010", "#070505", glow_at=(960, 420), glow_c="#4a1a16"))
    plate(img, 960, 165, [SM("DISCLOSED BY NVIDIA  ·  4 DECEMBER 2026", "#f08070", 5), ("“MATERIAL WEAKNESSES” IN INTERNAL CONTROLS", 46, "old", CREAM)], pop(T, S("k12") + .1), bg=None)
    rows = (("Senior management had not set the right tone at the top", Wd("k12", "senior") - .2, CREAM, None), ("...or reported relationships as policy required", Wd("k12", "tone") + .5, CREAM, None),
            ("Earlier assurances about its controls: no longer to be relied on", E("k12") - .2, CREAM, None),
            ("Nvidia: the weaknesses did not change its past financial statements", S("k13") + .3, "#bfe89a", (70, 130, 60)))
    for i, (s, t0, c, b) in enumerate(rows):
        plate(img, 960, 330 + i * 118 + (26 if i == 3 else 0), [(s, 38, "serif-bold", c)], pop(T, t0), border=b or (120, 108, 88))


FALL = [(0, .08), (.1, .14), (.22, .28), (.34, .47), (.46, .66), (.56, .83), (.64, .95), (.7, .84), (.76, .88), (.84, .72), (.92, .67), (1, .622)]


def s_stock(img, t, T, D):
    img.paste(backdrop("#160e0e", "#060505", glow_at=(1000, 500), glow_c="#4a1a16")); box = (150, 260, 1060, 850); ax = axes(box, 4, (90, 76, 74)); img.paste(ax, (0, 0), ax)
    chart(img, box, FALL, .594 * ease(t / .8) + .406 * ease((t - .8) / 1.0), drop_from=6)
    plate(img, 150, 195, [SM("NVIDIA'S MARKET VALUE"), ("illustration, not to scale", 24, "serif-italic", (170, 164, 150))], 1, bg=None, align="l", anchor="lm")
    plate(img, 730, 240, [SM("THE HIGH: ABOVE $5.5 TRILLION", CREAM, 3)], pop(t, .8), pad=14)
    slam(img, "-35%", T - (Wd("k14", "35") - .2), color=REDC, size=190, y=430, x=1450)
    plate(img, 1450, 580, [SM("ABOUT, FROM ITS HIGH", REDC)], pop(T, Wd("k14", "35") + .2), bg=None)
    plate(img, 1450, 740, [SM("STILL WORTH"), ("ABOUT $3.6 TRILLION", 52, "old", CREAM)], pop(T, Wd("k14", "35") + .3))


# ------------------------------------------------------------------ V. The verdict
def s_real(img, t, T, D):
    img.paste(backdrop("#101210", "#050505")); plate(img, 960, 140, [SM("OUR VIEW", GREEN, 12)], 1)
    with Pen((310, 290, 780, 720)).on(img) as p:                                                     # an empty box
        c = "#8a6a44"; dx, dy = 60, -40; Q = lambda pts: [(x + dx, y + dy) for x, y in pts]
        p.poly(Q([(300, 480), (660, 480), (630, 730), (330, 730)]), shade(c, .7), 5); p.poly(Q([(300, 480), (660, 480), (600, 430), (360, 430)]), (20, 16, 14), 5)
        p.poly(Q([(300, 480), (360, 430), (300, 370), (262, 420)]), c, 5); p.poly(Q([(660, 480), (600, 430), (666, 372), (704, 424)]), c, 5)
    plate(img, 540, 830, [("A SCAM SELLS", 40, "sans-bold", REDC, 2), ("NOTHING", 40, "sans-bold", REDC, 2)], pop(T, Wd("v2", "scam") - .2), bg=None)
    k = pop(T, Wd("v2", "nvidia") - .2)
    if k > 0:
        glow(img, 1380, 500, 520, GREEN, .5 * k)
        for i, (x, y) in enumerate(((1240, 640), (1380, 640), (1520, 640), (1310, 520), (1450, 520), (1380, 400))): put(img, chip(140), x, y, alpha=pop(T, Wd("v2", "nvidia") - .2 + i * .08))
    plate(img, 1380, 830, [("NVIDIA SELLS THE MOST", 40, "sans-bold", GREEN, 2), ("WANTED CHIPS ON EARTH", 40, "sans-bold", GREEN, 2)], k, bg=None)


N3 = (("2016  ·  GRAPHICS MEMORY", ["Advertised as 4 GB; the memory was split 3.5 + 0.5."], "Settled: $30 per card.", "graphics", 340),
      ("2022  ·  CRYPTO", ["The SEC said mining's part in “gaming” growth was not disclosed."], "$5.5M penalty; no admission or denial.", "crypto", 960),
      ("2026  ·  THE VERY TOP", ["“Material weaknesses”: the tone at the top."], "Investigations ongoing; no charges against Nvidia.", "top", 1580))


def s_board(img, t, T, D):
    img.paste(board_base()); t4 = S("v4") - .15
    for i, (h, l, f, w_, x) in enumerate(N3):
        k = pop(T, Wd("v3", w_) - .25)
        if k > 0: fade_in(img, k, lambda im: place(im, note(h, l, w=540, size=30, foot=f, foot_color=(70, 70, 70)), x, 300, (-3, 2, -2)[i]))
    for i, x in enumerate((340, 960, 1580)):
        ks = ease((T - t4 - i * .12) / .5); string(img, (x, 452), (960, 628), ks, sag=24 if i != 1 else 0)
        if ks > 0:
            with Pen((x - 16, 436, x + 16, 468)).on(img) as p: p.ell((x - 12, 440, x + 12, 464), RED, 3)
    k = pop(T, t4 + .3)
    if k > 0: fade_in(img, k, lambda im: place(im, note("THE SAME TROUBLE, THREE TIMES  ·  OUR VIEW", ["What it told people did not match what it knew."], w=900, size=44), 960, 740, 0))


def s_trust(img, t, T, D):
    img.paste(data_hall(blur=8, dim=.5)); bust(img, JENSEN, 1400, 1090, h=800, T=T, face=-1, expr="neutral", light=1)
    k1 = pop(T, S("v5"), .5); k2 = pop(T, S("v6"), .5)
    text(img, 680, 290, "The question was never", 52, "serif-italic", CREAM, alpha=k1); text(img, 680, 360, "whether the chips are real.", 52, "serif-italic", CREAM, alpha=k1)
    big(img, 680, 540, "It is whether the company", 66, CREAM, k2); big(img, 680, 640, "can be trusted.", 96, GREEN, k2)


def s_sources(img, t, T, D):
    img.paste(backdrop("#0b0f0d", "#030303")); k = ease(t / .6); put_chip(img, 960, 210, 150, T=T, k=k, glow_k=.5)
    text(img, 960, 370, "NVIDIA: Scam, or the Real Thing?", 60, "old", CREAM, alpha=k)
    for i, l in enumerate(wrap(NOTICE, 38, "serif-bold", 1800)): text(img, 960, 490 + i * 56, l, 38, "serif-bold", "#f0b040", alpha=ease((t - .3) / .6))
    for i, l in enumerate(wrap(SOURCES, 38, "serif", 1400)): text(img, 960, 600 + i * 54, l, 38, "serif", CREAM, alpha=ease((t - .6) / .6))
    text(img, 960, 790, "The verdict is our opinion. Researched 4 December 2026: a fast-moving story, check before sharing.", 29, "serif-italic", (190, 182, 166), alpha=ease((t - .9) / .6))


# ------------------------------------------------------------------ the shot list
C1, C2, C3, C4, C5 = S("f2") - 1.7, E("d3") + .15, E("c3") + 1.2, E("a7") + 1.4, E("k14") + .55
SHOTS = [
    shot(0, s_booth, cam="in", grade="warm", tag="DENNY'S DINER  ·  SAN JOSE  ·  1993"),
    shot(S("hook1"), s_five, cam="in", grade="neutral", trans="flash"),
    shot(S("hook2"), scam_q("hook2"), cam="in", grade="tension"),
    shot(E("hook2") + .25, s_title, cam="still", grade="neutral", trans="flash", vig=.4),
    shot(C1, card("I", "Thirty Days from Dead", "flame"), cam="still", grade="card", trans="black"),
    shot(S("f2"), s_nv1, cam="in", grade="warm", trans="black", tag="1995"),
    shot(S("d1"), s_month, cam="in", grade="night", tag="ABOUT 1996"),
    shot(S("d2"), s_sega, cam="left", grade="warm"),
    shot(S("d3"), s_riva, cam="in", grade="neutral", trans="flash", tag="1997"),
    shot(C2, card("II", "The Crypto Secret", "gear"), cam="still", grade="card", trans="black"),
    shot(S("c1"), s_970, cam="in", grade="cold", trans="black", tag="2016"),
    shot(S("c2"), s_secdoc, cam="right", grade="warm", tag="MAY 2022"),
    shot(Wd("c2", "crypto") - .3, s_cryptobar, cam="in", grade="neutral"),
    shot(S("c3"), s_penalty, cam="in", grade="warm", trans="flash"),
    shot(C3, card("III", "The Money Loop", "sun"), cam="still", grade="card", trans="black"),
    shot(S("a1"), s_boom, cam="in-fast", grade="cold", trans="black"),
    shot(S("a2"), s_value, cam="still", grade="neutral"),
    shot(S("a3"), s_sales, cam="in", grade="neutral", trans="flash"),
    shot(S("a4"), s_loop, cam="still", grade="neutral"),
    shot(S("a7") - .1, s_unfounded, cam="right", grade="warm"),
    shot(C4, card("IV", "The Trouble at the Top", "tower"), cam="still", grade="card", trans="black"),
    shot(S("k1"), s_report, cam="left", grade="warm", trans="black", tag="29 OCTOBER 2026"),
    shot(Wd("k1", "megaspeed") - .5, s_megaspeed, cam="in", grade="night", tag="SINGAPORE"),
    shot(S("k3"), s_ack, cam="in", grade="tension"),
    shot(S("k4"), s_map, cam=cam(1.0, 1.04), grade="sepia", trans="dissolve"),
    shot(S("k5"), s_map, cam=cam(1.04, 1.08, 0, 0, 60, -20), grade="sepia"),
    shot(S("k6"), s_denies, cam="left", grade="warm"),
    shot(S("k7"), s_notcharged, cam="in", grade="cold"),
    shot(S("k8"), s_resign, cam="in", grade="tension", trans="black"),
    shot(S("k9"), s_doj, cam="right", grade="cold"),
    shot(S("k10"), s_congress, cam="in", grade="warm", tag="U.S. CONGRESS"),
    shot(S("k11"), s_nt10q, cam="left", grade="warm", tag="4 DECEMBER 2026"),
    shot(S("k12"), s_weak, cam=cam(1.0, 1.03), grade="neutral"),
    shot(S("k13"), s_weak, cam=cam(1.03, 1.05), grade="neutral"),
    shot(S("k14"), s_stock, cam="still", grade="neutral", trans="flash"),
    shot(C5, card("V", "The Verdict", "star"), cam="still", grade="card", trans="black"),
    shot(S("v1"), scam_q("v1"), cam="in", grade="tension", trans="black"),
    shot(S("v2"), s_real, cam="in", grade="neutral"),
    shot(S("v3"), s_board, cam=cam(1.0, 1.04), grade="warm"),
    shot(S("v5"), s_trust, cam="in", grade="cold", trans="dissolve"),
    shot(E("v6") + 1.0, s_sources, cam="still", grade="card", trans="black"),
]

if __name__ == "__main__":
    frame = run_shots(SHOTS, cast=sheet, argv="frame")                     # the engine's frame, then captions and the notice on top of it
    sfkit.run(lambda n: overlay(frame(n), n / FPS), dur=DUR, fps=FPS, size=(W, H), cast=sheet)
