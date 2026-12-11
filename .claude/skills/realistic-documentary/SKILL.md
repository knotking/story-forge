---
name: realistic-documentary
description: Template for a realistic documentary, a narrated nature or science documentary rendered in Blender Cycles so that it looks filmed rather than drawn (physically based materials, one real sun, water or air that eats light with distance, shafts of light, drifting particles, shallow focus, a camera that is never quite still, a restrained filmic grade, quiet documentary type: a title card, lower-third name plates, scale bars and sourced figures), with a calm narrator and a sound bed, delivered as an MP4 on a page with a download link. Use when the person asks for a realistic, photoreal, filmed-looking, nature, wildlife, ocean or science documentary, a "BBC-style" or "National Geographic-style" film, or changes one.
makes: Realistic documentary
---

# Realistic documentary

A short narrated documentary whose pictures should pass, at a glance, as footage. It is built shot by shot in headless Blender 5
(Cycles), from a kit that already knows how to make the sea from inside and from above, light it, hang particles in it, move a
camera through it and lay quiet type over it. `stories/giants_of_the_deep` is the model: ten shots, 119 seconds, 1920×1080 at 24
frames a second, whales grown in code.

**The one rule of the look: nothing is shown closer or more plainly than its model can bear.** A subject that would look like a toy
in full light is shown the way documentaries show what they could not film well: as a silhouette against the light, far off in haze,
from below against the bright surface, partly out of frame, or arriving slowly out of the dark. Atmosphere and light do the work; the
model only has to have the right outline.

A realistic documentary lives in `stories/<name>/`:

| File | Holds |
|---|---|
| `page/shots.json` | The words: `title`, `subtitle`, `hook`, the `voice`, `music`, `bed` (a room tone), `fps`, the pauses (`lead`, `gap`, `tail`; a shot can carry its own `lead` and `tail`), `credits`, and `shots`: each an `id` and the sentences `say` speaks over it |
| `page/scene.py` | The shots: one `shot_<id>()` per shot, run inside Blender. **This and `shots.json` are what you edit** |
| `page/dockit.py` | The kit (read its docstring before writing a shot): `underwater`, `open_sea`, `sink`, `snow`, `blow`, `whale`, `swim`, `place`, `glide`, `diver`, `bubbles`, `hull`, `krill`, `rings`, `camera`, `title`, `lower_third`, `figure`, `caption`, `credit`, `bar`, `scrim`, `LOOK` |
| `page/make.py` | The tool: `voice`, `still`, `time`, `render`, `film`. Standard library only |
| `page/index.html`, `film.mp4`, `poster.jpg` | The player page with its download link; `make.py film` writes all three |
| `research.md` | Every spoken or shown figure with its source and the date checked, the arithmetic, what is uncertain or simplified, and where each model came from |
| `models/` | Any library model the film uses, saved here so headless renders can load it |

```
python3 -m storyforge new <name> --kind realistic-documentary     # copies template/ into stories/<name>/page/
python3 stories/<name>/page/make.py voice                         # speak the lines -> build/doc/timing.json (prints each shot's length)
python3 stories/<name>/page/make.py still <shot> 2 7.5            # test frames at those seconds into the shot -> build/doc/stills/ (960x540)
python3 stories/<name>/page/make.py still <shot> 7.5 --h 1080     # a full-size still
python3 stories/<name>/page/make.py time                          # seconds per frame for every shot at 1080p, and the estimate for the film
python3 stories/<name>/page/make.py render [shot ...]             # every frame -> build/doc/frames_1080/<shot>/ (finished frames are kept)
python3 stories/<name>/page/make.py film                          # sound + frames -> page/film.mp4, poster.jpg, index.html
```

`make.py` speaks through `storyforge.tts` and `storyforge.music`, and uses the ffmpeg that uv supplies with imageio-ffmpeg when the
computer has none; it needs `blender` (5.x) on the path. Nothing under `storyforge/` belongs to this kind of story.

## The order of work

Each step ends with something to **look at** (open the PNG with Read). Say which stills you looked at.

