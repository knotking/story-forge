"""The voice library and the languages stories can be told in. Standard library only; never imports bpy.

A library voice is `library/voices/<id>.json`:

    {"name": "Grandmother", "about": "slow and warm", "language": "en",
     "voice": {"engine": "piper" | "flite" | "elevenlabs", "voice": "...", "stretch": 1.0, "pitch": 1.0},
     "source": "made by hand" | "made in the chat" | "ElevenLabs: designed" ...}

Its folder `library/voices/<id>/` holds `sample.wav` (the voice saying a sentence in its language) and the person's own recordings
(`rec_*.wav`: uploaded or recorded in the studio). Recordings are people's voices: the folder is never committed. A recording does not speak new
words by itself; it is something to listen to, and the material ElevenLabs copies a voice from when the person presses that button.

Every library voice is offered wherever a voice is chosen (`tts.presets()` adds them as "Library: <name>").

Languages: `LANGUAGES` lists the languages a story can be told in, each with a sample sentence and the Piper voices that exist for it (names
from the Piper voice list; each is a download of roughly 20 to 120 MB into the person's home folder, made only when the person asks).
A story's language is `"language": "<code>"` in its story.json (absent means English). `voice_for(code)` picks the voice that reads it.
"""
import json, os, re, shutil, sys, time

from . import tts

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LIB = os.path.join(REPO, "library", "voices")
ID = re.compile(r"^[a-z0-9_]{1,48}$")
PIPER_NAME = re.compile(r"^[a-z]{2}_[A-Z]{2}-[A-Za-z0-9_À-ɏ]+-(x_low|low|medium|high)$")

