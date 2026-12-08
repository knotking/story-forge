# Writes stories/mathematics_or_music/cinematic/src/beats.json: narration, and cue times spaced from the real line lengths.
import json, os, sys
ROOT = '/home/owner/robotics/repos/story-forge/stories/mathematics_or_music'
MAN = ROOT + '/build/voice/manifest.json'
# (shot, text, pause before the line, extra hold after it)
L = [
 ('hill',   "People often say that mathematics is the universal language.", 2.2, 0),
 ('hill',   "A paper by Ravi Kashyap asks a simple question. Could that language be music instead?", 1.6, 1.4),
 ('define', "The paper first defines a universal language. It is a way to express and share any idea, about any part of the universe.", 1.6, 0.3),
 ('define', "Many people must be able to recognize and enjoy it. And it must be easy to use.", 1.5, 1.3),
 ('symbols', "Mathematics is beautiful and useful. But the paper notes that it takes training to see that beauty.", 1.6, 0),
 ('symbols', "Its many symbols can confuse. And many adults feel anxious when they face mathematics.", 1.5, 1.3),
 ('cradle', "Music is different. Even newborn babies respond to it.", 1.8, 0.8),
 ('cradle', "In one experiment, a cockatoo kept moving in time with the beat, even when the music sped up or slowed down.", 1.6, 3.0),
 ('festival', "So why do people make music? The paper's answer is simple.", 1.8, 0),
 ('festival', "Music is a medicine for the mind. It helps us forget our worries, and be happy.", 1.4, 0.4),
 ('festival', "The paper points to studies of how music helps health and well-being, across many cultures.", 1.5, 0),
 ('festival', "The author once watched an audience enjoy songs from around thirty countries, in languages most of them did not know.", 1.5, 1.4),
 ('string', "Yet mathematics and music are closer than they look.", 1.7, 0.2),
 ('string', "Mathematics can analyze a rhythm, and study the sound wave behind every note.", 1.5, 0.4),
 ('string', "It can explain how instruments are tuned. And it can help to compose.", 1.5, 1.3),
 ('swap', "To the followers of Pythagoras in ancient Greece, music and mathematics were one and the same.", 1.6, 0.2),
 ('swap', "And studies the paper cites link taking part in music with doing better in mathematics.", 1.5, 1.2),
 ('blocks', "Next comes a bigger idea. Things that look complicated are often built from a few simple pieces.", 1.6, 0.2),
 ('blocks', "At a simple level, our universe needs only three building blocks: protons, neutrons and electrons.", 1.5, 1.3),
 ('blocks', "Everything inside a computer can be written with just two symbols. Zero, and one.", 1.5, 1.3),
 ('blocks', "And mathematics itself, the paper says, is built on one simple operation. Addition.", 1.5, 1.4),
 ('blocks', "If computers already share one simple language, the paper says, there is hope of finding one for our own world.", 1.4, 1.2),
 ('one', "So here is the paper's finding. One day, when we understand both better, we may see mathematics and music as the same language.", 2.0, 0.8),
 ('one', "Until then, it says, it is essential to add music to mathematics.", 1.5, 0.4),
 ('one', "A proof could travel with a song, a poem or a story, so that many more people can take it in.", 1.5, 1.4),
 ('school', "For schools, the paper argues that music classes matter as much as mathematics classes, from the earliest years.", 1.7, 0),
 ('school', "It wants the people who will create new knowledge to be equally skilled at both.", 1.5, 1.4),
 ('village', "And for society, it hopes for a world rich in music and art, that is more tolerant, united and peaceful.", 2.0, 0.5),
 ('village', "Mathematics, or music? The paper's answer is both, together.", 1.7, 0),
]
END_HOLD = 6.0
lens = [len(t) / 15.0 for _, t, _, _ in L]
if os.path.exists(MAN):
    man = json.load(open(MAN))
    if len(man) == len(L) and all(m['text'] == l[1] for m, l in zip(man, L)): lens = [m['d'] for m in man]; print('using real lengths')
    else: print('manifest does not match: using guessed lengths')
cues = {}; t = 0.0; prev = None
for i, ((sh, text, before, after), d) in enumerate(zip(L, lens)):
    if sh != prev: cues[sh] = round(t, 2); prev = sh
    t += before; cues['s%d' % i] = round(t, 2); t += d + after
dur = round(t + END_HOLD, 1)
b = {"title": "Mathematics or Music?", "duration": dur, "fps": 24, "cues": cues,
     "narration": [{"at": "s%d" % i, "text": l[1]} for i, l in enumerate(L)],
     "tempo": {"slow": 0.84, "fast": 0.56, "tune": 0.7},
     "fadeOut": 2.5, "subtitles": True, "style": "painted", "poster": None,
     "voice": {"engine": "piper", "voice": "en_US-ryan-medium", "stretch": 1.15, "pitch": 1.0},
     "mix": {"voice": 1.0, "music": 1.0, "effects": 1.0}}
b["poster"] = round(cues["s24"] + 3.5, 1)
json.dump(b, open(ROOT + '/cinematic/src/beats.json', 'w'), indent=2, ensure_ascii=False)
print('duration', dur); print(json.dumps(cues)); print([round(x, 2) for x in lens])
