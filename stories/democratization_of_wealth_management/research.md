# Research notes: The Democratization of Wealth Management

Everything spoken or shown in the film is in this file. The film and this file change together.

## The paper, as its own text gives it

Ravi Kashyap, "The Democratization of Wealth Management: Hedged Mutual Fund Blockchain Protocol".
The text read for this film is the author's version dated July 29, 2024 (Estonian Business School / City University of Hong Kong). It gives the
edited version's citation as: Kashyap, R. (2024). The Democratization of Wealth Management: Hedged Mutual Fund Blockchain Protocol.
*Research in International Business and Finance*, July 2024, 102487.

The author's e-mail address is in the paper. It is not shown, spoken or sent anywhere.

The text was extracted from the PDF: the formulas are garbled and the ten figures (a flow chart and nine tables of numbers) are missing.

## What each section says, in plain words

**1 Abstract.** The paper proposes several designs that bring the practices of traditional investment funds to blockchains, combining what it
sees as the better mechanisms of mutual funds and hedge funds: fund prices updated regularly like a mutual fund, performance fees charged like a
hedge fund, investor protection such as high water marks, and ways to offset the trading cost ("slippage") of redemptions. It gives steps and
formulas meant to be written as smart contracts, and "numerical illustrations of several scenarios". It says the ideas could also simplify fee
calculation in traditional funds.

**2 Introduction.** Hedge funds and mutual funds differ in strategies, fees, benchmarks and how money flows in and out.
- Mutual funds: the paper groups their fees as deposit fees, redemption fees and management fees that depend on the assets under management.
  "Management fees do not directly depend on the growth in the value of the investments." They usually hold liquid investments; investors can buy
  or sell shares periodically, "usually daily", at a price (the net asset value, NAV) that is also updated, "usually also" daily.
- Hedge funds: "charge some form of performance fees based explicitly on the returns they generate for investors". They "have restrictions on
  investor redemptions and the NAV is not publicly made available like mutual funds".
- "Two main issues": "1) not all investment opportunities are available for all investors, and 2) the holdings of the funds are not very
  transparent to outsiders." The paper says both "can be solved, to a great extent," with blockchain technology.

**2.1** Earlier work on blockchain fund management gives overviews; this paper claims to give "a complete fund management blockchain protocol ...
ready for software implementation". All fund assets are meant to stay on the blockchain at all times.

**2.2** Performance fees are said to be needed to pay running costs and growth; fees above a threshold would go back to the community.
The high water mark (HWM) is "an extremely popular investor protection mechanism": "performance fees are charged only when investors are entitled
to a profit derived from their original principal". The paper's example: an investor deposits 10,000 USD; it grows to 14,000 USD, "at which a
high water mark is established. The profit in this case is 4,000 USD. A part of this profit is taken as performance fees. After this, if the
value of the investment goes down to say 12,000 no performance fees are charged until the value of investment climbs back above 14,000".
With "multiple investors who deposit at different levels of the fund price", tracking this in a smart contract "with the current state of
blockchain technology is extremely hard and can be deemed almost impossible". The paper's answer "utilizes weighed average calculations" and is
"mathematically identical, in terms of aggregate fees and proceeds, to what investment funds in the traditional world have been doing for decades".
Other protections: limits on the total amounts that can enter or leave in any interval; money enters through a queue, "first come first served";
when a full redemption cannot be made, "everyone gets the same percentage of their withdraw amount satisfied", meant to avoid market runs in
panic sell-offs; the price effect of trading (slippage) is spread using a treasury "so that no one benefits from large deposits, or gets
penalized when large sells are made".

**3 The periodic routine (Algorithm 1).** Seven numbered steps, repeated at periodic intervals: (1) total fund value, the sum of each asset's
quantity times its price; (2) the number of fund tokens ("the same as shares of stocks in the traditional financial world"); (3) the new NAV
(price) from 1 and 2; (4) performance and management fees; (5) new tokens issued for those fees; (6) the NAV adjusted for them; (7) deposits and
withdrawals netted and accepted up to a maximum, deposits first in first out, withdrawals each filled by the same percentage; tokens are created
("minted") for deposits and removed ("burned") for withdrawals; the portfolio is rebalanced. If selling fetched less than the tolerance allows,
the text says to stop and "manually intervene"; the treasury takes a surplus or covers a shortfall; "If the treasury does not have enough stable
coins PLEASE STOP."

**4 Performance fees.** In hedge funds, accountants look at all positions "every quarter - or other such infrequent intervals"; entry and exit is
"perhaps at quarterly, or longer durations", so the sums are easy. A transparent fund that lets people in and out "at regular intervals, perhaps
once a day" needs the fee sums as often.
- **4.1** Doing them off the blockchain is less visible and less secure; doing them on it costs "gas fees", and transaction-level sums on-chain
  would be "extremely computationally demanding". Portfolio decisions (what to buy) stay off-chain for now, partly so that strategies are not copied.
