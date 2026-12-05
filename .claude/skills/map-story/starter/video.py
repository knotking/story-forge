"""The film: shots on the map, each thing appearing on the narrator's word. Times come from the narration, never typed in by hand."""
from mapkit import *                        # MapFilm, fit, at, WORLD, state, centre ... (read the top of the skill's scripts/mapkit.py)
from sfkit import line, word, DUR           # line(i): when line i starts; word("place"): when that word is spoken

m = MapFilm(style="night")                  # night, earth or atlas; size=(1920, 1080) for a wide film

s = m.shot(0, cam=WORLD, to=fit("Europe"))                          # line 0: drift from the whole world towards the subject
s.title("Where is it?", at=word("question"))

s = m.shot(line(1), cam=fit("Italy", pad=1.6), glide=1.0)           # line 1: fly there
s.highlight("Italy", at=word("lights"), style="solid", label=True)

s = m.shot(line(2), cam=fit("Italy", pad=1.2))                      # line 2: closer, with a pin and a number
s.highlight("Italy", style="tint")
s.pin(12.5, 41.9, "Rome", at=word("pin"))
s.number("1", "answer", at=word("number"))

s = m.shot(line(3), cam=fit("Italy", pad=1.6), to=WORLD)            # line 3: pull back
s.highlight("Italy", style="glow")

m.captions(keywords=["question", "place", "answer"])

if __name__ == "__main__":
    m.run()
