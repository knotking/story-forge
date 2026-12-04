"""The sound bed: a dark documentary drone per chapter, a slow pulse under the crisis, and hits on the slams and stamps, at the same
narration times as the shots. Writes music.wav. Nobody can hear it from the command line."""
from bed import Bed
from sfkit import DUR
from kit import S, E, Wd

b = Bed(DUR)
c1, c2, c3, c4, c5 = S("f2") - 1.7, E("d3"), E("c3") + 1.2, E("a7") + 1.4, E("k14") + .55
b.drone(0, S("hook2"), root=55, mood="dark", vol=.5)                       # the booth, the number
b.drone(S("hook2"), c1, root=51.9, mood="tense", vol=.55)                  # the question and the title
b.drone(c1, c2, root=49, mood="sad", vol=.45)                              # thirty days from dead
b.drone(c2, c3, root=46.2, mood="tense", vol=.5)                           # the crypto secret
b.drone(c3, c4, root=55, mood="cold", vol=.45)                             # the money loop
b.drone(c4, c5, root=43.7, mood="tense", vol=.6)                           # the trouble at the top
b.drone(c5, S("v5"), root=49, mood="dark", vol=.5)                         # the verdict
b.drone(S("v5"), DUR, root=55, mood="sad", vol=.5)
b.pulse(S("hook2"), c1, bpm=66, root=52, vol=.22)
b.pulse(S("d1"), S("d3"), bpm=72, root=49, vol=.2); b.tick(S("d1"), S("d2"), rate=2, vol=.12)
b.pulse(S("k1"), E("k14"), bpm=60, root=43.7, vol=.24)
b.pulse(S("v3"), S("v5"), bpm=60, root=49, vol=.2)
for t, v in ((S("hook1"), .7), (Wd("hook2", "scam"), .9), (E("hook2") + .25, .8), (Wd("f2", "flopped"), .6), (S("d3"), .5), (S("c3") + .1, .8),
             (Wd("a3", "1158") - .15, .8), (Wd("k4", "suspect") + .2, .6), (S("k8"), .6), (Wd("k14", "35") - .2, .9), (Wd("v1", "scam"), .8), (S("v4") + .15, .7), (S("v6"), .6)):
    b.impact(t, v)
for t in (c1, c2 + .15, c3, c4, c5): b.impact(t, .45)                       # the chapter cards
for t in (S("c2") + .55, Wd("k7", "charged") - .25, Wd("k9", "target") - .5, S("k11") + .6): b.door(t, .55)        # rubber stamps
b.swell(S("hook1"), 1.4, .4); b.swell(S("a3"), 1.2, .3); b.swell(S("k14"), 1.2, .35)
b.riser(S("a1"), S("a3"), 82, 164, .16); b.riser(S("k11"), S("k14"), 65, 98, .14)
b.hum(S("a1"), S("a2"), 60, .12); b.rain(S("k1") + 6, S("k3"), .12)
b.bell(Wd("d3", "saved"), 392, .25, 3); b.bell(S("v6") + .2, 220, .3, 5); b.bell(E("v6") + 1.0, 146.8, .25, 5)
b.save("music.wav")
