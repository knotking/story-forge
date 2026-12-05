#!/usr/bin/env python3
"""Record every Sound Safari word and every character line with the Piper voices on this computer, and pack them for the page.

    python3 stories/sound_safari/tools/make_audio.py [--bitrate 40] [--only s,sh] [--no-encode]

For each sound island it writes two sound sprites into page/:
    w_<id>.mp3   every word of the island in the clear narrator voice, then each word again slowly (the whole word, drawn out)
    c_<id>.mp3   the island's character: introduction, catchphrase, three sentences, praise, then every word in the character's voice
plus guide.mp3 (the guide's short prompts) and audio.js (where each clip starts and how long it is, in seconds).
Raw recordings are kept under build/audio/ (never committed) and reused, so a second run only records what changed.
Needs Piper (see `python3 -m storyforge doctor`) and ffmpeg; ffmpeg is taken from PATH or from imageio-ffmpeg through uv.
Nobody hears anything here: the checks at the end measure length and loudness only."""
import array, concurrent.futures as cf, hashlib, json, os, shutil, subprocess, sys, wave

HERE = os.path.dirname(os.path.abspath(__file__)); STORY = os.path.dirname(HERE); REPO = os.path.dirname(os.path.dirname(STORY))
PAGE = os.path.join(STORY, "page"); RAW = os.path.join(STORY, "build", "audio"); RATE = 22050; GAP = 0.15
sys.path.insert(0, REPO)
from storyforge import tts

def arg(name, default=None):
    return sys.argv[sys.argv.index(name) + 1] if name in sys.argv else default

def data():
    t = open(os.path.join(PAGE, "words.js"), encoding="utf-8").read(); return json.loads(t[t.index("window.SAFARI") + 13:].strip().lstrip("=").strip().rstrip(";"))

def record(job):
    text, voice = job; key = hashlib.sha1(json.dumps([text, voice], sort_keys=True).encode()).hexdigest()[:16]; path = os.path.join(RAW, key[:2], key + ".wav")
    if not os.path.isfile(path):
        os.makedirs(os.path.dirname(path), exist_ok=True); tmp = path + ".part.wav"; tts.say(text, tmp, voice); os.replace(tmp, path)
    return path

