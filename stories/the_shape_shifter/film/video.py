"""The Shape-Shifter: the life story of the AI cyber threat. One draw function per shot; every start comes from the narration (S, E, Wd
in kit.py look a line up by its id in script.json). Every date, number, name and quotation on screen is from research.md: change the
two together. Nobody speaks but the narrator. No real person is drawn and no logo is shown: organisations appear as names in type.
This is a defensive, explanatory film: the pictures show that an attack exists, never how to carry one out."""
import da2
from da2 import *
import sfkit
from sfkit import DUR
from cast import *
from kit import *

VR = "#e2574c"


def card(numeral, title, emblem):
    def s_card(img, t, T, D): chapter_card(img, t, D, numeral, title, emblem, fade=.35)
    return s_card


def paste(img, sp, x=0, y=0): img.paste(sp, (x, y), sp)
def pen_to(im, p): sp = p.image(); im.paste(sp, (p.ox, p.oy), sp)
def src(img, s, k=1.0, y=905, x=960): plate(img, x, y, [IT(s, 28, GREY)], k, pad=10)          # who says so, at the foot


# ------------------------------------------------------------------ the title and the cold open
def s_title(img, t, T, D):
    img.paste(backdrop("#0d1a22", "#040506", glow_at=(960, 430), glow_c="#5a1d1d")); k = ease(t / .35); shifter(img, 960, 190, 1.1, T, "adult")
    big(img, 960, 440, "THE SHAPE-SHIFTER", 150, CREAM, k)
    plate(img, 960, 580, [SM("THE LIFE STORY OF THE AI CYBER THREAT", CYAN, 8, 44)], pop(t, .3), bg=None)
    plate(img, 960, 730, [IT("From junk mail to machines that hack,", 62, AMB), IT("and who is building the defence", 62, AMB)], pop(t, .6), bg=None)
    plate(img, 960, 890, [SM("FACTS AS OF DECEMBER 2026", GREY, 6, 26)], pop(t, 1.0), bg=None)


def s_clerk(img, t, T, D):
    img.paste(room(wall="#4a5866", pattern="none", wainscot="#2f3944", floor="#3a3a44", rug=None, props=[("desk", 1380), ("lamp", 1640), ("bookshelf", 1000)], dark=.35, blur=7, dim=.7))
    glow(img, 1500, 620, 520, "#58c4d6", .3); bust(img, CLERK, 560, 1090, 800, T, face=1, expr="neutral", light=1)
    plate(img, 1340, 330, [SM("A FINANCE WORKER", CREAM, 6, 44), IT("an invented figure: the real person was never named", 30)], pop(T, Wd("c1", "finance") - .2), pad=16)


TILES = [(372 + i * 396, 182 + j * 330, 372 + i * 396 + 380, 182 + j * 330 + 312) for j in range(2) for i in range(3)]
TLAB = ("FINANCE CHIEF", "COLLEAGUE", "COLLEAGUE", "COLLEAGUE", "COLLEAGUE", "THE WORKER")


@static
def call_base():
    im = backdrop("#111a24", "#05070a").copy(); p = Pen((300, 110, 1620, 960))
    p.rbox((330, 140, 1590, 880), 26, "#2a2f38", 6); p.rbox((356, 166, 1564, 854), 10, "#0c1116", 3); p.rect((860, 880, 1060, 930), "#2a2f38", 5); p.rbox((720, 924, 1200, 950), 8, "#2a2f38", 5)
    for i, b in enumerate(TILES):
        me = i == 5; head_tile(p, b, "#1c3040" if me else "#22303c", "#7fb0c0" if me else "#55687a", ring=rgb(CYAN) if me else None)
        p.text(b[0] + 18, b[3] - 24, TLAB[i], 20, "sans-bold", CREAM if me else GREY, "lm", 2)
    pen_to(im, p); return im


def s_call(img, t, T, D):
    img.paste(call_base())
    plate(img, 960, 80, [SM("A VIDEO CALL WITH THE FINANCE CHIEF", CREAM, 5, 34)], pop(T, Wd("c1", "video") - .2), pad=12)


