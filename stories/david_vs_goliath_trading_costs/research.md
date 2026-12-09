# Research notes: David vs Goliath (trading costs)

Everything spoken or shown in the film comes from this file. The film's only source is the paper itself; no outside facts were
looked up. Section numbers are the paper's own.

## The paper, as its text gives it

Kashyap, R. (2020). David vs Goliath (You against the Markets), A Dynamic Programming Approach to Separate the Impact and Timing of
Trading Costs. Physica A: Statistical Mechanics and its Applications, 545, 122848.

(The text supplied is the author's version dated April 20, 2020, which gives the citation above as its "Edited Version". The author's
affiliation on it is City University of Hong Kong. The author's e-mail address is in the text and is not used anywhere in the film.)

## What each section says, in plain words

- **1 Abstract.** A model of trading costs that splits the whole price move during an order into Market Impact (the move caused by
  your own trades) and Market Timing (the move caused by everyone else). It is worked out for several rules of how prices move, comes
  with a numerical method for finding the best way to trade, and leads to the result that trading costs are a zero sum game.
- **2 Introduction.** The David and Goliath framing (from Gladwell's 2013 book): the trader is small, the uncertainty of the market is
  the giant, and the paper hopes to offer a tool, like David's sling. It admits that "any weapon might prove to be insufficient". The
  trader's puzzle: trade now, or wait for the next interval. The second component (everyone else) cannot be measured directly; it is
  inferred as the total cost minus the first component.
- **2.1 Deeper intuition.** A price jump up on one of a buyer's own executions is adverse and counted as that buyer's impact; a price
  fall is not, because trading is two-sided: a fall is the seller's impact. With too few sellers, "a buyer can only bid up the price".
  "What we can control is the market impact due to our trades"; timing depends on everyone else. An analogy: each execution moves the
  price from one level to another like a train journey between stations; the ticket price is the cost of the journey, it is the same
  for everyone at that moment, and it rises when more people want to travel. Figures 1 and 2 (not readable in the text) show how
  prices move back after an order ends ("reversion"), for a sample of 148,812 institutional orders from 70+ countries (17 countries
  with at least a thousand orders each); the text says momentum and reversion are higher when volatility is higher. The real data
  cannot be disclosed for confidentiality reasons (footnote 4).
- **2.2 Related literature.** Earlier work (Bertsimas and Lo 1998; Almgren and Chriss 2001 and others) splits costs into temporary and
  permanent impact; the paper says that is elegant but in practice needs the price "a certain interval after the order", and that
  interval is ambiguous. It says existing models "do not allow participants to gauge how they are performing in comparison to the
  other participants". Trading is increasingly automated.
- **3 Dynamic recursive trading cost model.** Dynamic programming (footnote 9: developed by Richard Bellman in the 1950s; breaking a
  complicated problem into simpler sub-problems, recursively). A trading plan is how many shares to buy in each of T periods so that
  all of them are bought by the end. 3.1: the benchmark (Bertsimas and Lo 1998): each purchase pushes the price up in proportion to
  its size, and the price also takes a random step each period.
- **3.2 Terminology.** Total slippage = Market Impact + Market Timing ("Your Price Impact + Price Impact From Everyone Else (Price
  Drift)"). Estimates of both; timing depends strongly on volatility, so the longer the order runs the larger timing can be.
- **3.3 Implementation shortfall.** (Perold 1988, "The implementation shortfall: Paper versus reality"; Treynor 1981.) Paper return
  minus real portfolio return, which is what was actually paid for all the shares minus what they would have cost at the reference
  price, usually the price on arrival (when the decision reached the trader).
- **3.4 Simple formulation.** Impact = for each period, the rise in price (if any; a fall counts as zero) times the shares bought in
  that period. Timing = shortfall minus impact.
- **3.5 Complex formulation.** The same, but each rise is multiplied by all the shares still pending at that time, because a new
  price level affects every share not yet bought. The paper calls this "a more realistic approach".
- **3.6 Zero sum game (Theorem 1).** In any time interval, the sum of market impact and market timing across all participants equals
  zero. "The impact for the buyer shows up as timing for the seller and vice versa." Holds for both formulations (proof in 12.1).
- **4 The model.** 4.1: with the simple formulation under the benchmark price rule, working backwards from the last period (where all
  remaining shares must be bought) gives: with two periods left buy half of what remains, with K+1 left buy one part in K+1; so the
  best plan is equal amounts in each period, the same answer as Bertsimas and Lo. 4.2: with the complex formulation that simple rule
  "no longer applies" and each stage needs a numerical solution. Prices can be negative under the benchmark rule.
- **5 Numerical framework.** Simulate many price paths; on each, starting from the last period and going backwards, find the best
  amounts to buy; then, across all paths, fit a regression that gives the amount to buy in a period from the price and the shares
  remaining (an adaptation of the Longstaff and Schwartz 2001 method for pricing American options). 5.2: sample results (below).
  5.3: Figure 15 (not readable) shows actual trading costs split this way for live institutional trades, April and May 2015.
- **6 Extensions.** Other price rules: an extra source of uncertainty (market conditions or private information); a percentage rule
  in which the no-impact price cannot go negative; limits on how much can be traded, tied to market volume ("volume can have counter
  intuitive effects on the trading costs"); and a link to the bid-offer spread. Most need numerical solutions.
- **7 Conclusions.** Limits and future work: volume and prices are assumed independent; price shocks are assumed normal; prices are
  taken as given from outside rather than built from an order book; only discrete time. Traders "have more control over the market
  impact, which is their vessel to navigate the turbulent seas, which is the market timing."
- **8 to 12.** Acknowledgements (says the techniques were discussed for electronic trading desks), references, figures (captions
  only in the text), notation, worked algebra for the two formulations, and proofs.

## Usable (each with its section)

1. The split: Market Impact = price move caused by your own actions; Market Timing = price move caused by everyone else. (1, 2)
2. Total slippage = market impact + market timing. (3.2 footnote 13)
3. Implementation shortfall = what was really paid minus what the shares would have cost at the reference (arrival) price; the idea
   of "paper versus reality" is Perold's (1988), as cited. (3.3)
4. A price jump up on a buyer's own execution is that buyer's impact; a fall is not; a fall is the seller's impact, because trading
   is two-sided. (2.1 point 1)
5. With too few sellers a buyer can only bid the price up. (2.1 point 1)
6. Timing cannot be calculated directly; it is inferred as the difference. (2)
7. "What we can control is the market impact due to our trades." (2.1 point 3)
8. The train analogy: price levels as stations, the ticket price as the cost of moving between them, the same for everyone at that
   moment, rising with demand. (2.1)
9. Simple version: a jump is charged to the shares bought in that period. Complex version: charged to all shares still pending;
   "more realistic". (3.4, 3.5)
10. Theorem 1: in any time interval the sum of market impact and market timing across all participants is zero; the buyer's impact
    shows up as the seller's timing and vice versa. (3.6)
11. Dynamic programming was developed by Richard Bellman in the 1950s; it breaks a problem into simpler sub-problems. (3, footnote 9)
12. Start at the end: in the last period all remaining shares must be bought. (4.1)
13. Simple version, benchmark rule: with two periods left buy half, with K+1 left one part in K+1; so equal amounts every period.
    Same as Bertsimas and Lo (1998). (4.1, Proposition 2)
14. Complex version: no simple rule; numerical solution at each stage. (4.2)
15. The numerical method: simulate many price paths, solve each backwards, fit a regression giving shares to buy from the price and
    the shares remaining. (5.1)
16. The test set-up: 20 time periods, 100,000 shares, initial price 50, mean and variance over 50,000 simulated price paths. (5.2)
17. Equal slices (the benchmark, "naive strategy"): mean total cost about 5,262,583. The paper's method (complex formulation):
    5,264,706; "comparable". These are the total paid for the 100,000 shares (footnote 20). No currency is stated. (5.2)
18. Variance of total cost: 769,801,363 (paper's method) against 1,120,457,643 (benchmark); "significantly lower". (5.2)
    Arithmetic done here: 769,801,363 / 1,120,457,643 = 0.687, so about 31% lower.
19. The method is "more realistic and adaptive, since the execution amounts change every-time we use it, as the market moves". (5.2)
20. 148,812 institutional orders from 70+ countries; momentum and reversion higher when volatility is higher. (2.1)
21. Real trade data confidential. (footnote 4) Real costs shown for April and May 2015 live institutional trades. (5.3)
22. Limits the paper states: prices can go negative under the benchmark rule (4); volume and prices assumed independent, normal price
    shocks, prices taken as given, discrete time (7); the fitted rule is statistically weaker the more periods remain: "the difficulty
    in predicting optimal executions as the number of remaining time periods increases" (footnote 18); the effect of volatility and
    of liquidity on costs showed no clear pattern and "further investigation is warranted" (5.2).
23. "Any weapon might prove to be insufficient." (2)
24. Impact is the trader's "vessel to navigate the turbulent seas, which is the market timing". (7)
25. Arithmetic done here from item 16: 100,000 shares in 20 equal slices is 5,000 shares a slice.

26. Titles of two earlier papers, from the paper's reference list: Bertsimas, D., and Lo, A. W. (1998), "Optimal control of
    execution costs"; Almgren, R., and Chriss, N. (2001), "Optimal execution of portfolio transactions". (9; discussed in 2.2)
27. Footnote 4 and the end-notes: "The simulation data and related software can be made available upon request."

How the numbers are said and shown: 148,812 is spoken as "nearly one hundred and forty-nine thousand" and shown exactly; 5,262,583
is spoken as "about five point two six million" and shown exactly, beside 5,264,706; the two variances are shown exactly and spoken
only as "about thirty-one percent lower"; "70+" is spoken as "more than seventy".

Words quoted on screen, each as the text has it: "price move caused by their actions" (1); "a more realistic approach" (3.5);
"the impact for the buyer shows up as timing for the seller and vice versa" (3.6); "Prices can be negative under the benchmark law
of motion" (4); "the execution amounts change every-time we use it, as the market moves" (5.2, shortened on screen with an
ellipsis); "comparable" (5.2); "the difficulty in predicting optimal executions as the number of remaining time periods increases"
(footnote 18); "available upon request" (footnote 4, shortened); "any weapon might prove to be insufficient" (2); "what we can
control is the market impact due to our trades" (2.1).

## Invented for the film (not in the paper)

- Maya, a trader: an invented person, to live the problem. The paper has no characters.
- "Before the closing bell", the trading floor, her desk, the receipt, the pinboard: staging. The paper's example has 20 abstract
  time periods, not a day; the film says "twenty time slots" where it uses the paper's numbers.
- The giant drawn as a silhouette made of price bars and a crowd: the film's picture of the paper's "Goliath-like uncertainty".
- The charts are diagrams with no scale: the price line, the jumps and the bars for "shortfall = impact + timing" show the idea, not
  data. No price other than the paper's starting price of 50 is given a number.
- "Footprint" for market impact and "the giant shifting its weight" for timing are the film's words.

## Analogies, and where each breaks down

- **David and Goliath (the paper's).** You are small, the market's uncertainty is huge. Breaks down: nobody defeats the market here;
  the paper itself says any weapon may be insufficient. The film ends on steering, not winning. The market is also not an enemy with
  a will: it is everyone else's trades.
- **An auction: to buy a lot quickly you must offer more.** From the paper's "a buyer can only bid up the price". Breaks down: real
  markets have standing orders at many prices; the film does not go into that.
- **The train ticket (the paper's).** The fare between two stations rises when more people want the trip and everyone on board pays
  it. Breaks down: a fare is set by a company; a market price is set by the trades themselves.
- **The bill split in two.** Shortfall as a receipt with two lines. Breaks down: the second line is not measured, only inferred.
- **Planning a journey backwards from the arrival time (film's own), for dynamic programming.** Breaks down: a timetable is certain;
  Maya's prices are random, so the plan is a rule for what to do in each situation, not a fixed schedule.
- **A boat on a rough sea (the paper's).** Impact is the vessel she steers; timing is the sea.

## Do not say

- That the method beats the market, makes money, or lowers the average cost: in the paper's test the average was about the same.
- That the result is proven in real markets: 5.2 is a simulation.
- "Dollars" for the costs: the paper gives no currency.
- That the lower variance is a lower "risk" in any guaranteed sense; say "in the paper's simulation" and "variance".
- Any invented price, percentage or count. Any number not in the Usable list.
- That real data confirmed the model: the paper only shows a figure of real costs split this way and points to two other papers.
- Anything about the biblical story beyond "small David, giant Goliath"; no violence. No advice on how to trade.
- The author's e-mail address.

## Unreadable or uncertain

- All fifteen figures are missing from the text (captions only): the reversion charts (1, 2), the convexity plot (3), the tables of
  regression coefficients and optimal executions (4, 5, 9, 10, 12, 13), the percentile table and histograms of costs (6, 7), the
  cost tables for different parameters (8, 11, 14) and the real cost distributions (15). Nothing is drawn from them; the film's
  variance chart uses only the two variances quoted in the body text of 5.2.
- Many formulas in sections 4 and 6 and in the proofs (12.2 to 12.8) are garbled (Propositions 1 to 7, the value functions). Their
  content is not used; only the statements in words around them are (for example "the number of shares to be executed in each time
  period follows a linear law", S = W/2 ... W/(K+1), which is legible).
- The proofs' algebra (12.2 to 12.8) was skimmed for prose, not checked.
- 5.2 calls the compared quantity both "total impact costs" and "average execution cost"; footnote 20 says the figures are "the total
  notional value to obtain 100,000 shares". The film says "total cost".
- The unit of the 20 periods and of the price 50 is not given.
- The text is the author's version; the journal's edited version may differ in wording.

## Pronunciation, untested by ear

"Kashyap" and "Ravi" as the Piper voice reads them; nobody has listened.
