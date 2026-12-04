"""Skills on disk: the person's house styles and recipes, and the ones that add a new kind of story.

A skill is a folder in .claude/skills/<name>/ holding SKILL.md (front matter `name`, `description`, then the instructions) and
any files the instructions point to. Claude Code picks skills up by itself; the studio lists and edits them here.

A skill becomes **a kind of story** by adding one front-matter line:

    makes: Comic strip

The studio then offers "Comic strip" under "What kind of story". A story of that kind is a web page, stories/<name>/page/index.html,
which the studio plays exactly as it is, and the chat agent is told to follow that skill for it. If the skill folder holds
`template/` (with an index.html), new stories of the kind start as a copy of it.

Standard library only; runs on the system Python.
"""
import io, os, re, shutil, zipfile

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKILLS = os.path.join(REPO, ".claude", "skills")
SKILL_NAME = re.compile(r"^[a-z0-9][a-z0-9-]{0,40}$")
BUILT_IN = {"film": "film-story", "book": "story-book", "cinematic": "cinematic-story"}       # kinds the code knows by itself -> their skill
PART = re.compile(r"^[A-Za-z0-9_][A-Za-z0-9_.-]{0,79}$")
KEEP = {"md", "txt", "json", "js", "mjs", "css", "html", "py", "sh", "yaml", "yml", "svg", "png", "jpg", "jpeg", "webp", "gif", "wav", "mp3", "ogg", "woff2", "glb"}
MAX_FILES, MAX_BYTES = 300, 40_000_000


def slug(text):
    return re.sub(r"[^a-z0-9]+", "-", (text or "").lower()).strip("-")[:40]


def parse(text):
    """(front matter as a list of (key, value) in order, the instructions)."""
    m = re.match(r"---\r?\n(.*?)\r?\n---\r?\n?(.*)", text, re.S)
    if not m: return [], text.strip()
    meta = []
    for line in m.group(1).splitlines():
        k = re.match(r"^([A-Za-z_][\w-]*):\s*(.*)$", line)
        if k: meta.append((k.group(1), k.group(2).strip()))
        elif meta and line.strip(): meta[-1] = (meta[-1][0], (meta[-1][1] + " " + line.strip()).strip())       # a wrapped value
    return meta, m.group(2).strip()


def read(name):
    p = os.path.join(SKILLS, name, "SKILL.md")
    if not os.path.isfile(p): return None
    meta, body = parse(open(p, encoding="utf-8").read()); m = dict(meta)
    return {"name": name, "description": m.get("description", ""), "body": body, "makes": m.get("makes", "").strip().strip("\"'")[:60],
            "template": os.path.isfile(os.path.join(SKILLS, name, "template", "index.html")), "meta": meta}


def skills():
    out = [read(n) for n in sorted(os.listdir(SKILLS))] if os.path.isdir(SKILLS) else []
    return [{k: v for k, v in s.items() if k != "meta"} for s in out if s]


def kinds():
    """The kinds of story that skills add: [{id (the skill's name), label, description, template}]."""
    return [{"id": s["name"], "label": s["makes"], "description": s["description"], "template": s["template"]}
            for s in skills() if s["makes"] and s["name"] not in BUILT_IN.values()]


def kind_of(kind_id):
    return next((k for k in kinds() if k["id"] == kind_id), None)


def save_skill(data):
    """Write a skill from the studio's form. Front-matter lines the form does not know (from a skill brought in) are kept."""
    name = slug(data.get("name")); desc = " ".join((data.get("description") or "").split())[:1200]; body = (data.get("body") or "").strip()
    makes = " ".join((data.get("makes") or "").split()).strip("\"'")[:60]
    if not SKILL_NAME.match(name): raise ValueError("give the skill a short name (letters, numbers and dashes)")
    if not desc or not body: raise ValueError("a skill needs both when to use it and what to do")
    if makes and name in BUILT_IN.values(): raise ValueError("this skill already belongs to a kind of story the studio has built in")
    old = read(name); extra = [(k, v) for k, v in (old["meta"] if old else []) if k not in ("name", "description", "makes")]
    meta = [("name", name), ("description", desc)] + ([("makes", makes)] if makes else []) + extra
    os.makedirs(os.path.join(SKILLS, name), exist_ok=True)
    open(os.path.join(SKILLS, name, "SKILL.md"), "w", encoding="utf-8").write("---\n" + "".join(f"{k}: {v}\n" for k, v in meta) + "---\n\n" + body + "\n")
    return name


