"""Move the Base Stations!: nine boards explaining Gandham, Dawande, Prakash and Venkatesan, "Energy Efficient Schemes for
Wireless Sensor Networks with Multiple Mobile Base Stations", GLOBECOM 2003. Every fact shown is listed in research.md.

Every time comes from the narration (line() and word()), so the drawing follows the script if the words change. There is one
hand, so on each board the drawings come one after another: a call with `at=` waits for its word, a call without follows on."""
import math, random
from wb import *
from sfkit import line, word, DUR
import icons
from cast import *


def at(w, line_no=None, shift=0.0, nth=0):
    """When the narration says this word (in this line), moved by `shift` seconds."""
    return word(w, nth, line_no) + shift


def nodes(b, pts, r=22, color=None, at=None, dur=None, width=None):
    """Several sensors as plain circles, one drawing."""
    with b.group(at, dur) as g:
        for p in pts: b.circle(p, r, color=color, width=width)
    return g


def ends(p, q, r=22, gap=8):
    """The two ends of a link between circles at p and q, clear of both circles."""
    dx, dy = q[0] - p[0], q[1] - p[1]; L = math.hypot(dx, dy); ux, uy = dx / L, dy / L
    return (p[0] + ux * (r + gap), p[1] + uy * (r + gap)), (q[0] - ux * (r + gap), q[1] - uy * (r + gap))


def scatter(n, box, seed, apart):
    """n points inside box (x0, y0, x1, y1), no two closer than `apart`: always the same for one seed."""
    rnd = random.Random(seed); out = []
    while len(out) < n:
        p = (rnd.uniform(box[0], box[2]), rnd.uniform(box[1], box[3]))
        if all(math.hypot(p[0] - q[0], p[1] - q[1]) >= apart for q in out): out.append(p)
    return out


def edge_sites(box, n, seed):
    """n feasible sites spread round the edge of a square field (a little uneven, as if placed at random)."""
    x0, y0, x1, y1 = box; w, h = x1 - x0, y1 - y0; per = 2 * (w + h); rnd = random.Random(seed); out = []
    for i in range(n):
        d = ((i + 0.5 + rnd.uniform(-.28, .28)) / n * per) % per
        if d < w: out.append((x0 + d, y0))
        elif d < w + h: out.append((x1, y0 + d - w))
        elif d < 2 * w + h: out.append((x1 - (d - w - h), y1))
        else: out.append((x0, y1 - (d - 2 * w - h)))
    return out


def sites(b, pts, s=13, at=None, dur=None):
    with b.group(at, dur) as g:
        for x, y in pts: b.rect(x - s, y - s, x + s, y + s, color=BLUE, width=4)
    return g


# ============================================================ board 1: the title and the hook (lines 0 and 1)
b1 = Board(seed=11)
t = b1.text("Move the Base Stations!", (960, 170), 108, align="c", at=0.2, dur=1.45)
b1.underline(t, color=RED, dur=.2)
b1.text("How a sensor network can live longer", (960, 292), 58, color=BLUE, align="c", dur=.95)
S1 = (250, 640); NEAR = [(480, 540), (490, 740)]; FAR = [(700, 450), (720, 640), (700, 830), (920, 540), (930, 740)]
nodes(b1, NEAR + FAR, dur=.8)
b1.put(station, S1, 210, dur=.6)
with b1.group(dur=.6):
    for p, q in ((FAR[0], NEAR[0]), (FAR[1], NEAR[0]), (FAR[1], NEAR[1]), (FAR[2], NEAR[1]), (FAR[3], FAR[0]), (FAR[3], FAR[1]), (FAR[4], FAR[1]), (FAR[4], FAR[2])):
        b1.line(*ends(p, q), color=GREY, width=3)
    for p in NEAR: b1.line(*ends(p, (S1[0] + 60, S1[1] + 20), gap=10), color=GREY, width=3)
with b1.group(dur=.4):
    for x, y in NEAR: b1.cross((x - 26, y - 26, x + 26, y + 26), color=RED, width=8)
b1.text("die first", (470, 440), 52, color=RED, align="c", dur=.5)
b1.text("Gandham, Dawande, Prakash and Venkatesan", (960, 950), 42, align="c", at=line(1) + .05, dur=1.05)
b1.text("University of Texas at Dallas - GLOBECOM 2003", (960, 1012), 42, color=GREY, align="c", dur=.95)
b1.put(mobile, (1500, 600), 270, at=at("what", 1, -.1), dur=.8)
b1.arrow((1290, 780), (1710, 780), color=RED, both=True, dur=.35)
b1.text("?", (1700, 520), 150, color=RED, dur=.2)
b1.text("keep moving?", (1500, 870), 58, color=RED, align="c", at=at("kept", 1, -.1), dur=.6)

