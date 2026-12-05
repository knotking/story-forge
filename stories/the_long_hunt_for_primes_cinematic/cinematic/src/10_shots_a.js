// ================= The Long Hunt for Primes: shots 1 to 4 (the shore, the sieve, Fermat's candle, the blackboard of 1800) =================
const ORDER = ['sand', 'sieve', 'fermat', 'gauss', 'riemann', 'lock', 'proof', 'stars'];
const until = id => { const n = ORDER[ORDER.indexOf(id) + 1]; return n ? CUE[n] : DUR; };
const LABELS = [['sand', 'Euclid', 'ancient Greece'], ['sieve', 'The sieve of Eratosthenes', 'around 230 BC'], ['fermat', 'Fermat’s little theorem', 'the 1600s'],
  ['gauss', 'How many primes?', 'around 1800 · Gauss and Legendre'], ['riemann', 'The Riemann hypothesis', 'still unproved'], ['lock', 'Public key cryptography', '1976'],
  ['proof', 'A fast test that is never wrong', '2002 · Agrawal, Kayal and Saxena']];
function overlay(g, t) {
  for (const [id, title, sub] of LABELS) {
    const t0 = id === 'sand' ? CUE['sand-say2'] - 0.4 : CUE[id] + 0.5, a = Math.min(seg(t, t0, t0 + 0.6), 1 - seg(t, until(id) - 0.9, until(id) - 0.4)); if (a <= 0) continue;
    caption(g, title, { x: 96, y: 124, align: 'left', size: 56, weight: 600, a }); caption(g, sub, { x: 99, y: 170, align: 'left', size: 30, italic: true, a: a * 0.92 });
  }
  const e = seg(t, said(8, 1) + 0.3, said(8, 1) + 1.5);
  if (e > 0) { caption(g, 'The Long Hunt for Primes', { y: 300, size: 92, weight: 600, a: e }); caption(g, 'after the lecture “A History of Primes” by Manindra Agrawal', { y: 362, size: 32, italic: true, a: e * 0.9 }); }
}

