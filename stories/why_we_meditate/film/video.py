"""Why We Meditate. One draw function per shot; every start comes from the narration (S, E, Wd in kit.py look a line up by its id in
script.json). Every figure, date and claim on screen is from ../research.md: change the two together.
Sam is invented. No logo is drawn: organisations appear as plain text. The body, the map and the charts are diagrams."""
import da2
from da2 import *
import sfkit
from sfkit import DUR
from cast import *
from kit import *
from pieces import *

da2.GRAIN = 0.0                                                             # no grain: at nine and a half minutes it is what keeps the MP4 under 100 MB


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


def meter(img, y, label, val, k, color, x0=560, x1=1560, val2=None, legend=False, lk=1.0):
    """An effect size on the usual scale (0.2 small, 0.5 moderate, 0.8 large); val2 makes it a range. Not a percentage."""
    X = lambda v: x0 + (x1 - x0) * v
    if lk > .01:
        with Pen((x0 - 20, y - 40, x1 + 20, y + 110)).on(img) as p:
            p.rbox((x0, y - 20, x1, y + 20), 20, (34, 38, 46), 3)
            if k > .02:
                a, b = (val, val2) if val2 else (0, val); xa = X(a * (1 if val2 else 0)); xb = lerp(xa + 30, X(b), ease(k)); p.rbox((xa, y - 20, xb, y + 20), 20, color, 3)
            if legend:
                for v in (.2, .5, .8): p.line([(X(v), y + 26), (X(v), y + 44)], GREY, 3)
        text(img, x0 - 30, y, label, 34, "sans-bold", CREAM, "rm", 2, alpha=clamp(lk))
        if legend:
            for v, s in ((.2, "SMALL"), (.5, "MODERATE"), (.8, "LARGE")): text(img, X(v), y + 68, s, 24, "sans-bold", GREY, "mm", 3, alpha=clamp(lk))
    if k > .5: text(img, X(val2 or val) + 26, y, (f"{val:.2f} to {val2:.2f}" if val2 else f"{val:.2f}"), 40, "sans-bold", CREAM, "lm", alpha=clamp(k * 2 - 1))


def breath(T):
    """Sam's breath through the demonstration: in on 'Breathe in', out on 'Breathe out', then slow and even. -1 (out) to 1 (in)."""
    a, b = S("d5"), S("d6")
    if T < a: return .25 * math.sin(T * 1.2)
    if T < b: return -.2 + 1.2 * ease((T - a) / (b - a - .2))
    if T < b + 3.6: return 1 - 2 * ease((T - b) / 3.4)
    return math.sin((T - b - 3.6) * 2 * math.pi / 7.5 - math.pi / 2)


def steps(img, T, active, k=1.0, y=990):
    """The four words of the practice along the foot; the one being done is lit."""
    if k <= .01: return
    img.paste((8, 14, 14), (0, y - 46, W, y + 46), Image.new("L", (W, 92), int(165 * clamp(k))))
    for i, w in enumerate(("SIT", "BREATHE", "NOTICE", "RETURN")):
        on = i == active; x = 480 + i * 320
        text(img, x, y, w, 40 if on else 32, "sans-bold", TEAL if on else (120, 126, 132), "mm", 6, alpha=clamp(k) * (1 if on else .8))
        if i < 3: text(img, x + 160, y, "·", 40, "sans-bold", (120, 126, 132), "mm", alpha=clamp(k) * .8)


# ------------------------------------------------------------------ the cold open
def sam_in_bed(img, T, s=330, x=770, y=648):
    glow(img, x, y - s * .32, s * .9, "#9fc8ff", .55 + .08 * math.sin(T * 9)); sitter(img, x, y, s, T, SAM_NIGHT, slump=.7, closed=False, expr="worried", phone=True, cushion=None)


def s_awake(img, t, T, D):
    img.paste(bedroom()); sam_in_bed(img, T); clock_face(img, 960, 215, .8, T, ease(t / .8))


def s_heart(img, t, T, D):
    img.paste(bedroom(blur=10, dim=.62)); glow(img, 900, 900, 420, REDC, .3 + .25 * abs(math.sin(T * 5.2)))
    bust(img, SAM_NIGHT, 900, 1090, h=880, T=T, expr="worried", light=1); pulse_line(img, T, 930, 60, 1860, REDC, 2.6, k=t / .7, amp=.8)


def s_phone(img, t, T, D):
    img.paste(ground("cold")); glow(img, 960, 540, 700, "#9fc8ff", .5 + .1 * math.sin(T * 7))
    n = 1 + int(clamp(t / D * 1.4) * 3.99); phone(img, 960, 560, 2.3, -7, min(4, n), T, buzz=1 if (t * 1.4) % 1 < .25 else 0)


def s_nothing(img, t, T, D):
    img.paste(bedroom()); sam_in_bed(img, T)


def s_ready(img, t, T, D):
    img.paste(bedroom(blur=14, dim=.5)); glow(img, 1000, 800, 600, REDC, .32 + .25 * abs(math.sin(T * 5.2)))
    bust(img, SAM_NIGHT, 1000, 1150, h=1060, T=T, expr="worried", face=-1, light=1); pulse_line(img, T, 960, 60, 1860, REDC, 2.6, amp=.7)


@static
def title_base():
    im = backdrop("#102a2c", "#04090a", glow_at=(960, 700), glow_c="#c8884a", glow_r=820, glow_k=.75).copy()
    with Pen((200, 880, 1720, 890)).on(im) as p: p.line([(360, 884), (1560, 884)], (120, 104, 84), 2)
    return im


def s_title(img, t, T, D):
    img.paste(title_base()); k = ease(t / .5)
    big(img, 960, 190, "WHY WE MEDITATE", 138, CREAM, k)
    plate(img, 960, 320, [IT("an ancient practice, put to a modern test", 56, CREAM)], pop(t, .6, .6), bg=None)
    br = math.sin(t * 2 * math.pi / 6 - 1.2); breath_ring(img, 960, 640, 250, br, mix(TEAL, "#0a1a1a", .3), 5); sitter(img, 960, 870, 400, T, SAM_CALM, breath=br)
    plate(img, 960, 950, [SM("THE STRESS  ·  THE OPTIONS  ·  THE EVIDENCE  ·  THE HISTORY", AMB, 6, 28)], pop(t, 1.6, .6), bg=None)


# ------------------------------------------------------------------ I. What stress does to a body
BX, BY = 500, 120                                                               # the body diagram's corner


def body(img, T, beat=1.0, brain=0.0, glands=0.0):
    paste(img, body_base(), BX, BY); cx = BX + 260
    if brain > 0: glow(img, cx, BY + 80, 150, AMB, brain * (.7 + .3 * math.sin(T * 6)))
    r = 34 * (1 + .16 * abs(math.sin(T * 2.6 * beat)) ** 6 * 2)
    with Pen((cx - 120, BY + 220, cx + 120, BY + 480)).on(img) as p:
        heart(p, cx - 26, BY + 290, r)
        if glands > 0:
            for sg in (-1, 1): p.ell((cx + sg * 44 - 15, BY + 400, cx + sg * 44 + 15, BY + 426), mix((60, 70, 84), AMB, glands), 3)


def s_alarm(img, t, T, D):
    img.paste(ground("stress")); body(img, T, 1.6, P("a2", "danger")(T), P("a2", "adrenaline")(T))
    lab(img, (BX + 260, BY + 60), (1250, 210), [SM("THE BRAIN SENSES DANGER", AMB, 6, 30)], P("a2", "danger")(T))
    lab(img, (BX + 304, BY + 413), (1280, 480), [SM("ADRENALINE", REDC, 8, 38)], P("a2", "adrenaline")(T), REDC)
    lab(img, (BX + 216, BY + 413), (1280, 620), [SM("CORTISOL", REDC, 8, 38)], P("a2", "cortisol")(T), REDC)
    plate(img, 1280, 830, [("FIGHT, OR FLIGHT", 60, "old", CREAM)], P("a2", "fight")(T), bg=None)
    source(img, "a diagram, not anatomy · Harvard Health Publishing, “Understanding the stress response”, 2024", pop(t, .8, .6))


def s_short(img, t, T, D):
    img.paste(exterior(sky="sunset", hills=2, trees="round", n_trees=5, sun=(1500, 640), horizon=820)); figure(img, lerp(300, 1250, t / D), 900, 430, "walk", face=1, rim="#f0a05a", T=T * 1.8, coat=False)
    plate(img, 960, 250, [SM("BUILT FOR SHORT EMERGENCIES", CREAM, 8, 40)], P("a3", "short")(T))


def bell_icon(img, x, y, s, T, k=1.0):
    sw = math.sin(T * 26) * 7 * k
    with Pen((x - 90 * s, y - 100 * s, x + 90 * s, y + 90 * s)).on(img) as p:
        p.blob([(x - 56 * s + sw, y + 40 * s), (x - 40 * s + sw, y - 20 * s), (x + sw * .4, y - 70 * s), (x + 40 * s + sw, y - 20 * s), (x + 56 * s + sw, y + 40 * s)], REDC, 5, n=5); p.ell((x - 14 * s + sw * 1.4, y + 36 * s, x + 14 * s + sw * 1.4, y + 64 * s), GOLD, 4)
        for sg in (-1, 1): p.arc((x + sg * 70 * s - 30 * s, y - 60 * s, x + sg * 70 * s + 30 * s, y + 20 * s), (300 if sg > 0 else 120), (60 if sg > 0 else 240), REDC, 5)


