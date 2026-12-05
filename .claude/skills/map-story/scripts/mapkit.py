"""The map story engine: a narrated map explainer drawn frame by frame with Pillow.

A film is a list of shots. Each shot has a camera (where on Earth, how close) that may drift or glide in from the shot before,
and things that appear on the narrator's words: highlighted countries and states, pins, pinging rings, labels, paths that draw
themselves, big numbers and titles. Captions follow the narration by themselves.

    from mapkit import *
    from sfkit import line, word

    m = MapFilm(style="night")                                   # night, earth or atlas; size=(1920, 1080) for a wide film
    s = m.shot(line(0), cam=fit("Africa"), to=fit("South Africa", pad=1.5))
    s.highlight("South Africa", at=word("south"), style="tint")
    s.highlight("Lesotho", at=word("lesotho"), style="glow", label=True)
    s = m.shot(line(2), cam=fit("Lesotho", pad=2.2), glide=1.2)   # the camera flies there in 1.2 s
    s.pin(27.48, -29.31, "Maseru", at=word("capital"))
    s.number("1,400 m", "its lowest point", at=word("lowest"))
    m.captions(keywords=["lesotho", "lowest"])
    m.run()                                                      # the last line of film/video.py

Places are named as in Natural Earth (public domain): countries ("France", "United States of America", or a code such as "FRA"),
continents ("Africa", in fit() only), and the states and provinces of the USA, Canada, Australia, Brazil, China, India, Indonesia,
Russia and South Africa ("Texas", "Ontario"). A name that is both (Georgia) is the country unless written state("Georgia").
A place the data does not hold as a shape (Vatican City at this scale, a mountain range, a route) is shown with pin(), ring(),
area() or path() at its longitude and latitude. Longitude comes first everywhere: (lon, lat), east and north positive.

Every frame depends only on its time, so frames are drawn on all cores at once. Times are seconds; take them from line() and word().
"""
import difflib, gzip, json, math, os

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

import sfkit
from sfkit import font, ease

HERE = os.path.dirname(os.path.abspath(__file__))
SS = 2                                                             # everything is drawn at twice the size and scaled down, for smooth edges
COLORS = {"orange": (255, 138, 36), "blue": (64, 150, 255), "yellow": (255, 214, 10), "red": (238, 66, 58), "green": (52, 199, 120), "purple": (168, 112, 255),
          "teal": (40, 200, 200), "pink": (255, 110, 170), "white": (255, 255, 255), "sand": (232, 196, 128)}
STYLES = {
    "night": {"sea": ((5, 12, 30), (10, 34, 70)), "land": (36, 54, 76), "coast": (104, 134, 170), "lake": (9, 26, 56), "grid": (255, 255, 255, 9), "ink": (255, 255, 255), "edge": (0, 0, 0), "pill": (12, 18, 30, 225)},
    "earth": {"sea": ((8, 34, 78), (16, 70, 128)), "land": (74, 112, 76), "coast": (196, 214, 170), "lake": (16, 62, 116), "grid": (255, 255, 255, 11), "ink": (255, 255, 255), "edge": (0, 0, 0), "pill": (8, 20, 34, 225)},
    "atlas": {"sea": ((204, 226, 240), (176, 208, 230)), "land": (242, 234, 214), "coast": (146, 136, 118), "lake": (190, 216, 234), "grid": (40, 70, 110, 26), "ink": (28, 34, 48), "edge": (255, 255, 255), "pill": (255, 255, 255, 235)},
}
CONTINENTS = ("Africa", "Asia", "Europe", "North America", "South America", "Oceania", "Antarctica")
WORLD = (10.0, 18.0, 330.0)                                        # a camera: (longitude, latitude, degrees across the frame's width)


def rgb(c):
    return COLORS[c] if isinstance(c, str) and c in COLORS else tuple(c)


# ---------------------------------------------------------------- the borders

_sets = {}


