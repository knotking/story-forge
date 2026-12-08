"""The machines of this film, each defined once so it is the same in every shot. All are ORIGINAL drawings of a general type, not
likenesses of any product, and carry no logo or brand mark: the hero (a small cream and orange humanoid with one antenna, invented
for this film), a plain grey humanoid, a robot dog, a robot hand and a small table arm (as a yellow "leader" with a handle and as a
cream "follower" with a gripper). No real person is drawn anywhere: people are plain black silhouettes (da2.figure).

Everything is drawn through a Pen `p` in frame coordinates. sheet() is the character sheet (`pyfilm robot_life_story cast`)."""
import math
from da2 import *

HERO = dict(body="#e9dfc6", accent="#f08a3c", dark="#353a44", eye="#58c4d6", antenna=True)        # the robot whose life this is
PLAIN = dict(body="#8f9aa6", accent="#d5dbe2", dark="#2c3138", eye="#f2b04a", antenna=False)      # any humanoid
WIRE = dict(body="#0f2f3a", accent="#58c4d6", dark="#0b2029", eye="#9fe8f4", antenna=True, out=(88, 196, 214))     # a simulated copy
WIREP = dict(WIRE, antenna=False)
DOGC = dict(body="#5f8f86", accent="#f2b04a", dark="#272d33")
DOGW = dict(body="#0f2f3a", accent="#58c4d6", dark="#0b2029", out=(88, 196, 214))
HANDC = dict(body="#c9ced6", accent="#e06a3a", dark="#30343c")
LEAD = dict(body="#f2c14a", accent="#30343c", dark="#30343c")
FOLLOW = dict(body="#e9dfc6", accent="#3d6a9c", dark="#30343c")

STAND = dict(hipF=3, kneeF=4, hipB=-3, kneeB=4, shF=4, elF=10, shB=-4, elB=10, lean=0, head=0)
KNEEL = dict(hipF=62, kneeF=95, hipB=-25, kneeB=50, shF=58, elF=18, shB=40, elB=24, lean=40, head=14)          # after the stumble
CARRY = dict(shF=18, elF=62, shB=18, elB=62)


def walk_pose(ph, amp=1.0, **more):
    """The walking cycle at phase ph (radians): one full turn is two steps."""
    s, c = math.sin(ph), math.cos(ph)
    q = dict(hipF=25 * s * amp, kneeF=4 + 34 * max(0, c) * amp, hipB=-25 * s * amp, kneeB=4 + 34 * max(0, -c) * amp, shF=-20 * s * amp, elF=14,
             shB=20 * s * amp, elB=14, lean=4 * amp, head=0)
    q.update(more); return q


def blend(a, b, k):
    k = clamp(k); return {key: a.get(key, 0) + (b.get(key, a.get(key, 0)) - a.get(key, 0)) * k for key in set(a) | set(b)}


def _rr(w, h, r, n=5):
    pts = []
    for cx, cy, a0 in ((w / 2 - r, -h / 2 + r, -90), (w / 2 - r, h / 2 - r, 0), (-w / 2 + r, h / 2 - r, 90), (-w / 2 + r, -h / 2 + r, 180)):
        for i in range(n + 1):
            a = math.radians(a0 + 90 * i / n); pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    return pts


