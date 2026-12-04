# The character library

A character is made once and reused in any story: a film, a story book, a cinematic story or a kind a skill adds.
This page covers the Characters page in the studio, the `character` command, what is stored where, and what leaves
your computer.

Open it from **Library → ＋ Make or edit characters** on the studio's home screen, or at http://127.0.0.1:8765/characters.

## Sample characters

Six characters come with story-forge, each with a look, a description and a voice, ready to put into any story:

![The six sample characters](img/characters.png)

| Character | Body | Voice | Shows |
|---|---|---|---|
| Captain Marigold | Grandpa, broad, with beard, cap and scarf | Alan, slow and deep | Extras and build on a person |
| Mira the Inventor | Girl, slim, with ponytail, glasses and backpack | Amy, pitched up | A child's voice from pitch |
| Nana Rose | Grandma in a dress, with glasses and scarf | Jenny, a little slower | An older, calm voice |
| Bolt | Little robot | Lessac, pitched up | A non-human body |
| Pepper | Dog | Ryan, high and quick | An animal |
| Rusty the Red Panda | Cat body, recoloured | Amy, pitched up | Pulled from Wikipedia, with the picture's credit and licence under "source" |

Their records and portraits are in `library/characters/`. The 3D model and the cut-out picture are built on your
computer, not stored in git: open a sample and press **Save & update pictures** once (or run
`python3 -m storyforge character picture <id>`) to walk around it in 3D. Until then the 3D view shows the portrait
as a flat card. Change or delete the samples freely; they are ordinary characters.

## What a character is

| Part | What it is for |
|---|---|
| Name, About, What they look like | Plain words. Story chats write the character's lines from "About"; 2D and hand-drawn stories draw from "What they look like". |
| 3D body | A jointed body (man, woman, boy, girl, grandpa, grandma, cat, dog, rabbit, robot, baker, heroes) with colours, hair, outfit, build and extras. It walks, talks and acts in films. |
| 3D model | A `.glb` mesh: your own, or the one the studio exports from the 3D body. Story books load it; films use it as a statue. |
| 2D picture | Your own drawing, or the cut-out the studio renders on a clear background. Story books show it; films stand it up as a flat card. |
| Voice | A Piper, Flite or ElevenLabs voice with speed and pitch. It goes into a film with the character. |
| Reference pictures | Uploads, video frames and web pictures. The assistant designs from them; they are not put into stories. |

The chips under the 3D view show which of these a character has.

## Making a character

| Way | How |
|---|---|
| Talk it through | **＋ New character**, say who they are, keep "Let the assistant design them" ticked. Or type in the chat with no character open. |
| Pictures or a video | Add them in the New character form, or attach, paste or drop them on the chat. A video gives six frames. |
| From the web | Type a name under **From the web** and press **Bring in** on a result. Or paste a direct link to a picture or a `.glb` under "Pictures and models". |
| By hand | Choose a Type under "3D body", set the colours and shape, press **Save & update pictures**. |
| Your own art | **Set 2D picture…** (a PNG with a clear background works best) or **Set 3D model (.glb)…**. |
| From a story | "To library" on a character in a story's Characters tab. |