def _load(name):
    if name not in _sets:
        out = []
        for f in json.loads(gzip.open(os.path.join(HERE, "data", name + ".json.gz")).read()):
            rings = [np.array(r, dtype=np.float32).reshape(-1, 2) for r in f["r"]]
            box = (min(r[:, 0].min() for r in rings), min(r[:, 1].min() for r in rings), max(r[:, 0].max() for r in rings), max(r[:, 1].max() for r in rings))
            out.append({"names": f["n"], "rings": rings, "box": box, "continent": f.get("c"), "of": f.get("of"), "size": (box[2] - box[0]) * (box[3] - box[1])})
        out.sort(key=lambda f: -f["size"])                           # big first, so a country inside another is drawn on top of it
        _sets[name] = out
    return _sets[name]


class state(str):
    """state("Georgia"): the state or province of that name, where a country shares it."""


def find(name, detail="50m"):
    """The shape of a country, state or province by name. Raises with the nearest names if there is none."""
    want = str(name).strip().lower(); pools = [("states_50m",)] if isinstance(name, state) else [("countries_" + detail,), ("states_50m",)]
    for (pool,) in pools:
        for f in _load(pool):
            if any(n.lower() == want for n in f["names"]): return f
    known = sorted({n for p in ("countries_50m", "states_50m") for f in _load(p) for n in f["names"] if len(n) > 3})
    near = difflib.get_close_matches(str(name), known, 4, 0.5)
    raise KeyError(f"no country, state or province is called {name!r}" + (f"; did you mean {', '.join(near)}?" if near else "") + " (a place the data does not hold is shown with pin(), ring(), area() or path())")


def _main_box(f):
    """The box of a place's main body: the far-off islands and territories of France or the USA do not pull the camera away."""
    big = max(f["rings"], key=lambda r: (r[:, 0].max() - r[:, 0].min()) * (r[:, 1].max() - r[:, 1].min()))
    bx = [big[:, 0].min(), big[:, 1].min(), big[:, 0].max(), big[:, 1].max()]; w, h = bx[2] - bx[0], bx[3] - bx[1]
    for r in f["rings"]:
        if r is big: continue
        x0, y0, x1, y1 = r[:, 0].min(), r[:, 1].min(), r[:, 0].max(), r[:, 1].max()
        if x0 > bx[0] - w * .6 - 4 and x1 < bx[2] + w * .6 + 4 and y0 > bx[1] - h * .6 - 4 and y1 < bx[3] + h * .6 + 4: bx = [min(bx[0], x0), min(bx[1], y0), max(bx[2], x1), max(bx[3], y1)]
    return bx


def centre(name):
    """(lon, lat) of the middle of a place's main body: where its label goes."""
    b = _main_box(find(name)); return ((b[0] + b[2]) / 2, (b[1] + b[3]) / 2)


_SIZE = [1080, 1920]


def fit(*names, pad=1.35, shift=(0, 0)):
    """A camera that frames the named places (countries, states or one continent) with some room around them.
    pad: 1 is tight, 2 leaves the place half the frame. shift: move the view by that fraction of the frame (x right, y down)."""
    boxes = []
    for n in names:
        if n in CONTINENTS: boxes += [_main_box(f) for f in _load("countries_110m") if f["continent"] == n and not (n == "Europe" and f["names"][0] == "Russia")]
        elif n == "World": return WORLD
        else: boxes.append(_main_box(find(n)))
    if not boxes: raise KeyError("fit() needs at least one place")
    x0, y0, x1, y1 = min(b[0] for b in boxes), min(b[1] for b in boxes), max(b[2] for b in boxes), max(b[3] for b in boxes)
    lon, lat = (x0 + x1) / 2, (y0 + y1) / 2; c = max(0.2, math.cos(math.radians(lat))); W, H = _SIZE
    k = min(W / max(0.05, (x1 - x0) * c), H * 0.62 / max(0.05, y1 - y0)) / pad                     # pixels per degree of latitude; the bottom of the frame is kept for captions
    span = W / k
    return (lon - shift[0] * span / c, lat + shift[1] * span * H / W - span * H / W * 0.04, span)


