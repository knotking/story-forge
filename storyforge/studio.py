"""story-forge studio: a local browser workspace for a story - script, timeline, previews, render, ask Claude.

    python3 -m storyforge studio        then open http://127.0.0.1:8765

Serves only on this machine (127.0.0.1). Long jobs (voices, build, stills, render, Claude edits) run one at a time.
"""
import json, mimetypes, os, re, shutil, subprocess, sys, threading, time, uuid
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

from . import agents, castinfo, charfiles, cinematic, deck, models, music, pyfilm, scenefiles, share, timing, tts, youtube, storyfiles, skillfiles, voicefiles

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STORIES = os.path.join(REPO, "stories")
NAME = re.compile(r"^[A-Za-z0-9_-]{1,64}$")
AVATARS = os.path.join(REPO, "avatars")          # webcam captures; kept on this computer and out of git


SKILLS = skillfiles.SKILLS       # Claude Code project skills: the chat agent picks them up by itself (see skillfiles.py)


def sounds(name):
    """The story's own sounds (uploaded or recorded in the studio): stories/<name>/sounds/*.wav."""
    import wave
    d = os.path.join(sdir(name), "sounds"); out = []
    for f in sorted(os.listdir(d)) if os.path.isdir(d) else []:
        if f.endswith(".wav"):
            try:
                with wave.open(os.path.join(d, f)) as w: out.append({"file": "sounds/" + f, "name": f[:-4], "seconds": round(w.getnframes() / w.getframerate(), 2)})
            except Exception: pass
    return out


def save_sound(name, data):
    import base64, io, wave
    label = re.sub(r"[^a-z0-9]+", "_", (data.get("name") or "sound").lower()).strip("_")[:40] or "sound"; wav = data.get("wav") or ""
    if "," not in wav or len(wav) > 45_000_000: raise ValueError("the sound was not understood or is too long (five minutes at most)")
    raw = base64.b64decode(wav.split(",", 1)[1])
    with wave.open(io.BytesIO(raw)) as w:                                    # must be a real WAV file
        if w.getsampwidth() != 2 or w.getnframes() < 100: raise ValueError("the sound is empty")
    d = os.path.join(sdir(name), "sounds"); os.makedirs(d, exist_ok=True); f = label; k = 2
    while os.path.exists(os.path.join(d, f + ".wav")): f = f"{label}_{k}"; k += 1
    open(os.path.join(d, f + ".wav"), "wb").write(raw)
    return "sounds/" + f + ".wav"


ATTACH = os.path.join(REPO, "attachments")       # examples attached in the chat (pictures, video frames, sounds, documents); never committed
ATT_NAME = re.compile(r"^[a-z0-9_]{1,70}\.(jpg|png|webp|gif|wav|txt|md|json|pdf)$")
ATT_MAGIC = {"jpg": b"\xff\xd8", "png": b"\x89PNG", "webp": b"RIFF", "gif": b"GIF8", "wav": b"RIFF", "pdf": b"%PDF"}


def save_attachment(data):
    """Keep one example file sent from the chat box. Returns its file name inside attachments/."""
    import base64
    ext = (data.get("ext") or "").lower(); url = data.get("data") or ""
    if ext not in ("jpg", "png", "webp", "gif", "wav", "txt", "md", "json", "pdf"): raise ValueError("this kind of file cannot be attached")
    if "," not in url or len(url) > 45_000_000: raise ValueError("the file was not understood or is too large")
    raw = base64.b64decode(url.split(",", 1)[1])
    if not raw or not raw.startswith(ATT_MAGIC.get(ext, b"")): raise ValueError("the file does not look like a ." + ext + " file")
    label = re.sub(r"[^a-z0-9]+", "_", (data.get("name") or "example").lower()).strip("_")[:40] or "example"
    os.makedirs(ATTACH, exist_ok=True); f = f"{label}_{uuid.uuid4().hex[:6]}.{ext}"
    open(os.path.join(ATTACH, f), "wb").write(raw)
    return f


def attachments_for(name, items):
    """Check the attachments sent with a request. Returns (what to tell the agent, the list kept with the chat message).
    Sounds are also copied into the story's sounds folder so the agent can use them in the film."""
    lines = []; kept = []
    for it in (items or [])[:12]:
        f = str(it.get("file") or ""); label = re.sub(r"[\r\n\"]+", " ", str(it.get("label") or f))[:90]
        if not ATT_NAME.match(f) or not os.path.isfile(os.path.join(ATTACH, f)): continue
        ext = f.rsplit(".", 1)[1]; kind = "audio" if ext == "wav" else "doc" if ext in ("txt", "md", "json", "pdf") else "frame" if it.get("kind") == "frame" else "image"
        if kind == "audio":
            d = os.path.join(sdir(name), "sounds"); os.makedirs(d, exist_ok=True); shutil.copyfile(os.path.join(ATTACH, f), os.path.join(d, f))
            lines.append(f'- stories/{name}/sounds/{f}: the sound "{label}". You cannot listen to it; go by what the person says about it. '
                         f'It is already in the story\'s sounds, so it can be used as "sounds/{f}" for music, a sound effect or a spoken line.')
        else:
            what = {"image": "the picture", "frame": "a frame from the video", "doc": "the document"}[kind]
            lines.append(f'- attachments/{f}: {what} "{label}"')
        kept.append({"file": f, "kind": kind, "label": label})
    note = ("(The person attached examples to show what they mean. Open each one with the Read tool and look at it before making the change; "
            "they are examples to learn from, not files to edit:\n" + "\n".join(lines) + ")\n") if lines else ""
    return note, kept


def avatars():
    out = []
    for n in sorted(os.listdir(AVATARS)) if os.path.isdir(AVATARS) else []:
        p = os.path.join(AVATARS, n, "avatar.json")
        if os.path.exists(p):
            d = json.load(open(p)); out.append({"id": n, "name": d.get("name", n), "skin": d.get("skin"), "hair": d.get("hair"), "kind": d.get("kind"),
                                                 "built": os.path.exists(os.path.join(AVATARS, n, "preview_head.png"))})
    return out


def save_avatar(data):
    import base64
    name = (data.get("name") or "me").strip()[:40]; aid = re.sub(r"[^a-z0-9]+", "_", name.lower()).strip("_") or "me"
    lm = data.get("landmarks") or []; img = data.get("image") or ""
    if not (400 <= len(lm) <= 500) or not all(isinstance(p, list) and len(p) == 3 for p in lm): raise ValueError("no face was detected")
    if not img.startswith("data:image/png;base64,") or len(img) > 6_000_000: raise ValueError("the picture was not understood")
    d = os.path.join(AVATARS, aid); os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "face.png"), "wb").write(base64.b64decode(img.split(",", 1)[1]))
    col = lambda c: c if isinstance(c, str) and re.fullmatch(r"#[0-9a-fA-F]{6}", c) else None
    kind = data.get("kind") if data.get("kind") in castinfo.PEOPLE else "man"
    b = data.get("body") if isinstance(data.get("body"), dict) else {}          # measurements from the body points, if the body was in view
    body = {k: round(float(b[k]), 3) for k in ("shoulder", "hip", "leg", "arm") if isinstance(b.get(k), (int, float)) and 0.2 < b[k] < 4}
    if b.get("build") in ("slim", "average", "broad"): body["build"] = b["build"]
    source = data.get("source") if data.get("source") in ("photo", "video", "camera") else "camera"
    json.dump({"name": name, "kind": kind, "landmarks": [[float(v) for v in p] for p in lm], "skin": col(data.get("skin")), "hair": col(data.get("hair")),
               "body": body, "source": source, "made": time.time()}, open(os.path.join(d, "avatar.json"), "w"))
    return aid
TRASH = os.path.join(REPO, ".trash")                  # deleted stories are moved here, so a delete can be undone
QUEUE_FILE = os.path.expanduser("~/.local/share/storyforge/queue.json")


def save_queue():
    """Keep the waiting requests on disk so a restart of the studio does not lose them."""
    try:
        os.makedirs(os.path.dirname(QUEUE_FILE), exist_ok=True); json.dump(QUEUE, open(QUEUE_FILE, "w"), indent=1)
    except OSError: pass


def load_queue():
    try: QUEUE[:] = [q for q in json.load(open(QUEUE_FILE)) if isinstance(q, dict) and q.get("story") and q.get("prompt")]
    except (OSError, ValueError): pass


def trash_list():
    out = []
    for f in sorted(os.listdir(TRASH), reverse=True) if os.path.isdir(TRASH) else []:
        m = re.fullmatch(r"(.+)-(\d{8}-\d{6})", f)
        if not m or not os.path.isfile(os.path.join(TRASH, f, "story.json")): continue
        try: title = json.load(open(os.path.join(TRASH, f, "story.json"))).get("title") or m.group(1)
        except ValueError: title = m.group(1)
        out.append({"id": f, "name": m.group(1), "title": title, "when": time.mktime(time.strptime(m.group(2), "%Y%m%d-%H%M%S"))})
    return out[:30]


def delete_story(name):
    """Move a story to the trash. Refused while the studio is working on it; requests waiting for it are dropped."""
    d = sdir(name)
    with LOCK:
        if JOB["running"] and JOB["story"] == name: raise ValueError("the studio is working on this story right now; wait for it to finish, then delete it")
        QUEUE[:] = [q for q in QUEUE if q["story"] != name]; save_queue()
    os.makedirs(TRASH, exist_ok=True); tid = f"{name}-{time.strftime('%Y%m%d-%H%M%S')}"
    shutil.move(d, os.path.join(TRASH, tid))
    return tid


def restore_story(tid):
    m = re.fullmatch(r"(.+)-\d{8}-\d{6}", tid or ""); src = os.path.join(TRASH, tid or "")
    if not m or not NAME.match(m.group(1)) or not os.path.isfile(os.path.join(src, "story.json")): raise ValueError("that story is not in the trash")
    name = m.group(1); k = 2
    while os.path.exists(os.path.join(STORIES, name)): name = f"{m.group(1)[:44]}_{k}"; k += 1
    shutil.move(src, os.path.join(STORIES, name))
    return name


QUEUE = []          # chat requests sent while the studio was busy: [{"id", "story", "prompt", "shown", "agent"}], run in order
JOB = {"running": False, "title": "", "log": "", "code": None, "story": "", "character": "", "scene": "", "steps": [], "stages": []}
LOCK = threading.Lock()


def sdir(name):
    if not NAME.match(name) or not os.path.isfile(os.path.join(STORIES, name, "story.json")):
        raise KeyError(name)
    return os.path.join(STORIES, name)


def chat_path(name):
    return os.path.join(sdir(name), "build", "chat.json")


def chat_load(name):
    p = chat_path(name)
    return json.load(open(p)) if os.path.exists(p) else {"session": None, "messages": []}


def chat_add(name, role, text, meta=None, **extra):
    c = chat_load(name); c["messages"].append({"role": role, "text": text, "time": time.time(), **(meta or {})}); c.update(extra)
    os.makedirs(os.path.dirname(chat_path(name)), exist_ok=True); json.dump(c, open(chat_path(name), "w"), indent=1)
    return c


def playable(path):
    """True once an MP4 is complete: a file still being rendered has no 'moov' section yet."""
    try:
        size = os.path.getsize(path)
        with open(path, "rb") as f:
            pos = 0
            while pos + 8 <= size:
                f.seek(pos); head = f.read(16); n = int.from_bytes(head[:4], "big"); kind = head[4:8]
                if n == 1: n = int.from_bytes(head[8:16], "big")
                if kind == b"moov": return True
                if n < 8: return False
                pos += n
    except OSError:
        pass
    return False


JOB_NOTES = {"previs": ("The gray-box previs is ready: one reference clip and start frame per shot, plus a prompt sheet, in the Share tab.",
                        "The previs could not be made; open Details below the film to see why."),
             "avatar": ("Your avatar is built. Its pictures are under Studio → People; in a story's Characters tab, choose it under \"face\" on any person to put it in a story.",
                        "The avatar could not be built; open Details below the film to see why."),
             "version": ("The preview now shows that version.", "The story is back to that version, but the preview could not be rebuilt; open Details."),
             "undo": ("Undone. The preview shows the story as it was before.", "The change was undone, but the preview could not be rebuilt; open Details."),
             "preview": ("The preview is rebuilt.", "The preview could not be rebuilt; open Details below the film to see why."),
             "render": ("The full-quality video is ready. Press Play to watch it.", "The render failed; open Details below the film to see why."),
             "cinematic": ("The film is made again with your changes. If you had a video file, it is now older than the film: render it again to match.", "The film could not be made again; open Details below it to see why."),
             "pyfilm": ("The film is made again with the new voice. Press play to hear it.", "The film could not be made again; open Details below it to see why."),
             "cine-render": ("The video file is ready. Press Download video under the film.", "The video could not be rendered; open Details below the film to see why."),
             "cast": ("The character pictures are updated.", "The character pictures could not be made; open Details to see why."),
             "voices": ("Voices, music and sound effects are regenerated.", "The voices could not be generated; open Details to see why.")}


