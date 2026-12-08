// ================= Mathematics or Music?: shots 1 to 5 (the hill, the definition, the wall of symbols, the cradle, the festival) =================
function overlay(g, t) {
  // the opening title
  const o = Math.min(seg(t, 0.3, 1.1), 1 - seg(t, said(1, 0) - 0.7, said(1, 0) + 0.1));
  if (o > 0) { caption(g, 'Mathematics or Music?', { y: 230, size: 108, weight: 600, a: o }); caption(g, 'Which one is the universal language?', { y: 304, size: 42, italic: true, a: o * 0.95 }); }
  const c0 = said(1, 0) + 0.3, a = Math.min(seg(t, c0, c0 + 0.7), 1 - seg(t, CUE.define - 1.0, CUE.define - 0.3));
  if (a > 0) { caption(g, 'Ravi Kashyap, “The Universal Language: Mathematics or Music?”', { x: 96, y: 118, align: 'left', size: 44, weight: 600, a }); caption(g, 'a paper dated 6 October 2021', { x: 99, y: 162, align: 'left', size: 28, italic: true, a: a * 0.92 }); }
  const e = seg(t, said(28, 1) + 1.0, said(28, 1) + 2.2);
  if (e > 0) { caption(g, 'Mathematics or Music?', { y: 230, size: 96, weight: 600, a: e }); caption(g, 'after the paper by Ravi Kashyap, “The Universal Language: Mathematics or Music?” (2021)', { y: 292, size: 32, italic: true, a: e * 0.92, maxW: 1700 }); }
}
// a costume moved toward a tint (night, shadow): only its colours change
const tintC = (C, col, amt) => { const o = {}; for (const k in C) o[k] = typeof C[k] === 'string' && C[k][0] === '#' ? mixv(C[k], col, amt) : C[k]; return o; };
// notes that leave an instrument and drift up on the air, one for every pluck
function notesRise(g, t, plucks, src, s, o = {}) {
  plucks.forEach((tp, i) => { const age = t - tp; if (age < 0 || age > 3.6) return; const dx = (o.dx ?? 34) * age + 16 * Math.sin(age * 2.1 + i * 1.7), dy = -(o.dy ?? 62) * age - 8 * age * age * (o.lift ?? 1);
    noteP(g, src[0] + dx * s, src[1] + dy * s, s * (0.55 + 0.12 * (i % 3)) * (0.5 + 0.5 * E.out3(clamp(age * 3))), o.col || '#fff2c8', Math.min(1, age * 4) * (1 - seg(age, 2.3, 3.6)) * (o.a ?? 0.95), 0.25 * Math.sin(age * 1.6 + i), i % 3 === 0 ? 2 : 1); });
}
// Nilo with his lute. Returns his hands and where the notes leave from.
function niloPlays(g, x, y, s, t, plucks, o = {}) {
  const tt = on2(t), pl = pulse(plucks, tt, 9), playing = count(plucks, t) > 0, lp = [x + (o.seat ? 2 : 6) * s, y - ((o.seat ?? 0) + (o.seat ? 74 : 92)) * s], rot = o.rot ?? -0.5, ls = s * 0.9, C = o.C || NILO;
  const h = person(g, x, y, s, C, Object.assign({ sit: 1, seat: o.seat ?? 0, bob: -3 * pl, tilt: 0.05 * Math.sin(tt * 1.4) + 0.04 * pl, happy: playing && !o.eyes, smile: 0.6, blink: blinkAt(tt, 2), look: o.look, line: o.line,
    mid: () => lute(g, lp[0], lp[1], ls, rot, { vib: pulse(plucks, t, 3), ph: t }), reachL: (p => [p[0] + 5 * pl * s, p[1] - 9 * pl * s])(lutePt(lp[0], lp[1], ls, rot, 0.13)), reachR: lutePt(lp[0], lp[1], ls, rot, 0.66) }, o.pose));
  h.src = lutePt(lp[0], lp[1], ls, rot, 0.1); return h;
}

// ---------- 1. The hill at dawn. Asha chalks numbers on her slate; under the old tree Nilo begins to play, and she looks up. ----------
const HILL = { asha: [742, hillY(742) + 6], nilo: [1088, hillY(1088) + 12], slate: [806, 588, 150, 108], s: 0.6 };
const P1 = beatsIn(said(1, 0.52), CUE.define - 0.3, TEMPO.tune);
shot('hill', CUE.hill, CUE.define, () => ({ bg: hillPlate('dawn') }), (g, local, t, S) => {
  const tt = on2(t), u = seg(t, CUE.hill, CUE.define), z = lerp(1.08, 1.3, E.io2(u)), H1 = HILL, s = H1.s, [sx, sy, sw, sh] = H1.slate;
  g.save(); cam(g, lerp(960, 985, u), lerp(545, 600, u), z); plateDraw(g, S.bg);
  slateP(g, sx, sy, sw, sh, hillY(sx + sw / 2) + 8);
  const wr = seg(tt, 1.0, 6.4), heard = E.out3(seg(tt, P1[0] + 0.2, P1[0] + 0.8));
  chalkText(g, '1  2  3', sx + 20, sy + 46, 34, wr * 2, CHALK, 0.94, { upright: true }); chalkText(g, '4  5  6', sx + 20, sy + 92, 34, wr * 2 - 1, CHALK, 0.94, { upright: true });
  const wx = sx + 24 + ((wr * 2) % 1) * 100, wy = sy + (wr < 0.5 ? 40 : 86) + 4 * Math.sin(tt * 14), writing = wr > 0 && wr < 1;
  person(g, H1.asha[0], H1.asha[1], s, ASHA, { reachR: writing ? [wx, wy] : null, armR: [lerp(0.2, 1.1, heard), lerp(-0.4, 1.3, heard)], bendR: -1, look: [lerp(0.9, 1, heard), lerp(0.3, 0, heard)], tilt: 0.1 * heard, brow: 0.8 * heard, smile: 0.4 + 0.5 * heard, blink: blinkAt(tt, 1), sway: 0.3 * Math.sin(t * 0.8) });
  const h = niloPlays(g, H1.nilo[0], H1.nilo[1], s, t, P1, { look: [-0.9, 0] });
  notesRise(g, t, P1, h.src, s * 1.5, { dx: -20, dy: 70 });
  g.restore();
});