def at(lon, lat, span):
    """A camera by hand: centred on (lon, lat), showing `span` degrees of latitude-sized distance across the frame's width."""
    return (float(lon), float(lat), float(span))


# ---------------------------------------------------------------- shots and the things on them

class Thing:
    def __init__(self, kind, at, until, **kw):
        self.kind, self.at, self.until = kind, float(at), until; self.__dict__.update(kw)


class Shot:
    def __init__(self, film, start, cam, to, glide):
        self.film, self.start, self.cam, self.to, self.glide, self.end, self.things = film, float(start), cam, to, float(glide), None, []

    def _add(self, kind, at, until, **kw):
        t = Thing(kind, self.start + 0.05 if at is None else at, until, shot=self, **kw); self.things.append(t); return t

    def highlight(self, *names, at=None, until=None, style="solid", color=None, label=None):
        """Light up countries or states on a word. style: "tint" (the wider subject: see-through, white borders), "solid" (the places the
        story is about), "glow" (the one hero place), "outline" (borders only), "spotlight" (everything else goes dark).
        label: True writes each place's name on it, or give the words. until: when it goes (default: the end of the shot; "end" for the whole film)."""
        feats = [find(n) for n in names]
        return self._add("highlight", at, until, feats=feats, names=names, style=style, color=rgb(color or {"tint": "blue", "glow": "orange", "outline": "white"}.get(style, "orange")), label=label)

    def area(self, points, at=None, until=None, color="sand", style="solid", label=None):
        """A free shape for something with no border in the data (a desert, a mountain range, a sea): points are (lon, lat) round its edge."""
        ring = np.array(points, dtype=np.float32); f = {"names": [label or ""], "rings": [ring], "box": (ring[:, 0].min(), ring[:, 1].min(), ring[:, 0].max(), ring[:, 1].max())}
        return self._add("highlight", at, until, feats=[f], names=[label or ""], style=style, color=rgb(color), label=label)

    def pin(self, lon, lat, text="", at=None, until=None, color="red", side="right"):
        """A pin that drops onto a point, with a label beside it (side: right, left, above or below)."""
        return self._add("pin", at, until, lon=lon, lat=lat, text=text, color=rgb(color), side=side)

    def ring(self, lon, lat, text="", at=None, until=None, color="yellow", side="right"):
        """A dot with rings spreading out from it: for a place too small to see (a city state, an island, an event)."""
        return self._add("ring", at, until, lon=lon, lat=lat, text=text, color=rgb(color), side=side)

    def label(self, text, lon, lat, at=None, until=None, size=44, color=None):
        """Words on the map at a point, on a pill."""
        return self._add("label", at, until, lon=lon, lat=lat, text=text, size=size, color=color)

    def path(self, points, at=None, dur=1.2, until=None, color="yellow", width=7, arrow=False, bow=0.18):
        """A line that draws itself through (lon, lat) points: a route, a border, a river. bow curves a two-point path like a flight."""
        pts = [tuple(map(float, p)) for p in points]
        if len(pts) == 2 and bow:
            (x0, y0), (x1, y1) = pts; mx, my = (x0 + x1) / 2 - (y1 - y0) * bow, (y0 + y1) / 2 + abs(x1 - x0) * bow
            pts = [((1 - u) ** 2 * x0 + 2 * u * (1 - u) * mx + u * u * x1, (1 - u) ** 2 * y0 + 2 * u * (1 - u) * my + u * u * y1) for u in np.linspace(0, 1, 40)]
        return self._add("path", at, until, pts=np.array(pts, dtype=np.float32), dur=float(dur), color=rgb(color), width=width, arrow=arrow)

    def number(self, big, small="", at=None, until=None, y=0.3, color="yellow"):
        """A big figure in the middle of the screen with a line under it. y: how far down the frame (0 top, 1 bottom)."""
        return self._add("number", at, until, big=str(big), small=small, y=y, color=rgb(color))

    def title(self, text, at=None, until=None, y=0.16, size=92, color=None):
        """Big words across the screen (use \\n for a second line)."""
        return self._add("title", at, until, text=text, y=y, size=size, color=color)