def s_never(img, t, T, D):
    img.paste(office(dark=.45)); glow(img, 1180, 560, 380, "#9fc8ff", .4); chibi(img, SAM, 900, 940, h=470, T=T, face=1, expr="worried", arms="hold")
    bell_icon(img, 1480, 300, 1.3, T, 1 if (T * 1.2) % 1 < .6 else 0); plate(img, 1480, 470, [SM("THE ALARM STAYS ON", REDC, 6, 32)], P("a4", "never")(T))


def s_chronic(img, t, T, D):
    img.paste(ground("stress")); body(img, T, 1.3, .4, .6)
    lab(img, (BX + 234, BY + 290), (1290, 250), [IT("contributes to", 30), SM("HIGH BLOOD PRESSURE", REDC, 5, 36)], P("a5", "contributes")(T), REDC)
    lab(img, (BX + 260, BY + 80), (1290, 560), [IT("may contribute to", 30), SM("ANXIETY", AMB, 6, 36), SM("DEPRESSION", AMB, 6, 36)], P("a5", "may")(T), AMB)
    source(img, "“research suggests” · Harvard Health Publishing, 2024", pop(t, .8, .6))


def numshot(kind, i, w, num, unit, src, color=AMB, head=None, extra=None, nth=0, **kw):
    def s_num(img, t, T, D):
        img.paste(ground(kind))
        if extra: extra(img, t, T, D)
        stat(img, T, at(i, w, nth), num, unit, src, color, head=head, **kw)
    return s_num


CARDS_STRESS = [(430, 300, -5, "a6", "fifty-two", "52 COUNTRIES · 2004", "About twice the odds of a heart attack", "INTERHEART study"),
                (1500, 310, 4, "a8", "seven", "THE WORLD · 2016", "745,000 deaths linked to long working hours", "WHO and ILO"),
                (460, 800, 3, "a9", "links", "EUROPE · 2012", "Job strain: a 23% higher risk of heart disease", "197,473 workers · The Lancet")]


@static
def stress_board():
    im = corkboard().copy(); place(im, note("", ["LONG-RUNNING", "STRESS"], 520, color="#f4e2c0", size=42, pinned=True), 960, 520, -2); return im


def s_board(img, t, T, D):
    img.paste(stress_board())
    for x, y, r, i, w, head, bodyt, foot in CARDS_STRESS:
        k = 1 if i != "a9" else pop(t, .2, .45)
        string(img, (960 + (x - 960) * .25, 520 + (y - 520) * .3), (x + (960 - x) * .4, y + (520 - y) * .3), k); pinned(img, note(head, [bodyt], 500, size=40, foot=foot, head_size=24), x, y, r, k)
    pinned(img, note("", ["LINKS, NOT PROOF OF CAUSE"], 760, color="#f6ead0", size=44, pinned=False), 1320, 850, -4, P("a9", "not")(T))


# ------------------------------------------------------------------ II. Why they call it an epidemic
def s_alone(img, t, T, D):
    img.paste(street(seed=4, lit=.5, skyline=True)); plate(img, 960, 930, [SM("OFTEN CALLED AN EPIDEMIC", CREAM, 8, 40)], P("b1", "often")(T))


def s_gallup(img, t, T, D):
    img.paste(ground("stress")); person_icons(img, 100, 36, box=(170, 190, 1010, 900), cols=10, on=REDC, k=clamp(t / 1.6))
    stat(img, T, at("b2", "thirty-six"), "36%", ["OF ADULTS WORLDWIDE", "felt a lot of stress", "the day before"], "", REDC, x=1490, y=400, size=230, unit_size=40)
    source(img, "Gallup world poll, 2025 · about 1,000 adults in each of about 140 countries", pop(t, .8, .6))


GALLUP = [(2009, 31), (2010, 32), (2011, 34), (2012, 36), (2013, 37), (2014, 33), (2015, 39), (2016, 38), (2017, 39), (2018, 37), (2019, 38), (2020, 43), (2021, 44), (2022, 44), (2023, 41), (2024, 40), (2025, 40)]


def s_trend(img, t, T, D):
    img.paste(ground("stress")); t0 = at("b3", "thirty-one"); t1 = at("b3", "forty")
    ks = [clamp((T - t0 - i / 16 * (t1 - t0)) / .4 + (1 if i == 0 else 0) * 0) for i in range(17)]
    bars(img, [(("’" + str(y)[2:]) if y not in (2009, 2025) else str(y), v) for y, v in GALLUP], ks, box=(170, 330, 1750, 850), vmax=50, fmt="{:g}", colors=[REDC if y in (2009, 2025) else mix(REDC, (60, 50, 50), .55) for y, v in GALLUP], label_size=26, value_size=32, gap=.3)
    plate(img, 960, 150, [SM("EMPLOYEES WHO FELT A LOT OF STRESS YESTERDAY", CREAM, 5, 32), IT("percent, every year from 2009 to 2025", 30)], pop(t, .2, .5), bg=None)
    source(img, "Gallup, State of the Global Workplace", pop(t, .8, .6))


def pair(kind, i, a, b, src, color=AMB, size=150):
    """Two numbers side by side, each arriving on its word. a, b: (word, nth, number, unit rows)."""
    def s_pair(img, t, T, D):
        img.paste(ground(kind))
        for x, (w, nth, num, unit) in ((500, a), (1420, b)): stat(img, T, at(i, w, nth), num, unit, "", color, x=x, y=420, size=size, unit_size=38, w=820)
        source(img, src, pop(t, .8, .6))
    return s_pair


@static
def burnout_table():
    im = tabletop(kind="cloth", wood="#3a4450").copy(); place(im, folder("ICD-11", seal=False, color="#8a9aa8"), 560, 560, -8)
    place(im, note("BURN-OUT", ["an occupational phenomenon", "“not classified as a medical condition”"], 800, size=58, head_size=70, pinned=False), 1270, 500, 4); return im


def s_burnout(img, t, T, D):
    img.paste(burnout_table()); source(img, "World Health Organization, 28 May 2019 · International Classification of Diseases, 11th revision", pop(t, .8, .6), y=1020)


# ------------------------------------------------------------------ III. The options, and their limits
def s_what(img, t, T, D):
    img.paste(office(blur=9, dim=.7)); bust(img, SAM, 980, 1090, h=860, T=T, expr="worried", face=1)


@static
def meds_table():
    im = tabletop(kind="cloth", wood="#2f4a52").copy(); pill_bottle(im, 560, 900, 2.9); pills(im, 1250, 760, 2.6, 3); return im


def s_meds(img, t, T, D):
    img.paste(meds_table()); plate(img, 1280, 300, [SM("MEDICINES HELP MANY PEOPLE", CREAM, 6, 36)], P("c2", "help")(T)); plate(img, 1280, 420, [IT("for some, they are life-saving", 40, CREAM)], P("c2", "life-saving")(T))


def s_limits(img, t, T, D):
    img.paste(ground("cold")); pill_bottle(img, 330, 760, 1.7)
    plate(img, 1130, 200, [SM("SIDE EFFECTS", CREAM, 8, 40)], P("c5", "side")(T), pad=34)
    k = P("c5", "symptoms")(T); plate(img, 1130, 400, [SM("SYMPTOMS FROM STOPPING", CREAM, 8, 40), IT("about 1 person in 6, in one large review", 34)], k, pad=34)
    if k > .3: person_icons(img, 6, 1, box=(900, 500, 1360, 640), cols=6, on=AMB)
    plate(img, 1130, 780, [SM("RELAPSE, FOR SOME", CREAM, 8, 40)], P("c5", "relapse")(T), pad=34)
    source(img, "Henssler and others, The Lancet Psychiatry, 2024 · an earlier review of surveys found far more", P("c5", "symptoms")(T))


def calendar(img, x, y, s, k, weeks=4, lit=4, color=AMB, days=7):
    """A plain month sheet; the first `lit` weeks are filled as k goes to 1."""
    w, h = 520 * s, (150 + weeks * 74) * s
    with Pen((x - w / 2 - 10, y - h / 2 - 10, x + w / 2 + 10, y + h / 2 + 10)).on(img) as p:
        p.rbox((x - w / 2, y - h / 2, x + w / 2, y + h / 2), 14 * s, "#efe6cf", 4); p.rbox((x - w / 2, y - h / 2, x + w / 2, y - h / 2 + 90 * s), 14 * s, "#8a3a34", 4)
        for r in range(weeks):
            for c in range(days):
                cx = x - w / 2 + (40 + c * 64) * s; cy = y - h / 2 + (124 + r * 74) * s; on = r < lit and (r * days + c) / (lit * days) < k
                p.rbox((cx, cy, cx + 50 * s, cy + 56 * s), 8 * s, color if on else "#d8ccb0", 2.5)


def s_weeks(img, t, T, D):
    img.paste(ground("cold")); pill_bottle(img, 420, 800, 1.9, c="#7fb4e8"); calendar(img, 1000, 560, 1.0, (T - at("c7", "few")) / 1.2)
    plate(img, 1500, 400, [SM("RISK OF", REDC, 6, 34), SM("DEPENDENCE", REDC, 6, 34)], P("c7", "dependence")(T)); plate(img, 1500, 660, [SM("MEANT FOR", CREAM, 6, 34), SM("A FEW WEEKS", CREAM, 6, 34)], P("c7", "few")(T))
    source(img, "benzodiazepines and some sleeping pills · US Food and Drug Administration, 2020; NHS", pop(t, .8, .6))


