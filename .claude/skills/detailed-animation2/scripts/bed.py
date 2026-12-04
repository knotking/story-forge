"""The sound bed of a life story: dark ambient drones that change with the chapters, and small effects. numpy only.
story-forge mixes the result under the narration by itself (voice at 1.5, bed at 0.5), so keep the bed low and let the effects speak.

A story's film/music.py (see starter/music.py):
    from bed import Bed
    from sfkit import DUR, line, word
    b = Bed(DUR)
    b.drone(0, line(3), root=55, mood="dark")            # one drone per chapter; they cross-fade where they meet
    b.drone(line(3), DUR, root=65.4, mood="warm")
    b.thunder(word("lightning"))                         # effects at the same line() and word() times as the shots
    b.save("music.wav")                                  # into the working folder, where story-forge looks for it

  drone(a, b, root=55, mood="dark", vol=.5, fade=1.5)    moods: dark, warm, tense, hope, cold, sad, wonder (MOODS: the chord over the root,
                                                         how much air and shimmer). root is the lowest note in Hz (55 = A1, 65.4 = C2, 73.4 = D2)
  pulse(a, b, bpm=60, root=55, vol=.3)                   a soft low heartbeat under a tense stretch
  thunder(t, vol=.9)      a crack and a long low roll            crackle(a, b, vol=.5)     fire: pops over a low roar
  impact(t, vol=.9)       a deep hit (a slam, a cut to black)    door(t, vol=.6)           a wooden knock and latch
  hum(a, b, hz=60, vol=.25)  mains or machine hum                zap(t, vol=.6, dur=.35)   an electric discharge
  tick(a, b, rate=1, vol=.25) a clock                            rain(a, b, vol=.3)   wind(a, b, vol=.3)   water(a, b, vol=.4) (a river, falls)
  bell(t, hz=440, vol=.4, dur=3)  a soft struck tone             swell(t, dur=2, vol=.5)   a rising breath of noise into a moment
  riser(a, b, f0=110, f1=220, vol=.3)  a slow glide upward       tone(t, hz, dur, vol, decay)   noise(t, dur, vol, lo, hi, decay)   the raw pieces
  save(path="music.wav")  fades the last two seconds, keeps the peaks under full scale, writes 16-bit mono 44.1 kHz
Everything is seeded: the same script gives the same sound. Nobody can hear it from the command line; say so.
"""
import wave
import numpy as np

SR = 44100
MOODS = {  # ratios over the root, how much filtered air, shimmer (slow beating between detuned partials), brightness of the top
    "dark": dict(chord=(1, 1.5, 2, 2.378), air=.25, shimmer=.25, top=.12),          # root, fifth, octave, minor third above
    "warm": dict(chord=(1, 1.5, 2, 2.52, 3), air=.12, shimmer=.2, top=.25),         # a major chord
    "tense": dict(chord=(1, 1.414, 2, 2.12), air=.35, shimmer=.6, top=.2),          # a tritone and a rub
    "hope": dict(chord=(1, 1.5, 2.25, 2.52, 3.36), air=.1, shimmer=.2, top=.4),     # major with a ninth
    "cold": dict(chord=(1, 1.5, 2, 3), air=.45, shimmer=.15, top=.3),               # open fifths and wind
    "sad": dict(chord=(1, 1.5, 2, 2.378, 3.56), air=.15, shimmer=.2, top=.22),      # minor with a seventh
    "wonder": dict(chord=(1, 1.5, 2, 2.52, 3.78), air=.15, shimmer=.35, top=.45)}   # major seventh, glassy


