"""The soundtrack of a map story: a steady bed of plucked chords, and small sounds on what happens on the map.
story-forge mixes it under the narration. Nobody can hear it from the command line: play the film to judge it.

    from audio import Track, score
    from sfkit import DUR
    from video import m                       # the same film the pictures come from, so sound and picture cannot drift apart
    tr = Track(DUR)
    tr.bed(0, DUR, bpm=100, chords=["Am", "F", "C", "G"], style="sparse")
    score(tr, m)                              # a swish on every camera flight, a pop on every highlight and pin, a thud on big numbers
    tr.save("music.wav")
"""
import wave
import numpy as np

SR = 44100
_SEMI = {"C": 0, "C#": 1, "Db": 1, "D": 2, "D#": 3, "Eb": 3, "E": 4, "F": 5, "F#": 6, "Gb": 6, "G": 7, "G#": 8, "Ab": 8, "A": 9, "A#": 10, "Bb": 10, "B": 11}


def note(name):
    """The frequency of a note by name: note("A4") is 440, note("C4") middle C."""
    k = 2 if len(name) > 2 and name[1] in "#b" else 1
    return 261.626 * 2 ** ((_SEMI[name[:k]] + 12 * (int(name[k:]) - 4)) / 12)


def chord(name):
    """The three notes of a chord around middle C: chord("Am"), chord("F"), chord("G7") (sevenths get a fourth note)."""
    minor = "m" in name[1:] and "maj" not in name; root = name[:2] if len(name) > 1 and name[1] in "#b" else name[:1]; s = _SEMI[root]
    if s > 7: s -= 12                                                           # keep A and B chords under the others
    iv = [0, 3 if minor else 4, 7] + ([10] if name.endswith("7") else [])
    return [261.626 * 2 ** ((s + i) / 12) for i in iv]


