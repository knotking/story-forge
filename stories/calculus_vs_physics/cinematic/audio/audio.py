# Score and sound effects for "Calculus vs Physics". A warm, curious theme in D: soft pads all the way, a plucked arpeggio in the bright
# scenes, a kalimba tune for the demonstrations, bells on the chapter cards, low drums for the two quarrels. Effects where the pictures
# show something: footsteps on sand, the ball on the ramp, chalk, flying papers, the cannon, thunder, the ghosts. Every time comes from
# beats.json and every line length from the voice manifest, with the same fractions the pictures use (the pattern of stories/mahabharata).
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from audiolib import *
_N = {round(n['t'], 2): n['d'] for n in narration()}
B = beats(); cue = B['cues']; D = B['duration']
def ln(shot, k=1): return _N.get(round(cue[f'{shot}-s{k}'], 2), 6.0)
def at(shot, k=None, f=0.0, dt=0.0): return (cue[shot] if k is None else cue[f'{shot}-s{k}'] + ln(shot, k) * f) + dt
mx = Mix(D)
SCN = ['title', 'zeno', 'archimedes', 'galileo', 'kepler', 'newton', 'leibniz', 'feud', 'principia', 'cannon', 'lagrange', 'quarrel', 'berkeley', 'rigor', 'fourier', 'maxwell', 'einstein', 'quantum', 'verdict']
def nxt(s): i = SCN.index(s); return cue[SCN[i + 1]] if i + 1 < len(SCN) else D
CHAPTERS = ('zeno', 'galileo', 'newton', 'principia', 'quarrel', 'einstein', 'verdict')
DARK = ('feud', 'quarrel', 'berkeley')
# ---------------- music ----------------
prog = []
for s in SCN:
    t = cue[s] + 0.2; e = nxt(s); i = 0
    while t < e - 0.5:
        d = min(6.4, e - t); root, q = ((62, 'm7'), (58, 'M7'), (55, 'm7'), (57, 'sus4'))[i % 4] if s in DARK else ((62, 'add9'), (59, 'm7'), (67, 'M7'), (69, 'sus4'))[i % 4]
        prog.append((t, d, root, q)); t += d; i += 1
mx.pads(prog, 0.2, cut=1300, att=1.6, rel=2.4)
mx.arp([p for p in prog if not any(cue[s] <= p[0] < nxt(s) for s in DARK + ('cannon', 'kepler'))], 0.4, 0.085, pluck, 62, 84, (0, 2, 4, 1, 3, 5))
SCALE = [62, 64, 66, 69, 71, 74, 76, 78, 81, 83]; TUNE = [0, 2, 3, 4, 3, 2, 4, 5, 4, 3, 2, 1, 2, 0, 3, 2]
def melody(t0, t1, g=0.13, step=0.8, shift=0):
    t = t0; i = 0
    while t < t1 - 0.5:
        if i % 4 != 3: mx.music(t, kalimba(mf(SCALE[TUNE[i % 16] + shift]), 1.6), g, 0.25 * (-1) ** i)
        t += step; i += 1
for s in ('title', 'archimedes', 'newton', 'leibniz', 'lagrange', 'rigor', 'maxwell', 'verdict'): melody(cue[s] + 1.0, nxt(s) - 0.8, 0.11, 0.8, 2 if s in ('maxwell', 'verdict') else 0)
for k in CHAPTERS: mx.music(cue[k] + 0.3, bell(mf(74), 4.0), 0.3); mx.music(cue[k] + 0.45, bell(mf(81), 4.0), 0.16); mx.music(cue[k] + 0.25, timp(mf(38), 0.4, 2.5), 0.25)
def chalk(t, d=0.6, pan=0.0):
    k = 0.0
    while k < d: mx.sfx(t + k, rustle(0.16, 0.22), 1, pan); k += 0.2 + rng.uniform(0, 0.08)
