"""The places and recurring pictures of this film, drawn once and reused: Sam's bedroom at night and in the morning, the office, the dark
grounds the numbers stand on, the five doors (the benefit buckets), the map of Asia, the timeline, a body outline, small props.
Nothing here carries a figure: every number on screen is put there by video.py, from ../research.md."""
import math
import da2
from da2 import *
from cast import *
from kit import *

VIOLET, GOLD, LEAF, BLUE = "#a98fd8", "#f2c14a", "#8fca7a", "#7fb4e8"
BUCKETS = [("MIND", ROSE), ("BODY", TEAL), ("ATTENTION", GOLD), ("KINDNESS", VIOLET), ("WORK & STUDY", LEAF)]     # the five doors, in the order they open


def paste(img, sp, x=0, y=0): img.paste(sp, (x, y), sp)


# ------------------------------------------------------------------ grounds for numbers and diagrams
@static
def ground(kind="stress", dim=1.0):
    """A soft dark ground for a number or a chart. kind: stress (red-brown), cold (blue-grey), calm (green-teal), dawn (warm), ink (neutral)."""
    c0, c1, gc = {"stress": ("#2c1616", "#0a0506", "#8a3a2a"), "cold": ("#141c2a", "#05070b", "#2a4a6a"), "calm": ("#10262a", "#04090a", "#2a6a62"),
                  "dawn": ("#2c2030", "#07050a", "#a86a3a"), "ink": ("#1a1a1e", "#050506", "#4a4a52"), "gold": ("#2a2212", "#080603", "#8a6a22")}[kind]
    return da2._finish(backdrop(c0, c1, glow_at=(960, 500), glow_c=gc, glow_r=880, glow_k=.7), 0, dim)


# ------------------------------------------------------------------ Sam's rooms
@static
def bedroom(dark=.82, blur=0, dim=1.0, window="night"):
    return room(wall="#8a94a8", pattern="stripes", floor="#5a4a3a", rug="#4a5a7a", window=(window, 1380), props=[("bed", 700, {"s": 1.5, "color": "#5a6a8a"}), ("chair", 1180), ("picture", 430, {"y": 330}), ("wardrobe", 1560)],
                dark=dark, blur=blur, dim=dim)


@static
def morning(blur=0, dim=1.0):
    return room(wall="#d8c49a", pattern="dots", floor="#8a6a48", rug="#5f8f84", window=("day", 1380), props=[("bookshelf", 470), ("picture", 800, {"y": 330}), ("lamp", 1650)], blur=blur, dim=dim)


@static
def office(blur=0, dim=1.0, dark=0.0):
    return room(wall="#9aa0a8", pattern="none", floor="#5a5a62", rug=None, window=("city", 560), props=[("desk", 1180, {"s": 1.25}), ("chair", 1420), ("cabinet", 1620), ("clock", 960, {"y": 300})], blur=blur, dim=dim, dark=dark)


def clock_face(img, x, y, s, T, k=1.0):
    """A bedside clock that reads 3:07, its colon blinking."""
    if k <= .01: return
    with Pen((x - 190 * s, y - 80 * s, x + 190 * s, y + 80 * s)).on(img) as p: p.rbox((x - 180 * s, y - 70 * s, x + 180 * s, y + 70 * s), 18 * s, (14, 10, 10), 4)
    text(img, x, y, "3:07" if (T % 1.0) < .6 else "3 07", int(104 * s), "mono", "#ff5a3a", "mm", alpha=k); text(img, x + 132 * s, y + 34 * s, "AM", int(24 * s), "sans-bold", "#ff5a3a", "mm", alpha=k * .9)


