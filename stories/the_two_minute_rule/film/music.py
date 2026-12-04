"""The soundtrack: a loop for each mood of the film, a pop on every label and caption, and small effects where the pictures
have one. Every time is a cue from cues.py or a line start, the same ones video.py draws with. Writes music.wav; story-forge
mixes it under the voice. Nobody can hear it from the command line: play the film to judge it."""
import numpy as np
from audio import Track
from sfkit import DUR, line
import cues as C

tr = Track(DUR)

# ---- one loop per mood ----
tr.loop(0, line(3), bpm=76, mel=[330, 0, 311, 0, 294, 0, 262, 0], bass=[82, 82, 78, 73], vm=.016, w="tri")                    # stuck: a slow shrug
tr.loop(line(3), line(6), bpm=64, mel=[196, 0, 185, 0, 175, 0, 0, 165], bass=[65, 62, 58, 55], vm=.018, vb=.05, w="tri")      # heavy: the mountain
tr.loop(line(6), line(9), bpm=104, mel=[523, 659, 784, 0, 659, 784, 1047, 0], bass=[131, 131, 175, 196], drum=.02)            # the idea
tr.loop(line(9), line(12), bpm=112, mel=[392, 0, 523, 0, 587, 523, 659, 0], bass=[98, 98, 131, 147], drum=.03)                # trying it
tr.loop(line(12), line(17), bpm=126, mel=[523, 587, 659, 784, 659, 587, 523, 659], bass=[131, 131, 165, 196], drum=.04)       # momentum
tr.loop(line(17), DUR, bpm=108, mel=[523, 659, 784, 1047, 784, 659, 880, 784], bass=[131, 165, 175, 196], vm=.022, drum=.035) # hopeful

# ---- a pop on every label and caption ----
for t in C.POPS: tr.pop(t)

# ---- effects ----
def ticks(a, b, every=.25, f=1500, vol=.02):                    # a timer ticking
    for t in np.arange(a, b, every): tr.tone(t, f, f, .03, vol, "sq", 40)

for t in np.arange(.5, C.WEEKS, (C.WEEKS - .5) / 21): tr.tone(t, 170, 120, .05, .025, "sq", 20)      # 21 days crossed off
tr.tone(C.LATER, 300, 180, .5, .04, "tri", 4)                                                         # the imp's "later": a sag
tr.thud(C.MONSTER); tr.noise(C.MONSTER, .5, .05, 6)                                                   # the mountain opens its eyes
for t in np.arange(C.GROWS, C.GROWS + 1.7, .28): tr.thud(t)                                           # ... and grows
tr.tone(C.GROWS, 70, 150, 1.7, .05, "tri", .5)
tr.tone(line(6) + .4, 300, 900, .18, .05, "sin", 6)                                                   # Tick lands
for i, f in enumerate((523, 659, 784, 1047)): tr.tone(C.RULE + i * .09, f, f, .14, .04)               # the rule: a little fanfare
ticks(line(7), C.NOW + .4); tr.tone(C.NOW + .4, 1047, 1568, .2, .05, "sin", 8)                        # twenty seconds, sent
ticks(C.JUST9, line(10) - .2)
tr.tone(C.JUST9 + .2, 400, 900, C.SHOES - C.JUST9, .03, "sin", 2)                                     # the shoes hop over
tr.tone(C.OPEN, 660, 990, .15, .04, "sin", 8)                                                         # the screen wakes
for k in range(14): tr.noise(C.TYPE + k / 9, .03, .035, 60)                                           # typing: fourteen keys
tr.noise(C.WASH - .3, C.DISH - C.WASH + .3, .012, 1)                                                  # the tap
tr.tone(C.DISH, 1760, 1760, .5, .04, "sin", 6); tr.tone(C.DISH + .08, 2637, 2637, .5, .03, "sin", 6)  # a clean plate
tr.noise(C.MOTION, line(14) - C.MOTION - .3, .02, .6); tr.tone(C.MOTION, 60, 110, 2.2, .05, "tri", .8)  # the boulder rolls
for t in np.arange(line(14) + .2, line(15) - .2, 2 / 9): tr.noise(t, .04, .03, 50)                    # footsteps on the street
for k in range(int((line(16) - line(15)) * 5)): tr.noise(line(15) + k / 5, .03, .02, 60)              # more typing
for k in range(6):                                                                                    # six plates, one after another, climbing
    tr.tone(line(16) + (k + 1) * (C.EMPTY - line(16)) / 6, 1320 + k * 110, 1320 + k * 110, .3, .03, "sin", 9)
for i, t in enumerate(C.SHRINK): tr.tone(t, 620 - i * 90, 240 - i * 30, .28, .05, "tri", 5)           # the monster, a size smaller each time
ticks(C.BEGIN, DUR - 1.2, every=.25, vol=.025)                                                        # your two minutes, running
for i, f in enumerate((523, 659, 784, 1047, 1319)): tr.tone(C.BEGIN + i * .1, f, f, .3, .045)         # begin

tr.save("music.wav")
