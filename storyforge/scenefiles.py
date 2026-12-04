"""The scene library: places with characters standing in them, built once and reused in any story, of any kind. Standard library only.

A scene is library/scenes/<id>.json, with its picture beside it as <id>.png:

  name        what it is called
  about       what this place is and what is going on in it (plain words; the agents read this)
  set         which set it is built on: one of SETS below (the sets in storyforge/bl/sets/)
  time        the time of day, one of that set's "times" (park, street and forest have "day" and "evening"; the others have one)
  characters  who stands in it: [{"id": a character in the character library, "at": [x, y], "facing": degrees}, ...]
              "at" is in metres inside the set's acting area (SETS[set]["area"]); facing 0 looks at the camera side (-Y),
              90 looks right (+X), 180 looks away, -90 looks left. A character is in a scene once.
  source      where it came from, if anywhere: {"title", "url", "credit", "license"}

Everything else it owns is in the folder library/scenes/<id>/, which is never committed:

  view.glb    the whole scene as a 3D model the studio and story books can show, exported by `storyforge scene picture`
  chat.json   the conversation in which it was designed

A scene keeps only the ids of its characters: it is built from their records in the character library as they are at that
moment, so changing a character and building the scene again changes the scene. `use()` gives each kind of story the form it
can take: a film gets the characters in its cast and `story.library_scene("<id>")` to build the place with them standing in it, a story
book or a skill's page gets the picture and the 3D model as files, a cinematic story or one drawn in Python gets the description
and the picture to draw from.
"""
import json, os, re, shutil, time

from . import charfiles

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LIB = os.path.join(REPO, "library", "scenes")
ID = re.compile(r"^[a-z0-9_]{1,48}$")
FILES = re.compile(r"^view\.glb$")                       # what the studio may serve from a scene's folder
FIELDS = ("name", "about", "set", "time", "characters", "source", "from")
MOST = 12                                                # characters in one scene

_T = lambda name, x, y, w, d, round_=False: {"name": name, "at": [x, y], "size": [w, d], "round": round_}

