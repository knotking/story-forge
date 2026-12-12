// ================= chapter 4 (the Principia, the cannonball, Euler and Lagrange); chapter 5 (the quarrel, Berkeley, limits, Fourier, Maxwell) =================
shot('principia', CUE.principia, CUE.cannon, () => ({ back: P_room(61, '#b4a284', '#7a5c44') }), (g, local, t, S) => {
  const tt = on2(t), D = CUE.cannon - CUE.principia, L1 = f => at('principia', 1, f), L2 = f => at('principia', 2, f);
  g.save(); push(g, local, D, [960, 540, 1.0], [1000, 500, 1.1]); plateDraw(g, S.back);
  // a block pushed by a steady force: it gains speed
  const ba = seg(t, L1(0.4), L1(0.48)); if (ba > 0) { const u = ((t - L1(0.4)) % 3.2) / 2.6, x = 600 + 640 * Math.min(1, u) * Math.min(1, u), fa = ba * (u > 1 ? 1 - seg(u, 1, 1.2) : seg(u, 0, 0.1));
    chalk(g, [[560, 650], [1440, 650]], 4, 1, CHALK, 3, 0.7 * ba); g.save(); g.globalAlpha = fa; fillPts(g, rectP(x, 570, x + 110, 648), css('#c9a24c', 0.9)); inkLoop(g, rectP(x, 570, x + 110, 648), 3, { col: css(CHALK) }); tx(g, 'm', x + 55, 624, 46, { italic: true, col: '#2a1610', weight: 600 });
    arrowC(g, [x - 130, 610], [x - 12, 610], 7, 1, CH_R, 4); tx(g, 'F', x - 76, 590, 40, { italic: true, col: CH_R, weight: 600 }); g.restore(); }
  const fa_ = seg(t, L1(0.78), L1(0.98)); chalkText(g, 'F  =  ma', 600, 340, 180, fa_, { col: CH_Y, weight: 600 });
  const aa = seg(t, L2(0.08), L2(0.34)); chalkText(g, 'a  =', 1130, 500, 76, seg(aa, 0, 0.35)); chalkFrac(g, 'dv', 'dt', 1340, 474, 70, seg(aa, 0.3, 1), { col: CH_B });
  const ra = seg(t, L2(0.2), L2(0.34)); chalkText(g, 'a rate of change', 620, 490, 44, ra, { col: CH_B }); if (ra > 0) arrowC(g, [950, 476], [1100, 476], 4, ra, CH_B, 6);
  lectern(g, 395, FY, 0.86, [['PRINCIPIA', 30], ['1687', 26]]);
  person(g, 200, FY, 0.92, { who: 'newton', look: [0.7, -0.1], blink: blinkAt(tt, 5), reachR: [318, 640 + Math.sin(tt * 2) * 3], bendR: -1, tilt: 0.03 });
  duo(g, tt, 'grown', { p: { smile: 0.8, armR: t > L1(0.78) ? [0.4, -1.2] : undefined }, c: { smile: t > L2(0.1) ? 0.9 : 0.4, ...(t > L2(0.3) ? HIPS : {}) } });
  tag(g, t, CUE.principia + 2.3, 250, 440, 'Newton\'s Principia', 'published in 1687', { until: L1(0.75) });
  g.restore();
}, DIP);

