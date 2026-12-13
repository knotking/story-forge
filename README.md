# story-forge

**Say a story. Watch it come alive.** You describe an idea in a sentence; Claude writes it, and the toolkit turns it into a narrated,
animated story you can watch, change by asking, and share. It runs on your own computer.

<p align="center"><img src="docs/img/how_it_works.svg" alt="How it works: say it, script, sound, picture, watch" width="100%"></p>

**Docs:** [Using story-forge](docs/usage.md) · [How it works](docs/architecture.md) · [Characters](docs/characters.md) · [Scenes](docs/scenes.md)

<p align="center"><a href="showcase/story_forge_trailer.mp4"><img src="docs/img/trailer.webp" alt="The story-forge trailer: clips from finished films, story books and drawn stories" width="100%"></a></p>

The trailer above plays here without sound; click it for the [full video with sound](showcase/story_forge_trailer.mp4) (60 s).
It was cut by story-forge itself from its own finished stories. More to watch: the studio's animated opening,
[`showcase/welcome.mp4`](showcase/welcome.mp4) (43 s, silent), and a Claymation film, [`showcase/the_last_biscuit.mp4`](showcase/the_last_biscuit.mp4).

## What it makes

<p align="center"><img src="docs/img/kinds.svg" alt="The twelve kinds of story: film, Claymation, tech timeline, story book, presentation, cinematic, pixel story, life story, shadow puppet, whiteboard, map story, trailer" width="100%"></p>

- **3D films** (also as Claymation, or as a Tech timeline) are built and rendered by Blender, with a cast that walks, talks and acts on eight ready sets.
- **Story books** and **presentations** are web pages: a 3D page to steer and tap, and a slide deck made by chat and edited in a slide
  editor, with templates, pictures, video, SVG animation, narration, music, and export to PDF, PowerPoint, video or one file.
- **Cinematic stories** are hand-drawn 2D animation drawn in code on a canvas.
- **Pixel, life story, shadow puppet, whiteboard, map story and trailer** videos are drawn frame by frame in Python.
- A skill can add another kind; characters, scenes and deck templates live in a shared **library** and go into any story.

## The studio

<p align="center"><img src="docs/img/studio.svg" alt="The studio: your stories on the left, the film in the middle, the chat on the right" width="100%"></p>

