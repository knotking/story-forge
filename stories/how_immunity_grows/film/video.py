"""Tiny Defenders: the life story of one child's immune system, for parents. One draw function per shot; every start comes from the
narration (S, E, Wd in kit.py look a line up by its id in script.json). Every claim, number and recommendation on screen is from
research.md: change the two together. Sam and Sam’s family are invented. The cells are simple characters and the diagrams are sketches
of an idea, not to scale and not measured data; they say so on screen. Nothing here is medical advice, and the film says that too."""
import da2
from da2 import *
import sfkit
from sfkit import DUR
from cast import *
from kit import *

da2.GRAIN = 1.0                                                             # a light grain keeps the MP4 small
ROSEB, WARMB = ("#3c2226", "#150b0c"), ("#3a2a20", "#140d0a")


def card(numeral, title, emblem):
    def s_card(img, t, T, D): chapter_card(img, t, D, numeral, title, emblem, fade=.35)
    return s_card


def paste(img, sp, x=0, y=0): img.paste(sp, (x, y), sp)
def pen_to(im, p): sp = p.image(); im.paste(sp, (p.ox, p.oy), sp)
def C(i): return S(i) - 2.0                                                 # a chapter card ends as its first line begins
def at(i, w, nth=0, lead=.25): return Wd(i, w, nth) - lead                  # a little before a word


def lab(img, pt, at_, rows, k, color=CREAM, pad=14):
    """A label with a leader line from the thing (pt) to the plate (at_)."""
    if k <= .01: return
    e = along(pt, at_, ease(k))
    with Pen((min(pt[0], e[0]) - 14, min(pt[1], e[1]) - 14, max(pt[0], e[0]) + 14, max(pt[1], e[1]) + 14)).on(img) as p:
        p.line([pt, e], OUT, 7); p.line([pt, e], color, 3); p.ell((pt[0] - 8, pt[1] - 8, pt[0] + 8, pt[1] + 8), color, 2.5)
    plate(img, at_[0], at_[1], rows, k, pad=pad)


def small(img, s, k=1.0, y=930, x=960, size=28):
    """The small print of a picture: its source, or that it is a sketch."""
    if k > .01: plate(img, x, min(y, 912), [(s, size, "serif-italic", (214, 206, 190))], k, bg=(20, 16, 15), border=None, pad=9, rise=0)


def ys(img, pts, color=GOLD, s=1.0, k=1.0, T=0.0):
    """Antibodies at the points (x, y, degrees), bobbing a little."""
    for i, (x, y, deg) in enumerate(pts):
        put(img, antibody_sp(color, s, int(deg)), x, y + 5 * math.sin(T * 2 + i * 1.7), alpha=clamp(k))


@static
def nursery(blur=0, dim=1.0, dark=0.0):
    return room(wall="#d0a878", pattern="dots", rug="#5a8a8a", window=("day", 1420), props=[("crib", 520), ("armchair", 1060), ("lamp", 1240), ("picture", 800, {"y": 330}), ("chest", 1650)], blur=blur, dim=dim, dark=dark)


@static
def living(blur=0, dim=1.0, dark=0.0, window="dusk"):
    return room(wall="#c89a5a", pattern="diamond", rug="#a8322e", window=(window, 560), props=[("bookshelf", 1400), ("armchair", 980), ("lamp", 1180), ("picture", 800, {"y": 330})], blur=blur, dim=dim, dark=dark)


@static
def clinic(blur=0, dim=1.0):
    return room(wall="#a8c0b0", pattern="stripes", wainscot="#7a9a8a", floor="#8a6a4a", rug="#4a7a8a", window=("day", 520), props=[("cabinet", 1500), ("desk", 1180), ("picture", 860, {"y": 330}), ("chair", 300)], blur=blur, dim=dim)


@static
def park(blur=0, dim=1.0, sky="day", sun=(1500, 200)):
    im = exterior(sky=sky, hills=2, trees="round", n_trees=6, ground="#5a8a4a" if sky == "day" else "#3a4a34", clouds=4, sun=sun, horizon=820, seed=3).copy()
    return da2._finish(im, blur, dim)


def tissue(img, x, y, s=1.0):
    with Pen((x - 40 * s, y - 50 * s, x + 40 * s, y + 30 * s)).on(img) as p:
        p.poly([(x - 14 * s, y - 14 * s), (x - 4 * s, y - 40 * s), (x + 6 * s, y - 24 * s), (x + 16 * s, y - 42 * s), (x + 14 * s, y - 14 * s)], "#ffffff", 3 * s)
        p.rbox((x - 30 * s, y - 16 * s, x + 30 * s, y + 22 * s), 5 * s, "#8fc4e8", 3.5 * s)


# ------------------------------------------------------------------ the cold open and the title
def s_cold(img, t, T, D):
    img.paste(living(dark=.12)); chibi(img, MOTHER, 800, 930, h=520, T=T, face=-1, expr="worried", arms="hold")
    chibi(img, TODDLER, 500, 940, h=330, T=T, face=1, expr="sad"); tissue(img, 340, 930, 1.5)
    plate(img, 1440, 400, [SM("COLD NUMBER", GREY, 5, 28), ("3", 150, "old", AMB), SM("THIS WINTER", GREY, 5, 28)], pop(T, at("o1", "third")), pad=20)
    plate(img, 1440, 660, [SF("Sam is only two", 44)], pop(T, at("o1", "sam")), pad=14)


def s_ask(img, t, T, D):
    img.paste(living(blur=8, dim=.72)); bust(img, MOTHER, 620, 1090, h=800, T=T, face=1, expr="worried", light=-1)
    big(img, 1380, 330, "?", 330, AMB, pop(T, at("o2", "asking")))
    plate(img, 1380, 640, [SF("“Is something wrong?”", 62)], pop(T, at("o2", "is")), pad=22)


def s_no(img, t, T, D):
    img.paste(soft(*WARMB)); k = pop(T, at("o3", "no", lead=.5))
    scout(img, 560, 560, 120, T); keeper(img, 1360, 560, 120, T); chibi(img, TODDLER, 960, 800, h=420, T=T, expr="smile", arms="wave")
    big(img, 960, 190, "Almost always: no.", 110, CREAM, k)


@static
def title_base():
    im = soft("#40281c", "#150c08", glow_at=(960, 420), glow_c="#c0783a", glow_r=900, glow_k=.9).copy(); return im


def s_title(img, t, T, D):
    img.paste(title_base()); k = ease(t / .35)
    scout(img, 520, 200, 78, T, k=k); keeper(img, 1400, 200, 78, T, k=k)
    ys(img, [(700, 200, -20), (830, 170, 10)], GOLD, 1.0, k, T); ys(img, [(1090, 170, -10), (1220, 200, 20)], OWN, 1.0, k, T)
    with Pen((880, 90, 1040, 300)).on(img) as p: shield(p, 960, 195, .62, OWN, 7, .9)
    big(img, 960, 440, "TINY DEFENDERS", 170, CREAM, k)
    plate(img, 960, 600, [SM("THE LIFE STORY OF YOUR CHILD’S IMMUNE SYSTEM", OWN, 6, 40)], pop(t, .3), bg=None)
    plate(img, 960, 740, [IT("Why all those colds are normal, and what really helps", 68, AMB)], pop(t, .6), bg=None)
    plate(img, 960, 880, [SM("GENERAL INFORMATION, NOT MEDICAL ADVICE", GREY, 4, 26)], pop(t, 1.4), pad=12)


def s_notice(img, t, T, D):
    img.paste(clinic(blur=8, dim=.62)); bust(img, DOCTOR, 500, 1090, h=780, T=T, face=1, expr="smile", light=-1)
    plate(img, 1330, 300, [SM("BEFORE WE BEGIN", OWN, 8, 30), ("General information,", 60, "serif-bold", CREAM), ("not medical advice.", 60, "serif-bold", CREAM)], pop(T, S("o4") - .1), pad=26)
    plate(img, 1330, 620, [("For your own child,", 50, "serif-bold", AMB), ("talk to your child’s doctor.", 50, "serif-bold", AMB)], pop(T, at("o4", "for")), pad=24, border=rgb(AMB))


# ------------------------------------------------------------------ I. A Borrowed Shield
WC = (760, 540)


