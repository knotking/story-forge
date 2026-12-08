# Score and sound effects for "कृष्ण की कथा". A tanpura-like drone on D all the way; a flute-like lead (bansuri) and plucked strings over it;
# a soft hand drum for Gokul, Vrindavan and the festival; rain, thunder and the river for the night of the birth; cow bells and birds for
# Vrindavan; the sea for Dwarka; a conch and far drums for Kurukshetra. Every time comes from beats.json and every line length from the
# voice manifest (through narration()), with the same fractions the pictures use, so the sound follows the words when they change.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from audiolib import *
_N = {round(n['t'], 2): n['d'] for n in narration()}
B = beats(); cue = B['cues']; D = B['duration']
def ln(shot, k=1): return _N.get(round(cue[f'{shot}-s{k}'], 2), 6.0)             # how long that narration line is
def at(shot, k=None, f=0.0, dt=0.0): return (cue[shot] if k is None else cue[f'{shot}-s{k}'] + ln(shot, k) * f) + dt
def end(shot, k): return at(shot, k, 1.0)
mx = Mix(D)
T_END = end('festival', 2) + 0.5

# ---------------- the drone and the tunes ----------------
def tanpura(t0, t1, g=0.10):
    t = t0
    while t < t1 - 1:
        for k, m in enumerate((57, 62, 62, 50)): mx.music(t + k * 0.9, pluck(mf(m), 3.4, 0.6), g * (1.0 if k != 3 else 1.2), (-0.3, 0.2, 0.3, -0.1)[k])
        t += 3.6
tanpura(0.2, cue['prison']); tanpura(cue['prison'], cue['gokul'], 0.05); tanpura(cue['gokul'], cue['kaliya']); tanpura(cue['kaliya'], cue['radha'], 0.05)
tanpura(cue['radha'], cue['forest']); tanpura(cue['forest'], cue['festival'], 0.06); tanpura(cue['festival'], D - 3)
prog = []; t = 0.3
while t < D - 3: prog.append((t, 7.2, 62, 'sus4' if int(t / 7.2) % 4 == 3 else 'add9')); t += 7.2
mx.pads(prog, 0.14, cut=1000, att=2.0, rel=3.0, lo=45, hi=69)
BRIGHT = [62, 64, 66, 69, 71, 74, 76, 78, 81, 83]      # sa re ga pa dha: a bright five-note scale
SAD = [62, 63, 65, 69, 70, 74, 75, 77, 81, 82]         # flattened re, ga and dha for the dark and the sorrowful scenes
TUNE = [0, 2, 3, 4, 3, 2, 4, 5, 4, 3, 2, 1, 2, 0, 3, 2]; TUNE2 = [4, 5, 7, 5, 4, 3, 4, 2, 3, 4, 5, 4, 3, 2, 1, 0]
def bansuri(f, d): return whistle(f, d) * 0.6 + lead(f, d, 4.5) * 0.25
def melody(t0, t1, inst, g, step=1.0, scale=BRIGHT, tune=TUNE, shift=0, hold=1.6):
    t = t0; i = 0
    while t < t1 - 0.5:
        n = tune[i % 16]
        if n != tune[(i - 1) % 16] or i % 4 == 0: mx.music(t, inst(mf(scale[n + shift]), step * hold), g, 0.25 * (-1) ** i)
        t += step * (2 if i % 8 == 7 else 1); i += 1
def tabla(t0, t1, g=0.2, step=0.5):
    t = t0; i = 0
    while t < t1 - 0.3:
        if i % 8 in (0, 3, 6): mx.music(t, thud(0.5, 78, 0.3), g, -0.2)
        if i % 8 in (2, 4, 5, 7): mx.music(t, marimba(mf(62 if i % 8 != 5 else 69), 0.22), g * 0.55, 0.3)
        if i % 8 == 0: mx.music(t, thud(0.6, 58, 0.45), g * 0.8, -0.1)
        t += step; i += 1
def fardrums(t0, t1, g=0.3):
    t = t0; i = 0
    while t < t1 - 0.3:
        mx.music(t, timp(mf(38 if i % 4 == 0 else 45), 0.6, 1.2), g * (1.0 if i % 4 == 0 else 0.6), -0.2 if i % 2 else 0.2)
        t += 0.6; i += 1
