"""The part of a presentation that needs a browser. Run through `storyforge.deck.tool()` (uv supplies playwright and Pillow),
never imported.
    python decktool.py <story folder> check | pictures | pdf | pptx | video <style id, all or -> [pictures]
    python decktool.py <story folder> audio - <wav>=<name beside the deck> ...        (to .mp3)
    python decktool.py <story folder> clip - <video file> <name beside the deck> <from seconds> <to seconds>
"""
import io, json, os, re, shutil, subprocess, sys, time

from playwright.sync_api import sync_playwright
from PIL import Image, ImageDraw

D = os.path.abspath(sys.argv[1]); WHAT = sys.argv[2]; STYLE = None if sys.argv[3] == "-" else sys.argv[3]
NAME = os.path.basename(D.rstrip("/")); PAGE = os.path.join(D, "page"); OUT = os.path.join(D, "build", "deck")
URL = "file://" + os.path.join(PAGE, "index.html"); MORE = sys.argv[4:]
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


def ffmpeg(*args):
    import imageio_ffmpeg
    r = subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(), "-y", "-hide_banner", "-loglevel", "error", *args], capture_output=True, text=True)
    if r.returncode: sys.exit("ffmpeg could not do it:\n" + r.stderr[-1500:])


def audio(_):
    """Recordings made as .wav become small .mp3 files beside the deck."""
    for job in MORE:
        src, dst = job.rsplit("=", 1); ffmpeg("-i", src, "-ac", "1", "-b:a", "96k" if dst.startswith("music_") else "64k", os.path.join(PAGE, dst))
    return 0


def clip(_):
    """A piece of another video, made small enough to sit on a slide."""
    src, dst, t0, t1 = MORE[0], MORE[1], float(MORE[2]), float(MORE[3])
    ffmpeg(*(["-ss", str(t0)] if t0 > 0 else []), *(["-t", str(t1 - t0)] if t1 > t0 else []), "-i", src, "-vf", "scale=1280:-2", "-c:v", "libx264", "-preset", "veryfast", "-crf", "27", "-pix_fmt", "yuv420p",
           "-c:a", "aac", "-b:a", "96k", "-movflags", "+faststart", os.path.join(PAGE, dst))
    print(f"added page/{dst} ({os.path.getsize(os.path.join(PAGE, dst)) / 1e6:.1f} MB)")
    return 0


def video(browser):
    """Film the deck playing by itself (each slide for its narration or its seconds) and lay the narrator, music and effects under it."""
    os.makedirs(OUT, exist_ok=True); tmp = os.path.join(OUT, "video_tmp"); shutil.rmtree(tmp, ignore_errors=True)
    probe = open_page(browser, "?render=1"); style = STYLE if STYLE and STYLE != "all" else probe.evaluate("window.deck.defaultStyle"); plan = probe.evaluate("window.deck.timeline()"); probe.context.close()
    size = {"width": 1920, "height": 1080}; ctx = browser.new_context(viewport=size, record_video_dir=tmp, record_video_size=size)
    began = time.time(); p = ctx.new_page(); p.on("pageerror", lambda e: errors.append(f"page error: {e}"))
    p.goto(URL + f"?record=1&style={style}"); p.wait_for_function("window.__ready === true", timeout=20000)
    print(f"filming {len(plan)} slides in the {style} style; this takes as long as the deck plays", flush=True)
    p.wait_for_function("window.__done === true", timeout=3_600_000, polling=250)
    t0, t1, origin, log = p.evaluate("[window.__t0 / 1000, window.__end / 1000, performance.timeOrigin / 1000, window.__log]")
    p.wait_for_timeout(900); raw = p.video.path(); ctx.close()
    total = t1 - t0 + 0.8; ins = ["-ss", f"{max(0, t0 - began):.3f}", "-t", f"{total:.3f}", "-i", raw]; parts = []; k = 1
    events = [(origin + e["t"] - t0, e) for e in log if origin + e["t"] - t0 > -0.5]
    music = [(t, e) for t, e in events if e["kind"] == "music"]
    for i, (t, e) in enumerate(music):                              # music runs from where it starts to where other music (or silence) takes over
        if not e["file"]: continue
        until = music[i + 1][0] if i + 1 < len(music) else total; t = max(0, t)
        ins += ["-stream_loop", "-1", "-i", os.path.join(PAGE, e["file"])]
        parts.append(f"[{k}:a]atrim=0:{max(0.1, until - t):.3f},volume={e['volume'] * 0.7:.3f},afade=t=out:st={max(0, until - t - 1):.3f}:d=1,adelay={int(t * 1000)}:all=1[a{k}]"); k += 1
    for t, e in events:
        if e["kind"] in ("say", "effect") and os.path.isfile(os.path.join(PAGE, e["file"])):
            ins += ["-i", os.path.join(PAGE, e["file"])]; parts.append(f"[{k}:a]volume={e['volume']:.3f},adelay={int(max(0, t) * 1000)}:all=1[a{k}]"); k += 1
    out = os.path.join(OUT, f"{NAME}.mp4"); look = ["-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p", "-r", "30", "-movflags", "+faststart"]
    if parts:
        mix = ";".join(parts) + ";" + "".join(f"[a{i}]" for i in range(1, k)) + f"amix=inputs={k - 1}:normalize=0:duration=longest,apad[mix]"
        ffmpeg(*ins, "-filter_complex", mix, "-map", "0:v", "-map", "[mix]", *look, "-c:a", "aac", "-b:a", "160k", "-ar", "44100", "-ac", "2", "-t", f"{total:.3f}", out)
    else: ffmpeg(*ins, "-an", *look, out)
    shutil.rmtree(tmp, ignore_errors=True)
    said = sum(1 for _, e in events if e["kind"] == "say")
    print(f"{total:.0f} s, {len(plan)} slides, {said} narrated -> {os.path.relpath(out)} ({os.path.getsize(out) / 1e6:.1f} MB)" + ("" if said else "  (silent: run `deck <story> narrate` first for a narrated video)") +
          "\n  The sound of videos placed on slides is not in the film. Nobody has watched or listened to it: play it before sharing.")
    for e in sorted(set(errors)): print("  PROBLEM " + e)
    return 0


