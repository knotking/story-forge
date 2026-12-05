"""The soundtrack: a quiet bed and a sound on every move of the map. Writes music.wav; story-forge mixes it under the voice.
Nobody can hear it from the command line: play the film to judge it."""
from audio import Track, score
from sfkit import DUR
from video import m

tr = Track(DUR)
tr.bed(0, DUR, bpm=100, chords=["Am", "F", "C", "G"], style="sparse")
score(tr, m)
tr.save("music.wav")