# ============================================================ board 2: why the nearest sensors die first (lines 2 to 5)
b2 = Board(start=b1.wipe(at=line(2) - .95), seed=12)
b2.put(sensor, (240, 330), 270, at=line(2) + .05, dur=.9)
b2.put(icons.battery, (520, 320), 170, at=at("battery", 2, -.35), dur=.55, charge=1, fill=HI_PINK)
b2.text("small battery", (520, 430), 46, align="c", dur=.5)
b2.put(waves, (240, 217), 280, at=at("radio", 2, -.45), dur=.4)
b2.text("short-range radio", (330, 560), 46, color=BLUE, align="c", dur=.6)
A, B, C, D, E, F1, F2 = (840, 290), (800, 560), (840, 830), (1070, 420), (1070, 700), (1330, 440), (1330, 690); S2 = (1660, 560); R2 = 26
nodes(b2, [A, B, C, D, E, F1, F2], r=R2, at=line(3) + .0, dur=.9)
with b2.group(at=at("hop", 3, -.15), dur=1.0):
    for p, q in ((A, D), (B, D), (C, E), (D, F1), (E, F2)): b2.arrow(*ends(p, q, R2), color=BLUE, width=4)
b2.put(station, S2, 230, at=at("reach", 3, -.2), dur=.7)
with b2.group(dur=.4):
    b2.arrow(*ends(F1, (1590, 540), R2, 12), color=BLUE, width=4); b2.arrow(*ends(F2, (1590, 600), R2, 12), color=BLUE, width=4)
with b2.group(at=at("one", 4, -.2), dur=.5):
    b2.circle(F1, 46, color=RED); b2.circle(F2, 46, color=RED)
b2.text("one hop away", (1330, 320), 48, color=RED, align="c", dur=.6)
with b2.group(at=at("forward", 4, -.2), dur=.5):
    b2.arrow((1384, 432), (1568, 508), color=RED, width=9); b2.arrow((1384, 706), (1568, 634), color=RED, width=9)
b2.text("everyone's messages", (1400, 880), 50, align="c", at=at("everyone", 4, -.1), dur=.8)
b2.text("+ their own", (1400, 950), 50, align="c", at=at("own", 4, -.4), dur=.5)
with b2.group(at=at("drain", 5, -.15), dur=.5):
    for x, y in (F1, F2): b2.cross((x - 30, y - 30, x + 30, y + 30), color=RED, width=9)
co = b2.text("network cut off", (350, 800), 66, color=RED, align="c", at=at("rest", 5, -.1), dur=.9)
b2.highlight(co, dur=.3)

# ============================================================ board 3: the idea (lines 6 to 9)
b3 = Board(start=line(6) - .72, enter="slide", seed=13)
h3 = b3.text("Two changes", (960, 150), 84, align="c", dur=.9)
b3.underline(h3, color=BLUE, dur=.2)
b3.text("1", (120, 300), 72, color=RED, at=line(7) + .0, dur=.15)
b3.text("several base stations", (190, 300), 54, dur=.9)
FC = (500, 650); INS = [(400, 560), (520, 520), (610, 600), (380, 690), (500, 660), (640, 720), (450, 790), (570, 800)]
b3.circle(FC, 215, at=at("several", 7, .2), dur=.5)
with b3.group(dur=.5):
    for p in INS: b3.circle(p, 13)
b3.put(station, (170, 650), 150, dur=.4)
b3.put(station, (830, 650), 150, dur=.4)
with b3.group(at=at("hops", 7, -.5), dur=.5):
    b3.arrow((626, 618), (700, 640), color=GREEN, width=5); b3.arrow((715, 646), (768, 654), color=GREEN, width=5)
b3.text("fewer hops", (500, 950), 54, color=GREEN, align="c", at=at("fewer", 7, -.35), dur=.6)
b3.text("2", (1060, 300), 72, color=RED, at=line(8) + .0, dur=.15)
b3.put(mobile, (1430, 480), 290, at=at("mount", 8, -.1), dur=.7)
b3.text("remote-controlled vehicles", (1130, 300), 48, dur=1.0)
b3.line((1210, 628), (1650, 628), dur=.15)
TX = (1060, 1300, 1540, 1780); TY = 860
with b3.group(at=at("time", 9, .0), dur=.6):
    b3.arrow((1020, TY), (1840, TY))
    for x in TX: b3.line((x, TY - 22), (x, TY + 22))
