"""What kinds of character exist and which parts of their look can be changed (no Blender imports here)."""

KINDS = {
    "robot": {"label": "Little robot", "look": {"body": "#f6f7f8", "accent": "#3fcbe1", "eyes": "#95f9ff", "antenna": "#ffda59"}},
    "baker": {"label": "Baker", "look": {"dress": "#f9a0bc", "apron": "#f6f6f3", "skin": "#f0cbb5", "hair": "#895939"}},
    "man": {"label": "Man", "look": {"skin": "#e8b796", "hair": "#3b2414", "top": "#3f7fd9", "bottom": "#2f3a55", "shoes": "#3a2a20"}},
    "woman": {"label": "Woman", "look": {"skin": "#e8b796", "hair": "#7a3b1d", "top": "#d94f7a", "bottom": "#d94f7a", "shoes": "#3a2a20"}},
    "boy": {"label": "Boy", "look": {"skin": "#e8b796", "hair": "#2b1a10", "top": "#f2a33a", "bottom": "#3a6ea5", "shoes": "#d9d9d9"}},
    "girl": {"label": "Girl", "look": {"skin": "#e8b796", "hair": "#e0b050", "top": "#8e5bd6", "bottom": "#8e5bd6", "shoes": "#ffffff"}},
    "cat": {"label": "Cat", "look": {"fur": "#e8943a", "belly": "#fff3e0", "eyes": "#b7f06a"}},
    "hero:cap": {"label": "Hero: Captain America", "look": {}},
    "hero:iron": {"label": "Hero: Iron Man", "look": {}},
    "hero:thor": {"label": "Hero: Thor", "look": {}},
    "hero:hulk": {"label": "Hero: Hulk", "look": {}},
    "hero:widow": {"label": "Hero: Black Widow", "look": {}},
    "hero:hawk": {"label": "Hero: Hawkeye", "look": {}},
}


def look_for(kind, look=None):
    """The full look for a character: the kind's defaults with any chosen colours on top."""
    return {**KINDS.get(kind, {}).get("look", {}), **(look or {})}
