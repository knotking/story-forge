// ---------- aircraft and places for "The Story of Flight". Each machine is a simple design of its own, drawn in profile, nose to the right. ----------
const LINE = id => B.narration.find(n => Math.abs(n.t - CUE[id]) < 0.03) || { t: CUE[id], d: 4 };
const walk = (t, rate = 2.2) => ({ stride: Math.sin(t * rate * Math.PI), bob: -4 * Math.abs(Math.sin(t * rate * Math.PI)) });
function glow(g, x, y, R, col, a) { if (a <= 0) return; const gr = g.createRadialGradient(x, y, 0, x, y, R); gr.addColorStop(0, css(col, a)); gr.addColorStop(0.35, css(col, a * 0.45)); gr.addColorStop(1, css(col, 0)); g.fillStyle = gr; g.fillRect(x - R, y - R, 2 * R, 2 * R); }
function bird(g, x, y, s, flap, col) { for (const k of [-1, 1]) ink(g, catmull([[x, y], [x + k * s * 0.5, y - s * (0.25 + 0.3 * flap)], [x + k * s, y - s * 0.1 * flap]], false, 4), Math.max(1.6, s * 0.14), { col, t0: 0.05, t1: 0.5, min: 0.3 }); }
const waveY = (x, t, y, amp, wl, seed, sp = 1) => y + amp * Math.sin(x / wl + t * sp + seed) + amp * 0.45 * Math.sin(x / (wl * 0.37) - t * sp * 1.4 + seed * 2);
function wave(g, t, y, amp, wl, col, crest, seed, sp = 1) { const pts = []; for (let x = -240; x <= 2400; x += 40) pts.push([x, waveY(x, t, y, amp, wl, seed, sp)]);
  if (col) fillPts(g, [[-240, 1500], ...pts, [2400, 1500]], css(col)); if (crest) ink(g, pts, Math.max(2, amp * 0.22), { col: css(crest), a: 0.5, t0: 0.05, t1: 0.05, min: 0.5, seed }); }