# The sets a scene can be built on. "area" is the acting area [x0, x1, y0, y1] in metres (the camera side is -Y); "plan" is how much
# of the floor the floor plan shows; "things" are what stands there, to place characters around (name, centre, width and depth);
# "view" is where the picture is taken from: how far round to the right the camera stands (degrees) and how high it looks from;
# "sky" is the colour behind the 3D view for each time of day. Each set's own docstring says more.
SETS = {
    "park": {"label": "Park", "about": "A lawn with a winding path, trees, a bench, a pond, a lamp post and flower beds.",
             "area": [-4, 4, -3, 1], "plan": [-8.3, 7.6, -3.6, 5.2], "times": ["day", "evening"], "view": {"turn": 24, "rise": 0.30},
             "sky": {"day": "#8dbcf0", "evening": "#6d5a8e"},
             "things": [_T("bench", 2.6, 1.6, 1.6, 0.6), _T("pond", -5.2, 3.2, 5.8, 3.6, True), _T("lamp", -3.2, 1.9, 0.4, 0.4, True), _T("tree", 5.5, 2.6, 1.6, 1.6, True),
                        _T("flowers", -0.8, 3.3, 2.8, 1.4), _T("flowers", 6.0, 0.5, 3.0, 1.4)]},
    "street": {"label": "Street", "about": "A small-town street: a row of colourful shopfronts and houses, a pavement, a road, street lamps and a zebra crossing.",
               "area": [-9, 9, -1.6, 0.4], "plan": [-10, 10, -4.6, 2.4], "times": ["day", "evening"], "view": {"turn": 28, "rise": 0.26},
               "sky": {"day": "#93bff0", "evening": "#4a4372"},
               "things": [_T("shops and houses", 0, 1.7, 20, 1.4), _T("bench", 2.9, 0.56, 1.4, 0.42), _T("road", 0, -3.4, 20, 2.4), _T("lamp", -8, -1.9, 0.3, 0.3, True),
                          _T("lamp", 0, -1.9, 0.3, 0.3, True), _T("lamp", 8, -1.9, 0.3, 0.3, True), _T("tree", -4, -1.7, 0.9, 0.9, True), _T("tree", 4, -1.7, 0.9, 0.9, True)]},
    "forest": {"label": "Forest clearing", "about": "A storybook forest clearing: tall pines and round trees, a fallen log to sit on, mushrooms, rocks, ferns and a little stream.",
               "area": [-3.5, 3.5, -2.5, 1.5], "plan": [-5.5, 5.5, -3.5, 4.4], "times": ["day", "evening"], "view": {"turn": 22, "rise": 0.30},
               "sky": {"day": "#a8d0d8", "evening": "#141d38"},
               "things": [_T("log", 2.2, 0.6, 2.2, 0.45), _T("stream", 0, 3.5, 11, 1.2), _T("trees", -4.9, 0.5, 1.0, 5.5), _T("trees", 4.9, 0.5, 1.0, 5.5)]},
    "cookie_shop": {"label": "Cookie shop", "about": "A colourful cookie shop on a small plaza, with a giant cookie turning on its roof and two café tables outside.",
                    "area": [-5, 5, -5.5, -0.9], "plan": [-7, 7, -6.2, 1.0], "times": ["day"], "view": {"turn": 20, "rise": 0.28},
                    "sky": {"day": "#7aa6ee"},
                    "things": [_T("shop", 0, 0.5, 6, 1.0), _T("door", 1.75, -0.1, 1.1, 0.2), _T("window", -1.0, -0.26, 3.1, 0.32), _T("table", -2.6, -3.1, 1.0, 1.0, True),
                               _T("table", 2.3, -3.5, 1.0, 1.0, True), _T("tree", -6.2, -4.6, 0.8, 0.8, True), _T("tree", 6.3, -4.4, 0.8, 0.8, True)]},
    "kitchen": {"label": "Kitchen", "about": "A bright family kitchen: counters, a stove, a fridge, a window, and a table with four chairs.",
                "area": [-2.5, 3, -1.5, 1.6], "plan": [-4.5, 4.5, -2.6, 2.9], "times": ["day"], "view": {"turn": 16, "rise": 0.30},
                "sky": {"day": "#bcd9f6"},
                "things": [_T("counter", -1.0, 2.43, 6.9, 0.75), _T("fridge", 3.1, 2.4, 1.0, 0.8), _T("table", 1.2, 0.2, 1.8, 1.1), _T("chair", 1.2, -0.75, 0.4, 0.4),
                           _T("chair", 1.2, 1.15, 0.4, 0.4), _T("chair", 0.0, 0.2, 0.4, 0.4), _T("chair", 2.4, 0.2, 0.4, 0.4)]},
    "bedroom": {"label": "Bedroom", "about": "A cosy bedroom at night: a bed, a window with a moon, a bedside lamp, a rug, a shelf and a toy box.",
                "area": [-1, 3, -0.5, 2.2], "plan": [-4, 4, -1.6, 3.1], "times": ["night"], "view": {"turn": 14, "rise": 0.30},
                "sky": {"night": "#0b1030"},
                "things": [_T("bed", -2.3, 1.72, 1.6, 2.3), _T("rug", 1.3, 0.6, 2.5, 2.5, True), _T("toy box", 3.3, 2.52, 0.8, 0.65), _T("bedside lamp", -1.0, 2.65, 0.5, 0.5),
                           _T("window", 0.8, 3.0, 2.0, 0.16)]},
    "space": {"label": "Moon", "about": "The surface of a small moon: grey ground with craters, a rocket, a flag, a starry sky and a blue planet on the horizon.",
              "area": [-4, 3, -3, 1], "plan": [-5.5, 6.2, -4, 3.6], "times": ["night"], "view": {"turn": 24, "rise": 0.28},
              "sky": {"night": "#05060f"},
              "things": [_T("rocket", 4.6, 2.2, 1.9, 1.9, True), _T("flag", -2.25, 2.0, 0.8, 0.2)]},
    "stage": {"label": "Empty stage", "about": "An empty stage: a plain coloured floor, a soft sky and even lighting. A blank place for any group.",
              "area": [-5, 5, -3, 2], "plan": [-6, 6, -4, 3], "times": ["day"], "view": {"turn": 22, "rise": 0.28},
              "sky": {"day": "#8fb0e8"}, "things": []},
}


