---
name: trailer
description: Template for a trailer, a fast 30 to 60 second showreel or advert video cut from real footage of finished stories (or of anything the person supplies) with big moving type over and between the shots (slams, pops, wipes, colour-bar labels, a counter, split screens and tile walls, whip and zoom cuts on a beat grid, film grain, a driving beat with risers and hits, a short voice-over), all put together in code. Use when the person asks for a trailer, a teaser, a promo, an advert, a showreel, a sizzle reel or a kinetic-type video, or changes one.
makes: Trailer
draws: python
---

# Trailer

A short, fast video that sells one thing: a film, a set of films, a product, an event. It is cut from **real footage** (short pieces
of videos that already exist, pulled into frame folders) with bold moving type, on a beat. Everything is assembled in Python (Pillow +
numpy); nothing is made by an AI image or video generator. Look: full-frame footage nudged on each beat, hard cuts and whip, zoom, flash
and wipe cuts, heavy capitals that slam, pop, slide or wipe in, labels on slanted coral bars, slanted split screens, a wall of tiles, a
counter, darker corners over everything so footage from different sources sits together (and film grain if asked for:
`run_trailer(cards, grain=3)`; it makes the file many times bigger, so it is off by default).

A trailer lives in `stories/<name>/`. Its own code is in `film/`; the studio plays `page/` (a player, `film.mp4`, `poster.jpg`), which
`render` builds. **Never edit `page/` by hand.** `storyforge/pyfilm.py` explains the mechanics.

