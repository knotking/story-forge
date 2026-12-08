"""The sound bed: a dark drone per chapter, a slow pulse under the two crisis stretches, hits on the slams and soft bells on the
moments of invention, at the same narration times as the shots. Writes music.wav. Nobody can hear it from the command line."""
from bed import Bed
from sfkit import DUR
from kit import S, E, Wd

b = Bed(DUR)
cards = [S(i) - 2.0 for i in ("p1", "i1", "s1", "x1", "t1", "m1", "o1")]
c1, c2, c3, c4, c5, c6, c7 = cards
b.drone(0, c1, root=49, mood="tense", vol=.5)                              # October 1986
b.drone(c1, c2, root=55, mood="cold", vol=.42)                             # the problem
b.drone(c2, c3, root=65.4, mood="wonder", vol=.42)                         # the invention
b.drone(c3, c4, root=55, mood="dark", vol=.42)                             # the struggle
b.drone(c4, S("x4"), root=46.2, mood="tense", vol=.5)                      # the collapse
b.drone(S("x4"), c5, root=55, mood="hope", vol=.42)                        # the fix
b.drone(c5, c6, root=61.7, mood="warm", vol=.4)                            # the iterations
b.drone(c6, c7, root=65.4, mood="hope", vol=.42)                           # the impact
b.drone(c7, S("e1"), root=51.9, mood="cold", vol=.42)                      # still open
b.drone(S("e1"), DUR, root=55, mood="wonder", vol=.45)
b.pulse(S("c2"), S("c4"), bpm=64, root=49, vol=.2); b.pulse(S("x1"), S("x4"), bpm=66, root=46.2, vol=.22)
b.rain(S("x1"), S("x2"), .14); b.hum(S("c2"), S("c3"), 60, .08)
for t, v in ((.45, .8), (Wd("c2", "40"), .7), (Wd("c3", "tcp") - .2, .6), (E("c4") + .7, .8), (S("i1") + .35, .6), (S("i2") + .3, .5), (Wd("s1", "two") - .3, .5), (S("s7") + .3, .6),
             (S("s12") + .3, .7), (Wd("s12", "switched") - .2, .6), (S("x1") + .35, .8), (S("x4") + .35, .6), (Wd("x6", "lost") - .2, .6), (Wd("t6", "after") - .5, .7), (Wd("o1", "one") - .2, .5),
             (Wd("o2", "expect") - .2, .5), (Wd("o5", "changes") - .2, .6)):
    b.impact(t, v)
for t in cards: b.impact(t + .1, .4)
for t in (Wd("i2", "published"), Wd("s10", "published")): b.door(t, .5)                              # rubber stamps
for t, hz in ((Wd("i3", "tcp") - .3, 392), (S("s11") + 4.3, 523), (Wd("x5", "speed"), 440), (S("e2"), 220), (E("e2") + 1.6, 146.8)): b.bell(t, hz, .25, 4)
b.swell(S("x5") - 1.2, 1.2, .3); b.riser(S("x5"), Wd("x6", "lost"), 110, 220, .14); b.swell(S("e1") - 1.4, 1.4, .3)
b.save("music.wav")