def snapshot(name, what=""):
    """Before a chat change: keep the story as an automatic version (so the change can be undone) and its preview frames (to compare)."""
    d = sdir(name); before = os.path.join(d, "build", "stills_before"); shutil.rmtree(before, ignore_errors=True)
    if os.path.isdir(os.path.join(d, "build", "stills")): shutil.copytree(os.path.join(d, "build", "stills"), before)
    return version_save(name, f"Before: {what}" if what else "Before a change", auto=True)


def undo(name):
    """Put the story back to how it was before the most recent chat change that has not been undone."""
    d = sdir(name); c = chat_load(name)
    for m in reversed(c["messages"]):
        if m.get("snapshot") and not m.get("undone"):
            snap = m["snapshot"]
            if isinstance(snap, int): storyfiles.replace_parts(os.path.join(d, "build", "history", f"{snap:03d}"), d, only_present=True)      # copies kept before versions existed
            else:
                src = version_path(name, snap)
                if not src: raise ValueError("the copy from before that change is no longer kept, so it cannot be undone")
                storyfiles.replace_parts(src, d)
            m["undone"] = True; c["messages"].append({"role": "note", "text": f"Undid: {m['text'][:120]}", "time": time.time()})
            json.dump(c, open(chat_path(name), "w"), indent=1)
            return True
    return False


VERSION_ID = re.compile(r"^[va]\d{3}$")       # v001: saved by the person, kept with the story. a001: kept automatically before a chat change.
AUTO_KEPT = 20


def version_roots(name):
    return {"v": os.path.join(sdir(name), "versions"), "a": os.path.join(sdir(name), "build", "versions")}


def version_path(name, vid):
    p = os.path.join(version_roots(name)[vid[0]], vid) if VERSION_ID.match(str(vid or "")) else ""
    return p if p and os.path.isfile(os.path.join(p, "version.json")) else ""


def version_list(name):
    """Every kept version of a story, newest first: the ones the person saved and the automatic ones behind Undo."""
    out = []
    for vd in version_roots(name).values():
        for v in os.listdir(vd) if os.path.isdir(vd) else []:
            try: m = json.load(open(os.path.join(vd, v, "version.json")))
            except (OSError, ValueError): continue
            out.append({"id": v, "label": m.get("label") or v, "when": m.get("when", 0), "auto": v[0] == "a"})
    return sorted(out, key=lambda v: -v["when"])


def version_save(name, label="", auto=False):
    """Keep a copy of the story as it is now, to come back to later. Returns the new version's id."""
    k = "a" if auto else "v"; vd = version_roots(name)[k]; os.makedirs(vd, exist_ok=True)
    have = sorted(x for x in os.listdir(vd) if VERSION_ID.match(x)); n = 1 + (int(have[-1][1:]) if have else 0)
    if n > 999: raise ValueError("this story has too many versions; delete some first")
    dst = os.path.join(vd, f"{k}{n:03d}"); os.makedirs(dst); storyfiles.copy_parts(sdir(name), dst)
    label = re.sub(r"\s+", " ", str(label or "")).strip()[:60] or f"Version {n}"
    json.dump({"label": label, "when": time.time()}, open(os.path.join(dst, "version.json"), "w"))
    if auto:
        for old in have[:max(0, len(have) + 1 - AUTO_KEPT)]: shutil.rmtree(os.path.join(vd, old), ignore_errors=True)
    return f"{k}{n:03d}"


def version_restore(name, vid):
    """Make the story what it was in a kept version. The story as it is now is kept first, as an automatic version."""
    src = version_path(name, vid)
    if not src: raise ValueError("that version was not found")
    label = json.load(open(os.path.join(src, "version.json"))).get("label") or vid
    version_save(name, f"Before going back to “{label}”"[:60], auto=True)
    storyfiles.replace_parts(version_path(name, vid), sdir(name))
    try: chat_add(name, "note", f"Went back to the version “{label}”. The story as it was just before is kept as a version too.")
    except Exception: pass
    return label


def version_delete(name, vid):
    src = version_path(name, vid)
    if not src: raise ValueError("that version was not found")
    shutil.rmtree(src)


LIB = os.path.join(REPO, "library")        # the shared library: characters, scenes and music saved once and reused in any story
LIB_ID = re.compile(r"^[a-z0-9_]{1,48}$")


def lib_id(text):
    return re.sub(r"[^a-z0-9]+", "_", str(text).lower()).strip("_")[:48] or "item"


def lib_list():
    out = {"characters": charfiles.everything(), "scenes": scenefiles.everything(), "voices": voicefiles.everything(), "music": []}          # characters: see charfiles.py; scenes: see scenefiles.py (each has its own page)
    for e in out["scenes"]: e["set_label"] = scenefiles.SETS[e["set"]]["label"]
    for kind in ("music",):
        d = os.path.join(LIB, kind)
        for f in sorted(os.listdir(d)) if os.path.isdir(d) else []:
            if not f.endswith(".json"): continue
            try: e = json.load(open(os.path.join(d, f)))
            except ValueError: continue
            e["id"] = f[:-5]
            if kind == "music" and e.get("file"): e["url"] = f"/library/music/{e['id']}.wav"
            out[kind].append(e)
    return out


def lib_save(data):
    """Save a story's character (with its voice and picture) or its music into the shared library. Saving the same name again updates it."""
    story = data.get("story") or ""; d = sdir(story); cfg = json.load(open(os.path.join(d, "story.json"))); kind = data.get("type")
    if kind == "character":
        cid = data.get("cast"); spec = (cfg.get("cast") or {}).get(cid)
        if not spec: raise ValueError("that character is not in this story (save the Characters tab first)")
        if spec.get("kind") in ("file", "picture"): raise ValueError("this character is a model or picture file; add that file on the Characters page instead")
        name = spec.get("name") or cid.title(); lid = lib_id(name); dd = os.path.join(LIB, "characters")
        entry = {"name": name, "kind": spec["kind"], "scale": spec.get("scale", 1), "look": spec.get("look") or {}, "from": cfg.get("title") or story}
        if cid in (cfg.get("voices") or {}): entry["voice"] = cfg["voices"][cid]
        if cid in (cfg.get("volume") or {}): entry["volume"] = cfg["volume"][cid]
        charfiles.save(lid, entry)                      # saving the same name again updates it and keeps what the library added (who they are, pictures)
        pic = os.path.join(d, "build", "cast", f"{cid}_front.png")
        if os.path.isfile(pic): shutil.copyfile(pic, os.path.join(dd, lid + ".png"))
        return {"id": lid, "name": name}
    if kind == "music":
        m = cfg.get("music")
        if not m: raise ValueError("this story has no music to save")
        name = re.sub(r"\s+", " ", str(data.get("name") or "")).strip()[:60] or (f"{m.get('style', 'tune').replace('_', ' ').title()} in {m.get('key', 'C')}" if m.get("engine", "synth") == "synth"
                                                                           else os.path.splitext(os.path.basename(m.get("file", "tune")))[0].replace("_", " ").title())
        lid = lib_id(name); dd = os.path.join(LIB, "music"); os.makedirs(dd, exist_ok=True); entry = {"name": name, "from": cfg.get("title") or story, "music": dict(m)}
        if m.get("engine") == "file":
            src = os.path.join(d, m["file"])
            if not os.path.isfile(src): raise ValueError("the music file of this story is missing")
            shutil.copyfile(src, os.path.join(dd, lid + ".wav")); entry["file"] = lid + ".wav"; entry["music"] = {"engine": "file", "volume": m.get("volume", 0.3)}
        json.dump(entry, open(os.path.join(dd, lid + ".json"), "w"), indent=2)
        return {"id": lid, "name": name}
    raise ValueError("unknown kind of library item")


def lib_use(data):
    """Put a library character (and its voice) or library music into a story's story.json."""
    story = data.get("story") or ""; d = sdir(story); cp = os.path.join(d, "story.json"); cfg = json.load(open(cp)); kind = data.get("type"); lid = data.get("id") or ""
    folder = {"character": "characters", "music": "music"}.get(kind)
    if not folder or not LIB_ID.match(lid) or not os.path.isfile(os.path.join(LIB, folder, lid + ".json")): raise ValueError("that is not in the library")
    e = json.load(open(os.path.join(LIB, folder, lid + ".json")))
    if kind == "character":
        r = charfiles.use(lid, d)
        return {"cast": r["id"], **r}
    else:
        m = dict(e.get("music") or {})
        if e.get("file"):
            sd = os.path.join(d, "sounds"); os.makedirs(sd, exist_ok=True); shutil.copyfile(os.path.join(LIB, "music", e["file"]), os.path.join(sd, e["file"]))
            m = {"engine": "file", "file": "sounds/" + e["file"], "volume": m.get("volume", 0.3)}
        cfg["music"] = m; out = {"name": e.get("name") or lid}
    json.dump(cfg, open(cp, "w"), indent=2)
    return out


def lib_delete(data):
    folder = {"character": "characters", "scene": "scenes", "music": "music"}.get(data.get("type")); lid = data.get("id") or ""
    if data.get("type") == "voice": return voicefiles.delete(lid)
    if not folder or not LIB_ID.match(lid): raise ValueError("that is not in the library")
    if folder == "characters": return charfiles.delete(lid)
    if folder == "scenes":
        if JOB["running"] and JOB.get("scene") == lid: raise ValueError("this scene is being worked on; delete it when that is done")
        return scenefiles.delete(lid)
    for ext in (".json", ".png", ".wav"):
        f = os.path.join(LIB, folder, lid + ext)
        if os.path.isfile(f): os.remove(f)


PAGE_PORT = 8766                 # interactive pages are served from their own address, so a page cannot reach the studio's own data
PAGE_FILE = storyfiles.PAGE_FILE


def page_dir(name):
    return os.path.join(STORIES, name, "page")


def has_page(name):
    return os.path.isfile(os.path.join(page_dir(name), "index.html"))


def save_page(name, files):
    """Keep an interactive web page (its .html and the files it needs) inside a story. The page then plays in the story board as it is."""
    import base64
    items = []; total = 0
    for f in (files or [])[:60]:
        fn = os.path.basename(str(f.get("name") or "")).replace(" ", "_"); url = f.get("data") or ""
        if not PAGE_FILE.match(fn) or "," not in url: raise ValueError(f"'{fn or 'a file'}' cannot be part of a page (use .html with its .js, .css, pictures and sounds)")
        raw = base64.b64decode(url.split(",", 1)[1]); total += len(raw)
        if total > 60_000_000: raise ValueError("the page is too large (60 MB at most)")
        items.append((fn, raw))
    pages = [fn for fn, _ in items if fn.endswith(".html")]
    if not pages: raise ValueError("choose the page's .html file")
    entry = "index.html" if "index.html" in pages else pages[0]
    d = page_dir(name); os.makedirs(d, exist_ok=True)
    for fn, raw in items: open(os.path.join(d, "index.html" if fn == entry else fn), "wb").write(raw)


def story_kind(name):
    """What the chat agent is told the story is: False (a film), "clay" (a film in the Claymation look), "timeline" (a Tech timeline film),
    True (a story book), "cinematic",
    or the kind a skill adds as {"skill", "label"}."""
    d = sdir(name)
    if storyfiles.is_cinematic(d): return "cinematic"
    if not has_page(name):
        try: cfg = json.load(open(os.path.join(d, "story.json")))
        except (OSError, ValueError): return False
        return "timeline" if cfg.get("genre") == "timeline" else "clay" if cfg.get("style") == "clay" else False
    try: k = skillfiles.kind_of(json.load(open(os.path.join(d, "story.json"))).get("kind"))
    except (OSError, ValueError): k = None
    return {"skill": k["id"], "label": k["label"]} if k else True


def story_cards():
    """Every story as the home screen shows it: title, a picture, how big it is and when it last changed; newest first."""
    out = []
    for n in os.listdir(STORIES):
        d = os.path.join(STORIES, n); f = os.path.join(d, "story.json")
        if not os.path.isfile(f): continue
        try: cfg = json.load(open(f))
        except ValueError: cfg = {}
        sd = os.path.join(d, "build", "stills"); stills = sorted(x for x in os.listdir(sd) if x.endswith(".png")) if os.path.isdir(sd) else []
        changed = max(os.path.getmtime(f), os.path.getmtime(os.path.join(d, "scene.py")) if os.path.isfile(os.path.join(d, "scene.py")) else 0)
        out.append({"name": n, "title": cfg.get("title") or n.replace("_", " "), "lines": len(cfg.get("lines") or []), "cast": len(cfg.get("cast") or []),
                    "thumb": f"/poster/{n}" if os.path.isfile(os.path.join(d, "page", "poster.jpg")) else f"/file/{n}/stills/{stills[len(stills) // 2]}" if stills else None,
                    "changed": max(changed, os.path.getmtime(os.path.join(d, "page", "index.html")) if has_page(n) else 0), "page": has_page(n), "cinematic": storyfiles.is_cinematic(d), "style": cfg.get("style") if cfg.get("style") == "clay" and not has_page(n) else None, "genre": cfg.get("genre") if cfg.get("genre") == "timeline" and not has_page(n) else None, "made": (skillfiles.kind_of(cfg.get("kind")) or {}).get("label") if has_page(n) else None,
                    "video": playable(os.path.join(d, "build", n + ".mp4"))})
    return sorted(out, key=lambda c: -c["changed"])