// ---------- 1. The shore. A man in a white robe writes primes in the sand; the row runs off toward the horizon. ----------
const SANDP = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43];
shot('sand', CUE.sand, CUE.sieve, () => {
  const r = RNG(41), sky = [[0, '#6d9fc6'], [330, '#a9cbdc'], [560, '#ecdcb8'], [640, '#f6e6c2']], cloud = { sh: '#a9b6c8', mid: '#e4e6e4', lit: '#fdf5e4', hi: '#ffffff', base: '#98a8bc' };
  const shore = x => 700 + 22 * Math.sin(x / 300 + 0.6) + 0.02 * (x - 400);
  const back = makePlate(-120, -80, 2300, 1300, 1.25, g => {
    g.save(); g.translate(-120, -80); paintSky(g, 2300, 760, sky, r, { n: 1500, var: 6 }); g.restore();
    cumulus(g, 1420, 250, 640, 150, cloud, r, { n: 7, front: 0 }); cumulus(g, 380, 330, 380, 80, cloud, r, { n: 4 }); stratus(g, 900, 520, 900, 16, '#d9d8d0', '#fbf3e0', r);
    paintRegion(g, rectP(-120, 600, 2180, 760), '#4f8fa8', r, { size: 30, dens: 2.2, stretch: 6, angVar: 0.05, a: 0.3, colAt: (x, y, rr) => jit(stopsAt([[600, '#9cc4cc'], [660, '#5a9ab0'], [760, '#3f7f98']], y), rr, 10) });
    const isle = [[1500, 606]]; for (let x = 1500; x <= 1900; x += 20) isle.push([x, 604 - 34 * Math.sin((x - 1500) / 400 * Math.PI) * (0.7 + 0.3 * fbm(x / 60, 1, 3, 2))]); isle.push([1900, 606]);
    paintRegion(g, isle, '#9fb2c0', r, { size: 12, dens: 2, a: 0.3, cols: ['#9fb2c0', '#b0c0cc'] });
    const sand = [[-120, 1220]]; for (let x = -120; x <= 2180; x += 20) sand.push([x, shore(x)]); sand.push([2180, 1220]);
    paintRegion(g, sand, '#e2c998', r, { size: 30, dens: 2, stretch: 4, angVar: 0.12, a: 0.3, colAt: (x, y, rr) => jit(stopsAt([[700, '#efdcb0'], [860, '#e2c998'], [1150, '#cdb07c']], y), rr, 10) });
    for (let i = 0; i < 46; i++) bristle(g, -120 + r() * 2300, shore(900) + 4 + r() * 26, 140 + r() * 300, 5 + r() * 7, (r() - 0.5) * 0.06, '#fbf7ea', 0.5 * r(), r, 5);       // foam at the water's edge
    for (let i = 0; i < 60; i++) { const x = -100 + r() * 2260, y = 800 + r() * 380; dab(g, x, y, 10 + r() * 22, 4 + r() * 5, r() * 0.4, r() < 0.5 ? '#b89c68' : '#f3e4bc', 0.35, r); }   // pebbles and prints
    for (const [cx, hh, s2] of [[150, 560, 1], [330, 470, 0.86]]) {                                   // two weathered columns
      const base = shore(cx) + 150 * s2; slab(g, cx - 62 * s2, base - 26, cx + 62 * s2, base, '#d9cdb4', '#a99c82', { sw: 6, seed: cx });
      cels(g, rough([[cx - 44 * s2, base - 26], [cx - 38 * s2, base - hh], [cx + 38 * s2, base - hh], [cx + 44 * s2, base - 26]], 2.2, cx, 14), { base: '#e6dcc6', sh: '#b3a78c', sw: 16 * s2, L: LIGHT, line: P.ink, lw: 2.6, seed: cx,
        after: gg => { for (let k = -2; k <= 2; k++) seam(gg, [[cx + k * 15 * s2, base - 40], [cx + k * 14 * s2, base - hh + 16]], 1.6, css('#a99c82'), cx + k, 0.6); } });
      slab(g, cx - 58 * s2, base - hh - 30, cx + 58 * s2, base - hh, '#e0d5bc', '#a99c82', { sw: 5, seed: cx + 1 });
      for (let i = 0; i < 5; i++) dab(g, cx - 40 + r() * 80, base - 14 + r() * 10, 40, 14, 0, '#7f9a5c', 0.3, r);
    }
    paperOver(g, 2300, 1300, 0.3);
  });
  return { back, shore };
}, (g, local, t, S) => {
  const tt = on2(t), D = CUE.sieve - CUE.sand, u = local / D, w0 = CUE['sand-say2'] + 0.5;
  g.save(); cam(g, lerp(900, 1040, E.io2(u)), lerp(560, 600, E.io2(u)), lerp(1.0, 1.1, E.io2(u)));
  plateDraw(g, S.back);
  for (let i = 0; i < 9; i++) { const x = (i * 263 + t * 14 * (1 + i % 3)) % 2300 - 120, y = 625 + i * 9; ink(g, [[x, y], [x + 50, y - 2], [x + 110, y]], 2.4, { col: css('#eef6f2'), a: 0.5, seed: i }); }      // light on the water
  // the row of primes: scratched one by one, each further off, the last ones lost in the haze
  for (const [i, p] of SANDP.entries()) {
    const ti = w0 + i * 0.36, a = seg(tt, ti, ti + 0.25); if (a <= 0) continue;
    const d = 1 / (1 + i * 0.3), x = 1840 - 960 * d + i * 10, y = 700 + 215 * d;
    txt(g, String(p), x + 2, y + 3, 26 + 110 * d, '#f6ead0', a * 0.7, { rot: -0.04 }); txt(g, String(p), x, y, 26 + 110 * d, '#8a6a42', a * (0.35 + 0.65 * d), { rot: -0.04 });
  }
  const wr = seg(tt, w0 - 0.4, w0 + 0.1) * (1 - seg(tt, w0 + 1.3, w0 + 1.9)), look = E.out3(seg(tt, w0 + 1.6, w0 + 2.2)), scr = wr > 0.5 ? 10 * Math.sin(tt * 14) : 0;
  const tip = [lerp(700, 800 + scr, wr), lerp(1000, 930, wr)];
  g.fillStyle = css('#7a6238', 0.3); g.beginPath(); g.ellipse(560, 1012, 110, 14, 0, 0, TAU); g.fill();
  const h = person(g, 530, 1010, 0.95, { who: 'euclid', lean: 0.05 * wr, bob: 6 * wr, reachL: [lerp(610, 640, wr), lerp(800, 850, wr)], armR: [1.75, 1.6], tilt: lerp(0.02, 0.12, wr) - 0.1 * look, look: [0.9, lerp(0.2, 0.9, wr) - 0.9 * look], brow: 0.6 * look, smile: 0.3 + 0.6 * look, blink: blinkAt(tt, 1) });
  ink(g, [[h.L[0] - 16, h.L[1] - 60], h.L, tip], 7, { col: css('#6b4a2c'), t0: 0.05, t1: 0.3, min: 0.6, seed: 2 });
  g.restore();
});

