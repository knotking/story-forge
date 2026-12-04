"""The film: a few boards, each drawn in step with the narration. Times come from the narration, never typed in by hand."""
from wb import *                            # Board, the colours, run_film, measure ... (read the top of the skill's scripts/wb.py)
from sfkit import line, word, DUR           # line(i): when line i starts; word("idea"): when that word is spoken
import icons
from cast import *

# One hand draws everything, so write each board in the order it is drawn: `at=` waits for a word, no `at` follows straight on.

# ---- board 1: lines 0 to 2 ----
b1 = Board()
b1.put(icons.person, (330, 620), 380, at=line(0) + .1, dur=1.2, pose="think")
t = b1.text("A blank board", (960, 170), 92, align="c", at=word("starts"), dur=1.1)
b1.underline(t, color=RED, dur=.3)
b1.put(icons.bulb, (800, 560), 250, at=word("idea"), dur=1.1)                       # drawn on the word that names it
idea = b1.text("one idea", (800, 790), 56, align="c", at=word("word"), dur=.6)
b1.highlight(idea, dur=.3)
b1.arrow((980, 560), (1260, 560), at=word("arrow"), dur=.4, color=BLUE, bend=.15)
b1.put(icons.gear, (1450, 560), 240, at=word("next"), dur=.75)
b1.text("the next", (1450, 790), 56, align="c", dur=.4)
b1.box((640, 400, 1620, 830), color=RED, at=word("picture"), dur=.8, pad=30)

# ---- board 2: line 3, after an eraser sweep in the pause ----
b2 = Board(start=b1.wipe(at=line(3) - 1.0))
b2.put(icons.person, (520, 600), 420, dur=.8, pose="cheer", shirt=HI_BLUE)
b2.bubble(820, 300, 1560, 520, tail=(690, 430), at=word("yours"), dur=.6)
b2.text("What should", (1190, 390), 62, align="c", dur=.55)
b2.text("it explain?", (1190, 472), 62, align="c", color=RED, dur=.55)
b2.put(easel, (1300, 760), 300, at=word("marker"), dur=1.2)

BOARDS = [b1, b2]

if __name__ == "__main__":
    run_film(BOARDS, cast=sheet)
