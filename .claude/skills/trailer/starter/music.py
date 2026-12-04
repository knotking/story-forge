"""The soundtrack: a beat on the same grid the pictures cut on, a riser into each cut and a hit on it. Writes music.wav; story-forge mixes
it under the voice. Nobody can hear it from the command line: play the film to judge it."""
from audio import Track
from cues import *

tr = Track(DUR)
tr.hit(HOOK + .02, .5)                                                                       # the first frame lands
tr.groove(B, B.t(1), BEAT, drums="k...h...k...h.h.", bass=[55], bass_pat="x.......x.......")   # sparse under the first lines
tr.groove(B, BEAT, END, drums=["k.h.k.h.k.h.k.hh", "....c.......c..."], bass=[55, 55, 65, 49], stab=[220, 262, 330])   # the full beat
for c in CUTS: tr.riser(c - B.beat * 2, c, .1); tr.hit(c, .45); tr.whoosh(c, .3)
for c in COUNT[:-1]: tr.pop(c)                                                                # the counter
tr.pad(END, DUR, [110, 165, 220], .05)                                                       # the end card rings out
tr.save("music.wav")
