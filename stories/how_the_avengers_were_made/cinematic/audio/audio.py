# Score + sound effects for "How the Avengers Were Made". A walking bass and plucked chords for the comics years (a little swing),
# a hush for the hard years, then a bigger, steadier beat for the films.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from audiolib import *

B = beats(); cue = B['cues']; D = B['duration']
mx = Mix(D)
def at(name, dt=0.0): return cue[name] + dt
_N = {round(n['t'], 2): n['d'] for n in narration()}
def ln(name): return _N.get(round(cue[name], 2), 6.0)

bar = 60 / 96 * 4; loop = [(50, 'm7'), (43, '7'), (48, 'M7'), (45, 'm7'), (50, 'm7'), (43, '7'), (41, 'M7'), (45, '7')]
prog = []; t = 0.4; i = 0
while t < cue['hard'] - bar: prog.append((t, bar, loop[i % 8][0] + 12, loop[i % 8][1])); t += bar; i += 1
mx.pads(prog, 0.14, cut=1400, att=0.6, rel=1.4)
mx.arp(prog, bar / 4, 0.1, pluck, 62, 84, (0, 2, 1, 3))
for p in prog:
    for k in range(4): mx.music(p[0] + k * bar / 4 + (0.05 if k % 2 else 0), bass(mf(p[2] - 24 + (0, 4, 7, 9)[k]), 0.4), 0.2)
    for k in range(8): mx.music(p[0] + k * bar / 8 + (0.04 if k % 2 else 0), hat(0.2), 0.14, 0.3)
low = [(cue['hard'] + 0.3, cue['cinema'] - cue['hard'] - 0.3, 57, 'm7')]; mx.pads(low, 0.3, cut=900, att=2.0, rel=2.5, lo=45, hi=69)
bar2 = 60 / 84 * 4; big = [(53, 'add9'), (50, 'm7'), (46, 'M7'), (48, 'sus4')]; prog2 = []; t = cue['cinema'] + 0.3; i = 0
while t < cue['end'] - bar2: prog2.append((t, bar2, big[i % 4][0] + 12, big[i % 4][1])); t += bar2; i += 1
mx.pads(prog2, 0.26, cut=1800, att=1.0, rel=2.0, lo=48, hi=76); mx.bassline(prog2, 0.2, dec=2.0)
for p in prog2:
    if p[0] >= cue['premiere']:
        for k in range(4): mx.music(p[0] + k * bar2 / 4, kick(0.6) if k % 2 == 0 else snare(0.35), 0.3)
        mx.music(p[0], timp(mf(41), 0.4, 2.0), 0.3)
end = [(at('end', 0.2), 6.0, 62, 'add9'), (at('end', 6.2), D - cue['end'] - 6.2, 55, 'M7')]
mx.pads(end, 0.3, cut=1500, att=2.0, rel=3.0, lo=48, hi=74)
for k, m in enumerate([74, 78, 81, 86]): mx.music(at('end', 1.0 + k * 1.3), bell(mf(m), 3.5), 0.22, (-1) ** k * 0.3)

def typing(t0, t1, g=0.2, pan=-0.4):
    t = t0
    while t < t1: mx.sfx(t, click(g), 1, pan); t += rng.uniform(0.09, 0.22)
def pencil(t0, t1, pan=0.4):
    t = t0
    while t < t1: mx.sfx(t, rustle(0.16, 0.2), 1, pan); t += rng.uniform(0.2, 0.5)
def crowd(t0, t1, g=0.3): mx.bed(t0, t1, lambda d: 0.35 * bp(noise(d), 300, 1800) * (0.6 + 0.4 * np.sin(2 * np.pi * 0.6 * tt(d))), g)

mx.bed(0, cue['office'], lambda d: 0.25 * lp(noise(d), 700), 0.4); mx.steps(at('newsstand', 0.4), at('newsstand', 5.0), 0.42, 'grass', 0.25, -0.4)
mx.sfx(at('newsstand', 7.0), rustle(0.4, 0.4), 1, -0.2); mx.music(at('newsstand', 7.3), bell(mf(88), 1.5), 0.25, -0.2)
mx.bed(cue['office'], cue['heroes'], room, 0.22); typing(at('office', 0.5), at('office', 3.0)); pencil(at('office', 1.5), cue['heroes'] - 1.5)
for i, f in enumerate((0.30, 0.44, 0.57, 0.70, 0.88)):
    h = at('heroes-say1') + ln('heroes-say1') * f; mx.sfx(h - 0.25, whoosh(0.3, True, 0.25), 1, -0.6 + i * 0.3); mx.sfx(h, clunk(0.4), 1, -0.6 + i * 0.3, 0.2)
tk = at('deadline', 0.4)
while tk < at('deadline-say2', 1.6): mx.sfx(tk, click(0.45), 1, 0.0); tk += 0.25
mx.sfx(at('deadline-say2', 1.6), whoosh(1.6, True, 0.3), 1, 0.0); mx.sfx(at('deadline-say2', 3.3), shimmer(1.8, 0.5, 86, 100, 14), 1, 0.0, 0.3); mx.music(at('deadline-say2', 3.3), bell(mf(86), 3.0), 0.35)
mx.sfx(at('issue1', 0.3), rustle(0.5, 0.4), 1, 0.2); mx.sfx(at('issue1-say2') + ln('issue1-say2') * 0.62, shimmer(1.5, 0.45, 90, 103, 12), 1, 0.3)
mx.bed(cue['ice'], cue['changing'], wind, 0.6); w0 = at('ice-say1') + ln('ice-say1') * 0.45
for k in range(5): mx.sfx(w0 + k * ln('ice-say1') * 0.1, creak(0.3, 0.3) + click(0.5)[:int(SR * 0.3)] if False else click(0.6), 1, -0.3 + k * 0.15, 0.3)
mx.sfx(w0, shimmer(4.0, 0.4, 88, 104, 10), 1, 0.0, 0.4)
mx.steps(at('changing', 1.6), at('changing', 6.0), 0.3, 'grass', 0.2, 0.3); mx.steps(at('changing', 6.5), cue['hard'] - 1, 0.25, 'grass', 0.2, -0.3)
mx.bed(cue['hard'], cue['cinema'], room, 0.3); mx.steps(at('hard-say1') + ln('hard-say1') * 0.5, cue['cinema'] - 0.5, 0.55, 'grass', 0.3, 0.3); mx.sfx(cue['cinema'] - 1.0, clunk(0.5), 1, 0.6, 0.4)
crowd(cue['cinema'], cue['premiere'], 0.15); hint = at('cinema-say1') + ln('cinema-say1') * 0.72
mx.sfx(hint, thud(0.7, 45, 1.4), 1, 0.0, 0.5); mx.sfx(hint + 0.2, powerup(1.2, 0.3), 1, 0.0, 0.4)
crowd(cue['premiere'], cue['endgame'], 0.4); mx.steps(at('premiere', 0.2), at('premiere', 5.0), 0.3, 'grass', 0.2)
crowd(cue['endgame'], cue['end'], 0.5)
for k in range(24): mx.sfx(at('endgame', 1.5 + k * 0.3 + rng.uniform(0, 0.1)), clap(0.3), 1, rng.uniform(-0.9, 0.9), 0.3)
mx.bed(cue['end'], D, room, 0.2, fo=2.5); pencil(at('end', 0.5), at('end', 4.0))

mx.narrate()
mx.write(sys.argv[1] if len(sys.argv) > 1 else 'build/audio.wav', fade_out=2.5)