def s_therapy(img, t, T, D):
    img.paste(ground("calm")); chibi(img, COLLEAGUE, 300, 900, h=430, T=T, face=1, expr="smile", talk=(T * .5) % 1 < .5); chibi(img, SAM, 620, 900, h=450, T=T + 1, face=-1, expr="neutral")
    bars(img, [("TALKING\nTHERAPY", 41), ("USUAL\nCARE", 17)], [P("c8", "forty-one")(T), P("c8", "seventeen")(T)], box=(1030, 330, 1600, 800), vmax=50, colors=[TEAL, (110, 116, 126)], value_size=64, label_size=30, gap=.5)
    plate(img, 1315, 170, [SM("DEPRESSION: RESPONDED WITHIN TWO MONTHS", CREAM, 3, 28)], pop(t, .3, .5), bg=None)
    source(img, "Cuijpers and others, Acta Psychiatrica Scandinavica, 2021 · 228 trials, 23,574 people", pop(t, .8, .6))


def s_others(img, t, T, D):
    img.paste(ground("calm"))
    for x, w, name in ((420, "exercise", "EXERCISE"), (960, "sleep", "SLEEP"), (1500, "friends", "FRIENDS")):
        k = P("c10", w)(T)
        if k <= .01: continue
        glow(img, x, 480, 260, TEAL, .35 * k)
        if w == "exercise": figure(img, x, 640, 330, "walk", face=1, T=T * 1.6, coat=False, color=rgb(TEAL))
        elif w == "sleep":
            with Pen((x - 150, 330, x + 150, 650)).on(img) as p: p.ell((x - 120, 360, x + 120, 600), GOLD, 5); p.ell((x - 60, 330, x + 150, 560), (16, 38, 42), 0)
        else: chibi(img, COLLEAGUE, x - 80, 650, h=290, T=T, face=1, expr="smile"); chibi(img, SAM, x + 80, 650, h=300, T=T + 1, face=-1, expr="smile")
        plate(img, x, 740, [SM(name, CREAM, 8, 38)], k, bg=None)
    source(img, "exercise: 1,039 trials, medium effects on depression and anxiety · Singh and others, British Journal of Sports Medicine, 2023", P("c10", "exercise")(T), y=900)


def s_care(img, t, T, D):
    img.paste(ground("ink")); pill_bottle(img, 520, 420, 1.3); sitter(img, 1400, 420, 250, T, SAM_CALM)
    big(img, 960, 320, "+", 150, CREAM, pop(t, .3, .5)); plate(img, 960, 500, [SM("ALONGSIDE, NOT INSTEAD", TEAL, 8, 30)], pop(t, .5, .5), bg=None)
    plate(img, 960, 680, [("NOT A REPLACEMENT FOR MEDICAL CARE", 62, "old", CREAM)], P("c11", "not")(T), bg=None)
    plate(img, 960, 800, [IT("Any change to a medicine is made with a doctor.", 46, CREAM)], P("c11", "any")(T), bg=None)
    source(img, "this film is not medical advice", pop(t, 1.0, .6))


# ------------------------------------------------------------------ IV. Enter meditation
def s_enter(img, t, T, D):
    img.paste(morning()); glow(img, 1380, 380, 620, "#ffe2a8", .45)
    with Pen((700, 880, 1220, 1000)).on(img) as p: p.ell((780, 900, 1140, 980), CUSHION, 5); p.chord((780, 900, 1140, 980), 20, 160, shade(CUSHION, .75))
    bowl(img, 1380, 960, 1.0, (t - .3) / 2.2)


def s_define(img, t, T, D):
    img.paste(morning(blur=10, dim=.55)); sitter(img, 480, 960, 560, T, SAM_CALM, breath=math.sin(T * .9))
    for y, w, s in ((330, "training", "TRAINING YOUR ATTENTION"), (500, "purpose", "ON PURPOSE"), (670, "without", "WITHOUT JUDGMENT")):
        plate(img, 1300, y, [SM(s, CREAM, 6, 40)], P("d2", w, lead=.4)(T))


def s_try(img, t, T, D):
    img.paste(morning(blur=9, dim=.7)); glow(img, 1300, 380, 520, "#ffe2a8", .4); calm(img, SAM_CALM, 940, 1090, h=860, T=T, face=0, light=1)


def s_sit(img, t, T, D):
    img.paste(morning()); sitter(img, 960, 960, 520, T, SAM_CALM, breath=breath(T), slump=.5 * (1 - ease((T - S("d4")) / 1.2)), closed=T > S("d4") + 1.4); steps(img, T, 0, pop(t, .2, .5))


def s_in(img, t, T, D):
    img.paste(morning(blur=10, dim=.5)); br = breath(T); breath_ring(img, 960, 500, 330, br, TEAL, 7); sitter(img, 960, 900, 640, T, SAM_CALM, breath=br)
    plate(img, 1560, 500, [SM("IN", TEAL, 10, 60)], pop(T, S("d5"), .5), bg=None); steps(img, T, 1)


def s_out(img, t, T, D):
    img.paste(morning(blur=12, dim=.5)); br = breath(T); breath_ring(img, 960, 560, 420, br, TEAL, 7); calm(img, SAM_CALM, 960, 1110, h=900, T=T, closed=True, light=1, bob=False)
    plate(img, 1620, 500, [SM("OUT", TEAL, 10, 60)], pop(T, S("d6"), .5), bg=None); steps(img, T, 1)


def bubble(img, x, y, r, kind, k=1.0, T=0.0):
    """A thought drifting up: a soft bubble with a plain picture in it (a phone, a clock, a letter)."""
    if k <= .01: return
    c = mix((16, 30, 34), "#e9eef0", clamp(k))
    with Pen((x - r - 10, y - r - 10, x + r + 10, y + r + 60)).on(img) as p:
        p.ell((x - r, y - r, x + r, y + r), c, 4); p.ell((x - r * .5, y + r * 1.05, x - r * .2, y + r * 1.35), c, 3)
        if kind == "phone": p.rbox((x - r * .28, y - r * .5, x + r * .28, y + r * .5), 6, "#1c2230", 3); p.ell((x - 6, y - r * .36, x + 6, y - r * .36 + 12), REDC, 0)
        elif kind == "clock": p.ell((x - r * .5, y - r * .5, x + r * .5, y + r * .5), "#f3ead8", 4); p.line([(x, y), (x, y - r * .34)], OUT, 4); p.line([(x, y), (x + r * .26, y + r * .1)], OUT, 4)
        else: p.rect((x - r * .52, y - r * .34, x + r * .52, y + r * .34), "#f3ead8", 3); p.line([(x - r * .52, y - r * .34), (x, y + r * .06), (x + r * .52, y - r * .34)], OUT, 3)


def thoughts(img, T, t0, t1=None):
    """Three thoughts rise from Sam's head after t0 and, after t1, shrink away."""
    for i, kind in enumerate(("phone", "clock", "letter")):
        a = clamp((T - t0 - i * .45) / 1.6); out = clamp((T - t1 - i * .25) / .7) if t1 else 0
        if a <= 0 or out >= 1: continue
        x = 960 + (i - 1) * 330 + math.sin(T * 1.3 + i) * 14; y = 520 - a * 210 - i % 2 * 40
        bubble(img, x, y, 82 * (1 - out) * (.5 + .5 * ease(a)), kind, ease(a) * (1 - out), T)


def s_wander(img, t, T, D):
    img.paste(morning(blur=10, dim=.5)); sitter(img, 960, 980, 560, T, SAM_CALM, breath=breath(T)); thoughts(img, T, S("d7") + .3); steps(img, T, 1 if T < S("d7") + 1 else 2)


def s_return(img, t, T, D):
    img.paste(morning(blur=10, dim=.5)); br = breath(T); tb = at("d8", "gently")
    breath_ring(img, 960, 600, 300, br, mix((16, 30, 34), TEAL, pop(T, tb, .8)), 7); sitter(img, 960, 980, 560, T, SAM_CALM, breath=br); thoughts(img, T, S("d7") + .3, tb); steps(img, T, 2 if T < tb else 3)


def s_rep(img, t, T, D):
    img.paste(morning(blur=10, dim=.5)); br = breath(T); breath_ring(img, 520, 560, 280, br, TEAL, 6); sitter(img, 520, 960, 540, T, SAM_CALM, breath=br)
    plate(img, 1300, 380, [SM("EACH RETURN", CREAM, 8, 40), SM("= ONE REPETITION", TEAL, 8, 40)], pop(T, S("d9"), .5))
    n = int(clamp(t / D) * 5.99)
    with Pen((1040, 540, 1560, 640)).on(img) as p:
        for i in range(5): p.ell((1070 + i * 96, 560, 1130 + i * 96, 620), TEAL if i < n else (40, 52, 58), 4)


