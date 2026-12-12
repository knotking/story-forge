// ================= the title; chapter 1 (Zeno, Archimedes); chapter 2 (Galileo, Kepler); chapter 3 (Newton, Leibniz, the feud) =================
const P_hill = (seed, sky) => stagePlate(seed, { sky, fy: 800, clouds: CLOUD, floor: ['#7fa65a', '#5c8444'], grass: ['#5c8444', '#7fa65a', '#9cc06a', '#4a7038'],
  back: (g, r) => { const pts = [[-80, 820]]; for (let x = -80; x <= 2000; x += 40) pts.push([x, 760 - 70 * Math.sin((x + 300) / 520) - 20 * Math.sin(x / 170)]); pts.push([2000, 820]); paintRegion(g, pts, '#8fb07a', r, { size: 30, a: 0.25, cols: ['#8fb07a', '#7fa070', '#a4c088'] }); },
  extra: (g, r) => tree(g, 330, 880, 560, 64, ['#2f5a34', '#3f7a3e', '#6aa04a', '#a4c85a'], r, { lean: 0.04 }) });
const P_greece = (seed, board) => stagePlate(seed, { sky: SKY_DAY, fy: 790, clouds: CLOUD, floor: ['#e2cfa0', '#c9b282'], board,
  back: (g, r) => { paintRegion(g, rectP(-80, 700, 2000, 800), '#3f7fa8', r, { size: 26, a: 0.3, stretch: 5, angVar: 0.05, cols: ['#3f7fa8', '#5a9cc0', '#2f6a94'] }); for (const x of board ? [200, 1760] : [80, 260, 1560, 1840]) column(g, x, 800, 470, 60); } });
const TORT = k => 940 + 560 * (1 - Math.pow(0.5, k)), RUN = k => k <= 0 ? 400 : TORT(k - 1);    // Zeno's stages: the runner reaches where the tortoise was

shot('title', 0, CUE.zeno, () => ({ back: P_hill(11, SKY_DAY) }), (g, local, t, S) => {
  const tt = on2(t);
  g.save(); push(g, local, CUE.zeno, [960, 540, 1.0], [960, 590, 1.1]); plateDraw(g, S.back);
  const u = (tt % 1.5) / 1.5, by = 150 * 4 * u * (1 - u), hand = [948, 742 - (u < 0.12 || u > 0.88 ? 10 : 0)];
  const Pp = leadP(g, 'phys', 'kid', 900, FY, 0.9, { look: [0.3, -0.9], smile: 0.8, reachR: hand, bendR: -1, blink: blinkAt(tt, 1) });
  fillPts(g, ring(Pp.R[0] + 2, Pp.R[1] - 16 - by, 13), css('#c8372c')); inkLoop(g, ring(Pp.R[0] + 2, Pp.R[1] - 16 - by, 13), 2, { col: P.ink });
  const Pc = leadP(g, 'calc', 'kid', 1090, FY, 0.9, { flip: true, look: [0.6, -0.5 - by / 300], smile: 0.6, blink: blinkAt(tt, 2), tilt: 0.05, armR: [1.2, 0.2] });
  tag(g, t, at('title', 1, 0.42), 1110, Pc.top[1] - 10, 'Calculus', null, { col: '#8fe0e6', until: CUE.zeno - 0.6 }); tag(g, t, at('title', 1, 0.52), 880, Pp.top[1] - 10, 'Physics', null, { col: '#ffb46a', until: CUE.zeno - 0.6 });
  g.restore(); motes(g, t, 20, 5, [0, 300, 1920, 600], '#fff2d4', 0.3);
});

