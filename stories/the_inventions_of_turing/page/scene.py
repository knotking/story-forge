"""The shots of The Inventions of Alan Turing. Run by make.py inside headless Blender; the kit is dockit.py (read its docstring).

Every date and name on screen is in ../research.md with its source. Every object is modelled in code: an impression of its kind, not a
replica, so each is shown dim, close and shallow, lit from one side like archive footage. No person is shown.
Desk shots: the desk top is z = 0, the camera looks along +Y from 0.4 to 1.2 m away.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dockit import *
from dockit import _nodes, _font

LOOK["grain"] = 0.045                                                    # a little less than the sea film: four minutes must fit in 60 MB

BRASS = lambda: pbr("brass", (0.62, 0.42, 0.16), rough=0.32, metal=1.0, wear=0.5, scale=60)
STEEL = lambda: pbr("steel", (0.42, 0.43, 0.44), rough=0.34, metal=1.0, wear=0.25, scale=25)
BLACK = lambda: pbr("black_enamel", (0.012, 0.012, 0.013), rough=0.32, wear=0.45, scale=50)
BAKELITE = lambda: pbr("bakelite", (0.018, 0.012, 0.01), rough=0.22, wear=0.4, scale=40)
CREAM = (0.93, 0.88, 0.74, 1)


def plate(name, sub, t0=None, t1=None):
    """The quiet lower-third of this film: what the thing is, then year and place."""
    return lower_third(name, sub, L(0) + 0.3 if t0 is None else t0, END - 0.6 if t1 is None else t1, col=SAND)


def note(body, t0, t1, y=3.75):
    """A small honest line at the top of the frame (what is a visualisation, what was only on paper)."""
    return caption(body, t0, t1, x=0, y=y, size=0.24, font="italic", col=(0.86, 0.84, 0.78, 1))


# ---------------------------------------------------------------- the paper tape (1936: an idea, never a built object)
def tape_rig(y=0.0, cell=0.034, width=0.034, every=1.25, t_start=0.4, written=16, n=90, write=True):
    """An endless paper tape lying along X with a reading and writing head over it at x = 0. The tape steps one square at a time and the head
    prints 0 and 1 on alternate squares: the first example machine of the 1936 paper. Returns the tape's parent."""
    T = link(bpy.data.objects.new("tape", None)); pm = paper("tape_paper", (0.82, 0.76, 0.6)); L_ = cell * (2 * n + 1)
    def fn(bm):
        segs = 4 * n; rnd = random.Random(3)
        g = [[bm.verts.new((-L_ / 2 + L_ * i / segs, (j - 0.5) * width, 0.0009 + 0.0004 * math.sin(i * 0.9) * math.sin(i * 0.23))) for j in range(2)] for i in range(segs + 1)]
        for i in range(segs): bm.faces.new((g[i][0], g[i + 1][0], g[i + 1][1], g[i][1]))
    tp = mesh_obj("tape_paper", fn, pm); tp.parent = T
    strokes([[(i * cell - cell / 2, -width / 2), (i * cell - cell / 2, width / 2)] for i in range(-n, n + 1)], 0.0007, ink("tape_ink", (0.05, 0.04, 0.05)), parent=T, name="tape_lines", z=0.0016)
    steps = int((END - t_start) / every) + 2
    for k in range(-written, steps + 1):
        if k % 2: continue
        o = word("0" if k % 4 == 0 else "1", (k * cell, -0.0015, 0.0017), cell * 0.8, ink("tape_ink"), "hand", parent=T, name="sym")
        if k >= 0 and write:
            t = t_start + k * every + 0.45; K(o, "scale", 0, (0, 0, 0)); K(o, "scale", t, (0, 0, 0)); K(o, "scale", t + 0.12, (1, 1, 1))
        elif k >= 0: o.scale = (0, 0, 0)
    for k in range(steps + 1):
        t = t_start + k * every; K(T, "location", t, (-k * cell, y, 0)); K(T, "location", t + every - 0.38, (-k * cell, y, 0))
    K(T, "location", 0, (0, y, 0))
    return T


def tape_head(y=0.0, width=0.034):
    """The head: a small brass bridge over the tape with a window on the scanned square. An invention of this film: the paper describes no hardware."""
    b = Build("head"); br = BRASS(); bk = BLACK(); yb = y + width / 2 + 0.03
    b.lathe([(0.0, 0), (0.016, 0), (0.017, 0.002), (0.015, 0.012), (0.006, 0.016), (0.0045, 0.03), (0.0, 0.03)], (0, yb, 0), bk, segs=36)
    b.cyl(0.0022, 0.036, (0, yb - 0.016, 0.026), br, axis="Y", segs=12)
    b.lathe([(0.0150, 0), (0.0165, 0.001), (0.0165, 0.005), (0.0150, 0.006), (0.0128, 0.006), (0.0128, 0.0)], (0, y, 0.023), br, segs=40)
    return b.done()


def shot_title():
    """A paper tape stepping under its head in window light; the title and the hook alone for the first seconds."""
    LOOK.update(exposure=-0.4, vignette=0.6)
    dark(); desk(loc=(0, 0.15)); tape_rig(every=1.3, t_start=0.6); tape_head()
    window((-2.2, 2.6, 1.6), (0.03, -0.03, 0), power=2.4, size=(1.5, 1.7), dist=3.0)
    dust(((-0.5, -0.5, 0.01), (0.5, 0.5, 0.45)), n=700)
    camera((0.19, -0.27, 0.25), (0.14, -0.27, 0.26), (0.0, 0.0, 0.005), (-0.01, 0, 0.005), lens=50, fstop=4.0, shake=0.0015, clip=(0.01, 100))
    title(CFG["title"], CFG["subtitle"], CFG["hook"], 0.3, L(1) - 0.5, y=1.0, size=1.25, dim=0.5)
    note("A visualisation: the tape machine of 1936 was an idea on paper", L(1), END - 0.5, y=-3.6)


def shot_cambridge():
    """Books and a sheet of working on a desk by a window."""
    LOOK.update(exposure=-0.2, vignette=0.6)
    dark(0.006); desk(loc=(0, 0.2)); books((-0.10, 0.30, 0), n=4, seed=2, rot=18); books((0.26, 0.40, 0), n=2, seed=5, rot=-24)
    s = sheet(loc=(0.10, 0.0, 0), rot=-8); strokes(scribble(22, 0.16, -0.08, 0.12, pitch=0.0105, seed=4, indent=(0, 7, 15)), 0.0005, ink("pen_ink", (0.03, 0.03, 0.08)), parent=s, z=0.0018)
    pencil((0.24, -0.04, 0.0), rot=200)
    window((-2.6, -0.9, 1.4), (0.02, 0.15, 0.03), power=3.4, size=(1.5, 1.7), dist=3.0)
    dust(((-0.5, -0.4, 0.01), (0.5, 0.6, 0.5)), n=260, size=(0.0003, 0.0008))
    camera((-0.16, -0.56, 0.24), (-0.06, -0.52, 0.22), (0.08, 0.02, 0.0), (0.10, 0.03, 0.0), lens=60, fstop=2.0, shake=0.002, clip=(0.01, 100))
    plate("King's College, Cambridge", "Student from 1931 · Fellow, 1935")


def shot_machine():
    """The universal machine as a picture: the head and the endless tape, close. A caption says it was never a built object."""
    LOOK.update(exposure=-0.4, vignette=0.6)
    dark(); desk(loc=(0, 0.15)); tape_rig(every=1.25, t_start=0.5); tape_head()
    window((-2.6, 0.9, 1.5), (0.02, 0, 0), power=2.4, size=(1.5, 1.7), dist=3.0)
    dust(((-0.5, -0.5, 0.01), (0.5, 0.5, 0.45)), n=500, seed=9, size=(0.0003, 0.0008))
    camera((-0.15, -0.30, 0.17), (0.10, -0.30, 0.20), (-0.01, 0.0, 0.006), (0.015, 0, 0.006), lens=60, fstop=4.0, shake=0.0015, clip=(0.01, 100))
    plate("The universal machine", "“On Computable Numbers”, 1936")
    note("A visualisation. The machine was a mathematical idea: it was never built", L(2) - 0.3, END - 0.5)


