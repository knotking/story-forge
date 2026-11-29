"""story-forge command line.

    python3 -m storyforge setup                  check a new machine and install voices (add --check to only report)
    python3 -m storyforge doctor                 check Blender and voice engines
    python3 -m storyforge new <name>             scaffold stories/<name>/
    python3 -m storyforge voices <story>         synthesize voices, music and sound effects
    python3 -m storyforge cast <story>           render portraits of the story's characters
    python3 -m storyforge build <story>          build the Blender scene (saved as a .blend)
    python3 -m storyforge stills <story> 1,240   render preview frames as PNGs
    python3 -m storyforge draft <story>          quick low-resolution video with sound, to check motion
    python3 -m storyforge render <story>         render the final MP4 with sound
    python3 -m storyforge make <story>           voices + build + render
    python3 -m storyforge export <story> reel    the film shaped for a platform (youtube, shorts, reel, instagram) + caption
    python3 -m storyforge model <story>          export the set as a 3D file for the studio's 3D view
    python3 -m storyforge launcher               add story-forge to the desktop's application menu
    python3 -m storyforge studio                 open the browser studio (script, timeline, previews)

<story> is a folder name under stories/ or a path to a story folder.
"""
import argparse, json, os, shutil, subprocess, sys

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
    found = [x for x in agents.AGENTS.values() if x.available()]
    print(f"[{'ok' if found else 'missing'}] AI agents for the studio chat: " + (", ".join(x.label for x in found) or
          "none. Install Claude Code (https://claude.com/claude-code), Codex CLI or Gemini CLI and sign in."))
    print("\nReady. Start the studio with:  uv run storyforge studio" if ok and found else "\nSome parts are missing; see above.")


def cmd_new(a):
    d = os.path.join(REPO, "stories", a.name)
    if os.path.exists(d): sys.exit(f"{d} already exists")
    shutil.copytree(os.path.join(REPO, "storyforge", "template"), d)
    print("created", d, "- edit story.json (the words) and scene.py (the pictures)")


def cmd_voices(a):
    from . import tts
    d = story_dir(a.story); cfg = json.load(open(os.path.join(d, "story.json")))
    from . import music, timing
    m = tts.make_voices(cfg, out(d, "audio")) if cfg.get("lines") else []
    for l in m: print(f"  {l['id']:>6} {l['voice']:<10} {l['seconds']:5.1f}s  {l['text'][:60]}")
    T, D, END = timing.timeline(m, cfg)
    mix = {"music": music.make_music(cfg.get("music"), END, out(d, "audio")),
           "sfx": music.make_sfx(cfg.get("sfx"), out(d, "audio"), lambda e: timing.at(e, T, D, END))}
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


def cmd_model(a):
    d = story_dir(a.story); blend = out(d, name_of(d) + ".blend")
    if not os.path.exists(blend): cmd_build(a)
    run_blender([blend, "--python", RUN, "--", "model", d], out(d, "model.log"))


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
    p = sub.add_parser("setup"); p.add_argument("--check", action="store_true", help="only report, install nothing"); p.set_defaults(fn=cmd_setup)
    p = sub.add_parser("new"); p.add_argument("name"); p.set_defaults(fn=cmd_new)
    for name, fn in (("voices", cmd_voices), ("cast", cmd_cast), ("build", cmd_build), ("model", cmd_model), ("draft", cmd_draft), ("render", cmd_render), ("make", cmd_make)):
        p = sub.add_parser(name); p.add_argument("story"); p.set_defaults(fn=fn)
    p = sub.add_parser("stills"); p.add_argument("story"); p.add_argument("frames", help="comma-separated frame numbers")
    p.add_argument("--shape", choices=["wide", "vertical", "square"]); p.set_defaults(fn=cmd_stills)
    p = sub.add_parser("export"); p.add_argument("story"); p.add_argument("platform", help="youtube, shorts, reel or instagram")
    p.add_argument("--draft", action="store_true", help="quick low-resolution version"); p.add_argument("--reuse", action="store_true")
    p.set_defaults(fn=cmd_export)
    p = sub.add_parser("studio"); p.add_argument("--port", type=int, default=8765)
    p.add_argument("--no-browser", action="store_true"); p.set_defaults(fn=cmd_studio)
    a = ap.parse_args(); a.fn(a)


if __name__ == "__main__":
    main()
