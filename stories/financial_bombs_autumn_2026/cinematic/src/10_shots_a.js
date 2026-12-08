// ================= The Financial Bombs of Autumn 2026: the saver, the basket, the summit and the first shocks =================
// Every figure on screen is from research.md. Cards appear with the words that name them and stay long enough to read.

// ---------- 1. Mara in the meadow, the mountain far off. She adds one more egg to her basket. ----------
shot('meet', ST('meet'), EN('meet'), null, (g, local, t) => {
  const tt = on2(t), k = E.io2(seg(t, 0, EN('meet'))), cx = lerp(960, 1010, k), cy = lerp(540, 556, k), z = lerp(1.0, 1.07, k);
  meadow(g, cx, cy, z);
  g.save(); cam(g, cx, cy, z);
  const mx = 1290, my = 905, s = 1.3, P2 = (lx, ly) => [mx + lx * s, my + ly * s];
  groundShadow(g, mx - 20, my + 5, 130, 15);
  const tE = sd('meet', 1, 0.5), raise = E.out3(seg(tt, tE - 1.3, tE - 0.8)), back = E.io2(seg(tt, tE + 0.25, tE + 1.0)), up = raise * (1 - back), fly = seg(tt, tE, tE + 0.5), face = E.io2(seg(tt, sd('meet', 2, 0) - 0.4, sd('meet', 2, 0) + 0.2));
  const hand = [lerp(67, 60, up), lerp(-133, -224, up)];
  const lookE = [lerp(0.2, 0.9, raise), lerp(0.1, -0.5, raise)], lookB = [-0.9, 0.9], lk = fly > 0 ? [lerp(lerp(lookE[0], lookB[0], E.out2(fly)), 0, face), lerp(lerp(lookE[1], lookB[1], E.out2(fly)), 0, face)] : lookE;
  const h = mara(g, mx, my, s, { basket: true, t: tt, wind: windAt(t) * 0.7, reachR: P2(hand[0], hand[1]), bendR: -1, look: lk, smile: 0.5 + 0.3 * face, brow: 0.3 * raise * (1 - fly), blink: blinkAt(tt, 2), tilt: -0.03 * fly * (1 - face) });
  const egg = (p, rot) => cels(g, xf(ring(0, 0, 9.5 * s, 12 * s, 16), mat(p[0], p[1], rot)), { base: EGGCOL[0][0], sh: EGGCOL[0][1], sw: 3.5 * s, L: LIGHT, line: P.ink, lw: 2.2, seed: 4 });
  if (fly <= 0) egg([h.R[0] + 2 * s, h.R[1] - 13 * s], 0.2);
  else if (fly < 1) { const a = P2(60, -238), b = [h.basket[0], h.basket[1] - 62 * h.bs]; egg([lerp(a[0], b[0], fly), lerp(a[1], b[1], fly) - Math.sin(fly * Math.PI) * 70 * s], fly * 3); }
  g.restore();
  const ta = span(t, 0.9, sd('meet', 2, 0) - 0.3);
  caption(g, 'The Financial Bombs', { x: 100, y: 250, align: 'left', size: 92, weight: 600, a: ta }); caption(g, 'of Autumn 2026', { x: 104, y: 336, align: 'left', size: 66, weight: 500, italic: true, a: ta });
  caption(g, 'What they did to one index fund', { x: 106, y: 400, align: 'left', size: 36, a: ta * 0.95 });
  const tc = sd('meet', 2, 0.5);
  card(g, 100, 170, [cDate('THE FACTS IN THIS FILM ARE AS OF'), cHead('7 December 2026', 1, 78)], { a: fin(t, tc) });
});

