"""story-forge studio: a local browser workspace for a story - script, timeline, previews, render, ask Claude.

    python3 -m storyforge studio        then open http://127.0.0.1:8765

Serves only on this machine (127.0.0.1). Long jobs (voices, build, stills, render, Claude edits) run one at a time.
"""
import json, mimetypes, os, re, shutil, subprocess, sys, threading, time, uuid
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

from . import agents, castinfo, models, music, share, timing, tts, youtube

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STORIES = os.path.join(REPO, "stories")
NAME = re.compile(r"^[A-Za-z0-9_-]{1,64}$")
AVATARS = os.path.join(REPO, "avatars")          # webcam captures; kept on this computer and out of git


SKILLS = os.path.join(REPO, ".claude", "skills")       # Claude Code project skills: the chat agent picks them up by itself
SKILL_NAME = re.compile(r"^[a-z0-9][a-z0-9-]{0,40}$")


def skills():
    out = []
    for n in sorted(os.listdir(SKILLS)) if os.path.isdir(SKILLS) else []:
        p = os.path.join(SKILLS, n, "SKILL.md")
        if not os.path.exists(p): continue
        text = open(p).read(); desc = ""; body = text
        m = re.match(r"---\n(.*?)\n---\n?(.*)", text, re.S)
        if m:
            body = m.group(2).strip(); d = re.search(r"^description:\s*(.*)$", m.group(1), re.M); desc = d.group(1).strip() if d else ""
        out.append({"name": n, "description": desc, "body": body})
    return out


def save_skill(data):
    name = re.sub(r"[^a-z0-9]+", "-", (data.get("name") or "").lower()).strip("-")[:40]
    desc = " ".join((data.get("description") or "").split())[:400]; body = (data.get("body") or "").strip()
    if not SKILL_NAME.match(name): raise ValueError("give the skill a short name (letters, numbers and dashes)")
    if not desc or not body: raise ValueError("a skill needs both when to use it and what to do")
    os.makedirs(os.path.join(SKILLS, name), exist_ok=True)
    open(os.path.join(SKILLS, name, "SKILL.md"), "w").write(f"---\nname: {name}\ndescription: {desc}\n---\n\n{body}\n")
    return name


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
JOB = {"running": False, "title": "", "log": "", "code": None, "story": "", "steps": [], "stages": []}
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


def all_chat():
    """Every story's messages as one conversation, oldest first: the studio has a single chat window."""
    out = []
    for n in sorted(os.listdir(STORIES)):
        p = os.path.join(STORIES, n, "build", "chat.json")
        if os.path.exists(p):
            try: out += [{**m, "story": n} for m in json.load(open(p))["messages"]]
            except (ValueError, KeyError): pass
    return sorted(out, key=lambda m: m.get("time", 0))


JOB_NOTES = {"place": ("The character is moved and the preview is rebuilt. If a close-up now misses them, ask me to fix the camera for that character.",
                       "The character could not be moved; open Details below the film to see why."),
             "previs": ("The gray-box previs is ready: one reference clip and start frame per shot, plus a prompt sheet, in the Share tab.",
                        "The previs could not be made; open Details below the film to see why."),
             "avatar": ("Your avatar is built. Its pictures are under Studio → People; in a story's Characters tab, choose it under \"face\" on any person to put it in a story.",
                        "The avatar could not be built; open Details below the film to see why."),
             "version": ("The preview now shows that version.", "The story is back to that version, but the preview could not be rebuilt; open Details."),
             "undo": ("Undone. The preview shows the story as it was before.", "The change was undone, but the preview could not be rebuilt; open Details."),
             "preview": ("The preview is rebuilt.", "The preview could not be rebuilt; open Details below the film to see why."),
             "render": ("The full-quality video is ready. Press Play to watch it.", "The render failed; open Details below the film to see why."),
             "cast": ("The character pictures are updated.", "The character pictures could not be made; open Details to see why."),
             "voices": ("Voices, music and sound effects are regenerated.", "The voices could not be generated; open Details to see why.")}


