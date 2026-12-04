"""The character library: characters made once and reused in any story, of any kind. Standard library only.

A character is library/characters/<id>.json, with its portrait beside it as <id>.png:

  name        what it is called
  about       who it is: personality, how it talks, what it wants (plain words; the agents read this)
  appearance  what it looks like, in words (what a 2D drawing or a story book goes by)
  kind, look, scale   its jointed 3D body for films, as under "cast" in a story (see castinfo.py); kind "" means it has none
  voice       a voice as under "voices" in a story: {"engine": "piper" | "flite" | "elevenlabs", "voice": ..., "stretch", "pitch"}
  source      where it came from, if it was pulled from the web: {"title", "url", "credit", "license"}

Everything else it owns is in the folder library/characters/<id>/, which is never committed (it can hold people's photos):

  refs/       reference pictures: uploads, frames of a video, pictures pulled from the web
  model.glb   a mesh somebody supplied (uploaded or pulled from a link)
  art.png     a 2D picture somebody supplied (also .jpg or .webp)
  view.glb    the 3D model the studio shows, exported from the body or the mesh by `storyforge character picture`
  sprite.png  the character cut out on a clear background, rendered the same way: its 2D form
  chat.json   the conversation in which it was designed

So one character has up to three forms, and `use()` gives each kind of story the one it can take:
a film gets the jointed body (or the mesh as a statue, or the picture as a standing card), a story book or a
skill's page gets the cut-out picture and the model as files, a cinematic story gets the description to draw from.
"""
import json, os, re, shutil, time

from . import castinfo

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LIB = os.path.join(REPO, "library", "characters")
ID = re.compile(r"^[a-z0-9_]{1,48}$")
REF = re.compile(r"^[a-z0-9_]{1,60}\.(jpg|png|webp)$")
MAGIC = {"jpg": b"\xff\xd8", "png": b"\x89PNG", "webp": b"RIFF", "glb": b"glTF"}
ART = ("art.png", "art.jpg", "art.webp")
FILES = re.compile(r"^(refs/[a-z0-9_]{1,60}\.(jpg|png|webp)|model\.glb|view\.glb|sprite\.png|art\.(png|jpg|webp))$")       # what the studio may serve
FIELDS = ("name", "about", "appearance", "kind", "look", "scale", "voice", "volume", "source", "from")
AGENT = "story-forge/0.2 (character library)"


def slug(text):
    return re.sub(r"[^a-z0-9]+", "_", str(text).lower()).strip("_")[:48] or "character"


def record(cid):
    if not ID.match(cid or ""): raise ValueError("that is not a character in the library")
    return os.path.join(LIB, cid + ".json")


def folder(cid, *parts):
    record(cid)
    return os.path.join(LIB, cid, *parts)


def exists(cid):
    return bool(ID.match(cid or "")) and os.path.isfile(os.path.join(LIB, cid + ".json"))


def art(cid):
    """The 2D picture somebody supplied for this character, or None."""
    return next((folder(cid, f) for f in ART if os.path.isfile(folder(cid, f))), None)


def refs(cid):
    d = folder(cid, "refs")
    return sorted(f for f in os.listdir(d) if REF.match(f)) if os.path.isdir(d) else []


def forms(cid, e):
    """Which forms the character has now: {"body": the jointed kind or "", "mesh": file or "", "picture": file or ""} (files are inside its folder)."""
    has = lambda f: os.path.isfile(folder(cid, f))
    a = art(cid)
    return {"body": e.get("kind") if e.get("kind") in castinfo.KINDS else "",
            "mesh": "model.glb" if has("model.glb") else "view.glb" if has("view.glb") else "",
            "picture": os.path.basename(a) if a else "sprite.png" if has("sprite.png") else ""}


