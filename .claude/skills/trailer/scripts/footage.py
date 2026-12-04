"""Pull short pieces of finished videos into frame folders a trailer can cut from. Needs the ffmpeg that imageio-ffmpeg brings.

A story's film/clips.py holds the table and runs this (see the trailer skill's SKILL.md):

    CLIPS = {"robot": ("showcase/pip_and_the_cookie_shop.mp4", 24.5, 2.0),                 # name: (source video, start second, length)
             "moon":  ("stories/anansi_and_the_pot_of_wisdom/page/film.mp4", 66.5, 2.0, (.08, .03, .92, .87))}   # ... and a crop
    if __name__ == "__main__": extract(CLIPS, os.path.join(story, "build", "clips"))

    uv run --no-project --with imageio-ffmpeg python stories/<name>/film/clips.py

A source is a path from the repository's top folder (or absolute). The crop is (x0, y0, x1, y1) as fractions of the picture: use it to cut
away burned-in captions and corner labels; keep it 16:9 (equal width and height fractions) so nothing is squeezed. Frames are written at
30 a second as build/clips/<name>/0001.jpg ..., 1920 wide. build/ is never committed, so the table is what lets the trailer be rebuilt.
"""
import os, shutil, subprocess, sys

REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", ".."))


def ffmpeg_exe():
    try:
        import imageio_ffmpeg
        return imageio_ffmpeg.get_ffmpeg_exe()
    except ImportError:
        exe = shutil.which("ffmpeg")
        if exe: return exe
        sys.exit("ffmpeg is needed to pull clips: run this through uv, e.g.  uv run --no-project --with imageio-ffmpeg python <this file>")


def extract(clips, dest, only=None, fps=30, width=1920):
    """Write every clip in the table as a folder of frames under dest. `only`: a list of names to redo. Returns the names written."""
    exe = ffmpeg_exe(); done = []; missing = []
    for name, spec in clips.items():
        if only and name not in only: continue
        src, start, length = spec[:3]; crop = spec[3] if len(spec) > 3 else None
        path = src if os.path.isabs(src) else os.path.join(REPO, src)
        if not os.path.isfile(path): missing.append((name, src)); continue
        out = os.path.join(dest, name); shutil.rmtree(out, ignore_errors=True); os.makedirs(out)
        vf = []
        if crop: x0, y0, x1, y1 = crop; vf.append(f"crop=iw*{x1 - x0:.4f}:ih*{y1 - y0:.4f}:iw*{x0:.4f}:ih*{y0:.4f}")
        vf += [f"fps={fps}", f"scale={width}:-2:flags=lanczos"]
        r = subprocess.run([exe, "-y", "-loglevel", "error", "-ss", f"{start:.3f}", "-i", path, "-t", f"{length:.3f}", "-vf", ",".join(vf),
                            "-q:v", "2", os.path.join(out, "%04d.jpg")], capture_output=True, text=True)
        n = len(os.listdir(out))
        if r.returncode or not n: sys.exit(f"could not pull {name!r} from {src}:\n{r.stderr[-800:]}")
        print(f"  {name:<14} {n:>3} frames  {src}  {start:g} s + {length:g} s"); done.append(name)
    if missing:
        sys.exit("these sources are not on this computer, so their clips were not pulled:\n" + "\n".join(f"  {n}: {s}" for n, s in missing) +
                 "\nBuild or render those stories first (a film: `storyforge render`, a cinematic story: `storyforge cine <name> render`), or point the clip at another video.")
    print(f"{len(done)} clips -> {os.path.relpath(dest, REPO)}")
    return done