The chat is the main way to work: every new story and every change goes through it, and each change can be undone. The details are under
[The studio](#the-studio-in-detail) below.

## Sample output

Three finished cinematic stories (hand-drawn 2D animation, drawn in code, no Blender) come with the repository. Each was made from a
one-line request, and each plays in the studio with narration, music and sound effects.

| | Story | The request | What it shows |
|---|---|---|---|
| <img src="stories/how_ww2_was_won/page/poster.jpg" width="260"> | **How the Second World War Was Won**<br>`stories/how_ww2_was_won` · 1 min 55 s · English | "create another movie using this skill: How the world war 2 was won" | Ten shots from the radar masts of 1940 to the dawn after: the codebreakers, the Atlantic convoys, Stalingrad, the factories, Midway, Normandy, the meeting on the Elbe and the surrender in Tokyo Bay |
| <img src="stories/bhagavad_gita/page/poster.jpg" width="260"> | **भगवद् गीता (The Bhagavad Gita)**<br>`stories/bhagavad_gita` · 3 min 23 s · Hindi | "create cinematic on bhagawat gita, give all the characters and combine the stories into one story. make it easy to understand", then "change the voice to a soft meditative voice and speak in hindi" | Thirteen scenes with twelve named characters: the two sides at Kurukshetra, Arjuna's doubt, four teachings each with its own picture, the universal form, and Arjuna standing again |
| <img src="stories/einstein_inventions/page/poster.jpg" width="260"> | **Einstein's Inventions**<br>`stories/einstein_inventions` · 1 min 43 s · English | "create story on einstein inventions - all of them" | The patents and gadgets, one shot each, then the ideas on a blackboard and the night sky |

To watch one, start the studio (`uv run storyforge studio`), open the story from Stories and press play. The page itself is
`stories/<name>/page/index.html`, one file with the sound inside, and opens in any browser. For the MP4, press ● Render video under the
film and then ⬇ Download video, or run `uv run storyforge cine <name> render` (about a minute; the file lands in `stories/<name>/build/`).

Worth knowing before showing them to anyone: the facts in the two history films and the retelling and Hindi translation of the Gita were
written by the assistant and have not been checked by a historian, a scholar or a Hindi speaker. The Gita film needs the Hindi Piper voice
`hi_IN-priyamvada-medium` only if you rebuild its sound; playing it needs nothing.

## Quick start

With [uv](https://docs.astral.sh/uv/) installed, from a fresh clone:

```bash
uv run storyforge setup      # checks Blender, installs natural voices and the Antigravity agent (sign in once with `agy`)
uv run storyforge studio     # opens the studio in your browser at http://127.0.0.1:8765
```

Or hand it to Claude Code: open the folder, run `claude`, and say **"set this project up and start the studio"**.
`CLAUDE.md` tells it what to do.

What you need on the machine:

- **Blender 4.2 or newer** on the PATH (or `STORYFORGE_BLENDER=/path/to/blender`). `setup` tells you how to get it; it does not install it.
- **uv**, which also installs the Piper voice engine for you during `setup`.
- **Claude Code, signed in.** The studio's chat runs it for you; no API keys are entered into this app.
- Python 3.9+. There are no Python package dependencies.

Without uv, every command also works as `python3 -m storyforge <command>`.

## Commands

| Command | What it does |
|---|---|
| `setup` | Check a new machine; install the Piper voice engine and voices, and the Antigravity agent the chat uses first (`--check` only reports) |
| `new <name>` | Start a story from the template in `stories/<name>/` |
| `voices <story>` | Synthesize voice lines, music and sound effects; write subtitles (`.srt`) |
| `cast <story>` | Render portraits of the story's characters |
| `scene list` | The scene library: places with library characters standing in them, reused in any kind of story. Also `sets`, `show`, `new "<name>" --set park --time evening`, `add <id> <character id> --at x,y --facing deg`, `picture <id>` (picture and 3D model), `use <id> <story>`, `delete`. See [docs/scenes.md](docs/scenes.md). |
| `character list` | The character library: characters made once and reused in any kind of story. Also `show`, `new`, `picture <id>` (portrait, cut-out and 3D model), `use <id> <story>`, `web "<who>"` (look one up on Wikipedia), `pull <id> <link>`, `delete` |
| `build <story>` | Build the Blender scene and save it as `build/<story>.blend` |
| `stills <story> 1,240,600` | Render preview frames as PNGs (half resolution, fast) |
| `previs <story>` | Gray-box previs for AI video models: the film and one clip per shot with the shot name, lens and timecode stamped on, a start frame per shot, `shots.json` and a prompt sheet (about 35 s for a 30 s film) |
| `draft <story>` | Quick low-resolution video with the full sound mix (about 40 s for a 50 s film) |
| `render <story>` | Render the final MP4 with the full sound mix |
| `make <story>` | `voices` + `build` + `render` |
| `deck <story> check` | A presentation: check every slide fits in every style. Also `pictures`, `pdf`, `pptx`, `video` (narrated MP4), `single` (one file to send), `narrate`, `music <style>`, `style <id>`, `brand`, `add <file>`, `clip <story>`, `template-use <id>`; `templates` lists the template library |
| `pyfilm <story> voice` | A story drawn in Python (pixel, life story, shadow puppet, whiteboard, map story, trailer): speak the lines. Also `cast`, `stills 4,12`, `render` |
| `export <story> reel` | The film in a platform's shape (`youtube`, `shorts`, `reel`, `instagram`) plus a caption file |
| `avatar <id>` | Rebuild a character made from a photo, video or the camera in the background and render pictures of it |
| `pack <story>` / `unpack <file>` | Bundle a story into one file to send to another story-forge user, and add one you received |
| `post <story> youtube` | Upload to YouTube, private by default. Needs the one-time Google setup in `storyforge/youtube.py`. **Never tried against a real account** |
| `launcher` | Add story-forge to the desktop's application menu (Linux) |
| `studio` | Browser workspace: chat or dictate changes, playable preview, timeline, voice editor |

Everything a story produces goes in `stories/<story>/build/` (not committed).

## The studio in detail

`python3 -m storyforge studio`, then open http://127.0.0.1:8765 (it only listens on this computer).

- **Characters** (a tab on the home screen, or http://127.0.0.1:8765/characters) is the character library: make a character by talking it through with
  the assistant, from pictures or a video, or by looking it up on the web; give it a voice (with an ElevenLabs key: design one from a description,
  pick one from their voice library, or copy your own); walk around it in 3D, full screen or in a headset; and put it into any story. A film gets
  its jointed 3D body, a story book its cut-out picture and model, a cinematic story its description to draw from. See [docs/characters.md](docs/characters.md).
- **Scenes** (in the Library, or http://127.0.0.1:8765/scenes) is the scene library: choose a place (a park, a street, a kitchen and more) and a time
  of day, stand characters from your library on its floor plan, turn them, and see the result in 3D. Build it by hand or by chat, then start any
  story from it: a film gets the characters and the place ready to direct, a story book its picture and 3D model, a cinematic story its
  description to draw from. See [docs/scenes.md](docs/scenes.md).
- **The chat** (right) belongs to the open story, and each story keeps its own conversation. It is where everything happens: new stories, changes, results and problems all go
  through it. It is the main way to work. Type or dictate what you want ("make Pip arrive from the right and give
  Rosie a deeper voice"). Claude Code does the work: it edits the story and
  replies in plain words while you watch its steps; the preview then rebuilds by itself. Every change can be
  undone, and Before / after shows frames side by side. Click a timeline line, a frame or a character to point at it.
- **Slides** (a presentation opens in it, or http://127.0.0.1:8765/slides?story=<name>) is a slide editor: slides down the left, click words to change them,
  drag pictures, drawings and text boxes, notes underneath, and the chat beside it knowing which slide is open. **Templates** (in the Library) holds
  eight starting decks and any you add.
- **Stories** (left) lists your stories. Start a new one with **＋ New story** and one sentence in the chat.
- **Motion reference for AI video models** (Share tab): makes the gray-box previs kit described under Commands, so a
  video model follows your camera path, lens, blocking and timing instead of guessing. Sending the clips to a
  video service (Higgsfield, Seedance and the like) is done by you; no such service is connected.
- **Top-right buttons** do the common things in one click: New story, Undo, 3D view, Before / after, Play,
  Rebuild preview, Share, Render video. 3D view lets you orbit the set (it loads a viewer script from unpkg.com).
- **Your own sounds** (Sound tab): add any audio or video file, or record with the microphone with a live
  waveform and level. Each sound can be the background music, a sound effect at a chosen line, or a spoken line
  in place of the generated voice. They are saved as WAV files in the story's `sounds/` folder.
- **Subtitles** can be burned into the picture (Sound tab); they re-flow for vertical and square versions.
- **Usage** shows time, tokens and cost per agent and per request, as reported by each agent's tool.
- **⚙ Settings** (top right) holds the colours (dark, midnight, warm and light, with six highlight colours), the AI models that run on this computer, and the guide and welcome.
- **Progress**: while the studio works, a bar above the film shows every step of the workflow (writing, voices and
  sound, scene, preview frames, draft video, 3D view), which one is running, the overall percent and the time left.
  Video steps count real frames; the others go by how long that step took last time for the story.
- **The left menu** has two groups. **Studio** holds what belongs to every story: Stories, People (characters built
  from a photo, video or the camera), and Skills. **This story** holds what belongs to the open story, in the
  order you work: Script, Characters, Sound, Share, Usage and Code; these are greyed out until a story is open.
- **Preview** shows a playable draft video with sound, a filmstrip of one frame per line, and a timeline of
  voice lines, music and effects. Click a line on the timeline to jump there.
- **Characters** shows a picture of each character and lets you change its type, colours, size, hair, outfit,
  build and extras. **Build a character from a photo, a video or the camera**: choose a source and
  the browser tracks 468 face points and 33 body points live, drawn over the picture, with a read-out of head
  turn, face shape, skin and hair colour, and build. For a video, **Find best frame** picks the moment the face
  looks most straight on. **Build character** has Blender make it in the background: a mesh of the face with the
  picture on it, on a body with the measured build and limb lengths; put it on any person under "face". These are
  stored in `avatars/`, which is never committed, and nothing is uploaded; the detection models themselves are
  downloaded from Google and jsDelivr the first time. Use pictures of people who have agreed to it.
- **Skills** are reusable instructions the assistant follows when they fit (a house style, a kind of story). Add
  them in the Skills tab or by saying "add a skill that…" in the chat. They are Claude Code project skills in
  `.claude/skills/`.
- **Voices & music** lets you add voices, start from presets (narrator, woman, child, giant, robot...),
  adjust speed and pitch, and listen before saving.
- **Share** makes the film in each platform's shape (widescreen for YouTube, vertical for Shorts and Reels,
  square for Instagram posts) with a caption to paste, and links to the upload pages. A "Post (private)" button
  appears for YouTube once you have done the Google setup in `storyforge/youtube.py`; that path has never been
  tried against a real account. Instagram is always uploaded by hand. "Pack this story" makes a file to send to someone.
- **Script** and **Code** are there for hands-on edits.

Chat runs the `claude` command on this computer, signed in as you, and uses your Claude plan. Dictation uses the
browser's speech recognition (Chrome or Edge), which sends microphone audio to the browser vendor's speech service.

## Engines

| Part | Engine | Notes |
|---|---|---|
| Voice | `flite` | Offline, already on most Linux desktops; sounds synthetic. Voices `rms`, `slt`, `awb`, `kal16` |
| Voice | `elevenlabs` | Cloud voices; needs `ELEVENLABS_API_KEY`. **Written but never tried** (no key was available) |
| Voice | `piper` | Natural neural voices, offline. Needs the `piper` command (`uv tool install piper-tts`) and voices downloaded to `~/.local/share/storyforge/piper-voices` |
| Music | `synth` | Built-in synthesizer with eleven styles: `music_box`, `calm`, `adventure`, `playful`, `lullaby`, `suspense`, `epic`, `sad`, `rap`, `party`, `fiesta`; any key and tempo |
| Music | `file` | Any audio file you have the rights to |
| Sound effects | built-in | `chime`, `sparkle`, `pop`, `blip`, `whoosh`, or a file |
| Characters | `man`, `woman`, `boy`, `girl`, `grandpa`, `grandma` | Jointed people who walk, sit, crouch, pick things up, carry and hand them over, point, clap, dance, talk with moving mouths, blink and show expressions. Shape them with hair style, outfit, build and extras (glasses, hat, cap, crown, beard, backpack, scarf) |
| Characters | `cat`, `dog`, `rabbit` | Four-legged animals with walk cycles |
| Characters | `robot`, `baker` | Small procedural characters with talking mouths and movable head and arms |
| Characters | `hero:<id>` | Parametric humanoid figures with painted suits (`cap`, `iron`, `thor`, `hulk`, `widow`, `hawk`) |
| Characters | `file` | Import a `.glb`, `.gltf`, `.fbx` or `.obj` model, e.g. a rigged character from Sketchfab or Mixamo. **Not yet tested here.** |
| Sets | `cookie_shop`, `park`, `kitchen`, `street`, `forest`, `bedroom`, `space`, `stage` | A shop on a plaza, a sunny park, a family kitchen, a small-town street, a forest clearing, a child's bedroom at night, the surface of a moon, a blank lit stage. `park`, `street` and `forest` take `time="evening"` |
| Render | EEVEE (default) or Cycles | Set `"engine"` in `story.json` |

## How a story is written

`story.json` holds everything you hear:

```json
{
  "title": "Pip and the Cookie Shop",
  "voices": {"narrator": {"engine": "flite", "voice": "rms", "stretch": 1.12}},
  "music": {"engine": "synth", "style": "music_box", "volume": 0.22},
  "sfx": [{"sound": "chime", "at": "n4+2.4"}],
  "lines": [{"id": "n1", "voice": "narrator", "gap": 0.8, "text": "At the edge of a quiet little town..."}]
}
```

`scene.py` holds everything you see. It has one function, `build(story)`, and is timed to the
voice lines, so the picture follows the words even when the script changes:

```python
loc(robot, T["n2"], (-6, 0, 0))                # where the robot is when line n2 starts
loc(robot, T["n2"] + D["n2"], (0, 0, 0))       # ...and where it has rolled to when the line ends
camera("Cam_Close", 50, T["n3"], [(T["n3"], (1, -3, 1))], [(T["n3"], (0, 0, 0.6))])   # cut to a close shot
```

Times in the sound settings use the same ids: `"n3"`, `"n3+1.2"`, `"n3.end-0.5"`, `"end-2"`.

## Working with Claude

- **Claude Code in this folder.** `CLAUDE.md` tells Claude how the toolkit works; ask for a story or a
  change in plain words, or run the `/film-story` skill (or `/story-book` for an interactive story book, or `/cinematic-story` for a
  hand-drawn 2D animation).
- **The studio's chat.** Runs a coding agent on this machine against the open story: Antigravity (Google's `agy`, downloaded by `setup`) first, or Claude Code; see above. The agent layer
  (`storyforge/agents.py`) also has Codex, Gemini and Antigravity (Google's `agy`) adapters. Switch them on and choose each agent's model under Settings,
  AI agents, or with `uv run storyforge agent list | install <id> | enable <id> | model <id> <name>`. Codex and Gemini have
  not been seen working end to end.
- **Live in Blender.** With the Blender MCP add-on connected, Claude can build a story straight into the
  running Blender session: `from storyforge.bl import run; run.build_story("<story folder>")`.

## Layout

```
storyforge/
  cli.py, studio.py, studio.html   command line and browser studio
  charfiles.py, characters.html, character_view.html   the character library, its page and its 3D view
  scenefiles.py, scenes.html, scene_view.html          the scene library, its page and its 3D view
  agents.py                        the agent layer: Claude Code (plus Codex, Gemini and Antigravity adapters, off), progress and metrics
  tts.py, music.py, timing.py      voice, music/effects, timeline (no Blender needed)
  bl/kit.py                        Blender helpers: materials, shapes, keyframes, cameras, sound, output
  bl/cast.py, characters.py, heroes.py   character engines
  bl/sets/                         cookie_shop, stage
  template/                        what `new` copies
stories/pip_and_the_cookie_shop/   example: a robot, a baker and a cookie (45 s)
showcase/the_last_biscuit.mp4      Claymation example: a film shown as stop-motion clay (54 s)
stories/the_wooden_horse/          pixel story example (1 min 35 s)
stories/the_two_minute_rule/       pixel story example (1 min 24 s)
stories/anansi_and_the_pot_of_wisdom/  shadow puppet example (1 min 39 s)
stories/how_a_robot_learns_to_walk/    whiteboard example (1 min 40 s)
stories/the_kingdom_in_the_sky/        map story example: why Lesotho has the highest low point of any country (1 min, vertical)
stories/from_a_ton_to_a_fingernail/  Tech timeline example: the history of data storage (1 min 57 s; `new <name> --timeline`)
stories/tell_it_your_story/        presentation example: 14 narrated slides introducing story-forge, nine switchable styles
library/templates/                 eight presentation templates
showcase/story_forge_trailer.mp4   the story-forge trailer, for sharing (60 s, with sound)
showcase/welcome.mp4               the studio's animated welcome, as a silent screen recording (43 s)
docs/img/                          the SVG graphics on this page
stories/einstein_inventions/       cinematic example: the model for the kind (1 min 43 s)
stories/how_ww2_was_won/           cinematic example: ten shots, weather, sea and crowds (1 min 55 s)
stories/bhagavad_gita/             cinematic example in Hindi: twelve characters, on-screen names and titles (3 min 23 s)
stories/ramayana/                  cinematic example in Hindi: the seven kandas, every main character named (6 min 38 s)
```

## Status

Version 0.1. Tested on Linux with Blender 5.3: the example story builds, previews and renders with
voices; the `synth` music, sound effects and subtitles are generated and mixed in; studio chat was tested with
real requests through Claude Code, including writing a whole new story from one sentence. The Codex, Gemini and Antigravity
adapters are switched off by default; they were not signed in on the development machine, so their output has not been seen. Dictation and the imported-model engine are untested. People and the cat are jointed
puppets with walk cycles, gestures, lip movement driven by the voice, blinking and expressions; it is not
motion-capture quality. The kitchen, street, forest and space sets have been checked with test frames, not used in a
full story. A packed story contains a scene script, which is code: only unpack files from people you trust. The hero figures are fan-made
likenesses of Marvel characters and are here for private experimentation only.

## License

Apache License 2.0. See [LICENSE](LICENSE).
