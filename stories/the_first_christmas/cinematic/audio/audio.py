# Score + sound effects for "The First Christmas", as an old monk would have it: a low drone on D all the way, one slow wordless
# line over it (a hummed tone, sometimes a soft organ; the melody is original, made for this film), a small bell for the star and
# the angels, strings that swell when the sky fills with angels, near silence at the birth, and gentle effects (wind, fire, sheep,
# feet on sand). All of it is soft and sparse under a calm voice; the voice gets only the faintest room.
# Every time comes from beats.json, which timing.retime() first works out from the real length of each spoken line.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from audiolib import *
from timing import retime
B = retime(); cue = B['cues']; D = B['duration']
_N = {round(n['t'], 2): n['d'] for n in narration()}
IDS = [s['id'] for s in B['scenes']]
def ln(scene, k=1): return _N.get(round(cue[f'{scene}-s{k}'], 2), 6.0)           # how long that narration line is
def at(scene, k=None, f=0.0, dt=0.0): return (cue[scene] if k is None else cue[f'{scene}-s{k}'] + ln(scene, k) * f) + dt
def end(scene): i = IDS.index(scene); return cue[IDS[i + 1]] if i + 1 < len(IDS) else D
mx = Mix(D)

# ---------------- instruments of the cell ----------------
def drone(t0, t1, g, notes=(38, 45, 50)):
    d = t1 - t0; t = tt(d); s = np.zeros_like(t)
    for i, m in enumerate(notes):
        for dv in (-0.003, 0.002):
            f = mf(m) * (1 + dv); s += (np.sin(2 * np.pi * f * t + i) + 0.4 * np.sin(4 * np.pi * f * t + 2 * i) + 0.15 * np.sin(6 * np.pi * f * t)) * (0.75 + 0.25 * np.sin(2 * np.pi * (0.07 + 0.02 * i) * t + i))
    e = np.minimum(1, t / 2.5) * np.minimum(1, (d - t) / 2.5)
    mx.music(t0, lp(s, 500) * e / (len(notes) * 2) * 0.5, g)
def hum(f, d):                       # a closed-mouth "mm": one old voice
    t = tt(d); ph = 2 * np.pi * np.cumsum(f * (1 + 0.004 * np.sin(2 * np.pi * 4.6 * t) * np.minimum(1, t / 0.6))) / SR
    src = sum(np.sin(k * ph) / k ** 1.2 for k in range(1, 9))
    s = bp(src, 220, 700) + 0.3 * bp(src, 900, 1300) + 0.3 * np.sin(ph)
    return s * adsr(len(t), min(0.35, d * 0.3), 0.2, 0.85, min(0.7, d * 0.4)) * 0.26
def organ(f, d):                     # a small soft pipe
    t = tt(d); s = np.sin(2 * np.pi * f * t) + 0.5 * np.sin(4 * np.pi * f * t) + 0.22 * np.sin(6 * np.pi * f * t) + 0.1 * np.sin(8 * np.pi * f * t) + 0.02 * bp(noise(d), f, f * 3)
    return lp(s, 2400) * adsr(len(t), 0.22, 0.1, 0.9, min(0.6, d * 0.4)) * 0.15
def lyre(f, d): return pluck(f, max(1.6, d), 0.7)
# D dorian, from the C below the final. The four phrases are this film's own: steps and small leaps around the final and the fifth.
MODE = [48, 50, 52, 53, 55, 57, 59, 60, 62, 64, 65, 67, 69]
PHRASES = [[(1, 2), (2, 1), (3, 1), (5, 2), (4, 1), (3, 1), (4, 3)], [(5, 2), (6, 1), (5, 1), (3, 2), (4, 1), (2, 1), (1, 4)],
           [(3, 1), (4, 1), (5, 2), (7, 1), (6, 1), (5, 2), (4, 1), (5, 3)], [(5, 1), (4, 1), (2, 2), (3, 1), (1, 1), (0, 1), (1, 4)]]