// ---------- 2. An index is a list. A sheet of paper writes itself: every company a line, the biggest first. ----------
shot('list', ST('list'), EN('list'), null, (g, local, t) => {
  const tt = on2(t), k = seg(t, ST('list'), EN('list')), tA = sd('list', 0, 0.1);
  meadow(g, 700 + 40 * k, 650, 1.5); g.fillStyle = 'rgba(46,38,44,0.3)'; g.fillRect(0, 0, W, H);
  g.save(); g.translate(960, 462); g.rotate(-0.014);
  const box = rough(rectP(-370, -402, 370, 402), 2, 5, 16);
  fillPts(g, offsetPts(box, 10, 14), 'rgba(30,22,28,0.28)'); cels(g, box, { base: CARD.paper, sh: CARD.paperSh, sw: 7, L: LIGHT, line: P.ink, lw: 3, seed: 5 });
  txt(g, 'AN INDEX', 0, -344, 40, CARD.date, fin(tt, tA - 0.6), { weight: 700 }); txt(g, 'a list of companies', 0, -284, 58, CARD.ink, fin(tt, tA));
  ink(g, [[-300, -236], [0, -234], [300, -237]], 4, { col: CARD.soft, a: 0.7 * fin(tt, tA), seed: 2 });
  const RR = [18, 16, 14, 12, 10, 8.5, 7.5, 7, 6.5];
  for (let i = 0; i < 9; i++) {
    const a = seg(tt, tA + 0.5 + i * 0.24, tA + 0.8 + i * 0.24), y = -186 + i * 50; if (a <= 0) continue;
    const R = RR[i] * E.out3(a); cels(g, xf(ring(0, 0, R * 0.8, R, 14), mat(-292, y, (hash(i, 3) - 0.5) * 0.5)), { base: i < 3 ? '#ecc67c' : EGGCOL[i % 4][0], sh: i < 3 ? '#c79a48' : EGGCOL[i % 4][1], sw: R * 0.3, L: LIGHT, line: P.ink, lw: 1.8, seed: i });
    const len = 300 + 200 * hash(i, 11), p = []; for (let u = 0; u <= len * a; u += 10) p.push([-252 + u, y + 3 * n1(u / 16 + i * 9, 13) + 2 * Math.sin(u / 9 + i)]);
    if (p.length > 2) ink(g, p, 5, { col: CARD.ink, a: 0.82, t0: 0.03, t1: 0.06, min: 0.6, seed: i });
  }
  for (let i = 0; i < 3; i++) fillPts(g, ring(-292, 270 + i * 17, 3.4, 3.4, 8), css(CARD.soft, fin(tt, tA + 2.8)));
  const tS = sd('list', 0, 0.74), a = fin(tt, tS, 0.25);
  if (a > 0) { const sc = 1.25 - 0.25 * E.out3(a); g.save(); g.translate(60, 318); g.rotate(-0.03); g.scale(sc, sc); const b2 = rough(rectP(-232, -58, 232, 58), 1.5, 9, 12); g.globalAlpha = a; cels(g, b2, { base: '#fbf4e2', sh: '#fbf4e2', sw: 0, L: LIGHT, line: CARD.date, lw: 5, la: a, seed: 9 }); g.globalAlpha = 1; txt(g, 'S&P 500', 0, 4, 92, CARD.date, a, { weight: 700 }); g.restore(); }
  g.restore();
});

// ---------- 3 (and later 14). The basket on the grass. It fills with eggs; then ten of them grow far bigger than the rest. ----------
const BK = { x: 1310, y: 612, s: 2.2 };
function basketScene(g, t, k, o) {
  meadow(g, 1090 + 30 * k, 664, 1.36 + 0.05 * k);
  groundShadow(g, BK.x, BK.y + 105 * BK.s + 4, 235, 24);
  basketP(g, BK.x, BK.y + (o.dip ?? 0), BK.s, o);
}
shot('basket', ST('basket'), EN('basket'), null, (g, local, t) => {
  const tt = on2(t), k = E.io2(seg(t, ST('basket'), EN('basket'))), tF = sd('basket', 0, 0.42), tB = sd('basket', 1, 0.5);
  const fill = seg(tt, tF, sd('basket', 0, 1) + 0.6), big = kf(tt, [[tB, 0], [tB + 0.9, 1.08, E.out3], [tB + 1.3, 1, E.io2]]), dip = kf(tt, [[tB + 0.2, 0], [tB + 0.9, 9, E.out3]]);
  basketScene(g, t, k, { fill, big, dip, tilt: 0.012 * clamp(big) });
  const a0 = fin(t, sd('basket', 0, 0.05)), a1 = fin(t, sd('basket', 0, 0.5)), a2 = fin(t, sd('basket', 1, 0.3)), a3 = fin(t, sd('basket', 1, 0.72));
  card(g, 80, 90, [cDate('AN INDEX FUND', a0), cHead('A basket that holds', a0, 54), cHead('every company on the list', a1, 54), cSub('Each one in proportion to its size,', a2, { gap: 14 }), cSub('so the biggest weigh the most.', a3)], { a: a0 });
});