with b3.group(at=at("rounds", 9, -.3), dur=.9):
    for i in range(3): b3.text("round %d" % (i + 1), (TX[i] + 120, TY + 80), 42, align="c")
with b3.group(at=at("start", 9, -.2), dur=.6):
    for x in TX[:3]: b3.arrow((x, TY - 96), (x, TY - 32), color=RED, width=6)
with b3.group(at=at("base", 9, -.2), dur=.8):
    for x in TX[:3]: b3.text("move", (x, TY - 110), 42, color=RED, align="c")

# ============================================================ board 4: choosing the sites (lines 10 to 13)
b4 = Board(start=b3.wipe(at=line(10) - .95), seed=14)
b4.text("Where should they go?", (960, 150), 80, align="c", at=line(10) + .05, dur=1.1)
F4 = (170, 280, 670, 780); SITES4 = edge_sites(F4, 10, 4)
b4.rect(*F4, at=at("only", 10, -.5), dur=.5)
with b4.group(dur=.5):
    for p in scatter(11, (220, 330, 620, 730), 41, 95): b4.circle(p, 13)
sites(b4, SITES4, at=at("spots", 10, -.3), dur=.9)
fs = b4.text("feasible sites", (420, 890), 56, color=BLUE, align="c", at=at("feasible", 10, -.25), dur=.7)
b4.underline(fs, color=BLUE, dur=.2)
b4.put(icons.monitor, (960, 400), 250, at=line(11) + .0, dur=.7)
with b4.group(at=at("picks", 11, -.1), dur=.5):
    for i in (1, 4, 8): b4.circle(SITES4[i], 32, color=RED)
b4.text("integer linear\nprogram", (1150, 370), 60, color=BLUE, at=at("integer", 11, -.3), dur=1.2)
b4.text("each site: 1 or 0", (1150, 540), 44, color=GREY, dur=.6)
b4.text("A  least total energy", (800, 690), 56, at=at("total", 12, -.5), dur=1.0)
mm = b4.text("B  min-max", (800, 810), 72, color=RED, at=at("minmax", 13, -.35), dur=.7)
b4.highlight(mm, dur=.25)
b4.bars((1500, 960), [90, 130, 235, 110], bar=55, gap=25, at=at("hardestworking", 13, -.5), dur=.9)
b4.arrow((1712, 610), (1712, 708), color=RED, width=8, dur=.25)
b4.text("each bar: one sensor's energy.\nKeep the tallest one low.", (800, 910), 42, at=at("spend", 13, -.1), dur=1.4)

# ============================================================ board 5: the counters, with the paper's own example (lines 14 to 18)
b5 = Board(start=line(14) - .72, enter="slide", seed=15)
b5.text("Routing by counters", (960, 150), 80, align="c", dur=1.0)
NA = (500, 580); ROWS = (350, 580, 810)
with b5.at((110, 0)):                         # the whole example, moved right to sit under the heading
    b5.circle(NA, 88, at=at("messages", 14, -.3), dur=.45)
    b5.text("A", (NA[0], NA[1] + 34), 96, align="c", dur=.2)
    with b5.group(at=at("each", 14, .1), dur=.8):
        b5.arrow((583, 520), (940, ROWS[0]), color=BLUE); b5.arrow((600, 580), (940, ROWS[1]), color=BLUE); b5.arrow((583, 640), (940, ROWS[2]), color=BLUE)
    with b5.group(at=at("link", 14, -.2), dur=.5):
        b5.text("link l", (690, 395), 44, color=BLUE); b5.text("link m", (700, 560), 44, color=BLUE); b5.text("link n", (590, 775), 44, color=BLUE)
    CNT = []
    with b5.group(at=at("counter", 15, -.4), dur=1.5):
        for v, y in zip(("200", "500", "449"), ROWS):
            r = b5.text(v, (980, y + 25), 72); b5.box(r, color=INK, pad=16); CNT.append(r)
    b5.text("counters", (1050, 250), 46, color=BLUE, align="c", dur=.45)
    b5.text("links taken in turn: l, m, n, l ...", (500, 960), 44, color=BLUE, align="c", at=at("turn", 15, -.6), dur=1.0)
    b5.text("250", (170, 570), 84, align="c", at=at("250", 16, -.3), dur=.4)
    b5.text("packets", (170, 640), 46, align="c", dur=.4)
    b5.arrow((290, 580), (396, 580), dur=.2)
    b5.ring(CNT[0], color=RED, at=at("first", 16, .0), dur=.35, pad=26)
    b5.text("- 200", (1220, ROWS[0] + 25), 68, at=at("200", 17, -.2), dur=.5)
    z = b5.text("= 0", (1470, ROWS[0] + 25), 76, color=RED, at=at("zero", 17, -.4), dur=.35)
    b5.text("- 50", (1220, ROWS[1] + 25), 68, at=at("50", 18, -.2), dur=.45)
    b5.text("200 + 50 = 250 sent", (1400, 960), 50, color=GREEN, align="c", at=at("next", 18, -.2), dur=.9)
    f = b5.text("= 450", (1470, ROWS[1] + 25), 76, color=RED, at=at("450", 18, -.35), dur=.45)
    b5.underline(f, color=RED, dur=.15)