// ---------- 2. The sieve. The numbers 1 to 50 on a board; the multiples are struck out and the primes are left glowing. ----------
const GX = 330, GY = 284, CW = 96, CH = 112;
const cellAt = n => [GX + ((n - 1) % 10) * CW + CW / 2, GY + Math.floor((n - 1) / 10) * CH + CH / 2];
const STRIKE = (() => {                                               // n -> the moment it is struck out
  const out = { 1: said(2, 0.4) }, done = new Set([1]);
  for (const [p, f, spread] of [[2, 0.56, 1.0], [3, 0.63, 0.6], [5, 0.69, 0.4], [7, 0.75, 0.2]]) {
    const ns = []; for (let n = 2 * p; n <= 50; n += p) if (!done.has(n)) { ns.push(n); done.add(n); }
    ns.forEach((n, i) => { out[n] = said(2, f) + spread * i / Math.max(1, ns.length); });
  }
  return out;
})();
shot('sieve', CUE.sieve, CUE.fermat, () => {
  const r = RNG(52);
  const back = makePlate(-80, -60, 2080, 1200, 1.25, g => {
    paintRegion(g, rectP(-80, -60, 2000, 900), '#e0c79a', r, { size: 54, dens: 1.2, a: 0.22, cols: ['#e0c79a', '#ead5ae', '#d2b684'], ang: 1.3, angVar: 1.4, stretch: 2.6 });
    for (let i = 0; i < 12; i++) { const x = r() * 1900, y = 40 + r() * 700; seam(g, [[x, y], [x + 20 + r() * 30, y + 26 + r() * 30], [x + 10 + r() * 40, y + 70 + r() * 50]], 1.6, css('#9a7c50'), 40 + i, 0.5); }
    paintRegion(g, rectP(-80, 900, 2000, 1140), '#b08a5c', r, { size: 44, dens: 1.5, a: 0.3, cols: ['#b08a5c', '#c09a6a', '#96744a'], stretch: 4.5, angVar: 0.08 });
    windowP(g, r, { x: 1560, y: 140, w: 280, h: 400, sky: [[0, '#7fb0d0'], [400, '#e8dcb8']], frame: '#c9a878', paint: (gg, rr) => { paintRegion(gg, [[1560, 540], [1560, 450], [1700, 420], [1840, 455], [1840, 540]], '#5a9ab0', rr, { size: 12, dens: 2, a: 0.3, stretch: 4 }); } });
    slab(g, GX - 46, GY - 46, GX + 10 * CW + 46, GY + 5 * CH + 46, '#8f6c4a', '#614831', { sw: 10, lw: 3.2, seed: 3 });
    paintRegion(g, rough(rectP(GX - 18, GY - 18, GX + 10 * CW + 18, GY + 5 * CH + 18), 1.5, 5, 30), '#3a3f46', r, { size: 50, dens: 1.5, a: 0.2, cols: ['#3a3f46', '#454a52', '#30343a'], stretch: 3, angVar: 0.5 });
    for (let i = 0; i < 60; i++) bristle(g, GX + r() * 10 * CW, GY + r() * 5 * CH, 80 + r() * 200, 12 + r() * 24, (r() - 0.5) * 0.5, '#d9dce2', 0.04 + 0.04 * r(), r, 6);
    for (let i = 0; i < 6; i++) slab(g, 1500 + i * 44 + r() * 8, 900 - 150 - r() * 60, 1536 + i * 44, 900, i % 2 ? '#c98a4a' : '#d9c7a0', '#8a6a40', { sw: 5, seed: 30 + i, rough: 2 });      // scroll jars by the wall
    paperOver(g, 2080, 1200, 0.3);
  });
  return { back };
}, (g, local, t, S) => {
  const tt = on2(t), D = CUE.fermat - CUE.sieve, u = local / D, write = said(2, 0.27), glow = E.out3(seg(tt, said(2, 0.86), said(2, 0.86) + 0.6));
  g.save(); cam(g, lerp(1000, 900, E.io2(u)), lerp(560, 540, E.io2(u)), lerp(1.0, 1.1, E.io2(u)));
  plateDraw(g, S.back);
  let last = null, lastT = -1;
  for (let n = 1; n <= 50; n++) {
    const [x, y] = cellAt(n), a = seg(tt, write + n * 0.045, write + n * 0.045 + 0.2), st = STRIKE[n], gone = st !== undefined ? seg(tt, st, st + 0.25) : 0;
    if (!st && glow > 0) { glowDot(g, x, y, 70, '#ffd36a', 0.5 * glow); chalk(g, ring(x, y, 40, 40, 20).concat([[x + 40, y]]), 4, glow, '#ffd36a', n); }
    txt(g, String(n), x, y, 50, !st && glow > 0 ? mixv(EI.chalk, '#ffe9a8', glow) : EI.chalk, a * (1 - 0.72 * gone), { italic: false });
    if (gone > 0) chalk(g, [[x - 30, y + 26], [x + 30, y - 26]], 5, gone, '#f0907c', n);
    if (st !== undefined && st <= tt && st > lastT) { lastT = st; last = [x, y]; }
  }
  const busy = last && tt < lastT + 0.7, proud = glow;
  person(g, 1420, 1010, 1.05, { who: 'erat', reachL: busy ? [1330, lerp(560, last[1], 0.5)] : [1340, 640 - 60 * proud], armR: [1.5, 1.4], tilt: -0.05 + 0.08 * proud, look: [lerp(-1, 0.2, proud), -0.3], brow: 0.3 + 0.5 * proud, smile: 0.3 + 0.6 * proud, bob: busy ? 2 * Math.sin(tt * 20) : 0, blink: blinkAt(tt, 2) });
  g.restore();
  motes(g, t, 22, 6, [1200, 150, 700, 600], '#fff2d4', 0.3);
}, { in: { type: 'dissolve', dur: 0.8 } });

