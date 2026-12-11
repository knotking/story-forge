"""The soundtrack: a light bed of plucked chords that changes with the part of the story, a quiet marker under every stretch
of drawing, a swish for each eraser sweep and camera slide, and a few small accents on the moments the pictures make a point.
Writes music.wav; story-forge mixes it under the voice. Nobody can hear it from the command line: play the film to judge it."""
from audio import Track
from wb import drawing_spans, wipe_times, slide_times
from sfkit import DUR, line, word
from video import BOARDS                         # the same boards the pictures come from, so sound and drawing cannot drift apart

tr = Track(DUR)

# ---- one bed per part of the story ----
tr.bed(0, line(2) - 1.0, bpm=96, chords=["C", "Am", "F", "G"])                                    # the title and the hook
tr.bed(line(2), line(6) - .8, bpm=90, chords=["Am", "F", "C", "G"], style="sparse")               # the problem
tr.bed(line(6), line(10) - 1.0, bpm=98, chords=["F", "G", "Em", "Am"])                            # the idea
tr.bed(line(10), line(19) - 1.0, bpm=94, chords=["Dm", "G", "C", "Am"], style="sparse")           # how it works: thinking music
tr.bed(line(19), line(26) - 1.0, bpm=102, chords=["C", "G", "Am", "F"], style="bright")           # the simulation and what it showed
tr.bed(line(26), line(31) - .8, bpm=90, chords=["Am", "Dm", "F", "G"], style="sparse")            # the limits
tr.bed(line(31), DUR, bpm=102, chords=["C", "F", "G", "C"], style="bright")                       # the conclusion

# ---- the marker, the eraser, the camera ----
for a, b in drawing_spans(BOARDS): tr.scribble(a, b)
for a, b in wipe_times(BOARDS): tr.swish(a, b - a)
for a, b in slide_times(BOARDS): tr.swish(a, b - a, vol=.02)

# ---- accents ----
tr.sad(word("next", 0, 0) + .3)                                                                    # the nearest sensors crossed out
tr.ding(word("kept", 0, 1) + .5)
tr.thud(word("drain", 0, 5)); tr.sad(word("cut", 0, 5) + .2)
tr.pop(word("first", 0, 7)); tr.pop(word("second", 0, 8)); tr.ding(word("move", 0, 9) + .3)
tr.ding(word("minmax", 0, 13) + .4)
tr.pop(word("zero", 0, 17)); tr.pop(word("450", 0, 18)); tr.ding(word("450", 0, 18) + .6)
for i, ln in ((0, 21), (1, 21), (0, 22), (1, 22)): tr.pop(word("three", i, ln))
tr.tada(word("significantly", 0, 23) + .6)
tr.ding(word("delivered", 0, 24) + .3)
tr.sad(word("follow", 0, 27) + .2)
tr.ding(word("45", 0, 30) + .4)
tr.tada(word("stations", 0, 33) + .7)

tr.save("music.wav")
