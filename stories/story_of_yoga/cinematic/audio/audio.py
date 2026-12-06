# Score and sound for "योग की कहानी". A tanpura-like drone on D all the way, a slow five-note tune over it (D E F# A B),
# and one colour for each age: river and birds, wind over the old city, a night fire, bells for the seven sages and the
# eight limbs, a soft hand drum under the sun salute, the sea, and the whole band for the park at the end.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from audiolib import *
B = beats(); cue = B['cues']; D = B['duration']; N = narration()
mx = Mix(D)
def said(i, f): return N[i]['t'] + N[i]['d'] * f            # the same rule as said() in 06_cast.js

# ---------------- music ----------------
bar = 4.0; prog = []; t = 0.3
while t < D - 2: prog.append((t, bar, 62, 'sus4' if int(t / bar) % 4 == 3 else 'add9')); t += bar
mx.pads(prog, 0.2, cut=1100, att=1.6, rel=2.4, lo=45, hi=69)
for p in prog:
    mx.music(p[0], lead(mf(38), bar, 0.3) * 0.5, 0.14)
    for k, (dt, n) in enumerate(((0.0, 57), (1.0, 62), (2.0, 62), (3.0, 50))): mx.music(p[0] + dt, pluck(mf(n), 2.6, 0.7), 0.1, -0.3 + 0.2 * k)
scale = [62, 64, 66, 69, 71, 74, 76, 78, 81]; tune = [0, 2, 3, 4, 3, 2, 4, 5, 4, 3, 2, 1, 2, 0, 3, 2]
def melody(t0, t1, inst, g, step=1.0, shift=0):
    t = t0; i = 0
    while t < t1:
        if tune[i % 16] != tune[(i - 1) % 16] or i % 4 == 0: mx.music(t, inst(mf(scale[tune[i % 16] + shift])), g, 0.2 * (-1) ** i)
        t += step * (2 if i % 8 == 7 else 1); i += 1
def drums(t0, t1, g=0.3, every=0.5):
    t = t0; i = 0
    while t < t1:
        mx.music(t, thud(0.5, 80 if i % 4 else 62, 0.35), g, -0.2)
        if i % 2: mx.music(t + every / 2, marimba(mf(50), 0.25), g * 0.5, 0.3)
        t += every; i += 1
melody(1.0, cue['seal'], lambda f: whistle(f, 1.6) * 0.6, 0.12, 1.0, 2)
melody(cue['word'] + 0.5, cue['adi'], lambda f: pluck(f, 2.2, 0.9), 0.15)
melody(cue['sutra'] + 0.5, said(5, 0.5), lambda f: kalimba(f, 2.0), 0.14)
melody(cue['hatha'] + 1.2, cue['ship'], lambda f: pluck(f, 2.0, 1.0), 0.16, 0.61, 2); drums(cue['hatha'] + 1.2, cue['ship'] - 0.5, 0.26, 0.61)
melody(cue['ship'] + 0.5, cue['kinds'], lambda f: lead(f, 1.4, 4.0) * 0.5, 0.1, 1.0, 1)
melody(cue['kinds'] + 0.5, cue['world'], lambda f: kalimba(f, 1.8), 0.15, 0.5, 1)
melody(cue['world'] + 0.5, D - 5, lambda f: pluck(f, 2.2, 1.0), 0.2, 0.5, 2); drums(cue['world'] + 2.5, D - 5, 0.32)

