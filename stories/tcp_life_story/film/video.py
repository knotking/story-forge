"""The Life of TCP. One draw function per shot; every start comes from the narration (S, E, Wd in kit.py look a line up by its id in
script.json). Every date, number and name on screen is from ../research.md: change the two together.
Nobody speaks but the narrator; the only quoted words are Jon Postel's, from his memo of 15 August 1977."""
import da2
from da2 import *
import sfkit
from sfkit import DUR
from cast import *
from kit import *

RIM = "#f2b04a"


def card(numeral, title, emblem):
    def s_card(img, t, T, D): chapter_card(img, t, D, numeral, title, emblem, fade=.35)
    return s_card


def paste(img, sp, x=0, y=0): img.paste(sp, (x, y), sp)


@static
def paper(rows, w=640, h=820, greek=10):
    """A typed document: rows of (text, size, style) centred at the top, then lines that stand for small print."""
    p = Pen((0, 0, w, h)); p.rect((3, 3, w - 3, h - 3), PAPERC, 3); y = 64
    for s, size, style in rows:
        for l in wrap(s, size, style, w - 80): p.text(w / 2, y + size * .5, l, size, style, INKC); y += size * 1.3
        y += 10
    p.line([(w * .2, y + 4), (w * .8, y + 4)], INKC, 2); y += 34
    if greek and y < h - 90: da2._greek(p, 56, y, w - 56, h - 56, seed=greek)
    return p.image()


# ------------------------------------------------------------------ the cold open: October 1986
@static
def sites(storm=False):
    """Two sites on a dark hillside with a line strung between them."""
    im = exterior(sky="storm" if storm else "night", hills=2, trees="pine", n_trees=5, moon=None if storm else (150, 150), stars=None if storm else 90, clouds=5 if storm else 2, seed=5).copy()
    p = Pen((0, 0, W, H)); R = random.Random(8); c = "#141b2c"
    wire = [(600, 600), (700, 566), (830, 596), (960, 566), (1090, 596), (1220, 566), (1320, 600)]
    p.line(smooth(wire, 6, False), (8, 8, 12), 4)
    for x in (700, 960, 1220): p.line([(x, 812), (x, 560)], (10, 9, 12), 10); p.line([(x - 36, 580), (x + 36, 580)], (10, 9, 12), 8)
    for x0, x1, top, extra in ((240, 600, 540, None), (1320, 1690, 560, (1470, 1560, 440))):
        if extra: p.rect((extra[0], extra[2], extra[1], top + 4), c, 4); p.poly([(extra[0] - 10, extra[2]), ((extra[0] + extra[1]) / 2, extra[2] - 60), (extra[1] + 10, extra[2])], shade(c, .7), 4)
        p.rect((x0, top, x1, 812), c, 4); p.rect((x0 - 10, top - 16, x1 + 10, top), shade(c, .7), 4)
        for wy in range(top + 34, 770, 62):
            for wx in range(x0 + 28, x1 - 40, 56): p.rect((wx, wy, wx + 30, wy + 36), "#f2c45a" if R.random() < (.3 if storm else .62) else "#0c1020", 2)
    sp = p.image(); im.paste(sp, (0, 0), sp)
    for x in (420, 1505): glow(im, x, 680, 330, "#f2b04a", .25 if storm else .4)
    return im


def s_sites(img, t, T, D):
    img.paste(sites()); slam(img, "OCTOBER 1986", t - .35, size=150, y=300)
    k = pop(T, Wd("c1", "two") - .2)
    plate(img, 420, 500, [SM("LAWRENCE BERKELEY LABORATORY", CREAM, 2, 24)], k, pad=14); plate(img, 1620, 500, [SM("UC BERKELEY", CREAM, 2, 24)], k, pad=14)
    km = ease((T - (Wd("c1", "400") - .2)) / .6)
    if km > 0:
        with Pen((590, 850, 1330, 910)).on(img) as p:
            a, b = 960 - 355 * km, 960 + 355 * km; p.line([(a, 880), (b, 880)], OUT, 9); p.line([(a, 880), (b, 880)], AMB, 4)
            for x in (a, b): p.line([(x, 860), (x, 900)], OUT, 9); p.line([(x, 860), (x, 900)], AMB, 4)
        plate(img, 960, 880, [("400 YARDS APART", 44, "sans-bold", AMB, 3)], pop(T, Wd("c1", "400")), pad=16)


@static
def rate_base():
    im = backdrop(glow_at=(960, 420)).copy(); p = Pen((0, 0, W, H))
    p.rbox((330, 742, 1590, 798), 12, "#10161c", 4, (110, 130, 142)); computer(p, 230, 850, 1.1); computer(p, 1690, 850, 1.1)
    paste(im, p.image()); return im


def s_rate(img, t, T, D):
    img.paste(rate_base()); td = Wd("c2", "40") - .2; k = ease((T - td) / 1.0); v = 32000 * (1 - k) ** 3 + 40
    ph = 560 * min(T, td) + 16 * max(0.0, T - td)
    for i in range(8): put(img, pkt("", 62), 380 + (ph + i * 145) % 1160, 770)
    big(img, 960, 330, format(int(round(v)) if k < 1 else 40, ","), 250, mix(CREAM, REDC, k))
    plate(img, 960, 500, [SM("BITS PER SECOND", CREAM, 8, 36)], 1, bg=None)
    plate(img, 960, 150, [SM("THE LINE SHOULD CARRY 32,000 BITS PER SECOND", GREY, 3, 28)], pop(T, td + .9), pad=14)
    plate(img, 960, 620, [("ABOUT A THOUSAND TIMES SLOWER", 46, "sans-bold", REDC, 3)], pop(T, Wd("c2", "thousand") - .3))


NODES = [(200, 300), (430, 470), (180, 650), (420, 860), (1720, 300), (1490, 470), (1740, 650), (1500, 860)]
LINKS = [(0, 1), (1, 2), (2, 3), (4, 5), (5, 6), (6, 7), (1, 5), (0, 2), (4, 6)]


@static
def mesh_base():
    im = backdrop(glow_at=(960, 480)).copy(); p = Pen((0, 0, W, H))
    for a, b in LINKS: p.line([(NODES[a][0], NODES[a][1] - 40), (NODES[b][0], NODES[b][1] - 40)], (70, 100, 112), 4)
    for x, y in NODES: computer(p, x, y, .5)
    paste(im, p.image()); return im


def s_tcp(img, t, T, D):
    img.paste(mesh_base())
    for i, (a, b) in enumerate(LINKS):
        if i == 6: continue
        f = (T * .3 + i * .37) % 1; x, y = along((NODES[a][0], NODES[a][1] - 40), (NODES[b][0], NODES[b][1] - 40), f); put(img, pkt("", 40), x, y)
    plate(img, 960, 170, [SM("PROTOCOL", AMB, 8, 38), SF("an agreed set of rules for talking", 38)], pop(T, Wd("c3", "protocol") - .3))
    k = pop(T, Wd("c3", "tcp") - .25)
    if k > 0: glow(img, 960, 470, 520, "#1d6a7a", .7 * k)
    big(img, 960, 470, "TCP", 330, CYAN, k)
    plate(img, 960, 690, [SM("TRANSMISSION CONTROL PROTOCOL", CREAM, 6, 30)], pop(T, Wd("c3", "tcp") + .5), bg=None)
    plate(img, 960, 790, [("the rules that hold the internet together", 44, "serif-italic", CREAM)], pop(T, Wd("c3", "rules") - .2), bg=None)


def s_question(img, t, T, D):
    img.paste(stage())
    with Pen((780, 600, 1140, 870)).on(img) as p: computer(p, 960, 860, 1.4)
    big(img, 960, 330, "So how did it nearly choke it?", 92, CREAM, pop(t, .15, .5), "serif-italic")


def s_title(img, t, T, D):
    img.paste(backdrop("#0d1a22", "#040506", glow_at=(960, 460))); k = ease(t / .35)
    big(img, 960, 410, "THE LIFE OF TCP", 150, CREAM, k)
    plate(img, 960, 600, [SM("TRANSMISSION CONTROL PROTOCOL", CYAN, 9, 36)], pop(t, .25), bg=None)
    plate(img, 960, 710, [IT("the problem  ·  the invention  ·  the struggle  ·  the fix  ·  what is still open", 34)], pop(t, .45), bg=None)


# ------------------------------------------------------------------ I. The Problem
@static
def packets_desk():
    im = tabletop().copy(); place(im, letter(("A message",), small=12, w=560, h=740), 500, 540, 0)
    return im


PK4 = ((1180, 450), (1500, 450), (1180, 690), (1500, 690))


