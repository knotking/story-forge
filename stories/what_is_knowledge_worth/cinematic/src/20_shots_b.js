// ================= Shots 7 to 12: the lantern that more people switch on, old theories, the city, the axiom, the theorem, the limits =================
// the first part (0..u of its length) of a polyline
function partial(pts, u) {
  if (u >= 1) return pts.slice(); const L = [0]; for (let i = 1; i < pts.length; i++) L.push(L[i - 1] + Math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1]));
  const want = L[L.length - 1] * clamp(u), o = [pts[0]];
  for (let i = 1; i < pts.length; i++) { if (L[i] <= want) o.push(pts[i]); else { const k = (want - L[i - 1]) / (L[i] - L[i - 1] || 1); o.push([lerp(pts[i - 1][0], pts[i][0], k), lerp(pts[i - 1][1], pts[i][1], k)]); break; } }
  return o;
}
// someone carrying a small lantern in the hand nearer to cx; returns where the lantern's light is
function carrier(g, tt, who, x0, x1, t0, t1, y, s, cx, lit, o = {}) {
  const h = walker(g, tt, who, x0, x1, t0, t1, y, s, Object.assign({ smile: 0.3 + 0.6 * lit, brow: 0.4 * lit, look: [x1 < cx ? 0.8 : -0.8, -0.2 * lit] }, o));
  const hd = Math.abs(h.L[0] - cx) < Math.abs(h.R[0] - cx) ? h.L : h.R, ls = 0.4 * s / 0.8;
  lantern(g, hd[0], hd[1] + 160 * ls, ls, lit * (0.85 + 0.1 * Math.sin(tt * 5 + x1)), { seed: x1 | 0 });
  return { p: [hd[0], hd[1] + 94 * ls], arrived: h.arrived, x: h.x };
}

// ---------- 7. Knowledge is the opposite. One lantern; each person who comes lights their own from it, and it only grows brighter. ----------
const LCAST = [['seeker', -160, 560], ['author', -330, 330], ['reviewer', 2080, 1360], ['editor', 2260, 1590]];
shot('lantern', CUE.lantern, CUE.old, () => {
  const back = roomPlate(707, { wall: '#5f6f8a', wallCols: ['#5f6f8a', '#6d7d98', '#51607a'], wains: '#4a4a5c', floor: '#4a4250', floorCols: ['#4a4250', '#5a5060', '#3c3542'], floorY: 830,
    win: { x: 180, y: 130, w: 300, h: 360, sky: [[0, '#1c2f5a'], [240, '#35508a'], [360, '#6a7fae']], frame: '#b9b4a6' },
    extra: (g, r) => { shelf(g, r, 1380, 330, 420, BOOKS, 12); slab(g, 890, 700, 1030, 850, '#a9a6a0', '#77746f', { sw: 12, seed: 5 }); slab(g, 870, 690, 1050, 712, '#b9b6b0', '#87847f', { sw: 6, seed: 6 }); } });
  return { back };
}, (g, local, t, S) => {
  const tt = on2(t), D = CUE.old - CUE.lantern, A = [said('lantern', 1, 0.75), said('lantern', 2, 0.2), said('lantern', 2, 0.75), said('lantern', 3, 0.1)], grow = CUE['lantern-s3'];
  g.save(); cam(g, 960, lerp(560, 520, E.io2(local / D)), lerp(1.08, 1.0, E.io2(local / D)));
  plateDraw(g, S.back);
  const lit = A.map(a => E.out3(seg(tt, a, a + 0.4))), total = lit.reduce((p, c) => p + c, 0), glow = 0.3 + 0.17 * total + 0.03 * Math.sin(tt * 5), top = [960, 690 - 96 * 1.5];
  // new connections found by each person, above their heads
  const NN = [[330, 330], [560, 250], [770, 170], [1150, 170], [1360, 250], [1590, 330], [450, 150], [1480, 150], [960, 120]];
  NN.forEach((n, i) => { const w = grow + 0.5 + i * 0.5; link(g, i < 6 ? top : NN[[1, 4, 2][i - 6]], n, 4, seg(tt, w, w + 0.6), KW.chalkGold, 0.8, 50 + i); if (i > 0 && i < 6) link(g, NN[i - 1], n, 3.4, seg(tt, w + 0.3, w + 0.9), '#fff0b8', 0.7, 60 + i); starNode(g, n[0], n[1], 15 * pop(tt, w + 0.5), 1); });
  const P_ = LCAST.map(([who, x0, x1], i) => carrier(g, tt, who, x0, x1, A[i] - 2.6, A[i] - 0.1, 852, 0.84, 960, lit[i]));
  P_.forEach((c, i) => { if (lit[i] > 0) link(g, top, c.p, 4.5, lit[i], KW.chalkGold, 0.85, 40 + i); });
  lantern(g, 960, 690, 1.5, clamp(glow));
  A.forEach((a, i) => { if (tt >= a && tt < a + 0.5) sparks(g, P_[i].p[0], P_[i].p[1], 46, tt, 6, css(KW.glow), 3 + i, 1 - seg(tt, a + 0.3, a + 0.5)); });
  g.restore();
  topNote(g, '“if more people know about it, the more switched on it will be.”', 'p. 15', fadeIO(t, CUE['lantern-s2'] - 0.1, grow + 0.3), { y: 96 });
}, { in: { type: 'dissolve', dur: 0.7 } });

