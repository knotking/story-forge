// ---------- props, chalk and painted places. Everything is inked like a cel; places are painted once into plates. ----------
// (slab, chalk, chalkText, sparks and the blackboard follow stories/einstein_inventions; glow, layer and LINE follow stories/mahabharata.)
const EI = { wood: '#8f6c4a', woodSh: '#614831', woodLt: '#b8946c', brass: '#c9a24c', brassSh: '#94702c', brassLt: '#ecd28a', iron: '#565a60', ironSh: '#383b40', white: '#efe9dc', whiteSh: '#c2bdb2', chalk: '#f1eee2' };
const CY = '#f3dc8a', CR = '#f0a090', CB = '#a9d0e6', CG = '#b4dba0';           // chalk colours: yellow (light), red, blue, green
const rectP = rectP_;
const FLOOR = 860, RAILY = 690;
const LINE = id => B.narration.find(n => Math.abs(n.t - CUE[id]) < 0.03) || { t: CUE[id], d: 4 };
const LN = (id, k = 1) => LINE(id + '-s' + k);                       // { t, d } of a scene's k-th line
const at = (id, k, f) => { const l = LN(id, k); return l.t + l.d * f; };   // the moment a fraction f of the way through that line
function slab(g, x0, y0, x1, y1, base, sh, o = {}) { cels(g, rough(rectP(x0, y0, x1, y1), o.rough ?? 1.3, o.seed ?? 5, 10), Object.assign({ base, sh, sw: o.sw ?? 7, L: LIGHT, line: P.ink, lw: o.lw ?? 2.6, seed: o.seed ?? 5 }, o)); }
function glow(g, x, y, R, col, a) { if (a <= 0) return; const gr = g.createRadialGradient(x, y, 0, x, y, R); gr.addColorStop(0, css(col, a)); gr.addColorStop(0.35, css(col, a * 0.45)); gr.addColorStop(1, css(col, 0)); g.fillStyle = gr; g.fillRect(x - R, y - R, 2 * R, 2 * R); }
// draw a group at one opacity (the ink helpers set their own alpha, so a group has to be drawn aside and laid in whole)
let LAY = null;
function layer(g, a, fn) { if (a <= 0) return null; if (a >= 1) return fn(g); if (!LAY) LAY = mk(W * SC, H * SC); const c = LAY.getContext('2d'); c.setTransform(1, 0, 0, 1, 0, 0); c.clearRect(0, 0, LAY.width, LAY.height); c.globalAlpha = 1; c.setTransform(g.getTransform());
  const out = fn(c); g.save(); g.setTransform(1, 0, 0, 1, 0, 0); g.globalAlpha = a; g.drawImage(LAY, 0, 0); g.restore(); return out; }
// little sparks: a few short tapered strokes that change on twos
function sparks(g, x, y, R, t, n, col, seed, a = 1) {
  if (a <= 0) return; const k = Math.floor(t * 12);
  for (let i = 0; i < n; i++) { const an = hash(i + k * 13, seed) * TAU, r0 = R * (0.25 + 0.3 * hash(i, seed + k)), r1 = R * (0.7 + 0.5 * hash(i + 7, seed + k)); ink(g, [[x + Math.cos(an) * r0, y + Math.sin(an) * r0], [x + Math.cos(an + 0.2) * (r0 + r1) / 2, y + Math.sin(an + 0.2) * (r0 + r1) / 2], [x + Math.cos(an) * r1, y + Math.sin(an) * r1]], R * 0.09, { col, a, seed: i, t0: 0.4, t1: 0.5 }); }
}
// chalk: a dusty stroke that can be drawn on (prog 0..1), and chalk lettering revealed left to right
function chalk(g, pts, w, prog = 1, col = EI.chalk, seed = 5, a = 0.92) {
  if (prog <= 0 || a <= 0) return; const d = pts.length < 8 ? densify(pts, false, 7) : pts, n = Math.max(2, Math.round(d.length * clamp(prog)));
  ink(g, d.slice(0, n), w, { col, seed, t0: 0.04, t1: 0.04, min: 0.6, jit: 0.5, jl: 9, a });
}
function chalkText(g, text, x, y, size, prog, col = EI.chalk, a = 0.92, align = 'left') {
  if (prog <= 0 || a <= 0) return 0; g.save(); g.font = `italic ${size}px Georgia, "Times New Roman", serif`; g.textAlign = 'left';
  const wd = g.measureText(text).width, x0 = align === 'center' ? x - wd / 2 : x; g.beginPath(); g.rect(x0 - 10, y - size * 1.1, (wd + 20) * clamp(prog), size * 1.6); g.clip();
  g.fillStyle = css(col, a); g.fillText(text, x0, y); g.restore(); return wd;
}
const circ = (x, y, r, n = 36) => ring(x, y, r, r, n).concat([[x + r, y]]);
function arrow(g, a, b, w, col, al = 1, prog = 1) {
  if (prog <= 0 || al <= 0) return; const e = [lerp(a[0], b[0], prog), lerp(a[1], b[1], prog)], an = Math.atan2(b[1] - a[1], b[0] - a[0]);
  ink(g, densify([a, e], false, 12), w, { col, a: al, t0: 0.02, t1: 0.02, min: 0.85, seed: 3 });
  g.save(); g.globalAlpha = al; fillPts(g, [pol(e, an, w * 2.8), pol(e, an + 2.25, w * 2.3), pol(e, an - 2.25, w * 2.3)], col); g.restore();
}
// a rounded dark plate behind words that sit on a painting
function plaque(g, x, y, w, h, a, col = '#1a1210') { if (a <= 0) return; const r = 14; g.save(); g.globalAlpha = a; g.fillStyle = css(col); g.beginPath(); g.moveTo(x + r, y); g.arcTo(x + w, y, x + w, y + h, r); g.arcTo(x + w, y + h, x, y + h, r); g.arcTo(x, y + h, x, y, r); g.arcTo(x, y, x + w, y, r); g.closePath(); g.fill(); g.restore(); }
function tagText(g, text, x, y, size, a, o = {}) { if (a <= 0) return; g.save(); g.font = `${o.weight ?? 600} ${size}px Georgia, "Times New Roman", serif`; const w = g.measureText(text).width; g.restore();
  plaque(g, x - w / 2 - 22, y - size * 1.05, w + 44, size * 1.55, 0.62 * a, o.bg || '#141a2c'); caption(g, text, { x, y, size, weight: o.weight ?? 600, a, col: o.col || '#fff3d6', maxW: 1800 }); }