# ---------------- scenes ----------------
mx.bed(0, cue['seal'], meadow, 0.4); mx.bed(0, cue['seal'], lambda d: lp(brown(d), 900) * 0.25, 0.5)                      # birds and the river
mx.music(0.6, bell(mf(62), 6.0), 0.3)
mx.bed(cue['seal'], cue['word'], wind, 0.4)
mx.sfx(said(2, 0.2), whoosh(0.8, True, 0.3), 1, 0.0, 0.3); mx.sfx(said(2, 0.2) + 0.7, clunk(0.6), 1, 0.0, 0.3)             # the seal comes up
for k in range(4): mx.sfx(said(2, 0.4) + k * 0.28, click(0.7), 1, -0.2 + k * 0.1, 0.2)                                     # carving
mx.music(said(2, 0.86), marimba(mf(69), 0.8), 0.3); mx.music(said(2, 0.86) + 0.16, marimba(mf(75), 1.0), 0.3)              # the question mark
mx.bed(cue['word'], cue['adi'], night, 0.4); mx.bed(cue['word'], cue['adi'], lambda d: bp(noise(d), 1500, 6000) * (0.4 + 0.6 * (rng.random(len(tt(d))) > 0.9995)), 0.05)   # crickets and the fire
for k, f in enumerate((0.24, 0.5, 0.66)): mx.music(said(3, f), bell(mf(scale[k * 2] + 12), 3.0), 0.28, -0.3 + k * 0.3)
mx.sfx(said(3, 0.66), shimmer(2.4, 0.4, 86, 100, 12), 1, 0.0, 0.4)
mx.bed(cue['adi'], cue['sutra'], wind, 0.6)
for i in range(7): mx.music(said(4, 0.62) + i * 0.3, bell(mf(scale[i] + 12), 2.6), 0.22, -0.6 + i * 0.2)                   # seven stars, seven sages
mx.bed(cue['sutra'], cue['hatha'], room, 0.25)
for k in range(5): mx.sfx(cue['sutra'] + 1 + k * 1.1, rustle(0.5, 0.25), 1, -0.5)                                          # the stylus on the leaf
mx.sfx(said(5, 0.5), shimmer(1.4, 0.4, 84, 98, 12), 1, 0.3, 0.4)
for i in range(8): mx.music(said(5, 0.62 + i * 0.049), bell(mf(scale[i]), 2.4), 0.26, -0.2 + i * 0.1)                      # one bell for each limb
mx.bed(cue['hatha'], cue['ship'], wind, 0.25); mx.bed(cue['hatha'], cue['ship'], meadow, 0.25)
FLOW = ['mountain', 'namaste', 'up', 'fold', 'plank', 'cobra', 'dog', 'fold', 'up', 'namaste']
for i, p in enumerate(FLOW):
    t0 = cue['hatha'] + 1.2 + i * 1.22
    if t0 > cue['ship'] - 1: break
    if p in ('up', 'cobra'): mx.sfx(t0, breath(True, 0.8, 0.9), 1, 0.2, 0.2)
    if p in ('fold', 'dog'): mx.sfx(t0, breath(False, 0.8, 0.9), 1, 0.2, 0.2)
Ds = cue['kinds'] - cue['ship']
mx.bed(cue['ship'], cue['kinds'], lambda d: lp(brown(d), 700) * (0.6 + 0.4 * np.sin(tt(d) * 1.1)), 0.5)                    # the sea
mx.sfx(cue['ship'], lp(rumble(Ds, 1.0), 200) * 0.4, 0.3)
mx.sfx(cue['ship'] + 0.5, (lead(mf(41), 1.8, 0.5) + lead(mf(48), 1.8, 0.5)) * np.minimum(1, tt(1.8) * 3) * 0.5, 0.4, -0.3, 0.5)   # the ship's horn
mx.sfx(said(7, 0.42), rustle(0.5, 0.5), 1, 0.3); mx.music(said(7, 0.42) + 0.2, bell(mf(74), 3.0), 0.25, 0.3)
_t8 = N[8]['text']
for i, w in enumerate(('ताड़ासन', 'वृक्षासन', 'वीरभद्रासन', 'भुजंगासन', 'अधोमुख', 'पद्मासन', 'प्राणायाम', 'ध्यान')): mx.music(said(8, _t8.index(w) / len(_t8)) - 0.15, marimba(mf(scale[i]), 0.9), 0.3, -0.6 + (i % 4) * 0.4)   # one note as each practice appears
mx.bed(cue['kinds'], cue['world'], room, 0.2)
mx.bed(cue['world'], D, meadow, 0.4, fo=2.5)
mx.sfx(cue['world-say1'] + 0.2, breath(True, 1.0, 1.2), 1, 0.0, 0.4); mx.sfx(cue['world-say1'] + 2.4, breath(False, 1.0, 1.2), 1, 0.0, 0.4)
mx.music(said(10, 1) + 0.6, bell(mf(62), 6.0), 0.4); mx.sfx(said(10, 1) + 0.6, shimmer(3.0, 0.4, 86, 102, 12), 1, 0.0, 0.5)

mx.narrate()
mx.write(sys.argv[1] if len(sys.argv) > 1 else 'build/audio.wav', fade_out=2.5)
