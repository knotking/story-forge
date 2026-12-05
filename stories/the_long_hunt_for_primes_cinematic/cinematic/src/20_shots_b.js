// ================= shots 5 to 8 (Riemann's road at dusk, the lock of 1976, the blackboard of 2002, the night sky) =================
// ---------- 5. The hypothesis as a picture: lamps coming on along one straight road, as far as anyone has looked. An illustration, not the mathematics. ----------
const VP = [1060, 600];
const lampAt = k => { const d = 1 / (1 + k * 0.42); return [VP[0] + (640 - VP[0]) * d, VP[1] + (1090 - VP[1]) * d, d]; };
shot('riemann', CUE.riemann, CUE.lock, () => {
  const r = RNG(85), DUSK = { lx: 0.6, ly: -0.6 };
  const back = makePlate(-80, -60, 2080, 1200, 1.25, g => {
    g.save(); g.translate(-80, -60); paintSky(g, 2080, 700, [[0, '#3c3f78'], [260, '#7a5f96'], [480, '#d98a7a'], [620, '#f6c88a'], [700, '#f9dca4']], r, { n: 1500, var: 7 }); g.restore();
    stratus(g, 600, 380, 900, 18, '#6a5a8c', '#f0a890', r); stratus(g, 1500, 470, 700, 14, '#8a6a96', '#f6c0a0', r);
    const far = [[-80, 700]]; for (let x = -80; x <= 2000; x += 20) far.push([x, 600 - 50 * Math.max(0, Math.sin(x / 360 + 2.2)) * (0.6 + 0.4 * fbm(x / 140, 2, 5, 2))]); far.push([2000, 700]);
    paintRegion(g, far, '#6a5f8c', r, { size: 14, dens: 2, stretch: 3, a: 0.3, cols: ['#6a5f8c', '#7a6c98', '#5c527c'] }); hazeBand(g, -80, 2000, 610, 30, '#f6c8a0', 0.25, r);
    paintRegion(g, rectP(-80, 606, 2000, 1140), '#4a5a4c', r, { size: 18, dens: 2.2, stretch: 3, a: 0.3, colAt: (x, y, rr) => jit(stopsAt([[606, '#7a7c6c'], [800, '#4f5f50'], [1140, '#33443c']], y), rr, 12) });
    paintRegion(g, [[VP[0] - 4, VP[1] + 6], [VP[0] + 4, VP[1] + 6], [1560, 1140], [520, 1140]], '#b9a48a', r, { size: 22, dens: 2, stretch: 2, ang: 1.4, angVar: 0.4, a: 0.3, cols: ['#b9a48a', '#c9b498', '#a08c74'] });
    blades(g, -80, 2000, x => 1000 + 0.05 * Math.abs(x - 1000), 500, r, ['#33443c', '#4f5f50', '#2a3832'], 20, { depth: 140, a: 0.7 });
    tree(g, 1700, 860, 420, 32, ['#1c2a2c', '#2a3c3a', '#3f5448', '#6a7c5c'], r, { crownR: 170, lumps: 9, bark: '#2a2630', barkDk: '#17141c', barkLt: '#4a4450' });
    for (let k = 0; k < 12; k++) { const [x, y, d] = lampAt(k); ink(g, [[x, y], [x + 2 * d, y - 300 * d]], 12 * d, { col: css('#2a2630'), t0: 0.02, t1: 0.1, min: 0.6, seed: k }); fillPts(g, ring(x + 2 * d, y - 318 * d, 22 * d, 26 * d, 14), css('#4a4658')); }
    paperOver(g, 2080, 1200, 0.3);
  });
  return { back, DUSK };
}, (g, local, t, S) => {
  const tt = on2(t), D = CUE.lock - CUE.riemann, u = local / D;
  g.save(); cam(g, lerp(940, 1000, E.io2(u)), lerp(580, 540, E.io2(u)), lerp(1.0, 1.14, E.io2(u)));
  plateDraw(g, S.back);
  for (let k = 0; k < 12; k++) {                                       // the same times as the notes in the sound
    const on = seg(tt, CUE.riemann + 1.0 + k * 0.55 * (k < 7 ? 1 : 0.5) + (k >= 7 ? 1.9 : 0), CUE.riemann + 1.2 + k * 0.55 * (k < 7 ? 1 : 0.5) + (k >= 7 ? 1.9 : 0)); if (on <= 0) continue;
    const [x, y, d] = lampAt(k), fl = 0.9 + 0.1 * Math.sin(t * 3 + k);
    glowDot(g, x + 2 * d, y - 318 * d, 150 * d * fl, '#ffd98a', 0.55 * on); fillPts(g, ring(x + 2 * d, y - 318 * d, 15 * d, 18 * d, 12), css('#fff3c4', on));
  }
  g.fillStyle = css('#1c2420', 0.4); g.beginPath(); g.ellipse(1300, 1016, 90, 12, 0, 0, TAU); g.fill();
  person(g, 1270, 1014, 0.8, { who: 'riemann', L: S.DUSK, armL: [1.3, 0.9], armR: [1.85, 2.25], tilt: 0.03 + 0.01 * Math.sin(tt), look: [-0.9, -0.4], brow: 0.5, smile: 0.2, worry: 0.4, blink: blinkAt(tt, 5) });
  g.restore();
}, { in: { type: 'dip', dur: 1.0, color: '#2a2240' } });

