# The life of TCP: research

Gathered on 7 December 2026. The film may say or show only what is in the "Usable" lists. Each item gives its
source. "Checked" means a search on 7 December 2026 returned the source and the fact; "standard reference" means
the fact is the document's own number, date or author as printed on it (an RFC or paper) and was not re-opened today.

## Usable: the problem

1. Before TCP, the ARPANET's host protocol was NCP (Network Control Program). NCP assumed one network that delivered
   reliably; it had no way to join different kinds of network. (Standard reference: Cerf and Kahn 1974, introduction;
   Leiner et al., "A Brief History of the Internet", Internet Society.)
2. By the early 1970s there were different packet networks that could not talk to each other: the ARPANET (wires),
   a packet radio network, and a packet satellite network. (Checked: Computer History Museum, "Born in a van".)
3. What a network does to packets, and so what TCP has to fix: packets can be lost, arrive twice, arrive out of
   order, or arrive damaged; and a fast sender can swamp a slow receiver. RFC 675 lists TCP's jobs as "end-to-end
   acknowledgment, error correction, duplicate detection, sequencing, and flow control". (Checked: RFC 675.)
4. The idea: leave the networks as they are, join them with gateways that only pass packets along, and put the
   reliability in the two computers at the ends. Each byte is numbered; the receiver acknowledges what arrived; the
   sender sends again what was not acknowledged. (Standard reference: Cerf and Kahn 1974; RFC 793.)

## Usable: invention and struggle

5. Robert Kahn (at DARPA) and Vinton Cerf (at Stanford) worked out the design in 1973 and published "A Protocol for
   Packet Network Intercommunication" in IEEE Transactions on Communications, May 1974. (Checked: the paper;
   historyofinformation.com.)
6. December 1974: RFC 675, "Specification of Internet Transmission Control Program", by Vinton Cerf, Yogen Dalal and
   Carl Sunshine: the first full specification. Its title uses the word "Internet". (Checked: rfc-editor.org.)
   (Do not claim it is the very first use of the word: one source says the term was coined about 1973.)
7. 15 August 1977: Jon Postel wrote, in a memo (IEN 2): "We are screwing up in our design of internet protocols by
   violating the principle of layering." TCP was doing two jobs: carrying packets between networks, and making the
   conversation between two computers reliable. (Checked: rfc-editor.org/ien/ien2.txt.) The quote may be shown; if
   the wording is thought too rough for the film, paraphrase as "we are getting the design wrong".
8. 22 November 1977: a demonstration sent data across three different networks: from a van on the packet radio
   network near San Francisco, over the satellite network to Europe, and back over the ARPANET to Los Angeles. The
   Computer History Museum calls it "generally regarded as the first true Internet connection". (Checked: Computer
   History Museum.)
9. 1978: the one protocol was split in two. IP (Internet Protocol) carries packets from network to network and
   promises nothing. TCP (now Transmission Control Protocol) runs only at the two ends and makes the conversation
   reliable. (Checked: historyofcomputercommunications.info; Wikipedia "Internet protocol suite".)