// ---------- 8. Old theories. Newton's laws are not rubbed out; each newer theory is a wider ring around them. ----------
shot('old', CUE.old, CUE.city, () => ({ back: boardPlate(808, { col: '#2a3d4a', wall: '#c4b59a' }) }), (g, local, t, S) => {
  const tt = on2(t), D = CUE.city - CUE.old, a0 = CUE.old + 0.5, b0 = said('old', 2, 0.02), c0 = said('old', 2, 0.5), q0 = said('old', 2, 0.42);
  g.save(); cam(g, lerp(930, 960, E.io2(local / D)), 540, lerp(1.05, 1.0, E.io2(local / D)));
  plateDraw(g, S.back);
  chalkRing(g, 560, 710, 150, 6, seg(tt, a0, a0 + 0.8), EI.chalk, 5); chalkWord(g, 'Newton’s laws', 560, 702, 40, seg(tt, a0 + 0.5, a0 + 1.1), EI.chalk, 'center');
  chalkWord(g, 'lower speeds,', 560, 744, 22, seg(tt, a0 + 1.0, a0 + 1.5), KW.chalkBlue, 'center'); chalkWord(g, 'low gravitational fields', 560, 774, 22, seg(tt, a0 + 1.3, a0 + 1.9), KW.chalkBlue, 'center');
  chalkRing(g, 560, 628, 240, 7, seg(tt, b0, b0 + 1.0), KW.chalkRed, 6); chalkWord(g, 'special relativity', 560, 468, 38, seg(tt, b0 + 0.6, b0 + 1.2), KW.chalkRed, 'center'); chalkWord(g, 'adds high speeds', 560, 508, 27, seg(tt, b0 + 1.0, b0 + 1.5), KW.chalkRed, 'center');
  chalkRing(g, 560, 496, 372, 8, seg(tt, c0, c0 + 1.1), KW.chalkGold, 7); chalkWord(g, 'general relativity', 560, 212, 40, seg(tt, c0 + 0.7, c0 + 1.3), KW.chalkGold, 'center'); chalkWord(g, 'adds high gravitational fields', 560, 254, 27, seg(tt, c0 + 1.1, c0 + 1.7), KW.chalkGold, 'center');
  chalkWord(g, '“expand the range', 1010, 330, 50, seg(tt, q0, q0 + 0.7)); chalkWord(g, 'of physical conditions”', 1010, 392, 50, seg(tt, q0 + 0.6, q0 + 1.4)); chalkWord(g, 'p. 18', 1010, 436, 28, seg(tt, q0 + 1.3, q0 + 1.7), KW.chalkBlue);
  for (let i = 0; i < 3; i++) chalkArrow(g, pol([560, 628], -0.5 + i * 0.5 - 1.2, 250), pol([560, 628], -0.5 + i * 0.5 - 1.2, 330), 5, seg(tt, c0 + 0.2 + i * 0.15, c0 + 0.7 + i * 0.15), KW.chalkGold);
  const no = E.out3(seg(tt, said('old', 1, 0.72), said('old', 1, 0.72) + 0.3)), pt = E.out3(seg(tt, b0, b0 + 0.5));
  person(g, 1600, 1330, 1.5, { who: 'seeker', reachL: pt > 0 ? [lerp(1440, 1400, pt), lerp(860, 720, pt)] : null, tilt: -0.05 + 0.07 * Math.sin(tt * 9) * no * (1 - seg(tt, said('old', 1, 0.72) + 0.3, said('old', 1, 1.2))), look: [-0.9, -0.1], brow: 0.3, smile: 0.5, blink: blinkAt(tt, 8) });
  g.restore();
}, { in: { type: 'dissolve', dur: 0.7 } });