| File | Holds |
|---|---|
| `film/script.json` | The voice-over: the voice, and `lines`, one short sentence per line, exactly as spoken |
| `film/clips.py` | The footage table: name, source video, start second, length, crop. Running it pulls the frames into `build/clips/` |
| `film/cues.py` | The beat grid and every named time, taken from the narration and moved onto the beat. Pictures and sound both import it |
| `film/video.py` | The cards. Ends with `run_trailer([...])` |
| `film/music.py` | The soundtrack: writes `music.wav` (never call this file `audio.py`: it would hide the engine's module) |

The engine is in this skill's `scripts/` and is importable from the story's code, as is `sfkit` (`line`, `word`, `after`, `DUR`):
`trailer.py` (time, footage, cuts, layout, type, finish, the runner: **read its docstring before writing cards**), `footage.py`
(`extract`, the clip puller) and `audio.py` (`Track`: drums, bass, stabs, `riser`, `hit`, `whoosh`, `tick`, `pop`, `groove`).
`stories/story_forge_trailer` is the model.

## What makes a trailer work

- **The hook is in the first two seconds.** The best picture and a line of type are on screen from frame one. No logo first, no fade up.
- **One idea per card.** A card is one picture and at most five big words. If it needs a comma, it is two cards.
- **Cut on the beat.** Every cut, every label and every hit in the music is a time on one `Beats` grid. Vary the pace: a burst of
  quarter-second shots, then a shot held for two bars, then a run of one-bar shots. The same length ten times in a row is a slideshow.
- **Real footage is the proof.** Show the actual thing, moving. A still gets a slow push (`kenburns`). Never mock up a screen or a result
  that does not exist.
- **It must work with the sound off.** The key words of every spoken line are burned in as type. The voice-over is short and confident,
  about 3 words a second; the pictures carry the rest.
- **Truthful claims only.** Say only what is true of the thing and can be checked (ask the person, or read its README). No invented
  numbers, awards, reviews, quotes or testimonials, no comparisons with named products, no "free", "open source" or "one click" unless
  the person says so. Do not show other companies' characters, brands or logos, or a real person's name or face without their say-so.
- **End card.** The name, big; one line that says what it is; one line that says what to do next. Hold it for at least two seconds.

## Workflow (always in this order)

### 1. The script, then the voice
- Write the cards first as a list: what is seen, the type on screen, the words spoken (if any). 40 to 60 seconds is 12 to 20 cards.
- Put the spoken lines in `film/script.json`, **one short sentence per line**; a line can be `{"text": ..., "gap": 6.5}` to leave a
  stretch for a montage that plays on music alone. Pick a lively voice (`python3 -m storyforge doctor` lists them); `stretch` a little
  under 1 is quicker.
- `python3 -m storyforge pyfilm <name> voice` speaks it and prints when each line starts. Run it again after any change to the lines.
  Nobody can hear the result from the command line: say so.

### 2. The footage
- Find the videos (finished stories: `stories/<name>/page/film.mp4`, `stories/<name>/build/*.mp4`, `showcase/*.mp4`; or what the
  person attached). Make a contact sheet of each (one frame every few seconds) and **look at it**; then look at single frames around the
  moments you like. Choose the most striking 1 to 3 seconds: a face, a movement, strong colour. Never a frame in the middle of a
  transition, and never one with a burned-in caption cut in half: crop the caption away or pick another moment.
- List them in `film/clips.py` as `name: (source, start second, length[, crop])` and run
  `uv run --no-project --with imageio-ffmpeg python stories/<name>/film/clips.py` (add names to redo only those). The crop is
  `(x0, y0, x1, y1)` in fractions of the picture; keep it 16:9. `need(CLIPS)` at the top of `video.py` makes every command stop with
  that instruction if the clips have not been pulled.
- Stills (posters, portraits) need no pulling: `picture("stories/x/page/poster.jpg")`.

### 3. The beat grid and the cues
- `film/cues.py`: `B = Beats(128)` and one named time per card and per label. Take each from the narration (`line(i)`, `word("w")`)
  and move it onto the grid: `B.snap(line(3))` (nearest beat), `B.next(line_end(2))` (the next beat after), `B.split(a, b, 8)` (eight
  equal shots between two times). **Never type in seconds**: the trailer then follows the script when the words change.
- `word()` raises an error naming the word if the script never says it. Word times are estimates, good to a fifth of a second: a
  label may be snapped to the half beat (`B.snap(t, 2)`).

### 4. The cards
- In `film/video.py`, each card is `def c_name(t, T, D)` returning a 1920x1080 picture: `t` seconds into the card, `T` into the film,
  `D` the card's length. `run_trailer([card(START, c_name, "whip"), ...])`; a card's cut (`whip`, `whip_back`, `zoom`, `flash`, `wipe`,
  `push`, or none for a hard cut) says how it arrives.
- Card recipe: footage (`cover(clip("robot", t), zoom=B.punch(T))`) → something to carry the type if the footage is busy (`band`,
  `shade`) → type. Times inside a card are `after(t, CUE - START, speed)`: 0 before the cue, 1 a moment after.
- Type: `slam` for the line that matters, `pop` for labels and numbers, `wipe_in` and `slide` for second lines, `slab` and `lower_third`
  to name what is on screen, `counter` for a number counting up, `typed` for a line being typed. Sizes: 150 to 260 for the main line,
  60 to 110 for a second line, nothing under 36. Keep type off the subject and at least 70 pixels inside every edge.
- Several things at once: `split` (slanted panels), `grid` (a wall of tiles, returns each cell's box for labels), `framed` + `put`.
- Every card depends only on `t` and `T` (no state kept between frames): frames are drawn on all processor cores at once.

### 5. Stills
- `python3 -m storyforge pyfilm <name> stills 0.4,1.2,3,...` (one time just after each cut, one once the type has landed) writes
  `build/film/stills.png`. **Look at it.** Check: each card readable in under a second; type never over a face or the subject, never
  off the edge, never on top of a source caption; each label matches the footage under it; no half-cut source captions; the hook is
  there at 0.3 s; the end card holds. Fix and look again.

### 6. Sound
- `film/music.py`: `tr = Track(DUR)`, then one `tr.groove(B, a, b, drums=..., bass=[...], stab=[...])` per section (sparse under the
  opening lines, the full beat under the montage, thinner again under the closing lines), a `riser` into every big cut, a `hit` on it,
  a `whoosh` on whip cuts, `tick` or `pop` on labels and counters, a `pad` under the end card. Take every time from `cues.py`.
- Keep the music out of the voice's way: thin the beat while a line is spoken. story-forge mixes voice and music by itself.

### 7. Render and check
- `python3 -m storyforge pyfilm <name> render` draws every frame and writes `page/film.mp4`, `page/poster.jpg` and the player
  (about a minute; run it in the background). `"poster": 12.5` in `script.json` picks the poster's second. `--from 10 --to 20` renders
  a silent part to `build/film/video.mp4`.
- Look at the poster and at stills again. Say plainly that nobody has heard the sound: describe what the beat and the voice are meant
  to do, so the person can judge by ear.
