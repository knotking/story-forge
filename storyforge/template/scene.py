"""Scene script for a new story. Edit freely: this file decides everything you see.

story.T["intro"] = second the line "intro" starts, story.D["intro"] = its length, story.END = film length.
Helpers (from storyforge.bl.kit): loc / rot / scl keyframe an object at a time in seconds,
wiggle() oscillates, camera() adds a shot that starts at a given second.
"""
from storyforge.bl.kit import *
from storyforge.bl.sets import stage


def build(story):
    scene = story.scene; T, D, END = story.T, story.D, story.END
    stage.build(scene)

    robot, head, arms = story.actor("robo")                          # defined under "cast" in story.json
    loc(robot, 0, (-6, 0, 0)); rot(robot, 0, 90)                      # start off to the left, facing right
    loc(robot, T["hello"] - 0.4, (0, 0, 0)); rot(robot, T["hello"] - 0.9, 90)
    rot(robot, T["hello"] - 0.2, 0)                                   # turn to face the camera
    rot(arms["R"], T["hello"] - 0.2, -25, 0); rot(arms["R"], T["hello"] + 0.3, -170, 0)
    wiggle(arms["R"], T["hello"] + 0.4, END, 22, 0.6, axis=1)         # wave

    camera("Cam_Wide", 35, 0, [(0, (0, -9, 2.2)), (T["hello"], (0, -6, 1.4))], [(0, (-1, 0, 0.7)), (T["hello"], (0, 0, 0.6))])
    camera("Cam_Close", 50, T["hello"] + 0.1, [(T["hello"], (0.6, -3.2, 0.9)), (END, (0.3, -2.7, 0.8))], [(T["hello"], (0, 0, 0.55))])