def snapshot(name):
    """Keep a copy of the story's files and preview frames so a chat change can be undone and compared."""
    d = sdir(name); h = os.path.join(d, "build", "history"); os.makedirs(h, exist_ok=True)
    n = 1 + max([int(x) for x in os.listdir(h) if x.isdigit()] or [0]); dst = os.path.join(h, f"{n:03d}"); os.makedirs(dst)
    for f in ("story.json", "scene.py"):
        if os.path.isfile(os.path.join(d, f)): shutil.copy(os.path.join(d, f), dst)
    if has_page(name): shutil.copytree(page_dir(name), os.path.join(dst, "page"))       # the interactive page can be undone too
    before = os.path.join(d, "build", "stills_before"); shutil.rmtree(before, ignore_errors=True)
    if os.path.isdir(os.path.join(d, "build", "stills")): shutil.copytree(os.path.join(d, "build", "stills"), before)
    return n


def undo(name):
    """Put the story back to how it was before the most recent chat change that has not been undone."""
    d = sdir(name); c = chat_load(name)
    for m in reversed(c["messages"]):
        if m.get("snapshot") and not m.get("undone"):
            src = os.path.join(d, "build", "history", f"{m['snapshot']:03d}")
            book = os.path.isdir(os.path.join(src, "page")) or has_page(name)
            for f in ("story.json", "scene.py"):
                if os.path.isfile(os.path.join(src, f)) and not (book and f == "scene.py"): shutil.copy(os.path.join(src, f), d)
            if os.path.isdir(os.path.join(src, "page")): shutil.rmtree(page_dir(name), ignore_errors=True); shutil.copytree(os.path.join(src, "page"), page_dir(name))
            m["undone"] = True; c["messages"].append({"role": "note", "text": f"Undid: {m['text'][:120]}", "time": time.time()})
            json.dump(c, open(chat_path(name), "w"), indent=1)
            return True
    return False


VERSION_PARTS = ("story.json", "scene.py", "page", "sounds")       # what makes a story: its words, its pictures, its story book page, its own sounds
VERSION_ID = re.compile(r"^v\d{3}$")


def versions_dir(name):
    return os.path.join(sdir(name), "versions")


def version_list(name):
    """The saved versions of a story, newest first."""
    out = []; vd = versions_dir(name)
    for v in sorted(os.listdir(vd), reverse=True) if os.path.isdir(vd) else []:
        try: m = json.load(open(os.path.join(vd, v, "version.json")))
        except (OSError, ValueError): continue
        out.append({"id": v, "label": m.get("label") or v, "when": m.get("when", 0), "auto": bool(m.get("auto"))})
    return out


def version_save(name, label="", auto=False):
    """Keep a copy of the story as it is now, to come back to later. Returns the new version's id."""
    d = sdir(name); vd = versions_dir(name); os.makedirs(vd, exist_ok=True)
    n = 1 + max([int(x[1:]) for x in os.listdir(vd) if VERSION_ID.match(x)] or [0])
    if n > 999: raise ValueError("this story has too many versions; delete some first")
    vid = f"v{n:03d}"; dst = os.path.join(vd, vid); os.makedirs(dst)
    for f in VERSION_PARTS:
        src = os.path.join(d, f)
        if os.path.isdir(src): shutil.copytree(src, os.path.join(dst, f))
        elif os.path.isfile(src): shutil.copy(src, dst)
    label = re.sub(r"\s+", " ", str(label or "")).strip()[:60] or f"Version {n}"
    json.dump({"label": label, "when": time.time(), "auto": auto}, open(os.path.join(dst, "version.json"), "w"))
    return vid


def version_restore(name, vid):
    """Make the story what it was in a saved version. The story as it is now is kept first, as a version of its own."""
    d = sdir(name); src = os.path.join(versions_dir(name), vid)
    if not VERSION_ID.match(vid) or not os.path.isfile(os.path.join(src, "version.json")): raise ValueError("that version was not found")
    label = json.load(open(os.path.join(src, "version.json"))).get("label") or vid
    version_save(name, f"Before going back to “{label}”"[:60], auto=True)
    for f in VERSION_PARTS:
        cur = os.path.join(d, f); old = os.path.join(src, f)
        if os.path.isdir(cur): shutil.rmtree(cur)
        elif os.path.isfile(cur): os.remove(cur)
        if os.path.isdir(old): shutil.copytree(old, cur)
        elif os.path.isfile(old): shutil.copy(old, cur)
    try: chat_add(name, "note", f"Went back to the version “{label}”. The story as it was just before is saved as a version too.")
    except Exception: pass
    return label


