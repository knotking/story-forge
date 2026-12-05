"""Presentations: the stories the `presentation` skill makes, a slide deck played as one web page.

    stories/<name>/page/deck.js                the words and structure (window.DECK = {...}), the file to edit
    stories/<name>/page/index.html, engine.js, deck.css, styles.css    the viewer, copied from the skill's template/
    stories/<name>/page/narration.js, say_*.mp3   the narrator reading each slide's notes (written by `narrate`)
    stories/<name>/build/deck/                 PDFs, slide pictures, PowerPoint, video and one-file copies (never committed)
    library/templates/<id>/                    decks to start from: template.json, deck.js, its pictures, poster.jpg
    library/brand/                             the person's brand kit: brand.json and a logo (never committed)

    python3 -m storyforge deck <story> check [--style all]       does every slide fit in every style? writes page/poster.jpg
    python3 -m storyforge deck <story> pictures [--style <id>]   a PNG of every slide and a contact sheet
    python3 -m storyforge deck <story> pdf | pptx | video | single   exports, into build/deck/
    python3 -m storyforge deck <story> narrate | music <style> | style <id> | brand | upgrade
    python3 -m storyforge deck <story> add <file> [--as name] | clip <other story> [--from s --to s] | character <id> | scene <id>
    python3 -m storyforge deck templates | template-save <story> "<name>" | template-add <zip or folder> | template-use <id> <story> | template-delete <id>

Standard library only; runs on the system Python. The browser, ffmpeg and PowerPoint work is in decktool.py, run through uv by `tool()`.
"""
import base64, hashlib, json, mimetypes, os, re, shutil, subprocess, sys, zipfile


from .storyfiles import PAGE_FILE

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
TOOL = os.path.join(HERE, "decktool.py")
NEEDS = ("playwright", "pillow")
STYLES = ("corporate", "keynote", "poster", "editorial", "sketch", "blueprint", "classroom", "immersive", "minimal")       # as in the template's engine.js
PICTURES = ("png", "jpg", "jpeg", "webp", "gif", "svg")
MEDIA = PICTURES + ("mp4", "webm", "mp3", "wav", "ogg", "m4a")                    # what a deck may hold beside its own code
ENGINE = ("index.html", "engine.js", "deck.css", "styles.css")
TEMPLATE = os.path.join(REPO, ".claude", "skills", "presentation", "template")
TEMPLATES = os.path.join(REPO, "library", "templates")
BRAND = os.path.join(REPO, "library", "brand")
DEFAULT_VOICE = {"engine": "piper", "voice": "en_GB-alan-medium", "stretch": 1.05, "pitch": 1.0}
HEADER = """/* The words and structure of this presentation: the only file to edit for content. What follows the equals sign is strict JSON.
   The slide types, elements, animations and styles are listed in the presentation skill. */
"""
STYLE_KEY = re.compile(r"""((?<![\\\w.-])["']?style["']?\s*:\s*["'])[a-z]*(["'])""")             # the deck's own "style": "..." (not one inside a string)


def is_deck(d):
    return all(os.path.isfile(os.path.join(d, "page", f)) for f in ("index.html", "deck.js", "engine.js"))


def set_style(d, style):
    """Make `style` the deck's default: the "style" line of page/deck.js."""
    if style not in STYLES: raise ValueError(f"no such style; choose one of: {', '.join(STYLES)}")
    p = os.path.join(d, "page", "deck.js")
    if not is_deck(d): raise ValueError("this story is not a presentation")
    text = open(p, encoding="utf-8").read()
    slides = re.search(r"""["']?slides["']?\s*:""", text)
    m = STYLE_KEY.search(text, 0, slides.start() if slides else len(text))            # it belongs above "slides"
    if m: new = text[:m.start()] + m.group(1) + style + m.group(2) + text[m.end():]
    elif STYLE_KEY.search(text): raise ValueError('move the "style" line of deck.js above "slides", then try again')
    else:
        new, n = re.subn(r"(window\.DECK\s*=\s*\{)", lambda w: w.group(1) + f'\n  "style": "{style}",', text, count=1)
        if not n: raise ValueError("deck.js has no window.DECK = { ... } to set the style in")
    open(p, "w", encoding="utf-8").write(new)