// ---------- 2. The definition. A big slate under the tree; Asha points to each line as it is written. ----------
function closePlate() {
  const r = RNG(71), X0 = -340, Y0 = -240, PW = 3400, PH = 1560, Tm = TIMES.morning, greens = ['#3d6a44', '#588a50', '#7dae60', '#a8cf7a'], gy = x => 806 + 10 * n1(x * 0.004, 7);
  return makePlate(X0, Y0, PW, PH, 1.1, g => {
    g.save(); g.translate(X0, Y0); paintSky(g, PW, 1200, Tm.sky.map(([y, c]) => [y + 240, c]), r, { n: 1700, var: 7 }); g.restore();
    cumulus(g, 250, 300, 560, 160, Tm.cloud, r, { n: 6 }); cumulus(g, 1230, 130, 380, 100, Tm.cloud, r, { n: 5 }); cumulus(g, 1900, 420, 420, 110, Tm.cloud, r, { n: 5 }); cumulus(g, 2800, 240, 500, 140, Tm.cloud, r, { n: 6 });
    paintRegion(g, catmull([[X0, 720], [200, 660], [700, 700], [1200, 650], [1700, 690], [2300, 640], [3060, 700], [3060, 1000], [X0, 1000]], true, 6), '#9ab8c0', r, { size: 54, dens: 1.2, a: 0.22, stretch: 3, cols: ['#9ab8c0', '#a9c4c2'] });
    paintRegion(g, catmull([[X0, 780], [300, 742], [900, 764], [1500, 736], [2100, 760], [3060, 730], [3060, 1000], [X0, 1000]], true, 6), '#86ae84', r, { size: 46, dens: 1.3, a: 0.25, stretch: 3, cols: ['#86ae84', '#98bc8c'] });
    for (let i = 0; i < 10; i++) crown(g, X0 + i * 340 + r() * 160, 752 + r() * 18, 70 + r() * 60, 34 + r() * 16, greens, r, { lumps: 4, haze: Tm.far, hazeAmt: 0.4 });
    hazeBand(g, X0, X0 + PW, 786, 50, '#f6f2e2', 0.16, r);
    const top = []; for (let x = X0; x <= X0 + PW; x += 50) top.push([x, gy(x)]);
    paintRegion(g, top.concat([[X0 + PW, Y0 + PH], [X0, Y0 + PH]]), '#6c9c56', r, { size: 50, dens: 1.7, a: 0.3, stretch: 3.2, angVar: 0.35, colAt: (x, y, rr) => jit(mixv('#8cb866', '#4c7a44', clamp((y - 806) / 330)), rr, 12) });
    for (let i = 0; i < 180; i++) { const x = X0 + r() * PW, y = gy(x) + 16 + r() * 300; dab(g, x, y, 6 + r() * 5, 5 + r() * 3, r() * 3, ['#f6f0d8', '#f2c94c', '#e88a8a', '#c8b4e8'][i % 4], 0.85, r); }
    blades(g, X0, X0 + PW, gy, 1100, r, ['#7aa85e', '#9cc474', '#588a50'], 30, { depth: 16 });
    tree(g, 2420, 872, 1150, 170, greens, r, { lean: -0.03, limbs: 4, lumps: 12, crownR: 540, crownY: 0.84 });
    g.save(); g.globalCompositeOperation = 'multiply'; fillPts(g, ring(2200, 900, 760, 70, 40), css('#5a7a5a', 0.45)); g.restore();
    // the fallen log they sit on
    cels(g, rough(catmull([[1500, 800], [1560, 782], [2150, 786], [2200, 806], [2196, 846], [2140, 862], [1560, 860], [1504, 842]], true, 6), 2, 5, 12), { base: '#9a7048', sh: '#6a4a2e', sw: 22, L: LIGHT, line: '#3a2418', lw: 3, seed: 6, la: 0.8,
      after: gg => { for (let i = 0; i < 9; i++) seam(gg, catmull([[1540 + i * 70, 800 + (i % 3) * 14], [1600 + i * 70, 806 + (i % 2) * 20], [1680 + i * 70, 800 + (i % 3) * 12]], false, 5), 2.4, '#5a3c24', 30 + i, 0.6); fillPts(gg, ring(1528, 822, 22, 30, 16), css('#c8a070')); fillPts(gg, ring(1528, 822, 10, 14, 12), css('#a88050')); } });
    blades(g, 1480, 2240, x => 852, 120, r, ['#6a9a52', '#88b468'], 30, { depth: 20 });
    blades(g, X0, X0 + PW, x => gy(x) + 150 + 60 * n1(x * 0.01, 4), 520, r, ['#6a9a52', '#88b468', '#4c7a44'], 40, { depth: 240 });
    paperOver(g, PW, PH, 0.3);
  });
}
const DEF = { x0: 640, y0: 150, w: 860, h: 580, lines: [['shares any idea', 392], ['enjoyed by many', 508], ['easy to use', 624]] };
const DT = [said(2, 0.62), said(3, 0.2), said(3, 0.74)];                      // when each line of the definition is written
shot('define', CUE.define, CUE.symbols, () => ({ bg: closePlate() }), (g, local, t, S) => {
  const tt = on2(t), u = seg(t, CUE.define, CUE.symbols), D = DEF;
  g.save(); cam(g, lerp(900, 930, u), lerp(540, 532, u), lerp(1.0, 1.045, u)); plateDraw(g, S.bg);
  slateP(g, D.x0, D.y0, D.w, D.h, 856);
  const th = said(2, 0.14); chalkText(g, 'a universal language', D.x0 + D.w / 2, 262, 66, seg(tt, th, th + 1.3), CHALK, 0.95, { align: 'center' }); chalk(g, [[D.x0 + 130, 290], [D.x0 + D.w / 2, 296], [D.x0 + D.w - 130, 288]], 5, seg(tt, th + 1.2, th + 1.8));
  let cur = -1; D.lines.forEach(([s, y], i) => { const p = seg(tt, DT[i], DT[i] + 1.0); if (tt >= DT[i] - 0.5) cur = i; fillPts(g, ring(D.x0 + 96, y - 20, 9 * Math.min(1, p * 4), 9 * Math.min(1, p * 4), 12), css(GOLD, 0.95 * Math.min(1, p * 4))); chalkText(g, s, D.x0 + 140, y, 70, p); tick(g, D.x0 + D.w - 110, y - 22, 1.5, seg(tt, DT[i] + 1.1, DT[i] + 1.5)); });
  const done = E.io2(seg(tt, DT[2] + 1.8, DT[2] + 2.4)), ty = cur < 0 ? 262 : D.lines[cur][1] - 20, py = kf(tt, [[th - 0.4, 300], [th + 0.2, 262, E.out3], [DT[0] - 0.5, 262], [DT[0], 372, E.out3], [DT[1] - 0.5, 372], [DT[1], 488, E.out3], [DT[2] - 0.5, 488], [DT[2], 604, E.out3]]);
  const hand = [lerp(562, 520, done), lerp(py * 0.45 + 330, 700, done)], tip = [lerp(D.x0 + 62, 600, done), lerp(py, 560, done)];
  ink(g, [hand, [(hand[0] + tip[0]) / 2, (hand[1] + tip[1]) / 2 - 3], tip], 9, { col: '#8a6240', t0: 0.02, t1: 0.35, min: 0.5, seed: 4 });
  person(g, 436, 884, 1.3, ASHA, { reachR: hand, bendR: -1, look: [lerp(0.9, 0, done), lerp((py - 440) / 300, 0, done)], tilt: lerp(0.07, -0.04, done), smile: 0.5 + 0.4 * done, happy: done > 0.6, brow: 0.3, blink: blinkAt(tt, 1), sway: 0.3 * Math.sin(t * 0.7) });
  g.restore();
});

