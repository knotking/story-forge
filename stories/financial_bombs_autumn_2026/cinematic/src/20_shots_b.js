// ================= The valley, the later shocks, the way back up, the weather ahead, and what it all did to the basket =================

// ---------- 10. The low. She reaches the valley floor; the camera pulls back until the summit is in the frame, and the fall is measured. ----------
{
  const t0 = ST('low'), t1 = EN('low'), tR = sd('low', 0, 0.2), tP = sd('low', 1, 0) - 0.6;
  const X = tt => kf(tt, [[t0 - 0.5, 5640], [tR + 0.2, 5900, E.out2], [tR + 3.6, 6170, E.io2]]);
  shot('low', t0, t1, null, (g, local, t) => {
    const k = E.io3(seg(t, tP, tP + 4.2)), z = lerp(0.72, 0.335, k), cx = lerp(6080, 4060, k) + 40 * seg(t, t0, tP), cy = lerp(pathY0(X_LOW) - 190, 455, k), ps = lerp(1.15, 1.9, k), tt = on2(t);
    const there = seg(tt, tR + 3.6, tR + 4.0);
    world(g, t, cx, cy, z, { ps, actors: gg => hiker(gg, t, X, { ps, pose: there > 0 ? { look: [lerp(0.5, -0.7, k), -0.5 * k], worry: 0.5, smile: 0 } : {} }) });
    const top = toScreen([X_TOP, Y0], cx, cy, z), low = toScreen([X_LOW, pathY0(X_LOW)], cx, cy, z), tM = sd('low', 1, 0.12), kd = E.out2(seg(t, tM, tM + 1.4)), ax = low[0] + 150 * z / 0.335;
    if (kd > 0) { dashed(g, [top[0] + 60, top[1] - 4], [lerp(top[0] + 60, ax + 30, kd), top[1] - 4], '#fff6e2', 5, 0.95); arrowV(g, ax, top[1] + 4, low[1] - 6, CARD.down, E.out3(seg(t, tM + 1.2, tM + 2.0)), 8); dashed(g, [low[0] + 20, low[1]], [lerp(low[0] + 20, ax + 30, seg(t, tM + 1.2, tM + 1.6)), low[1]], '#fff6e2', 4, 0.8); }
    card(g, 70, 50, [cDate('20 NOVEMBER'), cHead('The low'), cNum('6,910', fin(t, sd('low', 0, 0.62)), null, 112), cSub('S&P 500 at the close', fin(t, sd('low', 0, 0.62)))], { a: fin(t, sd('low', 0, 0.45)) });
    card(g, 1420, 150, [cNum('−11.6%', 1, CARD.down, 104), cSub('below the 6 October record')], { a: fin(t, sd('low', 1, 0.14)), rot: 0.01, seed: 8, pad: 26 });
    card(g, 760, 60, [cDate('A CORRECTION'), cHead('a fall of 10%', 1, 50), cHead('or more', 1, 50)], { a: fin(t, sd('low', 1, 0.6)), rot: 0.006, seed: 9 });
  });
}

// ---------- 11 to 13. The shocks that came after the low. The path is climbing now; they dent it and it goes on. ----------
shockShot('bank', { cards: (g, t, ev) => {
  card(g, 80, 70, [cDate('LATE NOVEMBER'), cHead('A bank fails'), cSub('United Fidelity Bank', fin(t, sd('bank', 0, 0.45)), { col: CARD.ink, size: 38 }), cSub('just under $6 billion in assets', fin(t, sd('bank', 0, 0.7))), cSub('The largest US bank failure', fin(t, sd('bank', 1, 0.15)), { gap: 12 }), cSub('in more than two and a half years', fin(t, sd('bank', 1, 0.15)))], { a: fin(t, ev.land + 0.15) });
} });
shockShot('jobs', { cards: (g, t, ev) => {
  card(g, 80, 70, [cDate('NOVEMBER'), cHead('The jobs number'), cNum('−6,000', fin(t, sd('jobs', 0, 0.55)), CARD.down), cSub('jobs lost in the US economy', fin(t, sd('jobs', 0, 0.55)))], { a: fin(t, ev.land + 0.15) });
} });
shockShot('dec4', { cards: (g, t, ev) => {
  card(g, 80, 70, [cDate('4 DECEMBER'), cHead('Nvidia'), cSub('Its quarterly report will be filed late.', fin(t, sd('dec4', 0, 0.36))), cSub('It disclosed weaknesses in its controls', fin(t, sd('dec4', 0, 0.62))), cSub('over financial reporting.', fin(t, sd('dec4', 0, 0.62)))], { a: fin(t, ev.land + 0.15) });
} });

