---
name: shadow-puppet
description: Template for a shadow puppet story, a narrated video in the look of a shadow-puppet theatre (black jointed silhouettes with cut-out patterns on a glowing paper screen, layered scenery, colour gels, moon and fire glow, fireflies, curtains, serif captions, a soft band of strings, drum and gong), all drawn in code. Use when the person asks for a shadow puppet story, a shadow play, a silhouette or paper-cut animation, a folk tale, myth or fable in this style, or changes one.
makes: Shadow puppet
draws: python
---

# Shadow puppet

A narrated video in the look of a shadow-puppet theatre, drawn entirely in Python (Pillow + numpy), with no AI image or video
generators. Look: a 1920×1080 paper screen lit from behind (warm at the lamp, a deep colour at the edges, paper grain, a soft
vignette), black jointed puppets with cut-out holes that let the light through (eyes, rivets at the joints, patterns in the
cloth), scenery in a few sheets that get paler, softer and slower the farther they are, colour gels that change with the mood
(amber day, teal night, red danger), glowing moon, sun, fire and lantern, drifting fireflies and embers, red curtains that open
and close the film, the narration as captions in an italic serif on the dark earth at the bottom, and a soft band (plucked
strings, thumb piano, flute, frame drum, gong) under the voice. It suits folk tales, myths, fables and bedtime stories.

A shadow puppet story lives in `stories/<name>/`. Its own code is in `film/`; the studio plays `page/` (a player, `film.mp4`,
`poster.jpg`), which `render` builds. **Never edit `page/` by hand.** `storyforge/pyfilm.py` explains the mechanics.

| File | Holds |
|---|---|
| `film/script.json` | The narration: the voice, and `lines`, one sentence per line, exactly as spoken |
| `film/cast.py` | This story's puppets and props, and `sheet()`, its cast sheet |
| `film/video.py` | The scenes. Ends with `run_show(SCENES, cast=sheet)` |
| `film/cues.py` | (longer stories) every moment the pictures and the sound share, named once |
| `film/music.py` | The soundtrack: writes `music.wav`. Never name it `audio.py`: that is the engine's module |

The engine is in this skill's `scripts/` and is already importable from the story's code, as is `sfkit` (timing: `line`,
`line_end`, `word`, `after`, `DUR`). **Read the docstrings of `scripts/shadow.py` and `scripts/puppets.py` before writing scenes.**
`stories/anansi_and_the_pot_of_wisdom` is the model: read its `cast.py` for a creature built from the pen's shapes (a spider
with eight legs that reach for the ground) and its `video.py` for scene craft.

## The engine

`shadow.py`: the stage.
- A scene is `def s_name(st)`: it paints one frame on the Stage `st`, **back to front**; what is painted later is in front.
  `st.t` is seconds into the scene, `st.T` seconds into the film, `st.dur` the scene's length.
- `st.backdrop(gel, gel2, k, lamp=(x, y))`: the lit screen. Gels (`GELS`): amber, gold, dawn, rose, red, ember, teal, night,
  violet, green, storm, parchment, dark. `gel2` and `k` blend toward another gel: the mood changing inside a scene.
- Light, painted before what stands in front of it: `st.sun`, `st.moon(crescent=True)`, `st.glow(x, y, r, color, a)`,
  `st.rays`, `st.disc`. `st.fire(x, y)` is flames, glow and embers. `st.shade(a, color)` dims or flashes the whole picture;
  `st.dusk()` darkens the bottom for the captions in a scene with no ground.
- `st.layer(key, fn, x, y, tone, blur, width, height)`: a sheet of scenery, cut once by `fn(L)` and kept. `L` is a pen in screen
  pixels: place each thing with `L.at(x, y, scale)`. Far sheets: `tone` .25 to .4, `blur` 3, slide slowly (`x=cam * .15`); middle:
  tone .55, blur 1.2; near: the ground, full black, `x=cam`. A sheet is 800 px wider than the screen unless `width` says more.
- `with st.pen(x, y, s, rot, flip) as p:` cuts a puppet whose feet are at (x, y). Inside, the pen is **y-up**: x forward, y up, the
  puppet facing right; `flip=True` faces it left, `rot` turns it. `p.poly`, `p.disc`, `p.oval`, `p.limb(a, b, ra, rb)` (a tapered
  limb), `p.curve`, `p.line`, `p.ring`, `p.diamond`; `v=0` cuts a hole, `v` between 1 and 254 is sheer paper; `p.at(x, y, s, rot)`
  is a pen inside the pen (a head on a neck, a pot in a hand).
