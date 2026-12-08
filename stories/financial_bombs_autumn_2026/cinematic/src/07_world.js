// ---------- the world: the price of the index as a mountain path, the fog that hides what has not happened yet, and a meadow for the basket ----------
// World units are pixels at zoom 1. The path's height is the index: PK pixels for each 1% below the 6 October record (a drawing of the
// figures in research.md, smooth between them; the days in between are not data).
const PK = 45, Y0 = 420, DEEP = '#3b3641', FOGC = '#d9dde0';
const PKEY = [[-1700, -17], [-900, -15], [0, -12.5], [500, -8.5], [900, -5], [1200, -2], [1420, -0.3], [1500, 0], [1650, -0.1], [1900, -0.4], [2150, -0.5], [2330, -1.7], [2600, -1.3], [2900, -1.1], [3080, -2.2],
  [3350, -1.6], [3650, -1.3], [3840, -3.1], [4100, -2.7], [4350, -2.6], [4480, -3.2], [4560, -3.3], [4760, -7.4], [5050, -7.0], [5350, -6.8], [5540, -8.9], [5800, -8.7], [5950, -9.0], [6300, -11.6],
  [6420, -11.3], [6700, -9.9], [6950, -9.2], [7130, -10.1], [7350, -8.9], [7500, -8.4], [7680, -9.0], [7900, -7.0], [8100, -5.3], [8280, -6.6], [8450, -6.7], [8800, -6.7], [10400, -6.7]];
const PX = PKEY.map(k => k[0]), PYV = PKEY.map(k => Y0 - k[1] * PK);
const PM = PX.map((x, i) => i === 0 || i === PX.length - 1 || x === 1500 || x === 6300 ? 0 : (PYV[i + 1] - PYV[i - 1]) / (PX[i + 1] - PX[i - 1]));
function pathY0(x) {
  let i = 0; while (i < PX.length - 2 && x > PX[i + 1]) i++;
  const h = PX[i + 1] - PX[i], u = clamp((x - PX[i]) / h), u2 = u * u, u3 = u2 * u;
  return (2 * u3 - 3 * u2 + 1) * PYV[i] + (u3 - 2 * u2 + u) * h * PM[i] + (-2 * u3 + 3 * u2) * PYV[i + 1] + (u3 - u2) * h * PM[i + 1];
}
const pathY = x => pathY0(x) + 5 * n1(x / 70, 3) + 2.5 * n1(x / 19, 4);
const X_TOP = 1500, X_LOW = 6300, X_NOW = 8450;
// the shocks, in order: where each bomb lands on the path, the word on it, and the moment it lands (in the line that names it, never in a shot's first two seconds)
const EV = [['rates', 2150, 'RATES', 0, 0.55], ['oil', 2900, 'OIL', 0, 0.3], ['tech', 3650, 'TECH', 0, 0.33], ['vote', 4350, 'VOTE', 0, 0.3], ['nvidia', 5350, 'NVIDIA', 0, 0.4], ['bank', 6950, 'BANK', 0, 0.25], ['jobs', 7500, 'JOBS', 0, 0.3], ['dec4', 8100, 'NVIDIA', 0, 0.2]]
  .map(([id, x, lab, k, f]) => ({ id, x, lab, land: Math.max(sd(id, k, f), ST(id) + 2.2) }));
const EVT = {}; for (const e of EV) EVT[e.id] = e;
// the fog's edge: always just beyond the newest shock, rolling back when it lands
const FOGK = (() => {
  const K = [[0, EV[0].x + 200]], roll = (t, x, d = 2.7) => { K.push([t, K[K.length - 1][1]], [t + d, x]); };
  roll(EVT.rates.land + 0.5, EVT.oil.x + 200); roll(EVT.oil.land + 0.5, EVT.tech.x + 200); roll(EVT.tech.land + 0.5, EVT.vote.x + 200);
  roll(EVT.vote.land + 0.5, 4590, 2.0); roll(sd('vote', 1, 0.3), EVT.nvidia.x + 200, 2.6); roll(EVT.nvidia.land + 0.5, 6000);
  roll(sd('low', 0, 0.2), EVT.bank.x + 200, 3.0); roll(EVT.bank.land + 0.5, EVT.jobs.x + 200); roll(EVT.jobs.land + 0.5, EVT.dec4.x + 200); roll(EVT.dec4.land + 0.5, 8900);
  return K;
})();
const fogX = t => kf(t, FOGK);

