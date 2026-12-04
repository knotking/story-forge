# Score + sound effects for "The Story of Flight". A light, rising tune in C that gains instruments as the machines get bigger,
# and one sound for each machine: wind in a kite, a burner, wood and wire, piston engines, jets, rotors.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from audiolib import *

B = beats(); cue = B['cues']; D = B['duration']
mx = Mix(D)
def at(name, dt=0.0): return cue[name] + dt

bar = 60 / 76 * 4; loop = [(48, 'add9'), (45, 'm7'), (41, 'M7'), (43, 'sus4'), (48, 'M'), (40, 'm7'), (41, 'add9'), (43, '7')]
prog = []; t = 0.4; i = 0
while t < cue['end'] - bar: prog.append((t, bar, loop[i % 8][0] + 12, loop[i % 8][1])); t += bar; i += 1
mx.pads(prog, 0.2, cut=1300, att=1.2, rel=2.0)
mx.arp([p for p in prog if p[0] < cue['wright']], bar / 4, 0.1, kalimba, 64, 86, (0, 1, 2, 1))
mx.arp([p for p in prog if cue['wright'] <= p[0] < cue['jet']], bar / 4, 0.11, pluck, 62, 84, (0, 2, 1, 2))
mx.arp([p for p in prog if p[0] >= cue['jet']], bar / 8, 0.08, pluck, 64, 88, (0, 1, 2, 3, 2, 1))
mx.bassline([p for p in prog if p[0] >= cue['balloon']], 0.16, dec=2.2)
tk = cue['wright']; k = 0
while tk < cue['mars']:
    mx.music(tk, kick(0.5) if k % 4 == 0 else hat(0.25), 0.3 if k % 4 == 0 else 0.18, 0.2); tk += bar / 4; k += 1
end = [(at('end', 0.2), 6.0, 60, 'add9'), (at('end', 6.2), D - cue['end'] - 6.2, 53, 'M7')]
mx.pads(end, 0.32, cut=1500, att=2.0, rel=3.0, lo=48, hi=74)
for k, m in enumerate([72, 76, 79, 84, 88, 91, 96, 100]): mx.music(at('end', 0.6 + k * 0.95), bell(mf(m), 3.0), 0.2, -0.7 + k * 0.2)

def engine(t0, d, g=0.4, pan=0.0, rate=22, tone=300):       # a piston engine: a rumble chopped at the firing rate
    n = tt(d); mx.sfx(t0, lp(rumble(d, 1.0), tone) * (0.55 + 0.45 * np.sign(np.sin(2 * np.pi * rate * n))) * np.sin(np.pi * n / d) ** 0.7, g, pan)
def jet(t0, d, g=0.4, pan=0.0, rise=0.0):
    n = tt(d); sig = bp(noise(d), 600, 5000) * 0.5 + lp(noise(d), 300) * 0.5; mx.sfx(t0, sig * np.sin(np.pi * n / d) ** (0.6 if not rise else 1.0) * (1 + rise * n / d), g, pan)
def rotors(t0, d, g=0.3, pan=0.0, f=160):
    n = tt(d); mx.sfx(t0, (np.sin(2 * np.pi * f * n) * 0.5 + bp(noise(d), 800, 3000) * 0.3) * (0.7 + 0.3 * np.sin(2 * np.pi * 31 * n)) * np.minimum(1, n * 1.5) * np.minimum(1, (d - n) * 1.5), g, pan)

