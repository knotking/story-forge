# Score + sound effects for "The Bhagavad Gita". A drone on D all the way, with a slow five-note tune over it (D E F# A B),
# soft hand drums on the field, bells for the teachings, and the conch at the end.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from audiolib import *
_N = {round(n['t'], 2): n['d'] for n in narration()}
def ln(name): return _N.get(round(beats()['cues'][name], 2), 6.0)          # how long that narration line is

B = beats(); cue = B['cues']; D = B['duration']
mx = Mix(D)
def at(name, dt=0.0): return cue[name] + dt

# ---------------- music ----------------
bar = 60 / 60 * 4; prog = []; t = 0.3
while t < D - 2: prog.append((t, bar, 62, 'sus4' if int(t / bar) % 4 == 3 else 'add9')); t += bar
mx.pads(prog, 0.22, cut=1100, att=1.6, rel=2.4, lo=45, hi=69)
for p in prog: mx.music(p[0], lead(mf(38), bar, 0.3) * 0.5, 0.16); mx.music(p[0] + bar / 2, pluck(mf(57), 2.5, 0.7), 0.12, -0.3); mx.music(p[0] + bar / 2 + 0.4, pluck(mf(62), 2.5, 0.7), 0.12, 0.3)
scale = [62, 64, 66, 69, 71, 74, 76, 78, 81]; tune = [0, 2, 3, 4, 3, 2, 4, 5, 4, 3, 2, 1, 2, 0, 3, 2]
def melody(t0, t1, inst, g, step=1.0, shift=0):
    t = t0; i = 0
    while t < t1:
        if tune[i % 16] != tune[(i - 1) % 16] or i % 4 == 0: mx.music(t, inst(mf(scale[tune[i % 16] + shift])), g, 0.2 * (-1) ** i)
        t += step * (2 if i % 8 == 7 else 1); i += 1
melody(at('palace', 1.0), cue['soul'], lambda f: pluck(f, 2.2, 0.9), 0.16)
melody(cue['soul'] + 0.5, cue['form'], lambda f: kalimba(f, 2.0), 0.15, 1.0, 2)
melody(cue['rise'] + 0.5, D - 6, lambda f: pluck(f, 2.2, 1.0), 0.2, 0.5, 2)
def drums(t0, t1, g=0.3):
    t = t0; i = 0
    while t < t1:
        mx.music(t, thud(0.5, 80 if i % 4 else 62, 0.35), g, -0.2)
        if i % 2: mx.music(t + 0.25, marimba(mf(50), 0.25), g * 0.5, 0.3)
        t += 0.5; i += 1
drums(cue['field'], cue['doubt'] + 5); drums(cue['rise'] + 5.5, cue['end'] + 1, 0.4)
def conch_call(t, d=2.6, g=0.5): mx.sfx(t, (lead(mf(57), d, 2.0) + 0.5 * lead(mf(64), d, 2.0)) * np.minimum(1, tt(d) * 3), g, 0.0, 0.5)

# ---------------- scenes ----------------
mx.bed(0, cue['field'], room, 0.2); mx.sfx(at('palace-say1', 5.2), shimmer(1.6, 0.4, 84, 98, 12), 1, -0.4)
mx.bed(cue['field'], cue['soul'], wind, 0.3); conch_call(at('field', 0.6), 2.2, 0.3)
for i, f in enumerate((0.42, 0.56, 0.67, 0.78, 0.92)): mx.music(at('pandavas-say1') + ln('pandavas-say1') * f, bell(mf(scale[i] + 12), 1.6), 0.22, -0.6 + i * 0.3)
for i, f in enumerate((0.36, 0.60, 0.76, 0.90)): mx.music(at('kauravas-say1') + ln('kauravas-say1') * f, bell(mf(scale[3 - i]), 2.0), 0.22, -0.5 + i * 0.3)
Dc = cue['doubt'] - cue['chariot']; mx.sfx(cue['chariot'], lp(rumble(Dc, 1.0), 300) * 0.5, 0.35)
tk = at('chariot', 0.2)
while tk < cue['doubt'] - 0.3: mx.sfx(tk, step('grass', 0.5), 0.5, 0.2); tk += 0.17
mx.sfx(at('doubt-say2', 1.0), clunk(0.6), 1, -0.2, 0.3); mx.sfx(at('doubt-say2', 1.15), rustle(0.4, 0.3), 1, -0.2)
mx.bed(cue['soul'], cue['duty'], night, 0.35); mx.sfx(at('soul-say2', 1.6), shimmer(3.2, 0.5, 86, 102, 12), 1, 0.3)
mx.bed(cue['duty'], cue['mind'], meadow, 0.4); mx.sfx(at('duty', 1.4), rustle(0.5, 0.4), 1, 0.2)
for k in range(6): mx.music(at('duty-say2', 2.2 + k * 0.28), marimba(mf(scale[k] + 12), 0.8), 0.3, 0.4)
wm = ln('mind-say1') * 0.55
mx.bed(cue['mind'], at('mind-say1', wm), wind, 0.8, fo=2.0); mx.bed(at('mind-say1', wm - 1.0), cue['love'], night, 0.4); mx.music(at('mind-say1', wm + 0.2), bell(mf(74), 4.0), 0.3)
mx.bed(cue['love'], cue['form'], meadow, 0.45)
for k in range(5): mx.sfx(at('love', 0.5 + k * 2.2), chirp(0.3), 1, rng.uniform(-0.8, 0.8))
for k, f in enumerate((0.04, 0.17, 0.30, 0.46)): mx.music(at('love-say2') + ln('love-say2') * f, bell(mf(scale[k + 2] + 12), 2.0), 0.25, -0.4 + k * 0.3)
f0 = at('form-say1') + ln('form-say1') * 0.42
mx.sfx(f0 - 0.6, whoosh(1.0, True, 0.3), 1, 0.0, 0.4); mx.sfx(f0, powerup(1.6, 0.35), 1, 0.0, 0.5); mx.music(f0, timp(mf(38), 0.8, 4.0), 0.5)
mx.pads([(f0, cue['rise'] - f0, 62, 'M7')], 0.4, cut=2600, att=1.0, rel=3.0, lo=50, hi=81); mx.sfx(f0 + 0.4, shimmer(6.0, 0.5, 86, 104, 16), 1, 0.0, 0.5)
mx.bed(cue['rise'], cue['end'], wind, 0.3); conch_call(at('rise-say2', 1.6), 2.8, 0.55)
Dr = cue['end'] - at('rise-say2', 2.4)
if Dr > 0.5: mx.sfx(at('rise-say2', 2.4), lp(rumble(Dr, 1.0), 300) * np.linspace(0, 1, int(SR * Dr)), 0.4)
mx.bed(cue['end'], D, room, 0.2, fo=2.5); mx.music(at('end-say2', 0.3), bell(mf(62), 6.0), 0.4)
for i in range(4): mx.music(at('end-say2', 2.0 + i * 0.7), bell(mf(scale[i + 2] + 12), 3.0), 0.2, -0.3 + i * 0.2)

mx.narrate()
mx.write(sys.argv[1] if len(sys.argv) > 1 else 'build/audio.wav', fade_out=2.5)
