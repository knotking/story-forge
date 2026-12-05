# Score + sound effects for "The Lock on the Internet": a patient, slightly uneasy theme that tightens for the rumor and opens out at dawn.
# Run with: python3 -m storyforge cine the_lock_on_the_internet audio   (it speaks the narration first, then runs this file)
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from audiolib import *

B = beats(); cue = B['cues']; D = B['duration']
mx = Mix(D)
def at(name, dt=0.0): return cue[name] + dt
nxt = dict(zip(['letter', 'pubkey', 'web', 'shor', 'harvest', 'nist', 'rumor', 'papers', 'nsa'], ['pubkey', 'web', 'shor', 'harvest', 'nist', 'rumor', 'papers', 'nsa', 'now']))
def end(name): return cue[nxt[name]] if name in nxt else D

# ---------------- music: A minor, 63 bpm. Pads all the way; kalimba in the calm parts, a ticking pluck from Shor on, low pulse for the rumor ----------------
bar = 60 / 63 * 4; Am, F_, C_, G_, Dm, Em = 57, 53, 48, 55, 50, 52
loop = [(Am, 'm7'), (F_, 'M7'), (C_, 'add9'), (G_, 'sus4'), (Am, 'm7'), (Dm, 'm7'), (F_, 'add9'), (Em, 'm7')]
prog = []; t = 0.4; i = 0
while t < cue['now'] - bar: prog.append((t, bar, loop[i % 8][0], loop[i % 8][1])); t += bar; i += 1
mx.pads(prog, 0.2, cut=1200, att=1.4, rel=2.2)
mx.arp([p for p in prog if p[0] < cue['shor']], bar / 4, 0.1, kalimba, 62, 84, (0, 2, 1, 3))
mx.arp([p for p in prog if cue['shor'] <= p[0] < cue['rumor'] or p[0] >= cue['papers']], bar / 8, 0.07, pluck, 64, 86, (0, 1, 2, 1))
mx.bassline(prog, 0.15, dec=2.2)
t = cue['rumor'] + 0.3
while t < cue['papers'] - 0.4: mx.music(t, bass(mf(33), 0.3), 0.35); mx.sfx(t + 60 / 126, hat(0.25), 1, 0.2); t += 60 / 63
dawn = [(at('now', 0.2), bar, 60, 'add9'), (at('now', 0.2 + bar), bar, 55, 'sus4'), (at('now', 0.2 + 2 * bar), max(2.0, D - cue['now'] - 0.2 - 2 * bar), 60, 'M7')]
mx.pads(dawn, 0.3, cut=1700, att=1.5, rel=3.0, lo=48, hi=74); mx.arp(dawn[:2], bar / 4, 0.1, kalimba, 64, 88, (0, 1, 2, 3))

def scratch(t0, t1, every=0.2, g=0.2, pan=0.0):
    t = t0
    while t < t1: mx.sfx(t, rustle(0.12, g) + click(g * 0.5)[:int(SR * 0.12)], 1, pan); t += every * rng.uniform(0.7, 1.4)
def snap(t, pan=0.2): mx.sfx(t, clunk(0.8), 1, pan, 0.2); mx.sfx(t + 0.05, click(0.6), 1, pan)

mx.bed(cue['letter'], end('letter'), wind, 0.3); mx.bed(cue['letter'], end('letter'), meadow, 0.3)
mx.steps(at('letter', 0.6), end('letter') - 0.5, 0.55, 'grass', 0.3)
mx.bed(cue['pubkey'], end('pubkey'), room, 0.2); scratch(at('pubkey-say', 3.5), at('pubkey-say', 6.0)); snap(cue['pubkey-snap']); scratch(cue['pubkey-snap'] + 4.0, end('pubkey') - 2.0, 0.22)
mx.bed(cue['web'], end('web'), night, 0.4)
for k in range(8): mx.music(at('web', 1.2 + k * 0.6), kalimba(mf([76, 79, 81, 84, 88, 84, 81, 91][k]), 1.6), 0.22, -0.5 + k * 0.14)
mx.bed(cue['shor'], end('shor'), room, 0.2); mx.sfx(at('shor-say', 4.0), powerup(1.6, 0.25), 1, 0.2, 0.4)
tk = at('shor-say', 8.0)
while tk < end('harvest'): mx.sfx(tk, click(0.3), 1, -0.3 if int(tk * 2) % 2 else 0.3); tk += 0.5
mx.bed(cue['harvest'], end('harvest'), room, 0.25)
for k in range(9): mx.sfx(at('harvest', 0.8 + k * 0.5), thud(0.35, 80, 0.3), 1, -0.4 + k * 0.1)
mx.bed(cue['nist'], end('nist'), wind, 0.12)
for k in range(10): mx.music(at('nist', 0.8 + k * 0.45), bell(mf(72 + (k * 7) % 12), 2.5), 0.12, (-1) ** k * 0.5)
snap(cue['nist-snap'])
mx.bed(cue['rumor'], end('rumor'), night, 0.3)
for k in range(14): mx.sfx(at('rumor-say', 3.6 + k * 0.42 * 0.93 ** k), pop(0.45), 1, rng.uniform(-0.8, 0.8)); mx.sfx(at('rumor-say', 3.65 + k * 0.42 * 0.93 ** k), whistle(mf(88 + k % 5), 0.07), 0.4, rng.uniform(-0.8, 0.8))
mx.bed(cue['papers'], end('papers'), room, 0.2); mx.sfx(at('papers', 0.5), thud(0.6, 70, 0.5), 1, 0.0, 0.2)
for k in range(5): mx.sfx(at('papers-say', 3.0 + k * 2.6), rustle(0.5, 0.3), 1, -0.2)
mx.bed(cue['nsa'], end('nsa'), room, 0.22)
for k in (cue['nsa-leaf1'], cue['nsa-leaf2'], cue['nsa-leaf3']): mx.sfx(k, rustle(0.3, 0.4), 1, 0.0); mx.sfx(k + 0.1, clunk(0.4), 1, 0.0)
snap(cue['nsa-snap'], 0.3)
mx.bed(cue['now'], D, meadow, 0.3, fi=2.0, fo=2.5); mx.bed(cue['now'], D, wind, 0.15, fi=2.0, fo=2.5)
for k in range(5): mx.sfx(at('now', 1.5 + k * 2.3), chirp(0.3), 1, rng.uniform(-0.8, 0.8))
for k in range(10): mx.sfx(at('now-say', 9.0 + k * 0.5), click(0.35), 1, -0.6 + k * 0.13)

mx.narrate()            # the narration lines from beats.json; music and effects duck under them
mx.write(sys.argv[1] if len(sys.argv) > 1 else 'build/audio.wav', fade_out=2.2)