def conch(t, d=2.6, g=0.4): mx.sfx(t, (lead(mf(57), d, 2.0) + 0.5 * lead(mf(64), d, 2.0)) * np.minimum(1, tt(d) * 3), g, 0.0, 0.5)
def temple_bell(t, m=74, g=0.3): mx.music(t, bell(mf(m), 4.0), g)
def rainbed(d): return 0.22 * bp(noise(d), 1800, 9000) + 0.12 * lp(noise(d), 400)
def river(d): t = tt(d); return (0.3 * bp(brown(d) + 0.3 * noise(d), 150, 1400)) * (0.75 + 0.25 * np.sin(2 * np.pi * t / 3.1))
def sea(d): t = tt(d); return 0.5 * bp(noise(d), 200, 2600) * (0.25 + 0.75 * np.clip(np.sin(2 * np.pi * t / 6.5), 0, 1) ** 2)
def crowd(d): return 0.25 * bp(brown(d) + 0.3 * noise(d), 300, 1500)
def thunder(t, g=0.6, pan=0.0):
    d = 3.2; e = np.exp(-tt(d) * 1.3) * np.minimum(1, tt(d) * 30)
    mx.sfx(t, (lp(noise(d), 180) * 2.2 + 0.5 * bp(noise(d), 200, 900) * np.exp(-tt(d) * 6)) * e, g, pan, 0.4)
def moo(t, g=0.3, pan=0.0):
    d = 1.3; f = 150 - 30 * tt(d) / d; ph = 2 * np.pi * np.cumsum(f) / SR
    mx.sfx(t, lp(np.sin(ph) + 0.5 * np.sin(2 * ph) + 0.3 * np.sin(3 * ph), 900) * np.sin(np.pi * tt(d) / d) ** 0.6 * 0.3, g, pan, 0.2)
def cowbell(t, g=0.2, pan=0.0): mx.sfx(t, bell(mf(84 + rng.integers(0, 3)), 0.5), g, pan)
fl = lambda f, d: bansuri(f, d); st = lambda f, d: pluck(f, max(1.2, d), 0.9); km = lambda f, d: kalimba(f, 1.6)
for k in ('kamsa', 'birth', 'butter', 'kaliya', 'radha', 'arena', 'dwarka', 'chariot', 'forest'): temple_bell(cue[k] + 0.6, 62, 0.3); temple_bell(cue[k] + 0.75, 69, 0.16)   # the bell that opens each chapter

