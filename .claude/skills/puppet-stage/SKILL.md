---
name: puppet-stage
description: Template for a puppet cartoon, a narrated animated explainer in which original 2D characters (flat, big heads, simple faces, thick ink outlines, drawn in code as SVG with swappable parts) act on flat cards inside simple 3D sets with flat cartoon shading and an ink outline, directed shot by shot (wide, close-up, two-shot, hard cuts) from a plan in which every frame is worked out from its frame number, delivered as one web page that plays with sound plus an MP4. Use when the person asks for a puppet cartoon, a cartoon explainer, a 2D-characters-in-a-3D-set animation, a "history of ..." cartoon, a video made the way of the Claude Video Prompt Pack, or changes one.
makes: Puppet cartoon
---

# Puppet cartoon

A narrated cartoon whose cast is yours: every character is drawn in code as an SVG puppet built from swappable parts, the
sets are simple 3D shapes, and every shot is directed. No image or video generator draws anything.

The method is Eric Michaud's **Claude Video Prompt Pack** (https://gist.github.com/ERICJ3ffrey/5850f5e1e45dfe487265385ac1824fb3):
a cast sheet, sets and props, a beat-sheet script, scenes built in code, a cold review before anyone sees a clip, then notes.
This skill is that method with its engine already written, fitted to story-forge (voices, music, the studio's page).

Look: 1920×1080, 30 frames a second. Flat 2D characters with big heads, simple faces and thick dark outlines, on cards that
always turn to the camera, each with a soft shadow on the ground. Sets of boxes, cylinders and balls at true scale, shaded
in three flat tones with an ink outline and warm light. Big outlined yellow words, white labels, a dark caption strip.
Hard cuts. Do not copy any existing channel's characters or look, draw no real maker's logo and no real person's likeness.

A puppet cartoon lives in `stories/<name>/`. Everything is in `page/`, which the studio plays; nothing loads from the network.

| File | Holds |
|---|---|
| `page/script.json` | The words: title, hook, the voice, the music, and `lines` (`id`, `text`), one sentence each, exactly as spoken |
| `page/film.js` | The story's own code: the cast, the sets and props, the shots. **This and `script.json` are what you edit** |
| `page/puppet.js` | The puppet builder: parts, poses, faces, hand props |
| `page/stage.js` | The set and prop kit, the toon shading and ink outline, the cards and their shadows |
| `page/player.js` | The player: a frame number in, a picture out; the live page with sound; the checks |
| `page/three.min.js` | three.js r128, a local copy (MIT licence) |
| `page/make.py`, `page/shoot.py` | The build tool, and the part of it that takes pictures in a hidden Chrome |
| `page/timing.js`, `page/sound.mp3` | Written by `make.py voice`: when each line is spoken, and the sound |
| `page/film.mp4`, `page/poster.jpg` | Written by `make.py render` |
| `research.md` | For a film about real things: every spoken or shown fact with its source, and what is unsure or legend |

**Read the comment at the top of `puppet.js`, `stage.js` and `player.js` before writing `film.js`.**
`stories/the_history_of_cars` is the model: six characters, five sets, five cars, thirty shots, 98 seconds.

```
python3 -m storyforge new <name> --kind puppet-stage      # copies template/ into stories/<name>/page/
python3 stories/<name>/page/make.py voice                 # speak the lines -> timing.js, sound.mp3 (prints each line's start)
python3 stories/<name>/page/make.py voice --estimate      # no voice yet: lengths guessed from the words, to block shots early
python3 stories/<name>/page/make.py sheets [who]          # build/puppet/cast_sheet.png and pose_sheet.png (who: the lead)
python3 stories/<name>/page/make.py sets [who]            # build/puppet/sets/sheet.jpg: one still per set, a character for scale
python3 stories/<name>/page/make.py stills shots 3        # three moments of every shot -> build/puppet/stills/sheet_*.jpg
python3 stories/<name>/page/make.py stills 4.5,12,30.2    # chosen seconds
python3 stories/<name>/page/make.py check                 # cut heads, swapped sides, sliding feet, quiet stretches
python3 stories/<name>/page/make.py render                # every frame, then page/film.mp4 and poster.jpg
python3 stories/<name>/page/make.py render --from 10 --to 14   # a silent clip of a part, in build/puppet/, to judge motion
python3 -m storyforge play <name>                         # the page in its own window, on this computer only
```

`make.py` keeps to the standard library and speaks through `storyforge.tts` and `storyforge.music`. Pictures and video are
made by `shoot.py`, which `make.py` runs through uv with playwright, Pillow and imageio-ffmpeg (its own ffmpeg binary), so
nothing is installed on the system; it needs uv and a Chrome or Chromium that playwright can start. A render keeps its
finished frames in `build/puppet/frames/`, so a stopped render goes on where it left off; when `film.js` or the timing has
changed the old frames are thrown away. A 98-second film took about eight frames a second per worker here: a few minutes.
**Renders go one at a time on this machine: never start one while another video is rendering, and never leave a browser or
server running.**

## The order of work

Each step ends with something to **look at** (open the PNG or JPG with Read) and, when a person is directing, to show them.

1. **Cast sheet.** Three to six characters in `film.js` as specs. `make.py sheets` draws the whole cast, and every pose and
   face of the lead. Look for parts that collide (a hat over the eyes, a prop through a leg) and characters that read alike.
2. **Sets and props.** Three to five sets, each a `build(K)` function, and the props (cars, machines) as functions that build
   into a `K.group`. `make.py sets` shows each set with a character standing in it: a door is about twice a person.
3. **Script.** A beat sheet first, one row per narration line: line, picture, set, on-screen text (keep it in `research.md`
   or show it to the person). Then the lines go in `script.json` and `make.py voice` times them.
4. **Shots.** Three or four shots per beat with hard cuts: wide, close-up reaction, two-shot, wide. `make.py stills shots 3`,
   look at every sheet, fix, repeat. `make.py check` after every change.
5. **Review.** When your own look finds nothing, start **one fresh reviewer with no context**, give it the still sheets and
   the rules below, and have it answer "send" or "don't send" with a list. Fix what it finds and look again.
6. **Render**, only when the stills are right. Then notes: change only what the note names, show stills of the changed shots,
   render again.

## The script

- Open on the most dramatic moment, and end the opening on a question. The film's title and a one-line hook are on screen
  in the first seconds (`s.title(TIMING.title, TIMING.hook, ...)` in the first shot); the same title goes in `story.json`.
- Every beat connects to the one before with "but" or "therefore", never "and then". The beat sheet says which; the
  narration may say "but" and "therefore" where they sound natural, and should not say "and then".
- Lines are 8 to 25 words with one picture idea each. One sentence per line; numbers written as they are spoken.
- **Facts.** Use only what is well established, look each one up, and write it in `research.md` with its source. What cannot
  be confirmed is softened or dropped, and the file says so. Anything that is legend is said to be legend in the narration
  and marked on screen (`s.tag('LEGEND', ...)`). Never invent a number or a quote. Naming a historical person or machine is
  fine; drawing their likeness or a maker's badge is not: the cast are generic figures of their time.
- `script.json`: `title`, `hook`, `fps`, `voice` (the usual voice settings; Piper `en_US-ryan-medium` at `stretch` 1.3 is
  the house narrator), `lead` (silence before the first line), `gap` (between lines; a line can carry its own `"gap"`),
  `tail`, `poster` (the second the poster is taken from), `music` (`style`, `volume`) and `lines`.

## film.js

```js
const cast = {
  max: { name: 'Max', role: 'the host', skin: '#e9b98a', head: 'round', hat: { type: 'cap', color: '#e4572e' },
         hair: { style: 'short', color: '#4a3526' }, outfit: { type: 'overalls', top: '#f6d55c', bottom: '#3f5d8a' }, prop: 'wrench' } };
const sets = {
  yard: { view: { pos: [0, 2.4, 15], look: [0, 1.5, 0], fov: 32 }, mark: [-2, 1.2],     // for `make.py sets`
          build(K) { K.sky('#8fd3f4', '#fdf1d0'); K.light({ sun: [7, 12, 8] }); K.ground(0x9ccc65);
                     const crate = K.group({ at: [0, 0, 1] }); crate.box(1.1, 0.9, 0.9, 0xd9a15b, { at: [0, 0, 0] });
                     return { crate: crate.g }; } } };                                   // handles: what the shots move
const shots = [
  { id: 'wide', at: 0, set: 'yard', draw(s) {
      s.push([0, 2.6, 17], [0, 2.3, 14.5], [0, 1.5, 0]);                                 // a slow move over the whole shot
      s.title(TIMING.title, TIMING.hook, 0.15);
      s.walk('max', { from: [-7.5, 1.3], to: [-1.6, 1.3], t0: 0.2, t1: s.at('crate.end-0.6'),
                      after: s.pose([[0, 'stand'], [s.at('crate.end-0.5'), 'point']]), talk: s.says('crate') }); } },
  { id: 'close', at: 'crate.end+0.1', set: 'yard', draw(s) { /* ... */ } } ];
PuppetStage.film({ cast, lead: 'max', sets, shots });
```

- **The whole film is a function of the frame number.** `draw(s)` is asked afresh for every frame and must work everything
  out from `s.u` (seconds into the shot): no counters, no `Math.random()`, nothing remembered. Handles are put back to how
  the set built them before each frame, so a shot says where its props are every time.
- **Time comes from the words.** A shot starts at a line id (`'boiler'`, `'boiler+0.5'`, `'boiler@0.5'` half way through,
  `'boiler.end-0.4'`); inside it use `s.at('...')` and `s.word('boiler', 'heavy')` (about when that word is spoken). Never
  type in a film second: the pictures must follow when a line changes and `voice` is run again.
- The world is metres: x to the right, y up, z toward the camera. A puppet is about 1.6 tall and stands at `{x, z}`.
- Puppets: poses `stand walk run point pointup shrug surprised cheer wave think hips hold show work push sit drive cower`;
  faces `neutral happy angry scared surprised sad`, with blinking and a mouth that follows the voice (`talk: s.says(id)`);
  heads `round box wide`; hair, hats, outfits and hand props are listed at the top of `puppet.js`. A new part or prop is a
  few lines there: keep the story's copy and the skill's `template/` the same if it is worth keeping.
- Sets: `K.box cyl cone ball torus wheel sign ground sky light group`. Build a car inside a `K.group`, return its group,
  move it with `position.x` and turn its wheels with `Stage.roll(wheel, metres)` so they roll as far as it travels.
- Words on screen: `s.title`, `s.stamp('1888')` (the year, top left), `s.note('...')` (caption strip), `s.tag('LEGEND')`
  (a red stamp), `s.text(str, {x, y, size, cls, t0, t1})` in 1920×1080 pixels. Keep words away from faces and the frame edge.

## The rules every shot is checked against

- **One side.** The camera stays on the +z side of the action, so nobody swaps sides across a cut.
- **No sliding.** Move people only with `s.walk` (the leg cycle is tied to the distance covered; give a walk time for roughly a metre a second) and
  cars with their wheels rolled by the distance. Feet are on the ground and there is a shadow under them.
- **Nothing cut off** by the frame or by the edge of a card: heads, hats, raised arms, props, signs, words. A character may
  be half in the frame only while walking in or out.
- **Characters act.** Poses and faces change with the words; nobody just stands. Something on screen changes every 1.5 to 2
  seconds: a pose, a word, a prop, a cut.
- **True scale**, no object from the wrong time in a scene, no large dead area, every word readable and spelled right.
- `make.py check` finds cut heads, swapped sides, slides and quiet stretches; it cannot see an ugly frame. **Look at the
  stills**, and say which ones you looked at.

## The page, the sound and the MP4

The page plays the film live with its sound (the same code that renders it) and shows a download link for `film.mp4` once
that file exists, so give the person the MP4's path after a render. Nobody can hear the result from the command line: say
so, and tell the person to play the page. Music and effects must be ones the person has the right to use; the built-in
music is made by `storyforge.music`.

## Changing the look afterwards

The pack ends with an optional step: the finished clip is the wireframe, and the person can restyle it with an online
video-restyling service (the pack names Higgsfield). **That is something the person does themselves**, with their own
account and credits, and they should compare faces, hands and on-screen words with the original before posting. Never do
it for them, never call such a service, and do not describe the film as restyled.
