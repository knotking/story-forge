---
name: presentation
description: Template for a presentation, a slide deck played as one web page with nine switchable visual styles (clean corporate, dark keynote, bold poster, editorial magazine, hand-drawn sketchbook, blueprint, playful classroom, 3D immersive, minimal Japanese), seventeen slide layouts including charts drawn from data, video, quiz and poll, free text boxes, pictures, videos, shapes and animated SVG drawings anywhere on a slide, slide transitions, music and a narrator reading the notes, playing step by step or by itself, a presenter view with notes, timer and rehearsal times, a slide editor in the studio, templates, a brand kit, and export to PDF, PowerPoint, video and one file. Use when the person asks for a presentation, a slide deck, slides, a talk, a pitch deck or a keynote, or changes one.
makes: Presentation
---

# Presentation

A slide deck that plays in the browser. It lives in `stories/<name>/page/`:

| File | Holds |
|---|---|
| `deck.js` | **The words and structure.** `window.DECK = {...}`. For a normal request this is the only file to edit |
| `index.html`, `engine.js` | The viewer: layouts, charts, auto-fit, navigation, sound, presenter view, print |
| `deck.css`, `styles.css` | The structure of the slides, and the nine looks |
| `narration.js`, `say_*.mp3` | The narrator's recordings, written by `deck <name> narrate`. Never edit |
| media | pictures `.png .jpg .webp .gif .svg`, videos `.mp4 .webm`, sounds `.mp3 .wav .ogg .m4a`, beside them (no subfolders) |

The person also changes the deck themselves in the studio's slide editor (`/slides?story=<name>`): it rewrites `deck.js`
as plain JSON, so keep it strict JSON and expect it to have changed since you last read it. Read it again before every edit.
A request that begins "(The person is pointing at: slide 3 of 9 ...)" is about that slide (and that element, if one is named).

There is no film, script or `scene.py`. Never run the voices, stills or render commands; a deck has its own (`deck <name> ...`).
A new one: `python3 -m storyforge new <name> --kind presentation` (the studio does this for you), then replace the
whole of the starter `deck.js` and set `"title"` in `story.json` to match.

## Before writing

Find out, from the request or by asking (at most one short round of questions; if the request is clear enough, write
the draft and say what you assumed):

1. **Who is listening**, and what they already know.
2. **What they should do or remember** afterwards. Every slide has to serve this.
3. **How long** the talk is: about one slide a minute, and 5 to 15 slides is usual.
4. **What facts, figures, quotes and pictures** they have.

**From a document.** When the person attaches a report, notes, a PDF or a page of text and asks for a deck from it, open
it with Read first. Take the structure and every fact from it; say which sections you left out; never add a figure it
does not contain. A deck started from a library template arrives with `[square brackets]` where words go: keep its
order, layouts, animations and style, replace every bracket, and remove a slide you have nothing true to put on.

## Writing the slides

- **One idea per slide.** Two ideas are two slides.
- **The headline is a sentence that states the point** ("Support requests fell after the redesign"), not a topic
  ("Support requests"). Reading only the headlines should tell the story.
- **At most about 40 words on a slide** (the check warns past 60). Bullets: three or four, each under 10 words, the
  explanation in `detail` or in `notes`. Tables: at most 6 rows and 4 columns. What you would say aloud goes in `notes`.
- **Vary the layouts.** A deck that is all bullets is a document. Use a number, a process, a comparison, a chart,
  a picture where it says the thing better.
- **Facts only from the person or from a source you can cite.** Never invent a number, a quote, a name, a customer, a
  date or a logo. No chart without real data; put where it came from in `source`. A `quote` slide only with a real
  quote and who said it. If something is missing, leave the slide out and ask for it. Do not fill a gap with a plausible guess.
- Say only what is true of the subject: no "free", "secure", "instant" or "the first" unless the person says so and it holds.

## deck.js

Strict JSON after `window.DECK = ` (double quotes, no trailing commas), so one typing mistake does not blank the deck.

