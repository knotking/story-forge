# Score and sound effects for "Racing a Sunbeam". A warm, curious theme in D (soft pads all the way, a kalimba tune for Mira's
# experiments, plucked strings at the blackboard, a music box under the night sky), the train's rumble and wheel-clack in the train
# scenes, and an effect on each thing the pictures do: the ball, the torch, the ticks of the light clock, the chalk, the trampoline.
# Every time comes from beats.json and every line length from the voice manifest (through narration()), with the same fractions the
# pictures use (src/10_, 20_, 30_shots_*.js), so the sound follows the words when they change. (The pattern is stories/mahabharata's.)
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from audiolib import *
_N = {round(n['t'], 2): n['d'] for n in narration()}
B = beats(); cue = B['cues']; D = B['duration']
def ln(shot, k=1): return _N.get(round(cue[f'{shot}-s{k}'], 2), 6.0)             # how long that narration line is
def at(shot, k=None, f=0.0, dt=0.0): return (cue[shot] if k is None else cue[f'{shot}-s{k}'] + ln(shot, k) * f) + dt
def end(shot, k): return at(shot, k, 1.0)
mx = Mix(D)
def add(*sigs):                                                # sum sounds of different lengths
    out = np.zeros(max(len(x) for x in sigs))
    for x in sigs: out[:len(x)] += x
    return out
T_END = end('closing', 2) + 1.0
DREAMCUT = cue['dream-s2'] - 0.5; TORCHCUT = cue['torch-s2'] - 0.4

# ---------------- the bed of chords and the tunes ----------------
prog = []; t = 0.3; i = 0
SEQ = [(62, 'add9'), (59, 'm7'), (67, 'M7'), (69, 'sus4')]
while t < D - 3: r, q = SEQ[i % 4]; prog.append((t, 6.4, r, q)); t += 6.4; i += 1
mx.pads(prog, 0.16, cut=1200, att=2.0, rel=3.0, lo=47, hi=71)
SCALE = [62, 64, 66, 69, 71, 74, 76, 78, 81, 83]           # D major pentatonic
TUNE = [0, 2, 3, 4, 3, 2, 4, 5, 4, 3, 2, 1, 2, 0, 3, 2]; TUNE2 = [4, 5, 7, 5, 4, 3, 4, 2, 3, 4, 5, 4, 3, 2, 1, 0]
def melody(t0, t1, inst, g, step=1.0, tune=TUNE, shift=0, hold=1.6):
    t = t0; i = 0
    while t < t1 - 0.5:
        n = tune[i % 16]
        if n != tune[(i - 1) % 16] or i % 4 == 0: mx.music(t, inst(mf(SCALE[n + shift]), step * hold), g, 0.25 * (-1) ** i)
        t += step * (2 if i % 8 == 7 else 1); i += 1
km = lambda f, d: kalimba(f, 1.6); st = lambda f, d: pluck(f, max(1.2, d), 0.9); mb = lambda f, d: bell(f * 2, 2.2) * 0.6 + kalimba(f, 2.2) * 0.5
def trainbed(t0, t1, g=0.3):
    mx.sfx(t0, lp(rumble(t1 - t0, 1.0), 260) * 0.6, g); t = t0 + 0.3
    while t < t1 - 0.4:
        for dt in (0, 0.13): mx.sfx(t + dt, clunk(0.5), g * 0.7, -0.3 + 0.6 * ((t - t0) % 2 > 1), 0.1)
        t += 0.74
def scratch(t0, d, g=0.4, pan=0.0):                            # chalk on the board
    k = 0
    while k * 0.22 < d: mx.sfx(t0 + k * 0.22, add(rustle(0.18, g) * 0.7, hp(click(0.25 * g), 2500)), 1, pan); k += 1
def sparkle(t, g=0.4, pan=0.0, d=2.5): mx.sfx(t, shimmer(d, g, 86, 102, 12), 1, pan, 0.4)
def ding(t, m=81, g=0.3, pan=0.0): mx.music(t, bell(mf(m), 3.0), g, pan)

