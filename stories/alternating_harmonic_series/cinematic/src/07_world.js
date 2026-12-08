// ---------- the world: a pond at five times of day, the log that is the number line, lily pads, reeds, and the lettering for the sums ----------
// a plate layer at a depth: 1 moves with the camera, less than 1 lags behind (far), more than 1 runs ahead (near)
function layer(g, cx, cy, z, d) { cam(g, 960 + (cx - 960) * d, 540 + (cy - 540) * d, 1 + (z - 1) * d); }
function slab(g, x0, y0, x1, y1, base, sh, o = {}) { cels(g, rough(rectP(x0, y0, x1, y1), o.rough ?? 1.3, o.seed ?? 5, 10), Object.assign({ base, sh, sw: o.sw ?? 7, L: LIGHT, line: P.ink, lw: o.lw ?? 2.6, seed: o.seed ?? 5 }, o)); }

// ---- lettering for sums. A token is a string, or { f: [top, bottom] } for a fraction. Returns each token's centre x and width.
const MFONT = 'Georgia, "Times New Roman", serif';
function mathLayout(g, toks, size) {
  const out = []; let x = 0; const gap = size * 0.24;
  for (const tk of toks) {
    let w;
    if (typeof tk === 'string') { g.font = `600 ${size}px ${MFONT}`; w = g.measureText(tk).width; }
    else { g.font = `600 ${size * 0.74}px ${MFONT}`; w = Math.max(g.measureText(tk.f[0]).width, g.measureText(tk.f[1]).width) + size * 0.22; }
    out.push({ x: x + w / 2, w }); x += w + gap;
  }
  return { items: out, w: x - gap };
}
// mathRow(g, toks, x, y, size, { align, col, edge, a, as: i => alpha, cols: i => colour, scale: i => pop })
function mathRow(g, toks, x, y, size, o = {}) {
  g.save(); const lay = mathLayout(g, toks, size), x0 = o.align === 'left' ? x : o.align === 'right' ? x - lay.w : x - lay.w / 2, pos = [];
  g.textAlign = 'center'; g.textBaseline = 'middle'; g.lineJoin = 'round';
  toks.forEach((tk, i) => {
    const it = lay.items[i], cx = x0 + it.x, a = (o.a ?? 1) * (o.as ? o.as(i) : 1); pos.push({ x: cx, w: it.w });
    if (a <= 0) return;
    const col = css((o.cols && o.cols(i)) || o.col || '#fff6e2'), edge = css(o.edge || '#1a1210', o.edgeA ?? 0.6), k = o.scale ? o.scale(i) : 1;
    g.save(); g.globalAlpha = a; g.translate(cx, y); g.scale(k, k); g.strokeStyle = edge; g.fillStyle = col;
    if (typeof tk === 'string') { g.font = `600 ${size}px ${MFONT}`; g.lineWidth = size * 0.15; g.strokeText(tk, 0, size * 0.03); g.fillText(tk, 0, size * 0.03); }
    else {
      g.font = `600 ${size * 0.74}px ${MFONT}`; g.lineWidth = size * 0.13;
      g.strokeText(tk.f[0], 0, -size * 0.44); g.strokeText(tk.f[1], 0, size * 0.5);
      g.strokeRect(-it.w / 2 + size * 0.03, -size * 0.035, it.w - size * 0.06, size * 0.07);
      g.fillText(tk.f[0], 0, -size * 0.44); g.fillText(tk.f[1], 0, size * 0.5); g.fillRect(-it.w / 2 + size * 0.03, -size * 0.035, it.w - size * 0.06, size * 0.07);
    }
    g.restore();
  });
  g.restore(); return pos;
}
const F = (a, b) => ({ f: [String(a), String(b)] });
const INKC = '#2a1610', CREAM = '#fff6e2', WARM = '#e2673a', COOL = '#2f6f9a', GOLD = '#ffd36a';
// a soft painted band behind lettering, so sums read on any sky
function band(g, x0, y0, x1, y1, col, a, seed = 3) { if (a <= 0) return; g.save(); g.globalAlpha = a; fillPts(g, rough(catmull([[x0 + 30, y0], [x1 - 30, y0], [x1, y0 + 30], [x1, y1 - 30], [x1 - 30, y1], [x0 + 30, y1], [x0, y1 - 30], [x0, y0 + 30]], true, 4), 5, seed, 16), css(col)); g.restore(); }

