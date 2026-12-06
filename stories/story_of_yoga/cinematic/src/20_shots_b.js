// ================= योग की कहानी: shots 5 to 8 (Patanjali's eight limbs, hatha yoga, the voyage west, the whole world today) =================
const LIMBS = ['यम', 'नियम', 'आसन', 'प्राणायाम', 'प्रत्याहार', 'धारणा', 'ध्यान', 'समाधि'];

// ---------- 5. Patanjali. He writes by lamplight; a lotus of eight petals opens, and each limb lights as it is named. ----------
shot('sutra', CUE.sutra, CUE.hatha, () => {
  const r = RNG(51);
  const back = makePlate(-200, -200, 2320, 1480, 1.1, g => {
    paintRegion(g, rectP(-200, -200, 2120, 900), '#6a5446', r, { size: 60, dens: 1.2, a: 0.22, cols: ['#6a5446', '#78604e', '#5a463a'], ang: 1.3, angVar: 1.4, stretch: 2.6 });
    for (let y = -160; y < 900; y += 132) for (let x = -200 + ((y / 132 | 0) % 2 ? 110 : 0); x < 2120; x += 220) inkLoop(g, rough(rectP(x, y, x + 216, y + 128), 2.5, x + y | 0, 20), 2.4, { col: '#3a2a22', a: 0.5, seed: x | 0 });
    for (const px of [80, 760, 1820]) { cels(g, rough(rectP(px - 60, -200, px + 60, 900), 2, px, 20), { base: '#8a7260', sh: '#5a463a', sw: 26, L: LIGHT, line: P.ink, lw: 3, seed: px }); slab(g, px - 84, 820, px + 84, 900, '#8a7260', '#5a463a', { sw: 10, seed: px + 1 }); slab(g, px - 84, -40, px + 84, 20, '#8a7260', '#5a463a', { sw: 10, seed: px + 2 }); }
    paintRegion(g, rectP(-200, 900, 2120, 1280), '#4a3a30', r, { size: 46, dens: 1.5, a: 0.3, cols: ['#4a3a30', '#584638', '#3a2c24'], stretch: 4.5, angVar: 0.08 });
    for (let i = 1; i < 5; i++) seam(g, [[-200, 900 + i * i * 16], [900, 902 + i * i * 16], [2120, 900 + i * i * 16]], 1.8, '#2a1c16', 50 + i, 0.5);
    paperOver(g, 2320, 1480, 0.3);
  });
  return { back };
}, (g, local, t, S) => {
  const tt = on2(t), f = x => said(5, x), u = local / (CUE.hatha - CUE.sutra), cx = lerp(900, 1010, E.io2(u)), cy = lerp(560, 530, u), z = lerp(1.02, 1.12, E.io2(u));
  g.save(); layer(g, cx, cy, z, 1); plateDraw(g, S.back);
  // the lotus of eight limbs
  const mx = 1300, my = 480, open = E.out3(seg(tt, f(0.5), f(0.5) + 1.0)), names = i => f(0.62 + i * 0.049);
  if (open > 0) {
    glowDot(g, mx, my, 560 * open, '#ffcf7a', 0.2 * open);
    for (let i = 0; i < 8; i++) { const an = -Math.PI / 2 + i * TAU / 8 + 0.3 * (1 - open), lit = E.out3(seg(tt, names(i), names(i) + 0.35)), R = 330 * open;
      const pet = xf(catmull([[70, 0], [190, -78], [330, 0], [190, 78]], true, 7), mat(mx, my, an, open)), c = mixv('#8a5a4a', '#f2a65a', lit);
      if (lit > 0) glowDot(g, mx + Math.cos(an) * 210, my + Math.sin(an) * 210, 150, '#ffd98a', 0.45 * lit);
      cels(g, pet, { base: mixv(c, '#ffe2a0', lit * 0.4), sh: mixv('#5a3a30', '#c9702a', lit), sw: 12, L: LIGHT, line: P.ink, lw: 3, seed: 10 + i });
      txt(g, LIMBS[i], mx + Math.cos(an) * 212, my + Math.sin(an) * 212, LIMBS[i].length > 6 ? 40 : 50, mixv('#d9c4a8', '#2a1408', lit), open * (0.45 + 0.55 * lit)); }
    cels(g, ring(mx, my, 74 * open, 74 * open, 30), { base: '#ffd36a', sh: '#e0a84a', sw: 8, L: LIGHT, line: P.ink, lw: 3, seed: 4 }); txt(g, 'योग', mx, my + 2, 52 * open, '#2a1408', open);
  }
  // the sage at his low desk, writing on palm leaves
  const br = Math.sin(tt * 1.4), wr = tt < f(0.5) ? 1 : 1 - seg(tt, f(0.5), f(0.5) + 0.5), look = 1 - wr;
  const J = Object.assign({}, POSE.lotus, { elR: [70, -110], haR: [lerp(84, 30 + 26 * Math.sin(tt * 5), wr), lerp(-52, -78, wr)], head: [lerp(0, 6, look), -214] });
  lamp(g, 250, 900, 1.3, tt);
  g.fillStyle = css('#1e1410', 0.35); g.beginPath(); g.ellipse(520, 944, 190, 18, 0, 0, TAU); g.fill();
  fig(g, 520, 940, 1.25, J, { col: PAL.pat, breath: br, eyes: wr > 0.5 ? 'closed' : 'open', L: { lx: -0.9, ly: -0.3 }, headRot: 0.12 * wr - 0.1 * look });
  slab(g, 400, 874, 700, 894, '#8f6c4a', '#614831', { sw: 5, seed: 8 }); for (const lx of [416, 668]) slab(g, lx, 894, lx + 16, 946, '#614831', '#614831', { sw: 0, seed: lx });
  for (let i = 0; i < 3; i++) slab(g, 440 + i * 6, 862 - i * 5, 640 + i * 6, 872 - i * 5, '#e6d6a8', '#b9a878', { sw: 2, lw: 1.6, seed: 20 + i, rough: 0.6 });
  for (let i = 0; i < 5; i++) seam(g, [[460 + i * 34, 856], [460 + i * 34 + 24 * seg(tt, CUE.sutra + 1 + i * 1.1, CUE.sutra + 1.8 + i * 1.1), 855]], 2.2, '#3a2c20', i, 0.85);
  g.restore();
  motes(g, t, 18, 6, [100, 200, 800, 600], '#ffd98a', 0.3);
}, { in: { type: 'dip', dur: 1.2, color: '#1a1410' } });

