# Research: The Frog That Settles (the alternating harmonic series)

**Source.** Ravi Kashyap, "A Lone Ranger, Two Smoking Barrels and the Dirty Dozen: Confirming the Harmonious Nature (Convergence) of the
Alternating Harmonic Series and Some Serious Series Stuff", Mathematics Teaching Research Journal, Vol 18 no 4 (Golden Fall 2026),
pp. 123-183 (the PDF supplied by the person, 61 pages). Everything said or shown comes from this paper, or is arithmetic on what it
states (marked "our arithmetic"). Page numbers are the journal's.

## Spoken or shown, and where it is in the paper

| In the film | Where in the paper |
|---|---|
| The harmonic series 1 + 1/2 + 1/3 + 1/4 + ... | Section 4 (p. 133); End-note 7 |
| It diverges ("the total grows for ever") | Abstract; Section 4: "The harmonic series is known to be divergent" |
| "First proved by Nicole Oresme, around 1350" (caption only) | Section 4 (p. 133): "The first proof of the divergence of the harmonic series was given by Nicole Oresme in around 1350" |
| "it passes any mark you choose" | What divergence means; Section 4 cites Boas & Wrench on the smallest n for which the partial sum "exceeds a given number" |
| The alternating harmonic series 1 - 1/2 + 1/3 - 1/4 + 1/5 - 1/6 + ... | Equations 2 and 17 (pp. 133, 136) |
| It converges, and its sum is ln 2 (the flag "ln 2"; "1 - 1/2 + 1/3 - 1/4 + ... = ln 2" at the end) | Section 4 (p. 133): "The sum of the alternating harmonic series is equal to the natural logarithm of 2"; Equations 2, 4, 32 |
| The paper "proves it in small, simple steps" | Abstract: "proofs that are simple yet formal"; Section 4: "We have given detailed steps" |
| Step one: (1 - 1/2) + (1/3 - 1/4) + (1/5 - 1/6) + ... = 1/2 + 1/12 + 1/30 + ... | Equations 18 and 19 (p. 136) |
| "pair by pair, the total only goes up" | After Equation 22 (p. 137): the partial sums "form a monotonic increasing sequence" |
| Step two: each gain is less than one over an odd number squared: 1/2 < 1, 1/12 < 1/9, 1/30 < 1/25 | Equations 21-23 (p. 137): each term 1/((2n-1)(2n)) is 1/(2n-1)^2 minus something positive, so the sum is below the sum of 1/(2n-1)^2 |
| The Basel problem: 1 + 1/4 + 1/9 + 1/16 + ... = pi^2/6 | Equations 25, 26 (p. 138); End-note 17 |
| The even squares are a quarter of the total, pi^2/24; what is left, the odd squares, is pi^2/8 (shown: pi^2/6 - pi^2/24 = pi^2/8) | Lemma 1, Equations 27-31 (pp. 138-139) |
| The top line of the wall shot: 1/2 + 1/12 + 1/30 + ... < 1 + 1/9 + 1/25 + ... = pi^2/8 | Equations 23, 24, 31; Proposition 1: 0 < sum < pi^2/8 |
| "Only goes up, and cannot pass a wall, has to settle. That is the proof." | p. 137: "convergent since its partial sums are monotonic and bounded (Theorem 3.24, Rudin 1964)" |
| "Split each gain a different way": 1/12 = 1/9 - 1/36 | Equation 21 (p. 137), its second bracket: 1/9 - (1/9)(1/4) |
| New sum: 1/(1·1^2) + 1/(2·3^2) + 1/(3·5^2) + ... = pi^2/4 - ln 4 | Corollary 1, Equation 33 (p. 139): sum of 1/(n(2n-1)^2); also Equation 5 |
| "exact answers made from pi and logarithms" | Equations 5-16 (p. 135) |
| "The same trick works on a famous series for pi": 1/(1^2·3^2) + 1/(5^2·7^2) + 1/(9^2·11^2) + ... = ((pi-1)^2 - 1)/32 | Section 6.1, Proposition 2 (pp. 142-143), Equation 6; it starts from the Leibniz series for pi (End-note 20) |
| One lemma, two propositions, twelve corollaries, called the Lone Ranger, the Two Smoking Barrels and the Dirty Dozen | Section 4 (p. 134) and Section 9 (p. 152): "the two smoking barrels" are the propositions, "the dirty dozen" the corollaries, "the lonely lemma ... becomes 'the lone ranger'" |
| The author checks one new sum on a computer | Section 7.1 (p. 150): the series of Corollary 1, computed in R with the Rmpfr package |
| pi^2/4 - ln 4 = 1.0811067391... | Equation 72 (p. 150) |
| After 1 term the gap is 0.0811...; after 100 terms 0.0000124...; after 143,000,000 terms 0.000000000000000055... | Figure 4 (p. 173): "1 : 0.08110673915...", "100 : 1.24581785...e-5"; Figure 5 (p. 174): "143000000 : 5.5168199...e-17" (written out as decimals and cut off, not rounded) |
| "about eight hundredths", "about one hundred-thousandth" (spoken) | The same figures, rounded for speech |
| "Closer and closer to zero, but never zero" | Section 7.1 (p. 150): "the difference will get closer and closer to zero but it will never be zero" |
| "A monster is anything we do not know well" | Definition 1 (p. 129) |
| "A wall of symbols can be a monster" | Section 2.1 (p. 128): the monster grown-ups fear is "also known as mathematical equations" |
| "Show every step"; "Mathematics without the steps is like a treasure hunt without the clues" | Section 2.1 (p. 130) |
| The stepping stones: addition, fractions, algebra, infinity | Section 3 (p. 131): "The main ideas that are necessary to understand this article are: Addition, Fractions, Algebra and Infinity" |
| "Get confused. Get frustrated. But please, don't panic." | Figure 3 (p. 172): "Get Confused and Frustrated But Please Don't Panic"; p. 129 |
| The author could not easily find these simple results anywhere | Abstract; Section 4 (p. 134); Section 8 (p. 152) |
| Some knowledge may be getting lost, or just harder to find, "which is often the same thing" | Abstract: "which is the equivalent of getting lost in many cases" |
| The remedy: fewer, carefully chosen words, so that a title can help find what was lost | Section 9 (p. 153): "any message conveyed with fewer carefully chosen words will increase its likelihood of being retrieved"; "if the title ... has remained in our thoughts, we will recover - or recreate - whatever has been forgotten" |
| The pearl among the pages | Section 9 (p. 153): "sprinkles of pearls" from "buckets of shells", "nuggets of knowledge" from "tons of trash" |