def parse(text):
    """The deck inside the text of a deck.js."""
    m = re.search(r"window\.DECK\s*=\s*", text)
    if not m: raise ValueError("deck.js has no window.DECK = { ... }")
    try: deck, _ = json.JSONDecoder().raw_decode(text, m.end())
    except ValueError as e: raise ValueError(f"deck.js is not strict JSON ({e}); fix it by hand or ask the chat to")
    if not isinstance(deck, dict) or not isinstance(deck.get("slides"), list): raise ValueError('deck.js needs a "slides" list')
    return deck


def read(d):
    return parse(open(os.path.join(d, "page", "deck.js"), encoding="utf-8").read())


def write(d, deck):
    if not isinstance(deck, dict) or not isinstance(deck.get("slides"), list) or not all(isinstance(x, dict) for x in deck["slides"]): raise ValueError('a deck needs a "slides" list')
    text = HEADER + "window.DECK = " + json.dumps(deck, indent=2, ensure_ascii=False) + ";\n"
    if len(text) > 4_000_000: raise ValueError("the deck is too large")
    tmp = os.path.join(d, "page", "deck.js.tmp"); open(tmp, "w", encoding="utf-8").write(text); os.replace(tmp, os.path.join(d, "page", "deck.js"))


def fnv(text):
    """The same short name for a piece of narration as engine.js gives it."""
    h = 0x811c9dc5
    for b in text.encode("utf-8"): h = ((h ^ b) * 0x01000193) & 0xffffffff
    return f"{h:08x}"


def spoken(slide):
    """What the narrator reads on a slide: its "say", else its notes (as in engine.js)."""
    t = slide.get("say") if slide.get("say") is not None else slide.get("notes") or ""
    return re.sub(r"\s+", " ", re.sub(r"\*\*|`", "", str(t))).strip()


def name_in(x):
    return x if isinstance(x, str) else (x.get("file") or x.get("src") or "") if isinstance(x, dict) else ""


def files_used(deck):
    """Every file the deck names, in the order met."""
    out = [name_in(deck.get("music")), (deck.get("brand") or {}).get("logo") if isinstance(deck.get("brand"), dict) else ""]
    for s in deck.get("slides") or []:
        bg = s.get("background")
        out += [s.get("image"), s.get("video"), s.get("poster"), name_in(s.get("sound")), "" if s.get("music") in ("none", False) else name_in(s.get("music"))]
        out += [bg.get("image"), bg.get("video")] if isinstance(bg, dict) else [bg if isinstance(bg, str) and "." in bg else ""]
        out += [i.get("src") for i in s.get("images") or [] if isinstance(i, dict)]
        for e in s.get("elements") or []:
            if isinstance(e, dict): out += [e.get("src"), e.get("poster"), name_in(e.get("sound"))]
    seen = []
    for f in out:
        if isinstance(f, str) and f and f not in seen and not re.match(r"^([a-z]+:|//|#)", f, re.I): seen.append(f)
    return seen


def problems(d):
    """What the browser check cannot see: files the deck names that are not beside it, and narration that is out of date."""
    try: deck = read(d)
    except ValueError as e: return [str(e)], []
    page = os.path.join(d, "page"); bad = [f'"{f}" is named in deck.js but is not in the deck\'s folder' for f in files_used(deck) if not os.path.isfile(os.path.join(page, f))]
    said = narration(d); want = [fnv(spoken(s)) for s in deck["slides"] if spoken(s)]; notes = []
    if said and any(h not in said for h in want): notes.append("the narration is older than the notes: run `deck <story> narrate` again")
    return bad, notes


def narration(d):
    """The recordings `narrate` made: {name of the text: {"file", "seconds"}}."""
    try: text = open(os.path.join(d, "page", "narration.js"), encoding="utf-8").read(); return json.JSONDecoder().raw_decode(text, re.search(r"DECK_SAY\s*=\s*", text).end())[0]
    except (OSError, ValueError, AttributeError): return {}