// ---------- Zeno: Achilles and the tortoise ----------
shot('zeno', CUE.zeno, CUE.archimedes, () => ({ back: P_greece(21) }), (g, local, t, S) => {
  const tt = on2(t), D = CUE.archimedes - CUE.zeno, t2 = LN('zeno', 2).t, k = Math.max(0, (tt - t2) / 1.0), ki = Math.floor(k), kf_ = E.io2(clamp((k - ki) * 1.35));
  g.save(); push(g, local, D, [960, 540, 1.0], [980, 570, 1.05]); plateDraw(g, S.back);
  chalk(g, [[250, 862], [1640, 862]], 5, 1, '#8a6a4a', 3, 0.7);
  const ax = lerp(RUN(ki), RUN(ki + 1), kf_), tx_ = lerp(TORT(ki), TORT(ki + 1), kf_), moving = tt > t2 && kf_ < 1 && ki < 7;
  for (let i = 0; i <= Math.min(ki, 7); i++) if (tt > t2 || i === 0) { const fx = TORT(i); if (i <= ki - (kf_ < 1 ? 1 : 0) || i === 0) { chalk(g, [[fx, 862], [fx, 800]], 4, 1, '#5a3a2a', i); fillPts(g, [[fx, 800], [fx + 26, 809], [fx, 818]], css(['#c8372c', '#e09a3a', '#3f7fa8', '#5a8f4a'][i % 4])); } }
  const ha = seg(t, at('zeno', 1, 0.78), at('zeno', 1, 0.9)) * (1 - seg(t, t2 - 0.3, t2));
  if (ha > 0) { chalk(g, [[410, 760], [930, 760]], 4, 1, '#3a2a22', 5, ha); for (const x of [410, 930]) chalk(g, [[x, 748], [x, 772]], 4, 1, '#3a2a22', 6, ha); tx(g, 'head start', 670, 742, 36, { a: ha, col: '#3a2a22', italic: true }); }
  const gl = ['1', '1/2', '1/4', '1/8']; for (let i = 0; i < 4; i++) { const a = seg(tt, t2 + i + 1.0, t2 + i + 1.4); if (a > 0) tx(g, gl[i], (TORT(i) + TORT(i + 1)) / 2, 905, i < 2 ? 34 : 26, { a, col: '#3a2a22', italic: true }); }
  const da = seg(tt, t2 + 5, t2 + 5.5); if (da > 0) tx(g, '. . .', 1500, 800, 40, { a: da, col: '#3a2a22', weight: 700 });
  teacher(g, tt, 'zeno', { x: 170, s: 0.8, point: [290, 640] });
  tortoise(g, tx_ + 40, 858, 0.6, tt, tt > t2 && ki < 7 ? 1 : 0);
  person(g, ax - 20, 858, 0.62, { who: 'achilles', lean: moving ? 0.16 : 0.02, stride: moving ? Math.sin(tt * 14) : 0, look: [0.8, 0], armR: moving ? [1.2 + Math.sin(tt * 14) * 0.8, 0.4] : undefined, armL: moving ? [1.9 - Math.sin(tt * 14) * 0.8, 1.0] : undefined, smile: tt > t2 + 3 ? -0.3 : 0.4, worry: tt > t2 + 3 ? 1 : 0, bob: moving ? Math.abs(Math.sin(tt * 14)) * -5 : 0 });
  duo(g, tt, 'kid', { x: [1700, 1810], s: 0.9, look: -0.8, p: { smile: 0.2 }, c: { armR: tt > t2 + 2 ? [0.4, -1.3] : undefined } });
  tag(g, t, at('zeno', 1, 0.34), 230, 500, 'Zeno of Elea', 'around 490 to 430 BC', { until: t2 - 0.2 });
  tag(g, t, at('zeno', 1, 0.55), 470, 600, 'Achilles', null, { until: t2 - 0.2 });
  g.restore();
}, DIP);