PALETTE = {"corporate": ("ffffff", "14213a", "1857b6", "50596e"), "keynote": ("0b0c10", "f5f5f7", "6cb6ff", "a9abb8"), "poster": ("f5eedc", "14110f", "b81d13", "3c352e"),
           "editorial": ("f8f4ec", "1c1915", "93281c", "59524a"), "sketch": ("fcf9f0", "1f2c4a", "b23c0a", "465272"), "blueprint": ("0d3560", "eef6ff", "8fd8ff", "b9d3ee"),
           "classroom": ("fff4d9", "2a2150", "6a2fd0", "4c4470"), "immersive": ("080a22", "f1f2ff", "7df0ff", "b6bbe6"), "minimal": ("f3f0e8", "23211e", "a8321f", "5c574e")}


def pptx(browser):
    """A PowerPoint file. By default the words, tables, charts and pictures are real PowerPoint objects that can be edited, in a plain version
    of the style's colours; with `pictures` every slide is one exact picture of itself. Animations, sound and transitions do not carry over."""
    from pptx import Presentation
    from pptx.util import Inches, Pt
    from pptx.dml.color import RGBColor
    from pptx.chart.data import CategoryChartData
    from pptx.enum.chart import XL_CHART_TYPE, XL_LEGEND_POSITION
    from pptx.enum.text import PP_ALIGN
    p = open_page(browser, "?render=1"); deck = p.evaluate("window.DECK"); slides = [s for s in deck.get("slides", []) if isinstance(s, dict)]
    style = STYLE if STYLE and STYLE != "all" else p.evaluate("window.deck.defaultStyle"); exact = "pictures" in MORE
    bg, ink, accent, muted = (RGBColor.from_string(c.upper()) for c in PALETTE.get(style, PALETTE["corporate"]))
    prs = Presentation(); prs.slide_width = Inches(13.333); prs.slide_height = Inches(7.5); W, H = 13.333, 7.5; skipped = 0
    plain = lambda t: re.sub(r"\*\*|`", "", str(t if t is not None else ""))
    words = lambda x: plain(x.get("text") or x.get("name") or x.get("what") or "") if isinstance(x, dict) else plain(x)

    def box(sl, x, y, w, h, lines, size=20, color=None, bold=False, align=None, font=None):
        tb = sl.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h)); tf = tb.text_frame; tf.word_wrap = True; first = True
        for ln in lines if isinstance(lines, list) else [lines]:
            t, sz, col, b = ln if isinstance(ln, tuple) else (ln, size, color, bold)
            if t in (None, ""): continue
            para = tf.paragraphs[0] if first else tf.add_paragraph(); first = False; r = para.add_run(); r.text = plain(t); r.font.size = Pt(sz); r.font.bold = bool(b); r.font.color.rgb = col or ink
            if font: r.font.name = font
            if align: para.alignment = align
        return tb

    def pic(sl, fn, x, y, w, h):
        from PIL import Image as Im
        path = os.path.join(PAGE, str(fn or ""))
        if not os.path.isfile(path) or path.lower().endswith(".svg"): return False
        im = Im.open(path); k = min(w / im.width, h / im.height); pw, ph = im.width * k, im.height * k; buf = io.BytesIO(); im.convert("RGBA").save(buf, "PNG"); buf.seek(0)
        sl.shapes.add_picture(buf, Inches(x + (w - pw) / 2), Inches(y + (h - ph) / 2), Inches(pw), Inches(ph)); return True

    for n, s in enumerate(slides):
        sl = prs.slides.add_slide(prs.slide_layouts[6]); kind = s.get("type") or "bullets"
        if s.get("notes"): sl.notes_slide.notes_text_frame.text = plain(s["notes"])
        if exact:
            sl.shapes.add_picture(io.BytesIO(shot(p, n, style)), 0, 0, prs.slide_width, prs.slide_height); continue
        sl.background.fill.solid(); sl.background.fill.fore_color.rgb = bg
        big = kind in ("title", "section", "closing"); top = 2.3 if big else 0.55
        box(sl, 0.8, top, W - 1.6, 1.7, [(s.get("kicker"), 14, accent, True), (s.get("title") if kind != "quote" else None, 44 if big else 30, ink, True), (s.get("sub"), 20, muted, False)])
        y, h, x, w = (4.4, 2.4, 0.8, W - 1.6) if big else (2.0, 4.6, 0.8, W - 1.6); items = s.get("items") or s.get("options") or []
        if kind in ("bullets", "closing", "quiz", "poll"):
            lines = []
            for i, it in enumerate(items):
                lines.append((("• " if kind in ("bullets", "closing") else f"{i + 1}. ") + words(it), 24, ink, True))
                if isinstance(it, dict) and it.get("detail"): lines.append(("   " + it["detail"], 16, muted, False))
            box(sl, x, y, w, h, lines + [(s.get("cta"), 26, accent, True), (s.get("text"), 18, muted, False), (s.get("explain"), 16, muted, False)])
        elif kind in ("columns", "compare"):
            cols = s.get("columns") or [s.get("left") or {}, s.get("right") or {}]; cw = w / max(1, len(cols))
            for i, c in enumerate(cols):
                box(sl, x + i * cw, y, cw - 0.3, h, [(c.get("heading"), 24, accent, True), (c.get("text"), 18, ink, False)] + [("• " + words(it), 18, ink, False) for it in c.get("items") or []] + [(c.get("verdict"), 18, muted, True)])
        elif kind == "stat":
            stats = s.get("stats") or [{"value": s.get("value"), "label": s.get("label")}]; cw = w / max(1, len(stats))
            for i, c in enumerate(stats): box(sl, x + i * cw, y, cw - 0.3, 2.6, [(c.get("value"), 60 if len(stats) < 3 else 44, accent, True), (c.get("label"), 20, ink, False)])
            box(sl, x, y + 2.9, w, 1.4, s.get("text"), 18, muted)
        elif kind == "quote":
            box(sl, 1.4, 1.6, W - 2.8, 4.4, [("“" + plain(s.get("text")) + "”", 32, ink, False), (" ", 12, ink, False), (s.get("by"), 20, accent, True), (s.get("where"), 16, muted, False)])
        elif kind == "image":
            imgs = s.get("images") or []
            if imgs:
                cw = w / len(imgs)
                for i, im in enumerate(imgs): pic(sl, im.get("src"), x + i * cw, y, cw - 0.2, h - 0.6); box(sl, x + i * cw, y + h - 0.5, cw - 0.2, 0.5, im.get("caption"), 14, muted)
            else:
                has = bool(s.get("text") or items); left = s.get("side") == "left"; pw = w / 2 if has else w
                pic(sl, s.get("image"), x + (0 if left or not has else w / 2), y, pw - 0.2, h - 0.5); box(sl, x + (0 if left or not has else w / 2), y + h - 0.45, pw, 0.45, s.get("caption"), 14, muted)
                if has: box(sl, x + (w / 2 if left else 0), y, w / 2 - 0.3, h, [(s.get("text"), 20, ink, False)] + [("• " + words(it), 20, ink, False) for it in items])
        elif kind in ("timeline", "process"):
            ev = s.get("events") or s.get("steps") or []; cw = w / max(1, len(ev))
            for i, e in enumerate(ev):
                e = e if isinstance(e, dict) else {"name": e}
                box(sl, x + i * cw, y, cw - 0.25, h, [(e.get("when") or str(i + 1), 16, accent, True), (e.get("what") or e.get("name"), 22, ink, True), (e.get("detail"), 15, muted, False)])
        elif kind == "table":
            head = s.get("head") or []; rows = s.get("rows") or []; cols = max([len(head)] + [len(r) for r in rows] + [1])
            t = sl.shapes.add_table(len(rows) + (1 if head else 0), cols, Inches(x), Inches(y), Inches(w), Inches(min(h, 0.5 * (len(rows) + 1)))).table
            for j, r in enumerate(([head] if head else []) + rows):
                for i in range(cols): t.cell(j, i).text = plain(r[i]) if i < len(r) else ""
            box(sl, x, y + h - 0.4, w, 0.4, s.get("caption"), 14, muted)
        elif kind == "chart":
            data = CategoryChartData(); data.categories = [plain(l) for l in s.get("labels") or []]
            for sr in s.get("series") or [{"name": s.get("name") or "", "values": s.get("values") or []}]: data.add_series(plain(sr.get("name") or " "), [float(v) for v in sr.get("values") or []])
            which = {"line": XL_CHART_TYPE.LINE_MARKERS, "donut": XL_CHART_TYPE.DOUGHNUT}.get(s.get("chart"), XL_CHART_TYPE.BAR_CLUSTERED if s.get("horizontal") else XL_CHART_TYPE.COLUMN_CLUSTERED)
            ch = sl.shapes.add_chart(which, Inches(x), Inches(y), Inches(w), Inches(h - 0.5), data).chart; ch.has_legend = which == XL_CHART_TYPE.DOUGHNUT or len(list(ch.plots[0].series)) > 1
            if ch.has_legend: ch.legend.position = XL_LEGEND_POSITION.BOTTOM; ch.legend.include_in_layout = False
            ch.plots[0].has_data_labels = True
            box(sl, x, y + h - 0.45, w, 0.45, s.get("caption"), 14, muted)
        elif kind == "code":
            code = s.get("code"); box(sl, x, y, w, h, [(l or " ", 14, ink, False) for l in (code if isinstance(code, list) else str(code or "").split("\n"))], font="Courier New")
        elif kind == "video":
            path = os.path.join(PAGE, str(s.get("video") or ""))
            if os.path.isfile(path) and path.endswith(".mp4"): sl.shapes.add_movie(path, Inches(x + 1.5), Inches(y), Inches(w - 3), Inches(h - 0.5), mime_type="video/mp4")
            else: skipped += 1
            box(sl, x, y + h - 0.45, w, 0.45, s.get("caption"), 14, muted)
        if s.get("source"): box(sl, 0.8, H - 0.75, W - 1.6, 0.4, "Source: " + plain(s["source"]), 11, muted)
        for e in s.get("elements") or []:
            if not isinstance(e, dict): continue
            ex, ey, ew, eh = (float(e.get(k) if e.get(k) is not None else d) / 100 for k, d in (("x", 35), ("y", 35), ("w", 30), ("h", 30)))
            if e.get("kind") == "image" and pic(sl, e.get("src"), ex * W, ey * H, ew * W, eh * H): continue
            if e.get("text"): box(sl, ex * W, ey * H, ew * W, max(0.5, eh * H), e["text"], 20, accent if e.get("color") == "accent" else ink, bool(e.get("bold")), PP_ALIGN.CENTER if e.get("align") == "center" else None)
            else: skipped += 1
    os.makedirs(OUT, exist_ok=True); out = os.path.join(OUT, f"{NAME}{'-pictures' if exact else ''}.pptx"); prs.save(out)
    print(f"{len(slides)} slides -> {os.path.relpath(out)} ({os.path.getsize(out) / 1e6:.1f} MB). " + ("Each slide is one picture: it looks exactly like the deck but its words cannot be edited." if exact else
          "Words, tables, charts and pictures can be edited in PowerPoint; the look is a plain version of the style." + (f" {skipped} drawing(s), shape(s) or video(s) were left out." if skipped else "")) +
          " Animations, transitions and sound do not carry over. It has not been opened in PowerPoint here.")
    return 0


def main():
    if WHAT in ("audio", "clip"): sys.exit({"audio": audio, "clip": clip}[WHAT](None))
    with sync_playwright() as pw:
        try: browser = pw.chromium.launch(channel="chrome")                # the Chrome already on this computer
        except Exception:
            try: browser = pw.chromium.launch()
            except Exception: sys.exit("no Chrome or Chromium was found on this computer, so the deck cannot be checked or exported here")
        code = {"check": check, "pictures": pictures, "pdf": pdf, "video": video, "pptx": pptx}[WHAT](browser); browser.close()
    sys.exit(code)


main()