10. September 1981: version 4 was published as RFC 791 (IP) and RFC 793 (TCP), edited by Jon Postel. (Checked for
    RFC 793; RFC 791's date is a standard reference.) RFC 793 stayed the TCP standard for 41 years (item 18).
11. The three-way handshake that opens a connection (SYN, SYN-ACK, ACK) is in RFC 793. (Standard reference.)
12. 1 January 1983: the ARPANET switched from NCP to TCP/IP. Computers still using only NCP were cut off; about 400
    hosts were on the network. The plan was Jon Postel's RFC 801. (Checked: Internet Society; internetnews.com.)
    (A participant, Jack Haverty, says "flag day" overstates it, since both protocols could be carried for a while
    around the date: say "the switch" or "the deadline", not "in one instant".)

## Usable: the crisis and the iterations

13. October 1986: the first "congestion collapse". The data rate between Lawrence Berkeley Laboratory and UC Berkeley,
    400 yards apart, fell from 32 kilobits per second to 40 bits per second: about a thousand times slower.
    (Checked: Jacobson and Karels 1988, first paragraph.) (The number of hops differs between two versions of the
    paper: leave it out.) Why: every computer answered loss by sending again at once, which made the jam worse.
14. 1988: Van Jacobson and Michael Karels, "Congestion Avoidance and Control" (SIGCOMM '88). Their fix was put in
    the Berkeley (4BSD) version of TCP. Start slowly ("slow start"), speed up while acknowledgements come back, and
    when a packet is lost take that as a sign of a jam and cut the sending rate. The principle: "conservation of
    packets": do not put a new packet in until an old one has left. (Checked: the paper.) No change to the packet
    format was needed: only the senders' behaviour.
15. This version is known as TCP Tahoe (1988). TCP Reno followed about 1990, adding fast recovery. (Checked, with
    sources giving 1989 or 1990 for Reno: say "around 1990".)
16. 1996: selective acknowledgements (SACK), RFC 2018: the receiver can say exactly which pieces arrived, so only
    the missing ones are sent again. (Checked for the RFC number and year.)
17. CUBIC: a congestion control made for fast long-distance links; the default in Linux. (Checked that it is the
    Linux default; the kernel version and year, 2.6.19 in 2006, were not confirmed today: do not state them.)
    BBR: introduced by Google in 2016; it measures the path's speed and delay instead of waiting for loss, and is
    used for Google's services including YouTube. (Checked: CMU 2024; arXiv 2410.22560.)
18. August 2022: RFC 9293 replaced RFC 793 as the TCP standard, gathering decades of changes into one document.
    (Checked: rfc-editor.org.) 1981 to 2022 is 41 years.

## Usable: wide impact

19. TCP is the transport under the web (HTTP/1.1 and HTTP/2), email (SMTP), file transfer and remote login (SSH).
    (Standard reference: the respective RFCs.) Say "most of what people did on the internet for decades ran over
    TCP"; give no percentage of traffic (none was sourced).
20. The design choice that mattered: the network in the middle stays simple and the intelligence sits at the ends,
    so new kinds of network (Ethernet, Wi-Fi, fibre, mobile) could be added underneath without changing TCP, and
    new uses added on top without asking the network. (Standard reference: Cerf and Kahn 1974; Leiner et al.)
21. Cerf and Kahn received the 2004 ACM Turing Award for this work. (Standard reference: ACM; not re-checked today.
    Optional: may be left out.)

## Usable: challenges still open

22. Head-of-line blocking: TCP delivers bytes strictly in order, so one lost packet holds up everything behind it,
    even data for something unrelated on the same connection. (Checked: TUM 2024 overview of QUIC.)
23. Ossification: boxes in the middle of the network (firewalls, address translators) came to expect TCP exactly as
    it was, so changing TCP itself became very hard. (Standard reference: RFC 9308 discusses middleboxes; the word
    "ossification" was not confirmed in today's results: say "hard to change" and explain why.)
24. QUIC (RFC 9000, May 2021) was built to get round both: it runs over UDP, in the application, with separate
    streams so one loss does not block the others, and a connection that can move to a new network path. It is a
    new protocol, not a version of TCP. Some networks block UDP (studies found 3% to 5%), so applications still
    fall back to TCP. (Checked: RFC 9000; RFC 9308.)
25. Fairness: connections that use different congestion controls share a link unevenly. Studies find BBR and CUBIC
    are reasonably fair among their own kind but not always with each other, and results depend on conditions;
    it is an active research question. (Checked: CMU 2024; arXiv 2410.22560, 2510.22773.)
26. A TCP connection is named by the two addresses and ports, so when a phone moves from Wi-Fi to mobile data the
    address changes and the connection breaks. Multipath TCP (RFC 8684, 2020) is one answer. (Standard reference
    for the RFC; not re-checked today.)
27. TCP was designed with no encryption of its own; security was added above it (TLS). (Standard reference.)
    Optional.

## Arithmetic

- 32 kbps to 40 bps: 32,000 / 40 = 800. The paper calls it a "factor-of-thousand drop". Say "about a thousand times
  slower" (the paper's words) or show the two figures.
- RFC 793 (September 1981) to RFC 9293 (August 2022): 41 years, less one month.
- May 1974 paper to 7 December 2026: 52 years.

## Uncertain, disputed or left out

- Who "invented the internet" is disputed and is not this film's claim. Cerf and Kahn designed TCP; many others
  (Postel, Dalal, Sunshine, Jacobson, Karels, and the groups at Stanford, BBN and University College London who
  built the first implementations) made it work. Louis Pouzin's CYCLADES network, which first put reliability in
  the hosts, influenced the design (standard reference: Cerf and Kahn acknowledge it; not re-checked today: may be
  mentioned in one cautious line or left out).
- The share of internet traffic carried by TCP or QUIC today: no figure sourced. Leave out.
- Kernel versions and exact years for CUBIC; the exact year of Reno; hop counts in the 1986 collapse: leave out.
- No private or personal detail about any person. Real people may be drawn as original, respectful designs in period
  dress, named in plain captions; no invented dialogue presented as a quotation. The only quotation is item 7.

## Sources

- Cerf, V. and Kahn, R. (1974). A Protocol for Packet Network Intercommunication. IEEE Trans. Comm. COM-22(5), 637-648.
  https://www.cs.princeton.edu/courses/archive/fall08/cos561/papers/cerf74.pdf ; https://historyofinformation.com/detail.php?entryid=1148
- RFC 675 (December 1974): https://www.rfc-editor.org/rfc/rfc675
- IEN 2, Postel (15 August 1977): https://www.rfc-editor.org/ien/ien2.txt
- TCP to TCP/IP, 1976-1979: https://historyofcomputercommunications.info/section/8.11/TCP-to-TCP-IP-1976-1979/
- Computer History Museum, "Born in a van": https://computerhistory.org/blog/born-in-a-van-happy-40th-birthday-to-the-internet/
- RFC 793 (September 1981): https://datatracker.ietf.org/doc/html/rfc0793
- The 1983 switch: https://www.internetsociety.org/blog/2016/09/final-report-on-tcpip-migration-in-1983/ ;
  https://www.internetnews.com/news/30-years-of-tcp-ip-dominance-began-with-a-deadline/ ;
  https://elists.isoc.org/pipermail/internet-history/2013-January/002647.html
- Jacobson, V. and Karels, M. (1988). Congestion Avoidance and Control. https://www.cs.princeton.edu/courses/archive/fall17/cos561/papers/TCP88.pdf
- RFC 9293 (August 2022): https://www.rfc-editor.org/rfc/rfc9293
- RFC 9000 (May 2021): https://www.rfc-editor.org/rfc/rfc9000 ; RFC 9308: https://datatracker.ietf.org/doc/rfc9308/
- QUIC overview, TU Munich 2024: https://www.net.in.tum.de/fileadmin/TUM/NET/NET-2024-04-1/NET-2024-04-1_02.pdf
- BBR and CUBIC: https://www.cs.cmu.edu/~csd-phd-blog/2024/modeling-bbr/ ; https://arxiv.org/html/2410.22560v1 ; https://arxiv.org/pdf/2510.22773

## What the film says

Added on 7 December 2026 with the film (`film/script.json`, `film/video.py`). Each narration line, as written, and the item above it rests on.

| Line | Narration | Rests on |
|---|---|---|
| c1 | October 1986. Two computer sites, 400 yards apart. | 13 |
| c2 | The line between them drops from 32,000 bits a second to 40: about a thousand times slower. | 13 and Arithmetic (the paper's "factor-of-thousand") |
| c3 | The trouble is inside a protocol called TCP: the agreed rules that hold the internet together. | 13 (the trouble was how senders answered loss); "protocol" explained in plain words |
| c4 | So how did it nearly choke it? | 13 (the question the film answers; no new fact) |
| p1 | In the early 1970s, computers already talked in packets: messages cut into small pieces. | 2, 3 (packets; "early 1970s" is item 2's date) |
| p2 | But the packet networks, on wires, on radio and on satellite, could not talk to each other. | 2 |
| p3 | And real networks lose packets, deliver them twice, out of order, or damaged. | 3 |
| p4 | The idea: join the networks with gateways, simple boxes that only pass packets along. | 4 |
| p5 | And put the cleverness in the two computers at the ends. | 4 |
| p6 | Number every byte. The receiver sends back an acknowledgement: a note that says, this arrived. | 4 |
| p7 | Whatever is not acknowledged is sent again. | 4 |
| i1 | In 1973, Robert Kahn at DARPA and Vinton Cerf at Stanford worked out that design. | 5 |
| i2 | In May 1974, they published it. | 5 |
| i3 | That December came the first full specification, RFC 675: the Internet Transmission Control Program. TCP. | 6 (its title; no claim that it is the first use of the word "Internet") |
| s1 | But this first TCP did two jobs at once: carrying packets between networks, and keeping the conversation reliable. | 7 |
| s2 | In August 1977, Jon Postel wrote a blunt memo. | 7 |
| s3 | "We are screwing up in our design of internet protocols by violating the principle of layering." | 7 (the quotation, word for word; the only quotation in the film) |
| s4 | That November, a test crossed three networks. | 8 (22 November 1977 is on screen) |
| s5 | From a van near San Francisco, by satellite to Europe, and back over the ARPANET to Los Angeles. | 8 |
| s6 | It is generally regarded as the first true internet connection. | 8 (the Computer History Museum's words, credited on screen) |
| s7 | In 1978, the one protocol was split in two. | 9 |
| s8 | IP, the Internet Protocol, carries packets between networks, and promises nothing. | 9 |
| s9 | TCP, the Transmission Control Protocol, runs only at the two ends, and keeps the conversation reliable. | 9 |
| s10 | In September 1981, it was published as RFC 793. | 10 |
| s11 | Every connection opens with a three-step handshake. | 11 |
| s12 | On January 1, 1983, the ARPANET, about 400 computers, switched to TCP and IP. | 12 ("switched", with "the deadline" on screen; not "in one instant") |
| x1 | Then, in October 1986, came the first congestion collapse. | 13 |
| x2 | Congestion is a traffic jam: more packets than the line can carry. | 13 (plain explanation of congestion) |
| x3 | Every computer answered a lost packet by sending again at once, and made the jam worse. | 13 |
| x4 | In 1988, Van Jacobson and Michael Karels published the fix. | 14 |
| x5 | Slow start: begin slowly, and speed up while acknowledgements keep coming back. | 14 |
| x6 | When a packet is lost, take it as a jam, and cut the sending rate. | 14 |
| t1 | That 1988 version is known as TCP Tahoe; around 1990 came Reno, with fast recovery. | 15 ("around 1990" for Reno) |
| t3 | In 1996, selective acknowledgements: the receiver says exactly which pieces arrived. | 16 |
| t4 | Then CUBIC, made for fast long-distance links. | 17 (no year or kernel version) |
| t5 | In 2016, Google introduced BBR, which measures speed and delay instead of waiting for loss. | 17 |
| t6 | And in August 2022, RFC 9293 replaced RFC 793, after 41 years. | 18 and Arithmetic (41 years) |
| m1 | For decades, most of what people did on the internet ran over TCP: the web, email, file transfer, remote login. | 19 ("for decades, most of"; no percentage) |
| m2 | The choice that mattered: the middle stays simple, and the intelligence sits at the ends. | 20 |
| m3 | So new kinds of network could be added underneath, and new uses on top, without changing TCP. | 20 |
| o1 | But TCP delivers every byte strictly in order, so one lost packet holds up everything behind it. | 22 |
| o2 | And it is hard to change: boxes in the middle, like firewalls, expect TCP exactly as it was. | 23 ("hard to change", explained; the word "ossification" is not used) |
| o3 | So in 2021 came QUIC: a new protocol that runs over a simpler one, UDP, in separate streams. | 24 |
| o4 | Fairness is open too: different congestion controls share a link unevenly. | 25 |
| o5 | And when a phone moves from Wi-Fi to mobile data, its address changes, and the connection breaks. | 26 |
| e1 | A design more than fifty years old still carries the load. | Arithmetic (May 1974 to December 2026 is 52 years: "more than fifty") |
| e2 | And it is still unfinished. | 22 to 26 (the open problems just shown; a closing line, no new fact) |

Shown on screen but not spoken, with its item:

- "Lawrence Berkeley Laboratory", "UC Berkeley", the tag "Berkeley · 1986", "32,000 → 40 bits per second": 13.
- "NCP: the ARPANET's first protocol", "NCP-only computers were cut off", "the deadline": 1, 12.
- "IEEE Transactions on Communications": 5. "Vinton Cerf, Yogen Dalal, Carl Sunshine", "December 1974", "Specification of Internet Transmission Control Program": 6.
- "Memo IEN 2 · 15 August 1977": 7. "22 November 1977", "packet radio", "satellite", "Computer History Museum": 8.
- "RFC 791: the Internet Protocol", "Version 4", "edited by Jon Postel", "the TCP standard": 10. "SYN, SYN-ACK, ACK": 11.
- "Congestion Avoidance and Control", "the Berkeley (4BSD) version of TCP", "the packets did not change, only the senders' behaviour": 14.
- "RFC 2018": 16. "The default in Linux", "Used for Google's services, including YouTube": 17. "August 2022", "replaces RFC 793 as the TCP standard": 18.
- "HTTP/1.1 · HTTP/2", "SMTP", "SSH": 19. "Ethernet, Wi-Fi, fibre, mobile", "without asking the network": 20.
- "Head-of-line blocking": 22. "Firewall", "address translator": 23. "RFC 9000 · May 2021", "a new protocol, not a version of TCP", "one loss does not block the others",
  "some networks block UDP (studies found 3% to 5%), so applications still fall back to TCP": 24.
- "CUBIC", "BBR", "not always fair with each other; it depends on conditions", "an active research question": 25. "Multipath TCP · RFC 8684 · 2020": 26.
- "1974 — 2026": Arithmetic.

Plain explanations worded for the film, which agree with the items but are not quoted from a source: "a protocol is an agreed set of rules for talking";
"a packet is a small piece of a message"; "an acknowledgement is a note back that says: this arrived"; "layering: one job for each layer";
the handshake's three steps as "a greeting, a reply, a confirmation"; "congestion is a traffic jam". The chart of the sending rate and the
shares of the link in the fairness shot are illustrations, not data.

Left out of the film: items 21 and 27 (both optional), RFC 801, the Turing Award, CYCLADES, any share of traffic, kernel versions and hop counts.
