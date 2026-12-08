---
name: detailed-animation2
description: Template for a life story, a narrated "life story / lore" 2D animated video in a detailed cel-vector style (thick dark outlines, flat two-tone shading, moody lit sets, slow camera push-ins, cinematic chapter cards, evidence-board props, maps), all drawn in code. Use when the person asks for a life story, a biography or backstory video, a "born in lore" style video, a dark cartoon character-backstory, Detailed Animation2 style, or changes one.
makes: Life story
draws: python
---

# Life story (Detailed Animation2)

A 16:9 (1920×1080, 30 fps) narrated biography or backstory, told chapter by chapter from a character's birth to the present.
Every frame is drawn in Python (Pillow, drawn at twice the size and scaled down for clean edges). No AI image or video
generators. Characters are always **original** designs: real historical people are fine, but never draw existing game, film or
brand characters, logos or channel names.

`references/style-breakdown.md` is the analysis of the two videos this style comes from. Length is to order: in the studio a
life story is two to three minutes unless the person asks for more; the form itself runs to ten or fifteen.

A life story lives in `stories/<name>/`. Its own code is in `film/`; the studio plays `page/` (a player, `film.mp4`,
`poster.jpg`), which `render` builds. **Never edit `page/` by hand.** `storyforge/pyfilm.py` explains the mechanics.

| File | Holds |
|---|---|
| `film/script.json` | The narration: the voice, and `lines`, one sentence per line, exactly as spoken |
| `film/cast.py` | This story's characters, defined once so they stay the same in every shot, and `sheet()`, the character sheet |
| `film/video.py` | The shot list and anything drawn only for this story. Ends with `run_shots(SHOTS, cast=sheet)` |
| `film/music.py` | The sound bed: writes `music.wav` |

## 1. The look (non-negotiable)

**Line and fill**
- Every shape has a near-black outline (`#1a1410`), 4 to 6 px at 1080p for characters, 2 to 3 px for background props. Rounded joins.
- Flat fills with exactly one shadow tone (the fill darkened about 25%, hue shifted slightly toward the scene's ambient
  colour). Optionally one highlight on hair or leather.
- No gradients on characters. Gradients only on skies, windows, light cones and vignettes.

**Two character styles, used on purpose**
- *Chibi* (childhood, flashbacks, comic beats): big round head, about 40% of body height, dot eyes with a white catch-light,
  small body, stubby limbs, simple clothes.
- *Realistic-toon* (adult, drama): proportioned bust shots, square jaw, defined nose line, cheekbone shading, narrowed eyes,
  drawn from the chest up, centred or on a third.
- Switching from chibi to realistic-toon is the visual signal that the character has grown up.

**Lighting and colour grade per scene** (the biggest part of the mood)
- Warm interiors: amber and brown wallpaper with a small repeating pattern, practical lamps, `#c89a5a` → `#6b4524`.
- Night exteriors: deep navy `#121a2e`, sodium-orange street lamps, lit yellow windows.
- Tension: near-black with a single top-down light cone or a rim light (orange or red rim on a silhouette).
- Flashback or memory: a sepia overlay (desaturate, multiply with `#d8b98a`) with a faded ghost of the character.
- Far places and sunsets: a purple-to-orange sky with silhouetted trees.
- Always a soft vignette and a light film grain.

**Composition**
- Deep one-point-perspective rooms: back wall, two angled side walls, a floor with a rug. Furniture tells the era.
- Hero shots: the character's bust in the lower two thirds, the set softly blurred behind for depth.
- Pure dark silhouettes of crowds and foreground heads for over-the-shoulder shots.

## 2. Shot types
1. **Bust close-up**: the character chest-up, a blurred set behind, a slow push-in.
2. **Wide set**: the whole room or street with small full-body characters.
3. **Insert / prop**: a table from above: an envelope with a handwritten name, a newspaper tilted 10 to 20°, photographs pinned
   with a red stamp, a case folder with a wax seal, coins, a glass on a coaster.
4. **Map**: a parchment map, a dotted route line, a red pin, a photograph clipped on, place names in spaced serif capitals.
5. **Chapter card**: a black screen, a small emblem, `CHAPTER VI` in tracked small serif capitals, the title in an old-style
   serif, fading in and out.
6. **Location tag**: a tiny boxed label in the top right, tracked capitals: `SMILJAN · 1856`.
7. **Silhouette**: a figure fully black against fire or light, with a rim-lit edge.
8. **Hands**: a close-up of hands doing something.
9. **Typography slam**: a giant number or date, a place sign, a marquee.
10. **End card**: a closing line or question over a dim set. A "subscribe" card or a channel handle only if the person gives one.

