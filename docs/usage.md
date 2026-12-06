# Using story-forge

story-forge turns a story idea into a narrated 3D film. You work in a browser studio and say what you want in a chat; the studio writes the script, builds the scene in Blender and shows you the result.

![Six steps from home screen to finished film, lighting up in turn](img/usage-flow.svg)

## Start the studio

```
uv run storyforge setup      # first time on a new computer: checks Blender, installs voices and the Antigravity agent
uv run storyforge studio     # opens http://127.0.0.1:8765
```

You need Blender installed and the chat's agent signed in: Antigravity, which `setup` downloads (`agy` in a terminal, with a Google account), or Claude Code (`claude`). Chrome or Edge is best: dictation only works there.

## The welcome

The first time the studio is opened it plays a short animated welcome: six scenes that say what story-forge is and
what it can do, staged in depth so the view flies from one scene into the next and leans with the pointer.
**Skip** (top right) or Esc closes it at any moment and opens the studio; a click, the arrow keys or the bars at the
bottom move through it. It plays once. To see it again, press **? Guide** on the story list and then **▶ Welcome**.
It has music, made in the browser itself. A browser only lets a page make sound after a click or a key press, so
the music starts on your first one; the **Sound** button beside Skip turns it off and remembers that. With "reduce motion" set on the computer it changes scenes with a plain fade.

## The guide

The first time you see each screen (the story list, an open story, the Characters page, the Scenes page) a short tour starts by itself:
it lights up one control at a time and says what it is for. **Next** and **Back** (or the arrow keys) move through it;
**Skip** or Esc closes it. Press **? Guide** in the top bar to take the tour of the current screen again. The steps are
in `storyforge/guide.js`.

## 1. Home: your stories and your library

The studio opens on **Stories**: every story as a card with a picture, its title and its size. Click a card to open that story's board.

Each card has a **Delete** button (press it twice). A deleted story goes to **Recently deleted** at the bottom of the home screen, where it can be restored; right after deleting there is also an Undo.

The **Library** tab next to it holds what you can reuse in any story:

| Section | How things get there | How to reuse them |
|---|---|---|
| Characters | "To library" on a character in a story's Characters tab (keeps look, voice and picture) | "＋ From library…" in another story's Characters tab, or ask in the chat |
| Scenes | Built on the Scenes page: a place with characters from the library standing in it | "Use in a story" on the Scenes page, or ask in the chat ("start from the park scene in the library") |
| Music | "Music to library" in a story's Sound tab | "Music from library…" in another story's Sound tab |
| Skills | Written under Skills inside any story | The chat uses them by itself |

A library character is copied into the story. Changing it later in the library does not change stories that already use it.

### Characters: made once, used in any story

**＋ Make or edit characters**, at the top of the Library's Characters section, opens the character library's own page. A character there is more than a look: it has who they are, what they look like in words, a voice, and up to three forms (a 3D body that acts in films, a 3D model, a 2D picture).

| You want to | Do this |
|---|---|
| Make one by talking | Press **＋ New character**, say who they are, and leave "Let the assistant design them" ticked. Or just type in the chat on the right. |
| Make one from pictures or a video | Add them in the New character form, or drop them on the chat. A video gives six frames. They stay on this computer. |
| Pull one from the web | Type a name under **From the web**. The studio looks it up on Wikipedia (your search words are sent there) and brings back who they are and a picture to design from, with the picture's credit and licence. You can also paste a direct link to a picture or a `.glb` model. |
| Use your own drawing or model | **Set 2D picture…** (a PNG with a clear background works best) or **Set 3D model (.glb)…** |
| See them in 3D | The **3D** view: drag to walk around them, **Stand beside** for eye height, **Full screen** to fill the screen. With a headset connected, **Enter VR** appears. The view loads its 3D library from the internet. |
| Give them a voice | Choose an engine and a voice and press **Listen**. With an ElevenLabs key you can also design a voice from a description, pick one from the ElevenLabs voice library, or copy your own voice from recordings. Those use your ElevenLabs credits, and each asks before it does. |
| Put them in a story | **Use in a story**: choose the story and press **Add to story**. A film gets the 3D body (or the model, or the picture as a standing card); a story book gets the cut-out picture and the model as files; a cinematic story gets the description and pictures to draw from. Leave the box ticked to have that story's chat bring them in. |