def phone(img, x, y, s=1.0, rot=0, lines=3, T=0.0, buzz=0.0):
    """A phone lying or held: a dark slab, a lit screen with grey bars for messages (no words, no logos)."""
    x += math.sin(T * 60) * 4 * buzz
    p = Pen((x - 120 * s, y - 200 * s, x + 120 * s, y + 200 * s)); p.rbox((x - 84 * s, y - 160 * s, x + 84 * s, y + 160 * s), 20 * s, "#1c2230", 5); p.rbox((x - 72 * s, y - 140 * s, x + 72 * s, y + 140 * s), 10 * s, "#cfe6ff", 0)
    for i in range(lines):
        yy = y - 110 * s + i * 62 * s; p.rbox((x - 60 * s, yy, x + 60 * s, yy + 46 * s), 8 * s, "#ffffff", 2, (150, 170, 190)); p.ell((x - 52 * s, yy + 10 * s, x - 28 * s, yy + 34 * s), REDC, 0); p.line([(x - 16 * s, yy + 16 * s), (x + 46 * s, yy + 16 * s)], (120, 130, 150), 5 * s); p.line([(x - 16 * s, yy + 31 * s), (x + 22 * s, yy + 31 * s)], (170, 180, 195), 4 * s)
    if rot: p.rotate(rot, x, y)
    p.onto(img)


def heart(p, x, y, r, c=REDC, w=4):
    pts = [(x, y + r * .95), (x - r * .95, y - r * .05), (x - r * .88, y - r * .62), (x - r * .45, y - r * .88), (x, y - r * .45), (x + r * .45, y - r * .88), (x + r * .88, y - r * .62), (x + r * .95, y - r * .05)]
    p.blob(pts, c, w, n=5)


def pulse_line(img, T, y=540, x0=200, x1=1720, color=REDC, rate=1.6, k=1.0, amp=1.0):
    """A heart trace that runs across the frame."""
    if k <= .01: return
    pts = []; n = 220
    for i in range(int(n * clamp(k)) + 1):
        f = i / n; ph = (f * 6 - T * rate) % 1.0
        v = -math.exp(-((ph - .3) / .018) ** 2) * 150 + math.exp(-((ph - .345) / .02) ** 2) * 60 - math.exp(-((ph - .55) / .06) ** 2) * 26 - math.exp(-((ph - .18) / .04) ** 2) * 14
        pts.append((x0 + (x1 - x0) * f, y + v * amp))
    if len(pts) > 1:
        with Pen((x0 - 10, y - 180 * amp - 10, x1 + 10, y + 90 * amp + 10)).on(img) as p: p.line(pts, OUT, 9); p.line(pts, color, 5)


@static
def body_base(c=(60, 70, 84)):
    """A plain standing figure, an outline for showing where in the body something is felt. A diagram, not anatomy."""
    p = Pen((0, 0, 520, 900)); x = 260
    p.limb([(x - 46, 470), (x - 54, 650), (x - 50, 850)], c, 62, 5); p.limb([(x + 46, 470), (x + 54, 650), (x + 50, 850)], c, 62, 5)
    p.limb([(x - 96, 220), (x - 130, 370), (x - 138, 500)], c, 46, 5); p.limb([(x + 96, 220), (x + 130, 370), (x + 138, 500)], c, 46, 5)
    p.blob([(x - 100, 200), (x - 84, 360), (x - 78, 500), (x + 78, 500), (x + 84, 360), (x + 100, 200), (x + 40, 176), (x - 40, 176)], c, 5, n=5)
    p.limb([(x, 150), (x, 190)], c, 50, 5); p.ell((x - 66, 16, x + 66, 160), c, 5)
    return p.image()


# ------------------------------------------------------------------ the five doors: the benefit buckets
DOOR_X = (330, 645, 960, 1275, 1590); DOOR_W, DOOR_TOP, DOOR_BOT = 220, 330, 800


@static
def hall():
    p = Pen((0, 0, W, H)); wall = "#2a2630"; p.rect((0, 0, W, H), wall, 0)
    for i in range(0, W, 96): p.line([(i, 0), (i, DOOR_BOT)], shade(wall, .9), 2)
    p.rect((0, DOOR_BOT, W, H), "#3a3034", 0); p.line([(0, DOOR_BOT), (W, DOOR_BOT)], OUT, 4)
    for i in range(-6, 30): p.line([(960 + (i * 110 - 960) * .9, DOOR_BOT), (960 + (i * 110 - 960) * 2.4, H)], shade("#3a3034", .8), 3)
    p.rect((0, DOOR_BOT - 26, W, DOOR_BOT), shade(wall, .6), 3)
    im = da2._pen_to_rgb(p); glow(im, 960, 200, 1100, "#5a4a6a", .35); return im