# ---------------- part one: the train ----------------
trainbed(0.2, cue['ball'], 0.16); mx.bed(0, cue['ball'], meadow, 0.3); melody(1.0, cue['ball'] - 0.8, km, 0.17, 0.6); sparkle(0.6, 0.4, 0.0, 3.0)
for k in range(3): mx.sfx(1.4 + k * 2.6, chirp(0.3), 1, rng.uniform(-0.8, 0.8))
trainbed(cue['ball'], cue['farmer'], 0.3); mx.bed(cue['ball'], cue['farmer'], room, 0.2)
r0 = at('ball', 1, 0.1); rel = r0 + 0.55; mx.sfx(rel, thud(0.35, 90, 0.25), 1, -0.3); mx.sfx(rel, lp(rumble(cue['farmer'] - rel, 0.7), 500) * 0.6, 0.35, 0.2); melody(cue['ball'] + 0.6, cue['farmer'] - 0.6, km, 0.13, 0.5, TUNE2)
# the farmer's field: the train goes by
mx.bed(cue['farmer'], cue['aha'], meadow, 0.35); trainbed(cue['farmer'] + 0.6, cue['aha'] - 0.4, 0.34); mx.sfx(cue['farmer'] + 0.2, whoosh(2.4, True, 0.4), 1, -0.5, 0.2)
mx.sfx(at('farmer', 1, 0.3), whoosh(0.7, True, 0.5), 1, 0.3); mx.sfx(at('farmer', 1, 0.72), boing(300, 0.3, 0.3), 1, -0.7); melody(cue['farmer'] + 0.8, cue['aha'] - 0.6, st, 0.12, 0.7)
# the frown and the idea
trainbed(cue['aha'], DREAMCUT, 0.24); mx.bed(cue['aha'], DREAMCUT, room, 0.2)
mx.music(at('aha', 1, 0.34), pluck(mf(50), 1.6), 0.3); mx.music(at('aha', 1, 0.42), pluck(mf(49), 1.6), 0.3)
ta = at('aha', 1, 0.6); ding(ta, 86, 0.35); ding(ta + 0.12, 90, 0.25); sparkle(ta, 0.45, 0.0, 2.0); mx.sfx(ta, boing(280, 0.3, 0.3), 1, 0.0); melody(ta + 0.4, cue['dream'] - 0.4, km, 0.17, 0.4, TUNE, 2)
ding(at('aha', 1, 0.7), 74, 0.3)
# the daydream arrives; then his own, at sixteen
sparkle(at('dream', 1, 0.12), 0.55, 0.4, 3.0); mx.sfx(at('dream', 1, 0.12), powerup(1.6, 0.15), 1, 0.4, 0.4); melody(at('dream', 1, 0.5), DREAMCUT - 0.3, mb, 0.14, 0.7, TUNE2)
mx.bed(DREAMCUT, cue['torch'], wind, 0.22); mx.bed(DREAMCUT, cue['torch'], night, 0.2); mx.steps(DREAMCUT + 0.2, cue['torch'] - 0.3, 0.35, 'grass', 0.3, 0.0)
mx.sfx(DREAMCUT, shimmer(cue['torch'] - DREAMCUT - 1.5, 0.35, 88, 104, 8), 1, 0.2, 0.5); melody(DREAMCUT + 0.6, cue['torch'] - 0.6, st, 0.16, 0.45, TUNE, 2, 1.2)
# the torch
trainbed(cue['torch'], TORCHCUT, 0.26); mx.bed(cue['torch'], TORCHCUT, room, 0.2)
tc = at('torch', 1, 0.5); mx.sfx(tc, click(0.9), 1, -0.2); sparkle(tc + 0.05, 0.4, 0.3, 2.0); ding(tc + 0.05, 88, 0.22)
mx.bed(TORCHCUT, cue['fact'], meadow, 0.32); trainbed(TORCHCUT + 0.3, cue['fact'] - 0.4, 0.3); mx.sfx(TORCHCUT, shimmer(cue['fact'] - TORCHCUT - 2.0, 0.25, 90, 104, 7), 1, 0.4, 0.4)
mx.sfx(at('torch', 2, 0.0, -0.1), pop(0.5), 1, -0.2); mx.sfx(at('torch', 2, 0.5), pop(0.5), 1, -0.2); mx.music(at('torch', 2, 0.6), pluck(mf(50), 1.4), 0.3)
ts = at('torch', 2, 0.74); ding(ts, 81, 0.35); ding(ts + 0.1, 86, 0.25)