def slug(text):
    return re.sub(r"[^a-z0-9]+", "_", str(text).lower()).strip("_")[:48] or "scene"


def record(sid):
    if not ID.match(sid or ""): raise ValueError("that is not a scene in the library")
    return os.path.join(LIB, sid + ".json")


def folder(sid, *parts):
    record(sid)
    return os.path.join(LIB, sid, *parts)


def exists(sid):
    return bool(ID.match(sid or "")) and os.path.isfile(os.path.join(LIB, sid + ".json"))


def get(sid):
    """The scene as the studio and the agents see it: its record plus its id, its picture, when its 3D model was built,
    and for each character whether it is still in the character library ("name", "missing")."""
    p = record(sid)
    if not os.path.isfile(p): raise ValueError("that is not a scene in the library")
    e = clean(json.load(open(p))); e["id"] = sid
    for c in e["characters"]:
        try: c["name"] = json.load(open(charfiles.record(c["id"]))).get("name") or c["id"]
        except (OSError, ValueError): c["name"] = c["id"].replace("_", " ").title(); c["missing"] = True
    pic = os.path.join(LIB, sid + ".png"); glb = folder(sid, "view.glb")
    e["picture"] = f"/library/scenes/{sid}.png?t={int(os.path.getmtime(pic))}" if os.path.isfile(pic) else None
    e["built"] = os.path.getmtime(glb) if os.path.isfile(glb) else 0
    e["stale"] = bool(e["picture"]) and os.path.getmtime(pic) < os.path.getmtime(p) - 1          # changed since its picture was made
    return e


def everything():
    out = []
    for f in sorted(os.listdir(LIB)) if os.path.isdir(LIB) else []:
        if f.endswith(".json") and ID.match(f[:-5]):
            try: out.append(get(f[:-5]))
            except ValueError: pass
    return out


def _spot(at, area):
    """A place as [x, y] in metres, kept inside the acting area."""
    try: x, y = float(at[0]), float(at[1])
    except (TypeError, ValueError, IndexError): x, y = (area[0] + area[1]) / 2, (area[2] + area[3]) / 2
    return [round(max(area[0], min(area[1], x)), 2), round(max(area[2], min(area[3], y)), 2)]


def clean(data, old=None):
    """Only the fields a scene keeps, in the shapes they must have: a known set, a time that set has, characters inside its acting area."""
    e = dict(old or {})
    for k in FIELDS:
        if k in data: e[k] = data[k]
    e["name"] = re.sub(r"\s+", " ", str(e.get("name") or "")).strip()[:60] or "Scene"
    for k, n in (("about", 3000), ("from", 120)):
        if e.get(k) is not None: e[k] = str(e[k]).strip()[:n]
    e["set"] = e.get("set") if e.get("set") in SETS else "stage"
    s = SETS[e["set"]]; e["time"] = e.get("time") if e.get("time") in s["times"] else s["times"][0]
    chars = []; seen = set()
    for c in e.get("characters") if isinstance(e.get("characters"), list) else []:
        cid = c.get("id") if isinstance(c, dict) else None
        if not isinstance(cid, str) or not ID.match(cid) or cid in seen or len(chars) >= MOST: continue
        try: facing = round(((float(c.get("facing") or 0) + 180) % 360) - 180, 1)
        except (TypeError, ValueError): facing = 0.0
        if facing == -180: facing = 180.0
        seen.add(cid); chars.append({"id": cid, "at": _spot(c.get("at"), s["area"]), "facing": facing})
    e["characters"] = chars
    if not isinstance(e.get("source"), dict): e.pop("source", None)
    return {k: v for k, v in e.items() if k in FIELDS and (v not in (None, "") or k == "characters")}