def clip(path):
    """The recording without its silent ends, at one loudness. Returns (samples, facts for the checks)."""
    with wave.open(path) as w:
        if w.getnchannels() != 1 or w.getsampwidth() != 2: raise RuntimeError(f"{path}: expected 16-bit mono")
        rate = w.getframerate(); a = array.array("h", w.readframes(w.getnframes()))
    if rate != RATE:                                       # a pitched voice comes back at another rate: resample by straight lines
        n = int(len(a) * RATE / rate); a = array.array("h", [a[min(len(a) - 1, int(i * rate / RATE))] for i in range(n)])
    peak = max((abs(x) for x in a), default=0); thr = max(250, peak // 30); first = next((i for i, x in enumerate(a) if abs(x) > thr), 0); last = next((i for i in range(len(a) - 1, -1, -1) if abs(a[i]) > thr), 0)
    k = int(RATE * 0.002); edge = lambda part: sum(abs(x) for x in part) / max(1, len(part))
    facts = {"peak": peak, "cut_start": edge(a[:k]) > peak * 0.12, "cut_end": edge(a[-k:]) > peak * 0.12, "voiced": (last - first) / RATE}     # loud in the first or last 2 ms: the recording may start or stop mid-sound
    lead = int(RATE * 0.04); tail = int(RATE * 0.1); lo = max(0, first - lead); hi = min(len(a), last + tail)
    a = array.array("h", [0] * (lead - (first - lo))) + a[lo:hi] + array.array("h", [0] * (tail - (hi - last)))      # always the same quiet margin, even when the recording has none
    gain = min(4.0, 26000 / peak) if peak else 1.0; fade = int(RATE * 0.004); n = len(a)
    for i in range(n):
        g = gain * (i / fade if i < fade else 1.0) * ((n - i) / fade if n - i < fade else 1.0); a[i] = max(-32767, min(32767, int(a[i] * g)))
    return a, facts

def ffmpeg():
    exe = shutil.which("ffmpeg")
    if exe: return exe
    r = subprocess.run(["uv", "run", "--quiet", "--no-project", "--with", "imageio-ffmpeg", "python", "-c", "import imageio_ffmpeg; print(imageio_ffmpeg.get_ffmpeg_exe())"], capture_output=True, text=True)
    if r.returncode or not r.stdout.strip(): sys.exit("ffmpeg was not found (not on PATH, and uv could not fetch imageio-ffmpeg)")
    return r.stdout.strip()

def sprite(name, items, facts_out, encode, bitrate, exe):
    """items: [(key, wav path)]. Returns {key: [start, length]} and writes page/<name>.mp3."""
    out = array.array("h"); index = {}; gap = array.array("h", [0] * int(RATE * GAP)); out.extend(gap)
    for key, path in items:
        a, facts = clip(path); index[key] = [round(len(out) / RATE, 3), round(len(a) / RATE, 3)]; facts["len"] = len(a) / RATE; facts_out[(name, key)] = facts; out.extend(a); out.extend(gap)
    wav = os.path.join(RAW, name + ".wav")
    with wave.open(wav, "w") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(RATE); w.writeframes(out.tobytes())
    if encode:
        r = subprocess.run([exe, "-y", "-loglevel", "error", "-i", wav, "-ac", "1", "-ar", str(RATE), "-c:a", "libmp3lame", "-b:a", f"{bitrate}k", "-write_xing", "1", os.path.join(PAGE, name + ".mp3")], capture_output=True, text=True)
        if r.returncode: sys.exit("ffmpeg failed: " + r.stderr[-400:])
    return index, len(out) / RATE

def main():
    d = data(); only = set((arg("--only") or "").split(",")) - {""}; bitrate = int(arg("--bitrate", "40")); encode = "--no-encode" not in sys.argv
    if "piper" not in "".join(v["engine"] for v in [d["narrator"]]) or not shutil.which("piper"): sys.exit("Piper is not installed: run `python3 -m storyforge doctor`")
    missing = {s["who"]["voice"]["voice"] for s in d["sounds"]} | {d["narrator"]["voice"]}; missing -= set(tts.piper_voices())
    if missing: sys.exit("these Piper voices are not downloaded: " + ", ".join(sorted(missing)))
    nar = d["narrator"]; slow = dict(nar, stretch=d["slow_stretch"]); say = lambda w: w[0].upper() + w[1:] + "."
    plan = {}                                               # sprite name -> [(key, (text, voice))]
    for s in d["sounds"]:
        if only and s["id"] not in only: continue
        ws = [w[0] for w in d["words"] if w[1] == s["id"]]; who = s["who"]; cv = who["voice"]
        plan["w_" + s["id"]] = [(w, (say(w), nar)) for w in ws] + [("~" + w, (say(w), slow)) for w in ws]
        lines = [("intro", who["intro"]), ("catch", who["catch"])] + [(f"s{i}", x["t"]) for i, x in enumerate(who["sentences"])] + [(f"p{i}", x) for i, x in enumerate(who["praise"])] + list(d["shared"].items())
        plan["c_" + s["id"]] = [("#" + k, (t, cv)) for k, t in lines] + [(w, (say(w), cv)) for w in ws]
    if not only: plan["guide"] = [(k, (t, nar)) for k, t in d["guide"].items()]
    uniq = {json.dumps(j, sort_keys=True): j for items in plan.values() for _, j in items}; keys = sorted(uniq)
    print(f"{len(keys)} recordings to make or reuse ...", flush=True); paths = {}
    with cf.ThreadPoolExecutor(max_workers=max(2, (os.cpu_count() or 4) // 2)) as ex:
        for i, (k, p) in enumerate(zip(keys, ex.map(lambda k: record((uniq[k][0], dict(uniq[k][1]))), keys))):
            paths[k] = p
            if i % 400 == 399: print(f"  {i + 1} done", flush=True)
    exe = ffmpeg() if encode else None; facts = {}; total = 0.0
    old = {}
    apath = os.path.join(PAGE, "audio.js")
    if only and os.path.isfile(apath):
        t = open(apath, encoding="utf-8").read(); old = json.loads(t[t.index("window.SAFARI_AUDIO") + 19:].strip().lstrip("=").strip().rstrip(";"))
    au = {"words": old.get("words", {}), "cast_words": old.get("cast_words", {}), "lines": old.get("lines", {}), "guide": old.get("guide", {}), "rate": RATE, "bitrate": bitrate}
    for name, items in plan.items():
        idx, secs = sprite(name, [(k, paths[json.dumps(j, sort_keys=True)]) for k, j in items], facts, encode, bitrate, exe); total += secs
        if name == "guide": au["guide"] = idx
        elif name.startswith("w_"): au["words"][name[2:]] = {k: idx[k] + idx["~" + k] for k in idx if not k.startswith("~")}
        else:
            au["lines"][name[2:]] = {k[1:]: v for k, v in idx.items() if k.startswith("#")}; au["cast_words"][name[2:]] = {k: v for k, v in idx.items() if not k.startswith("#")}
    # a character's own reading of a word is kept only when it is a whole word: some voices rush or swallow a single short word
    dropped = {}; ratios = {}
    for sid, cw in au["cast_words"].items():
        if ("c_" + sid) not in plan: continue
        rs = []
        for w in list(cw):
            c = facts[("c_" + sid, w)]["voiced"]; n = facts[("w_" + sid, w)]["voiced"]; rs.append(c / n)
            if c < 0.2 or c < 0.6 * n: dropped.setdefault(sid, []).append(w); del cw[w]
        ratios[sid] = sorted(rs)[len(rs) // 2]
    with open(apath, "w", encoding="utf-8") as f:
        f.write("// Built by tools/make_audio.py. Each clip: [start, length] in seconds inside its sprite (words: [start, length, slow start, slow length]).\n// Sprites: w_<sound>.mp3 (narrator words), c_<sound>.mp3 (character lines and words), guide.mp3.\n")
        f.write("window.SAFARI_AUDIO = " + json.dumps(au, ensure_ascii=False, separators=(",", ":")) + ";\n")
    # ---- checks: length and loudness only; nobody has listened
    wf = {k: v for k, v in facts.items() if k[0].startswith("w_") and not k[1].startswith("~")}
    short = sorted(wf.items(), key=lambda kv: kv[1]["voiced"])[:12]; quiet = [k for k, v in facts.items() if v["peak"] < 3000]; cut = [k for k, v in facts.items() if v["cut_start"] or v["cut_end"]]
    longw = sorted(wf.items(), key=lambda kv: -kv[1]["voiced"])[:8]
    print(f"{len(facts)} clips in {len(plan)} sprites, {total / 60:.1f} minutes of sound.")
    print("shortest narrator words (seconds of voice):", ", ".join(f"{k[1]} {v['voiced']:.2f}" for k, v in short))
    print("longest narrator words:", ", ".join(f"{k[1]} {v['voiced']:.2f}" for k, v in longw))
    print("too short (under 0.15 s of voice):", ", ".join(f"{k[0]}:{k[1]}" for k, v in facts.items() if v["voiced"] < 0.15) or "none")
    print("very quiet before levelling (peak under 3000 of 32768):", ", ".join(f"{a}:{b}" for a, b in quiet) or "none")
    print("loud in the first or last 2 ms of the recording (it may start or stop mid-sound; listen to these):", ", ".join(f"{a}:{b}" for a, b in cut[:60]) or "none", f"({len(cut)})" if cut else "")
    print("character readings of single words left out because they came out much shorter than the narrator's (the page then offers only the narrator for that word):")
    for sid, ws in dropped.items(): print(f"  {sid} ({len(ws)} of {len(ws) + len(au['cast_words'][sid])}, typical length {ratios[sid]:.2f} of the narrator's): {', '.join(ws[:12])}{' ...' if len(ws) > 12 else ''}")
    print("  none" if not dropped else f"  total left out: {sum(len(x) for x in dropped.values())}")
    if encode:
        files = [f for f in os.listdir(PAGE) if f.endswith(".mp3")]; size = sum(os.path.getsize(os.path.join(PAGE, f)) for f in files)
        print(f"{len(files)} mp3 files, {size / 1e6:.2f} MB at {bitrate} kbit/s; whole page folder {sum(os.path.getsize(os.path.join(PAGE, f)) for f in os.listdir(PAGE)) / 1e6:.2f} MB")

if __name__ == "__main__":
    main()