def robot_side(p, x, y, h, pose=None, face=1, c=HERO, hip_y=None):
    """A humanoid seen from the side, feet on y (the legs decide how high the hips are), about h tall. pose: joint angles in degrees
    (see STAND). Returns where its hand, head, hip and chest are."""
    u = h / 100.0; q = dict(STAND); q.update(pose or {}); o = c.get("out", OUT); lw = max(2.0, min(5, h / 85)); body, acc, dark = c["body"], c["accent"], c["dark"]; sh = shade(body, .74)

    def leg(a, k):
        a1 = math.radians(a); a2 = math.radians(a - k); kx, ky = 22 * math.sin(a1), 22 * math.cos(a1); return (kx, ky), (kx + 21 * math.sin(a2), ky + 21 * math.cos(a2))
    kF, fF = leg(q["hipF"], q["kneeF"]); kB, fB = leg(q["hipB"], q["kneeB"])
    hx = x; hy = hip_y if hip_y is not None else y - (max(fF[1], fB[1]) + 4.5) * u; L = math.radians(q["lean"])
    def up(lx, ly): return (hx + face * (lx * math.cos(L) - ly * math.sin(L)) * u, hy + (lx * math.sin(L) + ly * math.cos(L)) * u)
    def lo(v): return (hx + face * v[0] * u, hy + v[1] * u)

    def arm(a, e):
        s = up(0, -25); a1 = math.radians(a + q["lean"]); a2 = math.radians(a + q["lean"] + e)
        el = (s[0] + face * 15 * u * math.sin(a1), s[1] + 15 * u * math.cos(a1)); return s, el, (el[0] + face * 14 * u * math.sin(a2), el[1] + 14 * u * math.cos(a2))
    def dot(pt, r, fill): p.ell((pt[0] - r * u, pt[1] - r * u, pt[0] + r * u, pt[1] + r * u), fill, lw * .7, o)

    def foot(f, col):
        fx, fy = lo(f); a, b = fx - 3.5 * u * face, fx + 9 * u * face; p.rbox((min(a, b), fy - .5 * u, max(a, b), fy + 4.5 * u), 2 * u, col, lw, o)
    s, el, hd = arm(q["shB"], q["elB"]); p.limb([s, el, hd], sh, 5.6 * u, lw, o); dot(hd, 2.8, dark)
    p.limb([lo((0, 0)), lo(kB), lo(fB)], sh, 7 * u, lw, o); dot(lo(kB), 2.6, shade(acc, .8)); foot(fB, shade(dark, .85))
    T4 = [up(-9, 1), up(9.5, 1), up(10.5, -30), up(-9.5, -30)]; p.poly(T4, body, lw, o)
    p.inside(T4, [([up(-9, 1), up(-3, 1), up(-4, -30), up(-9.5, -30)], sh)]); p.poly(T4, None, lw, o)
    cp = up(5, -20); dot(cp, 2.4, c["eye"]); p.limb([up(0, -30), up(.5, -34)], dark, 5 * u, lw, o)
    hc = up(1.5, -42); ha = L + math.radians(q.get("head", 0))
    def hp(lx, ly): return (hc[0] + face * (lx * math.cos(ha) - ly * math.sin(ha)) * u, hc[1] + (lx * math.sin(ha) + ly * math.cos(ha)) * u)
    if c.get("antenna"): p.line([hp(-4, -8), hp(-6, -15)], o, lw); dot(hp(-6, -15.5), 1.9, acc)
    p.poly([hp(a, b) for a, b in _rr(20, 17, 5)], body, lw, o); p.poly([hp(4.5 + a, -1 + b) for a, b in _rr(10, 8.5, 3)], dark, lw * .7, o)
    e = hp(6.5, -1); p.ell((e[0] - 2 * u, e[1] - 2 * u, e[0] + 2 * u, e[1] + 2 * u), c["eye"], 0)
    p.limb([lo((0, 0)), lo(kF), lo(fF)], body, 7 * u, lw, o); dot(lo((0, 0)), 3.4, acc); dot(lo(kF), 2.8, acc); foot(fF, dark)
    s, el, hd = arm(q["shF"], q["elF"]); p.limb([s, el, hd], body, 5.6 * u, lw, o); dot(s, 3.2, acc); dot(el, 2.4, acc); dot(hd, 2.9, dark)
    return dict(hand=hd, head=hc, hip=(hx, hy), chest=cp, foot=lo(fF))


def front_points(x, y, h, explode=0.0):
    """Where the parts of robot_front are, for labels and glows."""
    u = h / 100.0; e = explode; ax, ly, hy = 13 * e, 9 * e, -13 * e
    P = lambda a, b: (x + a * u, y + b * u)
    return dict(head=P(0, -90.5 + hy), visor=P(0, -91 + hy), chest=P(0, -66), pelvis=P(0, -47), shL=P(-18 - ax, -74), shR=P(18 + ax, -74), elL=P(-20.5 - ax, -59.2), elR=P(20.5 + ax, -59.2),
                handL=P(-21.5 - ax, -45.5), handR=P(21.5 + ax, -45.5), hipL=P(-7 - 4 * e, -44 + ly), hipR=P(7 + 4 * e, -44 + ly), kneeL=P(-7.5 - 4 * e, -24.5 + ly), kneeR=P(7.5 + 4 * e, -24.5 + ly),
                upperL=P(-19.2 - ax, -66.5), shinR=P(7.8 + 4 * e, -14 + ly), footL=P(-8 - 4 * e, -2.5 + ly))