A character that is a known figure from a film, a comic or a game belongs to its owner: fine for your own stories, yours to check before sharing them.

The full guide, with the command line, where files are kept and what leaves this computer, is in [characters.md](characters.md).

### Scenes: a place with your characters in it

**＋ Build or edit scenes**, at the top of the Library's Scenes section, opens the scene library's own page. A scene is a place (a park, a street, a forest clearing, a cookie shop, a kitchen, a bedroom, a moon or an empty stage), a time of day, and characters from your library standing in it.

| To do this | Do this |
|---|---|
| Build one by talking | Press **＋ New scene**, say what the place is, and leave "Let the assistant set it up from this" ticked. |
| Place people yourself | Under "Who is here", choose a character and press **Add to scene**, then drag them on the floor plan and drag their small dot to turn them. The keyboard works too: arrow keys move, `[` and `]` turn. |
| See the result | Press **Save & update picture**. The 3D view lets you walk around; **Stand inside** puts you in front of the characters. |
| Start a story from it | Under "Use in a story", choose the story and press **Add to story**. |

The full guide is in [scenes.md](scenes.md).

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
| **Top bar** | ← Stories (back to home), Undo, Versions, Before / after, Play, Rebuild preview, Share, Render video, and ? Guide and ⚙ Settings at the far right (also on the home screen) |
| **Left menu, Studio** | People (characters built from a photo, video or camera), Skills |
| **Left menu, This story** | Script, Characters, Sound, Share, Usage, Code |
| **Middle** | Progress bar, the film or a preview frame, the strip of frames, the timeline |
| **Right** | The open story's own chat: requests, progress, replies and problems for that story appear here. Each story keeps a separate conversation; Clear empties only the open one |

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

Each request runs the same steps, shown as a bar above the film and a checklist in the chat, with a percentage and the time left: writing, voices and sound, character pictures, building the scene, preview frames, draft video.

### Edit by hand (optional)

| Tab | What you can change |
|---|---|
| Script | The lines, who speaks them, the pauses |
| Characters | Type, colours, size, hair, outfit, extras, a real person's face |
| Sound | Your own sounds (file or microphone), music style and key, voices, sound effects |
| Share | Versions for YouTube, Shorts, Instagram reel and post, with captions |
| Usage | Tokens, cost and time of each chat request |
| Code | The story's `scene.py`, for people who want to see it |

## 4b. The kinds of story

Films (also as Claymation), story books and cinematic stories are built in, and a skill can add more, as the pixel, life story, shadow puppet, whiteboard and map story skills do. You choose the kind under "What kind of story" when you add a story, and each kind has a template saved as a skill, so every new story of that kind starts the same way.

