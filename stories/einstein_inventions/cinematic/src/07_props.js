// ---------- props and painted rooms. Everything is inked like a cel; rooms are painted once into plates. ----------
const EI = { wood: '#8f6c4a', woodSh: '#614831', woodLt: '#b8946c', brass: '#c9a24c', brassSh: '#94702c', brassLt: '#ecd28a', iron: '#565a60', ironSh: '#383b40', white: '#efe9dc', whiteSh: '#c2bdb2', chalk: '#f1eee2' };
const rectP = (x0, y0, x1, y1) => [[x0, y0], [x1, y0], [x1, y1], [x0, y1]];
function slab(g, x0, y0, x1, y1, base, sh, o = {}) { cels(g, rough(rectP(x0, y0, x1, y1), o.rough ?? 1.3, o.seed ?? 5, 10), Object.assign({ base, sh, sw: o.sw ?? 7, L: LIGHT, line: P.ink, lw: o.lw ?? 2.6, seed: o.seed ?? 5 }, o)); }
function tableP(g, x, y, w, h, o = {}) {
  const col = o.col || EI.wood, sh = o.sh || EI.woodSh;
  for (const lx of [x + w * 0.07, x + w * 0.88]) slab(g, lx, y + 14, lx + w * 0.05, y + h, sh, sh, { sw: 0, seed: lx | 0 });
  slab(g, x, y, x + w, y + 30, col, sh, { sw: 9, lw: 3, seed: 8, after: gg => { for (let i = 0; i < 5; i++) seam(gg, [[x + w * (0.08 + 0.18 * i), y + 8 + i % 2 * 6], [x + w * (0.2 + 0.18 * i), y + 10 + i % 3 * 4]], 1.6, css(sh), 30 + i, 0.6); } });
}
function windowP(g, r, w) {
  g.save(); g.beginPath(); g.rect(w.x, w.y, w.w, w.h); g.clip();
  g.save(); g.translate(w.x, w.y); paintSky(g, w.w, w.h, w.sky, r, { n: 240, var: 6 }); g.restore();
  if (w.paint) w.paint(g, r);
  g.restore();
  const fr = w.frame || '#ece2cc', sh = mixv(fr, '#5a4a3a', 0.4), k = 16;
  const bar = (a, b, c, d, sd) => slab(g, a, b, c, d, fr, sh, { sw: 4, lw: 2.2, seed: sd, rough: 0.9 });
  bar(w.x + w.w / 2 - 6, w.y, w.x + w.w / 2 + 6, w.y + w.h, 1); bar(w.x, w.y + w.h * 0.38 - 6, w.x + w.w, w.y + w.h * 0.38 + 6, 2);
  bar(w.x - k, w.y - k, w.x + w.w + k, w.y, 3); bar(w.x - k, w.y, w.x, w.y + w.h, 4); bar(w.x + w.w, w.y, w.x + w.w + k, w.y + w.h, 5);
  bar(w.x - k - 14, w.y + w.h, w.x + w.w + k + 14, w.y + w.h + 24, 6);
}
// a painted room: wall wash, optional window and dado, floor, skirting, a little wear. o.extra(g, r) paints the furniture.
function roomPlate(seed, o) {
  const r = RNG(seed), fy = o.floorY ?? 860;
  return makePlate(-80, -60, 2080, 1200, 1.25, g => {
    paintRegion(g, rectP(-80, -60, 2000, fy), o.wall, r, { size: 52, dens: 1.2, a: 0.22, cols: o.wallCols, ang: 1.3, angVar: 1.4, stretch: 2.6 });
    for (let i = 0; i < 46; i++) dab(g, -80 + r() * 2080, -60 + r() * 170, 260 + r() * 320, 50 + r() * 70, (r() - 0.5) * 0.2, mixv(o.wall, '#2e2420', 0.55), 0.07, r);
    for (let i = 0; i < 9; i++) { const x = r() * 1900, y = 60 + r() * (fy - 260); seam(g, [[x, y], [x + 14 + r() * 30, y + 22 + r() * 30], [x + 8 + r() * 40, y + 60 + r() * 50]], 1.5, mixc(o.wall, '#3a2a20', 0.5), 40 + i, 0.5); }
    if (o.wains) { paintRegion(g, rectP(-80, fy - 200, 2000, fy), o.wains, r, { size: 40, dens: 1.3, a: 0.25, cols: [o.wains, mixv(o.wains, '#000000', 0.1), mixv(o.wains, '#ffffff', 0.1)], ang: 1.57, angVar: 0.2, stretch: 3 }); seam(g, [[-80, fy - 200], [960, fy - 202], [2000, fy - 200]], 3, mixc(o.wains, '#20140e', 0.6), 3, 0.8); }
    if (o.win) windowP(g, r, o.win);
    paintRegion(g, rectP(-80, fy, 2000, 1140), o.floor, r, { size: 44, dens: 1.5, a: 0.3, cols: o.floorCols, stretch: 4.5, angVar: 0.08 });
    for (let i = 1; i < 5; i++) seam(g, [[-80, fy + i * i * 14], [900, fy + i * i * 14 + 2], [2000, fy + i * i * 14]], 1.6, mixc(o.floor, '#20140e', 0.5), 50 + i, 0.45);
    paintRegion(g, rectP(-80, fy - 24, 2000, fy), mixv(o.wains || o.wall, '#3a2a20', 0.4), r, { size: 30, dens: 1, a: 0.2 });
    if (o.win) { const w = o.win; g.save(); g.globalCompositeOperation = 'soft-light'; fillPts(g, [[w.x - 120, fy + 30], [w.x + w.w - 80, fy + 30], [w.x + w.w - 260, 1140], [w.x - 420, 1140]], css(P.sun, 0.55)); g.restore(); }
    if (o.extra) o.extra(g, r);
    paperOver(g, 2080, 1200, 0.3);
  });
}
// books or files on a shelf: every spine a different size, color and lean
function shelf(g, r, x, y, w, cols, n = 12) {
  slab(g, x - 14, y, x + w + 14, y + 16, EI.wood, EI.woodSh, { sw: 4, seed: x | 0 });
  let px = x;
  for (let i = 0; i < n && px < x + w - 20; i++) {
    const bw = 16 + r() * 24, bh = 70 + r() * 60, lean = r() < 0.15 ? 0.12 : (r() - 0.5) * 0.03, c = cols[Math.floor(r() * cols.length)];
    cels(g, xf(rectP(0, -bh, bw, 0), mat(px, y, lean)), { base: jit(c, r, 16), sh: mixv(c, '#20140e', 0.35), sw: 4, L: LIGHT, line: P.ink, lw: 1.8, seed: i });
    px += bw + (r() < 0.2 ? 26 * r() : 1);
  }
}
// the Maschinchen (after the 1908 idea): a hand-cranked pair of discs that multiplies a tiny charge; a leaf electroscope shows it
function maschinchen(g, x, y, s, t, charge) {
  const T = p => xf(p, mat(x, y, 0, s)), brass = { base: EI.brass, sh: EI.brassSh, sw: 4 * s, rim: EI.brassLt, rw: 2 * s, L: LIGHT, line: P.ink, lw: 2.2 * s };
  cels(g, T(rough(rectP(-190, -26, 190, 0), 1, 3, 10)), { base: EI.wood, sh: EI.woodSh, sw: 7 * s, L: LIGHT, line: P.ink, lw: 2.6 * s, seed: 2 });
  for (const px of [-70, 70]) cels(g, T(rectP(px - 6, -150, px + 6, -26)), Object.assign({ seed: 4 + px }, brass));
  cels(g, T(rectP(-96, -124, 128, -116)), Object.assign({ seed: 6 }, brass));
  for (const [px, ph] of [[-22, 0], [26, 0.5]]) {
    cels(g, T(ring(px, -120, 24, 86, 30)), Object.assign({ seed: 8 + px }, brass, { base: '#d8c9a4', sh: '#a8966c', rim: '#f3ead0', after: gg => {
      for (let k = 0; k < 6; k++) { const a = t * 5 + ph + k * TAU / 6; fillPts(gg, T([[px, -120], [px + Math.cos(a) * 22, -120 + Math.sin(a) * 80], [px + Math.cos(a + 0.5) * 22, -120 + Math.sin(a + 0.5) * 80]]), css(EI.brassSh, 0.75)); }
    } }));
    cels(g, T(ring(px, -120, 5, 9, 10)), Object.assign({ seed: 9 }, brass));
  }
  const ca = t * 5; ink(g, T([[128, -120], [150, -120], [150 + Math.cos(ca) * 4, -120 + Math.sin(ca) * 26]]), 6 * s, { col: css(EI.ironSh), t0: 0, t1: 0, min: 0.8, seed: 3 });
  cels(g, T(ring(150 + Math.cos(ca) * 4, -120 + Math.sin(ca) * 30, 7, 9, 10)), { base: EI.wood, sh: EI.woodSh, sw: 2, L: LIGHT, line: P.ink, lw: 1.8 * s, seed: 5 });
  // leaf electroscope: a glass jar, a rod, two gold leaves that spread as the charge grows
  ink(g, T(catmull([[-70, -150], [-110, -176], [-150, -150]], false, 6)), 3.4 * s, { col: css(EI.brassSh), t0: 0, t1: 0, min: 0.8, seed: 8 });
  cels(g, T(rectP(-154, -152, -146, -84)), Object.assign({ seed: 12 }, brass));
  for (const k of [-1, 1]) { const a = Math.PI / 2 + k * (0.06 + 0.55 * charge); cels(g, T([[-150, -86], pol([-150 - k * 3, -86], a - 0.1, 44), pol([-150 + k * 3, -86], a + 0.1, 44)]), { base: '#f0d878', sh: EI.brass, sw: 2, L: LIGHT, line: P.ink, lw: 1.6 * s, seed: 14 + k }); }
  const jar = T(catmull([[-176, -26], [-180, -100], [-166, -132], [-134, -132], [-120, -100], [-124, -26]], true, 5));
  g.save(); path(g, jar); g.fillStyle = css('#dfeee8', 0.22); g.fill(); g.restore(); inkLoop(g, jar, 2.4 * s, { col: P.ink, seed: 16, a: 0.8 });
  seam(g, T([[-170, -96], [-168, -60], [-170, -40]]), 3 * s, '#ffffff', 17, 0.45);
}
// little sparks: a few short tapered strokes that change on twos
function sparks(g, x, y, R, t, n, col, seed, a = 1) {
  const k = Math.floor(t * 12);
  for (let i = 0; i < n; i++) { const an = hash(i + k * 13, seed) * TAU, r0 = R * (0.25 + 0.3 * hash(i, seed + k)), r1 = R * (0.7 + 0.5 * hash(i + 7, seed + k)); ink(g, [[x + Math.cos(an) * r0, y + Math.sin(an) * r0], [x + Math.cos(an + 0.2) * (r0 + r1) / 2, y + Math.sin(an + 0.2) * (r0 + r1) / 2], [x + Math.cos(an) * r1, y + Math.sin(an) * r1]], R * 0.09, { col, a, seed: i, t0: 0.4, t1: 0.5 }); }
}
// a 1916 biplane in profile, with the humped "cat's back" wing section exaggerated so it reads
function biplane(g, x, y, s, rot, t) {
  const T = p => xf(p, mat(x, y, rot, s)), C = { base: '#d9cba4', sh: '#a8996f', sw: 6 * s, L: LIGHT, line: P.ink, lw: 2.4 * s };
  cels(g, T([[-170, -8], [-196, -62], [-150, -60], [-128, -10]]), Object.assign({ seed: 2 }, C, { base: '#b5564a', sh: '#843a32' }));
  for (const px of [10, 70]) ink(g, T([[px, 20], [px + 4, -80]]), 5 * s, { col: css(EI.woodSh), t0: 0, t1: 0, min: 0.8, seed: px });
  const wing = yy => catmull([[-34, yy], [-6, yy - 20], [34, yy - 36], [74, yy - 22], [116, yy], [60, yy + 6], [0, yy + 5]], true, 5);
  cels(g, T(wing(26)), Object.assign({ seed: 5 }, C, { base: '#c9b98c' }));
  cels(g, T(rib(catmull([[-180, -14], [-80, -24], [40, -24], [128, -6], [150, 6]], false, 6), 1, 0, 1, u => lerp(16, 56, Math.sin(Math.PI * Math.min(1, u * 1.15)) * 0.9 + 0.1))), Object.assign({ seed: 3 }, C, { base: '#8a9a5c', sh: '#5f6e3c' }));
  cels(g, T(ring(40, -50, 13)), { base: '#7a5a3c', sh: '#523a26', sw: 3, L: LIGHT, line: P.ink, lw: 2 * s, seed: 6 });
  const sc = []; for (let i = 0; i <= 8; i++) { const u = i / 8; sc.push([30 - u * 80, -44 + Math.sin(u * 6 - t * 14) * 7 * u - u * 6]); }
  cels(g, T(rib(sc, 11, 0.05, 0.3)), { base: '#c8473c', sh: '#8f2f28', sw: 2, L: LIGHT, line: P.ink, lw: 1.8 * s, seed: 7 });
  cels(g, T(wing(-78)), Object.assign({ seed: 8 }, C));
  for (const px of [20, 60]) { ink(g, T([[px, 20], [px + 10, 52]]), 4 * s, { col: css(EI.ironSh), t0: 0, t1: 0, min: 0.8, seed: px }); }
  cels(g, T(ring(46, 56, 18)), { base: '#4a4440', sh: '#2c2826', sw: 4, L: LIGHT, line: P.ink, lw: 2.2 * s, seed: 9 });
  const pr = Math.floor(t * 12) % 2; cels(g, T(ring(154, 2, pr ? 5 : 8, pr ? 64 : 50, 16)), { base: '#6a5038', lw: 1.6 * s, line: P.ink, L: LIGHT, seed: 10, la: 0.7 });
}
function steamship(g, x, y, s, rot, t) {
  const T = p => xf(p, mat(x, y, rot, s));
  for (let i = 0; i < 6; i++) { const u = ((t * 0.22 + i / 6) % 1), R = 14 + u * 38; cels(g, T(scallop(-10 - u * 150, -118 - u * 90 - 10 * Math.sin(i * 2.1), R, 300 + i, 7)), { base: mixv('#77797f', '#cfd3d6', u), lw: 1.4 * s, line: P.ink, la: 0.35 * (1 - u), L: LIGHT, seed: i }); }
  ink(g, T([[-110, -50], [-112, -150]]), 4 * s, { col: css(EI.woodSh), t0: 0, t1: 0.3, min: 0.7 }); ink(g, T([[96, -40], [98, -128]]), 4 * s, { col: css(EI.woodSh), t0: 0, t1: 0.3, min: 0.7 });
  cels(g, T(rectP(-24, -112, 10, -52)), { base: '#d9a441', sh: '#a87a2a', sw: 6 * s, L: LIGHT, line: P.ink, lw: 2.2 * s, seed: 2, after: gg => fillPts(gg, T(rectP(-26, -114, 12, -96)), css('#2c2826')) });
  cels(g, T(rough(rectP(-74, -64, 64, -28), 1, 4, 10)), { base: EI.white, sh: EI.whiteSh, sw: 6 * s, L: LIGHT, line: P.ink, lw: 2.2 * s, seed: 3, after: gg => { for (let i = 0; i < 6; i++) fillPts(gg, T(ring(-56 + i * 21, -46, 4.5)), css('#3d5570')); } });
  cels(g, T(catmull([[-170, -34], [176, -36], [150, -2], [120, 12], [-140, 12], [-160, -4]], true, 4)), { base: '#3a3f4a', sh: '#23272f', sw: 8 * s, L: LIGHT, line: P.ink, lw: 2.6 * s, seed: 4, after: gg => fillPts(gg, T(rectP(-180, 0, 180, 20)), css('#9a3c34')) });
}
// the gyrocompass: a floating sphere in a brass bowl. The card stays level and keeps pointing north however the ship rolls.
function gyro(g, x, y, R, t, roll) {
  const brass = { base: EI.brass, sh: EI.brassSh, sw: R * 0.06, rim: EI.brassLt, rw: R * 0.03, L: LIGHT, line: P.ink, lw: R * 0.022 };
  const TB = p => xf(p, mat(x, y, roll)), TS = p => xf(p, mat(x, y, roll * 0.08));
  cels(g, TB(ring(0, 0, R, R, 48)), Object.assign({ seed: 2 }, brass));
  cels(g, TB(ring(0, 0, R * 0.86, R * 0.86, 44)), { base: '#2f3a44', sh: '#1e262e', sw: R * 0.1, L: LIGHT, line: P.ink, lw: R * 0.018, seed: 3 });
  for (const k of [-1, 1]) cels(g, TB(ring(k * R * 0.93, 0, R * 0.07, R * 0.07, 12)), Object.assign({ seed: 5 + k }, brass));
  cels(g, TS(ring(0, 0, R * 0.7, R * 0.7, 40)), { base: '#e9dfc4', sh: '#b9ad8c', sw: R * 0.1, rim: '#fff8e4', rw: R * 0.03, L: LIGHT, line: P.ink, lw: R * 0.02, seed: 7, after: gg => {
    for (let k = 0; k < 7; k++) { const u = ((k / 7 + t * 0.9) % 1) * 2 - 1, xx = Math.sin(u * Math.PI / 2) * R * 0.7; fillPts(gg, TS(ring(xx, 0, R * 0.035 * Math.cos(u * Math.PI / 2) + 1, R * 0.7, 14)), css('#8f3a34', 0.75)); }
    fillPts(gg, TS(rectP(-R, -R * 0.07, R, R * 0.07)), css('#3d5570', 0.85));
  } });
  cels(g, TS([[0, -R * 0.62], [R * 0.09, -R * 0.2], [-R * 0.09, -R * 0.2]]), { base: '#b5433a', sh: '#7f2c26', sw: 2, L: LIGHT, line: P.ink, lw: R * 0.016, seed: 9 });
  caption(g, 'N', { x: TS([[0, -R * 0.74]])[0][0], y: TS([[0, -R * 0.74]])[0][1] - 4, size: R * 0.2, weight: 700, col: '#fff6e2' });
}
// the Einstein-Szilard refrigerator as a kitchen cabinet with its plumbing showing: flasks and pipes, no motor
function fridge(g, x, y, s, open, r) {
  const T = p => xf(p, mat(x, y, 0, s)), W_ = { base: '#e6e2d4', sh: '#b4b0a2', sw: 9 * s, rim: '#fbf8ee', rw: 3 * s, L: LIGHT, line: P.ink, lw: 2.8 * s };
  for (const px of [-78, 78]) cels(g, T(rectP(px - 9, -14, px + 9, 0)), { base: EI.ironSh, lw: 2 * s, line: P.ink, L: LIGHT, seed: 1 });
  cels(g, T(rough(rectP(-100, -330, 100, -12), 1.2, 2, 12)), Object.assign({ seed: 2 }, W_));
  // inside, seen when the door swings
  if (open > 0.02) cels(g, T(rectP(-84, -306, 84, -40)), { base: '#cfe0e4', sh: '#9db6bd', sw: 12 * s, L: LIGHT, line: P.ink, lw: 2 * s, seed: 3, after: gg => { for (const yy of [-220, -130]) fillPts(gg, T(rectP(-84, yy, 84, yy + 6)), css('#8fa6ad')); cels(gg, T(ring(-30, -238, 18, 18)), { base: '#d9a441', sh: '#a87a2a', sw: 4, L: LIGHT, line: P.ink, lw: 1.8 * s }); cels(gg, T(rectP(14, -268, 44, -220)), { base: '#f3f1e8', sh: '#c9c6ba', sw: 4, L: LIGHT, line: P.ink, lw: 1.8 * s }); cels(gg, T(ring(-10, -150, 30, 18)), { base: '#8fae5c', sh: '#5f7c3a', sw: 4, L: LIGHT, line: P.ink, lw: 1.8 * s }); } });
  const dw = 168 * Math.cos(open * 1.25);
  cels(g, T(rough(rectP(84 - dw, -306, 84 + (open > 0.02 ? 16 * open : 0), -40), 1, 4, 12)), Object.assign({ seed: 4 }, W_, { base: mixv('#e6e2d4', '#c4c0b2', open * 0.6) }));
  cels(g, T(rectP(84 - dw + 10, -200, 84 - dw + 20, -140)), { base: EI.iron, sh: EI.ironSh, sw: 2, L: LIGHT, line: P.ink, lw: 1.8 * s, seed: 5 });
  // the works on top: boiler flask, condenser coil, pipes
  cels(g, T(ring(-50, -372, 30, 34)), { base: '#c9834a', sh: '#8f5a30', sw: 7 * s, rim: '#e8b07c', rw: 3 * s, L: LIGHT, line: P.ink, lw: 2.4 * s, seed: 6 });
  const coil = []; for (let i = 0; i <= 40; i++) { const u = i / 40; coil.push([10 + u * 70, -360 + Math.sin(u * TAU * 4) * 22]); }
  ink(g, T(coil), 6 * s, { col: css('#b0703c'), t0: 0.02, t1: 0.02, min: 0.8, seed: 7 });
  ink(g, T(catmull([[-50, -404], [-40, -430], [40, -430], [84, -400], [82, -332]], false, 6)), 6 * s, { col: css('#b0703c'), t0: 0, t1: 0, min: 0.8, seed: 8 });
  ink(g, T([[-78, -372], [-92, -372], [-92, -332]]), 6 * s, { col: css('#b0703c'), t0: 0, t1: 0, min: 0.8, seed: 9 });
}
// cold mist rolling out and down: soft cels that drift, drawn on twos
function mist(g, x, y, t, amt, seed) {
  for (let i = 0; i < 9; i++) { const u = ((t * 0.3 + hash(i, seed)) % 1), R = (22 + 46 * u) * amt; if (R < 3) continue; g.globalAlpha = 0.8 * (1 - u) * Math.min(1, amt); cels(g, scallop(x - u * 190 + 30 * n1(t * 0.5 + i, seed), y + u * u * 150 - 20 + 20 * hash(i, seed + 3), R, seed + i, 7), { base: '#e2f3f6', sh: '#b9dbe2', sw: 6, lw: 1.6, la: 0.3, L: LIGHT, seed: i }); g.globalAlpha = 1; }
}
function violin(g, x, y, s, rot) {
  const T = p => xf(p, mat(x, y, rot, s));
  ink(g, T([[30, 0], [112, -2]]), 9 * s, { col: css('#3a2a22'), t0: 0, t1: 0.1, min: 0.8 });
  cels(g, T(catmull([[-46, 0], [-36, -26], [-12, -22], [0, -15], [14, -22], [34, -18], [40, 0], [34, 18], [14, 22], [0, 15], [-12, 22], [-36, 26]], true, 5)), { base: '#b5683a', sh: '#7f4424', sw: 5 * s, rim: '#dc9a66', rw: 2 * s, L: LIGHT, line: P.ink, lw: 2.2 * s, seed: 3, after: gg => { seam(gg, T([[-40, 0], [110, -1]]), 1.6 * s, '#f1e8d0', 5, 0.8); } });
}
function note(g, x, y, s, rot, col, a) {
  const T = p => xf(p, mat(x, y, rot, s)); g.globalAlpha = a;
  fillPts(g, T(ring(0, 0, 11, 8, 12)), col); ink(g, T([[10, 0], [10, -40], [26, -32]]), 4.5 * s, { col, t0: 0, t1: 0.5, min: 0.6, a }); g.globalAlpha = 1;
}
// the 1936 camera: a box on a tripod whose "electric eye" closes the iris when the light grows
function boxCamera(g, x, y, s, iris, flip) {
  const T = p => xf(p, mat(x, y, 0, s * (flip ? -1 : 1), s)), blk = { base: '#4a4440', sh: '#2c2826', sw: 8 * s, rim: '#7a726c', rw: 3 * s, L: LIGHT, line: P.ink, lw: 2.6 * s };
  for (const [fx, w] of [[-90, 9], [10, 11], [96, 9]]) cels(g, T([[-6, -150], [6, -150], [fx + w / 2, 300], [fx - w / 2, 300]]), { base: EI.wood, sh: EI.woodSh, sw: 4 * s, L: LIGHT, line: P.ink, lw: 2.2 * s, seed: fx | 0 });
  cels(g, T(rectP(-26, -160, 26, -140)), { base: EI.brass, sh: EI.brassSh, sw: 3, L: LIGHT, line: P.ink, lw: 2 * s, seed: 2 });
  cels(g, T(rough(rectP(-110, -300, 90, -160), 1.2, 3, 12)), Object.assign({ seed: 3 }, blk));
  cels(g, T([[90, -286], [150, -270], [150, -190], [90, -174]]), Object.assign({ seed: 4 }, blk, { base: '#5a524c', after: gg => { for (let i = 1; i < 4; i++) seam(gg, T([[90 + i * 15, -284 + i * 4], [90 + i * 15, -176 - i * 4]]), 2 * s, '#1e1a18', i, 0.8); } }));
  cels(g, T(ring(158, -230, 14, 44, 20)), { base: EI.brass, sh: EI.brassSh, sw: 4 * s, rim: EI.brassLt, rw: 2 * s, L: LIGHT, line: P.ink, lw: 2.2 * s, seed: 5 });
  cels(g, T(rectP(-70, -322, -20, -300)), { base: EI.brass, sh: EI.brassSh, sw: 3, L: LIGHT, line: P.ink, lw: 2 * s, seed: 6, after: gg => fillPts(gg, T(ring(-45, -311, 8, 6)), css(mixv('#3d5570', '#ffe9a8', 1 - iris))) });
  cels(g, T(rectP(30, -316, 60, -300)), { base: '#b5433a', sh: '#7f2c26', sw: 2, L: LIGHT, line: P.ink, lw: 1.8 * s, seed: 7 });
}
// the front of a lens with a bladed iris; open 1 = wide, 0.2 = stopped down
function lensFront(g, x, y, R, open) {
  cels(g, ring(x, y, R, R, 44), { base: EI.brass, sh: EI.brassSh, sw: R * 0.08, rim: EI.brassLt, rw: R * 0.04, L: LIGHT, line: P.ink, lw: R * 0.03, seed: 2 });
  cels(g, ring(x, y, R * 0.82, R * 0.82, 40), { base: '#3a3632', sh: '#221f1d', sw: R * 0.1, L: LIGHT, line: P.ink, lw: R * 0.02, seed: 3, after: gg => {
    const ro = R * 0.8 * open;
    for (let k = 0; k < 7; k++) { const a = k * TAU / 7 + (1 - open) * 0.9; fillPts(gg, [pol([x, y], a, R * 0.84), pol([x, y], a + TAU / 7, R * 0.84), pol([x, y], a + TAU / 7 + 0.5, ro), pol([x, y], a + 0.5, ro)], css(k % 2 ? '#5a544e' : '#4a4540')); seam(gg, [pol([x, y], a, R * 0.84), pol([x, y], a + 0.5, ro)], R * 0.014, '#161412', k, 0.9); }
    fillPts(gg, ring(x, y, ro * 0.96, ro * 0.96, 24), css('#141c26')); fillPts(gg, ring(x - ro * 0.3, y - ro * 0.3, ro * 0.3, ro * 0.22, 12), css('#3d5570', 0.7));
  } });
}
// a tailor's stand wearing the blouse of the 1936 design patent (side fastenings, so it fits more than one size)
function blouseStand(g, x, y, s, sway) {
  const T = p => xf(p, mat(x, y, 0, s)), TB = p => xf(p, mmul(mat(x, y, 0, s), mat(0, -250, sway)));
  cels(g, T(ring(0, -6, 70, 12)), { base: EI.woodSh, lw: 2.2 * s, line: P.ink, L: LIGHT, seed: 1 });
  cels(g, T(rectP(-7, -250, 7, -8)), { base: EI.wood, sh: EI.woodSh, sw: 4, L: LIGHT, line: P.ink, lw: 2.2 * s, seed: 2 });
  cels(g, TB(ring(0, -196, 16, 12)), { base: EI.wood, sh: EI.woodSh, sw: 3, L: LIGHT, line: P.ink, lw: 2 * s, seed: 3 });
  const body = catmull([[-62, -168], [-20, -184], [20, -184], [62, -168], [70, -110], [58, -40], [66, 14], [-66, 14], [-58, -40], [-70, -110]], true, 5);
  for (const k of [-1, 1]) cels(g, TB(capsule([k * 62, -160], [k * 104, -96], 40, 30)), { base: '#a9c4d6', sh: '#7a9ab0', sw: 6 * s, L: LIGHT, line: P.ink, lw: 2.4 * s, seed: 5 + k });
  cels(g, TB(body), { base: '#b9d2e2', sh: '#86a6bc', sw: 12 * s, rim: '#e4f0f6', rw: 3 * s, L: LIGHT, line: P.ink, lw: 2.8 * s, seed: 4, after: gg => {
    for (const k of [-1, 1]) { seam(gg, TB([[k * 44, -150], [k * 48, -70], [k * 44, 10]]), 2 * s, '#5f7f96', 8 + k, 0.8); for (let i = 0; i < 4; i++) fillPts(gg, TB(ring(k * 36, -130 + i * 38, 5, 5, 10)), css('#f6f1e2')); }
    seam(gg, TB([[-30, -60], [0, -52], [30, -60]]), 2 * s, '#5f7f96', 12, 0.7);
  } });
  for (const k of [-1, 1]) cels(g, TB([[0, -150], [k * 34, -186], [k * 44, -152], [k * 16, -128]]), { base: '#e4f0f6', sh: '#a9c4d6', sw: 3, L: LIGHT, line: P.ink, lw: 2.2 * s, seed: 14 + k });
}
// chalk: a dusty stroke that can be drawn on (prog 0..1), and chalk lettering revealed left to right
function chalk(g, pts, w, prog = 1, col = EI.chalk, seed = 5, a = 0.92) {
  if (prog <= 0) return; const d = pts.length < 8 ? densify(pts, false, 7) : pts, n = Math.max(2, Math.round(d.length * clamp(prog)));
  ink(g, d.slice(0, n), w, { col, seed, t0: 0.04, t1: 0.04, min: 0.6, jit: 0.5, jl: 9, a });
}
function chalkText(g, text, x, y, size, prog, col = EI.chalk, a = 0.92) {
  if (prog <= 0) return; g.save(); g.font = `italic ${size}px Georgia, "Times New Roman", serif`; g.textAlign = 'left';
  const wd = g.measureText(text).width; g.beginPath(); g.rect(x - 10, y - size * 1.1, (wd + 20) * clamp(prog), size * 1.6); g.clip();
  g.fillStyle = css(col, a); g.fillText(text, x, y); g.restore(); return wd;
}
