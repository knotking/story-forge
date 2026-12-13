# Say a story. Watch it come alive: story-forge, an open-source studio for narrated animated stories

You describe an idea in a sentence. Claude writes it, and story-forge turns it into a narrated, animated story you can watch, change by asking, and share. It runs on your own computer.

That is the whole pitch of story-forge, an Apache 2.0 licensed toolkit I have been building: a studio where the chat is the main way to work.

## What it makes

story-forge makes twelve kinds of story from the same chat:

- **3D films**, also as Claymation or as a tech timeline, built and rendered by Blender, with a cast that walks, talks and acts on ready-made sets.
- **Story books**: interactive 3D web pages the reader steers and taps.
- **Presentations**: slide decks made by chat and edited in a slide editor, with narration and music, exported to PDF, PowerPoint, video or one file.
- **Cinematic stories**: hand-drawn 2D animation drawn in code.
- **Pixel stories, life stories, shadow puppet, whiteboard, map stories and trailers**: videos drawn frame by frame in Python.

A skill can add another kind. Characters, scenes and slide templates live in a shared library and go into any story.

## How it works

1. **Say it.** One sentence in the chat is enough to start.
2. **Script and sound.** Claude writes the story, and local voices (Piper, Flite, or ElevenLabs if you choose) read it, with music and effects.
3. **Picture.** The story is built as a script, a scene, or drawing code, and you look at stills before anything is rendered.
4. **Watch, then change by asking.** Every change goes through the chat, and each one can be undone.

The studio runs on your own machine and listens only there. Claude Code does the writing, so you need it signed in.

## What it is not

- The fact-checking is yours. Facts in the history films and translations in the samples were written by the assistant and have not been checked by a historian, a scholar or a native speaker.
- Nobody has heard every voice from the command line; you press Listen in the studio.

## Try it

The code is on GitHub: https://github.com/knotking/story-forge

```
uv run storyforge setup
uv run storyforge studio
```

Then open http://127.0.0.1:8765 and tell it a story.

#AI #OpenSource #Animation #Storytelling #Blender #ClaudeCode #GenerativeAI #Python #Apache2
