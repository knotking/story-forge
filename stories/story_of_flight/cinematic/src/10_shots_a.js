// ================= The Story of Flight: scenes 1 to 6 (the dream, Leonardo, the balloon, the gliders, the Wrights, the oceans) =================
const IDS = ['dream', 'leonardo', 'balloon', 'glider', 'wright', 'ocean', 'airliner', 'jet', 'jumbo', 'drone', 'mars', 'end'];
const until = id => { const n = IDS[IDS.indexOf(id) + 1]; return n ? CUE[n] : DUR; };
const LABELS = [['dream', 'Long ago', 'Watching the birds'], ['leonardo', 'Around 1490', 'Leonardo da Vinci'], ['balloon', '1783', 'The Montgolfier balloon'], ['glider', '1799 to 1896', 'Cayley and Lilienthal'],
  ['wright', '17 December 1903', 'Kitty Hawk, North Carolina'], ['ocean', '1909 and 1927', 'Blériot and Lindbergh'], ['airliner', 'The 1930s', 'The first airliners'], ['jet', '1939 to 1947', 'Jets, and the speed of sound'],
  ['jumbo', '1970', 'The jumbo jet'], ['drone', 'Today', 'Drones'], ['mars', '2021', 'Ingenuity, on Mars']];
function overlay(g, t) {
  for (const [id, title, sub] of LABELS) { const a = Math.min(seg(t, CUE[id] + 0.5, CUE[id] + 1.1), 1 - seg(t, until(id) - 0.9, until(id) - 0.4)); if (a <= 0) continue;
    caption(g, title, { x: 96, y: 124, align: 'left', size: 56, weight: 600, a }); caption(g, sub, { x: 99, y: 170, align: 'left', size: 30, italic: true, a: a * 0.92 }); }
  const e = seg(t, CUE['end-say2'] + 3.4, CUE['end-say2'] + 4.4);
  if (e > 0) { caption(g, 'The Story of Flight', { y: 470, size: 96, weight: 600, a: e }); caption(g, 'from kites to drones', { y: 532, size: 38, italic: true, a: e * 0.9 }); }
}
const meadow = seed => simplePlate(seed, DAY, ['#9ab366', '#7f9a5c', '#6b8946'], { clouds: FAIR, grass: GRASS, gy: 860, back: (g, r) => { for (let i = 0; i < 5; i++) tree(g, 1500 + i * 150 + r() * 60, 870, 200 + r() * 100, 14, ['#26401f', '#3f5f2e', '#62843f', '#9bb866'], r, { crownR: 80 + r() * 30, lumps: 7 }); } });

// ---------- 1. A child in a meadow watches the birds go over; then a kite goes up on its string. ----------
shot('dream', CUE.dream, CUE.leonardo, () => ({ back: meadow(11) }), (g, local, t, S) => {
  const tt = on2(t), D = CUE.leonardo - CUE.dream, u = local / D, k = E.io2(seg(tt, CUE['dream-say2'] - 1.2, CUE['dream-say2'] + 1.6));
  g.save(); cam(g, 960, lerp(600, 500, E.io2(u)), lerp(1.12, 1.0, E.io2(u))); plateDraw(g, S.back);
  for (let i = 0; i < 9; i++) { const v = ((tt - CUE.dream) / 9 + i * 0.03) % 1.3; bird(g, lerp(-150, 2100, v) + (i % 3) * 30, 300 + 50 * Math.sin(i * 2.1) - v * 120 + (i % 2) * 30, 22, Math.sin(tt * 11 + i), css('#2a2c3c', 0.9)); }
  const kp = [lerp(760, 1180, k) + 30 * Math.sin(tt * 0.9), lerp(900, 330, k) + 18 * Math.sin(tt * 1.4)];
  const c = person(g, 620, 1010, 0.8, { who: 'child', armR: k > 0.05 ? [lerp(1.4, -0.7, k), lerp(1.5, -1.1, k)] : [-0.9, -2.3], armL: [1.9, 1.6], tilt: -0.1, look: [0.6, -0.9], brow: 0.6, smile: 0.7, blink: blinkAt(tt, 2) });
  if (k > 0.03) kite(g, kp[0], kp[1], 1.1, 0.25 + 0.1 * Math.sin(tt * 1.7), tt, c.R);
  g.restore();
});

