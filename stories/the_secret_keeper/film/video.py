"""The Secret Keeper: the life story of encryption. One draw function per shot; every start comes from the narration (S, E, Wd in
kit.py look a line up by its id in script.json). Every date, number and name on screen is from research.md: change the two together.
Nobody speaks but the narrator. The letters in the cipher pictures are computed (kit.py), not typed in."""
import hashlib, hmac
import da2
from da2 import *
import sfkit
from sfkit import DUR
from cast import *
from kit import *

RIM = "#f2b04a"
MONO = "mono"


def card(numeral, title, emblem):
    def s_card(img, t, T, D): chapter_card(img, t, D, numeral, title, emblem, fade=.35)
    return s_card


def paste(img, sp, x=0, y=0): img.paste(sp, (x, y), sp)
def pen_to(im, p): sp = p.image(); im.paste(sp, (p.ox, p.oy), sp)


# ------------------------------------------------------------------ the cold open and the title
@static
def pocket_base():
    im = street(skyline=True, blur=8, dim=.55).copy(); glow(im, 960, 540, 620, "#3d6a9c", .55); p = Pen((700, 60, 1220, 1000))
    phone(p, 960, 530, 4.6, "#14242e"); pen_to(im, p); return im


def s_pocket(img, t, T, D):
    img.paste(pocket_base()); glow(img, 960, 500, 300, "#58c4d6", .25 + .08 * math.sin(T * 2)); keeper(img, 960, 520, 1.5, T, "adult")
    k = pop(T, Wd("c1", "secrets") - .3)
    for i, (x, y, w) in enumerate(((880, 300, 150), (1020, 720, 170), (900, 780, 120))):
        with Pen((x - 100, y - 24, x + 100, y + 24)).on(img) as p: p.rbox((x - w / 2, y - 16, x + w / 2, y + 16), 14, mix("#14242e", CYAN, .25 + .5 * k), 0)


@static
def guards_base():
    im = backdrop(glow_at=(960, 640)).copy(); p = Pen((1140, 170, 1700, 520))
    p.rbox((1180, 200, 1660, 490), 24, "#2f6f7a", 5); p.rect((1180, 250, 1660, 300), (16, 20, 26), 0); p.rbox((1180, 200, 1660, 490), 24, None, 5)
    p.rbox((1230, 330, 1320, 400), 10, "#d2a23a", 4)
    for i in range(4):
        for j in range(4): p.ell((1232 + i * 104 + j * 20, 432, 1244 + i * 104 + j * 20, 444), "#d8e6e8", 0)
    pen_to(im, p); return im


@static
def bubble(s, color="#2a6f8a", ink=CREAM, size=44, style="sans-bold"):
    w = int(text_w(s, size, style) + 70); p = Pen((0, 0, w + 8, 110)); p.rbox((4, 4, w + 4, 86), 30, color, 4); p.poly([(40, 84), (34, 106), (72, 84)], color, 0)
    p.text(w / 2 + 4, 45, s, size, style, ink); return p.image()


def s_guards(img, t, T, D):
    img.paste(guards_base()); ks = ease((T - Wd("c2", "scrambles") + .1) / .7); msg = "see you at 8"; sec = caesar("SEE YOU AT").lower() + " 8"
    n = int(len(msg) * ks); put(img, bubble(sec[:n] + msg[n:], mix("#2a6f8a", "#5a4a8a", ks), size=54, style=MONO), 500, 340)
    plate(img, 500, 480, [SM("YOUR MESSAGES, SCRAMBLED", AMB, 3, 26)], pop(T, Wd("c2", "messages")), pad=12)
    kg = pop(T, Wd("c2", "guards") - .2)
    if kg > 0:
        with Pen((1560, 380, 1760, 600)).on(img) as p: padlock(p, 1660, 510 - 8 * (1 - kg), .9, BRASS)
    plate(img, 1420, 570, [SM("YOUR MONEY, GUARDED", AMB, 3, 26)], pop(T, Wd("c2", "money")), pad=12)
    slam(img, "2,000+", T - (Wd("c2", "two") - .15), size=200, y=760, color=CREAM)
    plate(img, 960, 905, [SM("YEARS OLD", AMB, 12, 40)], pop(T, Wd("c2", "years")), bg=None)


def s_name(img, t, T, D):
    img.paste(stage(floor_y=880)); keeper(img, 960, 760, 1.5, T, "adult")
    k = pop(T, Wd("c3", "encryption") - .25); big(img, 960, 300, "ENCRYPTION", 190, CYAN, k)
    plate(img, 960, 470, [IT("turning a message into a secret that only the right key opens", 40, CREAM)], pop(T, Wd("c3", "encryption") + .5), bg=None)


def s_title(img, t, T, D):
    img.paste(backdrop("#0d1a22", "#040506", glow_at=(960, 470))); k = ease(t / .35); keeper(img, 960, 250, 1.0, T, "adult")
    big(img, 960, 470, "THE SECRET KEEPER", 128, CREAM, k)
    plate(img, 960, 620, [SM("THE LIFE STORY OF ENCRYPTION", CYAN, 9, 44)], pop(t, .3), bg=None)
    plate(img, 960, 740, [IT("From Caesar’s letters to the lock in your pocket", 66, AMB)], pop(t, .6), bg=None)


# ------------------------------------------------------------------ I. A Secret Is Born
SX0, SW, SN = 420, 108, 10                                     # the scytale: where the wraps start, their width, how many


@static
def scytale_base(staff=True):
    im = tabletop(kind="cloth", wood="#5a4a3a").copy()
    if staff:
        p = Pen((240, 420, 1680, 640)); p.rbox((270, 462, 1650, 598), 40, "#8a6a42", 5)
        p.inside([(270, 462), (1650, 462), (1650, 598), (270, 598)], [([(270, 556), (1650, 556), (1650, 598), (270, 598)], shade("#8a6a42", .74))]); p.rbox((270, 462, 1650, 598), 40, None, 5)
        pen_to(im, p)
    return im


def s_scytale(img, t, T, D):
    img.paste(scytale_base()); kw = ease((T - (Wd("a1", "strip") - .2)) / max(.6, Wd("a1", "staff") - Wd("a1", "strip"))); n = kw * SN; kl = (T - Wd("a1", "staff")) / .8; msg = DEMO.replace(" ", "")
    if n > 0:
        with Pen((360, 420, 1640, 640)).on(img) as p:
            for i in range(int(math.ceil(n))):
                f = clamp(n - i); x = SX0 + i * SW; sk = 46
                p.poly([(x + sk, 452), (x + sk + SW * f, 452), (x + SW * f, 608), (x, 608)], LEATHER if i % 2 else shade(LEATHER, .9), 3.5)
                if kl * SN > i: p.text(x + sk / 2 + SW / 2, 530, msg[i], 66, "old", (40, 26, 16))
    plate(img, 960, 250, [SM("THE SCYTALE", AMB, 10, 46), IT("as Plutarch described it, about AD 100", 34, CREAM)], pop(T, Wd("a1", "scytale") - .3))
    plate(img, 960, 780, [SF("a strip of leather, wound around a staff", 40)], pop(T, Wd("a1", "wound")), pad=16)


@static
def doubt_base():
    im = scytale_base().copy(); p = Pen((150, 690, 1770, 800)); msg = DEMO.replace(" ", "")
    p.rect((170, 706, 1750, 784), LEATHER, 4)
    for i in range(SN): p.text(250 + i * 158, 745, msg[i], 50, "old", (40, 26, 16)); p.text(250 + i * 158 + 79, 745, "·", 50, "old", shade(LEATHER, .6))
    pen_to(im, p); return im


def s_doubt(img, t, T, D):
    img.paste(doubt_base()); big(img, 960, 250, "?", 300, AMB, pop(t, .2))
    plate(img, 960, 880, [SF("A cipher, or only a message stick?", 40), IT("Plutarch wrote centuries later, and no scytale survives", 30)], pop(T, Wd("a2", "secret") - .2), pad=14)
    stamp(img, 1420, 300, "DISPUTED", T, Wd("a2", "historians"), 84, RED, -9)


def s_caesar(img, t, T, D):
    img.paste(room(wall="#9a5a3c", pattern="none", wainscot="#6a3a2a", floor="#7a6a58", rug=None, props=[("oil_lamp", 1500), ("chest", 1720), ("table", 1180)], dark=.15, blur=7, dim=.74))
    caesar_bust(img, 480, 1090, 780, T, face=1, light=-1)
    plate(img, 1340, 250, [SM("JULIUS CAESAR", CREAM, 6, 44), IT("as reported by Suetonius, Life of Julius Caesar, 56", 30)], pop(T, Wd("a3", "suetonius") - .2), pad=16)
    ks = pop(T, Wd("a3", "shifted") - .2); f = ease((T - Wd("a3", "three") + .2) / .9)
    if ks > 0:
        put(img, cells((("ABCDEFG", PAPERC, INKC),), 96, 100), 1340, 420, alpha=ks); put(img, cells((("ABCDEFG", "#f2b04a", INKC),), 96, 100), 1340 - 3 * 106 * f, 560, alpha=ks)
        text(img, 928, 420, "PLAIN", 26, "sans-bold", GREY, "rm", 3, alpha=ks); text(img, 928 - 318 * f, 560, "SECRET", 26, "sans-bold", AMB, "rm", 3, alpha=ks)
    plate(img, 1340, 740, [("SHIFT EACH LETTER BY 3", 46, "sans-bold", AMB, 3)], pop(T, Wd("a3", "three")), pad=16)


WC, WR = (520, 500), 340


