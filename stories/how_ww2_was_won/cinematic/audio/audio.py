# Score + sound effects for "How the Second World War Was Won". Grave and slow in D minor through the war, turning to D major at the Elbe;
# a single bell for the dead at the end. Run with: python3 -m storyforge cine how_ww2_was_won audio
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from audiolib import *

B = beats(); cue = B['cues']; D = B['duration']
mx = Mix(D)
def at(name, dt=0.0): return cue[name] + dt

# ---------------- music ----------------
bar = 60 / 66 * 4; minor = [(50, 'm'), (46, 'M7'), (43, 'm7'), (45, 'sus4'), (50, 'm'), (41, 'M7'), (43, 'm7'), (45, '7')]
major = [(50, 'add9'), (43, 'M7'), (47, 'm7'), (45, 'sus4'), (50, 'M'), (43, 'add9'), (45, 'sus4'), (45, '7')]
prog = []; t = 0.5; i = 0
while t < cue['dawn'] - bar: p = minor if t < cue['elbe'] else major; prog.append((t, bar, p[i % 8][0] + 12, p[i % 8][1])); t += bar; i += 1
war = [p for p in prog if p[0] < cue['elbe']]; peace = [p for p in prog if p[0] >= cue['elbe']]
mx.pads(war, 0.22, cut=1000, att=1.4, rel=2.2); mx.pads(peace, 0.24, cut=1500, att=1.4, rel=2.2)
mx.bassline(prog, 0.17, dec=2.2)
mx.arp([p for p in war if p[0] >= cue['codes']], bar / 4, 0.07, pluck, 62, 81, (0, 2, 1, 2))
mx.arp(peace, bar / 4, 0.1, kalimba, 66, 88, (0, 1, 2, 1))
for p in war[::2]: mx.music(p[0], timp(mf(38), 0.5, 2.5), 0.35)                    # a slow drum under the war years
for k in range(8): mx.music(at('factory', 0.4 + k * bar / 4), snare(0.35), 0.25, 0.2)
end = [(at('dawn', 0.2), 7.0, 62, 'add9'), (at('dawn', 7.2), D - cue['dawn'] - 7.2, 55, 'M7')]
mx.pads(end, 0.32, cut=1500, att=2.0, rel=3.5, lo=48, hi=74)
for k, m in enumerate([74, 78, 81, 86]): mx.music(at('dawn', 1.5 + k * 1.6), bell(mf(m), 4.0), 0.22, (-1) ** k * 0.3)
mx.music(at('dawn-say2', 0.1), bell(mf(50), 6.0), 0.5); mx.music(at('dawn-say2', 3.8), bell(mf(62), 6.0), 0.3)

def drone(t0, d, g=0.35, pan=0.0, base=70):          # aircraft engines passing
    n = tt(d); sig = lp(rumble(d, 1.0), 400) * (0.7 + 0.3 * np.sin(2 * np.pi * base * n)) * np.sin(np.pi * n / d) ** 1.2
    mx.sfx(t0, sig, g, pan)