# ---------------------------------------------------------------- the rotor cipher machine (generic: what the Bombe was built against)
def rotor_machine(loc=(0, 0, 0), rot=0.0, lamp_every=0.9):
    """An Enigma-style rotor cipher machine in its wooden case: keyboard, lamp board, three rotors, a plugboard on the front. Generic; no maker's marks.
    The lamps light one at a time and the right-hand rotor steps with them."""
    R = link(bpy.data.objects.new("rotor_machine", None)); R.location = loc; R.rotation_euler = (0, 0, math.radians(rot))
    oak = wood("oak", (0.23, 0.12, 0.05), (0.07, 0.035, 0.015), rough=0.45, grain=1.6, coat=0.1); bk = BLACK(); bake = BAKELITE(); st = STEEL(); cream = pbr("key_top", (0.75, 0.70, 0.55), rough=0.4)
    b = Build("case"); W_, D_, H_ = 0.28, 0.34, 0.11
    b.box((W_, D_, 0.012), (0, 0, 0.006), oak, 0.002)
    for sx in (-1, 1): b.box((0.012, D_, H_), (sx * (W_ / 2 - 0.006), 0, H_ / 2), oak, 0.002)
    b.box((W_, 0.012, H_), (0, D_ / 2 - 0.006, H_ / 2), oak, 0.002); b.box((W_, 0.012, 0.045), (0, -D_ / 2 + 0.006, 0.0225), oak, 0.002)
    b.box((W_ - 0.024, D_ - 0.024, 0.004), (0, 0, H_ - 0.006), bk, 0.001)                                   # the top plate
    b.box((W_ - 0.024, 0.004, 0.062), (0, -D_ / 2 + 0.014, 0.075), bk, 0.001)                               # the plugboard, on the front
    b.box((W_, 0.012, 0.30), (0, D_ / 2 + 0.035, H_ + 0.142), oak, 0.002, rot=(-14, 0, 0))                  # the lid, standing open
    rows = ("QWERTZUIO", "ASDFGHJK", "PYXCVBNML"); pitch = 0.0275; lamps = {}
    for r, row in enumerate(rows):
        yk = -0.128 + r * -0.0 + (2 - r) * 0.026 - 0.026; yk = -0.142 + (2 - r) * 0.027; zk = H_ + 0.010 + (2 - r) * 0.004
        for i, ch in enumerate(row):
            x = (i - (len(row) - 1) / 2) * pitch
            b.cyl(0.0025, 0.016, (x, yk, zk - 0.008), st, segs=10); b.lathe([(0.0, 0), (0.0098, 0), (0.0104, 0.0012), (0.0104, 0.0035), (0.0092, 0.0045), (0.0, 0.0045)], (x, yk, zk), bake, segs=24)
            b.cyl(0.0082, 0.0006, (x, yk, zk + 0.0047), cream, segs=24); word(ch, (x, yk - 0.0003, zk + 0.0052), 0.0085, ink(), "bold", parent=R)
            yl = -0.045 + (2 - r) * 0.026; b.lathe([(0.0115, 0), (0.0115, 0.002), (0.0092, 0.002), (0.0092, 0.0)], (x, yl, H_ - 0.004), bk, segs=24)
            lo = mesh_obj("lamp_" + ch, lambda bm: bmesh.ops.create_circle(bm, cap_ends=True, segments=24, radius=0.0092), glow("lampglass", (1.0, 0.72, 0.30), 14.0), loc=(x, yl, H_ - 0.0032), smooth=False)
            lo.parent = R; lo["a"] = 0.004; lamps[ch] = lo; word(ch, (x, yl - 0.0003, H_ - 0.0028), 0.0085, ink("lamp_letter", (0.0, 0.0, 0.0)), "bold", parent=R)
    yr = 0.085; rot_objs = []
    for i in range(3):
        x = (i - 1) * 0.045 - 0.01
        b.box((0.012, 0.016, 0.003), (x + 0.016, yr - 0.002, H_ - 0.003), st, 0.0006)                        # the window beside each rotor
        rb = Build("rotor"); rb.cyl(0.046, 0.007, (0, 0, 0), bake, axis="X", segs=52); rb.cyl(0.043, 0.02, (0.012, 0, 0), st, axis="X", segs=52)
        for k in range(26): a = 2 * math.pi * k / 26; rb.box((0.0074, 0.004, 0.003), (0, 0.046 * math.cos(a), 0.046 * math.sin(a)), bake, 0.0005, rot=(math.degrees(a) + 90, 0, 0))
        ro = rb.done((x, yr, H_ - 0.036), parent=R); rot_objs.append(ro)
        b.box((0.004, 0.06, 0.006), (x - 0.008, yr, H_ - 0.001), bk, 0.001); b.box((0.004, 0.06, 0.006), (x + 0.026, yr, H_ - 0.001), bk, 0.001)
    rnd = random.Random(11); px = [(-0.11 + 0.02 * i) for i in range(12)]
    for i, x in enumerate(px):
        for z in (0.060, 0.090): b.cyl(0.0042, 0.006, (x, -D_ / 2 + 0.011, z), st, axis="Y", segs=14); b.cyl(0.0022, 0.0065, (x, -D_ / 2 + 0.0105, z), bk, axis="Y", segs=10)
    case = b.done(parent=R)
    cab = pbr("cable", (0.03, 0.025, 0.02), rough=0.55)
    for (i, j) in ((0, 5), (2, 9), (3, 6), (7, 11)):                                                         # a few plug leads, looping out and back
        cu = bpy.data.curves.new("lead", "CURVE"); cu.dimensions = "3D"; sp = cu.splines.new("BEZIER"); sp.bezier_points.add(2); y0 = -D_ / 2 + 0.006; z0 = 0.090 if (i + j) % 2 else 0.060; sag = 0.03 + 0.012 * rnd.random()
        pts = [(px[i], y0, z0), ((px[i] + px[j]) / 2, y0 - 0.045 - 0.02 * rnd.random(), z0 - sag), (px[j], y0, 0.060 if z0 > 0.07 else 0.090)]
        for bp, p_ in zip(sp.bezier_points, pts): bp.co = p_; bp.handle_left_type = bp.handle_right_type = "AUTO"
        cu.bevel_depth = 0.0026; cu.bevel_resolution = 3; cu.use_fill_caps = True; co = link(bpy.data.objects.new("lead", cu)); cu.materials.append(cab); co.parent = R; co["a"] = 1.0
        for p_ in (pts[0], pts[2]): pass
    seq = "WETTERBERICHT"; t = 0.6; k = 0                                                                    # the lamps: one letter at a time
    order = [rnd.choice("QWERTZUIOASDFGHJKPYXCVBNML") for _ in range(int(END / lamp_every) + 2)]
    for ch in order:
        lo = lamps[ch]; K(lo, '["a"]', max(0, t - 0.06), 0.004); K(lo, '["a"]', t, 1.0); K(lo, '["a"]', t + lamp_every * 0.55, 1.0); K(lo, '["a"]', t + lamp_every * 0.55 + 0.08, 0.004)
        ro = rot_objs[2]; ro.rotation_euler = (-k * 2 * math.pi / 26, 0, 0); ro.keyframe_insert("rotation_euler", frame=fr(t - 0.12)); k += 1
        ro.rotation_euler = (-k * 2 * math.pi / 26, 0, 0); ro.keyframe_insert("rotation_euler", frame=fr(t)); t += lamp_every
    for lo in lamps.values():
        if not lo.animation_data: K(lo, '["a"]', 0, 0.004)
    return R


def shot_enigma():
    """One rotor cipher machine on a desk under a lamp: what the Bombe was built against."""
    LOOK.update(exposure=-0.3, vignette=0.65, bloom=0.4)
    dark(0.004); desk(loc=(0, 0.1), size=(1.8, 0.9)); rotor_machine((0, 0.05, 0), rot=-18)
    window((-2.4, 0.6, 1.3), (0, 0, 0.1), power=2.2, size=(1.3, 1.6), dist=3.0, col=(0.8, 0.88, 1.0))
    light("lampfill", "SPOT", (0.45, -0.25, 0.65), (0, -0.03, 0.1), 28.0, (1.0, 0.75, 0.45), size=0.05, spot=60)
    dust(((-0.5, -0.6, 0.05), (0.5, 0.4, 0.6)), n=500, seed=3, size=(0.0003, 0.0009))
    camera((0.26, -0.70, 0.36), (0.10, -0.66, 0.33), (0.0, 0.0, 0.11), (0.0, 0.0, 0.11), lens=62, fstop=2.8, shake=0.002, clip=(0.01, 100))
    plate("A rotor cipher machine", "Of the Enigma type · Bletchley Park, from September 1939", L(1) - 0.2)


# ---------------------------------------------------------------- the Bombe
DRUM_COLS = [(0.20, 0.02, 0.015), (0.10, 0.015, 0.025), (0.02, 0.085, 0.035), (0.28, 0.19, 0.025), (0.09, 0.05, 0.02)]      # red, maroon, green, yellow, brown: wheels I to V


