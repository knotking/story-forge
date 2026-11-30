"""Music and sound effects. Engines:

  music:  "synth" - a built-in offline synthesizer (styles: music_box, calm, adventure, playful, lullaby,
                    suspense, epic, sad, rap)
          "file"  - use an existing audio file (any track you have the rights to), e.g. one uploaded or
                    recorded in the studio: {"engine": "file", "file": "sounds/my_tune.wav"}
  sfx:    built-in synthesized effects (chime, pop, whoosh, blip, sparkle) or "file"

Pure Python standard library, so it runs anywhere; a one-minute track takes a few seconds to generate.
"""
import array, math, os, random, shutil, wave

SR = 22050
TAU = 2 * math.pi
KEYS = {"C": 60, "D": 62, "E": 64, "F": 65, "G": 67, "A": 57, "Bb": 58, "B": 59}
STYLES = {
    # degrees of the scale for each chord root, scale type, beats per chord, lead instrument, tempo
    "music_box": dict(prog=[0, 4, 5, 3], scale="major", beats=4, lead="bell", tempo=96, arp=[0, 2, 4, 2, 7, 4, 2, 4]),
    "calm": dict(prog=[0, 5, 3, 4], scale="major", beats=4, lead="soft", tempo=72, arp=[0, 4, 2, 4]),
    "adventure": dict(prog=[5, 3, 0, 4], scale="major", beats=4, lead="pluck", tempo=120, arp=[0, 4, 7, 4, 2, 4, 7, 9]),
}
STYLES.update({
    "playful": dict(prog=[0, 3, 4, 0], scale="major", beats=4, lead="pluck", tempo=132, arp=[0, 2, 4, 7, 4, 2, 4, 9], drums=True),
    "lullaby": dict(prog=[0, 3, 0, 4], scale="major", beats=3, lead="bell", tempo=64, arp=[0, 4, 2, 4, 7, 4]),
    "suspense": dict(prog=[0, 5, 3, 4], scale="minor", beats=4, lead="soft", tempo=66, arp=[0, 2, 4, 2]),
    "epic": dict(prog=[0, 5, 2, 6], scale="minor", beats=4, lead="pluck", tempo=104, arp=[0, 4, 7, 4, 0, 4, 7, 9], drums=True),
    "rap": dict(prog=[0, 0, 5, 4], scale="minor", beats=4, lead="pluck", tempo=92, arp=[0, 4, 7, 4], drums="rap"),
    "sad": dict(prog=[0, 3, 5, 4], scale="minor", beats=4, lead="soft", tempo=58, arp=[0, 2, 4, 7]),
})
MAJOR = [0, 2, 4, 5, 7, 9, 11]
MINOR = [0, 2, 3, 5, 7, 8, 10]


def add_drum(buf, start, kind, rnd):
    n0 = int(start * SR); n = min(int({"kick": 0.16, "boom": 0.32, "snare": 0.16}.get(kind, 0.05) * SR), len(buf) - n0); ph = 0.0
    for i in range(max(n, 0)):
        t = i / SR
        if kind == "kick":
            ph += TAU * (110 * math.exp(-t * 28) + 48) / SR; buf[n0 + i] += 0.5 * math.sin(ph) * math.exp(-t * 20)
        elif kind == "boom":                                    # a deep, long hip-hop kick
            ph += TAU * (120 * math.exp(-t * 22) + 42) / SR; buf[n0 + i] += 0.75 * math.sin(ph) * math.exp(-t * 9)
        elif kind == "snare":                                   # noise crack over a short tone
            buf[n0 + i] += (0.30 * rnd.uniform(-1, 1) * math.exp(-t * 26) + 0.22 * math.sin(TAU * 190 * t) * math.exp(-t * 40))
        else:
            buf[n0 + i] += 0.07 * rnd.uniform(-1, 1) * math.exp(-t * 90)


def freq(note):
    return 440.0 * 2 ** ((note - 69) / 12)