// ---------- 6. Hatha yoga. On a rock terrace at sunrise a Nath yogi flows through the salute to the sun; his teacher writes in the cave. ----------
const FLOW = ['mountain', 'namaste', 'up', 'fold', 'plank', 'cobra', 'dog', 'fold', 'up', 'namaste'];
shot('hatha', CUE.hatha, CUE.ship, () => {
  const r = RNG(61), ROCK = { lit: '#e2a878', sh: '#9a5f44' };
  const far = makePlate(-300, -300, 2520, 1500, 1, g => {
    g.save(); g.translate(-300, -300); paintSky(g, 2520, 1200, [[0, '#6a8ac0'], [420, '#c8b0b8'], [760, '#ffc890'], [1000, '#ffe6b0']], r, { n: 2400, var: 7 }); g.restore();
    glowDot(g, 1500, 560, 600, '#fff2c4', 0.6); fillPts(g, ring(1500, 560, 84, 84, 40), '#fff8e0');
    stratus(g, 800, 330, 1000, 24, '#e0a898', '#fff0d0', r);
    for (const [x, w, h] of [[200, 800, 420], [1050, 700, 330], [1950, 800, 460]]) peak(g, r, x, 800, w, h, { lit: '#d9a890', sh: '#8a6a80' });
    hills(g, r, 800, 70, '#b08a78', 2);
    paperOver(g, 2520, 1500, 0.3);
  });
  const mid = makePlate(-300, -200, 2520, 1500, 1.1, g => {
    peak(g, r, 120, 900, 900, 860, ROCK, { skew: -0.1 });
    cels(g, rough(catmull([[40, 900], [50, 700], [130, 600], [240, 590], [330, 690], [340, 900]], true, 5), 3, 4, 14), { base: '#3a2420', sh: '#22140f', sw: 20, L: { lx: 0.6, ly: -0.7 }, line: P.ink, lw: 3, seed: 5 });
    paintRegion(g, [[-300, 1300], [-300, 900], [900, 880], [2220, 905], [2220, 1300]], '#c99a70', r, { size: 40, dens: 1.8, a: 0.3, stretch: 4.5, angVar: 0.08, cols: ['#c99a70', '#d9ac80', '#b0825c'] });
    for (let i = 0; i < 9; i++) { const x = -200 + r() * 2300, y = 930 + r() * 300; seam(g, [[x, y], [x + 80 + r() * 160, y + 6], [x + 200 + r() * 200, y - 4]], 2.2, '#8a5f44', i, 0.5); }
    for (const [x, y, s] of [[1700, 905, 1], [1820, 915, 0.7], [640, 900, 0.6]]) cels(g, rough(catmull([[x - 80 * s, y], [x - 50 * s, y - 60 * s], [x + 30 * s, y - 74 * s], [x + 84 * s, y]], true, 5), 2, x, 12), { base: ROCK.lit, sh: ROCK.sh, sw: 14 * s, L: LIGHT, line: P.ink, lw: 2.4, seed: x });
    paperOver(g, 2520, 1500, 0.3);
  });
  return { far, mid };
}, (g, local, t, S) => {
  const tt = on2(t), u = local / (CUE.ship - CUE.hatha), cx = lerp(900, 1010, E.io2(u)), cy = lerp(600, 560, u), z = lerp(1.06, 1.2, E.io2(u));
  g.save(); layer(g, cx, cy, z, 0.35); plateDraw(g, S.far); g.restore();
  g.save(); layer(g, cx, cy, z, 1); plateDraw(g, S.mid);
  // the teacher in the cave mouth, writing by a small lamp
  lamp(g, 262, 880, 0.6, tt); fig(g, 180, 892, 0.5, Object.assign({}, POSE.lotus, { haR: [30 + 20 * Math.sin(tt * 5), -74], elR: [68, -108] }), { col: PAL.nath, L: { lx: 0.8, ly: -0.3 } });
  // the flow
  const step = 1.22, t0 = CUE.hatha + 1.2, keys = FLOW.map((p, i) => [t0 + i * step, p]), J = poseAt(tt, keys, 0.6), idx = clamp(Math.floor((tt - t0) / step), 0, FLOW.length - 1), into = (tt - t0) / step - idx, br = Math.sin(tt * 1.5);
  g.fillStyle = css('#5a3a2a', 0.28); g.beginPath(); g.ellipse(960 + (J.hip[0] + J.neck[0]) * 0.6, 946, 150 + Math.abs(J.neck[0] - J.ftL[0]) * 0.7, 16, 0, 0, TAU); g.fill();
  slab(g, 700, 940, 1260, 952, '#b5532f', '#823a20', { sw: 3, lw: 2, seed: 3, rough: 0.8 });
  const h = fig(g, 1000, 940, 1.3, J, { col: PAL.nath, breath: br });
  // the breath: in as the body opens, out as it folds
  const inh = ['up', 'cobra'].includes(FLOW[idx]), ex = ['fold', 'dog'].includes(FLOW[idx]), ba = (inh || ex) ? Math.sin(clamp(into * 1.2) * Math.PI) : 0;
  if (ba > 0) for (let i = 0; i < 3; i++) { const k = inh ? 1 - clamp(into * 1.2) : clamp(into * 1.2), x0 = h.nose[0] + 20 + i * 8, y0 = h.nose[1] + (i - 1) * 16; ink(g, catmull([[x0 + 10 * k, y0], [x0 + 50 + 60 * k, y0 - 14 + i * 12], [x0 + 110 + 120 * k, y0 + (i - 1) * 40]], false, 8), 6, { col: '#fff8e8', a: 0.75 * ba, t0: 0.2, t1: 0.5, min: 0.2, seed: i }); }
  g.restore();
  motes(g, t, 24, 7, [0, 200, W, 700], '#fff2d4', 0.35, 2.6);
}, { in: { type: 'dip', dur: 1.2, color: '#ffe6b0' } });