// ---------- the ball from the mountain top: a path built from tiny steps ----------
const CN = { c: [960, 470], R: 200, r0: 236 };
function cannonPath(v, maxSteps) { let x = 0, y = -CN.r0, vx = v, vy = 0; const dt = 0.5, GM = CN.r0, pts = [[x, y, vx, vy]]; for (let i = 0; i < maxSteps; i++) { const r = Math.hypot(x, y), a = -GM / (r * r * r); vx += a * x * dt; vy += a * y * dt; x += vx * dt; y += vy * dt; if (Math.hypot(x, y) < CN.R) break; pts.push([x, y, vx, vy]); } return pts; }
shot('cannon', CUE.cannon, CUE.lagrange, () => ({ back: stagePlate(62, { sky: [[0, '#0c1028'], [600, '#16204a'], [1200, '#22305a']], stars: true, fy: 1100, floor: ['#141a2c', '#141a2c'],
  extra: (g, r) => { const c = CN.c, R = CN.R; cels(g, ring(c[0], c[1], R, R, 60), { base: '#3f7fa8', sh: '#2a5a80', sw: 26, L: LIGHT, line: '#0c1830', lw: 4, seed: 3, after: gg => { for (let i = 0; i < 7; i++) { const a = r() * TAU, d = r() * R * 0.75; paintRegion(gg, scallop(c[0] + Math.cos(a) * d, c[1] + Math.sin(a) * d, 30 + r() * 50, i + 5, 7, 0.7), '#6a9a5a', r, { size: 14, a: 0.3, cols: ['#6a9a5a', '#86b06a', '#57864a'] }); } } });
    cels(g, [[c[0] - 44, c[1] - R + 8], [c[0] - 6, c[1] - CN.r0 + 8], [c[0] + 10, c[1] - CN.r0 + 8], [c[0] + 50, c[1] - R + 10]], { base: '#8a8a94', sh: '#5e5e6a', sw: 8, L: LIGHT, line: '#0c1830', lw: 3, seed: 4 });
    cels(g, rectP(c[0] - 14, c[1] - CN.r0 - 6, c[0] + 22, c[1] - CN.r0 + 8), { base: '#3a3a44', sh: '#22222a', sw: 3, L: LIGHT, line: '#0c1830', lw: 2.4, seed: 6 }); } }),
  paths: [cannonPath(0.62, 4000), cannonPath(0.8, 4000), cannonPath(0.93, 4000), cannonPath(1.08, 3890)] }), (g, local, t, S) => {
  const L1 = f => at('cannon', 1, f), L2 = f => at('cannon', 2, f), c = CN.c;
  const cm = kf(t, [[CUE.cannon, [960, 540, 1.0]], [L1(0.1), [1070, 330, 1.9], E.io2], [L1(0.96), [1070, 340, 1.9]], [L2(0.3), [960, 540, 1.0], E.io2]]);
  g.save(); cam(g, cm[0], cm[1], cm[2]); plateDraw(g, S.back);
  // each shot: [path, start time, sim steps drawn per second, colour]
  const shots = [[S.paths[0], L1(0.14), 62, CH_Y], [S.paths[1], L2(0.0), 500, CH_G], [S.paths[2], L2(0.22), 700, CH_R], [S.paths[3], L2(0.5), 950, CH_Y]];
  shots.forEach(([p, t0, rate, col], si) => { if (t < t0) return; const loop = si === 3, n = (t - t0) * rate, k = loop ? Math.min(n, p.length - 1) : Math.min(p.length - 1, n), ki = Math.floor(loop ? n % (p.length - 1) : k);
    const pts = []; for (let i = 0; i <= Math.floor(k); i += 4) pts.push([c[0] + p[i][0], c[1] + p[i][1]]);
    if (pts.length > 2) chalk(g, pts, si === 3 ? 4.5 : 3.2, 1, col, si, si === 3 ? 0.9 : 0.6);
    const stepEvery = si === 0 ? 34 : 60; for (let i = 0; i <= Math.floor(k); i += stepEvery) fillPts(g, ring(c[0] + p[i][0], c[1] + p[i][1], si === 0 ? 3.2 : 3.6), css(CHALK, 0.95));
    const q = p[ki], bx = c[0] + q[0], by = c[1] + q[1], done = !loop && k >= p.length - 1;
    if (!done || si === shots.length - 1) { fillPts(g, ring(bx, by, si === 0 ? 6 : 9), css('#f1eee2')); inkLoop(g, ring(bx, by, si === 0 ? 6 : 9), 1.8, { col: css('#0c1830') }); }
    if (si === 0 && !done && t > L1(0.4)) { const a = seg(t, L1(0.4), L1(0.46)), r = Math.hypot(q[0], q[1]), sp = Math.hypot(q[2], q[3]);
      const ve = [bx + q[2] / sp * 74, by + q[3] / sp * 74], ge = [bx - q[0] / r * 60, by - q[1] / r * 60];
      arrowC(g, [bx, by], ve, 3.2, a, CH_Y, 7); arrowC(g, [bx, by], ge, 3.2, seg(t, L1(0.46), L1(0.52)), CH_B, 8);
      tx(g, 'velocity', ve[0] + 8, ve[1] - 8, 20, { a, col: CH_Y, italic: true, align: 'left' }); tx(g, 'gravity', ge[0] + 10, ge[1] + 18, 20, { a: seg(t, L1(0.46), L1(0.52)), col: CH_B, italic: true, align: 'left' }); } });
  const sa = seg(t, L1(0.2), L1(0.3)) * (1 - seg(t, L1(0.9), L1(0.97))); tx(g, 'one tiny step at a time', 1260, 120, 26, { a: sa, col: CHALK, italic: true });
  const oa = seg(t, L2(0.86), L2(0.95)); if (oa > 0) tx(g, 'in orbit', 960, 882, 56, { a: oa, col: CH_Y, italic: true, weight: 600 });
  g.restore();
}, DISS);

