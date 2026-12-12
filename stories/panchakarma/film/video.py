"""Panchakarma: the life story of Ayurveda's five-procedure cleansing therapy. One draw function per shot; every start comes from
the narration (S, E, Wd in kit.py look a line up by its id in script.json). Every claim, date, number and study on screen is from
research.md: change the two together. Traditional claims are worded as what Ayurveda holds; studies carry their size and limits.
Anita, the vaidya, the therapist and the doctor are invented; the pictures are sketches of an idea and show nothing graphic.
Nothing here is medical advice, and the film says so at the start and at the end."""
import da2
from da2 import *
import sfkit
from sfkit import DUR
from cast import *
from kit import *

# ------------------------------------------------------------------ the map: a sketch of South Asia's coast, cut off at the top
def LL(lon, lat): return (320 + (lon - 66) * 38, (32 - lat) * 38)
COAST = [(58, 33), (58, 25.4), (62, 25.2), (64.5, 25.3), (66.7, 24.8), (67.5, 23.9), (68.5, 23.6), (68.9, 22.3), (70.3, 20.9), (71.4, 20.9), (72.2, 21.7), (72.7, 21.1), (72.8, 19.0), (73.3, 16.0),
         (74.1, 14.8), (74.8, 12.9), (75.8, 11.2), (76.3, 9.9), (77.0, 8.4), (77.55, 8.08), (78.2, 8.9), (79.2, 9.3), (79.9, 10.3), (79.8, 11.8), (80.3, 13.1), (80.1, 15.0), (81.2, 16.3), (82.3, 17.0),
         (83.4, 17.8), (85.0, 19.3), (86.5, 20.2), (87.0, 21.4), (88.2, 21.7), (89.5, 21.8), (90.5, 22.5), (91.8, 22.3), (92.3, 20.5), (94.3, 18.0), (94.4, 16.0), (95.4, 15.8), (97.6, 16.6), (98.6, 13), (98.4, 9), (110, 9), (110, 33)]
LANKA = [(79.9, 9.7), (80.6, 9.2), (81.3, 8.4), (81.9, 7.2), (81.6, 6.4), (80.6, 5.95), (80.0, 6.4), (79.8, 7.6)]
KERALA = [(74.9, 12.75), (75.8, 11.2), (76.3, 9.9), (77.0, 8.4), (77.2, 8.3), (77.4, 8.9), (77.2, 9.6), (77.3, 10.3), (76.8, 10.7), (76.6, 11.5), (76.2, 11.95), (75.5, 12.3), (75.3, 12.7)]
JAMNAGAR, DELHI, KOCHI = LL(70.06, 22.47), LL(77.2, 28.6), LL(76.3, 9.95)


@static
def india_map(kerala=True, dim=1.0, blur=0):
    im = map_base(lands=[], seas=[("ARABIAN SEA", 330, 640, 34), ("BAY OF BENGAL", 1130, 560, 30)], compass=(1470, 800)).copy()
    im = ImageChops.multiply(im, Image.new("RGB", im.size, (176, 200, 214))); p = Pen((0, 0, W, H))
    for L in ([LL(*q) for q in COAST], [LL(*q) for q in LANKA]): pts = smooth(L, 5); p.poly(pts, (216, 192, 138), 0); p.poly(pts, None, 4, (74, 52, 30))
    if kerala: p.poly([LL(*q) for q in KERALA], "#6fa85a", 3.5)
    pen_to(im, p); return da2._finish(im, blur, dim)


da2.GRAIN = 1.0
WARMB, DEEPB, GREENB, BLUEB = ("#3a2a20", "#140d0a"), ("#33221c", "#0e0807"), ("#26342c", "#0b100d"), ("#262c38", "#0c0d12")
SAND = (214, 206, 190)


def card(numeral, title, emblem):
    def s_card(img, t, T, D): chapter_card(img, t, D, numeral, title, emblem, fade=.35)
    return s_card


def C(i): return S(i) - 1.9                                                 # a chapter card ends as its first line begins
def at(i, w, nth=0, lead=.25): return Wd(i, w, nth) - lead                  # a little before a word
def head(img, s, color=AMB, y=96, size=36, x=960, k=1.0): plate(img, x, y, [SM(s, color, 6, size)], k, pad=14)
def src(img, s, k=1.0, x=960, y=922): small(img, s, k, y, x, 26)


@static
def clinic(blur=0, dim=1.0, dark=0.0):
    return room(wall="#c8a06a", pattern="planks", floor="#7a4a2a", rug="#8a3a2e", window=("day", 1500), props=[("shelf", 420, {"y": 380}), ("cabinet", 300), ("oil_lamp", 1150, {"y": 560}), ("picture", 900, {"y": 300})], blur=blur, dim=dim, dark=dark)


@static
def study(blur=0, dim=1.0):
    return room(wall="#7a5638", pattern="fleur", floor="#5a3a22", rug="#7a2a22", window=("dusk", 1480), props=[("bookshelf", 420), ("desk", 1020), ("oil_lamp", 1040, {"y": 600}), ("chest", 1650)], dark=.25, blur=blur, dim=dim)


@static
def office(blur=0, dim=1.0):
    return room(wall="#a8c0b0", pattern="stripes", wainscot="#7a9a8a", floor="#8a6a4a", rug="#4a7a8a", window=("day", 520), props=[("cabinet", 1500), ("desk", 1180), ("picture", 860, {"y": 330}), ("chair", 300)], blur=blur, dim=dim)


@static
def picto(color=AMB, s=1.0):
    p = Pen((0, 0, 40 * s, 64 * s)); c = rgb(color) if isinstance(color, str) else color
    p.rbox((6 * s, 26 * s, 34 * s, 62 * s), 9 * s, c, 2.5 * s); p.ell((9 * s, 3 * s, 31 * s, 25 * s), c, 2.5 * s); return p.image()


