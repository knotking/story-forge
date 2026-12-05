---
name: presentation
description: Template for a presentation, a slide deck played as one web page with nine switchable visual styles (clean corporate, dark keynote, bold poster, editorial magazine, hand-drawn sketchbook, blueprint, playful classroom, 3D immersive, minimal Japanese), fourteen slide layouts including bar, line and donut charts drawn from data, step-by-step reveals, a presenter view with notes and timer, full screen and PDF export. Use when the person asks for a presentation, a slide deck, slides, a talk, a pitch deck or a keynote, or changes one.
makes: Presentation
---

# Presentation

A slide deck that plays in the browser. It lives in `stories/<name>/page/`:

| File | Holds |
|---|---|
| `deck.js` | **The words and structure.** `window.DECK = {...}`. For a normal request this is the only file to edit |
| `index.html`, `engine.js` | The viewer: layouts, charts, auto-fit, navigation, presenter view, print |
| `deck.css`, `styles.css` | The structure of the slides, and the nine looks |
| pictures | `.png .jpg .webp .gif .svg` files beside them (no subfolders) |

There is no film, script or `scene.py`, and nothing to render. Never run the voices, stills or render commands.
A new one: `python3 -m storyforge new <name> --kind presentation` (the studio does this for you), then replace the
whole of the starter `deck.js` and set `"title"` in `story.json` to match.

## Before writing

Find out, from the request or by asking (at most one short round of questions; if the request is clear enough, write
the draft and say what you assumed):

1. **Who is listening**, and what they already know.
2. **What they should do or remember** afterwards. Every slide has to serve this.
3. **How long** the talk is: about one slide a minute, and 5 to 15 slides is usual.
4. **What facts, figures, quotes and pictures** they have.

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
  "slides": [ ... ]
};
```
(The comments are for this page; do not put them in `deck.js`.)

Every slide has a `"type"`, and may have `"title"`, `"kicker"` (a small line above the title), `"sub"`, `"notes"`
(speaker notes; `\n` for a new line), `"source"`, and `"build": true`. Text may use `**bold**` and `` `code` ``.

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

Charts: bars compare amounts, a line shows change over time (at most 4 series), a donut shows parts of one whole
(at most 6 slices). One unit per chart. Never put two scales on one chart.

**Pictures:** only ones the person gave or that this repository holds for the subject. Nothing is downloaded from the
web, and the deck never loads anything from it. Copy a file in with
`python3 -m storyforge deck <name> add <path> [--as short_name]` (chat attachments are under `attachments/`), then
name it in `image` or `images`. Pictures are always shown whole, never cropped. Give each an `alt`.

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

Change `styles.css` or `engine.js` only when the person asks for something no field can say (their brand colours, a
new layout). Keep it to that deck, keep every style working, and check them all.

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

- Arrows, space, click or swipe move; G shows all slides; S the styles; F full screen; P the presenter view with
  notes, the next slide and a timer (a second window, or the same one if the browser will not open another).
- PDF: the printer button in the viewer ("Save as PDF"), or `python3 -m storyforge deck <name> pdf [--style <id>]`,
  which writes `stories/<name>/build/deck/<name>-<style>.pdf`, one slide per landscape page.
- There is no PowerPoint (.pptx) export, and no narrated video. Say so if asked.
- Fonts are the computer's own, so a deck can look a little different on another machine.