// ---------- Archimedes: the parabola filled with triangles ----------
const PARA = x => 610 - 430 * (1 - Math.pow((x - 1000) / 290, 2));
function paraTris(x0, x1, lv, out) { const xm = (x0 + x1) / 2; (out[lv] = out[lv] || []).push([[x0, PARA(x0)], [xm, PARA(xm)], [x1, PARA(x1)]]); if (lv < 4) { paraTris(x0, xm, lv + 1, out); paraTris(xm, x1, lv + 1, out); } return out; }
shot('archimedes', CUE.archimedes, CUE.galileo, () => ({ back: P_greece(22, Object.assign({ stone: true, col: '#ded6c2', frame: '#b8ae98' }, BOARD)), tris: paraTris(710, 1290, 0, []) }), (g, local, t, S) => {
  const tt = on2(t), D = CUE.galileo - CUE.archimedes, INK = '#3a2a22';
  g.save(); push(g, local, D, [960, 540, 1.0], [990, 500, 1.1]); plateDraw(g, S.back);
  const arc = []; for (let x = 710; x <= 1290; x += 10) arc.push([x, PARA(x)]);
  const cols = ['#c8553a', '#e09a3a', '#4f8fa8', '#6a9a5a', '#9a6aa8'], fs = [0.2, 0.4, 0.55, 0.68, 0.8];
  S.tris.forEach((lv, i) => { const a = seg(t, at('archimedes', 2, fs[i]), at('archimedes', 2, fs[i]) + 0.5); if (a > 0) for (const tr of lv) { fillPts(g, tr, css(cols[i], 0.85 * a)); if (i < 3) inkLoop(g, tr, 2, { col: css(INK), a: a * 0.8, seed: i }); } });
  chalk(g, arc, 6, seg(t, at('archimedes', 1, 0.35), at('archimedes', 1, 0.95)), INK, 3, 1); chalk(g, [[710, 610], [1290, 610]], 5, seg(t, at('archimedes', 1, 0.8), at('archimedes', 1, 1.0)), INK, 4, 1);
  const fa = seg(t, at('archimedes', 2, 0.9), at('archimedes', 2, 0.9) + 0.5);
  if (fa > 0) { tx(g, 'area  =', 760, 684, 46, { a: fa, col: INK, italic: true, align: 'right' }); tx(g, '4', 800, 664, 40, { a: fa, col: INK, weight: 600 }); tx(g, '3', 800, 706, 40, { a: fa, col: INK, weight: 600 }); g.fillStyle = css(INK, fa); g.fillRect(782, 672, 36, 3.5); tx(g, '×  the first triangle', 840, 684, 46, { a: fa, col: INK, italic: true, align: 'left' }); fillPts(g, [[1262, 688], [1296, 688], [1279, 656]], css(cols[0], fa)); }
  const pa = at('archimedes', 2, 0.3);
  teacher(g, tt, 'archimedes', { x: 290, point: tt > pa ? [430, 520] : null });
  duo(g, tt, 'kid', { x: [1640, 1760], s: 0.9, c: { smile: 0.8, armR: tt > pa + 2 ? [0.5, -1.2] : undefined }, p: { smile: 0.3 } });
  tag(g, t, at('archimedes', 1, 0.3), 290, 470, 'Archimedes of Syracuse', 'around 287 to 212 BC', { until: LN('archimedes', 2).t + 1 });
  g.restore();
}, DISS);

