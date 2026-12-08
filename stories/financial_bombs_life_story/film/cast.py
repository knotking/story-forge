"""The one character of this film: Walt, an invented saver (grey hair, round glasses, a moustache, an olive cardigan). He is nobody
real. Everyone else appears only as a plain black silhouette: no real person is drawn or named."""
from da2 import person, aged, cast_sheet

WALT = person("Walt, a saver", age="adult", skin="#e8bd98", hair="#b9b4ac", style="balding", top="#5f6f4a", bottom="#3a3640", shirt="#e9e2d0",
              accent="#8a5a2c", outfit="vest", moustache="neat", glasses=True, jaw="round", eyes="#3a2a1e")


def sheet():
    return cast_sheet("One Autumn: the cast", [WALT])