// ---------- 4. The summit. The path that is the price of the index climbs to its record close. ----------
shot('summit', ST('summit'), EN('summit'), null, (g, local, t) => {
  const t0 = ST('summit'), t1 = EN('summit'), k = E.io2(seg(t, t0, t1)), z = lerp(0.44, 0.52, k), cx = lerp(1010, 1330, k), cy = Y0 - 110 / z, ps = 1.7, tArr = sd('summit', 0, 0.66);
  const X = tt => kf(tt, [[t0 - 0.4, 930], [tArr, X_TOP - 8, E.out2]]), arr = seg(on2(t), tArr, tArr + 0.4);
  world(g, t, cx, cy, z, { ps, actors: gg => hiker(gg, t, X, { ps, pose: arr > 0 ? { look: [0.5, -0.4], smile: 0.4 + 0.5 * arr, brow: 0.4 * arr } : {} }) });
  card(g, 80, 70, [cDate('6 OCTOBER 2026'), cHead('Record close'), cSub('S&P 500: its highest point')], { a: fin(t, sd('summit', 0, 0.5)) });
  card(g, 80, 770, [cSub('The path is the price of the index', 1, { size: 36, col: CARD.ink })], { a: span(t, sd('summit', 0, 0.08), t1 + 1), rot: 0.008, seed: 6 });
}, { in: { type: 'dissolve', dur: 0.8 } });

