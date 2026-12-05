"""The whiteboard engine: a board, a marker, and drawings that draw themselves.

A film is a list of Boards. On a Board you draw with a marker: every call adds strokes, and every stroke has a start time
and a length in time. The frame at second T shows each stroke as far as the marker has got, with the hand at the leading
point. Nothing is kept between frames: the wobble of each stroke is seeded by its number, so it is the same on every frame.

    from wb import *
    from sfkit import line, word

    b = Board()                                             # the first board starts at second 0
    r = b.text("How a kite flies", (960, 160), 84, align="c", at=line(0) + .2, dur=1.6)
    b.underline(r, color=RED)                               # no `at`: it follows straight on from the stroke before
    b.put(icons.kite, (500, 560), 380, at=word("kite"), dur=1.8)
    b.arrow((760, 520), (1100, 420), at=word("wind"), dur=.6, color=BLUE)
    b2 = Board(start=b.wipe(at=line(2) - .9))               # an eraser sweep; the next board starts when it ends
    run_film([b, b2], cast=sheet)

Coordinates are pixels on a 1920 x 1080 board, x to the right, y down. Times are seconds of the film.

Timing: `at=` is when a drawing starts and `dur=` how long the marker takes over it. Leave `at` out and the drawing starts when
the one before it ended (`b.cursor`). There is one hand: a drawing whose `at` falls while the one before it is still being
drawn waits for it to finish (and is reported as late if it waits more than a third of a second). Leave `dur` out and the marker moves at `b.speed` pixels a second. Every drawing call
returns a Ref: its box (`x0 y0 x1 y1 cx cy w h`), its times (`t0`, `t1`), and points to hang arrows on (`left right top bottom`).

Drawing        line  path  curve  poly  rect  rrect  circle  ellipse  arc  dot  dashed  arrow  zigzag  hatch
Writing        text  (letters are strokes too: see hand.py)   measure(text, size)
Marking up     underline  box  ring  highlight  cross  strike  shade  bubble  brace
Charts         axes  plot  bars
Pictures       put(fn, (x, y), size, ...)   fn draws in a 100-unit box centred on (0, 0): see icons.py
Grouping       with b.group(at, dur): ...   several calls as one drawing that takes `dur` in all
               with b.at((x, y), scale, rot, flip): ...   draw in a moved, scaled, turned frame
Board changes  b.wipe(at, dur) -> end time   Board(start=t, enter="slide")   the camera slides to a fresh board
The film       run_film(boards, cast=sheet, hand="hand" | "marker" | "none")   icon_sheet(title, items)   drawing_spans(boards)
               problems(boards): overlapping drawings, drawings off the board or outside their board's time (printed with every still)
"""
import bisect, math, zlib
from contextlib import contextmanager
import numpy as np
from PIL import Image, ImageChops, ImageDraw
import sfkit
from sfkit import ease
import hand as _hand

W, H = 1920, 1080
SS = 2                                         # everything is drawn at twice the size and shrunk, which smooths the lines

INK = (28, 28, 34)
RED = (212, 44, 40)
BLUE = (30, 88, 200)
GREEN = (30, 138, 76)
ORANGE = (232, 120, 20)
GREY = (128, 130, 138)
YELLOW = (255, 234, 84)                         # highlighters: these multiply with what is under them, so ink stays black
HI_BLUE = (186, 224, 255)
HI_PINK = (255, 204, 214)
HI_GREEN = (196, 240, 188)
HI_ORANGE = (255, 220, 170)
PAPER = (247, 246, 240)

_REST = (0.55, 0.835)                           # the direction the arm lies in, from the marker's tip (down and to the right)
HOP = 1.0                                       # a gap between strokes shorter than this and the hand glides across; longer and it leaves
LEAVE = 0.42
HAND_SIZE = 0.8                                # how big the hand and its marker are drawn


def clamp(x, a, b): return a if x < a else b if x > b else x


def lerp(a, b, k): return a + (b - a) * k


def measure(s, size):
    """The width in pixels of the widest line of this writing at this size."""
    return max(_hand.measure(l, size) for l in str(s).split("\n"))


def spline(pts, closed=False, n=10):
    """A smooth curve through the points (Catmull-Rom), as a dense list of points."""
    p = [tuple(map(float, q)) for q in pts]
    if len(p) < 3: return p
    q = ([p[-1]] + p + [p[0], p[1]]) if closed else ([p[0]] + p + [p[-1]])
    out = []
    for i in range(1, len(q) - 2):
        p0, p1, p2, p3 = q[i - 1], q[i], q[i + 1], q[i + 2]
        for k in range(n):
            t = k / n; t2 = t * t; t3 = t2 * t
            out.append(tuple(0.5 * (2 * p1[j] + (-p0[j] + p2[j]) * t + (2 * p0[j] - 5 * p1[j] + 4 * p2[j] - p3[j]) * t2 + (-p0[j] + 3 * p1[j] - 3 * p2[j] + p3[j]) * t3) for j in (0, 1)))
    out.append(q[-2] if not closed else q[1])
    return out


def arc_pts(c, rx, ry, a0, a1, rot=0.0):
    """Points along an arc of an ellipse. Angles in degrees as seen on the board: 0 = right, 90 = down, 180 = left, 270 = up."""
    n = max(4, int(abs(a1 - a0) / 9) + 1); cr, sr = math.cos(math.radians(rot)), math.sin(math.radians(rot)); out = []
    for i in range(n + 1):
        a = math.radians(a0 + (a1 - a0) * i / n); x, y = rx * math.cos(a), ry * math.sin(a)
        out.append((c[0] + x * cr - y * sr, c[1] + x * sr + y * cr))
    return out


# ------------------------------------------------------------------------------------------------------------- one stroke

