"""The sound bed: a dark drone per chapter, a slow pulse under the machine age and the quantum threat, hits on the slams and stamps,
soft bells on the moments of invention, at the same narration times as the shots. Writes music.wav. Nobody can hear it from the
command line."""
from bed import Bed
from sfkit import DUR
from kit import S, E, Wd

b = Bed(DUR)
cards = [S(i) - 2.0 for i in ("a1", "b1", "m1", "s2", "k1", "h2", "pw2", "q1")]
c1, c2, c3, c4, c5, c6, c7, c8 = cards
tt = Wd("c3", "this") - .2
b.drone(0, tt, root=49, mood="tense", vol=.45)                              # the cold open
b.drone(tt, c1, root=55, mood="wonder", vol=.45)                            # the title
b.drone(c1, c2, root=55, mood="warm", vol=.42)                              # the ancient world
b.drone(c2, c3, root=61.7, mood="wonder", vol=.4)                           # the code-breakers
b.drone(c3, c4, root=46.2, mood="tense", vol=.48)                           # the machine
b.drone(c4, c5, root=55, mood="cold", vol=.4)                               # the mathematics
b.drone(c5, S("k3"), root=49, mood="dark", vol=.42)                         # the old problem
b.drone(S("k3"), c6, root=65.4, mood="hope", vol=.42)                       # the trick
b.drone(c6, c7, root=61.7, mood="warm", vol=.4)                             # everywhere
b.drone(c7, c8, root=55, mood="wonder", vol=.4)                             # the cousins
b.drone(c8, S("q3"), root=46.2, mood="tense", vol=.46)                      # the quantum threat
b.drone(S("q3"), S("e1"), root=55, mood="hope", vol=.42)
b.drone(S("e1"), DUR, root=55, mood="wonder", vol=.45)
b.pulse(S("m1"), S("m4"), bpm=64, root=46.2, vol=.18); b.pulse(S("q1"), S("q3"), bpm=62, root=46.2, vol=.18)
b.tick(S("m2") + .5, E("m2"), rate=1.0, vol=.2); b.hum(S("m5"), E("m5"), 60, .07)
for t, v in ((Wd("c2", "two") - .15, .7), (tt, .8), (Wd("a2", "historians"), .5), (Wd("v2", "1553") + .2, .5), (Wd("v4", "1863") - .2, .6), (Wd("m1", "enigma") - .2, .7), (S("m3") + .35, .6),
             (S("s2") + .35, .6), (S("d1") + .35, .6), (Wd("d2", "56", 1) - .2, .7), (S("d3"), .6), (S("k2") + .35, .6), (Wd("k6", "rsa") - .2, .7), (Wd("k8", "reveal"), .6), (S("g1") + .35, .5),
             (Wd("pw2", "not") - .1, .6), (Wd("cc1", "not") - .1, .6), (S("q1") + .35, .6), (Wd("q1", "break") - .15, .9), (S("q3") + .35, .6)):
    b.impact(t, v)
for t in cards: b.impact(t + .1, .4)
for t in (Wd("d1", "published"), Wd("k2", "published"), Wd("k7", "lock") - .1, Wd("k7", "unlocks") - .1): b.door(t, .45)   # stamps, and the lock
for t, hz in ((Wd("a4", "nonsense"), 392), (Wd("b2", "probably"), 440), (Wd("s2", "perfect"), 523), (Wd("k5", "same"), 523), (Wd("sg2", "genuine"), 587), (Wd("q3", "published"), 440),
              (Wd("e1", "one"), 392), (S("e2"), 523), (E("e2") + 1.5, 196)):
    b.bell(t, hz, .25, 4)
b.swell(S("k5") - 1.0, 1.2, .3); b.riser(S("q1"), Wd("q1", "break") - .15, 110, 220, .14); b.swell(S("e1") - 1.4, 1.4, .3)
b.save("music.wav")
