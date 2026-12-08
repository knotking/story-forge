# Score + sound effects for "Mathematics or Music?". The score does some of the telling: one small original tune in D, plucked on
# Nilo's gourd lute one note to a beat, so every pluck drawn is a pluck heard. The beat quickens and slows for the cockatoo; three
# notes sound for the three particles, two for zero and one, one note over and over for addition; then the whole tune, with harmony.
# Run with: python3 -m storyforge cine mathematics_or_music audio   (it speaks the narration first, then runs this file)
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from audiolib import *

B = beats(); cue = B['cues']; D = B['duration']; NAR = narration(); TP = B['tempo']; BEAT = TP['tune']
mx = Mix(D)
def said(i, f): n = NAR[i]; return n['t'] + n.get('d', 5.0) * f          # the moment a fraction of the way through spoken line i
def beats_in(t0, t1, step):                                               # the same list as beatsIn() in 07_world.js
    out = []; t = t0
    while t < t1 - 1e-6: out.append(t); t += step
    return out
def chalk_snd(d, g=0.18):                                                  # a stroke of chalk: a soft scrape with a tap at its start
    r = rustle(d, g); c = click(g * 0.5); n = min(len(r), len(c)); r[:n] += c[:n]; return r
def bars(t0, t1, chords, bar=BEAT * 4, lift=12):
    out = []; t = t0; i = 0
    while t < t1 - bar * 0.4: out.append((t, bar, chords[i % len(chords)][0] + lift, chords[i % len(chords)][1])); t += bar; i += 1
    return out

# the tune: sixteen notes, one to a beat (D major, five notes of the scale and no more)
TUNE = [74, 78, 76, 81, 78, 83, 81, 78, 76, 81, 78, 74, 71, 74, 76, 74]
def lute(times, g=0.3, pan=0.1, start=0, bright=1.0):
    for i, t in enumerate(times): mx.music(t, pluck(mf(TUNE[(i + start) % 16]), 1.8, bright), g * (1.0 if i % 4 == 0 else 0.82), pan)
D_, G_, A_, Bm, Em = 50, 43, 45, 47, 52
HOME = [(D_, 'add9'), (Bm, 'm7'), (G_, 'M7'), (A_, 'sus4')]

# ---------------- 1. the hill: morning air, chalk on slate, and then the first notes of the lute ----------------
mx.bed(0, cue['define'], meadow, 0.3, fi=1.0, fo=1.5); mx.bed(0, cue['define'], wind, 0.16, fi=1.5, fo=1.5)
for k in range(4): mx.sfx(0.9 + k * 3.1, chirp(0.3), 1, rng.uniform(-0.8, 0.8))
mx.pads([(0.3, cue['define'] - 0.3, D_ + 12, 'add9')], 0.2, cut=1300, att=2.5, rel=2.5)
t = 1.1
while t < 6.3: mx.sfx(t, chalk_snd(0.14, 0.16), 1, -0.25); t += rng.uniform(0.3, 0.7)
P1 = beats_in(said(1, 0.52), cue['define'] - 0.3, BEAT); lute(P1, 0.32, 0.25)

# ---------------- 2. the definition: a slow marimba, a bell for each line written ----------------
mx.bed(cue['define'], cue['symbols'], meadow, 0.2); 
d2 = bars(cue['define'] + 0.4, cue['symbols'] - 1.0, [(G_, 'M7'), (D_, 'add9'), (Bm, 'm7'), (A_, 'sus4')])
mx.pads(d2, 0.2, cut=1400, att=1.2, rel=2.0); mx.arp(d2, BEAT, 0.09, marimba, 62, 81, (0, 2, 1, 3))
th = said(2, 0.14)
for t0, n in [(th, 0), (said(2, 0.62), 1), (said(3, 0.2), 2), (said(3, 0.74), 3)]:
    t = t0
    while t < t0 + 1.0: mx.sfx(t, chalk_snd(0.12, 0.16), 1, 0.1); t += rng.uniform(0.12, 0.26)
    if n: mx.music(t0 + 1.15, bell(mf([0, 78, 81, 86][n]), 2.6), 0.22, 0.2)