class Stroke:
    """One touch of the marker: a path, a width, a colour, and when it starts and ends."""
    __slots__ = ("raw", "width", "color", "kind", "seed", "wob", "tool", "t0", "t1", "bb", "len", "wt", "P", "boxes", "n")

    def __init__(self, raw, width, color, kind, seed, wob, tool):
        self.raw = raw; self.width = width; self.color = tuple(color); self.kind = kind; self.seed = seed; self.wob = wob; self.tool = tool
        self.t0 = self.t1 = 0.0; pad = width / 2 + 2
        self.bb = (raw[:, 0].min() - pad, raw[:, 1].min() - pad, raw[:, 0].max() + pad, raw[:, 1].max() + pad)
        self.len = float(np.hypot(np.diff(raw[:, 0]), np.diff(raw[:, 1])).sum()); self.wt = max(self.len, 16.0) * (0.5 if kind != "ink" else 1.0)
        self.P = None

    def prep(self):
        """Work out the dense, wobbly path once (per process). Seeded, so every process and every frame gets the same one."""
        p = self.raw * SS; d = np.hypot(np.diff(p[:, 0]), np.diff(p[:, 1])); c = np.concatenate([[0.0], np.cumsum(d)]); L = float(c[-1])
        ink = self.kind == "ink"; step = 2.0 if ink else 10.0; n = max(2, int(L / step) + 2); u = np.linspace(0, L, n)
        keep = np.concatenate([[True], d > 1e-9]); c2, p2 = c[keep], p[keep]
        x = np.interp(u, c2, p2[:, 0]); y = np.interp(u, c2, p2[:, 1]); rng = np.random.default_rng(self.seed)
        if self.wob and L > 10:
            a = self.wob * SS; fade = np.minimum(1.0, np.minimum(u, L - u) / (14.0 * SS) + 0.35)          # the ends stay near where they were aimed
            for wl, k in ((120.0 * SS, 1.0), (47.0 * SS, 0.5)):
                x += a * k * fade * np.sin(u * 2 * np.pi / wl + rng.uniform(0, 6.283)); y += a * k * fade * np.sin(u * 2 * np.pi / wl + rng.uniform(0, 6.283))
        r = np.full(n, self.width * SS / 2.0)
        if ink:
            r = r * (1 + 0.11 * np.sin(u * 2 * np.pi / (150.0 * SS) + rng.uniform(0, 6.283)) + 0.06 * np.sin(u * 2 * np.pi / (37.0 * SS) + rng.uniform(0, 6.283)))
            if L > 24 * SS:                                                    # the marker lands a little light and flicks off lighter
                r = r * np.minimum(1.0, 0.72 + u / (10.0 * SS) * 0.28) * np.minimum(1.0, 0.6 + (L - u) / (16.0 * SS) * 0.4)
            self.boxes = [(x[i] - r[i], y[i] - r[i], x[i] + r[i], y[i] + r[i]) for i in range(n)]
        self.P = np.stack([x, y], 1); self.n = n

    def count(self, f):
        return self.n if f >= 1 else max(1, int(f * self.n))

    def point(self, T):
        """Where the marker is at time T, on the board (1920 x 1080)."""
        if self.P is None: self.prep()
        f = clamp((T - self.t0) / max(1e-6, self.t1 - self.t0), 0, 1)
        if self.kind == "erase":
            raw = self.raw; seg = np.hypot(np.diff(raw[:, 0]), np.diff(raw[:, 1])); c = np.concatenate([[0.0], np.cumsum(seg)]); u = f * c[-1]
            return (float(np.interp(u, c, raw[:, 0])), float(np.interp(u, c, raw[:, 1])))
        x, y = self.P[self.count(f) - 1]
        return (x / SS, y / SS)

    def draw(self, im, d, f=1.0):
        if self.P is None: self.prep()
        k = self.count(f)
        if self.kind == "ink":
            col = self.color
            for bx in self.boxes[:k]: d.ellipse(bx, fill=col)
            return
        w = int(self.width * SS)
        if self.kind == "erase":                                               # the eraser: fat straight sweeps, rounded where it turns and where it is now
            raw = self.raw * SS; seg = np.hypot(np.diff(raw[:, 0]), np.diff(raw[:, 1])); go = max(0.0, min(1.0, f)) * float(seg.sum()); pts = [tuple(raw[0])]
            for i, L in enumerate(seg):
                if go >= L: pts.append(tuple(raw[i + 1])); go -= L
                else: pts.append((raw[i][0] + (raw[i + 1][0] - raw[i][0]) * go / max(L, 1e-9), raw[i][1] + (raw[i + 1][1] - raw[i][1]) * go / max(L, 1e-9))); break
            for a, b in zip(pts, pts[1:]): d.line([a, b], fill=(255, 255, 255), width=w)
            for q in pts: d.ellipse((q[0] - w / 2, q[1] - w / 2, q[0] + w / 2, q[1] + w / 2), fill=(255, 255, 255))
            return
        pts = [tuple(q) for q in self.P[:k]]
        if len(pts) < 2: pts = pts + [(pts[0][0] + 1, pts[0][1])]
        xs = [q[0] for q in pts]; ys = [q[1] for q in pts]                     # a highlighter: multiply it in, so it never hides ink
        x0, y0 = max(0, int(min(xs) - w)), max(0, int(min(ys) - w)); x1, y1 = min(im.width, int(max(xs) + w) + 1), min(im.height, int(max(ys) + w) + 1)
        if x1 <= x0 or y1 <= y0: return
        tmp = Image.new("RGB", (x1 - x0, y1 - y0), (255, 255, 255)); td = ImageDraw.Draw(tmp)
        td.line([(q[0] - x0, q[1] - y0) for q in pts], fill=self.color, width=w, joint="curve")
        im.paste(ImageChops.multiply(im.crop((x0, y0, x1, y1)), tmp), (x0, y0))


