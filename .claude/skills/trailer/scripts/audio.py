"""A driving trailer beat with risers and hits, made from nothing but numpy. story-forge mixes the result under the voice by itself.

A story's film/music.py builds its soundtrack (see starter/music.py):
    from audio import Track
    from trailer import Beats
    from sfkit import DUR, line
    B = Beats(128)                               # the same grid video.py cuts on
    tr = Track(DUR)
    tr.groove(B, B.t(0), B.t(32), drums="k.h.s.h.k.khs.h.", bass=[55, 55, 65, 49], stab=[220, 262, 330])   # one call per section
    tr.riser(B.t(28), B.t(32)); tr.hit(B.t(32))  # wind up into a cut, land on it
    tr.whoosh(B.t(16)); tr.tick(3.2)             # a whip cut; a small click (typing, a counter)
    tr.save("music.wav")                         # into the working folder, where story-forge looks for it

Drum patterns are strings, one character per sixteenth note: k kick, s snare, c clap, h closed hat, o open hat, . rest; upper case is louder.
Two drums on one step: write a second pattern and pass a list. Nobody can hear the result from the command line: play the film to judge it.
"""
import wave
import numpy as np

SR = 44100


def _env(n, attack=.004, decay=6.0):
    t = np.arange(n) / SR
    return np.minimum(1, t / max(attack, 1e-4)) * np.exp(-t * decay)