// ---------- Galileo: the ramp and the times-squared rule ----------
const RA = [440, 330], RB = [1540, 800], RL = Math.hypot(RB[0] - RA[0], RB[1] - RA[1]), RU = [(RB[0] - RA[0]) / RL, (RB[1] - RA[1]) / RL], RN = [RU[1], -RU[0]];
const onRamp = (s, up = 0) => [RA[0] + RU[0] * s + RN[0] * up, RA[1] + RU[1] * s + RN[1] * up];
shot('galileo', CUE.galileo, CUE.kepler, () => ({ back: stagePlate(31, { wall: '#b9a98a', wains: '#8a7458', floor: ['#9a8468', '#7a664e'],
  extra: (g, r) => { for (const [x, h] of [[470, 530], [560, 480]]) slab(g, x - 12, 900 - h, x + 12, 900, '#7a5a3c', '#523a26', { seed: x }); slab(g, 430, 880, 620, 900, '#7a5a3c', '#523a26', { seed: 7 });
    cels(g, [onRamp(-40, 0), onRamp(RL + 30, 0), onRamp(RL + 30, -30), onRamp(-40, -30)], { base: '#a8845a', sh: '#7a5c3a', sw: 8, L: LIGHT, line: P.ink, lw: 3, seed: 9 }); seam(g, [onRamp(-30, 8), onRamp(RL + 20, 8)], 3, css('#5a4028'), 4, 0.8); slab(g, 1500, 800, 1600, 900, '#7a5a3c', '#523a26', { seed: 8 }); } }) }), (g, local, t, S) => {
  const tt = on2(t), D = CUE.kepler - CUE.galileo, r1 = at('galileo', 1, 0.5), r2 = at('galileo', 2, 0.36), TK = 0.66;
  g.save(); push(g, local, D, [960, 540, 1.0], [980, 560, 1.07]); plateDraw(g, S.back);
  const roll = t >= r2 ? clamp((t - r2) / TK, 0, 4) : clamp((t - r1) / 0.8, 0, 4), second = t >= r2 - 0.5, s = roll * roll / 16 * RL;
  [1, 4, 9, 16].forEach((d, i) => { const p = onRamp(d / 16 * RL, 12), q = onRamp(d / 16 * RL, 96 + (i % 2) * 34), lit = second && roll >= i + 1 ? 1 : 0;
    chalk(g, [p, q], 4, 1, '#5a4028', i, 1); const w = d > 9 ? 74 : 60; plaque(g, q[0] - w / 2, q[1] - 58, w, 58, 1, lit ? '#e9b83a' : '#f1e9d4'); inkLoop(g, rectP(q[0] - w / 2, q[1] - 58, q[0] + w / 2, q[1]), 2.4, { col: P.ink, seed: i });
    tx(g, String(d), q[0], q[1] - 14, 44, { col: '#2a1610', weight: 700 }); });
  const bp = onRamp(s, 12 + 22), ba = s / 22; fillPts(g, ring(bp[0], bp[1], 22), css('#c9a24c')); inkLoop(g, ring(bp[0], bp[1], 22), 2.6, { col: P.ink }); seam(g, [pol(bp, ba, 18), pol(bp, ba + Math.PI, 18)], 2.4, css('#94702c'), 3);
  // the clock: four beats of equal time
  const ca = seg(t, r1 - 0.6, r1 - 0.2); if (ca > 0) { tx(g, 'time', 1000, 196, 38, { a: ca, col: '#2a1610', italic: true, align: 'right' }); for (let i = 0; i < 4; i++) { const c = [1050 + i * 74, 184]; fillPts(g, ring(c[0], c[1], 24), css(roll >= i + 1 ? '#e9b83a' : '#f1e9d4', ca)); inkLoop(g, ring(c[0], c[1], 24), 2.4, { col: P.ink, a: ca, seed: i }); tx(g, String(i + 1), c[0], c[1] + 12, 32, { a: ca, col: '#2a1610', weight: 600 }); } }
  const la = seg(t, at('galileo', 2, 0.04), at('galileo', 2, 0.14)); if (la > 0) { const w = tx(g, 'distance grows as time', 1000, 290, 44, { a: la, col: '#2a1610', italic: true, align: 'left' }); tx(g, '2', 1000 + w + 6, 268, 30, { a: la, col: '#2a1610', italic: true, align: 'left' }); }
  const qa = seg(t, at('galileo', 2, 0.72), at('galileo', 2, 0.8)); if (qa > 0) { plaque(g, 1000, 322, 600, 70, 0.85 * qa, '#3a2a22'); tx(g, 'speed at one instant = ?', 1300, 370, 44, { a: qa, col: '#ffe2a0', italic: true }); }
  person(g, 1730, FY, 0.92, { who: 'galileo', flip: true, look: [0.8, 0.1], blink: blinkAt(tt, 3), reachR: roll > 0 && roll < 4 ? [1640, 640] : null, bendR: -1, tilt: 0.04 });
  duo(g, tt, 'grown', { x: [150, 285], s: 0.72, look: 0.8, p: { look: [0.8, roll > 0 && roll < 4 ? 0.2 : -0.4], armR: t > at('galileo', 2, 0.72) ? [0.3, -1.3] : undefined }, c: { look: [0.8, -0.2] } });
  tag(g, t, at('galileo', 1, 0.3), 1700, 470, 'Galileo Galilei', '1564 to 1642', { until: LN('galileo', 2).t + 0.5 });
  g.restore();
}, DIP);