// ---------- 9. The city. The paper's example: the worse routes between two landmarks show which way not to go. ----------
const VX = [250, 470, 700, 930, 1160, 1390, 1620], HY = [260, 430, 600, 770];
const ROUTE1 = [[250, 770], [930, 770], [972, 770]], ROUTE2 = [[250, 770], [250, 260], [930, 260], [972, 260]], ROUTE3 = [[250, 770], [470, 770], [470, 430], [1390, 430], [1390, 260], [1620, 260]];
shot('city', CUE.city, CUE.axiom, () => {
  const r = RNG(909), roofs = ['#c98a6a', '#b9785a', '#9aa6a8', '#d9c9a0', '#a9b98a', '#c9a27a', '#8a9aa8'];
  const back = makePlate(-80, -60, 2080, 1200, 1.2, g => {
    paintRegion(g, rectP(-80, -60, 2000, 1140), '#e3d2a8', r, { size: 60, dens: 1.2, a: 0.22, cols: ['#e3d2a8', '#eddcb4', '#d4c296'], ang: 0.4, angVar: 1.4 });
    const xs = [30].concat(VX, [1850, 2010]), ys = [150].concat(HY, [940, 1150]);
    for (let i = 0; i < xs.length - 1; i++) for (let j = 0; j < ys.length - 1; j++) {
      if (xs[i] === 930) continue; const x0 = xs[i] + 17, x1 = xs[i + 1] - 17, y0 = ys[j] + 17, y1 = ys[j + 1] - 17, park = hash(i * 7 + j, 3) < 0.14;
      const n = park ? 1 : 1 + Math.floor(r() * 3); let px = x0;
      for (let k = 0; k < n; k++) { const w = (x1 - x0) / n, bx1 = px + w - (k < n - 1 ? 6 : 0), c = park ? '#a9c08a' : roofs[Math.floor(r() * roofs.length)], blk = rough(rectP(px, y0, bx1, y1), 1.6, i * 31 + j * 7 + k, 14);
        paintRegion(g, blk, c, r, { size: 16, dens: 1.6, a: 0.3, cols: [c, mixv(c, '#ffffff', 0.14), mixv(c, '#3a2a20', 0.14)] });
        if (park) for (let q = 0; q < 5; q++) clump(g, lerp(px + 26, bx1 - 26, r()), lerp(y0 + 26, y1 - 26, r()), 14 + r() * 10, kk => ['#4a7a40', '#5f8f46', '#7fa85a', '#a9c87a'][kk], r);
        else { seam(g, [[px + 8, (y0 + y1) / 2 + (r() - 0.5) * 20], [bx1 - 8, (y0 + y1) / 2 + (r() - 0.5) * 20]], 1.8, css(mixv(c, '#3a2a20', 0.45)), k, 0.7); if (r() < 0.6) seam(g, [[(px + bx1) / 2, y0 + 8], [(px + bx1) / 2 + (r() - 0.5) * 10, y1 - 8]], 1.4, css(mixv(c, '#3a2a20', 0.4)), k + 3, 0.6); }
        inkLoop(g, blk, 2, { col: css('#5a4630'), a: 0.55, seed: i + j + k }); px += w; }
    }
    const riv = []; for (let y = -60; y <= 1140; y += 30) riv.push([985 + 14 * Math.sin(y / 140), y]); for (let y = 1140; y >= -60; y -= 30) riv.push([1105 + 16 * Math.sin(y / 120 + 1), y]);
    paintRegion(g, riv, '#7fa8c0', r, { size: 22, dens: 2, stretch: 3, a: 0.3, ang: 1.57, angVar: 0.2, cols: ['#7fa8c0', '#93b9cc', '#6b96b0'] }); inkLoop(g, riv, 2.4, { col: css('#4a6a80'), a: 0.6 });
    slab(g, 940, 414, 1150, 446, '#cbbf9e', '#9a8f74', { sw: 5, seed: 9 }); for (const x of [990, 1045, 1100]) seam(g, [[x, 446], [x, 462]], 5, css('#8a7f64'), x, 0.9);
    paperOver(g, 2080, 1200, 0.34);
  });
  return { back };
}, (g, local, t, S) => {
  const tt = on2(t), D = CUE.axiom - CUE.city, r1 = CUE.city + 0.5, r2 = said('city', 1, 0.85), r3 = said('city', 2, 0.3), INK = '#3a2a20';
  g.save(); cam(g, lerp(900, 960, E.io2(local / D)), lerp(560, 540, E.io2(local / D)), lerp(1.1, 1.0, E.io2(local / D)));
  plateDraw(g, S.back);
  const dashed = (pts, u, a) => { const d = densify(partial(pts, u), false, 13); for (let i = 0; i + 1 < d.length; i += 2) ink(g, [d[i], d[i + 1]], 7, { col: css(KW.red), t0: 0, t1: 0, min: 0.9, a, seed: i }); };
  const cross = (x, y, k) => { if (k <= 0) return; for (const s of [-1, 1]) ink(g, [[x - 22 * k, y - 22 * k * s], [x + 22 * k, y + 22 * k * s]], 9, { col: css(KW.red), t0: 0.1, t1: 0.1, min: 0.6, seed: s + 2 }); };
  const u1 = seg(tt, r1, r1 + 1.5), u2 = seg(tt, r2, r2 + 1.7), u3 = E.io2(seg(tt, r3, said('city', 2, 1.0)));
  dashed(ROUTE1, u1, lerp(0.95, 0.5, seg(tt, r3, r3 + 0.5))); cross(ROUTE1[2][0], ROUTE1[2][1], pop(tt, r1 + 1.5, 0.25));
  dashed(ROUTE2, u2, lerp(0.95, 0.5, seg(tt, r3, r3 + 0.5))); cross(ROUTE2[3][0], ROUTE2[3][1], pop(tt, r2 + 1.7, 0.25));
  if (u3 > 0) { const p = densify(partial(ROUTE3, u3), false, 12); ink(g, p, 15, { col: css('#fff6d2'), t0: 0.01, t1: 0.01, min: 0.9, a: 0.9, seed: 5 }); ink(g, p, 9, { col: css(KW.gold), t0: 0.01, t1: 0.01, min: 0.9, seed: 6 }); }
  // the two landmarks: a clock tower and a domed hall
  const C = (pts, base, sh, seed, ex) => cels(g, pts, Object.assign({ base, sh, sw: 7, L: LIGHT, line: css(INK), lw: 2.6, seed }, ex));
  C(rectP(214, 640, 286, 790), '#d9c9a0', '#a8966c', 2); C([[204, 644], [250, 560], [296, 644]], '#8a4a3a', '#5f3026', 3); C(ring(250, 690, 22, 22, 18), '#f3ecd8', '#cfc6b0', 4); seam(g, [[250, 690], [250, 674]], 3, css(INK)); seam(g, [[250, 690], [262, 696]], 3, css(INK));
  C(rectP(1540, 210, 1700, 290), '#e6dcc4', '#b9ad8c', 5, { after: gg => { for (let i = 0; i < 5; i++) fillPts(gg, rectP(1556 + i * 32, 226, 1568 + i * 32, 290), css('#b9ad8c')); } }); C(catmull([[1560, 212], [1576, 160], [1620, 136], [1664, 160], [1680, 212]], true, 5), '#7fa8a0', '#557f78', 6); C(rectP(1614, 112, 1626, 140), '#c9a24c', '#94702c', 7);
  // the walker's marker at the head of whichever route is being tried
  const head = u3 > 0 ? partial(ROUTE3, u3) : u2 > 0 && tt < r2 + 2.2 ? partial(ROUTE2, u2) : tt < r1 + 2.0 ? partial(ROUTE1, u1) : [[250, 770]], hp_ = head[head.length - 1];
  halo(g, hp_[0], hp_[1], 46, 0.8, u3 > 0 ? KW.glow : '#ffffff', 4); cels(g, ring(hp_[0], hp_[1], 13, 13, 14), { base: u3 > 0 ? KW.gold : '#f3ecdc', sh: KW.goldSh, sw: 3, L: LIGHT, line: css(INK), lw: 2.4, seed: 8 });
  if (u3 >= 1) sparks(g, 1620, 180, 80, tt, 7, css(KW.gold), 5, 1);
  g.restore();
  topNote(g, '“older worse paths that tell us which routes not to take”', 'the paper’s example of two landmarks in a city, p. 20', fadeIO(t, CUE.city + 0.4, CUE.axiom - 0.2), { y: 88, size: 40 });
}, { in: { type: 'dissolve', dur: 0.7 } });

