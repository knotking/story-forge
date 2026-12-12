"""The shots of How LeRobot Works, built in Blender (Cycles). Run by make.py:

    blender -b --factory-startup -P scene.py -- <shot> <width> <height> still <folder> [seconds ...]
    blender -b --factory-startup -P scene.py -- <shot> <width> <height> anim  <folder>

Every time comes from build/cinema/timing.json (written by `make.py voice`): L(i) is the second line i of the
shot starts, D(i) its length, W(i, f) a point a fraction f of the way through it. One palette: a dark teal room,
off-white type, amber for the thing being spoken about. Camera looks along +Y, Z is up, type stands near y = 0,
the robot arms stand on a low stage behind it. The kit (room, text, row, line, plate, camera, fade, heat, pop) is
the one from stories/the_history_of_prime_numbers, copied; the arm, the tripod, the cards and the bars are this film's.
Every fact on screen is in ../research.md. Bars and little pictures are drawn from the arm's own animated pose:
no number on screen is made up.
"""
import bpy, bmesh, sys, os, json, math, random
from mathutils import Vector, Matrix
from bpy_extras.object_utils import world_to_camera_view

argv = sys.argv[sys.argv.index("--") + 1:]
SHOT, RW, RH, MODE, OUT = argv[0], int(argv[1]), int(argv[2]), argv[3], argv[4]; REST = argv[5:]
HERE = os.path.dirname(os.path.abspath(__file__)); BUILD = os.path.join(os.path.dirname(HERE), "build", "cinema")
TIM = json.load(open(os.path.join(BUILD, "timing.json"))); CFG = json.load(open(os.path.join(HERE, "shots.json"), encoding="utf-8"))
SH = next(s for s in TIM["shots"] if s["id"] == SHOT); FPS = TIM["fps"]; NF = SH["frames"]; END = NF / FPS
L = lambda i: SH["lines"][i]["t"]
D = lambda i: SH["lines"][i]["d"]
W = lambda i, f: L(i) + D(i) * f
fr = lambda sec: sec * FPS + 1
S = bpy.context.scene
WHITE = (0.86, 0.9, 0.92, 1); AMBER = (1.0, 0.5, 0.1, 1); TEAL = (0.2, 0.55, 0.62, 1)
F = "/usr/share/fonts/truetype/"
FONTS = {"serif": F + "noto/NotoSerif-Regular.ttf", "bold": F + "lato/Lato-Bold.ttf", "black": F + "lato/Lato-Black.ttf", "med": F + "lato/Lato-Medium.ttf",
         "light": F + "lato/Lato-Regular.ttf", "mono": F + "dejavu/DejaVuSansMono-Bold.ttf", "dv": F + "dejavu/DejaVuSans-Bold.ttf"}
_fonts = {}; TEXTS = []
TOP = 0.3                                                           # the height of the stage the arms stand on


# ---------------------------------------------------------------- the kit
def setup():
    for o in list(bpy.data.objects): bpy.data.objects.remove(o)
    r = S.render; r.engine = "CYCLES"; r.resolution_x, r.resolution_y, r.resolution_percentage = RW, RH, 100; r.fps = FPS
    S.frame_start, S.frame_end = 1, NF; r.image_settings.file_format = "PNG"; r.use_persistent_data = True
    try:
        cp = bpy.context.preferences.addons["cycles"].preferences; cp.compute_device_type = "OPTIX"; cp.get_devices()
        for d in cp.devices: d.use = d.type == "OPTIX"
        S.cycles.device = "GPU"
    except Exception as e: print("no GPU:", e)
    c = S.cycles; c.samples = int(os.environ.get("CINEMA_SAMPLES", 40)); c.use_adaptive_sampling = True; c.adaptive_threshold = 0.04; c.use_denoising = True
    try: c.denoiser = "OPENIMAGEDENOISE"; c.denoising_use_gpu = True
    except Exception as e: print("denoiser:", e)
    if "FAST" in [i.identifier for i in c.bl_rna.properties["denoising_quality"].enum_items]: c.denoising_quality = "FAST"   # about 0.25 s a frame less at 1080p
    c.max_bounces = 6; c.diffuse_bounces = 2; c.glossy_bounces = 3; c.transmission_bounces = 4; c.volume_bounces = 0; c.transparent_max_bounces = 16
    c.sample_clamp_indirect = 4.0; c.caustics_reflective = False; c.caustics_refractive = False
    try: S.view_settings.view_transform = "AgX"; S.view_settings.look = "AgX - Medium High Contrast"
    except Exception as e: print("view:", e)
    w = bpy.data.worlds.new("w"); S.world = w; w.use_nodes = True
    bg = next(n for n in w.node_tree.nodes if n.type == "BACKGROUND"); bg.inputs[0].default_value = (0.006, 0.012, 0.017, 1)


def K(o, path, sec, val):
    """Set a value and keyframe it at a second. path is a property name or '["custom"]'."""
    if path.startswith("["): o[path[2:-2]] = val
    else: setattr(o, path, val)
    o.keyframe_insert(path, frame=fr(sec))


def fade(o, t, a1=1.0, dur=0.45, a0=None):
    K(o, '["a"]', t, o["a"] if a0 is None else a0); K(o, '["a"]', t + dur, a1)


def heat(o, t, v=1.0, dur=0.35):
    K(o, '["hot"]', t, o["hot"]); K(o, '["hot"]', t + dur, v)


def pop(o, t, s=1.0):
    """Arrive with a slight overshoot."""
    for dt, k in ((0, 0.001), (0.27, 1.08), (0.43, 1.0)): K(o, "scale", t + dt, (s * k,) * 3)


def glow(name, c0, s0, c1=AMBER, s1=5.0):
    """Light-emitting ink. Per object: 'a' fades it in and out, 'hot' moves it from its own colour to the accent."""
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear(); N = nt.nodes.new; lk = nt.links.new
    out = N("ShaderNodeOutputMaterial"); em = N("ShaderNodeEmission"); tr = N("ShaderNodeBsdfTransparent"); mx = N("ShaderNodeMixShader")
    aa = N("ShaderNodeAttribute"); aa.attribute_type = "OBJECT"; aa.attribute_name = "a"
    hh = N("ShaderNodeAttribute"); hh.attribute_type = "OBJECT"; hh.attribute_name = "hot"
    cm = N("ShaderNodeMix"); cm.data_type = "RGBA"; cm.inputs[6].default_value = c0; cm.inputs[7].default_value = c1
    sm = N("ShaderNodeMix"); sm.data_type = "FLOAT"; sm.inputs[2].default_value = s0; sm.inputs[3].default_value = s1
    lk(hh.outputs["Fac"], cm.inputs[0]); lk(hh.outputs["Fac"], sm.inputs[0]); lk(cm.outputs[2], em.inputs["Color"]); lk(sm.outputs[0], em.inputs["Strength"])
    lk(aa.outputs["Fac"], mx.inputs[0]); lk(tr.outputs[0], mx.inputs[1]); lk(em.outputs[0], mx.inputs[2]); lk(mx.outputs[0], out.inputs["Surface"])
    return m


