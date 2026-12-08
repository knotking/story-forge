---
name: pixel-story-video
description: Template for a pixel story, a narrated retro pixel-art story video (side-scroller look, pop-in grassy label tags, big outlined captions, speech bubbles, chiptune music), all drawn in code. Use when the person asks for a pixel story, a pixel-art explainer, a history story or a self-improvement video in this style, asks to design characters for one, or changes one.
makes: Pixel story
draws: python
---

# Pixel story

A narrated 2D pixel-art video drawn entirely in Python (Pillow + numpy), with no AI image or video generators.
Look: a 384×216 pixel canvas shown at 1920×1080 with hard pixel edges, 30 frames a second. Banded dithered skies, puffy
clouds, outlined chunky sprites, pop-in labels with a grass top (`tag`), big yellow outlined captions (`caption`), speech
bubbles, obstacles and feelings turned into little creatures, a chiptune soundtrack under the narration.

A pixel story lives in `stories/<name>/`. Its own code is in `film/`; the studio plays `page/` (a player, `film.mp4`,
`poster.jpg`), which `render` builds. **Never edit `page/` by hand.** `storyforge/pyfilm.py` explains the mechanics.

| File | Holds |
|---|---|
| `film/script.json` | The narration: the voice, and `lines`, one sentence per line, exactly as spoken |
| `film/cast.py` | This story's characters and props, and `sheet()`, its character sheet |
| `film/video.py` | The scenes. Ends with `run_video(SCENES, cast=sheet)` |
| `film/music.py` | The soundtrack: writes `music.wav` |

The engine is in this skill's `scripts/` (`engine.py`, `audio.py`) and is already importable from the story's code, as is
`sfkit` (timing: `line`, `word`, `after`, `DUR`). Read `scripts/engine.py` before writing scenes. `stories/the_wooden_horse` and
`stories/the_two_minute_rule` are the models; `examples/` holds three longer videos to read for scene craft.

## Workflow (always in this order)

### 1. The script, then the voice
- Write the story as narration first: a hook in the first line, short spoken sentences, one idea each, a clear ending.
  The voices here speak fast, about 4 words a second, so the film's length comes from the words plus the pauses: `gap` (the pause
  after every line) and a longer `"gap"` on a line that needs a beat of pictures after it. Give each pause something to watch.
  `voice` prints the real times: check the length there. If the person gave a script, use it word for word.
- Put it in `film/script.json` under `lines`, **one sentence per line**. Choose a voice that suits it (`python3 -m storyforge
  doctor` lists them; `stretch` above 1 is slower, `pitch` above 1 is higher). A line can be `{"text": ..., "gap": 0.9}` for a
  longer pause after it, or carry `"file": "sounds/x.wav"` to use the person's own recording.
- `python3 -m storyforge pyfilm <name> voice` speaks it and prints when each line starts. Run it again after any change to the lines.
  Nobody can hear the result from the command line: say so.

### 2. Character design before animating
- List every character, creature and prop the script needs.
- Write `film/cast.py`. Start from the closest library in this skill's `casts/` and copy what you need into it:
  - `troy_greeks_trojans.py`: ancient soldiers, citizens, wooden horse, ship, city wall and gate
  - `mongols_khwarazm.py`: a parametric `person()` (robe, hat: mongol/turban/crown/spike/boqta/braids, beard, child, gear:
    bow/sword/scimitar/scroll/basket/collar), horse, rider, camel, ger, walled city, throne
  - `modern_self_improvement.py`: a modern `you()` in hoodie/pajamas/running outfits with moods, feeling-creatures (task note,
    guilt, embarrassment, argument, excuse imp), bed, alarm, phone, laptop, car, sink, shoes, envelope
- Every character is `fn(d, x, y, pose="idle", frame=0)` with **feet at (x, y)**, about 28 px tall, a 1-px dark outline `K`.
  Give each one idle, walk (2 frames) and one action pose. Use a distinct colour family per side or faction.
