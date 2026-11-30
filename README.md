# story-forge

Narrated 3D animated stories, built with Blender and designed to be driven by Claude.

You describe a story. Claude writes the script and the scene, the toolkit turns it into voices,
music, a Blender scene and a finished MP4, and a browser studio lets you edit and preview it.

```
idea ─▶ story.json (words, voices, music, effects) ─▶ voices + music ─┐
        scene.py   (set, characters, action, cameras) ─▶ Blender scene ─┴▶ preview frames ─▶ MP4
```

**Docs:** [Using story-forge](docs/usage.md) · [How it works](docs/architecture.md)

## Quick start

With [uv](https://docs.astral.sh/uv/) installed, from a fresh clone:

```bash
uv run storyforge setup      # checks Blender, installs natural voices, lists the AI agents it found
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
| `setup` | Check a new machine; install the Piper voice engine and voices (`--check` only reports) |
| `new <name>` | Start a story from the template in `stories/<name>/` |
| `voices <story>` | Synthesize voice lines, music and sound effects; write subtitles (`.srt`) |
| `cast <story>` | Render portraits of the story's characters |
| `build <story>` | Build the Blender scene and save it as `build/<story>.blend` |
| `stills <story> 1,240,600` | Render preview frames as PNGs (half resolution, fast) |
| `previs <story>` | Gray-box previs for AI video models: the film and one clip per shot with the shot name, lens and timecode stamped on, a start frame per shot, `shots.json` and a prompt sheet (about 35 s for a 30 s film) |
| `draft <story>` | Quick low-resolution video with the full sound mix (about 40 s for a 50 s film) |
| `render <story>` | Render the final MP4 with the full sound mix |
| `make <story>` | `voices` + `build` + `render` |
| `export <story> reel` | The film in a platform's shape (`youtube`, `shorts`, `reel`, `instagram`) plus a caption file |
| `model <story>` | Export the set and characters as one 3D file for the studio's 3D view |
| `avatar <id>` | Rebuild a character made from a photo, video or the camera in the background and render pictures of it |
| `pack <story>` / `unpack <file>` | Bundle a story into one file to send to another story-forge user, and add one you received |
| `post <story> youtube` | Upload to YouTube, private by default. Needs the one-time Google setup in `storyforge/youtube.py`. **Never tried against a real account** |
| `launcher` | Add story-forge to the desktop's application menu (Linux) |
| `studio` | Browser workspace: chat or dictate changes, playable preview, timeline, voice editor |

Everything a story produces goes in `stories/<story>/build/` (not committed).

## The studio

`python3 -m storyforge studio`, then open http://127.0.0.1:8765 (it only listens on this computer).

- **One chat window** (right) is where everything happens: new stories, changes, results and problems all go
  through it, across all your stories. It is the main way to work. Type or dictate what you want ("make Pip arrive from the right and give
  Rosie a deeper voice"). Claude Code does the work: it edits the story and
  replies in plain words while you watch its steps; the preview then rebuilds by itself. Every change can be
  undone, and Before / after shows frames side by side. Click a timeline line, a frame or a character to point at it.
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
- **🎨 Colours** (top right) switches the app between dark, midnight, warm and light, with six highlight colours.
- **Progress**: while the studio works, a bar above the film shows every step of the workflow (writing, voices and
  sound, scene, preview frames, draft video, 3D view), which one is running, the overall percent and the time left.
  Video steps count real frames; the others go by how long that step took last time for the story.
- **Immersive 3D** (top bar): step inside the set and watch the story play in 3D, in step with the film's sound and
  subtitles. Drag to look around and scroll to move, or switch on **Film camera** to see each shot through the
  film's own camera; the film as shot plays in a corner. Voices, music and effects are mixed in the browser from the
  story's own sound files, so there is sound even while the preview video is being rebuilt. **Move characters** puts
  a name tag on each character: drag a tag to a new spot and the scene is rebuilt with that character's whole path
  shifted (saved as `"placements"` in `story.json`). The motion is exported with every preview rebuild.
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
  change in plain words, or run the `/film-story` skill (or `/story-book` for an interactive story book).
- **The studio's chat.** Runs Claude Code on this machine against the open story; see above. The agent layer
  (`storyforge/agents.py`) also has Codex and Gemini adapters, switched off and never seen working; turn them on
  with `STORYFORGE_AGENTS=claude,codex,gemini`.
- **Live in Blender.** With the Blender MCP add-on connected, Claude can build a story straight into the
  running Blender session: `from storyforge.bl import run; run.build_story("<story folder>")`.

## Layout

```
storyforge/
  cli.py, studio.py, studio.html   command line and browser studio
  agents.py                        the agent layer: Claude Code (plus Codex and Gemini adapters, off), progress and metrics
  tts.py, music.py, timing.py      voice, music/effects, timeline (no Blender needed)
  bl/kit.py                        Blender helpers: materials, shapes, keyframes, cameras, sound, output
  bl/cast.py, characters.py, heroes.py   character engines
  bl/sets/                         cookie_shop, stage
  template/                        what `new` copies
stories/pip_and_the_cookie_shop/   example: a robot, a baker and a cookie (45 s)
stories/luna_and_the_lost_kitten/  example with acting: a girl and a kitten in the park (31 s)
```

## Status

Version 0.1. Tested on Linux with Blender 5.3: the example story builds, previews and renders with
voices; the `synth` music, sound effects and subtitles are generated and mixed in; studio chat was tested with
real requests through Claude Code, including writing a whole new story from one sentence. The Codex and Gemini
adapters are switched off by default; they were not signed in on the development machine, so their output has not been seen. Dictation and the imported-model engine are untested. People and the cat are jointed
puppets with walk cycles, gestures, lip movement driven by the voice, blinking and expressions; it is not
motion-capture quality. The kitchen, street, forest and space sets have been checked with test frames, not used in a
full story. A packed story contains a scene script, which is code: only unpack files from people you trust. The hero figures are fan-made
likenesses of Marvel characters and are here for private experimentation only.