def people(img, x0, y0, n, cols, color, T, t0, dt=.02, s=1.0, dx=44, dy=70):
    """n little figures in rows of `cols`, arriving one after another from t0."""
    sp = picto(color, s)
    for i in range(n):
        k = clamp((T - t0 - i * dt) / .25)
        if k > 0: put(img, sp, x0 + (i % cols) * dx * s, y0 + (i // cols) * dy * s, alpha=k)


# ------------------------------------------------------------------ the title, the opening, the notice
@static
def title_base():
    im = soft("#40281c", "#150c08", glow_at=(960, 430), glow_c="#c0783a", glow_r=900, glow_k=.9).copy(); p = Pen((0, 0, W, 330))
    for i, x in enumerate((560, 760, 960, 1160, 1360)):
        (lota if i % 2 == 0 else bowl)(p, x, 226 if i % 2 == 0 else 222, .78 if i % 2 == 0 else .8, (BRASS, COPPER, BRASS, COPPER, CLAY)[i])
    sprig(p, 440, 238, .8, -18); sprig(p, 1480, 238, .8, 18); pen_to(im, p); return im


def s_title(img, t, T, D):
    img.paste(title_base()); k = ease(t / .35)
    big(img, 960, 470, "PANCHAKARMA", 172, CREAM, k)
    plate(img, 960, 640, [SM("THE FIVE ACTIONS OF AYURVEDA", AMB, 8, 44)], pop(t, .3), bg=None)
    plate(img, 960, 770, [IT("Two thousand years of tradition. What do we really know?", 62, CREAM)], pop(t, .6), bg=None)
    plate(img, 960, 900, [SM("GENERAL INFORMATION, NOT MEDICAL ADVICE", GREY, 4, 26)], pop(t, 1.2), pad=12)
    if T > at("o1", "word"): plate(img, 960, 322, [("pancha = five  ·  karma = action", 38, "serif-italic", SAND)], pop(T, at("o1", "word")), pad=8, bg=None)


def bed_scene(img, T, x=760, y=640, w=820, dh=False, flow=1.0, hands=False, dim=1.0, blur=0):
    """The treatment room: the wooden table, someone resting under a sheet, and what the shot needs."""
    img.paste(clinic(blur=blur, dim=dim))
    with Pen((x - w / 2 - 60, 0, x + w / 2 + 320, y + 240)).on(img) as p:
        table(p, x, y, w, 1.1); resting(p, x - 20, y, w * .8, 1.15)
        if dh: dhara(p, x + w * .31, y - 344, .78, T, flow * 1.22)
        if hands:
            a = math.sin(T * 2.2) * 26
            hand(p, x - 120 + a, y - 78, 1.0, -8, arm=900); hand(p, x + 40 - a, y - 84, 1.0, 10, flip=-1, arm=900)


def s_open(img, t, T, D):
    bed_scene(img, T, dh=True, flow=clamp(t / 1.2)); chibi(img, THERAPIST, 1560, 920, h=520, T=T, face=-1, expr="smile", arms="hold")
    with Pen((120, 640, 420, 940)).on(img) as p: kindi(p, 230, 920, 1.0); bowl(p, 350, 925, .6, COPPER)
    plate(img, 520, 150, [SM("AYURVEDA", AMB, 10, 50), IT("India’s traditional medicine", 36, CREAM)], pop(T, at("o2", "ayurvayda")), pad=18)
    plate(img, 1480, 250, [SM("DESCRIBED FOR SOME", GREY, 5, 26), ("2,000 YEARS", 70, "sans-bold", CREAM, 3)], pop(T, at("o2", "described")), pad=18)


def s_ask(img, t, T, D):
    img.paste(clinic(blur=8, dim=.68)); bust(img, ANITA, 560, 1090, h=800, T=T, face=1, expr="neutral", light=-1)
    plate(img, 1360, 330, [SF("What is it?", 70)], pop(T, at("o3", "what")), pad=22)
    plate(img, 1360, 600, [("What do we really know", 56, "serif-bold", AMB), ("about what it does?", 56, "serif-bold", AMB)], pop(T, at("o3", "really")), pad=24, border=rgb(AMB))


def s_notice(img, t, T, D):
    img.paste(office(blur=8, dim=.62)); bust(img, DOCTOR, 500, 1090, h=780, T=T, face=1, expr="smile", light=-1)
    plate(img, 1330, 330, [SM("BEFORE WE BEGIN", TEAL, 8, 30), ("General information,", 62, "serif-bold", CREAM), ("not medical advice.", 62, "serif-bold", CREAM)], pop(T, S("o4") - .1), pad=26)
    plate(img, 1330, 660, [("For your own health,", 46, "serif-bold", AMB), ("talk to your own doctor.", 46, "serif-bold", AMB)], pop(T, at("o4", "not")), pad=22, border=rgb(AMB))


# ------------------------------------------------------------------ I. The Old Books
@static
def books_base():
    im = tabletop(kind="wood").copy(); glow(im, 960, 420, 900, "#ffcf8a", .45); return im


def s_books(img, t, T, D):
    img.paste(books_base())
    for i, (nm, x, y, r) in enumerate((("CHARAKA SAMHITA", 520, 330, -5), ("SUSHRUTA SAMHITA", 1380, 420, 4), ("ASHTANGA HRIDAYA", 640, 740, -2))):
        place(img, manuscript(nm, 640), x, y - (1 - pop(t, .2 + i * .7)) * 16, r, alpha=pop(t, .2 + i * .7))
    plate(img, 1420, 820, [SM("THE THREE GREAT CLASSICS", AMB, 6, 36), IT("Sketches: no real manuscript is copied", 28, SAND)], pop(T, at("a1", "three")), pad=16)


TX0, TX1, Y0 = 250, 1690, 300
def tx(year): return TX0 + (year + 500) * (TX1 - TX0) / 1300


@static
def time_base():
    im = soft(*DEEPB, glow_at=(960, 520), glow_c="#8a5a3a").copy(); p = Pen((0, 0, W, H)); p.line([(TX0, Y0), (TX1, Y0)], SAND, 4)
    for y in range(-400, 801, 200):
        p.line([(tx(y), Y0 - 14), (tx(y), Y0 + 14)], SAND, 4); p.line([(tx(y), Y0 + 20), (tx(y), 860)], (70, 58, 50), 1.5)
        p.text(tx(y), Y0 - 44, f"{-y} BCE" if y < 0 else ("1 CE" if y == 0 else f"{y} CE"), 28, "sans-bold", SAND)
    pen_to(im, p); return im


def bar(img, y, a, b, color, k, label, sub, fuzzy=0, sub2=""):
    if k <= .01: return
    x0, x1 = tx(a), tx(a) + (tx(b) - tx(a)) * ease(k)
    with Pen((x0 - 80, y - 34, x1 + 20, y + 34)).on(img) as p:
        if fuzzy:
            for j in range(4): p.rbox((x0 - 70 + j * 18, y - 22, x0 - 58 + j * 18, y + 22), 5, rgb(color) + (60 + j * 40,), 0)
        p.rbox((x0, y - 26, max(x0 + 30, x1), y + 26), 10, color, 4)
    text(img, tx(a) - (90 if fuzzy else 14), y - 64, label, 38, "sans-bold", CREAM, "lm", 3, alpha=clamp(k * 2)); text(img, tx(a) - (90 if fuzzy else 14), y + 62, sub, 30, "serif-italic", SAND, "lm", alpha=clamp(k * 2))
    if sub2: text(img, tx(a) - (90 if fuzzy else 14), y + 100, sub2, 30, "serif-italic", SAND, "lm", alpha=clamp(k * 2))


def s_time(img, t, T, D):
    t = T - S("a2") + .2; img.paste(time_base()); head(img, "WHEN WERE THEY WRITTEN?  SCHOLARS GIVE RANGES", CREAM, 110, 34)
    k1 = clamp((T - at("a2", "between")) / 2.5); bar(img, 440, -400, 200, AMB, k1, "CHARAKA SAMHITA", "4th century BCE to 2nd century CE; completed by a later editor, Dridhabala (about 4th to 6th century CE)")
    k2 = clamp((T - at("a3", "layers")) / 2.0); bar(img, 640, -200, 500, TEAL, k2, "SUSHRUTA SAMHITA", "in layers, from the last centuries BCE to about 500 CE", fuzzy=1)
    k3 = clamp((T - at("a4", "sixth")) / 1.2); bar(img, 815, 550, 650, ROSE, k3, "", "")
    if k3 > 0: text(img, tx(540), 815, "ASHTANGA HRIDAYA", 38, "sans-bold", CREAM, "rm", 3, alpha=clamp(k3 * 2)); text(img, tx(540), 860, "Vagbhata, about the 6th or 7th century CE", 30, "serif-italic", SAND, "rm", alpha=clamp(k3 * 2))
    src(img, "All dates uncertain · Ranges after G. J. Meulenbeld, A History of Indian Medical Literature (read at second hand)", pop(t, .8), 960, 925)


DOSH = (("VATA", "movement", VATA, 480), ("PITTA", "transformation", PITTA, 960), ("KAPHA", "structure", KAPHA, 1440))


def dosha_icon(p, i, x, y, r, T):
    c = DOSH[i][2]; p.ell((x - r, y - r, x + r, y + r), (26, 20, 18), 6, rgb(c))
    if i == 0:
        for j in range(3):
            yy = y - r * .34 + j * r * .34; o = math.sin(T * 2 + j) * r * .08
            p.line([(x - r * .55 + o, yy), (x + r * .2 + o, yy), (x + r * .42 + o, yy - r * .14), (x + r * .3 + o, yy - r * .26)], c, r * .09)
    elif i == 1:
        f = 1 + .06 * math.sin(T * 7); p.blob([(x, y - r * .62 * f), (x + r * .26, y - r * .1), (x + r * .36, y + r * .3), (x, y + r * .56), (x - r * .36, y + r * .3), (x - r * .18, y - r * .06)], c, 4)
        p.blob([(x, y - r * .1 * f), (x + r * .16, y + r * .26), (x, y + r * .46), (x - r * .16, y + r * .26)], "#ffd34a", 0)
    else:
        for j, (dx, dy, w) in enumerate(((0, .36, .9), (-.06, .08, .66), (.05, -.2, .44))): p.rbox((x + (dx - w / 2) * r, y + (dy - .13) * r, x + (dx + w / 2) * r, y + (dy + .13) * r), r * .12, c if j != 1 else shade(c, .8), 4)


def s_doshas(img, t, T, D):
    img.paste(soft(*DEEPB, glow_at=(960, 480))); head(img, "AYURVEDA HOLDS THAT THREE DOSHAS RUN THE BODY", AMB, 110, 38)
    for i, (nm, gl, c, x) in enumerate(DOSH):
        k = pop(T, at("a6", ("vaata", "pitta", "kuffa")[i]))
        if k <= 0: continue
        p = Pen((x - 190, 280, x + 190, 660)); dosha_icon(p, i, x, 470, 170, T); put(img, p.image(), x - 190, 280, "lt", alpha=k)
        plate(img, x, 760, [(nm, 60, "sans-bold", c, 8), IT(gl, 40, CREAM)], k, pad=18)
    src(img, "dosha: a governing force of the body, in Ayurveda’s own terms · Sources: WHO benchmarks for the training of Ayurveda (2022); NCERT vocational text", pop(t, .6))


def ama_blob(p, x, y, r, T):
    pts = [(x + math.cos(a * math.pi / 5) * r * (1 + .12 * math.sin(a * 2.3 + T)), y + math.sin(a * math.pi / 5) * r * .7 * (1 + .1 * math.cos(a * 1.7 + T))) for a in range(10)]
    p.blob(pts, "#7a7468", 5); p.ell((x - r * .4, y - r * .25, x - r * .1, y - r * .05), "#958f82", 0); p.ell((x + r * .2, y + r * .05, x + r * .45, y + r * .25), "#625c52", 0)


def s_agni(img, t, T, D):
    img.paste(soft(*DEEPB, glow_at=(560, 520), glow_c="#b8602a")); k2 = pop(T, at("a7", "residue", lead=.6))
    fire(img, 560, 640, 240, 330, T, 3)
    with Pen((380, 560, 740, 760)).on(img) as p: bowl(p, 560, 740, 1.5, COPPER, None)
    plate(img, 560, 200, [("AGNI", 70, "sans-bold", PITTA, 10), IT("the digestive fire", 40, CREAM)], pop(T, at("a7", "fire")), pad=18)
    if k2 > 0:
        p = Pen((1160, 400, 1560, 700)); ama_blob(p, 1360, 560, 130, T); put(img, p.image(), 1160, 400, "lt", alpha=k2)
    plate(img, 1360, 200, [("AMA", 70, "sans-bold", (170, 164, 150), 10), IT("a residue of poorly digested food", 40, CREAM)], k2, pad=18)
    src(img, "Ayurveda’s own concepts · Sources: Ministry of Ayush, Ayurvedic Standard Treatment Guidelines (2017), glossary; WHO (2022)", pop(t, .6))


def s_drive(img, t, T, D):
    img.paste(soft(*DEEPB, glow_at=(700, 540))); k = ease(clamp((T - at("a8", "drive")) / 2.4)); k2 = pop(T, at("a8", "these"))
    with Pen((480, 340, 920, 780)).on(img) as p: p.ell((500, 360, 900, 760), (36, 28, 24), 6, rgb(AMB)); p.text(700, 560, "THE BODY", 34, "sans-bold", (120, 108, 88), "mm", 8)
    for i, a in enumerate((135, 180, 225)):
        r = 110 + 250 * k; x = 700 + math.cos(math.radians(a)) * r; y = 560 + math.sin(math.radians(a)) * r
        with Pen((x - 64, y - 64, x + 64, y + 64)).on(img) as p: dosha_icon(p, i, x, y, 54, T)
    x, y = 760 + 250 * k, 620 + 170 * k
    with Pen((x - 80, y - 70, x + 80, y + 70)).on(img) as p: ama_blob(p, x, y, 52, T)
    plate(img, 700, 130, [SM("PANCHAKARMA IS MEANT TO DRIVE OUT", CREAM, 4, 30), SM("EXCESS DOSHAS AND AMA", AMB, 5, 36)], pop(t, .2), pad=16)
    plate(img, 1440, 420, [SM("AYURVEDA’S OWN CONCEPTS", AMB, 6, 38)], k2, pad=20)
    plate(img, 1440, 640, [("not terms of", 50, "serif-bold", CREAM), ("modern physiology", 50, "serif-bold", CREAM)], pop(T, at("a8", "not")), pad=22, border=rgb(AMB))


# ------------------------------------------------------------------ II. Three Stages
PX = (370, 960, 1550)
STG = (("PURVAKARMA", "the preparation"), ("PRADHANAKARMA", "the main procedures"), ("PASCHATKARMA", "the aftercare"))


def stage_icon(p, i, x, y):
    if i == 0: kindi(p, x - 60, y + 110, .9); bowl(p, x + 110, y + 112, .62, COPPER)
    elif i == 1:
        for j in range(5): (lota if j % 2 == 0 else bowl)(p, x - 180 + j * 90, y + 110 - (j % 2) * 4, .46, (BRASS, COPPER, BRASS, COPPER, CLAY)[j])
    else: bowl(p, x - 50, y + 112, .9, CLAY, "#f3ead8"); sprig(p, x + 130, y + 116, .6, 16)


def stages(img, T, times, lit=None):
    for i, x in enumerate(PX):
        k = pop(T, times[i])
        if k <= 0: continue
        on = lit is None or lit == i
        panel(img, (x - 250, 240, x + 250, 820), k, edge=rgb(AMB) if lit == i else (120, 108, 88))
        p = Pen((x - 250, 330, x + 250, 640)); stage_icon(p, i, x, 400); put(img, p.image(), x - 250, 330, "lt", alpha=k * (1 if on else .35))
        big(img, x, 300, str(i + 1), 80, AMB if on else GREY, k * (1 if on else .5), "old")
        text(img, x, 690, STG[i][0], 40, "sans-bold", CREAM if on else GREY, "mm", 3, alpha=k * (1 if on else .5)); text(img, x, 750, STG[i][1], 38, "serif-italic", AMB if on else GREY, alpha=k * (1 if on else .5))


def s_three(img, t, T, D):
    img.paste(soft(*WARMB)); head(img, "A COURSE HAS THREE STAGES", CREAM, 130, 44, 960); stages(img, T, [S("b1") + .1, S("b1") + .6, S("b1") + 1.1])


def s_prep(img, t, T, D):
    img.paste(soft(*WARMB)); stages(img, T, [0, 0, 0], 0)
    plate(img, 1260, 900, [IT("purva = before  ·  pradhana = main  ·  paschat = after", 34, SAND)], pop(t, .4), pad=12)


def s_snehana(img, t, T, D):
    bed_scene(img, T, x=700, hands=True)
    with Pen((1160, 660, 1500, 940)).on(img) as p: bowl(p, 1290, 925, 1.0, BRASS); cup(p, 1440, 925, .9, COPPER, OIL)
    plate(img, 1420, 170, [("SNEHANA", 70, "sans-bold", AMB, 8), IT("oleation", 42, CREAM)], pop(T, at("b2", "snayhana")), pad=18)
    plate(img, 1420, 420, [SF("medicated oil or ghee,", 38), SF("by mouth and on the skin", 38), IT("usually 3 to 7 days", 30, SAND)], pop(T, at("b2", "medicated")), pad=16)


@static
def steam_base():
    im = clinic(blur=3, dim=.85).copy(); p = Pen((500, 380, 960, 960)); steam_box(p, 730, 930, 1.15); pen_to(im, p); return im


def s_swedana(img, t, T, D):
    img.paste(steam_base())
    for i, dx in enumerate((-190, 195)): smoke(img, 730 + dx, 560, T, n=5, rise=260, size=40, color="#d8d4cc", seed=i, drift=30 * (1 if dx > 0 else -1), outline=0)
    plate(img, 1400, 300, [("SWEDANA", 70, "sans-bold", AMB, 8), IT("sweating in steam", 42, CREAM)], pop(T, at("b3", "swaydana")), pad=18)
    plate(img, 1400, 560, [IT("the head stays outside the steam box", 32, SAND)], pop(t, 1.0), pad=12)


def s_main(img, t, T, D):
    img.paste(soft(*WARMB)); stages(img, T, [0, 0, 0], 1)


@static
def diet_base():
    im = tabletop(kind="cloth", wood="#5a4a3a").copy(); glow(im, 960, 400, 800, "#ffd98a", .4); p = Pen((0, 0, W, H))
    for i, (x, fill, s) in enumerate(((430, "#f6f0e2", 1.0), (960, "#efe2c0", 1.15), (1490, "#e2b86a", 1.3))):
        bowl(p, x, 640, s, CLAY, fill); p.text(x, 720, ("thin rice gruel", "thicker gruel and soups", "normal food")[i], 38, "serif-bold", CREAM)
    for x in (690, 1230): p.line([(x - 50, 560), (x + 40, 560)], CREAM, 7); p.poly([(x + 66, 560), (x + 36, 542), (x + 36, 578)], CREAM, 0)
    pen_to(im, p); return im


def s_after(img, t, T, D):
    img.paste(diet_base())
    plate(img, 520, 170, [("PASCHATKARMA", 54, "sans-bold", AMB, 6), IT("the aftercare: rest, and a graded diet", 36, CREAM)], pop(t, .2), pad=18)
    plate(img, 1400, 170, [("SAMSARJANA KRAMA", 46, "sans-bold", CREAM, 5), IT("the graded diet, over 3 to 7 days", 34, SAND)], pop(T, at("b5", "sumsarjana")), pad=18)
    src(img, "Sources: Ministry of Ayush, Ayurvedic Standard Treatment Guidelines (2017); Charaka Samhita, as summarised by Charak Samhita Online", pop(t, .8), 960, 880)


# ------------------------------------------------------------------ III. The Five
PB = (110, 190, 900, 850)
PCX = 1400


def proc(img, t, T, n, name, gloss, tk, forw, fc, note_=""):
    plate(img, PCX, 190, [SM(n, GREY, 8, 28)], pop(t, .1), pad=10, bg=None)
    plate(img, PCX, 330, [(name, 78 if len(name) < 10 else 60, "sans-bold", CREAM, 6)], pop(t, .2), pad=20)
    plate(img, PCX, 500, [IT(l, 42, CREAM) for l in gloss], pop(t, .7), pad=16)
    if forw: plate(img, PCX, 690, [SM("TRADITIONALLY GIVEN FOR", GREY, 5, 26), (forw, 50, "sans-bold", fc, 4)], pop(T, tk), pad=18, border=rgb(fc) if isinstance(fc, str) else fc)
    if note_: src(img, note_, pop(t, 1.0), PCX, 860)


def s_vamana(img, t, T, D):
    img.paste(soft(*GREENB)); panel(img, PB)
    with Pen(PB).on(img) as p:
        tray(p, 505, 700, 680, 1.2); lota(p, 370, 720, 1.5, BRASS); cup(p, 590, 730, 1.3, BRASS, DECOC); sprig(p, 760, 740, 1.0, 16); p.rbox((640, 742, 820, 782), 8, CLOTH, 4); p.line([(650, 762), (810, 762)], shade(CLOTH, .7), 2.5)
    proc(img, t, T, "1 OF 5", "VAMANA", ("induced vomiting,", "under supervision"), at("c1", "kuffa", lead=.8), "KAPHA", KAPHA, "The picture shows only what is prepared")


def s_virechana(img, t, T, D):
    img.paste(soft(*GREENB)); panel(img, PB)
    with Pen(PB).on(img) as p:
        mortar(p, 330, 760, 1.5); sprig(p, 520, 770, 1.3, -10); sprig(p, 600, 770, 1.1, 14); cup(p, 730, 765, 1.2, COPPER, DECOC)
    proc(img, t, T, "2 OF 5", "VIRECHANA", ("purgation, with", "herbal laxatives"), at("c2", "pitta", lead=.8), "PITTA", PITTA)


def s_basti(img, t, T, D):
    t = T - S("c3") + .2; img.paste(soft(*GREENB)); panel(img, PB); k1 = pop(T, at("c3", "nirooha")); k2 = pop(T, at("c3", "anuvaasana"))
    with Pen(PB).on(img) as p: bowl(p, 310, 560, 1.4, BRASS, DECOC); bowl(p, 700, 560, 1.4, COPPER, OIL)
    plate(img, 310, 690, [("NIRUHA", 40, "sans-bold", CREAM, 4), IT("a herbal decoction", 32, SAND)], k1, pad=12); plate(img, 700, 690, [("ANUVASANA", 40, "sans-bold", CREAM, 4), IT("oil", 32, SAND)], k2, pad=12)
    plate(img, 505, 270, [SM("CHARAKA COUNTS IT TWICE", AMB, 5, 30)], pop(T, at("c3", "twice", lead=.8)), pad=12)
    if k1 > 0: big(img, 180, 330, "3", 90, AMB, k1)
    if k2 > 0: big(img, 830, 330, "4", 90, AMB, k2)
    proc(img, t, T, "3 AND 4 OF 5", "BASTI", ("a medicated enema",), at("c3", "vaata", lead=.8), "VATA", VATA)


def s_nasya(img, t, T, D):
    img.paste(soft(*GREENB)); panel(img, PB); f = (T * .7) % 1
    with Pen(PB).on(img) as p:
        table(p, 480, 650, 660, 1.0); resting(p, 470, 650, 560, 1.25); hand(p, 706, 400, 1.15, -28); p.ell((690, 396, 724, 420), BRASS, 3.5)
        if f < .7: drop(p, 708, 430 + f * 150, 1.0)
    proc(img, t, T, "5 OF 5", "NASYA", ("medicine given", "through the nose"), at("c4", "head", lead=.8), "THE HEAD AND NECK", CREAM)


def s_lists(img, t, T, D):
    img.paste(soft(*DEEPB)); k2 = pop(T, at("c5", "second")); ke = pop(T, at("c5", "enemas")); kr = pop(T, at("c5", "rukta", lead=.5)); fin = T >= S("c6") - .3
    A = ("Vamana", "Virechana", "Niruha basti", "Anuvasana basti", "Nasya"); B = ("Vamana", "Virechana", "Basti (both kinds)", "Nasya", "Raktamokshana")
    plate(img, 520, 200, [SM("CHARAKA’S FIVE", AMB, 6, 40), IT("two kinds of enema, counted separately", 30, SAND)], pop(t, .2), pad=16)
    plate(img, 1400, 200, [SM("THE SECOND LIST", TEAL, 6, 40), IT("stated by Vagbhata; linked to Sushruta’s school", 30, SAND)], k2, pad=16)
    for i in range(5):
        y = 350 + i * 96
        plate(img, 300, y, [(f"{i + 1}   {A[i]}", 44, "serif-bold", AMB if i in (2, 3) and ke > 0 else CREAM)], pop(t, .3 + i * .12), "lm", pad=14)
        kk = k2 if i < 2 else (ke if i in (2, 3) else kr)
        plate(img, 1160, y, [(f"{i + 1}   {B[i]}", 44, "serif-bold", TEAL if i in (2, 4) else CREAM)], kk, "lm", pad=14, border=rgb(TEAL) if i == 4 else (120, 108, 88))
    if fin: plate(img, 960, 880, [("NOT THE SAME FIVE IN EVERY BOOK", 50, "sans-bold", CREAM, 4)], pop(T, S("c6")), pad=18, border=rgb(AMB))
    else: src(img, "Sources: WHO benchmarks for the training of Ayurveda (2022); Ashtanga Hridaya, Sutrasthana 14.5; Charak Samhita Online", pop(t, .8), 960, 890)


def s_rakta(img, t, T, D):
    img.paste(soft(*GREENB)); panel(img, PB)
    with Pen(PB).on(img) as p:
        tray(p, 440, 680, 600, 1.3); horn(p, 300, 670, 1.2); gourd(p, 470, 700, 1.15); lancet(p, 580, 730, 1.0, -14); pot(p, 790, 760, 1.0)
    proc(img, t, T, "THE OTHER FIFTH", "RAKTAMOKSHANA", ("bloodletting: by a small cut", "or with leeches"), S("c5") - 99, "BLOOD AND PITTA", PITTA, "Old instruments: a horn, a gourd, a blade, a covered pot")


# ------------------------------------------------------------------ IV. At the Centre
@static
def centre_base():
    im = exterior(sky="dusk", hills=1, trees="round", n_trees=5, ground="#3a4a34", clouds=2, horizon=820, seed=5).copy(); p = Pen((900, 380, 1800, 860))
    p.rect((1000, 560, 1720, 830), "#d8b888", 5); p.poly([(960, 570), (1360, 420), (1760, 570)], "#a8483a", 5); p.poly([(1010, 640), (1710, 640), (1740, 668), (980, 668)], "#8a3a2e", 4)
    for x in (1040, 1200, 1500, 1660): p.rect((x - 10, 668, x + 10, 830), "#6b3d22", 3.5)
    p.rbox((1310, 700, 1410, 830), 6, "#5a3a22", 5); p.rect((1090, 710, 1170, 780), "#f2c96a", 4); p.rect((1540, 710, 1620, 780), "#f2c96a", 4)
    pen_to(im, p); glow(im, 1360, 740, 300, "#f2b04a", .5); return im


def s_centre(img, t, T, D):
    img.paste(centre_base()); x = lerp(300, 640, ease(t / D)); chibi(img, ANITA, x, 950, h=430, T=T, face=1, walk=True, expr="smile")
    plate(img, 620, 200, [SM("WHAT MOST VISITORS MEET", CREAM, 5, 34), ("IS GENTLER", 64, "sans-bold", AMB, 6)], pop(T, at("d1", "gentler", lead=.8)), pad=18)


def s_abhy(img, t, T, D):
    bed_scene(img, T, x=700, hands=True)
    plate(img, 1420, 170, [("ABHYANGA", 70, "sans-bold", AMB, 8), IT("a warm oil massage", 42, CREAM)], pop(t, .2), pad=18)
    plate(img, 1480, 420, [SF("part of the preparation stage", 36)], pop(T, at("d2", "part")), pad=14)


def s_dhara(img, t, T, D):
    bed_scene(img, T, x=740, dh=True, flow=clamp(t / 1.0))
    plate(img, 520, 150, [("SHIRODHARA", 70, "sans-bold", AMB, 8), IT("a slow stream of warm oil on the forehead", 38, CREAM)], pop(t, .2), pad=18)
    plate(img, 1500, 500, [("NOT ONE", 60, "sans-bold", CREAM, 4), ("OF THE FIVE", 60, "sans-bold", CREAM, 4), IT("a separate therapy for the head", 32, SAND)], pop(T, at("d3", "not")), pad=20, border=rgb(AMB))


def s_kerala(img, t, T, D):
    img.paste(india_map()); pin(img, *KOCHI, clamp((T - at("d4", "kerala")) / .5)); k = pop(T, at("d4", "kerala"))
    plate(img, KOCHI[0] - 150, KOCHI[1] - 40, [SM("KERALA", CREAM, 6, 34)], k, pad=10)
    place(img, note("KERALA’S OWN THERAPIES", ["Pizhichil: warm oil poured over the body, with massage.", "Navarakizhi: warm rice bundles."], 560, size=32, pinned=False, foot="NCERT vocational text, 2026", head_size=28), 1420, 280, 2, alpha=pop(T, at("d4", "shaped")))
    place(img, note("THE ASHTAVAIDYAS", ["Physician families who blended the Ashtanga Hridaya with local practice, 13th to 17th century."], 560, size=32, pinned=False, foot="Menon and Spudich, 2010", head_size=28), 1430, 610, -2, alpha=pop(T, at("d4", "south")))
    src(img, "A sketch map: coastline only, no borders shown", pop(t, .5), 520, 925)


def s_notfive(img, t, T, D):
    img.paste(soft(*WARMB)); panel(img, (110, 230, 860, 800)); panel(img, (1060, 230, 1810, 800))
    with Pen((110, 230, 860, 800)).on(img) as p: bowl(p, 300, 640, 1.2, BRASS); steam_box(p, 620, 720, .8)
    with Pen((1060, 230, 1810, 800)).on(img) as p:
        for j in range(5): (lota if j % 2 == 0 else bowl)(p, 1195 + j * 120, 640 - (j % 2) * 4, .66, (BRASS, COPPER, BRASS, COPPER, CLAY)[j])
    text(img, 485, 290, "MASSAGE AND STEAM", 36, "sans-bold", CREAM, "mm", 5); text(img, 1435, 290, "THE CLASSICAL FIVE", 36, "sans-bold", AMB, "mm", 5)
    k = pop(T, at("d5", "not"))
    if k > 0:
        with Pen((880, 440, 1040, 600)).on(img) as p:
            for yy in (495, 545): p.line([(910, yy), (1010, yy)], OUT, 22); p.line([(910, yy), (1010, yy)], CREAM, 12)
            p.line([(990, 460), (930, 580)], OUT, 22); p.line([(990, 460), (930, 580)], AMB, 12)
    plate(img, 960, 890, [SF("A week of massage and steam is not, by itself, the classical five", 40)], k, pad=16)


# ------------------------------------------------------------------ V. Claims and Evidence
def s_two(img, t, T, D):
    img.paste(soft(*BLUEB)); chibi(img, ANITA, 960, 930, h=480, T=T, expr="neutral", arms="hips")
    big(img, 960, 170, "What is it good for?", 100, CREAM, pop(t, .2))
    plate(img, 420, 520, [SM("ANSWER ONE", GREY, 6, 28), ("What Ayurveda", 50, "serif-bold", AMB), ("holds", 50, "serif-bold", AMB)], pop(T, at("e1", "two")), pad=22, border=rgb(AMB))
    plate(img, 1500, 520, [SM("ANSWER TWO", GREY, 6, 28), ("What studies", 50, "serif-bold", TEAL), ("have found", 50, "serif-bold", TEAL)], pop(T, at("e1", "answers")), pad=22, border=rgb(TEAL))


def s_holds(img, t, T, D):
    img.paste(study(blur=8, dim=.7)); bust(img, VAIDYA, 540, 1090, h=800, T=T, face=1, expr="neutral", talk=False, light=-1)
    plate(img, 1340, 200, [SM("AYURVEDA HOLDS THAT IT", AMB, 6, 36)], pop(t, .2), pad=16)
    plate(img, 1340, 420, [SF("expels disturbed doshas", 46)], pop(T, at("e2", "expels")), pad=18)
    plate(img, 1340, 620, [SF("restores normal digestion", 46), SF("and balance", 46)], pop(T, at("e2", "restores")), pad=18)
    src(img, "A traditional claim, in Ayurveda’s own terms (WHO training benchmark, 2022)", pop(t, .8), 1340, 820)


def s_resort(img, t, T, D):
    t = T - S("e3") + .2; img.paste(soft(*BLUEB)); k0 = pop(T, at("e3", "controlled")); t1 = at("e3", "sixty-five"); t2 = at("e3", "fifty-four")
    head(img, "CONTROLLED RESEARCH IS THIN", CREAM, 100, 40)
    people(img, 150, 300, 65, 13, AMB, T, t1, .02, 1.0, 50, 76); people(img, 1150, 300, 54, 13, (150, 160, 176), T, t2, .02, 1.0, 50, 76)
    plate(img, 450, 220, [("65", 70, "sans-bold", AMB), ], pop(T, t1), pad=10, bg=None); plate(img, 1450, 220, [("54", 70, "sans-bold", (170, 180, 196))], pop(T, t2), pad=10, bg=None)
    plate(img, 450, 780, [SF("a 6-day resort programme:", 34), SF("diet, massage, yoga, meditation,", 34), SF("a gentle herbal purge", 34)], pop(T, at("e3", "six-day")), pad=14)
    plate(img, 1450, 780, [SF("a 6-day holiday", 34), SF("at the same resort", 34)], pop(T, at("e3", "holiday", lead=.6)), pad=14)
    src(img, "Healthy volunteers · Peterson et al., Scientific Reports, 2016", pop(t, 1.0), 960, 925)


def rows(img, T, items, x=260, y0=300, dy=120, size=42, w=None):
    """Lines of a finding arriving one by one, each with a tick, a cross or a dash: (text, time, mark, colour)."""
    for i, (s, tt, mark, c) in enumerate(items):
        k = pop(T, tt); y = y0 + i * dy
        if k <= 0: continue
        plate(img, x + 70, y, [(s, size, "serif-bold", c)], k, "lm", pad=16)
        if mark == "v": tick(img, x, y, 26, k, GREEN, 9)
        elif mark == "x": cross(img, x, y, 22, k, 9)
        elif mark == "-":
            with Pen((x - 34, y - 14, x + 34, y + 14)).on(img) as p: p.line([(x - 22, y), (x + 22, y)], OUT, 15); p.line([(x - 22, y), (x + 22, y)], AMB, 9)


def s_fats(img, t, T, D):
    img.paste(corkboard(dim=.8, blur=2)); head(img, "THE RESORT STUDY: WHAT IT FOUND, AND ITS LIMITS", CREAM, 100, 34)
    rows(img, T, (("12 blood fats (phosphatidylcholines) fell", S("e4") + .1, "-", CREAM), ("No health outcome was measured", at("e4", "no"), "x", CREAM),
                  ("Only about 80% of people were randomised; nobody was blinded", at("e4", "measured") + .8, "x", CREAM),
                  ("Authors: the change of diet is the simplest explanation", at("e4", "authors"), "x", AMB),
                  ("The resort’s co-owner and two of its staff were among the authors", at("e4", "diet"), "x", CREAM)), 200, 250, 128, 40)
    src(img, "Peterson et al., Scientific Reports, 2016, and its published correction", 1, 960, 925)


def s_small(img, t, T, D):
    img.paste(corkboard(dim=.8, blur=2)); head(img, "TRIALS OF THE FIVE PROCEDURES THEMSELVES", CREAM, 100, 36)
    pinned(img, note("SMALL", ["Often 10 to 30 people in a group, at a single centre."], 500, size=34, head_size=44), 420, 400, -3, pop(T, at("e6", "small")))
    pinned(img, note("UNBLINDED", ["Everyone knows who had which treatment. No sham-controlled trial was found."], 500, size=34, head_size=44), 960, 430, 2, pop(T, at("e6", "unblinded")))
    pinned(img, note("AYURVEDA v ITSELF", ["Most compare one Ayurvedic treatment with another."], 500, size=34, head_size=36), 1500, 400, -2, pop(T, at("e6", "most")))
    plate(img, 960, 800, [SF("Reviewers rate the certainty low, and say side effects are poorly reported", 38)], pop(T, at("e6", "another", lead=.8)), pad=16)
    src(img, "From PubMed-indexed trials and reviews, 2011 to 2026: see the film’s research notes", 1, 960, 925)


def s_knee(img, t, T, D):
    img.paste(corkboard(dim=.8, blur=2)); head(img, "A REVIEW: AYURVEDA FOR OSTEOARTHRITIS", CREAM, 100, 36)
    plate(img, 960, 250, [("33 trials  ·  2,952 patients", 56, "sans-bold", CREAM, 2)], pop(t, .3), pad=18)
    rows(img, T, (("Two herbal medicines: some support", at("e7", "osteoarthritis"), "v", CREAM), ("Massage, steam, enema: no reliable effect", at("e7", "no"), "x", AMB),
                  ("“The evidence for its effectiveness is unsatisfactory”", at("e7", "steam"), "-", CREAM)), 330, 430, 130, 44)
    src(img, "Kessler et al., Rheumatology International, 2015", 1, 960, 925)


def s_stroke(img, t, T, D):
    img.paste(soft(*BLUEB)); head(img, "A CAREFUL RECENT TRIAL: STROKE REHABILITATION, INDIA", CREAM, 100, 34); t1 = at("e8", "stroke")
    people(img, 230, 280, 70, 14, AMB, T, t1, .015, .9, 50, 74); people(img, 1100, 280, 70, 14, (150, 160, 176), T, t1 + .4, .015, .9, 50, 74)
    plate(img, 540, 660, [("70", 54, "sans-bold", AMB), SF("Ayurvedic rehabilitation", 36)], pop(T, t1), pad=12); plate(img, 1410, 660, [("70", 54, "sans-bold", (170, 180, 196)), SF("physiotherapy", 36)], pop(T, t1 + .4), pad=12)
    plate(img, 960, 840, [("AYURVEDIC REHABILITATION: NOT SUPERIOR", 46, "sans-bold", CREAM, 3)], pop(T, at("e8", "no")), pad=16, border=rgb(AMB))
    src(img, "Four centres, assessors blinded · Sylaja et al., International Journal of Stroke, 2025 (the RESTORE trial)", pop(t, 1.0), 960, 932)


def s_touch(img, t, T, D):
    bed_scene(img, T, x=560, w=700, hands=True, dim=.8, blur=2)
    plate(img, 1400, 190, [SM("MASSAGE, FOR BACK PAIN", AMB, 4, 30), SF("64 people: less pain in the short term", 34), IT("Kumar et al., 2017", 26)], pop(T, at("e9", "back")), pad=14)
    plate(img, 1400, 430, [SM("SHIRODHARA, FOR ANXIETY", AMB, 4, 30), SF("trials of 16 to 72 people; no sham", 34), IT("Uebaba et al., 2008; Tubaki et al., 2012", 26)], pop(T, at("e9", "anxiety")), pad=14)
    plate(img, 1400, 700, [("Warmth and touch cannot be", 40, "serif-bold", CREAM), ("told apart from the treatment", 40, "serif-bold", CREAM)], pop(T, at("e9", "warmth")), pad=18, border=rgb(AMB))


def s_verdict(img, t, T, D):
    img.paste(soft(*BLUEB, glow_at=(960, 420))); head(img, "SO FAR", GREY, 96, 34)
    plate(img, 960, 290, [("NO GOOD EVIDENCE THAT IT", 44, "sans-bold", CREAM, 3), ("removes toxins, or cures or prevents any disease", 54, "serif-bold", AMB)], pop(T, at("e10", "no")), pad=24, border=rgb(AMB))
    plate(img, 960, 560, [SF("That is not proof it does nothing", 50)], pop(T, at("e10", "that", 1)), pad=20)
    plate(img, 960, 770, [("THE CAREFUL TRIALS HAVE NOT BEEN DONE", 46, "sans-bold", TEAL, 3)], pop(T, at("e10", "careful")), pad=20, border=rgb(TEAL))


# ------------------------------------------------------------------ VI. The Cautions
def s_texts(img, t, T, D):
    img.paste(study(blur=6, dim=.72)); bust(img, VAIDYA, 500, 1090, h=780, T=T, face=1, expr="neutral", light=-1)
    place(img, manuscript("CHARAKA SAMHITA", 600), 1340, 640, -3, alpha=pop(T, at("e10", "x") if False else at("f1", "old")))
    plate(img, 1340, 230, [SM("THE CAUTIONS DESERVE", CREAM, 6, 36), ("EQUAL WEIGHT", 76, "sans-bold", AMB, 6)], pop(T, at("f1", "equal")), pad=20)


def s_notfor(img, t, T, D):
    img.paste(soft(*DEEPB)); head(img, "THE TEXTS SAY: NOT FOR", AMB, 110, 44)
    R = (("Pregnant women", at("f2", "pregnant")), ("Young children", at("f2", "young")), ("The very old", at("f2", "very")), ("The weak or emaciated", at("f2", "weak")))
    for i, (s, tt) in enumerate(R):
        k = pop(T, tt); x = 520 if i % 2 == 0 else 1400; y = 300 + (i // 2) * 170
        plate(img, x, y, [(s, 54, "serif-bold", CREAM)], k, pad=22); cross(img, x - text_w(s, 54, "serif-bold") / 2 - 70, y, 24, k, 9)
    plate(img, 960, 690, [SM("INDUCED VOMITING", GREY, 5, 28), ("ruled out in heart disease", 50, "serif-bold", AMB)], pop(T, at("f2", "heart", lead=1.2)), pad=20, border=rgb(AMB))
    src(img, "Not a complete list · Charaka Samhita, Siddhi Sthana 2, as summarised by Charak Samhita Online; South Africa’s statutory Ayurveda safety guidelines (2020)", pop(t, .8), 960, 880)


def glass(p, x, y, s=1.0):
    pts = [(x - 46 * s, y - 150 * s), (x + 46 * s, y - 150 * s), (x + 36 * s, y), (x - 36 * s, y)]
    p.poly([(x - 42 * s, y - 90 * s), (x + 42 * s, y - 90 * s), (x + 36 * s, y), (x - 36 * s, y)], (143, 196, 232, 200), 0); p.poly(pts, None, 4.5 * s, (220, 232, 240))


def s_salts(img, t, T, D):
    img.paste(soft(*BLUEB, glow_at=(520, 560))); 
    with Pen((300, 300, 760, 800)).on(img) as p: glass(p, 440, 760, 2.0); p.rbox((560, 640, 720, 760), 8, "#f3ead8", 4.5); p.text(640, 700, "ORS", 40, "sans-bold", INKC, "mm", 3)
    plate(img, 1340, 230, [SM("VOMITING AND PURGING CAN CAUSE", CREAM, 4, 30), ("DEHYDRATION", 64, "sans-bold", AMB, 4), ("and loss of body salts", 48, "serif-bold", CREAM)], pop(T, at("f3", "dehydration", lead=.6)), pad=20, border=rgb(AMB))
    plate(img, 1340, 620, [SF("Two small supervised studies (30 and 15 people):", 30), SF("salts stayed within normal limits;", 30), SF("in each, one person became giddy", 30), IT("Gupta et al., 2012; Rais and Bhatted, 2013", 26)], pop(T, at("f3", "body")), pad=14)
    src(img, "ORS: oral rehydration salts, kept ready under South Africa’s statutory safety guidelines for these procedures (2020)", pop(t, 1.0), 960, 900)


def s_harm(img, t, T, D):
    img.paste(corkboard(dim=.8, blur=2)); head(img, "KNOWN RISKS", AMB, 100, 40)
    pinned(img, note("ENEMAS", ["Given carelessly, an enema can injure the bowel wall.", "Perforation from enemas is rare, but dangerous."], 640, size=36, head_size=44, foot="South Africa’s safety guidelines, 2020; Cirocchi et al., 2020 (enemas in general)"), 520, 480, -2.5, pop(T, at("f4", "enema")))
    pinned(img, note("LEECH THERAPY", ["Infection is the most-reported complication.", "A bite may bleed for hours."], 640, size=36, head_size=44, foot="Pourrahimi et al., 2020 (leech therapy in general)"), 1400, 500, 2.5, pop(T, at("f4", "leech", lead=1.2)))


@static
def metals_base():
    im = tabletop(kind="cloth", wood="#4a4a5a").copy(); place(im, jar_sp("AYURVEDIC|PRODUCT", "#7a5a8a", 320, 400), 320, 560, -4); p = Pen((0, 0, W, H))
    for i, (sym, nm) in enumerate((("Pb", "lead"), ("Hg", "mercury"), ("As", "arsenic"))):
        x = 620 + i * 190; p.rbox((x - 76, 420, x + 76, 600), 12, "#2a2a34", 5, (200, 200, 214)); p.text(x, 494, sym, 76, "sans-bold", CREAM); p.text(x, 566, nm, 30, "sans-bold", (190, 190, 204))
    pen_to(im, p); return im


def s_metals(img, t, T, D):
    img.paste(metals_base()); 
    plate(img, 800, 200, [SM("HEALTH AGENCIES HAVE WARNED OF", CREAM, 4, 30), SF("lead, mercury or arsenic in some Ayurvedic products", 36)], pop(T, at("f5", "health")), pad=16)
    k = pop(T, at("f5", "one", 1))
    plate(img, 1500, 480, [SM("193 PRODUCTS BOUGHT ONLINE", GREY, 4, 26), ("1 IN 5", 120, "sans-bold", AMB, 4), SF("contained them (20.7%)", 36), IT("Saper et al., JAMA, 2008", 26)], pop(T, at("f5", "study", lead=.6)), pad=20, border=rgb(AMB))
    src(img, "Warnings: US FDA; US CDC; NCCIH (US National Institutes of Health); Health Canada; Medsafe (New Zealand)", pop(T, at("f5", "health") + .6), 960, 880)


def s_degree(img, t, T, D):
    img.paste(soft(*WARMB)); 
    with Pen((120, 300, 800, 860)).on(img) as p: hall(p, 460, 820, 620, 430, label="NATIONAL COMMISSION")
    plate(img, 460, 220, [SM("NCISM", AMB, 8, 40), IT("National Commission for Indian System of Medicine, since 2021", 28, SAND)], pop(T, at("f6", "regulated", lead=.8)), pad=14)
    place(img, letter(("Ayurvedacharya",), title="B.A.M.S.", signature="", w=420, h=520, seal=True), 1380, 520, 4, alpha=pop(T, at("f6", "five-and-a-half-year", lead=.6)))
    plate(img, 1380, 190, [("5½ YEARS", 64, "sans-bold", CREAM, 4), IT("Bachelor of Ayurvedic Medicine and Surgery", 30, SAND)], pop(T, at("f6", "five-and-a-half-year", lead=.6)), pad=16)
    src(img, "A panchakarma specialty, M.D. (Ayurveda), takes 3 more years · Sources: NCISM; its 2022 education regulations", pop(t, 1.0), 960, 925)


def s_usa(img, t, T, D):
    img.paste(office(blur=8, dim=.6)); bust(img, ANITA, 520, 1090, h=780, T=T, face=1, expr="worried", light=-1)
    plate(img, 1340, 250, [SM("ELSEWHERE, RULES CAN BE THIN", CREAM, 5, 34)], pop(t, .2), pad=16)
    plate(img, 1340, 520, [SM("UNITED STATES", GREY, 6, 28), ("“no state requires a", 46, "serif-bold", AMB), ("practitioner to have a license”", 46, "serif-bold", AMB), IT("NCCIH, US National Institutes of Health", 28)], pop(T, at("f7", "no")), pad=22, border=rgb(AMB))


def s_askdoc(img, t, T, D):
    img.paste(office(blur=3, dim=.85)); chibi(img, ANITA, 330, 940, h=500, T=T, face=1, expr="smile", arms="hold"); chibi(img, DOCTOR, 650, 940, h=540, T=T, face=-1, expr="smile", talk=False)
    rows(img, T, (("Ask who is treating you", at("f8", "who"), "v", CREAM), ("Ask what is in the medicine", at("f8", "what"), "v", CREAM), ("Tell your own doctor", at("f8", "tell"), "v", AMB),
                  ("Do not let it replace or delay medical care", at("f8", "replace", lead=1.2), "v", AMB)), 830, 230, 150, 40)


# ------------------------------------------------------------------ VII. Today
def s_ministry(img, t, T, D):
    img.paste(india_map(kerala=False)); pin(img, *DELHI, clamp((T - at("g1", "ministry")) / .5))
    plate(img, DELHI[0] + 150, DELHI[1] - 30, [SM("NEW DELHI", CREAM, 5, 28)], pop(T, at("g1", "ministry")), pad=8)
    plate(img, 1380, 330, [SM("MINISTRY OF AYUSH", AMB, 6, 46), ("2014", 110, "sans-bold", CREAM, 4)], pop(T, at("g1", "formed", lead=.6)), pad=22)
    plate(img, 1380, 640, [IT("Ayurveda, Yoga and Naturopathy,", 32, CREAM), IT("Unani, Siddha, Homoeopathy", 32, CREAM)], pop(T, at("g1", "formed") + .4), pad=14)
    src(img, "A sketch map: coastline only, no borders shown", pop(t, .5), 560, 925)


def s_who(img, t, T, D):
    img.paste(books_base()); k = pop(t, .3)
    place(img, letter(("for the training", "of Ayurveda"), title="WHO benchmarks", signature="2022", w=440, h=560, hand=False), 430, 520, -5, alpha=k)
    place(img, letter(("for the practice", "of Ayurveda"), title="WHO benchmarks", signature="2022", w=440, h=560, hand=False), 880, 560, 4, alpha=pop(t, .7))
    plate(img, 1480, 300, [SM("WORLD HEALTH ORGANIZATION", TEAL, 4, 30), ("2022", 90, "sans-bold", CREAM, 4), IT("benchmarks for training and practice", 30, SAND)], pop(T, at("g2", "world")), pad=18)
    plate(img, 1480, 650, [("NOT AN ENDORSEMENT", 44, "sans-bold", AMB, 3), SF("of its effectiveness or safety", 36)], pop(T, at("g2", "without")), pad=20, border=rgb(AMB))


def s_jam(img, t, T, D):
    img.paste(india_map(kerala=False)); k = clamp((T - at("g3", "jaamnugger", lead=.8)) / .5); pin(img, *JAMNAGAR, k)
    plate(img, JAMNAGAR[0] + 30, JAMNAGAR[1] + 50, [SM("JAMNAGAR, GUJARAT", CREAM, 4, 28)], k, pad=8)
    place(img, note("WHO GLOBAL TRADITIONAL MEDICINE CENTRE", ["Agreed with India in March 2022.", "“A knowledge centre for traditional medicine.”", "Its permanent building is still under construction."], 740, size=34, pinned=False, foot="WHO; a news report of July 2026", head_size=25), 1400, 400, 2, alpha=pop(T, at("g3", "global")))
    src(img, "A sketch map: coastline only, no borders shown", pop(t, .5), 1300, 925)


def s_visa(img, t, T, D):
    img.paste(centre_base()); chibi(img, ANITA, 560, 950, h=430, T=T, face=1, expr="smile", arms="hold")
    with Pen((380, 800, 500, 960)).on(img) as p: p.rbox((396, 840, 484, 950), 10, "#8a3a2e", 4.5); p.arc((416, 812, 464, 860), 180, 360, OUT, 5)
    plate(img, 620, 220, [SM("THE AYUSH VISA", AMB, 8, 48), IT("a visa category for visitors seeking Ayush treatment", 30, CREAM)], pop(T, at("g5", "visa", lead=.8)), pad=18)
    src(img, "Source: Government of India, Ministry of External Affairs", pop(t, 1.0), 620, 400)


def s_open_q(img, t, T, D):
    img.paste(soft(*BLUEB)); big(img, 960, 150, "The open questions", 90, CREAM, pop(t, .2))
    for i, (s, w) in enumerate((("Do the procedures work?", "do"), ("For whom?", "for"), ("How safe are they?", "safe"))):
        plate(img, 960, 340 + i * 150, [(s, 58, "serif-bold", AMB)], pop(T, at("g6", w)), pad=20)
    plate(img, 960, 830, [("ONLY CAREFUL TRIALS CAN SAY", 46, "sans-bold", TEAL, 4)], pop(T, at("g6", "only")), pad=18, border=rgb(TEAL))


@static
def end_base():
    im = exterior(sky="sunset", hills=2, trees="round", n_trees=6, ground="#1a1420", sun=(960, 640), clouds=3, horizon=820, seed=2).copy(); return da2._finish(im, 2, .8)


def s_end(img, t, T, D):
    img.paste(end_base()); chibi(img, ANITA, 620, 955, h=390, T=T, face=1, expr="smile"); chibi(img, VAIDYA, 960, 955, h=380, T=T, face=0, expr="smile"); chibi(img, DOCTOR, 1300, 955, h=410, T=T, face=-1, expr="smile")
    big(img, 960, 170, "Some two thousand years old.", 84, CREAM, pop(T, S("h1") + .1, .6)); big(img, 960, 300, "Its testing has barely begun.", 96, AMB, pop(T, at("h1", "its"), .6))
    plate(img, 960, 440, [SF("Stay curious.   Ask for evidence.   Talk to your doctor.", 46)], pop(T, at("h2", "stay")), pad=20)


SRC = ("Sources: WHO benchmarks for the training of Ayurveda (2022) and WHO pages on its Global Traditional Medicine Centre; Ministry of Ayush, Ayurvedic Standard Treatment "
       "Guidelines (2017); NCISM (India); Charak Samhita Online (Jamnagar); Ashtanga Hridaya, Sutrasthana 14.5; G. J. Meulenbeld (dates, at second hand); NCCIH (US National "
       "Institutes of Health); US FDA and CDC; Saper et al., 2008; Peterson et al., 2016; Kessler et al., 2015; Sylaja et al., 2025; Kumar et al., 2017; Uebaba et al., 2008; "
       "Tubaki et al., 2012; Gupta et al., 2012; Rais and Bhatted, 2013; Cirocchi et al., 2020; Pourrahimi et al., 2020; Menon and Spudich, 2010; South Africa’s AHPCSA safety "
       "guidelines (2020). The full list, with links and what was read only at second hand, is in the film’s research notes.")


def s_sources(img, t, T, D):
    img.paste(soft("#2a1e18", "#0c0806", glow_at=(960, 300), glow_c="#7a4a2a")); k = ease(t / .5)
    text(img, 960, 100, "PANCHAKARMA", 80, "old", CREAM, alpha=k)
    plate(img, 960, 270, [("GENERAL INFORMATION, NOT MEDICAL ADVICE", 50, "sans-bold", AMB, 3), ("For your own health, talk to your own doctor.", 44, "serif-bold", CREAM)], ease((t - .2) / .5), pad=24, border=rgb(AMB))
    for i, l in enumerate(wrap(SRC, 28, "serif", 1600)): text(img, 960, 440 + i * 42, l, 28, "serif", CREAM, alpha=ease((t - .5) / .5))
    text(img, 960, 850, "Sources checked on 11 December 2026. Traditional claims are given as Ayurveda’s own; studies are small and early.", 28, "serif-italic", GREY, alpha=ease((t - .8) / .5))
    text(img, 960, 895, "The people are invented; no real person is drawn. The pictures are sketches. Sanskrit words are spoken as best a computer voice can.", 28, "serif-italic", GREY, alpha=ease((t - .8) / .5))


# ------------------------------------------------------------------ the shot list
SHOTS = [
    shot(0, s_title, cam="still", grade="neutral", vig=.35),
    shot(S("o2") - .3, s_open, cam="in", grade="warm", trans="dissolve", tag="A TREATMENT ROOM"),
    shot(S("o3") - .2, s_ask, cam="in", grade="warm"),
    shot(S("o4") - .3, s_notice, cam="in", grade="neutral", trans="dissolve"),
    shot(C("a1"), card("I", "The Old Books", "sun"), cam="still", grade="card", trans="black"),
    shot(S("a1"), s_books, cam="in", grade="warm", trans="black"),
    shot(S("a2") - .2, s_time, cam=cam(1.0, 1.02), grade="neutral", trans="dissolve"),
    shot(S("a3") - .2, s_time, cam=cam(1.02, 1.035), grade="neutral"),
    shot(S("a4") - .2, s_time, cam=cam(1.035, 1.05), grade="neutral"),
    shot(S("a6") - .2, s_doshas, cam="still", grade="neutral", trans="dissolve"),
    shot(S("a7") - .2, s_agni, cam="in", grade="neutral"),
    shot(S("a8") - .2, s_drive, cam="still", grade="neutral", trans="dissolve"),
    shot(C("b1"), card("II", "Three Stages", "wave"), cam="still", grade="card", trans="black"),
    shot(S("b1"), s_three, cam="still", grade="neutral", trans="black"),
    shot(S("b2") - .2, s_prep, cam="in", grade="neutral"),
    shot(at("b2", "days", lead=.5), s_snehana, cam="in", grade="warm", trans="dissolve"),
    shot(S("b3") - .2, s_swedana, cam="in", grade="warm"),
    shot(S("b4") - .2, s_main, cam="in", grade="neutral"),
    shot(S("b5") - .2, s_after, cam="right", grade="warm", trans="dissolve"),
    shot(C("c1"), card("III", "The Five", "star"), cam="still", grade="card", trans="black"),
    shot(S("c1"), s_vamana, cam="in", grade="neutral", trans="black"),
    shot(S("c2") - .2, s_virechana, cam="in", grade="neutral"),
    shot(S("c3") - .2, s_basti, cam=cam(1.0, 1.03), grade="neutral"),
    shot(at("c3", "chahraka"), s_basti, cam=cam(1.03, 1.06), grade="neutral"),
    shot(S("c4") - .2, s_nasya, cam="in", grade="neutral"),
    shot(S("c5") - .2, s_lists, cam=cam(1.0, 1.03), grade="neutral", trans="dissolve"),
    shot(at("c5", "rukta", lead=.2), s_rakta, cam="in", grade="neutral"),
    shot(S("c6") - .3, s_lists, cam=cam(1.03, 1.05), grade="neutral"),
    shot(C("d1"), card("IV", "At the Centre", "flame"), cam="still", grade="card", trans="black"),
    shot(S("d1"), s_centre, cam="right", grade="neutral", trans="black", tag="AT A CENTRE"),
    shot(S("d2") - .2, s_abhy, cam="in", grade="warm"),
    shot(S("d3") - .2, s_dhara, cam="in", grade="warm"),
    shot(S("d4") - .2, s_kerala, cam=cam(1.0, 1.04), grade="warm", trans="dissolve"),
    shot(S("d5") - .2, s_notfive, cam="still", grade="neutral", trans="dissolve"),
    shot(C("e1"), card("V", "Claims and Evidence", "gear"), cam="still", grade="card", trans="black"),
    shot(S("e1"), s_two, cam="in", grade="neutral", trans="black"),
    shot(S("e2") - .2, s_holds, cam="in", grade="warm"),
    shot(S("e3") - .2, s_resort, cam=cam(1.0, 1.025), grade="neutral", trans="dissolve"),
    shot(at("e3", "six-day", lead=.4), s_resort, cam=cam(1.025, 1.05), grade="neutral"),
    shot(S("e4") - .2, s_fats, cam="still", grade="warm"),
    shot(S("e6") - .2, s_small, cam="right", grade="warm", trans="dissolve"),
    shot(S("e7") - .2, s_knee, cam="in", grade="warm"),
    shot(S("e8") - .2, s_stroke, cam="still", grade="neutral", trans="dissolve"),
    shot(S("e9") - .2, s_touch, cam="in", grade="warm"),
    shot(S("e10") - .2, s_verdict, cam=cam(1.0, 1.025), grade="neutral", trans="dissolve"),
    shot(at("e10", "that", 1), s_verdict, cam=cam(1.025, 1.05), grade="neutral"),
    shot(C("f1"), card("VI", "The Cautions", "tower"), cam="still", grade="card", trans="black"),
    shot(S("f1"), s_texts, cam="in", grade="warm", trans="black"),
    shot(S("f2") - .2, s_notfor, cam="still", grade="neutral", trans="dissolve"),
    shot(S("f3") - .2, s_salts, cam="in", grade="neutral"),
    shot(S("f4") - .2, s_harm, cam="right", grade="warm"),
    shot(S("f5") - .2, s_metals, cam=cam(1.0, 1.03), grade="neutral", trans="dissolve"),
    shot(at("f5", "in", 1, lead=.4), s_metals, cam=cam(1.03, 1.06), grade="neutral"),
    shot(S("f6") - .2, s_degree, cam="in", grade="neutral"),
    shot(S("f7") - .2, s_usa, cam="in", grade="neutral"),
    shot(S("f8") - .2, s_askdoc, cam="still", grade="neutral", trans="dissolve"),
    shot(C("g1"), card("VII", "Today", "bird"), cam="still", grade="card", trans="black"),
    shot(S("g1"), s_ministry, cam=cam(1.0, 1.04), grade="warm", trans="black"),
    shot(S("g2") - .2, s_who, cam="in", grade="warm"),
    shot(S("g3") - .2, s_jam, cam=cam(1.0, 1.04), grade="warm", trans="dissolve"),
    shot(S("g5") - .2, s_visa, cam="in", grade="neutral"),
    shot(S("g6") - .2, s_open_q, cam="still", grade="neutral", trans="dissolve"),
    shot(S("h1") - .3, s_end, cam="in", grade="sunset", trans="dissolve"),
    shot(E("h2") + 1.6, s_sources, cam="still", grade="card", trans="black"),
]

if __name__ == "__main__":
    frame = run_shots(SHOTS, cast=sheet, argv="frame")                     # the engine's frame, then the captions on top of it
    sfkit.run(lambda n: overlay(frame(n), n / FPS), dur=DUR, fps=FPS, size=(W, H), cast=sheet)