| Kind | What it is | Its template skill | Where it lives |
|---|---|---|---|
| **Film** | A narrated 3D animated film you watch, rendered by Blender | `film-story` | `stories/<name>/story.json` and `scene.py` |
| **Story book** | An interactive 3D web page you steer, tap and take part in | `story-book`, with the starter page `storyforge/template_book/index.html` | `stories/<name>/page/`, starting at `index.html` |
| **Claymation** | A film shown as stop-motion clay: lumpy matte clay, movement held for two frames, soft table-top light | `clay-story` (it is a film with `"style": "clay"`) | The same files as a film |
| **Tech timeline** | A 3D technology history explainer: objects along a glowing timeline, one camera, labels, exploded views, cited research | `tech-timeline-explainer-video` | A film's files, with `research.md` and `narration.txt` |
| **Presentation** | A slide deck made by chat and in a slide editor: nine styles, templates, pictures, video, SVG animation, narration and music; plays step by step or by itself; exports PDF, PowerPoint, video | `presentation` | `stories/<name>/page/`, the words in `deck.js` |
| **Pixel story** | A narrated retro pixel-art video with chiptune music, drawn in Python | `pixel-story-video` | `stories/<name>/film/` (the drawing code) and `page/` (the video built from it) |
| **Life story** | A narrated dark cartoon documentary with chapter cards, maps and evidence boards, drawn in Python | `detailed-animation2` | As a pixel story |
| **Shadow puppet** | A narrated shadow play: jointed black silhouettes on a glowing paper screen, drawn in Python | `shadow-puppet` | As a pixel story |
| **Whiteboard** | A narrated explainer in which a marker drawing draws itself as the narrator speaks, drawn in Python | `whiteboard-story` | As a pixel story |
| **Map story** | A narrated vertical map explainer: a flying camera, countries that light up on their word, pins, numbers and captions, drawn in Python from public-domain borders | `map-story` | As a pixel story, plus `film/research.md` |
| **One a skill adds** | Whatever that skill makes, as a web page | The skill itself, marked `makes: <name>` | `stories/<name>/page/`, starting at `index.html` |
| **Cinematic** | A short hand-drawn 2D animated film (ink lines, cel shading, painted backgrounds), drawn in code, with music, effects and optional narration | `cinematic-story`, with the starter project `storyforge/template_cinematic/` | `stories/<name>/cinematic/` (the drawing and sound code) and `stories/<name>/page/index.html` (the film built from it) |

The skills are in `.claude/skills/` and show in the Skills list. Edit them there, or ask in the chat, to change how every future story of that kind is made.

**Adding your own kind of story**

A skill can add a kind of its own: a comic strip, a slide show, a quiz, a poster, anything that can be shown as a web page.

- **In the studio:** open Skills inside any story, write the skill, and fill in "Does it make a new kind of story?" with a short name such as Comic strip. Or ask in the chat: "add a skill for making comic strips".
- **From a packaged skill:** choose its `.zip` under "Or bring in a skill someone packaged", or run `python3 -m storyforge skill add <zip or folder> --makes "Comic strip"`. Only its text, picture and sound files are kept, nothing in it is run, and a skill is instructions the assistant will follow: only bring in skills you trust.
- **Using it:** the name then appears under "What kind of story" when you add a story (`python3 -m storyforge new <name> --kind <skill>` from a terminal). The story is the page `stories/<name>/page/index.html`, played as it is, and the chat follows that skill for it.
- **In the skill's file** this is one front-matter line, `makes: Comic strip`. If the skill's folder holds `template/` with an `index.html`, new stories of the kind start as a copy of it (keep its files in that one folder).
- **Limits:** the result has to be a web page, and the studio's chat can only edit files and run `python3 -m storyforge` commands. A skill that needs its own tools (as the cinematic one did) needs code added to story-forge, in a terminal with Claude Code.

**Claymation**

- **Make one:** press ＋ Add story and choose Claymation, or run `python3 -m storyforge new <name> --clay`. It is made and changed exactly like a film.
- **Switch a film:** open the film, go to Sound, and set **The film's look** to Claymation or Standard, then Save sound settings. The preview is rebuilt in the new look. Every character, set and library scene works in both.
- **Fine tuning:** optional `"clay": {"step": 2, "boil": 1, "bump": 1, "dof": true, "blur": 1, "sss": false}` in `story.json`. A film with burned-in subtitles has no depth of field.
- **Cost:** a clay film renders about 1.4 times as slowly as the same film in the standard look.
- **Finished example:** `showcase/the_last_biscuit.mp4` (54 s).

**Stories drawn in Python (pixel, life story, shadow puppet, whiteboard, map story)**