// ---------- 6. 1976. A terminal prints a very long prime; the lock snaps shut on it. ----------
const BIG = '170141183460469231731687303715884105727';                   // 2^127 - 1, a prime (see research.md)
const SNAP = CUE.proof - 2.6;                                            // the sound uses the same time
shot('lock', CUE.lock, CUE.proof, () => {
  const back = roomPlate(96, { wall: '#7fa39a', wallCols: ['#7fa39a', '#8fb0a6', '#6f9088'], floor: '#5a4a3c', floorCols: ['#5a4a3c', '#6a5848'], floorY: 1000,
    win: { x: 1380, y: 130, w: 400, h: 430, sky: [[0, '#8fb8d8'], [430, '#e6e2cc']], frame: '#e6dcc2' },
    extra: (g, r) => { shelf(g, r, 160, 520, 420, ['#c9703c', '#3f6f8a', '#d9c7a0', '#6a7684', '#a8443c'], 14); slab(g, 760, 200, 1100, 440, '#f1ead6', '#c9c0a8', { sw: 5, seed: 4 }); for (let i = 0; i < 7; i++) seam(g, [[790, 240 + i * 26], [1070 - r() * 90, 240 + i * 26]], 2, css('#8a8474'), i, 0.6); } });
  return { back };
}, (g, local, t, S) => {
  const tt = on2(t), D = CUE.proof - CUE.lock, u = local / D, typ = seg(tt, CUE.lock + 0.6, SNAP - 0.4), shut = E.out3(seg(tt, SNAP - 0.12, SNAP)), glad = E.out3(seg(tt, SNAP, SNAP + 0.4));
  g.save(); cam(g, lerp(960, 1000, E.io2(u)), lerp(560, 590, E.io2(u)), lerp(1.0, 1.12, E.io2(u)));
  plateDraw(g, S.back);
  person(g, 1030, 1420, 1.8, { who: 'coder', reachL: [760 + 40 * Math.sin(tt * 9) * (1 - shut), 800], reachR: shut ? [1330, 700] : [900 + 40 * Math.cos(tt * 11), 800], tilt: -0.05 + 0.09 * glad, look: [lerp(-0.9, 0.9, shut), 0.4], brow: glad, smile: 0.3 + 0.6 * glad, blink: blinkAt(tt, 6) });
  tableP(g, 200, 820, 1560, 330, { col: '#9a7650' });
  slab(g, 430, 430, 900, 800, '#d9d2bc', '#a8a08a', { sw: 12, lw: 3.2, seed: 5 }); slab(g, 470, 468, 860, 700, '#16241c', '#0c1610', { sw: 0, lw: 2.4, seed: 6 });
  slab(g, 640, 792, 1000, 822, '#c9c2ac', '#98907a', { sw: 5, seed: 7 }); for (let i = 0; i < 11; i++) seam(g, [[660 + i * 30, 800], [680 + i * 30, 800]], 5, css('#8a8474'), i, 0.8);
  const n = Math.round(BIG.length * typ); g.save(); g.font = '600 40px "Courier New", monospace'; g.fillStyle = css('#8cf0a0'); g.textBaseline = 'middle';
  for (let row = 0; row < 3; row++) g.fillText(BIG.slice(0, n).slice(row * 13, row * 13 + 13), 498, 520 + row * 58); 
  if (Math.floor(tt * 3) % 2 === 0 && n < BIG.length) g.fillRect(498 + (n % 13) * 24, 500 + Math.floor(n / 13) * 58, 20, 40);
  g.restore(); glowDot(g, 665, 584, 330, '#8cf0a0', 0.1);
  padlock(g, 1400, 820, 1.25, 1 - shut);
  if (glad > 0 && glad < 1 || (tt > SNAP && tt < SNAP + 0.5)) sparks(g, 1400, 560, 80, tt, 7, css('#fff4c2'), 4, 1 - seg(tt, SNAP + 0.3, SNAP + 0.5));
  g.restore();
}, { in: { type: 'dissolve', dur: 0.8 } });