# ---------------- 3. the wall of symbols: the same marimba in a minor shade, chalk everywhere, a man's unease ----------------
mx.bed(cue['symbols'], cue['cradle'], room, 0.2)
d3 = bars(cue['symbols'] + 0.4, cue['cradle'] - 1.0, [(Bm, 'm7'), (Em - 12, 'm7'), (Bm, 'madd9'), (G_, 'M7')])
mx.pads(d3, 0.2, cut=1100, att=1.5, rel=2.0); mx.arp(d3, BEAT, 0.08, marimba, 59, 78, (0, 3, 1, 2))
t = cue['symbols'] + 0.6
while t < said(4, 0.42): mx.sfx(t, rustle(0.12, 0.14), 1, -0.4); t += rng.uniform(0.2, 0.45)
for i in range(8, 14): mx.sfx(said(4, 0.2) + (i - 8) * 0.75, chalk_snd(0.25, 0.2), 1, 0.2)
for i in range(14, 24): mx.sfx(said(5, 0.02) + (i - 14) * 0.3, chalk_snd(0.18, 0.22), 1, rng.uniform(-0.2, 0.6))
for i in range(3): mx.sfx(said(5, 0.08) + i * 0.4, boing(240 + i * 40, 0.16, 0.3), 1, 0.3)
mx.music(said(5, 0.4), pad(chord(Bm + 12, 'm7', 47, 66), 4.5, 1.5, 2.0, 700), 0.2)
mx.sfx(said(5, 0.46), step('grass', 0.5), 1, 0.3); mx.sfx(said(5, 0.46) + 0.3, step('grass', 0.4), 1, 0.35)

# ---------------- 4. the cradle: the lute alone; its beat quickens and slows again, and the bird keeps it ----------------
mx.bed(cue['cradle'], cue['festival'], room, 0.16); mx.bed(cue['cradle'], cue['festival'], meadow, 0.1)
fast, slow, end = said(7, 0.5), said(7, 1) + 1.3, cue['festival'] - 0.5
CB = []; t = cue['cradle'] + 0.7
while t < end: CB.append(t); t += TP['fast'] if fast <= t < slow else TP['slow']
lute(CB, 0.36, -0.3)
mx.pads([(cue['cradle'] + 0.3, cue['festival'] - cue['cradle'] - 0.6, D_ + 12, 'add9')], 0.16, cut=1200, att=2.0, rel=2.0)
wake = said(6, 0.5); mx.music(wake + 0.3, bell(mf(86), 2.5), 0.22, 0.1); mx.music(wake + 0.5, bell(mf(90), 2.5), 0.18, 0.15)
for i, b in enumerate(CB):
    if b > said(7, 0) - 0.6: mx.sfx(b + 0.02, click(0.32), 1, 0.5, 0.15)                      # the bird's bob, on the beat
mx.sfx(fast + 0.3, chirp(0.4), 1, 0.5)

# ---------------- 5. the festival: lute, frame drum and a flute, under lanterns ----------------
mx.bed(cue['festival'], cue['string'], night, 0.28, fi=1.5, fo=1.5)
FB = beats_in(cue['festival'] + 0.6, cue['string'] - 0.2, BEAT); lute(FB, 0.3, 0.0)
for i, b in enumerate(FB):
    if i % 2 == 0: mx.sfx(b, thud(0.3, 90, 0.4), 1, -0.3, 0.2)
    else: mx.sfx(b, shaker(0.16), 1, -0.3)
d5 = bars(FB[0], cue['string'] - 1.0, HOME)
mx.pads(d5, 0.2, cut=1500, att=1.0, rel=1.8); mx.bassline(d5, 0.12, dec=2.4)
for k, (t0, d, root, q) in enumerate(d5): mx.music(t0, lead(mf([86, 83, 81, 85][k % 4]), d * 0.92, 4.5), 0.07, 0.35)       # the flute: one long note to a bar
for n in beats_in(said(9, 0.05), cue['string'] - 3, BEAT * 2): mx.music(n + 2.2, bell(mf(90), 2.4), 0.14, rng.uniform(-0.5, 0.5))
for b in FB:
    if said(11, 0.2) < b < cue['string'] - 0.8: mx.sfx(b, clap(0.16), 1, rng.uniform(-0.6, 0.6))

# ---------------- 6. the string: the lute alone and close; every chalk picture has its sound ----------------
PS = beats_in(cue['string'] + 0.9, cue['swap'] - 0.2, BEAT)
t_r, t_w, t_t, t_c = said(13, 0.12), said(13, 0.52), said(14, 0.05), said(14, 0.62)
for i, b in enumerate(PS):
    if t_t + 0.4 < b < t_t + 2.3: continue                                                     # the string is being tuned
    mx.music(b, pluck(mf(74 if b < t_c + 0.7 else [81, 76, 78, 74][min(3, sum(1 for p in PS if t_c + 0.7 <= p < b))]), 2.0), 0.4, -0.2)
    if b >= t_r and sum(1 for p in PS if t_r <= p <= b) <= 8: mx.sfx(b + 0.02, click(0.3), 1, -0.4)