def bombe(loc=(0, 0, 0), speed=0.84):
    """The Bombe as a cabinet about 2.1 m wide and 2 m tall: three banks, each three rows of twelve drums (108), with the top row of each bank
    turning fast and the middle row stepping. An impression from the published descriptions, not a replica. Its front faces -Y."""
    Bp = link(bpy.data.objects.new("bombe", None)); Bp.location = loc
    fr_ = pbr("bombe_frame", (0.035, 0.032, 0.03), rough=0.42, wear=0.5, scale=14, bump=0.2); pan = pbr("bombe_panel", (0.02, 0.02, 0.022), rough=0.5, wear=0.4, scale=20); st = STEEL()
    W_, H_, D_ = 2.16, 1.98, 0.62; b = Build("bombe_body")
    b.box((W_, D_, 0.12), (0, D_ / 2, 0.14), fr_, 0.008); b.box((W_, D_, 0.06), (0, D_ / 2, H_ - 0.03), fr_, 0.008)
    for x in (-W_ / 2 + 0.035, W_ / 2 - 0.035, W_ / 2 - 0.36): b.box((0.07, D_, H_ - 0.2), (x, D_ / 2, H_ / 2 + 0.05), fr_, 0.006)
    b.box((W_ - 0.1, 0.04, H_ - 0.2), (0, 0.10, H_ / 2 + 0.05), pan, 0)
    for sx in (-1, 1):
        for y in (0.08, D_ - 0.08): b.cyl(0.04, 0.05, (sx * (W_ / 2 - 0.12), y, 0.045), st, axis="X", segs=20)
    pitch = 0.142; x0 = -W_ / 2 + 0.07 + 0.085; rowh = 0.152; bank_h = 3 * rowh + 0.10; ztop = H_ - 0.10
    db = Build("drum"); dm = pbr("drum_paint", (0.5, 0.5, 0.5), rough=0.38, wear=0.5, scale=40)
    nt = dm.node_tree; at = nt.nodes.new("ShaderNodeAttribute"); at.attribute_type = "OBJECT"; at.attribute_name = "tint"; nt.links.new(at.outputs["Color"], next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED").inputs["Base Color"])
    db.lathe([(0.0, 0), (0.060, 0), (0.0635, 0.004), (0.0635, 0.040), (0.060, 0.045), (0.046, 0.045), (0.044, 0.040), (0.020, 0.040), (0.018, 0.050), (0.0, 0.050)], (0, 0, 0), dm, segs=48, axis="Y")
    db.box((0.036, 0.004, 0.009), (0, 0.052, 0), st, 0.001); db.cyl(0.006, 0.008, (0, 0.054, 0), st, axis="Y", segs=16)
    for k in range(26): a = 2 * math.pi * k / 26; db.box((0.0016, 0.0012, 0.008), (0.054 * math.cos(a), 0.0455, 0.054 * math.sin(a)), pbr("drum_tick", (0.8, 0.78, 0.7), rough=0.5), 0, rot=(0, -math.degrees(a) + 90, 0))
    d0 = db.done(); me = d0.data; bpy.data.objects.remove(d0); rnd = random.Random(5); drums = []
    for bank in range(3):
        zb = ztop - bank * (bank_h + 0.045)
        b.box((12 * pitch + 0.06, 0.03, bank_h - 0.02), (x0 + 5.5 * pitch, 0.075, zb - bank_h / 2), fr_, 0.004)
        for col in range(12):
            cset = [rnd.randrange(5) for _ in range(3)]
            for row in range(3):
                o = link(bpy.data.objects.new("drum", me)); o.parent = Bp; o.location = (x0 + col * pitch, 0.058, zb - 0.085 - row * rowh); o.rotation_euler = (math.pi, 0, 0); o["tint"] = DRUM_COLS[cset[row]]; o["a"] = 1.0
                ph = rnd.uniform(0, 6.28); o.rotation_mode = "XYZ"
                if row == 0:
                    o.rotation_euler = (math.pi, ph, 0); o.keyframe_insert("rotation_euler", frame=1); o.rotation_euler = (math.pi, ph + 2 * math.pi * speed * END, 0); o.keyframe_insert("rotation_euler", frame=NF); linear(o)
                elif row == 1:
                    n = int(END * speed) + 1
                    for k in range(n + 1):
                        t = k / speed; o.rotation_euler = (math.pi, ph + k * 2 * math.pi / 26, 0); o.keyframe_insert("rotation_euler", frame=fr(t)); o.keyframe_insert("rotation_euler", frame=fr(t + 1 / speed - 0.15))
                else: o.rotation_euler = (math.pi, ph, 0)
                drums.append(o)
    for i in range(3):                                                                                       # the indicator drums, at the right-hand end
        o = link(bpy.data.objects.new("ind", me)); o.parent = Bp; o.location = (W_ / 2 - 0.2, 0.058, ztop - 0.5 - i * 0.2); o.rotation_euler = (math.pi, i * 1.3, 0); o["tint"] = (0.03, 0.03, 0.03); o["a"] = 1.0
    b.box((0.2, 0.03, 0.9), (W_ / 2 - 0.2, 0.075, ztop - 0.7), fr_, 0.004)
    body = b.done(parent=Bp)
    return Bp


def hut(size=(8, 7, 2.9), y_back=1.6):
    """A wartime wooden hut, dim: planked walls, a bare floor."""
    return room(size, 0.0, y_back, wall=pbr("hut_wall", (0.20, 0.21, 0.16), rough=0.75, wear=0.2, bump=0.4, scale=9, stretch=(1, 1, 6)), boards=True)


def shot_bombe():
    """Along the face of the Bombe: rows of drums turning under one hanging lamp."""
    LOOK.update(exposure=-0.1, vignette=0.7, bloom=0.35)
    dark(0.003); hut(); bombe((0, 0.6, 0))
    light("pendant", "SPOT", (-2.2, -0.35, 2.3), (0.0, 0.6, 1.3), 90.0, (1.0, 0.78, 0.5), size=0.05, spot=70)
    light("win", "AREA", (3.2, -1.5, 1.8), (0.2, 0.6, 1.2), 12.0, (0.7, 0.82, 1.0), size=1.2)
    dust(((-1.5, -1.2, 0.8), (1.0, 0.6, 2.2)), n=900, seed=3, size=(0.0006, 0.002))
    camera((-1.25, -0.25, 1.52), (-0.85, -0.32, 1.48), (-0.3, 0.62, 1.40), (0.0, 0.62, 1.36), lens=50, fstop=1.8, shake=0.004, clip=(0.05, 100))
    plate("The Bombe", "Turing and Welchman · built by Harold Keen, British Tabulating Machine Company", L(1) - 0.2)
    note("After the Polish bomba of Rejewski, Różycki and Zygalski, 1938", L(0) + 0.3, L(1) - 0.4)
    note("An impression modelled for this film, not a replica", L(3), END - 0.5)


# ---------------------------------------------------------------- Banburismus: punched sheets
def banbury(length=1.3, height=0.26, cols=160, seed=1, loc=(0, 0, 0), name="banbury"):
    """A Banbury sheet: a long strip printed with columns of the alphabet, one hole punched in each column (the letter of the message there).
    Returns the sheet; lay two over a lit table and slide one: where holes meet, light comes through both."""
    import numpy as np
    cw = length / cols; rh = height * 0.86 / 26; px = 12
    def fn(np):
        rnd = np.random.RandomState(seed); w, h = cols * px, 26 * px; a = np.ones((h, w, 4)); yy, xx = np.mgrid[0:px, 0:px]; disc = ((xx - px / 2 + 0.5) ** 2 + (yy - px / 2 + 0.5) ** 2) < (px * 0.43) ** 2
        for c in range(cols):
            if rnd.rand() < 0.06: continue
            r = rnd.randint(26); a[r * px:(r + 1) * px, c * px:(c + 1) * px, 3][disc] = 0.0
        return a
    im = tex("banbury_%d_%d" % (cols, seed), fn, cols * px, 26 * px)
    def mat(name_, base):
        m = bpy.data.materials.new(name_); nt, N, lk = _nodes(m); out = N("ShaderNodeOutputMaterial"); tc = N("ShaderNodeTexCoord"); mp = N("ShaderNodeMapping")
        mp.inputs["Scale"].default_value = (1 / length, 1 / (height * 0.86), 1); mp.inputs["Location"].default_value = (0.5, 0.5, 0); ti = N("ShaderNodeTexImage"); ti.image = im; ti.interpolation = "Linear"; ti.extension = "CLIP"
        tr = N("ShaderNodeBsdfTransparent"); mx = N("ShaderNodeMixShader"); lk(tc.outputs["Object"], mp.inputs[0]); lk(mp.outputs[0], ti.inputs["Vector"]); lk(ti.outputs["Alpha"], mx.inputs[0]); lk(tr.outputs[0], mx.inputs[1])
        if base == "paper":
            d = N("ShaderNodeBsdfDiffuse"); d.inputs["Color"].default_value = (0.70, 0.62, 0.46, 1); tl = N("ShaderNodeBsdfTranslucent"); tl.inputs["Color"].default_value = (0.75, 0.55, 0.30, 1); m2 = N("ShaderNodeMixShader"); m2.inputs[0].default_value = 0.22
            lk(d.outputs[0], m2.inputs[1]); lk(tl.outputs[0], m2.inputs[2]); lk(m2.outputs[0], mx.inputs[2])
        else:
            d = N("ShaderNodeBsdfDiffuse"); d.inputs["Color"].default_value = (0.25, 0.03, 0.02, 1); lk(d.outputs[0], mx.inputs[2])
        lk(mx.outputs[0], out.inputs["Surface"]); return m, tc
    pm, tc1 = mat(name + "_paper", "paper"); im_, tc2 = mat(name + "_ink", "ink")
    def fn2(bm):
        nx = 60; g = [[bm.verts.new(((i / nx - 0.5) * length, (j - 0.5) * height, 0.0006 * math.sin(i * 0.7))) for j in range(2)] for i in range(nx + 1)]
        for i in range(nx): bm.faces.new((g[i][0], g[i + 1][0], g[i + 1][1], g[i][1]))
    o = mesh_obj(name, fn2, pm, loc=loc); tc1.object = o; tc2.object = o
    cu = bpy.data.curves.new("alpha", "FONT"); f = _font("mono"); cu.font = f if f else cu.font; size = rh * 0.92; cu.size = size; cu.align_x = "CENTER"; cu.align_y = "CENTER"
    cu.body = "\n".join(" ".join(chr(90 - r) * 1 for _ in range((cols + 1) // 2)) for r in range(26)) if False else "\n".join((chr(65 + r) * cols) for r in range(26))
    cu.space_character = cw / (0.6 * size); cu.space_line = rh / size / 1.0
    t = link(bpy.data.objects.new(name + "_print", cu)); cu.materials.append(im_); t.parent = o; t.location = (0, 0, 0.0009); t["a"] = 1.0; t.visible_shadow = False
    bpy.context.view_layer.update(); d = t.dimensions
    if d.x > 0 and d.y > 0: t.scale = ((length - cw * 0.4) / d.x, (height * 0.86 - rh * 0.3) / d.y, 1)
    return o


def shot_hut8():
    """Two punched sheets on a lit table in a dark hut, one sliding over the other: where the holes agree, light comes through."""
    LOOK.update(exposure=-0.5, vignette=0.7, bloom=0.5)
    dark(0.002); b = Build("table"); b.box((2.2, 0.8, 0.04), (0, 0.2, -0.03), wood("desk_wood"), 0.004); b.box((1.7, 0.46, 0.012), (0, 0.15, -0.006), BLACK(), 0.002); b.done()
    g = mesh_obj("lightbox", lambda bm: bmesh.ops.create_grid(bm, x_segments=1, y_segments=1, size=0.5), glow("lightbox", (1.0, 0.86, 0.62), 1.1), loc=(0, 0.15, 0.0003), smooth=False); g.scale = (1.6, 0.2, 1)
    s1 = banbury(seed=1, loc=(-0.05, 0.18, 0.0015)); s1.rotation_euler = (0, 0, math.radians(1.2))
    s2 = banbury(seed=2, loc=(0.1, 0.12, 0.003)); K(s2, "location", 0, (0.16, 0.115, 0.003)); K(s2, "location", END, (0.16 - 0.0081 * 9, 0.115, 0.003)); linear(s2)
    light("rim", "SPOT", (-1.2, 1.0, 0.6), (0, 0.1, 0), 5.0, (0.75, 0.85, 1.0), size=0.1, spot=50)
    camera((-0.22, -0.22, 0.20), (-0.10, -0.24, 0.22), (0.0, 0.13, 0.0), (0.06, 0.13, 0.0), lens=58, fstop=3.5, shake=0.0015, clip=(0.01, 100))
    plate("Banburismus", "Hut 8, Bletchley Park · naval Enigma", L(1) - 0.2, L(3) - 0.4)
    note("A visualisation of the method: sheets modelled for this film", L(1), L(2) - 0.3)
    lower_third("Colossus", "Tommy Flowers, Post Office Research Station · not shown", L(3) + 0.2, END - 0.5)


# ---------------------------------------------------------------- the ACE: a drawing and mercury delay lines
def drawing(size=(0.5, 0.36), loc=(0, 0, 0), rot=0.0, seed=2):
    """An engineering drawing as a blueprint: pale lines on blue paper (boxes joined by lines, a title block). Not a copy of any real sheet."""
    w, h = size; s = sheet(size, loc, rot, paper("blueprint", (0.03, 0.09, 0.26), rough=0.7), curl=0.002, name="drawing"); rnd = random.Random(seed); P = []
    def rect(x, y, a, b): P.append([(x, y), (x + a, y), (x + a, y + b), (x, y + b), (x, y)])
    rect(-w / 2 + 0.012, -h / 2 + 0.012, w - 0.024, h - 0.024); rect(w / 2 - 0.15, -h / 2 + 0.012, 0.138, 0.04); cs = []
    for i in range(5):
        for j in range(3):
            if rnd.random() < 0.2: continue
            x = -w / 2 + 0.05 + i * 0.085 + rnd.uniform(-0.008, 0.008); y = -h / 2 + 0.09 + j * 0.085 + rnd.uniform(-0.008, 0.008); rect(x, y, 0.05, 0.034); cs.append((x, y))
    for (x, y), (x2, y2) in zip(cs, cs[1:]): P.append([(x + 0.05, y + 0.017), (x + 0.066, y + 0.017), (x + 0.066, y2 + 0.017), (x2, y2 + 0.017)] if x2 > x else [(x + 0.025, y + 0.034), (x + 0.025, y + 0.06), (x2 + 0.025, y + 0.06), (x2 + 0.025, y2)])
    for k in range(9): x = -w / 2 + 0.05 + k * 0.012; P.append([(x, h / 2 - 0.035), (x, h / 2 - 0.06)]); 
    P.append([(-w / 2 + 0.05, h / 2 - 0.0475), (-w / 2 + 0.05 + 8 * 0.012, h / 2 - 0.0475)])
    strokes(P, 0.0007, pbr("blue_line", (0.75, 0.82, 0.9), rough=0.8, wear=0), parent=s, z=0.004)
    strokes(scribble(3, 0.12, w / 2 - 0.145, -h / 2 + 0.043, pitch=0.01, seed=seed) + scribble(2, 0.2, -w / 2 + 0.2, h / 2 - 0.04, pitch=0.012, seed=seed + 1), 0.0005, pbr("blue_line", (0.75, 0.82, 0.9)), parent=s, z=0.004)
    return s


def delay_lines(loc=(0, 0, 0), n=6, length=1.5, rot=0.0):
    """A rack of mercury delay lines: steel tubes about 1.5 m long lying side by side, each with an end fitting and a lead. An impression."""
    st = STEEL(); bk = BLACK(); br = BRASS(); b = Build("delay_lines"); pitch = 0.075
    for sx in (-1, 1):
        b.box((0.03, pitch * n + 0.06, 0.16), (sx * (length / 2 - 0.12), 0, 0.08), bk, 0.003)
    b.box((length + 0.1, pitch * n + 0.1, 0.02), (0, 0, 0.01), wood("bench", (0.12, 0.08, 0.05), (0.04, 0.025, 0.015), rough=0.6, coat=0), 0.003)
    for i in range(n):
        y = (i - (n - 1) / 2) * pitch
        b.cyl(0.016, length, (0, y, 0.13), st, axis="X", segs=28)
        for sx in (-1, 1):
            b.cyl(0.024, 0.05, (sx * (length / 2 + 0.01), y, 0.13), br, axis="X", segs=28); b.cyl(0.012, 0.03, (sx * (length / 2 + 0.05), y, 0.13), bk, axis="X", segs=20)
            b.cyl(0.004, 0.03, (sx * (length / 2 - 0.02), y, 0.165), br, segs=10)
    return b.done(loc, (0, 0, rot))


def shot_ace():
    """A drawing on the desk in lamplight; beyond it, mercury delay-line tubes running away into the dark."""
    LOOK.update(exposure=-0.3, vignette=0.65)
    dark(0.003); desk(loc=(0, 0.6), size=(2.4, 1.9)); drawing(loc=(-0.22, -0.02, 0), rot=12); pencil((-0.02, -0.14, 0.006), rot=150, col=(0.1, 0.25, 0.12))
    delay_lines((0.34, 0.80, 0), rot=68, length=1.4, n=5)
    light("lamp", "SPOT", (-0.7, 0.2, 0.75), (0.1, 0.2, 0.08), 45.0, (1.0, 0.80, 0.55), size=0.04, spot=75)
    light("cool", "AREA", (1.4, 1.6, 0.9), (0.3, 0.6, 0.1), 14.0, (0.6, 0.75, 1.0), size=0.5)
    dust(((-0.6, -0.5, 0.03), (0.7, 0.7, 0.6)), n=200, seed=8, size=(0.0003, 0.0009))
    camera((-0.30, -0.62, 0.40), (-0.12, -0.60, 0.36), (0.06, 0.16, 0.11), (0.10, 0.18, 0.11), lens=50, fstop=2.8, shake=0.002, clip=(0.01, 100))
    plate("The ACE", "Automatic Computing Engine · design report, 1945 to 1946 · National Physical Laboratory", L(0) + 0.6, L(2) - 0.3)
    note("Drawing and delay lines modelled for this film: not copies of the originals", L(1), L(2) - 0.4)
    lower_third("Pilot ACE", "First program run: 1950", L(2) + D(2) * 0.4, END - 0.5)


# ---------------------------------------------------------------- Manchester: a cathode-ray tube store and a console
def tube_face(name="tube_dots", n=16, col=(0.35, 1.0, 0.45), every=0.5, seed=0):
    """The face of a cathode-ray tube showing a grid of bright and dim dots that changes: a picture of a tube store's monitor, not data."""
    m = bpy.data.materials.new(name); nt, N, lk = _nodes(m); out = N("ShaderNodeOutputMaterial"); em = N("ShaderNodeEmission"); tc = N("ShaderNodeTexCoord")
    mp = N("ShaderNodeMapping"); mp.inputs["Scale"].default_value = (n / 0.17, n / 0.17, 1); mp.inputs["Location"].default_value = (n / 2, n / 2, 0); lk(tc.outputs["Object"], mp.inputs[0])
    fl = N("ShaderNodeVectorMath"); fl.operation = "FLOOR"; fc = N("ShaderNodeVectorMath"); fc.operation = "FRACTION"; lk(mp.outputs[0], fl.inputs[0]); lk(mp.outputs[0], fc.inputs[0])
    sb = N("ShaderNodeVectorMath"); sb.operation = "SUBTRACT"; sb.inputs[1].default_value = (0.5, 0.5, 0.0); lk(fc.outputs[0], sb.inputs[0]); ln = N("ShaderNodeVectorMath"); ln.operation = "LENGTH"; lk(sb.outputs[0], ln.inputs[0])
    wn = N("ShaderNodeTexWhiteNoise"); wn.noise_dimensions = "4D"; tm = N("ShaderNodeValue"); lk(fl.outputs[0], wn.inputs["Vector"]); lk(tm.outputs[0], wn.inputs["W"])
    for k in range(int(END / every) + 2): tm.outputs[0].default_value = float(k + seed * 37); tm.outputs[0].keyframe_insert("default_value", frame=fr(k * every))
    try:
        act = nt.animation_data.action
        for layer in act.layers:
            for strip in layer.strips:
                for slot in act.slots:
                    for fcu in strip.channelbag(slot).fcurves:
                        for kp in fcu.keyframe_points: kp.interpolation = "CONSTANT"
    except Exception as e: print("tube:", e)
    big = N("ShaderNodeMath"); big.operation = "GREATER_THAN"; big.inputs[1].default_value = 0.55; lk(wn.outputs["Value"], big.inputs[0])
    rad = N("ShaderNodeMapRange"); rad.inputs["To Min"].default_value = 0.12; rad.inputs["To Max"].default_value = 0.34; lk(big.outputs[0], rad.inputs["Value"])
    dot = N("ShaderNodeMath"); dot.operation = "LESS_THAN"; lk(ln.outputs["Value"], dot.inputs[0]); lk(rad.outputs[0], dot.inputs[1])
    gd = N("ShaderNodeTexGradient"); gd.gradient_type = "SPHERICAL"; mp2 = N("ShaderNodeMapping"); mp2.inputs["Scale"].default_value = (1 / 0.085, 1 / 0.085, 0); lk(tc.outputs["Object"], mp2.inputs[0]); lk(mp2.outputs[0], gd.inputs[0])
    edge = N("ShaderNodeMath"); edge.operation = "GREATER_THAN"; edge.inputs[1].default_value = 0.28; lk(gd.outputs["Fac"], edge.inputs[0])
    mu = N("ShaderNodeMath"); mu.operation = "MULTIPLY"; lk(dot.outputs[0], mu.inputs[0]); lk(edge.outputs[0], mu.inputs[1]); st = N("ShaderNodeMath"); st.operation = "MULTIPLY_ADD"; st.inputs[1].default_value = 3.0; st.inputs[2].default_value = 0.03
    lk(mu.outputs[0], st.inputs[0]); lk(st.outputs[0], em.inputs["Strength"]); em.inputs["Color"].default_value = (*col, 1); lk(em.outputs[0], out.inputs["Surface"]); return m


def console(loc=(0, 0, 0)):
    """An early computer's control desk: a sloping panel with a round monitor tube, rows of switches and keys; racks of valves behind. An impression."""
    C = link(bpy.data.objects.new("console", None)); C.location = loc; bk = pbr("crackle", (0.02, 0.022, 0.02), rough=0.55, wear=0.3, bump=0.6, scale=600); st = STEEL(); bake = BAKELITE(); cream = pbr("key_top", (0.75, 0.70, 0.55), rough=0.4)
    b = Build("console_body"); b.box((1.3, 0.6, 0.72), (0, 0.3, 0.36), pbr("console_grey", (0.07, 0.075, 0.07), rough=0.5, wear=0.4, scale=12), 0.006)
    b.box((1.3, 0.5, 0.02), (0, 0.22, 0.80), bk, 0.004, rot=(22, 0, 0)); b.box((1.3, 0.04, 0.62), (0, 0.50, 1.18), bk, 0.004, rot=(-6, 0, 0))
    for (x, r) in ((-0.3, 0.085), (0.0, 0.085), (0.3, 0.085)):
        b.lathe([(r + 0.022, 0), (r + 0.022, 0.012), (r + 0.004, 0.018), (r, 0.004), (r, 0.0)], (x, 0.468, 1.26), st, segs=48, axis="Y", cap=False)
    for row in range(2):
        for i in range(20):
            x = (i - 9.5) * 0.052 + (0.026 if False else 0); yk = 0.07 + row * 0.11; zk = 0.745 + row * 0.044
            b.cyl(0.011, 0.006, (x, yk, zk + 0.012), st, segs=16, rot=(22, 0, 0)); b.cyl(0.003, 0.028, (x, yk - 0.004 * (1 if (i * 7 + row * 3) % 3 else -1), zk + 0.028), st, segs=8, rot=(22 + (18 if (i * 7 + row * 3) % 3 else -18), 0, 0))
    for i in range(32):
        x = (i - 15.5) * 0.034; b.cyl(0.0105, 0.012, (x, 0.30, 0.842), bake, segs=16, rot=(22, 0, 0)); b.cyl(0.0085, 0.002, (x, 0.297, 0.849), cream if i % 5 else pbr("key_red", (0.4, 0.04, 0.03), rough=0.4), segs=16, rot=(22, 0, 0))
    body = b.done(parent=C)
    for k, x in enumerate((-0.3, 0.0, 0.3)):
        f = mesh_obj("tube_face", lambda bm: bmesh.ops.create_circle(bm, cap_ends=True, segments=48, radius=0.085), tube_face("tube_dots%d" % k, every=0.4 + 0.17 * k, seed=k), loc=(x, 0.455, 1.262), smooth=False)
        f.rotation_euler = (math.radians(90 - 6), 0, 0); f.parent = C
    return C


def valves(loc=(0, 0, 0), cols=16, rows=9, width=1.3, height=1.7, seed=1):
    """A rack of thermionic valves seen from the front: rows of small glass tubes, each with a dull orange heater. Meant to sit out of focus."""
    rnd = random.Random(seed); b = Build("valves"); fr_ = BLACK(); gl = pbr("valve_glass", (0.05, 0.05, 0.05), rough=0.08, spec=0.8); ht = glow("heater", (1.0, 0.42, 0.10), 16.0)
    for sx in (-1, 1): b.box((0.04, 0.04, height), (sx * width / 2, 0, height / 2), fr_, 0.003)
    for r in range(rows):
        z = 0.18 + r * (height - 0.25) / (rows - 1); b.box((width, 0.10, 0.012), (0, 0, z), fr_, 0.002)
        for c in range(cols):
            if rnd.random() < 0.08: continue
            x = (c - (cols - 1) / 2) * (width - 0.12) / (cols - 1); b.cyl(0.014, 0.07, (x, -0.02, z + 0.041), gl, segs=12); b.cyl(0.004, 0.022, (x, -0.02, z + 0.03), ht, segs=6)
    return b.done(loc)


def shot_manchester():
    """A monitor tube of dots and rows of switches in a dark machine room, valves glowing behind."""
    LOOK.update(exposure=0.0, vignette=0.7, bloom=0.6)
    dark(0.002); room((12, 8, 3.2), 0, 3.4, boards=False, wall=pbr("lab_wall", (0.06, 0.065, 0.06), rough=0.8))
    console((0, 0, 0))
    for i, x in enumerate((0.9, 2.3, 3.7)): valves((x, 2.2 + 0.25 * i, 0.25), seed=i)
    light("key", "SPOT", (-2.2, -1.0, 2.2), (0, 0.3, 0.95), 60.0, (0.85, 0.9, 1.0), size=0.08, spot=45)
    dust(((-1.0, -0.8, 0.8), (0.6, 0.4, 1.6)), n=200, seed=8, size=(0.0005, 0.0012))
    camera((-1.05, -0.50, 1.12), (-0.86, -0.62, 1.16), (0.0, 0.42, 1.08), (0.06, 0.42, 1.06), lens=45, fstop=2.0, shake=0.003, clip=(0.05, 100))
    plate("Manchester", "The “Baby” ran its first program on 21 June 1948 · Williams, Kilburn and Tootill", L(0) + 0.6)
    note("An impression of an early control desk and its monitor tubes, not a replica", L(1), END - 0.5)


# ---------------------------------------------------------------- Turochamp: a chessboard and a sheet of rules
PIECES = {
    "p": (0.046, [(0, 0), (.36, 0), (.38, .06), (.30, .14), (.16, .22), (.12, .50), (.20, .56), (.12, .62), (.20, .72), (.22, .82), (.16, .94), (0, 1.0)]),
    "r": (0.056, [(0, 0), (.38, 0), (.40, .06), (.30, .14), (.22, .22), (.19, .66), (.27, .72), (.27, 1.0), (.19, 1.0), (.19, .88), (0, .88)]),
    "b": (0.070, [(0, 0), (.36, 0), (.38, .05), (.28, .12), (.16, .20), (.11, .56), (.20, .60), (.11, .65), (.17, .76), (.15, .86), (.06, .95), (.07, .98), (0, 1.0)]),
    "q": (0.080, [(0, 0), (.38, 0), (.40, .05), (.30, .11), (.18, .18), (.12, .60), (.22, .64), (.13, .68), (.20, .86), (.14, .88), (.10, .93), (.06, .98), (0, 1.0)]),
    "k": (0.088, [(0, 0), (.38, 0), (.40, .05), (.30, .10), (.19, .17), (.13, .58), (.23, .62), (.14, .66), (.21, .82), (.10, .86), (.03, .88), (.03, 1.0), (0, 1.0)]),
    "n": (0.062, [(0, 0), (.38, 0), (.40, .06), (.30, .14), (.20, .22), (.18, .30), (0, .30)]),
}


def chess_set(loc=(0, 0, 0), sq=0.046, rot=0.0):
    """A wooden board with a game in progress (a made-up position, not the game of 1952). White is nearest the camera before rot."""
    Cb = link(bpy.data.objects.new("chess", None)); Cb.location = loc; Cb.rotation_euler = (0, 0, math.radians(rot))
    lt = wood("sq_light", (0.55, 0.40, 0.22), (0.42, 0.30, 0.16), rough=0.35, grain=2.0); dk = wood("sq_dark", (0.13, 0.06, 0.03), (0.06, 0.03, 0.015), rough=0.35, grain=2.0); b = Build("board")
    b.box((sq * 8 + 0.04, sq * 8 + 0.04, 0.016), (0, 0, 0.008), wood("board_edge", (0.10, 0.05, 0.025), (0.04, 0.02, 0.01)), 0.003)
    for i in range(8):
        for j in range(8): b.box((sq, sq, 0.002), ((i - 3.5) * sq, (j - 3.5) * sq, 0.0165), dk if (i + j) % 2 == 0 else lt, 0.0003)
    b.done(parent=Cb)
    wm = pbr("boxwood", (0.62, 0.46, 0.24), rough=0.3, wear=0.3, coat=0.3); bm_ = pbr("ebony", (0.025, 0.02, 0.018), rough=0.25, wear=0.3, coat=0.3)
    pos = {"w": "ke1 qd2 ra1 rf1 bc4 ne5 pa2 pb2 pc3 pd4 pf2 pg3 ph2", "b": "kg8 qe7 ra8 rf8 bb7 nf6 pa7 pb6 pc7 pe6 pf7 pg7 ph6"}
    for side, lst in pos.items():
        pb = Build("men_" + side); mat = wm if side == "w" else bm_
        for it in lst.split():
            kind, f, r = it[0], ord(it[1]) - 97, int(it[2]) - 1; h, prof = PIECES[kind]; x, y = (f - 3.5) * sq, (r - 3.5) * sq
            pb.lathe([(a * h * (0.5 if kind != "p" else 0.6) * 1.0, z * h) for a, z in prof], (x, y, 0.0175), mat, segs=28)
            if kind == "k": pb.box((0.012, 0.004, 0.004), (x, y, 0.0175 + h * 0.955), mat, 0.0006)
            if kind == "n":
                d = 1 if side == "w" else -1; pb.box((0.016, 0.022, 0.034), (x, y + d * 0.001, 0.0175 + h * 0.5), mat, 0.004, rot=(-12 * d, 0, 0)); pb.box((0.013, 0.030, 0.015), (x, y + d * 0.010, 0.0175 + h * 0.84), mat, 0.004, rot=(28 * d, 0, 0))
                pb.box((0.004, 0.006, 0.012), (x, y - d * 0.004, 0.0175 + h * 0.98), mat, 0.001)
        pb.done(parent=Cb)
    return Cb


def shot_chess():
    """A chessboard in lamplight with a sheet of handwritten rules beside it."""
    LOOK.update(exposure=-0.3, vignette=0.65)
    dark(0.003); desk(loc=(0, 0.2), size=(1.8, 0.9)); chess_set((-0.10, 0.16, 0), rot=24)
    s = sheet(loc=(0.21, 0.10, 0), rot=-10); strokes(scribble(24, 0.17, -0.085, 0.125, pitch=0.0102, seed=7, indent=(0, 5, 11, 18)), 0.0005, ink("pen_ink", (0.03, 0.03, 0.08)), parent=s, z=0.0018)
    pencil((0.27, 0.02, 0.003), rot=110)
    light("lamp", "SPOT", (0.75, -0.15, 0.62), (-0.05, 0.12, 0.02), 30.0, (1.0, 0.76, 0.48), size=0.04, spot=70)
    light("moon", "AREA", (-1.5, 1.2, 0.9), (0, 0.2, 0.05), 6.0, (0.6, 0.75, 1.0), size=0.6)
    dust(((-0.5, -0.5, 0.03), (0.6, 0.5, 0.5)), n=260, seed=12, size=(0.0003, 0.0008))
    camera((0.22, -0.56, 0.17), (0.05, -0.58, 0.20), (-0.08, 0.12, 0.05), (-0.10, 0.12, 0.05), lens=60, fstop=2.4, shake=0.0015, clip=(0.01, 100))
    plate("Turochamp", "A chess program on paper · Turing and David Champernowne, 1948")
    note("The position shown is made up, not the game he played", L(1), L(2) - 0.2)


# ---------------------------------------------------------------- the imitation game: two teleprinters either side of a screen
def teleprinter(loc=(0, 0, 0), rot=0.0, paper_rise=0.05):
    """A teleprinter of about 1950 on its table: a dark housing, a keyboard, a platen with paper feeding up out of it. An impression."""
    Tp = link(bpy.data.objects.new("teleprinter", None)); Tp.location = loc; Tp.rotation_euler = (0, 0, math.radians(rot))
    bk = pbr("crackle", (0.02, 0.022, 0.02), rough=0.55, wear=0.3, bump=0.6, scale=600); st = STEEL(); bake = BAKELITE(); b = Build("tp_body"); tw = wood("table_wood", (0.14, 0.08, 0.04), (0.05, 0.03, 0.015), rough=0.5)
    b.box((0.75, 0.6, 0.03), (0, 0, 0.72), tw, 0.004)
    for sx in (-1, 1):
        for sy in (-1, 1): b.box((0.045, 0.045, 0.71), (sx * 0.33, sy * 0.25, 0.355), tw, 0.003)
    z0 = 0.735; b.box((0.46, 0.40, 0.17), (0, 0.05, z0 + 0.085), bk, 0.012); b.box((0.40, 0.14, 0.05), (0, -0.20, z0 + 0.03), bk, 0.008, rot=(12, 0, 0))
    b.cyl(0.032, 0.36, (0, 0.10, z0 + 0.185), bake, axis="X", segs=28); b.cyl(0.02, 0.03, (0.215, 0.10, z0 + 0.185), st, axis="X", segs=20); b.cyl(0.02, 0.03, (-0.215, 0.10, z0 + 0.185), st, axis="X", segs=20)
    for r in range(3):
        for i in range(10 - r % 2):
            b.cyl(0.011, 0.012, ((i - (9 - r % 2) / 2) * 0.036, -0.245 + r * 0.035, z0 + 0.052 + r * 0.009), bake, segs=14, rot=(12, 0, 0))
    b.done(parent=Tp)
    def fn(bm):
        n = 14; w = 0.22; pts = [(0.10 - 0.034, 0.185)] + [(0.10 - 0.034 * math.cos(a), 0.185 + 0.034 * math.sin(a) + 0.001) for a in [math.pi * 0.5 * k / 4 for k in range(1, 4)]] + [(0.10 + 0.01 * k, 0.222 + 0.05 * k - 0.004 * k * k) for k in range(1, n)]
        g = [[bm.verts.new((sx * w / 2, y, z)) for sx in (-1, 1)] for y, z in pts]
        for a, c in zip(g, g[1:]): bm.faces.new((a[0], a[1], c[1], c[0]))
    pp = mesh_obj("tp_paper", fn, paper("tp_paper", (0.85, 0.82, 0.72)), loc=(0, 0, z0)); pp.parent = Tp
    K(pp, "location", 0, (0, 0, z0 - paper_rise)); K(pp, "location", END, (0, 0, z0)); linear(pp)
    return Tp


def partition(loc=(0, 0, 0), panels=3, w=0.62, h=1.85):
    """A folding screen: cloth panels in wooden frames, standing in a zigzag."""
    b = Build("partition"); fw = wood("screen_frame", (0.10, 0.055, 0.03), (0.04, 0.02, 0.01), rough=0.5, axis=2); cl = pbr("screen_cloth", (0.30, 0.29, 0.24), rough=0.9, wear=0.1, bump=0.5, scale=300); y = -w * panels / 2 * 0.94
    for i in range(panels):
        a = 20 if i % 2 == 0 else -20; ca, sa = math.cos(math.radians(a)), math.sin(math.radians(a)); cy = y + w * ca / 2; cx = (w * sa / 2) * (1 if True else -1) - w * math.sin(math.radians(20)) / 2
        b.box((0.012, w - 0.05, h - 0.1), (cx, cy, h / 2 + 0.02), cl, 0.002, rot=(0, 0, -a))
        for s_ in (-1, 1): b.box((0.03, 0.035, h), (cx + s_ * w * sa / 2 * 0.96, cy + s_ * w * ca / 2 * 0.96, h / 2), fw, 0.004, rot=(0, 0, -a))
        b.box((0.03, w, 0.04), (cx, cy, h - 0.02), fw, 0.004, rot=(0, 0, -a)); b.box((0.03, w, 0.04), (cx, cy, 0.10), fw, 0.004, rot=(0, 0, -a)); y += w * ca
    return b.done(loc)


def shot_game():
    """Two teleprinters either side of a screen, in a dim room lit by one tall window: the imitation game."""
    LOOK.update(exposure=0.0, vignette=0.75, bloom=0.5, saturation=0.85)
    dark(0.002); room((9, 9, 3.4), 0, 3.0, boards=False, wall=pbr("court_wall", (0.07, 0.075, 0.07), rough=0.85)); tall_window(0.0, 3.0, z0=1.0, w=1.5, h=1.9, glow_=1.6)
    teleprinter((-1.15, 0.7, 0), rot=-90 - 14); teleprinter((1.15, 0.7, 0), rot=90 + 14); partition((0, 0.75, 0), panels=3, w=0.6, h=1.7)
    light("through", "SPOT", (0.0, 6.5, 3.8), (0.0, 0.4, 0.3), 3200.0, (0.8, 0.88, 1.0), size=0.05, spot=42)
    light("warmL", "SPOT", (-1.5, -0.6, 2.4), (-1.15, 0.7, 0.85), 55.0, (1.0, 0.78, 0.5), size=0.05, spot=38)
    light("warmR", "SPOT", (1.5, -0.6, 2.4), (1.15, 0.7, 0.85), 55.0, (1.0, 0.78, 0.5), size=0.05, spot=38)
    haze(((-1.7, -0.2, 0.0), (1.7, 2.9, 3.0)), density=0.05)
    dust(((-1.6, -1.4, 0.4), (1.6, 1.2, 2.0)), n=500, seed=14, size=(0.0006, 0.0018))
    camera((0.30, -3.4, 1.20), (0.12, -2.9, 1.18), (0.0, 0.7, 1.0), (0.0, 0.7, 1.0), lens=38, fstop=2.8, shake=0.006, clip=(0.05, 100))
    plate("The imitation game", "“Computing Machinery and Intelligence” · Mind, 1950", L(1) - 0.2)
    c = text("“I propose to consider the question, ‘Can machines think?’”", 0, -2.6, 0.40, "italic", col=CREAM, ax="CENTER"); show(c, L(0) + 0.3, L(1) - 0.5, dur=0.6)
    c2 = text("Alan Turing, the first sentence of the paper", 0, -3.1, 0.22, "light", col=(0.8, 0.8, 0.78, 1), ax="CENTER"); show(c2, L(0) + 0.6, L(1) - 0.5, dur=0.6)


# ---------------------------------------------------------------- morphogenesis: a reaction-diffusion pattern, computed
def rd_frames(n, size=224, steps=26):
    """A two-chemical reaction-diffusion system (the Gray-Scott model, one of the family Turing's 1952 paper founded) run from a few seeds,
    one picture per frame of the shot -> build/doc/tex/rd/rd_0001.png ... The feed and kill rates vary across the dish, so one side makes
    spots and the other stripes. Returns the first file."""
    import numpy as np
    d = os.path.join(BUILD, "tex", "rd"); first = os.path.join(d, "rd_0001.png")
    if os.path.exists(os.path.join(d, "rd_%04d.png" % n)) and not os.path.exists(os.path.join(d, "rd_%04d.png" % (n + 1))): return first
    import shutil; shutil.rmtree(d, ignore_errors=True); os.makedirs(d); rs = np.random.RandomState(4); U = np.ones((size, size)); V = np.zeros((size, size))
    for _ in range(26):
        x, y = rs.randint(8, size - 8, 2); U[y - 3:y + 3, x - 3:x + 3] = 0.5; V[y - 3:y + 3, x - 3:x + 3] = 0.25
    xs = np.linspace(0, 1, size)[None, :] * np.ones((size, 1)); F = 0.026 + 0.012 * xs; k = 0.054 + 0.010 * xs; Du, Dv = 0.16, 0.08
    lap = lambda A: np.roll(A, 1, 0) + np.roll(A, -1, 0) + np.roll(A, 1, 1) + np.roll(A, -1, 1) - 4 * A
    for f in range(1, n + 1):
        for _ in range(steps):
            uvv = U * V * V; U += Du * lap(U) - uvv + F * (1 - U); V += Dv * lap(V) + uvv - (F + k) * V
        t = np.clip(V / 0.33, 0, 1) ** 0.8; a = np.ones((size, size, 4)); lo = np.array([0.80, 0.70, 0.46]); hi = np.array([0.10, 0.045, 0.02])
        a[..., :3] = lo[None, None, :] * (1 - t[..., None]) + hi[None, None, :] * t[..., None]
        im = bpy.data.images.new("rd", size, size, alpha=False); im.pixels.foreach_set(a.astype("float32").ravel()); im.filepath_raw = os.path.join(d, "rd_%04d.png" % f); im.file_format = "PNG"; im.save(); bpy.data.images.remove(im)
    return first


def shot_pattern():
    """A dish on a dark bench in which a pattern of spots and stripes grows: computed for this film from reaction-diffusion equations."""
    LOOK.update(exposure=-0.2, vignette=0.7)
    dark(0.003); desk(loc=(0, 0.2), size=(1.8, 0.9), mat=wood("lab_bench", (0.05, 0.035, 0.025), (0.02, 0.014, 0.01), rough=0.45))
    im = bpy.data.images.load(rd_frames(NF)); im.source = "SEQUENCE"
    m = bpy.data.materials.new("rd"); m.use_nodes = True; nt = m.node_tree; bsdf = next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED"); ti = nt.nodes.new("ShaderNodeTexImage"); ti.image = im
    ti.image_user.frame_duration = NF; ti.image_user.frame_start = 1; ti.image_user.frame_offset = 0; ti.image_user.use_auto_refresh = True; tc = nt.nodes.new("ShaderNodeTexCoord"); mp = nt.nodes.new("ShaderNodeMapping")
    mp.inputs["Scale"].default_value = (1 / 0.2, 1 / 0.2, 1); mp.inputs["Location"].default_value = (0.5, 0.5, 0); nt.links.new(tc.outputs["Object"], mp.inputs[0]); nt.links.new(mp.outputs[0], ti.inputs["Vector"])
    nt.links.new(ti.outputs["Color"], bsdf.inputs["Base Color"]); bsdf.inputs["Roughness"].default_value = 0.22; bsdf.inputs["Coat Weight"].default_value = 0.5; bsdf.inputs["Coat Roughness"].default_value = 0.05
    mesh_obj("agar", lambda bm: bmesh.ops.create_circle(bm, cap_ends=True, segments=64, radius=0.0865), m, loc=(0, 0.1, 0.006), smooth=False)
    b = Build("dish"); b.lathe([(0.0, 0.0005), (0.090, 0.0005), (0.090, 0.018), (0.0875, 0.018), (0.0875, 0.003), (0.0, 0.003)], (0, 0.1, 0), glass(), segs=72); b.done()
    b = Build("lid"); b.lathe([(0.0, 0.0), (0.094, 0.0), (0.094, 0.002), (0.0, 0.002)], (0, 0, 0), glass(), segs=72); b.box((0.0, 0.0, 0.0), (0, 0, 0), glass(), 0)
    lid = Build("lid2"); lid.lathe([(0.0915, 0.0), (0.094, 0.0), (0.094, 0.016), (0.0, 0.016), (0.0, 0.0135), (0.0915, 0.0135)], (0.21, 0.22, 0.0005), glass(), segs=72); lid.done()
    s = sheet(loc=(-0.25, 0.16, 0), rot=14); strokes(scribble(20, 0.16, -0.08, 0.12, pitch=0.011, seed=21, indent=(0, 6)), 0.0005, ink("pen_ink", (0.03, 0.03, 0.08)), parent=s, z=0.0018)
    light("lamp", "SPOT", (-0.55, 0.55, 0.6), (0, 0.1, 0), 26.0, (1.0, 0.82, 0.6), size=0.05, spot=60)
    light("cool", "AREA", (0.9, -0.3, 0.6), (0, 0.1, 0), 3.0, (0.6, 0.75, 1.0), size=0.5)
    dust(((-0.4, -0.4, 0.03), (0.4, 0.4, 0.4)), n=160, seed=15, size=(0.0003, 0.0008))
    camera((0.10, -0.26, 0.26), (0.04, -0.20, 0.24), (0.0, 0.09, 0.0), (0.0, 0.095, 0.0), lens=60, fstop=3.2, shake=0.0015, clip=(0.01, 100))
    plate("Morphogenesis", "“The Chemical Basis of Morphogenesis” · 1952", L(0) + 0.3)
    note("A reaction-diffusion pattern computed for this film (Gray-Scott model): not a figure from the paper", L(1), END - 0.5)


# ---------------------------------------------------------------- 1952, 1954, and after
def chair(loc=(0, 0, 0), rot=0.0):
    """A plain wooden chair."""
    w = wood("chair_wood", (0.10, 0.055, 0.03), (0.04, 0.02, 0.01), rough=0.45, axis=2); b = Build("chair"); b.box((0.42, 0.42, 0.03), (0, 0, 0.45), w, 0.006)
    for sx in (-1, 1):
        b.box((0.035, 0.035, 0.44), (sx * 0.18, -0.18, 0.22), w, 0.004); b.box((0.035, 0.035, 0.95), (sx * 0.18, 0.19, 0.475), w, 0.004, rot=(-4, 0, 0))
    b.box((0.40, 0.025, 0.06), (0, 0.215, 0.90), w, 0.004, rot=(-4, 0, 0)); b.box((0.40, 0.02, 0.04), (0, 0.205, 0.70), w, 0.004, rot=(-4, 0, 0))
    for i in range(4): b.box((0.03, 0.015, 0.18), ((i - 1.5) * 0.085, 0.21, 0.80), w, 0.003, rot=(-4, 0, 0))
    for sx in (-1, 1): b.box((0.02, 0.36, 0.02), (sx * 0.18, 0.0, 0.2), w, 0.003)
    return b.done(loc, (0, 0, rot))


def tall_window(x=0.0, y=3.0, z0=0.9, w=1.3, h=1.9, glow_=2.0, col=(0.75, 0.85, 1.0)):
    """A window in the back wall, seen from inside: bright frosted panes behind dark glazing bars."""
    g = mesh_obj("panes", lambda bm: bmesh.ops.create_grid(bm, x_segments=1, y_segments=1, size=0.5), glow("panes", col, glow_), loc=(x, y - 0.02, z0 + h / 2), smooth=False); g.scale = (w, h, 1); g.rotation_euler = (math.pi / 2, 0, 0)
    b = Build("glazing"); fm = pbr("window_paint", (0.05, 0.05, 0.045), rough=0.6)
    for i in range(4): b.box((0.035 if 0 < i < 3 else 0.07, 0.05, h + 0.1), (x - w / 2 + w * i / 3, y - 0.05, z0 + h / 2), fm, 0.003)
    for j in range(5): b.box((w + 0.1, 0.05, 0.035 if 0 < j < 4 else 0.07), (x, y - 0.05, z0 + h * j / 4), fm, 0.003)
    b.box((w + 0.3, 0.16, 0.04), (x, y - 0.08, z0 - 0.04), fm, 0.004)
    return g, b.done()


def shot_trial():
    """An empty chair against a tall window, in air you can see the light in."""
    LOOK.update(exposure=-0.2, vignette=0.75, bloom=0.5, saturation=0.8)
    dark(0.002); room((8, 9, 3.4), 0, 3.0, boards=False, wall=pbr("court_wall", (0.07, 0.075, 0.07), rough=0.85)); tall_window(0.2, 3.0)
    chair((-0.25, 0.9, 0), rot=-28)
    light("through", "SPOT", (0.5, 6.5, 3.6), (0.0, 0.6, 0.0), 2600.0, (0.8, 0.88, 1.0), size=0.05, spot=36)
    haze(((-1.6, -0.2, 0.0), (1.8, 2.9, 3.1)), density=0.055)
    dust(((-1.2, -1.2, 0.3), (1.2, 1.6, 2.0)), n=500, seed=16, size=(0.0006, 0.0018))
    camera((0.5, -3.2, 1.05), (0.3, -2.8, 1.05), (0.0, 1.0, 1.15), (0.0, 1.0, 1.15), lens=45, fstop=2.8, shake=0.005, clip=(0.05, 100))
    plate("1952", "Tried and convicted of “gross indecency” · 31 March 1952", L(0) + 0.6)


def shot_death():
    """His desk at night. The lamp goes out."""
    LOOK.update(exposure=-0.3, vignette=0.75)
    dark(0.004); desk(loc=(0, 0.2), size=(1.8, 0.9)); t = W(0, 0.62)
    lamp, lo, bulb, shade = desk_lamp((0.30, 0.40, 0), aim=(0.0, 0.08, 0), power=14.0, height=0.27)
    e = lo.data.energy
    for sec, kf in ((0, 1.0), (t, 1.0), (t + 0.25, 0.0)): lo.data.energy = e * kf; lo.data.keyframe_insert("energy", frame=fr(sec)); K(bulb, '["a"]', sec, kf)
    s = sheet(loc=(-0.02, 0.05, 0), rot=6); strokes(scribble(22, 0.16, -0.08, 0.12, pitch=0.0105, seed=31, indent=(0, 9)), 0.0005, ink("pen_ink", (0.03, 0.03, 0.08)), parent=s, z=0.0018)
    pencil((0.12, -0.02, 0.002), rot=35); books((-0.42, 0.36, 0), n=3, seed=8, rot=10)
    window((-2.2, 2.2, 1.9), (0, 0.1, 0), power=1.1, size=(1.4, 1.7), dist=3.0, col=(0.55, 0.7, 1.0))
    dust(((-0.5, -0.5, 0.03), (0.5, 0.5, 0.5)), n=200, seed=18, size=(0.0003, 0.0008))
    camera((-0.28, -0.78, 0.34), (-0.20, -0.86, 0.36), (0.06, 0.15, 0.10), (0.06, 0.15, 0.10), lens=50, fstop=2.8, shake=0.002, clip=(0.01, 100))
    plate("7 June 1954", "Wilmslow, Cheshire · aged 41", L(0) + 0.3)
    note("Inquest verdict: suicide. The evidence has since been questioned", L(1) + 0.2, END - 0.5)


def shot_legacy():
    """Morning. The tape runs on; the years after pass as plates; the title returns with the credits."""
    LOOK.update(exposure=-0.3, vignette=0.6)
    dark(0.004); desk(loc=(0, 0.15)); tape_rig(every=1.3, t_start=0.4, written=40); tape_head()
    window((-2.4, 1.6, 1.5), (0.02, 0, 0), power=3.0, size=(1.6, 1.8), dist=3.0, col=(1.0, 0.88, 0.7))
    dust(((-0.5, -0.5, 0.01), (0.5, 0.5, 0.45)), n=500, seed=22, size=(0.0003, 0.0008))
    camera((-0.10, -0.30, 0.15), (-0.30, -0.36, 0.26), (0.0, 0.0, 0.006), (0.03, 0.0, 0.006), lens=50, fstop=3.5, shake=0.0015, clip=(0.01, 100))
    lower_third("2009", "The British government apologises", L(0) + 0.3, W(0, 0.55))
    lower_third("2013", "A royal pardon", W(0, 0.55) + 0.2, L(1) - 0.2)
    lower_third("2017", "“Turing’s law”: the Policing and Crime Act", L(1) + 0.2, L(2) - 0.2)
    lower_third("2021", "The Bank of England £50 note", L(2) + 0.2, W(2, 0.5))
    lower_third("A. M. Turing Award", "Association for Computing Machinery, since 1966", W(2, 0.5) + 0.2, L(3) - 0.1)
    t2 = L(3) + D(3) + 0.6
    title(CFG["title"], CFG.get("subtitle"), None, t2, END + 2, y=0.6, size=1.0, dim=0.55)
    credit(CFG["credits"], t2 + 0.8, y=-3.3)


run(globals())
