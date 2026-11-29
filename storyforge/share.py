"""Sharing: video shapes for each platform and the caption text to post with them (no Blender imports here)."""

# shape -> pixel size and how much to widen the lens so the action still fits a narrower frame
SHAPES = {
    "wide": {"label": "Widescreen 16:9", "resolution": [1920, 1080], "lens": 1.0},
    "vertical": {"label": "Vertical 9:16", "resolution": [1080, 1920], "lens": 0.72},
    "square": {"label": "Square 1:1", "resolution": [1080, 1080], "lens": 0.8},
}
PLATFORMS = {
    "youtube": {"label": "YouTube", "shape": "wide", "upload": "https://www.youtube.com/upload", "max_seconds": None, "title_max": 100},
    "shorts": {"label": "YouTube Shorts", "shape": "vertical", "upload": "https://www.youtube.com/upload", "max_seconds": 180, "title_max": 100},
    "reel": {"label": "Instagram Reel", "shape": "vertical", "upload": "https://www.instagram.com/", "max_seconds": 180, "title_max": None},
    "instagram": {"label": "Instagram post", "shape": "square", "upload": "https://www.instagram.com/", "max_seconds": 60, "title_max": None},
}


def caption(cfg, platform):
    """Title, description and hashtags for a platform, from the story's "publish" section or sensible defaults."""
    pub = cfg.get("publish", {}); title = pub.get("title") or cfg.get("title", "Untitled story")
    lines = cfg.get("lines", [])
    desc = pub.get("description") or (lines[0]["text"] if lines else "")
    tags = pub.get("tags") or ["animation", "3danimation", "shortfilm", "storytime", "blender"]
    hashtags = " ".join("#" + t.lstrip("#").replace(" ", "") for t in tags)
    if platform in ("youtube", "shorts"):
        extra = " #Shorts" if platform == "shorts" else ""
        return {"title": title[:PLATFORMS[platform]["title_max"]], "text": f"{desc}\n\n{hashtags}{extra}"}
    return {"title": "", "text": f"{title}\n\n{desc}\n\n{hashtags}"}


def warnings(platform, seconds):
    p = PLATFORMS[platform]; out = []
    if p["max_seconds"] and seconds > p["max_seconds"]:
        out.append(f"{p['label']} allows up to {p['max_seconds']} seconds; this film is {seconds:.0f}.")
    return out
