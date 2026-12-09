# Options as Silver Bullets: research notes

Everything spoken or shown in the film is listed here. The paper is the only source for numbers; a few lines of standard background
(what short selling is, what an option is) are marked as background. Nothing was looked up on the web for this film.

## The paper, as its own text gives it

Ravi Kashyap. "Options as Silver Bullets: Valuation of Term Loans, Inventory Management, Emissions Trading and Insurance Risk
Mitigation using Option Theory". The text read is dated March 27, 2022 and says: "Edited Version: Kashyap, R. (2022). Options as Silver
Bullets: Valuation of Term Loans, Inventory Management, Emissions Trading and Insurance Risk Mitigation using Option Theory. Annals of
Operations Research, XX (S.I.: Business Analytics and Operations Research), 001-041." The volume ("XX") and pages ("001-041") are
placeholders in the text, so the film shows only "Annals of Operations Research, 2022 (edited version)".
Affiliations given: Estonian Business School, Tallinn / Formation Fi, Hong Kong / City University of Hong Kong. The author's e-mail address
is in the text; it is not shown, spoken or sent anywhere.

The text was extracted from a PDF: the figures are missing and the formulas are garbled.

## Section by section, in plain words

- **1 Abstract.** Models to price long-term loans in securities lending. Such deals "can be viewed as contracts with optionality embedded
  in them", so established derivative methods can price them. Numerical simulations show the models can be used. A heuristic values
  directly from the historical time series instead of estimating parameters first. An illustration for inventory management, emissions
  trading and insurance risk mitigation.
- **2 Introduction.** Most earlier work on securities lending asks whether lending activity predicts returns; little considers the players'
  incentives. Nine listed contributions: pricing term loans; seeing them as options (which could let derivative desks and "delta-one" desks
  share tools and people); simulations on simulated data because real data "is difficult to obtain"; the history heuristic; possible use
  for supply chains, emissions trading and insurance; sell-side desks get a theoretical basis, buy-side firms can lock in their cost of
  borrowing; "one of the least explored, yet profit laden, areas"; first such application "to our limited knowledge"; the tools "as silver
  bullets for combating uncertainty and to aid improved decision making". Footnote 3 gives market size figures from DataLend for
  22 June 2015 and an FSOC estimate of who lends (retirement and pension funds 50%, mutual funds 35%, endowments 8%, insurance 6%).
- **3 Fundamentals.** 3.1: an intermediary (the lending desk) sits between an inventory supplier (a long-only asset manager) and end
  borrowers (hedge funds, derivative traders, market makers) who have short positions. Term loans are decided for a fixed term, "can be
  arranged for three to six months", with fees fixed when the loan is made; on regular loans the intermediary can change the fee daily.
  Definition 1: "A long term loan is a structure wherein the intermediary will guarantee a certain quantity to a short seller for a
  certain time period at a fixed loan rate or within a band of rates." The intermediary must provide the shares; the short seller "can
  choose not to take on all the shares"; if the intermediary cannot meet the obligation it "will be liable for certain contractual
  commitments". Assumption 1: the availability of shares is modelled as a geometric Brownian motion. Availability is not a traded asset,
  so the paper calls its method a "pseudo real option" methodology. 3.2: short sellers benefit because regular loans can have the rate
  changed daily, the quantity reduced, or be closed forcibly ("a recall"); "they would be willing to pay more for term loans". Term loans
  "have been offered by short selling desks for at-least the last ten to eleven years", yet "to our awareness, there is no rigorous work
  that provides a pricing methodology". "The global securities on loan is around 2 trillion USD (Figure 2)." More than 10% of securities
  have loan rates above 5% a year, some almost 25%. No data on the size and profitability of term loans. 3.3: warnings about
  uncertainty and unintended consequences; profits may erode as valuation improves; "extreme caution should be the rule rather than the
  exception".