// ---------- Kepler: the ellipse, and equal areas in equal times ----------
const KE = { cx: 960, cy: 430, a: 470, e: 0.6, T: 9 }; KE.b = KE.a * Math.sqrt(1 - KE.e * KE.e); KE.sun = [KE.cx - KE.a * KE.e, KE.cy];
function keplerPos(M) { let Ec = M; for (let i = 0; i < 8; i++) Ec -= (Ec - KE.e * Math.sin(Ec) - M) / (1 - KE.e * Math.cos(Ec)); return [KE.cx - KE.a * Math.cos(Ec), KE.cy - KE.b * Math.sin(Ec)]; }   // M = 0 at the point nearest the Sun
function sweep(M0, M1, n = 24) { const p = [KE.sun]; for (let i = 0; i <= n; i++) p.push(keplerPos(lerp(M0, M1, i / n))); return p; }
shot('kepler', CUE.kepler, CUE.newton, () => ({ back: stagePlate(41, { sky: SKY_NIGHT, stars: true, fy: 880, floor: ['#1c2238', '#141a2c'] }) }), (g, local, t, S) => {
  const tt = on2(t), D = CUE.newton - CUE.kepler, M = TAU * (t - CUE.kepler) / KE.T + 2.2, dM = TAU / 9;
  g.save(); push(g, local, D, [960, 540, 1.0], [960, 520, 1.06]); plateDraw(g, S.back);
  const orb = []; for (let i = 0; i <= 120; i++) orb.push(keplerPos(TAU * i / 120));
  chalk(g, orb, 4, seg(t, at('kepler', 1, 0.2), at('kepler', 1, 0.55)), CH_B, 3, 0.8);
  const sa = seg(t, at('kepler', 1, 0.62), at('kepler', 1, 0.72));
  if (sa > 0) { fillPts(g, sweep(-dM / 2, dM / 2), css(CH_Y, 0.45 * sa)); fillPts(g, sweep(Math.PI - dM / 2, Math.PI + dM / 2), css(CH_R, 0.5 * sa)); tx(g, 'equal areas in equal times', 990, 440, 40, { a: sa, italic: true, col: CHALK }); }
  fillPts(g, sweep(M - dM, M, 16), css(CHALK, 0.2));
  glow(g, KE.sun[0], KE.sun[1], 150, '#ffd86a', 0.7); fillPts(g, ring(KE.sun[0], KE.sun[1], 34), css('#ffe9a0')); inkLoop(g, ring(KE.sun[0], KE.sun[1], 34), 2.4, { col: css('#c88a2a') });
  tx(g, 'Sun', KE.sun[0], KE.sun[1] + 78, 30, { col: '#ffe9a0', italic: true });
  const pp = keplerPos(M); fillPts(g, ring(pp[0], pp[1], 17), css('#6ab0d8')); inkLoop(g, ring(pp[0], pp[1], 17), 2.4, { col: css('#1c2a44') });
  const fa = seg(t, at('kepler', 2, 0.02), at('kepler', 2, 0.15)), sl = seg(t, at('kepler', 2, 0.32), at('kepler', 2, 0.45)), wa = seg(t, at('kepler', 2, 0.78), at('kepler', 2, 0.9));
  tx(g, 'faster', 430, 250, 40, { a: fa, col: CH_Y, italic: true }); tx(g, 'slower', 1470, 250, 40, { a: sl, col: CH_R, italic: true });
  if (wa > 0) tx(g, 'Why?', 990, 250, 84, { a: wa, col: '#fff6e2', weight: 700, italic: true });
  teacher(g, tt, 'kepler', { x: 200, s: 0.8, look: [0.6, -0.9], point: [330, 560] });
  duo(g, tt, 'grown', { x: [1660, 1790], s: 0.72, look: -0.7, p: { look: [-0.6, -0.9], armL: wa > 0 ? [2.6, 4.4] : undefined }, c: { look: [-0.6, -0.9] } });
  tag(g, t, at('kepler', 1, 0.05), 210, 510, 'Johannes Kepler', '1571 to 1630', { until: LN('kepler', 2).t + 0.3 });
  g.restore();
}, DISS);

