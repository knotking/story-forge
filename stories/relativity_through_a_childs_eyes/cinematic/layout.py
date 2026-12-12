# Lays the narration out in time from the measured line lengths and writes src/beats.json.
# Cues: <scene> is where a scene starts, <scene>-s<k> where its k-th line starts. Run `cine relativity_through_a_childs_eyes audio`
# first (it measures the lines into build/voice/manifest.json), then `python3 stories/relativity_through_a_childs_eyes/cinematic/layout.py`,
# then `cine relativity_through_a_childs_eyes audio` again. Change the words here, not in beats.json: this script writes that file.
# (The pattern is the one in stories/mahabharata.) Every fact spoken here is in ../research.md with its source.
import json, os
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LEAD, GAP, TAIL = 0.7, 0.6, 0.9          # silence before a scene's first line, between its lines, and after its last
SHOTS = [
 ('title', [
  "This is Mira. She is ten, and she is on a train, with a ball and a question."]),
 # ---- part one: light and time ----
 ('ball', [
  "She rolls her ball along the aisle. To Mira, it trundles forward at a walking pace."]),
 ('farmer', [
  "But a farmer in the field sees the ball's speed and the train's speed added together. To him, that ball is flying!"]),
 ('aha', [
  "So how fast is the ball, really? Mira frowns. Then she gets it. It depends on who is watching."]),
 ('dream', [
  "In her imagination, a kindly old man with wild white hair appears beside her: Albert Einstein.",
  "When he was sixteen, he had a daydream of his own. What would he see, if he could race alongside a beam of light?"]),
 ('torch', [
  "Mira tries it with her torch. She shines it forward from the speeding train.",
  "Does the farmer see her light go faster, the way the ball did? No. That is the big surprise."]),
 ('fact', [
  "Light travels at the very same speed for everyone, however they move. It is fast enough to circle the Earth more than seven times in one second.",
  "In 1905, Einstein built a whole theory on that one stubborn fact."]),
 ('clock', [
  "But if light will not change its speed, something else has to give. So Mira draws a clock made of light: a flash bouncing between two mirrors.",
  "On the train, she sees the flash go straight up and down. Tick. Tick. Tick.",
  "The farmer sees the mirrors rushing past, so for him the same flash travels a long zigzag. A longer path, at the same speed, takes more time.",
  "Mira works it out herself. For the farmer, her moving clock ticks slower. Time itself can stretch!"]),
 ('planes', [
  "Is that real? In 1971, scientists flew atomic clocks around the world on airliners.",
  "Afterwards, they disagreed with the clocks left at home, by billionths of a second. Just what the theory said.",
  "And the satellites that guide our maps must allow for it every single day."]),
 ('limit', [
  "Could Mira ever catch her sunbeam? No. The faster a thing goes, the harder it is to push it faster still. Nothing made of stuff can reach the speed of light."]),
 ('emc', [
  "One more secret was hiding in there. E equals m c squared. It means a tiny bit of stuff holds a huge amount of energy."]),
 ('sun', [
  "Mira thinks of the Sun. So that is how it shines! Every second, it turns about four million tonnes of itself into light."]),
 # ---- part two: gravity ----
 ('trampoline', [
  "Back home, Mira wonders about gravity. She puts a heavy ball in the middle of her trampoline, and the sheet sags.",
  "Now her marbles will not roll straight. They curve around the ball, like planets around the Sun.",
  "It is only a picture, not the real thing. But Einstein's idea, finished in 1915, was just as strange. Heavy things bend space and time, and that bend is gravity."]),
 ('jump', [
  "Mira jumps. While she is in the air, falling freely, she feels no weight at all. Her marble floats beside her.",
  "Einstein had imagined that too. It was his clue to gravity."]),
 ('eclipse', [
  "If space is bent, then light should bend as well. Einstein said starlight passing close to the Sun would be nudged off its path.",
  "In 1919, astronomers travelled to an island off Africa, and to Brazil, to photograph the stars during a total eclipse. The stars beside the Sun had shifted, just as he predicted."]),
 ('stairs', [
  "Gravity bends time too. Mira carries one clock upstairs and leaves one downstairs. Upstairs, farther from the Earth, time runs a tiny bit faster.",
  "It is far too small to feel. But in 2010, scientists measured it, with two atomic clocks just a ruler's length apart in height."]),
 ('hole', [
  "And where gravity is strongest of all? A black hole: a place very far away, where space is bent so steeply that even light cannot climb out."]),
 ('closing', [
  "Einstein smiles, and fades, the way daydreams do. Mira keeps looking up.",
  "Then she asks her own next question. If space can bend, can it ripple?"]),
]
FIRST = 4.2                                                        # the title holds alone before the first line
EXTRA = {'closing': 7.0, 'aha': 0.5, 'clock': 0.8, 'emc': 0.6, 'sun': 0.5, 'jump': 0.6, 'eclipse': 0.6, 'hole': 0.8, 'limit': 0.4}   # extra hold at the end of a scene
man = os.path.join(D, 'build', 'voice', 'manifest.json')
have = {n['text']: n['d'] for n in json.load(open(man))} if os.path.exists(man) else {}
cues, nar, t, missing = {}, [], 0.0, 0
for name, lines in SHOTS:
    cues[name] = round(t, 2); t += FIRST if name == 'title' else LEAD
    for k, text in enumerate(lines):
        d = have.get(text)
        if d is None: missing += 1; d = len(text) / 12.0 + 0.4
        cues['%s-s%d' % (name, k + 1)] = round(t, 2); nar.append({'at': '%s-s%d' % (name, k + 1), 'text': text})
        t += d + (GAP if k < len(lines) - 1 else TAIL + EXTRA.get(name, 0))
dur = round(t, 1)
b = {'title': "Racing a Sunbeam: Relativity Through a Child's Eyes", 'hook': 'One question on a train, and time itself begins to stretch',
     'duration': dur, 'fps': 24, 'cues': cues, 'narration': nar,
     'fadeOut': 2.5, 'subtitles': True, 'style': 'painted', 'poster': round(cues['trampoline-s2'] + 4.0, 1),
     'voice': {'engine': 'piper', 'voice': 'en_US-ryan-medium', 'stretch': 1.3, 'pitch': 1.0}, 'mix': {'voice': 1.0, 'music': 0.8, 'effects': 0.7}}
json.dump(b, open(os.path.join(D, 'cinematic', 'src', 'beats.json'), 'w'), indent=2, ensure_ascii=False)
print('duration', dur, 'lines', len(nar), 'guessed', missing, 'words', sum(len(x.split()) for _, l in SHOTS for x in l))
for name, lines in SHOTS: print('%-13s %7.2f' % (name, cues[name]))
