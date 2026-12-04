"""The Two-Minute Rule: sixteen scenes, one per one or two lines of narration.

Every time comes from the narration: scene starts from line(i), and each label, caption and gag from a named cue in cues.py
(which is word(...) underneath). Nothing is typed in as seconds, so the film follows the script when the words change.
Every frame depends only on t (seconds into the scene) and T (seconds into the film)."""
import math
from PIL import Image, ImageDraw
from engine import *                       # W, H, put, put_prop, tag, caption, bubble, backdrop, ground, SKIES, ease, lerp, mixc, run_video
from sfkit import line, after
from cast import *
import cues as C

CHALK = (232, 236, 226)


# ---------------- helpers ----------------
def comp(img, c, x, y):
    """Composite sprite c with its top left at (x, y), cropping whatever falls outside the picture.
    (Image.alpha_composite refuses a negative position, and the engine's put() passes one for anything near the top or left edge.)"""
    x, y = int(x), int(y); cx, cy = max(0, -x), max(0, -y)
    if cx >= c.width or cy >= c.height or x >= img.width or y >= img.height: return
    if cx or cy: c = c.crop((cx, cy, c.width, c.height))
    img.alpha_composite(c, (max(0, x), max(0, y)))


def sprite(img, fn, w, h, x, y, s=1, flip=False, alpha=1.0):
    """Draw a prop, fn(d, cx, bottom), on its own w x h canvas and place it with its bottom centre at (x, y).
    Unlike put_prop, s may be any size (2.6, 0.5), so things can grow and shrink smoothly, and it may hang off any edge."""
    c = Image.new("RGBA", (w, h), (0, 0, 0, 0)); fn(ImageDraw.Draw(c), w // 2, h - 2)
    if flip: c = c.transpose(Image.FLIP_LEFT_RIGHT)
    if s != 1: c = c.resize((max(1, round(w * s)), max(1, round(h * s))), Image.NEAREST)
    if alpha < 1: c.putalpha(c.getchannel("A").point(lambda v: int(v * max(0, alpha))))
    comp(img, c, x - c.width / 2, y - (h - 2) * s)


def actor(img, fn, pose, fr, x, y, s=1, flip=False):
    """put(), but safe at the edges of the picture: for characters who walk in, drop in from above or stand tall at s=4."""
    sprite(img, lambda d, cx, by: fn(d, cx, by, pose, fr), 40, 58, x, y, s, flip)


def ticker(fill):                          # Tick with its dial showing how much of the two minutes has gone
    return lambda d, x, y, p="idle", f=0: tick(d, x, y, p, f, fill=fill)


def shade(img, col, a):
    if a > 0: img.alpha_composite(Image.new("RGBA", (W, H), tuple(col) + (int(min(255, a)),)))


def readout(d, x, y, secs, col=(120, 240, 140), pop=1.0):
    """A digital clock face, m:ss, centred on x with its top at y."""
    if pop <= .05: return
    y = int(y + (1 - ease(pop)) * 8); s = max(0, int(secs)); txt = f"{s // 60}:{s % 60:02d}"
    d.rectangle([x - 25, y - 1, x + 25, y + 23], fill=K); d.rectangle([x - 24, y, x + 24, y + 22], fill=(34, 40, 46))
    d.rectangle([x - 24, y, x + 24, y + 1], fill=(70, 80, 90)); tw = d.textlength(txt, font=F16); d.text((x - tw / 2, y + 2), txt, font=F16, fill=col)


def struck(d, x, y, text, T, t_pop, t_strike):
    """A red tag for the big intimidating version of the task, crossed out at t_strike."""
    tag(d, x, y, text, "bad", after(T, t_pop))
    if T > t_strike:
        w = int(d.textlength(text, font=F8)) + 23; k = ease((T - t_strike) * 6); x0 = x - w / 2
        d.line([x0, y + 1, x0 + w * k, y + 1], fill=K)


def br(T): return int(T * 2) % 2           # a slow frame for idle poses: breathing


def sparkle(d, x, y, T, col=(255, 255, 255), r=3):
    k = abs(math.sin(T * 7 + x)); n = int(1 + r * k)
    d.line([x - n, y, x + n, y], fill=col); d.line([x, y - n, x, y + n], fill=col)


def room(img, wall, floor, fy=172, window=None, sky=(150, 200, 240), sun=False, moon=False, rays=False, tiles=False, T=0):
    """An indoor set: a wall, a floor from fy down, and optionally a window (x, y, w, h) with day sky, a low sun or a moon."""
    d = ImageDraw.Draw(img); d.rectangle([0, 0, W, fy], fill=wall); line_c = mixc(wall, (0, 0, 0), .07)
    if tiles:
        for x in range(0, W, 16): d.line([x, 0, x, fy], fill=line_c)
        for y in range(4, fy, 16): d.line([0, y, W, y], fill=line_c)
    else:
        for x in range(0, W, 24): d.line([x, 0, x, fy], fill=line_c)
    d.rectangle([0, fy, W, H], fill=floor)
    if tiles:
        for k in range(-2, 26):
            for r in range(3):
                if (k + r) % 2: d.polygon([(k * 20 - r * 6, fy + r * 15), (k * 20 + 20 - r * 6, fy + r * 15), (k * 20 + 14 - r * 6, fy + r * 15 + 15), (k * 20 - 6 - r * 6, fy + r * 15 + 15)], fill=mixc(floor, (0, 0, 0), .12))
    else:
        for x in range(-40, W + 40, 30): d.line([x, fy, x - 30, H], fill=mixc(floor, (0, 0, 0), .15))
    d.rectangle([0, fy - 2, W, fy + 1], fill=mixc(wall, (0, 0, 0), .32))
    if window:
        x, y, w, h = window
        d.rectangle([x - 3, y - 3, x + w + 3, y + h + 3], fill=(44, 34, 44)); d.rectangle([x, y, x + w, y + h], fill=sky)
        if moon:
            d.ellipse([x + w - 24, y + 6, x + w - 10, y + 20], fill=(250, 244, 210)); d.ellipse([x + w - 20, y + 4, x + w - 6, y + 18], fill=sky)
            for k in range(6):
                if math.sin(T * 3 + k * 2) > -.5: d.point((x + 6 + k * 9, y + 8 + (k * 17) % (h - 16)), fill=(255, 255, 220))
        if sun: d.ellipse([x + w * .3, y + h * .35, x + w * .3 + 26, y + h * .35 + 26], fill=(255, 240, 180)); d.ellipse([x + w * .3 + 4, y + h * .35 + 4, x + w * .3 + 22, y + h * .35 + 22], fill=(255, 252, 220))
        d.line([x + w // 2, y, x + w // 2, y + h], fill=(44, 34, 44), width=2); d.line([x, y + h // 2, x + w, y + h // 2], fill=(44, 34, 44), width=2)
        d.rectangle([x - 5, y + h + 3, x + w + 5, y + h + 5], fill=(70, 54, 60))
        if rays:
            ry = Image.new("RGBA", (W, H), (0, 0, 0, 0)); rd = ImageDraw.Draw(ry); a = int(34 + 10 * math.sin(T * 1.5))
            rd.polygon([(x, y), (x + w, y), (x + w + 190, H), (x + 60, H)], fill=(255, 236, 170, a)); img.alpha_composite(ry)
    return ImageDraw.Draw(img)


def pile(img, x, y, T, hoppers=3, gone=0):
    """The pile of things you keep meaning to do: sticky notes in a heap, a few of them alive. `gone` takes notes off the top."""
    d = ImageDraw.Draw(img); cells = [(row, i, n) for row, n in enumerate((7, 6, 5, 3, 2)) for i in range(n)]
    for row, i, n in cells[:len(cells) - gone]:
        px = x - n * 6 + i * 12 + (row * 5 + i * 3) % 4; py = y - row * 9
        c = NOTE_COLS[(row + i * 3) % 4]; R(d, px, py - 9, px + 9, py, c); d.line([px + 2, py - 6, px + 6, py - 6], fill=dk(c)); d.point((px + 9, py), fill=dk(c))
    for i in range(hoppers):
        hop = abs(math.sin(T * 3 + i * 1.9)) * 5
        put(img, lambda dd, xx, yy, p, f, i=i: note(dd, xx, yy, p, f, col=i + 1), "sad" if i == 1 else "idle", int(T * 3 + i) % 2, x - 26 + i * 26, y - (44 if i == 1 else 26) - hop)


def kitchen_unit(d, x, y, n, frame, water=False, racked=0, city=True, ext=True):
    """The sink with its dish tower (n plates) and, with ext, a stretch of counter to the right holding the drying rack."""
    if ext:
        R(d, x + 32, y - 30, x + 72, y, (226, 222, 210)); d.rectangle([x + 32, y - 30, x + 72, y - 26], fill=(156, 156, 168))
        d.rectangle([x + 36, y - 20, x + 68, y - 3], outline=(190, 186, 172)); rack(d, x + 52, y - 31, racked)
    sink(d, x, y, water, frame); dish_tower(d, x - 22, y - 31, n, frame, city)


def bubbles(d, x, y, T, n=7):
    for i in range(n):
        ph = (T * .7 + i / n) % 1; bx = x + math.sin(T * 2 + i * 2.1) * 9 + (i * 7) % 11 - 5; by = y - ph * 46; r = 1 + (i % 3)
        d.ellipse([bx - r, by - r, bx + r, by + r], outline=(255, 255, 255)); d.point((bx - r + 1, by - r + 1), fill=(210, 240, 255))


# ---------------- 1. the hook: three weeks of avoiding one small thing ----------------
def calendar(d, x, y, crossed, T):
    R(d, x, y, x + 125, y + 104, (250, 248, 240)); d.rectangle([x, y, x + 125, y + 13], fill=(200, 60, 60)); d.text((x + 34, y + 2), "THIS MONTH", font=F8, fill=(255, 255, 255))
    for k in range(28):
        cx, cy = x + 4 + (k % 7) * 17, y + 18 + (k // 7) * 21
        d.rectangle([cx, cy, cx + 14, cy + 18], outline=(200, 200, 210)); tiny(d, cx + 2, cy + 2, str(k + 1), (150, 150, 160))
        if k < crossed:
            d.line([cx + 3, cy + 8, cx + 11, cy + 16], fill=(200, 40, 60), width=2); d.line([cx + 11, cy + 8, cx + 3, cy + 16], fill=(200, 40, 60), width=2)
        elif k == crossed and int(T * 4) % 2: d.rectangle([cx, cy, cx + 14, cy + 18], outline=(240, 170, 40), width=2)


def s_hook(img, t, T):
    d = room(img, (206, 218, 232), (150, 110, 80), window=(24, 30, 58, 50), T=T)
    days = int(21 * min(1, max(0, (T - .5) / (C.WEEKS - .5))))
    calendar(d, 226, 36, days, T)
    put(img, dressed("hoodie", "worried" if T > C.THING else "neutral"), "action", br(T), 150, 204, s=2)      # busy with the phone, back to the thing
    nx = 96 + 6 * math.sin(T * 2.2)                                                                          # the thing, hovering at your shoulder
    put(img, note, "sad" if T > C.WEEKS else "idle", int(T * 4) % 2, nx, 150 + 3 * math.sin(T * 3.1), s=2)
    tag(d, nx, 88, "THE THING", "plain", after(T, C.THING))
    tag(d, 288, 154, f"DAY {max(1, days)}" if T < C.WEEKS + .3 else "3 WEEKS", "bad", after(T, C.WEEKS - .9))
    caption(d, "ONLY 2 MINUTES?", after(T, C.ONLY2), y=8)


# ---------------- 2. the pile: a slow pan past everything you keep meaning to do ----------------
def s_pile(img, t, T):
    camx = 140 * ease((t - 1.2) / 2.5)
    d = room(img, (236, 206, 164), (160, 112, 78), T=T)
    for k in range(3):                                                                                       # pictures on the wall, to show the pan
        fx = 130 + k * 170 - camx; d.rectangle([fx, 16, fx + 30, 38], fill=(60, 44, 44)); d.rectangle([fx + 2, 18, fx + 28, 36], fill=[(120, 170, 150), (210, 150, 110), (140, 150, 200)][k])
        d.polygon([(fx + 4, 35), (fx + 12, 25), (fx + 20, 35)], fill=(250, 250, 240))
    pile(img, 78 - camx, 196, T)
    tag(d, 78 - camx, 110, "THE PILE", "plain", after(T, C.PILE))
    # the run: shoes under a cobweb
    sx = 196 - camx
    put_prop(img, lambda p: shoes(p, 16, 12), 32, 14, sx, 196, s=3)
    d.line([sx - 34, 172, sx - 4, 196], fill=(240, 240, 240)); d.line([sx - 34, 196, sx - 20, 172], fill=(240, 240, 240)); d.line([sx - 30, 184, sx - 14, 188], fill=(240, 240, 240))
    sy = 96 + 14 * math.sin(T * 1.7); d.line([sx + 24, 0, sx + 24, sy], fill=(240, 240, 240))                # a spider, in no hurry
    d.rectangle([sx + 22, sy, sx + 26, sy + 3], fill=K); d.line([sx + 19, sy + 1 + int(T * 6) % 2, sx + 29, sy + 1 + int(T * 6) % 2], fill=K)
    tag(d, sx - 4, 146, "THE RUN", "lock", after(T, C.RUN))
    # the report: a desk and a dark laptop
    dx = 312 - camx
    R(d, dx - 46, 150, dx + 46, 156, (150, 104, 70)); R(d, dx - 40, 158, dx - 36, 196, (120, 80, 56)); R(d, dx + 36, 158, dx + 40, 196, (120, 80, 56))
    sprite(img, lambda p, x, y: laptop(p, x, y, on=False), 52, 32, dx, 148, s=2)
    for k in range(3): tiny(d, dx + 50 + k * 8, 98 - k * 12 - int(T * 5 + k) % 3, "Z", (150, 120, 170), s=1 + (k > 0))
    tag(d, dx, 76, "THE REPORT", "lock", after(T, C.REPORT))
    # the dishes: a tower with a flag and a population
    kx = 440 - camx; n = int(lerp(4, 11, ease((T - C.DISHES + .4) / 1.6)))
    sprite(img, lambda p, x, y: kitchen_unit(p, x, y, n, int(T * 10), city=T > C.CITY, ext=False), 80, 96, kx, 198, s=2)
    tag(d, kx + 30, 76, "THE DISHES", "lock", after(T, C.DISHES))
    tag(d, kx + 30, 96, f"POPULATION: {int(2 + (T - C.CITY) * 9)}", "bad", after(T, C.CITY))


# ---------------- 3. later: the imp sees you to bed ----------------
def s_later(img, t, T):
    d = room(img, (52, 50, 92), (70, 56, 64), window=(22, 28, 64, 54), sky=(20, 24, 60), moon=True, T=T)
    put_prop(img, lambda p: bed(p, 34, 30), 68, 32, 150, 198, s=2, ay=30)
    put(img, dressed("pajamas", "tired"), "idle", 0, 106, 168, rot=90, s=2)
    for k in range(3):
        ph = (T * .5 + k / 3) % 1; tiny(d, 86 + ph * 22, 134 - ph * 30, "Z", (190, 190, 240), s=1 + k % 2)
    hop = abs(math.sin(T * 5)) * 7
    put(img, imp, "walk", int(T * 5) % 2, 196, 166 - hop, s=2)                                                # bouncing on the end of the bed
    for k in range(3):                                                                                       # the tasks, left on the floor
        put(img, lambda dd, x, y, p, f, k=k: note(dd, x, y, p, f, col=k), "sad", int(T * 2 + k) % 2, 268 + k * 34, 206, s=2)
    tag(d, 210, 78, "THE LATER IMP", "bad", after(T, C.IMP))
    bubble(d, 100, 122, "I'LL DO IT LATER...", after(T, C.LATER))
    tag(d, 316, 34, f"DAY {22 + int(t * 2.5)}", "night", after(T, line(2) + .9))


# ---------------- 4. inside the head: the brain looks straight past the first step ----------------
def s_head(img, t, T):
    d = ImageDraw.Draw(img); d.rectangle([0, 0, W, H], fill=(28, 22, 52))
    for k in range(26):                                                                                      # stray thoughts
        x = (k * 61 + T * (6 + k % 5)) % W; y = (k * 37) % 190
        if math.sin(T * 3 + k) > 0: d.point((x, y), fill=(120, 110, 190))
    d.rectangle([0, 196, W, H], fill=(44, 36, 76)); d.line([0, 196, W, 196], fill=(80, 70, 130))
    # what the brain is looking at: the whole mountain, far off, in its beam
    beam = Image.new("RGBA", (W, H), (0, 0, 0, 0)); bd = ImageDraw.Draw(beam); sw = 6 * math.sin(T * 1.6)
    bd.polygon([(214, 92), (W, 14 + sw), (W, 104 + sw)], fill=(255, 216, 90, 120)); img.alpha_composite(beam)
    sprite(img, lambda p, x, y: mountain(p, x, y, 0, "none"), 100, 80, 338, 112 + sw * .5, s=1)
    # the head, in profile, cut open
    d.rounded_rectangle([30, 26, 214, 240], 34, fill=K); d.rounded_rectangle([32, 28, 212, 240], 32, fill=SKIN)
    d.polygon([(212, 108), (228, 128), (212, 134)], fill=K); d.polygon([(211, 111), (225, 128), (211, 132)], fill=SKIN)       # nose
    d.rounded_rectangle([26, 16, 216, 62], 22, fill=K); d.rounded_rectangle([28, 18, 214, 60], 20, fill=HAIR); d.rectangle([28, 44, 60, 130], fill=HAIR); d.rectangle([26, 44, 27, 130], fill=K)
    d.line([186, 172, 212, 172], fill=dk(SKIN, .6), width=2)                                                 # mouth
    d.rectangle([62, 60, 190, 152], fill=K); d.rectangle([64, 62, 188, 150], fill=(58, 40, 84))                # the room inside
    d.rectangle([64, 140, 188, 150], fill=(84, 60, 110)); d.rectangle([188, 84, 213, 102], fill=(58, 40, 84))  # floor, and the eye: a window
    d.rectangle([203, 84, 213, 102], fill=(240, 244, 255)); d.rectangle([209, 88 + int(sw / 4), 213, 95 + int(sw / 4)], fill=K)
    for k in range(5):                                                                                       # the control panel
        d.rectangle([72 + k * 8, 132, 76 + k * 8, 136], fill=[(240, 90, 90), (250, 210, 80), (110, 220, 130)][(k + int(T * 3)) % 3])
    d.rectangle([68, 138, 114, 140], fill=(120, 96, 150))
    seen = T > C.NEVER
    put(img, brain, "look", int(T * 4) % 2, 150, 142, s=2)
    tag(d, 126, 40, "INSIDE YOUR HEAD", "night", after(T, C.HEAD))
    # the first step, right under its nose
    d.rectangle([251, 185, 289, 196], fill=K); d.rectangle([252, 186, 288, 196], fill=(110, 220, 130)); d.rectangle([252, 186, 288, 187], fill=(180, 250, 180)); tiny(d, 258, 189, "STEP 1", (30, 90, 50))
    if int(T * 3) % 2: d.polygon([(266, 176), (274, 176), (270, 182)], fill=(255, 214, 70))
    tag(d, 270, 164, "THE FIRST STEP", "done", after(T, C.STEP))
    if seen: bubble(d, 132, 82, "WHAT STEP?", after(T, C.NEVER + .5))


# ---------------- 5. the whole mountain, which turns out to have teeth ----------------
def s_mountain(img, t, T):
    woke = T >= C.MONSTER; grow = ease((T - C.GROWS) / 1.7); s = 2 + .6 * grow
    backdrop(img, "day", t * 4, T); d = ImageDraw.Draw(img); ground(d, "day", t * 4)
    if woke: shade(img, (44, 14, 60), 80 + 60 * grow)
    if 0 <= T - C.MONSTER < .12: shade(img, (255, 240, 240), 150)
    shake = int(math.sin(T * 55) * 2) if 0 < T - C.MONSTER < .5 or (0 < grow < 1 and int(T * 6) % 2) else 0
    mx = 266 - 16 * grow + shake
    sprite(img, lambda p, x, y: mountain(p, x, y, int(T * 4), "monster" if woke else "none"), 100, 80, mx, 183, s=s)
    d = ImageDraw.Draw(img)
    for i in range(7):                                                                                       # more things to do, landing on it all the time
        ph = (T * .45 + i / 7) % 1; nx = 196 + i * 23; top = 183 - s * max(3, 62 - abs(nx - 266) * 1.5); ny = -8 + (top + 8) * ph
        c = NOTE_COLS[i % 4]; R(d, nx + 4 * math.sin(T * 4 + i), ny - 5, nx + 4 * math.sin(T * 4 + i) + 5, ny, c)
    if T < C.BACK: x = lerp(18, 96, min(1, t / 2.2)); moving = t < 2.2
    else: k = min(1, (T - C.BACK) / 2.8); x = lerp(96, 38, k); moving = k < 1
    jump = 7 * max(0, 1 - abs(T - C.MONSTER - .18) / .18) if woke else 0
    actor(img, dressed("hoodie", "worried" if woke else "neutral"), "walk" if moving else "idle", int(T * 6) % 2 if moving else br(T), x, 181 - jump, s=1)
    if not woke: tag(d, 138, 70, "THE WHOLE MOUNTAIN", "plain", after(T, C.MOUNTAIN))
    else: caption(d, "A MONSTER!", after(T, C.MONSTER), y=190, col=(255, 90, 80))
    tag(d, 66, 128, f"DREAD: {int(100 + 180 * grow)}%", "bad", after(T, C.GROWS))


# ---------------- 6. the rule, and Tick ----------------
def sunburst(img, cx, cy, T, c0, c1, n=12):
    d = ImageDraw.Draw(img); d.rectangle([0, 0, W, H], fill=c0)
    for k in range(n):
        a0 = T * .25 + k * 2 * math.pi / n; a1 = a0 + math.pi / n
        d.polygon([(cx, cy), (cx + 600 * math.cos(a0), cy + 600 * math.sin(a0)), (cx + 600 * math.cos(a1), cy + 600 * math.sin(a1))], fill=c1)


def s_rule(img, t, T):
    sunburst(img, 106, 112, T, (70, 128, 218), (94, 152, 234)); d = ImageDraw.Draw(img); ground(d, "day", 0)
    fall = min(1, t / .4); ty = 180 - (1 - fall) ** 2 * 230 - (abs(math.sin((t - .4) * 6)) * 5 if t > .4 else 0)
    took = 20 * min(1, max(0, (T - line(7)) / (C.NOW + .4 - line(7)))); done = T > C.NOW + .4
    actor(img, ticker(took / 120), "cheer" if T < line(7) - .3 or done else "idle", int(T * 4) % 2, 100, ty, s=4)
    caption(d, "THE TWO-MINUTE RULE", after(T, C.RULE), y=8)
    k = ease((T - line(7) + .5) * 2.5)                                                                       # you arrive with a message to answer
    if k > 0:
        yx = lerp(W + 30, 304, k); buzz = int(math.sin(T * 40) * 1.5) if T < C.LESS else 0
        actor(img, dressed("hoodie", "happy" if done else "neutral"), "cheer" if done else "action", int(T * 4) % 2, yx, 180, s=2)
        sprite(img, lambda p, x, y: phone(p, x, y, notes=1, sent=T > C.NOW), 30, 30, yx - 50 + buzz, 152, s=2)
        readout(d, 196, 94, took, (120, 240, 140) if done else (255, 214, 70), after(T, line(7) + .2))
    tag(d, 282, 50, "UNDER 2 MINUTES?", "lock", after(T, C.LESS))
    tag(d, 282, 70, "DO IT NOW", "done", after(T, C.NOW))


# ---------------- 7. bigger than that: a chalkboard, and only the first sliver ----------------
def s_first(img, t, T):
    d = ImageDraw.Draw(img); d.rectangle([0, 0, W, H], fill=(214, 200, 176)); d.rectangle([0, 172, W, H], fill=(150, 110, 80)); d.rectangle([0, 170, W, 173], fill=(120, 100, 86))
    d.rectangle([14, 6, 370, 158], fill=K); d.rectangle([16, 8, 368, 156], fill=(150, 104, 70)); d.rectangle([22, 14, 362, 150], fill=(40, 74, 62))
    d.rectangle([150, 152, 164, 155], fill=(250, 250, 250)); d.rectangle([180, 151, 200, 155], fill=(120, 90, 110))                 # chalk, eraser
    for k in range(9): d.point((40 + k * 37, 26 + (k * 29) % 110), fill=(70, 104, 92))
    x0, x1, y0, y1 = 40, 344, 84, 104; lit = T > C.FIRST; dim = ease((T - C.ONLY) * 3)
    d.rectangle([x0, y0, x1, y1], outline=CHALK)
    for x in range(68, x1 - 2, 6):                                                                           # the rest of it, marching
        if (x // 6 + int(T * 5)) % 3: d.line([x, y0 + 4, x, y1 - 4], fill=mixc((150, 176, 160), (70, 104, 92), dim))
    if dim > .5:
        d.rectangle([170, y0 + 3, 232, y1 - 3], fill=(40, 74, 62)); tiny(d, 174, y0 + 5, "NOT YET", (150, 176, 160), s=2)
    d.rectangle([x0 + 1, y0 + 1, 62, y1 - 1], fill=mixc(GOLD, (255, 236, 150), .5 + .5 * math.sin(T * 9)) if lit else (60, 100, 86)); d.line([63, y0, 63, y1], fill=CHALK)
    tiny(d, x0, y1 + 5, "0", CHALK); tiny(d, x1 - 26, y1 + 5, "3 HOURS", CHALK); tiny(d, 250, y0 - 9, "THE WHOLE BIG TASK", CHALK)
    walk = min(1, max(0, (t - .2) / max(.1, C.FIRST - line(8) - .5))); tx = lerp(324, 52, ease(walk))          # Tick paces it out, right to left
    actor(img, ticker(.02 if not lit else .1), "walk" if walk < 1 else "cheer", int(T * 6) % 2, tx, y0 - 1, s=2, flip=walk < 1)
    actor(img, dressed("hoodie", "happy" if lit else "worried"), "idle", br(T), 330, 210, s=2, flip=True)
    tag(d, 246, 126, "BIG TASK: 3 HOURS", "bad", after(T, C.BIGGER))
    if lit: d.line([52, y1 + 2, 52, 118], fill=CHALK); d.polygon([(49, y1 + 5), (52, y1 + 1), (55, y1 + 5)], fill=CHALK)
    tag(d, 88, 126, "FIRST 2 MINUTES", "done", after(T, C.FIRST))
    caption(d, "ONLY THE FIRST BIT", after(T, C.ONLY), y=184)


# ---------------- 8. not a run: just the shoes ----------------
def s_shoes(img, t, T):
    d = room(img, (238, 216, 172), (172, 122, 82), fy=176, window=(22, 30, 62, 56), sky=(255, 212, 150), sun=True, rays=True, T=T)
    on = T > C.SHOES; k = ease((T - C.JUST9 - .2) / max(.2, C.SHOES - C.JUST9 - .2))
    hopy = abs(math.sin(T * 7)) * 5 if on else 0
    put_prop(img, lambda p: bed(p, 34, 30), 68, 32, 30, 196, s=2, ay=30)
    d.ellipse([92, 194, 286, 212], fill=(196, 96, 84)); d.ellipse([100, 196, 278, 210], fill=(226, 130, 104)); d.ellipse([124, 199, 254, 207], outline=(250, 220, 170))
    put(img, dressed("running" if on else "socks", "happy" if on else "worried"), "cheer" if on else "idle", int(T * 4) % 2 if on else br(T), 150, 202 - hopy, s=3)
    if not on:                                                                                               # the shoes hop over by themselves
        sx = lerp(246, 152, k); sy = 202 - math.sin(k * math.pi) * 34 - (abs(math.sin(T * 6)) * 3 if k == 0 else 0)
        put_prop(img, lambda p: shoes(p, 16, 12), 32, 14, sx, sy, s=3)
    else:
        for i in range(4): sparkle(d, 124 + i * 18, 196 - (i % 2) * 8 - hopy, T + i, (255, 250, 200))
    used = max(0, T - C.JUST9) * 9
    put(img, ticker(used / 120), "cheer" if on else "idle", int(T * 4) % 2, 318, 204, s=2)
    readout(d, 318, 122, 120 - used, pop=after(T, C.JUST9))
    struck(d, 264, 44, "GO FOR A RUN", T, C.RUN9, C.JUST9)
    tag(d, 264, 64, "SHOES: ON", "done", after(T, C.SHOES))
    caption(d, "JUST THE SHOES", after(T, C.JUST9), y=8)


# ---------------- 9. not the report: open the document, type one sentence ----------------
SENTENCE = "HELLO, REPORT."


def s_doc(img, t, T):
    d = room(img, (204, 216, 230), (150, 110, 80), fy=178, T=T)
    d.rectangle([0, 172, W, H], fill=(166, 118, 80)); d.rectangle([0, 172, W, 175], fill=(196, 148, 104)); d.rectangle([0, 170, W, 171], fill=K)   # the desk top
    for k in range(4): d.rectangle([300 + k * 14, 26, 310 + k * 14, 60 - (k * 7) % 12], fill=[(200, 90, 80), (90, 150, 200), (230, 190, 90), (120, 180, 130)][k])   # a shelf of books
    R(d, 292, 60, 360, 63, (150, 104, 70))
    opened = T > C.OPEN
    sprite(img, lambda p, x, y: laptop(p, x, y, on=False), 52, 32, 192, 190, s=4)
    sx0, sy0, sx1, sy1 = 120, 94, 263, 165
    if opened:
        d.rectangle([sx0, sy0, sx1, sy1], fill=(250, 250, 252)); d.rectangle([sx0, sy0, sx1, sy0 + 9], fill=(90, 140, 220)); tiny(d, sx0 + 4, sy0 + 2, "REPORT.DOC", (255, 255, 255))
        n = max(0, min(len(SENTENCE), int((T - C.TYPE) * 9))); tx = sx0 + 10; ty = sy0 + 22
        w = tiny(d, tx, ty, SENTENCE[:n], (50, 50, 66), s=2)
        if int(T * 4) % 2 or n < len(SENTENCE): d.rectangle([tx + w + (3 if n else 0), ty - 1, tx + w + (4 if n else 1), ty + 10], fill=K)
        if 0 <= T - C.OPEN < .15: shade(img, (255, 255, 255), 90)
    else:
        d.rectangle([sx0, sy0, sx1, sy1], fill=(34, 34, 44)); d.line([sx0 + 14, sy1 - 10, sx0 + 50, sy0 + 12], fill=(60, 60, 78), width=3)
        for k in range(3): tiny(d, 200 + k * 12, 132 - k * 12 - int(T * 5) % 4, "Z", (110, 110, 150), s=1 + k)
    typing = C.TYPE < T < C.TYPE + len(SENTENCE) / 9
    put(img, dressed("hoodie", "happy" if opened else "worried"), "reach" if opened else "idle", int(T * 10) % 2 if typing else br(T), 334, 212, s=2, flip=True)
    put(img, ticker(max(0, T - C.JUST10) * 7 / 120), "cheer" if T > C.SENTENCE + .5 else "idle", int(T * 4) % 2, 62, 172, s=2)
    struck(d, 82, 30, "WRITE THE REPORT", T, C.REPORT10, C.JUST10)
    tag(d, 82, 50, "DOCUMENT: OPEN", "done", after(T, C.OPEN))
    tag(d, 82, 70, "ONE SENTENCE", "done", after(T, C.SENTENCE))


# ---------------- 10. not the kitchen: one dish ----------------
def s_dish(img, t, T):
    d = room(img, (196, 224, 220), (226, 222, 214), fy=176, tiles=True, T=T)
    washed = T > C.DISH; washing = C.WASH - .3 < T
    kx, ky = 196, 200; n = 9 if T < C.DISH - .5 else 8
    sprite(img, lambda p, x, y: kitchen_unit(p, x - 20, y, n, int(T * 10), water=washing and not washed, racked=1 if washed else 0), 170, 96, kx, ky, s=2)
    d = ImageDraw.Draw(img)
    put(img, dressed("hoodie", "happy" if washed else "neutral"), "cheer" if washed else "reach", int(T * 8) % 2 if washing else 0, 84, 204, s=2)
    if washing and not washed:
        bubbles(d, 168, 132, T)
        k = ease((T - C.DISH + .5) / .5)                                                                     # the plate: from the tower, through the tap, to the rack
        px = lerp(112, 240, k); py = 86 - math.sin(k * math.pi) * 26 + k * 46 if k > 0 else 0
        if k > 0: put_prop(img, lambda p: plate(p, 6, 13, clean=k > .5), 12, 14, px, py, s=2)
    if washed:
        for i in range(3): sparkle(d, 226 + i * 12, 118 - (i % 2) * 10, T + i)
    put(img, ticker(max(0, T - C.JUST11) * 8 / 120), "cheer" if washed else "idle", int(T * 4) % 2, 346, 206, s=2)
    struck(d, 290, 30, "CLEAN THE KITCHEN", T, C.KITCHEN, C.JUST11)
    tag(d, 290, 50, "ONE DISH: DONE", "done", after(T, C.DISH))
    tag(d, 96, 30, f"DISHES LEFT: {n}", "plain", after(T, line(11) + .3))


# ---------------- 11. why it works: the effort is all at the start ----------------
def effort(u): return 12 + 100 * math.exp(-((u - .16) / .085) ** 2)
def gx(u): return 58 + u * 290
def gy(u): return 168 - effort(u)


def s_graph(img, t, T):
    d = ImageDraw.Draw(img); d.rectangle([0, 0, W, H], fill=(246, 240, 222))
    for x in range(10, W, 12): d.line([x, 0, x, H], fill=(214, 226, 236))
    for y in range(0, H, 12): d.line([0, y, W, y], fill=(214, 226, 236))
    d.line([58, 34, 58, 168, 356, 168], fill=K, width=2); d.polygon([(54, 36), (58, 28), (62, 36)], fill=K); d.polygon([(354, 164), (362, 168), (354, 172)], fill=K)
    tiny(d, 8, 40, "EFFORT", K, s=2); tiny(d, 326, 178, "TIME", K, s=2)
    climb = C.STARTING + 1.0 - line(12)                                                                       # over the hump just after "starting"
    u = lerp(0, .32, ease(t / climb)) if t < climb else lerp(.32, .86, min(1, (t - climb) / max(.5, line(13) - line(12) - climb - .4)))
    for i in range(0, 291, 5):                                                                               # the road ahead, dotted
        if i / 290 > u: d.point((gx(i / 290), gy(i / 290)), fill=(170, 170, 180))
    pts = [(gx(i / 290), gy(i / 290)) for i in range(0, int(u * 290) + 1, 2)]
    for a, b in zip(pts, pts[1:]): d.line([a, b], fill=(226, 70, 70) if a[0] < gx(.31) else (60, 170, 80), width=3)
    d.rectangle([58, 170, 70, 174], fill=GOLD); d.rectangle([58, 170, 70, 174], outline=K)                     # the two minutes, on the time axis
    hard = u < .3
    put(img, dressed("hoodie", "worried" if hard else "happy"), "walk", int(T * (4 if hard else 8)) % 2, gx(u), gy(u) + 4)
    if hard and int(T * 5) % 2: d.point((gx(u) - 7, gy(u) - 22), fill=(90, 170, 240)); d.point((gx(u) - 9, gy(u) - 18), fill=(90, 170, 240))
    put(img, ticker(u / 2), "cheer", int(T * 4) % 2, 338, 156)
    tag(d, 92, 190, "TOO SMALL?", "plain", after(T, C.SMALL))
    caption(d, "THE HARD PART: STARTING", after(T, C.STARTING), y=6, col=(255, 110, 90))
    tag(d, 252, 126, "EASY FROM HERE", "done", after(T, C.EASY))


# ---------------- 12. a thing at rest, a thing in motion ----------------
def s_motion(img, t, T):
    go = max(0, T - C.MOTION); camx = 150 * go ** 1.4; rolling = go > 0
    backdrop(img, "day", camx, T); d = ImageDraw.Draw(img); ground(d, "day", camx)
    for k in range(6):                                                                                       # bushes and flowers going by
        bx = (k * 96 - camx) % 576 - 60; d.ellipse([bx, 168, bx + 26, 186], fill=(58, 130, 52)); d.ellipse([bx + 12, 164, bx + 36, 184], fill=(74, 150, 60))
        d.point((bx + 46, 190), fill=(255, 240, 120)); d.point((bx + 70, 200), fill=(255, 160, 190))
    bx = 214 + min(46, go * 40)
    sprite(img, lambda p, x, y: boulder(p, x, y, camx / 30, asleep=not rolling), 34, 36, bx, 184, s=3)
    d = ImageDraw.Draw(img)
    if not rolling:
        for k in range(3):
            ph = (T * .5 + k / 3) % 1; tiny(d, bx + 30 + ph * 16, 100 - ph * 30, "Z", (255, 255, 255), s=1 + k % 2)
        put(img, dressed("hoodie", "worried"), "reach", int(T * 6) % 2, 150 + int(math.sin(T * 12) * 1.5), 182, s=2)
        if int(T * 4) % 2: d.point((132, 138), fill=(90, 170, 240)); d.point((128, 144), fill=(90, 170, 240))
        tag(d, bx, 76, "AT REST: STUCK", "lock", after(T, C.REST))
    else:
        for k in range(5):                                                                                   # dust
            ph = (T * 3 + k / 5) % 1; d.ellipse([bx - 50 - ph * 40, 176 - ph * 14 - k % 2 * 4, bx - 44 - ph * 40 + 4 * ph, 180 - ph * 14 - k % 2 * 4], fill=(236, 226, 200))
        put(img, dressed("hoodie", "happy"), "run", int(T * 9) % 2, lerp(150, 110, min(1, go)), 182, s=2)
        tag(d, bx, 76, "IN MOTION", "done", after(T, C.MOTION))
        tag(d, 62, 40, f"SPEED: {int(go * 40)}", "plain", after(T, C.MOTION + .3))
        caption(d, "KEEPS MOVING", after(T, C.MOVING), y=190, col=(140, 230, 120))


# ---------------- 13. the street at dawn ----------------
def s_street(img, t, T):
    camx = t * 90
    backdrop(img, "dawn", camx * .4, T); d = ImageDraw.Draw(img)
    cols = [(206, 150, 150), (170, 150, 190), (220, 180, 150), (160, 170, 200), (210, 160, 130)]
    for k in range(7):
        hx = (k * 96 - camx * .5) % 672 - 96; h = 50 + (k * 17) % 24; c = cols[k % 5]
        d.rectangle([hx - 1, 162 - h - 1, hx + 71, 162], fill=K); d.rectangle([hx, 162 - h, hx + 70, 162], fill=c)
        d.polygon([(hx - 6, 162 - h), (hx + 35, 162 - h - 22), (hx + 76, 162 - h)], fill=K); d.polygon([(hx - 3, 162 - h - 1), (hx + 35, 162 - h - 19), (hx + 73, 162 - h - 1)], fill=dk(c, .62))
        d.rectangle([hx + 28, 140, hx + 42, 162], fill=dk(c, .5)); d.point((hx + 39, 152), fill=(255, 220, 120))
        for wx in (8, 50): d.rectangle([hx + wx, 162 - h + 10, hx + wx + 12, 162 - h + 22], fill=(255, 226, 140) if (k + wx) % 3 else (90, 96, 140)); d.rectangle([hx + wx, 162 - h + 10, hx + wx + 12, 162 - h + 22], outline=K)
    d.rectangle([0, 162, W, 174], fill=(196, 176, 180)); d.rectangle([0, 162, W, 163], fill=(226, 206, 206)); d.rectangle([0, 174, W, H], fill=(92, 84, 110)); d.rectangle([0, 174, W, 175], fill=K)
    for k in range(8): x = (k * 60 - camx) % 480 - 40; d.rectangle([x, 199, x + 26, 201], fill=(250, 236, 180))
    put(img, ticker(.3), "walk", int(T * 9) % 2, 92, 192 - abs(math.sin(T * 9)) * 6, s=2)                     # Tick keeps up
    put(img, dressed("running", "happy"), "run", int(T * 9) % 2, 168, 192, s=2)
    for k in range(3): ph = (T * 3 + k / 3) % 1; d.rectangle([150 - ph * 26, 190 - ph * 5, 152 - ph * 26, 191 - ph * 5], fill=(226, 216, 220))
    for k in range(4):                                                                                       # lamp posts, in front
        x = (k * 170 - camx * 1.3) % 680 - 60; d.rectangle([x - 1, 96, x + 3, 212], fill=K); d.rectangle([x, 97, x + 2, 212], fill=(70, 70, 96)); d.rectangle([x - 6, 90, x + 8, 97], fill=K); d.rectangle([x - 5, 91, x + 7, 96], fill=(255, 236, 160))
    tag(d, 168, 124, "SHOES: ON", "done", after(T, C.SHOES14))
    tag(d, 326, 44, f"{t * .12:.1f} KM", "plain", after(T, line(14) + .5))
    caption(d, "ALREADY OUTSIDE", after(T, C.STREET), y=8)


# ---------------- 14. small starts adding up: a page fills while a sink empties ----------------
def panel_doc(t, T):
    p = Image.new("RGBA", (188, H), (0, 0, 0, 255)); d = ImageDraw.Draw(p); d.rectangle([0, 0, 188, H], fill=(204, 216, 230)); d.rectangle([0, 176, 188, H], fill=(166, 118, 80)); d.rectangle([0, 174, 188, 175], fill=K)
    d.rectangle([13, 41, 175, 163], fill=K); d.rectangle([15, 43, 173, 161], fill=(60, 60, 72)); d.rectangle([20, 48, 168, 156], fill=(250, 250, 252)); d.rectangle([20, 48, 168, 57], fill=(90, 140, 220))
    tiny(d, 24, 50, "REPORT.DOC", (255, 255, 255)); d.rectangle([4, 164, 184, 172], fill=K); d.rectangle([5, 165, 183, 171], fill=(150, 150, 164))
    words = int(3 + t * 11); x, y, n = 26, 64, 0
    while n < words and y < 150:                                                                             # words, as grey bars, wrapping
        w = 6 + (n * 7) % 13
        if x + w > 162: x = 26; y += 8; continue
        d.rectangle([x, y, x + w, y + 3], fill=(96, 100, 124)); x += w + 4; n += 1
    if int(T * 4) % 2 and y < 150: d.rectangle([x, y - 1, x + 1, y + 4], fill=K)
    put(p, ticker(.4), "cheer" if T > C.PARAGRAPH else "idle", int(T * 4) % 2, 158, 43)
    tag(d, 94, 22, "A PARAGRAPH", "done", after(T, C.PARAGRAPH))
    tag(d, 94, 194, f"WORDS: {n}", "plain", after(T, line(15) + .3))
    return p


def panel_sink(t, T):
    p = Image.new("RGBA", (188, H), (0, 0, 0, 255)); room(p, (196, 224, 220), (226, 222, 214), fy=176, tiles=True, T=T); d = ImageDraw.Draw(p)
    live = T > line(16) - .1; span = max(1.0, C.EMPTY - line(16)); done = min(6.0, max(0.0, (T - line(16)) / span * 6)); left = 6 - int(done)
    R(d, 104, 92, 176, 95, (150, 104, 70)); sprite(p, lambda q, x, y: rack(q, x, y, int(done)), 40, 20, 140, 92, s=2)             # a shelf and the rack
    sprite(p, lambda q, x, y: kitchen_unit(q, x, y, left, int(T * 10), water=live and left > 0, city=not live, ext=False), 80, 96, 110, 190, s=2)
    actor(p, dressed("hoodie", "happy" if left == 0 else "neutral"), "cheer" if left == 0 else ("reach" if live else "idle"), int(T * 8) % 2 if live else br(T), 30, 194, s=2)
    d = ImageDraw.Draw(p)
    if not live: drop = (T * 1.2) % 1; d.rectangle([126, 110 + drop * 22, 127, 112 + drop * 22], fill=(150, 210, 255))          # the tap drips while it waits
    if live and left > 0:
        bubbles(d, 124, 124, T, 5); k = done % 1                                                             # one plate after another, up to the rack
        put_prop(p, lambda q: plate(q, 6, 13, clean=k > .4), 12, 14, lerp(66, 118 + int(done) * 10, k), lerp(128 - left * 6, 90, k) - math.sin(k * math.pi) * 30, s=2)
    if left == 0:
        for i in range(4): sparkle(d, 74 + i * 26, 120 - (i % 2) * 14, T + i)
    tag(d, 94, 22, "AN EMPTY SINK", "done", after(T, C.EMPTY))
    tag(d, 94, 202, f"DISHES LEFT: {left}", "plain" if left else "done", after(T, line(16) + .2))
    if not live: shade(p, (20, 20, 40), 150)
    return p


def s_montage(img, t, T):
    img.paste(panel_doc(t, T), (0, 0)); img.paste(panel_sink(t, T), (196, 0)); d = ImageDraw.Draw(img)
    d.rectangle([188, 0, 195, H], fill=K); d.line([191, 0, 191, H], fill=GOLD_D)
    for y in range(int(T * 30) % 12 - 12, H, 12): d.rectangle([191, y, 192, y + 5], fill=GOLD)


# ---------------- 15. every start takes a bite out of the monster ----------------
SIZES = [(2.6, "monster", 100), (2.0, "worried", 60), (1.5, "worried", 35), (1.0, "cute", 12), (0, "pebble", 2)]


def s_shrink(img, t, T):
    step = sum(T >= x for x in C.SHRINK); since = T - C.SHRINK[step - 1] if step else 9; k = ease(since / .3)
    s0 = SIZES[max(0, step - 1)][0] if step else SIZES[0][0]; s1, face, pct = SIZES[step]; s = lerp(s0, s1, k) if step else s1
    backdrop(img, "day", t * 3, T); d = ImageDraw.Draw(img); ground(d, "day", t * 3)
    for k2 in range(9): fx = (k2 * 47 + 12) % W; d.point((fx, 192 + (k2 * 5) % 16), fill=[(255, 240, 120), (255, 160, 190), (255, 255, 255)][k2 % 3])
    shade(img, (44, 14, 60), max(0, 110 - step * 40 - (40 * k if step else 0)))
    mx = 256
    if face != "pebble" or k < 1:
        ss = max(.35, s if face != "pebble" else lerp(s0, .35, k)); f = face if face != "pebble" else "cute"
        sprite(img, lambda p, x, y: mountain(p, x, y, int(T * 4), f), 100, 80, mx + (int(math.sin(T * 40) * 2) if since < .3 else 0), 183, s=ss)
    bloom = ease((T - C.SHRINK[3] - .4) / 2.5)                                                               # where it stood, flowers; and the sun comes out
    if bloom > 0:
        d = ImageDraw.Draw(img); sx, sy, r = 318, 56, 15 * ease(bloom * 2)
        for i in range(8):
            a = T * .6 + i * math.pi / 4; d.line([sx + math.cos(a) * (r + 4), sy + math.sin(a) * (r + 4), sx + math.cos(a) * (r + 11), sy + math.sin(a) * (r + 11)], fill=(255, 226, 110), width=2)
        d.ellipse([sx - r, sy - r, sx + r, sy + r], fill=(255, 226, 110))
        if r > 4: d.ellipse([sx - r + 3, sy - r + 3, sx + r - 3, sy + r - 3], fill=(255, 244, 170))
        for i in range(9):
            fx = 212 + i * 16 + (i * 7) % 5; h = (8 + (i * 5) % 9) * ease(bloom * 1.6 - i * .05); sway = math.sin(T * 2.5 + i) * 1.5
            if h > 1:
                d.line([fx, 182, fx + sway, 182 - h], fill=(40, 120, 50), width=2); c = [(255, 160, 190), (255, 240, 120), (255, 255, 255), (170, 200, 255)][i % 4]
                d.rectangle([fx + sway - 2, 180 - h - 2, fx + sway + 2, 180 - h + 2], fill=c); d.point((fx + sway, 180 - h), fill=(240, 150, 40))
    you_x = lerp(66, 140, min(1, (step - 1 + k) / 3)) if 0 < step < 4 else (66 if not step else 140)
    friends = T > line(18) - .2
    px = mx
    if face == "pebble" and k >= 1:                                                                          # what is left hops over to say hello
        px = lerp(mx, 186, ease((T - C.SHRINK[3] - .5) / 1.2))
        put(img, pebble, "walk", int(T * 6) % 2, px, 182 - abs(math.sin(T * 6)) * 4, s=2)
    d = ImageDraw.Draw(img)
    put(img, ticker(.5), "walk" if since < .3 else ("cheer" if step >= 4 else "idle"), int(T * 6) % 2, you_x - 34, 184, s=2)
    put(img, dressed("hoodie", "happy" if step >= 2 else "neutral"), "walk" if since < .3 else ("cheer" if friends and T > C.FINISH else "idle"), int(T * 6) % 2 if since < .3 or T > C.FINISH else br(T), you_x, 182, s=2)
    top = 183 - max(s, .5) * 74 if face != "pebble" else 140
    tag(d, mx if face != "pebble" or k < 1 else px + 18, max(16, top - 12) if face != "pebble" or k < 1 else 134, f"MONSTER: {pct}%", "bad" if step < 3 else "done", 1 if step else after(T, line(17)))
    if 0 < since < .25 and step: d.text((you_x + 14, 120 - since * 60), "START!", font=F8, fill=(255, 255, 255))
    caption(d, "NO NEED TO FINISH", after(T, C.FINISH), y=190, col=(140, 230, 120))


# ---------------- 16. your turn: one thing, two minutes, begin ----------------
def s_begin(img, t, T):
    d = room(img, (238, 216, 172), (172, 122, 82), fy=176, window=(24, 22, 66, 50), sky=(170, 214, 246), sun=True, rays=True, T=T)
    picked = T > C.PICK; begun = T > C.BEGIN; k = ease((T - C.PICK) / .7)
    pile(img, 66, 200, T, hoppers=2, gone=3 if picked else 0)
    hop = abs(math.sin((T - C.BEGIN) * 6)) * 6 * max(0, 1 - (T - C.BEGIN) / 1.5) if begun else 0
    put(img, dressed("hoodie", "happy"), "cheer" if picked else "idle", int(T * 4) % 2 if picked else br(T), 196, 204 - hop, s=3)
    if picked:                                                                                               # one task, out of the pile and into your hands
        nx = lerp(66, 196, k); ny = lerp(150, 112, k) - math.sin(k * math.pi) * 30 - (hop if k >= 1 else 0)
        put(img, lambda dd, x, y, p, f: note(dd, x, y, p, f, col=2), "idle", int(T * 4) % 2, nx, ny, s=2)
    left = 120 - max(0, T - C.BEGIN) * 4
    put(img, ticker((120 - left) / 120 if begun else 0), "cheer" if begun else "idle", int(T * 4) % 2, 318, 206 - (abs(math.sin(T * 8)) * 5 if begun else 0), s=3)
    d = ImageDraw.Draw(img)
    readout(d, 318, 96, left, (120, 240, 140) if begun else (255, 214, 70), after(T, C.TIMER))
    tag(d, 66, 118, "PICK ONE", "plain", after(T, C.PICK))
    tag(d, 318, 84, "2 MINUTES", "lock", after(T, C.TIMER))
    if begun:
        for i in range(10):
            ph = (T * .6 + i / 10) % 1; sparkle(d, 20 + (i * 97) % 350, 30 + ph * 130, T + i, [(255, 240, 150), (255, 255, 255), (170, 240, 160)][i % 3], r=2)
    caption(d, "BEGIN.", after(T, C.BEGIN), y=6, col=(140, 230, 120), font=F20)


SCENES = [(0.0, s_hook), (line(1), s_pile), (line(2), s_later), (line(3), s_head), (line(4), s_mountain), (line(6), s_rule), (line(8), s_first),
          (line(9), s_shoes), (line(10), s_doc), (line(11), s_dish), (line(12), s_graph), (line(13), s_motion), (line(14), s_street),
          (line(15), s_montage), (line(17), s_shrink), (line(19), s_begin)]

if __name__ == "__main__":
    run_video(SCENES, cast=sheet)
