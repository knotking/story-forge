---
name: character
description: How to design a character for the shared character library and how to bring a library character into a story of any kind. Use when the person makes, changes or talks through a character on the Characters page, or asks for a character "from the library" inside a story.
---

A library character is made once and reused in films, story books, cinematic stories and any kind a skill adds.
`storyforge/charfiles.py` is the source of truth; read its docstring first.

## What a character is

`library/characters/<id>.json`, with these fields (leave out what is not known yet):

- `name`: what it is called.
- `about`: two or three sentences on who it is, how it talks and what it wants. Story chats read this to write its lines.
- `appearance`: what it looks like, in plain words. A cinematic story or a story book draws it from this.
- `kind`, `look`, `scale`: its jointed 3D body for films, exactly as under `"cast"` in a story (kinds, colour slots, `hair_style`,
  `outfit`, `build`, `extras` are in `storyforge/castinfo.py`). `"kind": ""` means it has no jointed body.
- `voice`: as under `"voices"` in a story, for example `{"engine": "piper", "voice": "en_GB-alan-medium", "stretch": 1, "pitch": 1}`.
  `python3 -m storyforge doctor` lists the voices installed. Use an ElevenLabs voice only if doctor lists it.
- `source`: where it came from when it was pulled from the web. Never remove it.

Its folder `library/characters/<id>/` holds `refs/` (reference pictures), `model.glb` (a mesh somebody supplied), `art.png` (a 2D
picture somebody supplied), and what Blender builds: `view.glb` and `sprite.png`. Never write those two by hand.

## Designing one

1. `python3 -m storyforge character show <id>` prints the record and lists the reference pictures. Open every reference picture
   with the Read tool before choosing anything; they say more than the words do.
2. Choose the `kind` that comes closest, then set the colours from what you see (skin, hair, top, bottom, shoes, accent as
   `#rrggbb`), the hair style, outfit, build and extras. A real person built under People can be worn as `"look": {"avatar": "<id>"}`.
3. Write `about` and `appearance` in your own words. If the text came from the web, rewrite it; do not keep the source's sentences.
4. Suggest a voice that fits: a child is a light voice at pitch 1.2 to 1.3, a giant is a deep one at pitch 0.75 and stretch 1.2.
5. Run `python3 -m storyforge character picture <id>` and look at `library/characters/<id>.png` with the Read tool. Fix what is
   off and run it again. Say which picture you looked at. Nobody can hear a voice from here: say so and tell the person to press Listen.

If the person only wants to talk about the character, talk. Ask one question at a time, and write down what was decided in `about`.

A character that is a known figure from a film, a comic or a game belongs to its owner. Make it for the person's own stories, say
once that sharing or selling a story with it is theirs to check, and keep the `source` note.

## From the web

`python3 -m storyforge character web "<who or what>"` searches Wikipedia; `character web "<page title>" --pull` makes a character from
that page (its opening paragraph and lead picture, with credit and licence under `source`), and `--into <id>` adds it to an existing
one. `character pull <id> <link>` keeps the picture or `.glb` model behind a direct link. These are the only ways to reach the web
here. A web picture is a reference to design from, not art to paste into a story, unless its licence under `source` allows it.

## Into a story

`python3 -m storyforge character use <id> <story>` does it for any kind of story and prints what to do next:

- **Film**: adds the character to `"cast"` (and its voice to `"voices"`). A character with only a mesh comes in as `"kind": "file"`,
  one with only a picture as `"kind": "picture"` (a standing card); both are statues: place and turn them, do not make them walk or
  talk with their mouths. Then direct them in `scene.py` like any other member of the cast.
- **Story book or a skill's page**: copies `char_<id>.png` (the cut-out picture) and `char_<id>.glb` (the model) into the page folder and
  lists the character under `"characters"` in `story.json`. Load the model with the page's 3D library, or show the picture.
- **Cinematic**: lists the character under `"characters"` in `story.json` with the pictures to look at. Draw it in the film's own
  hand-drawn style from `appearance` and those pictures; do not paste the picture in.

The character is copied in: changing it later in the library does not change stories that already use it.
