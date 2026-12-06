"""The footage this trailer cuts from: name -> (source video, start second, length[, crop]). Run it once, and again after changing the table:

    uv run --no-project --with imageio-ffmpeg python stories/story_forge_trailer/film/clips.py [a name to redo ...]

Every source is a finished story in this repository. Starts sit inside one shot of the source (never across one of its cuts), and the
crops cut away the sources' own burned-in captions and corner labels. The frames go to build/clips/, which is never committed.

The one finished life story here is about a real company, which a trailer should not show, so the two life-story clips are that skill's own starter film, drawn here by its real
engine into build/life_starter/ (about 20 seconds, once)."""
import json, os, shutil, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__)); STORY = os.path.dirname(HERE); REPO = os.path.dirname(os.path.dirname(STORY))
PIP = "showcase/pip_and_the_cookie_shop.mp4"; BISCUIT = "showcase/the_last_biscuit.mp4"
CHESS = "stories/chess_board_characters_come/build/chess_board_characters_come.mp4"
HORSE = "stories/the_wooden_horse/page/film.mp4"; TWO = "stories/the_two_minute_rule/page/film.mp4"
ANANSI = "stories/anansi_and_the_pot_of_wisdom/page/film.mp4"; ROBOT = "stories/how_a_robot_learns_to_walk/page/film.mp4"
FLIGHT = "stories/story_of_flight/build/story_of_flight.mp4"
TON = "stories/from_a_ton_to_a_fingernail/build/from_a_ton_to_a_fingernail.mp4"; KINGDOM = "stories/the_kingdom_in_the_sky/page/film.mp4"
RAMAYANA = "stories/ramayana/build/ramayana.mp4"
LIFE = os.path.join(STORY, "build", "life_starter", "build", "film", "video.mp4"); LIFE_FROM = 8.0       # the part of the starter that is drawn

NO_CAPTION = (.08, .03, .92, .87)            # the shadow play's captions sit in the bottom eighth
CLIPS = {
    # 3D film
    "pip_roll":     (PIP, 9.3, 2.4),                                   # the robot rolls up to the shop
    "pip_meet":     (PIP, 24.4, 2.4),                                  # the robot and the baker
    "pip_face":     (PIP, 29.3, 2.2),                                  # close on the robot, hearts
    "pip_shop":     (PIP, 33.0, 3.4),                                  # the shop at dusk, wide
    "chess":        (CHESS, 42.0, 2.3, (.08, 0, .92, .84)),            # the dance-off on the chess board
    # Claymation
    "clay_duo":     (BISCUIT, 27.85, 1.7),                             # the dog and the robot, close
    "clay_trio":    (BISCUIT, 35.0, 2.4),                              # all three in the kitchen
    # Tech timeline (one continuous camera, so any stretch is inside one shot)
    "tl_drive":     (TON, 38.6, 2.4),                                  # the 1956 disk drive with its labels
    "tl_stack":     (TON, 97.0, 2.4),                                  # the memory card pulled apart
    # Map story (a vertical film: these are 16:9 bands of it, above its captions)
    "map_fly":      (KINGDOM, 9.0, 2.4, (0, .30, 1, .616)),            # South Africa lights up, Lesotho inside it
    "map_number":   (KINGDOM, 25.9, 2.0, (0, .17, 1, .486)),           # the area pops in over the map
    # A story in another language (Hindi)
    "hindi_court":  (RAMAYANA, 33.6, 2.6, (.10, 0, .98, .88)),         # the royal family of Ayodhya under its Hindi title
    # Pixel story
    "pix_horse":    (HORSE, 28.4, 2.3, (.07, 0, .93, .86)),            # building the horse
    "pix_monster":  (TWO, 22.3, 2.3, (.14, 0, 1, .86)),                # the mountain is a monster
    # Shadow puppet
    "shadow_moon":  (ANANSI, 66.6, 2.3, NO_CAPTION),                   # the spider on the branch, against the moon
    "shadow_throw": (ANANSI, 74.5, 2.3, NO_CAPTION),                   # he hurls the pot
    # Whiteboard
    "wb_graph":     (ROBOT, 70.8, 2.4),                                # the learning curve draws itself
    "wb_walk":      (ROBOT, 92.3, 2.4),                                # the robot walks
    # Cinematic
    "cine_balloon": (FLIGHT, 27.5, 2.4, (.22, .10, .92, .80)),         # the balloon over the crowd
    "cine_sky":     (FLIGHT, 144.6, 2.4, (.06, 0, .94, .88)),          # every flying machine at dusk
    # Life story (the skill's starter: see life_starter below)
    "life_room":    (LIFE, 8.8 - LIFE_FROM, 2.3),                      # a small warm room
    "life_city":    (LIFE, 16.6 - LIFE_FROM, 2.3),                     # the city in the rain, years later
}


def life_starter():
    """Draw the life-story skill's starter film (seconds 8 to 20 of it) with that skill's own engine, if it has not been drawn yet."""
    if os.path.isfile(LIFE): return
    d = os.path.join(STORY, "build", "life_starter"); shutil.rmtree(d, ignore_errors=True); os.makedirs(d)
    shutil.copytree(os.path.join(REPO, ".claude", "skills", "detailed-animation2", "starter"), os.path.join(d, "film"), ignore=shutil.ignore_patterns("__pycache__"))
    json.dump({"title": "Life story starter", "kind": "detailed-animation2"}, open(os.path.join(d, "story.json"), "w"))
    print("drawing the life-story starter (once) ...")
    code = f"from storyforge import pyfilm; d = {d!r}; pyfilm.voice(d); pyfilm.tool(d, 'render', '--from', '{LIFE_FROM}', '--to', '20')"
    r = subprocess.run(["python3", "-c", code], cwd=REPO, capture_output=True, text=True)
    if r.returncode or not os.path.isfile(LIFE): sys.exit("the life-story starter could not be drawn:\n" + (r.stderr or r.stdout)[-1500:])
    shutil.rmtree(os.path.join(os.path.dirname(LIFE), "frames"), ignore_errors=True)                      # the loose frames are no longer needed


if __name__ == "__main__":
    sys.path.insert(0, os.path.join(REPO, ".claude", "skills", "trailer", "scripts"))
    from footage import extract
    only = sys.argv[1:]
    if not only or any(n.startswith("life") for n in only): life_starter()
    extract(CLIPS, os.path.join(STORY, "build", "clips"), only=only)
