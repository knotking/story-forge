# Score + sound effects for "The Financial Bombs of Autumn 2026": sober and unhurried, always under the voice.
# A slow pad and a few bell notes for the meadow and the basket, wind on the mountain, one soft low thud for each shock
# (never an explosion), a darker pad in the valley, a small rise for the bounce, and the opening chords again at the end.
# Run with: python3 -m storyforge cine financial_bombs_autumn_2026 audio   (it speaks the narration first, then runs this file)
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from audiolib import *

B = beats(); cue = B['cues']; D = B['duration']; NAR = narration()
mx = Mix(D)
def st(name): return cue['s-' + name]
SEQ = sorted([k[2:] for k in cue if k.startswith('s-')], key=st)
def en(name): i = SEQ.index(name); return st(SEQ[i + 1]) if i < len(SEQ) - 1 else D
def ln(name): return next((i for i, n in enumerate(NAR) if n['t'] >= st(name) - 1e-6), 0)      # the first line spoken in a shot
def sd(name, k, f): n = NAR[ln(name) + k]; return n['t'] + n.get('d', 5.0) * f                  # a moment in the k-th line of a shot
# when each bomb lands: the same rule as EV in 07_world.js
LAND = {i: max(sd(i, 0, f), st(i) + 2.2) for i, f in [('rates', 0.55), ('oil', 0.3), ('tech', 0.33), ('vote', 0.3), ('nvidia', 0.4), ('bank', 0.25), ('jobs', 0.3), ('dec4', 0.2)]}

def loop(t0, t1, bar, chords, lift=12):
    out = []; t = t0; i = 0
    while t < t1 - bar * 0.5: out.append((t, bar, chords[i % len(chords)][0] + lift, chords[i % len(chords)][1])); t += bar; i += 1
    return out

