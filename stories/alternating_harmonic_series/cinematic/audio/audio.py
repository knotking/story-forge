# Score + sound effects for "The Frog That Settles" (the alternating harmonic series). Calm and unhurried, kept under the voice:
# slow pads and a sparse plucked line by day, bells for the proof, a darker pad for the monster, a night bed and a lullaby at the end.
# Every hop is a soft plucked note: forward hops step up, backward hops step down, so the zig-zag can be heard settling.
# Run with: python3 -m storyforge cine alternating_harmonic_series audio   (it speaks the narration first, then runs this file)
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from audiolib import *

B = beats(); cue = B['cues']; D = B['duration']; NAR = narration(); ID = {k: i for i, k in enumerate(B.get('ids', []))}
mx = Mix(D)
def T0(k): return NAR[ID[k]]['t']
def T1(k): n = NAR[ID[k]]; return n['t'] + n.get('d', 4.0)
def said(k, f): n = NAR[ID[k]]; return n['t'] + n.get('d', 4.0) * f      # the moment a fraction of the way through spoken line k
def du(w): return min(0.62, max(0.22, 0.24 + w / 1500))                  # how long a hop of w pixels is in the air (mkHop in 06_cast.js)

def loop(t0, t1, bar, chords, lift=12):
    out = []; t = t0; i = 0
    while t < t1 - bar * 0.5: out.append((t, bar, chords[i % len(chords)][0] + lift, chords[i % len(chords)][1])); t += bar; i += 1
    return out

# ---------------- music: 60 bpm, one chord every four seconds ----------------
bar = 4.0
C_, F_, G_, Am, Dm, Em = 48, 53, 55, 57, 50, 52
day = [(C_, 'add9'), (Am, 'm7'), (F_, 'M7'), (G_, 'sus4')]
def section(a, b, chords, g=0.16, inst=pluck, arp=0.07, lo=62, hi=84, pat=(0, 2, 1, 3), cut=1300):
    pr = loop(cue[a] + 0.4, (cue[b] if b else D - 3.0) - 0.8, bar, chords)
    mx.pads(pr, g, cut=cut, att=1.8, rel=2.4)
    if arp: mx.arp(pr, bar / 4, arp, inst, lo, hi, pat)
    return pr
section('pond', 'harmonic', [(C_, 'add9'), (F_, 'M7')], arp=0.05, inst=kalimba)
section('harmonic', 'alternating', day)
section('alternating', 'pairs', [(F_, 'M7'), (C_, 'add9'), (Dm, 'm7'), (G_, 'sus4')], inst=kalimba)
section('pairs', 'more', day, arp=0.06, inst=marimba, lo=60, hi=79)
section('more', 'numbers', [(F_, 'M7'), (G_, 'M'), (Em, 'm7'), (Am, 'm7')], inst=kalimba)
section('numbers', 'monster', [(Am, 'm7'), (F_, 'M7')], arp=0.05, inst=bell, lo=72, hi=91, pat=(0, 2))
section('monster', 'lost', [(Dm, 'm7'), (Am, 'm7'), (F_, 'M7'), (C_, 'add9')], arp=0.05, cut=1000)
section('lost', 'end', [(Am, 'm7'), (F_, 'M7'), (C_, 'add9'), (G_, 'sus4')], arp=0.045, inst=bell, lo=69, hi=88, pat=(0, 3, 1))
section('end', None, [(C_, 'add9'), (F_, 'M7'), (C_, 'add9')], g=0.2, arp=0.06, inst=kalimba)
mx.pads([(D - 5.5, 5.2, C_ + 12, 'add9')], 0.22, cut=1400, att=1.5, rel=3.0, lo=48, hi=76)
for k, m in enumerate([72, 76, 79, 84]): mx.music(T1('m1') + 0.9 + k * 0.55, bell(mf(m), 4.0), 0.16, (-1) ** k * 0.3)

# ---------------- the pond ----------------
mx.bed(0, cue['numbers'], meadow, 0.16, fi=1.5, fo=3.0); mx.bed(0, cue['numbers'], wind, 0.06, fi=2.0, fo=3.0)
mx.bed(cue['numbers'] - 1.5, D, night, 0.22, fi=3.0, fo=3.0)
t = 2.0
while t < cue['numbers'] - 4: mx.sfx(t, chirp(0.16), 1, rng.uniform(-0.8, 0.8), 0.2); t += rng.uniform(5.0, 9.0)

# ---------------- the hops: a soft note and a softer landing ----------------
def hop(t, w, note, g=0.14, pan=0.0):
    mx.music(t, pluck(mf(note), 1.2), g, pan); mx.sfx(t + du(w), pop(0.16), 1, pan, 0.15)
# the sum written in the air at dawn: one bell per term
for k, f in enumerate([0.02, 0.27, 0.47, 0.66, 0.86]): mx.music(said('a2', f), bell(mf([72, 76, 79, 81, 84][k]), 2.4), 0.12, -0.3 + k * 0.15)
# Hob: 1, 1/2, 1/3 ... always upward
ts = [said('b1', 0.3), said('b1', 0.66), T1('b1') + 0.25, said('b3', 0.2)] + [said('b3', 0.4) + k * 0.36 for k in range(7)]
while ts[-1] + 0.34 < cue['alternating'] - 0.6: ts.append(ts[-1] + 0.34)
scale = [60, 62, 64, 67, 69, 72, 74, 76, 79, 81, 84]
for n, tm in enumerate(ts): hop(tm, 560 / (n + 1), scale[min(n, 10)] if n < 11 else 84 + (n % 2) * 2, 0.13 if n < 11 else 0.05, min(0.6, -0.5 + n * 0.1))
# Zig: forward, back, forward, back, the notes closing in on one pitch
ta = [said('c2', f) for f in (0.03, 0.29, 0.55, 0.8)] + [said('c3', 0.42) + k * 0.52 for k in range(8)]
for n in range(13, 23): ta.append(max(ta[-1] + 0.3, T0('c4') - 0.4 + (n - 13) * 0.3))
for n, tm in enumerate(ta):
    off = [12, -5, 7, -3, 5, -2, 4, -2, 3, -1, 2, -1][n] if n < 12 else (1 if n % 2 == 0 else 0)
    hop(tm, 1100 / (n + 1), 67 + off, 0.14 if n < 12 else 0.06, 0.0)
