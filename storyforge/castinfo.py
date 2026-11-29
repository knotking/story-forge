"""What kinds of character exist and which parts of their look can be changed (no Blender imports here)."""

KINDS = {
    "robot": {"label": "Little robot", "look": {"body": "#f6f7f8", "accent": "#3fcbe1", "eyes": "#95f9ff", "antenna": "#ffda59"}},
    "baker": {"label": "Baker", "look": {"dress": "#f9a0bc", "apron": "#f6f6f3", "skin": "#f0cbb5", "hair": "#895939"}},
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