// ---------- Newton: the secant that settles into a tangent ----------
const NC = u => [640 + 740 * u, 640 - 440 * u * u], NSL = u => -880 * u / 740;      // the curve of distance against time, and its slope on screen
function lineThrough(g, p, slope, col, w, a = 1) { g.save(); g.beginPath(); g.rect(BOARD.x0 + 8, BOARD.y0 + 8, BOARD.x1 - BOARD.x0 - 16, BOARD.y1 - BOARD.y0 - 16); g.clip(); chalk(g, [[p[0] - 900, p[1] - 900 * slope], [p[0] + 900, p[1] + 900 * slope]], w, 1, col, 8, a); g.restore(); }
shot('newton', CUE.newton, CUE.leibniz, () => ({ back: P_room(51, '#b4a284', '#7a5c44') }), (g, local, t, S) => {
  const tt = on2(t), D = CUE.leibniz - CUE.newton, L2 = (f) => at('newton', 2, f);
  g.save(); push(g, local, D, [960, 540, 1.0], [1000, 500, 1.1]); plateDraw(g, S.back);
  const axa = seg(t, at('newton', 1, 0.45), at('newton', 1, 0.75));
  arrowC(g, [640, 640], [1440, 640], 5, axa, CHALK, 2); arrowC(g, [640, 640], [640, 150], 5, axa, CHALK, 3);
  chalkText(g, 'time', 1340, 690, 38, seg(t, at('newton', 1, 0.7), at('newton', 1, 0.85))); chalkText(g, 'distance', 664, 178, 38, seg(t, at('newton', 1, 0.8), at('newton', 1, 0.95)));
  chalkText(g, 'the method of fluxions', 1010, 170, 40, seg(t, at('newton', 1, 0.78), at('newton', 1, 1.0)), { col: CH_Y, align: 'left' });
  const cv = []; for (let i = 0; i <= 60; i++) cv.push(NC(i / 60)); chalk(g, cv, 7, seg(t, L2(0.0), L2(0.14)), CH_B, 5, 1);
  const uq = kf(t, [[L2(0.26), 0.97], [L2(0.56), 0.46, E.io2]]), merged = t > L2(0.58);
  const up = merged ? kf(t, [[L2(0.74), 0.45], [L2(0.74) + 2.6, 0.86, E.io2], [L2(0.74) + 5.4, 0.25, E.io2], [L2(0.74) + 8, 0.6, E.io2]]) : 0.45, Pp = NC(up);
  if (t > L2(0.16)) { if (!merged) { const Q = NC(uq); lineThrough(g, Pp, (Q[1] - Pp[1]) / (Q[0] - Pp[0]), CHALK, 4, 0.9 * seg(t, L2(0.2), L2(0.26))); fillPts(g, ring(Q[0], Q[1], 12), css(CHALK, seg(t, L2(0.2), L2(0.26)))); }
    else lineThrough(g, Pp, NSL(up), CH_Y, 6, 1);
    fillPts(g, ring(Pp[0], Pp[1], 13), css(merged ? CH_Y : CHALK, seg(t, L2(0.16), L2(0.2)))); }
  const ta_ = seg(t, L2(0.6), L2(0.66)); if (ta_ > 0 && t < L2(0.74)) tx(g, 'tangent', Pp[0] + 150, Pp[1] - 40, 38, { a: ta_ * (1 - seg(t, L2(0.72), L2(0.74))), col: CH_Y, italic: true });
  const sa = seg(t, L2(0.8), L2(0.88)); if (sa > 0) { plaque(g, 1010, 560, 440, 64, 0.5 * sa, '#14201c'); tx(g, 'slope  =  speed', 1230, 606, 44, { a: sa, col: CH_Y, italic: true }); }
  teacher(g, tt, 'newton', { point: t > L2(0.1) ? [400, 540] : null });
  duo(g, tt, 'grown', { c: { smile: 0.8, armR: merged ? [0.5, -1.2] : undefined }, p: { smile: merged ? 0.8 : 0.3 } });
  tag(g, t, at('newton', 1, 0.3), 250, 470, 'Isaac Newton', '1642 to 1727', { until: LN('newton', 2).t + 1 });
  g.restore();
}, DIP);

