# story-forge: notes for Claude

This repo turns a story into a narrated 3D animated video with Blender. Read `README.md` for the overview.

## Setting up from a fresh clone

When asked to set up, deploy or start this project on a machine:

1. Check for uv (`uv --version`). If it is missing, tell the person how to install it (https://docs.astral.sh/uv/) and
   ask before running an installer.
2. Run `uv run storyforge setup --check` to see what is missing, then `uv run storyforge setup`, which installs the
   Piper voice engine and downloads five voices (about 300 MB) into the person's home folder. Say so before running it.
3. Blender is not installed by setup. If it is missing, ask the person how they want it installed (their package
   manager, snap, or a download from blender.org into their home folder) and do that with their agreement.
4. Confirm with `uv run storyforge doctor`, then build something small to prove it works:
   `uv run storyforge stills pip_and_the_cookie_shop 60` and look at the PNG.
5. Start the studio with `uv run storyforge studio` (run it in the background) and give them the address
   http://127.0.0.1:8765. It listens only on that machine.
6. The studio's chat needs Claude Code signed in. Do not sign in for the person, and never take a sign-in code from
   them; tell them to run `claude` and sign in.

Never commit `build/`, `.venv/`, the folders inside `library/characters/` or anything from the person's home folder.

## The loop

1. Words and sound go in `stories/<name>/story.json`; pictures go in `stories/<name>/scene.py`.
2. `python3 -m storyforge voices <name>` after any change to lines, voices, music or effects. It prints each
   line's length; `build/audio/manifest.json` has them too.
3. `python3 -m storyforge build <name>` (2-3 s) then `python3 -m storyforge stills <name> <frames>` and **look at
   the PNGs** in `stories/<name>/build/stills/` with the Read tool before saying a shot works. Frame = second * fps + 1.
   `python3 -m storyforge previs <name>` makes a gray-box version with one clip per shot and a prompt sheet in
   `build/previs/`, for people who will hand the shots to an AI video model.
4. `python3 -m storyforge render <name>` only when the stills are right; it takes minutes (about 2 frames per second).
   Run it in the background.

Start a story with `python3 -m storyforge new <name>` (or `new <name> --clay` for a Claymation film) and edit the template.

## Writing scene.py

- One function: `build(story)`. `story.T[id]` is the second a line starts, `story.D[id]` its length,
  `story.END` the film length, `story.at("n3.end-0.5")` resolves a time expression.
- Time everything from `T` and `D`, never hard-coded seconds, so shots follow the script when lines change.
- `from storyforge.bl.kit import *` gives: `mat`, `box`, `add_box`, `add_cyl`, `add_ball`, `obj`, `empty`, `get`,
  `loc(o, sec, xyz)`, `rot(o, sec, degrees, axis=2)`, `scl`, `wiggle`, `keyval`, `spin_forever`, `camera`.
- `camera(name, lens, start_sec, cam_keys, target_keys)` creates a shot that cuts in at `start_sec` and always
  looks at its target. Keep the camera outside furniture and check each shot with a still.
- `cookie_shop.build(scene)` returns handles (`spin`, `sun`, `world_bg`, `light_energy`). The shop front faces -Y;
  the door is at x 1.2 to 2.3, the window at x -2.6 to 0.6.
- Look objects up with `get("Name")`, not `bpy.data.objects[...]`, so rebuilding in a live session works.
- Z is up, units are metres, a person is about 1.7 tall.

## Tech timelines

A technology history or teardown explainer: a film with `"genre": "timeline"` in `story.json`, staged as a hardware museum on an infinite floor. Follow
`.claude/skills/tech-timeline-explainer-video/SKILL.md`; `stories/from_a_ton_to_a_fingernail` is the model.

- `python3 -m storyforge new <name> --timeline`. The loop is the film loop (`voices`, `build`, `stills`, `render`).
- The pieces are in `storyforge/bl/timeline.py` (read its docstring): `Timeline(story)`, `exhibit`, `reveal`/`dissolve`, `explode`, `stop` (the one
  camera), `label`, `stat`, `word`, and `build()` last.
- `research.md` (every spoken or shown figure with its source, the arithmetic, and what is uncertain or disputed) and `narration.txt` (the spoken
  words only) are part of the story.
- Use `timeline.slab` rather than `kit.rbox` for rounded boxes: `rbox` leaves notched corners in Blender 5.

## Characters and acting

- A story's characters live under `"cast"` in `story.json`: `{"luna": {"kind": "girl", "name": "Luna", "scale": 1.0,
  "look": {"top": "#f4c430", ...}}}`. Kinds and their colour slots are in `storyforge/castinfo.py`:
  `man`, `woman`, `boy`, `girl`, `grandpa`, `grandma` (jointed people), `cat`, `dog`, `rabbit`, `robot`, `baker`,
  and `hero:<id>` (static statues). People are also shaped through `look`: `"hair_style"` (short, long, pigtails,
  bun, ponytail, curly, balding, bald), `"outfit"` (trousers, shorts, dress), `"build"` (slim, average, broad) and
  `"extras"` (a list from glasses, hat, cap, crown, beard, backpack, scarf; the `accent` colour tints hat, cap,
  backpack and scarf).
- In `scene.py`, `a = story.cast("luna")` returns an Actor. Direct it in time order (seconds):
  `a.place(t, (x, y), facing=90)`, `a.walk_to(t0, t1, (x, y), face_after=0)`, `a.face(t, deg)`, `a.face_to(t, (x, y))`,
  `a.look_at(t, (x, y))` / `a.look_ahead(t)` (head only), `a.say("line_id")` (mouth follows the voice),
  `a.express(t, "happy" | "surprised" | "sad" | "angry" | "sleepy" | "neutral")`, `a.wave(t0, t1)`, `a.nod(t)`,
  `a.shake(t)`, `a.jump(t)`, `a.raise_arm(t, "R")` / `a.lower_arm(t, "R")`, `a.point_at(t0, t1, (x, y))`,
  `a.clap(t0, t1)`, `a.dance(t0, t1)`. Blinking is automatic.
- Sitting and props: `a.sit(t, seat=0.45)` (stand in front of the seat facing away from it first), `a.crouch(t)`,
  `a.stand(t)`; `a.pick_up(t, thing)` bends down and takes any object, `a.hold(t, thing)` takes it without bending,
  `a.release(t, thing, at=(x, y, z))` puts it down, `a.give(t, thing, other_actor)` hands it over. Make props with
  the kit helpers (`obj`, `add_ball`, `box`) and place them where the actor can reach.
- Facing: 0 looks toward the camera side (-Y), 90 looks right (+X), 180 looks away, -90 looks left.
- Put the camera where it sees faces: when two characters talk, shoot over one's shoulder at the other.
- People walk about 1.2 m per second; give `walk_to` enough time or they will look like they are skating.
- `story.actor("id")` still exists and returns raw parts, for older scripts. Raw parts are also on the Actor:
  `a.root`, `a.head`, `a.arms["L"]`, `a.legs`, `a.mouth`, `a.eyes`.
- `python3 -m storyforge cast <name>` renders portraits to `build/cast/`; look at them after changing a character.
- A person can wear a real face built from a photo, a video or the webcam (People tab in the studio): `"look": {"avatar": "<id>"}` (ids are the folder names
  in `avatars/`). That switches the body to natural adult proportions. `avatars/` holds people's photos: never
  commit it, never copy it elsewhere, and do not turn the camera on yourself; the person presses Capture.
- `"placements": {"<cast id>": [dx, dy]}` in story.json shifts a character's whole path by that many metres; some stories
  carry it from an earlier version of the studio. Leave it alone unless asked; if you restage that character in
  `scene.py`, remove their entry so the shift is not applied twice.
- Adding someone to `"cast"` does not put them in the film: `scene.py` must also call `story.cast(...)` and direct them.

## The character library

Characters made once and reused in any kind of story. `storyforge/charfiles.py` is the source of truth (read its docstring) and
`.claude/skills/character/SKILL.md` is the recipe; the studio's Characters page (`/characters`, `storyforge/characters.html`) is where a person
makes them by chat, from pictures or a video, or from the web, gives them a voice and sees them in 3D (`character_view.html`).

- A character is `library/characters/<id>.json` (name, about, appearance, the film body as `kind`/`look`/`scale`, `voice`, `source`) with its portrait
  `<id>.png`. Its folder `library/characters/<id>/` holds reference pictures (`refs/`), a supplied mesh (`model.glb`) or 2D picture (`art.png`), what
  Blender builds (`view.glb`, `sprite.png`) and its chat. That folder can hold people's photos: it is never committed.
- `python3 -m storyforge character list | show <id> | new "<name>" | picture <id> | use <id> <story> | web "<who>" [--pull [--into <id>]] | pull <id> <link> | delete <id>`.
  After changing a character run `character picture <id>` and **look at** `library/characters/<id>.png` before saying how it looks.
- `character use` gives each kind of story the form it can take: a film gets the cast entry (a mesh comes in as `"kind": "file"`, a picture as
  `"kind": "picture"`, a standing card; both are statues), a story book gets `char_<id>.png` and `char_<id>.glb` in its page folder, a cinematic story
  gets the words and pictures to draw from. Page and cinematic stories list them under `"characters"` in `story.json`.
- The web is reached only through `charfiles.web_search`, `web_pull` (Wikipedia) and `pull_url` (a direct link to a picture or `.glb`, public addresses
  only). Keep the `source` note with the credit and licence; a web picture is a reference to design from.
- ElevenLabs beyond reading lines is in `tts.py`: `elevenlabs_design` and `elevenlabs_keep` (a voice from a description), `elevenlabs_shared` and
  `elevenlabs_add_shared` (their voice library), `elevenlabs_clone` (a copy of a real voice from recordings). Each uses the person's credits or changes
  their account, so only the person's own button press calls them; never call them from a chat request. Cloning needs their word that the voice is
  theirs to copy. No key was available when these were written: they follow the published API but have not been run against the service.

## The scene library

Places with library characters standing in them, built once and reused in any kind of story. `storyforge/scenefiles.py` is the source of truth (read
its docstring; `SETS` there lists each set's acting area, times of day and what stands in it) and `.claude/skills/scene/SKILL.md` is the recipe; the
studio's Scenes page (`/scenes`, `storyforge/scenes.html`) is where a person builds them on a floor plan or by chat and sees them in 3D (`scene_view.html`).

- A scene is `library/scenes/<id>.json` (name, about, `set`, `time`, `characters`: a list of `{"id": <library character id>, "at": [x, y],
  "facing": degrees}` inside the set's acting area, `source`) with its picture `<id>.png`. Its folder `library/scenes/<id>/` holds what Blender
  builds (`view.glb`) and its chat: it is never committed. A scene keeps only character ids, so it is built from the characters as they are now.
- `python3 -m storyforge scene list | sets | show <id> | new "<name>" [--set park --time evening --about ".."] | add <id> <character id>
  [--at x,y --facing deg] | picture <id> | use <id> <story> | delete <id>`. After changing a scene run `scene picture <id>` and **look at**
  `library/scenes/<id>.png` before saying how it looks.
- `scene use` gives each kind of story the form it can take. A film gets the characters in its cast (through `charfiles.use`) and the scene under
  `"scenes"` in `story.json`; its `scene.py` then starts with `place = story.library_scene("<id>")`, which builds the set with its time of day and
  returns `place.handles` (what the set's `build()` returns) and `place.actors` (each character's Actor by cast id, already `place`d at second 0).
  (`story.scene` is the Blender scene, so the call is `library_scene`.) A story book or a skill's page gets `scene_<id>.png` and `scene_<id>.glb` in
  its page folder; a cinematic story or one drawn in Python gets the words and the picture to draw from. All list it under `"scenes"`.
- A scene has no props of its own: what stands in a place is what its set has. Add objects in the story's `scene.py`.

## Sets

`from storyforge.bl.sets import cookie_shop, park, kitchen, street, forest, bedroom, space, stage`, then
`handles = park.build(scene)`. Each set's docstring says where the acting area and the seats are; read it before
blocking. `park`, `street` and `forest` take `time="evening"` for dusk or night lighting.
The camera side is always -Y. `stories/chess_board_characters_come` is the model for a story with acting.

## Claymation

A film with `"style": "clay"` in `story.json` is shown as stop-motion clay (absent or `"standard"` is the usual look). `storyforge/bl/clay.py` is the
source of truth (read its docstring) and `.claude/skills/clay-story/SKILL.md` is the recipe; `showcase/the_last_biscuit.mp4` is a
finished example (any film, such as `stories/pip_and_the_cookie_shop`, is the model for the story itself).

- `python3 -m storyforge new <name> --clay` starts one; in the studio it is "Claymation" under Add story, and the Sound tab's "The film's look"
  switches an open film either way. Nothing in `scene.py` changes: the build puts the look on after `scene.py` has run, so it reaches sets, cast,
  props and library scenes. Never copy the look into a story.
- What it does: matte lumpy clay materials (no metal; glass is left alone, glowing things still glow), poses held for two frames (12 pictures a
  second; frame numbers, film length and sound are unchanged, and frames 1-2, 3-4 ... show the same picture), a surface that shifts a little with
  each picture, softer shadows, a slightly darker picture and a shallow depth of field focused on each camera's target.
- Optional `"clay": {"step": 2, "boil": 1, "bump": 1, "dof": true, "blur": 1, "sss": false}`. Burned-in subtitles turn the depth of field off.
- Direct for it: big, slow, held poses; longer gaps between short lines; bold simple colours and chunky props; a still or very slow camera, with
  cuts in place of moves; the camera's target is what is in focus, so aim it at the face that matters.
- A clay film renders about 1.4 times as slowly as the same film in the standard look.

## Cinematic stories

A third kind of story, beside films and story books: a short hand-drawn 2D animation drawn in code on a canvas, with no Blender.
Follow `.claude/skills/cinematic-story/SKILL.md`. `stories/einstein_inventions` is the model; `stories/how_ww2_was_won` (sea, weather, uniforms and
hats in `06_people.js`, props in `08_war.js`) and `stories/bhagavad_gita` (Hindi narration and captions, a chariot and horses in `08_gita.js`, a sound
script that reads line lengths from the voice manifest) are further examples to copy from; `stories/ramayana` (Hindi, thirty scenes, thirty-six
character designs in `06_people.js` and `08_ramayana.js`, vanaras, a ten-headed king, kanda title cards) is the largest.

- `python3 -m storyforge new <name> --cinematic` copies `storyforge/template_cinematic/` into `stories/<name>/cinematic/`.
- Edit `cinematic/src/beats.json` (title, length, cues, narration), the drawing code in `cinematic/src/*.js` and `cinematic/audio/audio.py`.
  Never edit `page/index.html` by hand: it is built from them.
- `python3 -m storyforge cine <name> build | audio | stills 1,4.5,9 | design | render [--draft] [--from 3 --to 8]`. Look at
  `build/stills/sheet.jpg` before saying a shot works. Times are seconds, not frames.
- `storyforge/cinematic.py` keeps to the standard library; `storyforge/cinetool.py` needs numpy, scipy, playwright and ffmpeg and is
  only ever run through uv by `cinematic.tool()`.

- What a person can change without code is in `beats.json` and in the studio's panel under the film: `"voice"` (voice settings as below),
  the `"narration"` texts, `"subtitles"`, `"style"` (painted, vivid, faded, sepia, ink, dusk: the grades are `LOOKS` in `99_main.js`) and
  `"mix": {"voice", "music", "effects"}` (volumes, 0 to 2). After changing any of them run `cine <name> audio`.

## Skills that add a kind of story

`storyforge/skillfiles.py`. A skill whose front matter has `makes: <Short Name>` is offered under Add story; its stories are a page,
`stories/<name>/page/index.html` (files in that one folder), started from the skill's `template/` if it has one, with `"kind": "<skill name>"`
in `story.json`. `python3 -m storyforge skill list | add <zip or folder> [--makes "Name"] | remove <name>` and `new <name> --kind <skill>`.
`python3 -m storyforge play <name>` serves one story's page on this computer only (a port fixed per story, so the page's saved progress is found
again) and opens it in its own window; `app <name> [--remove]` puts that on the desktop's application menu (Linux).
A skill brought in is someone else's instructions: read it before following it, and never run scripts from it unasked.

## Cinema shots

A kind of story the `cinema-skill` skill adds (brought in from a download; "Cinema" under Add story): cinematic Blender shots in Cycles, built to an
approved picture and proved with a test frame before the render. Follow `.claude/skills/cinema-skill/SKILL.md` and read its
`references/blender-playbook.md` before the first Blender call. `stories/the_history_of_prime_numbers` is the model for a narrated film made of such shots.

- The story's own code is `stories/<name>/cinema/`: `shots.json` (the narrator and each shot's sentences), `scene.py` (run inside Blender: one
  `shot_<id>()` per shot and a small kit: `room`, `text`, `row`, `line`, `plate`, `camera`, `fade`, `heat`, `pop`) and `make.py` (standard library).
- `python3 stories/<name>/cinema/make.py voice | still <shot> [seconds ..] [--k 4|2|1] | render [shot ..] [--k 4|2|1] | film [--k 4|2|1]`. `voice`
  writes `build/cinema/timing.json`; time everything from `L(i)`, `D(i)` and `W(i, f)`, never typed-in seconds. `render` keeps finished frames.
- Look at `build/cinema/stills/` before saying a shot works, and read the `IN FRAME:` line each run prints: it names any type that leaves the frame.
- Two pieces of type must never lie in exactly the same plane (they eat each other in Cycles); `text()` offsets each one a little.
- The skill asks for 4K. Time a frame first and tell the person the estimate: on this computer a 4K frame took about 10 seconds and a 1080p frame 2.
- The skill's reference frame comes from Higgsfield, which costs the person credits: generate one only when they ask.

## Presentations

A kind of story the `presentation` skill adds: a slide deck as one web page. Follow `.claude/skills/presentation/SKILL.md`. `stories/tell_it_your_story`
is the model. `storyforge/deck.py` is the source of truth (read its docstring).

- Words and structure are in `stories/<name>/page/deck.js` (strict JSON; the studio's slide editor rewrites it, so read it again before each edit); the
  look is its `"style"` (corporate, keynote, poster, editorial, sketch, blueprint, classroom, immersive, minimal). Beside layouts a slide can hold
  `"elements"` (text, pictures, video, shapes, ready-made animated drawings and SVG written into the deck), a `"background"`, a `"transition"` and sound.
- `python3 -m storyforge new <name> --kind presentation`, then `deck <name> check | pictures | pdf | pptx [--pictures] | video | single | narrate |
  music <style> | style <id> | brand | upgrade | add <file> | clip <story> | character <id> | scene <id> | template-save "<name>" | template-use <id>`,
  and `templates [add <zip or folder> | delete <id> | pictures]`. Look at `build/deck/pictures/<style>/sheet.png` before saying a slide works.
- The studio opens a deck in the slide editor, `/slides?story=<name>` (`storyforge/deckedit.html`): it draws with the skill's `template/engine.js`
  loaded as a library (`DECK_EMBED`), saves through `deck-save`, and its chat is the story's own chat with the open slide named. `/templates`
  (`templates.html`) shows `library/templates/<id>/` (`template.json`, `deck.js`, media, `poster.jpg`). A template brought in gives only its
  `deck.js`, which must be plain data, and its media: never code. `library/brand/` is the person's brand kit and is never committed.
- The narrator (`narrate`) is a Piper or Flite voice reading each slide's notes into `page/say_*.mp3` and `narration.js`; never an online voice.
- A story's own copy of `engine.js`, `deck.css`, `styles.css` and `index.html` is replaced by `deck.upgrade()` when it is older than the template's
  (the line `storyforge deck engine <n>` at the top of `engine.js`); raise that number when a change to the engine must reach existing decks.
- Never invent numbers, quotes or logos. The PowerPoint export has not been opened in PowerPoint; nobody has heard the narration or watched the video.
- `storyforge/deck.py` keeps to the standard library; `decktool.py` needs playwright, Pillow, ffmpeg and python-pptx and is only run through uv by
  `deck.tool()`. A new style goes in `styles.css`, `STYLES` in `engine.js` and `deck.py`, and the form in `studio.html`.

## Stories drawn in Python

A skill can make its stories as narrated videos whose frames are drawn in Python (Pillow, numpy) instead of as a hand-written page: front
matter `draws: python`. `pixel-story-video` (Pixel story: retro pixel art, chiptune), `detailed-animation2` (Life story: dark cel-vector
biography with chapter cards, maps and inserts), `shadow-puppet` (Shadow puppet: jointed black silhouettes on a glowing paper screen) and
`whiteboard-story` (Whiteboard: a marker drawing that draws itself in step with the narrator) and `map-story` (Map story: a vertical map explainer
with a flying camera, countries that light up on their word, pins, numbers and captions, from Natural Earth borders; its facts go in `film/research.md`) are the ones here, with `trailer` (Trailer: a fast
showreel cut from finished stories' footage with big moving type; its story keeps a `film/clips.py` that pulls the clips into `build/`). `storyforge/pyfilm.py` is the source of truth (read its docstring).

- The story's own code is `stories/<name>/film/`: `script.json` (the narrator and `lines`, one sentence each), `cast.py`, `video.py`, `music.py`.
  A new story starts from the skill's `starter/` folder; the skill's engine is its `scripts/` folder, importable from the story's code, as is
  `storyforge/pykit/sfkit.py` (`line(i)`, `word("w")`, `after`, `DUR`, `font`, `run`).
- `python3 -m storyforge pyfilm <name> voice | cast | stills 4,12.5,30 | render [--from 10 --to 20]`. `voice` speaks the lines and writes
  `build/film/timing.json`; run it again after any change to the lines. Look at `build/film/cast_sheet.png` and `build/film/stills.png` before
  saying a shot works. Times are seconds. Word times are estimates from each line's length (good to about a fifth of a second).
- `render` writes `page/film.mp4`, `page/poster.jpg` and `page/index.html` (the player). Never edit `page/` by hand.
- Time everything from `line()` and `word()`, never typed-in seconds. Every frame must depend only on its time: frames are drawn on all cores at once.
- `storyforge/pyfilm.py` keeps to the standard library; `pyfilmtool.py` needs Pillow, numpy and ffmpeg and is only ever run through uv by `pyfilm.tool()`.
- The models are `stories/the_wooden_horse` and `stories/the_two_minute_rule` (pixel), `stories/anansi_and_the_pot_of_wisdom` (shadow puppet),
  `stories/how_a_robot_learns_to_walk` (whiteboard), `stories/the_kingdom_in_the_sky` (map story), `stories/nvidia_scam_or_real` (life story) and `stories/story_forge_trailer` (trailer).

## Voices

- Each entry under `"voices"` in `story.json` is a character voice; each line names the voice it uses.
- The person's own sounds (uploaded or recorded in the studio's Sound tab) are WAV files in the story's `sounds/` folder.
  Use one as music with `"music": {"engine": "file", "file": "sounds/x.wav", "volume": 0.3}`, as an effect with
  `{"file": "sounds/x.wav", "at": "n3+1", "volume": 0.7}` under `"sfx"`, or as a spoken line by adding
  `"file": "sounds/x.wav"` to that line (the recording replaces the generated voice; keep `text` for subtitles).
- Music styles for `"music": {"engine": "synth", "style": ...}`: music_box, calm, adventure, playful, lullaby,
  suspense, epic, sad, rap (boom-bap drum beat), party (the rap drums in a major key with the Jingle Bells tune), fiesta (a Latin-pop Christmas groove with an original tune).
- Offline Flite voices: `rms` (man), `slt` (woman), `awb` (Scottish man), `kal16` (robotic). Shape a character with
  `stretch` (above 1 is slower) and `pitch` (above 1 is higher): a child is `slt` at pitch 1.3, a giant is `rms` at
  pitch 0.72 and stretch 1.2. Ready-made presets are in `storyforge/tts.py` (`PRESETS`).
- Piper voices (`{"engine": "piper", "voice": "en_GB-alan-medium"}`) sound natural and are the default choice when
  installed; `python3 -m storyforge doctor` lists the ones available. `stretch` and `pitch` work on them too.
- Nobody can hear the result from the command line: say so, and tell the person to press Listen or play the preview.

## The voice library and languages

`storyforge/voicefiles.py` is the source of truth (read its docstring). The studio's Voices page (`/voices`, `storyforge/voices.html`; Library, Voices) is
where a person adds, changes and deletes voices, keeps their own recordings, gets voices for other languages, asks the assistant or uses ElevenLabs.

- A library voice is `library/voices/<id>.json` (name, about, `language`, `voice`: engine, voice, stretch, pitch). Its folder `library/voices/<id>/`
  holds `sample.wav` and the person's recordings: never committed. `tts.presets()` offers every usable one as "Library: <name>".
- `python3 -m storyforge voice list | languages | show <id> | new "<name>" --engine piper --voice <v> [--stretch --pitch --language --about] | set <id> ... | sample <id> | delete <id>`.
- A story's language is `"language": "<code>"` in `story.json` (absent is English); `voicefiles.LANGUAGES` lists the codes and the Piper voices for
  each. In a story with a language, write every spoken line, caption, title and word on screen in that language and its own script, keep ids, file
  names and code in English, and use only voices that speak it (`voice languages` marks the ones on this computer; Flite is English only). Look at a
  still to check the script is drawn and not empty boxes. `stories/bhagavad_gita` and `stories/ramayana` are Hindi models.
- Downloading a Piper voice and every ElevenLabs action happen only on the person's own button press, never from a chat request.

## Agents

`storyforge/agents.py`: Claude Code, Codex, Gemini and Antigravity (Google's `agy` command-line tool). Claude Code is the only one on by default and is used first (`STANDARD` and `FIRST`); the others are switched on by the person. Which are on, which is used first and each one's model are in
`~/.config/storyforge/agents.json`, changed under Settings, AI agents or with `python3 -m storyforge agent list | install <id> | remove <id> |
enable <id> | disable <id> | model <id> [name] | default <id> | use <story|character|scene|voice> [id]`. Each kind of work (`ROLES`: stories, characters, scenes, voices) can have its own agent, under Settings, AI agents, "Who does what" or with `agent use`; `agents.agent_for(role)` is what the studio asks, and a kind with no choice follows the one used first. `install` (only ever on the person's request) uses npm (Antigravity: Google's own install script, which also adds a PATH line to the shell profile) and puts the tool in `~/.local/share/storyforge/agents`.
Never invent model names: offer only what the tool lists itself (`Agent.offered()`: `agy models`, `codex debug models`; Claude Code's short names; Gemini cannot list its own) and let the person type one; Settings shows them as buttons and `agent models [id]` prints them. Codex and Gemini have not been seen working end to end; Antigravity 1.5.25 has made a whole film and a timeline draft from the studio (5 December 2026); a shell command it is not allowed ends its run, so its request tells it to use file tools, and a Google account's weekly allowance can run out after two or three stories (`agy usage`), which the chat then says in plain words.

## Posts

Every story can carry what to paste beside it when it is shared: `"posts"` in its `story.json`,
`{"youtube": {"title" (at most 100 characters), "description", "hashtags": [..]}, "linkedin": {"text", "hashtags": [..]}}` (hashtags without the `#`).
The studio shows them under the film ("Posts"), with Copy buttons and "Write them for me", which asks the story's chat for them.

- Write them from the story itself (its script, narration and `research.md`): no fact, number or quote that is not there, and none looked up afresh
  unless asked. A story about recent news says the date its facts are from.
- YouTube: a title that says what the film is, a description that opens with two plain sentences, then chapter times when the film has clear parts
  (from its line or cue times), 5 to 10 hashtags. LinkedIn: a first line that stands alone, short paragraphs, 5 to 10 hashtags.
- Change only `"posts"`; keep what the person wrote unless they ask for a fresh version.

## Rules

- Blender 5 API: read enum values before setting them; material colours go on shader node inputs.
- New reusable pieces go in `storyforge/bl/` (a set in `sets/`, a character in `characters.py` and `cast.py`, a look for whole films beside `clay.py`,
  a voice engine in `tts.py`, music in `music.py`). Story-specific action stays in the story's `scene.py`.
- Chat messages can carry examples (the Attach button, paste or drop): pictures, videos (the page keeps up to six frames),
  sounds and PDF or text files. They are saved in `attachments/` (never committed), sounds are also copied into the story's
  `sounds/`, and the request tells the agent to open them with Read. A message sent while a job runs waits in line.
- The animated welcome shown the first time the studio opens is `storyforge/welcome.js` (SVG scenes in `SCENES`, staged with CSS 3D). When
  the kinds of story or the main features change, update its scenes. The guide starts after it closes.
- The guided tour of the interface is `storyforge/guide.js` (loaded by `studio.html` and `characters.html`; steps are in `TOURS`). A step
  whose control is hidden is skipped. When a control is added, renamed or removed, update its step.
- Each story has its own chat (`build/chat.json`); the studio shows only the open story's, and Clear empties only that one.
- The studio's chat goes through `storyforge/agents.py`. Each agent builds a command, reads the tool's event
  stream into progress lines and a reply, and reports metrics (tokens, cost, turns). Keep new agents sandboxed.
- `storyforge/tts.py`, `music.py`, `timing.py`, `agents.py`, `cli.py`, `studio.py`, `cinematic.py`, `storyfiles.py`, `skillfiles.py`, `charfiles.py`, `voicefiles.py`, `pyfilm.py`, `deck.py` must not import `bpy`; they run on the
  system Python with the standard library only.
- Never commit `build/` folders.
- Be honest about what was checked: say which stills you looked at, and that audio cannot be listened to from here.
