// ================= The First Christmas: the old monk, Nazareth, Gabriel, Joseph, the order, the road, the inn =================
const DISS = { in: { type: 'dissolve', dur: 0.9 } }, DIP = { in: { type: 'dip', dur: 1.2, color: '#0a0c1c' } };
const who = (g, w, x, y, s, o) => person(g, x, y, s, Object.assign({ who: w }, o));
const speak = (tt, l) => (tt > l.t && tt < l.t + l.d) ? 0.12 + 0.3 * Math.max(0, Math.sin(tt * 8.2)) * (0.6 + 0.4 * Math.sin(tt * 2.7)) : 0;
const NF = k => [NIGHTC, k];
const span = id => until(id) - CUE[id];
const staff = (g, hand, len, s, crook) => { const top = [hand[0] + 4 * s, hand[1] - len * 0.42], pts = [[hand[0] - 6 * s, hand[1] + len * 0.58], hand, top]; if (crook) pts.push([top[0] + 10 * s, top[1] - 34 * s], [top[0] + 40 * s, top[1] - 40 * s], [top[0] + 52 * s, top[1] - 12 * s]); ink(g, crook ? catmull(pts, false, 5) : pts, 9 * s, { col: css('#6a4628'), t0: 0.02, t1: 0.05, min: 0.7, seed: 4 }); };

// ---------- the storyteller: an old monk at his table, a candle, a great book, the star in his window ----------
function cell(g, t, S, o = {}) {
  const tt = on2(t), ln = o.line;
  plateDraw(g, S.back); greatStar(g, CELL.win[0] - 56, CELL.win[1] - 84, o.star ?? 13, t, 1);
  glow(g, 560, 640, 820, '#ffb050', 0.2 + 0.02 * n1(tt * 8, 2));
  const M = who(g, 'monk', 930, 1013, 1.5, Object.assign({ sit: 'chair', blink: blinkAt(tt, 3), mouth: ln ? speak(tt, ln) : 0, reachL: [846, 790], reachR: [1040, 790], bendL: -1, bendR: 1, smile: 0.5, tilt: 0.03 * Math.sin(tt * 0.9) }, o.pose));
  plateDraw(g, S.table); book(g, 944, 826, 1.05, o.open ?? 1); candle(g, 520, 822, 1.5, t, { h: 110, R: 520, a: 0.5 });
  g.save(); g.globalCompositeOperation = 'soft-light'; glow(g, 560, 600, 900, '#ffc070', 0.5); g.restore();
  return M;
}
shot('monk', CUE.monk, CUE.nazareth, () => ({ back: P_cell(), table: P_cellTable() }), (g, local, t, S) => {
  const u = local / span('monk'), tt = on2(t), l = LN('monk'), up = seg(tt, l.t - 1.2, l.t - 0.5), k = E.io2(u);
  g.save(); cam(g, lerp(1040, 960, k), lerp(540, 590, k), lerp(1.12, 1.42, k));
  cell(g, t, S, { line: l, pose: { look: up > 0.5 ? [0, 0.1] : [0.2, 1], tilt: lerp(0.1, 0, E.out3(up)), brow: 0.3 * up, reachR: tt > l.t + l.d * 0.45 && tt < l.t + l.d ? [1150 + 8 * Math.sin(tt * 3), 720] : [1040, 790] } });
  g.restore(); motes(g, t, 14, 3, [200, 200, 900, 500], '#ffd9a0', 0.3);
});