// ---------- Leibniz: the notation, and the sum of strips ----------
const LV = u => 0.28 + 0.62 * Math.sin(0.25 + 2.5 * u), LG = { x0: 1030, y0: 630, w: 410, h: 380 };
shot('leibniz', CUE.leibniz, CUE.feud, () => ({ back: P_room(52, '#9aa890', '#5a5a48') }), (g, local, t, S) => {
  const tt = on2(t), D = CUE.feud - CUE.leibniz;
  g.save(); push(g, local, D, [960, 540, 1.0], [1000, 500, 1.1]); plateDraw(g, S.back);
  chalkText(g, 'published 1684', 540, 160, 36, seg(t, at('leibniz', 1, 0.75), at('leibniz', 1, 0.95)), { col: CH_G });
  const f1 = seg(t, at('leibniz', 2, 0.36), at('leibniz', 2, 0.62));
  chalkText(g, 'v  =', 560, 330, 100, seg(f1, 0, 0.35)); chalkFrac(g, 'ds', 'dt', 800, 296, 92, seg(f1, 0.3, 1), { col: CH_Y });
  const f2 = seg(t, at('leibniz', 2, 0.8), at('leibniz', 2, 1.0) + 0.3);
  chalkText(g, 's  =', 560, 560, 84, seg(f2, 0, 0.3)); integralSign(g, 762, 532, 170, seg(f2, 0.3, 0.75), CH_Y); chalkText(g, 'v dt', 800, 560, 84, seg(f2, 0.7, 1));
  // the graph of speed against time, and the strips under it
  const ga = seg(t, at('leibniz', 2, 0.85), LN('leibniz', 3).t), G = LG;
  arrowC(g, [G.x0, G.y0], [G.x0 + G.w + 40, G.y0], 4.5, ga, CHALK, 2); arrowC(g, [G.x0, G.y0], [G.x0, G.y0 - G.h - 40], 4.5, ga, CHALK, 3);
  chalkText(g, 't', G.x0 + G.w + 20, G.y0 + 44, 38, ga); chalkText(g, 'v', G.x0 - 40, G.y0 - G.h - 6, 38, ga);
  const st = seg(t, at('leibniz', 3, 0.1), at('leibniz', 3, 0.95)), n = [4, 8, 16, 32, 64][Math.min(4, Math.floor(st * 5))];
  if (t > at('leibniz', 3, 0.02)) for (let i = 0; i < n; i++) { const u0 = i / n, u1 = (i + 1) / n, hh = LV((u0 + u1) / 2) * G.h, r = rectP(G.x0 + u0 * G.w, G.y0 - hh, G.x0 + u1 * G.w, G.y0); fillPts(g, r, css(i % 2 ? CH_B : '#6ab8d8', 0.5)); if (n <= 16) { g.strokeStyle = css(CHALK, 0.8); g.lineWidth = 2; g.strokeRect(r[0][0], r[0][1], G.w / n, hh); } }
  const cv = []; for (let i = 0; i <= 50; i++) cv.push([G.x0 + i / 50 * G.w, G.y0 - LV(i / 50) * G.h]); chalk(g, cv, 6, seg(ga, 0.5, 1), CH_Y, 5, 1);
  if (t > at('leibniz', 3, 0.1)) chalkText(g, n + ' strips', G.x0 + G.w / 2, G.y0 + 56, 36, 1, { align: 'center', col: CH_B });
  teacher(g, tt, 'leibniz', { point: t > at('leibniz', 2, 0.3) ? [400, 520] : null });
  duo(g, tt, 'grown', { c: { smile: 0.9 }, p: { smile: 0.5 } });
  tag(g, t, at('leibniz', 1, 0.25), 250, 470, 'Gottfried Wilhelm Leibniz', '1646 to 1716', { until: LN('leibniz', 2).t + 0.5 });
  g.restore();
}, DISS);