// ---------- 10. The axiom. Two curves from the same starting value: money's worth shrinks with time, knowledge's never does. ----------
shot('axiom', CUE.axiom, CUE.theorem, () => ({ back: boardPlate(1010, { col: '#2c4638' }) }), (g, local, t, S) => {
  const tt = on2(t), D = CUE.theorem - CUE.axiom, w1 = said('axiom', 1, 0.42), w2 = CUE['axiom-s2'], m0 = said('axiom', 3, 0.05), k0 = said('axiom', 3, 0.48), ax = said('axiom', 2, 0.6);
  g.save(); cam(g, lerp(950, 930, E.io2(local / D)), 540, lerp(1.0, 1.04, E.io2(local / D)));
  plateDraw(g, S.back);
  chalkWord(g, 'Axiom 1  (p. 20)', 170, 150, 36, seg(tt, CUE.axiom + 0.4, CUE.axiom + 1.0), KW.chalkBlue);
  chalkWord(g, '“Knowledge never decreases in value.', 170, 226, 62, seg(tt, w1, said('axiom', 1, 1.0)), KW.chalkGold);
  chalkWord(g, 'If it decreases in value, it was never knowledge to begin with.”', 170, 288, 40, seg(tt, w2, said('axiom', 2, 1.0)));
  chalkArrow(g, [270, 850], [270, 350], 5, seg(tt, ax, ax + 0.6)); chalkArrow(g, [270, 850], [1290, 850], 5, seg(tt, ax + 0.3, ax + 1.0)); chalkWord(g, 'time', 1300, 826, 34, seg(tt, ax + 0.9, ax + 1.2), EI.chalk, 'right');
  chalkWord(g, 'value', 290, 384, 34, seg(tt, ax + 0.5, ax + 0.9));
  const base = []; for (let x = 270; x <= 1240; x += 24) base.push([x, 620]); for (let i = 0; i + 1 < base.length; i += 2) chalk(g, [base[i], base[i + 1]], 3, seg(tt, ax + 0.8 + i * 0.01, ax + 1.0 + i * 0.01), EI.chalk, i, 0.5);
  const mon = [], kno = []; for (let i = 0; i <= 50; i++) { const u = i / 50; mon.push([270 + 970 * u, 620 + 190 * (1 - Math.exp(-2.4 * u))]); kno.push([270 + 970 * u, 620 - 235 * (Math.exp(1.7 * u) - 1) / (Math.exp(1.7) - 1)]); }
  chalk(g, mon, 7, seg(tt, m0, m0 + 1.2), EI.chalk, 21); chalkWord(g, 'money: a discount', 860, 742, 34, seg(tt, m0 + 0.9, m0 + 1.5));
  chalk(g, kno, 8, seg(tt, k0, k0 + 1.2), KW.chalkGold, 22); chalkWord(g, 'knowledge: a weight of one or more', 420, 470, 36, seg(tt, k0 + 0.9, k0 + 1.7), KW.chalkGold);
  chalkWord(g, 'h(k, n) = (1 + k)', 420, 532, 40, seg(tt, k0 + 1.5, k0 + 2.1), KW.chalkGold); const fw = chalkW(g, 'h(k, n) = (1 + k)', 40); chalkWord(g, 'n', 424 + fw, 512, 26, seg(tt, k0 + 2.0, k0 + 2.2), KW.chalkGold); chalkWord(g, '≥ 1', 452 + fw, 532, 40, seg(tt, k0 + 2.1, k0 + 2.4), KW.chalkGold);
  const pt = E.out3(seg(tt, k0, k0 + 0.5));
  person(g, 1610, 1330, 1.5, { who: 'clerk', reachL: [lerp(1450, 1410, pt), lerp(880, 700, pt)], tilt: -0.05, look: [-1, lerp(0.2, -0.4, pt)], brow: 0.3 + 0.5 * pt, smile: 0.4 + 0.3 * pt, blink: blinkAt(tt, 10) });
  g.restore();
}, { in: { type: 'dissolve', dur: 0.7 } });

