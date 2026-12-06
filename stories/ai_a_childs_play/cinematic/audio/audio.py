# Score + sound effects for "Artificial Intelligence: A Child's Play": a cold drone for the machine hall, then a small, playful
# kalimba tune that grows warmer scene by scene, a lullaby for the sleep, and the tune again, brighter, at dawn.
# Run with: python3 -m storyforge cine ai_a_childs_play audio   (it speaks the narration first, then runs this file)
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from audiolib import *

B = beats(); cue = B['cues']; D = B['duration']; NAR = narration()
mx = Mix(D)
def at(name, dt=0.0): return cue[name] + dt
def said(i, f): n = NAR[i]; return n['t'] + n.get('d', 5.0) * f          # the moment a fraction of the way through spoken line i

def loop(t0, t1, bar, chords, lift=12):
    out = []; t = t0; i = 0
    while t < t1 - bar * 0.5: out.append((t, bar, chords[i % len(chords)][0] + lift, chords[i % len(chords)][1])); t += bar; i += 1
    return out

# ---------------- music ----------------
C_, F_, G_, Am, Dm, Em = 48, 53, 55, 57, 50, 52
# 1. the hall: a low minor drone, nothing moving
mx.pads([(0.2, cue['play'] - 0.2, 45, 'm7')], 0.26, cut=700, att=2.0, rel=2.5, lo=40, hi=62)
mx.bed(0, cue['play'], rumble, 0.18, fi=1.0, fo=1.5); mx.bed(0, cue['play'], room, 0.3, fi=0.5, fo=1.0)
# 2 to 6. the play tune: C major, 92 bpm
bar = 60 / 92 * 4
tune = [(C_, 'add9'), (Am, 'm7'), (F_, 'M7'), (G_, 'sus4')]
play = loop(at('play', 0.4), cue['stars'] - 1, bar, tune)
mx.pads(play, 0.2, cut=1500, att=1.0, rel=1.8); mx.arp(play, bar / 4, 0.13, kalimba, 64, 86, (0, 2, 1, 3)); mx.bassline(play, 0.13, dec=2.4)
stars = loop(at('stars', 0.3), cue['school'] - 1, bar * 2, [(F_, 'M7'), (C_, 'add9'), (Dm, 'm7'), (G_, 'sus4')])
mx.pads(stars, 0.3, cut=1300, att=2.0, rel=2.5, lo=48, hi=74); mx.arp(stars, bar / 2, 0.1, bell, 72, 93, (0, 2, 4, 1, 3, 5))
school = loop(at('school', 0.4), cue['dog'] - 1, bar, tune)
mx.pads(school, 0.2, cut=1500, att=1.0, rel=1.8); mx.arp(school, bar / 4, 0.12, marimba, 60, 84, (0, 1, 2, 3, 2, 1)); mx.bassline(school, 0.13, dec=2.4)
dog = loop(at('dog', 0.4), cue['loop'] - 1, bar, [(G_, 'M'), (Em, 'm7'), (C_, 'add9'), (Dm, 'm7')])
mx.pads(dog, 0.2, cut=1500, att=1.0, rel=1.8); mx.arp(dog, bar / 4, 0.12, pluck, 62, 84, (0, 2, 1, 3)); mx.bassline(dog, 0.13, every=bar / 2, dec=3.0)
merry = loop(at('loop', 0.3), cue['sleep'] - 0.8, bar * 0.75, [(C_, 'M'), (F_, 'M'), (G_, 'M'), (C_, 'add9')])       # a waltz for the merry-go-round
mx.pads(merry, 0.2, cut=1700, att=0.6, rel=1.4); mx.arp(merry, bar / 4, 0.13, kalimba, 67, 91, (0, 2, 1)); mx.bassline(merry, 0.14, dec=3.0)
# 7. sleep: a lullaby, slow bells
lull = [(at('sleep', 0.3), 4.0, F_ + 12, 'M7'), (at('sleep', 4.3), cue['dawn'] - cue['sleep'] - 4.3, C_ + 12, 'add9')]
mx.pads(lull, 0.3, cut=1100, att=2.0, rel=3.0, lo=48, hi=72)
for k, m in enumerate([76, 72, 69, 72, 67, 64]): mx.music(at('sleep', 0.8 + k * 1.15), bell(mf(m), 3.5), 0.2, (-1) ** k * 0.3)
# 8. dawn: the tune comes home
dawn = loop(at('dawn', 0.4), D - 4.5, bar, [(C_, 'add9'), (F_, 'M7'), (Am, 'm7'), (G_, 'sus4')])
mx.pads(dawn, 0.24, cut=1800, att=1.0, rel=2.0); mx.arp(dawn, bar / 4, 0.13, kalimba, 64, 88, (0, 1, 2, 3)); mx.bassline(dawn, 0.14, dec=2.4)
mx.pads([(D - 4.6, 4.4, C_ + 12, 'add9')], 0.32, cut=1500, att=1.5, rel=3.0, lo=48, hi=76)
for k, m in enumerate([72, 76, 79, 84]): mx.music(D - 4.4 + k * 0.5, bell(mf(m), 4.0), 0.24, (-1) ** k * 0.3)

