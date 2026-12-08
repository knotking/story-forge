---
name: whiteboard-story
description: Template for a whiteboard story, a narrated explainer video in which a marker drawing draws itself on a white board in step with the narrator's words (wobbly black marker lines, a red and a blue marker, yellow highlighter, handwriting that writes itself, arrows, boxes, stick figures, icons and small charts, a hand holding the marker, eraser wipes), all drawn in code. Use when the person asks for a whiteboard video, a whiteboard animation, a hand-drawn or sketched explainer, a "draw my life" style video, or changes one.
makes: Whiteboard
draws: python
---

# Whiteboard story

A narrated explainer in which a marker drawing draws itself on a white board, in step with the narrator's words. Every frame
is drawn in Python (Pillow + numpy), with no AI image or video generators and no font file.

Look: an off-white board with a faint grain, 1920×1080, 30 frames a second. Black marker lines that wobble a little and vary
in width, revealed from their start to their end with a hand holding the marker at the leading point. A red, a blue, a green
and an orange marker for accents; highlighter swipes (yellow, pale blue, pink, green) that sit behind the ink. Handwriting
that writes itself stroke by stroke, arrows that grow, boxes, rings and underlines round key ideas, stick-plus people, a
robot, icons, small charts. A full board is wiped by an eraser, or the camera slides to a fresh one. It should look like a
skilled person sketching while they talk, never like clip art fading in.

A whiteboard story lives in `stories/<name>/`. Its own code is in `film/`; the studio plays `page/` (a player, `film.mp4`,
`poster.jpg`), which `render` builds. **Never edit `page/` by hand.** `storyforge/pyfilm.py` explains the mechanics.

| File | Holds |
|---|---|
| `film/script.json` | The narration: the voice, and `lines`, one sentence per line, exactly as spoken |
| `film/cast.py` | This story's own pictures, and `sheet()`, the sheet of every picture the film uses |
| `film/video.py` | The boards. Ends with `run_film(BOARDS, cast=sheet)` |
| `film/music.py` | The soundtrack: writes `music.wav` (never name it `audio.py`: that is the engine's module) |

The engine is in this skill's `scripts/` and is already importable from the story's code, as is `sfkit` (timing: `line`,
`word`, `DUR`). **Read the top of `scripts/wb.py` and of `scripts/icons.py` before drawing.** `stories/how_a_robot_learns_to_walk`
is the model: eight boards, 100 seconds.

| Module | Gives |
|---|---|
| `wb.py` | `Board` and its drawing calls, the colours, `run_film`, `icon_sheet`, `drawing_spans`, `wipe_times`, `slide_times`, `problems` |
| `icons.py` | Forty ready pictures (`ICONS`): bulb, gear, clock, brain, monitor, book, dice, target, trophy, sun, tree, stairs ..., a `person` with poses and moods, a `robot` with poses |
| `hand.py` | The handwriting: every letter as pen strokes (`GLYPHS`). Add a `g(...)` line for a character it lacks |
| `audio.py` | `Track`: `bed` (plucked chords, bass, shaker), `scribble`, `swish`, `ding`, `pop`, `tada`, `thud`, `boing`, `sad` |

## How a board works

```python
b = Board()                                                    # the first board starts at second 0
t = b.text("How a kite flies", (960, 160), 92, align="c", at=line(0) + .1, dur=1.4)
b.underline(t, color=RED, dur=.25)                             # no `at`: it follows straight on
b.put(icons.person, (400, 600), 380, at=word("child"), dur=1.2, pose="point")
b.arrow((620, 520), (1000, 380), color=BLUE, bend=.2, at=word("wind"), dur=.5)
b2 = Board(start=b.wipe(at=line(3) - .95))                     # an eraser sweep in the pause; the next board starts when it ends
b3 = Board(start=line(6) - .72, enter="slide")                 # or the camera slides to a fresh board (0.7 s)
```

- Coordinates are pixels on the 1920×1080 board, x right, y down. `text` takes the left end of the baseline (`align="c"` its
  middle); capitals are 0.7 × the size tall. `put(fn, (x, y), size)` draws a picture `size` pixels across centred on (x, y);
  a person's or the robot's feet are at about `y + 0.46 * size`.
- Every call takes `at=` (when it starts) and `dur=` (how long the marker takes), and returns a Ref with its box
  (`x0 y0 x1 y1 cx cy`), its times (`t0 t1`) and `left right top bottom` points to hang arrows on. Pass a Ref (or a box) to
  `underline`, `box`, `ring`, `highlight`, `cross`, `strike`, `shade`.
- **There is one hand.** Write each board in the order it is drawn. A call with `at=` waits for its word; a call without
  follows the one before. If the hand is still busy at `at`, the drawing waits and the check line says how late it is.
- Drawing calls: `line path curve rect rrect circle ellipse arc dot dashed zigzag arrow hatch`, `text`, `bubble brace`,
  `axes plot bars`. `with b.group(at, dur):` makes several calls one drawing; `with b.at((x, y), scale, rot, flip):` draws in
  a moved, scaled, turned frame (how `cast.py` puts a small robot on a screen or lays one flat).
- A picture is `def fn(b, **options)` drawing in a box 100 units across centred on (0, 0) with those same calls and no `at`.
  Copy the nearest one in `icons.py` into `film/cast.py` and change it. Angles: 0 right, 90 down, 180 left, 270 up.

## Workflow (always in this order)

### 1. The script, then the voice
- Write the explanation as narration first: a hook in the first line, short spoken sentences, one idea each, facts right, a
  clear last line. Check every fact; a whiteboard video is believed. If the person gave a script, use it word for word.
- Plan the boards while writing: 6 to 9 boards for 90 seconds, two or three lines each, and **something to draw for every
  phrase**. If a sentence gives nothing to draw, rewrite it.
- The Piper voices speak about three words a second here (count on 2.8, not 4): 210 words is about 100 seconds with pauses.
  `gap` is the pause after every line; give the last line of each board a longer one (`{"text": ..., "gap": 1.3}`) so the
  finished board rests for a moment and the eraser has time.
- `python3 -m storyforge pyfilm <name> voice` speaks it and prints when each line starts. Run it again after any change to
  the lines. Nobody can hear the result from the command line: say so.

### 2. The pictures
- List what each board needs. Take what `icons.py` has; write the story's own in `film/cast.py` (the model's `fallen`,
  `broken`, `network`, `sim_world` show how, and how to reuse `icons.robot` inside them).