class Ref:
    """What a drawing call gives back: where the drawing is and when it is drawn."""

    def __init__(self, strokes=None, bb=None):
        self.strokes = strokes if strokes is not None else []; self._bb = bb

    @property
    def bbox(self):
        if self._bb: return self._bb
        if not self.strokes: return (0, 0, 0, 0)
        return (min(s.bb[0] for s in self.strokes), min(s.bb[1] for s in self.strokes), max(s.bb[2] for s in self.strokes), max(s.bb[3] for s in self.strokes))

    x0 = property(lambda s: s.bbox[0]); y0 = property(lambda s: s.bbox[1]); x1 = property(lambda s: s.bbox[2]); y1 = property(lambda s: s.bbox[3])
    w = property(lambda s: s.bbox[2] - s.bbox[0]); h = property(lambda s: s.bbox[3] - s.bbox[1])
    cx = property(lambda s: (s.bbox[0] + s.bbox[2]) / 2); cy = property(lambda s: (s.bbox[1] + s.bbox[3]) / 2)
    t0 = property(lambda s: min(x.t0 for x in s.strokes)); t1 = property(lambda s: max(x.t1 for x in s.strokes)); end = t1
    left = property(lambda s: (s.x0 - 16, s.cy)); right = property(lambda s: (s.x1 + 16, s.cy))
    top = property(lambda s: (s.cx, s.y0 - 16)); bottom = property(lambda s: (s.cx, s.y1 + 16)); center = property(lambda s: (s.cx, s.cy))


def _prim(fn):
    """Make a drawing method take `at=` and `dur=` and give back a Ref."""
    def wrap(self, *a, at=None, dur=None, **k):
        with self.group(at, dur) as r:
            bb = fn(self, *a, **k)
        if isinstance(bb, tuple) and len(bb) == 4: r._bb = bb
        return r
    wrap.__name__ = fn.__name__; wrap.__doc__ = fn.__doc__
    return wrap


# ------------------------------------------------------------------------------------------------------------- the board

