"""Acting: an Actor wraps a character's movable parts and gives it things to do, timed in seconds.

    luna = story.cast("luna")
    luna.place(0, (-5, -1.5), facing=90)
    luna.walk_to(T["n1"], T["n1"] + 3, (0, -1.5))
    luna.say("l1"); luna.express(T["l1"], "happy"); luna.wave(T["l1"], T["l1"] + 1.5)

Facing is in degrees: 0 looks at the camera side (-Y), 90 looks right (+X), 180 looks away, -90 looks left.
Call things in time order for each actor; it remembers where it stands and which way it faces.
"""
import array, math, random, wave
import bpy
from .kit import loc, rot, scl, F, link, _st

MOODS = {   # eye scale, mouth scale, brow tilt (degrees, outer end up is positive)
    "neutral": ((1, 1, 1), (1, 1, 1), 0),
    "happy": ((1.05, 1, 0.62), (1.55, 1, 0.9), 6),
    "surprised": ((1.25, 1, 1.3), (0.65, 1, 2.6), 10),
    "sad": ((1, 1, 0.85), (0.75, 1, 0.8), -20),
    "angry": ((1.05, 1, 0.72), (0.9, 1, 0.8), 22),
    "sleepy": ((1, 1, 0.35), (0.8, 1, 0.8), -6),
}


def envelope(path, fps):
    """Loudness of a voice recording for each film frame, 0..1 - used to open a mouth in time with speech."""
    with wave.open(path, "rb") as w:
        n, sr, width, ch = w.getnframes(), w.getframerate(), w.getsampwidth(), w.getnchannels(); data = w.readframes(n)
    if width != 2: return []
    s = array.array("h", data)[::ch]; hop = max(1, int(sr / fps)); out = []
    for i in range(0, len(s), hop):
        chunk = s[i:i + hop:4]; out.append(math.sqrt(sum(x * x for x in chunk) / max(1, len(chunk))))
    m = max(out) if out else 1
    return [min(1.0, (v / m) ** 0.6) if m else 0 for v in out]


