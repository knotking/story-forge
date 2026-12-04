// ================= shots 5 to 8 (the refrigerator, the hearing aid, the camera, the blouse) =================
// ---------- 5. The refrigerator. Szilard swings the door open, cold rolls out, Einstein approves. ----------
shot('fridge', CUE.fridge, CUE.hearing, () => {
  const back = roomPlate(55, { wall: '#bcd0c4', wallCols: ['#bcd0c4', '#c9dbd0', '#aac0b4'], wains: '#e6e0cc', floor: '#9a8468', floorCols: ['#9a8468', '#a8927a', '#86705a'], floorY: 880,
    win: { x: 1380, y: 160, w: 380, h: 440, sky: [[0, '#9cc0dc'], [440, '#e9e2cc']], paint: (g, r) => { tree(g, 1560, 640, 300, 22, ['#26401f', '#3f5f2e', '#62843f', '#9bb866'].map(c => mixv(c, '#c8d4dc', 0.3)), r, { crownR: 120, lumps: 7 }); } },
    extra: (g, r) => {
      for (let i = 0; i < 26; i++) { const x = -60 + i * 80; seam(g, [[x, 680], [x + 1, 860]], 1.6, '#b9b29c', i, 0.6); }
      shelf(g, r, 120, 330, 330, ['#d9a441', '#b5564a', '#efe9dc', '#7a9ab0'], 7);
      for (let i = 0; i < 3; i++) cels(g, ring(170 + i * 110, 300 - (i % 2) * 6, 22 + i * 4, 30), { base: ['#d9cdb0', '#b5564a', '#7a9ab0'][i], sh: '#6a5a4a', sw: 5, L: LIGHT, line: P.ink, lw: 2, seed: i });
    } });
  return { back, r: RNG(5) };
}, (g, local, t, S) => {
  const tt = on2(t), D = CUE.hearing - CUE.fridge, pull = CUE.fridge + 2.6;
  g.save(); cam(g, lerp(900, 940, E.io2(local / D)), lerp(548, 530, E.io2(local / D)), lerp(1.02, 1.12, E.io2(local / D)));
  plateDraw(g, S.back);
  // door: a tug back first (anticipation), then it swings
  const open = kf(tt, [[pull - 0.35, 0], [pull - 0.1, -0.03, E.out2], [pull + 0.5, 1, E.out3], [pull + 0.8, 0.94, E.io2]]), op = Math.max(0, open);
  fridge(g, 760, 900, 1.5, op, S.r);
  if (op > 0.3) mist(g, 760, 640, tt, seg(tt, pull + 0.2, pull + 1.2), 12);
  const nod = Math.sin(Math.PI * seg(tt, pull + 1.4, pull + 1.9)) + Math.sin(Math.PI * seg(tt, pull + 2.0, pull + 2.5));
  person(g, 400, 1010, 1.16, { who: 'mid', armL: [1.8, 1.6], armR: kf(tt, [[pull + 2.6, [1.4, 1.5]], [pull + 2.95, [0.3, -1.2], E.out3]]), tilt: 0.05 + 0.1 * nod, bob: 3 * nod, look: [0.9, 0.1], brow: seg(tt, pull + 0.3, pull + 0.6), smile: lerp(0.3, 1, seg(tt, pull + 0.6, pull + 1.2)), blink: blinkAt(tt, 4) });
  const hx_ = 760 + (84 - 168 * Math.cos(op * 1.25) + 15) * 1.5, lean = kf(tt, [[pull - 0.35, 0], [pull - 0.1, 0.05, E.out2], [pull + 0.5, -0.06, E.out3]]);
  person(g, 1030, 1010, 1.1, { who: 'szilard', flip: true, lean, reachR: [hx_ + 14, 650], bendR: -1, armL: [1.4, 1.5], tilt: -0.04, look: [0.8, 0.3], smile: 0.7, blink: blinkAt(tt, 5) });
  if (op > 0.8) sparks(g, 700, 600, 50, tt, 5, css('#f4fbff'), 14, 0.8 * (1 - seg(tt, pull + 3, pull + 4)));
  g.restore();
}, { in: { type: 'dissolve', dur: 0.6 } });