def s_packets(img, t, T, D):
    img.paste(packets_desk()); kc = ease((T - (Wd("p1", "cut") - .2)) / .6)
    if kc > 0:
        with Pen((200, 300, 800, 800)).on(img) as p:
            for y in (385, 540, 695):
                for x in range(232, int(232 + 536 * kc), 34): p.line([(x, y), (x + 18, y)], REDC, 5)
    for i, (x, y) in enumerate(PK4): put(img, pkt(str(i + 1), 250), x, y, alpha=pop(T, Wd("p1", "small") - .2 + i * .22))
    arrow(img, (820, 560), (1010, 560), AMB, ease((T - Wd("p1", "small") + .3) / .5), 8, 26)
    plate(img, 1340, 215, [SM("PACKET", AMB, 8, 44), SF("a small piece of a message", 38)], pop(T, Wd("p1", "packets") - .3))


@static
def net(kind, plain=False):
    """One network as a soft cloud 560 x 440: its hardware inside (or, plain, only its name at the top)."""
    p = Pen((0, 0, 560, 440)); cloud(p, 280, 220, 250, 180); name = {"arpanet": "ARPANET", "radio": "PACKET RADIO", "sat": "PACKET SATELLITE"}[kind]
    if plain: p.text(280, 100, name, 26, "sans-bold", (150, 176, 188), "mm", 3); return p.image()
    if kind == "arpanet":
        for a, b in (((150, 215), (280, 135)), ((280, 135), (410, 215)), ((150, 215), (410, 215))): p.line([a, b], AMB, 5)
        for x, y in ((150, 255), (280, 175), (410, 255)): computer(p, x, y, .46)
        name = "ARPANET  ·  WIRES"
    elif kind == "radio": tower(p, 200, 300, .92); van(p, 390, 300, .62)
    else: dish(p, 210, 300, 1.0); satellite(p, 390, 130, .56)
    p.text(280, 345, name, 27, "sans-bold", CREAM, "mm", 3)
    return p.image()


NETX = (330, 960, 1590)


def s_nets(img, t, T, D):
    img.paste(backdrop(glow_at=(960, 560)))
    plate(img, 960, 170, [SM("THE EARLY 1970s", AMB, 6, 30), ("SEVERAL PACKET NETWORKS", 54, "old", CREAM)], pop(t, .15), bg=None)
    for x, kind, w_ in zip(NETX, ("arpanet", "radio", "sat"), ("wires", "radio", "satellite")): put(img, net(kind), x, 540, alpha=pop(T, Wd("p2", w_) - .35))
    tc = Wd("p2", "could") - .2
    for i, x in enumerate((645, 1275)): cross(img, x, 540, 38, ease((T - tc - i * .15) / .3))
    plate(img, 960, 860, [("THEY COULD NOT TALK TO EACH OTHER", 46, "sans-bold", REDC, 3)], pop(T, tc + .1))


FAULTS = (("LOST", (("1", None), ("2", None), ("3", "ghost"), ("4", None)), "lose"), ("DELIVERED TWICE", (("1", None), ("2", None), ("2", "dup"), ("3", None)), "twice"),
          ("OUT OF ORDER", (("1", None), ("3", "dup"), ("2", "dup"), ("4", None)), "order"), ("DAMAGED", (("1", None), ("2", None), ("3", "torn"), ("4", None)), "damaged"))


@static
def fault_panel(i):
    head, row, _ = FAULTS[i]; p = Pen((0, 0, 820, 300)); p.rbox((3, 3, 817, 297), 16, (16, 18, 24), 3, (120, 112, 96)); p.text(40, 52, head, 40, "sans-bold", REDC if i != 1 else AMB, "lm", 4)
    im = p.image()
    for j, (n, m) in enumerate(row):
        sp = pkt(n, 150, mark=m if m != "dup" else None, edge=AMB if m == "dup" else None); im.alpha_composite(sp, (int(70 + j * 180), 132))
    return im


def s_faults(img, t, T, D):
    img.paste(backdrop("#10161e", "#060709", glow_at=(960, 540), glow_c="#3a2a1a"))
    plate(img, 960, 110, [SM("WHAT A REAL NETWORK DOES TO PACKETS", CREAM, 6, 34)], pop(t, .1), bg=None)
    for i, (x, y) in enumerate(((500, 345), (1420, 345), (500, 690), (1420, 690))): put(img, fault_panel(i), x, y, alpha=pop(T, Wd("p3", FAULTS[i][2]) - .3))


@static
def gw_base():
    im = backdrop(glow_at=(960, 560)).copy(); p = Pen((0, 0, W, H))
    for x, kind in zip(NETX, ("arpanet", "radio", "sat")): sp = net(kind, True); im.paste(sp, (x - 280, 340), sp)
    p.line([(190, 580), (1730, 580)], OUT, 12); p.line([(190, 580), (1730, 580)], (110, 130, 142), 6)
    computer(p, 190, 650, .8); computer(p, 1730, 650, .8)
    paste(im, p.image()); return im


@static
def gate_sprite():
    p = Pen((0, 0, 140, 110)); gateway(p, 70, 55, 1.0); return p.image()


def _gw(img, T):
    img.paste(gw_base())
    for i in range(3):
        f = (T * .13 + i / 3) % 1; put(img, pkt(str(i + 1), 84), 290 + f * 1340, 580, alpha=clamp(min(f, 1 - f) * 12))
    for x in (645, 1275): put(img, gate_sprite(), x, 580)


def s_gateways(img, t, T, D):
    _gw(img, T)
    plate(img, 960, 170, [SM("THE IDEA", AMB, 8, 30), ("LEAVE EACH NETWORK AS IT IS. JOIN THEM WITH GATEWAYS.", 42, "old", CREAM)], pop(t, .15), bg=None)
    k = pop(T, Wd("p4", "gateways") - .3)
    if k > 0:
        with Pen((600, 620, 1320, 820)).on(img) as p:
            for x, x2 in ((645, 800), (1275, 1120)): p.line([(x, 636), along((x, 636), (x2, 800), k)], AMB, 3)
    plate(img, 960, 860, [SM("GATEWAY", AMB, 8, 36), SF("a simple box that only passes packets along", 36)], k)


def ends(head, sub):
    def s_ends(img, t, T, D):
        _gw(img, T); k = pop(t, .3, .6)
        for x in (190, 1730): glow(img, x, 590, 230, CYAN, .55 * k * (.85 + .15 * math.sin(T * 2.4)))
        plate(img, 960, 170, [SM(head, AMB, 8, 30), (sub, 50, "old", CREAM)], pop(t, .15), bg=None)
        for x in (250, 1670): plate(img, x, 800, [SM("CLEVER END", CYAN, 5, 30)], pop(t, .5), pad=16)
        plate(img, 960, 800, [SM("SIMPLE MIDDLE", AMB, 5, 30)], pop(t, .8), pad=16)
    return s_ends


@static
def ack_base():
    im = backdrop(glow_at=(960, 460)).copy(); p = Pen((0, 0, W, H)); computer(p, 250, 800, 1.2); computer(p, 1670, 800, 1.2)
    for y in (300, 570):
        for x in range(420, 1500, 44): p.line([(x, y + 62), (x + 20, y + 62)], (60, 84, 96), 3)
    paste(im, p.image()); plate(im, 250, 850, [SM("SENDER", CREAM, 5, 26)], 1, pad=12); plate(im, 1670, 850, [SM("RECEIVER", CREAM, 5, 26)], 1, pad=12)
    return im


def s_ack(img, t, T, D):
    img.paste(ack_base()); t0 = S("p6") + .2; ta = Wd("p6", "receiver") - .4; tb = Wd("p6", "acknowledgement") - .3; tr = S("p7") + .5
    plate(img, 560, 170, [SM("EVERY BYTE IS NUMBERED", CREAM, 4, 30)], pop(T, t0))
    for i in range(3):
        f = ease((T - ta - i * .3) / 1.3); a = (420 + i * 140, 300); b = (1360 + i * 140, 300)
        if i == 2: f = min(f, .5)
        x, y = along(a, b, f); put(img, pkt(str(i + 1), 120, mark="x" if i == 2 and f >= .5 else None), x, y, alpha=pop(T, t0 + i * .2) * (1 if i < 2 else 1 - .55 * pop(T, ta + 1.6)))
    plate(img, 1070, 410, [SM("LOST", REDC, 5, 28)], pop(T, ta + 1.5) * (1 - pop(T, tr + 1.4)), pad=12)
    for i in range(2):
        f = ease((T - tb - i * .4) / 1.5)
        if f > 0: put(img, slip(f"GOT {i + 1}", 170), *along((1480, 570), (440 + i * 190, 570), f), alpha=clamp(f * 8))
    plate(img, 960, 700, [SM("ACKNOWLEDGEMENT", GREEN, 6, 36), SF("a note back that says: this arrived", 34)], pop(T, tb))
    f = ease((T - tr) / 1.4)
    if f > 0: put(img, pkt("3", 120, edge=AMB), *along((700, 300), (1640, 300), f))
    f2 = ease((T - tr - 1.5) / 1.3)
    if f2 > 0: put(img, slip("GOT 3", 170), *along((1480, 570), (820, 570), f2), alpha=clamp(f2 * 8))
    plate(img, 960, 870, [("NOT ACKNOWLEDGED? IT IS SENT AGAIN.", 40, "sans-bold", AMB, 2)], pop(T, S("p7") + .2))