def version_delete(name, vid):
    src = os.path.join(versions_dir(name), vid)
    if not VERSION_ID.match(vid) or not os.path.isdir(src): raise ValueError("that version was not found")
    shutil.rmtree(src)


LIB = os.path.join(REPO, "library")        # the shared library: characters and music saved once and reused in any story
LIB_ID = re.compile(r"^[a-z0-9_]{1,48}$")


def lib_id(text):
    return re.sub(r"[^a-z0-9]+", "_", str(text).lower()).strip("_")[:48] or "item"


def lib_list():
    out = {"characters": [], "music": []}
    for kind in out:
        d = os.path.join(LIB, kind)
        for f in sorted(os.listdir(d)) if os.path.isdir(d) else []:
            if not f.endswith(".json"): continue
            try: e = json.load(open(os.path.join(d, f)))
            except ValueError: continue
            e["id"] = f[:-5]
            if kind == "characters" and os.path.isfile(os.path.join(d, e["id"] + ".png")): e["picture"] = f"/library/characters/{e['id']}.png"
            if kind == "music" and e.get("file"): e["url"] = f"/library/music/{e['id']}.wav"
            out[kind].append(e)
    return out


def lib_save(data):
    """Save a story's character (with its voice and picture) or its music into the shared library. Saving the same name again updates it."""
    story = data.get("story") or ""; d = sdir(story); cfg = json.load(open(os.path.join(d, "story.json"))); kind = data.get("type")
    if kind == "character":
        cid = data.get("cast"); spec = (cfg.get("cast") or {}).get(cid)
        if not spec: raise ValueError("that character is not in this story (save the Characters tab first)")
        if spec.get("kind") == "file": raise ValueError("a character made from a model file cannot be shared yet")
        name = spec.get("name") or cid.title(); lid = lib_id(name); dd = os.path.join(LIB, "characters"); os.makedirs(dd, exist_ok=True)
        entry = {"name": name, "kind": spec["kind"], "scale": spec.get("scale", 1), "look": spec.get("look") or {}, "from": cfg.get("title") or story}
        if cid in (cfg.get("voices") or {}): entry["voice"] = cfg["voices"][cid]
        if cid in (cfg.get("volume") or {}): entry["volume"] = cfg["volume"][cid]
        json.dump(entry, open(os.path.join(dd, lid + ".json"), "w"), indent=2)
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
        cast = cfg.setdefault("cast", {}); voices = cfg.setdefault("voices", {}); cid = lid[:24]; k = 2
        while cid in cast or (cid in voices and e.get("voice") and voices[cid] != e["voice"]): cid = f"{lid[:22]}{k}"; k += 1
        cast[cid] = {"kind": e["kind"], "name": e.get("name") or cid.title(), "scale": e.get("scale", 1), "look": e.get("look") or {}}
        if e.get("voice"): voices[cid] = e["voice"]
        if e.get("volume") is not None: cfg.setdefault("volume", {})[cid] = e["volume"]
        out = {"cast": cid, "name": cast[cid]["name"], "voice": bool(e.get("voice"))}
    else:
        m = dict(e.get("music") or {})
        if e.get("file"):
            sd = os.path.join(d, "sounds"); os.makedirs(sd, exist_ok=True); shutil.copyfile(os.path.join(LIB, "music", e["file"]), os.path.join(sd, e["file"]))
            m = {"engine": "file", "file": "sounds/" + e["file"], "volume": m.get("volume", 0.3)}
        cfg["music"] = m; out = {"name": e.get("name") or lid}
    json.dump(cfg, open(cp, "w"), indent=2)
    return out


def lib_delete(data):
    folder = {"character": "characters", "music": "music"}.get(data.get("type")); lid = data.get("id") or ""
    if not folder or not LIB_ID.match(lid): raise ValueError("that is not in the library")
    for ext in (".json", ".png", ".wav"):
        f = os.path.join(LIB, folder, lid + ext)
        if os.path.isfile(f): os.remove(f)


