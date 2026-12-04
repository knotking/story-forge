// ================= shots 9 and 10 (the ideas on a long blackboard, then the night sky) =================
// ---------- 9. The ideas. One long pan along a blackboard; each idea is chalked on as it is spoken. ----------
shot('ideas', CUE.ideas, CUE.stars, () => {
  const r = RNG(99);
  const back = makePlate(-100, -60, 4700, 1200, 1.0, g => {
    paintRegion(g, rectP(-100, -60, 4600, 1140), '#cdbb98', r, { size: 54, dens: 1.1, a: 0.22, cols: ['#cdbb98', '#d8c8a6', '#bfab86'], ang: 1.3, angVar: 1.4, max: 5000 });
    paintRegion(g, rectP(-100, 960, 4600, 1140), '#6f5540', r, { size: 44, dens: 1.4, a: 0.3, cols: ['#6f5540', '#80644c', '#5c4434'], stretch: 4.5, angVar: 0.08 });
    paintRegion(g, rough(rectP(120, 150, 4380, 900), 2, 5, 30), '#2f4a40', r, { size: 60, dens: 1.5, a: 0.2, cols: ['#2f4a40', '#375448', '#28403a'], stretch: 3, angVar: 0.5, max: 6000 });
    for (let i = 0; i < 260; i++) bristle(g, 160 + r() * 4180, 180 + r() * 690, 80 + r() * 260, 14 + r() * 30, (r() - 0.5) * 0.5, '#d9e2da', 0.05 + 0.05 * r(), r, 6);      // old chalk, wiped
    for (const [a, b, c, d] of [[100, 130, 4400, 152], [100, 898, 4400, 926], [100, 130, 124, 926], [4376, 130, 4400, 926]]) slab(g, a, b, c, d, EI.wood, EI.woodSh, { sw: 6, seed: a + b });
    slab(g, 100, 926, 4400, 946, EI.woodLt, EI.woodSh, { sw: 4, seed: 7 });
    for (let i = 0; i < 9; i++) slab(g, 300 + i * 470 + r() * 100, 916, 340 + i * 470 + r() * 100, 926, '#f1eee2', '#c9c6ba', { sw: 2, lw: 1.2, seed: 20 + i, rough: 0.4 });
    paperOver(g, 4700, 1200, 0.3);
  });
  return { back };
}, (g, local, t, S) => {
  const tt = on2(t), s1 = CUE['ideas-say1'], s2 = CUE['ideas-say2'], s3 = CUE['ideas-say3'], s4 = CUE['ideas-say4'], Y = '#f3dc8a', R_ = '#f0a090', Bl = '#a9d0e6';
  const cx = kf(t, [[CUE.ideas, 880], [s2 - 0.9, 910, E.io2], [s2 + 0.7, 1880, E.io3], [s3 - 0.9, 1900], [s3 + 0.7, 2820, E.io3], [s4 - 0.9, 2840], [s4 + 0.7, 3590, E.io3], [CUE.stars, 3620]]);
  g.save(); cam(g, cx, 540, 1.0);
  plateDraw(g, S.back);
  // --- E = mc², written by hand ---
  const wr = seg(tt, s1 + 0.2, s1 + 2.4), wd = chalkText(g, 'E = mc²', 300, 590, 210, wr) || 0;
  chalk(g, [[300, 640], [600, 652], [1000, 640]], 7, seg(tt, s1 + 2.5, s1 + 2.9), EI.chalk, 3);
  const hxw = 300 + wd * wr, turn = seg(tt, s1 + 3.0, s1 + 3.3);
  const hr = turn > 0 ? { armR: kf(tt, [[s1 + 3.0, [0.2, -0.3]], [s1 + 3.35, [0.1, 0.0], E.out3]]), armL: [1.8, 1.6], look: [0.8, 0], smile: 1, brow: 0.5 }
    : { reachL: [Math.min(hxw + 20, 1120), 520 + 24 * Math.sin(tt * 9)], armR: [1.4, 1.5], look: [-0.9, -0.2], smile: 0.5 };
  if (cx < 2000) person(g, 1260, 1020, 1.2, Object.assign({ who: 'old', tilt: turn * 0.06, blink: blinkAt(tt, 9) }, hr));
  // --- light in packets -> the solar panel ---
  const p2 = tt - s2;
  chalk(g, ring(1470, 360, 70, 70, 40).concat([[1540, 360]]), 7, seg(p2, 0.1, 0.7), Y, 4);
  for (let k = 0; k < 9; k++) { const a = k * TAU / 9 + 0.2; chalk(g, [pol([1470, 360], a, 92), pol([1470, 360], a, 132 + 14 * (k % 2))], 6, seg(p2, 0.6 + k * 0.05, 0.9 + k * 0.05), Y, 10 + k); }
  const pan = [[1960, 700], [2300, 640], [2360, 760], [2020, 830], [1960, 700]];
  chalk(g, pan, 7, seg(p2, 1.2, 2.0), Bl, 6);
  for (let k = 1; k < 5; k++) chalk(g, [[lerp(1960, 2300, k / 5), lerp(700, 640, k / 5)], [lerp(2020, 2360, k / 5), lerp(830, 760, k / 5)]], 4, seg(p2, 1.9 + k * 0.06, 2.2 + k * 0.06), Bl, 20 + k);
  chalk(g, [[1990, 765], [2330, 700]], 4, seg(p2, 2.2, 2.5), Bl, 27);
  if (p2 > 1.0) for (let k = 0; k < 6; k++) {          // the packets: little wave trains sliding down the beam
    const u = ((p2 * 0.42 + k / 6) % 1), bx = lerp(1570, 2130, u), by = lerp(430, 700, u), pts = []; const dx = 0.9, dy = 0.43;
    for (let i = 0; i <= 12; i++) { const q = (i / 12 - 0.5) * 70, w = Math.sin(i / 12 * TAU * 2) * 13 * Math.sin(Math.PI * i / 12); pts.push([bx + dx * q - dy * w, by + dy * q + dx * w]); }
    chalk(g, pts, 6, 1, Y, 30 + k, 0.9 * Math.sin(Math.PI * u) * seg(p2, 1.0, 1.6));
  }
  chalk(g, catmull([[2360, 760], [2440, 770], [2460, 600], [2480, 470]], false, 6), 5, seg(p2, 2.6, 3.2), EI.chalk, 40);
  const lit = seg(p2, 3.3, 3.6);
  if (lit > 0) { g.fillStyle = css(Y, 0.35 * lit); g.beginPath(); g.arc(2480, 410, 56, 0, TAU); g.fill(); sparks(g, 2480, 410, 110, tt, 7, css(Y), 21, lit * 0.9); }
  chalk(g, ring(2480, 410, 56, 60, 36).concat([[2536, 410]]), 6, seg(p2, 3.0, 3.4), EI.chalk, 41);
  // --- atoms in step -> the laser ---
  const p3 = tt - s3;
  for (const mx of [2520 + 60, 3080]) chalk(g, [[mx, 330], [mx, 560]], 9, seg(p3, 0.1, 0.5), EI.chalk, mx);
  for (let k = 0; k < 6; k++) { const ax = 2640 + k * 76, sync = seg(p3, 1.2, 2.4), ph = lerp(k * 1.9, 0, sync), rr = 20 + 8 * Math.sin(tt * 7 + ph); chalk(g, ring(ax, 445, rr, rr, 22).concat([[ax + rr, 445]]), 5, seg(p3, 0.4 + k * 0.08, 0.8 + k * 0.08), mixc(EI.chalk, R_, sync), 50 + k); if (p3 > 0.8) { g.fillStyle = css(R_, 0.25 + 0.3 * sync); g.beginPath(); g.arc(ax, 445, 8, 0, TAU); g.fill(); } }
  const beam = seg(p3, 2.4, 2.9);
  if (beam > 0) { g.fillStyle = css('#ff8a78', 0.22 * beam); g.fillRect(3080, 445 - 22, 660 * beam, 44); chalk(g, [[3080, 445], [3080 + 660 * beam, 445]], 11, 1, '#ffb0a0', 60, 0.95); chalk(g, [[3080, 445], [3080 + 660 * beam, 445]], 4, 1, '#fff4ee', 61, 0.95); }
  chalkText(g, 'atoms in step', 2640, 660, 64, seg(p3, 1.4, 2.4));
  // --- gravity bends time -> satellites ---
  const p4 = tt - s4, ec = [3760, 1560], er = 800;
  const arc = []; for (let i = 0; i <= 40; i++) { const a = -Math.PI / 2 + (i / 40 - 0.5) * 1.1; arc.push(pol(ec, a, er)); }
  chalk(g, arc, 8, seg(p4, 0.1, 0.9), Bl, 70);
  for (let k = 0; k < 4; k++) { const pts = []; for (let i = 0; i <= 30; i++) { const x = 3340 + i * 28, d = Math.abs(x - 3760) / 420; pts.push([x, 300 + k * 86 + (60 + k * 30) * Math.exp(-d * d * 2)]); } chalk(g, pts, 4, seg(p4, 0.8 + k * 0.15, 1.6 + k * 0.15), EI.chalk, 72 + k, 0.6); }
  const sa = -Math.PI / 2 - 0.34 + 0.7 * seg(p4, 1.6, 6.5), sp = pol(ec, sa, er + 330), st = seg(p4, 1.5, 1.9);
  if (st > 0) { const T = p => xf(p, mat(sp[0], sp[1], sa + Math.PI / 2)); chalk(g, T(rectP(-22, -16, 22, 16).concat([[-22, -16]])), 6, st, EI.chalk, 80); for (const k of [-1, 1]) chalk(g, T([[k * 22, 0], [k * 40, 0], [k * 40, -14], [k * 86, -14], [k * 86, 14], [k * 40, 14], [k * 40, 0]]), 5, st, Bl, 81 + k);
    for (let i = 0; i < 3; i++) { const u = ((p4 * 0.8 + i / 3) % 1); chalk(g, [pol(sp, sa + Math.PI + 0.25 * (i - 1) * 0.3, 60 + u * 200), pol(sp, sa + Math.PI + 0.25 * (i - 1) * 0.3, 90 + u * 200)], 5, 1, Y, 85 + i, st * (1 - u)); } }
  for (const [qx, qy, rate, pr] of [[3540, 660, 1.0, seg(p4, 2.2, 2.7)], [4080, 250, 1.35, seg(p4, 2.6, 3.1)]]) { chalk(g, ring(qx, qy, 54, 54, 32).concat([[qx + 54, qy]]), 6, pr, EI.chalk, qx); if (pr >= 1) { chalk(g, [[qx, qy], pol([qx, qy], -Math.PI / 2 + tt * rate * 1.6, 40)], 5, 1, Y, 3); chalk(g, [[qx, qy], pol([qx, qy], -Math.PI / 2 + tt * rate * 0.13, 26)], 6, 1, EI.chalk, 4); } }
  g.restore();
  motes(g, t, 22, 8, [0, 150, 1920, 700], '#fff6e2', 0.22);
}, { in: { type: 'dissolve', dur: 0.7 } });

