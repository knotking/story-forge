"""The sound bed: an attentive, forward-moving explainer bed, not a lullaby. Writes music.wav. Nobody can hear it from the command line.

96 beats a minute throughout, on one grid from second 0. What plays:
  - a low mallet pattern in eighth notes (130 to 400 Hz, under the main range of the voice), a bass note on each bar, a soft kick on beats
    one and three and a very light tick on the off-beats (6 to 9 kHz); the chords go round I, vi, IV, V, four bars each time;
  - a bright five-note motif (around 500 to 1,600 Hz) that returns ONLY in the silences: on the title, on each chapter card and in any gap
    between lines of 1.6 seconds or more. It never plays while a line is spoken;
  - each chapter adds a layer or steps the key up (C, C, D, E, F, G, G, A, B flat, C), and the close is the fullest: the mallets doubled an
    octave up, a quiet held chord under them, the motif twice;
  - accents: a heartbeat on the grid from the first heartbeat to the first breath, a rising lift into the first steps, a soft bell just AFTER
    each milestone and each big number has been said (never on top of the number), a soft low hit on each card.
The whole bed is turned down to 45% while a line is spoken and comes forward in the gaps (quarter-second ramps). story-forge then mixes
the voice at 1.5 and this bed at 0.5."""
import numpy as np
from bed import Bed, SR
import sfkit
from sfkit import DUR, LINES
from kit import S, E, Wd

BPM = 96.0; BEAT = 60 / BPM; BAR = 4 * BEAT; EIGHTH = BEAT / 2
b = Bed(DUR)


def hz(semi, base=65.41): return base * 2 ** (semi / 12)


def mallet(t, f, vol=.3, dur=.5, bright=.3):
    """A short struck note: a sine with a quick knock of the fourth harmonic."""
    n = int(dur * SR); tt = np.arange(n) / SR
    x = np.sin(2 * np.pi * f * tt) * np.exp(-tt * 8) + bright * np.sin(2 * np.pi * 4 * f * tt) * np.exp(-tt * 30) + .15 * np.sin(2 * np.pi * 2 * f * tt) * np.exp(-tt * 12)
    b._add(t, x * b._env(n, .003, .03) * vol)


def kick(t, vol=.4): b.tone(t, 92, .22, vol, 16, 44)
def tick(t, vol=.05): b.noise(t, .04, vol, 6000, 9500, 90)


def chime(t, f, vol=.2, dur=1.2):
    n = int(dur * SR); tt = np.arange(n) / SR
    b._add(t, (np.sin(2 * np.pi * f * tt) + .35 * np.sin(2 * np.pi * 2.0 * f * tt) * np.exp(-tt * 6) + .12 * np.sin(2 * np.pi * 3.01 * f * tt) * np.exp(-tt * 9)) * np.exp(-tt * 4.2) * b._env(n, .004, .05) * vol)


def motif(t, key, vol=.2, up=0):
    """The tune that returns: five notes, about a second and a half."""
    for i, (s, d) in enumerate(((7, 0), (4, 1), (0, 2), (2, 3), (7, 4.5))): chime(t + d * EIGHTH, hz(key + s + up, 523.25), vol * (1.15 if i == 4 else 1), 1.6 if i == 4 else .7)


def grid(t): return np.ceil(t / EIGHTH - 1e-6) * EIGHTH                      # the next eighth note


def pad(a, c, key, vol=.1):
    """A quiet held chord with a pulse on every beat, under the close."""
    n = int((c - a) * SR); tt = np.arange(n) / SR; x = sum(np.sin(2 * np.pi * hz(key + s, 130.81) * tt + i) for i, s in enumerate((0, 7, 12, 16))) / 4
    b._add(a, x * (.7 + .3 * np.cos(2 * np.pi * tt / BEAT)) * b._env(n, 1.2, 2.0) * vol)