// ---------- Euler and Lagrange: mechanics becomes equations ----------
shot('lagrange', CUE.lagrange, CUE.quarrel, () => ({ back: stagePlate(63, { wall: '#8a9a8a', wains: '#5a4a3a', floor: ['#7a6048', '#5c4636'],
  extra: (g, r) => { for (const x0 of [-40, 1500]) { slab(g, x0, 120, x0 + 440, 700, '#6a4a30', '#46301e', { seed: x0 + 50 }); for (let row = 0; row < 3; row++) { let x = x0 + 22; while (x < x0 + 400) { const w = 22 + r() * 22, h = 120 + r() * 40, c = ['#7a2f3a', '#3f5a3a', '#5a6a8a', '#8a6a2c', '#4a3a5a', '#a8845a'][Math.floor(r() * 6)]; slab(g, x, 300 + row * 190 - h, x + w, 300 + row * 190, c, mixv(c, '#000000', 0.35), { sw: 4, lw: 1.8, seed: x | 0 }); x += w + 3; } slab(g, x0 + 10, 300 + row * 190, x0 + 430, 300 + row * 190 + 12, '#8f6c4a', '#614831', { sw: 3, lw: 2, seed: row }); } }
    cels(g, rough(rectP(580, 110, 1340, 500), 2, 9, 12), { base: '#efe6cc', sh: '#c9bea0', sw: 8, L: LIGHT, line: P.ink, lw: 3, seed: 12 }); } }) }), (g, local, t, S) => {
  const tt = on2(t), D = CUE.quarrel - CUE.lagrange, L2 = f => at('lagrange', 2, f), INK = '#3a2a22', fade = 1 - seg(t, L2(0.42), L2(0.55)), qa = seg(t, L2(0.55), L2(0.68));
  g.save(); push(g, local, D, [960, 540, 1.0], [960, 500, 1.08]); plateDraw(g, S.back);
  if (fade > 0) { const a = seg(t, CUE.lagrange + 0.6, CUE.lagrange + 1.4) * fade, th = 0.7 * Math.cos(t * 2.4), pv = [800, 160], bob = [pv[0] + Math.sin(th) * 230, pv[1] + Math.cos(th) * 230];
    chalk(g, [[720, 160], [880, 160]], 5, 1, INK, 3, a); chalk(g, [pv, bob], 3.5, 1, INK, 4, a); fillPts(g, ring(bob[0], bob[1], 26), css('#c8553a', a)); inkLoop(g, ring(bob[0], bob[1], 26), 2.4, { col: css(INK), a });
    const wc = [1130, 310]; inkLoop(g, ring(wc[0], wc[1], 110, 110, 40), 3.4, { col: css(INK), a }); for (let i = 0; i < 6; i++) chalk(g, [wc, pol(wc, t * 1.3 + i * TAU / 6, 108)], 3, 1, INK, i, a); fillPts(g, ring(wc[0], wc[1], 14), css('#4f8fa8', a));
    if (t > L2(0.3)) { const xa = seg(t, L2(0.3), L2(0.42)) ; chalk(g, [[640, 150], [1280, 470]], 7, xa, '#b8372c', 5, fade); chalk(g, [[1280, 150], [640, 470]], 7, seg(xa, 0.5, 1), '#b8372c', 6, fade); } }
  if (qa > 0) { tx(g, '“On ne trouvera point de Figures', 960, 230, 44, { a: qa, col: INK, italic: true }); tx(g, 'dans cet Ouvrage.”', 960, 286, 44, { a: qa, col: INK, italic: true });
    tx(g, 'One will not find figures in this work.', 960, 372, 36, { a: qa, col: '#7a2f3a', weight: 600 }); tx(g, 'Lagrange, Méchanique analitique, 1788', 960, 440, 28, { a: qa, col: INK }); }
  lectern(g, 960, FY, 0.8, [['MÉCHANIQUE', 26], ['ANALITIQUE', 26]], '#3a4a6a');
  const Eu = person(g, 560, FY, 0.92, { who: 'euler', look: [0.7, -0.3], blink: blinkAt(tt, 7), reachR: [690, 600], bendR: -1, smile: 0.6 });
  const La = person(g, 1330, FY, 0.92, { who: 'lagrange', flip: true, look: [0.7, -0.2], blink: blinkAt(tt, 8), reachR: t > L2(0.2) ? [1200, 560] : null, bendR: -1, smile: 0.6 });
  duo(g, tt, 'grown', { x: [1640, 1770], s: 0.74, p: { smile: 0.9, reachL: [1705, 690], bendL: 1 }, c: { smile: 0.9, reachR: [1705, 690], bendR: 1 } });
  tag(g, t, at('lagrange', 1, 0.3), 520, Eu.top[1] - 10, 'Leonhard Euler', '1707 to 1783', { until: L2(0.4) }); tag(g, t, at('lagrange', 1, 0.55), 1370, La.top[1] - 10, 'Joseph-Louis Lagrange', '1736 to 1813', { until: L2(0.4) });
  g.restore();
}, DISS);

