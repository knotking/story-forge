"""The soundtrack: a small band behind the screen, kept quiet under the voice. Plucked strings and a flute carry one tune of
this film's own (not any carol), bells mark the star and the angels, a low drone lies under the night scenes, and the birth is
nearly silent. Every sound sits on a cue from cues.py, the same ones the pictures use. Writes music.wav; story-forge mixes it
under the voice."""
from audio import Track, scale
from sfkit import DUR
import cues as C

M = scale("D3", "major_pent", 3)           # D E F# A B, three octaves: M[0] low D, M[5] the D above, M[10] the next
P = scale("D3", "minor_pent", 3)           # D F G A C: the road and the crowded town
H = scale("D3", "hijaz", 2)                # D Eb F# G A Bb C: the east
tr = Track(DUR)

# the film's own tune, in two halves (0 is a rest)
TUNE_A = [M[5], 0, M[7], M[8], 0, M[9], M[8], 0, M[6], 0, M[7], M[5], 0, M[4], M[5], 0]
TUNE_B = [M[8], 0, M[9], M[10], 0, M[9], M[7], 0, M[8], 0, M[6], M[7], 0, M[5], 0, 0]
HIGH = lambda tune: [f * 2 for f in tune]

# the curtain and the title: the star's bell, then the tune on the thumb piano
tr.gong(.3, M[0] / 2, .07); tr.bell(1.5, M[10] * 2, .05); tr.bell(2.3, M[13] * 2, .035)
tr.pattern(1.4, C.S_NAZ, bpm=72, mel=HIGH(TUNE_A), voice="thumb", vm=.07)
# Nazareth: the tune on the strings, in the sun
tr.pattern(C.S_NAZ, C.S_GAB, bpm=80, mel=TUNE_A, bass=[M[0], M[3]], vm=.065)
# Gabriel: a drone, bells as he comes, one long flute note for each thing he says
tr.drone(C.S_GAB, C.S_JOS, M[0] / 2, .04)
for i in range(4): tr.bell(C.S_GAB + .4 + i * .45, M[10 + i] * 2, .035)
tr.shimmer(C.gabriel, 1.6, .03); tr.flute(C.afraid, M[8], 1.6, .05); tr.flute(C.son, M[9], 1.3, .05); tr.flute(C.jesus, M[10], 1.8, .055)
tr.pattern(C.L[1], C.S_JOS, bpm=60, mel=[0, 0, M[10], 0, 0, 0, M[12], 0], voice="thumb", vm=.05)
# Joseph: the second half of the tune, with the tap of his mallet
tr.pattern(C.S_JOS, C.S_DECREE, bpm=84, mel=TUNE_B, bass=[M[0], M[2]], drum="t...t.t.", vm=.06, vd=.06)
# the order: a slow drum and low strings
tr.pattern(C.S_DECREE, C.S_ROAD, bpm=66, mel=[P[5], 0, 0, P[7], 0, P[6], 0, 0], bass=[P[0], P[0]], drum="d.....t.", vm=.055, vd=.08)
tr.drum(C.order, .1); tr.drum(C.counted, .08)
# the road: a walking tune, and the wind
tr.pattern(C.S_ROAD, C.S_INN, bpm=92, mel=[P[5], 0, P[7], P[8], 0, P[7], P[6], 0, P[5], 0, P[4], P[5], 0, P[7], 0, 0], bass=[P[0], P[3]], drum="d.s.t.s.", vm=.06, vd=.06)
tr.wind(C.S_ROAD, C.S_INN + 1, .025)
# the inn: fewer and fewer notes
tr.drone(C.S_INN, C.S_BIRTH, P[0] / 2, .04)
tr.pattern(C.S_INN, C.S_BIRTH, bpm=66, mel=[P[8], 0, 0, P[7], 0, 0, P[5], 0, 0, 0, P[4], 0, 0, 0, 0, 0], vm=.05)
tr.flute(C.noroom, P[9], 1.2, .04, bend=-2)
# the birth: nearly silence. A drone you can hardly hear, one bell, three slow notes
tr.drone(C.S_BIRTH, C.S_FIELD + 1, M[0] / 2, .028)
tr.bell(C.born, M[10] * 2, .04); tr.thumb(C.laid, M[10], .06, 2.4); tr.thumb(C.manger, M[9], .06, 2.4); tr.thumb(C.animals + .4, M[7], .06, 3.0)
tr.shimmer(C.E[7] + .2, 1.0, .02)
# the fields: night, a far flute
tr.drone(C.S_FIELD, C.S_HOST, M[0] / 2, .04); tr.wind(C.S_FIELD, C.S_ANGEL, .025)
tr.flute(C.L[8] + .3, M[8], 1.4, .04); tr.flute(C.L[8] + 2.2, M[7], 1.0, .035); tr.flute(C.L[8] + 3.4, M[5], 1.8, .04)
# the angel: bells and a shimmer, then long flute notes under the good news
for i in range(5): tr.bell(C.appeared - .3 + i * .3, M[10 + i] * 2, .04)
tr.shimmer(C.appeared, 2.0, .035); tr.flute(C.afraid2, M[8], 1.6, .05)
tr.pattern(C.L[10], C.S_HOST, bpm=72, mel=[M[10], 0, 0, M[12], 0, 0, M[13], 0], voice="thumb", vm=.055)
tr.bell(C.tonight, M[12] * 2, .04); tr.bell(C.saviour, M[15], .045)
# the sky full of angels: the tune high and bright, bells ringing down
tr.gong(C.sky, M[0], .06)
tr.pattern(C.S_HOST, C.S_HURRY, bpm=96, mel=HIGH(TUNE_A), bass=[M[0], M[3], M[2], M[0]], voice="thumb", vm=.07)
for i in range(9): tr.bell(C.sky + i * .42, M[15 - (i * 2) % 6] * (2 if i % 2 else 1), .035)
tr.shimmer(C.glory, 2.4, .04); tr.flute(C.glory, M[10], 1.4, .05); tr.flute(C.peace - .2, M[8], 2.0, .05)
# hurrying: quick strings
tr.pattern(C.S_HURRY, C.S_FOUND, bpm=132, mel=[M[5], M[7], M[8], M[7], M[9], M[8], M[7], M[8]], bass=[M[0], M[3]], drum="t.s.t.s.", vm=.05, vd=.05)
# and stillness again at the manger
tr.drone(C.S_FOUND, C.S_EAST, M[0] / 2, .035)
tr.pattern(C.S_FOUND + .4, C.S_EAST, bpm=66, mel=[M[10], 0, 0, M[9], 0, 0, M[7], 0], voice="thumb", vm=.06)
# the east: a slow drum, a flute in another scale, a bell for the star
tr.drone(C.S_EAST, C.S_GIFTS, H[0] / 2, .04)
tr.pattern(C.S_EAST, C.S_GIFTS, bpm=70, mel=[H[7], 0, H[8], H[9], 0, H[8], H[7], 0, H[11], 0, H[9], H[8], 0, H[7], 0, 0], bass=[H[0], H[4]], drum="d..t..s.", vm=.05, vd=.06)
tr.flute(C.L[13] + .2, H[11], 1.6, .045, bend=-1); tr.flute(C.followed, H[9], 1.4, .04)
tr.bell(C.star, M[13] * 2, .05); tr.shimmer(C.star + .1, 1.6, .03); tr.bell(C.stopped, M[10] * 2, .05); tr.shimmer(C.stopped + .2, 1.8, .03)
# the gifts: a bell for each, rising
tr.pattern(C.S_GIFTS, C.S_ALL, bpm=72, mel=[M[5], 0, 0, M[7], 0, 0, M[8], 0], bass=[M[0], M[3]], vm=.05)
for k, t in enumerate((C.gold, C.frankincense, C.myrrh)): tr.bell(t, M[10 + k * 2], .05); tr.bell(t + .12, M[10 + k * 2] * 2, .025)
# the stable under the star: the whole tune, flute over strings
tr.drone(C.S_ALL, C.S_TODAY, M[0] / 2, .04)
tr.pattern(C.S_ALL, C.S_TODAY, bpm=80, mel=TUNE_A, bass=[M[0], M[3]], vm=.05)
tr.pattern(C.S_ALL, C.S_TODAY - .6, bpm=80, mel=[f if i % 4 == 0 else 0 for i, f in enumerate(HIGH(TUNE_B))], voice="flute", vm=.04)
tr.shimmer(C.heart, 1.8, .03)
# our own time: the tune again, warmer, with bells
tr.pattern(C.S_TODAY, C.S_END, bpm=88, mel=TUNE_A + TUNE_B, bass=[M[0], M[3], M[2], M[0]], drum="....s...", vm=.065, vd=.05)
tr.bell(C.candles, M[13] * 2, .045); tr.flute(C.sing, M[10], .5, .045); tr.flute(C.sing + .5, M[12], .9, .045); tr.bell(C.gifts, M[10] * 2, .04); tr.shimmer(C.remember, 1.6, .03)
# the last card
tr.pattern(C.S_END, DUR - 1.6, bpm=66, mel=[M[10], 0, M[9], 0, M[8], 0, M[5], 0], bass=[M[0], M[0]], voice="thumb", vm=.075)
tr.bell(C.L[18], M[10] * 2, .05); tr.bell(C.merry, M[13] * 2, .045); tr.gong(C.merry + .3, M[0] / 2, .08)
tr.save("music.wav")