# ------------------------------------------------------------------ II. The Invention
def s_design(img, t, T, D):
    img.paste(room(wall="#7d6a4e", pattern="stripes", floor="#5a3d28", rug=None, props=[("blackboard", 960), ("bookshelf", 250), ("desk", 1640)], blur=7, dim=.78))
    bust(img, KAHN, 470, 1090, h=740, T=T, face=1, light=-1); bust(img, CERF, 1450, 1090, h=740, T=T + 1.7, face=-1, light=1)
    slam(img, "1973", t - .35, size=230, y=250)
    plate(img, 470, 890, [SM("ROBERT KAHN", CREAM, 4, 34), SM("DARPA", AMB, 6, 28)], pop(T, Wd("i1", "robert") - .2), pad=16)
    plate(img, 1450, 890, [SM("VINTON CERF", CREAM, 4, 34), SM("STANFORD", AMB, 6, 28)], pop(T, Wd("i1", "vinton") - .2), pad=16)


@static
def paper_desk():
    im = tabletop().copy()
    place(im, paper((("A Protocol for Packet Network Intercommunication", 44, "old"), ("Vinton Cerf and Robert Kahn", 32, "serif-bold"), ("IEEE Transactions on Communications", 27, "serif-italic"), ("May 1974", 27, "serif-italic")), 700, 860), 570, 540, -4)
    return im


def s_paper(img, t, T, D):
    img.paste(paper_desk()); slam(img, "MAY 1974", T - (S("i2") + .3), size=128, y=330, x=1430)
    plate(img, 1430, 520, [SM("PUBLISHED IN", AMB, 6, 28), SF("IEEE Transactions", 36), SF("on Communications", 36)], pop(T, Wd("i2", "published") - .2))
    stamp(img, 590, 760, "PUBLISHED", T, Wd("i2", "published"), 60, RED, -9)


@static
def rfc675_desk():
    im = tabletop().copy()
    place(im, paper((("RFC 675", 84, "old"), ("Specification of Internet Transmission Control Program", 38, "serif-bold"), ("Vinton Cerf, Yogen Dalal, Carl Sunshine", 30, "serif-bold"), ("December 1974", 28, "serif-italic")), 700, 860, 8), 560, 540, 3)
    return im


def s_rfc675(img, t, T, D):
    img.paste(rfc675_desk()); big(img, 1410, 230, "RFC 675", 150, CREAM, pop(T, Wd("i3", "rfc") - .4))
    plate(img, 1410, 390, [SM("DECEMBER 1974", AMB, 6, 36), SF("the first full specification", 36)], pop(t, .3))
    k = pop(T, Wd("i3", "internet") - .3)
    plate(img, 1410, 590, [SF("Internet", 44), SF("Transmission Control Program", 44)], k)
    kk = pop(T, Wd("i3", "tcp") - .3)
    if kk > 0: glow(img, 1410, 790, 330, "#1d6a7a", .7 * kk)
    big(img, 1410, 790, "TCP", 170, CYAN, kk)


# ------------------------------------------------------------------ III. The Struggle
def s_twojobs(img, t, T, D):
    img.paste(backdrop("#141820", "#060709", glow_at=(960, 420), glow_c="#3a2a1a")); dy = 16 * math.sin(T * 1.7)
    big(img, 960, 140, "TWO JOBS AT ONCE", 96, REDC, pop(T, Wd("s1", "two") - .3))
    with Pen((380, 240, 1540, 620)).on(img) as p:
        p.poly([(900, 600), (960, 440), (1020, 600)], "#3a4048", 4); p.limb([(500, 440 + dy), (1420, 440 - dy)], "#8a6a44", 18, 4)
        for x, s in ((500, 1), (1420, -1)): p.line([(x, 440 + s * dy), (x, 560 + s * dy)], OUT, 6)
        p.rbox((800, 270, 1120, 420), 14, PAPERC, 5); p.text(960, 330, "TCP", 84, "old", INKC); p.text(960, 392, "THE FIRST VERSION", 20, "sans-bold", (120, 60, 40), "mm", 3)
    plate(img, 500, 660 + dy, [SM("JOB 1", AMB, 6, 28), SF("carry packets", 40), SF("between networks", 40)], pop(T, Wd("s1", "carrying") - .3), rise=0)
    plate(img, 1420, 660 - dy, [SM("JOB 2", CYAN, 6, 28), SF("keep the conversation", 40), SF("reliable", 40)], pop(T, Wd("s1", "keeping") - .3), rise=0)


QUOTE = ("“We are screwing up in our", "design of internet protocols", "by violating the principle", "of layering.”")


def s_postel(img, t, T, D):
    img.paste(room(wall="#55604f", pattern="none", wainscot="#353c33", floor="#2a2420", rug=None, props=[("bookshelf", 1180), ("desk", 1560)], dark=.2, blur=8, dim=.7))
    bust(img, POSTEL, 450, 1090, h=780, T=T, face=1, light=-1)
    out = 1 - pop(T, S("s3") - .25, .25)
    big(img, 1300, 300, "AUGUST 1977", 120, CREAM, pop(T, S("s2") + .3) * out)
    plate(img, 1300, 480, [SM("JON POSTEL", CYAN, 6, 40), SF("writes a memo", 38)], pop(T, Wd("s2", "jon") - .2) * out)
    kq = pop(T, S("s3"), .5)
    for i, l in enumerate(QUOTE): text(img, 1300, 250 + i * 88, l, 62, "serif-italic", CREAM, alpha=kq)
    plate(img, 1300, 640, [SM("JON POSTEL  ·  MEMO IEN 2  ·  15 AUGUST 1977", CYAN, 3, 26)], kq, pad=16)
    plate(img, 1300, 800, [SM("LAYERING", AMB, 8, 32), SF("one job for each layer", 36)], pop(T, Wd("s3", "layering") - .3))


NA = [(60, 150), (240, 100), (480, 70), (700, 60), (880, 110), (970, 200), (900, 270), (990, 330), (900, 410), (840, 480), (800, 560), (765, 640), (770, 730), (720, 700), (640, 690), (560, 720),
      (510, 790), (530, 890), (450, 860), (390, 770), (330, 700), (275, 612), (228, 520), (190, 440), (160, 340), (110, 260)]
EU = [(1430, 300), (1500, 220), (1600, 150), (1720, 120), (1930, 130), (1930, 640), (1790, 610), (1700, 560), (1610, 610), (1530, 650), (1440, 630), (1465, 530), (1530, 470), (1475, 400)]
BI = [(1380, 300), (1425, 270), (1440, 340), (1405, 395), (1372, 360)]
SF_, LA_, EU_ = (232, 520), (285, 628), (1600, 400)
LEG1, LEG2, LEG3 = [(318, 440), SF_], [SF_, (520, 250), (900, 135), (1280, 200), EU_], [EU_, (1300, 640), (900, 720), (560, 690), LA_]


def s_map(img, t, T, D):
    img.paste(map_base(lands=[NA, EU, BI], names=[("NORTH AMERICA", 680, 390, 36), ("EUROPE", 1740, 300, 38), ("SAN FRANCISCO", 452, 507, 23), ("LOS ANGELES", 476, 650, 23)],
                       seas=[("ATLANTIC OCEAN", 1190, 520, 30)], compass=(1740, 840)))
    t1, t2, t3 = Wd("s5", "van") - .4, Wd("s5", "satellite") - .4, Wd("s5", "back") - .4
    k1 = pop(T, t1)
    if k1 > 0:
        p = Pen((180, 330, 420, 450)); van(p, 300, 440, .5); put(img, p.image(), 180, 330, "lt", alpha=k1)
    route(img, LEG1, ease((T - t1 - .2) / .5)); pin(img, *SF_, clamp((T - t1) / .4))
    k2 = ease((T - t2) / 1.6); route(img, LEG2, k2)
    if k2 > .3:
        p = Pen((820, 40, 980, 150)); satellite(p, 900, 86, .5); put(img, p.image(), 820, 40, "lt", alpha=clamp((k2 - .3) * 5))
    pin(img, *EU_, clamp((T - t2 - 1.3) / .4))
    route(img, LEG3, ease((T - t3) / 1.8), color="#2a4a7a"); pin(img, *LA_, clamp((T - t3 - 1.5) / .4))
    plate(img, 250, 290, [SM("1  ·  PACKET RADIO", CREAM, 3, 26)], k1, pad=14); plate(img, 1150, 300, [SM("2  ·  SATELLITE", CREAM, 3, 26)], pop(T, t2 + .2), pad=14)
    plate(img, 640, 765, [SM("3  ·  THE ARPANET", CREAM, 3, 26)], pop(T, t3 + .2), pad=14)
    plate(img, 400, 900, [("22 NOVEMBER 1977", 58, "old", CREAM)], pop(T, S("s4") + .2), pad=16)
    plate(img, 1180, 862, [SF("Generally regarded as the first", 32), SF("true internet connection", 32), IT("Computer History Museum", 26)], pop(T, S("s6") + .1), pad=16)


