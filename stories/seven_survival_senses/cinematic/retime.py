# Writes beats.json for seven_survival_senses: narration lines, shots, and cue times spaced from the real line lengths.
import json, os, sys
ROOT = '/home/owner/robotics/repos/story-forge/stories/seven_survival_senses'
BP = ROOT + '/cinematic/src/beats.json'; MP = ROOT + '/build/voice/manifest.json'
# (shot, text, pause after the line in seconds)
LINES = [
 ('dawn',   "Why do we have eyes, and ears, and a nose?", 1.3),
 ('dawn',   "This paper starts from a simple idea. Our sense organs are mainly there to help us survive.", 1.7),
 ('seven',  "It lists seven kinds of signal that we sense.", 0.9),
 ('seven',  "Sight, and sound.", 1.0),
 ('seven',  "Smell, and taste.", 1.0),
 ('seven',  "And touch.", 1.2),
 ('seven',  "Then two more. Movement and balance.", 1.2),
 ('seven',  "And body awareness: knowing where the parts of our body are, and how they are moving.", 1.8),
 ('floor',  "For a living thing, any change around it could mean danger. A different kind of food. A different looking creature.", 1.3),
 ('floor',  "What looks the same as before feels safer. After all, the last meeting did not kill us.", 1.3),
 ('floor',  "So the paper proposes this. Evolution may have trained our senses to pick out differences, more than to spot similarities.", 1.8),
 ('trunk',  "Predators take advantage. They use camouflage, and hide by looking the same as what is around them.", 1.4),
 ('trunk',  "The paper reports early results from two experiments, with groups of 25 to 60 people.", 1.2),
 ('trunk',  "In the first, a picture is on a screen. People describe what they see. The tree, the grass, and many other things.", 1.3),
 ('trunk',  "Then they are asked: did you see the snake?", 2.0),
 ('trunk',  "Some see it at once. Many, a few moments later. Many take much longer.", 1.2),
 ('trunk',  "And so far, the paper says, nobody has spotted the snake without being told it was there.", 1.8),
 ('bird',   "In the second, people are told: imagine you are a wildlife photographer, in the jungles of Cambodia.", 1.0),
 ('bird',   "You took this picture. Why?", 1.5),
 ('bird',   "A small minority see the bird within five seconds. Many others say it is peaceful, or that they liked the scenery.", 1.3),
 ('bird',   "Then comes a prompt. What is the main mission of a wildlife photographer? Soon after, many see the bird.", 1.8),
 ('notes',  "The paper calls these results preliminary.", 1.2),
 ('notes',  "Eyesight and colour blindness were not checked. Full results are promised in a later paper.", 1.3),
 ('notes',  "Its reading: we receive the same information, but what we make of it differs from person to person.", 1.8),
 ('meadow', "Why does it matter? Today, the paper says, very few of us have to worry about being eaten.", 1.1),
 ('meadow', "We are ready to do more than survive. We are ready to thrive.", 1.3),
 ('meadow', "To thrive, we need the harder skill: seeing what a new situation has in common with an old one.", 1.3),
 ('meadow', "That means working against 4.5 billion years of training.", 1.5),
 ('meadow', "The paper suggests ways to practise. A childhood game: match the following. Mathematics. And curiosity about whatever is in front of us.", 1.8),
 ('iq',     "It ends with a new measure.", 1.0),
 ('iq',     "The paper argues that every creature shaped by evolution has intelligence, and that it is extremely hard to measure.", 1.3),
 ('iq',     "What we can check is how involved someone is. How fully their senses are engaged in what they are doing.", 1.3),
 ('iq',     "The paper calls this the Involvement Quotient. Its short name is also IQ.", 1.8),
 ('end',    "It concludes that this matters for education, for workforce training, and for designing a society with greater well-being.", 1.6),
 ('end',    "Differences are easy to detect. Similarities, the paper says, take practice, patience and persistence.", 0),
]
LEAD = {'dawn': 1.6}; TAIL = 6.5
old = json.load(open(BP)) if os.path.exists(BP) else {}
man = json.load(open(MP)) if os.path.exists(MP) else []
D = [man[i]['d'] if i < len(man) and man[i].get('text') == LINES[i][1] else len(LINES[i][1]) / 13.0 for i in range(len(LINES))]
cues = {}; t = 0.0; cur = None
for i, (sh, text, gap) in enumerate(LINES):
    if sh != cur: cues[sh] = round(t, 2); t += LEAD.get(sh, 1.2); cur = sh
    cues['n%d' % i] = round(t, 2); t += D[i] + gap
dur = round(t + TAIL, 1)
b = {'title': 'Seven Survival Senses', 'duration': dur, 'fps': 24, 'cues': cues,
     'narration': [{'at': 'n%d' % i, 'text': l[1]} for i, l in enumerate(LINES)],
     'fadeOut': 2.0, 'subtitles': old.get('subtitles', True), 'style': old.get('style', 'painted'), 'poster': round(cues['n20'] + 4.5, 1),
     'voice': {'engine': 'piper', 'voice': 'en_US-ryan-medium', 'stretch': 1.15, 'pitch': 1.0}, 'mix': old.get('mix', {'voice': 1.0, 'music': 1.0, 'effects': 1.0})}
json.dump(b, open(BP, 'w'), indent=2)
print('duration', dur, 'measured' if man else 'estimated'); print(sum(len(l[1].split()) for l in LINES), 'words')
for i in range(len(LINES)): print(i, LINES[i][0], cues['n%d' % i], round(D[i], 2))
