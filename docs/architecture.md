# How story-forge works

story-forge is deliberately small: one web page, one Python server built on the standard library, and a few tools the server starts in the background. There is no web framework, no build step and no database; everything is a plain file.

![Four layers: browser page, studio server, background tools, files. Dots travel down the arrows one at a time](img/architecture.svg)

## The parts

| Layer | File | What it does |
|---|---|---|
| Browser page | `storyforge/studio.html` | The whole interface: home screen, story board, chat, story books, versions, people builder, sound recorder. Plain JavaScript and CSS |
| Studio server | `storyforge/studio.py` | Serves the page and a small web API on `127.0.0.1:8765`, and story book pages on the next port; runs one job at a time; keeps the queue, versions and library |
| Cinematic stories | `storyforge/cinematic.py`, `cinetool.py` | Hand-drawn 2D films: `cinematic.py` (standard library) joins a story's drawing code into its page and speaks its narration; `cinetool.py` runs through uv for sound, stills and the MP4 |
| Skills | `storyforge/skillfiles.py` | Lists, saves and brings in skills (`.claude/skills/`); a skill with `makes:` in its front matter adds a kind of story, offered under Add story and briefed to the agent |
| Story files | `storyforge/storyfiles.py` | The one place that says what a story is made of on disk. Undo, versions, pack/unpack and new stories all go through it |
| Chat agent | `storyforge/agents.py` | Starts Claude Code for each request and turns its event stream into progress lines, a reply and usage numbers. Codex, Gemini and Antigravity adapters exist but are switched off |
| Voices | `storyforge/tts.py` | Piper, Flite and ElevenLabs behind one `say()` function |
| Music and effects | `storyforge/music.py` | A synthesizer in pure Python that writes WAV files |
| Local models | `storyforge/models.py` | The model garden: reads the graphics card, lists open models that fit, starts Ollama on its own port (11435) and asks it questions |
| Scene library | `storyforge/scenefiles.py` | Scenes made once and reused: a set, a time of day and library characters standing in it; the list of sets with their acting areas; `use()` gives each kind of story the form it can take. `build_scene` in `bl/run.py` renders the picture and exports the 3D model; `Story.library_scene` in `bl/kit.py` builds one inside a film |
| Timing | `storyforge/timing.py` | Works out when each line starts from the lengths of the voice files |
| Blender side | `storyforge/bl/` | `run.py` (entry point inside Blender), `kit.py` (helpers and the `Story` object), `cast.py`, `people.py`, `characters.py`, `heroes.py` (characters), `acting.py` (walk, talk, wave, dance), `sets/` (park, kitchen, street, forest, stage and more) |
| Command line | `storyforge/cli.py` | Every step as a command; the studio calls these same commands |

The files outside `bl/` never import Blender's `bpy`, so they run on the system Python. Only `bl/` runs inside Blender, which is always started hidden in the background (`blender -b`).

## A story is two files

```
stories/<name>/
  story.json    the words: title, cast, voices, lines, music, sound effects, placements
  scene.py      the pictures: which set, how characters move, where the cameras are
  sounds/       your own recordings and tracks
  build/        everything generated (never committed)
```

`scene.py` is short Python that directs the film through the `Story` object: it picks a set, creates the cast and gives each line a shot. Shots are timed to the spoken lines by their ids, so changing the words re-times the film.

## What happens after you press Send

![Eight stages light up in order while a progress bar fills](img/pipeline.svg)

1. **Request.** The page posts the message (with any pointed-at item and attached examples) to the server. If a job is running, the request goes into the queue.
2. **Snapshot.** The server copies the story's files and preview frames into `build/history/` so the change can be undone and compared.
3. **Writing.** The server starts Claude Code with the request. The agent may only read, edit and write files and run `python3 -m storyforge …`. It edits `story.json` and `scene.py`. Claude Code keeps one conversation per story, so follow-up requests have context.
4. **Voices and sound.** `storyforge voices` makes one WAV per line, the music and the effects, then a mix plan and timings in `build/audio/`.
5. **Character pictures.** Blender renders front and back portraits of the cast.
6. **Scene.** Blender runs `scene.py` against the timings and saves `build/<name>.blend`.
7. **Preview frames, draft video.** Blender renders a handful of stills and a low-resolution MP4 with sound.

The final video is a separate job: voices, scene, then a full-quality render.

### Progress

Each job is a list of stages. The server knows roughly how long each takes (defaults, then what it learned for that story in `build/timings.json`) and counts rendered frames from Blender's output, so it can report a percentage and the seconds left. The page asks `/api/job` every 1.5 seconds and draws the bar and the checklist. The writing stage is split into steps inferred from what the agent is doing.

## The browser side

| Feature | How it works |
|---|---|
| Home and story board | The page asks the server for the list of stories, then for one story's data, and redraws |
| Chat formatting | Replies are Markdown; the page escapes them first and then formats headings, lists, code, tables and links |
| Attachments | Pictures are resized on a canvas; a video is stepped through and up to six frames are kept; sounds are converted to WAV with Web Audio; then they are uploaded to `attachments/` |
| People builder | MediaPipe finds face and body points in a photo, video or camera picture, in the browser. The page sends a face crop and body proportions to the server; Blender builds the person |