def slug(text):
    words = re.findall(r"[a-z0-9]+", text.lower()); stop = {"a", "an", "the", "and", "who", "that", "of", "to", "in", "on", "with", "about", "story"}
    base = "_".join([w for w in words if w not in stop][:4]) or "new_story"; name = base[:48]; k = 2
    while os.path.exists(os.path.join(STORIES, name)): name = f"{base[:44]}_{k}"; k += 1
    return name


def claude_reader(state):
    """Turn Claude Code's event stream into short progress lines and the final reply."""
    def on_line(line):
        try: ev = json.loads(line)
        except ValueError: return line
        if ev.get("type") == "assistant":
            for blk in ev.get("message", {}).get("content", []):
                if blk.get("type") == "tool_use":
                    i = blk.get("input", {}); what = i.get("file_path") or i.get("command") or i.get("pattern") or ""
                    if blk["name"] in ("Read", "Edit", "Write"): what = os.path.basename(what)
                    state["steps"].append(f"{VERBS.get(blk['name'], blk['name'])} {what[:70]}".strip())
                elif blk.get("type") == "text" and blk.get("text", "").strip():
                    state["said"] = blk["text"].strip(); state["steps"].append(state["said"][:140])
        elif ev.get("type") == "result":
            state["reply"] = ev.get("result") or ""
        return None
    return on_line


def load(name):
    d = sdir(name); b = os.path.join(d, "build"); cfg = json.load(open(os.path.join(d, "story.json")))
    if has_page(name):                                  # a story book: the interactive page is the whole story, there is no film
        msgs = chat_load(name)["messages"]
        if storyfiles.is_cinematic(d):          # a cinematic story also has settings to change (voice-over, look, levels) and a video to render and download
            vp = os.path.join(b, name + ".mp4"); vid = playable(vp)
            return dict(name=name, cfg=cfg, book=True, cinematic=cinematic.settings(d), versions=version_list(name), page=f"{name}/index.html", page_port=PAGE_PORT, page_mtime=os.path.getmtime(os.path.join(page_dir(name), "index.html")),
                        scene="", fps=24, timeline=[], sfx=[], music=False, end=0, sounds=[], chat=msgs, usage=usage(msgs), exports={}, portraits=[], stills=[],
                        stills_before=[], video=vid, video_mtime=os.path.getmtime(vp) if vid else 0, previs=None, draft=False, draft_mtime=0, voices_stale=False)
        return dict(name=name, cfg=cfg, book=True, pyfilm=pyfilm.settings(d) if pyfilm.is_pyfilm(d) else None, versions=version_list(name), page=f"{name}/index.html", page_port=PAGE_PORT, page_mtime=os.path.getmtime(os.path.join(page_dir(name), "index.html")),
                    scene="", fps=24, timeline=[], sfx=[], music=False, end=0, sounds=[], chat=msgs, usage=usage(msgs), exports={}, portraits=[], stills=[],
                    stills_before=[], video=False, video_mtime=0, previs=None, draft=False, draft_mtime=0, voices_stale=False)
    mpath = os.path.join(b, "audio", "manifest.json"); manifest = json.load(open(mpath)) if os.path.exists(mpath) else []
    xpath = os.path.join(b, "audio", "mix.json"); mix = json.load(open(xpath)) if os.path.exists(xpath) else {}
    T, D, END = timing.timeline(manifest, cfg) if manifest else ({}, {}, 0.0)
    stills = sorted(os.listdir(os.path.join(b, "stills"))) if os.path.isdir(os.path.join(b, "stills")) else []

    video = os.path.join(b, name + ".mp4"); draft = os.path.join(b, name + "_draft.mp4")
    done = playable
    return dict(name=name, cfg=cfg, scene=open(os.path.join(d, "scene.py")).read(), fps=cfg.get("fps", 24),
                timeline=[dict(id=m["id"], voice=m["voice"], text=m["text"], start=T[m["id"]], seconds=m["seconds"]) for m in manifest],
                sfx=[dict(name=s["name"], at=s["at"]) for s in mix.get("sfx", [])], music=bool(mix.get("music")), end=END, sounds=sounds(name),
                chat=chat_load(name)["messages"], usage=usage(chat_load(name)["messages"]),
                exports={k: dict(ready=playable(os.path.join(b, "export", f"{name}_{v['shape']}.mp4")), file=f"export/{name}_{v['shape']}.mp4",
                                 warnings=share.warnings(k, END) if END else []) for k, v in share.PLATFORMS.items()},
                portraits=sorted(os.listdir(os.path.join(b, "cast"))) if os.path.isdir(os.path.join(b, "cast")) else [], stills=stills, stills_before=sorted(os.listdir(os.path.join(b, "stills_before"))) if os.path.isdir(os.path.join(b, "stills_before")) else [],
                video=done(video), video_mtime=os.path.getmtime(video) if done(video) else 0,
                previs=json.load(open(os.path.join(b, "previs", "shots.json"))) if os.path.exists(os.path.join(b, "previs", "shots.json")) else None,
                draft=done(draft), draft_mtime=os.path.getmtime(draft) if done(draft) else 0,
                book=False, page="", versions=version_list(name),
                voices_stale=[l["text"] for l in cfg.get("lines", [])] != [m["text"] for m in manifest])


def preview_frames(name):
    shutil.rmtree(os.path.join(sdir(name), "build", "stills"), ignore_errors=True)       # start the filmstrip afresh
    s = load(name); fps = s["fps"]
    fr = sorted({int(round((l["start"] + l["seconds"] / 2) * fps)) + 1 for l in s["timeline"]} | {1})
    return ",".join(map(str, fr))


# The workflow's stages: what each is called, and how many seconds it usually takes until this story has its own timings.
STAGES = {"cine": ("Cinematic film", 40), "pyfilm": ("Voice and film", 60), "agent": ("Writing", 150), "voices": ("Voices and sound", 12), "cast": ("Character pictures", 10), "build": ("Building the scene", 8),
          "stills": ("Preview frames", 12), "draft": ("Draft video", 35), "render": ("Final video", 600),
          "export": ("Video for sharing", 240), "previs": ("Gray-box previs", 40), "avatar": ("Building the character", 12), "character": ("Character pictures and 3D model", 6), "scene": ("Scene picture and 3D model", 8),
          "post": ("Uploading", 60), "pack": ("Packing", 20), "deck": ("Presentation", 30)}
FRAME_LOGS = {"draft": "draft.log", "render": "render.log", "export": "export.log"}       # stages whose log counts frames as they are written


def later(key, fn):
    """A step whose command is only known when it is reached (it depends on what earlier steps made)."""
    return {"cmd": fn, "key": key}


def stage_key(step):
    if isinstance(step, dict): return step.get("key") or "agent"
    if len(step) > 4 and step[3:5] == ["character", "picture"]: return "character"
    if len(step) > 4 and step[3:5] == ["scene", "picture"]: return "scene"
    return step[3] if len(step) > 3 and step[2] == "storyforge" else "work"


def timings(story, new=None):
    """How long each stage took last time for this story (smoothed), kept in its build folder."""
    p = os.path.join(STORIES, story, "build", "timings.json") if story else ""
    try: t = json.load(open(p))
    except Exception: t = {}
    if new and p:
        for k, v in new.items(): t[k] = round(0.5 * t[k] + 0.5 * v, 1) if k in t else round(v, 1)
        try: os.makedirs(os.path.dirname(p), exist_ok=True); json.dump(t, open(p, "w"))
        except OSError: pass
    return t


def stage_fraction(story, st, now):
    """How far along a running stage is, from 0 to 1: counted from its log where possible, else from how long it usually takes."""
    b = os.path.join(STORIES, story, "build"); guess = min(0.95, (now - st["started"]) / max(1.0, st["expected"]))
    try:
        log = os.path.join(b, FRAME_LOGS.get(st["key"], st["key"] + ".log"))
        if os.path.getmtime(log) < st["started"] - 1: return guess
        if st["key"] in FRAME_LOGS:
            total = int(re.search(r"(\d+) frames", open(os.path.join(b, "build.log"), errors="replace").read()).group(1))
            with open(log, "rb") as f:
                f.seek(max(0, os.path.getsize(log) - 4000)); tail = f.read().decode(errors="replace")
            n = re.findall(r"(?:Video append frame |Fra:)(\d+)", tail)
            return min(0.99, int(n[-1]) / total) if n and total else guess
        if st["key"] == "stills" and st.get("total"):
            return min(0.99, open(log, errors="replace").read().count("Saved:") / st["total"])
    except Exception: pass
    return guess


# What the assistant is doing while it writes, worked out from the files it touches and the commands it runs.
WRITING = [("Understanding the request", None), ("Writing the script", "story.json"), ("Directing the scene", "scene.py"), ("Checking its work", "storyforge")]


def writing_phase(steps):
    """How far the assistant has got: the furthest phase whose sign has shown up in its steps (0 to 3)."""
    reached = 0
    for s in steps:
        act = s.startswith(("Editing", "Writing", "Running"))
        for i, (_, mark) in enumerate(WRITING):
            if mark and act and mark in s: reached = max(reached, i)
    return reached


def job_view():
    """The job as the page sees it: every stage with its state and percent, the overall percent and the seconds left."""
    j = dict(JOB); now = time.time(); out = []; done = left = 0.0; total = sum(s["expected"] for s in j.get("stages", [])) or 1.0
    for s in j.get("stages", []):
        f = 1.0 if s["state"] == "done" else stage_fraction(j["story"], s, now) if s["state"] == "run" else 0.0
        if s["key"] == "agent":                        # the writing stage is shown as its own four steps
            ph = writing_phase(j.get("steps", [])); n = len(WRITING)
            if s["state"] == "run": f = min(0.95, max(f, ph / n) if ph else f * 0.6)
            for i, (label, _) in enumerate(WRITING):
                state = s["state"] if s["state"] in ("done", "todo") else ("done" if i < ph else s["state"] if i == ph else "todo")
                out.append({"key": "agent", "label": label, "state": state, "percent": 100 if state == "done" else round(100 * min(0.95, max(0.0, f * n - i))) if state == "run" else 0,
                            "seconds": s.get("seconds") if i == n - 1 else None, "by": s["label"].replace("Writing with ", "")})
        else:
            out.append({"key": s["key"], "label": s["label"], "state": s["state"], "percent": round(100 * f), "seconds": s.get("seconds")})
        done += f * s["expected"]; left += (1 - f) * s["expected"] if s["state"] in ("run", "todo") else 0
    j["doing"] = (j.get("steps") or [""])[-1] if j["running"] and any(o["key"] == "agent" and o["state"] == "run" for o in out) else ""
    j["ui"] = max(os.path.getmtime(os.path.join(os.path.dirname(__file__), f)) for f in ("studio.html", "characters.html", "scenes.html", "guide.js", "welcome.js"))
    j["queue"] = [{"id": q["id"], "story": q["story"], "text": q["shown"], "attachments": q.get("attachments") or []} for q in list(QUEUE)]
    j["stages"] = out; j["percent"] = round(100 * done / total) if out else None; j["seconds_left"] = round(left) if j["running"] else 0
    return j


def start_job(title, story, steps, on_done=None, step_list=None, character="", scene=""):
    with LOCK:
        if JOB["running"]:
            return False
        usual = timings(story)
        stages = [{"key": k, "label": STAGES.get(k, (k.title(), 20))[0], "expected": usual.get(k, STAGES.get(k, ("", 20))[1]), "state": "todo"}
                  for k in map(stage_key, steps)]
        if title in agents.ALL_AGENTS and stages: stages[0]["label"] = "Writing with " + agents.ALL_AGENTS[title].label
        JOB.update(running=True, title=title, log="", code=None, story=story, character=character, scene=scene, steps=step_list if step_list is not None else [], started=time.time(), stages=stages)

    def work():
        code = 0; outputs = []; times = []
        for i, cmd in enumerate(steps):
            on_line = None; st = stages[i]
            if isinstance(cmd, dict) and cmd.get("skip") and cmd["skip"]():          # nothing this step depends on has changed
                st.update(state="done", seconds=0); outputs.append(""); times.append(0.0); continue
            if isinstance(cmd, dict): on_line = cmd.get("on_line"); cmd = cmd["cmd"]
            cmd = cmd() if callable(cmd) else cmd; text = ""; t0 = time.time()
            if st["key"] == "stills": st["total"] = cmd[-1].count(",") + 1
            st.update(state="run", started=t0)
            JOB["log"] += f"$ {' '.join(c if len(c) < 60 else c[:57] + '...' for c in cmd[:5])}\n"
            try:
                p = subprocess.Popen(cmd, cwd=REPO, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, stdin=subprocess.DEVNULL)
                for line in p.stdout:
                    shown = on_line(line) if on_line else line
                    text += line
                    if shown: JOB["log"] = (JOB["log"] + shown)[-20000:]
                code = p.wait()
            except FileNotFoundError as e:
                JOB["log"] += f"{e}\n"; code = 127
            outputs.append(text); times.append(time.time() - t0); st.update(state="fail" if code else "done", seconds=round(times[-1], 1))
            if code: break
            timings(story, {st["key"]: times[-1]})
        if on_done:
            try: on_done(outputs, code, times)
            except Exception as e: JOB["log"] += f"{e}\n"
        else:                                           # every job reports back in its story's chat
            ok_text, bad_text = JOB_NOTES.get(title, (f"Done: {title.replace('export:', 'video for ')}.", f"That did not work ({title}); open Details to see why."))
            try: chat_add(story, "note", bad_text if code else ok_text)
            except Exception: pass
        JOB.update(running=False, code=code)
        run_queue()
    threading.Thread(target=work, daemon=True).start()
    return True


