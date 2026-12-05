# Research: The Long Hunt for Primes

**Main source.** Manindra Agrawal, "A History of Primes" (lecture, 48 min), https://www.youtube.com/watch?v=DL907m76eJE.
Read from the video's automatic captions on 5 December 2026; names the captions garbled (Eratosthenes, Carmichael, Mersenne,
Hadamard, de la Vallee Poussin, Solovay, Strassen) are restored by us. Times below are minutes into the lecture.
**Second source.** Agrawal, Kayal, Saxena, "PRIMES is in P", Annals of Mathematics 160 (2004), 781-793 (supplied by the person).

| In the film | Source |
|---|---|
| Four questions about primes; studied for about 2,000 years | lecture 3:49, 26:20 |
| Every number is a product of primes in a unique way ("atoms") | lecture 2:03 |
| Euclid's Elements: infinitely many primes | lecture 4:57 |
| Sieve of Eratosthenes, "around 230 BC"; cross out multiples of 2, 3, 5, 7 | lecture 5:36-7:21 (the paper says ca. 240 BC) |
| 25 primes below 100 | lecture 3:11 |
| "for the next 1,800 years almost nothing happened"; then Fermat, about 1600 | lecture 9:52-11:02 |
| Fermat's little theorem: a^n mod n = a for prime n; 2^5 = 32 -> 2, 3^5 = 243 -> 3 (mod 5) | lecture 11:39-12:14 |
| Carmichael, around 1900; 561 is the smallest such number | lecture 14:36-15:15 |
| Euler: m^2 + m + 41, first 40 values prime, the 41st not | lecture 19:04 |
| Gauss and Legendre: primes below n approach n / log n | lecture 20:52 (captions read "188"; we say "around eighteen hundred") |
| Riemann's zeta function and hypothesis; unproved; a million dollar prize | lecture 22:02-25:11, 42:07 |
| Proved in 1896 by Hadamard and de la Vallee Poussin | lecture 25:44 |
| Fast = a number of steps polynomial in log n, about the number of digits | lecture 30:24 |
| Miller's test needs a form of the Riemann hypothesis; Solovay-Strassen and Rabin toss coins, small chance of error on composites | lecture 31:29-35:01 |
| 1976: public key cryptography (Diffie, Hellman), then RSA, needs large primes | lecture 35:34-38:27 |
| An efficient, unconditional test that never errs: Agrawal, Kayal, Saxena | lecture 41:29 ("a few months ago"); 2002 is the date of the preprint in the paper, ref. [AKS] |
| Goldbach's conjecture, 1742; twin prime conjecture; both open | lecture 43:18-44:22 (as of the lecture) |

## Arithmetic (ours, checked by hand)

- 60 = 2 x 2 x 3 x 5 (an example of unique factorisation; the lecture gives none).
- 561 = 3 x 11 x 17. m = 40 gives 40^2 + 40 + 41 = 1,681 = 41 x 41 (the lecture says only that 41 divides it).
- Primes up to 10, 20 ... 100: 4, 8, 10, 12, 15, 17, 19, 22, 24, 25. The gold dots are n / ln n at the same points (4.3 ... 21.7).
- Twin primes 11 and 13: an example of ours.

## Uncertain, disputed or simplified

- Dates: the lecture says Miller's test came in "72" and the paper says 1975; the film says "the nineteen seventies". Euclid, Euler and
  Riemann carry no date in the lecture, so their plates carry names or a century ("1700s" for Euler is ours: the lecture says about a
  hundred years after Fermat).
- "Is every even number a sum of two primes?" leaves out "greater than 2", as the lecture does.
- The lecture is from about 2002-2003; "nobody knows" and "still unproved" are as of the lecture and were not checked against today.
- The objects are illustrations: the book, the slate, the zeta plane and its eight dots, the lock and the coin are not historical artefacts,
  and the dots on Riemann's line are not at the true zeros.
- "It feels like magic" echoes the lecturer's "I find it really magical". "That is why I love this subject" is the narrator's, not a quotation.

## The cinematic version

This film tells the same story as `stories/the_long_hunt_for_primes` in eight hand-drawn shots, with shorter narration; every fact is in the table above.

- The number on the 1976 terminal is 2^127 - 1 = 170141183460469231731687303715884105727, a prime (Lucas, 1876). It stands for "a very large prime";
  it is not from the lecture and is far smaller than the primes real codes use.
- The sieve is shown on 1 to 50 (15 primes), not 1 to 100. The blackboard chart is computed: the staircase counts primes up to 100, the yellow curve is n / ln n.
- The road of lamps is a picture of "the zeros lie on one line", not the mathematics. The shore, the rooms, the clothes and the faces are invented;
  the figures are original caricatures, not likenesses. The programmer of 1976 is not a real person.
- 3^5 = 243 = 48 x 5 + 3 and 2^5 = 32 = 6 x 5 + 2 (checked by hand).
