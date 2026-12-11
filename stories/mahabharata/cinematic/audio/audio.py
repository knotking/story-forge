# Score and sound effects for "महाभारत". A tanpura-like drone on D all the way; a bansuri-like lead and plucked strings over it; a hand drum
# for the court and the festive scenes; far war drums and a conch for Kurukshetra; fire, dice, bowstrings, maces, wind and snow where the
# pictures show them. Every time comes from beats.json and every line length from the voice manifest (through narration()), with the same
# fractions the pictures use, so the sound follows the words when they change. (The pattern is the one in stories/bhagavad_gita and
# stories/the_story_of_krishna.)
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from audiolib import *
_N = {round(n['t'], 2): n['d'] for n in narration()}
B = beats(); cue = B['cues']; D = B['duration']
def ln(shot, k=1): return _N.get(round(cue[f'{shot}-s{k}'], 2), 6.0)             # how long that narration line is
def at(shot, k=None, f=0.0, dt=0.0): return (cue[shot] if k is None else cue[f'{shot}-s{k}'] + ln(shot, k) * f) + dt
def end(shot, k): return at(shot, k, 1.0)
mx = Mix(D)
T_END = end('closing', 1) + 0.6
CHAPTERS = ('kuru', 'dice', 'forest', 'peace', 'field', 'abhimanyu', 'kunti', 'gada', 'grief', 'journey')

# ---------------- the drone and the tunes ----------------
def tanpura(t0, t1, g=0.10):
    t = t0
    while t < t1 - 1:
        for k, m in enumerate((57, 62, 62, 50)): mx.music(t + k * 0.9, pluck(mf(m), 3.4, 0.6), g * (1.0 if k != 3 else 1.2), (-0.3, 0.2, 0.3, -0.1)[k])
        t += 3.6
tanpura(0.2, cue['dice']); tanpura(cue['dice'], cue['forest'], 0.06); tanpura(cue['forest'], cue['field']); tanpura(cue['field'], cue['grief'], 0.06); tanpura(cue['grief'], D - 3)
prog = []; t = 0.3
while t < D - 3: prog.append((t, 7.2, 62, 'sus4' if int(t / 7.2) % 4 == 3 else 'add9')); t += 7.2
mx.pads(prog, 0.13, cut=1000, att=2.0, rel=3.0, lo=45, hi=69)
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
def wardrums(t0, t1, g=0.3, step=0.6):
    t = t0; i = 0
    while t < t1 - 0.3:
        mx.music(t, timp(mf(38 if i % 4 == 0 else 45), 0.6, 1.2), g * (1.0 if i % 4 == 0 else 0.6), -0.2 if i % 2 else 0.2)
        t += step; i += 1
def conch(t, d=2.6, g=0.4): mx.sfx(t, (lead(mf(57), d, 2.0) + 0.5 * lead(mf(64), d, 2.0)) * np.minimum(1, tt(d) * 3), g, 0.0, 0.5)
def temple_bell(t, m=74, g=0.3): mx.music(t, bell(mf(m), 4.0), g)
def crowd(d): return 0.25 * bp(brown(d) + 0.3 * noise(d), 300, 1500)
def firebed(d): t = tt(d); return (0.3 * bp(noise(d), 300, 3000) * (0.6 + 0.4 * np.abs(np.sin(2 * np.pi * t * 3.1))) + 0.25 * lp(noise(d), 200))
def river(d): t = tt(d); return (0.3 * bp(brown(d) + 0.3 * noise(d), 150, 1400)) * (0.75 + 0.25 * np.sin(2 * np.pi * t / 3.1))
def battle(d): return 0.3 * bp(brown(d) + 0.4 * noise(d), 200, 1800) + 0.12 * lp(noise(d), 150)
def twang(t, g=0.5, pan=0.0): mx.sfx(t, pluck(mf(45), 0.5, 1.4), g, pan); mx.sfx(t + 0.02, whoosh(0.35, True, 0.3), 1, pan)
def clash(t, g=0.6): mx.sfx(t, clunk(1.0), 1, 0.0, 0.4); mx.music(t, bell(mf(90), 0.7), 0.2 * g); mx.sfx(t, thud(0.9, 70, 0.4), g, 0.0, 0.3)
fl = lambda f, d: bansuri(f, d); st = lambda f, d: pluck(f, max(1.2, d), 0.9); km = lambda f, d: kalimba(f, 1.6)
for k in CHAPTERS: temple_bell(cue[k] + 0.4, 62, 0.32); temple_bell(cue[k] + 0.55, 69, 0.17); mx.music(cue[k] + 0.3, timp(mf(38), 0.5, 3.0), 0.3)   # the bell and drum that open each parva

