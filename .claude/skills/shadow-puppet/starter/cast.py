"""This story's puppets and props. A puppet is cut with a y-up pen: it stands at the pen's (0, 0), facing right. People come
from the engine's person() with a `look`; anything else (a creature, a special prop) is a function written here from the pen's
shapes: p.poly, p.disc, p.oval, p.limb, p.curve, with v=0 for holes that let the light through."""
from shadow import cast_sheet
from puppets import *

TRAVELLER = dict(hair="cone", dress="tunic", pattern="zigzag", beard=True)
CHILD = dict(h=250, head=1.25, hair="braids", dress="wrap", pattern="dots")


def traveller(p, q="stand", talk=0.0, blink=False):
    """The traveller with a staff in the far hand and a lantern hanging from the near one. Returns the joints (see person)."""
    j = person(p, q, TRAVELLER, talk, blink); hb = j["handB"]; p.limb((hb[0] + 6, 0), (hb[0] - 6, hb[1] + 120), 3.2, 2.4); lantern(p.at(*j["handF"]))
    return j


def sheet():
    return cast_sheet("The Cast", [("traveller", lambda p: traveller(p)), ("walking", lambda p: traveller(p, walk(70))), ("pointing", lambda p: traveller(p, "point", talk=1)),
                                   ("child", lambda p: person(p, "cheer", CHILD)), ("antelope", lambda p: beast(p, "antelope", still=True))])