// ---------- Nazareth by day: Mary comes to the well ----------
shot('nazareth', CUE.nazareth, CUE.gabriel, () => ({ back: P_naz() }), (g, local, t, S) => {
  const u = local / span('nazareth'), tt = on2(t), arr = CUE.nazareth + 4.6, w = seg(tt, CUE.nazareth, arr), mx = lerp(1420, 1120, w), wk = w < 1 ? walk(tt) : { stride: 0, bob: 0 };
  g.save(); cam(g, lerp(1060, 980, E.io2(u)), lerp(600, 580, u), lerp(1.08, 1.2, E.io2(u))); plateDraw(g, S.back);
  for (let i = 0; i < 4; i++) bird(g, 300 + i * 80 + t * 34, 250 + 26 * Math.sin(i * 2 + t), 18, Math.sin(t * 7 + i), css('#6a5a52'));
  who(g, 'woman1', 520, 916, 0.66, { look: [0.4, 0.5], smile: 0.6, blink: blinkAt(tt, 5), armR: [1.2, 0.2] }); who(g, 'child1', 606, 922, 0.42, { look: [-0.5, -0.6], smile: 0.7, bob: -8 * Math.abs(Math.sin(tt * 3)), blink: blinkAt(tt, 6) });
  who(g, 'man3', lerp(300, 180, u), 890, 0.5, Object.assign({ look: [-0.8, 0] }, walk(tt, 1.5)));
  well(g, 960, 916, 0.95);
  const up = seg(tt, arr + 0.3, arr + 1.0), hy = 930 - 250 * 0.82 - 30 * up;
  const M = who(g, 'mary', mx, 932, 0.82, Object.assign({ look: w < 1 ? [-0.7, 0.1] : [-0.3, -0.7 * seg(tt, arr + 1.6, arr + 2.2)], smile: 0.5 + 0.2 * up, blink: blinkAt(tt, 1), reachL: [mx - 28, hy + 8], reachR: [mx + 28, hy + 8], bendL: -1 }, wk));
  jar(g, mx, hy + 30 + (wk.bob || 0), 0.95, '#c8804a');
  g.restore(); motes(g, t, 26, 9, [0, 300, 1920, 600], '#fff2d4', 0.35);
}, DISS);

// ---------- Gabriel comes to Mary ----------
shot('gabriel', CUE.gabriel, CUE.joseph, () => ({ back: P_home() }), (g, local, t, S) => {
  const u = local / span('gabriel'), tt = on2(t), l1 = LN('gabriel', 1), l2 = LN('gabriel', 2), come = l1.t + l1.d * 0.2, a = seg(t, come - 0.5, come + 0.9), fl = Math.sin(Math.PI * seg(t, come - 0.6, come + 1.0));
  const calm = seg(tt, l1.t + l1.d * 0.72, l1.t + l1.d + 0.4), yes = seg(tt, l2.t + l2.d * 0.55, l2.t + l2.d + 0.3), fright = seg(tt, come - 0.2, come + 0.15) * (1 - calm);
  const z = kf(t, [[CUE.gabriel, 1.34], [come - 0.6, 1.3], [come + 1.2, 1.02, E.out3], [until('gabriel'), 1.08]]), cx = kf(t, [[CUE.gabriel, 790], [come - 0.6, 800], [come + 1.2, 980, E.out3], [until('gabriel'), 990]]);
  g.save(); cam(g, cx, 560, z); plateDraw(g, S.back);
  g.save(); g.globalCompositeOperation = 'soft-light'; glow(g, 1300, 520, 1200, '#fff0b8', 0.9 * a); g.restore();
  const mx = 760 - 26 * fright;
  who(g, 'mary', mx, 940, 1.0, { lean: -0.05 * fright, look: a > 0.1 ? [0.9, -0.4 * (1 - yes)] : [-0.5, 0.6], brow: 0.9 * fright, worry: 0.5 * fright, mouth: 0.4 * fright, smile: 0.2 + 0.4 * calm, shut: yes > 0.6, blink: blinkAt(tt, 1), tilt: 0.1 * yes,
    reachL: fright > 0.3 ? [mx - 40, 600] : yes > 0.2 ? [mx - 6, 690] : a > 0.1 ? [mx - 12, 730] : undefined, reachR: fright > 0.3 ? [mx + 50, 590] : yes > 0.2 ? [mx + 8, 686] : a > 0.1 ? [mx + 12, 726] : undefined, bendL: -1, bendR: 1 });
  if (a > 0.45) angel(g, 1290, 920 - 60 * (1 - E.out3(seg(t, come, come + 1.4))), 1.08, t, { who: 'gabriel', look: [-0.9, 0.1], mouth: Math.max(speak(tt, l1) * (tt > l1.t + l1.d * 0.55 ? 1 : 0), speak(tt, l2)), smile: 0.6, blink: blinkAt(tt, 4), armL: tt > l2.t ? [2.5, 2.0] : [2.9, 3.6], armR: [1.2, 0.5], glow: 1 });
  g.save(); g.globalCompositeOperation = 'screen'; glow(g, 1290, 620, 1500, '#fff6d8', 0.95 * fl); g.restore();
  g.restore(); motes(g, t, Math.round(40 * a), 7, [900, 100, 1000, 800], '#fff2c0', 0.7);
}, DISS);