// ---------- 11. The theorem. The time between now and a future discovery is cut finer and finer; the value climbs off the board. ----------
shot('theorem', CUE.theorem, CUE.limits, () => ({ back: boardPlate(1111, { col: '#1f2c48', wall: '#b9ad9c' }) }), (g, local, t, S) => {
  const tt = on2(t), D = CUE.limits - CUE.theorem, c0 = said('theorem', 1, 0.3), d0 = CUE['theorem-s2'], d1 = said('theorem', 3, 0.55), th = said('theorem', 4, 0.12);
  g.save(); cam(g, 960, lerp(560, 530, E.io2(local / D)), lerp(1.04, 1.0, E.io2(local / D)));
  plateDraw(g, S.back);
  chalkWord(g, 'Theorem 1  (pp. 25, 32 to 34)', 170, 150, 36, seg(tt, CUE.theorem + 0.4, CUE.theorem + 1.2), KW.chalkBlue);
  chalkArrow(g, [200, 770], [1560, 770], 6, seg(tt, CUE.theorem + 0.5, CUE.theorem + 1.4));
  chalkWord(g, 'now', 260, 832, 44, seg(tt, CUE.theorem + 0.9, CUE.theorem + 1.3), EI.chalk, 'center'); chalkWord(g, 'the future', 1440, 832, 44, seg(tt, CUE.theorem + 1.1, CUE.theorem + 1.6), EI.chalk, 'center');
  for (const x of [260, 1440]) chalk(g, [[x, 746], [x, 794]], 6, seg(tt, CUE.theorem + 0.8, CUE.theorem + 1.1));
  // the knowledge in between, link by link
  const mid = [0, 1, 2, 3, 4, 5].map(i => [260 + (i + 1) * 1180 / 7, 660 - 50 * Math.sin((i + 1) * 1.9)]), chain = [[260, 690]].concat(mid, [[1440, 610]]);
  for (let i = 0; i < chain.length - 1; i++) link(g, chain[i], chain[i + 1], 4.5, seg(tt, c0 + i * 0.4, c0 + i * 0.4 + 0.45), KW.chalkGold, 0.85, 70 + i);
  mid.forEach((m, i) => starNode(g, m[0], m[1], 13 * pop(tt, c0 + i * 0.4 + 0.3), 1));
  starNode(g, 260, 690, 15 * pop(tt, CUE.theorem + 1.0), 1); starNode(g, 1440, 610, 26 * pop(tt, CUE.theorem + 1.6) * (1 + 0.08 * Math.sin(tt * 4)), 1, '#ffe9a8');
  // more and more intervals
  const lv = kf(tt, [[d0, 0], [d0 + 0.5, 1], [d1, 6.99]], x => x), L = Math.floor(lv), n = Math.pow(2, L);
  if (tt >= d0 + 0.3) { for (let i = 1; i < n; i++) { const x = 260 + 1180 * i / n; chalk(g, [[x, 770 - 20 + L * 1.5], [x, 770 + 20 - L * 1.5]], Math.max(2, 5 - L * 0.5), 1, KW.chalkBlue, i); }
    const wd = chalkWord(g, 'intervals:  n = ' + (tt < d1 ? n : ''), 170, 212, 40, 1, KW.chalkBlue); if (tt >= d1) infinity(g, 170 + wd + 40, 200, 30, 5, seg(tt, d1, d1 + 0.4), KW.chalkBlue); }
  // the value, growing with each cut, until it leaves the board
  const top = tt >= d0 + 0.3 ? Math.max(70, 770 - 46 * Math.pow(1.62, lv)) : 770;
  if (top < 766) { g.save(); g.beginPath(); g.rect(1640, top, 100, 770 - top); g.clip(); for (let i = 0; i < 40; i++) bristle(g, 1650 + hash(i, 1) * 80, 770 - hash(i, 2) * (770 - top), 60 + hash(i, 3) * 60, 16, 1.57 + (hash(i, 4) - 0.5) * 0.2, KW.chalkGold, 0.5, RNG(i + 1), 6); g.restore();
    chalk(g, [[1640, 770], [1640, top], [1740, top], [1740, 770]], 5, 1, KW.chalkGold, 31); if (top <= 72) chalkArrow(g, [1690, 150], [1690, 78], 7, 1, KW.chalkGold); }
  chalkWord(g, 'value', 1690, 832, 44, seg(tt, d0, d0 + 0.5), KW.chalkGold, 'center');
  chalkWord(g, '× (1 + k)', 1400, 330, 54, seg(tt, d0 + 1.2, d0 + 1.9), KW.chalkGold); chalkWord(g, 'n', 1404 + chalkW(g, '× (1 + k)', 54), 300, 34, seg(tt, d0 + 1.8, d0 + 2.0), KW.chalkGold);
  // infinity
  const pr = seg(tt, th, th + 1.6); if (pr > 0) { halo(g, 770, 430, 420 * E.out3(pr), 0.4 * pr, KW.glow, 12); infinity(g, 770, 430, 300, 22, pr, '#fff0b8'); infinity(g, 770, 430, 300, 11, pr, KW.gold); }
  chalkWord(g, 'past  ·  present  ·  future', 770, 250, 50, seg(tt, said('theorem', 4, 0.2), said('theorem', 4, 0.55)), EI.chalk, 'center');
  g.restore();
}, { in: { type: 'dissolve', dur: 0.7 } });