def robot_front(p, x, y, h, c=HERO, explode=0.0, chest=1.0):
    """The same humanoid from the front, feet on y. explode pulls head, arms and legs away from the body (parts on a stand)."""
    u = h / 100.0; o = c.get("out", OUT); lw = max(2.0, min(5.5, h / 85)); body, acc, dark = c["body"], c["accent"], c["dark"]; sh = shade(body, .74); F = front_points(x, y, h, explode)
    def dot(pt, r, fill): p.ell((pt[0] - r * u, pt[1] - r * u, pt[0] + r * u, pt[1] + r * u), fill, lw * .7, o)
    def B(a0, b0, a1, b1, dx=0, dy=0): return (x + (a0 + dx) * u, y + (b0 + dy) * u, x + (a1 + dx) * u, y + (b1 + dy) * u)
    e = explode; ly = 9 * e
    for s, hip, knee in ((-1, F["hipL"], F["kneeL"]), (1, F["hipR"], F["kneeR"])):
        ank = (knee[0] + s * .5 * u, knee[1] + 20 * u); p.limb([hip, knee, ank], body if s < 0 else sh, 7.4 * u, lw, o); dot(hip, 3.3, acc); dot(knee, 2.9, acc)
        p.rbox((ank[0] - 6.5 * u, ank[1] - .5 * u, ank[0] + 6.5 * u, ank[1] + 4.5 * u), 2 * u, dark, lw, o)
    p.rbox(B(-10.5, -50, 10.5, -43), 3 * u, dark, lw, o)
    for s, a, b, d in ((-1, F["shL"], F["elL"], F["handL"]), (1, F["shR"], F["elR"], F["handR"])):
        p.limb([a, b, d], body if s < 0 else sh, 6 * u, lw, o); dot(a, 3.5, acc); dot(b, 2.6, acc); dot(d, 3.1, dark)
    p.rbox(B(-3, -83, 3, -76), 1 * u, dark, lw, o)
    T4 = B(-15, -79, 15, -49); p.rbox(T4, 5 * u, body, lw, o)
    p.inside([(T4[0], T4[1]), (T4[2], T4[1]), (T4[2], T4[3]), (T4[0], T4[3])], [([(x + 7 * u, T4[1] + 3 * u), (x + 13.6 * u, T4[1] + 3 * u), (x + 13.6 * u, T4[3] - 3 * u), (x + 5 * u, T4[3] - 3 * u)], sh)])
    p.rbox(T4, 5 * u, None, lw, o)
    p.rbox(B(-8, -72, 8, -60), 2.5 * u, dark, lw * .7, o)
    for i in range(3): p.ell(B(-5.5 + i * 4.2, -67.6, -2.7 + i * 4.2, -64.8), mix(dark, c["eye"], chest if i != 1 else chest * .6), 0)
    hy = -13 * e
    if c.get("antenna"): p.line([(x, y + (-99 + hy) * u), (x, y + (-107 + hy) * u)], o, lw); dot((x, y + (-107.5 + hy) * u), 2, acc)
    Hb = B(-11.5, -99, 11.5, -82, dy=hy); p.rbox(Hb, 5.5 * u, body, lw, o); p.rbox(B(-8.5, -95.5, 8.5, -86.5, dy=hy), 3.5 * u, dark, lw * .7, o)
    for s in (-1, 1): p.ell(B(s * 4.2 - 1.9, -92.9, s * 4.2 + 1.9, -89.1, dy=hy), c["eye"], 0)
    return F


