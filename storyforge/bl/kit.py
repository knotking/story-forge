"""Blender-side building blocks: materials, primitive geometry, keyframing, cameras, sound and output.

Everything here runs inside Blender. Call `use(scene)` first; objects are then created in that scene.
Times are in seconds; `F(sec)` converts to a frame number.
"""
import bpy, bmesh, math, os, random
from mathutils import Vector, Matrix, Euler


class _State:
    scene = None
    fps = 24


_st = _State()


def use(scene, fps=24):
    """Make `scene` the target for everything built afterwards."""
    _st.scene = scene; _st.fps = fps; scene.render.fps = fps
    return scene


def link(o):
    _st.scene.collection.objects.link(o)
    return o


def get(name):
    """Find an object of the current scene by name, ignoring Blender's .001 suffixes."""
    objs = _st.scene.collection.all_objects
    if name in objs:
        return objs[name]
    for o in objs:
        if o.name.rsplit(".", 1)[0] == name:
            return o
    raise KeyError(name)


def F(sec):
    return int(round(sec * _st.fps)) + 1


def rgb(color):
    """Accept "#rrggbb" (as picked on screen) or an (r, g, b) tuple; return linear RGB for Blender."""
    if not isinstance(color, str):
        return tuple(color)
    h = color.lstrip("#"); out = []
    for i in (0, 2, 4):
        c = int(h[i:i + 2], 16) / 255.0
        out.append(c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4)
    return tuple(out)


def mat_get(name):
    return bpy.data.materials["CS_" + name]


def mat(name, color, metal=0.0, rough=0.5, emit=0.0, alpha=1.0):
    """Create (or reset) a simple material. Re-running keeps existing references valid."""
    m = bpy.data.materials.get("CS_" + name) or bpy.data.materials.new("CS_" + name)
    m.use_nodes = True; nt = m.node_tree; nt.nodes.clear()
    b = nt.nodes.new("ShaderNodeBsdfPrincipled"); out = nt.nodes.new("ShaderNodeOutputMaterial")
    nt.links.new(b.outputs["BSDF"], out.inputs["Surface"])
    color = rgb(color)
    b.inputs["Base Color"].default_value = (*color, 1)
    b.inputs["Metallic"].default_value = metal; b.inputs["Roughness"].default_value = rough
    if emit:
        b.inputs["Emission Color"].default_value = (*color, 1); b.inputs["Emission Strength"].default_value = emit
    if alpha < 1:
        b.inputs["Alpha"].default_value = alpha
        try: m.surface_render_method = 'BLENDED'
        except Exception: pass
    return m


def bsdf(m):
    return next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED")


def tex_mat(name, node_type, setup, rough=0.6):
    m = mat(name, (1, 1, 1), 0, rough); nt = m.node_tree
    t = nt.nodes.new(node_type); setup(t)
    tc = nt.nodes.new("ShaderNodeTexCoord"); nt.links.new(tc.outputs["Object"], t.inputs["Vector"])
    nt.links.new(t.outputs["Color"], bsdf(m).inputs["Base Color"])
    return m


def wood_mat(name, c1, c2):
    m = mat(name, (1, 1, 1), 0, 0.45); nt = m.node_tree
    w = nt.nodes.new("ShaderNodeTexWave"); w.inputs["Scale"].default_value = 2.5; w.inputs["Distortion"].default_value = 6.0
    w.inputs["Detail"].default_value = 3.0
    r = nt.nodes.new("ShaderNodeValToRGB"); r.color_ramp.elements[0].color = (*c1, 1); r.color_ramp.elements[1].color = (*c2, 1)
    tc = nt.nodes.new("ShaderNodeTexCoord"); nt.links.new(tc.outputs["Object"], w.inputs["Vector"])
    nt.links.new(w.outputs["Fac"], r.inputs["Fac"]); nt.links.new(r.outputs["Color"], bsdf(m).inputs["Base Color"])
    return m


def obj(name, bm, mats, smooth=False, parent=None):
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    for m in (mats if isinstance(mats, (list, tuple)) else [mats]):
        me.materials.append(m)
    if smooth: me.shade_smooth()
    o = bpy.data.objects.new(name, me); link(o)
    if parent: o.parent = parent
    return o


def add_box(bm, x, y, z, mi=0):
    M = Matrix.Translation(((x[0] + x[1]) / 2, (y[0] + y[1]) / 2, (z[0] + z[1]) / 2)) @ \
        Matrix.Diagonal((x[1] - x[0], y[1] - y[0], z[1] - z[0], 1))
    r = bmesh.ops.create_cube(bm, size=1, matrix=M)
    for f in {f for v in r['verts'] for f in v.link_faces}: f.material_index = mi


