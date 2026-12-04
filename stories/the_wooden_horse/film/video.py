"""The Wooden Horse: sixteen scenes, one per one or two lines of narration.

Each scene is fn(img, t, T): t is seconds into the scene, T seconds into the film. Every time comes from cues.py, which reads
the narration, so the pictures follow the words when the script changes. A scene is drawn back to front: sky, set, props,
characters, then labels and captions last so nothing covers them. Nothing is remembered between frames."""
import math, random
import numpy as np
from PIL import Image, ImageDraw
from engine import *                       # W, H, F8, F16, put, put_prop, tag, caption, bubble, backdrop, ground, SKIES, STARS, sky_grad, ease, lerp, mixc, run_video
from sfkit import after
from cast import *
import cues as C

YELLOW, RED_C, GREEN_C, PALE = (255, 214, 70), (255, 90, 80), (140, 230, 120), (215, 220, 240)
NIGHT = (.55, (26, 28, 70))                # a tint: keep 55% of the colour, the rest is night blue
DUSK = sky_grad((46, 40, 100), (226, 124, 96))
SEA_DAY, SEA_NIGHT = ((50, 120, 200), (90, 160, 230)), ((16, 24, 60), (50, 60, 110))


# ---------- helpers this story adds to the engine's ----------
def clamp(x): return max(0.0, min(1.0, x))


def steps(T, fps=10):
    """Time in steps: small things (smoke, sparks, flames, confetti) move ten times a second, not thirty. It looks more like
    the old games, and frames where nothing changed cost almost nothing, which keeps the video small."""
    return int(T * fps) / fps


def _tinted(c, tint):
    a = np.asarray(c).astype(float); a[..., :3] = a[..., :3] * tint[0] + np.array(tint[1]) * (1 - tint[0]); return Image.fromarray(a.astype(np.uint8))


def spr(img, fn, w, h, x, y, s=1, ax=None, ay=None, tint=None, flip=False, ghost=None, right=None):
    """put_prop with three more things: flip (face left), ghost (rows above this screen y are drawn faint: not built yet)
    and right (nothing is drawn past this screen x: not sketched yet)."""
    c = Image.new("RGBA", (w, h), (0, 0, 0, 0)); fn(ImageDraw.Draw(c))
    ax = w / 2 if ax is None else ax; ay = h if ay is None else ay
    if flip: c = c.transpose(Image.FLIP_LEFT_RIGHT); ax = w - ax
    if tint is not None: c = _tinted(c, tint)
    if s != 1: c = c.resize((w * s, h * s), Image.NEAREST)
    ox, oy = int(x - ax * s), int(y - ay * s)
    if ghost is not None or right is not None:
        a = np.asarray(c).copy()
        if ghost is not None and ghost > oy: k = min(a.shape[0], int(ghost) - oy); a[:k, :, 3] = a[:k, :, 3] // 7
        if right is not None: a[:, max(0, int(right) - ox):, 3] = 0
        c = Image.fromarray(a)
    img.alpha_composite(c, (ox, oy))


def putc(img, fn, pose, fr, x, y, s=1, flip=False, tint=None, top=None, bottom=None):
    """put, but nothing is drawn above the screen line `top` or below `bottom`: someone going up into a hatch or down through one."""
    c = Image.new("RGBA", (40, 56), (0, 0, 0, 0)); fn(ImageDraw.Draw(c), 20, 52, pose, fr)
    if flip: c = c.transpose(Image.FLIP_LEFT_RIGHT)
    if tint is not None: c = _tinted(c, tint)
    if s != 1: c = c.resize((40 * s, 56 * s), Image.NEAREST)
    ox, oy = int(x - 20 * s), int(y - 52 * s); a = np.asarray(c).copy()
    if top is not None: a[:max(0, min(a.shape[0], int(top) - oy)), :, 3] = 0
    if bottom is not None: a[max(0, int(bottom) - oy):, :, 3] = 0
    img.alpha_composite(Image.fromarray(a), (ox, oy))


def HORSE(img, x, y, s=1, flip=False, tint=None, ghost=None, **kw):
    spr(img, lambda p: horse(p, 50, 96, **kw), 100, 100, x, y, s, 50, 96, tint, flip, ghost)