// ---------- 7. 2002. Three people at a blackboard: the answer goes up. ----------
shot('proof', CUE.proof, CUE.stars, () => ({ back: boardPlate(107, '#d9d2bc', ['#d9d2bc', '#e3dcc8', '#c9c2aa'], '#7a6a58') }), (g, local, t, S) => {
  const tt = on2(t), D = CUE.stars - CUE.proof, u = local / D, w0 = CUE['proof-say1'] + 0.4, f1 = said(7, 0.84), f2 = said(7, 0.93), joy = E.out3(seg(tt, CUE.stars - 3.4, CUE.stars - 3.0));
  g.save(); cam(g, lerp(1000, 1010, E.io2(u)), lerp(550, 535, E.io2(u)), lerp(1.0, 1.05, E.io2(u)));
  plateDraw(g, S.back);
  chalkText(g, 'Is n prime?', 250, 300, 84, seg(tt, w0, w0 + 1.4)); 
  chalkText(g, 'A test for every n', 250, 450, 100, seg(tt, w0 + 1.8, w0 + 4.2), '#f3dc8a'); chalk(g, [[250, 482], [1070, 476]], 6, seg(tt, w0 + 4.2, w0 + 4.9), '#f3dc8a', 3);
  for (const [i, [word, tm]] of [['fast', f1], ['never wrong', f2], ['no unproved assumption', f2 + 0.9]].entries()) {
    const y = 600 + i * 92; chalkText(g, word, 340, y, 64, seg(tt, tm, tm + 0.6)); chalk(g, [[256, y - 22], [276, y - 2], [316, y - 52]], 7, seg(tt, tm + 0.3, tm + 0.7), '#a9e08a', 9 + i);
  }
  const writing = tt > w0 && tt < w0 + 4.9;
  person(g, 1250, 1040, 1.08, { who: 'prof', reachL: [1160, writing ? 520 + 20 * Math.sin(tt * 9) : 700 - 40 * joy], armR: [1.5, 1.45], tilt: -0.05 + 0.1 * joy, look: [lerp(-1, 0.6, joy), -0.2], brow: 0.3 + 0.6 * joy, smile: 0.3 + 0.7 * joy, blink: blinkAt(tt, 7) });
  person(g, 1590, 1050, 1.02, { who: 'kayal', armL: [1.74, 1.64], armR: joy > 0 ? kf(tt, [[CUE.stars - 3.4, [1.4, 1.5]], [CUE.stars - 3.0, [-0.9, -1.4], E.out3]]) : [1.4, 1.5], bob: -8 * Math.sin(Math.PI * seg(tt, CUE.stars - 3.4, CUE.stars - 2.9)), tilt: 0.05, look: [-0.9, -0.3], brow: joy, smile: 0.4 + 0.6 * joy, mouth: 0.4 * joy, blink: blinkAt(tt, 8) });
  person(g, 1790, 1060, 1.0, { who: 'saxena', armL: joy > 0 ? kf(tt, [[CUE.stars - 3.3, [1.74, 1.64]], [CUE.stars - 2.9, [4.0, 4.5], E.out3]]) : [1.74, 1.64], armR: [1.4, 1.5], tilt: -0.04, look: [-0.9, -0.3], brow: joy, smile: 0.4 + 0.6 * joy, blink: blinkAt(tt, 9) });
  g.restore();
  motes(g, t, 18, 8, [200, 150, 1400, 600], '#fff2d4', 0.25);
}, { in: { type: 'dissolve', dur: 0.8 } });