@static
def wheel_base():
    im = backdrop("#1c1610", "#070605", glow_at=(520, 500), glow_c="#5a3a1a").copy(); sp = ring_sp(WR, WR - 84); im.paste(sp, (WC[0] - sp.width // 2, WC[1] - sp.height // 2), sp)
    return im


def s_wheel(img, t, T, D):
    img.paste(wheel_base()); f = ease((t - .15) / 1.3); inner = turned(ring_sp(WR - 88, WR - 172, "#f2b04a", INKC, 34), f * 3 * 360 / 26)      # D comes round under A
    put(img, inner, *WC)
    with Pen((WC[0] - 70, WC[1] - 70, WC[0] + 70, WC[1] + 70)).on(img) as p: p.ell((WC[0] - 56, WC[1] - 56, WC[0] + 56, WC[1] + 56), "#3a2a1a", 5); p.text(WC[0], WC[1], "+3", 50, "sans-bold", AMB)
    for i, (w, a, b) in enumerate((("a", "A", "D"), ("b", "B", "E"))):
        k = pop(T, Wd("a4", w) - .15)
        if k <= 0: continue
        ang = math.radians(-90 + i * 360 / 26)
        with Pen((WC[0] - 60, WC[1] - WR - 10, WC[0] + 200, WC[1] - WR + 200)).on(img) as p:
            for r0, r1 in ((WR - 84, WR), (WR - 172, WR - 88)):
                pts = [(WC[0] + math.cos(ang + d) * r, WC[1] + math.sin(ang + d) * r) for r, ds in ((r0 + 4, (-.115, .115)), (r1 - 4, (.115, -.115))) for d in ds]
                p.poly(pts, None, 7, "#e2574c")
        y = 250 + i * 170
        big(img, 1180, y, a, 130, CREAM, k, "sans-bold"); arrow(img, (1270, y), (1430, y), AMB, k, 9, 28); big(img, 1540, y, b, 130, AMB, k, "sans-bold")
    kn = pop(T, Wd("a4", "nonsense") - .3)
    plate(img, 1360, 640, [(DEMO, 62, MONO, CREAM, 4)], kn, pad=18); arrow(img, (1360, 700), (1360, 760), AMB, kn, 7, 20)
    plate(img, 1360, 830, [(caesar(DEMO), 62, MONO, AMB, 4)], pop(T, Wd("a4", "nonsense")), pad=18, border=rgb(AMB))


# ------------------------------------------------------------------ II. The Code-Breakers
def s_kindi(img, t, T, D):
    img.paste(room(wall="#7a5638", pattern="diamond", floor="#5a3d28", rug="#7a2c2c", props=[("bookshelf", 1180), ("oil_lamp", 1500), ("chest", 1700)], dark=.2, blur=7, dim=.74))
    bust(img, ALKINDI, 470, 1090, h=780, T=T, face=1, light=-1)
    plate(img, 1340, 230, [SM("AL-KINDI", CREAM, 8, 50), SM("BAGHDAD  ·  9TH CENTURY", AMB, 5, 28)], pop(T, Wd("b1", "alkindi") - .25), pad=16)
    plate(img, 1340, 520, [SF("“A Manuscript on Deciphering", 38), SF("Cryptographic Messages”", 38)], pop(T, Wd("b1", "wrote")), pad=18)
    plate(img, 1340, 760, [SM("THE EARLIEST KNOWN ACCOUNT OF", GREY, 3, 26), ("FREQUENCY ANALYSIS", 50, "sans-bold", AMB, 3)], pop(T, Wd("b1", "earliest")), pad=16)


ABC = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
CH1, CH2 = (130, 200, 1290, 450), (130, 610, 1290, 860)
FS = 44.6


@static
def freq_base():
    im = backdrop(glow_at=(960, 520)).copy(); p = Pen((0, 0, W, H))
    for b in (CH1, CH2): p.line([(b[0], b[3]), (b[2], b[3])], (130, 150, 160), 4)
    p.text(CH1[0], CH1[1] - 60, "ORDINARY ENGLISH", 30, "sans-bold", CREAM, "lm", 5); p.text(CH2[0], CH2[1] - 60, "THE SECRET MESSAGE  (CAESAR’S SHIFT OF 3)", 30, "sans-bold", AMB, "lm", 5)
    for b, sh in ((CH1, 0), (CH2, 3)):
        for i, c in enumerate(ABC): p.text(b[0] + 20 + i * FS, b[3] + 30, c, 26, "sans-bold", (200, 196, 184))
    paste(im, p.image()); return im


def s_freq(img, t, T, D):
    img.paste(freq_base()); g1 = ease((T - Wd("b2", "count")) / 1.0); g2 = ease((T - (Wd("b2", "symbol") - .9)) / 1.0); he = pop(T, Wd("b2", "e") - .2); hh = pop(T, Wd("b2", "symbol") - .1)
    with Pen((120, 150, 1300, 866)).on(img) as p:
        for b, g, sh, hi, col, hk in ((CH1, g1, 0, 4, CREAM, he), (CH2, g2, 3, 7, AMB, hh)):
            for i, c in enumerate(ABC):
                v = FREQ[ABC[(i - sh) % 26]] / 12.702 * (b[3] - b[1]) * g
                if v > 1: x = b[0] + 6 + i * FS; p.rect((x, b[3] - v, x + 31, b[3]), mix(shade(col, .55), "#e2574c", hk) if i == hi else shade(col, .55), 2.5)
    plate(img, 600, 230, [("E  ·  about 12.7% of all letters", 32, "sans-bold", CREAM)], he, pad=12, border=rgb("#e2574c"))
    plate(img, 700, 640, [("H is the commonest symbol", 32, "sans-bold", CREAM)], hh, pad=12, border=rgb("#e2574c"))
    kp = pop(T, Wd("b2", "probably") - .2); plate(img, 1610, 560, [("H  =  E", 96, "sans-bold", AMB), IT("the disguise is broken", 34, CREAM)], kp, pad=20)
    plate(img, 1610, 260, [SM("FREQUENCY", CYAN, 6, 36), SM("ANALYSIS", CYAN, 6, 36), IT("count the letters", 30, CREAM)], pop(t, .3), pad=12)


VP = DEMO.replace(" ", ""); VK = ("LOCK" * 3)[:len(VP)]; VC = keyword_cipher(VP, "LOCK")


def s_vig(img, t, T, D):
    img.paste(backdrop("#1a1622", "#060508", glow_at=(960, 520), glow_c="#3a2a5a")); t0 = Wd("v2", "changes") - .3; n = int(clamp((T - t0) / 3.2) * len(VP) + .001) if T > t0 else 0
    if T >= S("v3") - .3: n = len(VP)
    kb = pop(T, S("v2") + .2); sp = cells(((VK, "#58c4d6", INKC), (VC, "#f2b04a", INKC)), 104, 104, 12, lit=n); put(img, cells(((VP, PAPERC, INKC),), 104, 104, 12), 1040, 384, alpha=kb); put(img, sp, 1040, 558, alpha=kb)
    for j, (lab, c) in enumerate((("MESSAGE", CREAM), ("KEYWORD", CYAN), ("SECRET", AMB))): text(img, 430, 384 + j * 116, lab, 28, "sans-bold", c, "rm", 4, alpha=kb)
    if 0 < n <= len(VP) and T < S("v3") - .3:
        x = 1040 - sp.width / 2 + 12 + (n - 1) * 116 + 52; plate(img, x, 720, [("+%d" % (ord(VK[n - 1]) - 65), 34, "sans-bold", CYAN)], 1, pad=8)
    if T < S("v3") - .3:
        slam(img, "1553", T - (S("v2") + .3), size=150, y=150, x=420)
        plate(img, 1180, 170, [SM("GIOVAN BATTISTA BELLASO", CREAM, 4, 34), IT("a keyword picks a different alphabet for every letter", 30)], pop(T, Wd("v2", "bellaso") - .2), pad=14)
        plate(img, 960, 860, [SF("the keyword LOCK, repeated: each of its letters is a shift", 34)], pop(T, Wd("v2", "keyword") - .3), pad=14)
    else:
        k = pop(T, S("v3") + .1)
        plate(img, 960, 150, [SM("LATER NAMED", GREY, 5, 26), ("THE VIGENÈRE CIPHER", 60, "sans-bold", CREAM, 4), IT("Blaise de Vigenère described a related cipher in 1586", 28)], k, pad=16)
        plate(img, 960, 850, [("“le chiffre indéchiffrable”", 50, "serif-italic", AMB), SM("THE INDECIPHERABLE CIPHER", CREAM, 6, 28)], pop(T, Wd("v3", "indecipherable") - .3), pad=16)


def s_babbage(img, t, T, D):
    img.paste(room(wall="#4a5a52", pattern="stripes", wainscot="#2f3a34", floor="#3a2a20", rug=None, props=[("bookshelf", 1200), ("desk", 1560), ("lamp", 1780)], dark=.25, blur=8, dim=.68))
    bust(img, BABBAGE, 450, 1090, h=780, T=T, face=1, light=-1); t63 = Wd("v4", "1863") - .2; out = 1 - pop(T, t63 - .1, .25)
    plate(img, 1330, 250, [SM("CHARLES BABBAGE", CREAM, 5, 42), IT("broke it about 1854, and never published", 32)], pop(T, Wd("v4", "babbage") - .2) * out, pad=16)
    slam(img, "1863", T - t63, size=170, y=210, x=1330)
    plate(img, 1330, 380, [SM("FRIEDRICH KASISKI", CREAM, 5, 40), IT("publishes a general method", 32)], pop(T, Wd("v4", "kasiski") - .2), pad=16)
    k = pop(T, Wd("v4", "published") - .1)
    if k > 0:
        put(img, cells((("LOCK" * 3, "#58c4d6", INKC),), 62, 70, 6), 1330, 600, alpha=k)
        with Pen((900, 640, 1760, 700)).on(img) as p:
            for i in range(3): x0 = 1330 - 207 + i * 272 - 198 + 62; p.line([(x0 - 62 + 8, 650), (x0 - 62 + 8, 672), (x0 + 198 - 8, 672), (x0 + 198 - 8, 650)], AMB, 5)
    plate(img, 1330, 760, [SF("the keyword repeats,", 36), SF("and repetition leaves a pattern", 36)], pop(T, Wd("v4", "how") - .5), pad=16)


# ------------------------------------------------------------------ III. The Machine
KB = ("QWERTZUIO", "ASDFGHJK", "PYXCVBNML")
PRESS = enigma("AAAAAAAAAAAAAAAAAAAAAAAA")


@static
def enigma_sp(lit=None, win="AAA", down=False):
    p = Pen((0, 0, 760, 720)); wood = "#5a3a22"; metal = "#23262b"
    p.rbox((10, 10, 750, 710), 22, wood, 6); p.rbox((40, 40, 720, 680), 12, metal, 4)
    for i in range(3):
        x = 250 + i * 130; p.rbox((x - 44, 62, x + 44, 150), 8, "#3a3e45", 4); p.rbox((x - 26, 78, x + 26, 134), 6, "#e9dfc6", 3); p.text(x, 106, win[i], 44, "sans-bold", INKC)
        p.rbox((x + 50, 70, x + 66, 142), 5, "#8a8f98", 3)
    for j, row in enumerate(KB):
        for i, c in enumerate(row):
            x = 380 + (i - (len(row) - 1) / 2) * 70; y = 222 + j * 70; on = c == lit
            p.ell((x - 27, y - 27, x + 27, y + 27), "#ffd34a" if on else "#3d3a36", 3); p.text(x, y, c, 28, "sans-bold", INKC if on else (150, 144, 130))
            y2 = 470 + j * 72; d = 4 if (down and c == "A") else 0
            p.ell((x - 29, y2 - 29 + d, x + 29, y2 + 29 + d), "#111214", 3); p.ell((x - 23, y2 - 23 + d, x + 23, y2 + 23 + d), "#e9dfc6" if not (down and c == "A") else "#f2b04a", 2.5); p.text(x, y2 + d, c, 26, "sans-bold", INKC)
    return p.image()


def press_at(T, t0, every=.9):
    """Which key press the machine is on at T (-1 before the first), and how far into it."""
    if T < t0: return -1, 0.0
    return min(len(PRESS[0]) - 1, int((T - t0) / every)), ((T - t0) % every) / every


def s_enigma(img, t, T, D):
    img.paste(stage(floor_y=930, color="#cfe0ff")); n, f = press_at(T, Wd("m1", "machine") - .2)
    sp = enigma_sp(PRESS[0][n] if n >= 0 and f < .7 else None, PRESS[1][n] if n >= 0 else "AAA", n >= 0 and f < .5); put(img, sp, 960, 600)
    if n >= 0 and f < .7:
        j = [i for i, r in enumerate(KB) if PRESS[0][n] in r][0]; i = KB[j].index(PRESS[0][n]); glow(img, 960 - 380 + 380 + (i - (len(KB[j]) - 1) / 2) * 70, 600 - 360 + 222 + j * 70, 90, "#ffd34a", .5)
    slam(img, "ENIGMA", T - (Wd("m1", "enigma") - .2), size=120, y=150, x=420)
    plate(img, 330, 880, [SM("PATENT FILED 23 FEBRUARY 1918", CREAM, 3, 26), IT("Arthur Scherbius, Germany", 28)], pop(T, Wd("m1", "enigma") + .5), pad=14)


RX = (560, 960, 1360)


@static
def rotors_base():
    im = backdrop(glow_at=(960, 520)).copy(); p = Pen((0, 0, W, H)); p.line([(300, 520), (1620, 520)], OUT, 30); p.line([(300, 520), (1620, 520)], "#8a8f98", 18)
    for x, lab in zip(RX, ("SLOW ROTOR", "MIDDLE ROTOR", "FAST ROTOR")): p.text(x, 770, lab, 24, "sans-bold", (170, 190, 200), "mm", 4)
    paste(im, p.image()); return im


def s_rotors(img, t, T, D):
    img.paste(rotors_base()); every = (D - 1.2) / 6; n, f = press_at(T, S("m2") + .5, every); step = 360 / 26
    for i, x in enumerate(RX):
        a = 0.0
        if n >= 0:
            now = ord(PRESS[1][n][i]) - 65; was = ord(PRESS[1][n - 1][i]) - 65 if n > 0 else 0; a = -(was + (now - was) * ease(f / .35)) * step
        put(img, turned(ring_sp(190, 128, "#c9b06a", INKC, 24), a), x, 520)
        with Pen((x - 130, 390, x + 130, 650)).on(img) as p:
            p.ell((x - 126, 394, x + 126, 646), "#3a3020", 4)
            for j in range(9):
                a0 = rnd(i, j, max(n, 0)) * 6.28; a1 = rnd(i, j, max(n, 0), 2) * 6.28; p.line([(x + math.cos(a0) * 118, 520 + math.sin(a0) * 118), (x + math.cos(a1) * 118, 520 + math.sin(a1) * 118)], mix("#c9b06a", "#e2574c", .5 if j else 1), 3 if j else 6)
            p.ell((x - 24, 496, x + 24, 544), "#8a8f98", 4)
        with Pen((x - 30, 300, x + 30, 350)).on(img) as p: p.poly([(x - 22, 306), (x + 22, 306), (x, 342)], AMB, 4)
    text(img, 330, 150, "KEY PRESSED", 30, "sans-bold", CREAM, "rm", 4); text(img, 330, 905, "LAMP LIT", 30, "sans-bold", AMB, "rm", 4)
    for i in range(6):
        x = 480 + i * 200; on = i <= n; cur = i == n
        with Pen((x - 60, 95, x + 60, 205)).on(img) as p: p.ell((x - 46, 104, x + 46, 196), "#111214", 4); p.ell((x - 36, 114 + (5 if cur and f < .4 else 0), x + 36, 186 + (5 if cur and f < .4 else 0)), "#f2b04a" if cur else "#e9dfc6", 3); p.text(x, 150, "A", 44, "sans-bold", INKC)
        with Pen((x - 60, 850, x + 60, 960)).on(img) as p:
            p.ell((x - 46, 859, x + 46, 951), "#ffd34a" if on else "#2a2a2c", 4)
            if on: p.text(x, 905, PRESS[0][i], 48, "sans-bold", INKC)
        if cur: glow(img, x, 905, 110, "#ffd34a", .45)


def s_rejewski(img, t, T, D):
    img.paste(room(wall="#56604f", pattern="none", wainscot="#353c33", floor="#2a2420", rug=None, props=[("blackboard", 1330), ("desk", 1700)], dark=.2, blur=8, dim=.7))
    bust(img, REJEWSKI, 450, 1090, h=780, T=T, face=1, light=-1); slam(img, "1932", t - .35, size=200, y=180, x=1330)
    plate(img, 1330, 400, [SM("MARIAN REJEWSKI", CREAM, 5, 44), SM("POLISH CIPHER BUREAU  ·  WARSAW", AMB, 4, 26)], pop(T, Wd("m3", "marian") - .2), pad=16)
    plate(img, 1330, 640, [SF("worked out the wiring of the rotors", 36), IT("with the mathematics of permutations", 32), IT("He worked with Jerzy Różycki and Henryk Zygalski", 28)], pop(T, Wd("m3", "worked") - .1), pad=16)


def _xy(lon, lat): return ((lon + 10) / 38 * 1920, (58.6 - lat) / 16 * 1080)


LANDS = [[_xy(*q) for q in poly] for poly in (
    [(-5.7, 50.1), (-3, 50.6), (0.3, 50.8), (1.4, 51.2), (1.7, 52.7), (0.3, 53.0), (-0.2, 54.3), (-1.6, 55.6), (-2.1, 57.6), (-4, 57.7), (-5.2, 58.6), (-6.2, 57.3), (-5.3, 55.5), (-3.2, 54.9), (-3.1, 53.4), (-4.6, 53.2), (-4.2, 52.2), (-5.2, 51.8), (-3.3, 51.3)],
    [(-6.1, 52.2), (-6, 53.6), (-5.6, 54.6), (-7.3, 55.3), (-9.8, 54.2), (-9.9, 52.2), (-8.5, 51.6)],
    [(-4.7, 48.4), (-1.6, 48.7), (-1.3, 49.7), (0.2, 49.5), (1.6, 50.9), (3.5, 51.4), (4.8, 53.2), (7, 53.6), (8.6, 54), (8.3, 56.9), (10.5, 57.7), (10.2, 55.5), (11, 54.2), (14.2, 54), (18.5, 54.7), (21, 54.4), (24, 55.2), (29, 56.5), (29, 40),
     (-1.8, 40), (-1.8, 43.4), (-1.2, 46), (-2.5, 47.3)],
    [(5, 59.5), (7, 58.0), (8.5, 58.3), (10.5, 59.2), (11.5, 58.2), (12.6, 56.2), (14.3, 55.5), (16.5, 56.3), (17, 59.5)])]
WAW, PAR, BLE = _xy(21.0, 52.1), _xy(2.35, 48.85), _xy(-0.74, 52.0)


def s_map(img, t, T, D):
    img.paste(map_base(lands=LANDS, names=[("BRITAIN", _xy(-1.6, 53.6)[0], _xy(0, 53.6)[1], 28), ("FRANCE", *_xy(2.5, 46.6), 40), ("GERMANY", *_xy(10.5, 51.2), 40), ("POLAND", *_xy(16.8, 52.7), 30)],
                       seas=[("NORTH SEA", *_xy(3.6, 55.8), 30), ("BALTIC SEA", *_xy(17.8, 55.3), 26)], compass=(230, 880)))
    pin(img, *WAW, clamp((T - S("m4") - .2) / .4)); plate(img, WAW[0] + 10, WAW[1] + 70, [SM("PYRY, NEAR WARSAW", CREAM, 3, 26)], pop(T, S("m4") + .4), pad=12)
    t1 = Wd("m4", "shared") - .2; k = ease((T - t1) / 1.8)
    route(img, [WAW, (1150, 560), (850, 640), PAR], k); route(img, [WAW, (1250, 230), (800, 250), BLE], k, color="#2a4a7a")
    pin(img, *BLE, clamp((T - Wd("m4", "britain") + .2) / .4)); pin(img, *PAR, clamp((T - Wd("m4", "france") + .2) / .4))
    plate(img, BLE[0] - 20, BLE[1] + 70, [SM("BLETCHLEY PARK", CREAM, 3, 26)], pop(T, Wd("m4", "britain")), pad=12); plate(img, PAR[0], PAR[1] + 70, [SM("PARIS", CREAM, 3, 26)], pop(T, Wd("m4", "france")), pad=12)
    plate(img, 1400, 860, [("26 JULY 1939", 62, "old", CREAM), IT("Poland shows its allies how Enigma is read", 30)], pop(T, S("m4") + .2), pad=16)


@static
def bombe_base():
    im = room(wall="#5a5548", pattern="planks", floor="#3a3028", rug=None, props=[("cabinet", 300)], dark=.25, blur=8, dim=.66).copy(); p = Pen((920, 180, 1820, 900))
    p.rbox((950, 250, 1790, 850), 14, "#6a2f2a", 6); p.rect((953, 800, 1787, 847), shade("#6a2f2a", .7), 0); p.rbox((950, 250, 1790, 850), 14, None, 6)
    for j in range(3): p.rbox((980, 275 + j * 172, 1760, 425 + j * 172), 8, "#1c1a1c", 4)
    pen_to(im, p); return im


def s_bletchley(img, t, T, D):
    img.paste(bombe_base())
    with Pen((970, 230, 1770, 790)).on(img) as p:
        for j in range(3):
            for i in range(9):
                x = 1026 + i * 86; y = 350 + j * 172; a = T * (2.2, .5, .12)[j] * 6.28 + i * .7 + j
                p.ell((x - 36, y - 36, x + 36, y + 36), ("#c9a23a", "#b3262e", "#5f8a5a")[j], 3.5); p.ell((x - 9, y - 9, x + 9, y + 9), "#1c1a1c", 0); p.line([(x, y), (x + math.cos(a) * 30, y + math.sin(a) * 30)], OUT, 5)
    bust(img, TURING, 430, 1090, h=780, T=T, face=1, light=-1)
    plate(img, 430, 180, [SM("ALAN TURING", CREAM, 5, 40), IT("with Gordon Welchman", 30)], pop(T, Wd("m5", "alan") - .2), pad=14)
    plate(img, 1370, 178, [SM("THE BOMBE", AMB, 8, 36), IT("the first was delivered in March 1940", 28)], pop(T, Wd("m5", "machines") - .2), pad=14)
    plate(img, 1370, 905, [SF("hunting for Enigma’s settings of the day", 34)], pop(T, Wd("m5", "hunt") - .2), pad=14)


# ------------------------------------------------------------------ IV. The Mathematics of Secrets
def s_shannon(img, t, T, D):
    img.paste(room(wall="#6a5a48", pattern="stripes", floor="#4a3424", rug=None, props=[("blackboard", 560), ("desk", 200), ("lamp", 80)], dark=.15, blur=8, dim=.7))
    bust(img, SHANNON, 1450, 1090, h=780, T=T, face=-1, light=1); slam(img, "1949", t - .35, size=200, y=180, x=590)
    plate(img, 590, 400, [SM("CLAUDE SHANNON", CREAM, 5, 44), IT("“Communication Theory of Secrecy Systems”", 30)], pop(T, Wd("s2", "claude") - .2), pad=16)
    plate(img, 590, 610, [("PERFECT SECRECY", 60, "sans-bold", AMB, 4)], pop(T, Wd("s2", "perfect") - .2), pad=18)
    plate(img, 590, 790, [SM("THE ONE-TIME PAD", CYAN, 8, 40)], pop(T, Wd("s2", "onetime") - .2), pad=16)


PADK = "".join(ABC[int(rnd("pad", i) * 26) % 26] for i in range(len(VP))); PADC = "".join(chr((ord(a) + ord(b) - 130) % 26 + 65) for a, b in zip(VP, PADK))


@static
def pad_base():
    im = backdrop(glow_at=(700, 500)).copy(); p = Pen((0, 0, W, H)); sp = cells(((VP, PAPERC, INKC), (PADK, "#58c4d6", INKC), (PADC, "#f2b04a", INKC)), 80, 96, 10)
    for j, (lab, c) in enumerate((("MESSAGE", CREAM), ("KEY", CYAN), ("SECRET", AMB))): p.text(292, 320 + 58 + j * 106, lab, 26, "sans-bold", c, "rm", 4)
    paste(im, p.image()); im.paste(sp, (310, 320), sp); plate(im, 765, 190, [SM("THE ONE-TIME PAD", CYAN, 8, 36), IT("each key letter shifts one letter of the message", 30)], 1, pad=14); return im


def s_pad(img, t, T, D):
    img.paste(pad_base())
    for i, (w, lab) in enumerate((("random", "TRULY RANDOM"), ("long", "AS LONG AS THE MESSAGE"), ("never", "NEVER USED TWICE"))):
        k = pop(T, Wd("s3", w) - .2); y = 330 + i * 150; tick(img, 1300, y + 60, 28, k); text(img, 1350, y + 60, lab, 30, "sans-bold", CREAM, "lm", 1, alpha=k)
    kl = pop(T, Wd("s3", "long") - .2)
    if kl > 0:
        with Pen((300, 650, 1340, 720)).on(img) as p: a, b = 320, 320 + 890 * kl; p.line([(a, 684), (b, 684)], AMB, 5); p.line([(a, 664), (a, 704)], AMB, 5); p.line([(b, 664), (b, 704)], AMB, 5)
    plate(img, 765, 810, [SF("Used this way, the secret tells a code-breaker nothing", 36)], pop(T, Wd("s3", "twice") - .2), pad=14)


@static
def des_desk():
    im = tabletop().copy(); place(im, paper((("FIPS PUB 46", 80, "old"), ("DATA ENCRYPTION STANDARD", 40, "serif-bold"), ("Federal Information Processing Standards Publication", 26, "serif-italic"), ("1977", 34, "serif-bold")), 680, 860, 6), 540, 540, -4)
    return im


def s_des(img, t, T, D):
    img.paste(des_desk()); slam(img, "1977", t - .35, size=190, y=210, x=1400)
    big(img, 1400, 470, "DES", 220, CYAN, pop(T, Wd("d1", "des") - .2))
    plate(img, 1400, 650, [SM("DATA ENCRYPTION STANDARD", CREAM, 4, 32), IT("built on IBM’s Lucifer cipher", 32)], pop(T, Wd("d1", "data") - .2), pad=16)
    plate(img, 1400, 830, [SF("a published cipher that anyone could use", 34)], pop(T, Wd("d1", "everyone") - .2), pad=14)
    stamp(img, 560, 800, "PUBLIC STANDARD", T, Wd("d1", "published"), 54, RED, -8)


def s_56(img, t, T, D):
    img.paste(backdrop(glow_at=(960, 420))); t98 = Wd("d2", "1998") - .2; th = Wd("d2", "56", 1) - .2; found = clamp((T - t98) / max(.5, th - t98)) if T > t98 else 0
    with Pen((250, 130, 1670, 500)).on(img) as p:
        for i in range(56):
            x = 300 + (i % 14) * 96; y = 170 + (i // 14) * 82; fx = i < found * 56; v = int(rnd("k", i) * 2) if fx else int(rnd(i, int(T * 9 + i * .37)) * 2)
            p.rbox((x, y, x + 80, y + 66), 8, "#1f3a2a" if fx else "#14202a", 3, GREEN if fx else (70, 96, 110)); p.text(x + 40, y + 33, str(v), 40, MONO, rgb(GREEN) if fx else (150, 176, 188))
    plate(img, 960, 80, [SM("A KEY OF 56 BITS", CREAM, 6, 34)], pop(T, Wd("d2", "56") - .2), pad=12)
    plate(img, 960, 580, [("72,057,594,037,927,936 possible keys", 44, "sans-bold", CREAM), IT("2 multiplied by itself 56 times: about 72 quadrillion", 30)], pop(T, Wd("d2", "bits")), pad=14)
    plate(img, 520, 800, [SM("1998", AMB, 8, 44), IT("the Electronic Frontier Foundation’s “Deep Crack”", 28), IT("tried keys one after another", 28)], pop(T, t98), pad=14)
    slam(img, "56 HOURS", T - th, size=150, y=800, x=1340, color="#e2574c")


@static
def aes_base():
    im = backdrop(glow_at=(520, 520)).copy(); p = Pen((0, 0, W, H)); p.rbox((230, 230, 810, 810), 18, "#10161c", 5, (110, 130, 142)); paste(im, p.image()); return im


def s_aes(img, t, T, D):
    img.paste(aes_base()); r = int(T * 2.2)
    with Pen((240, 240, 800, 800)).on(img) as p:
        for i in range(16):
            x = 262 + (i % 4) * 134; y = 262 + (i // 4) * 134; f = ((T * 2.2) % 1); c = mix("#1c3b46", "#58c4d6", .25 + .5 * rnd(i, r))
            p.rbox((x, y, x + 118, y + 118), 10, c, 3); p.text(x + 59, y + 59, "%02X" % int(rnd("b", i, r) * 256), 44, MONO, CREAM)
    big(img, 1330, 260, "AES", 230, CYAN, pop(T, Wd("d3", "aes") - .25))
    plate(img, 1330, 440, [SM("ADVANCED ENCRYPTION STANDARD  ·  2001", CREAM, 3, 28)], pop(T, Wd("d3", "2001") - .2), pad=14)
    plate(img, 1330, 590, [SF("the Rijndael cipher, by the Belgian cryptographers", 30), SF("Joan Daemen and Vincent Rijmen", 34)], pop(T, Wd("d3", "2001") + .5), pad=14)
    plate(img, 1330, 740, [SM("KEYS OF 128, 192 OR 256 BITS", AMB, 3, 30)], pop(T, Wd("d3", "2001") + 1.1), pad=14)
    plate(img, 1330, 870, [("STILL THE STANDARD TODAY", 40, "sans-bold", GREEN, 3)], pop(T, Wd("d3", "still") - .2), pad=14, border=rgb(GREEN))
    text(img, 520, 850, "scrambling 16 bytes at a time", 30, "serif-italic", GREY)


# ------------------------------------------------------------------ V. The Great Trick
def s_strangers(img, t, T, D):
    img.paste(stage(floor_y=800, spread=700)); figure(img, 360, 800, 420, "stand", face=1, T=T, rim=RIM, rim_from=1); figure(img, 1560, 800, 420, "stand", face=-1, T=T + 1.1, rim=RIM, rim_from=-1)
    k = pop(T, Wd("k1", "key") - .3); put(img, key_sp(AMB, 1.3), 960, 430 + 8 * math.sin(T * 2), alpha=k); big(img, 960, 250, "?", 170, AMB, k)
    kc = pop(T, Wd("k1", "everyone") - .3, .6)
    if kc > 0: fade_in(img, kc, lambda im: crowd(im, 1085, n=13, h=250, seed=4, rim="#e2574c", T=T))
    plate(img, 960, 620, [SF("How can two strangers agree on a key", 40), SF("while everyone is listening?", 40)], pop(T, Wd("k1", "how") - .2), pad=16)


@static
def dh_desk():
    im = tabletop().copy()
    place(im, paper((("New Directions in Cryptography", 50, "old"), ("Whitfield Diffie and Martin E. Hellman", 32, "serif-bold"), ("IEEE Transactions on Information Theory", 27, "serif-italic"), ("November 1976", 27, "serif-italic")), 700, 860), 570, 540, -4)
    return im


def s_dh(img, t, T, D):
    img.paste(dh_desk()); slam(img, "1976", t - .35, size=200, y=250, x=1420)
    plate(img, 1420, 500, [SM("WHITFIELD DIFFIE", CREAM, 4, 34), SM("MARTIN HELLMAN", CREAM, 4, 34)], pop(T, Wd("k2", "whitfield") - .2), pad=16)
    plate(img, 1420, 730, [SM("A KEY EXCHANGE", AMB, 6, 36), SF("in the open, with everyone listening", 32)], pop(T, Wd("k2", "answer") - .3), pad=16)
    stamp(img, 590, 770, "PUBLISHED", T, Wd("k2", "published"), 60, RED, -9)


AX, BX, JY1, JY2 = 330, 1590, 470, 800


@static
def paint_base():
    im = backdrop(glow_at=(960, 520)).copy(); p = Pen((0, 0, W, H))
    for x in (640, 1280):
        for y in range(120, 940, 44): p.line([(x, y), (x, y + 22)], (80, 100, 112), 4)
    paste(im, p.image()); plate(im, AX, 120, [SM("ALICE", CREAM, 8, 36)], 1, pad=12); plate(im, BX, 120, [SM("BOB", CREAM, 8, 36)], 1, pad=12)
    plate(im, 960, 120, [SM("IN PUBLIC", "#e2574c", 8, 30)], 1, pad=12); put(im, eye_sp(.8), 960, 215); return im


def s_paint(img, t, T, D):
    img.paste(paint_base()); kc = pop(T, Wd("k3", "common") - .2); ks = pop(T, Wd("k3", "secret") - .2)
    jar(img, 960, JY1 + 100, COMMON, 1.0, kc); plate(img, 960, JY1 + 145, [SM("COMMON COLOUR", CREAM, 3, 22)], kc, pad=10)
    jar(img, AX - 110, JY1, SEC_A, .9, ks, lock=True); jar(img, BX + 110, JY1, SEC_B, .9, ks, lock=True)
    plate(img, AX - 110, JY1 + 42, [SM("SECRET", CREAM, 3, 22)], ks, pad=10); plate(img, BX + 110, JY1 + 42, [SM("SECRET", CREAM, 3, 22)], ks, pad=10)
    km = pop(T, Wd("k4", "mixes") - .2); f = ease((T - (Wd("k4", "sends") - .2)) / 1.8); kf = ease((T - (Wd("k5", "adds") - .1)) / 1.2); same = pop(T, Wd("k5", "same") - .2)
    if km > 0:
        if 0 < T - S("k4") and f <= 0:
            for x, d in ((AX, 1), (BX, -1)): arrow(img, (x - d * 110 + d * 80, JY1 + 80), (x - d * 20, JY2 - 210), GREY, km, 5, 16); arrow(img, (960 - d * 110, JY1 + 150), (x + d * 100, JY2 - 150), GREY, km, 5, 16)
        ya = JY2 - 70 * math.sin(f * math.pi); yb = JY2 + 60 * math.sin(f * math.pi)
        jar(img, lerp(AX, BX, f), ya, mix(MIX_A, FINAL, kf), 1.0, km); jar(img, lerp(BX, AX, f), yb, mix(MIX_B, FINAL, kf), 1.0, km)
        if f <= 0: plate(img, AX, JY2 + 46, [SM("COMMON + SECRET", CREAM, 2, 22)], km, pad=10); plate(img, BX, JY2 + 46, [SM("COMMON + SECRET", CREAM, 2, 22)], km, pad=10)
    plate(img, 960, 305, [IT("the listener sees only the mixtures", 30, CREAM)], min(pop(T, Wd("k4", "mixture") - .2), 1 - pop(T, S("k5") + 1.5)), pad=10)
    if kf > 0 and same <= 0: plate(img, AX, JY2 + 46, [SM("+ HER OWN SECRET", CREAM, 2, 22)], kf, pad=10); plate(img, BX, JY2 + 46, [SM("+ HIS OWN SECRET", CREAM, 2, 22)], kf, pad=10)
    if same > 0:
        glow(img, AX, JY2 - 90, 260, "#f2b04a", .4 * same); glow(img, BX, JY2 - 90, 260, "#f2b04a", .4 * same)
        plate(img, 960, 730, [("THE SAME COLOUR", 50, "sans-bold", AMB, 3), SM("= THE SHARED KEY", CREAM, 5, 28)], same, pad=16)
        plate(img, 960, 880, [IT("mixing is easy; unmixing is hard", 30, CREAM)], pop(T, Wd("k5", "final")), pad=10); big(img, 1090, 215, "?", 100, "#e2574c", same)


def s_rsa(img, t, T, D):
    img.paste(stage(floor_y=900, spread=600)); kl = pop(T, Wd("k6", "lock") - .25); kk = pop(T, Wd("k6", "two") - .2)
    if kl > 0:
        with Pen((760, 250, 1160, 760)).on(img) as p: padlock(p, 960, 600 + 10 * (1 - kl), 2.1, BRASS)
    put(img, key_sp(PUB, 1.25, 20), 470, 600, alpha=kk); put(img, key_sp(PRIV, 1.25, 160), 1450, 600, alpha=kk)
    plate(img, 470, 780, [SM("PUBLIC KEY", PUB, 6, 30)], kk, pad=12); plate(img, 1450, 780, [SM("PRIVATE KEY", PRIV, 6, 30)], kk, pad=12)
    slam(img, "RSA", T - (Wd("k6", "rsa") - .2), size=160, y=170)
    plate(img, 960, 900, [SM("1977  ·  RON RIVEST, ADI SHAMIR, LEONARD ADLEMAN  ·  MIT", CREAM, 3, 26)], pop(T, Wd("k6", "rivest") - .2), pad=14)


def s_twokeys(img, t, T, D):
    img.paste(backdrop(glow_at=(960, 540))); tl = Wd("k7", "lock") - .3; tu = Wd("k7", "unlocks") - .3; shut = ease((T - tl) / .4) * (1 - ease((T - tu) / .4)); kp = pop(T, Wd("k7", "public") - .2); kv = pop(T, Wd("k7", "private") - .2)
    fl = ease((T - (Wd("k7", "anyone") - .2)) / max(.5, tl - Wd("k7", "anyone") + .2)); fr = ease((T - (Wd("k7", "private"))) / max(.5, tu - Wd("k7", "private")))
    put(img, pkt("", 150), 960, 760 - 16 * (1 - shut), alpha=1)
    with Pen((760, 230, 1160, 720)).on(img) as p: padlock(p, 960, 560, 1.9, BRASS, 42 * (1 - shut))
    put(img, key_sp(PUB, 1.2), lerp(330, 640, fl), 560, alpha=kp); put(img, key_sp(PRIV, 1.2, 180), lerp(1590, 1280, fr), 560, alpha=kv)
    plate(img, 400, 250, [SM("PUBLIC KEY", PUB, 6, 36), SF("anyone can use it to lock", 34)], kp, pad=16, border=rgb(PUB)); plate(img, 1520, 250, [SM("PRIVATE KEY", PRIV, 6, 36), SF("it alone unlocks", 34)], kv, pad=16, border=rgb(PRIV))
    plate(img, 960, 890, [("LOCKED" if shut > .5 else "OPEN", 40, "sans-bold", AMB if shut > .5 else GREEN, 6)], 1, pad=12)


@static
def gchq_board():
    im = corkboard().copy()
    for (x, y, r), (h, l) in zip(((420, 560, -4), (960, 590, 2), (1500, 560, 5)), (("1970", ["James Ellis", "the idea of “non-secret encryption”"]), ("1973", ["Clifford Cocks", "in essence, what became RSA"]), ("1974", ["Malcolm Williamson", "in essence, the Diffie-Hellman exchange"]))):
        place(im, note(h, l, 440, head_size=54, size=32), x, y, r); place(im, stamp_mark("SECRET", RED, 40), x + 90, y + 150, r - 10, shadow=0)
    return im


def s_gchq(img, t, T, D):
    img.paste(gchq_board()); string(img, (420, 440), (960, 470), ease(t / .8)); string(img, (960, 470), (1500, 440), ease((t - .5) / .8))
    plate(img, 960, 240, [SM("GCHQ  ·  BRITAIN’S SIGNALS INTELLIGENCE AGENCY", CREAM, 3, 30), IT("found in secret, years before the public discoveries", 30)], pop(T, Wd("k8", "gchq") - .2), pad=16)
    stamp(img, 960, 885, "MADE PUBLIC  ·  DECEMBER 1997", T, Wd("k8", "reveal"), 60, "#f3ead8", -4)


@static
def pgp_base():
    im = backdrop("#0d1822", "#05070a", glow_at=(520, 480)).copy(); p = Pen((0, 0, W, H)); computer(p, 520, 760, 3.0, screen="#10302a")
    for i in range(6): computer(p, 1010 + (i % 3) * 300, 560 + (i // 3) * 215, .9)
    paste(im, p.image()); return im


def s_pgp(img, t, T, D):
    img.paste(pgp_base()); slam(img, "1991", t - .35, size=150, y=120, x=520)
    kp = pop(T, Wd("g1", "pgp") - .2)
    if kp > 0:
        with Pen((400, 360, 640, 600)).on(img) as p: padlock(p, 500, 500, .75, BRASS)
        big(img, 420, 380, "PGP", 60, GREEN, kp, "sans-bold")
    plate(img, 1310, 150, [SM("PGP  ·  PRETTY GOOD PRIVACY", GREEN, 4, 34), SF("released by Phil Zimmermann, June 1991", 32)], kp, pad=16)
    t0 = Wd("g1", "free") - .2
    for i in range(6):
        k = pop(T, t0 + i * .3)
        if k > 0:
            x, y = 1010 + (i % 3) * 300, 560 + (i // 3) * 215
            with Pen((x - 60, y - 190, x + 60, y - 30)).on(img) as p: padlock(p, x - 8, y - 82 - 6 * (1 - k), .36, BRASS)
    plate(img, 1310, 900, [SF("strong encryption as free software", 34), IT("a US criminal investigation of him was dropped in January 1996", 26)], pop(T, Wd("g1", "strong") - .2), pad=14)


# ------------------------------------------------------------------ VI. Everywhere
@static
def browser(big_bar=False):
    im = backdrop(glow_at=(960, 520)).copy(); p = Pen((0, 0, W, H)); p.rbox((200, 110, 1720, 930), 22, "#18222c", 5, (110, 130, 142)); p.rect((203, 113, 1717, 250), "#243240", 0); p.rbox((200, 110, 1720, 930), 22, None, 5, (110, 130, 142))
    for i, c in enumerate(("#e2574c", "#f2b04a", "#7fc96a")): p.ell((240 + i * 44, 136, 268 + i * 44, 164), c, 0)
    p.rbox((380, 150, 1680, 232), 40, "#0e141a", 3, (90, 110, 122)); padlock(p, 440, 200, .3, GREEN); p.text(500, 192, "https://example.org", 40, MONO, CREAM, "lm")
    paste(im, p.image()); return im


def s_https(img, t, T, D):
    img.paste(browser()); kh = pop(T, S("h2") + .4); k1 = pop(T, Wd("h2", "exchange") - .5); k2 = pop(T, Wd("h2", "cipher") - .4)
    plate(img, 960, 330, [("HTTPS  =  the web, carried inside TLS", 38, "sans-bold", CREAM), IT("TLS: Transport Layer Security", 28)], kh, pad=12)
    plate(img, 580, 470, [SM("1  ·  KEY EXCHANGE", AMB, 4, 30)], k1, pad=12); plate(img, 1340, 470, [SM("2  ·  A FAST CIPHER, SUCH AS AES", CYAN, 4, 30)], k2, pad=12)
    if k1 > 0:
        with Pen((300, 540, 880, 860)).on(img) as p: computer(p, 390, 800, .9); p.rbox((720, 620, 850, 800), 10, "#3a4048", 4)
        for j in range(3):
            with Pen((730, 630, 840, 790)).on(img) as p: p.line([(742, 650 + j * 50), (828, 650 + j * 50)], GREEN if (int(T * 3) + j) % 3 else CYAN, 6)
        f = (T * .5) % 1; put(img, key_sp(AMB, .5), lerp(480, 690, abs(1 - 2 * f)), 640, alpha=k1)
        text(img, 390, 850, "YOUR BROWSER", 22, "sans-bold", GREY, "mm", 3, alpha=k1); text(img, 785, 850, "THE SITE", 22, "sans-bold", GREY, "mm", 3, alpha=k1)
    if k2 > 0:
        n = int(clamp((T - Wd("h2", "cipher")) / 2.0) * 6 + .01)
        for j in range(6):
            s = scramble(26, j, int(T * 4)) if j < n else ("Welcome back. Your basket", "holds three items. Delivery", "is to your home address,", "and your card ends in 42.", "Thank you for shopping", "with us today.")[j]
            text(img, 1060, 560 + j * 50, s, 30, MONO, rgb(CYAN) if j < n else CREAM, "lm", alpha=k2)


def s_padlock(img, t, T, D):
    img.paste(backdrop(glow_at=(960, 420)))
    with Pen((160, 200, 1760, 420)).on(img) as p: p.rbox((200, 220, 1720, 400), 90, "#0e141a", 5, (110, 130, 142)); padlock(p, 340, 322, .72, GREEN); p.text(470, 304, "https://example.org", 84, MONO, CREAM, "lm")
    k1 = pop(T, Wd("h3", "private") - .3); k2 = pop(T, Wd("h3", "honest") - .4)
    tick(img, 480, 600, 40, k1); text(img, 580, 600, "THE CONNECTION IS PRIVATE", 54, "sans-bold", CREAM, "lm", 3, alpha=k1)
    cross(img, 480, 780, 36, k2); text(img, 580, 780, "THE SITE IS HONEST?  NOT PROMISED", 54, "sans-bold", CREAM, "lm", 3, alpha=k2)
    plate(img, 960, 110, [SM("THE PADLOCK IN THE ADDRESS BAR", AMB, 5, 30)], pop(t, .3), pad=12)


CODES = [hmac.new(b"an example card key", bytes([i]), hashlib.sha256).hexdigest().upper()[:8] for i in (1, 2, 3)]


@static
def card_desk():
    im = tabletop(kind="felt", wood="#1f4a3a").copy(); p = Pen((0, 0, 700, 450)); p.rbox((6, 6, 694, 444), 34, "#2f5f8a", 6)
    p.inside([(6, 6), (694, 6), (694, 444), (6, 444)], [([(420, 6), (694, 6), (694, 444), (300, 444)], shade("#2f5f8a", .8))]); p.rbox((6, 6, 694, 444), 34, None, 6)
    p.rbox((70, 150, 200, 250), 14, "#d2a23a", 4)
    for y in (183, 217): p.line([(70, y), (115, y)], OUT, 3); p.line([(155, y), (200, y)], OUT, 3)
    p.rbox((115, 172, 155, 228), 8, None, 3)
    for i in range(4):
        for j in range(4): p.ell((74 + i * 150 + j * 30, 318, 92 + i * 150 + j * 30, 336), "#d8e6e8", 0)
    p.text(74, 390, "A BANK CARD", 26, "sans-bold", "#d8e6e8", "lm", 4)
    place(im, p.image(), 560, 520, -7); return im


def s_card(img, t, T, D):
    img.paste(card_desk()); glow(img, 360, 470, 150, "#ffd34a", .35 + .15 * math.sin(T * 5))
    plate(img, 1400, 200, [SM("THE CHIP", AMB, 8, 36), SF("makes a one-time code", 34), SF("for every payment", 34)], pop(T, Wd("p1", "chip") - .2), pad=16)
    t0 = Wd("p1", "onetime") - .2
    for i, c in enumerate(CODES):
        k = pop(T, t0 + i * .75); plate(img, 1400, 460 + i * 120, [("PAYMENT %d    %s %s" % (i + 1, c[:4], c[4:]), 40, MONO, CREAM)], k, pad=14)
    plate(img, 1400, 850, [IT("example codes, worked out for this picture", 26)], pop(T, t0 + .4), pad=10)


@static
def e2e_base():
    im = backdrop(glow_at=(960, 480)).copy(); p = Pen((0, 0, W, H)); cloud(p, 960, 480, 250, 150); phone(p, 300, 500, 2.6); phone(p, 1620, 500, 2.6)
    p.line([(430, 480), (700, 480)], (90, 116, 128), 6); p.line([(1220, 480), (1490, 480)], (90, 116, 128), 6); paste(im, p.image())
    plate(im, 960, 250, [SM("THE COMPANY’S SERVERS", GREY, 4, 26)], 1, pad=10); return im


def s_e2e(img, t, T, D):
    img.paste(e2e_base()); msg = "see you at 8"; f = ease((T - S("ms1") - .6) / 2.4)
    put(img, bubble(msg, "#2a6f8a", size=26), 300, 400); put(img, bubble(msg, "#3a7a4a", size=26), 1620, 400, alpha=pop(T, S("ms1") + 2.9))
    for i in range(3): text(img, 960, 440 + i * 44, scramble(14, i, int(T * 5)), 34, MONO, rgb(CYAN), alpha=clamp(f * 3) if f < 1 else 1)
    if 0 < f < 1: put(img, pkt("", 90), lerp(430, 1490, f), 480); 
    kk = pop(T, Wd("ms1", "keys") - .2)
    for x in (300, 1620): put(img, key_sp(AMB, .6), x, 800, alpha=kk); plate(img, x, 880, [SM("THE KEY STAYS HERE", AMB, 3, 24)], kk, pad=10)
    kc = pop(T, Wd("ms1", "cannot") - .3)
    if kc > 0: put(img, eye_sp(.9), 960, 680, alpha=kc); cross(img, 960, 680, 50, kc)
    plate(img, 960, 800, [SF("sees only scrambled data", 32)], kc, pad=12)
    plate(img, 960, 110, [SM("END-TO-END ENCRYPTION", CYAN, 6, 34)], pop(t, .3), pad=12)


@static
def disk_base():
    im = backdrop(glow_at=(960, 520)).copy(); p = Pen((0, 0, W, H)); phone(p, 480, 500, 3.4, "#14242e"); padlock(p, 480, 500, .95, STEEL)
    p.rbox((1260, 640, 1620, 740), 16, "#c9c2b4", 5); p.line([(1320, 640), (1290, 500)], OUT, 12); p.line([(1320, 640), (1290, 500)], "#c9c2b4", 6); p.line([(1560, 640), (1590, 500)], OUT, 12); p.line([(1560, 640), (1590, 500)], "#c9c2b4", 6)
    for i in range(4): p.ell((1300 + i * 40, 680, 1320 + i * 40, 700), GREEN, 0)
    paste(im, p.image()); return im


def s_disk(img, t, T, D):
    img.paste(disk_base()); k1 = pop(T, Wd("dk1", "storage") - .4); k2 = pop(T, Wd("dk1", "wifi") - .2)
    plate(img, 480, 150, [SM("STORAGE: ENCRYPTED", AMB, 5, 32), IT("a lost phone is a locked box", 28)], k1, pad=14)
    if k2 > 0:
        with Pen((1100, 200, 1780, 640)).on(img) as p:
            for i in range(4):
                r = 90 + i * 75 + ((T * 60) % 75); a = clamp(1.3 - r / 340)
                if a > 0: p.arc((1440 - r, 560 - r, 1440 + r, 560 + r), 215, 325, mix((16, 24, 32), CYAN, a * k2), 8)
        for i in range(5): text(img, 1200 + i * 120, 330 + 40 * math.sin(T * 1.5 + i), scramble(3, i, int(T * 4)), 34, MONO, rgb(CYAN), alpha=k2)
    plate(img, 1440, 150, [SM("WI-FI: ENCRYPTED", AMB, 5, 32), IT("by the standards called WPA2 and WPA3", 28)], k2, pad=14)
    plate(img, 1440, 850, [SF("scrambled on its way through the air", 32)], pop(T, Wd("dk1", "air") - .6), pad=12)


# ------------------------------------------------------------------ VII. The Cousins
HASH = hashlib.sha256(b"password").hexdigest()


@static
def hash_base():
    im = backdrop("#1a1420", "#060508", glow_at=(960, 560), glow_c="#4a2a5a").copy(); p = Pen((0, 0, W, H))
    p.rbox((170, 470, 640, 590), 16, "#0e141a", 4, (110, 130, 142)); p.text(405, 528, "password", 56, MONO, CREAM)
    p.poly([(820, 400), (1100, 400), (1040, 500), (1040, 660), (880, 660), (880, 500)], "#5a4a6a", 6); p.text(960, 570, "HASH", 44, "sans-bold", CREAM, "mm", 4)
    paste(im, p.image()); return im


def s_hash(img, t, T, D):
    img.paste(hash_base()); big(img, 520, 150, "HASHING", 130, CREAM, pop(t, .2)); stamp(img, 1330, 160, "NOT ENCRYPTION", T, Wd("pw2", "not") - .1, 70, RED, -5)
    k1 = pop(T, Wd("pw2", "oneway") - .3); arrow(img, (660, 530), (800, 530), AMB, k1, 9, 26); arrow(img, (1120, 530), (1240, 530), AMB, k1, 9, 26)
    kf = pop(T, Wd("pw2", "fingerprint") - .3)
    plate(img, 1530, 530, [(HASH[:16], 34, MONO, AMB), (HASH[16:32], 34, MONO, AMB), (HASH[32:48], 34, MONO, AMB), (HASH[48:], 34, MONO, AMB)], kf, pad=16, border=rgb(AMB))
    plate(img, 1530, 380, [SM("ITS FINGERPRINT", AMB, 5, 28)], kf, pad=10); plate(img, 960, 330, [SM("ONE WAY", AMB, 8, 32)], k1, pad=10)
    kn = pop(T, Wd("pw2", "no") - .2); kb = pop(T, Wd("pw2", "back") - .4)
    plate(img, 405, 720, [SM("NO KEY", CREAM, 6, 34)], kn, pad=12)
    if kb > 0:
        with Pen((640, 690, 1260, 760)).on(img) as p:
            for x in range(1240, 680, -44): p.line([(x, 726), (x - 24, 726)], GREY, 6)
            p.line([(690, 706), (662, 726), (690, 746)], GREY, 6)
        cross(img, 960, 726, 30, kb); plate(img, 1530, 720, [SM("NO WAY BACK", CREAM, 6, 34)], kb, pad=12)
    plate(img, 960, 880, [SF("A careful website stores only the fingerprint of your password", 34), IT("shown: SHA-256 of the word “password”; real sites add salt and use a slow hash", 26)], pop(T, Wd("pw2", "website") - .4), pad=14)


@static
def sign_base():
    im = backdrop(glow_at=(960, 520)).copy(); place(im, paper((("A MESSAGE", 40, "serif-bold"),), 380, 480, 4), 960, 520, 0); return im


def s_sign(img, t, T, D):
    img.paste(sign_base()); ks = pop(T, Wd("sg1", "signs") - .4); kc = pop(T, Wd("sg1", "check") - .5); k0 = pop(T, Wd("sg1", "two") - .2)
    put(img, key_sp(PRIV, 1.1), 400, 520, alpha=k0); put(img, key_sp(PUB, 1.1, 180), 1520, 520, alpha=k0)
    plate(img, 400, 300, [SM("PRIVATE KEY", PRIV, 6, 34), SF("signs", 40)], ks, pad=16, border=rgb(PRIV)); plate(img, 1520, 300, [SM("PUBLIC KEY", PUB, 6, 34), SF("anyone can check", 40)], kc, pad=16, border=rgb(PUB))
    if ks > 0:
        with Pen((860, 600, 1080, 760)).on(img) as p:
            p.ell((930, 640, 1030, 740), PRIV, 5); p.ell((950, 660, 1010, 720), shade(PRIV, .76), 0); p.line([(880, 640), (920, 610), (940, 650)], (40, 34, 60), 4)
    tick(img, 1160, 690, 44, kc); arrow(img, (560, 520), (740, 520), PRIV, ks, 8, 24); arrow(img, (1360, 520), (1180, 520), PUB, kc, 8, 24)
    plate(img, 960, 120, [SM("A DIGITAL SIGNATURE", CYAN, 6, 36)], pop(t, .3), pad=12)
    plate(img, 960, 880, [SF("the same two keys, used the other way round", 34)], pop(T, Wd("sg1", "other") - .3), pad=12)


@static
def update_base():
    im = street(seed=3, skyline=True, blur=8, dim=.5).copy(); glow(im, 960, 540, 600, "#3d6a9c", .5); p = Pen((680, 40, 1240, 1020)); phone(p, 960, 530, 4.8, "#14242e")
    p.rbox((820, 250, 1100, 330), 12, "#243240", 3, (110, 130, 142)); p.text(960, 290, "SOFTWARE UPDATE", 24, "sans-bold", CREAM, "mm", 2); pen_to(im, p); return im


def s_update(img, t, T, D):
    img.paste(update_base()); f = clamp((T - S("sg2")) / max(.5, Wd("sg2", "genuine") - S("sg2") - .2)); kg = pop(T, Wd("sg2", "genuine") - .2)
    with Pen((810, 360, 1110, 760)).on(img) as p:
        p.rbox((860, 380, 1060, 560), 14, "#c9a26a", 5); p.line([(860, 440), (1060, 440)], OUT, 4); p.line([(960, 380), (960, 560)], shade("#c9a26a", .7), 8)
        p.ell((1010, 500, 1080, 570), PRIV, 4); p.rbox((830, 620, 1090, 650), 14, "#0e141a", 3, (110, 130, 142)); p.rbox((834, 624, 834 + 252 * f, 646), 10, GREEN if f >= 1 else CYAN, 0)
    text(img, 960, 600, "checking its signature", 20, "sans-bold", GREY, alpha=1 - kg)
    tick(img, 850, 730, 22, kg); text(img, 888, 730, "SIGNATURE VALID", 22, "sans-bold", rgb(GREEN), "lm", 0, alpha=kg)
    plate(img, 1500, 520, [SM("GENUINE", GREEN, 8, 44), IT("signed by its maker,", 30), IT("checked by your phone", 30)], kg, pad=16, border=rgb(GREEN))
    plate(img, 420, 520, [SM("A SOFTWARE UPDATE", CREAM, 4, 30), IT("arrives with a digital signature", 28)], pop(t, .3), pad=14)


BLK = [("Block %d" % (i + 1), ("Ana pays Ben 2", "Ben pays Caz 1", "Caz pays Dev 3", "Dev pays Ana 1")[i]) for i in range(4)]
BH = []
for _i, (_a, _b) in enumerate(BLK): BH.append(hashlib.sha256((_a + _b + (BH[-1] if BH else "")).encode()).hexdigest()[:8])


@static
def ledger_base():
    im = backdrop(glow_at=(960, 520)).copy(); p = Pen((0, 0, W, H))
    for i, (a, b) in enumerate(BLK):
        x = 130 + i * 430; p.rbox((x, 380, x + 370, 700), 16, "#18222c", 5, (110, 130, 142)); p.text(x + 24, 420, a.upper(), 26, "sans-bold", AMB, "lm", 3)
        p.text(x + 24, 480, b, 30, MONO, CREAM, "lm"); p.text(x + 24, 540, "signed", 26, "serif-italic", rgb(PUB), "lm"); p.ell((x + 120, 524, x + 152, 556), PRIV, 3)
        p.text(x + 24, 610, "before: " + (BH[i - 1] if i else "none"), 24, MONO, GREY, "lm"); p.text(x + 24, 656, "hash:   " + BH[i], 24, MONO, rgb(CYAN), "lm")
        if i < 3: p.line([(x + 370, 656), (x + 430, 610)], rgb(CYAN), 6)
    paste(im, p.image()); return im


def s_ledger(img, t, T, D):
    img.paste(ledger_base()); plate(img, 960, 130, [SM("BITCOIN’S PUBLIC LEDGER", CREAM, 6, 36), IT("every payment can be read by anyone (the names and sums here are examples)", 26)], pop(t, .3), pad=14)
    stamp(img, 960, 280, "NOT ENCRYPTED", T, Wd("cc1", "not") - .1, 70, RED, -4)
    plate(img, 620, 830, [("SIGNATURES", 50, "sans-bold", PUB, 4), IT("prove who may spend", 28)], pop(T, Wd("cc1", "signatures") - .2), pad=14, border=rgb(PUB))
    plate(img, 1300, 830, [("HASHES", 50, "sans-bold", CYAN, 4), IT("chain each block to the one before", 28)], pop(T, Wd("cc1", "hashes") - .2), pad=14, border=rgb(CYAN))


# ------------------------------------------------------------------ VIII. What Comes Next
@static
def quantum_sp():
    p = Pen((0, 0, 520, 760)); gold = "#c9a23a"
    p.rect((180, 0, 340, 40), "#3a3e45", 4)
    for i, (y, w) in enumerate(((120, 400), (270, 330), (410, 260), (540, 190))):
        for x in (-w / 2 + 30, 0, w / 2 - 30): p.line([(260 + x * .8, y - 110 if i else 40), (260 + x * .8, y)], shade(gold, .7), 6)
        p.ell((260 - w / 2, y - 26, 260 + w / 2, y + 26), gold, 4); p.chord((260 - w / 2, y - 26, 260 + w / 2, y + 26), 0, 180, shade(gold, .76), 0); p.ell((260 - w / 2, y - 26, 260 + w / 2, y + 26), None, 4)
    p.rbox((215, 560, 305, 700), 12, "#8a8f98", 4); p.rbox((235, 700, 285, 740), 6, "#58c4d6", 4)
    return p.image()


def s_shor(img, t, T, D):
    img.paste(stage(cx=560, floor_y=930, color="#bfe3ff")); put(img, quantum_sp(), 560, 520 + 4 * math.sin(T)); glow(img, 560, 860, 140, "#58c4d6", .5 + .2 * math.sin(T * 4))
    tb = Wd("q1", "break") - .15; kb = ease((T - tb) / .3); sh = 10 * math.sin(T * 60) * max(0, 1 - (T - tb) / .5) if T > tb else 0
    with Pen((1130, 250, 1630, 820)).on(img) as p:
        padlock(p, 1380 + sh, 600, 1.9, BRASS, 38 * kb)
        if kb > 0: z = [(1380, 490), (1350, 540), (1400, 590), (1360, 640), (1395, 710)]; p.line(z[:max(2, int(len(z) * kb + .5))], OUT, 9)
    text(img, 1380, 600 + 150, "RSA", 50, "sans-bold", CREAM, alpha=1)
    if T > tb: flash(img, .5 * max(0, 1 - (T - tb) / .25))
    slam(img, "1994", t - .35, size=170, y=140, x=1300)
    plate(img, 560, 130, [SM("A QUANTUM COMPUTER", CYAN, 5, 30), IT("large enough: none is known to exist", 28)], pop(T, Wd("q1", "quantum") - .2), pad=14)
    plate(img, 1380, 900, [SM("SHOR’S ALGORITHM", AMB, 6, 34), IT("Peter Shor: it would break RSA and Diffie-Hellman", 28)], pop(T, Wd("q1", "shor") - .2), pad=14)


def s_harvest(img, t, T, D):
    img.paste(backdrop("#10141e", "#040508", glow_at=(960, 300)))
    big(img, 960, 190, "NO SUCH MACHINE IS KNOWN TO EXIST", 76, CREAM, pop(t, .2), "sans-bold"); plate(img, 960, 300, [SM("AS OF DECEMBER 2026", AMB, 8, 30)], pop(t, .6), bg=None)
    t0 = Wd("q2", "messages") - .2
    with Pen((200, 400, 1720, 860)).on(img) as p:
        for j in range(2): p.rect((240, 600 + j * 200, 1680, 620 + j * 200), "#3a2a1a", 4)
    for i in range(18):
        k = pop(T, t0 + i * .13)
        if k > 0: x = 330 + (i % 9) * 158; y = 548 + (i // 9) * 200; put(img, pkt("", 120), x, y - 10 * (1 - k), alpha=k)
        if k > .9:
            with Pen((x - 30, y - 30, x + 30, y + 40)).on(img) as p: padlock(p, x, y + 10, .26, BRASS)
    plate(img, 660, 920, [SM("RECORDED TODAY", CREAM, 5, 30)], pop(T, Wd("q2", "recorded") - .2), pad=12); arrow(img, (880, 920), (1040, 920), AMB, pop(T, Wd("q2", "could") - .2), 8, 24)
    plate(img, 1290, 920, [SM("UNLOCKED LATER?", "#e2574c", 5, 30)], pop(T, Wd("q2", "unlocked") - .2), pad=12)


@static
def pq_doc(n, name, what): return paper((("FIPS %d" % n, 70, "old"), (name, 44, "serif-bold"), (what, 28, "serif-italic")), 420, 560, n)


@static
def pq_base(): return tabletop(wood="#4a3a2e").copy()


def s_pq(img, t, T, D):
    img.paste(pq_base()); slam(img, "AUGUST 2024", t - .35, size=120, y=120)
    t0 = Wd("q3", "published") - .3
    for i, (n, name, what, x, r) in enumerate(((203, "ML-KEM", "agreeing on a key", 450, -6), (204, "ML-DSA", "digital signatures", 960, 2), (205, "SLH-DSA", "digital signatures, from hashes", 1470, 7))):
        k = pop(T, t0 + i * .4)
        if k > 0: place(img, pq_doc(n, name, what), x, 560 + 20 * (1 - k), r, alpha=k)
    plate(img, 960, 240, [SM("NIST  ·  THE FIRST THREE POST-QUANTUM STANDARDS", CREAM, 3, 30)], pop(T, Wd("q3", "nist") - .2), pad=14)
    plate(img, 960, 900, [SF("new locks, built on different mathematics", 38)], pop(T, Wd("q3", "postquantum") - .2), pad=14)


@static
def icon(kind):
    p = Pen((0, 0, 240, 240))
    if kind == 0:
        p.rbox((20, 96, 220, 144), 20, "#8a6a42", 4)
        for i in range(4): p.poly([(52 + i * 38, 90), (84 + i * 38, 90), (70 + i * 38, 150), (38 + i * 38, 150)], LEATHER, 3)
    elif kind == 1:
        p.ell((30, 30, 210, 210), PAPERC, 4); p.ell((66, 66, 174, 174), "#f2b04a", 4); p.ell((102, 102, 138, 138), "#3a2a1a", 3)
        for i in range(12): a = i * math.pi / 6; p.line([(120 + math.cos(a) * 54, 120 + math.sin(a) * 54), (120 + math.cos(a) * 90, 120 + math.sin(a) * 90)], OUT, 2.5)
    elif kind == 2:
        p.rbox((30, 50, 210, 200), 12, "#5a3a22", 4); p.rbox((46, 66, 194, 184), 8, "#23262b", 3)
        for i in range(3): p.rbox((66 + i * 42, 76, 94 + i * 42, 104), 4, PAPERC, 2)
        for j in range(2):
            for i in range(5): p.ell((60 + i * 26, 122 + j * 28, 78 + i * 26, 140 + j * 28), PAPERC, 2)
    elif kind == 3: padlock(p, 120, 140, .95, BRASS)
    else: phone(p, 120, 120, 1.25, "#14242e"); padlock(p, 120, 126, .34, STEEL)
    return p.image()


IX = (300, 630, 960, 1290, 1620)


@static
def end_base():
    im = exterior(sky="night", hills=2, trees="none", stars=110, clouds=1, moon=(1650, 150), seed=7, blur=3, dim=.6).copy(); p = Pen((0, 0, W, H)); p.line([(180, 570), (1740, 570)], OUT, 10); p.line([(180, 570), (1740, 570)], AMB, 4)
    paste(im, p.image()); return im


def s_end(img, t, T, D):
    img.paste(end_base()); t0 = S("e1"); span = max(1.0, Wd("e1", "pocket") - t0)
    for i, (x, lab) in enumerate(zip(IX, ("THE SCYTALE", "CAESAR’S SHIFT", "ENIGMA", "TWO KEYS", "YOUR PHONE"))):
        k = pop(T, t0 + span * i / 4 - .1)
        if k > 0: put(img, icon(i), x, 430 - 12 * (1 - k), alpha=k); plate(img, x, 630, [SM(lab, CREAM, 3, 24)], k, pad=10)
    f = ease((T - t0) / (span + .4)); keeper(img, lerp(IX[0], IX[4], f), 200, .55 + .25 * f, T, "child" if f < .3 else "young" if f < .7 else "adult")
    k1 = pop(T, Wd("e1", "one") - .2, .6); k2 = pop(T, S("e2"), .5)
    text(img, 960, 745, "One job: to keep your words yours.", 66, "serif-italic", CREAM, alpha=k1)
    big(img, 960, 860, "And it is still growing up.", 76, CYAN, k2)


SRC = ("Sources: Suetonius; Plutarch; Al-Kindi; Shannon (1949); FIPS 46, 197, 203, 204 and 205; Diffie and Hellman (1976); Rivest, Shamir and Adleman (1978); GCHQ; "
       "the German Patent and Trade Mark Office; RFC 8446; OWASP; NIST. The full list is in the film’s research notes.")


def s_sources(img, t, T, D):
    img.paste(backdrop("#0b1218", "#030304")); k = ease(t / .5); keeper(img, 960, 190, .8, T, "adult")
    text(img, 960, 350, "THE SECRET KEEPER", 84, "old", CREAM, alpha=k)
    for i, l in enumerate(wrap(SRC, 32, "serif", 1500)): text(img, 960, 480 + i * 50, l, 32, "serif", CREAM, alpha=ease((t - .2) / .5))
    text(img, 960, 760, "Researched 11 December 2026. The people are drawn as original designs, not likenesses.", 32, "serif-italic", GREY, alpha=ease((t - .4) / .5))


# ------------------------------------------------------------------ the shot list
def C(i): return S(i) - 2.0                                                 # a chapter card ends as its first line begins


SHOTS = [
    shot(0, s_pocket, cam="in", grade="night", tag="RIGHT NOW"),
    shot(S("c2"), s_guards, cam="in", grade="neutral"),
    shot(S("c3"), s_name, cam="in", grade="tension"),
    shot(Wd("c3", "this") - .2, s_title, cam="still", grade="neutral", trans="flash", vig=.4),
    shot(C("a1"), card("I", "A Secret Is Born", "sun"), cam="still", grade="card", trans="black"),
    shot(S("a1"), s_scytale, cam="right", grade="warm", trans="black", tag="ANCIENT SPARTA"),
    shot(S("a2"), s_doubt, cam="in", grade="warm"),
    shot(S("a3"), s_caesar, cam="in", grade="warm", tag="ROME  ·  1ST CENTURY BC"),
    shot(S("a4"), s_wheel, cam="still", grade="warm"),
    shot(C("b1"), card("II", "The Code-Breakers", "star"), cam="still", grade="card", trans="black"),
    shot(S("b1"), s_kindi, cam="in", grade="warm", trans="black", tag="BAGHDAD  ·  9TH CENTURY"),
    shot(S("b2"), s_freq, cam="still", grade="neutral"),
    shot(S("v2"), s_vig, cam="still", grade="neutral", trans="dissolve"),
    shot(S("v3") - .3, s_vig, cam=cam(1.015, 1.04), grade="neutral"),
    shot(S("v4"), s_babbage, cam="in", grade="cold"),
    shot(C("m1"), card("III", "The Machine", "gear"), cam="still", grade="card", trans="black"),
    shot(S("m1"), s_enigma, cam="in", grade="cold", trans="black", tag="GERMANY  ·  1918"),
    shot(S("m2"), s_rotors, cam="still", grade="neutral"),
    shot(S("m3"), s_rejewski, cam="in", grade="cold"),
    shot(S("m4"), s_map, cam=cam(1.0, 1.04), grade="warm", trans="dissolve"),
    shot(S("m5"), s_bletchley, cam="in", grade="warm", tag="BLETCHLEY PARK  ·  1940"),
    shot(C("s2"), card("IV", "The Mathematics of Secrets", "bolt"), cam="still", grade="card", trans="black"),
    shot(S("s2"), s_shannon, cam="in", grade="warm", trans="black", tag="BELL LABS  ·  1949"),
    shot(S("s3"), s_pad, cam="still", grade="neutral"),
    shot(S("d1"), s_des, cam="left", grade="warm"),
    shot(S("d2"), s_56, cam="still", grade="neutral"),
    shot(S("d3"), s_aes, cam="in", grade="neutral", trans="flash"),
    shot(C("k1"), card("V", "The Great Trick", "flame"), cam="still", grade="card", trans="black"),
    shot(S("k1"), s_strangers, cam="in", grade="tension", trans="black"),
    shot(S("k2"), s_dh, cam="left", grade="warm"),
    shot(S("k3"), s_paint, cam="still", grade="neutral", trans="dissolve"),
    shot(S("k4"), s_paint, cam=cam(1.015, 1.03, 0, 20, 0, 40), grade="neutral"),
    shot(S("k5"), s_paint, cam=cam(1.03, 1.045, 0, 40, 0, 40), grade="neutral"),
    shot(S("k6"), s_rsa, cam="in", grade="neutral", trans="flash"),
    shot(S("k7"), s_twokeys, cam="still", grade="neutral"),
    shot(S("k8"), s_gchq, cam="in", grade="warm", trans="dissolve", tag="CHELTENHAM  ·  1970 TO 1974"),
    shot(S("g1"), s_pgp, cam="in", grade="neutral"),
    shot(C("h2"), card("VI", "Everywhere", "tower"), cam="still", grade="card", trans="black"),
    shot(S("h2"), s_https, cam="still", grade="neutral", trans="black"),
    shot(S("h3"), s_padlock, cam="in", grade="neutral"),
    shot(S("p1"), s_card, cam="right", grade="warm"),
    shot(S("ms1"), s_e2e, cam="still", grade="neutral"),
    shot(S("dk1"), s_disk, cam="in", grade="neutral"),
    shot(C("pw2"), card("VII", "The Cousins", "bird"), cam="still", grade="card", trans="black"),
    shot(S("pw2"), s_hash, cam="still", grade="neutral", trans="black"),
    shot(S("sg1"), s_sign, cam="in", grade="neutral"),
    shot(S("sg2"), s_update, cam="in", grade="night"),
    shot(S("cc1"), s_ledger, cam="still", grade="neutral"),
    shot(C("q1"), card("VIII", "What Comes Next", "wave"), cam="still", grade="card", trans="black"),
    shot(S("q1"), s_shor, cam="in", grade="cold", trans="black"),
    shot(S("q2"), s_harvest, cam="still", grade="neutral"),
    shot(S("q3"), s_pq, cam="in", grade="warm"),
    shot(S("e1") - .3, s_end, cam="in", grade="night", trans="dissolve"),
    shot(E("e2") + 1.5, s_sources, cam="still", grade="card", trans="black"),
]

if __name__ == "__main__":
    frame = run_shots(SHOTS, cast=sheet, argv="frame")                     # the engine's frame, then the captions on top of it
    sfkit.run(lambda n: overlay(frame(n), n / FPS), dur=DUR, fps=FPS, size=(W, H), cast=sheet)
