"""dockit: the kit of a Realistic documentary (.claude/skills/realistic-documentary). Runs inside headless Blender 5 (Cycles).

A story's scene.py starts with `from dockit import *`, defines one `shot_<id>()` per shot of shots.json and ends with `run(globals())`:

    blender -b --factory-startup -P scene.py -- <shot> <width> <height> still <folder> [seconds ...]
    blender -b --factory-startup -P scene.py -- <shot> <width> <height> anim  <folder>
    blender -b --factory-startup -P scene.py -- <shot> <width> <height> time  <folder> <frames>

Time: L(i) is the second line i of the shot starts, D(i) its length, W(i, f) a point a fraction f through it, END the shot's length.
Space: metres, Z up, the sea surface is z = 0, the camera usually looks along +Y.
Indoors (this story): dark(), room(), window(), haze(), dust(), desk(), desk_lamp(), Build (bevelled hard parts), word(), strokes(), sheet(), tex(),
pbr(), wood(), paper(), glow(), glass(). Desk shots put the desk top at z = 0.

  setup(samples, blur)            Cycles on the GPU, denoiser, bounces, AgX (run() calls it)
  underwater(...)                 the sea from inside: a volume of water, sun through a moving pattern (shafts, dapples), the surface from below, marine snow
  open_sea(...)                   the sea from above: sky with a low sun, a moving ocean surface out to the horizon
  whale(kind, length)             a blue, humpback or sperm whale grown from profile curves; swim(o, ...) beats its tail; place(o, sec, xyz, heading, pitch, roll)
  diver(), hull(), krill(), snow(), blow(), rings()      things for scale and story
  camera(p0, p1, aim0, aim1, ...) one slow move with a little hand-held sway, focused on a distance or an object
  title(), lower_third(), figure(), credit(), caption()  quiet type on its own flat layer over the picture: never blurred by the lens, never hazed
  bar(p0, p1, label)              a measured line standing in the scene (a scale bar)
  finish()                        bloom, a trace of lens fringe, vignette, grain, the type layer (run() calls it)
  in_frame()                      prints `IN FRAME:` with any type that leaves the frame (run() calls it)

What makes it read as filmed: one sun, water that eats light with distance, the subject backlit or side-lit and never floodlit,
things near the lens out of focus, a camera that is never perfectly still, and nothing shown closer than its model can bear.
"""
import bpy, bmesh, sys, os, json, math, random, time
from mathutils import Vector, Matrix
from bpy_extras.object_utils import world_to_camera_view

argv = sys.argv[sys.argv.index("--") + 1:]
SHOT, RW, RH, MODE, OUT = argv[0], int(argv[1]), int(argv[2]), argv[3], argv[4]; REST = argv[5:]
HERE = os.path.dirname(os.path.abspath(__file__)); STORY = os.path.dirname(HERE); BUILD = os.path.join(STORY, "build", "doc")
TIM = json.load(open(os.path.join(BUILD, "timing.json"))); CFG = json.load(open(os.path.join(HERE, "shots.json"), encoding="utf-8"))
SH = next(s for s in TIM["shots"] if s["id"] == SHOT); FPS = TIM["fps"]; NF = SH["frames"]; END = NF / FPS
L = lambda i: SH["lines"][i]["t"]
D = lambda i: SH["lines"][i]["d"]
W = lambda i, f: L(i) + D(i) * f
fr = lambda sec: sec * FPS + 1
S = bpy.context.scene
WHITE = (0.93, 0.95, 0.96, 1); SAND = (0.98, 0.80, 0.50, 1)
_F = "/usr/share/fonts/truetype/"
FONTS = {"display": _F + "noto/NotoSerifDisplay-Regular.ttf", "serif": _F + "noto/NotoSerif-Regular.ttf", "black": _F + "lato/Lato-Black.ttf",
         "bold": _F + "lato/Lato-Bold.ttf", "med": _F + "lato/Lato-Medium.ttf", "light": _F + "lato/Lato-Regular.ttf", "thin": _F + "lato/Lato-Light.ttf"}
_fonts = {}; TEXTS = []; WORLD_TEXTS = []; OV = None; LOOK = {"exposure": 0.0, "bloom": 0.25, "grain": 0.06, "vignette": 0.45, "fringe": 0.006, "saturation": 1.0, "type": 3.0}


# ---------------------------------------------------------------- basics
def setup(samples=40, blur=False):
    for o in list(bpy.data.objects): bpy.data.objects.remove(o)
    r = S.render; r.engine = "CYCLES"; r.resolution_x, r.resolution_y, r.resolution_percentage = RW, RH, 100; r.fps = FPS
    S.frame_start, S.frame_end = 1, NF; r.image_settings.file_format = "PNG"; r.use_persistent_data = True
    _gpu(S)
    c = S.cycles; c.samples = samples; c.use_adaptive_sampling = True; c.adaptive_threshold = 0.05; c.use_denoising = True
    try: c.denoiser = "OPENIMAGEDENOISE"; c.denoising_use_gpu = True
    except Exception as e: print("denoiser:", e)
    c.max_bounces = 6; c.diffuse_bounces = 2; c.glossy_bounces = 3; c.transmission_bounces = 6; c.volume_bounces = 0; c.transparent_max_bounces = 8
    c.sample_clamp_indirect = 3.0; c.sample_clamp_direct = 0.0; c.caustics_reflective = False; c.caustics_refractive = False
    r.use_motion_blur = bool(blur); r.motion_blur_shutter = 0.5
    try: S.view_settings.view_transform = "AgX"; S.view_settings.look = "AgX - Medium High Contrast"
    except Exception as e: print("view:", e)
    w = bpy.data.worlds.new("w"); S.world = w; w.use_nodes = True


def _gpu(sc):
    try:
        cp = bpy.context.preferences.addons["cycles"].preferences; cp.compute_device_type = "OPTIX"; cp.get_devices()
        for d in cp.devices: d.use = d.type == "OPTIX"
        sc.cycles.device = "GPU"
    except Exception as e: print("no GPU:", e)


def K(o, path, sec, val):
    """Set a value and keyframe it at a second. path is a property name or '["custom"]'."""
    if path.startswith("["): o[path[2:-2]] = val
    else: setattr(o, path, val)
    o.keyframe_insert(path, frame=fr(sec))


def fade(o, t, a1=1.0, dur=0.6, a0=None):
    K(o, '["a"]', t, o["a"] if a0 is None else a0); K(o, '["a"]', t + dur, a1)


def show(o, t0, t1, a=1.0, dur=0.7):
    """Fade something in at t0 and out again by t1."""
    K(o, '["a"]', 0, 0.0); fade(o, t0, a, dur, 0.0); fade(o, t1 - dur, 0.0, dur, a)


def link(o, coll=None):
    (coll or S.collection).objects.link(o); return o


def mesh_obj(name, fn, mat=None, loc=(0, 0, 0), smooth=True, coll=None):
    me = bpy.data.meshes.new(name); bm = bmesh.new(); fn(bm); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); bm.free()
    o = link(bpy.data.objects.new(name, me), coll); o.location = loc; o["a"] = 1.0
    if mat: me.materials.append(mat)
    if smooth:
        for p in me.polygons: p.use_smooth = True
    return o