# ---------------- music: 54 bpm, long bars ----------------
bar = 60 / 54 * 4
C_, F_, G_, Am, Dm, Em = 48, 53, 55, 57, 50, 52
def bells(prog, notes, g=0.14, every=2):
    for k, (t0, d, root, q) in enumerate(prog):
        if k % every == 0: mx.music(t0 + 0.4, bell(mf(notes[(k // every) % len(notes)]), 4.0), g, (-1) ** k * 0.25)
# the meadow and the basket: warm, plain
home = loop(0.4, st('summit') - 1, bar, [(F_, 'M7'), (C_, 'add9'), (Dm, 'm7'), (C_, 'add9')])
mx.pads(home, 0.24, cut=1300, att=1.6, rel=2.4); bells(home, [72, 76, 69, 67], 0.15, 1)
# the summit and October: still bright, a little uneasy
octo = loop(st('summit') + 0.3, st('vote') - 1, bar, [(C_, 'add9'), (Am, 'm7'), (F_, 'M7'), (G_, 'sus4')])
mx.pads(octo, 0.22, cut=1200, att=1.6, rel=2.4); mx.bassline(octo, 0.1, dec=2.0); bells(octo, [79, 76, 72, 74], 0.11)
# November down to the valley: minor, lower
nov = loop(st('vote') + 0.3, st('bank') - 1, bar, [(Am, 'm7'), (Dm, 'm7'), (Am, 'madd9'), (Em, 'm7')])
mx.pads(nov, 0.24, cut=900, att=2.0, rel=2.6, lo=45, hi=66); mx.bassline(nov, 0.12, dec=1.8); bells(nov, [69, 65, 64, 62], 0.1)
# after the low: still minor, moving again
late = loop(st('bank') + 0.3, st('bounce') - 1, bar, [(Dm, 'm7'), (Am, 'm7'), (F_, 'M7'), (Em, 'm7')])
mx.pads(late, 0.22, cut=1000, att=1.8, rel=2.4); mx.bassline(late, 0.1, dec=2.0); bells(late, [65, 69, 72, 67], 0.1)
# the bounce: a small rise; then the weather ahead, unresolved
up = loop(st('bounce') + 0.3, st('fed') - 1, bar, [(F_, 'M7'), (G_, 'sus4')])
mx.pads(up, 0.24, cut=1400, att=1.4, rel=2.2)
for k, m in enumerate([65, 69, 72, 76, 79]): mx.music(sd('bounce', 0, 0.3) + k * 0.55, pluck(mf(m), 1.8), 0.2, -0.3 + k * 0.15)
fed = loop(st('fed') + 0.3, st('fund') - 1, bar, [(G_, 'sus4'), (Em, 'm7'), (G_, 'sus2')])
mx.pads(fed, 0.24, cut=900, att=2.0, rel=2.6, lo=43, hi=66); mx.bed(st('fed'), st('fund'), rumble, 0.1, fi=2.0, fo=2.0)
# the baskets: the opening chords again, with a slow plucked figure, and home at the end
bask = loop(st('fund') + 0.3, st('end') - 1, bar, [(F_, 'M7'), (C_, 'add9'), (Dm, 'm7'), (G_, 'sus4')])
mx.pads(bask, 0.22, cut=1300, att=1.6, rel=2.4); mx.arp(bask, bar / 4, 0.07, pluck, 60, 79, (0, 2, 1, 3)); mx.bassline(bask, 0.09, dec=2.0)
end = loop(st('end') + 0.3, D - 6, bar, [(F_, 'M7'), (G_, 'sus4'), (C_, 'add9')])
mx.pads(end, 0.26, cut=1500, att=1.4, rel=2.4); bells(end, [72, 74, 76], 0.15, 1)
mx.pads([(D - 6.2, 6.0, C_ + 12, 'add9')], 0.3, cut=1400, att=1.5, rel=3.5, lo=48, hi=76)
for k, m in enumerate([72, 76, 79]): mx.music(D - 5.6 + k * 0.7, bell(mf(m), 4.5), 0.2, (-1) ** k * 0.3)

# ---------------- places ----------------
for a, b in [(0, st('summit')), (st('fund'), st('end'))]:
    mx.bed(a, b, meadow, 0.2, fi=1.5, fo=1.5); mx.bed(a, b, wind, 0.1, fi=1.5, fo=1.5)
for a, b, g in [(st('summit'), st('fund'), 0.26), (st('end'), D, 0.24)]: mx.bed(a, b, wind, g, fi=1.5, fo=2.5)
mx.bed(st('fed'), st('fund'), wind, 0.18, fi=2.0, fo=2.0)

# ---------------- effects ----------------
# the meadow: one egg into the basket; the list writing itself; eggs filling the basket; the big ones growing
tE = sd('meet', 1, 0.5); mx.sfx(tE - 0.05, whoosh(0.4, True, 0.1), 1, 0.3); mx.sfx(tE + 0.5, click(0.35), 1, 0.2); mx.music(tE + 0.55, bell(mf(84), 2.5), 0.16, 0.2)
tA = sd('list', 0, 0.1)
for i in range(9): mx.sfx(tA + 0.5 + i * 0.24, rustle(0.2, 0.16), 1, -0.1)
mx.sfx(sd('list', 0, 0.74), clunk(0.3), 1, 0.0)
tF = sd('basket', 0, 0.42); k = 0; t = tF
while t < sd('basket', 0, 1.0) + 0.6: mx.sfx(t, click(0.16 + 0.08 * (k % 3)), 1, 0.3 + 0.1 * (k % 2)); t += 0.13 + 0.05 * (k % 4); k += 1
tB = sd('basket', 1, 0.5); mx.sfx(tB, creak(0.7, 0.14), 1, 0.3); mx.music(tB + 0.3, bell(mf(67), 3.0), 0.16, 0.3)
# the summit: a clear bell at the record
mx.music(sd('summit', 0, 0.66), bell(mf(84), 4.0), 0.2, 0.1); mx.music(sd('summit', 0, 0.66) + 0.15, bell(mf(79), 4.0), 0.14, -0.1)
# the shocks: a faint falling air, then one soft low thud and a little settling earth. No bang.
for i, tl in LAND.items():
    mx.sfx(tl - 0.75, whoosh(0.75, False, 0.1), 1, 0.2, 0.2)
    mx.sfx(tl, thud(0.6, 46, 1.0), 1, 0.15, 0.25); mx.sfx(tl + 0.02, rumble(1.3, 0.12), 1, 0.15); mx.sfx(tl + 0.25, rustle(0.6, 0.1), 1, 0.2)
    mx.sfx(tl + 0.5, whoosh(2.6, True, 0.05), 1, 0.5, 0.3)          # the fog rolling back
# 5 November: the cliff shown; the valley: a low note; the measuring lines
mx.sfx(sd('vote', 1, 0.3), whoosh(2.6, True, 0.06), 1, 0.5, 0.3); mx.music(sd('vote', 1, 0.45), bell(mf(57), 4.0), 0.18)
mx.sfx(sd('low', 0, 0.2), whoosh(3.0, True, 0.06), 1, 0.5, 0.3); mx.music(sd('low', 0, 0.62), bell(mf(52), 5.0), 0.2); mx.music(sd('low', 1, 0.14), bell(mf(57), 4.0), 0.14, 0.3)
mx.music(sd('bounce', 0, 0.72), bell(mf(84), 3.5), 0.16, 0.2)
# the baskets: the ten lit, the basket dipping, the second basket set down, the posts moving
mx.sfx(sd('ten', 0, 0.08), shimmer(1.6, 0.2, 80, 92, 10), 1, 0.2, 0.3); mx.sfx(sd('ten', 0, 0.74) + 0.25, thud(0.3, 60, 0.5), 1, 0.3); mx.sfx(sd('ten', 0, 0.74) + 0.3, creak(0.5, 0.12), 1, 0.3)
mx.sfx(sd('equal', 0, 0.12) + 0.4, clunk(0.3), 1, 0.3)
tw = sd('week', 0, 0.2); ty = sd('year', 1, 0.1)
for t0, p in [(tw, -0.4), (sd('week', 0, 0.62), 0.4), (ty, -0.4), (sd('year', 1, 0.6), 0.4)]: mx.sfx(t0, creak(0.9, 0.12), 1, p, 0.1)
mx.music(sd('year', 1, 0.22), bell(mf(76), 3.5), 0.14, -0.3); mx.music(sd('year', 1, 0.72), bell(mf(79), 3.5), 0.14, 0.3)

mx.narrate()            # the narration lines from beats.json; music and effects duck under them
mx.write(sys.argv[1] if len(sys.argv) > 1 else 'build/audio.wav', fade_out=2.6)