def save(sid, data):
    """Change a scene (only the fields given). Returns it."""
    p = record(sid); old = json.load(open(p)) if os.path.isfile(p) else {}
    os.makedirs(LIB, exist_ok=True); json.dump(clean(data, old), open(p, "w"), indent=2)
    return get(sid)


def create(name, **fields):
    """A new scene under a free id made from its name."""
    base = slug(name); sid = base; k = 2
    while exists(sid): sid = f"{base[:45]}_{k}"; k += 1
    save(sid, {"name": name, **fields})
    return sid


def delete(sid):
    for f in (record(sid), os.path.join(LIB, sid + ".png")):
        if os.path.isfile(f): os.remove(f)
    shutil.rmtree(folder(sid), ignore_errors=True)


def free_spot(e):
    """Where the next character can stand: the place in the front half of the acting area that is farthest from everyone and everything there."""
    s = SETS[e["set"]]; x0, x1, y0, y1 = s["area"]; taken = [c["at"] for c in e["characters"]]; best = None
    blocks = [t for t in s["things"] if t["name"] not in ("rug", "road")]
    for j in range(5):
        for i in range(13):
            x = x0 + (x1 - x0) * (i + 0.5) / 13; y = y0 + (y1 - y0) * (0.25 + 0.12 * j)
            if any(abs(x - t["at"][0]) < t["size"][0] / 2 + 0.35 and abs(y - t["at"][1]) < t["size"][1] / 2 + 0.35 for t in blocks): continue
            near = min([((x - a) ** 2 + (y - b) ** 2) ** 0.5 for a, b in taken] or [9.0])
            score = min(near, 2.5) - 0.12 * abs(x - (x0 + x1) / 2) - 0.1 * j          # apart from the others, then near the middle and the front
            if best is None or score > best[0]: best = (score, [round(x, 2), round(y, 2)])
    return best[1] if best else _spot(None, s["area"])


def add_character(sid, cid, at=None, facing=None):
    """Stand a library character in a scene (or move it, if it is there already). Returns the scene."""
    e = get(sid)
    if not charfiles.exists(cid): raise ValueError(f"'{cid}' is not a character in the library (see: storyforge character list)")
    chars = [dict(c) for c in e["characters"]]; c = next((c for c in chars if c["id"] == cid), None)
    if c is None:
        if len(chars) >= MOST: raise ValueError(f"a scene holds {MOST} characters at most")
        c = {"id": cid, "at": free_spot(e), "facing": 0}; chars.append(c)
    if at is not None: c["at"] = list(at)
    if facing is not None: c["facing"] = facing
    return save(sid, {"characters": chars})


# ---- into a story

def story_kind(d):
    """Which form a story takes a scene in: "film", "page" (a story book or a skill's page), or "drawn" (a cinematic story, or one drawn in Python)."""
    from . import storyfiles
    if storyfiles.is_cinematic(d) or os.path.isfile(os.path.join(d, "film", "video.py")): return "drawn"
    return "page" if storyfiles.is_book(d) else "film"