// ---------- 3. Fermat. A dark study, a candle lit after the long silence, and a pattern written by its light. ----------
shot('fermat', CUE.fermat, CUE.gauss, () => {
  const back = roomPlate(63, { wall: '#6a5a52', wallCols: ['#6a5a52', '#77665c', '#5a4c46'], wains: '#4a382c', floor: '#3e3028', floorCols: ['#3e3028', '#4a3a30'], floorY: 980,
    win: { x: 180, y: 130, w: 330, h: 440, sky: [[0, '#16223e'], [440, '#3a4c78']], frame: '#8a7a62', paint: (g, r) => { for (let i = 0; i < 26; i++) { g.fillStyle = css('#f4f6ff', 0.5 + 0.5 * r()); g.beginPath(); g.arc(180 + r() * 330, 130 + r() * 400, 1 + r() * 2, 0, TAU); g.fill(); } fillPts(g, ring(430, 230, 34), css('#f3ecd0')); fillPts(g, ring(446, 222, 31), css('#1c2a4c')); } },
    extra: (g, r) => { for (const yy of [300, 480]) shelf(g, r, 1300, yy, 520, ['#5a2c28', '#2f3f52', '#4a5a34', '#8a6a2c', '#4a3a30'], 15); } });
  return { back };
}, (g, local, t, S) => {
  const tt = on2(t), D = CUE.gauss - CUE.fermat, u = local / D, lit0 = said(3, 0.3), lit = E.out2(seg(tt, lit0, lit0 + 0.5)), w1 = said(3, 0.4), w2 = said(3, 0.62), magic = E.out3(seg(tt, said(3, 0.88), said(3, 0.88) + 0.4));
  g.save(); cam(g, lerp(960, 930, E.io2(u)), lerp(540, 570, E.io2(u)), lerp(1.0, 1.12, E.io2(u)));
  plateDraw(g, S.back);
  const wr = seg(tt, w1 - 0.3, w1) * (1 - magic);
  person(g, 1010, 1400, 1.85, { who: 'fermat', lean: -0.04, reachL: wr > 0 ? [800 + 60 * Math.sin(tt * 5), 838] : [760, 850], reachR: [1250, 846], tilt: 0.1 * (1 - magic) - 0.08 * magic, look: [-0.7, 0.9 - 1.6 * magic], brow: magic, smile: 0.2 + 0.7 * magic, blink: blinkAt(tt, 3) });
  tableP(g, 260, 840, 1500, 320, { col: '#6f5038', sh: '#46301f' });
  cels(g, xf(rough(rectP(-190, -14, 190, 14), 1, 4, 12), mat(800, 836, -0.03)), { base: '#f1e7cc', sh: '#c9bc98', sw: 3, L: LIGHT, line: P.ink, lw: 2, seed: 8 });
  for (let i = 0; i < 4; i++) seam(g, [[640 + i * 6, 830 + i * 3], [640 + 260 * seg(tt, w1 + i * 1.2, w1 + i * 1.2 + 1), 829 + i * 3]], 1.8, css('#3a2c20'), i, 0.8);
  slab(g, 1290, 800, 1350, 840, '#2c2a30', '#18161c', { sw: 4, seed: 9 }); ink(g, [[1320, 804], [1350, 730], [1392, 650]], 7, { col: css('#efe9dc'), t0: 0.1, t1: 0.7, seed: 3 });      // inkwell and quill
  candle(g, 480, 840, tt, lit);
  // the room is dark until the candle is lit; its light is a warm pool
  const dk = g.createRadialGradient(480, 720, 60, 480, 720, lerp(200, 1500, lit)); dk.addColorStop(0, css('#0a0c18', 0.0)); dk.addColorStop(1, css('#0a0c18', lerp(0.86, 0.5, lit)));
  g.fillStyle = css('#0a0c18', 0.55 * (1 - lit)); g.fillRect(-200, -200, 2400, 1600); g.fillStyle = dk; g.fillRect(-200, -200, 2400, 1600);
  // what he writes, shown large in the candlelight
  const Y = '#ffe2a0';
  chalkText(g, 'aⁿ  leaves remainder  a,  when divided by a prime  n', 560, 250, 46, seg(tt, w1, w1 + 2.4), Y);
  chalkText(g, '2⁵ = 32 = 6 × 5 + 2', 690, 370, 66, seg(tt, w2, w2 + 1.6), '#fff3d4');
  chalkText(g, '3⁵ = 243 = 48 × 5 + 3', 690, 470, 66, seg(tt, w2 + 1.7, w2 + 3.2), '#fff3d4');
  g.restore();
}, { in: { type: 'dip', dur: 1.2, color: '#0a0c18' } });

