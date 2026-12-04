// ================= Einstein's Inventions: shots 1 to 4 (the patent office, the little machine, the wing, the compass) =================
const until = id => { const ids = ['office', 'machine', 'wing', 'compass', 'fridge', 'hearing', 'camera', 'blouse', 'ideas', 'stars']; const n = ids[ids.indexOf(id) + 1]; return n ? CUE[n] : DUR; };
// names and years, top left, quiet
const LABELS = [['office', 'Bern, 1905', 'The Swiss patent office'], ['machine', 'The little machine', '1908 · with Conrad and Paul Habicht'], ['wing', 'The cat’s-back wing', '1916'],
  ['compass', 'The gyrocompass', '1926 · with Hermann Anschütz-Kaempfe'], ['fridge', 'The refrigerator', '1930 · with Leo Szilard'], ['hearing', 'A hearing aid', '1934 · with Rudolf Goldschmidt'],
  ['camera', 'The self-adjusting camera', '1936 · with Gustav Bucky'], ['blouse', 'A blouse', '1936'], ['ideas', 'The ideas', '1905 to 1917']];
function overlay(g, t) {
  for (const [id, title, sub] of LABELS) {
    const a = Math.min(seg(t, CUE[id] + 0.5, CUE[id] + 1.1), 1 - seg(t, until(id) - 0.9, until(id) - 0.4)); if (a <= 0) continue;
    caption(g, title, { x: 96, y: 124, align: 'left', size: 56, weight: 600, a }); caption(g, sub, { x: 99, y: 170, align: 'left', size: 30, italic: true, a: a * 0.92 });
  }
  const e = seg(t, CUE['stars-say1'] + 5.2, CUE['stars-say1'] + 6.4);
  if (e > 0) { caption(g, 'Einstein’s Inventions', { y: 300, size: 92, weight: 600, a: e }); caption(g, 'a few gadgets, and a whole new universe', { y: 362, size: 34, italic: true, a: e * 0.9 }); }
}

