"""The story-forge trailer: a showreel cut from the finished stories in this repository, with the claims burned in as type.

Every time is a cue from cues.py (the narration, moved onto the beat grid), never a typed-in second. Each card returns a 1920x1080
picture and depends only on its times. The footage is listed in clips.py and must be pulled once before anything here is drawn."""
from trailer import *
from cues import *
from clips import CLIPS

need(CLIPS)                                  # stops with the command to run if the clips have not been pulled

NIGHT = (34, 26, 48); MUTED = (150, 154, 170); PANEL = (30, 33, 43); EDGE = (74, 79, 100)
PROMPT = "A little robot visits a cookie shop."
PORTRAIT = ["bolt", "mira_the_inventor", "pepper", "captain_marigold", "red_panda", "nana_rose"]      # the sample characters in library/characters
SCENE = ["library/scenes/evening_in_the_park.png", "library/scenes/outside_the_cookie_shop.png"]


def on(T, cue, speed=4.0): return after(T, cue, speed)       # 0 before the cue, 1 a quarter of a second after it


def footage(name, t, T, cx=.5, cy=.5, push=.05, length=2.0):
    """A clip filling the frame: a slow push in, and a small kick on every beat."""
    return cover(clip(name, t), zoom=(1 + push * clamp(t / length)) * B.punch(T, .025), cx=cx, cy=cy)


# ---------------------------------------------------------------- 1 the hook
BURST = ["pip_face", "pix_horse", "shadow_moon", "clay_trio", "cine_sky", "wb_graph", "life_city", "chess"]      # a new style every half beat
THEN = ["pix_monster", "pip_meet", "shadow_throw", "clay_duo", "cine_balloon", "wb_walk"]                     # then one a beat


def c_hook(t, T, D):
    k = int(t / HALF + 1e-6); tt = t - k * HALF
    img = cover(clip(BURST[k % len(BURST)], .5 + tt), zoom=1.1 - .08 * tt / HALF)
    band(img, 720, 1080, .8)
    slam(img, "YOU TELL IT A STORY.", W / 2, 900, after(t, -.12, 6), size=140)          # already landing on the first frame
    return img


def c_made(t, T, D):
    k = int(t / B.beat + 1e-6); tt = t - k * B.beat
    img = cover(clip(THEN[k % len(THEN)], .3 + tt), zoom=1.08 - .06 * tt / B.beat)
    band(img, 700, 1080, .8)
    slam(img, "IT MAKES THIS.", W / 2, 890, after(t, 0, 5), size=210, fill=GOLD)
    return img


# ---------------------------------------------------------------- 2 the promise
def c_chat(t, T, D):
    img = backdrop(INK, NIGHT).copy(); d = ImageDraw.Draw(img)
    wipe_in(img, "DESCRIBE IT IN A CHAT.", W / 2, 250, on(T, PROMISE, 3.5), size=132)
    sent = T >= SEND; y = 470 + (8 if sent else 0)
    d.rounded_rectangle([230, y, 1690, y + 180], 28, fill=PANEL, outline=CORAL if sent else EDGE, width=4)
    p = (T - PROMISE - .15) / max(.2, SEND - PROMISE - .45)
    put(img, text(typed(PROMPT, p, T=T), 58, PAPER, "regular"), 280, y + 90, "lm")
    d.rounded_rectangle([1490, y + 40, 1650, y + 140], 18, fill=WHITE if sent else CORAL)
    put(img, text("Send", 46, CORAL if sent else WHITE, "bold"), 1570, y + 88)
    slide(img, "type it, or say it out loud", W / 2, 760, on(T, PROMISE + B.beat * 2, 3), size=48, dx=0, dy=30, weight="bold", fill=MUTED)
    return img


def c_film(t, T, D):
    img = footage("pip_roll", t, T, length=D)
    band(img, 700, 1080, .8)
    slam(img, "GET A NARRATED FILM.", W / 2, 900, on(T, FILM + .05, 5), size=150, fill=GOLD)
    return img


# ---------------------------------------------------------------- 3 the styles
BOOKS = [("stories/inner_swim/page/poster.jpg", 1.5, .45, .3), ("stories/sensei_champs/page/poster.jpg", 1.42, .5, .3),      # picture, zoom, centre:
         ("stories/walk_zoo_baby_zooyan/page/poster.jpg", 1.15, .4, .5)]                                                          # framed to leave their captions out
DECKS = [("film/assets/deck_poster.png", 1.0, .5, .5), ("film/assets/deck_sketch.png", 1.0, .5, .5),                          # three slides of stories/tell_it_your_story,
         ("film/assets/deck_keynote.png", 1.0, .5, .5)]                                                                          # each drawn in a different style of deck
