"""The one person drawn in this film: Jensen Huang, respectfully (silver hair, glasses, black leather jacket), as he is now and as a
young founder. Everyone else real appears only as a plain black silhouette or as a name on a card: no likenesses."""
from da2 import person, aged, cast_sheet

JENSEN = person("Jensen Huang", age="adult", skin="#e9c09a", hair="#d3d5d8", style="swept", top="#1d1d22", bottom="#1a1a1e", shirt="#2b2b31",
                accent="#2b2b31", outfit="coat", glasses=True, jaw="round", eyes="#2a1d14")
YOUNG = aged(JENSEN, name="Jensen Huang, 1990s", hair="#1f1a17", style="side", outfit="shirt", top="#3d6a8c", bottom="#2b2a33", shirt="#e9e2d0")


def sheet():
    return cast_sheet("NVIDIA: Scam, or the Real Thing?", [JENSEN, YOUNG])
