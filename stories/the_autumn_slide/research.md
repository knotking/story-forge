# The Autumn Slide: research

Checked on 11 December 2026 (evening, US Pacific time, after the US close). The window is about 1 October to 11 December 2026.
Everything here is general information, not investment advice. The film makes no forecast.

**In two sentences.** US shares, led by technology and chip companies tied to artificial intelligence, fell from a record on 6 October to a
low on 20 November (S&P 500 down 11.6% on closing values, Nasdaq Composite down 18.1%), bounced, and fell again after the Federal Reserve
raised rates on 9 December; on 11 December the S&P 500 was 9.6% below its record. India did not share in it: the Nifty 50 and Sensex rose
about 13 to 14% in November on record foreign buying.

**Does "mess" fit?** For US technology shares and the markets most tied to them (Tokyo, Seoul), yes: a correction in the S&P 500, close to a
bear market in the Nasdaq Composite, two of the worst days since April 2025. For India, no: the evidence is a strong rally. The film says both.

**A note on who wrote this.** The research and script were written by Claude, an AI model made by Anthropic. Anthropic's share sale is one of
the things reporters named. It is mentioned once, as an attribution by CNBC, with the figures those reports gave, and no more.

## The table the charts are drawn from

`data/closes.csv`: one row per calendar day on which any of these markets traded, 1 October to 11 December 2026. Empty cell = that market was
shut (or, for `us10y` on 11 December, not yet published). `page/scene.py` reads this file; no level, percentage or chart height is typed in.

| Column | What | Where it came from | Cross-check |
|---|---|---|---|
| `sp500` | S&P 500 daily close | FRED series SP500 (source: S&P Dow Jones Indices LLC), https://fred.stlouisfed.org/data/SP500.txt | Yahoo Finance chart data for ^GSPC, same dates: every one of the 51 values identical |
| `nasdaq_composite` | Nasdaq Composite daily close | FRED series NASDAQCOM (source: Nasdaq, Inc.), https://fred.stlouisfed.org/graph/fredgraph.csv?id=NASDAQCOM ; 11 Dec from Yahoo Finance ^IXIC (FRED had not posted it yet) | 9 and 10 Dec identical in both; 5 Nov, 20 Nov closes match CNBC |
| `djia` | Dow Jones Industrial Average close | FRED series DJIA (source: S&P Dow Jones Indices LLC) | 20 Nov (48,147.33), 3 Dec, 8 Dec, 10 Dec (49,148.59) match AP/Xinhua/CNBC reports |
| `vix` | Cboe Volatility Index close | FRED series VIXCLS (source: Cboe); 11 Dec from Yahoo Finance ^VIX | 9 and 10 Dec identical in both |
| `us10y` | 10-year US Treasury constant-maturity yield, % | FRED series DGS10 (source: Federal Reserve Board) | CNBC 20 Nov: "rose above 5% and stayed there until Friday" |
| `nifty50` | Nifty 50 close | Yahoo Finance chart data for ^NSEI | 9 Dec close 25,963.35 matches HDFC Sky's closing report; November change matches Business Today and a second commentary |
| `sensex` | BSE Sensex close | Yahoo Finance chart data for ^BSESN | 9 Dec close 84,512.45 matches HDFC Sky |
| `india_vix` | India VIX close | Yahoo Finance chart data for ^INDIAVIX | none (not used in the film) |

The exchanges' own download pages (NSE, BSE) and the index providers' own pages were not fetched: FRED republishes the providers' data under
licence, and for India the Yahoo series is the only full daily series I could reach. That is one source for the Indian daily values, checked at
single points against press reports.

### Figures computed from the table (all close to close)

