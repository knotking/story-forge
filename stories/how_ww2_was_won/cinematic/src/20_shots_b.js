// ================= shots 6 to 10 (Midway, Normandy, the Elbe, Tokyo Bay, the dawn after) =================
// ---------- 6. Midway. From our own flight deck: dive bombers fall on four carriers far across the water. ----------
shot('midway', CUE.midway, CUE.dday, () => {
  const r = RNG(606), sky = [[0, '#2f78bc'], [420, '#86bcdc'], [640, '#dcecea']];
  const back = makePlate(-80, -60, 2240, 1200, 1.25, g => {
    g.save(); g.translate(-80, -60); paintSky(g, 2240, 760, sky, r, { n: 1500, var: 6 }); g.restore();
    cumulus(g, 300, 380, 520, 150, FAIR_CLOUD, r, { n: 6, front: 0 }); cumulus(g, 1180, 250, 620, 140, FAIR_CLOUD, r, { n: 7 }); cumulus(g, 1900, 420, 380, 100, FAIR_CLOUD, r, { n: 5 });
    paintRegion(g, [[-80, 660], [2160, 660], [2160, 1140], [-80, 1140]], '#2f6f9a', r, { size: 18, dens: 2, stretch: 4, a: 0.3, colAt: (x, y, rr) => jit(stopsAt([[660, '#7fb4cc'], [800, '#2f6f9a'], [1140, '#1c4a72']], y), rr, 10) });
    hazeBand(g, -80, 2160, 664, 22, '#eef4ee', 0.3, r); paperOver(g, 2240, 1200, 0.3);
  });
  return { back };
}, (g, local, t, S) => {
  const tt = on2(t), D = CUE.dday - CUE.midway, u = local / D, say = CUE['midway-say1'];
  g.save(); cam(g, lerp(900, 1060, E.io2(u)), lerp(560, 530, E.io2(u)), lerp(1.0, 1.08, E.io2(u)));
  plateDraw(g, S.back);
  const X = [1000, 1250, 1490, 1730], HIT = X.map((_, i) => say + 1.4 + i * 1.15);
  for (let i = 0; i < 4; i++) { const h = seg(tt, HIT[i], HIT[i] + 3.5); carrier(g, X[i], 662 + 16 * h, 0.17 - 0.012 * i);
    if (tt > HIT[i]) { smoke(g, X[i], 650, tt, Math.min(1, (tt - HIT[i]) * 2), 0.5, i * 5); sparks(g, X[i], 640, 40, tt, 7, css('#ffd9a0'), i, 1 - seg(tt, HIT[i], HIT[i] + 0.5)); } }
  for (let i = 0; i < 4; i++) wave(g, tt, 700 + i * 40, 2 + i * 2, 140 + i * 30, null, '#dff0f2', i * 2.1, 0.8);
  for (let i = 0; i < 4; i++) { const v = (tt - (HIT[i] - 1.7)) / 1.7; if (v < 0 || v > 2) continue;
    const dive = clamp(v), out = E.out2(clamp(v - 1)), x = lerp(X[i] - 520, X[i] - 40, dive) + out * 460, y = lerp(60, 560, E.in2(dive)) - out * 200;
    fighter(g, x, y, 0.3, lerp(0.85, -0.4, out), tt, { col: '#3f5f86', sh: '#2c4464' }); }
  for (let i = 4; i < 7; i++) wave(g, tt, 760 + i * 44, 4 + i * 3, 170 + i * 20, ['#2f6f9a', '#255f8a', '#1c4a72'][i - 4], '#cfe6ee', i * 2.1, 0.9);
  carrier(g, 300, 940 + 5 * Math.sin(tt * 0.9), 1.15);
  const off = (tt - CUE.midway - 0.6) / 3.2; if (off > 0 && off < 1.4) fighter(g, lerp(60, 1500, E.in2(clamp(off))), 848 - 300 * E.in2(clamp(off - 0.45) * 1.8), 0.6, -0.35 * clamp((off - 0.45) * 3), tt, { col: '#3f5f86', sh: '#2c4464', wheels: off < 0.5 });
  wave(g, tt, 985, 14, 200, '#163d60', '#cfe6ee', 9, 1.0);
  g.restore();
}, { in: { type: 'dissolve', dur: 0.6 } });

