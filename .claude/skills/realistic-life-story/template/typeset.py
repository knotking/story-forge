"""Type drawn by a browser, for scripts Blender's own text cannot shape (Devanagari and other Indic scripts, Arabic, ...).

Run through uv by lifekit (never imported):  uv run -q --no-project --with playwright python typeset.py <jobs.json>
jobs.json is a list of {"text", "family", "weight", "italic", "px", "tracking", "out"}: each is drawn white on nothing at `px` pixels per em into
<out>.png, and <out>.json gets its size and where the baseline and the left edge of the ink box lie. Chromium shapes with HarfBuzz, so matras,
conjuncts and reordering are right. Fonts are the ones on this computer (fontconfig); nothing is downloaded.
"""
import json, os, sys, html
from playwright.sync_api import sync_playwright

jobs = json.load(open(sys.argv[1], encoding="utf-8"))
PAGE = """<!doctype html><meta charset="utf-8"><style>html,body{margin:0;background:transparent}
#b{display:inline-block;white-space:pre;color:#fff;padding:%(pad)dpx;line-height:1.5;font-family:%(family)s;font-weight:%(weight)s;font-style:%(style)s;
font-size:%(px)dpx;letter-spacing:%(tracking)sem;font-kerning:normal;text-rendering:geometricPrecision;-webkit-font-smoothing:antialiased}
#z{display:inline-block;width:0;height:0}</style><body><div id="b" lang="%(lang)s"><span id="t">%(text)s</span><span id="z"></span></div>"""
with sync_playwright() as pw:
    try: b = pw.chromium.launch()
    except Exception: b = pw.chromium.launch(channel="chrome")                 # the Chrome already on this computer
    p = b.new_page(viewport={"width": 4000, "height": 1200})
    for j in jobs:
        pad = int(j["px"] * 0.5)
        p.set_content(PAGE % dict(pad=pad, family=j["family"], weight=j.get("weight", 400), style="italic" if j.get("italic") else "normal", px=int(j["px"]),
                                  tracking=j.get("tracking", 0), lang=j.get("lang", "hi"), text=html.escape(j["text"])))
        p.evaluate("document.fonts.ready")
        m = p.evaluate("""() => { const b = document.getElementById('b').getBoundingClientRect(), t = document.getElementById('t').getBoundingClientRect(),
            z = document.getElementById('z').getBoundingClientRect();
            const used = [...document.fonts].filter(f => f.status === 'loaded').map(f => f.family);
            return {w: b.width, h: b.height, baseline: b.bottom - z.bottom, left: t.left - b.left, ink: t.width, fonts: used}; }""")
        os.makedirs(os.path.dirname(j["out"]), exist_ok=True)
        p.locator("#b").screenshot(path=j["out"] + ".png", omit_background=True)
        m["px"] = j["px"]; m["text"] = j["text"]; json.dump(m, open(j["out"] + ".json", "w", encoding="utf-8"), ensure_ascii=False)
    b.close()
print(f"typeset {len(jobs)} piece(s)")