class Board:
    """One board of drawings. `start` is the second it appears (the first board: 0). enter="slide" makes the camera slide to it
    from the board before, over `slide` seconds; otherwise it simply replaces it (wipe the one before with b.wipe first)."""
    LIFT = 26.0                                 # how much time (as pixels of travel) a pen lift between two strokes takes

    def __init__(self, start=0.0, enter="cut", slide=0.7, seed=1, width=5.0, speed=1000.0, color=INK):
        self.start = float(start); self.enter = enter; self.slide = slide; self.seed = seed; self.width = width; self.speed = speed; self.color = color
        self.strokes = []; self.cursor = self.start + (slide if enter == "slide" else 0.0)
        self._g = None; self._groups = []; self.late = []; self._m = np.eye(3); self._sc = 1.0; self._wk = 1.0; self._n = 0; self._sorted = None; self._cache = None
        self.rng = np.random.default_rng(seed * 7919 + 13)

    # ---- time and place ----
    @contextmanager
    def group(self, at=None, dur=None):
        """Everything drawn inside is one drawing: it starts at `at` (or when the drawing before ended) and takes `dur` seconds
        in all, shared out by how far the marker travels. A group inside a group is simply part of it."""
        if self._g is not None:
            a = len(self._g); r = Ref(); yield r; r.strokes = self._g[a:]; return
        self._g = []; r = Ref()
        try: yield r
        finally:
            items, self._g = self._g, None
            if items:
                t = self.cursor if at is None else float(at); total = sum(s.wt for s in items) + self.LIFT * (len(items) - 1)
                if at is not None and self._groups and self._groups[-1][0] <= t < self.cursor:        # one hand: wait until it is free
                    if self.cursor - t > 0.35: self.late.append((t, self.cursor))
                    t = self.cursor
                t = max(t, self.start + (self.slide if self.enter == "slide" and at is None else 0.0)) if not self._groups else t; t_start = t
                if dur is None: dur = total / self.speed
                for s in items:
                    s.t0 = t; s.t1 = t + max(1e-3, dur * s.wt / total); t += dur * (s.wt + self.LIFT) / total
                self.cursor = t_start + dur; r.strokes = items; self._groups.append((items[0].t0, items[-1].t1, items))
                self.strokes += items; self._sorted = None; self._cache = None

    def wait(self, seconds):
        """Leave the marker still for a moment before the next drawing that has no `at`."""
        self.cursor += seconds; return self.cursor

    @contextmanager
    def at(self, pos, scale=1.0, rot=0.0, flip=False):
        """Draw in a frame moved to `pos`, made `scale` times bigger, turned `rot` degrees clockwise, and mirrored if `flip`."""
        old = (self._m, self._sc, self._wk); c, s = math.cos(math.radians(rot)), math.sin(math.radians(rot)); fx = -1.0 if flip else 1.0
        m = np.array([[c * scale * fx, -s * scale, pos[0]], [s * scale * fx, c * scale, pos[1]], [0, 0, 1.0]])
        self._m = old[0] @ m; self._sc = old[1] * scale
        if scale != 1.0: self._wk = clamp(math.sqrt(self._sc * 100 / 190.0), 0.45, 1.3)          # small pictures get a finer line, big ones a fatter one
        try: yield
        finally: self._m, self._sc, self._wk = old

    def _add(self, pts, width=None, color=None, kind="ink", wobble=1.0, tool="pen", absolute=False):
        p = np.asarray(pts, float).reshape(-1, 2)
        if len(p) == 1: p = np.vstack([p, p + 0.3])
        p = p @ self._m[:2, :2].T + self._m[:2, 2]
        w = (self.width if width is None else width) * (1.0 if absolute else self._wk)
        self._n += 1; st = Stroke(p, w, self.color if color is None else color, kind, zlib.crc32(b"%d:%d" % (self.seed, self._n)), wobble * self._wk, tool)
        self._g.append(st); return st

    def put(self, fn, pos, size=200, at=None, dur=None, rot=0.0, flip=False, **kw):
        """Draw a picture: fn(board, **kw) draws in a box 100 units across centred on (0, 0); here it is `size` pixels across at `pos`."""
        with self.group(at, dur) as r, self.at(pos, size / 100.0, rot, flip):
            fn(self, **kw)
        return r

    # ---- lines and shapes ----
    @_prim
    def path(self, pts, color=None, width=None, wobble=1.0, closed=False):
        """A line through the points, corners kept."""
        pts = list(pts); self._add(pts + [pts[0]] if closed else pts, width, color, wobble=wobble)

    poly = path

    @_prim
    def curve(self, pts, color=None, width=None, wobble=1.0, closed=False):
        """A smooth line through the points."""
        self._add(spline(pts, closed), width, color, wobble=wobble)

    @_prim
    def line(self, p0, p1, color=None, width=None, wobble=1.0):
        self._add([p0, p1], width, color, wobble=wobble)

    @_prim
    def dashed(self, p0, p1, color=None, width=None, dash=22, gap=16):
        L = math.hypot(p1[0] - p0[0], p1[1] - p0[1]); n = max(1, int((L + gap) / (dash + gap)))
        for i in range(n):
            a = i * (dash + gap) / L; b = min(1.0, a + dash / L)
            self._add([(lerp(p0[0], p1[0], a), lerp(p0[1], p1[1], a)), (lerp(p0[0], p1[0], b), lerp(p0[1], p1[1], b))], width, color, wobble=0.4)

    @_prim
    def rect(self, x0, y0, x1, y1, color=None, width=None):
        """A box drawn by hand in one go: the corners do not quite meet."""
        j = lambda: float(self.rng.uniform(-2.5, 2.5)) / max(0.3, self._sc)
        self._add([(x0 + j(), y0 + j()), (x1 + j(), y0 + j()), (x1 + j(), y1 + j()), (x0 + j(), y1 + j()), (x0 + j(), y0 - 5 / max(0.3, self._sc))], width, color)

    @_prim
    def rrect(self, x0, y0, x1, y1, r=18, color=None, width=None):
        """A box with rounded corners."""
        r = min(r, (x1 - x0) / 2, (y1 - y0) / 2)
        p = [(x0 + r, y0), (x1 - r, y0)] + arc_pts((x1 - r, y0 + r), r, r, 270, 360) + arc_pts((x1 - r, y1 - r), r, r, 0, 90) + arc_pts((x0 + r, y1 - r), r, r, 90, 180) + arc_pts((x0 + r, y0 + r), r, r, 180, 275)
        self._add(p + [(x0 + r + 6, y0 - 1)], width, color)

    @_prim
    def ellipse(self, c, rx, ry, color=None, width=None, rot=0.0, start=-110):
        """An ellipse drawn by hand: it runs a little past where it began and does not quite close."""
        k = float(self.rng.uniform(0.02, 0.045)); pts = arc_pts((0, 0), 1, 1, start, start + 385)
        n = len(pts); out = []; cr, sr = math.cos(math.radians(rot)), math.sin(math.radians(rot))
        for i, (x, y) in enumerate(pts):
            g = 1 - k / 2 + k * i / (n - 1); px, py = x * rx * g, y * ry * g
            out.append((c[0] + px * cr - py * sr, c[1] + px * sr + py * cr))
        self._add(out, width, color)

    def circle(self, c, r, color=None, width=None, at=None, dur=None, start=-110):
        return self.ellipse(c, r, r, color=color, width=width, start=start, at=at, dur=dur)

    @_prim
    def arc(self, c, r, a0, a1, color=None, width=None, ry=None):
        """Part of a circle (or of an ellipse with ry). Angles as on the board: 0 = right, 90 = down, 180 = left, 270 = up."""
        self._add(arc_pts(c, r, r if ry is None else ry, a0, a1), width, color)

    @_prim
    def dot(self, p, r=6, color=None):
        """A filled dot, scribbled round and round."""
        n = max(6, int(r * 2.2)); self._add([(p[0] + math.cos(i * 0.9) * r * 0.55 * i / n, p[1] + math.sin(i * 0.9) * r * 0.55 * i / n) for i in range(n + 1)], max(2.0, r * 0.9 * self._sc), color, wobble=0, absolute=True)

    @_prim
    def zigzag(self, p0, p1, amp=10, n=6, color=None, width=None):
        """A zigzag from p0 to p1 (a spring, a scribble, a jolt)."""
        dx, dy = p1[0] - p0[0], p1[1] - p0[1]; L = math.hypot(dx, dy) or 1; nx, ny = -dy / L, dx / L; pts = [p0]
        for i in range(1, n * 2): k = i / (n * 2); s = amp * (1 if i % 2 else -1); pts.append((p0[0] + dx * k + nx * s, p0[1] + dy * k + ny * s))
        self._add(pts + [p1], width, color, wobble=0.5)

    @_prim
    def arrow(self, p0, p1, color=None, width=None, bend=0.0, head=None, both=False):
        """An arrow that grows from p0 to p1. bend curves it (0.2 is a gentle bow to the left of its direction, negative to the right)."""
        dx, dy = p1[0] - p0[0], p1[1] - p0[1]; L = math.hypot(dx, dy) or 1
        if bend:
            cx, cy = (p0[0] + p1[0]) / 2 + dy * bend, (p0[1] + p1[1]) / 2 - dx * bend
            pts = [((1 - t) ** 2 * p0[0] + 2 * t * (1 - t) * cx + t * t * p1[0], (1 - t) ** 2 * p0[1] + 2 * t * (1 - t) * cy + t * t * p1[1]) for t in [i / 16 for i in range(17)]]
        else: pts = [p0, p1]
        self._add(pts, width, color); h = head or clamp(L * 0.2, 14, 30)
        for a, b in ([(pts[-2], pts[-1])] + ([(pts[1], pts[0])] if both else [])):
            ang = math.atan2(b[1] - a[1], b[0] - a[0])
            self._add([(b[0] - h * math.cos(ang - 0.48), b[1] - h * math.sin(ang - 0.48)), b, (b[0] - h * math.cos(ang + 0.48), b[1] - h * math.sin(ang + 0.48))], width, color, wobble=0.3)

    @_prim
    def hatch(self, pts, color=None, width=3.0, spacing=13, angle=-45):
        """Shade the inside of a shape (its corner points) with slanted pencil lines."""
        a = math.radians(angle); c, s = math.cos(a), math.sin(a); q = [(x * c + y * s, -x * s + y * c) for x, y in pts]; ys = [p[1] for p in q]; y = min(ys) + spacing * 0.6; k = 0
        while y < max(ys):
            xs = []
            for i in range(len(q)):
                (xa, ya), (xb, yb) = q[i], q[(i + 1) % len(q)]
                if (ya <= y < yb) or (yb <= y < ya): xs.append(xa + (y - ya) * (xb - xa) / (yb - ya))
            xs.sort()
            for i in range(0, len(xs) - 1, 2):
                e = [(xs[i] + 2, y), (xs[i + 1] - 2, y)]
                if xs[i + 1] - xs[i] > 5: self._add([(x * c - yy * s, x * s + yy * c) for x, yy in (e if k % 2 == 0 else e[::-1])], width, color, wobble=0.5)
            y += spacing; k += 1

    # ---- writing ----
    @_prim
    def text(self, s, pos, size=56, color=None, align="l", width=None, slant=0.09, leading=1.3):
        """Handwriting that writes itself. `pos` is the left end of the baseline (align "c": its middle, "r": its right end);
        capitals are 0.7 x size tall. New lines with \\n. With no `dur` it is written at about a dozen letters a second."""
        lines = str(s).split("\n"); u = size / 10.0; px = size * self._sc
        w = width if width is not None else clamp(px / 11.5, 2.4, 9.0) / self._wk; wob = clamp(px / 90.0, 0.25, 1.0); n0 = len(self._g); x_lo = 1e9; x_hi = -1e9
        for li, text in enumerate(lines):
            tw = _hand.measure(text, size); x = pos[0] - (tw / 2 if align == "c" else tw if align == "r" else 0); y = pos[1] + li * size * leading
            x_lo = min(x_lo, x); x_hi = max(x_hi, x + tw)
            for ch in text:
                gl = _hand.GLYPHS.get(ch)
                if gl is None: x += _hand.SPACE * u; continue
                adv, strokes = gl; dy = float(self.rng.uniform(-0.16, 0.16)) * u; k = float(self.rng.uniform(0.96, 1.05)); sl = slant + float(self.rng.uniform(-0.03, 0.03))
                for st in strokes:
                    self._add([(x + (gx + sl * gy) * u * k, y + dy - gy * u * k) for gx, gy in st], w, color, wobble=wob)
                x += (adv + _hand.GAP) * u
        return (x_lo, pos[1] - 0.7 * size, x_hi, pos[1] + (len(lines) - 1) * size * leading + 0.06 * size)

    # ---- marking up something already drawn (r is a Ref, or a box (x0, y0, x1, y1)) ----
    @staticmethod
    def _bb(r): return r.bbox if isinstance(r, Ref) else tuple(r)

    @_prim
    def underline(self, r, color=RED, width=None, gap=12, double=False, wavy=False):
        x0, y0, x1, y1 = self._bb(r); y = y1 + gap
        if wavy: self._add(spline([(lerp(x0, x1, i / 8), y + (5 if i % 2 else -3)) for i in range(9)]), width, color)
        else: self._add([(x0 - 6, y + 2), (x1 + 8, y - 2)], width, color, wobble=1.4)
        if double: self._add([(x1 + 2, y + 11), (x0 + 4, y + 13)], width, color, wobble=1.4)

    @_prim
    def box(self, r, color=RED, width=None, pad=18):
        x0, y0, x1, y1 = self._bb(r); j = lambda: float(self.rng.uniform(-3, 3))
        self._add([(x0 - pad + j(), y0 - pad + j()), (x1 + pad + j(), y0 - pad + j()), (x1 + pad + j(), y1 + pad + j()), (x0 - pad + j(), y1 + pad + j()), (x0 - pad + j(), y0 - pad - 7)], width, color)

    @_prim
    def ring(self, r, color=RED, width=None, pad=22):
        """Circle something (an ellipse round its box)."""
        x0, y0, x1, y1 = self._bb(r); rx, ry = (x1 - x0) / 2 * 1.2 + pad, (y1 - y0) / 2 * 1.25 + pad; c = ((x0 + x1) / 2, (y0 + y1) / 2); k = float(self.rng.uniform(0.03, 0.05))
        pts = arc_pts((0, 0), 1, 1, -150, 240); n = len(pts)
        self._add([(c[0] + x * rx * (1 - k + 2 * k * i / n), c[1] + y * ry * (1 - k + 2 * k * i / n)) for i, (x, y) in enumerate(pts)], width, color)

    @_prim
    def highlight(self, r, color=YELLOW, pad=8):
        """A highlighter swipe behind writing (it multiplies, so the writing stays dark)."""
        x0, y0, x1, y1 = self._bb(r); h = (y1 - y0) + pad * 2
        self._add([(x0 - pad + h * 0.3, (y0 + y1) / 2 + 3), (x1 + pad - h * 0.3, (y0 + y1) / 2 - 3)], h * self._sc, color, kind="hi", wobble=1.5, absolute=True)

    @_prim
    def shade(self, r, color=YELLOW, width=34, pad=-6):
        """Colour a box in with a fat marker, in one back-and-forth scribble."""
        x0, y0, x1, y1 = self._bb(r); x0 -= pad; y0 -= pad; x1 += pad; y1 += pad; w = min(width, max(8, (y1 - y0) * 0.9), max(8, (x1 - x0) * 0.9))
        n = max(1, int(math.ceil((y1 - y0 - w) / (w * 0.75))) + 1); pts = []
        for i in range(n):
            y = y0 + w / 2 + (y1 - y0 - w) * (i / (n - 1) if n > 1 else 0.5); row = [(x0 + w / 2, y), (x1 - w / 2, y)]; pts += row if i % 2 == 0 else row[::-1]
        self._add(pts, w * self._sc, color, kind="hi", wobble=1.2, absolute=True)

    @_prim
    def cross(self, r, color=RED, width=None, pad=6):
        """A big X over something."""
        x0, y0, x1, y1 = self._bb(r); self._add([(x0 - pad, y0 - pad), (x1 + pad, y1 + pad)], width, color, wobble=1.5); self._add([(x1 + pad, y0 - pad), (x0 - pad, y1 + pad)], width, color, wobble=1.5)

    @_prim
    def strike(self, r, color=RED, width=None):
        """A line through writing."""
        x0, y0, x1, y1 = self._bb(r); self._add([(x0 - 10, (y0 + y1) / 2 + 4), (x1 + 10, (y0 + y1) / 2 - 4)], width, color, wobble=1.5)

    @_prim
    def bubble(self, x0, y0, x1, y1, tail=None, color=None, width=None, r=26):
        """A speech bubble; `tail` is the point its tail reaches to: below the box, or to its left at the box's height."""
        r = min(r, (x1 - x0) / 2, (y1 - y0) / 2); p = [(x0 + r, y0), (x1 - r, y0)] + arc_pts((x1 - r, y0 + r), r, r, 270, 360) + arc_pts((x1 - r, y1 - r), r, r, 0, 90)
        if tail and tail[1] > y1: tx = clamp(tail[0], x0 + r + 30, x1 - r - 30); p += [(tx + 26, y1), tail, (tx - 14, y1)]
        p += arc_pts((x0 + r, y1 - r), r, r, 90, 180)
        if tail and tail[1] <= y1 and tail[0] < x0: ty = clamp(tail[1], y0 + r + 18, y1 - r - 18); p += [(x0, ty + 16), tail, (x0, ty - 16)]
        p += arc_pts((x0 + r, y0 + r), r, r, 180, 270) + [(x0 + r + 8, y0 - 1)]
        self._add(p, width, color)

    @_prim
    def brace(self, p0, p1, depth=22, color=None, width=None):
        """A curly brace from p0 to p1, bulging to the left of that direction."""
        dx, dy = p1[0] - p0[0], p1[1] - p0[1]; nx, ny = dy, -dx; L = math.hypot(dx, dy) or 1; nx, ny = nx / L * depth, ny / L * depth
        f = lambda k, d: (p0[0] + dx * k + nx * d, p0[1] + dy * k + ny * d)
        self._add(spline([f(0, 0), f(.04, .45), f(.25, .5), f(.46, .6), f(.5, 1), f(.54, .6), f(.75, .5), f(.96, .45), f(1, 0)]), width, color)

    # ---- charts ----
    @_prim
    def axes(self, origin, w, h, xlabel=None, ylabel=None, color=None, size=48):
        """Two axes from `origin` (the bottom left corner): `h` up and `w` to the right, with small labels."""
        ox, oy = origin; self.arrow((ox, oy + 8), (ox, oy - h), color=color, head=16); self.arrow((ox - 8, oy), (ox + w, oy), color=color, head=16)
        if ylabel: self.text(ylabel, (ox + 24, oy - h + size * 0.5), size, color=color)
        if xlabel: self.text(xlabel, (ox + w, oy + size * 1.2), size, color=color, align="r")

    @_prim
    def plot(self, pts, color=RED, width=6):
        """A smooth curve through the points of a chart."""
        self._add(spline(pts), width, color, wobble=0.6)

    @_prim
    def bars(self, origin, values, bar=60, gap=30, unit=1.0, colors=(HI_BLUE,), outline=None):
        """Bars standing on `origin` (bottom left): each `value * unit` pixels tall, outlined and then coloured in."""
        ox, oy = origin
        for i, v in enumerate(values):
            x = ox + gap + i * (bar + gap); bb = (x, oy - v * unit, x + bar, oy)
            self._add([(x, oy), (x + 1, oy - v * unit), (x + bar, oy - v * unit + 1), (x + bar, oy)], None, outline); self.shade(bb, colors[i % len(colors)], pad=-5)

    # ---- the end of a board ----
    def wipe(self, at, dur=0.9):
        """An eraser sweeps the board clean, starting at `at`. Returns when it ends: start the next board then."""
        w = 470; n = int(math.ceil((W + 200) / (w * 0.86))); pts = []
        for i in range(n):
            x = -60 + w * 0.43 + i * w * 0.86; col = [(x - 50, H * 0.2), (x + 50, H * 0.8)]; pts += col if i % 2 == 0 else col[::-1]
        with self.group(at, dur) as r: self._add(pts, w, (255, 255, 255), kind="erase", wobble=3.0, tool="eraser", absolute=True)
        return r.t1

    # ---- drawing a frame ----
    def _order(self):
        if self._sorted is None:
            self._sorted = sorted(self.strokes, key=lambda s: s.t0); hs = [s for s in self._sorted if s.tool]
            self._hs = hs; self._ht0 = [s.t0 for s in hs]; self._last = []; best = -1
            for i, s in enumerate(hs):
                if best < 0 or s.t1 >= hs[best].t1: best = i
                self._last.append(best)
        return self._sorted

    def layer(self, T):
        """The board's ink at time T, at SS times the size, on white. Strokes that are finished are kept from frame to frame."""
        S = self._order(); k = 0
        while k < len(S) and S[k].t1 <= T: k += 1
        c = self._cache
        if c is None or c[0] > k: c = [0, Image.new("RGB", (W * SS, H * SS), (255, 255, 255))]
        if k > c[0]:
            d = ImageDraw.Draw(c[1])
            for s in S[c[0]:k]: s.draw(c[1], d)
            c[0] = k
        self._cache = c; im = c[1].copy(); d = ImageDraw.Draw(im)
        for s in S[k:]:
            if s.t0 >= T: break
            s.draw(im, d, (T - s.t0) / max(1e-6, s.t1 - s.t0))
        return im

    def ink(self, T):
        return self.layer(T).reduce(SS)

    def tip(self, T):
        """Where the hand is at time T and what it holds: ((x, y), tool, colour), or None when it is off the board."""
        self._order(); hs = self._hs
        if not hs: return None
        i = bisect.bisect_right(self._ht0, T) - 1
        for j in range(i, max(-1, i - 8), -1):
            if hs[j].t1 > T: return hs[j].point(T), hs[j].tool, hs[j].color
        prev = hs[self._last[i]] if i >= 0 else None; nxt = hs[i + 1] if i + 1 < len(hs) else None
        rest = lambda p: (p[0] + _REST[0] * (H + 90 - p[1]) / _REST[1], H + 90)
        if prev and nxt and nxt.t0 - prev.t1 <= HOP:
            a, b = prev.point(prev.t1), nxt.point(nxt.t0); k = ease((T - prev.t1) / max(1e-6, nxt.t0 - prev.t1))
            return (lerp(a[0], b[0], k), lerp(a[1], b[1], k)), nxt.tool, nxt.color
        if prev and T - prev.t1 < LEAVE and (not nxt or T - prev.t1 <= nxt.t0 - T):
            a = prev.point(prev.t1); b = rest(a); k = ease((T - prev.t1) / LEAVE) ** 1.5
            return (lerp(a[0], b[0], k), lerp(a[1], b[1], k)), prev.tool, prev.color
        if nxt and nxt.t0 - T < LEAVE:
            b = nxt.point(nxt.t0); a = rest(b); k = 1 - (1 - ease(1 - (nxt.t0 - T) / LEAVE)) ** 1.5
            return (lerp(a[0], b[0], k), lerp(a[1], b[1], k)), nxt.tool, nxt.color
        return None

    @property
    def end(self):
        """When the last stroke on this board ends."""
        return max((s.t1 for s in self.strokes), default=self.start)