// ---------- things ----------
function ball(g, x, y, r, rot, o = {}) {
  cels(g, ring(x, y, r, r, 24), { base: o.col || '#d9523c', sh: o.sh || '#a8382a', sw: r * 0.3, rim: o.rim || '#f6a08a', rw: r * 0.12, L: LIGHT, line: P.ink, lw: Math.max(1.3, r * 0.1), seed: 4,
    after: gg => { if (o.stripe !== false) seam(gg, catmull([pol([x, y], rot, r), pol([x, y], rot + 1.2, r * 0.3), pol([x, y], rot + Math.PI, r)], false, 5), r * 0.24, o.stripe || '#fff6e2', 5, 0.9); } });
}
// Mira's torch: a stubby blue torch pointing along ang; returns the lens point
function torch(g, x, y, s, ang) {
  const T = p => xf(p, mat(x, y, ang, s));
  cels(g, T(rectP(-30, -9, 14, 9)), { base: '#3d6a9a', sh: '#274a70', sw: 4 * s, L: LIGHT, line: P.ink, lw: 2 * s, seed: 2 });
  cels(g, T([[14, -10], [30, -16], [30, 16], [14, 10]]), { base: '#c9cfd6', sh: '#8f979f', sw: 3 * s, L: LIGHT, line: P.ink, lw: 2 * s, seed: 3 });
  return T([[32, 0]])[0];
}
// a beam of light: a soft wedge with a bright core
function beam(g, a, b, w0, w1, al, col = '#fff1b0') {
  if (al <= 0) return; const an = Math.atan2(b[1] - a[1], b[0] - a[0]), nx = -Math.sin(an), ny = Math.cos(an);
  for (const [k, aa] of [[1, 0.22], [0.55, 0.3], [0.2, 0.55]]) { g.fillStyle = css(k < 0.3 ? '#fffbe6' : col, al * aa); g.beginPath(); g.moveTo(a[0] + nx * w0 * k, a[1] + ny * w0 * k); g.lineTo(b[0] + nx * w1 * k, b[1] + ny * w1 * k); g.lineTo(b[0] - nx * w1 * k, b[1] - ny * w1 * k); g.lineTo(a[0] - nx * w0 * k, a[1] - ny * w0 * k); g.closePath(); g.fill(); }
}
// one carriage: x = its left end at rail height y. kind: 'lead' (nose to the right), 'pano' (one long window, for Mira), 'plain'. inside(g, w) draws the passengers.
function carriage(g, x, y, s, roll, kind, inside) {
  const T = p => xf(p, mat(x, y, 0, s)), Lc = 760, red = '#c8473c', redSh = '#96322c', cream = '#f1e2c0';
  for (const wx of [120, 210, 550, 640]) {
    cels(g, T(ring(wx, -26, 26, 26, 20)), { base: '#4a4440', sh: '#2c2826', sw: 5 * s, L: LIGHT, line: P.ink, lw: 2.2 * s, seed: wx });
    for (let k = 0; k < 3; k++) seam(g, T([pol([wx, -26], roll + k * TAU / 6, 20), pol([wx, -26], roll + k * TAU / 6 + Math.PI, 20)]), 3 * s, '#8a8480', k, 0.9);
    fillPts(g, T(ring(wx, -26, 6, 6, 10)), css('#b0aaa4'));
  }
  cels(g, T(rectP(50, -50, 710, -34)), { base: '#3a3632', sh: '#221f1d', sw: 3 * s, L: LIGHT, line: P.ink, lw: 2 * s, seed: 7 });
  const body = kind === 'lead' ? catmull([[0, -300], [600, -300], [700, -262], [748, -150], [760, -44], [0, -44]], true, 5) : rough(rectP(0, -300, Lc, -44), 1.2, 3, 14);
  const wins = kind === 'pano' ? [[70, -278, 690, -108]] : kind === 'lead' ? [[70, -268, 200, -150], [250, -268, 380, -150], [430, -268, 560, -150]] : [0, 1, 2, 3].map(i => [62 + i * 172, -268, 62 + i * 172 + 126, -150]);
  cels(g, T(body), { base: red, sh: redSh, sw: 12 * s, L: LIGHT, line: P.ink, lw: 3 * s, seed: 4, after: gg => {
    fillPts(gg, T(rectP(-10, -286, Lc + 10, kind === 'pano' ? -98 : -138)), css(cream)); fillPts(gg, T(rectP(-10, -74, Lc + 10, -64)), css('#f3d27a'));
    for (let i = 0; i < 6; i++) seam(gg, T([[30 + i * 128, -60 + (i % 2) * 3], [90 + i * 128, -58]]), 1.6 * s, css(redSh), 20 + i, 0.6);      // a little wear
  } });
  cels(g, T(rough(rectP(-8, -318, kind === 'lead' ? 610 : Lc + 8, -298), 1, 5, 14)), { base: '#8d9196', sh: '#5f6368', sw: 5 * s, L: LIGHT, line: P.ink, lw: 2.4 * s, seed: 6 });
  if (kind === 'lead') {
    cels(g, T([[610, -272], [660, -268], [722, -176], [610, -176]]), { base: '#bfe0ea', sh: '#8fb8c6', sw: 6 * s, L: LIGHT, line: P.ink, lw: 2.2 * s, seed: 8 });
    cels(g, T(ring(742, -104, 11, 13, 12)), { base: '#fff1b0', sh: '#e3c877', sw: 2, L: LIGHT, line: P.ink, lw: 1.8 * s, seed: 9 });
  }
  let out = null;
  for (const [i, w] of wins.entries()) {
    const q = T(rectP(w[0], w[1], w[2], w[3])), W_ = { x0: q[0][0], y0: q[0][1], x1: q[2][0], y1: q[2][1], floor: y - 64 * s, s };
    g.save(); path(g, q); g.clip(); g.fillStyle = css('#f6ecd2'); g.fill();
    fillPts(g, T(rectP(w[0], w[3] - 26, w[2], w[3])), css('#8f3f4a', 0.85));                         // seat backs seen through the glass
    if (kind === 'pano' && inside) inside(g, W_);
    g.fillStyle = css('#cfe8ef', 0.16); path(g, q); g.fill();
    seam(g, T([[w[0] + 14, w[3] - 10], [w[0] + 54, w[1] + 8]]), 5 * s, '#ffffff', 30 + i, 0.3);
    g.restore();
    inkLoop(g, q, 2.6 * s, { col: P.ink, seed: 40 + i });
    if (kind === 'pano') out = W_;
  }
  return out;
}
// the little train: three carriages, nose to the right. xFront = the nose at rail height y. Returns Mira's window.
function train(g, xFront, y, s, inside) {
  const roll = xFront / (26 * s), L = 772 * s; let w = null;
  carriage(g, xFront - 3 * L + 12 * s, y, s, roll, 'plain');
  w = carriage(g, xFront - 2 * L + 12 * s, y, s, roll, 'pano', inside);
  carriage(g, xFront - L + 12 * s, y, s, roll, 'lead');
  for (const k of [1, 2]) cels(g, xf(rectP(-14, -150, 4, -120), mat(xFront - k * L + 12 * s, y, 0, s)), { base: '#3a3632', lw: 1.6 * s, line: P.ink, L: LIGHT, seed: k });
  return w;
}
function clockDial(g, x, y, R, ang, o = {}) {
  cels(g, ring(x, y, R, R, 40), { base: o.rim || EI.brass, sh: EI.brassSh, sw: R * 0.08, rim: EI.brassLt, rw: R * 0.04, L: LIGHT, line: P.ink, lw: Math.max(1.4, R * 0.035), seed: 2 });
  cels(g, ring(x, y, R * 0.84, R * 0.84, 36), { base: '#fbf4e2', sh: '#d9cfb6', sw: R * 0.1, L: LIGHT, line: P.ink, lw: Math.max(1.2, R * 0.025), seed: 3 });
  for (let k = 0; k < 12; k++) seam(g, [pol([x, y], k * TAU / 12, R * (k % 3 ? 0.7 : 0.62)), pol([x, y], k * TAU / 12, R * 0.78)], Math.max(1.2, R * (k % 3 ? 0.03 : 0.05)), P.ink, k);
  ink(g, [[x, y], pol([x, y], (o.hour ?? -0.9), R * 0.4)], Math.max(1.6, R * 0.07), { col: P.ink, t0: 0, t1: 0.3, min: 0.7 });
  ink(g, [pol([x, y], ang - Math.PI / 2 + Math.PI, R * 0.12), pol([x, y], ang - Math.PI / 2, R * 0.7)], Math.max(1.4, R * 0.045), { col: o.hand || '#b5433a', t0: 0, t1: 0.3, min: 0.7 });
  fillPts(g, ring(x, y, R * 0.06, R * 0.06, 10), css(P.ink));
}
// a little alarm clock to carry: two bells, two feet
function alarmClock(g, x, y, R, ang, o = {}) {
  for (const k of [-1, 1]) { cels(g, ring(x + k * R * 0.6, y - R * 0.92, R * 0.34, R * 0.26, 12), { base: o.col || '#c8473c', sh: '#8f2f28', sw: 2, L: LIGHT, line: P.ink, lw: 1.6, seed: 5 + k }); ink(g, [[x + k * R * 0.5, y + R * 0.8], [x + k * R * 0.75, y + R * 1.1]], R * 0.16, { col: P.ink, t0: 0, t1: 0.2, min: 0.7 }); }
  clockDial(g, x, y, R, ang, { rim: o.col || '#c8473c' });
}
// the garden trampoline, seen a little from above. sag = how far the middle of the sheet dips. mid(g, pos) draws what is on the sheet.
function trampoline(g, cx, cy, rx, ry, sag, mid, o = {}) {
  const dep = q => sag * Math.exp(-Math.pow(q / (o.wide ?? 0.42), 2)), pos = (q, th) => [cx + q * rx * Math.cos(th), cy + q * ry * Math.sin(th) + dep(q)];
  const leg = th => { const p = [cx + (rx + 6) * Math.cos(th), cy + (ry + 4) * Math.sin(th)]; cels(g, rectP(p[0] - 7, p[1], p[0] + 7, cy + ry + 92), { base: '#8d9196', sh: '#5f6368', sw: 3, L: LIGHT, line: P.ink, lw: 2, seed: 3 }); };
  for (const th of [-0.5, -2.64]) leg(th);
  const rimP = []; for (let i = 0; i <= 64; i++) rimP.push([cx + (rx + 4) * Math.cos(i / 64 * TAU), cy + (ry + 3) * Math.sin(i / 64 * TAU)]);
  ink(g, rimP, 30, { col: '#22304a', t0: 0, t1: 0, min: 1, jit: 0.05 }); ink(g, rimP, 23, { col: '#4f74b0', t0: 0, t1: 0, min: 1, jit: 0.08, seed: 2 });
  const mat_ = []; for (let i = 0; i < 64; i++) mat_.push(pos(1, i / 64 * TAU));
  fillPts(g, mat_, css('#2f3a52'));
  g.save(); path(g, mat_); g.clip();
  for (let k = 1; k <= 6; k++) { const q = k / 6.5, c = []; for (let i = 0; i <= 48; i++) c.push(pos(q, i / 48 * TAU)); ink(g, c, 2.6, { col: '#8fa0c6', a: 0.75, t0: 0, t1: 0, min: 0.8, seed: k }); }
  for (let k = 0; k < 16; k++) { const c = []; for (let i = 0; i <= 14; i++) c.push(pos(0.04 + 0.96 * i / 14, k / 16 * TAU + 0.1)); ink(g, c, 2.2, { col: '#8fa0c6', a: 0.6, t0: 0.05, t1: 0, min: 0.7, seed: 20 + k }); }
  if (sag > 4) { const d = pos(0, 0); glow(g, d[0], d[1], rx * 0.5, '#0c1220', Math.min(0.55, sag / 130)); }
  g.restore();
  if (mid) mid(g, pos, dep);
  const fr = []; for (let i = 0; i <= 32; i++) fr.push([cx + (rx + 4) * Math.cos(i / 32 * Math.PI), cy + (ry + 3) * Math.sin(i / 32 * Math.PI)]);
  if (o.front !== false) { ink(g, fr, 30, { col: '#22304a', t0: 0.03, t1: 0.03, min: 0.9, jit: 0.05 }); ink(g, fr, 23, { col: '#5f86c6', t0: 0.03, t1: 0.03, min: 0.9, jit: 0.08, seed: 2 }); ink(g, offsetPts(fr, 0, -6), 4, { col: '#a9c4ec', a: 0.7, t0: 0.2, t1: 0.2, seed: 4 }); }
  for (const th of [0.5, 2.64]) leg(th);
  return pos;
}
// a telescope on a tripod, looking up along ang
function telescope(g, x, y, s, ang) {
  for (const k of [-1, 0.2, 1]) ink(g, [[x, y - 150 * s], [x + k * 60 * s, y]], 7 * s, { col: css(EI.woodSh), t0: 0, t1: 0.1, min: 0.8, seed: 3 + k });
  const T = p => xf(p, mat(x, y - 156 * s, ang, s));
  cels(g, T(rectP(-70, -15, 90, 15)), { base: EI.brass, sh: EI.brassSh, sw: 5 * s, rim: EI.brassLt, rw: 2 * s, L: { lx: 0.4, ly: -0.9 }, line: P.inkCool, lw: 2.2 * s, seed: 4 });
  cels(g, T(rectP(90, -19, 112, 19)), { base: EI.brassSh, sh: '#5f4a1c', sw: 3 * s, L: { lx: 0.4, ly: -0.9 }, line: P.inkCool, lw: 2 * s, seed: 5 });
  cels(g, T(rectP(-88, -8, -70, 8)), { base: '#3a3632', lw: 1.8 * s, line: P.inkCool, L: LIGHT, seed: 6 });
}