let _TER = null, _SKY = null, _FOG = null, _MEADOW = null;
const AUT = [['#7a3b1e', '#a9562a', '#cf7a34', '#e9a653'], ['#6b5a1e', '#93802c', '#b9a43e', '#dccb66'], ['#4f5a2c', '#6c7a38', '#8c9a4a', '#b3bd6a'], ['#7b2f24', '#a8442c', '#c9623a', '#e08a54']];
function SKY() {
  return _SKY || (_SKY = makePlate(-120, -60, 2160, 1200, 1, g => {
    const r = RNG(21); g.translate(-120, -60);
    paintSky(g, 2160, 1200, [[0, '#7797b4'], [380, '#a9c1cc'], [760, '#e6dcc4'], [1200, '#f1e3c9']], r, { n: 3400 });
    g.translate(120, 60);
    const pal = { sh: '#b7b9c6', mid: '#dcdcd8', lit: '#f4efe2', hi: '#fffaf0', base: '#a6adc0' };
    cumulus(g, 420, 250, 520, 190, pal, r, { n: 6 }); cumulus(g, 1480, 170, 380, 130, pal, r, { n: 5 }); cumulus(g, 1010, 420, 250, 80, pal, r, { n: 4 }); cumulus(g, 1880, 470, 320, 100, pal, r, { n: 5 });
    stratus(g, 700, 640, 900, 46, '#c7c4cc', '#f6e9d0', r); stratus(g, 1500, 700, 700, 36, '#cdc8cc', '#f6e9d0', r);
    paperOver(g, 0, 0, 0.3);
  }));
}
function TERRAIN() {
  return _TER || (_TER = makePlate(-1500, 60, 11700, 1560, 1, g => {
    const r = RNG(31), x0 = -1500, x1 = 10200;
    const range = (yf, col, hz, seed) => { const p = []; for (let x = x0; x <= x1; x += 24) p.push([x, yf(x)]); p.push([x1, 1620], [x0, 1620]);
      paintRegion(g, p, mixv(col, '#c9d3d6', hz), RNG(seed), { size: 70, dens: 0.5, max: 5000, a: 0.3, var: 12, stretch: 3, ang: 0.5, angVar: 1.2 }); };
    range(x => 650 + 150 * n1(x / 1500, 21) + 70 * n1(x / 420, 22) + 24 * n1(x / 110, 23), '#7f93a6', 0.45, 51);
    hazeBand(g, x0, x1, 860, 120, '#e9e2d0', 0.2, r);
    range(x => 900 + 130 * n1(x / 900, 31) + 60 * n1(x / 230, 32) + 16 * n1(x / 60, 33), '#7c8672', 0.3, 52);
    hazeBand(g, x0, x1, 1080, 110, '#e9e2d0', 0.16, r);
    // the mountain whose ridge is the price path
    const poly = []; for (let x = x0; x <= x1; x += 10) poly.push([x, pathY(x)]); poly.push([x1, 1620], [x0, 1620]);
    const rock = ['#86735c', '#7a6a5a', '#93806a', '#6f6258'];
    paintRegion(g, poly, '#7d6c58', r, { size: 54, dens: 1.5, max: 34000, a: 0.42, stretch: 2.6, angVar: 0.5, dry: 0.25, colAt: (x, y, rr) => jit(mixv(rock[Math.floor(rr() * 4)], DEEP, clamp((y - pathY0(x) - 60) / 620)), rr, 12) });
    g.save(); path(g, poly); g.clip();
    const gr = g.createLinearGradient(0, 1150, 0, 1620); gr.addColorStop(0, css(DEEP, 0)); gr.addColorStop(1, css(DEEP, 1)); g.fillStyle = gr; g.fillRect(x0, 1150, x1 - x0, 480);
    // turf: a band of autumn grass along the ridge, uneven underneath
    const turf = []; for (let x = x0; x <= x1; x += 10) turf.push([x, pathY(x) - 4]); for (let x = x1; x >= x0; x -= 10) turf.push([x, pathY(x) + 44 + 20 * n1(x / 90, 8) + 10 * n1(x / 23, 9)]);
    const grass = ['#b9a04f', '#a8913f', '#c4ac5a', '#96843a', '#b8823c', '#8f8a42'];
    paintRegion(g, turf, '#a8934a', r, { size: 26, dens: 1.6, max: 26000, a: 0.6, stretch: 2, angVar: 0.7, cols: grass, var: 16 });
    for (let i = 0; i < 520; i++) { const x = lerp(x0, x1, r()), d = 70 + r() * 480, a = Math.atan2(pathY0(x + 40) - pathY0(x - 40), 80); bristle(g, x, pathY0(x) + d, 80 + r() * 220, 5 + r() * 9, a * 0.7 + (r() - 0.5) * 0.1, r() < 0.5 ? '#5d5148' : '#a3907a', 0.22, r, 4); }
    g.restore();
    // the worn footpath, rocks, grass tufts and a few autumn trees
    for (let x = x0; x < x1;) { const len = 160 + r() * 420, p = []; for (let u = 0; u <= len; u += 12) p.push([x + u, pathY(x + u) + 8]); ink(g, p, 9 + r() * 3, { col: '#e3d2a4', a: 0.75, t0: 0.12, t1: 0.12, min: 0.3, seed: x | 0 }); x += len + 18 + r() * 50; }
    for (let i = 0; i < 70; i++) { const x = lerp(x0, x1, r()), rx = 9 + r() * 18, y = pathY(x) + 4 + r() * 14; cels(g, rough(ring(x, y - rx * 0.4, rx, rx * (0.5 + 0.25 * r()), 12), rx * 0.1, i, 5), { base: '#93908b', sh: '#63616a', sw: rx * 0.3, L: LIGHT, line: '#3a302c', lw: 1.5, seed: i, la: 0.8 }); }
    const keep = [X_TOP, X_LOW, X_NOW].concat(EV.map(e => e.x - 20), EV.map(e => e.x - 210));
    [-1150, -640, -200, 250, 640, 1010, 1790, 2500, 3180, 3950, 5010, 5760, 6600, 7120, 7730, 9200, 9700].forEach((x, i) => {
      if (keep.some(k => Math.abs(k - x) < 90)) x += 120;
      tree(g, x, pathY(x) + 6, 120 + 100 * hash(i, 61), 12 + 7 * hash(i, 62), AUT[i % 4], r, { lean: (hash(i, 63) - 0.5) * 0.2, lumps: 6 + (i % 3), limbs: 4 });
    });
    blades(g, x0, x1, x => pathY(x) - 1, 2600, r, ['#b9a04f', '#c9b15e', '#8f8a42', '#b8823c', '#d6c070'], 22, { depth: 12 });
    paperOver(g, 0, 0, 0.3);
  }));
}
function FOG() {
  return _FOG || (_FOG = makePlate(0, -1300, 1500, 3300, 1, g => {
    const r = RNG(41), pal = { sh: '#b4bac8', mid: '#cfd5db', lit: '#e9ecea', hi: '#f8f7f1', base: '#aab2c2' };
    paintRegion(g, rectP(560, -1300, 1500, 2000), FOGC, r, { size: 90, dens: 0.9, max: 2600, a: 0.3, cols: ['#cfd5db', '#e3e6e5', '#c6cdd6'], stretch: 3.2 });
    for (let y = -1280; y < 2000; y += 135 + r() * 50) { const w = 520 + r() * 260, x = 300 + 110 * n1(y / 420, 5) + (r() - 0.5) * 50; cumulus(g, x + w * 0.42, y, w, w * 0.5, pal, r, { n: 5, extra: 2, front: 2 }); }
    paperOver(g, 0, 0, 0.22);
  }));
}
function fogDraw(g, t, fx, dark = 0) {
  const pl = FOG(), ox = fx - 300 + 9 * Math.sin(t * 0.32);
  g.fillStyle = FOGC; g.fillRect(ox + 1480, -6000, 14000, 12000); g.fillRect(ox + 600, 1990, 2000, 6000);
  g.drawImage(pl.c, ox, pl.oy);
  if (dark > 0) { const k = g.createLinearGradient(ox + 150, 0, ox + 900, 0); k.addColorStop(0, css('#5d6680', 0)); k.addColorStop(1, css('#5d6680', 0.5 * dark)); g.save(); g.globalCompositeOperation = 'multiply'; g.fillStyle = k; g.fillRect(ox + 150, -6000, 14000, 12000); g.restore(); }
}
// a cairn at the summit, and wooden signposts along the way
function cairnP(g, x, y, s) { [[0, 0, 34, 15], [-4, -22, 27, 13], [5, -42, 21, 11], [-2, -59, 15, 9], [2, -73, 9, 7]].forEach(([dx, dy, rx, ry], i) => cels(g, rough(ring(x + dx * s, y + (dy - 8) * s, rx * s, ry * s, 14), 1.4 * s, i + 3, 6), { base: i % 2 ? '#a5a29c' : '#8f8c88', sh: '#63616a', sw: 5 * s, L: LIGHT, line: P.ink, lw: Math.max(1, 2 * s), seed: i })); }
function signP(g, x, y, s, text) {
  const wood = { base: '#b98a58', sh: '#86603a', L: LIGHT, line: P.ink, lw: Math.max(1, 2.2 * s) };
  cels(g, rough(rectP(x - 5 * s, y - 128 * s, x + 5 * s, y + 6 * s), 0.8 * s, 4, 10), Object.assign({ sw: 3 * s, seed: 4 }, wood));
  const w = (text.length * 19 + 26) * s; cels(g, rough(rectP(x - w / 2, y - 136 * s, x + w / 2, y - 92 * s), 1.1 * s, 6, 10), Object.assign({ sw: 4 * s, seed: 6 }, wood, { base: '#d9b384' }));
  txt(g, text, x, y - 113 * s, 28 * s, '#2a1610', 1, { weight: 700 });
}
// bombs: each falls in its line, lands with a little squash and dust, and stays where it fell
function bombs(g, t, ps) {
  const tt = on2(t);
  for (const ev of EV) {
    const tl = ev.land; if (tt < tl - 0.8) continue;
    const R = 76 * ps, bx = ev.x - 20, gy = pathY(bx) + 8, fall = E.in2(seg(tt, tl - 0.8, tl)), yb = gy - 1400 * (1 - fall);
    const sq = kf(tt, [[tl, 0], [tl + 0.09, 1, E.out3], [tl + 0.3, -0.3], [tl + 0.5, 0.12], [tl + 0.72, 0]]);
    fillPts(g, ring(bx, gy + 3, R * (0.45 + 0.5 * fall), R * 0.13, 18), css('#2a2230', 0.28 * fall));
    if (tt >= tl) {
      for (const k of [-1, 1]) for (let i = 0; i < 2; i++) ink(g, [[bx + k * R * (0.7 + i * 0.5), gy + 6 + i * 3], [bx + k * R * (1.0 + i * 0.5), gy + 10 - i * 8], [bx + k * R * (1.25 + i * 0.5), gy + 7 + i * 2]], 3 * ps, { col: '#4a3c34', a: 0.7, seed: i + k });
      const u = seg(tt, tl, tl + 1.0); if (u < 1) for (let i = 0; i < 8; i++) { const k = i % 2 ? 1 : -1, h1 = hash(i, 71), rr = R * (0.16 + 0.26 * u + 0.1 * h1); fillPts(g, scallop(bx + k * R * (0.7 + E.out3(u) * (0.5 + 0.9 * h1)), gy - 4 - E.out2(u) * R * 0.5 * h1, rr, i, 6, 0.8), css('#eadfc6', 0.75 * (1 - u))); }
    }
    bombP(g, bx, yb, R, { sq, label: ev.lab, t: tt });
  }
}
// the whole landscape seen by a camera at (cx, cy) with zoom z. o.ps scales props and people up in wide shots; o.actors draws them; o.dark storms the fog.
function world(g, t, cx, cy, z, o = {}) {
  const ps = o.ps ?? 1;
  g.save(); g.translate(-cx * 0.008, 0); plateDraw(g, SKY()); g.restore();
  g.save(); cam(g, cx, cy, z);
  plateDraw(g, TERRAIN()); g.fillStyle = DEEP; g.fillRect(-1500, 1612, 11700, 7000);
  cairnP(g, X_TOP - 90 * ps, pathY(X_TOP - 90 * ps) + 6, 1.1 * ps); signP(g, X_TOP + 115 * ps, pathY(X_TOP + 115 * ps) + 4, ps, '6 OCT');
  signP(g, X_LOW + 40 * ps, pathY(X_LOW + 40 * ps) + 4, ps, '20 NOV'); signP(g, X_NOW + 70 * ps, pathY(X_NOW + 70 * ps) + 4, ps, '4 DEC');
  if (o.actors) o.actors(g);
  bombs(g, t, ps);
  fogDraw(g, t, o.fog ?? fogX(t), o.dark ?? 0);
  if (o.over) o.over(g);
  g.restore();
}
const MS = 0.56;      // Mara's size in the world: about 200 px tall at zoom 1
// Mara walking the path. X(tt) is where she is; she looks up as a bomb falls (o.land), flinches when it lands, then goes on.
function hiker(g, t, X, o = {}) {
  const tt = on2(t), ps = o.ps ?? 1, s = MS * ps, x = X(tt), v = (X(tt + 0.04) - X(tt - 0.04)) / 0.08, mv = clamp(Math.abs(v) / (60 * ps)), land = o.land ?? -99;
  const up = seg(tt, land - 0.75, land - 0.5) * (1 - seg(tt, land + 0.05, land + 0.15)), fl = seg(tt, land, land + 0.08) * (1 - seg(tt, land + 0.45, land + 0.9)), wor = seg(tt, land, land + 0.2) * (1 - seg(tt, land + 2.2, land + 3.4));
  return mara(g, x, pathY(x) + 5 - fl * 12 * s, s, Object.assign({ walk: x / (26 * ps), move: mv, basket: true, t: tt, wind: windAt(t), flip: v < -8, look: [0.7 + 0.2 * up, -0.9 * up + 0.3 * wor], brow: up * 0.8 + fl * 0.6, mouth: fl > 0.3 ? 0.7 : 0, worry: wor * 0.9,
    smile: 0.4 - 0.8 * wor, blink: blinkAt(tt, 2), lean: mv * 0.035 + fl * -0.05 }, o.pose));
}
// world point -> screen point for a camera
const toScreen = (p, cx, cy, z) => [W / 2 + (p[0] - cx) * z, H / 2 + (p[1] - cy) * z];
// a dashed chalk line and a measuring arrow, drawn in screen space
function dashed(g, a, b, col, w = 4, a0 = 1) { const d = Math.hypot(b[0] - a[0], b[1] - a[1]), n = Math.max(1, Math.round(d / 34)); for (let i = 0; i < n; i++) { const u0 = i / n, u1 = (i + 0.58) / n; ink(g, [[lerp(a[0], b[0], u0), lerp(a[1], b[1], u0)], [lerp(a[0], b[0], (u0 + u1) / 2), lerp(a[1], b[1], (u0 + u1) / 2)], [lerp(a[0], b[0], u1), lerp(a[1], b[1], u1)]], w, { col, a: a0, t0: 0.2, t1: 0.2, min: 0.5, seed: i }); } }
function arrowV(g, x, y0, y1, col, k = 1, w = 7) { // from y0 to y0 + (y1 - y0) * k, head at the moving end
  if (k <= 0) return; const ye = lerp(y0, y1, k), dir = Math.sign(y1 - y0) || 1;
  ink(g, [[x, y0], [x + 1, (y0 + ye) / 2], [x, ye]], w, { col, t0: 0.05, t1: 0.05, min: 0.8, seed: 3 });
  ink(g, [[x - 17, ye - dir * 22], [x - 7, ye - dir * 8], [x, ye]], w, { col, t0: 0.2, t1: 0.05, min: 0.6, seed: 4 }); ink(g, [[x + 17, ye - dir * 22], [x + 7, ye - dir * 8], [x, ye]], w, { col, t0: 0.2, t1: 0.05, min: 0.6, seed: 5 });
}
// the meadow: where Mara starts, and where the baskets sit. Painted larger than the frame so the camera can push in.
function MEADOW() {
  return _MEADOW || (_MEADOW = makePlate(-160, -90, 2240, 1260, 1.3, g => {
    const r = RNG(61); g.translate(-160, -90);
    paintSky(g, 2240, 1260, [[0, '#7b9bb8'], [420, '#b1c8cf'], [760, '#ecdfc6'], [1260, '#f1e3c9']], r, { n: 3200 }); g.translate(160, 90);
    const pal = { sh: '#b7b9c6', mid: '#dcdcd8', lit: '#f4efe2', hi: '#fffaf0', base: '#a6adc0' };
    cumulus(g, 300, 210, 420, 150, pal, r, { n: 6 }); cumulus(g, 1560, 300, 300, 100, pal, r, { n: 4 });
    // the mountain far off, with its path
    const mt = [[-160, 640], [120, 560], [380, 430], [520, 330], [600, 300], [690, 330], [800, 380], [900, 372], [1010, 440], [1150, 500], [1260, 492], [1420, 560], [1700, 600], [2080, 650], [2080, 800], [-160, 800]];
    paintRegion(g, rough(catmull(mt, true, 4), 5, 4, 14), '#8ea1b2', r, { size: 50, dens: 0.8, a: 0.3, cols: ['#8ea1b2', '#9db0bd', '#7f93a6'], ang: 0.9, angVar: 1 });
    hazeBand(g, -160, 2080, 640, 90, '#efe6d2', 0.3, r);
    const hill = (yf, base, cols, seed) => { const p = []; for (let x = -160; x <= 2080; x += 20) p.push([x, yf(x)]); p.push([2080, 1180], [-160, 1180]); paintRegion(g, p, base, RNG(seed), { size: 44, dens: 1.3, max: 6000, a: 0.4, cols, var: 14, stretch: 2.6, angVar: 0.5 }); };
    hill(x => 668 + 26 * n1(x / 420, 3) + 9 * n1(x / 90, 4), '#a39a5c', ['#a39a5c', '#b3a866', '#8f8c52', '#b08a4a'], 5);
    [[150, 672, 60, 1], [1030, 668, 46, 3], [1760, 660, 70, 0]].forEach(([x, y, h, i]) => tree(g, x, y, h, 6, AUT[i], r, { lumps: 5, limbs: 3, haze: '#e6dcc4', hazeAmt: 0.25 }));
    hill(x => 742 + 22 * n1(x / 520, 7) + 6 * n1(x / 70, 8), '#b0994a', ['#b9a04f', '#a8913f', '#c4ac5a', '#96843a', '#b8823c'], 6);
    blades(g, -160, 2080, x => 760 + 20 * n1(x / 520, 7), 520, r, ['#b9a04f', '#c9b15e', '#8f8a42'], 16, { depth: 60, a: 0.7 });
    blades(g, -160, 2080, x => 900, 900, r, ['#b9a04f', '#c9b15e', '#8f8a42', '#b8823c', '#d6c070'], 34, { depth: 240 });
    paperOver(g, 0, 0, 0.3);
  }));
}
function meadow(g, cx, cy, z) { g.save(); cam(g, cx, cy, z); plateDraw(g, MEADOW()); g.restore(); }
function groundShadow(g, x, y, rx, ry, a = 0.25) { fillPts(g, ring(x, y, rx, ry, 20), css('#3a2c22', a)); }
