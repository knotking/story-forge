// ---------- the world: a small 3D camera, layered plates, mountains, lettering and small props ----------
function cam3(pos, at, F = 1150) {
  let fx = at[0] - pos[0], fy = at[1] - pos[1], fz = at[2] - pos[2]; const fl = Math.hypot(fx, fy, fz); fx /= fl; fy /= fl; fz /= fl;
  let rx = fz, rz = -fx; const rl = Math.hypot(rx, rz) || 1; rx /= rl; rz /= rl;
  const ux = fy * rz, uy = fz * rx - fx * rz, uz = -fy * rx;
  return p => { const dx = p[0] - pos[0], dy = p[1] - pos[1], dz = p[2] - pos[2], cz = dx * fx + dy * fy + dz * fz; if (cz < 0.2) return null; const k = F / cz; return [W / 2 + (dx * rx + dz * rz) * k, H / 2 - (dx * ux + dy * uy + dz * uz) * k, k, cz]; };
}
const proj = (Pj, pts) => { const o = []; for (const p of pts) { const q = Pj(p); if (!q) return null; o.push(q); } return o; };
function layer(g, cx, cy, z, d) { cam(g, 960 + (cx - 960) * d, 540 + (cy - 540) * d, 1 + (z - 1) * d); }
function slab(g, x0, y0, x1, y1, base, sh, o = {}) { cels(g, rough(rectP(x0, y0, x1, y1), o.rough ?? 1.3, o.seed ?? 5, 10), Object.assign({ base, sh, sw: o.sw ?? 7, L: LIGHT, line: P.ink, lw: o.lw ?? 2.6, seed: o.seed ?? 5 }, o)); }
function spark(g, x, y, R, col, a = 1, rot = 0) {
  if (a <= 0 || R <= 0.3) return; glowDot(g, x, y, R * 4.2, col, 0.45 * a);
  const p = []; for (let i = 0; i < 8; i++) { const an = rot + i / 8 * TAU, rr = i % 2 ? R * 0.42 : R * 1.25; p.push([x + Math.cos(an) * rr, y + Math.sin(an) * rr]); }
  fillPts(g, p, css(mixv(col, '#ffffff', 0.25), a)); fillPts(g, ring(x, y, R * 0.42, R * 0.42, 10), css('#fffdf2', a));
}
// a painted mountain: a rough peak with a lit face, a shadow face and snow on top
function peak(g, r, x, base, w, h, c, o = {}) {
  const ap = [x + w * (o.skew ?? 0.06), base - h], n = 9, L = [], R = [];
  for (let i = 0; i <= n; i++) { const u = i / n; L.push([lerp(ap[0], x - w / 2, u) + (i && i < n ? (r() - 0.5) * w * 0.07 : 0), lerp(ap[1], base, Math.pow(u, 0.85)) + (i && i < n ? (r() - 0.5) * h * 0.05 : 0)]); R.push([lerp(ap[0], x + w / 2, u) + (i && i < n ? (r() - 0.5) * w * 0.07 : 0), lerp(ap[1], base, Math.pow(u, 0.85)) + (i && i < n ? (r() - 0.5) * h * 0.05 : 0)]); }
  const ridge = [ap]; for (let i = 1; i <= n; i++) ridge.push([lerp(ap[0], x + w * 0.08, i / n) + (r() - 0.5) * w * 0.06, lerp(ap[1], base, i / n)]);
  paintRegion(g, L.concat(ridge.slice().reverse()), c.lit, r, { size: 26, dens: 1.6, a: 0.3, cols: [c.lit, mixv(c.lit, '#ffffff', 0.15), mixv(c.lit, c.sh, 0.3)], ang: 1.0, angVar: 0.5, stretch: 3 });
  paintRegion(g, ridge.concat(R.slice().reverse()), c.sh, r, { size: 26, dens: 1.6, a: 0.3, cols: [c.sh, mixv(c.sh, '#000000', 0.12), mixv(c.sh, c.lit, 0.2)], ang: 2.1, angVar: 0.5, stretch: 3 });
  if (c.snow) { const k = o.snow ?? 0.38, cut = i => Math.round(n * k) >= i, sl = L.filter((p, i) => cut(i)), sr = R.filter((p, i) => cut(i)), rg = ridge.filter((p, i) => cut(i));
    const zig = (a, b, sd) => { const q = []; for (let i = 0; i <= 6; i++) q.push([lerp(a[0], b[0], i / 6), lerp(a[1], b[1], i / 6) + (i % 2 ? h * 0.06 : -h * 0.02) * (i && i < 6 ? 1 : 0)]); return q; };
    paintRegion(g, sl.concat(zig(sl[sl.length - 1], rg[rg.length - 1], 1), rg.slice().reverse()), c.snow, r, { size: 18, dens: 1.5, a: 0.25, cols: [c.snow, mixv(c.snow, '#ffffff', 0.4)] });
    paintRegion(g, rg.concat(zig(rg[rg.length - 1], sr[sr.length - 1], 2), sr.slice().reverse()), mixv(c.snow, c.sh, 0.45), r, { size: 18, dens: 1.5, a: 0.25 }); }
}
function hills(g, r, y, amp, col, sd, x0 = -300, x1 = 2300, bot = 1400) { const h = [[x0, bot]]; for (let x = x0; x <= x1; x += 30) h.push([x, y - amp * (0.5 + 0.5 * fbm(x / 520, sd, 3, 3))]); h.push([x1, bot]); paintRegion(g, h, col, r, { size: 30, dens: 1.5, a: 0.28, cols: [col, mixv(col, '#ffffff', 0.1), mixv(col, '#000000', 0.1)], stretch: 3 }); }
// a small fire: three licking tongues on twos, with a warm pool of light
function fire(g, x, y, s, t) {
  const k = Math.floor(t * 12); glowDot(g, x, y - 40 * s, 260 * s, '#ffb45a', 0.35 + 0.05 * hash(k, 2));
  for (const [dx, lw, c] of [[-22, 0.7, '#f2702a'], [20, 0.8, '#f2702a'], [0, 1, '#ffb347'], [0, 0.55, '#fff0b8']]) { const hgt = 110 * s * lw * (0.85 + 0.3 * hash(k + dx, 5)), le = 16 * s * (hash(k + dx, 7) - 0.5);
    fillPts(g, catmull([[x + dx * s - 22 * s * lw, y], [x + dx * s - 14 * s * lw, y - hgt * 0.5], [x + dx * s + le, y - hgt], [x + dx * s + 14 * s * lw, y - hgt * 0.5], [x + dx * s + 22 * s * lw, y], [x + dx * s, y + 8 * s]], true, 5), css(c)); }
  for (const [a, b] of [[-60, 0.14], [60, -0.14]]) cels(g, xf(capsule([-56, 0], [56, 0], 20, 18), mat(x + a * 0.2 * s, y + 8 * s, b, s)), { base: '#5a3a26', sh: '#3a2416', sw: 4 * s, L: LIGHT, line: P.ink, lw: 2 * s, seed: a + 70 });
}
// an oil lamp with a single flame
function lamp(g, x, y, s, t) { const k = Math.floor(t * 12), le = 4 * s * (hash(k, 3) - 0.5); glowDot(g, x, y - 26 * s, 200 * s, '#ffcf7a', 0.4);
  cels(g, xf(catmull([[-34, -10], [34, -10], [22, 8], [0, 14], [-22, 8]], true, 5), mat(x, y, 0, s)), { base: '#c9a24c', sh: '#94702c', sw: 4 * s, L: LIGHT, line: P.ink, lw: 2 * s, seed: 3 });
  fillPts(g, catmull([[x - 8 * s, y - 10 * s], [x + le, y - 52 * s], [x + 8 * s, y - 10 * s], [x, y - 4 * s]], true, 5), '#ffb347'); fillPts(g, catmull([[x - 4 * s, y - 10 * s], [x + le * 0.5, y - 32 * s], [x + 4 * s, y - 10 * s]], true, 5), '#fff3c4'); }
// a quiet place-and-date label, top left
function label(g, t, t0, t1, title, sub) { const a = Math.min(seg(t, t0, t0 + 0.6), 1 - seg(t, t1 - 0.6, t1)); if (a <= 0) return; caption(g, title, { x: 96, y: 124, align: 'left', size: 58, weight: 600, a }); if (sub) caption(g, sub, { x: 99, y: 174, align: 'left', size: 32, a: a * 0.92 }); }