# the acting's own times: the same rules as PT in 10_shots_a.js and the puzzle times in 20_shots_b.js
poke = said(2, 0.335); drop = max(said(2, 0.44), poke + 1.1); taste = max(said(2, 0.535), drop + 1.2); why = max(said(2, 0.64), taste + 1.3); playing = max(said(2, 0.74), why + 1.0); learn = max(said(2, 0.88), playing + 1.6)
q1 = said(6, 0.54); a1 = max(said(6, 0.63), q1 + 1.0); q2 = max(said(6, 0.71), a1 + 1.1); a2 = max(said(6, 0.8), q2 + 1.0); woof = max(said(6, 0.93), a2 + 1.2)

# ---------------- effects ----------------
# 1. the hall: relays ticking, four failed tests, a block set down
tk = 0.3
while tk < cue['play'] - 0.5: mx.sfx(tk, click(0.1), 1, rng.uniform(-0.9, 0.9), 0.4); tk += rng.uniform(0.12, 0.5)
for i in range(4): mx.sfx(0.5 + i * 0.7, boing(110, 0.22, 0.18), 1, 0.1, 0.5)
mx.sfx(at('lab-say1', -0.1), whoosh(3.2, False, 0.22), 1, 0.0, 0.4)
mx.sfx(at('lab-say2', 2.2), clunk(0.35), 1, -0.1); mx.music(at('lab-say2', 3.9), kalimba(mf(84), 2.0), 0.3)
# 2. the playroom: a poke, a rolling ball, a dropped block, a spoon, a question, clapping; a small bell for every light
mx.bed(cue['play'], cue['stars'], room, 0.16); mx.bed(cue['play'], cue['stars'], meadow, 0.08)
mx.sfx(poke, pop(0.5), 1, 0.2); mx.sfx(poke + 0.05, rumble(0.9, 0.12), 1, 0.3)
for dt, g in [(0.33, 0.5), (0.68, 0.3), (0.88, 0.15)]: mx.sfx(drop + dt, clunk(g), 1, -0.3)
mx.sfx(taste, click(0.4), 1, 0.0); mx.sfx(why, boing(420, 0.3, 0.3), 1, 0.0)
for k in range(6): mx.sfx(playing + 0.05 + k * 0.24, clap(0.22), 1, 0.0)
lights = [poke, drop, taste, why] + [playing + i * 0.4 for i in range(3)] + [max(cue['play-say2'], learn) + 0.4 + i * 0.6 for i in range(7)]
for k, tl in enumerate(lights): mx.music(tl + 0.15, bell(mf([84, 86, 88, 91, 93, 96][k % 6]), 2.2), 0.16, (-1) ** k * 0.4)
mx.sfx(cue['stars'] - 1.6, shimmer(2.2, 0.4, 84, 100, 14), 1, 0.0, 0.4)
# 3. the constellation: a soft wind, the lines joining, the decision
mx.bed(cue['stars'], cue['school'], wind, 0.22, fi=1.5, fo=1.5)
mx.sfx(said(4, 0.2), shimmer(2.6, 0.35, 80, 98, 18), 1, 0.0, 0.4)
for k, m in enumerate([72, 76, 79, 84, 88]): mx.music(said(4, 0.52) + k * 0.42, pluck(mf(m), 1.6), 0.3, -0.3 + k * 0.15)
mx.music(said(4, 0.52) + 2.1, bell(mf(91), 3.5), 0.4)
# 4. the lesson: a drooping aerial, chalk, and "let me try"
mx.bed(cue['school'], cue['dog'], room, 0.18)
mx.sfx(said(5, 0.24) - 0.1, boing(200, 0.3, 0.45), 1, 0.4)
tc = said(5, 0.5)
while tc < said(5, 0.7): mx.sfx(tc, rustle(0.12, 0.2) + click(0.1)[:int(SR * 0.12)], 1, -0.2); tc += rng.uniform(0.14, 0.3)
mx.sfx(said(5, 0.88) - 0.15, powerup(0.9, 0.4), 1, 0.4, 0.2); mx.music(said(5, 0.88), bell(mf(88), 3.0), 0.35, 0.3)
# 5. the meadow: birds, paper slips, two right answers, a bark
mx.bed(cue['dog'], cue['loop'], meadow, 0.3); mx.bed(cue['dog'], cue['loop'], wind, 0.14)
for k in range(5): mx.sfx(at('dog', 0.8 + k * 2.7), chirp(0.3), 1, rng.uniform(-0.8, 0.8))
for k in range(3): mx.sfx(at('dog', 0.6 + k * 1.5), rustle(0.3, 0.25), 1, -0.4)
mx.sfx(said(6, 0.2), whoosh(2.4, True, 0.2), 1, 0.3, 0.3)
for tq, ta in [(q1, a1), (q2, a2)]:
    mx.sfx(tq - 0.1, rustle(0.3, 0.3), 1, -0.3); mx.sfx(ta, pop(0.5), 1, 0.1); mx.music(ta + 0.5, bell(mf(91), 2.0), 0.3, 0.1); mx.music(ta + 0.62, bell(mf(96), 2.0), 0.26, 0.2)
