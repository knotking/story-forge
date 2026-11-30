---
name: story-book
description: Template for a story book, an interactive 3D web page the reader steers, taps and takes part in, with narration, things to discover and a quiz. Use when the person asks for a story book, an interactive story, something to play or explore, or changes one.
---

A **story book** is played, not watched. It lives in `stories/<name>/page/` as one self-contained web page,
`index.html` (plus any `.js`, pictures or sounds it uses). The studio shows that page exactly as it is. There
is no `scene.py`, no script file and nothing to render, so never run the voices, stills or render commands; `story.json` holds only the title and `"kind": "book"`.

When changing a book that already exists, make small exact edits and keep everything else as it is.

**Start from the template.** `python3 -m storyforge new <name> --book` copies `storyforge/template_book/index.html`
into `stories/<name>/page/`. (When the studio made the story, the template is already there.) The template is a
working book: a start card, stops you walk between, words read aloud, things to tap, and a quiz.

1. **Write the story into `STORY`** at the top of the page's script: the title and intro, the sky, ground and
   path colours, one entry in `pages` per stop (`name`, the words in `say`, and the `things` standing there), and
   the `quiz`. Four to eight stops, one or two sentences each, is a good book. Give most things a `name` and a
   `fact` so there is something to discover by tapping.
2. **Build what `STORY` cannot say in code.** The template only knows balls, boxes, cones and tubes. For a
   character or an animal, write a small builder function that groups several of those shapes (head, body, legs,
   eyes), in flat bright colours, and place it at the stop. Keep one look across the whole book.
3. **Make the reader take part.** At least: drag to look around, tap things to hear about them, and a quiz at
   the end. Better when the story fits: a character who walks the path between stops, choices that change what
   happens, things to collect or count, sounds made in the page with WebAudio.
4. **Look at it.** Run `python3 -m storyforge look <name> --press "#bStart"` and open the picture it names. Add
   more buttons to `--press` (for example `"#bStart,#bNext,#bNext"`) to see later stops and the quiz, and
   `--out stop3.png` to keep several pictures. It also lists the page's errors: fix every one. Look at every stop.
5. Say what the book is, what the reader can do in it, and anything you could not check. Nothing in the check
   plays sound, so say that voices and sounds were not heard.

Rules for the page:
- One page that works by itself: no build step, no server calls, no sign-in. Load three.js r128 from cdnjs as
  the template does; no other libraries unless the person asks.
- Words are read with the browser's own voice (`speechSynthesis`) and are always shown on screen too.
- Buttons at least 44 pixels tall, readable text, works on a phone held upright, and honours
  `prefers-reduced-motion`.
- Show a plain message if 3D graphics cannot start.
- Keep ids the template uses (`bStart`, `bNext`, `bBack`) so the check above keeps working.

Good finished examples to learn from: `stories/walk_zoo_baby_zooyan/page` (a walk with animals, songs and
quizzes), `stories/inner_swim/page` (a first-person journey with stops) and
`stories/asana_sunrise_yoga_guide/page` (a posable figure with a spoken guide). Read them for ideas; do not edit
them unless asked.

What a story book cannot do: it is not a video file to post. If they ask for that, it is a film: use the
`film-story` skill instead.