def chant(t0, t1, inst=hum, g=0.2, beat=0.92, start=0, up=0, rest=4.0, pan=0.0):      # slow, with long rests: it stays out of the voice's way
    t = t0; i = start
    while True:
        ph = PHRASES[i % 4]
        if t + sum(b for _, b in ph) * beat * 0.6 > t1: break
        for deg, b in ph:
            if t > t1 - 0.4: break
            mx.music(t, inst(mf(MODE[deg] + 12 * up), b * beat * 1.3 * 1.08), g * 0.6, pan); t += b * beat * 1.3
        t += rest * beat * 1.3; i += 1
def star_bell(t, m=86, g=0.22): mx.music(t, bell(mf(m), 4.0), g * 0.7, 0.2)
def bleat(g=1.0, f=330, d=0.7):
    t = tt(d); ph = 2 * np.pi * np.cumsum(f * (1 + 0.05 * np.sin(np.pi * t / d))) / SR
    src = sum(np.sin(k * ph) / k for k in range(1, 14)) * (0.6 + 0.4 * np.sin(2 * np.pi * 11 * t))
    s = bp(src, 500, 1100) + 0.6 * bp(src, 1500, 2600)
    return s / (np.abs(s).max() + 1e-9) * adsr(len(t), 0.04, 0.1, 0.8, 0.25) * g * 0.28
def fire_bed(d):
    n = int(SR * d); hits = np.zeros(n); k = rng.integers(0, n, int(d * 7)); hits[k] = rng.uniform(0.2, 1.0, len(k)) ** 2
    burst = bp(noise(0.03), 1200, 7000) * np.exp(-tt(0.03) * 160)
    return 0.5 * fftconvolve(hits, burst)[:n] + 0.16 * lp(noise(d), 500) * (0.7 + 0.3 * np.abs(lp(noise(d), 3)) * 6).clip(0, 1.4)
def murmur(d):
    e = np.abs(lp(noise(d), 1.5)); e = e / (e.max() + 1e-9)
    return 0.5 * bp(noise(d), 220, 900) * (0.4 + 0.6 * e)
def snow_hush(d): return 0.3 * bp(brown(d) + 0.1 * noise(d), 150, 700)

# ---------------- the drone: always there, almost gone at the birth ----------------
drone(0.2, cue['stable'] + 1.5, 0.3); drone(cue['stable'] - 0.5, cue['shepherds'] + 1.5, 0.09); drone(cue['shepherds'] - 0.5, D - 0.5, 0.3)