// ---------- 14. The bounce: from the valley floor up to 4 December, measured. ----------
{
  const t0 = ST('bounce'), t1 = EN('bounce'), ps = 1.6, X = tt => kf(tt, [[t0 - 0.5, 8140], [sd('bounce', 0, 0.5), X_NOW - 60, E.out2]]);
  shot('bounce', t0, t1, null, (g, local, t) => {
    const k = E.io2(seg(t, t0, t1)), z = lerp(0.52, 0.48, k), cx = lerp(7380, 7460, k), cy = 610;
    world(g, t, cx, cy, z, { ps, actors: gg => hiker(gg, t, X, { ps, pose: { smile: 0.6 } }) });
    const low = toScreen([X_LOW, pathY0(X_LOW)], cx, cy, z), now = toScreen([X_NOW, pathY0(X_NOW)], cx, cy, z), tM = sd('bounce', 0, 0.3), kd = E.out2(seg(t, tM, tM + 1.6)), ax = now[0] + 250 * z;
    if (kd > 0) { dashed(g, [low[0] + 30, low[1]], [lerp(low[0] + 30, ax + 30, kd), low[1]], '#fff6e2', 5, 0.95); arrowV(g, ax, low[1] - 4, now[1] + 6, CARD.up, E.out3(seg(t, tM + 1.4, tM + 2.3)), 8); }
    card(g, 80, 70, [cDate('20 NOVEMBER TO 4 DECEMBER'), cNum('+5.55%', fin(t, sd('bounce', 0, 0.72)), CARD.up), cSub('S&P 500, up from the low', fin(t, sd('bounce', 0, 0.72)))], { a: fin(t, sd('bounce', 0, 0.3)) });
  }, { in: { type: 'dissolve', dur: 0.8 } });
}

// ---------- 15. The weather ahead: the Fed meeting, not yet arrived. She stands and looks at the fog. ----------
{
  const t0 = ST('fed'), t1 = EN('fed'), X = () => X_NOW - 60;
  shot('fed', t0, t1, null, (g, local, t) => {
    const k = E.io2(seg(t, t0, t1)), z = lerp(0.92, 1.0, k), cx = lerp(8720, 8800, k), cy = pathY0(X_NOW) - 170 / z, tt = on2(t);
    world(g, t, cx, cy, z, { dark: E.io2(seg(t, t0, t0 + 3)), actors: gg => hiker(gg, t, X, { pose: { wind: 0.75 + 0.2 * n1(t * 0.8, 3), look: [0.8, -0.3], worry: 0.35, smile: 0.1 } }),
      over: gg => { for (let i = 0; i < 26; i++) { const h1 = hash(i, 91), h2 = hash(i, 92), x = 9020 + h1 * 1100, yy = ((h2 * 900 + tt * (260 + 120 * h1)) % 900) - 60 + cy - 380; ink(gg, [[x, yy], [x - 7, yy + 24], [x - 14, yy + 48]], 3, { col: '#8791a8', a: 0.5, seed: i }); } } });
    card(g, 1030, 80, [cDate('8 AND 9 DECEMBER'), cHead('The Federal Reserve meets', 1, 54), cNum('94.9%', fin(t, sd('fed', 1, 0.2))), cSub('the chance markets put on a', fin(t, sd('fed', 1, 0.3))), cSub('quarter-point rise in interest rates', fin(t, sd('fed', 1, 0.3))), cSub('The decision was not known when this film was made.', fin(t, sd('fed', 1, 0.72)), { it: true, size: 29, gap: 12 })], { a: fin(t, sd('fed', 0, 0.45)), rot: 0.008 });
  });
}

