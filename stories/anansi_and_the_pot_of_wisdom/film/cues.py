"""Every moment the pictures and the sound share, each taken from the narration (`line(i)`, `word(...)`), never typed in.
video.py moves the puppets at these times and music.py puts a note, a drum or a gong on the same ones."""
from sfkit import line, line_end, word, DUR

N = 19
L = [line(i) for i in range(N)]                        # when each line of script.json starts
E = [line_end(i) for i in range(N)]                    # ... and ends


def w(text, i, nth=0):
    """When line i says this word."""
    return word(text, nth, line_no=i)


# the seventeen scenes
S_TITLE, S_WEB, S_VILLAGE, S_FARM, S_RIVER, S_POT = 0.0, L[0] - .5, L[1] - .2, L[2] - .2, L[3] - .2, L[4] - .25
S_FOREST, S_TREE, S_FALL, S_SON, S_CLIMB, S_TOP = L[6] - .35, L[7] - .2, L[8] - .1, L[9] - .3, L[11] - .3, L[12] - .3
S_HURL, S_BURST, S_WIND, S_SHARE, S_END = L[14] - .15, L[15] - .1, L[16] - .3, L[17] - .2, L[18] - .25

wisest = w("wisest", 0)
rain, grandmother, songs = w("rain", 2), w("grandmother's", 2), w("songs", 2)
patience, secrets, sky = w("patience", 3), w("secrets", 3), w("sky", 3)
sealed = w("sealed", 4)
mine, said, noone, drop = w("mine", 5), w("said", 5), w("no", 5), w("drop", 5)
tallest = w("tallest", 6)
climb = w("climb", 7)
again, slipped, slid, tumbled = w("again", 8), w("slipped", 8), w("slid", 8), w("tumbled", 8)
followed, watching = w("followed", 9), w("watching", 9)
father, called, why, back = w("father", 10), w("called", 10), w("why", 10), w("back", 10)
up, walking = w("up", 11), w("walking", 11)
stopped = w("stopped", 12)
thought, still, child = w("thought", 13), w("still", 13), w("child", 13)
rage, hurled = w("rage", 14), w("hurled", 14)
burst, wind = max(w("burst", 15), S_BURST + .5), w("wind", 15)
rivers, home = w("rivers", 16), w("home", 16)
little, wisest2, share = w("little", 18), w("wisest", 18), w("share", 18)
the_end = E[18] + .5
