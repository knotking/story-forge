"""story-forge command line.

    python3 -m storyforge setup                  check a new machine and install voices (add --check to only report)
    python3 -m storyforge doctor                 check Blender and voice engines
    python3 -m storyforge new <name>             scaffold stories/<name>/ as a film (add --book for a story book: an interactive page,
                                                 --cinematic for a hand-drawn 2D animation, or --clay for a Claymation film: a film in the
                                                 stop-motion clay look, "style": "clay" in its story.json; --timeline for a Tech
                                                 timeline: a 3D technology history explainer, "genre": "timeline")
    python3 -m storyforge cine <story> build     a cinematic story: join its drawing code into page/index.html (also: audio,
                                                 stills 1,4.5,9, design, render [--draft] [--from 3 --to 8])
    python3 -m storyforge pyfilm <story> voice   a story drawn in Python (a skill's kind): speak its narration (also: cast, stills 4,12.5,
                                                 render [--from 10 --to 20]); see pyfilm.py
    python3 -m storyforge deck <story> check     a presentation: does every slide fit in every style (also: pictures, pdf, pptx, video, single,
                                                 narrate, music <style>, style <id>, brand, add <file>, clip <story>, template-save, template-use); see deck.py
    python3 -m storyforge templates              the presentation templates in the library (also: add <zip or folder>, delete <id>, pictures)
    python3 -m storyforge skill list             the skills, and which add a kind of story (also: skill add <zip or folder> [--makes "Comic
                                                 strip"], skill remove <name>); new <name> --kind <skill> starts a story of that kind
    python3 -m storyforge look <story>           open a story book's page unseen and save a picture of it (--press "#bStart,#bNext" clicks first)
    python3 -m storyforge voices <story>         synthesize voices, music and sound effects
    python3 -m storyforge cast <story>           render portraits of the story's characters
    python3 -m storyforge build <story>          build the Blender scene (saved as a .blend)
    python3 -m storyforge stills <story> 1,240   render preview frames as PNGs
    python3 -m storyforge previs <story>         gray-box previs: slate-stamped clips per shot + prompt sheet for AI video models
    python3 -m storyforge draft <story>          quick low-resolution video with sound, to check motion
    python3 -m storyforge render <story>         render the final MP4 with sound
    python3 -m storyforge make <story>           voices + build + render
    python3 -m storyforge export <story> reel    the film shaped for a platform (youtube, shorts, reel, instagram) + caption
    python3 -m storyforge avatar <id>            build a photo/video/camera character in the background and render pictures of it
    python3 -m storyforge character list         the character library: characters made once and reused in any kind of story (also:
                                                 show <id>, new "<name>" [--about ".."], picture <id>, use <id> <story>, web "<who>",
                                                 web "<page title>" --pull [--into <id>], pull <id> <link to a picture or .glb>, delete <id>)
    python3 -m storyforge scene list             the scene library: places with characters standing in them, reused in any kind of story
                                                 (also: show <id>, new "<name>" [--set park --time evening --about ".."], add <id> <character id>
                                                 [--at x,y --facing deg], picture <id>, use <id> <story>, delete <id>)
    python3 -m storyforge pack <story>           bundle a story into one file to send to someone (unpack <file> adds it)
    python3 -m storyforge post <story> youtube   upload to YouTube, private by default (after youtube-login; untested)
    python3 -m storyforge launcher               add story-forge to the desktop's application menu
    python3 -m storyforge studio                 open the browser studio (script, timeline, previews)

<story> is a folder name under stories/ or a path to a story folder.
"""
import argparse, json, os, re, shutil, subprocess, sys

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RUN = os.path.join(REPO, "storyforge", "bl", "run.py")


def blender():
    exe = os.environ.get("STORYFORGE_BLENDER") or shutil.which("blender")
    if not exe:
        sys.exit("Blender not found. Install it or set STORYFORGE_BLENDER to the blender executable.")
    return exe


def story_dir(arg):
    for cand in (arg, os.path.join(REPO, "stories", arg)):
        if os.path.isfile(os.path.join(cand, "story.json")):
            return os.path.abspath(cand)
    sys.exit(f"No story.json found for '{arg}' (looked in ./{arg} and stories/{arg}).")


def out(d, *parts):
    return os.path.join(d, "build", *parts)


def name_of(d):
    return os.path.basename(d.rstrip("/"))


def run_blender(args, log):
    os.makedirs(os.path.dirname(log), exist_ok=True)
    with open(log, "w") as f:
        code = subprocess.run([blender(), "-b"] + args, stdout=f, stderr=subprocess.STDOUT).returncode
    lines = open(log, errors="replace").read().splitlines()
    for l in lines:
        if "[storyforge]" in l: print(l.split("|")[-1].strip() if "|" in l else l)
    errors = [l for l in lines if "Traceback (most recent call last)" in l or "Error: Python:" in l]
    if any("Shadow buffer full" in l for l in lines): print("note: Blender ran short of shadow memory on some frames; a few shadows may be missing")
    if code or errors:
        print("\n".join(lines[-25:])); sys.exit(f"Blender failed (log: {log})")


def cmd_doctor(_):
    exe = os.environ.get("STORYFORGE_BLENDER") or shutil.which("blender")
    v = subprocess.run([exe, "--version"], capture_output=True, text=True).stdout.splitlines()[0] if exe else "NOT FOUND"
    print("blender:", v)
    try:
        from . import tts; tts.Flite(); print("voice engine flite: ok")
    except Exception as e:
        print("voice engine flite: unavailable -", e)
    from . import tts as _t
    pv = _t.piper_voices()
    print("voice engine piper:", f"ok, {len(pv)} voices: {', '.join(pv)}" if pv else
          ("installed, but no voices downloaded" if shutil.which("piper") else "not installed (optional, natural voices)"))
    ev = _t.elevenlabs_voices()
    print("voice engine elevenlabs:", f"ok, {len(ev)} voices (use {{\"engine\": \"elevenlabs\", \"voice\": \"<name>\"}}): {', '.join(v['name'] for v in ev)}" if ev else
          (f"key found, but {_t.elevenlabs_problem() or 'the account has no voices'}" if _t.elevenlabs_key() else "not set up (optional, cloud voices)"))
    from . import agents as _a
    print("chat agents:", ", ".join(f"{x.label} {x.version() or 'NOT INSTALLED (run `storyforge setup`)'}" + (" (used first)" if x.id == _a.default_agent() else "") for x in _a.AGENTS.values()))