// ---------- 3. The wall of symbols. Asha is at home in them; a grown man with a basket is not. ----------
const SYM = [['∑', 860, 250, 120, -0.08, 0], ['π', 1120, 210, 110, 0.06, 0], ['√', 980, 420, 130, 0.04, 0], ['∞', 1600, 250, 120, -0.05, 0], ['x²', 800, 560, 96, 0.07, 0], ['≠', 1700, 520, 104, 0.05, 0], ['Δ', 220, 240, 110, -0.06, 0], ['÷', 1180, 640, 96, 0.04, 0],
  ['∫', 1290, 330, 150, 0.05, 1], ['θ', 250, 470, 96, 0.08, 1], ['f(x)', 1010, 660, 84, -0.05, 1], ['≤', 1540, 660, 100, -0.04, 1], ['n!', 760, 180, 84, 0.06, 1], ['∂', 250, 650, 110, 0.08, 1],
  ['λ', 1760, 150, 96, -0.1, 2], ['dy/dx', 1560, 130, 76, 0.05, 2], ['≈', 1140, 480, 100, -0.06, 2], ['∏', 1800, 370, 110, 0.07, 2], ['∴', 1280, 150, 90, 0.05, 2], ['±', 1640, 400, 96, -0.07, 2], ['%', 900, 700, 84, 0.09, 2], ['∈', 1350, 560, 96, -0.05, 2], ['Σx', 1780, 660, 80, 0.04, 2], ['{ }', 660, 690, 84, 0.06, 2]];
