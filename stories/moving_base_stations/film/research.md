# Move the Base Stations! : research notes

**The one source.** Shashidhar Rao Gandham, Milind Dawande, Ravi Prakash and S. Venkatesan (University of Texas at Dallas,
Richardson, TX), "Energy Efficient Schemes for Wireless Sensor Networks with Multiple Mobile Base Stations", GLOBECOM 2003,
pages 377-381 (IEEE, 0-7803-7974-8/03). Read from `~/Downloads/shashi.pdf`, all five pages. Nothing in the film comes from
anywhere else; nothing was looked up online. Page numbers below are the paper's own (377 to 381).

## Every spoken line, and where it comes from

| Line | What is said | Where in the paper |
|---|---|---|
| 0 | The sensors that die first are the ones next to the base station | p. 377, I.B "Why move Base Stations?": nodes one hop from a base station "drain their energy faster than other nodes", "deplete their energy quickly and become inoperational". The paper credits this finding to its reference [17] (Heinzelman et al.), not to its own experiments. |
| 1 | A paper from 2003 asked: what if the base stations kept moving? | Footer of every page (GLOBECOM 2003); p. 377 abstract and I.B: "employ multiple base stations and periodically change their locations". The question form is ours. |
| 2 | Each sensor has a small battery and a short-range radio | p. 377, I: "a short-range wireless transmitter-receiver and a limited battery-supplied energy". "Small" stands for "limited". |
| 3 | Messages hop from sensor to sensor until they reach a base station | p. 377, I (nodes "forward this data towards a base station"); p. 378, assumption 6 (a multi-hop routing protocol). |
| 4 | One-hop sensors forward everyone else's messages as well as their own | p. 377, I.B: they "need to forward messages originating from many other nodes, in addition to delivering their own messages". "Everyone else's" is a simplification of "many other nodes". |
| 5 | They drain first, then the rest of the network is cut off | p. 377, I.B: "many sensor nodes will be unable to communicate with the base stations and the network becomes inoperational". |
| 6 | The authors proposed two changes | p. 377, I.B: "employ multiple base stations and periodically change their locations". Counting them as "two changes" is our framing. |
| 7 | Several base stations: no message needs more hops, some need fewer | p. 377, I.A and Fig. 1: with two base stations instead of one "we have effectively either reduced or retained the hop count of each sensor node"; energy per message is proportional to the number of hops. |
| 8 | Mounted on remote-controlled vehicles | p. 378, assumption 9: "Base stations are mounted on unmanned remote controlled vehicles". |
| 9 | Equal rounds; base stations move at the start of every round | Abstract (p. 377) and assumption 8 (p. 378). |
| 10 | Only certain spots are allowed, called feasible sites | p. 378, assumption 9. |
| 11 | A computer picks among them by solving an integer linear program | p. 378, IV; p. 379, VI.D (a solver such as CPLEX, run at one of the base stations). |
| 12 | One version keeps the total energy used in a round as small as possible | p. 378, IV: BSL^me, "minimize total energy consumption during a round". |
| 13 | Min-max makes the hardest-working sensor spend as little as possible | p. 378, IV: BSL^mm "minimizes the maximum energy spent, Emax, by a sensor node in a round". "Hardest-working sensor" is our plain wording for the node that spends the most energy. The name "Min Max" is the paper's (legend of Fig. 3). |
| 14 | The answer also says how many messages each sensor sends on each link | p. 378, IV: "Solving any of these ILPs would give us the locations of base stations and flow of messages in the network"; x_ij is the number of messages node i sends to j in a round. |
| 15 | A counter for every outgoing link; links taken in turn | p. 378, V, rules (i) and (ii): a counter per outgoing link set to the floor of the flow; links chosen "in a round robin fashion". |
| 16 | A sensor has 250 packets; its first link has a counter of 200 | p. 379, the Example, with Fig. 2 (p. 378): node A has 250 packets; link l carries a flow of 200. |
| 17 | 200 packets go that way; that counter drops to zero | p. 379, Example: "200 packets would be transmitted on this link and its new counter value would be set to 0". |
| 18 | The other 50 go on the next link; its counter falls from 500 to 450 | p. 379, Example: "The remaining 50 packets would be transmitted on m and its counter values would be updated to 450". The starting value 500 is not printed: see the arithmetic below. |
| 19 | 30 sensors, a field 30 meters on a side, 20 feasible sites around the edge | p. 379, VIII: "30 nodes randomly distributed in a 30 x 30 meter-square sensor field. 20 feasible sites were located randomly on the periphery". |
| 20-22 | Five schemes: one fixed; three fixed; three moved at random; three for least total energy; three by min-max with the counters | p. 380, VIII, schemes 1 to 5; "Flow-based routing was used in scheme 5", the others used modified MCF routing. |
| 23 | Scheme five kept every sensor alive significantly longer than the others | p. 380: for the time until the first node dies, "Scheme 5 significantly outperforms other schemes" (Fig. 3a). |
| 24 | While the network lived, it delivered every message | p. 380: "Scheme 5 delivers all the messages throughout the lifetime of the network". |
| 25 | Fairness: the work is shared evenly, so no sensor is drained early | p. 380: "an equitable distribution of energy consumption", "energy dissipation is uniform across all nodes". "Fairness" is our word for it. |
| 27 | When the first sensor dies, the others next to the base stations soon follow | p. 380: "death of the first node (which is a node one-hop away from a base station) is soon followed by the death of all one-hop away nodes and the network becomes inoperational". |
| 28 | So scheme four delivered more messages in total | p. 380: "the total number of messages delivered by scheme 5 is less than that of scheme 4 (as shown in Figure 3(b))". |
| 29 | Adding base stations helps only up to a point | p. 380, VIII.A: "increasing the number of base stations beyond a certain threshold value does not affect the lifetime" (Kmax raised from 1 to 20, scheme 5). |
| 30 | Radio range has a sweet spot: with 100 sensors, longest life at about 45 meters | p. 381, VIII.B: 100 nodes, 3 base stations, ranges of 1 to 100 m; "The lifetime reaches a maximum when the transmission range is around 45 meters". "Sweet spot" is our phrase. |
| 31 | Planning energy use rigorously gives a significant increase in network lifetime | p. 381, IX: "using a rigorous approach to optimize energy utilization leads to a significant increase in network lifetime". Paraphrased, not quoted. |
| 32 | For very large fields, they suggest splitting the network into parts | p. 381, IX: "decompose the underlying flow network into sub-networks and optimize energy usage in each sub-network independently" (said as "it might be appropriate", and as future work). |
| 33 | Never let the same sensors carry the load. Move the base stations. | Our summing-up of the paper's argument (I.B and IX); not a sentence from the paper. |

