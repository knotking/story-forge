// ---------- props for "How the Second World War Was Won". Machines and places only; nothing copied from any film. ----------
// a Chain Home style radar mast: a tall timber-and-steel lattice with cross arms
function mast(g, x, y, h, seed = 1) {
  const w = h * 0.11, col = css('#2c2a30');
  for (const k of [-1, 1]) ink(g, [[x + k * w, y], [x + k * w * 0.35, y - h]], h * 0.012, { col, t0: 0, t1: 0, min: 0.8, seed: seed + k });
  for (let i = 0; i < 9; i++) { const u0 = i / 9, u1 = (i + 1) / 9, wa = w * lerp(1, 0.35, u0), wb = w * lerp(1, 0.35, u1), s = i % 2 ? 1 : -1;
    ink(g, [[x - s * wa, y - h * u0], [x + s * wb, y - h * u1]], h * 0.007, { col, t0: 0, t1: 0, min: 0.7, seed: seed + i, a: 0.9 }); ink(g, [[x - wb, y - h * u1], [x + wb, y - h * u1]], h * 0.006, { col, t0: 0, t1: 0, min: 0.7, seed: seed + 20 + i, a: 0.8 }); }
  for (let i = 0; i < 3; i++) ink(g, [[x - w * 1.5, y - h * (0.72 + i * 0.12)], [x + w * 1.5, y - h * (0.72 + i * 0.12)]], h * 0.01, { col, t0: 0.1, t1: 0.1, min: 0.5, seed: seed + 40 + i });
  return [x, y - h];
}
// a single-engine fighter of the period in profile (generic: low wing, bubble canopy, three-blade blur)
function fighter(g, x, y, s, rot, t, o = {}) {
  const T = p => xf(p, mat(x, y, rot, s * (o.flip ? -1 : 1), s)), body = o.col || '#6f7f5c', sh = o.sh || '#4d5a40', C = { sw: 5 * s, L: LIGHT, line: P.ink, lw: Math.max(1, 2.2 * s) };
  cels(g, T([[-150, -10], [-176, -56], [-146, -54], [-124, -12]]), Object.assign({ base: body, sh, seed: 2 }, C));
  cels(g, T(rib(catmull([[-170, -6], [-80, -16], [40, -16], [110, -4], [128, 4]], false, 6), 1, 0, 1, u => lerp(12, 44, Math.sin(Math.PI * Math.min(1, u * 1.2)) * 0.9 + 0.1))), Object.assign({ base: body, sh, seed: 3 }, C));
  cels(g, T(catmull([[-14, -26], [4, -44], [34, -44], [52, -24]], true, 5)), Object.assign({ base: '#bcd4de', sh: '#8fb0c0', seed: 4 }, C));
  cels(g, T(catmull([[-40, 4], [10, -2], [60, 6], [20, 22], [-30, 18]], true, 5)), Object.assign({ base: mixv(body, '#000000', 0.15), sh, seed: 5 }, C));
  if (!o.still) { const pr = Math.floor(t * 12) % 2; cels(g, T(ring(132, 2, pr ? 4 : 7, pr ? 50 : 40, 14)), { base: '#5a4a3a', lw: 1.2 * s, line: P.ink, L: LIGHT, seed: 6, la: 0.6 }); }
  if (o.wheels) for (const px of [0, 40]) { ink(g, T([[px, 14], [px + 4, 40]]), 4 * s, { col: css('#3a3a3a'), t0: 0, t1: 0, min: 0.8 }); cels(g, T(ring(px + 4, 44, 11)), { base: '#3a3632', lw: 1.6 * s, line: P.ink, L: LIGHT, seed: 7 }); }
}
// the codebreaking machine: a cabinet of rows of turning drums (after the wartime "bombes"), drawn as a design of its own
function bombe(g, x, y, s, t, run) {
  const T = p => xf(p, mat(x, y, 0, s)), cols = ['#b5433a', '#d9a441', '#6a8f6a'];
  cels(g, T(rough(rectP(-330, -470, 330, 0), 1.4, 3, 14)), { base: '#4a4640', sh: '#2e2b27', sw: 14 * s, rim: '#7a746a', rw: 4 * s, L: LIGHT, line: P.ink, lw: 3 * s, seed: 2 });
  for (const px of [-300, 300]) cels(g, T(rectP(px - 14, -8, px + 14, 14)), { base: '#2e2b27', lw: 2 * s, line: P.ink, L: LIGHT, seed: 3 });
  for (let r = 0; r < 3; r++) for (let c = 0; c < 9; c++) {
    const cx = -264 + c * 66, cy = -390 + r * 130, sp = (0.6 + 0.5 * hash(c, r)) * (r + 1) * 0.8, a = t * 7 * sp * run + c + r;
    cels(g, T(ring(cx, cy, 27, 27, 20)), { base: cols[r], sh: mixv(cols[r], '#000000', 0.35), sw: 5 * s, rim: mixv(cols[r], '#ffffff', 0.4), rw: 2 * s, L: LIGHT, line: P.ink, lw: 2 * s, seed: c + r * 9, after: gg => {
      fillPts(gg, T(ring(cx, cy, 9, 9, 10)), css('#e9dfc4')); seam(gg, T([[cx, cy], pol([cx, cy], a, 24)]), 4 * s, '#f6f1e2', 5, 0.95); } });
  }
  for (let c = 0; c < 9; c++) fillPts(g, T(ring(-264 + c * 66, -40, 6, 6, 8)), css(run > 0.5 && Math.floor(t * 6 + c * 1.7) % 3 === 0 ? '#ffe9a8' : '#6a5a3a'));
}
// slanting rain and drifting snow: every drop a function of time
function rain(g, t, n, seed, a = 0.5) {
  for (let i = 0; i < n; i++) { const h1 = hash(i, seed), h2 = hash(i, seed + 1), u = (t * (1.6 + h2) + h1 * 7) % 1, x = ((h1 * 2600 - u * 300) % 2300) - 150, y = -100 + u * 1300, L = 40 + 50 * h2;
    ink(g, [[x, y], [x - L * 0.25, y + L]], 2.2, { col: css('#dfe8ec'), a: a * (0.4 + 0.6 * h2), t0: 0.3, t1: 0.6, min: 0.2, seed: i }); }
}
function snow(g, t, n, seed, a = 0.9) {
  for (let i = 0; i < n; i++) { const h1 = hash(i, seed), h2 = hash(i, seed + 1), h3 = hash(i, seed + 2), u = (t * (0.07 + 0.09 * h2) + h1) % 1;
    const x = ((h3 * 2200 + t * 40 * (h2 - 0.3) + 60 * Math.sin(t * 0.8 + i)) % 2200 + 2200) % 2200 - 140, y = -60 + u * 1200, r = 2 + 4.5 * h2;
    g.fillStyle = css('#f6f8fb', a * (0.5 + 0.5 * h3)); g.beginPath(); g.ellipse(x, y, r, r * 0.85, h1 * 3, 0, TAU); g.fill(); }
}
// a broken building for a painted plate: jagged top, empty windows
function ruin(g, r, x, y, w, h, col) {
  const top = [[x, y]]; let px = x; while (px < x + w) { top.push([px, y - h * (0.45 + 0.55 * r())]); px += 14 + r() * 40; top.push([px, y - h * (0.45 + 0.55 * r())]); } top.push([x + w, y]);
  paintRegion(g, top, col, r, { size: 16, dens: 1.8, a: 0.3, cols: [col, mixv(col, '#000000', 0.18), mixv(col, '#ffffff', 0.12)] });
  for (let i = 0; i < w * h / 5200; i++) { const wx = x + 14 + r() * (w - 44), wy = y - 30 - r() * h * 0.5; fillPts(g, rough(rectP(wx, wy - 34, wx + 22, wy), 1.5, i, 6), css(mixv(col, '#0e1016', 0.75))); }
}
function flag(g, x, y, h, t, col, sh, wind = 1, up = 1) {
  ink(g, [[x, y], [x + 4, y - h]], Math.max(3, h * 0.025), { col: css('#3a2c20'), t0: 0, t1: 0.05, min: 0.8 });
  const W_ = h * 0.62 * up, c = []; for (let i = 0; i <= 14; i++) { const u = i / 14; c.push([x + 6 + u * W_, y - h * 0.82 + Math.sin(u * 5 - t * 7) * h * 0.035 * u * wind + u * u * h * 0.1 * (1 - up * 0.7)]); }
  if (W_ > 6) cels(g, rib(c, h * 0.36, 0, 1, () => 1), { base: col, sh, sw: 8, L: LIGHT, line: P.ink, lw: 2.4, seed: 4 });
}
function carrier(g, x, y, s) {
  const T = p => xf(p, mat(x, y, 0, s)), G = { sw: 9 * s, L: LIGHT, line: P.ink, lw: 2.6 * s };
  cels(g, T(catmull([[-520, -40], [540, -40], [500, 10], [440, 40], [-470, 40], [-510, 6]], true, 4)), Object.assign({ base: '#77808a', sh: '#525a64', seed: 2, after: gg => fillPts(gg, T(rectP(-540, 24, 560, 60)), css('#3f464e')) }, G));
  cels(g, T(rectP(-560, -58, 580, -38)), Object.assign({ base: '#b9a98a', sh: '#8a7c62', seed: 3 }, G));
  cels(g, T(rough(rectP(120, -150, 230, -58), 1, 4, 10)), Object.assign({ base: '#8a929c', sh: '#5f6770', seed: 4, after: gg => { for (let i = 0; i < 4; i++) fillPts(gg, T(rectP(134 + i * 22, -132, 148 + i * 22, -122)), css('#2c3036')); } }, G));
  cels(g, T(rectP(150, -200, 186, -150)), Object.assign({ base: '#6f7780', sh: '#4a5058', seed: 5 }, G));
  ink(g, T([[168, -200], [170, -270]]), 4 * s, { col: css('#3a3e44'), t0: 0, t1: 0.3, min: 0.6 }); ink(g, T([[146, -246], [194, -246]]), 3 * s, { col: css('#3a3e44'), t0: 0.2, t1: 0.2, min: 0.5 });
  for (let i = 0; i < 16; i++) fillPts(g, T(rectP(-520 + i * 62, -50, -500 + i * 62, -46)), css('#f1ead2', 0.8));
}
// a landing craft: flat box, square bow ramp that drops (ramp 0..1), helmets showing over the side
function landingCraft(g, x, y, s, ramp, bob, flip) {
  const T = p => xf(p, mat(x, y + bob, 0, flip ? -s : s, s)), G = { sw: 7 * s, L: LIGHT, line: P.ink, lw: 2.4 * s };
  for (let i = 0; i < 6; i++) cels(g, T(ring(-10 + i * 34, -74 + 3 * Math.sin(i * 2.3), 12, 10, 12)), { base: '#5a6240', sh: '#3e4430', sw: 3 * s, L: LIGHT, line: P.ink, lw: 1.6 * s, seed: i });
  cels(g, T(rough([[-90, -66], [200, -66], [214, 0], [-104, 0]], 1, 3, 10)), Object.assign({ base: '#6f7a80', sh: '#4c555a', seed: 2, after: gg => fillPts(gg, T(rectP(-110, -14, 220, 6)), css('#3f474c')) }, G));
  cels(g, T(rectP(150, -104, 200, -66)), Object.assign({ base: '#7d888e', sh: '#555e63', seed: 3 }, G));
  const a = -Math.PI / 2 - ramp * 1.75, hinge = [-98, -4], tip = pol(hinge, a, 82);
  cels(g, T(capsule(hinge, tip, 12, 12)), Object.assign({ base: '#8a959b', sh: '#5f686d', seed: 4 }, G));
}
function hedgehog(g, x, y, s, seed) {
  for (const [a, b] of [[[-34, 0], [30, -52]], [[34, 0], [-28, -54]], [[-6, 6], [4, -62]]]) ink(g, [[x + a[0] * s, y + a[1] * s], [x + b[0] * s, y + b[1] * s]], 9 * s, { col: css('#2c2a2c'), t0: 0.04, t1: 0.04, min: 0.8, seed: seed + a[0] });
}
function balloon(g, x, y, s, groundY) {
  ink(g, [[x, y + 20 * s], [x + 30 * s, groundY]], 1.6, { col: css('#3a3e44'), a: 0.6, t0: 0, t1: 0, min: 0.8 });
  for (const k of [-1, 1]) cels(g, xf([[-62, 0], [-96, k * 26], [-84, 0]], mat(x, y, 0.1, s)), { base: '#9aa2a6', lw: 1.4, line: P.ink, L: LIGHT, seed: 3 + k });
  cels(g, xf(ring(0, 0, 70, 26, 26), mat(x, y, 0.1, s)), { base: '#b4bcc0', sh: '#868e92', sw: 6 * s, L: LIGHT, line: P.ink, lw: 1.6, seed: 2 });
}
// a three-gun turret for a painted plate
function turret(g, x, y, s) {
  const T = p => xf(p, mat(x, y, 0, s)), G = { sw: 12 * s, L: LIGHT, line: P.ink, lw: 3 * s };
  for (let i = 0; i < 3; i++) cels(g, T(capsule([120, -150 + i * 14], [640, -250 + i * 34], 34 - i * 2, 24)), Object.assign({ base: '#8f979f', sh: '#646b72', seed: 5 + i }, G));
  cels(g, T(catmull([[-260, 0], [-240, -190], [-120, -230], [120, -200], [190, -90], [180, 0]], true, 5)), Object.assign({ base: '#9aa2aa', sh: '#6b727a', rim: '#c9d0d6', rw: 4 * s, seed: 2 }, G));
  cels(g, T(rectP(-300, -8, 240, 40)), Object.assign({ base: '#7d858d', sh: '#565d64', seed: 3 }, G));
}
function headstone(g, x, y, s, r) {
  const sh = xf(catmull([[-11, 0], [-11, -30], [-7, -40], [7, -40], [11, -30], [11, 0]], true, 4), mat(x, y, (r() - 0.5) * 0.05, s));
  path(g, sh); g.fillStyle = css(jit('#eef0ea', r, 8)); g.fill(); g.save(); path(g, sh); g.clip(); path(g, offsetPts(sh, 4 * s, 0)); g.fillStyle = css('#b9c2c8', 0.8); g.fill(); g.restore();
  if (s > 0.9) inkLoop(g, sh, 1.6 * s, { col: P.ink, a: 0.55, seed: 3 });
}
function poppy(g, x, y, h, sway, seed) {
  const top = [x + sway * h * 0.5, y - h];
  ink(g, catmull([[x, y], [x + sway * h * 0.15, y - h * 0.55], top], false, 4), Math.max(2, h * 0.035), { col: css('#4c6a30'), t0: 0, t1: 0.3, min: 0.4, seed });
  const R = h * 0.2;
  cels(g, scallop(top[0], top[1], R, seed, 5, 0.82), { base: '#c8372c', sh: '#8f2420', sw: R * 0.3, L: LIGHT, line: P.ink, lw: Math.max(1.2, R * 0.09), seed });
  fillPts(g, ring(top[0], top[1] + R * 0.1, R * 0.26, R * 0.2, 8), css('#241410'));
}
function bird(g, x, y, s, flap, col) { for (const k of [-1, 1]) ink(g, catmull([[x, y], [x + k * s * 0.5, y - s * (0.25 + 0.3 * flap)], [x + k * s, y - s * 0.1 * flap]], false, 4), Math.max(1.6, s * 0.14), { col, t0: 0.05, t1: 0.5, min: 0.3 }); }
// a low grey warship in profile, for the horizon or an escort
function destroyer(g, x, y, s, rot) {
  const T = p => xf(p, mat(x, y, rot, s)), G = { sw: 6 * s, L: LIGHT, line: P.ink, lw: 2.2 * s };
  ink(g, T([[20, -60], [22, -150]]), 4 * s, { col: css('#3a3e44'), t0: 0, t1: 0.3, min: 0.6 });
  for (const [a, b, c, d] of [[-60, -66, 30, -30], [-20, -96, 14, -66], [60, -54, 110, -30], [-130, -48, -90, -30]]) cels(g, T(rectP(a, b, c, d)), Object.assign({ base: '#8f979f', sh: '#646b72', seed: a + 200 }, G));
  ink(g, T([[110, -44], [170, -52]]), 6 * s, { col: css('#565d64'), t0: 0, t1: 0.1, min: 0.8 });
  cels(g, T(catmull([[-230, -32], [250, -36], [214, -6], [180, 10], [-200, 10], [-222, -6]], true, 4)), Object.assign({ base: '#7d858d', sh: '#565d64', seed: 2, after: gg => fillPts(gg, T(rectP(-240, 0, 260, 20)), css('#3f464e')) }, G));
}
// one band of sea: a filled swell with an inked crest. waveY gives the same surface for things that float on it.
const waveY = (x, t, y, amp, wl, seed, sp = 1) => y + amp * Math.sin(x / wl + t * sp + seed) + amp * 0.45 * Math.sin(x / (wl * 0.37) - t * sp * 1.4 + seed * 2);
function wave(g, t, y, amp, wl, col, crest, seed, sp = 1) {
  const pts = []; for (let x = -240; x <= 2400; x += 40) pts.push([x, waveY(x, t, y, amp, wl, seed, sp)]);
  if (col) fillPts(g, [[-240, 1500], ...pts, [2400, 1500]], css(col));
  if (crest) ink(g, pts, Math.max(2, amp * 0.22), { col: css(crest), a: 0.55, t0: 0.05, t1: 0.05, min: 0.5, seed });
}
function smoke(g, x, y, t, amt, s, seed, col = '#2e2c30') {
  for (let i = 0; i < 16; i++) { const u = (t * 0.22 + hash(i, seed)) % 1, r = (16 + 70 * u) * s;
    g.fillStyle = css(col, amt * (1 - u) * 0.5); g.beginPath(); g.ellipse(x + (u * 150 + 24 * Math.sin(i + t)) * s, y - u * 300 * s, r, r * 0.85, 0, 0, TAU); g.fill(); }
}
const walk = (t, rate = 2.2) => ({ stride: Math.sin(t * rate * Math.PI), bob: -4 * Math.abs(Math.sin(t * rate * Math.PI)) });
