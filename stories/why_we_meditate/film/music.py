"""The sound bed: a steady, clear explainer bed that the person asked to be motivating, not a sleepy wash. Writes music.wav.
Nobody can hear it from the command line.

84 beats a minute throughout, on one grid from second 0. What plays:
  - the stress chapters (cold open, I, II, III) are tight and tense, in A minor: a low two-note heartbeat on every beat, a dry clock tick on
    the off-beats, a low mallet on the quarter notes and a bass note on each bar; the chords go round i, VI, iv, v;
  - at "Enter meditation" the key turns to C major and the ticking stops for good. Through the half-minute of practice the pattern drops away
    to a soft held chord that swells and falls at the pace of a slow breath (7.5 seconds), with a singing-bowl tone on "Sit" and on the return;
  - from chapter V the mallets play eighth notes over I, vi, IV, V and each chapter lifts: the key steps up (C, D, E, F, G through the five
    doors), a soft kick comes in, then a light shaker; chapter VI (the honest part) thins out; the close is the fullest (the mallets doubled an
    octave up, a held chord under them) and ends on a chord left to ring;
  - a bright five-note motif (500 to 1,600 Hz) plays ONLY in silences: on the title, on each chapter card and in gaps between lines of 1.6
    seconds or more. It never plays while a line is spoken. In the stress chapters it is a darker three-note figure;
  - accents: a singing bowl for the moments of practice, a soft low hit on each card, a small chime just AFTER each big number has been said
    (never on top of the number).
The whole bed is turned down to 55% while a line is spoken and comes forward in the gaps (quarter-second ramps). story-forge then mixes
the voice at 1.5 and this bed at 0.5. The levels measured from the finished file are printed and written to music_levels.txt."""
import numpy as np
from bed import Bed, SR
import sfkit
from sfkit import DUR, LINES
from kit import S, E, Wd

BPM = 84.0; BEAT = 60 / BPM; BAR = 4 * BEAT; EIGHTH = BEAT / 2
b = Bed(DUR)


def hz(semi, base=65.41): return base * 2 ** (semi / 12)


def mallet(t, f, vol=.3, dur=.5, bright=.3):
    n = int(dur * SR); tt = np.arange(n) / SR
    x = np.sin(2 * np.pi * f * tt) * np.exp(-tt * 8) + bright * np.sin(2 * np.pi * 4 * f * tt) * np.exp(-tt * 30) + .15 * np.sin(2 * np.pi * 2 * f * tt) * np.exp(-tt * 12)
    b._add(t, x * b._env(n, .003, .03) * vol)


def kick(t, vol=.4): b.tone(t, 92, .22, vol, 16, 44)
def shaker(t, vol=.05): b.noise(t, .04, vol, 6000, 9500, 90)
def clock(t, vol=.1, hi=False): b.noise(t, .03, vol, 2600 if hi else 1800, 7000, 160); b.tone(t, 2300 if hi else 1900, .03, vol * .4, 120)
def heartbeat(t, vol=.3): b.tone(t, 58, .3, vol, 10, 44); b.tone(t + .17, 52, .25, vol * .6, 12, 40)


def chime(t, f, vol=.2, dur=1.2):
    n = int(dur * SR); tt = np.arange(n) / SR
    b._add(t, (np.sin(2 * np.pi * f * tt) + .35 * np.sin(2 * np.pi * 2.0 * f * tt) * np.exp(-tt * 6) + .12 * np.sin(2 * np.pi * 3.01 * f * tt) * np.exp(-tt * 9)) * np.exp(-tt * 4.2) * b._env(n, .004, .05) * vol)


def bowl(t, f=196.0, vol=.3, dur=7.0):
    """A singing bowl: a struck tone with slow beating partials, left to ring."""
    n = int(min(dur, DUR - t - .1) * SR); tt = np.arange(n) / SR
    x = sum(a * np.sin(2 * np.pi * f * r * tt) * (1 + .25 * np.sin(2 * np.pi * bt * tt)) * np.exp(-tt * d) for r, a, d, bt in ((1, 1, .5, .7), (2.71, .5, .8, 1.1), (5.2, .22, 1.4, 1.7), (8.3, .08, 2.2, 0)))
    b._add(t, x * b._env(n, .01, .4) * vol * .5)