@static
def womb_base(cx=WC[0], cy=WC[1], r=330):
    im = soft(*ROSEB, glow_at=(cx, cy), glow_c="#b8605a", glow_r=760).copy(); p = Pen((cx - r - 40, cy - r - 40, cx + r + 40, cy + r + 40))
    p.ell((cx - r - 22, cy - r - 22, cx + r + 22, cy + r + 22), "#c47f70", 6); p.ell((cx - r, cy - r, cx + r, cy + r), "#f2c0a8", 4)
    p.chord((cx - r, cy - r, cx + r, cy + r), 20, 160, "#e8ae98"); p.ell((cx - r, cy - r, cx + r, cy + r), None, 4)
    pen_to(im, p); return im


def unborn(img, T, cx=WC[0], cy=WC[1], s=360):
    baby(img, cx - 10, cy + 150, s, "curl", T=T, expr="sleep", wiggle=.3, suit=SKIN)


def s_before(img, t, T, D):
    img.paste(womb_base()); unborn(img, T)
    plate(img, 1440, 420, [SM("SAM", AMB, 10, 54), IT("some months before birth", 36, CREAM)], pop(t, .3), pad=22)
    small(img, "A sketch, not to scale", pop(t, .6), 900, 1440)


PX = (860, 1040)                                                            # the placenta: a band between the two sides


@static
def placenta_base():
    im = soft(*ROSEB, glow_at=(1400, 520), glow_c="#b8605a", glow_r=700).copy(); p = Pen((0, 0, W, H))
    pts = [(PX[0] + 24 * math.sin(y / 70), y) for y in range(150, 861, 30)] + [(PX[1] + 24 * math.sin(y / 70 + 1), y) for y in range(860, 149, -30)]
    p.blob(pts, "#b8564e", 5); p.text(950, 505, "PLACENTA", 34, "sans-bold", CREAM, track=5)
    p.text(430, 190, "MOTHER", 40, "sans-bold", CREAM, track=10); p.text(1450, 190, "BABY", 40, "sans-bold", CREAM, track=10)
    p.line([(330, 880), (1590, 880)], OUT, 22); p.line([(330, 880), (1590, 880)], (110, 84, 80), 14); p.line([(1170, 880), (1590, 880)], GOLD, 14)
    p.text(330, 925, "START OF PREGNANCY", 24, "sans-bold", GREY, "lm", 3); p.text(1590, 925, "BIRTH", 24, "sans-bold", GREY, "rm", 3)
    pen_to(im, p); return im


def s_placenta(img, t, T, D):
    img.paste(placenta_base()); baby(img, 1480, 760, 300, "curl", T=T, expr="sleep", wiggle=.3, suit=SKIN)
    t0 = at("a2", "antibodies"); t1 = E("a2") + .4; f = clamp((T - t0) / (t1 - t0)); N = 26
    for i in range(N):
        ti = t0 + (t1 - t0) * (i / N) ** .55; g = clamp((T - ti) / 2.6)
        if T < ti: x, y = 190 + rnd("ax", i) * 520, 300 + rnd("ay", i) * 460; put(img, antibody_sp(GOLD, .8, int(rnd("ad", i) * 60 - 30)), x, y + 6 * math.sin(T * 2 + i)); continue
        x0, y0 = 190 + rnd("ax", i) * 520, 300 + rnd("ay", i) * 460; x1, y1 = 1130 + rnd("bx", i) * 600, 270 + rnd("by", i) * 190
        e = ease(g); put(img, antibody_sp(GOLD, .8, int(rnd("ad", i) * 60 - 30)), lerp(x0, x1, e), lerp(y0, y1, e) + 6 * math.sin(T * 2 + i))
    mx = lerp(330, 1590, clamp((T - S("a2")) / (E("a2") - S("a2") + .4)))
    with Pen((mx - 24, 850, mx + 24, 910)).on(img) as p: p.ell((mx - 17, 863, mx + 17, 897), CREAM, 5)
    plate(img, 960, 96, [SM("ANTIBODIES CROSS THE PLACENTA", GOLD, 6, 34)], pop(T, at("a2", "antibodies")), pad=14)
    plate(img, 1380, 820, [SM("MOST OF THEM IN THE LAST 3 MONTHS", GOLD, 3, 26)], pop(T, at("a2", "most")), pad=10)


def s_shield(img, t, T, D):
    img.paste(womb_base()); unborn(img, T); k = ease((T - at("a3", "borrowed")) / .9)
    if k > 0:
        with Pen((WC[0] - 300, WC[1] - 340, WC[0] + 300, WC[1] + 330)).on(img) as p: shield(p, WC[0], WC[1], 2.35, GOLD, 4, .55 * k)
        for i in range(8):
            a = T * .3 + i * math.pi / 4; put(img, antibody_sp(GOLD, .8, 0), WC[0] + math.cos(a) * 395, WC[1] + math.sin(a) * 395, alpha=k)
    plate(img, 1470, 330, [SM("A BORROWED", GOLD, 8, 50), SM("SHIELD", GOLD, 8, 50)], pop(T, at("a3", "borrowed")), pad=22)
    plate(img, 1470, 560, [SF("ready-made antibodies", 38), SF("from the mother", 38)], pop(T, at("a3", "ready-made")), pad=18)
    plate(img, 1470, 760, [IT("protection for the first weeks of life", 34, CREAM)], pop(T, at("a3", "first")), pad=14)


