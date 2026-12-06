"""The soundtrack: a 128 beats-a-minute beat on the grid the pictures cut on. A click on every cut of the opening burst, a riser into each
big cut and a hit on it, the full beat under the styles (one bar and one bass note each), a thinner beat under the spoken claims,
and a chord that rings out under the end card. Every time is a cue from cues.py. Writes music.wav; story-forge mixes it under the voice.
Nobody can hear it from the command line: play the film to judge it."""
from audio import Track
from cues import *

A1, C2, D2, E2, G2 = 55.0, 65.4, 73.4, 82.4, 98.0                       # bass notes (A minor)
AM = [220, 261.6, 329.6]; F = [174.6, 220, 261.6]; C = [196, 261.6, 329.6]; G = [196, 246.9, 293.7]
tr = Track(DUR)

# 1 the hook: a kick on every half-beat cut, rising clicks, a riser into "It makes this."
k = 0; t = HOOK
while t < MADE - .01:
    tr.kick(t, .42); tr.pop(t, .05, 440 * 2 ** (k / 12)); t += HALF; k += 1
tr.riser(HOOK, MADE, .12)
tr.groove(B, MADE, PROMISE, drums=["k.h.k.h.k.h.k.hh", "....c.......c..."], bass=[A1], stab=AM)
# 2 the promise: the beat drops away to a pulse while the line is typed; a key click for every two letters
tr.groove(B, PROMISE, FILM, drums="k...h...k...h...", bass=[A1], bass_pat="x.......x.......", vol=.8)
n = 18
for i in range(n): tr.tick(PROMISE + .15 + (SEND - PROMISE - .45) * i / n, .045)
tr.pop(SEND, .09, 880); tr.reverse(FILM, B.beat)
tr.groove(B, FILM, STYLES, drums=["k.h.k.h.k.h.k.h.", "....c.......c..."], bass=[A1, C2], stab=[AM, C])
# 3 the styles: a rising note as each tile lands, then the full beat, one bar and one bass note per style
tr.groove(B, STYLES, M0, drums="k...k...k...k...", bass=[D2], bass_pat="x...x...x...x...", vol=.8)
for i, c in enumerate(TILES): tr.pop(c, .08, 330 * 2 ** (i / (N - 1)))
tr.pop(ONE, .1, 990)
for i in range(N):
    a, b = M[i], M[i + 1]
    tr.groove(B, a, b, drums=["k.h.k.hhk.h.k.ho", "....s.......s..s" if i % 4 == 3 else "....s.......s..."], bass=[[A1, A1, C2, G2, A1, A1, D2, E2][i % 8]],
              bass_pat="x.xx..x.x.xx..x.", stab=[[AM, AM, C, G, AM, AM, F, G][i % 8]], stab_pat="..x..x....x..x..")
    if i: tr.whoosh(a, .28, .1); tr.kick(a, .55)
tr.riser(M[N - 2], M1, .12)
# 4 what else: a thinner beat that leaves room for the voice; a pop for each portrait, a soft hit on each card
tr.groove(B, LIB, END, drums=["k.....h.k.....h.", "....c.......c..."], bass=[A1, A1, F[0] / 2, G2], bass_pat="x.....x.x.......", stab=[AM, AM, F, G], stab_pat="......x.......x.", vol=.85)
for i, c in enumerate(PORTRAITS): tr.pop(c, .07, 392 * 2 ** (i / 6))
for c in CARDS: tr.whoosh(c, .26, .09); tr.hit(c, .28, .7)
for c in (CAST, LOCAL, BLENDER, OWN): tr.pop(c, .07, 784)
for i, c in enumerate(SHELVES): tr.pop(c, .07, 440 * 2 ** (i / 6))
for i, c in enumerate(NAMES): tr.pop(c, .07, 523 * 2 ** (i / 6))
# the big cuts
for c in BIG:
    if c > B.bar: tr.riser(c - B.bar, c, .11)
    tr.hit(c, .5 if c != END else .62)
# 5 the end card: the beat stops; a chord rings out, a last soft hit on "Tell it your story."
tr.pad(END, DUR, [110, 164.8, 220, 329.6], .07)
tr.stab(END, [220, 329.6, 440, 659.3], 2.5, .05)
tr.pop(TAGLINE, .06, 660); tr.hit(TELL, .4, 2.2); tr.stab(TELL, [220, 329.6, 440], 2.0, .04)
tr.save("music.wav", fade=2.0)