// ---------- the quarrel ----------
shot('quarrel', CUE.quarrel, CUE.berkeley, () => ({ back: stagePlate(64, { sky: SKY_STORM, fy: 800, floor: ['#6a7a5a', '#4f5e46'], grass: ['#4f5e46', '#6a7a5a', '#3f4e3a'],
  back: (g, r) => { for (let i = 0; i < 5; i++) stratus(g, 200 + i * 420, 140 + (i % 2) * 120, 700, 110, '#3a3e50', '#8a8690', r); },
  extra: (g, r) => tree(g, 330, 880, 560, 64, ['#2a4434', '#3a5a40', '#56784a', '#7a9458'], r, { lean: 0.04 }) }) }), (g, local, t, S) => {
  const tt = on2(t), D = CUE.berkeley - CUE.quarrel, L1 = LN('quarrel', 1), L2 = f => at('quarrel', 2, f), ap = E.out3(seg(tt, L1.t, L1.t + 0.8)), away = tt > L2(1.0) + 0.3;
  g.save(); push(g, local, D, [960, 560, 1.0], [960, 600, 1.12]); plateDraw(g, S.back);
  const pS = tt > L2(0.02) && tt < L2(0.42), cS = tt > L2(0.5) && tt < L2(1.0), xp = lerp(880, 760, ap), xc = lerp(1040, 1170, ap);
  const Pp = leadP(g, 'phys', 'grown', xp, FY, 1.0, Object.assign({ flip: away, look: [away ? 0.3 : 0.8, 0], brow: -0.7, worry: -1, smile: -0.5, mouth: pS ? 0.5 + 0.5 * Math.sin(tt * 16) : 0, blink: blinkAt(tt, 1) }, away ? CROSS : pS ? { reachR: [xp + 150, 600 + Math.sin(tt * 10) * 10], bendR: -1 } : ap > 0.5 ? HIPS : {}));
  const Pc = leadP(g, 'calc', 'grown', xc, FY, 1.0, Object.assign({ flip: !away, look: [away ? 0.3 : 0.8, 0], brow: -0.7, worry: -1, smile: -0.5, mouth: cS ? 0.5 + 0.5 * Math.sin(tt * 16) : 0, blink: blinkAt(tt, 2) }, away ? CROSS : cS ? { reachR: [xc - 150, 600 + Math.sin(tt * 10) * 10], bendR: -1 } : ap > 0.5 ? HIPS : {}));
  if (away) { const z = [[965, 420], [948, 520], [978, 590], [950, 690], [972, 780], [956, 880]]; chalk(g, catmull(z, false, 2), 6, seg(t, L2(1.0) + 0.3, L2(1.0) + 0.7), '#fff6e2', 4, 0.9); }
  tag(g, t, L2(0.02), xp - 60, Pp.top[1] - 16, '“You are only my tool.”', 'Physics', { col: '#ffb46a', until: L2(0.48) });
  tag(g, t, L2(0.5), xc + 60, Pc.top[1] - 16, '“Without me, you cannot state your laws.”', 'Calculus', { col: '#8fe0e6', until: L2(1.0) + 0.3 });
  g.restore();
}, DIP);