# ---------------- scene by scene ----------------
# the monk in his cell
mx.bed(0, cue['nazareth'] + 1, room, 0.16); star_bell(0.9, 86, 0.14); chant(1.4, cue['nazareth'] - 0.5, hum, 0.22, 0.9, 0)
# Nazareth
mx.bed(cue['nazareth'], cue['gabriel'] + 0.8, meadow, 0.3)
for k in range(5): mx.sfx(cue['nazareth'] + 0.8 + k * 1.9, chirp(0.3), 1, rng.uniform(-0.8, 0.8))
mx.steps(cue['nazareth'] + 0.3, cue['nazareth'] + 4.5, 0.6, 'grass', 0.2, 0.3); mx.sfx(cue['nazareth'] + 5.4, clunk(0.25), 1, 0.1)
chant(cue['nazareth'] + 0.8, cue['gabriel'] - 0.5, lyre, 0.16, 0.6, 1, 1, 1.5, 0.2)
# Gabriel
mx.bed(cue['gabriel'], cue['joseph'], room, 0.12)
tg = at('gabriel', 1, 0.2); mx.sfx(tg - 0.6, whoosh(1.6, True, 0.22), 1, 0.3, 0.4); star_bell(tg, 81, 0.24); star_bell(tg + 0.5, 88, 0.16); mx.sfx(tg, shimmer(4.0, 0.3, 84, 98, 9), 1, 0.3, 0.4)
mx.pads([(tg, cue['joseph'] - tg - 1.0, 62, 'add9')], 0.22, cut=2200, att=1.6, rel=2.5, lo=50, hi=78)
chant(at('gabriel', 1, 1.0, 0.2), cue['joseph'] - 0.8, organ, 0.16, 0.9, 2, 1); star_bell(at('gabriel', 2, 0.9), 86, 0.14)
# Joseph's workshop
mx.bed(cue['joseph'], cue['herald'], room, 0.14); ts = cue['joseph'] + 0.3
while ts < at('joseph', 1, 0.5): mx.sfx(ts, rustle(0.55, 0.3) * np.linspace(0.4, 1, int(SR * 0.55)), 1, -0.2); ts += 0.98
mx.steps(at('joseph', 1, 0.0, -0.5), at('joseph', 1, 0.55), 0.62, 'wood', 0.14, 0.5); chant(cue['joseph'] + 0.6, cue['herald'] - 0.5, lyre, 0.15, 0.6, 3, 1, 1.5, -0.2)
# the herald
mx.bed(cue['herald'], cue['road'], meadow, 0.22); mx.bed(cue['herald'], cue['road'], murmur, 0.1)
for i, (m, d) in enumerate(((57, 0.45), (62, 0.9))): mx.sfx(cue['herald'] + 0.15 + i * 0.5, lead(mf(m), d, 0) + 0.4 * lead(mf(m + 12), d, 0), 0.5, 0.3, 0.4)
chant(at('herald', 1, 0.1), cue['road'] - 0.6, hum, 0.14, 0.95, 1)
# the road
mx.bed(cue['road'], cue['inn'] + 1, wind, 0.3); mx.steps(cue['road'] + 0.2, cue['inn'] - 0.2, 0.42, 'stone', 0.13, -0.1); mx.steps(cue['road'] + 0.4, cue['inn'] - 0.2, 0.6, 'grass', 0.16, 0.1)
star_bell(cue['road'] + 0.8, 86, 0.12); chant(cue['road'] + 0.5, cue['inn'] - 0.5, hum, 0.2, 0.95, 0)
# the inn
mx.bed(cue['inn'], cue['stable'] + 1.5, night, 0.22); mx.bed(cue['inn'], cue['stable'], murmur, 0.12)
mx.steps(cue['inn'] + 0.2, at('inn', 1, 0.0, 0.7), 0.5, 'stone', 0.16, -0.2)
for i in range(3): mx.sfx(at('inn', 1, 0.0, 0.9) + i * 0.24, step('wood', 0.5), 1, 0.3)
mx.sfx(at('inn', 1, 0.2), creak(0.7, 0.2), 1, 0.3); chant(at('inn', 1, 0.3), cue['stable'] - 0.5, organ, 0.13, 1.0, 3, 0)
# the birth: almost nothing
mx.bed(cue['stable'], cue['shepherds'] + 1, night, 0.14); star_bell(cue['stable'] + 0.9, 86, 0.14)
tb = at('stable', 1, 0.0, 1.8); mx.music(tb, bell(mf(81), 5.0), 0.2); mx.music(tb + 1.2, bell(mf(88), 5.0), 0.12); mx.sfx(tb, shimmer(3.0, 0.16, 88, 100, 5), 1, 0.0, 0.5)
mx.music(at('stable', 1, 0.62), hum(mf(57), 3.6), 0.14); mx.music(at('stable', 1, 1.0, 0.3), hum(mf(62), 3.4), 0.16); mx.music(at('stable', 1, 1.0, 0.3), hum(mf(50), 3.4), 0.12)
# shepherds
mx.bed(cue['shepherds'], cue['host'] + 1.5, night, 0.22); mx.bed(cue['shepherds'], cue['host'] + 1.0, fire_bed, 0.3, 1.5, 2.0); mx.bed(cue['shepherds'], cue['angel'], wind, 0.14)
for dt, f, p in ((1.0, 330, -0.5), (4.2, 290, 0.6), (6.8, 360, -0.2)): mx.sfx(cue['shepherds'] + dt, bleat(0.5, f), 1, p, 0.2)
chant(cue['shepherds'] + 1.0, cue['angel'] - 0.3, hum, 0.16, 1.0, 1)
# one angel
ta = at('angel', 1, 0.0, -0.9); mx.sfx(ta - 0.3, whoosh(1.8, True, 0.26), 1, 0.0, 0.4); star_bell(ta + 0.3, 81, 0.26); star_bell(ta + 0.9, 88, 0.2); star_bell(ta + 1.6, 93, 0.12)
mx.sfx(ta + 0.2, shimmer(5.0, 0.32, 84, 100, 9), 1, 0.0, 0.4); mx.sfx(ta + 0.7, bleat(0.4, 380, 0.5), 1, 0.5, 0.2)
mx.pads([(ta + 0.3, cue['host'] - ta, 62, 'add9')], 0.24, cut=2400, att=1.4, rel=3.0, lo=50, hi=78); chant(at('angel', 1, 1.0, 0.2), cue['host'] - 0.5, organ, 0.15, 0.95, 2, 1)
star_bell(at('angel', 2, 0.48), 86, 0.16)
# the sky fills with angels: strings swell, bells, many voices
th = cue['host']; he = cue['visit']
mx.pads([(th + 0.4, 5.5, 62, 'add9'), (th + 5.9, 4.5, 67, 'M7'), (th + 10.4, he - th - 10.4 + 0.5, 62, 'add9')], 0.5, cut=3000, att=2.4, rel=3.5, lo=50, hi=86)
mx.pads([(th + 0.4, he - th, 50, 'sus2')], 0.3, cut=900, att=2.0, rel=3.0, lo=38, hi=62); mx.sfx(th + 0.6, shimmer(he - th - 3.5, 0.3, 84, 102, 8), 1, 0.0, 0.5)
for v, (up, pan, g) in enumerate(((1, -0.4, 0.15), (2, 0.4, 0.08))): chant(th + 1.2 + v * 0.06, he - 1.2, hum if v != 1 else organ, g, 0.8, 2 + v % 2 * 2, up, 1.0, pan)
for i, m in enumerate((74, 81, 86)): mx.music(at('host', 1, 0.42, i * 2.2), bell(mf(m), 5.0), 0.12, 0.4 * (-1) ** i)
# the shepherds find the child
mx.bed(cue['visit'], cue['magi'] + 1, night, 0.14); mx.steps(cue['visit'] + 0.3, at('visit', 1, 0.34), 0.34, 'grass', 0.2, -0.4); mx.sfx(at('visit', 1, 0.42), rustle(0.7, 0.3), 1, -0.3)
star_bell(at('visit', 1, 0.5), 81, 0.14); mx.sfx(at('visit', 1, 0.86), bleat(0.3, 420, 0.45), 1, -0.1, 0.2); chant(cue['visit'] + 1.0, cue['magi'] - 0.5, hum, 0.18, 0.95, 0)
# the wise men on the dunes
mx.bed(cue['magi'], cue['star'] + 1, wind, 0.36); star_bell(cue['magi'] + 0.5, 86, 0.3); star_bell(cue['magi'] + 1.3, 93, 0.16)
mx.steps(cue['magi'] + 1.0, cue['star'], 0.55, 'grass', 0.14, -0.2)
chant(cue['magi'] + 1.8, cue['star'] - 0.5, lyre, 0.2, 0.5, 2, 0, 1.5, -0.2)
# the star goes ahead and stops
mx.bed(cue['star'], cue['gifts'] + 1, night, 0.16); mx.steps(cue['star'] + 0.2, at('star', 1, 1.0, -0.6), 0.55, 'grass', 0.14, -0.4)
tz = at('star', 1, 0.62); star_bell(tz, 74, 0.3); star_bell(tz + 0.12, 86, 0.2); mx.sfx(tz, shimmer(3.5, 0.3, 86, 100, 8), 1, 0.0, 0.5); mx.pads([(tz, cue['gifts'] - tz, 62, 'add9')], 0.2, cut=2200, att=1.2, rel=2.5, lo=50, hi=78)
# the gifts
mx.bed(cue['gifts'], cue['gathering'] + 1, night, 0.12); mx.sfx(at('gifts', 1, 0.08), rustle(0.9, 0.3), 1, -0.3); mx.sfx(at('gifts', 1, 0.16), rustle(0.8, 0.25), 1, -0.5)
for f, m in ((0.62, 81), (0.74, 78), (0.9, 74)): star_bell(at('gifts', 1, f), m, 0.2)
chant(cue['gifts'] + 0.6, at('gifts', 1, 0.55), hum, 0.17, 0.95, 3); mx.music(at('gifts', 1, 1.0, 0.4), hum(mf(50), 3.0), 0.16); mx.music(at('gifts', 1, 1.0, 0.4), hum(mf(57), 3.0), 0.12)
# everyone gathered; Mary
tgt = cue['gathering']; mx.bed(tgt, cue['window'] + 1, night, 0.14)
mx.pads([(tgt + 0.2, cue['gathering-s1'] - tgt, 62, 'add9'), (cue['gathering-s1'] + 0.2, cue['window'] - cue['gathering-s1'] + 1.0, 55, 'M7')], 0.3, cut=2400, att=1.8, rel=3.0, lo=50, hi=81)
chant(tgt + 0.8, cue['window'] - 0.4, hum, 0.18, 0.95, 0, 0); star_bell(at('gathering', 1, 1.0, 1.0), 86, 0.2)
# tonight, in the snow
mx.bed(cue['window'], cue['closing'] + 1, snow_hush, 0.3); star_bell(cue['window'] + 0.6, 86, 0.22)
chant(cue['window'] + 1.6, cue['closing'] - 0.6, organ, 0.17, 0.85, 1, 1)
mx.sfx(at('window', 1, 0.34), click(0.25), 1, -0.2); mx.music(at('window', 1, 0.36), bell(mf(88), 3.0), 0.12)
mx.music(at('window', 1, 0.7), bell(mf(81), 4.0), 0.1, 0.3)
# the monk closes his book
mx.bed(cue['closing'], cue['endcard'] + 1, room, 0.16); chant(cue['closing'] + 0.5, cue['endcard'] - 0.3, hum, 0.2, 0.9, 3)
tk = at('closing', 1, 1.0, 0.25); mx.sfx(tk - 0.9, rustle(0.8, 0.25), 1, 0.1); mx.sfx(tk, thud(0.35, 90, 0.4), 1, 0.1, 0.3)
# peace on earth
te = cue['endcard']; mx.bed(te, D, night, 0.12, 2.0, 3.0); star_bell(te + 0.5, 86, 0.2)
mx.pads([(te + 0.3, D - te - 0.3, 62, 'add9')], 0.3, cut=2400, att=1.5, rel=3.5, lo=50, hi=81); mx.music(at('endcard', 1, 0.0, -0.1), bell(mf(62), 6.0), 0.3); mx.music(at('endcard', 1, 0.0, -0.1), bell(mf(74), 6.0), 0.2)
mx.music(at('endcard', 1, 1.0, 0.8), bell(mf(86), 6.0), 0.12, 0.3)
mx.music(at('endcard', 1, 1.0, 0.4), hum(mf(50), D - at('endcard', 1, 1.0, 0.4) - 0.5), 0.16); mx.music(at('endcard', 1, 1.0, 0.4), hum(mf(57), D - at('endcard', 1, 1.0, 0.4) - 0.5), 0.12)