## Shown on screen but not spoken

| Board | Shown | Where in the paper |
|---|---|---|
| 1, 9 | Authors' surnames, "University of Texas at Dallas", "GLOBECOM 2003", "pages 377-381" | Title block and page footers |
| 4 | "each site: 1 or 0" | p. 378, IV: y_l = 1 if a base station is located at feasible site l, 0 otherwise |
| 4 | Three feasible sites ringed in red | Illustration only. Three matches the simulation's limit of 3 base stations (p. 379), but which sites are ringed means nothing. |
| 5 | Counters 200, 500, 449 on links l, m, n | Fig. 2 (flows 200, 500.5, 449.5) with rule (i), the floor: see arithmetic |
| 5 | "200 + 50 = 250 sent" | Arithmetic on the Example's numbers |
| 6 | "each sensor starts with 0.5 J; radio range 10 m" | p. 380 (top): initial energy 0.5 J, transmission range 10 meters |
| 7 | "rounds until first sensor dies" | Title of Fig. 3(a): "Number of Rounds for First Node to Die" |
| 8 | "100 sensors" beside the range curve | p. 381, VIII.B |

## Arithmetic

- Counter on link m starts at floor(500.5) = 500 (rule (i) on p. 378 with the flow printed in Fig. 2); 500 - 50 = 450, which is
  the value the paper states. The paper states 450 and 0 outright; 500 is derived.
- Counter on link n: floor(449.5) = 449. Derived the same way; the paper never prints it. It is on screen only, not spoken.
- 250 packets = 200 on link l + 50 on link m (the paper's Example).
- Frame/time: no figure in the film is a typed-in second; every drawing is timed from `line()` and `word()`.

## Simplified, or drawn as a sketch

- **The bar chart on board 7 is a sketch, not data** (it says so on screen). One short bar stands for schemes 1 to 4 together
  and one tall bar for scheme 5. No heights were read off Fig. 3(a); the paper's text supports only "significantly outperforms".
  Schemes 1 to 4 are not equal to each other in the paper's figure; the film does not rank them.
- **The two curves on board 8 are shapes, not data.** Left: rises, then flat ("beyond a certain threshold value does not affect
  the lifetime"). Right: almost nothing at very short range (the paper: under 13 meters "little or no transmission"), a rise,
  a peak, a fall ("quadratic rate of decrease"). The peak is labelled "about 45 m" from the text, not from the plot.
- The network pictures (boards 1 to 4, 8, 9) are illustrations: the number of dots is not meaningful except on board 6, which
  shows 30 dots and 20 site marks, placed by a seeded random scatter and not taken from the paper.
- "Die" is used for a sensor running out of energy; the paper also uses "dies" for nodes.
- Line 13 explains min-max in plain words and the program itself is shown only as "integer linear program" and "each site: 1
  or 0". The flow-balance, energy-budget (alpha times residual energy) and site-count constraints are left out.
- The routing rule is shortened: the paper's rule (v) (all counters zero: pick any link) and the case where the counter is
  larger than the packets waiting are not shown.
- "A computer": the paper says the programs can be solved at one of the base stations.

## Uncertain, or worth knowing

- **Everything is simulation.** No hardware was built; the results are for the paper's stated radio model and assumptions (p. 377-378).
- The 100-sensor experiment's field is given as "100 x 100" with no unit in the paper; the film does not state its size.
- The 45-meter peak is for energy proportional to distance squared. With energy proportional to the fourth power of distance
  and 20 J per node, the paper reports the peak at 14 meters (p. 381). Left out for length.
- "Scheme five kept every sensor alive significantly longer" refers to the time until the first node dies, in the 30-node
  simulation; the paper says similar trends were seen with 50, 100, 150 and 200 nodes (p. 380).
- The programs were not solved to optimality: CPLEX 7.5 was given 4 minutes and the best feasible answer taken (p. 380). Not in the film.
- In the first round the base stations are placed at random, because the network's layout is not yet known (p. 379, VI). Not in the film.
- The finding that one-hop nodes drain first is cited by the paper from its reference [17]; the film says it as a fact about
  sensor networks without naming that reference.

## Left out because the paper does not support it

- Any number of rounds for any scheme, and any "N times longer": the text gives none, and values were not read off the charts.
- A ranking of schemes 1 to 4 against each other for lifetime (only visible in Fig. 3a, not stated in the text).
- The threshold number of base stations beyond which more do not help: the text says only "a certain threshold value".
- Anything about real deployments, costs, or how long a round is in real time: the paper gives a round as 100 timeframes only.

## Not checked

- Nobody has heard the narration or the soundtrack: audio cannot be listened to from the command line.
- The full film has not been rendered; only stills were looked at.
