# The Perfect Marriage: research notes

Everything the film says or shows is listed here. Change the script and this file together.

## The source

Ravi Kashyap, "The Perfect Marriage and Much More: Combining Dimension Reduction, Distance Measures and Covariance".
The text read is the author's version dated January 30, 2020 (affiliations: SolBridge International School of Business / City
University of Hong Kong). It gives the edited version's citation as:

> Kashyap, R. (2019). The perfect marriage and much more: Combining dimension reduction, distance measures and covariance.
> Physica A: Statistical Mechanics and its Applications, 536, XXX-XXX.

(The page numbers are "XXX-XXX" in the text, so the film shows no page numbers.) The author's e-mail address is in the paper
and is not shown, spoken or sent anywhere. The text was extracted from a PDF: formulas and all figures are garbled or missing.

## What each section says, in plain words

- **1 Abstract, 2 Introduction.** People collect more and more data to decide better, which leads to an "information explosion".
  Comparing a few things is manageable; comparing large groups made of many parts is hard. The paper offers a measure for
  comparing such groups: it "marries" the Bhattacharyya distance (a measure of similarity between distributions) with the
  Johnson-Lindenstrauss Lemma (a technique for reducing dimensions). Two data sets may have a different number of variables or
  observations; the JL Lemma reduces one of them so both have the same number of dimensions, and then the distance can be
  applied. How different the distance measures of different entities are ("markets, universities, hospitals, countries, cities,
  farms, forests, groups of securities") tells how different they are, "aiding participants looking for diversification or
  looking for more of the same thing". It also shows a relationship between covariance and distance, an asset pricing
  application, a biological application, and numerical illustrations from six markets. All propositions are stated to be new.
- **3.1 Bhattacharyya distance.** (Bhattacharyya 1943; 1946.) The distance is the negative logarithm of the Bhattacharyya
  coefficient. The coefficient lies between 0 and 1 (1 when the two populations are identical); the distance lies between 0 and
  infinity. It needs the two populations to have the same number of variates. Formulas for normal and multivariate normal
  distributions are given (they use the means and the variances / covariance matrices, so spread matters, not only the centre).
  Other measures are reviewed (Mahalanobis, Kullback-Leibler, Hellinger, chi-squared).
- **3.2 Dimension reduction.** "A key requirement to apply the Bhattacharyya distance in practice is to have data-sets with the
  same number of dimensions." Johnson & Lindenstrauss (1984): any set of n points in Euclidean space can be embedded in a number
  of dimensions of the order of log n without distorting the distance between any pair of points by more than a factor of
  (1 ± ε). Principal component analysis (PCA) "is only useful when the original data points are inherently low dimensional";
  the JL Lemma "requires absolutely no assumption on the original data", and the reduced number of dimensions does not depend on
  the original number. One such map: multiply by a matrix whose entries are drawn independently from a normal distribution.
- **4.1 Game of darts.** The marks on a dartboard represent the skill of the thrower (novice, intermediate, advanced). If the
  marks are mapped to a line by a transformation that keeps the distances between them bounded, "a flavor of the skill level
  would be retained" and one could identify the category of the thrower.
- **4.2 and Appendix 12.** A soda can or a laptop lit from different directions throws different shadows on a flat surface. A
  great deal can be learned from the shadow; "there is definitely some loss"; the shadow changes with the angle of the light
  (the particular random distribution used) but the object is unchanged. If one object is known only in a lower dimension, the
  best one can do is bring the other down to that dimension and compare there (the shadow of a thief on camera footage). The
  paper itself notes a difference: a shadow projects only certain points, while the JL transformation maps every point. It also
  says it is better to work in the highest dimension one can afford.
- **5.1 to 5.4.** New results on what kind of distribution results when data is reduced with the JL Lemma: log-normal data
  becomes a sum of "normal log-normal mixtures" (Proposition 1), normal data a sum of "normal normal products" (Proposition 2).
  Variables that are only positive ("prices, quantities traded, or volatilities") are reasonably assumed log-normal at first.
  Because those are awkward, the paper derives the Bhattacharyya distance for truncated normal distributions, bounded below,
  above or both (Propositions 3 and 4, one and many variables), and describes discrete approximations as a practical alternative.
- **5.5 Covariance and distance.** For Y = X and Y = −X the distance between the distributions is zero in both cases, but the
  covariance is positive in one and negative in the other. "Hence distance is not a substitute for covariance but rather a very
  useful complement." Proposition 5 extends Stein's Lemma without requiring normality; Proposition 6 gives equations relating the
  Bhattacharyya coefficient and the covariance.
- **6, 6.1, 6.2.** Possible uses: shopping patterns, trade flows, traffic and accidents across regions. An asset pricing
  rewriting (Proposition 7). A biological example: heart rate, blood sugar and other properties measured on the same days in
  different regions with different numbers of participants; reduce the larger table to the smaller and compute the distance.
- **7.1.** Closing prices for most securities from six markets, Jan 01, 2014 to May 28, 2014. Singapore, with 566 securities,
  has the fewest. Even after reducing the others, a proper comparison "would need more than two years worth of data", so as a
  simplification each market is first reduced with PCA (so the number of tickers is comparable to the number of days), or a
  random sub-universe of securities is taken. With PCA on the full sample the answer depends on the number of significant digits
  kept: AUS - SGP are the most similar with two significant digits and AUS - HKG with six; the paper reads this as loss of
  information with PCA. On the random sub-universe, the magnitudes of the distances differ greatly between PCA and JL, and JL
  "produces consistent results": AUS - IND are the most similar in iteration one and in iteration five. Each JL iteration uses a
  different random matrix, so the distance is slightly different each time, within the JL bound; when two pairs are close, the
  order can be inconsistent between iterations.
- **7.2 to 7.5.** The same for trading volumes, open, high and low prices, and sixty-day moving volatilities of close price and
  volume. For volumes PCA and JL give similar results (AUS - GBR most similar). "Prices are from the most dissimilar or distant
  distributions, volatilities are less similar and volumes are from the most similar or overlapping distributions." For volume
  volatility, AUS - SGP are most similar in iteration one and AUS - GBR in iteration five.
- **7.6.** Planned, not done: a United Kingdom crime data study; a Hong Kong and Shanghai comparison across sectors.
- **8 Future research / limits.** The time series is short; dimensions were first reduced by PCA or random sampling; the simple
  multivariate normal formula for the distance was used, not the more accurate ones derived in the paper; seven variables per
  market (open, close, low, high, volume, close volatility, volume volatility) are not yet combined; results are for one time
  period and "the same entities for a different time period could give entirely different results", so a real application
  should recompute on a rolling basis; the distance is not standardised; the order of close pairs can flip between JL iterations
  and bounds for this need theoretical work.
- **9 Conclusions.** The combination is called "an example (the example?) of perfectly harmonious matrimony".
- **Appendix 13.** A comparison is a precursor to a decision; there is no objective measuring stick for comparison.
- **Appendices 14, 15.** Proofs, and R code for the JL transformation, a Bhattacharyya distance routine and a PCA rotation.

## Usable (each claim or number, and where it is from)

1. Six markets are compared (Abstract; 7.1).
2. The data: closing prices for most securities, Jan 01, 2014 to May 28, 2014 (7.1). "About five months" is our arithmetic.
3. Singapore, 566 securities, the fewest of the six (7.1).
4. A proper comparison would need "more than two years worth of data" (7.1).
5. Markets named in the text by code: AUS, SGP, HKG, IND, GBR (7.1 to 7.5). These are the standard three-letter country codes
   for Australia, Singapore, Hong Kong, India and the United Kingdom. The sixth market is named only in a figure we cannot read.
6. PCA, full sample, closing prices: AUS - SGP most similar with two significant digits, AUS - HKG with six (7.1). The paper
   attributes this to loss of information with PCA.
7. JL, random sub-universe, closing prices: AUS - IND most similar in iteration one and in iteration five (7.1; 7.4.1).
8. Prices the most distant, volumes the most overlapping, volatilities between them (7.5). The paper's words are "volatilities
   are less similar"; "in between" is our reading of that sentence, and is the only reading that fits the other two clauses.
9. Volume volatility: AUS - SGP in iteration one, AUS - GBR in iteration five (7.5): the example of an order that flips.
10. Each JL iteration uses a different random matrix; the distance is slightly different each time, within the bound (7.1; 8).
11. Results hold for the time period studied; another period could give entirely different results; use rolling windows (8).
12. The simple multivariate normal formula was used in the examples (8). A real application "would benefit immensely from more
    history" (8).
13. Bhattacharyya's measure: 1943 and 1946 (3.1). Spoken as "the nineteen forties".
14. Johnson and Lindenstrauss: 1984 (3.2). "Two mathematicians" is standard background (William B. Johnson, Joram Lindenstrauss).
15. The JL Lemma: any set of points; far fewer dimensions; the distance between every pair changes by no more than a small
    chosen margin; no assumption on the data; done by multiplying with a random (normal) matrix (3.2, Lemma 1).
16. The Bhattacharyya distance needs both sides to have the same number of dimensions (3.2).
17. PCA is only useful when the data is inherently low dimensional (3.2).
18. Distance zero when the two distributions are identical; no upper limit (3.1, equations 5 and 6).
19. Darts (4.1) and the soda can and its shadows (Appendix 12).
20. Y = X and Y = −X: same distance (zero), opposite covariance; "not a substitute ... a very useful complement" (5.5).
21. A formula linking covariance and the Bhattacharyya coefficient is derived (Proposition 6).
22. The distribution after the reduction is worked out (Propositions 1, 2) and the distance for truncated distributions
    (Propositions 3, 4); prices are "only positive" (5.1), the truncated normal is "bounded below, above or both" (5.3).
23. Entities that could be compared: markets, universities, hospitals, cities (Abstract).
24. "Diversification or ... more of the same thing" (Abstract).
25. The medical example: heart rate, blood sugar, regions with different numbers of participants (6.2).
26. The planned United Kingdom crime study (7.6.1): planned, not carried out in this paper.
27. "Perfectly harmonious matrimony" (9).
28. More data is being collected to improve decisions (2). "A comparison is a precursor to a decision" (Appendix 13).

## Analogies, and where each breaks down

- **Mira and her two tables** (invented). She stands for the paper's "participant" comparing two markets with different numbers
  of securities. The 566 on her desk is the paper's Singapore count; the film says so in chapter VI. She is not in the paper.
- **A cloud of dots** for a distribution. A real data set here has hundreds of dimensions; the picture has two.
- **Two bell curves sliding apart** for the Bhattacharyya distance. Breaks down: the coefficient is not literally the shared
  area under the curves (it is the sum of the square roots of the products), so the film shows no percentage; and real data is
  not a neat bell.
- **Darts** (the paper's own, 4.1). "A beginner's marks are scattered, an expert's are tight" is our plain wording of "the marks
  ... are representative of the skills"; the paper names three levels and gives no pictures.
- **The soda can and the lamp** (the paper's own, Appendix 12). Breaks down, as the paper says: a shadow keeps only some points,
  the JL map sends every point down; and a shadow is cast by light in a fixed way, while the JL "lamp" is a random mix of the
  columns. The film's diagram of dots dropping onto a line is a picture, not a computed JL projection.
- **"Mix the columns at random"** for multiplying by a random normal matrix: each new column is a random weighted blend of all
  the old ones.
- **Two pendulums in opposition** for Y = X and Y = −X (5.5). Our picture of the paper's example; it holds because a pendulum's
  positions are symmetric about the middle.
- **Bea, Jules and Cora** (invented chibi characters carrying a lens, a lamp and a pendulum): the Bhattacharyya distance, the
  Johnson-Lindenstrauss Lemma and covariance. Their initials are a memory aid only; they are not likenesses of anyone.
- **The lens** for the overlap measure and **the lamp** for the dimension reduction are the film's props, not the paper's.

## Do not say

- Not "the method proves which markets are alike", not "the best market", no advice on where to invest. The results are
  illustrations on about five months of 2014 data.
- Not "JL keeps distances exactly", and not "nothing is lost": the paper says "there is definitely some loss".
- Not "PCA is wrong". The paper's claim is narrower: it loses information here and suits inherently low-dimensional data; the
  paper itself uses PCA and random sampling as a shortcut.
- No values of the distances: every table is in a figure that could not be read.
- Not the name of the sixth market. Not the number of securities in any market except Singapore.
- Not "overlap is a percentage of shared area".
- Do not say the crime study or the Hong Kong and Shanghai study were done: they are planned.
- Do not say the covariance of Y = X "is one" as a general fact; say positive and negative, together and apart.
- Do not draw or impersonate the author; name on a card only. No e-mail address.

## Unreadable or uncertain

- All figures (1 to 13): the tables of distances, the list of markets and their ticker counts. Hence no distance values, no
  sixth market, no other counts.
- Most formulas: the Lemma's bound on the number of dimensions, Propositions 1 to 7 and the proofs in Appendix 14 are garbled.
  The film describes them in words only and shows no formula.
- "Volatilities are less similar" (7.5) is ambiguous; see Usable 8.
- Whether "most similar markets" in 7.1 means the most similar pair in the whole table (our reading) or the closest match to
  Australia. The film says "the closest pair".
- The asset pricing application (6.1, Proposition 7) is left out of the film: it cannot be explained to a newcomer in a line
  and its formulas are garbled.

## Outside background (nothing was looked up on the web)

- AUS, SGP, HKG, IND, GBR are the ISO 3166-1 alpha-3 codes of Australia, Singapore, Hong Kong, India and the United Kingdom.
- Johnson and Lindenstrauss were two mathematicians (the paper cites "Johnson & Lindenstrauss 1984").
- Covariance measures whether two quantities tend to move in the same direction or in opposite directions (textbook definition).
- A ruler measures the distance between two points (the "Euclidean distance" of the paper's end-note 9).

## Made for the film (not from the paper)

- **The scatter of distances** in chapter IV (`pieces.jl_demo`): 28 random points in 600 dimensions, multiplied by a random normal
  matrix down to 60 dimensions (the kind of map the paper's Lemma 1 describes), with fixed seeds. Each dot is one pair of points:
  its distance before against its distance after. None of these numbers is spoken or shown; the screen says it was computed for
  this film.
- **The drawn tables** have 10 and 24 columns; these are drawing sizes, not counts. The only count is the paper's 566.
- **The grids of market pairs** show which pair the paper names as most similar. Their tiles carry no values, and the sixth row
  and column are unnamed dots.
- **The three dials** in chapter VII (runs 1 to 3) are a picture of "slightly different each time"; their needle positions are
  not values from the paper.
- **The bar chart of price history** uses the paper's two statements (more than two years needed; 1 January to 28 May 2014
  available, about five months by our arithmetic).
- **The map** is drawn roughly by hand; coasts are schematic. Pins mark the five markets the text names.

## Not financial advice

The film says so in the narration and on the sources card.
