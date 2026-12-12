// ---------- timing from the narration, lettering, chalk, painted places and small props ----------
const LINE = id => B.narration.find(n => Math.abs(n.t - CUE[id]) < 0.03) || { t: CUE[id], d: 4 };
const LN = (id, k = 1) => LINE(id + '-s' + k);                          // { t, d } of a scene's k-th line
const at = (id, k, f) => { const l = LN(id, k); return l.t + l.d * f; };   // the moment a fraction f of the way through that line
const SCN = ['title', 'zeno', 'archimedes', 'galileo', 'kepler', 'newton', 'leibniz', 'feud', 'principia', 'cannon', 'lagrange', 'quarrel', 'berkeley', 'rigor', 'fourier', 'maxwell', 'einstein', 'quantum', 'verdict'];
const NEXT = id => { const i = SCN.indexOf(id); return i + 1 < SCN.length ? CUE[SCN[i + 1]] : B.duration; };
const GOLD = '#e9b83a', CHALK = '#f1eee2', CH_Y = '#f6d878', CH_B = '#8fd0e8', CH_R = '#f09a84', CH_G = '#a8dc9a';
const SERIF = 'Georgia, "Times New Roman", serif';
const rectP = (x0, y0, x1, y1) => [[x0, y0], [x1, y0], [x1, y1], [x0, y1]];
// lettering: tx(g, text, x, y, size, { a, col, align, weight, italic, edge })
function tx(g, text, x, y, size, o = {}) {
  const a = o.a ?? 1; if (a <= 0) return 0; g.save(); g.font = `${o.italic ? 'italic ' : ''}${o.weight ?? 500} ${size}px ${SERIF}`; g.textAlign = o.align || 'center'; g.textBaseline = 'alphabetic'; g.lineJoin = 'round'; g.globalAlpha = a;
  if (o.edge) { g.strokeStyle = css(o.edgeCol || '#1a1210', 0.6); g.lineWidth = size * 0.16; g.strokeText(text, x, y); }
  g.fillStyle = css(o.col || '#fff6e2'); g.fillText(text, x, y); const w = g.measureText(text).width; g.restore(); return w;
}
function txW(g, text, size, weight = 500, italic = false) { g.save(); g.font = `${italic ? 'italic ' : ''}${weight} ${size}px ${SERIF}`; const w = g.measureText(text).width; g.restore(); return w; }
function plaque(g, x, y, w, h, a, col = '#1a1210') { const r = 14; g.save(); g.globalAlpha = a; g.fillStyle = css(col); g.beginPath(); g.moveTo(x + r, y); g.arcTo(x + w, y, x + w, y + h, r); g.arcTo(x + w, y + h, x, y + h, r); g.arcTo(x, y + h, x, y, r); g.arcTo(x, y, x + w, y, r); g.closePath(); g.fill(); g.restore(); }
// a name card: the name and a line under it. (x, y) is the middle of its bottom edge. It comes in at `t0` and stays to o.until.
function tag(g, t, t0, x, y, name, note, o = {}) {
  const end = o.until ?? 1e9, a = Math.min(seg(t, t0, t0 + 0.35), 1 - seg(t, end - 0.4, end)); if (a <= 0) return;
  const ns = o.size ?? 34, w = Math.max(txW(g, name, ns, 600), note ? txW(g, note, 24) : 0) + 44, h = note ? 92 : 58, yy = y - 10 * (1 - E.out3(a));
  x = clamp(x, w / 2 + 20, W - w / 2 - 20);
  plaque(g, x - w / 2, yy - h, w, h, 0.7 * a, o.bg);
  tx(g, name, x, yy - h + 41, ns, { weight: 600, a, col: o.col || '#ffe2a0' });
  if (note) tx(g, note, x, yy - 17, 24, { a: a * 0.96 });
}
function glow(g, x, y, R, col, a) { const gr = g.createRadialGradient(x, y, 0, x, y, R); gr.addColorStop(0, css(col, a)); gr.addColorStop(1, css(col, 0)); g.fillStyle = gr; g.fillRect(x - R, y - R, R * 2, R * 2); }
// ---------- chalk (the marks of stories/einstein_inventions, copied here) ----------
function chalk(g, pts, w, prog = 1, col = CHALK, seed = 5, a = 0.92) {
  if (prog <= 0) return; const d = pts.length < 8 ? densify(pts, false, 7) : pts, n = Math.max(2, Math.round(d.length * clamp(prog)));
  ink(g, d.slice(0, n), w, { col, seed, t0: 0.04, t1: 0.04, min: 0.6, jit: 0.5, jl: 9, a });
}
// chalk lettering, wiped on from the left. o: { col, a, align, italic (default true), weight }
function chalkText(g, text, x, y, size, prog, o = {}) {
  if (prog <= 0) return 0; g.save(); g.font = `${o.italic === false ? '' : 'italic '}${o.weight ?? 500} ${size}px ${SERIF}`; g.textAlign = 'left';
  const wd = g.measureText(text).width, x0 = o.align === 'center' ? x - wd / 2 : o.align === 'right' ? x - wd : x;
  g.beginPath(); g.rect(x0 - 10, y - size * 1.1, (wd + 20) * clamp(prog), size * 1.7); g.clip();
  g.fillStyle = css(o.col || CHALK, o.a ?? 0.94); g.fillText(text, x0, y); g.restore(); return wd;
}
// a stacked fraction in chalk, centred on x with its bar at height y
function chalkFrac(g, num, den, x, y, size, prog, o = {}) {
  if (prog <= 0) return; const w = Math.max(txW(g, num, size, 500, true), txW(g, den, size, 500, true)) + size * 0.3;
  chalkText(g, num, x, y - size * 0.32, size, seg(prog, 0, 0.4), Object.assign({ align: 'center' }, o));
  chalk(g, [[x - w / 2, y], [x + w / 2, y]], size * 0.085, seg(prog, 0.35, 0.6), o.col || CHALK, 3);
  chalkText(g, den, x, y + size * 0.95, size, seg(prog, 0.55, 1), Object.assign({ align: 'center' }, o));
}
// the integral sign, drawn as a stroke: a long S. (x, y) is its middle, h its height.
function integralSign(g, x, y, h, prog, col = CHALK) {
  const p = catmull([[x + h * 0.17, y - h * 0.46], [x + h * 0.12, y - h * 0.5], [x + h * 0.05, y - h * 0.44], [x + h * 0.01, y - h * 0.2], [x - h * 0.01, y + h * 0.2], [x - h * 0.05, y + h * 0.44], [x - h * 0.12, y + h * 0.5], [x - h * 0.17, y + h * 0.46]], false, 8);
  chalk(g, p, h * 0.06, prog, col, 9, 0.96);

}
function arrowC(g, a, b, w, prog, col, seed = 4) { // a chalk arrow from a to b
  chalk(g, [a, b], w, prog, col, seed); if (prog < 0.95) return; const an = Math.atan2(b[1] - a[1], b[0] - a[0]), L = Math.max(14, w * 4.2);
  fillPts(g, [b, pol(b, an + 2.6, L), pol(b, an - 2.6, L)].map((p, i) => i ? p : pol(b, an, L * 0.5)), css(col, 0.95));
}
// ---------- painted places: a stage with a sky or a wall, a floor, and perhaps a board to draw on ----------
function slab(g, x0, y0, x1, y1, base, sh, o = {}) { cels(g, rough(rectP(x0, y0, x1, y1), o.rough ?? 1.3, o.seed ?? 5, 10), Object.assign({ base, sh, sw: o.sw ?? 7, L: LIGHT, line: P.ink, lw: o.lw ?? 2.6, seed: o.seed ?? 5 }, o)); }
const BOARD = { x0: 500, y0: 96, x1: 1500, y1: 716 };
function boardP(g, r, b) {
  const col = b.col || '#27433d', fr = b.frame || '#8f6c4a', frS = mixv(fr, '#20140e', 0.4), k = 20;
  fillPts(g, rectP(b.x0 - k + 14, b.y0 - k + 16, b.x1 + k + 14, b.y1 + k + 20), css('#1a1210', 0.22));
  slab(g, b.x0 - k, b.y0 - k, b.x1 + k, b.y1 + k, fr, frS, { sw: 6, lw: 3, seed: 21 });
  paintRegion(g, rectP(b.x0, b.y0, b.x1, b.y1), col, r, { size: 60, dens: 1.3, a: 0.2, cols: [col, mixv(col, '#000000', 0.12), mixv(col, '#ffffff', 0.07)], stretch: 3.5, angVar: 0.5 });
  if (!b.stone) for (let i = 0; i < 26; i++) dab(g, lerp(b.x0 + 60, b.x1 - 60, r()), lerp(b.y0 + 30, b.y1 - 30, r()), 160 + r() * 260, 26 + r() * 40, (r() - 0.5) * 0.5, '#e8e4d8', 0.035, r);
  inkLoop(g, rectP(b.x0, b.y0, b.x1, b.y1), 2.4, { col: css(mixv(col, '#000000', 0.5)), seed: 22 });
  if (!b.stone) { slab(g, b.x0 + 40, b.y1 + k, b.x1 - 40, b.y1 + k + 16, fr, frS, { sw: 4, lw: 2.2, seed: 23 }); for (const [dx, c] of [[110, '#f1eee2'], [150, '#f6d878'], [820, '#8fd0e8']]) slab(g, b.x0 + dx, b.y1 + k - 8, b.x0 + dx + 30, b.y1 + k, c, mixv(c, '#6a6258', 0.4), { sw: 2, lw: 1.4, seed: dx }); }
}
// stagePlate(seed, o): o.sky (stops) or o.wall (+ o.wains), o.floor, o.fy, o.board, o.stars, o.back(g, r), o.extra(g, r)
function stagePlate(seed, o) {
  const r = RNG(seed), fy = o.fy ?? 880;
  return makePlate(-80, -60, 2080, 1200, 1.2, g => {
    if (o.sky) {
      g.save(); g.translate(-80, -60); paintSky(g, 2080, fy + 70, o.sky, r, { n: 1300, var: 6 }); g.restore();
      if (o.stars) for (let i = 0; i < 300; i++) fillPts(g, ring(-80 + r() * 2080, -60 + r() * (fy + 40), 0.8 + r() * 2.2), css('#f6f1dc', 0.25 + 0.7 * r()));
      if (o.clouds) { cumulus(g, 380, 230, 480, 100, o.clouds, r, { n: 6, front: 0 }); cumulus(g, 1600, 180, 420, 86, o.clouds, r, { n: 5 }); }
    } else {
      paintRegion(g, rectP(-80, -60, 2000, fy), o.wall, r, { size: 52, dens: 1.2, a: 0.22, cols: [o.wall, mixv(o.wall, '#000000', 0.08), mixv(o.wall, '#ffffff', 0.08)], ang: 1.3, angVar: 1.4, stretch: 2.6 });
      for (let i = 0; i < 46; i++) dab(g, -80 + r() * 2080, -60 + r() * 170, 260 + r() * 320, 50 + r() * 70, (r() - 0.5) * 0.2, mixv(o.wall, '#2e2420', 0.55), 0.07, r);
      for (let i = 0; i < 9; i++) { const x = r() * 1900, y = 60 + r() * (fy - 260); seam(g, [[x, y], [x + 14 + r() * 30, y + 22 + r() * 30], [x + 8 + r() * 40, y + 60 + r() * 50]], 1.5, mixc(o.wall, '#3a2a20', 0.5), 40 + i, 0.5); }
      if (o.wains) { paintRegion(g, rectP(-80, fy - 150, 2000, fy), o.wains, r, { size: 40, dens: 1.3, a: 0.25, cols: [o.wains, mixv(o.wains, '#000000', 0.1), mixv(o.wains, '#ffffff', 0.1)], ang: 1.57, angVar: 0.2, stretch: 3 }); seam(g, [[-80, fy - 150], [960, fy - 152], [2000, fy - 150]], 3, mixc(o.wains, '#20140e', 0.6), 3, 0.8); }
    }
    if (o.back) o.back(g, r);
    const fl = o.floor || ['#8a6a4a', '#6e5238'];
    paintRegion(g, rectP(-80, fy, 2000, 1140), fl[0], r, { size: 44, dens: 1.5, a: 0.3, cols: [fl[0], fl[1], mixv(fl[0], '#ffffff', 0.08)], stretch: 4.5, angVar: 0.08 });
    if (!o.sky) { for (let i = 1; i < 5; i++) seam(g, [[-80, fy + i * i * 14], [900, fy + i * i * 14 + 2], [2000, fy + i * i * 14]], 1.6, mixc(fl[0], '#20140e', 0.5), 50 + i, 0.45); paintRegion(g, rectP(-80, fy - 20, 2000, fy), mixv(o.wains || o.wall, '#3a2a20', 0.4), r, { size: 30, dens: 1, a: 0.2 }); }
    else if (o.grass) blades(g, -80, 2000, () => fy, 600, r, o.grass, 16, { depth: 240, a: 0.7 });
    if (o.board) boardP(g, r, o.board === true ? BOARD : o.board);
    if (o.extra) o.extra(g, r);
    paperOver(g, 2080, 1200, 0.3);
  });
}
// a fluted column for the Greek scenes
function column(g, x, y, h, w) {
  slab(g, x - w * 0.7, y - 22, x + w * 0.7, y, '#d9d2c0', '#a8a08c', { sw: 5, seed: x | 0 }); slab(g, x - w / 2, y - h, x + w / 2, y - 22, '#e6dfce', '#b4ac98', { sw: 9, seed: (x | 0) + 1 });
  for (let i = 1; i < 4; i++) seam(g, [[x - w / 2 + i * w / 4, y - h + 12], [x - w / 2 + i * w / 4 + 1, y - 30]], 2, css('#a8a08c'), i, 0.7);
  slab(g, x - w * 0.75, y - h - 24, x + w * 0.75, y - h, '#d9d2c0', '#a8a08c', { sw: 5, seed: (x | 0) + 2 });
}
function tortoise(g, x, y, s, t, walk = 1) {
  const st = Math.sin(t * 7) * 5 * walk * s, P_ = { base: '#7a9a4a', sh: '#567232', sw: 5 * s, L: LIGHT, line: P.ink, lw: 2.4 };
  for (const [dx, ph] of [[-44, 1], [-14, -1], [22, 1], [48, -1]]) cels(g, capsule([x + dx * s, y - 26 * s], [x + (dx + 4) * s + ph * st, y - 4 * s], 20 * s, 16 * s), Object.assign({}, P_, { seed: dx + 60 }));
  cels(g, capsule([x + 58 * s, y - 42 * s], [x + 92 * s, y - 58 * s + st * 0.3], 22 * s, 26 * s), Object.assign({}, P_, { seed: 66 }));
  fillPts(g, ring(x + 98 * s, y - 64 * s + st * 0.3, 3.2 * s), css(P.ink));
  const shell = catmull([[x - 70 * s, y - 28 * s], [x - 52 * s, y - 74 * s], [x, y - 96 * s], [x + 52 * s, y - 74 * s], [x + 70 * s, y - 28 * s], [x, y - 20 * s]], true, 6);
  cels(g, shell, { base: '#a8743a', sh: '#7a5026', sw: 9 * s, L: LIGHT, line: P.ink, lw: 2.8, seed: 67, after: gg => { for (const k of [-1, 0, 1]) inkLoop(gg, ring(x + k * 38 * s, y - 56 * s - (k ? 0 : 8 * s), 17 * s, 15 * s, 6), 1.8, { col: css('#5a3a1c'), seed: 68 + k }); } });
}
// a little ghost for Berkeley's jibe: a pale sheet with two eyes and a symbol on its chest
function ghost(g, x, y, s, t, label, a, seed = 1) {
  if (a <= 0) return; const pts = [], n = 18; for (let i = 0; i <= n; i++) { const an = Math.PI + Math.PI * i / n; pts.push([x + Math.cos(an) * 34 * s, y - 20 * s + Math.sin(an) * 40 * s]); }
  for (let i = 0; i <= 8; i++) pts.push([x + (34 - i * 8.5) * s, y + 36 * s + (i % 2 ? -9 : 3) * s + Math.sin(t * 4 + i + seed) * 3 * s]);
  g.save(); g.globalAlpha = a; const sm = catmull(pts, true, 3); fillPts(g, sm, css('#e9f0f2', 0.82)); inkLoop(g, sm, 2.2 * s, { col: css('#5a6a78'), seed, a: 0.8 });
  for (const k of [-1, 1]) fillPts(g, ring(x + k * 12 * s, y - 26 * s, 4.2 * s, 6 * s), css('#2a3440'));
  tx(g, label, x, y + 14 * s, 26 * s, { italic: true, col: '#3a4a58', a: 0.9 }); g.restore();
}
// a rolled scroll tied with a ribbon: the "next problem" the two hand each other
function scroll(g, x, y, s, rot, col = '#f3e6c4') {
  const m = mat(x, y, rot, s), T = p => xf(p, m);
  cels(g, T(capsule([-34, 0], [34, 0], 22, 22)), { base: col, sh: mixv(col, '#6a5a3a', 0.4), sw: 4 * s, L: LIGHT, line: P.ink, lw: 2.2, seed: 31 });
  fillPts(g, T(rectP(-5, -11, 5, 11)), css('#b8372c')); for (const k of [-1, 1]) inkLoop(g, T(ring(k * 34, 0, 5, 10.5, 12)), 1.6, { col: P.ink, seed: 32 + k });
}
// a thick book standing on a lectern. Words on the cover are given as lines.
function lectern(g, x, y, s, lines, col = '#6a2c2c') {
  slab(g, x - 14 * s, y - 190 * s, x + 14 * s, y, '#7a5a3c', '#523a26', { seed: 41 }); slab(g, x - 70 * s, y - 14 * s, x + 70 * s, y, '#7a5a3c', '#523a26', { seed: 42 });
  const m = mat(x, y - 250 * s, -0.12, s), T = p => xf(p, m);
  cels(g, T(rectP(-96, -80, 104, 70)), { base: '#e9e0c8', sh: '#b8ae94', sw: 5, L: LIGHT, line: P.ink, lw: 2.4, seed: 43 });
  cels(g, T(rectP(-104, -90, 96, 60)), { base: col, sh: mixv(col, '#000000', 0.35), sw: 8, L: LIGHT, line: P.ink, lw: 2.8, seed: 44 });
  inkLoop(g, T(rectP(-90, -76, 82, 46)), 1.6, { col: css(GOLD), seed: 45, a: 0.9 });
  g.save(); g.transform(...m); lines.forEach((l, i) => tx(g, l[0], -4, -30 + i * 44, l[1], { col: '#f1d890', weight: 600 })); g.restore();
  slab(g, x - 120 * s, y - 196 * s, x + 120 * s, y - 180 * s, '#8f6c4a', '#614831', { seed: 46 });
}
