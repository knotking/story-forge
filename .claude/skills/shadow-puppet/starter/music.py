"""The soundtrack: a pattern for each mood, a gong on a turn of the story. Writes music.wav; story-forge mixes it under the voice."""
from audio import Track, scale
from sfkit import DUR, line, word

P = scale("D3", "minor_pent", 3)           # the notes to pick from, low to high
tr = Track(DUR)
tr.gong(0.3, P[0] / 2)                                                                                               # the lamp is lit
tr.pattern(1.0, line(1), bpm=72, mel=[P[7], 0, P[9], 0, P[10], 0, P[9], 0], voice="thumb")                           # the title
tr.drone(line(1) - .5, line(2), P[0] / 2)                                                                            # night
tr.pattern(line(1), line(2), bpm=76, mel=[P[5], 0, 0, P[7], 0, P[8], 0, 0], bass=[P[0], P[3]], drum="d.....t.")
tr.pattern(line(2), line(3), bpm=92, mel=[P[7], P[9], P[10], P[9], P[7], 0, P[5], 0], bass=[P[0], P[2]], drum="d.st.sd.")   # day
tr.pattern(line(3), DUR, bpm=66, mel=[P[10], 0, P[9], 0, P[7], 0, P[5], 0], bass=[P[0], P[0]], voice="thumb")       # the fire
tr.gong(word("shadows"), P[0] / 2, .08)
tr.save("music.wav")