# ---------------- the blackboard ----------------
mx.bed(cue['fact'], cue['sun'], room, 0.22)
def board_tune(a, b, tune=TUNE, g=0.12): melody(a, b, st, g, 0.8, tune)
# the one fact: the light goes round and round
scratch(at('fact', 1, 0, 0.2), 1.0, 0.35, -0.5); tl = at('fact', 1, 0.5); board_tune(cue['fact'] + 0.6, tl - 0.4)
for k in range(1, 8): mx.music(tl + k * 3.4 / 7.5, kalimba(mf(SCALE[min(9, k + 1)]), 0.9), 0.3, 0.3 * (-1) ** k); mx.sfx(tl + (k - 0.5) * 3.4 / 7.5, whoosh(0.3, True, 0.18), 1, -0.4)
ding(tl + 3.45, 86, 0.3); scratch(at('fact', 2, 0, 0.1), 0.8, 0.4, 0.0); scratch(at('fact', 2, 0, 1.4), 1.8, 0.3, 0.2); ding(at('fact', 2, 0, 3.2), 74, 0.3)
# the light clock: a tick on the left for Mira's view, a lower tock on the right for the farmer's
L1, L3, L4 = cue['clock-s1'], cue['clock-s3'], cue['clock-s4']
d0 = at('clock', 1, 0.62); tS = at('clock', 1, 0.86); tR = L3 + 0.3; T4 = L4 + 0.2; To, TRr = 0.6, 0.75
board_tune(cue['clock'] + 0.6, d0 - 0.3, TUNE2); scratch(d0, 1.0, 0.4, -0.5)
def tick(t, g=0.5): mx.sfx(t, add(click(g), 0.5 * marimba(mf(93), 0.2) * g), 1, -0.5)
def tock(t, g=0.5): mx.sfx(t, add(click(g * 0.8), 0.6 * marimba(mf(81), 0.25) * g), 1, 0.5)
k = 1
while tS + k * To < T4 - 0.1: tick(tS + k * To, 0.5 if tS + k * To < tR else 0.32); k += 1
k = 1
while tR + k * TRr < T4 - 0.1: tock(tR + k * TRr); k += 1
k = 1
while T4 + k * To < cue['planes'] - 0.2: tick(T4 + k * To); k += 1
k = 1
while T4 + k * TRr < cue['planes'] - 0.2: tock(T4 + k * TRr); k += 1
scratch(tR - 0.5, 0.9, 0.3, 0.5); tg = at('clock', 4, 0.2); ding(tg, 86, 0.35); ding(tg + 0.12, 90, 0.25); sparkle(tg, 0.4, -0.5, 2.0); mx.sfx(tg, boing(280, 0.3, 0.3), 1, -0.6)
# the flown clocks and the satellites
def pf(x, dt=0.0): return (at('planes', 1, x / 0.5) if x < 0.5 else at('planes', 2, (x - 0.5) / 0.5)) + dt      # the same split the picture uses
scratch(pf(0, 0.1), 1.0, 0.35, -0.5); scratch(pf(0.07), 0.6, 0.35, 0.1); scratch(pf(0.12), 1.4, 0.3, 0.1)
p0, p1 = pf(0.26), pf(0.56); mx.sfx(p0, lp(rumble(p1 - p0, 1.0), 400) * 0.5 + 0.25 * bp(noise(p1 - p0), 300, 1400) * np.sin(np.pi * tt(p1 - p0) / (p1 - p0)), 0.45, -0.4, 0.2)
board_tune(p0, p1 + 0.2); tp = pf(0.6); mx.sfx(tp, thud(0.4, 80, 0.3), 1, -0.4); ding(tp + 0.2, 74, 0.3); ding(tp + 0.45, 73, 0.3); scratch(pf(0.62), 2.2, 0.3, 0.2)
s2 = cue['planes-s3']
for k in range(6): mx.sfx(s2 + 0.4 + k * 0.62, 0.35 * np.sin(2 * np.pi * 1760 * tt(0.09)) * np.exp(-tt(0.09) * 30), 0.5, -0.6 + 0.1 * k, 0.3)
scratch(s2 + 0.6, 1.8, 0.3, -0.2); board_tune(s2 + 0.4, cue['limit'] - 0.5, TUNE2)
# the speed limit
scratch(cue['limit-s1'], 1.6, 0.35, 0.0); go = at('limit', 1, 0.2); mx.sfx(go, powerup(3.0, 0.3), 1, -0.4, 0.2); mx.sfx(go + 2.6, lp(rumble(max(1.0, cue['emc'] - go - 3.2), 1.0), 500) * 0.6, 0.4, 0.2)
for k in range(6):
    if go + k * 1.5 + 0.6 < cue['emc']: mx.sfx(go + k * 1.5, whoosh(0.55, True, 0.45), 1, 0.3, 0.2); mx.music(go + k * 1.5 + 0.1, kalimba(mf(90), 0.6), 0.16, 0.5)