# code -> name, its own name for itself, a sentence to hear a voice with, and Piper voices for it: (voice, what to call it)
LANGUAGES = {
    "en": ("English", "English", "Hello! This is how I sound in your story.",
           [("en_GB-alan-medium", "British man, storyteller"), ("en_GB-jenny_dioco-medium", "British woman"), ("en_US-amy-medium", "American woman"), ("en_US-ryan-medium", "American man"),
            ("en_US-lessac-medium", "American, clear"), ("en_GB-northern_english_male-medium", "Northern English man"), ("en_GB-cori-medium", "British woman, Cori"), ("en_US-joe-medium", "American man, Joe"),
            ("en_US-kristin-medium", "American woman, Kristin"), ("en_GB-alba-medium", "Scottish woman")]),
    "hi": ("Hindi", "हिन्दी", "नमस्ते! आपकी कहानी में मेरी आवाज़ ऐसी सुनाई देगी।", [("hi_IN-pratham-medium", "Pratham"), ("hi_IN-priyamvada-medium", "Priyamvada"), ("hi_IN-rohan-medium", "Rohan")]),
    "es": ("Spanish", "Español", "¡Hola! Así sueno en tu historia.", [("es_ES-davefx-medium", "Spain, Davefx"), ("es_ES-sharvard-medium", "Spain, Sharvard"), ("es_MX-claude-high", "Mexico, Claude"), ("es_MX-ald-medium", "Mexico, Ald"), ("es_AR-daniela-high", "Argentina, Daniela")]),
    "fr": ("French", "Français", "Bonjour ! Voici ma voix dans votre histoire.", [("fr_FR-siwis-medium", "Siwis"), ("fr_FR-tom-medium", "Tom"), ("fr_FR-upmc-medium", "UPMC")]),
    "de": ("German", "Deutsch", "Hallo! So klinge ich in deiner Geschichte.", [("de_DE-thorsten-medium", "Thorsten"), ("de_DE-kerstin-medium", "Kerstin"), ("de_DE-thorsten-high", "Thorsten, high quality")]),
    "it": ("Italian", "Italiano", "Ciao! Ecco come suono nella tua storia.", [("it_IT-paola-medium", "Paola"), ("it_IT-serena-medium", "Serena")]),
    "pt": ("Portuguese", "Português", "Olá! É assim que eu soo na sua história.", [("pt_BR-faber-medium", "Brazil, Faber"), ("pt_BR-cadu-medium", "Brazil, Cadu"), ("pt_BR-jeff-medium", "Brazil, Jeff"), ("pt_PT-tugão-medium", "Portugal, Tugão")]),
    "nl": ("Dutch", "Nederlands", "Hallo! Zo klink ik in jouw verhaal.", [("nl_NL-pim-medium", "Netherlands, Pim"), ("nl_NL-ronnie-medium", "Netherlands, Ronnie"), ("nl_BE-nathalie-medium", "Belgium, Nathalie")]),
    "ru": ("Russian", "Русский", "Привет! Вот так я звучу в вашей истории.", [("ru_RU-irina-medium", "Irina"), ("ru_RU-denis-medium", "Denis"), ("ru_RU-dmitri-medium", "Dmitri"), ("ru_RU-ruslan-medium", "Ruslan")]),
    "uk": ("Ukrainian", "Українська", "Привіт! Ось так я звучу у вашій історії.", [("uk_UA-ukrainian_tts-medium", "Ukrainian TTS"), ("uk_UA-lada-medium", "Lada")]),
    "pl": ("Polish", "Polski", "Cześć! Tak brzmię w twojej opowieści.", [("pl_PL-gosia-medium", "Gosia"), ("pl_PL-darkman-medium", "Darkman")]),
    "tr": ("Turkish", "Türkçe", "Merhaba! Hikâyende sesim böyle duyulacak.", [("tr_TR-dfki-medium", "DFKI")]),
    "ar": ("Arabic", "العربية", "مرحباً! هكذا يبدو صوتي في قصتك.", [("ar_JO-kareem-medium", "Kareem")]),
    "fa": ("Persian", "فارسی", "سلام! صدای من در داستان شما این‌گونه است.", [("fa_IR-amir-medium", "Amir"), ("fa_IR-ganji-medium", "Ganji")]),
    "ur": ("Urdu", "اردو", "السلام علیکم! آپ کی کہانی میں میری آواز ایسی سنائی دے گی۔", [("ur_PK-fasih-medium", "Fasih"), ("ur_PK-aegis_female-medium", "Aegis")]),
    "bn": ("Bengali", "বাংলা", "নমস্কার! আপনার গল্পে আমার কণ্ঠ এমনই শোনাবে।", [("bn_BD-google-medium", "Google")]),
    "ta": ("Tamil", "தமிழ்", "வணக்கம்! உங்கள் கதையில் என் குரல் இப்படித்தான் ஒலிக்கும்.", [("ta_IN-google-medium", "Google")]),
    "te": ("Telugu", "తెలుగు", "నమస్కారం! మీ కథలో నా స్వరం ఇలా వినిపిస్తుంది.", [("te_IN-maya-medium", "Maya"), ("te_IN-padmavathi-medium", "Padmavathi"), ("te_IN-venkatesh-medium", "Venkatesh")]),
    "ml": ("Malayalam", "മലയാളം", "നമസ്കാരം! നിങ്ങളുടെ കഥയിൽ എന്റെ ശബ്ദം ഇങ്ങനെയായിരിക്കും.", [("ml_IN-meera-medium", "Meera"), ("ml_IN-arjun-medium", "Arjun")]),
    "ne": ("Nepali", "नेपाली", "नमस्ते! तपाईंको कथामा मेरो आवाज यस्तो सुनिन्छ।", [("ne_NP-google-medium", "Google"), ("ne_NP-chitwan-medium", "Chitwan")]),
    "zh": ("Chinese", "中文", "你好！这就是我在你的故事里的声音。", [("zh_CN-huayan-medium", "Huayan"), ("zh_CN-xiao_ya-medium", "Xiao Ya"), ("zh_CN-chaowen-medium", "Chaowen")]),
    "ja": ("Japanese", "日本語", "こんにちは！あなたの物語では、こんな声で話します。", [("ja_JP-hi_fi_captain-medium", "Hi-Fi Captain")]),
    "ko": ("Korean", "한국어", "안녕하세요! 여러분의 이야기에서 저는 이런 목소리로 말합니다.", [("ko_KR-kss-medium", "KSS")]),
    "vi": ("Vietnamese", "Tiếng Việt", "Xin chào! Đây là giọng của tôi trong câu chuyện của bạn.", [("vi_VN-vais1000-medium", "Vais1000")]),
    "id": ("Indonesian", "Bahasa Indonesia", "Halo! Beginilah suara saya dalam ceritamu.", [("id_ID-news_tts-medium", "News")]),
    "sv": ("Swedish", "Svenska", "Hej! Så här låter jag i din berättelse.", [("sv_SE-nst-medium", "NST"), ("sv_SE-alma-medium", "Alma"), ("sv_SE-lisa-medium", "Lisa")]),
    "el": ("Greek", "Ελληνικά", "Γεια σας! Έτσι ακούγομαι στην ιστορία σας.", [("el_GR-rapunzelina-medium", "Rapunzelina"), ("el_GR-joy-medium", "Joy")]),
}