// ---------- 1. The patent office, wide. He stamps other people's inventions; then an idea of his own arrives. ----------
const STAMPS = [0, 1, 2, 3, 4, 5].map(k => CUE.office + 1.0 + 1.3 * k);          // the sound uses the same times
shot('office', CUE.office, CUE.machine, () => {
  const back = roomPlate(11, { wall: '#d9c39a', wallCols: ['#d9c39a', '#e3d0aa', '#ccb287'], wains: '#8a6f52', floor: '#7d6046', floorCols: ['#7d6046', '#8d6f52', '#6a5039'], floorY: 870,
    win: { x: 1300, y: 150, w: 420, h: 500, sky: [[0, '#86b0d2'], [320, '#cfdfe0'], [500, '#efe2c4']], paint: (g, r) => {
      cumulus(g, 1400, 250, 220, 60, { sh: '#a9b9cc', mid: '#e3e6e6', lit: '#fbf4e6', hi: '#ffffff', base: '#9aaabf' }, r, { n: 4, front: 0 });
      paintRegion(g, [[1560, 660], [1560, 330], [1592, 250], [1624, 330], [1624, 660]], '#c9b79a', r, { size: 12, dens: 2, a: 0.3, cols: ['#c9b79a', '#b5a384'] });       // the clock tower
      fillPts(g, [[1552, 334], [1592, 236], [1632, 334]], css('#8a4a3a')); fillPts(g, ring(1592, 400, 22), css('#f3ecd8')); seam(g, [[1592, 400], [1592, 384]], 3, P.ink); seam(g, [[1592, 400], [1604, 406]], 3, P.ink);
      for (let i = 0; i < 6; i++) { const x = 1290 + i * 78 + r() * 20, h = 520 + r() * 70; paintRegion(g, [[x, 660], [x, h], [x + 46, h - 34 - r() * 20], [x + 96, h], [x + 96, 660]], i % 2 ? '#b0584a' : '#a04c40', r, { size: 10, dens: 2, a: 0.3, cols: ['#b0584a', '#8f4438', '#c46a58'] }); }
    } },
    extra: (g, r) => {
      for (const yy of [300, 470]) shelf(g, r, 110, yy, 520, ['#7c3c34', '#3d5570', '#5f7c3a', '#c9a24c', '#6d5b4b', '#d9cdb0'], 16);
      tableP(g, 500, 660, 420, 230, { col: '#9a7650' });
      for (let i = 0; i < 9; i++) slab(g, 530 + r() * 6, 652 - i * 7, 660 + r() * 8, 660 - i * 7, '#f3ecdc', '#cfc6b0', { sw: 2, lw: 1.4, seed: 60 + i, rough: 0.6 });
      slab(g, 700, 646, 760, 660, '#5a2c28', '#3a1c1a', { sw: 3, lw: 2, seed: 70 });
    } });
  return { back };
}, (g, local, t, S) => {
  const tt = on2(t), idea = CUE['office-say2'], u = local / (CUE.machine - CUE.office);
  g.save(); cam(g, lerp(960, 1010, E.io2(u)), lerp(540, 520, E.io2(u)), lerp(1.0, 1.13, E.io2(u)));
  plateDraw(g, S.back);
  // stamping: lift (anticipation), snap down, hold. After the idea, the hand rests.
  let hy = 606; for (const st of STAMPS) if (tt >= st - 0.55 && tt <= st + 0.6) hy = kf(tt, [[st - 0.55, 606], [st - 0.2, 560, E.out2], [st, 636, E.in3], [st + 0.25, 636], [st + 0.6, 606, E.out2]]);
  const k = seg(tt, idea - 0.5, idea + 0.1), up = E.out3(seg(tt, idea, idea + 0.35)), hit = STAMPS.some(st => tt >= st && tt < st + 0.17);
  slab(g, 790, 650, 890, 660, '#f6f0e0', '#d6cdb6', { sw: 2, lw: 1.4, seed: 71, rough: 0.5 });
  for (const [i, st] of STAMPS.entries()) if (tt >= st) fillPts(g, xf(rectP(-12, -4, 12, 4), mat(812 + (i % 3) * 24, 653 + (i > 2 ? 4 : 0), 0.1 * (i % 2 ? 1 : -1))), css('#9a3c34', 0.8));
  const hx_ = lerp(850, 880, k), sy = lerp(hy, 628, k);
  slab(g, hx_ - 13, sy + 8, hx_ + 13, sy + 24, '#5a3a2a', '#3a2418', { sw: 3, lw: 1.8, seed: 72, rough: 0.5 });
  const h = person(g, 1020, 1010, 1.12, { who: 'young', bob: (hit ? 5 : 0) - 4 * Math.sin(Math.PI * seg(tt, idea - 0.3, idea + 0.1)), reachL: [hx_, sy], armR: kf(tt, [[idea - 0.1, [1.4, 1.5]], [idea + 0.3, [-1.15, -1.5], E.out3]]),
    tilt: lerp(-0.07, 0.09, up), look: [lerp(-0.9, 0.6, up), lerp(0.7, -0.9, up)], brow: up, smile: lerp(0.1, 0.9, up), blink: up < 0.5 && blinkAt(tt, 1) });
  if (up > 0.2) sparks(g, h.R[0] + 6, h.R[1] - 62, 44, tt, 6, css('#ffe9a8'), 9, seg(tt, idea + 0.15, idea + 0.4) * (1 - seg(tt, idea + 2.4, idea + 3)));
  g.restore();
  motes(g, t, 26, 5, [1000, 200, 800, 600], '#fff2d4', 0.35);
});

// ---------- 2. The little machine, close on the workbench. The crank turns, the gold leaves spread, a spark. ----------
shot('machine', CUE.machine, CUE.wing, () => {
  const back = roomPlate(22, { wall: '#5f7a78', wallCols: ['#5f7a78', '#6d8a86', '#4f6866'], floor: '#4a3c30', floorCols: ['#4a3c30', '#5a4a3a'], floorY: 1000,
    win: { x: 180, y: 120, w: 360, h: 430, sky: [[0, '#e9c98a'], [430, '#f3e2bc']], frame: '#cbbf9e' },
    extra: (g, r) => { shelf(g, r, 1240, 330, 560, ['#c9834a', '#c9a24c', '#3d5570', '#8a6f52', '#d9cdb0'], 13);
      for (let i = 0; i < 5; i++) { const x = 760 + i * 70; ink(g, [[x, 260 - (i % 2) * 20], [x + 4, 420 + (i % 3) * 30]], 6, { col: css(EI.ironSh), t0: 0, t1: 0.4, min: 0.5, seed: i, a: 0.8 }); } } });
  return { back };
}, (g, local, t, S) => {
  const tt = on2(t), D = CUE.wing - CUE.machine, charge = E.io2(seg(tt, CUE.machine + 1.2, CUE.machine + 6.2)), zap = CUE.machine + 6.6;
  g.save(); cam(g, lerp(930, 900, E.io2(local / D)), lerp(560, 590, E.io2(local / D)), lerp(1.0, 1.14, E.io2(local / D)));
  plateDraw(g, S.back);
  const wow = E.out3(seg(tt, zap, zap + 0.25));
  person(g, 1390, 1400, 1.9, { who: 'young', lean: -0.07, bob: -6 * wow, reachL: [1180, 818], reachR: [1560, 824], tilt: -0.08 + 0.1 * wow, look: [-1, 0.5 - wow], brow: wow, smile: 0.3 + 0.6 * wow, mouth: wow * 0.5 * (1 - seg(tt, zap + 1, zap + 1.4)), blink: wow < 0.5 && blinkAt(tt, 2) });
  tableP(g, 120, 820, 1700, 330, { col: '#8a6646' });
  maschinchen(g, 760, 820, 2.1, tt * (0.5 + charge), charge);
  if (tt >= zap && tt < zap + 0.5) sparks(g, 760 - 150 * 2.1, 820 - 190 * 2.1, 90, tt, 9, css('#fff4c2'), 4, 1 - seg(tt, zap + 0.3, zap + 0.5));
  if (charge > 0.5) sparks(g, 760 + 30, 820 - 215 * 2.1, 30, tt, 3, css('#ffe9a8'), 6, 0.7);
  g.restore();
}, { in: { type: 'dissolve', dur: 0.6 } });