# 1. the coast: sea and wind, the radar's pulse, then the squadron
mx.bed(0, cue['codes'], wind, 0.3); mx.bed(0, cue['codes'], meadow, 0.12)
for k in range(9): mx.sfx(at('radar', 1.0 + k * 1.0), whistle(mf(93), 0.07), 0.25, 0.4, 0.4)
drone(at('radar-say2', -0.6), 6.0, 0.4, 0.2)
# 2. the hut: the drums clatter, stop, and a bell
mx.bed(cue['codes'], cue['convoy'], room, 0.22); crack = at('codes-say1', 5.2); tk = at('codes', 0.3)
while tk < crack: mx.sfx(tk, click(0.22), 1, rng.uniform(-0.1, 0.5)); tk += 0.11
mx.sfx(crack, clunk(0.7), 1, 0.2, 0.2); mx.music(crack + 0.3, bell(mf(86), 3.0), 0.35); mx.music(crack + 0.5, bell(mf(90), 3.0), 0.28)
# 3. the Atlantic: gale, heavy water, a ship's horn
mx.bed(cue['convoy'], cue['east'], wind, 0.6); mx.bed(cue['convoy'], cue['east'], lambda d: 0.5 * lp(noise(d), 2500) * 0.3, 0.5)
for k in range(5): mx.sfx(at('convoy', 0.6 + k * 1.6), splash(0.4, 1.2), 1, -0.5 + 0.25 * k, 0.2)
mx.sfx(at('convoy', 2.4), lead(mf(38), 2.0, 0.5) + lead(mf(45), 2.0, 0.5), 0.7, 0.3, 0.5)
# 4. Stalingrad: wind over snow, boots, the flag
mx.bed(cue['east'], cue['factory'], wind, 0.55)
mx.steps(at('east', 0.4), at('east', 6.0), 0.42, 'grass', 0.3, -0.3)
mx.sfx(at('east-say2', 1.7), whoosh(1.2, True, 0.25), 1, 0.3); mx.sfx(at('east-say2', 2.6), rustle(1.5, 0.3), 1, 0.3)
# 5. the factory: riveting and the line
mx.bed(cue['factory'], cue['midway'], room, 0.3); mx.sfx(cue['factory'], lp(rumble(cue['midway'] - cue['factory'], 1.0), 300) * 0.5, 0.35)
tk = at('factory', 0.5)
while tk < cue['midway'] - 0.4: mx.sfx(tk, click(0.4) + clunk(0.2)[:len(click(0.4))], 1, -0.4, 0.15); tk += 1 / 6 if int(tk * 2) % 3 else 0.5
# 6. Midway: sea air, the dives, four distant blows
mx.bed(cue['midway'], cue['dday'], wind, 0.3); drone(at('midway', 0.6), 3.2, 0.4, -0.4, 90)
for k in range(4):
    h = at('midway-say1', 1.4 + k * 1.15); mx.sfx(h - 1.5, sweep_noise(1.5, 2400, 500, 0.25), 1, 0.1 + k * 0.2); mx.sfx(h, thud(0.8, 48, 1.2), 1, 0.1 + k * 0.2, 0.4)
# 7. Normandy: surf, engines, the ramp, boots in the water
mx.bed(cue['dday'], cue['elbe'], wind, 0.4); mx.sfx(cue['dday'], lp(rumble(5.4, 1.0), 250) * 0.6, 0.4, -0.3)
for k in range(3): drone(at('dday', 1.0 + k * 2.2), 4.0, 0.25, -0.5 + k * 0.5)
land = at('dday', 5.2); mx.sfx(land + 0.2, creak(0.5, 0.3), 1, -0.1); mx.sfx(land + 0.8, clunk(0.9), 1, -0.1, 0.2); mx.sfx(land + 0.85, splash(0.6, 1.0), 1, 0.0, 0.2)
for k in range(10): mx.sfx(land + 1.0 + k * 0.4, splash(0.25, 0.4), 1, -0.1 + k * 0.05)
# 8. the Elbe: birdsong, the river, footsteps on grass
mx.bed(cue['elbe'], cue['tokyo'], meadow, 0.4)
for k in range(7): mx.sfx(at('elbe', 0.6 + k * 1.5), chirp(0.3), 1, rng.uniform(-0.8, 0.8))
mx.steps(at('elbe', 0.3), at('elbe', 4.5), 0.45, 'grass', 0.3)
mx.sfx(at('elbe-say2', 2.2), rustle(1.2, 0.3), 1, 0.0); mx.sfx(at('elbe-say2', 2.3), shimmer(1.2, 0.4, 86, 98, 10), 1, 0.2)
# 9. Tokyo Bay: a quiet deck, the pen, the flypast
mx.bed(cue['tokyo'], cue['dawn'], wind, 0.25)
tk = at('tokyo', 2.0)
while tk < at('tokyo-say2', -1.0): mx.sfx(tk, rustle(0.1, 0.15), 1, -0.1); tk += rng.uniform(0.2, 0.5)
drone(at('tokyo-say2', -0.6), 4.6, 0.5, 0.0, 80)
# 10. the dawn
mx.bed(cue['dawn'], D, meadow, 0.35, fi=2.0, fo=2.5); mx.bed(cue['dawn'], D, wind, 0.15, fi=2.0, fo=2.5)
for k in range(5): mx.sfx(at('dawn', 2.0 + k * 2.3), chirp(0.25), 1, rng.uniform(-0.8, 0.8))

mx.narrate()            # the narration lines from beats.json; music and effects duck under them
mx.write(sys.argv[1] if len(sys.argv) > 1 else 'build/audio.wav', fade_out=2.5)
