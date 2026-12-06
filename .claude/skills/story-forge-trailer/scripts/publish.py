"""Put the rendered story-forge trailer where the README shows it. Run from anywhere, after `pyfilm story_forge_trailer render`:

    uv run --no-project --with imageio-ffmpeg python .claude/skills/story-forge-trailer/scripts/publish.py

It copies page/film.mp4 and page/poster.jpg to showcase/story_forge_trailer.mp4 and .jpg, makes the silent animation the README plays
(docs/img/trailer.webp: 12 pictures a second, 720 wide) and rewrites the trailer's length in README.md. It commits and pushes nothing."""
import json, os, re, shutil, subprocess, sys

REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", ".."))
STORY = os.path.join(REPO, "stories", "story_forge_trailer")
FILM = os.path.join(STORY, "page", "film.mp4"); POSTER = os.path.join(STORY, "page", "poster.jpg"); TIMING = os.path.join(STORY, "build", "film", "timing.json")
WEBP = os.path.join(REPO, "docs", "img", "trailer.webp"); README = os.path.join(REPO, "README.md")

if __name__ == "__main__":
    for f in (FILM, POSTER, TIMING):
        if not os.path.isfile(f): sys.exit(f"missing {os.path.relpath(f, REPO)}: run `python3 -m storyforge pyfilm story_forge_trailer voice` and `render` first")
    if os.path.getmtime(FILM) < os.path.getmtime(TIMING): sys.exit("the film is older than the voice: run `python3 -m storyforge pyfilm story_forge_trailer render` first")
    import imageio_ffmpeg
    shutil.copyfile(FILM, os.path.join(REPO, "showcase", "story_forge_trailer.mp4")); shutil.copyfile(POSTER, os.path.join(REPO, "showcase", "story_forge_trailer.jpg"))
    subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(), "-y", "-v", "error", "-i", FILM, "-an", "-vf", "fps=12,scale=720:406", "-c:v", "libwebp", "-loop", "0",
                    "-q:v", "45", "-compression_level", "4", WEBP], check=True)
    secs = round(json.load(open(TIMING))["duration"]); text = open(README, encoding="utf-8").read()
    new, n = re.subn(r"(story_forge_trailer\.mp4\)? [^\n]*?\()\d+ s", lambda m: f"{m.group(1)}{secs} s", text)
    if new != text: open(README, "w", encoding="utf-8").write(new)
    print(f"showcase/story_forge_trailer.mp4 and .jpg copied; docs/img/trailer.webp {os.path.getsize(WEBP) / 1e6:.1f} MB; README says {secs} s in {n} places")
    print("Nobody has heard the sound or watched the animation play: say so. Nothing was committed.")