// ---------- 2. Leonardo's study by candlelight. A flying machine appears on the parchment, line by line. ----------
const LEO = [[[900, 520], [1040, 470], [1250, 450], [1470, 470], [1600, 520]], [[1250, 450], [1250, 620]], [[1040, 470], [1010, 380], [900, 330], [760, 350]], [[1470, 470], [1500, 380], [1610, 330], [1750, 350]],
  [[760, 350], [820, 420], [900, 520]], [[1750, 350], [1690, 420], [1600, 520]], [[900, 330], [930, 430], [960, 500]], [[1610, 330], [1580, 430], [1540, 500]], [[1010, 380], [1090, 420], [1150, 460]], [[1500, 380], [1420, 420], [1350, 460]],
  [[1250, 620], [1210, 700], [1250, 720], [1290, 700], [1250, 620]], [[1220, 540], [1250, 500], [1280, 540], [1250, 580], [1220, 540]], [[840, 640], [900, 630], [960, 644], [1020, 632], [1080, 642]], [[1420, 640], [1480, 632], [1540, 644], [1600, 630], [1660, 642]], [[860, 676], [920, 668], [980, 680], [1040, 670]]];
shot('leonardo', CUE.leonardo, CUE.balloon, () => ({ back: roomPlate(21, { wall: '#7a5a44', wallCols: ['#7a5a44', '#8a6a52', '#6a4c38'], wains: '#4a3426', floor: '#5a4232', floorCols: ['#5a4232', '#6a5040', '#4a3628'], floorY: 900,
  win: { x: 120, y: 150, w: 260, h: 380, sky: [[0, '#1c2438'], [380, '#3a4466']], frame: '#8a6a4a' },
  extra: (g, r) => { slab(g, 700, 250, 1800, 790, '#ecdcb4', '#c9b88a', { sw: 10, lw: 3, seed: 5, rough: 1.2 }); for (const x of [760, 1740]) fillPts(g, ring(x, 276, 6, 6, 8), css('#4a3426')); } }) }), (g, local, t, S) => {
  const tt = on2(t), D = CUE.balloon - CUE.leonardo, u = local / D, pr = seg(tt, CUE.leonardo + 0.8, CUE.balloon - 2.2) * LEO.length, cur = Math.min(LEO.length - 1, Math.floor(pr)), f = pr - cur;
  g.save(); cam(g, lerp(1000, 1100, E.io2(u)), lerp(540, 520, E.io2(u)), lerp(1.0, 1.12, E.io2(u))); plateDraw(g, S.back);
  glow(g, 620, 600, 700, '#ffd98a', 0.3 + 0.03 * Math.sin(t * 9));
  LEO.forEach((ln, i) => sketch(g, ln, i < 11 ? 4.5 : 2.5, pr - i));
  const d = densify(LEO[cur], false, 8), tip = pr >= LEO.length ? [1000, 700] : d[Math.min(d.length - 1, Math.floor(d.length * f))];
  const h = person(g, 560, 1020, 1.12, { who: 'leo', reachR: [Math.max(700, tip[0] - 20), tip[1] + 10], armL: [1.9, 1.5], tilt: 0.05, look: [0.9, -0.3], brow: 0.3, smile: 0.3, blink: blinkAt(tt, 3) });
  ink(g, [[h.R[0] - 16, h.R[1] + 26], [h.R[0] + 20, h.R[1] - 12]], 5, { col: css('#f1ece0'), t0: 0.6, t1: 0, min: 0.3 });
  slab(g, 380, 830, 470, 900, '#4a3426', '#2e2018', { sw: 6, seed: 8 }); fillPts(g, rectP(416, 760, 432, 832), css('#f1ece0')); fillPts(g, catmull([[416, 760], [424, 720 + 6 * Math.sin(t * 13)], [432, 760]], true, 4), css('#ffb04a'));
  g.restore(); motes(g, t, 20, 5, [300, 200, 900, 600], '#ffe9c0', 0.3);
}, { in: { type: 'dissolve', dur: 0.8 } });

