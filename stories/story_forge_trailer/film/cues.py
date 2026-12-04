"""Every time the pictures and the soundtrack share, named once. Each comes from the narration (line, word) and is then moved onto the
beat grid B, so cuts land on the beat and still follow the script when the words change. video.py and music.py both import this."""
from sfkit import DUR, line, line_end, word
from trailer import Beats

B = Beats(128)                               # 128 beats a minute: a beat is 0.47 s, a bar 1.9 s
HALF = B.beat / 2

# 1 the hook: a burst of styles, a new one every half beat, then the line lands
HOOK = 0.0
MADE = B.snap(line(1))                       # "It makes this."
# 2 the promise: a line typed into a chat becomes footage
PROMISE = B.snap(line(2))                    # "Describe it in a chat."
FILM = B.snap(line(3))                       # "Get a narrated film."
SEND = FILM - HALF                           # the Send button is pressed half a beat before the cut
# 3 eight styles: a wall of eight tiles, then one bar of footage for each
STYLES = B.snap(line(4))                     # "Eight styles. One chat."
TILES = [STYLES + i * HALF for i in range(8)]
ONE = max(B.snap(word("one", line_no=4), 2), TILES[-1] + HALF)
M0 = B.next(max(line_end(4), ONE + B.beat))  # the montage runs on music alone, from the end of that line ...
M1 = B.snap(line(5))                         # ... to the start of the next
M = B.split(M0, M1, 8)                       # where each of the eight styles starts (and the last one ends)
# 4 what else
CHARS = M1                                   # "Make a character once. Cast it in any story."
PORTRAITS = [CHARS + i * HALF for i in range(6)]
CAST = B.snap(word("cast"), 2)
SCENES = B.snap(line(6))                     # "Build scenes. Choose voices."
VOICES = B.snap(word("choose"), 2)
CODE = B.snap(line(7))                       # "Drawn in code. Rendered in Blender."
BLENDER = B.snap(word("rendered"), 2)
STUDIO = B.snap(line(8))                     # "In a studio on your own computer."
OWN = B.snap(word("own"), 2)
# 5 the end card
END = B.snap(line(9))                        # "Story forge."
TAGLINE = END + B.beat * 2
TELL = max(B.snap(line(10)), TAGLINE + B.beat)   # "Tell it your story."

BIG = [MADE, FILM, STYLES, M0, CHARS, END]                    # the cuts that get a riser and a hit
CARDS = [PROMISE, SCENES, VOICES, CODE, STUDIO]               # the quieter cuts
