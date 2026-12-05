"""Entry point executed inside Blender.

Headless:   blender -b --python storyforge/bl/run.py -- build  <story_dir>
            blender -b <story>.blend --python storyforge/bl/run.py -- stills <story_dir> 1,120,240
Live (e.g. through the Blender MCP add-on):
            import sys; sys.path.insert(0, "<repo>"); from storyforge.bl import run; run.build_story("<story_dir>")
"""
import bpy, sys, os, json, importlib, importlib.util

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
if REPO not in sys.path:
    sys.path.insert(0, REPO)


def _reload():
    for name in sorted(n for n in sys.modules if n == "storyforge" or n.startswith("storyforge.")):
        if not name.endswith(".run"):
            del sys.modules[name]


def paths(story_dir):
    story_dir = os.path.abspath(story_dir); name = os.path.basename(story_dir.rstrip("/"))
    build = os.path.join(story_dir, "build")
    return dict(dir=story_dir, name=name, build=build, cfg=os.path.join(story_dir, "story.json"),
                manifest=os.path.join(build, "audio", "manifest.json"), scene=os.path.join(story_dir, "scene.py"),
                blend=os.path.join(build, name + ".blend"), video=os.path.join(build, name + ".mp4"),
                stills=os.path.join(build, "stills"), draft=os.path.join(build, name + "_draft.mp4"))


def build_story(story_dir, fresh_file=False):
    """Build the story as a scene. In a live session this adds (or replaces) a scene named after the story."""
    _reload()
    from storyforge.bl import kit
    p = paths(story_dir); cfg = json.load(open(p["cfg"]))
    manifest = json.load(open(p["manifest"])) if os.path.exists(p["manifest"]) else []
    if fresh_file:
        bpy.ops.wm.read_factory_settings(use_empty=True)
    old = bpy.data.scenes.get(p["name"])
    if old:
        for o in list(old.collection.all_objects): bpy.data.objects.remove(o, do_unlink=True)
        for mk in list(old.timeline_markers): old.timeline_markers.remove(mk)
        scene = old
    else:
        scene = bpy.data.scenes.new(p["name"])
    if fresh_file:
        for s in list(bpy.data.scenes):
            if s != scene: bpy.data.scenes.remove(s)
    scene.camera = None
    try: scene.render.engine = cfg.get("engine", "BLENDER_EEVEE")
    except TypeError as e: print("engine not set:", e)
    kit.use(scene, cfg.get("fps", 24))
    story = kit.Story(scene, cfg, manifest, p["dir"])
    mix = os.path.join(p["build"], "audio", "mix.json")
    if os.path.exists(mix): story.mix = json.load(open(mix))
    if bpy.context.window: bpy.context.window.scene = scene
    spec = importlib.util.spec_from_file_location("story_scene", p["scene"]); mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod); mod.build(story)
    for a in story.actors: a.root["sf_actor"] = a.root.name          # lets previs colour each character as a stand-in
    kit.finish(story, p["video"])
    if cfg.get("style") == "clay":                                   # the stop-motion clay look, over everything the scene script made
        from storyforge.bl import clay
        clay.apply(scene, cfg)
    print(f"[storyforge] built '{p['name']}': {scene.frame_end} frames, {story.END:.1f}s, {len(scene.collection.all_objects)} objects")
    return story


def apply_shape(scene, shape):
    """Reframe the film for another aspect ratio: new pixel size, and wider lenses so the action still fits."""
    from storyforge.share import SHAPES
    sh = SHAPES[shape]; scene.render.resolution_x, scene.render.resolution_y = sh["resolution"]
    for o in scene.collection.all_objects:
        if o.type == 'CAMERA': o.data.lens *= sh["lens"]


def relay_subtitles(p, scene):
    """Lay the burned-in subtitles (and a tech timeline's labels) out again after the picture shape has changed."""
    from storyforge.bl import kit
    cfg = json.load(open(p["cfg"]))
    if scene.get("sf_timeline_labels"):                              # a tech timeline's labels sit in screen space too
        from storyforge.bl import timeline
        kit.use(scene, cfg.get("fps", 24)); timeline.lay_labels(scene)
    if cfg.get("subtitles") and os.path.exists(p["manifest"]):
        kit.use(scene, cfg.get("fps", 24)); kit.add_subtitles(kit.Story(scene, cfg, json.load(open(p["manifest"])), p["dir"]))