mx.music(said('c5', 0.3), bell(mf(79), 3.5), 0.18); mx.music(said('c5', 0.3) + 0.15, bell(mf(84), 3.5), 0.12)
# the page drifting down
mx.sfx(T0('d2') - 0.5, rustle(1.6, 0.14), 1, 0.3, 0.2); mx.sfx(T0('d2') + 1.7, rustle(0.3, 0.2), 1, 0.2)
# the pairs: two notes and a small bell for each gain
tp = [said('e2', 0.02), said('e2', 0.34), said('e3', 0.02), said('e3', 0.02) + 0.65, said('e3', 0.4), said('e3', 0.4) + 0.6] + [said('e3', 0.82) + k * 0.42 for k in range(6)]
mx.sfx(cue['pairs'] + 0.25, whoosh(0.5, False, 0.08), 1, 0.0)
for n, tm in enumerate(tp):
    hop(tm, 1100 / (n + 1), 67 + [12, -5, 7, -3, 5, -2, 4, -2, 3, -1, 2, -1][n], 0.12 if n < 6 else 0.06)
    if n % 2: mx.music(tm + du(1100 / (n + 1)) + 0.1, bell(mf(84 + n // 2), 2.2), 0.13 if n < 6 else 0.06, 0.2)
# the comparison and the squares: a soft knock for each "less than", a ripple for each pad that sinks
for f in (0.12, 0.45, 0.79): mx.music(said('f2', f), marimba(mf(72), 1.0), 0.14)
for k in range(7): mx.sfx(T0('g1') - 0.2 + k * 0.3, pop(0.1), 1, -0.6 + k * 0.2)
mx.music(said('g1', 0.6), bell(mf(76), 3.0), 0.15)
for k in range(3): mx.sfx(said('g2', 0.08) + k * 0.24 + 0.3, splash(0.12, 0.7), 1, -0.3 + k * 0.3, 0.2)
mx.music(said('g2', 0.82), bell(mf(79), 3.5), 0.17); mx.music(said('g2', 0.82) + 0.15, bell(mf(84), 3.5), 0.11)
# the wall: stones set down, then small steps towards the spot
for k in range(4): mx.sfx(T0('h1') - 0.4 + k * 0.2, clunk(0.14), 1, 0.4)
for k in range(8): mx.music(said('h1', 0.3) + k * 0.42, pluck(mf(72 + min(k, 4)), 0.8), 0.07 - k * 0.006)
mx.music(said('h2', 0.62), bell(mf(84), 3.5), 0.17)
# new sums, and the names
for tm in (T0('i1') + 0.1, said('i1', 0.46), said('i2', 0.2)): mx.music(tm, kalimba(mf(79), 2.0), 0.14)
for k, f in enumerate([0.13, 0.38, 0.7]): mx.music(said('i4', f), bell(mf([72, 76, 79][k]), 2.6), 0.14, -0.4 + k * 0.4)
# the computer check: a tick for each row, quieter each time, like the gap
for k, lid in enumerate(['j2', 'j3', 'j4']): mx.sfx(said(lid, 0.5), click(0.3 / (k + 1)), 1, 0.2); mx.music(said(lid, 0.5), bell(mf(88 + k * 3), 2.0), 0.12 / (k + 1), 0.2)
# the monster: a low rumble as it rises, a stone for every step, and it shrinks
mx.sfx(said('k1', 0.5), rumble(2.2, 0.22), 1, 0.4, 0.2); mx.music(said('k1', 0.5), pad([mf(38), mf(44)], 3.0, att=0.8, rel=1.5, cut=500), 0.2)
for k in range(4): mx.sfx(said('k2', 0.62) + k * 0.32, clunk(0.14), 1, -0.2 + k * 0.15); mx.music(said('k2', 0.62) + k * 0.32, marimba(mf([60, 64, 67, 72][k]), 1.2), 0.13)
for k in range(4): hop(said('k3', 0.12) + k * 0.95, 180, [64, 67, 72, 76][k], 0.11, -0.2 + k * 0.15)
mx.music(said('k4', 0.55), bell(mf(79), 3.0), 0.15)
# lost and found: paper falling, then the pearl
t = said('l1', 0.45)
while t < T1('l2') + 0.8: mx.sfx(t, rustle(0.5, 0.1), 1, rng.uniform(-0.6, 0.6), 0.2); t += rng.uniform(0.5, 1.1)
mx.sfx(said('l3', 0.5), shimmer(2.4, 0.16, 84, 98, 12), 1, 0.0, 0.4); mx.music(said('l3', 0.5) + 1.0, bell(mf(88), 4.0), 0.18)
# the end: the zig-zag lights up again, very quietly
for n in range(10): mx.music(T0('m1') + 0.1 + n * 0.2, pluck(mf(67 + [12, -5, 7, -3, 5, -2, 4, -2, 3, -1][n]), 1.4), 0.07)

mx.narrate()            # the narration lines from beats.json; music and effects duck under them
mx.write(sys.argv[1] if len(sys.argv) > 1 else 'build/audio.wav', fade_out=3.0)