// ---------- painted places ----------
const SKYDAY = [[0, '#6fa3cf'], [320, '#a9cbe0'], [640, '#e9e2c8'], [840, '#f3e6c6']], CLOUD = { sh: '#98a9c2', mid: '#dde1e4', lit: '#fbf3e4', hi: '#ffffff', base: '#8c9db6' };
const GREENS = ['#26401f', '#3f5f2e', '#62843f', '#9bb866'];
function daySky(g, r) {
  g.save(); g.translate(-100, -60); paintSky(g, 2120, 900, SKYDAY, r, { n: 1400, var: 6 }); g.restore();
  cumulus(g, 420, 250, 620, 150, CLOUD, r, { n: 7, front: 0 }); cumulus(g, 1420, 170, 420, 90, CLOUD, r, { n: 5 }); cumulus(g, 1840, 400, 300, 70, CLOUD, r, { n: 4 }); cumulus(g, 900, 430, 260, 50, CLOUD, r, { n: 4, front: 0 });
}
let _SKY = null, _STRIP = null, _BOARD = null, _COUNTRY = null, _INT = null, _GARDEN = null;
function skyPlate() { if (!_SKY) { const r = RNG(5); _SKY = makePlate(-100, -60, 2120, 900, 1.0, g => { daySky(g, r); paperOver(g, 2120, 900, 0.3); }); } return _SKY; }
// the land going by: one long strip that repeats every STRIPW, with nothing but hills, hedges and trees on it (the sky stays still behind)
const STRIPW = 3600;
function stripPlate() {
  if (_STRIP) return _STRIP; const r = RNG(8), w = STRIPW, k = TAU / w;
  const farY = x => 560 - 46 * Math.sin(k * x * 3 + 1) - 18 * Math.sin(k * x * 7 + 2), nearY = x => 668 - 34 * Math.sin(k * x * 2 + 2) - 12 * Math.sin(k * x * 5);
  _STRIP = makePlate(0, 380, w, 640, 1.0, g => {
    const far = [[0, 1020]]; for (let x = 0; x <= w; x += 20) far.push([x, farY(x)]); far.push([w, 1020]);
    paintRegion(g, far, '#93a7bb', r, { size: 16, dens: 1.6, stretch: 3, a: 0.3, cols: ['#93a7bb', '#a5b6c6', '#8899ad'], max: 5000 });
    const near = [[0, 1020]]; for (let x = 0; x <= w; x += 16) near.push([x, nearY(x)]); near.push([w, 1020]);
    paintRegion(g, near, '#86a35e', r, { size: 20, dens: 1.6, stretch: 2.6, a: 0.3, max: 6000, colAt: (x, y, rr) => jit(stopsAt([[640, '#a3bb6c'], [800, '#86a35e'], [1000, '#6f8f4a']], y), rr, 12) });
    for (let i = 0; i < 13; i++) { const x = 160 + i * 265 + r() * 120, h = 110 + r() * 110; tree(g, x, nearY(x) + 14 + r() * 60, h, 9 + h * 0.04, GREENS, r, { crownR: h * 0.42, lumps: 6, roots: false }); }
    for (let i = 0; i < 5; i++) { const x = 380 + i * 700 + r() * 200, y = nearY(x) + 60 + r() * 40; paintRegion(g, rectP(x, y - 44, x + 76, y), '#e9dcc0', r, { size: 10, dens: 2, a: 0.3 }); fillPts(g, [[x - 8, y - 42], [x + 38, y - 78], [x + 84, y - 42]], css(i % 2 ? '#b0584a' : '#8f4a40')); fillPts(g, rectP(x + 30, y - 26, x + 46, y), css('#6a4a3a')); }
    paperOver(g, w, 640, 0.3);
  });
  return _STRIP;
}
function stripDraw(g, off, dy = 0) { const pl = stripPlate(), o = ((off % STRIPW) + STRIPW) % STRIPW; g.save(); g.translate(-o, dy); plateDraw(g, pl); g.translate(STRIPW, 0); plateDraw(g, pl); g.restore(); }
// the field beside the railway, with the track across it: back (everything behind the train) and near (the tree and grass in front of it)
function countryPlates() {
  if (_COUNTRY) return _COUNTRY; const r = RNG(21);
  const back = makePlate(-100, -60, 2120, 1200, 1.2, g => {
    daySky(g, r);
    const far = [[-100, 900]]; for (let x = -100; x <= 2020; x += 20) far.push([x, 560 - 50 * Math.max(0, Math.sin(x / 330 + 2)) * (0.6 + 0.4 * fbm(x / 140, 2, 5, 2))]); far.push([2020, 900]);
    paintRegion(g, far, '#93a7bb', r, { size: 14, dens: 2, stretch: 3, a: 0.3, cols: ['#93a7bb', '#a5b6c6', '#8899ad'] }); hazeBand(g, -100, 2020, 610, 40, '#e8e2d2', 0.25, r);
    const midY = x => 640 - 26 * Math.sin(x / 260 + 0.6), mid = [[-100, 900]]; for (let x = -100; x <= 2020; x += 16) mid.push([x, midY(x)]); mid.push([2020, 900]);
    paintRegion(g, mid, '#8aa860', r, { size: 16, dens: 2, stretch: 2.6, a: 0.3, cols: ['#8aa860', '#9ab86a', '#7a9a52'] });
    for (let i = 0; i < 7; i++) { const x = 60 + i * 300 + r() * 120, h = 80 + r() * 60; tree(g, x, midY(x) + 12, h, 9, GREENS, r, { crownR: h * 0.45, lumps: 6, roots: false }); }
    paintRegion(g, rectP(-100, RAILY - 8, 2020, RAILY + 34), '#a89a86', r, { size: 10, dens: 2.4, a: 0.35, cols: ['#a89a86', '#8f8272', '#bdb09c'] });
    for (let x = -90; x < 2020; x += 34 + r() * 6) fillPts(g, rectP(x, RAILY - 2, x + 14, RAILY + 8), css('#5a4636', 0.9));
    seam(g, [[-100, RAILY - 3], [960, RAILY - 4], [2020, RAILY - 3]], 5, '#4a4440', 3, 0.95);
    const fld = [[-100, 1140], [-100, RAILY + 30], [2020, RAILY + 30], [2020, 1140]];
    paintRegion(g, fld, '#8fa85a', r, { size: 22, dens: 2, stretch: 3, a: 0.32, colAt: (x, y, rr) => jit(stopsAt([[720, '#b9c46e'], [860, '#93ad58'], [1100, '#6b8946']], y), rr, 14) });
    for (let i = 0; i < 16; i++) { const x = -60 + i * 140 + r() * 30, y = RAILY + 78 + r() * 8; slab(g, x, y - 56 - r() * 10, x + 12, y, '#a8875f', '#6f5638', { sw: 3, lw: 1.8, seed: i, rough: 0.8 }); }
    for (const yy of [RAILY + 36, RAILY + 54]) seam(g, [[-100, yy], [960, yy + 3], [2020, yy]], 1.8, '#5a4636', yy, 0.7);
    blades(g, -100, 2020, x => 800, 700, r, ['#5e7f3a', '#7a9a48', '#93ad58', '#c9c46e'], 20, { depth: 300, a: 0.7 });
    for (let i = 0; i < 60; i++) { const x = -80 + r() * 2080, y = 800 + r() * 300; g.fillStyle = css(r() < 0.5 ? '#f3e6a0' : '#f6f1e2', 0.9); g.beginPath(); g.arc(x, y, 2.5 + r() * 2.5, 0, TAU); g.fill(); }
    paperOver(g, 2120, 1200, 0.3);
  });
  const near = makePlate(1360, 280, 720, 860, 1.2, g => {
    tree(g, 1800, 1016, 560, 44, GREENS, r, { crownR: 220, lumps: 9, line: P.ink });
    blades(g, 1380, 2060, x => 1010, 140, r, ['#4c6a30', '#5e7f3a', '#7a9a48'], 34, { depth: 70 });
    paperOver(g, 720, 860, 0.3);
  });
  return (_COUNTRY = { back, near });
}
// inside the carriage, side on: three big windows cut right through the plate, so the land can go by behind them
const WINS = [[150, 215, 460, 345], [730, 215, 460, 345], [1310, 215, 460, 345]];
function interiorPlate() {
  if (_INT) return _INT; const r = RNG(31);
  return (_INT = makePlate(-80, -60, 2080, 1200, 1.2, g => {
    paintRegion(g, rectP(-80, -60, 2000, FLOOR), '#ead9b2', r, { size: 52, dens: 1.2, a: 0.22, cols: ['#ead9b2', '#f1e3c0', '#dcc89c'], ang: 1.3, angVar: 1.4, stretch: 2.6 });
    for (let i = 0; i < 40; i++) dab(g, -80 + r() * 2080, -60 + r() * 150, 260 + r() * 320, 50 + r() * 70, (r() - 0.5) * 0.2, '#8a7050', 0.07, r);
    paintRegion(g, rectP(-80, 620, 2000, FLOOR), '#6f9488', r, { size: 40, dens: 1.3, a: 0.25, cols: ['#6f9488', '#7fa498', '#5f8478'], ang: 1.57, angVar: 0.2, stretch: 3 });
    seam(g, [[-80, 620], [960, 622], [2000, 620]], 3, '#3a4a44', 3, 0.8);
    for (let x = -40; x < 2000; x += 210) seam(g, [[x, 630], [x + 2, FLOOR - 8]], 1.6, '#4a6058', x, 0.5);
    paintRegion(g, rectP(-80, FLOOR, 2000, 1140), '#8a6a50', r, { size: 44, dens: 1.5, a: 0.3, cols: ['#8a6a50', '#9a7a5c', '#755840'], stretch: 4.5, angVar: 0.08 });
    for (let i = 1; i < 5; i++) seam(g, [[-80, FLOOR + i * i * 14], [900, FLOOR + i * i * 14 + 2], [2000, FLOOR + i * i * 14]], 1.6, '#4a3626', 50 + i, 0.45);
    paintRegion(g, rectP(-80, FLOOR - 22, 2000, FLOOR), '#4a6058', r, { size: 30, dens: 1, a: 0.2 });
    for (const [x, y, w, h] of WINS) {
      g.save(); g.globalCompositeOperation = 'destination-out'; g.fillStyle = '#000'; g.fillRect(x, y, w, h); g.restore();
      const fr = '#b08a5c', sh = '#7a5c38', k = 18, bar = (a, b, c, d, sd) => slab(g, a, b, c, d, fr, sh, { sw: 4, lw: 2.2, seed: sd, rough: 0.9 });
      bar(x - k, y - k, x + w + k, y, 3); bar(x - k, y, x, y + h, 4); bar(x + w, y, x + w + k, y + h, 5); bar(x - k - 12, y + h, x + w + k + 12, y + h + 22, 6);
    }
    slab(g, -80, 132, 2000, 148, EI.brass, EI.brassSh, { sw: 4, seed: 9 }); for (let x = 60; x < 2000; x += 290) slab(g, x, 148, x + 10, 186, EI.brassSh, EI.brassSh, { sw: 0, lw: 1.8, seed: x });
    slab(g, 660, 84, 790, 132, '#7c5a3c', '#523a26', { sw: 6, seed: 12 }); slab(g, 1210, 70, 1290, 132, '#3d5570', '#27384c', { sw: 6, seed: 13 }); slab(g, 1300, 96, 1420, 132, '#b5564a', '#843a32', { sw: 6, seed: 14 });     // luggage on the rack
    for (const sx of [-1, 1]) {        // a seat at each end of the frame
      const X = v => sx < 0 ? v : 1920 - v, sl = (a, b, c, d, col, shc, sd) => slab(g, Math.min(X(a), X(c)), b, Math.max(X(a), X(c)), d, col, shc, { sw: 7, seed: sd });
      sl(-40, 440, 50, 740, '#8f3f4a', '#642a34', 20); sl(-40, 700, 250, 748, '#a04c58', '#642a34', 21); sl(-20, 748, 230, FLOOR, '#7c5a3c', '#523a26', 22); sl(-40, 410, 64, 446, '#f1e2c0', '#c9b894', 23);
    }
    paperOver(g, 2080, 1200, 0.3);
  }));
}
function windowsBehind(g, off) { for (const [x, y, w, h] of WINS) { g.save(); g.beginPath(); g.rect(x - 2, y - 2, w + 4, h + 4); g.clip(); plateDraw(g, skyPlate()); stripDraw(g, off, -210); g.restore(); } }
// the blackboard: one board on a plastered wall, wiped many times. Every chalk drawing of the film is made on it.
const BD = { x0: 120, y0: 120, x1: 1800, y1: 800 };
function boardPlate() {
  if (_BOARD) return _BOARD; const r = RNG(99);
  return (_BOARD = makePlate(-80, -60, 2080, 1200, 1.2, g => {
    paintRegion(g, rectP(-80, -60, 2000, 1140), '#cdbb98', r, { size: 54, dens: 1.1, a: 0.22, cols: ['#cdbb98', '#d8c8a6', '#bfab86'], ang: 1.3, angVar: 1.4 });
    paintRegion(g, rectP(-80, FLOOR + 10, 2000, 1140), '#6f5540', r, { size: 44, dens: 1.4, a: 0.3, cols: ['#6f5540', '#80644c', '#5c4434'], stretch: 4.5, angVar: 0.08 });
    paintRegion(g, rough(rectP(BD.x0, BD.y0, BD.x1, BD.y1), 2, 5, 30), '#2f4a40', r, { size: 60, dens: 1.5, a: 0.2, cols: ['#2f4a40', '#375448', '#28403a'], stretch: 3, angVar: 0.5 });
    for (let i = 0; i < 110; i++) bristle(g, 160 + r() * 1600, 160 + r() * 620, 80 + r() * 260, 14 + r() * 30, (r() - 0.5) * 0.5, '#d9e2da', 0.04 + 0.04 * r(), r, 6);      // old chalk, wiped
    for (const [a, b, c, d] of [[BD.x0 - 20, BD.y0 - 20, BD.x1 + 20, BD.y0], [BD.x0 - 20, BD.y1, BD.x1 + 20, BD.y1 + 22], [BD.x0 - 20, BD.y0 - 20, BD.x0, BD.y1 + 22], [BD.x1, BD.y0 - 20, BD.x1 + 20, BD.y1 + 22]]) slab(g, a, b, c, d, EI.wood, EI.woodSh, { sw: 6, seed: a + b });
    slab(g, BD.x0 - 20, BD.y1 + 22, BD.x1 + 20, BD.y1 + 40, EI.woodLt, EI.woodSh, { sw: 4, seed: 7 });
    for (let i = 0; i < 5; i++) slab(g, 300 + i * 330 + r() * 100, BD.y1 + 12, 340 + i * 330 + r() * 100, BD.y1 + 22, i % 2 ? '#f3dc8a' : '#f1eee2', '#c9c6ba', { sw: 2, lw: 1.2, seed: 20 + i, rough: 0.4 });
    paperOver(g, 2080, 1200, 0.3);
  }));
}
// a hill under a big sky, in any light. pal: { sky, far, hill: [top, mid, low], grass: [...], tree: [4], bark: [3], stars, cloud }
const hillY = x => 850 - 70 * Math.exp(-Math.pow((x - 700) / 620, 2)) + 0.00002 * Math.pow(x - 960, 2);
function hillPlate(seed, pal) {
  const r = RNG(seed);
  return makePlate(-60, -460, 2040, 1640, 1.2, g => {
    g.save(); g.translate(-60, -460); paintSky(g, 2040, 1400, pal.sky, r, { n: 2200, var: 7 }); g.restore();
    if (pal.milky) for (let i = 0; i < 520; i++) { const u = r(); dab(g, lerp(-200, 2100, u) + gauss(r) * 120, lerp(700, -420, u) + gauss(r) * 110, 40 + r() * 120, 10 + r() * 26, -0.5, jit('#8fa2d6', r, 20), 0.05 + 0.06 * r(), r); }
    for (let i = 0; i < (pal.stars || 0); i++) { const x = -60 + r() * 2040, y = -460 + Math.pow(r(), 1.2) * 1250, s = r() < 0.06 ? 3.2 + r() * 2 : 0.8 + r() * 1.6; g.fillStyle = css(r() < 0.3 ? '#ffe9c4' : '#f4f6ff', 0.5 + 0.5 * r()); g.beginPath(); g.ellipse(x, y, s, s * (0.8 + 0.3 * r()), r() * 3, 0, TAU); g.fill(); }
    if (pal.cloud) { stratus(g, 600, 560, 1300, 46, pal.cloud[0], pal.cloud[1], r); stratus(g, 1500, 430, 900, 36, pal.cloud[0], pal.cloud[1], r); }
    const far = [[-60, 1180]]; for (let x = -60; x <= 1980; x += 20) far.push([x, 800 - 30 * Math.max(0, Math.sin(x / 300 + 1)) * (0.6 + 0.4 * fbm(x / 140, 2, 5, 2))]); far.push([1980, 1180]);
    paintRegion(g, far, pal.far, r, { size: 14, dens: 2, stretch: 3, a: 0.3, cols: [pal.far, mixv(pal.far, '#ffffff', 0.08), mixv(pal.far, '#000000', 0.1)] });
    const hill = [[-60, 1180]]; for (let x = -60; x <= 1980; x += 16) hill.push([x, hillY(x)]); hill.push([1980, 1180]);
    paintRegion(g, hill, pal.hill[1], r, { size: 16, dens: 2.2, stretch: 2.4, a: 0.3, colAt: (x, y, rr) => jit(stopsAt([[780, pal.hill[0]], [940, pal.hill[1]], [1100, pal.hill[2]]], y), rr, 10) });
    blades(g, -60, 1980, hillY, 800, r, pal.grass, 18, { depth: 240, a: 0.7 });
    tree(g, pal.treeX ?? 1500, hillY(pal.treeX ?? 1500) + 8, 330, 28, pal.tree, r, { crownR: 140, lumps: 8, bark: pal.bark[0], barkDk: pal.bark[1], barkLt: pal.bark[2] });
    paperOver(g, 2040, 1640, 0.3);
  });
}
const NIGHTPAL = { sky: [[0, '#0f1a38'], [500, '#1c2f5a'], [1000, '#35508a'], [1300, '#6a7fae'], [1400, '#9a9cc0']], milky: true, stars: 700, far: '#2c3f6a', hill: ['#2c4a52', '#1f3340', '#16262f'], grass: ['#2c4a52', '#3a5a5c', '#1f3340'],
  tree: ['#101f2a', '#1a2f3a', '#24424c', '#3a5f68'], bark: ['#22262e', '#12141a', '#3a4450'] };