def get(cid):
    """The character as the studio and the agents see it: its record plus its id, forms, reference pictures and picture."""
    p = record(cid)
    if not os.path.isfile(p): raise ValueError("that is not a character in the library")
    e = json.load(open(p)); e["id"] = cid; e["forms"] = f = forms(cid, e); e["refs"] = refs(cid)
    pic = os.path.join(LIB, cid + ".png"); stamp = lambda x: f"?t={int(os.path.getmtime(x))}"
    e["picture"] = (f"/library/characters/{cid}.png" + stamp(pic)) if os.path.isfile(pic) else \
        (f"/character-file/{cid}/{f['picture']}" + stamp(folder(cid, f["picture"]))) if f["picture"] else \
        (f"/character-file/{cid}/refs/{e['refs'][0]}" if e["refs"] else None)
    e["built"] = os.path.getmtime(folder(cid, "view.glb")) if os.path.isfile(folder(cid, "view.glb")) else 0
    return e


def everything():
    out = []
    for f in sorted(os.listdir(LIB)) if os.path.isdir(LIB) else []:
        if f.endswith(".json") and ID.match(f[:-5]):
            try: out.append(get(f[:-5]))
            except ValueError: pass
    return out


def clean(data, old=None):
    """Only the fields a character keeps, in the shapes they must have."""
    e = dict(old or {})
    for k in FIELDS:
        if k in data: e[k] = data[k]
    e["name"] = re.sub(r"\s+", " ", str(e.get("name") or "")).strip()[:60] or "Character"
    for k, n in (("about", 3000), ("appearance", 2000), ("from", 120)):
        if e.get(k) is not None: e[k] = str(e[k]).strip()[:n]
    e["kind"] = e.get("kind") if e.get("kind") in castinfo.KINDS else ""
    e["look"] = e["look"] if isinstance(e.get("look"), dict) else {}
    try: e["scale"] = max(0.3, min(3.0, float(e.get("scale") or 1)))
    except (TypeError, ValueError): e["scale"] = 1
    if not isinstance(e.get("voice"), dict) or not e["voice"].get("voice"): e.pop("voice", None)
    if not isinstance(e.get("source"), dict): e.pop("source", None)
    return {k: v for k, v in e.items() if k in FIELDS and (v not in (None, "") or k == "kind")}


def save(cid, data):
    """Change a character (only the fields given). Returns it."""
    p = record(cid); old = json.load(open(p)) if os.path.isfile(p) else {}
    os.makedirs(LIB, exist_ok=True); json.dump(clean(data, old), open(p, "w"), indent=2)
    return get(cid)


def create(name, **fields):
    """A new character under a free id made from its name."""
    base = slug(name); cid = base; k = 2
    while exists(cid): cid = f"{base[:45]}_{k}"; k += 1
    save(cid, {"name": name, **fields})
    return cid


def delete(cid):
    for f in (record(cid), os.path.join(LIB, cid + ".png")):
        if os.path.isfile(f): os.remove(f)
    shutil.rmtree(folder(cid), ignore_errors=True)


def _free(d, label, ext):
    os.makedirs(d, exist_ok=True); base = slug(label)[:50]; f = f"{base}.{ext}"; k = 2
    while os.path.exists(os.path.join(d, f)): f = f"{base}_{k}.{ext}"; k += 1
    return f


def add_file(cid, raw, ext, label="picture", what="ref"):
    """Keep a file for a character: a reference picture ("ref"), its own 2D picture ("art") or its own mesh ("model"). Returns the file's name in its folder."""
    ext = {"jpeg": "jpg"}.get(ext.lower().lstrip("."), ext.lower().lstrip("."))
    if not exists(cid): raise ValueError("that is not a character in the library")
    if what == "model":
        if ext != "glb" or not raw.startswith(MAGIC["glb"]): raise ValueError("a model must be a .glb file (binary glTF)")
        if len(raw) > 60_000_000: raise ValueError("the model is too large (60 MB at most)")
        os.makedirs(folder(cid), exist_ok=True); open(folder(cid, "model.glb"), "wb").write(raw)
        for f in ("view.glb", "sprite.png"):                       # built from the old model
            if os.path.isfile(folder(cid, f)) and not get(cid)["forms"]["body"]: os.remove(folder(cid, f))
        return "model.glb"
    if ext not in ("jpg", "png", "webp") or not raw.startswith(MAGIC[ext]): raise ValueError("a picture must be a .jpg, .png or .webp file")
    if len(raw) > 15_000_000: raise ValueError("the picture is too large (15 MB at most)")
    if what == "art":
        os.makedirs(folder(cid), exist_ok=True)
        for f in ART:
            if os.path.isfile(folder(cid, f)): os.remove(folder(cid, f))
        open(folder(cid, "art." + ext), "wb").write(raw)
        return "art." + ext
    if len(refs(cid)) >= 24: raise ValueError("a character keeps 24 reference pictures at most; remove some first")
    f = _free(folder(cid, "refs"), label, ext); open(folder(cid, "refs", f), "wb").write(raw)
    return "refs/" + f