// ---------- Berkeley: the ghosts of departed quantities ----------
shot('berkeley', CUE.berkeley, CUE.rigor, () => ({ back: P_room(65, '#a89a9a', '#6a5a5a') }), (g, local, t, S) => {
  const tt = on2(t), D = CUE.rigor - CUE.berkeley, L1 = f => at('berkeley', 1, f), L2 = f => at('berkeley', 2, f);
  g.save(); push(g, local, D, [960, 540, 1.0], [1000, 500, 1.1]); plateDraw(g, S.back);
  const fa = seg(t, L1(0.12), L1(0.4)); chalkFrac(g, 'dy', 'dx', 720, 420, 120, fa, { col: CHALK });
  chalkText(g, 'something?', 560, 640, 40, seg(t, L1(0.62), L1(0.72)), { col: CH_B }); chalkText(g, 'or nothing?', 780, 640, 40, seg(t, L1(0.74), L1(0.84)), { col: CH_R });
  [[590, 'dx', 0], [850, 'dy', 0.5], [715, 'dx', 1.0]].forEach(([x, lb, dl], i) => { const t0 = L1(0.58) + dl, u = seg(t, t0, t0 + 2.4), a = seg(t, t0, t0 + 0.5); ghost(g, x + Math.sin(t * 1.3 + i * 2) * 22, lerp(420, 190, E.out2(u)) + Math.sin(t * 2 + i) * 8, 1.15, t, lb, a, i + 1); });
  const qa = seg(t, L2(0.0), L2(0.3)); if (qa > 0) { tx(g, '“May we not call them', 1200, 250, 46, { a: qa, col: CH_Y, italic: true }); tx(g, 'the Ghosts of', 1200, 318, 56, { a: seg(t, L2(0.3), L2(0.5)), col: CH_Y, italic: true, weight: 600 }); tx(g, 'departed Quantities?”', 1200, 386, 56, { a: seg(t, L2(0.5), L2(0.7)), col: CH_Y, italic: true, weight: 600 });
    tx(g, 'George Berkeley, The Analyst, 1734', 1200, 460, 28, { a: seg(t, L2(0.7), L2(0.95)), col: CHALK }); }
  teacher(g, tt, 'berkeley', { point: t > L1(0.4) ? [400, 500] : null, smile: 0.8, brow: 0.5 });
  duo(g, tt, 'grown', { p: { smile: 0.7, ...CROSS }, c: { smile: -0.4, worry: 1, look: [-0.8, -0.5], reachR: t > L1(0.6) ? [1806, 560] : null, bendR: 1 } });
  tag(g, t, L1(0.3), 250, 470, 'George Berkeley', '1685 to 1753', { until: L2(0) });
  g.restore();
}, DISS);