def language_name(code):
    return LANGUAGES.get(code or "en", LANGUAGES["en"])[0]


def sample_text(code):
    return LANGUAGES.get(code or "en", LANGUAGES["en"])[2]


def language_of(vc):
    """The language a voice setting speaks: from a Piper voice's name; Flite is English; an online voice speaks what it is given (None)."""
    vc = vc or {}
    if vc.get("engine") == "piper": return str(vc.get("voice") or "")[:2].lower() or "en"
    if vc.get("engine") == "elevenlabs": return None
    return "en"


def catalog():
    """Every language with its Piper voices and whether each is on this computer."""
    have = set(tts.piper_voices())
    return [{"code": c, "name": n, "native": nat, "sample": s, "voices": [{"voice": v, "label": lab, "installed": v in have} for v, lab in vs],
             "ready": any(v in have for v, _ in vs)} for c, (n, nat, s, vs) in LANGUAGES.items()]


def download_command(voice):
    """The command that fetches one Piper voice into the person's home folder (run only when the person asks)."""
    if not PIPER_NAME.match(voice or "") or voice not in {v for _, _, _, vs in LANGUAGES.values() for v, _ in vs}: raise ValueError("that is not a voice the studio knows")
    piper = shutil.which("piper")
    if not piper: raise FileNotFoundError("Piper is not installed; run `uv run storyforge setup` first")
    os.makedirs(tts.PIPER_DIR, exist_ok=True)
    return [os.path.join(os.path.dirname(os.path.realpath(piper)), "python"), "-m", "piper.download_voices", "--data-dir", tts.PIPER_DIR, voice]


def remove_download(voice):
    """Delete a downloaded Piper voice from the person's home folder (never one the default setup installs for English stories)."""
    if not PIPER_NAME.match(voice or ""): raise ValueError("that is not a Piper voice")
    for f in (voice + ".onnx", voice + ".onnx.json"):
        p = os.path.join(tts.PIPER_DIR, f)
        if os.path.isfile(p): os.remove(p)


def voice_for(code):
    """The voice setting that reads a language on this computer: a library voice in it, else an installed Piper voice, else an online voice
    when ElevenLabs is set up (its multilingual model speaks most languages), else None."""
    code = code or "en"
    for e in everything():
        if e.get("language") == code and usable(e["voice"]): return dict(e["voice"])
    have = set(tts.piper_voices())
    for v, _ in LANGUAGES.get(code, ("", "", "", []))[3]:
        if v in have: return {"engine": "piper", "voice": v, "stretch": 1.05 if code == "en" else 1.0, "pitch": 1.0}
    extra = sorted(v for v in have if v[:2] == code)
    if extra: return {"engine": "piper", "voice": extra[0], "stretch": 1.0, "pitch": 1.0}
    if code == "en": return {"engine": "flite", "voice": "rms", "stretch": 1.1, "pitch": 1.0}
    if tts.elevenlabs_key():
        ev = tts.elevenlabs_voices()
        if ev: return {"engine": "elevenlabs", "voice": ev[0]["name"], "stretch": 1.0, "pitch": 1.0}
    return None


def usable(vc):
    e = (vc or {}).get("engine")
    if e == "piper": return vc.get("voice") in tts.piper_voices()
    if e == "flite": return vc.get("voice") in tts.FLITE_VOICES
    if e == "elevenlabs": return bool(tts.elevenlabs_key())
    return False


def apply_language(d, code):
    """Mark a new story as told in a language and give its narrator the voice for it. Returns the voice, or None when there is none here."""
    if code not in LANGUAGES: raise ValueError("that language is not one the studio knows")
    vc = voice_for(code); sp = os.path.join(d, "story.json"); cfg = json.load(open(sp, encoding="utf-8")); cfg["language"] = code
    if vc and isinstance(cfg.get("voices"), dict):                                   # a film: every voice speaks the language, keeping its own pace and pitch
        for k, old in cfg["voices"].items(): cfg["voices"][k] = {**vc, **({"pitch": old["pitch"]} if isinstance(old, dict) and old.get("pitch") else {})}
    json.dump(cfg, open(sp, "w", encoding="utf-8"), indent=2, ensure_ascii=False)
    for rel in (("cinematic", "src", "beats.json"), ("film", "script.json")):       # a cinematic story's narrator; a Python-drawn film's narrator
        p = os.path.join(d, *rel)
        if vc and os.path.isfile(p):
            j = json.load(open(p, encoding="utf-8")); j["voice"] = vc; json.dump(j, open(p, "w", encoding="utf-8"), indent=2, ensure_ascii=False)
    return vc


