"""This story's characters, defined once so they stay the same in every shot. person() makes a spec; chibi() and bust() both draw
from it, and aged() derives the same person at another age. sheet() is the character sheet (`pyfilm <story> cast`)."""
from da2 import person, aged, cast_sheet

HERO = person("The hero", age="adult", skin="#f1c9a0", hair="#2a1d14", style="side", top="#3a4a66", bottom="#2b2a33", accent="#8a2c2c",
              outfit="suit", jaw="square")
CHILD = aged(HERO, name="The hero, as a child", age="child", outfit="shirt", top="#5b8fd6", bottom="#4a3a2a")
MOTHER = person("Mother", skin="#f1c9a0", hair="#5a3a22", style="bun", outfit="dress", top="#7a4a5a", accent="#d8c8a8", jaw="round")


def sheet():
    return cast_sheet("The cast", [CHILD, HERO, MOTHER])
