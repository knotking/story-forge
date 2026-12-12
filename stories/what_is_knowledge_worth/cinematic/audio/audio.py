# Score and sound effects for "What Is Knowledge Worth?". A calm, curious score in D: soft pads all the way, a kalimba and a plucked
# tune over them, a bell on each idea; chalk, coins, the money machine, lanterns lighting, footsteps, the apple. Every time comes from
# beats.json and every line length from the voice manifest (through narration()), with the same fractions the pictures use (said() in
# src/08_kw.js), so the sound follows the words when they change. Nobody has listened to this mix.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from audiolib import *
_N = {round(n['t'], 2): n['d'] for n in narration()}
B = beats(); cue = B['cues']; D = B['duration']
SC = ['title', 'question', 'people', 'connect', 'money', 'machine', 'lantern', 'old', 'city', 'axiom', 'theorem', 'limits', 'traveler', 'enlight', 'select', 'apple', 'closing']
def ln(shot, k=1): return _N.get(round(cue[f'{shot}-s{k}'], 2), 4.0)             # how long that narration line is
def at(shot, k=None, f=0.0, dt=0.0): return (cue[shot] if k is None else cue[f'{shot}-s{k}'] + ln(shot, k) * f) + dt
def nxt(shot): i = SC.index(shot); return cue[SC[i + 1]] if i + 1 < len(SC) else D
mx = Mix(D)
T_END = at('closing', 2, 1.0, 0.9)

# ---------------- the score ----------------
prog = []; t = 0.3; i = 0
while t < D - 3: prog.append((t, 7.6, (62, 59, 67, 57)[i % 4], ('add9', 'm7', 'M7', 'sus4')[i % 4])); t += 7.6; i += 1
mx.pads(prog, 0.14, cut=1100, att=2.0, rel=3.0, lo=45, hi=69)
SCALE = [62, 64, 66, 69, 71, 74, 76, 78, 81, 83]
TUNE = [0, 2, 3, 4, 3, 2, 4, 5, 4, 3, 2, 1, 2, 0, 3, 2]; TUNE2 = [4, 5, 7, 5, 4, 3, 4, 2, 3, 4, 5, 4, 3, 2, 1, 0]
def melody(t0, t1, inst, g, step=1.0, tune=TUNE, shift=0, hold=1.6):
    t = t0; i = 0
    while t < t1 - 0.5:
        n = tune[i % 16]
        if n != tune[(i - 1) % 16] or i % 4 == 0: mx.music(t, inst(mf(SCALE[n + shift]), step * hold), g, 0.25 * (-1) ** i)
        t += step * (2 if i % 8 == 7 else 1); i += 1
km = lambda f, d: kalimba(f, 1.6); st = lambda f, d: pluck(f, max(1.2, d), 0.9); mb = lambda f, d: marimba(f, 1.0)
def ding(t, m=74, g=0.3): mx.music(t, bell(mf(m), 4.0), g)
def glint(t, pan=0.0, g=0.4): mx.sfx(t, shimmer(2.0, g, 86, 100, 12), 1, pan, 0.4)
def chalkmark(t0, t1, pan=-0.3):
    t = t0
    while t < t1: mx.sfx(t, hp(rustle(0.22, 0.3), 1500), 1, pan + rng.uniform(-0.1, 0.1)); t += rng.uniform(0.28, 0.5)
def clink(t, pan=0.0, g=0.5): mx.sfx(t, click(g), 1, pan, 0.2); mx.music(t + 0.01, bell(mf(93 + int(rng.integers(0, 5))), 0.5), 0.07, pan)
for k, s in enumerate(SC[1:]): ding(cue[s] + 0.3, (62, 69, 74)[k % 3], 0.16)