def render_export(story_dir, shape, percent=100):
    """The film in a platform's shape: build/export/<story>_<shape>.mp4"""
    from storyforge.bl import kit
    p = paths(story_dir); scene = bpy.data.scenes[p["name"]]; out = os.path.join(p["build"], "export"); os.makedirs(out, exist_ok=True)
    apply_shape(scene, shape); scene.render.resolution_percentage = percent
    relay_subtitles(p, scene)
    if percent < 100:
        try: scene.eevee.taa_render_samples = 4
        except Exception: pass
    path = os.path.join(out, f"{p['name']}_{shape}.mp4")
    if os.path.exists(path): os.remove(path)
    kit.video_output(scene, path)
    bpy.ops.render.render(animation=True, scene=scene.name)
    print("[storyforge] export", path)


def render_stills(story_dir, frames, shape=None):
    from storyforge.bl import kit
    p = paths(story_dir); scene = bpy.data.scenes[p["name"]]
    if shape:
        apply_shape(scene, shape); relay_subtitles(p, scene); p["stills"] = os.path.join(p["build"], "stills_" + shape)
    os.makedirs(p["stills"], exist_ok=True)
    scene.render.resolution_percentage = 50
    for f in frames:
        scene.frame_set(f)
        for mk in sorted(scene.timeline_markers, key=lambda m: m.frame):      # honour camera cuts
            if mk.frame <= f and mk.camera: scene.camera = mk.camera
        kit.still_output(scene, os.path.join(p["stills"], f"frame_{f:05d}.png"))
        bpy.ops.render.render(write_still=True, scene=scene.name)
        print("[storyforge] still", scene.render.filepath)


def render_cast(story_dir):
    """Portraits of every character under "cast": build/cast/<id>_front.png and <id>_back.png."""
    _reload()
    import math
    from mathutils import Vector
    from storyforge.bl import kit, cast
    from storyforge.bl.sets import stage
    p = paths(story_dir); cfg = json.load(open(p["cfg"])); out = os.path.join(p["build"], "cast"); os.makedirs(out, exist_ok=True)
    bpy.ops.wm.read_factory_settings(use_empty=True); scene = bpy.data.scenes[0]
    try: scene.render.engine = cfg.get("engine", "BLENDER_EEVEE")
    except TypeError: pass
    kit.use(scene); stage.build(scene, floor=(0.62, 0.66, 0.74))
    cam = kit.link(bpy.data.objects.new("Portrait_Cam", bpy.data.cameras.new("Portrait_Cam"))); cam.data.lens = 50; scene.camera = cam
    scene.render.resolution_x = 480; scene.render.resolution_y = 600; scene.render.resolution_percentage = 100
    story = kit.Story(scene, cfg, [], p["dir"])
    for cid in cfg.get("cast", {}):
        before = set(scene.collection.all_objects)
        try:
            story.actor(cid)
        except Exception as e:
            print(f"[storyforge] could not build character {cid}: {e}"); continue
        bpy.context.view_layer.update()
        new = [o for o in scene.collection.all_objects if o not in before]
        if cfg.get("style") == "clay":                               # a clay film's portraits are clay too
            from storyforge.bl import clay
            clay.materials(new, clay.settings(cfg))
        pts = [o.matrix_world @ Vector(c) for o in new if o.type == 'MESH' for c in o.bound_box]
        lo = Vector((min(v.x for v in pts), min(v.y for v in pts), min(v.z for v in pts)))
        hi = Vector((max(v.x for v in pts), max(v.y for v in pts), max(v.z for v in pts)))
        mid = (lo + hi) / 2; size = max(hi.z - lo.z, (hi.x - lo.x) * 1.25); dist = size * 1.95 + 0.3
        for tag, ang in (("front", 28), ("back", 152)):
            a = math.radians(ang)
            cam.location = mid + Vector((math.sin(a) * dist, -math.cos(a) * dist, size * 0.18))
            cam.rotation_euler = (mid - cam.location).to_track_quat('-Z', 'Y').to_euler()
            kit.still_output(scene, os.path.join(out, f"{cid}_{tag}.png"))
            bpy.ops.render.render(write_still=True, scene=scene.name)
        print(f"[storyforge] portrait {cid}")
        for o in new: bpy.data.objects.remove(o, do_unlink=True)