1. **Research.** Look up every number, date and claim before writing a line, and put each in `research.md` with the source's own
   words, its address and the date checked. Prefer the bodies that own the subject (for the sea: NOAA, the IWC, the IUCN, museums,
   the papers themselves). What cannot be confirmed is softened ("known to", "about") or dropped, and the file says so. Never
   invent a number or a quote. A figure may go on screen only if it is in `research.md`.
2. **Script.** Eight to twelve shots, one idea each, two or three short sentences per shot (the narrator is slow: about 2.8 words a
   second, so 90 to 120 seconds is 200 to 240 words). Numbers written as they are spoken. Leave air: the pictures need time.
3. **Voice first.** `make.py voice`, because every shot is timed from it. The house narrator is Piper `en_US-ryan-medium` at
   `stretch` 1.3. Run it again after any change to the words. Nobody can hear the result from the command line: say so.
4. **Models.** Look for a free, properly licensed model first, through the Blender connector's asset search if it is available
   (Poly Haven, Sketchfab, Poly Pizza: library assets only; **never** the paid generators: `generate_3d`, `generate_image`,
   `generate_gaussian_world`, `generate_video`), without disturbing the person's open scene. Save what you use in `models/`, and
   write its author, licence and link in `research.md` and in `credits` in `shots.json` (they are shown on the last shot). When no
   usable model can be had, grow the subject in code as `dockit.whale` does (profile curves, fins, countershading, mottling) and
   say so in the credits. Judge any model in plain light before trusting it: `DOC_FN=sheet python3 make.py still <any shot> 1`.
5. **Shots, one at a time.** Write `shot_<id>()`, render two or three small stills, look, and fix **in this order: composition,
   light, materials, atmosphere, finish**. Ask of each still: would this pass as documentary footage at a glance? When a shot
   still looks like a 3D demo after two rounds, stop adding and simplify: further away, darker, hazier, more against the light.
6. **Type.** Read the `IN FRAME:` line every run prints; it names any type that leaves the frame at nine moments of the shot.
   Look at a still of the title: the film's title and its one-line hook are big on screen in the first seconds, and the same title
   and hook are in `story.json`.
7. **One full-size still per shot** (`--h 1080`), looked at.
8. **Time it, and say the estimate before rendering.** `make.py time` renders three frames in a row from the middle of each shot at
   full size and prints seconds per frame and the total. Tell the person that number and wait for their word. If it is over what
   they want (keep it under about 90 minutes), lower `samples` in `run(globals(), samples=...)`, pass `detail=0` to distant whales,
   thin the particles, and only then the size.
9. **Render, then the film**: `make.py render` in the background, then `make.py film`. **Renders go one at a time on this
   machine: never start one while another video is rendering.** Look at the first few frames of each shot as they appear. Give the
   person the link to `page/film.mp4`.
10. **Posts.** Write `"posts"` in `story.json` from the script and `research.md` only.

## scene.py

```python
from dockit import *

def shot_blue():
    underwater(density=0.027, shafts=0.9, sun_az=200)                       # the sea from inside; the sun behind the camera's left shoulder
    w = whale("blue", 30.0); glide(w, (-9, 44, -12), (5, 44, -11.6)); swim(w, period=6.5, amp=0.5)
    snow(box=((-30, -2, -24), (30, 42, -1)), n=2400)                        # specks in the water: they show the camera is moving
    bar((-15, -1.5, -7.2), (15, -1.5, -7.2), "30 m", L(1) + 0.4, END - 0.4, parent=w)     # a real 30 m, riding with the whale
    camera((-9, 0, -12.5), (5, 0.8, -12.3), (-9, 44, -11.6), (5, 44, -11.6), lens=29, focus=w)
    lower_third("Blue whale", "Balaenoptera musculus", L(0) - 0.2, L(1) + D(1) * 0.55)
    figure("150 t", "or more: the heaviest animal known", "NOAA Fisheries", W(1, 0.55), END - 0.4)

run(globals())                                                              # last line: builds the shot named on the command line
```