def upgrade(d, force=False):
    """Give an older deck the current viewer (engine, layouts, styles). The deck's own words, pictures and "css" are untouched; the
    viewer it had is kept in build/deck/engine_before/. Returns True if anything changed."""
    page = os.path.join(d, "page"); now = lambda f: open(os.path.join(TEMPLATE, f), "rb").read()
    if not os.path.isfile(os.path.join(page, "narration.js")): shutil.copyfile(os.path.join(TEMPLATE, "narration.js"), os.path.join(page, "narration.js"))
    old = [f for f in ENGINE if not os.path.isfile(os.path.join(page, f)) or open(os.path.join(page, f), "rb").read() != now(f)]
    if not old: return False
    mine = open(os.path.join(page, "engine.js"), encoding="utf-8").read() if os.path.isfile(os.path.join(page, "engine.js")) else ""
    m = re.search(r"storyforge deck engine (\d+)", mine); t = re.search(r"storyforge deck engine (\d+)", now("engine.js").decode())
    if not force and m and t and int(m.group(1)) >= int(t.group(1)): return False              # same generation: a deck may carry its own small changes
    keep = os.path.join(d, "build", "deck", "engine_before"); os.makedirs(keep, exist_ok=True)
    for f in old:
        if os.path.isfile(os.path.join(page, f)): shutil.copyfile(os.path.join(page, f), os.path.join(keep, f))
        shutil.copyfile(os.path.join(TEMPLATE, f), os.path.join(page, f))
    return True


def add_file(d, source, name=None, kinds=MEDIA):
    """Copy a picture, video or sound the person gave (a chat attachment, a story's poster) beside the deck, where it can use it."""
    source = os.path.expanduser(source)
    if not os.path.isfile(source): source = os.path.join(REPO, source)
    if not os.path.isfile(source): raise ValueError("no such file")
    real = os.path.realpath(source); private = [os.path.join(REPO, "avatars"), os.path.join(REPO, "library", "characters"), os.path.join(REPO, "library", "scenes")]
    if any(real.startswith(p + os.sep) and (p.endswith("avatars") or os.path.dirname(real) != p) for p in private):
        raise ValueError("pictures of people kept in avatars/ and in the library's folders are not copied")
    ext = source.rsplit(".", 1)[-1].lower()
    if ext not in kinds: raise ValueError(f"only these can be added: {', '.join(kinds)}")
    fn = safe_name(name or os.path.basename(source), ext)
    shutil.copyfile(source, os.path.join(d, "page", fn))
    return fn


def safe_name(name, ext):
    stem = re.sub(r"[^A-Za-z0-9_-]+", "_", os.path.splitext(name)[0]).strip("_-")[:60] or "file"; fn = f"{stem}.{ext}"
    if fn == "poster.jpg" or stem.startswith("say_") or not PAGE_FILE.match(fn): fn = "file_" + fn
    return fn


add_picture = add_file


def save_upload(d, name, data_url):
    """Keep a file dropped into the slide editor. Returns its name beside the deck."""
    ext = str(name).rsplit(".", 1)[-1].lower() if "." in str(name) else ""
    if ext not in MEDIA: raise ValueError(f"a deck can hold pictures, videos and sounds ({', '.join(MEDIA)})")
    if "," not in data_url or len(data_url) > 120_000_000: raise ValueError("the file was not understood or is too large (about 85 MB at most)")
    raw = base64.b64decode(data_url.split(",", 1)[1])
    if not raw: raise ValueError("the file is empty")
    fn = safe_name(os.path.basename(str(name)), ext); open(os.path.join(d, "page", fn), "wb").write(raw)
    return fn


# ---- sound: a narrator reading the notes, and music under the deck

def narrate(d):
    """Record the narrator reading every slide (its "say", else its notes) into page/say_<name>.mp3 and list them in page/narration.js.
    Only the voices that run on this computer are used: an online voice costs the person's credits and is theirs to start."""
    from . import tts
    deck = read(d); vc = deck.get("voice") if isinstance(deck.get("voice"), dict) else DEFAULT_VOICE
    if vc.get("engine") not in ("piper", "flite"): raise ValueError('the narrator of a deck is a Piper or Flite voice ("voice" in deck.js); online voices are not used here')
    if vc.get("engine") == "piper" and vc.get("voice") not in tts.piper_voices():
        print("note: that Piper voice is not installed here, so the offline voice reads"); vc = {"engine": "flite", "voice": "rms", "stretch": 1.1, "pitch": 1.0}
    out = os.path.join(d, "build", "deck", "voice"); os.makedirs(out, exist_ok=True); key = hashlib.sha1(json.dumps(vc, sort_keys=True).encode()).hexdigest()[:8]; jobs = []; said = {}
    for n, s in enumerate(deck["slides"]):
        t = spoken(s)
        if not t: continue
        h = fnv(t); f = os.path.join(out, f"{h}_{key}.wav")
        if not os.path.isfile(f): tts.say(t, f, vc)
        said[h] = {"file": f"say_{h}.mp3", "seconds": round(tts.seconds(f), 2)}; jobs.append(f"{f}=say_{h}.mp3"); print(f"  slide {n + 1}: {said[h]['seconds']:.1f} s")
    page = os.path.join(d, "page")
    for f in os.listdir(page):
        if re.fullmatch(r"say_[0-9a-f]{8}\.mp3", f) and f[4:12] not in said: os.remove(os.path.join(page, f))
    if jobs: tool(d, "audio", None, *jobs)
    open(os.path.join(page, "narration.js"), "w", encoding="utf-8").write(
        "/* The narrator's recordings, by what is said. Written by `storyforge deck <story> narrate`; do not edit. */\nwindow.DECK_SAY = " + json.dumps(said, indent=1) + ";\n")
    total = sum(x["seconds"] for x in said.values())
    print(f"narrated {len(said)} of {len(deck['slides'])} slides, {total:.0f} s of speech" + ("" if said else " (no slide has notes or \"say\")") + ". Nobody has listened to it: play the deck with sound on (M) to hear it.")
    return said


