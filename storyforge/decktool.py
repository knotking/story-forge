"""The part of a presentation that needs a browser. Run through `storyforge.deck.tool()` (uv supplies playwright and Pillow),
never imported.
    python decktool.py <story folder> check | pictures | pdf <style id, all or ->
"""
import io, os, shutil, sys

from playwright.sync_api import sync_playwright
from PIL import Image, ImageDraw

D = os.path.abspath(sys.argv[1]); WHAT = sys.argv[2]; STYLE = None if sys.argv[3] == "-" else sys.argv[3]
NAME = os.path.basename(D.rstrip("/")); PAGE = os.path.join(D, "page"); OUT = os.path.join(D, "build", "deck")
URL = "file://" + os.path.join(PAGE, "index.html")
errors = []


def open_page(browser, query):
    ctx = browser.new_context(viewport={"width": 1280, "height": 720})
    p = ctx.new_page()
    p.on("pageerror", lambda e: errors.append(f"page error: {e}"))
    p.on("console", lambda m: errors.append(f"console: {m.text}") if m.type == "error" else None)

    def local_only(route):                                       # a deck must not need the web: refuse, and say what asked
        errors.append("the deck tries to load from the web: " + route.request.url[:120]); route.abort()
    p.route(lambda url: not url.startswith(("file:", "data:", "blob:", "about:")), local_only)
    p.goto(URL + query)
    try: p.wait_for_function("window.__ready === true", timeout=20000)
    except Exception: sys.exit("the deck did not start:\n  " + "\n  ".join(errors or ["no error was reported; check deck.js for a typing mistake"]))
    if p.evaluate("!window.DECK"): sys.exit("deck.js did not load:\n  " + "\n  ".join(errors or ["check it for a typing mistake"]))
    return p


def styles_asked(p, default_all):
    every = [s[0] for s in p.evaluate("window.deck.styles")]
    if STYLE == "all" or (STYLE is None and default_all): return every
    return [STYLE or p.evaluate("window.deck.defaultStyle")]


def shot(p, n, style):
    p.evaluate("([n, s]) => window.deck.show(n, s)", [n, style])
    p.wait_for_function("[...document.images].every(i => i.complete)")
    return p.screenshot()


def poster(p):
    """The picture the studio's home screen shows: the first slide in the deck's own style."""
    png = shot(p, 0, p.evaluate("window.deck.defaultStyle"))
    Image.open(io.BytesIO(png)).convert("RGB").resize((960, 540), Image.LANCZOS).save(os.path.join(PAGE, "poster.jpg"), quality=88)


def check(browser):
    p = open_page(browser, "?render=1"); count = p.evaluate("window.deck.count"); styles = styles_asked(p, True); bad = 0; notes = {}
    for style in styles:
        for n in range(count):
            r = p.evaluate("([n, s]) => window.deck.report(n, s)", [n, style])
            for kind in ("issues", "warnings"):
                for text in r[kind]: notes.setdefault((n + 1, r["type"], kind, text), []).append(style)
    for (n, kind_of_slide, kind, text), where in sorted(notes.items()):
        bad += kind == "issues"
        print(f"  {'PROBLEM' if kind == 'issues' else 'note':7} slide {n} ({kind_of_slide}), {'every style' if len(where) == len(styles) and len(styles) > 1 else ', '.join(where)}: {text}")
    poster(p)
    for e in sorted(set(errors)): print("  PROBLEM " + e); bad += 1
    print(f"checked {count} slides in {len(styles)} style{'s' if len(styles) > 1 else ''}: " + (f"{bad} problem(s) to fix" if bad else "everything fits, no errors") +
          "  (this finds text that overflows and missing files, not whether a slide looks good: look at the pictures)")
    return 1 if bad else 0


def pictures(browser):
    p = open_page(browser, "?render=1"); count = p.evaluate("window.deck.count")
    for style in styles_asked(p, False):
        d = os.path.join(OUT, "pictures", style); shutil.rmtree(d, ignore_errors=True); os.makedirs(d); shots = []
        for n in range(count):
            png = shot(p, n, style); open(os.path.join(d, f"slide-{n + 1:02d}.png"), "wb").write(png); shots.append(Image.open(io.BytesIO(png)).convert("RGB"))
        cols = 3 if count > 4 else 2; w, h, g = 520, 292, 10; rows = (count + cols - 1) // cols
        sheet = Image.new("RGB", (cols * (w + g) + g, rows * (h + g) + g), (128, 128, 128)); draw = ImageDraw.Draw(sheet)
        for i, im in enumerate(shots):
            x, y = g + (i % cols) * (w + g), g + (i // cols) * (h + g); sheet.paste(im.resize((w, h), Image.LANCZOS), (x, y))
            draw.rectangle([x, y, x + 24, y + 15], fill=(0, 0, 0)); draw.text((x + 5, y + 2), str(i + 1), fill=(255, 255, 255))
        sheet.save(os.path.join(d, "sheet.png")); print(f"{style}: {count} slides -> {os.path.relpath(d)}/ (sheet.png shows them all; open it with the Read tool)")
    poster(p)
    for e in sorted(set(errors)): print("  PROBLEM " + e)
    return 1 if errors else 0


def pdf(browser):
    os.makedirs(OUT, exist_ok=True); p = open_page(browser, "?render=1"); styles = styles_asked(p, False); count = p.evaluate("window.deck.count"); p.context.close()
    for style in styles:
        p = open_page(browser, f"?print=1&style={style}")
        out = os.path.join(OUT, f"{NAME}-{style}.pdf")
        p.pdf(path=out, width="1280px", height="720px", print_background=True, prefer_css_page_size=True); p.context.close()
        print(f"{style}: {count} slides, one to a page -> {os.path.relpath(out)} ({os.path.getsize(out) / 1e6:.1f} MB)")
    for e in sorted(set(errors)): print("  PROBLEM " + e)
    return 1 if errors else 0


def main():
    with sync_playwright() as pw:
        try: browser = pw.chromium.launch(channel="chrome")                # the Chrome already on this computer
        except Exception:
            try: browser = pw.chromium.launch()
            except Exception: sys.exit("no Chrome or Chromium was found on this computer, so the deck cannot be checked or exported here")
        code = {"check": check, "pictures": pictures, "pdf": pdf}[WHAT](browser); browser.close()
    sys.exit(code)


main()
