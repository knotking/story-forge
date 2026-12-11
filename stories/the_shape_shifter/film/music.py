"""The sound bed: a dark drone per chapter, a slow pulse under the hacking and the open problems, hits on the slams and stamps, soft
bells where the defence scores, at the same narration times as the shots. Writes music.wav. Nobody can hear it from the command line."""
from bed import Bed
from sfkit import DUR
from kit import S, E, Wd

b = Bed(DUR)
cards = [S(i) - 2.0 for i in ("a2", "b1", "f2", "h2", "i2", "w1", "n1", "o1", "g1")]
c1, c2, c3, c4, c5, c6, c7, c8, c9 = cards
b.drone(0, S("c1") - .4, root=55, mood="wonder", vol=.45)                   # the title
b.drone(S("c1") - .4, c1, root=49, mood="tense", vol=.45)                   # the cold open
b.drone(c1, c2, root=55, mood="warm", vol=.4)                               # a filter is born
b.drone(c2, c3, root=61.7, mood="wonder", vol=.4)                           # it learns to write
b.drone(c3, c4, root=46.2, mood="dark", vol=.44)                            # a voice and a face
b.drone(c4, c5, root=49, mood="tense", vol=.46)                             # it learns to hack
b.drone(c5, c6, root=46.2, mood="dark", vol=.44)                            # its own kind
b.drone(c6, c7, root=55, mood="warm", vol=.38)                              # who is in the room
b.drone(c7, c8, root=55, mood="cold", vol=.4)                               # how big
b.drone(c8, c9, root=49, mood="tense", vol=.42)                             # the open problems
b.drone(c9, S("e1") - .3, root=65.4, mood="hope", vol=.42)                  # what the gaps suggest
b.drone(S("e1") - .3, DUR, root=55, mood="wonder", vol=.45)
b.pulse(S("h5"), S("i2") - 2.0, bpm=64, root=49, vol=.16); b.pulse(S("o2"), E("o8"), bpm=60, root=49, vol=.14)
for t, v in ((.1, .7), (Wd("c2", "twentyfive") - .15, .8), (Wd("c3", "fake") - .1, .8), (S("a4") + .2, .6), (Wd("b2", "wormgpt") + .5, .5), (Wd("f2", "sent") - .15, .8), (Wd("f2", "cloned") - .2, .5),
             (Wd("h2", "first") - .1, .5), (Wd("h3", "fiftyfour") - .2, .6), (Wd("h3", "eighteen") - .2, .6), (Wd("h5", "outside") + .2, .7), (Wd("h7", "first") + .2, .5), (Wd("h8", "no") - .2, .7),
             (Wd("i3", "two") - .15, .8), (Wd("i4", "reported"), .5), (Wd("n2", "almost") - .1, .8), (Wd("n2", "eight") - .3, .6), (Wd("n3", "sponsored") - .1, .5), (Wd("n5", "projection") - .15, .7),
             (Wd("g1", "opinion") - .15, .8)):
    b.impact(t, v)
for t in cards: b.impact(t + .1, .4)
for i in ("o2", "o3", "o4", "o5", "o6", "o7", "o8"): b.impact(S(i) - .1, .45)
for t in (Wd("a2", "learned"), Wd("a4", "patched"), Wd("h2", "found"), Wd("h7", "defenders"), Wd("i5", "fixed") - .1): b.bell(t, 523, .22, 3)
for i, hz in (("g2", 392), ("g3", 440), ("g4", 494), ("g5", 523), ("g6", 587)): b.bell(S(i), hz, .22, 3)
b.bell(Wd("e2", "which") - .2, 392, .25, 4); b.bell(E("e2") + 1.0, 196, .25, 4)
b.riser(S("h8"), Wd("h8", "no") - .2, 110, 220, .12); b.swell(S("e1") - 1.4, 1.4, .3)
b.save("music.wav")