def light(name, kind, loc, aim, power, col=(1, 1, 1), size=1.0, spot=45, angle=1.0):
    d = bpy.data.lights.new(name, kind); d.energy = power; d.color = col
    if kind == "AREA": d.size = size
    if kind == "SPOT": d.spot_size = math.radians(spot); d.spot_blend = 0.7; d.shadow_soft_size = size
    if kind == "SUN": d.angle = math.radians(angle)
    o = link(bpy.data.objects.new(name, d)); o.location = loc
    o.rotation_euler = (Vector(aim) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
    return o


def _nodes(m):
    m.use_nodes = True; nt = m.node_tree; nt.nodes.clear(); return nt, nt.nodes.new, nt.links.new


def emit(name, col=WHITE, strength=1.0):
    """Light-emitting ink; the object's 'a' fades it in and out."""
    m = bpy.data.materials.new(name); nt, N, lk = _nodes(m)
    out = N("ShaderNodeOutputMaterial"); em = N("ShaderNodeEmission"); tr = N("ShaderNodeBsdfTransparent"); mx = N("ShaderNodeMixShader")
    aa = N("ShaderNodeAttribute"); aa.attribute_type = "OBJECT"; aa.attribute_name = "a"
    em.inputs["Color"].default_value = col; em.inputs["Strength"].default_value = strength
    lk(aa.outputs["Fac"], mx.inputs[0]); lk(tr.outputs[0], mx.inputs[1]); lk(em.outputs[0], mx.inputs[2]); lk(mx.outputs[0], out.inputs["Surface"])
    return m


def matte(name, col, rough=0.6, spec=0.3):
    m = bpy.data.materials.new(name); m.use_nodes = True; b = next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
    b.inputs["Base Color"].default_value = (*col[:3], 1); b.inputs["Roughness"].default_value = rough; b.inputs["Specular IOR Level"].default_value = spec
    return m


# ---------------------------------------------------------------- the sea from inside
def underwater(sun_el=64, sun_az=200, sun=5.0, sky=0.6, density=0.032, colour=(0.05, 0.30, 0.52), absorb=(0.04, 0.40, 0.80), shafts=1.0, cell=4.5, speed=1.0,
               surface=True, waves=0.6, anisotropy=0.55, floor=-600):
    """Open water seen from inside it. The sun stands sun_el degrees up toward compass sun_az (0 = +Y, in front of the camera: backlight).
    density sets how far you can see (0.03: shapes are gone by about 70 m; 0.06: by 35 m). shafts 0 gives even light, 1 strong shafts and dapples.
    Returns {"sun", "bg" (the sky's Background node), "water", "surface", "gobo"}; sink(h, ...) dims the light over time, as if going deeper. Deeper and darker: lower `sun` and `sky`, raise density a little, surface=False."""
    w = S.world; nt, N, lk = _nodes(w)
    out = N("ShaderNodeOutputWorld"); bg = N("ShaderNodeBackground"); sk = N("ShaderNodeTexSky")
    try: sk.sky_type = "MULTIPLE_SCATTERING"
    except Exception: pass
    try: sk.sun_disc = False; sk.sun_elevation = math.radians(sun_el); sk.sun_rotation = math.radians(sun_az)
    except Exception as e: print("sky:", e)
    bg.inputs["Strength"].default_value = 0.35 * sky; lk(sk.outputs[0], bg.inputs["Color"]); lk(bg.outputs[0], out.inputs["Surface"])
    h = {"bg": bg}
    # the water: one big homogeneous volume. Scattering gives the blue fog and the shafts, absorption takes the red out with distance
    m = bpy.data.materials.new("water"); nt, N, lk = _nodes(m); out = N("ShaderNodeOutputMaterial"); v = N("ShaderNodeVolumePrincipled")
    v.inputs["Color"].default_value = (*colour, 1); v.inputs["Density"].default_value = density; v.inputs["Anisotropy"].default_value = anisotropy
    v.inputs["Absorption Color"].default_value = (*absorb, 1); lk(v.outputs[0], out.inputs["Volume"])
    def slab(bm): bmesh.ops.create_cube(bm, size=1.0)
    wv = mesh_obj("water", slab, m, loc=(0, 0, floor / 2 + 0.4), smooth=False); wv.scale = (1400, 1400, -floor + 0.8); wv.visible_shadow = False; h["water"] = wv
    # the sun, and above the surface a sheet that only shadow rays meet: its moving holes make the shafts and the dapples on backs
    a, e = math.radians(sun_az), math.radians(sun_el); d = Vector((math.sin(a) * math.cos(e), math.cos(a) * math.cos(e), math.sin(e)))
    h["sun"] = light("sun", "SUN", d * 100, (0, 0, 0), sun, (1.0, 0.96, 0.88), angle=1.2)
    if shafts > 0:
        g = bpy.data.materials.new("gobo"); nt, N, lk = _nodes(g); out = N("ShaderNodeOutputMaterial"); tr = N("ShaderNodeBsdfTransparent")
        tc = N("ShaderNodeTexCoord"); big = N("ShaderNodeTexNoise"); big.noise_dimensions = "4D"; big.inputs["Scale"].default_value = 1.0 / (cell * 2.2); big.inputs["Detail"].default_value = 1.0
        vo = N("ShaderNodeTexVoronoi"); vo.voronoi_dimensions = "4D"; vo.feature = "DISTANCE_TO_EDGE"; vo.inputs["Scale"].default_value = 1.0 / (cell * 0.42)
        tm = N("ShaderNodeValue"); tm.label = "time"; h["gobo_time"] = tm
        r1 = N("ShaderNodeMapRange"); r1.interpolation_type = "SMOOTHSTEP"; r1.inputs["From Min"].default_value = 0.42; r1.inputs["From Max"].default_value = 0.62
        r2 = N("ShaderNodeMapRange"); r2.inputs["From Min"].default_value = 0.0; r2.inputs["From Max"].default_value = 0.35; r2.inputs["To Min"].default_value = 1.7; r2.inputs["To Max"].default_value = 0.35
        mu = N("ShaderNodeMath"); mu.operation = "MULTIPLY"; mixv = N("ShaderNodeMapRange"); mixv.inputs["To Min"].default_value = 1.0 - shafts * 0.92; mixv.inputs["To Max"].default_value = 1.0 + shafts * 1.4
        lk(tc.outputs["Object"], big.inputs["Vector"]); lk(tc.outputs["Object"], vo.inputs["Vector"]); lk(tm.outputs[0], big.inputs["W"]); lk(tm.outputs[0], vo.inputs["W"])
        lk(big.outputs[0], r1.inputs["Value"]); lk(vo.outputs["Distance"], r2.inputs["Value"]); lk(r1.outputs[0], mu.inputs[0]); lk(r2.outputs[0], mu.inputs[1])
        lk(mu.outputs[0], mixv.inputs["Value"]); lk(mixv.outputs[0], tr.inputs["Color"]); lk(tr.outputs[0], out.inputs["Surface"])
        tm.outputs[0].default_value = 0.0; tm.outputs[0].keyframe_insert("default_value", frame=1)
        tm.outputs[0].default_value = END * 0.16 * speed; tm.outputs[0].keyframe_insert("default_value", frame=NF)
        _linear(nt)
        gp = mesh_obj("gobo", lambda bm: bmesh.ops.create_grid(bm, x_segments=1, y_segments=1, size=700), g, loc=(0, 0, 3.0), smooth=False)
        gp.visible_camera = gp.visible_diffuse = gp.visible_glossy = gp.visible_transmission = gp.visible_volume_scatter = False; h["gobo"] = gp
    if surface:
        # the surface from below: water-to-air glass that lets shadow rays straight through. Looking up you get the bright window of sky, around it the mirror of the deep
        sm = bpy.data.materials.new("surface"); nt, N, lk = _nodes(sm); out = N("ShaderNodeOutputMaterial"); gl = N("ShaderNodeBsdfGlass"); tr = N("ShaderNodeBsdfTransparent")
        mx = N("ShaderNodeMixShader"); lp = N("ShaderNodeLightPath"); gl.inputs["IOR"].default_value = 1.33; gl.inputs["Roughness"].default_value = 0.02
        lk(lp.outputs["Is Shadow Ray"], mx.inputs[0]); lk(gl.outputs[0], mx.inputs[1]); lk(tr.outputs[0], mx.inputs[2]); lk(mx.outputs[0], out.inputs["Surface"])
        h["surface"] = _ocean("surface", sm, waves=waves, size=160, repeat=5, res=10, flip=True)
    return h


def sink(h, t0, t1, to=0.15):
    """Dim the sun and the sky of underwater() from second t0 to t1 down to a fraction of what they were: the shot goes deeper."""
    sun = h["sun"].data; e = sun.energy; st = h["bg"].inputs["Strength"]; v = st.default_value
    for t, k in ((t0, 1.0), (t1, to)):
        sun.energy = e * k; sun.keyframe_insert("energy", frame=fr(t)); st.default_value = v * k; st.keyframe_insert("default_value", frame=fr(t))


def _linear(idblock):
    """Make an id's keyframes run straight (Blender eases them by default). Works with Blender 5's layered actions."""
    try:
        act = idblock.animation_data.action
        for layer in act.layers:
            for strip in layer.strips:
                for slot in act.slots:
                    cb = strip.channelbag(slot)
                    for fc in (cb.fcurves if cb else []):
                        for kp in fc.keyframe_points: kp.interpolation = "LINEAR"
    except Exception as e: print("linear:", e)


linear = _linear


def _ocean(name, mat, waves=1.0, size=200, repeat=3, res=12, flip=False, wind=6.0, chop=1.0, seed=1):
    me = bpy.data.meshes.new(name); bm = bmesh.new(); bmesh.ops.create_grid(bm, x_segments=1, y_segments=1, size=1); bm.to_mesh(me); bm.free()
    o = link(bpy.data.objects.new(name, me)); me.materials.append(mat); o["a"] = 1.0
    md = o.modifiers.new("ocean", "OCEAN"); md.geometry_mode = "GENERATE"; md.spatial_size = int(size); md.size = 1.0; md.repeat_x = md.repeat_y = repeat
    md.resolution = res; md.wave_scale = waves; md.choppiness = chop; md.wind_velocity = wind; md.wave_scale_min = 0.02; md.random_seed = seed; md.use_normals = False
    md.time = 0.0; md.keyframe_insert("time", frame=1); md.time = END; md.keyframe_insert("time", frame=NF); _linear(o)
    o.location = (-size * repeat / 2, -size * repeat / 2, 0)
    for p in me.polygons: p.use_smooth = True
    sm = o.modifiers.new("smooth", "NODES") if False else None
    o.visible_shadow = not flip
    try: bpy.context.view_layer.objects.active = o; o.select_set(True); bpy.ops.object.shade_smooth(); o.select_set(False)
    except Exception as e: print("shade:", e)
    return o


def snow(n=1600, box=((-14, -4, -22), (14, 45, -1)), size=(0.003, 0.009), seed=2, drift=(0.25, 0.0, -0.12), glow=0.0, col=(0.45, 0.55, 0.6)):
    """Marine snow: specks hanging in the water through a box, drifting slowly. Near the lens they go to soft discs, in a shaft they sparkle."""
    rnd = random.Random(seed); (x0, y0, z0), (x1, y1, z1) = box
    def fn(bm):
        for _ in range(n):
            c = Vector((rnd.uniform(x0, x1), rnd.uniform(y0, y1), rnd.uniform(z0, z1))); r = rnd.uniform(*size) * (1 + 2 * (rnd.random() ** 6))
            bmesh.ops.create_icosphere(bm, subdivisions=1, radius=r, matrix=Matrix.Translation(c))
    m = bpy.data.materials.new("snow"); m.use_nodes = True; b = next(x for x in m.node_tree.nodes if x.type == "BSDF_PRINCIPLED")
    b.inputs["Base Color"].default_value = (*col, 1); b.inputs["Roughness"].default_value = 0.9; b.inputs["Emission Color"].default_value = (*col, 1); b.inputs["Emission Strength"].default_value = glow
    o = mesh_obj("snow", fn, m, smooth=False); o.visible_shadow = False
    K(o, "location", 0, (0, 0, 0)); K(o, "location", END, tuple(v * END for v in drift)); _linear(o)
    return o


# ---------------------------------------------------------------- the sea from above
def open_sea(sun_el=4.0, sun_az=0.0, strength=0.05, waves=0.5, wind=6.0, air=1.0, dust=2.5, ozone=1.0, sun_size=1.1, sun_power=0.15, chop=1.2, colour=(0.004, 0.022, 0.035)):
    """The open ocean under a low sun (sun_az 0 = straight ahead of a camera looking along +Y, so the water glitters toward the lens).
    Returns {"sea", "far", "sky"}. Keep the camera 1.5 to 6 m up; long lenses hide the repeat of the waves."""
    w = S.world; nt, N, lk = _nodes(w); out = N("ShaderNodeOutputWorld"); bg = N("ShaderNodeBackground"); sk = N("ShaderNodeTexSky")
    try: sk.sky_type = "MULTIPLE_SCATTERING"
    except Exception: pass
    try:
        sk.sun_disc = True; sk.sun_elevation = math.radians(sun_el); sk.sun_rotation = math.radians(sun_az); sk.sun_size = math.radians(sun_size)
        sk.sun_intensity = sun_power; sk.air_density = air; sk.aerosol_density = dust; sk.ozone_density = ozone
    except Exception as e: print("sky:", e)
    bg.inputs["Strength"].default_value = strength; lk(sk.outputs[0], bg.inputs["Color"]); lk(bg.outputs[0], out.inputs["Surface"])
    m = bpy.data.materials.new("sea"); m.use_nodes = True; nt = m.node_tree; N = nt.nodes.new; lk = nt.links.new
    b = next(x for x in nt.nodes if x.type == "BSDF_PRINCIPLED"); b.inputs["Base Color"].default_value = (*colour, 1); b.inputs["Roughness"].default_value = 0.035; b.inputs["IOR"].default_value = 1.33
    tc = N("ShaderNodeTexCoord"); nz = N("ShaderNodeTexNoise"); nz.noise_dimensions = "4D"; nz.inputs["Scale"].default_value = 2.2; nz.inputs["Detail"].default_value = 3.0
    tm = N("ShaderNodeValue"); bp = N("ShaderNodeBump"); bp.inputs["Strength"].default_value = 0.12; bp.inputs["Distance"].default_value = 0.05
    lk(tc.outputs["Object"], nz.inputs["Vector"]); lk(tm.outputs[0], nz.inputs["W"]); lk(nz.outputs[0], bp.inputs["Height"]); lk(bp.outputs[0], b.inputs["Normal"])
    tm.outputs[0].default_value = 0.0; tm.outputs[0].keyframe_insert("default_value", frame=1); tm.outputs[0].default_value = END * 0.5; tm.outputs[0].keyframe_insert("default_value", frame=NF); _linear(nt)
    sea = _ocean("sea", m, waves=waves, size=70, repeat=9, res=16, wind=wind, chop=chop)
    def ring(bm):                                                       # flat water from the edge of the waves to the horizon
        bmesh.ops.create_circle(bm, cap_ends=True, segments=64, radius=60000)
    far = mesh_obj("far", ring, m, loc=(0, 0, -0.35), smooth=False)
    return {"sea": sea, "far": far, "sky": sk, "bg": bg}


def blow(loc, t, height=9.0, lean=(0.6, 0.0), life=3.6, density=1.2, col=(1.0, 0.95, 0.9), glow=1.0, glow_col=(1.0, 0.8, 0.55)):
    """A whale's breath: a column of mist that shoots up at second t, drifts down wind and thins away. Backlight it.
    glow is the light the mist holds itself: raise it until the blow just reads against the sky, no further."""
    m = bpy.data.materials.new("blow"); nt, N, lk = _nodes(m); out = N("ShaderNodeOutputMaterial"); v = N("ShaderNodeVolumePrincipled")
    tc = N("ShaderNodeTexCoord"); nz = N("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 2.6; nz.inputs["Detail"].default_value = 4.0
    gr = N("ShaderNodeTexGradient"); gr.gradient_type = "SPHERICAL"; mp = N("ShaderNodeMapping"); mp.inputs["Location"].default_value = (-1, -1, -1); mp.inputs["Scale"].default_value = (2, 2, 2)
    r1 = N("ShaderNodeMapRange"); r1.inputs["From Min"].default_value = 0.38; r1.inputs["From Max"].default_value = 0.7
    mu = N("ShaderNodeMath"); mu.operation = "MULTIPLY"; mu2 = N("ShaderNodeMath"); mu2.operation = "MULTIPLY"; aa = N("ShaderNodeAttribute"); aa.attribute_type = "OBJECT"; aa.attribute_name = "a"
    mu3 = N("ShaderNodeMath"); mu3.operation = "MULTIPLY"; mu3.inputs[1].default_value = density
    lk(tc.outputs["Object"], nz.inputs["Vector"]); lk(nz.outputs[0], r1.inputs["Value"]); lk(tc.outputs["Generated"], mp.inputs["Vector"]); lk(mp.outputs[0], gr.inputs[0])
    lk(r1.outputs[0], mu.inputs[0]); lk(gr.outputs["Fac"], mu.inputs[1]); lk(mu.outputs[0], mu2.inputs[0]); lk(aa.outputs["Fac"], mu2.inputs[1]); lk(mu2.outputs[0], mu3.inputs[0])
    mu4 = N("ShaderNodeMath"); mu4.operation = "MULTIPLY"; mu4.inputs[1].default_value = glow; lk(mu2.outputs[0], mu4.inputs[0]); lk(mu4.outputs[0], v.inputs["Emission Strength"])
    v.inputs["Emission Color"].default_value = (*glow_col, 1)                # mist against a bright sky only shows if it holds a little light of its own
    lk(mu3.outputs[0], v.inputs["Density"]); v.inputs["Color"].default_value = (*col, 1); v.inputs["Anisotropy"].default_value = 0.7; lk(v.outputs[0], out.inputs["Volume"])
    o = mesh_obj("blow", lambda bm: bmesh.ops.create_icosphere(bm, subdivisions=3, radius=1.0), m, loc=loc); o.visible_shadow = False
    x, y, z = loc; w0 = height * 0.07
    K(o, "scale", 0, (0.01, 0.01, 0.01)); K(o, '["a"]', 0, 0.0)
    K(o, "scale", t, (w0, w0, 0.2)); K(o, "location", t, (x, y, z)); K(o, '["a"]', t, 0.0)
    K(o, '["a"]', t + 0.12, 1.0)
    K(o, "scale", t + 0.55, (height * 0.13, height * 0.13, height * 0.52)); K(o, "location", t + 0.55, (x + lean[0] * 0.3, y + lean[1] * 0.3, z + height * 0.48))
    K(o, '["a"]', t + 0.9, 0.85)
    K(o, "scale", t + life, (height * 0.34, height * 0.34, height * 0.62)); K(o, "location", t + life, (x + lean[0] * life, y + lean[1] * life, z + height * 0.5)); K(o, '["a"]', t + life, 0.0)
    return o


# ---------------------------------------------------------------- animals and things
def _cr(pts, s):
    """Catmull-Rom through rows of (s, a, b, ...): the values at s."""
    n = len(pts); i = max(1, min(n - 1, next((k for k in range(1, n) if pts[k][0] >= s), n - 1)))
    p0, p1, p2, p3 = pts[max(0, i - 2)], pts[i - 1], pts[i], pts[min(n - 1, i + 1)]
    t = 0.0 if p2[0] == p1[0] else (s - p1[0]) / (p2[0] - p1[0]); out = []
    for k in range(1, len(p1)):
        a, b, c, d = p0[k], p1[k], p2[k], p3[k]
        v = 0.5 * ((2 * b) + (-a + c) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (-a + 3 * b - 3 * c + d) * t ** 3)
        out.append(min(max(v, min(b, c) - 0.15 * abs(c - b)), max(b, c) + 0.15 * abs(c - b)))
    return out


# rows of (s along the body from snout 0 to tail 1, back height, belly depth, half width), all as fractions of the length
WHALES = {
    "blue": dict(length=27.0, body=[(0, .003, .008, .012), (.02, .012, .030, .040), (.07, .022, .058, .062), (.14, .034, .078, .072), (.20, .046, .086, .076), (.30, .056, .086, .076),
                                    (.42, .060, .076, .070), (.55, .058, .058, .058), (.68, .050, .040, .042), (.80, .038, .026, .024), (.90, .026, .018, .012), (.97, .017, .013, .008), (1.0, .010, .010, .012)],
                 flipper=dict(at=.27, length=.13, chord=.036, sweep=.55, down=.45), fluke=dict(span=.125, chord=.085, sweep=.55), dorsal=dict(at=.76, height=.014, chord=.035),
                 top=(0.115, 0.17, 0.21), belly=(0.30, 0.38, 0.42), mottle=0.55, grooves=1.0, power=2.4),
    "humpback": dict(length=14.0, body=[(0, .006, .008, .014), (.04, .030, .046, .050), (.12, .050, .092, .086), (.22, .070, .126, .106), (.35, .090, .130, .110), (.50, .094, .104, .094),
                                        (.65, .078, .070, .064), (.80, .052, .040, .031), (.92, .030, .024, .014), (1.0, .013, .013, .015)],
                     flipper=dict(at=.29, length=.30, chord=.060, sweep=.30, down=.35), fluke=dict(span=.165, chord=.105, sweep=.50), dorsal=dict(at=.66, height=.026, chord=.060),
                     top=(0.035, 0.04, 0.05), belly=(0.55, 0.57, 0.58), flipper_col=(0.22, 0.24, 0.25), mottle=0.3, grooves=1.0, power=2.2),
    "sperm": dict(length=16.0, body=[(0, .040, .034, .030), (.012, .082, .066, .060), (.05, .104, .084, .074), (.15, .114, .090, .080), (.30, .118, .100, .086), (.42, .114, .104, .090),
                                     (.55, .100, .090, .080), (.70, .074, .060, .050), (.85, .044, .034, .021), (.95, .025, .020, .012), (1.0, .013, .013, .015)],
                  flipper=dict(at=.33, length=.085, chord=.050, sweep=.35, down=.5), fluke=dict(span=.14, chord=.10, sweep=.35), dorsal=dict(at=.66, height=.022, chord=.085),
                  top=(0.07, 0.07, 0.075), belly=(0.16, 0.16, 0.165), mottle=0.4, grooves=0.0, power=3.2),
}


def _fin(bm, root, span, chord_dir, normal, length, chord, sweep, thick=0.10, n=10, m=12, tip=0.12, bend=0.0, mark=None):
    """A fin, flipper or fluke blade: elliptical sections along a swept, tapering span. Its root is left open inside the body."""
    span, chord_dir, normal = Vector(span).normalized(), Vector(chord_dir).normalized(), Vector(normal).normalized(); rings = []
    for i in range(n + 1):
        t = i / n; c = chord * (0.72 + 0.5 * math.sin(math.pi * min(1.0, t * 1.15) * 0.9)) * (1 - t ** 3 * (1 - tip)) * (1.0 - 0.25 * t)
        ctr = Vector(root) + span * (length * t) - chord_dir * (sweep * length * t ** 1.5) + normal * (bend * length * t * t)
        rings.append([bm.verts.new(ctr + chord_dir * (c / 2 * math.cos(2 * math.pi * k / m)) + normal * (thick * c / 2 * math.sin(2 * math.pi * k / m) * (1 - 0.5 * t))) for k in range(m)])
        if mark:
            for v in rings[-1]: v[mark[0]] = mark[1]
    for a, b in zip(rings, rings[1:]):
        for k in range(m): bm.faces.new((a[k], a[(k + 1) % m], b[(k + 1) % m], b[k]))
    bm.faces.new(rings[-1])


def skin(name, top, belly, mottle=0.5, grooves=1.0, wet=0.5, scale=1.0, flipper=None):
    """Whale skin: dark back shading to a pale belly, blotches, fine scratches in the gloss, long throat grooves by bump."""
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; N = nt.nodes.new; lk = nt.links.new
    b = next(x for x in nt.nodes if x.type == "BSDF_PRINCIPLED"); tc = N("ShaderNodeTexCoord"); sx = N("ShaderNodeSeparateXYZ"); lk(tc.outputs["Generated"], sx.inputs[0])
    cs = N("ShaderNodeMapRange"); cs.interpolation_type = "SMOOTHSTEP"; cs.inputs["From Min"].default_value = 0.30; cs.inputs["From Max"].default_value = 0.56; lk(sx.outputs["Z"], cs.inputs["Value"])
    base0 = N("ShaderNodeMix"); base0.data_type = "RGBA"; base0.inputs[6].default_value = (*belly, 1); base0.inputs[7].default_value = (*top, 1); lk(cs.outputs[0], base0.inputs[0])
    fa = N("ShaderNodeAttribute"); fa.attribute_name = "fin"; f1 = N("ShaderNodeMapRange"); f1.inputs["From Max"].default_value = 1.0; lk(fa.outputs["Fac"], f1.inputs["Value"])     # any fin
    f2 = N("ShaderNodeMapRange"); f2.inputs["From Min"].default_value = 1.0; f2.inputs["From Max"].default_value = 2.0; lk(fa.outputs["Fac"], f2.inputs["Value"])                    # the flippers
    bf = N("ShaderNodeMix"); bf.data_type = "RGBA"; bf.inputs[7].default_value = (*top, 1); lk(f1.outputs[0], bf.inputs[0]); lk(base0.outputs[2], bf.inputs[6])
    base = N("ShaderNodeMix"); base.data_type = "RGBA"; base.inputs[7].default_value = (*(flipper or top), 1); lk(f2.outputs[0], base.inputs[0]); lk(bf.outputs[2], base.inputs[6])
    mp = N("ShaderNodeMapping"); mp.inputs["Scale"].default_value = (14 * scale, 4 * scale, 4 * scale); lk(tc.outputs["Generated"], mp.inputs[0])
    n1 = N("ShaderNodeTexNoise"); n1.inputs["Scale"].default_value = 3.0; n1.inputs["Detail"].default_value = 6.0; n1.inputs["Roughness"].default_value = 0.65; lk(mp.outputs[0], n1.inputs["Vector"])
    r1 = N("ShaderNodeMapRange"); r1.inputs["From Min"].default_value = 0.35; r1.inputs["From Max"].default_value = 0.7; r1.inputs["To Min"].default_value = 1.0 - 0.45 * mottle; r1.inputs["To Max"].default_value = 1.0 + 0.9 * mottle
    lk(n1.outputs[0], r1.inputs["Value"]); mul = N("ShaderNodeMix"); mul.data_type = "RGBA"; mul.blend_type = "MULTIPLY"; mul.inputs[0].default_value = 1.0
    lk(base.outputs[2], mul.inputs[6]); lk(r1.outputs[0], mul.inputs[7]); lk(mul.outputs[2], b.inputs["Base Color"])
    n2 = N("ShaderNodeTexNoise"); n2.inputs["Scale"].default_value = 40.0; n2.inputs["Detail"].default_value = 4.0; lk(mp.outputs[0], n2.inputs["Vector"])
    rr = N("ShaderNodeMapRange"); rr.inputs["To Min"].default_value = wet * 0.7; rr.inputs["To Max"].default_value = min(1.0, wet * 1.9); lk(n2.outputs[0], rr.inputs["Value"]); lk(rr.outputs[0], b.inputs["Roughness"])
    bp = N("ShaderNodeBump"); bp.inputs["Strength"].default_value = 0.25; bp.inputs["Distance"].default_value = 0.02; lk(n2.outputs[0], bp.inputs["Height"])
    if grooves:
        wv = N("ShaderNodeTexWave"); wv.wave_type = "BANDS"; wv.bands_direction = "Y"; wv.inputs["Scale"].default_value = 26.0; wv.inputs["Distortion"].default_value = 0.4; lk(tc.outputs["Generated"], wv.inputs["Vector"])
        gm = N("ShaderNodeMapRange"); gm.interpolation_type = "SMOOTHSTEP"; gm.inputs["From Min"].default_value = 0.46; gm.inputs["From Max"].default_value = 0.34; lk(sx.outputs["Z"], gm.inputs["Value"])
        gx = N("ShaderNodeMapRange"); gx.interpolation_type = "SMOOTHSTEP"; gx.inputs["From Min"].default_value = 0.42; gx.inputs["From Max"].default_value = 0.52; lk(sx.outputs["X"], gx.inputs["Value"])
        g1 = N("ShaderNodeMath"); g1.operation = "MULTIPLY"; lk(gm.outputs[0], g1.inputs[0]); lk(gx.outputs[0], g1.inputs[1])
        g0 = N("ShaderNodeMath"); g0.operation = "SUBTRACT"; g0.use_clamp = True; g0.inputs[0].default_value = 1.0; lk(f1.outputs[0], g0.inputs[1])
        g3 = N("ShaderNodeMath"); g3.operation = "MULTIPLY"; lk(g1.outputs[0], g3.inputs[0]); lk(g0.outputs[0], g3.inputs[1])
        g2 = N("ShaderNodeMath"); g2.operation = "MULTIPLY"; lk(g3.outputs[0], g2.inputs[0]); lk(wv.outputs["Fac"], g2.inputs[1])
        b2 = N("ShaderNodeBump"); b2.inputs["Strength"].default_value = 0.9 * grooves; b2.inputs["Distance"].default_value = 0.06; lk(g2.outputs[0], b2.inputs["Height"]); lk(bp.outputs[0], b2.inputs["Normal"]); bp = b2
    lk(bp.outputs[0], b.inputs["Normal"]); b.inputs["Specular IOR Level"].default_value = 0.3
    return m


def whale(kind="blue", length=None, name=None, mat=None, tint=1.0, detail=1):
    """A whale grown from profile curves: +X is forward, its middle at the origin. kind: blue, humpback, sperm (WHALES holds the shapes; add your own).
    Built to be seen as a shape in the water: side on, from below or against the light, not in close-up. swim() beats the tail.
    tint darkens the skin (0.4 for a silhouette); detail 0 skips the smoothing for whales far away (faster frames)."""
    sp = WHALES[kind]; Lg = float(length or sp["length"]); body = sp["body"]; NS, NR = 84, 32
    def fn(bm):
        rings = []; fl = bm.verts.layers.float.new("fin")                  # 0 on the body, 1 on flukes and dorsal, 2 on flippers: the skin reads it
        for i in range(NS):
            s = 0.5 - 0.5 * math.cos(math.pi * i / (NS - 1)); s = 0.004 + s * 0.996; top, bot, wd = _cr(body, s); x = Lg * (0.5 - s); ring = []
            for k in range(NR):
                a = 2 * math.pi * k / NR; ca, sa = math.cos(a), math.sin(a); p = 2.0 / sp["power"]
                y = wd * Lg * math.copysign(abs(ca) ** p, ca); z = (top if sa > 0 else bot) * Lg * math.copysign(abs(sa) ** p, sa)
                if kind == "sperm" and sa < 0: y *= 1.0 - 0.45 * abs(sa) * max(0.0, 1 - s / 0.3)          # a narrow underslung jaw
                ring.append(bm.verts.new((x, y, z)))
            rings.append(ring)
        for a, b in zip(rings, rings[1:]):
            for k in range(NR): bm.faces.new((a[k], a[(k + 1) % NR], b[(k + 1) % NR], b[k]))
        nose = bm.verts.new((Lg * 0.5 + body[0][3] * Lg * 0.35, 0, (body[0][1] - body[0][2]) * Lg * 0.5))
        for k in range(NR): bm.faces.new((nose, rings[0][(k + 1) % NR], rings[0][k]))
        bm.faces.new(rings[-1])
        f = sp["fluke"]; xt = Lg * (0.5 - 0.985)
        for sgn in (1, -1): _fin(bm, (xt, 0, 0), (-0.12, sgn, 0), (1, 0, 0), (0, 0, 1), f["span"] * Lg, f["chord"] * Lg, f["sweep"], thick=0.11, tip=0.08, mark=(fl, 1.0))
        p = sp["flipper"]; top, bot, wd = _cr(body, p["at"]); xf = Lg * (0.5 - p["at"])
        for sgn in (1, -1):
            _fin(bm, (xf, sgn * wd * Lg * 0.62, -bot * Lg * 0.55), (-0.30, sgn * 0.85, -p["down"]), (1, 0, 0.12), (0, sgn * 0.45, 1), p["length"] * Lg, p["chord"] * Lg, p["sweep"], thick=0.16, tip=0.2,
                 bend=-0.08 if kind == "humpback" else 0.0, mark=(fl, 2.0))
        dd = sp["dorsal"]; top, bot, wd = _cr(body, dd["at"])
        _fin(bm, (Lg * (0.5 - dd["at"]), 0, top * Lg * 0.9), (-0.55, 0, 1), (1, 0, 0), (0, 1, 0), dd["height"] * Lg * 1.6, dd["chord"] * Lg, 0.8, thick=0.22, n=6, tip=0.15, mark=(fl, 1.0))
    o = mesh_obj(name or kind, fn, mat or skin(kind + "_skin", tuple(c * tint for c in sp["top"]), tuple(c * tint for c in sp["belly"]), sp["mottle"], sp["grooves"], flipper=tuple(c * tint for c in sp["flipper_col"]) if sp.get("flipper_col") else None))
    sd = o.modifiers.new("sub", "SUBSURF"); sd.levels = detail; sd.render_levels = detail
    o.shape_key_add(name="Basis"); k1 = o.shape_key_add(name="beat"); k2 = o.shape_key_add(name="wave"); k1.slider_min = k2.slider_min = -1.0
    for v in o.data.vertices:
        s = 0.5 - v.co.x / Lg; u = min(max((s - 0.30) / 0.70, 0.0), 1.3)
        for kb, dz, sl in ((k1, 0.085 * Lg * u ** 2.2, 0.085 * 2.2 * u ** 1.2 / 0.70), (k2, 0.045 * Lg * math.sin(math.pi * min(u, 1.15)) * u, 0.045 * (math.pi * math.cos(math.pi * min(u, 1.15)) * u + math.sin(math.pi * min(u, 1.15))) / 0.70)):
            kb.data[v.index].co = (v.co.x + v.co.z * sl, v.co.y, v.co.z + dz)
    o["length"] = Lg
    return o


def swim(o, t0=0.0, t1=None, period=5.0, amp=0.6, phase=0.0):
    """Beat the tail from t0 to t1: one up-and-down every `period` seconds. A big whale cruising is slow: 4 to 7 s. amp 1 is a hard push."""
    t1 = END if t1 is None else t1; kb = o.data.shape_keys.key_blocks; t = t0
    while t <= t1 + 0.2:
        a = 2 * math.pi * (t / period) + phase
        kb["beat"].value = amp * math.sin(a); kb["beat"].keyframe_insert("value", frame=fr(t)); kb["wave"].value = amp * 0.6 * math.cos(a); kb["wave"].keyframe_insert("value", frame=fr(t)); t += period / 10.0


def place(o, sec, loc, heading=0.0, pitch=0.0, roll=0.0):
    """Key where a thing is and which way it points: heading 0 swims along +X, 90 along +Y (away from the camera); pitch up is positive."""
    o.rotation_mode = "XYZ"; K(o, "location", sec, loc); K(o, "rotation_euler", sec, (math.radians(roll), math.radians(-pitch), math.radians(heading)))


def glide(o, p0, p1, heading=None, pitch=0.0, roll=0.0, t0=0.0, t1=None):
    """A straight, steady passage from p0 to p1 over the shot (heading taken from the path when not given)."""
    t1 = END if t1 is None else t1; d = Vector(p1) - Vector(p0)
    hd = math.degrees(math.atan2(d.y, d.x)) if heading is None else heading
    if pitch is None: pitch = math.degrees(math.atan2(d.z, math.hypot(d.x, d.y)))
    place(o, t0, p0, hd, pitch, roll); place(o, t1, p1, hd, pitch, roll); _linear(o)


def diver(name="diver"):
    """A scuba diver about 1.8 m long, swimming along +X: for scale, far away. Never show it close."""
    def fn(bm):
        def blob(c, r, s):
            bmesh.ops.create_icosphere(bm, subdivisions=2, radius=1.0, matrix=Matrix.Translation(c) @ Matrix.Diagonal((*[r * k for k in s], 1)))
        blob((0.55, 0, 0.02), 0.115, (1, 1, 1)); blob((0.18, 0, 0), 0.17, (1.9, 1.0, 0.75)); blob((0.12, 0, 0.17), 0.1, (2.6, 0.9, 0.9))      # head, trunk, tank
        for sy in (0.09, -0.09):
            blob((-0.42, sy, 0.0), 0.075, (4.2, 1, 1)); blob((-0.98, sy, -0.03), 0.06, (3.6, 1.7, 0.35))                                         # leg, fin
            blob((0.5, sy * 2.4, -0.1), 0.05, (3.6, 1, 1))                                                                                        # arm
    return mesh_obj(name, fn, matte("neoprene", (0.02, 0.02, 0.022), 0.55))


def bubbles(loc, n=40, rise=6.0, spread=0.5, seed=3):
    """A loose column of bubbles climbing from a point over the shot."""
    rnd = random.Random(seed)
    def fn(bm):
        for _ in range(n):
            c = Vector((rnd.gauss(0, spread * 0.4), rnd.gauss(0, spread * 0.4), rnd.uniform(0, rise))); c.x += c.z * 0.06
            bmesh.ops.create_icosphere(bm, subdivisions=1, radius=rnd.uniform(0.015, 0.05), matrix=Matrix.Translation(c))
    m = bpy.data.materials.new("bubble"); m.use_nodes = True; b = next(x for x in m.node_tree.nodes if x.type == "BSDF_PRINCIPLED")
    b.inputs["Base Color"].default_value = (0.9, 0.97, 1, 1); b.inputs["Roughness"].default_value = 0.1; b.inputs["Emission Color"].default_value = (0.7, 0.9, 1, 1); b.inputs["Emission Strength"].default_value = 0.3
    o = mesh_obj("bubbles", fn, m, loc=loc); o.visible_shadow = False; return o


def hull(length=58.0, beam=9.5, draft=4.5, name="hull"):
    """A ship's hull sitting in the surface, for looking up at from below: a dark shape in the bright window."""
    def fn(bm):
        NS, NR = 40, 16; rings = []
        for i in range(NS):
            s = i / (NS - 1); x = length * (s - 0.5)
            w = beam / 2 * ((0.5 + 0.5 * math.sin(math.pi / 2 * s / 0.3)) if s < 0.3 else 1.0 if s < 0.58 else max(0.03, math.cos(math.pi / 2 * (s - 0.58) / 0.42)) ** 0.75)
            dr = draft * (0.6 + 0.4 * min(1.0, s / 0.25)) * (1.0 if s < 0.8 else 0.55 + 0.45 * (1 - s) / 0.2); ring = []
            for k in range(NR):
                a = math.pi * k / (NR - 1); ring.append(bm.verts.new((x, w * math.copysign(abs(math.cos(a)) ** 0.6, math.cos(a)), -dr * math.sin(a) ** 0.55)))
            top = [bm.verts.new((x, w * 1.03, 2.5)), bm.verts.new((x, -w * 1.03, 2.5))]; rings.append([top[0]] + ring + [top[1]])
        n = len(rings[0])
        for a, b in zip(rings, rings[1:]):
            for k in range(n): bm.faces.new((a[k], a[(k + 1) % n], b[(k + 1) % n], b[k]))
        bm.faces.new(rings[0]); bm.faces.new(rings[-1])
    return mesh_obj(name, fn, matte("hull", (0.035, 0.02, 0.016), 0.7))


def krill(n=3500, centre=(0, 8, -6), radius=(5, 4, 2.2), size=0.05, seed=5, col=(1.0, 0.42, 0.26)):
    """A swarm of krill: thousands of small pale-orange bodies in a loose cloud that drifts and turns a little."""
    rnd = random.Random(seed)
    def fn(bm):
        for _ in range(n):
            g = Vector((rnd.gauss(0, 0.45), rnd.gauss(0, 0.45), rnd.gauss(0, 0.45))); c = Vector((g.x * radius[0], g.y * radius[1], g.z * radius[2]))
            rot = Matrix.Rotation(rnd.uniform(-0.7, 0.7), 4, "Y") @ Matrix.Rotation(rnd.uniform(-0.6, 0.6) + 0.3, 4, "Z"); k = size * rnd.uniform(0.7, 1.2)
            bmesh.ops.create_icosphere(bm, subdivisions=1, radius=1.0, matrix=Matrix.Translation(c) @ rot @ Matrix.Diagonal((k * 0.5, k * 0.11, k * 0.13, 1)))
    m = bpy.data.materials.new("krill"); m.use_nodes = True; b = next(x for x in m.node_tree.nodes if x.type == "BSDF_PRINCIPLED")
    b.inputs["Base Color"].default_value = (*col, 1); b.inputs["Roughness"].default_value = 0.35; b.inputs["Subsurface Weight"].default_value = 0.0
    b.inputs["Emission Color"].default_value = (*col, 1); b.inputs["Emission Strength"].default_value = 0.08
    o = mesh_obj("krill", fn, m, loc=centre, smooth=False); o.visible_shadow = False
    K(o, "rotation_euler", 0, (0, 0, 0)); K(o, "rotation_euler", END, (0.05, 0.03, 0.22)); K(o, "location", 0, centre); K(o, "location", END, (centre[0] + 0.8, centre[1], centre[2] + 0.3)); _linear(o)
    return o


def rings(centre, t0, t1, n=5, reach=30.0, every=1.1, toward=None, col=(0.75, 0.95, 1.0, 1), strength=0.9, width=0.012, a=0.4):
    """Sound made visible: thin rings that grow out from a point and fade, one every `every` seconds. They face the camera (or `toward`)."""
    m = emit("ring", col, strength); out = []; t = t0; i = 0
    while t < t1 and i < 40:
        def fn(bm): bmesh.ops.create_circle(bm, cap_ends=False, segments=128, radius=1.0)
        me = bpy.data.meshes.new("ring"); bm = bmesh.new(); r = bmesh.ops.create_circle(bm, cap_ends=False, segments=160, radius=1.0)
        e = bmesh.ops.extrude_edge_only(bm, edges=bm.edges[:]); vs = [v for v in e["geom"] if isinstance(v, bmesh.types.BMVert)]
        for v in vs: v.co *= 1.0 + width
        bm.to_mesh(me); bm.free(); o = link(bpy.data.objects.new("ring", me)); me.materials.append(m); o["a"] = 0.0; o.location = centre; o.visible_shadow = False
        tk = o.constraints.new("TRACK_TO"); tk.target = toward or S.camera; tk.track_axis = "TRACK_Z"; tk.up_axis = "UP_Y"
        life = reach / (reach / (every * n))                                                   # each ring lives n beats
        K(o, "scale", t, (0.3, 0.3, 0.3)); K(o, "scale", t + life, (reach, reach, reach)); K(o, '["a"]', 0, 0.0); K(o, '["a"]', t, 0.0); K(o, '["a"]', t + 0.25, a); K(o, '["a"]', t + life, 0.0)
        _linear(o); out.append(o); t += every; i += 1
    return out


# ---------------------------------------------------------------- the camera
def camera(p0, p1, aim0, aim1=None, lens=35, fstop=2.8, focus=None, shake=0.03, ease=False, clip=(0.1, 100000)):
    """The one move of the shot: a steady drift from p0 to p1 looking at a point that may drift too, with a slow hand-held sway (shake, in metres
    at the camera; 0 for a tripod). focus: an object to hold sharp, a distance in metres, or None for the aim point."""
    cd = bpy.data.cameras.new("cam"); cd.lens = lens; cd.clip_start, cd.clip_end = clip; cd.sensor_width = 36
    c = link(bpy.data.objects.new("cam", cd)); S.camera = c; e = link(bpy.data.objects.new("aim", None)); aim1 = aim1 or aim0
    rnd = random.Random(hash(SHOT) % 1000); ph = [rnd.uniform(0, 6.28) for _ in range(12)]; step = 6
    def sway(t, k, amp): return amp * (0.6 * math.sin(t * 0.9 + ph[k]) + 0.3 * math.sin(t * 2.3 + ph[k + 3]) + 0.1 * math.sin(t * 5.1 + ph[k + 6]))
    for f in list(range(1, NF + 1, step)) + [NF]:
        t = (f - 1) / FPS; u = t / END; u = u * u * (3 - 2 * u) if ease else u
        c.location = Vector(p0).lerp(Vector(p1), u) + Vector((sway(t, 0, shake), sway(t, 1, shake * 0.5), sway(t, 2, shake))); c.keyframe_insert("location", frame=f)
        dist = (Vector(aim0) - Vector(p0)).length * 0.012
        e.location = Vector(aim0).lerp(Vector(aim1), u) + Vector((sway(t * 1.3, 3, shake * dist * 8), 0, sway(t * 1.1, 4, shake * dist * 8))); e.keyframe_insert("location", frame=f)
    tk = c.constraints.new("TRACK_TO"); tk.target = e; tk.track_axis = "TRACK_NEGATIVE_Z"; tk.up_axis = "UP_Y"
    cd.dof.use_dof = True; cd.dof.aperture_fstop = fstop
    if focus is None: cd.dof.focus_object = e
    elif isinstance(focus, (int, float)): cd.dof.focus_distance = float(focus)
    else: cd.dof.focus_object = focus
    return c


# ---------------------------------------------------------------- type: a flat layer over the picture
def _overlay():
    """A second scene, 16 x 9 units seen straight on, holding the type. finish() lays it over the picture after the lens effects."""
    global OV
    if OV: return OV
    OV = bpy.data.scenes.new("type"); r = OV.render; r.engine = "CYCLES"; r.resolution_x, r.resolution_y, r.resolution_percentage = RW, RH, 100; r.fps = FPS
    r.film_transparent = True; r.use_persistent_data = True; r.image_settings.file_format = "PNG"; r.image_settings.color_mode = "RGBA"
    try: OV.view_settings.view_transform = "Standard"
    except Exception as e: print("type view:", e)
    OV.frame_start, OV.frame_end = 1, NF; _gpu(OV); c = OV.cycles; c.samples = 12; c.use_adaptive_sampling = False; c.use_denoising = False; c.max_bounces = 0
    c.transparent_max_bounces = 64; c.pixel_filter_type = "BLACKMAN_HARRIS"
    w = bpy.data.worlds.new("typeworld"); OV.world = w; w.use_nodes = True; next(n for n in w.node_tree.nodes if n.type == "BACKGROUND").inputs[1].default_value = 0.0
    cd = bpy.data.cameras.new("typecam"); cd.type = "ORTHO"; cd.ortho_scale = 16.0; co = bpy.data.objects.new("typecam", cd); OV.collection.objects.link(co); co.location = (0, 0, 10); OV.camera = co
    OV["ink"] = {}
    return OV


def _ink(col):
    key = "ink_%.2f_%.2f_%.2f" % tuple(col[:3]); m = bpy.data.materials.get(key)
    return m or _named(emit(key, col, 1.0), key)


def _named(m, name):
    m.name = name; return m


def _font(font):
    if font not in _fonts:
        try: _fonts[font] = bpy.data.fonts.load(FONTS[font])
        except Exception: _fonts[font] = None                              # not on this computer: Blender's own font
    return _fonts[font]


def text(body, x, y, size=0.3, font="med", col=WHITE, ax="LEFT", ay="BOTTOM_BASELINE", space=1.0, a=0.0, check=True):
    """Type on the flat layer. The frame is 16 wide and 9 high with (0, 0) in the middle; keep inside x ±7.4, y ±4.1. size is the cap height, roughly."""
    ov = _overlay(); cu = bpy.data.curves.new("t", "FONT"); cu.body = body; cu.size = size; cu.align_x = ax; cu.align_y = ay; cu.space_character = space
    f = _font(font)
    if f: cu.font = f
    o = bpy.data.objects.new("T_" + body[:18], cu); ov.collection.objects.link(o); o.location = (x, y, 0.002 * (len(TEXTS) % 200)); cu.materials.append(_ink(col)); o["a"] = float(a)
    if check: TEXTS.append(o)
    return o


def rule(x, y, w, h=0.012, col=WHITE, a=0.0):
    """A thin line or bar on the flat layer, from (x, y) to the right and up."""
    ov = _overlay(); me = bpy.data.meshes.new("rule"); bm = bmesh.new(); bmesh.ops.create_grid(bm, x_segments=1, y_segments=1, size=0.5); bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new("rule", me); ov.collection.objects.link(o); o.scale = (w, h, 1); o.location = (x + w / 2, y + h / 2, 0.5 + 0.003 * (len(ov.objects) % 100)); me.materials.append(_ink(col)); o["a"] = float(a); return o


def scrim(t0, t1, a=0.5, dur=0.8):
    """Dim the whole picture under the type between two times (a title over a bright sky needs it)."""
    o = rule(-9, -5, 18, 10, (0, 0, 0, 1)); o.location.z = -1.0; show(o, t0, t1, a, dur); return o


def title(big, small=None, hook=None, t0=0.4, t1=None, y=0.75, size=1.5, dim=0.45):
    """The opening card: the title big across the frame, a subtitle under a thin rule, the hook below. On by half a second in, gone by t1.
    dim darkens the picture under it (0 to leave it alone)."""
    t1 = END if t1 is None else t1; out = []
    if dim: scrim(t0 - 0.3, t1 + 0.3, dim)
    a = text(big.upper(), 0, y, size, "display", ax="CENTER", space=1.08); out.append(a)
    bpy.context.view_layer.update(); OV.view_layers[0].update(); wd = a.dimensions.x
    if wd > 14.2: a.scale = (14.2 / wd,) * 3
    out.append(rule(-1.6, y - 0.42, 3.2, 0.014, SAND))
    if small: out.append(text(small.upper(), 0, y - 1.0, 0.36, "bold", ax="CENTER", space=1.55))
    if hook: out.append(text(hook, 0, y - 2.1, 0.47, "serif", col=SAND, ax="CENTER"))
    for i, o in enumerate(out): show(o, t0 + 0.18 * i, t1 - 0.1 * (len(out) - i), dur=0.8)
    return out


def lower_third(name, sub=None, t0=0.5, t1=None, x=-7.0, y=-3.35, col=SAND):
    """A name plate, lower left: a small accent bar, the name in spaced capitals, a lighter line under it."""
    t1 = END - 0.5 if t1 is None else t1
    out = [rule(x, y - 0.42 if sub else y - 0.06, 0.05, 0.86 if sub else 0.42, col), text(name.upper(), x + 0.24, y, 0.36, "bold", space=1.35)]
    if sub: out.append(text(sub, x + 0.24, y - 0.36, 0.25, "light"))
    for i, o in enumerate(out): show(o, t0 + 0.1 * i, t1, dur=0.5)
    return out


def figure(value, caption, source=None, t0=0.5, t1=None, x=7.0, y=-2.5, ax="RIGHT", col=SAND, size=0.95):
    """A sourced number: the figure large, what it counts under it, and the source small beneath. Only for figures that are in research.md."""
    t1 = END - 0.5 if t1 is None else t1
    out = [text(value, x, y, size, "display", col=col, ax=ax), text(caption, x, y - 0.42, 0.27, "med", ax=ax)]
    if source: out.append(text(source, x, y - 0.74, 0.17, "light", col=(0.72, 0.76, 0.78, 1), ax=ax))
    for i, o in enumerate(out): show(o, t0 + 0.12 * i, t1, dur=0.5)
    return out


def caption(body, t0, t1, x=0, y=-3.5, size=0.3, font="light", ax="CENTER", col=WHITE):
    o = text(body, x, y, size, font, col=col, ax=ax); show(o, t0, t1, dur=0.5); return o


def credit(lines, t0, t1=None, y=-2.9, size=0.22):
    """Small credit lines at the foot of the last shot (models and their licences, where the figures come from)."""
    t1 = END if t1 is None else t1; out = []
    for i, ln in enumerate(lines):
        o = text(ln, 0, y - i * size * 1.75, size, "light", col=(0.8, 0.83, 0.85, 1), ax="CENTER"); K(o, '["a"]', 0, 0.0); fade(o, t0 + 0.15 * i, 1.0, 0.6, 0.0); out.append(o)
    return out


def bar(p0, p1, label, t0, t1, tick=0.6, thick=0.05, size=1.2, col=WHITE, strength=1.6, up=(0, 0, 1), parent=None):
    """A measured line standing in the scene from p0 to p1, with end ticks and a label over its middle: a scale bar. Its length is real, so only
    use it with a figure from research.md, and stand it at the same distance from the camera as the thing it measures."""
    m = emit("bar", col, strength); p0, p1 = Vector(p0), Vector(p1); d = p1 - p0; upv = Vector(up); out = []
    def seg(a, b):
        cu = bpy.data.curves.new("bar", "CURVE"); cu.dimensions = "3D"; sp = cu.splines.new("POLY"); sp.points.add(1); sp.points[0].co = (*a, 1); sp.points[1].co = (*b, 1)
        cu.bevel_depth = thick; cu.bevel_resolution = 2; cu.use_fill_caps = True; o = link(bpy.data.objects.new("bar", cu)); cu.materials.append(m); o["a"] = 0.0; o.visible_shadow = False; out.append(o)
    seg(p0, p1); seg(p0 - upv * tick, p0 + upv * tick); seg(p1 - upv * tick, p1 + upv * tick)
    cu = bpy.data.curves.new("barlabel", "FONT"); cu.body = label; cu.size = size; cu.align_x = "CENTER"; f = _font("bold")
    if f: cu.font = f
    o = link(bpy.data.objects.new("T_" + label, cu)); cu.materials.append(m); o["a"] = 0.0; o.visible_shadow = False; o.location = (p0 + p1) / 2 + upv * (tick + size * 0.35)
    o.rotation_euler = (math.pi / 2, 0, math.atan2(d.y, d.x)); out.append(o); WORLD_TEXTS.append(o)
    for i, x in enumerate(out):
        show(x, t0 + 0.08 * i, t1, dur=0.5)
        if parent: x.parent = parent                                     # p0 and p1 are then in the parent's own space: the bar rides with it
    return out


# ---------------------------------------------------------------- rooms, desks and hard things (added for The Inventions of Alan Turing)
# Indoors there is no sea: the world is nearly black, one key light (a window or a lamp) does the work, and what is not lit is left dark.
# Desk shots put the desk top at z = 0 and the camera 0.4 to 1.2 m from the subject with a long lens: millimetres matter, so bevel every edge.
FONTS.update(hand="/usr/share/fonts/opentype/urw-base35/Z003-MediumItalic.otf", mono="/usr/share/fonts/opentype/urw-base35/NimbusMonoPS-Bold.otf",
             italic=_F + "noto/NotoSerif-Italic.ttf")


def dark(level=0.003, col=(0.55, 0.7, 1.0)):
    """The world for an interior: almost no light of its own (a trace of cool fill so shadows are not pure black)."""
    nt, N, lk = _nodes(S.world); out = N("ShaderNodeOutputWorld"); bg = N("ShaderNodeBackground"); bg.inputs["Color"].default_value = (*col, 1)
    bg.inputs["Strength"].default_value = level; lk(bg.outputs[0], out.inputs["Surface"]); return bg


def pbr(name, col, rough=0.5, metal=0.0, spec=0.5, wear=0.25, bump=0.0, scale=30.0, stretch=(1, 1, 1), emit_col=None, emit_strength=0.0, coat=0.0):
    """A hard surface that is not perfectly clean: the roughness wanders (wear), with an optional fine bump. Shared by name."""
    m = bpy.data.materials.get(name)
    if m: return m
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; N = nt.nodes.new; lk = nt.links.new; b = next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED")
    b.inputs["Base Color"].default_value = (*col[:3], 1); b.inputs["Metallic"].default_value = metal; b.inputs["Specular IOR Level"].default_value = spec; b.inputs["Roughness"].default_value = rough
    if coat: b.inputs["Coat Weight"].default_value = coat; b.inputs["Coat Roughness"].default_value = 0.15
    if emit_col: b.inputs["Emission Color"].default_value = (*emit_col[:3], 1); b.inputs["Emission Strength"].default_value = emit_strength
    if wear or bump:
        tc = N("ShaderNodeTexCoord"); mp = N("ShaderNodeMapping"); mp.inputs["Scale"].default_value = stretch; lk(tc.outputs["Object"], mp.inputs[0])
        nz = N("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = scale; nz.inputs["Detail"].default_value = 5.0; nz.inputs["Roughness"].default_value = 0.6; lk(mp.outputs[0], nz.inputs["Vector"])
        if wear:
            rr = N("ShaderNodeMapRange"); rr.inputs["From Min"].default_value = 0.3; rr.inputs["From Max"].default_value = 0.7
            rr.inputs["To Min"].default_value = max(0.02, rough * (1 - wear)); rr.inputs["To Max"].default_value = min(1.0, rough * (1 + wear) + 0.05 * wear); lk(nz.outputs[0], rr.inputs["Value"]); lk(rr.outputs[0], b.inputs["Roughness"])
        if bump:
            bp = N("ShaderNodeBump"); bp.inputs["Strength"].default_value = bump; bp.inputs["Distance"].default_value = 0.001; lk(nz.outputs[0], bp.inputs["Height"]); lk(bp.outputs[0], b.inputs["Normal"])
    return m


def wood(name, col=(0.20, 0.09, 0.04), dark_col=(0.05, 0.022, 0.01), rough=0.38, grain=1.0, axis=0, coat=0.25):
    """Polished wood with a grain running along one axis (0 = X, 1 = Y, 2 = Z), in object space."""
    m = bpy.data.materials.get(name)
    if m: return m
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; N = nt.nodes.new; lk = nt.links.new; b = next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED")
    tc = N("ShaderNodeTexCoord"); mp = N("ShaderNodeMapping"); sc = [26.0 * grain] * 3; sc[axis] = 1.3 * grain; mp.inputs["Scale"].default_value = sc; lk(tc.outputs["Object"], mp.inputs[0])
    n1 = N("ShaderNodeTexNoise"); n1.inputs["Scale"].default_value = 1.0; n1.inputs["Detail"].default_value = 7.0; n1.inputs["Roughness"].default_value = 0.62; n1.inputs["Distortion"].default_value = 0.6; lk(mp.outputs[0], n1.inputs["Vector"])
    n2 = N("ShaderNodeTexNoise"); n2.inputs["Scale"].default_value = 2.2; n2.inputs["Detail"].default_value = 2.0; lk(tc.outputs["Object"], n2.inputs["Vector"])
    r1 = N("ShaderNodeMapRange"); r1.inputs["From Min"].default_value = 0.30; r1.inputs["From Max"].default_value = 0.72; lk(n1.outputs[0], r1.inputs["Value"])
    mx = N("ShaderNodeMix"); mx.data_type = "RGBA"; mx.inputs[6].default_value = (*dark_col, 1); mx.inputs[7].default_value = (*col, 1); lk(r1.outputs[0], mx.inputs[0])
    m2 = N("ShaderNodeMix"); m2.data_type = "RGBA"; m2.blend_type = "MULTIPLY"; m2.inputs[0].default_value = 0.6; lk(mx.outputs[2], m2.inputs[6]); lk(n2.outputs[0], m2.inputs[7]); lk(m2.outputs[2], b.inputs["Base Color"])
    rr = N("ShaderNodeMapRange"); rr.inputs["To Min"].default_value = rough * 0.75; rr.inputs["To Max"].default_value = min(1, rough * 1.5); lk(n1.outputs[0], rr.inputs["Value"]); lk(rr.outputs[0], b.inputs["Roughness"])
    bp = N("ShaderNodeBump"); bp.inputs["Strength"].default_value = 0.12; bp.inputs["Distance"].default_value = 0.0006; lk(n1.outputs[0], bp.inputs["Height"]); lk(bp.outputs[0], b.inputs["Normal"])
    b.inputs["Coat Weight"].default_value = coat; b.inputs["Coat Roughness"].default_value = 0.2
    return m


def paper(name="paper", col=(0.80, 0.74, 0.60), glow=0.0, rough=0.85):
    """Old paper: a little uneven in tone. glow lets light from behind through (a sheet on a light table)."""
    m = bpy.data.materials.get(name)
    if m: return m
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; N = nt.nodes.new; lk = nt.links.new; b = next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED")
    tc = N("ShaderNodeTexCoord"); nz = N("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 9.0; nz.inputs["Detail"].default_value = 6.0; lk(tc.outputs["Object"], nz.inputs["Vector"])
    r = N("ShaderNodeMapRange"); r.inputs["To Min"].default_value = 0.72; r.inputs["To Max"].default_value = 1.12; lk(nz.outputs[0], r.inputs["Value"])
    mx = N("ShaderNodeMix"); mx.data_type = "RGBA"; mx.blend_type = "MULTIPLY"; mx.inputs[0].default_value = 1.0; mx.inputs[6].default_value = (*col, 1); lk(r.outputs[0], mx.inputs[7]); lk(mx.outputs[2], b.inputs["Base Color"])
    b.inputs["Roughness"].default_value = rough; b.inputs["Specular IOR Level"].default_value = 0.2
    if glow:
        out = next(n for n in nt.nodes if n.type == "OUTPUT_MATERIAL"); tl = N("ShaderNodeBsdfTranslucent"); ms = N("ShaderNodeMixShader"); ms.inputs[0].default_value = glow
        lk(mx.outputs[2], tl.inputs["Color"]); lk(b.outputs[0], ms.inputs[1]); lk(tl.outputs[0], ms.inputs[2]); lk(ms.outputs[0], out.inputs["Surface"])
    return m


def ink(name="ink", col=(0.02, 0.02, 0.03), rough=0.6):
    return bpy.data.materials.get(name) or matte(name, col, rough, 0.2)


def glow(name, col, strength=1.0):
    """A thing that gives light of its own (a lamp window, a valve, a tube face). Its strength can be keyed through the object's 'a'."""
    m = bpy.data.materials.get(name)
    if m: return m
    m = bpy.data.materials.new(name); nt, N, lk = _nodes(m); out = N("ShaderNodeOutputMaterial"); em = N("ShaderNodeEmission"); aa = N("ShaderNodeAttribute"); aa.attribute_type = "OBJECT"; aa.attribute_name = "a"
    mu = N("ShaderNodeMath"); mu.operation = "MULTIPLY"; mu.inputs[1].default_value = strength; lk(aa.outputs["Fac"], mu.inputs[0]); lk(mu.outputs[0], em.inputs["Strength"])
    em.inputs["Color"].default_value = (*col[:3], 1); lk(em.outputs[0], out.inputs["Surface"]); return m


def glass(name="glass", col=(0.9, 0.95, 0.93), rough=0.02):
    m = bpy.data.materials.get(name)
    if m: return m
    m = bpy.data.materials.new(name); nt, N, lk = _nodes(m); out = N("ShaderNodeOutputMaterial"); g = N("ShaderNodeBsdfGlass"); g.inputs["Color"].default_value = (*col, 1); g.inputs["Roughness"].default_value = rough
    tr = N("ShaderNodeBsdfTransparent"); mx = N("ShaderNodeMixShader"); lp = N("ShaderNodeLightPath"); lk(lp.outputs["Is Shadow Ray"], mx.inputs[0]); lk(g.outputs[0], mx.inputs[1]); lk(tr.outputs[0], mx.inputs[2])
    lk(mx.outputs[0], out.inputs["Surface"]); return m


class Build:
    """Many small hard parts in one object: b = Build("name"); b.box(...); b.cyl(...); o = b.done(loc). Every box is bevelled; sizes in metres."""
    def __init__(self, name): self.name = name; self.bm = bmesh.new(); self.mats = []

    def _mi(self, mat):
        if mat not in self.mats: self.mats.append(mat)
        return self.mats.index(mat)

    def _tag(self, verts, mat):
        mi = self._mi(mat); fs = set()
        for v in verts: fs.update(v.link_faces)
        for f in fs: f.material_index = mi
        return fs

    def box(self, size, loc, mat, bevel=0.002, rot=(0, 0, 0)):
        M = Matrix.Translation(loc) @ Matrix.Rotation(math.radians(rot[2]), 4, "Z") @ Matrix.Rotation(math.radians(rot[1]), 4, "Y") @ Matrix.Rotation(math.radians(rot[0]), 4, "X")
        r = bmesh.ops.create_cube(self.bm, size=1.0, matrix=M @ Matrix.Diagonal((*size, 1))); vs = r["verts"]
        if bevel:
            es = list({e for v in vs for e in v.link_edges}); bv = min(bevel, min(size) * 0.45)
            r2 = bmesh.ops.bevel(self.bm, geom=es, offset=bv, segments=2, profile=0.5, affect="EDGES"); vs = r2["verts"] + [v for v in vs if v.is_valid]
        self._tag([v for v in vs if v.is_valid], mat); return self

    def cyl(self, r, depth, loc, mat, axis="Z", r2=None, segs=32, rot=None):
        R = {"Z": Matrix.Identity(4), "X": Matrix.Rotation(math.pi / 2, 4, "Y"), "Y": Matrix.Rotation(-math.pi / 2, 4, "X")}[axis]
        if rot: R = Matrix.Rotation(math.radians(rot[2]), 4, "Z") @ Matrix.Rotation(math.radians(rot[1]), 4, "Y") @ Matrix.Rotation(math.radians(rot[0]), 4, "X") @ R
        r_ = bmesh.ops.create_cone(self.bm, cap_ends=True, segments=segs, radius1=r, radius2=r if r2 is None else r2, depth=depth, matrix=Matrix.Translation(loc) @ R)
        self._tag(r_["verts"], mat); return self

    def lathe(self, profile, loc, mat, segs=40, axis="Z", cap=True):
        """Spin a profile of (radius, height) points around an axis through loc."""
        R = {"Z": Matrix.Identity(4), "X": Matrix.Rotation(math.pi / 2, 4, "Y"), "Y": Matrix.Rotation(-math.pi / 2, 4, "X")}[axis]; M = Matrix.Translation(loc) @ R; rings = []; mi = self._mi(mat)
        for r, z in profile: rings.append([self.bm.verts.new(M @ Vector((max(r, 1e-5) * math.cos(2 * math.pi * k / segs), max(r, 1e-5) * math.sin(2 * math.pi * k / segs), z))) for k in range(segs)])
        for a, b in zip(rings, rings[1:]):
            for k in range(segs): f = self.bm.faces.new((a[k], a[(k + 1) % segs], b[(k + 1) % segs], b[k])); f.material_index = mi
        if cap:
            for ring in (rings[0], rings[-1]):
                try: f = self.bm.faces.new(ring); f.material_index = mi
                except Exception: pass
        return self

    def ball(self, r, loc, mat, scale=(1, 1, 1), sub=2):
        r_ = bmesh.ops.create_icosphere(self.bm, subdivisions=sub, radius=r, matrix=Matrix.Translation(loc) @ Matrix.Diagonal((*scale, 1))); self._tag(r_["verts"], mat); return self

    def quad(self, pts, mat):
        f = self.bm.faces.new([self.bm.verts.new(p) for p in pts]); f.material_index = self._mi(mat); return self

    def done(self, loc=(0, 0, 0), rot=(0, 0, 0), parent=None, sharp=38):
        bm = self.bm; bmesh.ops.recalc_face_normals(bm, faces=bm.faces); lim = math.radians(sharp)
        for e in bm.edges:
            if len(e.link_faces) == 2 and e.calc_face_angle(0) > lim: e.smooth = False
        for f in bm.faces: f.smooth = True
        me = bpy.data.meshes.new(self.name); bm.to_mesh(me); bm.free(); o = link(bpy.data.objects.new(self.name, me)); o["a"] = 1.0
        for m in self.mats: me.materials.append(m)
        try: wn = o.modifiers.new("wn", "WEIGHTED_NORMAL"); wn.keep_sharp = True
        except Exception as e: print("wn:", e)
        o.location = loc; o.rotation_euler = tuple(math.radians(a) for a in rot)
        if parent: o.parent = parent
        return o


def word(body, loc, size=0.01, mat=None, font="mono", rot=(0, 0, 0), ax="CENTER", ay="CENTER", parent=None, space=1.0, line=1.0, name=None):
    """Letters lying on a thing in the scene (a key top, a sheet of paper): real geometry, so they stay sharp however close the lens. Flat on z by default."""
    cu = bpy.data.curves.new("w", "FONT"); cu.body = body; cu.size = size; cu.align_x = ax; cu.align_y = ay; cu.space_character = space; cu.space_line = line; f = _font(font)
    if f: cu.font = f
    o = link(bpy.data.objects.new(name or "W_" + body[:12], cu)); cu.materials.append(mat or ink()); o.location = loc; o.rotation_euler = tuple(math.radians(a) for a in rot); o["a"] = 1.0; o.visible_shadow = False
    if parent: o.parent = parent
    return o


def strokes(paths, width=0.0006, mat=None, loc=(0, 0, 0), parent=None, name="strokes", z=0.0003):
    """Drawn lines lying flat (a blueprint, ruled lines, a scribble): each path a list of (x, y) points; flat ribbons just above the surface."""
    def fn(bm):
        for path in paths:
            for (x0, y0), (x1, y1) in zip(path, path[1:]):
                d = Vector((x1 - x0, y1 - y0, 0)); 
                if d.length < 1e-7: continue
                n = Vector((-d.y, d.x, 0)).normalized() * width / 2; e = d.normalized() * width / 2
                bm.faces.new([bm.verts.new(Vector((x, y, z)) + s) for (x, y), s in (((x0, y0), -n - e), ((x1, y1), -n + e), ((x1, y1), n + e), ((x0, y0), n - e))])
    o = mesh_obj(name, fn, mat or ink(), loc=loc, smooth=False); o.visible_shadow = False
    if parent: o.parent = parent
    return o


def scribble(lines, width, x0=0.0, y0=0.0, pitch=0.008, seed=1, indent=()):
    """Paths that look like lines of handwriting from far enough away: for strokes(). Not readable, and not meant to be."""
    rnd = random.Random(seed); out = []
    for i in range(lines):
        y = y0 - i * pitch; x = x0 + (0.012 if i in indent else 0.0); xe = x0 + width * (rnd.uniform(0.45, 0.8) if rnd.random() < 0.2 else rnd.uniform(0.9, 1.0))
        while x < xe:
            wl = rnd.uniform(0.006, 0.02); n = max(3, int(wl / 0.0016)); out.append([(x + wl * k / n, y + pitch * 0.22 * math.sin(k * rnd.uniform(1.6, 2.6) + i) * rnd.uniform(0.4, 1.0) + (pitch * 0.25 if rnd.random() < 0.12 else 0)) for k in range(n + 1)])
            x += wl + rnd.uniform(0.003, 0.006)
    return out


def sheet(size=(0.21, 0.297), loc=(0, 0, 0), rot=0.0, mat=None, curl=0.0015, name="sheet", thick=0.00012):
    """A sheet of paper lying on z = loc.z, very slightly lifted and curled so it catches the light like paper and not like a decal."""
    w, h = size
    def fn(bm):
        nx, ny = 14, 18; g = [[bm.verts.new(((i / nx - 0.5) * w, (j / ny - 0.5) * h, thick + curl * ((2 * i / nx - 1) ** 2 * 0.6 + (2 * j / ny - 1) ** 4))) for j in range(ny + 1)] for i in range(nx + 1)]
        for i in range(nx):
            for j in range(ny): bm.faces.new((g[i][j], g[i + 1][j], g[i + 1][j + 1], g[i][j + 1]))
    o = mesh_obj(name, fn, mat or paper(), loc=loc); o.rotation_euler = (0, 0, math.radians(rot)); return o


def tex(name, fn, w, h, force=False):
    """A picture made in code and kept in build/doc/tex/: fn(numpy) returns an array (h, w, 4) of floats 0..1, row 0 at the bottom."""
    import numpy as np
    p = os.path.join(BUILD, "tex", name + ".png")
    if force or not os.path.exists(p):
        os.makedirs(os.path.dirname(p), exist_ok=True); a = fn(np).astype("float32"); im = bpy.data.images.new(name, w, h, alpha=True); im.pixels.foreach_set(a.ravel())
        im.filepath_raw = p; im.file_format = "PNG"; im.save(); bpy.data.images.remove(im)
    return bpy.data.images.load(p, check_existing=True)


def room(size=(7.0, 6.0, 3.0), floor_z=0.0, y_back=3.0, wall=None, floor=None, boards=True, ceiling=True, x0=None):
    """A plain dim room around the acting area: floor, back wall at y_back, side walls and a ceiling. The camera side (-Y) is open.
    boards=True gives the back wall the horizontal planking of a wartime hut."""
    w, d, h = size; wall = wall or pbr("wall", (0.30, 0.31, 0.25), rough=0.8, wear=0.2, bump=0.3, scale=6); floor = floor or wood("floorboards", (0.10, 0.065, 0.04), (0.03, 0.02, 0.012), rough=0.6, grain=0.5, axis=1, coat=0.0)
    b = Build("room"); cx = 0.0 if x0 is None else x0
    b.box((w, d, 0.1), (cx, y_back - d / 2, floor_z - 0.05), floor, bevel=0)
    if boards:
        n = int(h / 0.16)
        for i in range(n): b.box((w, 0.03, 0.155), (cx, y_back + 0.015 - 0.002 * (i % 2), floor_z + 0.08 + i * 0.16), wall, bevel=0.004)
    else: b.box((w, 0.1, h), (cx, y_back + 0.05, floor_z + h / 2), wall, bevel=0)
    for sx in (-1, 1): b.box((0.1, d, h), (cx + sx * (w / 2 + 0.05), y_back - d / 2, floor_z + h / 2), wall, bevel=0)
    if ceiling: b.box((w, d, 0.1), (cx, y_back - d / 2, floor_z + h + 0.05), wall, bevel=0)
    return b.done()


def window(loc, aim, power=6.0, panes=(3, 4), size=(1.0, 1.4), col=(1.0, 0.93, 0.82), dist=4.0, soft=1.2, bar=0.035):
    """Daylight through a window that is out of shot: a sun behind a frame only shadow rays meet, so the light falls as a barred patch
    across the scene at aim, and dust() and haze() in its path light up. loc gives the direction the light comes from (seen from aim)."""
    loc, aim = Vector(loc), Vector(aim); d = (loc - aim).normalized(); s = light("window_sun", "SUN", aim + d * 50, aim, power, col, angle=soft)
    g = bpy.data.materials.new("window_frame"); nt, N, lk = _nodes(g); out = N("ShaderNodeOutputMaterial"); tr = N("ShaderNodeBsdfTransparent"); tr.inputs["Color"].default_value = (0, 0, 0, 1); lk(tr.outputs[0], out.inputs["Surface"])
    wd, ht = size; nx, ny = panes
    def fn(bm):
        def q(x0, y0, x1, y1): bm.faces.new([bm.verts.new(p) for p in ((x0, y0, 0), (x1, y0, 0), (x1, y1, 0), (x0, y1, 0))])
        big = 30.0; q(-big, -big, -wd / 2, big); q(wd / 2, -big, big, big); q(-wd / 2, ht / 2, wd / 2, big); q(-wd / 2, -big, wd / 2, -ht / 2)
        for i in range(1, nx): x = -wd / 2 + wd * i / nx; q(x - bar / 2, -ht / 2, x + bar / 2, ht / 2)
        for j in range(1, ny): y = -ht / 2 + ht * j / ny; q(-wd / 2, y - bar / 2, wd / 2, y + bar / 2)
    o = mesh_obj("window_frame", fn, g, loc=aim + d * dist, smooth=False); o.rotation_euler = d.to_track_quat("Z", "Y").to_euler()
    o.visible_camera = o.visible_diffuse = o.visible_glossy = o.visible_transmission = o.visible_volume_scatter = False
    return s


def haze(box, density=0.05, anisotropy=0.5, col=(1, 1, 1)):
    """Air you can see light in: a box of thin smoke. It costs render time: keep the box small and the density low, and prefer dust()."""
    (x0, y0, z0), (x1, y1, z1) = box; m = bpy.data.materials.new("haze"); nt, N, lk = _nodes(m); out = N("ShaderNodeOutputMaterial"); v = N("ShaderNodeVolumeScatter")
    v.inputs["Color"].default_value = (*col, 1); v.inputs["Density"].default_value = density; v.inputs["Anisotropy"].default_value = anisotropy; lk(v.outputs[0], out.inputs["Volume"])
    o = mesh_obj("haze", lambda bm: bmesh.ops.create_cube(bm, size=1.0), m, loc=((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2), smooth=False); o.scale = (x1 - x0, y1 - y0, z1 - z0); o.visible_shadow = False; return o


def dust(box, n=900, size=(0.0004, 0.0012), seed=4, drift=(0.004, 0.0, -0.003), col=(1.0, 0.95, 0.85)):
    """Motes in the air of a room: lit where the key light passes, soft discs near the lens. Sizes are in metres: these are well under 2 mm."""
    o = snow(n=n, box=box, size=size, seed=seed, drift=drift, col=col); m = o.data.materials[0]; nt = m.node_tree; N = nt.nodes.new; lk = nt.links.new
    out = next(x for x in nt.nodes if x.type == "OUTPUT_MATERIAL"); df = N("ShaderNodeBsdfDiffuse"); df.inputs["Color"].default_value = (*col, 1); tr = N("ShaderNodeBsdfTransparent"); ad = N("ShaderNodeAddShader")
    lk(df.outputs[0], ad.inputs[0]); lk(tr.outputs[0], ad.inputs[1]); lk(ad.outputs[0], out.inputs["Surface"]); return o          # a mote adds the light it catches and hides nothing


def desk(size=(1.7, 0.85), top_z=0.0, height=0.76, loc=(0, 0.3), mat=None, legs=True):
    """A period desk whose top surface is at top_z (0 in desk shots), centred on loc (x, y). The grain runs along X."""
    w, d = size; x, y = loc; mat = mat or wood("desk_wood"); b = Build("desk"); b.box((w, d, 0.035), (x, y, top_z - 0.0175), mat, bevel=0.004)
    b.box((w - 0.12, d - 0.12, 0.11), (x, y, top_z - 0.09), mat, bevel=0.002)
    if legs:
        for sx in (-1, 1):
            for sy in (-1, 1): b.box((0.06, 0.06, height - 0.03), (x + sx * (w / 2 - 0.07), y + sy * (d / 2 - 0.07), top_z - 0.03 - (height - 0.03) / 2), mat, bevel=0.003)
    return b.done()


def desk_lamp(loc=(0.5, 0.5, 0.0), aim=(0, 0.2, 0), power=40.0, col=(1.0, 0.78, 0.5), height=0.42, spot=95):
    """A dark enamel desk lamp standing on z = loc.z, shining on aim. Returns (lamp object, light object, bulb object): key the light's data.energy
    and the bulb's 'a' to switch it."""
    x, y, z = loc; en = pbr("lamp_enamel", (0.02, 0.035, 0.03), rough=0.3, wear=0.3); br = pbr("lamp_brass", (0.55, 0.38, 0.14), rough=0.35, metal=1.0)
    b = Build("lamp"); b.lathe([(0.0, 0), (0.085, 0), (0.09, 0.006), (0.08, 0.016), (0.02, 0.028), (0.012, 0.04)], (x, y, z), en)
    b.cyl(0.006, height, (x, y, z + height / 2), br, segs=16)
    head = Vector((x, y, z + height)); d = (Vector(aim) - head).normalized(); q = d.to_track_quat("-Z", "Y").to_matrix().to_4x4()
    prof = [(0.03, 0.10), (0.045, 0.085), (0.075, 0.03), (0.095, 0.0), (0.092, 0.0), (0.072, 0.03), (0.042, 0.083), (0.0, 0.097)]
    sh = Build("lamp_shade"); sh.lathe(prof, (0, 0, 0), en, cap=False); so = sh.done(); so.matrix_world = Matrix.Translation(head + d * 0.04) @ q
    bulb = mesh_obj("bulb", lambda bm: bmesh.ops.create_icosphere(bm, subdivisions=2, radius=0.022), glow("bulb_glow", col, 60.0), loc=head + d * 0.085); bulb.visible_shadow = False
    lo = light("lamp_light", "SPOT", head + d * 0.10, aim, power, col, size=0.03, spot=spot)
    return b.done(), lo, bulb, so


def books(loc=(0, 0, 0), n=4, seed=1, rot=0.0):
    """A small stack of cloth-bound books lying flat, the top ones a little askew."""
    rnd = random.Random(seed); z = loc[2]; cols = [(0.12, 0.03, 0.03), (0.03, 0.07, 0.05), (0.035, 0.04, 0.09), (0.10, 0.07, 0.03), (0.03, 0.03, 0.03)]; b = Build("books"); pg = paper("pages", (0.72, 0.66, 0.52))
    for i in range(n):
        w = rnd.uniform(0.15, 0.19); d = rnd.uniform(0.22, 0.26); t = rnd.uniform(0.022, 0.045); a = rot + rnd.uniform(-9, 9); c = pbr("cloth%d" % ((seed + i) % 5), cols[(seed + i) % 5], rough=0.75, wear=0.15, bump=0.5, scale=400)
        cx, cy = loc[0] + rnd.uniform(-0.008, 0.008), loc[1] + rnd.uniform(-0.008, 0.008)
        b.box((w, d, t), (cx, cy, z + t / 2), c, bevel=0.0025, rot=(0, 0, a)); ca, sa = math.cos(math.radians(a)), math.sin(math.radians(a))
        b.box((w - 0.004, d - 0.012, t - 0.006), (cx + 0.004 * ca, cy + 0.004 * sa, z + t / 2), pg, bevel=0.0005, rot=(0, 0, a)); z += t
    return b.done()


def pencil(loc, rot=20.0, col=(0.55, 0.08, 0.05)):
    b = Build("pencil"); b.cyl(0.0036, 0.16, (0, 0, 0.0036), pbr("pencil_paint", col, rough=0.35), axis="X", segs=6); b.cyl(0.0036, 0.016, (0.088, 0, 0.0036), wood("pencil_wood", (0.6, 0.42, 0.25), (0.5, 0.33, 0.2), coat=0), axis="X", r2=0.0008, segs=6)
    b.cyl(0.0009, 0.004, (0.097, 0, 0.0036), ink(), axis="X", r2=0.0002, segs=6); return b.done(loc, (0, 0, rot))


# ---------------------------------------------------------------- finish, check, run
def finish():
    """In the compositor: soft bloom on what is bright, a trace of colour fringe, a vignette, fine grain that changes every frame, then the type layer on top."""
    S.view_settings.exposure = LOOK["exposure"]
    try:
        t = bpy.data.node_groups.new("finish", "CompositorNodeTree"); N = t.nodes.new; lk = t.links.new
        t.interface.new_socket(name="Image", in_out="OUTPUT", socket_type="NodeSocketColor")
        rl = N("CompositorNodeRLayers"); rl.scene = S; out = N("NodeGroupOutput"); img = rl.outputs["Image"]
        if LOOK["bloom"]:
            gl = N("CompositorNodeGlare"); gl.inputs["Type"].default_value = "Bloom"; gl.inputs["Threshold"].default_value = 1.2; gl.inputs["Strength"].default_value = LOOK["bloom"]; gl.inputs["Size"].default_value = 0.6
            lk(img, gl.inputs["Image"]); img = gl.outputs["Image"]
        if LOOK["fringe"]:
            ld = N("CompositorNodeLensdist"); ld.inputs["Dispersion"].default_value = LOOK["fringe"]; ld.inputs["Distortion"].default_value = 0.0; lk(img, ld.inputs["Image"]); img = ld.outputs["Image"]
        if LOOK["saturation"] != 1.0:
            hs = N("CompositorNodeHueSat"); hs.inputs["Saturation"].default_value = LOOK["saturation"]; lk(img, hs.inputs["Image"]); img = hs.outputs["Image"]
        co = N("CompositorNodeImageCoordinates"); lk(rl.outputs["Image"], co.inputs[0])
        if LOOK["vignette"]:
            sub = N("ShaderNodeVectorMath"); sub.operation = "SUBTRACT"; sub.inputs[1].default_value = (0.5, 0.5, 0); ln = N("ShaderNodeVectorMath"); ln.operation = "LENGTH"
            mr = N("ShaderNodeMapRange"); mr.interpolation_type = "SMOOTHSTEP"; mr.inputs["From Min"].default_value = 0.30; mr.inputs["From Max"].default_value = 0.85; mr.inputs["To Max"].default_value = LOOK["vignette"]
            mx = N("ShaderNodeMix"); mx.data_type = "RGBA"; mx.inputs[7].default_value = (0, 0, 0, 1)
            lk(co.outputs["Normalized"], sub.inputs[0]); lk(sub.outputs[0], ln.inputs[0]); lk(ln.outputs["Value"], mr.inputs["Value"]); lk(mr.outputs[0], mx.inputs[0]); lk(img, mx.inputs[6]); img = mx.outputs[2]
        if LOOK["grain"]:
            wn = N("ShaderNodeTexWhiteNoise"); wn.noise_dimensions = "4D"; st = N("CompositorNodeSceneTime"); lk(co.outputs["Pixel"], wn.inputs["Vector"]); lk(st.outputs["Frame"], wn.inputs["W"])
            g1 = N("ShaderNodeMapRange"); g1.inputs["To Min"].default_value = 1.0 - LOOK["grain"]; g1.inputs["To Max"].default_value = 1.0 + LOOK["grain"]; lk(wn.outputs["Value"], g1.inputs["Value"])
            gm = N("ShaderNodeMix"); gm.data_type = "RGBA"; gm.blend_type = "MULTIPLY"; gm.inputs[0].default_value = 1.0; lk(img, gm.inputs[6]); lk(g1.outputs[0], gm.inputs[7]); img = gm.outputs[2]
        if OV:
            # the type layer is rendered to a picture only when it changes (see _type_layer): a second scene in the compositor costs a second a frame
            tl = N("CompositorNodeImage"); tl.image = bpy.data.images.new("type_layer", RW, RH, alpha=True); tl.image.generated_color = (0, 0, 0, 0); _ov["node"] = tl
            bl = N("CompositorNodeBlur"); bl.inputs["Size"].default_value = (RH / 70.0, RH / 70.0); lk(tl.outputs["Alpha"], bl.inputs["Image"])        # a soft shade behind the type so it reads on bright water
            sh = N("ShaderNodeMath"); sh.operation = "MULTIPLY"; sh.inputs[1].default_value = 0.4; lk(bl.outputs[0], sh.inputs[0])
            dk = N("ShaderNodeMix"); dk.data_type = "RGBA"; dk.inputs[7].default_value = (0, 0, 0, 1); lk(sh.outputs[0], dk.inputs[0]); lk(img, dk.inputs[6])
            br = N("ShaderNodeMix"); br.data_type = "RGBA"; br.blend_type = "MULTIPLY"; br.inputs[0].default_value = 1.0; br.inputs[7].default_value = (LOOK["type"],) * 3 + (1,); lk(tl.outputs["Image"], br.inputs[6])
            sa = N("CompositorNodeSetAlpha"); lk(br.outputs[2], sa.inputs["Image"]); lk(tl.outputs["Alpha"], sa.inputs["Alpha"])
            try: sa.inputs["Type"].default_value = "Replace Alpha"
            except Exception as e: print("set alpha:", e)
            ao = N("CompositorNodeAlphaOver"); lk(dk.outputs[2], ao.inputs["Background"]); lk(sa.outputs["Image"], ao.inputs["Foreground"]); img = ao.outputs["Image"]
        lk(img, out.inputs[0]); S.compositing_node_group = t
    except Exception as e:
        print("FINISH FAILED:", repr(e))


def in_frame():
    """Every piece of type that is showing must be inside the frame at the start, the middle and the end of the shot, and wherever it shows."""
    bad = []; seen = set()
    for f in sorted({1, NF // 8, NF // 4, 3 * NF // 8, NF // 2, 5 * NF // 8, 3 * NF // 4, 7 * NF // 8, NF}):
        S.frame_set(f)
        if OV: OV.frame_set(f)
        dgs = {S.name: bpy.context.evaluated_depsgraph_get()}
        if OV: dgs[OV.name] = OV.view_layers[0].depsgraph; dgs[OV.name].update()
        for o, sc in [(o, OV) for o in TEXTS] + [(o, S) for o in WORLD_TEXTS]:
            e = o.evaluated_get(dgs[sc.name])                       # the animated values live on the evaluated copy
            if e["a"] < 0.06: continue
            seen.add(o.name)
            for c in o.bound_box:
                x, y, z = world_to_camera_view(sc, sc.camera.evaluated_get(dgs[sc.name]), e.matrix_world @ Vector(c))
                if not (0.03 < x < 0.97 and 0.04 < y < 0.96 and z > 0): bad.append((o.name, f, round(x, 2), round(y, 2))); break
    print("IN FRAME:", bad or f"all type inside the frame ({len(seen)} pieces seen showing, of {len(TEXTS) + len(WORLD_TEXTS)})")


_ov = {"sig": None, "node": None}


def _type_layer(f):
    """Render the type scene to build/doc/type/<shot>.png when what it shows has changed since the last frame, and hand it to the compositor."""
    if not OV or not _ov["node"]: return
    OV.frame_set(f); dg = OV.view_layers[0].depsgraph; dg.update()
    sig = tuple(round(o.evaluated_get(dg)["a"], 3) for o in OV.objects if "a" in o.keys())
    if sig == _ov["sig"]: return
    _ov["sig"] = sig; p = os.path.join(BUILD, "type", f"{SHOT}_{RH}_{MODE}.png"); os.makedirs(os.path.dirname(p), exist_ok=True)
    OV.render.filepath = p; bpy.ops.render.render(write_still=True, scene=OV.name)
    img = _ov["node"].image
    if img.source != "FILE": img = bpy.data.images.load(p); img.alpha_mode = "STRAIGHT"; _ov["node"].image = img
    else: img.reload()


def _render(path):
    _type_layer(S.frame_current); S.render.filepath = path; t = time.time(); bpy.ops.render.render(write_still=True, scene=S.name); return time.time() - t


def run(g, samples=24, blur=False):
    """Build the shot named on the command line from the function shot_<id> in g (pass globals()), check the type, then render what was asked for."""
    setup(int(os.environ.get("DOC_SAMPLES", samples)), blur); g["shot_" + os.environ.get("DOC_FN", SHOT)]()
    finish(); in_frame(); os.makedirs(OUT, exist_ok=True)
    if bpy.context.window: bpy.context.window.scene = S
    if MODE == "still":
        os.makedirs(os.path.join(BUILD, "blend"), exist_ok=True); bpy.ops.wm.save_as_mainfile(filepath=os.path.join(BUILD, "blend", SHOT + ".blend"))
        for sec in ([float(x) for x in REST] or [END / 2]):
            S.frame_set(int(round(fr(sec)))); p = os.path.join(OUT, f"{SHOT}_{sec:05.2f}.png"); dt = _render(p); print(f"STILL {p}  ({dt:.1f} s)")
    elif MODE == "time":
        n = int(REST[0]) if REST else 4; f0 = max(1, NF // 2 - n // 2); ts = []
        for f in range(f0, f0 + n): S.frame_set(f); ts.append(_render(os.path.join(OUT, f"t_{f:04d}.png")))
        spf = sum(ts[1:]) / max(1, len(ts) - 1); json.dump({"spf": round(spf, 3), "all": [round(x, 2) for x in ts], "size": [RW, RH]}, open(os.path.join(OUT, "time.json"), "w"))
        print("TIME", SHOT, [round(x, 2) for x in ts], "->", round(spf, 2), "s per frame")
    else:
        for f in range(1, NF + 1):
            p = os.path.join(OUT, f"f_{f:04d}.png")
            if os.path.exists(p): continue
            S.frame_set(f); _render(p)