// ---- the pond at a time of day
const TOD = {
  dawn: { sky: [[0, '#9fc4d8'], [250, '#dcd6c6'], [440, '#f6c9a0']], water: [[440, '#eccaa8'], [700, '#a9c2c4'], [1080, '#6f9aa4']], trees: ['#4a6a5a', '#6a8a6a', '#8faa7c', '#b9c894'], haze: '#f1d2b4', hz: 0.42,
    cloud: { sh: '#d9b8b0', mid: '#f3dccb', lit: '#fff1dc', hi: '#fffaf0', base: '#c9a8a8' }, bank: '#8fa67a', pad: ['#5f9a62', '#3f7a4c', '#a8cf8a'], reed: ['#5a7a48', '#7f9a58', '#a8b86a'], glint: '#fff4dc', ink: INKC, lit: CREAM, tint: ['#f6c9a0', 0.08] },
  day: { sky: [[0, '#6fa9d6'], [300, '#a8cfe6'], [440, '#dcebe4']], water: [[440, '#c4dfd8'], [700, '#7fb4b8'], [1080, '#4f8a94']], trees: ['#3f6a44', '#5a8a52', '#7fae62', '#a8cf7a'], haze: '#cfe4e4', hz: 0.38,
    cloud: { sh: '#b9c6d8', mid: '#e9ece8', lit: '#fffaf0', hi: '#ffffff', base: '#a8b8cc' }, bank: '#7fae62', pad: ['#5aa05a', '#3a7c44', '#a8d88a'], reed: ['#4f8444', '#6fa050', '#a8c868'], glint: '#ffffff', ink: INKC, lit: CREAM, tint: null },
  gold: { sky: [[0, '#7fb0cc'], [270, '#e6d6a8'], [440, '#f6c888']], water: [[440, '#f2d09a'], [700, '#a9b79a'], [1080, '#5f8a88']], trees: ['#4f6a3a', '#7a8a44', '#a8a456', '#d6c070'], haze: '#f3d6a0', hz: 0.4,
    cloud: { sh: '#d9b890', mid: '#f6dcb0', lit: '#fff1cc', hi: '#fffae6', base: '#c9a080' }, bank: '#a8a456', pad: ['#7a9a4a', '#567a38', '#cfd884'], reed: ['#6a7a3a', '#94984a', '#d0c064'], glint: '#fff2c4', ink: INKC, lit: CREAM, tint: ['#f6c888', 0.12] },
  dusk: { sky: [[0, '#3f4a80'], [250, '#9a6a94'], [440, '#f09a78']], water: [[440, '#dc9480'], [700, '#6a5f8c'], [1080, '#2f3a64']], trees: ['#2c3050', '#40446a', '#5a5a80', '#7a6a8a'], haze: '#c8809a', hz: 0.3,
    cloud: { sh: '#6a5688', mid: '#b0709a', lit: '#f6a88a', hi: '#ffd0a8', base: '#54487a' }, bank: '#4a4a70', pad: ['#3f6a66', '#2a4a54', '#7aa094'], reed: ['#2f3f54', '#44546a', '#6a7088'], glint: '#ffc8a0', ink: P.inkCool, lit: CREAM, tint: ['#6a5f9c', 0.3] },
  night: { sky: [[0, '#0f1638'], [300, '#1c2a56'], [440, '#33477a']], water: [[440, '#2c4070'], [700, '#18264c'], [1080, '#0e1730']], trees: ['#0e1630', '#162244', '#20305a', '#2c3f6c'], haze: '#33477a', hz: 0.3,
    cloud: { sh: '#1c2a56', mid: '#2c3c6c', lit: '#4a5c8c', hi: '#6a7cac', base: '#141e44' }, bank: '#1c2c50', pad: ['#24485a', '#16303f', '#4a7c84'], reed: ['#121e3a', '#1c2c4c', '#2c4064'], glint: '#c8d8ff', ink: P.inkCool, lit: CREAM, tint: ['#24346c', 0.45] },
};
const HZN = 440;
// far plate: sky, clouds, a far treeline and its bank. World x from x0 to x0 + w.
function farPlate(tod, x0, w, seed, o = {}) {
  const Tm = TOD[tod], r = RNG(seed);
  return makePlate(x0, -200, w, HZN + 700, o.S ?? 1, g => {
    g.fillStyle = css(stopsAt(Tm.water, 520)); g.fillRect(x0, HZN, w, 520);
    g.save(); g.translate(x0, -200); paintSky(g, w, HZN + 200, Tm.sky.map(([y, c]) => [y + 200, c]), r, { var: 7 }); g.restore();
    if (o.stars) for (let i = 0; i < 260; i++) { g.fillStyle = css('#f4f0ff', 0.25 + 0.6 * r()); g.beginPath(); g.arc(x0 + r() * w, -200 + r() * (HZN + 120), 0.7 + r() * 1.6, 0, TAU); g.fill(); }
    if (o.moon) { const [mx, my] = o.moon; glowDot(g, mx, my, 260, '#dfe8ff', 0.3); fillPts(g, ring(mx, my, 54, 54, 40), '#f4f2e2'); fillPts(g, ring(mx + 20, my - 12, 48, 48, 40), css(stopsAt(Tm.sky, my), 0.94)); }
    if (o.sun) { const [sx, sy] = o.sun; glowDot(g, sx, sy, 420, '#fff2cc', 0.55); fillPts(g, ring(sx, sy, 46, 46, 40), '#fff8e0'); }
    const nc = Math.round(w / 620);
    for (let i = 0; i < nc; i++) { const cx = x0 + (i + 0.2 + 0.6 * r()) * w / nc, big = 0.6 + r() * 0.8; cumulus(g, cx, 60 + r() * 220, 300 * big + r() * 160, 70 * big + r() * 50, Tm.cloud, r, { n: 4 + Math.floor(r() * 4) }); }
    for (let i = 0; i < nc; i++) stratus(g, x0 + r() * w, 300 + r() * 100, 300 + r() * 400, 10 + r() * 10, Tm.cloud.mid, Tm.cloud.lit, r);
    // far hills and treeline, each clump different
    paintRegion(g, catmull([[x0 - 50, HZN + 60]].concat(Array.from({ length: 9 }, (_, i) => [x0 + i * w / 8, HZN - 60 - 50 * r() - 40 * Math.sin(i * 1.3 + seed)]), [[x0 + w + 50, HZN + 60]]), true, 6), mixv(Tm.trees[1], Tm.haze, Tm.hz + 0.3), r, { size: 50, a: 0.2, cols: [mixv(Tm.trees[1], Tm.haze, Tm.hz + 0.3), mixv(Tm.trees[2], Tm.haze, Tm.hz + 0.35)] });
    let x = x0 - 40; while (x < x0 + w + 40) { const rx = 50 + r() * 90, ry = 34 + r() * 50; crown(g, x, HZN - ry * 0.5 + 6, rx, ry, Tm.trees, r, { haze: Tm.haze, hazeAmt: Tm.hz, lumps: 5 + Math.floor(r() * 4) }); x += rx * (0.9 + r() * 1.3); }
    paintRegion(g, rough(rectP(x0, HZN - 4, x0 + w, HZN + 60), 3, seed, 30), mixv(Tm.bank, Tm.haze, 0.25), r, { size: 30, a: 0.3, stretch: 4, angVar: 0.05, cols: [mixv(Tm.bank, Tm.haze, 0.25), mixv(Tm.trees[2], Tm.haze, 0.3)] });
    paperOver(g, w, HZN + 700, 0.28);
  });
}
// one lily pad as a shape (a round leaf with a notch), in place
function padPts(x, y, R, rot = 0, sq = 0.36, seed = 1) { const p = []; for (let i = 0; i <= 30; i++) { const a = rot + 0.22 + i / 30 * (TAU - 0.44); p.push([x + Math.cos(a) * R * (1 + 0.04 * n1(i * 0.7, seed)), y + Math.sin(a) * R * sq * (1 + 0.04 * n1(i * 0.7, seed + 3))]); } p.push([x + Math.cos(rot) * R * 0.15, y + Math.sin(rot) * R * sq * 0.15]); return p; }
// water plate: the pond's surface from the horizon down, with reflections, glints and (side view) lily pads lying flat
function waterPlate(tod, x0, w, seed, o = {}) {
  const Tm = TOD[tod], r = RNG(seed), y0 = HZN + 30;
  return makePlate(x0, y0, w, 1300 - y0, o.S ?? 1, g => {
    paintRegion(g, rectP(x0, y0, x0 + w, 1300), stopsAt(Tm.water, 700), r, { size: 44, dens: 1.5, a: 0.5, stretch: 5, angVar: 0.03, colAt: (x, y, rr) => jit(stopsAt(Tm.water, y + (rr() - 0.5) * 80), rr, 9) });
    for (let i = 0; i < w / 14; i++) { const y = y0 + Math.pow(r(), 1.6) * 420; bristle(g, x0 + r() * w, y, 60 + r() * 200, 3 + r() * 5, 0, r() < 0.6 ? Tm.glint : Tm.trees[1], 0.12 + 0.16 * r(), r, 4); }
    for (let i = 0; i < w / 40; i++) dab(g, x0 + r() * w, y0 + r() * 60, 120 + r() * 200, 8 + r() * 10, 0, mixv(Tm.trees[1], Tm.haze, 0.3), 0.3, r);   // the treeline's reflection
    const np = o.pads ?? Math.round(w / 170);
    for (let i = 0; i < np; i++) { const y = y0 + 40 + Math.pow(r(), 0.8) * 560, R = (26 + r() * 40) * (0.5 + (y - y0) / 600), x = x0 + r() * w; if (o.keep && o.keep(x, y, R)) continue;
      const pp = padPts(x, y, R, r() * TAU, 0.34, i); fillPts(g, offsetPts(pp, 3, 5), css(stopsAt(Tm.water, 1000), 0.5)); cels(g, pp, { base: jit(Tm.pad[0], r, 14), sh: Tm.pad[1], sw: R * 0.14, rim: Tm.pad[2], rw: 2, rimA: 0.7, L: LIGHT, line: Tm.ink, lw: 1.6, la: 0.7, seed: i });
      if (r() < 0.16) { for (let k = 0; k < 7; k++) fillPts(g, xf(catmull([[-4, 0], [-7, -12], [0, -22], [7, -12], [4, 0]], true, 4), mat(x, y - 2, -1.2 + k * 0.4, R / 30)), css(k % 2 ? '#fbe6ea' : '#f7c6cf')); fillPts(g, ring(x, y - 4, R * 0.12, R * 0.08, 8), '#f2c94c'); } }
    paperOver(g, w, 1300 - y0, 0.28);
  });
}
// the log that is the number line: world x from xa to xb, its top at y, thickness th. Painted into a plate.
function logPlate(tod, xa, xb, y, th, seed, S = 1) {
  const Tm = TOD[tod], r = RNG(seed), bark = mixv('#8a6444', Tm.tint ? Tm.tint[0] : '#8a6444', Tm.tint ? Tm.tint[1] : 0), dk = mixv('#55381f', Tm.tint ? Tm.tint[0] : '#55381f', Tm.tint ? Tm.tint[1] * 0.8 : 0), lt = mixv('#c49a6a', Tm.tint ? Tm.tint[0] : '#c49a6a', Tm.tint ? Tm.tint[1] : 0);
  return makePlate(xa - 80, y - 60, xb - xa + 160, th + 150, S, g => {
    const top = [], bot = []; for (let x = xa; x <= xb; x += 40) { top.push([x, y + 5 * n1(x / 300, seed) + 2 * n1(x / 60, seed + 1)]); bot.unshift([x, y + th + 7 * n1(x / 260, seed + 2)]); }
    const shape = [[xa - 30, y + th * 0.5]].concat(top, [[xb + 34, y + th * 0.45]], bot);
    fillPts(g, offsetPts(shape, 0, 26), css(stopsAt(Tm.water, 1080), 0.45));                                                 // its shadow on the water
    for (let i = 0; i < (xb - xa) / 30; i++) bristle(g, xa + r() * (xb - xa), y + th + 24 + r() * 22, 60 + r() * 160, 4, 0, Tm.glint, 0.16, r, 3);
    cels(g, shape, { base: bark, sh: dk, sw: th * 0.42, L: { lx: 0, ly: -1 }, line: Tm.ink, lw: 3.4, seed, after: gg => {
      for (let i = 0; i < (xb - xa) / 9; i++) bristle(gg, xa + r() * (xb - xa), y + r() * th, 40 + r() * 150, 3 + r() * 5, (r() - 0.5) * 0.06, r() < 0.5 ? lt : dk, 0.3, r, 3);
      for (let i = 0; i < (xb - xa) / 420; i++) { const kx = xa + r() * (xb - xa), ky = y + th * (0.45 + 0.3 * r()); for (const k of [1, 0.6, 0.25]) inkLoop(gg, ring(kx, ky, 22 * k, 13 * k, 14), 1.6, { col: css(dk), seed: i }); }
      for (let i = 0; i < (xb - xa) / 26; i++) { const mx = xa + r() * (xb - xa); dab(gg, mx, y + 4 + r() * 10, 30 + r() * 60, 8 + r() * 10, 0, jit(Tm.pad[r() < 0.5 ? 0 : 2], r, 14), 0.75, r); }   // moss along the top
    } });
    // the sawn end with its rings, and a broken branch stub
    cels(g, ring(xb + 30, y + th * 0.48, 16, th * 0.5, 20), { base: lt, sh: bark, sw: 5, L: LIGHT, line: Tm.ink, lw: 2.6, seed: 4, after: gg => { for (const k of [0.7, 0.4]) inkLoop(gg, ring(xb + 30, y + th * 0.48, 16 * k, th * 0.5 * k, 16), 1.4, { col: css(dk) }); } });
    paperOver(g, xb - xa + 160, th + 150, 0.25);
  });
}
// a tick and its number painted on the face of the log
function tick(g, x, y, th, label, a = 1, o = {}) {
  if (a <= 0) return; ink(g, [[x, y - 6], [x + 1, y + th * 0.18], [x, y + th * 0.36]], o.w ?? 7, { col: css(CREAM), a: 0.95 * a, t0: 0.1, t1: 0.3, min: 0.5, seed: x | 0 });
  txt(g, label, x, y + th * 0.66, o.size ?? th * 0.5, CREAM, a, { edge: '#2a1610', edgeA: 0.5 });
}
// a hop's trace: an arc from x0 to x1 above (or, with down, below) the line y; prog 0..1 draws it
function hopArc(g, x0, x1, y, h, prog, col, o = {}) {
  if (prog <= 0) return null; const n = Math.max(6, Math.round(Math.abs(x1 - x0) / 14)), pts = []; const m = Math.max(2, Math.round(n * clamp(prog)));
  for (let i = 0; i <= m; i++) { const u = i / n; pts.push([lerp(x0, x1, u), y - h * 4 * u * (1 - u) * (o.down ? -1 : 1)]); }
  ink(g, pts, o.w ?? 6, { col: css(col), a: o.a ?? 0.95, t0: 0.04, t1: 0.1, min: 0.45, seed: (x0 + x1) | 0, jit: 0.3 });
  if (prog >= 1) { const d = x1 > x0 ? 1 : -1, e = [x1, y], k = o.down ? -1 : 1, s = clamp(Math.abs(x1 - x0) * 0.12, 6, 20); fillPts(g, [[e[0], e[1]], [e[0] - d * s * 0.2 - s * 0.55, e[1] - k * s * 1.1], [e[0] - d * s * 0.2 + s * 0.55, e[1] - k * s * 1.1]], css(col, o.a ?? 0.95)); }
  return [(x0 + x1) / 2, y - h * (o.down ? -1 : 1)];
}
// reeds and cattails that sway: drawn every frame from the wind
const windAt = (t, x = 0) => 0.6 * Math.sin(t * 0.9 + x * 0.004) + 0.4 * Math.sin(t * 1.7 + x * 0.011 + 1.3);
function reeds(g, t, x0, x1, y, n, seed, tod, o = {}) {
  const Tm = TOD[tod], hgt = o.h ?? 320;
  for (let i = 0; i < n; i++) {
    const x = lerp(x0, x1, hash(i, seed)), hh = hgt * (0.45 + 0.75 * hash(i, seed + 1)), sway = (windAt(t, x) * 0.06 + (hash(i, seed + 2) - 0.5) * 0.3) * hh, yy = y + 30 * hash(i, seed + 3);
    const c = catmull([[x, yy], [x + sway * 0.25, yy - hh * 0.5], [x + sway, yy - hh]], false, 5), col = Tm.reed[Math.floor(hash(i, seed + 4) * 3)];
    ink(g, c, 7 + 7 * hash(i, seed + 5), { col: css(col), t0: 0, t1: 0.85, min: 0.14, seed: i });
    if (hash(i, seed + 6) < (o.cat ?? 0.22)) { const p = c[c.length - 4], q = c[c.length - 1]; cels(g, capsule(p, q, 20, 18), { base: mixv('#6a4024', Tm.tint ? Tm.tint[0] : '#6a4024', Tm.tint ? Tm.tint[1] : 0), sh: mixv('#40220f', Tm.tint ? Tm.tint[0] : '#40220f', Tm.tint ? Tm.tint[1] : 0), sw: 5, L: LIGHT, line: Tm.ink, lw: 1.8, seed: i }); ink(g, [q, [q[0] + sway * 0.05, q[1] - 26]], 3, { col: css(col), seed: i }); }
  }
}
// rings on the water where something landed at time tl
function ripple(g, x, y, t, tl, col, n = 3) { for (let i = 0; i < n; i++) { const k = seg(t, tl + i * 0.22, tl + i * 0.22 + 1.5); if (k <= 0 || k >= 1) continue; const R = 20 + 120 * E.out2(k); inkLoop(g, ring(x, y, R, R * 0.26, 30), 3 * (1 - k) + 0.6, { col: css(col), a: 0.6 * (1 - k), seed: i, jit: 0.1 }); } }
// fireflies drifting in a box: positions from time only
function fireflies(g, t, n, seed, box, a = 1) {
  for (let i = 0; i < n; i++) { const x = box[0] + box[2] * (0.5 + 0.5 * n1(t * 0.07 + i * 7.1, seed)), y = box[1] + box[3] * (0.5 + 0.5 * n1(t * 0.09 + i * 3.7, seed + 2)), tw = 0.55 + 0.45 * Math.sin(t * (1.5 + hash(i, seed)) + i);
    glowDot(g, x, y, 26, '#f4f0a0', 0.5 * tw * a); fillPts(g, ring(x, y, 3.2, 3.2, 8), css('#fffbd0', a * (0.5 + 0.5 * tw))); }
}
// a dragonfly crossing the frame once between ta and tb
function dragonfly(g, t, ta, tb, y, seed = 1) {
  const k = seg(t, ta, tb); if (k <= 0 || k >= 1) return; const x = lerp(-80, W + 80, k) + 40 * n1(t * 1.4, seed), yy = y + 50 * n1(t * 1.1, seed + 3), fl = Math.sin(t * 60) > 0 ? 1 : 0.4;
  ink(g, [[x - 30, yy + 3], [x, yy], [x + 22, yy - 1]], 5, { col: css('#3a6f8c'), t0: 0.6, t1: 0.1, min: 0.3 }); fillPts(g, ring(x + 24, yy - 1, 5, 4.4, 8), '#2a4f64');
  for (const s of [-1, 1]) fillPts(g, catmull([[x + 8, yy], [x - 6, yy - 26 * s * fl], [x + 22, yy - 30 * s * fl], [x + 14, yy]], true, 4), css('#eef6ff', 0.55));
}
// a lily pad seen from above, big enough to carry lettering
function bigPad(g, x, y, R, rot, tod, o = {}) {
  const Tm = TOD[tod], a = o.a ?? 1; if (a <= 0) return; g.save(); g.globalAlpha = a;
  const pp = padPts(x, y, R, rot, o.sq ?? 0.86, o.seed ?? 1); fillPts(g, offsetPts(pp, 5, 9), css(stopsAt(Tm.water, 1080), 0.45));
  cels(g, pp, { base: o.base || Tm.pad[0], sh: o.sh || Tm.pad[1], sw: R * 0.12, rim: Tm.pad[2], rw: 3, rimA: 0.7, L: LIGHT, line: Tm.ink, lw: 2.6, seed: o.seed ?? 1, after: gg => { for (let i = 0; i < 9; i++) { const an = rot + 0.5 + i * 0.62; seam(gg, [[x + Math.cos(an) * R * 0.16, y + Math.sin(an) * R * 0.14], [x + Math.cos(an) * R * 0.9, y + Math.sin(an) * R * 0.78]], 2, css(Tm.pad[1]), i, 0.5); } } });
  g.restore();
}
