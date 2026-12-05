# Research: The Lock on the Internet

Researched on 5 December 2026 by web search. **Most of what is known about the events of November and December 2026 comes from press coverage a few
days old; the primary documents (the NSA advisory, the joint statement, the four papers, Cloudflare's post) were not opened.** Where sources disagree
or a claim rests on one outlet, it says so below. The history before 2026 is standard and well documented.

## The history

| In the film | Source / note |
|---|---|
| Before public-key cryptography, both sides needed the same secret key, which had to be delivered | standard history |
| 1976: Diffie and Hellman, "New Directions in Cryptography" (a lock anyone can close) | IEEE Trans. Information Theory, Nov 1976 |
| 1977: Rivest, Shamir and Adleman build RSA from two large primes; multiplying is easy, factoring is hard | invented 1977, published 1978 (Comm. ACM). "A year later" follows 1977 |
| The lock guards messages, banking, software updates | RSA and elliptic-curve cryptography in TLS, code signing. "The lock" stands for both |
| 1994: Peter Shor shows a quantum computer could factor quickly; no such machine existed | Shor, FOCS 1994 |
| Secrets copied today and opened later | "harvest now, decrypt later", the usual name for this risk |
| New locks from lattice problems; standards in 2024 | NIST FIPS 203 (ML-KEM) and FIPS 204 (ML-DSA), 13 August 2024 |

## November and December 2026

| In the film | Source |
|---|---|
| A rumor that an AI had cracked RSA spread in November 2026 | Earliest post found by reporters: 15 Nov (a claim about ECDSA, no evidence); 28 Nov a post about RSA-2048; 29 Nov Elon Musk replied that he had heard it "from a few people". hackernoon.com, socradar.io, hacked.com (secondary) |
| It had not: no RSA-2048 key has been factored | cryptonews.net; several fact-checks dated 3 and 4 Dec 2026 |
| 30 Nov: Anthropic published four papers; the lead one, "Galactic quasi-polynomial quantum algorithms for integral and module lattices", was found by an internal Claude model and has machine-checked (Lean 4) proofs | quantumcomputingreport.com, cyberinsider.com, securityboulevard.com. Page count reported as 283 (one source says 270); the film shows "283 pages" |
| It targets the mathematics behind ML-KEM and ML-DSA, not RSA; "galactic" = faster than known attacks only at sizes far beyond any in use; not practical against the standards | securityboulevard.com quoting the paper; a review group (reported as the "Cryptography Incident Review Group") said it falls far short of breaking the standards; arXiv 2612.02416 |
| 2 Dec: the NSA told owners, operators and vendors of National Security Systems to "immediately accelerate the transition to post-quantum cryptography" | breakingdefense.com, csoonline.com, cnbc.com, thehackernews.com |
| "It did not say exactly what worried it" | The advisory cites discoveries by AI companies without naming affected systems (stitchops.io, venturebeat.com). A joint NSA, CISA and ONCD statement said recent AI advances do not present an immediate and widespread threat (theregister.com) |
| 3 Dec: Cloudflare moved its fully post-quantum target from 2029 to 2027 | tomshardware.com, securitybrief.com.au and others |

## Left out on purpose, or uncertain

- One cryptographer (Filippo Valsorda, per VentureBeat) reads the advisory as hinting at a non-quantum weakness in 256-bit elliptic curves. He says it is
  his own quick reading and the NSA has not confirmed it. The film does not state it; it says only that the NSA did not say what worried it.
- Reported but not used: RSA numbers of up to 896 bits were factored in September 2026 with AI-assisted tooling; eight large companies backed the migration;
  73% of human connections to Cloudflare already use post-quantum key exchange.
- "An AI found an attack that people had missed" is the reported claim about the lead paper. Reviewers are reported as saying the mathematics still needs expert review.
- "Finding the nearest point in a lattice" is a simplification: ML-KEM and ML-DSA rest on the Module-LWE and Module-SIS problems, relatives of that puzzle.
  The lattice is drawn in two dimensions.
- "The people who run America's most sensitive networks" paraphrases "National Security Systems owners, operators and vendors".
- The quantum computer, the shelves of boxes, the calendar leaves and every face are illustrations. The figures are original caricatures, not likenesses;
  the courier, the keeper, the reader and the locksmith are not real people.
- Anthropic also makes the AI model that wrote this film. The account above was kept to what the cited coverage reports.