def run_queue():
    """Start the next request that was sent while the studio was busy."""
    while True:
        with LOCK:
            if JOB["running"] or not QUEUE: return
            q = QUEUE.pop(0); save_queue()
        try:
            if os.path.isdir(os.path.join(STORIES, q["story"])) and ask(q["story"], q["prompt"], shown=q["shown"], agent_id=q["agent"], attachments=q.get("attachments")): return
        except Exception as e:
            try: chat_add(q["story"], "note", f"A queued request could not be started ({e}): {q['shown'][:120]}")
            except Exception: pass


def sf(*args):
    return [sys.executable, "-m", "storyforge", *args]


def preview_steps(name, voices=True, cast=True):
    """The steps that rebuild a film's preview after its script or scene changed."""
    return ([sf("voices", name)] if voices else []) + ([sf("cast", name)] if cast else []) + [sf("build", name), later("stills", lambda: sf("stills", name, preview_frames(name))), sf("draft", name)]


def ask(name, prompt, shown=None, agent_id=None, attachments=None):
    """Send a request to a coding agent for this story, then rebuild the preview. Returns False if busy."""
    agent = agents.AGENTS.get(agent_id) or agents.AGENTS[agents.agent_for("story")]
    if not agent.available(): raise FileNotFoundError(f"{agent.label} is not installed on this computer")
    c = chat_load(name); sessions = c.get("sessions", {}); first = agent.id not in sessions; session = sessions.get(agent.id) or str(uuid.uuid4())
    book = story_kind(name)
    state = agents.new_state(); text = agents.request_text(agent, name, prompt, c["messages"], first, book)

    def done(outputs, code, times, name=name):
        reply = state["reply"] or state["said"] or (outputs[0].strip()[-600:] if outputs and outputs[0].strip() else "(no reply)")
        known = agent.problem(outputs[0]) if code and outputs else None
        if known: reply = known
        elif code and len(outputs) <= 1: reply += f"\n\n{agent.label} stopped with an error; see Details."
        elif code: reply += "\n\nThe preview could not be rebuilt after this change; see Details."
        m = {**state["metrics"], "agent_seconds": round(times[0], 1) if times else 0, "preview_seconds": round(sum(times[1:]), 1), "steps": len(state["steps"])}
        chat_add(name, "claude", reply[-4000:], meta={"agent": agent.id, "metrics": m})
    steps = [{"cmd": agent.command(text, REPO, session, first), "on_line": agent.reader(state)}] + ([] if book and book not in ("clay", "timeline") else preview_steps(name))      # a story book has no film to rebuild
    with LOCK:
        if JOB["running"]: return False
    snap = snapshot(name, (shown or prompt)[:44])
    if not start_job(agent.id, name, steps, done, state["steps"]): return False
    sessions[agent.id] = session
    chat_add(name, "you", shown or prompt, meta={"snapshot": snap, "agent": agent.id, **({"attachments": attachments} if attachments else {})}, sessions=sessions)
    return True


def ask_or_queue(name, prompt, shown, agent_id=None, attachments=None):
    """Send the request now, or keep it in line if the studio is busy. Returns how many are waiting (0 when it started)."""
    with LOCK:
        if JOB["running"]:
            if len(QUEUE) >= 20: raise ValueError("twenty requests are already waiting; let some finish first")
            QUEUE.append({"id": uuid.uuid4().hex[:8], "story": name, "prompt": prompt, "shown": shown, "agent": agent_id, "attachments": attachments or []}); save_queue()
            return len(QUEUE)
    ask(name, prompt, shown=shown, agent_id=agent_id, attachments=attachments)
    return 0


# ---- presentations: the slide editor's own data (see deck.py)

DECK_RUNS = {"check": ("check", "Checked: every slide was drawn in every style.", None), "pdf": ("pdf", "The PDF is ready.", "{name}-{style}.pdf"), "pptx": ("pptx", "The PowerPoint file is ready (editable words, plain look).", "{name}.pptx"),
             "pptx-pictures": ("pptx", "The PowerPoint file is ready (every slide as an exact picture).", "{name}-pictures.pptx"), "video": ("video", "The video is ready.", "{name}.mp4"),
             "single": ("single", "The one-file copy is ready: send it, or open it in any browser.", "{name}.html"), "narrate": ("narrate", "The narrator has read every slide that has notes. Press Play with sound to hear it.", None),
             "music": ("music", "The music is under the deck. Press Play with sound to hear it.", None), "brand": ("brand", "Your brand kit is on the deck.", None),
             "clip": ("clip", "The clip is beside the deck: Insert, Video, and choose it.", None), "character": ("character", "The character's picture is beside the deck: Insert, Picture, and choose it.", None),
             "scene": ("scene", "The scene's picture is beside the deck: Insert, Picture, and choose it.", None), "upgrade": ("upgrade", "The deck has the current viewer.", None)}


def deck_view(name):
    """Everything the slide editor shows for one presentation."""
    d = sdir(name)
    if not deck.is_deck(d): raise ValueError("this story is not a presentation")
    try: data = deck.read(d); broken = ""
    except ValueError as e: data = None; broken = str(e)
    page = page_dir(name); msgs = chat_load(name)["messages"]
    files = sorted(f for f in os.listdir(page) if f.rsplit(".", 1)[-1].lower() in deck.MEDIA and PAGE_FILE.match(f) and f != "poster.jpg" and not f.startswith("say_"))
    made = sorted(f for f in os.listdir(os.path.join(d, "build", "deck")) if f.rsplit(".", 1)[-1] in ("pdf", "pptx", "mp4", "html")) if os.path.isdir(os.path.join(d, "build", "deck")) else []
    return {"name": name, "deck": data, "broken": broken, "mtime": os.path.getmtime(os.path.join(page, "deck.js")), "files": files, "narration": deck.narration(d), "exports": made, "page_port": PAGE_PORT,
            "chat": msgs, "usage": usage(msgs), "brand": deck.brand(), "music_styles": list(music.STYLES), "piper_voices": tts.piper_voices(), "presets": tts.presets(),
            "old_viewer": "storyforge deck engine" not in open(os.path.join(page, "engine.js"), encoding="utf-8").read(2000),
            "characters": [{"id": c["id"], "name": c["name"]} for c in charfiles.everything() if c.get("picture")], "scenes": [{"id": c["id"], "name": c["name"]} for c in scenefiles.everything()],
            "clips": [c["name"] for c in story_cards() if c["name"] != name and (c["video"] or os.path.isfile(os.path.join(STORIES, c["name"], "page", "film.mp4")))]}


def deck_post(self, name, what, data):
    d = sdir(name); busy = JOB["running"] and JOB.get("story") == name
    if not deck.is_deck(d): return self.send({"error": "this story is not a presentation"}, 400)
    if what == "deck-save":                               # the editor's own changes; the first of a sitting keeps a version to go back to
        if busy: return self.send({"error": "the chat is changing this deck; your edit is kept here and saved when it is done"}, 409)
        if data.get("mtime") and abs(float(data["mtime"]) - os.path.getmtime(os.path.join(d, "page", "deck.js"))) > 0.001 and not data.get("force"):
            return self.send({"error": "the deck was changed somewhere else", "changed": True}, 409)
        if data.get("first"): snapshot(name, "editing slides")
        deck.write(d, data.get("deck")); deck.upgrade(d)
        title = str((data.get("deck") or {}).get("title") or "").strip()[:80]
        if title:
            cp = os.path.join(d, "story.json"); cfg = json.load(open(cp))
            if cfg.get("title") != title: cfg["title"] = title; json.dump(cfg, open(cp, "w"), indent=2)
        return self.send({"ok": True, "mtime": os.path.getmtime(os.path.join(d, "page", "deck.js"))})
    if what == "deck-upload":
        return self.send({"ok": True, "file": deck.save_upload(d, data.get("name") or "", data.get("data") or "")})
    if what == "deck-template":
        return self.send({"ok": True, "id": deck.template_save(d, re.sub(r"\s+", " ", str(data.get("name") or "")).strip()[:80], str(data.get("about") or ""))})
    if what == "deck-run":
        cmd = str(data.get("cmd") or ""); arg = str(data.get("arg") or ""); run = DECK_RUNS.get(cmd)
        if not run: return self.send({"error": "unknown command"}, 400)
        if arg and not re.fullmatch(r"[A-Za-z0-9_-]{1,64}", arg): return self.send({"error": "not understood"}, 400)
        style = arg if arg in deck.STYLES else (deck.read(d).get("style") or "corporate")
        step = sf("deck", name, run[0], *([arg] if arg and cmd in ("music", "clip", "character", "scene") else []), *(["--style", style] if cmd in ("pdf", "pptx", "pptx-pictures", "video") else []), *(["--pictures"] if cmd == "pptx-pictures" else []),
                  *([x for k, v in (("--from", data.get("from")), ("--to", data.get("to"))) if cmd == "clip" and isinstance(v, (int, float)) for x in (k, str(v))]))
        made = run[2].format(name=name, style=style) if run[2] else None

        def done(outputs, code, times):
            tail = "\n".join(l for l in (outputs[-1] if outputs else "").strip().splitlines()[-6:])
            chat_add(name, "note", (run[1] if not code else "That did not work.") + ("\n" + tail if tail else ""), meta={"file": f"deck/{made}"} if made and not code else None)
        if not start_job("deck:" + cmd, name, [step], done): return self.send({"error": "the studio is busy; try again when it has finished"}, 409)
        return self.send({"ok": True, "file": f"deck/{made}" if made else None})


def deck_library_post(self, path, data):
    if path == "/api/templates/use":                      # a new presentation started from a template
        title = re.sub(r"\s+", " ", str(data.get("title") or "")).strip()[:80]; t = deck.template_dir(str(data.get("id") or ""))
        if not title: return self.send({"error": "give the presentation a title first"}, 400)
        name = slug(title); d = storyfiles.new_story(os.path.join(STORIES, name), "presentation", title)
        try: deck.template_use(os.path.basename(t), d, title)
        except Exception: shutil.rmtree(d, ignore_errors=True); raise
        return self.send({"ok": True, "name": name})
    if path == "/api/templates/add":                      # a template made elsewhere, as a .zip: only its deck.js (plain data) and media are taken
        import base64, tempfile
        url = str(data.get("data") or "")
        if "," not in url or len(url) > 280_000_000: return self.send({"error": "the file was not understood or is too large"}, 400)
        with tempfile.TemporaryDirectory() as tmp:
            z = os.path.join(tmp, "template.zip"); open(z, "wb").write(base64.b64decode(url.split(",", 1)[1]))
            return self.send({"ok": True, "id": deck.template_add(z, re.sub(r"\.zip$", "", os.path.basename(str(data.get("name") or "")), flags=re.I).replace("_", " ").strip()[:80] or None)})
    if path == "/api/templates/delete":
        deck.template_delete(str(data.get("id") or "")); return self.send({"ok": True})
    if path == "/api/brand":
        return self.send({"ok": True, "brand": deck.brand_save(data.get("brand") or {}, data.get("logo_name"), data.get("logo"))})
    return self.send({"error": "not found"}, 404)


# ---- the character library's own page: make a character by chat, pictures, video or from the web; give it a voice; use it in any story

def data_file(url, limit=80_000_000):
    """The bytes of a file the page sent as a data: URL."""
    import base64
    if "," not in (url or "") or len(url) > limit: raise ValueError("the file was not understood or is too large")
    return base64.b64decode(url.split(",", 1)[1])


def char_view(cid):
    e = charfiles.get(cid); c = charfiles.chat_load(cid)
    return {**e, "chat": c["messages"], "usage": usage(c["messages"])}


def char_files(cid, items, what="ref"):
    """Keep the pictures (and frames of a video) sent with a character. Returns the notes of any that could not be kept."""
    bad = []
    for it in (items or [])[:12]:
        try: charfiles.add_file(cid, data_file(it.get("data"), 22_000_000), str(it.get("ext") or ""), str(it.get("label") or "picture"), what)
        except ValueError as e: bad.append(str(e))
    return bad


