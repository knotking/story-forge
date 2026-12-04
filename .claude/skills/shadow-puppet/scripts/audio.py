"""A small puppet-theatre band: plucked strings, a thumb piano, a breathy flute, a frame drum, a shaker, a gong, wind.
story-forge mixes the result under the narration by itself.

A story's film/music.py builds its music (see starter/music.py):
    from audio import Track, note, scale
    from sfkit import DUR, line, word
    tr = Track(DUR)
    P = scale("A3", "minor_pent", 2)                       # two octaves of notes to pick from, by number
    tr.pattern(0, line(3), bpm=84, mel=[P[5], 0, P[7], P[5], P[4], 0, P[2], 0], bass=[P[0] / 2, P[3] / 2], drum="d..t..d.")
    tr.gong(line(3))                                       # a turn in the story
    tr.shimmer(word("stars"), 1.5)                         # a wonder
    tr.save("music.wav")                                   # into the working folder, where story-forge looks for it

Times are seconds and come from the narration (line(), word()), never typed in. Nobody can hear the result from the command line.
"""
import wave
import numpy as np

SR = 44100
_SEMI = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}
SCALES = {"minor_pent": (0, 3, 5, 7, 10), "major_pent": (0, 2, 4, 7, 9), "minor": (0, 2, 3, 5, 7, 8, 10), "major": (0, 2, 4, 5, 7, 9, 11),
          "dorian": (0, 2, 3, 5, 7, 9, 10), "hirajoshi": (0, 2, 3, 7, 8), "pelog": (0, 1, 3, 7, 8), "hijaz": (0, 1, 4, 5, 7, 8, 10)}


def note(name):
    """The pitch of a note name in Hz: "A3", "C#4", "Bb2"."""
    n = _SEMI[name[0].upper()] + name.count("#") - name[1:].count("b"); octave = int(name.lstrip("ABCDEFGabcdefg#b"))
    return 440.0 * 2 ** ((n - 9) / 12 + octave - 4)


def scale(root="A3", kind="minor_pent", octaves=2):
    """The notes of a scale going up from root, as a list of Hz: pick tunes from it by number."""
    f0 = note(root) if isinstance(root, str) else root; st = SCALES[kind]
    return [f0 * 2 ** (o + s / 12) for o in range(octaves) for s in st] + [f0 * 2 ** octaves]