def s_early(img, t, T, D):
    img.paste(soft(*ROSEB)); k = pop(t, .2)
    for j, (cx, n, labl, sub) in enumerate(((520, 14, "BORN AT TERM", "more time to receive antibodies"), (1400, 6, "BORN EARLY", "less time to receive them"))):
        swaddle(img, cx, 640, 330, T + j, "sleep")
        ys(img, [(cx - 240 + (i % 7) * 80, 330 + (i // 7) * 110, (i * 37) % 40 - 20) for i in range(n)], GOLD, .9, pop(T, S("a4") + .1 + j * .9), T)
        plate(img, cx, 180, [SM(labl, CREAM, 6, 36)], k, pad=14); plate(img, cx, 840, [IT(sub, 34, CREAM)], pop(T, S("a4") + .3 + j * .9), pad=12)
    small(img, "A sketch of the idea, not a count", pop(t, .8), 925)


# ------------------------------------------------------------------ II. First Milk
def held(img, spec, x, y, h, T, face=1, expr="smile", bexpr="sleep"):
    """A parent standing with the wrapped baby in their arms."""
    chibi(img, spec, x, y, h=h, T=T, face=face, expr=expr, arms="cradle")
    swaddle(img, x + face * h * .07, y - h * .36 + h * .012 * math.sin(T * 1.9), h * .42, T, bexpr, rot=12 * face)


def s_milk(img, t, T, D):
    img.paste(nursery(blur=3, dim=.9)); held(img, MOTHER, 520, 940, 600, T, 1, "smile", "open")
    k = pop(T, at("b1", "antibodies"))
    ys(img, [(700 + i * 62, 500 - 26 * math.sin(i * 1.3), i * 25 - 40) for i in range(4)], GOLD, .75, k, T)
    plate(img, 1340, 250, [SM("COLOSTRUM", GOLD, 10, 54), IT("the first milk", 38, CREAM)], pop(T, at("b1", "colostrum")), pad=20)
    plate(img, 1340, 480, [SF("especially rich in antibodies", 40)], k, pad=16)
    plate(img, 1340, 680, [SF("Breast milk keeps bringing more", 40)], pop(T, at("b1", "breast")), pad=16)
    small(img, "Sources: NHS, American Academy of Pediatrics, WHO", pop(T, at("b1", "breast") + .5), 800, 1340)


def bottle(p, x, y, s=1.0, milk=MILK):
    """A baby's bottle standing on (x, y), about 60 wide and 170 tall at s=1."""
    p.rbox((x - 30 * s, y - 120 * s, x + 30 * s, y), 12 * s, "#e8f0f0", 4 * s); p.rbox((x - 25 * s, y - 86 * s, x + 25 * s, y - 5 * s), 9 * s, milk, 0)
    p.rbox((x - 30 * s, y - 120 * s, x + 30 * s, y), 12 * s, None, 4 * s); p.rbox((x - 34 * s, y - 140 * s, x + 34 * s, y - 116 * s), 5 * s, "#8fd0a0", 4 * s)
    p.blob([(x - 18 * s, y - 140 * s), (x - 10 * s, y - 160 * s), (x, y - 174 * s), (x + 10 * s, y - 160 * s), (x + 18 * s, y - 140 * s)], "#f0d8b0", 4 * s)


def s_formula(img, t, T, D):
    img.paste(nursery(blur=3, dim=.9)); held(img, FATHER, 520, 940, 620, T, 1, "smile", "open")
    with Pen((640, 440, 780, 680)).on(img) as p: bottle(p, 705, 650, 1.0)
    plate(img, 1340, 240, [SM("FORMULA", CREAM, 10, 54)], pop(t, .2), pad=20); k1 = pop(T, at("b2", "nutrients")); k2 = pop(T, at("b2", "it"))
    plate(img, 1380, 450, [SF("the nutrients a baby", 40), SF("needs to grow", 40)], k1, pad=16); tick(img, 1060, 450, 34, k1)
    plate(img, 1380, 680, [SF("It does not carry antibodies", 40)], k2, pad=16)
    small(img, "Source: NHS", pop(T, at("b2", "it") + .4), 790, 1380)


def s_ready(img, t, T, D):
    img.paste(soft(*WARMB, glow_at=(960, 600))); baby(img, 950, 860, 430, "sit", T=T, expr="smile")
    scout(img, 420, 640, 105, T, look=1); keeper(img, 1500, 640, 105, T, look=-1)
    plate(img, 960, 150, [SM("HOWEVER A BABY IS FED", GREY, 6, 30), ("BORN READY TO LEARN", 76, "sans-bold", OWN, 4)], pop(T, at("b3", "born")), pad=20)
    small(img, "“Children are born with immune systems ready to learn” · American Academy of Pediatrics", pop(T, at("b3", "ready")), 925, 960, 30)


FX0, FX1, FY0, FY1 = 360, 1560, 780, 300


@static
def fade_base():
    im = soft(*WARMB, glow_at=(960, 560)).copy(); p = Pen((0, 0, W, H)); p.line([(FX0, FY1 - 20), (FX0, FY0), (FX1 + 20, FY0)], (150, 138, 120), 5)
    for x, s in ((FX0, "BIRTH"), ((FX0 + FX1) / 2 - 150, "WEEKS"), (FX1 - 120, "MONTHS")): p.text(x, FY0 + 40, s, 28, "sans-bold", GREY, "lm" if x == FX0 else "mm", 5)
    pen_to(im, p); return im


def s_fade(img, t, T, D):
    img.paste(fade_base()); k = ease((T - S("b4") - .2) / (E("b4") - S("b4"))); n = 60
    g = [(FX0 + (FX1 - FX0) * i / n, FY0 - (FY0 - FY1) * math.exp(-3.2 * i / n)) for i in range(int(n * k) + 1)]
    o = [(FX0 + (FX1 - FX0) * i / n, FY0 - (FY0 - FY1) * .92 * (1 - math.exp(-2.6 * i / n)) - 14) for i in range(int(n * k) + 1)]
    with Pen((FX0 - 20, FY1 - 40, FX1 + 40, FY0 + 14)).on(img) as p:
        for pts, c in ((g, GOLD), (o, OWN)):
            if len(pts) > 1: p.line(pts, OUT, 15); p.line(pts, c, 9)
    plate(img, 960, 130, [SM("THE BORROWED SHIELD FADES", GOLD, 6, 42), IT("within weeks or months", 36, CREAM)], pop(T, at("b4", "fades")), pad=18)
    plate(img, 640, 330, [("borrowed antibodies", 34, "sans-bold", GOLD)], pop(t, .5), pad=10, border=rgb(GOLD))
    plate(img, 1340, 520, [("Sam’s own defences", 34, "sans-bold", OWN)], pop(T, at("b4", "last")), pad=10, border=rgb(OWN))
    small(img, "A sketch of the idea, not measured data · Sources: CDC, NHS", pop(t, .8), 900)


def s_own(img, t, T, D):
    img.paste(nursery()); x = lerp(560, 1160, ease(t / D)); baby(img, x, 930, 330, "crawl", T=T, expr="smile")
    scout(img, x - 300, 560, 70, T, look=1); keeper(img, x - 480, 580, 70, T, look=1)
    ys(img, [(x - 150, 520, 20), (x - 60, 600, -15), (x - 180, 660, 5)], OWN, .8, pop(t, .4), T)
    plate(img, 700, 110, [SM("SAM’S OWN DEFENCES TAKE OVER", OWN, 5, 38)], pop(T, at("b5", "sam's")), pad=16)


# ------------------------------------------------------------------ III. Two Teams
def s_teams(img, t, T, D):
    img.paste(soft(*WARMB)); k = pop(T, at("c1", "two"))
    scout(img, 520, 520, 170, T, look=.6); keeper(img, 1400, 520, 170, T, look=-.6)
    plate(img, 520, 800, [SM("TEAM ONE", SCOUTC, 8, 36), SF("the first responders", 38), IT("innate immunity", 30)], k, pad=16)
    plate(img, 1400, 800, [SM("TEAM TWO", KEEPC, 8, 36), SF("the learners", 38), IT("adaptive immunity", 30)], k, pad=16)
    big(img, 960, 150, "Two teams", 100, CREAM, pop(t, .2))


GC = ("#b48ad8", "#8fc46a", "#e89a8a")


def s_first(img, t, T, D):
    img.paste(soft(*WARMB, glow_at=(960, 560))); t0 = at("c2", "fast"); f = ease((T - t0) / 1.2); gone = clamp((T - at("c2", "hours")) / 1.2)
    for i in range(3):
        gx = lerp(2050, 1220 + i * 170, ease((t + .6) / 1.4)); gy = 330 + i * 150 - (i == 1) * 40
        germ(img, gx, gy, 62 * (1 - .6 * ease(gone)), T, GC[i], i, k=1 - ease(gone), seed=i)
        scout(img, lerp(-200, 330 + i * 170 + 520 * ease((T - t0 - .3) / 1.6), f), gy + 20, 88, T, look=1, seed=i * 1.9)
    plate(img, 960, 110, [SM("TEAM ONE  ·  THE FIRST RESPONDERS", SCOUTC, 5, 36)], pop(t, .2), pad=14)
    plate(img, 300, 850, [("FAST", 60, "sans-bold", AMB, 6)], pop(T, t0), pad=14)
    plate(img, 880, 850, [SF("the same response to every germ", 36)], pop(T, at("c2", "meets")), pad=14)
    plate(img, 1520, 850, [SF("often within hours", 36)], pop(T, at("c2", "often")), pad=14)


def magnifier(img, x, y, r=70):
    with Pen((x - r - 20, y - r - 20, x + r * 2.4, y + r * 2.4)).on(img) as p:
        p.line([(x + r * .7, y + r * .7), (x + r * 1.9, y + r * 1.9)], OUT, 26); p.line([(x + r * .7, y + r * .7), (x + r * 1.9, y + r * 1.9)], "#8a5a3a", 15)
        p.ell((x - r, y - r, x + r, y + r), (200, 230, 240, 70), 9); p.arc((x - r * .7, y - r * .7, x + r * .7, y + r * .7), 200, 260, "#ffffff", 6)


def ring_ys(img, cx, cy, r, n, k, T, color=OWN, s=.9):
    """Antibodies around a germ, each pointing its fork at it."""
    for i in range(n):
        a = i * 2 * math.pi / n + .4; rr = r + (1 - ease(clamp(k * 1.4 - i * .12))) * 220; kk = clamp(k * 2.2 - i * .2)
        if kk > 0: put(img, antibody_sp(color, s, int(-math.degrees(a) + 90)), cx + math.cos(a) * rr, cy + math.sin(a) * rr, alpha=kk)


def s_second(img, t, T, D):
    img.paste(soft("#2a2a36", "#0e0d14", glow_at=(960, 520), glow_c="#4a6a9a")); km = ease((T - at("c3", "makes")) / 1.4)
    germ(img, 1180, 520, 120, T, GC[0], 0, spin=False); ring_ys(img, 1180, 520, 235, 7, km, T)
    keeper(img, 540, 540, 165, T, expr="think" if km < .5 else "smile", look=1)
    if T > at("c3", "studies") and km < .2: magnifier(img, 860, 470, 74)
    plate(img, 960, 110, [SM("TEAM TWO  ·  THE LEARNERS", KEEPC, 5, 36)], pop(t, .2), pad=14)
    plate(img, 420, 850, [SF("slower, but it learns", 36)], pop(T, at("c3", "slower")), pad=14)
    plate(img, 1300, 850, [("antibodies made to fit this germ", 36, "serif-bold", OWN)], pop(T, at("c3", "antibodies")), pad=14, border=rgb(OWN))


def s_memory(img, t, T, D):
    img.paste(soft("#2a2a36", "#0e0d14", glow_at=(520, 520), glow_c="#4a6a9a")); keeper(img, 470, 540, 190, T, look=1)
    plate(img, 470, 160, [SM("MEMORY CELLS", KEEPC, 8, 44)], pop(T, at("c4", "memory")), pad=16)
    for j, (lab_, w, tt, c, note_, dur) in enumerate((("THE FIRST TIME", 760, at("c4", "first"), AMB, "may take days", 2.2), ("THE NEXT TIME", 110, at("c4", "next"), GREEN, "the body can react at once", .4))):
        y = 400 + j * 250; k = pop(T, tt)
        if k <= 0: continue
        text(img, 900, y - 70, lab_, 32, "sans-bold", CREAM, "lm", 6, alpha=k); g = ease((T - tt) / dur)
        with Pen((890, y - 40, 1700, y + 40)).on(img) as p: p.rbox((900, y - 26, 1680, y + 26), 12, (40, 40, 52), 3); p.rbox((900, y - 26, 900 + max(30, w * g), y + 26), 12, c, 3)
        text(img, 900, y + 66, note_, 38, "serif-italic", CREAM, "lm", alpha=pop(T, tt + .3))
    small(img, "Source: IQWiG (Germany), “The innate and adaptive immune systems”", pop(T, at("c4", "next") + .5), 900, 1290)


# ------------------------------------------------------------------ IV. Lessons
def s_clinic(img, t, T, D):
    img.paste(clinic()); chibi(img, DOCTOR, 1240, 930, h=560, T=T, face=-1, expr="smile", arms="hold", talk=False)
    held(img, MOTHER, 760, 930, 540, T, 1, "smile", "open")
    plate(img, 700, 150, [SM("A VACCINE WORKS LIKE", CREAM, 6, 34), ("A REHEARSAL", 84, "sans-bold", OWN, 6)], pop(T, at("d1", "rehearsal", lead=.5)), pad=20)


def practice(img, x, y, r, T, k=1.0):
    """The practice germ: pale, with a dashed ring, plainly not the real thing."""
    germ(img, x, y, r, T, "#e6ddf0", 0, k=k, expr="smile", spin=False)
    with Pen((x - r * 1.9, y - r * 1.9, x + r * 1.9, y + r * 1.9)).on(img) as p:
        for i in range(24):
            if i % 2 == 0: p.arc((x - r * 1.75, y - r * 1.75, x + r * 1.75, y + r * 1.75), i * 15, i * 15 + 10, rgb(CREAM) + (int(220 * clamp(k)),), 5)


def s_rehearse(img, t, T, D):
    img.paste(soft("#263430", "#0b100e", glow_at=(960, 500), glow_c="#3a8a7a")); km = ease((T - at("d1", "learns")) / 1.6)
    practice(img, 1180, 470, 105, T); ring_ys(img, 1180, 470, 250, 7, km, T)
    keeper(img, 520, 490, 160, T, expr="think" if km < .5 else "smile", look=1)
    plate(img, 1180, 110, [SM("AN IMITATION OF AN INFECTION", CREAM, 4, 30)], pop(t, .15), pad=12)
    k2 = pop(T, at("d1", "without"))
    plate(img, 960, 795, [SF("The body learns to defend itself", 40), ("without the dangers of the real disease", 40, "serif-bold", OWN)], k2, pad=18, border=rgb(OWN))
    small(img, "Sources: CDC, WHO, NHS", k2, 908, 960)


def s_ready2(img, t, T, D):
    img.paste(soft("#263430", "#0b100e", glow_at=(960, 500), glow_c="#3a8a7a")); keeper(img, 420, 600, 160, T, look=1)
    chibi(img, TODDLER, 1440, 860, h=430, T=T, expr="smile", arms="hips")
    with Pen((1300, 330, 1580, 900)).on(img) as p: shield(p, 1440, 640, 1.35, OWN, 5, .25)
    plate(img, 960, 150, [SM("MEMORY MADE", OWN, 10, 56)], pop(T, at("d2", "memory")), pad=18); tick(img, 1330, 150, 40, pop(T, at("d2", "made")))
    plate(img, 960, 330, [SF("ready before ever meeting the germ", 40)], pop(T, at("d2", "ready")), pad=16)


def s_real(img, t, T, D):
    img.paste(corkboard(dim=.92)); k1 = pop(t, .15); k2 = pop(T, at("d3", "risks", lead=.6))
    pinned(img, note("A VACCINE", ["A rehearsal.", "Memory, without the disease."], 520, head_color="#1f6a5a", size=36), 500, 330, -3, k1)
    pinned(img, note("A REAL INFECTION", ["Teaches too,", "but the lesson comes with the risks of the illness."], 560, size=36), 1380, 350, 2.5, pop(T, at("d3", "real")))
    k3 = pop(T, at("d3", "never", lead=.4))
    plate(img, 960, 730, [("NEVER EXPOSE A CHILD", 60, "sans-bold", AMB, 4), ("TO AN ILLNESS ON PURPOSE", 60, "sans-bold", AMB, 4)], k3, pad=24, border=rgb(AMB))
    small(img, "CDC “strongly recommends against” chickenpox parties, for example", k3, 905, 960, 30)


def s_hundreds(img, t, T, D):
    img.paste(soft(*WARMB, glow_at=(960, 380))); t0 = at("d4", "hundreds")
    for i in range(36):
        x = 200 + (i % 12) * 138 + (i // 12 % 2) * 40; y = 130 + (i // 12) * 135; k = pop(T, (S("d4") + rnd("h", i) * 2.2) if i % 4 == 1 else t0 + rnd("h", i) * 1.6, .3)
        germ(img, x, y, 36, T, (GC + ("#e8c46a", "#7ac4d8", "#d88ab4"))[i % 6], i % 3, k=k, seed=i * 1.3)
    chibi(img, TODDLER, 420, 950, h=360, T=T, expr="surprised", face=1)
    plate(img, 1150, 640, [("HUNDREDS", 96, "sans-bold", AMB, 6), SM("OF DIFFERENT COLD VIRUSES", CREAM, 5, 34)], pop(T, t0), pad=18)
    plate(img, 1150, 860, [IT("to a small child, every one is new", 40, CREAM)], pop(T, at("d4", "every")), pad=14)


def s_colds(img, t, T, D):
    img.paste(soft(*WARMB, glow_at=(960, 380))); t0 = at("d5", "five")
    chibi(img, TODDLER, 250, 940, h=340, T=T, expr="neutral", face=1); tissue(img, 420, 930, 1.4)
    slam(img, "5 to 8", T - t0, size=230, y=230, color=AMB)
    plate(img, 960, 440, [SM("COLDS A YEAR, ON AVERAGE", CREAM, 8, 44), IT("NHS (United Kingdom)", 32)], pop(T, at("d5", "colds")), pad=16)
    plate(img, 1060, 660, [SF("“around 8 to 10 colds” in the first two years", 38), IT("American Academy of Pediatrics", 30)], pop(T, at("d5", "according")), pad=16)
    plate(img, 1060, 850, [SF("In child care, or with school-age siblings: even more", 36)], pop(T, at("d5", "care", lead=.6)), pad=14)


def s_normal(img, t, T, D):
    img.paste(living(blur=3, dim=.9, window="day")); chibi(img, MOTHER, 420, 940, h=540, T=T, face=1, expr="smile", arms="down")
    chibi(img, TODDLER, 720, 945, h=340, T=T, face=0, expr="smile", arms="wave"); tissue(img, 900, 935, 1.4)
    stamp(img, 1380, 250, "NORMAL", T, at("d6", "normal"), 90, "#2f7a3a", -6)
    plate(img, 1400, 500, [SF("and nobody’s fault", 48)], pop(T, at("d6", "nobody's")), pad=18)
    plate(img, 1400, 720, [SF("“They gradually build up immunity", 36), SF("and get fewer colds.”", 36), IT("NHS", 30)], pop(T, at("d6", "cold")), pad=18)


# ------------------------------------------------------------------ V. Tiny Passengers
MC = ("#8fc46a", "#7ac4d8", "#e8c46a", "#d8a0c8")
GUT = [(1010, 330), (1200, 290), (1420, 330), (1500, 440), (1380, 520), (1160, 500), (1020, 580), (1080, 700), (1280, 730), (1470, 690)]


@static
def gut_base():
    im = soft(*ROSEB, glow_at=(1250, 520), glow_c="#b8605a", glow_r=700).copy(); p = Pen((860, 120, 1640, 920))
    p.ell((900, 160, 1600, 860), "#3a1f24", 6); pts = smooth(GUT, 10, False); p.line(pts, OUT, 96); p.line(pts, "#e89a8a", 82); p.line(pts, "#f2b8a8", 40)
    pen_to(im, p); return im


def s_gut(img, t, T, D):
    img.paste(gut_base()); baby(img, 440, 900, 520, "sit", T=T, expr="smile")
    lab(img, (430, 700), (900, 510), [], 0); t0 = at("e1", "passengers")
    with Pen((440, 500, 920, 780)).on(img) as p: p.line([(500, 750), (905, 620)], OUT, 7); p.line([(500, 750), (905, 620)], CREAM, 3)
    pts = smooth(GUT, 10, False)
    for i in range(16):
        q = pts[int((i + .5) / 16 * (len(pts) - 1))]; k = pop(T, t0 + i * .22, .3)
        germ(img, q[0] + (rnd("gx", i) - .5) * 30, q[1] + (rnd("gy", i) - .5) * 30, 24, T, MC[i % 4], 1 + i % 2, k=k, expr="smile", seed=i * 1.1)
    plate(img, 440, 150, [SM("THE GUT", ROSE, 8, 40), SM("MICROBIOME", ROSE, 8, 40)], pop(T, at("e1", "microbes")), pad=16)
    small(img, "A sketch, not to scale", pop(t, .6), 925, 1250)


def s_train(img, t, T, D):
    img.paste(soft(*ROSEB, glow_at=(960, 560), glow_c="#b8605a"))
    for i in range(5): germ(img, 330 + i * 130, 560 + 40 * math.sin(i * 1.9), 50, T, MC[i % 4], 1 + i % 2, expr="smile", seed=i * 1.1)
    scout(img, 1280, 560, 115, T, look=-1); keeper(img, 1580, 560, 115, T, look=-1)
    arrow(img, (960, 560), (1120, 560), CREAM, pop(T, at("e2", "train")), 8, 26)
    plate(img, 960, 170, [SM("RESEARCH SUGGESTS", ROSE, 8, 34), SF("gut microbes help to train the young immune system", 44)], pop(T, at("e2", "suggests")), pad=20)
    small(img, "Much of this evidence comes from laboratory and animal studies", pop(T, at("e2", "train")), 860, 960, 32)


@static
def strip(w=1100, h=190):
    p = Pen((0, 0, w, h)); p.rect((3, 3, w - 3, h - 3), "#efe6cf", 3); return p.image()


def s_board(img, t, T, D):
    img.paste(corkboard(dim=.92))
    pinned(img, note("ESTABLISHED", ["Microbes settle in a baby’s gut from birth."], 480, head_color="#1f6a5a", size=36), 380, 370, -3, pop(t, .1))
    pinned(img, note("LINKED IN STUDIES", ["How a baby is born and fed is linked to which microbes they carry."], 520, head_color="#8a5a12", size=36), 960, 400, 2, pop(T, at("e3", "link")))
    pinned(img, note("NOT YET KNOWN", ["What those differences mean for later health."], 480, size=36), 1540, 370, -2, pop(T, at("e3", "what")))
    string(img, (380, 220), (960, 236), pop(T, at("e3", "link") + .2)); string(img, (960, 236), (1540, 220), pop(T, at("e3", "what") + .2))
    place(img, strip(), 960, 780, -3, alpha=pop(T, at("e3", "still") - .3)); stamp(img, 960, 780, "STILL BEING STUDIED", T, at("e3", "still"), 62, RED, -3)


def s_dirt(img, t, T, D):
    img.paste(park(blur=3, dim=.85)); chibi(img, TODDLER, 330, 940, h=350, T=T, expr="smile", arms="up", face=1); chibi(img, FRIEND, 640, 945, h=370, T=T, expr="smile", arms="wave", face=-1)
    plate(img, 1300, 230, [SF("“Dirt and germs build immunity”", 46)], pop(t, .2), pad=18)
    stamp(img, 1300, 390, "NOT SETTLED SCIENCE", T, at("e4", "not"), 60, RED, -4)
    k1 = pop(T, at("e4", "playing")); k2 = pop(T, at("e4", "skipping"))
    plate(img, 1380, 590, [SF("Playing outside", 46)], k1, pad=18); tick(img, 1090, 590, 36, k1)
    plate(img, 1380, 750, [SF("Skipping handwashing", 46)], k2, pad=18); cross(img, 1040, 750, 32, k2)
    small(img, "Sources: Bloomfield et al., 2016 and 2019 (Royal Society for Public Health)", k2, 890, 1330, 26)


@static
def jar_sp(label, color="#7a5a8a", w=230, h=330, cap="#e8e0d0"):
    p = Pen((0, 0, w + 10, h + 10)); p.rbox((20, 60, w - 10, h), 26, color, 5)
    p.inside([(20, 60), (w - 10, 60), (w - 10, h), (20, h)], [([(w * .68, 60), (w, 60), (w, h), (w * .6, h)], shade(color, .76))]); p.rbox((20, 60, w - 10, h), 26, None, 5)
    p.rbox((40, 8, w - 30, 66), 10, cap, 5); p.rect((34, 130, w - 24, 250), "#f3ead8", 4)
    rows = label.split("|"); n = len(rows)
    fs = min(34, (w - 78) / (max(len(r) for r in rows) * .62))
    for i, r in enumerate(rows): p.text(w / 2 + 5, 190 + (i - (n - 1) / 2) * fs * 1.3, r, fs, "sans-bold", INKC)
    return p.image()


@static
def probio_base():
    im = tabletop(kind="cloth", wood="#5a6a5a").copy(); place(im, jar_sp("PROBIOTICS", "#6a8a7a", 290, 380), 430, 520, -6)
    return im


def s_probio(img, t, T, D):
    img.paste(probio_base()); k = pop(T, at("e5", "evidence"))
    place(img, note("THE EVIDENCE SO FAR", ["Limited.", "“We still don’t know which probiotics are helpful and which are not.”"], 760, size=40, foot="U.S. National Institutes of Health (NCCIH)", head_color="#8a5a12"), 1160, 500, 3, alpha=k)


# ------------------------------------------------------------------ VI. What Really Helps
def s_basics(img, t, T, D):
    img.paste(clinic(blur=8, dim=.66)); bust(img, DOCTOR, 500, 1090, h=780, T=T, face=1, expr="smile", light=-1, talk=False)
    plate(img, 1330, 300, [SM("WHAT REALLY HELPS?", CREAM, 6, 40)], pop(t, .2), pad=18)
    plate(img, 1330, 560, [("STICK TO", 96, "sans-bold", AMB, 6), ("THE BASICS", 96, "sans-bold", AMB, 6)], pop(T, at("f1", "stick")), pad=24)
    small(img, "American Academy of Pediatrics, 2026", pop(T, at("f1", "stick") + .4), 790, 1330, 32)


@static
def icon(kind):
    p = Pen((0, 0, 400, 400)); c = 200
    if kind == 0:                                                           # a calendar with ticks
        p.rbox((70, 90, 330, 330), 16, "#f3ead8", 6); p.rect((70, 90, 330, 150), "#c8553c", 6)
        for x in (130, 270): p.rbox((x - 9, 66, x + 9, 112), 6, "#8a8a8a", 4)
        for i, (x, y) in enumerate(((120, 195), (200, 195), (280, 195), (120, 270), (200, 270))): p.line([(x - 18, y), (x - 5, y + 16), (x + 20, y - 16)], "#3f8a4a", 9)
        p.rbox((255, 247, 305, 293), 6, None, 4, (150, 138, 120))
    elif kind == 1:                                                         # a plate of fruit and vegetables
        p.ell((50, 110, 350, 340), "#f3ead8", 6); p.ell((90, 145, 310, 305), "#e6dcc4", 3)
        p.ell((110, 170, 200, 260), "#d8423a", 5); p.line([(155, 172), (162, 150)], OUT, 5); p.blob([(162, 150), (184, 138), (190, 156)], "#5fae4a", 3)
        p.poly([(210, 290), (300, 200), (318, 218)], "#f08a2c", 5); p.blob([(300, 200), (318, 172), (330, 196), (340, 190), (322, 220)], "#5fae4a", 3)
        for i in range(3): p.ell((205 + i * 22, 160 - (i % 2) * 14, 239 + i * 22, 194 - (i % 2) * 14), "#6a4a9a", 4)
        p.blob([(120, 280), (150, 262), (190, 276), (180, 300), (136, 302)], "#5fae4a", 4)
    elif kind == 2:                                                         # a moon and stars
        p.ell((90, 80, 310, 300), "#f2d98a", 6); p.ell((150, 60, 340, 250), (0, 0, 0, 0), 0)
        im = p.image(); hole = Image.new("L", im.size, 0); ImageDraw.Draw(hole).ellipse([156, 58, 346, 248], fill=255); im.paste((0, 0, 0, 0), (0, 0), hole)
        q = Pen((0, 0, 400, 400)); q.arc((156, 58, 346, 248), 95, 215, OUT, 6)
        for x, y, s in ((290, 120, 34), (240, 190, 26), (320, 240, 22)): q.text(x, y, "z", s * 2, "sans-bold", CREAM)
        im.alpha_composite(q.image()); return im
    elif kind == 3:                                                         # a ball and the sun
        p.ell((240, 50, 340, 150), "#f2c14a", 5)
        for i in range(8): a = i * math.pi / 4; p.line([(290 + math.cos(a) * 62, 100 + math.sin(a) * 62), (290 + math.cos(a) * 82, 100 + math.sin(a) * 82)], "#f2c14a", 7)
        p.ell((70, 150, 260, 340), "#e2574c", 6); p.inside([(165 + math.cos(i / 12 * 6.283) * 95, 245 + math.sin(i / 12 * 6.283) * 95) for i in range(12)], [([(70, 220), (260, 190), (260, 250), (70, 280)], "#f3ead8")]); p.ell((70, 150, 260, 340), None, 6)
        p.line([(40, 350), (360, 350)], "#5fae4a", 10)
    elif kind == 4:                                                         # hands and soap bubbles
        for d, x in ((-1, 150), (1, 250)):
            p.rbox((x - 52, 170, x + 52, 330), 40, SKIN, 6)
            for i in range(4): p.rbox((x - 50 + i * 26, 110 + abs(i - 1.5) * 14, x - 28 + i * 26, 210), 11, SKIN, 5)
        for x, y, r in ((200, 120, 34), (120, 80, 22), (290, 86, 26), (200, 250, 28), (160, 190, 18), (250, 200, 20)): p.ell((x - r, y - r, x + r, y + r), (200, 235, 245, 150), 4, "#ffffff"); p.arc((x - r * .6, y - r * .6, x + r * .6, y + r * .6), 200, 260, "#ffffff", 4)
    elif kind == 5:                                                         # a home with clean air
        p.poly([(200, 70), (350, 190), (50, 190)], "#c8553c", 6); p.rect((90, 190, 310, 340), "#f3ead8", 6); p.rbox((175, 250, 225, 340), 6, "#8a5a3a", 5)
        p.rect((110, 215, 160, 265), "#9fc6d8", 4); p.rect((240, 215, 290, 265), "#9fc6d8", 4)
        p.blob([(180, 150), (200, 128), (220, 150), (200, 176)], "#5fae4a", 4)
    else:                                                                   # a telephone
        p.rbox((120, 50, 280, 350), 26, "#3a4a5a", 6); p.rbox((138, 84, 262, 300), 8, "#9fd8c8", 4); p.ell((186, 312, 214, 340), "#c8c8c8", 3)
        p.rect((182, 140, 218, 244), "#f3ead8", 0); p.rect((148, 174, 252, 210), "#f3ead8", 0)
    return p.image()


def checklist(img, T, head, rows, times, subs, icons, hc=OWN, mark=True, source="", x0=800, size=40, y0=215, dy=118):
    """The rows of a list arrive one by one; the row being spoken is lit and its picture and small print are shown on the left."""
    cur = max([i for i, tt in enumerate(times) if T >= tt - .25] or [-1])
    with Pen((150, 200, 720, 770)).on(img) as p: p.ell((180, 230, 690, 740), (30, 24, 22), 6, rgb(hc))
    if cur >= 0:
        k = pop(T, times[cur] - .25); put(img, icon(icons[cur]), 435, 485 + (1 - k) * 14, alpha=k)
        for j, l in enumerate(wrap(subs[cur], 40, "serif-bold", 640)): text(img, 435, 812 + j * 50, l, 40, "serif-bold", CREAM, alpha=k)
    text(img, x0, 110, head, 40, "sans-bold", hc, "lm", 6)
    for i, (r, tt) in enumerate(zip(rows, times)):
        k = pop(T, tt - .25); y = y0 + i * dy
        if k <= 0: continue
        on = i == cur
        plate(img, x0, y, [(r, size, "serif-bold", AMB if on else CREAM)], k, "lm", pad=18, border=rgb(AMB) if on else (120, 108, 88))
        if mark and not on: tick(img, x0 - 50, y, 22, 1, GREEN, 8)
    if source: small(img, source, 1, 925, 1290, 26)


HELP_ROWS = ("Recommended vaccines, on time", "Nutritious meals", "Plenty of sleep", "Active play every day", "Washing hands with soap", "A smoke-free home and car")
HELP_SUBS = ("Ask your child’s doctor which are due where you live", "With plenty of fruit and vegetables", "Enough sleep for their age", "Outdoors when you can: good for body and mind",
             "It helps stop infections spreading", "No tobacco smoke around children")


def s_help(img, t, T, D):
    img.paste(soft(*WARMB, glow_at=(435, 485)))
    checklist(img, T, "WHAT HELPS", HELP_ROWS, (S("f2"), S("f3"), S("f4"), S("f5"), S("f6"), at("f6", "and", lead=0) + .25), HELP_SUBS, (0, 1, 2, 3, 4, 5),
              source="Sources: American Academy of Pediatrics, WHO, NHS, CDC")


@static
def supp_base():
    im = tabletop(kind="wood").copy()
    for i, (x, c, r) in enumerate(((300, "#c8553c", -8), (560, "#3d6a9c", 4), (800, "#7a5a8a", -3))): place(im, jar_sp("IMMUNE|BOOST ?", c), x, 470 + (i % 2) * 40, r)
    return im


def s_supp(img, t, T, D):
    img.paste(supp_base()); k = pop(T, at("f7", "american"))
    place(img, note("AMERICAN ACADEMY OF PEDIATRICS", ["“...there’s no evidence that supplements boost immunity or prevent serious illnesses.”"], 700, size=40, head_color="#8a5a12", head_size=30, foot="healthychildren.org, April 2026"), 1340, 430, 3, alpha=k)
    stamp(img, 560, 810, "NO EVIDENCE", T, at("f7", "no"), 84, "#e2574c", -5)


def orange(p, x, y, r):
    p.ell((x - r, y - r, x + r, y + r), "#f08a2c", 6); p.chord((x - r, y - r, x + r, y + r), -50, 70, shade("#f08a2c", .8)); p.ell((x - r, y - r, x + r, y + r), None, 6)
    p.blob([(x - 6, y - r + 4), (x + 30, y - r - 26), (x + 44, y - r + 2)], "#5fae4a", 4)


@static
def vitc_base():
    im = tabletop(kind="cloth", wood="#6a5a4a").copy(); place(im, jar_sp("VITAMIN C", "#e8a03a"), 330, 500, -5); p = Pen((480, 420, 760, 700)); orange(p, 620, 580, 100); pen_to(im, p)
    return im


def s_vitc(img, t, T, D):
    img.paste(vitc_base())
    plate(img, 1340, 240, [SF("Stops children catching colds?", 46)], pop(T, at("f8", "does")), pad=18)
    big(img, 1340, 420, "NO", 190, AMB, pop(T, at("f8", "not")), "sans-bold")
    plate(img, 1340, 640, [SF("Taken regularly, it may shorten", 34), SF("a cold slightly", 34), IT("Cochrane review; U.S. National Institutes of Health", 26)], pop(T, at("f8", "children")), pad=16)
    plate(img, 1340, 850, [SF("Best source: fruit and vegetables", 34), IT("American Academy of Pediatrics", 26)], pop(T, at("f8", "colds", lead=.6)), pad=14)


@static
def vitd_base():
    im = tabletop(kind="cloth", wood="#4a5a6a").copy(); place(im, jar_sp("VITAMIN D", "#d8b23a", 200, 300), 400, 560, 4); glow(im, 400, 250, 300, "#ffd98a", .7); p = Pen((250, 100, 550, 400))
    p.ell((330, 180, 470, 320), "#f2c14a", 6)
    for i in range(10): a = i * math.pi / 5; p.line([(400 + math.cos(a) * 90, 250 + math.sin(a) * 90), (400 + math.cos(a) * 124, 250 + math.sin(a) * 124)], "#f2c14a", 9)
    pen_to(im, p); return im


def s_vitd(img, t, T, D):
    img.paste(vitd_base())
    plate(img, 1300, 220, [("VITAMIN D", 84, "sans-bold", GOLD, 6), SM("IS DIFFERENT", CREAM, 8, 36)], pop(t, .15), pad=20)
    plate(img, 1300, 500, [SF("In the US and the UK, advised for", 40), SF("many babies and young children", 40)], pop(T, at("f9", "countries")), pad=18)
    plate(img, 1300, 730, [("mainly for healthy bones", 44, "serif-bold", GOLD)], pop(T, at("f9", "mainly")), pad=16, border=rgb(GOLD))
    small(img, "Sources: NHS, CDC, American Academy of Pediatrics", pop(T, at("f9", "mainly") + .4), 850, 1300)


NA = [(60, 250), (200, 170), (420, 150), (640, 200), (700, 300), (640, 380), (600, 470), (560, 560), (500, 640), (470, 760), (420, 700), (330, 660), (220, 600), (120, 480), (60, 380)]
GB = [(1330, 250), (1380, 200), (1420, 260), (1400, 330), (1450, 400), (1470, 480), (1400, 520), (1320, 500), (1350, 420), (1310, 340)]
EU = [(1500, 560), (1600, 500), (1760, 470), (1900, 460), (1900, 900), (1560, 900), (1520, 780), (1450, 700), (1480, 620)]


@static
def map_sheet():
    return map_base(lands=[NA, GB, EU], names=[("UNITED STATES", 360, 290, 30), ("UNITED KINGDOM", 1640, 300, 26)], seas=[("ATLANTIC OCEAN", 1000, 300, 40)], compass=(960, 520), dim=.96)


def s_map(img, t, T, D):
    img.paste(map_sheet()); k1 = pop(t, .3); k2 = pop(t, .9)
    pin(img, 400, 440, clamp(t / .5)); pin(img, 1390, 380, clamp((t - .6) / .5))
    place(img, note("UNITED STATES", ["Advised for breastfed babies, and babies who drink little formula."], 440, size=30, pinned=False, foot="American Academy of Pediatrics, CDC", head_size=28), 290, 720, -2, alpha=k1)
    place(img, note("UNITED KINGDOM", ["Advised for breastfed babies from birth, and for all children aged 1 to 4."], 440, size=30, pinned=False, foot="NHS", head_size=28), 1630, 720, 2, alpha=k2)
    plate(img, 960, 110, [SM("THE ADVICE VARIES BY COUNTRY", CREAM, 6, 38)], pop(t, .1), pad=16)
    plate(img, 960, 850, [("ASK YOUR CHILD’S DOCTOR", 44, "sans-bold", AMB, 3), SF("before giving any supplement", 36)], pop(T, at("f9", "ask")), pad=18, border=rgb(AMB))


# ------------------------------------------------------------------ VII. When to Call the Doctor
def s_pass(img, t, T, D):
    img.paste(living(blur=3, dim=.9, window="dusk")); chibi(img, FATHER, 430, 940, h=560, T=T, face=1, expr="smile", arms="hold")
    chibi(img, TODDLER, 730, 945, h=340, T=T, face=0, expr="neutral"); tissue(img, 900, 935, 1.4)
    plate(img, 1380, 290, [SF("A fever is usually harmless:", 44), SF("it can be a sign that the", 44), SF("immune system is working", 44), IT("American Academy of Pediatrics", 28)], pop(T, S("g1")), pad=20)
    plate(img, 1380, 690, [SM("BUT SOME SIGNS MEAN", CREAM, 6, 32), ("GET MEDICAL", 70, "sans-bold", AMB, 4), ("HELP NOW", 70, "sans-bold", AMB, 4)], pop(T, at("g1", "but")), pad=22, border=rgb(AMB))


SIGN_ROWS = ("Fever in a baby under 3 months", "Fast or difficult breathing", "Blue, grey, pale or blotchy skin or lips", "A rash that does not fade when pressed", "Very hard to wake", "A baby who is not feeding")
SIGN_SUBS = ("38°C (100.4°F) or higher", "Grunting, or the tummy sucking in with each breath", "On brown or black skin, check the palms and the soles of the feet", "Press a clear glass against it",
             "Or cannot be woken", "Or no wet nappy (diaper) in 12 hours")


def s_signs(img, t, T, D):
    img.paste(soft("#3a2c20", "#150e0a", glow_at=(435, 485), glow_c="#a8763a"))
    checklist(img, T, "GET MEDICAL HELP NOW FOR", SIGN_ROWS, (S("g2"), S("g3"), at("g3", "skin", lead=0), S("g4"), at("g4", "child", lead=0), at("g4", "baby", lead=0)), SIGN_SUBS, (6,) * 6,
              hc=AMB, mark=False, source="Not a complete list · Sources: NHS, American Academy of Pediatrics", x0=780, size=38)


def s_trust(img, t, T, D):
    img.paste(living(blur=8, dim=.7, window="dusk")); bust(img, MOTHER, 560, 1090, h=800, T=T, face=1, expr="smile", light=-1)
    plate(img, 1340, 330, [("TRUST YOUR", 84, "sans-bold", AMB, 6), ("INSTINCTS", 84, "sans-bold", AMB, 6)], pop(T, at("g5", "trust")), pad=24)
    plate(img, 1340, 660, [SF("If you think something is", 40), SF("seriously wrong, ask for help", 40), IT("NHS", 30)], pop(T, at("g5", "if")), pad=18)


# ------------------------------------------------------------------ the close
@static
def school_base():
    im = park().copy(); p = Pen((1050, 330, 1800, 840))
    p.rect((1120, 520, 1740, 830), "#d8a070", 5); p.poly([(1090, 520), (1430, 380), (1770, 520)], "#a8483a", 5); p.rbox((1380, 660, 1480, 830), 8, "#6a4a3a", 5)
    for x in (1180, 1280, 1540, 1640): p.rect((x, 590, x + 70, 670), "#bfe0ee", 4)
    p.rect((1400, 440, 1460, 500), "#f3ead8", 4); p.text(1430, 556, "SCHOOL", 30, "sans-bold", INKC, track=4)
    pen_to(im, p); return im


def backpack(img, x, y, s=1.0):
    with Pen((x - 50 * s, y - 60 * s, x + 50 * s, y + 60 * s)).on(img) as p: p.rbox((x - 34 * s, y - 44 * s, x + 34 * s, y + 44 * s), 16 * s, "#c8553c", 4 * s); p.rbox((x - 22 * s, y, x + 22 * s, y + 30 * s), 6 * s, "#a8402e", 3 * s)


def s_school(img, t, T, D):
    img.paste(school_base()); x = lerp(420, 800, ease(t / D)); chibi(img, MOTHER, 250, 950, h=520, T=T, face=1, expr="smile", arms="wave")
    backpack(img, x - 62, 800, 1.1); chibi(img, SAM, x, 955, h=400, T=T, face=1, walk=True, expr="smile")
    chibi(img, FRIEND, 1080, 950, h=390, T=T, face=-1, expr="smile", arms="wave")
    plate(img, 620, 150, [SM("SAM IS FIVE", AMB, 10, 50)], pop(T, at("h1", "five")), pad=18)


def s_built(img, t, T, D):
    img.paste(soft(*WARMB, glow_at=(960, 560), glow_c="#3a8a7a")); gone = ease((T - at("h2", "long")) / 1.2); kb = ease((T - at("h2", "built")) / 1.4)
    with Pen((640, 150, 1280, 960)).on(img) as p:
        if gone < 1: shield(p, 960, 590, 2.45, GOLD, 4, .5 * (1 - gone))
        if kb > 0: shield(p, 960, 590, 2.45, OWN, 6, .45 * kb)
    chibi(img, SAM, 960, 900, h=480, T=T, expr="smile", arms="hips"); scout(img, 420, 620, 110, T, look=1); keeper(img, 1500, 620, 110, T, look=-1)
    plate(img, 960, 100, [SM("THE SHIELD THAT SAM BUILT", OWN, 8, 44)], pop(T, at("h2", "built")), pad=16)
    plate(img, 420, 850, [SF("cold by cold", 40)], pop(T, at("h2", "cold")), pad=14); plate(img, 1500, 850, [SF("vaccine by vaccine", 40)], pop(T, at("h2", "vaccine")), pad=14)


def s_fewer(img, t, T, D):
    img.paste(park(blur=3, dim=.88)); chibi(img, SAM, 420, 945, h=420, T=T, expr="smile", arms="up", face=1); chibi(img, FRIEND, 760, 945, h=390, T=T, expr="smile", arms="up", face=-1)
    plate(img, 1380, 420, [("FEWER COLDS", 76, "sans-bold", GREEN, 4), SF("as immunity builds up", 40), IT("NHS", 30)], pop(T, at("h3", "colds")), pad=22)


@static
def end_base():
    return park(blur=2, dim=.8, sky="sunset", sun=(960, 640))


def s_end(img, t, T, D):
    img.paste(end_base()); chibi(img, MOTHER, 700, 950, h=470, T=T, face=1, expr="smile"); chibi(img, FATHER, 1220, 950, h=490, T=T, face=-1, expr="smile")
    chibi(img, SAM, 960, 955, h=340, T=T, expr="smile", arms="wave"); scout(img, 300, 700, 70, T, look=1); keeper(img, 1620, 700, 70, T, look=-1)
    k1 = pop(T, S("h4") + .1, .6); k2 = pop(T, at("h4", "you", 1), .6)
    big(img, 960, 190, "You do not need to boost it.", 84, CREAM, k1); big(img, 960, 330, "You are already helping it grow.", 96, AMB, k2)


SRC = ("Sources: NHS (United Kingdom); American Academy of Pediatrics (healthychildren.org); CDC; WHO; U.S. National Institutes of Health (NCCIH, Office of Dietary "
       "Supplements); IQWiG (informedhealth.org); Cochrane reviews; Palmeira et al., 2012; Heikkinen and Järvinen, 2003; Gensollen et al., 2016; Stewart et al., 2018; "
       "Shao et al., 2019; Bloomfield et al., 2016 and 2019. The full list, with links, is in the film’s research notes.")


def s_sources(img, t, T, D):
    img.paste(soft("#2a1e18", "#0c0806", glow_at=(960, 300), glow_c="#7a4a2a")); k = ease(t / .5)
    text(img, 960, 110, "TINY DEFENDERS", 80, "old", CREAM, alpha=k)
    plate(img, 960, 290, [("GENERAL INFORMATION, NOT MEDICAL ADVICE", 50, "sans-bold", AMB, 3), ("For your own child, talk to your child’s doctor.", 46, "serif-bold", CREAM)], ease((t - .2) / .5), pad=24, border=rgb(AMB))
    for i, l in enumerate(wrap(SRC, 30, "serif", 1560)): text(img, 960, 480 + i * 46, l, 30, "serif", CREAM, alpha=ease((t - .5) / .5))
    text(img, 960, 800, "Sources checked on 11 December 2026. Advice differs between countries: follow your own country’s guidance.", 30, "serif-italic", GREY, alpha=ease((t - .8) / .5))
    text(img, 960, 850, "Sam and Sam’s family are invented; no real person is drawn. The cells are characters and the diagrams are sketches.", 30, "serif-italic", GREY, alpha=ease((t - .8) / .5))


# ------------------------------------------------------------------ the shot list
SHOTS = [
    shot(0, s_title, cam="still", grade="neutral", vig=.35),               # the title and the hook open the film, and return after the cold open
    shot(S("o1") - .5, s_cold, cam="in", grade="warm", trans="dissolve", tag="A WINTER EVENING"),
    shot(S("o2") - .2, s_ask, cam="in", grade="warm"),
    shot(S("o3") - .2, s_no, cam="in", grade="neutral"),
    shot(Wd("o3", "this") - .2, s_title, cam="still", grade="neutral", trans="flash", vig=.35),
    shot(S("o4") - .4, s_notice, cam="in", grade="neutral", trans="dissolve"),
    shot(C("a1"), card("I", "A Borrowed Shield", "sun"), cam="still", grade="card", trans="black"),
    shot(S("a1"), s_before, cam="in", grade="neutral", trans="black", tag="BEFORE BIRTH"),
    shot(S("a2") - .2, s_placenta, cam="still", grade="neutral", trans="dissolve"),
    shot(S("a3") - .2, s_shield, cam="in", grade="neutral", trans="dissolve"),
    shot(S("a4") - .2, s_early, cam="still", grade="neutral", trans="dissolve"),
    shot(C("b1"), card("II", "First Milk", "wave"), cam="still", grade="card", trans="black"),
    shot(S("b1"), s_milk, cam="in", grade="warm", trans="black", tag="THE FIRST DAYS"),
    shot(S("b2") - .2, s_formula, cam="in", grade="warm"),
    shot(S("b3") - .2, s_ready, cam="in", grade="neutral", trans="dissolve"),
    shot(S("b4") - .2, s_fade, cam="still", grade="neutral", trans="dissolve"),
    shot(S("b5") - .2, s_own, cam="right", grade="warm", tag="THE FIRST MONTHS"),
    shot(C("c1"), card("III", "Two Teams", "star"), cam="still", grade="card", trans="black"),
    shot(S("c1"), s_teams, cam="in", grade="neutral", trans="black"),
    shot(S("c2") - .2, s_first, cam="still", grade="neutral"),
    shot(S("c3") - .2, s_second, cam="in", grade="neutral", trans="dissolve"),
    shot(S("c4") - .2, s_memory, cam="still", grade="neutral"),
    shot(C("d1"), card("IV", "Lessons", "bird"), cam="still", grade="card", trans="black"),
    shot(S("d1"), s_clinic, cam="in", grade="dawn", trans="black", tag="AT THE DOCTOR’S"),
    shot(at("d1", "it"), s_rehearse, cam="still", grade="neutral", trans="dissolve"),
    shot(S("d2") - .2, s_ready2, cam="in", grade="neutral"),
    shot(S("d3") - .2, s_real, cam="left", grade="warm"),
    shot(S("d4") - .2, s_hundreds, cam="still", grade="neutral"),
    shot(S("d5") - .2, s_colds, cam="in", grade="neutral"),
    shot(S("d6") - .2, s_normal, cam="in", grade="warm"),
    shot(C("e1"), card("V", "Tiny Passengers", "gear"), cam="still", grade="card", trans="black"),
    shot(S("e1"), s_gut, cam="still", grade="neutral", trans="black"),
    shot(S("e2") - .2, s_train, cam="in", grade="neutral"),
    shot(S("e3") - .2, s_board, cam="right", grade="warm"),
    shot(S("e4") - .2, s_dirt, cam="in", grade="dawn", tag="IN THE PARK"),
    shot(S("e5") - .2, s_probio, cam="left", grade="warm"),
    shot(C("f1"), card("VI", "What Really Helps", "flame"), cam="still", grade="card", trans="black"),
    shot(S("f1"), s_basics, cam="in", grade="neutral", trans="black"),
    shot(S("f2") - .3, s_help, cam="still", grade="neutral", trans="dissolve"),
    shot(S("f3") - .25, s_help, cam=cam(1.015, 1.03), grade="neutral"),
    shot(S("f5") - .25, s_help, cam=cam(1.03, 1.045), grade="neutral"),
    shot(S("f6") - .25, s_help, cam=cam(1.045, 1.06), grade="neutral"),
    shot(S("f7") - .2, s_supp, cam="right", grade="warm", trans="dissolve"),
    shot(S("f8") - .2, s_vitc, cam="in", grade="warm"),
    shot(S("f9") - .2, s_vitd, cam=cam(1.0, 1.03), grade="warm"),
    shot(at("f9", "it"), s_vitd, cam=cam(1.03, 1.07), grade="warm"),
    shot(at("f9", "advice", lead=.5), s_map, cam=cam(1.0, 1.04), grade="warm", trans="dissolve"),
    shot(C("g1"), card("VII", "When to Call the Doctor", "tower"), cam="still", grade="card", trans="black"),
    shot(S("g1"), s_pass, cam=cam(1.0, 1.03), grade="warm", trans="black"),
    shot(at("g1", "but"), s_pass, cam=cam(1.03, 1.07), grade="warm"),
    shot(S("g2") - .3, s_signs, cam="still", grade="neutral", trans="dissolve"),
    shot(S("g3") - .25, s_signs, cam=cam(1.015, 1.03), grade="neutral"),
    shot(S("g4") - .25, s_signs, cam=cam(1.03, 1.05), grade="neutral"),
    shot(S("g5") - .2, s_trust, cam="in", grade="warm", trans="dissolve"),
    shot(C("h1"), card("", "Five Years On", "sun"), cam="still", grade="card", trans="black"),
    shot(S("h1"), s_school, cam="right", grade="dawn", trans="black", tag="FIVE YEARS ON"),
    shot(S("h2") - .2, s_built, cam="in", grade="neutral", trans="dissolve"),
    shot(S("h3") - .2, s_fewer, cam="in", grade="dawn"),
    shot(S("h4") - .3, s_end, cam="in", grade="sunset", trans="dissolve"),
    shot(E("h4") + 2.0, s_sources, cam="still", grade="card", trans="black"),
]

if __name__ == "__main__":
    frame = run_shots(SHOTS, cast=sheet, argv="frame")                     # the engine's frame, then the captions on top of it
    sfkit.run(lambda n: overlay(frame(n), n / FPS), dur=DUR, fps=FPS, size=(W, H), cast=sheet)
