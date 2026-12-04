#!/usr/bin/env python3
"""Ask the Piper voice engine's own phonemizer (espeak-ng, American English) how it will say each of the 1000 words, and check that
the target sound is where the list says. This is what the recorded voice will speak, so it also catches misread spellings.

    ~/.local/share/uv/tools/piper-tts/bin/python stories/sound_safari/tools/check_phonemes.py [--all]

Needs the Python that Piper is installed in (it is not part of the standard library). A machine check, not a therapist's ear."""
import json, os, re, shutil, sys
PAGE = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "page")
t = open(os.path.join(PAGE, "words.js"), encoding="utf-8").read(); D = json.loads(t[t.index("window.SAFARI") + 13:].strip().lstrip("=").strip().rstrip(";"))
try:
    from piper.phonemize_espeak import EspeakPhonemizer
except ImportError:
    exe = shutil.which("piper"); sys.exit("run this with Piper's Python: " + (os.path.join(os.path.dirname(os.path.realpath(exe)), "python") if exe else "(piper is not installed)") + " " + __file__)
PH = EspeakPhonemizer()
T = {"p": "p", "b": "b", "m": "m", "h": "h", "w": "w", "n": "n", "d": "d", "t": "t", "k": "k", "g": "ɡ", "f": "f", "y": "j", "ng": "ŋ", "s": "s", "z": "z", "l": "l", "r": "ɹ",
     "sh": "ʃ", "ch": "tʃ", "j": "dʒ", "v": "v", "th": "θ", "dh": "ð"}
V = "aeiouæɑɒɔəɚɛɜɪʊʌᵻɐ"
def ipa(w):
    s = "".join("".join(x) for x in PH.phonemize("en-us", w)); return re.sub(r"[ˈˌː. ]", "", s)
notes = []; bad = []
for word, s, p, n, e, a, b in D["words"]:
    x = ipa(word); ok = True; note = ""
    if s in T:
        t_ = T[s]; alt = {"d": ["ɾ"], "t": ["ɾ", "ʔ"], "l": ["ɫ"], "n": ["n̩"]}.get(s, [])
        if p == "I": ok = x.startswith(t_); note = "a blend at the start" if ok and len(x) > len(t_) and x[len(t_)] not in V and s not in ("y",) else ""
        elif p == "F": ok = x.endswith(t_) or (s == "l" and x.endswith(("əl", "l"))) or (s == "n" and x.endswith("n"))
        else: ok = any(k in x[1:-1] for k in [t_] + alt) or (s == "ng" and "ŋ" in x[:-1]); note = "said as a flap or stop" if ok and t_ not in x[1:-1] else ""
        if s == "th" and word.lower().startswith("thr"): note = ""
    elif s == "sbl": ok = bool(re.match(r"s[ptkmnwlf]", x)) if p == "I" else bool(re.search(r"s[ptk]$", x))
    elif s == "lbl": ok = bool(re.match(r"[bkfɡps]l", x))
    elif s == "rbl": ok = bool(re.match(r"[bkdfɡpt]ɹ", x))
    elif s == "vr": ok = bool(re.search(r"[%s]ɹ|ɚ|ɜ" % V, x))
    vowels = len(re.findall(r"[%s]+" % V, x)) + x.count("n̩") + len(re.findall(r"(?<![%s])l(?![%s])$" % (V, V), x))
    if not ok: bad.append(f"{word} [{x}]: listed as {s} {p}")
    elif note: notes.append(f"{word} [{x}]: {s} {p}, {note}")
    if "--all" in sys.argv: print(f"{word:<14}{s:<4}{p} {n} /{x}/")
for b in bad: print("CHECK:", b)
for n in notes: print("note:", n)
print(f"{len(D['words'])} words asked; {len(bad)} to check, {len(notes)} notes.")