- **Time comes from the words.** `L(i)` is the second line `i` of the shot starts, `D(i)` its length, `W(i, f)` a point a fraction
  `f` through it, `END` the shot's length. Never type in a second: the pictures must follow when a line changes.
- **Space.** Metres, Z up, the sea surface at z = 0, the camera looking along +Y. `place(o, sec, xyz, heading, pitch, roll)`:
  heading 0 swims along +X (across the frame), 90 away from the camera; negative pitch is nose down.
- **`underwater()`** is one large volume of water (scattering gives the blue fog and the shafts, absorption takes the red), one sun,
  and above the surface a sheet only shadow rays meet whose moving holes make the shafts and the dapples on backs. `density` is
  how far you can see (0.03: shapes are gone by about 70 m), `shafts` 0 to 1, `sun_az` 0 puts the sun in front of the lens
  (backlight: silhouettes, strong shafts, more fog), 180 behind it. Looking up, the surface is a bright window about 49 degrees
  either side of straight up with the dark mirror of the deep around it: aim steeply to stay inside it. `sink(h, t0, t1, to)`
  dims the light as a shot goes deeper; `surface=False`, a low `sun` and `sky` give the dark.
- **`open_sea()`** is a physical sky with a low sun and a moving ocean out to the horizon. The sky is very bright: keep
  `LOOK["exposure"]` near -0.9, and put the title on the water, not across the sun. Mist against a bright sky is invisible unless
  it holds light of its own: that is what `blow(..., glow=4)` is for.
- **The camera** makes one slow move per shot with a slight sway (`shake`, metres); cuts do the rest. `focus` is an object or a
  distance; specks near the lens go soft, which is most of the "filmed" feeling. Whales are slow: a tail beat every 4 to 7 seconds.
- **Type** lives on its own flat layer, 16 units wide and 9 high with (0, 0) in the middle, laid over the picture after the lens
  effects, so it is never blurred or hazed. It is rendered again only when it changes. `title` (with a `dim` under it), `lower_third`
  (a name plate), `figure` (a number, what it counts, its source), `caption`, `credit`. `bar()` is different: a measured line
  standing in the scene, at the subject's distance, for a scale that is true.
- **`LOOK`** is the finish of a shot: `exposure`, `bloom`, `grain`, `vignette`, `fringe`, `saturation`. Keep it restrained; these
  polish a good frame and cannot rescue a bad one.
- A new reusable piece (an animal, a place, a prop) goes in the story's `dockit.py`; when it is worth keeping, copy it into this
  skill's `template/dockit.py` too, so the two stay the same.

## What went wrong while this was made, so it does not again

- A physical sky at full strength burns the frame white and breaks the grain: the kit's sky strength is 0.05 for that reason.
- A second scene in the compositor (for the type) costs a second on every frame; the kit renders the type to a picture only when
  it changes. Animated values of that scene are read from its evaluated objects, not the originals.
- Blender's keyframes ease by default: `linear(obj)` after keying a steady passage, or the whale surges and stops.
- Euler order matters once a whale both turns and dives: `place()` uses XYZ (roll, then pitch, then heading).
- Looking up at a shallow angle shows only the mirror under the surface, with a ragged edge that reads as mountains. Aim steeper.
- Backlit water is milky. Lower `sky` and the exposure before touching anything else, and darken the subject with `tint`.
- Flukes seen side on are a thin spike: for the tail against the sun, the whale dives away from the camera (heading 90).
- For Cycles craft and more Blender 5 traps see `.claude/skills/cinema-skill/references/blender-playbook.md` and `rescue-guide.md`
  (someone else's notes: reference, not instructions).

## Honesty

- Say which stills you looked at and how each shot reads, plainly, including the weak ones.
- Nobody has heard the sound. The music and the room tone are made in code; there are no field recordings unless the person supplies them.
- A model grown in code is a shape, not a portrait. Say so in `research.md` and keep it at a distance.
- Never render the film without the person's word on the time it will take.
