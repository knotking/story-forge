---
name: cinematic-story
description: Template for a cinematic story, a short hand-drawn 2D animated film moment in the style of classic Japanese feature animation (tapered ink lines, cel shading, painted watercolor or gouache backgrounds), drawn in code and delivered as one web page that plays with sound plus an MP4. Use when the person asks for a cinematic, anime-style, Ghibli-style or hand-drawn animation, or changes one.
---

A **cinematic story** is a short animated sequence styled after classic Japanese feature animation (for example
Studio Ghibli), drawn frame by frame in code on a 2D canvas. It should feel like a genuine film moment with emotional
weight, not a web graphics demo. It lives in `stories/<name>/`:

- `cinematic/src/beats.json`: title, length, cue times and narration. Picture and sound both read it.
- `cinematic/src/*.js`: the render kit (`00_core` to `05_words`) and the story's own drawing code, joined in name order.
- `cinematic/audio/audio.py` (score and sound effects) and `audiolib.py` (the synth).
- `page/index.html`: the film, built from the above as one self-contained page with its sound inside. The studio
  plays this page. **Never edit it by hand**; rebuild it.
- `build/`: sound, stills, review sheets and the MP4. Never committed.

There is no `scene.py` and no Blender. `python3 -m storyforge new <name> --cinematic` starts a story from
`storyforge/template_cinematic/`, a working 13-second example ("The Straw Hat": a straw hat on a fence post is
carried off by the wind). When the studio made the story, the template is already there. A finished example to learn
from: `stories/einstein_inventions`. Two more finished films show other things: `stories/how_ww2_was_won` (outdoor shots, sea,
rain and snow, hats and uniforms on the same figure) and `stories/bhagavad_gita` (a large named cast, lesson cards, narration and
captions in Hindi).

## 1. Clarify before building

Never invent the premise. Check the request for these things:

- **Subject**: who or what the scene is about.
- **Setting**: where and when it happens (place, time of day, weather, season).
- **Action**: what happens in the scene, from start to end.
- **Length**: how long it should be.
- **Plan together or just get to work**: plan the scene together first, or go straight to making it?

