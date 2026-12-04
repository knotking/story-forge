# Score + sound effects for "Einstein's Inventions". A small waltz that keeps out of the narrator's way, and one sound per gadget.
# Run with: python3 -m storyforge cine einstein_inventions audio   (it speaks the narration first, then runs this file)
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from audiolib import *

B = beats(); cue = B['cues']; D = B['duration']
mx = Mix(D)
def at(name, dt=0.0): return cue[name] + dt

# ---------------- music: G major waltz, 84 bpm. Pads all the way, a plucked figure that thins out under the ideas ----------------
bar = 60 / 84 * 3; G_, Em, C_, D_, Am = 55, 52, 48, 50, 57
loop = [(G_, 'add9'), (Em, 'm7'), (C_, 'M7'), (D_, 'sus4'), (G_, 'M'), (Am, 'm7'), (C_, 'add9'), (D_, '7')]
prog = []; t = 0.4; i = 0
while t < cue['stars'] - bar: prog.append((t, bar, loop[i % 8][0] + 12, loop[i % 8][1])); t += bar; i += 1
mx.pads(prog, 0.2, cut=1300, att=1.2, rel=2.0)
mx.arp([p for p in prog if p[0] < cue['ideas']], bar / 3, 0.11, pluck, 62, 84, (0, 2, 1))
mx.arp([p for p in prog if p[0] >= cue['ideas']], bar / 3, 0.09, kalimba, 67, 88, (0, 1, 2))
mx.bassline(prog, 0.16, dec=2.0)
# the night sky: the waltz stops; long chords and a few bells
end = [(at('stars', 0.2), 4.2, 67, 'add9'), (at('stars', 4.4), D - cue['stars'] - 4.4, 60, 'M7')]
mx.pads(end, 0.34, cut=1500, att=2.0, rel=3.0, lo=48, hi=74)
for k, m in enumerate([79, 83, 86, 91, 86, 90]): mx.music(at('stars', 1.2 + k * 1.15), bell(mf(m), 4.0), 0.26, (-1) ** k * 0.3)