// ---------- Cauchy and Weierstrass: the limit ----------
const RG = u => 0.16 + 0.62 * u + 0.1 * Math.sin(5 * u), RP = u => [640 + 760 * u, 640 - 460 * RG(u)];
shot('rigor', CUE.rigor, CUE.fourier, () => ({ back: P_room(66, '#9a9aa8', '#56566a') }), (g, local, t, S) => {
  const tt = on2(t), D = CUE.fourier - CUE.rigor, L1 = f => at('rigor', 1, f), L2 = f => at('rigor', 2, f), u0 = 0.55, P0 = RP(u0);
  g.save(); push(g, local, D, [960, 540, 1.0], [1000, 500, 1.1]); plateDraw(g, S.back);
  const axa = seg(t, CUE.rigor + 0.8, CUE.rigor + 1.8); arrowC(g, [640, 640], [1440, 640], 5, axa, CHALK, 2); arrowC(g, [640, 640], [640, 150], 5, axa, CHALK, 3);
  const cv = []; for (let i = 0; i <= 60; i++) cv.push(RP(i / 60)); chalk(g, cv, 6, seg(t, CUE.rigor + 1.4, L1(0.3)), CH_B, 5, 1);
  const k = kf(t, [[L1(0.74), 0], [L1(1.0), 1, E.out3], [L2(0.1), 1], [L2(0.4), 2, E.out3], [L2(0.6), 2], [L2(0.95), 3, E.out3], [L2(1) + 0.5, 3], [L2(1) + 1.3, 4, E.out3]]), eps = 170 * Math.pow(0.5, k), del = eps * 1.25, ba = seg(t, L1(0.7), L1(0.76));
  if (ba > 0) { g.save(); g.beginPath(); g.rect(642, 110, 850, 528); g.clip(); fillPts(g, rectP(642, P0[1] - eps, 1490, P0[1] + eps), css(CH_G, 0.22 * ba)); fillPts(g, rectP(P0[0] - del, 110, P0[0] + del, 638), css(CH_Y, 0.2 * ba));
    g.strokeStyle = css(CHALK, 0.9 * ba); g.lineWidth = 3; g.strokeRect(P0[0] - del, P0[1] - eps, del * 2, eps * 2); g.restore(); }
  const pa = seg(t, L1(0.6), L1(0.66)); if (pa > 0) { fillPts(g, ring(P0[0], P0[1], 12), css(CH_Y, pa)); tx(g, 'the limit', P0[0] + 30, P0[1] + 90 + eps * 0.5, 44, { a: seg(t, L1(0.88), L1(1.0)), col: CH_Y, italic: true, align: 'left' }); }
  chalkText(g, 'as close as you like', 680, 180, 44, seg(t, L2(0.0), L2(0.4)), { col: CH_G });
  [[1290, 'dx'], [1400, 'dy']].forEach(([x, lb], i) => { const out = seg(t, L2(0.45) + i * 0.3, L2(0.45) + i * 0.3 + 0.7); ghost(g, x + Math.sin(t * 1.3 + i * 2) * 14, 230 + Math.sin(t * 2 + i) * 8 - out * 80, 1.0 * (1 - out * 0.4), t, lb, 0.9 * (1 - out), i + 1); });
  person(g, 215, FY, 0.9, { who: 'cauchy', look: [0.7, -0.2], blink: blinkAt(tt, 3), tilt: 0.03 });
  teacher(g, tt, 'weierstrass', { x: 372, s: 0.9, point: t > L1(0.74) ? [470, 540] : null });
  duo(g, tt, 'grown', { c: Object.assign({ smile: 0.9 }, t > L2(0.5) ? HIPS : {}), p: { smile: 0.1, look: [-0.8, -0.3] } });
  tag(g, t, L1(0.36), 230, 440, 'Augustin-Louis Cauchy', '1789 to 1857', { until: L1(0.62) }); tag(g, t, L1(0.62), 300, 440, 'Karl Weierstrass', '1815 to 1897', { until: L2(0.2) });
  g.restore();
}, DISS);