# ---------------- the voice: an old monk in a stone room ----------------
# What mx.narrate() does, plus the faintest room on each line (half a second, 26 dB under the voice, without its lowest and highest
# parts): the voice was asked to be gentle and plain, so this is barely there; set wet=0 to drop it. The Mix still sets the levels.
def narrate_in_stone_room(g=0.9, wet=0.05, tail=0.5):
    r = np.random.default_rng(11); n = int(tail * SR); t = np.arange(n) / SR
    ir = lp(hp(r.standard_normal(n) * np.exp(-t * 6.9 / tail), 300), 3600); ir[:int(0.02 * SR)] = 0; ir /= np.sqrt((ir ** 2).sum())
    for line in narration():
        if not (line.get('file') and os.path.exists(line['file'])): continue
        s = load_wav(line['file']); s = np.concatenate([s / (np.abs(s).max() + 1e-9) * 0.5, np.zeros(n)])
        mx.voice(line['t'], s + wet * fftconvolve(s, ir)[:len(s)], g)
narrate_in_stone_room()
# soft and sparse under a calm voice: the bed sits well below the narrator (0.26 of his level; the kit's usual is 0.45) and drops further while he speaks
mx.write(sys.argv[1] if len(sys.argv) > 1 else 'build/audio.wav', fade_out=3.0, bed=0.26, duck=0.7)