@static
def split_base():
    im = backdrop(glow_at=(960, 520)).copy(); p = Pen((0, 0, W, H))
    p.line([(260, 640), (1660, 640)], OUT, 12); p.line([(260, 640), (1660, 640)], (110, 130, 142), 6); computer(p, 230, 710, 1.0); computer(p, 1690, 710, 1.0)
    for x in (730, 1190): p.text(x, 716, "GATEWAY", 22, "sans-bold", (150, 176, 188), "mm", 4)
    paste(im, p.image()); return im


def _bez(a, m, b, n=48): return [((1 - f) ** 2 * a[0] + 2 * (1 - f) * f * m[0] + f * f * b[0], (1 - f) ** 2 * a[1] + 2 * (1 - f) * f * m[1] + f * f * b[1]) for f in (i / n for i in range(n + 1))]


ARC = _bez((230, 540), (960, 20), (1690, 540))


def s_split(img, t, T, D):
    img.paste(split_base())
    for i in range(3):
        f = (T * .15 + i / 3) % 1; put(img, pkt(str(i + 1), 80), 330 + f * 1260, 640, alpha=clamp(min(f, 1 - f) * 12))
    for x in (730, 1190): put(img, gate_sprite(), x, 640)
    out = 1 - pop(T, S("s8") - .3, .3); ks = ease((T - (Wd("s7", "split") - .2)) / .7)
    big(img, 960, 170, "1978", 190, CREAM, pop(T, S("s7") + .3) * out)
    if out > 0:
        with Pen((700, 280, 1220, 560)).on(img) as p:
            if ks <= 0: p.rbox((760, 350, 1160, 480), 14, PAPERC, 5); p.text(960, 415, "ONE PROTOCOL", 40, "sans-bold", INKC, "mm", 2)
            else:
                p.rbox((760, 350 - 50 * ks, 1160, 412 - 50 * ks), 12, CYAN, 5); p.text(960, 381 - 50 * ks, "TCP", 40, "sans-bold", INKC, "mm", 4)
                p.rbox((760, 418 + 50 * ks, 1160, 480 + 50 * ks), 12, AMB, 5); p.text(960, 449 + 50 * ks, "IP", 40, "sans-bold", INKC, "mm", 4)
    ki = pop(T, S("s8") + .1)
    if ki > 0:
        with Pen((240, 660, 1680, 690)).on(img) as p: p.line([(260, 675), along((260, 675), (1660, 675), ki)], OUT, 14); p.line([(260, 675), along((260, 675), (1660, 675), ki)], AMB, 8)
    plate(img, 960, 840, [SM("IP  ·  INTERNET PROTOCOL", AMB, 6, 36), SF("carries packets between networks, and promises nothing", 36)], ki)
    kt = ease((T - S("s9") - .1) / 1.2)
    if kt > 0:
        for x in (230, 1690): glow(img, x, 610, 240, CYAN, .5 * kt)
        pts = ARC[:max(2, int(len(ARC) * kt))]
        with Pen((200, 240, 1720, 560)).on(img) as p: p.line(pts, OUT, 15); p.line(pts, CYAN, 8)
    plate(img, 960, 400, [SM("TCP  ·  TRANSMISSION CONTROL PROTOCOL", CYAN, 5, 36), SF("only at the two ends: keeps the conversation reliable", 36)], pop(T, S("s9") + .3))


@static
def rfc793_desk():
    im = tabletop().copy()
    place(im, paper((("RFC 791", 60, "old"), ("Internet Protocol", 34, "serif-bold"), ("September 1981", 26, "serif-italic")), 440, 580, 9), 965, 420, 7)
    place(im, paper((("RFC 793", 84, "old"), ("Transmission Control Protocol", 40, "serif-bold"), ("September 1981", 30, "serif-italic"), ("Editor: Jon Postel", 30, "serif-bold")), 620, 800, 8), 420, 560, -4)
    return im


def s_rfc793(img, t, T, D):
    img.paste(rfc793_desk()); big(img, 1500, 240, "RFC 793", 130, CREAM, pop(T, Wd("s10", "rfc") - .4))
    plate(img, 1500, 420, [SM("SEPTEMBER 1981", AMB, 5, 38), SF("the TCP standard", 38), IT("edited by Jon Postel", 30)], pop(t, .3))
    stamp(img, 440, 800, "VERSION 4", T, Wd("s10", "published"), 56, RED, -8)
    plate(img, 1500, 700, [SM("PUBLISHED WITH IT", GREY, 4, 26), SF("RFC 791: the Internet Protocol", 32)], pop(T, Wd("s10", "rfc") + .8))


@static
def hs_base():
    im = backdrop(glow_at=(960, 460)).copy(); p = Pen((0, 0, W, H)); computer(p, 260, 720, 1.3); computer(p, 1660, 720, 1.3); paste(im, p.image()); return im


HS = (("1  ·  SYN", "a greeting", 1), ("2  ·  SYN-ACK", "a reply", -1), ("3  ·  ACK", "a confirmation", 1))


def s_handshake(img, t, T, D):
    img.paste(hs_base()); plate(img, 960, 140, [SM("HANDSHAKE", AMB, 8, 40), SF("three steps that open every connection", 36)], pop(t, .15))
    for i, (a, b, d) in enumerate(HS):
        t0 = S("s11") + .7 + i * 1.0; y = 370 + i * 140; k = ease((T - t0) / .6); x0, x1 = (470, 1450) if d > 0 else (1450, 470)
        arrow(img, (x0, y), (x1, y), CYAN if d > 0 else AMB, k, 8, 26)
        text(img, 800, y - 40, a, 38, "sans-bold", CREAM, "rm", alpha=pop(T, t0)); text(img, 840, y - 40, b, 38, "serif-italic", CREAM, "lm", alpha=pop(T, t0))
    plate(img, 960, 800, [("CONNECTED", 46, "sans-bold", GREEN, 8)], pop(T, S("s11") + 3.6))


def s_switch(img, t, T, D):
    img.paste(stage()); tf = Wd("s12", "switched") - .3; k = ease((T - tf) / .45); ang = math.radians(-128 + 76 * k)
    slam(img, "1 JANUARY 1983", t - .3, size=150, y=230)
    plate(img, 960, 385, [SM("THE DEADLINE  ·  THE ARPANET  ·  ABOUT 400 COMPUTERS", AMB, 3, 30)], pop(T, Wd("s12", "arpanet") - .3), pad=16)
    if k > .5: glow(img, 1230, 650, 260, CYAN, .7 * (k - .5) * 2)
    with Pen((600, 420, 1320, 780)).on(img) as p:
        p.rbox((640, 690, 1280, 760), 12, "#3a3530", 5)
        for x, c in ((700, mix("#d8423a", "#4a4440", k)), (1220, mix("#4a4440", CYAN, k))): p.rect((x - 16, 610, x + 16, 692), "#b8a26a", 4); p.ell((x - 26, 596, x + 26, 648), c, 4)
        hx, hy = 960 + math.cos(ang) * 300, 700 + math.sin(ang) * 300
        p.limb([(960, 700), (hx, hy)], "#c9b06a", 22, 4); p.ell((hx - 30, hy - 30, hx + 30, hy + 30), "#2a2622", 5); p.ell((930, 670, 990, 730), "#6a6258", 5)
    plate(img, 600, 860, [SM("NCP", GREY, 6, 40), IT("the ARPANET’s first protocol", 28)], pop(t, .5), pad=16)
    plate(img, 1320, 860, [SM("TCP / IP", CYAN, 6, 40), IT("NCP-only computers were cut off", 28)], pop(T, tf + .3), pad=16)


# ------------------------------------------------------------------ IV. The Crisis and the Fix
def s_collapse(img, t, T, D):
    img.paste(sites(True)); rain(img, T, k=.4); slam(img, "OCTOBER 1986", t - .35, size=150, y=300)
    plate(img, 960, 450, [("THE FIRST CONGESTION COLLAPSE", 52, "sans-bold", REDC, 3)], pop(T, Wd("x1", "first") - .3))
    plate(img, 960, 890, [SM("32,000  →  40 BITS PER SECOND  ·  400 YARDS APART", CREAM, 3, 30)], pop(T, Wd("x1", "first") + .6), pad=16)