# ---------------- scene by scene ----------------
# the title: the river at dawn, a flute, birds
mx.bed(0, cue['kuru'], meadow, 0.3); mx.bed(0, cue['kuru'], river, 0.12); melody(1.0, cue['kuru'] - 1, fl, 0.17, 1.2); mx.sfx(0.6, shimmer(3.0, 0.4, 84, 100, 12), 1, 0.0); conch(0.9, 2.4, 0.16)
# Adi Parva: the court, the princes, the school, the arena
mx.bed(cue['kuru'], cue['cousins'], room, 0.2); melody(cue['kuru'] + 2.6, cue['cousins'] - 0.6, st, 0.14, 0.8)
tc = at('kuru', 1, 0.8); temple_bell(tc + 0.9, 78, 0.22); mx.sfx(tc + 0.9, shimmer(2.5, 0.35, 86, 100, 12), 1, 0.2, 0.4)
mx.bed(cue['cousins'], cue['karna'], meadow, 0.32); melody(cue['cousins'] + 0.8, cue['cousins-s2'] - 0.5, km, 0.15, 0.4, BRIGHT, TUNE, 2); tabla(cue['cousins'] + 0.8, cue['cousins-s2'] - 0.5, 0.17, 0.4)
for f in (0.5, 0.64, 0.73, 0.82, 0.93): mx.sfx(at('cousins', 1, f), boing(320, 0.25, 0.3), 1, 0.0)
melody(cue['cousins-s2'], cue['training'] - 0.5, st, 0.13, 0.7, SAD); mx.music(at('cousins', 2, 0.68), timp(mf(40), 0.5, 2.5), 0.35)
melody(cue['training'] + 0.8, cue['training-s2'] - 0.5, km, 0.14, 0.5, BRIGHT, TUNE2)
t0 = at('training', 1, 0.5); k = 0
while t0 + k * 1.5 + 1.0 < cue['training-s2'] - 0.4: twang(t0 + k * 1.5 + 0.99, 0.4, 0.1); mx.sfx(t0 + k * 1.5 + 1.2, thud(0.5, 110, 0.15), 1, 0.6); k += 1
tr = at('training', 2, 0.96); mx.pads([(at('training', 2, 0.5), tr - at('training', 2, 0.5) + 0.5, 62, 'sus4')], 0.2, cut=900, att=0.8, rel=1.0, lo=50, hi=74); twang(tr, 0.55, 0.0); mx.sfx(tr + 0.2, thud(0.6, 120, 0.15), 1, 0.4); temple_bell(tr + 0.3, 81, 0.2)
mx.bed(cue['karna'], cue['lac'], crowd, 0.3, fo=0.8); wardrums(cue['karna'] + 0.8, at('karna', 1, 0.6), 0.22)
mx.steps(at('karna', 1, 0.28), at('karna', 1, 0.6), 0.45, 'grass', 0.25, 0.5); melody(at('karna', 1, 0.62), cue['karna-s2'] - 0.4, st, 0.15, 0.6, BRIGHT, TUNE2)
tc = at('karna', 2, 0.42); melody(cue['karna-s2'], tc - 0.3, st, 0.12, 0.9, SAD); temple_bell(tc + 0.9, 78, 0.25); mx.sfx(tc + 0.9, shimmer(3.0, 0.4, 86, 100, 12), 1, 0.2, 0.4); melody(tc + 1.2, cue['lac'] - 0.5, km, 0.15, 0.45)
# the house of lac
mx.bed(cue['lac'], cue['swayamvara'], night, 0.3); melody(cue['lac'] + 0.8, at('lac', 1, 0.78), st, 0.12, 1.0, SAD)
tb = at('lac', 1, 0.8); mx.sfx(tb, whoosh(1.6, True, 0.4), 1, 0.3, 0.3); mx.music(tb + 0.2, timp(mf(38), 0.7, 3.5), 0.45); mx.bed(tb, cue['swayamvara'] + 0.5, firebed, 0.55, fi=1.5, fo=1.2)
mx.pads([(tb, cue['swayamvara'] - tb, 62, 'm7')], 0.22, cut=700, att=1.0, rel=2.0, lo=38, hi=62); mx.steps(cue['lac-s2'], cue['swayamvara'] - 0.6, 0.42, 'grass', 0.2, -0.3)
# the swayamvara
mx.bed(cue['swayamvara'], cue['indraprastha'], room, 0.22); mx.bed(cue['swayamvara'], cue['indraprastha'], crowd, 0.1); melody(cue['swayamvara'] + 0.8, cue['swayamvara-s2'] - 0.5, fl, 0.16, 0.9); tabla(cue['swayamvara'] + 0.8, cue['swayamvara-s2'] - 0.5, 0.14)
tr = at('swayamvara', 2, 0.62); mx.pads([(cue['swayamvara-s2'], tr - cue['swayamvara-s2'] + 0.3, 62, 'sus4')], 0.2, cut=900, att=0.8, rel=1.0, lo=50, hi=74); twang(tr, 0.55, 0.0); mx.sfx(tr + 0.18, thud(0.6, 120, 0.15), 1, -0.3); temple_bell(tr + 0.25, 81, 0.25)
mx.sfx(tr + 0.3, shimmer(3.5, 0.45, 86, 102, 14), 1, 0.0, 0.4); melody(tr + 0.6, cue['indraprastha'] - 0.5, km, 0.16, 0.4, BRIGHT, TUNE, 2); tabla(tr + 0.6, cue['indraprastha'] - 0.5, 0.18, 0.4)
# Indraprastha
mx.bed(cue['indraprastha'], cue['dice'], wind, 0.2); tk = at('indraprastha', 1, 0.52); melody(cue['indraprastha'] + 0.8, tk, st, 0.12, 0.9, SAD)
mx.sfx(tk, powerup(2.2, 0.2), 1, 0.3, 0.4); mx.sfx(tk + 0.4, shimmer(4.0, 0.45, 84, 102, 14), 1, 0.3, 0.5); melody(tk + 1.0, cue['indraprastha-s2'] - 0.4, fl, 0.17, 0.7, BRIGHT, TUNE2)
mx.pads([(cue['indraprastha-s2'] - 0.4, cue['dice'] - cue['indraprastha-s2'] + 0.4, 62, 'm7')], 0.24, cut=600, att=0.8, rel=2.0, lo=38, hi=62); mx.music(cue['indraprastha-s2'], timp(mf(38), 0.6, 3.0), 0.4)
# Sabha Parva: the dice, the hall, the prayer
mx.bed(cue['dice'], cue['exile'], room, 0.3); mx.pads([(cue['dice'], cue['sari-s3'] - cue['dice'], 62, 'm7')], 0.2, cut=650, att=1.5, rel=3.0, lo=38, hi=62); melody(cue['dice'] + 2.6, cue['dice-s2'] - 0.5, st, 0.12, 1.0, SAD)
def dice_roll(t, g=0.5):
    for i in range(5): mx.sfx(t + i * 0.1 + rng.uniform(0, 0.03), click(0.9), g, rng.uniform(-0.2, 0.2), 0.2)
