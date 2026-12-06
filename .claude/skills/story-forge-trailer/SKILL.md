---
name: story-forge-trailer
description: How to rebuild story-forge's own trailer (stories/story_forge_trailer, the video at the top of the README) after the software changes, so that it shows every kind of story and says only what is true of the project now, and how to put the new cut in the README. Use when the person asks to update, upgrade, rebuild or re-render the story-forge trailer, the "tell it your story" video, the README video or the showreel of this project.
---

# The story-forge trailer

`stories/story_forge_trailer` is the project's own advert: a one-minute showreel cut from the finished stories in this repository. It is a
story of the `trailer` kind, so **read `.claude/skills/trailer/SKILL.md` first**: that skill holds the engine, the rules for cards, type,
beat and sound, and the command loop. This skill says only what is particular to this one video: what it must stay true to, where its
pieces are, and how it reaches the README.

Three copies leave the story's folder, and all three must come from the same render:

| File | What it is |
|---|---|
| `stories/story_forge_trailer/page/film.mp4`, `poster.jpg` | What `render` writes; the studio plays it |
| `showcase/story_forge_trailer.mp4`, `.jpg` | The copy the README links to ("full video with sound") |
| `docs/img/trailer.webp` | The silent animation the README plays at the top of the repository's front page |

## 1. Find what has changed

The trailer makes claims in numbers and names. Check each against the code before touching anything, and change only what is no longer true.

| Claim in the film | Where the truth is |
|---|---|
| "Eleven styles": every kind of story but the trailer itself | The Add story form (`nsKind` in `storyforge/studio.html`: film, Claymation, tech timeline, story book, cinematic) plus every skill with `makes:` (`python3 -m storyforge skill list`) |
| Nine looks of presentation | `STYLES` in `storyforge/deck.py` |
| The Library's tabs (Characters, Scenes, Voices, Music, Skills) | The `lt...` tab buttons in `storyforge/studio.html` |
| "Natural voices for 27 languages" | `len(voicefiles.LANGUAGES)` |
| The coding agents by name | `ALL_AGENTS` in `storyforge/agents.py`; the "Agents" part of `CLAUDE.md` says which have been seen working |
| Open models on the person's own graphics card | `storyforge/models.py` (the model garden under Settings) |
| "Narrated by Piper voices that run on your computer" | `storyforge/tts.py` |
| The six portraits and two scenes | `PORTRAIT` and `SCENE` in `film/video.py`: the files must exist in `library/` |

Then ask what is new that the film does not say yet: a new kind of story, a new page in the studio, a new thing a person can choose. One
new card per new idea; if the film would pass 60 seconds, cut an older card rather than squeeze them all in.

## 2. Where each thing is changed

- **A new kind of story** (the usual change). In `film/clips.py` add one or two clips of a finished story of that kind (make a contact sheet
  of the source and look at it; sample again around the moment, because a clip must not cross a cut or show a caption cut in half). In
  `film/cues.py` raise `N`. In `film/video.py` add a row to `STYLE` (the "STYLE n OF N" line is written for you), a tile to `TILE` and a
  cut to `TRANS`. In `film/script.json` change the spoken number and lengthen that line's `gap` by one bar (1.875 s at 128 beats a minute),
  then check that `(M1 - M0) / B.bar` is still exactly `N`: if not, nudge the gap by a tenth of a second.
- **A kind with no video** (story book, presentation) is shown as stills: `BOOKS` (posters, in slanted panels) and `DECKS` (three slides
  drawn in different looks with `python3 -m storyforge deck tell_it_your_story pictures --style <look>` and copied into `film/assets/`,
  shown whole so no words are cut off).
- **A new claim** is a new spoken line in `film/script.json`, a cue in `film/cues.py` (every later `line(n)` moves up by one: renumber them,
  and give `word()` a `line_no` when the word is said twice), a card in `film/video.py` and its place in the `run_trailer` list. Add the
  cue to `CARDS` (or `BIG`) in `cues.py` so the music marks it. Cards with nothing real to film (settings, the library) are type on a
  backdrop: never mock up a screen.
- `film/music.py` follows `N` and the cue lists by itself; touch it only for a new kind of sound.
- `"poster"` in `script.json` is the second the poster is taken at: keep it on the finished wall of tiles.

## 3. What this film must not do

- Say nothing the code does not do today, and name nothing that has not been seen working without saying so in your report (the agent
  card names all four agents; `CLAUDE.md` records which have made a whole story).
- Cut only from stories in this repository. Do not use footage of a story about a real company, a real person's face or another
  company's characters: that is why the life story clips are the skill's own starter film, drawn by `clips.py`, and not the finished
  life story here.
- Other companies' tools are named in plain type only: no logos.
- A source film's own captions and corner labels are cropped away (the crops in `clips.py`).

## 4. Build it

```bash
uv run --no-project --with imageio-ffmpeg python stories/story_forge_trailer/film/clips.py [new clip names]
python3 -m storyforge pyfilm story_forge_trailer voice           # after any change to the lines; prints when each starts
python3 -m storyforge pyfilm story_forge_trailer stills 0.4,11,...   # one time inside every card that changed, and its neighbours
python3 -m storyforge pyfilm story_forge_trailer render          # about a quarter of a minute
```

`build/clips/` is never committed, so on a fresh clone the first command pulls every clip (and draws the life-story starter, about 20
seconds); the sources it needs are the finished films of the stories named at the top of `clips.py`, some of which are in `build/`
folders that must be rendered first. **Look at `build/film/stills.png`** before rendering and at `page/poster.jpg` after: labels that
touch or overlap, type over a face, a tile wall that is not full at the poster's second.

## 5. Put it in the README

```bash
uv run --no-project --with imageio-ffmpeg python .claude/skills/story-forge-trailer/scripts/publish.py
```

copies the film and poster to `showcase/`, makes `docs/img/trailer.webp` and rewrites the length the README gives. It commits nothing.

The repository's front page on GitHub shows the README of `main`. Commit only the trailer's files (`stories/story_forge_trailer/film` and
`page`, the two `showcase/` files, `docs/img/trailer.webp`, and the README lines about the trailer: the working tree often holds other
unfinished work, so stage by path and by hunk). Push only when the person asks, and before pushing to `main` tell them which other
commits would go with it.

## 6. Say what was checked

Which stills you looked at; that nobody has heard the voice or the music, and what they are meant to do (a new line of narration, a longer
montage); any claim in the film that is ahead of what has been tested.