- **Make one:** press ＋ Add story and choose the kind, or run `python3 -m storyforge new <name> --kind <skill>` with `pixel-story-video`, `detailed-animation2`, `shadow-puppet`, `whiteboard-story`, `map-story` or `trailer` (a fast showreel cut from your finished stories).
- **Its commands:** `python3 -m storyforge pyfilm <name> voice` (speak the lines and time them), `cast` (a sheet of the characters or pictures), `stills 4,12.5,30` (a contact sheet of those seconds) and `render` (the video, its poster and the page that plays it).
- **Change it:** ask in the chat. The words are in `film/script.json`; the pictures are Python in `film/video.py`.
- **What it needs:** uv. No Blender and no browser. The first run lets uv fetch Pillow, numpy and ffmpeg into its cache.
- **Finished examples:** `stories/the_wooden_horse` and `stories/the_two_minute_rule` (pixel), `stories/anansi_and_the_pot_of_wisdom` (shadow puppet), `stories/how_a_robot_learns_to_walk` (whiteboard), `stories/the_kingdom_in_the_sky` (map story), `stories/nvidia_scam_or_real` (life story) and `stories/story_forge_trailer` (a trailer for story-forge itself).

**Tech timeline**

- **Make one:** press ＋ Add story and choose Tech timeline, or run `python3 -m storyforge new <name> --timeline`.
- **In chat** the assistant stops for your approval at each stage; asking for an example or a draft goes straight through and states its choices.
- **Sources:** `research.md` holds every figure with its link, and `narration.txt` the words to read if you record them yourself. The studio's chat may not be allowed to search the web, in which case it marks facts as unverified. Check the research before publishing.
- **Limits:** clean real-time 3D, not photoreal; no smoke, fluid, cloth or crowds.

**Presentations**

- **Make one:** press ＋ Add story, choose Presentation, optionally pick a template and a starting style, and say who it is for and what it is about. Attach a document or notes and the chat builds the deck from them. Give it your own facts and pictures; it is told not to invent any. Or open **Templates** (Library, Skills) and press Use.
- **Edit it like a slide program:** a deck opens in the slide editor. Slides are down the left (drag to reorder, duplicate, delete); click any words on the slide to change them; drag, resize and turn text boxes, pictures and drawings; notes go under the slide. On the right are the chat (it knows which slide is open), the slide's fields, the selected thing's settings and the deck's settings. Undo covers your changes and the chat's.
- **Add things:** the toolbar adds slides and layouts (17, including chart, table, video, quiz and poll), text, pictures (yours, or a library character or scene), videos (yours, or a clip cut from a finished story), animated drawings (twelve ready-made, an SVG file, or one the chat draws), and shapes. Drop or paste a picture straight onto the slide. For a chart or table, paste rows from a spreadsheet.
- **Movement:** each thing can arrive by an animation, keep moving, and wait for a click; slides change by fade, slide, zoom, flip, cube or morph (things with the same name glide between slides).
- **Sound:** Sound in the toolbar reads every slide's notes aloud with a Piper voice, and puts music under the deck (a built-in style or your own file). Nobody can hear it from the command line: play the deck with sound on.
- **Present:** ▶ Present to click through; ▶ Play by itself for a narrated deck that advances alone (it can loop for a screen left running). Keys: arrows and space move; **A** plays or pauses; **M** sound; **G** all slides; **S** styles; **F** full screen; **P** presenter view with notes, timer and rehearsal times; **D** pen; **L** laser pointer; **B** black screen; **?** lists them.
- **Brand:** your main colour, lettering and logo go over any style; keep them once as your brand kit and put them on any deck.
- **Export:** PDF, PowerPoint (editable in a plain look, or exact pictures), a narrated MP4 video, and one `.html` file that plays anywhere without the internet. From a terminal: `uv run storyforge deck <name> pdf | pptx | video | single`.
- **Templates:** eight come with it (pitch deck, lesson, project update, product launch, research talk, portfolio, workshop, photo story). Keep any deck as a template from Export, or add a `.zip` on the Templates page; only slides and media are taken from a zip, never code.
- **Not checked:** the PowerPoint file has not been opened in PowerPoint, and the narration and the video have not been listened to or watched by a person.
- **What it needs:** a browser to play it; uv and Chrome or Chromium to check and export.
- **Finished example:** `stories/tell_it_your_story` (narrated, with music).

