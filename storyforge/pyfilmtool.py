"""The part of a story drawn in Python that needs more than the standard library. Run through `storyforge.pyfilm.tool()` (uv supplies
Pillow, numpy and an ffmpeg binary), never imported.

    python pyfilmtool.py <story folder> <skill scripts folder or -> <pykit folder> cast | stills 4,12 | render [--from a --to b]
"""
import json, os, runpy, subprocess, sys

D = os.path.abspath(sys.argv[1]); SKILL = sys.argv[2]; KIT = sys.argv[3]; ARGS = sys.argv[4:] or ["render"]
NAME = os.path.basename(D.rstrip("/")); FILM = os.path.join(D, "film"); BUILD = os.path.join(D, "build", "film"); PAGE = os.path.join(D, "page")
PLAYER = """<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>%(title)s</title>
<style>html,body{margin:0;height:100%%;background:#07060a;color:#ddd;font:14px/1.4 system-ui,sans-serif;overflow:hidden}
video{display:block;width:100vw;height:100vh;object-fit:contain;background:#000%(pixel)s}
#bar{position:fixed;right:12px;top:10px;opacity:.0;transition:opacity .3s}body:hover #bar{opacity:.9}
#bar a{color:#fff;background:#000a;border:1px solid #fff5;border-radius:8px;padding:5px 11px;text-decoration:none}</style></head>
<body><video id="v" src="film.mp4?v=%(stamp)s" poster="poster.jpg?v=%(stamp)s" controls playsinline preload="metadata"></video>
<div id="bar"><a href="film.mp4" download="%(file)s.mp4">⬇ Download video</a></div>
<script>const v=document.getElementById('v');v.addEventListener('click',e=>{if(e.offsetY<v.clientHeight-60){e.preventDefault();v.paused?v.play():v.pause();}});
addEventListener('keydown',e=>{if(e.key===' '){e.preventDefault();v.paused?v.play():v.pause();}});</script></body></html>
"""


def ffmpeg(*args):
    import imageio_ffmpeg
    r = subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(), "-y", "-loglevel", "error", *args], capture_output=True, text=True)
    if r.returncode: sys.exit("ffmpeg could not finish:\n" + r.stderr[-1500:])


def script(path, *argv):
    """Run one of the story's own scripts as a program, inside the build folder."""
    old = sys.argv; sys.argv = [path, *argv]
    try: runpy.run_path(path, run_name="__main__")
    finally: sys.argv = old


def main():
    os.makedirs(BUILD, exist_ok=True); os.chdir(BUILD); os.environ["SF_STORY"] = D; os.environ["SF_BUILD"] = BUILD
    sys.path[:0] = [FILM] + ([SKILL] if SKILL != "-" else []) + [KIT]
    if not os.path.isfile("timing.json"): print("note: no narration timing yet (run `pyfilm <story> voice` first); the film is drawn ten seconds long")
    script(os.path.join(FILM, "video.py"), *ARGS)
    if ARGS[0] != "render": return
    info = json.load(open("frames.json")); fps = info["fps"]; w, h = info["size"]
    ffmpeg("-framerate", str(fps), "-start_number", str(info["first"]), "-i", "frames/%06d.png", "-frames:v", str(info["frames"]),
           "-c:v", "libx264", "-preset", "medium", "-crf", "20" if info["pixel"] else "21", "-pix_fmt", "yuv420p", "-movflags", "+faststart", "video.mp4")
    if not info["whole"]:
        print(f"a part only: {os.path.join(BUILD, 'video.mp4')} (silent). The page was left as it was."); return
    if os.path.isfile(os.path.join(FILM, "music.py")):
        if os.path.isfile("music.wav"): os.remove("music.wav")
        script(os.path.join(FILM, "music.py"))
    vo = os.path.isfile("vo.wav"); music = os.path.isfile("music.wav"); os.makedirs(PAGE, exist_ok=True); out = os.path.join(PAGE, "film.mp4")
    ins = ["-i", "video.mp4"] + (["-i", "vo.wav"] if vo else []) + (["-i", "music.wav"] if music else [])
    if vo and music: mix = ["-filter_complex", "[1:a]volume=1.5[v];[2:a]volume=0.5[m];[v][m]amix=inputs=2:duration=longest:normalize=0,loudnorm=I=-15:TP=-1.5[a]", "-map", "0:v", "-map", "[a]"]
    elif vo or music: mix = ["-filter_complex", "[1:a]loudnorm=I=-15:TP=-1.5[a]", "-map", "0:v", "-map", "[a]"]
    else: mix = ["-map", "0:v"]
    ffmpeg(*ins, *mix, "-c:v", "copy", *(["-c:a", "aac", "-b:a", "160k", "-ar", "48000"] if vo or music else []), "-t", f"{info['frames'] / fps:.3f}", "-movflags", "+faststart", out)
    from PIL import Image
    try: poster = json.load(open(os.path.join(FILM, "script.json"), encoding="utf-8")).get("poster")
    except (OSError, ValueError): poster = None
    n = info["first"] + min(info["frames"] - 1, int((poster if isinstance(poster, (int, float)) else info["frames"] / fps * 0.3) * fps))
    Image.open(f"frames/{n:06d}.png").convert("RGB").resize((960, round(960 * h / w))).save(os.path.join(PAGE, "poster.jpg"), quality=88)
    try: title = json.load(open(os.path.join(D, "story.json"))).get("title") or NAME
    except (OSError, ValueError): title = NAME
    esc = lambda s: str(s).replace("&", "&amp;").replace("<", "&lt;").replace('"', "&quot;")
    open(os.path.join(PAGE, "index.html"), "w", encoding="utf-8").write(PLAYER % {"title": esc(title), "file": NAME, "stamp": int(os.path.getmtime(out)),
                                                                                "pixel": ";image-rendering:pixelated" if info["pixel"] else ""})
    import shutil; shutil.rmtree("frames", ignore_errors=True)
    print(f"film: stories/{NAME}/page/film.mp4  {os.path.getsize(out) / 1e6:.1f} MB, {info['frames'] / fps:.1f} s" + ("" if vo else "  (no narration: run `pyfilm <story> voice`)") + ("" if music else "  (no music: film/music.py writes music.wav)"))
    print("The studio now plays it. Nobody can hear the sound from the command line.")


main()
