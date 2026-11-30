# Using story-forge

story-forge turns a story idea into a narrated 3D film. You work in a browser studio and say what you want in a chat; the studio writes the script, builds the scene in Blender and shows you the result.

![Six steps from home screen to finished film, lighting up in turn](img/usage-flow.svg)

## Start the studio

```
uv run storyforge setup      # first time on a new computer: checks Blender, installs voices
uv run storyforge studio     # opens http://127.0.0.1:8765
```

You need Blender installed and Claude Code signed in (`claude` in a terminal). Chrome or Edge is best: dictation only works there.

## 1. Home: your stories and your library

The studio opens on **Stories**: every story as a card with a picture, its title and its size. Click a card to open that story's board.

Each card has a **Delete** button (press it twice). A deleted story goes to **Recently deleted** at the bottom of the home screen, where it can be restored; right after deleting there is also an Undo.

The **Library** tab next to it holds what you can reuse in any story:

| Section | How things get there | How to reuse them |
|---|---|---|
| Characters | "To library" on a character in a story's Characters tab (keeps look, voice and picture) | "＋ From library…" in another story's Characters tab, or ask in the chat |
| Music | "Music to library" in a story's Sound tab | "Music from library…" in another story's Sound tab |
| Skills | Written under Skills inside any story | The chat uses them by itself |

A library character is copied into the story. Changing it later in the library does not change stories that already use it.

## 2. Add a story

Press **＋ Add story** on the home screen and give the basics:

- **Title**
- **What happens** (the only field you must fill)
- **Main characters**, **Where it happens**, **Mood**, **Length**

Press **Create story**. You land on the new story's board, and the chat shows the writing and building progress. You can also type `New story: <idea>` in any chat.

## 3. The story board

![The story board: menu, film and chat, with a request, a progress checklist and a reply appearing](img/story-board.svg)

| Area | What it is for |
|---|---|
| **Top bar** | ← Stories (back to home), Undo, Story book, Immersive 3D, Before / after, Play, Rebuild preview, Share, Render video, and 🎨 Colours at the far right (also on the home screen) |
| **Left menu, Studio** | People (characters built from a photo, video or camera), Skills |
| **Left menu, This story** | Script, Characters, Sound, Share, Usage, Code |
| **Middle** | Progress bar, the film or a preview frame, the strip of frames, the timeline |
| **Right** | The one chat: requests, progress, replies and problems all appear here |

Drag the right edge of the menu or the left edge of the chat to resize the panes. Double-click an edge to reset it.

### Ask for changes in the chat

Type or dictate what you want, in your own words: "make it night time", "give Luna a red scarf", "add a second verse to the song".

- **Point at something first:** click a line on the timeline, a frame or a character's "Ask about" button, then type. The chat knows what you mean by "this".
- **Attach an example:** press 📎 Attach, paste, or drop a file on the chat box.

  | You attach | What the chat agent gets |
  |---|---|
  | Picture | The picture, which it can look at |
  | Video | Up to six still frames from the clip |
  | Sound | The file, copied into the story's sounds. It cannot listen to it, so describe it in words |
  | PDF or text file | The document |

- **Send while it is busy:** the message waits in line and runs when the current work ends. Each waiting message has a Remove button.
- **Undo:** every chat change can be undone with "Undo this change" or ↶ Undo. Before / after shows frames side by side.

### Watch the progress

Each request runs the same steps, shown as a bar above the film and a checklist in the chat, with a percentage and the time left: writing, voices and sound, character pictures, building the scene, preview frames, draft video, immersive 3D.

### Edit by hand (optional)

| Tab | What you can change |
|---|---|
| Script | The lines, who speaks them, the pauses |
| Characters | Type, colours, size, hair, outfit, extras, a real person's face |
| Sound | Your own sounds (file or microphone), music style and key, voices, sound effects |
| Share | Versions for YouTube, Shorts, Instagram reel and post, with captions |
| Usage | Tokens, cost and time of each chat request |
| Code | The story's `scene.py`, for people who want to see it |

## 4. Immersive 3D

**Immersive 3D** plays the story inside its set, in the browser, with voices and music. You can orbit the camera or follow the film's own camera. **Move characters** lets you drag a character to a new spot on the ground; the studio then rebuilds the scene with that character moved.

## 4b. Story book

**📖 Story book** (top bar, or "Read as a book" on a story's card) turns the story into a 3D book the reader takes part in:

- **Pages:** each spoken line is a page. It is read aloud inside the 3D set while the words light up, then the book waits. Turn pages with the buttons or the arrow keys; "turn pages for me" does it for you.
- **Play a part:** choose a character and the book stops reading that character's lines. On those pages it says "Your turn" and waits for you to read them aloud.
- **Tap a character** to hear what they last said. Switch the film camera off (top) to look around the set yourself.
- **The end:** if a local helper model is downloaded (see Models), the last page asks three questions about the story.

## 4c. Models

The **Models** tab on the home screen is the local model garden. It shows this computer's graphics card and how full it is, the open models that fit on it, and which are downloaded and running. Text models (such as Gemma) can be downloaded there with one button; they run through Ollama, which the studio keeps in your home folder. The downloaded helper model powers "✨ Suggest the basics" in the add-story form and the story book's questions, on this computer only. Voice, music, picture and 3D models are listed so you can see what fits, but are not connected yet.

## 5. Render and share

- **● Render video** makes the full-quality MP4 with sound.
- **Share** makes versions shaped for YouTube (wide), Shorts and Reels (vertical) and Instagram posts (square), each with a caption.

## Voices

| Engine | What it is | Needs |
|---|---|---|
| Piper | Natural voices, offline | Installed by `storyforge setup` |
| Flite | Synthetic voices, offline | Usually already on Linux |
| ElevenLabs | Cloud voices from your own account | Your key in `~/.config/storyforge/elevenlabs_key`. The words of each line are sent to ElevenLabs and use your credits; each line is cached so rebuilds do not pay twice |

Pick an engine per voice in the Sound tab, or ask in the chat.

## Privacy

Rendering, voices (Piper, Flite) and music all run on your computer. These things leave it:

- **Chat requests** go to Anthropic through Claude Code.
- **Dictation** sends microphone audio to your browser's speech service.
- **ElevenLabs lines**, only if you choose that engine.
- **Two libraries** are downloaded by the page: the 3D viewer and the face and body tracker. Your photos and video are processed in the browser and are not uploaded.

`avatars/` (people built from photos) and `attachments/` (chat examples) are never committed to git.

## Command line

Everything the studio does is also a command. `uv run storyforge <command>`:

| Command | What it does |
|---|---|
| `setup`, `doctor` | Check the computer; list voices |
| `new <name>` | Start a story from the template |
| `voices <story>` | Make voices, music and sound effects |
| `cast <story>` | Render the character pictures |
| `build <story>` | Build the Blender scene |
| `stills <story> 1,240` | Render preview frames |
| `draft <story>` | Quick low-resolution video with sound |
| `render <story>` | Final MP4 |
| `make <story>` | voices + build + render |
| `export <story> reel` | Version for a platform, with caption |
| `model <story>` | 3D file for Immersive mode |
| `pack <story>` | One file to send a story to someone |

See [architecture.md](architecture.md) for how it works inside.
