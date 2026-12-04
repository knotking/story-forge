"""The soundtrack: one loop per mood, a pop on every label, a thud on every impact. Writes music.wav; story-forge mixes it under the voice."""
from audio import Track
from sfkit import DUR, line, word

tr = Track(DUR)
tr.loop(0, line(1), bpm=96, mel=[440, 0, 523, 440, 392, 0, 349, 392], bass=[110, 110, 98, 87], drum=.03)            # setting out
tr.loop(line(1), line(2), bpm=72, mel=[330, 0, 0, 294, 0, 0, 262, 0], bass=[82, 82, 73, 73])                        # quiet
tr.loop(line(2), DUR, bpm=108, mel=[523, 659, 784, 659, 523, 659, 784, 1047], bass=[131, 131, 98, 98], drum=.04)    # hopeful
for t in (word("wants"), word("written"), line(2) + 0.3): tr.pop(t)
tr.save("music.wav")