STYLE = [  # the name, a small line over it, what is shown (two clips, the cut between them on the beat; one clip; or a list of stills), where the label sits
    ("3D FILM", "RENDERED IN BLENDER", ("pip_meet", "chess"), "bl"),
    ("CLAYMATION", "STOP-MOTION CLAY", ("clay_duo", "clay_trio"), "tl"),
    ("TECH TIMELINE", "A HARDWARE MUSEUM IN 3D", ("tl_drive", "tl_stack"), "bl"),
    ("STORY BOOK", "INTERACTIVE 3D YOU STEER", BOOKS, "bl"),
    ("CINEMATIC", "HAND-DRAWN 2D", ("cine_balloon", "cine_sky"), "tl"),
    ("PIXEL STORY", "RETRO PIXEL ART", ("pix_horse", "pix_monster"), "tl"),
    ("LIFE STORY", "DARK CEL DOCUMENTARY", ("life_city", "life_room"), "tl"),
    ("SHADOW PUPPET", "PAPER SCREEN, LAMP LIGHT", ("shadow_moon", "shadow_throw"), "bl"),
    ("WHITEBOARD", "A MARKER THAT DRAWS ITSELF", ("wb_walk",), "bl"),
    ("MAP STORY", "REAL BORDERS, A FLYING CAMERA", ("map_fly", "map_number"), "bl"),
    ("PRESENTATION", "SLIDES IN NINE LOOKS", DECKS, "bl"),
]
assert len(STYLE) == N
STYLE = [(a, f"STYLE {i + 1} OF {N}  ·  {b}", c, d) for i, (a, b, c, d) in enumerate(STYLE)]
TILE = ["pip_face", "clay_trio", "tl_drive", BOOKS[0], "cine_sky", "pix_horse", "life_city", "shadow_moon", "wb_graph", "map_fly", DECKS[0]]
TOP = 6                                      # tiles in the top row; the rest sit centred in the bottom row


def book(b, p): return kenburns(picture(b[0]), p, z0=b[1], z1=b[1] * 1.06, c0=b[2:], c1=b[2:])


def c_styles(t, T, D):
    img = backdrop(INK, NIGHT).copy()
    tiles = [book(x, t / D) if isinstance(x, tuple) else clip(x, t, loop=True) for x in TILE]
    ps = [on(T, c, 5) for c in TILES]; cw = (W - 120 - 18 * (TOP - 1)) / TOP; low = N - TOP; x0 = (W - low * cw - 18 * (low - 1)) / 2
    grid(img, tiles[:TOP], TOP, 1, ps[:TOP], box=(60, 50, W - 60, 300)); grid(img, tiles[TOP:], low, 1, ps[TOP:], box=(x0, 780, W - x0, 1030))
    k = sum(1 for c in TILES if T >= c)                                         # how many tiles are up: the counter
    if k:
        counter(img, k, 330, 540, 250, p=(T - TILES[k - 1]) * 7, fill=GOLD)
        put(img, text("STYLES.", 170), 500, 540, "lm")
    slab(img, "ONE CHAT.", 1250, 544, on(T, ONE, 5), size=100)
    return img


def style_card(i):
    title, sub, shots, corner = STYLE[i]; start = M[i]; mid = B.snap((M[i] + M[i + 1]) / 2)

    def fn(t, T, D):
        if shots is DECKS:                                                       # slides: shown whole, side by side, each popping in
            img = backdrop(INK, NIGHT).copy()
            for j, x in enumerate(shots):
                p = on(T, start + j * HALF / 2, 5)
                if p > 0: put(img, framed(picture(x[0]), 584, 328, 14), 376 + j * 584, 430 + 8 * math.sin(T * 2 + j), scale=max(.02, back(p)) * (.94 + .04 * clamp(t / D)), alpha=clamp(p * 4))
        elif isinstance(shots, list):                                            # stills: three slanted panels, each pushing in
            img = backdrop(INK, NIGHT).copy()
            split(img, [book(x, t / D) for x in shots], [on(T, start + j * HALF / 2, 5) for j in range(3)])
        elif len(shots) == 1 or T < mid: img = footage(shots[0], t, T)
        else: img = footage(shots[1], T - mid, T)
        lower_third(img, title, sub, on(T, start + .04, 3.2), y=900 if corner == "bl" else 210)
        return img
    return fn


# ---------------------------------------------------------------- 4 what else
SHELF = [("CHARACTERS", 420, 470), ("SCENES", 1040, 470), ("VOICES", 1560, 470), ("MUSIC", 700, 650), ("SKILLS", 1210, 650)]      # the Library's five tabs