for k in range(3): mx.sfx(woof + 0.05 + k * 0.45, yip(0.5), 1, 0.2, 0.2)
# 6. the merry-go-round: a creak for every turn and a bell for every step
mx.bed(cue['loop'], cue['sleep'], night, 0.18); mx.sfx(at('loop', 0.2), whoosh(2.4, True, 0.18), 1, 0.0, 0.3)
steps = [said(7, f) for f in (0.245, 0.37, 0.5, 0.645, 0.765, 0.89)] + [cue['sleep'] - 1.0]
for k, ts in enumerate(steps):
    mx.sfx(ts - 0.7, creak(0.6, 0.16), 1, 0.0, 0.2); mx.music(ts, bell(mf([72, 74, 76, 77, 79, 81, 84][k]), 2.4), 0.3, -0.3 + k * 0.1)
# 7. the night
mx.bed(cue['sleep'], cue['dawn'], night, 0.45, fi=1.5, fo=2.0)
for k in range(4): mx.sfx(at('sleep', 1.0 + k * 1.95), breath(k % 2 == 0, 0.3, 0.9), 1, 0.2)
# 8. dawn: birds, a block set on top, the tower falling, laughter as claps and a happy chirp from the robot
mx.bed(cue['dawn'], D, meadow, 0.35, fi=1.5, fo=2.5); mx.bed(cue['dawn'], D, wind, 0.12, fi=1.5, fo=2.5)
tp = said(9, 0.9)
mx.sfx(tp, click(0.5), 1, 0.1)
for k, (dt, g) in enumerate([(1.3, 0.5), (1.42, 0.4), (1.5, 0.35), (1.62, 0.25)]): mx.sfx(tp + dt, clunk(g), 1, -0.2 + k * 0.15)
mx.sfx(tp + 1.85, powerup(0.7, 0.3), 1, 0.3, 0.2)
for k in range(6): mx.sfx(tp + 1.9 + k * 0.22, clap(0.2), 1, -0.3)
for k in range(4): mx.sfx(at('dawn', 0.8 + k * 2.9), chirp(0.3), 1, rng.uniform(-0.8, 0.8))

mx.narrate()            # the narration lines from beats.json; music and effects duck under them
mx.write(sys.argv[1] if len(sys.argv) > 1 else 'build/audio.wav', fade_out=2.2)
