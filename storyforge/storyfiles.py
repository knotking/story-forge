"""What a story is made of on disk, in one place. Undo, versions, pack/unpack and new stories all go through here.

  film         story.json (words, cast, voices, music) + scene.py (pictures) + sounds/ (the story's own sounds)
               "style": "clay" in its story.json makes it Claymation, the stop-motion clay look (bl/clay.py); absent or "standard" is the usual look
               "genre": "timeline" in its story.json makes it a Tech timeline, a 3D technology history explainer (bl/timeline.py), with
               research.md (cited facts) and narration.txt (the spoken words) beside the script
  story book   story.json (title, "kind": "book") + page/ (the interactive web page, starting at index.html)
  a skill's    story.json (title, "kind": "<skill name>") + page/ (whatever that skill makes, as a web page; see skillfiles.py)
  cinematic    story.json (title, "kind": "cinematic") + cinematic/ (beats, drawing code and sound code) + page/ (the film built from it)
  drawn in Python   a skill's kind whose frames are drawn in Python (see pyfilm.py): film/ (narration and drawing code) + page/ (the video and its player)
"""
import json, os, re, shutil

HERE = os.path.dirname(os.path.abspath(__file__))
DOCS = ("research.md", "narration.txt")           # a story's written sources (a tech timeline has them): kept with it, and never removed by going back
PARTS = ("story.json", "scene.py", "page", "sounds", "cinematic", "film") + DOCS        # everything that is the story itself; build/ and versions/ are not
PAGE_FILE = re.compile(r"^[A-Za-z0-9_][A-Za-z0-9_.-]{0,79}\.(html|js|css|json|png|jpg|jpeg|webp|gif|svg|woff2|mp3|wav|ogg|m4a|glb|txt|mp4|webm)$")
SOUND_FILE = re.compile(r"^[A-Za-z0-9_]{1,64}\.wav$")
CINE_FILE = re.compile(r"^cinematic/(src/[A-Za-z0-9_][A-Za-z0-9_.-]{0,79}\.(js|json)|audio/[A-Za-z0-9_]{1,64}\.py)$")
FILM_FILE = re.compile(r"^film/[A-Za-z0-9_][A-Za-z0-9_.-]{0,79}\.(py|json|txt)$")          # the code of a story drawn in Python (pyfilm.py)
SKIP = shutil.ignore_patterns("__pycache__", "node_modules", "build")


def is_book(d):
    return os.path.isfile(os.path.join(d, "page", "index.html"))


def is_cinematic(d):
    """A cinematic story: its page is built from the drawing code in cinematic/ (see cinematic.py)."""
    return os.path.isfile(os.path.join(d, "cinematic", "src", "beats.json"))


def copy_parts(src, dst):
    """Copy the story's own files from one folder into another (which must exist)."""
    for f in PARTS:
        s = os.path.join(src, f)
        if os.path.isdir(s): shutil.copytree(s, os.path.join(dst, f), ignore=SKIP)
        elif os.path.isfile(s): shutil.copy(s, dst)


def replace_parts(src, dst, only_present=False):
    """Make the story in `dst` what `src` holds. `only_present` leaves alone the parts `src` never kept (old undo copies)."""
    for f in PARTS:
        s = os.path.join(src, f); t = os.path.join(dst, f)
        if (only_present or f in DOCS) and not os.path.exists(s): continue
        if os.path.isdir(t): shutil.rmtree(t)
        elif os.path.isfile(t): os.remove(t)
        if os.path.isdir(s): shutil.copytree(s, t, ignore=SKIP)
        elif os.path.isfile(s): shutil.copy(s, t)


def new_story(d, kind="film", title="", starter=True):
    """Make a new story folder. A film starts from the film template (kind "clay": the same, with the clay look on; kind "timeline": a Tech timeline from its own template); a story book from the template page (or empty, `starter=False`);
    a cinematic story from the template project, with its page already built so it plays at once."""
    if os.path.exists(d): raise ValueError("a story with that name exists")
    if kind not in ("film", "clay", "timeline", "book", "cinematic"):          # a kind that a skill adds (skillfiles.py): a page, started from the skill's template if it has one
        from . import skillfiles
        title = title or os.path.basename(d).replace("_", " ").title()
        if not skillfiles.kind_of(kind): raise ValueError(f"no skill makes a kind of story called {kind}")
        os.makedirs(d)
        try: skillfiles.start_page(kind, os.path.join(d, "page"), title)
        except Exception: shutil.rmtree(d, ignore_errors=True); raise
        starter = os.path.join(skillfiles.SKILLS, kind, "starter")                 # a skill that draws its stories in Python starts each one with this code
        if os.path.isdir(starter): shutil.copytree(starter, os.path.join(d, "film"), ignore=SKIP)
        json.dump({"title": title, "kind": kind}, open(os.path.join(d, "story.json"), "w"), indent=2)
        return d
    if kind == "cinematic":
        from . import cinematic
        title = title or os.path.basename(d).replace("_", " ").title()
        os.makedirs(d); shutil.copytree(os.path.join(HERE, "template_cinematic"), os.path.join(d, "cinematic"), ignore=SKIP)
        json.dump({"title": title, "kind": "cinematic"}, open(os.path.join(d, "story.json"), "w"), indent=2)
        cinematic.build(d)
        return d
    if kind == "book":
        os.makedirs(d)
        if starter: shutil.copytree(os.path.join(HERE, "template_book"), os.path.join(d, "page"))
        json.dump({"title": title or os.path.basename(d).replace("_", " ").title(), "kind": "book"}, open(os.path.join(d, "story.json"), "w"), indent=2)
    else:
        shutil.copytree(os.path.join(HERE, "template_timeline" if kind == "timeline" else "template"), d, ignore=shutil.ignore_patterns("__pycache__"))
        if title or kind == "clay":                         # Claymation is a film with the clay look switched on (storyforge/bl/clay.py)
            p = os.path.join(d, "story.json"); c = json.load(open(p)); c.update({"title": title} if title else {}, **({"style": "clay"} if kind == "clay" else {}))
            json.dump(c, open(p, "w"), indent=2)
    return d


def pack_names(d):
    """(file on disk, name inside a pack) for every file of the story."""
    out = []
    for f in PARTS:
        p = os.path.join(d, f)
        if os.path.isfile(p): out.append((p, f))
        elif os.path.isdir(p):
            for root, dirs, files in os.walk(p):
                dirs[:] = sorted(x for x in dirs if x not in ("__pycache__", "node_modules", "build"))
                out += [(os.path.join(root, x), os.path.relpath(os.path.join(root, x), d).replace(os.sep, "/")) for x in sorted(files)]
    return out


def pack_ok(rel):
    """Is this a file a pack may hold? Only the story's own files, one folder deep, with known kinds of name."""
    parts = rel.split("/")
    if CINE_FILE.match(rel) or FILM_FILE.match(rel): return True
    if parts in (["story.json"], ["scene.py"]) or rel in DOCS: return True
    return len(parts) == 2 and ((parts[0] == "page" and bool(PAGE_FILE.match(parts[1]))) or (parts[0] == "sounds" and bool(SOUND_FILE.match(parts[1]))))