- **4 The models.** A simple term loan "can be modeled as a Binary American cash or nothing / asset or nothing put option": it pays a
  fixed amount if a condition is met during its life. The underlying is the availability of shares; the barrier is the number of shares
  on the term loan; the event is availability falling below that number. 4.1: availability is the sum of internal inventory, exclusive
  holdings (used and unused), external borrows and other supply; the borrow process is "highly volatile"; all processes and stock price
  and borrow rate are taken as independent geometric Brownian motions; no closed-form solution is known for the whole system. 4.2: "a
  term loan becomes an American down-and-in binary put option with the availability process being equivalent to the underlying price
  process. The strike and the time to expiration are the quantity and the time period of the term loan respectively. The volatility
  governing this option is the volatility of the availability process." Two simple payoffs: a constant payment at the first breach, or a
  payment proportional to the time left. A closed-form formula exists for the first (Eq. 9). 4.3: more realistic payoffs (a payment every
  time the line is crossed, Proposition 1; the cost of holding stock to cover the shortfall; adding the borrow rate; the desk's whole
  revenue; a client whose demand itself varies), valued by simulation.
- **5 Other uses.** 5.1 inventory: "the demand process can be modelled as the underlying price and when it breaches barriers indicative
  of the level of supply or inventory, cash-flows (costs or revenues) can be accumulated". Formulas are given in parallel to section 4.
  5.2 emissions: related "indirectly through the demand process"; higher demand means more output and more emissions; options on demand
  crossing upper limits "will indicate when emission thresholds might be breached". 5.3 insurance: claims in a period dictate how much
  reinsurance is needed; contracts can depend on whether upper limits on claims are breached. The paper says it "briefly outline[s]"
  emissions and insurance and hopes "to develop these applications further in subsequent papers".
- **6 Valuing from history.** A heuristic: take the historical series, scale its start to today's starting value, split it into
  portions, value the contract on each portion and average. "Nothing is lost in translation" by estimating parameters first. Illustration:
  a simulated series of "about 2590 observations, equivalent to say ten years", split into ten non-overlapping portions or nineteen
  half-overlapping ones, each 259 observations. Open questions: convergence; efficiency against standard methods. 6.1: the test data is
  simulated: one hundred hypothetical securities, 252 trading days.
- **7 Results.** 7.1 the closed-form grid (Figure 8, missing; the numbers are in the text). 7.2 a Monte-Carlo engine written in R; 611
  scenarios per valuation; iterations from 5,000 to 50,000; "the total computer time required to perform these valuations was around 56
  hours". A proportional payoff is valued lower than a constant one. "We get somewhat similar results on a heavy duty option pricing
  engine with actual loan rates and availability inputs" (not shown in the paper).
