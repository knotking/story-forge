# Score + sound effects for "The Long Hunt for Primes": a slow, curious theme that brightens in 2002, and one small sound per era.
# Run with: python3 -m storyforge cine the_long_hunt_for_primes_cinematic audio   (it speaks the narration first, then runs this file)
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from audiolib import *

B = beats(); cue = B['cues']; D = B['duration']
mx = Mix(D)
def at(name, dt=0.0): return cue[name] + dt

# ---------------- music: D minor turning to F major, 66 bpm; a kalimba figure that stops for Riemann and comes back brighter ----------------
bar = 60 / 66 * 4; Dm, Bb, F_, C_, Gm, A_ = 50, 46, 53, 48, 55, 57
loop = [(Dm, 'm7'), (Bb, 'M7'), (F_, 'add9'), (C_, 'sus4'), (Dm, 'm7'), (Gm, 'm7'), (Bb, 'add9'), (A_, 'sus4')]
prog = []; t = 0.4; i = 0
while t < cue['proof'] - bar: prog.append((t, bar, loop[i % 8][0] + 12, loop[i % 8][1])); t += bar; i += 1
mx.pads(prog, 0.2, cut=1200, att=1.4, rel=2.2)
quiet = lambda p: cue['riemann'] - 1 <= p[0] < cue['lock']
mx.arp([p for p in prog if not quiet(p)], bar / 4, 0.1, kalimba, 62, 84, (0, 2, 1, 3))
mx.bassline(prog, 0.15, dec=2.2)
bright = []; t = cue['proof'] + 0.2; i = 0
maj = [(F_, 'add9'), (C_, 'M'), (Bb, 'add9'), (F_, 'M7')]
while t < cue['stars'] - 1: bright.append((t, bar, maj[i % 4][0] + 12, maj[i % 4][1])); t += bar; i += 1
mx.pads(bright, 0.24, cut=1700, att=1.0, rel=2.0); mx.arp(bright, bar / 4, 0.11, pluck, 65, 89, (0, 1, 2, 3))
end = [(at('stars', 0.2), 4.5, 65, 'add9'), (at('stars', 4.7), D - cue['stars'] - 4.7, 62, 'M7')]
mx.pads(end, 0.32, cut=1500, att=2.0, rel=3.0, lo=48, hi=74)
for k, m in enumerate([77, 81, 84, 89, 84, 88]): mx.music(at('stars', 1.0 + k * 1.2), bell(mf(m), 4.0), 0.24, (-1) ** k * 0.3)

def scratch(t0, t1, every=0.2, g=0.2, pan=0.0):
    t = t0
    while t < t1: mx.sfx(t, rustle(0.12, g) + click(g * 0.5)[:int(SR * 0.12)], 1, pan); t += every * rng.uniform(0.7, 1.4)

# 1. the shore: sea, wind, a stick in the sand
mx.bed(0, cue['sieve'], wind, 0.35); mx.bed(0, cue['sieve'], meadow, 0.12)
for k in range(int((cue['sieve']) / 3.3)): mx.sfx(0.8 + k * 3.3, splash(0.22, 1.6), 1, -0.5 + 0.3 * (k % 3), 0.3)
scratch(at('sand-say2', 0.4), at('sand-say2', 4.5), 0.3, 0.14, -0.2)
# 2. the sieve: a tap for each number struck out, a soft bell for what is left
mx.bed(cue['sieve'], cue['fermat'], room, 0.2)
scratch(at('sieve-say1', 4.0), cue['fermat'] - 3.2, 0.16, 0.2)
mx.sfx(cue['fermat'] - 2.6, shimmer(1.4, 0.5, 86, 100, 12), 1, 0.0, 0.3)
# 3. Fermat by candle: quill, and the little wonder
mx.bed(cue['fermat'], cue['gauss'], room, 0.18)
scratch(at('fermat-say1', 5.0), at('fermat-say1', 10.5), 0.24, 0.13, 0.2)
mx.music(cue['gauss'] - 2.4, bell(mf(89), 3.0), 0.35, 0.2)
# 4. Gauss: chalk
mx.bed(cue['gauss'], cue['riemann'], room, 0.2)
scratch(at('gauss-say1', 1.0), at('gauss-say1', 3.5)); scratch(at('gauss-say1', 7.5), cue['riemann'] - 1.0, 0.17, 0.24)
# 5. Riemann: dusk, wind, the lamps coming on one by one
mx.bed(cue['riemann'], cue['lock'], wind, 0.4, fi=1.0, fo=1.0); mx.bed(cue['riemann'], cue['lock'], night, 0.3, fi=1.0, fo=1.0)
for k in range(7): mx.music(at('riemann', 1.0 + k * 0.55), kalimba(mf(74 + [0, 3, 7, 10, 12, 15, 19][k]), 1.8), 0.3, -0.4 + k * 0.12)
# 6. 1976: a teleprinter, and the lock closing
mx.bed(cue['lock'], cue['proof'], room, 0.22)
tk = at('lock', 0.6)
while tk < cue['proof'] - 3.0: mx.sfx(tk, click(0.22), 1, -0.3); tk += rng.uniform(0.07, 0.2)
mx.sfx(cue['proof'] - 2.6, clunk(0.8), 1, 0.3, 0.2); mx.sfx(cue['proof'] - 2.55, click(0.6), 1, 0.3)
# 7. 2002: chalk, then the answer
mx.bed(cue['proof'], cue['stars'], room, 0.2)
scratch(at('proof-say1', 0.4), at('proof-say1', 5.5), 0.18, 0.22)
mx.sfx(cue['stars'] - 3.4, shimmer(1.2, 0.6, 88, 102, 14), 1, 0.0, 0.3); mx.music(cue['stars'] - 3.4, bell(mf(93), 3.5), 0.4)
# 8. the night sky
mx.bed(cue['stars'], D, night, 0.5, fi=2.0, fo=2.5); mx.bed(cue['stars'], D, wind, 0.16, fi=2.0, fo=2.5)

mx.narrate()            # the narration lines from beats.json; music and effects duck under them
mx.write(sys.argv[1] if len(sys.argv) > 1 else 'build/audio.wav', fade_out=2.2)