- Small lights, painted last: `st.spark`, `st.stars`, `st.fireflies`, `st.embers`, `st.dust`, `st.snow`, `st.rain`.
- `st.text(...)` cuts words in ink; `title_card(st, title, sub)` is a whole title; `card_frame` and `flourish` build other cards.
- `run_show(SCENES, cast=sheet, no_caption=(i, ...))`: `SCENES = [(start, fn), (start, fn, how), ...]` with how = `dissolve`
  (the default), `cut`, `fade` or `curtain`. The narration is drawn as captions; the curtains open and close the film.
- Helpers: `span(T, a, b)` (0 before a, 1 after b, eased), `pulse(T, a, b)`, `lerp`, `clamp`, `mixc`, `rnd(seed, n)` (fixed
  random numbers: the same every frame).

`puppets.py`: what is already cut.
- `person(p, pose, look, talk, blink, rods)`: a jointed person. `look`: `h` (380 grown-up, 250 child), `build`, `head`, `hair`
  (short, afro, bun, wrap, cap, crown, cone, braids, bald), `dress` (robe, wrap, tunic, none), `pattern` (diamonds, dots,
  zigzag), `beard`, `belly`. It returns its joints (`handF`, `handB`, `head`, ...) so a prop can be put in a hand.
- Poses: `POSES` (stand, point, cheer, carry, bow, sit, kneel, think, reach, fear, give, laugh, sad, look_up, shade),
  `mix(a, b, k)` moves between two, `walk(dist)` is the walk cycle after `dist` pixels (pass the distance moved, so feet do not slide).
- Animals: `beast(p, "antelope" | "goat" | "dog", dist)`, `bird(p, flap)`, `tortoise`, `fish`.
- Scenery: `tree(p, "acacia" | "round" | "baobab" | "palm" | "pine" | "bare")`, `branches`, `grass`, `reeds`, `rock`, `cloud`,
  `hills`, `mountains`, `ground`, `hut`, `pot`, `lantern`, `logs`.

`audio.py`: `Track(DUR)` with `pluck`, `thumb`, `flute`, `drum`, `tak`, `shaker`, `gong`, `bell`, `drone`, `wind`, `shimmer`,
`crash`, `thud`, `pattern(a, b, bpm, mel, bass, drum="d..t..s.", voice=...)`, `save("music.wav")`; `scale("D3", "minor_pent", 3)`
gives the notes to pick from.

## Workflow (always in this order)

### 1. The script, then the voice
- Write the tale as narration: short spoken sentences, one picture each, a clear ending with its moral. A folk tale or myth in
  the public domain is retold in your own words. If the person gave a script, use it word for word.
- Put it in `film/script.json` under `lines`, **one sentence per line**. The Piper voices speak 3 to 4 words a second; `"lead"`
  is the silence before the first line, where the title card sits (about 4 seconds), `"gap"` the pause after every line (0.45 to
  0.6 suits this slow form), `"tail"` the time after the last line for the curtain. A line can be
  `{"text": ..., "gap": 0.8}`, and `"say"` spells a hard name the way it sounds (`"text"` is what the caption shows).
- `python3 -m storyforge pyfilm <name> voice` speaks it and prints when each line starts. Run it again after any change to the
  lines. Check the length it prints. Nobody can hear the result from the command line: say so.

### 2. The cast
- List every character, creature and prop. People are `person()` with a `look` each: tell them apart by **outline** (hat, hair,
  height, belly, beard, a prop in the hand), because nothing else shows. Write anything else in `film/cast.py` from the pen's
  shapes: origin at the feet, facing right, about 380 tall for a grown person, jointed where it should move, with holes for the
  eyes and a cut-out pattern on the body. A creature that must act (a hero animal) needs eyes that show mood and limbs that reach.
- Characters are **original designs**; copyrighted characters are not drawn (make an original stand-in). A character from the
  library (`"characters"` in `story.json`) is cut fresh as a silhouette from its description and pictures.
- `python3 -m storyforge pyfilm <name> cast` writes `build/film/cast_sheet.png`. **Look at it with the Read tool**: every
  puppet must be recognisable from its outline alone. If the person asked only for characters, stop here and show it.

