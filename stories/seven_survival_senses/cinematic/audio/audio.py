# Score + sound effects for "Seven Survival Senses": calm and unhurried, kept under the voice. Slow pads that change with each place,
# a sparse kalimba or bell figure, the air of each place (meadow, forest, hall, room, dusk wind, night), and small sounds on the actions.
# Run with: python3 -m storyforge cine seven_survival_senses audio   (it speaks the narration first, then runs this file)
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from audiolib import *

B = beats(); cue = B['cues']; D = B['duration']; NAR = narration()
mx = Mix(D)
def LN(s): return next((i for i, n in enumerate(NAR) if n['text'].startswith(s)), 0)        # a spoken line, found by how it starts
def T(s): return NAR[LN(s)]['t'] if NAR else 0.0
def said(s, f): n = NAR[LN(s)] if NAR else {'t': 0.0, 'd': 5.0}; return n['t'] + n.get('d', 5.0) * f

def loop(t0, t1, bar, chords, lift=12):
    out = []; t = t0; i = 0
    while t < t1 - bar * 0.5: out.append((t, bar, chords[i % len(chords)][0] + lift, chords[i % len(chords)][1])); t += bar; i += 1
    return out

# ---------------- music: 60 beats a minute, four-second bars, never busy ----------------
C_, F_, G_, Am, Dm, Em = 48, 53, 55, 57, 50, 52
bar = 4.0
def place(a, b, chords, inst, lo, hi, pat, g=0.085, pad=0.2, cut=1300):
    pr = loop(cue[a] + 0.5, (cue[b] if b else D - 5.0) - 0.8, bar, chords)
    mx.pads(pr, pad, cut=cut, att=1.8, rel=2.6, lo=48, hi=72)
    if inst: mx.arp(pr, bar / 4, g, inst, lo, hi, pat)
    return pr
place('dawn', 'seven', [(C_, 'add9'), (F_, 'M7')], kalimba, 64, 84, (0, 2, 1, 3))
place('seven', 'floor', [(F_, 'M7'), (C_, 'add9'), (G_, 'sus4'), (C_, 'add9')], None, 0, 0, None)
place('floor', 'trunk', [(Am, 'm7'), (Dm, 'm7'), (Am, 'm7'), (Em, 'm7')], pluck, 60, 79, (0, 2, 1, 2), g=0.07, cut=1000)
place('trunk', 'bird', [(Dm, 'm7'), (Am, 'm7'), (F_, 'M7'), (G_, 'sus4')], None, 0, 0, None, pad=0.17, cut=900)
place('bird', 'notes', [(Em, 'm7'), (C_, 'add9'), (Am, 'm7'), (G_, 'sus4')], pluck, 62, 81, (0, 3, 1, 2), g=0.06, cut=1000)
place('notes', 'meadow', [(F_, 'M7'), (Dm, 'm7')], None, 0, 0, None, pad=0.17, cut=1000)
place('meadow', 'iq', [(C_, 'add9'), (Am, 'm7'), (F_, 'M7'), (G_, 'sus4')], kalimba, 64, 86, (0, 2, 1, 3))
place('iq', 'end', [(F_, 'M7'), (G_, 'sus4'), (Am, 'm7'), (F_, 'M7')], bell, 67, 88, (0, 2, 1, 3), g=0.05, pad=0.22)
place('end', None, [(C_, 'add9'), (F_, 'M7'), (Am, 'm7'), (G_, 'sus4')], kalimba, 60, 81, (0, 1, 2, 1), g=0.075, pad=0.22)
mx.pads([(D - 6.0, 5.6, C_ + 12, 'add9')], 0.26, cut=1400, att=1.5, rel=3.0, lo=48, hi=76)
for k, m in enumerate([72, 76, 79, 84]): mx.music(D - 5.6 + k * 0.7, bell(mf(m), 4.0), 0.16, (-1) ** k * 0.3)

# ---------------- the air of each place ----------------
mx.bed(0, cue['seven'] + 1, meadow, 0.22, fi=1.5, fo=1.5); mx.bed(0, cue['seven'] + 1, wind, 0.12, fi=1.5, fo=1.5)
mx.bed(cue['seven'], cue['floor'] + 1, meadow, 0.16); mx.bed(cue['floor'], cue['trunk'] + 0.5, wind, 0.1); mx.bed(cue['floor'], cue['trunk'] + 0.5, meadow, 0.08)
mx.bed(cue['trunk'], T('The paper reports'), meadow, 0.1, fo=2.5); mx.bed(T('The paper reports') - 1, cue['bird'] + 0.5, room, 0.2, fi=2.5)
mx.bed(cue['bird'], cue['notes'] + 0.5, meadow, 0.24); mx.bed(cue['notes'], cue['meadow'] + 0.5, room, 0.16)
mx.bed(cue['meadow'], cue['iq'] + 0.5, meadow, 0.26); mx.bed(cue['meadow'], cue['iq'] + 0.5, wind, 0.08)
mx.bed(cue['iq'], cue['end'] + 0.6, wind, 0.16); mx.bed(cue['end'], D, night, 0.3, fi=2.0, fo=2.5)