// ---------- 5 to 9. The shocks. Each lands ahead of her as the line names it; the fog rolls back and shows how the path fell. ----------
function shockShot(id, o) {
  const ev = EVT[id], t0 = ST(id), t1 = EN(id), z = o.z ?? 1, stop = ev.x - 210, go = ev.land + 2.2;
  const xa = stop - Math.min(430, 125 * (ev.land - 0.9 - t0 + 0.5)), xb = stop + Math.min(o.walk ?? 75, 135 * (t1 + 0.5 - go));
  const X = tt => kf(tt, [[t0 - 0.5, xa], [ev.land - 0.9, stop, E.out2], [go, stop], [t1 + 0.5, xb, E.io2]]);
  shot(id, t0, t1, null, (g, local, t) => {
    const k = E.io2(seg(t, t0, t1)), cxa = ev.x - 270, cxb = ev.x + 230, cx = lerp(cxa, cxb, k), cy = lerp(pathY0(cxa), pathY0(cxb + 120), k) - 160 / z;
    world(g, t, cx, cy, z, { actors: gg => hiker(gg, t, X, { land: ev.land }) });
    o.cards(g, t, ev);
  });
}
function noteIcon(g) { cels(g, rough(rectP(-50, -34, 50, 34), 1.2, 4, 10), { base: '#d7e4c9', sh: '#b4c8a6', sw: 5, L: LIGHT, line: P.ink, lw: 2.2, seed: 4, la: g.globalAlpha }); txt(g, '%', 0, 3, 46, '#35553c', 1, { weight: 700 }); }
shockShot('rates', { cards: (g, t, ev) => {
  const a = fin(t, ev.land + 0.15), t9 = sd('rates', 2, 0);
  card(g, 80, 70, [cDate('7 OCTOBER'), cHead('Borrowing costs'), cSub('Yield on the 10-year US Treasury', fin(t, t9 + 0.2)), cNum('5.36%', fin(t, sd('rates', 2, 0.42))), cSub('its highest since 2002', fin(t, sd('rates', 2, 0.8)))], { a });
  card(g, 1130, 96, [cDate('A YIELD'), cHead('the interest', 1, 46), cHead('a borrower pays', 1, 46)], { a: fin(t, sd('rates', 1, 0.05)), iconW: 128, icon: noteIcon, rot: 0.012, seed: 8 });
} });
shockShot('oil', { cards: (g, t, ev) => {
  card(g, 80, 70, [cDate('LATE OCTOBER'), cHead('Oil'), cNum('$104', fin(t, sd('oil', 0, 0.55))), cSub('a barrel of US crude (WTI)', fin(t, sd('oil', 0, 0.75)))], { a: fin(t, ev.land + 0.15), minW: 430 });
} });
shockShot('tech', { cards: (g, t, ev) => {
  card(g, 80, 70, [cDate('30 OCTOBER'), cHead('Big-tech results'), cSub('Alphabet: its worst day in over 20 years', fin(t, sd('tech', 0, 0.62))), cNum('about −2%', fin(t, sd('tech', 1, 0.5)), CARD.down, 112), cSub('S&P 500, that day', fin(t, sd('tech', 1, 0.5)))], { a: fin(t, ev.land + 0.15) });
} });
// the election, and two days later the worst day since April 2025: a cliff
{
  const ev = EVT.vote, t0 = ST('vote'), t1 = EN('vote'), z = 0.8, stop = ev.x - 210, t5 = sd('vote', 1, 0.3);
  const X = tt => kf(tt, [[t0 - 0.5, stop - 280], [ev.land - 0.9, stop, E.out2], [t5 + 0.6, stop], [t5 + 4.0, 4520, E.io2]]);
  shot('vote', t0, t1, null, (g, local, t) => {
    const k1 = E.io2(seg(t, t0, ev.land + 2.5)), k2 = E.io2(seg(t, t5 - 0.3, t5 + 3.4)), cx = lerp(lerp(4120, 4300, k1), 4700, k2), cy = lerp(pathY0(4300), 665, k2) - 160 / z, tt = on2(t);
    const edge = seg(tt, t5 + 3.9, t5 + 4.3);
    world(g, t, cx, cy, z, { ps: 1.15, actors: gg => hiker(gg, t, X, { land: ev.land, ps: 1.15, pose: edge > 0 ? { look: [0.6, 0.9], worry: 0.8, smile: -0.2, tilt: 0.06 } : {} }),
      over: gg => { const ka = E.out3(seg(tt, sd('vote', 1, 0.5), sd('vote', 1, 0.5) + 0.7)); if (ka > 0) { gg.save(); gg.translate(4835, 0); arrowV(gg, 0, pathY0(4560) - 6, pathY0(4770) - 4, CARD.down, ka, 9); gg.restore(); } } });
    const sw = seg(t, t5 - 0.5, t5 - 0.1);
    card(g, 80, 70, [cDate('3 NOVEMBER'), cHead('Midterm elections'), cSub('Democrats won.', fin(t, sd('vote', 0, 0.48))), cSub('Investors feared a slower build-out', fin(t, sd('vote', 0, 0.62))), cSub('of AI data centres.', fin(t, sd('vote', 0, 0.62)))], { a: fin(t, ev.land + 0.15) * (1 - sw) });
    card(g, 80, 70, [cDate('5 NOVEMBER'), cNum('−4.4%', fin(t, sd('vote', 1, 0.45)), CARD.down), cSub('S&P 500, in one day', fin(t, sd('vote', 1, 0.45))), cSub('Its worst day since April 2025', fin(t, sd('vote', 1, 0.7)))], { a: fin(t, t5 - 0.1), minW: 480 });
  });
}
shockShot('nvidia', { cards: (g, t, ev) => {
  card(g, 80, 70, [cDate('12 NOVEMBER'), cHead('Nvidia'), cSub('Its chief executive resigned.'), cSub('23 November: reinstated by the board.', fin(t, sd('nvidia', 0, 0.6)))], { a: fin(t, ev.land + 0.15) });
} });
