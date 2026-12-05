"""The soundtrack: a light bed, a quiet marker under the drawing, a swish for each wipe and slide, a bell on the idea."""
from audio import Track
from wb import drawing_spans, wipe_times, slide_times
from sfkit import DUR, line, word
from video import BOARDS

tr = Track(DUR)
tr.bed(0, line(3) - 1.0, bpm=96, chords=["C", "Am", "F", "G"])
tr.bed(line(3), line(9) - .8, bpm=92, chords=["Am", "F", "Dm", "E"], style="sparse")
tr.bed(line(9), DUR, bpm=104, chords=["F", "G", "C", "Am"], style="bright")
for a, b in drawing_spans(BOARDS): tr.scribble(a, b)
for a, b in wipe_times(BOARDS) + slide_times(BOARDS): tr.swish(a, b - a)
tr.ding(word("only", 0, 12)); tr.thud(word("caught", 0, 13)); tr.tada(word("primes", 0, 16))
tr.save("music.wav")