def use(sid, story_dir):
    """Put a library scene into a story, in the form that kind of story takes. Returns what was done:
    {"kind": "film" | "page" | "drawn", "id": its id in the story, "name", "cast": {character id: its id in the film's cast},
     "left_out": [names that could not come], "files": [...], "say": a request for the story's chat}."""
    e = get(sid); d = story_dir; cp = os.path.join(d, "story.json"); kind = story_kind(d); name = e["name"]; s = SETS[e["set"]]
    where = s["label"].lower() + (f" ({e['time']})" if len(s["times"]) > 1 else ""); words = {"about": e["about"]} if e.get("about") else {}
    here = [c for c in e["characters"] if not c.get("missing")]; left = [c["name"] for c in e["characters"] if c.get("missing")]
    entry = {"name": name, **words, "set": e["set"], "time": e["time"]}; cast = {}; files = {}
    if kind == "film":
        placed = []
        for c in here:                                        # the characters join the story's cast the way `character use` brings them
            cfg = json.load(open(cp)); have = (cfg.get("cast") or {}).get(c["id"][:24])
            try:
                if have and have.get("name") == c["name"] and have.get("kind") == charfiles.cast_spec(c["id"])["kind"]: cast[c["id"]] = c["id"][:24]          # already in this story
                else: cast[c["id"]] = charfiles.use(c["id"], d)["id"]
            except ValueError: left.append(c["name"]); continue
            placed.append({"cast": cast[c["id"]], "id": c["id"], "at": c["at"], "facing": c["facing"]})
        entry["characters"] = placed; who = ", ".join(f'"{p["cast"]}"' for p in placed)
        say = (f"The scene \"{name}\" from the scene library is now in this story: it is listed under \"scenes\" in story.json as \"{sid}\""
               + (f", and its characters are in the cast as {who}, with their voices" if placed else "") + f". In scene.py, start from it with "
               f"`place = story.library_scene(\"{sid}\")`: that builds the {where} set and stands the characters at their spots. `place.handles` is what the set's own "
               f"build() returns and `place.actors` holds each character's Actor by cast id. Do not build that set or call story.cast() for those characters a second "
               f"time. Then direct the actors and add the cameras. ")
    else:
        entry["characters"] = [{"id": c["id"], "name": c["name"], "at": c["at"], "facing": c["facing"],
                                **{k: v for k, v in json.load(open(charfiles.record(c["id"]))).items() if k == "appearance" and v}} for c in here]
        pic = os.path.join(LIB, sid + ".png"); glb = folder(sid, "view.glb")
        if kind == "page":                                    # a page can only load files in its own folder: copy the picture and the model in
            page = os.path.join(d, "page")
            for key, src, ext in (("picture", pic, ".png"), ("model", glb, ".glb")):
                if os.path.isfile(src): shutil.copyfile(src, os.path.join(page, f"scene_{sid}{ext}")); files[key] = f"scene_{sid}{ext}"
            entry["files"] = files
            how = ("Its files are in the page folder: " + ", ".join(f"{v} (the {'picture of the whole scene' if k == 'picture' else '3D model of the whole scene, characters included; one unit is one metre, Y is up and the camera side is +Z'})"
                                                                     for k, v in files.items()) + ". Load the model with the page's 3D library, or show the picture. ") if files else \
                f"It has no picture or model yet (build them with `python3 -m storyforge scene picture {sid}` and use it again), so make the place from the description. "
        else:                                                 # drawn in code: the agent draws from the words and looks at the picture
            entry["pictures"] = [f"library/scenes/{sid}.png"] if os.path.isfile(pic) else []
            how = (f"Look at library/scenes/{sid}.png with the Read tool and draw this place and the people in it in this story's own style; do not paste the picture in. "
                   if entry["pictures"] else "It has no picture yet, so draw it from the description. ")
        who = ", ".join(c["name"] for c in here)
        say = (f"The scene \"{name}\" from the scene library is now listed under \"scenes\" in this story's story.json as \"{sid}\". It is the {where}"
               + (f", with {who} standing in it" if who else "") + ". " + how)
    cfg = json.load(open(cp)); cfg.setdefault("scenes", {})[sid] = entry; json.dump(cfg, open(cp, "w"), indent=2)
    if left: say += "Not brought along, because they are no longer in the character library or have no body, model or picture: " + ", ".join(left) + ". "
    say += "Bring the scene into the story" + (": " + words["about"] if words else ".")
    return {"kind": kind, "id": sid, "name": name, "cast": cast, "left_out": left, "files": list(files.values()), "say": say}


# ---- the conversation in which a scene is designed

def chat_load(sid):
    p = folder(sid, "chat.json")
    return json.load(open(p)) if os.path.isfile(p) else {"sessions": {}, "messages": []}


def chat_add(sid, role, text, meta=None, **extra):
    c = chat_load(sid); c["messages"].append({"role": role, "text": text, "time": time.time(), **(meta or {})}); c.update(extra)
    os.makedirs(folder(sid), exist_ok=True); json.dump(c, open(folder(sid, "chat.json"), "w"), indent=1)
    return c