# ============================================================ board 6: the simulation and the five schemes (lines 19 to 22)
b6 = Board(start=b5.wipe(at=line(19) - .95), seed=16)
F6 = (150, 290, 630, 770)
b6.rect(*F6, at=line(19) + .1, dur=.6)
b6.text("30 sensors", (390, 230), 52, align="c", at=at("30", 19, -.3), dur=.5)
with b6.group(dur=1.0):
    for p in scatter(30, (185, 325, 595, 735), 6, 58): b6.dot(p, 8)
b6.arrow((150, 822), (630, 822), both=True, color=GREY, width=4, at=at("meters", 19, -.5), dur=.3)
b6.text("30 m × 30 m", (390, 885), 46, align="c", dur=.6)
sites(b6, edge_sites(F6, 20, 9), s=11, at=at("20", 19, -.4), dur=1.0)
b6.text("20 feasible sites", (390, 965), 46, color=BLUE, align="c", dur=.6)
b6.text("each sensor starts with 0.5 J; radio range 10 m", (1270, 930), 44, color=GREY, align="c", dur=1.2)
h6 = b6.text("Five schemes", (1270, 190), 76, align="c", at=at("five", 20, -.3), dur=.7)
b6.underline(h6, color=BLUE, dur=.2)
SX = 790
b6.text("1  one fixed base station", (SX, 330), 50, at=at("one", 21, -.1), dur=.9)
b6.text("2  three fixed", (SX, 440), 50, at=word("three", 0, 21) - .1, dur=.6)
b6.text("3  three, moved at random", (SX, 550), 50, at=word("three", 1, 21) - .1, dur=.9)
b6.text("4  three, least total energy", (SX, 660), 50, at=word("three", 0, 22) - .1, dur=1.0)
s5 = b6.text("5  three, min-max + counters", (SX, 770), 50, color=RED, at=word("three", 1, 22) - .1, dur=1.1)
b6.box(s5, color=RED, dur=.35, pad=16)

# ============================================================ board 7: what the simulation showed (lines 23 to 25)
b7 = Board(start=line(23) - .72, enter="slide", seed=17)
b7.text("What the simulation showed", (960, 150), 72, align="c", dur=.8)
b7.axes((170, 860), 470, 580, ylabel="rounds until first sensor dies", size=38, dur=.55)
b7.bars((190, 860), [130], bar=120, gap=50, dur=.35)
b7.text("1 to 4", (300, 920), 46, align="c", dur=.25)
b7.bars((360, 860), [450], bar=120, gap=50, colors=(HI_GREEN,), dur=.6)
b7.text("5", (470, 925), 60, color=GREEN, align="c", dur=.15)
b7.text("significantly\nlonger", (640, 520), 52, color=GREEN, dur=.8)
b7.text("(a sketch, not to scale)", (400, 1000), 36, color=GREY, align="c", dur=.5)
with b7.group(at=at("network", 24, .0), dur=.9):
    for x in (1180, 1360, 1540): b7.put(icons.envelope, (x, 330), 130)
b7.put(icons.check, (1720, 325), 110, at=at("delivered", 24, -.2), dur=.2)
b7.text("every message delivered", (1450, 470), 50, color=GREEN, align="c", at=at("every", 24, -.2), dur=.9)
fr = b7.text("fair shares", (1450, 630), 64, color=BLUE, align="c", at=at("fairness", 25, -.3), dur=.6)
b7.underline(fr, color=BLUE, dur=.2)
with b7.group(at=at("shared", 25, -.4), dur=1.3):
    for i in range(5): b7.put(icons.battery, (1210 + 120 * i, 760), 105, charge=2)
b7.text("no sensor drained early", (1450, 900), 50, align="c", at=at("no", 25, -.2), dur=.9)