// ---------- 6. The hearing aid. He plays; the sound reaches her through the little box; her face lifts. ----------
shot('hearing', CUE.hearing, CUE.camera, () => {
  const back = roomPlate(66, { wall: '#c9a092', wallCols: ['#c9a092', '#d6b0a0', '#b98e82'], wains: '#7a5648', floor: '#6f4e3c', floorCols: ['#6f4e3c', '#80604a', '#5c4032'], floorY: 880,
    win: { x: 760, y: 150, w: 400, h: 470, sky: [[0, '#6f7fa6'], [260, '#c99a9a'], [470, '#f3cf9a']], frame: '#e6d6bc' },
    extra: (g, r) => {
      slab(g, 1480, 560, 1900, 880, '#3a2c28', '#241a18', { sw: 14, seed: 3 }); slab(g, 1460, 540, 1920, 570, '#4a3832', '#2c201c', { sw: 6, seed: 4 });      // an upright piano against the wall
      for (let i = 0; i < 14; i++) slab(g, 1500 + i * 28, 640, 1524 + i * 28, 690, '#f3ecdc', '#cfc6b0', { sw: 2, lw: 1.4, seed: 10 + i, rough: 0.4 });
      for (const [x, y, w, h, c] of [[180, 240, 190, 250, '#8a9a7c'], [430, 300, 130, 170, '#b9a67c']]) { slab(g, x, y, x + w, y + h, '#8a6a3c', '#5e4628', { sw: 5, seed: x }); slab(g, x + 16, y + 16, x + w - 16, y + h - 16, c, mixv(c, '#20140e', 0.3), { sw: 8, lw: 1.6, seed: x + 1 }); }
    } });
  return { back };
}, (g, local, t, S) => {
  const tt = on2(t), D = CUE.camera - CUE.hearing, hear = CUE.hearing + 3.0, joy = E.out3(seg(tt, hear, hear + 0.5));
  g.save(); cam(g, lerp(930, 1010, E.io2(local / D)), lerp(545, 520, E.io2(local / D)), lerp(1.03, 1.16, E.io2(local / D)));
  plateDraw(g, S.back);
  // the violin sits at his shoulder; the bow arm saws on twos, with a breath between strokes
  const bow = Math.sin(tt * 4.2), sway = 0.035 * Math.sin(tt * 2.1);
  const vx = 610, vy = 652;
  const h = person(g, 540, 1010, 1.14, { who: 'mid', lean: sway, tilt: -0.14 + sway, reachL: [vx + 84, vy - 34], bendL: -1, reachR: [vx + 30 + bow * 34, vy + 40 - bow * 10], look: [0.6, 0.4], smile: 0.6, blink: blinkAt(tt, 6) || tt % 5 < 0.6 });
  violin(g, vx, vy, 1.0, -0.36 + sway);
  ink(g, [[h.R[0] - 40, h.R[1] - 96], [h.R[0] + 6, h.R[1] + 8]], 4, { col: css('#e9dfc4'), t0: 0, t1: 0.1, min: 0.8 });
  // sound travelling: arcs leave the violin and reach the box at her collar
  for (let i = 0; i < 5; i++) { const u = ((tt * 0.45 + i / 5) % 1), R = 60 + u * 520, a0 = -0.5, pts = []; for (let k = 0; k <= 14; k++) { const a = a0 + (k / 14) * 0.8; pts.push([vx + 30 + Math.cos(a) * R, vy - 20 + Math.sin(a) * R * 0.8]); } ink(g, pts, 5, { col: css('#fff2d4'), a: 0.6 * Math.sin(Math.PI * u), seed: i }); }
  const sx = 1290;
  const hs = person(g, sx, 1010, 1.08, { who: 'singer', flip: true, tilt: lerp(0.16, -0.06, joy), bob: -6 * Math.sin(Math.PI * seg(tt, hear, hear + 0.4)), armL: kf(tt, [[hear, [1.5, 1.5]], [hear + 0.45, [0.6, -2.3], E.out3]]), armR: kf(tt, [[hear + 0.1, [1.64, 1.6]], [hear + 0.55, [2.5, -0.8], E.out3]]),
    look: [lerp(0.2, 0.9, joy), lerp(1, 0, joy)], worry: 1 - joy, brow: joy * 0.8, smile: lerp(-0.7, 1, joy), mouth: seg(tt, hear + 1.2, hear + 1.6) * (0.4 + 0.3 * Math.sin(tt * 5)), blink: joy < 0.5 ? tt % 2.2 < 1.2 : blinkAt(tt, 7) });
  // the aid: a small box at the collar, a cord, an earpiece
  const bx = sx - 6, by = 1010 - 268 * 1.08;
  ink(g, catmull([[bx + 8, by - 10], [bx + 50, by - 60], [hs.head[0] + 50, hs.head[1] + 10]], false, 6), 3, { col: P.ink, t0: 0, t1: 0, min: 0.8 });
  slab(g, bx - 22, by - 16, bx + 22, by + 16, EI.brass, EI.brassSh, { sw: 4, lw: 2, seed: 8, rough: 0.5 }); fillPts(g, ring(bx, by, 8), css('#3a2c28'));
  cels(g, ring(hs.head[0] + 50, hs.head[1] + 6, 8, 10), { base: EI.brass, sh: EI.brassSh, sw: 2, L: LIGHT, line: P.ink, lw: 1.8, seed: 9 });
  if (joy > 0) for (let i = 0; i < 6; i++) { const u = ((tt * 0.28 + hash(i, 3)) % 1); note(g, 760 + i * 90 + 30 * Math.sin(tt + i), 560 - u * 300 + 40 * hash(i, 8), 1.1, 0.2 * Math.sin(tt * 2 + i), css(i % 2 ? '#fff2d4' : '#f3cf9a'), joy * Math.sin(Math.PI * u) * 0.9); }
  g.restore();
}, { in: { type: 'dissolve', dur: 0.6 } });