def four(img, T, i, y=500, size=128, c=TEAL):
    for j, w in enumerate(("sit", "breathe", "notice", "return")):
        t0 = at(i, w, lead=.15)
        if T < t0: continue
        k = clamp((T - t0) / .2); sc = 1.5 - .5 * ease(k); x = 520 + (j % 2) * 800; yy = y - 130 + (j // 2) * 260
        text(img, x + 5, yy + 6, w.upper() + ".", size, "old", (0, 0, 0), "mm", alpha=.6 * k, scale=sc); text(img, x, yy, w.upper() + ".", size, "old", c if j in (0, 3) else CREAM, "mm", alpha=k, scale=sc)


def s_four(img, t, T, D):
    img.paste(ground("calm")); four(img, T, "d10"); plate(img, 960, 880, [IT("that is the whole practice", 44)], pop(T, E("d10") + .3, .6), bg=None)


# ------------------------------------------------------------------ V. What it does: five doors
def s_hall(img, t, T, D):
    ks = [.16 * pop(T, at("e1", "five") + i * .18, .4) for i in range(5)]; doors(img, T, ks)
    plate(img, 960, 130, [SM("WHAT THE EVIDENCE SAYS, IN FIVE BUCKETS", CREAM, 6, 34)], P("e1", "evidence")(T), bg=None)


def door_shot(n, i):
    def s_door(img, t, T, D): doors(img, T, [1 if j < n else (ease((t - .15) / .9) if j == n else 0) for j in range(5)], lit=1)
    return s_door


def bucket(n, kind="calm"):
    def deco(fn):
        def s_b(img, t, T, D):
            img.paste(ground(kind)); glow(img, 960, 1080, 900, BUCKETS[n][1], .16); fn(img, t, T, D); chip(img, f"{n + 1} · {BUCKETS[n][0]}", BUCKETS[n][1], pop(t, .1, .4))
        return s_b
    return deco


@bucket(0)
def s_goyal(img, t, T, D):
    plate(img, 960, 210, [("47 TRIALS · 3,515 PEOPLE", 76, "old", CREAM)], P("e3", "forty-seven")(T), bg=None)
    lk = P("e3", "moderate")(T); meter(img, 470, "ANXIETY", .38, P("e3", "anxiety")(T), ROSE, legend=False, lk=lk); meter(img, 620, "DEPRESSION", .30, P("e3", "depression")(T), ROSE, legend=True, lk=lk)
    plate(img, 960, 850, [IT("moderate evidence · effect sizes at 8 weeks · no better than other active treatments", 34)], lk, bg=None)
    source(img, "Goyal and others, JAMA Internal Medicine, 2014", pop(t, .8, .6))


def scale(img, x, y, s, T, k):
    """A balance, level: a mindfulness course in one pan, a medicine in the other."""
    with Pen((x - 420 * s, y - 330 * s, x + 420 * s, y + 250 * s)).on(img) as p:
        p.limb([(x, y - 250 * s), (x, y + 200 * s)], (150, 140, 120), 22 * s, 4); p.rbox((x - 150 * s, y + 190 * s, x + 150 * s, y + 230 * s), 14 * s, (150, 140, 120), 4)
        tl = math.sin(T * 1.3) * 5 * (1 - .7 * k); p.limb([(x - 330 * s, y - 230 * s + tl), (x + 330 * s, y - 230 * s - tl)], (190, 176, 150), 16 * s, 4)
        for sg in (-1, 1):
            px = x + sg * 330 * s; py = y - 230 * s - sg * -tl
            p.line([(px, py), (px - 110 * s, py + 250 * s)], GREY, 3); p.line([(px, py), (px + 110 * s, py + 250 * s)], GREY, 3); p.chord((px - 130 * s, py + 190 * s, px + 130 * s, py + 310 * s), 0, 180, (190, 176, 150), 4)
    return tl


def s_hoge(img, t, T, D):
    k = P("e4", "no")(T); tl = scale(img, 960, 560, 1.0, T, k)
    sitter(img, 630, 590 + tl, 210, T, SAM_CALM); pill_bottle(img, 1290, 590 - tl, 1.0)
    plate(img, 420, 800, [SM("8-WEEK", CREAM, 5, 30), SM("MINDFULNESS COURSE", CREAM, 5, 30)], P("e4", "eight-week")(T)); plate(img, 1500, 800, [SM("A STANDARD", CREAM, 5, 30), SM("ANTIDEPRESSANT", CREAM, 5, 30)], P("e4", "standard")(T))
    plate(img, 960, 180, [SM("276 ADULTS WITH ANXIETY DISORDERS", CREAM, 5, 32)], pop(t, .3, .5), bg=None); plate(img, 960, 900, [("NO WORSE", 70, "old", ROSE)], k, bg=None)
    source(img, "Hoge and others, JAMA Psychiatry, 2023 · one trial, 8 weeks", pop(t, .8, .6))


s_hoge = bucket(0)(s_hoge)


def s_bp(img, t, T, D):
    k = P("e7", "five")(T); x, y = 430, 560
    with Pen((x - 280, y - 280, x + 280, y + 200)).on(img) as p:                                  # a plain pressure dial
        p.chord((x - 250, y - 250, x + 250, y + 250), 180, 360, (30, 44, 48), 5); p.arc((x - 210, y - 210, x + 210, y + 210), 190, 350, GREY, 6)
        a = math.radians(lerp(300, 262, ease(k)) + math.sin(T * 3) * 1.5); p.line([(x, y), (x + math.cos(a) * 190, y + math.sin(a) * 190)], TEAL, 9); p.ell((x - 18, y - 18, x + 18, y + 18), CREAM, 4)
    stat(img, T, at("e7", "five"), "about −5", ["POINTS OF BLOOD PRESSURE", "top number, mmHg, in the clinic"], "", TEAL, x=1230, y=400, size=190, unit_size=38, w=1000)
    plate(img, 1230, 760, [IT("less over 24 hours · “may be considered” alongside standard care", 32)], pop(T, E("e7") - 1.6, .6), bg=None)
    source(img, "Shi and others, Journal of Hypertension, 2017 · 19 trials · American Heart Association, 2017", pop(t, .8, .6))


s_bp = bucket(1)(s_bp)


@bucket(1)
def s_painsleep(img, t, T, D):
    lk = pop(t, .2, .5); meter(img, 400, "CHRONIC PAIN", .32, P("e8", "pain")(T), TEAL, lk=lk); meter(img, 560, "SLEEP QUALITY", .33, P("e8", "sleep")(T), TEAL, legend=True, lk=lk)
    plate(img, 960, 220, [("SMALL, BUT REAL", 76, "old", CREAM)], P("e8", "small")(T), bg=None)
    plate(img, 960, 800, [IT("pain: 38 trials, low-quality evidence · sleep: 18 trials, no better than proven sleep treatments", 32)], pop(t, 1.0, .6), bg=None)
    source(img, "Hilton and others, 2017 · Rusch and others, 2019", pop(t, .8, .6))


@bucket(2)
def s_attention(img, t, T, D):
    plate(img, 960, 220, [("111 TRIALS · 9,538 PEOPLE", 76, "old", CREAM)], P("e10", "eleven")(T), bg=None)
    lk = P("e10", "small")(T); meter(img, 500, "ATTENTION", .19, P("e10", "attention")(T), GOLD, val2=.39, lk=lk); meter(img, 650, "WORKING MEMORY", .19, P("e10", "working")(T), GOLD, val2=.39, legend=True, lk=lk)
    plate(img, 960, 860, [IT("small to moderate, against active comparisons · no gain in processing speed", 34)], lk, bg=None)
    source(img, "Zainal and Newman, Health Psychology Review, 2024", pop(t, .8, .6))


@static
def brain_table():
    im = tabletop(kind="felt", wood="#3a3a2a").copy()
    place(im, note("2011 · 16 PEOPLE", ["After 8 weeks:", "more grey matter", "in one region"], 520, size=44, head_size=28, pinned=False), 560, 500, -6)
    place(im, note("2022 · 218 PEOPLE", ["After 8 weeks:", "no such change", "found"], 520, size=44, head_size=28, pinned=False), 1340, 520, 5); return im


def s_brain(img, t, T, D):
    img.paste(brain_table()); stamp(img, 600, 700, "NOT REPLICATED", T, at("e11", "not"), size=58)
    source(img, "Hölzel and others, 2011 · Kral and others, Science Advances, 2022", pop(t, .8, .6), y=1020); chip(img, "3 · ATTENTION", GOLD, pop(t, .1, .4))


@bucket(3)
def s_kind(img, t, T, D):
    with Pen((120, 380, 440, 700)).on(img) as p: heart(p, 280, 540, 110 * (1 + .05 * math.sin(T * 3)), VIOLET, 6)
    plate(img, 1060, 220, [("21 TRIALS · 1,285 PEOPLE", 76, "old", CREAM)], P("e13", "twenty-one")(T), bg=None)
    lk = P("e13", "compassion")(T); meter(img, 480, "SELF-COMPASSION", .70, P("e13", "raised")(T), VIOLET, x0=880, x1=1660, lk=lk); meter(img, 630, "LESS DEPRESSION", .64, P("e13", "eased")(T), VIOLET, x0=880, x1=1660, legend=True, lk=lk)
    plate(img, 1060, 850, [IT("moderate gains · mostly compared with waiting lists", 34)], lk, bg=None)
    source(img, "Kirby and others, Behavior Therapy, 2017", pop(t, .8, .6))


def s_work(img, t, T, D):
    img.paste(office(blur=8, dim=.42)); glow(img, 960, 1080, 900, LEAF, .16); chibi(img, SAM, 360, 960, h=520, T=T, face=1, expr="smile")
    plate(img, 1180, 250, [("23 WORKPLACE TRIALS", 70, "old", CREAM)], P("e15", "twenty-three")(T), bg=None)
    lk = P("e15", "less")(T); meter(img, 520, "LESS STRESS", .56, lk, LEAF, x0=980, x1=1700, legend=True, lk=lk)
    plate(img, 1180, 760, [IT("self-reported · too little evidence on performance", 34, CREAM)], lk, bg=None)
    source(img, "Bartlett and others, Journal of Occupational Health Psychology, 2019", pop(t, .8, .6)); chip(img, "5 · WORK & STUDY", LEAF, pop(t, .1, .4))


def s_overall(img, t, T, D):
    doors(img, T, [1] * 5, lit=.75); darken(img, .4)
    plate(img, 960, 150, [("336 TRIALS · 30,483 PEOPLE", 84, "old", CREAM)], P("e17", "three")(T), bg=None)
    plate(img, 960, 480, [SM("BEATS DOING NOTHING", TEAL, 8, 44)], P("e17", "beats")(T)); plate(img, 960, 640, [SM("ROUGHLY MATCHES OTHER GOOD TREATMENTS", CREAM, 6, 40)], P("e17", "roughly")(T))
    source(img, "Goldberg and others, Perspectives on Psychological Science, 2022 · 44 reviews of trials", pop(t, .8, .6))


def s_modest(img, t, T, D):
    doors(img, T, [1] * 5, lit=.75); darken(img, .3)
    for j, (w, s, c) in enumerate((("real", "REAL.", CREAM), ("modest", "MODEST.", AMB), ("not", "NOT A CURE-ALL.", CREAM))):
        t0 = at("e18", w, lead=.15)
        if T >= t0: k = clamp((T - t0) / .2); big(img, 960, 330 + j * 190, s, 130, c, k, scale=1.4 - .4 * ease(k))


# ------------------------------------------------------------------ VI. The honest part
def s_practice(img, t, T, D):
    img.paste(ground("gold")); calendar(img, 500, 540, 1.0, (T - at("f2", "eight")) / 1.6, weeks=8, lit=8, color=GOLD)
    stat(img, T, at("f2", "thirteen"), "13 MINUTES", ["A DAY", "8 weeks to show; 4 were not enough"], "", GOLD, x=1330, y=400, size=130, unit_size=40, w=900)
    source(img, "Basso and others, Behavioural Brain Research, 2019 · one small study of beginners", pop(t, .8, .6))


def s_risk(img, t, T, D):
    img.paste(ground("ink")); person_icons(img, 100, 8, box=(170, 190, 1010, 900), cols=10, on=ROSE, k=clamp(t / 1.6))
    stat(img, T, at("f3", "eight"), "about 8%", ["REPORTED AN", "UNWANTED EFFECT", "most often anxiety"], "", ROSE, x=1490, y=380, size=170, unit_size=40, w=760)
    source(img, "Farias and others, 2020 · 83 studies, 6,703 people · studies that ask each person directly find more", pop(t, .8, .6))


def s_teacher(img, t, T, D):
    img.paste(morning(blur=8, dim=.7)); chibi(img, TEACHER, 520, 950, h=480, T=T, face=1, expr="smile", talk=speaking(T, IDS["f4"]) and (T * .6) % 1 < .4, arms="hold"); sitter(img, 1020, 960, 470, T, SAM, breath=math.sin(T), closed=False, expr="calm")
    plate(img, 1480, 330, [SM("WITH A QUALIFIED", CREAM, 5, 32), SM("TEACHER", CREAM, 5, 32)], P("f4", "qualified")(T)); plate(img, 1480, 560, [SM("AND TELL YOUR", CREAM, 5, 32), SM("CLINICIAN", CREAM, 5, 32)], P("f4", "tell")(T))
    plate(img, 1480, 760, [IT("serious trauma · a psychiatric condition", 30)], P("f4", "serious")(T), bg=None)


# ------------------------------------------------------------------ VII. Where it comes from
@static
def leaves():
    im = tabletop(wood="#5a3d28").copy(); p = Pen((0, 0, W, H))
    for j, (y, r) in enumerate(((330, -3), (520, 2), (710, -1))):
        q = Pen((0, 0, W, H)); q.rbox((330, y - 70, 1590, y + 70), 16, "#d9c08c", 4); q.ell((930, y - 14, 958, y + 14), "#5a3d28", 3)
        for i in range(4):
            for a, b in ((370, 900), (990, 1550)): q.line([(a, y - 42 + i * 28), (b - da2._rnd(j, i, a) * 120, y - 42 + i * 28)], (110, 84, 50), 3)
        q.rotate(r, 960, y); p.over(q)
    sp = p.image(); im.paste(sp, (0, 0), sp); text(im, 960, 1040, "palm-leaf pages, drawn without writing: an illustration, not a manuscript", 26, "serif-italic", (200, 180, 140)); return im


def s_old(img, t, T, D):
    img.paste(leaves()); plate(img, 960, 150, [SM("THE UPANISHADS · INDIA, BEFORE THE 5TH CENTURY BCE", (122, 42, 34), 5, 30), IT("the practice they name: dhyana", 34, INKC)], P("g2", "earliest")(T), bg=PAPERC, border=(74, 52, 30))
    k = P("g2", "two")(T); plate(img, 960, 900, [("ABOUT 2,500 YEARS AGO", 64, "old", INKC)], k, bg=PAPERC, border=(74, 52, 30))


def s_tree(img, t, T, D):
    img.paste(exterior(sky="dawn", hills=1, trees="none", n_trees=0, sun=(1380, 700), horizon=840, clouds=3)); x, y = 820, 850
    with Pen((x - 520, y - 760, x + 520, y + 10)).on(img) as p:
        p.limb([(x - 10, y), (x, y - 260), (x - 30, y - 420)], BLACK, 70, 0); p.limb([(x, y - 300), (x + 150, y - 450)], BLACK, 36, 0); p.limb([(x - 10, y - 330), (x - 180, y - 470)], BLACK, 36, 0)
        for dx, dy, r in ((-220, -520, 190), (0, -600, 220), (230, -520, 190), (-100, -440, 150), (120, -430, 150)): p.ell((x + dx - r, y + dy - r * .8, x + dx + r, y + dy + r * .8), BLACK, 0)
    sitter(img, x + 150, y + 8, 250, T, SAM, breath=math.sin(T * .8), sil="#f0b070", cushion=None)
    caption(img, "The Buddha · 6th to 4th century BCE; the dates are disputed", pop(t, .8, .6))


ROUTES = [("sri", ["india", "lanka"], None), ("south-east", ["india", "burma", "siam"], None), ("tibet", ["india", "tibet"], None), ("china", ["india", "tibet", "china"], "chan"), ("japan", ["china", "korea", "japan"], "zen")]


def s_map(img, t, T, D):
    img.paste(asia_map()); pin(img, *PLACES["india"], k=t / .4)
    for w, path, name in ROUTES:
        t0 = at("g4", w); pts = [PLACES[q] for q in path]
        if w == "china": pts = [PLACES["india"], LL(90, 27.5), LL(101, 30), PLACES["china"]]
        route(img, pts, (T - t0) / 1.2); pin(img, pts[-1][0], pts[-1][1], (T - t0 - 1.0) / .4)
    plate(img, PLACES["china"][0] + 40, PLACES["china"][1] + 80, [("CHAN", 44, "old", INKC)], P("g4", "chan")(T), bg=PAPERC, border=(74, 52, 30))
    plate(img, PLACES["japan"][0] + 30, PLACES["japan"][1] - 110, [("ZEN", 44, "old", INKC)], P("g4", "zen")(T), bg=PAPERC, border=(74, 52, 30))


TRAD = [("daoists", "DAOIST", "sitting and forgetting", 380, 330, -3), ("christians", "CHRISTIAN", "contemplative prayer", 1010, 300, 2), ("jews", "JEWISH", "hitbodedut: time alone in prayer", 900, 700, -2), ("muslims", "MUSLIM", "the Sufi remembrance, dhikr", 1500, 640, 3)]


def s_trads(img, t, T, D):
    img.paste(ground("gold"))
    for w, head, bodyt, x, y, r in TRAD: pinned(img, note(head, [bodyt], 520, size=40, head_size=30, pinned=False), x, y, r, P("g5", w)(T))


def s_living(img, t, T, D):
    img.paste(exterior(sky="sunset", hills=2, trees="none", n_trees=0, sun=(960, 690), horizon=840, clouds=4))
    for i, x in enumerate((260, 560, 960, 1360, 1660)): sitter(img, x, 900 + (i % 2) * 40, 230 + (i % 2) * 40, T + i, SAM, breath=math.sin(T * .8 + i), sil="#f0a05a", cushion=None)
    plate(img, 960, 220, [SM("LIVING TRADITIONS", CREAM, 10, 40)], P("g6", "living")(T)); plate(img, 960, 360, [IT("the secular practice is one doorway among several", 40, CREAM)], P("g6", "secular")(T), bg=None)


MARKS = [(1955, [SM("THE 1950s", AMB, 4, 26), SF("Transcendental Meditation", 30), IT("Maharishi Mahesh Yogi", 26)], ("g7", "fifties")), (1975, [SM("1975", AMB, 4, 26), SF("“The Relaxation Response”", 30), IT("Herbert Benson", 26)], ("g7", "seventy-five")),
         (1979, [SM("1979", AMB, 4, 26), SF("A stress reduction clinic", 30), IT("Jon Kabat-Zinn · Massachusetts", 26)], ("g9", "seventy-nine")), (2000, [SM("ABOUT 2000", AMB, 4, 26), SF("Adapted to prevent depression", 30), IT("Segal, Williams and Teasdale", 26)], ("g10", "two")),
         (2010, [SM("2009 TO 2012", AMB, 4, 26), SF("Meditation apps", 30)], ("g11", "apps"))]


def s_timeline(img, t, T, D):
    img.paste(ground("dawn")); ks = [P(i, w, lead=.5)(T) for yr, rows, (i, w) in MARKS]; last = max([m[0] for m, k in zip(MARKS, ks) if k > 0] or [1950])
    timeline(img, [(yr, rows) for yr, rows, _ in MARKS], ks, y=560, upto=(last - 1950) / 76 + .02)
    for yr in (1950, 2026): text(img, 170 + 1580 * (yr - 1950) / 76, 620, str(yr), 26, "sans-bold", GREY, "mm", 2)
    plate(img, 960, 130, [SM("THE SECULAR DOORWAY", CREAM, 10, 36)], pop(t, .2, .5), bg=None)


def s_papers(img, t, T, D):
    img.paste(ground("dawn")); t0 = at("g11", "one"); t1 = at("g11", "over")
    bars(img, [("1990", 1), ("2000", 6), ("2010", 230), ("2020", 1677), ("2025", 2822)], [pop(T, t0, .4), pop(T, t0 + .5, .4), pop(T, t0 + 1.0, .4), pop(T, t1 - 1.2, .5), pop(T, t1, .6)], box=(460, 330, 1460, 830), vmax=3300, fmt="{:,}", colors=[AMB] * 4 + [TEAL], value_size=44, label_size=32)
    plate(img, 960, 160, [SM("SCIENTIFIC PAPERS A YEAR THAT MENTION MINDFULNESS", CREAM, 4, 32)], pop(t, .2, .5), bg=None)
    source(img, "PubMed, title or abstract · counted on 8 December 2026", pop(t, .8, .6))


# ------------------------------------------------------------------ VIII. Who keeps it going
def s_homes(img, t, T, D):
    img.paste(exterior(sky="dusk", hills=2, trees="round", n_trees=7, horizon=820, clouds=3, stars=40)); R = [(300, 250), (640, 330), (1020, 280), (1400, 340), (1700, 260)]
    for i, (x, h) in enumerate(R):
        with Pen((x - 130, 820 - h - 80, x + 130, 824)).on(img) as p:
            p.rect((x - 100, 820 - h, x + 100, 820), BLACK, 0); p.poly([(x - 124, 820 - h), (x, 820 - h - 70), (x + 124, 820 - h)], BLACK, 0)
            for r in range(int(h / 90)): p.rect((x - 26, 820 - h + 30 + r * 86, x + 26, 820 - h + 80 + r * 86), mix(BLACK, "#f2c14a", pop(t, .3 + i * .25 + r * .1, .5)), 0)
    plate(img, 960, 930, [SM("MANY HOMES", CREAM, 10, 40)], P("h1", "many")(T))


def s_goenka(img, t, T, D):
    img.paste(ground("gold")); plate(img, 960, 220, [("VIPASSANA", 84, "old", CREAM), IT("courses in the tradition of S. N. Goenka", 40, CREAM)], pop(t, .3, .5), bg=None)
    for x, w, s in ((420, "sixty-nine", "SINCE 1969"), (960, "ten", "10-DAY COURSES"), (1500, "free", "NO CHARGE")): plate(img, x, 560, [SM(s, GOLD, 6, 40)], P("h2", w)(T))
    source(img, "the organisation’s own description · dhamma.org", pop(t, .8, .6))


ORGS = [("plum", 0, "PLUM VILLAGE", "France · 1982", "over 200 monks and nuns*", 330, 240, -3), ("mind", 0, "MIND & LIFE INSTITUTE", "1987", "300+ research grants*", 960, 230, 2), ("insight", 0, "INSIGHT MEDITATION SOCIETY", "Massachusetts · 1975", "", 1590, 250, -2),
        ("art", 0, "ART OF LIVING", "1981", "over 180 countries*", 640, 540, 3), ("brahma", 0, "BRAHMA KUMARIS", "1936", "over 130 countries*", 1280, 530, -2), ("eesha", 0, "ISHA FOUNDATION", "1992", "", 640, 810, -2), ("oxford", 0, "OXFORD MINDFULNESS FOUNDATION", "2008", "", 1280, 820, 2)]


def s_orgs(img, t, T, D):
    img.paste(corkboard())
    for w, nth, name, sub, foot, x, y, r in ORGS: pinned(img, note(sub.upper(), [name], 470, size=36, head_size=24, foot=foot), x, y, r, P("h5", w, nth, lead=.4)(T))
    text(img, 960, 1022, "* each organisation’s own figure, from its own page · names only, in no order: no endorsement", 28, "serif-italic", "#f3ead8", alpha=pop(t, 1.0, .6))


def s_apps(img, t, T, D):
    img.paste(ground("cold"))
    for x, w, name, n, u in ((420, "headspace", "HEADSPACE", "105 million+", "downloads"), (960, "calm", "CALM", "180 million+", "downloads"), (1500, None, "INSIGHT TIMER", "30 million", "people")):
        k = P("h6", w)(T) if w else pop(T, E("h6") - .6, .5)
        if k <= .01: continue
        with Pen((x - 120, 200, x + 120, 560)).on(img) as p: p.rbox((x - 90, 220, x + 90, 540), 22, "#1c2230", 5); p.rbox((x - 76, 244, x + 76, 516), 10, mix("#1c2230", TEAL, .5 * k), 0); p.ell((x - 34, 346, x + 34, 414), None, 5, CREAM)
        plate(img, x, 650, [SM(name, CREAM, 6, 34)], k, bg=None); plate(img, x, 760, [(n, 60, "old", AMB if w else GREY), IT(u, 32)], k, bg=None)
    source(img, "the companies’ own pages, read in December 2026 · downloads are not users · plain shapes, not their logos", pop(t, .8, .6))


def s_un(img, t, T, D):
    img.paste(ground("calm")); k = P("h7", "twenty-first")(T); x, y = 560, 520
    with Pen((x - 280, y - 330, x + 280, y + 330)).on(img) as p: p.rbox((x - 250, y - 290, x + 250, y + 290), 18, "#efe6cf", 5); p.rbox((x - 250, y - 290, x + 250, y - 170), 18, "#3a6a8a", 5)
    text(img, x, y - 230, "DECEMBER", 54, "sans-bold", CREAM, "mm", 8); text(img, x, y + 50, "21", 330, "old", INKC, "mm", alpha=k)
    plate(img, 1330, 430, [("WORLD", 80, "old", CREAM), ("MEDITATION DAY", 80, "old", CREAM)], P("h7", "world")(T), bg=None)
    plate(img, 1330, 660, [IT("proclaimed by the United Nations General Assembly", 34), IT("resolution adopted on 6 December 2024", 34)], pop(t, .6, .5), bg=None)


def s_noown(img, t, T, D):
    img.paste(exterior(sky="sunset", hills=2, trees="none", n_trees=0, sun=(960, 690), horizon=840, clouds=4))
    for i, x in enumerate((200, 480, 760, 1160, 1440, 1720)): sitter(img, x, 910 + (i % 2) * 40, 220 + (i % 3) * 30, T + i, SAM, breath=math.sin(T * .8 + i), sil="#f0a05a", cushion=None)
    plate(img, 960, 230, [SM("NOBODY OWNS IT", CREAM, 10, 40)], P("h8", "nobody", lead=.1)(T)); plate(img, 960, 370, [IT("this film recommends no group over another", 40, CREAM)], P("h8", "recommends")(T), bg=None)


# ------------------------------------------------------------------ IX. How many ways, how many people
def s_count(img, t, T, D):
    img.paste(ground("ink")); big(img, 960, 360, "HOW MANY KINDS?", 130, CREAM, pop(t, .2, .4)); plate(img, 960, 640, [SM("NO OFFICIAL COUNT", AMB, 10, 48)], P("i1", "no")(T))


FAM = [("focused", "FOCUSED ATTENTION", "the breath · a mantra", TEAL, 270), ("open", "OPEN AWARENESS", "mindfulness", GOLD, 730), ("kindness", "KINDNESS", "and compassion", VIOLET, 1190), ("movement", "MOVEMENT", "yoga · tai chi", LEAF, 1650)]


def s_families(img, t, T, D):
    img.paste(ground("calm"))
    for j, (w, name, sub, c, x) in enumerate(FAM):
        k = P("i3", w, lead=.4)(T)
        if k <= .01: continue
        glow(img, x, 430, 230, c, .3 * k); pu = math.sin(T * 1.6 + j)
        with Pen((x - 170, 260, x + 170, 600)).on(img) as p:
            if j == 0: p.ell((x - 120, 310, x + 120, 550), None, 6, c); p.ell((x - 22 - 4 * pu, 408 - 4 * pu, x + 22 + 4 * pu, 452 + 4 * pu), c, 4)
            elif j == 1:
                for r in (50, 95, 140): p.ell((x - r - 6 * pu, 430 - r - 6 * pu, x + r + 6 * pu, 430 + r + 6 * pu), None, 5, c)
            elif j == 2: heart(p, x, 430, 110 + 5 * pu, c, 6)
        if j == 3: figure(img, x, 590, 300, "walk", face=1, T=T * 1.2, coat=False, color=rgb(c))
        plate(img, x, 690, [SM(name, c, 3, 26), IT(sub, 30, CREAM)], k, pad=16)
    plate(img, 960, 150, [SM("A FEW FAMILIES", CREAM, 10, 38)], P("i3", "families")(T), bg=None)
    source(img, "this film’s grouping, after Lutz and others (2008) and Dahl, Lutz and Davidson (2015)", pop(t, 1.0, .6))


def s_howmany(img, t, T, D):
    img.paste(exterior(sky="dusk", hills=1, trees="none", n_trees=0, clouds=4, sun=(960, 700), horizon=760))
    crowd(img, 800, n=22, h=150, seed=3, rim="#f0a05a", T=T, hats=False); crowd(img, 930, n=15, h=230, seed=5, rim="#f0a05a", T=T, hats=False); crowd(img, 1090, n=9, h=360, seed=8, rim="#f0a05a", T=T, hats=False)
    big(img, 960, 300, "HOW MANY PEOPLE?", 120, CREAM, pop(t, .2, .4))


def s_us(img, t, T, D):
    img.paste(ground("calm")); bars(img, [("2002", 7.5), ("2022", 17.3)], [P("i8", "seven")(T), P("i8", "seventeen")(T)], box=(620, 330, 1300, 820), vmax=21, fmt="{:g}%", colors=[(110, 116, 126), TEAL], value_size=72, label_size=40, gap=.6)
    plate(img, 960, 160, [SM("US ADULTS WHO MEDITATED IN THE PAST YEAR", CREAM, 5, 34)], pop(t, .2, .5), bg=None)
    source(img, "National Health Interview Survey · Nahin and others, JAMA, 2024", pop(t, .8, .6))


def s_guess(img, t, T, D):
    img.paste(ground("ink")); stat(img, T, at("i9", "two"), "200–500 MILLION?", ["PEOPLE WORLDWIDE, AS OFTEN QUOTED"], "", GREY, y=400, size=150, w=1700)
    stamp(img, 960, 720, "A ROUGH GUESS · NO GLOBAL SURVEY", T, at("i9", "rough"), size=56, rot=-5)
    source(img, "traced to a blog post that cites no survey (mindworks.org)", P("i9", "blog's")(T))


def s_tens(img, t, T, D):
    img.paste(exterior(sky="dawn", hills=2, trees="none", n_trees=0, sun=(960, 700), horizon=840, clouds=3))
    for i, x in enumerate(range(140, 1900, 180)): sitter(img, x, 900 + (i % 2) * 50, 170 + (i % 3) * 25, T + i, SAM, breath=math.sin(T * .8 + i), sil="#f0b070", cushion=None)
    plate(img, 960, 230, [("AT LEAST TENS OF MILLIONS", 76, "old", CREAM)], P("i10", "tens")(T), bg=None); plate(img, 960, 350, [IT("and rising where it is measured", 40, CREAM)], P("i10", "rising")(T), bg=None)
    source(img, "nearly 18 million US adults in 2012 (NCCIH) · 17.3% of US adults in 2022", pop(t, .8, .6))


# ------------------------------------------------------------------ the close
def s_back(img, t, T, D):
    img.paste(morning()); glow(img, 1380, 380, 620, "#ffe2a8", .5); sitter(img, 960, 960, 520, T, SAM_CALM, breath=math.sin(T * .84)); bowl(img, 1380, 960, 1.0, (t - .4) / 2.4)


def s_five(img, t, T, D):
    img.paste(morning(blur=10, dim=.55)); br = math.sin(T * .84); breath_ring(img, 620, 520, 300, br, TEAL, 6); sitter(img, 620, 940, 600, T, SAM_CALM, breath=br)
    left = max(0, 300 - int(t * 9)); plate(img, 1380, 430, [SM("EACH MORNING", CREAM, 8, 32), (f"{left // 60}:{left % 60:02d}", 190, "old", CREAM)], pop(t, .2, .5), bg=None)
    plate(img, 1380, 700, [IT("before the phone", 40, CREAM)], P("k2", "before")(T), bg=None)


def s_meets(img, t, T, D):
    img.paste(office(blur=9, dim=.8)); glow(img, 560, 420, 520, "#ffe2a8", .3); calm(img, SAM, 1020, 1090, h=860, T=T, face=-1, light=-1)
    phone(img, 330, 820, .9, 12, 2, T, buzz=1 if (t * .9) % 1 < .15 else 0)


def s_you(img, t, T, D):
    img.paste(morning(blur=12, dim=.6)); br = math.sin(T * .84); breath_ring(img, 960, 560, 430, br, TEAL, 7); calm(img, SAM_CALM, 960, 1110, h=900, T=T, closed=True, light=1, bob=False)
    plate(img, 420, 880, [SM("A BREATH", CREAM, 8, 40)], P("k5", "breath")(T)); plate(img, 1500, 880, [SM("A FEW MINUTES", CREAM, 8, 40)], P("k5", "few")(T))


def s_start(img, t, T, D):
    img.paste(ground("calm")); stat(img, T, at("k6", "five"), "5 MINUTES", ["THE SAME TIME EACH DAY"], "", TEAL, y=400, size=210, unit_size=50)
    plate(img, 960, 800, [IT("a simple start; there is no magic number", 38)], pop(T, E("k6") - .4, .6), bg=None)


def s_four2(img, t, T, D):
    img.paste(morning(blur=12, dim=.4)); four(img, T, "k7")


def s_end(img, t, T, D):
    img.paste(exterior(sky="dawn", hills=2, trees="round", n_trees=4, sun=(1250, 690), horizon=840, clouds=3)); sitter(img, 420, 880, 300, T, SAM, breath=math.sin(T * .84), sil="#f0b070", cushion=None)
    te = E("k8") - S("k8") + 1.2
    if t > te: end_card(img, "Why We Meditate", t - te, D, sub="TRY FIVE MINUTES TODAY", size=120, dim=.42)


SRC = ("Sources: World Health Organization (fact sheets, 2026; Mental Health Atlas 2024; burn-out, 2019) and International Labour Organization (2021); Gallup (2025); Harvard Health Publishing; "
       "US National Center for Complementary and Integrative Health; US Food and Drug Administration; NHS; National Health Interview Survey; PubMed. Rosengren (2004); Kivimäki (2012); Goyal (2014); "
       "Kuyken (2016, 2022); Hilton (2017); Kirby (2017); Shi (2017); American Heart Association (2017); Cipriani (2018); Bartlett (2019); Basso (2019); Matko and Sedlmeier (2019); Rusch (2019); "
       "Farias (2020); Cuijpers (2021); Goldberg (2022); Kral (2022); Hoge (2023); Singh (2023); Henssler (2024); Nahin (2024); Zainal and Newman (2024), and their co-authors. "
       "Organisations’ and companies’ figures are their own.")


def s_sources(img, t, T, D):
    img.paste(backdrop("#10201f", "#040606")); k = ease(t / .6)
    text(img, 960, 120, "WHY WE MEDITATE", 76, "old", CREAM, alpha=k)
    for i, l in enumerate(wrap(SRC, 30, "serif", 1640)): text(img, 960, 230 + i * 46, l, 30, "serif", CREAM, alpha=ease((t - .3) / .6))
    text(img, 960, 800, "This film is not medical advice. Meditation is not a replacement for medical care; changes to medicine are made with a doctor.", 31, "serif-italic", AMB, alpha=ease((t - .6) / .6))
    text(img, 960, 856, "Facts as of 8 December 2026. Effect sizes are standardised differences, not percentages. Sam is invented; no real person is drawn.", 30, "serif-italic", GREY, alpha=ease((t - .8) / .6))
    text(img, 960, 906, "No organisation is endorsed; no logo is shown. The full list, with links, is in the story’s research.md.", 30, "serif-italic", GREY, alpha=ease((t - 1.0) / .6))


SHOTS = [
    shot(0, s_awake, cam="in", grade="night", tag="3:07 A.M."),
    shot(S("o2") - .3, s_heart, cam=cam(1.0, 1.07), grade="night"),
    shot(S("o3") - .3, s_phone, cam="in", grade="cold"),
    shot(S("o4") - .4, s_nothing, cam=cam(1.0, 1.1, 0, 0, -60, 20), grade="night", tag="NOTHING IS THERE"),
    shot(S("o5") - .3, s_ready, cam="in", grade="tension"),
    shot(E("o5") + 1.0, s_title, cam="still", grade="neutral", trans="black", vig=.4),

    shot(C("a2"), card("I", "What Stress Does to a Body", "bolt"), cam="still", grade="card", trans="black"),
    shot(N("a2"), s_alarm, cam="in", grade="neutral", trans="black", tag="THE STRESS RESPONSE"),
    shot(S("a3") - .3, s_short, cam="right", grade="sunset"),
    shot(S("a4") - .3, s_never, cam="in", grade="storm", tag="THE OFFICE · 9 P.M."),
    shot(S("a5") - .3, s_chronic, cam="still", grade="neutral", trans="dissolve", tag="MONTH AFTER MONTH"),
    shot(S("a6") - .3, numshot("stress", "a6", "twice", "2×", ["THE ODDS OF A HEART ATTACK", "with permanent stress"], "INTERHEART study, 52 countries · Rosengren and others, The Lancet, 2004 · an association", REDC, head="24,767 PEOPLE · 52 COUNTRIES", size=300), cam="still", grade="neutral"),
    shot(S("a8") - .3, numshot("stress", "a8", "seven", "745,000", ["DEATHS IN ONE YEAR, 2016", "linked to working 55 hours a week or more"], "World Health Organization and International Labour Organization, 2021 · a modelled estimate", REDC), cam="still", grade="neutral"),
    shot(S("a9") - .3, s_board, cam=cam(1.03, 1.08), grade="warm"),

    shot(C("b1"), card("II", "Why They Call It an Epidemic", "wave"), cam="still", grade="card", trans="black"),
    shot(N("b1"), s_alone, cam="left", grade="night", trans="black", tag="EVERY CITY · 3:07 A.M."),
    shot(S("b2") - .3, s_gallup, cam="still", grade="neutral"),
    shot(S("b3") - .3, s_trend, cam="still", grade="neutral", trans="dissolve"),
    shot(S("b4") - .3, pair("stress", "b4", ("four", 0, "470 MILLION", ["PEOPLE WITH AN", "ANXIETY DISORDER"]), ("three", 0, "322 MILLION", ["PEOPLE WITH", "DEPRESSION"]), "World Health Organization fact sheets · figures for 2023", REDC), cam="still", grade="neutral"),
    shot(S("b5") - .3, pair("stress", "b5", ("twelve", 0, "12 BILLION", ["WORKING DAYS", "LOST EVERY YEAR"]), ("trillion", 0, "$1 TRILLION", ["A YEAR IN LOST", "PRODUCTIVITY"]), "World Health Organization, “Mental health at work” fact sheet, 2026 · depression and anxiety", AMB), cam="still", grade="neutral"),
    shot(S("b6") - .3, s_burnout, cam="in", grade="cold"),

    shot(C("c1"), card("III", "The Options, and Their Limits", "gear"), cam="still", grade="card", trans="black"),
    shot(N("c1"), s_what, cam="in", grade="neutral", trans="black", tag="THE NEXT MORNING"),
    shot(S("c2") - .3, s_meds, cam="right", grade="neutral"),
    shot(S("c3") - .3, numshot("cold", "c3", "every", "21 of 21", ["ANTIDEPRESSANTS BEAT A PLACEBO", "522 trials · 116,477 people"], "Cipriani and others, The Lancet, 2018", SKY, size=230), cam="still", grade="neutral"),
    shot(S("c5") - .3, s_limits, cam="still", grade="neutral"),
    shot(S("c7") - .3, s_weeks, cam="still", grade="neutral", trans="dissolve"),
    shot(S("c8") - .3, s_therapy, cam="still", grade="neutral"),
    shot(S("c9") - .3, numshot("cold", "c9", "thirteen", "13", ["MENTAL HEALTH WORKERS", "for every 100,000 people · the world median"], "World Health Organization, Mental Health Atlas 2024", SKY, size=330), cam="still", grade="neutral"),
    shot(S("c10") - .3, s_others, cam="still", grade="neutral", trans="dissolve"),
    shot(S("c11") - .3, s_care, cam="still", grade="neutral"),

    shot(C("d1"), card("IV", "Enter Meditation", "sun"), cam="still", grade="card", trans="black"),
    shot(N("d1"), s_enter, cam="in", grade="dawn", trans="black", tag="MORNING"),
    shot(S("d2") - .3, s_define, cam="still", grade="dawn"),
    shot(S("d3") - .3, s_try, cam="in", grade="dawn", tag="TRY IT · HALF A MINUTE"),
    shot(S("d4") - .3, s_sit, cam="in", grade="dawn"),
    shot(S("d5") - .3, s_in, cam="still", grade="dawn"),
    shot(S("d6") - .3, s_out, cam=cam(1.0, 1.04), grade="dawn"),
    shot(S("d7") - .3, s_wander, cam="still", grade="dawn"),
    shot(S("d8") - .3, s_return, cam="still", grade="dawn"),
    shot(S("d9") - .3, s_rep, cam="still", grade="dawn"),
    shot(S("d10") - .3, s_four, cam="in", grade="neutral"),

    shot(C("e1"), card("V", "What It Does", "star"), cam="still", grade="card", trans="black"),
    shot(N("e1"), s_hall, cam="in", grade="neutral", trans="black"),
    shot(S("e2") - .3, door_shot(0, "e2"), cam=cam(1.0, 1.1, 0, 0, -300, 0), grade="neutral"),
    shot(S("e3") - .3, s_goyal, cam="still", grade="neutral"),
    shot(S("e4") - .3, s_hoge, cam="still", grade="neutral"),
    shot(S("e5") - .3, bucket(0)(lambda img, t, T, D: stat(img, T, at("e5", "thirty"), "about −30%", ["RISK OF RELAPSE INTO DEPRESSION", "over 60 weeks, with mindfulness-based therapy"], "Kuyken and others, JAMA Psychiatry, 2016 · 9 trials, 1,258 people · hazard ratio 0.69", ROSE, size=200)), cam="still", grade="neutral"),
    shot(S("e6") - .3, door_shot(1, "e6"), cam=cam(1.0, 1.1, 0, 0, -150, 0), grade="neutral"),
    shot(S("e7") - .3, s_bp, cam="still", grade="neutral"),
    shot(S("e8") - .3, s_painsleep, cam="still", grade="neutral"),
    shot(S("e9") - .3, door_shot(2, "e9"), cam=cam(1.0, 1.1), grade="neutral"),
    shot(S("e10") - .3, s_attention, cam="still", grade="neutral"),
    shot(S("e11") - .3, s_brain, cam="in", grade="neutral"),
    shot(S("e12") - .3, door_shot(3, "e12"), cam=cam(1.0, 1.1, 0, 0, 150, 0), grade="neutral"),
    shot(S("e13") - .3, s_kind, cam="still", grade="neutral"),
    shot(S("e14") - .3, door_shot(4, "e14"), cam=cam(1.0, 1.1, 0, 0, 300, 0), grade="neutral"),
    shot(S("e15") - .3, s_work, cam="still", grade="neutral"),
    shot(S("e16") - .3, bucket(4, "ink")(lambda img, t, T, D: stat(img, T, at("e16", "eight"), "8,376 PUPILS", ["84 SCHOOLS · AGES 11 TO 14", "mindfulness lessons: no benefit found after a year"], "the MYRIAD trial · Kuyken and others, 2022 · smaller trials show small gains", LEAF, size=170)), cam="still", grade="neutral"),
    shot(S("e17") - .3, s_overall, cam="in", grade="neutral", trans="dissolve"),
    shot(S("e18") - .3, s_modest, cam=cam(1.06, 1.1), grade="neutral"),

    shot(C("f2"), card("VI", "The Honest Part", "flame"), cam="still", grade="card", trans="black"),
    shot(N("f2"), s_practice, cam="still", grade="neutral", trans="black"),
    shot(S("f3") - .3, s_risk, cam="still", grade="neutral"),
    shot(S("f4") - .3, s_teacher, cam="in", grade="warm", tag="WITH A TEACHER"),

    shot(C("g2"), card("VII", "Where It Comes From", "sun"), cam="still", grade="card", trans="black"),
    shot(N("g2"), s_old, cam="in", grade="warm", trans="black"),
    shot(S("g3") - .3, s_tree, cam="left", grade="dawn", trans="dissolve", tag="NORTH INDIA"),
    shot(S("g4") - .3, s_map, cam=cam(1.0, 1.06, 0, 0, 60, -20), grade="neutral", trans="dissolve"),
    shot(S("g5") - .3, s_trads, cam="still", grade="warm"),
    shot(S("g6") - .3, s_living, cam="right", grade="sunset", trans="dissolve"),
    shot(S("g7") - .3, s_timeline, cam=cam(1.0, 1.03), grade="neutral"),
    shot(S("g9") - .3, s_timeline, cam=cam(1.03, 1.05, 0, 0, 20, 0), grade="neutral"),
    shot(S("g10") - .3, s_timeline, cam=cam(1.05, 1.0, 20, 0, 0, 0), grade="neutral"),
    shot(at("g11", "one", lead=.6), s_papers, cam="still", grade="neutral", trans="dissolve"),

    shot(C("h1"), card("VIII", "Who Keeps It Going", "tower"), cam="still", grade="card", trans="black"),
    shot(N("h1"), s_homes, cam="left", grade="night", trans="black"),
    shot(S("h2") - .3, s_goenka, cam="still", grade="neutral"),
    shot(S("h5") - .3, s_orgs, cam=cam(1.0, 1.02), grade="warm"),
    shot(at("h5", "art", lead=.6), s_orgs, cam=cam(1.02, 1.04, 0, 10, 0, 20), grade="warm"),
    shot(S("h6") - .3, s_apps, cam="still", grade="neutral"),
    shot(S("h7") - .3, s_un, cam="still", grade="neutral"),
    shot(S("h8") - .3, s_noown, cam="left", grade="sunset", trans="dissolve"),

    shot(C("i1"), card("IX", "How Many Ways, How Many People", "star"), cam="still", grade="card", trans="black"),
    shot(N("i1"), s_count, cam="in", grade="neutral", trans="black"),
    shot(S("i2") - .3, numshot("calm", "i2", "three", "309", ["NAMED TECHNIQUES", "collected by one research team"], "Matko and Sedlmeier, Frontiers in Psychology, 2019", TEAL, size=330), cam="still", grade="neutral"),
    shot(S("i3") - .3, s_families, cam=cam(1.0, 1.02), grade="neutral"),
    shot(at("i3", "kindness", lead=.7), s_families, cam=cam(1.02, 1.04), grade="neutral"),
    shot(S("i7") - .3, s_howmany, cam="left", grade="sunset", trans="dissolve"),
    shot(at("i8", "seven", lead=.9), s_us, cam="still", grade="neutral"),
    shot(S("i9") - .3, s_guess, cam="still", grade="neutral"),
    shot(S("i10") - .3, s_tens, cam="right", grade="dawn", trans="dissolve"),

    shot(C("k1"), card("", "Five Minutes", "sun"), cam="still", grade="card", trans="black"),
    shot(N("k1"), s_back, cam="in", grade="dawn", trans="black", tag="SOME WEEKS ON · 6:40 A.M."),
    shot(at("k2", "he", 1, lead=.3), s_five, cam="still", grade="dawn"),
    shot(S("k4") - .3, s_meets, cam="in", grade="warm", tag="THE SAME OFFICE"),
    shot(S("k5") - .4, s_you, cam=cam(1.0, 1.05), grade="dawn", trans="dissolve"),
    shot(S("k6") - .3, s_start, cam="still", grade="neutral"),
    shot(S("k7") - .3, s_four2, cam="in", grade="dawn"),
    shot(S("k8") - .3, s_end, cam="in", grade="dawn", trans="dissolve"),
    shot(E("k8") + 7.2, s_sources, cam="still", grade="card", trans="black"),
]

if __name__ == "__main__":
    run_shots(SHOTS, cast=sheet)
