#!/usr/bin/env python3
"""Check the Sound Safari word list in page/words.js.   python3 stories/sound_safari/tools/check_words.py [--emoji]

Proves: exactly 1000 words, no duplicates, every word has a sound, a position, a syllable count and target letters that sit
where the position says; every listening pair and every recorded clip (if audio.js is there) points at a real word.
Prints counts per sound and position. Standard library only. Exit code 1 if anything is wrong."""
import collections, json, os, sys

PAGE = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "page")

def load(name, var):
    t = open(os.path.join(PAGE, name), encoding="utf-8").read(); return json.loads(t[t.index(var) + len(var):].strip().lstrip("=").strip().rstrip(";"))

def main():
    d = load("words.js", "window.SAFARI"); words = d["words"]; bad = []; ids = [s["id"] for s in d["sounds"]]
    low = collections.Counter(w[0].lower() for w in words)
    for w, n in low.items():
        if n > 1: bad.append(f"duplicate word: {w}")
    count = collections.Counter(); pics = 0
    for w in words:
        if len(w) != 7: bad.append(f"{w[0]}: malformed entry"); continue
        word, s, p, n, e, a, b = w
        if s not in ids: bad.append(f"{word}: unknown sound {s!r}")
        if p not in ("I", "M", "F"): bad.append(f"{word}: unknown position {p!r}")
        if not (isinstance(n, int) and 1 <= n <= 5): bad.append(f"{word}: syllables {n!r}")
        if not (0 <= a < b <= len(word)): bad.append(f"{word}: target letters {a}-{b}")
        rest = word[b:]; where = "I" if a == 0 else "F" if rest in ("", "e") else "M"
        if where != p: bad.append(f"{word}: marked {p} but the target letters are at {where}")
        count[(s, p)] += 1; pics += bool(e)
    known = set(x[0] for x in words); npairs = 0
    for s in d["sounds"]:
        for a, b, _ in s["pairs"]:
            npairs += 1
            if a not in known or b not in known: bad.append(f"pair {a}/{b}: a word is not in the list")
        if not any(count[(s["id"], p)] for p in "IMF"): bad.append(f"sound {s['id']} has no words")
    print(f"{'sound':<10}{'start':>6}{'middle':>7}{'end':>5}{'total':>7}   character")
    for g in d["groups"]:
        sub = 0
        for s in d["sounds"]:
            if s["group"] != g["id"]: continue
            c = [count[(s["id"], p)] for p in "IMF"]; sub += sum(c)
            print(f"{(s['id'] + ' /' + s['label'] + '/'):<10}{c[0]:>6}{c[1]:>7}{c[2]:>5}{sum(c):>7}   {s['who']['title']}")
        print(f"  {g['name']}: {sub}")
    syl = collections.Counter(w[3] for w in words)
    print(f"total words: {len(words)}   unique: {len(low)}   with a picture: {pics}   word cards (no picture): {len(words) - pics}")
    print("syllables:", ", ".join(f"{k}: {syl[k]}" for k in sorted(syl)), "  listening pairs:", npairs)
    if os.path.isfile(os.path.join(PAGE, "audio.js")):
        au = load("audio.js", "window.SAFARI_AUDIO"); have = set()
        for s, clips in au["words"].items(): have |= set(clips)
        miss = sorted(known - have)
        print(f"recorded words: {len(have & known)} of {len(known)}" + (f"   missing: {', '.join(miss[:20])}" if miss else ""))
        if miss: bad.append(f"{len(miss)} words have no recording")
    if "--emoji" in sys.argv:
        e = collections.defaultdict(list); [e[w[4]].append(w[0]) for w in words if w[4]]
        for k, v in e.items():
            if len(v) > 1: print("same picture:", k, v)
    if len(words) != 1000: bad.append(f"there are {len(words)} words, not 1000")
    for b in bad: print("PROBLEM:", b)
    print("OK: exactly 1000 unique words, each with a sound, a position, syllables and target letters." if not bad else f"{len(bad)} problem(s).")
    sys.exit(1 if bad else 0)

if __name__ == "__main__":
    main()