def c_lib(t, T, D):
    img = backdrop(NIGHT, INK).copy()
    slam(img, "BUILD YOUR LIBRARY.", W / 2, 210, on(T, LIB + .05, 5), size=160)
    for j, ((name, x, y), c) in enumerate(zip(SHELF, SHELVES)):
        slab(img, name, x, y, on(T, c, 5), size=88, anchor="m", **({"bg": TEAL, "fg": INK} if j % 2 else {}))
    slide(img, "Make it once. Use it in every story.", W / 2, 920, on(T, SHELVES[-1] + HALF, 3), size=58, dx=0, dy=30, weight="bold", fill=PAPER)
    return img


def c_chars(t, T, D):
    img = backdrop(INK, NIGHT).copy()
    slam(img, "MAKE A CHARACTER ONCE.", W / 2, 150, on(T, CHARS, 5), size=120)
    for j, (name, c) in enumerate(zip(PORTRAIT, PORTRAITS)):
        p = on(T, c, 5)
        if p > 0: put(img, framed(picture(f"library/characters/{name}.png"), 280, 350, 20), 210 + j * 300, 520 + 10 * math.sin(T * 2 + j), scale=max(.02, back(p)), alpha=clamp(p * 4))
    slab(img, "CAST IT IN ANY STORY.", W / 2, 890, on(T, CAST, 3.5), size=104, anchor="m")
    return img


def c_scenes(t, T, D):
    img = backdrop(INK, NIGHT).copy()
    split(img, [kenburns(picture(x), t / 2.5, z0=1.02, z1=1.12) for x in SCENE], [on(T, SCENES + j * HALF, 5) for j in range(2)], skew=140)
    band(img, 700, 1080, .8)
    slam(img, "BUILD SCENES.", W / 2, 900, on(T, SCENES + .05, 5), size=180)
    return img


def c_voices(t, T, D):
    img = backdrop(NIGHT, INK).copy(); d = ImageDraw.Draw(img); n = 56; p = ease_out(on(T, VOICES, 3))
    for j in range(n):                                                           # a voice as moving bars
        a = abs(math.sin(j * .61 + T * 8.3) * math.sin(j * .17 - T * 3.1)) * (.35 + .65 * math.sin(math.pi * (j + .5) / n)) * p
        x = 220 + j * (W - 440) / n; hh = 12 + 170 * a
        d.rounded_rectangle([x, 610 - hh, x + 16, 610 + hh], 8, fill=CORAL if j % 7 else GOLD)
    slam(img, "CHOOSE VOICES.", W / 2, 220, on(T, VOICES + .05, 5), size=180)
    slide(img, "Narrated by Piper voices that run on your computer.", W / 2, 930, on(T, VOICES + B.beat, 3), size=54, dx=0, dy=30, weight="bold", fill=PAPER)
    return img


def c_lang(t, T, D):
    img = footage("hindi_court", t, T, length=D)                                 # the Ramayana, written and narrated in Hindi
    band(img, 640, 1080, .85)
    slam(img, "IN YOUR LANGUAGE.", W / 2, 850, on(T, LANG + .05, 5), size=170)
    slide(img, "Natural voices for 27 languages.", W / 2, 985, on(T, LANG + B.beat, 3), size=54, dx=0, dy=24, weight="bold", fill=GOLD)
    return img


AGENT = [("CLAUDE CODE", 620, 480), ("CODEX", 1280, 480), ("GEMINI", 600, 660), ("ANTIGRAVITY", 1250, 660)]      # the four in Settings, AI agents


def c_agents(t, T, D):
    img = backdrop(INK, NIGHT).copy()
    slam(img, "PICK YOUR CODING AGENT.", W / 2, 210, on(T, AGENTS + .05, 5), size=132)
    for j, ((name, x, y), c) in enumerate(zip(AGENT, NAMES)):
        slab(img, name, x, y, on(T, c, 5), size=92, anchor="m", **({"bg": TEAL, "fg": INK} if j in (1, 2) else {}))
    slide(img, "One for stories, another for characters, if you like.", W / 2, 920, on(T, NAMES[-1] + HALF, 3), size=54, dx=0, dy=30, weight="bold", fill=PAPER)
    return img