@static
def jam_base():
    im = backdrop("#1a1214", "#070506", glow_at=(800, 560), glow_c="#4a1a16").copy(); p = Pen((0, 0, W, H))
    for y in (360, 620, 880): computer(p, 190, y, .85)
    p.line([(600, 280), (1000, 492)], (110, 130, 142), 7); p.line([(600, 840), (1000, 618)], (110, 130, 142), 7)
    p.rbox((1000, 492, 1800, 618), 12, "#10161c", 5, (110, 130, 142)); p.text(1400, 450, "THE LINE", 28, "sans-bold", (150, 176, 188), "mm", 8)
    paste(im, p.image()); return im


def s_jam(img, t, T, D):
    img.paste(jam_base()); t0 = S("x2"); tw = S("x3")
    for i in range(5): put(img, pkt("", 96), 1060 + (T * 36 + i * 150) % 700, 555)
    n = int(min(34, 5 + (T - t0) * 1.6 + max(0.0, T - tw) * 2.2))
    for j in range(n):
        x = 640 + rnd("jx", j) * 330; half = 230 - (x - 640) / 330 * 170; y = 558 + (rnd("jy", j) * 2 - 1) * half
        tj = t0 + (j - 5) / 1.6 if j < 5 + (tw - t0) * 1.6 else tw + (j - 5 - (tw - t0) * 1.6) / 3.8
        put(img, pkt("", 96, edge=AMB if tj > tw else None), x, y, alpha=pop(T, tj, .25))
    for i, ys in enumerate((300, 560, 820)):
        f = (T * .7 + i * .31) % 1; put(img, pkt("", 70), *along((290, ys), (620, 558 + (ys - 560) * .5), f), alpha=clamp(min(f, 1 - f) * 8))
    if T > tw:
        m = int((T - tw) / .8)
        for q in (m, m - 1):
            age = (T - tw) - q * .8
            if q >= 0 and age < 1.3:
                x = 700 + rnd("lx", q) * 240; y = 800 + age * 90; put(img, pkt("", 90, mark="x"), x, y, alpha=clamp(1.3 - age))
    plate(img, 1080, 150, [SM("CONGESTION", REDC, 8, 46), SF("a traffic jam: more packets than the line can carry", 38)], pop(T, t0 + .1))
    plate(img, 1400, 790, [SM("A PACKET IS LOST?", CREAM, 3, 28), SM("EVERY COMPUTER SENDS AGAIN AT ONCE", AMB, 3, 28), SM("AND THE JAM GETS WORSE", REDC, 3, 28)], pop(T, tw + .4))


def s_jk(img, t, T, D):
    img.paste(stage(floor_y=800))
    figure(img, 800, 800, 400, "stand", face=1, T=T, rim=RIM, rim_from=1); figure(img, 1120, 800, 400, "stand", face=-1, T=T + 1.1, rim=RIM, rim_from=-1)
    slam(img, "1988", t - .35, size=200, y=220)
    plate(img, 440, 600, [SM("VAN JACOBSON", CREAM, 4, 36)], pop(T, Wd("x4", "van") - .2)); plate(img, 1490, 600, [SM("MICHAEL KARELS", CREAM, 4, 36)], pop(T, Wd("x4", "michael") - .2))
    plate(img, 960, 890, [SF("Congestion Avoidance and Control", 40), IT("their paper; the fix went into the Berkeley (4BSD) version of TCP", 28)], pop(T, Wd("x4", "published") - .3), pad=16)


def rate(T):
    a, b, tc = S("x5") + .5, E("x5") + .3, Wd("x6", "cut") - .2
    if T < a: return .07
    if T < tc: return (.07, .13, .24, .42, .64, .86)[min(5, int((T - a) / ((b - a) / 5)))]
    return min(.62, .40 + (T - tc - .4) * .045) if T > tc + .4 else .86 - .46 * ease((T - tc) / .4)


CH = (930, 270, 1790, 800)


@static
def valve_base():
    im = backdrop(glow_at=(1300, 520)).copy(); p = Pen((0, 0, W, H)); computer(p, 180, 820, 1.1)
    p.rbox((270, 690, 760, 760), 14, "#10161c", 5, (110, 130, 142)); p.line([(CH[0], CH[1]), (CH[0], CH[3]), (CH[2], CH[3])], (130, 150, 160), 5)
    for i in range(1, 5): y = CH[3] - (CH[3] - CH[1]) * i / 5; p.line([(CH[0], y), (CH[2], y)], (40, 56, 66), 2)
    p.text(CH[0] + 4, CH[1] - 34, "SENDING RATE", 26, "sans-bold", (170, 190, 200), "lm", 5); p.text(CH[2], CH[3] + 34, "TIME  →", 24, "sans-bold", (170, 190, 200), "rm", 5)
    paste(im, p.image()); plate(im, 180, 870, [SM("SENDER", CREAM, 5, 26)], 1, pad=12); return im


def s_valve(img, t, T, D):
    img.paste(valve_base()); a0 = S("x5"); span = E("x6") + 2.6 - a0; r = rate(T); tl = Wd("x6", "lost") - .2
    X = lambda tt: CH[0] + (tt - a0) / span * (CH[2] - CH[0]); Y = lambda v: CH[3] - v * (CH[3] - CH[1])
    n = 1 + int(r * 6)
    for i in range(n):
        f = (T * (.35 + r * .5) + i / n) % 1; put(img, pkt("", 64), 320 + f * 560, 725, alpha=clamp(min(f * 6, (1 - f) * 4)))
    with Pen((440, 620, 620, 830)).on(img) as p:
        p.rect((505, 740, 555, 790), "#5a646c", 4); p.ell((460, 640, 600, 780), "#b3262e", 6)
        for q in range(4):
            an = r * 5.0 + q * math.pi / 2; p.line([(530, 710), (530 + math.cos(an) * 62, 710 + math.sin(an) * 62)], OUT, 9)
        p.ell((508, 688, 552, 732), "#e8dcc0", 5)
    pts = [(X(a0), Y(rate(a0)))]; tt = a0
    while tt < min(T, a0 + span):
        tt = min(T, tt + .04); y = Y(rate(tt))
        if abs(y - pts[-1][1]) > 40: pts.append((X(tt), pts[-1][1]))          # a step: straight up, not a slope
        pts.append((X(tt), y))
    if len(pts) > 1:
        with Pen((CH[0] - 12, CH[1] - 12, CH[2] + 12, CH[3] + 12)).on(img) as p: p.line(pts, OUT, 13); p.line(pts, CYAN, 7)
    plate(img, 480, 150, [SM("THE FIX", AMB, 8, 30), ("SLOW START", 76, "old", CREAM)], pop(T, a0 + .1))
    text(img, 480, 275, "begin slowly,", 40, "serif-italic", CREAM, alpha=pop(T, Wd("x5", "begin") - .2))
    plate(img, 480, 360, [IT("then speed up while", 40, CREAM), IT("acknowledgements keep coming back", 40, CREAM)], pop(T, Wd("x5", "speed") - .2), bg=None)
    if T > tl: cross(img, X(tl), Y(rate(tl)) , 30, ease((T - tl) / .3))
    plate(img, 1560, 715, [SM("A PACKET IS LOST", REDC, 3, 28), SM("= A JAM: CUT THE RATE", REDC, 3, 28)], pop(T, tl + .1), pad=16)
    plate(img, 480, 540, [SM("THE PACKETS DID NOT CHANGE", GREY, 2, 26), SM("ONLY THE SENDERS’ BEHAVIOUR", CYAN, 2, 26)], pop(T, E("x6") + .2), pad=16)


# ------------------------------------------------------------------ V. The Iterations
BP = ((370, 345), (960, 345), (1550, 345), (370, 720), (960, 720), (1550, 720))
BN = (("1988  ·  TAHOE", ["Slow start, from Jacobson and Karels."], ""), ("AROUND 1990  ·  RENO", ["Adds fast recovery."], ""),
      ("1996  ·  SACK", ["Selective acknowledgements: only the missing pieces are sent again."], "RFC 2018"),
      ("CUBIC", ["Made for fast long-distance links."], "The default in Linux."),
      ("2016  ·  BBR", ["From Google: measures speed and delay instead of waiting for loss."], "Used for Google’s services, including YouTube."),
      ("2022  ·  RFC 9293", ["August 2022: replaces RFC 793 as the TCP standard."], "After 41 years."))


@static
def board_base():
    im = corkboard().copy(); plate(im, 960, 110, [SM("TCP KEEPS CHANGING", CREAM, 10, 30)], 1); return im