def motif(t, key, vol=.2, up=0, minor=False):
    if minor:
        for i, (s, d) in enumerate(((7, 0), (3, 1.5), (0, 3))): chime(t + d * EIGHTH, hz(key + s, 261.63), vol * .8, 1.2)
        return
    for i, (s, d) in enumerate(((7, 0), (4, 1), (0, 2), (2, 3), (7, 4.5))): chime(t + d * EIGHTH, hz(key + s + up, 523.25), vol * (1.15 if i == 4 else 1), 1.6 if i == 4 else .7)


def grid(t): return np.ceil(t / EIGHTH - 1e-6) * EIGHTH


def pad(a, c, key, vol=.1, period=BEAT, tones=(0, 7, 12, 16), depth=.3, base=130.81):
    n = int((c - a) * SR); tt = np.arange(n) / SR; x = sum(np.sin(2 * np.pi * hz(key + s, base) * tt + i) for i, s in enumerate(tones)) / len(tones)
    b._add(a, x * ((1 - depth) + depth * -np.cos(2 * np.pi * tt / period)) * b._env(n, 1.2, 2.0) * vol)


# ---- the parts: (start, key in semitones above C, level, mode). Level 0 is the practice: no pattern at all.
card = lambda i: S(i) - 3.3
title = E("o5") + 1.0
MIN, MAJ = "minor", "major"
PARTS = [(0, -3, 1, MIN), (title, 0, 0, MAJ), (card("a2"), -3, 2, MIN), (card("b1"), -3, 3, MIN), (card("c1"), -3, 2, MIN), (S("c11") - .3, -3, 1, MIN),
         (card("d1"), 0, 1, MAJ), (S("d4") - .5, 0, 0, MAJ), (S("d10") - .3, 0, 2, MAJ),
         (card("e1"), 0, 3, MAJ), (S("e6") - .3, 2, 3, MAJ), (S("e9") - .3, 4, 4, MAJ), (S("e12") - .3, 5, 4, MAJ), (S("e14") - .3, 7, 4, MAJ), (S("e17") - .3, 7, 5, MAJ),
         (card("f2"), 5, 2, MAJ), (card("g2"), 2, 3, MAJ), (S("g7") - .3, 2, 4, MAJ), (card("h1"), 4, 4, MAJ), (card("i1"), 5, 5, MAJ), (card("k1"), 7, 5, MAJ), (S("k5") - .4, 7, 6, MAJ)]
CARDS = [title] + [card(i) for i in ("a2", "b1", "c1", "d1", "e1", "f2", "g2", "h1", "i1", "k1")]
CH = {MAJ: ((0, (0, 4, 7)), (-3, (-3, 0, 4)), (5, (5, 9, 12)), (7, (7, 11, 14))), MIN: ((0, (0, 3, 7)), (-4, (-4, 0, 3)), (5, (5, 8, 12)), (7, (7, 10, 14)))}
ARP = (0, 2, 1, 2, 0, 2, 1, 2)


def part(t):
    k = max(i for i, p in enumerate(PARTS) if t >= p[0] - 1e-6); return PARTS[k][1:]


END = E("k8") + 7.0                                                              # the pattern stops as the sources card comes up
for i in range(int(END / EIGHTH)):
    t = i * EIGHTH; key, lv, mode = part(t); bar = i // 8; step = i % 8; root, tones = CH[mode][bar % 4]
    if lv == 0: continue
    if mode == MIN:                                                              # tense and tight: heartbeat, clock, low mallets
        if step == 0: b.tone(t, hz(key + root + 12), BAR * .9, .2, 1.8)
        if step % 2 == 0: heartbeat(t, .2 if lv == 1 else .26)
        if step % 2 == 1 and lv >= 1: clock(t, .07 if lv < 3 else .1, hi=step in (3, 7))
        if lv >= 2 and step % 2 == 0: mallet(t, hz(key + tones[ARP[step]] + 12, 130.81), .16, bright=.15)
        if lv >= 3 and step in (3, 6): mallet(t, hz(key + tones[0] + 12, 130.81), .1, bright=.15)
    else:
        if step == 0: b.tone(t, hz(key + root), BAR * .9, .2, 1.6)
        if lv >= 3 or step % 2 == 0: mallet(t, hz(key + tones[ARP[step]], 130.81), .15 if step % 2 else .2)
        if lv >= 4 and step in (3, 7): mallet(t + EIGHTH / 2, hz(key + tones[2], 130.81), .08)
        if lv >= 6: mallet(t, hz(key + tones[ARP[step]], 261.63), .07, bright=.15)
        if lv >= 3 and step in (0, 4): kick(t, .3 if step == 0 else .22)
        if lv >= 4 and step % 2 == 1: shaker(t, .04)
        if lv >= 5 and step % 2 == 0: shaker(t, .022)

