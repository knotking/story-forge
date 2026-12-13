# story-forge compared with existing products

Written 13 December 2026 from general knowledge of these products, **not checked against their current sites**. Products change
quickly: features, limits, prices and licences below are described in general terms and may be out of date. Check a product's own
pages before choosing. No prices are quoted on purpose.

story-forge's own column is what the repository does today (see the [README](../../README.md) and [usage](../usage.md)). Its honest
limits are listed at the end.

## What story-forge is, in one line

A local, open-source (Apache 2.0) studio where a chat with Claude writes a story and the toolkit builds it as a narrated film, story
book, slide deck or drawn animation, from code you can read and edit.

## At a glance

| | story-forge | Text-to-video models | Avatar presenter tools | Animated explainer makers | Slide-deck AI tools | Blender (by hand) |
|---|---|---|---|---|---|---|
| Examples | this repo | Sora, Veo, Runway, Pika, Kling | Synthesia, HeyGen | Vyond, Powtoon | Gamma, PowerPoint with Copilot | Blender itself |
| Where it runs | Your computer (needs Claude Code signed in for the chat) | Provider's cloud | Provider's cloud | Provider's cloud | Provider's cloud | Your computer |
| Licence | Open source, Apache 2.0 | Closed service | Closed service | Closed service | Closed service | Open source (GPL) |
| Starts from | A sentence, then chat | A prompt or an image | A script | A script and a template library | A prompt or an outline | Your own modelling and animation |
| Output | MP4, web page, story book, deck (PDF, PowerPoint, video) | Short video clips | Talking-head video | Animated video | Slides | Anything you can make |
| Same character in every scene | Yes: a rigged cast and a shared library | Hard; varies by model | Yes, one presenter | Yes, from a character library | Not applicable | Yes |
| Exact control of each shot | Yes, in `scene.py` | Limited to the prompt | Limited | Limited to the editor | Limited | Full |
| Narration | Local Piper or Flite voices; ElevenLabs optional | Varies | Built in | Built in | Varies | You add it |
| Changes | By asking in chat, each undoable; or edit the code | Re-prompt and regenerate | Edit script, regenerate | Drag and drop editor | Edit slides | Direct |
| Render cost | Your computer's time (about 2 frames a second for Blender films) | Per-clip credits or subscription | Subscription | Subscription | Subscription | Your computer's time |

## Against each kind of product

### Text-to-video models (Sora, Veo, Runway, Pika, Kling and the like)

They make photoreal or stylised clips from a prompt and do things story-forge cannot: real-looking people, water, fire, cameras
moving through places that were never built. story-forge makes no photoreal footage; its look is Blender sets, drawn code animation
and clay.

Where story-forge differs: a whole story of narrated shots with continuous characters, timing that follows the script (shots read the
voice lengths, so a changed line moves the picture), the same cast across scenes, and a source you can edit and rebuild. Clips from
these models are usually seconds long and have to be edited together; story-forge's `previs` command makes a gray-box version and a
prompt sheet for people who want to hand shots to such a model.

Choose a video model for realism and short clips; choose story-forge for a whole, controllable, repeatable story.

### Avatar presenter tools (Synthesia, HeyGen)

Strong at a person speaking to camera in many languages, for training and marketing. story-forge can put a face built from a photo on a
character (the People tab), but it is not a lip-synced presenter product, and its voices are text-to-speech, not a captured
performance.

Choose an avatar tool for a spokesperson; choose story-forge when the subject itself should be drawn, animated or built.

### Animated explainer makers (Vyond, Powtoon)

Template-and-timeline editors with large asset libraries and a polished drag-and-drop interface. They are quicker to learn for
someone who wants to arrange scenes by hand. story-forge starts from a sentence rather than a blank timeline, and keeps its output
in plain files, but its editor is the chat and the code, not a visual timeline, and its asset library is smaller (eight ready sets and
the characters you make).

### Slide-deck AI tools (Gamma, Copilot in PowerPoint and similar)

These are better integrated with the office tools people already use, and better at collaboration. story-forge's presentation kind
makes a deck as one web page with nine styles, a slide editor, narration, music and export to PDF, PowerPoint and video. Its PowerPoint
export has **not** been opened in PowerPoint, and nobody has watched its exported video end to end (noted in the project's own
instructions). Treat it as a way to get a narrated, animated deck, not a replacement for office software.

### Blender by hand

story-forge is built on Blender and does not replace it. It automates what repeats: sets, rigged people, voices, timing, stills and
rendering. Anything it cannot do is a Blender script away, since `scene.py` runs inside Blender. A skilled animator will do better work
by hand on a single shot; story-forge is for the many shots, the first draft and the person who cannot or does not want to animate.

## Where story-forge is the weaker choice

- **Photorealism.** Films look like stylised 3D, clay or drawings, not footage.
- **Speed.** Blender films render at about two frames a second on this project's reference computer; a long film takes a long time.
- **Polish of voices.** The offline voices are Piper and Flite. They are understandable but not equal to the best commercial voices. Nobody can judge a voice from the command line, so listen before sharing.
- **Facts.** The assistant writes the story. History, science and translations in the samples have **not** been checked by an expert.
- **Maturity.** One main author's project, with some features written against published APIs and not yet run (for example parts of the ElevenLabs voice tools and the Codex and Gemini agents).
- **Setup.** It needs uv, Blender, a one-time download of about 300 MB of voices, and Claude Code signed in for the chat.
- **No hosted option.** There is no sign-up and no cloud service; everything is on your machine.

## Where it is the stronger choice

- You want the **whole pipeline**, script to sound to picture, from one request, with twelve kinds of output.
- You want to **own and read** what was made: scripts, JSON and code, not a locked project in someone's cloud.
- You want **repeatable** work: change a line, rebuild, and shots follow.
- You want to keep **private material local**, apart from what the chat sends to the AI agent you chose.
- You want to **extend** it: a skill can add a new kind of story, and characters, scenes and templates are shared across all of them.