```js
window.DECK = {
  "title": "...",                 // the browser tab, and the footer if "footer" is empty
  "style": "corporate",           // keep this near the top, on its own line
  "footer": "", "author": "", "date": "",
  "build": false,                 // true: every slide reveals its items one at a time
  "transition": "fade",           // between slides: none, fade, slide, zoom, flip, cube, morph (absent: the style's own entrance)
  "autoplay": {"seconds": 6, "loop": false, "start": false},      // playing by itself
  "music": {"file": "music_calm.mp3", "volume": 0.22},            // under every slide; set by `deck <name> music <style>`
  "voice": {"engine": "piper", "voice": "en_GB-alan-medium", "stretch": 1.05, "pitch": 1.0},   // the narrator
  "minutes": 10,                  // the talk's length, for the rehearsal times in the presenter view
  "brand": {"accent": "#0a7d5a", "logo": "logo.png", "logoAt": "top-right", "font": "Georgia"},   // over any style; "bg" and "ink" only together
  "css": "",                      // extra CSS for this deck only (prefer this to editing styles.css)
  "slides": [ ... ]
};
```
(The comments are for this page; do not put them in `deck.js`.)

Every slide has a `"type"`, and may have `"title"`, `"kicker"` (a small line above the title), `"sub"`, `"notes"`
(speaker notes; `\n` for a new line; the narrator reads them, or `"say"` if given), `"source"`, `"build": true`,
`"anim"` (how its items come in: rise, fade, pop, left, zoom), `"transition"` (into this slide), `"seconds"` (how long it
stays when playing by itself), `"sound"` (a sound file as it comes on), `"music"` (its own, or `"none"`),
`"background"` (`{"image" or "video": file, "dim": 0 to 1}`: the style's colour is laid over it at `dim`, default 0.72,
so the words stay readable; or a colour) and `"elements"` (below). Text may use `**bold**` and `` `code` ``.

