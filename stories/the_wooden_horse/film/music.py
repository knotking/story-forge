"""The soundtrack: one loop for each mood of the story, a blip on every label and caption, a thud on every impact.
Writes music.wav; story-forge mixes it under the voice. The times are the same cues the pictures use (cues.py)."""
from audio import Track
from sfkit import DUR
import cues as C

A2, C3, D3, E3, F3, G3, A3, B3 = 110, 131, 147, 165, 175, 196, 220, 247
C4, D4, E4, F4, G4, A4, B4, C5, D5, E5, G5 = 262, 294, 330, 349, 392, 440, 494, 523, 587, 659, 784
L = C.L
tr = Track(DUR)

# weary siege: slow, minor, a tired drum
tr.loop(0, L[4], bpm=78, mel=[A4, 0, E4, 0, G4, F4, E4, 0, A4, 0, C5, B4, A4, 0, E4, 0], bass=[A2, A2, F3 / 2, E3 / 2], drum=.02)
# the cunning plan: quick, quiet steps
tr.loop(L[4], L[6], bpm=112, mel=[E4, 0, G4, 0, A4, 0, 0, B4, C5, 0, B4, 0, A4, G4, 0, 0], bass=[A2, A2, D3, E3], vm=.018)
# building: a working beat in a major key, with the hammers on top
tr.loop(L[6], L[8], bpm=124, mel=[C4, E4, G4, E4, C5, 0, G4, 0, F4, A4, C5, A4, G4, 0, E4, 0], bass=[C3, C3, F3, G3], drum=.04)
t = L[6] + .17
while t < L[6] + 2.6: tr.noise(t, .05, .06, 60); tr.tone(t, 900, 500, .05, .02); t += 1 / 3
for s in C.STEPS:                                                   # feet on the ladder
    for k in range(3): tr.tone(s + k * .22, 300 + k * 60, 300 + k * 60, .08, .03, "tri")
# the fleet sails: rolling and a little hollow
tr.loop(L[8], L[10], bpm=92, mel=[D4, 0, A4, 0, F4, 0, E4, D4, 0, 0, A3, 0, D4, 0, 0, 0], bass=[D3, D3, A2, A2], w="tri", vm=.03)
tr.noise(C.burned, 1.6, .03, 2)                                     # the camp crackles
# false peace: bright and curious, then the argument is settled
tr.loop(L[10], L[14], bpm=104, mel=[G4, 0, B4, D5, 0, B4, G4, 0, A4, 0, C5, E5, 0, C5, A4, 0], bass=[G3 / 2, G3 / 2, C3, D3], drum=.02)
# the horse comes in and the feast: fast and festive
tr.loop(L[14], C.until, bpm=138, mel=[C5, E5, G5, E5, C5, E5, D5, 0, F4, A4, C5, A4, G4, B4, D5, 0], bass=[C3, C3, F3, G3], drum=.05)
tr.loop(C.until, L[16], bpm=66, mel=[E5, 0, C5, 0, G4, 0, 0, 0], bass=[C3, G3 / 2], w="tri", vm=.03)          # ... and it winds down to a lullaby
# the tense night: almost nothing, low and slow
tr.loop(L[16], L[20], bpm=68, mel=[0, 0, E4, 0, 0, 0, F4, 0, 0, 0, E4, 0, 0, D4, 0, 0], bass=[A2 / 2, A2 / 2, A2 / 2, B3 / 4], vm=.016, vb=.05)
tr.tone(C.creaked, 170, 330, .7, .035, "sq", 2)                     # the hatch creaks
for s in C.SLIDES: tr.tone(s, 520, 260, .5, .025, "tri", 4)          # down the rope
tr.tone(C.lifted + .5, 90, 60, .9, .06, "tri", 2)                   # the doors swing
# the fleet and the fall: heavy, with a drum
tr.loop(L[20], L[22], bpm=96, mel=[A4, A4, 0, C5, B4, 0, A4, 0, G4, G4, 0, B4, A4, 0, E4, 0], bass=[A2, A2, G3 / 2, E3 / 2], drum=.06, vb=.05)
# the quiet ending: a music box
tr.loop(L[22], DUR, bpm=72, mel=[A4, 0, C5, 0, E5, 0, C5, 0, G4, 0, B4, 0, A4, 0, 0, 0], bass=[A2, F3 / 2, E3 / 2, A2], w="tri", vm=.03, vb=.03)

for t in C.POPS: tr.pop(t)
for t in C.THUDS: tr.thud(t)
tr.save("music.wav")