// ---------- 7. The voyage west. A steamship crosses an evening sea; a book opens above it: Raja Yoga, 1896. ----------
function steamer(g, x, y, s, t) {
  const T = p => xf(p, mat(x, y + 5 * Math.sin(t * 1.3), 0.012 * Math.sin(t * 1.1), s)), c = (pts, base, sh, seed, sw = 8) => cels(g, T(pts), { base, sh, sw: sw * s, L: LIGHT, line: P.ink, lw: Math.max(1.4, 2.8 * s), seed });
  for (const mx of [-250, 250]) { ink(g, T([[mx, -60], [mx, -230], [mx, -330]]), 7 * s, { col: '#3a2c24', t0: 0.02, t1: 0.3, min: 0.5 }); ink(g, T([[mx, -320], [mx + 150, -90], [mx + 200, -64]]), 2 * s, { col: '#3a2c24', a: 0.7 }); }
  for (const fx of [-70, 60]) { c(rectP(fx - 28, -220, fx + 28, -96), '#c9553f', '#96392a', fx + 90); c(rectP(fx - 30, -232, fx + 30, -206), '#2a2424', '#2a2424', fx + 95, 0);
    for (let i = 0; i < 6; i++) { const k = (t * 0.22 + i / 6) % 1, p = T([[fx - 180 * k - 40 * k * k, -240 - 150 * k]])[0]; g.fillStyle = css('#4a4450', 0.4 * (1 - k)); g.beginPath(); g.arc(p[0], p[1], (22 + 60 * k) * s, 0, TAU); g.fill(); } }
  c(rectP(-190, -100, 170, -52), '#f1e7cf', '#c2b594', 5); for (let i = 0; i < 9; i++) fillPts(g, T(ring(-160 + i * 38, -76, 7, 7, 10)), '#3a4a60');
  c(catmull([[-360, -56], [380, -56], [330, 30], [-300, 30], [-340, -10]], true, 3), '#34303a', '#1e1c24', 6, 14); c(rectP(-352, -62, 372, -48), '#f1e7cf', '#c2b594', 7, 0);
  fig(g, T([[320, -58]])[0][0], T([[320, -58]])[0][1], 0.17 * s, POSE.stand, { col: Object.assign({}, PAL.sage, { cloth: '#e2873a', top: '#e2873a', topSh: '#b5622a', long: true, hair: '#e2873a', hairSh: '#b5622a', beard: false }) });
}
shot('ship', CUE.ship, CUE.kinds, () => {
  const r = RNG(71);
  const far = makePlate(-300, -300, 2520, 1500, 1, g => {
    g.save(); g.translate(-300, -300); paintSky(g, 2520, 960, [[0, '#3a4a8a'], [380, '#8a6aa0'], [680, '#f08a70'], [900, '#ffd08a']], r, { n: 2400, var: 7 }); g.restore();
    glowDot(g, 1500, 640, 520, '#ffe6a0', 0.6); fillPts(g, ring(1500, 652, 90, 90, 40), '#fff2c4');
    cumulus(g, 520, 300, 720, 170, { sh: '#7a5a8a', mid: '#c98a98', lit: '#ffc8a0', hi: '#ffe6c0', base: '#6a4a7a' }, r, { n: 8 }); cumulus(g, 1900, 380, 480, 110, { sh: '#7a5a8a', mid: '#c98a98', lit: '#ffc8a0', hi: '#ffe6c0', base: '#6a4a7a' }, r, { n: 5 });
    paintRegion(g, rectP(-300, 660, 2220, 1200), '#3f6f98', r, { size: 30, dens: 2.4, stretch: 7, angVar: 0.04, a: 0.3, colAt: (x, y, rr) => jit(stopsAt([[660, '#ffc890'], [740, '#7a8ab0'], [900, '#3f6f98'], [1200, '#22486e']], y), rr, 10) });
    paperOver(g, 2520, 1500, 0.3);
  });
  return { far };
}, (g, local, t, S) => {
  const tt = on2(t), f = x => said(7, x), u = local / (CUE.kinds - CUE.ship), cx = lerp(900, 1000, u), z = lerp(1.04, 1.12, E.io2(u));
  g.save(); layer(g, cx, 540, z, 0.4); plateDraw(g, S.far); g.restore();
  g.save(); layer(g, cx, 540, z, 1);
  const wave = (y, sp, a, w, n, col) => { for (let i = 0; i < n; i++) { const x = ((i * 2600 / n + t * sp) % 2600) - 340, yy = y + 8 * Math.sin(t * 1.2 + i * 1.7); ink(g, catmull([[x, yy], [x + w * 0.5, yy - 7], [x + w, yy]], false, 5), 4, { col, a, seed: i }); } };
  wave(760, 14, 0.5, 90, 16, '#ffe6c0'); wave(820, 22, 0.5, 130, 14, '#dfe6f0');
  steamer(g, lerp(520, 1180, u), 900, 1.0, tt);
  g.fillStyle = css('#22486e', 0.9); g.fillRect(-300, 922, 2520, 400);
  wave(930, 40, 0.6, 180, 12, '#dfe6f0'); wave(1000, 60, 0.55, 240, 10, '#c8d8e8'); wave(1060, 84, 0.5, 300, 8, '#c8d8e8');
  g.restore();
  // the book
  const b = E.out3(seg(tt, f(0.42), f(0.42) + 0.7)), bx = 1330, by = 330 - 14 * Math.sin(t * 1.1);
  if (b > 0) { g.save(); g.translate(bx, by); g.scale(b, b); g.rotate(-0.05); glowDot(g, 0, 0, 420, '#ffe6a0', 0.35);
    for (const k of [-1, 1]) cels(g, rough(catmull([[0, -120], [k * 120, -150], [k * 250, -128], [k * 250, 110], [k * 120, 92], [0, 122]], true, 4), 1.5, 4 + k, 12), { base: '#fbf4e2', sh: '#d9ccac', sw: 14, L: LIGHT, line: P.ink, lw: 3.4, seed: 5 + k });
    txt(g, 'राजयोग', -126, -16, 62, '#2a1610'); txt(g, '1896', 126, -16, 68, '#b3402a', 1, { font: 'Georgia, serif' });
    for (let i = 0; i < 3; i++) { seam(g, [[-210, 40 + i * 20], [-40, 36 + i * 20]], 2.4, '#8a7a5c', i, 0.7); seam(g, [[44, 40 + i * 20], [214, 44 + i * 20]], 2.4, '#8a7a5c', i + 4, 0.7); }
    g.restore(); }
}, { in: { type: 'dissolve', dur: 1.2 } });

