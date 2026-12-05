"""How to Spot a Prime: the paper "PRIMES is in P" in simple words, on eight boards. Every time comes from the narration."""
from wb import *
from sfkit import line, word, DUR
import icons
from cast import *


def at(w, line_no=None, shift=0.0, nth=0):
    return word(w, nth, line_no) + shift


# ================================================= board 1: what a prime is, and why we care (lines 0-2)
b1 = Board(seed=1)
t = b1.text("Is it prime?", (960, 170), 104, align="c", at=0.3, dur=1.4)
b1.underline(t, color=RED, dur=.25)
b1.text("7", (360, 560), 230, color=GREEN, align="c", at=at("seven", 1, -.5), dur=.5)
b1.text("only 1 × 7", (360, 660), 58, align="c", dur=.7)
b1.put(icons.check, (600, 480), 110, dur=.3)
b1.text("6 = 2 × 3", (1330, 520), 120, align="c", at=at("six", 1, -.1), dur=1.1)
b1.put(icons.cross_mark, (1700, 470), 110, at=at("two", 1), dur=.3)
b1.text("not prime", (1330, 620), 58, color=RED, align="c", dur=.6)
b1.put(icons.lock, (330, 880), 190, at=at("codes", 2, -.2), dur=.9)
b1.text("needs HUGE primes", (470, 900), 62, at=at("huge", 2, -.2), dur=1.0)
f = b1.text("fast + certain", (1420, 900), 76, color=BLUE, align="c", at=at("fast", 2, -.2), dur=.9)
b1.highlight(f, dur=.3)

# ================================================= board 2: the oldest test (lines 3-4)
b2 = Board(start=b1.wipe(at=line(3) - .95), seed=2)
b2.text("97 ?", (330, 250), 150, align="c", at=line(3) + .1, dur=.8)
for i, n in enumerate((2, 3, 4, 5)):
    b2.text(f"97 / {n}", (170, 400 + i * 95), 64, **({"at": at("dividing", 3, -.1)} if i == 0 else {}), dur=.45)
    b2.text("✗", (430, 400 + i * 95), 64, color=RED, dur=.15)
b2.text("...", (170, 770), 64, dur=.2)
r = b2.text("stop at 9", (170, 880), 66, color=BLUE, at=at("root", 3, -.3), dur=.6)
b2.underline(r, color=BLUE, dur=.2)
b2.put(icons.book, (900, 300), 220, at=at("greeks", 4, -.3), dur=.9)
b2.text("Greeks, 240 BC", (900, 470), 56, align="c", dur=.8)
b2.text("8104...5731", (1400, 640), 84, align="c", at=at("hundreds", 4, -.3), dur=1.0)
b2.brace((1100, 680), (1700, 680), depth=26, color=BLUE, dur=.3)
b2.text("hundreds of digits", (1400, 770), 52, color=BLUE, align="c", dur=.7)
b2.put(icons.clock, (1100, 930), 150, at=at("far", 4, -.2), dur=.6)
slow = b2.text("far too slow", (1220, 955), 76, color=RED, dur=.7)

# ================================================= board 3: Fermat's shortcut and the impostors (lines 5-6)
b3 = Board(start=line(5) - .72, enter="slide", seed=3)
t = b3.text("Fermat's shortcut", (960, 170), 96, align="c", dur=1.3)
b3.underline(t, color=BLUE, dur=.25)
b3.put(icons.lightning, (300, 480), 220, at=at("quick", 5, -.2), dur=.6)
b3.text("very quick", (300, 660), 60, align="c", dur=.6)
b3.text("every prime", (760, 470), 70, color=GREEN, at=at("every", 5, -.1), dur=.7)
b3.put(icons.check, (1260, 445), 110, dur=.3)
b3.put(mask, (1380, 760), 260, at=at("not", 6, -.3), dur=.7)
b3.text("561 = 3 × 11 × 17", (760, 740), 66, align="c", dur=.9)
b3.text("passes too!", (760, 830), 62, color=RED, align="c", dur=.6)
imp = b3.text("impostor", (1380, 960), 70, color=RED, align="c", at=at("impostors", 6, -.2), dur=.6)
b3.box(imp, color=RED, dur=.35)

# ================================================= board 4: fast, sure, no luck (lines 7-8)
b4 = Board(start=b3.wipe(at=line(7) - .95), seed=4)
b4.put(icons.dice, (420, 330), 230, at=at("tossing", 7, -.2), dur=.8)
b4.text("needs luck", (420, 500), 62, align="c", dur=.6)
b4.put(icons.question, (1400, 330), 230, at=at("guess", 7, -.3), dur=.5)
b4.text("an unproved guess", (1400, 500), 62, align="c", dur=.9)
for i, (w, k) in enumerate((("fast", "fast"), ("sure", "sure"), ("no luck", "luck"))):
    x = 420 + i * 500
    b4.text(w, (x, 760), 92, color=BLUE, align="c", at=at(k, 8, -.15), dur=.5)
    b4.put(icons.check, (x, 860), 90, dur=.2)
q = b4.text("all three?", (960, 1010), 80, color=RED, align="c", at=at("nobody", 8, -.1), dur=.7)

# ================================================= board 5: 2002 (line 9)
b5 = Board(start=line(9) - .72, enter="slide", seed=5)
t = b5.text("2002", (960, 210), 150, color=RED, align="c", dur=.9)
b5.text("IIT Kanpur, India", (960, 320), 62, align="c", at=at("kanpur", 9, -.2), dur=1.0)
for i, n in enumerate(("Agrawal", "Kayal", "Saxena")):
    x = 420 + i * 540
    b5.put(icons.person, (x, 620), 300, at=at(n, 9, -.5 + i * .15), dur=.7, pose=("wave", "cheer", "point")[i], shirt=(HI_BLUE, HI_GREEN, HI_ORANGE)[i])
    b5.text(n, (x, 880), 70, align="c", dur=.45)

