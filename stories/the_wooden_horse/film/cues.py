"""Every moment the pictures and the sound share, each taken from the narration (`line(i)`, `word(...)`), never typed in.
video.py pops a label at these times and music.py puts a blip or a thud on the same ones, so the two cannot drift apart."""
from sfkit import line, line_end, word, DUR

L = [line(i) for i in range(24)]                       # when each line of script.json starts

# the sixteen scenes: (start, name)
S_HOOK, S_SIEGE, S_TIRED, S_IDEA, S_PLAN, S_BUILD = 0.0, L[1], L[3], L[4], L[5], L[6]
S_SAIL, S_SUNRISE, S_ARGUE, S_DRAG, S_FEAST, S_INSIDE = L[8], L[10], L[11], L[14], L[15], L[16]
S_SNEAK, S_FLEET, S_FALL, S_END = L[18], L[20], L[21], L[23]


def w(text, i, nth=0):
    """When line i says this word."""
    return word(text, nth, line_no=i)


city, world, beaten, gift0 = w("city", 0), w("world", 0), w("beaten", 0), w("gift", 0)
ten1, camped, walls2, cracked = w("ten", 1), w("camped", 1), w("walls", 2), w("cracked", 2)
tired, homesick, out = w("tired", 3), w("homesick", 3), w("out", 3)
odysseus_, strange = w("odysseus", 4), w("strange", 4)
break5, gate5, let, open5 = w("break", 5), w("gate", 5), w("let", 5), w("open", 5)
giant, hollow, climbed, shut = w("giant", 6), w("hollow", 6), w("climbed", 7), w("shut", 7) + 0.1
burned, sailed, only, island = w("burned", 8), w("sailed", 8), w("only", 9), w("island", 9)
trojans, empty, enormous = w("trojans", 10), w("empty", 10), w("enormous", 10)
burn, keep, gift12, chose = w("burn", 11), w("keep", 12), w("gift", 12), w("chose", 13)
through, heart = w("through", 14), w("heart", 14)
feasted, danced, until, asleep = w("feasted", 15), w("danced", 15), w("until", 15), w("asleep", 15)
inside16, held, midnight, creaked, open17 = w("inside", 16), w("held", 16), w("midnight", 17), w("creaked", 17), w("open", 17)
one18, silent, great, lifted = w("one", 18), w("silent", 18), w("great", 19), w("lifted", 19)
back, army20 = w("back", 20), w("army", 20)
fallen, ten22, break22, walls22 = w("fallen", 21), w("ten", 22), w("break", 22), w("walls", 22)
gift23, open23, title = w("gift", 23), w("open", 23), line_end(23) + 0.2

RAMS = [L[2] + 1.0, L[2] + 3.0]                        # the Greek charge reaches the wall
STEPS = [L[7] + 0.15 + 0.5 * i for i in range(4)]      # each soldier starts up the ladder
SLIDES = [one18 + 0.1 + 0.7 * k for k in range(5)]     # each soldier starts down the rope

# a blip for every label and caption, a thud for every impact
POPS = [city, world, beaten, gift0, ten1, camped, walls2, cracked, tired, homesick, out, odysseus_, strange, break5, let, open5,
        giant, hollow, climbed, burned, sailed, only, island, trojans, empty, enormous, burn, keep, gift12, chose, through, heart,
        feasted, danced, asleep, inside16, held, midnight, open17, one18, silent, great, back, army20, ten22, break22, walls22,
        gift23, open23, title]
THUDS = RAMS + [gate5, shut, lifted, fallen]