// ---------- Fourier: heat, and curves built from waves ----------
const SQN = (x, N) => { let s = 0; for (let k = 0; k < N; k++) { const n = 2 * k + 1; s += Math.sin(n * x) / n; } return s * 4 / Math.PI; };
shot('fourier', CUE.fourier, CUE.maxwell, () => ({ back: P_room(67, '#b89a7a', '#7a5a40') }), (g, local, t, S) => {
  const tt = on2(t), D = CUE.maxwell - CUE.fourier, L1 = f => at('fourier', 1, f), L2 = f => at('fourier', 2, f);
  g.save(); push(g, local, D, [960, 540, 1.0], [1000, 500, 1.1]); plateDraw(g, S.back);
  // a bar heated in the middle; the heat spreads (each wave of the sum dies away at its own rate)
  const ha = seg(t, L1(0.22), L1(0.34)); if (ha > 0) { const tau = Math.max(0, t - L1(0.34)) * 0.05; for (let i = 0; i < 76; i++) { const u = (i + 0.5) / 76; let T = 0; for (let k = 0; k < 12; k++) { const n = 2 * k + 1; T += Math.sin(n * Math.PI * u) / n * Math.exp(-n * n * tau); } T = clamp(T * 4 / Math.PI);
      fillPts(g, rectP(620 + i * 10, 150, 631 + i * 10, 204), css(mixv(mixv('#3a4a78', '#d8482c', T), '#ffd86a', clamp(T * 1.6 - 0.8)), ha)); }
    inkLoop(g, rectP(620, 150, 1380, 204), 3, { col: css(CHALK), a: ha }); chalkText(g, 'heat spreading along a bar', 1000, 250, 34, ha, { align: 'center' }); }
  const wa = seg(t, L1(0.58), L1(0.66)), N = [1, 2, 3, 5, 9, 16][Math.min(5, Math.floor(seg(t, L1(0.66), L2(0.3)) * 6))];
  if (wa > 0) { const X = x => 620 + 760 * x / (2 * TAU), Y0 = 480; chalk(g, [[600, Y0], [1400, Y0]], 3, wa, CHALK, 2, 0.6);
    const sq = []; for (let i = 0; i <= 200; i++) { const x = 2 * TAU * i / 200; sq.push([X(x), Y0 - 120 * Math.sign(Math.sin(x) || 1)]); } chalk(g, sq, 3, 1, CHALK, 3, 0.3 * wa);
    const cv = []; for (let i = 0; i <= 300; i++) { const x = 2 * TAU * i / 300; cv.push([X(x), Y0 - 120 * SQN(x, N)]); } chalk(g, cv, 5.5, 1, CH_Y, 5, wa);
    chalkText(g, N === 1 ? '1 wave' : N + ' waves added', 1000, 676, 40, 1, { align: 'center', col: CH_Y, a: wa }); }
  const hand = t > L2(0.0), hu = E.io2(seg(tt, L2(0.05), L2(0.4))), sp = [lerp(1690, 1745, hu), 650];
  teacher(g, tt, 'fourier', { point: t > L1(0.3) ? [400, 520] : null });
  const Dd = duo(g, tt, 'grown', { p: Object.assign({ smile: 0.7 }, hand ? { reachL: [sp[0] - 14, sp[1]], bendL: 1, look: [0.8, 0] } : {}), c: Object.assign({ smile: hand ? -0.1 : 0.4, worry: hand ? 0.8 : 0 }, hand ? { look: [-0.9, 0.3] } : {}, hu > 0.8 ? { reachR: [sp[0] + 22, sp[1]], bendR: 1 } : {}) });
  if (hand) scroll(g, sp[0], sp[1] - 12, 0.8, -0.25);
  tag(g, t, L1(0.4), 250, 470, 'Joseph Fourier', '1768 to 1830', { until: L2(0) });
  g.restore();
}, DISS);