def char_build_step(cid):
    """Blender makes the portrait, the cut-out and the 3D model again; skipped while the character has nothing to build."""
    def nothing():
        try: e = charfiles.get(cid)
        except ValueError: return True
        return not e["forms"]["body"] and not os.path.isfile(charfiles.folder(cid, "model.glb"))
    return {"cmd": sf("character", "picture", cid), "key": "character", "skip": nothing}


def char_ask(cid, prompt, shown=None, agent_id=None):
    """Send a request about a library character to a coding agent, then build its pictures again. Returns False if the studio is busy."""
    agent = agents.AGENTS.get(agent_id) or agents.AGENTS[agents.agent_for("character")]
    if not agent.available(): raise FileNotFoundError(f"{agent.label} is not installed on this computer")
    e = charfiles.get(cid); c = charfiles.chat_load(cid); sessions = c.get("sessions", {}); first = agent.id not in sessions; session = sessions.get(agent.id) or str(uuid.uuid4())
    brief = agents.character_brief(cid, ", ".join(castinfo.KINDS)); state = agents.new_state()
    seen = [r for r in e["refs"] if r not in c.get("seen", [])]              # reference pictures added since the assistant last looked
    note = ("(New reference pictures to look at with the Read tool before answering: " + ", ".join(f"library/characters/{cid}/refs/{r}" for r in seen) + ")\n") if seen else ""
    if agent.keeps_conversation: text = f"{brief}\n\nRequest: {note}{prompt}" if first else note + prompt
    else:
        recent = "\n".join(f"{'Person' if m['role'] == 'you' else 'Assistant'}: {m['text'][:600]}" for m in c["messages"][-6:] if m["role"] in ("you", "claude"))
        text = f"{brief}\n\n" + (f"Earlier in this conversation:\n{recent}\n\n" if recent else "") + f"Request: {note}{prompt}"

    def done(outputs, code, times):
        reply = state["reply"] or state["said"] or (outputs[0].strip()[-600:] if outputs and outputs[0].strip() else "(no reply)")
        known = agent.problem(outputs[0]) if code and outputs else None
        if known: reply = known
        elif code and len(outputs) <= 1: reply += f"\n\n{agent.label} stopped with an error."
        elif code: reply += "\n\nThe character's pictures could not be made again after this change; see Details."
        m = {**state["metrics"], "agent_seconds": round(times[0], 1) if times else 0, "preview_seconds": round(sum(times[1:]), 1), "steps": len(state["steps"])}
        if charfiles.exists(cid): charfiles.chat_add(cid, "claude", reply[-4000:], meta={"agent": agent.id, "metrics": m})
    steps = [{"cmd": agent.command(text, REPO, session, first), "on_line": agent.reader(state)}, char_build_step(cid)]
    if not start_job(agent.id, "", steps, done, state["steps"], character=cid): return False
    sessions[agent.id] = session
    charfiles.chat_add(cid, "you", shown or prompt, meta={"agent": agent.id}, sessions=sessions, seen=e["refs"])
    return True


AGENT_JOB = {"on": False, "last": ""}                   # Settings, AI agents: a tool being downloaded or removed
VOICE_CHAT = os.path.join(voicefiles.LIB, ".chat.json")
VOICE_JOB = {"on": False, "what": ""}                   # the Voices page's own work: a download, or the assistant making voices


def voice_chat(): return json.load(open(VOICE_CHAT)) if os.path.isfile(VOICE_CHAT) else {"sessions": {}, "messages": []}
def voice_chat_add(role, text, **extra):
    c = voice_chat(); c["messages"].append({"role": role, "text": text, "time": time.time()}); c.update(extra); os.makedirs(voicefiles.LIB, exist_ok=True); json.dump(c, open(VOICE_CHAT, "w"), indent=1)


def voice_view():
    def card(e): return {**e, "sample_url": f"/voice-file/{e['id']}/sample.wav" if e["sample"] else "", "recordings": [{"file": r, "url": f"/voice-file/{e['id']}/{r}"} for r in e["recordings"]]}
    return {"voices": [card(e) for e in voicefiles.everything()], "languages": voicefiles.catalog(), "piper": bool(shutil.which("piper")), "piper_voices": tts.piper_voices(),
            "flite_voices": [v for v in tts.FLITE_VOICES if v != "kal"], "eleven_voices": tts.elevenlabs_voices(), "eleven": {"key": bool(tts.elevenlabs_key()), "problem": tts.elevenlabs_problem()},
            "agents": [a.info() for a in agents.AGENTS.values()], "default_agent": agents.agent_for("voice"), "chat": voice_chat()["messages"][-30:],
            "busy": bool(JOB["running"] and VOICE_JOB["on"]), "doing": VOICE_JOB["what"] if JOB["running"] and VOICE_JOB["on"] else "", "studio_busy": bool(JOB["running"]), "last": VOICE_JOB.get("last", "")}


def voice_ask(prompt, agent_id=None):
    """Send a request about the voice library to a coding agent. Returns False if the studio is busy."""
    agent = agents.AGENTS.get(agent_id) or agents.AGENTS[agents.agent_for("voice")]
    if not agent.available(): raise FileNotFoundError(f"{agent.label} is not installed on this computer")
    c = voice_chat(); sessions = c.get("sessions", {}); first = agent.id not in sessions; session = sessions.get(agent.id) or str(uuid.uuid4()); state = agents.new_state(); brief = agents.voice_brief()
    if agent.keeps_conversation: text = f"{brief}\n\nRequest: {prompt}" if first else prompt
    else:
        recent = "\n".join(f"{'Person' if m['role'] == 'you' else 'Assistant'}: {m['text'][:600]}" for m in c["messages"][-6:])
        text = f"{brief}\n\n" + (f"Earlier in this conversation:\n{recent}\n\n" if recent else "") + f"Request: {prompt}"

    def done(outputs, code, times):
        VOICE_JOB["on"] = False
        reply = state["reply"] or state["said"] or (outputs[0].strip()[-600:] if outputs and outputs[0].strip() else "(no reply)")
        known = agent.problem(outputs[0]) if code and outputs else None
        voice_chat_add("claude", (known or reply + (f"\n\n{agent.label} stopped with an error." if code else ""))[-4000:])
    if not start_job(agent.id, "", [{"cmd": agent.command(text, REPO, session, first), "on_line": agent.reader(state)}], done, state["steps"]): return False
    VOICE_JOB.update(on=True, what="The assistant is working on your voices…"); sessions[agent.id] = session; voice_chat_add("you", prompt, sessions=sessions)
    return True


def voice_post(self, path, data):
    """Everything the Voices page asks for (the voice library and voices for other languages). Returns the answer, or None if the path is not one of these."""
    busy = lambda: {"error": "the studio is busy with something else; try again when it is done"}
    if path == "/api/voices/new":
        return {"ok": True, "voice": voicefiles.new(data.get("name"), data.get("voice"), data.get("language"), data.get("about") or "", str(data.get("source") or "made by hand"))}
    if path == "/api/voices/try":                          # hear a voice setting before keeping it
        vc = voicefiles.clean_voice(data.get("voice")); os.makedirs(voicefiles.LIB, exist_ok=True); out = os.path.join(voicefiles.LIB, ".try.wav")
        with LOCK: tts.say(str(data.get("text") or "").strip()[:300] or voicefiles.sample_text(data.get("language") or voicefiles.language_of(vc)), out, vc)
        return {"ok": True, "url": f"/voice-file/_/try.wav?t={time.time()}"}
    if path == "/api/voices/get":                          # download one Piper voice into the person's home folder: only ever from this button
        v = str(data.get("voice") or ""); cmd = voicefiles.download_command(v)
        def done(outputs, code, times): VOICE_JOB.update(on=False, last=f"{v} could not be downloaded (is the internet reachable?)" if code or v not in tts.piper_voices() else f"{v} is ready")
        if not start_job("voice", "", [cmd], done): return busy()
        VOICE_JOB.update(on=True, what=f"Downloading {v}…", last=""); return {"ok": True}
    if path == "/api/voices/remove-download":
        v = str(data.get("voice") or "")
        if v in cli_default_voices(): raise ValueError("that voice is one the studio's own stories use; it stays")
        voicefiles.remove_download(v); return {"ok": True}
    if path == "/api/voices/ask":
        prompt = str(data.get("prompt") or "").strip()
        if not prompt: return {"error": "empty request"}
        return {"ok": True} if voice_ask(prompt, data.get("agent")) else busy()
    if path == "/api/voices/newchat":
        if JOB["running"] and VOICE_JOB["on"]: return {"error": "the assistant is still working; clear the chat when it is done"}
        if os.path.isfile(VOICE_CHAT): os.remove(VOICE_CHAT)
        return {"ok": True}
    m = re.fullmatch(r"/api/voice/([a-z0-9_]{1,48})/(save|delete|sample|upload|upload-delete)", path)
    if not m: return None
    vid, what = m.groups()
    if not voicefiles.exists(vid): return {"error": "that voice is not in the library any more"}
    if what == "save": return {"ok": True, "voice": voicefiles.update(vid, data.get("name"), data.get("voice"), data.get("language"), data.get("about"))}
    if what == "delete": voicefiles.delete(vid); return {"ok": True}
    if what == "sample":
        with LOCK: voicefiles.sample(vid, data.get("text"))
        return {"ok": True, "url": f"/voice-file/{vid}/sample.wav?t={time.time()}"}
    if what == "upload": return {"ok": True, "file": voicefiles.add_recording(vid, data_file(data.get("data"), 60_000_000), str(data.get("label") or ""))}
    if what == "upload-delete": voicefiles.remove_recording(vid, str(data.get("file") or "")); return {"ok": True}


def cli_default_voices():
    from . import cli
    return set(getattr(cli, "DEFAULT_VOICES", ()))