// ---------- 7. Normandy, a grey dawn. The horizon is all ships; landing craft come in and the ramp goes down. ----------
shot('dday', CUE.dday, CUE.elbe, () => {
  const r = RNG(707), sky = [[0, '#66788a'], [440, '#a6b2b8'], [640, '#e2d2b4']];
  const sand = x => 1140 - 300 * E.out2(seg(x, 1000, 2100));
  const back = makePlate(-80, -60, 2240, 1200, 1.25, g => {
    g.save(); g.translate(-80, -60); paintSky(g, 2240, 760, sky, r, { n: 1500, var: 6 }); g.restore();
    cumulus(g, 500, 260, 700, 150, GREY_CLOUD, r, { n: 7, front: 0 }); cumulus(g, 1600, 330, 620, 120, GREY_CLOUD, r, { n: 6 });
    paintRegion(g, [[-80, 620], [2160, 620], [2160, 1140], [-80, 1140]], '#5f7884', r, { size: 18, dens: 2, stretch: 4, a: 0.3, colAt: (x, y, rr) => jit(stopsAt([[620, '#a9b8b8'], [780, '#5f7884'], [1140, '#3c5464']], y), rr, 10) });
    for (let i = 0; i < 26; i++) { const x = -40 + i * 86 + r() * 40, s = 0.1 + r() * 0.12; destroyer(g, x, 622 + r() * 14, s, 0); if (i % 3 === 0) balloon(g, x + 10, 500 - r() * 120, 0.3 + r() * 0.2, 618); }
    hazeBand(g, -80, 2160, 628, 30, '#e6e2d4', 0.4, r); paperOver(g, 2240, 1200, 0.3);
  });
  return { back, sand, r: RNG(71) };
}, (g, local, t, S) => {
  const tt = on2(t), D = CUE.elbe - CUE.dday, u = local / D, k = tt - CUE.dday, land = CUE.dday + 5.2, ramp = E.out2(seg(tt, land + 0.2, land + 0.8));
  g.save(); cam(g, lerp(880, 1060, E.io2(u)), lerp(520, 560, E.io2(u)), lerp(1.0, 1.1, E.io2(u)));
  plateDraw(g, S.back);
  for (let i = 0; i < 3; i++) { const v = (tt - CUE.dday - 1 - i * 2.2) / 4; if (v > 0 && v < 1) fighter(g, lerp(-200, 2300, v), 170 + i * 50, 0.36, 0, tt, { col: '#5f6a52', sh: '#434c3a' }); }
  wave(g, tt, 700, 5, 200, '#6a828c', '#dfe8e8', 1, 0.9);
  landingCraft(g, 420 + k * 26, 716, 0.5, 0, 3 * Math.sin(tt * 1.6), true);
  wave(g, tt, 770, 8, 190, '#587482', '#dfe8e8', 3, 1.0);
  landingCraft(g, 1040 + k * 22, 800, 0.72, 0, 4 * Math.sin(tt * 1.4 + 1), true);
  wave(g, tt, 850, 12, 180, '#4a6676', '#dfe8e8', 5, 1.0);
  const cx = lerp(120, 900, E.out2(seg(tt, CUE.dday, land)));
  landingCraft(g, cx, 960, 1.35, ramp, tt < land ? 6 * Math.sin(tt * 1.5) : 0, true);
  wave(g, tt, 985, 12, 170, '#3f5a6a', '#e6eeee', 7, 1.0);
  // the beach, with its iron obstacles
  const beach = [[940, 1200]]; for (let x = 940; x <= 2200; x += 30) beach.push([x, S.sand(x) + 4 * Math.sin(x / 30 + tt * 2) * (1 - seg(x, 1000, 1300))]); beach.push([2200, 1200]);
  fillPts(g, beach, css('#c9b48a')); ink(g, beach.slice(1, 14), 7, { col: css('#eef2ee'), a: 0.8, t0: 0.2, t1: 0.2, min: 0.4, seed: Math.floor(tt * 4) });
  for (const [x, s] of [[1330, 0.9], [1520, 1.0], [1700, 0.8], [1860, 1.1], [2040, 0.9]]) hedgehog(g, x, S.sand(x) + 26, s, x);
  for (let i = 0; i < 4; i++) { const st = land + 0.9 + i * 0.75, a = seg(tt, st, st + 4.2); if (tt < st) continue;
    const x = lerp(cx + 190, 1420 + i * 130, a), y = Math.min(1010, S.sand(x) + 60) - 20 * seg(x, 1250, 1700), w = a < 1 ? walk(tt + i * 0.37, 2.6) : { stride: 0, bob: 0 };
    person(g, x, y + 30, 0.86, Object.assign({ who: 'gi', lean: 0.1 * (1 - a), look: [0.9, -0.2], brow: 0.2, smile: -0.2, armR: [0.5, -0.2], armL: [1.2, 0.3] }, w));
    if (x < 1250) { fillPts(g, ring(x, y + 30, 50, 12), css('#eef2ee', 0.75)); fillPts(g, ring(x + 18, y + 24, 22, 8), css('#ffffff', 0.7)); } }
  g.restore();
  rain(g, t, 40, 5, 0.25);
}, { in: { type: 'dissolve', dur: 0.6 } });