# ================================================= board 6: the idea (lines 10-12)
b6 = Board(start=b5.wipe(at=line(10) - .95), seed=6)
b6.text("numbers", (420, 190), 76, align="c", at=line(10) + .2, dur=.6)
b6.arrow((640, 170), (900, 170), color=BLUE, at=at("formula", 10, -.3), dur=.3)
b6.text("a formula with", (1240, 190), 76, align="c", dur=.9)
b6.text("X", (1640, 205), 130, color=RED, align="c", at=at("letter", 10, -.2), dur=.35)
b6.text("(X + 1)", (400, 480), 110, align="c", at=at("multiply", 11), dur=1.1)
b6.text("5", (610, 420), 66, color=BLUE, align="c", dur=.2)
b6.text("=", (800, 475), 100, align="c", dur=.2)
xs = (960, 1110, 1270, 1450, 1620, 1760); vals = ("1", "5", "10", "10", "5", "1"); cue = (("one", 1), ("five", 1), ("ten", 0), ("ten", 1), ("five", 2), ("one", 2))
nums = [b6.text(v, (x, 480), 104, align="c", at=word(w, n, 11) - .12, dur=.28) for x, v, (w, n) in zip(xs, vals, cue)]
b6.ring((nums[1].x0, nums[1].y0, nums[4].x1, nums[4].y1), color=GREEN, at=at("middle", 12, -.2), dur=.7, pad=26)
b6.text("all divide by 5", (1360, 690), 70, color=GREEN, align="c", at=at("divide", 12, -.2), dur=.9)
b6.put(icons.check, (1720, 665), 100, dur=.25)
o = b6.text("primes, and ONLY primes", (960, 920), 88, align="c", at=at("primes", 12, -.2), dur=1.5)
b6.highlight(o, dur=.35)

# ================================================= board 7: four is caught; fold the formula (lines 13-14)
b7 = Board(start=line(13) - .72, enter="slide", seed=7)
b7.text("(X + 1)", (340, 230), 100, align="c", dur=.9)
b7.text("4", (535, 175), 60, color=BLUE, align="c", dur=.15)
b7.text("=", (700, 225), 92, align="c", dur=.2)
xs = (860, 1040, 1220, 1400, 1580); vals = ("1", "4", "6", "4", "1"); cue = (("one", 0), ("four", 1), ("six", 0), ("four", 2), ("one", 1))
n7 = [b7.text(v, (x, 230), 100, align="c", at=word(w, n, 13) - .12, dur=.26, color=RED if v == "6" else None) for x, v, (w, n) in zip(xs, vals, cue)]
b7.ring(n7[2], color=RED, at=at("six", 13, -.1, 1), dur=.4)
b7.text("6 / 4", (1220, 400), 62, color=RED, align="c", dur=.4)
b7.text("✗", (1340, 400), 66, color=RED, dur=.15)
c = b7.text("caught!", (1700, 400), 70, color=RED, align="c", at=at("caught", 13, -.2), dur=.5)
b7.zigzag((140, 640), (1780, 640), at=at("formula", 14, -.4), dur=1.0) if hasattr(b7, "zigzag") else b7.line((140, 640), (1780, 640), at=at("formula", 14, -.4), dur=1.0)
b7.text("far too long", (960, 740), 60, color=RED, align="c", at=at("long", 14, -.3), dur=.6)
b7.arrow((500, 800), (500, 900), color=BLUE, at=at("fold", 14, -.3), dur=.25)
s = b7.text("a short one", (500, 990), 70, color=BLUE, align="c", dur=.6)
b7.box(s, color=BLUE, dur=.35)
b7.text("check × a few", (1240, 990), 70, align="c", at=at("check", 14, -.2), dur=.7)
for i in range(3): b7.put(icons.check, (1560 + i * 90, 965), 80, dur=.15)

# ================================================= board 8: the answer (lines 15-16)
b8 = Board(start=b7.wipe(at=line(15) - .95), seed=8)
b8.put(mask, (330, 300), 240, at=line(15) + .1, dur=.8)
b8.cross((200, 180, 460, 420), at=at("impostor", 15), dur=.4, width=8)
b8.text("no impostor passes", (1100, 320), 80, color=RED, align="c", at=at("pass", 15, -.3), dur=1.1)
b8.put(icons.monitor, (330, 660), 260, at=at("computer", 16, -.3), dur=.9)
b8.text("prime?", (700, 620), 70, at=at("prime", 16, -.3), dur=.5)
b8.text("quick", (700, 730), 70, color=BLUE, at=at("quickly", 16, -.2), dur=.4)
b8.put(icons.check, (930, 705), 80, dur=.15)
b8.text("certain", (1100, 730), 70, color=BLUE, at=at("certainty", 16, -.3), dur=.5)
b8.put(icons.check, (1400, 705), 80, dur=.15)
p = b8.text("PRIMES is in P", (1060, 950), 130, align="c", at=at("primes", 16, -.3), dur=1.6)
b8.highlight(p, dur=.4)
b8.box(p, color=RED, dur=.6, pad=30)

BOARDS = [b1, b2, b3, b4, b5, b6, b7, b8]

if __name__ == "__main__":
    run_film(BOARDS, cast=sheet)