| Figure | Value | Arithmetic |
|---|---|---|
| S&P 500 record close | 7,818.93 on 6 Oct | highest value in the column |
| S&P 500 low | 6,910.39 on 20 Nov | lowest value; 45 calendar days after 6 Oct |
| S&P 500, record to low | -11.62% | 6910.39 / 7818.93 - 1 |
| S&P 500 on 11 Dec | 7,066.17, -9.63% from record | 7066.17 / 7818.93 - 1 |
| S&P 500 worst days | 5 Nov -4.36%, 20 Nov -3.70%, 10 Dec -2.91%, 19 Nov -2.02%, 16 Nov -1.92%, 30 Oct -1.82% | day over day |
| S&P 500 seven falls in a row | 12, 13, 16, 17, 18, 19, 20 Nov | each close below the one before |
| S&P 500, 23 Nov | +4.73% | 7237.17 / 6910.39 - 1 |
| Share of the fall recovered by 3 Dec | 54.5% | (7405.98 - 6910.39) / (7818.93 - 6910.39) |
| Nasdaq Composite record close | 27,599.89 on 6 Oct | highest value |
| Nasdaq Composite, record to 20 Nov | -18.05% | 22617.73 / 27599.89 - 1 |
| Nasdaq Composite 5 Nov / 20 Nov / 23 Nov | -5.52% / -5.28% / +6.51% | day over day |
| Nasdaq Composite on 11 Dec | 23,587.96, -14.54% from record | |
| Dow, highest close in the window | 53,356.12 on 4 Nov | |
| Dow, 4 Nov to 20 Nov | -9.76% | 48147.33 / 53356.12 - 1 |
| Dow on 11 Dec | 48,993.88, -8.18% from 4 Nov | |
| VIX | 15.01 on 6 Oct; 35.89 on 20 Nov; 23.25 on 11 Dec | |
| US 10-year yield, 12 to 19 Nov | 5.04% to 5.15% | min and max of those six days |
| Nifty 50 in November | +13.44% | 26150.55 / 23053.10 - 1 (30 Oct to 30 Nov) |
| Sensex in November | +14.18% | 85021.02 / 74459.53 - 1 |
| Nifty 50, 6 Oct to 20 Nov | +13.28% | the same 45 days as the S&P 500's fall (the hook) |
| Nifty 50, 6 Oct to 11 Dec | +13.81% (25,921.80) | |
| Sensex, 6 Oct to 11 Dec | +15.79% (84,605.19) | |
| India VIX range in the window | 13.61 to 17.70 | |

Chart scales: the S&P wire stands 1 metre per 400 index points on a floor of 6,800 (not zero; the film says so on screen). The two-line chart
sets each index to 100 at its 6 October close, 0.09 m per point. Bars are 0.55 m per 1% of fall, from zero. Each run prints `CHART` and `BARS`
lines with the value beside the plotted height; they were read against this table.

## Timeline