scratch(at('limit', 1, 0.66), 1.8, 0.3, -0.2); mx.music(at('limit', 1, 0.72), pluck(mf(50), 1.6), 0.3); mx.music(at('limit', 1, 0.78), pluck(mf(45), 1.8), 0.3)
# E = mc²
w0, w1 = at('emc', 1, 0.28), at('emc', 1, 0.58); board_tune(cue['emc'] + 0.5, w0 - 0.2); scratch(w0, w1 - w0, 0.5, -0.3); mx.sfx(w1 + 0.1, rustle(0.4, 0.5), 1, -0.2)
for i, m in enumerate((62, 69, 74, 78)): mx.music(w1 + 0.45 + i * 0.09, bell(mf(m), 4.0), 0.26, -0.3 + 0.2 * i)
scratch(at('emc', 1, 0.66), 0.8, 0.3, -0.5); te = at('emc', 1, 0.8); sparkle(te, 0.5, 0.0, 2.5); mx.sfx(te, powerup(1.0, 0.2), 1, 0.0, 0.3); scratch(at('emc', 1, 0.88), 0.7, 0.3, 0.1)
# the Sun
mx.bed(cue['sun'], cue['trampoline'], wind, 0.2); mx.bed(cue['sun'], cue['trampoline'], meadow, 0.2); mx.pads([(cue['sun'], cue['trampoline'] - cue['sun'], 62, 'M7')], 0.3, cut=2400, att=1.5, rel=3.0, lo=50, hi=81)
tg = at('sun', 1, 0.2); ding(tg, 86, 0.3); mx.sfx(tg, boing(280, 0.25, 0.3), 1, -0.4); sparkle(at('sun', 1, 0.42), 0.45, 0.4, cue['trampoline'] - at('sun', 1, 0.42) - 2.0); melody(tg + 0.4, cue['trampoline'] - 0.8, mb, 0.15, 0.6)

# ---------------- part two: gravity ----------------
mx.bed(cue['trampoline'], cue['eclipse'], meadow, 0.34)
for k in range(8): mx.sfx(cue['trampoline'] + 0.8 + k * 4.9, chirp(0.3), 1, rng.uniform(-0.8, 0.8))
melody(cue['trampoline'] + 0.8, cue['trampoline-s2'] - 0.4, km, 0.15, 0.6)
tb = at('trampoline', 1, 0.42); tl = tb + 0.6; mx.sfx(tb, whoosh(0.5, True, 0.25), 1, -0.4); mx.sfx(tl, thud(0.8, 60, 0.5), 1, 0.0, 0.2); mx.sfx(tl + 0.02, boing(110, 0.6, 0.9), 1, 0.0); mx.sfx(tl + 0.05, creak(0.5, 0.3), 1, 0.0)
for i in range(3):
    tm = cue['trampoline-s2'] + 0.2 + i * 1.3; mx.sfx(tm, click(0.6), 1, -0.4); mx.music(tm + 0.05, kalimba(mf(SCALE[4 + i]), 1.0), 0.2, -0.3)