def build_avatar(avatar_id):
    """Build a captured avatar on a plain stage in the background and render two pictures of it:
    avatars/<id>/preview_head.png and preview_body.png."""
    _reload()
    import math
    from mathutils import Vector
    from storyforge.bl import kit, cast, faces
    from storyforge.bl.sets import stage
    data, _ = faces.load(avatar_id); out = os.path.join(faces.AVATARS, avatar_id)
    bpy.ops.wm.read_factory_settings(use_empty=True); scene = bpy.data.scenes[0]
    try: scene.render.engine = "BLENDER_EEVEE"
    except TypeError: pass
    kit.use(scene); stage.build(scene, floor=(0.62, 0.66, 0.74))
    look = {"avatar": avatar_id, **{k: data[k] for k in ("skin", "hair") if data.get(k)}}
    a = cast.make(data.get("kind") or "man", data.get("name") or "Avatar", look=look)
    cam = kit.link(bpy.data.objects.new("Avatar_Cam", bpy.data.cameras.new("Avatar_Cam"))); scene.camera = cam
    scene.render.resolution_x = 600; scene.render.resolution_y = 720; scene.render.resolution_percentage = 100
    bpy.context.view_layer.update(); head = a.head.matrix_world.translation; top = head.z + 0.32
    for tag, pos, aim, lens in (("head", (0.28, -1.15, head.z + 0.2), (0, 0, head.z + 0.15), 70), ("body", (1.5, -3.6, top * 0.62), (0, 0, top * 0.5), 50)):
        cam.data.lens = lens; cam.location = pos; cam.rotation_euler = (Vector(aim) - Vector(pos)).to_track_quat('-Z', 'Y').to_euler()
        kit.still_output(scene, os.path.join(out, f"preview_{tag}.png")); bpy.ops.render.render(write_still=True, scene=scene.name)
    print("[storyforge] avatar", avatar_id, "built:", out)


def build_character(char_id):
    """A library character on a plain stage: its portrait (library/characters/<id>.png), the same view cut out on a clear
    background (<id>/sprite.png, its 2D form) and a 3D model the studio and story books can show (<id>/view.glb)."""
    _reload()
    import math
    from mathutils import Vector
    from storyforge import charfiles
    from storyforge.bl import kit, cast
    from storyforge.bl.sets import stage
    e = charfiles.get(char_id); f = e["forms"]; out = charfiles.folder(char_id); os.makedirs(out, exist_ok=True)
    bpy.ops.wm.read_factory_settings(use_empty=True); scene = bpy.data.scenes[0]
    try: scene.render.engine = "BLENDER_EEVEE"
    except TypeError: pass
    kit.use(scene); set_ = stage.build(scene, floor=(0.62, 0.66, 0.74)); before = set(scene.collection.all_objects)
    if f["body"]: a = cast.make(e["kind"], e["name"], look=e.get("look"), scale=e.get("scale", 1))
    elif os.path.isfile(os.path.join(out, "model.glb")): a = cast.make("file", e["name"], scale=e.get("scale", 1), path=os.path.join(out, "model.glb"), height=1.7)
    else: raise SystemExit(f"[storyforge] {e['name']} has no body or model to build; a picture needs no building")
    bpy.context.view_layer.update()
    new = [o for o in scene.collection.all_objects if o not in before]
    pts = [o.matrix_world @ Vector(c) for o in new if o.type == 'MESH' for c in o.bound_box]
    lo = Vector((min(v.x for v in pts), min(v.y for v in pts), min(v.z for v in pts))); hi = Vector((max(v.x for v in pts), max(v.y for v in pts), max(v.z for v in pts)))
    mid = (lo + hi) / 2; size = max(hi.z - lo.z, (hi.x - lo.x) * 1.25); dist = size * 1.95 + 0.3
    cam = kit.link(bpy.data.objects.new("Portrait_Cam", bpy.data.cameras.new("Portrait_Cam"))); cam.data.lens = 50; scene.camera = cam
    scene.render.resolution_x = 480; scene.render.resolution_y = 600; scene.render.resolution_percentage = 100

    def shoot(path, angle):
        r = math.radians(angle); cam.location = mid + Vector((math.sin(r) * dist, -math.cos(r) * dist, size * 0.18))
        cam.rotation_euler = (mid - cam.location).to_track_quat('-Z', 'Y').to_euler()
        kit.still_output(scene, path); bpy.ops.render.render(write_still=True, scene=scene.name)
    shoot(os.path.join(charfiles.LIB, char_id + ".png"), 28)
    set_["ground"].hide_render = True; scene.render.film_transparent = True
    try: scene.render.image_settings.color_mode = 'RGBA'
    except TypeError: pass
    scene.render.resolution_x = 640; scene.render.resolution_y = 800
    shoot(os.path.join(out, "sprite.png"), 0)
    if f["body"] or not os.path.isfile(os.path.join(out, "view.glb")) or os.path.getmtime(os.path.join(out, "view.glb")) < os.path.getmtime(os.path.join(out, "model.glb")):
        for o in scene.collection.all_objects: o.select_set(o in new)
        more = glb_ready(new)
        bpy.ops.export_scene.gltf(filepath=os.path.join(out, "view.glb"), use_selection=True, export_apply=True, export_yup=True, **more)
    print("[storyforge] character", char_id, "built:", out)


