"""Presentations: the stories the `presentation` skill makes, a slide deck played as one web page.

    stories/<name>/page/deck.js                the words and structure (window.DECK = {...}), the file to edit
    stories/<name>/page/index.html, engine.js, deck.css, styles.css    the viewer, copied from the skill's template/
    stories/<name>/build/deck/                 PDFs and slide pictures (never committed)

    python3 -m storyforge deck <story> check [--style all]       does every slide fit in every style? writes page/poster.jpg
    python3 -m storyforge deck <story> pictures [--style <id>]   a PNG of every slide and a contact sheet
    python3 -m storyforge deck <story> pdf [--style <id>]        one slide per landscape page
    python3 -m storyforge deck <story> style <id>                make a style the deck's default
    python3 -m storyforge deck <story> add <picture> [--as name] copy a picture into the deck's folder

Standard library only; runs on the system Python. The browser work is in decktool.py, run through uv by `tool()`.
"""
import os, re, shutil, subprocess, sys

from .storyfiles import PAGE_FILE

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
TOOL = os.path.join(HERE, "decktool.py")
NEEDS = ("playwright", "pillow")
STYLES = ("corporate", "keynote", "poster", "editorial", "sketch", "blueprint", "classroom", "immersive", "minimal")       # as in the template's engine.js
PICTURES = ("png", "jpg", "jpeg", "webp", "gif", "svg")
STYLE_KEY = re.compile(r"""((?<![\\\w.-])["']?style["']?\s*:\s*["'])[a-z]*(["'])""")             # the deck's own "style": "..." (not one inside a string)


def is_deck(d):
    return all(os.path.isfile(os.path.join(d, "page", f)) for f in ("index.html", "deck.js", "engine.js"))


def set_style(d, style):
    """Make `style` the deck's default: the "style" line of page/deck.js."""
    if style not in STYLES: raise ValueError(f"no such style; choose one of: {', '.join(STYLES)}")
    p = os.path.join(d, "page", "deck.js")
    if not is_deck(d): raise ValueError("this story is not a presentation")
    text = open(p, encoding="utf-8").read()
    slides = re.search(r"""["']?slides["']?\s*:""", text)
    m = STYLE_KEY.search(text, 0, slides.start() if slides else len(text))            # it belongs above "slides"
    if m: new = text[:m.start()] + m.group(1) + style + m.group(2) + text[m.end():]
    elif STYLE_KEY.search(text): raise ValueError('move the "style" line of deck.js above "slides", then try again')
    else:
        new, n = re.subn(r"(window\.DECK\s*=\s*\{)", lambda w: w.group(1) + f'\n  "style": "{style}",', text, count=1)
        if not n: raise ValueError("deck.js has no window.DECK = { ... } to set the style in")
    open(p, "w", encoding="utf-8").write(new)


def add_picture(d, source, name=None):
    """Copy a picture the person gave (a chat attachment, a story's poster) beside the deck, where it can use it."""
    source = os.path.expanduser(source)
    if not os.path.isfile(source): source = os.path.join(REPO, source)
    if not os.path.isfile(source): raise ValueError("no such file")
    real = os.path.realpath(source); private = [os.path.join(REPO, "avatars"), os.path.join(REPO, "library", "characters"), os.path.join(REPO, "library", "scenes")]
    if any(real.startswith(p + os.sep) and (p.endswith("avatars") or os.path.dirname(real) != p) for p in private):
        raise ValueError("pictures of people kept in avatars/ and in the library's folders are not copied")
    ext = source.rsplit(".", 1)[-1].lower()
    if ext not in PICTURES: raise ValueError(f"only pictures can be added ({', '.join(PICTURES)})")
    stem = re.sub(r"[^A-Za-z0-9_-]+", "_", os.path.splitext(name or os.path.basename(source))[0]).strip("_-")[:60] or "picture"
    fn = f"{stem}.{ext}"
    if fn == "poster.jpg" or not PAGE_FILE.match(fn): fn = "picture_" + fn
    shutil.copyfile(source, os.path.join(d, "page", fn))
    return fn


def tool(d, what, style=None):
    """Run decktool.py through uv (which supplies the browser driver and Pillow) for this deck."""
    uv = shutil.which("uv")
    if not uv: sys.exit("uv is needed to check or export a presentation (https://docs.astral.sh/uv/). The page itself plays without it.")
    if not is_deck(d): sys.exit(f"{d} is not a presentation (it needs page/index.html, deck.js and engine.js)")
    if style and style != "all" and style not in STYLES: sys.exit(f"no such style; choose one of: {', '.join(STYLES)}, or all")
    cmd = [uv, "run", "--quiet", "--no-project"] + [x for n in NEEDS for x in ("--with", n)] + ["python", TOOL, d, what, style or "-"]
    code = subprocess.run(cmd).returncode
    if code: sys.exit(code)