## Shared across stories

| Folder | Holds | Committed to git |
|---|---|---|
| `library/characters/`, `library/music/` | Characters (who they are, look, voice, portrait) and music saved for reuse | Yes |
| `library/scenes/` | Scenes: a place, a time of day and which library characters stand where, each with its picture | Yes |
| `library/scenes/<id>/` | A scene's built 3D model and its chat | No |
| `library/characters/<id>/` | A character's reference pictures, own model or picture, built 3D model and cut-out, and its chat | No (may hold photos) |
| `.claude/skills/` | House styles and recipes the chat agent applies by itself | Yes |
| `avatars/` | People built from photos, video or camera | No (private) |
| `attachments/` | Examples attached in the chat | No (private) |

## The web API in short

| Route | Purpose |
|---|---|
| `GET /api/stories` | Story names and cards, agents, voices, character kinds |
| `GET /api/story/<name>` | One story: script, timeline, frames, sounds, chat |
| `GET /api/job` | The running job: stages, percent, seconds left, queue |
| `POST /api/new` | Add a story from its basics |
| `POST /api/story/<name>/ask` | A chat request (queued when busy) |
| `POST /api/story/<name>/run` | Rebuild preview, render, export and similar jobs |
| `POST /api/story/<name>/undo` | Go back to the last snapshot |
| `POST /api/story/<name>/sound` | Save a recorded or uploaded sound |
| `POST /api/attach` | Save one chat attachment |
| `GET /api/library`, `POST /api/library/save`, `use`, `delete` | The shared library |
| `GET /characters`, `GET /api/characters`, `GET /api/character/<id>` | The character library's page and its data |
| `POST /api/characters/new`, `web-search`, `web-pull` | A new character from words and pictures, or from Wikipedia |
| `POST /api/character/<id>/save`, `file`, `link`, `build`, `ask`, `use`, `sample`, `delete` | Change a character, add pictures or a model, build its pictures, chat about it, put it in a story |
| `GET /scenes`, `GET /api/scenes`, `GET /api/scene/<id>` | The scene library's page and its data (scenes, the sets and their acting areas, the characters to choose from) |
| `POST /api/scenes/new` | A new scene from a name, a description and a set |
| `POST /api/scene/<id>/save`, `build`, `ask`, `newchat`, `use`, `delete` | Change a scene, build its picture and 3D model, chat about it, put it in a story |
| `POST /api/eleven/design`, `keep`, `shared`, `add-shared`, `clone` | A voice made to order with ElevenLabs (only on the person's button press) |
| `POST /api/avatar` | Save a person from the People builder |

The server only listens on this computer (`127.0.0.1`) and refuses requests from other origins.

## Design choices

- **Chat first.** New abilities go behind the chat before they get buttons. The agent works by editing two readable files, so anything it does can be inspected, undone or done by hand.
- **Small and offline by default.** Standard-library Python, no database, and voices and music that work without the internet. Cloud pieces (the chat agent, ElevenLabs) are optional or swappable.
- **One job at a time.** Blender is heavy, so the server runs a single job and queues the rest.
- **Engines are swappable.** Voices, music, characters and chat agents each sit behind a small interface, so another engine can be added without touching the rest.

See [usage.md](usage.md) for how to use the studio.

## The clay look

`storyforge/bl/clay.py` runs at the end of `build_story` when `story.json` has `"style": "clay"`. It rewrites materials, adds a Stepped modifier to
every animation curve, softens lights and sets depth of field; all of it is saved in the .blend, so every render path shows it.

## Presentations

A deck is data (`page/deck.js`) drawn by an engine (`engine.js`, with `deck.css` and `styles.css`), both copied from the skill's `template/` into the
story's page. `storyforge/deck.py` (standard library) reads and writes the data, keeps templates (`library/templates/`) and the brand kit, records the
narrator with `tts.py`, makes the one-file copy and replaces an older engine with the current one. `storyforge/decktool.py` runs through uv for
what needs a browser, ffmpeg or python-pptx: the check, pictures, PDF, PowerPoint, clips, sound files and the video, which is a screen recording of
the deck playing itself (`?record=1`) with the sound laid under it from the engine's own log of what it would have played and when.

The studio's slide editor (`deckedit.html`, at `/slides`) loads the same engine as a library (`window.DECK_EMBED`), so the slide being edited is
drawn by the code that plays it. In that mode every piece of text carries the path of its field in the data, which is how clicking a word edits it.
The editor keeps its own undo history and saves the whole deck (`deck-save`); a chat request locks the slide until the job ends, then the deck is
read again and the earlier state goes on the undo history.

## Tech timelines

`storyforge/bl/timeline.py` is called by the story's own `scene.py`. It bakes one camera path from the stops, with a marker per stop so previs gets
one clip each. Labels are meshes parented to the camera, placed frame by frame from where their part appears, and stored on the scene so that
`run.relay_subtitles` can lay them out again for other shapes.
