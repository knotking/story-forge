# Scene times for "The First Christmas", worked out from how long each narration line really is.
# beats.json holds the plan: "scenes" (in order, each with a quiet lead-in "pre" and a tail "post", in seconds), "gap" (the pause
# between two lines of one scene) and the narration, whose "at" names its scene and place in it ("stable-s1"). This file turns the
# plan and the recorded line lengths into "cues", "duration" and "poster" in beats.json, so no scene can be overrun by its words.
# audio.py calls retime() every time the sound is made (`cine the_first_christmas audio`), so a slower voice or a longer line just
# makes its scene longer. Change the plan, not the cue numbers: they are written over. Standard library only.
import json, os, re
HERE = os.path.dirname(os.path.abspath(__file__))
BEATS = os.path.join(HERE, '..', 'src', 'beats.json'); MANIFEST = os.path.join(HERE, '..', '..', 'build', 'voice', 'manifest.json')

def retime():
    b = json.load(open(BEATS, encoding='utf-8'))
    man = json.load(open(MANIFEST, encoding='utf-8')) if os.path.exists(MANIFEST) else []
    said = {m['text']: m['d'] for m in man if m.get('file')}
    length = lambda text: said.get(text, len(text) / 11.5 + 0.5)      # a guess until the line has been spoken
    gap = float(b.get('gap', 1.1)); t = 0.0; cues = {}
    for sc in b['scenes']:
        cues[sc['id']] = round(t, 2); t += float(sc['pre'])
        mine = sorted((l for l in b['narration'] if re.fullmatch(re.escape(sc['id']) + r'-s\d+', str(l.get('at')))), key=lambda l: int(l['at'].rsplit('-s', 1)[1]))
        for k, l in enumerate(mine):
            cues[l['at']] = round(t, 2); t += length(l['text']) + (gap if k < len(mine) - 1 else 0.0)
        t += float(sc['post'])
    new = dict(b, cues=cues, duration=round(t, 2))
    m = re.fullmatch(r'([\w-]+?)([+-]\d+(?:\.\d+)?)?', str(b.get('posterAt', '')))
    if m and m.group(1) in cues: new['poster'] = round(cues[m.group(1)] + float(m.group(2) or 0), 2)
    if new != b: json.dump(new, open(BEATS, 'w', encoding='utf-8'), indent=2, ensure_ascii=False)
    if man:      # the manifest was written with the old times: put each line where it now belongs
        when = {l['text']: cues[l['at']] for l in new['narration'] if l.get('at') in cues}
        for mline in man: mline['t'] = when.get(mline['text'], mline['t'])
        json.dump(man, open(MANIFEST, 'w', encoding='utf-8'), indent=1)
    return new

if __name__ == '__main__':
    b = retime(); print(f"{b['duration']} s"); [print(f"  {v:7.2f}  {k}") for k, v in b['cues'].items()]