- **4.2** One record per investor still means going through every investor each time. On a public blockchain anyone can read a wallet for free,
  but only its owner can change it, by paying. Keeping one HWM for the whole fund has a flaw: once a mark is set and the price stays below it,
  "the new entrants will not pay a performance fee till the NAV goes above the HWM".
- **4.3 (recommended)** Club positions together. Three versions: (1) keep the fund's HWM and also a weighted average price, and the amount, for the
  money that entered while the price was below the mark; (2) simpler: keep only one weighted average price for all the tokens in the fund, with fees
  only at fund level; (3) "the most accurate, complete and recommended solution": versions 1 and 2 can miss a fee when the price falls, rises
  part of the way (still below the weighted average) and someone withdraws; two more tracked variables handle it: the weighted average is brought
  down to the price, the fees for that lowering are returned ("ploughed back") to the fund, and are "re-levied as the NAV improves or as
  redemptions happen".
- **4.4 (not recommended, given for completeness)** Keep positions separate: let newcomers ride free until the mark, or book a liability for them,
  or lower the mark and compensate older investors (expensive). "Many cases and error conditions need to be handled appropriately during
  implementation ... Such issues arise due to the limitations of not actually testing scenarios using a software system."

**5** A flow chart of the routine (Figure 1; not in the text).

**6 Numerical results.** Tables (Figures 2 to 10; not in the text): scenarios for the routine with three deposit and three withdrawal requests
(inputs, monitoring variables, accepted amounts), and performance-fee illustrations for each version, including the fall-and-rise case without
and with the plough-back. The paper notes the performance fees in Figure 3 are, "for simplicity", "obtained by applying a random percentage value".
The fund value is "simulated".

**7 Further research.** Better blockchains may allow thousands of transactions in the sums; then weighted averages would matter less, "since
averages are approximations to some extent". Feeding large inputs to a blockchain is active research. More work is needed "once the fundamental
techniques discussed here are tested thoroughly and deployed". On-chain versus off-chain is "a delicate balance". Deposits would at first be in
stable coins; "The stability of stable coins is itself a topic of significant concern" (end-note 19 cites the LUNA / UST episode of May 2022).
Fund tokens listed on an exchange would behave like an exchange-traded fund.

**8 Conclusion.** Restates the claims; ends: "Equal access to transparent wealth creation opportunities for everyone are finally around the corner."

**End-notes used.** 9: a smart contract is "a computer program ... intended to automatically execute, control or document events and actions
according to the terms of a contract or an agreement". 10: a high-water mark is "the highest level of value reached by an investment account or
portfolio"; investors avoid paying "for the same performance twice". 14: "A public blockchain has absolutely no access restrictions."

## Usable (each with its section)

1. Mutual fund: open to buy or sell periodically, usually daily, at a price updated usually daily. (2)
2. Mutual fund management fee depends on the size of the assets managed, not directly on growth. (2)
3. Hedge fund: performance fee based on the returns generated for investors. (2)
4. Hedge funds restrict withdrawals; entry and exit perhaps quarterly or longer; their price is not public. (2, 4)
5. The paper's two issues: not all opportunities are open to all investors; holdings are not transparent to outsiders. (2)
6. High water mark example: 10,000 in; grows to 14,000 (mark set); profit 4,000; part taken as fee; falls to 12,000; no fee until back above
   14,000. (2.2) The four dollar figures are the only money figures in the film.
7. A high water mark is the highest value reached; it stops paying twice for the same performance. (end-note 10)
8. Many investors at different prices: tracking in a smart contract is "extremely hard and can be deemed almost impossible". (2.2)
9. One mark for the whole fund lets new entrants pay no performance fee until the price passes the mark. (4.2; called a "free ride" in 4.4)
10. Hedge fund accountants do the sums every quarter or at other infrequent intervals. (4)
11. A fund open daily needs the sums at the same pace, "perhaps once a day". (4)
12. A smart contract: a program that automatically carries out the terms of an agreement. (end-note 9)
13. On a public blockchain anyone can read; changing the record costs a fee. (4.2, end-note 14) On-chain sums are costly ("gas fees"). (4.1)
14. On-chain fees are visible to investors. (4.1)
15. The idea: keep the fund's one mark plus a weighted average price (and amount) for money that entered below it. (4.3 point 1, 4.3.1)
16. Simpler version: one weighted average price for the whole fund. (4.3 point 2, 4.3.2)
17. Claim: identical "in terms of aggregate fees and proceeds" to traditional funds. (2.2)
18. Blind spot of versions 1 and 2: price falls, partly rises, a withdrawal happens, a fee is missed. Fix: two more variables; lower the average;
    return the fees for the lowering to the fund; charge again as the price improves or on redemption. (4.3 point 3, 4.3.3)
19. Algorithm 1 has seven numbered steps, run at periodic intervals. (3)
20. Price = total fund value divided by the number of tokens; tokens are like shares. (3; Figure 3 column 1 description in 6)
21. Fees are taken by issuing new tokens. (3, steps 4 to 6)
22. Limits on how much can enter or leave per interval; deposits first come, first served; withdrawals filled by the same percentage; aim: avoid
    runs in panic sell-offs. (2.2, 3 step 7)