- Pictures are always original drawings. A character from the library (`"characters"` in `story.json`) is drawn fresh in this
  style, as a few marker strokes, from its description.
- `python3 -m storyforge pyfilm <name> cast` writes `build/film/cast_sheet.png`. **Look at it with the Read tool.** Fix what
  is unreadable at that size before going on.

### 3. The boards
- In `film/video.py`, one `Board` per two or three lines. Lay each out on paper first: a title or key word, two to five
  pictures of 200 to 500 pixels, labels of size 50 to 70, a conclusion in a colour. Keep 80 pixels clear at every edge and
  leave white space; a crowded board is the commonest fault.
- **Things are drawn on the word that names them**: `at=word("reward")`, or a little before so the drawing is finishing as the
  word lands (`word("robot", 0, 4) - .2` is the first "robot" in line 4). `word` raises an error naming the word if the script
  never says it; a hyphenated word is looked up without its hyphen. Word times are estimates, good to a fifth of a second.
  Never type in seconds.
- Speeds that look like a person drawing: a label 0.4 to 0.9 s, a title 1.2 to 1.6 s, an icon 0.7 to 1.2 s, the robot or a
  person 0.5 (small) to 1.5 s (large), an arrow 0.2 to 0.5 s, an underline or highlight 0.2 to 0.35 s. The hand should be
  busy for most of every line; add a small extra (a ground line, a label, a tick) to a silent stretch.
- Colour means something: black for the drawing, one accent for the idea being named (red for the key word and for what goes
  wrong, blue for mechanism and labels, green for what goes right), yellow highlighter for the one phrase to remember on a board.
- End a board with `b.wipe(at=line(n) - .95)` (the next board is `Board(start=` that `)`) or start the next with
  `Board(start=line(n) - .72, enter="slide")`. Mix the two. The first drawing on a board that slides in needs no `at`.
- Every frame depends only on its time (frames are drawn on all processor cores at once): do not keep state between frames
  or use unseeded random numbers. The board's own `b.rng` and the stroke wobble are seeded.

### 4. Stills
- `python3 -m storyforge pyfilm <name> stills 4.4,8.7,16.5,...` writes `build/film/stills.png`. Take one just before every
  board ends (is the whole board clean?) and several **in the middle of strokes** (does it look like drawing; is the hand
  where the line ends?). **Look at them.**
- Read the `check:` lines it prints: a drawing that starts late because the hand is busy, one that is not finished when its
  board goes, one that reaches off the board. Fix them all.
- Fix: writing over a drawing, labels touching, things cut off at an edge, a picture too small to read, a board that is
  still empty a second after its line starts, a board that is wiped the moment it is finished. Check again until clean. Say
  which stills you looked at.

### 5. Sound and the film
- `film/music.py` builds the soundtrack with `Track` from `audio.py`: a `bed()` per part of the story ("easy", "bright" for
  momentum, "sparse" for a problem), `scribble()` under every span from `drawing_spans(BOARDS)`, `swish()` on `wipe_times`
  and `slide_times`, and a few accents on word times (`ding` on the key idea, `thud` on a fall, `tada` at the end). It
  imports `BOARDS` from `video.py`, so sound and drawing cannot drift apart. Keep it light: it sits under a voice.
- `python3 -m storyforge pyfilm <name> render` draws every frame, runs `music.py`, mixes the voice over it and writes the
  video, its poster and its page. About 30 seconds for a 100-second film (finished strokes are kept from frame to frame).
  Stills cannot prove a film renders: read the render's output. `--from 10 --to 20` renders a part, silent, to check motion.
- Put `"poster": 8.7` in `script.json` to choose the second the story's card picture is taken from: a nearly finished board, before the eraser comes in. Look at `page/poster.jpg` after the render.
- Reply with one line on what the story explains and the boards in it, and anything that did not work.

## Options and pitfalls
- **Every video opens with a catchy title on screen**: a short name with a one-line hook, shown large in the first seconds (the first board writes it), and the
  same title in `story.json`. The hook says only what the film shows. Look at a still of it.
- `run_film(BOARDS, cast=sheet, hand="marker")` shows the marker without the hand; `hand="none"` shows neither.
- `Board(seed=n)` changes the wobble; give each board its own. `Board(width=6)` is a fatter marker, `speed` the pixels a second
  of a drawing with no `dur`.
- The handwriting has Latin letters, figures and common marks (`→ ← ✓ ✗ × ≠` too). Other characters are skipped: add them to
  `hand.py`, or keep labels to what it has. Narration in another language still works; only the labels are limited.
- A highlighter goes on **after** the writing it marks (it multiplies, so the ink stays dark). `shade` colours a box in.
- A picture drawn very small gets a finer line by itself; do not go under about 100 pixels for a robot or a person.
- A different length is a different script: the pictures follow the lines.