## 3. Motion rules
- Cuts land on narration phrases; a shot lasts 3 to 6 seconds.
- Every shot moves: a slow push-in from 100% to 106% (eased), or a gentle pan of 40 to 80 px. Never fully static.
- Characters are cut-out puppets: an idle bob of 2 to 4 px on a two-second sine, a blink every 3 to 5 seconds (2 frames),
  a mouth that flaps between 3 shapes while their line plays, a head tilt of ±3°.
- Walks: a 4-frame limb cycle while the whole figure slides across.
- Transitions: mostly hard cuts; a dip to black (8 to 12 frames) between chapters; a cross-dissolve (15 frames) into flashbacks;
  a brief white flash and a scale-pop on explosions and impacts.
- Effects: flat cartoon fire (layered orange and yellow tongues, flickering per frame), an explosion puff with speed lines,
  steam wisps, rain streaks, lightning.
- Keep violence and death off screen or as silhouette and symbol (an empty chair, a stamp on a photograph).

## 4. Workflow (always in this order)

1. **Script**: if the person gave only a subject, write a chaptered script: a cold open on the adult in a dramatic moment →
   birth and childhood → the turning point → the chapters → the present day or the end → a closing line. For a real person,
   keep to what is known; say "the story goes" for legend. About 2.5 words a second. Put it in `film/script.json` under `lines`,
   **one sentence per line**, and choose a narrator that suits it (deep and unhurried: `pitch` a little under 1).
   `python3 -m storyforge pyfilm <name> voice` speaks it and prints when each line starts. Run it again after any change to the lines.
   Nobody can hear the result from the command line: say so.
2. **Character sheets**: define each character once in `film/cast.py` (skin, hair shape, outfit colours, a chibi and an adult
   variant) so they stay consistent. `python3 -m storyforge pyfilm <name> cast` writes `build/film/cast_sheet.png`. **Look at it
   with the Read tool** and fix it before animating.
3. **Shot list**: in `film/video.py`, `SHOTS` is a list of shots, each starting on a line or a word of the narration
   (`line(i)`, `word("lightning")`), never typed-in seconds. One shot per 3 to 6 second phrase, from the shot types above;
   chapter cards between acts; at least one map and one evidence-prop insert in a story with several chapters.
4. **Stills**: `python3 -m storyforge pyfilm <name> stills 3,8.5,14,...` (the middle of every shot) writes
   `build/film/stills.png`. **Look at it** before the full render. Fix outlines, overlaps, off-palette colours, text that is cut
   off. Say which stills you looked at.
5. **Sound**: `film/music.py` writes `music.wav`: a low, dark ambient bed that changes with the chapters, and small effects on
   fire, impacts, doors and thunder, at the same `line()` and `word()` times as the shots.
6. **Render**: `python3 -m storyforge pyfilm <name> render` draws every frame, mixes the voice over the bed and writes the video,
   its poster and its page. `--from 10 --to 20` renders only a part, silent, to check motion. Put `"poster": 12.5` in
   `script.json` to choose the second the story's card picture is taken from.
7. Reply with one line on what the story is and its chapters, and anything that did not work.

## 5. Quality checklist
- An outline on every shape; one shadow tone; every scene graded to its mood palette.
- No static shots; push-ins eased.
- Chapter cards between acts; a map and an evidence insert where the story has room for them.
- A title card right after the cold open: the film's name large, with a catchy one-line hook under it ("The Life of a Robot" /
  "from first stumble to first job"). The same title goes in `story.json`. The hook says only what the film shows.
- Characters consistent across shots; chibi for childhood, realistic-toon for adulthood.
- No copyrighted characters, logos or other creators' handles.

## 6. The engine

The drawing engine is this skill's `scripts/da2.py`; a story's code imports it with `from da2 import *`. **Read its docstring before
writing shots**: it lists everything (shots and cameras, grades, the pen for outlined shapes, `person` specs drawn as `chibi` or
`bust`, silhouettes and crowds, the sets, inserts, maps, chapter cards, effects) with the arguments each takes.

- `film/video.py` is one draw function per shot, `def s_name(img, t, T, D)`, and a list
  `SHOTS = [shot(0, s_open, cam="in", grade="tension"), shot(line(2), s_room, grade="warm", trans="dissolve", tag="A SMALL ROOM · LONG AGO"), ...]`
  ending with `run_shots(SHOTS, cast=sheet)`. Shot starts come from `line(i)` and `word("...")`, never typed-in seconds.
- `film/cast.py` defines each character once with `person(...)` (and `aged(...)` for the same person at another age) and a `sheet()`.
- `film/music.py` builds the sound bed with `scripts/bed.py` and writes `music.wav`.
- A new story starts from this skill's `starter/` (a four-line story that renders): change it rather than starting from nothing.
- Speed: a set that does not move is drawn once and reused (`@static`); draw only what moves in each frame. A frame must depend only
  on its time, because frames are drawn on all processor cores at once. The starter (27 seconds) renders in about 17 seconds.

`scripts/render_kit.py` is the one-shot demo this skill first came with, kept for reference.
