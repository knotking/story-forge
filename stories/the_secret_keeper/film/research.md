# The Secret Keeper: research

Gathered and checked on 11 December 2026. The film says or shows only what is in the numbered "Usable" lists.
"Checked" means a web search on 11 December 2026 returned the source and the fact. "Standard reference" means the
fact is a document's own title, number, date or author and the document itself was not re-opened today.
Section 12 lists what is uncertain, disputed or legend, and what was left out because of it.

## 1. The cold open and the title

1. Title: "The Secret Keeper: The Life Story of Encryption". Hook on screen: "From Caesar's letters to the lock in
   your pocket". Both ends are shown in the film: Caesar's cipher in private letters (item 4) and phone storage
   encryption (item 37).
2. "More than two thousand years old": Julius Caesar died in 44 BC, and Suetonius describes his cipher (item 4).
   Arithmetic: 44 BC to AD 2026 is 44 + 2026 - 1 = 2,069 years (there is no year 0). So "more than two thousand".
3. Definition shown on screen: encryption turns a message into a secret that only the right key opens. (General
   definition; the on-screen example "MEET AT DAWN" is our own demonstration text, not a historical message.)

## 2. The ancient world

4. Suetonius, Life of Julius Caesar, chapter 56: in confidential letters Caesar wrote in cipher, and to read them
   one must "substitute the fourth letter of the alphabet, namely D, for A, and so with the others": a shift of
   three. Checked: https://lexundria.com/suet_jul/56.6 ; https://en.wikipedia.org/wiki/Caesar_cipher ;
   https://www.britannica.com/topic/Caesar-cipher . The film says "Suetonius reports", not "Caesar always".
   Demonstration (our arithmetic): with a shift of 3, MEET AT DAWN becomes PHHW DW GDZQ
   (M>P, E>H, E>H, T>W, A>D, T>W, D>G, A>D, W>Z, N>Q).
5. The scytale: Plutarch (Life of Lysander, written about AD 100) describes a strip of leather or parchment wound
   round a staff, written along it, and read on a staff of the same thickness. Checked:
   https://en.wikipedia.org/wiki/Scytale ; https://antigonejournal.com/2021/06/deciphering-spartan-scytale/ .
   Whether it was ever a cipher is disputed (section 12), and the film says so in the next line.

## 3. The first code-breakers

6. Al-Kindi (Abu Yusuf Ya'qub ibn Ishaq al-Kindi), working in Baghdad in the ninth century (about AD 850), wrote
   "A Manuscript on Deciphering Cryptographic Messages", the earliest known description of frequency analysis.
   Checked: https://en.wikipedia.org/wiki/Frequency_analysis ;
   https://www.historyofinformation.com/detail.php?entryid=3605 ;
   https://simonsingh.net/media/articles/maths-and-science/arab-code-breakers . The film says "earliest known".
7. English letter frequencies: E is the commonest letter, about 12.7 per cent of letters in ordinary text
   (T about 9.1, A about 8.2). Checked: https://en.wikipedia.org/wiki/Letter_frequency ;
   https://mathcenter.oxford.emory.edu/site/math125/englishLetterFreqs . The bar chart uses that table
   (values in film/kit.py, `FREQ`). In a Caesar shift of three, E is written H, so H is the tallest bar of the
   secret text: our arithmetic.
8. 1553: Giovan Battista Bellaso described the keyword cipher with changing alphabets that was later
   misattributed to Blaise de Vigenère (who described a related cipher in 1586). It was long known as
   "le chiffre indéchiffrable", the indecipherable cipher. Checked: https://en.wikipedia.org/wiki/Vigen%C3%A8re_cipher ;
   https://www.britannica.com/topic/Vigenere-cipher . Demonstration (our arithmetic, modern 26-letter form,
   keyword LOCK): MEETATDAWN with key LOCKLOCKLO gives XSGDLHFKHB.
9. Charles Babbage broke a variant of the cipher (Wikipedia: "as early as 1854") but did not publish; in 1863
   Friedrich Kasiski was the first to publish a general method. The method looks for repeated groups of letters,
   which give away the keyword's length. Checked: same two sources. The film gives no year for Babbage aloud; the
   screen says "about 1854, never published".

## 4. The machine age

10. Arthur Scherbius filed a patent application for his first "cipher apparatus" on 23 February 1918. Checked:
    German Patent and Trade Mark Office, https://www.dpma.de/en/explore/milestones/computer-pioneers/enigma .
11. In an Enigma the rotors step with each key press, so the same letter is enciphered differently each time.
    Demonstration: a standard simulation (Enigma I, rotors I-II-III, reflector B, start AAA, no plugboard, rings
    A) turns AAAAA into BDZGO; film/kit.py computes this and checks it. Standard reference:
    https://en.wikipedia.org/wiki/Enigma_machine .