def pbr(name, col, rough=0.5, metal=0.0, scale=6.0, bump=0.25):
    """A surface with broken-up roughness and a little bump, so it does not read as plastic."""
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; N = nt.nodes.new; lk = nt.links.new
    b = next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED"); b.inputs["Base Color"].default_value = (*col, 1); b.inputs["Metallic"].default_value = metal
    tc = N("ShaderNodeTexCoord"); nz = N("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = scale; nz.inputs["Detail"].default_value = 8.0
    mr = N("ShaderNodeMapRange"); mr.inputs["To Min"].default_value = rough * 0.6; mr.inputs["To Max"].default_value = min(1.0, rough * 1.5)
    bp = N("ShaderNodeBump"); bp.inputs["Strength"].default_value = bump
    lk(tc.outputs["Object"], nz.inputs["Vector"]); lk(nz.outputs["Fac"], mr.inputs["Value"]); lk(mr.outputs["Result"], b.inputs["Roughness"])
    lk(nz.outputs["Fac"], bp.inputs["Height"]); lk(bp.outputs["Normal"], b.inputs["Normal"])
    return m


def obj(name, mesh_fn, loc, mat, scale=(1, 1, 1), rot=(0, 0, 0), bevel=0.0):
    me = bpy.data.meshes.new(name); bm = bmesh.new(); mesh_fn(bm); bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new(name, me); S.collection.objects.link(o); o.location = loc; o.scale = scale; o.rotation_euler = [math.radians(a) for a in rot]
    o.data.materials.append(mat); o["a"] = 1.0; o["hot"] = 0.0
    if bevel:
        md = o.modifiers.new("b", "BEVEL"); md.width = bevel; md.segments = 3
        for p in me.polygons: p.use_smooth = True
        o.modifiers.new("wn", "WEIGHTED_NORMAL").keep_sharp = True
    return o


def box(name, loc, size, mat, bevel=0.0, rot=(0, 0, 0)):
    def mk(bm):
        bmesh.ops.create_cube(bm, size=1.0); bmesh.ops.scale(bm, vec=size, verts=bm.verts)
    return obj(name, mk, loc, mat, rot=rot, bevel=bevel)


def text(body, loc, size=0.3, font="bold", mat=None, ax="CENTER", ay="BOTTOM_BASELINE", space=1.0, a=1.0, hot=0.0, parent=None, check=True, ext=0.0):
    """Type as a real object standing upright, facing the camera side (-Y)."""
    cu = bpy.data.curves.new("t", "FONT"); cu.body = body; cu.size = size; cu.align_x = ax; cu.align_y = ay; cu.space_character = space; cu.extrude = ext
    if font not in _fonts: _fonts[font] = bpy.data.fonts.load(FONTS[font])
    cu.font = _fonts[font]; o = bpy.data.objects.new("T_" + body[:14], cu); S.collection.objects.link(o)
    o.location = loc; o.rotation_euler = (math.pi / 2, 0, 0); cu.materials.append(mat or INK)
    if not parent: o.location.y -= 0.004 * (len(bpy.data.curves) % 60)   # never two pieces of type in one plane: coplanar faces eat each other
    o["a"] = float(a); o["hot"] = float(hot); o.visible_shadow = False
    if parent: o.parent = parent
    if check: TEXTS.append(o)
    return o


def row(parts, cx, z, size, y=0.0, gap=0.3, a=0.0):
    """A line of type made of pieces so each can arrive or light up alone. A piece is "text" or (text, {options}): sup, font, hot, mat, gap."""
    made = []; x = 0.0
    for p in parts:
        body, o = (p, {}) if isinstance(p, str) else p; sup = o.get("sup"); sz = size * (0.58 if sup else 1.0)
        if made: x += o.get("gap", gap * size * (0.25 if sup else 1.0))
        t = text(body, (x, y, z + (size * 0.42 if sup else 0)), sz, o.get("font", "black"), o.get("mat"), ax="LEFT", a=a, hot=o.get("hot", 0))
        bpy.context.view_layer.update(); x += t.dimensions.x; made.append(t)
    for t in made: t.location.x += cx - x / 2
    return made


def line(pts, r, mat, a=1.0, hot=0.0):
    """A thin tube through points; draw it on by keying data.bevel_factor_end."""
    cu = bpy.data.curves.new("l", "CURVE"); cu.dimensions = "3D"; sp = cu.splines.new("POLY"); sp.points.add(len(pts) - 1)
    for p, q in zip(sp.points, pts): p.co = (*q, 1)
    cu.bevel_depth = r; cu.bevel_resolution = 2; cu.use_fill_caps = True; o = bpy.data.objects.new("L", cu); S.collection.objects.link(o)
    cu.materials.append(mat); o["a"] = float(a); o["hot"] = float(hot); o.visible_shadow = False
    return o


def draw_on(l, t0, t1):
    K(l.data, "bevel_factor_end", t0, 0.0); K(l.data, "bevel_factor_end", t1, 1.0)


def plate(big, small, t, x=-3.35, z=0.62, hot_big=True, font2="light"):
    """The dated label every shot carries, lower left: a bold line with a lighter line under it."""
    b = box("bar", (x + 0.03, -0.013 * len([o for o in bpy.data.objects if o.name.startswith("bar")]), z + 0.2), (0.06, 0.02, 0.62), INK); b["hot"] = 1.0; b["a"] = 0.0
    o1 = text(big, (x + 0.2, 0, z), 0.34, "black", ax="LEFT", a=0, hot=1.0 if hot_big else 0.0, space=1.08)
    o2 = text(small, (x + 0.2, 0, z - 0.32), 0.21, font2, ax="LEFT", a=0)
    for i, o in enumerate((b, o1, o2)): fade(o, t + 0.12 * i)
    return [b, o1, o2]


def room(pool=1.0, haze=0.0, dust=170, seed=1):
    """What every shot stands in: a dark glossy floor, a pool of light far behind, dust in the air, a key, a rim and a fill.
    Haze (a volume) is off by default: it cost about a second a frame at 1080p and the lit backdrop does its job."""
    box("floor", (0, 20, -0.05), (160, 160, 0.1), pbr("floor", (0.012, 0.016, 0.02), rough=0.2, scale=1.3, bump=0.03))
    m = bpy.data.materials.new("pool"); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear(); N = nt.nodes.new; lk = nt.links.new
    out = N("ShaderNodeOutputMaterial"); em = N("ShaderNodeEmission"); tc = N("ShaderNodeTexCoord"); mp = N("ShaderNodeMapping"); gr = N("ShaderNodeTexGradient")
    gr.gradient_type = "SPHERICAL"; mp.inputs["Scale"].default_value = (2, 2, 0)   # object coordinates: the flat sheet has no usable generated ones
    pw = N("ShaderNodeMath"); pw.operation = "POWER"; pw.inputs[1].default_value = 2.2; ml = N("ShaderNodeMath"); ml.operation = "MULTIPLY"; ml.inputs[1].default_value = 0.3 * pool
    em.inputs["Color"].default_value = (0.05, 0.3, 0.42, 1)
    lk(tc.outputs["Object"], mp.inputs["Vector"]); lk(mp.outputs[0], gr.inputs[0]); lk(gr.outputs["Fac"], pw.inputs[0]); lk(pw.outputs[0], ml.inputs[0])
    lk(ml.outputs[0], em.inputs["Strength"]); lk(em.outputs[0], out.inputs["Surface"])
    p = obj("pool", lambda bm: bmesh.ops.create_grid(bm, x_segments=1, y_segments=1, size=0.5), (0, 46, 4), m, scale=(90, 40, 1), rot=(90, 0, 0)); p.visible_shadow = False
    if haze:
        hm = bpy.data.materials.new("haze"); hm.use_nodes = True; nt = hm.node_tree; nt.nodes.clear()
        out = nt.nodes.new("ShaderNodeOutputMaterial"); v = nt.nodes.new("ShaderNodeVolumePrincipled"); v.inputs["Density"].default_value = haze
        v.inputs["Color"].default_value = (0.75, 0.9, 1.0, 1); nt.links.new(v.outputs[0], out.inputs["Volume"])
        box("haze", (0, 18, 5), (70, 70, 10), hm)
    if dust:
        rnd = random.Random(seed)
        def motes(bm):
            for _ in range(dust):
                c = Vector((rnd.uniform(-8, 8), rnd.uniform(-6.5, 16), rnd.uniform(0.2, 5)))
                bmesh.ops.create_icosphere(bm, subdivisions=1, radius=rnd.uniform(0.004, 0.010), matrix=__import__("mathutils").Matrix.Translation(c))
        d = obj("dust", motes, (0, 0, 0), glow("dust", (1.0, 0.85, 0.6, 1), 0.9)); d.visible_shadow = False
        K(d, "location", 0, (0, 0, 0)); K(d, "location", END, (0.35, 0, 0.3))
    light("key", "AREA", (-6, -7, 8), (0, 0, 1), 900, (1.0, 0.9, 0.78), size=5)
    light("rim", "SPOT", (9, 9, 9), (0, 0, 1), 4000, (0.55, 0.85, 1.0), spot=70)
    light("fill", "AREA", (5, -8, 3), (0, 0, 1.5), 120, (0.6, 0.8, 1.0), size=8)


def light(name, kind, loc, aim, watts, col, size=1.0, spot=45):
    d = bpy.data.lights.new(name, kind); d.energy = watts; d.color = col
    if kind == "AREA": d.size = size
    if kind == "SPOT": d.spot_size = math.radians(spot); d.spot_blend = 0.6; d.shadow_soft_size = 0.3
    o = bpy.data.objects.new(name, d); S.collection.objects.link(o); o.location = loc
    o.rotation_euler = (Vector(aim) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
    return o


def camera(p0, p1, aim0, aim1=None, lens=50, fstop=1.8, focus=None):
    """The one move of the shot: an eased drift from p0 to p1, always looking at the aim point, focused on y = 0 where the type stands."""
    cd = bpy.data.cameras.new("cam"); cd.lens = lens; c = bpy.data.objects.new("cam", cd); S.collection.objects.link(c); S.camera = c
    e = bpy.data.objects.new("aim", None); S.collection.objects.link(e)
    K(c, "location", 0, p0); K(c, "location", END, p1); K(e, "location", 0, aim0); K(e, "location", END, aim1 or aim0)
    tk = c.constraints.new("TRACK_TO"); tk.target = e; tk.track_axis = "TRACK_NEGATIVE_Z"; tk.up_axis = "UP_Y"
    cd.dof.use_dof = True; cd.dof.aperture_fstop = fstop
    K(cd.dof, "focus_distance", 0, focus or abs(p0[1])); K(cd.dof, "focus_distance", END, (focus or abs(p0[1])) - (abs(p0[1]) - abs(p1[1])))
    return c


def finish():
    """Bloom on the bright type and a gentle vignette, in the compositor."""
    try:
        t = bpy.data.node_groups.new("finish", "CompositorNodeTree"); N = t.nodes.new; lk = t.links.new
        t.interface.new_socket(name="Image", in_out="OUTPUT", socket_type="NodeSocketColor")
        rl = N("CompositorNodeRLayers"); gl = N("CompositorNodeGlare"); out = N("NodeGroupOutput")
        gl.inputs["Type"].default_value = "Bloom"; gl.inputs["Threshold"].default_value = 1.6; gl.inputs["Strength"].default_value = 0.45; gl.inputs["Size"].default_value = 0.45
        co = N("CompositorNodeImageCoordinates"); sub = N("ShaderNodeVectorMath"); sub.operation = "SUBTRACT"; sub.inputs[1].default_value = (0.5, 0.5, 0)
        ln = N("ShaderNodeVectorMath"); ln.operation = "LENGTH"; mr = N("ShaderNodeMapRange"); mr.interpolation_type = "SMOOTHSTEP"
        mr.inputs["From Min"].default_value = 0.34; mr.inputs["From Max"].default_value = 0.78; mr.inputs["To Min"].default_value = 0.0; mr.inputs["To Max"].default_value = 0.62
        mx = N("ShaderNodeMix"); mx.data_type = "RGBA"; mx.inputs[7].default_value = (0, 0, 0, 1)
        lk(rl.outputs["Image"], gl.inputs["Image"]); lk(rl.outputs["Image"], co.inputs[0]); lk(co.outputs["Normalized"], sub.inputs[0]); lk(sub.outputs[0], ln.inputs[0])
        lk(ln.outputs["Value"], mr.inputs["Value"]); lk(mr.outputs[0], mx.inputs[0]); lk(gl.outputs["Image"], mx.inputs[6]); lk(mx.outputs[2], out.inputs[0])
        S.compositing_node_group = t
    except Exception as e:
        print("FINISH FAILED:", repr(e))


def in_frame():
    """Every piece of type that is showing must be inside the frame at the start, the middle and the end, and wherever it first shows."""
    bad = []
    for f in sorted({1, NF // 4, NF // 2, 3 * NF // 4, NF}):
        S.frame_set(f); bpy.context.view_layer.update()
        for o in TEXTS:
            if o["a"] < 0.06 or o.scale[0] < 0.05: continue
            for c in o.bound_box:
                x, y, z = world_to_camera_view(S, S.camera, o.matrix_world @ Vector(c))
                if not (0.03 < x < 0.97 and 0.035 < y < 0.965 and z > 0): bad.append((o.name, f, round(x, 2), round(y, 2))); break
    print("IN FRAME:", bad or "all type inside the frame")


# ---------------------------------------------------------------- this film's pieces
def E(name, parent=None, loc=(0, 0, 0)):
    e = bpy.data.objects.new(name, None); S.collection.objects.link(e); e.location = loc; e.parent = parent; return e


def cyl(name, loc, r, h, mat, rot=(0, 0, 0), bevel=0.012, seg=40):
    return obj(name, lambda bm: bmesh.ops.create_cone(bm, cap_ends=True, segments=seg, radius1=r, radius2=r, depth=h), loc, mat, rot=rot, bevel=bevel)


def ball(name, loc, r, mat, sub=3):
    o = obj(name, lambda bm: bmesh.ops.create_icosphere(bm, subdivisions=sub, radius=r), loc, mat)
    for p in o.data.polygons: p.use_smooth = True
    return o


def printed(name, col, rough=0.62):
    """Matte printed plastic: fine layer lines across the part and a slightly uneven sheen."""
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; N = nt.nodes.new; lk = nt.links.new
    b = next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED"); b.inputs["Base Color"].default_value = (*col, 1)
    tc = N("ShaderNodeTexCoord"); wv = N("ShaderNodeTexWave"); wv.bands_direction = "Z"; wv.inputs["Scale"].default_value = 26.0; wv.inputs["Distortion"].default_value = 0.15
    nz = N("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 9.0; nz.inputs["Detail"].default_value = 6.0
    mr = N("ShaderNodeMapRange"); mr.inputs["To Min"].default_value = rough * 0.75; mr.inputs["To Max"].default_value = min(1.0, rough * 1.25)
    bp = N("ShaderNodeBump"); bp.inputs["Strength"].default_value = 0.22; bp.inputs["Distance"].default_value = 0.02
    lk(tc.outputs["Object"], wv.inputs["Vector"]); lk(tc.outputs["Object"], nz.inputs["Vector"]); lk(nz.outputs["Fac"], mr.inputs["Value"])
    lk(mr.outputs["Result"], b.inputs["Roughness"]); lk(wv.outputs["Fac"], bp.inputs["Height"]); lk(bp.outputs["Normal"], b.inputs["Normal"])
    return m


def mats():
    M = {"body": printed("body", (0.74, 0.72, 0.66)), "lead": printed("lead", (0.16, 0.42, 0.48)), "servo": pbr("servo", (0.022, 0.024, 0.028), rough=0.42, scale=30, bump=0.08),
         "horn": pbr("horn", (0.5, 0.5, 0.5), rough=0.35, metal=1.0, scale=40, bump=0.05), "stage": pbr("stage", (0.03, 0.04, 0.047), rough=0.55, scale=5, bump=0.12),
         "cube": printed("cubem", (0.95, 0.36, 0.04), rough=0.5), "ghost": glow("ghost", AMBER, 2.2), "card": glow("card", (0.07, 0.3, 0.38, 1), 0.7),
         "teal": glow("tealink", TEAL, 1.2), "slate": pbr("slate", (0.04, 0.052, 0.062), rough=0.45, scale=12, bump=0.3),
         "shadow": pbr("shadow", (0.004, 0.005, 0.006), rough=0.95, scale=3, bump=0.0), "glass": pbr("glass", (0.02, 0.04, 0.07), rough=0.06, metal=0.9, scale=2, bump=0.0)}
    return M


def stage(w=9.6, d=3.2, y=1.75):
    return box("stage", (0, y, TOP / 2), (w, d, TOP), MAT["stage"], bevel=0.03)


def vis(o, t_on=None, t_off=None):
    """Something solid that is there from t_on until t_off."""
    s = tuple(o.scale); z = (0.0001,) * 3; dt = 1.0 / FPS
    if t_on is not None and t_on > dt: K(o, "scale", 0, z); K(o, "scale", t_on - dt, z); K(o, "scale", t_on, s)
    else: K(o, "scale", 0, s)
    if t_off is not None: K(o, "scale", t_off - dt, s); K(o, "scale", t_off, z)


def snap(t): return round(t * FPS) / FPS


class Arm:
    """A small six-servo arm: pan, shoulder, elbow, wrist, wrist roll and gripper, each a parented empty.
    Pose it by where the gripper should be (`to`), or copy another arm's joint angles (`set`)."""
    A1, A2, H0, TOOL = 1.1, 1.05, 0.62, 0.51

    def __init__(self, name, loc, s=1.0, yaw=0.0, body=None, servo=None, ghost=False, handle=False):
        body = body or MAT["body"]; servo = servo or MAT["servo"]; horn = body if ghost else MAT["horn"]; self.parts = []; self.s = s; self.yaw = yaw; self.track = []
        def P(o, par):
            o.parent = par; self.parts.append(o)
            if ghost: o["a"] = 0.0; o.visible_shadow = False
            return o
        r = self.root = E(name, None, loc); r.scale = (s, s, s); r.rotation_euler = (0, 0, math.radians(yaw)); A1, A2 = self.A1, self.A2
        if not ghost:
            P(box("base", (0, 0, 0.04), (0.86, 0.86, 0.08), servo, 0.02), r)
        P(box("base_servo", (0, 0, 0.2), (0.4, 0.46, 0.3), servo, 0.03), r)
        self.pan = E("pan", r, (0, 0, 0.36))
        P(box("yoke", (0, 0, 0.035), (0.4, 0.62, 0.07), body, 0.02), self.pan)
        for sy in (-1, 1): P(box("cheek", (0, sy * 0.275, 0.2), (0.34, 0.07, 0.42), body, 0.03), self.pan)
        self.lift = E("lift", self.pan, (0, 0, 0.26))
        P(cyl("sh_servo", (0, 0, 0), 0.165, 0.46, servo, rot=(90, 0, 0)), self.lift)
        for sy in (-1, 1): P(cyl("sh_horn", (0, sy * 0.318, 0), 0.07, 0.02, horn, rot=(90, 0, 0), bevel=0.004), self.lift)
        P(box("upper", (0, 0, A1 / 2), (0.21, 0.32, A1 - 0.16), body, 0.05), self.lift)
        self.elbow = E("elbow", self.lift, (0, 0, A1))
        P(cyl("el_servo", (0, 0, 0), 0.15, 0.42, servo, rot=(90, 0, 0)), self.elbow)
        for sy in (-1, 1): P(cyl("el_horn", (0, sy * 0.215, 0), 0.06, 0.02, horn, rot=(90, 0, 0), bevel=0.004), self.elbow)
        P(box("fore", (0, 0, A2 / 2), (0.18, 0.27, A2 - 0.16), body, 0.045), self.elbow)
        self.wrist = E("wrist", self.elbow, (0, 0, A2))
        P(cyl("wr_servo", (0, 0, 0), 0.125, 0.36, servo, rot=(90, 0, 0)), self.wrist)
        P(box("hand", (0, 0, 0.15), (0.21, 0.23, 0.2), servo, 0.025), self.wrist)
        self.roll = E("roll", self.wrist, (0, 0, 0.26))
        P(box("palm", (0, 0, 0.035), (0.36, 0.19, 0.07), body, 0.015), self.roll)
        self.jaw = E("jaw", self.roll, (0.13, 0, 0.07))
        if handle:                                                  # a leader arm ends in a grip for the hand
            P(cyl("grip", (0, 0, 0.2), 0.06, 0.3, servo), self.roll)
        else:
            P(box("fingerA", (-0.13, 0, 0.2), (0.05, 0.15, 0.3), body, 0.012), self.roll)
            P(box("fingerB", (0, 0, 0.13), (0.05, 0.15, 0.3), body, 0.012), self.jaw)
        self.t = 0.0; self.cur = None

    def ik(self, p, pitch):
        v = (Vector(p) - self.root.location) / self.s; v = Matrix.Rotation(-math.radians(self.yaw), 3, "Z") @ v
        psi = math.atan2(v.y, v.x); r = math.hypot(v.x, v.y); z = v.z - self.H0; ph = math.radians(pitch)
        wr = r - self.TOOL * math.sin(ph); wz = z - self.TOOL * math.cos(ph); d2 = wr * wr + wz * wz
        c = max(-1.0, min(1.0, (d2 - self.A1 ** 2 - self.A2 ** 2) / (2 * self.A1 * self.A2))); q2 = math.acos(c)
        if abs(c) >= 1.0: print("ARM OUT OF REACH:", self.root.name, [round(a, 2) for a in p])
        q1 = math.atan2(wr, wz) - math.atan2(self.A2 * math.sin(q2), self.A1 + self.A2 * math.cos(q2)); q3 = ph - q1 - q2
        return [math.degrees(psi), math.degrees(q1), math.degrees(q2), math.degrees(q3)]

    def set(self, t, vals, p=None):
        """vals: pan, shoulder, elbow, wrist, roll in degrees and the gripper from 0 (shut) to 1 (open)."""
        rad = math.radians
        K(self.pan, "rotation_euler", t, (0, 0, rad(vals[0]))); K(self.lift, "rotation_euler", t, (0, rad(vals[1]), 0)); K(self.elbow, "rotation_euler", t, (0, rad(vals[2]), 0))
        K(self.wrist, "rotation_euler", t, (0, rad(vals[3]), 0)); K(self.roll, "rotation_euler", t, (0, 0, rad(vals[4]))); K(self.jaw, "rotation_euler", t, (0, rad(28 * vals[5]), 0))
        self.track.append((t, list(vals), None if p is None else tuple(p)))

    def to(self, t1, p=None, pitch=None, grip=None, arc=0.0):
        """Move the gripper in a straight (or arched) eased line to p by second t1. Leave something out to keep it."""
        t1 = snap(t1)
        if self.cur is None:
            self.cur = (Vector(p), pitch if pitch is not None else 180.0, 1.0 if grip is None else grip); self.t = t1
            self.set(t1, self.ik(*self.cur[:2]) + [0.0, self.cur[2]], self.cur[0]); return
        p0, a0, g0 = self.cur; p1 = Vector(p) if p is not None else p0; a1 = a0 if pitch is None else pitch; g1 = g0 if grip is None else grip
        n = max(1, round((t1 - self.t) / 0.1))
        for k in range(1, n + 1):
            u = k / n; e = u * u * (3 - 2 * u); q = p0.lerp(p1, e) + Vector((0, 0, arc * math.sin(math.pi * e))); a = a0 + (a1 - a0) * e
            self.set(self.t + (t1 - self.t) * u, self.ik(q, a) + [0.0, g0 + (g1 - g0) * e], q)
        self.cur = (p1, a1, g1); self.t = t1

    def at(self, t):
        """The joint values and gripper position at a second, read back from what was keyed."""
        tr = self.track
        if t <= tr[0][0]: return tr[0][1], Vector(tr[0][2])
        for a, b in zip(tr, tr[1:]):
            if a[0] <= t <= b[0]:
                u = (t - a[0]) / max(1e-6, b[0] - a[0]); return [x + (y - x) * u for x, y in zip(a[1], b[1])], Vector(a[2]).lerp(Vector(b[2]), u)
        return tr[-1][1], Vector(tr[-1][2])

    def home(self):
        return self.root.location + Matrix.Rotation(math.radians(self.yaw), 3, "Z") @ Vector((0.75, 0, 1.45)) * self.s

    def show(self, t, a=1.0, dur=0.4):
        for o in self.parts: fade(o, t, a, dur)


def pick_place(arm, t0, src, dst, k=1.0, up=0.62, back=True):
    """Reach, close, lift, carry, lower, open, return. Gives back the seconds of the grasp, the release and the end."""
    src = Vector(src); dst = Vector(dst); u = Vector((0, 0, up * arm.s)); h = arm.home()
    if arm.cur is None: arm.to(0, h, 125, 1.0)
    arm.to(t0); t = arm.t
    def step(dt, *a, **kw):
        nonlocal t; t += dt * k; arm.to(t, *a, **kw); t = arm.t
    step(1.0, src + u, 180, 1.0); step(0.6, src); step(0.35, grip=0.0); tg = t
    step(0.6, src + u); step(1.1, dst + u, arc=0.12 * arm.s); step(0.6, dst); tr = t; step(0.35, grip=1.0); step(0.6, dst + u)
    if back: step(1.0, h, 125)
    return tg, tr, t


def carry(arm, events, mat=None, size=0.2):
    """The block: lying where it was, in the gripper between each grasp and release, lying where it was put."""
    mat = mat or MAT["cube"]; dt = 1.0 / FPS; z = (0.0001,) * 3
    B = box("held", (0, 0, 0.25), (size,) * 3, mat, bevel=0.015); B.parent = arm.roll; rests = []
    def rest(t, on, off):
        S.frame_set(int(round(fr(t)))); bpy.context.view_layer.update()
        R = box("block", (0, 0, 0), (size,) * 3, mat, bevel=0.015); R.matrix_world = B.matrix_world.copy(); rests.append((R, on, off))
    for i, (tg, tr) in enumerate(events):
        if i == 0: rest(tg, None, tg)
        rest(tr, tr, events[i + 1][0] if i + 1 < len(events) else None)
    S.frame_set(1); bpy.context.view_layer.update()
    for R, on, off in rests: vis(R, on, off)
    K(B, "scale", 0, z)
    for tg, tr in events: K(B, "scale", tg - dt, z); K(B, "scale", tg, (1, 1, 1)); K(B, "scale", tr - dt, (1, 1, 1)); K(B, "scale", tr, z)
    return B, rests


def tripod(loc, aim, h=2.0):
    """A camera on a stand, looking at a point."""
    x, y, z0 = loc; d = MAT["servo"]; top = Vector((x, y, z0 + h))
    for a in (90, 210, 330):
        l = line([(x, y, z0 + h * 0.5), (x + 0.5 * math.cos(math.radians(a)), y + 0.5 * math.sin(math.radians(a)), z0)], 0.026, d); l.visible_shadow = True
    cyl("pole", (x, y, z0 + h * 0.72), 0.03, h * 0.5, d, bevel=0.004)
    hd = E("camhead", None, top); hd.rotation_euler = (Vector(aim) - top).to_track_quat("X", "Z").to_euler()
    for o in (box("cambody", (0, 0, 0.02), (0.44, 0.3, 0.27), d, 0.035), cyl("lens", (0.29, 0, 0.02), 0.105, 0.16, d, rot=(0, 90, 0)),
              cyl("glass", (0.372, 0, 0.02), 0.082, 0.012, MAT["glass"], rot=(0, 90, 0), bevel=0.003)): o.parent = hd
    led = ball("led", (0.225, -0.1, 0.11), 0.022, glow("led", AMBER, 14.0)); led.parent = hd; led.visible_shadow = False
    return hd


QR = [(-60, 60), (-20, 95), (0, 150), (0, 150), (-90, 90), (0, 1)]


def norm6(vals):
    return [max(0.0, min(1.0, (v - a) / (b - a))) for v, (a, b) in zip(vals, QR)]


def bars(cx, z, vals, hot=0.0, w=0.036, gap=0.018, hmax=0.3, y=0.0):
    """Six joint values as six bars standing on a line. Returns the empty they hang from (pop it to show them)."""
    e = E("bars", None, (cx, y, z)); n = len(vals)
    for i, v in enumerate(vals):
        h = 0.035 + hmax * v; b = box("bar_", ((i - (n - 1) / 2) * (w + gap), 0, h / 2), (w, 0.012, h), INK); b["hot"] = hot; b.parent = e; b.visible_shadow = False
    return e


def card(cx, z, w, h, uv_block, uv_grip, y=0.0):
    """A camera frame in small: the block and the gripper where the arm really has them (seen from above)."""
    e = E("card", None, (cx, y, z)); bg = box("cardbg", (0, 0.02, 0), (w, 0.012, h), MAT["card"]); bg.parent = e; bg.visible_shadow = False
    for (u, v), sz, hot in ((uv_block, w * 0.14, 1.0), (uv_grip, w * 0.09, 0.0)):
        m = box("mark_", ((u - 0.5) * w * 0.8, 0.008 if hot else 0.0, (v - 0.5) * h * 0.8), (sz, 0.01, sz), INK); m["hot"] = hot; m.parent = e; m.visible_shadow = False
    return e


def label(big, small, pos, t, ax="LEFT", hot=False, tip=None, frm=None, size=0.19):
    """A callout: a bold line, a lighter line under it, and a thin leader line to the thing."""
    x, y, z = pos; out = [text(big, (x, y, z), size, "bold", ax=ax, a=0, space=1.45, hot=1.0 if hot else 0.0)]
    if small: out.append(text(small, (x, y, z - size * 1.3), size * 0.9, "light", ax=ax, a=0))
    for i, o in enumerate(out): fade(o, t + 0.12 * i)
    if tip:
        l = line([frm or (x, y, z - size * (1.75 if small else 0.45)), tip], 0.0045, INK, a=0.0); fade(l, t + 0.2, 0.75); out.append(l)
    return out


def arrow(p0, p1, t0, t1, mat=None, r=0.011, hot=0.0):
    """A line that draws itself, with a head that arrives when it lands."""
    mat = mat or INK; l = line([p0, p1], r, mat, hot=hot); draw_on(l, t0, t1); K(l.data, "bevel_factor_end", 0, 0.0)
    d = Vector(p1) - Vector(p0)
    h = obj("head", lambda bm: bmesh.ops.create_cone(bm, cap_ends=True, segments=16, radius1=r * 4.2, radius2=0.0, depth=r * 11), p1, mat); h["hot"] = hot; h["a"] = 0.0
    h.rotation_euler = d.to_track_quat("Z", "Y").to_euler(); h.visible_shadow = False; fade(h, t1 - 0.08, 1.0, 0.12)
    return l, h


# ---------------------------------------------------------------- the shots
def shot_title():
    room(pool=1.1); stage()
    arm = Arm("arm", (2.95, 1.6, TOP), s=1.3, yaw=180); a, b = (1.35, 1.9, TOP + 0.13), (1.6, 0.8, TOP + 0.13)
    g1, r1, e1 = pick_place(arm, 0.5, a, b, k=1.05); g2, r2, e2 = pick_place(arm, max(e1 + 0.8, L(3) - 0.3), b, a, k=1.05)
    carry(arm, [(g1, r1), (g2, r2)])
    x = -1.25
    h = text("HOW", (x, 0, 3.38), 0.28, "bold", space=1.9, a=0); big = text("LeRobot", (x, 0, 2.28), 1.12, "serif", a=0); w = text("WORKS", (x, 0, 1.78), 0.28, "bold", space=1.9, a=0)
    bar = box("rule", (x, 0, 1.53), (2.4, 0.01, 0.012), INK); bar["a"] = 0.0; bar["hot"] = 1.0
    hook = text(CFG["hook"], (x, 0, 1.08), 0.27, "light", a=0, space=1.04)
    fade(h, 0.15, 1.0, 0.3); fade(big, 0.25, 1.0, 0.5); fade(w, 0.45, 1.0, 0.3); fade(bar, 0.7, 1.0, 0.3); fade(hook, 0.85, 1.0, 0.4)
    heat(big, L(3) + 0.2, 0.75, 0.6)                                # the name warms when it is spoken
    sub = text("The open-source robot learning library from Hugging Face", (x, 0, 0.7), 0.175, "med", a=0, space=1.03); fade(sub, W(3, 0.42), 0.9)
    camera((0.8, -12.6, 2.2), (-0.3, -11.2, 2.08), (0, 0, 1.95), fstop=4.0)


def shot_idea():
    room(pool=1.0); stage()
    plate("LeRobot", "A Python library, built on PyTorch", L(0) + 0.1, z=3.5)
    cols = (-2.45, 0.0, 2.45); zt = 2.72
    # 1 tools to control real robots
    arm = Arm("arm", (cols[0] - 0.45, 1.2, TOP), s=1.0); h = arm.home(); arm.to(0, h, 125, 1.0); t = L(1)
    while t < END:
        arm.to(t + 1.6, h + Vector((0.25, -0.25, -0.35)), 150, 0.2); arm.to(t + 3.2, h + Vector((0.05, 0.3, 0.1)), 110, 1.0); t += 3.2
    pop(arm.root, L(1), 1.0); K(arm.root, "scale", 0, (0.001,) * 3)
    label("CONTROL", "real robots, one interface", (cols[0], 0, zt), L(1) + 0.2, ax="CENTER", hot=True, size=0.21)
    # 2 one shared format for robot data
    e = E("data", None, (cols[1], 1.2, TOP))
    for i in range(3):
        s = box("slab", (0, 0, 0.3 + 0.6 * i), (1.9, 1.1, 0.5), MAT["slate"], bevel=0.04); s.parent = e
        g = box("strip", (0, -0.555, 0.3 + 0.6 * i), (1.5, 0.012, 0.035), MAT["teal"]); g.parent = e; g.visible_shadow = False
    pop(e, L(2)); K(e, "scale", 0, (0.001,) * 3)
    label("DATA", "one shared dataset format", (cols[1], 0, zt), L(2) + 0.2, ax="CENTER", hot=True, size=0.21)
    # 3 policies, ready to train
    e = E("pol", None, (cols[2], 1.2, TOP)); b = box("pbox", (0, 0, 0.9), (1.8, 1.1, 1.8), MAT["slate"], bevel=0.06); b.parent = e
    net(e, (0, -0.57, 0.9), 1.25, 1.25, L(3) + 0.6, END)
    pop(e, L(3)); K(e, "scale", 0, (0.001,) * 3)
    label("POLICIES", "learning methods, ready to train", (cols[2], 0, zt), L(3) + 0.2, ax="CENTER", hot=True, size=0.21)
    a = text("Apache-2.0", (3.4, 0, 3.5), 0.34, "black", ax="RIGHT", a=0, hot=1.0); b2 = text("open-source license", (3.4, 0, 3.18), 0.21, "light", ax="RIGHT", a=0)
    fade(a, W(4, 0.45)); fade(b2, W(4, 0.45) + 0.15)
    camera((-0.8, -12.7, 2.3), (0.3, -11.4, 2.15), (0, 0, 1.95), fstop=4.0)


def net(parent, c, w, h, t0, t1, layers=(3, 4, 3)):
    """A small picture of a network on the front of a box: dots joined by lines, a pulse running through."""
    cx, cy, cz = c; pts = []
    for i, n in enumerate(layers):
        x = cx + (i - (len(layers) - 1) / 2) * w / (len(layers) - 1) * 0.9
        pts.append([(x, cy, cz + (j - (n - 1) / 2) * h / max(layers) * 0.95) for j in range(n)])
    for A, B in zip(pts, pts[1:]):
        for p in A:
            for q in B:
                l = line([p, q], 0.004, MAT["teal"], a=0.45); l.parent = parent
    for i, col in enumerate(pts):
        for p in col:
            d = ball("node", (p[0], p[1] - 0.01, p[2]), 0.045, INK, sub=2); d.parent = parent; d.visible_shadow = False; t = t0
            while t < t1:
                tt = t + 0.22 * i; K(d, '["hot"]', tt, 0.0); K(d, '["hot"]', tt + 0.15, 1.0); K(d, '["hot"]', tt + 0.5, 0.0); t += 1.6


def shot_teleop():
    room(pool=0.9); stage()
    fol = Arm("follower", (0.1, 1.5, TOP)); src, dst = (1.4, 1.2, TOP + 0.1), (1.15, 2.3, TOP + 0.1)
    tg, tr, te = pick_place(fol, L(1) + 0.4, src, dst, k=1.12); fol.to(END); carry(fol, [(tg, tr)])
    lead = Arm("leader", (-3.0, 1.1, TOP), s=0.72, body=MAT["lead"], handle=True); lag = 0.13
    for t, v, p in fol.track: lead.set(max(0.0, t - lag), v)
    # the hand that moves the leader: only a shape in shadow, on a forearm that leaves the frame
    hand = obj("hand_shadow", lambda bm: bmesh.ops.create_icosphere(bm, subdivisions=3, radius=1.0), (0, 0, 0.24), MAT["shadow"], scale=(0.24, 0.27, 0.3)); hand.parent = lead.roll
    for p in hand.data.polygons: p.use_smooth = True
    th = obj("thumb_shadow", lambda bm: bmesh.ops.create_icosphere(bm, subdivisions=3, radius=1.0), (0.2, -0.05, 0.16), MAT["shadow"], scale=(0.1, 0.1, 0.2), rot=(0, 30, 0)); th.parent = lead.roll
    for p in th.data.polygons: p.use_smooth = True
    el = E("elbow_off", None, (-6.2, 0.3, 2.3)); fa = obj("forearm", lambda bm: bmesh.ops.create_cone(bm, cap_ends=True, segments=24, radius1=0.105, radius2=0.2, depth=5.0, matrix=Matrix.Translation((0, 0, 2.5))), (0, 0, 0), MAT["shadow"])
    for p in fa.data.polygons: p.use_smooth = True
    c = fa.constraints.new("COPY_LOCATION"); c.target = hand; c = fa.constraints.new("TRACK_TO"); c.target = el; c.track_axis = "TRACK_Z"; c.up_axis = "UP_Y"
    tripod((3.25, 2.7, TOP), (1.3, 1.6, 0.6), h=2.2)
    p1 = plate("A DEMONSTRATION", "you show the task by doing it", L(0) + 0.15, z=3.55)
    for o in p1: fade(o, L(3) - 0.35, 0.0, 0.3)
    plate("TELEOPERATION", "you show, the robot copies", L(3) + 0.1, z=3.55)
    label("LEADER ARM", "moved by your hand", (-3.15, 0, 2.75), W(1, 0.3), tip=(-2.75, 0.6, 2.0), frm=(-2.6, 0, 2.42))
    label("FOLLOWER ARM", "copies every joint", (0.5, 0, 3.4), L(2) + 0.2, tip=(0.45, 1.0, 2.55), frm=(0.9, 0, 3.07))
    label("CAMERA", "watches the scene", (3.4, 0, 3.4), W(2, 0.62), ax="RIGHT", tip=(3.2, 2.0, 2.75), frm=(3.0, 0, 3.07))
    n = text("A generic arm is shown. The flagship arm in LeRobot's docs is the SO-101.", (3.4, 0, 0.1), 0.14, "med", ax="RIGHT", a=0); fade(n, L(2) + 1.0, 0.8)
    camera((-0.9, -12.7, 2.45), (0.3, -11.5, 2.3), (0, 0.6, 1.95), fstop=4.0)


def shot_record():
    room(pool=0.9); stage()
    arm = Arm("arm", (-2.75, 1.5, TOP), s=0.78); a, b = (-1.78, 1.25, TOP + 0.078), (-1.95, 2.25, TOP + 0.078); ev = []; t = 0.3; p, q = a, b
    while t < END - 1.0:
        tg, tr, t = pick_place(arm, t, p, q, k=1.0); ev.append((tg, tr)); p, q = q, p; t += 0.3
    carry(arm, ev); tripod((-3.75, 2.9, TOP), (-1.9, 1.7, 0.5), h=2.3)
    plate("RECORD", "lerobot-record", L(0) + 0.2, z=3.55, font2="mono")
    n = 10; x0, pitch = -0.72, 0.44; rows = (("observation.images.top", 3.05, W(1, 0.28)), ("observation.state", 2.25, W(1, 0.5)), ("action", 1.58, W(1, 0.74)))
    for name, z, tw in rows:
        o = text(name, (x0 - 0.19, 0, z + 0.38 if z > 3 else z + 0.42), 0.14, "mono", ax="LEFT", a=0); fade(o, tw, 0.9)
    def where(tt):                                                  # the block, as the camera above would see it
        for i, (tg, tr) in enumerate(ev):
            if tt < tg: return Vector((a, b)[i % 2])
            if tt < tr: return arm.at(tt)[1]
        return Vector((b, a)[(len(ev) - 1) % 2])
    uv = lambda p: ((p.x + 2.45) / 1.0, (p.y - 0.9) / 1.7)
    for i in range(n):
        ti = L(1) + 0.5 + i * (D(1) - 1.0) / (n - 1); x = x0 + i * pitch; vals, tip = arm.at(ti); act, _ = arm.at(ti + 0.13)
        for e, tw in ((card(x, 3.05, 0.38, 0.27, uv(where(ti)), uv(tip)), rows[0][2]), (bars(x, 2.25, norm6(vals)), rows[1][2]), (bars(x, 1.58, norm6(act), hot=1.0), rows[2][2])):
            pop(e, max(ti, tw + 0.07 * i)); K(e, "scale", 0, (0.001,) * 3)
    x1 = x0 + (n - 1) * pitch; br = line([(x0 - 0.19, 0, 1.5), (x0 - 0.19, 0, 1.4), (x1 + 0.19, 0, 1.4), (x1 + 0.19, 0, 1.5)], 0.008, INK, hot=1.0)
    draw_on(br, L(2) + 0.2, L(2) + 1.3); K(br.data, "bevel_factor_end", 0, 0.0)
    e1 = text("ONE EPISODE", ((x0 + x1) / 2, 0, 1.12), 0.2, "bold", a=0, hot=1.0, space=1.5); fade(e1, W(2, 0.7))
    e2 = text("one run of the task, from start to finish", ((x0 + x1) / 2, 0, 0.87), 0.17, "light", a=0); fade(e2, W(2, 0.7) + 0.15)
    tip = row([("Tutorial tip: record at least", {"font": "med"}), ("50", {"font": "black", "hot": 1}), ("episodes", {"font": "med"})], (x0 + x1) / 2, 0.47, 0.22)
    for i, o in enumerate(tip): fade(o, W(3, 0.35) + 0.1 * i)
    camera((0.9, -12.8, 2.35), (-0.2, -11.7, 2.25), (0, 0.4, 2.0), fstop=4.0)


def shot_dataset():
    room(pool=0.9); stage()
    plate("LeRobotDataset v3.0", "One standard format for robot learning data", L(0) + 0.1, z=3.55)
    cx, wd, dh = -1.45, 3.7, 0.78; xl = cx - wd / 2 + 0.16
    rowsd = (("data/", "Parquet · states, actions, timestamps", 0.34, W(1, 0.04)), ("videos/", "MP4 · camera frames, in shards per camera", 1.2, W(1, 0.55)),
             ("meta/", "info.json · stats.json · tasks.parquet · episodes/", 2.06, L(2) + 0.1))      # built from the floor up, in the order they are spoken
    for name, sub, z, t in rowsd:
        e = E("dr", None, (cx, 1.0, z + dh / 2)); b = box("drawer", (0, 0, 0), (wd, 1.1, dh), MAT["slate"], bevel=0.035); b.parent = e
        pop(e, t); K(e, "scale", 0, (0.001,) * 3)
        o1 = text(name, (xl, 0, z + 0.43), 0.29, "mono", ax="LEFT", a=0, hot=1.0); o2 = text(sub, (xl, 0, z + 0.17), 0.15, "med", ax="LEFT", a=0)
        fade(o1, t + 0.25); fade(o2, t + 0.4)
    # where each episode starts and ends: marks on the two big files, read from the metadata above
    cuts = (0.0, 0.36, 0.64, 1.0); tm = W(2, 0.45); xr0, xr1 = cx - wd / 2 + 1.55, cx + wd / 2 - 0.15
    for z in (1.2, 0.34):
        for i, c in enumerate(cuts):
            x = xr0 + (xr1 - xr0) * c; m = box("cut", (x, -0.03, z + 0.52), (0.014, 0.01, 0.2), INK); m["hot"] = 1.0; m["a"] = 0.0; m.visible_shadow = False; fade(m, tm + 0.1 * i, 1.0, 0.2)
            if i < len(cuts) - 1:
                o = text(f"episode {i}", (x + (xr1 - xr0) * (cuts[i + 1] - c) / 2, -0.03, z + 0.48), 0.115, "med", a=0); fade(o, tm + 0.1 * i + 0.1, 0.95, 0.2)
        ln = line([(xr0, -0.03, z + 0.42), (xr1, -0.03, z + 0.42)], 0.004, INK, a=0.0, hot=1.0); fade(ln, tm, 0.9)
    # the Hub: a shelf of other people's datasets, and ours going up to join them
    hx, hy = 2.45, 1.3; th = W(3, 0.12); slots = [(c, r) for r in range(4) for c in range(3)]; he = E("hub", None, (hx, hy, TOP))
    label("HUGGING FACE HUB", "others can load it, or stream it", (hx, 0, 3.55), th, ax="CENTER")
    for c, r in slots:
        p = ((c - 1) * 0.66, 0, 0.32 + r * 0.66)
        sh = box("shelf", (p[0], p[1], p[2] - 0.22), (0.6, 0.5, 0.03), MAT["slate"]); sh.parent = he
        if (c, r) == (1, 2): mine = (hx + p[0], hy, TOP + p[2]); continue
        d = box("ds", p, (0.46, 0.4, 0.34), MAT["slate"], bevel=0.02); d.parent = he
        g = box("dsg", (p[0], p[1] - 0.205, p[2] - 0.09), (0.32, 0.01, 0.022), MAT["teal"]); g.visible_shadow = False; g.parent = he
    pop(he, th - 0.2); K(he, "scale", 0, (0.001,) * 3)
    st = (cx + wd / 2 - 0.5, 1.0, 3.1); e = E("ours", None, st); d = box("oursb", (0, 0, 0), (0.46, 0.4, 0.34), MAT["slate"], bevel=0.02); d.parent = e
    g = box("oursg", (0, -0.205, -0.09), (0.32, 0.01, 0.022), INK); g["hot"] = 1.0; g.parent = e; g.visible_shadow = False
    tf = W(3, 0.3); pop(e, tf - 0.5); K(e, "scale", 0, (0.001,) * 3)
    K(e, "location", tf, st); K(e, "location", tf + 0.8, ((st[0] + mine[0]) / 2, 1.1, 3.25)); K(e, "location", tf + 1.6, mine)
    camera((-0.9, -12.8, 2.4), (0.25, -11.6, 2.25), (0.1, 0.3, 1.95), fstop=4.0)


def shot_policy():
    room(pool=1.0); stage()
    box("ped", (0, 1.0, TOP + 0.5), (0.9, 0.7, 1.0), MAT["stage"], bevel=0.03)
    pb = box("pbox", (0, 1.0, 2.05), (1.9, 1.0, 1.5), MAT["slate"], bevel=0.06); e = E("netp", None, (0, 0, 0)); net(e, (0, 0.47, 2.2), 1.35, 0.95, L(1), END, layers=(3, 5, 5, 3))
    for z in (1.32, 2.78): g = box("edge", (0, 0.49, z), (1.78, 0.012, 0.016), MAT["teal"]); g.visible_shadow = False
    pt = text("POLICY", (0, 0.3, 1.45), 0.2, "bold", space=1.9, a=0); fade(pt, W(0, 0.2))
    sub = text("a neural network", (0, 0.3, 1.02), 0.16, "light", a=0); fade(sub, W(0, 0.45))
    # in: camera images and joint positions (the pose of a real little arm, kept out of sight)
    ref = Arm("ref", (0, 60, 0), s=1.0); ref.to(0, ref.home(), 125, 1.0); ref.to(4.0, ref.home() + Vector((0.3, 0.3, -0.5)), 170, 0.2); vals, tip = ref.at(2.0)
    t1 = L(1) + 0.2; xi = -2.75
    c1 = card(xi + 0.12, 2.86, 0.62, 0.42, (0.62, 0.42), (0.4, 0.6), y=0.06); c2 = card(xi - 0.1, 2.7, 0.62, 0.42, (0.5, 0.35), (0.55, 0.62))
    for i, c in enumerate((c1, c2)): pop(c, t1 + 0.15 * i); K(c, "scale", 0, (0.001,) * 3)
    la = text("camera images", (xi, 0, 2.28), 0.16, "med", a=0); fade(la, t1 + 0.2)
    bs = bars(xi, 1.62, norm6(vals), w=0.06, gap=0.03, hmax=0.36); t2 = W(1, 0.5); pop(bs, t2); K(bs, "scale", 0, (0.001,) * 3)
    lb = text("joint positions", (xi, 0, 1.36), 0.16, "med", a=0); fade(lb, t2 + 0.2)
    arrow((xi + 0.55, 0, 2.75), (-1.05, 0, 2.3), t1 + 0.4, t1 + 1.0); arrow((xi + 0.55, 0, 1.75), (-1.05, 0, 1.95), t2 + 0.3, t2 + 0.9)
    # out: a short chunk of future actions
    t3 = L(2) + 0.2; n = 7; arrow((1.05, 0, 2.1), (1.42, 0, 2.1), t3, t3 + 0.4, hot=1.0)
    for i in range(n):
        v, _ = ref.at(2.0 + 0.28 * (i + 1)); b = bars(1.68 + i * 0.27, 1.98, norm6(v), hot=1.0, w=0.022, gap=0.012, hmax=0.3); pop(b, t3 + 0.4 + 0.13 * i); K(b, "scale", 0, (0.001,) * 3)
    br = line([(1.57, 0, 1.9), (1.57, 0, 1.82), (3.41, 0, 1.82), (3.41, 0, 1.9)], 0.007, INK, hot=1.0); draw_on(br, W(2, 0.5), W(2, 0.5) + 0.8); K(br.data, "bevel_factor_end", 0, 0.0)
    lc = text("a chunk of future actions", (2.49, 0, 1.56), 0.16, "med", a=0); fade(lc, W(2, 0.5) + 0.3)
    # the families the library ships (type only)
    h1 = text("IMITATION LEARNING", (-3.4, 0, 0.98), 0.13, "bold", ax="LEFT", a=0, space=1.6); fade(h1, W(3, 0.22), 0.85)
    A = row([("ACT", {"font": "black", "hot": 1}), ("Diffusion", {"font": "black", "gap": 0.7})], -2.45, 0.56, 0.34)
    fade(A[0], W(3, 0.36)); fade(A[1], W(3, 0.86))
    h2 = text("VISION-LANGUAGE-ACTION", (3.4, 0, 0.98), 0.13, "bold", ax="RIGHT", a=0, space=1.6); fade(h2, W(4, 0.04), 0.85)
    B = row([("SmolVLA", {"font": "black"}), ("Pi0", {"font": "black", "gap": 0.7})], 2.45, 0.56, 0.34)
    fade(B[0], W(4, 0.4)); fade(B[1], W(4, 0.57))
    t5 = W(4, 0.74); q = text("“Grab the black cube”", (xi, 0, 3.62), 0.2, "serif", a=0, hot=1.0); fade(q, t5)
    lq = text("+ an instruction in words", (xi, 0, 3.4), 0.14, "med", a=0); fade(lq, t5 + 0.15)
    arrow((xi + 1.15, 0, 3.55), (-0.75, 0, 2.95), t5 + 0.3, t5 + 0.9, hot=1.0)
    camera((0.9, -12.9, 2.3), (-0.25, -11.8, 2.15), (0, 0, 2.0), fstop=4.0)


def shot_train():
    room(pool=0.9); stage()
    pos = (-2.75, 1.5, TOP); s = 0.9; arm = Arm("demo", pos, s=s); a, b = (-1.62, 1.25, TOP + 0.09), (-1.85, 2.35, TOP + 0.09); ev = []; t = 0.4; p, q = a, b
    while t < END - 1.0:
        tg, tr, t = pick_place(arm, t, p, q, k=1.0); ev.append((tg, tr)); p, q = q, p; t += 0.3
    carry(arm, ev)
    # the policy's guess: the same arm in amber light, wrong at first, closing in as the error falls
    t0, t1 = L(2), L(3) + 1.5; u = lambda tt: max(0.0, min(1.0, (tt - t0) / (t1 - t0))); err = lambda tt: math.exp(-3.0 * u(tt)) * (1 - u(tt)) ** 0.5
    gh = Arm("guess", pos, s=s, body=MAT["ghost"], servo=MAT["ghost"], ghost=True); off = (24, -20, 26, -16, 0, 0.5)
    for tt, v, _ in arm.track:
        e = err(tt); wob = 1 + 0.25 * math.sin(tt * 2.3); gh.set(tt, [x + o * e * (wob if i < 4 else 1) for i, (x, o) in enumerate(zip(v, off))])
    gh.show(W(1, 0.32), 0.42)
    plate("TRAIN", "lerobot-train", L(0) + 0.15, z=3.55, font2="mono")
    l1 = text("your demonstration", (-3.15, 0, 2.86), 0.16, "med", ax="LEFT", a=0); fade(l1, W(1, 0.1), 0.9)
    l2 = text("the policy's guess", (-3.15, 0, 2.62), 0.16, "med", ax="LEFT", a=0, hot=1.0); fade(l2, W(1, 0.32))
    # the error falling: a schematic curve, and it says so
    ox, oz, wx, hz = 0.45, 1.05, 2.85, 2.0; grid = MAT["teal"]
    ax1 = line([(ox, 0.02, oz + hz + 0.1), (ox, 0.02, oz), (ox + wx + 0.1, 0.02, oz)], 0.009, grid, a=0.0); fade(ax1, W(1, 0.6), 1.0)
    f = lambda x: 0.07 + 0.88 * math.exp(-4.0 * x) + 0.035 * math.sin(31 * x) * math.exp(-2.5 * x)
    cv = line([(ox + wx * i / 140, 0, oz + hz * f(i / 140)) for i in range(141)], 0.016, INK, hot=1.0); draw_on(cv, t0, t1); K(cv.data, "bevel_factor_end", 0, 0.0)
    ly = text("error", (ox + 0.14, 0, oz + hz - 0.02), 0.17, "med", ax="LEFT", a=0); fade(ly, W(1, 0.6) + 0.2)
    lx = text("training steps", (ox + wx, 0, oz - 0.27), 0.17, "med", ax="RIGHT", a=0); fade(lx, W(1, 0.6) + 0.3)
    sc = text("SCHEMATIC CURVE · NOT MEASURED DATA", (ox + wx, 0, oz - 0.52), 0.105, "bold", ax="RIGHT", a=0, space=1.5); fade(sc, t0 + 0.2, 0.8)
    g = row([("ACT:", {"font": "black", "hot": 1}), ("a few hours on one GPU", {"font": "med"})], ox + wx / 2 + 0.1, 3.52, 0.24)
    for i, o in enumerate(g): fade(o, W(3, 0.4) + 0.12 * i)
    gs = text("training time as LeRobot's docs give it", (ox + wx / 2 + 0.1, 0, 3.27), 0.13, "med", a=0); fade(gs, W(3, 0.4) + 0.4, 0.8)
    camera((0.9, -12.8, 2.4), (-0.2, -11.7, 2.25), (0, 0.4, 2.0), fstop=4.0)


def shot_eval():
    room(pool=1.0); stage()
    arm = Arm("arm", (-1.0, 1.6, TOP)); src, bn = (0.35, 1.2, TOP + 0.1), (0.05, 2.55, TOP + 0.13)
    for dx, dy, sx, sy in ((0, 0, 0.6, 0.6), (-0.3, 0, 0.03, 0.6), (0.3, 0, 0.03, 0.6), (0, -0.3, 0.6, 0.03), (0, 0.3, 0.6, 0.03)):
        box("bin", (bn[0] + dx, bn[1] + dy, TOP + (0.015 if sx == sy else 0.085)), (sx, sy, 0.03 if sx == sy else 0.17), MAT["lead"], bevel=0.008)
    tg, tr, te = pick_place(arm, L(1) - 0.2, src, bn, k=1.2); arm.to(END); carry(arm, [(tg, tr)])
    tripod((-3.3, 2.9, TOP), (0.0, 1.7, 0.5), h=2.3)
    plate("EVALUATE", "The policy moves the arm. Nobody is steering.", L(0) + 0.15, z=3.55)
    tt = W(2, 0.3); hd = text("SEVERAL TRIES", (3.4, 0, 3.02), 0.16, "bold", ax="RIGHT", a=0, space=1.5); fade(hd, tt)
    for i, (ch, hot) in enumerate((("✓", 0), ("✓", 0), ("✗", 1), ("✓", 0), ("✓", 0))):
        m = text(ch, (1.55 + i * 0.42, 0, 2.5), 0.36, "dv", a=0, hot=hot); fade(m, tt + 0.3 + 0.42 * i, 1.0, 0.15); pop(m, tt + 0.3 + 0.42 * i)
    nt = text("AN ILLUSTRATION · NOT A MEASURED RESULT", (3.4, 0, 2.24), 0.095, "bold", ax="RIGHT", a=0, space=1.5); fade(nt, tt + 0.4, 0.8)
    g1 = text("Nothing is guaranteed.", (3.4, 0, 1.6), 0.3, "serif", ax="RIGHT", a=0, hot=1.0); fade(g1, L(3) + 0.1)
    g2 = text("It depends on your data and your setup.", (3.4, 0, 1.3), 0.17, "light", ax="RIGHT", a=0); fade(g2, W(3, 0.4))
    camera((0.9, -12.8, 2.45), (-0.3, -11.6, 2.3), (0, 0.5, 1.95), fstop=4.0)


def shot_loop():
    room(pool=1.1); stage()
    arm = Arm("arm", (3.0, 1.6, TOP), yaw=180); p, q = (1.75, 1.3, TOP + 0.1), (2.0, 2.4, TOP + 0.1); ev = []; t = 0.3
    while t < END - 1.0:
        tg, tr, t = pick_place(arm, t, p, q, k=1.1); ev.append((tg, tr)); p, q = q, p; t += 0.4
    carry(arm, ev)
    c = Vector((-1.2, 0.0, 2.42)); R = 1.12; words = ("RECORD", "TRAIN", "EVALUATE", "SHARE"); angs = (135, 45, -45, -135)
    pt = lambda a, r=R, y=0.0: (c.x + r * math.cos(math.radians(a)), y, c.z + r * math.sin(math.radians(a)))
    for i, (wd, a) in enumerate(zip(words, angs)):
        t = W(0, i / 4.0) + 0.05; d = ball("node", pt(a, y=0.02), 0.075, INK); d["hot"] = 1.0; d["a"] = 0.0; d.visible_shadow = False; fade(d, t, 1.0, 0.15); pop(d, t)
        x, y, z = pt(a, R + 0.22); o = text(wd, (x, 0, z - 0.1 + (0.08 if a > 0 else -0.08)), 0.3, "black", ax="LEFT" if x > c.x else "RIGHT", a=0, space=1.12); fade(o, t, 1.0, 0.2)
        arc = line([pt(a - 9 - 72 * k / 24.0) for k in range(25)], 0.012, MAT["teal"]); draw_on(arc, t + 0.3, t + 0.3 + D(0) / 4.0 * 0.8); K(arc.data, "bevel_factor_end", 0, 0.0)
    piv = E("piv", None, c); bead = ball("bead", (0, -0.02, R), 0.05, glow("beadm", AMBER, 12.0)); bead.parent = piv; bead["a"] = 0.0; bead.visible_shadow = False; fade(bead, L(1), 1.0)
    K(piv, "rotation_euler", L(1), (0, math.radians(-45), 0)); K(piv, "rotation_euler", END, (0, math.radians(-45 + 540), 0))
    h1 = text("Hugging Face Hub", (c.x, 0, c.z + 0.03), 0.22, "bold", a=0); fade(h1, L(1) + 0.3); h2 = text("datasets and trained policies", (c.x, 0, c.z - 0.24), 0.14, "light", a=0); fade(h2, W(1, 0.2))
    q1 = text("No robot yet?", (c.x, 0, 0.74), 0.3, "serif", a=0, hot=1.0); fade(q1, L(2) + 0.1)
    q2 = text("Train on shared datasets. Evaluate in simulation.", (c.x, 0, 0.44), 0.18, "light", a=0); fade(q2, W(2, 0.3))
    q3 = text("Benchmarks the docs name: LIBERO, Meta-World", (c.x, 0, 0.17), 0.13, "med", a=0); fade(q3, W(2, 0.6), 0.8)
    camera((0.7, -12.6, 2.25), (-0.3, -11.3, 2.1), (0, 0, 1.95), fstop=4.0)


def shot_limits():
    room(pool=1.0); stage()
    arm = Arm("arm", (2.95, 1.5, TOP), yaw=180); o = Vector((1.75, 1.3, TOP + 0.13)); ball("thing", o, 0.13, pbr("thing", (0.05, 0.4, 0.46), rough=0.35, scale=20, bump=0.05))
    h = arm.home(); arm.to(0, h, 125, 1.0); arm.to(L(1) + 1.2, o + Vector((0, 0, 0.6)), 180, 1.0); t = arm.t   # it hovers over a thing it was never shown, and does not commit
    for dx, dy, dz in ((0.25, 0.2, 0.05), (-0.15, -0.2, -0.1), (0.2, -0.1, 0.1), (-0.1, 0.25, -0.05), (0.1, 0.0, 0.12), (-0.2, 0.1, 0.0)):
        t += 2.2; arm.to(t, o + Vector((dx, dy, 0.6 + dz)), 180, 0.6 if dz > 0 else 1.0)
    arm.to(max(t + 1.5, END - 1.0), h, 125, 1.0)
    x = -3.4; hd = text("A TOOLKIT, NOT A FINISHED ROBOT BRAIN", (x, 0, 3.62), 0.17, "bold", ax="LEFT", a=0, hot=1.0, space=1.6); fade(hd, W(0, 0.3))
    items = ((L(1) + 0.1, 3.0, "It learns only what it was shown.", "Too few demonstrations, and it performs badly."),
             (L(2) + 0.3, 2.2, "Keep the cameras fixed.", "Add variety slowly."),
             (L(3) + 0.3, 1.4, "Pretrained models need fine-tuning", "on your own data, for your own setup."))
    made = [hd]
    for t, z, a, b in items:
        o1 = text(a, (x, 0, z), 0.29, "serif", ax="LEFT", a=0); o2 = text(b, (x, 0, z - 0.3), 0.19, "light", ax="LEFT", a=0); fade(o1, t); fade(o2, t + D(1) * 0.3 if z == 3.0 else t + 0.6); made += [o1, o2]
    for o_ in made: fade(o_, L(4) - 0.35, 0.0, 0.3)
    e1 = text("New scenes are still", (x, 0, 2.75), 0.5, "serif", ax="LEFT", a=0); e2 = text("a data problem.", (x, 0, 2.13), 0.5, "serif", ax="LEFT", a=0, hot=1.0)
    fade(e1, L(4) + 0.1, 1.0, 0.5); fade(e2, W(4, 0.3), 1.0, 0.5)
    e3 = text("That is why the data is shared.", (x, 0, 1.62), 0.25, "light", ax="LEFT", a=0); fade(e3, W(4, 0.66))
    bar = box("rule", (x + 1.2, 0, 1.22), (2.4, 0.01, 0.012), INK); bar["a"] = 0.0; bar["hot"] = 1.0; fade(bar, W(4, 0.66) + 0.5)
    e4 = text("HOW LEROBOT WORKS", (x, 0, 0.9), 0.17, "bold", ax="LEFT", a=0, space=1.9); fade(e4, W(4, 0.66) + 0.7)
    e5 = text("Open source, Apache-2.0  ·  github.com/huggingface/lerobot", (x, 0, 0.62), 0.14, "med", ax="LEFT", a=0); fade(e5, W(4, 0.66) + 0.9, 0.85)
    camera((-0.8, -12.7, 2.3), (0.3, -11.4, 2.15), (0, 0, 2.0), fstop=4.0)


# ---------------------------------------------------------------- run
setup()
INK = glow("ink", WHITE, 1.7); MAT = mats()
globals()["shot_" + SHOT]()
finish(); in_frame()
os.makedirs(OUT, exist_ok=True)
if MODE == "still":
    os.makedirs(os.path.join(BUILD, "blend"), exist_ok=True); bpy.ops.wm.save_as_mainfile(filepath=os.path.join(BUILD, "blend", SHOT + ".blend"))
    for sec in ([float(x) for x in REST] or [END - CFG["tail"] - 0.1]):
        S.frame_set(int(round(fr(sec)))); S.render.filepath = os.path.join(OUT, f"{SHOT}_{sec:05.2f}.png"); bpy.ops.render.render(write_still=True)
        print("STILL", S.render.filepath)
else:
    for f in range(1, int(os.environ.get("CINEMA_MAX", NF)) + 1):
        p = os.path.join(OUT, f"f_{f:04d}.png")
        if os.path.exists(p): continue
        S.frame_set(f); S.render.filepath = p; bpy.ops.render.render(write_still=True)