def set_music(d, style, seconds=48):
    """Make a loop of the studio's own music in a style and put it under the whole deck."""
    from . import music
    if style in ("none", "off"):
        deck = read(d); deck.pop("music", None); write(d, deck); return None
    if style not in music.STYLES: raise ValueError(f"no such music; choose one of: {', '.join(music.STYLES)}, or none")
    out = os.path.join(d, "build", "deck", "voice"); os.makedirs(out, exist_ok=True); wav = os.path.join(out, f"music_{style}.wav")
    music.synth_music(wav, seconds, style=style); fn = f"music_{style}.mp3"; tool(d, "audio", None, f"{wav}={fn}")
    deck = read(d); deck["music"] = {"file": fn, "volume": 0.22}; write(d, deck)
    return fn


# ---- the brand kit: the person's own colours, lettering and logo, kept once and put on any deck

def brand():
    try: return json.load(open(os.path.join(BRAND, "brand.json"), encoding="utf-8"))
    except (OSError, ValueError): return {}


def brand_save(data, logo_name=None, logo_url=None):
    hexc = lambda v: v if isinstance(v, str) and re.fullmatch(r"#[0-9a-fA-F]{3,8}", v) else ""
    b = {k: hexc(data.get(k)) for k in ("accent", "bg", "ink") if hexc(data.get(k))}
    if isinstance(data.get("font"), str) and re.fullmatch(r"[\w ,\"'-]{1,120}", data["font"]): b["font"] = data["font"]
    if isinstance(data.get("name"), str): b["name"] = data["name"][:80]
    if data.get("logoAt") in ("top-left", "top-right", "bottom-left", "bottom-right"): b["logoAt"] = data["logoAt"]
    os.makedirs(BRAND, exist_ok=True); old = brand()
    if logo_url and logo_name:
        ext = logo_name.rsplit(".", 1)[-1].lower()
        if ext not in PICTURES: raise ValueError("a logo is a picture")
        for f in os.listdir(BRAND):
            if f.startswith("logo."): os.remove(os.path.join(BRAND, f))
        open(os.path.join(BRAND, "logo." + ext), "wb").write(base64.b64decode(logo_url.split(",", 1)[1])); b["logo"] = "logo." + ext
    elif data.get("logo") and old.get("logo"): b["logo"] = old["logo"]
    json.dump(b, open(os.path.join(BRAND, "brand.json"), "w", encoding="utf-8"), indent=2)
    return b


def brand_apply(d):
    """Put the brand kit on a deck: copies the logo beside it and sets "brand" in deck.js."""
    b = dict(brand())
    if not b: raise ValueError("there is no brand kit yet: make one in the slide editor (Brand), or put brand.json in library/brand/")
    if b.get("logo") and os.path.isfile(os.path.join(BRAND, b["logo"])):
        fn = "brand_" + b["logo"]; shutil.copyfile(os.path.join(BRAND, b["logo"]), os.path.join(d, "page", fn)); b["logo"] = fn
    else: b.pop("logo", None)
    deck = read(d); deck["brand"] = b; write(d, deck)
    return b


# ---- templates: decks to start from, kept in the library

def template_id(text):
    return re.sub(r"[^a-z0-9]+", "_", str(text).lower()).strip("_")[:48]