def remove_file(cid, rel):
    if not FILES.match(rel or ""): raise ValueError("no such file")
    p = folder(cid, *rel.split("/"))
    if os.path.isfile(p): os.remove(p)


# ---- into a story

def story_kind(d):
    from . import storyfiles
    return "cinematic" if storyfiles.is_cinematic(d) else "page" if storyfiles.is_book(d) else "film"


def cast_spec(cid):
    """The character as an entry under "cast" in a film: its jointed body, else its own mesh as a statue, else its own picture as a standing card."""
    e = get(cid); name = e["name"]; rel = lambda x: os.path.relpath(folder(cid, x), REPO).replace(os.sep, "/")
    if e["forms"]["body"]: return {"kind": e["kind"], "name": name, "scale": e.get("scale", 1), "look": e.get("look") or {}}
    if os.path.isfile(folder(cid, "model.glb")): return {"kind": "file", "name": name, "scale": e.get("scale", 1), "path": rel("model.glb"), "height": 1.7}
    if art(cid): return {"kind": "picture", "name": name, "scale": e.get("scale", 1), "path": rel(os.path.basename(art(cid))), "height": 1.6}
    raise ValueError(f"{name} has no body, model or picture yet, so there is nothing to put in a film. Give them one first.")


def use(cid, story_dir):
    """Put a library character into a story, in the form that kind of story takes. Returns what was done:
    {"kind": "film" | "page" | "cinematic", "id": its id in the story, "name", "voice": bool, "files": [...], "say": a request for the story's chat}."""
    e = get(cid); f = e["forms"]; d = story_dir; cp = os.path.join(d, "story.json"); cfg = json.load(open(cp)); kind = story_kind(d); name = e["name"]
    rel = lambda x: os.path.relpath(folder(cid, x), REPO).replace(os.sep, "/")
    words = {k: e[k] for k in ("about", "appearance") if e.get(k)}
    if kind == "film":
        cast = cfg.setdefault("cast", {}); voices = cfg.setdefault("voices", {}); sid = cid[:24]; k = 2
        while sid in cast or (sid in voices and e.get("voice") and voices[sid] != e["voice"]): sid = f"{cid[:22]}{k}"; k += 1
        cast[sid] = cast_spec(cid)
        if e.get("voice"): voices[sid] = e["voice"]
        if e.get("volume") is not None: cfg.setdefault("volume", {})[sid] = e["volume"]
        out = {"id": sid, "files": [], "say": f"{name} from the character library is now in this story's cast as \"{sid}\""
               + (" with their own voice" if e.get("voice") else "") + ". Bring them into the film: " + (words.get("about") or "decide what they do from the story.")}
    else:
        chars = cfg.setdefault("characters", {}); sid = cid; files = {}
        entry = {"name": name, **words, **({"voice": e["voice"]} if e.get("voice") else {}), **({"kind": e["kind"], "look": castinfo.look_for(e["kind"], e.get("look"))} if f["body"] else {})}
        if kind == "page":                                    # a page can only load files in its own folder: copy the picture and the model in
            page = os.path.join(d, "page")
            for key, src in (("picture", f["picture"]), ("model", f["mesh"])):
                if src:
                    dst = f"char_{cid}{os.path.splitext(src)[1]}"; shutil.copyfile(folder(cid, src), os.path.join(page, dst)); files[key] = dst
            entry["files"] = files
            how = ("Their files are in the page folder: " + ", ".join(f"{v} (the {'cut-out picture, on a clear background' if k == 'picture' and f['picture'] == 'sprite.png' else k})" for k, v in files.items()) + ". ") if files else \
                "They have no picture or model yet, so draw them from the description. "
        else:                                                 # a cinematic story is drawn in code: the agent draws from the words and looks at the pictures
            look_at = [rel(f["picture"])] if f["picture"] else []
            look_at += [rel("refs/" + r) for r in e["refs"][:3]]
            if os.path.isfile(os.path.join(LIB, cid + ".png")): look_at.insert(0, f"library/characters/{cid}.png")
            entry["pictures"] = look_at
            how = ("Look at " + ", ".join(look_at) + " with the Read tool and draw them in this film's own style. ") if look_at else "Draw them from the description. "
        chars[sid] = entry
        out = {"id": sid, "files": list(files.values()), "say": f"{name} from the character library is now listed under \"characters\" in this story's story.json. "
               + how + "Bring them into the story" + (": " + words["about"] if words.get("about") else ".")}
    json.dump(cfg, open(cp, "w"), indent=2)
    return {"kind": kind, "name": name, "voice": bool(e.get("voice")), **out}