# ============================================================ board 8: the limits (lines 26 to 30)
b8 = Board(start=b7.wipe(at=line(26) - .95), seed=18)
h8 = b8.text("But there are limits", (960, 150), 84, color=RED, align="c", at=line(26) + .0, dur=.85)
b8.underline(h8, color=RED, dur=.2)
S8 = (360, 330); N8 = [(190, 500), (360, 540), (530, 500)]
b8.put(station, S8, 160, at=line(27) + .0, dur=.5)
nodes(b8, N8, r=26, dur=.4)
with b8.group(dur=.3):
    for p in N8: b8.line(*ends(p, (S8[0], S8[1] + 40), 26, 26), color=GREY, width=3)
b8.cross((160, 470, 220, 530), color=RED, width=8, at=at("dies", 27, -.25), dur=.25)
with b8.group(at=at("others", 27, .2), dur=.4):
    b8.cross((330, 510, 390, 570), color=RED, width=8); b8.cross((500, 470, 560, 530), color=RED, width=8)
b8.text("they die together", (360, 660), 48, color=RED, align="c", at=at("soon", 27, -.4), dur=.7)
b8.text("scheme 4: more\nmessages in total", (360, 790), 48, color=BLUE, align="c", at=at("four", 28, -.4), dur=1.3)
b8.axes((740, 720), 440, 400, xlabel="base stations", ylabel="lifetime", size=40, at=line(29) + .0, dur=.6)
b8.plot([(752, 660), (800, 520), (860, 440), (940, 425), (1050, 425), (1150, 425)], at=at("helps", 29, -.1), dur=.6)
b8.text("no more gain", (1030, 500), 42, color=RED, align="c", at=at("point", 29, -.5), dur=.6)
b8.axes((1320, 720), 460, 400, xlabel="radio range", ylabel="lifetime", size=40, at=line(30) + .0, dur=.6)
b8.plot([(1332, 712), (1385, 710), (1425, 620), (1480, 460), (1530, 410), (1590, 470), (1670, 590), (1765, 660)], at=at("sweet", 30, -.2), dur=.8)
b8.text("100 sensors", (1550, 860), 44, color=GREY, align="c", at=at("100", 30, -.2), dur=.55)
b8.dot((1530, 410), 10, color=RED, at=at("longest", 30, -.1), dur=.1)
pk = b8.text("about 45 m", (1680, 380), 50, color=RED, align="c", at=at("45", 30, -.35), dur=.6)
b8.underline(pk, color=RED, dur=.2)

# ============================================================ board 9: the conclusion (lines 31 to 33)
b9 = Board(start=line(31) - .72, enter="slide", seed=19)
b9.text("The authors conclude:", (960, 140), 58, color=GREY, align="c", dur=.8)
b9.text("plan energy use rigorously", (960, 260), 68, color=BLUE, align="c", at=at("planning", 31, -.3), dur=1.1)
b9.arrow((960, 290), (960, 356), dur=.25)
sg = b9.text("a significant increase in network lifetime", (960, 440), 62, color=GREEN, align="c", at=at("significant", 31, -.5), dur=1.5)
b9.highlight(sg, color=HI_GREEN, dur=.3)
F9 = (150, 560, 650, 840)
b9.rect(*F9, at=line(32) + .1, dur=.5)
with b9.group(dur=.6):
    for p in scatter(18, (180, 590, 620, 810), 12, 62): b9.dot(p, 7)
with b9.group(at=at("splitting", 32, -.2), dur=.5):
    b9.dashed((400, 545), (400, 855), color=RED); b9.dashed((135, 700), (665, 700), color=RED)
b9.text("very large fields: split into parts", (400, 920), 42, align="c", at=at("parts", 32, -.7), dur=.9)
b9.put(mobile, (1300, 620), 200, at=at("never", 33, -.1), dur=.8)
b9.arrow((1130, 740), (1470, 740), color=RED, both=True, dur=.3)
mv = b9.text("Move the base stations!", (1300, 850), 80, color=RED, align="c", at=at("move", 33, -.4), dur=1.2)
b9.highlight(mv, dur=.35)
b9.text("Gandham, Dawande, Prakash and Venkatesan", (1300, 945), 38, color=GREY, align="c", dur=1.0)
b9.text("GLOBECOM 2003, pages 377-381", (1300, 1005), 38, color=GREY, align="c", dur=.7)

BOARDS = [b1, b2, b3, b4, b5, b6, b7, b8, b9]

if __name__ == "__main__":
    run_film(BOARDS, cast=sheet)