class Track:
    def __init__(self, dur):
        self.dur = dur; self.A = np.zeros(int(SR * dur) + SR); self.rng = np.random.default_rng(7); self.kicks = []

    def add(self, t0, x):
        s = int(max(0, t0) * SR); e = min(len(self.A), s + len(x))
        if e > s: self.A[s:e] += x[:e - s]

    # ---- drums ----
    def kick(self, t, vol=.5):
        n = int(SR * .32); tt = np.arange(n) / SR; f = 46 + 110 * np.exp(-tt * 34); ph = 2 * np.pi * np.cumsum(f) / SR
        self.add(t, (np.sin(ph) * np.exp(-tt * 11) + .25 * self.rng.standard_normal(n) * np.exp(-tt * 190)) * vol); self.kicks.append(t)

    def snare(self, t, vol=.28):
        n = int(SR * .2); tt = np.arange(n) / SR; nz = self.rng.standard_normal(n); nz = nz - np.concatenate(([0], nz[:-1])) * .6
        self.add(t, (nz * np.exp(-tt * 24) * .7 + np.sin(2 * np.pi * 190 * tt) * np.exp(-tt * 30) * .6) * vol)

    def clap(self, t, vol=.24):
        for k, d in enumerate((0, .011, .023)):
            n = int(SR * .14); tt = np.arange(n) / SR; nz = self.rng.standard_normal(n); nz = nz - np.concatenate(([0], nz[:-1])) * .85
            self.add(t + d, nz * np.exp(-tt * (60 if k < 2 else 22)) * vol)

    def hat(self, t, vol=.07, open=False):
        n = int(SR * (.22 if open else .05)); tt = np.arange(n) / SR; nz = self.rng.standard_normal(n); nz = nz - np.concatenate(([0], nz[:-1])) * .95
        self.add(t, nz * np.exp(-tt * (16 if open else 85)) * vol)

    # ---- notes ----
    def note(self, t, f, dur, vol=.1, wave_="saw", decay=3.0, attack=.004, glide=None):
        n = int(SR * dur); ff = np.linspace(f, glide or f, n); ph = np.cumsum(ff) / SR
        if wave_ == "sin": x = np.sin(2 * np.pi * ph)
        elif wave_ == "sq": x = np.sign(np.sin(2 * np.pi * ph)) * .6
        elif wave_ == "tri": x = 2 * np.abs(2 * (ph % 1) - 1) - 1
        else:                                             # a soft saw: the first eight harmonics
            x = sum(np.sin(2 * np.pi * ph * k) / k for k in range(1, 9)) * .55
        self.add(t, x * _env(n, attack, decay) * vol)

    def bass(self, t, f, dur, vol=.2):
        self.note(t, f, dur, vol * .7, "saw", 5); self.note(t, f / 2, dur, vol, "sin", 4)

    def stab(self, t, freqs, dur=.22, vol=.07):
        for f in freqs: self.note(t, f, dur, vol, "saw", 12); self.note(t, f * 1.005, dur, vol * .7, "saw", 12)

    def pad(self, a, b, freqs, vol=.035):
        n = int(SR * (b - a)); tt = np.arange(n) / SR; x = np.zeros(n)
        for f in freqs:
            for det in (.997, 1.003): x += np.sin(2 * np.pi * f * det * tt) + .4 * np.sin(4 * np.pi * f * det * tt)
        fade = np.minimum(1, np.minimum(tt / .5, (tt[-1] - tt) / .5)) if n else 1
        self.add(a, x * fade * vol / max(1, len(freqs)))

    # ---- trailer effects ----
    def riser(self, a, b, vol=.16, f0=180, f1=1400):
        """Noise and a tone sweeping up from a to b: wind up into a cut."""
        n = int(SR * (b - a)); tt = np.arange(n) / SR; p = tt / max(b - a, .01); nz = self.rng.standard_normal(n)
        y = np.zeros(n); acc = 0.0; alpha = .02 + .6 * p ** 2          # a low-pass that opens as it rises
        for i in range(n): acc += alpha[i] * (nz[i] - acc); y[i] = acc
        ph = 2 * np.pi * np.cumsum(f0 * (f1 / f0) ** p) / SR
        self.add(a, (y * 1.6 + np.sin(ph) * .35 + np.sin(ph * 1.5) * .15) * p ** 2 * vol)

    def hit(self, t, vol=.6, tail=1.6):
        """The landing: a sub drop, a crack of noise and a long tail."""
        n = int(SR * tail); tt = np.arange(n) / SR; f = 38 + 90 * np.exp(-tt * 9); ph = 2 * np.pi * np.cumsum(f) / SR
        nz = self.rng.standard_normal(n)
        self.add(t, (np.sin(ph) * np.exp(-tt * 3.2) + nz * np.exp(-tt * 30) * .5 + nz * np.exp(-tt * 4) * .06) * vol); self.kicks.append(t)

    def whoosh(self, t, dur=.3, vol=.12):
        """Air passing: centred on t, for a whip cut."""
        n = int(SR * dur); tt = np.arange(n) / SR; p = tt / dur; nz = self.rng.standard_normal(n); y = np.zeros(n); acc = 0.0
        alpha = .05 + .5 * np.sin(np.pi * p) ** 2
        for i in range(n): acc += alpha[i] * (nz[i] - acc); y[i] = acc
        self.add(t - dur / 2, y * np.sin(np.pi * p) ** 2 * vol * 2)

    def tick(self, t, vol=.05, f=2100):
        n = int(SR * .03); tt = np.arange(n) / SR
        self.add(t, (np.sin(2 * np.pi * f * tt) + self.rng.standard_normal(n) * .5) * np.exp(-tt * 160) * vol)

    def pop(self, t, vol=.07, f=660):
        self.note(t, f, .12, vol, "sin", 22, glide=f * 1.6)

    def reverse(self, t, dur=.6, vol=.12):
        """A swell that ends on t: a reversed cymbal."""
        n = int(SR * dur); tt = np.arange(n) / SR; nz = self.rng.standard_normal(n); nz = nz - np.concatenate(([0], nz[:-1])) * .8
        self.add(t - dur, nz * (tt / dur) ** 3 * vol)

    # ---- a whole section ----
    def groove(self, B, a, b, drums="k.h.s.h.k.h.s.h.", bass=None, bass_pat="x.x.x.x.x.x.x.x.", stab=None, stab_pat="..x...x...x..x..", vol=1.0):
        """Play from a to b on the grid B (a Beats). `drums`: a pattern or a list of patterns, one character per sixteenth.
        `bass`: one note (Hz) per bar, played where bass_pat has an x. `stab`: a chord (list of Hz) or one chord per bar, on stab_pat."""
        st = B.beat / 4; k0 = round((a - B.start) / st); k1 = round((b - B.start) / st); pats = [drums] if isinstance(drums, str) else list(drums)
        for k in range(k0, k1):
            t = B.start + k * st; i = k % 16; bar = k // 16
            for p in pats:
                ch = p[k % len(p)]; loud = 1.25 if ch.isupper() else 1.0; ch = ch.lower()
                if ch == "k": self.kick(t, .5 * vol * loud)
                elif ch == "s": self.snare(t, .28 * vol * loud)
                elif ch == "c": self.clap(t, .24 * vol * loud)
                elif ch == "h": self.hat(t, .07 * vol * loud)
                elif ch == "o": self.hat(t, .07 * vol * loud, open=True)
            if bass and bass_pat[i % len(bass_pat)] == "x": self.bass(t, bass[bar % len(bass)], st * 1.7, .2 * vol)
            if stab and stab_pat[i % len(stab_pat)] == "x":
                ch = stab[bar % len(stab)] if isinstance(stab[0], (list, tuple)) else stab
                self.stab(t, ch, st * 1.8, .07 * vol)

    def save(self, path="music.wav", duck=.35, fade=1.5):
        """Write the track. `duck` dips everything else under each kick and hit (the pumping of dance music); `fade` is the fade-out, seconds."""
        A = self.A[:int(SR * self.dur)].copy()
        if duck and self.kicks:                                 # the drums were added to A too, so the dip is short and shallow
            g = np.ones_like(A); n = int(SR * .16); curve = 1 - duck * np.exp(-np.arange(n) / SR * 22)
            for t in self.kicks:
                s = int(t * SR) + int(SR * .03); e = min(len(A), s + n)
                if e > s: g[s:e] = np.minimum(g[s:e], curve[:e - s])
            A *= g
        A = np.tanh(A * 1.3) / 1.3                              # a soft ceiling, so hits do not clip
        if fade: k = int(SR * fade); A[-k:] *= np.linspace(1, 0, k)
        with wave.open(path, "wb") as w:
            w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(A, -1, 1) * 30000).astype(np.int16).tobytes())