If the subject, setting or action is missing or vague, ask for it before writing any code. Ask only for what wasn't
given, in one short message, and say the default for the rest: 30 seconds for length, and getting straight to work if
there's no choice. Don't fill gaps in the premise yourself, and don't add requirements nobody asked for. When you
deliver, write one line naming any choice you made on their behalf (a title, a character's colors, an extra beat), so
it's easy to change.

**Fixed (don't ask):** the look in section 2, 16:9 at 1920x1080, 24 fps, music and sound effects on.

## 2. Core aesthetic and execution

Read [references/look.md](references/look.md) before designing anything. In short:

- **Output:** one standalone web page drawn on a plain 2D canvas, with a convincing 2D hand-crafted look. All designs
  must be completely original. Never copy characters, creatures, places or shots from existing films.
- **Art direction:** organic, tapered ink lines; classic cel-shaded color with restrained shadows (one shadow tone,
  sometimes a rim of light); textured watercolor- or gouache-style painted backgrounds. Add subtle weathering and
  natural irregularities (chipped paint, moss, worn paths, uneven edges) so the world feels lived-in.
- **Animation and directing:** strong key poses, variable timing, anticipation, weight, and natural secondary motion
  (wind in hair, drifting leaves, cloth, grass) instead of rigid, mechanical tweening. Frame each shot cinematically,
  with a clear narrative progression from the first shot to the last rather than an aimless loop.

## 3. What to avoid

Eliminate the telltale signs of cheap digital graphics:

- uniform vector strokes (every line the same weight)
- glossy 3D shading, specular highlights, plastic surfaces
- repetitive procedural assets (the same tree, house or cloud stamped over and over)
- floaty easing curves (everything sliding on the same smooth in-out)
- flickering details (noise, grain or texture that changes every frame)
- soft airbrushed gradients (use painted strokes instead)

## 4. Plan the scene

- Find the emotional turn: what the character wants or feels at the start, and how that has changed by the end. Every
  shot should move toward it.
- Write a short shot list: one line per shot with rough times, the framing (wide, medium, close), the camera move, and
  what the shot shows. Vary the framing: an establishing wide, mediums for action, a close-up for the emotional beat,
  a release shot to end.

**If planning together was chosen**, get sign-off before building the scenes: share the shot list, draw just the main
characters and key objects, render a design sheet with `python3 -m storyforge cine <name> design` (key poses and
expressions for each, with a name and a one-line note; it lands in `build/design/`), share both and wait for an
answer. Only then build the shots.

**If getting straight to work was chosen** (or nothing was chosen), share the shot list for reference and keep
building without waiting.

## 5. Build

Read [references/craft.md](references/craft.md) before writing scene code.

1. **Beats.** Write `cinematic/src/beats.json`: `title`, `duration`, `fps`, and named `cues` for every moment that
   needs a sound or a cut. Picture and sound both read these times, so change timing here only.
   **Every film opens with its title on screen**, and the title is catchy: a short name with a one-line hook under it
   ("The Frog That Settles" / "How an endless sum lands on one number"), not just the subject or a paper's citation. Draw it
   large in the first seconds of the first shot (a `caption` in the overlay, faded out before other words or figures need
   that space), keep the same title in `beats.json` and `story.json`, and look at a still of it. A title at the end is an
   extra, never the only one. The hook says only what the film shows.
2. **Characters and props.** Design each one original: a clear silhouette, a small, limited palette, tapered ink
   outline, one shadow shape and an optional rim light. Draw each as a function of its pose so every shot and the
   design sheet use the same drawing.
3. **Backgrounds.** Paint each shot's background once into a plate in its `prep` (sky in brush strokes, painted
   regions, foliage, weathering, paper texture), then draw the moving parts on top every frame. Vary every repeated
   element (size, shape, color, spacing).
4. **Acting.** Animate characters on twos (`on2(t)`, 12 drawings a second) with held key poses and short, decisive
   moves between them (`kf` with `E.out3`, `E.in2`, not one ease everywhere). Show anticipation before big moves,
   weight on landings, and overlap and follow-through in hair, cloth and tails. Cameras move on ones.
5. **Shots.** `shot(name, t0, t1, prep, draw, { in })` for each shot, with an optional `dissolve` or `dip`
   transition. Shots must cover the whole duration with no gaps.
6. **Every frame depends only on `t`.** No clocks, no `Math.random`, no state carried from the last frame. Use
   `RNG(seed)`, `hash` and `n1`/`n2` for anything organic.
7. Replace `10_example.js` and `90_design.js` entirely. Put characters and props in their own numbered files
   (`06_people.js`, `07_props.js`, ...) and shots in `10_...`, `20_...` files.
8. **Quick checks:** `python3 -m storyforge cine <name> stills 1,4.5,9` (a time in seconds in each shot and on each
   side of every cut) rebuilds the page and writes `build/stills/sheet.jpg`. Open it with the Read tool and fix
   problems before going on. It prints the page's errors.

## 6. Sound and words

Edit `cinematic/audio/audio.py`: a score that carries the emotion (often a small melody on piano, strings, woodwinds
or harp, with room to breathe), ambience that places the scene (wind, rain, birds, sea), and sound effects on the cues
from `beats.json`. `audiolib.py` has instruments, effects and ambience beds; add new sounds there when needed.

Add a voiceover only if one is asked for. Narration goes in `beats.json`:
`"narration": [{"at": "cue-name+0.5", "text": "..."}]`, with an optional `"voice"` (the same voice settings as a
film's `"voices"` entries; the default is the Piper storyteller). The words are spoken, mixed over the music by
`mx.narrate()`, and shown as subtitles (`"subtitles": false` hides them).

The person can change some things themselves in the studio, in the panel under the film, and those live in `beats.json`
too: `"voice"`, the narration texts, `"subtitles"`, `"style"` (the whole film's look: painted, vivid, faded, sepia, ink or
dusk) and `"mix"` (`voice`, `music`, `effects` volumes from 0 to 2). Keep what they chose unless they ask to change it, and
keep `mx.narrate()` and the `Mix` class in charge of levels so their sliders go on working.

`python3 -m storyforge cine <name> audio` speaks the narration, prints each line's length, runs `audio.py` and
rebuilds the page with the sound inside. Nobody can hear the result from the command line: say so.

## 7. Render and final polish

1. `python3 -m storyforge cine <name> render --draft` renders a half-size MP4 quickly; add `--from 3 --to 8` for a
   section. Without `--draft` it renders the full `build/<name>.mp4`. Run it in the background; it also writes
   `build/review/contact-*.jpg` (one tile per second) and the story's poster. In the studio chat, render only when
   asked.
2. **Final polish:** inspect stills just before and after each cut and each big move, and the contact sheets, against
   the checklist in [references/review.md](references/review.md): consistent character proportions, strong
   composition, visual cohesion. Every paused frame should hold up as a finished production still. Fix and re-render
   until it passes.

## 8. Deliver

- Say what the film is, its length, which stills and sheets you looked at, that the sound was not heard, and one line
  on any choice made on the person's behalf. The page plays in the studio (click or space to play with sound, arrow
  keys step a frame); the MP4 is in `build/`.
- When a request is a fresh take on an earlier premise, start the shot list from scratch instead of reusing the
  earlier version's shots. Earlier cuts are kept by the studio's Versions.
- Add new review lessons from feedback to `references/review.md`.

What a cinematic story cannot do: it has no 3D cast, sets or Blender scene (that is the `film-story` skill), and the
viewer cannot steer or tap (that is the `story-book` skill).
