"""Every time the pictures and the soundtrack share, named once. Each comes from the narration (line, word) and is then moved onto the
beat grid B, so cuts land on the beat and still follow the script when the words change. video.py and music.py both import this."""
from sfkit import DUR, line, line_end, word
from trailer import Beats

B = Beats(128)                               # 128 beats a minute: one beat is just under half a second

HOOK = 0.0                                   # card 1 is up from the first frame
IDEA = B.snap(line(1))                       # "One idea on every card."
BEAT = B.snap(line(2))                       # "Every cut lands on the beat."
COUNT = B.split(B.next(line_end(2)), B.snap(line(3)), 4)      # four beats-worth of counting in the pause after it
FOOTAGE = B.snap(line(3))                    # "Your real footage goes here."
END = B.snap(line(4))                        # the end card
CUTS = [IDEA, BEAT, FOOTAGE, END]