// ---------- Maxwell: a wave at the speed of light ----------
shot('maxwell', CUE.maxwell, CUE.einstein, () => ({ back: P_room(68, '#7a8a98', '#46525e') }), (g, local, t, S) => {
  const tt = on2(t), D = CUE.einstein - CUE.maxwell, L1 = f => at('maxwell', 1, f), L2 = f => at('maxwell', 2, f);
  g.save(); push(g, local, D, [960, 540, 1.0], [1000, 500, 1.1]); plateDraw(g, S.back);
  // a rippling string, fixed at both ends
  const sa = seg(t, L1(0.4), L1(0.5)); if (sa > 0) { const cv = []; for (let i = 0; i <= 120; i++) { const u = i / 120; cv.push([600 + 800 * u, 220 + Math.sin(Math.PI * u) * (46 * Math.sin(u * 14 - t * 6) + 22 * Math.sin(u * 23 + t * 4))]); } chalk(g, cv, 5, 1, CHALK, 3, sa);
    for (const x of [600, 1400]) fillPts(g, ring(x, 220, 10), css(CHALK, sa)); chalkText(g, 'equations of change', 1000, 330, 36, seg(t, L1(0.72), L1(0.95)), { align: 'center', col: CH_G }); }
  // the electromagnetic wave: the electric part up and down, the magnetic part across, travelling together
  const ea = seg(t, L2(0.0), L2(0.18)); if (ea > 0) { const Y0 = 520, x0 = 580, x1 = 1420, ph = x => (x - x0) / 62 - t * 5, B_ = [-0.5, 0.42];
    arrowC(g, [x0 - 20, Y0], [x1 + 30, Y0], 3.5, ea, CHALK, 2);
    for (let x = x0; x <= x1; x += 21) { const s = Math.sin(ph(x)), en = seg(x, x0, x0 + 80) * (1 - seg(x, x1 - 60, x1)); g.strokeStyle = css(CH_B, 0.55 * ea); g.lineWidth = 2.4; g.beginPath(); g.moveTo(x, Y0); g.lineTo(x + B_[0] * 100 * s * en, Y0 + B_[1] * 100 * s * en); g.stroke(); g.strokeStyle = css(CH_Y, 0.6 * ea); g.beginPath(); g.moveTo(x, Y0); g.lineTo(x, Y0 - 105 * s * en); g.stroke(); }
    const ce = [], cb = []; for (let x = x0; x <= x1; x += 6) { const s = Math.sin(ph(x)), en = seg(x, x0, x0 + 80) * (1 - seg(x, x1 - 60, x1)); ce.push([x, Y0 - 105 * s * en]); cb.push([x + B_[0] * 100 * s * en, Y0 + B_[1] * 100 * s * en]); }
    chalk(g, cb, 5, 1, CH_B, 6, ea); chalk(g, ce, 5, 1, CH_Y, 5, ea);
    tx(g, 'electric', 640, 400, 32, { a: ea, col: CH_Y, italic: true }); tx(g, 'magnetic', 640, 640, 32, { a: ea, col: CH_B, italic: true });
    const la = seg(t, L2(0.62), L2(0.75)); if (la > 0) { glow(g, 1180, 660, 240, '#fff2c8', 0.35 * la); tx(g, 'light', 1180, 684, 84, { a: la, col: '#fff6d8', italic: true, weight: 700 }); } }
  const hu = E.io2(seg(tt, CUE.maxwell + 1.0, CUE.maxwell + 2.4)), sp = [lerp(1745, 1690, hu), 650], lit = t > L2(0.62);
  teacher(g, tt, 'maxwell', { point: t > L1(0.4) ? [400, 520] : null });
  duo(g, tt, 'grown', { c: Object.assign({ smile: 0.8, look: [-0.9, 0] }, hu < 1 ? { reachR: [sp[0] + 22, sp[1]], bendR: 1 } : {}), p: Object.assign({ smile: lit ? 1 : 0.6 }, t < L1(0.4) ? { reachL: [sp[0] - 14, sp[1]], bendL: 1, look: [0.8, 0.3] } : lit ? { armR: [0.3, -1.3], armL: [2.8, 4.4] } : {}) });
  if (t < L1(0.4)) scroll(g, sp[0], sp[1] - 12, 0.8, 0.25, '#cfe6f0');
  tag(g, t, L1(0.36), 250, 470, 'James Clerk Maxwell', '1831 to 1879', { until: L2(0) });
  g.restore();
}, DISS);