// ---------- 12. The limits the author states. Not a price tag; coins can be counted and knowledge cannot be cut up; the answers hang on the assumptions. ----------
function priceTag(g, x, y, s, rot) {
  const T = p => xf(p, mat(x, y, rot, s));
  cels(g, T([[-46, -26], [30, -26], [52, 0], [30, 26], [-46, 26]]), { base: '#f3ecdc', sh: '#cfc6b0', sw: 4, L: LIGHT, line: P.ink, lw: 2.2, seed: 3, after: gg => fillPts(gg, T(ring(32, 0, 6, 6, 10)), css('#5a4a3a')) });
  const c = T([[-10, 14]])[0]; g.save(); g.translate(c[0], c[1]); g.rotate(rot); g.font = `700 ${34 * s}px Georgia, serif`; g.textAlign = 'center'; g.fillStyle = css('#3a2a20'); g.fillText('$ ?', 0, 0); g.restore();
}
shot('limits', CUE.limits, CUE.traveler, () => {
  const back = roomPlate(1212, { wall: '#c2b08c', wallCols: ['#c2b08c', '#cfbd98', '#b3a07c'], wains: '#8a6f52', floor: '#7d6046', floorCols: ['#7d6046', '#8d6f52', '#6a5039'], floorY: 830,
    win: { x: 1420, y: 170, w: 330, h: 380, sky: [[0, '#86b0d2'], [250, '#cfdfe0'], [380, '#efe2c4']], frame: '#ece2cc' },
    extra: (g, r) => { shelf(g, r, 80, 330, 360, BOOKS, 11); tableP(g, 520, 660, 900, 190, { col: '#9a7650' }); } });
  return { back };
}, (g, local, t, S) => {
  const tt = on2(t), D = CUE.traveler - CUE.limits, dr = said('limits', 1, 0.32), c0 = CUE['limits-s2'], k0 = said('limits', 2, 0.5);
  g.save(); cam(g, lerp(940, 975, E.io2(local / D)), lerp(545, 530, E.io2(local / D)), lerp(1.0, 1.06, E.io2(local / D)));
  plateDraw(g, S.back);
  lantern(g, 960, 660, 1.05, 0.9 + 0.05 * Math.sin(tt * 5));
  for (let i = 0; i < 3; i++) { const a = said('limits', 1, 0.1) + i * 0.25, u = seg(tt, a, a + 0.6); if (u > 0) chalkArrow(g, [880 + i * 80, 470], [880 + i * 80, lerp(470, 380 - (i === 1 ? 30 : 0), E.out3(u))], 6, 1, KW.chalkGold); }
  // money: counted
  for (let i = 0; i < 3; i++) { const k = pop(tt, c0 + 0.3 + i * 0.35); if (k > 0) { coinStack(g, 620 + i * 86, 660, 3 + i, 60 * k, i + 4); caption(g, String(i + 1), { x: 620 + i * 86, y: 560 - i * 12, size: 40, weight: 700, a: k > 0.9 ? 1 : 0, col: '#fff0b8' }); } }
  // knowledge: a tangle that will not come apart
  const TN = [[1150, 560], [1250, 500], [1340, 590], [1210, 630], [1300, 440], [1120, 470]];
  [[0, 1], [1, 2], [2, 3], [3, 0], [1, 4], [4, 5], [5, 0], [1, 3], [5, 1]].forEach(([a, b], i) => link(g, TN[a], TN[b], 4, seg(tt, k0 + i * 0.12, k0 + i * 0.12 + 0.4), KW.chalkGold, 0.9, 80 + i));
  TN.forEach((n, i) => starNode(g, n[0], n[1], 12 * pop(tt, k0 + i * 0.12), 1));
  caption(g, '?', { x: 1235, y: 400, size: 70, weight: 700, a: seg(tt, k0 + 1.0, k0 + 1.3), col: '#fff0b8' });
  // the seeker tries a price tag, and lets it fall
  const fall = seg(tt, dr, dr + 0.9), no = seg(tt, dr, dr + 1.2);
  const h = person(g, 360, 852, 0.9, { who: 'seeker', armR: kf(tt, [[CUE.limits + 0.3, [1.4, 1.5]], [CUE.limits + 0.8, [0.3, -0.5], E.out3], [dr, [0.3, -0.5]], [dr + 0.5, [1.4, 1.5], E.io2]]), tilt: 0.04 + 0.06 * Math.sin(tt * 10) * Math.sin(Math.PI * no), look: [0.9, 0], brow: 0.2, smile: lerp(0.2, 0.6, no), blink: blinkAt(tt, 12) });
  const tg = fall <= 0 ? [h.R[0] + 46, h.R[1] - 8, -0.25] : [lerp(h.R[0] + 46, 520, fall) + 30 * Math.sin(fall * 9) * (1 - fall), lerp(h.R[1] - 8, 842, E.in2(fall)), -0.25 + 2.2 * fall * (1 - fall) + (fall >= 1 ? 0.15 : 0)];
  if (tt > CUE.limits + 0.6) priceTag(g, tg[0], tg[1], 1, tg[2]);
  g.restore();
  topNote(g, '“a lower bound for the value of knowledge”', 'Remark 6, p. 25', fadeIO(t, said('limits', 1, 0.08), c0 - 0.2), { x: 880, y: 150, size: 44 });
  topNote(g, '“It is hard to individuate or shred knowledge into bits and pieces”', 'p. 15', fadeIO(t, c0 + 0.1, CUE['limits-s3'] - 0.2), { x: 880, y: 150, size: 38 });
  topNote(g, '“changing D&A could require us to consider different Q&A”', 'Assumption 2, p. 6 · D&A: definitions and assumptions · Q&A: questions and answers', fadeIO(t, CUE['limits-s3'] + 0.1, CUE.traveler - 0.2), { x: 880, y: 150, size: 40 });
}, { in: { type: 'dissolve', dur: 0.7 } });