PAGE_PORT = 8766                 # interactive pages are served from their own address, so a page cannot reach the studio's own data
PAGE_FILE = re.compile(r"^[A-Za-z0-9_][A-Za-z0-9_.-]{0,79}\.(html|js|css|json|png|jpg|jpeg|webp|gif|svg|woff2|mp3|wav|ogg|glb|txt)$")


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


def page_signature(name):
    d = sdir(name)
    return tuple(os.path.getmtime(os.path.join(d, f)) if os.path.isfile(os.path.join(d, f)) else 0 for f in ("story.json", "scene.py"))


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
                    "changed": max(changed, os.path.getmtime(os.path.join(d, "page", "index.html")) if has_page(n) else 0), "page": has_page(n),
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
        return dict(name=name, cfg=cfg, book=True, versions=version_list(name), page=f"{name}/index.html", page_port=PAGE_PORT, page_mtime=os.path.getmtime(os.path.join(page_dir(name), "index.html")),
                    scene="", fps=24, timeline=[], sfx=[], music=False, end=0, sounds=[], audio=[], chat=msgs, usage=usage(msgs), exports={}, portraits=[], stills=[],
                    stills_before=[], video=False, video_mtime=0, previs=None, model="", model_mtime=0, draft=False, draft_mtime=0, voices_stale=False)
    mpath = os.path.join(b, "audio", "manifest.json"); manifest = json.load(open(mpath)) if os.path.exists(mpath) else []
    xpath = os.path.join(b, "audio", "mix.json"); mix = json.load(open(xpath)) if os.path.exists(xpath) else {}
    T, D, END = timing.timeline(manifest, cfg) if manifest else ({}, {}, 0.0)
    stills = sorted(os.listdir(os.path.join(b, "stills"))) if os.path.isdir(os.path.join(b, "stills")) else []

    def url(path):                                     # where the page can fetch a sound file from
        path = os.path.realpath(path); bb = os.path.realpath(b) + os.sep; ss = os.path.realpath(os.path.join(d, "sounds")) + os.sep
        return f"/file/{name}/{path[len(bb):]}" if path.startswith(bb) else f"/sound/{name}/{path[len(ss):]}" if path.startswith(ss) else None
    vol = cfg.get("volume", {})                        # every sound in the film with its start and loudness, for the immersive 3D mode
    audio = [dict(url=url(m["file"]), at=T[m["id"]], volume=vol.get(m["voice"], 1.6)) for m in manifest]
    if mix.get("music"): audio.append(dict(url=url(mix["music"]["file"]), at=0.0, volume=mix["music"]["volume"]))
    audio += [dict(url=url(s["file"]), at=s["at"], volume=s["volume"]) for s in mix.get("sfx", [])]
    video = os.path.join(b, name + ".mp4"); draft = os.path.join(b, name + "_draft.mp4")
    done = playable
    return dict(name=name, cfg=cfg, scene=open(os.path.join(d, "scene.py")).read(), fps=cfg.get("fps", 24),
                timeline=[dict(id=m["id"], voice=m["voice"], text=m["text"], start=T[m["id"]], seconds=m["seconds"]) for m in manifest],
                sfx=[dict(name=s["name"], at=s["at"]) for s in mix.get("sfx", [])], music=bool(mix.get("music")), end=END, sounds=sounds(name), audio=[a for a in audio if a["url"]],
                chat=chat_load(name)["messages"], usage=usage(chat_load(name)["messages"]),
                exports={k: dict(ready=playable(os.path.join(b, "export", f"{name}_{v['shape']}.mp4")), file=f"export/{name}_{v['shape']}.mp4",
                                 warnings=share.warnings(k, END) if END else []) for k, v in share.PLATFORMS.items()},
                portraits=sorted(os.listdir(os.path.join(b, "cast"))) if os.path.isdir(os.path.join(b, "cast")) else [], stills=stills, stills_before=sorted(os.listdir(os.path.join(b, "stills_before"))) if os.path.isdir(os.path.join(b, "stills_before")) else [],
                video=done(video), video_mtime=os.path.getmtime(video) if done(video) else 0,
                previs=json.load(open(os.path.join(b, "previs", "shots.json"))) if os.path.exists(os.path.join(b, "previs", "shots.json")) else None,
                model=(name + ".glb") if os.path.exists(os.path.join(b, name + ".glb")) else "",
                model_mtime=os.path.getmtime(os.path.join(b, name + ".glb")) if os.path.exists(os.path.join(b, name + ".glb")) else 0,
                draft=done(draft), draft_mtime=os.path.getmtime(draft) if done(draft) else 0,
                book=False, page="", versions=version_list(name),
                voices_stale=[l["text"] for l in cfg.get("lines", [])] != [m["text"] for m in manifest])