# ---------------- small sounds on the actions (the same times as the picture uses) ----------------
for k in range(3): mx.sfx(0.9 + k * 3.4, chirp(0.22), 1, rng.uniform(-0.7, 0.7))
# the seven senses: one soft bell each, rising
TS = [said('Sight, and', 0.02), said('Sight, and', 0.62), said('Smell, and', 0.02), said('Smell, and', 0.62), said('And touch', 0.35), said('Then two more', 0.52), said('And body awareness', 0.06)]
for i in range(1, 7): TS[i] = max(TS[i], TS[i - 1] + 0.9)
for i, ts in enumerate(TS): mx.music(ts, bell(mf([72, 74, 76, 79, 81, 84, 86][i]), 2.6), 0.2, -0.6 + i * 0.2); mx.sfx(ts - 0.05, pop(0.22), 1, -0.6 + i * 0.2)
# the forest floor: small feet, the eye caught twice, a jump back, then calm
fin = T('For a living thing') - 0.6; fa = said('For a living thing', 0.53); fb = max(said('For a living thing', 0.79), fa + 1.3); fs = T('What looks the same'); fd = said('So the paper proposes', 0.6); fe = max(said('So the paper proposes', 0.86), fd + 1.4)
tp = fin
while tp < fin + 1.7: mx.sfx(tp, paw(0.3), 1, -0.5); tp += 0.16
for tr, pn in [(fa, 0.2), (fb + 0.15, 0.5), (fd, 0.2), (fd + 1.0, 0.5)]: mx.sfx(tr, whoosh(0.5, True, 0.14), 1, pn, 0.3); mx.music(tr + 0.3, pluck(mf(75), 1.4), 0.16, pn)
mx.sfx(fb + 0.14, rustle(0.35, 0.3), 1, -0.5); mx.sfx(fb + 0.42, paw(0.5), 1, -0.6)
tp = fs + 0.5
while tp < fs + 1.9: mx.sfx(tp, paw(0.25), 1, -0.5); tp += 0.2
for k, m in enumerate([67, 69, 72, 74, 76]): mx.music(fs + 0.6 + k * 0.5, kalimba(mf(m), 1.6), 0.13, -0.3 + k * 0.15)
for k, m in enumerate([67, 69, 72, 74, 76]): mx.music(fe + 0.1 + k * 0.3, kalimba(mf(m), 1.6), 0.1, -0.3 + k * 0.15)
# the hall: the room arrives as the camera pulls back; two answers; the question; the snake comes to light
mx.sfx(T('The paper reports') - 0.4, whoosh(3.2, False, 0.12), 1, 0.0, 0.4)
mx.sfx(said('In the first', 0.56), pop(0.3), 1, -0.7); mx.sfx(said('In the first', 0.72), pop(0.3), 1, 0.7)
mx.music(T('Then they are asked') + 0.3, bell(mf(69), 3.0), 0.2)
mx.sfx(T('Some see it') + 0.3, shimmer(2.4, 0.22, 80, 96, 12), 1, 0.0, 0.4)
for k, f in enumerate([0.08, 0.22]): mx.music(said('Some see it', f), bell(mf(84 + k * 2), 1.8), 0.13, -0.3 + k * 0.6)
for k in range(6): mx.music(said('Some see it', 0.44 + k * 0.07), bell(mf([79, 81, 84, 86, 88, 91][k]), 1.6), 0.09, rng.uniform(-0.7, 0.7))
# the jungle: birds, the shutter, two paper cards, the bird noticed
for k in range(5): mx.sfx(cue['bird'] + 1.0 + k * 4.3, chirp(0.26), 1, rng.uniform(0.1, 0.7))
ck = said('You took', 0.45); mx.sfx(ck, click(0.6), 1, -0.3); mx.sfx(ck + 0.09, clunk(0.2), 1, -0.3)
c1 = said('A small minority', 0.56); c2 = max(said('A small minority', 0.78), c1 + 1.0)
for tc in (c1, c2): mx.sfx(tc, rustle(0.25, 0.25), 1, -0.4)
see = said('Then comes a prompt', 0.76); mx.sfx(see, whoosh(0.5, True, 0.14), 1, 0.3, 0.3); mx.music(see + 0.3, bell(mf(88), 3.0), 0.2, 0.3)
for k in range(4): mx.sfx(see + 0.55 + k * 0.2, rustle(0.12, 0.2), 1, 0.3)
mx.sfx(see + 0.9, chirp(0.4), 1, 0.3)
# the notebook: the pencil on paper while each line is written
def writing(a, b):
    t = a
    while t < b: mx.sfx(t, rustle(0.14, 0.12), 1, -0.2); mx.sfx(t, click(0.03), 1, -0.2); t += rng.uniform(0.13, 0.24)