mx.music(t_w, whistle(mf(74), 1.6), 0.1, -0.1)                                                 # the sound wave: one pure tone
for k, cents in enumerate([-90, -55, -25, 0]): mx.music(t_t + 0.55 + k * 0.5, pluck(mf(74) * 2 ** (cents / 1200), 1.6), 0.36, 0.2); mx.sfx(t_t + 0.4 + k * 0.5, creak(0.25, 0.1), 1, 0.5)
mx.music(t_t + 2.15, bell(mf(86), 2.5), 0.2, 0.3)
mx.pads([(cue['string'] + 0.3, cue['swap'] - cue['string'] - 0.5, D_ + 12, 'sus2')], 0.12, cut=1100, att=2.0, rel=2.0)

# ---------------- 7. the swap: his line and hers become one; then she plays, and he counts ----------------
mx.bed(cue['swap'], cue['blocks'], meadow, 0.24); mx.bed(cue['swap'], cue['blocks'], wind, 0.1)
ts = said(16, 0.14)
PW1 = beats_in(cue['swap'] + 0.6, ts - 0.3, BEAT); PW2 = beats_in(ts + 1.7, cue['blocks'] - 0.2, BEAT)
lute(PW1, 0.32, 0.3); lute(PW2, 0.26, -0.3, start=0, bright=0.8)
d7 = bars(cue['swap'] + 0.4, cue['blocks'] - 1.0, HOME); mx.pads(d7, 0.18, cut=1400, att=1.2, rel=2.0)
mx.music(said(15, 0.12), whistle(mf(86), said(15, 0.94) - said(15, 0.12)), 0.05, -0.3)          # her chalk line, a pure tone, joining his
mx.sfx(said(15, 0.6), shimmer(2.2, 0.3, 84, 98, 14), 1, 0.0, 0.4); mx.music(said(15, 0.94), bell(mf(86), 3.0), 0.24)
mx.sfx(ts, whoosh(1.1, True, 0.16), 1, 0.0, 0.2)
for b in PW2[:4]: mx.sfx(b + 0.05, click(0.25), 1, 0.4)

# ---------------- 8. building blocks: three notes, two notes, one note ----------------
d8 = bars(cue['blocks'] + 0.3, cue['one'] - 1.0, [(Bm, 'madd9'), (G_, 'M7'), (D_, 'add9'), (A_, 'sus4')], BEAT * 8)
mx.pads(d8, 0.22, cut=1100, att=2.5, rel=3.0, lo=47, hi=71)
mx.sfx(cue['blocks'] + 0.3, shimmer(3.0, 0.25, 80, 96, 12), 1, 0.0, 0.4); mx.sfx(said(17, 0.5), whoosh(2.4, True, 0.1), 1, 0.0, 0.3)
THREE = [62, 69, 78]
for k, f in enumerate([0.4, 0.49, 0.58]): mx.music(said(18, f), bell(mf(THREE[k]), 3.0), 0.3, -0.4 + k * 0.4); mx.sfx(said(18, f), pop(0.3), 1, -0.4 + k * 0.4)
for k in range(3): mx.music(said(18, 1) + 0.9, bell(mf(THREE[k]), 3.5), 0.2, -0.4 + k * 0.4)                            # the atom: the three together
sw0, sw1 = said(19, 0) - 0.3, said(19, 0.6); k = 0; t = sw0
while t < sw1: mx.music(t, kalimba(mf(62 if k % 2 == 0 else 74), 0.5), 0.14, -0.5); t += 0.17; k += 1                  # zero, one, zero, one
mx.music(said(19, 0.76), bell(mf(62), 3.0), 0.3, 0.2); mx.music(said(19, 0.92), bell(mf(74), 3.0), 0.3, 0.5)
ADD = beats_in(said(20, 0.16), said(20, 0.16) + 21 * 0.24, 0.24)
row = 0; left = 1
for b in ADD:                                                                                                         # one more, and one more: the same step, a note higher for each new row
    mx.music(b, kalimba(mf([62, 64, 66, 69, 71, 74][row]), 0.6), 0.16, 0.3); left -= 1
    if left == 0: row += 1; left = row + 1