# ---- from the web

def _public(url):
    """Refuse anything but a public http(s) address (so a link cannot reach this computer or the local network)."""
    import ipaddress, socket, urllib.parse
    u = urllib.parse.urlsplit(url)
    if u.scheme not in ("http", "https") or not u.hostname: raise ValueError("the link must start with http:// or https://")
    try: infos = socket.getaddrinfo(u.hostname, u.port or (443 if u.scheme == "https" else 80))
    except OSError: raise ValueError(f"{u.hostname} could not be found") from None
    for i in infos:
        ip = ipaddress.ip_address(i[4][0])
        if not ip.is_global: raise ValueError("the link points at this computer or a private network, which is not allowed")


def fetch(url, limit=60_000_000, timeout=30):
    """Download from a public address. Returns (bytes, content type)."""
    import urllib.request, urllib.error

    class Checked(urllib.request.HTTPRedirectHandler):
        def redirect_request(self, req, fp, code, msg, headers, newurl):
            _public(newurl); return super().redirect_request(req, fp, code, msg, headers, newurl)
    _public(url)
    try:
        r = urllib.request.build_opener(Checked).open(urllib.request.Request(url, headers={"User-Agent": AGENT}), timeout=timeout)
        raw = r.read(limit + 1)
    except urllib.error.HTTPError as e: raise ValueError(f"the site answered {e.code} for that link") from None
    except (urllib.error.URLError, OSError) as e: raise ValueError(f"the link could not be opened ({getattr(e, 'reason', e)})") from None
    if len(raw) > limit: raise ValueError("the file behind that link is too large")
    return raw, (r.headers.get("Content-Type") or "").split(";")[0].strip().lower()


def sniff(raw):
    """What kind of file these bytes are, from how they start: "jpg", "png", "webp", "glb" or None."""
    return next((x for x, m in MAGIC.items() if raw.startswith(m) and (x != "webp" or raw[8:12] == b"WEBP")), None)


def pull_url(cid, url, label="from the web"):
    """Bring the picture or the .glb model behind a link into a character. Returns {"file", "what"}."""
    raw, _ = fetch(url.strip()); ext = sniff(raw)
    if not ext: raise ValueError("that link is not a picture (.jpg, .png, .webp) or a model (.glb). Open the page, copy the address of the picture itself, and try again.")
    what = "model" if ext == "glb" else "ref"
    return {"file": add_file(cid, raw, ext, label, what), "what": what}


def _wiki(lang="en", **q):
    import urllib.parse
    raw, _ = fetch(f"https://{lang}.wikipedia.org/w/api.php?" + urllib.parse.urlencode({"action": "query", "format": "json", "formatversion": 2, **q}), limit=4_000_000, timeout=20)
    return json.loads(raw).get("query") or {}