// ---------- 16. Back to the basket: what the fall from record to low did to her fund. ----------
shot('fund', ST('fund'), EN('fund'), null, (g, local, t) => {
  const tt = on2(t), k = E.io2(seg(t, ST('fund'), EN('fund'))), cx = lerp(900, 860, k), cy = 590, z = lerp(1.12, 1.18, k);
  meadow(g, cx, cy, z); g.save(); cam(g, cx, cy, z);
  const up = E.io2(seg(tt, sd('fund', 0, 0.9), sd('fund', 0, 0.9) + 0.6));
  groundShadow(g, 600, 910, 130, 15);
  mara(g, 620, 905, 1.3, { basket: true, t: tt, wind: windAt(t) * 0.6, look: [lerp(-0.9, 0.5, up), lerp(0.9, 0, up)], worry: 0.6 * (1 - up), smile: lerp(-0.1, 0.35, up), tilt: lerp(-0.07, 0, up), blink: blinkAt(tt, 2) });
  g.restore();
  card(g, 980, 120, [cDate('HER INDEX FUND'), cHead('From the record to the low', 1, 46), cNum('about −11.6%', fin(t, sd('fund', 0, 0.62)), CARD.down, 104), cSub('6 October to 20 November', fin(t, sd('fund', 0, 0.62)))], { a: fin(t, sd('fund', 0, 0.3)), rot: 0.008 });
}, { in: { type: 'dissolve', dur: 0.8 } });

// ---------- 17. The ten biggest eggs. ----------
function shareBar(g, x, y, w, share, a, labels) {
  if (a <= 0) return; g.save(); g.globalAlpha = a;
  const box = rough(rectP(x, y, x + w, y + 46), 1.2, 5, 12), k = E.out3(clamp(a));
  cels(g, box, { base: '#f3ead8', sh: '#f3ead8', sw: 0, L: LIGHT, line: P.ink, lw: 2.6, la: a, seed: 5, after: gg => fillPts(gg, rectP(x, y, x + Math.max(3, w * share * k), y + 46), '#e9b94e') });
  g.globalAlpha = a; txt(g, labels[0], x, y + 76, 30, '#fff6e2', 1, { align: 'left' }); if (labels[1]) txt(g, labels[1], x + w, y + 76, 30, '#fff6e2', 1, { align: 'right' }); g.restore();
}
shot('ten', ST('ten'), EN('ten'), null, (g, local, t) => {
  const tt = on2(t), k = E.io2(seg(t, ST('ten'), EN('ten'))), tH = sd('ten', 0, 0.08), tF = sd('ten', 0, 0.74);
  const drop = kf(tt, [[tF, 0], [tF + 0.25, 1, E.in2], [tF + 0.55, 0.75, E.out2], [tF + 0.8, 0.85, E.io2]]);
  basketScene(g, t, 1 - k * 0.5, { hl: E.out3(seg(tt, tH, tH + 0.6)), sink: drop, dip: 16 * drop + 9, tilt: 0.012 });
  const a = fin(t, tH);
  card(g, 80, 90, [cDate('THE TEN LARGEST COMPANIES'), cNum('about 37%', fin(t, sd('ten', 0, 0.3))), cSub('of the S&P 500 index fund SPY', fin(t, sd('ten', 0, 0.3))), cSub('(holdings on 18 November 2026)', fin(t, sd('ten', 0, 0.3)), { size: 27, it: true })], { a });
  caption(g, 'ten largest', { x: 92, y: 520, align: 'left', size: 35, a: fin(t, sd('ten', 0, 0.36)) }); caption(g, 'every other company', { x: 772, y: 520, align: 'right', size: 35, a: fin(t, sd('ten', 0, 0.36)) });
  shareBar(g, 90, 536, 680, 0.37, fin(t, sd('ten', 0, 0.36), 0.8), ['', '']);
});