# ---- the practice: a held chord that breathes, and the bowl
pad(title, card("a2"), 0, .12, period=6.0, depth=.45)                               # the title: a first glimpse of the calm
pad(S("d4") - .5, S("d10") - .3, 0, .16, period=7.5, depth=.5)                      # the half-minute of practice
pad(S("k5") - .4, END, 7, .1)                                                       # under the close
bowl(title + .5, 196, .3); bowl(S("d1") - .2, 196, .34); bowl(E("d4") + .3, 196, .3); bowl(E("d8") + .3, 261.6, .26); bowl(S("k1") - .2, 196, .3); bowl(E("k7") + .3, 261.6, .26)
for i in range(4): chime(END + i * .05, hz(7 + (0, 7, 12, 16)[i], 261.63), .16, 4.5)  # the last chord, left to ring

# ---- the motif, only in the silences
for p0 in CARDS[1:]:
    key, lv, mode = part(p0 + .1); motif(grid(p0 + .35), key, .22, minor=mode == MIN)
for a, c in zip(LINES[:-1], LINES[1:]):
    gap = c["start"] - a["end"]
    if 1.6 <= gap < 4.0:
        t = grid(a["end"] + .2); key, lv, mode = part(t)
        if lv > 0 and t + (3.6 if mode == MIN else 5.5) * EIGHTH < c["start"] - .1: motif(t, key, .15, minor=mode == MIN)
motif(grid(E("k8") + .8), 7, .22); motif(grid(E("k8") + .8) + BAR, 7, .22, up=5)

# ---- accents, at the same narration times as the shots; each after its number has been said
for i in ("a6", "a8", "b2", "b4", "b5", "c3", "c9"): chime(E(i) + .15, 440, .12, 1.4)                     # the stress numbers: one low chime
for i in ("e3", "e5", "e7", "e10", "e13", "e17", "i2", "i8"): chime(E(i) + .15, 1047, .15, 1.6); chime(E(i) + .15, 1568, .07, 1.6)
for p0 in CARDS: b.impact(p0 + .05, .28)

# ---- under the voice: the whole bed down to 55% while a line is spoken, forward in the gaps
g = np.ones(b.n, np.float32)
for l in LINES: g[int(max(0, l["start"] - .12) * SR):int((l["end"] + .15) * SR)] = .55
w = np.hanning(int(.25 * SR)); w /= w.sum(); b.A *= np.convolve(g, w, "same").astype(np.float32)
b.save("music.wav")

# ---- measured levels of the finished file
import wave
with wave.open("music.wav") as f: A = np.frombuffer(f.readframes(f.getnframes()), np.int16).astype(np.float64) / 32768
sp = np.zeros(len(A), bool)
for l in LINES: sp[int(l["start"] * SR):int(l["end"] * SR)] = True
db = lambda x: 20 * np.log10(max(1e-9, x)); rms = lambda x: float(np.sqrt(np.mean(x ** 2))) if len(x) else 0
rep = [f"tempo {BPM:g} beats a minute", f"bed peak {db(np.abs(A).max()):.1f} dBFS", f"bed RMS under speech {db(rms(A[sp])):.1f} dBFS", f"bed RMS in the gaps {db(rms(A[~sp])):.1f} dBFS"]
try:
    with wave.open("vo.wav") as f: V = np.frombuffer(f.readframes(f.getnframes()), np.int16).astype(np.float64) / 32768; vr = f.getframerate()
    vs = np.zeros(len(V), bool)
    for l in LINES: vs[int(l["start"] * vr):int(l["end"] * vr)] = True
    rep += [f"voice RMS while speaking {db(rms(V[vs])):.1f} dBFS", f"in the mix (voice x1.5, bed x0.5) the voice is {db(rms(V[vs]) * 1.5) - db(rms(A[sp]) * .5):.1f} dB above the bed while speaking"]
except Exception as e: rep.append(f"voice not measured ({e})")
print("\n".join(rep)); open("music_levels.txt", "w").write("\n".join(rep) + "\n")