def char_post(self, path, data):
    """Everything the Characters page asks for. Returns the answer, or None if the path is not one of these."""
    busy = lambda: {"error": "the studio is busy with something else; try again when it is done"}
    if path == "/api/characters/new":
        name = re.sub(r"\s+", " ", str(data.get("name") or "")).strip()[:60]; about = str(data.get("about") or "").strip()[:3000]
        if not name and not about: raise ValueError("give the character a name, or say who they are")
        cid = charfiles.create(name or " ".join(about.split()[:3]), about=about); bad = char_files(cid, data.get("pictures"))
        started = False
        if data.get("design") and (about or charfiles.refs(cid)):
            ask = (f"Design this new character. What the person said about them: {about or '(nothing; go by the pictures)'}\n"
                   "Choose the body, colours, shape and extras that fit, write \"about\" (who they are and how they talk) and \"appearance\" (what they look like, in words) "
                   "and suggest a voice that suits them from the ones installed.")
            try: started = char_ask(cid, ask, shown="Design this character" + (": " + about[:300] if about else " from the pictures"), agent_id=data.get("agent"))
            except FileNotFoundError: pass
        return {"ok": True, "id": cid, "designing": started, "notes": bad}
    if path == "/api/characters/web-search":
        return {"ok": True, "results": charfiles.web_search(data.get("q"), data.get("lang") or "en")}
    if path == "/api/characters/web-pull":
        r = charfiles.web_pull(data.get("title") or "", data.get("lang") or "en", cid=data.get("into") or None); started = False
        if data.get("design"):
            try: started = char_ask(r["id"], "This character was just pulled from the web. Look at the reference picture, then design them: choose the body, colours, shape and extras that come "
                                    "closest, rewrite \"about\" in your own words as two or three sentences on who they are and how they talk, write \"appearance\", and suggest a voice.",
                                    shown=f"Design {r['name']} from what was pulled from the web", agent_id=data.get("agent"))
            except FileNotFoundError: pass
        return {"ok": True, **r, "designing": started}
    if path == "/api/eleven/design":
        if not data.get("sure"): raise ValueError("designing a voice uses your ElevenLabs credits; press the button again to go ahead")
        return {"ok": True, "previews": [{"id": p["id"], "url": f"/eleven-preview/{p['id']}.mp3", "seconds": p["seconds"]} for p in tts.elevenlabs_design(data.get("description") or "", data.get("text") or "")]}
    if path == "/api/eleven/keep":
        return {"ok": True, "voice": tts.elevenlabs_keep(re.sub(r"[^A-Za-z0-9]", "", str(data.get("id") or "")), data.get("name") or "Character", data.get("description") or "")}
    if path == "/api/eleven/shared":
        return {"ok": True, "voices": tts.elevenlabs_shared(data.get("q") or "")}
    if path == "/api/eleven/add-shared":
        return {"ok": True, "voice": tts.elevenlabs_add_shared(data.get("owner") or "", data.get("id") or "", data.get("name") or "Voice")}
    if path == "/api/eleven/clone":
        import tempfile, wave, io
        if data.get("mine") is not True: raise ValueError("tick the box first: only copy your own voice, or a voice whose owner has agreed")
        with tempfile.TemporaryDirectory() as tmp:
            wavs = []
            for i, w in enumerate((data.get("wavs") or [])[:8]):
                raw = data_file(w, 45_000_000)
                with wave.open(io.BytesIO(raw)) as x:
                    if x.getnframes() < x.getframerate() * 5: raise ValueError("each recording must be at least five seconds long")
                wavs.append(os.path.join(tmp, f"sample_{i + 1}.wav")); open(wavs[-1], "wb").write(raw)
            return {"ok": True, "voice": tts.elevenlabs_clone(data.get("name") or "My voice", wavs, data.get("description") or "")}
    m = re.fullmatch(r"/api/character/([a-z0-9_]{1,48})/(save|delete|file|file-delete|link|build|ask|newchat|use|sample)", path)
    if not m: return None
    cid, what = m.groups()
    if not charfiles.exists(cid): raise ValueError("that is not a character in the library")
    mine = JOB["running"] and JOB.get("character") == cid
    if what == "save":
        e = charfiles.save(cid, data.get("character") or {}); building = bool(data.get("build")) and start_job("character", "", [char_build_step(cid)], lambda *a: None, character=cid)
        return {"ok": True, "character": e, "building": building}
    if what == "delete":
        if mine: return {"error": "this character is being worked on; delete it when that is done"}
        charfiles.delete(cid); return {"ok": True}
    if what == "file":
        f = charfiles.add_file(cid, data_file(data.get("data")), str(data.get("ext") or ""), str(data.get("label") or "picture"), data.get("what") if data.get("what") in ("ref", "art", "model") else "ref")
        building = f == "model.glb" and start_job("character", "", [char_build_step(cid)], lambda *a: None, character=cid)
        return {"ok": True, "file": f, "building": bool(building), "character": charfiles.get(cid)}
    if what == "file-delete":
        charfiles.remove_file(cid, data.get("file") or ""); return {"ok": True, "character": charfiles.get(cid)}
    if what == "link":
        r = charfiles.pull_url(cid, str(data.get("url") or ""), "from_a_link")
        building = r["what"] == "model" and start_job("character", "", [char_build_step(cid)], lambda *a: None, character=cid)
        return {"ok": True, **r, "building": bool(building), "character": charfiles.get(cid)}
    if what == "build":
        return {"ok": True} if start_job("character", "", [char_build_step(cid)], lambda *a: None, character=cid) else busy()
    if what == "ask":
        prompt = str(data.get("prompt") or "").strip()
        if not prompt: return {"error": "empty request"}
        bad = char_files(cid, data.get("pictures"))
        return {"ok": True, "notes": bad} if char_ask(cid, prompt, agent_id=data.get("agent")) else busy()
    if what == "newchat":
        if mine: return {"error": "this character is being worked on; clear its chat when that is done"}
        p = charfiles.folder(cid, "chat.json")
        if os.path.isfile(p): os.remove(p)
        return {"ok": True}
    if what == "use":
        story = data.get("story") or ""; r = charfiles.use(cid, sdir(story)); queued = None
        if data.get("ask"):                              # also ask that story's own chat to bring them in
            queued = ask_or_queue(story, r["say"], f"Bring {r['name']} from the character library into the story", data.get("agent"))
        return {"ok": True, **r, "asked": queued is not None, "queued": bool(queued)}
    if what == "sample":
        voice = data.get("voice")
        if not isinstance(voice, dict) or not voice.get("voice"): raise ValueError("choose a voice first")
        out = charfiles.folder(cid); os.makedirs(out, exist_ok=True)
        with LOCK:
            tts.say(str(data.get("text") or "").strip()[:300] or f"Hello! I am {charfiles.get(cid)['name']}. This is how I sound.", os.path.join(out, "voice_sample.wav"), voice)
        return {"ok": True, "url": f"/character-file/{cid}/voice_sample.wav?t={time.time()}"}


# ---- the scene library's own page: build a place with library characters standing in it, by hand or by chat; use it in any story

def scene_view(sid):
    e = scenefiles.get(sid); c = scenefiles.chat_load(sid)
    return {**e, "chat": c["messages"], "usage": usage(c["messages"])}


def scene_build_step(sid):
    """Blender builds the place with its characters, takes its picture and exports its 3D model."""
    return {"cmd": sf("scene", "picture", sid), "key": "scene"}


def scene_ask(sid, prompt, shown=None, agent_id=None):
    """Send a request about a library scene to a coding agent, then build its picture again. Returns False if the studio is busy."""
    agent = agents.AGENTS.get(agent_id) or agents.AGENTS[agents.agent_for("scene")]
    if not agent.available(): raise FileNotFoundError(f"{agent.label} is not installed on this computer")
    c = scenefiles.chat_load(sid); sessions = c.get("sessions", {}); first = agent.id not in sessions; session = sessions.get(agent.id) or str(uuid.uuid4())
    brief = agents.scene_brief(sid, ", ".join(scenefiles.SETS)); state = agents.new_state()
    if agent.keeps_conversation: text = f"{brief}\n\nRequest: {prompt}" if first else prompt
    else:
        recent = "\n".join(f"{'Person' if m['role'] == 'you' else 'Assistant'}: {m['text'][:600]}" for m in c["messages"][-6:] if m["role"] in ("you", "claude"))
        text = f"{brief}\n\n" + (f"Earlier in this conversation:\n{recent}\n\n" if recent else "") + f"Request: {prompt}"

    def done(outputs, code, times):
        reply = state["reply"] or state["said"] or (outputs[0].strip()[-600:] if outputs and outputs[0].strip() else "(no reply)")
        known = agent.problem(outputs[0]) if code and outputs else None
        if known: reply = known
        elif code and len(outputs) <= 1: reply += f"\n\n{agent.label} stopped with an error."
        elif code: reply += "\n\nThe scene's picture could not be made again after this change; see Details."
        m = {**state["metrics"], "agent_seconds": round(times[0], 1) if times else 0, "preview_seconds": round(sum(times[1:]), 1), "steps": len(state["steps"])}
        if scenefiles.exists(sid): scenefiles.chat_add(sid, "claude", reply[-4000:], meta={"agent": agent.id, "metrics": m})
    steps = [{"cmd": agent.command(text, REPO, session, first), "on_line": agent.reader(state)}, scene_build_step(sid)]
    if not start_job(agent.id, "", steps, done, state["steps"], scene=sid): return False
    sessions[agent.id] = session
    scenefiles.chat_add(sid, "you", shown or prompt, meta={"agent": agent.id}, sessions=sessions)
    return True


def scene_post(self, path, data):
    """Everything the Scenes page asks for. Returns the answer, or None if the path is not one of these."""
    busy = lambda: {"error": "the studio is busy with something else; try again when it is done"}
    if path == "/api/scenes/new":
        name = re.sub(r"\s+", " ", str(data.get("name") or "")).strip()[:60]; about = str(data.get("about") or "").strip()[:3000]
        if not name and not about: raise ValueError("give the scene a name, or say what the place is")
        sid = scenefiles.create(name or " ".join(about.split()[:4]), about=about, set=data.get("set") or "stage", time=data.get("time") or ""); started = False
        if data.get("design") and about:
            ask = (f"Set up this new scene. What the person said about it: {about}\n"
                   "Choose the set and time of day that fit (keep the set they chose unless it clearly does not fit), stand the characters from the character library "
                   "who belong in it at spots that read well in the picture, and rewrite \"about\" as two or three sentences on what this place is and what is going on.")
            try: started = scene_ask(sid, ask, shown="Set up this scene: " + about[:300], agent_id=data.get("agent"))
            except FileNotFoundError: pass
        building = (not started) and bool(start_job("scene", "", [scene_build_step(sid)], lambda *a: None, scene=sid))
        return {"ok": True, "id": sid, "designing": started, "building": building}
    m = re.fullmatch(r"/api/scene/([a-z0-9_]{1,48})/(save|delete|build|ask|newchat|use)", path)
    if not m: return None
    sid, what = m.groups()
    if not scenefiles.exists(sid): raise ValueError("that is not a scene in the library")
    mine = JOB["running"] and JOB.get("scene") == sid
    if what == "save":
        e = scenefiles.save(sid, data.get("scene") or {}); building = bool(data.get("build")) and bool(start_job("scene", "", [scene_build_step(sid)], lambda *a: None, scene=sid))
        return {"ok": True, "scene": e, "building": building}
    if what == "delete":
        if mine: return {"error": "this scene is being worked on; delete it when that is done"}
        scenefiles.delete(sid); return {"ok": True}
    if what == "build":
        return {"ok": True} if start_job("scene", "", [scene_build_step(sid)], lambda *a: None, scene=sid) else busy()
    if what == "ask":
        prompt = str(data.get("prompt") or "").strip()
        if not prompt: return {"error": "empty request"}
        return {"ok": True} if scene_ask(sid, prompt, agent_id=data.get("agent")) else busy()
    if what == "newchat":
        if mine: return {"error": "this scene is being worked on; clear its chat when that is done"}
        p = scenefiles.folder(sid, "chat.json")
        if os.path.isfile(p): os.remove(p)
        return {"ok": True}
    if what == "use":
        story = data.get("story") or ""; r = scenefiles.use(sid, sdir(story)); queued = None
        if data.get("ask"):                              # also ask that story's own chat to bring it in
            queued = ask_or_queue(story, r["say"], f"Bring the scene “{r['name']}” from the scene library into the story", data.get("agent"))
        return {"ok": True, **r, "asked": queued is not None, "queued": bool(queued)}


def usage(messages):
    """Totals per agent from the metrics saved with each reply."""
    out = {}
    for m in messages:
        if m.get("role") == "claude" and m.get("metrics"):
            k = m.get("agent", "claude"); t = out.setdefault(k, {"requests": 0, "agent_seconds": 0, "preview_seconds": 0, "tokens_in": 0,
                                                              "tokens_cached": 0, "tokens_out": 0, "cost_usd": 0, "steps": 0})
            t["requests"] += 1
            for f in ("agent_seconds", "preview_seconds", "tokens_in", "tokens_cached", "tokens_out", "cost_usd", "steps"):
                t[f] += m["metrics"].get(f) or 0
    return out