**Cinematic stories**

- **Make one:** press ＋ Add story, choose Cinematic, and say who it is about, where and what happens. From a terminal: `python3 -m storyforge new <name> --cinematic`.
- **Play it:** the story board plays the built page: click it or press space (sound on), arrow keys step a frame.
- **Its commands:** `python3 -m storyforge cine <name> build` (rebuild the page), `audio` (narration, score and effects), `stills 1,4.5,9` (pictures at those seconds, in `build/stills/`), `design` (a design sheet) and `render` (the MP4 in `build/`; add `--draft` for half size).
- **Change it without code:** under the film, open **Voice-over, look and sound**: the narrator's voice, pace and pitch (Listen plays a sample), what each line says, whether the words show on screen, the look of the whole film (Painted, Vivid, Faded, Sepia, Ink, Dusk) and the volume of voice, music and effects. Save and rebuild makes the sound and the page again; Undo brings the old one back. Anything else (new shots, different music) is a request for the chat.
- **The video file:** press ● Render video under the film (about a minute), then ⬇ Download video. A note says when the film has changed since the file was made.
- **What it needs:** uv and Chrome or Chromium. No Blender. The first run of `audio`, `stills` or `render` lets uv fetch numpy, scipy, a browser driver and ffmpeg into its cache (about 100 MB).
- **Finished examples:** `stories/einstein_inventions` (the model for the kind), `stories/how_ww2_was_won` (ten shots of history, with sea, weather and soldiers) and `stories/bhagavad_gita` (thirteen scenes, twelve named characters, narrated and titled in Hindi). Open any of them from Stories and press play.
- **Another language:** ask for it in the chat ("make the narrator speak Hindi in a soft, slow voice"). The narration, subtitles and on-screen words are translated, the scenes are re-timed to the new lines, and the voice has to be one Piper offers for that language: `uv run storyforge doctor` lists the ones installed. A new voice is a download of about 60 MB into your home folder, so the assistant says so first. Check a translation with someone who speaks the language.

**Story books**

- **Make one:** press ＋ Add story, choose Story book, and say what happens. The studio copies the starter page and the agent writes your story into it.
- **Bring in a finished one:** in the same form, choose the page's `.html` file (with any `.js` files it uses) under "Or bring in a finished story book". Only bring in pages you trust.
- **Play it:** the story board shows only the story book and the chat. ⛶ Full screen fills the screen. A story book has no film, script or timeline.
- **Change it:** ask in the chat. The agent edits the page itself, and Undo puts it back.
- **Card picture:** an optional `poster.jpg` in the page folder.
- **As its own app:** `python3 -m storyforge app <name>` adds the story to the desktop's application menu (Linux); opening it plays the story in its own window, with no studio around it. `python3 -m storyforge play <name>` does the same once from a terminal. It is served to this computer only. `app <name> --remove` takes it off the menu.