def web_search(text, lang="en"):
    """Look a character, person, animal or thing up on Wikipedia. Returns [{"title", "description", "extract", "thumb", "url"}], best first.
    The words searched for are sent to Wikipedia."""
    text = re.sub(r"\s+", " ", str(text)).strip()[:120]
    if not text: raise ValueError("say who or what to look for")
    if not re.fullmatch(r"[a-z]{2,3}", lang): lang = "en"
    q = _wiki(lang, generator="search", gsrsearch=text, gsrlimit=8, prop="pageimages|description|extracts|info", piprop="thumbnail", pithumbsize=240,
              exintro=1, explaintext=1, exsentences=2, exlimit=8, inprop="url")
    pages = sorted(q.get("pages") or [], key=lambda p: p.get("index", 99))
    return [{"title": p["title"], "description": p.get("description") or "", "extract": (p.get("extract") or "")[:400], "thumb": (p.get("thumbnail") or {}).get("source"),
             "url": p.get("fullurl") or ""} for p in pages]


def web_pull(title, lang="en", cid=None):
    """Make a character from a Wikipedia page (or add the page to the character `cid`): its opening paragraph becomes what the character is about,
    its lead picture becomes a reference picture, and where both came from, with the picture's credit and licence, is kept under "source"."""
    if not re.fullmatch(r"[a-z]{2,3}", lang): lang = "en"
    q = _wiki(lang, titles=str(title)[:200], redirects=1, prop="pageimages|extracts|info|description", piprop="thumbnail|name", pithumbsize=800, exintro=1, explaintext=1, inprop="url")
    p = next((x for x in q.get("pages") or [] if not x.get("missing")), None)
    if not p: raise ValueError(f"Wikipedia has no page called {title}")
    about = re.sub(r"\s*\n\s*", " ", p.get("extract") or "").strip()
    if len(about) > 1200: about = about[:1200].rsplit(". ", 1)[0] + "."
    src = {"title": p["title"], "url": p.get("fullurl") or "", "site": "Wikipedia", "text_license": "CC BY-SA 4.0", "pulled": time.strftime("%Y-%m-%d")}
    thumb = (p.get("thumbnail") or {}).get("source"); image = p.get("pageimage")
    if image:
        try:
            m = ((_wiki(lang, titles="File:" + image, prop="imageinfo", iiprop="extmetadata").get("pages") or [{}])[0].get("imageinfo") or [{}])[0].get("extmetadata") or {}
            strip = lambda k: re.sub(r"<[^>]+>", "", str((m.get(k) or {}).get("value") or "")).strip()[:160]
            src.update({k: v for k, v in (("credit", strip("Artist")), ("license", strip("LicenseShortName") or ("not free: used on Wikipedia under fair use" if strip("NonFree") else ""))) if v})
        except (ValueError, KeyError, IndexError): pass
    if cid: save(cid, {"source": src, **({} if get(cid).get("about") else {"about": about})})
    else: cid = create(p["title"].split(" (")[0], about=about, source=src, **({"from": "Wikipedia"}))
    note = ""
    if thumb:
        try:
            raw = fetch(thumb, limit=15_000_000)[0]; add_file(cid, raw, sniff(raw) or "", "wikipedia_" + slug(p["title"])[:30])
        except ValueError as e: note = f"The picture could not be kept ({e})."
    else: note = "That page has no picture."
    return {"id": cid, "name": get(cid)["name"], "note": note, "source": src}


# ---- the conversation in which a character is designed

def chat_load(cid):
    p = folder(cid, "chat.json")
    return json.load(open(p)) if os.path.isfile(p) else {"sessions": {}, "messages": []}


def chat_add(cid, role, text, meta=None, **extra):
    c = chat_load(cid); c["messages"].append({"role": role, "text": text, "time": time.time(), **(meta or {})}); c.update(extra)
    os.makedirs(folder(cid), exist_ok=True); json.dump(c, open(folder(cid, "chat.json"), "w"), indent=1)
    return c
