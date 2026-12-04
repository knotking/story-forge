// ---------- props and places for "The Bhagavad Gita" ----------
const LINE = id => B.narration.find(n => Math.abs(n.t - CUE[id]) < 0.03) || { t: CUE[id], d: 4 };
const walk = (t, rate = 2.2) => ({ stride: Math.sin(t * rate * Math.PI), bob: -4 * Math.abs(Math.sin(t * rate * Math.PI)) });
// a character's colours pulled toward one colour (k = 0 is as drawn, 1 is all that colour)
function faded(who, k, to = '#8a8a90') { const o = {}; for (const [key, v] of Object.entries(WHO[who])) if (typeof v === 'string' && v[0] === '#') o[key] = mixv(v, to, k); return o; }
function glow(g, x, y, R, col, a) { if (a <= 0) return; const gr = g.createRadialGradient(x, y, 0, x, y, R); gr.addColorStop(0, css(col, a)); gr.addColorStop(0.35, css(col, a * 0.45)); gr.addColorStop(1, css(col, 0)); g.fillStyle = gr; g.fillRect(x - R, y - R, 2 * R, 2 * R); }
function bow(g, x, y, s, rot) {
  const T = p => xf(p, mat(x, y, rot, s));
  ink(g, T([[0, -118], [0, 118]]), 2.2 * s, { col: css('#f1ece0'), t0: 0, t1: 0, min: 0.9 });
  ink(g, T(catmull([[0, -118], [40, -70], [22, 0], [40, 70], [0, 118]], false, 6)), 11 * s, { col: css('#7a4a2a'), t0: 0.25, t1: 0.25, min: 0.45, seed: 3 });
  fillPts(g, T(rectP(16, -16, 30, 16)), css('#e9b83a'));
}
function pennant(g, x, y, h, t, col, sh) {
  ink(g, [[x, y], [x, y - h]], Math.max(3, h * 0.03), { col: css('#6a4a2a'), t0: 0, t1: 0.05, min: 0.8 });
  const L = h * 0.5, c = []; for (let i = 0; i <= 10; i++) { const u = i / 10; c.push([x - 4 - u * L, y - h * 0.86 + Math.sin(u * 5 + t * 6) * h * 0.03 * u]); }
  cels(g, rib(c, h * 0.26, 0, 1, u => 1 - u * 0.95), { base: col, sh, sw: 5, L: LIGHT, line: P.ink, lw: 2, seed: 4 });
}
function horse(g, x, y, s, t, run, o = {}) {
  const T = p => xf(p, mat(x, y, 0, s)), base = o.col || '#f6f4ee', sh = o.sh || '#c4c4cc', C = { sw: 9 * s, L: LIGHT, line: P.ink, lw: 2.6 * s }, ph = o.ph || 0, up = -8 * Math.abs(Math.sin(t * 9 + ph)) * run;
  ink(g, T(catmull([[-118, -226 + up], [-170, -190 + up], [-176 - 30 * run, -110 + up]], false, 5)), 12 * s, { col: css('#d9d6d0'), t0: 0.1, t1: 0.7, min: 0.3, seed: 2 });
  for (const [hx, k] of [[-80, 0], [70, 1.6], [-62, 3.1], [88, 4.7]]) { const sw = 46 * Math.sin(t * 9 + k + ph) * run, knee = [hx + sw * 0.5, -86 + up], foot = [hx + sw, -4 - 14 * Math.max(0, Math.cos(t * 9 + k + ph)) * run];
    cels(g, T(capsule([hx, -160 + up], knee, 30, 20)), Object.assign({ base, sh, seed: 5 }, C)); cels(g, T(capsule(knee, foot, 18, 13)), Object.assign({ base, sh, seed: 6 }, C)); fillPts(g, T(rectP(foot[0] - 9, foot[1] - 4, foot[0] + 11, foot[1] + 8)), css('#4a3a2a')); }
  cels(g, T(ring(0, -200 + up, 122, 58, 26)), Object.assign({ base, sh, seed: 7 }, C));
  cels(g, T(capsule([86, -214 + up], [150, -322 + up], 74, 46)), Object.assign({ base, sh, seed: 8 }, C));
  cels(g, T(capsule([146, -328 + up], [222, -292 + up], 50, 30)), Object.assign({ base, sh, seed: 9 }, C));
  cels(g, T([[138, -348 + up], [150, -384 + up], [164, -346 + up]]), Object.assign({ base, sh, seed: 10 }, C));
  fillPts(g, T(ring(176, -318 + up, 4.5, 5.5, 10)), css(P.ink));
  ink(g, T(catmull([[136, -356 + up], [100, -310 + up], [70, -250 + up]], false, 5)), 16 * s, { col: css('#d9d6d0'), t0: 0.2, t1: 0.6, min: 0.3, seed: 11 });
  ink(g, T([[214, -296 + up], [160, -300 + up], [96, -262 + up]]), 3 * s, { col: css('#8f2f28'), t0: 0, t1: 0, min: 0.9 });
  return T([[96, -262 + up]])[0];
}
function wheel(g, x, y, R, a, dark) {
  cels(g, ring(x, y, R, R, 30), { base: dark ? '#5a3a22' : '#8a5a34', sh: '#4a2e1a', sw: R * 0.08, L: LIGHT, line: P.ink, lw: 3, seed: 2 });
  fillPts(g, ring(x, y, R * 0.8, R * 0.8, 28), css(dark ? '#3a2416' : '#2e1c12', 0.55));
  for (let i = 0; i < 8; i++) ink(g, [[x, y], pol([x, y], a + i * TAU / 8, R * 0.84)], R * 0.08, { col: css(dark ? '#5a3a22' : '#a8743f'), t0: 0, t1: 0, min: 0.9, seed: i });
  cels(g, ring(x, y, R * 0.2, R * 0.2, 14), { base: '#e9b83a', sh: '#b8862a', sw: 3, L: LIGHT, line: P.ink, lw: 2, seed: 3 });
}
// the chariot: far wheel, the riders (drawn by the callback, cut off at the floor), the body, the near wheel. x, y = where the near wheel meets the ground.
function chariot(g, x, y, s, t, spin, riders) {
  const T = p => xf(p, mat(x, y, 0, s));
  wheel(g, x + 46 * s, y - 104 * s, 92 * s, spin + 0.4, true);
  ink(g, T([[150, -170], [300, -214], [470, -240]]), 9 * s, { col: css('#7a4a2a'), t0: 0, t1: 0.2, min: 0.7 });
  pennant(g, x - 168 * s, y - 250 * s, 340 * s, t, '#f08a2a', '#b85f1a');
  g.save(); g.beginPath(); g.rect(x - 900 * s, y - 1400 * s, 1800 * s, 1400 * s - 150 * s); g.clip(); riders(x, y - 150 * s); g.restore();
  cels(g, T(catmull([[-184, -262], [110, -262], [186, -214], [176, -140], [-184, -140]], true, 5)), { base: '#b8322c', sh: '#822220', sw: 12 * s, rim: '#e06a4a', rw: 3 * s, L: LIGHT, line: P.ink, lw: 3 * s, seed: 4, after: gg => {
    fillPts(gg, T(rectP(-190, -262, 190, -242)), css('#e9b83a')); fillPts(gg, T(rectP(-190, -158, 190, -140)), css('#e9b83a'));
    for (let i = 0; i < 5; i++) fillPts(gg, T(ring(-130 + i * 62, -200, 15, 15, 12)), css('#e9b83a')); } });
  wheel(g, x, y - 96 * s, 96 * s, spin, false);
}
// a clay lamp; wind 0..1 pushes and breaks the flame
function diya(g, x, y, s, t, wind) {
  const T = p => xf(p, mat(x, y, 0, s)), lean = wind * (0.5 + 0.35 * Math.sin(t * 13) + 0.2 * Math.sin(t * 29)), hgt = 110 * (1 - 0.35 * wind * (0.5 + 0.5 * Math.sin(t * 17)));
  glow(g, x, y - 110 * s, 520 * s, '#ffd98a', 0.5 * (1 - 0.5 * wind));
  cels(g, T(catmull([[-110, -40], [110, -40], [150, -52], [70, 0], [-70, 0], [-120, -30]], true, 5)), { base: '#b8683a', sh: '#7f4424', sw: 10 * s, rim: '#e09a6a', rw: 3 * s, L: LIGHT, line: P.ink, lw: 3 * s, seed: 2 });
  fillPts(g, T(ring(10, -42, 96, 12, 18)), css('#e9b83a', 0.9));
  const tip = [140 + lean * 90, -52 - hgt], fl = catmull([[140, -46], [118 + lean * 20, -52 - hgt * 0.45], tip, [164 + lean * 40, -52 - hgt * 0.4]], true, 6);
  fillPts(g, T(fl), css('#ff9a2a')); fillPts(g, T(xf(fl, mmul(mat(140, -50, 0, 0.55), mat(-140, 50)))), css('#fff2b0'));
}
function conch(g, x, y, s, rot) { const T = p => xf(p, mat(x, y, rot, s)); cels(g, T(catmull([[-34, 0], [-10, -22], [26, -16], [44, 0], [26, 16], [-10, 20]], true, 5)), { base: '#f6f1e6', sh: '#cfc6b4', sw: 5 * s, L: LIGHT, line: P.ink, lw: 2 * s, seed: 2 }); seam(g, T([[-6, -14], [6, 0], [-6, 14]]), 2 * s, css('#b8a890'), 3); }
function flower(g, x, y, R, col = '#e8527a') { for (let i = 0; i < 6; i++) { const c = pol([x, y], i * TAU / 6, R * 0.62); fillPts(g, ring(c[0], c[1], R * 0.44, R * 0.44, 10), css(col)); } fillPts(g, ring(x, y, R * 0.34, R * 0.34, 10), css('#f6d24a')); }
function leaf(g, x, y, R) { cels(g, xf(catmull([[-R, 0], [0, -R * 0.55], [R, 0], [0, R * 0.55]], true, 5), mat(x, y, -0.5)), { base: '#5f9a4a', sh: '#3f7232', sw: R * 0.14, L: LIGHT, line: P.ink, lw: 2, seed: 2 }); seam(g, xf([[-R, 0], [R, 0]], mat(x, y, -0.5)), 2, css('#3f7232'), 3); }
function fruit(g, x, y, R) { cels(g, ring(x, y, R, R * 0.95, 18), { base: '#f2a23a', sh: '#c2701f', sw: R * 0.2, L: LIGHT, line: P.ink, lw: 2, seed: 2 }); seam(g, [[x, y - R], [x + R * 0.2, y - R * 1.35]], 3, css('#5a3a22'), 3); }
function drop(g, x, y, R) { cels(g, catmull([[x, y - R * 1.3], [x + R * 0.8, y + R * 0.2], [x, y + R], [x - R * 0.8, y + R * 0.2]], true, 5), { base: '#7fc4e8', sh: '#4a94c4', sw: R * 0.2, L: LIGHT, line: P.ink, lw: 2, seed: 2 }); }
// a row of far-off soldiers for a painted plate
function armyRow(g, r, x0, x1, y, s, cols, flagCol) {
  for (let x = x0; x < x1; x += 15 * s) { const c = cols[Math.floor(r() * cols.length)], yy = y + r() * 5 * s;
    seam(g, [[x + 6 * s, yy], [x + 8 * s, yy - 44 * s - r() * 8 * s]], 1.4 * s, css('#4a3a2a'), 1);
    fillPts(g, rectP(x - 5 * s, yy - 24 * s, x + 5 * s, yy), css(c)); fillPts(g, ring(x, yy - 29 * s, 5 * s, 5 * s, 8), css('#b98056'));
    if (r() < 0.08) { seam(g, [[x, yy], [x, yy - 74 * s]], 2 * s, css('#4a3a2a'), 2); fillPts(g, [[x, yy - 74 * s], [x + 26 * s, yy - 66 * s], [x, yy - 56 * s]], css(flagCol)); } }
}
function fieldPlate(seed, o = {}) {
  const r = RNG(seed), sky = [[0, '#5f7fb0'], [300, '#e6b890'], [560, '#f6dca8'], [720, '#f8e6c0']];
  return makePlate(-80, -60, 2240, 1200, 1.25, g => {
    g.save(); g.translate(-80, -60); paintSky(g, 2240, 860, sky, r, { n: 1500, var: 6 }); g.restore();
    glow(g, 1000, 680, 620, '#fff2c8', 0.9);
    cumulus(g, 380, 250, 520, 100, { sh: '#b08a94', mid: '#e6c4b0', lit: '#fbe6c8', hi: '#fff6e0', base: '#9a8098' }, r, { n: 6, front: 0 }); cumulus(g, 1640, 200, 460, 90, { sh: '#b08a94', mid: '#e6c4b0', lit: '#fbe6c8', hi: '#fff6e0', base: '#9a8098' }, r, { n: 5 });
    const far = [[-80, 800]]; for (let x = -80; x <= 2160; x += 20) far.push([x, 690 - 40 * Math.max(0, Math.sin(x / 360 + 2)) * (0.6 + 0.4 * fbm(x / 140, 2, 5, 2))]); far.push([2160, 800]);
    paintRegion(g, far, '#b8a0a0', r, { size: 14, dens: 2, stretch: 3, a: 0.3, cols: ['#b8a0a0', '#c8b0a8', '#a89098'] });
    paintRegion(g, [[-80, 710], [2160, 710], [2160, 1140], [-80, 1140]], '#d9b070', r, { size: 18, dens: 2, stretch: 4, a: 0.3, colAt: (x, y, rr) => jit(stopsAt([[710, '#ecd09a'], [860, '#d9b070'], [1140, '#b88a50']], y), rr, 10) });
    if (!o.empty) for (let k = 0; k < 4; k++) { const y = 726 + k * 20, s = 0.8 + k * 0.28;
      armyRow(g, r, -80, 700 - k * 50, y, s, ['#c8473c', '#d98a3a', '#e9c46a', '#f1ece0'], '#f08a2a'); armyRow(g, r, 1300 + k * 50, 2160, y, s, ['#5a3a7a', '#33363e', '#4f5a7a', '#7a2c3a'], '#5a3a7a'); }
    hazeBand(g, -80, 2160, 800, 50, '#f6e6c4', 0.35, r);
    for (let i = 0; i < 40; i++) { const x = -80 + r() * 2240, y = 880 + r() * 240; ink(g, [[x, y], [x + 30 + r() * 60, y + (r() - 0.5) * 6]], 3, { col: css('#a87a44'), a: 0.35, t0: 0.4, t1: 0.4, min: 0.2, seed: i }); }
    paperOver(g, 2240, 1200, 0.3);
  });
}
function palacePlate() {
  return roomPlate(121, { wall: '#c08a5a', wallCols: ['#c08a5a', '#cf9a68', '#b07a4c'], wains: '#8f4a34', floor: '#8a5a44', floorCols: ['#8a5a44', '#9a6a52', '#7a4c38'], floorY: 880,
    win: { x: 1420, y: 150, w: 340, h: 440, sky: [[0, '#e8a060'], [440, '#f6dca8']], frame: '#e9c46a' },
    extra: (g, r) => { for (const x of [60, 760, 1300, 1840]) { slab(g, x, -40, x + 80, 880, '#d9b88a', '#a8845c', { sw: 10, seed: x }); slab(g, x - 14, -40, x + 94, 20, '#e9c46a', '#b8962a', { sw: 4, seed: x + 1 }); slab(g, x - 14, 840, x + 94, 884, '#e9c46a', '#b8962a', { sw: 4, seed: x + 2 }); }
      slab(g, 940, 380, 1240, 884, '#9a2c2c', '#661c1c', { sw: 14, seed: 3 }); fillPts(g, [[940, 384], [1090, 300], [1240, 384]], css('#e9c46a')); for (const x of [940, 1220]) slab(g, x, 620, x + 30, 884, '#e9c46a', '#b8962a', { sw: 4, seed: x }); } });
}
// the lesson cards over the teaching scenes
const LESSONS = [['soul', 'पहली बात', 'आत्मा कभी नहीं मरती'], ['duty', 'दूसरी बात', 'कर्म करो, फल की चिंता मत करो'], ['mind', 'तीसरी बात', 'मन को शांत रखो'], ['love', 'चौथी बात', 'हर जीव से प्रेम करो']];