r0 = cue['trampoline-s2'] + 0.3; mx.sfx(r0, bp(noise(cue['jump'] - r0), 500, 2200) * (0.6 + 0.4 * np.sin(2 * np.pi * tt(cue['jump'] - r0) / 1.7)) * 0.12, 0.5, 0.1)
melody(cue['trampoline-s2'] + 4.2, cue['trampoline-s3'] - 0.4, st, 0.12, 0.6, TUNE2); mx.pads([(cue['trampoline-s3'], cue['jump'] - cue['trampoline-s3'], 62, 'sus2')], 0.22, cut=1800, att=1.5, rel=2.5, lo=50, hi=78)
ding(at('trampoline', 3, 0.4), 74, 0.3); melody(at('trampoline', 3, 0.42), cue['jump'] - 0.6, mb, 0.13, 0.8)
# the jump: creak down, boing up, a hush in the air, a thud back down
JT, JC, JA = 2.4, 0.4, 1.6; j0 = cue['jump-s1'] + 0.1; n = int((cue['eclipse'] - 0.8 - j0) // JT)
for k in range(n):
    a = j0 + k * JT; mx.sfx(a, creak(JC, 0.3), 1, 0.0); mx.sfx(a + JC, boing(150, 0.6, 0.7), 1, 0.0); mx.sfx(a + JC, whoosh(0.7, True, 0.25), 1, 0.0)
    mx.sfx(a + JC + 0.25, shimmer(0.9, 0.3, 90, 104, 9), 1, 0.2, 0.4); mx.sfx(a + JC + JA, thud(0.6, 70, 0.4), 1, 0.0); mx.sfx(a + JC + JA + 0.02, boing(120, 0.4, 0.6), 1, 0.0)
    for i, m in enumerate((74, 78, 81, 86)): mx.music(a + JC + 0.1 + i * 0.18, kalimba(mf(m), 1.2), 0.16, 0.2)
sparkle(cue['jump-s2'] - 0.2, 0.35, 0.6, 2.0); melody(cue['jump-s2'], cue['eclipse'] - 0.6, mb, 0.12, 0.8, TUNE2)
# the eclipse
mx.bed(cue['eclipse'], cue['stairs'], wind, 0.3); mx.bed(cue['eclipse'], cue['stairs'], night, 0.2); mx.pads([(cue['eclipse'], cue['stairs'] - cue['eclipse'], 62, 'madd9')], 0.24, cut=1100, att=2.0, rel=3.0, lo=45, hi=74)
tr = at('eclipse', 1, 0.42); mx.sfx(tr, shimmer(at('eclipse', 1, 0.8) - tr, 0.4, 88, 104, 9), 1, 0.3, 0.5); ding(at('eclipse', 1, 0.82), 81, 0.25); melody(cue['eclipse'] + 1.0, cue['eclipse-s2'] - 0.4, st, 0.11, 1.0)
mx.bed(cue['eclipse-s2'], at('eclipse', 2, 0.5), lambda d: 0.3 * bp(brown(d) + 0.3 * noise(d), 150, 900) * (0.7 + 0.3 * np.sin(2 * np.pi * tt(d) / 3.3)), 0.3)   # the sea
tk = at('eclipse', 2, 0.52); mx.sfx(tk, click(1.0), 1, -0.1); mx.sfx(tk + 0.12, clunk(0.5), 1, -0.1, 0.2)
tv = at('eclipse', 2, 0.7); ding(tv, 86, 0.32); ding(tv + 0.15, 88, 0.22); sparkle(tv, 0.45, 0.4, 2.5); melody(tv + 0.5, cue['stairs'] - 0.6, mb, 0.13, 0.7)
# the two clocks
mx.bed(cue['stairs'], cue['hole'], room, 0.22); w0, w1 = at('stairs', 1, 0.2), at('stairs', 1, 0.6); mx.steps(w0, w1, 0.34, 'wood', 0.4, 0.0); mx.sfx(w1 + 0.5, clunk(0.4), 1, 0.3)
melody(cue['stairs'] + 0.6, w1, km, 0.14, 0.6); t = cue['stairs'] + 0.5; i = 0
while t < cue['hole'] - 0.3: mx.sfx(t, click(0.22 if i % 2 else 0.3), 1, -0.4 if i % 2 else 0.4); t += 0.5; i += 1
ding(at('stairs', 1, 0.84), 86, 0.28); mx.pads([(cue['stairs-s2'], cue['hole'] - cue['stairs-s2'], 67, 'M7')], 0.2, cut=1800, att=1.2, rel=2.5, lo=50, hi=78); ding(at('stairs', 2, 0.34), 74, 0.3); melody(at('stairs', 2, 0.4), cue['hole'] - 0.6, st, 0.12, 0.7, TUNE2)
# the night hill: the black hole, the goodbye, the ripple
mx.bed(cue['hole'], D, night, 0.3, fo=2.5); mx.bed(cue['hole'], D, wind, 0.16, fo=2.5)
mx.pads([(cue['hole'], cue['closing'] - cue['hole'], 50, 'madd9')], 0.3, cut=700, att=2.0, rel=3.0, lo=38, hi=66); th = at('hole', 1, 0.22); mx.music(th, timp(mf(38), 0.35, 4.0), 0.3); mx.sfx(th, shimmer(3.5, 0.35, 80, 96, 8), 1, 0.5, 0.5)
melody(cue['hole'] + 1.0, cue['closing'] - 0.6, mb, 0.1, 1.2, TUNE2)
melody(cue['closing'] + 0.6, T_END - 0.5, mb, 0.17, 0.7); sparkle(at('closing', 1, 0.25), 0.45, 0.3, at('closing', 1, 0.75) - at('closing', 1, 0.25))
ta = at('closing', 2, 0.3); ding(ta, 86, 0.3); rt = at('closing', 2, 0.62)
for k in range(4): mx.sfx(rt + k * 0.75, whoosh(2.2, True, 0.16), 1, -0.3 + 0.2 * k, 0.5); mx.music(rt + k * 0.75, bell(mf(74 + 5 * k), 3.5), 0.16, 0.3 - 0.2 * k)
mx.pads([(T_END - 0.5, D - T_END, 62, 'add9')], 0.3, cut=2400, att=1.5, rel=3.0, lo=50, hi=81)
for i, m in enumerate((62, 69, 74, 78, 81)): mx.music(T_END + i * 0.14, bell(mf(m), 4.5), 0.26, -0.4 + 0.2 * i)

mx.narrate()
mx.write(sys.argv[1] if len(sys.argv) > 1 else 'build/audio.wav', fade_out=2.5)
