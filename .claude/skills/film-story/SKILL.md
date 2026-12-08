---
name: film-story
description: Template for a film story, a narrated 3D animated film made with Blender (script, voices, music, scene, preview stills, video). Use when the person asks for a film, a video or an animated story, or changes one.
---

A **film story** is watched, not played. It lives in `stories/<name>/` as two files: `story.json` (the words,
cast, voices, music, sound effects) and `scene.py` (the pictures). Follow `CLAUDE.md`. Use
`stories/chess_board_characters_come` as the model.

1. If the story does not exist yet, pick a short folder name and run `python3 -m storyforge new <name>`.
2. Write the script in `stories/<name>/story.json`: a catchy title (a short name with a hook, never just the subject), a cast using the character kinds in
   `storyforge/castinfo.py`, 5 to 10 short lines with ids and voices, and music and sound effects that fit the
   mood. Keep narration lines under about 20 words. `python3 -m storyforge doctor` lists the voices on this
   computer: prefer the natural Piper voices when it lists them.
3. Run `python3 -m storyforge voices <name>` and note each line's length.
4. Write `stories/<name>/scene.py`: choose a set from `storyforge/bl/sets`, add characters, block the action
   line by line, and give every line at least one camera shot that shows faces. Time everything from
   `story.T` and `story.D`.
5. Run `python3 -m storyforge stills <name> <one frame per shot>` and look at every still. Fix framing,
   characters facing the wrong way, objects intersecting, and over- or under-exposure. Repeat until right.
6. Say what the story is and anything that did not work. The studio rebuilds the preview itself; render the
   full video (`python3 -m storyforge render <name>`, in the background) only when asked.

The shared library: `library/characters/<id>.json` (name, kind, look, voice) and `library/music/<id>.json` are
the person's own, shared by every story. When they ask for a character "from the library", run
`python3 -m storyforge character use <id> <story>` (`character list` shows what there is): it adds the character
to `"cast"` and its voice to `"voices"` and says what to do next. For music, copy the library entry into this
story's `story.json`. Do not invent a new one when the library has it.

Library scenes: `library/scenes/<id>.json` is a place with library characters already standing in it
(`python3 -m storyforge scene list`). When the person asks for a scene or a place "from the library", run
`python3 -m storyforge scene use <id> <story>`: it adds the scene's characters to `"cast"` with their voices and
lists the scene under `"scenes"`. Then start `scene.py` with `place = story.library_scene("<id>")` instead of
building a set and calling `story.cast()`: `place.handles` is what the set returns and `place.actors["<cast id>"]`
is each character, already standing at their spot. Direct them and add cameras from there.

ElevenLabs voices: only if `doctor` lists them and the person asks for them, use
`{"engine": "elevenlabs", "voice": "<name>"}`. Their words are then sent to ElevenLabs and use their credits.

What a film cannot do: the viewer cannot steer, tap or answer questions. If they ask for that, it is a story
book: use the `story-book` skill instead.