# 1. the meadow: birds, a breeze, the kite
mx.bed(0, cue['leonardo'], meadow, 0.4); mx.bed(0, cue['leonardo'], wind, 0.2)
for k in range(5): mx.sfx(at('dream', 0.6 + k * 1.9), chirp(0.3), 1, rng.uniform(-0.8, 0.8))
mx.sfx(at('dream-say2', -1.0), whoosh(1.4, True, 0.2), 1, 0.3)
# 2. the study: a pen on parchment
mx.bed(cue['leonardo'], cue['balloon'], room, 0.22); tk = at('leonardo', 0.9)
while tk < cue['balloon'] - 2.2: mx.sfx(tk, rustle(0.14, 0.2), 1, 0.2); tk += rng.uniform(0.18, 0.45)
# 3. Paris: the crowd, the burner
mx.bed(cue['balloon'], cue['glider'], lambda d: 0.35 * bp(noise(d), 300, 1800) * (0.6 + 0.4 * np.sin(2 * np.pi * 0.7 * tt(d))), 0.35)
for k in range(4): mx.sfx(at('balloon', 2.0 + k * 2.6), sweep_noise(1.2, 400, 1400, 0.3), 1, 0.1, 0.2)
for k in range(8): mx.sfx(at('balloon', 3.0 + k * 1.1), clap(0.25), 1, rng.uniform(-0.8, 0.8), 0.3)
# 4. the hill: wind, running feet, then only the air
mx.bed(cue['glider'], cue['wright'], wind, 0.5); mx.bed(cue['glider'], cue['wright'], meadow, 0.2)
mx.steps(at('glider-say2', 1.6), at('glider-say2', 2.8), 0.22, 'grass', 0.4, -0.5); mx.sfx(at('glider-say2', 2.6), whoosh(2.5, True, 0.25), 1, 0.0)
# 5. Kitty Hawk: surf, the little engine, twelve seconds
mx.bed(cue['wright'], cue['ocean'], wind, 0.55)
engine(at('wright', 2.0), cue['ocean'] - cue['wright'] - 2.4, 0.5, 0.0, 14, 420)
go = at('wright-say2', 2.6)
for k in range(12):
    if go + k < cue['ocean'] - 0.5: mx.music(go + k, marimba(mf(72 + (k % 2) * 7), 0.4), 0.3, 0.5)
# 6. the oceans: a thin engine by day, a steadier one by night
mx.bed(cue['ocean'], cue['airliner'], wind, 0.35)
engine(at('ocean', 0.4), cue['ocean-say2'] - cue['ocean'] - 0.6, 0.35, -0.2, 17, 500); engine(at('ocean-say2', 0.2), cue['airliner'] - cue['ocean-say2'] - 0.4, 0.45, 0.1, 24, 320)
for k in range(4): mx.sfx(at('ocean', 1.0 + k * 3.4), splash(0.25, 1.2), 1, -0.4 + k * 0.25, 0.2)
# 7. the airfield: footsteps, then two big radials catching
mx.bed(cue['airliner'], cue['jet'], meadow, 0.25)
mx.steps(at('airliner', 0.4), at('airliner', 7.0), 0.4, 'grass', 0.25, -0.3)
for k in range(3): mx.sfx(at('airliner-say1', 2.6 + k * 0.25), pop(0.5), 1, 0.3)
engine(at('airliner-say1', 3.2), cue['jet'] - at('airliner-say1', 3.2), 0.5, 0.3, 28, 260)
# 8. the jet, then Mach 1
jet(at('jet', 0.4), cue['jet-say2'] - cue['jet'], 0.45, 0.0)
b0 = at('jet-say2', -0.2); boom = b0 + (cue['jumbo'] - b0) * 0.52
jet(b0, cue['jumbo'] - b0, 0.4, 0.0, 1.0); mx.sfx(boom, thud(1.0, 42, 1.4), 1, 0.0, 0.5); mx.sfx(boom + 0.12, thud(0.8, 50, 1.2), 1, 0.0, 0.5)
# 9. the jumbo: four engines on the runway
jet(at('jumbo', 0.2), cue['drone'] - cue['jumbo'] - 0.3, 0.6, 0.0, 0.8); mx.sfx(at('jumbo', 0.2), lp(rumble(cue['drone'] - cue['jumbo'] - 0.5, 1.0), 200) * 0.6, 0.4)
# 10. the village: the drone's buzz, birds, a soft landing
mx.bed(cue['drone'], cue['mars'], meadow, 0.35); rotors(at('drone', 0.6), cue['mars'] - cue['drone'] - 3.0, 0.3, -0.2, 190)
mx.sfx(cue['mars'] - 2.5, clunk(0.4), 1, 0.2, 0.2); mx.music(cue['mars'] - 2.3, bell(mf(84), 2.0), 0.25, 0.2)
# 11. Mars: thin wind, the blades
mx.bed(cue['mars'], cue['end'], lambda d: 0.3 * bp(brown(d), 150, 600), 0.6); rotors(at('mars', 1.2), cue['end'] - cue['mars'] - 1.8, 0.28, 0.0, 84)
# 12. the meadow at sunset
mx.bed(cue['end'], D, meadow, 0.35, fi=2.0, fo=2.5); mx.bed(cue['end'], D, wind, 0.18, fi=2.0, fo=2.5)

mx.narrate()
mx.write(sys.argv[1] if len(sys.argv) > 1 else 'build/audio.wav', fade_out=2.5)