def c_open(t, T, D):
    img = backdrop(NIGHT, INK).copy(); d = ImageDraw.Draw(img); p = ease_out(on(T, OPEN, 2.5))
    for j in range(40):                                                          # a row of memory cells lighting up, left to right
        x = 240 + j * 36; lit = j < int(40 * p * .8)
        d.rounded_rectangle([x, 560, x + 26, 640], 6, fill=(GOLD if j % 9 == 0 else CORAL) if lit else PANEL, outline=EDGE)
    slam(img, "RUN OPEN MODELS.", W / 2, 260, on(T, OPEN + .05, 5), size=180)
    slab(img, "ON YOUR OWN GRAPHICS CARD.", W / 2, 780, on(T, LOCAL, 3.5), size=84, anchor="m", bg=TEAL, fg=INK)
    slide(img, "Free to use. Nothing they read leaves this machine.", W / 2, 950, on(T, LOCAL + B.beat, 3), size=52, dx=0, dy=24, weight="bold", fill=PAPER)
    return img


def c_code(t, T, D):
    img = backdrop(INK, NIGHT).copy()
    split(img, [clip("wb_walk", .1 + t * .45), clip("pip_shop", max(0, T - BLENDER))], [on(T, CODE, 5), on(T, BLENDER, 5)], skew=140)
    slab(img, "DRAWN IN CODE.", 90, 170, on(T, CODE + .1, 3.5), size=92)
    slab(img, "RENDERED IN BLENDER.", W - 100, 800, on(T, BLENDER + .1, 3.5), size=92, anchor="r", bg=TEAL, fg=INK)
    band(img, 880, 1080, .85, soft=70)
    slide(img, "Not made by an AI image or video generator.", W / 2, 975, on(T, BLENDER + B.beat, 3), size=50, dx=0, dy=24, weight="bold", fill=PAPER)
    return img


def c_studio(t, T, D):
    img = backdrop(INK, NIGHT).copy(); p = on(T, STUDIO, 3)                       # two rows of the studio's own story shelf, drifting past each other
    img.paste(_row(0), (int(60 + 50 * t - (1 - ease_out(p)) * 500), 70)); img.paste(_row(1), (int(-560 + 60 * t + (1 - ease_out(p)) * 500), 70 + 337 + 26))
    band(img, 800, 1080, .9, soft=60)
    slide(img, "A STUDIO", 100, 950, on(T, STUDIO + .05, 4), size=96, anchor="lm", fill=PAPER)
    slab(img, "ON YOUR OWN COMPUTER.", 100 + text("A STUDIO", 96).width + 6, 950, on(T, OWN, 3.5), size=78)
    return img


@functools.lru_cache(maxsize=2)
def _row(k):
    im = picture(f"film/assets/studio_row_{'ab'[k]}.png"); s = 337 / im.height if k == 0 else 1.42
    return im.resize((int(im.width * s), int(im.height * s)), Image.LANCZOS)


# ---------------------------------------------------------------- 5 the end card
def c_end(t, T, D):
    img = shade(cover(clip("pip_shop", t * .5), zoom=1.15).filter(ImageFilter.GaussianBlur(14)), .82)        # the shop, far out of focus
    p = on(T, END + .03, 4); s = max(.02, back(p)); f = face(290); w1 = f.getlength("story-"); w2 = f.getlength("forge"); x0 = W / 2 - (w1 + w2) / 2 * s
    put(img, text("story-", 290, PAPER), x0 + w1 * s / 2, 400, scale=s, alpha=clamp(p * 4))
    put(img, text("forge", 290, CORAL), x0 + (w1 + w2 / 2) * s, 400, scale=s, alpha=clamp(p * 4))
    slide(img, "Describe a story. Get a narrated film.", W / 2, 640, on(T, TAGLINE, 3), size=66, dx=0, dy=30, weight="bold", fill=PAPER)
    slab(img, "TELL IT YOUR STORY.", W / 2, 830, on(T, TELL, 3.5), size=100, anchor="m")
    return img


TRANS = ["zoom", "whip", "flash", "whip_back", "flash", "zoom", "whip", "flash", "whip_back", "zoom", "flash"]
run_trailer([card(HOOK, c_hook), card(MADE, c_made, "flash", .15), card(PROMISE, c_chat, "whip"), card(FILM, c_film, "whip"),
             card(STYLES, c_styles, "zoom", .25)] +
            [card(M[i], style_card(i), TRANS[i], .16) for i in range(N)] +
            [card(LIB, c_lib, "wipe", .25), card(CHARS, c_chars, "whip"), card(SCENES, c_scenes, "whip"), card(VOICES, c_voices, "flash"), card(LANG, c_lang, "whip"), card(AGENTS, c_agents, "flash"), card(OPEN, c_open, "whip"), card(CODE, c_code, "whip_back"),
             card(STUDIO, c_studio, "zoom", .25), card(END, c_end, "flash", .35)])