// ---------- 18 to 20. Two baskets on two posts: the ordinary fund and the equal-weight fund. One staging, three questions. ----------
const TB = { xl: 400, xr: 1190, y: 566, s: 1.55, nl: 800, nr: 1590 };
function twoBaskets(g, t) {
  const tt = on2(t), tE = ST('equal'), tW = ST('week'), tY = ST('year'), k = seg(t, tE, EN('year'));
  meadow(g, 960 + 30 * k, 600, 1.12);
  const tIn = sd('equal', 0, 0.12), inR = E.out3(seg(tt, tIn, tIn + 0.6)), tw = sd('week', 0, 0.2), ty = sd('year', 1, 0.1);
  // how far each basket has moved from its starting line: down in the worst week, up over the year (pixels per percent, not to any other scale)
  const mv = (wk, yr, dw, dy) => kf(tt, [[tw + dw, 0], [tw + dw + 0.9, wk * 4.2, E.io2], [tY - 0.5, wk * 4.2], [tY + 0.4, 0, E.io2], [ty + dy, 0], [ty + dy + 1.1, -yr * 3.1, E.io2]]);
  const dl = mv(8.6, 6.77, 0, 0), dr = mv(6.2, 16.1, sd('week', 0, 0.62) - tw, sd('year', 1, 0.6) - ty), base = TB.y + 105 * TB.s;
  const post = (x, d, a) => { if (a <= 0) return; g.globalAlpha = a; cels(g, rough(rectP(x - 15, base + d + 8, x + 15, 1100), 1, 4, 14), { base: '#a87c4e', sh: '#7b5836', sw: 6, L: LIGHT, line: P.ink, lw: 2.4, la: a, seed: 4 });
    g.globalAlpha = a; cels(g, rough(rectP(x - 185, base + d - 2, x + 185, base + d + 16), 1.2, 6, 14), { base: '#c79a62', sh: '#96703f', sw: 5, L: LIGHT, line: P.ink, lw: 2.4, la: a, seed: 6 }); g.globalAlpha = 1; };
  const ref = seg(t, tw - 0.4, tw) * (1 - seg(t, EN('year') - 0.1, EN('year')));
  post(TB.xl, dl, 1); post(TB.xr, dr, inR);
  if (ref > 0) for (const x of [TB.xl, TB.xr]) dashed(g, [x - 250, base + 7], [x + 250, base + 7], '#fff6e2', 4, 0.9 * ref);
  basketP(g, TB.xl, TB.y + dl, TB.s, { mode: 'cap' });
  if (inR > 0) { g.save(); g.translate(TB.xr, TB.y + dr); g.scale(0.6 + 0.4 * inR, 0.6 + 0.4 * inR); basketP(g, 0, 0, TB.s, { mode: 'equal' }); g.restore(); }
  card(g, TB.xl, 36, [cHead('Ordinary index fund', 1, 44), cSub('each company by its size', 1, { size: 29 })], { center: true, a: fin(t, tE + 0.3), seed: 4 });
  card(g, TB.xr, 36, [cHead('Equal-weight fund', 1, 44), cSub('each company the same share', fin(t, sd('equal', 0, 0.62)), { size: 29 })], { center: true, a: fin(t, tIn + 0.2), rot: 0.01, seed: 7 });
  // the figure beside each basket: three in turn
  const fig = (x, s, sub, col, a, sub2) => { if (a <= 0) return; caption(g, s, { x, y: 520, size: s.length > 6 ? 78 : 104, weight: 700, col, a }); caption(g, sub, { x, y: 570, size: 35, a }); if (sub2) caption(g, sub2, { x, y: 612, size: 35, a }); };
  const o1 = t0 => 1 - seg(t, t0 - 0.5, t0 - 0.15);
  fig(TB.nl, 'about 37%', 'is its ten largest', '#ffe6a6', fin(t, sd('equal', 0, 0.3)) * o1(tW), 'holdings'); fig(TB.nr, 'about 2.7%', 'is its ten largest', '#ffe6a6', fin(t, sd('equal', 1, 0.45)) * o1(tW), 'holdings');
  fig(TB.nl, '−8.6%', 'in the worst week', '#ffc3ae', fin(t, sd('week', 0, 0.3)) * o1(tY), '(to 20 November)'); fig(TB.nr, '−6.2%', 'in the worst week', '#ffc3ae', fin(t, sd('week', 0, 0.72)) * o1(tY), '(to 20 November)');
  fig(TB.nl, '+6.77%', 'in 2026', '#c9efc0', fin(t, sd('year', 1, 0.22)), 'through 4 December'); fig(TB.nr, '+16.1%', 'in 2026', '#c9efc0', fin(t, sd('year', 1, 0.72)), 'through 4 December');
  card(g, 960, 800, [cSub('Over the five years before, the ordinary fund had beaten the equal-weight one.', 1, { col: CARD.ink, size: 31 })], { center: true, a: span(t, sd('week', 1, 0.1), tY - 0.2), rot: -0.004, seed: 11, pad: 24 });
}
shot('equal', ST('equal'), EN('equal'), null, (g, local, t) => twoBaskets(g, t), { in: { type: 'dissolve', dur: 0.8 } });
shot('week', ST('week'), EN('week'), null, (g, local, t) => twoBaskets(g, t));
shot('year', ST('year'), EN('year'), null, (g, local, t) => twoBaskets(g, t));