// ---------- 8. The night sky. The primes go on like stars; there is still so much to find. ----------
shot('stars', CUE.stars, DUR, () => {
  const r = RNG(118), hillY = x => 900 - 80 * Math.exp(-Math.pow((x - 1300) / 560, 2)) + 0.00002 * Math.pow(x - 900, 2);
  const back = makePlate(-60, -460, 2040, 1640, 1.2, g => {
    g.save(); g.translate(-60, -460); paintSky(g, 2040, 1400, [[0, '#0d1634'], [500, '#1a2a56'], [1000, '#324a84'], [1300, '#6a78a8'], [1400, '#9a96b8']], r, { n: 2200, var: 7 }); g.restore();
    for (let i = 0; i < 520; i++) { const u = r(); dab(g, lerp(2100, -200, u) + gauss(r) * 120, lerp(700, -420, u) + gauss(r) * 110, 40 + r() * 120, 10 + r() * 26, 0.5, jit('#8fa2d6', r, 20), 0.05 + 0.06 * r(), r); }
    for (let i = 0; i < 700; i++) { const x = -60 + r() * 2040, y = -460 + Math.pow(r(), 1.2) * 1300, s = r() < 0.06 ? 3.2 + r() * 2 : 0.8 + r() * 1.6; g.fillStyle = css(r() < 0.3 ? '#ffe9c4' : '#f4f6ff', 0.5 + 0.5 * r()); g.beginPath(); g.ellipse(x, y, s, s * (0.8 + 0.3 * r()), r() * 3, 0, TAU); g.fill(); }
    const far = [[-60, 1180]]; for (let x = -60; x <= 1980; x += 20) far.push([x, 850 - 30 * Math.max(0, Math.sin(x / 300 + 2)) * (0.6 + 0.4 * fbm(x / 140, 2, 5, 2))]); far.push([1980, 1180]);
    paintRegion(g, far, '#2c3f6a', r, { size: 14, dens: 2, stretch: 3, a: 0.3, cols: ['#2c3f6a', '#35487a', '#26365c'] });
    const hill = [[-60, 1180]]; for (let x = -60; x <= 1980; x += 16) hill.push([x, hillY(x)]); hill.push([1980, 1180]);
    paintRegion(g, hill, '#1f3340', r, { size: 16, dens: 2.2, stretch: 2.4, a: 0.3, colAt: (x, y, rr) => jit(stopsAt([[800, '#2c4a52'], [960, '#1f3340'], [1100, '#16262f']], y), rr, 10) });
    blades(g, -60, 1980, hillY, 800, r, ['#2c4a52', '#3a5a5c', '#1f3340'], 18, { depth: 240, a: 0.7 });
    tree(g, 520, hillY(520) + 8, 300, 26, ['#101f2a', '#1a2f3a', '#24424c', '#3a5f68'], r, { crownR: 130, lumps: 8, bark: '#22262e', barkDk: '#12141a', barkLt: '#3a4450' });
    paperOver(g, 2040, 1640, 0.3);
  });
  const P12 = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53];
  return { back, hillY, tw: P12.map((p, i) => [140 + hash(i, 11) * 1640, 560 - i * 56 + hash(i, 12) * 60, 2.4 + hash(i, 13) * 2, hash(i, 14) * 6, p]) };
}, (g, local, t, S) => {
  const tt = on2(t), D = DUR - CUE.stars, u = local / D, NIGHT = { lx: -0.5, ly: -0.85 };
  g.save(); cam(g, 960, lerp(610, 230, E.io3(seg(local, 1.5, D - 1.5))), lerp(1.12, 1.0, E.io2(u)));
  plateDraw(g, S.back);
  for (const [i, [x, y, s, ph, p]] of S.tw.entries()) {
    const k = 0.5 + 0.5 * Math.sin(t * 1.3 + ph), a = seg(t, CUE.stars + 1.0 + i * 0.3, CUE.stars + 1.8 + i * 0.3);
    g.fillStyle = css('#ffffff', 0.3 + 0.6 * k); g.beginPath(); g.arc(x, y, s * (0.8 + 0.5 * k), 0, TAU); g.fill();
    ink(g, [[x - s * 5 * k, y], [x + s * 5 * k, y]], 1.6, { col: css('#ffffff'), a: 0.5 * k }); ink(g, [[x, y - s * 5 * k], [x, y + s * 5 * k]], 1.6, { col: css('#ffffff'), a: 0.5 * k });
    txt(g, String(p), x + 30, y - 22, 34, '#ffe9c4', a * 0.85);
  }
  const gx = 1300, gy = S.hillY(1300) + 26, up = E.out3(seg(tt, CUE.stars + 0.8, CUE.stars + 1.4));
  g.fillStyle = css('#0c1620', 0.4); g.beginPath(); g.ellipse(gx - 30, gy + 2, 90, 12, 0, 0, TAU); g.fill();
  person(g, gx, gy, 0.7, { who: 'prof', L: NIGHT, col: { coat: '#4f5a72', coatSh: '#343c52', trousers: '#3a3c50', trSh: '#26283a', skin: '#8f7068', skinSh: '#6a5258', hair: '#22222e', hairSh: '#12121a', shirt: '#c9cce0', tie: '#4f5a72' },
    armL: [1.3, 0.9], armR: [1.85, 2.25], tilt: -0.02 - 0.16 * up + 0.01 * Math.sin(tt * 1.1), look: [-0.5, -up], smile: 0.4 + 0.5 * seg(tt, CUE.stars + 3.4, CUE.stars + 4.2), brow: 0.5 * up, blink: blinkAt(tt, 10) });
  g.restore();
}, { in: { type: 'dip', dur: 1.2, color: '#0b1226' } });