// ---------- 3. Paris, 1783. The great blue and gold balloon lifts off over the rooftops while the crowd waves. ----------
shot('balloon', CUE.balloon, CUE.glider, () => ({ back: simplePlate(31, [[0, '#6a9ccc'], [420, '#b6d2e0'], [780, '#f0e4c4']], ['#b9c48a', '#9aa86a', '#7a8a52'], { clouds: FAIR, gy: 880,
  back: (g, r) => { houses(g, r, -80, 2160, 800, { h: 110, dh: 90, roof: '#5a6a7a' }); houses(g, r, -80, 2160, 880, { h: 90, dh: 60 }); },
  front: (g, r) => { for (let k = 0; k < 3; k++) crowdRow(g, r, -80, 2160, 930 + k * 40, 1.2 + k * 0.5, ['#7a3a4a', '#3f5f86', '#5a7a4a', '#c9a24c', '#e9e2d0', '#4a3a34']); } }) }), (g, local, t, S) => {
  const tt = on2(t), D = CUE.glider - CUE.balloon, u = local / D, up = E.io2(seg(tt, CUE.balloon + 2.5, CUE.glider - 0.5));
  g.save(); cam(g, lerp(960, 1000, u), lerp(620, 470, E.io2(u)), lerp(1.1, 1.0, E.io2(u))); plateDraw(g, S.back);
  hotBalloon(g, 1000 + 120 * up + 20 * Math.sin(tt * 0.6), lerp(640, 250, up), lerp(1.25, 1.0, up), tt);
  for (const [who, x, sc, fl, sd] of [['envoy', 420, 0.8, false, 1], ['singer', 620, 0.74, false, 2], ['young', 1560, 0.8, true, 3], ['child', 1380, 0.56, true, 4]]) { const wv = up > 0.1;
    person(g, x, 1090, sc, { who, flip: fl, armR: wv ? [-0.9 + 0.25 * Math.sin(tt * 7 + sd), -1.6 + 0.3 * Math.sin(tt * 7 + sd)] : undefined, look: [0.7, -0.9], brow: 0.7, smile: 0.9, mouth: wv ? 0.4 : 0, blink: blinkAt(tt, sd) }); }
  g.restore();
}, { in: { type: 'dissolve', dur: 0.8 } });

// ---------- 4. The shape of a wing, drawn in the sky; then a man runs down a hill and the glider carries him. ----------
shot('glider', CUE.glider, CUE.wright, () => { const top = x => 520 + 420 * E.io2(seg(x, 200, 1700)) - 14 * Math.sin(x / 150);
  return { top, back: simplePlate(41, DAY, ['#a6c070', '#86a65c', '#6b8f46'], { clouds: FAIR, gy: 760, top, grass: GRASS }) }; }, (g, local, t, S) => {
  const tt = on2(t), D = CUE.wright - CUE.glider, u = local / D, L1 = LINE('glider-say1'), dg = seg(tt, L1.t + L1.d * 0.45, L1.t + L1.d) * (1 - seg(tt, CUE['glider-say2'] + 1, CUE['glider-say2'] + 2)), go = CUE['glider-say2'] + 1.6, fl = seg(tt, go, until('glider') - 0.3);
  g.save(); cam(g, lerp(900, 1040, E.io2(u)), 540, 1.0); plateDraw(g, S.back);
  if (dg > 0) { const p = seg(tt, L1.t + L1.d * 0.45, L1.t + L1.d + 1), ox = 1230, oy = 300;       // the wing in section, with the air going over and under
    g.save(); g.globalAlpha = dg; fillPts(g, rough(rectP(ox - 330, oy - 180, ox + 330, oy + 170), 2, 4, 14), css('#f6efd8', 0.92));
    sketch(g, [[ox - 220, oy + 10], [ox - 120, oy - 60], [ox + 40, oy - 56], [ox + 220, oy + 14], [ox + 40, oy + 6], [ox - 120, oy + 16], [ox - 220, oy + 10]], 5, p * 3);
    for (let i = 0; i < 3; i++) sketch(g, catmull([[ox - 300, oy - 60 + i * 50], [ox - 120, oy - 110 + i * 70], [ox + 60, oy - 100 + i * 66], [ox + 300, oy - 40 + i * 44]], false, 8), 2.5, p * 3 - 1 - i * 0.3, '#3f5f86');
    sketch(g, [[ox, oy - 70], [ox, oy - 150]], 5, p * 3 - 2, '#a8382a'); sketch(g, [[ox - 18, oy - 128], [ox, oy - 152], [ox + 18, oy - 128]], 5, p * 3 - 2.3, '#a8382a');
    if (p > 0.85) caption(g, 'lift', { x: ox + 60, y: oy - 110, size: 40, italic: true, a: 1 }); g.restore(); }
  const x = lerp(330, 1820, E.in2(fl) * 0.4 + fl * 0.6), gy = S.top(x), lift = E.out2(seg(fl, 0.12, 0.4)), y = gy - 150 - 150 * lift * Math.sin(Math.PI * Math.min(1, fl * 1.05)) - 60 * lift + 14 * Math.sin(tt * 3);
  glider(g, x, fl < 0.12 ? gy - 118 : y, 1.25, 0.18 - 0.1 * lift + 0.04 * Math.sin(tt * 2.3), fl < 0.12 ? tt * 3 : tt);
  g.restore();
}, { in: { type: 'dissolve', dur: 0.8 } });

