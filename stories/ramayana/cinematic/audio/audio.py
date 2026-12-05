# Score + sound effects for "रामायण". A tanpura drone on D all the way; a flute-like lead (bansuri) and plucked strings over it;
# soft hand drums for the bright scenes, war drums in Lanka, near silence for Sita in the grove, bells and quick strings for the lamps.
# Every time comes from beats.json, and line lengths from the voice manifest, so the sound follows the words when they change.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from audiolib import *
_N = {round(n['t'], 2): n['d'] for n in narration()}
B = beats(); cue = B['cues']; D = B['duration']
IDS = [k for k in cue if '-' not in k]
def ln(scene, k=1): return _N.get(round(cue[f'{scene}-s{k}'], 2), 6.0)           # how long that narration line is
def at(scene, k=None, f=0.0, dt=0.0): return (cue[scene] if k is None else cue[f'{scene}-s{k}'] + ln(scene, k) * f) + dt
def end(scene): i = IDS.index(scene); return cue[IDS[i + 1]] if i + 1 < len(IDS) else D
mx = Mix(D)

# ---------------- the drone and the tunes ----------------
def tanpura(t0, t1, g=0.11):
    t = t0; i = 0
    while t < t1 - 1:
        for k, m in enumerate((57, 62, 62, 50)): mx.music(t + k * 0.9, pluck(mf(m), 3.4, 0.6), g * (1.0 if k != 3 else 1.2), (-0.3, 0.2, 0.3, -0.1)[k])
        t += 3.6; i += 1
quiet = (cue['ashoka'], cue['burn'])
tanpura(0.2, quiet[0]); tanpura(quiet[0], quiet[1], 0.05); tanpura(quiet[1], D - 3)
prog = []; t = 0.3
while t < D - 3: prog.append((t, 7.2, 62, 'sus4' if int(t / 7.2) % 4 == 3 else 'add9')); t += 7.2
mx.pads(prog, 0.16, cut=1000, att=2.0, rel=3.0, lo=45, hi=69)
BRIGHT = [62, 64, 66, 69, 71, 74, 76, 78, 81, 83]      # sa re ga pa dha: a bright five-note raga
SAD = [62, 63, 65, 69, 70, 74, 75, 77, 81, 82]         # komal re-ga-dha colours for the sorrowful scenes
WAR = [62, 65, 67, 69, 72, 74, 77, 79, 81, 84]
TUNE = [0, 2, 3, 4, 3, 2, 4, 5, 4, 3, 2, 1, 2, 0, 3, 2]; TUNE2 = [4, 5, 7, 5, 4, 3, 4, 2, 3, 4, 5, 4, 3, 2, 1, 0]
def bansuri(f, d): return whistle(f, d) * 0.6 + lead(f, d, 4.5) * 0.25
def melody(t0, t1, inst, g, step=1.0, scale=BRIGHT, tune=TUNE, shift=0, hold=1.6):
    t = t0; i = 0
    while t < t1 - 0.5:
        n = tune[i % 16]
        if n != tune[(i - 1) % 16] or i % 4 == 0: mx.music(t, inst(mf(scale[n + shift]), step * hold), g, 0.25 * (-1) ** i)
        t += step * (2 if i % 8 == 7 else 1); i += 1
def tabla(t0, t1, g=0.22, step=0.5):
    t = t0; i = 0
    while t < t1 - 0.3:
        if i % 8 in (0, 3, 6): mx.music(t, thud(0.5, 78, 0.3), g, -0.2)
        if i % 8 in (2, 4, 5, 7): mx.music(t, marimba(mf(62 if i % 8 != 5 else 69), 0.22), g * 0.55, 0.3)
        if i % 8 == 0: mx.music(t, thud(0.6, 58, 0.45), g * 0.8, -0.1)
        t += step; i += 1