// ---------- Joseph the carpenter ----------
shot('joseph', CUE.joseph, CUE.herald, () => ({ back: P_shop() }), (g, local, t, S) => {
  const u = local / span('joseph'), tt = on2(t), l = LN('joseph'), see = seg(tt, l.t + l.d * 0.5, l.t + l.d * 0.62), work = 1 - see, mx = lerp(2060, 1520, E.out2(seg(tt, l.t - 0.6, l.t + l.d * 0.55))), wk = mx > 1525 ? walk(tt) : { stride: 0, bob: 0 };
  g.save(); cam(g, lerp(900, 1000, E.io2(u)), lerp(570, 550, u), lerp(1.16, 1.04, E.io2(u))); plateDraw(g, S.back);
  const px = 800 + 70 * Math.sin(tt * 3.2) * work + 30 * see;
  const J = who(g, 'joseph', 820, 1000, 1.06, { look: see > 0.5 ? [0.9, 0] : [0.2, 0.9], tilt: 0.1 * work, smile: 0.3 + 0.5 * see, blink: blinkAt(tt, 2), lean: 0.02 * work * Math.sin(tt * 3.2), reachR: see > 0.9 ? undefined : [px + 34, 742], armR: [0.3 + 0.2 * Math.sin(tt * 6), -0.9], reachL: [px - 34, 744], bendL: -1 });
  for (const x of [560, 1180]) slab(g, x - 18, 800, x + 18, 1016, '#a0723e', '#6e4822', { sw: 6, seed: x }); seam(g, [[560, 930], [1180, 930]], 12, css('#8a5e30'), 4, 0.9);
  slab(g, 500, 772, 1240, 812, '#b88a54', '#84582c', { sw: 9, seed: 7 }); slab(g, 540, 750, 1130, 774, '#e6c48e', '#b8935c', { sw: 5, seed: 12 });
  gcels(g, rough(rectP(px - 56, 722, px + 56, 752), 1, 3, 10), '#8a5e36', '#54361e', 1, 6); gcels(g, ring(px - 30, 718, 16, 10, 10), '#8a5e36', '#54361e', 1, 7);
  for (let i = 0; i < 5; i++) { const q = (t * 0.7 + hash(i, 3)) % 1; if (work > 0.5) ink(g, catmull([[px + 60 + q * 60, 746 + q * q * 240], [px + 72 + q * 60, 738 + q * q * 240], [px + 80 + q * 66, 750 + q * q * 240]], false, 4), 3.4, { col: css('#f0d8a4'), a: 1 - q, seed: i }); }
  const M = who(g, 'mary', mx, 1004, 1.0, Object.assign({ look: [-0.9, 0], smile: 0.7, blink: blinkAt(tt, 1), reachL: [mx - 30, 760], reachR: [mx + 30, 760], bendL: -1 }, wk));
  gcels(g, catmull([[mx - 56, 752 + (wk.bob || 0)], [mx + 56, 752 + (wk.bob || 0)], [mx + 42, 800 + (wk.bob || 0)], [mx - 42, 800 + (wk.bob || 0)]], true, 4), '#c8a05a', '#96702e', 1, 9); for (let i = 0; i < 3; i++) gcels(g, ring(mx - 26 + i * 26, 748 + (wk.bob || 0), 17, 12, 12), '#d9a45a', '#a8742e', 1, 10 + i);
  g.restore(); motes(g, t, 30, 5, [300, 150, 1300, 600], '#fff2d4', 0.4);
}, DISS);