def s_board(img, t, T, D):
    img.paste(board_base())
    K = (pop(T, Wd("t1", "tahoe") - .6), pop(T, Wd("t1", "reno") - .5), pop(T, S("t3") + .1), pop(T, S("t4") + .1), pop(T, S("t5") + .1), pop(T, S("t6") + .1))
    for i in range(5):
        if K[i + 1] > 0: string(img, (BP[i][0], BP[i][1] - 150), (BP[i + 1][0], BP[i + 1][1] - 150), K[i + 1], sag=30)
    for i, (h, l, f) in enumerate(BN):
        if K[i] > 0:
            sp = note(h, l, w=530, size=32, foot=f, foot_color=(70, 70, 70), head_size=32)
            place(img, sp, BP[i][0], BP[i][1] - 166 + sp.height / 2, (-2, 1.5, -1.5, 2, -1, 1.5)[i], alpha=K[i])


def bcam(i, z=1.3): return cam(z, z + .05, BP[i][0] - 960, BP[i][1] - 540, BP[i][0] - 960, BP[i][1] - 540)


@static
def sack_base():
    im = backdrop(glow_at=(960, 420)).copy(); p = Pen((0, 0, W, H)); computer(p, 230, 800, 1.1); computer(p, 1690, 800, 1.1); paste(im, p.image())
    plate(im, 230, 850, [SM("SENDER", CREAM, 5, 26)], 1, pad=12); plate(im, 1690, 850, [SM("RECEIVER", CREAM, 5, 26)], 1, pad=12)
    plate(im, 960, 140, [SM("1996  ·  SELECTIVE ACKNOWLEDGEMENTS", AMB, 5, 36)], 1); return im


def s_sack(img, t, T, D):
    img.paste(sack_base()); f3 = ease((t - 2.3) / 1.1)
    for i in range(5):
        x = 560 + i * 200
        if i == 2:
            if f3 < 1: put(img, pkt("3", 150, mark="ghost"), x, 360)
            if f3 > 0: put(img, pkt("3", 150, edge=AMB), *along((420, 720), (x, 360), f3))
        else: put(img, pkt(str(i + 1), 150), x, 360)
    f = ease((t - .5) / 1.4)
    if f > 0: put(img, slip("GOT 1, 2, 4, 5", 420, 84), *along((1380, 580), (620, 580), f), alpha=clamp(f * 8))
    plate(img, 960, 860, [SF("The receiver says exactly which pieces arrived.", 36), SF("Only the missing one is sent again.", 36)], pop(t, 1.6), pad=16)


@static
def y41_desk():
    im = tabletop().copy()
    place(im, paper((("RFC 793", 70, "old"), ("Transmission Control Protocol", 32, "serif-bold"), ("September 1981", 30, "serif-italic")), 500, 560, 6), 480, 640, -4)
    place(im, paper((("RFC 9293", 70, "old"), ("Transmission Control Protocol", 32, "serif-bold"), ("August 2022", 30, "serif-italic")), 500, 560, 6), 1440, 640, 4)
    return im


def s_41(img, t, T, D):
    img.paste(y41_desk()); slam(img, "41 YEARS", t - .25, size=170, y=200)
    arrow(img, (770, 640), (1150, 640), AMB, ease((t - .3) / .6), 10, 30); plate(img, 960, 560, [SM("REPLACED BY", CREAM, 5, 28)], pop(t, .5), pad=14)


# ------------------------------------------------------------------ VI. The Impact
def _icon(p, i, x, y):
    if i == 0:
        p.rbox((x - 70, y - 50, x + 70, y + 50), 8, "#e8dcc0", 4); p.rect((x - 70, y - 50, x + 70, y - 24), "#58c4d6", 4)
        for k in range(3): p.line([(x - 50, y - 4 + k * 18), (x + 50 - k * 26, y - 4 + k * 18)], INKC, 4)
    elif i == 1: p.rect((x - 70, y - 46, x + 70, y + 46), "#e9dfc6", 4); p.line([(x - 68, y - 44), (x, y + 6), (x + 68, y - 44)], OUT, 4)
    elif i == 2:
        p.poly([(x - 72, y - 36), (x - 22, y - 36), (x - 8, y - 52), (x + 72, y - 52), (x + 72, y + 50), (x - 72, y + 50)], "#d8a84a", 4); p.line([(x - 30, y + 6), (x + 30, y + 6)], OUT, 6); p.line([(x + 12, y - 12), (x + 30, y + 6), (x + 12, y + 24)], OUT, 6)
    else:
        p.rbox((x - 72, y - 50, x + 72, y + 50), 8, "#14201c", 4); p.line([(x - 48, y - 18), (x - 26, y), (x - 48, y + 18)], "#7fc96a", 6); p.line([(x - 10, y + 20), (x + 30, y + 20)], "#7fc96a", 6)


USES = (("THE WEB", "HTTP/1.1 · HTTP/2", "web"), ("EMAIL", "SMTP", "email"), ("FILE TRANSFER", "", "file"), ("REMOTE LOGIN", "SSH", "remote"))


@static
def use_tile(i):
    p = Pen((0, 0, 300, 290)); p.rbox((3, 3, 297, 287), 16, (20, 26, 34), 4, (120, 132, 140)); _icon(p, i, 150, 100)
    p.text(150, 200, USES[i][0], 30, "sans-bold", CREAM, "mm", 1)
    if USES[i][1]: p.text(150, 244, USES[i][1], 24, "sans-bold", (150, 176, 188), "mm", 1)
    return p.image()


@static
def slab(label="TCP", w=1320, h=120, color=CYAN, size=76):
    p = Pen((0, 0, w, h)); p.rbox((3, 3, w - 3, h - 3), 16, color, 5); p.inside([(3, 3), (w - 3, 3), (w - 3, h - 3), (3, h - 3)], [([(w * .72, 3), (w - 3, 3), (w - 3, h - 3), (w * .66, h - 3)], shade(color, .8))])
    p.rbox((3, 3, w - 3, h - 3), 16, None, 5); p.text(w / 2, h / 2, label, size, "old", INKC, "mm", 6); return p.image()


def s_runs(img, t, T, D):
    img.paste(backdrop(glow_at=(960, 760)))
    plate(img, 960, 150, [SM("FOR DECADES", AMB, 8, 30), ("MOST OF WHAT PEOPLE DID ON THE INTERNET", 44, "old", CREAM), ("RAN OVER TCP", 44, "old", CYAN)], pop(t, .15), bg=None)
    put(img, slab(), 960, 800)
    for i, x in enumerate((465, 795, 1125, 1455)):
        k = pop(T, Wd("m1", USES[i][2]) - .3); put(img, use_tile(i), x, 560 + (1 - k) * 30, alpha=k)


@static
def tile(label, w=270, h=110, color=(20, 26, 34), edge=(120, 132, 140), ink=CREAM):
    p = Pen((0, 0, w, h)); p.rbox((3, 3, w - 3, h - 3), 14, color, 4, edge); p.text(w / 2, h / 2, label, 30, "sans-bold", ink, "mm", 2); return p.image()


def s_grow(img, t, T, D):
    img.paste(backdrop(glow_at=(960, 540)))
    plate(img, 960, 130, [("ADDED WITHOUT CHANGING TCP", 54, "old", CREAM)], pop(t, .15), bg=None)
    put(img, slab("TCP  ·  UNCHANGED", 1220, 110, CYAN, 54), 1010, 540)
    text(img, 200, 340, "ON TOP", 28, "sans-bold", GREY, "mm", 5); text(img, 200, 740, "UNDERNEATH", 28, "sans-bold", GREY, "mm", 5)
    tu, tp = Wd("m3", "underneath") - .5, Wd("m3", "uses") - .4
    for i, s in enumerate(("ETHERNET", "WI-FI", "FIBRE", "MOBILE")):
        k = pop(T, tu + i * .3); put(img, tile(s, edge=AMB), 545 + i * 310, 740 + (1 - k) * 30, alpha=k)
    for i, s in enumerate(("THE WEB", "EMAIL")): put(img, tile(s), 545 + i * 310, 340)
    for i in range(2):
        k = pop(T, tp + i * .35); put(img, tile("+  NEW USE", edge=GREEN, ink=GREEN), 1165 + i * 310, 340 - (1 - k) * 30, alpha=k)
    plate(img, 960, 890, [IT("new kinds of network underneath; new uses on top, without asking the network", 32, CREAM)], pop(T, tp + .6), bg=None)


# ------------------------------------------------------------------ VII. Still Open
@static
def hol_base():
    im = backdrop("#161216", "#060507", glow_at=(900, 540), glow_c="#3a1a1a").copy(); p = Pen((0, 0, W, H))
    for y in (460, 600): p.line([(180, y), (1540, y)], (110, 130, 142), 5)
    computer(p, 1700, 640, 1.2); paste(im, p.image()); return im