def wardrums(t0, t1, g=0.4):
    t = t0; i = 0
    while t < t1 - 0.3:
        mx.music(t, timp(mf(38 if i % 4 == 0 else 45), 0.6, 1.2), g * (1.0 if i % 4 == 0 else 0.6), -0.2 if i % 2 else 0.2)
        if i % 4 == 3: mx.music(t + 0.25, thud(0.6, 70, 0.3), g * 0.6)
        t += 0.5; i += 1
def conch(t, d=2.6, g=0.5): mx.sfx(t, (lead(mf(57), d, 2.0) + 0.5 * lead(mf(64), d, 2.0)) * np.minimum(1, tt(d) * 3), g, 0.0, 0.5)
def temple_bell(t, m=74, g=0.3): mx.music(t, bell(mf(m), 4.0), g)
fl = lambda f, d: bansuri(f, d); st = lambda f, d: pluck(f, max(1.2, d), 0.9); km = lambda f, d: kalimba(f, 1.6)

# ---------------- scene by scene ----------------
# Valmiki; Bal Kand
mx.bed(0, cue['ayodhya'], meadow, 0.3); melody(at('valmiki', None, 0, 1.0), cue['ayodhya'] - 1, fl, 0.15, 1.2)
mx.sfx(at('valmiki', 2, 0.1), chirp(0.4), 1, 0.4); mx.sfx(at('valmiki', 2, 0.2), chirp(0.3), 1, 0.5); temple_bell(at('valmiki', 2, 0.86), 74, 0.35); mx.sfx(at('valmiki', 2, 0.86), shimmer(3.0, 0.4, 84, 100, 12), 1, 0.0)
for k in ('ayodhya', 'manthara', 'panchavati', 'kishkindha', 'leap', 'bridge', 'uttar'): temple_bell(cue[k] + 0.2, 62, 0.4); temple_bell(cue[k] + 0.35, 69, 0.22)   # the bell that opens each book
melody(cue['ayodhya'] + 2.2, cue['mithila'], st, 0.15, 0.6); tabla(cue['ayodhya'] + 2.2, cue['mithila'], 0.18)
for f in (0.4, 0.6, 0.84): temple_bell(at('ayodhya', 2, f), 81, 0.16)
for f in (0.36, 0.52, 0.84, 0.95): temple_bell(at('brothers', 1, f), 78, 0.18)
mx.bed(cue['vishwamitra'], cue['mithila'], meadow, 0.3); mx.steps(cue['vishwamitra'] + 0.3, cue['mithila'] - 0.3, 0.45, 'grass', 0.25)
melody(cue['mithila'] + 0.5, at('mithila', 2, 0.55), fl, 0.14, 1.0, BRIGHT, TUNE2)
tb = at('mithila', 2, 0.9); mx.sfx(tb - 2.2, creak(1.6, 0.35), 1, 0.2); mx.sfx(tb, clunk(1.0), 1, 0.2, 0.5); mx.music(tb, timp(mf(38), 0.9, 3.5), 0.5); mx.sfx(tb + 0.05, shimmer(3.0, 0.5, 86, 102, 14), 1, 0.0, 0.4)
melody(cue['wedding'], cue['manthara'], km, 0.16, 0.3, BRIGHT, TUNE, 2); tabla(cue['wedding'], cue['manthara'], 0.2, 0.3); conch(cue['wedding'] + 0.3, 2.0, 0.3)
# Ayodhya Kand
melody(cue['manthara'] + 2.4, cue['exile'], fl, 0.13, 1.4, SAD)
for k, f in ((2, 0.36), (2, 0.62)): mx.music(at('manthara', k, f), timp(mf(38), 0.5, 2.5), 0.35); temple_bell(at('manthara', k, f), 63, 0.2)
melody(cue['exile'] + 0.5, cue['ganga-s2'] - 1, fl, 0.14, 1.2, SAD, TUNE2); mx.steps(cue['exile'] + 0.3, cue['ganga'] - 0.3, 0.5, 'grass', 0.22)
mx.bed(cue['ganga'], cue['ganga-s2'], wind, 0.2)
tg = cue['ganga'] + 0.6
while tg < cue['ganga-s2'] - 0.8: mx.sfx(tg, splash(0.25, 0.7), 1, -0.2); tg += 1.6
mx.bed(cue['ganga-s2'] - 0.3, cue['bharat'], room, 0.2); temple_bell(at('ganga', 2, 0.6), 50, 0.4); mx.sfx(at('ganga', 2, 0.9), breath(False, 0.3, 0.8), 1, 0.3)
mx.bed(cue['bharat'], cue['bharat-s2'], meadow, 0.3); melody(cue['bharat'] + 0.5, cue['bharat-s2'], st, 0.13, 1.0, SAD)
melody(cue['bharat-s2'], cue['panchavati'], fl, 0.15, 1.0); temple_bell(at('bharat', 2, 0.25), 74, 0.3); mx.sfx(at('bharat', 2, 0.25), shimmer(2.5, 0.4, 84, 98, 10), 1)
# Aranya Kand
mx.bed(cue['panchavati'], cue['abduct'] + 3, meadow, 0.4); melody(cue['panchavati'] + 2.4, cue['panchavati-s2'], fl, 0.14, 0.8, BRIGHT, TUNE2)
for k in range(6): mx.sfx(cue['panchavati'] + 1 + k * 2.3, chirp(0.3), 1, rng.uniform(-0.8, 0.8))
mx.music(at('panchavati', 2, 0.46), timp(mf(41), 0.5, 2.0), 0.4); mx.sfx(at('panchavati', 2, 0.5), whoosh(0.6, True, 0.4), 1, 0.4); mx.sfx(at('panchavati', 2, 0.6), clunk(0.6), 1, 0.1)
mx.steps(at('panchavati', 2, 0.8), cue['deer'], 0.22, 'grass', 0.3, 0.5)
melody(cue['deer'] + 0.3, at('deer', 2, 0.2), km, 0.15, 0.4, BRIGHT, TUNE, 2); mx.sfx(at('deer', 1, 0.4), shimmer(3.0, 0.45, 88, 104, 16), 1, 0.4)
mx.steps(at('deer', 2, 0.2), at('deer', 2, 0.6), 0.18, 'grass', 0.3, 0.6); mx.steps(at('deer', 2, 0.74), cue['abduct'], 0.2, 'grass', 0.28, 0.5)
mx.pads([(cue['abduct'], cue['kishkindha'] - cue['abduct'] - 4, 62, 'm7')], 0.22, cut=700, att=1.5, rel=3.0, lo=38, hi=62)
mx.sfx(cue['abduct'], lp(rumble(cue['jatayu'] - cue['abduct'], 1.0), 240), 0.35); ta = at('abduct', 1, 0.44)
mx.sfx(ta - 0.5, whoosh(1.4, True, 0.5), 1, 0.0, 0.3); mx.music(ta, timp(mf(38), 0.8, 3.0), 0.5); mx.bed(ta, cue['jatayu-s2'], wind, 0.6)
melody(ta + 0.5, cue['jatayu-s2'], fl, 0.13, 0.9, SAD, TUNE2, 2)
for f in (0.34, 0.44, 0.54): mx.sfx(at('jatayu', 1, f), whoosh(0.4, True, 0.4), 1, 0.3); mx.sfx(at('jatayu', 1, f) + 0.2, clunk(0.5), 1, 0.2)
mx.sfx(at('jatayu', 1, 0.64), whoosh(1.8, False, 0.4), 1, 0.3, 0.3)
mx.bed(cue['jatayu-s2'] - 0.4, cue['kishkindha'], meadow, 0.25); melody(cue['jatayu-s2'], cue['kishkindha'] - 0.5, fl, 0.14, 1.5, SAD); temple_bell(at('jatayu', 2, 1.0, 0.3), 57, 0.3)
# Kishkindha Kand
mx.bed(cue['kishkindha'], cue['shore'], meadow, 0.25); melody(cue['kishkindha'] + 2.4, cue['shore'], st, 0.15, 0.5); tabla(cue['kishkindha'] + 2.4, cue['shore'], 0.2)
temple_bell(at('kishkindha', 1, 0.4), 81, 0.22); temple_bell(at('kishkindha', 2, 0.06), 78, 0.18); mx.music(at('kishkindha', 2, 0.26), timp(mf(41), 0.4, 2.0), 0.3)
ts = at('kishkindha', 3, 0.24); mx.sfx(ts, whoosh(0.5, True, 0.5), 1, 0.3); mx.music(ts + 0.3, timp(mf(38), 0.6, 2.5), 0.4); conch(at('kishkindha', 3, 0.62), 2.0, 0.35)
for f in (0.44, 0.76, 0.95): temple_bell(at('search', 2, f), 78, 0.18)
mx.bed(cue['shore'], cue['ashoka'], wind, 0.35); melody(cue['shore'] + 0.5, at('shore', 1, 0.6), fl, 0.14, 1.0)
tr = at('shore', 1, 0.8); mx.sfx(tr, powerup(2.0, 0.35), 1, 0.2, 0.5); mx.sfx(tr + 0.4, shimmer(3.0, 0.5, 84, 102, 14), 1, 0.2)
# Sundar Kand
mx.sfx(cue['leap'] + 2.0, whoosh(2.4, True, 0.5), 1, 0.0, 0.3); melody(cue['leap'] + 2.4, cue['ashoka'] - 0.5, st, 0.17, 0.4, BRIGHT, TUNE2, 2); tabla(cue['leap'] + 2.4, cue['ashoka'] - 0.5, 0.22, 0.4)
tw = cue['leap'] + 1
while tw < cue['ashoka'] - 1: mx.sfx(tw, splash(0.18, 1.0), 1, rng.uniform(-0.6, 0.6)); tw += 2.1
mx.bed(cue['ashoka'], cue['burn'], night, 0.35); melody(cue['ashoka'] + 1.0, at('ashoka', 2, 0.3), fl, 0.1, 2.0, SAD)
tk = at('ashoka', 2, 0.42); temple_bell(tk, 78, 0.2); mx.sfx(tk, shimmer(3.5, 0.35, 86, 100, 10), 1, -0.2); melody(tk + 0.5, cue['burn'] - 0.5, fl, 0.12, 1.4)
mx.sfx(cue['burn'], lp(rumble(cue['bridge'] - cue['burn'], 1.0), 300) * np.linspace(0.3, 1, int(SR * (cue['bridge'] - cue['burn']))), 0.4)
mx.sfx(at('burn', 1, 0.55), whoosh(0.8, True, 0.4), 1, -0.2); wardrums(cue['burn-s2'], cue['bridge'] - 0.6, 0.3)
fire_bed = lambda d: 0.5 * bp(noise(d), 300, 3000) * (0.6 + 0.4 * np.abs(lp(noise(d), 12)) * 8).clip(0, 1.5)
mx.bed(cue['burn-s2'], cue['bridge'], fire_bed, 0.3, 1.0, 1.0); melody(cue['burn-s2'] + 0.3, cue['bridge'] - 0.5, st, 0.14, 0.4, WAR)
# Yuddha Kand
mx.bed(cue['bridge'], cue['lanka'], wind, 0.35); melody(cue['bridge'] + 2.4, cue['lanka'] - 0.5, st, 0.16, 0.5); tabla(cue['bridge'] + 2.4, cue['lanka'] - 0.5, 0.24)
tw = cue['bridge'] + 1.4
while tw < cue['lanka'] - 1: mx.sfx(tw, splash(0.3, 0.8), 1, rng.uniform(-0.2, 0.7)); mx.sfx(tw - 0.1, clunk(0.4), 1, 0.3); tw += 1.1
mx.pads([(cue['lanka'], cue['lanka-s3'] - cue['lanka'], 62, 'm7')], 0.26, cut=700, att=1.0, rel=2.5, lo=38, hi=62); mx.bed(cue['lanka'], cue['lanka-s3'], room, 0.2)
tl = cue['lanka'] + 0.5
while tl < cue['lanka-s3'] - 1: mx.music(tl, timp(mf(38), 0.5, 2.5), 0.3); tl += 2.4
for k, f in ((1, 0.1), (1, 0.52), (1, 0.8), (2, 0.06), (2, 0.3)): temple_bell(at('lanka', k, f), 65 if k == 1 else 74, 0.18)
melody(cue['lanka'] + 1, cue['lanka-s3'], fl, 0.1, 1.4, WAR); mx.bed(cue['lanka-s3'] - 0.3, cue['war'], wind, 0.3); melody(cue['lanka-s3'], cue['war'] - 0.5, fl, 0.15, 0.9)
conch(cue['war'] + 0.3, 2.4, 0.5); wardrums(cue['war'] + 0.6, cue['sanjeevani'] - 0.4, 0.42); melody(cue['war'] + 1, cue['sanjeevani'] - 0.5, st, 0.13, 0.4, WAR, TUNE2)
mx.sfx(cue['war'], lp(rumble(cue['sanjeevani'] - cue['war'], 1.0), 300), 0.35)
tw = cue['war'] + 1
while tw < cue['sanjeevani'] - 1: mx.sfx(tw, whoosh(0.35, bool(int(tw * 3) % 2), 0.25), 1, rng.uniform(-0.7, 0.7)); tw += 0.7
mx.sfx(at('war', 1, 0.3), roar(1.6, 0.4, 70), 1, 0.5, 0.4); mx.music(at('war', 1, 0.8, 0.5), timp(mf(36), 0.9, 3.0), 0.5); mx.sfx(at('war', 1, 0.8, 0.6), thud(0.9, 45, 1.0), 1, 0.5, 0.4)
tm = at('war', 2, 0.3); mx.sfx(tm, whoosh(0.5, False, 0.5), 1, 0.2); mx.sfx(tm + 0.35, powerup(0.8, 0.3), 1, -0.2, 0.4); mx.music(tm + 0.4, timp(mf(38), 0.7, 3.0), 0.5)
mx.bed(cue['sanjeevani'], cue['sanjeevani-s2'], night, 0.35); melody(cue['sanjeevani'] + 0.5, cue['sanjeevani-s2'] - 0.5, fl, 0.12, 1.6, SAD)
c1 = cue['sanjeevani-s2'] - 0.3; mx.bed(c1, cue['sanjeevani-s3'], wind, 0.5); mx.sfx(c1, whoosh(1.6, True, 0.45), 1, -0.3, 0.3); melody(c1 + 0.5, cue['sanjeevani-s3'] - 0.5, st, 0.16, 0.4, BRIGHT, TUNE2, 2); tabla(c1 + 0.5, cue['sanjeevani-s3'] - 0.5, 0.2, 0.4)
tb2 = at('sanjeevani', 2, 0.55); mx.sfx(tb2, rumble(1.6, 0.5), 1, 0.3); mx.sfx(tb2 + 0.2, shimmer(4.0, 0.5, 86, 104, 16), 1, 0.2, 0.4)
temple_bell(at('sanjeevani', 3, 0.1), 74, 0.35); mx.sfx(at('sanjeevani', 3, 0.05), shimmer(3.0, 0.45, 84, 100, 12), 1); melody(cue['sanjeevani-s3'] + 0.5, cue['ravana'] - 0.5, fl, 0.15, 0.8)
mx.sfx(cue['ravana'], lp(rumble(at('ravana', 2, 0.2) - cue['ravana'], 1.0), 300), 0.4); wardrums(cue['ravana'] + 0.3, at('ravana', 2, 0.13), 0.45); conch(cue['ravana'] + 0.2, 2.0, 0.4)
rel = at('ravana', 2, 0.13); mx.sfx(rel - 1.2, powerup(1.2, 0.35), 1, -0.3, 0.4); mx.sfx(rel, whoosh(0.6, True, 0.6), 1, 0.0, 0.4); mx.music(rel + 0.3, timp(mf(36), 1.0, 5.0), 0.6); mx.sfx(rel + 0.3, thud(1.0, 42, 1.4), 1, 0.3, 0.5)
win = at('ravana', 2, 0.42); conch(win, 3.2, 0.6); mx.pads([(win, cue['return'] - win + 2, 62, 'M7')], 0.36, cut=2600, att=1.0, rel=3.0, lo=50, hi=81); mx.sfx(win + 0.5, shimmer(6.0, 0.5, 86, 104, 16), 1, 0.0, 0.5)
melody(win + 1.5, cue['return'], st, 0.16, 0.6, BRIGHT, TUNE, 2)
# home
mx.bed(cue['return'], cue['diwali'], wind, 0.35); melody(cue['return'] + 0.3, cue['diwali'], fl, 0.16, 0.6, BRIGHT, TUNE2, 2); tabla(cue['return'] + 0.3, cue['diwali'], 0.22)
mx.bed(cue['diwali'], cue['coronation'], night, 0.2); melody(cue['diwali'], cue['coronation'], km, 0.17, 0.25, BRIGHT, TUNE, 3); melody(cue['diwali'] + 0.1, cue['coronation'], st, 0.12, 0.5, BRIGHT, TUNE2); tabla(cue['diwali'], cue['coronation'], 0.22, 0.25)
for k in range(9): temple_bell(cue['diwali'] + 0.5 + k * 0.5, BRIGHT[k % 5] + 12, 0.14)
mx.sfx(cue['diwali'] + 0.4, shimmer(end('diwali') - cue['diwali'] - 1, 0.4, 88, 106, 14), 1, 0.0, 0.3)
conch(cue['coronation'] + 0.3, 2.6, 0.5); conch(at('coronation', 1, 0.6), 3.0, 0.55); melody(cue['coronation'] + 0.5, cue['uttar'] - 1, st, 0.16, 0.5, BRIGHT, TUNE, 2); tabla(cue['coronation'] + 0.5, cue['uttar'] - 1, 0.22)
for k in range(5): temple_bell(at('coronation', 1, 0.6, k * 0.7), BRIGHT[k] + 12, 0.2)
mx.pads([(at('coronation', 1, 0.6), cue['uttar'] - at('coronation', 1, 0.6), 62, 'M7')], 0.3, cut=2400, att=1.0, rel=2.5, lo=50, hi=81)
# Uttar Kand and the close
mx.bed(cue['uttar'], cue['closing'], meadow, 0.3); melody(cue['uttar'] + 2.4, cue['uttar-s2'], fl, 0.13, 1.3)
melody(cue['uttar-s2'] + 0.4, cue['uttar-s3'] - 0.6, st, 0.17, 0.5, BRIGHT, TUNE2, 2)      # the boys' veena
melody(cue['uttar-s3'], cue['closing'] - 0.5, fl, 0.13, 1.6, SAD, TUNE2); to = at('uttar', 3, 0.3); mx.sfx(to, shimmer(6.0, 0.45, 84, 100, 12), 1, 0.2, 0.5); temple_bell(to + 0.5, 62, 0.35); temple_bell(at('uttar', 3, 1.0, 0.6), 57, 0.3)
melody(cue['closing'] + 0.5, cue['closing-s4'], fl, 0.13, 1.2)
for k, f, m in ((1, 0.44, 74), (1, 0.78, 76), (2, 0.02, 78), (2, 0.4, 81), (2, 0.62, 83), (3, 0.1, 62)): temple_bell(at('closing', k, f), m, 0.24)
te = cue['closing-s4'] + 0.2; conch(te, 3.4, 0.5); temple_bell(te, 62, 0.45); mx.pads([(te, D - te, 62, 'add9')], 0.34, cut=2400, att=1.0, rel=3.0, lo=50, hi=81)
for i in range(5): temple_bell(te + 1.6 + i * 0.7, BRIGHT[i] + 12, 0.2)

mx.narrate()
mx.write(sys.argv[1] if len(sys.argv) > 1 else 'build/audio.wav', fade_out=2.5)