// ---------- 5. Kitty Hawk. The Flyer runs along its rail into the wind, lifts, and stays up while the seconds count. ----------
shot('wright', CUE.wright, CUE.ocean, () => ({ back: simplePlate(51, [[0, '#7f95a8'], [460, '#b9c4c8'], [780, '#e6dcc4']], ['#e6d2a0', '#d4bc86', '#b89c68'], { clouds: { sh: '#6f7a88', mid: '#aab2ba', lit: '#d9dcd8', hi: '#eef0ec', base: '#626c7a' }, gy: 860,
  back: (g, r) => { paintRegion(g, [[-80, 740], [2160, 740], [2160, 880], [-80, 880]], '#5f8296', r, { size: 14, dens: 2, stretch: 5, a: 0.3, cols: ['#5f8296', '#7a9aa8', '#4f7286'] }); const dn = [[-80, 900]]; for (let x = -80; x <= 2160; x += 20) dn.push([x, 800 - 50 * Math.max(0, Math.sin(x / 300 + 1))]); dn.push([2160, 900]); paintRegion(g, dn, '#e0cc9a', r, { size: 14, dens: 2, a: 0.3, cols: ['#e0cc9a', '#ecdcae', '#cdb682'] }); },
  front: (g, r) => { ink(g, [[100, 968], [1250, 968]], 7, { col: css('#7a5028'), t0: 0, t1: 0, min: 0.9 }); blades(g, -80, 2160, () => 900, 160, r, ['#9aa86a', '#b9b87a', '#7a8a52'], 22, { depth: 220, a: 0.7 }); slab(g, 1700, 800, 1900, 880, '#8a7a5c', '#5f5240', { sw: 8, seed: 3 }); fillPts(g, [[1690, 802], [1800, 750], [1910, 802]], css('#6a5a44')); } }) }), (g, local, t, S) => {
  const tt = on2(t), D = CUE.ocean - CUE.wright, u = local / D, go = CUE['wright-say2'] + 2.6, roll = E.in2(seg(tt, CUE['wright-say1'] + 4.5, go)), air = clamp((t - go) / 12), up = E.out2(seg(t, go, go + 1.4)) * (1 - E.in2(seg(air, 0.9, 1)));
  const x = 380 + 560 * roll + 1050 * air, y = 950 - 190 * up - 18 * Math.sin(air * TAU * 3.2) * up;
  g.save(); cam(g, lerp(820, 1100, E.io2(seg(t, go - 2, go + 8))), lerp(600, 560, up), 1.1); plateDraw(g, S.back);
  const wx = Math.min(640, x - 340), run = tt > CUE['wright-say1'] + 4.5 && wx < 639, joy = seg(t, go + 5, go + 5.6);
  person(g, wx, 1050, 0.72, Object.assign({ who: 'wilbur', lean: run ? 0.12 : 0, armR: joy > 0 ? [lerp(1.4, -1.0, joy), lerp(1.5, -1.6, joy)] : [0.9, 0.2], look: [0.9, -0.5 * up], brow: up * 0.8, smile: 0.2 + 0.7 * up, mouth: joy * 0.5, blink: blinkAt(tt, 2) }, run ? walk(tt, 3.2) : {}));
  flyer(g, x, y, 1.5, -0.05 * up + 0.04 * Math.sin(air * TAU * 3.2 + 1) * up, tt, tt > CUE.wright + 2);
  g.restore();
  if (t > go) { const a = seg(t, go, go + 0.4) * (1 - seg(t, CUE.ocean - 0.9, CUE.ocean - 0.4)), n = Math.min(12, Math.floor(t - go) + 1); caption(g, `${n} s`, { x: 1760, y: 150, align: 'right', size: 96, weight: 600, a }); caption(g, 'in the air', { x: 1760, y: 194, align: 'right', size: 32, italic: true, a: a * 0.92 }); }
}, { in: { type: 'dissolve', dur: 0.8 } });