const blur = (g, T, x, y, r, t, s) => { const pr = Math.floor(t * 12) % 2; cels(g, T(ring(x, y, pr ? r * 0.1 : r * 0.16, pr ? r : r * 0.82, 14)), { base: '#5a4a3a', lw: 1.2 * s, line: P.ink, L: LIGHT, seed: 6, la: 0.6 }); };
// draw the first part of a line, for a drawing that appears stroke by stroke
function sketch(g, pts, w, prog, col = '#5a3a26') { if (prog <= 0) return; const d = densify(pts, false, 8), n = Math.max(2, Math.floor(d.length * clamp(prog))); ink(g, d.slice(0, n), w, { col: css(col), a: 0.9, t0: 0.05, t1: 0.1, min: 0.5, seed: Math.round(pts[0][0]) }); }
function kite(g, x, y, s, rot, t, hand) {
  const T = p => xf(p, mat(x, y, rot, s));
  if (hand) ink(g, catmull([hand, [lerp(hand[0], x, 0.5), lerp(hand[1], y, 0.5) + 60], [x, y + 20 * s]], false, 8), 1.8, { col: css('#4a3a2a'), a: 0.8, t0: 0, t1: 0, min: 0.9 });
  const tail = []; for (let i = 0; i <= 10; i++) tail.push([Math.sin(i * 1.2 + t * 5) * 12 * (i / 10), 60 + i * 16]); ink(g, T(tail), 3 * s, { col: css('#d98a3a'), t0: 0, t1: 0.3, min: 0.5 });
  for (let i = 2; i <= 10; i += 3) fillPts(g, T(ring(tail[i][0], tail[i][1], 8, 5, 8)), css('#f2c230'));
  cels(g, T([[0, -70], [46, -10], [0, 60], [-46, -10]]), { base: '#d9523c', sh: '#a8382a', sw: 5 * s, L: LIGHT, line: P.ink, lw: 2 * s, seed: 2 }); seam(g, T([[0, -70], [0, 60]]), 2 * s, css('#7a2a20'), 3); seam(g, T([[-46, -10], [46, -10]]), 2 * s, css('#7a2a20'), 4);
}
function hotBalloon(g, x, y, s, t) {
  const T = p => xf(p, mat(x, y, 0.03 * Math.sin(t * 0.7), s)), cols = ['#3f5f9a', '#e9c46a'];
  glow(g, x, y + 150 * s, 120 * s, '#ffb04a', 0.5 + 0.2 * Math.sin(t * 9));
  for (const k of [-1, 1]) ink(g, T([[k * 60, 120], [k * 34, 190]]), 2.5 * s, { col: css('#4a3a2a'), t0: 0, t1: 0, min: 0.9 });
  const env = catmull([[0, -210], [120, -170], [170, -40], [110, 80], [50, 130], [-50, 130], [-110, 80], [-170, -40], [-120, -170]], true, 6);
  cels(g, T(env), { base: cols[0], sh: '#2c4474', sw: 16 * s, rim: '#6a8ac4', rw: 4 * s, L: LIGHT, line: P.ink, lw: 3 * s, seed: 2, after: gg => {
    fillPts(gg, T(rectP(-180, -70, 180, -44)), css(cols[1])); fillPts(gg, T(rectP(-180, 60, 180, 78)), css(cols[1]));
    for (let i = 0; i < 7; i++) { fillPts(gg, T(ring(-150 + i * 50, -6, 16, 22, 12)), css(cols[1])); fillPts(gg, T(ring(-150 + i * 50, -130, 10, 14, 10)), css(cols[1], 0.8)); } } });
  for (const hx of [-18, 16]) fillPts(g, T(ring(hx, 178, 9, 9, 10)), css('#e6b890'));
  cels(g, T(catmull([[-50, 186], [50, 186], [42, 226], [-42, 226]], true, 4)), { base: '#a8743f', sh: '#7a5028', sw: 5 * s, L: LIGHT, line: P.ink, lw: 2.2 * s, seed: 3 });
}
function glider(g, x, y, s, rot, t) {
  const T = p => xf(p, mat(x, y, rot, s)), sw = 8 * Math.sin(t * 5);
  for (const lx of [-8, 8]) cels(g, T(capsule([lx, 30], [lx - 18 + sw * (lx > 0 ? 1 : -1), 112], 18, 12)), { base: '#4a4a52', sh: '#2e2e34', sw: 4 * s, L: LIGHT, line: P.ink, lw: 2 * s, seed: 5 });
  cels(g, T(capsule([0, -6], [0, 40], 26, 22)), { base: '#f1ece0', sh: '#cfc6b0', sw: 4 * s, L: LIGHT, line: P.ink, lw: 2 * s, seed: 6 }); cels(g, T(ring(14, -22, 13, 14, 12)), { base: '#f0caa8', sh: '#d6a482', sw: 3 * s, L: LIGHT, line: P.ink, lw: 2 * s, seed: 7 });
  cels(g, T([[-150, -8], [-210, -40], [-200, 4], [-140, 4]]), { base: '#e9dfc4', sh: '#c2b694', sw: 4 * s, L: LIGHT, line: P.ink, lw: 2 * s, seed: 8 });
  ink(g, T([[-150, -2], [20, -10]]), 4 * s, { col: css('#7a5028'), t0: 0, t1: 0, min: 0.9 });
  const wing = catmull([[-120, -18], [-40, -52], [70, -50], [150, -22], [110, -10], [60, -20], [10, -8], [-40, -20], [-90, -6]], true, 5);
  cels(g, T(wing), { base: '#f1e8cc', sh: '#c9bd98', sw: 8 * s, L: LIGHT, line: P.ink, lw: 2.4 * s, seed: 9, after: gg => { for (let i = 0; i < 6; i++) seam(gg, T([[-90 + i * 42, -50], [-80 + i * 40, -6]]), 1.6 * s, css('#8a7a52'), i); } });
}
// the 1903 machine: two wings, the elevator out in front, twin rudders behind, two pusher propellers, the pilot lying on the lower wing
function flyer(g, x, y, s, rot, t, spin) {
  const T = p => xf(p, mat(x, y, rot, s)), W_ = { base: '#efe6cc', sh: '#c2b694', sw: 5 * s, L: LIGHT, line: P.ink, lw: 2 * s }, wood = css('#7a5028');
  for (const [a, b] of [[[-150, -70], [-260, -78]], [[-150, 0], [-260, -20]], [[160, -8], [300, -40]], [[160, -62], [300, -56]], [[-110, 6], [200, 30]], [[200, 30], [300, -40]]]) ink(g, T([a, b]), 3 * s, { col: wood, t0: 0, t1: 0, min: 0.9 });
  for (const yy of [-84, -30]) cels(g, T(rectP(-290, yy, -250, yy + 46)), Object.assign({ seed: 3 + yy }, W_));
  for (const yy of [-62, -40]) cels(g, T(catmull([[262, yy], [330, yy - 6], [336, yy + 2], [262, yy + 8]], true, 4)), Object.assign({ seed: 5 + yy }, W_));
  if (spin) for (const px of [-176, -168]) blur(g, T, px, -34, 62, t + px, s);
  for (let i = 0; i < 7; i++) ink(g, T([[-150 + i * 52, -4], [-150 + i * 52, -70]]), 2.4 * s, { col: wood, t0: 0, t1: 0, min: 0.9, seed: i });
  cels(g, T(catmull([[-170, -4], [170, -10], [180, -2], [170, 6], [-170, 8]], true, 4)), Object.assign({ seed: 7 }, W_));
  cels(g, T(capsule([-30, -12], [70, -14], 22, 18)), { base: '#3a3d46', sh: '#26282e', sw: 3 * s, L: LIGHT, line: P.ink, lw: 2 * s, seed: 8 }); cels(g, T(ring(88, -20, 12, 12, 12)), { base: '#f0caa8', sh: '#d6a482', sw: 2 * s, L: LIGHT, line: P.ink, lw: 2 * s, seed: 9 }); fillPts(g, T(ring(84, -28, 13, 7, 10)), css('#4a4a52'));
  cels(g, T(catmull([[-170, -74], [170, -80], [180, -72], [170, -64], [-170, -62]], true, 4)), Object.assign({ seed: 10 }, W_));
}
// one function for every later aeroplane. o: L (half length), F (fuselage depth), col, sh, stripe, windows, prop, wingProps, jets, sweep, hump, open, wheels, flame
function aircraft(g, x, y, s, rot, t, o = {}) {
  const L = o.L || 170, F = o.F || 44, sw = o.sweep || 0, T = p => xf(p, mat(x, y, rot, s * (o.flip ? -1 : 1), s)), body = o.col || '#e9e6de', sh = o.sh || '#b4b2aa', C = { sw: 6 * s, L: LIGHT, line: P.ink, lw: Math.max(1, 2.2 * s) };
  if (o.flame) { const fl = 0.8 + 0.2 * Math.sin(t * 40); fillPts(g, T(catmull([[-L * 0.96, -14], [-L * (1.3 + 0.5 * o.flame * fl), -6], [-L * 0.96, 4]], true, 5)), css('#ffb04a', 0.9)); fillPts(g, T(catmull([[-L * 0.96, -10], [-L * (1.12 + 0.25 * o.flame * fl), -6], [-L * 0.96, 0]], true, 5)), css('#fff2b0')); }
  cels(g, T([[-L * 0.9, -8], [-L * (1.02 + 0.12 * sw), -F * 1.55], [-L * (0.84 + 0.12 * sw), -F * 1.5], [-L * 0.68, -12]]), Object.assign({ base: o.tail || body, sh, seed: 2 }, C));
  if (o.hump) cels(g, T(ring(L * 0.5, -F * 0.42, L * 0.24, F * 0.34, 18)), Object.assign({ base: body, sh, seed: 11 }, C));
  if (o.open) { cels(g, T(ring(L * 0.08, -F * 0.62, 12, 13, 12)), { base: '#f0caa8', sh: '#d6a482', sw: 2 * s, L: LIGHT, line: P.ink, lw: 1.6 * s, seed: 12 }); fillPts(g, T(ring(L * 0.07, -F * 0.74, 13, 8, 10)), css('#5a3a26')); }
  const spine = catmull([[-L, -8], [-L * 0.45, -14], [L * 0.3, -14], [L * 0.82, -6], [L * 0.97, 2]], false, 6);
  cels(g, T(rib(spine, 1, 0, 1, u => lerp(F * 0.24, F, Math.sin(Math.PI * Math.min(1, u * 1.25)) * 0.9 + 0.1))), Object.assign({ base: body, sh, seed: 3, after: gg => {
    if (o.stripe) fillPts(gg, T(rectP(-L, -10, L, -4)), css(o.stripe));
    if (o.windows) for (let i = 0; i < o.windows; i++) { const wx = lerp(-L * 0.6, L * 0.52, i / Math.max(1, o.windows - 1)); fillPts(gg, T(rectP(wx - L * 0.014, -25, wx + L * 0.014, -16)), css('#3f5f86')); }
    if (!o.open) fillPts(gg, T([[L * 0.62, -F * 0.46], [L * 0.8, -F * 0.3], [L * 0.74, -F * 0.2], [L * 0.6, -F * 0.24]]), css('#8fc0de')); } }, C));
  cels(g, T(catmull([[-L * 0.98, -12], [-L * 0.7, -16], [-L * 0.68, -8], [-L * 0.98, -5]], true, 4)), Object.assign({ base: mixv(body, '#000000', 0.18), sh, seed: 4 }, C));
  if (o.wingProps) { cels(g, T(capsule([-L * 0.02, F * 0.12], [L * 0.3, F * 0.12], F * 0.4, F * 0.3)), Object.assign({ base: mixv(body, '#000000', 0.1), sh, seed: 8 }, C)); blur(g, T, L * 0.33, F * 0.12, F * 0.95, t, s); }
  cels(g, T(catmull([[-L * (0.2 + 0.3 * sw), F * 0.3], [L * 0.08, -2], [L * 0.34, 8], [L * (0.1 - 0.1 * sw), F * 0.52], [-L * (0.2 + 0.36 * sw), F * 0.5]], true, 5)), Object.assign({ base: mixv(body, '#000000', 0.16), sh, seed: 5 }, C));
  for (let i = 0; i < (o.jets || 0); i++) { const cx = L * 0.14 - i * L * 0.24, cy = F * 0.7; cels(g, T(ring(cx, cy, L * 0.1, F * 0.2, 16)), Object.assign({ base: '#c9ccd2', sh: '#8a8d94', seed: 9 + i }, C)); fillPts(g, T(ring(cx + L * 0.085, cy, L * 0.018, F * 0.15, 10)), css('#2e3036')); }
  if (o.prop) blur(g, T, L * 0.99, 0, F * 1.05, t, s);
  if (o.wheels) for (const [px, r] of [[L * 0.12, F * 0.26], [-L * 0.86, F * 0.14]]) { ink(g, T([[px, F * 0.3], [px + 2, F * 0.82]]), 4 * s, { col: css('#3a3a3a'), t0: 0, t1: 0, min: 0.8 }); cels(g, T(ring(px + 2, F * 0.9, r, r, 12)), { base: '#3a3632', lw: 1.6 * s, line: P.ink, L: LIGHT, seed: 7 }); }
}
function quad(g, x, y, s, t, o = {}) {
  const T = p => xf(p, mat(x, y, 0.06 * Math.sin(t * 2.3) + (o.tilt || 0), s)), col = o.col || '#f4f4f0';
  if (o.box) { for (const k of [-1, 1]) ink(g, T([[k * 26, 20], [k * 22, 70]]), 2 * s, { col: css('#3a3a3a'), t0: 0, t1: 0, min: 0.9 }); cels(g, T(rectP(-38, 68, 38, 124)), { base: '#f4f4f0', sh: '#c9c9c4', sw: 5 * s, L: LIGHT, line: P.ink, lw: 2 * s, seed: 4 }); fillPts(g, T(rectP(-6, 80, 6, 112)), css('#d9523c')); fillPts(g, T(rectP(-16, 90, 16, 102)), css('#d9523c')); }
  for (const [ax, ay, far] of [[-96, -30, 1], [96, -30, 1], [-120, -8, 0], [120, -8, 0]]) { ink(g, T([[0, -4], [ax, ay + 12]]), (far ? 6 : 8) * s, { col: css(far ? '#8a8d94' : '#5a5d64'), t0: 0, t1: 0, min: 0.9 }); fillPts(g, T(rectP(ax - 6, ay - 2, ax + 6, ay + 14)), css('#3a3d46'));
    const pr = Math.floor(t * 14 + ax) % 2; g.fillStyle = css('#3a3d46', far ? 0.25 : 0.38); const c = T([[ax, ay - 4]])[0]; g.beginPath(); g.ellipse(c[0], c[1], (pr ? 62 : 54) * s, 7 * s, 0, 0, TAU); g.fill(); }
  cels(g, T(catmull([[-52, -18], [52, -18], [60, 4], [40, 22], [-40, 22], [-60, 4]], true, 5)), { base: col, sh: '#c2c2be', sw: 6 * s, L: LIGHT, line: P.ink, lw: 2.2 * s, seed: 2 });
  fillPts(g, T(ring(34, 6, 9, 9, 10)), css('#2e3036')); fillPts(g, T(ring(34, 6, 4, 4, 8)), css('#7fc4e8')); fillPts(g, T(ring(-44, -4, 4, 4, 8)), css(Math.floor(t * 2) % 2 ? '#7fd96a' : '#3f7a34'));
  if (!o.box) for (const k of [-1, 1]) ink(g, T([[k * 30, 20], [k * 44, 44]]), 3 * s, { col: css('#5a5d64'), t0: 0, t1: 0, min: 0.9 });
}
function marsCopter(g, x, y, s, t, spin) {
  const T = p => xf(p, mat(x, y, 0.03 * Math.sin(t * 2) * spin, s));
  for (const [a, b] of [[[-16, 0], [-70, 86]], [[16, 0], [70, 86]], [[-10, 0], [-34, 90]], [[10, 0], [34, 90]]]) ink(g, T([a, b]), 2.4 * s, { col: css('#2e3036'), t0: 0, t1: 0.1, min: 0.7 });
  ink(g, T([[0, -20], [0, -100]]), 4 * s, { col: css('#5a5d64'), t0: 0, t1: 0, min: 0.9 });
  for (const [yy, ph] of [[-64, 0], [-82, 1.6]]) { const w = spin ? 150 * Math.abs(Math.cos(t * 26 + ph)) + 12 : 150; g.fillStyle = css('#2e3036', spin ? 0.5 : 0.95); const c = T([[0, yy]])[0]; g.beginPath(); g.ellipse(c[0], c[1], w * s, 4.5 * s, 0, 0, TAU); g.fill(); if (spin) { g.fillStyle = css('#2e3036', 0.14); g.beginPath(); g.ellipse(c[0], c[1], 150 * s, 6 * s, 0, 0, TAU); g.fill(); } }
  cels(g, T(rectP(-30, -106, 30, -98)), { base: '#3f5f86', sh: '#2c4464', sw: 2 * s, L: LIGHT, line: P.ink, lw: 1.6 * s, seed: 3 });
  cels(g, T(rough(rectP(-22, -24, 22, 14), 1, 3, 8)), { base: '#e9c46a', sh: '#b8962a', sw: 5 * s, L: LIGHT, line: P.ink, lw: 2 * s, seed: 2 });
}
function crowdRow(g, r, x0, x1, y, s, cols) { for (let x = x0; x < x1; x += 20 * s) { const c = cols[Math.floor(r() * cols.length)], yy = y + r() * 6 * s; fillPts(g, rectP(x - 7 * s, yy - 30 * s, x + 7 * s, yy), css(c)); fillPts(g, ring(x, yy - 37 * s, 6.5 * s, 6.5 * s, 8), css('#e6b890')); if (r() < 0.3) fillPts(g, rectP(x - 7 * s, yy - 50 * s, x + 7 * s, yy - 43 * s), css('#2e2a2a')); } }
function houses(g, r, x0, x1, y, o = {}) { for (let x = x0; x < x1; x += 70 + r() * 50) { const h = (o.h || 80) + r() * (o.dh || 70), w = 60 + r() * 40; paintRegion(g, [[x, y], [x, y - h], [x + w, y - h], [x + w, y]], r() < 0.5 ? '#d9cdb0' : '#c9b79a', r, { size: 10, dens: 2, a: 0.3 }); fillPts(g, [[x - 6, y - h], [x + w / 2, y - h - 30 - r() * 20], [x + w + 6, y - h]], css(o.roof || (r() < 0.5 ? '#a04c40' : '#6a7a8a'))); } }
function simplePlate(seed, sky, ground, o = {}) {
  const r = RNG(seed);
  return makePlate(-80, -60, 2240, 1200, 1.25, g => {
    g.save(); g.translate(-80, -60); paintSky(g, 2240, o.skyH || 1100, sky, r, { n: 1500, var: 6 }); g.restore();
    if (o.stars) for (let i = 0; i < 260; i++) fillPts(g, ring(-80 + r() * 2240, -60 + r() * 700, 0.8 + r() * 2.2), css('#f6f1dc', 0.3 + 0.7 * r()));
    if (o.clouds) { cumulus(g, 420, 250, 520, 110, o.clouds, r, { n: 6, front: 0 }); cumulus(g, 1620, 200, 440, 90, o.clouds, r, { n: 5 }); }
    if (o.back) o.back(g, r);
    const gy = o.gy || 820, top = o.top || (x => gy + 12 * Math.sin(x / 280 + seed)), pts = [[-80, 1140]]; for (let x = -80; x <= 2160; x += 20) pts.push([x, top(x)]); pts.push([2160, 1140]);
    paintRegion(g, pts, ground[1], r, { size: 16, dens: 2.2, stretch: 2.6, a: 0.3, colAt: (x, y, rr) => jit(stopsAt([[gy - 100, ground[0]], [gy + 140, ground[1]], [1140, ground[2]]], y), rr, 10) });
    if (o.grass) blades(g, -80, 2160, top, 700, r, o.grass, 16, { depth: 280, a: 0.7 });
    if (o.front) o.front(g, r);
    paperOver(g, 2240, 1200, 0.3);
  });
}
const FAIR = { sh: '#98a9c2', mid: '#dde1e4', lit: '#fbf3e4', hi: '#ffffff', base: '#8c9db6' }, GRASS = ['#5e7f3a', '#7a9a48', '#93ad58', '#4c6a30'], DAY = [[0, '#5f96c8'], [420, '#a6c8dc'], [760, '#e9e4c8']];
