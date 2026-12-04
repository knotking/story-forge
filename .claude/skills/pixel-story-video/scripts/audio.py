"""Chiptune soundtrack + SFX helpers. story-forge mixes the result under the narration by itself.

A story's film/music.py builds its music (see starter/music.py and examples/*_audio.py):
    from audio import Track
    from sfkit import DUR, line, word
    tr = Track(DUR)
    tr.loop(0, 23.7, bpm=92, mel=[440,0,523,440,392,0,349,392], bass=[73,73,65,58], drum=.04)   # one loop per mood section
    for t in label_times: tr.pop(t)            # tiny blip on every tag / caption
    tr.thud(32.1)                              # impacts
    tr.save("music.wav")                       # into the working folder, where story-forge looks for it
"""
import sys, wave
import numpy as np

SR = 44100
class Track:
    def __init__(self, dur):
        self.dur = dur; self.A = np.zeros(int(SR * dur)); self.rng = np.random.default_rng(1)
    def tone(self, t0, f0, f1, dur, vol=.1, w="sq", dec=6):
        n = int(SR * dur); tt = np.arange(n) / SR; f = np.linspace(f0, f1, n); ph = 2 * np.pi * np.cumsum(f) / SR
        x = {"sq": np.sign(np.sin(ph)) * .6, "sin": np.sin(ph), "tri": 2 * np.abs(2 * (ph / (2 * np.pi) % 1) - 1) - 1}[w]
        s = int(t0 * SR); e = min(len(self.A), s + n)
        if e > s: self.A[s:e] += (x * vol * np.exp(-tt * dec))[:e - s]
    def noise(self, t0, dur, vol, dec=8):
        n = int(SR * dur); s = int(t0 * SR); e = min(len(self.A), s + n)
        if e > s: self.A[s:e] += (self.rng.standard_normal(n) * vol * np.exp(-np.arange(n) / SR * dec))[:e - s]
    def loop(self, a, b, bpm, mel, bass, vm=.02, vb=.04, w="sq", drum=0):
        st = 60 / bpm / 2; t = a; k = 0
        while t < b - .1:
            m = mel[k % len(mel)]
            if m: self.tone(t, m, m, st * .9, vm, w, 8)
            if k % 2 == 0: bb = bass[(k // 8) % len(bass)]; self.tone(t, bb, bb, st * 1.8, vb, "tri", 3)
            if drum and k % 4 == 0: self.noise(t, .07, drum, 40)
            t += st; k += 1
    def pop(self, t): self.tone(t, 880, 1320, .1, .04)
    def thud(self, t): self.tone(t, 80, 40, 1.0, .12, "sin", 3)
    def save(self, path="music.wav"):
        A = self.A.copy(); f = np.ones_like(A); f[-SR * 2:] = np.linspace(1, 0, SR * 2); A = np.clip(A * f, -1, 1)
        with wave.open(path, "wb") as w:
            w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((A * 30000).astype(np.int16).tobytes())