def door(img, i, k, T=0.0, lit=1.0):
    """Door i of the five; k: how far it has opened (0 shut, 1 open, light pouring out)."""
    name, c = BUCKETS[i]; x = DOOR_X[i]; x0, x1 = x - DOOR_W / 2, x + DOOR_W / 2; k = ease(k)
    if k > .02:
        glow(img, x, 560, 330, c, .55 * k * lit * (.9 + .1 * math.sin(T * 2 + i)))
        with Pen((x0 - 130, DOOR_BOT - 4, x1 + 130, H)).on(img) as p: p.poly([(x0, DOOR_BOT), (x1, DOOR_BOT), (x1 + 120, H), (x0 - 120, H)], mix("#3a3034", c, .4 * k * lit), 0)
    with Pen((x0 - 30, DOOR_TOP - 110, x1 + 30, DOOR_BOT + 6)).on(img) as p:
        p.rect((x0 - 16, DOOR_TOP - 16, x1 + 16, DOOR_BOT), "#4a3a2e", 4)
        p.rect((x0, DOOR_TOP, x1, DOOR_BOT), mix((16, 14, 18), mix(c, "#ffffff", .45), k * lit), 3)
        lw = DOOR_W * (1 - .84 * k)                                                                         # the leaf swings on its left edge
        leaf = [(x0, DOOR_TOP), (x0 + lw, DOOR_TOP + 26 * k), (x0 + lw, DOOR_BOT - 14 * k), (x0, DOOR_BOT)]
        dc = mix("#5a4636", c, .22); p.poly(leaf, dc, 4)
        if lw > 60:
            for a, b in ((.1, .46), (.54, .9)): p.poly([(x0 + lw * .16, lerp(DOOR_TOP, DOOR_BOT, a) + 20 * k), (x0 + lw * .84, lerp(DOOR_TOP, DOOR_BOT, a) + 24 * k), (x0 + lw * .84, lerp(DOOR_TOP, DOOR_BOT, b) - 10 * k), (x0 + lw * .16, lerp(DOOR_TOP, DOOR_BOT, b) - 6 * k)], shade(dc, .84), 3)
        p.ell((x0 + lw * .82 - 9, 572, x0 + lw * .82 + 9, 590), GOLD, 3)
        p.rbox((x - 118, DOOR_TOP - 96, x + 118, DOOR_TOP - 38), 8, (14, 12, 13), 3, mix((90, 80, 70), c, .3 + .7 * k))
        sz = 30 if len(name) < 10 else 23; p.text(x, DOOR_TOP - 67, name, sz, "sans-bold", mix((150, 140, 128), c, .25 + .75 * k), "mm", 3)


def doors(img, T, ks, lit=1.0):
    img.paste(hall())
    for i in range(5): door(img, i, ks[i], T, lit)


# ------------------------------------------------------------------ the map: India outward. A sketch map, not to scale.
def LL(lon, lat): return (200 + (lon - 60) * 17.0, 985 - lat * 17.6)


