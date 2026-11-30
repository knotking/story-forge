"""What kinds of character exist and how each can be shaped (no Blender imports here).

look   = colour slots, as "#rrggbb"
shape  = choices that change the model: each key has a default and the list of options
extras = things that can be added on top (any number)
"""
_PEOPLE_SHAPE = lambda hair, outfit: {"hair_style": [hair, ["short", "long", "pigtails", "bun", "ponytail", "curly", "balding", "bald"]],
                                      "outfit": [outfit, ["trousers", "shorts", "dress"]], "build": ["average", ["slim", "average", "broad"]],
                                      "body": ["cartoon", ["cartoon", "real"]]}      # real = natural adult proportions (smaller head, longer limbs)
_PEOPLE_EXTRAS = ["glasses", "hat", "cap", "crown", "beard", "backpack", "scarf"]
_P = lambda **kw: {"skin": "#e8b796", "hair": "#3b2414", "top": "#3f7fd9", "bottom": "#2f3a55", "shoes": "#3a2a20", "accent": "#e63946", **kw}

KINDS = {
    "man": {"label": "Man", "look": _P(), "shape": _PEOPLE_SHAPE("short", "trousers"), "extras": _PEOPLE_EXTRAS},
    "woman": {"label": "Woman", "look": _P(hair="#7a3b1d", top="#d94f7a", bottom="#d94f7a"), "shape": _PEOPLE_SHAPE("long", "dress"), "extras": _PEOPLE_EXTRAS},
    "boy": {"label": "Boy", "look": _P(hair="#2b1a10", top="#f2a33a", bottom="#3a6ea5", shoes="#d9d9d9"), "shape": _PEOPLE_SHAPE("short", "shorts"), "extras": _PEOPLE_EXTRAS},
    "girl": {"label": "Girl", "look": _P(hair="#e0b050", top="#8e5bd6", bottom="#8e5bd6", shoes="#ffffff"), "shape": _PEOPLE_SHAPE("pigtails", "dress"), "extras": _PEOPLE_EXTRAS},
    "grandpa": {"label": "Grandpa", "look": _P(hair="#d9d9d9", top="#5b7a5a", bottom="#5a4a3a"), "shape": _PEOPLE_SHAPE("balding", "trousers"),
                "extras": _PEOPLE_EXTRAS, "default_extras": ["glasses"]},
    "grandma": {"label": "Grandma", "look": _P(hair="#e6e6e6", top="#a65d8c", bottom="#a65d8c"), "shape": _PEOPLE_SHAPE("bun", "dress"),
                "extras": _PEOPLE_EXTRAS, "default_extras": ["glasses"]},
    "cat": {"label": "Cat", "look": {"fur": "#e8943a", "belly": "#fff3e0", "eyes": "#b7f06a"}},
    "dog": {"label": "Dog", "look": {"fur": "#a9743f", "belly": "#f1dcc0", "eyes": "#3a2a1a"}},
    "rabbit": {"label": "Rabbit", "look": {"fur": "#f2f2f2", "belly": "#ffffff", "eyes": "#d64a6a"}},
    "robot": {"label": "Little robot", "look": {"body": "#f6f7f8", "accent": "#3fcbe1", "eyes": "#95f9ff", "antenna": "#ffda59"}},
    "baker": {"label": "Baker", "look": {"dress": "#f9a0bc", "apron": "#f6f6f3", "skin": "#f0cbb5", "hair": "#895939"}},
    "hero:cap": {"label": "Hero: Captain America", "look": {}},
    "hero:iron": {"label": "Hero: Iron Man", "look": {}},
    "hero:thor": {"label": "Hero: Thor", "look": {}},
    "hero:hulk": {"label": "Hero: Hulk", "look": {}},
    "hero:widow": {"label": "Hero: Black Widow", "look": {}},
    "hero:hawk": {"label": "Hero: Hawkeye", "look": {}},
}
PEOPLE = ("man", "woman", "boy", "girl", "grandpa", "grandma")
ANIMALS = ("cat", "dog", "rabbit")


def look_for(kind, look=None):
    """Colours for a character: the kind's defaults with any chosen colours on top."""
    base = KINDS.get(kind, {}).get("look", {})
    return {**base, **{k: v for k, v in (look or {}).items() if k in base}}


def shape_for(kind, look=None):
    """Shape choices and extras for a character, from the same `look` dictionary."""
    info = KINDS.get(kind, {}); look = look or {}
    out = {k: (look.get(k) if look.get(k) in opts else default) for k, (default, opts) in info.get("shape", {}).items()}
    extras = look.get("extras", info.get("default_extras", []))
    if isinstance(extras, str): extras = [e.strip() for e in extras.split(",")]
    out["extras"] = [e for e in extras if e in info.get("extras", [])]
    return out