dice_roll(at('dice', 1, 0.4) + 0.5, 0.35); dice_roll(cue['dice-s2'] + 0.25)
for i, f in enumerate((0.52, 0.64, 0.74, 0.9)): ts = at('dice', 2, f); dice_roll(ts - 0.05); mx.music(ts + 0.55, timp(mf(38 - (i == 3) * 2), 0.5 + 0.1 * i, 2.5), 0.4); mx.music(ts + 0.55, bell(mf(SAD[4 - i]), 2.0), 0.14, 0.4)
melody(cue['sari'] + 0.8, cue['sari-s3'] - 0.6, st, 0.12, 1.1, SAD, TUNE2); mx.sfx(at('sari', 1, 0.62), rustle(0.5, 0.5), 1, 0.2); mx.music(at('sari', 1, 0.62), timp(mf(36), 0.6, 3.0), 0.4)
tl = at('sari', 3, 0.3); tq = at('sari', 3, 0.86); mx.sfx(at('sari', 3, 0.1), shimmer(5.0, 0.5, 86, 104, 16), 1, -0.3, 0.5); temple_bell(tl - 0.3, 74, 0.35)
mx.pads([(at('sari', 3, 0.1), cue['exile'] - at('sari', 3, 0.1), 62, 'M7')], 0.3, cut=2400, att=1.2, rel=3.0, lo=50, hi=81); melody(tl, cue['exile'] - 0.6, fl, 0.17, 0.9)
tk = tl
while tk < tq: mx.sfx(tk, rustle(0.45, 0.35), 1, rng.uniform(0.0, 0.5)); tk += 0.52
mx.sfx(tq + 0.5, thud(0.5, 70, 0.4), 1, 0.5); mx.sfx(tq + 0.3, breath(False, 0.4, 0.8), 1, 0.5)
# the sentence, and the road
mx.bed(cue['exile'], cue['forest'], wind, 0.3); mx.steps(cue['exile'] + 0.2, cue['forest'] - 0.3, 0.3, 'grass', 0.18, 0.2); melody(cue['exile'] + 0.8, cue['forest'] - 0.6, fl, 0.14, 1.4, SAD)
# the forest; Virata
mx.bed(cue['forest'], cue['virata'], meadow, 0.3); mx.bed(cue['forest'], cue['virata'], firebed, 0.08); melody(cue['forest'] + 2.6, at('forest', 1, 0.6), km, 0.13, 0.9)
for k in range(3): mx.sfx(cue['forest'] + 0.9 + k * 2.2, chirp(0.3), 1, rng.uniform(-0.8, 0.8))
tw = at('forest', 1, 0.62); mx.sfx(tw, shimmer(4.0, 0.5, 86, 104, 16), 1, 0.5, 0.5); mx.sfx(tw + 0.2, powerup(1.6, 0.2), 1, 0.5, 0.4); temple_bell(tw + 1.5, 74, 0.3)
mx.bed(cue['virata'], cue['peace'], room, 0.2); melody(cue['virata'] + 0.8, cue['peace'] - 0.6, km, 0.15, 0.4, BRIGHT, TUNE, 2); tabla(cue['virata'] + 0.8, cue['peace'] - 0.6, 0.17, 0.4)
for f in (0.36, 0.56, 0.72, 0.9, 0.95, 1.0): mx.sfx(at('virata', 1, f), boing(300, 0.22, 0.3), 1, 0.0)
# Udyoga Parva: the embassy
mx.bed(cue['peace'], cue['field'], room, 0.28); melody(cue['peace'] + 2.6, cue['peace-s2'] - 0.5, st, 0.12, 1.0, SAD); mx.music(at('peace', 1, 0.5), timp(mf(38), 0.5, 2.5), 0.35)
mx.steps(cue['peace-s2'] - 0.4, cue['peace-s2'] + 1.6, 0.5, 'wood', 0.2, -0.5); melody(cue['peace-s2'] + 0.6, cue['peace-s3'] - 0.6, fl, 0.17, 0.9)
tv = at('peace', 2, 0.66)
for i in range(5): mx.music(tv + 0.2 + i * 0.22, kalimba(mf(BRIGHT[i + 2]), 1.2), 0.18, -0.4)
tp = cue['peace-s3'] + 0.2; mx.music(tp, timp(mf(36), 0.9, 4.0), 0.5); mx.sfx(tp, thud(0.8, 60, 0.5), 1, 0.3, 0.3); mx.pads([(tp, cue['field'] - tp, 62, 'm7')], 0.28, cut=650, att=0.5, rel=2.5, lo=38, hi=62)
tl = at('peace', 3, 0.66); mx.steps(tl, tl + 3.0, 0.55, 'wood', 0.2, -0.5); wardrums(tl, cue['field'], 0.22, 0.8)
# Kurukshetra: the chariot, the doubt, the teaching
mx.bed(cue['field'], cue['bhishma'], wind, 0.25); conch(cue['field'] + 0.9, 2.6, 0.4); conch(cue['field'] + 2.6, 2.2, 0.22); wardrums(cue['field'] + 0.6, cue['gita'], 0.3)
mx.sfx(cue['field'], lp(rumble(cue['gita'] - cue['field'], 1.0), 300) * 0.5, 0.3)
tk = cue['field'] + 0.2
while tk < cue['gita'] - 0.3: mx.sfx(tk, step('grass', 0.5), 0.45, 0.2); tk += 0.175
tb = at('gita', 1, 0.7); mx.sfx(tb + 0.5, clunk(0.6), 1, -0.4, 0.3); mx.sfx(tb, breath(False, 0.3, 0.8), 1, -0.2); melody(cue['gita'] + 1.0, cue['gita-s2'] - 0.5, fl, 0.13, 1.4, SAD)
tc = at('gita', 2, 0.5); mx.pads([(cue['gita-s2'] - 0.4, cue['bhishma'] - cue['gita-s2'], 62, 'M7')], 0.3, cut=2400, att=1.0, rel=3.0, lo=50, hi=81)
temple_bell(tc, 62, 0.4); mx.sfx(tc, shimmer(4.0, 0.45, 86, 102, 14), 1, 0.3, 0.5); melody(tc + 0.8, cue['bhishma'] - 0.6, st, 0.15, 0.7)
# the war: Bhishma
def war(t0, t1, g=0.4): mx.bed(t0, t1, battle, g, fo=1.0); wardrums(t0 + 0.4, t1 - 0.4, 0.3, 0.45)
war(cue['bhishma'], cue['bhishma-s2'] - 0.4); conch(cue['bhishma'] + 0.5, 2.2, 0.3)
tk = cue['bhishma'] + 0.74 * 1.1
while tk < cue['bhishma-s2'] - 0.6: twang(tk, 0.35, 0.3); tk += 1.1
mx.bed(cue['bhishma-s2'] - 0.4, cue['abhimanyu'], wind, 0.3); melody(cue['bhishma-s2'], cue['abhimanyu'] - 0.6, fl, 0.15, 1.5, SAD); temple_bell(cue['bhishma-s2'] + 0.2, 50, 0.35)
# Drona Parva: the wheel formation; Abhimanyu
mx.pads([(cue['abhimanyu'], cue['abhimanyu-s3'] - cue['abhimanyu'], 62, 'm7')], 0.24, cut=700, att=1.0, rel=2.0, lo=38, hi=62); wardrums(at('abhimanyu', 1, 0.5) - 0.6, cue['abhimanyu-s2'] - 0.5, 0.26, 0.5)
ta = at('abhimanyu', 2, 0.4); n = 0
while ta + n * 0.5 < cue['abhimanyu-s3'] - 0.6: mx.music(ta + n * 0.5, marimba(mf(SAD[min(9, 2 + n // 2)]), 0.4), 0.16, 0.0); n += 1
for i in range(6): mx.sfx(ta + (cue['abhimanyu-s3'] - 0.5 - ta) * (i + 0.6) / 6, clunk(0.5), 1, 0.0, 0.4)
tf = at('abhimanyu', 3, 0.62); war(cue['abhimanyu-s3'] - 0.4, tf + 0.6, 0.45); mx.music(tf, timp(mf(36), 0.9, 4.5), 0.5); mx.bed(tf, cue['kunti'], wind, 0.3); temple_bell(tf + 0.8, 50, 0.35); melody(tf + 1.0, cue['kunti'] - 0.4, fl, 0.15, 1.6, SAD, TUNE2)
# Karna Parva
mx.bed(cue['kunti'], cue['wheel'], river, 0.3); mx.bed(cue['kunti'], cue['wheel'], meadow, 0.15); melody(cue['kunti'] + 2.6, cue['wheel'] - 0.6, st, 0.14, 1.1, SAD)
mx.steps(at('kunti', 1, 0.3), at('kunti', 1, 0.3) + 2.2, 0.5, 'grass', 0.2, -0.5); temple_bell(at('kunti', 1, 0.72), 69, 0.22)
tr = at('wheel', 1, 0.78); war(cue['wheel'], tr + 0.3, 0.4)
tk = cue['wheel'] + 1.0
while tk < tr - 0.5: mx.sfx(tk, creak(0.5, 0.35), 1, 0.5); tk += 1.26
twang(tr, 0.6, -0.4); mx.music(tr + 0.2, timp(mf(36), 1.0, 4.5), 0.55); mx.sfx(tr + 0.2, shimmer(3.5, 0.4, 80, 96, 10), 1, 0.4, 0.5); mx.bed(tr + 0.3, cue['gada'], wind, 0.3); temple_bell(tr + 1.2, 50, 0.35)
# Shalya Parva
mx.bed(cue['gada'], cue['grief'], river, 0.22); mx.bed(cue['gada'], cue['grief'], wind, 0.2); melody(cue['gada'] + 2.6, at('gada', 1, 0.6), st, 0.12, 1.0, SAD)
tu = at('gada', 1, 0.62); mx.sfx(tu, splash(0.5, 1.4), 1, 0.4, 0.3); mx.sfx(tu + 0.8, splash(0.3, 0.9), 1, 0.4, 0.3)
tfall = at('gada', 2, 0.5); tk = cue['gada-s2'] - 0.4 + 0.6 * 0.9
while tk < tfall: clash(tk); tk += 0.9
wardrums(cue['gada-s2'] - 0.4, tfall, 0.26, 0.45); mx.sfx(tfall + 0.3, thud(1.0, 55, 0.6), 1, 0.3, 0.3); mx.sfx(tfall + 0.6, clunk(0.8), 1, 0.1, 0.4); conch(tfall + 1.4, 3.0, 0.3)
# Stri and Shanti Parvas
mx.bed(cue['grief'], cue['rajdharma'], wind, 0.3); mx.bed(cue['grief'], cue['rajdharma'], night, 0.2); melody(cue['grief'] + 2.6, cue['rajdharma'] - 0.6, fl, 0.16, 1.6, SAD)
for k in range(5): temple_bell(cue['grief'] + 3.0 + k * 3.1, (50, 57, 50, 62, 57)[k], 0.16)
mx.bed(cue['rajdharma'], cue['crown'], wind, 0.22); melody(cue['rajdharma'] + 0.8, cue['crown'] - 0.5, st, 0.15, 0.8)
mx.bed(cue['crown'], cue['journey'], room, 0.2); mx.bed(cue['crown'], cue['journey'], crowd, 0.1); tc = at('crown', 1, 0.44); melody(cue['crown'] + 2.6, cue['journey'] - 0.6, km, 0.16, 0.4, BRIGHT, TUNE, 2); tabla(cue['crown'] + 2.6, cue['journey'] - 0.6, 0.18, 0.4)
temple_bell(tc + 0.9, 74, 0.3); mx.sfx(tc + 0.9, shimmer(4.0, 0.45, 86, 102, 14), 1, 0.0, 0.5); conch(tc + 1.0, 2.6, 0.25)
# the last journey
mx.bed(cue['journey'], cue['heaven'], wind, 0.5, fo=2.0); mx.steps(cue['journey'] + 0.3, cue['heaven'] - 0.5, 0.38, 'grass', 0.14, 0.2); melody(cue['journey'] + 2.6, cue['journey-s2'] - 0.5, fl, 0.15, 1.3, BRIGHT, TUNE2)
mx.sfx(at('journey', 1, 0.8) - 0.6, bark(0.25, 480), 1, -0.6, 0.3); mx.sfx(at('journey', 1, 0.8) - 0.3, bark(0.2, 520), 1, -0.6, 0.3)
melody(cue['journey-s2'], cue['heaven'] - 0.6, fl, 0.14, 1.6, SAD)
for f in (0.06, 0.2, 0.33, 0.46, 0.6): mx.music(at('journey', 2, f) + 0.3, bell(mf(57), 2.5), 0.16, -0.3)
mx.bed(cue['heaven'], cue['closing'], wind, 0.18); mx.pads([(cue['heaven'], cue['closing'] - cue['heaven'], 62, 'M7')], 0.26, cut=2400, att=1.5, rel=3.0, lo=50, hi=81); mx.sfx(cue['heaven'] + 0.5, shimmer(5.0, 0.45, 86, 104, 16), 1, 0.4, 0.5)
melody(cue['heaven'] + 1.2, cue['heaven-s2'] - 0.6, st, 0.14, 0.9); mx.sfx(at('heaven', 1, 0.56) + 0.5, bark(0.2, 540), 1, -0.2, 0.3)
tx = at('heaven', 2, 0.2); mx.sfx(tx - 1.0, powerup(1.6, 0.22), 1, -0.1, 0.4); mx.sfx(tx, shimmer(5.0, 0.5, 86, 104, 16), 1, -0.1, 0.5); temple_bell(tx + 0.2, 74, 0.35); melody(tx + 1.0, cue['closing'] - 0.6, fl, 0.18, 0.9)
# the close
mx.bed(cue['closing'], D, meadow, 0.3, fo=2.5); mx.bed(cue['closing'], D, river, 0.1, fo=2.5); melody(cue['closing'] + 0.8, D - 3.5, fl, 0.2, 1.1, BRIGHT, TUNE2); temple_bell(T_END, 62, 0.35); temple_bell(T_END + 0.2, 74, 0.2); conch(T_END + 0.3, 3.0, 0.2)

mx.narrate()
mx.write(sys.argv[1] if len(sys.argv) > 1 else 'build/audio.wav', fade_out=2.5)