class Bed:
    def __init__(self, dur, seed=1):
        self.dur = float(dur); self.n = int(SR * dur) + 1; self.A = np.zeros(self.n, np.float32); self.rng = np.random.default_rng(seed)

    # ---- the raw pieces
    def _add(self, t0, x):
        s = int(max(0.0, t0) * SR); e = min(self.n, s + len(x))
        if e > s: self.A[s:e] += x[:e - s].astype(np.float32)

    def _noise(self, n, lo=20, hi=8000):
        """Noise kept between lo and hi Hz (shaped in the frequency domain)."""
        n = max(8, int(n)); X = np.fft.rfft(self.rng.standard_normal(n)); f = np.fft.rfftfreq(n, 1 / SR)
        X *= (1 / (1 + (lo / np.maximum(f, 1e-3)) ** 4)) * (1 / (1 + (f / hi) ** 4)); x = np.fft.irfft(X, n); return x / (np.abs(x).max() + 1e-9)

    @staticmethod
    def _env(n, attack, release):
        e = np.ones(n); a = min(n // 2, int(attack * SR)); r = min(n // 2, int(release * SR))
        if a: e[:a] = np.sin(np.linspace(0, np.pi / 2, a)) ** 2
        if r: e[-r:] = np.cos(np.linspace(0, np.pi / 2, r)) ** 2
        return e

    def tone(self, t, hz, dur=1.0, vol=.3, decay=3.0, hz1=None):
        n = int(dur * SR); tt = np.arange(n) / SR; f = np.linspace(hz, hz1 if hz1 else hz, n)
        self._add(t, np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * decay) * self._env(n, .004, .02) * vol)

    def noise(self, t, dur=1.0, vol=.3, lo=200, hi=4000, decay=4.0):
        n = int(dur * SR); self._add(t, self._noise(n, lo, hi) * np.exp(-np.arange(n) / SR * decay) * self._env(n, .003, .03) * vol)

    # ---- drones
    def drone(self, a, b, root=55.0, mood="dark", vol=.5, fade=1.5):
        """A sustained pad from a to b seconds. Drones that meet cross-fade over `fade` seconds (each one starts early and ends late by half of it)."""
        m = MOODS[mood]; a = max(0.0, a - fade / 2); b = min(self.dur, b + fade / 2); n = int((b - a) * SR)
        if n < SR // 4: return
        tt = np.arange(n) / SR; x = np.zeros(n)
        for i, r in enumerate(m["chord"]):
            amp = (1.0 if i == 0 else .55 / (1 + i * .35)) * (m["top"] * 2 if r > 2.1 else 1)
            for det in (-.9, 0, .9):                                                # three detuned voices beat slowly against each other
                f = root * r * (1 + det * .0035 * (1 + m["shimmer"])); ph = self.rng.random() * 6.28
                lfo = 1 + .28 * np.sin(2 * np.pi * (.05 + .04 * self.rng.random()) * tt + self.rng.random() * 6.28)
                x += amp / 3 * lfo * (np.sin(2 * np.pi * f * tt + ph) + .22 * np.sin(4 * np.pi * f * tt + ph * 1.7))
        x += .5 * np.sin(2 * np.pi * root / 2 * tt) * (1 + .2 * np.sin(2 * np.pi * .07 * tt))                # a sub an octave down
        if m["air"]: x += self._noise(n, root * 3, root * 14) * m["air"] * (1 + .5 * np.sin(2 * np.pi * .09 * tt + 1))
        self._add(a, x / 2.6 * vol * .5 * self._env(n, fade, fade))

    def pulse(self, a, b, bpm=60, root=55.0, vol=.3):
        t = a
        while t < b - .2:
            self.tone(t, root * 1.02, .5, vol, 7, root * .8); self.tone(t + .19, root * .98, .4, vol * .6, 9, root * .78); t += 60 / bpm

    def riser(self, a, b, f0=110.0, f1=220.0, vol=.3):
        n = int((b - a) * SR); f = np.geomspace(f0, f1, n); ph = 2 * np.pi * np.cumsum(f) / SR
        self._add(a, (np.sin(ph) + .4 * np.sin(1.5 * ph) + .25 * np.sin(2.01 * ph)) / 1.65 * np.linspace(0, 1, n) ** 2 * self._env(n, .1, .12) * vol * .5)

    # ---- effects
    def thunder(self, t, vol=.9):
        n = int(5.5 * SR); tt = np.arange(n) / SR
        roll = self._noise(n, 25, 160) * np.exp(-tt * .75) * (1 + .7 * np.sin(2 * np.pi * (2.2 + self.rng.random()) * tt) * np.exp(-tt * .6))
        self._add(t, roll * vol * .85); self.noise(t, .5, vol * .6, 300, 5000, 9); self.noise(t + .06, .25, vol * .5, 1200, 7000, 18); self.tone(t, 48, 2.5, vol * .5, 1.6, 30)

    def crackle(self, a, b, vol=.5):
        n = int((b - a) * SR)
        if n < 100: return
        tt = np.arange(n) / SR; x = self._noise(n, 60, 700) * .3 * (1 + .4 * np.sin(2 * np.pi * .7 * tt))                # the roar
        for _ in range(int((b - a) * 14)):
            i = int(self.rng.random() * (n - 900)); L = int(60 + self.rng.random() * 700); k = self.rng.standard_normal(L) * np.exp(-np.arange(L) / (L * .22)); x[i:i + L] += k * (.25 + self.rng.random() * .75)
        self._add(a, x * vol * .5 * self._env(n, .5, 1.0))

    def impact(self, t, vol=.9):
        self.tone(t, 82, 1.6, vol * .9, 2.6, 34); self.noise(t, .35, vol * .5, 60, 900, 12); self.noise(t, .08, vol * .4, 800, 5000, 40)

    def door(self, t, vol=.6):
        self.tone(t, 140, .25, vol, 16, 90); self.noise(t, .12, vol * .7, 200, 1800, 30); self.noise(t + .16, .05, vol * .4, 1500, 5000, 60)

    def hum(self, a, b, hz=60.0, vol=.25):
        n = int((b - a) * SR)
        if n < 100: return
        tt = np.arange(n) / SR; x = np.sin(2 * np.pi * hz * tt) + .5 * np.sin(2 * np.pi * 2 * hz * tt + .4) + .28 * np.sin(2 * np.pi * 3 * hz * tt + 1.1) + .1 * np.sin(2 * np.pi * 5 * hz * tt)
        self._add(a, x / 1.9 * (1 + .06 * np.sin(2 * np.pi * 3.1 * tt)) * vol * .5 * self._env(n, .4, .6))

    def zap(self, t, vol=.6, dur=.35):
        n = int(dur * SR); tt = np.arange(n) / SR; buzz = np.sign(np.sin(2 * np.pi * 110 * tt + 3 * np.sin(2 * np.pi * 37 * tt)))
        gate = (self.rng.random(n // 220 + 1).repeat(220)[:n] > .35)
        self._add(t, (buzz * .35 + self._noise(n, 1500, 9000) * .9) * gate * np.exp(-tt * (3.5 / dur)) * vol * .6); self.noise(t, .03, vol * .7, 2000, 9000, 90)

    def tick(self, a, b, rate=1.0, vol=.25):
        t = a; k = 0
        while t < b: self.noise(t, .03, vol, 1800 if k % 2 else 2600, 7000, 160); self.tone(t, 1900 if k % 2 else 2300, .03, vol * .4, 120); t += 1 / rate; k += 1

    def rain(self, a, b, vol=.3):
        n = int((b - a) * SR)
        if n > 100: self._add(a, self._noise(n, 1200, 9000) * vol * .35 * self._env(n, 1.0, 1.2))

    def wind(self, a, b, vol=.3):
        n = int((b - a) * SR)
        if n < 100: return
        tt = np.arange(n) / SR; g = .55 + .45 * np.sin(2 * np.pi * .13 * tt + 1) * np.sin(2 * np.pi * .041 * tt)
        self._add(a, self._noise(n, 150, 900) * g * vol * .6 * self._env(n, 1.2, 1.5))

    def water(self, a, b, vol=.4):
        n = int((b - a) * SR)
        if n > 100: tt = np.arange(n) / SR; self._add(a, (self._noise(n, 80, 2400) * (1 + .15 * np.sin(2 * np.pi * .3 * tt)) + self._noise(n, 30, 120) * .8) * vol * .4 * self._env(n, 1.0, 1.2))

    def bell(self, t, hz=440.0, vol=.4, dur=3.0):
        for r, a_, d in ((1, 1, 1.6), (2.01, .5, 2.4), (2.76, .3, 3.2), (5.4, .12, 5)): self.tone(t, hz * r, dur, vol * a_ * .5, d)

    def swell(self, t, dur=2.0, vol=.5):
        n = int(dur * SR); self._add(t - dur, self._noise(n, 300, 6000) * np.linspace(0, 1, n) ** 3 * vol * .4)

    def save(self, path="music.wav"):
        A = self.A.astype(np.float64); f = np.ones_like(A); k = min(len(A), SR * 2); f[-k:] = np.linspace(1, 0, k); A *= f
        A = np.tanh(A * 1.15) / np.tanh(1.15)                                       # soft limit instead of clipping
        peak = np.abs(A).max()
        if peak > .98: A *= .98 / peak
        with wave.open(path, "wb") as w:
            w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((A * 32000).astype(np.int16).tobytes())
        return path