def WALL(img, x, y, w=560, tint=None, right=None, **kw):
    spr(img, lambda p: troy_wall(p, w // 2 + 2, 160, w=w, **kw), w + 4, 162, x, y, 1, w // 2 + 2, 160, tint, right=right)


def SHIP(img, x, y, T, flip=False, tint=None, lamp=False):
    spr(img, lambda p: ship(p, 55, 54, int(T * 10), lamp), 110, 62, x, y, 1, 55, 54, tint, flip)


def flag(d, x, y, col, T, up=1.0):
    """A flag on a pole standing at (x, y); up 0..1 is how far it has been run up."""
    d.line([x, y, x, y - 17], fill=(100, 70, 44)); fy = y - 17 + (1 - up) * 11; wv = math.sin(T * 7 + x) * 1.6
    d.polygon([(x + 1, fy), (x + 11, fy + 2 + wv), (x + 1, fy + 6)], fill=col, outline=K)


def flame(d, x, y, T, h=10, w=4):
    f = math.sin(steps(T) * 18 + x) * .25
    d.polygon([(x - w, y), (x + w * f * 2, y - h * (1 + f)), (x + w, y)], fill=(255, 140, 40))
    d.polygon([(x - w / 2, y), (x + w * f, y - h * .55 * (1 + f)), (x + w / 2, y)], fill=(255, 236, 120))


def smoke(d, x, y, T, n=6, rise=70, drift=18, col=90, size=1.0):
    T = steps(T, 8)
    for k in range(n):
        u = (T * .22 + k / n + x * .013) % 1
        sx = x + drift * u + 4 * math.sin(T * 1.3 + k); sy = y - rise * u; r = (3 + 8 * u) * size; g = int(col + 80 * u)
        d.ellipse([sx - r, sy - r, sx + r, sy + r], fill=(g, g - 4, g + 6))


def glow(img, x, y, r, col, a):
    if a <= 1: return
    g = Image.new("RGBA", (W, H), (0, 0, 0, 0)); gd = ImageDraw.Draw(g)
    gd.ellipse([x - r, y - r, x + r, y + r], fill=col + (int(a * .5),)); gd.ellipse([x - r * .6, y - r * .6, x + r * .6, y + r * .6], fill=col + (int(a),))
    img.alpha_composite(g)


def shade(img, col, a):
    if a > 1: img.alpha_composite(Image.new("RGBA", (W, H), col + (int(a),)))


def birds(d, T, y0=34, col=(40, 40, 60)):
    T = steps(T, 15)
    for k in range(3):
        bx = (T * 16 + k * 70) % (W + 40) - 20; by = y0 + k * 9 + 3 * math.sin(T * 2 + k); f = 2 if int(T * 5 + k) % 2 else -1
        d.line([bx - 4, by - f, bx, by, bx + 4, by - f], fill=col)


def zzz(d, x, y, T, k=0):
    T = steps(T, 8)
    for j in range(2):
        u = (T * .6 + j * .5 + k * .3) % 1; d.text((x + u * 8, y - u * 18), "z", font=F8, fill=(200, 200, 255))


def sea(d, y0, T, cols, y1=H):
    """Water from y0 down. Only every third row of ripples moves, and slowly: a sea that shimmers everywhere doubles the size of the video."""
    d.rectangle([0, y0, W, y1], fill=cols[0])
    for r, yy in enumerate(range(y0 + 3, y1, 6)):
        o = (yy * 5 + (int(T * 2 + r) if r % 3 == 0 else 0)) % 16
        for xx in range(-16, W, 16): d.line([xx + o, yy, xx + o + 4, yy], fill=cols[1])


def houses(d, T, night=False, lit=1.0, base=180):
    """The street inside Troy: a row of flat-roofed houses."""
    for i, hx in enumerate(range(-20, 420, 62)):
        hh = 46 + (i * 17) % 24; c = (214, 190, 146) if i % 2 else (230, 208, 164); roof = (190, 90, 60); win = (70, 50, 56)
        if night: c = mixc(c, (40, 40, 80), .6); roof = mixc(roof, (40, 40, 80), .55)
        d.rectangle([hx, base - hh, hx + 50, base], fill=K); d.rectangle([hx + 1, base + 1 - hh, hx + 49, base], fill=c)
        d.rectangle([hx - 3, base - 2 - hh, hx + 53, base + 2 - hh], fill=roof)
        d.rectangle([hx + 20, base - 16, hx + 29, base], fill=mixc(c, (30, 20, 30), .6))
        for wx in (hx + 9, hx + 34):
            if night: win = (255, 200, 110) if (i + wx) % 3 < 3 * lit else (50, 46, 70)
            d.rectangle([wx, base + 10 - hh, wx + 7, base + 19 - hh], fill=win)


def confetti(d, T, n=26, cols=((255, 120, 150), (255, 220, 100), (140, 220, 255), (255, 255, 255))):
    T = steps(T)
    for k in range(n):
        r = random.Random(k); x = r.uniform(0, W) + 6 * math.sin(T * 2 + k); y = (r.uniform(0, 170) + T * r.uniform(24, 44)) % 172
        d.rectangle([x, y, x + 1, y + 1], fill=cols[k % len(cols)])


# ---------- 1. the hook: the strongest city, beaten by a gift ----------
def s_hook(img, t, T):
    camx = t * 5
    backdrop(img, "day", camx, T); d = ImageDraw.Draw(img); ground(d, "day", camx, gy=186); birds(d, T)
    cx = 262 - camx * .6
    spr(img, lambda p: far_city(p, 62, 74), 124, 76, cx, 189, s=2, ax=62, ay=74)
    d = ImageDraw.Draw(img); flag(d, cx - 92, 189 - 76, PURP, T + 1); flag(d, cx + 92, 189 - 76, PURP, T + 2)
    g = after(T, C.gift0, 4)
    if g > 0:                                                       # the present drops in, bounces, and something looks out of it
        hop = abs(math.sin(g * 3.2)) * 9 * max(0, 1 - g / 2.5)
        spr(img, lambda p: gift(p, 20, 40, ease((T - C.gift0 - .3) / .35)), 40, 42, 72, 196 - hop - (1 - ease(g)) * 60, s=2, ax=20, ay=40)
        d = ImageDraw.Draw(img)
    tag(d, 66, 78, "TROY", "plain", after(T, C.city), font=F16)
    tag(d, 66, 108, "THE STRONGEST CITY", "lock", after(T, C.world))
    caption(d, "BEATEN BY A GIFT" if T >= C.gift0 else "BEATEN...", 1 if T >= C.gift0 else after(T, C.beaten), y=10)


# ---------- 2. ten years of siege: the camp, then the wall ----------
WX = 150                                                            # where the gate stands in this scene's world
def s_siege(img, t, T):
    k = ease((T - (C.L[2] - .6)) / 1.0)
    camx = lerp(346 + t * 4, 4, k)                                  # drift over the camp, then swing to the wall
    backdrop(img, "day", camx, T); d = ImageDraw.Draw(img); ground(d, "day", camx, beach_from=430, sea_from=690, gy=176)
    for i, gx in enumerate((-122, -96, 94, 120, 146)):              # guards up on the wall
        put(img, trojan_guard, "walk" if i % 2 else "idle", int(T * 3 + i) % 2, WX + gx + 4 * math.sin(T * .8 + i) - camx, 59, flip=gx < 0)
    WALL(img, WX - camx, 177, w=330)
    for i in (0, 1): SHIP(img, 722 + i * 70 - camx, 178 + i * 9, T + i)
    d = ImageDraw.Draw(img)
    for tx in (-52, 52): flag(d, WX + tx - camx, 20, PURP, T)
    for i, tx in enumerate((402, 470, 524, 580, 632)): tent(d, tx - camx, 178 + (i % 2) * 5, int(2 * math.sin(T * 5 + i)))
    for fx in (497, 606): campfire(d, fx - camx, 186, int(T * 9))
    for i in range(4):                                              # the camp: men pacing between the tents
        px = 420 + i * 58 + 22 * math.sin(T * .7 + i * 2)
        put(img, greek_soldier, "walk", int(T * 5 + i) % 2, px - camx, 192 + i * 3, flip=math.cos(T * .7 + i * 2) < 0)
    put(img, greek_soldier, "sit", int(T * 1.3) % 2, 478 - camx, 192)
    hit = 0
    for i in range(8):                                              # the charge: up to the wall and thrown back, again and again
        cyc = ((T - C.L[2]) * .5 + i * .085) % 1; hit = max(hit, 1 - abs(cyc - .5) * 14 if i == 0 else 0)
        x = WX + 50 + 130 * (1 - math.sin(cyc * math.pi)) + (i % 3) * 12; y = 181 + (i % 3) * 4
        put(img, odysseus if i == 3 else greek_soldier, "walk", int(T * 7 + i) % 2, x - camx, y, flip=cyc < .5)
    d = ImageDraw.Draw(img)
    for a in range(5):                                              # arrows from the wall
        u = (steps(T, 15) * .8 + a * .2) % 1; ax = WX + 60 + u * 190 - camx; ay = 62 + 112 * u * u
        d.line([ax, ay, ax + 5, ay + 3], fill=(60, 40, 30))
    if hit > 0:
        for a in range(8): d.line([WX + 44 - camx, 160, WX + 44 - camx + 12 * hit * math.cos(a * .8), 160 + 12 * hit * math.sin(a * .8)], fill=(255, 250, 200))
    year = 1 + int(9 * clamp((T - C.ten1) / (C.cracked - .4 - C.ten1)))
    tag(d, 344, 14, f"YEAR {year}", "bad", after(T, C.ten1))
    tag(d, 548 - camx, 132, "THE GREEK CAMP", "plain", after(T, C.camped))
    tag(d, WX + 130 - camx, 96, "THE WALLS OF TROY", "lock", after(T, C.walls2))
    caption(d, "NEVER CRACKED", after(T, C.cracked), y=194)


# ---------- 3. tired, homesick, out of ideas: a close-up by the fire ----------
def s_tired(img, t, T):
    img.alpha_composite(DUSK); d = ImageDraw.Draw(img)
    for x, y, b in STARS[:40]:
        if y < 80 and (math.sin(T * 3 + x) + 1) / 2 > .3 * b: d.point((x, y), fill=(255, 240, 220))
    d.polygon([(0, H)] + [(x, 150 - 16 * abs(math.sin(x * .011 + 1)) - 5 * math.sin(x * .05)) for x in range(0, W + 6, 6)] + [(W, H)], fill=(84, 60, 104))
    spr(img, lambda p: far_city(p, 62, 74), 124, 76, 326, 134, ax=62, ay=74, tint=(.25, (64, 46, 90)))      # Troy, still standing, far off
    d = ImageDraw.Draw(img); d.rectangle([0, 186, W, H], fill=(60, 50, 72)); d.rectangle([0, 186, W, 188], fill=(92, 74, 96))
    spr(img, lambda p: tent(p, 20, 30, int(2 * math.sin(T * 4))), 40, 32, 346, 190, s=2, ax=20, ay=30, tint=(.7, (60, 50, 90)))
    for sx in (30, 228): d = ImageDraw.Draw(img); d.line([sx, 196, sx + 3, 120], fill=(110, 76, 46), width=2); d.polygon([(sx + 2, 120), (sx + 6, 120), (sx + 4, 110)], fill=(210, 210, 220))
    glow(img, 204, 176, 70, (255, 150, 60), 60 + 14 * math.sin(steps(T, 6) * 9))
    spr(img, lambda p: campfire(p, 12, 16, int(T * 9)), 24, 18, 204, 196, s=2, ax=12, ay=16)
    warm = (.86, (255, 150, 80))
    for i, (x, fl) in enumerate(((72, False), (140, False), (278, True))):
        put(img, greek_soldier, "sit", int(T * 1.1 + i * .4) % 2, x, 200, s=2, flip=fl, tint=warm)
    d = ImageDraw.Draw(img)
    for k in range(7):                                              # sparks
        u = (steps(T) * .5 + k / 7) % 1; d.point((204 + 14 * math.sin(steps(T) * 2 + k * 2) * u, 172 - u * 60), fill=(255, 220 - int(120 * u), 90))
    zzz(d, 84, 146, T)
    p = ease(after(T, C.homesick + .15))                            # a thought of home
    if p > .1:
        d.ellipse([146, 132, 150, 136], fill=(255, 255, 255)); d.ellipse([152, 122, 158, 128], fill=(255, 255, 255))
        d.ellipse([160 - 20 * p, 104 - 14 * p, 160 + 20 * p, 104 + 14 * p], fill=K); d.ellipse([161 - 20 * p, 105 - 14 * p, 159 + 20 * p, 103 + 14 * p], fill=(255, 255, 255))
        if p > .8: R(d, 154, 102, 166, 110, (226, 204, 160)); d.polygon([(151, 102), (160, 94), (169, 102)], fill=(190, 90, 60)); d.rectangle([159, 105, 161, 110], fill=(90, 60, 40))
    tag(d, 344, 14, "YEAR 10", "bad", 1)
    tag(d, 66, 78, "TIRED", "plain", after(T, C.tired))
    tag(d, 160, 78, "HOMESICK", "plain", after(T, C.homesick))
    tag(d, 284, 142, "OUT OF IDEAS", "bad", after(T, C.out))


# ---------- 4. Odysseus has a strange idea: inside his tent ----------
def s_idea(img, t, T):
    d = ImageDraw.Draw(img); d.rectangle([0, 0, W, H], fill=(196, 166, 116))
    for x in range(-10, W, 48): d.rectangle([x, 0, x + 20, H], fill=(206, 178, 128)); d.line([x, 0, x, H], fill=(160, 130, 88))
    d.polygon([(318, 30), (W, 14), (W, 188), (336, 188)], fill=(24, 26, 60))                   # the tent's open flap: night outside
    for x, y, b in STARS[:30]:
        sx, sy = 322 + x % 60, 30 + y
        if sx > 340 and sy < 150: d.point((sx, sy), fill=(255, 250, 220))
    spr(img, lambda p: far_city(p, 62, 74), 124, 76, 400, 188, ax=62, ay=74, tint=(.3, (30, 30, 70)))
    d = ImageDraw.Draw(img); d.polygon([(318, 30), (336, 188), (324, 188), (306, 40)], fill=(150, 120, 80)); d.line([318, 30, 336, 188], fill=K)
    for x in range(0, W, 24): d.polygon([(x, 0), (x + 24, 0), (x + 12, 13)], fill=(150, 50, 44), outline=K)
    d.rectangle([0, 188, W, H], fill=(124, 50, 52)); d.rectangle([0, 188, W, 190], fill=(170, 80, 70))
    for x in range(8, W, 28): d.polygon([(x, 202), (x + 7, 196), (x + 14, 202), (x + 7, 208)], fill=GOLD)
    R(d, 22, 14, 26, 188, (110, 76, 46))                                                       # the tent pole
    sw = 5 * math.sin(T * 1.6); lx, ly = 96 + sw, 44                                           # a swinging lamp
    d.line([96, 0, lx, ly], fill=K); R(d, lx - 4, ly, lx + 4, ly + 6, BRONZE); flame(d, lx, ly, T, 7, 3)
    glow(img, lx, ly + 4, 46, (255, 200, 110), 46 + 8 * math.sin(steps(T, 6) * 8)); d = ImageDraw.Draw(img)
    R(d, 236, 160, 300, 164, WOOD); R(d, 242, 165, 245, 187, WOOD_D); R(d, 291, 165, 294, 187, WOOD_D)       # a table, a scroll, a cup
    R(d, 248, 155, 272, 159, (236, 226, 196)); R(d, 282, 152, 287, 159, BRONZE)
    walk = clamp(t / 2.0); x = lerp(46, 150, ease(walk)); got = T >= C.strange
    pose = "walk" if walk < 1 else "idea" if got else "think"
    put(img, odysseus, pose, int(T * 5) % 2, x, 202 - (abs(math.sin((T - C.strange) * 9)) * 5 * max(0, 1 - (T - C.strange) * 1.5) if got else 0), s=3)
    d = ImageDraw.Draw(img); p = ease(after(T, C.strange, 3.5))
    if p > .05:                                                                                 # the idea, in a thought bubble
        d.ellipse([196, 118, 204, 126], fill=(255, 255, 255), outline=K); d.ellipse([208, 104, 220, 116], fill=(255, 255, 255), outline=K)
        d.ellipse([262 - 44 * p, 76 - 30 * p, 262 + 44 * p, 76 + 30 * p], fill=(255, 255, 255), outline=K)
        if p > .85:
            spr(img, lambda q: mini_horse(q, 16, 30), 34, 32, 260, 100, s=2, ax=16, ay=30); d = ImageDraw.Draw(img)
            for a in range(6):
                if int(T * 8 + a) % 3: d.line([262 + 52 * math.cos(a * 1.05 + .3), 76 + 38 * math.sin(a * 1.05 + .3), 262 + 60 * math.cos(a * 1.05 + .3), 76 + 44 * math.sin(a * 1.05 + .3)], fill=YELLOW)
    tag(d, x, 100, "ODYSSEUS", "plain", after(T, C.odysseus_))
    caption(d, "A STRANGE IDEA", after(T, C.strange), y=18)


# ---------- 5. the plan, sketched on parchment ----------
INK = (.3, (128, 92, 58))                                           # a tint that turns a sprite into a brown ink sketch
def s_plan(img, t, T):
    d = ImageDraw.Draw(img); d.rectangle([0, 0, W, H], fill=(86, 60, 42))
    for y in range(0, H, 18): d.line([0, y, W, y], fill=(70, 48, 34))
    d.rectangle([9, 5, 375, 211], fill=K); d.rectangle([10, 6, 374, 210], fill=(230, 208, 162)); d.rectangle([10, 200, 374, 210], fill=(214, 190, 144))
    for k in range(40): r = random.Random(k); d.point((r.uniform(14, 370), r.uniform(10, 206)), fill=(204, 178, 132))
    d.line([192, 40, 192, 196], fill=(190, 160, 116))
    # plan A, on the left: break the gate
    a_in = 20 + 190 * ease(t / .7)
    WALL(img, 100, 198, w=150, tint=INK, right=a_in)
    bump = abs(math.sin((T - C.S_PLAN) * 5)); bx = 132 + 26 * bump
    if T < C.gate5 + .6:
        for i in (0, 1): put(img, greek_soldier, "walk", int(T * 8 + i) % 2, bx + 8 + i * 22, 200, flip=True, tint=INK)
        d = ImageDraw.Draw(img); d.line([bx - 12, 186, bx + 34, 186], fill=K, width=5); d.line([bx - 11, 186, bx + 33, 186], fill=(150, 112, 70), width=3)
        if bump < .25:
            for a in range(7): d.line([118, 186, 118 + 9 * math.cos(a * .9 + 1.6), 186 + 9 * math.sin(a * .9 + 1.6)], fill=(120, 80, 50))
    d = ImageDraw.Draw(img)
    x1, x2 = clamp((T - C.gate5) / .22), clamp((T - C.gate5 - .2) / .22)                        # crossed out
    if x1 > 0: d.line([36, 52, 36 + 128 * x1, 52 + 140 * x1], fill=(196, 36, 40), width=6)
    if x2 > 0: d.line([164, 52, 164 - 128 * x2, 52 + 140 * x2], fill=(196, 36, 40), width=6)
    # plan B, on the right: let them open it
    b0 = C.gate5 + .5; b_in = 200 + 180 * ease((T - b0) / .8)
    if T > b0:
        op = ease((T - C.open5) / .8); hx = lerp(352, 300, ease((T - C.let) / 1.6))
        WALL(img, 284, 198, w=150, tint=INK, right=b_in, open_=op, inside=(250, 236, 200))
        if T > C.let - .1:
            HORSE(img, hx, 200, flip=True, tint=(.45, (128, 92, 58)), roll=T * 3)
            for i in (0, 1): put(img, citizen, "walk", int(T * 6 + i) % 2, hx - 50 - i * 14, 200, flip=True, tint=INK)
            d = ImageDraw.Draw(img); d.line([hx - 30, 168, hx - 46, 186], fill=(120, 84, 50))
        d = ImageDraw.Draw(img)
        if T < b0 + .9: d.polygon([(b_in, 110), (b_in + 16, 84), (b_in + 20, 88), (b_in + 3, 113)], fill=(250, 250, 240), outline=K)   # the quill
    tag(d, 100, 24, "BREAK THE GATE?", "bad", after(T, C.break5))
    tag(d, 284, 24, "LET THEM OPEN IT", "done", after(T, C.open5))
    if T > C.let: d.line([176, 120, 204, 120], fill=K, width=3); d.polygon([(204, 113), (214, 120), (204, 127)], fill=K)


# ---------- 6. building the horse, and climbing in ----------
def s_build(img, t, T):
    HX, HY = 268, 188
    backdrop(img, "day", 0, T); d = ImageDraw.Draw(img); sea(d, 146, T, SEA_DAY, 186)
    SHIP(img, 70, 164, T, tint=(.7, (150, 190, 230)))
    d = ImageDraw.Draw(img); ground(d, "day", 0, beach_from=0, gy=184)
    p = ease(t / 2.6); yl = HY - 184 * p; plat = min(HY - 40, max(78, yl + 30))    # built up to yl; the scaffold follows
    for px in (HX - 122, HX - 84): R(d, px, 34, px + 2, HY - 2, (120, 84, 50))
    for py in range(60, HY, 38): d.line([HX - 122, py, HX - 82, py - 26], fill=(92, 62, 40))
    R(d, HX - 128, plat, HX - 76, plat + 2, WOOD_L)
    spr(img, lambda q: logs(q, 16, 24), 32, 26, 36, 190, s=2, ax=16, ay=24)
    HORSE(img, HX, HY, s=2, ghost=yl, open_=1 if C.L[7] < T < C.shut else 0)
    d = ImageDraw.Draw(img)
    if T > C.hollow:                                                                             # a window into the hollow belly
        d.rectangle([HX - 46, HY - 96, HX + 38, HY - 66], fill=(46, 30, 24))
        for x in range(HX - 46, HX + 38, 6): d.line([x, HY - 97, x + 2, HY - 97], fill=(255, 236, 170)); d.line([x, HY - 65, x + 2, HY - 65], fill=(255, 236, 170))
        for y in range(HY - 96, HY - 66, 6): d.line([HX - 47, y, HX - 47, y + 2], fill=(255, 236, 170)); d.line([HX + 39, y, HX + 39, y + 2], fill=(255, 236, 170))
    inside = sum(1 for s0 in C.STEPS if T >= s0 + .7)
    for j in range(inside):                                                                      # helmets in the dark
        x = HX - 34 + j * 19; cr = GOLD if j == 0 else RED
        R(d, x, HY - 80, x + 8, HY - 70, BRONZE); R(d, x, HY - 85, x + 7, HY - 83, cr); d.rectangle([x + 4, HY - 76, x + 7, HY - 75], fill=K)
    work = p < 1; cyc = min(1, t / 2.6); go = cyc < .5; cx = lerp(64, 150, cyc * 2) if go else lerp(150, 64, cyc * 2 - 1)   # done, they stand and watch
    put(img, builder, "hammer" if work else "idle", int(T * 6) % 2, HX - 104, plat, s=2)
    put(img, builder, "hammer" if work else "idle", int(T * 6 + 1) % 2, HX + 78, HY + 2, s=2, flip=True)
    put(img, builder, ("carry" if go else "walk") if work else "idle", int(T * 6) % 2, cx, HY, s=2, flip=work and not go)
    if work:
        d = ImageDraw.Draw(img)
        for k in range(6):                                                                       # chips flying where the hammers land
            u = (T * 3 + k / 6) % 1; d.point((HX - 76 + 14 * u + 3 * k, plat - 34 - 10 * math.sin(u * 3.1)), fill=WOOD_L); d.point((HX + 54 - 12 * u, HY - 20 - 9 * math.sin(u * 3.1) - k), fill=WOOD_L)
    d = ImageDraw.Draw(img)
    if C.L[7] - .4 < T < C.shut:                                                                 # the ladder up to the hatch
        for lx in (HX - 12, HX + 4): d.line([lx, HY - 60, lx, HY], fill=K, width=3); d.line([lx, HY - 60, lx, HY], fill=WOOD_L)
        for ry in range(HY - 54, HY, 8): d.line([HX - 12, ry, HX + 4, ry], fill=WOOD_L)
    for i, s0 in enumerate(C.STEPS):                                                             # they march in, then up, one at a time
        fn = odysseus if i == 0 else greek_soldier; u = T - s0
        if u < 0:
            x = HX - 4 + 130 * u
            if x > -30: put(img, fn, "walk", int(T * 7 + i) % 2, x, HY + 2, s=2)
        elif u < .85: putc(img, fn, "climb", int(T * 8) % 2, HX - 4, HY + 2 - u * 84, s=2, top=HY - 60)
    d = ImageDraw.Draw(img)
    if T < C.climbed: tag(d, HX - 24, 70, "HOLLOW INSIDE", "plain", after(T, C.hollow))
    else: tag(d, HX - 24, 70, f"INSIDE: {inside}", "done", after(T, C.climbed))
    if T < C.L[7]: caption(d, "A GIANT WOODEN HORSE", after(T, C.giant), y=194)
    else: caption(d, "HATCH SHUT.", after(T, C.shut), y=194)


# ---------- 7. the camp burns, the fleet sails: but only to the nearest island ----------
def s_sail(img, t, T):
    dur = C.S_SUNRISE - C.S_SAIL; camx = 150 * ease((t - .8) / (dur - 1.6)); u = ease(t / (dur - .2))
    backdrop(img, "day", camx, T); d = ImageDraw.Draw(img); sea(d, 126, T, SEA_DAY)
    d.rectangle([0, 126, W, 127], fill=(190, 226, 250))
    for i in (2, 1, 0):                                                                          # three ships, growing hazy with distance
        wx = lerp(196 + i * 60, 474 + i * 34, u); wy = lerp(180 - i * 12, 134 + i, u)
        SHIP(img, wx - camx, wy, T + i, tint=(lerp(1, .62, u), (150, 190, 230)))
    d = ImageDraw.Draw(img); ix = 400 - camx                                                     # the island they slip behind
    hump = [(ix + x, 140 - (64 * math.sin(math.pi * x / 250) ** .45 + 5 * math.sin(x * .09))) for x in range(0, 251, 5)]
    d.polygon([(ix - 4, 141)] + hump + [(ix + 254, 141)], fill=K); d.polygon([(ix, 140)] + [(x, y + 2) for x, y in hump] + [(ix + 250, 140)], fill=(92, 148, 110))
    for k in range(9): r = random.Random(k); tx = ix + 30 + k * 22; ty = 128 - r.uniform(8, 40) * math.sin(math.pi * (30 + k * 22) / 250); d.ellipse([tx - 4, ty - 5, tx + 4, ty + 3], fill=(50, 100, 70))
    d.rectangle([ix, 139, ix + 250, 141], fill=(236, 220, 170))
    bx = -camx                                                                                   # the beach they left
    d.polygon([(bx - 60, 152), (bx + 128, 152), (bx + 170, 174), (bx + 192, H), (bx - 60, H)], fill=(232, 206, 140)); d.line([bx + 128, 152, bx + 170, 174, bx + 192, H], fill=(250, 250, 250))
    for i, (tx, ty) in enumerate(((26, 176), (82, 166), (132, 186))):
        smoke(d, bx + tx, ty - 12, T + i, n=6, rise=90, drift=50, col=50, size=1.2)
        tent(d, bx + tx, ty, burnt=True); flame(d, bx + tx - 4, ty - 2, T + i, 14, 5); flame(d, bx + tx + 6, ty - 1, T + i * 2, 9, 4)
    if T < C.L[9]: tag(d, max(bx + 84, 60), 118, "CAMP: BURNED", "bad", after(T, C.burned))      # kept on screen while the camera leaves the beach
    if T < C.L[9]: tag(d, 262, 92, "SAILED AWAY", "plain", after(T, C.sailed))
    tag(d, min(ix + 125, 306), 62, "THE NEAREST ISLAND", "lock", after(T, C.island))
    caption(d, "BUT NOT FAR...", after(T, C.only), y=190)


# ---------- 8. sunrise: an empty beach, and one enormous horse ----------
def s_sunrise(img, t, T):
    camx = lerp(0, 400, ease((t - 1.1) / 3.0))
    backdrop(img, "dawn", camx, T); d = ImageDraw.Draw(img); ground(d, "dawn", camx, beach_from=300, sea_from=730)
    dawn = (.85, (255, 170, 130))
    put(img, trojan_guard, "idle", 0, 216 - camx, 63, tint=dawn)
    WALL(img, 120 - camx, 181, w=330, tint=dawn, open_=ease((t - .2) / .9))
    d = ImageDraw.Draw(img)
    for i, tx in enumerate((372, 424, 470)): tent(d, tx - camx, 183 + (i % 2) * 4, burnt=True); smoke(d, tx - camx, 172, T + i, n=4, rise=46, drift=14, col=120, size=.6)
    for i, fn in enumerate((trojan_guard, citizen, citizen_woman)):                              # out they come to look
        stop = 520 - i * 24; x = min(stop, 124 + max(0, t - .5 - i * .25) * 96)
        put(img, fn, "walk" if x < stop else "idle", int(T * 6 + i) % 2, x - camx, 188 + (i % 2) * 4)
    HORSE(img, 612 - camx, 184, flip=True, tint=(.9, (255, 180, 140)))
    d = ImageDraw.Draw(img)
    for k in range(8):                                                                           # it glitters in the first light
        if int(T * 7 + k) % 3 == 0: sx, sy = 612 - camx + 44 * math.cos(k * 2.3 + T), 136 + 40 * math.sin(k * 1.7 + T * .7); d.line([sx - 1, sy, sx + 1, sy], fill=(255, 250, 210)); d.line([sx, sy - 1, sx, sy + 1], fill=(255, 250, 210))
    bubble(d, 216 - camx, 26, "?", after(T, C.trojans))
    tag(d, 468 - camx, 138, "EMPTY BEACH", "plain", after(T, C.empty))
    caption(d, "ONE ENORMOUS HORSE", after(T, C.enormous), y=18)


# ---------- 9. burn it or keep it: the argument before the gate (the poster) ----------
def s_argue(img, t, T):
    backdrop(img, "day", 0, T); d = ImageDraw.Draw(img); ground(d, "day", 0, gy=176)
    for i, gx in enumerate((14, 44, 318, 350)): put(img, trojan_guard, "idle", 0, gx, 59, flip=gx > 200)
    WALL(img, 130, 177); d = ImageDraw.Draw(img)
    for tx in (78, 182): flag(d, tx, 20, PURP, T)
    HORSE(img, 262, 180, flip=True)
    won = T >= C.chose; hot = C.burn <= T < C.chose
    put(img, trojan_guard, "idle", 0, 120, 184 - (2 if hot and int(T * 6) % 2 else 0))
    put(img, citizen, "idle", 0, 146, 182 - (2 if hot and int(T * 6 + 1) % 2 else 0))
    put(img, priest, "shout" if hot else "idle", int(T * 8) % 2, 176, 186 - (3 if hot and int(T * 5) % 2 else 0))
    put(img, priam, "decree" if won else "idle", 0, 210, 188)
    for i, (fn, x) in enumerate(((citizen_woman, 318), (citizen, 340), (trojan_guard, 364))):
        put(img, fn, "celebrate" if T >= C.keep else "idle", int(T * 5 + i) % 2, x, 184 + (i % 2) * 3, flip=True)
    d = ImageDraw.Draw(img)
    if won: confetti(d, T)
    if not won: bubble(d, 176, 146, "BURN IT!", after(T, C.burn))
    bubble(d, 336, 144, "KEEP IT!", after(T, C.keep))
    tag(d, 312, 104, "A GIFT FOR THE GODS", "done", after(T, C.gift12))
    caption(d, "TROY CHOSE THE GIFT", after(T, C.chose), y=194, col=GREEN_C)


# ---------- 10. through the gate, into the heart of the city (seen from inside) ----------
def s_drag(img, t, T):
    dur = C.S_FEAST - C.S_DRAG
    backdrop(img, "day", 0, T); d = ImageDraw.Draw(img); houses(d, T)
    d.rectangle([0, 180, W, H], fill=(206, 190, 160)); d.rectangle([0, 180, W, 182], fill=(226, 212, 184))
    for xx in range(0, W, 16): d.line([xx, 183, xx - 7, H], fill=(190, 172, 142))
    d.rectangle([286, 70, W, 181], fill=K); d.rectangle([288, 72, W, 180], fill=(60, 44, 40)); d.rectangle([300, 84, W, 180], fill=(170, 214, 244)); d.rectangle([300, 150, W, 180], fill=(232, 206, 140))   # the gate passage, daylight beyond
    hx = lerp(430, 214, t / dur); jolt = int(hx / 6) % 2
    pullers = (trojan_guard, citizen, citizen_woman, citizen)
    for i, fn in enumerate(pullers): d.line([hx - 30, 150, hx - 60 - i * 17, 172 + (i % 2) * 3], fill=ROPE)
    HORSE(img, hx, 183 + jolt, flip=True, roll=hx / 5)
    d = ImageDraw.Draw(img)
    R(d, 334, 26, W + 2, 180, STONE); d.rectangle([334, 26, 339, 180], fill=STONE_D)                # the gatehouse, in front of the horse
    R(d, 286, 26, W + 2, 70, STONE); d.line([288, 70, 334, 70], fill=STONE_D)
    for row, yy in enumerate(range(30, 180, 7)):
        d.line([340 if yy > 70 else 286, yy, W, yy], fill=STONE_D)
        for xx in range(344 + (0 if row % 2 else 9), W, 18): d.line([xx, yy, xx, yy + 6], fill=STONE_D)
    for bx in range(286, W, 14): R(d, bx, 18, bx + 7, 25, STONE)
    flag(d, 360, 18, PURP, T)
    for i, fn in enumerate(pullers): put(img, fn, "walk", int(T * 6 + i) % 2, hx - 62 - i * 17, 186 + (i % 2) * 3, flip=True)
    put(img, priam, "decree", 0, 76, 186 - (2 if int(T * 4) % 2 else 0))
    for i, (fn, x) in enumerate(((citizen, 22), (citizen_woman, 46), (citizen, 300))): put(img, fn, "celebrate", int(T * 5 + i) % 2, x, 190 + (i % 2) * 4, flip=i == 2)
    d = ImageDraw.Draw(img); confetti(d, T)
    tag(d, 324, 48, "THROUGH THE GATE", "done", after(T, C.through))
    caption(d, "INTO THE CITY", after(T, C.heart), y=14)


# ---------- 11. the feast, until every guard is asleep ----------
LANTERNS = [(255, 90, 90), (255, 210, 80), (120, 220, 255), (200, 120, 255)]
def s_feast(img, t, T):
    q = ease((T - C.until) / 1.4)                                                                # the party winds down
    backdrop(img, "night", 0, T); d = ImageDraw.Draw(img); houses(d, T, night=True, lit=1 - q)
    d.rectangle([0, 180, W, H], fill=(66, 60, 80)); d.rectangle([0, 180, W, 182], fill=(92, 86, 104))
    for xx in range(0, W, 16): d.line([xx, 183, xx - 7, H], fill=(56, 50, 68))
    for s in range(3):                                                                           # strings of lanterns
        x0, x1 = 14 + s * 124, 122 + s * 124; pts = [(x0 + (x1 - x0) * k / 10, 92 + 13 * math.sin(math.pi * k / 10)) for k in range(11)]
        d.line(pts, fill=(30, 26, 30))
        for k, (lx, ly) in enumerate(pts[1:-1]): d.rectangle([lx - 1, ly + 1, lx + 2, ly + 5], fill=mixc(LANTERNS[(k + s) % 4], (44, 44, 70), q))
    HORSE(img, 196, 186, tint=(.62, (40, 36, 84)))
    for tx in (34, 352):
        d = ImageDraw.Draw(img); R(d, tx, 150, tx + 2, 182, (80, 56, 36))
        if q < .95: flame(d, tx + 1, 150, T, 10 * (1 - q * .6), 4); glow(img, tx + 1, 146, 34, (255, 170, 60), 60 * (1 - q))
    people = [(citizen, 66), (citizen_woman, 94), (trojan_guard, 126), (citizen, 268), (citizen_woman, 296), (priam, 322), (trojan_guard, 240), (citizen_woman, 152)]
    for k, (fn, x) in enumerate(people):
        y = 192 + (k % 3) * 5
        if q < .5: put(img, fn, "decree" if fn is priam else "celebrate", int(T * 5 + k) % 2, x + 5 * math.sin(T * 3 + k), y - (0 if fn is not priam else abs(math.sin(T * 5)) * 2), flip=k % 2 == 1)
        elif fn is trojan_guard: put(img, fn, "doze", 0, x, y, flip=k % 2 == 1, tint=(.8, (40, 40, 90)))
        else: put(img, fn, "idle", 0, x, y + 6, rot=90 if k % 2 else -90, tint=(.8, (40, 40, 90)))
    d = ImageDraw.Draw(img)
    if q < .5:
        for k in range(10):                                                                      # music in the air
            Tq = steps(T); u = (Tq * .5 + k * .1) % 1; nx = 30 + k * 36 + 8 * math.sin(Tq * 2 + k); ny = 168 - u * 80; c = LANTERNS[k % 4]
            d.rectangle([nx, ny, nx + 2, ny + 2], fill=c); d.line([nx + 2, ny, nx + 2, ny - 5], fill=c); d.line([nx + 2, ny - 5, nx + 4, ny - 4], fill=c)
    else:
        for k, (fn, x) in enumerate(people): zzz(d, x + 4, 168, T, k)
    shade(img, (10, 10, 44), 80 * q); d = ImageDraw.Draw(img)
    if q <= 0: tag(d, 76, 52, "THE FEAST", "night", after(T, C.feasted)); tag(d, 306, 52, "DANCING", "night", after(T, C.danced))
    caption(d, "EVERY GUARD ASLEEP", after(T, C.asleep), y=14, col=PALE)


# ---------- 12. inside the horse: held breath, then the hatch ----------
def s_inside(img, t, T):
    op = ease((T - C.creaked) / .9); down = clamp((T - C.open17 - .1) / .9)
    img.alpha_composite(SKIES["dark"]); d = ImageDraw.Draw(img)
    for yy in range(0, 186, 14):
        d.rectangle([0, yy, W, yy + 13], fill=(46, 31, 23)); d.line([0, yy + 13, W, yy + 13], fill=(22, 14, 10))
        for xx in range((yy * 7) % 44, W, 44): d.point((xx, yy + 5), fill=(74, 50, 34))
    for bx in (36, 132, 250, 346): d.rectangle([bx, 0, bx + 9, 186], fill=(34, 22, 17)); d.line([bx, 0, bx, 186], fill=(60, 40, 28))
    d.rectangle([0, 186, W, H], fill=(60, 41, 29)); d.rectangle([0, 186, W, 188], fill=(90, 62, 42))
    for xx in range(0, W, 38): d.line([xx, 189, xx, H], fill=(40, 26, 20))
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
    for k, (sx, sy) in enumerate(((84, 60), (206, 44), (300, 70))):                                # cracks between the planks: torchlight outside
        fl = (.6 + .4 * math.sin(steps(T, 6) * 7 + k * 2)) * (1 - .6 * op)
        ld.polygon([(sx, sy), (sx + 16, sy), (sx + 40, 186), (sx - 20, 186)], fill=(255, 180, 90, int(34 * fl))); d.rectangle([sx, sy - 1, sx + 16, sy], fill=(255, 210, 130))
    if op > 0: ld.polygon([(170, 186), (214, 186), (250, 0), (134, 0)], fill=(150, 180, 255, int(70 * op)))   # moonlight up through the hatch
    img.alpha_composite(lay); d = ImageDraw.Draw(img)
    if op > 0:
        d.rectangle([170, 186, 214, 196], fill=mixc((30, 34, 70), (150, 180, 250), op)); d.line([170, 186, 170 - 10 * op, 186 - 22 * op], fill=K, width=4); d.line([170, 186, 170 - 10 * op, 186 - 22 * op], fill=WOOD, width=2)
        d.line([214, 150, 214, 186], fill=ROPE); d.line([214, 186, 208, 196], fill=ROPE)
    else: d.rectangle([170, 187, 214, 195], outline=(28, 18, 14)); d.rectangle([188, 190, 196, 192], fill=(120, 120, 130))
    dark = (lerp(.42, .6, op), mixc((18, 14, 26), (44, 58, 120), op))
    sway = math.sin(T * 1.3)
    for k, (x, fl) in enumerate(((60, False), (112, False), (272, True), (326, True))):
        put(img, greek_soldier, "crouch", 0, x, 198 + (1 if int(T * 1.6 + k * .5) % 2 else 0), s=2, flip=fl, tint=dark)
        d = ImageDraw.Draw(img)
        if int(T * 1.3 + k * 1.7) % 6:                                                           # wide eyes in the dark
            ey = 198 - 36 + (1 if int(T * 1.6 + k * .5) % 2 else 0)
            for ex in ((2, 6) if not fl else (-4, -8)): d.rectangle([x + ex, ey, x + ex + 1, ey + 1], fill=(255, 255, 255))
    ox = lerp(150, 192, ease((T - C.creaked - .3) / .8))
    putc(img, odysseus, "shh" if ox < 192 else "climb", int(T * 6) % 2, ox, 198 + down * 80, s=2, tint=(dark[0] + .15, dark[1]), bottom=190 if down > 0 else None)
    d = ImageDraw.Draw(img)
    for k in range(14):                                                                          # dust in the light
        r = random.Random(k); Tq = steps(T); d.point(((r.uniform(40, 340) + 5 * math.sin(Tq + k)), (r.uniform(40, 180) - Tq * 6 * r.uniform(.5, 1)) % 180), fill=(190, 150, 100))
    if T < C.creaked:
        bubble(d, 150, 92, "shh...", after(T, C.held + .5))
        for k in range(3): zzz(d, 30 + k * 150, H + 4, T, k)                                      # snoring, down below
    if T < C.L[17]: tag(d, 192, 48, "INSIDE THE HORSE", "night", after(T, C.inside16)); caption(d, "NOT A SOUND", after(T, C.held), y=12, col=PALE)
    else: tag(d, 192, 48, "MIDNIGHT", "night", after(T, C.midnight)); caption(d, "THE HATCH OPENS", after(T, C.open17), y=12, col=PALE)


# ---------- 13. down the rope, across the silent street, to the gate ----------
def s_sneak(img, t, T):
    backdrop(img, "night", 0, T); d = ImageDraw.Draw(img)
    d.rectangle([0, 176, W, H], fill=(58, 54, 76)); d.rectangle([0, 176, W, 178], fill=(84, 80, 102))
    for xx in range(0, W, 16): d.line([xx, 179, xx - 7, H], fill=(48, 44, 64))
    lift = ease((T - C.lifted) / .5); op = ease((T - C.lifted - .45) / .8)
    WALL(img, 96, 177, w=640, tint=NIGHT, bar=lift, open_=op, inside=(255, 200, 120))
    glow(img, 96, 132, 44, (255, 170, 70), 110 * op)
    HORSE(img, 300, 180, flip=True, tint=(.6, (26, 28, 70)), open_=1, rope=1)
    sleepers = (.7, (30, 32, 76))
    put(img, trojan_guard, "doze", 0, 168, 182, tint=sleepers); put(img, citizen, "idle", 0, 222, 196, rot=90, tint=sleepers)
    put(img, citizen_woman, "idle", 0, 362, 198, rot=-90, tint=sleepers); put(img, trojan_guard, "doze", 0, 30, 184, flip=True, tint=sleepers)
    d = ImageDraw.Draw(img)
    for k, zx in enumerate((174, 226, 366, 36)): zzz(d, zx, 150 if k in (0, 3) else 184, T, k)
    for k, s0 in enumerate(C.SLIDES):                                                            # one by one
        u = T - s0; fn = odysseus if k == 0 else greek_soldier; tint = (.78, (26, 28, 70))
        if u < 0: continue
        if u < .8: putc(img, fn, "climb", 0, 302, 150 + u / .8 * 32, flip=True, tint=tint, top=150)
        else:
            stop = 104 + k * 14; x = max(stop, 302 - (u - .8) * 64); y = 182 + (k % 2) * 5
            put(img, fn, "walk" if x > stop else "idle", int(T * 6 + k) % 2, x, y - (lift * 2 if k < 2 and x <= stop and op < 1 else 0), flip=True, tint=tint)
    d = ImageDraw.Draw(img)
    if op > 0:                                                                                   # torches waiting outside
        for k in range(5): fx = 76 + k * 10; d.point((fx, 150 + 3 * math.sin(T * 6 + k)), fill=(255, 240, 180))
    tag(d, 208, 100, "SILENT STREETS", "night", after(T, C.silent))
    tag(d, 96, 54, "THE GREAT GATE", "lock", after(T, C.great))
    if T < C.L[19]: caption(d, "ONE BY ONE", after(T, C.one18), y=194, col=PALE)
    else: caption(d, "THE BAR LIFTS", after(T, C.lifted), y=194, col=RED_C)


# ---------- 14. the fleet is back ----------
def s_fleet(img, t, T):
    camx = -t * 3
    backdrop(img, "night", camx, T); d = ImageDraw.Draw(img); sea(d, 128, T, SEA_NIGHT)
    for yy in range(132, H, 5): w2 = 3 + (yy - 128) * .16 + 2 * math.sin(T * 4 + yy); d.line([310 - w2, yy, 310 + w2, yy], fill=(210, 206, 170))   # the moon on the water
    order = sorted(range(4), key=lambda k: (150, 176, 140, 164)[k])
    for k in order:                                                                              # four ships gliding in from the island
        u = ease((t + .9 - k * .3) / 3.8); sx = lerp(470 + k * 30, (176, 252, 322, 366)[k], u); sy = (150, 176, 140, 164)[k]
        SHIP(img, sx, sy, T + k, flip=True, tint=(.5, (16, 22, 56)), lamp=True)
        glow(img, sx - 47, sy - 20, 9, (255, 190, 90), 120)
        d = ImageDraw.Draw(img)
        for j in range(4): d.line([sx + 50 + j * 9, sy + 1 + j % 2, sx + 55 + j * 9, sy + 1 + j % 2], fill=(150, 160, 200))
    d = ImageDraw.Draw(img); bx = -camx - 16                                                     # the shore below the wall
    d.polygon([(bx - 20, 168), (bx + 150, 168), (bx + 214, 190), (bx + 236, H), (bx - 20, H)], fill=(70, 70, 98)); d.line([bx + 150, 168, bx + 214, 190, bx + 236, H], fill=(170, 176, 210))
    WALL(img, bx + 10, 170, w=190, tint=NIGHT, open_=1, inside=(255, 190, 110)); glow(img, bx + 10, 128, 40, (255, 170, 70), 90)
    for i in range(10):                                                                          # the army, already ashore, marching for the gate
        x = bx + 196 - ((t * 26 + i * 21) % 190); y = 178 + (i % 3) * 8
        put(img, odysseus if i == 5 else greek_soldier, "walk", int(T * 7 + i) % 2, x, y, flip=True, tint=(.72, (26, 28, 70)))
        if i % 3 == 0: d = ImageDraw.Draw(img); flame(d, x - 8, y - 30, T + i, 7, 3); glow(img, x - 8, y - 32, 12, (255, 170, 70), 70)
    d = ImageDraw.Draw(img)
    tag(d, 268, 64, "THE FLEET IS BACK", "bad", after(T, C.back))
    caption(d, "AN ARMY AT THE GATE", after(T, C.army20), y=8, col=RED_C)


# ---------- 15. by morning Troy had fallen: the walls stand, the flags change ----------
def s_fall(img, t, T):
    backdrop(img, "dawn", 0, T); d = ImageDraw.Draw(img)
    for sx in (40, 118, 268, 340): smoke(d, sx, 66, T, n=7, rise=84, drift=30, col=70, size=1.3)
    dawn = (.88, (255, 170, 130))
    for i, gx in enumerate((22, 58, 318, 356)): put(img, greek_soldier, "idle", 0, gx, 59, flip=gx > 200, tint=dawn)
    d = ImageDraw.Draw(img); ground(d, "dawn", 0, gy=176)
    WALL(img, 192, 177, w=600, tint=dawn, open_=1)
    d = ImageDraw.Draw(img); sw = clamp((T - C.fallen) / 1.3)                                     # Troy's flag comes down, a Greek one goes up
    for tx in (140, 244): flag(d, tx, 20, PURP if sw < .5 else BLUE, T, up=abs(1 - 2 * sw))
    put(img, greek_soldier, "idle", 0, 150, 182, tint=dawn); put(img, greek_soldier, "idle", 0, 236, 182, flip=True, tint=dawn)
    for i, fn in enumerate((priam, citizen_woman, citizen, priest)):                              # the Trojans walk away
        x = 122 - t * 14 - i * 24
        put(img, fn, "walk", int(T * 3 + i) % 2, x, 190 + (i % 2) * 4, flip=True, tint=dawn)
    d = ImageDraw.Draw(img)
    tag(d, 192, 100, "TROY HAS FALLEN", "bad", after(T, C.fallen))
    tag(d, 62, 132, "10 YEARS OF WAR", "plain", after(T, C.ten22))
    tag(d, 322, 132, "NOT ONE CRACK", "lock", after(T, C.walls22))
    caption(d, "THE WALLS NEVER BROKE", after(T, C.break22), y=194)


# ---------- 16. the closing thought, back where the film began ----------
def s_end(img, t, T):
    img.alpha_composite(DUSK); d = ImageDraw.Draw(img)
    for x, y, b in STARS:
        if y < 90 and b < .25 + t * .15 and (math.sin(T * 3 + x) + 1) / 2 > .3 * b: d.point((x, y), fill=(255, 240, 220))
    camx = t * 4
    d.polygon([(0, H)] + [(x, 152 - 14 * abs(math.sin((x + camx * .3) * .012)) - 6 * math.sin((x + camx * .3) * .05)) for x in range(0, W + 6, 6)] + [(W, H)], fill=(84, 60, 104))
    cx = 300 - camx * .6
    smoke(d, cx - 30, 110, T, n=5, rise=60, drift=30, col=96, size=.9); smoke(d, cx + 34, 120, T + 2, n=5, rise=60, drift=30, col=96, size=.8)
    spr(img, lambda p: far_city(p, 62, 74), 124, 76, cx, 189, s=2, ax=62, ay=74, tint=(.5, (70, 50, 96)))
    d = ImageDraw.Draw(img); d.rectangle([0, 186, W, H], fill=(60, 56, 76)); d.rectangle([0, 186, W, 188], fill=(96, 84, 104))
    HORSE(img, 74 - camx * .2, 196, tint=(.3, (30, 24, 48)), open_=1, rope=1)                    # the horse, empty now
    d = ImageDraw.Draw(img); birds(d, T, 60, (30, 26, 50))
    caption(d, "ONE GIFT.", after(T, C.gift23), y=8)
    caption(d, "ONE OPEN GATE.", after(T, C.open23), y=30, col=RED_C)
    tag(d, 236, 200, "THE WOODEN HORSE", "plain", after(T, C.title), font=F16)


SCENES = [(C.S_HOOK, s_hook), (C.S_SIEGE, s_siege), (C.S_TIRED, s_tired), (C.S_IDEA, s_idea), (C.S_PLAN, s_plan), (C.S_BUILD, s_build),
          (C.S_SAIL, s_sail), (C.S_SUNRISE, s_sunrise), (C.S_ARGUE, s_argue), (C.S_DRAG, s_drag), (C.S_FEAST, s_feast), (C.S_INSIDE, s_inside),
          (C.S_SNEAK, s_sneak), (C.S_FLEET, s_fleet), (C.S_FALL, s_fall), (C.S_END, s_end)]


if __name__ == "__main__":
    run_video(SCENES, cast=sheet)
