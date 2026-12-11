"""The sound bed: a warm, calm drone that changes gently with the chapters (warm, hope and wonder only: nothing tense or dark, this
film is for parents), a soft bell on each idea and each tick, a low soft hit on each chapter card, at the same narration times as
the shots. Writes music.wav. Nobody can hear it from the command line."""
from bed import Bed
from sfkit import DUR
from kit import S, E, Wd

b = Bed(DUR)
cards = [S(i) - 2.0 for i in ("a1", "b1", "c1", "d1", "e1", "f1", "g1", "h1")]
c1, c2, c3, c4, c5, c6, c7, c8 = cards
b.drone(0, c1, root=65.4, mood="wonder", vol=.4)                             # the title, the cold open, the notice
b.drone(c1, c2, root=65.4, mood="warm", vol=.4)                              # before birth
b.drone(c2, c3, root=73.4, mood="warm", vol=.4)                              # first milk
b.drone(c3, c4, root=65.4, mood="wonder", vol=.38)                           # two teams
b.drone(c4, c5, root=73.4, mood="hope", vol=.4)                              # lessons
b.drone(c5, c6, root=65.4, mood="wonder", vol=.38)                           # tiny passengers
b.drone(c6, c7, root=73.4, mood="hope", vol=.4)                              # what really helps
b.drone(c7, c8, root=65.4, mood="warm", vol=.36)                             # when to call the doctor: calm, not alarming
b.drone(c8, DUR, root=65.4, mood="hope", vol=.44)                            # five years on
for t in cards: b.impact(t + .1, .22)
b.bell(.4, 392, .3, 4); b.bell(Wd("o3", "this") - .2, 523, .3, 4)             # the title, twice
for t, hz in ((Wd("a3", "borrowed"), 392), (Wd("b3", "born"), 440), (Wd("b5", "sam's"), 523), (Wd("c4", "memory"), 440), (Wd("d2", "ready"), 523), (Wd("d6", "normal"), 523),
              (S("f2"), 392), (S("f3"), 440), (S("f4"), 494), (S("f5"), 523), (S("f6"), 587), (Wd("f6", "home"), 659), (Wd("f9", "ask"), 440), (Wd("g5", "trust"), 392),
              (Wd("h2", "built"), 523), (S("h4"), 392), (Wd("h4", "you", 1), 523), (E("h4") + 2.0, 262)):
    b.bell(t, hz, .22, 4)
b.swell(Wd("o3", "this") - 1.2, 1.0, .2); b.swell(S("h4") - 1.4, 1.4, .25)
b.save("music.wav")