| type | Its own fields |
|---|---|
| `title` | `by`, `date` |
| `section` | `number` (else counted) |
| `bullets` | `items`: strings or `{"text", "detail"}`; more than four go in two columns |
| `columns` | `left`, `right` (or `columns`: 2 or 3 of them), each `{"heading", "text", "items", "verdict"}` |
| `compare` | `left`, `right` as above; `highlight`: `"left"` or `"right"` |
| `stat` | one big number: `value`, `label`; or `stats`: up to 4 of `{"value", "label"}`; `text` under them |
| `quote` | `text`, **`by` (required)**, `where` |
| `image` | `image`, `alt`, `caption`, `side` (`"left"`), `text`, `items`; or `images`: 2 to 4 of `{"src", "alt", "caption"}` |
| `timeline` | `events`: 3 to 6 of `{"when", "what", "detail"}` |
| `process` | `steps`: 3 to 5 of `{"name", "detail"}` |
| `table` | `head`: strings, `rows`: lists of strings (first cell is the row's name), `caption` |
| `chart` | `chart`: `"bar"`, `"line"` or `"donut"`; `labels`; `series`: `[{"name", "values": [numbers]}]`; `unit` (`"%"`, `"$"`, `"ms"`); `caption`. Bars: `highlight` (a label), `horizontal`. Line: `"zero": false` if the axis need not start at 0. Donut: `center`, `centerLabel` |
| `code` | `code`: a string or a list of lines, `language`, `caption` (about 14 lines of 60 characters at most) |
| `closing` | `items` (next steps), `cta` (the one thing to do), `text` |
| `video` | `video` (a file beside the deck), `caption`, `loop`, `muted`, `poster`, `from` (seconds). Playing by itself, the deck waits for it to end |
| `quiz` | the question is the `title`; `options`: 2 to 6 strings; **`answer`**: the right one's number from 0; `explain` (shown after a tap) |
| `poll` | the question is the `title`; `options`: 2 to 6 strings. Votes are counted on that screen by tap or number key; nothing is sent anywhere |

## Elements: things placed anywhere on a slide

`"elements"` is a list on any slide, drawn over its layout. Positions and sizes are **percentages of the slide**:
`"x"`, `"y"` (top-left corner), `"w"`, `"h"`; also `"rot"` (degrees), `"opacity"`, `"back": true` (behind the words),
`"id"` (a name: see morph). Keep them clear of the slide's own words, and look at the picture after placing one.

| kind | Fields |
|---|---|
| `text` | `text`, `size` (1 is body size), `color` (accent, ink, muted, c2 to c6, or `#hex`), `align`, `bold`, `display` |
| `image` | `src`, `alt`, `cover` (crop to fill), `round` |
| `video` | `src`, `autoplay`, `loop`, `muted`, `poster` |
| `art` | `art`: a ready-made animated drawing in the style's colours: rocket, gears, growth, check, bulb, orbit, wave, confetti, target, pulse, clock, people; `color` |
| `svg` | your own drawing: `"code"` (the SVG written into the deck, the usual way) or `"src"` (an .svg file); `color` (what `currentColor` is) |
| `shape` | `shape`: rect, round, circle, line, arrow, star, bubble; `fill`; `text` inside it |

Movement, on any element: `"anim"` (how it arrives: fade, rise, drop, left, right, zoom, pop, spin, flip, draw),
`"loop"` (what it keeps doing: float, pulse, sway, turn, blink), `"delay"` (seconds), `"step"` (it waits for that
click; steps come after the slide's own items), `"sound"` (a file, as it appears).

**An SVG animation made to order.** Write it as `"kind": "svg", "code": "<svg viewBox=...>...</svg>"`. Keep it small
(under about 4 KB), with a `viewBox` and no fixed width or height. Use `currentColor` and `var(--accent)`, `var(--ink)`,
`var(--c2)`... so it follows the style. It may carry its own `<style>` with `@keyframes`, or SMIL `<animate>`; scripts,
links and anything from the web are stripped. With `"anim": "draw"` every line is traced one after another, then the
fills come in: draw with strokes for that. Its last frame must be the finished drawing, because pictures, the PDF and
thumbnails show it without motion.

**Morph.** With `"transition": "morph"`, an element with the same `"id"` on two neighbouring slides glides from its old
place and size to its new one (the headline does too). Use it to grow a picture, move a marker along, or build a diagram.

Charts: bars compare amounts, a line shows change over time (at most 4 series), a donut shows parts of one whole
(at most 6 slices). One unit per chart. Never put two scales on one chart.

**Pictures, video and sound:** only ones the person gave or that this repository holds for the subject. Nothing is
downloaded from the web, and the deck never loads anything from it.

- `python3 -m storyforge deck <name> add <path> [--as short_name]` copies a picture, video or sound in (chat
  attachments are under `attachments/`); then name it in the deck. Give each picture an `alt`.
- `deck <name> clip <other story> [--from 4 --to 16] [--as name]` cuts a piece of a finished story's video (or of any
  video file) into the deck as `clip_<story>.mp4`.
- `deck <name> character <library id>` and `deck <name> scene <library id>` bring a library character or scene in as
  `char_<id>.png` / `scene_<id>.png`, to place as an `image` element (a picture, not a turning 3D model).

## Sound, and playing by itself

- **Narrator.** `deck <name> narrate` records the deck's `"voice"` (a Piper or Flite voice; never an online one)
  reading every slide's `notes` (or `say`), and writes `narration.js`. Write notes as sentences to be heard. Run it again
  after changing any notes or the voice; `deck <name> check` says when it is out of date.
- **Music.** `deck <name> music <style>` (music_box, calm, adventure, playful, lullaby, suspense, epic, sad, rap, party,
  fiesta, or `none`) makes a loop and sets `"music"`. The music drops while the narrator speaks.
- **Playing by itself** (the ▶ button, A, or `index.html?autoplay=1`): each slide stays for its narration, or its
  `"seconds"`, or `autoplay.seconds`; its steps are revealed on the way; `autoplay.loop` starts again at the end.
- You cannot hear any of it. Say so, and tell the person to play the deck with sound on.

## Styles

| id | Look |
|---|---|
| `corporate` | Clean corporate: white, a blue spine, quiet cards |
| `keynote` | Dark keynote: black stage, centred, very large |
| `poster` | Bold poster: huge condensed capitals, flat colour, thick black rules |
| `editorial` | Editorial magazine: warm paper, serif, headline in a column beside the story |
| `sketch` | Hand-drawn sketchbook: ruled paper, pen lettering, wobbly boxes, tape |
| `blueprint` | Blueprint: drafting grid, monospace, dashed boxes, title block |
| `classroom` | Playful classroom: bright round cards, big badges, bouncy |
| `immersive` | 3D immersive: floor to the horizon, floating cubes, slides that swing in |
| `minimal` | Minimal Japanese: washi paper, light mincho, wide margins, a vermilion seal |

The content does not change with the style. "Make it look like a magazine" means change `"style"` and nothing else:
edit that line, or run `python3 -m storyforge deck <name> style editorial`. The person can try styles themselves in the
viewer (S, or the palette button), which previews the current slide in every look and remembers the pick; in the
studio, "Make this the deck's default" writes it into `deck.js`. Pick a starting style that suits the audience.

For the person's own colours, lettering and logo use `"brand"`; for a small change of look use the deck's `"css"`.
Change `styles.css` or `engine.js` only for something neither can say (a new layout); `deck <name> upgrade` would
replace them, so say that you did.

## Check

1. `python3 -m storyforge deck <name> check` draws every slide in every style and reports text that does not fit,
   type shrunk a lot (say less or split the slide), missing pictures or attributions, chart labels that collide,
   errors and any attempt to load from the web. Fix every PROBLEM and think about every note. It also writes the
   card picture, `page/poster.jpg`.
2. `python3 -m storyforge deck <name> pictures` (add `--style <id>` or `--style all`) and **look at**
   `stories/<name>/build/deck/pictures/<style>/sheet.png` with the Read tool: reading order, balance, charts,
   pictures. The check cannot judge these. Look at the deck's own style, and at others if you changed layout or CSS.
3. Report what the deck says, which style it is in, what you looked at, and which facts the person still needs to
   confirm or supply.

## Presenting and exporting (tell the person)

- In the studio a deck opens in the slide editor: slides down the left, the slide in the middle (click words to change
  them, drag things), notes under it, and the chat, the slide's fields and the deck's settings on the right. The toolbar
  adds slides, text, pictures, video, animations and shapes, sets style, transition, sound and brand, and exports.
- Viewer keys: arrows, space, click or swipe move; A plays by itself; M sound; G all slides; S styles; F full screen;
  P the presenter view (notes, next slide, timer, and with `"minutes"` set the time on each slide against its share);
  D a pen, C clears it; L a laser pointer; B a black screen; `?` lists them.
- `python3 -m storyforge deck <name> pdf | pptx [--pictures] | video | single`, all into `stories/<name>/build/deck/`:
  a PDF with one slide a page; a PowerPoint file (editable words, tables, charts and pictures in a plain version of the
  style, or with `--pictures` every slide as one exact picture; animations and sound do not carry over, and it has not
  been opened in PowerPoint here); an MP4 of the deck playing by itself with narrator and music (run `narrate` first;
  it takes as long as the deck plays; the sound of videos on slides is not in it); one `.html` file with everything
  inside, to send.
- Templates: `python3 -m storyforge templates` lists the library's (`library/templates/`);
  `deck <name> template-use <id>` starts a deck from one, `deck <name> template-save "<name>"` keeps a deck as one.
- Brand: `"brand"` in `deck.js`, or `deck <name> brand` to put the person's saved kit (`library/brand/`) on it.
- Fonts are the computer's own, so a deck can look a little different on another machine.