| Date (2026) | What happened | Figure | Sources | Checked |
|---|---|---|---|---|
| 16 Sep | Fed raises rates a quarter point (first rise of the year). Not in the film; date is from a photo caption | | CNBC https://www.cnbc.com/2026/12/09/fed-rate-decision-december-2026-live-updates.html | 11 Dec |
| 6 Oct | S&P 500 and Nasdaq Composite close at records | 7,818.93; 27,599.89 | FRED; Yahoo; Reuters via Kitco https://www.kitco.com/news/off-the-wire/2026-10-06/sp-500-nasdaq-touch-new-peaks-treasury-yields-cool-oil-slips ; Wikipedia "Closing milestones of the Nasdaq Composite"; Perigon (below) | 11 Dec |
| October | AI stocks weaken; Nasdaq Composite -5.3% in the month, its worst since March 2025; S&P 500 -0.9%. Commentary: investors questioning whether AI spending will pay off fast enough (citing Reuters, 30 Oct) | | Perigon Wealth https://www.perigonwealth.com/insights/october-2026-market-commentary/ ; Yahoo Finance markets news 16 Oct | 11 Dec |
| 28 Oct | Fed holds at 3.75 to 4.00%, vote 10 to 2 | | Perigon; CNBC Fed live page | 11 Dec |
| 3 Nov | US midterm elections | | Chase recap; CNBC 6 Nov | 11 Dec |
| 5 Nov | S&P 500 -4.4%, Nasdaq Composite -5.5% ("steepest one-day drop in 19 months"), Dow -3.4%; chip makers down 9 to 17%. Reports tie it to fear that election winners would limit data-center building | -4.36%; -5.52% | FRED; CNBC https://www.cnbc.com/2026/11/05/stock-market-today-live-updates.html ; Chase https://www.chase.com/personal/investments/learning-and-insights/article/november-2026-stock-market-recap ; Yahoo Finance live 5 Nov | 11 Dec |
| 12 to 20 Nov | S&P 500 falls seven sessions running, "its longest losing streak since February 2020"; 10-year yield above 5% | | FRED; Chase; CNBC 20 Nov | 11 Dec |
| 19 Nov | Anthropic lists on Nasdaq: priced at $83, 980 million shares, $81.3 billion raised, reported as the largest IPO on record | | CNBC https://www.cnbc.com/2026/11/19/anthropic-ipo-ant-live-updates.html ; CNN https://www.cnn.com/2026/11/19/business/live-news/anthropic-ipo ; Washington Post; Fox Business (headlines and search summaries) | 11 Dec |
| 20 Nov | The low. S&P 500 -3.7% to 6,910.39; Nasdaq Composite -5.28% to 22,617.73; Dow -1.93% to 48,147.33; VIX 35.89; Nvidia about -14%. Nasdaq's week: -10%, worst since March 2020 | | FRED; CNBC https://www.cnbc.com/2026/11/19/stock-market-today-live-updates.html and https://www.cnbc.com/2026/11/20/sp-500-correction-market-sell-off.html ; Chase | 11 Dec |
| 20 Nov | Tokyo and Seoul: Nikkei 225 -5.06% to 56,436.65; Kospi -5.21% to 4,869.96 | | Yahoo Finance ^N225, ^KS11; marketspeaker.com report of 20 Nov | 11 Dec |
| 23 Nov | Rebound: S&P 500 +4.7%, Nasdaq Composite +6.5% | +4.73%; +6.51% | FRED; Chase | 11 Dec |
| November | S&P 500 -3.1%, Nasdaq Composite -3.8%: worst November for both since 2008. Nifty 50 +13.4%, Sensex +14.2%; foreign portfolio investors put "over Rs 1.5 lakh crore" into Indian shares, "their highest ever for a month" (NSDL data) | | Chase; table; Business Today https://www.businesstoday.in/markets/story/bt-big-story-fpis-are-back-in-india-but-can-the-inflows-last-571747-2026-12-08 ; Angel One; HDFC Sky | 11 Dec |
| 9 Dec | Fed raises the target range a quarter point to 4 to 4-1/4%, vote 12 to 0. Statement: "Inflation remains elevated." Projections: nine officials see two rises in 2027, eight see three | | Federal Reserve https://www.federalreserve.gov/newsevents/pressreleases/monetary20261209a.htm ; CNBC Fed live page | 11 Dec |
| 10 Dec | S&P 500 -2.91% to 7,046.57; Nasdaq Composite -3.03%; Dow -3.13% (-1,586.58). November consumer prices reported +3.7% on the year. Reports also cite a paused data-center project | | FRED; CNBC https://www.cnbc.com/2026/12/09/stock-market-today-live-updates.html ; AP "How major US stock indexes fared Thursday 12/10/2026"; Motley Fool | 11 Dec |
| 11 Dec | Last data: S&P 500 7,066.17 (+0.28%); Nasdaq Composite 23,587.96; Dow 48,993.88; VIX 23.25; Nifty 50 25,921.80; Sensex 84,605.19 | | FRED (S&P, Dow); Yahoo Finance (all) | 11 Dec |

## Words in the film and where they come from

- "an index of how large a swing traders are paying to insure against": my plain wording of the VIX, which Cboe derives from S&P 500 option prices. "Near fifteen" = 15.01.
- "Market reports described investors asking whether the hundreds of billions ... would pay off fast enough": Perigon's commentary, which cites Reuters of 30 October. I did not read the Reuters piece itself.
- "Reporters pointed to a fear that newly elected officials would slow the building of data centers": CNBC, 5 and 6 November; Chase's recap.
- "Analysts pointed to several things at once": CNBC's "five forces" article of 20 November (AI spending and slowing AI growth, the Anthropic share sale as a moment to cash out, inflation and expected Fed rises; it also lists trend-following selling and Nvidia, see "left out"); Chase: "Doubts about AI spending and rising interest rates drove the sell-off."
- "A fall of ten percent or more from a peak is called a correction": the usual definition, as CNBC uses it.
- "India has long been seen as an anti-AI market": Prateek Agrawal, MD and CEO of Motilal Oswal AMC, quoted in Business Today, 8 December 2026. The narrator says "one fund manager"; the name and source are on screen.
- The newspaper on the desk ("The Daily Tally") is a prop with an invented masthead. Its headline and deck state only the two verified falls of 5 November.