def brief(code, vc):
    """What the assistant is told when a story is to be in a language other than English."""
    name, native = LANGUAGES[code][0], LANGUAGES[code][1]
    return (f"\nLanguage: this story is told in {name} ({native}); \"language\": \"{code}\" is already in its story.json. Write every spoken line, caption, title and word shown "
            f"on screen in natural {name}, as a native speaker would say it, in its own script; keep file names, ids and code in English. "
            + (f"The voice that reads {name} on this computer is {json.dumps(vc, ensure_ascii=False)} and is already set as the narrator; use it for every voice (give characters "
               f"their own pitch and stretch) and no English-only voice. " if vc else f"There is no {name} voice on this computer yet, so say so in your reply and tell the person to get one on the Voices page. ")
            + "Look at a still to check the script is drawn properly (not empty boxes); if a font lacks it, say so. Follow the Languages section of CLAUDE.md.")


# ---------------------------------------------------------------- the library

def folder(vid, *more):
    if not ID.match(vid or ""): raise ValueError("bad voice id")
    return os.path.join(LIB, vid, *more)


def exists(vid):
    return bool(ID.match(vid or "")) and os.path.isfile(os.path.join(LIB, vid + ".json"))


def slug(name):
    s = re.sub(r"[^a-z0-9]+", "_", (name or "").lower()).strip("_")[:40] or "voice"; base, n = s, 2
    while os.path.exists(os.path.join(LIB, s + ".json")): s = f"{base}_{n}"; n += 1
    return s


def clean_voice(vc):
    """A voice setting with only what the engines take, and sane numbers."""
    if not isinstance(vc, dict) or vc.get("engine") not in ("piper", "flite", "elevenlabs") or not str(vc.get("voice") or "").strip(): raise ValueError("choose an engine and a voice")
    num = lambda k, lo, hi: max(lo, min(hi, float(vc.get(k) or 1.0)))
    return {"engine": vc["engine"], "voice": str(vc["voice"]).strip()[:80], "stretch": round(num("stretch", 0.6, 1.8), 2), "pitch": round(num("pitch", 0.5, 2.0), 2)}


def get(vid):
    if not exists(vid): raise KeyError(vid)
    e = json.load(open(os.path.join(LIB, vid + ".json"), encoding="utf-8")); e["id"] = vid; f = folder(vid)
    e["recordings"] = sorted(x for x in os.listdir(f) if x.startswith("rec_") and x.endswith(".wav")) if os.path.isdir(f) else []
    e["sample"] = os.path.isfile(os.path.join(f, "sample.wav")); e["usable"] = usable(e.get("voice")); e["language_name"] = language_name(e.get("language"))
    return e


def everything():
    if not os.path.isdir(LIB): return []
    out = []
    for f in sorted(os.listdir(LIB)):
        if f.endswith(".json") and ID.match(f[:-5]):
            try: out.append(get(f[:-5]))
            except (ValueError, KeyError): pass
    return out


def new(name, voice, language=None, about="", source="made by hand"):
    vc = clean_voice(voice); name = re.sub(r"\s+", " ", str(name or "")).strip()[:60]
    if not name: raise ValueError("give the voice a name")
    os.makedirs(LIB, exist_ok=True); vid = slug(name)
    e = {"name": name, "about": str(about or "").strip()[:600], "language": language if language in LANGUAGES else (language_of(vc) or "en"), "voice": vc, "source": str(source)[:200], "made": time.strftime("%Y-%m-%d")}
    json.dump(e, open(os.path.join(LIB, vid + ".json"), "w", encoding="utf-8"), indent=2, ensure_ascii=False)
    return get(vid)


