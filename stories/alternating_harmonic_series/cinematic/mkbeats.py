# Writes stories/alternating_harmonic_series/cinematic/src/beats.json from the script below, spacing the cues from the real line lengths
# (build/voice/manifest.json, written by `cine <name> audio`). Run again after any change to the words.
import json, os, sys
ROOT = '/home/owner/robotics/repos/story-forge/stories/alternating_harmonic_series'
GAP, LEAD, TAIL = 0.9, 0.7, 0.8
# shot, [ (id, text, gap_before or None, hold_after extra) ], tail
SHOTS = [
 ('pond', [('a1', "Here is an old puzzle about adding."),
           ('a2', "Start with one. Add a half. Add a third. Add a quarter. And never stop."),
           ('a3', "A sum that goes on for ever is called a series. This one is the harmonic series.")], {'lead': 1.4}),
 ('harmonic', [('b1', "Picture each number as a hop along a log. Every hop is shorter than the one before."),
           ('b2', "So surely the frog slows to a stop?"),
           ('b3', "No. Slowly, it passes two. Later, three. Given enough hops, it passes any mark you choose."),
           ('b4', "The total grows for ever. We say the series diverges.")], {'tail': 1.2}),
 ('alternating', [('c1', "Now change one thing. Take turns."),
           ('c2', "Forward one. Back a half. Forward a third. Back a quarter."),
           ('c3', "This is the alternating harmonic series. Its total zig-zags, closing in on one spot."),
           ('c4', "It settles. We say the series converges."),
           ('c5', "The spot is the natural logarithm of two.")], {}),
 ('paper', [('d1', "But how can we be sure it settles?"),
           ('d2', "A paper by Ravi Kashyap proves it in small, simple steps.")], {'tail': 1.3}),
 ('pairs', [('e1', "Step one. Take the hops two at a time."),
           ('e2', "Forward one, back a half: you end a half ahead."),
           ('e3', "The next pair gains a twelfth. The next, a thirtieth. Every pair is a small gain."),
           ('e4', "So, pair by pair, the total only goes up.")], {}),
 ('bound', [('f1', "Step two. Compare each gain with one over an odd number, squared."),
           ('f2', "A half is less than one. A twelfth is less than a ninth. A thirtieth is less than a twenty-fifth.")], {}),
 ('basel', [('g1', "Those have a known total. Add one over every square, and you get pi squared over six. That is the famous Basel problem."),
           ('g2', "Take out the even squares, a quarter of the total, and the odd ones are left: pi squared over eight.")], {}),
 ('wall', [('h1', "So, pair by pair, the total always climbs, yet it can never pass that wall."),
           ('h2', "Something that only goes up, and cannot pass a wall, has to settle. That is the proof.")], {'tail': 1.3}),
 ('more', [('i1', "The method gives more. Split each gain a different way, and new sums appear, with exact answers made from pi and logarithms."),
           ('i2', "The same trick works on a famous series for pi.")], {}),
 ('names', [('i3', "In all: one helper result, two main results, and twelve more that follow from them."),
           ('i4', "The paper calls them the Lone Ranger, the Two Smoking Barrels, and the Dirty Dozen.")], {'tail': 1.3}),
 ('numbers', [('j1', "The author also checks one new sum on a computer."),
           ('j2', "After one term, the gap to the exact answer is about eight hundredths."),
           ('j3', "After a hundred terms, about one hundred-thousandth."),
           ('j4', "After a hundred and forty-three million terms, far smaller still."),
           ('j5', "Closer and closer to zero, but never zero.")], {}),
 ('monster', [('k1', "The paper is about teaching, too. It says a monster is anything we do not know well."),
           ('k2', "A wall of symbols can be a monster. So show every step."),
           ('k3', "Mathematics without the steps, it says, is like a treasure hunt without the clues."),
           ('k4', "Get confused. Get frustrated. But please, do not panic.")], {}),
 ('lost', [('l1', "It ends with a worry. The author could not easily find these simple results anywhere."),
           ('l2', "With so much being written, some knowledge may be getting lost, or just harder to find, which is often the same thing."),
           ('l3', "Its remedy: fewer, carefully chosen words, so that even a title can help us find what was lost.")], {}),
 ('end', [('m1', "Only upward. Never past the wall. That is how the alternating harmonic series settles down.")], {'tail': 5.5}),
]
man = {}
p = os.path.join(ROOT, 'build', 'voice', 'manifest.json')
if os.path.exists(p):
    for n in json.load(open(p)): man[n['text']] = n['d']
cues, nar, ids = {}, [], []; t = 0.0; missing = 0
for name, lines, o in SHOTS:
    cues[name] = round(t, 2); t += o.get('lead', LEAD)
    for k, (lid, text) in enumerate(lines):
        if k: t += GAP
        d = man.get(text)
        if d is None: d = len(text) / 12.0; missing += 1
        cues[name + '-' + lid] = round(t, 2); nar.append({'at': name + '-' + lid, 'text': text}); ids.append(lid)
        print(f'{lid:4s} {t:7.2f} {d:5.2f}  {text[:70]}')
        t += d
    t += o.get('tail', TAIL)
dur = round(t + 0.05, 1)
b = {'title': 'The Frog That Settles: the Alternating Harmonic Series', 'duration': dur, 'fps': 24, 'cues': cues, 'ids': ids, 'narration': nar,
     'fadeIn': 1.0, 'fadeOut': 2.5, 'subtitles': True, 'style': 'painted', 'poster': round(cues['alternating'] + 20, 1),
     'voice': {'engine': 'piper', 'voice': 'en_US-ryan-medium', 'stretch': 1.15, 'pitch': 1.0}, 'mix': {'voice': 1.0, 'music': 1.0, 'effects': 1.0}}
json.dump(b, open(os.path.join(ROOT, 'cinematic', 'src', 'beats.json'), 'w'), indent=2)
print('duration', dur, 'lines without a measured length:', missing)