# ---------------- scene by scene ----------------
# the title: a quiet study, the balance, and the drop on "infinity"
mx.bed(0, cue['question'], room, 0.22); melody(0.8, at('title', 2, 0.6), km, 0.17, 1.1); mx.sfx(0.5, shimmer(3.0, 0.35, 84, 100, 12), 1, 0.0)
td = at('title', 2, 0.82); mx.sfx(td, creak(0.3, 0.3), 1, 0.1); mx.sfx(td + 0.42, thud(0.8, 70, 0.5), 1, 0.2, 0.3); mx.sfx(td + 0.44, clunk(0.6), 1, 0.2, 0.3); clink(td + 0.5, -0.2); glint(td + 0.5, 0.2, 0.5); ding(td + 0.5, 86, 0.3)
melody(at('title', 3), cue['question'] - 0.5, st, 0.14, 0.9, TUNE2)
# the question and the umbrella of assets
mx.bed(cue['question'], cue['people'], room, 0.2); chalkmark(at('question', 1, 0.14), at('question', 1, 1.0)); chalkmark(at('question', 2, 0.02), at('question', 2, 0.02) + 2.6)
melody(cue['question'] + 0.8, cue['people'] - 0.5, mb, 0.12, 0.8); tk = at('question', 2, 0.72); mx.sfx(tk, whoosh(0.6, False, 0.25), 1, 0.4); mx.sfx(tk + 0.7, thud(0.4, 110, 0.2), 1, 0.0); glint(tk + 0.7, 0.0, 0.45)
# two extremes
mx.bed(cue['people'], cue['connect'], room, 0.2); melody(cue['people'] + 0.8, cue['connect'] - 0.5, st, 0.13, 0.9)
ta = at('people', 2, 0.42); glint(ta, -0.5, 0.4); mx.sfx(ta + 0.6, breath(True, 0.3, 0.5), 1, -0.5); tz = at('people', 3, 0.0); mx.sfx(tz + 0.2, rustle(0.8, 0.3), 1, 0.5); mx.sfx(at('people', 3, 0.45), rustle(0.3, 0.4), 1, 0.5); ding(at('people', 3, 0.62), 78, 0.25)
# connections in the night sky, then the knowledge machines
mx.bed(cue['connect'], cue['money'], night, 0.25); l0 = at('connect', 1, 0.42)
for i in range(10): mx.music(l0 + i * 0.42 + 0.2, kalimba(mf(SCALE[(i * 2) % 9]), 1.6), 0.17, -0.5 + i * 0.1)
mx.music(l0 + 4.6, bell(mf(86), 2.0), 0.18)
for i, f in enumerate((0.02, 0.24, 0.46, 0.66, 0.84)): w = at('connect', 3, f); mx.sfx(w, pop(0.5), 1, -0.5 + i * 0.25); mx.music(w + 0.6, pluck(mf(SCALE[i + 3]), 1.4), 0.16, -0.5 + i * 0.25)
mx.sfx(at('connect', 3, 0.84) + 0.2, boing(420, 0.2, 0.25), 1, 0.5); melody(cue['connect-s2'], at('connect', 3), km, 0.12, 1.0, TUNE2)
# the time value of money
mx.bed(cue['money'], cue['machine'], room, 0.2); chalkmark(cue['money'] + 0.4, cue['money'] + 1.5); melody(cue['money'] + 0.8, cue['money-s2'] - 0.4, mb, 0.12, 0.8)
clink(at('money', 1, 0.14), -0.5); clink(at('money', 1, 0.5), 0.3); mv = at('money', 2, 0.42); mx.sfx(mv, whoosh(1.3, False, 0.3), 1, 0.0)
for i in range(5): mx.music(mv + i * 0.24, marimba(mf(SCALE[6 - i]), 0.6), 0.16, 0.3 - i * 0.15)
chalkmark(at('money', 2, 0.05), at('money', 2, 0.05) + 2.0)
# the money machine: it runs, people step in, it stops
mx.bed(cue['machine'], cue['lantern'], room, 0.22); off = at('machine', 1, 0.68); T0 = cue['machine'] + 0.4
t = T0
while t < off: mx.sfx(t, creak(0.25, 0.14), 1, -0.4); clink(t + 0.45, -0.1, 0.45); t += 1 / 1.6
mx.sfx(T0, lp(rumble(off - T0, 0.6), 220) * 0.5, 0.35, -0.4); melody(T0 + 0.4, off - 0.3, mb, 0.14, 0.4, TUNE, 2)
mx.steps(at('machine', 1, 0.3), off + 0.3, 0.36, 'wood', 0.2, 0.5)
mx.sfx(off, clunk(0.9), 1, -0.4, 0.3); mx.sfx(off + 0.05, whoosh(1.0, False, 0.35), 1, -0.4); mx.music(off + 0.2, timp(mf(38), 0.5, 2.5), 0.3); mx.sfx(off + 0.9, breath(False, 0.3, 0.7), 1, 0.3)
# the lantern: every arrival makes it brighter
mx.bed(cue['lantern'], cue['old'], room, 0.18); LA = (at('lantern', 1, 0.75), at('lantern', 2, 0.2), at('lantern', 2, 0.75), at('lantern', 3, 0.1))
mx.steps(LA[0] - 2.6, LA[3], 0.4, 'wood', 0.16, 0.0)
for i, a in enumerate(LA): glint(a, (-0.4, -0.7, 0.4, 0.7)[i], 0.45); ding(a + 0.05, (74, 78, 81, 86)[i], 0.22)
mx.pads([(LA[0], cue['old'] - LA[0], 62, 'M7')], 0.2, cut=2400, att=1.5, rel=2.5, lo=50, hi=81); gr = cue['lantern-s3']
for i in range(9): mx.music(gr + 0.5 + i * 0.5 + 0.5, kalimba(mf(SCALE[(i * 3) % 10]), 1.6), 0.15, -0.6 + i * 0.15)
# old theories: wider rings
mx.bed(cue['old'], cue['city'], room, 0.2); chalkmark(cue['old'] + 0.5, cue['old'] + 2.4)
for i, tr in enumerate((cue['old'] + 0.5, at('old', 2, 0.02), at('old', 2, 0.5))): chalkmark(tr, tr + 1.0, -0.4); mx.music(tr + 0.9, bell(mf((62, 69, 74)[i]), 3.0), 0.2, -0.3)
melody(at('old', 1, 0.5), cue['city'] - 0.5, st, 0.12, 0.9, TUNE2)
# the city: two wrong ways, then the way through
mx.bed(cue['city'], cue['axiom'], wind, 0.14); r1 = cue['city'] + 0.5; r2 = at('city', 1, 0.85); r3 = at('city', 2, 0.3)
mx.steps(r1, r1 + 1.5, 0.19, 'grass', 0.22, -0.2); mx.sfx(r1 + 1.5, thud(0.6, 90, 0.25), 1, 0.0); mx.music(r1 + 1.5, marimba(mf(57), 0.5), 0.22); mx.music(r1 + 1.62, marimba(mf(56), 0.6), 0.22)
mx.steps(r2, r2 + 1.7, 0.19, 'grass', 0.22, -0.3); mx.sfx(r2 + 1.7, thud(0.6, 90, 0.25), 1, 0.0); mx.music(r2 + 1.7, marimba(mf(57), 0.5), 0.22); mx.music(r2 + 1.82, marimba(mf(56), 0.6), 0.22)
r3e = at('city', 2, 1.0); n = 0
while r3 + n * 0.3 < r3e: mx.music(r3 + n * 0.3, kalimba(mf(SCALE[min(9, n // 2)]), 1.0), 0.16, -0.5 + n * 0.05); n += 1
ding(r3e, 86, 0.3); glint(r3e, 0.5, 0.45)
# the axiom: money falls, knowledge climbs
mx.bed(cue['axiom'], cue['theorem'], room, 0.2); chalkmark(at('axiom', 1, 0.42), at('axiom', 1, 1.0)); chalkmark(cue['axiom-s2'], at('axiom', 2, 1.0)); mx.music(at('axiom', 1, 0.42), timp(mf(38), 0.35, 3.0), 0.3)
m0 = at('axiom', 3, 0.05); k0 = at('axiom', 3, 0.48)
for i in range(5): mx.music(m0 + i * 0.24, marimba(mf(SCALE[5 - i]), 0.6), 0.15, -0.2)
for i in range(6): mx.music(k0 + i * 0.2, kalimba(mf(SCALE[3 + i]), 1.2), 0.17, 0.1)
ding(k0 + 1.3, 86, 0.22)
# the theorem: finer and finer, up and out, and the infinity sign
mx.bed(cue['theorem'], cue['limits'], room, 0.18); c0 = at('theorem', 1, 0.3)
for i in range(7): mx.music(c0 + i * 0.4 + 0.2, kalimba(mf(SCALE[i]), 1.4), 0.16, -0.6 + i * 0.2)
d0 = cue['theorem-s2']; d1 = at('theorem', 3, 0.55); n = 0; t = d0 + 0.5
while t < d1: mx.sfx(t, click(0.5), 1, -0.3 + 0.1 * (n % 6)); mx.music(t, marimba(mf(SCALE[min(9, n // 2)]), 0.4), 0.1, 0.4); t += max(0.12, 0.6 - 0.04 * n); n += 1
mx.sfx(d1 - 2.0, powerup(2.0, 0.22), 1, 0.5, 0.4); mx.sfx(d1, whoosh(0.8, True, 0.35), 1, 0.5)
th = at('theorem', 4, 0.12); mx.pads([(th, cue['limits'] - th, 62, 'M7')], 0.3, cut=2600, att=1.0, rel=3.0, lo=50, hi=81); mx.sfx(th, shimmer(4.5, 0.5, 86, 104, 16), 1, 0.0, 0.5); ding(th + 1.6, 74, 0.4); ding(th + 1.75, 86, 0.22); mx.music(th + 1.6, timp(mf(38), 0.6, 4.0), 0.4)
# the limits
mx.bed(cue['limits'], cue['traveler'], room, 0.2); melody(cue['limits'] + 0.8, cue['limits-s2'] - 0.4, st, 0.12, 0.9)
dr = at('limits', 1, 0.32); mx.sfx(dr + 0.1, rustle(0.7, 0.3), 1, -0.5); mx.sfx(dr + 0.9, click(0.4), 1, -0.4)
for i in range(3): clink(cue['limits-s2'] + 0.3 + i * 0.35, -0.3 + i * 0.08)
k0 = at('limits', 2, 0.5)
for i in range(9): mx.music(k0 + i * 0.12 + 0.2, pluck(mf(SCALE[(i * 4) % 10]), 0.9), 0.12, 0.4)
melody(cue['limits-s3'], cue['traveler'] - 0.5, mb, 0.11, 0.8, TUNE2)
# the time traveler: three arches
mx.bed(cue['traveler'], cue['enlight'], wind, 0.3); mx.bed(cue['traveler'], cue['enlight'], meadow, 0.12)
mx.steps(cue['traveler'] + 0.3, at('traveler', 1, 0.45), 0.36, 'grass', 0.25, -0.6); mx.sfx(at('traveler', 1, 0.78), shimmer(3.0, 0.4, 80, 96, 10), 1, 0.0, 0.5)
PS = (at('traveler', 2, 0.42), at('traveler', 2, 1.0, 0.3), at('traveler', 3, 0.8)); mx.steps(cue['traveler-s2'] - 0.2, at('traveler', 3, 1.0, 1.0), 0.36, 'grass', 0.22, 0.0)
for i, p in enumerate(PS): mx.sfx(p - 0.2, whoosh(0.9, True, 0.3), 1, -0.5 + i * 0.5, 0.4); glint(p, -0.5 + i * 0.5, 0.5); ding(p + 0.1, (74, 78, 83)[i], 0.25)
melody(at('traveler', 1, 0.5), cue['enlight'] - 0.5, st, 0.11, 1.2)
# Enlightenment
mx.bed(cue['enlight'], cue['select'], night, 0.3); l0 = cue['enlight-s1'] + 0.3; l1 = at('enlight', 2, 0.5); n = 0
while l0 + n * 0.32 < l1: mx.music(l0 + n * 0.32, kalimba(mf(SCALE[(n * 3) % 10]), 1.8), 0.13, rng.uniform(-0.7, 0.7)); n += 1
en = at('enlight', 2, 0.62); mx.pads([(en - 0.5, cue['select'] - en + 0.5, 62, 'M7')], 0.32, cut=2800, att=1.0, rel=3.0, lo=50, hi=83); mx.sfx(en, shimmer(5.0, 0.55, 86, 104, 16), 1, 0.0, 0.5); ding(en + 0.1, 74, 0.4); ding(en + 0.3, 81, 0.25)
# the random pick
mx.bed(cue['select'], cue['apple'], room, 0.22)
for i in range(5): mx.sfx(cue['select'] + 0.3 + i * 0.1, pop(0.35), 1, -0.4 + i * 0.2); mx.music(at('select', 1, 0.2) + i * 0.22 + 0.2, kalimba(mf(SCALE[i + 2]), 1.0), 0.13, -0.4 + i * 0.2)
h0 = at('select', 1, 0.72); h1 = at('select', 1, 1.0, 0.2); t = h0; n = 0
while t < h1: mx.sfx(t, click(0.6), 1, (-0.4, 0.2, -0.2, 0.4, 0.0)[n % 5]); mx.music(t, marimba(mf(SCALE[(n * 3) % 9 + 1]), 0.3), 0.12); t += 0.17; n += 1
ding(h1, 81, 0.3); dn = at('select', 2, 0.55); mx.sfx(dn, whoosh(1.0, False, 0.25), 1, 0.2); mx.sfx(dn + 1.1, rustle(0.3, 0.4), 1, 0.0); melody(cue['select-s2'], dn, st, 0.11, 0.9)
co = cue['select-s3'] + 0.2; melody(co, cue['apple'] - 0.5, km, 0.15, 0.5, TUNE, 2); glint(co + 0.6, 0.0, 0.4)
# the apple
mx.bed(cue['apple'], cue['closing'], meadow, 0.32); mx.bed(cue['apple'], cue['closing'], wind, 0.14)
for k in range(4): mx.sfx(cue['apple'] + 0.8 + k * 2.6, chirp(0.3), 1, rng.uniform(-0.8, 0.8))
melody(cue['apple'] + 0.8, at('apple', 3, 0.3), st, 0.12, 1.1, TUNE2); hit = at('apple', 3, 0.72)
mx.sfx(hit - 0.34, rustle(0.3, 0.4), 1, -0.1); mx.sfx(hit, thud(0.7, 140, 0.18), 1, -0.1); mx.sfx(hit + 0.01, boing(260, 0.3, 0.35), 1, -0.1); mx.sfx(hit + 0.45, thud(0.4, 90, 0.2), 1, 0.1); mx.sfx(hit + 0.75, thud(0.25, 90, 0.15), 1, 0.2)
glint(hit + 1.3, 0.0, 0.5); ding(hit + 1.3, 78, 0.3); ding(hit + 1.5, 86, 0.2)
# the close: everyone arrives; the lights join; the title again
mx.bed(cue['closing'], D, meadow, 0.26, fo=2.5); mx.bed(cue['closing'], D, wind, 0.14, fo=2.5); a0 = cue['closing-s1'] + 0.2; a1 = at('closing', 2, 0.95)
mx.steps(a0 - 1.0, a1, 0.3, 'grass', 0.16, 0.0)
for i in range(7): a = a0 + 1.6 + (a1 - a0 - 1.6) * i / 6; glint(a, -0.7 + i * 0.23, 0.35); mx.music(a, kalimba(mf(SCALE[i + 2]), 1.8), 0.16, -0.7 + i * 0.23)
melody(cue['closing'] + 0.8, T_END, st, 0.12, 1.0); mx.pads([(a1, D - a1 - 1.0, 62, 'M7')], 0.3, cut=2600, att=1.5, rel=3.0, lo=50, hi=81)
for i in range(6): mx.music(a1 + 0.2 + i * 0.25 + 0.5, bell(mf(SCALE[i + 3] + 12), 2.5), 0.09, -0.6 + i * 0.24)
ding(T_END + 0.3, 62, 0.35); ding(T_END + 0.5, 74, 0.22); mx.sfx(T_END + 0.3, shimmer(4.0, 0.4, 86, 102, 14), 1, 0.0, 0.5)

mx.narrate()
mx.write(sys.argv[1] if len(sys.argv) > 1 else 'build/audio.wav', fade_out=2.5)