# ---- the chapters: (start, key in semitones above C, level)
card = lambda i: S(i) - 3.3
title = E("o4") + 1.0
PARTS = [(0, 0, 1), (title, 0, 2), (card("a1"), 0, 1), (card("b1"), 2, 2), (card("c1"), 4, 3), (card("d1"), 5, 4), (card("e1"), 7, 4), (card("f1"), 7, 4), (S("f6") - .3, 7, 3),
         (card("g2"), 9, 3), (card("h2"), 10, 5), (card("k2"), 12, 5), (S("k4") - .3, 12, 6)]
CHORDS = ((0, (0, 4, 7)), (-3, (-3, 0, 4)), (5, (5, 9, 12)), (7, (7, 11, 14)))           # I, vi, IV, V
ARP = (0, 2, 1, 2, 0, 2, 1, 2)


def part(t):
    k = max(i for i, p in enumerate(PARTS) if t >= p[0] - 1e-6); return PARTS[k][1], PARTS[k][2]


END = E("k6") + 6.0                                                              # the pattern stops as the sources card comes up
n8 = int(END / EIGHTH)
for i in range(n8):
    t = i * EIGHTH; key, lv = part(t); bar = i // 8; step = i % 8; root, tones = CHORDS[bar % 4]
    if step == 0: b.tone(t, hz(key + root), BAR * .9, .2, 1.6)                                       # the bass
    if lv >= 2 or step % 2 == 0: mallet(t, hz(key + tones[ARP[step]], 130.81), .15 if step % 2 else .2)   # the mallets (quarter notes only at level 1)
    if lv >= 4 and step in (3, 7): mallet(t + EIGHTH / 2, hz(key + tones[2], 130.81), .08)           # a pushed sixteenth
    if lv >= 6: mallet(t, hz(key + tones[ARP[step]], 261.63), .07, bright=.15)                       # doubled an octave up, in the close
    if lv >= 3 and step in (0, 4): kick(t, .3 if step == 0 else .22)
    if lv >= 2 and step % 2 == 1: tick(t, .04)
    if lv >= 5 and step % 2 == 0: tick(t, .022)
pad(S("k4") - .3, END, 12, .1)
for i in range(4): chime(END + i * .05, hz(12 + (0, 7, 12, 16)[i], 261.63), .16, 4.5)   # the last chord, left to ring

# ---- the motif, only in the silences
for p0, key, lv in PARTS[1:12]: motif(grid(p0 + .35), key, .22)                     # the title and each chapter card
for a, c in zip(LINES[:-1], LINES[1:]):
    gap = c["start"] - a["end"]
    if 1.6 <= gap < 4.4: t = grid(a["end"] + .2); motif(t, part(t)[0], .15) if t + 5.5 * EIGHTH < c["start"] - .1 else None
motif(grid(E("k6") + .6), 12, .22); motif(grid(E("k6") + .6) + BAR, 12, .22, up=5)

# ---- accents, at the same narration times as the shots
t = grid(Wd("a5", "heart"))                                                         # the heartbeat, on the grid, until the first breath
while t < S("a12"): b.tone(t, 58, .3, .34, 10, 44); b.tone(t + .17, 52, .25, .2, 12, 40); t += BEAT
b.riser(S("c1") - 1.6, Wd("c1", "walks"), 196, 392, .12); b.swell(S("a12") + .2, 1.0, .25)
for i, f in (("b7", 784), ("b8", 880), ("b9", 988), ("b10", 1175), ("c1", 1319)): chime(E(i) + .12, f, .2, 1.4)       # each milestone, after it is said
for i in ("d5", "f5", "g10", "g11", "h3", "h5"): chime(E(i) + .15, 1047, .16, 1.6); chime(E(i) + .15, 1568, .08, 1.6)   # each big number, after it is said
for p0, key, lv in PARTS[1:12]: b.impact(p0 + .05, .3)
b.impact(Wd("g3", "not") + .1, .35)                                                 # the stamp

# ---- under the voice: the whole bed down to 45% while a line is spoken, forward in the gaps
g = np.ones(b.n, np.float32)
for l in LINES: g[int(max(0, l["start"] - .12) * SR):int((l["end"] + .15) * SR)] = .45
w = np.hanning(int(.25 * SR)); w /= w.sum(); b.A *= np.convolve(g, w, "same").astype(np.float32)
b.save("music.wav")