- **8 Improvements.** Jumps in the processes (seen "to a greater extent in the borrow, exclusive holdings, availability and inventory
  processes"); stochastic volatility; correlations (independence was assumed; "a more realistic assumption of positive correlations ...
  would make the results more realistic"); the sum of the parts may not behave like the assumed process; interest rate kept constant;
  pricing from history "may not be arbitrage free"; sensitivity "needs to be investigated further"; which valuation to use is "a key open
  question".
- **9 Conclusion.** "A theoretical foundation supplemented with numerical results for a largely unexplored financial business."

## Usable: what the film may say or show (with section)

1. A lending desk (the intermediary) sits between owners who supply shares and end borrowers who are short sellers. (3.1)
2. Owners include retirement and pension funds. (footnote 3b) The film says "such as pension funds" and gives no percentage.
3. On regular loans the fee can change daily, the quantity can be reduced, and the loan can be closed forcibly, "a recall". (3.1, 3.2)
4. A term loan: the intermediary guarantees a quantity for a period at a fixed rate. (Definition 1, 3.1)
5. Such loans "can be arranged for three to six months". (3.1)
6. The borrower can choose not to take all the shares; the intermediary must provide them and is liable if it cannot. (3.1)
7. Short sellers "would be willing to pay more for term loans". (3.2)
8. Term loans offered "for at-least the last ten to eleven years"; the paper knows of "no rigorous work that provides a pricing
   methodology". (3.2) Film: "for at least ten years".
9. "The global securities on loan is around 2 trillion USD." (3.2, Figure 2) Film: "around two trillion dollars".
10. The supply the desk can draw on (its "availability") fluctuates; the borrow process is "highly volatile". (3.1, 4.1)
11. The term loan seen as an option: underlying = availability; strike/barrier = quantity promised; expiry = the term; volatility =
    the volatility of availability; a payment when availability falls below the quantity. (4, 4.2)
12. The intermediary is "the writer of the contract". (6.1)
13. The valuation is an expectation of the payoff (E0[...] in Eq. 7): an average over possible paths. (4.2)
14. Option pricing methods are established: the paper cites Black and Scholes (1973) and Merton (1973). (4) Film: "since the nineteen
    seventies".
15. Baseline example: availability starts at 10,000; drift 100%; volatility 100%; term loan amount 5,000; payment on breach 1,000;
    one year: valuation 225.83 currency units. (7.1)
16. Two years: 246.16. (7.1)
17. Volatility 10%, 50%, 100%, 150%: 0, 3.43, 225.83, 508.56. (7.1)
18. Availability starting at 8,000 and 6,000: 370.51 and 694.81. (7.1)
19. "The valuation is most sensitive to the volatility and starting value (with reference to the strike) ... though further analysis
    needs to be carried out." (7.1)
20. Longer expiry, higher volatility, start closer to the strike all "lead to higher valuations". (7.1)
21. More realistic structures have no known closed form; a Monte-Carlo engine (5,000 to 50,000 iterations) values them. (4.1, 7.2)
22. "Around 56 hours" of computer time. (7.2)
23. The data is simulated; real data "is difficult to obtain". (2, 6.1)
24. "Somewhat similar results" with actual inputs on an industry engine, reported but not shown. (7.2)
25. The history heuristic; ten years (about 2,590 observations) split into ten portions of 259. (6)
26. Inventory: demand is the wandering quantity, the level of inventory is the barrier, costs accumulate on breaches; shortage and excess
    both have costs (stock-out cost r, salvage value s below the wholesale price). (5.1)
27. Emissions: higher demand, more output, more emissions; an upper limit on demand indicates when an emissions threshold might be
    breached. (5.2)
28. Insurance: claims are the quantity; contracts depend on upper limits on claims; this dictates reinsurance cover. (5.3)
29. Emissions and insurance are "briefly outline[d]"; none of the three is tested with data. (5)
30. Limits the paper names: jumps; independence assumed; simulated data; "extreme caution should be the rule rather than the exception".
    (8, 3.3)
31. "Silver bullets for combating uncertainty and to aid improved decision making". (2, item 9)

Arithmetic used in the narration: 694.81 / 225.83 = 3.08 ("roughly triples"); 508.56 / 225.83 = 2.25 ("more than doubles");
225.83 rounds to 226, 694.81 to 695, 508.56 to 509, 246.16 to 246, 3.43 to "about three".

## Background that is not from the paper (standard, no numbers)

- Short selling: an investor who expects a price to fall borrows a share, sells it, and later buys it back to return it. The paper
  assumes this and does not explain it.
- An option is a right without an obligation, bought for a fee (the premium); the seller keeps the fee and carries the risk. A put option
  pays when a price is below a set level, which is why it is often compared to insurance.

## Invented for the film

- Nora (who runs a lending desk), Felix (a fund manager who wants to borrow) and the pension-fund owner are invented. Nora's deal (5,000
  shares for three months) is invented; the 5,000 echoes the paper's example, and three months is inside the paper's "three to six
  months". The paper's own example runs for one year, and the film says so ("for a year").
- The three "obvious answers" in chapter II (charge the ordinary fee; add a guess) are the film's framing of the gap the paper
  describes in 3.2, not claims from the paper. "Too low ... too high" is plain reasoning, said as such.