// ---------- 7. The camera. A cloud slides off the sun, the electric eye wakes, the iris closes by itself, click. ----------
shot('camera', CUE.camera, CUE.blouse, () => {
  const r = RNG(77), sky = [[0, '#5f8fbc'], [320, '#9cbfd8'], [640, '#e6dcc2'], [760, '#f2e2c4']], cloud = { sh: '#98a9c2', mid: '#dde1e4', lit: '#fbf3e4', hi: '#ffffff', base: '#8c9db6' };
  const back = makePlate(-80, -60, 2080, 1200, 1.25, g => {
    g.save(); g.translate(-80, -60); paintSky(g, 2080, 900, sky, r, { n: 1400, var: 6 }); g.restore();
    cumulus(g, 1500, 420, 520, 120, cloud, r, { n: 6 });
    const hedge = [[-80, 900]]; for (let x = -80; x <= 2000; x += 20) hedge.push([x, 700 - 30 * fbm(x / 160, 3, 7, 2)]); hedge.push([2000, 900]);
    paintRegion(g, hedge, '#5f7f4a', r, { size: 16, dens: 2.2, a: 0.32, cols: ['#5f7f4a', '#4c6a3a', '#7a9a58'] });
    tree(g, 1640, 880, 520, 40, ['#26401f', '#3f5f2e', '#62843f', '#9bb866'], r, { crownR: 220, lumps: 10, line: P.ink });
    paintRegion(g, rectP(-80, 860, 2000, 1140), '#8aa860', r, { size: 18, dens: 2.2, stretch: 3, a: 0.3, cols: ['#8aa860', '#7a9a50', '#9ab870'] });
    blades(g, -80, 2000, x => 880, 700, r, ['#5e7f3a', '#7a9a48', '#93ad58'], 20, { depth: 240, a: 0.7 });
    for (let i = 0; i < 40; i++) { const x = r() * 1900, y = 900 + r() * 200; fillPts(g, ring(x, y, 4 + r() * 3, 3 + r() * 2, 8), css(r() < 0.5 ? '#f6f1e2' : '#f0d878')); }
    paperOver(g, 2080, 1200, 0.3);
  });
  const cloudP = makePlate(0, 0, 900, 420, 1.2, g => { cumulus(g, 450, 250, 760, 190, { sh: '#8794ac', mid: '#c9d0d8', lit: '#f1ebdf', hi: '#ffffff', base: '#7a88a2' }, RNG(78), { n: 8, front: 2 }); });
  return { back, cloudP };
}, (g, local, t, S) => {
  const tt = on2(t), D = CUE.blouse - CUE.camera, clear = E.io2(seg(t, CUE.camera + 1.4, CUE.camera + 4.0)), click = CUE.camera + 5.4;
  const iris = kf(tt, [[CUE.camera + 2.2, 1], [CUE.camera + 2.6, 0.72, E.out3], [CUE.camera + 3.1, 0.72], [CUE.camera + 3.5, 0.42, E.out3], [CUE.camera + 4.0, 0.42], [CUE.camera + 4.3, 0.26, E.out3]]);
  g.save(); cam(g, lerp(960, 930, E.io2(local / D)), 540, lerp(1.0, 1.06, E.io2(local / D)));
  plateDraw(g, S.back);
  g.save(); g.globalCompositeOperation = 'screen'; const sun = g.createRadialGradient(330, 210, 20, 330, 210, 420); sun.addColorStop(0, css('#fff6d8', 0.95 * clear)); sun.addColorStop(0.25, css('#ffeeb8', 0.4 * clear)); sun.addColorStop(1, css('#ffeeb8', 0)); g.fillStyle = sun; g.fillRect(-100, -100, 1100, 900); g.restore();
  fillPts(g, ring(330, 210, 58, 58, 30), css('#fffbe8', 0.5 + 0.5 * clear));
  g.save(); g.translate(lerp(-120, -900, clear), 20); plateDraw(g, S.cloudP); g.restore();
  // he poses: stiff, then a real smile when the light arrives
  const pose = seg(tt, CUE.camera + 3.2, CUE.camera + 3.7), jump = Math.sin(Math.PI * seg(tt, click, click + 0.3));
  person(g, 1300, 1030, 1.15, { who: 'mid', armL: [1.9, 0.9], armR: [1.25, 2.2], tilt: lerp(0, -0.06, pose), look: [-0.8, 0], smile: lerp(0, 1, pose), brow: 0.3 * pose + jump, bob: -5 * jump, blink: tt >= click + 0.1 && tt < click + 0.45 });
  boxCamera(g, 640, 760, 1.25, iris, false);
  g.fillStyle = css('#2e2a20', 0.25 * (1 - clear)); g.fillRect(-100, -100, 2200, 1400);        // the garden is dull until the cloud moves off
  g.restore();
  // inset: the lens itself, so the iris can be seen closing
  const pop = E.out3(seg(tt, CUE.camera + 0.8, CUE.camera + 1.3)) * (1 - seg(tt, click + 0.9, click + 1.3));
  if (pop > 0.01) { g.save(); g.translate(330, 760); g.scale(pop, pop); cels(g, ring(0, 0, 232, 232, 50), { base: '#f1e8d2', sh: '#cdbf9c', sw: 10, L: LIGHT, line: P.ink, lw: 5, seed: 4 }); lensFront(g, 0, 0, 200, iris); g.restore(); }
  const fl = seg(tt, click, click + 0.09) * (1 - seg(tt, click + 0.09, click + 0.5)); if (fl > 0) { g.fillStyle = css('#fffaf0', fl * 0.9); g.fillRect(0, 0, W, H); }
}, { in: { type: 'dissolve', dur: 0.6 } });