def s_transfers(img, t, T, D):
    img.paste(backdrop("#14181c", "#050607", glow_at=(960, 700), glow_c="#5a4a1a"))
    for i in range(15):
        k = pop(T, S("c2") + i * .1)
        if k > 0: put(img, pkt(str(i + 1), 130, "#d8e0c8"), 480 + (i % 5) * 240, 190 + (i // 5) * 125 - 12 * (1 - k), alpha=k)
    slam(img, "US$25 MILLION", T - (Wd("c2", "twentyfive") - .15), size=170, y=650)
    plate(img, 960, 850, [SM("HK$200 MILLION  ·  15 TRANSFERS  ·  5 BANK ACCOUNTS", AMB, 4, 34)], pop(T, Wd("c2", "million")), pad=14)


def s_fake(img, t, T, D):
    img.paste(call_base()); t0 = Wd("c3", "everyone") - .3
    for i, b in enumerate(TILES[:5]):
        k = pop(T, t0 + i * .22)
        if k <= 0: continue
        with Pen((b[0] - 6, b[1] - 6, b[2] + 6, b[3] + 6)).on(img) as p: p.rbox(b, 14, mix("#22303c", "#5a1a1a", k), 6, VR)
        shifter(img, (b[0] + b[2]) / 2, (b[1] + b[3]) / 2 - 6, 1.05, T + i, "young", k=k)
    stamp(img, 770, 500, "FAKE", T, Wd("c3", "fake") - .1, 150, RED, -8)
    plate(img, 960, 80, [SM("HONG KONG POLICE BRIEFING  ·  4 FEBRUARY 2024", CREAM, 4, 30)], pop(T, Wd("c3", "police")), pad=12)


def s_grew(img, t, T, D):
    img.paste(stage(color="#ffb8a0", floor_y=880)); shifter(img, 960, 470, 2.1, T, "adult")
    plate(img, 960, 150, [IT("Something had learned to wear other people’s faces.", 46, CREAM)], pop(t, .2), bg=None)
    big(img, 960, 830, "This is how it grew up.", 84, AMB, pop(T, Wd("c4", "this") - .2))


# ------------------------------------------------------------------ I. A Filter Is Born
def s_defside(img, t, T, D):
    img.paste(backdrop("#12201c", "#050806", glow_at=(700, 500), glow_c="#1d5a3a"))
    with Pen((500, 280, 900, 760)).on(img) as p: shield(p, 700, 520, 2.4)
    shifter(img, 1260, 520, 1.5, T, "child", k=pop(T, Wd("a2", "born") - .2))
    plate(img, 1260, 760, [SM("THE SHIFTER, NEWBORN: JUNK MAIL", GREY, 3, 24)], pop(T, Wd("a2", "born") + .2), pad=10)
    big(img, 960, 880, "BORN ON THE DEFENDERS’ SIDE", 70, CREAM, pop(T, Wd("a2", "side") - .2), "sans-bold")


@static
def spam_base():
    im = tabletop(wood="#5a4632").copy()
    place(im, paper((("A PLAN FOR SPAM", 46, "old"), ("Paul Graham", 36, "serif-bold"), ("August 2002", 30, "serif-italic")), 460, 600, 3), 420, 520, -5)
    return im


def s_spam(img, t, T, D):
    img.paste(spam_base()); t0 = Wd("a2", "learned") - .3
    plate(img, 1060, 200, [SM("JUNK", VR, 8, 40)], pop(t, .3), pad=14, border=rgb(VR)); plate(img, 1520, 200, [SM("REAL MAIL", GREEN, 8, 40)], pop(t, .3), pad=14, border=rgb(GREEN))
    for i in range(10):
        junk = i % 2 == 0; k = ease((T - (t0 + i * .42)) / .5)
        if k <= 0: continue
        x1 = 1060 if junk else 1520; y1 = 330 + (i // 2) * 100; x = lerp(1290, x1, k); y = lerp(150, y1, k) - 60 * math.sin(k * math.pi)
        put(img, pkt("", 130, "#e9dfc6" if not junk else "#e4cfc0", mark="x" if junk and k > .95 else None), x, y, alpha=clamp(k * 3))
        if not junk and k > .95: tick(img, x1 + 96, y1, 20, 1, GREEN, 8)
    plate(img, 1290, 880, [SF("a filter that learned from examples", 40)], pop(T, Wd("a2", "learned") - .2), pad=14)


@static
def cgc_base():
    im = stage(color="#bfe3ff", floor_y=760, spread=900).copy(); p = Pen((80, 400, 1840, 800))
    for i in range(7): computer(p, 240 + i * 240, 740, 1.15, screen="#12303a")
    pen_to(im, p); return im


def s_cgc(img, t, T, D):
    img.paste(cgc_base()); slam(img, "2016", t - .3, size=190, y=170)
    t0 = Wd("a4", "found") - .2; t1 = Wd("a4", "patched") - .2
    for i in range(7):
        x = 240 + i * 240; k = pop(T, t0 + i * .1); k2 = pop(T, t1 + i * .1)
        if k > 0 and k2 < 1:
            with Pen((x - 50, 380, x + 50, 500)).on(img) as p: bug(p, x, 450 - 10 * (1 - k), .8)
        if k2 > 0: tick(img, x, 440, 34, k2)
    plate(img, 960, 860, [SM("DARPA CYBER GRAND CHALLENGE  ·  AUGUST 2016", CREAM, 4, 32), IT("machines found and patched software flaws by themselves", 32)], pop(T, Wd("a4", "darpa") - .2), pad=14)


# ------------------------------------------------------------------ II. It Learns to Write
@static
def chat_base():
    im = backdrop("#101c26", "#05080b", glow_at=(730, 520)).copy(); p = Pen((340, 200, 1120, 860))
    p.rbox((360, 220, 1100, 840), 22, "#18222c", 5); p.rect((360, 220, 1100, 290), "#243240", 0); p.rbox((360, 220, 1100, 840), 22, None, 5)
    for i in range(3): p.ell((392 + i * 40, 244, 414 + i * 40, 266), ("#d8423a", "#f2b04a", "#7fc96a")[i], 2)
    pen_to(im, p); return im


def s_chat(img, t, T, D):
    img.paste(chat_base()); n = (T - Wd("b1", "chatgpt")) * 3.2
    with Pen((380, 300, 1090, 830)).on(img) as p:
        for i in range(9):
            f = clamp(n - i); w = (560, 610, 420, 0, 600, 580, 610, 300, 0)[i]
            if f > 0 and w: p.line([(420, 350 + i * 52), (420 + w * f, 350 + i * 52)], CREAM if i else CYAN, 12)
        if int(T * 2) % 2 == 0: p.rect((420, 770, 436, 806), CYAN, 0)
    plate(img, 730, 130, [SM("30 NOVEMBER 2022  ·  CHATGPT OPENS TO THE PUBLIC", CREAM, 3, 30)], pop(T, Wd("b1", "chatgpt") - .3), pad=12)
    k = pop(T, Wd("b1", "fluent") - .3); shifter(img, 1480, 470, 1.7, T, "young", k=k)
    plate(img, 1480, 760, [SM("FLUENT WRITING, CHEAP", AMB, 5, 38)], pop(T, Wd("b1", "fluent")), pad=14)
    plate(img, 1480, 850, [SM("THE SHIFTER LEARNS TO WRITE", GREY, 3, 24)], pop(T, Wd("b1", "fluent") + .4), bg=None)


@static
def mail_sp(title, lines, bad=()):
    w, h = 640, 600; p = Pen((0, 0, w, h)); p.rect((3, 3, w - 3, h - 3), PAPERC, 3); p.text(40, 60, title, 26, "sans-bold", (120, 100, 80), "lm", 4); p.line([(40, 90), (w - 40, 90)], shade(PAPERC, .7), 2); y = 150
    for l in lines:
        p.text(40, y, l, 34, "serif-bold", INKC, "lm"); x = 40
        for wd in l.split(" "):
            ww = text_w(wd, 34, "serif-bold")
            if wd.strip(",.") in bad: p.line([(x + i * 10, y + 26 + (4 if i % 2 else 0)) for i in range(int(ww / 10) + 1)], VR, 3.5)
            x += ww + text_w(" ", 34, "serif-bold")
        y += 76
    da2._greek(p, 40, y + 10, w - 40, h - 40, seed=5); return p.image()


@static
def phish_base(): return tabletop(wood="#4a3a2e").copy()


def s_phish(img, t, T, D):
    img.paste(phish_base()); k = pop(T, Wd("b2", "without") - .3)
    place(img, mail_sp("BEFORE", ("Dear Costumer,", "You acount is suspnded.", "Plese verifcation now."), ("Costumer", "acount", "suspnded", "Plese", "verifcation")), 500, 500, -4)
    if k > 0: place(img, mail_sp("AFTER", ("Dear customer,", "Your account is suspended.", "Please verify it now.")), 1420, 500 + 20 * (1 - k), 3, alpha=k)
    plate(img, 960, 120, [SM("ILLUSTRATION: INVENTED TEXT", GREY, 4, 24)], pop(t, .4), pad=10)
    src(img, "UK NCSC, January 2024: lures “without the translation, spelling and grammatical mistakes that often reveal phishing”", pop(T, Wd("b2", "spelling") - .2), 890)


@static
def worm_base():
    im = corkboard().copy(); place(im, note("JULY 2023", ["“WormGPT”", "a chatbot advertised on criminal forums for business email fraud"], 680, head_size=56, size=38, foot="reported by the security firm SlashNext"), 960, 470, -2)
    return im


def s_worm(img, t, T, D):
    img.paste(worm_base()); stamp(img, 1300, 850, "VENDOR-REPORTED", T, Wd("b2", "wormgpt") + .5, 58, "#f3ead8", -5)


FIVE = (("RUSSIA-LINKED", "Forest Blizzard"), ("NORTH KOREA-LINKED", "Emerald Sleet"), ("IRAN-LINKED", "Crimson Sandstorm"), ("CHINA-LINKED", "Charcoal Typhoon"), ("CHINA-LINKED", "Salmon Typhoon"))
FX = (260, 610, 960, 1310, 1660)


@static
def five_base():
    im = corkboard().copy()
    for i, (h, n) in enumerate(FIVE): place(im, note(h, [n], 320, head_size=21, size=32), FX[i], 560 + (30 if i % 2 else 0), (-4, 3, -2, 4, -3)[i])
    return im


def s_five(img, t, T, D):
    img.paste(five_base())
    for i in range(4): string(img, (FX[i], 478 + (30 if i % 2 else 0)), (FX[i + 1], 478 + (0 if i % 2 else 30)), ease((t - .3 - i * .3) / .6), sag=8)
    plate(img, 960, 220, [SM("MICROSOFT AND OPENAI  ·  14 FEBRUARY 2024", CREAM, 4, 34), IT("five state-linked groups, under the names Microsoft gives them", 30)], pop(t, .2), pad=16)


def s_assist(img, t, T, D):
    img.paste(backdrop("#101a24", "#05070a", glow_at=(960, 400))); t0 = S("b4") + 0
    with Pen((780, 220, 1140, 580)).on(img) as p: chip(p, 960, 400, 1.7)
    for i, (x, y, s) in enumerate(((400, 300, "RESEARCH"), (400, 500, "SCRIPTING"), (1520, 400, "DRAFTING LURES"))):
        k = pop(t, .2 + i * .35); plate(img, x, y, [SM(s, AMB, 5, 36)], k, pad=14)
        arrow(img, (x + (190 if x < 960 else -230), y), (810 if x < 960 else 1110, 400 + (y - 400) * .3), GREY, k, 5, 16)
    kq = pop(T, Wd("b4", "no") - .3)
    plate(img, 960, 730, [SF("“… has not identified significant attacks", 40), SF("employing the LLMs we monitor closely.”", 40), IT("Microsoft Threat Intelligence, 14 February 2024", 30)], kq, pad=18)
    plate(img, 960, 890, [SM("SO FAR: AN ASSISTANT", CYAN, 6, 30)], pop(T, Wd("b4", "no") + .6), bg=None)


# ------------------------------------------------------------------ III. It Borrows a Voice and a Face
@static
def voice_base():
    im = backdrop("#0e1220", "#040508", glow_at=(1250, 470), glow_c="#1d3a5a").copy(); p = Pen((380, 150, 860, 900)); phone(p, 620, 520, 3.7, "#14242e"); pen_to(im, p); return im


def s_voice(img, t, T, D):
    img.paste(voice_base()); wave(img, 620, 470, 220, 150, T, CYAN, 12, 2)
    wave(img, 1310, 430, 820, 330, T, CYAN, 40, 0, pop(t, .2, 1.0)); shifter(img, 1310, 190, .8, T, "young", k=pop(T, Wd("f2", "speak") - .2))
    plate(img, 620, 110, [SM("BRITAIN  ·  MARCH 2019", CREAM, 5, 30)], pop(t, .3), pad=12)
    plate(img, 1310, 700, [SM("A CALL IN THE BOSS’S VOICE", CREAM, 5, 40)], pop(T, Wd("f2", "head") - .2), pad=14)
    plate(img, 1310, 800, [IT("the head of a British energy firm, never named", 30)], pop(T, Wd("f2", "british")), bg=None)


def s_euro(img, t, T, D):
    img.paste(backdrop("#161214", "#060405", glow_at=(960, 360), glow_c="#5a3a1a")); slam(img, "€220,000", t - .15, size=250, y=300)
    plate(img, 960, 600, [SF("The insurer, Euler Hermes, believed that software", 40), SF("had imitated the voice.", 40), IT("reported by The Wall Street Journal, August 2019", 30)], pop(T, Wd("f2", "insurer") - .3), pad=18)
    stamp(img, 960, 830, "NEVER PROVEN", T, Wd("f2", "cloned") - .2, 70, RED, -5)


def _calltiles(p, box):
    x0, y0, x1, y1 = box; w = (x1 - x0 - 8) / 3; h = (y1 - y0 - 6) / 2
    for j in range(2):
        for i in range(3): head_tile(p, (x0 + 2 + i * (w + 2), y0 + 2 + j * (h + 2), x0 + 2 + i * (w + 2) + w, y0 + 2 + j * (h + 2) + h), "#56503f", "#8a7f64", w=2)


@static
def arup_base():
    im = tabletop(wood="#4a3a2e").copy(); place(im, photo(_calltiles, "the video call", 560, 470, stamp="FAKE"), 470, 400, -7)
    place(im, note("HK$200 MILLION", ["The clips were recorded in advance, police said."], 520, head_size=40, size=32, pinned=False), 520, 780, 3)
    return im


@static
def arup_paper(): return paper((("ARUP", 76, "old"), ("statement of 17 May 2024", 30, "serif-italic"), ("“We can confirm that fake voices and images were used.”", 44, "serif-bold")), 660, 560, 0)


def s_arup(img, t, T, D):
    img.paste(arup_base()); k = pop(T, Wd("f4", "arup") - .3)
    if k > 0: place(img, arup_paper(), 1320, 480 + 20 * (1 - k), 4, alpha=k)
    src(img, "Arup is an engineering firm; its statement was reported by the press, May 2024", pop(T, Wd("f4", "confirmed")), 900, 1320)


# ------------------------------------------------------------------ IV. It Learns to Hack
@static
def code_wall(seed=3, c0="#0b1620"):
    im = backdrop(c0, "#04070a").copy(); p = Pen((0, 0, W, H)); R = random.Random(seed)
    for r in range(22):
        y = 110 + r * 38; x = 200 + R.choice((0, 40, 80, 120))
        for _ in range(R.randint(2, 5)):
            w = R.randint(60, 260)
            if x + w > 1720: break
            p.line([(x, y), (x + w, y)], mix("#14303c", R.choice(("#58c4d6", "#7fc96a", "#f2b04a", "#8fa3b4")), .4), 9); x += w + 26
    paste(im, p.image()); return im


def s_readcode(img, t, T, D):
    img.paste(code_wall()); darken(img, .5); shifter(img, 960, 420, 1.9, T, "young", "flat")
    big(img, 960, 800, "IT LEARNED TO READ CODE", 92, CREAM, pop(t, .3), "sans-bold")


def s_sleep(img, t, T, D):
    img.paste(code_wall()); darken(img, .8); f = ease((T - Wd("h2", "google")) / 2.2); x = lerp(500, 1000, f); y = 110 + 38 * 10 + 60 * math.sin(f * math.pi) * (1 - f)
    kf = pop(T, Wd("h2", "found") - .2)
    with Pen((420, 420, 1320, 560)).on(img) as p:
        if kf > 0: p.line([(880, 490), (1120, 490)], mix("#14303c", VR, kf), 11); bug(p, 1000, 484, .62 * kf + .01)
    with Pen((x - 190, y - 170, x + 270, y + 270)).on(img) as p:
        p.line([(x + 100, y + 100), (x + 230, y + 230)], OUT, 30); p.line([(x + 100, y + 100), (x + 230, y + 230)], "#8a6a42", 18); p.ell((x - 140, y - 140, x + 140, y + 140), None, 16); p.ell((x - 140, y - 140, x + 140, y + 140), None, 8, (200, 208, 214))
    plate(img, 620, 130, [SM("GOOGLE  ·  “BIG SLEEP”  ·  NOVEMBER 2024", CREAM, 4, 34)], pop(T, Wd("h2", "google") - .2), pad=14)
    plate(img, 960, 800, [SF("an exploitable flaw in SQLite, fixed before it shipped", 40), IT("“the first public example” of an AI agent finding one in widely used software, said Google", 30)], kf, pad=16)
    stamp(img, 1520, 330, "A FIRST", T, Wd("h2", "first") - .1, 90, "#f3ead8", -8)


def s_aixcc(img, t, T, D):
    img.paste(backdrop("#12181e", "#050607", glow_at=(560, 480))); t0 = Wd("h3", "fiftyfour") - .5; n = clamp((T - t0) / 1.4) * 54
    with Pen((300, 240, 840, 680)).on(img) as p:
        for i in range(63):
            x = 330 + (i % 9) * 56; y = 270 + (i // 9) * 56; on = i < n
            p.rbox((x, y, x + 46, y + 46), 6, AMB if on else (30, 36, 44), 3, OUT if on else (70, 78, 88))
    plate(img, 560, 740, [SM("63 PLANTED FLAWS", GREY, 4, 28)], pop(t, .4), pad=10)
    plate(img, 960, 130, [SM("DARPA AI CYBER CHALLENGE  ·  FINAL  ·  AUGUST 2025", CREAM, 4, 34)], pop(t, .2), pad=14)
    big(img, 1300, 340, "54 of 63", 150, AMB, pop(T, Wd("h3", "fiftyfour") - .2)); plate(img, 1300, 470, [SM("PLANTED FLAWS FOUND  ·  43 PATCHED", CREAM, 3, 28)], pop(T, Wd("h3", "planted") - .2), pad=10)
    big(img, 1300, 640, "18", 170, VR, pop(T, Wd("h3", "eighteen") - .2)); plate(img, 1300, 780, [SM("REAL FLAWS FOUND, NOT PLANTED", CREAM, 3, 28)], pop(T, Wd("h3", "real") - .1), pad=10)
    src(img, "DARPA results, 8 August 2025", pop(t, .8), 890, 560)


def s_serves(img, t, T, D):
    img.paste(stage(color="#ff9a8a", floor_y=880)); shifter(img, 960, 430, 2.0, T, "adult", "flat")
    big(img, 960, 810, "THE SAME SKILL SERVES ATTACKERS", 80, CREAM, pop(t, .3), "sans-bold")


SPY = ((430, 580, -3, "ATTRIBUTED", ["by Anthropic, “with high confidence”, to a Chinese state-sponsored group"]), (960, 600, 2, "ABOUT 30 TARGETS", ["success “in a small number of cases”"]),
       (1490, 580, 4, "80 TO 90%", ["of the work done by the AI model; people at 4 to 6 decision points"]))


@static
def spy_base():
    im = corkboard().copy()
    for x, y, r, h, l in SPY: place(im, note(h, l, 480, head_size=38, size=32), x, y, r)
    return im


def s_spy(img, t, T, D):
    img.paste(spy_base()); t0 = Wd("h5", "anthropic") - .2
    string(img, (430, 446), (960, 486), ease((T - t0 - .4) / .7), sag=8); string(img, (960, 486), (1490, 446), ease((T - t0 - .9) / .7), sag=8)
    plate(img, 960, 210, [SM("ANTHROPIC  ·  REPORT OF 13 NOVEMBER 2025", CREAM, 4, 34), IT("a spying campaign that misused its own model", 30)], pop(T, t0), pad=16)
    t1 = Wd("h5", "outside") - .1; stamp(img, 520, 880, "DISPUTED", T, t1 + .3, 84, "#f3ead8", -7)
    plate(img, 1240, 880, [IT("outside researchers: too little technical evidence was published", 32, CREAM)], pop(T, t1), pad=14)


def s_mythos(img, t, T, D):
    img.paste(backdrop("#14121c", "#050408", glow_at=(500, 480), glow_c="#3a2a6a"))
    with Pen((260, 220, 740, 800)).on(img) as p:
        chip(p, 500, 470, 1.7, "#7a5ab0")
        for i in range(7): x = 300 + i * 66.6; p.line([(x, 260), (x, 690)], OUT, 13); p.line([(x, 260), (x, 690)], "#8fa3b4", 7)
        p.rbox((286, 244, 714, 276), 8, "#8fa3b4", 4); p.rbox((286, 676, 714, 708), 8, "#8fa3b4", 4); padlock(p, 500, 742, .5, BRASS)
    plate(img, 960, 120, [SM("ANTHROPIC  ·  7 APRIL 2026", CREAM, 5, 34)], pop(t, .2), pad=14)
    plate(img, 500, 880, [SF("“Claude Mythos Preview”", 36), IT("not made generally available", 30)], pop(T, Wd("h7", "mythos") - .2), pad=14)
    kg = pop(T, Wd("h7", "gave") - .2); arrow(img, (780, 470), (1090, 470), AMB, kg, 9, 26)
    for i in range(3):
        k = pop(T, Wd("h7", "defenders") - .2 + i * .15)
        if k > 0:
            with Pen((1150 + i * 180, 370, 1350 + i * 180, 580)).on(img) as p: shield(p, 1250 + i * 180, 470 + 10 * (1 - k), 1.05)
    plate(img, 1430, 670, [SM("DEFENDERS FIRST", GREEN, 6, 40), IT("to find and fix flaws: “Project Glasswing”", 30)], pop(T, Wd("h7", "defenders")), pad=14)
    stamp(img, 1430, 850, "VENDOR-REPORTED", T, Wd("h7", "first") + .2, 50, RED, -5)


def s_loop(img, t, T, D):
    img.paste(backdrop("#1c1012", "#070405", glow_at=(960, 420), glow_c="#5a1d1d"))
    with Pen((700, 150, 1220, 620)).on(img) as p: agent(p, 960, 470, 1.25, "#a03a3a", T)
    plate(img, 420, 430, [SM("FIND A FLAW", AMB, 5, 40)], pop(T, Wd("h8", "finding") - .2), pad=16); plate(img, 1500, 430, [SM("EXPLOIT IT", VR, 5, 40)], pop(T, Wd("h8", "exploiting") - .2), pad=16)
    k = pop(T, Wd("h8", "exploiting")); arrow(img, (600, 380), (760, 380), AMB, k, 7, 20); arrow(img, (1160, 380), (1330, 380), VR, k, 7, 20)
    plate(img, 960, 120, [SM("GOOGLE THREAT INTELLIGENCE GROUP  ·  16 NOVEMBER 2026", CREAM, 3, 30)], pop(t, .2), pad=12)
    plate(img, 960, 680, [SM("NO HUMAN IN THE LOOP", CREAM, 8, 44)], pop(T, Wd("h8", "no") - .2), pad=16, border=rgb(VR))
    plate(img, 640, 840, [SM("FAST", AMB, 8, 44)], pop(T, Wd("h8", "fast") - .2), pad=14)
    plate(img, 1240, 840, [SM("NOISY", CYAN, 8, 44), IT("it leaves traces that defenders can detect", 30)], pop(T, Wd("h8", "noisy") - .2), pad=14)


# ------------------------------------------------------------------ V. It Turns on Its Own Kind
def s_target(img, t, T, D):
    img.paste(backdrop("#1a1014", "#060405", glow_at=(960, 440), glow_c="#5a1d1d"))
    with Pen((560, 60, 1360, 840)).on(img) as p:
        for i, r in enumerate((330, 250)): rr = r + 8 * math.sin(T * 2 + i); p.ell((960 - rr, 440 - rr, 960 + rr, 440 + rr), None, 9, VR)
        for a in range(4): c, s_ = math.cos(a * math.pi / 2), math.sin(a * math.pi / 2); p.line([(960 + c * 210, 440 + s_ * 210), (960 + c * 370, 440 + s_ * 370)], VR, 9)
        chip(p, 960, 440, 2.0)
    big(img, 960, 890, "NOW AI SYSTEMS ARE TARGETS", 78, CREAM, pop(t, .3), "sans-bold")


@static
def hidden_doc():
    w, h = 520, 640; p = Pen((0, 0, w, h)); p.rect((3, 3, w - 3, h - 3), PAPERC, 3); da2._greek(p, 44, 60, w - 44, 300, seed=2)
    p.rect((36, 318, w - 36, 372), "#f0c4b8", 2.5, VR); p.text(w / 2, 345, "text hidden in the page", 30, "serif-italic", (150, 30, 30)); da2._greek(p, 44, 400, w - 44, h - 50, seed=4); return p.image()


@static
def inject_base():
    im = backdrop("#141018", "#050406", glow_at=(1300, 440), glow_c="#3a2a5a").copy(); place(im, hidden_doc(), 470, 520, -4); return im


def s_inject(img, t, T, D):
    img.paste(inject_base()); km = pop(T, Wd("i2", "mistakes") - .2, .6)
    arrow(img, (770, 470), (1110, 450), mix(rgb(GREY), rgb(VR), km), pop(T, Wd("i2", "text") - .2), 8, 24)
    with Pen((1150, 290, 1450, 590)).on(img) as p: chip(p, 1300, 440, 1.6, mix("#3a6a8a", "#a03a3a", km))
    plate(img, 1300, 150, [SM("PROMPT INJECTION", CREAM, 8, 46), IT("named by Simon Willison, September 2022", 30)], pop(T, Wd("i2", "prompt") - .2), pad=16)
    plate(img, 1300, 690, [SF("text that a model mistakes for an order", 40)], km, pad=16)
    plate(img, 1300, 820, [IT("it can sit in a document, a web page or an email", 30)], pop(T, Wd("i2", "order") - .2), bg=None)


def s_poison(img, t, T, D):
    img.paste(backdrop("#121a14", "#040605", glow_at=(430, 400), glow_c="#3a5a1d")); t0 = Wd("i3", "two") - .15
    slam(img, "250", T - t0, size=280, y=400, x=430, color=VR); plate(img, 430, 600, [SM("PLANTED DOCUMENTS", CREAM, 6, 36)], pop(T, Wd("i3", "planted") - .2), pad=12)
    with Pen((1210, 230, 1530, 550)).on(img) as p:
        chip(p, 1370, 390, 1.6); kd = pop(T, Wd("i3", "back") - .2)
        if kd > 0: p.rbox((1400, 400, 1450, 486), 6, mix("#3a6a8a", VR, kd), 4); p.ell((1436, 440, 1446, 450), OUT, 0)
    for i in range(7):
        f = ((T * .45 + i / 7) % 1); x = lerp(900, 1230, f); put(img, pkt("", 70, "#e9dfc6" if i % 3 else "#e8a090"), x, 390 + 24 * math.sin(i * 2.1), alpha=clamp(min(f, 1 - f) * 6) * pop(T, Wd("i3", "planted")))
    plate(img, 1370, 650, [SF("a back door, in every model size tested", 38), IT("600 million to 13 billion parameters; a narrow test trigger", 28)], pop(T, Wd("i3", "back") - .2), pad=14)
    plate(img, 960, 100, [SM("DATA POISONING", CREAM, 8, 46)], pop(t, .2), pad=14)
    src(img, "Anthropic, the UK AI Security Institute and the Alan Turing Institute, October 2025", pop(T, Wd("i3", "study") - .2), 850)


def s_theft(img, t, T, D):
    img.paste(backdrop("#101822", "#04060a", glow_at=(960, 400))); kc = ease((t - .5) / max(1.5, D - 2.5))
    with Pen((370, 250, 670, 550)).on(img) as p: chip(p, 520, 400, 1.5)
    q = Pen((1250, 250, 1550, 550)); chip(q, 1400, 400, 1.5, "#8a5a3c"); put(img, q.image(), 1250, 250, "lt", alpha=.12 + .88 * kc)
    for i in range(8):
        f = (T * .5 + i / 8) % 1; back = i % 2; x = lerp(1230, 690, f) if not back else lerp(690, 1230, f); y = 360 if not back else 440
        text(img, x, y, "?" if not back else "!", 44, "sans-bold", AMB if not back else CYAN, alpha=clamp(min(f, 1 - f) * 6))
    plate(img, 960, 120, [SM("MODEL THEFT, BY QUESTIONING", CREAM, 6, 44), IT("the companies call it model extraction, or distillation", 30)], pop(t, .2), pad=14)
    plate(img, 520, 600, [SM("THE ORIGINAL", GREY, 4, 26)], 1, bg=None); plate(img, 1400, 600, [SM("THE COPY", GREY, 4, 26)], kc, bg=None)
    plate(img, 520, 770, [SM("GOOGLE  ·  FEBRUARY 2026", AMB, 4, 30), IT("one campaign of more than 100,000 prompts", 30, CREAM)], pop(T, Wd("i4", "google") - .2), pad=14)
    plate(img, 1400, 770, [SM("ANTHROPIC  ·  FEBRUARY 2026", AMB, 4, 30), IT("more than 16 million exchanges", 30, CREAM)], pop(T, Wd("i4", "anthropic") - .2), pad=14)
    stamp(img, 960, 890, "VENDOR-REPORTED", T, Wd("i4", "reported"), 46, RED, -3)


def s_perm(img, t, T, D):
    img.paste(backdrop("#16121e", "#050408", glow_at=(960, 480), glow_c="#3a2a6a"))
    with Pen((560, 120, 1360, 760)).on(img) as p: agent(p, 960, 520, 2.0, "#7a5ab0", T)
    for i, (x, y, s) in enumerate(((520, 330, "YOUR MAIL"), (960, 100, "YOUR FILES"), (1400, 330, "YOUR TOOLS"))): plate(img, x, y, [SM(s, AMB, 5, 32)], pop(t, .3 + i * .3), pad=12)
    plate(img, 960, 850, [SM("AN AGENT ACTS WITH YOUR PERMISSIONS", CREAM, 5, 42)], pop(T, Wd("i5", "acts") - .2), pad=16)


def s_echo(img, t, T, D):
    img.paste(backdrop("#16121e", "#050408", glow_at=(960, 480), glow_c="#3a2a6a")); t0 = Wd("i5", "one") - .3; t1 = Wd("i5", "leak") - .2
    with Pen((720, 230, 1200, 660)).on(img) as p: agent(p, 960, 520, 1.3, "#7a5ab0", T)
    f = ease((T - t0) / 1.2); put(img, pkt("", 150, "#e8a090"), lerp(300, 800, f), 520, alpha=1 if f < .98 else 0)
    g = ease((T - t1) / 1.2)
    if g > 0: put(img, pkt("", 150, "#d8e0c8"), lerp(1120, 1620, g), 520, alpha=clamp(g * 4))
    plate(img, 300, 660, [SM("ONE EMAIL", VR, 5, 32)], pop(T, t0), pad=12); plate(img, 1620, 660, [SM("DATA LEAVES", VR, 5, 32)], pop(T, t1), pad=12)
    plate(img, 960, 120, [SM("“ECHOLEAK”  ·  CVE-2025-32711", CREAM, 5, 40), IT("in an office assistant; reported by Aim Security, June 2025", 30)], pop(t, .2), pad=14)
    stamp(img, 960, 830, "SINCE FIXED", T, Wd("i5", "fixed") - .1, 70, "#7fc96a", -5)


# ------------------------------------------------------------------ VI. Who Is in the Room
GROUPS = ("Model makers", "Platforms and clouds", "Security vendors", "Companies securing AI", "Public bodies")


def s_groups(img, t, T, D):
    img.paste(corkboard())
    for i, g in enumerate(GROUPS):
        k = pop(t, .3 + i * .28)
        if k > 0: place(img, note(str(i + 1), [g], 320, head_size=64, size=34), FX[i], 540 + (30 if i % 2 else 0) + 20 * (1 - k), (-4, 3, -2, 4, -3)[i], alpha=k)
    plate(img, 960, 220, [SM("WHO IS INVOLVED?", CREAM, 8, 50)], pop(t, .1), pad=16)
    plate(img, 960, 880, [SM("NAMED FOR THEIR ROLE  ·  NOT RANKED", AMB, 6, 38)], pop(T, Wd("w1", "named") - .2), pad=14)


def names(lid, num, title, sub, items, w=320, y=560, size=28):
    """A board for one group: a heading, and a card per name that is pinned up as the narrator says it. items: (word, name, role)."""
    n = len(items); xs = [960 + (i - (n - 1) / 2) * (350 if n > 4 else 410) for i in range(n)]

    def s(img, t, T, D):
        img.paste(corkboard())
        plate(img, 960, 200, [SM("%d  ·  %s" % (num, title), CREAM, 6, 44), IT(sub, 30)], pop(t, .15), pad=16)
        for i, (wd, nm, role) in enumerate(items):
            k = pop(T, Wd(lid, wd) - .25)
            if k > 0: place(img, note(nm, [role], w, head_size=34, size=size, head_color="#2a3a5a"), xs[i], y + (26 if i % 2 else 0) + 18 * (1 - k), (-3, 2, -2, 3, -2)[i % 5], alpha=k)
        plate(img, 960, 890, [IT("roles as each organisation publishes them; in the order spoken, not a ranking", 28)], pop(t, 1.0), pad=10)
    s.__name__ = "s_names%d" % num; return s


s_makers = names("w2", 1, "MODEL MAKERS", "they build the models, and publish reports on misuse of them",
                 (("openai", "OpenAI", "threat reports since 2024"), ("anthropic", "Anthropic", "threat intelligence reports"), ("google", "Google", "Threat Intelligence Group reports"),
                  ("microsoft", "Microsoft", "Digital Defense Report"), ("meta", "Meta", "adversarial threat reports")))
s_clouds = names("w3", 2, "PLATFORMS AND CLOUDS", "with security arms of their own", (("microsoft", "Microsoft", "Threat Intelligence; Security Copilot"), ("google", "Google", "Mandiant; Wiz, since March 2026"),
                 ("amazon", "Amazon", "AWS threat intelligence"), ("cisco", "Cisco", "Talos; AI Defense")), w=380)


@static
def vendors_base(): return corkboard().copy()


VEND = (("crowdstrike", "CrowdStrike", "agreed to buy Pangea, September 2025"), ("palo", "Palo Alto Networks", "bought Protect AI, July 2025"), ("sentinelone", "SentinelOne", "bought Prompt Security, August 2025"),
        ("check", "Check Point", "announced buying Lakera, September 2025"))
OTH = (("F5", "bought CalypsoAI, 2025"), ("Snyk", "bought Invariant Labs, 2025"), ("Zscaler", "bought SPLX, 2025"), ("Okta", "identity for AI agents, 2026"))
VX = (270, 730, 1190, 1650)


def s_vendors(img, t, T, D):
    img.paste(vendors_base()); plate(img, 960, 150, [SM("3  ·  ESTABLISHED SECURITY VENDORS", CREAM, 6, 44), IT("adding AI, often by buying young AI-security firms", 30)], pop(t, .15), pad=14)
    for i, (wd, nm, role) in enumerate(VEND):
        k = pop(T, Wd("w4", wd) - .25)
        if k > 0: place(img, note(nm, [role], 420, head_size=32, size=28, head_color="#2a3a5a"), VX[i], 420 + (20 if i % 2 else 0) + 18 * (1 - k), (-3, 2, -2, 3)[i], alpha=k)
    for i, (nm, role) in enumerate(OTH):
        k = pop(T, Wd("w4", "others") - .2 + i * .15)
        if k > 0: place(img, note(nm, [role], 400, head_size=30, size=26, head_color="#2a3a5a"), VX[i], 740 + (20 if i % 2 == 0 else 0) + 18 * (1 - k), (2, -3, 3, -2)[i], alpha=k)


NEW = (("testing", "TESTING AND RED TEAMING", ("Gray Swan AI", "Horizon3.ai", "Irregular", "Mindgard", "RunSybil", "XBOW")), ("guarding", "GUARDING MODELS AND AGENTS", ("HiddenLayer", "Noma Security")),
       ("detecting", "DETECTING DEEPFAKES", ("GetReal Security", "Pindrop", "Reality Defender", "Sensity AI")), (None, "AI FOR THE SECURITY DESK", ("7AI", "Dropzone AI", "Exaforce", "Prophet Security", "Torq")))


def s_new(img, t, T, D):
    img.paste(backdrop("#12161e", "#050608", glow_at=(960, 480)))
    plate(img, 960, 120, [SM("4  ·  NEWER COMPANIES SECURING AI ITSELF", CREAM, 6, 44)], pop(t, .15), pad=14)
    for i, (wd, head, nm) in enumerate(NEW):
        k = pop(T, (Wd("w5", wd) - .25) if wd else (E("w5") - 1.3))
        plate(img, VX[i], 260, [SM(head, AMB, 1, 20), ("", 10, "serif", CREAM)] + [SF(n, 38) for n in nm], k, anchor="mt", pad=18)
    plate(img, 960, 870, [IT("examples in alphabetical order, as of December 2026: not a ranking, and not a recommendation", 30, CREAM)], pop(t, .8), pad=12)


BOD = (("nist", "NIST", "AI Risk Management Framework; adversarial machine learning (AI 100-2)"), ("cisa", "CISA", "secure AI guidelines, 2023; agentic AI guidance, 2026"), ("enisa", "ENISA", "the EU’s yearly Threat Landscape"),
       ("mitre", "MITRE", "ATLAS: a catalogue of attacks on AI systems"), ("owasp", "OWASP", "Top 10 lists for LLM and for agentic applications"))


@static
def body_doc(i): n, a, b = BOD[i]; return paper(((a, 64, "old"), (b, 28, "serif-bold")), 340, 430, i + 2)


@static
def bodies_base(): return tabletop(wood="#3e3228").copy()


def s_bodies(img, t, T, D):
    img.paste(bodies_base()); plate(img, 960, 110, [SM("5  ·  PUBLIC BODIES THAT WRITE THE GUIDANCE", CREAM, 6, 42)], pop(t, .15), pad=14)
    for i, (wd, a, b) in enumerate(BOD):
        k = pop(T, Wd("w6", wd) - .25)
        if k > 0: place(img, body_doc(i), FX[i], 480 + (24 if i % 2 else 0) + 18 * (1 - k), (-4, 3, -2, 4, -3)[i], alpha=k)
    plate(img, 960, 860, [IT("also: Britain’s NCSC and AI Security Institute; C2PA, the standard for content credentials", 30, CREAM)], pop(T, Wd("w6", "owasp") + .4), pad=12)


# ------------------------------------------------------------------ VII. How Big Is It?
def s_count(img, t, T, D):
    img.paste(backdrop("#14161c", "#050506", glow_at=(960, 400), glow_c="#4a4a1a")); big(img, 960, 380, "?", 420, AMB, pop(t, .15))
    plate(img, 960, 720, [SM("NOBODY HAS A FULL COUNT", CREAM, 8, 50)], pop(T, Wd("n1", "nobody") - .2), pad=16)
    plate(img, 960, 850, [IT("so each number comes with who measured it, how, and when", 34, CREAM)], pop(T, Wd("n1", "full")), bg=None)


def s_fbi(img, t, T, D):
    img.paste(backdrop("#12181e", "#050607", glow_at=(960, 420))); slam(img, "$20.9 BILLION", T - (Wd("n2", "almost") - .1), size=180, y=390)
    plate(img, 960, 130, [SM("FBI INTERNET CRIME COMPLAINT CENTER  ·  2025 REPORT", CREAM, 4, 34)], pop(t, .15), pad=14)
    plate(img, 960, 650, [SM("LOSSES REPORTED IN 1,008,597 COMPLAINTS", AMB, 4, 34), IT("a count of what victims reported, so an undercount", 30, CREAM)], pop(T, Wd("n2", "reported") - .2), pad=14)


def s_fbi_ai(img, t, T, D):
    img.paste(backdrop("#12181e", "#050607", glow_at=(520, 420))); k = pop(T, Wd("n2", "eight") - .3)
    big(img, 540, 330, "$893 MILLION", 120, VR, k)
    plate(img, 540, 480, [SM("22,364 COMPLAINTS MENTION AI", CREAM, 4, 32)], pop(T, Wd("n2", "complaints") - .2), pad=12)
    plate(img, 540, 660, [IT("the first year the FBI report counts them;", 30, CREAM), IT("“many victims do not realize the extent AI may be involved”", 30, CREAM)], pop(T, Wd("n2", "eight") + .4), pad=14)
    bars(img, 1120, 760, 640, 440, [20.9, 0.89], ["ALL LOSSES", "MENTIONING AI"], ease((t - .2) / 1.2), [AMB, VR], fmt="${}bn")
    src(img, "FBI IC3 Annual Report 2025, published April 2026", pop(t, .6), 890)


def s_ibm(img, t, T, D):
    img.paste(backdrop("#12141e", "#050508", glow_at=(960, 420), glow_c="#2a2a6a")); t0 = Wd("n3", "one") - .3
    for i in range(4):
        k = pop(T, t0 + i * .12); hot = i == 0 and T > Wd("n3", "aienabled") - .3
        if k > 0: put(img, pkt("", 230, "#e8a090" if hot else "#cfd6dc", mark="torn"), 480 + i * 320, 430 - 12 * (1 - k), alpha=k)
    plate(img, 960, 130, [SM("IBM COST OF A DATA BREACH REPORT 2026", CREAM, 4, 36), IT("research by the Ponemon Institute: 602 organisations, breaches from March 2025 to February 2026", 28)], pop(t, .15), pad=14)
    plate(img, 960, 670, [SM("1 MALICIOUS BREACH IN 4: “AI-ENABLED”", AMB, 4, 42)], pop(T, Wd("n3", "four") - .2), pad=16)
    stamp(img, 960, 830, "SPONSORED SURVEY", T, Wd("n3", "sponsored") - .1, 56, RED, -4)


def s_deloitte(img, t, T, D):
    img.paste(backdrop("#14161c", "#050506", glow_at=(600, 480), glow_c="#4a3a1a"))
    bars(img, 280, 760, 640, 470, [12.3, 40], ["2023", "2027"], ease((T - Wd("n5", "could") + .6) / 1.6), [AMB, (96, 124, 138)], fmt="${}bn")
    plate(img, 1370, 330, [SM("DELOITTE CENTER FOR FINANCIAL SERVICES", CREAM, 3, 30), SM("MAY 2024", CREAM, 3, 30), SF("fraud losses enabled by generative AI,", 34), SF("United States", 34), IT("“could” reach $40 billion by 2027, from $12.3 billion in 2023", 28)], pop(t, .2), pad=18)
    stamp(img, 1370, 640, "A PROJECTION", T, Wd("n5", "projection") - .15, 80, RED, -6)
    plate(img, 1370, 800, [SM("NOT A COUNT", AMB, 8, 40)], pop(T, Wd("n5", "not") - .2), pad=14)


def s_mandiant(img, t, T, D):
    img.paste(backdrop("#101a16", "#040605", glow_at=(380, 480), glow_c="#1d5a3a"))
    with Pen((200, 260, 580, 720)).on(img) as p: shield(p, 390, 490, 2.2)
    plate(img, 1180, 440, [SF("“We do not consider 2025 to be the year", 46), SF("where breaches were the direct result of AI.”", 46)], pop(T, Wd("n6", "2025") - .3), pad=24)
    plate(img, 1180, 640, [SM("MANDIANT  ·  M-TRENDS 2026  ·  MARCH 2026", AMB, 4, 30), IT("from its own investigations during 2025", 28)], pop(T, Wd("n6", "mandiant") - .2), pad=14)


# ------------------------------------------------------------------ VIII. What Nobody Has Solved
PROBS = ("Prompt injection", "Deepfake detection", "Agents", "Measurement", "Supply chains", "Speed", "People")


def s_open(img, t, T, D):
    img.paste(corkboard())
    for i, g in enumerate(PROBS):
        k = pop(t, .4 + i * .2); x = 300 + (i % 4) * 440 + (220 if i > 3 else 0); y = 450 + (i // 4) * 280
        if k > 0: place(img, note(str(i + 1), [g], 380, head_size=56, size=34), x, y + 20 * (1 - k), (-3, 2, -2, 3, 2, -3, 3)[i], alpha=k)
    plate(img, 960, 170, [SM("THE OPEN PROBLEMS", CREAM, 8, 50), SM("AS OF DECEMBER 2026", AMB, 6, 30)], pop(t, .1), pad=16)


@static
def open_base(n, title):
    im = backdrop("#17130e", "#050404", glow_at=(360, 470), glow_c="#5a3a1a").copy(); big(im, 360, 300, str(n), 380, AMB); p = Pen((0, 0, W, H))
    for i in range(7): p.ell((228 + i * 40, 876, 252 + i * 40, 900), AMB if i == n - 1 else (60, 54, 46), 2.5)
    pen_to(im, p); text(im, 1190, 180, title.upper(), 76 if len(title) < 16 else 64, "sans-bold", CREAM, track=4)
    return im


def _ic_inject(img, T):
    with Pen((200, 540, 520, 820)).on(img) as p: chip(p, 360, 680, 1.25, "#a03a3a")


def _ic_fake(img, T):
    with Pen((200, 570, 520, 800)).on(img) as p: head_tile(p, (230, 580, 490, 790), ring=rgb(VR))
    wave(img, 360, 820, 240, 50, T, CYAN, 16, 1)


def _ic_agent(img, T):
    with Pen((160, 480, 560, 820)).on(img) as p: agent(p, 360, 720, 1.1, "#7a5ab0", T)


def _ic_measure(img, T):
    with Pen((200, 560, 540, 840)).on(img) as p:
        p.line([(220, 820), (500, 820)], GREY, 4); p.line([(220, 580), (500, 580)], VR, 5)
        for i in range(5): h = (60, 110, 170, 240, 240)[i]; p.rect((232 + i * 54, 820 - h, 272 + i * 54, 820), AMB if i < 3 else VR, 3)
    text(img, 520, 566, "TOP OF THE TEST", 20, "sans-bold", VR, "rm", 2)


def _ic_chain(img, T):
    for i in range(3): put(img, pkt("", 110, "#e8a090" if i == 1 else "#cfd6dc"), 220 + i * 140, 700)
    with Pen((250, 680, 480, 720)).on(img) as p:
        for i in range(2): p.line([(282 + i * 140, 700), (298 + i * 140, 700)], GREY, 6)


def _ic_speed(img, T):
    with Pen((200, 560, 540, 840)).on(img) as p:
        p.ell((240, 580, 480, 820), "#22303c", 6); p.line([(360, 700), (360, 610)], CREAM, 8); a = -T * 2.2; p.line([(360, 700), (360 + math.cos(a) * 86, 700 + math.sin(a) * 86)], VR, 6); p.ell((350, 690, 370, 710), CREAM, 0)


def _ic_people(img, T):
    with Pen((180, 560, 560, 840)).on(img) as p: building(p, 270, 830, 90, 110, seed=3); building(p, 440, 830, 170, 260, seed=5)


def open_shot(n, lid, rows, source, icon, kw):
    def s(img, t, T, D):
        img.paste(open_base(n, PROBS[n - 1])); icon(img, T)
        plate(img, 1190, 470, rows, pop(T, Wd(lid, kw) - .3), pad=22)
        plate(img, 1190, 770, [IT(l, 34, CREAM) for l in source], pop(t, .5), pad=14)
    s.__name__ = "s_prob%d" % n; return s


s_p1 = open_shot(1, "o2", [SF("no general fix:", 44), SF("it “may never be totally mitigated”", 44)], ["UK National Cyber Security Centre, 8 December 2025"], _ic_inject, "no")
s_p2 = open_shot(2, "o3", [SF("“a constant cat-and-mouse game”", 46), IT("between those who detect and those who generate", 32, CREAM)], ["NIST AI 100-4, November 2024"], _ic_fake, "constant")
s_p3 = open_shot(3, "o4", [SF("“only use agentic AI for low-risk", 42), SF("and non-sensitive tasks”", 42)], ["joint guidance of six cyber agencies, 1 May 2026:", "CISA and NSA (US), Australia, Canada, New Zealand, UK"], _ic_agent, "six")
s_p4 = open_shot(4, "o5", [SF("the newest models are “at the limit of", 40), SF("what our narrow test suite can measure”", 40)], ["UK AI Security Institute, 13 May 2026"], _ic_measure, "tests")
s_p5 = open_shot(5, "o6", [("ABOUT 44%", 90, "old", VR), SF("of AI coding tasks introduced a vulnerability", 36)], ["Veracode, July 2026: one vendor’s own tests", "also open: poisoned models and data in public libraries"], _ic_chain, "fortyfour")
s_p6 = open_shot(6, "o7", [("−7 DAYS", 90, "old", VR), SF("mean time to exploit: before a patch exists", 36)], ["Mandiant, M-Trends 2026: an estimate from its own cases"], _ic_speed, "seven")
s_p7 = open_shot(7, "o8", [("TWICE AS LIKELY", 76, "old", VR), SF("small organisations, to report", 36), SF("insufficient cyber resilience", 36)], ["World Economic Forum, Global Cybersecurity Outlook 2026:", "a survey of 804 leaders, published January 2026"], _ic_people, "twice")


# ------------------------------------------------------------------ IX. What the Gaps Suggest
def s_opinion(img, t, T, D):
    img.paste(room(wall="#3d5a56", pattern="none", wainscot="#2a3e3c", floor="#3a3a44", rug=None, props=[("blackboard", 1300), ("lamp", 1700)], dark=.25, blur=7, dim=.66))
    bust(img, DEFENDER, 500, 1090, 800, T, face=1, expr="neutral", light=-1)
    plate(img, 1300, 300, [SM("WHAT KIND OF COMPANIES", CREAM, 5, 44), SM("DO WE NEED?", CREAM, 5, 44)], pop(t, .2), pad=18)
    stamp(img, 1300, 560, "OPINION", T, Wd("g1", "opinion") - .15, 130, "#f2b04a", -7)
    plate(img, 1300, 760, [IT("what the gaps suggest: not a forecast, and not advice", 34, CREAM)], pop(T, Wd("g1", "gaps") - .2), pad=14)


GAPS = (("g2", "proof", "WHO IS REAL", ["provenance for media", "verification for callers"], "for gap 2"), ("g3", "security", "AGENT SECURITY", ["narrow permissions", "monitoring, sandboxes"], "for gaps 1 and 3"),
        ("g4", "independent", "RED TEAMS AND TESTS", ["independent testing of AI systems"], "for gap 4"), ("g5", "automated", "AFFORDABLE DEFENCE", ["automated, for small organisations"], "for gaps 6 and 7"),
        ("g6", "securebydefault", "SECURE BY DEFAULT", ["development tools that start safe"], "for gap 5"), ("g6", "incident", "INCIDENT RESPONSE", ["built for AI systems"], "for when the rest fails"))


@static
def gaps_base(): return corkboard().copy()


def s_gaps(img, t, T, D):
    img.paste(gaps_base()); plate(img, 780, 130, [SM("WHAT THE GAPS SUGGEST", CREAM, 8, 46)], 1, pad=14)
    put(img, stamp_mark("OPINION", "#f3ead8", 54).rotate(-5, resample=Image.BICUBIC, expand=True), 1500, 130)
    for i, (lid, wd, head, lines, foot) in enumerate(GAPS):
        k = pop(T, Wd(lid, wd) - .25)
        if k > 0: place(img, note(head, lines, 520, head_size=30, size=32, foot=foot), 390 + (i % 3) * 570, 400 + (i // 3) * 320 + 18 * (1 - k), (-3, 2, -2, 3, -2, 2)[i], alpha=k)


# ------------------------------------------------------------------ the end
@static
def icon(kind):
    p = Pen((0, 0, 240, 240))
    if kind == 0: p.rect((40, 70, 200, 170), PAPERC, 4); p.line([(42, 72), (120, 130), (198, 72)], OUT, 3.5)
    elif kind == 1:
        p.rbox((30, 50, 210, 160), 24, "#2a6f8a", 4); p.poly([(70, 158), (62, 196), (106, 158)], "#2a6f8a", 0)
        for i in range(3): p.line([(56, 82 + i * 26), (56 + (128, 110, 70)[i], 82 + i * 26)], CREAM, 8)
    elif kind == 2:
        for i in range(9): h = (20, 50, 84, 40, 96, 60, 84, 36, 16)[i]; p.line([(40 + i * 20, 120 - h * .8), (40 + i * 20, 120 + h * .8)], CYAN, 10)
    elif kind == 3: bug(p, 120, 124, 1.6)
    else: agent(p, 120, 150, .72, "#7a5ab0")
    return p.image()


IX = (300, 630, 960, 1290, 1620)


@static
def end_base():
    im = exterior(sky="night", hills=2, trees="none", stars=110, clouds=1, moon=None, seed=7, blur=3, dim=.6).copy(); p = Pen((0, 0, W, H)); p.line([(180, 590), (1740, 590)], OUT, 10); p.line([(180, 590), (1740, 590)], VR, 4)
    paste(im, p.image()); return im


def s_end(img, t, T, D):
    img.paste(end_base()); ws = ("junk", "write", "speak", "hack", "act"); ts = [Wd("e1", w) - .2 for w in ws]
    for i, (x, lab) in enumerate(zip(IX, ("JUNK MAIL", "IT WRITES", "IT SPEAKS", "IT HACKS", "IT ACTS"))):
        k = pop(T, ts[i])
        if k > 0: put(img, icon(i), x, 440 - 12 * (1 - k), alpha=k); plate(img, x, 660, [SM(lab, CREAM, 3, 26)], k, pad=10)
    f = ease((T - ts[0]) / (ts[4] - ts[0] + .4)); shifter(img, lerp(IX[0], IX[4], f), 190, .62 + .2 * f, T, "child" if f < .2 else "young" if f < .62 else "adult")
    text(img, 960, 820, "The Shifter began as junk mail.", 60, "serif-italic", CREAM, alpha=pop(t, .3, .6))


def s_sides(img, t, T, D):
    img.paste(stage(color="#d8e6ff", floor_y=880, spread=700))
    with Pen((380, 230, 740, 700)).on(img) as p: shield(p, 560, 460, 2.2)
    shifter(img, 1360, 450, 1.8, T, "adult", "flat")
    plate(img, 560, 760, [SM("THE DEFENCE", GREEN, 6, 30)], pop(t, .3), bg=None); plate(img, 1360, 760, [SM("THE SHIFTER", VR, 6, 30)], pop(t, .3), bg=None)
    text(img, 960, 400, "The same machines", 54, "serif-italic", CREAM, alpha=pop(t, .2, .6)); text(img, 960, 470, "work for both.", 54, "serif-italic", CREAM, alpha=pop(t, .2, .6))
    plate(img, 960, 880, [("Which side learns faster is an open question.", 58, "old", CYAN)], pop(T, Wd("e2", "which") - .2, .5), pad=20)


SRC = ("Sources: FBI IC3 (2025 report); DARPA; UK NCSC and AI Security Institute; NIST; CISA and partner agencies; ENISA; MITRE ATLAS; OWASP; Hong Kong police; "
       "reports by Microsoft, OpenAI, Google and Mandiant, Anthropic, IBM and Ponemon, Deloitte, Veracode, SlashNext and Aim Security; the World Economic Forum. "
       "Company figures are the companies’ own. The full list, with links and what is disputed, is in the film’s research notes.")


def s_sources(img, t, T, D):
    img.paste(backdrop("#0b1218", "#030304")); k = ease(t / .5); shifter(img, 960, 170, .75, T, "adult")
    text(img, 960, 330, "THE SHAPE-SHIFTER", 84, "old", CREAM, alpha=k)
    for i, l in enumerate(wrap(SRC, 30, "serif", 1560)): text(img, 960, 440 + i * 46, l, 30, "serif", CREAM, alpha=ease((t - .2) / .5))
    text(img, 960, 800, "Facts as researched on 11 December 2026. No real person is drawn; organisations appear as names, never logos.", 30, "serif-italic", GREY, alpha=ease((t - .4) / .5))
    text(img, 960, 860, "The last chapter is opinion. This film explains and defends; it is not a guide to attacks.", 30, "serif-italic", GREY, alpha=ease((t - .6) / .5))


# ------------------------------------------------------------------ the shot list
def C(i): return S(i) - 2.0                                                 # a chapter card ends as its first line begins


SHOTS = [
    shot(0, s_title, cam="still", grade="neutral", vig=.4),
    shot(S("c1") - .4, s_clerk, cam="in", grade="night", trans="black", tag="HONG KONG  ·  JANUARY 2024"),
    shot(Wd("c1", "joined") - .2, s_call, cam="in", grade="night"),
    shot(S("c2") - .1, s_transfers, cam="still", grade="neutral"),
    shot(S("c3") - .1, s_fake, cam="in", grade="tension"),
    shot(S("c4") - .2, s_grew, cam="in", grade="tension", trans="dissolve"),
    shot(C("a2"), card("I", "A Filter Is Born", "sun"), cam="still", grade="card", trans="black"),
    shot(S("a2"), s_defside, cam="in", grade="neutral", trans="black"),
    shot(Wd("a2", "paul") - .5, s_spam, cam="still", grade="warm", tag="AUGUST 2002"),
    shot(S("a4") - .1, s_cgc, cam="in", grade="cold", tag="LAS VEGAS"),
    shot(C("b1"), card("II", "It Learns to Write", "bird"), cam="still", grade="card", trans="black"),
    shot(S("b1"), s_chat, cam="still", grade="neutral", trans="black"),
    shot(S("b2") - .1, s_phish, cam="in", grade="warm"),
    shot(Wd("b2", "by") - .3, s_worm, cam="in", grade="warm"),
    shot(S("b4") - .1, s_five, cam="still", grade="warm"),
    shot(Wd("b4", "using") - .3, s_assist, cam="still", grade="neutral"),
    shot(C("f2"), card("III", "It Borrows a Voice and a Face", "wave"), cam="still", grade="card", trans="black"),
    shot(S("f2"), s_voice, cam="in", grade="night", trans="black"),
    shot(Wd("f2", "sent") - .3, s_euro, cam="still", grade="neutral"),
    shot(S("f4") - .1, s_arup, cam="left", grade="warm", tag="HONG KONG  ·  2024"),
    shot(C("h2"), card("IV", "It Learns to Hack", "bolt"), cam="still", grade="card", trans="black"),
    shot(S("h2"), s_readcode, cam="in", grade="cold", trans="black"),
    shot(Wd("h2", "in") - .3, s_sleep, cam="still", grade="cold"),
    shot(S("h3") - .1, s_aixcc, cam="still", grade="neutral"),
    shot(S("h5") - .1, s_serves, cam="in", grade="tension"),
    shot(Wd("h5", "in") - .3, s_spy, cam="right", grade="warm"),
    shot(Wd("h5", "outside") - .3, s_spy, cam=cam(1.03, 1.06, 0, 30, 0, 60), grade="warm"),
    shot(S("h7") - .1, s_mythos, cam="still", grade="neutral"),
    shot(S("h8") - .1, s_loop, cam="still", grade="neutral"),
    shot(C("i2"), card("V", "It Turns on Its Own Kind", "gear"), cam="still", grade="card", trans="black"),
    shot(S("i2"), s_target, cam="in", grade="tension", trans="black"),
    shot(Wd("i2", "prompt") - .3, s_inject, cam="still", grade="neutral"),
    shot(S("i3") - .1, s_poison, cam="still", grade="neutral"),
    shot(S("i4") - .1, s_theft, cam="still", grade="neutral"),
    shot(S("i5") - .1, s_perm, cam="in", grade="neutral"),
    shot(Wd("i5", "in") - .3, s_echo, cam="still", grade="neutral"),
    shot(C("w1"), card("VI", "Who Is in the Room", "tower"), cam="still", grade="card", trans="black"),
    shot(S("w1"), s_groups, cam="still", grade="warm", trans="black"),
    shot(S("w2") - .1, s_makers, cam="still", grade="warm"),
    shot(S("w3") - .1, s_clouds, cam=cam(1.02, 1.0), grade="warm"),
    shot(S("w4") - .1, s_vendors, cam="still", grade="warm"),
    shot(S("w5") - .1, s_new, cam="still", grade="neutral"),
    shot(S("w6") - .1, s_bodies, cam="still", grade="warm"),
    shot(C("n1"), card("VII", "How Big Is It?", "star"), cam="still", grade="card", trans="black"),
    shot(S("n1"), s_count, cam="in", grade="neutral", trans="black"),
    shot(S("n2") - .1, s_fbi, cam="still", grade="neutral"),
    shot(Wd("n2", "complaints") - .3, s_fbi_ai, cam="still", grade="neutral"),
    shot(S("n3") - .1, s_ibm, cam="still", grade="neutral"),
    shot(S("n5") - .1, s_deloitte, cam="still", grade="neutral"),
    shot(S("n6") - .1, s_mandiant, cam="in", grade="neutral"),
    shot(C("o1"), card("VIII", "What Nobody Has Solved", "flame"), cam="still", grade="card", trans="black"),
    shot(S("o1"), s_open, cam="in", grade="warm", trans="black"),
    shot(S("o2") - .1, s_p1, cam="still", grade="neutral"),
    shot(S("o3") - .1, s_p2, cam="still", grade="neutral"),
    shot(S("o4") - .1, s_p3, cam="still", grade="neutral"),
    shot(S("o5") - .1, s_p4, cam="still", grade="neutral"),
    shot(S("o6") - .1, s_p5, cam="still", grade="neutral"),
    shot(S("o7") - .1, s_p6, cam="still", grade="neutral"),
    shot(S("o8") - .1, s_p7, cam="still", grade="neutral"),
    shot(C("g1"), card("IX", "What the Gaps Suggest", "sun"), cam="still", grade="card", trans="black"),
    shot(S("g1"), s_opinion, cam="in", grade="warm", trans="black"),
    shot(S("g2") - .1, s_gaps, cam=cam(1.0, 1.015), grade="warm"),
    shot(S("g4") - .1, s_gaps, cam=cam(1.015, 1.03), grade="warm"),
    shot(S("g6") - .1, s_gaps, cam=cam(1.03, 1.045), grade="warm"),
    shot(S("e1") - .3, s_end, cam="in", grade="night", trans="dissolve"),
    shot(S("e2") - .1, s_sides, cam="in", grade="tension"),
    shot(E("e2") + 1.0, s_sources, cam="still", grade="card", trans="black"),
]

if __name__ == "__main__":
    frame = run_shots(SHOTS, cast=sheet, argv="frame")                     # the engine's frame, then the captions on top of it
    sfkit.run(lambda n: overlay(frame(n), n / FPS), dur=DUR, fps=FPS, size=(W, H), cast=sheet)