// ---------- 8. The Elbe in spring. A soldier from the west and a soldier from the east meet by the broken bridge and shake hands. ----------
shot('elbe', CUE.elbe, CUE.tokyo, () => {
  const r = RNG(808), sky = [[0, '#5f96c8'], [380, '#a6c8dc'], [600, '#e9e4c8']];
  const back = makePlate(-80, -60, 2240, 1200, 1.25, g => {
    g.save(); g.translate(-80, -60); paintSky(g, 2240, 760, sky, r, { n: 1500, var: 6 }); g.restore();
    cumulus(g, 460, 240, 520, 120, FAIR_CLOUD, r, { n: 6, front: 0 }); cumulus(g, 1560, 300, 440, 100, FAIR_CLOUD, r, { n: 5 });
    const bank = [[-80, 760]]; for (let x = -80; x <= 2160; x += 20) bank.push([x, 640 - 12 * Math.sin(x / 260)]); bank.push([2160, 760]);
    paintRegion(g, bank, '#8aa66a', r, { size: 12, dens: 2, stretch: 3, a: 0.3, cols: ['#8aa66a', '#9cb878', '#789458'] });
    for (let i = 0; i < 7; i++) { const x = 1150 + i * 120 + r() * 30, h = 70 + r() * 60; paintRegion(g, [[x, 650], [x, 650 - h], [x + 40, 650 - h - 36], [x + 80, 650 - h], [x + 80, 650]], i % 2 ? '#d9cdb0' : '#c9b79a', r, { size: 10, dens: 2, a: 0.3 }); fillPts(g, [[x - 6, 650 - h], [x + 40, 650 - h - 44], [x + 86, 650 - h]], css('#a04c40')); }
    paintRegion(g, [[1570, 650], [1570, 470], [1596, 400], [1622, 470], [1622, 650]], '#d9cdb0', r, { size: 10, dens: 2, a: 0.3 });
    for (let i = 0; i < 9; i++) tree(g, 60 + i * 120 + r() * 50, 660, 120 + r() * 60, 10, ['#26401f', '#3f5f2e', '#62843f', '#9bb866'], r, { crownR: 50 + r() * 20, lumps: 6 });
    paintRegion(g, [[-80, 690], [2160, 690], [2160, 900], [-80, 900]], '#5f96b4', r, { size: 16, dens: 2, stretch: 5, a: 0.3, colAt: (x, y, rr) => jit(stopsAt([[690, '#a9cad6'], [780, '#5f96b4'], [900, '#3f7696']], y), rr, 10) });
    // the bridge: one span standing, the next one down in the river
    for (const x of [1500, 1900]) slab(g, x - 30, 560, x + 30, 760, '#9a968c', '#6a665e', { sw: 10, seed: x });
    for (const [a, b] of [[[1500, 566], [1900, 566]], [[1500, 500], [1900, 500]], [[1100, 760], [1500, 566]], [[1130, 700], [1500, 500]]]) ink(g, [a, b], 12, { col: css('#4a4844'), t0: 0, t1: 0, min: 0.9 });
    for (let i = 0; i < 9; i++) { const x = 1500 + i * 50; ink(g, [[x, 566], [x + (i % 2 ? 50 : 0), 500]], 6, { col: css('#4a4844'), t0: 0, t1: 0, min: 0.9, seed: i }); ink(g, [[x - 400 + i * 4, 760 - i * 24], [x - 370 + i * 4, 700 - i * 25]], 5, { col: css('#4a4844'), a: 0.9, t0: 0, t1: 0, min: 0.9, seed: 20 + i }); }
    const near = [[-80, 1140]]; for (let x = -80; x <= 2160; x += 20) near.push([x, 880 + 10 * Math.sin(x / 300)]); near.push([2160, 1140]);
    paintRegion(g, near, '#7f9a5c', r, { size: 16, dens: 2.2, stretch: 2.4, a: 0.3, colAt: (x, y, rr) => jit(stopsAt([[870, '#9ab366'], [1000, '#7f9a5c'], [1140, '#6b8946']], y), rr, 12) });
    blades(g, -80, 2160, x => 884 + 10 * Math.sin(x / 300), 700, r, ['#5e7f3a', '#7a9a48', '#93ad58', '#4c6a30'], 18, { depth: 230, a: 0.7 });
    paperOver(g, 2240, 1200, 0.3);
  });
  return { back };
}, (g, local, t, S) => {
  const tt = on2(t), D = CUE.tokyo - CUE.elbe, u = local / D, meet = CUE.elbe + 4.6, a = seg(tt, CUE.elbe + 0.2, meet), sh = seg(tt, meet + 0.1, meet + 0.5), done = CUE['elbe-say2'] + 2.2, joy = E.out3(seg(tt, done, done + 0.5));
  g.save(); cam(g, lerp(960, 960, u), lerp(560, 530, E.io2(u)), lerp(1.0, 1.14, E.io2(u)));
  plateDraw(g, S.back);
  for (let i = 0; i < 4; i++) wave(g, tt, 730 + i * 36, 2 + i, 150 + i * 30, null, '#e6f2f4', i * 2.7, 0.7);
  for (let i = 0; i < 9; i++) { const v = (tt - done - i * 0.12) / 4; if (v > 0 && v < 1) bird(g, 700 + i * 60 + v * 300, 620 - v * 420 + 30 * Math.sin(i * 2), 16, Math.sin(tt * 14 + i), css('#f6f6f0', 1 - v * 0.6)); }
  const w = a < 1 ? walk(tt) : { stride: 0, bob: 0 }, hand = [960, 742 + (sh >= 1 && tt < meet + 2.4 ? 10 * Math.sin(tt * 11) : 0)], up = [-2.0 + 0.15 * Math.sin(tt * 9), -1.6];
  person(g, lerp(240, 884, a), 1016, 1.1, Object.assign({ who: 'gi', reachR: sh > 0 ? [lerp(900, hand[0], sh), lerp(800, hand[1], sh)] : undefined, armL: joy > 0 ? [lerp(1.74, up[0], joy), lerp(1.64, up[1], joy)] : undefined, look: [0.9, 0], smile: 0.3 + 0.6 * sh, mouth: joy * 0.5, brow: 0.3 * sh + 0.5 * joy, blink: blinkAt(tt, 1) }, w));
  person(g, lerp(1700, 1036, a), 1016, 1.1, Object.assign({ who: 'soviet', flip: true, reachR: sh > 0 ? [lerp(1020, hand[0], sh), lerp(800, hand[1], sh)] : undefined, armL: joy > 0 ? [lerp(1.74, up[0], joy), lerp(1.64, up[1], joy)] : undefined, look: [0.9, 0], smile: 0.3 + 0.6 * sh, mouth: joy * 0.5, brow: 0.3 * sh + 0.5 * joy, blink: blinkAt(tt, 4) }, w));
  g.restore();
}, { in: { type: 'dissolve', dur: 0.8 } });