// ---------- 6. Over water. A frail monoplane crosses the Channel by day; night falls, and a silver one crosses the Atlantic alone. ----------
shot('ocean', CUE.ocean, CUE.airliner, () => ({ back: simplePlate(61, [[0, '#6a9ccc'], [420, '#b6d2e0'], [680, '#f0e4c4']], ['#5f8aa4', '#4a7490', '#35607c'], { clouds: FAIR, gy: 700, top: () => 700, skyH: 760 }) }), (g, local, t, S) => {
  const tt = on2(t), D = CUE.airliner - CUE.ocean, u = local / D, n0 = CUE['ocean-say2'] - 1.2, night = E.io2(seg(t, n0, n0 + 2.4)), a = (tt - CUE.ocean - 0.4) / (n0 + 1 - CUE.ocean), b = (tt - n0 - 1.4) / (CUE.airliner - n0 - 1.4);
  g.save(); cam(g, 960, lerp(520, 560, u), 1.04); plateDraw(g, S.back);
  for (let i = 0; i < 26; i++) fillPts(g, ring(hash(i, 3) * 2000, hash(i, 4) * 560, 1.4 + 2 * hash(i, 5), 1.4 + 2 * hash(i, 5), 8), css('#f6f1dc', night * (0.5 + 0.5 * Math.sin(t * 2 + i))));
  fillPts(g, rough([[1500, 720], [1500, 610], [1640, 590], [1920, 600], [2100, 610], [2100, 720]], 3, 5, 20), css('#f1ece0', 1 - night)); fillPts(g, rough([[1500, 616], [1640, 590], [2100, 606], [2100, 626], [1640, 612]], 2, 6, 20), css('#86a65c', 1 - night));
  if (a > 0 && a < 1.1) aircraft(g, lerp(-200, 1700, a), 420 + 50 * Math.sin(a * 9) + 12 * Math.sin(tt * 4), 0.8, 0.05 * Math.sin(a * 9 + 1), tt, { L: 150, F: 30, col: '#e6d2a0', sh: '#b89c68', prop: true, open: true, wheels: true });
  for (let i = 0; i < 5; i++) wave(g, tt, 720 + i * 62, 6 + i * 6, 190 + i * 20, ['#5f8aa4', '#527e9a', '#46728e', '#3a6682', '#2e5a76'][i], '#dfeef0', i * 2.3, 0.9);
  g.fillStyle = css('#0e1638', 0.72 * night); g.fillRect(-200, -200, 2400, 1500);
  glow(g, 1500, 250, 380, '#f6f1dc', 0.5 * night); fillPts(g, ring(1500, 250, 56, 56, 26), css('#f6f1dc', night)); fillPts(g, ring(1524, 238, 50, 50, 26), css('#27305a', night * 0.9));
  if (b > 0 && b < 1.1) { const px = lerp(-250, 2200, b), py = 470 + 30 * Math.sin(b * 7) + 8 * Math.sin(tt * 3); glow(g, px, py, 220, '#dfe6f0', 0.25); aircraft(g, px, py, 1.15, 0.03 * Math.sin(b * 7 + 1), tt, { L: 170, F: 40, col: '#c9ced6', sh: '#8a909a', prop: true, wheels: true, windows: 1 }); }
  g.restore();
}, { in: { type: 'dissolve', dur: 0.8 } });