// ---------- 3. The cat's-back wing, wide. It waddles across a big sky while he watches from the field. ----------
shot('wing', CUE.wing, CUE.compass, () => {
  const r = RNG(33), sky = [[0, '#5f8fbc'], [300, '#9cbfd8'], [620, '#e6dcc2'], [760, '#f2e2c4']], cloud = { sh: '#98a9c2', mid: '#dde1e4', lit: '#fbf3e4', hi: '#ffffff', base: '#8c9db6' };
  const crest = x => 860 - 40 * Math.sin(x / 420 + 1) + 0.00003 * Math.pow(x - 1200, 2);
  const back = makePlate(-80, -60, 2240, 1200, 1.25, g => {
    g.save(); g.translate(-80, -60); paintSky(g, 2240, 900, sky, r, { n: 1500, var: 6 }); g.restore();
    cumulus(g, 520, 330, 720, 170, cloud, r, { n: 7, front: 0 }); cumulus(g, 1560, 230, 460, 100, cloud, r, { n: 5 }); cumulus(g, 1960, 520, 300, 70, cloud, r, { n: 4 });
    const far = [[-80, 900]]; for (let x = -80; x <= 2160; x += 20) far.push([x, 760 - 46 * Math.max(0, Math.sin(x / 330 + 2)) * (0.6 + 0.4 * fbm(x / 140, 2, 5, 2))]); far.push([2160, 900]);
    paintRegion(g, far, '#93a7bb', r, { size: 14, dens: 2, stretch: 3, a: 0.3, cols: ['#93a7bb', '#a5b6c6', '#8899ad'] }); hazeBand(g, -80, 2160, 800, 40, '#e8e2d2', 0.25, r);
    const hill = [[-80, 1140]]; for (let x = -80; x <= 2160; x += 16) hill.push([x, crest(x)]); hill.push([2160, 1140]);
    paintRegion(g, hill, '#7f9a5c', r, { size: 16, dens: 2.2, stretch: 2.4, a: 0.3, colAt: (x, y, rr) => jit(stopsAt([[800, '#9ab366'], [960, '#7f9a5c'], [1100, '#6b8946']], y), rr, 12) });
    blades(g, -80, 2160, crest, 800, r, ['#5e7f3a', '#7a9a48', '#93ad58', '#4c6a30'], 18, { depth: 240, a: 0.7 });
    tree(g, 300, crest(300) + 8, 300, 26, ['#26401f', '#3f5f2e', '#62843f', '#9bb866'], r, { crownR: 130, lumps: 8, line: P.ink });
    slab(g, 1880, crest(1880) - 60, 2060, crest(1880) + 6, '#b9a98a', '#8a7a5c', { sw: 10, seed: 4 }); fillPts(g, [[1866, crest(1880) - 56], [1970, crest(1880) - 110], [2074, crest(1880) - 56]], css('#8a4a3a'));   // the hangar
    paperOver(g, 2240, 1200, 0.3);
  });
  return { back, crest };
}, (g, local, t, S) => {
  const tt = on2(t), D = CUE.compass - CUE.wing, u = local / D, uu = (tt - CUE.wing) / D;
  g.save(); cam(g, lerp(940, 1060, E.io2(u)), 540, 1.0);
  plateDraw(g, S.back);
  // the waddle: nose up, drop, nose up, drop. Never a smooth glide.
  const px = lerp(-200, 2300, uu), wob = Math.sin(uu * TAU * 5.2), py = 430 - 120 * Math.sin(uu * Math.PI) + 46 * wob + 24 * Math.sin(uu * TAU * 11);
  biplane(g, px, py, 1.25, -0.1 + 0.22 * Math.cos(uu * TAU * 5.2) + 0.05 * Math.sin(uu * TAU * 11), tt);
  const gx = 1420, gy = S.crest(1420) + 14, track = clamp((px - gx) / 900, -1, 1), wince = seg(tt, CUE.wing + D * 0.62, CUE.wing + D * 0.7);
  person(g, gx, gy, 0.62, { who: 'young', armR: wince > 0.5 ? [-0.9, -2.3] : [-0.5, -2.2], armL: [1.8, 1.5], tilt: track * 0.12, look: [track, -0.9], brow: 0.6, worry: wince, smile: lerp(0.5, -0.6, wince), blink: blinkAt(tt, 3) });
  g.restore();
}, { in: { type: 'dissolve', dur: 0.6 } });

