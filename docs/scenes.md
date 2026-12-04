# The scene library

A scene is a place with your characters already standing in it. You build it once and start any story from it: a
film, a story book, a cinematic story or a kind a skill adds. This page covers the Scenes page in the studio, the
`scene` command, what is stored where, and what leaves your computer.

Open it from **Library → Scenes → ＋ Build or edit scenes** on the studio's home screen, or at
http://127.0.0.1:8765/scenes.

## Sample scenes

Four scenes come with story-forge, built from the sample characters in the [character library](characters.md):

![The four sample scenes](img/scenes.png)

| Scene | Built on | Who is in it | Shows |
|---|---|---|---|
| Evening in the Park | Park, evening | Mira the Inventor, Nana Rose, Pepper | A time of day, and two people turned towards each other |
| Outside the Cookie Shop | Cookie shop | Captain Marigold, Bolt | People placed around a building and its furniture |
| Heroes on Main Street | Street | Captain America, Iron Man, Thor | Hero figures, and a group on a long, narrow place |
| Curtain Call | Empty stage | Nine characters in two rows | A large group, small ones in front and tall ones behind |

Their records and pictures are in `library/scenes/`. The 3D model of each scene is built on your computer, not
stored in git: open a sample and press **Save & update picture** once (or run
`python3 -m storyforge scene picture <id>`) to walk around it in 3D. Until then the page shows the picture. Change
or delete the samples freely; they are ordinary scenes.

## What a scene is

| Part | What it is for |
|---|---|
| Name, What this place is | Plain words. Story chats start from the description: the place, the moment, who is doing what. |
| Built on | One of eight places: park, street, forest clearing, cookie shop, kitchen, bedroom, moon, empty stage. |
| Time of day | Day or evening for the park, the street and the forest. The other places have one time (the bedroom is always night). |
| Who is here | Characters from your character library, each with a spot on the floor and a direction to face. Twelve at most; each character once. |
| Picture | A still of the place with everyone in it, taken from the front and a little to one side. |
| 3D model | The whole place with its characters, to walk around here and to load in a story book. |

A scene remembers who is in it, not how they look. Change a character on the Characters page, press **Save &
update picture** on the scene, and the scene shows the change. A character deleted from the library stays listed
in the scene, marked as missing, and is left out of the picture.

A scene has no objects of its own yet. What stands in a place is what the place comes with (the park's bench, the
kitchen's table). A film can add objects after the scene is brought in.

## Building a scene

| Way | How |
|---|---|
| Talk it through | **＋ New scene**, say what the place is, keep "Let the assistant set it up from this" ticked. Or type in the chat with no scene open. |
| By hand | **＋ New scene** with the box unticked, then add and place characters yourself. |
| Change one | Open it, move people on the floor plan or ask in its chat, then **Save & update picture**. |

### The floor plan

"Who is here" shows the floor from above. The far side is at the top and the camera looks in from the bottom edge.
The dashed line is the area people can stand in; the grey shapes are what the place comes with.

| To do this | With the mouse | With the keyboard |
|---|---|---|
| Add someone | Choose them in the list, press **Add to scene** | Tab to the list, choose, Tab to the button, Enter |
| Move them | Drag their circle | Tab to the circle, then the arrow keys (Shift for bigger steps); or type "Across" and "Back" in their row |
| Turn them | Drag the small dot on their circle | `[` and `]` on the circle; or type "Turned" in their row |
| Remove them | **✕** in their row | Delete on the circle, or the **✕** button |

"Across" and "Back" are metres. "Turned" is degrees: 0 faces the camera, 90 faces right, 180 faces away, -90 faces
left. A wide place such as the street scrolls sideways.

The picture and the 3D view show the scene as it was last built. After a change, press **Save & update picture**:
Blender builds the place again in a few seconds, with progress shown at the top.

Each scene has its own chat. The assistant can simply talk the scene through, or change it: it edits the record,
has Blender build the picture again, looks at it and reports back. It changes only scenes; to change a character
it points you to the Characters page.

## Seeing it in 3D

The **3D** view shows the whole place: drag to walk around, scroll to come closer. **Picture** shows the still.

- **Turn** circles the scene slowly. **Stand inside** puts you at eye height, three metres in front of the
  characters. **Full screen** fills the screen.
- **Enter VR** appears only when the browser reports a headset. You then stand in the scene, in front of the characters.
- Floors and walls with a pattern (the kitchen's tiles, the shop's bricks) are shown in one plain colour here. The
  picture and films show the pattern.

The view loads its 3D library (three.js) from the internet, as the story books do, so it needs a connection.

## Using a scene in a story

Under **Use in a story**, choose the story and press **Add to story**. What arrives depends on the kind of story:

| Story kind | What it gets |
|---|---|
| Film | The scene's characters in the cast, with their voices (someone already in the cast is not added twice), and the scene under `"scenes"` in `story.json`. The film's `scene.py` then starts with `place = story.library_scene("<id>")`, which builds the place and stands everyone at their spot, ready to be directed. |
| Story book, or a skill's page | `scene_<id>.png` (the picture) and `scene_<id>.glb` (the 3D model of the whole place) copied into the page folder, and an entry under `"scenes"` in `story.json`. |
| Cinematic, or a story drawn in its own style | An entry under `"scenes"` in `story.json` with the description, the characters and what they look like, and the picture to look at. The story draws the place in its own style. |

Adding a scene to a story does not yet put it on screen. Leave "and ask that story's chat to bring it in" ticked
and the story's own chat does that next; otherwise tell that chat what should happen there.

The scene is copied in. Changing it later in the library does not change stories that already use it.

## The command line

```
python3 -m storyforge scene list                         every scene, its place and who is in it
python3 -m storyforge scene sets                         the places a scene can be built on, with their acting areas
python3 -m storyforge scene show <id>                    its record, its place's acting area and what stands there
python3 -m storyforge scene new "<name>" --set park --time evening --about ".."
python3 -m storyforge scene add <id> <character id> --at -1.5,0.5 --facing 45     stand someone in it, or move them
python3 -m storyforge scene picture <id>                 Blender: the picture and the 3D model
python3 -m storyforge scene use <id> <story>             put it into a story of any kind
python3 -m storyforge scene delete <id>
```

Without `--at`, `scene add` finds a free spot. The studio's chat agents use the same commands, following
`.claude/skills/scene/SKILL.md`.

In a film's `scene.py`:

```python
place = story.library_scene("evening_in_the_park")     # the set, its time of day, everyone at their spot
mira = place.actors["mira_the_inventor"]               # an Actor, by cast id
mira.wave(1.0, 2.5)
bench = place.handles["bench"]                         # what the set returns
```

## Where things are kept

| Path | Holds | Committed to git |
|---|---|---|
| `library/scenes/<id>.json` | The record: name, description, place, time of day, who stands where | Yes |
| `library/scenes/<id>.png` | The picture | Yes |
| `library/scenes/<id>/view.glb` | The 3D model Blender builds (2 to 15 MB) | No |
| `library/scenes/<id>/chat.json` | The scene's conversation | No |

The code is `storyforge/scenefiles.py` (the library and the list of places), `scenes.html` and `scene_view.html`
(the page and the 3D view), `build_scene` in `storyforge/bl/run.py` (the Blender build) and `Story.library_scene`
in `storyforge/bl/kit.py` (a scene inside a film).

## What leaves this computer

| Action | What is sent, and where |
|---|---|
| The 3D view | A request for three.js to the jsDelivr CDN |
| Chat | The request, the scene's record and its picture, to the AI agent you chose |

Everything else stays on this computer.
