"""The sound bed: a low drone per chapter, a slow pulse under the stumble and the gap, soft hits on the big figures and soft bells on
the moments that work, at the same narration times as the shots. Writes music.wav. Nobody can hear it from the command line."""
from bed import Bed
from sfkit import DUR
from kit import S, E, Wd

b = Bed(DUR)
cards = [S(i) - 2.6 for i in ("b1", "t2", "s1", "l1", "w1", "o2")]
c1, c2, c3, c4, c5, c6 = cards
b.drone(0, c1, root=49, mood="tense", vol=.5)                              # the first step
b.drone(c1, c2, root=65.4, mood="warm", vol=.4)                            # build
b.drone(c2, c3, root=55, mood="wonder", vol=.42)                           # train
b.drone(c3, S("r1"), root=46.2, mood="cold", vol=.45)                      # sim to real
b.drone(S("r1"), c4, root=55, mood="hope", vol=.42)                        # why it stumbled, and the fix
b.drone(c4, c5, root=61.7, mood="warm", vol=.4)                            # LeRobot
b.drone(c5, c6, root=65.4, mood="hope", vol=.42)                           # deployment
b.drone(c6, S("e1"), root=51.9, mood="dark", vol=.42)                      # still open
b.drone(S("e1"), DUR, root=55, mood="wonder", vol=.45)
b.pulse(0, S("c3"), bpm=62, root=49, vol=.2); b.pulse(S("s1"), S("s4"), bpm=62, root=46.2, vol=.2)
b.hum(S("c3"), S("c4"), 60, .07); b.hum(Wd("t5", "so"), S("t7"), 60, .07); b.wind(S("d2"), S("u1") - .5, .16)
for t, v in ((Wd("c2", "stumbles") + .1, .9), (E("c4") + 1.1, .7), (Wd("b6", "under"), .4), (Wd("b9", "sixteen"), .4), (Wd("t5", "so") - .25, .6), (Wd("t6", "under"), .5),
             (Wd("t9", "more"), .5), (Wd("s3", "fail"), .8), (Wd("s3", "sim") - .4, .6), (S("s4"), .5), (Wd("h3", "sixty"), .5), (Wd("h3", "twenty", 1), .5), (S("r1") + .9, .7),
             (Wd("l6", "almost"), .5), (Wd("w4", "more"), .5), (Wd("o4", "not"), .5)):
    b.impact(t, v)
for t in cards: b.impact(t + .1, .35)
for t, hz in ((Wd("r3", "it"), 523), (Wd("l4", "run"), 440), (S("w1"), 392), (S("e2"), 220), (E("e2") + 1.8, 146.8)): b.bell(t, hz, .25, 4)
b.swell(S("e1") - 1.4, 1.4, .3); b.riser(S("r3"), Wd("r3", "it"), 110, 220, .14)
b.save("music.wav")
