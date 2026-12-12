# Lays the narration out in time from the measured line lengths and writes src/beats.json.
# Cues: <scene> is where a scene starts, <scene>-s<k> where its k-th line starts. Run `cine what_is_knowledge_worth audio` first (it
# measures the lines into build/voice/manifest.json), then `python3 stories/what_is_knowledge_worth/cinematic/layout.py`, then
# `cine what_is_knowledge_worth audio` again. Change the words here, not in beats.json: this script writes that file.
# Every line is from the paper (see ../research.md for the page of each). A line that starts with '+' follows the one before
# it after a short breath (it is one sentence group split so that the subtitle stays within two rows).
import json, os
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TITLE = 'What Is Knowledge Worth?'
HOOK = 'A formula from finance, pointed at knowledge, answers: infinity'
LEAD, GAP, SHORT, TAIL = 0.7, 0.7, 0.4, 0.9     # silence before a scene's first line, between lines, inside a split line, after the last
SHOTS = [
 ('title', [
  "Most people would agree that knowledge is valuable. But how valuable? Can we put a number on it?",
  "One research paper tries, with a tool borrowed from finance. Its answer: infinity.",
  "The paper is The Economics of Enlightenment, by Ravi Kashyap."]),
 ('question', [
  "It asks: “What is the value of knowledge in any field?”",
  "Finance, the author reasons, is the field most concerned with valuing assets. So he treats knowledge as an asset."]),
 ('people', [
  "Who is doing the valuing? The paper imagines two extremes.",
  "A Type A person has all the known knowledge in the universe, and is desperate for any new piece.",
  "A Type Z person has none, and values every piece at zero. The paper is about everyone in between."]),
 ('connect', [
  "And what is knowledge? The paper defines it as a connection between elements of this universe.",
  "A knowledge machine is anything that creates, discovers or records those connections:",
  "+people, journals, books, music, robots."]),
 ('money', [
  "Now the tool. Most people would rather have a sum of money now than the same sum later, because the future is uncertain.",
  "So finance discounts future money. Measured from today, it shrinks."]),
 ('machine', [
  "Finance also speaks of a money machine: a chance to profit that is turned off as soon as people step in to use it."]),
 ('lantern', [
  "Knowledge, the author argues, is the opposite. In his words:",
  "+“if more people know about it, the more switched on it will be.”",
  "Each person who learns a connection adds new ones, so the body of knowledge grows with time."]),
 ('old', [
  "Does new knowledge make the old worthless? The paper says no.",
  "Relativity did not prove Newton wrong; it widened the range of conditions we can explain."]),
 ('city', [
  "Even a wrong theory tells us what not to do.",
  "Finding a way between two landmarks in a city is easier when we know the worse routes."]),
 ('axiom', [
  "So the paper sets down an axiom. “Knowledge never decreases in value.",
  "+If it decreases in value, it was never knowledge to begin with.”",
  "Where money gets a discount, knowledge gets a weight of one or more."]),
 ('theorem', [
  "Now the calculation. A piece of knowledge found in the future rests on all the knowledge in between.",
  "The paper divides that time into more and more intervals, with growth in each.",
  "+As their number goes to infinity, so does the value.",
  "That is Theorem One: “the past, present and future value of every piece of knowledge is infinity.”"]),
 ('limits', [
  "The author calls this a lower bound, not a price tag. The paper is not trying to put an exact monetary value on knowledge.",
  "He admits that money can be counted, while knowledge is hard to cut into pieces.",
  "+And if the definitions and assumptions change, the answers may change."]),
 ('traveler', [
  "Why does money have a time value at all? Because, the paper says, we cannot travel across time.",
  "For a time traveler, money would be worth the same at any date.",
  "+Knowledge collected from different times would be worth more."]),
 ('enlight', [
  "The goal of all this seeking is to understand the connections between everything in the universe.",
  "+The paper suggests calling that state Enlightenment."]),
 ('select', [
  "And if every choice is infinitely valuable, the paper reasons, a random pick will do.",
  "So the author proposes, in a related paper, that journals choose at random among papers that meet basic quality criteria,",
  "+while editors and reviewers coach the authors instead of looking for ways to reject."]),
 ('apple', [
  "The paper closes with a reminder. “Just because we do not see a connection does not mean that there is no connection.”",
  "Gravity was always there. In the story, which the paper grants may be a myth,",
  "+Newton noticed it only when an apple fell on his head."]),
 ('closing', [
  "The author calls his paper a first step.",
  "Its advice: be open to the smallest piece of new knowledge, from anyone, from anywhere, about anything."]),
]
FIRST = 3.4                                                         # the title holds alone before the first line
EXTRA = {'closing': 7.0, 'title': 0.6, 'theorem': 1.2, 'lantern': 1.0, 'city': 0.8, 'traveler': 0.6, 'enlight': 1.4, 'apple': 0.6, 'machine': 0.8, 'connect': 0.6}   # extra hold at the end of a scene
man = os.path.join(D, 'build', 'voice', 'manifest.json')
have = {n['text']: n['d'] for n in json.load(open(man))} if os.path.exists(man) else {}
cues, nar, t, missing = {}, [], 0.0, 0
for name, lines in SHOTS:
    cues[name] = round(t, 2); t += FIRST if name == 'title' else LEAD
    for k, text in enumerate(lines):
        text = text.lstrip('+'); d = have.get(text)
        if d is None: missing += 1; d = len(text) / 12.0 + 0.4
        cues['%s-s%d' % (name, k + 1)] = round(t, 2); nar.append({'at': '%s-s%d' % (name, k + 1), 'text': text})
        last = k == len(lines) - 1
        t += d + (TAIL + EXTRA.get(name, 0) if last else SHORT if lines[k + 1].startswith('+') else GAP)
dur = round(t, 1)
b = {'title': TITLE, 'hook': HOOK, 'duration': dur, 'fps': 24, 'cues': cues, 'narration': nar,
     'fadeOut': 2.5, 'subtitles': True, 'style': 'painted', 'poster': 4.0,
     'voice': {'engine': 'piper', 'voice': 'en_US-ryan-medium', 'stretch': 1.3, 'pitch': 1.0}, 'mix': {'voice': 1.0, 'music': 0.8, 'effects': 0.7}}
json.dump(b, open(os.path.join(D, 'cinematic', 'src', 'beats.json'), 'w'), indent=2, ensure_ascii=False)
print('duration', dur, 'lines', len(nar), 'guessed', missing, 'words', sum(len(x.split()) for _, l in SHOTS for x in l), 'longest', max(len(x) for _, l in SHOTS for x in l))
for name, lines in SHOTS: print('%-10s %7.2f' % (name, cues[name]))