def add_skill(source, makes=None, replace=False, name=None):
    """Bring in a skill someone packaged: a .zip (path or bytes) or a folder holding SKILL.md, alone or inside one top folder.
    Only files with known kinds of name are kept; nothing in it is run. Returns (name, files kept, files left out)."""
    if isinstance(source, (bytes, bytearray)) or os.path.isfile(source):
        z = zipfile.ZipFile(io.BytesIO(source) if isinstance(source, (bytes, bytearray)) else source)
        files = {i.filename: i for i in z.infolist() if not i.is_dir()}; get = lambda k: z.read(files[k]); size = lambda k: files[k].file_size
    elif os.path.isdir(source):
        files = {}
        for root, dirs, fs in os.walk(source):
            dirs[:] = [x for x in dirs if x not in ("node_modules", "__pycache__", ".git")]
            for f in fs: files[os.path.relpath(os.path.join(root, f), source).replace(os.sep, "/")] = os.path.join(root, f)
        get = lambda k: open(files[k], "rb").read(); size = lambda k: os.path.getsize(files[k])
    else: raise ValueError("that is neither a .zip file nor a folder")
    roots = sorted((k for k in files if k.split("/")[-1] == "SKILL.md"), key=lambda k: k.count("/"))
    if not roots or roots[0].count("/") > 1: raise ValueError("no SKILL.md was found at the top of it, so it is not a skill")
    base = roots[0][:-len("SKILL.md")]; text = get(roots[0]).decode("utf-8", "replace"); meta, body = parse(text); m = dict(meta)
    name = slug(name or m.get("name") or base.strip("/") or "")
    if not SKILL_NAME.match(name): raise ValueError("the skill has no usable name; give one")
    if not m.get("description") or not body: raise ValueError("its SKILL.md needs a description and instructions")
    dest = os.path.join(SKILLS, name)
    if os.path.exists(dest) and not replace: raise ValueError(f"there is already a skill called {name}; remove it first or bring this one in under another name")
    kept, left, total = [], [], 0
    for k in sorted(files):
        if not k.startswith(base) or k == roots[0]: continue
        rel = k[len(base):]; parts = rel.split("/")
        ok = len(parts) <= 4 and all(PART.match(p) and ".." not in p for p in parts) and parts[-1].rsplit(".", 1)[-1].lower() in KEEP and "." in parts[-1]
        if not ok or len(kept) >= MAX_FILES or total + size(k) > MAX_BYTES: left.append(rel); continue
        total += size(k); kept.append((rel, k))
    tmp = dest + ".incoming"; shutil.rmtree(tmp, ignore_errors=True); os.makedirs(tmp)
    try:
        for rel, k in kept:
            t = os.path.join(tmp, *rel.split("/")); os.makedirs(os.path.dirname(t), exist_ok=True); open(t, "wb").write(get(k))
        makes = " ".join((makes or m.get("makes") or "").split()).strip("\"'")[:60]
        head = [("name", name)] + [(a, b) for a, b in meta if a not in ("name", "makes")] + ([("makes", makes)] if makes else [])
        open(os.path.join(tmp, "SKILL.md"), "w", encoding="utf-8").write("---\n" + "".join(f"{a}: {b}\n" for a, b in head) + "---\n\n" + body + "\n")
        shutil.rmtree(dest, ignore_errors=True); os.rename(tmp, dest)
    finally: shutil.rmtree(tmp, ignore_errors=True)
    return name, ["SKILL.md"] + [r for r, _ in kept], left


def remove_skill(name):
    if not SKILL_NAME.match(name or ""): raise ValueError("no such skill")
    if name in BUILT_IN.values(): raise ValueError("this skill is the template for a kind of story the studio has built in; edit it instead of removing it")
    shutil.rmtree(os.path.join(SKILLS, name), ignore_errors=True)


def start_page(kind_id, dest, title=""):
    """Start a story of a skill's kind: copy the skill's template/ into the story's page folder, or leave a page that says nothing is made yet."""
    k = kind_of(kind_id); tpl = os.path.join(SKILLS, kind_id, "template")
    if not k: raise ValueError(f"no skill makes a kind of story called {kind_id}")
    if k["template"]: shutil.copytree(tpl, dest, ignore=shutil.ignore_patterns("__pycache__", "node_modules", "build", ".*"))
    else:
        esc = lambda s: str(s).replace("&", "&amp;").replace("<", "&lt;")
        os.makedirs(dest); open(os.path.join(dest, "index.html"), "w", encoding="utf-8").write(
            f"<!doctype html><html><head><meta charset=\"utf-8\"><meta name=\"viewport\" content=\"width=device-width,initial-scale=1\"><title>{esc(title)}</title>"
            f"<style>html,body{{height:100%;margin:0}}body{{display:grid;place-items:center;background:#14161c;color:#e8e4da;font:20px/1.5 system-ui,sans-serif;text-align:center}}</style></head>"
            f"<body><p><b>{esc(title)}</b><br>This {esc(k['label'].lower())} has not been made yet.<br>Say what it should be in the chat.</p></body></html>\n")
