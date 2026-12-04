"""The soundtrack: a small band behind the screen. A pattern for each mood of the tale, a gong on each turn, and a sound on
every cue the pictures use (cues.py), so the two cannot drift apart. Writes music.wav; story-forge mixes it under the voice."""
from audio import Track, scale
from sfkit import DUR
import cues as C

P = scale("D3", "minor_pent", 3)           # D F G A C, three octaves: P[0] is low D, P[5] the D above, P[10] the next
M = scale("D3", "major_pent", 3)           # the same, in the sun
tr = Track(DUR)

tr.gong(.3, P[0] / 2, .12)                                                                                           # the curtain
tr.pattern(1.2, C.S_WEB, bpm=76, mel=[P[10], 0, P[12], 0, P[11], P[10], P[8], 0], voice="thumb", vm=.08)             # the title
# the day: a walking tune on the strings, a drum and a shaker
walk = [M[5], 0, M[7], M[8], 0, M[7], M[5], 0, M[4], 0, M[5], M[7], 0, M[8], M[10], 0]
tr.pattern(C.S_WEB, C.S_VILLAGE, bpm=84, mel=[M[10], 0, 0, M[8], 0, M[7], 0, 0], bass=[M[0], M[3]], vm=.06)
tr.pattern(C.S_VILLAGE, C.S_POT, bpm=96, mel=walk, bass=[M[0], M[0], M[3], M[2]], drum="d.st.sd.s.t.d.s.")
for t in (C.rain, C.songs, C.patience, C.secrets): tr.shimmer(t, 1.4, .035)                                          # each thing he takes
tr.flute(C.songs - .1, M[10], 1.0, .05); tr.flute(C.songs + .9, M[12], 1.2, .05, bend=-2)                            # the grandmother's song
# the hut: low and greedy
tr.drone(C.S_POT, C.S_FOREST, P[0] / 2, .05)
tr.pattern(C.S_POT, C.S_FOREST, bpm=66, mel=[P[5], 0, P[6], 0, P[5], 0, P[3], 0], drum="d.......", voice="thumb", vm=.07)
tr.thud(C.sealed + .1, .1); tr.bell(C.mine, P[10] * 2, .04)
# the forest by night: almost nothing
tr.drone(C.S_FOREST, C.S_CLIMB, P[0] / 2, .045); tr.wind(C.S_FOREST, C.S_TREE + 2, .03)
tr.pattern(C.S_FOREST, C.S_FALL, bpm=72, mel=[0, 0, P[7], 0, 0, P[8], 0, 0, P[7], 0, 0, 0, P[5], 0, 0, 0], drum="....t.......s...", vm=.055)
# the falls: a scramble up the strings, a slide down the flute, a thump
tr.pattern(C.S_FALL, C.tumbled, bpm=132, mel=[P[5], P[6], P[7], P[8], P[7], P[8], P[9], P[10]], drum="t.t.t.t.", vm=.05, vd=.06)
for t in (C.again, C.slipped, C.slid): tr.flute(t, P[12], .4, .06, bend=-9)
tr.flute(C.tumbled, P[13], .6, .07, bend=-14); tr.thud(C.tumbled + .6, .16); tr.shaker(C.tumbled + .62, .05)
# Ntikuma: light and quick, high on the thumb piano
tr.pattern(C.S_SON + .6, C.S_CLIMB, bpm=92, mel=[M[10], 0, M[12], 0, M[11], M[12], M[13], 0], voice="thumb", vm=.07, drum="....s...")
tr.bell(C.back, M[10] * 2, .05)
# up he goes: the walking tune again, faster and climbing
tr.pattern(C.S_CLIMB, C.S_TOP, bpm=120, mel=[M[5], M[7], M[8], M[10], M[7], M[8], M[10], M[12]], bass=[M[0], M[2], M[3], M[5]], drum="d.s.t.s.")
# the top: stillness, then the anger grows
tr.gong(C.stopped, P[0], .08); tr.drone(C.S_TOP, C.hurled, P[0] / 2, .05)
tr.pattern(C.L[13], C.hurled, bpm=80, mel=[P[5], 0, 0, P[6], 0, 0, P[5], 0], drum="d..d..d.", vm=.05, vd=.07)
k = 0; t = C.child
while t < C.hurled: tr.drum(t, .05 + .012 * k); k += 1; t += max(.12, .42 - .03 * k)                                 # a drum roll into the throw
tr.flute(C.hurled, P[14], 1.3, .07, bend=-12); tr.wind(C.hurled, C.burst + .3, .06, 600, 3000)
# the burst, and the wisdom on the wind
tr.crash(C.burst, .16); tr.gong(C.burst, P[0], .14); tr.shimmer(C.burst + .2, 2.4, .05); tr.shimmer(C.wind, 2.0, .04)
tr.wind(C.wind - .5, C.S_SHARE, .05, 300, 1800)
tr.pattern(C.S_WIND, C.S_END, bpm=88, mel=[M[10], 0, M[12], M[13], 0, M[12], M[10], 0, M[8], 0, M[10], M[12], 0, M[13], M[15], 0], bass=[M[0], M[3], M[2], M[0]], drum="d.s.t.s.", vm=.065)
for i in range(5): tr.bell(C.L[17] + .4 + i * .5, M[10 + i] * 2, .03)                                                 # one for each of them
# the last card
tr.pattern(C.S_END, DUR - 1.5, bpm=72, mel=[M[10], 0, M[8], 0, M[7], 0, M[5], 0], bass=[M[0], M[0]], voice="thumb", vm=.08)
tr.gong(C.the_end, P[0] / 2, .12)
tr.save("music.wav")
