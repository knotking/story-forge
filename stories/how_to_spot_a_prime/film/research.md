# Research: How to Spot a Prime

Source: M. Agrawal, N. Kayal, N. Saxena, "PRIMES is in P", Annals of Mathematics 160 (2004), 781-793 (the PDF the person gave).

| In the film | In the paper |
|---|---|
| Cryptographic protocols need large primes | Section 1 |
| Trial division up to the square root; known to the ancient Greeks (Sieve of Eratosthenes, ca. 240 BC); too slow | Section 1 |
| Fermat's Little Theorem is quick to check, every prime passes, some composites pass too (Carmichael numbers pass always) | Section 1 |
| Later tests were randomized (Solovay-Strassen, Rabin) or assumed the Extended Riemann Hypothesis (Miller) | Section 1 |
| 2002; Agrawal, Kayal, Saxena; IIT Kanpur, India | reference [AKS] (preprint, August 2002) and the authors' address |
| (X + a)^n = X^n + a (mod n) exactly when n is prime | Lemma 2.1 |
| The formula has n coefficients, so it is evaluated modulo X^r - 1 for a small r, for several a | Section 2 and the algorithm, Section 4 |
| No composite passes every check | Theorem 4.1 |
| "quickly": a number of steps polynomial in the number of digits | abstract, Theorem 5.1 |

Not from the paper (our own illustrations, checked by hand): the rows 1 5 10 10 5 1 and 1 4 6 4 1; 97 needs trial divisors only
up to 9; 561 = 3 x 11 x 17 is the smallest Carmichael number (the paper names Carmichael numbers but gives no example).
Simplified: "fold it into a short one" stands for working modulo X^r - 1; "a few times" is about sqrt(phi(r)) * log n values of a.
