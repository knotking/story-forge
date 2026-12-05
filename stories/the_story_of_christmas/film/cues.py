"""Every moment the pictures and the sound share, each taken from the narration (`line(i)`, `word(...)`), never typed in.
video.py moves the puppets at these times and music.py puts a note or a bell on the same ones."""
from sfkit import line, line_end, word, DUR

N = 19
L = [line(i) for i in range(N)]                        # when each line of script.json starts
E = [line_end(i) for i in range(N)]                    # ... and ends


def w(text, i, nth=0):
    """When line i says this word."""
    return word(text, nth, line_no=i)


found = w("found", 12)
# the nineteen scenes
S_TITLE, S_NAZ, S_GAB, S_JOS, S_DECREE, S_ROAD, S_INN = 0.0, L[0] - .5, L[1] - .3, L[3] - .3, L[4] - .3, L[5] - .3, L[6] - .3
S_BIRTH, S_FIELD, S_ANGEL, S_HOST, S_HURRY, S_FOUND = L[7] - .45, L[8] - .6, L[9] - .3, L[11] - .3, L[12] - .3, found - .3
S_EAST, S_FOLLOW, S_GIFTS, S_ALL, S_TODAY, S_END = L[13] - .4, L[14] - .3, L[15] - .3, L[16] - .4, L[17] - .2, L[18] - .5

gabriel, afraid = w("gabriel", 1), w("afraid", 1)
son, jesus = w("son", 2), w("jesus", 2)
joseph, gentle = w("joseph", 3), w("gentle", 3)
order, everyone, counted = w("order", 4), w("everyone", 4), w("counted", 4)
noroom, inn = w("no", 6), w("inn", 6)
born, wrapped, laid, manger, animals = w("born", 7), w("wrapped", 7), w("laid", 7), w("manger", 7), w("animals", 7)
appeared, shining, afraid2 = w("appeared", 9), w("shining", 9), w("afraid", 9)
news, tonight, saviour = w("news", 10), w("tonight", 10), w("saviour", 10)
sky, glory, peace = w("sky", 11), w("glory", 11), w("peace", 11)
star, followed = w("star", 13), w("followed", 13)
stopped = w("stopped", 14)
knelt, gold, frankincense, myrrh = w("knelt", 15), w("gold", 15), w("frankincense", 15), w("myrrh", 15)
heart = w("heart", 16)
candles, sing, gifts, gather, remember = w("candles", 17), w("sing", 17), w("gifts", 17), w("gather", 17), w("remember", 17)
merry = E[18] + .5