def degree(root, d, scale=MAJOR):
    return root + scale[d % 7] + 12 * (d // 7)


def add_note(buf, start, f, dur, vol, kind):
    n0 = int(start * SR); n = min(int(dur * SR), len(buf) - n0); w = TAU * f / SR
    sin, exp = math.sin, math.exp
    for i in range(max(n, 0)):
        t = i / SR
        if kind == "bell":
            s = exp(-t * 4.5) * (sin(w * i) + 0.4 * exp(-t * 6) * sin(2 * w * i) + 0.18 * exp(-t * 10) * sin(3.01 * w * i))
        elif kind == "pluck":
            s = exp(-t * 7) * (sin(w * i) + 0.5 * sin(2 * w * i) + 0.25 * sin(3 * w * i))
        elif kind == "soft":
            s = min(1, t / 0.08) * exp(-t * 2.2) * (sin(w * i) + 0.2 * sin(2 * w * i))
        elif kind == "pad":
            s = min(1, t / 0.35) * min(1, (dur - t) / 0.45) * (sin(w * i) + 0.25 * sin(2 * w * i + 0.5))
        else:  # bass
            s = min(1, t / 0.02) * exp(-t * 2.2) * (sin(w * i) + 0.3 * sin(2 * w * i))
        buf[n0 + i] += vol * s


def write(path, buf, peak=0.8, fade=(0.0, 0.0)):
    m = max(1e-9, max(abs(x) for x in buf)); k = peak / m; n = len(buf); fi, fo = int(fade[0] * SR), int(fade[1] * SR)
    out = array.array("h", bytes(2 * n))
    for i in range(n):
        g = k
        if i < fi: g *= i / fi
        if n - i < fo: g *= (n - i) / fo
        out[i] = int(max(-1.0, min(1.0, buf[i] * g)) * 32767)
    with wave.open(path, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(out.tobytes())
    return path


def synth_music(path, seconds, style="music_box", key="C", tempo=None, seed=1, **_):
    st = STYLES[style]; root = KEYS.get(key, 60); beat = 60.0 / (tempo or st["tempo"]); rnd = random.Random(seed)
    buf = array.array("f", bytes(4 * int(seconds * SR))); t = 0.0; bar = 0
    while t < seconds:
        sc = MINOR if st.get("scale") == "minor" else MAJOR
        d = st["prog"][bar % len(st["prog"])]; chord = [degree(root, d, sc), degree(root, d + 2, sc), degree(root, d + 4, sc)]
        if st.get("drums") == "rap":                             # boom-bap: kick on 1, snare on 2 and 4, off-beat kicks
            for b, kind in ((0, "boom"), (1, "snare"), (1.75, "boom"), (2.5, "boom"), (3, "snare")) + ((3.75, "boom"),) * (bar % 2):
                add_drum(buf, t + b * beat, kind, rnd)
            for h in range(8): add_drum(buf, t + h * 0.5 * beat, "hat", rnd)
            if bar % 4 == 3:
                for h in (3.25, 3.5, 3.75): add_drum(buf, t + h * beat, "hat", rnd)      # hat roll into the next phrase
        elif st.get("drums"):
            for b in range(st["beats"]):
                if b % 2 == 0: add_drum(buf, t + b * beat, "kick", rnd)
                add_drum(buf, t + (b + 0.5) * beat, "hat", rnd)
        length = beat * st["beats"]
        for n in chord:
            add_note(buf, t, freq(n - 12), length + 0.2, 0.10, "pad")
        add_note(buf, t, freq(chord[0] - 24), length * 0.9, 0.22, "bass")
        step = length / len(st["arp"])
        for k, a in enumerate(st["arp"]):
            if bar % 8 == 7 and k > len(st["arp"]) // 2 and rnd.random() < 0.5: continue      # breathe at phrase ends
            n = degree(root, d + a, sc) + (12 if st["lead"] != "soft" else 0)
            add_note(buf, t + k * step, freq(n), step * 2.4, 0.20 + 0.05 * (k == 0), st["lead"])
        t += length; bar += 1
    return write(path, buf, fade=(0.6, 2.5))


def synth_sfx(path, kind="chime", seed=3, **_):
    rnd = random.Random(seed)
    if kind == "chime":
        buf = array.array("f", bytes(4 * int(1.6 * SR)))
        for k, n in enumerate((79, 84, 88)): add_note(buf, 0.11 * k, freq(n), 1.2, 0.5, "bell")
    elif kind == "sparkle":
        buf = array.array("f", bytes(4 * int(2.2 * SR)))
        for k in range(14): add_note(buf, 0.1 * k + rnd.random() * 0.05, freq(rnd.choice((84, 86, 88, 91, 93, 96))), 0.8, 0.3, "bell")
    elif kind == "pop":
        n = int(0.18 * SR); buf = array.array("f", bytes(4 * n)); ph = 0.0
        for i in range(n):
            t = i / SR; ph += TAU * (900 * math.exp(-t * 18) + 120) / SR; buf[i] = math.sin(ph) * math.exp(-t * 16)
    elif kind == "blip":
        buf = array.array("f", bytes(4 * int(0.45 * SR)))
        for k, n in enumerate((84, 91)): add_note(buf, 0.13 * k, freq(n), 0.22, 0.5, "pluck")
    elif kind == "whoosh":
        n = int(0.9 * SR); buf = array.array("f", bytes(4 * n)); y = 0.0
        for i in range(n):
            t = i / n; a = 0.02 + 0.25 * math.sin(math.pi * t) ** 2       # moving low-pass on noise
            y += a * (rnd.uniform(-1, 1) - y); buf[i] = y * math.sin(math.pi * t) ** 2
    else:
        raise ValueError(f"unknown sound effect {kind!r} (chime, sparkle, pop, blip, whoosh)")
    return write(path, buf, peak=0.7)


def make_music(spec, seconds, out_dir, base="."):
    """spec is the story's "music" entry. Returns {"file", "volume"} or None. File paths are relative to the story folder `base`."""
    if not spec:
        return None
    engine = spec.get("engine", "synth"); path = os.path.join(out_dir, "music.wav")
    if engine == "synth":
        synth_music(path, seconds, **{k: v for k, v in spec.items() if k not in ("engine", "volume")})
    elif engine == "file":
        path = os.path.abspath(os.path.join(base, spec["file"]))
        if not os.path.exists(path): raise FileNotFoundError(f"the music file {spec['file']!r} is missing")
    else:
        raise ValueError(f"unknown music engine {engine!r} (synth, file)")
    return {"file": path, "volume": spec.get("volume", 0.22)}


def make_sfx(items, out_dir, when, base="."):
    """items: [{"sound": "chime", "at": "n4+2.3", "volume": 0.6}]; `when` resolves the time expression."""
    out = []
    for i, it in enumerate(items or []):
        if "file" in it:
            path = os.path.abspath(os.path.join(base, it["file"]))
            if not os.path.exists(path): raise FileNotFoundError(f"the sound file {it['file']!r} is missing")
        else:
            path = synth_sfx(os.path.join(out_dir, f"sfx_{i:02d}_{it['sound']}.wav"), it["sound"], seed=i + 1)
        out.append({"file": path, "at": round(when(it["at"]), 3), "volume": it.get("volume", 0.6), "name": it.get("sound") or os.path.splitext(os.path.basename(it.get("file", "sfx")))[0]})
    return out