def templates():
    out = []
    if not os.path.isdir(TEMPLATES): return out
    for tid in sorted(os.listdir(TEMPLATES)):
        t = os.path.join(TEMPLATES, tid)
        if not re.fullmatch(r"[a-z0-9_]{1,48}", tid) or not os.path.isfile(os.path.join(t, "deck.js")): continue
        try: info = json.load(open(os.path.join(t, "template.json"), encoding="utf-8"))
        except (OSError, ValueError): info = {}
        try: deck = parse(open(os.path.join(t, "deck.js"), encoding="utf-8").read())
        except ValueError: continue
        out.append({"id": tid, "name": info.get("name") or tid.replace("_", " ").title(), "about": info.get("about") or "", "for": info.get("for") or "", "builtin": bool(info.get("builtin")),
                    "style": deck.get("style") or "corporate", "slides": len(deck["slides"]), "poster": os.path.isfile(os.path.join(t, "poster.jpg")), "order": info.get("order", 99)})
    return sorted(out, key=lambda x: (x["order"], x["name"]))


def template_dir(tid):
    t = os.path.join(TEMPLATES, tid)
    if not re.fullmatch(r"[a-z0-9_]{1,48}", str(tid)) or not os.path.isfile(os.path.join(t, "deck.js")): raise ValueError("no such template")
    return t


def template_save(d, name, about=""):
    """Keep a deck as a template: its deck.js and the files it names."""
    if not is_deck(d): raise ValueError("this story is not a presentation")
    tid = template_id(name)
    if not tid: raise ValueError("give the template a name")
    deck = read(d); t = os.path.join(TEMPLATES, tid); k = 2
    while os.path.exists(t): t = os.path.join(TEMPLATES, f"{tid[:44]}_{k}"); k += 1
    os.makedirs(t); page = os.path.join(d, "page")
    for f in files_used(deck):
        if os.path.isfile(os.path.join(page, f)) and PAGE_FILE.match(f): shutil.copyfile(os.path.join(page, f), os.path.join(t, f))
    shutil.copyfile(os.path.join(page, "deck.js"), os.path.join(t, "deck.js"))
    if os.path.isfile(os.path.join(page, "poster.jpg")): shutil.copyfile(os.path.join(page, "poster.jpg"), os.path.join(t, "poster.jpg"))
    json.dump({"name": str(name)[:80], "about": str(about)[:300]}, open(os.path.join(t, "template.json"), "w", encoding="utf-8"), indent=2)
    return os.path.basename(t)


def template_add(source, name=None):
    """Bring a template in from a .zip or a folder made elsewhere. Only its deck.js (which must be plain data) and its pictures,
    videos and sounds are taken: never code."""
    files = {}
    if os.path.isdir(source):
        for f in os.listdir(source):
            if os.path.isfile(os.path.join(source, f)): files[f] = open(os.path.join(source, f), "rb").read()
    elif zipfile.is_zipfile(source):
        with zipfile.ZipFile(source) as z:
            infos = [i for i in z.infolist() if not i.is_dir() and i.file_size < 90_000_000]
            decks = [i.filename for i in infos if os.path.basename(i.filename) == "deck.js"]
            if not decks: raise ValueError("the zip has no deck.js")
            base = os.path.dirname(min(decks, key=len))
            if sum(i.file_size for i in infos) > 200_000_000: raise ValueError("the zip is too large")
            for i in infos:
                if os.path.dirname(i.filename) == base: files[os.path.basename(i.filename)] = z.read(i)
    else: raise ValueError("give a .zip or a folder that holds a deck.js")
    if "deck.js" not in files: raise ValueError("no deck.js was found")
    deck = parse(files["deck.js"].decode("utf-8"))
    try: info = json.loads(files.get("template.json", b"{}"))
    except ValueError: info = {}
    label = str(name or (info.get("name") if isinstance(info, dict) else "") or deck.get("title") or os.path.splitext(os.path.basename(source.rstrip("/")))[0])[:80]
    tid = template_id(label) or "template"; t = os.path.join(TEMPLATES, tid); k = 2
    while os.path.exists(t): t = os.path.join(TEMPLATES, f"{tid[:44]}_{k}"); k += 1
    os.makedirs(t)
    open(os.path.join(t, "deck.js"), "w", encoding="utf-8").write(HEADER + "window.DECK = " + json.dumps(deck, indent=2, ensure_ascii=False) + ";\n")
    for f, raw in files.items():
        if f.rsplit(".", 1)[-1].lower() in MEDIA and PAGE_FILE.match(f) and f != "deck.js": open(os.path.join(t, f), "wb").write(raw)
    json.dump({"name": label, "about": str(info.get("about") or "")[:300] if isinstance(info, dict) else ""}, open(os.path.join(t, "template.json"), "w", encoding="utf-8"), indent=2)
    return os.path.basename(t)