class Track:
    def __init__(self, dur):
        self.dur = dur; self.A = np.zeros(int(SR * (dur + .5))); self.rng = np.random.default_rng(1)

    def _put(self, t0, x):
        s = int(max(0, t0) * SR); e = min(len(self.A), s + len(x))
        if e > s: self.A[s:e] += x[:e - s]

    def _noise(self, n, lo, hi):
        """n samples of noise kept between lo and hi Hz."""
        X = np.fft.rfft(self.rng.standard_normal(n)); f = np.fft.rfftfreq(n, 1 / SR); X[(f < lo) | (f > hi)] = 0
        x = np.fft.irfft(X, n); return x / (np.abs(x).max() + 1e-9)

    # -- instruments --
    def pluck(self, t, f, vol=.1, dur=2.4, bright=1.0):
        """A plucked string (a harp, a kora, a lute): bright at the start, the high part dying first."""
        n = int(SR * dur); tt = np.arange(n) / SR; x = np.zeros(n)
        for k in range(1, 9):
            if f * k > 9000: break
            x += np.sin(2 * np.pi * f * k * (1 + .0006 * k * k) * tt + k) * np.exp(-tt * (1.5 + k * 1.3 / bright)) / k ** (1.25 / bright)
        self._put(t, x * vol * np.minimum(1, tt * 400))

    def thumb(self, t, f, vol=.1, dur=1.6):
        """A thumb piano tine: a soft round note with a quick metallic tick on top."""
        n = int(SR * dur); tt = np.arange(n) / SR
        x = np.sin(2 * np.pi * f * tt) * np.exp(-tt * 3.2) + .3 * np.sin(2 * np.pi * f * 5.4 * tt) * np.exp(-tt * 26) + .12 * np.sin(2 * np.pi * f * 2 * tt) * np.exp(-tt * 6)
        self._put(t, x * vol * np.minimum(1, tt * 600))

    def flute(self, t, f, dur=1.2, vol=.07, bend=0.0):
        """A breathy bamboo flute note, with a slow waver. bend slides the pitch by that many semitones over the note."""
        n = int(SR * dur); tt = np.arange(n) / SR; ff = f * 2 ** (bend * tt / dur / 12) * (1 + .006 * np.sin(2 * np.pi * 5.2 * tt) * np.minimum(1, tt * 3))
        ph = 2 * np.pi * np.cumsum(ff) / SR; env = np.minimum(1, tt * 9) * np.minimum(1, (dur - tt) * 5)
        self._put(t, (np.sin(ph) + .22 * np.sin(2 * ph) + .08 * np.sin(3 * ph) + .22 * self._noise(n, f * 1.5, f * 5)) * env * vol)

    def drum(self, t, vol=.14, f=78):
        """A frame drum's deep stroke."""
        n = int(SR * .7); tt = np.arange(n) / SR; ph = 2 * np.pi * np.cumsum(f * (1 + .7 * np.exp(-tt * 28))) / SR
        self._put(t, (np.sin(ph) * np.exp(-tt * 7.5) + .25 * self._noise(n, 200, 1800) * np.exp(-tt * 60)) * vol)

    def tak(self, t, vol=.06):
        """The drum's edge: a short dry tap."""
        n = int(SR * .18); tt = np.arange(n) / SR
        self._put(t, (self._noise(n, 700, 4200) * np.exp(-tt * 55) + .5 * np.sin(2 * np.pi * 310 * tt) * np.exp(-tt * 40)) * vol)

    def shaker(self, t, vol=.03):
        n = int(SR * .12); tt = np.arange(n) / SR; self._put(t, self._noise(n, 4500, 11000) * np.minimum(1, tt * 120) * np.exp(-tt * 38) * vol)

    def gong(self, t, f=98, vol=.12, dur=7.0):
        """A gong: a deep bloom of ringing metal that takes seconds to fade. For a turn in the story, an opening, an ending."""
        n = int(SR * dur); tt = np.arange(n) / SR; x = np.zeros(n)
        for k, (m, a, d) in enumerate(((1, 1, .55), (1.48, .6, .7), (2.01, .5, .9), (2.74, .36, 1.2), (3.76, .26, 1.7), (4.07, .2, 2.0), (5.33, .12, 2.6), (6.8, .07, 3.4))):
            x += a * np.sin(2 * np.pi * f * m * tt * (1 + .0015 * np.sin(2 * np.pi * (.4 + k * .13) * tt)) + k) * np.exp(-tt * d) * (1 - np.exp(-tt * (30 - k * 3)))
        self._put(t, x * vol * .5)

    def bell(self, t, f=880, vol=.05, dur=2.6):
        """A small bright bell or chime."""
        n = int(SR * dur); tt = np.arange(n) / SR
        self._put(t, sum(a * np.sin(2 * np.pi * f * m * tt) * np.exp(-tt * d) for m, a, d in ((1, 1, 2.2), (2.76, .45, 3.6), (5.4, .22, 6), (8.9, .1, 9))) * vol * np.minimum(1, tt * 500))

    def drone(self, a, b, f=55, vol=.05):
        """A low held note with its fifth, breathing slowly: the floor under a night scene."""
        n = int(SR * max(.1, b - a)); tt = np.arange(n) / SR; env = np.minimum(1, tt / 1.5) * np.minimum(1, (b - a - tt) / 1.5)
        x = np.sin(2 * np.pi * f * tt) + .5 * np.sin(2 * np.pi * f * 1.5 * tt + 1) + .3 * np.sin(2 * np.pi * f * 2.005 * tt) + .12 * np.sin(2 * np.pi * f * 3.01 * tt)
        self._put(a, x * env * vol * (.8 + .2 * np.sin(2 * np.pi * .13 * tt)))

    def wind(self, a, b, vol=.05, lo=250, hi=1400):
        """Wind rising and falling between a and b."""
        n = int(SR * max(.1, b - a)); tt = np.arange(n) / SR
        self._put(a, self._noise(n, lo, hi) * np.sin(np.pi * tt / (b - a)) ** 1.5 * (.7 + .3 * np.sin(2 * np.pi * .7 * tt)) * vol)

    def shimmer(self, t, dur=1.5, vol=.04, notes=None, up=True):
        """A run of small high notes: something magic, something scattering."""
        notes = notes or scale("A5", "major_pent", 2); k = max(3, int(dur * 9))
        for i in range(k):
            f = notes[(i if up else k - 1 - i) * 2 % len(notes)]; self.thumb(t + dur * i / k + self.rng.random() * .03, f, vol * (.6 + .4 * self.rng.random()), 1.2)

    def crash(self, t, vol=.12):
        """Something breaking: a clay pot, a branch."""
        n = int(SR * .9); tt = np.arange(n) / SR; self._put(t, self._noise(n, 500, 7000) * np.exp(-tt * 9) * vol)
        for i in range(7): self.thumb(t + .03 + self.rng.random() * .35, 900 + self.rng.random() * 2600, vol * .35, .5)

    def thud(self, t, vol=.14): self.drum(t, vol, 52)

    def pattern(self, a, b, bpm=84, mel=(), bass=(), drum="", voice="pluck", vm=.07, vb=.08, vd=.1, swing=0.0, fade=1.2):
        """Play from second a to b in steps of half a beat. mel: a tune as Hz, one per step, 0 for a rest (it repeats).
        bass: one low note for every 8 steps. drum: one letter per step: d deep stroke, t edge tap, s shaker, . nothing.
        voice: pluck, thumb or flute for the tune. swing delays every second step (0 to .3). The pattern fades in and out over `fade`."""
        st = 60.0 / bpm / 2; k = 0; t = a; play = {"pluck": self.pluck, "thumb": self.thumb}.get(voice)
        while t < b - st * .5:
            tt = t + (st * swing if k % 2 else 0) + (self.rng.random() - .5) * .012; g = min(1.0, (t - a) / fade + .35, (b - t) / fade + .2) * (.82 + .18 * self.rng.random())
            m = mel[k % len(mel)] if mel else 0
            if m:
                if play: play(tt, m, vm * g)
                else: self.flute(tt, m, st * 1.9, vm * g)
            if bass and k % 8 == 0: self.pluck(tt, bass[(k // 8) % len(bass)], vb * g, 3.2, .7)
            c = drum[k % len(drum)] if drum else "."
            if c == "d": self.drum(tt, vd * g)
            elif c == "t": self.tak(tt, vd * .5 * g)
            elif c == "s": self.shaker(tt, vd * .3 * g)
            t += st; k += 1

    def save(self, path="music.wav", room=.22):
        """Write the track. room: how much of the theatre's echo to add (0 for none)."""
        A = self.A
        if room > 0:
            n = int(SR * 1.6); tt = np.arange(n) / SR; ir = np.random.default_rng(5).standard_normal(n) * np.exp(-tt * 4.2); ir[:int(SR * .012)] = 0
            N = 1 << int(np.ceil(np.log2(len(A) + n))); wet = np.fft.irfft(np.fft.rfft(A, N) * np.fft.rfft(ir, N), N)[:len(A)]
            A = A + wet * room / (np.sqrt((ir ** 2).sum()) + 1e-9) * 1.4
        A = A[:int(SR * self.dur)].copy(); f = np.ones_like(A); k = min(len(A), SR * 2); f[-k:] = np.linspace(1, 0, k); A = np.tanh(A * f * 1.6) / 1.6 * 1.25
        with wave.open(path, "wb") as w:
            w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(A, -1, 1) * 30000).astype(np.int16).tobytes())
