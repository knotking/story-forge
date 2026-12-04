"""The soundtrack: a light bed of plucked chords that changes with the mood, a quiet marker under every stretch of drawing,
a swish for each eraser sweep and camera slide, and a few small accents on the moments the pictures make a point.
Writes music.wav; story-forge mixes it under the voice. Nobody can hear it from the command line: play the film to judge it."""
from audio import Track
from wb import drawing_spans, wipe_times, slide_times
from sfkit import DUR, line, word
from video import BOARDS                         # the same boards the pictures come from, so sound and drawing cannot drift apart

tr = Track(DUR)

# ---- one bed per part of the story ----
tr.bed(0, line(2) - 1.0, bpm=98, chords=["C", "Am", "F", "G"])                                    # the hook
tr.bed(line(2), line(4) - 1.0, bpm=92, chords=["Am", "F", "C", "G"], style="sparse")              # the problem: thinking music
tr.bed(line(4), line(9) - 1.0, bpm=98, chords=["F", "G", "Em", "Am"])                             # trying, scoring, adjusting
tr.bed(line(9), line(13) - 1.0, bpm=104, chords=["C", "G", "Am", "F"], style="bright")            # practice at scale
tr.bed(line(13), line(15) - .8, bpm=92, chords=["Dm", "Am", "F", "G"], style="sparse")            # the catch
tr.bed(line(15), DUR, bpm=106, chords=["C", "F", "G", "C"], style="bright")                       # out into the world

# ---- the marker, the eraser, the camera ----
for a, b in drawing_spans(BOARDS): tr.scribble(a, b)
for a, b in wipe_times(BOARDS): tr.swish(a, b - a)
for a, b in slide_times(BOARDS): tr.swish(a, b - a, vol=.02)

# ---- accents ----
tr.thud(word("falling", 0, 1) + .9); tr.sad(word("a", 0, 1) + .1)                                   # the first fall
tr.sad(word("rules") + .1)                                                                          # the rule book crossed out
tr.ding(word("neural") + 1.4)
tr.thud(word("flat")); tr.ding(word("reward") + .3)
tr.pop(word("moving")); tr.pop(word("staying")); tr.boing(word("falling", 0, 6))
for w in ("try", "score", "adjust"): tr.pop(word(w, 0, 8))
tr.tada(word("learning") + .5)
tr.thud(word("break")); tr.ding(word("hours") + .2)
for w in ("shuffles", "steps", "strides"): tr.pop(word(w))
tr.tada(word("strides") + .7)
tr.boing(word("slippery")); tr.boing(word("bumpy")); tr.thud(word("shoves"), vol=.05)
tr.ding(word("copied")); tr.thud(word("pushed"), vol=.05)
tr.tada(word("practiced") + .8)

tr.save("music.wav")
