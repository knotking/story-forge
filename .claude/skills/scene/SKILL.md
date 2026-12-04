---
name: scene
description: How to build a scene for the shared scene library (a place with library characters standing in it) and how to bring a library scene into a story of any kind. Use when the person makes, changes or talks through a scene on the Scenes page, or asks for a scene or a place "from the library" inside a story.
---

A library scene is a place with characters already standing in it. It is built once and reused in films, story books,
cinematic stories and any kind a skill adds. `storyforge/scenefiles.py` is the source of truth; read its docstring first.

## What a scene is

`library/scenes/<id>.json`, with these fields:

- `name`: what it is called.
- `about`: two or three sentences on what this place is and what is going on in it. Story chats start from this.
- `set`: the set it is built on, one of the eight below.
- `time`: the time of day. `park`, `street` and `forest` take `"day"` or `"evening"`; every other set has one time.
- `characters`: who stands in it, each `{"id": "<character id>", "at": [x, y], "facing": degrees}`. The id is a character in
  the character library (`python3 -m storyforge character list`). A character is in a scene once; twelve at most.
- `source`: where it came from, if anywhere. Never remove it.

Its folder `library/scenes/<id>/` holds what Blender builds (`view.glb`, the whole place as a 3D model) and the scene's chat.
Never write `view.glb` or `library/scenes/<id>.png` by hand.

A scene keeps only the ids of its characters. To change how somebody looks or sounds, change the character (the `character`
skill), then build the scene's picture again.

## The sets and where people can stand

Metres; Z is up; the camera side is -Y, so a smaller `y` is nearer the camera. `at` must be inside the acting area (it is
moved inside if it is not). `python3 -m storyforge scene sets` prints this table, and `scene show <id>` prints the acting
area of that scene's set and what stands in it.

| Set | Acting area | What stands there (keep people off these) |
|---|---|---|
| `park` | x -4..4, y -3..1 | A path winds across at about y -1.6. Bench at (2.6, 1.6), lamp at (-3.2, 1.9), pond far left behind. |
| `street` | x -9..9, y -1.6..0.4 | The pavement. Shops along the back, bench at (2.9, 0.56), lamps at x -8, 0 and 8 and trees at x -4 and 4, all on the kerb at y -1.8: a group right behind one is hidden by it. |
| `forest` | x -3.5..3.5, y -2.5..1.5 | A fallen log (a seat, 0.4 m) at (2.2, 0.6). |
| `cookie_shop` | x -5..5, y -5.5..-0.9 | The plaza in front of the shop. Door at x 1.2..2.3, window at x -2.6..0.6, café tables at (-2.6, -3.1) and (2.3, -3.5). |
| `kitchen` | x -2.5..3, y -1.5..1.6 | Table at (1.2, 0.2), 1.8 by 1.1 m, with a chair on each side. |
| `bedroom` | x -1..3, y -0.5..2.2 | Bed on the left, a round rug at (1.3, 0.6), toy box back right. Always night. |
| `space` | x -4..3, y -3..1 | A moon. Rocket at (4.6, 2.2), flag at (-2.3, 2.0). |
| `stage` | x -5..5, y -3..2 | Nothing: a plain floor for any group. |

Each set's own docstring in `storyforge/bl/sets/` says more.

## Building one

1. `python3 -m storyforge scene show <id>` prints the record and the set's acting area. `character list` shows who there is.
   If the person names somebody who is not in the library, say so; do not invent an id.
2. Choose the set and time that fit what the person said.
3. Stand the characters: edit `characters` in the record, or run
   `python3 -m storyforge scene add <id> <character id> --at x,y --facing degrees` (the same command moves somebody who is
   already there; without `--at` they get a free spot).
   - Facing: 0 looks at the camera, 90 looks right (+X), 180 looks away, -90 looks left.
   - People talking stand 1.2 to 1.8 m apart, turned towards each other and a little towards the camera (for example 50
     and -50), so both faces show.
   - Keep a group within about 6 m; the picture frames the people, so a spread-out group comes out small.
   - Put small characters (a child, a dog, a robot) in front and tall ones behind. Keep everyone off furniture.
4. Write `about` in your own words: the place, the moment, who is doing what.
5. Run `python3 -m storyforge scene picture <id>` and look at `library/scenes/<id>.png` with the Read tool. Check that every
   face shows, nobody stands inside a table, a tree or each other, and nothing in front hides them. Fix and run it again.
   Say which picture you looked at.

A scene has no props of its own yet: what stands in a place is what its set has. If the person asks for an object, say that
a story's `scene.py` can add it once the scene is in a film.

If the person only wants to talk the scene through, talk. Ask one question at a time, and write down what was decided in `about`.

## Into a story

`python3 -m storyforge scene use <id> <story>` does it for any kind of story and prints what to do next:

- **Film**: adds the scene's characters to `"cast"` with their voices (the way `character use` does; someone already in the
  cast is not added twice) and lists the scene under `"scenes"` in `story.json`. In `scene.py`, start from it:

  ```python
  place = story.library_scene("<id>")          # builds the set with its time of day and stands everyone at their spot
  mira = place.actors["mira_the_inventor"]     # an Actor, by cast id, already placed at second 0
  bench = place.handles["bench"]               # what the set's own build() returns
  ```

  Do not build that set or call `story.cast()` for those characters a second time. Then direct the actors and add cameras.
- **Story book or a skill's page**: copies `scene_<id>.png` (the picture) and `scene_<id>.glb` (the whole place as a model,
  characters included; one unit is a metre, Y is up, the camera side is +Z) into the page folder and lists the scene under
  `"scenes"` in `story.json`. Load the model with the page's 3D library, or show the picture. The model can be 2 to 15 MB.
- **Cinematic, or a story drawn in Python**: lists the scene under `"scenes"` with its description, its characters and what
  they look like, and the picture to look at. Draw the place and the people in the story's own style; do not paste the
  picture in.

The scene is copied in: changing it later in the library does not change stories that already use it.
