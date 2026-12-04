"""The soundtrack: a light bed of plucked chords, a quiet marker under the drawing, a swish for the eraser, a bell on the big idea.
Writes music.wav; story-forge mixes it under the voice. Nobody can hear it from the command line: play the film to judge it."""
from audio import Track
from wb import drawing_spans, wipe_times
from sfkit import DUR, line, word
from video import BOARDS                       # the same boards the pictures come from, so sound and drawing cannot drift apart

tr = Track(DUR)
tr.bed(0, line(3) - 1.0, bpm=96, chords=["C", "Am", "F", "G"])
tr.bed(line(3), DUR, bpm=104, chords=["F", "G", "C", "C"], style="bright")
for a, b in drawing_spans(BOARDS): tr.scribble(a, b)
for a, b in wipe_times(BOARDS): tr.swish(a, b - a)
tr.ding(word("idea")); tr.tada(word("marker"))
tr.save("music.wav")