- Characters are always **original designs**. Real historical people are fine; copyrighted characters are not (make an
  original stand-in). A character from the library (`"characters"` in `story.json`) is drawn fresh in this style from its
  description and pictures.
- `python3 -m storyforge pyfilm <name> cast` writes `build/film/cast_sheet.png`. **Look at it with the Read tool.** Fix overlaps,
  clipping and anything unreadable at this size before going on. If the person asked only for characters, stop here and show it.

### 3. Scenes
- One scene per one to three lines (a new picture every 4 to 8 seconds: 90 seconds is about 14 scenes).
- In `film/video.py`, each scene is `def s_name(img, t, T)`: `t` is seconds into the scene, `T` seconds into the film.
  `SCENES = [(0.0, s_open), (line(2), s_next), ...]`: **scene starts come from `line(i)`**, never typed-in seconds, so the
  film follows the script when the words change.
- Scene recipe: background (sky, room, map, parchment) → props (`put_prop`) → characters (`put`; `s=2` for close-ups,
  `flip=True` to face left, `rot=90` for lying or fallen, `tint=(k, (r, g, b))` for night or silhouette) → overlays.
- **Labels fire on the word**: `tag(d, x, y, "SILVER", "done", after(T, word("silver")))`. `word(w, nth)` is when the narration
  says it (an estimate, good to a fifth of a second); it raises an error naming the word if the script never says it. A hyphenated
  word is looked up without its hyphen: `word("twominute")`. Name every cue time once (a small `film/cues.py` that both `video.py`
  and `music.py` import, as in `stories/the_two_minute_rule`) so pictures and sound cannot drift apart.
  Tag kinds: `done` (green check), `lock` (padlock), `bad` (red warning), `plain`, `night`.
  Captions are 1 to 5 words: `caption(d, "GONE.", after(T, word("gone")), y=12)`; red `(255, 90, 80)` for danger, green
  `(140, 230, 120)` for wins.
- Keep everything moving: walk cycles `int(T * 6) % 2`, camera pans (`camx = t * speed`), bobbing creatures, counters that tick
  up, things that fill or fade. A scene where nothing moves for two seconds is a mistake. `put` takes whole-number sizes; `put_prop`
  also takes fractions.
- Keep violence non-graphic (a red flash, a figure falls or fades). Every frame must depend only on `t` and `T` (no state kept
  between frames), because frames are drawn on all processor cores at once.

### 4. Stills
- `python3 -m storyforge pyfilm <name> stills 4,12.5,20,...` (one time inside every scene, a second or two after a label fires)
  writes `build/film/stills.png`. **Look at it.** Fix: text over text or over characters, things off screen, clipped signs,
  characters floating or standing in water, dark scenes nobody can read. Check again until it is clean. Say which stills you looked at.

### 5. Sound and the film
- `film/music.py` builds the soundtrack with `Track` from `audio.py`: one `loop()` per mood section (calm, tense, festive, heavy,
  hopeful), `pop()` on every label time, `thud()` on impacts, extra `tone()`/`noise()` effects where the story needs them.
  Use the same `line()` and `word()` times as the scenes.
- `python3 -m storyforge pyfilm <name> render` draws every frame, runs `music.py`, mixes the voice over the music and writes the
  video, its poster and its page. About 15 seconds for each minute of film. Stills cannot prove a film renders: read the render's output. `--from 10 --to 20` renders only a part, silent, to check motion.
- Put `"poster": 12.5` in `script.json` to choose the second the story's card picture is taken from.
- Reply with one line on what the story is and the scenes in it, and anything that did not work.

## Options
- **Every video opens with a catchy title on screen**: a short name with a one-line hook, shown large in the first seconds, and the
  same title in `story.json`. The hook says only what the film shows. Look at a still of it.
- A different length is a different script: the pictures follow the lines.
- If the script ends mid-thought, fade out on the last beat and offer a part 2 with the same cast.