23. A treasury covers the shortfall or collects the surplus from slippage. (2.2, 3)
24. The numerical section is tables of scenarios, Figures 2 to 10; fund value simulated; some fee entries random for simplicity. (6)
25. Limits the paper states: not yet tested as software, many error cases (4.4, 7); steps that stop for manual intervention (3); averages are
    approximations (7); investment decisions off-chain (4.1, 7); stable coins' stability "a topic of significant concern" (7).
26. The conclusion's hope: equal access "around the corner". Said as the paper's hope, not as fact. (8)

## Analogies, and where each breaks down

- **The door with a rope** (some funds are closed to small savers). Breaks down: the rules that close hedge funds are investor-protection law, not
  snobbery; the film says "rules", and does not say the rules are wrong.
- **The pot** (a fund is pooled money). Fine as far as it goes; a real fund holds investments, not coins.
- **The flood line on a wall** (high water mark: the highest level ever reached; fee only on water above the line). Breaks down: water does
  not come in separate deposits from different people; that is exactly the hard part, and the film says so.
- **Everyone's own ruler vs one shared line** (per-investor marks vs the weighted average). Breaks down: the average is a simplification; the
  paper itself says averages are approximations and adds a correction for the dip-and-partial-recovery case. The film says both.
- **A record book kept by many computers** (blockchain) and **a small program in the book that carries out an agreement** (smart contract).
  Leaves out how agreement between the computers is reached; not needed here.
- **A queue at the door; everyone's glass filled to the same fraction** (first come first served deposits; pro-rata withdrawals).
- **A shared reserve jar** (the treasury that absorbs slippage). The paper also says to stop if the treasury runs out; the film shows the stop.

## The film's own illustrations (not the paper's numbers)

- Mira, a small saver, and Leo, a latecomer to the fund, are invented. The manager, the accountant and the wealthy investors are invented figures.
- The "free ride" picture (a latecomer joins at 12,000 while the mark is 14,000 and rides back up without a fee) is this film's drawing of the
  paper's statement in 4.2, using the paper's own two levels from 2.2. The paper does not give this as a numbered example. On screen it is
  marked "an illustration".
- The chart of a price that rises, falls and recovers is a drawing, not data. No axis numbers other than 10,000, 12,000 and 14,000.
- The "average" picture shows deposits at different heights merging into one line, with no numbers.

## Do not say

- Any return, yield or performance promise. Nothing like "you will earn", "safer", "better returns".
- That the protocol exists as a product, is live, is audited or is used by anyone: the paper does not say so.
- That the method is "proven". The paper gives formulas and illustrative tables; it says testing is still needed.
- Any fee percentage ("2 and 20" or any other): the paper gives none.
- Any number from the tables in Figures 2 to 10: they are not in the text.
- "Everyone will get equal access": only as the paper's stated hope.
- No token names, exchanges or brands. The paper names USDT, USDC, BUSD, Ethereum, Bancor, LUNA / UST; the film names none of them and says only
  "stable coins".
- No advice. "Not financial advice" is on the credit card and the sources card.
- Do not show or speak the author's e-mail address.

## Unreadable or uncertain

- All formulas (equations 1 to 46) are garbled in the extracted text. The film describes the ideas in words from the surrounding prose and shows
  no formula from the paper. (It shows one plain relation in words: price = fund value ÷ number of tokens, which the text states in prose.)
- Figures 1 to 10 are missing from the text: the flow chart and every table of the numerical section. The film therefore uses no number from them
  and describes only what the captions and column descriptions say they contain.
- In 4.3 point 3 the text says redeemed positions "are paying a performance fee" where the sense requires "are not paying"; 4.3.3 says clearly
  they "do not get charged". The film follows 4.3.3.
- The exact rule for "weighted" (by amount invested) is read from the prose and the variable descriptions; the film says "average price ... of all
  the money" and shows "weighted by amount" on screen.
- The paper says "Initially it will be easier to accept investments made only in stable coins"; the film says deposits "would at first" be in
  stable coins.

## Outside background (not from the paper)

- In the United States hedge funds are generally not open to the general public: an investor must usually be an "accredited investor" or
  "qualified purchaser", and typical investors are institutions such as pension funds and wealthy individuals. Source: US Securities and
  Exchange Commission, Investor.gov, "Hedge Funds" and "Investor Bulletin: Hedge Funds" (found by web search on 8 December 2026; the page itself
  refused an automated fetch, so the wording is from the search summary). The film says "the rules usually keep these funds for wealthy people
  and large institutions" and gives no thresholds. The paper itself says only that not all opportunities are available to all investors.
- A blockchain as a record kept by many computers that is hard to alter after the fact: standard description; the paper cites Nakamoto (2008)
  and Di Pierro (2017) for it and says a public blockchain can be read by anyone.
- "Money put into any fund can be lost, and crypto adds risks of its own" is a general caution added by this film, as the brief asks. The paper
  discusses stable coin stability, security breaches with off-chain software and the need for testing; it has no general risk section.