def glb_ready(objs):
    """Make what Blender shows survive in a .glb. Returns the extra options for the exporter.

    Hero figures are painted: colour, metal and roughness are stored on the mesh and read by the material, which a .glb cannot carry. Send the
    painted colour as the model's vertex colour and give the material plain, matte settings to show it with. A colour that comes from a
    pattern made in Blender (a checked floor, bricks, wood grain) cannot travel either: it becomes the pattern's average colour."""
    more = {}; meshes = [o for o in objs if o.type == 'MESH']
    painted = any("col" in o.data.color_attributes for o in meshes)
    if painted: more = dict(export_vertex_color='NAME', export_vertex_color_name="col")
    for m in {sl.material for o in meshes for sl in o.material_slots if sl.material and sl.material.use_nodes}:
        sh = next((n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED"), None)
        src = sh.inputs["Base Color"].links[0].from_node if sh and sh.inputs["Base Color"].links else None
        if src is None or src.type == "TEX_IMAGE": continue
        if src.type == "ATTRIBUTE":
            for name, val in (("Base Color", (1, 1, 1, 1)), ("Metallic", 0.15), ("Roughness", 0.55), ("Emission Strength", 0.0)):
                for l in list(sh.inputs[name].links): m.node_tree.links.remove(l)
                sh.inputs[name].default_value = val
            continue
        cols = [tuple(el.color) for el in src.color_ramp.elements] if src.type == "VALTORGB" else \
            [tuple(src.inputs[k].default_value) for k in ("Color1", "Color2") if k in src.inputs]
        if cols:
            for l in list(sh.inputs["Base Color"].links): m.node_tree.links.remove(l)
            sh.inputs["Base Color"].default_value = tuple(sum(c[i] for c in cols) / len(cols) for i in range(3)) + (1,)
    return more


def build_scene(scene_id):
    """A library scene: its set with its characters standing in it. Renders its picture (library/scenes/<id>.png) from a three-quarter
    view of the acting area and exports the whole place as a 3D model the studio and story books can show (<id>/view.glb)."""
    _reload()
    import math
    from mathutils import Vector
    from storyforge import scenefiles, charfiles
    from storyforge.bl import kit
    e = scenefiles.get(scene_id); info = scenefiles.SETS[e["set"]]; out = scenefiles.folder(scene_id); os.makedirs(out, exist_ok=True)
    bpy.ops.wm.read_factory_settings(use_empty=True); scene = bpy.data.scenes[0]
    try: scene.render.engine = "BLENDER_EEVEE"
    except TypeError: pass
    kit.use(scene)
    cfg = {"cast": {}, "scenes": {scene_id: {"name": e["name"], "set": e["set"], "time": e["time"], "characters": []}}}      # the scene as a film would hold it
    for c in e["characters"]:
        try: cfg["cast"][c["id"]] = charfiles.cast_spec(c["id"])
        except ValueError as err: print(f"[storyforge] left out {c['id']}: {err}"); continue
        cfg["scenes"][scene_id]["characters"].append({"cast": c["id"], "at": c["at"], "facing": c["facing"]})
    story = kit.Story(scene, cfg, [], REPO); place = story.library_scene(scene_id)
    scene.frame_set(1); bpy.context.view_layer.update()
    # the camera: three-quarter, from the camera side, looking down a little at the people (or at the whole acting area when it is small or empty)
    x0, x1, y0, y1 = info["area"]; spots = [a.pos for a in place.actors.values()]
    if spots:
        lo = [max(a, min(p[i] for p in spots) - 1.1) for i, a in ((0, x0), (1, y0))]; hi = [min(b, max(p[i] for p in spots) + 1.1) for i, b in ((0, x1), (1, y1))]
        grow = max(0.0, 5.0 - (hi[0] - lo[0])) / 2; lo[0] -= grow; hi[0] += grow
    else: lo = [max(x0, -5.0), y0]; hi = [min(x1, 5.0), y1]
    tall = max([1.9] + [(o.matrix_world @ Vector(c)).z for a in place.actors.values() for o in [a.root] + list(a.root.children_recursive) if o.type == 'MESH' for c in o.bound_box])
    turn = math.radians(info["view"]["turn"]); mid = Vector(((lo[0] + hi[0]) / 2, (lo[1] + hi[1]) / 2, tall * 0.45))
    width = (hi[0] - lo[0]) * math.cos(turn) + (hi[1] - lo[1]) * math.sin(turn)          # how wide that piece of floor is, seen from where the camera stands
    cam = kit.link(bpy.data.objects.new("Scene_Cam", bpy.data.cameras.new("Scene_Cam"))); cam.data.lens = 35; scene.camera = cam
    scene.render.resolution_x = 960; scene.render.resolution_y = 540; scene.render.resolution_percentage = 100
    dist = max(width / 2 * 1.12, tall * 1.3) / math.tan(cam.data.angle / 2)
    cam.location = mid + Vector((math.sin(turn) * dist, -math.cos(turn) * dist, dist * info["view"]["rise"]))
    cam.rotation_euler = (mid - cam.location).to_track_quat('-Z', 'Y').to_euler()
    try: scene.eevee.taa_render_samples = 32
    except Exception: pass
    kit.still_output(scene, os.path.join(scenefiles.LIB, scene_id + ".png")); bpy.ops.render.render(write_still=True, scene=scene.name)
    objs = [o for o in scene.collection.all_objects if o.type in ('MESH', 'EMPTY')]
    for o in scene.collection.all_objects: o.select_set(o in objs)
    bpy.ops.export_scene.gltf(filepath=os.path.join(out, "view.glb"), use_selection=True, export_apply=True, export_yup=True, export_animations=False, **glb_ready(objs))
    print("[storyforge] scene", scene_id, f"built with {len(place.actors)} of {len(e['characters'])} characters:", out)


def _describe_move(cam, scene, f0, f1):
    """Say in film terms what the camera does between two frames."""
    import math
    scene.frame_set(f0); m0 = cam.matrix_world.copy(); scene.frame_set(f1); m1 = cam.matrix_world.copy()
    d = m0.to_3x3().inverted() @ (m1.translation - m0.translation); parts = []
    if abs(d.z) > 0.15: parts.append(f"dolly {'in' if d.z < 0 else 'out'} {abs(d.z):.1f} m")
    if abs(d.x) > 0.15: parts.append(f"truck {'right' if d.x > 0 else 'left'} {abs(d.x):.1f} m")
    if abs(d.y) > 0.15: parts.append(f"crane {'up' if d.y > 0 else 'down'} {abs(d.y):.1f} m")
    f0v = -(m0.to_3x3().col[2]); f1v = -(m1.to_3x3().col[2])
    yaw = math.degrees(math.atan2(f1v.x, f1v.y) - math.atan2(f0v.x, f0v.y)); yaw = (yaw + 180) % 360 - 180
    pitch = math.degrees(math.asin(max(-1, min(1, f1v.z))) - math.asin(max(-1, min(1, f0v.z))))
    if abs(yaw) > 4: parts.append(f"pan {'right' if yaw < 0 else 'left'} {abs(yaw):.0f} degrees")
    if abs(pitch) > 4: parts.append(f"tilt {'up' if pitch > 0 else 'down'} {abs(pitch):.0f} degrees")
    return ", ".join(parts) or "locked-off (static)"


def render_previs(story_dir):
    """Gray-box previs: the whole film and one clip per shot with a slate burned in, start frames, and a prompt sheet.

    These are motion references for an AI video model: camera path, lens, blocking and timing are fixed here, for free,
    so the model follows them instead of guessing. Output: build/previs/"""
    from storyforge.bl import kit
    from storyforge.timing import timeline
    p = paths(story_dir); scene = bpy.data.scenes[p["name"]]; cfg = json.load(open(p["cfg"])); out = os.path.join(p["build"], "previs")
    import shutil; shutil.rmtree(out, ignore_errors=True); os.makedirs(out)
    manifest = json.load(open(p["manifest"])) if os.path.exists(p["manifest"]) else []; T, D, END = timeline(manifest, cfg); fps = scene.render.fps
    try: scene.render.engine = 'BLENDER_WORKBENCH'
    except TypeError as e: print("workbench not available:", e)
    sh = scene.display.shading; sh.light = 'STUDIO'; sh.color_type = 'OBJECT'
    for attr, val in (("show_shadows", True), ("show_cavity", True), ("shadow_intensity", 0.35)):
        try: setattr(sh, attr, val)
        except Exception: pass
    w = bpy.data.worlds.new("Previs_World"); w.color = (0.72, 0.75, 0.80); scene.world = w
    palette = [(0.95, 0.45, 0.25, 1), (0.25, 0.60, 0.95, 1), (0.35, 0.80, 0.45, 1), (0.90, 0.75, 0.20, 1), (0.75, 0.40, 0.90, 1), (0.95, 0.40, 0.60, 1)]
    for o in scene.collection.all_objects:
        o.color = (0.62, 0.62, 0.64, 1)
        if o.name.startswith("Sub_") or (scene.get("sf_timeline_labels") and (o.name.startswith("TL_") or "_Column_" in o.name)):      # see-through things would turn solid
            o.animation_data_clear(); o.hide_render = True
    actors = [o for o in scene.collection.all_objects if "sf_actor" in o]
    for i, root in enumerate(actors):
        for o in [root] + list(root.children_recursive): o.color = palette[i % len(palette)]
    r = scene.render; r.resolution_x, r.resolution_y = cfg.get("resolution", [1920, 1080]); r.resolution_percentage = 100
    r.use_stamp = True; r.use_stamp_note = True; r.stamp_note_text = f"{cfg.get('title', p['name'])}  |  PREVIS"
    for attr, val in (("use_stamp_date", False), ("use_stamp_time", True), ("use_stamp_frame", True), ("use_stamp_camera", True), ("use_stamp_lens", True),
                      ("use_stamp_scene", False), ("use_stamp_filename", False), ("use_stamp_render_time", False), ("use_stamp_marker", False), ("use_stamp_memory", False), ("use_stamp_hostname", False), ("use_stamp_frame_range", False),
                      ("use_stamp_labels", True), ("stamp_font_size", 22)):
        try: setattr(r, attr, val)
        except Exception: pass
    first, last = scene.frame_start, scene.frame_end
    kit.video_output(scene, os.path.join(out, f"{p['name']}_previs.mp4")); bpy.ops.render.render(animation=True, scene=scene.name)
    marks = sorted(((m.frame, m.camera) for m in scene.timeline_markers if m.camera), key=lambda x: x[0]) or [(first, scene.camera)]
    shots = []
    for i, (f0, cam) in enumerate(marks):
        f0 = max(first, f0); f1 = (marks[i + 1][0] - 1) if i + 1 < len(marks) else last
        if f1 <= f0: continue
        n = len(shots) + 1; base = f"shot_{n:02d}_{cam.name}"; t0, t1 = (f0 - 1) / fps, f1 / fps
        said = [m for m in manifest if T[m["id"]] < t1 and T[m["id"]] + m["seconds"] > t0]
        move = _describe_move(cam, scene, f0, f1); scene.camera = cam; scene.frame_set(f0)
        kit.still_output(scene, os.path.join(out, base + ".png")); bpy.ops.render.render(write_still=True, scene=scene.name)
        scene.frame_start, scene.frame_end = f0, f1
        kit.video_output(scene, os.path.join(out, base + ".mp4")); bpy.ops.render.render(animation=True, scene=scene.name)
        shots.append({"shot": n, "name": cam.name, "clip": base + ".mp4", "start_frame_image": base + ".png", "start": round(t0, 2), "seconds": round(t1 - t0, 2),
                      "frames": [f0, f1], "lens_mm": round(cam.data.lens), "camera_move": move, "lines": [{"voice": m["voice"], "text": m["text"]} for m in said]})
    scene.frame_start, scene.frame_end = first, last
    json.dump({"title": cfg.get("title", p["name"]), "fps": fps, "resolution": [r.resolution_x, r.resolution_y], "film": f"{p['name']}_previs.mp4",
               "stand_ins": {root.name: "rgb" + str(tuple(round(c, 2) for c in palette[i % len(palette)][:3])) for i, root in enumerate(actors)}, "shots": shots},
              open(os.path.join(out, "shots.json"), "w"), indent=1)
    cast = cfg.get("cast", {}); who = "; ".join(f"{c.get('name', k)} (a {c.get('kind', 'character').split(':')[-1]})" for k, c in cast.items())
    md = [f"# {cfg.get('title', p['name'])}: shot sheet for AI video generation", "",
          "Each shot has a gray-box reference clip and a start frame. Give the video model the clip as its motion or camera reference "
          "(and the start frame if it takes one), plus the prompt below. Camera path, lens, blocking and timing are already decided, "
          "so the model should follow the reference, not invent them.", "", f"Characters: {who or 'see the story'}", ""]
    for s in shots:
        said = " ".join(f'{l["voice"]}: "{l["text"]}"' for l in s["lines"]) or "(no dialogue)"
        md += [f"## Shot {s['shot']}: {s['name']}", f"- Reference clip: `{s['clip']}`  |  start frame: `{s['start_frame_image']}`",
               f"- Length: {s['seconds']} s at {fps} fps  |  lens: {s['lens_mm']} mm  |  camera: {s['camera_move']}", f"- What is said: {said}", "",
               "Prompt:", "", f"> {cfg.get('title', '')}. {said if s['lines'] else 'Establishing shot.'} Shot on a {s['lens_mm']} mm lens, camera {s['camera_move']}. "
               f"Match the reference video exactly for camera movement, framing, character positions and timing. {s['seconds']} seconds. "
               "Describe here the look you want: style, lighting, costumes, location details.", ""]
    open(os.path.join(out, "prompts.md"), "w").write("\n".join(md))
    print(f"[storyforge] previs: {len(shots)} shots ->", out)


def render_draft(story_dir, percent=25, samples=4):
    """A quick low-resolution video with the full sound mix, for checking motion and timing."""
    from storyforge.bl import kit
    p = paths(story_dir); scene = bpy.data.scenes[p["name"]]
    scene.render.resolution_percentage = percent
    try: scene.eevee.taa_render_samples = samples
    except Exception: pass
    kit.video_output(scene, p["draft"])
    bpy.ops.render.render(animation=True, scene=scene.name)
    print("[storyforge] draft", p["draft"])


if __name__ == "__main__":
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    if argv and argv[0] == "build":
        os.makedirs(paths(argv[1])["build"], exist_ok=True)
        build_story(argv[1], fresh_file=True)
        bpy.ops.wm.save_as_mainfile(filepath=paths(argv[1])["blend"])
    elif argv and argv[0] == "cast":
        render_cast(argv[1])
    elif argv and argv[0] == "avatar":
        build_avatar(argv[1])
    elif argv and argv[0] == "character":
        build_character(argv[1])
    elif argv and argv[0] == "scene":
        build_scene(argv[1])
    elif argv and argv[0] == "previs":
        render_previs(argv[1])
    elif argv and argv[0] == "draft":
        render_draft(argv[1])
    elif argv and argv[0] == "stills":
        render_stills(argv[1], [int(x) for x in argv[2].split(",")], argv[3] if len(argv) > 3 else None)
    elif argv and argv[0] == "export":
        render_export(argv[1], argv[2], int(argv[3]) if len(argv) > 3 else 100)