12. Marian Rejewski, a mathematician at the Polish Cipher Bureau, reconstructed the military Enigma's wiring at
    the end of 1932 (December) using the theory of permutations, helped by documents from French intelligence.
    He worked with Jerzy Różycki and Henryk Zygalski. Checked: https://en.wikipedia.org/wiki/Marian_Rejewski ;
    https://www.cia.gov/stories/story/who-first-cracked-the-enigma-cipher/ .
13. On 26 July 1939, at Pyry near Warsaw, the Polish cryptologists revealed their work to British and French
    counterparts and gave them replica machines. Checked: GCHQ,
    https://www.gchq.gov.uk/information/the-pyry-forest-meeting ; UK government history blog,
    https://history.blog.gov.uk/2019/07/26/whats-the-context-polish-cryptologists-reveal-they-have-cracked-the-enigma-code-26-july-1939/ .
    (Sources give the meeting as 25 to 27 July; the revelation was on the 26th.)
14. At Bletchley Park, Alan Turing designed the British bombe and Gordon Welchman improved it; the first, named
    Victory, was delivered in March 1940 (one source: 14 March). The bombe searched for the day's Enigma settings.
    Checked: https://en.wikipedia.org/wiki/Bombe ; https://www.britannica.com/topic/Bombe .

## 5. The mathematical turn

15. Claude Shannon, "Communication Theory of Secrecy Systems", Bell System Technical Journal, 1949 (an earlier
    classified version is dated 1 September 1945). It defines perfect secrecy and shows the one-time pad has it,
    and that any perfectly secret cipher needs a key at least as long as the message. Checked:
    https://en.wikipedia.org/wiki/Communication_Theory_of_Secrecy_Systems ;
    https://en.wikipedia.org/wiki/One-time_pad .