_ASIA = [(48, 54), (48, 30), (51, 27.5), (56.5, 26.8), (57.5, 25.5), (60, 25.2), (66.5, 25), (68, 23.5), (70, 21), (72.5, 21.5), (72.8, 19), (74, 15), (75, 12), (76.5, 9), (77.5, 8), (78.5, 9.5), (80, 13), (80.2, 15.5), (82, 16.5),
         (85, 19.5), (87, 21.5), (89, 22), (91.5, 22.5), (92.5, 20.5), (94.3, 16), (95.5, 16), (97.5, 16.5), (98.2, 12), (98.5, 8), (100, 6.5), (101, 3), (103.5, 1.3), (103.5, 4), (102.5, 6), (100.5, 9), (100, 13.3), (102, 12),
         (104.8, 9), (106.8, 10.5), (109.2, 12), (108.8, 15.5), (106, 18.5), (106.7, 20.8), (108.5, 21.7), (110.5, 21.2), (113.5, 22.3), (117, 23.6), (119.5, 25.5), (121.5, 28.5), (121.8, 31), (119.3, 34.8), (122.3, 37), (119, 37.7),
         (118, 39), (121.5, 40.5), (122, 39), (124.5, 40), (125.3, 37.5), (126.3, 34.5), (129, 35.3), (129.4, 37), (127.5, 39.8), (130, 42.5), (133, 42.8), (137, 46), (140.5, 50), (141, 54)]
_ISLES = [[(79.8, 9.6), (81.2, 8.5), (81.8, 6.8), (80.6, 5.9), (79.8, 7)],
          [(130, 33), (131, 31.3), (132, 33.5), (135.5, 33.6), (137, 34.6), (140, 35.2), (141, 37.5), (141.5, 40.5), (140, 41.3), (139.5, 38.5), (136.8, 36.8), (133, 35.5), (131, 34.3)],
          [(140, 42), (141, 45.3), (145, 43.5), (143, 42)], [(120.2, 23), (121, 25.2), (121.9, 24.8), (120.9, 22)],
          [(95.5, 5.5), (98, 4), (101, 1.5), (104, -1.5), (106, -5.5), (103, -4.5), (100, -1), (97, 2)], [(109, 1.5), (110, -2.5), (114, -3.8), (117, -1), (118.8, 4.5), (116.5, 7), (113, 3.5)],
          [(120.3, 16), (122, 18.5), (122.3, 16), (124, 13), (121, 13.7)]]
PLACES = {"india": LL(84, 25.3), "lanka": LL(80.7, 7.6), "burma": LL(96, 21), "siam": LL(100.6, 15.2), "china": LL(112.5, 34.5), "tibet": LL(91, 30), "korea": LL(127.6, 36.6), "japan": LL(136.2, 35.2), "wudang": LL(111, 32.4)}


@static
def asia_map():
    im = map_base(lands=[[LL(*q) for q in _ASIA]] + [[LL(*q) for q in isl] for isl in _ISLES], names=[("INDIA", LL(78, 21.5)[0], LL(78, 21.5)[1], 44), ("CHINA", LL(106, 36.5)[0], LL(106, 36.5)[1], 44), ("TIBET", LL(85, 34.5)[0], LL(85, 34.5)[1], 28),
                                                                                                    ("JAPAN", LL(142, 33)[0] + 20, LL(142, 33)[1], 28), ("SRI LANKA", LL(86.5, 6.5)[0], LL(86.5, 6.5)[1], 22), ("SOUTH-EAST ASIA", LL(104, 20.2)[0], LL(104, 20.2)[1], 20), ("KOREA", LL(127, 40.6)[0] - 10, LL(127, 40.6)[1] - 30, 22)],
                  seas=[("INDIAN OCEAN", LL(72, 2.5)[0], LL(72, 2.5)[1], 32), ("PACIFIC OCEAN", LL(140, 20)[0], LL(140, 20)[1], 32)], compass=(250, 870)).copy()
    text(im, 1880, 1052, "sketch map, not to scale", 24, "serif-italic", (74, 52, 30), "rm"); return im