def dog(p, x, y, s, ph=0.0, face=1, c=DOGC, amp=1.0):
    """A four-legged robot from the side, feet on y, centred on x; s is the size (its body is 68*s long). ph: the trot's phase."""
    o = c.get("out", OUT); lw = max(1.8, min(5, s * 1.05)); body, acc, dark = c["body"], c["accent"], c["dark"]; sh = shade(body, .72)
    P = lambda a, b: (x + face * a * s, y + b * s)

    def leg(hx, off, col, jc):
        w = ph + off; th = math.radians(-25 + 15 * amp * math.sin(w)); kn = math.radians(50 + 20 * amp * max(0, math.cos(w)))
        k = (hx + 15 * math.sin(th), -31 + 15 * math.cos(th)); f = (k[0] + 16.5 * math.sin(th + kn), k[1] + 16.5 * math.cos(th + kn)); f = (f[0], min(f[1], -2.4))
        p.limb([P(hx, -31), P(*k), P(*f)], col, 5.2 * s, lw, o)
        for q, r, fc in ((P(hx, -31), 3.6, jc), (P(*k), 2.7, jc), (P(*f), 2.6, dark)): p.ell((q[0] - r * s, q[1] - r * s, q[0] + r * s, q[1] + r * s), fc, lw * .7, o)
    leg(25, math.pi, sh, shade(acc, .75)); leg(-25, 0, sh, shade(acc, .75))
    a, b = P(-34, -41), P(34, -24); bx = (min(a[0], b[0]), a[1], max(a[0], b[0]), b[1]); p.rbox(bx, 5 * s, body, lw, o)
    p.inside([(bx[0], bx[1]), (bx[2], bx[1]), (bx[2], bx[3]), (bx[0], bx[3])], [([(bx[0] + 5 * s, bx[3] - 6 * s), (bx[2] - 5 * s, bx[3] - 6 * s), (bx[2] - 5 * s, bx[3]), (bx[0] + 5 * s, bx[3])], sh)]); p.rbox(bx, 5 * s, None, lw, o)
    a, b = P(-9, -46), P(7, -41); p.rbox((min(a[0], b[0]), a[1], max(a[0], b[0]), b[1]), 1.5 * s, dark, lw * .8, o)
    a, b = P(31, -44), P(46, -27); p.rbox((min(a[0], b[0]), a[1], max(a[0], b[0]), b[1]), 4 * s, dark, lw, o)
    for dy in (-38.5, -33):
        e = P(42, dy); p.ell((e[0] - 1.7 * s, e[1] - 1.7 * s, e[0] + 1.7 * s, e[1] + 1.7 * s), acc if "out" not in c else c["accent"], 0)
    leg(25, 0, body, acc); leg(-25, math.pi, body, acc)


