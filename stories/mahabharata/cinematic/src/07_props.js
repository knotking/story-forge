// ---------- helpers, painted places and props (the kit shared with the Ramayana and Krishna films) ----------
const rectP = (x0, y0, x1, y1) => [[x0, y0], [x1, y0], [x1, y1], [x0, y1]];
function slab(g, x0, y0, x1, y1, base, sh, o = {}) { cels(g, rough(rectP(x0, y0, x1, y1), o.rough ?? 1.3, o.seed ?? 5, 10), Object.assign({ base, sh, sw: o.sw ?? 7, L: LIGHT, line: P.ink, lw: o.lw ?? 2.6, seed: o.seed ?? 5 }, o)); }
const LINE = id => B.narration.find(n => Math.abs(n.t - CUE[id]) < 0.03) || { t: CUE[id], d: 4 };
const walk = (t, rate = 2.2) => ({ stride: Math.sin(t * rate * Math.PI), bob: -4 * Math.abs(Math.sin(t * rate * Math.PI)) });
// a character's colours pulled toward one colour (k = 0 is as drawn, 1 is all that colour)
function faded(who, k, to = '#8a8a90') { const o = {}; for (const [key, v] of Object.entries(WHO[who])) if (typeof v === 'string' && v[0] === '#') o[key] = mixv(v, to, k); return o; }
function glow(g, x, y, R, col, a) { if (a <= 0) return; const gr = g.createRadialGradient(x, y, 0, x, y, R); gr.addColorStop(0, css(col, a)); gr.addColorStop(0.35, css(col, a * 0.45)); gr.addColorStop(1, css(col, 0)); g.fillStyle = gr; g.fillRect(x - R, y - R, 2 * R, 2 * R); }
function tint(g, col, a) { if (a <= 0) return; g.fillStyle = css(col, a); g.fillRect(-400, -400, W + 800, H + 800); }
// plates are painted once and shared between shots
const PLATES = {};
const plate = (key, fn) => PLATES[key] || (PLATES[key] = fn());
const CLOUD = { sh: '#98a9c2', mid: '#dde1e4', lit: '#fbf3e4', hi: '#ffffff', base: '#8c9db6' }, CLOUDW = { sh: '#b08a94', mid: '#e6c4b0', lit: '#fbe6c8', hi: '#fff6e0', base: '#9a8098' };
const LEAF = ['#26401f', '#3f5f2e', '#62843f', '#9bb866'], LEAFD = ['#1c3020', '#2e4a2c', '#4a6a3a', '#7a9a52'];
// open land under a painted sky. o: gy (ground line), stars, clouds, back(g, r) behind the ground, front(g, r) on it, grass
function landPlate(seed, sky, ground, o = {}) {
  const r = RNG(seed);
  return makePlate(-80, -60, 2240, 1200, 1.25, g => {
    g.save(); g.translate(-80, -60); paintSky(g, 2240, o.gy > 1140 ? 1200 : 900, sky, r, { n: o.gy > 1140 ? 2000 : 1500, var: 6 }); g.restore();
    if (o.stars) for (let i = 0; i < 260; i++) fillPts(g, ring(-80 + r() * 2240, -60 + r() * 800, 0.8 + r() * 2.2), css('#f6f1dc', 0.3 + 0.7 * r()));
    if (o.clouds) { cumulus(g, 420, 250, 520, 110, o.clouds, r, { n: 6, front: 0 }); cumulus(g, 1620, 200, 440, 90, o.clouds, r, { n: 5 }); cumulus(g, 1020, 120, 300, 60, o.clouds, r, { n: 4 }); }
    if (o.back) o.back(g, r);
    const gy = o.gy || 820, top = x => gy + 12 * Math.sin(x / 280 + seed), pts = [[-80, 1140]]; for (let x = -80; x <= 2160; x += 20) pts.push([x, top(x)]); pts.push([2160, 1140]);
    if (gy < 1140) paintRegion(g, pts, ground[1], r, { size: 16, dens: 2.2, stretch: 2.6, a: 0.3, colAt: (x, y, rr) => jit(stopsAt([[gy, ground[0]], [gy + 140, ground[1]], [1140, ground[2]]], y), rr, 10) });
    if (o.grass) blades(g, -80, 2160, top, 700, r, o.grass, 16, { depth: 280, a: 0.7 });
    if (o.front) o.front(g, r);
    paperOver(g, 2240, 1200, 0.3);
  });
}
// a far ridge of hills
function ridge(g, r, y, amp, wl, cols, ph = 0, bottom = 1140) {
  const pts = [[-80, bottom]]; for (let x = -80; x <= 2160; x += 20) pts.push([x, y - amp * (0.5 + 0.5 * Math.sin(x / wl + ph)) * (0.7 + 0.3 * fbm(x / 160, ph, 5, 2)) - amp * 0.25 * Math.sin(x / (wl * 0.31) + ph * 3)]); pts.push([2160, bottom]);
  paintRegion(g, pts, cols[0], r, { size: 16, dens: 1.8, stretch: 3, a: 0.3, cols });
}
// a band of quiet water with light lying on it
function water(g, r, y0, y1, cols, lit) {
  paintRegion(g, rectP(-80, y0, 2160, y1), cols[0], r, { size: 14, dens: 2, stretch: 6, a: 0.32, angVar: 0.04, colAt: (x, y, rr) => jit(stopsAt([[y0, cols[0]], [y1, cols[1]]], y), rr, 8) });
  for (let i = 0; i < (y1 - y0) * 0.5; i++) { const x = -80 + r() * 2240, y = y0 + 4 + r() * (y1 - y0 - 8); ink(g, [[x, y], [x + 30 + r() * 110, y + (r() - 0.5) * 2]], 2 + r() * 2, { col: css(lit), a: 0.25 + 0.3 * r(), t0: 0.4, t1: 0.4, min: 0.2, seed: i }); }
}
// a city of flat roofs, domes and temple spires along a line. kind: 'ayodhya' (sandstone) or 'lanka' (gold). Returns the roof points, for lamps and fires.
function skyline(g, r, x0, x1, y, o = {}) {
  const roofs = [], cols = o.cols || ['#e6c9a0', '#d9b488', '#eed9b4', '#cfa678'], sh = o.sh || '#a8845c', trim = o.trim || '#b8472c', hs = o.h || 1;
  for (let x = x0; x < x1;) {
    const w = (60 + r() * 110) * (o.w || 1), h = (60 + r() * 170) * hs, c = cols[Math.floor(r() * cols.length)], kind = r();
    slab(g, x, y - h, x + w, y + 6, c, mixv(c, sh, 0.6), { sw: 8, lw: 1.8, seed: x | 0 });
    for (let k = 0; k < Math.floor(w / 34); k++) fillPts(g, rectP(x + 12 + k * 34, y - h * 0.62, x + 26 + k * 34, y - h * 0.62 + 26), css(o.win || '#5a3a2a', 0.75));
    if (kind < 0.36) { cels(g, catmull([[x + w * 0.2, y - h], [x + w * 0.24, y - h - w * 0.34], [x + w * 0.5, y - h - w * 0.52], [x + w * 0.76, y - h - w * 0.34], [x + w * 0.8, y - h]], true, 5), { base: o.dome || '#f1e2c4', sh: mixv(o.dome || '#f1e2c4', sh, 0.5), sw: 6, L: LIGHT, line: P.ink, lw: 1.8, seed: 3 }); seam(g, [[x + w * 0.5, y - h - w * 0.5], [x + w * 0.5, y - h - w * 0.5 - 26]], 3, css(GOLD), 2); roofs.push([x + w * 0.5, y - h - w * 0.5]); }
    else if (kind < 0.62) { const hh = h * (0.8 + r() * 0.8); cels(g, catmull([[x + w * 0.22, y - h], [x + w * 0.3, y - h - hh * 0.5], [x + w * 0.5, y - h - hh], [x + w * 0.7, y - h - hh * 0.5], [x + w * 0.78, y - h]], true, 4), { base: c, sh: mixv(c, sh, 0.6), sw: 6, L: LIGHT, line: P.ink, lw: 1.8, seed: 4 });
      seam(g, [[x + w * 0.5, y - h - hh], [x + w * 0.5, y - h - hh - 34]], 3, css('#6a4a2a'), 2); fillPts(g, [[x + w * 0.5, y - h - hh - 34], [x + w * 0.5 + 30, y - h - hh - 26], [x + w * 0.5, y - h - hh - 16]], css(o.flag || '#f08a2a')); roofs.push([x + w * 0.5, y - h - hh * 0.6]); }
    else { fillPts(g, rectP(x - 4, y - h - 8, x + w + 4, y - h + 4), css(trim)); roofs.push([x + w * (0.2 + 0.6 * r()), y - h - 8]); }
    roofs.push([x + w * 0.5, y - h * 0.3]);
    x += w + (r() < 0.25 ? 14 + r() * 30 : -4);
  }
  return roofs;
}
// a pillared hall, painted once: a wall with a great arch open to the sky, pillars, a patterned floor and a long carpet
function hallPlate(seed, o) {
  const r = RNG(seed), fy = o.floorY ?? 860;
  return makePlate(-80, -60, 2240, 1200, 1.25, g => {
    paintRegion(g, rectP(-80, -60, 2160, fy), o.wall, r, { size: 52, dens: 1.2, a: 0.22, cols: o.wallCols, ang: 1.3, angVar: 1.4, stretch: 2.6 });
    for (let i = 0; i < 46; i++) dab(g, -80 + r() * 2240, -60 + r() * 170, 260 + r() * 320, 50 + r() * 70, (r() - 0.5) * 0.2, mixv(o.wall, '#2e2420', 0.55), 0.07, r);
    for (const [ax, aw] of [[330, 300], [960, 420], [1590, 300]]) {   // arches open to the sky
      const arch = [[ax - aw / 2, fy - 60]]; for (let i = 0; i <= 14; i++) { const a = Math.PI - i / 14 * Math.PI; arch.push([ax + Math.cos(a) * aw / 2, 300 - Math.sin(a) * aw * 0.42]); } arch.push([ax + aw / 2, fy - 60]);
      g.save(); path(g, arch); g.clip(); g.save(); g.translate(ax - aw / 2, 60); paintSky(g, aw, fy - 120, o.sky, r, { n: 160, var: 6 }); g.restore(); if (o.view) o.view(g, r, ax, aw); g.restore();
      inkLoop(g, densify(arch, true, 12), 12, { col: css(o.trim), seed: ax }); inkLoop(g, densify(arch, true, 12), 3, { col: css(mixv(o.trim, '#20140e', 0.5)), seed: ax + 1 });
    }
    fillPts(g, rectP(-80, fy - 64, 2160, fy), css(o.dado)); seam(g, [[-80, fy - 64], [960, fy - 66], [2160, fy - 64]], 4, css(o.trim), 3, 0.9);
    paintRegion(g, rectP(-80, fy, 2160, 1140), o.floor, r, { size: 44, dens: 1.5, a: 0.3, cols: o.floorCols, stretch: 4.5, angVar: 0.08 });
    for (let i = 1; i < 6; i++) seam(g, [[-80, fy + i * i * 11], [900, fy + i * i * 11 + 2], [2160, fy + i * i * 11]], 1.6, mixc(o.floor, '#20140e', 0.5), 50 + i, 0.4);
    for (let i = -6; i <= 6; i++) seam(g, [[960 + i * 150, fy], [960 + i * 330, 1140]], 1.6, mixc(o.floor, '#20140e', 0.5), 60 + i, 0.3);
    paintRegion(g, [[700, fy], [1220, fy], [1420, 1140], [500, 1140]], o.carpet, r, { size: 30, dens: 1.6, a: 0.28, cols: [o.carpet, mixv(o.carpet, '#000000', 0.12), mixv(o.carpet, '#ffffff', 0.1)], stretch: 3 });
    for (const k of [-1, 1]) seam(g, [[960 + k * 240, fy + 4], [960 + k * 430, 1140]], 7, css(o.trim), 70 + k, 0.9);
    for (const x of [40, 620, 1260, 1840]) { slab(g, x, -60, x + 84, fy, o.pillar, o.pillarSh, { sw: 12, seed: x }); slab(g, x - 16, -60, x + 100, 10, o.trim, mixv(o.trim, '#20140e', 0.35), { sw: 4, seed: x + 1 }); slab(g, x - 16, fy - 46, x + 100, fy + 4, o.trim, mixv(o.trim, '#20140e', 0.35), { sw: 4, seed: x + 2 });
      for (let k = 0; k < 4; k++) seam(g, [[x + 12 + k * 20, 20], [x + 12 + k * 20, fy - 50]], 2, mixc(o.pillar, '#20140e', 0.35), x + k, 0.5); }
    for (const x of [200, 480, 1440, 1720]) { const d = catmull([[x - 60, -60], [x + 60, -60], [x + 44, 90], [x, 150], [x - 44, 90]], true, 4); cels(g, d, { base: o.drape, sh: mixv(o.drape, '#000000', 0.3), sw: 12, L: LIGHT, line: P.ink, lw: 2.2, seed: x }); seam(g, [[x - 30, 96], [x, 142], [x + 30, 96]], 5, css(o.trim), 4, 0.9); }
    if (o.extra) o.extra(g, r);
    g.save(); g.globalCompositeOperation = 'soft-light'; fillPts(g, [[760, fy + 10], [1160, fy + 10], [1300, 1140], [620, 1140]], css(P.sun, 0.4)); g.restore();
    paperOver(g, 2240, 1200, 0.3);
  });
}
// ---- props ----
function flower(g, x, y, R, col = '#e8527a') { for (let i = 0; i < 6; i++) { const c = pol([x, y], i * TAU / 6, R * 0.62); fillPts(g, ring(c[0], c[1], R * 0.44, R * 0.44, 10), css(col)); } fillPts(g, ring(x, y, R * 0.34, R * 0.34, 10), css('#f6d24a')); }
function bow(g, x, y, s, rot, pull = 0) {
  const T = p => xf(p, mat(x, y, rot, s));
  ink(g, T([[0, -118], [-pull * 60, 0], [0, 118]]), 2.2 * s, { col: css('#f1ece0'), t0: 0, t1: 0, min: 0.9 });
  ink(g, T(catmull([[0, -118], [40, -70], [22, 0], [40, 70], [0, 118]], false, 6)), 11 * s, { col: css('#7a4a2a'), t0: 0.25, t1: 0.25, min: 0.45, seed: 3 });
  fillPts(g, T(rectP(16, -16, 30, 16)), css(GOLD));
}
function arrow(g, x, y, s, rot, col = '#f1ece0') { const T = p => xf(p, mat(x, y, rot, s)); ink(g, T([[-70, 0], [70, 0]]), 4 * s, { col: css('#7a4a2a'), t0: 0, t1: 0, min: 0.9 }); fillPts(g, T([[70, -9], [96, 0], [70, 9]]), css(col)); fillPts(g, T([[-70, 0], [-90, -10], [-78, 0], [-90, 10]]), css('#c8473c')); }
// a streak of light for an arrow in flight
function streak(g, a, b, w, col, al = 1) { ink(g, [a, [lerp(a[0], b[0], 0.5), lerp(a[1], b[1], 0.5)], b], w, { col: css(col), a: al, t0: 0.9, t1: 0.05, min: 0.05 }); }
function gada(g, x, y, s, rot) { const T = p => xf(p, mat(x, y, rot, s)); ink(g, T([[0, 30], [0, -150]]), 12 * s, { col: css(GOLDSH), t0: 0, t1: 0, min: 0.9 });
  cels(g, T(ring(0, -190, 46, 52, 20)), { base: GOLD, sh: GOLDSH, sw: 10 * s, L: LIGHT, line: P.ink, lw: 2.4 * s, seed: 2 }); for (const a of [-0.5, 0, 0.5]) seam(g, T([[a * 60, -232], [a * 70, -190], [a * 60, -148]]), 3 * s, css(GOLDSH), 4); fillPts(g, T(ring(0, -246, 9, 9, 10)), css(GOLD)); fillPts(g, T(ring(0, 34, 10, 10, 10)), css(GOLD)); }