def s_hol(img, t, T, D):
    img.paste(hol_base()); sh = 300 * ease((t - .5) / 1.6); tg = S("o1") + 2.2; th = Wd("o1", "one") - .4
    for n in range(1, 8):
        x = 1240 - (n - 1) * 150 + sh
        if n == 3: put(img, pkt("3", 120, mark="ghost"), x, 530, alpha=pop(T, tg))
        elif n < 3: x = 1240 - (n - 1) * 150 + 520 * ease((t - .5) / 1.8); put(img, pkt(str(n), 120), x, 530, alpha=clamp((1600 - x) / 100))
        else: put(img, pkt(str(n), 120), x + (math.sin(T * 9 + n) * 3 if T > tg else 0), 530)
    kg = ease((T - tg) / .3)
    if kg > 0:
        with Pen((1310, 420, 1350, 640)).on(img) as p: p.line([(1330, 440), (1330, 440 + 180 * kg)], OUT, 16); p.line([(1330, 440), (1330, 440 + 180 * kg)], REDC, 9)
    plate(img, 1700, 380, [SM("DELIVERED: 1, 2", GREEN, 2, 26)], pop(T, tg - .3), pad=12)
    plate(img, 1240, 690, [SM("3 IS LOST", REDC, 3, 28)], pop(T, tg + .2), pad=12); plate(img, 865, 690, [SM("4, 5, 6, 7 MUST WAIT", AMB, 3, 28)], pop(T, th + .4), pad=12)
    plate(img, 960, 170, [SM("TCP DELIVERS EVERY BYTE STRICTLY IN ORDER", CREAM, 4, 32)], pop(t, .2) * (1 - pop(T, th, .25)))
    plate(img, 960, 170, [SM("HEAD-OF-LINE BLOCKING", REDC, 6, 44), SF("one lost packet holds up everything behind it", 38)], pop(T, th + .2))


@static
def box_sprite(kind):
    p = Pen((0, 0, 190, 250)); p.rbox((5, 5, 185, 245), 12, "#4a3a34" if kind == "fw" else "#34404a", 5)
    if kind == "fw":
        for r in range(6):
            y = 28 + r * 36; p.line([(18, y), (172, y)], "#b0563a", 22)
            for c in range(3): x = 40 + c * 52 + (26 if r % 2 else 0); p.line([(x, y - 12), (x, y + 12)], "#4a3a34", 5)
    else:
        for y, d in ((90, 1), (160, -1)): p.line([(40, y), (150, y)], AMB, 8); p.line([(95 + d * 55 - d * 22, y - 18), (95 + d * 55, y), (95 + d * 55 - d * 22, y + 18)], AMB, 8)
    return p.image()


@static
def middle_base():
    im = backdrop(glow_at=(960, 560)).copy(); p = Pen((0, 0, W, H)); p.line([(230, 600), (1690, 600)], OUT, 12); p.line([(230, 600), (1690, 600)], (110, 130, 142), 6)
    computer(p, 200, 670, 1.0); computer(p, 1720, 670, 1.0); paste(im, p.image()); return im


def s_middle(img, t, T, D):
    img.paste(middle_base()); tn = Wd("o2", "expect") - 1.2
    f = (T * .2) % 1; put(img, pkt("TCP", 110), 300 + f * 1320, 600, alpha=clamp(min(f, 1 - f) * 12))
    fn = ease((T - tn) / 1.0)
    if fn > 0:
        x = 300 + fn * 320 + (math.sin(T * 30) * 5 if 1 <= T - tn < 1.5 else 0); put(img, pkt("NEW", 110, color="#f2d08a"), x, 520, alpha=clamp(fn * 6))
        if T - tn > 1: cross(img, x + 50, 470, 24, ease((T - tn - 1) / .3), 9)
    for x, kind in ((760, "fw"), (1160, "nat")): put(img, box_sprite(kind), x, 580)
    plate(img, 760, 760, [SM("FIREWALL", CREAM, 4, 26)], 1, pad=12); plate(img, 1160, 760, [SM("ADDRESS TRANSLATOR", CREAM, 3, 26)], 1, pad=12)
    plate(img, 960, 170, [SM("HARD TO CHANGE", REDC, 8, 46), SF("boxes in the middle expect TCP exactly as it was", 38)], pop(T, Wd("o2", "hard") - .3))
    plate(img, 400, 400, [SM("A CHANGED TCP", AMB, 3, 26), SM("IS STOPPED ON THE WAY", REDC, 3, 26)], pop(T, tn + 1.0), pad=14)


@static
def quic_base():
    im = backdrop(glow_at=(1300, 460)).copy(); p = Pen((0, 0, W, H))
    for i, y in enumerate((250, 390, 530)):
        p.rbox((900, y - 50, 1810, y + 50), 10, "#0e141a", 4, (90, 112, 124)); p.text(880, y, f"STREAM {i + 1}", 24, "sans-bold", (150, 176, 188), "rm", 3)
    paste(im, p.image()); return im


def s_quic(img, t, T, D):
    img.paste(quic_base()); tq = Wd("o3", "quic") - .4; tu = Wd("o3", "udp") - .3; ts = Wd("o3", "separate") - .3
    for y, sp_, o in ((250, 170, 0), (530, 190, .4)):
        for i in range(4): put(img, pkt("", 96), 950 + (T * sp_ + (3 - i) * 215 + o * 200) % 810, y)
    for i, x in enumerate((1700, 1485, 1270, 1055)):
        if i == 1: put(img, pkt("2", 96, mark="ghost"), x, 390)
        else: put(img, pkt(str(i + 1), 96), x + (math.sin(T * 9 + i) * 2.5 if i > 1 else 0), 390)
    big(img, 380, 240, "QUIC", 190, GREEN, pop(T, tq))
    plate(img, 400, 440, [SM("RFC 9000  ·  MAY 2021", CREAM, 4, 34), SF("a new protocol,", 38), SF("not a version of TCP", 38)], pop(T, tq + .4))
    put(img, slab("UDP  ·  a simpler protocol underneath", 920, 84, "#9aa6b4", 34), 1355, 650, alpha=pop(T, tu))
    plate(img, 1355, 790, [SM("SEPARATE STREAMS", CYAN, 5, 32), SF("one loss does not block the others", 34)], pop(T, ts), pad=16)
    plate(img, 400, 760, [SF("But some networks block UDP", 32), IT("(studies found 3% to 5%)", 30, CREAM), SF("so applications still", 32), SF("fall back to TCP.", 32)], pop(T, ts + 1.4), pad=16)


def s_fair(img, t, T, D):
    img.paste(backdrop(glow_at=(960, 540))); sh = .5 + .3 * math.sin(T * 1.5) + .08 * math.sin(T * 4.1); y0, y1 = 400, 680; yb = y0 + (y1 - y0) * sh
    with Pen((280, 380, 1640, 700)).on(img) as p:
        p.rect((300, y0, 1620, yb), AMB, 0); p.rect((300, yb, 1620, y1), CYAN, 0); p.line([(300, yb), (1620, yb)], OUT, 5); p.rbox((300, y0, 1620, y1), 6, None, 6)
        if yb - y0 > 56: p.text(960, (y0 + yb) / 2, "CUBIC", 44, "sans-bold", INKC, "mm", 6)
        if y1 - yb > 56: p.text(960, (yb + y1) / 2, "BBR", 44, "sans-bold", INKC, "mm", 6)
    text(img, 300, 360, "ONE LINK, TWO CONGESTION CONTROLS", 26, "sans-bold", GREY, "lm", 4)
    plate(img, 960, 180, [SM("FAIRNESS", AMB, 8, 46), SF("different congestion controls share a link unevenly", 38)], pop(t, .15))
    plate(img, 960, 830, [IT("studies: not always fair with each other; it depends on conditions", 32, CREAM), SM("AN ACTIVE RESEARCH QUESTION", AMB, 5, 30)], pop(T, Wd("o4", "unevenly") - .6), pad=16)


@static
def phone_base():
    im = street(skyline=True, blur=7, dim=.42).copy(); p = Pen((0, 0, W, H))
    p.poly([(250, 760), (250, 600), (360, 510), (470, 600), (470, 760)], "#3a3442", 5); p.rect((330, 660, 390, 760), "#f2c45a", 4)
    for r in (40, 70, 100): p.arc((360 - r, 470 - r, 360 + r, 470 + r), 215, 325, CYAN, 7)
    tower(p, 1580, 760, 1.5); computer(p, 960, 300, .9); paste(im, p.image())
    plate(im, 360, 810, [SM("WI-FI", CYAN, 5, 28)], 1, pad=12); plate(im, 1580, 810, [SM("MOBILE DATA", AMB, 5, 28)], 1, pad=12); plate(im, 960, 340, [SM("THE OTHER END", CREAM, 4, 24)], 1, pad=10)
    return im