// ---------- 4. The gyrocompass. A steamer rolls on the swell; in the foreground the compass card stays level and true. ----------
shot('compass', CUE.compass, CUE.fridge, () => {
  const r = RNG(44), sky = [[0, '#6f8fae'], [300, '#a9bccb'], [520, '#e3d6c0'], [640, '#eed9b8']], cloud = { sh: '#8f9db4', mid: '#cfd6dc', lit: '#f6ecdc', hi: '#ffffff', base: '#8090a8' };
  const back = makePlate(-140, -120, 2200, 1320, 1.2, g => {
    g.save(); g.translate(-140, -120); paintSky(g, 2200, 800, sky, r, { n: 1500, var: 6 }); g.restore();
    cumulus(g, 1500, 300, 800, 200, cloud, r, { n: 8, front: 0 }); cumulus(g, 300, 380, 420, 90, cloud, r, { n: 5 });
    stratus(g, 900, 560, 1500, 50, '#a9a4b4', '#f6dcb0', r);
    paintRegion(g, rectP(-140, 640, 2060, 1200), '#3f6a80', r, { size: 30, dens: 2.2, stretch: 5, a: 0.34, angVar: 0.06, colAt: (x, y, rr) => jit(stopsAt([[640, '#7fa3ac'], [760, '#4f7f92'], [1000, '#345a70'], [1200, '#294a5e']], y), rr, 12) });
    for (let i = 0; i < 160; i++) { const y = 650 + Math.pow(r(), 1.6) * 520, x = -140 + r() * 2200, k = (y - 640) / 520; bristle(g, x, y, 40 + 160 * k, 3 + 9 * k, (r() - 0.5) * 0.05, r() < 0.5 ? '#dfeae6' : '#9fc0c4', 0.3 + 0.3 * r(), r, 4); }
    paperOver(g, 2200, 1320, 0.3);
  });
  return { back };
}, (g, local, t, S) => {
  const tt = on2(t), D = CUE.fridge - CUE.compass, roll = 0.07 * Math.sin(t * 1.3) + 0.03 * Math.sin(t * 2.3 + 1);      // the whole view rolls with the swell (camera: on ones)
  g.save(); g.translate(W / 2, H / 2); g.rotate(roll); g.translate(-W / 2, -H / 2); cam(g, 960, 540 + 14 * Math.sin(t * 1.3 + 1), 1.08);
  plateDraw(g, S.back);
  const sx = lerp(1400, 1240, local / D), bobS = 8 * Math.sin(tt * 1.7);
  steamship(g, sx, 770 + bobS, 1.5, 0.04 * Math.sin(tt * 1.7 + 0.8), tt);
  for (let i = 0; i < 7; i++) { const wx = sx - 300 + i * 100 + 20 * Math.sin(tt * 2 + i), wy = 790 + 6 * Math.sin(tt * 2.2 + i * 1.7); ink(g, catmull([[wx - 46, wy + 4], [wx - 16, wy - 6], [wx + 16, wy + 3], [wx + 46, wy - 3]], false, 5), 5, { col: css('#eaf2ee'), a: 0.85, seed: i }); }
  for (let i = 0; i < 12; i++) { const k = hash(i, 9), wy = 860 + k * 300, wx = ((hash(i, 4) * 2400 + tt * (30 + 60 * k)) % 2400) - 200; ink(g, catmull([[wx - 70, wy + 5], [wx - 24, wy - 8 - 8 * k], [wx + 24, wy + 4], [wx + 70, wy - 4]], false, 5), 5 + 6 * k, { col: css('#dfeae6'), a: 0.6, seed: i }); }
  g.restore();
  // foreground: the compass is fixed to the ship (rolls with the frame) but its card stays level
  const pop = E.out3(seg(tt, CUE.compass + 0.5, CUE.compass + 1.0)), gx = 400, gy = lerp(1400, 600, pop);
  gyro(g, gx, gy, 215, tt, roll * 2.2);
}, { in: { type: 'dissolve', dur: 0.6 } });