const symT = (i, grp) => grp === 0 ? CUE.symbols - 9 : grp === 1 ? said(4, 0.2) + (i - 8) * 0.75 : said(5, 0.02) + (i - 14) * 0.3;
shot('symbols', CUE.symbols, CUE.cradle, () => {
  const r = RNG(83);
  return { bg: makePlate(-260, -180, 2440, 1440, 1.15, g => {
    paintRegion(g, rectP(-260, 90, 2180, 806), '#2f4b4c', r, { size: 60, dens: 1.5, a: 0.24, cols: ['#2f4b4c', '#36585a', '#284244', '#3d6060'], stretch: 2.6, angVar: 1.2 });
    for (let i = 0; i < 26; i++) { const x = -240 + r() * 2400, y = 110 + r() * 660; paintRegion(g, scallop(x, y, 30 + r() * 70, i, 6, 0.6), '#3f6462', r, { size: 26, dens: 1.2, a: 0.16, cols: ['#3f6462', '#4a7270'] }); }
    for (let i = 0; i < 7; i++) { const x = -200 + r() * 2300, y = 110 + r() * 300; seam(g, catmull([[x, y], [x + 10 - r() * 30, y + 90], [x - 14 + r() * 40, y + 170 + r() * 80]], false, 6), 2.2, '#1c2e30', i, 0.6); }
    for (let i = 0; i < 60; i++) dab(g, -240 + r() * 2400, 120 + r() * 660, 60 + r() * 120, 8 + r() * 14, (r() - 0.5) * 0.4, '#dfe6dc', 0.05 + 0.04 * r(), r);                     // old chalk dust, wiped away
    paintRegion(g, rectP(-260, -180, 2180, 46), '#b9553c', r, { size: 30, dens: 2, a: 0.3, cols: ['#b9553c', '#a8483a', '#c96a4a', '#8a3a2c'], stretch: 2 });
    for (let i = 0; i < 44; i++) cels(g, catmull([[-250 + i * 56, 10], [-222 + i * 56, 50 + (i % 3) * 3], [-194 + i * 56, 10]], true, 4), { base: jit('#b9553c', r, 26), sh: '#8a3a2c', sw: 5, L: LIGHT, line: '#5a2a20', lw: 1.6, seed: i, la: 0.7 });
    slab(g, -260, 46, 2180, 96, '#8a6240', '#5e4028', { sw: 8, lw: 2.4, seed: 4, rough: 1.2 });
    paintRegion(g, rectP(-260, 800, 2180, 1260), '#cfae7e', r, { size: 44, dens: 1.5, a: 0.28, cols: ['#cfae7e', '#d9bb8c', '#bf9c6c'], stretch: 4, angVar: 0.12 });
    for (let i = 0; i < 150; i++) { const x = -250 + r() * 2420; dab(g, x, 800 + gauss(r) * 7, 20 + r() * 40, 8 + r() * 9, (r() - 0.5) * 0.3, r() < 0.6 ? '#5a8a52' : '#3d6a44', 0.6, r); }
    g.save(); g.globalCompositeOperation = 'multiply'; fillPts(g, rectP(-260, 96, 2180, 150), css('#5a6a7a', 0.45)); fillPts(g, rectP(-260, 800, 2180, 830), css('#7a6a6a', 0.35)); g.restore();
    g.save(); g.globalCompositeOperation = 'soft-light'; fillPts(g, [[-260, 150], [1300, 150], [700, 806], [-260, 806]], css(P.sun, 0.42)); fillPts(g, [[700, 806], [-260, 806], [-260, 1260], [300, 1260]], css(P.sun, 0.3)); g.restore();
    slab(g, 360, 800, 496, 884, '#a87a4c', '#7a5632', { sw: 9, seed: 12 }); for (let i = 0; i < 2; i++) seam(g, [[366, 826 + i * 28], [490, 828 + i * 28]], 2.4, '#5a3c24', i, 0.7);
    cels(g, rough(catmull([[1790, 792], [1930, 792], [1912, 888], [1808, 888]], true, 4), 1.4, 5, 8), { base: '#c9744a', sh: '#96502e', sw: 14, L: LIGHT, line: P.ink, lw: 2.8, seed: 5 });
    crown(g, 1860, 720, 110, 80, ['#3d6a44', '#588a50', '#7dae60', '#a8cf7a'], r, { lumps: 7, line: P.ink });
    paperOver(g, 2440, 1440, 0.3);
  }) };
}, (g, local, t, S) => {
  const tt = on2(t), u = seg(t, CUE.symbols, CUE.cradle), loom = E.io2(seg(t, said(5, 0.4), said(5, 1) + 0.6));
  g.save(); cam(g, lerp(930, 1090, E.io2(u)), lerp(540, 520, u), lerp(1.0, 1.13, E.io2(u))); plateDraw(g, S.bg);
  // Asha's rosette: the beauty she sees
  const rs = seg(tt, CUE.symbols + 0.5, said(4, 0.42)), RC = [610, 430];
  for (let i = 0; i < 7; i++) { const c = i === 0 ? RC : pol(RC, i * TAU / 6, 62), p = clamp(rs * 7 - i); if (p > 0) chalk(g, ring(c[0], c[1], 62, 62, 40).concat([[c[0] + 62, c[1]]]), 4.5, p, i === 0 ? GOLD : CHALK, i + 3, 0.9); }
  SYM.forEach(([ch, x, y, size, rot, grp], i) => { const t0 = symT(i, grp), p = seg(tt, t0, t0 + 0.6); if (p <= 0) return; const near = Math.max(0, 1 - Math.abs(x - 1420) / 620), k = 1 + 0.22 * loom * near;
    g.save(); g.translate(x, y); g.rotate(rot + 0.05 * loom * near * Math.sin(i * 2.3)); chalkText(g, ch, 0, size * 0.3, size * k, p, CHALK, 0.8 + 0.15 * loom * near, { align: 'center' }); g.restore(); });
  // Asha, from behind, on her crate
  const wp = rs < 1 ? pol(RC, rs * 7 * TAU / 6 + tt * 3, 54) : [560 + 8 * Math.sin(tt * 2), 470], adm = E.out3(seg(tt, said(4, 0.42), said(4, 0.42) + 0.5));
  person(g, 428, 800, 1.15, ASHA, { back: true, reachR: rs < 1 ? [Math.min(wp[0], 548), clamp(wp[1], 440, 520)] : null, armR: [lerp(0.3, 1.2, adm), lerp(-0.6, 1.36, adm)], bendR: -1, tilt: 0.06 * adm, sway: 0.4 * Math.sin(t * 0.9) });
  // the man with the basket
  const c1 = E.out3(seg(tt, said(5, 0), said(5, 0) + 0.5)), c2 = seg(tt, said(5, 0.46), said(5, 0.46) + 0.45), back = E.out3(c2) - 0.25 * Math.sin(Math.PI * clamp(c2 * 1.5)) * (1 - c2), mx = 1400 + 74 * back, my = 884;
  const scr = 6 * Math.sin(tt * 9) * (1 - c2), hd0 = [mx + 30, my - 500];
  const bk = [mx - 96 + 10 * back, my - 250 - 30 * back];
  const mh = person(g, mx, my, 1.2, FOLK[2], { lean: 0.07 * back, look: [lerp(-0.8, -1, c1), lerp(-0.5, -0.2, c1)], worry: 0.35 + 0.65 * c1, smile: lerp(0.1, -0.9, c1), mouth: back > 0.4 ? 0.7 : 0, brow: 0.5 * c1 + 0.5 * back, blink: blinkAt(tt, 5), tilt: lerp(-0.08, 0.05, back),
    reachR: back > 0.05 ? [mx + lerp(60, 110, back), my - lerp(470, 400, back)] : [hd0[0] + 34 + scr, hd0[1] + 18], reachL: bk, bendL: -1 });
  // his basket, held in the crook of his arm
  { const b = mh.L, T = p => xf(p, mat(b[0] - 6, b[1] + 46, -0.1 * back, 1.1)); cels(g, T(rough(catmull([[-58, -40], [58, -40], [46, 34], [-46, 34]], true, 4), 1.2, 4, 8)), { base: '#d2aa6c', sh: '#a67e46', sw: 9, L: LIGHT, line: P.ink, lw: 2.6, seed: 4, after: gg => { for (let i = 0; i < 3; i++) seam(gg, T([[-56, -22 + i * 20], [56, -20 + i * 20]]), 2, '#8a6436', i, 0.7); } });
    ink(g, T(catmull([[-50, -40], [-30, -92], [30, -92], [50, -40]], false, 8)), 8, { col: '#a67e46', t0: 0.05, t1: 0.05, min: 0.8 }); for (const [ax, c] of [[-24, '#d9553f'], [6, '#e8b13a'], [30, '#d9553f']]) cels(g, T(ring(ax, -48, 17, 16, 14)), { base: c, sh: mixv(c, '#000000', 0.25), sw: 4, L: LIGHT, line: P.ink, lw: 2, seed: ax + 40 }); }
  // question marks, then a bead of sweat
  for (let i = 0; i < 3; i++) { const q0 = said(5, 0.08) + i * 0.4, a = Math.min(seg(tt, q0, q0 + 0.25), 1 - seg(tt, said(5, 1) + 0.8, said(5, 1) + 1.3)); txt(g, '?', mh.top[0] - 70 + i * 74 + 5 * Math.sin(tt * 2 + i), mh.top[1] - 60 - (i % 2) * 34 - 10 * E.out3(clamp((tt - q0) * 2)), 84, '#fff2c8', a * 0.95, { rot: (i - 1) * 0.22, italic: true }); }
  if (c2 > 0) for (const k of [-1, 1]) { const f = ((tt - said(5, 0.46)) * 0.9 + (k > 0 ? 0.4 : 0)) % 1, p = [mh.head[0] + k * 66, mh.head[1] - 36 + f * 60]; fillPts(g, catmull([[p[0], p[1] - 13], [p[0] + 7, p[1] + 4], [p[0], p[1] + 10], [p[0] - 7, p[1] + 4]], true, 4), css('#bfe4f2', 0.9 * (1 - f))); }
  g.restore();
});

