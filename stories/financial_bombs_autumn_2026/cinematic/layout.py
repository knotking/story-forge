# Lays the narration out in time from the real line lengths and writes beats.json (cues s-<shot>, n<i>).
import json, os, sys
D = '/home/owner/robotics/repos/story-forge/stories/financial_bombs_autumn_2026'
LEAD, GAP, TAIL = 0.8, 1.1, 1.2
SHOTS = [
 ('meet', [
  "This is Mara. She is a saver, not a trader.",
  "Every month, she puts a little money into one index fund.",
  "This is what the autumn of twenty twenty-six did to that fund. The facts are as of the seventh of December."]),
 ('list', [
  "An index is a list of companies. The one in this story is called the S and P five hundred."]),
 ('basket', [
  "An index fund is a basket. It holds every company on the list.",
  "But not in equal amounts. Each company is held in proportion to its size, so the biggest ones weigh the most."]),
 ('summit', [
  "Picture the price of the index as a mountain path. On the sixth of October, it reached its highest point: a record close."]),
 ('rates', [
  "The next day, the first shock landed. It was about borrowing.",
  "A yield is the interest a borrower pays.",
  "The yield on the ten-year US Treasury reached five point three six percent, its highest since two thousand and two."]),
 ('oil', [
  "In late October, oil. US crude reached one hundred and four dollars a barrel."]),
 ('tech', [
  "On the thirtieth of October, results from big technology companies disappointed. Alphabet had its worst day in more than twenty years.",
  "That day, the S and P five hundred fell about two percent."]),
 ('vote', [
  "On the third of November, the midterm elections. Democrats won, and investors feared a slower build-out of AI data centres.",
  "Two days later, on the fifth of November, the index fell four point four percent. It was its worst day since April twenty twenty-five."]),
 ('nvidia', [
  "On the twelfth of November, Nvidia's chief executive resigned. On the twenty-third, the board reinstated the chief executive."]),
 ('low', [
  "By the twentieth of November, the path had reached a valley. The index closed at six thousand, nine hundred and ten.",
  "That was eleven point six percent below the record. A fall of ten percent or more has a name: a correction."]),
 ('bank', [
  "In late November, a bank failed: United Fidelity Bank, with just under six billion dollars in assets.",
  "It was the largest US bank failure in more than two and a half years."]),
 ('jobs', [
  "Then the jobs number. The US economy lost six thousand jobs in November."]),
 ('dec4', [
  "On the fourth of December, Nvidia said it would file its quarterly report late, and disclosed weaknesses in its controls over financial reporting."]),
 ('bounce', [
  "Even so, the path had turned upward. From the twentieth of November to the fourth of December, the index rose five point five five percent."]),
 ('fed', [
  "Ahead, weather that has not arrived yet. The Federal Reserve meets on the eighth and ninth of December.",
  "Markets put a ninety-four point nine percent chance on a quarter-point rise in interest rates. As this film was made, the decision was not known."]),
 ('fund', [
  "So what did all this do to Mara's index fund? From the record to the low, it was down about eleven point six percent."]),
 ('ten', [
  "The ten largest companies made up about thirty-seven percent of the fund. When they fall, the whole basket feels it."]),
 ('equal', [
  "There is another kind of fund, called equal-weight. It holds the same companies, but gives each one the same share.",
  "There, the ten largest were only about two point seven percent."]),
 ('week', [
  "In the worst week, the ordinary fund fell eight point six percent. The equal-weight fund fell six point two percent.",
  "For balance: over the five years before this, the ordinary fund had beaten the equal-weight one."]),
 ('year', [
  "And for the whole year, through the fourth of December?",
  "The S and P five hundred was up six point seven seven percent. The equal-weight fund, sixteen point one percent."]),
 ('end', [
  "So after every shock of the autumn, a plain index fund was still up on the year.",
  "This is a report of what happened. It is not advice about what to buy or sell, and it is not a forecast."]),
]
EXTRA = {'end': 4.3, 'summit': 0.5, 'low': 0.8, 'vote': 0.4}      # extra hold at the end of a shot
man = os.path.join(D, 'build', 'voice', 'manifest.json')
have = {n['text']: n['d'] for n in json.load(open(man))} if os.path.exists(man) else {}
cues, nar, t, i, missing = {}, [], 0.0, 0, 0
for name, lines in SHOTS:
    cues['s-' + name] = round(t, 2); t += LEAD if name != 'meet' else 1.6
    for k, text in enumerate(lines):
        d = have.get(text)
        if d is None or text not in have: missing += 1; d = len(text) / 12.5 + 0.4
        cues['n%d' % i] = round(t, 2); nar.append({'at': 'n%d' % i, 'text': text}); i += 1
        t += d + (GAP if k < len(lines) - 1 else TAIL + EXTRA.get(name, 0))
dur = round(t + 0.0, 1)
b = {'title': 'The Financial Bombs of Autumn 2026', 'duration': dur, 'fps': 24, 'cues': cues, 'narration': nar,
     'fadeOut': 2.5, 'subtitles': True, 'style': 'painted', 'poster': round(cues['s-low'] + 6, 1),
     'voice': {'engine': 'piper', 'voice': 'en_US-ryan-medium', 'stretch': 1.15, 'pitch': 1.0}, 'mix': {'voice': 1.0, 'music': 1.0, 'effects': 1.0}}
json.dump(b, open(os.path.join(D, 'cinematic', 'src', 'beats.json'), 'w'), indent=2, ensure_ascii=False)
print('duration', dur, 'lines', i, 'guessed', missing, 'words', sum(len(x.split()) for _, l in SHOTS for x in l))
for name, lines in SHOTS: print('%-8s %6.2f' % (name, cues['s-' + name]))
