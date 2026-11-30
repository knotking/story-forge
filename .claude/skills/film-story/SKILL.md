---
name: film-story
description: Template for a film story, a narrated 3D animated film made with Blender (script, voices, music, scene, preview stills, video). Use when the person asks for a film, a video or an animated story, or changes one.
---

A **film story** is watched, not played. It lives in `stories/<name>/` as two files: `story.json` (the words,
cast, voices, music, sound effects) and `scene.py` (the pictures). Follow `CLAUDE.md`. Use
`stories/luna_and_the_lost_kitten` as the model.

1. If the story does not exist yet, pick a short folder name and run `python3 -m storyforge new <name>`.
2. Write the script in `stories/<name>/story.json`: a title, a cast using the character kinds in
   `storyforge/castinfo.py`, 5 to 10 short lines with ids and voices, and music and sound effects that fit the
   mood. Keep narration lines under about 20 words.
3. Run `python3 -m storyforge voices <name>` and note each line's length.
4. Write `stories/<name>/scene.py`: choose a set from `storyforge/bl/sets`, add characters, block the action
   line by line, and give every line at least one camera shot that shows faces. Time everything from
   `story.T` and `story.D`.
5. Run `python3 -m storyforge stills <name> <one frame per shot>` and look at every still. Fix framing,
   characters facing the wrong way, objects intersecting, and over- or under-exposure. Repeat until right.
6. Say what the story is and anything that did not work. The studio rebuilds the preview itself; render the
   full video (`python3 -m storyforge render <name>`, in the background) only when asked.

What a film cannot do: the viewer cannot steer, tap or answer questions. If they ask for that, it is a story
book: use the `story-book` skill instead.