mx.music(said(20, 0.84), bell(mf(78), 3.0), 0.26, -0.4)
te = said(21, 0) - 0.3
for i in range(3): mx.music(te + 0.3 + i * 0.4, bell(mf(THREE[i] + 12), 2.5), 0.16, -0.4 + i * 0.4)
mx.sfx(said(21, 0.5), shimmer(2.6, 0.3, 82, 98, 14), 1, 0.0, 0.4); mx.music(said(21, 0.82), bell(mf(81), 3.5), 0.26, 0.2)

# ---------------- 9. one language: night; the whole tune, with harmony; a bell for every note and number on the staff ----------------
mx.bed(cue['one'], cue['school'], night, 0.34, fi=1.5, fo=2.0)
P9 = beats_in(cue['one'] + 0.8, cue['school'] - 0.3, BEAT); lute(P9, 0.3, 0.25)
d9 = bars(P9[0], cue['school'] - 1.0, HOME); mx.pads(d9, 0.24, cut=1500, att=1.2, rel=2.2); mx.bassline(d9, 0.12, dec=2.2)
mx.sfx(said(22, 0.26), shimmer(3.2, 0.3, 80, 98, 14), 1, -0.3, 0.4)
RID = [81, 74, 83, 78, 86, 76, 88, 74, 90, 86]
for i in range(10): mx.music(said(22, 0.4) + i * 0.56, bell(mf(RID[i]), 2.6), 0.15, -0.6 + i * 0.06)
N9 = [p for p in P9 if p >= said(23, 0.1)][:4]
for j, p in enumerate(N9): mx.sfx(p + 0.9, click(0.2), 1, -0.2); mx.music(p + 0.9, kalimba(mf(86), 1.2), 0.2, -0.2)
for i in range(9): mx.music(said(24, 0) + 1.3 + (8 - i) * 0.38, kalimba(mf([86, 90, 93][i % 3]), 1.0), 0.1, -0.6)

# ---------------- 10. the school: the tune again, and the children clap it ----------------
mx.bed(cue['school'], cue['village'], meadow, 0.3, fi=1.0, fo=1.5)
PB = beats_in(cue['school'] + 0.7, cue['village'] - 0.2, BEAT); lute(PB, 0.3, 0.4)
for i, b in enumerate(PB): mx.sfx(b, clap(0.2), 1, 0.1, 0.1); mx.music(b, marimba(mf(TUNE[i % 16] - 12), 0.8), 0.12, -0.4)
d10 = bars(PB[0], cue['village'] - 1.0, HOME); mx.pads(d10, 0.18, cut=1600, att=1.0, rel=1.8)
for k in range(3): mx.sfx(cue['school'] + 1.2 + k * 4.1, chirp(0.3), 1, rng.uniform(-0.8, 0.8))

# ---------------- 11. the village: everyone, and the tune comes home ----------------
mx.bed(cue['village'], D, night, 0.22, fi=1.5, fo=3.0); mx.bed(cue['village'], D, wind, 0.1, fi=1.5, fo=3.0)
PV = beats_in(cue['village'] + 0.6, D - 3.0, BEAT); lute(PV, 0.3, 0.1)
d11 = bars(PV[0], D - 4.5, HOME); mx.pads(d11, 0.24, cut=1700, att=1.0, rel=2.2); mx.bassline(d11, 0.13, dec=2.2); mx.arp(d11, BEAT / 2, 0.07, kalimba, 66, 90, (0, 2, 1, 3))
for i, b in enumerate(PV):
    if i % 2 == 0: mx.sfx(b, thud(0.26, 90, 0.4), 1, -0.3, 0.2)
    else: mx.sfx(b, clap(0.12), 1, rng.uniform(-0.5, 0.5))
for i in range(6): mx.music(said(27, 0.08) + i * 0.42, bell(mf([78, 81, 83, 86, 88, 90][i]), 2.2), 0.12, -0.4 + i * 0.1)
mx.pads([(D - 4.8, 4.6, D_ + 12, 'add9')], 0.3, cut=1500, att=1.5, rel=3.0, lo=50, hi=78)
for k, m in enumerate([74, 78, 81, 86]): mx.music(D - 4.4 + k * 0.5, bell(mf(m), 4.0), 0.22, (-1) ** k * 0.3)

mx.narrate()            # the narration lines from beats.json; music and effects duck under them
mx.write(sys.argv[1] if len(sys.argv) > 1 else 'build/audio.wav', fade_out=2.4)