// ---------- 9. Tokyo Bay. On a battleship's deck, under the great guns, the surrender is signed. Then aircraft pass overhead. ----------
shot('tokyo', CUE.tokyo, CUE.dawn, () => {
  const r = RNG(909), sky = [[0, '#6f9cc4'], [360, '#b9d0d8'], [560, '#f0e2c4']];
  const back = makePlate(-80, -60, 2240, 1200, 1.25, g => {
    g.save(); g.translate(-80, -60); paintSky(g, 2240, 700, sky, r, { n: 1500, var: 6 }); g.restore();
    cumulus(g, 1500, 220, 560, 120, FAIR_CLOUD, r, { n: 6, front: 0 });
    paintRegion(g, [[-80, 580], [2160, 580], [2160, 860], [-80, 860]], '#5f8aa4', r, { size: 16, dens: 2, stretch: 5, a: 0.3, cols: ['#5f8aa4', '#7aa2b8', '#4f7a94'] });
    paintRegion(g, [[900, 584], [1100, 500], [1260, 430], [1420, 500], [1700, 584]], '#9fb0c4', r, { size: 12, dens: 2, a: 0.25, cols: ['#9fb0c4', '#b4c2d2'] }); fillPts(g, [[1196, 462], [1260, 430], [1324, 462], [1290, 470], [1262, 458], [1230, 472]], css('#f4f6f8', 0.9));
    for (let i = 0; i < 8; i++) destroyer(g, 700 + i * 190 + r() * 60, 596 + r() * 20, 0.16 + r() * 0.1, 0);
    turret(g, 470, 830, 1.0);
    const deck = [[-80, 820], [2160, 820], [2160, 1140], [-80, 1140]];
    paintRegion(g, deck, '#b9a47c', r, { size: 16, dens: 2, stretch: 6, a: 0.3, cols: ['#b9a47c', '#c9b48c', '#a9946c'] });
    for (let i = 0; i < 9; i++) ink(g, [[-80, 840 + i * i * 4.2], [2160, 840 + i * i * 4.2]], 2 + i * 0.3, { col: css('#7a6a4c'), a: 0.5, t0: 0, t1: 0, min: 0.9, seed: i });
    for (let i = 0; i < 13; i++) ink(g, [[780 + i * 110, 820], [780 + i * 110, 752]], 4, { col: css('#565d64'), t0: 0, t1: 0, min: 0.9, seed: i }); for (const y of [752, 786]) ink(g, [[780, y], [2160, y]], 3, { col: css('#565d64'), t0: 0, t1: 0, min: 0.9 });
    paperOver(g, 2240, 1200, 0.3);
  });
  return { back };
}, (g, local, t, S) => {
  const tt = on2(t), D = CUE.dawn - CUE.tokyo, u = local / D, s0 = CUE.tokyo + 1.6, s1 = CUE['tokyo-say2'] - 1.0, signing = seg(tt, s0, s0 + 0.5) * (1 - seg(tt, s1, s1 + 0.5)), over = CUE['tokyo-say2'];
  g.save(); cam(g, lerp(1000, 1040, E.io2(u)), lerp(560, 520, E.io2(u)), lerp(1.0, 1.1, E.io2(u)));
  plateDraw(g, S.back);
  for (let i = 0; i < 7; i++) { const v = (tt - over + 0.4 - Math.abs(i - 3) * 0.22) / 3.6; if (v > 0 && v < 1) fighter(g, lerp(-200, 2300, v), 150 + Math.abs(i - 3) * 20 + i * 26, 0.34, 0, tt, { col: '#3f5f86', sh: '#2c4464' }); }
  for (const [i, x] of [1560, 1700, 1840].entries()) person(g, x, 990, 0.92, { who: i === 1 ? 'officer' : 'gi', flip: true, look: [0.8, 0.2], smile: 0.1, blink: blinkAt(tt, 7 + i) });
  tableP(g, 860, 760, 380, 230, { col: '#4d6a58' });
  slab(g, 960, 748, 1120, 760, '#f6f0e0', '#d6cdb6', { sw: 2, lw: 1.4, seed: 71, rough: 0.5 });
  const pen = [1000 + 60 * ((tt * 0.8) % 1), 742 + 4 * Math.sin(tt * 16)];
  person(g, 780, 1020, 1.08, { who: 'envoy', lean: 0.16 * signing, reachR: signing > 0.05 ? [lerp(860, pen[0], signing), lerp(800, pen[1], signing)] : undefined, tilt: 0.12 * signing, look: [0.7, 0.9 * signing], smile: -0.1, blink: blinkAt(tt, 2) });
  person(g, 1330, 1020, 1.12, { who: 'officer', flip: true, armR: [1.2, 0.2], armL: [1.9, 2.9], look: [0.8, lerp(0.5, -0.7, seg(tt, over - 0.2, over + 0.4))], smile: 0.1 + 0.4 * seg(tt, over, over + 1), blink: blinkAt(tt, 3) });
  g.restore();
}, { in: { type: 'dissolve', dur: 0.8 } });