// ---------- 4. The cradle. Nilo plays; the baby wakes to it, and the cockatoo keeps the beat when the tempo changes. ----------
const CRT = { fast: said(7, 0.5), slow: said(7, 1) + 1.3, end: CUE.festival - 0.5 };
const CB = (() => { const o = []; let t = CUE.cradle + 0.7; while (t < CRT.end) { o.push(t); t += (t >= CRT.fast && t < CRT.slow) ? TEMPO.fast : TEMPO.slow; } return o; })();
const cbStep = t => (t >= CRT.fast && t < CRT.slow) ? TEMPO.fast : TEMPO.slow;
shot('cradle', CUE.cradle, CUE.festival, () => {
  const r = RNG(95), greens = ['#3d6a44', '#588a50', '#7dae60', '#a8cf7a'];
  return { bg: makePlate(-340, -180, 2760, 1440, 1.25, g => {
    paintRegion(g, rectP(-340, -180, 2420, 806), '#ecd6aa', r, { size: 60, dens: 1.4, a: 0.22, cols: ['#ecd6aa', '#f2dfb8', '#e2c898', '#f0d8ae'], stretch: 2.4, angVar: 1.3 });
    paintRegion(g, rectP(-340, 610, 2420, 806), '#d2a872', r, { size: 44, dens: 1.5, a: 0.25, cols: ['#d2a872', '#c99c64', '#dab582'], stretch: 3, angVar: 0.2 });
    seam(g, [[-340, 610], [1000, 612], [2420, 609]], 3, '#8a6240', 3, 0.7);
    for (let i = 0; i < 9; i++) { const x = -300 + r() * 2700, y = r() * 560; seam(g, catmull([[x, y], [x + 12 - r() * 30, y + 60], [x - 10 + r() * 30, y + 120 + r() * 60]], false, 6), 1.8, '#b99a6a', i, 0.5); }
    // the window on the garden
    g.save(); g.beginPath(); g.rect(770, 130, 560, 400); g.clip(); g.save(); g.translate(770, 130); paintSky(g, 560, 400, [[0, '#7fb8e4'], [400, '#e6f0dc']], r, { n: 300, var: 6 }); g.restore();
    cumulus(g, 1180, 250, 260, 70, TIMES.morning.cloud, r, { n: 4 }); crown(g, 850, 480, 170, 120, greens, r, {}); crown(g, 1290, 520, 120, 90, greens, r, {}); g.restore();
    for (const [a, b, c, d, sd] of [[1044, 130, 1056, 530, 1], [770, 286, 1330, 298, 2], [754, 114, 1346, 130, 3], [754, 130, 770, 530, 4], [1330, 130, 1346, 530, 5], [738, 530, 1362, 556, 6]]) slab(g, a, b, c, d, '#f6ecd6', '#b9ab8c', { sw: 4, lw: 2.2, seed: sd, rough: 0.9 });
    // a shelf of pots, a woven hanging
    slab(g, 40, 330, 470, 348, '#a87a4c', '#7a5632', { sw: 5, seed: 8 });
    for (const [px, pw, ph, c] of [[110, 44, 80, '#c9744a'], [220, 60, 56, '#6f9fa8'], [330, 38, 100, '#e0c080'], [410, 50, 62, '#b9553c']]) cels(g, rough(catmull([[px - pw * 0.6, 330], [px - pw, 330 - ph * 0.5], [px - pw * 0.5, 330 - ph], [px + pw * 0.5, 330 - ph], [px + pw, 330 - ph * 0.5], [px + pw * 0.6, 330]], true, 5), 1, px, 8), { base: c, sh: mixv(c, '#3a2018', 0.35), sw: 9, L: LIGHT, line: P.ink, lw: 2.4, seed: px });
    paintRegion(g, rough(rectP(1720, 150, 1960, 470), 2, 7, 12), '#b9553c', r, { size: 20, dens: 2, a: 0.3, colAt: (x, y, rr) => jit(['#b9553c', '#e8c56a', '#3f6f8a', '#f0e4cc'][Math.floor(Math.max(0, y - 150) / 40) % 4], rr, 14), stretch: 3, angVar: 0.1 });
    for (let i = 0; i < 12; i++) seam(g, [[1730 + i * 20, 470], [1728 + i * 20, 496 + (i % 3) * 6]], 2.4, '#8a3a2c', i, 0.8);
    slab(g, 1700, 136, 1980, 152, '#8a6240', '#5e4028', { sw: 4, seed: 9 });
    // the floor, a rug, Nilo's stool and the bird's perch
    paintRegion(g, rectP(-340, 806, 2420, 1260), '#b98a58', r, { size: 46, dens: 1.5, a: 0.3, cols: ['#b98a58', '#c69866', '#a87a4c'], stretch: 4.5, angVar: 0.08 });
    for (let i = 1; i < 6; i++) seam(g, [[-340, 812 + i * i * 13], [1000, 814 + i * i * 13], [2420, 812 + i * i * 13]], 1.8, '#7a5632', 50 + i, 0.5);
    slab(g, -340, 790, 2420, 812, '#f6ecd6', '#cdbf9f', { sw: 4, lw: 2, seed: 7, rough: 0.7 });
    paintRegion(g, ring(990, 900, 400, 56, 60), '#b9553c', r, { size: 26, dens: 2, a: 0.3, cols: ['#b9553c', '#c96a4a', '#a8483a'], stretch: 3, edge: 5, edgeCol: '#f3e6c8', edgeA: 0.9 });
    paintRegion(g, ring(990, 900, 310, 38, 60), '#e8c56a', r, { size: 20, dens: 1.4, a: 0.25, cols: ['#e8c56a', '#f0d488'] }); paintRegion(g, ring(990, 900, 270, 30, 60), '#b9553c', r, { size: 26, dens: 2, a: 0.3, cols: ['#b9553c', '#c96a4a'], stretch: 3 });
    g.save(); g.globalCompositeOperation = 'soft-light'; fillPts(g, [[800, 812], [1380, 812], [1700, 1260], [900, 1260]], css(P.sun, 0.5)); fillPts(g, [[770, 556], [1330, 556], [1380, 812], [800, 812]], css(P.sun, 0.2)); g.restore();
    cels(g, rough(catmull([[300, 866], [330, 846], [530, 846], [560, 866], [530, 884], [330, 884]], true, 5), 1.2, 6, 8), { base: '#5f9f9a', sh: '#3f7772', sw: 8, L: LIGHT, line: P.ink, lw: 2.6, seed: 11 });
    cels(g, capsule([1580, 574], [1580, 852], 16, 18), { base: '#8a6240', sh: '#5e4028', sw: 5, L: LIGHT, line: P.ink, lw: 2.6, seed: 13 }); cels(g, ring(1580, 858, 70, 13, 20), { base: '#8a6240', sh: '#5e4028', sw: 5, L: LIGHT, line: P.ink, lw: 2.6, seed: 14 });
    cels(g, capsule([1480, 566], [1680, 566], 18, 18), { base: '#a87a4c', sh: '#7a5632', sw: 5, L: LIGHT, line: P.ink, lw: 2.6, seed: 15 });
    paperOver(g, 2760, 1440, 0.3);
  }) };
}, (g, local, t, S) => {
  const tt = on2(t), pan = E.io2(seg(t, said(6, 1) + 0.9, said(7, 0.16))), u = seg(t, CUE.cradle, CUE.festival);
  g.save(); cam(g, lerp(700, 1215, pan), lerp(600, 590, pan), 1.28 + 0.03 * u); plateDraw(g, S.bg);
  const wake = said(6, 0.5), aw = seg(tt, wake, wake + 0.9), bp = pulse(CB, tt, 5), nb = count(CB, tt), step = cbStep(tt), fast = step === TEMPO.fast;
  cradle(g, 988, 886, 0.95, { awake: aw, rock: 0.035 * Math.sin(t * TAU / (TEMPO.slow * 2)), wave: Math.sin(tt * TAU / TEMPO.slow), blink: blinkAt(tt, 4) });
  const h = niloPlays(g, 430, 868, 1.2, t, CB, { look: [0.9, 0.2], eyes: true, rot: -0.42 });
  notesRise(g, t, CB, h.src, 1.15, { dx: 150, dy: 40, lift: 0.6 });
  // the cockatoo bobs on every beat; its crest stands up when the music quickens
  const crest = kf(tt, [[CRT.fast - 0.1, 0.15], [CRT.fast + 0.35, 1, E.out3], [CRT.slow, 1], [CRT.slow + 0.6, 0.3, E.io2]]), listen = seg(tt, said(7, 0) - 1.2, said(7, 0) - 0.4);
  cockatoo(g, 1578, 560, 1.05, { bob: bp * listen * (fast ? 1 : 0.8), crest: crest + 0.12 * bp * listen, lift: listen * (nb % 2 ? bp : 0), flap: fast ? 0.3 * bp : 0, blink: blinkAt(tt, 6) });
  g.restore();
});