Each character has its own chat. The assistant can simply talk about the character, or change it: it edits the
record, has Blender build the pictures again, looks at the portrait and reports back. It says what the chosen body
could not show (a cat body has three colours, so a red panda's tail rings stay in the written description only).

## Seeing it in 3D

The **3D** view shows the character on a floor you can walk around: drag to orbit, scroll to come closer.

- **Turn** spins it slowly. **Stand beside** puts you at eye height next to it. **Full screen** fills the screen.
- **Enter VR** appears only when the browser reports a headset. You then stand two metres in front of the character.
- A character with only a 2D picture stands in the room as a flat card.

The view loads its 3D library (three.js) from the internet, as the story books do, so it needs a connection.

## Voices and ElevenLabs

Choose an engine and a voice, adjust speed and pitch, and press **Listen**. Piper and Flite run on this computer.

With an ElevenLabs key there are three more ways to get a voice, under "Make a voice for this character with ElevenLabs":

| Tool | What it does | What it costs |
|---|---|---|
| Design voices | Makes a few voices from a description; you listen and keep one | Credits for the tries; keeping one adds it to your account |
| Voice library | Searches the voices other people share; "Use this voice" adds one to your account | Some voices need a paid plan |
| Copy this voice | An instant copy of a real voice from recordings (a minute or more of clear speech) | Your recordings are sent to ElevenLabs |

Each runs only when you press its button. Copying a voice needs the box ticked that says the voice is yours or its
owner has agreed. To set ElevenLabs up, put your key on the first line of `~/.config/storyforge/elevenlabs_key` (or
set `ELEVENLABS_API_KEY`) and start the studio again.

These three tools follow ElevenLabs' published API but were written without a key to test against. If one fails,
the studio shows ElevenLabs' own message.

## Using a character in a story

Under **Use in a story**, choose the story and press **Add to story**. What arrives depends on the kind of story:

| Story kind | What it gets |
|---|---|
| Film | A cast entry with the 3D body and the voice. With no body, the model comes in as a statue (`"kind": "file"`); with only a picture, as a standing card (`"kind": "picture"`). |
| Story book, or a skill's page | `char_<id>.png` (the picture) and `char_<id>.glb` (the model) copied into the page folder, and an entry under `"characters"` in `story.json`. |
| Cinematic | An entry under `"characters"` in `story.json` with the description and the pictures to look at. The film draws the character in its own style. |

Adding a character to a story does not yet put it on screen. Leave "and ask that story's chat to bring them in"
ticked and the story's own chat does that next; otherwise tell that chat what the character should do.

The character is copied in. Changing it later in the library does not change stories that already use it.

## The command line

```
python3 -m storyforge character list                     every character and the forms it has
python3 -m storyforge character show <id>                its record, files and reference pictures
python3 -m storyforge character new "<name>" --about ".."
python3 -m storyforge character picture <id>             Blender: portrait, cut-out and 3D model
python3 -m storyforge character use <id> <story>         put it into a story of any kind
python3 -m storyforge character web "<who or what>"      search Wikipedia
python3 -m storyforge character web "<title>" --pull     make a character from that page (--into <id> adds to one)
python3 -m storyforge character pull <id> <link>         keep the picture or .glb behind a direct link
python3 -m storyforge character delete <id>
```

The studio's chat agents use the same commands, following `.claude/skills/character/SKILL.md`.

## Where things are kept

| Path | Holds | Committed to git |
|---|---|---|
| `library/characters/<id>.json` | The record: name, about, appearance, body, voice, source | Yes |
| `library/characters/<id>.png` | The portrait | Yes |
| `library/characters/<id>/refs/` | Reference pictures | No |
| `library/characters/<id>/model.glb`, `art.png` | A model or picture you supplied | No |
| `library/characters/<id>/view.glb`, `sprite.png` | The 3D model and cut-out Blender builds | No |
| `library/characters/<id>/chat.json` | The character's conversation | No |

The folder is kept out of git because it can hold people's photos. The code is `storyforge/charfiles.py` (the
library), `characters.html` and `character_view.html` (the page and the 3D view), and `build_character` in
`storyforge/bl/run.py` (the Blender build).

## What leaves this computer

| Action | What is sent, and where |
|---|---|
| Looking a name up | Your search words, to Wikipedia |
| Bringing in a link | A request to that address. Only public `http(s)` addresses are allowed, and only pictures and `.glb` files are kept. |
| The 3D view | A request for three.js to the jsDelivr CDN |
| Chat | The request, the character's record and its reference pictures, to the AI agent you chose |
| ElevenLabs | The text to speak, a voice description, or your recordings, only on your button press |

Everything else stays on this computer.

## Rights

A picture pulled from the web is a reference to design from. Its credit and licence are kept with the character and
shown under "Who they are"; check them before sharing a story that shows the picture itself. A character that is a
known figure from a film, a comic or a game belongs to its owner: fine for your own stories, yours to check before
sharing them.
