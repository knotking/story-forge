---
name: make-story
description: Create or change a narrated 3D animated story with the story-forge toolkit (script, voices, music, Blender scene, preview stills, final video).
---

Make or change a story in this repo. Follow `CLAUDE.md`.

1. If the story does not exist yet, pick a short folder name and run `python3 -m storyforge new <name>`.
2. Write the script in `stories/<name>/story.json`: 5 to 10 short lines with ids, voices, and music and sound
   effects that fit the mood. Keep narration lines under about 20 words.
3. Run `python3 -m storyforge voices <name>` and note each line's length.
4. Write `stories/<name>/scene.py`: choose a set, add characters, block the action line by line, and give
   every line at least one camera shot. Time everything from `story.T` and `story.D`.
5. Run `python3 -m storyforge stills <name> <one frame per shot>` and look at every still. Fix framing,
   characters facing the wrong way, objects intersecting, and over- or under-exposure. Repeat until right.
6. Tell the user what the story is and show the stills' paths. Render the full video
   (`python3 -m storyforge render <name>`, in the background) when they ask for it or approve the preview.