// ---------- 5. The festival at night. People of many kinds listen together; the worry leaves their shoulders. ----------
const FEST = { aud: [[FOLK[5], 130, 1.12, 0], [FOLK[0], 388, 1.04, 0], [KIDS[2], 612, 0.9, 50], [FOLK[2], 828, 1.1, 0], [FOLK[6], 1100, 1.08, 0], [KIDS[1], 1312, 0.92, 46], [FOLK[4], 1532, 1.1, 0], [FOLK[3], 1782, 1.05, 0]] };
const FB = beatsIn(CUE.festival + 0.6, CUE.string - 0.2, TEMPO.tune);
const FN = (() => { const o = []; let j = 0; for (let t = said(9, 0.05); t < CUE.string - 3; t += TEMPO.tune * 2) { o.push({ t, to: [3, 4, 2, 5, 1, 6, 0, 7][j % 8] }); j++; } return o; })();   // the lights that carry the music out to the listeners
const FUP = FEST.aud.map((_, i) => { const n = FN.find(q => q.to === i); return n ? n.t + 2.2 : 1e9; });
shot('festival', CUE.festival, CUE.string, () => {
  const r = RNG(107), Tm = TIMES.night, dg = ['#16263a', '#1e3446', '#284452', '#34545e'];
  return { bg: makePlate(-200, -200, 2320, 1500, 1.2, g => {
    g.save(); g.translate(-200, -200); paintSky(g, 2320, 900, [[0, '#0d1736'], [500, '#1b2c58'], [900, '#3a4a78']], r, { n: 1300, var: 6 }); g.restore();
    for (const [sx, sy, sr, sb] of STARS) { if (sy > 560) continue; g.fillStyle = css('#fff6dc', 0.35 + 0.6 * sb); g.beginPath(); g.arc(sx, sy, sr * (0.6 + 0.5 * sb), 0, TAU); g.fill(); }
    cumulus(g, 1500, 200, 420, 90, Tm.cloud, r, { n: 5 });
    // roofs of the village against the sky, a few windows awake
    let x = -180; for (let i = 0; i < 13; i++) { const w = 120 + r() * 110, h = 90 + r() * 90, y0 = 668 - h, c = mixv('#1c2440', '#2a2a4c', r());
      paintRegion(g, rough(rectP(x, y0, x + w, 700), 1.6, i, 14), c, r, { size: 18, dens: 1.4, a: 0.2, cols: [c, mixv(c, '#3a3a5c', 0.4)] });
      paintRegion(g, rough(i % 3 ? [[x - 10, y0 + 4], [x + w / 2, y0 - h * 0.4], [x + w + 10, y0 + 4]] : [[x - 10, y0 + 4], [x + 10, y0 - h * 0.28], [x + w - 10, y0 - h * 0.28], [x + w + 10, y0 + 4]], 1.6, i + 30, 12), mixv(c, '#0c1020', 0.35), r, { size: 14, dens: 1.5, a: 0.2 });
      if (r() < 0.75) { const wx = x + w * (0.2 + r() * 0.5), wy = y0 + h * 0.3; glowDot(g, wx + 9, wy + 12, 40, '#ffc878', 0.3); fillPts(g, rectP(wx, wy, wx + 18, wy + 24), css('#ffd08a', 0.9)); }
      x += w * (0.7 + r() * 0.5); }
    crown(g, 40, 430, 300, 230, dg, r, { lumps: 9 }); crown(g, 1900, 400, 300, 240, dg, r, { lumps: 9 }); crown(g, 420, 600, 150, 80, dg, r, { lumps: 5 }); crown(g, 1560, 610, 170, 80, dg, r, { lumps: 5 });
    paintRegion(g, rectP(-200, 668, 2120, 1300), '#3b3552', r, { size: 50, dens: 1.5, a: 0.28, cols: ['#3b3552', '#463c58', '#322e4a'], stretch: 4, angVar: 0.1, colAt: (px, py, rr) => jit(mixv('#8a6a5a', '#322e4a', clamp(Math.hypot((px - 960) / 900, (py - 760) / 300))), rr, 10) });
    for (const px of [960]) cels(g, capsule([px, 236], [px, 700], 13, 17), { base: '#4a3a3a', sh: '#2c2228', sw: 5, L: LIGHT, line: P.inkCool, lw: 2.4, seed: px });
    // the little stage and its rug
    cels(g, rough([[470, 744], [1450, 744], [1450, 800], [470, 800]], 1.2, 3, 12), { base: '#6a4a36', sh: '#4a3226', sw: 0, line: P.inkCool, lw: 2.6, seed: 3, after: gg => { for (let i = 0; i < 12; i++) seam(gg, [[520 + i * 80, 746], [518 + i * 80, 800]], 2, '#3a261c', i, 0.6); } });
    cels(g, rough([[520, 684], [1400, 684], [1450, 744], [470, 744]], 1.2, 4, 12), { base: '#b08a5c', sh: '#8a6642', sw: 8, L: LIGHT, line: P.inkCool, lw: 2.6, seed: 4 });
    paintRegion(g, [[600, 694], [1320, 694], [1356, 736], [564, 736]], '#b9553c', r, { size: 22, dens: 2, a: 0.3, cols: ['#b9553c', '#c96a4a', '#a8483a'], stretch: 3, edge: 4, edgeCol: '#f3e6c8', edgeA: 0.85 });
    paperOver(g, 2320, 1500, 0.3);
  }) };
}, (g, local, t, S) => {
  const tt = on2(t), u = seg(t, CUE.festival, CUE.string), fp = pulse(FB, tt, 5), nb = count(FB, tt);
  g.save(); cam(g, 960, lerp(548, 570, u), lerp(1.0, 1.08, E.io2(u))); plateDraw(g, S.bg);
  // lanterns on two strings
  for (const [a, b, ph, k0] of [[[-80, 120], [960, 240], 0, 0], [[960, 240], [2000, 110], 1.7, 3]]) stringOf(g, a, b, 110, 5, t, { ph }).forEach((p, i) => lanternP(g, p[0], p[1], 1.25, LCOLS[(i + k0) % 6], 0.85 + 0.15 * Math.sin(t * 1.1 + i * 2 + ph), i + k0));
  glowDot(g, 960, 640, 620, '#ffcf80', 0.2);
  // the players: a woman with a frame drum, Nilo with his lute, an old man with a flute
  { const x = 724, y = 722, s = 0.8, hit = pulse(FB.filter((_, i) => i % 2 === 0), tt, 8), dc = [x + 30 * s, y - 196 * s]; const dr = () => cels(g, ring(dc[0], dc[1], 58 * s, 54 * s, 26), { base: '#f0e4cc', sh: '#cdbf9f', sw: 8 * s, L: LIGHT, line: P.ink, lw: 2.4, seed: 5, after: gg => inkLoop(gg, ring(dc[0], dc[1], 47 * s, 43 * s, 24), 5 * s, { col: css('#a87a4c') }) });
    person(g, x, y, s, FOLK[0], { happy: true, smile: 0.7, bob: -3 * fp, tilt: 0.05 * Math.sin(tt * 1.5), mid: dr, reachL: [dc[0] - 56 * s, dc[1] + 10 * s], reachR: [dc[0] + 14 * s + 30 * s * (1 - hit), dc[1] - 8 * s - 26 * s * (1 - hit)], bendR: -1 }); }
  { const x = 1250, y = 722, s = 0.8; slab(g, x - 54, y - 62 * s, x + 54, y - 48 * s, '#8a6240', '#5e4028', { sw: 3, lw: 2, seed: 6 }); for (const k of [-1, 1]) cels(g, capsule([x + k * 42, y - 50 * s], [x + k * 48, y + 2], 11, 9), { base: '#8a6240', sh: '#5e4028', sw: 3, L: LIGHT, line: P.ink, lw: 2, seed: 8 + k });
    const hh = person(g, x, y, s, FOLK[1], { sit: 1, seat: 62, blink: true, tilt: -0.06 + 0.04 * Math.sin(tt * 1.3), bob: -2 * fp, reachL: [x - 6 * s, y - 262 * s], reachR: [x + 62 * s, y - 250 * s], bendL: 1, bendR: -1 });
    cels(g, capsule([hh.head[0] - 4 * s, hh.head[1] + 34 * s], [hh.head[0] + 150 * s, hh.head[1] + 52 * s], 10 * s, 9 * s), { base: '#e0c080', sh: '#b0904e', sw: 3 * s, L: LIGHT, line: P.ink, lw: 2, seed: 9 });
    for (let i = 0; i < 4; i++) fillPts(g, ring(hh.head[0] + (60 + i * 22) * s, hh.head[1] + (41 + i * 2.6) * s, 2.6 * s, 2.6 * s, 8), css('#5a4020')); }
  const h = niloPlays(g, 960, 730, 0.92, t, FB);
  notesRise(g, t, FB, h.src, 0.9, { dx: 6, dy: 80, a: 0.6 });
  // lights that carry the music out over the listeners
  const heads = FEST.aud.map(([C, x, s, dy]) => [x, 1150 + dy - (C.tall ? 404 : 326) * s]);
  for (const n of FN) { const f = seg(t, n.t, n.t + 2.2); if (f <= 0 || f >= 1) continue; const a = [960, 600], b = heads[n.to], m = [(a[0] + b[0]) / 2, 430], e = E.io2(f), p = [lerp(lerp(a[0], m[0], e), lerp(m[0], b[0], e), e), lerp(lerp(a[1], m[1], e), lerp(m[1], b[1], e), e)];
    glowDot(g, p[0], p[1], 70, GOLD, 0.5 * Math.sin(Math.PI * Math.min(1, f * 1.15))); noteP(g, p[0], p[1], 0.9, '#fff2c8', Math.min(1, f * 5) * (1 - seg(f, 0.85, 1)), 0.3 * Math.sin(t * 3 + n.to), n.to % 2 + 1); }
  // the listeners, from behind
  FEST.aud.forEach(([C, x, s, dy], i) => { const up = E.out3(seg(tt, FUP[i], FUP[i] + 0.9)), sw = Math.sin((tt - FB[0]) * Math.PI / TEMPO.tune / 2 + i * 0.5) * up, ar = E.io2(seg(tt, said(11, 0.12) + i * 0.12, said(11, 0.12) + i * 0.12 + 0.6)) * ([1, 4, 6].includes(i) ? 1 : 0), wv = 0.16 * Math.sin(tt * 4 + i);
    glowDot(g, heads[i][0], heads[i][1] + 30, 150 * s, GOLD, 0.16 * up);
    person(g, x + 10 * sw, 1150 + dy, s, tintC(C, '#141a3a', 0.46), { back: true, line: P.inkCool, lean: 0.035 * sw, tilt: lerp(0.16 * (i % 2 ? 1 : -1), 0.05 * sw, up), bob: lerp(16, -4 * fp, up), sway: sw,
      armL: [lerp(1.86, 4.03 + wv, ar), lerp(1.72, 4.48 + wv, ar)], armR: [lerp(1.28, -0.9 + wv, ar), lerp(1.42, -1.35 + wv, ar)] }); });
  g.restore();
}, { in: { type: 'dissolve', dur: 0.9 } });