def preview_frames(name):
    shutil.rmtree(os.path.join(sdir(name), "build", "stills"), ignore_errors=True)       # start the filmstrip afresh
    s = load(name); fps = s["fps"]
    fr = sorted({int(round((l["start"] + l["seconds"] / 2) * fps)) + 1 for l in s["timeline"]} | {1})
    return ",".join(map(str, fr))


# The workflow's stages: what each is called, and how many seconds it usually takes until this story has its own timings.
STAGES = {"agent": ("Writing", 150), "voices": ("Voices and sound", 12), "cast": ("Character pictures", 10), "build": ("Building the scene", 8),
          "stills": ("Preview frames", 12), "draft": ("Draft video", 35), "model": ("Immersive 3D", 6), "render": ("Final video", 600),
          "export": ("Video for sharing", 240), "previs": ("Gray-box previs", 40), "avatar": ("Building the character", 12),
          "post": ("Uploading", 60), "pack": ("Packing", 20)}
FRAME_LOGS = {"draft": "draft.log", "render": "render.log", "export": "export.log"}       # stages whose log counts frames as they are written


def later(key, fn):
    """A step whose command is only known when it is reached (it depends on what earlier steps made)."""
    return {"cmd": fn, "key": key}


def stage_key(step):
    if isinstance(step, dict): return step.get("key") or "agent"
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
    j["ui"] = os.path.getmtime(os.path.join(os.path.dirname(__file__), "studio.html"))
    j["queue"] = [{"id": q["id"], "story": q["story"], "text": q["shown"], "attachments": q.get("attachments") or []} for q in list(QUEUE)]
    j["stages"] = out; j["percent"] = round(100 * done / total) if out else None; j["seconds_left"] = round(left) if j["running"] else 0
    return j


def start_job(title, story, steps, on_done=None, step_list=None):
    with LOCK:
        if JOB["running"]:
            return False
        usual = timings(story)
        stages = [{"key": k, "label": STAGES.get(k, (k.title(), 20))[0], "expected": usual.get(k, STAGES.get(k, ("", 20))[1]), "state": "todo"}
                  for k in map(stage_key, steps)]
        if title in agents.ALL_AGENTS and stages: stages[0]["label"] = "Writing with " + agents.ALL_AGENTS[title].label
        JOB.update(running=True, title=title, log="", code=None, story=story, steps=step_list if step_list is not None else [], started=time.time(), stages=stages)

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
        else:                                           # every job reports back in the one chat window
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


