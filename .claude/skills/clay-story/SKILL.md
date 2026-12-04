---
name: clay-story
description: Template for a Claymation film, a narrated 3D film shown as stop-motion clay (matte lumpy clay surfaces, poses held for two frames, soft table-top light, shallow focus), made with Blender. Use when the person asks for a claymation, clay, stop-motion or plasticine film or look, or changes a film whose story.json has "style" set to "clay".
---

A **Claymation film** is a film story with one line added to `stories/<name>/story.json`: `"style": "clay"`. Everything in
`.claude/skills/film-story/SKILL.md` and `CLAUDE.md` still holds: the same `story.json` and `scene.py`, the same sets, cast,
character library and scene library, the same loop (`voices`, `build`, `stills`, look at the PNGs, `render` only when asked).
Read the film-story skill first and follow its steps; this page is only what is different. `showcase/the_last_biscuit.mp4` is a finished example.

## Starting or switching

- New: `python3 -m storyforge new <name> --clay` (the film template with the look switched on).
- An existing film: add `"style": "clay"` to its `story.json`, or remove it (or write `"standard"`) to go back. Then build again.
  Nothing in `scene.py` changes either way. Never copy the look into `scene.py`.

## What the look does (storyforge/bl/clay.py, applied by the build after scene.py has run)

- **Clay surfaces.** Every material becomes matte and waxy with a lumpy thumbprint bump, a little warmer and more saturated.
  Metal and shine are gone: gold, steel and chrome read as yellow, grey and white clay. Glass and other see-through things are
  left alone; glowing things (lamps, screens, robot eyes) still glow; a face made from a photo keeps its colours.
- **On twos.** A pose is held for two frames, 12 pictures a second. The film is exactly as long as before and the sound is in
  sync. Mouths, blinks and the camera step too. Frame numbers work as always (frame = second * fps + 1); frames 1-2, 3-4, 5-6 ...
  show the same picture.
- **Boil.** The clay surface shifts a little with every new picture, as real clay does when it is touched between shots.
- **Table-top light and focus.** Shadows are softer, the picture is slightly darker and richer, and each camera focuses on its
  target with the background softly out of focus, so the set reads as a small model. What the camera's target is on stays sharp;
  things a few metres nearer or farther blur.

Optional settings under `"clay"` in `story.json`: `"step"` (frames per pose, default 2; 3 is choppier, 1 is smooth),
`"boil"` (0 to 2, default 1; 0 keeps the surface still), `"bump"` (0 to 2, how lumpy), `"dof"` (false turns the soft focus
off), `"blur"` (0 to 2, how soft the background gets), `"sss"` (true lets light pass a little way into the clay; about a fifth slower to render). Burned-in subtitles (`"subtitles": true`) turn the soft focus off by
themselves, because they hang just in front of the lens.

## Directing for clay

Stop motion is made one pose at a time, so write and stage it that way.

- **Big, slow, held.** One clear action at a time, then hold it for half a second or more before the next. Give walks more time
  than in a smooth film (a person about 1 m per second) and leave a beat between a gesture and the line that follows it.
  Fast, small or overlapping moves turn to flicker at 12 pictures a second.
- **Give lines room.** Use longer `"gap"` values (0.8 to 2.5 s) so there is time for the acting between lines: an entrance, a
  look, something handed over. Keep lines short, 6 to 14 words; a mouth at 12 pictures a second cannot keep up with a rush of words.
- **Simple bold colours.** A few strong colours per character, clearly different from the set and from each other. Fine
  patterns, thin stripes and pale-on-pale disappear under the lumps. Dark eyes on dark fur are hard to read: lighten one of them.
- **Chunky props.** Make a prop a little bigger than life (a biscuit 20 cm across) so it still reads as a shape. One or two
  props that matter are better than many.
- **Calm camera.** Lock the camera off or move it very slowly (a push of half a metre over a whole line). Avoid fast pans,
  long tracking moves and quick cutting: a stepped camera move over a boiling surface is hard to watch. Change the view with a cut.
- **Focus follows the target.** The camera's target point is what is sharp. Aim it at the face or the prop that matters, at
  that character's depth. In a two-shot, keep both characters at about the same distance from the camera, or accept that the
  far one is soft. A wide shot is sharper all through than a close one.
- **Faces to the camera.** As in any film: when two characters talk, shoot past one at the other's face, and place them so the
  one who speaks is turned at least three-quarters towards the lens.
- **Light sets.** The look darkens the picture a little; the evening versions of `park`, `street` and `forest` come out dusky.
  Look at the stills and, if faces are lost, use the day version or raise the set's light in `scene.py`.

## Checking

1. `python3 -m storyforge build <name>` prints `clay look: N materials, M curves held on 2s`. If that line is missing, the
   style is not set.
2. `python3 -m storyforge stills <name> <one frame per shot>` and look at every PNG with the Read tool: is the face that speaks
   sharp and turned to the camera, is the prop readable, is anything important lost in the blur or blown out to white?
3. To see the stepping, render two frames of one pair and the next one (for example 101,102,103): the first two are the same
   picture, the third has moved.
4. Say which stills you looked at. Nobody can hear the sound from the command line: say so.

What it cannot do: real squash and stretch, fingerprints that follow the fingers, or replacement mouths. The shapes are the same
3D models as in a film; only their surface, timing, light and focus change.