// ---------- 21. The path again, seen whole from the cliff to the fog. She walks on. ----------
{
  const t0 = ST('end'), t1 = EN('end'), tT = sd('end', 0, 0.2), X = tt => kf(tt, [[t0, X_NOW - 60], [tT, X_NOW - 60], [tT + 1.2, X_NOW - 64]]);
  shot('end', t0, t1, null, (g, local, t) => {
    const k = E.io3(seg(t, t0 + 0.5, sd('end', 1, 0) + 1.5)), z = lerp(0.95, 0.4, k), cx = lerp(8700, 7150, k), cy = lerp(pathY0(X_NOW) - 180, 640, k), ps = lerp(1, 1.8, k), tt = on2(t), turn = tt > tT;
    world(g, t, cx, cy, z, { ps, dark: 1, actors: gg => hiker(gg, t, X, { ps, pose: { flip: turn, look: turn ? [0.3, -0.1] : [0.8, -0.2], smile: turn ? 0.85 : 0.2, worry: 0, wind: 0.5 } }) });
    const a1 = span(t, sd('end', 0, 0.25), sd('end', 1, 0) - 0.2), a2 = fin(t, sd('end', 1, 0.05));
    card(g, 960, 90, [cDate('AFTER EVERY SHOCK OF THE AUTUMN'), cHead('A plain index fund: still up on the year', 1, 52), cSub('S&P 500 in 2026, through 4 December: +6.77%')], { center: true, a: a1 });
    card(g, 960, 80, [cHead('A report of what happened.', 1, 58), cHead('Not advice. Not a forecast.', fin(t, sd('end', 1, 0.4)), 58), cSub('Facts as of 7 December 2026', fin(t, sd('end', 1, 0.4)), { gap: 10 })], { center: true, a: a2, seed: 9 });
  }, { in: { type: 'dissolve', dur: 0.8 } });
}