Pages are served from their own address (the studio's port plus one), separate from the studio. A page that loads its 3D library or fonts from the internet needs a connection to run. `python3 -m storyforge look <name> --press "#bStart"` opens a story book unseen, saves a picture of it and lists its errors; the agent uses it to check its work.

## 4b-2. Versions and Undo

**🕘 Versions** in the top bar keeps copies of a story, for both kinds. It is one list with two sorts of entry.

- **Versions you save:** press Save version to keep the story as it is now (a film's script, scene and sounds; a story book's page). Name it or leave the name empty. These live in `stories/<name>/versions/` and travel with the story in git.
- **Versions kept automatically:** the studio keeps one before every chat change and before every "go back". The latest twenty are kept, on this computer only. **↶ Undo** simply goes back to the one from before the last chat change.
- **Go back to this:** makes the story what it was in that version. A film's preview is rebuilt afterwards; a story book changes at once.
- **Delete:** removes a version; press twice to confirm.

## 4c. Models

**⚙ Settings** (top right) has three sections: Appearance (background and highlight colour), Guide and welcome (play either again), and AI models on this computer, the local model garden. It shows this computer's graphics card and how full it is, the open models that fit on it, and which are downloaded and running. Text models (such as Gemma) can be downloaded there with one button; they run through Ollama, which the studio keeps in your home folder. The downloaded helper model powers "✨ Suggest the basics" in the add-story form and the story book's questions, on this computer only. Voice, music, picture and 3D models are listed so you can see what fits, but are not connected yet.

## 5. Render and share

- **● Render video** makes the full-quality MP4 with sound.
- **Share** makes versions shaped for YouTube (wide), Shorts and Reels (vertical) and Instagram posts (square), each with a caption.

## Posts for YouTube and LinkedIn

Under every open story there is **Posts: title, description and hashtags for YouTube and LinkedIn**. Type your own, or press **Write them for me**
and the assistant writes them from the story (its script and its research notes; it does not look anything up unless you ask). Change what you
like, press **Save**, and use the **Copy** buttons to paste each block on the site. They are kept with the story, in `"posts"` in its `story.json`.

## Voices

| Engine | What it is | Needs |
|---|---|---|
| Piper | Natural voices, offline | Installed by `storyforge setup` |
| Flite | Synthetic voices, offline | Usually already on Linux |
| ElevenLabs | Cloud voices from your own account | Your key in `~/.config/storyforge/elevenlabs_key`. The words of each line are sent to ElevenLabs and use your credits; each line is cached so rebuilds do not pay twice |

Pick an engine per voice in the Sound tab, or ask in the chat.

### The voice library

Library, Voices (the `/voices` page) keeps voices you want to reuse. A library voice is a speaker with a pace and a pitch, and it is offered
wherever a voice is chosen, as "Library: name".

- **Add, change, delete:** choose a language and a speaker, move Pace and Pitch, press Listen, then Add to the library.
- **Your own recordings:** Add a recording or Record on a voice keeps a sound file with it. A recording does not speak new words by itself; it is
  there to listen to, and it is what ElevenLabs copies a voice from if you choose to.
- **Ask the assistant:** describe the voices you want. It makes them from the voices on this computer. It never downloads and never uses ElevenLabs.
- **ElevenLabs:** design a voice from a description, take one from their voice library, or copy your own voice. Each button uses your credits or
  changes your account, so nothing happens without your press.
- **Command line:** `uv run storyforge voice list | languages | show <id> | new "<name>" --engine piper --voice <voice> | set <id> | sample <id> | delete <id>`.

### Other languages

The Voices page lists 27 languages with natural voices that run on this computer. Press Get beside a voice to download it into your home folder
(roughly 20 to 120 MB each). Under Add story, choose the Language: the studio writes the lines, captions and titles in it and uses a voice that
speaks it. A language with no voice here is greyed out until you get one (or set up ElevenLabs, whose voices speak most languages).

## AI agents

The chat's work is done by a coding agent. Settings, AI agents shows Claude Code, Codex, Gemini and Antigravity: which are installed, which are switched on,
which is used first, and the model each uses (empty leaves the choice to the tool). Under "Who does what" each kind of work (stories, characters, scenes, voices) can be given its own agent; the list above each chat starts on that choice. The same from the command line:

```
uv run storyforge agent list
uv run storyforge agent install codex      # needs npm; goes into your home folder
uv run storyforge agent enable codex
uv run storyforge agent install antigravity   # Google's own installer (needs curl and bash); it also adds a PATH line to your shell profile
uv run storyforge agent models             # the models each tool says it offers (Gemini cannot list its own)
uv run storyforge agent model claude opus  # or: agent model claude   (back to the tool's own choice)
uv run storyforge agent default claude
uv run storyforge agent use character claude   # Claude Code designs characters; kinds of work: story, character, scene, voice
uv run storyforge agent use character          # back to the one used first
```

Sign in to each tool once in a terminal (`claude`, `codex login`, `gemini`, `agy`). The studio never signs in for you.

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
| `pack <story>` | One file to send a story to someone |

See [architecture.md](architecture.md) for how it works inside.