def hand(p, x, y, s, curl=0.3, c=HANDC, thing=None, spin=0.0, wig=0.0):
    """A robot hand, palm towards us, wrist at (x, y), fingers up; s is the size (the palm is 92*s wide). curl 0 (open) to 1 (closed).
    thing: None, "block" or "cube" (a 3x3 puzzle cube), held in the fingers and turned by spin degrees."""
    o = OUT; lw = max(2.2, min(5.5, s * 2.1)); body, acc, dark = c["body"], c["accent"], c["dark"]; sh = shade(body, .74)
    P = lambda a, b: (x + a * s, y + b * s)
    p.rbox((x - 30 * s, y - 6 * s, x + 30 * s, y + 96 * s), 8 * s, dark, lw, o)
    for dx in (-14, 0, 14): p.line([P(dx, 10), P(dx, 92)], shade(dark, 1.5), 2.2 * s)
    p.rbox((x - 46 * s, y - 112 * s, x + 46 * s, y), 12 * s, body, lw, o)
    R = [P(-46, -112), P(46, -112), P(46, 0), P(-46, 0)]; p.inside(R, [([P(18, -100), P(46, -100), P(46, -12), P(11, -12)], sh), ([P(18, -112), P(34, -112), P(34, 0), P(10, 0)], sh)]); p.rbox((x - 46 * s, y - 112 * s, x + 46 * s, y), 12 * s, None, lw, o)
    p.rbox((x - 30 * s, y - 40 * s, x + 30 * s, y - 14 * s), 5 * s, dark, lw * .7, o)

    def finger(bx, by, fan, lens, w, cu, col, inward):
        a = math.radians(fan); pts = [P(bx, by)]; cx, cy = bx, by
        for i, L in enumerate(lens):
            bend = cu * (i + 1) * 30; a2 = a + math.radians(inward * cu * (i + 1) * 9); L2 = L * math.cos(math.radians(min(80, bend))) * .9 + L * .1
            cx += L2 * math.sin(a2); cy -= L2 * math.cos(a2); pts.append(P(cx, cy))
        p.limb(pts, col, w * s, lw, o)
        for q in pts[:-1]: p.ell((q[0] - w * .48 * s, q[1] - w * .48 * s, q[0] + w * .48 * s, q[1] + w * .48 * s), acc, lw * .7, o)
        q = pts[-1]; p.ell((q[0] - w * .36 * s, q[1] - w * .36 * s, q[0] + w * .36 * s, q[1] + w * .36 * s), dark, lw * .6, o)
    fans = (-13, -4.5, 4.5, 13)
    for i, bx in enumerate((-34, -11.5, 11.5, 34)):
        finger(bx, -112, fans[i], (40, 33, 26), 17, clamp(curl + wig * math.sin(spin * .05 + i * 1.7) * .12), body if i < 3 else sh, 1 if i < 2 else -1)
    if thing:
        cx, cy, r = x + 2 * s, y - 128 * s, 34 * s; a = math.radians(spin)
        Q = [(cx + r * 1.38 * math.cos(a + math.pi / 4 + i * math.pi / 2), cy + r * 1.38 * math.sin(a + math.pi / 4 + i * math.pi / 2)) for i in range(4)]
        if thing == "block":
            p.poly(Q, "#d9a441", lw, o); p.inside(Q, [([Q[1], Q[2], (cx, cy)], shade("#d9a441", .78))]); p.poly(Q, None, lw, o)
            p.ell((cx - r * .3, cy - r * .3, cx + r * .3, cy + r * .3), "#7a2a22", lw * .6, o)
        else:
            cols = ("#d8423a", "#f3ead8", "#3d6a9c", "#f2b04a", "#7fc96a", "#f3ead8", "#f08a3c", "#3d6a9c", "#d8423a"); p.poly(Q, "#1c1a1c", lw, o)
            ux = ((Q[1][0] - Q[0][0]) / 3, (Q[1][1] - Q[0][1]) / 3); vx = ((Q[3][0] - Q[0][0]) / 3, (Q[3][1] - Q[0][1]) / 3)
            for i in range(3):
                for j in range(3):
                    g = lambda a_, b_: (Q[0][0] + ux[0] * (i + a_) + vx[0] * (j + b_), Q[0][1] + ux[1] * (i + a_) + vx[1] * (j + b_))
                    p.poly([g(.1, .1), g(.9, .1), g(.9, .9), g(.1, .9)], cols[(i * 3 + j) % 9], 0)
    finger(52, -52, 58, (36, 30), 19, clamp(curl * .8 + .15), body, -3.2)


def arm_points(x, y, s, a, face=1):
    a1 = math.radians(a[0]); a2 = a1 + math.radians(a[1]); a3 = a2 + math.radians(a[2]); S = (x, y - 31 * s)
    E = (S[0] + face * 62 * s * math.sin(a1), S[1] - 62 * s * math.cos(a1)); Wp = (E[0] + face * 56 * s * math.sin(a2), E[1] - 56 * s * math.cos(a2))
    Tp = (Wp[0] + face * 22 * s * math.sin(a3), Wp[1] - 22 * s * math.cos(a3)); return S, E, Wp, Tp, a3