# ------------------------------------------------------------------ a timeline along the foot of a dark ground
def timeline(img, marks, ks, x0=170, x1=1750, y=620, years=(1950, 2026), color=AMB, upto=1.0):
    """marks: [(year, [rows above or below])]; ks: how far each has arrived (0 to 1). Labels alternate above and below the line."""
    X = lambda yr: x0 + (x1 - x0) * (yr - years[0]) / (years[1] - years[0])
    with Pen((x0 - 30, y - 30, x1 + 30, y + 30)).on(img) as p:
        p.rbox((x0, y - 8, x1, y + 8), 8, (40, 44, 56), 3); xe = lerp(x0 + 16, x1, clamp(upto)); p.rbox((x0, y - 8, xe, y + 8), 8, color, 3)
    for i, ((yr, rows), k) in enumerate(zip(marks, ks)):
        if k <= .01: continue
        x = X(yr); up = i % 2 == 0; yy = y - 150 if up else y + 150
        with Pen((x - 16, min(y, yy) - 16, x + 16, max(y, yy) + 16)).on(img) as p: p.line([(x, y), (x, lerp(y, yy + (60 if up else -60), ease(k)))], CREAM, 3); p.ell((x - 11, y - 11, x + 11, y + 11), CREAM, 3)
        plate(img, x, yy, rows, k, pad=16)


# ------------------------------------------------------------------ small props
def pill_bottle(img, x, y, s=1.0, c="#d88a3a", label=True):
    """A plain medicine bottle: no name, no brand."""
    with Pen((x - 80 * s, y - 230 * s, x + 80 * s, y + 10 * s)).on(img) as p:
        p.rbox((x - 62 * s, y - 170 * s, x + 62 * s, y), 16 * s, c, 4); p.rect((x + 30 * s, y - 166 * s, x + 58 * s, y - 4 * s), shade(c, .78), 0); p.rbox((x - 62 * s, y - 170 * s, x + 62 * s, y), 16 * s, None, 4)
        p.rbox((x - 70 * s, y - 214 * s, x + 70 * s, y - 166 * s), 8 * s, "#f3ead8", 4)
        if label:
            p.rect((x - 62 * s, y - 128 * s, x + 62 * s, y - 44 * s), "#f3ead8", 3)
            for i in range(3): p.line([(x - 44 * s, y - (108 - i * 20) * s), (x + (40 - i * 18) * s, y - (108 - i * 20) * s)], (120, 108, 88), 4 * s)


def pills(img, x, y, s=1.0, n=3):
    with Pen((x - 120 * s, y - 40 * s, x + 120 * s, y + 40 * s)).on(img) as p:
        for i in range(n):
            px = x + (i - (n - 1) / 2) * 62 * s; py = y + (i % 2) * 10 * s
            p.rbox((px - 26 * s, py - 12 * s, px + 26 * s, py + 12 * s), 12 * s, "#f3ead8", 3); p.rbox((px, py - 12 * s, px + 26 * s, py + 12 * s), 12 * s, ("#7fb4e8", "#e8907a", "#f2c14a")[i % 3], 3)


def breath_ring(img, x, y, r, k, color=TEAL, w=6):
    """A ring that grows with the in-breath and shrinks with the out-breath; k: -1 (out) to 1 (in)."""
    rr = r * (1 + .22 * k)
    with Pen((x - rr - 14, y - rr - 14, x + rr + 14, y + rr + 14)).on(img) as p: p.ell((x - rr, y - rr, x + rr, y + rr), None, w, color)


def person_icons(img, n, lit, box=(420, 300, 1500, 760), cols=10, on=AMB, off=(70, 74, 86), k=1.0):
    """n small figures in rows; the first `lit` of them (a fraction is allowed) are coloured: 'one in six', 'four in ten'."""
    x0, y0, x1, y1 = box; rows = math.ceil(n / cols); dx = (x1 - x0) / cols; dy = (y1 - y0) / rows; s = min(dx * .42, dy * .37)
    with Pen((x0 - 10, y0 - 10, x1 + 10, y1 + 10)).on(img) as p:
        for i in range(n):
            if i / n > k: break
            cx = x0 + (i % cols + .5) * dx; cy = y0 + (i // cols + .5) * dy; c = on if i < lit else off
            p.ell((cx - s * .34, cy - s, cx + s * .34, cy - s * .32), c, 3); p.rbox((cx - s * .5, cy - s * .24, cx + s * .5, cy + s), s * .3, c, 3)
