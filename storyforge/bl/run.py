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
    kit.finish(story, p["video"])
    print(f"[storyforge] built '{p['name']}': {scene.frame_end} frames, {story.END:.1f}s, {len(scene.collection.all_objects)} objects")
    return story


def render_stills(story_dir, frames):
    from storyforge.bl import kit
    p = paths(story_dir); scene = bpy.data.scenes[p["name"]]; os.makedirs(p["stills"], exist_ok=True)
    scene.render.resolution_percentage = 50
    for f in frames:
        scene.frame_set(f)
        for mk in sorted(scene.timeline_markers, key=lambda m: m.frame):      # honour camera cuts
            if mk.frame <= f and mk.camera: scene.camera = mk.camera
        kit.still_output(scene, os.path.join(p["stills"], f"frame_{f:05d}.png"))
        bpy.ops.render.render(write_still=True, scene=scene.name)
        print("[storyforge] still", scene.render.filepath)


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
    elif argv and argv[0] == "draft":
        render_draft(argv[1])
    elif argv and argv[0] == "stills":
        render_stills(argv[1], [int(x) for x in argv[2].split(",")])