def arm(p, x, y, s, a=(-25, 80, 50), grip=0.5, c=FOLLOW, face=1, handle=False):
    """A small table arm standing on (x, y): a base, three links, and a gripper (or, with handle, the grip a person holds).
    a: the three joint angles in degrees (0, 0, 0 points straight up; positive leans the way it faces). Returns the tip."""
    o = OUT; lw = max(2.2, min(5, s * 2.2)); body, acc, dark = c["body"], c["accent"], c["dark"]; sh = shade(body, .74)
    S, E, Wp, Tp, a3 = arm_points(x, y, s, a, face)
    p.rbox((x - 26 * s, y - 13 * s, x + 26 * s, y), 3 * s, dark, lw, o); p.rbox((x - 15 * s, y - 31 * s, x + 15 * s, y - 13 * s), 3 * s, sh, lw, o)
    p.limb([S, E], body, 14 * s, lw, o); p.limb([E, Wp], body, 12 * s, lw, o); p.limb([Wp, Tp], sh, 10 * s, lw, o)
    for q, r in ((S, 10), (E, 8.6), (Wp, 7.2)):
        p.ell((q[0] - r * s, q[1] - r * s, q[0] + r * s, q[1] + r * s), acc, lw, o); p.ell((q[0] - r * .34 * s, q[1] - r * .34 * s, q[0] + r * .34 * s, q[1] + r * .34 * s), body, 0)
    if handle:
        hx, hy = Tp[0] + face * 12 * s * math.sin(a3), Tp[1] - 12 * s * math.cos(a3); p.ell((hx - 11 * s, hy - 11 * s, hx + 11 * s, hy + 11 * s), None, lw * 2.6, o); p.ell((hx - 11 * s, hy - 11 * s, hx + 11 * s, hy + 11 * s), None, lw * 1.3, dark)
        return (hx, hy)
    ends = []
    for sg in (-1, 1):
        b = a3 + sg * math.radians(10 + grip * 24); q = (Tp[0] + face * 24 * s * math.sin(b), Tp[1] - 24 * s * math.cos(b)); p.limb([Tp, q], dark, 5.5 * s, lw * .8, o); ends.append(q)
    return ((ends[0][0] + ends[1][0]) / 2, (ends[0][1] + ends[1][1]) / 2)


def tote(p, x, y, w=120, h=78, color="#3d6a9c"):
    """A plastic tote (a warehouse box), centred on x, bottom on y."""
    p.poly([(x - w / 2, y - h), (x + w / 2, y - h), (x + w * .44, y), (x - w * .44, y)], color, 3.5); p.rect((x - w * .56, y - h - 9, x + w * .56, y - h + 5), shade(color, .78), 3.5)
    p.rbox((x - w * .16, y - h * .62, x + w * .16, y - h * .44), 4, shade(color, .6), 0)


def sheet():
    im = Image.new("RGB", (1920, 1080), (30, 25, 22)); text(im, 60, 58, "The Life of a Robot: the machines", 44, "old", "#e8dcc0", "lm")
    text(im, 1860, 62, "ORIGINAL DESIGNS  ·  NO LIKENESSES  ·  NO LOGOS", 22, "serif", "#a89a80", "rm", 6)
    d = ImageDraw.Draw(im)
    for x0, x1 in ((20, 700), (712, 1210), (1222, 1900)): d.rectangle([x0, 110, x1, 600], fill=(46, 38, 33), outline=(90, 76, 62), width=2)
    for x0, x1 in ((20, 520), (532, 1110), (1122, 1900)): d.rectangle([x0, 612, x1, 1060], fill=(46, 38, 33), outline=(90, 76, 62), width=2)
    with Pen((20, 110, 1900, 1060)).on(im) as p:
        robot_front(p, 150, 540, 380); robot_side(p, 350, 540, 380, walk_pose(.9)); robot_side(p, 560, 540, 380, KNEEL)
        robot_front(p, 840, 540, 380, PLAIN); robot_side(p, 1050, 540, 380, walk_pose(2.2, **CARRY), c=PLAIN)
        robot_side(p, 1360, 540, 380, walk_pose(.9), c=WIRE); dog(p, 1680, 520, 3.4, 1.0, c=DOGW)
        dog(p, 270, 1000, 5.2, .8)
        hand(p, 700, 900, 1.25, .25); hand(p, 950, 900, 1.25, .55, thing="cube", spin=12)
        arm(p, 1330, 1010, 2.3, (-30, 85, 40), c=LEAD, handle=True); arm(p, 1640, 1010, 2.3, (-30, 85, 40), .6, c=FOLLOW)
    for x, y, s in ((360, 575, "THE HERO (invented)"), (960, 575, "A PLAIN HUMANOID"), (1560, 575, "SIMULATED COPIES"), (270, 1038, "A ROBOT DOG"),
                    (820, 1038, "A ROBOT HAND, with a puzzle cube"), (1510, 1038, "A TABLE ARM: leader (handle) and follower (gripper)")):
        text(im, x, y, s, 22, "serif", "#a89a80", "mm", 2)
    return im