def template_use(tid, d, title=""):
    """Start a deck from a template: its slides and pictures replace what the deck holds."""
    t = template_dir(tid); page = os.path.join(d, "page")
    if not is_deck(d): raise ValueError("this story is not a presentation")
    for f in os.listdir(t):
        if f not in ("deck.js", "template.json", "poster.jpg") and f.rsplit(".", 1)[-1].lower() in MEDIA and PAGE_FILE.match(f): shutil.copyfile(os.path.join(t, f), os.path.join(page, f))
    deck = parse(open(os.path.join(t, "deck.js"), encoding="utf-8").read())
    if title: deck["title"] = title
    write(d, deck)
    if os.path.isfile(os.path.join(t, "poster.jpg")): shutil.copyfile(os.path.join(t, "poster.jpg"), os.path.join(page, "poster.jpg"))
    return deck


def template_delete(tid):
    t = template_dir(tid)
    try: builtin = json.load(open(os.path.join(t, "template.json"), encoding="utf-8")).get("builtin")
    except (OSError, ValueError): builtin = False
    if builtin: raise ValueError("this template comes with story-forge; it is not deleted from here")
    shutil.rmtree(t)


# ---- one file to send: the whole deck, its pictures and its sound inside a single .html

def single(d):
    page = os.path.join(d, "page"); deck = read(d); html = open(os.path.join(page, "index.html"), encoding="utf-8").read()
    names = files_used(deck) + [x["file"] for x in narration(d).values()]; files = {}; skipped = []
    for f in names:
        p = os.path.join(page, f)
        if not os.path.isfile(p): continue
        if os.path.getsize(p) > 60_000_000: skipped.append(f); continue
        files[f] = f"data:{mimetypes.guess_type(f)[0] or 'application/octet-stream'};base64," + base64.b64encode(open(p, "rb").read()).decode()
    inline = lambda f: open(os.path.join(page, f), encoding="utf-8").read().replace("</script", "<\\/script")
    html = re.sub(r'<link rel="stylesheet" href="([\w.-]+)">', lambda m: "<style>" + open(os.path.join(page, m.group(1)), encoding="utf-8").read() + "</style>", html)
    html = re.sub(r'<script src="([\w.-]+)"></script>', lambda m: "<script>" + (("window.DECK_FILES = " + json.dumps(files).replace("</", "<\\/") + ";\n") if m.group(1) == "engine.js" else "") + inline(m.group(1)) + "</script>" if os.path.isfile(os.path.join(page, m.group(1))) else "", html)
    html = html.replace("<title>Presentation</title>", "<title>" + str(deck.get("title") or "Presentation").replace("&", "&amp;").replace("<", "&lt;") + "</title>")
    out = os.path.join(d, "build", "deck"); os.makedirs(out, exist_ok=True); out = os.path.join(out, os.path.basename(d.rstrip("/")) + ".html")
    open(out, "w", encoding="utf-8").write(html)
    return out, skipped


def tool(d, what, style=None, *more):
    """Run decktool.py through uv (which supplies the browser driver, Pillow, ffmpeg and the PowerPoint writer) for this deck."""
    uv = shutil.which("uv")
    if not uv: sys.exit("uv is needed to check or export a presentation (https://docs.astral.sh/uv/). The page itself plays without it.")
    if not is_deck(d): sys.exit(f"{d} is not a presentation (it needs page/index.html, deck.js and engine.js)")
    if style and style != "all" and style not in STYLES: sys.exit(f"no such style; choose one of: {', '.join(STYLES)}, or all")
    needs = NEEDS + (("python-pptx",) if what == "pptx" else ()) + (("imageio-ffmpeg",) if what in ("audio", "video", "clip") else ())
    cmd = [uv, "run", "--quiet", "--no-project"] + [x for n in needs for x in ("--with", n)] + ["python", TOOL, d, what, style or "-", *[str(m) for m in more]]
    code = subprocess.run(cmd).returncode
    if code: sys.exit(code)