# ---------------- 1. patent office: the stamp, then the idea ----------------
mx.bed(0, cue['machine'], room, 0.25)
for k in range(6): mx.sfx(at('office', 1.0 + 1.3 * k), clunk(0.55), 1, -0.2, 0.2)          # the same times as STAMPS in the picture
mx.music(at('office-say2', 0.25), bell(mf(91), 3.0), 0.4); mx.music(at('office-say2', 0.4), bell(mf(95), 3.0), 0.3)
# ---------------- 2. the little machine: the crank speeds up, then a spark ----------------
tk = at('machine', 1.2)
while tk < at('machine', 6.5): u = (tk - at('machine', 1.2)) / 5.3; mx.sfx(tk, click(0.25 + 0.2 * u), 1, 0.1); tk += 0.34 - 0.2 * u
mx.sfx(at('machine', 6.6), pop(0.9), 1, -0.3, 0.3); mx.sfx(at('machine', 6.62), shimmer(0.6, 0.5, 88, 100, 12), 1, -0.3)
# ---------------- 3. the wing: an engine that keeps missing ----------------
Dw = cue['compass'] - cue['wing']; eng = rumble(Dw, 1.0); tw = tt(Dw)
eng = eng * (0.55 + 0.45 * np.sign(np.sin(2 * np.pi * 17 * tw))) * (0.6 + 0.4 * np.sin(2 * np.pi * 5.2 / Dw * tw)) * np.sin(np.pi * tw / Dw) ** 0.6
mx.sfx(cue['wing'], eng, 0.5, 0.0); mx.bed(cue['wing'], cue['compass'], wind, 0.3)
for k in range(4): mx.sfx(at('wing', 1.6 + k * 1.75), pop(0.35), 1, -0.5 + k * 0.3)
# ---------------- 4. the compass: sea, a horn, the swell ----------------
mx.bed(cue['compass'], cue['fridge'], wind, 0.45); mx.bed(cue['compass'], cue['fridge'], meadow, 0.25)
mx.sfx(at('compass', 1.2), lead(mf(41), 1.8, 0.5) + lead(mf(48), 1.8, 0.5), 0.9, 0.3, 0.5)
for k in range(4): mx.sfx(at('compass', 0.8 + k * 2.1), splash(0.35), 1, -0.4 + 0.25 * k, 0.2)
# ---------------- 5. the refrigerator: the door, the cold ----------------
mx.bed(cue['fridge'], cue['hearing'], room, 0.22)
mx.sfx(at('fridge', 2.3), creak(0.4, 0.25), 1, -0.1); mx.sfx(at('fridge', 2.6), clunk(0.6), 1, -0.1, 0.2)
mx.sfx(at('fridge', 2.9), whoosh(1.6, False, 0.22), 1, -0.2); mx.sfx(at('fridge', 3.2), shimmer(1.2, 0.5, 90, 102, 10), 1, -0.2)
# ---------------- 6. the hearing aid: his violin, and the moment she hears it ----------------
tune = [(0.0, 74, 0.8), (0.8, 79, 0.8), (1.6, 78, 0.5), (2.1, 76, 0.5), (2.6, 74, 1.0), (3.6, 83, 0.9), (4.5, 81, 0.5), (5.0, 79, 0.5), (5.5, 81, 1.4)]
for (dt, m, d) in tune: mx.music(at('hearing', 0.4 + dt), lead(mf(m), d, 5.5), 0.5, -0.35)
mx.sfx(at('hearing', 3.0), shimmer(1.0, 0.45, 86, 98, 10), 1, 0.35)
# ---------------- 7. the camera: garden, the iris stepping down, the shutter ----------------
mx.bed(cue['camera'], cue['blouse'], meadow, 0.3)
for k in range(5): mx.sfx(at('camera', 0.5 + k * 1.3), chirp(0.35), 1, rng.uniform(-0.8, 0.8))
for dt in (2.2, 3.1, 4.0): mx.sfx(at('camera', dt), click(0.5), 1, -0.4)
mx.sfx(at('camera', 5.4), clunk(0.7), 1, -0.3, 0.2); mx.sfx(at('camera', 5.42), pop(0.5), 1, -0.3)
# ---------------- 8. the blouse: ta-da, then the shrug ----------------
mx.bed(cue['blouse'], cue['ideas'], room, 0.2)
for k, m in enumerate([67, 71, 74, 79]): mx.music(at('blouse-say1', 0.1 + k * 0.05), pluck(mf(m), 1.6), 0.4, 0.2)
mx.sfx(at('blouse-say2', 0.25), boing(150, 0.45), 1, 0.2); mx.music(at('blouse-say2', 0.3), marimba(mf(62), 1.0), 0.4)
# ---------------- 9. the ideas: chalk on slate, a light coming on, a laser, a satellite ----------------
mx.bed(cue['ideas'], cue['stars'], room, 0.2)
def chalk_run(t0, t1, every=0.19, g=0.22, pan=0.0):
    t = t0
    while t < t1: mx.sfx(t, rustle(0.12, g) + click(g * 0.5)[:int(SR * 0.12)], 1, pan); t += every * rng.uniform(0.7, 1.4)
chalk_run(at('ideas-say1', 0.2), at('ideas-say1', 2.9), pan=-0.2)
chalk_run(at('ideas-say2', 0.1), at('ideas-say2', 2.5)); mx.music(at('ideas-say2', 3.3), bell(mf(88), 3.0), 0.35, 0.3)
chalk_run(at('ideas-say3', 0.1), at('ideas-say3', 1.2)); mx.sfx(at('ideas-say3', 2.3), powerup(0.7, 0.4), 1, 0.3)
mx.sfx(at('ideas-say3', 2.9), lead(mf(93), 1.6, 0) * 0.5, 0.6, 0.4)
chalk_run(at('ideas-say4', 0.1), at('ideas-say4', 2.0))
for k in range(5): mx.sfx(at('ideas-say4', 2.4 + k * 0.7), whistle(mf(96), 0.09), 0.6, 0.5, 0.3)
# ---------------- 10. the night sky ----------------
mx.bed(cue['stars'], D, night, 0.5, fi=2.0, fo=2.5); mx.bed(cue['stars'], D, wind, 0.18, fi=2.0, fo=2.5)
mx.sfx(at('stars', 3.2), shimmer(0.9, 0.6, 90, 103, 14), 1, 0.4, 0.4)

mx.narrate()            # the narration lines from beats.json; music and effects duck under them
mx.write(sys.argv[1] if len(sys.argv) > 1 else 'build/audio.wav', fade_out=2.2)