class Actor:
    def __init__(self, kind, root, head=None, arms=None, forearms=None, legs=None, shins=None, eyes=(), brows=(), mouth=None,
                 tail=None, arm_rest=0.0, arm_up=-165.0, arm_tilt=None, hip=None, thigh=None, hand=None):
        self.hip = hip; self.thigh = thigh; self.hand = hand; self.sockets = {}; self.held = {}
        self.kind = kind; self.root = root; self.head = head; self.arms = arms or {}; self.forearms = forearms or {}
        self.legs = legs or {}; self.shins = shins or {}; self.eyes = list(eyes); self.brows = list(brows); self.mouth = mouth; self.tail = tail
        self.arm_rest = arm_rest; self.arm_up = arm_up; self.arm_tilt = arm_tilt or {"L": 0.0, "R": 0.0}
        self.story = None; self.pos = (root.location.x, root.location.y); self.z0 = root.location.z; self.facing = 0.0
        self.eye_base = [tuple(e.scale) for e in self.eyes]; self.mouth_base = tuple(mouth.scale) if mouth else (1, 1, 1)
        self.brow_base = [b.rotation_euler.y for b in self.brows]
        self.moods = [(-1e9, "neutral")]; self.rnd = random.Random(hash(root.name) % 1000)

    # ---- where it is
    def place(self, t, xy, facing=None):
        self.pos = tuple(xy); loc(self.root, t, (xy[0], xy[1], self.z0))
        if facing is not None:
            self.facing = float(facing); rot(self.root, t, self.facing)
        return self

    def face(self, t, degrees, dur=0.35):
        """Turn to a facing, the short way round, finishing at time t + dur."""
        rot(self.root, t, self.facing)
        self.facing += ((degrees - self.facing + 180) % 360) - 180
        rot(self.root, t + dur, self.facing)
        return self

    def face_to(self, t, xy, dur=0.35):
        dx, dy = xy[0] - self.pos[0], xy[1] - self.pos[1]
        return self.face(t, math.degrees(math.atan2(dx, -dy)), dur) if abs(dx) + abs(dy) > 1e-4 else self

    def walk_to(self, t0, t1, xy, face_after=None):
        """Travel from where it stands to xy between t0 and t1, turning to face the way it goes."""
        self.face_to(t0, xy, min(0.3, (t1 - t0) / 3))
        loc(self.root, t0, (*self.pos, self.z0)); loc(self.root, t1, (xy[0], xy[1], self.z0))
        self._stride(t0, t1); self.pos = tuple(xy)
        if face_after is not None: self.face(t1 - 0.05, face_after)
        return self

    def _key_z(self, t, dz):
        self.root.location.z = self.z0 + dz; self.root.keyframe_insert("location", index=2, frame=F(t))

    def _stride(self, t0, t1):
        period = {"cat": 0.5, "robot": 0.7}.get(self.kind, 0.95); t = t0; step = 1 / 12
        while t <= t1 + 1e-6:
            fade = max(0.0, min(1.0, (t - t0) / 0.2, (t1 - t) / 0.2)); ph = 2 * math.pi * (t - t0) / period; s = math.sin(ph) * fade
            if self.legs and self.kind != "cat":
                rot(self.legs["L"], t, -30 * s, 0); rot(self.legs["R"], t, 30 * s, 0)
                if self.shins:
                    rot(self.shins["L"], t, 38 * max(0, math.cos(ph)) * fade, 0); rot(self.shins["R"], t, 38 * max(0, -math.cos(ph)) * fade, 0)
                for n, sign in (("L", 1), ("R", -1)):
                    if n in self.arms: rot(self.arms[n], t, self.arm_rest + 24 * s * sign, 0)
                self._key_z(t, 0.03 * abs(math.sin(ph)) * fade)
            elif self.kind == "cat":
                for n, sign in (("FL", 1), ("BR", 1), ("FR", -1), ("BL", -1)):
                    if n in self.legs: rot(self.legs[n], t, 28 * s * sign, 0)
                if self.tail: rot(self.tail, t, 14 * math.sin(ph * 0.5) * fade, 1)
                self._key_z(t, 0.012 * abs(math.sin(ph)) * fade)
            elif self.kind == "robot":
                if self.head: rot(self.head, t, 5 * s, 1)
                rot(self.root, t, -5 * fade, 0)
            else:
                rot(self.root, t, 3.5 * s, 1); self._key_z(t, 0.035 * abs(math.sin(ph)) * fade)
            t += step
        return self

    # ---- gestures
    def wave(self, t0, t1, arm="R"):
        a = self.arms.get(arm)
        if a is None: return self
        tilt = self.arm_tilt.get(arm, 0.0); rot(a, t0, self.arm_rest, 0); rot(a, t0 + 0.3, self.arm_up, 0); t = t0 + 0.3; k = 0
        while t < t1 - 0.3:
            rot(a, t, tilt + (20 if k % 2 else -20), 1); t += 0.28; k += 1
        rot(a, t1 - 0.3, tilt, 1); rot(a, t1 - 0.3, self.arm_up, 0); rot(a, t1, self.arm_rest, 0)
        return self

    def raise_arm(self, t, arm="R", degrees=None, dur=0.4):
        a = self.arms.get(arm)
        if a is not None:
            rot(a, t, a.rotation_euler.x * 180 / math.pi, 0); rot(a, t + dur, self.arm_up if degrees is None else degrees, 0)
        return self

    def lower_arm(self, t, arm="R", dur=0.4):
        return self.raise_arm(t, arm, self.arm_rest, dur)

    def nod(self, t, times=2):
        part, axis = (self.head, 0) if self.head else (self.root, 0)
        for k in range(times):
            rot(part, t + k * 0.36, 0, axis); rot(part, t + k * 0.36 + 0.18, 14 if self.head else 5, axis)
        rot(part, t + times * 0.36, 0, axis)
        return self

    def shake(self, t, times=2):
        if self.head:
            for k in range(times * 2): rot(self.head, t + k * 0.2, 16 if k % 2 else -16, 2)
            rot(self.head, t + times * 0.4, 0, 2)
        return self

    def look_at(self, t, xy, dur=0.3):
        """Turn just the head towards a spot (up to 70 degrees from the body)."""
        if not self.head: return self
        want = math.degrees(math.atan2(xy[0] - self.pos[0], -(xy[1] - self.pos[1]))); rel = ((want - self.facing + 180) % 360) - 180
        rot(self.head, t, self.head.rotation_euler.z * 180 / math.pi, 2); rot(self.head, t + dur, max(-70, min(70, rel)), 2)
        return self

    def look_ahead(self, t, dur=0.3):
        if self.head:
            rot(self.head, t, self.head.rotation_euler.z * 180 / math.pi, 2); rot(self.head, t + dur, 0, 2)
        return self

    def jump(self, t, height=0.25, dur=0.45):
        self._key_z(t, 0); self._key_z(t + dur / 2, height); self._key_z(t + dur, 0)
        return self

    # ---- sitting, crouching, carrying
    def _bend(self, t, thigh_deg, shin_deg, dz, dur):
        for n in ("L", "R"):
            if n in self.legs and n in self.shins:
                rot(self.legs[n], t, math.degrees(self.legs[n].rotation_euler.x), 0); rot(self.legs[n], t + dur, thigh_deg, 0)
                rot(self.shins[n], t, math.degrees(self.shins[n].rotation_euler.x), 0); rot(self.shins[n], t + dur, shin_deg, 0)
        self._key_z(t, self.root.location.z - self.z0); self._key_z(t + dur, dz)
        return self

    def crouch(self, t, dur=0.35):
        """Bend the knees and drop down (people); others just dip."""
        return self._bend(t, -62, 115, -(self.thigh or 0.06) * 0.93 if self.kind == "person" else -0.05, dur)

    def sit(self, t, seat=0.45, dur=0.5):
        """Sit on something `seat` metres high (a chair or bench is about 0.45, a bed 0.5). Face away from it first."""
        return self._bend(t, -88, 88, -max(0.0, (self.hip or seat) - seat - 0.03) if self.kind == "person" else -0.04, dur)

    def stand(self, t, dur=0.4):
        return self._bend(t, 0, 0, 0, dur)

    def _socket(self, arm):
        if arm not in self.sockets:
            part = self.forearms.get(arm) or self.arms[arm]
            e = link(bpy.data.objects.new(f"{self.root.name}_Hand_{arm}", None)); e.parent = part; e.empty_display_size = 0.03
            e.location = (0, -0.04, -(self.hand or 0.25)); self.sockets[arm] = e
        return self.sockets[arm]

    def hold(self, t, thing, arm="R", carry=True):
        """Take `thing` (any object) into a hand at time t; it then follows that hand until release()."""
        thing.keyframe_insert("location", frame=F(t))
        con = thing.constraints.new('COPY_LOCATION'); con.target = self._socket(arm); con.name = "Held_by_" + self.root.name
        con.influence = 0.0; con.keyframe_insert("influence", frame=F(t)); con.influence = 1.0; con.keyframe_insert("influence", frame=F(t + 0.15))
        self.held[thing.name] = (con, arm)
        if carry and arm in self.arms:
            rot(self.arms[arm], t, math.degrees(self.arms[arm].rotation_euler.x), 0); rot(self.arms[arm], t + 0.35, -40 if arm in self.forearms else -70, 0)
            if arm in self.forearms: rot(self.forearms[arm], t, 0, 0); rot(self.forearms[arm], t + 0.35, -55, 0)
        return self

    def release(self, t, thing, at=None):
        """Let go of `thing` at time t; `at` = (x, y, z) is where it ends up (for example on a table)."""
        con, arm = self.held.pop(thing.name)
        con.influence = 1.0; con.keyframe_insert("influence", frame=F(t)); con.influence = 0.0; con.keyframe_insert("influence", frame=F(t + 0.15))
        if at is not None:
            thing.location = at; thing.keyframe_insert("location", frame=F(t + 0.15))
        if arm in self.arms:
            rot(self.arms[arm], t + 0.1, math.degrees(self.arms[arm].rotation_euler.x), 0); rot(self.arms[arm], t + 0.5, self.arm_rest, 0)
            if arm in self.forearms: rot(self.forearms[arm], t + 0.1, math.degrees(self.forearms[arm].rotation_euler.x), 0); rot(self.forearms[arm], t + 0.5, 0, 0)
        return self

    def pick_up(self, t, thing, arm="R"):
        """Turn to `thing`, bend down, take it at time t + 0.4, and stand up carrying it."""
        self.face_to(t - 0.35, (thing.location.x, thing.location.y), 0.3); self.crouch(t, 0.35)
        if arm in self.arms: rot(self.arms[arm], t, self.arm_rest, 0); rot(self.arms[arm], t + 0.35, -55, 0)
        self.hold(t + 0.4, thing, arm, carry=False); self.stand(t + 0.55, 0.4)
        if arm in self.arms:
            rot(self.arms[arm], t + 0.95, -40 if arm in self.forearms else -70, 0)
            if arm in self.forearms: rot(self.forearms[arm], t + 0.55, 0, 0); rot(self.forearms[arm], t + 0.95, -55, 0)
        return self

    def give(self, t, thing, other, arm="R"):
        """Hand `thing` over to another actor at time t."""
        self.release(t, thing); other.hold(t, thing, arm)
        return self

    def point_at(self, t0, t1, xy=None, arm="R"):
        if xy is not None: self.face_to(t0 - 0.3, xy, 0.3)
        a = self.arms.get(arm)
        if a is not None:
            rot(a, t0, self.arm_rest, 0); rot(a, t0 + 0.3, -88, 0); rot(a, t1 - 0.3, -88, 0); rot(a, t1, self.arm_rest, 0)
        return self

    def clap(self, t0, t1):
        for n, sign in (("L", 1), ("R", -1)):
            a = self.arms.get(n)
            if a is None: continue
            rot(a, t0, self.arm_rest, 0); rot(a, t0 + 0.25, -62, 0); t = t0 + 0.25; k = 0; tilt = self.arm_tilt.get(n, 0.0)
            while t < t1 - 0.25:
                rot(a, t, tilt + sign * (-22 if k % 2 else 2), 1); t += 0.16; k += 1
            rot(a, t1 - 0.25, tilt, 1); rot(a, t1 - 0.25, -62, 0); rot(a, t1, self.arm_rest, 0)
            if n in self.forearms:
                rot(self.forearms[n], t0, 0, 0); rot(self.forearms[n], t0 + 0.25, -60, 0); rot(self.forearms[n], t1 - 0.25, -60, 0); rot(self.forearms[n], t1, 0, 0)
        return self

    def dance(self, t0, t1):
        t = t0; k = 0
        while t < t1 - 0.4:
            self.jump(t, 0.12, 0.4); rot(self.root, t, self.facing + (14 if k % 2 else -14), 2)
            for n, up in (("L", k % 2 == 0), ("R", k % 2 == 1)):
                if n in self.arms: rot(self.arms[n], t, self.arm_up if up else self.arm_rest, 0)
            t += 0.42; k += 1
        rot(self.root, t1, self.facing, 2)
        for n in self.arms: rot(self.arms[n], t1, self.arm_rest, 0)
        return self

    # ---- face and voice
    def express(self, t, mood, dur=0.2):
        """Change expression: neutral, happy, surprised, sad, angry, sleepy."""
        eye_s, mouth_s, brow = MOODS[mood]; prev = MOODS[self.moods[-1][1]]
        for e, base in zip(self.eyes, self.eye_base):
            scl(e, t, tuple(b * p for b, p in zip(base, prev[0]))); scl(e, t + dur, tuple(b * p for b, p in zip(base, eye_s)))
        if self.mouth:
            scl(self.mouth, t, tuple(b * p for b, p in zip(self.mouth_base, prev[1]))); scl(self.mouth, t + dur, tuple(b * p for b, p in zip(self.mouth_base, mouth_s)))
        for i, (b, base) in enumerate(zip(self.brows, self.brow_base)):
            sign = 1 if i == 0 else -1
            rot(b, t, math.degrees(base) + sign * prev[2], 1); rot(b, t + dur, math.degrees(base) + sign * brow, 1)
        self.moods.append((t + dur, mood))
        return self

    def _mood_at(self, t):
        m = "neutral"
        for mt, name in self.moods:
            if mt <= t: m = name
        return MOODS[m]

    def say(self, line_id, nod=True):
        """Move the mouth in time with a voice line (and bob the head a little)."""
        st = self.story; t0, d = st.T[line_id], st.D[line_id]; line = next(l for l in st.lines if l["id"] == line_id)
        env = envelope(line["file"], st.fps); shape = self._mood_at(t0)[1]; base = tuple(b * p for b, p in zip(self.mouth_base, shape))
        if self.mouth:
            scl(self.mouth, t0 - 0.05, base)
            for i in range(0, len(env), 2):
                v = env[i]; scl(self.mouth, t0 + i / st.fps, (base[0] * (1 + 0.25 * v), base[1], base[2] * (1 + 2.6 * v)))
            scl(self.mouth, t0 + d + 0.08, base)
        part = self.head or self.root
        if nod and part is not None and self.kind != "cat":
            t = t0; k = 0
            while t < t0 + d:
                rot(part, t, (4 if k % 2 else -1) if self.head else (1.5 if k % 2 else -1.5), 0 if self.head else 1); t += 0.33; k += 1
            rot(part, t0 + d + 0.1, 0, 0 if self.head else 1)
        return self

    def finalize(self, end):
        """Called once at the end: add natural blinking for the whole film."""
        if not self.eyes: return
        t = self.rnd.uniform(1.0, 3.0)
        while t < end:
            m = self._mood_at(t)[0]
            for e, base in zip(self.eyes, self.eye_base):
                full = tuple(b * p for b, p in zip(base, m))
                scl(e, t - 0.07, full); scl(e, t, (full[0], full[1], full[2] * 0.08)); scl(e, t + 0.09, full)
            t += self.rnd.uniform(2.2, 5.0)
