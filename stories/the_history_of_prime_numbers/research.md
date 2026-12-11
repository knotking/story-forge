# Research: The History of Prime Numbers

A Cinema story (`.claude/skills/cinema-skill`): nine Blender shots with narration. Every fact is taken from the research already in this repo,
`stories/the_long_hunt_for_primes_cinematic/research.md`, whose sources are Manindra Agrawal's lecture "A History of Primes"
(https://www.youtube.com/watch?v=DL907m76eJE, minutes given below) and Agrawal, Kayal, Saxena, "PRIMES is in P", Annals of Mathematics 160 (2004).
Nothing was looked up afresh for this film.

| Shot | Said or shown | Source |
|---|---|---|
| title | Primes are the "atoms"; every number is a product of primes in one way; studied for about 2,000 years | lecture 2:03, 3:49, 26:20 |
| euclid | Euclid's Elements: infinitely many primes | lecture 4:57 |
| sieve | Sieve of Eratosthenes, "around 230 BC"; cross out multiples of 2, 3, 5, 7; 25 primes below 100 | lecture 5:36-7:21, 3:11 (the paper says ca. 240 BC) |
| fermat | "for the next 1,800 years almost nothing happened"; Fermat, about 1600; a^n mod n = a for prime n; 3^5 = 243 leaves 3 on division by 5 | lecture 9:52-12:14 |
| gauss | Gauss and Legendre: primes below n approach n / log n; proved in 1896 by Hadamard and de la Vallee Poussin | lecture 20:52, 25:44 |
| riemann | Riemann's zeta function and hypothesis; unproved; a million dollar prize | lecture 22:02-25:11, 42:07 |
| crypto | 1976: public key cryptography (Diffie, Hellman), then RSA, needs large primes; the question of testing quickly | lecture 30:24, 35:34-38:27 |
| aks | An efficient, unconditional test that never errs: Agrawal, Kayal, Saxena; 2002 is the preprint's date | lecture 41:29; the paper, ref. [AKS] |
| open | Goldbach's conjecture, 1742; twin prime conjecture; both open | lecture 43:18-44:22 |

## Arithmetic (computed in `cinema/scene.py`, or by hand)

- 60 = 2 x 2 x 3 x 5. 3^5 = 243 = 48 x 5 + 3.
- The sieve shot removes 1 and the multiples of 2, 3, 5 and 7 from 1..100 in code and asserts that exactly the 25 primes below 100 are left.
- The chart is computed: the staircase counts primes up to n for n up to 100 (it ends at 25); the amber curve is n / ln n (21.71 at 100).
- The 39-digit number on the card is 2^127 - 1 = 170141183460469231731687303715884105727, a prime (Lucas, 1876). It stands for "a very large
  prime": it is not from the lecture and is far smaller than the primes real codes use.
- Twin primes 11 and 13, 17 and 19 are our examples.

## Uncertain, disputed or simplified

- Dates are the lecture's round figures ("around 230 BC", "about 1600", "around 1800"). Euclid and Riemann carry no date in the lecture, so their
  plates carry only a name.
- "Is every even number the sum of two primes?" leaves out "greater than 2", as the lecture does.
- "Nobody has proved it", "still unclaimed" and "nobody knows" are as of the lecture (about 2002-2003) and were not checked against today.
- "a^n = a (mod n) for every prime n" is Fermat's little theorem as the lecture states it; the spoken example uses 3 and 5.
- The glowing dots on Riemann's line are a picture. Their spacing follows the heights of the first fifteen zeros as the builder remembered them
  (14.13, 21.02, 25.01 ...); they were not checked against a table, carry no numbers on screen, and should be read as illustration.
- The pedestals, the tile wall, the grid floor, the card and the padlock are illustrations, not historical objects.

## How it was made, and what differs from the skill's default route

- No Higgsfield image tool was connected, so there was no generated reference frame: the look was settled on test stills instead.
- The skill's shots are silent 4 to 8 second clips; here nine shots are timed to a narrator (Piper, en_US-ryan-medium, stretch 1.3), so each runs
  9 to 18 seconds, with quiet synthesised music underneath.
- Rendered at 1920 x 1080, not the skill's 3840 x 2160: a 4K frame takes about 10 seconds on this computer, about ten hours for the film's 3,860 frames.
  `python3 stories/the_history_of_prime_numbers/cinema/make.py render --k 4` then `film --k 4` makes the 4K version.