class Track:
    def __init__(self, dur):
        self.dur = dur; self.A = np.zeros(int(SR * dur) + 1); self.rng = np.random.default_rng(3)

    def _put(self, t0, x):
        s = int(max(0.0, t0) * SR); e = min(len(self.A), s + len(x))
        if e > s: self.A[s:e] += x[:e - s]

    # ---- instruments ----
    def pluck(self, t, f, vol=.05, dec=7.0, dur=.9):
        """A soft plucked note (a ukulele or a marimba, more or less)."""
        tt = np.arange(int(SR * dur)) / SR; x = np.sin(2 * np.pi * f * tt) + .42 * np.sin(4 * np.pi * f * tt) * np.exp(-tt * 9) + .18 * np.sin(6 * np.pi * f * tt) * np.exp(-tt * 16)
        self._put(t, x * vol * np.exp(-tt * dec) * np.minimum(1, tt * 400))

    def bass(self, t, f, dur=.5, vol=.07):
        tt = np.arange(int(SR * dur)) / SR; x = np.sin(2 * np.pi * f * tt) + .25 * np.sin(4 * np.pi * f * tt)
        self._put(t, x * vol * np.exp(-tt * 3.5) * np.minimum(1, tt * 200) * np.minimum(1, (dur - tt) * 60))

    def shaker(self, t, vol=.012):
        n = int(SR * .06); x = np.diff(self.rng.standard_normal(n + 1)); self._put(t, x * vol * np.exp(-np.arange(n) / SR * 70))

    def tone(self, t, f0, f1, dur, vol=.05, dec=6.0):
        n = int(SR * dur); tt = np.arange(n) / SR; ph = 2 * np.pi * np.cumsum(np.linspace(f0, f1, n)) / SR
        self._put(t, np.sin(ph) * vol * np.exp(-tt * dec) * np.minimum(1, tt * 300))

    def _band(self, n, lo, hi):
        """Noise kept between two frequencies."""
        F = np.fft.rfft(self.rng.standard_normal(n)); fr = np.fft.rfftfreq(n, 1 / SR); F *= np.exp(-((np.log(np.maximum(fr, 1)) - np.log(np.sqrt(lo * hi))) / (np.log(hi / lo) / 2)) ** 2)
        x = np.fft.irfft(F, n); return x / (np.abs(x).max() + 1e-9)

    # ---- the bed ----
    def bed(self, a, b, bpm=96, chords=("C", "Am", "F", "G"), style="easy", vol=1.0):
        """Music from second a to b: each chord lasts a bar of four beats. style: "easy" (plucked up-and-down chords, bass on one and three),
        "bright" (the same an octave up with a shaker on every off-beat), "sparse" (one chord and one bass note a bar: thinking music)."""
        beat = 60.0 / bpm; t = a; k = 0; up = 2.0 if style == "bright" else 1.0
        while t < b - beat * .5:
            ch = chord(chords[(k // 8) % len(chords)]); s = k % 8                 # eight half-beats to a bar
            if style == "sparse":
                if s == 0:
                    self.bass(t, ch[0] / 4, beat * 3, .06 * vol)
                    for i, f in enumerate(ch): self.pluck(t + i * .05, f, .03 * vol, 3.5, 1.6)
                if s == 4: self.pluck(t, ch[1] * 2, .018 * vol, 5)
            else:
                if s in (0, 4): self.bass(t, ch[0] / (4 if s == 0 else 2.67 if len(ch) < 3 else 4), beat * 1.6, .06 * vol)
                pat = (0, None, 1, 2, None, 2, 1, None) if style == "easy" else (0, 2, 1, 2, 0, 2, 1, 2)
                i = pat[s]
                if i is not None: self.pluck(t, ch[i % len(ch)] * up, (.034 if s % 2 == 0 else .024) * vol)
                if s in (2, 6): self.shaker(t, .012 * vol)
                if style == "bright" and s % 2 == 1: self.shaker(t, .007 * vol)
            t += beat / 2; k += 1

    # ---- accents ----
    def scribble(self, a, b, vol=.012):
        """A marker moving on the board from a to b: a soft hiss that pulses with the strokes. Keep it quiet."""
        n = int(SR * (b - a))
        if n < 400: return
        tt = np.arange(n) / SR; x = self._band(n, 1800, 5200); r = self.rng.uniform(6.5, 9.5)
        env = (0.55 + 0.45 * np.sin(2 * np.pi * r * tt + self.rng.uniform(0, 6)) ** 2) * np.minimum(1, tt * 60) * np.minimum(1, (tt[-1] - tt) * 40)
        self._put(a, x * env * vol)

    def swish(self, t, dur=.9, vol=.03):
        """The eraser going across, or the camera sliding to a fresh board."""
        n = int(SR * dur); tt = np.arange(n) / SR; x = self._band(n, 300, 1600); self._put(t, x * vol * np.sin(np.pi * tt / dur) ** 1.5)

    def pop(self, t, vol=.035): self.tone(t, 620, 930, .09, vol, 18)

    def ding(self, t, vol=.04):
        for f, v in ((1568, 1.0), (2093, .5), (3136, .22)): self.tone(t, f, f, .9, vol * v, 5)

    def tada(self, t, vol=.04):
        for i, f in enumerate((523, 659, 784, 1047)): self.pluck(t + i * .09, f, vol, 5, 1.2)

    def thud(self, t, vol=.09): self.tone(t, 90, 45, .5, vol, 7); self._put(t, self._band(int(SR * .12), 80, 500) * vol * .5 * np.exp(-np.arange(int(SR * .12)) / SR * 30))

    def boing(self, t, vol=.04): self.tone(t, 240, 520, .28, vol, 6)

    def sad(self, t, vol=.04):
        for i, f in enumerate((392, 370, 349)): self.tone(t + i * .16, f, f * .97, .3, vol, 5)

    def save(self, path="music.wav"):
        A = self.A.copy(); f = np.ones_like(A); n = min(len(A), int(SR * 1.8)); f[-n:] = np.linspace(1, 0, n); A = np.clip(A * f, -1, 1)
        with wave.open(path, "wb") as w:
            w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((A * 30000).astype(np.int16).tobytes())


def score(tr, film, vol=1.0):
    """Put a sound on everything a MapFilm does: camera flights swish, highlights, pins and labels pop, paths swish, big numbers and titles thud."""
    last = {}
    for t, kind in film.cues():
        if t - last.get(kind, -9) < 0.18: continue                    # things landing together make one sound
        last[kind] = t
        if kind == "move": tr.swish(t, 1.0, .028 * vol)
        elif kind == "draw": tr.swish(t, .7, .02 * vol)
        elif kind == "hit": tr.thud(t, .07 * vol); tr.ding(t + .05, .02 * vol)
        else: tr.pop(t, .03 * vol)
