# story-forge

Narrated 3D animated stories, built with Blender and designed to be driven by Claude.

You describe a story. Claude writes the script and the scene, the toolkit turns it into voices,
music, a Blender scene and a finished MP4, and a browser studio lets you edit and preview it.

```
idea ─▶ story.json (words, voices, music, effects) ─▶ voices + music ─┐
        scene.py   (set, characters, action, cameras) ─▶ Blender scene ─┴▶ preview frames ─▶ MP4
```

## Quick start

```bash
python3 -m storyforge doctor                         # check Blender and voice engines
python3 -m storyforge make pip_and_the_cookie_shop   # voices + build + render (about 9 minutes)
python3 -m storyforge studio                         # open http://127.0.0.1:8765
```

Needs Blender 4.2 or newer on the PATH (or `STORYFORGE_BLENDER=/path/to/blender`), Python 3.9+ and,
for the default voices, the Flite speech library (`libflite1` on Debian/Ubuntu). No Python packages.

## Commands

| Command | What it does |
|---|---|
| `new <name>` | Start a story from the template in `stories/<name>/` |
| `voices <story>` | Synthesize voice lines, music and sound effects; write subtitles (`.srt`) |
| `cast <story>` | Render portraits of the story's characters |
| `build <story>` | Build the Blender scene and save it as `build/<story>.blend` |
| `stills <story> 1,240,600` | Render preview frames as PNGs (half resolution, fast) |
| `draft <story>` | Quick low-resolution video with the full sound mix (about 40 s for a 50 s film) |
| `render <story>` | Render the final MP4 with the full sound mix |
| `make <story>` | `voices` + `build` + `render` |
| `export <story> reel` | The film in a platform's shape (`youtube`, `shorts`, `reel`, `instagram`) plus a caption file |
| `studio` | Browser workspace: chat or dictate changes, playable preview, timeline, voice editor |

Everything a story produces goes in `stories/<story>/build/` (not committed).

## The studio

`python3 -m storyforge studio`, then open http://127.0.0.1:8765 (it only listens on this computer).

- **Chat** is the main way to work. Type or dictate what you want ("make Pip arrive from the right and give
  Rosie a deeper voice"). Claude Code edits the story, checks its own work on preview frames, and replies in
  plain words; the preview then rebuilds by itself. Each story keeps its own conversation.
- **Preview** shows a playable draft video with sound, a filmstrip of one frame per line, and a timeline of
  voice lines, music and effects. Click a line on the timeline to jump there.
- **Characters** shows a picture of each character and lets you change its type, colours and size.
- **Voices & music** lets you add voices, start from presets (narrator, woman, child, giant, robot...),
  adjust speed and pitch, and listen before saving.
- **Share** makes the film in each platform's shape (widescreen for YouTube, vertical for Shorts and Reels,
  square for Instagram posts) with a caption to paste, and links to the upload pages. Posting itself is manual:
  the app does not connect to your accounts.
- **Script** and **Code** are there for hands-on edits.

Chat runs the `claude` command installed on this computer and uses your Claude plan. Dictation uses the
browser's speech recognition (Chrome or Edge), which sends microphone audio to the browser vendor's speech service.

## Engines

| Part | Engine | Notes |
|---|---|---|
| Voice | `flite` | Offline, already on most Linux desktops; sounds synthetic. Voices `rms`, `slt`, `awb`, `kal16` |
| Voice | `piper` | Natural neural voices, offline. Needs the `piper` command (`uv tool install piper-tts`) and voices downloaded to `~/.local/share/storyforge/piper-voices` |
| Music | `synth` | Built-in synthesizer, styles `music_box`, `calm`, `adventure`; any key and tempo |
| Music | `file` | Any audio file you have the rights to |
| Sound effects | built-in | `chime`, `sparkle`, `pop`, `blip`, `whoosh`, or a file |
| Characters | `man`, `woman`, `boy`, `girl`, `cat` | Jointed characters that walk, gesture, talk with moving mouths, blink and show expressions |
| Characters | `robot`, `baker` | Small procedural characters with talking mouths and movable head and arms |
| Characters | `hero:<id>` | Parametric humanoid figures with painted suits (`cap`, `iron`, `thor`, `hulk`, `widow`, `hawk`) |
| Characters | `file` | Import a `.glb`, `.gltf`, `.fbx` or `.obj` model, e.g. a rigged character from Sketchfab or Mixamo. **Not yet tested here.** |
| Sets | `cookie_shop`, `park`, `bedroom`, `space`, `stage` | A shop on a plaza, a sunny park, a child's bedroom at night, the surface of a moon, a blank lit stage |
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
  change in plain words, or run the `/make-story` skill.
- **The studio's Chat tab.** Runs Claude Code on this machine against the open story; see above.
- **Live in Blender.** With the Blender MCP add-on connected, Claude can build a story straight into the
  running Blender session: `from storyforge.bl import run; run.build_story("<story folder>")`.

## Layout

```
storyforge/
  cli.py, studio.py, studio.html   command line and browser studio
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
voices; the `synth` music, sound effects and subtitles are generated and mixed in; studio chat was tested
with one real request end to end. Dictation and the imported-model engine are untested. People and the cat are jointed
puppets with walk cycles, gestures, lip movement driven by the voice, blinking and expressions; it is not
motion-capture quality, and the bedroom and space sets have been checked with one test frame each, not used in a full story. The hero figures are fan-made
likenesses of Marvel characters and are here for private experimentation only.