16. The one-time pad's conditions: a truly random key, at least as long as the message, never reused (and kept
    secret). Same sources. The film says "gives perfect secrecy", not "was invented by Shannon": the pad itself is
    older (Vernam's patent was issued in 1919; a description by Frank Miller dates from 1882).

## 6. A standard for everyone

17. DES, the Data Encryption Standard, was approved as a United States federal standard in November 1976 and
    published as FIPS PUB 46 on 15 January 1977. It derives from IBM's Lucifer cipher. Its key is 56 bits. Checked:
    https://en.wikipedia.org/wiki/Data_Encryption_Standard ; NIST, https://nvlpubs.nist.gov/nistpubs/sp958-lide/250-253.pdf
    (which gives 1977; see section 12 for the day).
18. Arithmetic: a 56-bit key has 2^56 = 72,057,594,037,927,936 possible values, about 72 quadrillion (7.2 x 10^16).
19. July 1998: the Electronic Frontier Foundation's purpose-built machine "Deep Crack" found a DES key in 56 hours.
    Checked: https://en.wikipedia.org/wiki/EFF_DES_cracker . (56 bits and 56 hours are a coincidence.)
20. AES, the Advanced Encryption Standard, was published as FIPS 197 on 26 November 2001. It is the Rijndael cipher
    by two Belgian cryptographers, Joan Daemen and Vincent Rijmen, with keys of 128, 192 or 256 bits. FIPS 197 was
    updated in May 2023 with editorial changes only: it is still the current standard. Checked: NIST,
    https://csrc.nist.gov/pubs/fips/197/final ; https://www.nist.gov/aes .

## 7. The great trick

21. Whitfield Diffie and Martin Hellman, "New Directions in Cryptography", IEEE Transactions on Information
    Theory, November 1976: the first published public key exchange. Checked:
    https://www.schneier.com/essays/archives/1998/04/the_secret_story_of.html ;
    https://web.stanford.edu/class/ee380/Abstracts/180228-slides.pdf .
22. The paint picture is the usual analogy for the exchange, not the mathematics: mixing is easy, unmixing is
    hard. In it both sides end with the same colour (common + secret A + secret B), and the listener, who saw the
    common colour and the two mixtures, cannot make it. Standard reference:
    https://en.wikipedia.org/wiki/Diffie%E2%80%93Hellman_key_exchange .
23. RSA: Ron Rivest, Adi Shamir and Leonard Adleman (at MIT) devised it in 1977 and published it in 1978. A public
    key locks; only the matching private key unlocks. "A year later" in the film is 1977 against the 1976 paper.
    Checked: Schneier essay above; standard reference https://en.wikipedia.org/wiki/RSA_cryptosystem .
24. GCHQ: James Ellis conceived "non-secret encryption" (his report is dated 1970), Clifford Cocks wrote down what
    is essentially RSA in 1973, and Malcolm Williamson what is essentially the Diffie-Hellman exchange in 1974.
    All of it was classified; GCHQ made it public in December 1997. Checked: Schneier essay above;
    https://www.gchq.gov.uk/person/malcolm-williamson ; https://www.timeshighereducation.com/node/21296 .
25. PGP (Pretty Good Privacy) by Phil Zimmermann was released in June 1991 as free software. A United States
    criminal investigation of him over its export ran for about three years and was dropped on 11 January 1996
    without charges. Checked: https://www.mit.edu/~prz/EN/news/PRZ_case_dropped.html ;
    https://en.wikipedia.org/wiki/Phil_Zimmermann ; https://www.ieee-security.org/Cipher/Newsbriefs/1996/960214.zimmerman.html .
    (The investigation is shown on screen only as "case dropped, January 1996"; it is not narrated.)

## 8. Applications today

26. HTTPS is HTTP over TLS (Transport Layer Security). TLS 1.3 (RFC 8446, August 2018; restated as RFC 9846 in
    July 2026) always begins with a Diffie-Hellman style key exchange, then protects the data with a symmetric
    cipher such as AES. Checked: https://datatracker.ietf.org/doc/html/rfc8446 ; https://www.rfc-editor.org/rfc/rfc9846 .
27. The padlock: it means the connection is encrypted, not that the site is trustworthy. Chrome announced in May
    2023 that it would replace its lock with a neutral "tune" icon from Chrome 117 (September 2023) for exactly
    that reason; other browsers still show a padlock. So the film says "many browsers". Checked:
    https://9to5google.com/2023/05/02/chrome-https-lock-icon/ ; https://www.theregister.com/2023/05/03/google_chrome_padlock/ .
28. Chip bank cards (EMV): the chip generates a one-time code (a cryptogram) for each transaction, which cannot be
    reused. Checked: EMVCo, https://www.emvco.com/ (wording quoted in the search result); 
    https://krebsonsecurity.com/2020/07/is-your-chip-card-secure-much-depends-on-where-you-bank/ .
    The film does not say a copied card number is useless: online (card-not-present) payments do not use the chip.
29. End-to-end encryption: the keys are held only on the users' devices, so the company carrying the messages
    cannot read them. Example checked: WhatsApp completed its move to the Signal Protocol on 5 April 2016.
    https://signal.org/blog/whatsapp-complete/ ; https://www.eff.org/deeplinks/2016/04/whatsapp-rolls-out-end-end-encryption-its-1bn-users .
    No app is named or shown in the film.
30. Phone storage: iPhones encrypt files with AES (Data Protection); all devices launching with Android 10 or
    later must use file-based encryption. Checked: https://support.apple.com/guide/security/secf6276da8a/ ;
    https://source.android.com/docs/security/features/encryption/file-based .
31. Wi-Fi: WPA2 (2004, IEEE 802.11i) encrypts with AES (CCMP); WPA3 was introduced by the Wi-Fi Alliance on 25 June
    2018. Checked: https://www.wi-fi.org/ news release "Wi-Fi Alliance introduces Wi-Fi CERTIFIED WPA3 security" ;
    https://en.wikipedia.org/wiki/IEEE_802.11i-2004 .

## 9. The cousins

32. Hashing is one-way: a hash cannot be turned back into the original, and it uses no key. Passwords should be
    stored hashed (with a salt, by a deliberately slow function such as Argon2id or bcrypt), not encrypted.
    Checked: OWASP, https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html .
    The fingerprint on screen is the real SHA-256 of the word "password" (computed in kit.py with hashlib),
    captioned as an illustration: a plain fast hash like this is not what a careful site uses.
33. Digital signatures: only the private key can sign; anyone with the public key can check. Checked (in the
    Bitcoin source below) and standard reference https://en.wikipedia.org/wiki/Digital_signature .
    "The other way round" is a simplification that is literally true of RSA and loosely true of other schemes.
34. Software updates are signed by their maker and checked by the device before being installed. Standard
    reference: https://source.android.com/docs/security/features/apksigning ;
    https://support.apple.com/guide/security/secure-software-updates-secf683e0b36/web . Not re-opened today (section 12).
35. Bitcoin: transactions are authorised with digital signatures (ECDSA) and the chain is built from SHA-256
    hashes; the ledger itself is public and not encrypted. (Wallet software may encrypt its own files.) Checked:
    https://river.com/learn/how-bitcoin-uses-cryptography/ . The film says "Bitcoin's public ledger is not encrypted".

## 10. What comes next

36. 1994: Peter Shor published quantum algorithms for factoring and for discrete logarithms; on a large enough
    fault-tolerant quantum computer they would break RSA and Diffie-Hellman (including the elliptic-curve kind).
    Checked: https://en.wikipedia.org/wiki/Shor%27s_algorithm ; https://arxiv.org/abs/quant-ph/9508027 .
37. As of 11 December 2026 no quantum computer is publicly known to have broken RSA-2048 or to be able to; today's
    machines are far too small and noisy, though published estimates of the size needed have fallen sharply.
    Checked: https://blog.google/security/tracking-cost-of-quantum-factori/ ;
    https://rsa.com/resources/blog/zero-trust/setting-the-record-straight-on-quantum-computing-and-rsa-encryption .
    The film says "no such machine is known to exist yet" and dates the statement on screen.
38. "Harvest now, decrypt later": traffic recorded today could be decrypted once such a machine exists. Same sources;
    NIST's announcement below gives this as a reason to migrate.
39. 13 August 2024: NIST published its first three post-quantum standards: FIPS 203 (ML-KEM, key exchange),
    FIPS 204 (ML-DSA, signatures) and FIPS 205 (SLH-DSA, hash-based signatures). They rest on different mathematical
    problems (lattices, hash functions) from RSA and Diffie-Hellman. Checked: NIST,
    https://www.nist.gov/news-events/news/2024/08/nist-releases-first-3-finalized-post-quantum-encryption-standards ;
    https://csrc.nist.gov/projects/post-quantum-cryptography/post_quantum_cryptography_standardization .

## 11. People on screen

Drawn as original stylised characters in the dress of their time, not likenesses (no portraits were used):
Julius Caesar, Al-Kindi, Charles Babbage, Marian Rejewski, Alan Turing, Claude Shannon: all historical and dead.
Living people appear only as names in type: Whitfield Diffie, Martin Hellman, Ron Rivest, Adi Shamir, Leonard
Adleman, Clifford Cocks, Malcolm Williamson, Phil
Zimmermann, Joan Daemen, Vincent Rijmen, Peter Shor (whether each is living was not researched: all are treated as
living, and so not drawn). James Ellis, Friedrich Kasiski, Giovan Battista Bellaso, Gordon Welchman and Arthur
Scherbius are named in type only. No company or product logos; IBM, MIT, GCHQ, NIST and
Bitcoin appear as plain words. The padlock character ("the Keeper") is our own.

## 12. Uncertain, disputed, legend, or left out

- **The scytale as a cipher: disputed.** Plutarch wrote centuries after the events. Kelly (1998) and others argue
  it carried plain messages or served to authenticate them; Diepenbroek (Bristol) argues it could have worked as
  a cipher. The film says "historians still argue" and stamps the shot DISPUTED. The on-screen staff with letters
  is an illustration of Plutarch's description, not of a surviving object (none survives).
- **Was Caesar's shift always three?** Unknown. Suetonius gives D for A; Augustus used a shift of one (Suetonius,
  Augustus 88). The film attributes the three to Suetonius and does not say "always".
