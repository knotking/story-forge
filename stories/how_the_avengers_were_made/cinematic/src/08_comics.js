// ---------- pieces for "How the Avengers Were Made". The heroes are never drawn: only plain black shapes, and covers as blocks of colour. ----------
const LINE = id => B.narration.find(n => Math.abs(n.t - CUE[id]) < 0.03) || { t: CUE[id], d: 4 };
const walk = (t, rate = 2.2) => ({ stride: Math.sin(t * rate * Math.PI), bob: -4 * Math.abs(Math.sin(t * rate * Math.PI)) });
function glow(g, x, y, R, col, a) { if (a <= 0) return; const gr = g.createRadialGradient(x, y, 0, x, y, R); gr.addColorStop(0, css(col, a)); gr.addColorStop(0.35, css(col, a * 0.45)); gr.addColorStop(1, css(col, 0)); g.fillStyle = gr; g.fillRect(x - R, y - R, 2 * R, 2 * R); }
function sketch(g, pts, w, prog, col = '#3a3632') { if (prog <= 0) return; const d = densify(pts, false, 8), n = Math.max(2, Math.floor(d.length * clamp(prog))); ink(g, d.slice(0, n), w, { col: css(col), a: 0.9, t0: 0.05, t1: 0.1, min: 0.5, seed: Math.round(pts[0][0]) }); }
// a plain figure shape. kind: man, armor, thunder, giant, tiny, wings, archer, runner, caster
function silo(g, x, y, s, kind = 'man', col = '#22202a', a = 1) {
  if (a <= 0) return; const k = kind === 'tiny' ? 0.3 : kind === 'giant' ? 1.08 : kind === 'wings' ? 0.82 : 1, T = p => xf(p, mat(x, y, kind === 'runner' ? 0.22 : 0, s * k)), c = css(col, a), F = p => fillPts(g, T(p), c);
  const wide = kind === 'giant' ? 1.6 : kind === 'armor' ? 1.3 : 1;
  if (kind === 'thunder') F([[-38, -166], [38, -166], [64, -16], [-64, -16]]);
  if (kind === 'wings') for (const d of [-1, 1]) F(xf(ring(0, 0, 54, 20, 16), mat(d * 52, -166, d * -0.5)));
  for (const d of [-1, 1]) { F(capsule([d * 13 * wide, -84], [d * 18 * wide, 0], 26 * wide, 18 * wide));
    const up = (kind === 'thunder' && d > 0) || kind === 'caster', hand = up ? [d * 62, -236] : kind === 'archer' && d > 0 ? [96, -150] : [d * 46 * wide, -86];
    F(capsule([d * 34 * wide, -158], hand, 22 * wide, 16 * wide)); }
  F([[-36 * wide, -168], [36 * wide, -168], [24 * wide, -78], [-24 * wide, -78]]);
  F(kind === 'armor' ? rectP(-20, -214, 20, -172) : ring(0, -192, kind === 'giant' ? 18 : 22, kind === 'giant' ? 20 : 24, 16));
  if (kind === 'archer') ink(g, T(catmull([[96, -230], [128, -150], [96, -70]], false, 6)), 5 * s, { col: c, t0: 0.2, t1: 0.2, min: 0.5 });
  if (kind === 'runner') for (let i = 0; i < 3; i++) ink(g, T([[-60, -150 + i * 40], [-130, -150 + i * 40]]), 4 * s, { col: c, a: 0.6, t0: 0.2, t1: 0.9, min: 0.2 });
}
const FIVE = ['armor', 'thunder', 'giant', 'tiny', 'wings'];
// a comic cover as blocks of colour: a title bar and one shape. Nothing on it is a real cover.
const COVERS = ['#d9523c', '#3f6f9a', '#e9b83a', '#5f9a6a', '#7a4a8a', '#d98a3a', '#3a8a9a', '#c8473c'];
function comic(g, x, y, w, h, seed) {
  const c = COVERS[seed % COVERS.length], d = COVERS[(seed * 3 + 2) % COVERS.length];
  fillPts(g, rectP(x, y, x + w, y + h), css(c)); fillPts(g, rectP(x, y, x + w, y + h * 0.2), css('#f6efd8')); fillPts(g, rectP(x + w * 0.12, y + h * 0.06, x + w * 0.88, y + h * 0.14), css(d));
  fillPts(g, seed % 3 ? ring(x + w / 2, y + h * 0.62, w * 0.26, h * 0.2, 14) : [[x + w * 0.2, y + h * 0.86], [x + w * 0.5, y + h * 0.34], [x + w * 0.8, y + h * 0.86]], css(d));
  inkLoop(g, rectP(x, y, x + w, y + h), 1.6, { col: P.ink, a: 0.7, seed });
}
// the one cover that is named: plain lettering and five plain shapes
function bigCover(g, cx, cy, w, o = {}) {
  const h = w * 1.45, x = cx - w / 2, y = cy - h / 2, pulse = o.pulse ?? -1;
  fillPts(g, rectP(x + 10, y + 12, x + w + 10, y + h + 12), css('#000000', 0.25));
  fillPts(g, rectP(x, y, x + w, y + h), css('#e9b83a')); fillPts(g, rectP(x, y, x + w, y + h * 0.24), css('#f6efd8')); fillPts(g, rectP(x, y + h * 0.9, x + w, y + h), css('#c8473c'));
  g.fillStyle = css('#a8281e'); g.textAlign = 'center'; g.textBaseline = 'alphabetic'; g.font = `700 ${w * 0.118}px Georgia, "Times New Roman", serif`; g.fillText('THE AVENGERS', cx, y + h * 0.15);
  g.fillStyle = css('#3a3632'); g.font = `600 ${w * 0.05}px Georgia, "Times New Roman", serif`; g.fillText('No. 1  ·  1963  ·  12¢', cx, y + h * 0.215);
  FIVE.forEach((kd, i) => { const px = x + w * (0.14 + i * 0.18), b = i === pulse ? 1 + 0.12 * Math.abs(Math.sin((o.t || 0) * 6)) : 1; if (i === pulse) glow(g, px, y + h * 0.66, w * 0.2, '#fff6d8', 0.8); silo(g, px, y + h * 0.86, w / 420 * b, kd); });
  inkLoop(g, rectP(x, y, x + w, y + h), 3, { col: P.ink, seed: 5 });
}
function wallPlate(seed, col = '#b98a5a') { const r = RNG(seed); return makePlate(-80, -60, 2240, 1200, 1.2, g => { paintRegion(g, [[-80, -60], [2160, -60], [2160, 1140], [-80, 1140]], col, r, { size: 22, dens: 2.2, a: 0.3, cols: [col, mixv(col, '#ffffff', 0.1), mixv(col, '#000000', 0.12)] }); paperOver(g, 2240, 1200, 0.35); }); }
function page(g, x, y, w, h, rot, seed) { const p = xf(rectP(-w / 2, -h / 2, w / 2, h / 2), mat(x, y, rot)); fillPts(g, offsetPts(p, 6, 8), css('#000000', 0.2)); fillPts(g, p, css('#f6efd8')); inkLoop(g, p, 2, { col: P.ink, a: 0.7, seed }); fillPts(g, ring(x, y - h / 2 + 14, 6, 6, 8), css('#a8382a')); }
function officePlate(seed) {
  return roomPlate(seed, { wall: '#8fa890', wallCols: ['#8fa890', '#9cb49c', '#7f9880'], wains: '#5f7060', floor: '#6a5a4a', floorCols: ['#6a5a4a', '#7a6856', '#5a4c3e'], floorY: 900,
    win: { x: 760, y: 130, w: 400, h: 420, sky: [[0, '#86b0d2'], [420, '#e6dcc2']], frame: '#e9e2d0', paint: (g, r) => { for (let i = 0; i < 7; i++) { const x = 760 + i * 60, h = 180 + r() * 180; paintRegion(g, [[x, 560], [x, 560 - h], [x + 52, 560 - h], [x + 52, 560]], i % 2 ? '#9a8a7a' : '#7a8a9a', r, { size: 10, dens: 2, a: 0.3 }); } } },
    extra: (g, r) => { shelf(g, r, 80, 300, 420, COVERS, 14); tableP(g, 120, 690, 420, 220, { col: '#8a6a4a' }); slab(g, 240, 640, 400, 692, '#3a3d46', '#26282e', { sw: 6, seed: 4 }); slab(g, 270, 610, 370, 644, '#f6efd8', '#cfc6b0', { sw: 2, seed: 5 });
      ink(g, [[1500, 900], [1560, 560]], 10, { col: css('#5a4232'), t0: 0, t1: 0, min: 0.9 }); ink(g, [[1780, 900], [1720, 560]], 10, { col: css('#5a4232'), t0: 0, t1: 0, min: 0.9 }); cels(g, [[1400, 760], [1440, 380], [1840, 380], [1880, 760]], { base: '#d9c9a4', sh: '#b0a07c', sw: 10, L: LIGHT, line: P.ink, lw: 3, seed: 6 }); fillPts(g, [[1452, 730], [1484, 410], [1796, 410], [1828, 730]], css('#f6efd8')); } });
}
function cinemaPlate(seed) { const r = RNG(seed); return makePlate(-80, -60, 2240, 1200, 1.2, g => { paintRegion(g, [[-80, -60], [2160, -60], [2160, 1140], [-80, 1140]], '#2a1a24', r, { size: 22, dens: 2, a: 0.3, cols: ['#2a1a24', '#3a2230', '#1e1218'] });
  for (const x of [-80, 1780]) paintRegion(g, [[x, -60], [x + 380, -60], [x + 380, 800], [x, 800]], '#7a2030', r, { size: 16, dens: 2, stretch: 0.3, a: 0.3, cols: ['#7a2030', '#8f2c3c', '#5f1624'] }); fillPts(g, rectP(330, 110, 1590, 730), css('#0e0c10')); paperOver(g, 2240, 1200, 0.3); }); }
function audience(g, t, cheer, seed = 1) { for (let k = 0; k < 3; k++) for (let i = 0; i < 12 - k; i++) { const s = 1 + k * 0.45, x = 120 + (i + (k % 2) * 0.5) * (1700 / (11 - k)) , y = 860 + k * 100 - 14 * cheer * Math.abs(Math.sin(t * 5 + i * 1.7 + k)), c = css(['#16121a', '#1e1822', '#120e16'][k]);
  fillPts(g, ring(x, y, 26 * s, 30 * s, 14), c); fillPts(g, catmull([[x - 60 * s, y + 130 * s], [x - 50 * s, y + 40 * s], [x, y + 24 * s], [x + 50 * s, y + 40 * s], [x + 60 * s, y + 130 * s]], true, 5), c);
  if (cheer > 0.3 && hash(i, k + seed) > 0.4) for (const d of [-1, 1]) fillPts(g, capsule([x + d * 46 * s, y + 46 * s], [x + d * 66 * s, y - 50 * s - 16 * Math.sin(t * 6 + i)], 20 * s, 15 * s), c); } }