// ---------- the emperor's order is read in the square ----------
shot('herald', CUE.herald, CUE.road, () => ({ back: P_naz() }), (g, local, t, S) => {
  const u = local / span('herald'), tt = on2(t), l = LN('herald'), rd = tt > l.t - 0.6, after = seg(tt, l.t + l.d * 0.9, l.t + l.d + 0.5);
  g.save(); cam(g, lerp(1010, 1080, E.io2(u)), 610, lerp(1.2, 1.26, u)); plateDraw(g, S.back);
  // the herald on a block, a standard beside him
  seam(g, [[1590, 908], [1588, 400]], 9, css('#6a4628'), 3); seam(g, [[1528, 432], [1650, 430]], 8, css('#6a4628'), 2);
  gcels(g, [[1536, 438], [1642, 438], [1644 + 5 * Math.sin(tt * 2), 566], [1534 + 5 * Math.sin(tt * 2 + 1), 566]], '#a8322a', '#741e18', 1, 4, { after: gg => { fillPts(gg, rectP(1520, 546, 1660, 560), css(GOLD)); fillPts(gg, ring(1589, 494, 22, 22, 14), css(GOLD)); } }); fillPts(g, ring(1589, 392, 13, 13, 12), css(GOLD));
  slab(g, 1340, 860, 1520, 914, '#d9c8ac', '#a8947a', { sw: 9, seed: 5, rough: 2 });
  const Hd = who(g, 'herald', 1430, 866, 0.9, { look: rd ? [-0.3, 0.7] : [-0.8, 0], mouth: speak(tt, l) * 0.9, smile: 0, brow: 0.2, blink: blinkAt(tt, 7), reachL: [1392, 640], reachR: [1468, 640], bendL: -1 });
  gcels(g, rough(rectP(1384, 610, 1476, 690), 1, 3, 10), '#f3ead0', '#cfc19c', 1, 8, { after: gg => { for (let i = 0; i < 5; i++) seam(gg, [[1394, 626 + i * 12], [1466, 626 + i * 12]], 1.6, css('#6a5a48'), i, 0.7); } }); for (const y of [606, 692]) gcels(g, capsule([1378, y], [1482, y], 12, 12), '#b8844a', '#845a26', 1, y);
  // the town listens
  const crowd = [['man2', 560, 936, 0.74, 3], ['woman2', 690, 950, 0.72, 4], ['man1', 1130, 930, 0.78, 5], ['woman1', 430, 960, 0.76, 6], ['child1', 1010, 968, 0.48, 8], ['man3', 300, 944, 0.74, 9]];
  for (const [w, x, y, s, k] of crowd) who(g, w, x, y, s, { look: [1, -0.2], smile: 0, worry: 0.3 * after + 0.2, blink: blinkAt(tt, k), tilt: 0.04 * Math.sin(tt * 0.8 + k) });
  who(g, 'joseph', 900, 990, 0.92, { look: after > 0.5 ? [-0.9, 0.2] : [1, -0.2], smile: 0.1, worry: 0.5, blink: blinkAt(tt, 2), reachR: after > 0.5 ? [846, 760] : undefined, armR: [1.4, 1.5] });
  who(g, 'mary', 770, 994, 0.88, { look: after > 0.5 ? [0.9, -0.2] : [1, -0.3], smile: 0.2 + 0.2 * after, worry: 0.3 * (1 - after), blink: blinkAt(tt, 1) });
  g.restore(); motes(g, t, 20, 9, [0, 300, 1920, 600], '#fff2d4', 0.3);
}, DISS);

// ---------- the long road to Bethlehem, at dusk ----------
shot('road', CUE.road, CUE.inn, () => ({ back: P_road() }), (g, local, t, S) => {
  const u = local / span('road'), tt = on2(t), x = lerp(360, 1120, u), wk = walk(tt, 1.5), s = 0.6, dy = roadY(x) + 44, jx = x + 250, jy = roadY(jx) + 48;
  g.save(); cam(g, lerp(820, 1080, u), lerp(600, 570, u), lerp(1.22, 1.12, u)); plateDraw(g, S.back);
  greatStar(g, 1640, 200, 13, t, 1);
  const up = -4 * Math.abs(Math.sin(tt * 5)) * s;
  who(g, 'mary', x - 4, dy - 236 * s + 122 * s * 0.92 + up, s * 0.92, { sit: 'chair', look: [0.6, -0.2], smile: 0.4, blink: blinkAt(tt, 1), armL: [1.5, 1.0], armR: [1.6, 2.0], fade: ['#a8607a', 0.12] });
  donkey(g, x, dy, s, tt, { walk: 1, blanket: '#b8473c', ear: Math.sin(tt * 1.3) > 0.9 ? 1 : 0, head: 6 * Math.sin(tt * 2.5), blink: blinkAt(tt, 8) });
  const J = who(g, 'joseph', jx, jy, s * 1.02, Object.assign({ look: [0.8, -0.1], smile: 0.3, blink: blinkAt(tt, 2), armR: [1.0, 0.2], armL: [2.0, 2.4], fade: ['#a8607a', 0.12] }, wk));
  staff(g, J.R, 250 * s, s); seam(g, catmull([J.L, [x + 170 * s + 40, dy - 200 * s], [x + 198 * s, dy - 250 * s]], false, 5), 2.4, css('#5a3a24'), 3);
  g.restore(); tint(g, '#f09a6a', 0.07); motes(g, t, 16, 4, [0, 400, 1920, 500], '#ffe2b0', 0.3);
}, DISS);