### 3. Scenes
- One scene per one to three lines (a new picture every 4 to 8 seconds: 90 seconds is about 15 scenes), each `def s_name(st)`.
  Scene starts come from `line(i)`, never typed-in seconds. Start a scene a quarter second before its line.
- Scene recipe: `backdrop` (pick the gel for the mood) → sun or moon → far sheet → middle sheet → near sheet with the ground →
  glows that sit behind puppets → puppets → sparks, fireflies, dust → a front sheet (blurred leaves or trunks passing) if wanted.
- Compose for a still: one big shape (a moon, a sun, a great tree, a web) and the hero against the brightest part of the screen.
  Keep the ground line at `GROUND` (900) so the captions sit on dark earth; in a scene with no ground, end with `st.dusk()`.
- Puppets move like puppets: slide in from the wings, `walk(dist)` for legs, `mix()` between poses over a third of a second,
  flip to turn round, a small hop on a surprise, `talk=` while they speak, `blink=`. Time every move from `word("...")`:
  `span(st.T, word("climb") - .3, word("climb") + .3)`. A hyphenated word is looked up without its hyphen.
- Keep everything alive: a slow camera (`cam = st.t * 20` on the sheets), a light that flickers, something drifting. A scene
  where nothing moves for two seconds is a mistake.
- Keep violence non-graphic: a flash of the screen, a red gel, a puppet that falls or leaves.

### 4. Stills
- `python3 -m storyforge pyfilm <name> stills 4,12.5,20,...` (at least one time inside every scene) writes
  `build/film/stills.png`. **Look at it.** Fix what is wrong and look again. Say which stills you looked at.

### 5. Sound and the film
- `film/music.py` builds the soundtrack with `Track`: a `pattern()` for each mood, a `gong()` on each turn of the story, a
  `shimmer()` on a wonder, `thud()`/`crash()` on impacts, `drone()` and `wind()` under night scenes, all at the same `line()` and
  `word()` times as the pictures. Keep it sparse and quiet: the voice leads.
- `python3 -m storyforge pyfilm <name> render` draws every frame, runs `music.py`, mixes the voice over the music and writes the
  video, its poster and its page: about half a minute for each minute of film. Stills cannot prove a film renders: read the render's
  output. `--from 10 --to 20` renders only a part, silent, to check motion.
- Put `"poster": 12.5` in `script.json` to choose the second the story's card picture is taken from.
- Reply with one line on what the story is and the scenes in it, and anything that did not work.

## Pitfalls
- **Every video opens with a catchy title on screen**: a short name with a one-line hook, shown large in the first seconds (`title_card` in the lead-in silence), and the
  same title in `story.json`. The hook says only what the film shows. Look at a still of it.
- **Black on black disappears.** Two puppets that overlap, or a puppet in front of a hut on the same sheet, become one blob.
  Keep players apart, put what stands behind them on its own sheet with `tone=.7`, and let a pass in front of something be brief.
- A hole shows whatever was painted before it, so paint a glow first and the pot, lantern or window after: it will look lit
  from inside.
- Every frame must depend only on its time (frames are drawn on all processor cores at once): no counters, no `random` without
  a fixed seed. Use `rnd(seed, n)` for particles and build looping motion from `st.T`.
- A sheet is cut once per scene and kept: nothing in `fn(L)` may depend on time. Things that move are cut with `st.pen`.
  Two layers in one scene need different keys. Lambdas in a layer run once, so loops inside them are fine.
- Inside a pen y goes **up**; on the stage (`st.pen(x, y)`, `st.glow`, `L.at(x, y)`) y goes down, as on the screen.
- `flip=True` mirrors the puppet's own coordinates: a hand target at local x = 100 is then 100 px to its left on the screen.
- A caption over a pale card is hard to read: put a title in the lead-in silence, and on an ending card cut the line itself as
  the card's words (`st.text`) and leave its caption out with `no_caption=(i,)`.
- A puppet's `reach` (how far it extends from its origin at scale 1, default 560) clips anything beyond it: raise it for wide things.

## Options
- A different length is a different script: the pictures follow the lines.
- Rods (`rods=True` on `person`) show the puppeteer's sticks; leave them off for a cleaner, paper-cut look.
- `run_show(..., curtains=False)` opens and closes with a fade instead; `captions=False` leaves the narration unwritten.