# ------------------------------------------------------------------------------------------------------------- paper and hand

_paper = {}


def paper():
    """The board itself: off-white with a faint mottle and grain, a touch darker toward the edges. Made once; it tiles sideways."""
    if not _paper:
        rng = np.random.default_rng(7); fy = np.fft.fftfreq(H)[:, None]; fx = np.fft.rfftfreq(W)[None, :]; r = np.hypot(fx, fy)
        low = np.fft.irfft2(np.fft.rfft2(rng.standard_normal((H, W))) * np.exp(-(r / 0.0035) ** 2), s=(H, W)); low /= low.std() + 1e-9
        grain = np.fft.irfft2(np.fft.rfft2(rng.standard_normal((H, W))) * np.exp(-(r / 0.18) ** 2), s=(H, W)); grain /= grain.std() + 1e-9
        tex = np.array(PAPER, float)[None, None, :] + (low * 2.0 + grain * 1.3)[:, :, None] * np.array([1.0, 1.0, 1.15])[None, None, :]
        yy, xx = np.mgrid[0:H, 0:W]; v = 1 - 0.11 * (((xx / W - 0.5) ** 2 + (yy / H - 0.5) ** 2) / 0.5) ** 1.4
        _paper["tex"] = tex; _paper["vig"] = v[:, :, None]
        _paper["still"] = Image.fromarray(np.clip(tex * v[:, :, None], 0, 255).astype(np.uint8))
    return _paper