// ---------- 7b. The many kinds of practice: six postures, the breath and the still mind, each shown as it is named. ----------
const KINDS = [['ताड़ासन', 'stand'], ['वृक्षासन', 'tree'], ['वीरभद्रासन', 'warrior'], ['भुजंगासन', 'cobra'], ['अधोमुख श्वानासन', 'dog'], ['पद्मासन', 'lotus'], ['प्राणायाम', 'breath'], ['ध्यान', 'still']];
shot('kinds', CUE.kinds, CUE.world, () => {
  const r = RNG(75);
  const back = makePlate(0, 0, 1920, 1080, 1, g => {
    paintSky(g, 1920, 1080, [[0, '#f6d9a0'], [520, '#fbe9c4'], [1080, '#f3cf98']], r, { n: 2200, var: 6 });
    glowDot(g, 960, 520, 900, '#fff6dc', 0.6);
    for (let i = 0; i < 16; i++) { const a = i / 16 * TAU; ink(g, [pol([960, 520], a, 380), pol([960, 520], a + 0.02, 700), pol([960, 520], a, 1100)], 26, { col: '#f0b860', a: 0.16, t0: 0.3, t1: 0.6, min: 0.2, seed: i }); }
    paperOver(g, 1920, 1080, 0.3);
  });
  return { back };
}, (g, local, t, S) => {
  const tt = on2(t), L8 = NAR(8), txt8 = B.narration[8].text, when = w => L8.t + L8.d * (txt8.indexOf(w) / txt8.length);
  plateDraw(g, S.back);
  const T0 = KINDS.map(k => when(k[0]) - 0.15);
  const ti = Math.min(seg(tt, CUE.kinds + 0.7, CUE.kinds + 1.3), 1 - seg(tt, T0[0] - 0.7, T0[0] - 0.2)); if (ti > 0) { txt(g, 'योग के अभ्यास', 960, 430 - 14 * E.out3(ti), 150, '#3a2416', ti, { edge: '#fff6dc' }); txt(g, 'कई तरह के', 960, 560, 62, '#b3562a', ti, { edge: '#fff6dc' }); }
  KINDS.forEach(([name, pose], i) => {
    const k = E.out3(seg(tt, T0[i], T0[i] + 0.45)); if (k <= 0) return;
    const cx = 250 + (i % 4) * 474, fy = (i < 4 ? 372 : 742) + 30 * (1 - k), now = tt >= T0[i] && (i === 7 || tt < T0[i + 1]) ? 1 : 0, col = i === 5 ? PAL.sage : modern(i + 1), br = Math.sin(tt * 1.6 + i);
    g.save(); g.globalAlpha = k;
    glowDot(g, cx, fy - 150, 250, '#ffffff', 0.5 * now);
    const side = pose === 'cobra' || pose === 'dog', sit = pose === 'lotus' || pose === 'breath' || pose === 'still', sc = sit ? 0.95 : side ? 0.82 : 0.76;
    slab(g, cx - (side ? 190 : 110), fy - 2, cx + (side ? 190 : 110), fy + 9, col.top || '#e2873a', col.topSh || '#b5622a', { sw: 3, lw: 2, seed: i, rough: 0.8 });
    let J = POSE[sit ? 'lotus' : pose];
    if (pose !== 'stand' && !sit) J = poseAt(tt, [[0, side ? 'plank' : 'stand'], [T0[i] + 0.75, pose]], 0.55);
    if (pose === 'breath') J = Object.assign({}, POSE.lotus, { elR: [58, -150], haR: [12, -206] });
    if (pose === 'still') glowDot(g, cx, fy - 200 * sc, 190 + 14 * br, '#ffd36a', 0.55);
    const h = fig(g, cx + (side ? -20 : 0), fy, sc, J, { col, breath: br });
    if (pose === 'breath') for (let j = 0; j < 3; j++) { const q = (tt * 0.45 + j / 3) % 1, x0 = h.head[0] - 30; ink(g, catmull([[x0 - 20 * q, h.head[1] + 14], [x0 - 60 - 60 * q, h.head[1] + 4 + j * 10], [x0 - 110 - 110 * q, h.head[1] + (j - 1) * 34]], false, 8), 6, { col: '#7fb0c8', a: 0.8 * Math.sin(q * Math.PI), t0: 0.2, t1: 0.5, min: 0.2, seed: j }); }
    txt(g, name, cx, fy + 52, name.length > 12 ? 40 : 46, '#3a2416', 1, { edge: '#fff6dc' });
    g.restore();
  });
}, { in: { type: 'dip', dur: 1.0, color: '#fff0c8' } });

