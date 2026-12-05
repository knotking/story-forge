/* The words and structure of this presentation: the only file to edit for content. What follows the equals sign is strict JSON.
   The slide types, elements, animations and styles are listed in the presentation skill. */
window.DECK = {
  "title": "PRIMES is in P",
  "style": "immersive",
  "footer": "PRIMES is in P · Agrawal, Kayal, Saxena · Annals of Mathematics 160 (2004)",
  "minutes": 6,
  "autoplay": {
    "seconds": 7
  },
  "voice": {
    "engine": "piper",
    "voice": "en_GB-alan-medium",
    "stretch": 1.04,
    "pitch": 1
  },
  "slides": [
    {
      "type": "title",
      "kicker": "A story about one question",
      "title": "Is this number prime?",
      "sub": "How three researchers proved a computer can always answer quickly, and be certain.",
      "by": "From “PRIMES is in P” by Manindra Agrawal, Neeraj Kayal and Nitin Saxena",
      "date": "Annals of Mathematics 160 (2004), 781–793",
      "elements": [
        {
          "kind": "art",
          "art": "orbit",
          "x": 80,
          "y": 8,
          "w": 14,
          "h": 26,
          "anim": "zoom",
          "loop": "float"
        }
      ],
      "notes": "Is this number prime? It sounds like a school question. But for decades nobody knew whether a computer could always answer it quickly and with complete certainty. In two thousand and two, three researchers in Kanpur, India, proved that it can. This is the story of their paper, PRIMES is in P."
    },
    {
      "type": "bullets",
      "title": "A prime has no divisors but one and itself",
      "build": true,
      "items": [
        {
          "text": "Primes are the building blocks of number theory",
          "detail": "“of fundamental importance in mathematics in general”"
        },
        {
          "text": "They are useful in practice too",
          "detail": "A number of cryptographic protocols need large prime numbers."
        },
        {
          "text": "So we need a test",
          "detail": "Given a number n, decide: prime or composite?"
        }
      ],
      "elements": [
        {
          "kind": "art",
          "art": "target",
          "x": 82,
          "y": 58,
          "w": 12,
          "h": 24,
          "anim": "pop",
          "step": 3
        }
      ],
      "notes": "A prime number can be divided only by one and by itself. The paper begins by saying primes are of fundamental importance in mathematics. They matter in practice as well: a number of cryptographic protocols need large primes. So we need a test. Give it a number, and it must say prime, or composite."
    },
    {
      "type": "bullets",
      "title": "The oldest test is far too slow",
      "items": [
        "Try dividing n by every number up to √n",
        "Known since the ancient Greeks: the Sieve of Eratosthenes, about 240 BC",
        "It takes on the order of √n steps",
        "An efficient test may only take a number of steps polynomial in log n: the length of the number, not its size"
      ],
      "source": "Section 1 of the paper. The grid is our illustration of the sieve for 2 to 37.",
      "notes": "The oldest test is simple. Try dividing the number by everything up to its square root. The ancient Greeks knew it: it is a special case of the Sieve of Eratosthenes, from about two hundred and forty BC. But it is hopelessly slow for big numbers, because the work grows with the square root of the number itself. An efficient test must grow only with the number of digits."
    },
    {
      "type": "columns",
      "title": "Fermat's Little Theorem almost gives a fast test",
      "left": {
        "heading": "The promise",
        "items": [
          "For a prime p and any a not divisible by p: aᵖ⁻¹ = 1 (mod p)",
          "Easy to check quickly, by repeated squaring"
        ]
      },
      "right": {
        "heading": "The catch",
        "items": [
          "Many composites pass it too, for some a",
          "Carmichael numbers pass for every a"
        ],
        "verdict": "Not a correct test"
      },
      "notes": "Fermat's Little Theorem almost solves it. For any prime p, raise a number to the power p minus one, divide by p, and the remainder is always one. And that can be checked very quickly by repeated squaring. The catch: many composite numbers pass the same check. The Carmichael numbers pass it every time. So it is fast, but it is not a correct test."
    },
    {
      "type": "timeline",
      "title": "For thirty years, every fast test had a catch",
      "events": [
        {
          "when": "1974",
          "what": "Solovay and Strassen",
          "detail": "Fast, but randomized"
        },
        {
          "when": "1975",
          "what": "Miller",
          "detail": "Deterministic, if the Extended Riemann Hypothesis holds"
        },
        {
          "when": "Soon after",
          "what": "Rabin",
          "detail": "No assumption, but randomized"
        },
        {
          "when": "1983",
          "what": "Adleman, Pomerance, Rumely",
          "detail": "Deterministic, almost polynomial time"
        },
        {
          "when": "1986",
          "what": "Goldwasser and Kilian",
          "detail": "Elliptic curves; randomized, with a proof of primality"
        },
        {
          "when": "2002",
          "what": "Agrawal, Kayal, Saxena",
          "detail": "Deterministic, polynomial, no assumptions"
        }
      ],
      "source": "Section 1 of the paper; the preprint is dated August 2002.",
      "notes": "From the nineteen seventies on, the fast tests kept coming, and each had a catch. Solovay and Strassen, and then Rabin, gave fast tests that toss coins. Miller gave one with no coins, but it relies on an unproven hypothesis. In nineteen eighty-three Adleman, Pomerance and Rumely came very close to polynomial time. Goldwasser and Kilian used elliptic curves. The goal that remained, in the authors' words, was an unconditional, deterministic, polynomial time test."
    },
    {
      "type": "quote",
      "text": "The ultimate goal of this line of research has been, of course, to obtain an unconditional deterministic polynomial-time algorithm for primality testing. … In this paper, we achieve this.",
      "by": "Agrawal, Kayal and Saxena",
      "where": "PRIMES is in P, Section 1",
      "notes": "Here is how they put it. The ultimate goal of this line of research has been to obtain an unconditional, deterministic, polynomial time algorithm for primality testing. Despite the impressive progress, this goal has remained elusive. In this paper, we achieve this."
    },
    {
      "type": "section",
      "title": "The idea",
      "sub": "Replace numbers with polynomials",
      "elements": [
        {
          "kind": "art",
          "art": "bulb",
          "x": 78,
          "y": 30,
          "w": 13,
          "h": 30,
          "anim": "pop"
        }
      ],
      "notes": "So what was the idea? Take Fermat's theorem, and replace plain numbers with polynomials."
    },
    {
      "type": "compare",
      "title": "Primes, and only primes, make the middle of (X + a)ⁿ vanish",
      "left": {
        "heading": "n = 5, a prime",
        "text": "(X + 1)⁵ has coefficients 1, 5, 10, 10, 5, 1",
        "items": [
          "Every middle coefficient is divisible by 5",
          "So (X + 1)⁵ = X⁵ + 1 (mod 5)"
        ],
        "verdict": "Passes"
      },
      "right": {
        "heading": "n = 4, a composite",
        "text": "(X + 1)⁴ has coefficients 1, 4, 6, 4, 1",
        "items": [
          "6 is not divisible by 4",
          "So (X + 1)⁴ ≠ X⁴ + 1 (mod 4)"
        ],
        "verdict": "Fails"
      },
      "highlight": "left",
      "source": "Lemma 2.1: for a coprime to n, n is prime if and only if (X + a)ⁿ = Xⁿ + a (mod n). The two small cases are our worked illustration.",
      "notes": "Expand X plus one to the power five. The coefficients are one, five, ten, ten, five, one. Every one in the middle is divisible by five, so working modulo five they all vanish, and only the two ends survive. Now try the power four: one, four, six, four, one. Six is not divisible by four, so it does not vanish. The paper's first lemma says this is exact. The middle vanishes for primes, and only for primes. No composite can fake it."
    },
    {
      "type": "process",
      "title": "The exact test is too big, so they fold it up",
      "steps": [
        {
          "name": "Too big",
          "detail": "(X + a)ⁿ has n coefficients: checking them all takes time on the order of n"
        },
        {
          "name": "Fold it",
          "detail": "Work modulo Xʳ − 1 for a small r: only r coefficients remain"
        },
        {
          "name": "New risk",
          "detail": "Every prime still passes, but some composites pass for a few a and r"
        },
        {
          "name": "The fix",
          "detail": "With the right r, passing for several a's forces n to be a prime power"
        }
      ],
      "source": "Section 2 of the paper.",
      "elements": [
        {
          "kind": "art",
          "art": "gears",
          "x": 84,
          "y": 4,
          "w": 11,
          "h": 22,
          "anim": "spin"
        }
      ],
      "notes": "There is a problem. That polynomial has as many coefficients as the number itself, so checking them all is slower than trial division. The trick is to fold the polynomial up: work modulo X to the r, minus one, for a small r, so only r coefficients remain. Every prime still passes. But folding lets a few composites slip through for some choices. The heart of the paper is the fix: choose r well, test several values of a, and the only numbers that pass them all are powers of a prime."
    },
    {
      "type": "code",
      "title": "The whole algorithm is six lines",
      "language": "Algorithm for primality testing (input: integer n > 1)",
      "code": [
        "1. If n = a^b for some a and b > 1, output COMPOSITE.",
        "2. Find the smallest r such that the order of n mod r",
        "   is greater than (log n)^2.",
        "3. If 1 < gcd(a, n) < n for some a <= r, output COMPOSITE.",
        "4. If n <= r, output PRIME.",
        "5. For a = 1 to floor( sqrt(phi(r)) * log n ):",
        "     if (X + a)^n != X^n + a  (mod X^r - 1, n),",
        "     output COMPOSITE.",
        "6. Output PRIME."
      ],
      "caption": "Section 4 of the paper, written out in plain characters. log is base 2; phi is Euler's totient function.",
      "notes": "And here is the whole algorithm, in six lines. First, rule out perfect powers. Second, find a small r for which the powers of n take a long time to repeat. Third and fourth, deal with small factors and small numbers. Fifth, the real work: run the folded polynomial test for a short list of values of a. If every one of them passes, the number is prime."
    },
    {
      "type": "process",
      "title": "Why a composite cannot survive all the checks",
      "steps": [
        {
          "name": "Suppose it passes",
          "detail": "Let p be a prime factor of n. Then n/p and p both behave like primes: the paper calls them “introspective”"
        },
        {
          "name": "Build a group",
          "detail": "Products of the tested polynomials X + a form a group G inside a finite field"
        },
        {
          "name": "G must be big",
          "detail": "So many distinct polynomials pass that G is larger than n to the power √t (Lenstra's bound)"
        },
        {
          "name": "G must be small",
          "detail": "If n is not a power of p, G has at most n to the power √t elements"
        },
        {
          "name": "Contradiction",
          "detail": "So n is a power of p, and step 1 already ruled out higher powers: n = p"
        }
      ],
      "source": "Lemmas 4.5 to 4.9. t is the size of the group generated by n and p modulo r.",
      "notes": "Why can no composite survive? Suppose one did, and let p be one of its prime factors. Passing the checks makes certain numbers behave just like primes; the paper calls them introspective. From the tested polynomials you can then build a group, and count it in two ways. One count says the group must be large. The other says that unless n is a power of p, the group must be small. Both cannot be true. So n is a power of p, and step one already threw out the higher powers. The number is prime."
    },
    {
      "type": "stat",
      "title": "How fast? The exponent of log n kept falling",
      "stats": [
        {
          "value": "10.5",
          "label": "proved with elementary tools: time about (log n) to the 21/2"
        },
        {
          "value": "7.5",
          "label": "using a result of Fouvry on the density of primes: 15/2"
        },
        {
          "value": "6",
          "label": "a modified version by Lenstra and Pomerance"
        }
      ],
      "text": "“About” hides slowly growing factors: the paper writes Õ. Doubling the number of digits multiplies the work by a fixed factor, instead of squaring it.",
      "source": "Theorems 5.1 and 5.3, and the remark after Theorem 5.3.",
      "elements": [
        {
          "kind": "art",
          "art": "growth",
          "x": 84,
          "y": 4,
          "w": 11,
          "h": 22,
          "anim": "rise"
        }
      ],
      "notes": "How fast is it? The running time is a power of the number of digits. With only elementary tools, the paper proves an exponent of ten and a half. Using a deeper result about the density of primes, it comes down to seven and a half. And Lenstra and Pomerance found a modified version with a proven exponent of six. What matters is that it is a fixed power at all."
    },
    {
      "type": "bullets",
      "title": "The paper ends with an open door",
      "items": [
        {
          "text": "A conjecture would bring the exponent down to 3",
          "detail": "Conjecture 6.1, checked by computer for r up to 100 and n up to 10¹⁰"
        },
        {
          "text": "But it may be false",
          "detail": "Lenstra and Pomerance gave a heuristic argument against it; a variant may still be true"
        },
        {
          "text": "The proof is surprisingly simple",
          "detail": "The authors note it needs “only simple tools of algebra”"
        }
      ],
      "source": "Sections 1 and 6 of the paper.",
      "notes": "The paper ends with an open door. A conjecture, checked by computer for many cases, would bring the exponent down to three. But Lenstra and Pomerance gave a heuristic argument that the conjecture is false, though a variant may survive. And one more thing stands out: the authors point out that their proof needs only simple tools of algebra."
    },
    {
      "type": "bullets",
      "title": "The paper ends with an open door",
      "items": [
        {
          "text": "A conjecture would bring the exponent down to 3",
          "detail": "Conjecture 6.1, checked by computer for r up to 100 and n up to 10¹⁰"
        },
        {
          "text": "But it may be false",
          "detail": "Lenstra and Pomerance gave a heuristic argument against it; a variant may still be true"
        },
        {
          "text": "The proof is surprisingly simple",
          "detail": "The authors note it needs “only simple tools of algebra”"
        }
      ],
      "source": "Sections 1 and 6 of the paper.",
      "notes": "The paper ends with an open door. A conjecture, checked by computer for many cases, would bring the exponent down to three. But Lenstra and Pomerance gave a heuristic argument that the conjecture is false, though a variant may survive. And one more thing stands out: the authors point out that their proof needs only simple tools of algebra."
    },
    {
      "type": "quiz",
      "title": "Which numbers fool Fermat's test for every a?",
      "options": [
        "Sophie Germain primes",
        "Carmichael numbers",
        "Perfect powers",
        "Introspective numbers"
      ],
      "answer": 1,
      "explain": "Carmichael numbers are composites that satisfy Fermat's condition for all a. That is why Fermat's theorem alone is not a correct test.",
      "seconds": 9,
      "notes": "A quick check. Which numbers fool Fermat's test every single time?"
    },
    {
      "type": "quiz",
      "title": "Which numbers fool Fermat's test for every a?",
      "options": [
        "Sophie Germain primes",
        "Carmichael numbers",
        "Perfect powers",
        "Introspective numbers"
      ],
      "answer": 1,
      "explain": "Carmichael numbers are composites that satisfy Fermat's condition for all a. That is why Fermat's theorem alone is not a correct test.",
      "seconds": 9,
      "notes": "A quick check. Which numbers fool Fermat's test every single time?"
    },
    {
      "type": "closing",
      "title": "PRIMES is in P",
      "items": [
        "Primality can be decided with certainty, with no luck and no unproven assumption",
        "The key was Fermat's Little Theorem, lifted from numbers to polynomials",
        "The proof uses only simple algebra"
      ],
      "cta": "Read the paper: Annals of Mathematics 160 (2004), 781–793",
      "text": "Manindra Agrawal, Neeraj Kayal and Nitin Saxena, Indian Institute of Technology Kanpur",
      "elements": [
        {
          "kind": "art",
          "art": "confetti",
          "x": 0,
          "y": 0,
          "w": 100,
          "h": 100,
          "back": true,
          "anim": "fade"
        }
      ],
      "notes": "So, PRIMES is in P. A computer can decide whether any number is prime, with certainty, with no luck and no unproven assumption, in time that grows only as a power of the number of digits. The key was an old theorem of Fermat, lifted from numbers to polynomials. A question as old as the Greeks, answered in thirteen pages."
    }
  ]
};