// ---------- 8. The blouse. Ta-da. Then the pause, and the shrug. ----------
shot('blouse', CUE.blouse, CUE.ideas, () => {
  const back = roomPlate(88, { wall: '#e3d6bc', wallCols: ['#e3d6bc', '#ecdfc6', '#d6c8ac'], wains: '#b9a686', floor: '#8a7256', floorCols: ['#8a7256', '#9a8266', '#786248'], floorY: 880,
    win: { x: 150, y: 150, w: 360, h: 470, sky: [[0, '#a9c8dc'], [470, '#f0e6cc']] },
    extra: (g, r) => {
      shelf(g, r, 1380, 300, 420, ['#b5564a', '#7a9ab0', '#d9a441', '#8fae5c', '#efe9dc', '#9a4f5e'], 9);
      for (let i = 0; i < 5; i++) cels(g, ring(1420 + i * 84, 470 + (i % 2) * 8, 34, 26 + (i % 3) * 5), { base: ['#b5564a', '#7a9ab0', '#d9a441', '#efe9dc', '#9a4f5e'][i], sh: '#5a4a3a', sw: 6, L: LIGHT, line: P.ink, lw: 2, seed: i });        // bolts of cloth
      slab(g, 1380, 500, 1800, 516, EI.wood, EI.woodSh, { sw: 4, seed: 9 });
      tableP(g, 1340, 700, 520, 190, { col: '#9a7650' });
      ink(g, catmull([[1400, 696], [1500, 684], [1640, 700], [1760, 690]], false, 6), 7, { col: css('#d9a441'), t0: 0.1, t1: 0.1, seed: 4 });       // a tape measure
    } });
  return { back };
}, (g, local, t, S) => {
  const tt = on2(t), a1 = CUE['blouse-say1'], a2 = CUE['blouse-say2'], tada = E.out3(seg(tt, a1 + 0.1, a1 + 0.4)), shr = E.out3(seg(tt, a2 + 0.25, a2 + 0.5)) * (1 - 0.6 * seg(tt, a2 + 1.6, a2 + 2.2));
  const z = kf(t, [[CUE.blouse, 1.0], [a2 - 0.2, 1.08, E.io2], [a2 - 0.05, 1.08], [a2 + 0.12, 1.42, E.out3], [until('blouse'), 1.46, E.io2]]);     // a slow push, then a snap in for the punchline
  g.save(); cam(g, kf(t, [[a2 - 0.05, 930], [a2 + 0.12, 1090, E.out3]]), kf(t, [[a2 - 0.05, 545], [a2 + 0.12, 600, E.out3]]), z);
  plateDraw(g, S.back);
  blouseStand(g, 740, 1010, 1.75, 0.03 * Math.sin(tt * 1.4) * (1 - shr));
  person(g, 1140, 1020, 1.16, { who: 'mid', lean: -0.04 * tada * (1 - shr), bob: -4 * Math.sin(Math.PI * seg(tt, a1, a1 + 0.3)), shrug: shr,
    armL: kf(tt, [[a1, [1.74, 1.64]], [a1 + 0.35, [2.9, 3.3], E.out3], [a2 + 0.2, [2.9, 3.3]], [a2 + 0.5, [2.2, 3.5], E.out3], [a2 + 1.6, [2.2, 3.5]], [a2 + 2.2, [1.9, 2.6], E.io2]]),
    armR: kf(tt, [[a1 + 0.05, [1.4, 1.5]], [a1 + 0.4, [0.5, -0.6], E.out3], [a2 + 0.2, [0.5, -0.6]], [a2 + 0.5, [0.95, -0.35], E.out3], [a2 + 1.6, [0.95, -0.35]], [a2 + 2.2, [1.25, 0.5], E.io2]]),
    tilt: lerp(0, 0.1, shr), look: [lerp(-0.8, 0, seg(tt, a2 - 0.3, a2)), 0], brow: Math.max(0.5 * tada, shr), smile: lerp(0.9, 0.5, shr), blink: (tt > a2 - 0.1 && tt < a2 + 0.12) || blinkAt(tt, 8) });
  g.restore();
}, { in: { type: 'dissolve', dur: 0.6 } });