const NIGHTCOL = { old: { coat: '#5a5a72', coatSh: '#3a3a52', trousers: '#3a3c50', trSh: '#26283a', skin: '#c9b0a8', skinSh: '#9a8088', hair: '#dfe2ee', hairSh: '#9aa0bc', shirt: '#c9cce0', tie: '#5a5a72' },
  mira: { coat: '#a8924e', coatSh: '#7a6a3a', trousers: '#2f5a66', trSh: '#20424c', shoe: '#8f3a3a', skin: '#b08a78', skinSh: '#8a6658', hair: '#1a1418', hairSh: '#0c080c' },
  teen: { coat: '#3a4466', coatSh: '#28304c', trousers: '#3a3c50', trSh: '#26283a', skin: '#c9b0a8', skinSh: '#9a8088', hair: '#221a1e', hairSh: '#120c10', shirt: '#c9cce0', tie: '#6a3a44' } };
const NIGHT = { lx: 0.5, ly: -0.85 };
// Mira's garden: a lawn, a wobbly fence, trees over it, the corner of the house
function gardenPlate() {
  if (_GARDEN) return _GARDEN; const r = RNG(61);
  return (_GARDEN = makePlate(-100, -60, 2120, 1200, 1.2, g => {
    daySky(g, r);
    for (let i = 0; i < 6; i++) { const x = 120 + i * 360 + r() * 100; crown(g, x, 380 + r() * 50, 230, 130, GREENS, r, { lumps: 8, haze: '#cfe0e0', hazeAmt: 0.18 }); }
    for (let x = -100; x < 2020;) { const w = 62 + r() * 22, top = 470 + r() * 26 + 14 * Math.sin(x / 200); slab(g, x, top, x + w - 5, 690, jit('#c49a6c', r, 22), '#8a6a44', { sw: 6, lw: 2, seed: x | 0, rough: 1.6 }); x += w; }
    seam(g, [[-100, 540], [960, 544], [2020, 540]], 5, '#7a5c38', 3, 0.7);
    const lawn = [[-100, 1140], [-100, 676], [2020, 676], [2020, 1140]];
    paintRegion(g, lawn, '#7fa352', r, { size: 22, dens: 2.2, stretch: 3, a: 0.32, colAt: (x, y, rr) => jit(stopsAt([[676, '#a5c070'], [820, '#82a654'], [1100, '#5f8540']], y), rr, 14) });
    blades(g, -100, 2020, x => 690, 900, r, ['#5e7f3a', '#7a9a48', '#93ad58', '#4c6a30'], 18, { depth: 420, a: 0.7 });
    for (let i = 0; i < 70; i++) { const x = -80 + r() * 2080, y = 700 + r() * 400; g.fillStyle = css(['#f6f1e2', '#f3d27a', '#e6a0a8'][i % 3], 0.9); g.beginPath(); g.arc(x, y, 2.5 + r() * 3, 0, TAU); g.fill(); }
    slab(g, -100, 60, 170, 700, '#e9d6b4', '#bfa884', { sw: 14, seed: 4 }); slab(g, -60, 300, 110, 520, '#9fc4d6', '#6f97ac', { sw: 8, seed: 5 }); for (const [a, b, c, d] of [[-64, 404, 114, 414], [20, 300, 30, 520]]) slab(g, a, b, c, d, '#f3ecdc', '#c9c2b0', { sw: 2, lw: 1.6, seed: a + b });
    fillPts(g, [[-100, 20], [210, 90], [210, 60], [-100, -20]], css('#9a5a48'));
    paperOver(g, 2120, 1200, 0.3);
  }));
}