class MapFilm:
    def __init__(self, style="night", size=(1080, 1920), fps=30):
        if style not in STYLES: raise KeyError(f"no map style called {style!r}: use {', '.join(STYLES)}")
        self.style, self.look, self.size, self.fps, self.shots, self._cap = style, STYLES[style], tuple(size), fps, [], None
        _SIZE[:] = self.size

    def shot(self, start, cam=WORLD, to=None, glide=0.0):
        """A new shot from `start` until the next one. cam: fit("France"), at(lon, lat, span) or WORLD. to: a second camera to drift
        towards during the shot. glide: seconds to fly in from where the last shot ended (0 is a cut)."""
        s = Shot(self, start, cam, to, glide)
        if self.shots and s.start <= self.shots[-1].start: raise ValueError("shots must be added in the order they play")
        self.shots.append(s); return s

    def captions(self, keywords=(), y=0.8, size=58, words=4, color="yellow"):
        """Write the narration near the bottom a few words at a time, in step with the voice; keywords are in colour."""
        self._cap = {"keys": {k.lower() for k in keywords}, "y": y, "size": size, "words": words, "color": rgb(color)}

    # ---- timing
    def _ends(self):
        for a, b in zip(self.shots, self.shots[1:] + [None]): a.end = b.start if b else sfkit.DUR

    def _cam(self, i, T):
        s = self.shots[i]; c0 = s.cam; c1 = s.to or s.cam
        u = ease((T - s.start - s.glide) / max(0.01, s.end - s.start - s.glide)) if s.to else 0
        cam = _mix(c0, c1, u)
        if s.glide > 0 and i > 0 and T < s.start + s.glide:
            p = self.shots[i - 1]; cam = _mix(p.to or p.cam, c0, ease((T - s.start) / s.glide))
        return cam

    def cues(self):
        """[(seconds, kind)] of everything that happens, for the soundtrack: "move" (camera flight), "pop", "draw", "hit"."""
        self._ends(); out = [(s.start, "move") for s in self.shots if s.glide > 0]
        for s in self.shots:
            for t in s.things: out.append((t.at, {"path": "draw", "number": "hit", "title": "hit"}.get(t.kind, "pop")))
        return sorted(out)

    def problems(self):
        self._ends(); out = []
        if not self.shots: return ["the film has no shots"]
        if self.shots[0].start > 0.5: out.append(f"nothing is on screen before {self.shots[0].start:.1f} s: start the first shot at 0")
        for i, s in enumerate(self.shots):
            for t in s.things:
                if t.at < s.start - 0.05 or t.at > s.end + 0.05: out.append(f"shot {i + 1} ({s.start:.1f}-{s.end:.1f} s): a {t.kind} set for {t.at:.1f} s is outside its shot, so it will not show as meant")
            if s.end - s.start < 0.8: out.append(f"shot {i + 1} lasts only {s.end - s.start:.1f} s")
        return out

    # ---- drawing
    def frame(self, T):
        self._ends(); W, H = self.size; w, h = W * SS, H * SS; L = self.look
        i = max(0, max((k for k, s in enumerate(self.shots) if s.start <= T), default=0)); cam = self._cam(i, T)
        lon0, lat0, span = cam; k = w / span; c = max(0.2, math.cos(math.radians(lat0)))
        P = lambda a: np.stack([w / 2 + (a[:, 0] - lon0) * c * k, h / 2 - (a[:, 1] - lat0) * k], 1)
        pt = lambda lon, lat: (w / 2 + (lon - lon0) * c * k, h / 2 - (lat - lat0) * k)
        view = (lon0 - w / 2 / k / c, lat0 - h / 2 / k, lon0 + w / 2 / k / c, lat0 + h / 2 / k)
        seen = lambda f: not (f["box"][2] < view[0] or f["box"][0] > view[2] or f["box"][3] < view[1] or f["box"][1] > view[3])
        im = _sea(L["sea"], w, h).copy(); d = ImageDraw.Draw(im, "RGBA")
        step = 30 if span > 150 else 10 if span > 40 else 5 if span > 12 else 2                    # the grid of longitude and latitude
        for g in range(-180, 181, step):
            x = pt(g, 0)[0]
            if 0 <= x <= w: d.line([(x, 0), (x, h)], fill=L["grid"], width=SS)
        for g in range(-90, 91, step):
            y = pt(0, g)[1]
            if 0 <= y <= h: d.line([(0, y), (w, y)], fill=L["grid"], width=SS)
        detail = "110m" if span > 90 else "50m"
        for f in _load("countries_" + detail):
            if not seen(f): continue
            for r in f["rings"]: d.polygon(P(r).ravel().tolist(), fill=L["land"], outline=L["coast"], width=SS)
        for f in _load("lakes_" + detail):
            if not seen(f) or (f["box"][2] - f["box"][0]) * c * k < 6: continue
            for r in f["rings"]: d.polygon(P(r).ravel().tolist(), fill=L["lake"])
        if span < 45:                                                # close in, the states and provinces show faintly
            for f in _load("states_50m"):
                if seen(f):
                    for r in f["rings"]: d.line(P(np.vstack([r, r[:1]])).ravel().tolist(), fill=L["coast"] + (70,), width=SS)
        live = []                                                    # what is on screen now: this shot's things, and earlier ones told to stay
        for j, s in enumerate(self.shots[:i + 1]):
            for t in s.things:
                until = sfkit.DUR + 9 if t.until == "end" else t.until if t.until is not None else s.end
                if t.at <= T < until and (j == i or t.until is not None): live.append((t, until))
        order = {"highlight": 0, "path": 1, "ring": 2, "pin": 3, "label": 4, "number": 6, "title": 6}
        live.sort(key=lambda x: (order[x[0].kind], x[0].at))
        for t, until in live:
            a = min(ease((T - t.at) / 0.3), ease((until - T) / 0.25) if until < sfkit.DUR else 1.0)
            getattr(self, "_" + t.kind)(im, t, T, a, P, pt, k)
            d = ImageDraw.Draw(im, "RGBA")
        im = Image.alpha_composite(im.convert("RGBA"), _shade(w, h)).convert("RGB")
        if self._cap: self._captions(im, T)
        return im.resize((W, H), Image.LANCZOS)

    def _highlight(self, im, t, T, a, P, pt, k):
        w, h = im.size; col = t.color; lay = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        polys = [P(r).ravel().tolist() for f in sorted(t.feats, key=lambda f: -f.get("size", 0)) for r in f["rings"]]
        if t.style == "spotlight":
            d.rectangle([0, 0, w, h], fill=(0, 0, 0, int(150 * a)))
            for p in polys: d.polygon(p, fill=(0, 0, 0, 0))
            for p in polys: d.line(p + p[:2], fill=(255, 255, 255, int(255 * a)), width=2 * SS, joint="curve")
        else:
            fill = {"tint": 96, "solid": 232, "glow": 240, "outline": 0}.get(t.style, 232)
            if t.style == "glow":
                g = Image.new("RGBA", im.size, (0, 0, 0, 0)); gd = ImageDraw.Draw(g)
                for p in polys: gd.polygon(p, fill=col + (int(255 * a),))
                for p in polys: gd.line(p + p[:2], fill=col + (int(255 * a),), width=10 * SS, joint="curve")
                pulse = 1 + 0.25 * math.sin((T - t.at) * 3.2)
                im.paste(Image.alpha_composite(im.convert("RGBA"), g.filter(ImageFilter.GaussianBlur(14 * SS * pulse))).convert("RGB"))
            for p in polys:
                if fill: d.polygon(p, fill=col + (int(fill * a),))
            for p in polys: d.line(p + p[:2], fill=(255, 255, 255, int(255 * a)), width=(3 if t.style != "tint" else 2) * SS, joint="curve")
        im.paste(Image.alpha_composite(im.convert("RGBA"), lay).convert("RGB"))
        if t.label:
            for f, n in zip(t.feats, t.names):
                b = f["box"] if "size" not in f else _main_box(f); x, y = pt((b[0] + b[2]) / 2, (b[1] + b[3]) / 2)
                self._pill(im, t.label if isinstance(t.label, str) else str(n).upper(), x, y, 40, a, pop=T - t.at)

    def _pill(self, im, text, x, y, size, a, pop=9, color=None, anchor="c"):
        L = self.look; f = font(size * SS, "sans-bold"); d = ImageDraw.Draw(im, "RGBA"); z = 0.6 + 0.4 * _bounce(pop / 0.35)
        if z < 0.995: f = font(size * SS * z, "sans-bold")
        l, t_, r, b = d.textbbox((0, 0), text, font=f); tw, th = r - l, b - t_; px, py = size * SS * .42 * z, size * SS * .24 * z
        if anchor == "l": x += tw / 2 + px
        elif anchor == "r": x -= tw / 2 + px
        x = max(tw / 2 + px + 8 * SS, min(im.size[0] - tw / 2 - px - 8 * SS, x))
        d.rounded_rectangle([x - tw / 2 - px, y - th / 2 - py, x + tw / 2 + px, y + th / 2 + py], radius=(th / 2 + py), fill=L["pill"][:3] + (int(L["pill"][3] * a),))
        d.text((x - tw / 2 - l, y - th / 2 - t_), text, font=f, fill=(color or L["ink"]) + (int(255 * a),))

    def _side(self, t, x, y, gap):
        return {"right": (x + gap, y, "l"), "left": (x - gap, y, "r"), "above": (x, y - gap * 1.5, "c"), "below": (x, y + gap * 1.5, "c")}.get(t.side, (x + gap, y, "l"))

    def _pin(self, im, t, T, a, P, pt, k):
        x, y = pt(t.lon, t.lat); d = ImageDraw.Draw(im, "RGBA"); u = _bounce((T - t.at) / 0.45); r = 17 * SS; top = y - 58 * SS - (1 - u) * 420 * SS
        d.ellipse([x - 12 * SS * u, y - 5 * SS * u, x + 12 * SS * u, y + 5 * SS * u], fill=(0, 0, 0, int(110 * a)))
        d.polygon([(x - r * .62, top + r * .7), (x + r * .62, top + r * .7), (x, top + 58 * SS)], fill=t.color + (int(255 * a),))
        d.ellipse([x - r, top - r, x + r, top + r], fill=t.color + (int(255 * a),), outline=(255, 255, 255, int(255 * a)), width=2 * SS)
        d.ellipse([x - r * .38, top - r * .38, x + r * .38, top + r * .38], fill=(255, 255, 255, int(255 * a)))
        if t.text and T - t.at > 0.25: lx, ly, an = self._side(t, x, y - 40 * SS, 30 * SS); self._pill(im, t.text, lx, ly, 38, a, pop=T - t.at - 0.25, anchor=an)

    def _ring(self, im, t, T, a, P, pt, k):
        x, y = pt(t.lon, t.lat); lay = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        for j in range(3):
            u = ((T - t.at) / 1.6 + j / 3) % 1; r = (10 + 70 * u) * SS
            d.ellipse([x - r, y - r, x + r, y + r], outline=t.color + (int(230 * (1 - u) * a),), width=4 * SS)
        r = 10 * SS * _bounce((T - t.at) / 0.3); d.ellipse([x - r, y - r, x + r, y + r], fill=t.color + (int(255 * a),), outline=(255, 255, 255, int(255 * a)), width=2 * SS)
        im.paste(Image.alpha_composite(im.convert("RGBA"), lay).convert("RGB"))
        if t.text and T - t.at > 0.2: lx, ly, an = self._side(t, x, y, 34 * SS); self._pill(im, t.text, lx, ly, 38, a, pop=T - t.at - 0.2, anchor=an)

    def _label(self, im, t, T, a, P, pt, k):
        x, y = pt(t.lon, t.lat); self._pill(im, t.text, x, y, t.size, a, pop=T - t.at, color=rgb(t.color) if t.color else None)

    def _path(self, im, t, T, a, P, pt, k):
        pts = P(t.pts); seg = np.hypot(*np.diff(pts, axis=0).T); total = seg.sum() or 1; want = total * ease((T - t.at) / t.dur); out = [tuple(pts[0])]; run = 0
        for (p, q), s in zip(zip(pts[:-1], pts[1:]), seg):
            if run + s <= want: out.append(tuple(q)); run += s
            else: u = (want - run) / max(s, 1e-6); out.append((p[0] + (q[0] - p[0]) * u, p[1] + (q[1] - p[1]) * u)); break
        if len(out) < 2: return
        lay = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay); wd = t.width * SS
        d.line(out, fill=t.color + (int(120 * a),), width=wd * 3, joint="curve"); lay = lay.filter(ImageFilter.GaussianBlur(6 * SS)); d = ImageDraw.Draw(lay)
        d.line(out, fill=t.color + (int(255 * a),), width=wd, joint="curve"); hx, hy = out[-1]
        if t.arrow and len(out) > 1:
            ang = math.atan2(hy - out[-2][1], hx - out[-2][0]); s = wd * 2.6
            d.polygon([(hx + math.cos(ang) * s * 1.4, hy + math.sin(ang) * s * 1.4), (hx + math.cos(ang + 2.4) * s, hy + math.sin(ang + 2.4) * s), (hx + math.cos(ang - 2.4) * s, hy + math.sin(ang - 2.4) * s)], fill=t.color + (int(255 * a),))
        else: d.ellipse([hx - wd, hy - wd, hx + wd, hy + wd], fill=(255, 255, 255, int(255 * a)))
        im.paste(Image.alpha_composite(im.convert("RGBA"), lay).convert("RGB"))

    def _words(self, im, text, y, size, a, color, pop, style="sans-bold", small=False):
        L = self.look; d = ImageDraw.Draw(im, "RGBA"); z = 0.55 + 0.45 * _bounce(pop / 0.32); f = font(size * SS * z, style); w = im.size[0]
        for n, ln in enumerate(text.split("\n")):
            l, t_, r, b = d.textbbox((0, 0), ln, font=f)
            while r - l > w * 0.92 and f.size > 20: f = font(f.size * 0.94, style); l, t_, r, b = d.textbbox((0, 0), ln, font=f)
            d.text((w / 2 - (r - l) / 2 - l, y + n * size * SS * 1.12 * z - (b - t_) / 2 - t_), ln, font=f, fill=color + (int(255 * a),), stroke_width=int(size * SS * (0.05 if small else 0.07)), stroke_fill=L["edge"] + (int(235 * a),))

    def _number(self, im, t, T, a, P, pt, k):
        h = im.size[1]; self._words(im, t.big, h * t.y, 170, a, t.color, T - t.at)
        if t.small and T - t.at > 0.18: self._words(im, t.small, h * t.y + 150 * SS, 50, a, self.look["ink"], T - t.at - 0.18, small=True)

    def _title(self, im, t, T, a, P, pt, k):
        self._words(im, t.text, im.size[1] * t.y, t.size, a, rgb(t.color) if t.color else self.look["ink"], T - t.at)

    def _captions(self, im, T):
        c = self._cap; L = self.look; cur = None
        for ln in sfkit.LINES:
            if ln["start"] - 0.05 <= T < ln["end"] + 0.35: cur = ln
        if not cur: return
        shown = [w for w in cur["text"].split() if any(ch.isalnum() for ch in w)]; times = [t for _, t, l in sfkit.TIMING["words"] if l == cur["i"]]
        if len(times) != len(shown): times = [cur["start"] + (cur["seconds"] * j / max(1, len(shown))) for j in range(len(shown))]
        groups = []; g = []
        for wd, t in zip(shown, times):                              # a few words at a time, breaking after punctuation
            g.append((wd, t))
            if len(g) >= c["words"] or wd[-1] in ".,;:!?": groups.append(g); g = []
        if g: groups.append(g)
        now = next((g for g, nx in zip(groups, groups[1:] + [None]) if nx is None or T < nx[0][1] - 0.04), groups[-1])
        if T < now[0][1] - 0.06: return
        d = ImageDraw.Draw(im, "RGBA"); f = font(c["size"] * SS, "sans-bold"); w, h = im.size; sp = d.textlength(" ", font=f)
        widths = [d.textlength(x[0], font=f) for x in now]; total = sum(widths) + sp * (len(now) - 1)
        while total > w * 0.9: f = font(f.size * 0.93, "sans-bold"); sp = d.textlength(" ", font=f); widths = [d.textlength(x[0], font=f) for x in now]; total = sum(widths) + sp * (len(now) - 1)
        x = w / 2 - total / 2; y = h * c["y"]
        for (wd, t), ww in zip(now, widths):
            key = wd.strip(".,;:!?\"'()").lower() in c["keys"]; said = T >= t - 0.03
            d.text((x, y), wd, font=f, fill=(c["color"] if key else L["ink"]) + (255 if said else 120,), stroke_width=int(c["size"] * SS * 0.07), stroke_fill=L["edge"] + (235,)); x += ww + sp

    # ---- what the command line asks for
    def sheet(self):
        """`pyfilm <story> cast`: the end of every shot, to check that each camera frames what it should."""
        self._ends(); W, H = self.size; n = len(self.shots); cols = min(5, n); tw = 300; th = round(tw * H / W); rows = (n + cols - 1) // cols
        out = Image.new("RGB", (cols * (tw + 8) + 8, rows * (th + 30) + 8), (24, 26, 32)); d = ImageDraw.Draw(out)
        for i, s in enumerate(self.shots):
            x, y = 8 + (i % cols) * (tw + 8), 8 + (i // cols) * (th + 30); out.paste(self.frame(max(s.start, s.end - 0.1)).resize((tw, th), Image.LANCZOS), (x, y))
            d.text((x + 2, y + th + 5), f"shot {i + 1}: {s.start:.1f}-{s.end:.1f} s", fill=(230, 230, 235), font=font(15, "sans"))
        return out

    def run(self):
        import sys
        if sys.argv[1:2] != ["cast"]:
            for p in self.problems(): print("check:", p)
        sfkit.run(lambda n: self.frame(n / self.fps), fps=self.fps, size=self.size, cast=self.sheet)


def _mix(a, b, u):
    return (a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u, math.exp(math.log(a[2]) + (math.log(b[2]) - math.log(a[2])) * u))


def _bounce(x):
    x = max(0.0, min(1.0, x)); return 1 - (1 - x) ** 3 * (1 - 2.2 * x * (1 - x) * 0) if x >= 1 else (1 + 0.14 * math.sin(x * math.pi)) * (1 - (1 - x) ** 3)


_cache = {}


def _sea(cols, w, h):
    key = ("sea", cols, w, h)
    if key not in _cache:
        g = np.linspace(0, 1, h, dtype=np.float32)[:, None, None]; a = np.array(cols[0], np.float32); b = np.array(cols[1], np.float32)
        _cache[key] = Image.fromarray(np.broadcast_to(a + (b - a) * g, (h, w, 3)).astype(np.uint8).copy(), "RGB").convert("RGBA")
    return _cache[key]


def _shade(w, h):
    """Darker corners, and a darker band at the bottom for the captions to sit on."""
    key = ("shade", w, h)
    if key not in _cache:
        y, x = np.mgrid[0:h, 0:w].astype(np.float32); r = np.hypot((x - w / 2) / (w / 2), (y - h / 2) / (h / 2))
        a = np.clip((r - 0.75) * 0.55, 0, 0.5) + np.clip((y / h - 0.68) * 1.1, 0, 0.34)
        rgba = np.zeros((h, w, 4), np.uint8); rgba[..., 3] = (np.clip(a, 0, 0.7) * 255).astype(np.uint8)
        _cache[key] = Image.fromarray(rgba, "RGBA")
    return _cache[key]