## What sources disagree on

- **Was the Dow in a correction on 20 November?** CNBC wrote that the S&P 500 and the Dow both closed "in correction territory". On closing
  values in my table the Dow was 9.76% below its 4 November high close, just short of 10%. CNBC may be measuring from an intraday high. The film
  does not say the Dow was in a correction.
- **9 December close.** An early AP report had the S&P 500 down 0.5%; CNBC's headline said flat. FRED and Yahoo give 7,258.07, up 0.01%.
- **How much foreign money went into India in November.** Business Today (NSDL): over Rs 1.5 lakh crore. HDFC Sky: "$16.7 billion", a record.
  Angel One: Rs 99,158 crore (appears to be a part-month count); Univest: Rs 84,000 crore. The film uses the NSDL figure and names it.
- **Nifty in November.** 13.4% from the table (30 Oct to 30 Nov); Business Today says "nearly 12.5%" from the start of November to 7 December,
  which the table also gives (12.44%). Different end dates, no conflict.
- **SoftBank on 20 November.** CNBC carries both -14.48% and -16.16%. Not used.
- **Anthropic's value after day one.** $1.76 to $1.8 trillion depending on outlet. Not used.

## What I could not verify

- Reuters, Bloomberg, the FT and the WSJ were not read directly (paywalls or not found); Reuters appears only as cited by others. The Washington
  Post page on 10 December refused the fetch. The AP index tables were seen as search summaries, not opened.
- No news report of the 11 December US close was indexed yet. Those values rest on FRED and Yahoo Finance agreeing.
- The November consumer price figure (3.7%) is as reported by CNBC and the Motley Fool; the Bureau of Labor Statistics release was not opened.
- "Steepest in 19 months", "longest losing streak since February 2020", "worst week since March 2020", "worst since March 2025": the outlets' own
  comparisons, not recomputed (my table starts on 1 October).
- The Nasdaq Composite's October change (-5.3%) is Perigon's; my table has no 30 September close to recompute it (it is consistent with the 1 October value).
- Whether 4 November was an all-time record close for the Dow: the film says only "its highest in this period".

## Left out, and why

- **Nvidia's chief executive.** CNBC reports his resignation in November and gives a reason that is an allegation about a named person. One
  outlet, a personal allegation: left out entirely. Also left out: the report (CNBC citing Reuters) of a regulator looking at Nvidia's
  accounting, because I could not read the Reuters report. The film gives only the share move.
- Posts by the US president and by Elon Musk blaming the election or the Fed; Jeremy Siegel's "stay with your stocks" (that is advice).
- Oil, Iran and the Strait of Hormuz; gold (-6.8% in October per Perigon); bitcoin; the dollar (no reliable series found); the 25 November
  tariff announcement; Microsoft, Oracle, CoreWeave, Micron, SoftBank and other single-company moves; the paused data-center project of 10 December.
- **Europe**: no reliable index data found for the key days, so no European market is in the film.
- India VIX (13.6 to 17.7, calm throughout) and the rupee (Business Today: a record low of 96.96 per dollar in May, a little above 93 in
  December) are in this file but not in the film. The Reserve Bank of India's decisions were not researched.
- Nasdaq-100 (reported -5.6% and an intraday bear market on 20 November): no daily series fetched, so the film uses the Nasdaq Composite only.

## The pictures

Every set and object (trading floor, ticker wall, screen wall, desk, newspaper, cup, phone, city, raindrops, wires, bars, calendar) was built
in code in `page/dockit.py` for this film. No library models, no filmed footage, no real logos. The narration is a synthetic voice (Piper
`en_US-ryan-medium`, stretch 1.3); the music and room tone are made in code. Nobody has heard the sound yet.