# ---------------- shot by shot ----------------
# the title: the river at night, a flute far off
mx.bed(0, cue['kamsa'], night, 0.3); mx.bed(0, cue['kamsa'], river, 0.12); melody(1.0, cue['kamsa'] - 1, fl, 0.16, 1.2); mx.sfx(0.6, shimmer(3.0, 0.4, 84, 100, 12), 1, 0.0)
# 1. Mathura
mx.bed(cue['kamsa'], cue['prison'], room, 0.2); melody(cue['kamsa'] + 1.5, at('kamsa', 2, 0.4), st, 0.13, 0.9, SAD)
tv = at('kamsa', 2, 0.42); mx.sfx(tv - 0.4, whoosh(0.9, True, 0.3), 1, 0.0, 0.4); mx.music(tv, timp(mf(38), 0.7, 3.5), 0.45); mx.sfx(tv, shimmer(4.0, 0.5, 86, 102, 14), 1, 0.0, 0.5); temple_bell(tv + 0.1, 50, 0.4)
mx.pads([(tv, cue['birth'] - tv, 62, 'm7')], 0.2, cut=700, att=1.5, rel=3.0, lo=38, hi=62)
mx.bed(cue['prison'], cue['birth'], room, 0.3); mx.sfx(cue['prison'] + 0.5, creak(1.2, 0.4), 1, 0.5); mx.sfx(cue['prison'] + 1.6, clunk(1.0), 1, 0.5, 0.5)
a, b = at('prison', 1, 0.62), cue['birth'] - 1.4
for i in range(6): mx.music(a + (b - a) * i / 6, bell(mf(SAD[5 - i] ), 2.0), 0.14, -0.5)          # the lamps going out
# 2. the night of the birth
mx.bed(cue['birth'] - 0.5, cue['gokul'] + 1.5, rainbed, 0.5, fo=2.5)
tb = at('birth', 1, 0.6); tc = at('birth', 2, 0.08); td = at('birth', 2, 0.72); ts = at('river', 2, 0.12)
for tx, p in ((cue['birth'] + 0.9, -0.3), (tb - 0.25, 0.2), (tc + 3.4, 0.4), (cue['river'] + 1.2, 0.5), (ts - 0.5, -0.5), (ts + 4.2, 0.5)): thunder(tx + 0.15, 0.55, p)
mx.sfx(tb, shimmer(5.0, 0.5, 86, 104, 16), 1, 0.0, 0.5); temple_bell(tb + 0.1, 74, 0.35); melody(tb + 0.8, cue['river'] - 0.5, fl, 0.14, 1.3)
mx.sfx(tc, clunk(0.8), 1, -0.3, 0.4); mx.sfx(tc + 0.25, clunk(0.6), 1, 0.2, 0.4); mx.sfx(td, creak(1.5, 0.5), 1, 0.6, 0.3)
mx.bed(cue['river'], cue['gokul'] + 1.0, river, 0.5); mx.bed(cue['river'], cue['gokul'], wind, 0.3)
tk = cue['river'] + 0.5
while tk < cue['gokul'] - 0.5: mx.sfx(tk, splash(0.22, 0.7), 1, rng.uniform(-0.3, 0.3)); tk += 1.3
mx.sfx(ts, whoosh(1.4, True, 0.35), 1, -0.3, 0.4); mx.music(ts + 0.2, timp(mf(38), 0.5, 3.0), 0.4); melody(ts + 1.0, cue['gokul'] - 0.5, st, 0.12, 0.9, SAD, TUNE2)
mx.bed(cue['gokul'], cue['butter'], night, 0.3); melody(cue['gokul'] + 1.0, cue['butter'] - 1, km, 0.13, 1.0, BRIGHT, TUNE2)
mx.steps(cue['gokul-s2'] + 1.7, cue['butter'] - 0.4, 0.55, 'grass', 0.2, 0.4)
# 3. Gokul and Vrindavan
mx.bed(cue['butter'], cue['kaliya'], meadow, 0.35); melody(cue['butter'] + 0.8, cue['meadow'] - 0.5, km, 0.15, 0.35, BRIGHT, TUNE, 2); tabla(cue['butter'] + 0.8, cue['meadow'] - 0.5, 0.18, 0.35)
ty = at('butter', 1, 0.62); mx.sfx(ty, boing(300, 0.3, 0.4), 1, 0.4); mx.steps(ty - 0.9, ty, 0.3, 'grass', 0.25, 0.5)
tr = at('butter', 2, 0.5)
for k in range(4): mx.sfx(tr + k * 0.98, creak(0.35, 0.3), 1, 0.2)
for k in range(7): mx.sfx(cue['meadow'] + 0.6 + k * 2.0, chirp(0.3), 1, rng.uniform(-0.8, 0.8))
for k in range(8): cowbell(cue['meadow'] + 0.4 + k * 0.85, 0.16, rng.uniform(-0.2, 0.6))
moo(cue['meadow'] + 1.4, 0.25, 0.3); moo(at('meadow', 1, 0.8), 0.2, 0.5)
mx.steps(cue['meadow'] + 0.3, cue['meadow-s2'] - 0.4, 0.5, 'grass', 0.2, -0.3); tabla(cue['meadow'] + 0.5, cue['meadow-s2'] - 0.5, 0.14)
melody(cue['meadow-s2'] - 0.3, cue['kaliya'] - 0.3, fl, 0.2, 0.8, BRIGHT, TUNE2)                                                       # the flute the forest stops for
# 4. Kaliya; Govardhan
mx.pads([(cue['kaliya'], at('kaliya', 2, 0.62) - cue['kaliya'], 62, 'm7')], 0.22, cut=700, att=1.0, rel=3.0, lo=38, hi=62); mx.bed(cue['kaliya'], cue['govardhan'], river, 0.4)
mx.sfx(cue['kaliya'] + 0.8, whoosh(1.8, True, 0.35), 1, 0.2, 0.3); mx.sfx(cue['kaliya'] + 1.0, splash(0.6, 1.4), 1, 0.2, 0.3); mx.music(cue['kaliya'] + 1.0, timp(mf(38), 0.6, 3.0), 0.4)
tj = at('kaliya', 2, 0.1); tl = at('kaliya', 2, 0.62); mx.sfx(tj, whoosh(0.9, True, 0.4), 1, -0.4); mx.sfx(tj + 0.9, thud(0.7, 90, 0.3), 1, 0.2)
tk = tj + 0.9; i = 0
while tk < tl + 1.0: mx.music(tk, thud(0.5, 84 if i % 2 else 70, 0.25), 0.3, 0.2); mx.music(tk + 0.227, marimba(mf(BRIGHT[(i * 2) % 6 + 2]), 0.3), 0.2, 0.3); tk += 1 / 2.2; i += 1   # the dance, two steps a beat
mx.sfx(tl + 0.5, shimmer(4.0, 0.4, 84, 100, 12), 1, 0.0, 0.4); melody(tl + 0.6, cue['govardhan'] - 0.4, fl, 0.15, 0.8)
tl = at('govardhan', 1, 0.68); tcl = at('govardhan', 2, 0.9)
mx.bed(cue['govardhan'] - 0.4, tcl + 2.0, rainbed, 0.55, fo=3.0); mx.bed(cue['govardhan'], tcl, wind, 0.35)
for tx, p in ((cue['govardhan'] + 1.0, -0.5), (tl - 1.8, -0.5), (tl + 2.6, 0.6), (cue['govardhan-s2'] + 2.0, 0.6)): thunder(tx + 0.15, 0.55, p)
mx.sfx(tl - 0.3, lp(rumble(2.2, 1.0), 260), 0.5, 0.0, 0.3); mx.music(tl, timp(mf(38), 0.8, 4.0), 0.5); mx.sfx(tl, powerup(1.3, 0.25), 1, 0.0, 0.4)
mx.steps(tl + 0.9, tl + 3.0, 0.24, 'grass', 0.25, 0.0); moo(tl + 1.6, 0.2, 0.4)
melody(tl + 1.5, cue['radha'] - 0.5, st, 0.14, 0.7); mx.sfx(tcl, shimmer(3.5, 0.4, 84, 100, 12), 1, 0.3, 0.4)
# 5. Radha and the flute
mx.bed(cue['radha'], cue['arena'], night, 0.35); melody(cue['radha'] + 0.8, cue['radha-s2'] - 0.4, fl, 0.19, 1.1, BRIGHT, TUNE)
melody(cue['radha-s2'] - 0.4, cue['arena'] - 0.4, fl, 0.18, 0.55, BRIGHT, TUNE2); tabla(cue['radha-s2'], cue['arena'] - 0.5, 0.15, 0.275)
for k in range(8): mx.music(cue['radha-s2'] + 0.3 + k * 1.1, bell(mf(86 + (k % 3) * 2), 0.6), 0.08, rng.uniform(-0.6, 0.6))                    # ankle bells, far off
# 6. Mathura again
tin = at('arena', 1, 0.46); ts = cue['arena-s2'] + 0.25; tc = at('arena', 2, 0.36) + 0.5
mx.bed(cue['arena'], at('arena', 2, 0.36), crowd, 0.35, fo=0.6); fardrums(cue['arena'] + 0.8, ts, 0.26); mx.steps(tin, tin + 3.2, 0.5, 'grass', 0.25, -0.5)
mx.sfx(ts, thud(1.0, 60, 0.6), 1, 0.2, 0.3); mx.sfx(ts + 0.12, thud(0.9, 52, 0.6), 1, 0.4, 0.3); mx.music(ts, timp(mf(38), 0.8, 2.5), 0.45)
mx.bed(at('arena', 2, 0.36), cue['freed'], room, 0.25); mx.music(tc + 0.95, bell(mf(93), 1.2), 0.22, 0.2); mx.sfx(tc + 0.95, clunk(0.9), 1, 0.2, 0.5); mx.music(tc + 1.55, bell(mf(95), 0.9), 0.15, 0.3); mx.sfx(tc + 1.55, clunk(0.5), 1, 0.3, 0.5)
temple_bell(tc + 2.6, 62, 0.3)
mx.bed(cue['freed'], cue['dwarka'], room, 0.25); mx.sfx(cue['freed'] + 0.3, creak(1.2, 0.4), 1, 0.6, 0.3); melody(cue['freed'] + 0.8, cue['dwarka'] - 0.3, fl, 0.16, 1.0); temple_bell(at('freed', 1, 0.5) + 0.9, 74, 0.25)
# 7. Dwarka; Sudama
mx.bed(cue['dwarka'] - 0.3, cue['sudama'] + 1.5, sea, 0.6, fo=2.5); mx.bed(cue['sudama'], cue['chariot'], sea, 0.15); conch(cue['dwarka'] + 1.0, 2.4, 0.22)
for k in range(5): mx.sfx(cue['dwarka'] + 1.5 + k * 1.7, chirp(0.25), 1, rng.uniform(-0.7, 0.7), 0.3)
melody(cue['dwarka'] + 2.5, cue['sudama'] - 0.5, st, 0.15, 0.6, BRIGHT, TUNE2); melody(cue['sudama'] + 0.6, cue['chariot'] - 0.6, km, 0.15, 0.8)
mx.steps(cue['sudama'] + 0.3, at('sudama', 1, 0.42), 0.6, 'wood', 0.18, 0.5); mx.sfx(at('sudama', 1, 0.8), rustle(0.5, 0.4), 1, 0.2); temple_bell(cue['sudama-s2'] + 0.4, 78, 0.2)
# 8. Kurukshetra
mx.bed(cue['chariot'], cue['forest'], wind, 0.25); conch(cue['chariot'] + 0.9, 2.6, 0.4); conch(cue['chariot'] + 2.6, 2.2, 0.22); fardrums(cue['chariot'] + 0.6, cue['gita'], 0.3)
mx.sfx(cue['chariot'], lp(rumble(cue['gita'] - cue['chariot'], 1.0), 300) * 0.5, 0.3)
tk = cue['chariot'] + 0.2
while tk < cue['gita'] - 0.3: mx.sfx(tk, step('grass', 0.5), 0.45, 0.2); tk += 0.175
tb = at('gita', 1, 0.2); mx.sfx(tb + 0.5, clunk(0.6), 1, -0.4, 0.3); mx.sfx(tb, breath(False, 0.3, 0.8), 1, -0.2)
melody(cue['gita'] + 1.0, cue['gita-s2'] - 0.5, fl, 0.13, 1.4, SAD)
tc = at('gita', 2, 0.42); mx.pads([(cue['gita-s2'] - 0.4, cue['forest'] - cue['gita-s2'], 62, 'M7')], 0.3, cut=2400, att=1.0, rel=3.0, lo=50, hi=81)
temple_bell(tc, 62, 0.4); mx.sfx(tc, shimmer(4.0, 0.45, 86, 102, 14), 1, 0.3, 0.5); melody(tc + 0.8, cue['forest'] - 0.6, st, 0.15, 0.7)
# 9. the forest; the festival; the end
mx.bed(cue['forest'], cue['festival'], meadow, 0.25); mx.bed(cue['forest'], cue['festival'], night, 0.2); melody(cue['forest'] + 1.0, at('forest', 1, 0.86), fl, 0.14, 1.5, SAD)
for k in range(4): mx.sfx(cue['forest'] + 0.8 + k * 2.1, chirp(0.25), 1, rng.uniform(-0.8, 0.8))
tr = at('forest', 1, 0.9); mx.sfx(at('forest', 1, 0.5), creak(0.8, 0.25), 1, -0.6); mx.sfx(tr, whoosh(0.4, True, 0.35), 1, -0.3); temple_bell(tr + 0.5, 50, 0.3)
tg = at('forest', 2, 0.55); mx.sfx(tg, shimmer(5.0, 0.5, 86, 104, 16), 1, 0.2, 0.5); mx.pads([(tg, cue['festival'] - tg, 62, 'M7')], 0.3, cut=2400, att=1.2, rel=3.0, lo=50, hi=81); temple_bell(tg + 0.2, 74, 0.3)
mx.bed(cue['festival'], cue['festival-s2'], night, 0.25); mx.bed(cue['festival'], cue['festival-s2'], crowd, 0.12)
melody(cue['festival'] + 0.6, cue['festival-s2'] - 0.6, km, 0.16, 0.3, BRIGHT, TUNE, 2); tabla(cue['festival'] + 0.6, cue['festival-s2'] - 0.6, 0.2, 0.3)
for k in range(7): temple_bell(cue['festival'] + 0.8 + k * 1.3, (81, 78, 74)[k % 3], 0.13)
mx.bed(cue['festival-s2'] - 0.5, D, night, 0.3, fo=2.5); mx.bed(cue['festival-s2'] - 0.5, D, river, 0.1, fo=2.5)
melody(cue['festival-s2'] - 0.2, D - 3.5, fl, 0.2, 1.1, BRIGHT, TUNE2); temple_bell(T_END, 62, 0.35); temple_bell(T_END + 0.2, 74, 0.2)

mx.narrate()
mx.write(sys.argv[1] if len(sys.argv) > 1 else 'build/audio.wav', fade_out=2.5)