// ---------- 10. The night sky. The old man on a hill, small under everything he worked out. ----------
shot('stars', CUE.stars, DUR, () => {
  const r = RNG(1010), hillY = x => 880 - 90 * Math.exp(-Math.pow((x - 620) / 520, 2)) + 0.00003 * Math.pow(x - 900, 2);
  const back = makePlate(-60, -460, 2040, 1640, 1.2, g => {
    g.save(); g.translate(-60, -460); paintSky(g, 2040, 1400, [[0, '#0f1a38'], [500, '#1c2f5a'], [1000, '#35508a'], [1300, '#6a7fae'], [1400, '#9a9cc0']], r, { n: 2200, var: 7 }); g.restore();
    for (let i = 0; i < 520; i++) { const u = r(), x = -60 + r() * 2040, y = -460 + r() * 1300 + (r() - 0.5) * 40; dab(g, lerp(-200, 2100, u) + gauss(r) * 120, lerp(700, -420, u) + gauss(r) * 110, 40 + r() * 120, 10 + r() * 26, -0.5, jit('#8fa2d6', r, 20), 0.05 + 0.06 * r(), r); }     // the Milky Way, as a wash
    for (let i = 0; i < 700; i++) { const x = -60 + r() * 2040, y = -460 + Math.pow(r(), 1.2) * 1300, s = r() < 0.06 ? 3.2 + r() * 2 : 0.8 + r() * 1.6; g.fillStyle = css(r() < 0.3 ? '#ffe9c4' : '#f4f6ff', 0.5 + 0.5 * r()); g.beginPath(); g.ellipse(x, y, s, s * (0.8 + 0.3 * r()), r() * 3, 0, TAU); g.fill(); }
    const far = [[-60, 1180]]; for (let x = -60; x <= 1980; x += 20) far.push([x, 840 - 30 * Math.max(0, Math.sin(x / 300 + 1)) * (0.6 + 0.4 * fbm(x / 140, 2, 5, 2))]); far.push([1980, 1180]);
    paintRegion(g, far, '#2c3f6a', r, { size: 14, dens: 2, stretch: 3, a: 0.3, cols: ['#2c3f6a', '#35487a', '#26365c'] });
    const hill = [[-60, 1180]]; for (let x = -60; x <= 1980; x += 16) hill.push([x, hillY(x)]); hill.push([1980, 1180]);
    paintRegion(g, hill, '#1f3340', r, { size: 16, dens: 2.2, stretch: 2.4, a: 0.3, colAt: (x, y, rr) => jit(stopsAt([[800, '#2c4a52'], [960, '#1f3340'], [1100, '#16262f']], y), rr, 10) });
    blades(g, -60, 1980, hillY, 800, r, ['#2c4a52', '#3a5a5c', '#1f3340'], 18, { depth: 240, a: 0.7 });
    tree(g, 1380, hillY(1380) + 8, 330, 28, ['#101f2a', '#1a2f3a', '#24424c', '#3a5f68'], r, { crownR: 140, lumps: 8, bark: '#22262e', barkDk: '#12141a', barkLt: '#3a4450' });
    paperOver(g, 2040, 1640, 0.3);
  });
  return { back, hillY, tw: Array.from({ length: 26 }, (_, i) => [hash(i, 1) * 1900, -380 + hash(i, 2) * 1000, 2 + hash(i, 3) * 2.5, hash(i, 4) * 6]) };
}, (g, local, t, S) => {
  const tt = on2(t), D = DUR - CUE.stars, u = local / D, NIGHT = { lx: 0.5, ly: -0.85 };
  g.save(); cam(g, 960, lerp(600, 250, E.io3(seg(local, 1.5, D - 1))), lerp(1.12, 1.0, E.io2(u)));       // from the man, up into the sky
  plateDraw(g, S.back);
  for (const [x, y, s, ph] of S.tw) { const k = 0.5 + 0.5 * Math.sin(t * 1.3 + ph); g.fillStyle = css('#ffffff', 0.25 + 0.6 * k); g.beginPath(); g.arc(x, y, s * (0.7 + 0.5 * k), 0, TAU); g.fill(); ink(g, [[x - s * 5 * k, y], [x + s * 5 * k, y]], 1.6, { col: css('#ffffff'), a: 0.5 * k }); ink(g, [[x, y - s * 5 * k], [x, y + s * 5 * k]], 1.6, { col: css('#ffffff'), a: 0.5 * k }); }
  const sh = seg(t, CUE.stars + 3.2, CUE.stars + 4.1); if (sh > 0 && sh < 1) { const a = [1500 - 620 * sh, 40 + 240 * sh]; ink(g, [[a[0] + 200 * (1 - sh * 0.5), a[1] - 78 * (1 - sh * 0.5)], [a[0] + 80, a[1] - 31], a], 6, { col: css('#fff6e2'), t0: 0.9, t1: 0.02, min: 0.05, a: Math.sin(Math.PI * sh) }); }
  // he looks up; a breath of wind; hands behind his back
  const gx = 620, gy = S.hillY(620) + 26, lookUp = E.out3(seg(tt, CUE.stars + 0.8, CUE.stars + 1.4));
  g.fillStyle = css('#0c1620', 0.4); g.beginPath(); g.ellipse(gx + 30, gy + 2, 90, 12, 0, 0, TAU); g.fill();
  person(g, gx, gy, 0.7, { who: 'old', L: NIGHT, col: { coat: '#5a5a72', coatSh: '#3a3a52', trousers: '#3a3c50', trSh: '#26283a', skin: '#c9b0a8', skinSh: '#9a8088', hair: '#dfe2ee', hairSh: '#9aa0bc', shirt: '#c9cce0', tie: '#5a5a72' },
    armL: [1.3, 0.9], armR: [1.85, 2.25], tilt: 0.02 + 0.16 * lookUp + 0.01 * Math.sin(tt * 1.1), lean: 0.01 * Math.sin(tt * 0.9), look: [0.5, -lookUp], smile: 0.4 + 0.5 * seg(tt, CUE.stars + 3.4, CUE.stars + 4.2), brow: 0.5 * lookUp, blink: blinkAt(tt, 10) });
  g.restore();
}, { in: { type: 'dip', dur: 1.2, color: '#0b1226' } });
