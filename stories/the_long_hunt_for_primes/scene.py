"""The Long Hunt for Primes: a short history of prime numbers as a Tech timeline (storyforge/bl/timeline.py).

Eight exhibits along +X: Euclid's endless primes, the sieve of Eratosthenes, Fermat's little theorem, Euler's formula, the count of
primes (Gauss and Legendre), Riemann's hypothesis, the fast tests and the lock they made matter (1976), and the test of 2002.
The story follows the lecture "A History of Primes" by Manindra Agrawal; every figure shown is in research.md. All times come from line ids.
The objects are illustrations of ideas, not historical artefacts.
"""
import math

from storyforge.bl.kit import *
from storyforge.bl import timeline as tm

X = dict(euclid=0.0, sieve=8.0, fermat=16.0, euler=24.0, gauss=32.0, riemann=40.0, lock=48.0, test=56.0)
PRIMES = [n for n in range(2, 101) if all(n % d for d in range(2, int(n ** 0.5) + 1))]


def upright(thing):
    thing.rotation_euler = (math.radians(90), 0, 0)
    return thing


def build(story):
    tl = tm.Timeline(story, lens=42)
    E = tm.ERA
    dark = mat("Dark", "#1a1f26", 0.35, 0.4); slate = mat("Slate", "#232a33", 0.1, 0.6); pale = mat("Pale", "#d5dbe2", 0.3, 0.45)
    cream = mat("Paper", "#ead9ac", 0.0, 0.75); leather = mat("Leather", "#6b3a26", 0.1, 0.6); gold = mat("Gold", "#e9b949", 1.0, 0.28)
    steel = mat("Steel", "#c3cbd4", 0.85, 0.3); tile = mat("Tile", "#2f3945", 0.2, 0.5)
    white = tm.glow("Ink_White", "#f2f6fa"); red = tm.glow("Ink_Red", "#ff5c4d", 1.4); green = tm.glow("Ink_Green", "#86d63f", 1.3)

    # ------------------------------------------------------------ Euclid: the primes never run out
    ex_e = tl.exhibit("euclid", X["euclid"], E[0], year="Euclid", plinth=(2.6, 1.5, 0.45))
    r = ex_e.root
    tm.slab("Book_Cover", (-0.95, 0.95), (-0.55, 0.45), (0, 0.05), leather, r, bevel=0.02)
    for i, sx in enumerate((-1, 1)):
        tm.slab(f"Book_Page_{i}", (min(sx * 0.03, sx * 0.9), max(sx * 0.03, sx * 0.9)), (-0.5, 0.4), (0.05, 0.13), cream, r, bevel=0.02)
        for k in range(7): box(f"Book_Line_{i}_{k}", (min(sx * 0.15, sx * 0.8), max(sx * 0.15, sx * 0.8)), (-0.4 + k * 0.11, -0.385 + k * 0.11), (0.13, 0.133), mat("Book_Ink", "#5a4a30", 0, 0.8), r)
    gold_ink = tm.glow("Ink_Gold", E[0], 1.5); rising = []
    for i, p in enumerate(PRIMES[:14]):                                # the primes rise out of the book and go on up, without end
        t = tm.text(f"Endless_{p}", str(p), 0.3 - i * 0.008, gold_ink, (-0.9 + i * 0.26, 0.1 + i * 0.5, 0.55 + i * 0.3), r, extrude=0.012)
        rising.append(t)
    for i, t in enumerate(rising): tl.scale_up(t, tl.word("n3", "never") + i * 0.13, 0.3)
    m_book = ex_e.marker("book", (-0.5, -0.5, 0.14)); m_row = ex_e.marker("row", (0.2, 2.0, 1.9))

    # ------------------------------------------------------------ about 230 BC: the sieve of Eratosthenes
    ex_s = tl.exhibit("sieve", X["sieve"], E[1], year="230 BC", plinth=(3.0, 1.4, 0.3))
    r = ex_s.root; C = 0.215
    tm.slab("Sieve_Board", (-1.15, 1.15), (0.02, 0.1), (0.08, 2.38), slate, r, bevel=0.03)
    prime_glow = tm.glow("Prime_Tile", E[1], 0.9); cells = {}
    for n in range(1, 101):
        col, row = (n - 1) % 10, (n - 1) // 10
        cell = empty(f"Cell_{n:03d}", (-4.5 * C + col * C, -0.01, 2.2 - row * C), r)
        tm.slab(f"Cell_{n:03d}_Tile", (-C * 0.45, C * 0.45), (0, 0.025), (-C * 0.45, C * 0.45), prime_glow if n in PRIMES else tile, cell, bevel=0.012)
        tm.text(f"Cell_{n:03d}_No", str(n), 0.085 if n < 100 else 0.07, mat("Tile_Ink", "#10151b", 0, 0.8) if n in PRIMES else white, (0, -0.012, -0.03), cell, extrude=0.004)
        cells[n] = cell
    def cross_out(ns, when, spread=0.9):
        ns = list(ns)
        for i, n in enumerate(ns):
            t = when + spread * i / max(1, len(ns)); scl(cells[n], t, (1, 1, 1)); scl(cells[n], t + 0.3, (0.01, 0.01, 0.01))
    gone = {1}
    cross_out([1], story.at("n5+0.3"), 0.1)
    for p, word in ((2, "two"), (3, "three"), (5, "five"), (7, "seven")):
        batch = [n for n in range(2 * p, 101, p) if n not in gone]; gone.update(batch)
        cross_out(batch, tl.word("n5", word), 0.8 if p == 2 else 0.5)
    for i, p in enumerate(PRIMES):                                      # the survivors swell for a moment as they are counted
        t = tl.word("n6", "twenty five") + i * 0.03; scl(cells[p], t, (1, 1, 1)); scl(cells[p], t + 0.15, (1.18, 1.18, 1.18)); scl(cells[p], t + 0.4, (1, 1, 1))
    m_two = ex_s.marker("two", (-3.5 * C, -0.05, 2.2)); m_board = ex_s.marker("board", (1.0, -0.05, 1.2)); m_left = ex_s.marker("left", (-0.9, -0.05, 0.5))

    # ------------------------------------------------------------ the 1600s: Fermat's little theorem
    ex_f = tl.exhibit("fermat", X["fermat"], E[2], year="1600s", plinth=(3.0, 1.4, 0.4))
    r = ex_f.root
    tm.slab("Slate_Board", (-1.25, 1.25), (0.0, 0.08), (0.25, 1.75), slate, r, bevel=0.03)
    for sx in (-0.9, 0.9): tm.slab(f"Slate_Leg_{sx}", (sx - 0.05, sx + 0.05), (-0.12, 0.2), (0, 0.25), dark, r, bevel=0.015)
    tm.slab("Slate_Frame", (-1.3, 1.3), (-0.02, 0.1), (0.2, 0.27), mat("Wood", "#8a5a34", 0.1, 0.6), r, bevel=0.02)
    law = tm.text("Fermat_Law", "a^n = a   (mod n)", 0.26, white, (0, -0.015, 1.38), r, extrude=0.008)
    ex1 = tm.text("Fermat_Ex1", "2^5 = 32 = 2   (mod 5)", 0.15, tm.glow("Ink_Era2", E[2], 1.2), (0, -0.015, 0.98), r, extrude=0.006)
    ex2 = tm.text("Fermat_Ex2", "3^5 = 243 = 3   (mod 5)", 0.15, tm.glow("Ink_Era2", E[2], 1.2), (0, -0.015, 0.7), r, extrude=0.006)
    tl.scale_up(law, tl.word("n7", "Take any prime"), 0.4); tl.scale_up(ex1, tl.word("n7", "Raise"), 0.4); tl.scale_up(ex2, tl.word("n7", "remainder"), 0.4)
    imp = empty("Impostor", (1.05, -0.45, 0.0), r)
    tm.slab("Impostor_Tile", (-0.36, 0.36), (-0.04, 0.04), (0.02, 0.5), mat("Impostor_Red", "#a8322a", 0.2, 0.45), imp, bevel=0.03)
    tm.text("Impostor_No", "561", 0.24, white, (0, -0.05, 0.16), imp, extrude=0.008)
    tl.scale_up(imp, tl.word("n8", "Five hundred"), 0.45)
    m_law = ex_f.marker("law", (-0.95, -0.03, 1.5)); m_imp = ex_f.marker("imp", (1.05, -0.5, 0.52))

    # ------------------------------------------------------------ Euler: a formula that almost works
    ex_u = tl.exhibit("euler", X["euler"], E[3], year="1700s", plinth=(3.8, 1.3, 0.4))
    r = ex_u.root
    tm.text("Euler_Formula", "m^2 + m + 41", 0.3, white, (0, 0.1, 1.25), r, extrude=0.012)
    tm.slab("Euler_Rail", (-1.75, 1.75), (-0.2, 0.0), (0, 0.06), dark, r, bevel=0.015)
    pegs = []
    for m in range(41):
        ok = m < 40; x = -1.64 + m * 0.082
        pegs.append(tm.slab(f"Euler_Peg_{m:02d}", (x - 0.028, x + 0.028), (-0.13, -0.07), (0.06, 0.5 if ok else 0.78), green if ok else red, r, bevel=0.01))
    t0 = tl.word("n9", "first forty")
    for m, o in enumerate(pegs): tl.scale_up(o, t0 + m * 0.05 if m < 40 else tl.word("n9", "forty first"), 0.22)
    m_pegs = ex_u.marker("pegs", (-0.9, -0.14, 0.5)); m_last = ex_u.marker("last", (1.64, -0.14, 0.78))

    # ------------------------------------------------------------ about 1800: how many primes are there below n?
    ex_g = tl.exhibit("gauss", X["gauss"], E[4], year="1800", plinth=(3.4, 1.4, 0.4))
    r = ex_g.root; K = 0.062                                           # metres of height per prime
    tm.slab("Chart_Floor", (-1.5, 1.5), (-0.25, 0.1), (0, 0.05), dark, r, bevel=0.015)
    count = [sum(1 for p in PRIMES if p <= n) for n in range(10, 101, 10)]          # 4 8 10 12 15 17 19 22 24 25
    bars = []; dots = []
    for i, c in enumerate(count):
        x = -1.26 + i * 0.28; n = (i + 1) * 10
        bars.append(tm.slab(f"Chart_Bar_{n}", (x - 0.1, x + 0.1), (-0.15, 0.0), (0.05, 0.05 + c * K), tm.glow("Bar_Era4", E[4], 0.55), r, bevel=0.015))
        tm.text(f"Chart_N_{n}", str(n), 0.075, white, (x, -0.27, 0.07), r, extrude=0.004)
        d = tm.ring(f"Chart_Dot_{n}", 0.045, 0, -0.012, 0.012, tm.glow("Dot_Gold", "#ffd93d", 2.0), r, loc_=(x, -0.19, 0.05 + n / math.log(n) * K)); upright(d); dots.append(d)
    for i, o in enumerate(bars): tl.scale_up(o, tl.word("n10", "scattered") + i * 0.09, 0.3)
    for i, o in enumerate(dots): tl.scale_up(o, tl.word("n10", "n divided") + i * 0.08, 0.25)
    m_bar = ex_g.marker("bar", (0.42, -0.16, 0.05 + 19 * K)); m_dot = ex_g.marker("dot", (1.26, -0.2, 0.05 + 100 / math.log(100) * K))

    # ------------------------------------------------------------ Riemann: the zeros on a line
    ex_r = tl.exhibit("riemann", X["riemann"], E[5], year="Riemann", plinth=(2.8, 1.4, 0.4))
    r = ex_r.root
    tm.slab("Plane", (-1.05, 1.05), (0.0, 0.06), (0.2, 2.2), slate, r, bevel=0.03)
    grid = mat("Plane_Grid", "#44505e", 0.1, 0.6)
    for k in range(9):
        box(f"Plane_V_{k}", (-0.9 + k * 0.225 - 0.004, -0.9 + k * 0.225 + 0.004), (-0.006, 0.0), (0.3, 2.1), grid, r)
        box(f"Plane_H_{k}", (-0.9, 0.9), (-0.006, 0.0), (0.3 + k * 0.225 - 0.004, 0.3 + k * 0.225 + 0.004), grid, r)
    box("Plane_Axis_X", (-0.95, 0.95), (-0.01, 0.0), (0.52, 0.535), pale, r); box("Plane_Axis_Y", (-0.46, -0.445), (-0.01, 0.0), (0.28, 2.12), pale, r)
    line = box("Critical_Line", (0.21, 0.235), (-0.016, 0.0), (0.3, 2.1), tm.glow("Line_Era5", E[5], 2.2), r)
    zeros = [upright(tm.ring(f"Zero_{i}", 0.05, 0, -0.012, 0.012, tm.glow("Zero_Gold", "#ffd93d", 2.4), r, loc_=(0.2225, -0.03, z))) for i, z in enumerate((0.74, 0.98, 1.13, 1.33, 1.47, 1.66, 1.78, 1.98))]
    tl.scale_up(line, tl.word("n11", "hypothesis"), 0.5)
    for i, o in enumerate(zeros): tl.scale_up(o, tl.word("n11", "hypothesis") + 0.3 + i * 0.1, 0.25)
    m_line = ex_r.marker("line", (0.2225, -0.03, 1.9)); m_plane = ex_r.marker("plane", (-0.8, -0.03, 0.9))

    # ------------------------------------------------------------ the 1970s: fast tests, and the lock that needs them
    ex_l = tl.exhibit("lock", X["lock"], E[6], year="1976", plinth=(3.2, 1.4, 0.4))
    r = ex_l.root
    lock = empty("Lock", (0.75, 0, 0), r)
    upright(tm.ring("Lock_Shackle", 0.34, 0.25, -0.06, 0.06, steel, lock, loc_=(0, 0, 1.0)))
    tm.slab("Lock_Body", (-0.5, 0.5), (-0.17, 0.17), (0.1, 0.98), gold, lock, bevel=0.06)
    upright(tm.ring("Lock_Hole", 0.085, 0, 0, 0.02, dark, lock, loc_=(0, -0.17, 0.62))); box("Lock_Slot", (-0.03, 0.03), (-0.185, -0.17), (0.36, 0.6), dark, lock)
    coin = empty("Coin", (-0.85, -0.1, 0.75), r); face = upright(empty("Coin_Face", (0, 0, 0), coin))
    tm.ring("Coin_Disc", 0.3, 0, -0.022, 0.022, gold, face); tm.ring("Coin_Rim", 0.3, 0.26, -0.03, 0.03, steel, face)
    tm.slab("Coin_Stand", (-0.95, -0.75), (-0.2, 0.0), (0, 0.4), dark, r, bevel=0.02)
    spin_forever(coin, story.END, 150, axis=2)
    tl.scale_up(coin, tl.word("n12", "fast tests"), 0.4); tl.scale_up(lock, tl.word("n13", "public key"), 0.5)
    m_coin = ex_l.marker("coin", (-0.85, -0.12, 1.07)); m_lock = ex_l.marker("lock", (1.1, -0.2, 0.8))

    # ------------------------------------------------------------ 2002: the test everyone wanted
    ex_t = tl.exhibit("test", X["test"], E[7], year="2002", plinth=(2.8, 1.4, 0.4))
    r = ex_t.root
    tm.slab("Screen_Case", (-1.1, 1.1), (0.0, 0.14), (0.42, 1.9), pale, r, bevel=0.05)
    tm.slab("Screen_Glass", (-1.0, 1.0), (-0.015, 0.02), (0.52, 1.8), mat("Glass", "#0c1218", 0.2, 0.25), r, bevel=0.02)
    tm.slab("Screen_Neck", (-0.12, 0.12), (0.02, 0.14), (0.1, 0.44), dark, r, bevel=0.02); tm.slab("Screen_Foot", (-0.5, 0.5), (-0.18, 0.28), (0, 0.1), dark, r, bevel=0.03)
    ask = tm.text("Screen_Ask", "is n prime ?", 0.24, tm.glow("Ink_Era7", E[7], 1.4), (0, -0.03, 1.1), r, extrude=0.006)
    tm._show(ask, 1, True); tm._show(ask, F(story.at("n3-1.5")), False)
    yes = tm.text("Screen_Yes", "PRIME", 0.34, green, (0, -0.03, 1.38), r, extrude=0.008); tl.scale_up(yes, tl.word("n14", "found"), 0.4)
    for i, (words, cue) in enumerate((("fast", "It is fast"), ("no unproved assumption", "needs no"), ("never wrong", "never wrong"))):
        row = tm.text(f"Screen_Row_{i}", "+  " + words, 0.13, white, (0, -0.03, 1.06 - i * 0.2), r, extrude=0.005); tl.scale_up(row, tl.word("n14", cue), 0.35)
    m_screen = ex_t.marker("screen", (0.85, -0.04, 1.7))

    for ex, when in ((ex_e, "n3-0.55"), (ex_s, "n4-0.55"), (ex_f, "n7-0.55"), (ex_u, "n9-0.55"), (ex_g, "n10-0.55"), (ex_r, "n11-0.55"), (ex_l, "n12-0.55")):
        ex.reveal(when)

    # ------------------------------------------------------------ the one camera
    tl.stop(0, "n1.end", (X["test"], 0, 0.95), dist=7.0, yaw=-12, pitch=9, push=0.06, drift=5)
    tl.stop("n2+0.2", "n2.end-0.2", (X["test"] - 0.2, 0, 1.0), dist=7.6, yaw=14, pitch=11, push=0.05)
    tl.stop("n3+0.5", "n3.end+0.1", (0.4, 0.9, 1.25), dist=7.4, yaw=18, pitch=12)
    tl.stop("n4-0.1", "n4.end", (X["sieve"], 0, 1.15), dist=7.6, yaw=15, pitch=8)
    tl.stop("n5", "n6.end+0.1", (X["sieve"], 0, 1.2), dist=7.0, yaw=4, pitch=7, push=0.03)
    tl.stop("n7-0.1", "n7.end", (X["fermat"], 0, 0.95), dist=6.0, yaw=13, pitch=9)
    tl.stop("n8", "n8.end+0.1", (X["fermat"] + 0.3, 0, 0.85), dist=5.6, yaw=-8, pitch=9, push=0.03)
    tl.stop("n9-0.1", "n9.end+0.1", (X["euler"], 0, 0.7), dist=6.4, yaw=12, pitch=11)
    tl.stop("n10-0.1", "n10.end+0.1", (X["gauss"], 0, 0.85), dist=6.2, yaw=14, pitch=10)
    tl.stop("n11-0.1", "n11.end+0.1", (X["riemann"], 0, 1.2), dist=7.4, yaw=15, pitch=9)
    tl.stop("n12-0.1", "n13.end+0.1", (X["lock"], 0, 0.8), dist=6.4, yaw=12, pitch=10, push=0.05)
    tl.stop("n14-0.1", "n14.end+0.1", (X["test"], 0, 1.1), dist=5.8, yaw=12, pitch=9)
    tl.stop("n15+0.3", "n15.end", (X["gauss"] + 4, 0, 1.0), dist=30.0, yaw=-58, pitch=13, push=0.05)
    tl.stop("n16+0.3", "end", (X["test"], 0, 1.1), dist=7.5, yaw=-10, pitch=9, push=0.1, drift=6)

    # ------------------------------------------------------------ labels (every figure is in research.md)
    tl.stat("Is it prime?", 1.2, "n1.end", at=(-0.27, 0.14), sub="a question more than 2,000 years old", color=E[7])
    tl.stat("60 = 2 x 2 x 3 x 5", tl.word("n2", "Every number"), "n2.end", at=(0.0, 0.36), sub="every number is a product of primes, in one way only", color=E[7])

    tl.label("Euclid's Elements", m_book, tl.word("n3", "Euclid"), "n3.end", at=(-0.2, 0.06), sub="ancient Greece")
    tl.label("Infinitely many primes", m_row, tl.word("n3", "infinitely"), "n3.end", at=(0.16, 0.12), sub="2, 3, 5, 7, 11 ... without end")

    tl.stat("The sieve of Eratosthenes", tl.word("n4", "Eratosthenes"), "n4.end", at=(0.31, 0.12), sub="around 230 BC", color=E[1])
    tl.label("Keep 2, cross out its multiples", m_two, tl.word("n5", "two"), "n5.end", at=(-0.16, 0.12))
    tl.label("The numbers 1 to 100", m_board, "n5+0.3", "n5.end", at=(0.2, 0.05), sub="then 3, 5 and 7")
    tl.stat("25 primes below 100", tl.word("n6", "twenty five"), "n6.end+0.1", at=(0.31, 0.1), sub="what the sieve leaves", color=E[1])

    tl.stat("About 1,800 years of silence", tl.word("n7", "eighteen hundred"), tl.word("n7", "Until"), at=(0.0, 0.4), color=E[2])
    tl.label("Fermat's little theorem", m_law, tl.word("n7", "Take any prime"), "n7.end", at=(-0.12, 0.17), sub="n prime, a any number")
    tl.label("561: a Carmichael number", m_imp, tl.word("n8", "Five hundred"), "n8.end+0.1", at=(0.17, 0.2), sub="passes Fermat's test, but 561 = 3 x 11 x 17")
    tl.stat("Not a correct test", tl.word("n8", "not prime"), "n8.end+0.1", at=(-0.33, -0.22), sub="Carmichael, around 1900", color=E[2])

    tl.label("40 primes in a row", m_pegs, tl.word("n9", "first forty"), "n9.end+0.1", at=(-0.14, 0.2), sub="m = 0 to 39")
    tl.label("The 41st: 1,681 = 41 x 41", m_last, tl.word("n9", "forty first"), "n9.end+0.1", at=(0.1, 0.24), sub="not prime")

    tl.label("Primes counted up to n", m_bar, tl.word("n10", "scattered") + 0.8, "n10.end+0.1", at=(-0.22, 0.2), sub="25 of them up to 100")
    tl.label("n / log n", m_dot, tl.word("n10", "n divided"), "n10.end+0.1", at=(0.16, 0.12), sub="the guess of Gauss and Legendre")

    tl.label("The zeros lie on one line?", m_line, tl.word("n11", "hypothesis"), "n11.end+0.1", at=(0.2, 0.08), sub="the Riemann hypothesis: still unproved")
    tl.label("The zeta function", m_plane, tl.word("n11", "mysterious"), "n11.end+0.1", at=(-0.2, 0.1), sub="drawn as an illustration")
    tl.stat("Proved in 1896", tl.word("n11", "eighteen ninety"), "n11.end+0.1", at=(-0.27, -0.2), sub="Hadamard and de la Vallee Poussin: primes below n approach n / log n", color=E[5])

    tl.stat("Fast = steps grow with the number of digits", "n12+1.4", tl.word("n12", "Others"), at=(0.0, 0.4), sub="Miller's test: correct if a form of the Riemann hypothesis holds", color=E[6])
    tl.label("Tests that toss coins", m_coin, tl.word("n12", "Others"), "n13.end", at=(-0.17, 0.2), sub="Solovay and Strassen; Rabin")
    tl.label("Public key cryptography", m_lock, tl.word("n13", "public key"), "n13.end+0.1", at=(0.17, 0.2), sub="RSA needs very large primes")

    tl.label("Agrawal, Kayal, Saxena", m_screen, tl.word("n14", "Agrawal"), "n14.end+0.1", at=(0.17, 0.1), sub="2002")
    tl.stat("Still open", "n15+0.4", "n15.end", at=(0.0, 0.4), sub="questions nobody has answered", color=E[0])
    tl.stat("Every even number = prime + prime?", tl.word("n15", "every even"), "n15.end", at=(-0.22, 0.16), sub="Goldbach's conjecture, 1742")
    tl.stat("Infinitely many twin primes?", tl.word("n15", "twin"), "n15.end", at=(0.24, 0.16), sub="pairs such as 11 and 13")
    tl.stat("The long hunt for primes", "n16+0.6", "end", at=(0.0, 0.38), sub="after the lecture 'A History of Primes' by Manindra Agrawal", color=E[7])
    tl.build()
