"""The footage this trailer cuts from: name -> (source video, start second, length[, crop]). Run it once, and again after changing the table:

    uv run --no-project --with imageio-ffmpeg python stories/<name>/film/clips.py [a name to redo ...]

The starter uses no footage, so the table is empty. Add a line, run this, then draw it with cover(clip("robot", t)) in video.py."""
import os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
CLIPS = {
    # "robot": ("showcase/pip_and_the_cookie_shop.mp4", 24.5, 2.0),
    # "moon": ("stories/anansi_and_the_pot_of_wisdom/page/film.mp4", 66.5, 2.0, (.08, .03, .92, .87)),      # the crop cuts off its caption
}

if __name__ == "__main__":
    sys.path.insert(0, os.path.join(HERE, "..", "..", "..", ".claude", "skills", "trailer", "scripts"))
    from footage import extract
    extract(CLIPS, os.path.join(HERE, "..", "build", "clips"), only=sys.argv[1:])
