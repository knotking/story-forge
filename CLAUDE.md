# story-forge: notes for Claude

This repo turns a story into a narrated 3D animated video with Blender. Read `README.md` for the overview.

## The loop

1. Words and sound go in `stories/<name>/story.json`; pictures go in `stories/<name>/scene.py`.
2. `python3 -m storyforge voices <name>` after any change to lines, voices, music or effects. It prints each
   line's length; `build/audio/manifest.json` has them too.
3. `python3 -m storyforge build <name>` (2-3 s) then `python3 -m storyforge stills <name> <frames>` and **look at
   the PNGs** in `stories/<name>/build/stills/` with the Read tool before saying a shot works. Frame = second * fps + 1.
4. `python3 -m storyforge render <name>` only when the stills are right; it takes minutes (about 2 frames per second).
   Run it in the background.

Start a story with `python3 -m storyforge new <name>` and edit the template.

## Writing scene.py

- One function: `build(story)`. `story.T[id]` is the second a line starts, `story.D[id]` its length,
  `story.END` the film length, `story.at("n3.end-0.5")` resolves a time expression.
- Time everything from `T` and `D`, never hard-coded seconds, so shots follow the script when lines change.
- `from storyforge.bl.kit import *` gives: `mat`, `box`, `add_box`, `add_cyl`, `add_ball`, `obj`, `empty`, `get`,
  `loc(o, sec, xyz)`, `rot(o, sec, degrees, axis=2)`, `scl`, `wiggle`, `keyval`, `spin_forever`, `camera`.
- `camera(name, lens, start_sec, cam_keys, target_keys)` creates a shot that cuts in at `start_sec` and always
  looks at its target. Keep the camera outside furniture and check each shot with a still.
- Characters: `from storyforge.bl import cast`; `cast.make("robot")`, `cast.make("baker")`,
  `cast.make("hero:iron", location=...)`, `cast.make("file", path=..., height=1.7)`. They face -Y at rotation 0;
  to face direction (dx, dy) use a Z rotation of `atan2(dx, -dy)` in degrees.
- Sets: `from storyforge.bl.sets import cookie_shop, stage`; `cookie_shop.build(scene)` returns handles
  (`spin`, `sun`, `world_bg`, `light_energy`). The shop front faces -Y; the door is at x 1.2 to 2.3, the window at
  x -2.6 to 0.6.
- Look objects up with `get("Name")`, not `bpy.data.objects[...]`, so rebuilding in a live session works.
- Z is up, units are metres, a person is about 1.7 tall.

## Characters

- A story's characters live under `"cast"` in `story.json`: `{"pip": {"kind": "robot", "name": "Pip", "scale": 1.0,
  "look": {"body": "#f6f7f8", ...}}}`. Kinds and their colour slots are listed in `storyforge/castinfo.py`.
- In `scene.py`, get a character with `story.actor("pip")` so that changes made in the studio's Characters tab show
  up in the film. A robot returns `(root, head, arms)`, a baker `(root, arms)`, a hero just `root`.
- `python3 -m storyforge cast <name>` renders portraits to `build/cast/`; look at them after changing a character.
- Adding someone to `"cast"` does not put them in the film: `scene.py` must also call `story.actor(...)` and move them.

## Voices

- Each entry under `"voices"` in `story.json` is a character voice; each line names the voice it uses.
- Offline Flite voices: `rms` (man), `slt` (woman), `awb` (Scottish man), `kal16` (robotic). Shape a character with
  `stretch` (above 1 is slower) and `pitch` (above 1 is higher): a child is `slt` at pitch 1.3, a giant is `rms` at
  pitch 0.72 and stretch 1.2. Ready-made presets are in `storyforge/tts.py` (`PRESETS`).
- Piper voices (`{"engine": "piper", "voice": "en_GB-alan-medium"}`) sound natural and are the default choice when
  installed; `python3 -m storyforge doctor` lists the ones available. `stretch` and `pitch` work on them too.
- Nobody can hear the result from the command line: say so, and tell the person to press Listen or play the preview.

## Rules

- Blender 5 API: read enum values before setting them; material colours go on shader node inputs.
- New reusable pieces go in `storyforge/bl/` (a set in `sets/`, a character in `characters.py` and `cast.py`,
  a voice engine in `tts.py`, music in `music.py`). Story-specific action stays in the story's `scene.py`.
- `storyforge/tts.py`, `music.py`, `timing.py`, `cli.py`, `studio.py` must not import `bpy`; they run on the
  system Python with the standard library only.
- Never commit `build/` folders.
- Be honest about what was checked: say which stills you looked at, and that audio cannot be listened to from here.
