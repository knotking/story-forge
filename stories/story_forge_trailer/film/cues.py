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
# 3 the styles: a wall of tiles, one for each, then one bar of footage for each
N = 11                                       # how many styles are shown (every kind of story but the trailer itself)
STYLES = B.snap(line(4))                     # "Eleven styles. One chat."
TILES = [STYLES + i * HALF for i in range(N)]
ONE = max(B.snap(word("one", line_no=4), 2), TILES[-1] + HALF)
M0 = B.next(max(line_end(4), ONE + B.beat))  # the montage runs on music alone, from the end of that line ...
M1 = B.snap(line(5))                         # ... to the start of the next
M = B.split(M0, M1, N)                       # where each of the styles starts (and the last one ends)
# 4 what else
LIB = M1                                     # "Build your library."
SHELVES = [LIB + (i + 1) * HALF for i in range(5)]
CHARS = B.snap(line(6))                      # "Make a character once. Cast it in any story."
PORTRAITS = [CHARS + i * HALF for i in range(6)]
CAST = B.snap(word("cast"), 2)
SCENES = B.snap(line(7))                     # "Build scenes. Choose voices."
VOICES = B.snap(word("choose"), 2)
LANG = B.snap(line(8))                       # "In your language."
AGENTS = B.snap(line(9))                     # "Pick your coding agent."
NAMES = [AGENTS + (i + 1) * HALF for i in range(4)]
OPEN = B.snap(line(10))                      # "Run open models locally."
LOCAL = B.snap(word("locally"), 2)
CODE = B.snap(line(11))                      # "Drawn in code. Rendered in Blender."
BLENDER = B.snap(word("rendered"), 2)
STUDIO = B.snap(line(12))                     # "In a studio on your own computer."
OWN = B.snap(word("own", line_no=12), 2)
# 5 the end card
END = B.snap(line(13))                       # "Story forge."
TAGLINE = END + B.beat * 2
TELL = max(B.snap(line(14)), TAGLINE + B.beat)   # "Tell it your story."

BIG = [MADE, FILM, STYLES, M0, LIB, END]                    # the cuts that get a riser and a hit
CARDS = [PROMISE, CHARS, SCENES, VOICES, LANG, AGENTS, OPEN, CODE, STUDIO]               # the quieter cuts