# ---------------- scene by scene ----------------
mx.bed(0, cue['zeno'], meadow, 0.3); mx.sfx(0.5, shimmer(3.0, 0.4, 84, 100, 12), 1, 0.0)
t = 0.75
while t < cue['zeno'] - 1: mx.sfx(t, pop(0.25), 1, -0.1); t += 1.5                         # the ball lands back in the hand
mx.bed(cue['zeno'], cue['galileo'], wind, 0.16); t2 = cue['zeno-s2']
for k in range(7): mx.steps(t2 + k, t2 + k + 0.7, 0.14, 'grass', 0.28, -0.3 + 0.1 * k)
for i, f in enumerate((0.2, 0.4, 0.55, 0.68, 0.8)): mx.music(at('archimedes', 2, f), kalimba(mf(SCALE[2 + i]), 1.4), 0.2, 0.2); chalk(at('archimedes', 2, f), 0.3, 0.1)
chalk(at('archimedes', 1, 0.35), ln('archimedes', 1) * 0.6, 0.1)
mx.bed(cue['galileo'], cue['kepler'], room, 0.2)
r1 = at('galileo', 1, 0.5); r2 = at('galileo', 2, 0.36)
mx.sfx(r1, rumble(3.2, 0.5) * np.linspace(0.2, 1, int(SR * 3.2)), 0.45, 0.0); mx.sfx(r2, rumble(2.64, 0.5) * np.linspace(0.2, 1, int(SR * 2.64)), 0.45, 0.0)
for i in range(1, 5): mx.sfx(r1 + 0.8 * i, click(0.7), 1, -0.5 + 0.25 * i); mx.sfx(r2 + 0.66 * i, click(0.8), 1, -0.5 + 0.25 * i); mx.music(r2 + 0.66 * i, bell(mf(SCALE[i + 1] + 12), 1.2), 0.16)
mx.sfx(r1 + 3.2, thud(0.5, 90, 0.2), 1, 0.5); mx.sfx(r2 + 2.64, thud(0.5, 90, 0.2), 1, 0.5)
mx.bed(cue['kepler'], cue['newton'], night, 0.25); mx.sfx(at('kepler', 1, 0.2), shimmer(4.0, 0.35, 80, 98, 10), 1, 0.0, 0.5); mx.sfx(at('kepler', 1, 0.62), shimmer(2.0, 0.3, 86, 100, 12), 1, 0.2, 0.4)
mx.music(at('kepler', 2, 0.78), timp(mf(38), 0.5, 3.0), 0.3)
for s in ('newton', 'leibniz', 'principia', 'berkeley', 'rigor', 'fourier', 'maxwell', 'einstein', 'quantum'): mx.bed(cue[s], nxt(s), room, 0.18)
chalk(at('newton', 1, 0.45), 1.6); chalk(at('newton', 2, 0.0), 1.0); mx.music(at('newton', 2, 0.58), bell(mf(86), 2.5), 0.25); mx.sfx(at('newton', 2, 0.58), shimmer(2.0, 0.3, 86, 100, 12), 1, 0.0, 0.4)
chalk(at('leibniz', 2, 0.36), 1.5, -0.2); chalk(at('leibniz', 2, 0.8), 1.5, -0.2)
for i in range(5): tk = at('leibniz', 3, 0.1 + 0.17 * i); mx.sfx(tk, click(0.6), 1, 0.3); mx.music(tk, kalimba(mf(SCALE[i + 3]), 1.0), 0.16, 0.3)
mx.bed(cue['feud'], cue['principia'], room, 0.22); t = cue['feud'] + 0.5
while t < cue['feud-s2']: mx.sfx(t, rustle(0.4, 0.4), 1, rng.uniform(-0.5, 0.5)); t += 0.45
mx.music(at('feud', 1, 0.5), timp(mf(36), 0.6, 2.5), 0.35); mx.music(cue['feud-s2'] + 0.3, bell(mf(78), 3.0), 0.22)
mx.sfx(at('principia', 1, 0.4), whoosh(1.2, True, 0.25), 1, 0.0); chalk(at('principia', 1, 0.78), 1.6); mx.music(at('principia', 1, 0.98), bell(mf(74), 3.0), 0.25); chalk(at('principia', 2, 0.08), 1.4, 0.3)
mx.bed(cue['cannon'], cue['lagrange'], night, 0.2)
for tb, gg in ((at('cannon', 1, 0.14), 0.7), (at('cannon', 2, 0.0), 0.6), (at('cannon', 2, 0.22), 0.6), (at('cannon', 2, 0.5), 0.9)): mx.sfx(tb, thud(gg, 60, 0.5), 1, 0.0, 0.3); mx.sfx(tb + 0.03, whoosh(0.9, True, 0.35), 1, 0.2)
t = at('cannon', 1, 0.2); i = 0
while t < at('cannon', 1, 0.95): mx.sfx(t, click(0.35), 1, 0.2); t += 0.55; i += 1
mx.sfx(at('cannon', 2, 0.55), shimmer(5.0, 0.4, 80, 100, 12), 1, 0.0, 0.5); mx.music(at('cannon', 2, 0.86), bell(mf(81), 4.0), 0.3)
mx.bed(cue['lagrange'], cue['quarrel'], room, 0.2); mx.sfx(at('lagrange', 2, 0.3), rustle(0.5, 0.5), 1, 0.0); mx.sfx(at('lagrange', 2, 0.36), rustle(0.5, 0.5), 1, 0.0)
mx.bed(cue['quarrel'], cue['berkeley'], wind, 0.4); mx.sfx(cue['quarrel-s1'] + 0.2, lp(rumble(3.5, 1.0), 220) * 0.8, 0.6, 0.0, 0.4)
mx.music(cue['quarrel-s1'], timp(mf(36), 0.9, 4.0), 0.5); mx.music(at('quarrel', 2, 0.02), timp(mf(38), 0.6, 2.0), 0.35); mx.music(at('quarrel', 2, 0.5), timp(mf(41), 0.6, 2.0), 0.35)
tz = at('quarrel', 2, 1.0) + 0.3; mx.sfx(tz, thud(1.0, 50, 0.8), 1, 0.0, 0.5); mx.sfx(tz, lp(rumble(3.0, 1.0), 300), 0.7, 0.0, 0.5)
chalk(at('berkeley', 1, 0.12), 1.4, -0.2)
for dl in (0.0, 0.5, 1.0): mx.sfx(at('berkeley', 1, 0.58) + dl, shimmer(2.5, 0.3, 70, 84, 8), 1, -0.2, 0.6); mx.sfx(at('berkeley', 1, 0.58) + dl, whoosh(1.4, True, 0.15), 1, -0.2, 0.5)
mx.music(at('berkeley', 2, 0.3), bell(mf(62), 4.0), 0.25)
chalk(cue['rigor'] + 0.8, 1.6)
for f in ((1, 0.74), (2, 0.1), (2, 0.6)): mx.sfx(at('rigor', f[0], f[1]), whoosh(0.5, False, 0.2), 1, 0.2); mx.music(at('rigor', f[0], f[1]) + 0.25, kalimba(mf(81), 1.2), 0.18)
for i in range(2): mx.sfx(at('rigor', 2, 0.45) + 0.3 * i + 0.5, pop(0.5), 1, 0.4)
mx.sfx(at('fourier', 1, 0.22), shimmer(3.0, 0.3, 74, 90, 10), 1, 0.0, 0.4)
for i in range(6): tk = at('fourier', 1, 0.66) + (at('fourier', 2, 0.3) - at('fourier', 1, 0.66)) * i / 6; mx.music(tk, kalimba(mf(SCALE[i + 2]), 1.2), 0.17, 0.2); mx.sfx(tk, click(0.4), 1, 0.2)
mx.sfx(at('fourier', 2, 0.05), rustle(0.5, 0.4), 1, 0.6); mx.sfx(cue['maxwell'] + 1.0, rustle(0.5, 0.4), 1, 0.6)
mx.sfx(at('maxwell', 1, 0.4), pluck(mf(50), 2.5, 0.8), 0.3, 0.0, 0.4); mx.sfx(at('maxwell', 2, 0.0), shimmer(5.0, 0.4, 84, 102, 14), 1, 0.0, 0.5)
mx.music(at('maxwell', 2, 0.62), bell(mf(86), 4.0), 0.3); mx.music(at('maxwell', 2, 0.62) + 0.12, bell(mf(81), 4.0), 0.2); mx.sfx(at('maxwell', 2, 0.62), powerup(1.4, 0.18), 1, 0.2, 0.4)
chalk(cue['einstein'] + 2.2, 1.6); mx.sfx(at('einstein', 1, 0.42), whoosh(2.2, False, 0.25), 1, 0.0, 0.4); mx.music(at('einstein', 1, 0.78), timp(mf(40), 0.4, 2.5), 0.3)
mx.steps(at('einstein', 2, 0.0) - 0.4, at('einstein', 2, 0.25), 0.35, 'wood', 0.3, -0.7); chalk(at('einstein', 2, 0.72), 1.2); mx.sfx(at('einstein', 3, 0.05), rustle(0.5, 0.4), 1, 0.6)
mx.music(at('einstein', 3, 0.62), bell(mf(86), 4.0), 0.3); mx.sfx(at('einstein', 3, 0.5), shimmer(4.0, 0.4, 84, 100, 12), 1, 0.0, 0.5)
mx.sfx(at('quantum', 1, 0.22), shimmer(4.0, 0.35, 88, 104, 14), 1, -0.3, 0.5); mx.sfx(at('quantum', 1, 0.62), shimmer(4.0, 0.35, 76, 92, 10), 1, 0.3, 0.5); chalk(at('quantum', 1, 0.4), 1.2)
mx.bed(cue['verdict'], D, meadow, 0.3, fo=3.0); mx.sfx(at('verdict', 1, 0.2), rustle(0.5, 0.4), 1, 0.0); mx.sfx(at('verdict', 1, 0.62), rustle(0.5, 0.4), 1, 0.0)
te = at('verdict', 2, 1.0) + 0.7; mx.music(te, bell(mf(74), 5.0), 0.35); mx.music(te + 0.15, bell(mf(78), 5.0), 0.25); mx.music(te + 0.3, bell(mf(81), 5.0), 0.22); mx.sfx(te, shimmer(4.0, 0.45, 84, 102, 14), 1, 0.0, 0.5)
for k in range(3): mx.sfx(cue['verdict'] + 3 + k * 4.1, chirp(0.3), 1, rng.uniform(-0.8, 0.8))

mx.narrate()            # the narration lines from beats.json; music and effects duck under them
mx.write(sys.argv[1] if len(sys.argv) > 1 else 'build/audio.wav', fade_out=2.5)