writing(said('The paper calls these', 0.45), said('The paper calls these', 1) + 0.25)
for a, b in [(0.0, 0.3), (0.32, 0.46), (0.52, 0.66), (0.7, 0.98)]: writing(said('Eyesight', a), said('Eyesight', b))
for a, b in [(0.16, 0.44), (0.62, 0.72), (0.84, 0.98)]: writing(said('Its reading', a), said('Its reading', b))
# the meadow: a bite of apple, a stretch, the leaf and the tree found alike, the big number, three cards
bite = said('Why does it matter', 0.78); mx.sfx(bite, click(0.45), 1, -0.3); mx.sfx(bite + 0.04, rustle(0.1, 0.3), 1, -0.3)
look2 = said('To thrive', 0.5); mx.sfx(look2 - 0.2, shimmer(2.6, 0.2, 76, 93, 12), 1, 0.2, 0.4)
for k, m in enumerate([67, 72, 76, 79, 84]): mx.music(look2 + k * 0.32, kalimba(mf(m), 1.8), 0.14, -0.2 + k * 0.15)
mx.music(said('That means', 0.28), pad(chord(C_, 'add9', 36, 60), 4.0, 1.0, 2.5, 700), 0.2)
p0 = said('The paper suggests', 0.3); p1 = max(said('The paper suggests', 0.58), p0 + 1.3); p2 = max(said('The paper suggests', 0.72), p1 + 1.1)
for k, tc in enumerate([p0, p1, p2]): mx.sfx(tc, rustle(0.25, 0.25), 1, -0.5 + k * 0.4); mx.music(tc + 0.2, bell(mf(79 + k * 2), 2.2), 0.14, -0.5 + k * 0.4)
for k in range(4): mx.sfx(cue['meadow'] + 1.5 + k * 7.5, chirp(0.24), 1, rng.uniform(-0.7, 0.7))
# dusk: a light in each creature, the seven senses again, the new name
ta = said('The paper argues', 0.2)
for k in range(4): mx.music(ta + k * 0.55, bell(mf([76, 79, 81, 84][k]), 2.4), 0.13, 0.5 - k * 0.3)
tc = said('What we can check', 0.42)
for k in range(7): mx.music(tc + k * 0.3, kalimba(mf([72, 74, 76, 79, 81, 84, 86][k]), 2.0), 0.13, -0.6 + k * 0.1)
mx.music(said('The paper calls this', 0.22), bell(mf(84), 4.0), 0.2, 0.3); mx.music(said('The paper calls this', 0.22) + 0.12, bell(mf(91), 4.0), 0.14, 0.4)
# night: the fire, and a lantern lit for each thing the paper names
tk = cue['end'] + 0.4
while tk < D - 1.0: mx.sfx(tk, click(rng.uniform(0.08, 0.2)), 1, rng.uniform(-0.15, 0.15)); tk += rng.uniform(0.25, 1.1)
mx.bed(cue['end'], D, lambda d: 0.25 * lp(brown(d), 400), 0.2, fi=1.5, fo=2.5)
l0 = said('It concludes', 0.36); l1 = max(said('It concludes', 0.52), l0 + 1.0); l2 = max(said('It concludes', 0.75), l1 + 1.0)
for k, tl in enumerate([l0, l1, l2]): mx.sfx(tl, powerup(0.6, 0.1), 1, -0.5 + k * 0.5, 0.3); mx.music(tl + 0.2, bell(mf([72, 76, 79][k]), 3.0), 0.18, -0.5 + k * 0.5)

mx.narrate()            # the narration lines from beats.json; music and effects duck under them
mx.write(sys.argv[1] if len(sys.argv) > 1 else 'build/audio.wav', fade_out=2.4)