// ---------- Bethlehem: no room at the inn ----------
shot('inn', CUE.inn, CUE.stable, () => ({ back: P_beth() }), (g, local, t, S) => {
  const u = local / span('inn'), tt = on2(t), l = LN('inn'), no = seg(tt, l.t + l.d * 0.55, l.t + l.d * 0.66), pt = seg(tt, l.t + l.d + 0.2, l.t + l.d + 0.7), arrive = E.out2(seg(tt, CUE.inn, l.t + 0.8));
  g.save(); cam(g, lerp(880, 1040, E.io2(u)), lerp(600, 590, u), lerp(1.1, 1.2, E.io2(u))); plateDraw(g, S.back);
  // travellers everywhere
  const tr = [['man1', 180, 0.62, 1], ['woman2', 420, 0.6, -1], ['man3', 1560, 0.62, 1], ['woman1', 1760, 0.6, -1], ['man2', 1960, 0.62, -1]];
  for (const [w, x0, s, d] of tr) { const x = x0 + d * 46 * (t - CUE.inn); who(g, w, x, 878, s, Object.assign({ look: [d, 0], fade: NF(0.42), blink: blinkAt(tt, x0) }, walk(tt + x0, 1.5))); }
  for (const [w, x, k] of [['man2', 200, 3], ['woman1', 318, 4], ['child1', 262, 5]]) who(g, w, x, 1010 + (k === 5 ? 6 : 0), k === 5 ? 0.5 : 0.78, { sit: 'floor', look: [0.6, k === 5 ? 0 : 0.3], shut: k === 5, fade: NF(0.36), blink: blinkAt(tt, k), smile: 0.2 });
  gcels(g, ring(390, 1000, 40, 30, 14), '#6a5a7a', '#463c56', 1, 5);
  const I = who(g, 'innkeeper', 1290, 862, 0.9, { look: [-0.9, 0.1], tilt: no > 0 && pt <= 0 ? 0.1 * Math.sin(tt * 7) * (1 - seg(tt, l.t + l.d * 0.9, l.t + l.d)) : 0, worry: 0.6 * (1 - pt), smile: 0.1 + 0.3 * pt, brow: 0.3, blink: blinkAt(tt, 6),
    armL: pt > 0 ? [lerp(2.4, 3.3, pt), lerp(2.6, 3.4, pt)] : [2.4 + 0.3 * no, 2.9 + 0.5 * no], armR: [0.74 - 0.3 * no, 0.24 - 0.5 * no], fade: ['#ffb860', 0.08] });
  const jx = lerp(560, 930, arrive), wk = arrive < 1 ? walk(tt, 1.5) : { stride: 0, bob: 0 };
  donkey(g, jx - 420, 946, 0.72, tt, { walk: arrive < 1 ? 1 : 0, blanket: '#b8473c', head: 30 * seg(tt, l.t + 2, l.t + 3), blink: true });
  who(g, 'mary', jx - 190, 944, 0.9, Object.assign({ look: [0.8, 0], worry: 0.5 * no * (1 - pt), smile: 0.2 + 0.2 * pt, shut: no > 0.5 && pt < 0.5 && blinkAt(tt * 0.5, 3), blink: blinkAt(tt, 1), reachL: [jx - 200, 780], reachR: [jx - 176, 776], bendL: -1, fade: NF(0.14) }, wk));
  const J = who(g, 'joseph', jx, 940, 0.95, Object.assign({ look: pt > 0.5 ? [-0.9, 0] : [0.9, -0.1], worry: 0.7 * no * (1 - pt), smile: 0.1 + 0.4 * pt, brow: 0.3 * pt, blink: blinkAt(tt, 2), armR: arrive >= 1 && no < 0.5 ? [0.5, -0.3] : [1.2, 0.6], armL: [1.9, 2.3], fade: NF(0.12) }, wk));
  staff(g, J.L, 250 * 0.95, 0.95);
  g.restore(); tint(g, '#101a50', 0.06);
}, DISS);