def box(name, x, y, z, m, parent=None):
    bm = bmesh.new(); add_box(bm, x, y, z); return obj(name, bm, m, parent=parent)


def add_cyl(bm, loc, r1, depth, r2=None, seg=32, rot=None, mi=0):
    M = Matrix.Translation(loc)
    if rot is not None: M = M @ rot.to_matrix().to_4x4()
    r = bmesh.ops.create_cone(bm, cap_ends=True, segments=seg, radius1=r1, radius2=r1 if r2 is None else r2, depth=depth, matrix=M)
    for f in {f for v in r['verts'] for f in v.link_faces}: f.material_index = mi; f.smooth = True


def add_ball(bm, loc, radii, mi=0, seg=12):
    r = bmesh.ops.create_uvsphere(bm, u_segments=seg, v_segments=max(6, seg * 2 // 3), radius=1,
                                  matrix=Matrix.Translation(loc) @ Matrix.Diagonal((*radii, 1)))
    for f in {f for v in r['verts'] for f in v.link_faces}: f.material_index = mi; f.smooth = True


def empty(name, loc=(0, 0, 0), parent=None):
    e = bpy.data.objects.new(name, None); link(e); e.location = loc; e.empty_display_size = 0.3
    if parent: e.parent = parent
    return e


def fcurves(o):
    a = o.animation_data.action
    try:
        return list(a.fcurves)
    except Exception:
        out = []
        for l in a.layers:
            for s in l.strips:
                for cb in s.channelbags: out += list(cb.fcurves)
        return out


def rbox(bm, x, y, z, mi=0, bevel=0.05):
    tmp = bmesh.new(); add_box(tmp, x, y, z, mi)
    bmesh.ops.bevel(tmp, geom=tmp.edges[:], offset=bevel, segments=3, affect='EDGES')
    for f in tmp.faces: f.smooth = True
    me = bpy.data.meshes.new("_t"); tmp.to_mesh(me); tmp.free(); bm.from_mesh(me); bpy.data.meshes.remove(me)


def loc(o, sec, v):
    o.location = v; o.keyframe_insert("location", frame=F(sec))


def rot(o, sec, deg, axis=2):
    o.rotation_euler[axis] = math.radians(deg); o.keyframe_insert("rotation_euler", index=axis, frame=F(sec))


def scl(o, sec, s):
    o.scale = (s, s, s) if isinstance(s, (int, float)) else s; o.keyframe_insert("scale", frame=F(sec))


def wiggle(o, t0, t1, amp, period, axis=2, base=0.0, prop="rot"):
    k = 0; tt = t0
    while tt < t1:
        v = base + (amp if k % 2 == 0 else -amp) * (0 if k == 0 else 1)
        if prop == "rot": rot(o, tt, v, axis)
        else:
            p = list(o.location); p[axis] = base + (amp if k % 2 else 0); loc(o, tt, p)
        tt += period / 2; k += 1
    if prop == "rot": rot(o, t1, base, axis)
    else:
        p = list(o.location); p[axis] = base; loc(o, t1, p)


def keyval(socket_or_data, prop, sec, value):
    setattr(socket_or_data, prop, value); socket_or_data.keyframe_insert(prop, frame=F(sec))


def spin_forever(o, end_sec, deg_per_sec=72, axis=2):
    """Constant-speed rotation from the first frame to `end_sec`."""
    o.animation_data_clear()
    o.rotation_euler[axis] = 0; o.keyframe_insert("rotation_euler", index=axis, frame=1)
    o.rotation_euler[axis] = math.radians(deg_per_sec * end_sec); o.keyframe_insert("rotation_euler", index=axis, frame=F(end_sec))
    for fc in fcurves(o):
        for kp in fc.keyframe_points: kp.interpolation = 'LINEAR'


def camera(name, lens, start, cam_keys, target_keys):
    """A camera that always looks at its own target. `start` is the second this shot begins (a cut).

    cam_keys / target_keys: [(second, (x, y, z)), ...] positions to move through.
    """
    scene = _st.scene
    tg = empty(name + "_Target"); cd = bpy.data.cameras.new(name); cd.lens = lens
    c = link(bpy.data.objects.new(name, cd))
    tr = c.constraints.new('TRACK_TO'); tr.target = tg; tr.track_axis = 'TRACK_NEGATIVE_Z'; tr.up_axis = 'UP_Y'
    for sec, p in cam_keys: loc(c, sec, p)
    for sec, p in target_keys: loc(tg, sec, p)
    mk = scene.timeline_markers.new(name, frame=F(start)); mk.camera = c
    if scene.camera is None or F(start) <= 1: scene.camera = c
    return c


class Place:
    """A library scene built into a film (see Story.library_scene): the set's handles and the Actors standing in it."""

    def __init__(self, name, about, set_, time, handles):
        self.name = name; self.about = about; self.set = set_; self.time = time; self.handles = handles; self.actors = {}


class Story:
    """Timing for a narrated story: when each voice line starts and how long it lasts."""

    def __init__(self, scene, cfg, manifest, story_dir):
        self.scene = scene; self.cfg = cfg; self.dir = story_dir; self.lines = manifest
        from ..timing import timeline, at
        self.fps = cfg.get("fps", 24); self.mix = {}; self._at = at; self.actors = []
        self.T, self.D, self.END = timeline(manifest, cfg)

    def at(self, expr):
        """Seconds for a time expression such as "n3+1.2", "n3.end" or "end-2"."""
        return self._at(expr, self.T, self.D, self.END)

    def F(self, sec):
        return F(sec)

    def cast(self, cast_id):
        """Build the character described under "cast" in story.json and return it as an Actor (see acting.py):
        an object you direct with walk_to, say, wave, look_at, express and so on."""
        from . import cast
        spec = self.cfg.get("cast", {}).get(cast_id)
        if spec is None:
            raise KeyError(f"no character {cast_id!r} under \"cast\" in story.json")
        path = spec.get("path")
        if path and not os.path.isabs(path):               # a model or picture file: kept in the story's folder, or in the shared library (a path from the repo's top)
            repo = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
            path = next((p for p in (os.path.join(self.dir, path), os.path.join(repo, path)) if os.path.exists(p)), path)
        a = cast.make(spec["kind"], spec.get("name") or cast_id.title(), look=spec.get("look"), scale=spec.get("scale", 1.0),
                      **({"path": path, "height": spec.get("height")} if spec["kind"] in ("file", "picture") else {}))
        a.story = self; self.actors.append(a); a.root["sf_cast"] = cast_id
        dx, dy = (self.cfg.get("placements", {}).get(cast_id) or (0, 0))[:2]      # moved by hand in the studio: shifts the whole path
        if dx or dy:
            holder = empty(a.root.name + "_Place"); holder.location = (dx, dy, 0); a.root.parent = holder
        return a

    def library_scene(self, scene_id):
        """Start from a scene of the scene library that was brought into this story (`storyforge scene use <id> <story>`, listed under
        "scenes" in story.json): build its set with its time of day and stand its characters at their spots. Returns a Place:
        `.handles` is what the set's build() returns, `.actors` holds each character's Actor by cast id (already placed, at second 0),
        `.name`, `.about`, `.set` and `.time` say what it is. Direct the actors from there."""
        import importlib
        from .. import scenefiles
        spec = self.cfg.get("scenes", {}).get(scene_id)
        if spec is None:
            raise KeyError(f"no scene {scene_id!r} under \"scenes\" in story.json (bring it in with: storyforge scene use {scene_id} <story>)")
        info = scenefiles.SETS.get(spec.get("set"))
        if info is None:
            raise ValueError(f"scene {scene_id!r} is built on an unknown set {spec.get('set')!r}")
        mod = importlib.import_module("storyforge.bl.sets." + spec["set"])
        handles = mod.build(self.scene, **({"time": spec.get("time") or "day"} if len(info["times"]) > 1 else {}))
        place = Place(spec.get("name") or scene_id, spec.get("about") or "", spec["set"], spec.get("time") or info["times"][0], handles)
        for c in spec.get("characters") or []:
            place.actors[c["cast"]] = self.cast(c["cast"]).place(0, tuple(c["at"][:2]), facing=c.get("facing") or 0)
        return place

    def actor(self, cast_id):
        """Older form of cast(): returns the raw parts - (root, head, arms) for a robot, (root, arms) for a baker, else root."""
        a = self.cast(cast_id)
        return (a.root, a.head, a.arms) if a.kind == "robot" else (a.root, a.arms) if a.kind == "baker" else a.root


def finish(story, video_path):
    """Add the voice track and set frame range and MP4 output. Call after the scene script has run."""
    scene = story.scene
    if scene.sequence_editor: scene.sequence_editor_clear()
    se = scene.sequence_editor_create()
    strips = se.strips if hasattr(se, "strips") else se.sequences
    volumes = story.cfg.get("volume", {})
    for i, m in enumerate(story.lines):
        s = strips.new_sound(name=m["id"], filepath=m["file"], channel=1 + (i % 2), frame_start=F(story.T[m["id"]]))
        s.volume = volumes.get(m["voice"], 1.6)
    music = story.mix.get("music")
    if music:
        s = strips.new_sound(name="music", filepath=music["file"], channel=3, frame_start=1); s.volume = music["volume"]
    for k, fx in enumerate(story.mix.get("sfx", [])):
        s = strips.new_sound(name="sfx_" + fx["name"], filepath=fx["file"], channel=4 + (k % 2), frame_start=F(fx["at"]))
        s.volume = fx["volume"]
    scene.frame_start = 1; scene.frame_end = F(story.END)
    r = scene.render; w, h = story.cfg.get("resolution", [1920, 1080])
    r.resolution_x = w; r.resolution_y = h; r.resolution_percentage = 100
    try: scene.eevee.taa_render_samples = story.cfg.get("samples", 32)
    except Exception: pass
    try: scene.eevee.shadow_pool_size = '1024'          # more shadow memory than the default, for busy sets
    except Exception: pass
    for a in story.actors: a.finalize(story.END)
    if story.cfg.get("subtitles"): add_subtitles(story)
    video_output(scene, video_path)
    if scene.camera is None:
        scene.camera = next((o for o in scene.collection.all_objects if o.type == 'CAMERA'), None)
    scene.frame_set(1)


def add_subtitles(story, max_chars=None):
    """Burn the spoken lines into the picture: text fixed to the bottom of whichever camera is live.

    Safe to call again after the picture shape changes; it removes and re-lays the subtitles."""
    scene = story.scene; r = scene.render; portrait = r.resolution_y > r.resolution_x
    for o in [o for o in scene.collection.all_objects if o.name.startswith("Sub_")]: bpy.data.objects.remove(o, do_unlink=True)
    max_chars = max_chars or (22 if portrait else 44)
    marks = sorted(((m.frame, m.camera) for m in scene.timeline_markers if m.camera), key=lambda x: x[0]) or [(1, scene.camera)]
    white = mat("Subtitle_Text", (1, 1, 1), 0, 1, 1.6); dark = mat("Subtitle_Box", (0, 0, 0), 0, 1, 0, 0.6); k = 0
    for line in story.lines:
        chunks = []; cur = ""
        for w in line["text"].split():
            if cur and len(cur) + 1 + len(w) > max_chars: chunks.append(cur); cur = w
            else: cur = (cur + " " + w).strip()
        chunks.append(cur); total = sum(len(c) for c in chunks) or 1; t = story.T[line["id"]]
        for c in chunks:
            d = story.D[line["id"]] * len(c) / total; f0, f1 = F(t), F(t + d) + 1; t += d
            for i, (mf, cam) in enumerate(marks):
                a = max(f0, mf if i else 1); b = min(f1, marks[i + 1][0] if i + 1 < len(marks) else scene.frame_end + 1)
                if a >= b or cam is None: continue
                dist = 0.6; cd = cam.data
                if portrait: h = cd.sensor_width / cd.lens * dist; w_ = h * r.resolution_x / r.resolution_y
                else: w_ = cd.sensor_width / cd.lens * dist; h = w_ * r.resolution_y / r.resolution_x
                size = w_ * (0.058 if portrait else 0.03)
                cu = bpy.data.curves.new("Sub", 'FONT'); cu.body = c; cu.align_x = 'CENTER'; cu.align_y = 'CENTER'; cu.size = size; cu.materials.append(white)
                txt = link(bpy.data.objects.new(f"Sub_{k:03d}", cu)); txt.parent = cam; txt.location = (0, -h * 0.37, -dist)
                bm = bmesh.new(); add_box(bm, (-len(c) * size * 0.29 - size * 0.5, len(c) * size * 0.29 + size * 0.5), (-size * 0.85, size * 0.85), (-0.0005, 0))
                box_ = obj(f"Sub_{k:03d}_Box", bm, dark, parent=cam); box_.location = (0, -h * 0.37, -dist - 0.002); k += 1
                for o in (txt, box_):
                    try: o.visible_shadow = False
                    except Exception: pass
                    for frame, hidden in ((max(1, a - 1), a > 1), (a, False), (b, True)):
                        o.hide_render = hidden; o.hide_viewport = hidden
                        o.keyframe_insert("hide_render", frame=frame); o.keyframe_insert("hide_viewport", frame=frame)
    return k


def video_output(scene, path):
    r = scene.render
    try: r.image_settings.media_type = 'VIDEO'
    except Exception: pass
    r.image_settings.file_format = 'FFMPEG'
    r.ffmpeg.format = 'MPEG4'; r.ffmpeg.codec = 'H264'; r.ffmpeg.constant_rate_factor = 'HIGH'
    r.ffmpeg.audio_codec = 'AAC'; r.ffmpeg.audio_bitrate = 192
    r.filepath = path


def still_output(scene, path):
    r = scene.render
    try: r.image_settings.media_type = 'IMAGE'
    except Exception: pass
    r.image_settings.file_format = 'PNG'
    r.filepath = path
