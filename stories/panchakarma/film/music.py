"""The sound bed: a calm, warm drone that changes gently with the chapters (cooler under the evidence and the cautions, never
alarming), a soft bell as each procedure and each finding arrives, a low soft hit on each chapter card, small touches of water
and steam, at the same narration times as the shots. Writes music.wav. Nobody can hear it from the command line."""
from bed import Bed
from sfkit import DUR
from kit import S, E, Wd

b = Bed(DUR)
cards = [S(i) - 1.9 for i in ("a1", "b1", "c1", "d1", "e1", "f1", "g1")]
c1, c2, c3, c4, c5, c6, c7 = cards
b.drone(0, c1, root=65.4, mood="wonder", vol=.42)                            # the title, the opening, the notice
b.drone(c1, c2, root=55, mood="warm", vol=.4)                                # the old books
b.drone(c2, c3, root=65.4, mood="warm", vol=.4)                              # three stages
b.drone(c3, c4, root=73.4, mood="wonder", vol=.38)                           # the five
b.drone(c4, c5, root=65.4, mood="warm", vol=.4)                              # at the centre
b.drone(c5, c6, root=55, mood="cold", vol=.36)                               # claims and evidence
b.drone(c6, c7, root=49, mood="sad", vol=.34)                                # the cautions: sober, not frightening
b.drone(c7, S("h1") - .3, root=65.4, mood="wonder", vol=.4)                  # today
b.drone(S("h1") - .3, DUR, root=65.4, mood="hope", vol=.44)                  # the close
for t in cards: b.impact(t + .1, .22)
b.bell(.4, 392, .3, 4); b.bell(1.0, 523, .22, 4)                             # the title
b.water(S("o2"), E("o2"), .1); b.water(S("d3"), E("d3"), .12)                # the stream of oil
b.wind(S("b3"), E("b3") + .3, .1)                                            # steam
for t, hz in ((S("a2"), 392), (S("a3"), 440), (S("a4"), 494), (Wd("a6", "vaata"), 392), (Wd("a6", "pitta"), 440), (Wd("a6", "kuffa"), 494),
              (S("b1") + .1, 392), (S("b1") + .6, 440), (S("b1") + 1.1, 494), (S("c1") + .2, 392), (S("c2"), 440), (S("c3"), 494), (S("c4"), 523), (Wd("c5", "rukta"), 587), (S("c6"), 392),
              (Wd("e1", "two"), 392), (Wd("e1", "answers"), 523), (Wd("e10", "no"), 330), (Wd("e10", "careful"), 392),
              (Wd("f8", "who"), 392), (Wd("f8", "what"), 440), (Wd("f8", "tell"), 494), (Wd("f8", "replace"), 523),
              (Wd("g6", "do"), 392), (Wd("g6", "for"), 440), (Wd("g6", "safe"), 494), (S("h1"), 392), (Wd("h1", "its"), 523), (E("h2") + 1.6, 262)):
    b.bell(t, hz, .2, 4)
b.swell(S("h1") - 1.4, 1.4, .22)
b.save("music.wav")
