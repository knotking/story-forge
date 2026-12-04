"""The sound bed: a drone per chapter and small effects, at the same narration times as the shots. Writes music.wav."""
from bed import Bed
from sfkit import DUR, line, line_end, word

b = Bed(DUR)
b.drone(0, line(1), root=55, mood="tense")
b.drone(line(1), line_end(1), root=65.4, mood="warm")
b.drone(line_end(1), DUR, root=49, mood="dark")
b.impact(word("question")); b.impact(line_end(1) + 0.3, .6)
b.rain(line(2), line(3)); b.door(line(3))
b.save("music.wav")
