"""Every moment the pictures and the soundtrack share: when a label, a caption or a gag fires, as a name.

Each is taken from the narration with word() or line(), so it moves when the script changes. video.py draws on them and
music.py plays a pop on every one in POPS, which keeps the two in step without a second list of times."""
from sfkit import line, word

POPS = []                                     # every label and caption time, in the order they are defined


def cue(t):
    POPS.append(round(t, 2)); return t


# 1 the hook (line 0)
THING = cue(word("thing", line_no=0)); WEEKS = cue(word("weeks")); ONLY2 = cue(word("two", line_no=0))
# 2 the pile (line 1)
PILE = cue(word("pile", line_no=1)); RUN = cue(word("run", line_no=1)); REPORT = cue(word("report", line_no=1))
DISHES = cue(word("dishes")); CITY = cue(word("civilization"))
# 3 later (line 2)
IMP = cue(line(2) + .3); LATER = cue(word("later"))
# 4 inside the head (line 3)
HEAD = cue(line(3) + .3); NEVER = cue(word("never")); STEP = cue(word("first", line_no=3))
# 5 the mountain (lines 4 and 5)
MOUNTAIN = cue(word("mountain")); MONSTER = cue(word("monster", line_no=4)); BACK = word("back"); GROWS = cue(word("grows"))
# 6 the rule (lines 6 and 7)
RULE = cue(word("twominute")); LESS = cue(word("less")); NOW = cue(word("now", line_no=7))
# 7 the first two minutes (line 8)
BIGGER = cue(word("bigger")); ONLY = cue(word("only", line_no=8)); FIRST = cue(word("first", line_no=8))
# 8 shoes (line 9)
RUN9 = cue(word("run", line_no=9)); JUST9 = cue(word("just", line_no=9)); SHOES = cue(word("shoes", line_no=9))
# 9 the document (line 10)
REPORT10 = cue(word("report", line_no=10)); JUST10 = word("just", line_no=10); OPEN = cue(word("open")); TYPE = word("type"); SENTENCE = cue(word("sentence", line_no=10))
# 10 one dish (line 11)
KITCHEN = cue(word("kitchen")); JUST11 = word("just", line_no=11); WASH = word("wash"); DISH = cue(word("dish", line_no=11) + .35)
# 11 the effort graph (line 12)
SMALL = cue(word("small")); STARTING = cue(word("starting")); EASY = cue(line(12 + 1) - .9)
# 12 rest and motion (line 13)
REST = cue(word("rest")); MOTION = cue(word("motion")); MOVING = cue(word("moving"))
# 13 the street (line 14)
SHOES14 = cue(word("shoes", line_no=14)); STREET = cue(word("street"))
# 14 the montage (lines 15 and 16)
PARAGRAPH = cue(word("paragraph")); EMPTY = cue(word("empty") + .3)          # a beat late, when the last plate lands
# 15 the monster shrinks (lines 17 and 18): one step smaller on each of these
SHRINK = [cue(line(17) + .3), cue(word("start", line_no=17)), cue(word("monster", line_no=17)), cue(word("smaller"))]
FINISH = cue(word("finish"))
# 16 begin (line 19)
PICK = cue(word("one", line_no=19)); TIMER = cue(word("timer")); BEGIN = cue(word("begin"))
