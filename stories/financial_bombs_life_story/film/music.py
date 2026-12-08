"""The sound bed: a low documentary drone per chapter, a slow pulse under the falls, and soft hits on the slams and stamps, at the
same narration times as the shots. Writes music.wav. Nobody can hear it from the command line."""
from bed import Bed
from sfkit import DUR
from kit import S, E, Wd

b = Bed(DUR)
cuts = [0, E("o4") + .95, E("a6") + .95, E("b6") + .95, E("c4") + .95, E("d4") + .95, E("e2") + .95, E("f4") + .95, E("g3") + .95, E("h3") + .95,
        E("i2") + .95, E("j3") + .95, S("z1") - .5, DUR]
moods = [("tense", 55), ("warm", 65.4), ("dark", 55), ("cold", 51.9), ("tense", 49), ("dark", 46.2), ("sad", 49), ("cold", 51.9), ("dark", 49),
         ("hope", 55), ("tense", 51.9), ("wonder", 55), ("warm", 65.4)]
for (a, c), (m, r) in zip(zip(cuts, cuts[1:]), moods): b.drone(a, c, root=r, mood=m, vol=.42)
b.pulse(S("d3"), E("d4"), bpm=60, root=49, vol=.18); b.pulse(S("f2"), E("f4"), bpm=56, root=49, vol=.18)
for t, v in ((Wd("o3", "eleven"), .7), (Wd("d3", "four"), .8), (Wd("f3", "eleven"), .8), (Wd("g3", "six"), .6), (Wd("j3", "not") - .3, .4)): b.impact(t, v)
for t in cuts[1:-2]: b.impact(t, .3)                                                  # the chapter cards
for t in (Wd("a6", "record"), Wd("b4", "highest"), Wd("e2", "reinstated"), Wd("f4", "correction"), Wd("g1", "failed"), Wd("h1", "late")): b.door(t, .45)   # rubber stamps
b.swell(Wd("i2", "five") - 1.2, 1.2, .25); b.bell(Wd("i2", "five"), 392, .2, 3); b.bell(S("z2") + .2, 220, .25, 5)
b.tick(S("j1"), E("j3"), rate=1, vol=.1)
b.save("music.wav")