DEFAULT_VOICES = ["en_GB-alan-medium", "en_GB-jenny_dioco-medium", "en_US-amy-medium", "en_US-ryan-medium", "en_US-lessac-medium"]


def cmd_setup(a):
    """Check everything a new machine needs and install what can be installed without administrator rights."""
    from . import agents, tts
    ok = True
    exe = os.environ.get("STORYFORGE_BLENDER") or shutil.which("blender")
    if exe:
        print("[ok] Blender:", subprocess.run([exe, "--version"], capture_output=True, text=True).stdout.splitlines()[0])
    else:
        ok = False
        print("[missing] Blender 4.2 or newer. Install it from https://www.blender.org/download/ (or `sudo snap install blender --classic`),\n"
              "          then make sure `blender` is on the PATH or set STORYFORGE_BLENDER to the executable.")
    try:
        tts.Flite(); print("[ok] Flite voices (synthetic, offline)")
    except Exception:
        print("[optional] Flite voices not found. On Debian/Ubuntu: `sudo apt install libflite1`.")
    if not shutil.which("piper"):
        if shutil.which("uv") and not a.check:
            print("[installing] Piper natural voices (uv tool install piper-tts)...")
            subprocess.run(["uv", "tool", "install", "--python", "3.12", "piper-tts"], check=False)
        else:
            print("[missing] Piper natural voices. Install uv (https://docs.astral.sh/uv/) and run `storyforge setup` again.")
    if shutil.which("piper"):
        have = set(tts.piper_voices()); need = [v for v in DEFAULT_VOICES if v not in have]
        if need and not a.check:
            py = os.path.join(os.path.dirname(os.path.realpath(shutil.which("piper"))), "python"); os.makedirs(tts.PIPER_DIR, exist_ok=True)
            for v in need:
                print(f"[downloading] voice {v} (about 60 MB)...")
                subprocess.run([py, "-m", "piper.download_voices", "--data-dir", tts.PIPER_DIR, v], check=False, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        pv = tts.piper_voices(); print(f"[{'ok' if pv else 'missing'}] Piper voices: {', '.join(pv) or 'none downloaded'}")
        ok = ok and bool(pv)
    first = agents.ALL_AGENTS[agents.FIRST]                  # the agent this project uses first: downloaded here, signed in by the person
    if not first.available() and not a.check:
        try:
            cmd = agents.install_command(first.id)
            print(f"[installing] {first.label}, the AI agent the studio's chat uses first ({first.vendor}'s installer, into {agents.TOOLS}; it adds that folder to your shell's PATH)...")
            subprocess.run(cmd, check=False)
        except (OSError, ValueError) as e: print(f"[missing] {e}")
    if first.available():
        if first.id not in agents.AGENTS and not a.check and not os.environ.get("STORYFORGE_AGENTS"): agents.configure(first.id, enabled=True)
        print(f"[ok] {first.label} {first.version()}. Sign in once: run `{first.start if shutil.which(first.exe) else first.path()}` in a terminal (the studio never signs in for you).")
    else:
        ok = False; print(f"[missing] {first.label}, the AI agent the studio's chat uses first. Run `storyforge setup` (without --check) to download it, or see https://antigravity.google/docs/getting-started/?tab=cli")
    found = [x for x in agents.AGENTS.values() if x.available()]
    print(f"[{'ok' if found else 'missing'}] AI agents for the studio chat: " + (", ".join(x.label + (" (used first)" if x.id == agents.default_agent() else "") for x in found) or
          "none. Install Claude Code (https://claude.com/claude-code), Codex CLI, Gemini CLI or Antigravity CLI and sign in."))
    print("\nReady. Start the studio with:  uv run storyforge studio" if ok and found else "\nSome parts are missing; see above.")


def cmd_new(a):
    from . import storyfiles
    d = os.path.join(REPO, "stories", a.name)
    try: storyfiles.new_story(d, a.kind or ("cinematic" if a.cinematic else "book" if a.book else "clay" if a.clay else "timeline" if a.timeline else "film"))
    except ValueError as e: sys.exit(f"not created: {e}")
    if a.kind: return print("created", d, f"- its page is page/index.html; follow .claude/skills/{a.kind}/SKILL.md to make it")
    if a.cinematic: return print("created", d, "- a cinematic story: edit cinematic/src/ (beats.json and the drawing code) and cinematic/audio/audio.py")
    if a.clay: return print("created", d, "- a Claymation film (\"style\": \"clay\" in story.json): edit story.json (the words) and scene.py (the pictures); see .claude/skills/clay-story/SKILL.md")
    if a.timeline: return print("created", d, "- a Tech timeline (\"genre\": \"timeline\" in story.json): research it in research.md, then edit story.json (the words) and scene.py (the exhibits); see .claude/skills/tech-timeline-explainer-video/SKILL.md")
    print("created", d, "- a story book: edit page/index.html (start with STORY at the top of its script)" if a.book else "- edit story.json (the words) and scene.py (the pictures)")


def cmd_cine(a):
    """A cinematic story's own loop: build the page, make its sound, look at stills, render the MP4."""
    from . import cinematic
    d = story_dir(a.story)
    if not cinematic.is_cinematic(d): sys.exit(f"{d} is not a cinematic story (it has no cinematic/src/beats.json)")
    if a.what == "audio":
        for n in cinematic.voices(d): print(f"  narration at {n['t']:6.2f} s, {n['d']:5.2f} s long: {n['text'][:60]}")
        cinematic.build(d); cinematic.tool(d, "audio")
    cinematic.build(d)
    if a.what == "stills":
        if not a.times: sys.exit("give the times in seconds, for example: cine <story> stills 1,4.5,9")
        cinematic.tool(d, "stills", a.times, *(["--scale", "0.5"] if a.draft else []))
    elif a.what == "design": cinematic.tool(d, "design")
    elif a.what == "render":
        cinematic.tool(d, "render", *(["--scale", "0.5"] if a.draft else []), *(["--from", a.start] if a.start else []), *(["--to", a.to] if a.to is not None else []))


def cmd_pyfilm(a):
    """A story whose frames are drawn in Python: speak the narration, draw the character sheet or stills, render the video and its page."""
    from . import pyfilm
    d = story_dir(a.story)
    if a.what == "voice": return pyfilm.voice(d)
    pyfilm.tool(d, a.what, *([a.times] if a.times else []), *(["--from", a.start] if a.start else []), *(["--to", a.to] if a.to is not None else []))


def cmd_deck(a):
    """A presentation: check it, export it (PDF, PowerPoint, video, one file), narrate it, give it music, a style, a brand, files and clips."""
    from . import deck
    d = story_dir(a.story); name = name_of(d)
    if a.what in ("check", "pictures", "pdf", "pptx", "video"):
        if not deck.is_deck(d): sys.exit(f"{d} is not a presentation")
        if deck.upgrade(d): print("note: this deck now has the current viewer (the one it had is in build/deck/engine_before/)")
        bad, notes = deck.problems(d)
        for t in notes: print("  note    " + t)
        for t in bad: print("  PROBLEM " + t)
        deck.tool(d, a.what, a.style or (a.target if a.what != "pptx" else None), *(["pictures"] if a.what == "pptx" and (a.pictures or a.target == "pictures") else []))
        if bad and a.what == "check": sys.exit(1)
        return
    try:
        if not deck.is_deck(d): sys.exit(f"{d} is not a presentation")
        if a.what == "narrate": return deck.narrate(d)
        if a.what == "upgrade": return print("the deck now has the current viewer" if deck.upgrade(d, force=True) else "the deck already has the current viewer")
        if a.what == "brand": b = deck.brand_apply(d); return print(f"the brand kit is on {name}: " + ", ".join(f"{k} {v}" for k, v in b.items()))
        if a.what == "single":
            out, skipped = deck.single(d); print(f"one file with everything inside -> {os.path.relpath(out)} ({os.path.getsize(out) / 1e6:.1f} MB). Send it, or open it in any browser; it needs no internet.")
            if skipped: print("  left out because they are very large: " + ", ".join(skipped))
            return
        if not a.target: sys.exit(f"say what: deck <story> {a.what} <{'a style id' if a.what == 'style' else 'a music style, or none' if a.what == 'music' else 'a name or file'}>")
        if a.what == "style": deck.set_style(d, a.target); return print(f"{name} now opens in the {a.target} style")
        if a.what == "music":
            fn = deck.set_music(d, a.target); return print(f"{name} now plays page/{fn} under every slide (\"music\" in deck.js). Nobody has listened to it: play the deck with sound on (M)." if fn else f"{name} has no music now")
        if a.what == "template-save": return print(f"saved as the template \"{deck.template_save(d, a.target)}\" in library/templates/")
        if a.what == "template-use": k = deck.template_use(a.target, d); return print(f"{name} now holds the {a.target} template: {len(k['slides'])} slides to fill in")
        if a.what in ("character", "scene"):
            from . import charfiles, scenefiles
            r = (charfiles if a.what == "character" else scenefiles).use(a.target, d); return print(r.get("say") or r)
        if a.what == "clip":
            src = a.target if os.path.isfile(a.target) else next((f for f in (os.path.join(REPO, "stories", a.target, "build", a.target + ".mp4"), os.path.join(REPO, "stories", a.target, "page", "film.mp4")) if os.path.isfile(f)), None)
            if not src: sys.exit(f"not done: {a.target} is not a video file, and no story of that name has a finished video")
            fn = deck.safe_name(a.name or "clip_" + os.path.splitext(os.path.basename(a.target))[0], "mp4")
            return deck.tool(d, "clip", None, src, fn, a.start or 0, a.to if a.to is not None else 0)
        print(f"added page/{deck.add_file(d, a.target, a.name)} - name it in deck.js (a picture as \"image\", a video as \"video\", a sound as \"sound\" or \"music\", or any of them in an element's \"src\")")
    except ValueError as e: sys.exit(f"not done: {e}")


def cmd_templates(a):
    """The presentation templates kept in the library."""
    from . import deck
    try:
        if a.what == "add": return print(f"added the template \"{deck.template_add(a.target, a.name)}\"")
        if a.what == "delete": deck.template_delete(a.target); return print("deleted")
        if a.what == "pictures":                          # each template's first slide, for the Templates page
            import tempfile
            for t in deck.templates():
                if a.target and a.target != t["id"]: continue
                with tempfile.TemporaryDirectory() as tmp:
                    d = os.path.join(tmp, t["id"]); shutil.copytree(deck.TEMPLATE, os.path.join(d, "page")); deck.template_use(t["id"], d)
                    print(f"--- {t['id']}")
                    try: deck.tool(d, "check", "all" if a.all else None)
                    except SystemExit: pass                      # a template may have empty picture places; its first slide is still drawn
                    shutil.copyfile(os.path.join(d, "page", "poster.jpg"), os.path.join(deck.TEMPLATES, t["id"], "poster.jpg"))
            return
        for t in deck.templates(): print(f"{t['id']:24} {t['slides']:2} slides  {t['style']:10} {t['name']}: {t['about']}")
    except ValueError as e: sys.exit(f"not done: {e}")



def cmd_skill(a):
    """List skills, bring one in from a .zip or folder, or remove one. A skill with `makes:` adds a kind of story."""
    from . import skillfiles
    if a.what == "list":
        for s in skillfiles.skills(): print(f"  {s['name']:<24} " + (f"[makes: {s['makes']}] " if s["makes"] else "") + s["description"][:90])
        return
    if not a.target: sys.exit("say which: skill add <zip or folder>, or skill remove <name>")
    try:
        if a.what == "remove": skillfiles.remove_skill(a.target); return print("removed", a.target)
        name, kept, left = skillfiles.add_skill(os.path.expanduser(a.target), makes=a.makes, replace=a.replace, name=a.name)
    except ValueError as e: sys.exit(f"not done: {e}")
    s = skillfiles.read(name); print(f"added skill '{name}' ({len(kept)} files) in .claude/skills/{name}/")
    if left: print(f"left out {len(left)} files with names or kinds a skill does not keep: " + ", ".join(left[:8]) + (" ..." if len(left) > 8 else ""))
    print(f"It adds a kind of story: {s['makes']}. Start one with: python3 -m storyforge new <name> --kind {name}" if s["makes"] else
          "It is a recipe the assistant uses when it fits. To make it a kind of story, add it again with --makes \"Short Name\" --replace.")
    print("A skill is instructions the assistant will follow, and may hold scripts: read it if you are not sure about where it came from.")


def cmd_look(a):
    """Load a story book's page in a hidden browser, press the buttons asked for, save a picture and report the page's errors."""
    import tempfile
    d = story_dir(a.story); page = os.path.join(d, "page")
    if not os.path.isfile(os.path.join(page, "index.html")): sys.exit(f"{d} is not a story book (it has no page/index.html)")
    chrome = next((shutil.which(x) for x in ("google-chrome", "google-chrome-stable", "chromium", "chromium-browser", "chrome") if shutil.which(x)), None)
    if not chrome: sys.exit("no Chrome or Chromium was found on this computer, so the page cannot be looked at here")
    press = [x.strip() for x in (a.press or "").split(",") if x.strip()]; out_png = out(d, a.out or "look.png"); os.makedirs(os.path.dirname(out_png), exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        work = os.path.join(tmp, "page"); shutil.copytree(page, work)
        probe = ("<script>(function(){var P=" + json.dumps(press) + ",box;function show(m){if(!box){box=document.createElement('div');box.style.cssText='position:fixed;left:0;top:0;right:0;z-index:99999;"
                 "background:#b00020;color:#fff;font:14px monospace;padding:6px 10px;white-space:pre-wrap';document.documentElement.appendChild(box);}box.textContent+=m+'\\n';console.error('PAGE PROBLEM: '+m);}"
                 "addEventListener('error',function(e){show((e.message||'a file did not load')+(e.filename?' ('+e.filename.split('/').pop()+':'+e.lineno+')':''));},true);"
                 "addEventListener('unhandledrejection',function(e){show('promise: '+(e.reason&&e.reason.message||e.reason));});"
                 "P.forEach(function(sel,i){setTimeout(function(){var el=document.querySelector(sel);if(!el)show('nothing matches '+sel);else el.click();},1200+i*1500);});})();</script>")
        f = os.path.join(work, "index.html"); h = open(f, encoding="utf-8").read()
        open(f, "w", encoding="utf-8").write(h.replace("<head>", "<head>" + probe, 1) if "<head>" in h else probe + h)
        ms = int(1000 * (1.2 + 1.5 * len(press) + a.wait))
        r = subprocess.run([chrome, "--headless=new", "--no-first-run", "--user-data-dir=" + os.path.join(tmp, "profile"), "--use-angle=swiftshader", "--enable-unsafe-swiftshader",
                            "--ignore-gpu-blocklist", "--enable-logging=stderr", "--window-size=1280,720", f"--virtual-time-budget={ms}", "--screenshot=" + out_png, "file://" + f],
                           capture_output=True, text=True, timeout=180)
    problems = sorted(set(re.findall(r"PAGE PROBLEM: ([^\n\"]+)", r.stderr)))
    if not os.path.isfile(out_png): sys.exit("the page could not be opened:\n" + r.stderr[-800:])
    print("picture:", os.path.relpath(out_png, REPO), "(open it with the Read tool)")
    print("pressed:", ", ".join(press) if press else "nothing")
    print("problems on the page:" if problems else "no errors on the page."); [print("  -", x) for x in problems]
    print("Voices are not played and nothing is heard in this check.")


def cmd_voices(a):
    from . import tts
    d = story_dir(a.story); cfg = json.load(open(os.path.join(d, "story.json")))
    from . import music, timing
    os.makedirs(out(d, "audio"), exist_ok=True)
    m = tts.make_voices(cfg, out(d, "audio"), d) if cfg.get("lines") else []
    if not m: json.dump([], open(out(d, "audio", "manifest.json"), "w"))          # a silent film is still a film
    for l in m: print(f"  {l['id']:>6} {l['voice']:<10} {l['seconds']:5.1f}s  {l['text'][:60]}")
    T, D, END = timing.timeline(m, cfg)
    mix = {"music": music.make_music(cfg.get("music"), END, out(d, "audio"), d),
           "sfx": music.make_sfx(cfg.get("sfx"), out(d, "audio"), lambda e: timing.at(e, T, D, END), d)}
    json.dump(mix, open(out(d, "audio", "mix.json"), "w"), indent=1)
    open(out(d, name_of(d) + ".srt"), "w").write(timing.srt(m, T))
    print(f"{len(m)} voice lines ({sum(l['seconds'] for l in m):.1f}s), music: {'yes' if mix['music'] else 'no'}, "
          f"sound effects: {len(mix['sfx'])}, film length {END:.1f}s -> {out(d, 'audio')}")


def cmd_build(a):
    d = story_dir(a.story)
    if not os.path.exists(out(d, "audio", "manifest.json")): cmd_voices(a)
    run_blender(["--python", RUN, "--", "build", d], out(d, "build.log"))
    print("scene saved:", out(d, name_of(d) + ".blend"))


def cmd_stills(a):
    d = story_dir(a.story); blend = out(d, name_of(d) + ".blend")
    if not os.path.exists(blend): cmd_build(a)
    run_blender([blend, "--python", RUN, "--", "stills", d, a.frames] + ([a.shape] if a.shape else []), out(d, "stills.log"))


def cmd_export(a):
    """Render the film in a platform's shape and write the caption to post with it."""
    from . import share, timing
    d = story_dir(a.story); blend = out(d, name_of(d) + ".blend"); cfg = json.load(open(os.path.join(d, "story.json")))
    if a.platform not in share.PLATFORMS: sys.exit(f"unknown platform {a.platform!r}; choose from {', '.join(share.PLATFORMS)}")
    if not os.path.exists(blend): cmd_build(a)
    shape = share.PLATFORMS[a.platform]["shape"]; video = out(d, "export", f"{name_of(d)}_{shape}.mp4")
    if a.reuse and os.path.exists(video) and os.path.getmtime(video) > os.path.getmtime(blend):
        print("video already up to date:", video)
    else:
        run_blender([blend, "--python", RUN, "--", "export", d, shape] + (["25"] if a.draft else []), out(d, "export.log"))
    cap = share.caption(cfg, a.platform); txt = out(d, "export", f"{name_of(d)}_{a.platform}.txt")
    open(txt, "w").write((cap["title"] + "\n\n" if cap["title"] else "") + cap["text"] + "\n")
    m = json.load(open(out(d, "audio", "manifest.json"))) if os.path.exists(out(d, "audio", "manifest.json")) else []
    for w in share.warnings(a.platform, timing.timeline(m, cfg)[2]): print("note:", w)
    print(f"{share.PLATFORMS[a.platform]['label']}: {video}\ncaption: {txt}\nupload at: {share.PLATFORMS[a.platform]['upload']}")


def cmd_cast(a):
    d = story_dir(a.story)
    run_blender(["--python", RUN, "--", "cast", d], out(d, "cast.log"))
    print("character portraits:", out(d, "cast"))


def cmd_draft(a):
    d = story_dir(a.story); blend = out(d, name_of(d) + ".blend")
    if not os.path.exists(blend): cmd_build(a)
    video = out(d, name_of(d) + "_draft.mp4")
    if os.path.exists(video): os.remove(video)
    run_blender([blend, "--python", RUN, "--", "draft", d], out(d, "draft.log"))
    print(f"draft video: {video}")


def cmd_avatar(a):
    """Build a webcam-captured avatar in Blender (in the background) and render pictures of it."""
    d = os.path.join(REPO, "avatars", a.id)
    if not os.path.exists(os.path.join(d, "avatar.json")): sys.exit(f"No avatar called {a.id}. Build one under People in the studio first.")
    run_blender(["--python", RUN, "--", "avatar", a.id], os.path.join(d, "build.log"))
    print("avatar pictures:", d)


def cmd_character(a):
    """The character library (see charfiles.py): list, show, make, build pictures and a 3D model, use in a story, pull from the web."""
    from . import charfiles as cf
    need = lambda what: a.target or sys.exit(f"say {what}: see `storyforge --help`")
    try:
        if a.what == "list":
            for e in cf.everything():
                f = e["forms"]; has = ", ".join(x for x in (f["body"] and f"body ({f['body']})", f["mesh"] and "3D model", f["picture"] and "2D picture", e.get("voice") and "voice") if x)
                print(f"  {e['id']:<24} {e['name']:<24} {has or 'only a description so far'}")
            return
        if a.what == "show":
            e = cf.get(need("which character")); d = os.path.relpath(cf.folder(e["id"]), REPO)
            print(json.dumps({k: e[k] for k in (*cf.FIELDS, "forms") if k in e}, indent=2))
            print(f"record: library/characters/{e['id']}.json   portrait: library/characters/{e['id']}.png   folder: {d}/")
            if e["refs"]: print("reference pictures (open them with the Read tool): " + ", ".join(f"{d}/refs/{r}" for r in e["refs"]))
            return
        if a.what == "new":
            cid = cf.create(need("a name"), about=a.about or "")
            return print(f"created the character '{cid}': edit library/characters/{cid}.json, then run: storyforge character picture {cid}")
        if a.what == "delete":
            cf.delete(need("which character")); return print("deleted", a.target)
        if a.what == "web":
            if a.pull:
                r = cf.web_pull(need("the page title"), a.lang, cid=a.into); print(f"pulled '{r['source']['title']}' into the character '{r['id']}'. {r['note']}")
                return print(f"See it with: storyforge character show {r['id']}   (the words are CC BY-SA from Wikipedia; the picture is a reference, with its licence under \"source\")")
            for r in cf.web_search(need("who or what to look for"), a.lang): print(f"  {r['title']}" + (f" - {r['description']}" if r["description"] else "") + (" [has a picture]" if r["thumb"] else ""))
            return print('Pull one with: storyforge character web "<title>" --pull')
        if a.what == "pull":
            r = cf.pull_url(need("which character"), a.more or sys.exit("give the link too: character pull <id> <link>"))
            return print(f"kept as {r['file']} in library/characters/{a.target}/ ({'its 3D model' if r['what'] == 'model' else 'a reference picture'})")
        if a.what == "use":
            r = cf.use(need("which character"), story_dir(a.more or sys.exit("say which story too: character use <id> <story>")))
            return print(f"{r['name']} is in the story as \"{r['id']}\"" + (f" (files: {', '.join(r['files'])})" if r["files"] else "") + f".\n{r['say']}")
        if a.what == "picture":
            e = cf.get(need("which character"))
            if not e["forms"]["body"] and not os.path.isfile(cf.folder(e["id"], "model.glb")):
                return print(f"{e['name']} has no body or 3D model, so there is nothing to build" + ("; its picture is its 2D form." if e["forms"]["picture"] else ". Give it a \"kind\" first."))
            run_blender(["--python", RUN, "--", "character", e["id"]], cf.folder(e["id"], "build.log"))
            print(f"portrait: library/characters/{e['id']}.png (look at it with the Read tool)\ncut-out picture and 3D model: {os.path.relpath(cf.folder(e['id']), REPO)}/sprite.png and view.glb")
    except ValueError as e:
        sys.exit(f"not done: {e}")


def cmd_scene(a):
    """The scene library (see scenefiles.py): list, show, make, stand characters in one, build its picture and 3D model, use in a story."""
    from . import scenefiles as sf
    need = lambda what: a.target or sys.exit(f"say {what}: see `storyforge --help`")
    try:
        if a.what == "list":
            for e in sf.everything():
                s = sf.SETS[e["set"]]; who = ", ".join(c["name"] for c in e["characters"]) or "nobody yet"
                print(f"  {e['id']:<28} {e['name']:<28} {s['label'].lower()}{' (' + e['time'] + ')' if len(s['times']) > 1 else ''}: {who}")
            return
        if a.what == "sets":
            for k, s in sf.SETS.items(): print(f"  {k:<12} {s['label']:<16} acting area x {s['area'][0]}..{s['area'][1]}, y {s['area'][2]}..{s['area'][3]}; time: {', '.join(s['times'])}. {s['about']}")
            return
        if a.what == "show":
            e = sf.get(need("which scene")); s = sf.SETS[e["set"]]
            print(json.dumps({k: e[k] for k in sf.FIELDS if k in e}, indent=2))
            print(f"record: library/scenes/{e['id']}.json   picture: library/scenes/{e['id']}.png" + ("" if e["picture"] else " (not made yet)") + (" (older than the record: build it again)" if e["stale"] else ""))
            print(f"set '{e['set']}': acting area x {s['area'][0]}..{s['area'][1]}, y {s['area'][2]}..{s['area'][3]} (the camera side is -Y); time of day: {', '.join(s['times'])}")
            print("what stands there: " + (", ".join(f"{t['name']} at ({t['at'][0]}, {t['at'][1]}), {t['size'][0]} x {t['size'][1]} m" for t in s["things"]) or "nothing"))
            gone = [c["id"] for c in e["characters"] if c.get("missing")]
            if gone: print("no longer in the character library (left out when it is built): " + ", ".join(gone))
            return
        if a.what == "new":
            if a.set and a.set not in sf.SETS: sys.exit(f"unknown set {a.set!r}; choose from {', '.join(sf.SETS)}")
            if a.time and a.time not in sf.SETS[a.set or "stage"]["times"]: sys.exit(f"the {a.set or 'stage'} set has no time {a.time!r}; it has: {', '.join(sf.SETS[a.set or 'stage']['times'])}")
            sid = sf.create(need("a name"), about=a.about or "", set=a.set or "stage", time=a.time or "")
            return print(f"created the scene '{sid}': add characters with `storyforge scene add {sid} <character id>`, then run: storyforge scene picture {sid}")
        if a.what == "delete":
            sf.delete(need("which scene")); return print("deleted", a.target)
        if a.what == "add":
            at = None
            if a.at:
                try: at = [float(v) for v in a.at.split(",")]; assert len(at) == 2
                except (ValueError, AssertionError): sys.exit("give the place as x,y in metres, for example: --at -1.5,0.5")
            e = sf.add_character(need("which scene"), a.more or sys.exit("say which character too: scene add <id> <character id>"), at, a.facing)
            c = next(c for c in e["characters"] if c["id"] == a.more)
            return print(f"{c['name']} stands in '{e['id']}' at ({c['at'][0]}, {c['at'][1]}) facing {c['facing']:g}. See it with: storyforge scene picture {e['id']}")
        if a.what == "use":
            r = sf.use(need("which scene"), story_dir(a.more or sys.exit("say which story too: scene use <id> <story>")))
            return print(f"The scene '{r['name']}' is in the story as \"{r['id']}\"" + (f" (files: {', '.join(r['files'])})" if r["files"] else "")
                         + (f" (cast: {', '.join(r['cast'].values())})" if r["cast"] else "") + f".\n{r['say']}")
        if a.what == "picture":
            e = sf.get(need("which scene"))
            run_blender(["--python", RUN, "--", "scene", e["id"]], sf.folder(e["id"], "build.log"))
            print(f"picture: library/scenes/{e['id']}.png (look at it with the Read tool)\n3D model: {os.path.relpath(sf.folder(e['id']), REPO)}/view.glb")
    except ValueError as e:
        sys.exit(f"not done: {e}")


def cmd_previs(a):
    """Gray-box previs and a shot sheet: motion references to hand to an AI video model."""
    d = story_dir(a.story); blend = out(d, name_of(d) + ".blend")
    if not os.path.exists(blend): cmd_build(a)
    run_blender([blend, "--python", RUN, "--", "previs", d], out(d, "previs.log"))
    print("previs kit:", out(d, "previs"), "(film, one clip and start frame per shot, shots.json, prompts.md)")


def cmd_pack(a):
    """Bundle a story into one file you can send to someone else who has story-forge."""
    import zipfile
    from . import storyfiles
    d = story_dir(a.story); name = name_of(d); path = os.path.join(REPO, "stories", name + ".storyforge.zip")
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as z:
        for src, rel in storyfiles.pack_names(d):
            if storyfiles.pack_ok(rel): z.write(src, f"{name}/{rel}")
        video = out(d, name + ".mp4")
        if a.video and os.path.exists(video): z.write(video, f"{name}/{name}.mp4")
    print(f"packed: {path} ({os.path.getsize(path) / 1e6:.1f} MB)\nThe other person runs: storyforge unpack <that file>")


def cmd_unpack(a):
    """Add a story someone sent you. A story contains code (a scene script or a web page), so only unpack files from people you trust."""
    import zipfile
    from . import storyfiles
    with zipfile.ZipFile(a.file) as z:
        names = [n for n in z.namelist() if not n.endswith("/")]; roots = {n.split("/")[0] for n in names}
        if len(roots) != 1: sys.exit("This does not look like a story-forge pack.")
        name = roots.pop(); dest = os.path.join(REPO, "stories", name); rels = [n[len(name) + 1:] for n in names]
        if not re.fullmatch(r"[A-Za-z0-9_-]{1,64}", name) or "story.json" not in rels or not ("scene.py" in rels or "page/index.html" in rels or "cinematic/src/beats.json" in rels or "film/video.py" in rels) \
                or any(not (storyfiles.pack_ok(r) or r == name + ".mp4") for r in rels): sys.exit("This does not look like a story-forge pack.")
        if os.path.exists(dest): sys.exit(f"You already have a story called {name}. Rename or remove it first.")
        for n, r in zip(names, rels):
            target = os.path.join(dest, "build", r) if r == name + ".mp4" else os.path.join(dest, *r.split("/"))
            os.makedirs(os.path.dirname(target), exist_ok=True); open(target, "wb").write(z.read(n))
    print(f"added story '{name}'. It holds code (scene.py runs inside Blender; a story book's page runs in your browser); read it if you are not sure about the sender.")


def cmd_youtube_login(a):
    from . import youtube
    youtube.login()


def cmd_post(a):
    """Upload the film to YouTube (private unless --public). Needs the one-time setup described in storyforge/youtube.py."""
    from . import share, youtube
    if a.platform not in ("youtube", "shorts"): sys.exit("Only youtube and shorts can be posted directly. Instagram has to be uploaded by hand.")
    d = story_dir(a.story); cfg = json.load(open(os.path.join(d, "story.json"))); shape = share.PLATFORMS[a.platform]["shape"]
    video = out(d, "export", f"{name_of(d)}_{shape}.mp4")
    if not os.path.exists(video) and shape == "wide" and os.path.exists(out(d, name_of(d) + ".mp4")): video = out(d, name_of(d) + ".mp4")
    if not os.path.exists(video): sys.exit(f"No {shape} video yet. Run: storyforge export {name_of(d)} {a.platform}")
    cap = share.caption(cfg, a.platform); tags = (cfg.get("publish", {}).get("tags") or [])
    print("uploading", video, "as", "PUBLIC" if a.public else "private", "...")
    print("posted:", youtube.upload(video, cap["title"], cap["text"], tags, public=a.public, shorts=a.platform == "shorts"))


def app_port(name):
    """The port a story's own app is served on: fixed per story, so what its page saves in the browser (progress, settings) is found again."""
    import zlib
    return 8800 + zlib.crc32(name.encode()) % 190


def cmd_play(a):
    """Serve one story's page on this computer and open it in its own window, like an app. Listens on this computer only."""
    import functools, http.server, socket, threading, webbrowser
    d = story_dir(a.story); page = os.path.join(d, "page")
    if not os.path.isfile(os.path.join(page, "index.html")): sys.exit(f"{d} has no page to play (no page/index.html); a film is watched in the studio")
    port = a.port or app_port(os.path.basename(d)); url = f"http://127.0.0.1:{port}/"

    def show():
        chrome = next((shutil.which(x) for x in ("google-chrome", "google-chrome-stable", "chromium", "chromium-browser", "chrome") if shutil.which(x)), None)
        if a.no_window: return
        if chrome: subprocess.Popen([chrome, f"--app={url}"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        else: webbrowser.open(url)

    with socket.socket() as probe:
        probe.settimeout(0.4); busy = probe.connect_ex(("127.0.0.1", port)) == 0
    if busy:                                                                # already being served (the app is open): just show it again
        print("already running at", url); show(); return

    class Quiet(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *args): pass
        def end_headers(self): self.send_header("Cache-Control", "no-cache"); super().end_headers()
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", port), functools.partial(Quiet, directory=page))
    print(f"playing {os.path.basename(d)} at {url}  (this computer only; Ctrl+C stops it)"); threading.Timer(0.4, show).start()
    try: srv.serve_forever()
    except KeyboardInterrupt: pass


def cmd_app(a):
    """Put one story on the desktop's application menu as its own app (Linux): opening it plays the story's page in its own window."""
    d = story_dir(a.story); name = os.path.basename(d); page = os.path.join(d, "page")
    apps = os.path.expanduser("~/.local/share/applications"); path = os.path.join(apps, f"story-forge-{name}.desktop")
    if a.remove:
        if os.path.isfile(path): os.remove(path); print("removed", path)
        else: print("it was not on the application menu")
        return
    if not os.path.isfile(os.path.join(page, "index.html")): sys.exit(f"{d} has no page to play (no page/index.html)")
    try: title = json.load(open(os.path.join(d, "story.json"), encoding="utf-8")).get("title") or name
    except (OSError, ValueError): title = name
    title = " ".join(str(title).split()).replace("\\", ""); os.makedirs(apps, exist_ok=True)
    icon = next((os.path.join(page, f) for f in ("icon.png", "poster.png", "poster.jpg") if os.path.isfile(os.path.join(page, f))), "applications-games")
    runner = f"uv run --project {REPO} storyforge play {name}" if shutil.which("uv") else f"{sys.executable} -m storyforge play {name}"
    open(path, "w", encoding="utf-8").write(f"[Desktop Entry]\nType=Application\nName={title}\nComment=A story-forge story, played on this computer\n"
                          f"Exec=sh -c 'cd {REPO} && {runner}'\nPath={REPO}\nTerminal=false\nCategories=Education;Game;\nIcon={icon}\n")
    print(f"added to the application menu as \"{title}\": {path}\nOpening it plays the story in its own window at http://127.0.0.1:{app_port(name)}/ (this computer only)."
          f"\nTo remove it: python3 -m storyforge app {name} --remove")


def cmd_launcher(a):
    """Add story-forge to the desktop's application menu (Linux)."""
    apps = os.path.expanduser("~/.local/share/applications"); os.makedirs(apps, exist_ok=True)
    runner = f"uv run --project {REPO} storyforge studio" if shutil.which("uv") else f"{sys.executable} -m storyforge studio"
    path = os.path.join(apps, "story-forge.desktop")
    open(path, "w").write("[Desktop Entry]\nType=Application\nName=story-forge\nComment=Make narrated 3D animated stories by chatting\n"
                          f"Exec=sh -c 'cd {REPO} && {runner}'\nPath={REPO}\nTerminal=false\nCategories=AudioVideo;Graphics;\nIcon=applications-multimedia\n")
    print("added to the application menu:", path, "\nOpening it starts the studio and shows it in your browser. To remove it, delete that file.")


def cmd_render(a):
    d = story_dir(a.story); blend = out(d, name_of(d) + ".blend")
    if not os.path.exists(blend): cmd_build(a)
    video = out(d, name_of(d) + ".mp4")
    if os.path.exists(video): os.remove(video)
    run_blender([blend, "-S", name_of(d), "-a"], out(d, "render.log"))
    if not os.path.exists(video): sys.exit("render finished but no video was written - see build/render.log")
    print(f"video: {video} ({os.path.getsize(video) / 1e6:.1f} MB)")


def cmd_make(a):
    cmd_voices(a); cmd_build(a); cmd_render(a)


def cmd_studio(a):
    from . import studio
    if not a.no_browser:
        import threading, webbrowser
        threading.Timer(1.0, lambda: webbrowser.open(f"http://127.0.0.1:{a.port}")).start()
    studio.serve(a.port)


def main():
    ap = argparse.ArgumentParser(prog="storyforge", description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("doctor").set_defaults(fn=cmd_doctor)
    sub.add_parser("launcher").set_defaults(fn=cmd_launcher)
    p = sub.add_parser("play"); p.add_argument("story"); p.add_argument("--port", type=int); p.add_argument("--no-window", action="store_true"); p.set_defaults(fn=cmd_play)
    p = sub.add_parser("app"); p.add_argument("story"); p.add_argument("--remove", action="store_true"); p.set_defaults(fn=cmd_app)
    sub.add_parser("youtube-login").set_defaults(fn=cmd_youtube_login)
    p = sub.add_parser("avatar"); p.add_argument("id"); p.set_defaults(fn=cmd_avatar)
    p = sub.add_parser("character"); p.add_argument("what", choices=["list", "show", "new", "picture", "use", "web", "pull", "delete"]); p.add_argument("target", nargs="?"); p.add_argument("more", nargs="?")
    p.add_argument("--about", help="for new: who the character is"); p.add_argument("--pull", action="store_true", help="for web: make a character from the page with this title")
    p.add_argument("--into", help="for web --pull: add the page to this character instead of making a new one"); p.add_argument("--lang", default="en", help="for web: which Wikipedia"); p.set_defaults(fn=cmd_character)
    p = sub.add_parser("agent", help="the AI coding agents the studio's chat can use, and each one's model (agents.py)"); p.add_argument("what", choices=["list", "install", "remove", "enable", "disable", "model", "default", "use", "models"]); p.add_argument("target", nargs="?"); p.add_argument("model", nargs="?")
    p.set_defaults(fn=lambda a: __import__("storyforge.agents", fromlist=["main"]).main(a))
    p = sub.add_parser("voice", help="the voice library and the languages stories can be told in (voicefiles.py)"); p.add_argument("what", choices=["list", "languages", "show", "new", "set", "sample", "delete"]); p.add_argument("target", nargs="?")
    p.add_argument("--name"); p.add_argument("--engine", choices=["piper", "flite", "elevenlabs"]); p.add_argument("--voice"); p.add_argument("--stretch", type=float); p.add_argument("--pitch", type=float); p.add_argument("--language"); p.add_argument("--about")
    p.set_defaults(fn=lambda a: __import__("storyforge.voicefiles", fromlist=["main"]).main(a))
    p = sub.add_parser("scene"); p.add_argument("what", choices=["list", "sets", "show", "new", "add", "picture", "use", "delete"]); p.add_argument("target", nargs="?"); p.add_argument("more", nargs="?")
    p.add_argument("--set", help="for new: which set it is built on (see: scene sets)"); p.add_argument("--time", help="for new: day or evening, on the sets that have both")
    p.add_argument("--about", help="for new: what this place is"); p.add_argument("--at", help="for add: where they stand, as x,y in metres"); p.add_argument("--facing", type=float, help="for add: degrees; 0 looks at the camera")
    p.set_defaults(fn=cmd_scene)
    p = sub.add_parser("pack"); p.add_argument("story"); p.add_argument("--video", action="store_true", help="include the finished video"); p.set_defaults(fn=cmd_pack)
    p = sub.add_parser("unpack"); p.add_argument("file"); p.set_defaults(fn=cmd_unpack)
    p = sub.add_parser("post"); p.add_argument("story"); p.add_argument("platform"); p.add_argument("--public", action="store_true"); p.set_defaults(fn=cmd_post)
    p = sub.add_parser("setup"); p.add_argument("--check", action="store_true", help="only report, install nothing"); p.set_defaults(fn=cmd_setup)
    p = sub.add_parser("new"); p.add_argument("name"); p.add_argument("--book", action="store_true", help="a story book (an interactive page) instead of a film")
    p.add_argument("--cinematic", action="store_true", help="a cinematic story (hand-drawn 2D animation) instead of a film")
    p.add_argument("--clay", action="store_true", help="a Claymation film: a film in the stop-motion clay look")
    p.add_argument("--timeline", action="store_true", help="a Tech timeline: a 3D technology history explainer")
    p.add_argument("--kind", help="a kind of story that a skill adds: the skill's name (see: skill list)"); p.set_defaults(fn=cmd_new)
    p = sub.add_parser("skill"); p.add_argument("what", choices=["list", "add", "remove"]); p.add_argument("target", nargs="?"); p.add_argument("--makes", help="the kind of story this skill adds, e.g. \"Comic strip\"")
    p.add_argument("--name", help="save it under this name"); p.add_argument("--replace", action="store_true"); p.set_defaults(fn=cmd_skill)
    p = sub.add_parser("cine"); p.add_argument("story"); p.add_argument("what", choices=["build", "audio", "stills", "design", "render"])
    p.add_argument("times", nargs="?", help="for stills: comma-separated seconds"); p.add_argument("--draft", action="store_true", help="half size, faster")
    p.add_argument("--from", dest="start", type=float, default=0.0); p.add_argument("--to", type=float); p.set_defaults(fn=cmd_cine)
    p = sub.add_parser("pyfilm"); p.add_argument("story"); p.add_argument("what", choices=["voice", "cast", "stills", "render"]); p.add_argument("times", nargs="?", help="for stills: comma-separated seconds")
    p.add_argument("--from", dest="start", type=float, default=0.0); p.add_argument("--to", type=float); p.set_defaults(fn=cmd_pyfilm)
    p = sub.add_parser("deck"); p.add_argument("story"); p.add_argument("what", choices=["check", "pictures", "pdf", "pptx", "video", "single", "narrate", "music", "style", "brand", "upgrade", "add", "clip", "character", "scene", "template-save", "template-use"])
    p.add_argument("target", nargs="?", help="a style id, a music style, a file, another story, a library id or a template name")
    p.add_argument("--style", help="a style id, or all"); p.add_argument("--as", dest="name", help="for add and clip: the file name to give it"); p.add_argument("--pictures", action="store_true", help="for pptx: every slide as one exact picture")
    p.add_argument("--from", dest="start", type=float, help="for clip: where it starts, in seconds"); p.add_argument("--to", type=float, help="for clip: where it ends"); p.set_defaults(fn=cmd_deck)
    p = sub.add_parser("templates"); p.add_argument("what", nargs="?", default="list", choices=["list", "add", "delete", "pictures"]); p.add_argument("target", nargs="?"); p.add_argument("--as", dest="name"); p.add_argument("--all", action="store_true"); p.set_defaults(fn=cmd_templates)
    p = sub.add_parser("look"); p.add_argument("story"); p.add_argument("--press", help="CSS selectors to click in order, separated by commas"); p.add_argument("--wait", type=float, default=4.0, help="seconds to wait before the picture")
    p.add_argument("--out", help="picture file name inside build/ (default look.png)"); p.set_defaults(fn=cmd_look)
    for name, fn in (("voices", cmd_voices), ("cast", cmd_cast), ("build", cmd_build), ("previs", cmd_previs), ("draft", cmd_draft), ("render", cmd_render), ("make", cmd_make)):
        p = sub.add_parser(name); p.add_argument("story"); p.set_defaults(fn=fn)
    p = sub.add_parser("stills"); p.add_argument("story"); p.add_argument("frames", help="comma-separated frame numbers")
    p.add_argument("--shape", choices=["wide", "vertical", "square"]); p.set_defaults(fn=cmd_stills)
    p = sub.add_parser("export"); p.add_argument("story"); p.add_argument("platform", help="youtube, shorts, reel or instagram")
    p.add_argument("--draft", action="store_true", help="quick low-resolution version"); p.add_argument("--reuse", action="store_true")
    p.set_defaults(fn=cmd_export)
    p = sub.add_parser("studio"); p.add_argument("--port", type=int, default=8765)
    p.add_argument("--no-browser", action="store_true"); p.set_defaults(fn=cmd_studio)
    argv = sys.argv[1:]
    for i, v in enumerate(argv[:-1]):                    # "--at -1.5,0.5": a place that starts with a minus sign is still a value, not an option
        if v == "--at" and re.fullmatch(r"-[\d.]+,-?[\d.]+", argv[i + 1]): argv[i:i + 2] = ["--at=" + argv[i + 1]]; break
    a = ap.parse_args(argv); a.fn(a)


if __name__ == "__main__":
    main()