function pennant(g, x, y, h, t, col, sh, fall = 0) {
  const T = p => xf(p, mat(x, y, fall * 1.4)); ink(g, T([[0, 0], [0, -h]]), Math.max(3, h * 0.03), { col: css('#6a4a2a'), t0: 0, t1: 0.05, min: 0.8 });
  const L = h * 0.5, c = []; for (let i = 0; i <= 10; i++) { const u = i / 10; c.push([-4 - u * L, -h * 0.86 + Math.sin(u * 5 + t * 6) * h * 0.03 * u]); }
  cels(g, T(rib(c, h * 0.26, 0, 1, u => 1 - u * 0.95)), { base: col, sh, sw: 5, L: LIGHT, line: P.ink, lw: 2, seed: 4 });
}
function wheel(g, x, y, R, a, dark) {
  cels(g, ring(x, y, R, R, 30), { base: dark ? '#5a3a22' : '#8a5a34', sh: '#4a2e1a', sw: R * 0.08, L: LIGHT, line: P.ink, lw: 3, seed: 2 });
  fillPts(g, ring(x, y, R * 0.8, R * 0.8, 28), css(dark ? '#3a2416' : '#2e1c12', 0.55));
  for (let i = 0; i < 8; i++) ink(g, [[x, y], pol([x, y], a + i * TAU / 8, R * 0.84)], R * 0.08, { col: css(dark ? '#5a3a22' : '#a8743f'), t0: 0, t1: 0, min: 0.9, seed: i });
  cels(g, ring(x, y, R * 0.2, R * 0.2, 14), { base: GOLD, sh: GOLDSH, sw: 3, L: LIGHT, line: P.ink, lw: 2, seed: 3 });
}
// a chariot: far wheel, the riders (drawn by the callback, cut off at the floor), the body, the near wheel. o.col / o.sh / o.flag / o.canopy
function chariot(g, x, y, s, t, spin, riders, o = {}) {
  const T = p => xf(p, mat(x, y, o.rot || 0, s * (o.flip ? -1 : 1), s)), col = o.col || '#b8322c', sh = o.sh || '#822220';
  wheel(g, T([[46, -104]])[0][0], T([[46, -104]])[0][1], 92 * s, spin + 0.4, true);
  if (o.flag) pennant(g, T([[-168, -250]])[0][0], T([[-168, -250]])[0][1], 340 * s, t, o.flag, mixv(o.flag, '#000000', 0.3), o.fall || 0);
  if (o.canopy) { for (const px of [-170, 170]) ink(g, T([[px, -250], [px, -640]]), 8 * s, { col: css(GOLDSH), t0: 0, t1: 0, min: 0.9 }); }
  const fl = T([[0, -150]])[0]; g.save(); g.beginPath(); g.rect(fl[0] - 900 * s, fl[1] - 1400 * s, 1800 * s, 1400 * s); g.clip(); if (riders) riders(fl[0], fl[1]); g.restore();
  cels(g, T(catmull([[-184, -262], [110, -262], [186, -214], [176, -140], [-184, -140]], true, 5)), { base: col, sh, sw: 12 * s, rim: mixv(col, '#ffffff', 0.3), rw: 3 * s, L: LIGHT, line: P.ink, lw: 3 * s, seed: 4, after: gg => {
    fillPts(gg, T(rectP(-190, -262, 190, -242)), css(GOLD)); fillPts(gg, T(rectP(-190, -158, 190, -140)), css(GOLD));
    for (let i = 0; i < 5; i++) fillPts(gg, T(ring(-130 + i * 62, -200, 15, 15, 12)), css(GOLD)); } });
  if (o.canopy) cels(g, T(catmull([[-230, -630], [0, -720], [230, -630], [200, -600], [-200, -600]], true, 5)), { base: o.canopy, sh: mixv(o.canopy, '#000000', 0.3), sw: 10 * s, L: LIGHT, line: P.ink, lw: 3 * s, seed: 6 });
  wheel(g, T([[0, -96]])[0][0], T([[0, -96]])[0][1], 96 * s, spin, false);
}
// a clay lamp; wind 0..1 pushes and breaks the flame; out 0..1 puts it out
function diya(g, x, y, s, t, wind = 0, out = 0) {
  const T = p => xf(p, mat(x, y, 0, s)), lean = wind * (0.5 + 0.35 * Math.sin(t * 13) + 0.2 * Math.sin(t * 29)), hgt = 110 * (1 - 0.35 * wind * (0.5 + 0.5 * Math.sin(t * 17))) * (0.9 + 0.1 * Math.sin(t * 11 + x)) * (1 - out);
  glow(g, x + 140 * s, y - 110 * s, 420 * s, '#ffd98a', 0.5 * (1 - 0.5 * wind) * (1 - out));
  cels(g, T(catmull([[-110, -40], [110, -40], [150, -52], [70, 0], [-70, 0], [-120, -30]], true, 5)), { base: '#b8683a', sh: '#7f4424', sw: 10 * s, rim: '#e09a6a', rw: 3 * s, L: LIGHT, line: P.ink, lw: Math.max(1, 3 * s), seed: 2 });
  fillPts(g, T(ring(10, -42, 96, 12, 18)), css(GOLD, 0.9));
  if (out >= 0.98) return;
  const tip = [140 + lean * 90, -52 - hgt], fl = catmull([[140, -46], [118 + lean * 20, -52 - hgt * 0.45], tip, [164 + lean * 40, -52 - hgt * 0.4]], true, 6);
  fillPts(g, T(fl), css('#ff9a2a')); fillPts(g, T(xf(fl, mmul(mat(140, -50, 0, 0.55), mat(-140, 50)))), css('#fff2b0'));
}
// a fire: tongues that lick upward, each a function of time
function fire(g, x, y, s, t, seed = 1, a = 1) {
  if (a <= 0 || s <= 0) return; glow(g, x, y - 60 * s, 300 * s, '#ffb04a', 0.5 * a);
  for (let i = 0; i < 7; i++) { const h = hash(i, seed), ph = t * (5 + 3 * h) + i * 2.1, dx = (i - 3) * 16 * s, hh = (70 + 70 * h + 30 * Math.sin(ph)) * s * a, w = (18 + 10 * h) * s, ln = Math.sin(ph * 0.7) * 14 * s;
    fillPts(g, catmull([[x + dx - w, y], [x + dx - w * 0.5 + ln * 0.3, y - hh * 0.5], [x + dx + ln, y - hh], [x + dx + w * 0.6 + ln * 0.3, y - hh * 0.45], [x + dx + w, y]], true, 5), css(i % 2 ? '#ff8a2a' : '#f2542a', 0.9)); }
  for (let i = 0; i < 4; i++) { const h = hash(i, seed + 3), ph = t * (6 + 3 * h) + i * 1.7, dx = (i - 1.5) * 16 * s, hh = (40 + 40 * h + 16 * Math.sin(ph)) * s * a, w = 12 * s;
    fillPts(g, catmull([[x + dx - w, y], [x + dx, y - hh], [x + dx + w, y]], true, 5), css('#ffe08a', 0.95)); }
}
function smoke(g, x, y, t, amt, s, seed, col = '#2e2c30') {
  for (let i = 0; i < 16; i++) { const u = (t * 0.22 + hash(i, seed)) % 1, r = (16 + 70 * u) * s;
    g.fillStyle = css(col, amt * (1 - u) * 0.5); g.beginPath(); g.ellipse(x + (u * 150 + 24 * Math.sin(i + t)) * s, y - u * 300 * s, r, r * 0.85, 0, 0, TAU); g.fill(); }
}
// one band of sea: a filled swell with an inked crest. waveY gives the same surface for things that float on it.
const waveY = (x, t, y, amp, wl, seed, sp = 1) => y + amp * Math.sin(x / wl + t * sp + seed) + amp * 0.45 * Math.sin(x / (wl * 0.37) - t * sp * 1.4 + seed * 2);
function wave(g, t, y, amp, wl, col, crest, seed, sp = 1, bottom = 1500) {
  const pts = []; for (let x = -240; x <= 2400; x += 40) pts.push([x, waveY(x, t, y, amp, wl, seed, sp)]);
  if (col) fillPts(g, [[-240, bottom], ...pts, [2400, bottom]], css(col));
  if (crest) ink(g, pts, Math.max(2, amp * 0.22), { col: css(crest), a: 0.55, t0: 0.05, t1: 0.05, min: 0.5, seed });
}
function bird(g, x, y, s, flap, col) { for (const k of [-1, 1]) ink(g, catmull([[x, y], [x + k * s * 0.5, y - s * (0.25 + 0.3 * flap)], [x + k * s, y - s * 0.1 * flap]], false, 4), Math.max(1.6, s * 0.14), { col, t0: 0.05, t1: 0.5, min: 0.3 }); }
// petals or sparks drifting down (dir 1) or up (dir -1)
function petals(g, t, n, seed, cols, a = 1, dir = 1) {
  for (let i = 0; i < n; i++) { const h1 = hash(i, seed), h2 = hash(i, seed + 1), u = (t * (0.08 + 0.08 * h2) + h1) % 1, x = (h2 * 2100 + 60 * Math.sin(t * 0.9 + i)) % 2000 - 40, y = dir > 0 ? -40 + u * 1160 : 1100 - u * 1160;
    g.fillStyle = css(cols[i % cols.length], a * (0.6 + 0.4 * h1)); g.beginPath(); g.ellipse(x, y, 7 + 5 * h2, 4 + 2 * h1, t * (1 + h1) + i, 0, TAU); g.fill(); }
}
