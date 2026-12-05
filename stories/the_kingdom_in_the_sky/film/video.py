"""The Kingdom in the Sky: why Lesotho has the highest low point of any country. Every time comes from the narration."""
from mapkit import *
from sfkit import line, word, DUR

m = MapFilm(style="night")
SA, LS = "South Africa", "Lesotho"

s = m.shot(0, cam=WORLD, to=at(15, 5, 230))                                         # 0: the question, over the whole world
s.title("The highest\nlow point\non Earth?", at=word("highest"), y=0.13, size=96)

s = m.shot(line(1), cam=fit("Africa", pad=1.15), to=fit(SA, pad=2.6), glide=0.9)     # 1: down Africa to its southern tip
s.highlight(SA, at=word("southern"), style="outline")

s = m.shot(line(2), cam=fit(SA, pad=1.5), glide=0.8)                                 # 2-3: South Africa, then the country inside it
s.highlight(SA, at=word("south", line_no=2), style="tint", label="SOUTH AFRICA")
s = m.shot(line(3), cam=fit(SA, pad=1.5), to=fit(LS, pad=3.6))
s.highlight(SA, style="tint", label="SOUTH AFRICA")
s.highlight(LS, at=word("surrounded"), style="glow", label=True)

s = m.shot(line(4), cam=fit(LS, pad=3.6), to=fit(LS, pad=4.4))                       # 4: only three
s.highlight(SA, style="tint"); s.highlight(LS, style="solid")
s.number("3", "countries inside another", at=word("three"), y=0.2)

s = m.shot(line(5), cam=fit("Italy", pad=1.5), glide=1.0)                            # 5: the two in Italy
s.highlight("Italy", at=word("italy"), style="tint")
s.ring(12.45, 41.90, "Vatican City", at=word("vatican"), side="left")
s.ring(12.46, 43.94, "San Marino", at=word("san"), side="right")

s = m.shot(line(6), cam=fit(SA, pad=1.7), to=fit(LS, pad=2.4), glide=1.0)            # 6: the third, and its size
s.highlight(SA, style="tint"); s.highlight(LS, at=word("lesotho", line_no=6), style="solid")
s.number("30,355 km²", "the area of Lesotho", at=word("thirty"), y=0.2)

s = m.shot(line(7), cam=fit(LS, pad=2.0), glide=0.8)                                 # 7: the capital
s.highlight(LS, style="tint")
s.pin(27.487, -29.315, "Maseru", at=word("maseru"), side="left")

s = m.shot(line(8), cam=fit(LS, pad=2.0), to=fit(LS, pad=1.7))                       # 8-9: the lowest ground
s.highlight(LS, style="spotlight", at=word("height")); s.highlight(LS, style="tint")
s = m.shot(line(9), cam=fit(LS, pad=1.7))
s.highlight(LS, style="spotlight"); s.highlight(LS, style="tint")
s.number("1,400 m", "the lowest point in Lesotho", at=word("fourteen"), y=0.17)

s = m.shot(line(10), cam=fit(LS, pad=1.7), to=fit(SA, pad=1.6))                      # 10-11: nowhere else
s.highlight(LS, style="glow")
s.title("No other country\nstarts this high", at=word("lowest", line_no=10), y=0.15, size=78)
s = m.shot(line(11), cam=fit(SA, pad=1.6), to=fit(LS, pad=2.2))
s.highlight(LS, style="glow")
s.number("1,000 m +", "every part of the country", at=word("one", line_no=11), y=0.17)

s = m.shot(line(12), cam=fit(LS, pad=1.8), glide=0.6)                                # 12: the top
s.highlight(LS, style="tint")
s.pin(29.27, -29.47, "Thabana Ntlenyana", at=word("thabana"), color="orange", side="left")
s.number("3,482 m", "the highest peak", at=word("three", line_no=12), y=0.17)

s = m.shot(line(13), cam=fit(LS, pad=2.0), to=fit(SA, pad=2.4))                # 13: the answer, pulling back
s.highlight(LS, style="glow", label=True)
s.title("The Kingdom\nin the Sky", at=word("kingdom", line_no=13), y=0.14, size=100, color="yellow")

m.captions(keywords=["highest", "lesotho", "three", "maseru", "fourteen", "hundred", "metres", "thousand", "sky", "africa", "italy"])

if __name__ == "__main__":
    m.run()