def ask(name, prompt, shown=None, agent_id=None, attachments=None):
    """Send a request to a coding agent for this story, then rebuild the preview. Returns False if busy."""
    agent = agents.AGENTS.get(agent_id) or agents.AGENTS[agents.default_agent()]
    if not agent.available(): raise FileNotFoundError(f"{agent.label} is not installed on this computer")
    c = chat_load(name); sessions = c.get("sessions", {}); first = agent.id not in sessions; session = sessions.get(agent.id) or str(uuid.uuid4())
    paged = has_page(name)
    if paged: prompt = (f"(This story is a story book: the interactive web page in stories/{name}/page/, starting at index.html. That page is the whole story; "
                        f"it plays in the story board exactly as it is. There is no film, no script and no scene.py for it, so ignore anything said about "
                        f"story.json lines, scene.py, voices, stills or rendering, and do not run those commands. Follow the story-book skill "
                        f"(.claude/skills/story-book/SKILL.md). Make what the person asks for by editing the page with small exact edits, keep it working as one "
                        f"self-contained page, check it with `python3 -m storyforge look {name} --press \"<buttons to press>\"` and look at the picture, "
                        f"and say what you changed.)\n") + prompt
    state = agents.new_state(); text = agents.request_text(agent, name, prompt, c["messages"], first)

    def done(outputs, code, times, name=name):
        reply = state["reply"] or state["said"] or (outputs[0].strip()[-600:] if outputs and outputs[0].strip() else "(no reply)")
        known = agent.problem(outputs[0]) if code and outputs else None
        if known: reply = known
        elif code and len(outputs) <= 1: reply += f"\n\n{agent.label} stopped with an error; see Details."
        elif code: reply += "\n\nThe preview could not be rebuilt after this change; see Details."
        m = {**state["metrics"], "agent_seconds": round(times[0], 1) if times else 0, "preview_seconds": round(sum(times[1:]), 1), "steps": len(state["steps"])}
        chat_add(name, "claude", reply[-4000:], meta={"agent": agent.id, "metrics": m})
    steps = [{"cmd": agent.command(text, REPO, session, first), "on_line": agent.reader(state)}, sf("voices", name), sf("cast", name),
             sf("build", name), later("stills", lambda: sf("stills", name, preview_frames(name))), sf("draft", name), sf("model", name)]
    if paged: steps = steps[:1]                         # a story book has no film to rebuild
    snap = snapshot(name)
    if not start_job(agent.id, name, steps, done, state["steps"]): return False
    sessions[agent.id] = session
    chat_add(name, "you", shown or prompt, meta={"snapshot": snap, "agent": agent.id, **({"attachments": attachments} if attachments else {})}, sessions=sessions)
    return True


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
                return self.send({"stories": names, "cards": story_cards(), "trash": trash_list(), "agents": [a.info() for a in agents.AGENTS.values()], "default_agent": agents.default_agent(), "presets": tts.presets(), "piper_voices": tts.piper_voices(), "eleven_voices": tts.elevenlabs_voices(), "eleven": {"key": bool(tts.elevenlabs_key()), "problem": tts.elevenlabs_problem()}, "kinds": castinfo.KINDS, "music_styles": list(music.STYLES), "youtube": youtube.ready(), "platforms": share.PLATFORMS, "shapes": share.SHAPES,
                                  "flite_voices": [v for v in tts.FLITE_VOICES if v != "kal"], "piper": bool(shutil.which("piper"))})
            if path == "/api/skills":
                return self.send({"skills": skills()})
            if path == "/api/library":
                return self.send(lib_list())
            if path == "/api/models":
                return self.send(models.view())
            m = re.fullmatch(r"/library/(characters|music)/([a-z0-9_]{1,48}\.(png|wav))", path)
            if m:
                return self.file(os.path.join(LIB, m.group(1), m.group(2)))
            if path == "/api/avatars":
                return self.send({"avatars": avatars()})
            m = re.fullmatch(r"/avatar/([A-Za-z0-9_-]{1,64})/(face|preview_head|preview_body)\.png", path)
            if m:
                return self.file(os.path.join(AVATARS, m.group(1), m.group(2) + ".png"))
            if path == "/api/chat":
                return self.send({"messages": all_chat()})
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
                return self.send({"ok": True, "name": save_skill(data)})
            m = re.fullmatch(r"/api/skill/([a-z0-9][a-z0-9-]{0,40})/delete", path)
            if m:
                shutil.rmtree(os.path.join(SKILLS, m.group(1)), ignore_errors=True); return self.send({"ok": True})
            if path == "/api/avatar":
                aid = save_avatar(data); story = data.get("story") if NAME.match(data.get("story") or "") and os.path.isdir(os.path.join(STORIES, data.get("story"))) else None
                started = bool(story) and start_job("avatar", story, [sf("avatar", aid)])        # Blender builds it in the background
                return self.send({"ok": True, "id": aid, "building": started})
            m = re.fullmatch(r"/api/avatar/([A-Za-z0-9_-]{1,64})/delete", path)
            if m:
                shutil.rmtree(os.path.join(AVATARS, m.group(1)), ignore_errors=True); return self.send({"ok": True})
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
            if path == "/api/attach":
                return self.send({"ok": True, "file": save_attachment(data)})
            if path == "/api/queue/remove":
                with LOCK: QUEUE[:] = [q for q in QUEUE if q["id"] != data.get("id")]; save_queue()
                return self.send({"ok": True})
            if path == "/api/import-page":                 # a new story made from an interactive web page, kept exactly as it is
                title = re.sub(r"\s+", " ", data.get("title") or "").strip()[:80]; name = slug(title) if title else ""
                if not NAME.match(name): return self.send({"error": "give the story a title first"}, 400)
                if os.path.exists(os.path.join(STORIES, name)): return self.send({"error": "a story with that name exists"}, 400)
                os.makedirs(os.path.join(STORIES, name))
                try:
                    save_page(name, data.get("files"))
                    json.dump({"title": title, "kind": "book"}, open(os.path.join(STORIES, name, "story.json"), "w"), indent=2)
                except Exception:
                    shutil.rmtree(os.path.join(STORIES, name), ignore_errors=True); raise
                return self.send({"ok": True, "name": name})
            if path == "/api/new":
                idea = (data.get("idea") or "").strip()[:4000]; title = re.sub(r"\s+", " ", data.get("title") or "").strip()[:80]
                name = data.get("name") or (slug(title or idea) if (title or idea) else "")
                more = [f"{label}: {re.sub(chr(10), ' ', str(data.get(key) or '')).strip()[:300]}" for key, label in
                        (("characters", "Main characters"), ("place", "Where it happens"), ("mood", "Mood"), ("length", "Length"), ("audience", "Who it is for")) if str(data.get(key) or "").strip()]
                if not NAME.match(name): return self.send({"error": "use letters, numbers, - and _ only"}, 400)
                if os.path.exists(os.path.join(STORIES, name)): return self.send({"error": "a story with that name exists"}, 400)
                if idea and len(QUEUE) >= 20: return self.send({"error": "twenty requests are already waiting; let some finish first"}, 409)
                book = data.get("kind") == "book"
                if book and not idea: return self.send({"error": "say what happens in the story book first"}, 400)
                if book:                                    # a story book starts from the template page; the agent then writes the story into it
                    from . import cli
                    os.makedirs(os.path.join(STORIES, name)); cli.new_book(os.path.join(STORIES, name), title or name.replace("_", " ").title())
                    brief = (f"Make a complete new story book from this idea: {idea}\n" + (f"Its title is: {title}\n" if title else "") + "".join(m + "\n" for m in more) +
                             f"\nThe page was just copied from the template and still holds the template's sample story; replace all of it with this story, "
                             f"following every step of the story-book skill, and look at every stop before you finish.")
                    note, kept = attachments_for(name, data.get("attachments"))
                    shown = f"New story book: {title + ' — ' if title else ''}{idea}" + "".join("\n" + m for m in more)
                    with LOCK:
                        busy = JOB["running"]
                        if busy: QUEUE.append({"id": uuid.uuid4().hex[:8], "story": name, "prompt": note + brief, "shown": shown, "agent": data.get("agent"), "attachments": kept}); save_queue()
                    if not busy: ask(name, note + brief, shown=shown, agent_id=data.get("agent"), attachments=kept)
                    return self.send({"ok": True, "name": name, "queued": busy})
                shutil.copytree(os.path.join(os.path.dirname(__file__), "template"), os.path.join(STORIES, name))
                if title:                                   # the card on the home screen shows the title straight away
                    try:
                        cp = os.path.join(STORIES, name, "story.json"); c0 = json.load(open(cp)); c0["title"] = title; json.dump(c0, open(cp, "w"), indent=2)
                    except Exception: pass
                if idea:
                    brief = (f"Create a complete new story from this idea: {idea}\n" + (f"Its title is: {title}\n" if title else "") + "".join(m + "\n" for m in more) +
                             f"\nThe folder was just made from the template; replace all of it. "
                             f"Write story.json (a title, a cast using the character kinds in storyforge/castinfo.py, natural Piper voices if "
                             f"`python3 -m storyforge doctor` lists them, music, a few sound effects, and 5 to 8 short lines unless a length is given above) and scene.py "
                             f"(pick the best-fitting set from storyforge/bl/sets, direct the characters with the Actor methods, and give every "
                             f"line a camera shot that shows faces). Use stories/luna_and_the_lost_kitten as the model.")
                    note, kept = attachments_for(name, data.get("attachments"))
                    shown = f"New story: {title + ' — ' if title else ''}{idea}" + "".join("\n" + m for m in more)
                    with LOCK:
                        busy = JOB["running"]
                        if busy: QUEUE.append({"id": uuid.uuid4().hex[:8], "story": name, "prompt": note + brief, "shown": shown, "agent": data.get("agent"), "attachments": kept}); save_queue()
                    if not busy: ask(name, note + brief, shown=shown, agent_id=data.get("agent"), attachments=kept)
                    return self.send({"ok": True, "name": name, "queued": busy})
                return self.send({"ok": True, "name": name})
            m = re.fullmatch(r"/api/story/([^/]+)/delete", path)
            if m:
                return self.send({"ok": True, "trash": delete_story(m.group(1))})
            if path == "/api/trash/restore":
                return self.send({"ok": True, "name": restore_story(data.get("id"))})
            m = re.fullmatch(r"/api/story/([^/]+)/(config|scene|run|ask|newchat|sample|undo|sound|sound-delete|version|version-restore|version-delete)", path)
            if not m:
                return self.send({"error": "not found"}, 404)
            name, what = m.group(1), m.group(2); d = sdir(name)
            if what == "undo":
                if JOB["running"]: return self.send({"error": "still working on the previous request"}, 409)
                if not undo(name): return self.send({"error": "nothing to undo"}, 400)
                start_job("undo", name, [sf("voices", name), sf("cast", name), sf("build", name), later("stills", lambda: sf("stills", name, preview_frames(name))), sf("draft", name), sf("model", name)])
                return self.send({"ok": True})
            if what == "version":
                return self.send({"ok": True, "id": version_save(name, data.get("label")), "versions": version_list(name)})
            if what == "version-delete":
                version_delete(name, data.get("id") or ""); return self.send({"ok": True, "versions": version_list(name)})
            if what == "version-restore":
                if JOB["running"]: return self.send({"error": "the studio is busy; wait for it to finish, then go back to that version"}, 409)
                version_restore(name, data.get("id") or "")
                if not has_page(name):                      # a film has to be built again to show the version
                    start_job("version", name, [sf("voices", name), sf("cast", name), sf("build", name), later("stills", lambda: sf("stills", name, preview_frames(name))), sf("draft", name), sf("model", name)])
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
            if what == "newchat":                      # clears the whole conversation, for every story
                for n in os.listdir(STORIES):
                    p = os.path.join(STORIES, n, "build", "chat.json")
                    if os.path.exists(p): os.remove(p)
                return self.send({"ok": True})
            if what == "config":
                json.dump(data["cfg"], open(os.path.join(d, "story.json"), "w"), indent=2); return self.send({"ok": True})
            if what == "scene":
                compile(data["scene"], "scene.py", "exec")
                open(os.path.join(d, "scene.py"), "w").write(data["scene"]); return self.send({"ok": True})
            if what == "run":
                steps = {"voices": [sf("voices", name)], "cast": [sf("cast", name)], "previs": [sf("voices", name), sf("build", name), sf("previs", name)],
                         "preview": [sf("voices", name), sf("build", name), later("stills", lambda: sf("stills", name, preview_frames(name))), sf("draft", name), sf("model", name)],
                         "place": [sf("build", name), later("stills", lambda: sf("stills", name, preview_frames(name))), sf("draft", name), sf("model", name)],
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
                with LOCK:
                    busy = JOB["running"]
                    if busy:                                # busy: keep it and run it when the current work is done
                        if len(QUEUE) >= 20: return self.send({"error": "twenty requests are already waiting; let some finish first"}, 409)
                        QUEUE.append({"id": uuid.uuid4().hex[:8], "story": name, "prompt": full, "shown": prompt, "agent": data.get("agent"), "attachments": kept}); save_queue()
                if busy: return self.send({"ok": True, "queued": len(QUEUE)})
                return self.send({"ok": ask(name, full, shown=prompt, agent_id=data.get("agent"), attachments=kept)})
        except KeyError:
            self.send({"error": "unknown story"}, 404)
        except (FileNotFoundError, ValueError) as e:
            self.send({"error": str(e)}, 400)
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