class Handler(BaseHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def send(self, obj, code=200):
        body = json.dumps(obj).encode()
        self.send_response(code); self.send_header("Content-Type", "application/json"); self.send_header("Content-Length", str(len(body)))
        self.end_headers(); self.wfile.write(body)

    def body(self):
        n = int(self.headers.get("Content-Length") or 0)
        return json.loads(self.rfile.read(n) or b"{}")

    def file(self, path):
        if not os.path.isfile(path):
            return self.send({"error": "not found"}, 404)
        size = os.path.getsize(path); start, end = 0, size - 1; rng = self.headers.get("Range")
        m = re.match(r"bytes=(\d*)-(\d*)", rng or "")
        if m and (m.group(1) or m.group(2)):
            if m.group(1): start = int(m.group(1)); end = int(m.group(2)) if m.group(2) else end
            else: start = max(0, size - int(m.group(2)))
            end = min(end, size - 1); self.send_response(206); self.send_header("Content-Range", f"bytes {start}-{end}/{size}")
        else:
            self.send_response(200)
        self.send_header("Content-Type", mimetypes.guess_type(path)[0] or "application/octet-stream")
        self.send_header("Accept-Ranges", "bytes"); self.send_header("Content-Length", str(end - start + 1))
        self.send_header("Cache-Control", "no-store"); self.end_headers()
        with open(path, "rb") as f:
            f.seek(start); left = end - start + 1
            while left > 0:
                chunk = f.read(min(1 << 16, left))
                if not chunk: break
                try: self.wfile.write(chunk)
                except (BrokenPipeError, ConnectionResetError): return
                left -= len(chunk)

    def do_GET(self):
        try:
            path = self.path.split("?")[0]
            if path == "/":
                return self.file(os.path.join(os.path.dirname(__file__), "studio.html"))
            if path == "/api/stories":
                names = sorted(n for n in os.listdir(STORIES) if os.path.isfile(os.path.join(STORIES, n, "story.json")))
                return self.send({"stories": names, "cards": story_cards(), "trash": trash_list(), "agents": [a.info() for a in agents.AGENTS.values()], "default_agent": agents.agent_for("story"), "presets": tts.presets(), "piper_voices": tts.piper_voices(), "eleven_voices": tts.elevenlabs_voices(), "eleven": {"key": bool(tts.elevenlabs_key()), "problem": tts.elevenlabs_problem()}, "kinds": castinfo.KINDS, "story_kinds": skillfiles.kinds(), "music_styles": list(music.STYLES), "youtube": youtube.ready(), "platforms": share.PLATFORMS, "shapes": share.SHAPES,
                                  "flite_voices": [v for v in tts.FLITE_VOICES if v != "kal"], "piper": bool(shutil.which("piper")), "languages": [{k: c[k] for k in ("code", "name", "native", "ready")} for c in voicefiles.catalog()], "eleven_ready": bool(tts.elevenlabs_key())})
            if path == "/api/skills":
                return self.send({"skills": skillfiles.skills(), "kinds": skillfiles.kinds()})
            if path in ("/guide.js", "/welcome.js"):                                  # the guided tour both pages load, and the studio's animated welcome
                return self.file(os.path.join(os.path.dirname(__file__), path[1:]))
            if path in ("/characters", "/character-view", "/scenes", "/scene-view", "/slides", "/templates", "/voices"):
                return self.file(os.path.join(os.path.dirname(__file__), {"/voices": "voices.html", "/characters": "characters.html", "/character-view": "character_view.html", "/scenes": "scenes.html", "/scene-view": "scene_view.html", "/slides": "deckedit.html", "/templates": "templates.html"}[path]))
            m = re.fullmatch(r"/deck-engine/(engine\.js|deck\.css|styles\.css)", path)             # the slide editor draws with the current viewer
            if m: return self.file(os.path.join(deck.TEMPLATE, m.group(1)))
            m = re.fullmatch(r"/deck-file/([A-Za-z0-9_-]{1,64})/([A-Za-z0-9_][A-Za-z0-9_.-]{0,79})", path)
            if m and PAGE_FILE.match(m.group(2)): return self.file(os.path.join(sdir(m.group(1)), "page", m.group(2)))
            m = re.fullmatch(r"/template-file/([a-z0-9_]{1,48})/([A-Za-z0-9_][A-Za-z0-9_.-]{0,79})", path)
            if m and PAGE_FILE.match(m.group(2)): return self.file(os.path.join(deck.template_dir(m.group(1)), m.group(2)))
            m = re.fullmatch(r"/brand-file/(logo\.[a-z]{3,4})", path)
            if m: return self.file(os.path.join(deck.BRAND, m.group(1)))
            m = re.fullmatch(r"/api/deck/([A-Za-z0-9_-]{1,64})", path)
            if m: return self.send(deck_view(m.group(1)))
            if path == "/api/templates":
                return self.send({"templates": deck.templates(), "styles": list(deck.STYLES)})
            if path == "/api/scenes":
                return self.send({"scenes": scenefiles.everything(), "sets": scenefiles.SETS, "most": scenefiles.MOST,
                                  "characters": [{"id": c["id"], "name": c["name"], "picture": c["picture"], "kind": c.get("kind") or "", "can_stand": bool(c["forms"]["body"] or c["forms"]["mesh"] or c["forms"]["picture"])} for c in charfiles.everything()],
                                  "stories": [{"name": c["name"], "title": c["title"], "label": (c["made"] or "").lower() or ("cinematic" if c["cinematic"] else "story book" if c["page"] else "tech timeline" if c["genre"] else "claymation film" if c["style"] else "film")} for c in story_cards()],
                                  "agents": [a.info() for a in agents.AGENTS.values()], "default_agent": agents.agent_for("scene")})
            m = re.fullmatch(r"/api/scene/([a-z0-9_]{1,48})", path)
            if m:
                return self.send(scene_view(m.group(1)))
            m = re.fullmatch(r"/scene-file/([a-z0-9_]{1,48})/(.+)", path)
            if m and scenefiles.FILES.match(m.group(2)):
                return self.file(scenefiles.folder(m.group(1), m.group(2)))
            if path == "/api/characters":
                return self.send({"characters": charfiles.everything(), "kinds": castinfo.KINDS, "avatars": avatars(), "stories": [{"name": c["name"], "title": c["title"], "kind": "cinematic" if c["cinematic"] else "page" if c["page"] else "film"} for c in story_cards()],
                                  "agents": [a.info() for a in agents.AGENTS.values()], "default_agent": agents.agent_for("character"), "presets": tts.presets(), "piper_voices": tts.piper_voices(),
                                  "flite_voices": [v for v in tts.FLITE_VOICES if v != "kal"], "eleven_voices": tts.elevenlabs_voices(), "eleven": {"key": bool(tts.elevenlabs_key()), "problem": tts.elevenlabs_problem()}})
            m = re.fullmatch(r"/api/character/([a-z0-9_]{1,48})", path)
            if m:
                return self.send(char_view(m.group(1)))
            m = re.fullmatch(r"/character-file/([a-z0-9_]{1,48})/(.+)", path)
            if m and (charfiles.FILES.match(m.group(2)) or m.group(2) == "voice_sample.wav"):
                return self.file(charfiles.folder(m.group(1), *m.group(2).split("/")))
            m = re.fullmatch(r"/eleven-preview/([A-Za-z0-9]{1,64})\.mp3", path)
            if m:
                return self.file(os.path.join(tts.ELEVEN_CACHE, "design", m.group(1) + ".mp3"))
            if path == "/api/library":
                return self.send(lib_list())
            if path == "/api/voices":
                return self.send(voice_view())
            if path == "/api/agents":
                return self.send({"agents": agents.everything(), "roles": agents.roles(), "npm": bool(shutil.which("npm")), "busy": bool(JOB["running"] and AGENT_JOB["on"]), "studio_busy": bool(JOB["running"]), "last": AGENT_JOB.get("last", "")})
            m = re.fullmatch(r"/voice-file/([a-z0-9_]{1,48})/((?:sample|try|rec_[a-z0-9_]{1,40})\.wav)", path)
            if m:
                return self.file(os.path.join(voicefiles.LIB, ".try.wav") if m.group(1) == "_" else voicefiles.folder(m.group(1), m.group(2)))
            if path == "/api/models":
                return self.send(models.view())
            m = re.fullmatch(r"/library/(characters|scenes|music)/([a-z0-9_]{1,48}\.(png|wav))", path)
            if m:
                return self.file(os.path.join(LIB, m.group(1), m.group(2)))
            if path == "/api/avatars":
                return self.send({"avatars": avatars()})
            m = re.fullmatch(r"/avatar/([A-Za-z0-9_-]{1,64})/(face|preview_head|preview_body)\.png", path)
            if m:
                return self.file(os.path.join(AVATARS, m.group(1), m.group(2) + ".png"))
            if path == "/api/job":
                return self.send(job_view())
            m = re.fullmatch(r"/api/story/([^/]+)", path)
            if m:
                return self.send(load(m.group(1)))
            m = re.fullmatch(r"/poster/([^/]+)", path)
            if m and NAME.match(m.group(1)):
                return self.file(os.path.join(page_dir(m.group(1)), "poster.jpg"))
            if path.startswith("/attach/") and ATT_NAME.match(path[8:]):
                return self.file(os.path.join(ATTACH, path[8:]))
            m = re.fullmatch(r"/sound/([^/]+)/([A-Za-z0-9_]{1,64}\.wav)", path)
            if m:
                return self.file(os.path.join(sdir(m.group(1)), "sounds", m.group(2)))
            m = re.fullmatch(r"/file/([^/]+)/(.+)", path)
            if m:
                base = os.path.realpath(os.path.join(sdir(m.group(1)), "build")); target = os.path.realpath(os.path.join(base, m.group(2)))
                if not target.startswith(base + os.sep):
                    return self.send({"error": "forbidden"}, 403)
                return self.file(target)
            self.send({"error": "not found"}, 404)
        except KeyError:
            self.send({"error": "unknown story"}, 404)
        except Exception as e:
            self.send({"error": str(e)}, 500)

    def do_POST(self):
        try:
            if self.headers.get("Origin") and not re.match(r"^http://(127\.0\.0\.1|localhost)(:\d+)?$", self.headers["Origin"]):
                return self.send({"error": "forbidden"}, 403)
            path = self.path.split("?")[0]; data = self.body()
            if path == "/api/skill":
                return self.send({"ok": True, "name": skillfiles.save_skill(data)})
            if path.startswith("/api/scene"):
                r = scene_post(self, path, data)
                return self.send(r, 409 if r and "busy" in str(r.get("error", "")) else 400 if r and r.get("error") else 200) if r is not None else self.send({"error": "not found"}, 404)
            if path.startswith(("/api/voices/", "/api/voice/")):
                r = voice_post(self, path, data)
                return self.send(r, 409 if r and "busy" in str(r.get("error", "")) else 400 if r and r.get("error") else 200) if r is not None else self.send({"error": "not found"}, 404)
            if path.startswith(("/api/character", "/api/eleven/")):
                r = char_post(self, path, data)
                return self.send(r, 409 if r and "busy" in str(r.get("error", "")) else 400 if r and r.get("error") else 200) if r is not None else self.send({"error": "not found"}, 404)
            if path == "/api/skill-import":       # a packaged skill (.zip) brought in from this computer
                import base64
                url = data.get("data") or ""
                if "," not in url: return self.send({"error": "choose the skill's .zip file"}, 400)
                name, kept, left = skillfiles.add_skill(base64.b64decode(url.split(",", 1)[1]), makes=data.get("makes"), name=data.get("name") or os.path.splitext(os.path.basename(str(data.get("file") or "")))[0])
                return self.send({"ok": True, "name": name, "kept": len(kept), "left": left[:20]})
            m = re.fullmatch(r"/api/skill/([a-z0-9][a-z0-9-]{0,40})/delete", path)
            if m:
                skillfiles.remove_skill(m.group(1)); return self.send({"ok": True})
            if path == "/api/avatar":
                aid = save_avatar(data); story = data.get("story") if NAME.match(data.get("story") or "") and os.path.isdir(os.path.join(STORIES, data.get("story"))) else None
                started = bool(story) and start_job("avatar", story, [sf("avatar", aid)])        # Blender builds it in the background
                return self.send({"ok": True, "id": aid, "building": started})
            m = re.fullmatch(r"/api/avatar/([A-Za-z0-9_-]{1,64})/delete", path)
            if m:
                shutil.rmtree(os.path.join(AVATARS, m.group(1)), ignore_errors=True); return self.send({"ok": True})
            if path == "/api/agents/role":                 # Settings, AI agents: which agent does which kind of work
                try: return self.send({"ok": True, "roles": agents.set_role(str(data.get("role") or ""), str(data.get("agent") or "")), "agents": agents.everything()})
                except ValueError as e: return self.send({"error": str(e)}, 400)
            m = re.fullmatch(r"/api/agents/(install|remove|enable|disable|model|default)", path)
            if m:                                          # Settings, AI agents: each is the person's own press
                what, aid = m.group(1), str(data.get("id") or "")
                if what in ("install", "remove"):
                    cmd = agents.install_command(aid) if what == "install" else agents.uninstall_command(aid)
                    def done(outputs, code, times):
                        if what == "install" and not code and agents.ALL_AGENTS[aid].available(): agents.configure(aid, enabled=True)
                        AGENT_JOB.update(on=False, last=(f"{agents.ALL_AGENTS[aid].label} could not be downloaded; see Details" if code else ""))
                    if not start_job("agent-" + what, "", [cmd], done): return self.send({"error": "the studio is busy with something else; try again when it is done"}, 409)
                    AGENT_JOB.update(on=True, last=""); return self.send({"ok": True})
                if os.environ.get("STORYFORGE_AGENTS") and what in ("enable", "disable"): return self.send({"error": "which agents are on is fixed by STORYFORGE_AGENTS on this computer"}, 400)
                agents.configure(aid, enabled={"enable": True, "disable": False}.get(what), model=data.get("model") if what == "model" else None, default=what == "default")
                return self.send({"ok": True, "agents": agents.everything()})
            if path == "/api/models/pull":
                models.pull(data.get("id") or ""); return self.send({"ok": True})
            if path == "/api/models/remove":
                models.remove(data.get("id") or ""); return self.send({"ok": True})
            if path == "/api/models/use":
                if data.get("id") not in models.BY_ID: raise ValueError("unknown model")
                models.choices({"helper": data["id"]}); return self.send({"ok": True})
            if path == "/api/models/try":
                t0 = time.time(); text = models.ask((data.get("prompt") or "").strip()[:2000] or "Say hello in one short sentence.", model=data.get("id") or None)
                return self.send({"ok": True, "text": text, "seconds": round(time.time() - t0, 1)})
            if path == "/api/models/draft":                # the add-story form: a local model suggests the basics from the idea
                idea = (data.get("idea") or "").strip()[:2000]
                if not idea: raise ValueError("say what happens in the story first")
                raw = models.ask("A person wants a short narrated 3D animated film for a general audience. Their idea:\n\n" + idea + "\n\nSuggest the basics. Answer with one JSON object with exactly these keys: "
                                 '"title" (at most 6 words), "happens" (the idea told as 2 or 3 clear sentences with a beginning, middle and end), "characters" (2 to 4 main characters, each with a name and a few words), '
                                 '"place" (where it happens, a few words), "mood" (one of: Warm and gentle, Funny and playful, Exciting adventure, Calm bedtime, Mysterious, "Sad, then hopeful").', as_json=True)
                try: d = json.loads(raw)
                except ValueError: raise RuntimeError("the local model did not answer in the expected form; try again")
                flat = lambda v: ", ".join(flat(x) for x in v) if isinstance(v, list) else ": ".join(str(x) for x in v.values()) if isinstance(v, dict) else str(v or "")
                return self.send({"ok": True, **{k: flat(d.get(k))[:600] for k in ("title", "happens", "characters", "place", "mood")}, "model": models.helper()})
            if path == "/api/library/save":
                return self.send({"ok": True, **lib_save(data)})
            if path == "/api/library/use":
                return self.send({"ok": True, **lib_use(data)})
            if path == "/api/library/delete":
                lib_delete(data); return self.send({"ok": True})
            if path.startswith("/api/templates/") or path == "/api/brand":
                return deck_library_post(self, path, data)
            if path == "/api/attach":
                return self.send({"ok": True, "file": save_attachment(data)})
            if path == "/api/queue/remove":
                with LOCK: QUEUE[:] = [q for q in QUEUE if q["id"] != data.get("id")]; save_queue()
                return self.send({"ok": True})
            if path in ("/api/new", "/api/import-page"):     # a new story: a film or a story book from an idea, or a finished story book brought in
                idea = (data.get("idea") or "").strip()[:4000]; title = re.sub(r"\s+", " ", data.get("title") or "").strip()[:80]
                bring = path == "/api/import-page"; cine = not bring and data.get("kind") == "cinematic"; clay = not bring and data.get("kind") == "clay"; tech = not bring and data.get("kind") == "timeline"; made = None if bring else skillfiles.kind_of(data.get("kind")); book = bring or cine or bool(made) or data.get("kind") == "book"
                name = data.get("name") or (slug(title or idea) if (title or idea) else "")
                if bring and not title: return self.send({"error": "give the story a title first"}, 400)
                if not NAME.match(name): return self.send({"error": "use letters, numbers, - and _ only"}, 400)
                if book and not bring and not idea: return self.send({"error": "say what happens in the story first"}, 400)
                d = storyfiles.new_story(os.path.join(STORIES, name), made["id"] if made else "cinematic" if cine else "book" if book else "clay" if clay else "timeline" if tech else "film", title, starter=not bring)
                if bring:
                    try: save_page(name, data.get("files"))
                    except Exception: shutil.rmtree(d, ignore_errors=True); raise
                lang = str(data.get("language") or "en"); lang_voice = None
                if not bring and lang != "en":
                    try:
                        lang_voice = voicefiles.apply_language(d, lang)
                        if not lang_voice: raise ValueError(f"there is no {voicefiles.language_name(lang)} voice on this computer yet: get one on the Voices page (Library, Voices), then add the story again")
                    except Exception: shutil.rmtree(d, ignore_errors=True); raise
                tpl = str(data.get("template") or "") if made and made["id"] == "presentation" else ""
                if tpl:
                    try: deck.template_use(tpl, d, title)
                    except Exception: shutil.rmtree(d, ignore_errors=True); raise
                if bring or not idea: return self.send({"ok": True, "name": name})
                more = [f"{label}: {re.sub(chr(10), ' ', str(data.get(key) or '')).strip()[:300]}" for key, label in
                        (("characters", "Main characters"), ("place", "Where it happens"), ("mood", "Mood"), ("length", "Length"), ("audience", "Who it is for"), ("style", "Starting slide style")) if str(data.get(key) or "").strip()]
                what = made["label"].lower() if made else "cinematic story" if cine else "story book" if book else "Claymation film (a 3D film in the stop-motion clay look)" if clay else "Tech timeline (a 3D technology history explainer)" if tech else "film"
                brief = (f"Make a complete new {what} from this idea: {idea}\n" + (f"Its title is: {title}\n" if title else "") + "".join(m + "\n" for m in more) +
                         (f"\nIt is the page stories/{name}/page/index.html" + (f", started from the \"{tpl}\" template in the library: keep its order of slides, its layouts, animations and style, and replace every placeholder in [square brackets] with this talk's own words (remove a slide that has nothing true to say)" if tpl else ", just copied from the skill's template" if made["template"] else ", which is only a placeholder so far") + "; make it this story, following every step of the " if made else
                          f"\nThe story was just made from the {what} template and still holds the template's sample; replace all of it with this story" + (", keeping \"style\": \"clay\" in story.json" if clay else ", keeping \"genre\": \"timeline\" in story.json; this request is for a finished first draft, so go straight through and say what you chose; research the facts on the web if you can, and if you cannot reach the web, say so plainly, keep to what the person gave you and mark every other fact unverified in research.md" if tech else "") + ", following every step of the ") +
                         f"{made['id'] if made else 'cinematic-story' if cine else 'story-book' if book else 'clay-story' if clay else 'tech-timeline-explainer-video' if tech else 'film-story'} skill.")
                if lang != "en": brief += voicefiles.brief(lang, lang_voice); more.append(f"Language: {voicefiles.language_name(lang)}")
                note, kept = attachments_for(name, data.get("attachments"))
                shown = f"New {what if book else 'Claymation film' if clay else 'Tech timeline' if tech else 'story'}: {title + ' — ' if title else ''}{idea}" + "".join("\n" + m for m in more)
                try: waiting = ask_or_queue(name, note + brief, shown, data.get("agent"), kept)
                except Exception: shutil.rmtree(d, ignore_errors=True); raise
                return self.send({"ok": True, "name": name, "queued": bool(waiting)})
            m = re.fullmatch(r"/api/story/([^/]+)/delete", path)
            if m:
                return self.send({"ok": True, "trash": delete_story(m.group(1))})
            if path == "/api/trash/restore":
                return self.send({"ok": True, "name": restore_story(data.get("id"))})
            m = re.fullmatch(r"/api/story/([^/]+)/(config|scene|run|cinematic|pyfilm|ask|newchat|sample|undo|sound|sound-delete|version|version-restore|version-delete|deck-style|deck-save|deck-upload|deck-run|deck-template)", path)
            if not m:
                return self.send({"error": "not found"}, 404)
            name, what = m.group(1), m.group(2); d = sdir(name)
            if what in ("deck-save", "deck-upload", "deck-run", "deck-template"): return deck_post(self, name, what, data)
            if what == "undo":
                if JOB["running"]: return self.send({"error": "still working on the previous request"}, 409)
                if not undo(name): return self.send({"error": "nothing to undo"}, 400)
                if not has_page(name): start_job("undo", name, preview_steps(name))        # a film has to be built again to show it; a story book changes at once
                return self.send({"ok": True})
            if what == "deck-style":                   # a presentation's viewer asks to make the style it is showing the deck's default
                style = str(data.get("style") or "")
                if JOB["running"] and JOB.get("story") == name: return self.send({"error": "this deck is being worked on; try again when that is done"}, 409)
                if not deck.is_deck(d) or style not in deck.STYLES: return self.send({"error": "no such presentation or style"}, 400)
                snapshot(name, "slide style"); deck.set_style(d, style)
                return self.send({"ok": True})
            if what == "version":
                return self.send({"ok": True, "id": version_save(name, data.get("label")), "versions": version_list(name)})
            if what == "version-delete":
                version_delete(name, data.get("id") or ""); return self.send({"ok": True, "versions": version_list(name)})
            if what == "version-restore":
                if JOB["running"]: return self.send({"error": "the studio is busy; wait for it to finish, then go back to that version"}, 409)
                version_restore(name, data.get("id") or "")
                if not has_page(name):                      # a film has to be built again to show the version
                    start_job("version", name, preview_steps(name))
                return self.send({"ok": True, "versions": version_list(name)})
            if what == "sound":
                return self.send({"ok": True, "file": save_sound(name, data)})
            if what == "sound-delete":
                m2 = re.fullmatch(r"sounds/([A-Za-z0-9_]{1,64}\.wav)", data.get("file") or "")
                if not m2: return self.send({"error": "no such sound"}, 400)
                p = os.path.join(d, "sounds", m2.group(1))
                if os.path.exists(p): os.remove(p)
                return self.send({"ok": True})
            if what == "sample":
                out = os.path.join(d, "build", "audio"); os.makedirs(out, exist_ok=True)
                with LOCK:
                    tts.say((data.get("text") or "Hello! This is how I sound in your story.")[:300], os.path.join(out, "_sample.wav"), data["voice"])
                return self.send({"ok": True, "url": f"/file/{name}/audio/_sample.wav?t={time.time()}"})
            if what == "newchat":                      # clears this story's conversation only; the agent starts afresh for it too
                if JOB["running"] and JOB.get("story") == name: return self.send({"error": "this story is being worked on; clear its chat when that is done"}, 409)
                if os.path.exists(chat_path(name)): os.remove(chat_path(name))
                return self.send({"ok": True})
            if what == "config":
                json.dump(data["cfg"], open(os.path.join(d, "story.json"), "w"), indent=2); return self.send({"ok": True})
            if what == "scene":
                compile(data["scene"], "scene.py", "exec")
                open(os.path.join(d, "scene.py"), "w").write(data["scene"]); return self.send({"ok": True})
            if what == "cinematic":                    # the voice-over, look and sound levels of a cinematic story; its sound and page are then made again
                if not storyfiles.is_cinematic(d): return self.send({"error": "this is not a cinematic story"}, 400)
                if JOB["running"]: return self.send({"error": "the studio is busy; wait for it to finish, then save again"}, 409)
                snapshot(name, "voice-over, look and sound")
                cinematic.save_settings(d, data)
                return self.send({"ok": start_job("cinematic", name, [sf("cine", name, "audio")])})
            if what == "pyfilm":                       # another narrator for a film drawn in Python: the voice is spoken again and the film drawn to its new timing
                if not pyfilm.is_pyfilm(d): return self.send({"error": "this story is not a film drawn in Python"}, 400)
                if JOB["running"]: return self.send({"error": "the studio is busy; wait for it to finish, then save again"}, 409)
                try: snapshot(name, "the narrator's voice"); pyfilm.save_voice(d, data.get("voice"))
                except (ValueError, OSError) as e: return self.send({"error": str(e)}, 400)
                return self.send({"ok": start_job("pyfilm", name, [sf("pyfilm", name, "voice"), sf("pyfilm", name, "render")])})
            if what == "run":
                if storyfiles.is_cinematic(d):
                    steps = {"render": [sf("cine", name, "audio"), sf("cine", name, "render")], "preview": [sf("cine", name, "audio")]}.get(data.get("cmd"))
                    if not steps: return self.send({"error": "a cinematic story has no such step"}, 400)
                    return self.send({"ok": start_job("cine-render" if data["cmd"] == "render" else "cinematic", name, steps)})
                steps = {"voices": [sf("voices", name)], "cast": [sf("cast", name)], "previs": [sf("voices", name), sf("build", name), sf("previs", name)],
                         "preview": preview_steps(name, cast=False),
                         "render": [sf("voices", name), sf("build", name), sf("render", name)]}.get(data.get("cmd"))
                if data.get("cmd") in ("post:youtube", "post:shorts"):
                    steps = [sf("post", name, data["cmd"][5:])]
                if data.get("cmd") == "pack":
                    steps = [sf("pack", name, "--video")]
                if data.get("cmd", "").startswith("export:") and data["cmd"][7:] in share.PLATFORMS:
                    steps = [sf("voices", name), sf("build", name), sf("export", name, data["cmd"][7:], "--reuse")]
                if not steps: return self.send({"error": "unknown command"}, 400)
                return self.send({"ok": start_job(data["cmd"], name, steps)})
            if what == "ask":
                prompt = data.get("prompt", "").strip()
                if not prompt: return self.send({"error": "empty request"}, 400)
                focus = (data.get("focus") or "").strip()[:300]
                note, kept = attachments_for(name, data.get("attachments"))
                full = note + (f"(The person is pointing at: {focus})\n{prompt}" if focus else prompt)
                waiting = ask_or_queue(name, full, prompt, data.get("agent"), kept)
                return self.send({"ok": True, "queued": waiting} if waiting else {"ok": True})
        except KeyError:
            self.send({"error": "unknown story"}, 404)
        except (FileNotFoundError, ValueError) as e:
            self.send({"error": str(e)}, 400)
        except RuntimeError as e:                      # a voice engine or a cloud service said no, in words meant for the person
            self.send({"error": str(e)}, 502)
        except SyntaxError as e:
            self.send({"error": f"scene.py line {e.lineno}: {e.msg}"}, 400)
        except Exception as e:
            self.send({"error": str(e)}, 500)


class PageHandler(Handler):
    """Serves only the interactive pages kept inside stories, on their own port (a different web origin from the studio)."""
    def do_GET(self):
        m = re.fullmatch(r"/([A-Za-z0-9_-]{1,64})/([A-Za-z0-9_][A-Za-z0-9_.-]{0,79})", self.path.split("?")[0].split("#")[0])
        if not m or not PAGE_FILE.match(m.group(2)): return self.send({"error": "not found"}, 404)
        self.file(os.path.join(page_dir(m.group(1)), m.group(2)))

    def do_POST(self):
        self.send({"error": "not found"}, 404)


def serve(port=8765):
    global PAGE_PORT
    PAGE_PORT = port + 1
    threading.Thread(target=ThreadingHTTPServer(("127.0.0.1", PAGE_PORT), PageHandler).serve_forever, daemon=True).start()
    threading.Thread(target=lambda: (models.start(), models.learn_sizes()), daemon=True).start()      # the local model runner, if installed
    load_queue(); threading.Thread(target=run_queue, daemon=True).start()          # requests that were waiting when the studio last stopped
    srv = ThreadingHTTPServer(("127.0.0.1", port), Handler)
    print(f"story-forge studio: http://127.0.0.1:{port}  (Ctrl+C to stop)")
    try: srv.serve_forever()
    except KeyboardInterrupt: pass