// ---------- 8. Today. A park at sunrise in real 3D: the camera rises over people of every kind, each in a pose of their own. ----------
const CROWD = (() => { const r = RNG(81), out = [], poses = ['tree', 'warrior', 'reach', 'lotus', 'tree', 'reach', 'warrior', 'lotus', 'stand'];
  for (let row = 0; row < 5; row++) for (let c = 0; c < 5 + row; c++) { const i = out.length; out.push({ p: [(c - (4 + row) / 2) * 2.9 + (r() - 0.5) * 0.6, 0, 3 + row * 3.2 + (r() - 0.5) * 0.8], pose: poses[(i * 3 + row) % poses.length], col: i % 7 === 3 ? PAL.sage : modern(i), flip: r() < 0.5, ph: r() * 6, sc: 0.9 + 0.18 * r() }); }
  return out; })();
shot('world', CUE.world, DUR, () => {
  const r = RNG(82);
  const far = makePlate(-300, -500, 2520, 1700, 1, g => {
    g.save(); g.translate(-300, -500); paintSky(g, 2520, 1700, [[0, '#4a6ab0'], [500, '#9ab0d8'], [900, '#ffc8a0'], [1150, '#ffe6b0'], [1700, '#fff0c8']], r, { n: 3200, var: 7 }); g.restore();
    glowDot(g, 960, 560, 640, '#fff2c4', 0.7); fillPts(g, ring(960, 560, 100, 100, 44), '#fff8e0');
    const cl = { sh: '#b08aa8', mid: '#f0b8a8', lit: '#ffe6c0', hi: '#fff8e8', base: '#9a7a9c' }; cumulus(g, 380, 250, 640, 150, cl, r, { n: 7 }); cumulus(g, 1680, 180, 560, 130, cl, r, { n: 6 });
    paperOver(g, 2520, 1700, 0.3);
  });
  const hillsP = makePlate(-400, -200, 2720, 800, 1, g => { hills(g, r, 300, 120, '#a8b0c0', 1, -400, 2320, 600); hills(g, r, 360, 90, '#8fa890', 2, -400, 2320, 600);
    for (let i = 0; i < 18; i++) crown(g, -360 + i * 150 + r() * 70, 380 + r() * 26, 80 + r() * 50, 60 + r() * 30, ['#3f6a44', '#568452', '#78a862', '#a4cc7a'], r, { haze: '#ffe6c0', hazeAmt: 0.2 }); paintRegion(g, rectP(-400, 400, 2320, 600), '#8fb86a', r, { size: 30, dens: 1.5, a: 0.25, cols: ['#8fb86a', '#a4cc7a'] }); paperOver(g, 2720, 800, 0.3); });
  return { far, hillsP };
}, (g, local, t, S) => {
  const tt = on2(t), u = E.io2(seg(t, CUE.world, said(10, 1) + 2)), pos = lerp3([0.6, 1.5, -2.6], [0, 3.3, -3.6], u), at = lerp3([0, 1.2, 8], [0, 1.6, 9], u), Pj = cam3(pos, at, 1150);
  const hz = Pj([pos[0], 0, pos[2] + 3000])[1];
  g.save(); g.translate(0, (hz - 560) * 0.5); plateDraw(g, S.far); g.restore();
  g.save(); g.translate(0, hz - 400); plateDraw(g, S.hillsP); g.restore();
  g.fillStyle = '#8fb86a'; g.fillRect(0, hz + 180, W, H);
  const gr = g.createLinearGradient(0, hz, 0, H); gr.addColorStop(0, css('#a4cc7a', 0)); gr.addColorStop(1, css('#5f8f52', 0.55)); g.fillStyle = gr; g.fillRect(0, hz, W, H - hz);
  for (let i = 0; i < 260; i++) { const q = Pj([(hash(i, 1) - 0.5) * 34, 0, 1 + hash(i, 2) * 22]); if (!q) continue; const hgt = q[2] * 0.16; ink(g, [[q[0], q[1]], [q[0] + hgt * 0.2, q[1] - hgt * 0.6], [q[0] + hgt * 0.5 * (hash(i, 3) - 0.3), q[1] - hgt]], Math.max(1.2, q[2] * 0.02), { col: ['#5f8f52', '#78a862', '#c4d87a'][i % 3], a: 0.85, t0: 0, t1: 0.9, seed: i }); }
  const tRise = CUE['world-say1'] + 0.8, tOwn = tRise + 2.2;
  CROWD.map(c => [c, Pj(c.p)]).filter(e => e[1]).sort((a, b) => b[1][3] - a[1][3]).forEach(([c, q], n) => {
    const s = q[2] / 241 * c.sc, J = poseAt(tt - (c.ph % 0.5), [[0, 'stand'], [tRise, 'reach'], [tOwn, c.pose]], 0.7), mat3 = proj(Pj, [[c.p[0] - 0.45, 0.01, c.p[2] - 1.0], [c.p[0] + 0.45, 0.01, c.p[2] - 1.0], [c.p[0] + 0.45, 0.01, c.p[2] + 1.0], [c.p[0] - 0.45, 0.01, c.p[2] + 1.0]]);
    if (mat3) cels(g, mat3, { base: c.col.top || '#e2873a', sh: c.col.topSh || '#b5622a', sw: 0, line: P.ink, lw: Math.max(1, q[2] * 0.012), la: 0.7, seed: n });
    g.fillStyle = css('#3a5a3a', 0.25); g.beginPath(); g.ellipse(q[0], q[1], 70 * s * 2, 12 * s * 2, 0, 0, TAU); g.fill();
    fig(g, q[0], q[1], s, J, { col: c.col, flip: c.flip, breath: Math.sin(tt * 1.4 + c.ph) });
  });
  motes(g, t, 30, 9, [0, 100, W, 800], '#fff6d8', 0.4, 3);
}, { in: { type: 'dip', dur: 1.4, color: '#fff0c8' } });