## Our arithmetic (true, but not printed in the paper)

- The hops in the harmonic shot land on the partial sums 1, 3/2, 11/6, 25/12 ...: the total first passes 2 at the fourth term (25/12 = 2.083),
  first passes 3 at the eleventh (3.0199) and first passes 4 at the thirty-first (4.027). The paper only says that the series diverges.
- The zig-zag lands on 1, 1/2, 5/6, 7/12, 47/60 ... (22 hops are drawn). The flag stands at ln 2 = 0.6931 and the wall at pi^2/8 = 1.2337 on
  the same scale; neither decimal is shown or spoken.
- The gold bars are the pair totals 1/2, 7/12, 37/60 ...
- 1/12 = 1/9 - 1/36 is the n = 2 case of Equation 21.
- 1/(1·1^2), 1/(2·3^2), 1/(3·5^2) and 1/(1^2·3^2), 1/(5^2·7^2), 1/(9^2·11^2) are the first three terms of Corollary 1 and Proposition 2, written
  out; the first three terms of the second sum give 0.11203 against ((pi-1)^2 - 1)/32 = 0.11208.

## Ours, not the paper's

- The pond, the log as a number line, the two frogs (Hob and Zig), the stone wall, the lily pads, the cattails, the pages and the pearl on
  its rock are our staging. The paper has no characters. Its own word for the two series is "siblings", which is why the frogs are brother
  and sister.
- "Here is an old puzzle about adding", "a sum that goes on for ever is called a series", "we say it diverges / converges" and the pictures
  of them are our plain-language definitions; the paper assumes these words.
- The film's title, "The Frog That Settles", is ours.
- The monster in the reeds is our drawing of Definition 1. The paper's own Figure 1 uses film stills, which are not copied.
- The Lone Ranger is shown as a single lily pad, the Two Smoking Barrels as two cattails shedding fluff and the Dirty Dozen as twelve small
  pads. The films the paper names in its end-notes are not depicted.
- The tag "a title that says it all" is our wording for the paper's remark that the summary "should be present in the title".

## Left out

The finance classroom dialogue and p = E(mx); Corollaries 2 to 12 one by one, the double series, Apery's constant and the zeta function; the
Mercator series; the Riemann rearrangement warning (Section 6.2); Mathematica and Wolfram Alpha checks; the call for music and stories
alongside every mathematical paper; "Involvement Quotient".

## Uncertain or to be aware of

- The paper's proof, as written, shows that the totals taken two terms at a time rise and stay below pi^2/8, and concludes convergence.
  Strictly, that settles the even partial sums; the odd ones differ from them by one term, 1/(2n+1), which shrinks to nothing. The paper
  does not spell this last step out and the film does not either: it says "pair by pair".
- The wall at pi^2/8 is not where the total settles; it is only a ceiling. The film shows the gap and labels it "never reached", and
  marks the true limit, ln 2, separately. That the limit is ln 2 is quoted by the paper from earlier work, not proved by its own method.
- The paper says its results are "seemingly new" and also that it believes they "are surely known". The film says "new sums appear"
  in the sense of sums newly derived in the paper.
- Year: the journal issue is dated Golden Fall 2026.
- The narrator is a synthetic voice. How it says "Kashyap" has not been heard.