// ---------- 4. Around 1800. Primes as scattered ticks, the staircase of their count, and the smooth curve that follows it. ----------
shot('gauss', CUE.gauss, CUE.riemann, () => ({ back: boardPlate(74, '#cdbb98', ['#cdbb98', '#d8c8a6', '#bfab86'], '#6f5540') }), (g, local, t, S) => {
  const tt = on2(t), D = CUE.riemann - CUE.gauss, u = local / D, OX = 300, OY = 790, KX = 11.4, KY = 21;
  g.save(); cam(g, lerp(1000, 980, E.io2(u)), lerp(540, 525, E.io2(u)), lerp(1.0, 1.05, E.io2(u)));
  plateDraw(g, S.back);
  const a0 = said(4, 0.02), a1 = said(4, 0.36), a2 = said(4, 0.7);
  chalk(g, [[OX, OY], [OX + 100 * KX + 40, OY]], 4, seg(tt, a0 - 0.6, a0), EI.chalk, 1); chalk(g, [[OX, OY], [OX, OY - 26 * KY]], 4, seg(tt, a0 - 0.6, a0), EI.chalk, 2);
  let k = 0; for (let n = 2; n <= 100; n++) if (PRIME(n)) { const a = seg(tt, a0 + k * 0.07, a0 + k * 0.07 + 0.12); chalk(g, [[OX + n * KX, OY + 12], [OX + n * KX + 1, OY - 16]], 4, a, '#f0a090', n); k++; }
  for (const n of [10, 50, 100]) txt(g, String(n), OX + n * KX, OY + 44, 34, EI.chalk, seg(tt, a0, a0 + 0.5));
  const stair = [[OX + 2 * KX, OY]]; let c = 0; for (let n = 2; n <= 100; n++) { if (PRIME(n)) { stair.push([OX + n * KX, OY - c * KY]); c++; stair.push([OX + n * KX, OY - c * KY]); } } stair.push([OX + 100 * KX, OY - c * KY]);
  chalk(g, densify(stair, false, 6), 5, seg(tt, a1, a1 + 2.6), EI.chalk, 3);
  txt(g, 'primes counted up to n', OX + 300, OY - 21 * KY, 40, EI.chalk, seg(tt, a1 + 1.6, a1 + 2.2));
  const curve = []; for (let n = 3; n <= 100; n += 1) curve.push([OX + n * KX, OY - n / Math.log(n) * KY]);
  chalk(g, densify(curve, false, 6), 7, seg(tt, a2, a2 + 1.8), '#f3dc8a', 4);
  txt(g, 'n / log n', OX + 88 * KX, OY - 15.5 * KY, 54, '#f3dc8a', seg(tt, a2 + 1.2, a2 + 1.8));
  const draw = (tt > a1 && tt < a1 + 2.6) || (tt > a2 && tt < a2 + 1.8), done = E.out3(seg(tt, a2 + 1.9, a2 + 2.4));
  person(g, 1690, 1040, 1.1, { who: 'gauss', reachL: [1590, draw ? 600 + 30 * Math.sin(tt * 9) : 700], armR: [1.5, 1.45], tilt: -0.06 + 0.1 * done, look: [lerp(-1, 0.3, done), -0.4], brow: 0.4 + 0.4 * done, smile: 0.3 + 0.6 * done, blink: blinkAt(tt, 4) });
  g.restore();
  motes(g, t, 18, 7, [200, 150, 1400, 600], '#fff2d4', 0.25);
}, { in: { type: 'dissolve', dur: 0.8 } });