- The wandering lines on the charts are illustrative drawings made with a seeded random walk; they are labelled as an illustration and
  are not the paper's figures. The bar charts use only the numbers in items 15 to 18.

## What the narration ended up using

Spoken figures: 5,000 shares and three months (Nora's invented deal); "around two trillion dollars" (item 9); "three to six months"
(item 5); "at least ten years" (item 8); ten thousand, five thousand, a year, one thousand (item 15); "about two hundred and twenty-six"
(225.83, item 15); six thousand and "about six hundred and ninety-five" (694.81, item 18); "about three" (3.43) and "about five hundred
and nine" (508.56) (item 17); "ten years of history into ten pieces" (item 25).
Shown but not spoken: the exact values 225.83, 694.81, 3.43, 508.56 and the volatility settings 50%, 100%, 150% in small source lines;
the paper's name for the simplest structure ("American down-and-in binary put option", section 4.2); the citation of Black and Scholes
(1973) and Merton (1973); the quotation "extreme caution should be the rule rather than the exception" (3.3); "silver bullets for
combating uncertainty" (2).
Left out of the film although usable: the two-year value 246.16 (item 16), the 8,000-share value 370.51 (item 18), the 10% volatility
value 0 (item 17), the drift results, the 56 hours of computer time (item 22), "somewhat similar results" with real inputs (item 24),
the loan-rate figures of 3.2, who the lenders are by share (footnote 3), the more realistic payoff structures of 4.3 one by one, the
"synergies" between derivative and delta-one desks, and the alternate "term borrow" structure (Remark 1).

## Analogies, and where each breaks down

- **A ticket held for a small fee** (an option is a right, not a duty). Breaks down: a real option has a market price that moves; a
  held ticket does not.
- **Insurance** (a put pays only if something falls below a line; Nora "sells cover" to her client). Breaks down: insurers price from
  claim statistics; option theory prices by arguments about trading the underlying, and availability cannot be traded, which is why the
  paper calls its method a "pseudo real option".
- **A wandering line and a flat line** (availability and the promised quantity). Breaks down: the paper's line moves smoothly by
  assumption; the paper says real supply can jump.
- **Replaying history in pieces** (the heuristic). Breaks down: the past is one path cut up, not independent futures; the paper lists
  this as an open question and notes the price "may not be arbitrage free".

## Do not say

- That the method is used in the market, is proven, or makes money. It is a proposed model tested on simulated data.
- That the film's chart lines are data.
- Any percentage for volatility without saying what it means; the film says "how jumpy the supply is".
- "Risk-free", "arbitrage", "delta-one", "Brownian motion", "barrier option", "binary put" in narration (terms not explained).
  "American down-and-in binary put option" appears once on screen as the paper's own name for it, small.
- The DataLend figures of footnote 3 (a 2015 snapshot from a secondary source); only the "around 2 trillion" of section 3.2 is used.
- Anything about what a listener should do with money. The sources card says "not financial advice".
- The author's e-mail address, or any drawing of the author.

## Unreadable or uncertain

- Figures 1 to 13 are missing from the text (the structure diagram, the market-size charts, the simulation tables). Figure 2 is the
  stated source of "around 2 trillion USD", but its date and provider cannot be read.
- Equations 9 and 10 (the closed form), 11 to 27 (the extensions), 28 to 36 (inventory) and Proposition 1 are garbled. The film
  describes them in words only and shows no formula.
- The simulation tables (Figures 9 to 12) are missing; from 7.2 only the sentences in the text are known. The film does not quote the
  Monte-Carlo values (0.0 to 560.4; 91.03 to 165.91; 254.6 to 355.75) because the baseline they belong to (Figure 12) is missing.
- The journal volume and pages are placeholders in this version.
- What currency or unit the example's "1000" and "225.83" are in is not said ("currency units"). The film says "units of money".