def update(vid, name=None, voice=None, language=None, about=None):
    e = get(vid); keep = {k: e[k] for k in ("name", "about", "language", "voice", "source", "made") if k in e}
    if name is not None and str(name).strip(): keep["name"] = re.sub(r"\s+", " ", str(name)).strip()[:60]
    if about is not None: keep["about"] = str(about).strip()[:600]
    if voice is not None:
        keep["voice"] = clean_voice(voice); s = folder(vid, "sample.wav")
        if os.path.isfile(s): os.remove(s)                                            # the old sample is of the old voice
    if language is not None and language in LANGUAGES: keep["language"] = language
    json.dump(keep, open(os.path.join(LIB, vid + ".json"), "w", encoding="utf-8"), indent=2, ensure_ascii=False)
    return get(vid)


def delete(vid):
    if not exists(vid): raise KeyError(vid)
    os.remove(os.path.join(LIB, vid + ".json")); shutil.rmtree(folder(vid), ignore_errors=True)


def sample(vid, text=None):
    """Speak a sentence with a library voice into its folder; returns the file."""
    e = get(vid); out = folder(vid); os.makedirs(out, exist_ok=True); p = os.path.join(out, "sample.wav")
    tts.say((text or "").strip()[:300] or sample_text(e.get("language")), p, e["voice"])
    return p


def add_recording(vid, data, label=""):
    """Keep one of the person's own recordings (WAV bytes) with a voice. Returns its file name."""
    if not exists(vid): raise KeyError(vid)
    if not data[:4] == b"RIFF" or len(data) > 40 * 1024 * 1024: raise ValueError("a recording must be a WAV file of at most 40 MB")
    out = folder(vid); os.makedirs(out, exist_ok=True)
    if len([x for x in os.listdir(out) if x.startswith("rec_")]) >= 12: raise ValueError("a voice keeps at most 12 recordings; delete one first")
    name = "rec_" + (re.sub(r"[^a-z0-9]+", "_", label.lower()).strip("_")[:24] or "take") + f"_{int(time.time() * 1000) % 100000}.wav"
    open(os.path.join(out, name), "wb").write(data)
    return name


def remove_recording(vid, name):
    if not re.fullmatch(r"rec_[a-z0-9_]{1,40}\.wav", name or ""): raise ValueError("bad recording name")
    p = folder(vid, name)
    if os.path.isfile(p): os.remove(p)


def presets():
    """Library voices as presets for every voice chooser: {"Library: <name>": voice setting}. Only the ones that can speak here."""
    return {f"Library: {e['name']}": dict(e["voice"]) for e in everything() if e["usable"]}


def main(a):
    """python3 -m storyforge voice list | languages | show <id> | new "<name>" --engine piper --voice <voice> [--stretch 1 --pitch 1 --language hi --about ".."]
       | set <id> [the same options, --name] | sample <id> | delete <id>"""
    opt = lambda k: getattr(a, k, None)
    vc_from = lambda old=None: {**(old or {}), **{k: opt(k) for k in ("engine", "voice", "stretch", "pitch") if opt(k) is not None}}
    if a.what == "list":
        for e in everything(): print(f"{e['id']:<28} {e['name']:<26} {e['language_name']:<11} {e['voice']['engine']}:{e['voice']['voice']} pace {e['voice']['stretch']} pitch {e['voice']['pitch']}" + ("" if e["usable"] else "  (cannot speak here)"))
        if not everything(): print("the voice library is empty")
    elif a.what == "languages":
        for c in catalog(): print(f"{c['code']}  {c['name']:<11} " + ", ".join(v["voice"] + (" (here)" if v["installed"] else "") for v in c["voices"]))
        print("voices marked (here) are on this computer; the person gets others on the studio's Voices page")
    elif a.what == "show": print(json.dumps(get(a.target), indent=2, ensure_ascii=False))
    elif a.what == "new":
        e = new(a.target, vc_from(), opt("language"), opt("about") or "", "made in the chat"); print(f"made library voice '{e['id']}'" + ("" if e["usable"] else " (it cannot speak on this computer yet)"))
    elif a.what == "set":
        e = get(a.target); e = update(a.target, opt("name"), vc_from(e["voice"]) if any(opt(k) is not None for k in ("engine", "voice", "stretch", "pitch")) else None, opt("language"), opt("about")); print(f"updated '{e['id']}'")
    elif a.what == "sample": print("sample:", sample(a.target), "(nobody can hear it from the command line)")
    elif a.what == "delete": delete(a.target); print(f"deleted '{a.target}'")
    else: sys.exit("voice: list, languages, show, new, set, sample or delete")
