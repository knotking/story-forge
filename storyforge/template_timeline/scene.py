"""Scene script for a new tech timeline (see .claude/skills/tech-timeline-explainer-video/SKILL.md and storyforge/bl/timeline.py).

The three gadgets are placeholders: replace them with the real objects of your history, and replace every word with a
researched, cited one (research.md). Everything is timed from the line ids in story.json, never from typed-in seconds.
Each thing is built in local metres on its exhibit: x across, -y toward the camera, z = 0 on the plinth's top.
"""
from storyforge.bl.kit import *
from storyforge.bl import timeline as tm


def build(story):
    tl = tm.Timeline(story)
    body = mat("Body", "#d9dde3", 0.6, 0.35); dark = mat("Dark", "#1b2027", 0.3, 0.4); gold = mat("Gold", "#e8b64c", 1.0, 0.3)
    board = mat("Board", "#1f7a55", 0.1, 0.5); screen = tm.glow("Screen", "#39d0ff", 1.0)

    first = tl.exhibit("first", x=0, color=tm.ERA[0], year="1ST", plinth=(2.4, 1.5, 0.35))
    tm.slab("First_Case", (-0.8, 0.8), (-0.45, 0.45), (0, 1.3), mat("Beige", "#cdbd9a", 0.1, 0.5), first.root, bevel=0.1)
    tm.slab("First_Window", (-0.55, 0.15), (-0.47, -0.44), (0.65, 1.1), dark, first.root)
    for i in range(3):
        o = tm.ring(f"First_Knob_{i}", 0.09, 0, 0, 0.08, dark, first.root, loc_=(0.45, -0.45, 1.05 - i * 0.28)); o.rotation_euler[0] = math.radians(90)

    second = tl.exhibit("second", x=7, color=tm.ERA[1], year="2ND", plinth=(2.0, 1.3, 0.55))
    tm.slab("Second_Case", (-0.45, 0.45), (-0.2, 0.2), (0.05, 0.85), body, second.root, bevel=0.09)
    tm.slab("Second_Window", (-0.3, 0.3), (-0.215, -0.19), (0.42, 0.72), screen, second.root)

    today = tl.exhibit("today", x=14, color=tm.ERA[5], year="NOW", plinth=(2.2, 1.4, 0.55))
    # the slab, in layers from back to front, so that it can come apart
    layers = [tm.slab("Today_Back", (-0.42, 0.42), (0.04, 0.09), (0.15, 1.2), body, today.root, bevel=0.02),
              tm.slab("Today_Board", (-0.38, 0.38), (-0.01, 0.035), (0.19, 1.16), board, today.root, bevel=0.01),
              tm.slab("Today_Chip", (-0.17, 0.17), (-0.065, -0.015), (0.55, 0.89), dark, today.root, bevel=0.02),
              tm.slab("Today_Cover", (-0.42, 0.42), (-0.12, -0.07), (0.15, 1.2), screen, today.root, bevel=0.02)]
    for i in range(9):
        box(f"Today_Contact_{i}", (-0.32 + i * 0.08, -0.28 + i * 0.08), (-0.022, -0.008), (0.22, 0.32), gold, parent=layers[1])

    # copies, to make a size you can see: small slabs standing where the first box's bulk would be
    proto = tm.slab("Copy_Proto", (-0.07, 0.07), (-0.01, 0.01), (0, 0.19), body, bevel=0.008); proto.location = (13.1, 0.55, today.top)
    spare = tm.copies("Copy", proto, [(12.95 + c * 0.17, 0.55, today.top + r * 0.22) for r in range(5) for c in range(3) if (r, c) != (0, 1)])
    for i, o in enumerate([proto] + spare): tl.scale_up(o, tl.word("today", "many") + i * 0.06, 0.25)

    first.reveal("first-0.9"); second.reveal("second-0.9")
    today.reveal(0.1)                                                                   # shown at the cold open
    # the exploded view: each layer moves out along the axis, one after another
    tl.explode(layers, [(0, 0.45, 0), (0, 0.1, 0), (0, -0.3, 0), (0, -0.75, 0)], tl.word("inside", "open"), seconds=1.0, stagger=0.2)

    # the one camera: a stop at each thing, easing to a near-standstill, with fast moves between
    tl.stop(0, "open.end", today, dist=6.0, yaw=-14, pitch=11)
    tl.stop("first-0.1", "first.end+0.2", first, dist=6.4, yaw=18, pitch=11)
    tl.stop("second-0.1", "second.end+0.2", second, dist=5.6, yaw=18, pitch=11)
    tl.stop("today-0.1", "today.end", today, dist=5.6, yaw=14, pitch=11)
    tl.stop("inside-0.1", "end", (14, 0, today.top + 0.42), dist=5.9, yaw=52, pitch=16)

    tl.label("Sample gadget", (14, -0.12, today.top + 1.1), 0.9, "open.end", at=(-0.22, 0.12), sub="what we use today")
    tl.label("The first one", first.marker("case", (0.7, -0.46, 1.25)), tl.word("first", "box"), "first.end+0.2", at=(0.16, 0.14), sub="big and heavy")
    tl.label("Smaller", second.marker("case", (0.4, -0.2, 0.8)), tl.word("second", "shrank"), "second.end+0.2", at=(0.18, 0.14), sub="you could carry it")
    tl.stat("Many fit where one stood", tl.word("today", "many"), "today.end", at=(0.0, 0.37), sub="replace with a real, sourced figure", color=today.color)
    for part, name, where in ((layers[3], "Cover", (0.12, 0.13)), (layers[2], "Chip", (0.04, 0.23)), (layers[0], "Back", (-0.17, 0.1))):
        mid = tl.scene.collection.all_objects[part.name]
        top = empty(f"Mark_{name}", (0, {"Cover": -0.1, "Chip": -0.04, "Back": 0.07}[name], 0.9 if name == "Chip" else 1.18), mid)
        tl.label(name, top, tl.word("inside", {"Cover": "cover", "Chip": "chip", "Back": "board"}[name]), "end-0.2", at=where, color=today.color)
    tl.build()