def _capsule(d, p0, p1, w, fill, line=(40, 34, 36), lw=5):
    for ww, c in ((w + lw * 2, line), (w, fill)):
        d.line([p0, p1], fill=c, width=int(ww))
        for q in (p0, p1): d.ellipse((q[0] - ww / 2, q[1] - ww / 2, q[0] + ww / 2, q[1] + ww / 2), fill=c)


_sprites = {}
SKIN, SKIN_LINE, SLEEVE = (241, 200, 164), (92, 60, 48), (64, 92, 150)


def sprite(tool, color, hand="hand"):
    """The marker (or the eraser) and the hand that holds it, drawn once per colour. Returns (RGBA image, (tip x, tip y) in it)."""
    key = (tool, tuple(color), hand)
    if key in _sprites: return _sprites[key]
    S = 2; ox, oy = 150, 150; im = Image.new("RGBA", (1150 * S, 1420 * S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    ux, uy = _REST[0] / math.hypot(*_REST), _REST[1] / math.hypot(*_REST); nx, ny = -uy, ux
    P = lambda a, s: ((ox + a * ux + s * nx) * S, (oy + a * uy + s * ny) * S)                 # a: along the marker from its tip; s: sideways (+ = lower left)
    quad = lambda a0, a1, w0, w1, fill, line=(40, 34, 36): d.polygon([P(a0, -w0 / 2), P(a1, -w1 / 2), P(a1, w1 / 2), P(a0, w0 / 2)], fill=fill, outline=line, width=3 * S)
    if tool == "eraser":
        if hand == "hand":
            _capsule(d, P(150, 0), P(1500, -60), 150 * S, SLEEVE, lw=3 * S); _capsule(d, P(40, 0), P(160, 0), 132 * S, SKIN, SKIN_LINE, lw=3 * S)
        d.rounded_rectangle([(ox - 95) * S, (oy - 48) * S, (ox + 95) * S, (oy + 48) * S], radius=12 * S, fill=(70, 86, 120), outline=(40, 34, 36), width=3 * S)
        d.rounded_rectangle([(ox - 95) * S, (oy + 22) * S, (ox + 95) * S, (oy + 48) * S], radius=8 * S, fill=(232, 230, 222), outline=(40, 34, 36), width=3 * S)
        if hand == "hand":
            for k in range(4): _capsule(d, ((ox - 52 + k * 36) * S, (oy - 62) * S), ((ox - 58 + k * 36) * S, (oy - 2) * S), 30 * S, SKIN, SKIN_LINE, lw=3 * S)
    else:
        if hand == "hand":
            _capsule(d, P(330, -34), P(1560, -150), 150 * S, SLEEVE, lw=3 * S)                                       # the sleeve
            _capsule(d, P(214, -8), P(330, -30), 124 * S, SKIN, SKIN_LINE, lw=3 * S)                                 # the back of the hand
            for k, (a, s) in enumerate(((118, 44), (150, 58), (184, 62))): _capsule(d, P(a + 44, s - 26), P(a, s), 40 * S, SKIN, SKIN_LINE, lw=3 * S)   # curled fingers
        quad(34, 250, 30, 32, (250, 250, 250)); quad(250, 286, 32, 30, color)                                         # the barrel and its end
        quad(16, 34, 20, 30, (70, 70, 78)); d.polygon([P(0, 0), P(16, -9), P(16, 9)], fill=color, outline=(40, 34, 36), width=2 * S)   # the collar and the nib
        quad(60, 92, 31, 31, color)                                                                                   # a colour band
        if hand == "hand":
            _capsule(d, P(196, -40), P(92, -17), 40 * S, SKIN, SKIN_LINE, lw=3 * S)                                  # the first finger, along the barrel
            _capsule(d, P(210, 40), P(112, 16), 42 * S, SKIN, SKIN_LINE, lw=3 * S)                                   # the thumb
    im = im.reduce(S); k = HAND_SIZE
    if tool != "eraser" and k != 1: im = im.resize((int(im.width * k), int(im.height * k)), Image.LANCZOS); ox, oy = ox * k, oy * k
    _sprites[key] = (im, (ox, oy)); return _sprites[key]


def compose(ink, tip=None, hand="hand", shift=0):
    """The finished frame: ink on paper, and the hand over it."""
    p = paper()
    if shift: base = Image.fromarray(np.clip(np.roll(p["tex"], -int(shift), axis=1) * p["vig"], 0, 255).astype(np.uint8))
    else: base = p["still"]
    im = ImageChops.multiply(base, ink)
    if tip and hand != "none":
        (x, y), tool, color = tip; sp, (ax, ay) = sprite(tool, color, hand); px, py = int(round(x - ax)), int(round(y - ay))
        if px < W and py < H:
            box = (max(0, -px), max(0, -py), min(sp.width, W - px), min(sp.height, H - py))
            if box[2] > box[0] and box[3] > box[1]:
                piece = sp.crop(box); im.paste(piece, (px + box[0], py + box[1]), piece)
    return im


# ------------------------------------------------------------------------------------------------------------- the film

def film_frame(boards, T, hand="hand"):
    """The picture at second T of a film made of these boards (sorted by start)."""
    i = max(0, bisect.bisect_right([b.start for b in boards], T) - 1); b = boards[i]
    for old in boards[:max(0, i - 1)]: old._cache = None                         # boards long gone give their memory back
    if i > 0 and b.enter == "slide" and T < b.start + b.slide:
        off = int(round(ease((T - b.start) / b.slide) * W)); ink = Image.new("RGB", (W, H), (255, 255, 255))
        ink.paste(boards[i - 1].ink(T), (-off, 0)); ink.paste(b.ink(T), (W - off, 0))
        return compose(ink, None, hand, shift=off)
    return compose(b.ink(T), b.tip(T), hand)


def problems(boards):
    """What is likely wrong with the staging, as a list of sentences: two drawings made at the same moment (there is one hand),
    a drawing that starts before its board or runs past its end, and anything off the edge of the board."""
    out = []; boards = sorted(boards, key=lambda b: b.start)
    for i, b in enumerate(boards):
        gs = sorted(b._groups, key=lambda g: g[0]); end = boards[i + 1].start if i + 1 < len(boards) else sfkit.DUR
        for (a0, a1, _), (b0, b1, _) in zip(gs, gs[1:]):
            if b0 < a1 - 0.02: out.append(f"board {i + 1}: a drawing starts at {b0:.2f} s while the one before it runs until {a1:.2f} s (one hand: move it later or shorten the first)")
        for want, got in b.late: out.append(f"board {i + 1}: the drawing asked for at {want:.2f} s starts {got - want:.1f} s late, at {got:.2f} s, because the hand is still busy (shorten what comes before it)")
        for t0, t1, items in gs:
            if t0 < b.start - 0.01: out.append(f"board {i + 1}: a drawing starts at {t0:.2f} s, before its board appears at {b.start:.2f} s")
            if t1 > end + 0.01: out.append(f"board {i + 1}: a drawing is not finished until {t1:.2f} s, after the board has gone at {end:.2f} s")
            if items[0].kind == "erase": continue
            x0 = min(s.bb[0] for s in items); y0 = min(s.bb[1] for s in items); x1 = max(s.bb[2] for s in items); y1 = max(s.bb[3] for s in items)
            if x0 < 8 or y0 < 8 or x1 > W - 8 or y1 > H - 8: out.append(f"board {i + 1}: the drawing made at {t0:.2f} s reaches off the board ({x0:.0f}, {y0:.0f}) to ({x1:.0f}, {y1:.0f})")
    return out


def run_film(boards, cast=None, hand="hand", fps=30):
    """The last line of film/video.py: stills, the icon sheet or the whole film, whichever was asked for on the command line."""
    boards = sorted(boards, key=lambda b: b.start)
    import sys
    if sys.argv[1:2] != ["cast"]:
        for p in problems(boards): print("check:", p)
    sfkit.run(lambda n: film_frame(boards, n / fps, hand), fps=fps, size=(W, H), cast=cast)


def drawing_spans(boards, join=0.12):
    """The stretches of time in which a marker is on a board, as [(start, end), ...]: for a scribble sound under the drawing."""
    spans = sorted((s.t0, s.t1) for b in boards for s in b.strokes if s.kind != "erase"); out = []
    for a, e in spans:
        if out and a - out[-1][1] <= join: out[-1][1] = max(out[-1][1], e)
        else: out.append([a, e])
    return [(a, e) for a, e in out]


def wipe_times(boards):
    """[(start, end)] of every eraser sweep, and slide_times(boards) of every camera slide: for a swish in the soundtrack."""
    return [(s.t0, s.t1) for b in boards for s in b.strokes if s.kind == "erase"]


def slide_times(boards):
    return [(b.start, b.start + b.slide) for b in boards if b.enter == "slide"]


def icon_sheet(title, items, cols=5, cell=(360, 300), size=170):
    """A sheet of the film's pictures, each finished and named: items = [(label, fn, {keyword: value}), ...]. For `pyfilm <story> cast`."""
    global W, H
    rows = (len(items) + cols - 1) // cols; w, h = cols * cell[0] + 80, rows * cell[1] + 170; old = (W, H); W, H = w, h; _paper.clear()
    try:
        b = Board(seed=99); b.underline(b.text(title, (w / 2, 96), 70, align="c", at=0, dur=.1), dur=.1)
        for i, it in enumerate(items):
            label, fn = it[0], it[1]; kw = it[2] if len(it) > 2 else {}; cx = 40 + (i % cols + 0.5) * cell[0]; cy = 150 + (i // cols) * cell[1] + cell[1] * 0.42
            b.put(fn, (cx, cy), size, dur=.1, **kw); b.text(label, (cx, cy + cell[1] * 0.5), 30, color=GREY, align="c", dur=.1)
        return compose(b.ink(b.end + 1), None)
    finally:
        W, H = old; _paper.clear()