def s_phone(img, t, T, D):
    img.paste(phone_base()); tb = Wd("o5", "changes") - .2; x = lerp(560, 1330, ease((T - S("o5") - .5) / (tb - S("o5") + .4))); y = 640; brk = T >= tb
    a, b = (x, y - 90), (960, 372); n = 14
    with Pen((min(a[0], b[0]) - 20, 350, max(a[0], b[0]) + 20, 570)).on(img) as p:
        if not brk: p.line([a, b], OUT, 11); p.line([a, b], CYAN, 6)
        else:
            for i in range(n):
                if i % 2 == 0 and not 5 <= i <= 8: p.line([along(a, b, i / n), along(a, b, (i + 1) / n)], REDC, 6)
    if brk: cross(img, *along(a, b, .5), 30, ease((T - tb) / .3))
    with Pen((x - 60, y - 100, x + 60, y + 100)).on(img) as p: phone(p, x, y, 1.0, "#3a8fa6")
    plate(img, x, y + 130, [SM("ADDRESS B" if brk else "ADDRESS A", AMB if brk else CYAN, 3, 26)], 1, pad=12)
    plate(img, 1420, 250, [("THE CONNECTION BREAKS", 44, "sans-bold", REDC, 3)], pop(T, Wd("o5", "breaks") - .3), pad=16)
    plate(img, 960, 905, [SM("ONE ANSWER: MULTIPATH TCP  ·  RFC 8684  ·  2020", CREAM, 3, 30)], pop(T, E("o5") + .1), pad=14)


@static
def end_base():
    im = exterior(sky="night", hills=3, trees="none", moon=(1560, 190), stars=130, clouds=1, seed=9).copy(); R = random.Random(12); p = Pen((0, 0, W, H)); pts = [(60 + R.random() * 1800, 760 + R.random() * 250) for _ in range(34)]
    for i, a in enumerate(pts):
        for b in sorted(pts, key=lambda q: math.dist(a, q))[1:3]: p.line([a, b], (40, 110, 126), 2)
    paste(im, p.image())
    for x, y in pts: glow(im, x, y, 46, CYAN, .7)
    return im.point(lambda v: int(v * .8))


def s_end(img, t, T, D):
    img.paste(end_base()); k1 = pop(T, S("e1") + .1, .7); k2 = pop(T, S("e2"), .6)
    plate(img, 960, 170, [SM("1974  —  2026", AMB, 10, 36)], k1, bg=None)
    text(img, 960, 290, "A design more than fifty years old", 66, "serif-italic", CREAM, alpha=k1); text(img, 960, 380, "still carries the load.", 66, "serif-italic", CREAM, alpha=k1)
    big(img, 960, 560, "And it is still unfinished.", 96, CYAN, k2)


SRC = "Sources: Cerf and Kahn (1974); RFC 675, 793, 2018, 8684, 9000, 9293 and 9308; Postel, IEN 2 (1977); Jacobson and Karels (1988); the Computer History Museum; the Internet Society."


def s_sources(img, t, T, D):
    img.paste(backdrop("#0b1218", "#030304")); k = ease(t / .6)
    text(img, 960, 250, "THE LIFE OF TCP", 84, "old", CREAM, alpha=k)
    for i, l in enumerate(wrap(SRC, 36, "serif", 1500)): text(img, 960, 420 + i * 54, l, 36, "serif", CREAM, alpha=ease((t - .3) / .6))
    text(img, 960, 700, "Researched 7 December 2026. The people are drawn as original designs, not likenesses.", 34, "serif-italic", GREY, alpha=ease((t - .6) / .6))


# ------------------------------------------------------------------ the shot list
def C(i): return S(i) - 2.0                                                 # a chapter card ends as its first line begins


SHOTS = [
    shot(0, s_sites, cam="in", grade="night", tag="BERKELEY  ·  1986"),
    shot(S("c2"), s_rate, cam="in", grade="cold"),
    shot(S("c3"), s_tcp, cam="in", grade="neutral"),
    shot(S("c4"), s_question, cam="in", grade="tension"),
    shot(E("c4") + .7, s_title, cam="still", grade="neutral", trans="flash", vig=.4),
    shot(C("p1"), card("I", "The Problem", "wave"), cam="still", grade="card", trans="black"),
    shot(S("p1"), s_packets, cam="right", grade="warm", trans="black", tag="THE EARLY 1970s"),
    shot(S("p2"), s_nets, cam="in", grade="neutral"),
    shot(S("p3"), s_faults, cam="still", grade="neutral"),
    shot(S("p4"), s_gateways, cam="in", grade="neutral"),
    shot(S("p5"), ends("THE IDEA", "PUT THE CLEVERNESS AT THE TWO ENDS"), cam="out", grade="neutral"),
    shot(S("p6"), s_ack, cam="still", grade="neutral"),
    shot(C("i1"), card("II", "The Invention", "bolt"), cam="still", grade="card", trans="black"),
    shot(S("i1"), s_design, cam="in", grade="warm", trans="black"),
    shot(S("i2"), s_paper, cam="left", grade="warm"),
    shot(S("i3"), s_rfc675, cam="right", grade="warm"),
    shot(C("s1"), card("III", "The Struggle", "gear"), cam="still", grade="card", trans="black"),
    shot(S("s1"), s_twojobs, cam="in", grade="neutral", trans="black"),
    shot(S("s2"), s_postel, cam="in", grade="cold"),
    shot(S("s3") - .25, s_postel, cam=cam(1.06, 1.1, 40, 0, 40, 0), grade="cold"),
    shot(S("s4"), s_map, cam=cam(1.0, 1.03), grade="warm", trans="dissolve"),
    shot(S("s6"), s_map, cam=cam(1.03, 1.05), grade="warm"),
    shot(S("s7"), s_split, cam="still", grade="neutral", trans="flash"),
    shot(S("s8"), s_split, cam=cam(1.015, 1.04, 0, 40, 0, 40), grade="neutral", tag="1978"),
    shot(S("s9"), s_split, cam=cam(1.04, 1.02, 0, 0, 0, -20), grade="neutral", tag="1978"),
    shot(S("s10"), s_rfc793, cam="left", grade="warm"),
    shot(S("s11"), s_handshake, cam="in", grade="neutral"),
    shot(S("s12"), s_switch, cam="in", grade="tension"),
    shot(C("x1"), card("IV", "The Crisis and the Fix", "flame"), cam="still", grade="card", trans="black"),
    shot(S("x1"), s_collapse, cam="in", grade="storm", trans="black", tag="BERKELEY  ·  1986"),
    shot(S("x2"), s_jam, cam="in", grade="neutral"),
    shot(S("x3"), s_jam, cam=cam(1.06, 1.1), grade="neutral"),
    shot(S("x4"), s_jk, cam="in", grade="tension"),
    shot(S("x5"), s_valve, cam="still", grade="neutral", trans="flash"),
    shot(S("x6"), s_valve, cam=cam(1.015, 1.03), grade="neutral"),
    shot(C("t1"), card("V", "The Iterations", "star"), cam="still", grade="card", trans="black"),
    shot(S("t1"), s_board, cam=bcam(0, 1.22), grade="warm", trans="black"),
    shot(S("t3"), s_board, cam=bcam(2), grade="warm"),
    shot(Wd("t3", "receiver") - .4, s_sack, cam="in", grade="neutral"),
    shot(S("t4"), s_board, cam=cam(1.12, 1.15, -60, 180, -40, 180), grade="warm"),
    shot(S("t5"), s_board, cam=cam(1.15, 1.12, -40, 180, 0, 180), grade="warm"),
    shot(S("t6"), s_board, cam=cam(1.12, 1.15, 0, 180, 60, 180), grade="warm"),
    shot(Wd("t6", "after") - .5, s_41, cam="in", grade="warm", trans="flash"),
    shot(C("m1"), card("VI", "The Impact", "sun"), cam="still", grade="card", trans="black"),
    shot(S("m1"), s_runs, cam="in", grade="neutral", trans="black"),
    shot(S("m2"), ends("THE CHOICE THAT MATTERED", "A SIMPLE MIDDLE, AND CLEVER ENDS"), cam="in", grade="neutral"),
    shot(S("m3"), s_grow, cam="still", grade="neutral"),
    shot(C("o1"), card("VII", "Still Open", "tower"), cam="still", grade="card", trans="black"),
    shot(S("o1"), s_hol, cam="still", grade="neutral", trans="black"),
    shot(S("o2"), s_middle, cam="in", grade="neutral"),
    shot(S("o3"), s_quic, cam="still", grade="neutral", trans="flash"),
    shot(S("o4"), s_fair, cam="in", grade="neutral"),
    shot(S("o5"), s_phone, cam="in", grade="night"),
    shot(S("e1") - .3, s_end, cam="in", grade="night", trans="dissolve"),
    shot(E("e2") + 1.6, s_sources, cam="still", grade="card", trans="black"),
]

if __name__ == "__main__":
    frame = run_shots(SHOTS, cast=sheet, argv="frame")                     # the engine's frame, then the captions on top of it
    sfkit.run(lambda n: overlay(frame(n), n / FPS), dur=DUR, fps=FPS, size=(W, H), cast=sheet)
