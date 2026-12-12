# Lays the narration out in time from the measured line lengths and writes src/beats.json.
# Cues: <scene> is where a scene starts, <scene>-s<k> where its k-th line starts. Run `cine calculus_vs_physics audio` first (it measures
# the lines into build/voice/manifest.json), then `python3 stories/calculus_vs_physics/cinematic/layout.py`, then `cine ... audio` again.
# Change the words here, not in beats.json: this script writes that file. Every fact spoken here is recorded in ../research.md.
import json, os
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LEAD, GAP, TAIL = 0.8, 0.6, 0.8          # silence before a scene's first line, between its lines, and after its last
TITLE = 'Calculus vs Physics: Who Needs Whom?'
HOOK = 'The life story of an inseparable pair'
SHOTS = [
 ('title', [
  "This is the story of two lifelong friends, Calculus and Physics, and their long argument over who needs whom."]),
 # 1. a puzzle about motion
 ('zeno', [
  "It begins in ancient Greece, with a puzzle. Zeno argued that swift Achilles can never catch a tortoise with a head start.",
  "Each time he reaches where it was, it has crept a little further. Endless steps. How could they ever be finished?"]),
 ('archimedes', [
  "About two centuries later, Archimedes tamed a piece of the infinite.",
  "He measured the area inside a parabola by filling it with triangles, ever more of them, ever smaller."]),
 # 2. physics asks the question
 ('galileo', [
  "In the early sixteen hundreds, Galileo rolled balls down a ramp and timed them.",
  "The distance grew as the square of the time: one, four, nine, sixteen. But what is the speed at a single instant?"]),
 ('kepler', [
  "Johannes Kepler found that planets travel in ellipses, sweeping out equal areas in equal times.",
  "Faster near the Sun, slower far away. But why?"]),
 # 3. calculus is born
 ('newton', [
  "In the sixteen sixties, young Isaac Newton built the tool they needed. He called it the method of fluxions.",
  "Plot distance against time. Slide two points on the curve together, and the line through them becomes a tangent. Its slope is the speed at that instant."]),
 ('leibniz', [
  "In the sixteen seventies, Gottfried Leibniz found the same calculus on his own, and published first.",
  "He gave us the symbols we still write: d s over d t for a rate of change, and a long S for a sum.",
  "That sum adds up strips, thinner and thinner, until they give an exact area."]),
 ('feud', [
  "Their followers fought bitterly over who was first. A Royal Society committee, under its president, Newton, ruled for Newton.",
  "Historians today credit both men, working independently."]),
 # 4. the partnership
 ('principia', [
  "In sixteen eighty-seven, Newton's Principia put the idea to work. A force changes motion. Today we write: force equals mass times acceleration.",
  "And acceleration is a rate of change. Newton argued in geometry, but his law is a statement about change."]),
 ('cannon', [
  "Picture a ball fired from a mountain top. In each tiny step of time, gravity bends its velocity a little, and its velocity moves it a little.",
  "Add up the steps, and the whole path appears. Fire it fast enough, and it never lands. It is in orbit."]),
 ('lagrange', [
  "A century later, Leonhard Euler and Joseph-Louis Lagrange had rewritten mechanics as equations.",
  "Lagrange's great book of seventeen eighty-eight tells the reader: one will not find figures in this work."]),
 # 5. the quarrel
 ('quarrel', [
  "And then, they quarrelled.",
  "Physics said: you are only my tool. Calculus said: without me, you cannot even state your laws."]),
 ('berkeley', [
  "Calculus had a real weakness. In seventeen thirty-four, the philosopher George Berkeley mocked the vanishing quantities it was built on.",
  "May we not call them, he asked, the ghosts of departed quantities?"]),
 ('rigor', [
  "It took more than a century to answer him. Augustin-Louis Cauchy, and then Karl Weierstrass, rebuilt calculus on the idea of a limit.",
  "Get as close as you like, and no ghosts are needed."]),
 ('fourier', [
  "But physics kept pushing. To describe how heat spreads, Joseph Fourier built curves by adding simple waves.",
  "Asking when that is allowed made mathematicians rethink what a function really is."]),
 ('maxwell', [
  "And calculus paid physics back. In the eighteen sixties, James Clerk Maxwell wrote electricity and magnetism as equations of change.",
  "Out of the equations came a wave, travelling at the speed of light. Light itself, he concluded, is an electromagnetic wave."]),
 # 6. the twist
 ('einstein', [
  "Then, a twist. Albert Einstein had a new idea of gravity, as curved space and time. But he lacked the mathematics.",
  "His friend Marcel Grossmann showed him the curved geometry of Bernhard Riemann, and the tensor calculus built on it.",
  "It was mathematics made decades earlier, with no thought of gravity. In nineteen fifteen, it became general relativity."]),
 ('quantum', [
  "And in nineteen twenty-six, Erwin Schrödinger wrote the law of the atom. It was, once again, a differential equation: a wave that changes in time."]),
 # 7. the verdict
 ('verdict', [
  "So, who needs whom? Physics keeps asking questions that calculus must grow to answer. Calculus keeps building tools before physics knows it needs them.",
  "Neither is the servant. Each keeps handing the other its next problem."]),
]
CHAPTERS = ('zeno', 'galileo', 'newton', 'principia', 'quarrel', 'einstein', 'verdict')   # these scenes open with a chapter card
FIRST = 4.4                                                        # the title holds alone before the first line
EXTRA = {'verdict': 6.0, 'cannon': 1.0, 'quarrel': 0.6, 'berkeley': 0.6, 'kepler': 0.5}   # extra hold at the end of a scene
man = os.path.join(D, 'build', 'voice', 'manifest.json')
have = {n['text']: n['d'] for n in json.load(open(man))} if os.path.exists(man) else {}
cues, nar, t, missing = {}, [], 0.0, 0
for name, lines in SHOTS:
    cues[name] = round(t, 2); t += FIRST if name == 'title' else 2.1 if name in CHAPTERS else LEAD
    for k, text in enumerate(lines):
        d = have.get(text)
        if d is None: missing += 1; d = len(text) / 12.5 + 0.4
        cues['%s-s%d' % (name, k + 1)] = round(t, 2); nar.append({'at': '%s-s%d' % (name, k + 1), 'text': text})
        t += d + (GAP if k < len(lines) - 1 else TAIL + EXTRA.get(name, 0))
dur = round(t, 1)
b = {'title': TITLE, 'hook': HOOK, 'duration': dur, 'fps': 24, 'cues': cues, 'narration': nar,
     'fadeOut': 2.5, 'subtitles': True, 'style': 'painted', 'poster': 2.8,
     'voice': {'engine': 'piper', 'voice': 'en_US-ryan-medium', 'stretch': 1.3, 'pitch': 1.0}, 'mix': {'voice': 1.0, 'music': 0.8, 'effects': 0.7}}
json.dump(b, open(os.path.join(D, 'cinematic', 'src', 'beats.json'), 'w'), indent=2, ensure_ascii=False)
print('duration', dur, 'lines', len(nar), 'guessed', missing, 'words', sum(len(x.split()) for _, l in SHOTS for x in l))
for name, lines in SHOTS: print('%-13s %7.2f' % (name, cues[name]))