// ---------- 10. The morning after. Row on row of white stones, poppies in the grass, the sun coming up. ----------
shot('dawn', CUE.dawn, DUR, () => {
  const r = RNG(1010), sky = [[0, '#33456a'], [330, '#7f7a98'], [540, '#e6a47a'], [680, '#f8dca4']];
  const back = makePlate(-80, -160, 2240, 1400, 1.25, g => {
    g.save(); g.translate(-80, -160); paintSky(g, 2240, 860, sky, r, { n: 1500, var: 6 }); g.restore();
    const sun = g.createRadialGradient(1180, 690, 10, 1180, 690, 620); sun.addColorStop(0, css('#fff4d0', 0.95)); sun.addColorStop(0.12, css('#ffe2a0', 0.6)); sun.addColorStop(1, css('#ffd9a0', 0)); g.fillStyle = sun; g.fillRect(-80, -160, 2240, 900);
    cumulus(g, 500, 330, 620, 110, { sh: '#6a6a8c', mid: '#b08a94', lit: '#f6c8a0', hi: '#ffe9c8', base: '#5a5c80' }, r, { n: 6, front: 0 }); cumulus(g, 1700, 250, 520, 90, { sh: '#6a6a8c', mid: '#b08a94', lit: '#f6c8a0', hi: '#ffe9c8', base: '#5a5c80' }, r, { n: 5 });
    const far = [[-80, 800]]; for (let x = -80; x <= 2160; x += 20) far.push([x, 690 - 30 * Math.max(0, Math.sin(x / 380 + 1))]); far.push([2160, 800]);
    paintRegion(g, far, '#6f7f8a', r, { size: 14, dens: 2, stretch: 3, a: 0.3, cols: ['#6f7f8a', '#8090a0', '#5f6f7a'] });
    for (let i = 0; i < 12; i++) tree(g, -40 + i * 200 + r() * 80, 716, 80 + r() * 50, 7, ['#1f3326', '#2f4a34', '#486a44', '#7a9a5a'], r, { crownR: 34 + r() * 16, lumps: 5 });
    paintRegion(g, [[-80, 710], [2160, 710], [2160, 1240], [-80, 1240]], '#5f8250', r, { size: 16, dens: 2.2, stretch: 2.6, a: 0.3, colAt: (x, y, rr) => jit(stopsAt([[710, '#a9b870'], [860, '#6f9054'], [1240, '#3f6238']], y), rr, 12) });
    for (let k = 0; k < 11; k++) { const u = Math.pow(k / 10, 1.7), y = lerp(736, 1090, u), s = lerp(0.45, 3.0, u), gap = 62 * s; for (let x = -80 - (k % 2) * gap / 2 + (960 % gap); x < 2200; x += gap) headstone(g, x, y, s, r);
      if (k > 3) blades(g, -80, 2160, () => y, 160, r, ['#4e7a3a', '#6a9448', '#3f6230'], 8 * s, { depth: 10 * s, a: 0.7 }); }
    paperOver(g, 2240, 1400, 0.3);
  });
  const pop = []; for (let i = 0; i < 16; i++) pop.push([60 + i * 122 + r() * 60, 1090 + r() * 60, 150 + r() * 130, r() * 6]);
  return { back, pop };
}, (g, local, t, S) => {
  const tt = on2(t), D = DUR - CUE.dawn, u = local / D;
  g.save(); cam(g, 960, lerp(640, 470, E.io2(u)), lerp(1.12, 1.0, E.io2(u)));
  plateDraw(g, S.back);
  for (let i = 0; i < 7; i++) { const v = ((tt - CUE.dawn) / 13 + i * 0.045) % 1.4; bird(g, lerp(-100, 2100, v) + i * 30, 260 + 60 * Math.sin(i * 1.9) - v * 90, 15, Math.sin(tt * 12 + i), css('#2a2c3c', 0.85)); }
  for (const [x, y, h, ph] of S.pop) poppy(g, x, y, h, 0.16 * Math.sin(tt * 1.3 + ph) + 0.05 * Math.sin(tt * 3.1 + ph * 2), Math.round(x));
  g.restore();
  const dark = 1 - E.io2(seg(t, CUE.dawn, CUE.dawn + 9)); if (dark > 0) { g.fillStyle = css('#141a30', 0.42 * dark); g.fillRect(0, 0, W, H); }
  motes(g, t, 30, 8, [200, 300, 1500, 600], '#fff2d4', 0.35);
}, { in: { type: 'dissolve', dur: 1.2 } });
