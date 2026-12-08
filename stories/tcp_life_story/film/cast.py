"""The people drawn in this film, as original, respectful designs in the dress of their time: Robert Kahn and Vinton Cerf in 1973, and
Jon Postel in 1977. Everyone else real (Van Jacobson, Michael Karels, Yogen Dalal, Carl Sunshine) appears only as a plain black
silhouette or as a name on a card. Nobody is given words to say: the one quotation in the film is from Postel's memo."""
from da2 import person, cast_sheet

KAHN = person("Robert Kahn, 1973", age="adult", skin="#eec39c", hair="#2a2019", style="side", top="#3b4658", bottom="#2b2a33", shirt="#e9e2d0", accent="#7a2c2c",
              outfit="suit", jaw="round")
CERF = person("Vinton Cerf, 1973", age="adult", skin="#f1c9a0", hair="#4a3424", style="parted", top="#5a5046", bottom="#3a342e", shirt="#ece4d2", accent="#2f4a6a",
              outfit="vest", beard="full", jaw="narrow")
POSTEL = person("Jon Postel, 1977", age="adult", skin="#eec6a2", hair="#6a4a2e", style="long", top="#5f7a62", bottom="#3a3a44", shirt="#d8cfb8", accent="#5f7a62",
                outfit="shirt", beard="full", jaw="narrow")


def sheet():
    return cast_sheet("The Life of TCP", [KAHN, CERF, POSTEL])