// ---------- the priority quarrel ----------
shot('feud', CUE.feud, CUE.principia, () => ({ back: stagePlate(53, { wall: '#8a7a86', wains: '#5a4650', floor: ['#7a6048', '#5c4636'] }) }), (g, local, t, S) => {
  const tt = on2(t), D = CUE.principia - CUE.feud, turn = tt > at('feud', 1, 0.5), calm = tt > LN('feud', 2).t;
  g.save(); push(g, local, D, [960, 560, 1.0], [960, 540, 1.08]); plateDraw(g, S.back);
  for (let i = 0; i < 9; i++) { const ph = ((t * 0.45 + i / 9) % 1), dir = i % 2 ? 1 : -1, x = 960 + dir * lerp(-300, 300, ph), y = 470 - 190 * Math.sin(Math.PI * ph) + 30 * hash(i, 3), a = Math.sin(Math.PI * ph) * (calm ? 1 - seg(t, LN('feud', 2).t, LN('feud', 2).t + 0.8) : 1);
    if (a > 0.02) { g.save(); g.globalAlpha = a; const m = mat(x, y, t * 3 * dir + i, 1); fillPts(g, xf(rectP(-26, -34, 26, 34), m), css('#f1ead6')); inkLoop(g, xf(rectP(-26, -34, 26, 34), m), 1.8, { col: P.ink, seed: i }); for (let k = 0; k < 4; k++) seam(g, xf([[-16, -20 + k * 12], [16, -20 + k * 12]], m), 1.6, css('#6a5a4a'), k, 0.8); g.restore(); } }
  const Nn = person(g, 560, FY, 0.95, Object.assign({ who: 'newton', flip: turn && !calm, look: [turn && !calm ? 0.2 : 0.8, 0], brow: -0.6, smile: calm ? 0.3 : -0.4, worry: calm ? 0 : -1, blink: blinkAt(tt, 5) }, turn ? CROSS : { reachR: [690, 560 + Math.sin(tt * 9) * 14], bendR: -1 }));
  const Lb = person(g, 1360, FY, 0.95, Object.assign({ who: 'leibniz', flip: !(turn && !calm), look: [turn && !calm ? 0.2 : 0.8, 0], brow: -0.6, smile: calm ? 0.3 : -0.4, worry: calm ? 0 : -1, blink: blinkAt(tt, 6) }, turn ? CROSS : { reachR: [1230, 560 + Math.cos(tt * 9) * 14], bendR: -1 }));
  duo(g, tt, 'grown', { x: [890, 1030], s: 0.74, p: { look: [Math.sin(tt * 2) > 0 ? 0.8 : -0.8, -0.2], worry: calm ? 0 : 1, smile: calm ? 0.6 : -0.2 }, c: { look: [Math.sin(tt * 2) > 0 ? 0.8 : -0.8, -0.2], worry: calm ? 0 : 1, smile: calm ? 0.6 : -0.2 } });
  tag(g, t, CUE.feud + 0.9, 560, Nn.top[1] - 14, 'Newton', null, { until: at('feud', 1, 0.5) }); tag(g, t, CUE.feud + 0.9, 1360, Lb.top[1] - 14, 'Leibniz', null, { until: at('feud', 1, 0.5) });
  tag(g, t, at('feud', 1, 0.5), 960, 250, 'The Royal Society report, 1712', 'for Newton; its president was Newton', { until: LN('feud', 2).t });
  tag(g, t, LN('feud', 2).t + 0.3, 960, 250, 'Two inventors, one calculus', 'each found it independently', { until: CUE.principia - 0.3 });
  g.restore();
}, DISS);