- **"Baghdad, about 850"** for Al-Kindi's treatise is an approximate, secondary-source date; the film says only
  "ninth-century". The manuscript was rediscovered in an Istanbul archive in the 1980s.
- **Babbage's date: uncertain.** Sources give 1854 (most) or 1846; he never published. The film says "in private"
  and the screen says "about 1854".
- **"Indecipherable for three centuries": left out.** Earlier drafts said the cipher "held for three centuries";
  what is verified is only that no general method was published before 1863.
- **Enigma dates of adoption** by the German navy (1926) and army (1928) could not be confirmed today: left out.
- **How much Enigma-breaking shortened the war: left out.** The often-quoted "two years" is a historian's
  estimate (Hinsley) and is disputed. GCHQ's statement that the Polish gift saved "at least a year" of British
  work is also left out.
- **The first bombe's day** (14 or 18 March 1940): the screen says "March 1940".
- **DES's publication day:** Wikipedia gives 15 January 1977; a NIST retrospective gives 23 November 1977 for a
  related date. The film says and shows only "1977".
- **Deep Crack's day** (15 or 17 July 1998): the film says only "1998"; the 56 hours are consistent across sources.
- **Ellis's year:** the idea is dated 1969 by some, his report 1970. The screen says 1970. How fully the GCHQ work
  anticipated the public work is described by sources as credible but it was unpublished: the film says "had
  found these ideas", and gives the academics their own credit first.
- **MIT as RSA's home** and **software-update signing** (items 23, 34) are standard references that today's
  searches did not return directly; both are uncontroversial.
- **Chrome's padlock:** the 2023 coverage found is of the announcement; that Chrome 117 shipped the change was not
  separately confirmed today. The film's wording ("many browsers show a padlock") does not depend on it.
- **EMV:** the one-time code protects chip payments only when the bank checks it (Cambridge researchers have shown
  "pre-play" attacks on poor implementations). The film claims only that the chip makes a one-time code.
- **Quantum:** when, or whether, a machine able to run Shor's algorithm at scale will exist is unknown and
  debated. A search result mentioned a late-2026 rumour that RSA-2048 had been broken, described by the same
  sources as wrong; nothing of it is in the film.
- **Word times** in the film are estimates from each line's length; nobody has listened to the narration.
