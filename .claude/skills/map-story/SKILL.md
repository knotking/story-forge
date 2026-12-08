---
name: map-story
description: Template for a map story, a narrated vertical map-explainer video in the style of geography shorts (a dark world map with real borders, a camera that flies and zooms between places, countries and states that light up in colour on the word that names them, pins, pinging rings, paths that draw themselves, big pop-in numbers, keyword captions), all drawn in code. Use when the person asks for a map story, a map animation, a geography, borders, history or geopolitics explainer short, or changes one.
makes: Map story
draws: python
---

# Map story

A narrated explainer told on a map: it asks a surprising question about a place, shows where it is, explains why, and answers
the question. Every frame is drawn in Python (Pillow + numpy) from public-domain borders (Natural Earth); no AI image or video
generators, no satellite pictures, nothing loaded from the web.

Look: vertical 1080×1920 by default (a Short), 30 frames a second. A dark sea with a faint grid, flat land with thin coastlines
and borders, lakes. The camera drifts during a shot and flies between shots. A named place lights up (translucent blue, solid
orange or a pulsing glow, always with white borders); pins drop, rings ping, labels sit on pills, routes draw themselves, big
yellow figures pop in near the top, and the narration runs along the bottom a few words at a time with keywords in yellow.

A map story lives in `stories/<name>/`. Its own code is in `film/`; the studio plays `page/` (a player, `film.mp4`,
`poster.jpg`), which `render` builds. **Never edit `page/` by hand.** `storyforge/pyfilm.py` explains the mechanics.

| File | Holds |
|---|---|
| `film/research.md` | Every fact spoken or shown, with its source and whether it was checked. Written first |
| `film/script.json` | The narration: the voice, and `lines`, one sentence per line, exactly as spoken |
| `film/video.py` | The shots. Ends with `m.run()` |
| `film/music.py` | The soundtrack: writes `music.wav` (never name it `audio.py`: that is the engine's module) |

The engine is this skill's `scripts/`, importable from the story's code, as is `sfkit` (`line`, `word`, `DUR`).
**Read the top of `scripts/mapkit.py` before writing shots.** `stories/the_kingdom_in_the_sky` is the model (14 shots, 62 s).

## Before writing: the idea and the facts

If the person has not said, settle these (ask once, then carry on with sensible choices):

1. **The subject.** Good map subjects: weird geography, borders and enclaves, history, trade routes, population, climate,
   elections, geopolitics. Offer three or four concrete ideas if they gave only a field, each as a question with one
   satisfying answer and one key map shot.
2. **Format.** A Short (vertical, about 60 seconds, 130 to 150 spoken words, one question) is the default. A long film is
   `MapFilm(size=(1920, 1080))` in chapters, each with its own question.
3. **The facts.** Write `film/research.md` first: every figure, name and claim with its source. Verify timely or disputed
   claims against reliable sources; if you cannot reach the web, say so and mark them unverified. For politics and news keep
   the wording neutral and keep confirmed facts, projections, allegations and analysis apart. Never build the hook on a
   claim you could not check. Disputed borders are drawn as Natural Earth draws them: say so when the story touches one.

## The script

Shape: **hook** (the question, in the first sentence) → **where** (fly there) → **why** (the backstory, one fact per
sentence) → **payoff** (answer the opening question in a line worth remembering).

- Write the way someone speaks: short sentences, concrete places, plain words, an unfamiliar term explained as it is used.
- One sentence per line. Name each place in the sentence where it should light up, and say each figure in words.
- After changing any line run `python3 -m storyforge pyfilm <name> voice`; it prints when each line starts.

## The shots

```python
from mapkit import *
from sfkit import line, word, DUR

m = MapFilm(style="night")                                  # night, earth or atlas
s = m.shot(0, cam=WORLD, to=fit("Africa"))                  # drifts from one camera to the other during the shot
s.title("The highest\nlow point?", at=word("highest"))
s = m.shot(line(2), cam=fit("South Africa", pad=1.5), glide=0.8)     # flies in from the last shot in 0.8 s
s.highlight("South Africa", at=word("south"), style="tint", label=True)
s.highlight("Lesotho", at=word("lesotho"), style="glow", label=True)
s.pin(27.49, -29.32, "Maseru", at=word("capital"), side="left")
s.number("1,400 m", "the lowest point", at=word("fourteen"))
m.captions(keywords=["lesotho", "fourteen"])
m.run()
```

- **The highlight rule.** Whenever the narration names a place, that place lights up on the word. `tint` for the wider
  subject, `solid` for the places the story is about, `glow` for the one hero, `spotlight` to darken everything else,
  `outline` for borders only. Keep the wider tint on while the hero builds on top of it.
- A shot ends when the next begins. A thing lasts until its shot ends; re-add what should stay (as `tint` under the new
  thing), or give it `until=` (a time, or `"end"`).
- Cameras: `fit("France", "Spain", pad=1.4)`, `fit("Africa")`, `at(lon, lat, span)`, `WORLD`. `to=` drifts, `glide=` flies.
  Change shot every 2.5 to 5 seconds, and let something happen every second or two.
- Places are Natural Earth names; a wrong name stops with the nearest ones. A place too small to see (Vatican City) gets a
  `ring`; one with no border in the data (a desert, a route) an `area` or a `path`. Longitude first: `(lon, lat)`.
- Numbers and titles sit in the top third; captions own the bottom fifth. `fit` already leaves that room.
- **Every video opens with a catchy title on screen**: a short name with a one-line hook, shown large in the first seconds (`s.title` on the first shot), and the
  same title in `story.json`. The hook says only what the film shows. Look at a still of it.
- Never type a time in seconds: use `line(i)` and `word("w")` (`word("one", line_no=11)` when a word comes twice).

## Checking, and the film

1. `python3 -m storyforge pyfilm <name> cast` → `build/film/cast_sheet.png`: the end of every shot. Look at it.
2. `python3 -m storyforge pyfilm <name> stills 3,8.5,14` → `build/film/stills.png`. **Look at it** before saying a shot
   works: every named place lit and inside the frame, labels not on top of each other, nothing under the captions.
   `check:` lines printed above it name things set outside their shot.
3. `python3 -m storyforge pyfilm <name> render` (about a minute and a half for a 60 s Short; run it in the background).

`film/music.py` is ready as it starts: `score(tr, m)` puts a swish on camera flights, a pop on highlights and pins and a
thud on big numbers. Nobody can hear the voice or the music from the command line: say so.

## Limits (say so if asked)

Flat drawn maps only: no satellite imagery, no globe, no terrain or relief, no cities beyond the pins you place. States and
provinces only for the USA, Canada, Australia, Brazil, China, India, Indonesia, Russia and South Africa. The camera cannot
cross the 180° line (the Pacific is split). Word times are estimates, good to about a fifth of a second.
