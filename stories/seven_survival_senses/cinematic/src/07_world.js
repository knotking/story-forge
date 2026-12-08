// ---------- the world of "Seven Survival Senses": sense medallions, mushrooms, grass, paper cards, lanterns, fire and lettering ----------
const WD = { wood: '#b98a58', woodSh: '#86603a', woodLt: '#d9b384', cream: '#fbf4e2', creamSh: '#e0d3b6', red: '#d9553f', redSh: '#a53c2c', teal: '#5f9f9a', tealSh: '#3f7772', gold: '#ffd36a' };
const GOLD = '#ffe08a';
function slab(g, x0, y0, x1, y1, base, sh, o = {}) { cels(g, rough(rectP(x0, y0, x1, y1), o.rough ?? 1.3, o.seed ?? 5, 10), Object.assign({ base, sh, sw: o.sw ?? 7, L: LIGHT, line: P.ink, lw: o.lw ?? 2.6, seed: o.seed ?? 5 }, o)); }
// part of a polyline, by progress 0..1 (for lines that draw themselves)
function upTo(pts, prog, step = 6) { const d = pts.length < 10 ? densify(pts, false, step) : pts; return d.slice(0, Math.max(2, Math.round(d.length * clamp(prog)))); }
// a line of light that draws itself
function goldLine(g, pts, w, prog, a = 1, col = GOLD, seed = 5) { if (prog <= 0 || a <= 0) return; const d = upTo(pts, prog); ink(g, d, w * 2.6, { col: css(col), a: 0.22 * a, t0: 0.05, t1: 0.05, min: 0.6, seed }); ink(g, d, w, { col: css(mixv(col, '#ffffff', 0.35)), a, t0: 0.05, t1: 0.08, min: 0.5, seed }); }
// the eye is caught: a brushed ring that draws itself round the thing that is different
function attn(g, cx, cy, rx, ry, prog, a = 1, seed = 3) {
  if (prog <= 0 || a <= 0) return; const p = []; for (let i = 0; i <= 44; i++) { const an = -2.2 + i / 44 * (TAU + 0.5), k = 1 + 0.035 * n1(i * 0.4, seed) + i * 0.0012; p.push([cx + Math.cos(an) * rx * k, cy + Math.sin(an) * ry * k]); }
  goldLine(g, p, 7, prog, a, '#fff0b8', seed);
}
// one small four-pointed light
function spark(g, x, y, R, col, a = 1, rot = 0) {
  if (a <= 0 || R <= 0.3) return; glowDot(g, x, y, R * 4.2, col, 0.45 * a);
  const p = []; for (let i = 0; i < 8; i++) { const an = rot + i / 8 * TAU, rr = i % 2 ? R * 0.42 : R * 1.25; p.push([x + Math.cos(an) * rr, y + Math.sin(an) * rr]); }
  fillPts(g, p, css(mixv(col, '#ffffff', 0.25), a)); fillPts(g, ring(x, y, R * 0.42, R * 0.42, 10), css('#fffdf2', a));
}
// grass that leans with the wind (drawn every frame, on twos)
function grass(g, t, x0, x1, yAt, n, seed, cols, h, a = 0.9) {
  for (let i = 0; i < n; i++) {
    const x = lerp(x0, x1, hash(i, seed)), y = yAt(x) + hash(i, seed + 1) * 26, hh = h * (0.5 + hash(i, seed + 2)), bend = (hash(i, seed + 3) - 0.3) * hh * 0.4 + windAt(t, x) * hh * 0.45;
    ink(g, catmull([[x, y], [x + bend * 0.3, y - hh * 0.55], [x + bend, y - hh]], false, 3), Math.max(1.2, h * 0.07), { col: cols[i % cols.length], a, t0: 0.0, t1: 0.9, min: 0.15, seed: i });
  }
}
// a mushroom, base of the stem at (x, y)
function shroom(g, x, y, s, cap, capSh, spots, seed = 3, lean = 0) {
  const T = p => xf(p, mat(x, y, lean, s));
  cels(g, T(rough(catmull([[-17, 0], [-13, -40], [-11, -78], [11, -78], [14, -40], [19, 0], [0, 5]], true, 5), 0.8, seed, 8)), { base: '#efe3c8', sh: '#c9b993', sw: 6 * s, L: LIGHT, line: P.ink, lw: 2.4 * s, seed });
  cels(g, T(rough(catmull([[-66, -70], [-58, -104], [-26, -130], [22, -132], [56, -108], [66, -72], [30, -64], [0, -61], [-30, -64]], true, 5), 1, seed + 2, 8)), { base: cap, sh: capSh, sw: 9 * s, L: LIGHT, line: P.ink, lw: 2.6 * s, seed: seed + 1, rim: mixv(cap, '#ffffff', 0.35), rw: 3 * s,
    after: gg => { if (spots) for (const [sx, sy, sr] of [[-34, -96, 9], [-6, -116, 8], [26, -104, 10], [44, -84, 6], [4, -84, 6]]) fillPts(gg, T(scallop(sx, sy, sr, seed + sx | 0, 6, 0.85)), css('#fbf1d8')); } });
}
// ---- the seven senses, as marks drawn in a 100-unit box centred on (0, 0)
const SENSES = [['sight'], ['sound'], ['smell'], ['taste'], ['touch'], ['movement', 'and balance'], ['body', 'awareness']];
function senseIcon(g, i, x, y, s) {
  const T = p => xf(p, mat(x, y, 0, s)), dk = '#2a1610', st = (pts, w, col = dk, seed = 3) => ink(g, T(pts.length < 6 ? catmull(pts, false, 6) : pts), w * s, { col, t0: 0.12, t1: 0.12, min: 0.45, seed });
  const arc = (cx, cy, r, a0, a1) => { const p = []; for (let k = 0; k <= 12; k++) { const a = lerp(a0, a1, k / 12); p.push([cx + Math.cos(a) * r, cy + Math.sin(a) * r]); } return p; };
  const dot = (px, py, r, c) => fillPts(g, T(ring(px, py, r, r, 14)), css(c));
  if (i === 0) { fillPts(g, T(catmull([[-38, 0], [-14, -21], [14, -21], [38, 0], [14, 17], [-14, 17]], true, 6)), css('#fffaf0')); dot(0, -2, 15, '#4f8f8a'); dot(0, -2, 7, dk); dot(-4, -6, 2.6, '#fffaf0'); st([[-38, 0], [-14, -21], [14, -21], [38, 0]], 5.5); st([[-38, 0], [-14, 17], [14, 17], [38, 0]], 4, dk, 4); }
  if (i === 1) { st([[10, 32], [-4, 16], [-20, -2], [-18, -24], [0, -35], [17, -25], [17, -6], [7, 5]], 5.5); st([[-7, -14], [2, -21], [9, -13], [3, -3]], 3.6, dk, 5); st(arc(-4, -4, 36, 2.55, 3.75), 4, '#d9553f', 6); st(arc(-4, -4, 48, 2.7, 3.6), 3.4, '#d9553f', 7); }
  if (i === 2) { st([[-2, -34], [-8, -10], [-22, 10], [-10, 19], [4, 14]], 5.5); st([[-8, 16], [1, 9], [8, 16]], 3.6, dk, 5); st([[20, 24], [27, 8], [18, -6], [27, -20], [21, -34]], 3.6, '#5a8a52', 6); st([[34, 16], [39, 4], [33, -8], [38, -18]], 3, '#5a8a52', 7); }
  if (i === 3) { st([[-32, -12], [0, -20], [32, -12]], 5.5); cels(g, T(catmull([[-19, -11], [19, -11], [21, 14], [0, 31], [-21, 14]], true, 6)), { base: '#ee9c8a', sh: '#d67a68', sw: 4 * s, L: LIGHT, line: dk, lw: 2.2 * s, seed: 4 }); st([[0, -6], [0, 18]], 2.6, '#b85a4a', 5); dot(27, -32, 8, '#c8553a'); st([[27, -40], [30, -46]], 2.4, '#5a8a52', 6); }
  if (i === 4) { const sk = { base: '#eec3a0', sh: '#cf9c7a', sw: 3 * s, L: LIGHT, line: dk, lw: 2 * s, seed: 4 }; for (const [fx, len] of [[-16, 26], [-5, 33], [6, 31], [17, 23]]) cels(g, T(capsule([fx, 6], [fx * 1.25, 6 - len], 11, 9)), sk); cels(g, T(capsule([-16, 22], [-34, 6], 11, 9)), sk); cels(g, T(ring(0, 17, 21, 19, 18)), sk); }
  if (i === 5) { st([[-36, 32], [36, 32]], 4, '#86603a', 9); dot(0, -29, 8, dk); st([[0, -21], [2, 6]], 5.5); st([[-32, -16], [0, -13], [32, -8]], 4.6, dk, 4); st([[2, 6], [0, 31]], 5, dk, 5); st([[2, 6], [20, 12], [15, 27]], 4.6, dk, 6); st(arc(-34, -16, 9, 2.0, 4.2), 2.6, '#d9553f', 7); st(arc(34, -8, 9, -1.1, 1.1), 2.6, '#d9553f', 8); }
  if (i === 6) { dot(0, -30, 8, dk); st([[0, -22], [0, 6]], 5.5); st([[0, -16], [-16, -4], [-22, 12]], 4.4, dk, 4); st([[0, -16], [16, -4], [22, 12]], 4.4, dk, 5); st([[0, 6], [-11, 20], [-13, 34]], 4.8, dk, 6); st([[0, 6], [11, 20], [13, 34]], 4.8, dk, 7); for (const [px, py] of [[-22, 12], [22, 12], [-16, -4], [16, -4], [-11, 20], [11, 20], [-13, 34], [13, 34]]) dot(px, py, 4.2, '#d9553f'); }
}
// a sense on its paper disc. pop 0..1 scales it in, lit 0..1 makes it glow
function medal(g, i, x, y, R, pop = 1, lit = 0) {
  if (pop <= 0) return; const k = E.out3(clamp(pop)) * (1 + 0.12 * Math.sin(clamp(pop) * Math.PI)), r = R * k;
  glowDot(g, x, y, r * (1.5 + 0.5 * lit), GOLD, 0.25 + 0.4 * lit);
  cels(g, rough(ring(x, y, r, r, 36), 1.2, 3 + i, 9), { base: mixv('#f4ecd8', '#fff8e0', lit), sh: '#d8cbac', sw: r * 0.1, L: LIGHT, line: P.ink, lw: Math.max(1.6, r * 0.045), seed: 5 + i });
  inkLoop(g, ring(x, y, r * 0.86, r * 0.86, 36), Math.max(1, r * 0.02), { col: '#b9a57c', seed: 7 + i, a: 0.8 });
  senseIcon(g, i, x, y, r / 56);
}
// a paper card with lettering
function cardP(g, x, y, text, a, o = {}) {
  if (a <= 0) return; const size = o.size ?? 60; g.save(); g.font = `${o.italic ? 'italic ' : ''}600 ${size}px Georgia, "Times New Roman", serif`; const w = g.measureText(text).width + size * 1.1, h = size * 1.7, k = E.out3(clamp(a));
  g.translate(x, y); g.rotate(o.rot ?? 0); g.scale(0.5 + 0.5 * k, 0.5 + 0.5 * k); g.globalAlpha = clamp(a * 2.5);
  cels(g, rough(rectP(-w / 2, -h / 2, w / 2, h / 2), 1.4, o.seed ?? 3, 12), { base: o.base || WD.cream, sh: WD.creamSh, sw: 6, L: LIGHT, line: P.ink, lw: 2.8, seed: o.seed ?? 3 });
  txt(g, text, 0, 4, size, '#2a1610', 1, { italic: o.italic });
  g.restore();
}
// a speech bubble whose tail tip is at (x, y); dir 1 puts the bubble up and to the right, -1 up and to the left
function bubble(g, x, y, text, a, o = {}) {
  if (a <= 0) return; const size = o.size ?? 46, dir = o.dir ?? 1, k = E.out3(clamp(a));
  g.save(); g.font = `600 ${size}px Georgia, "Times New Roman", serif`; const w = g.measureText(text).width + size * 1.5, h = size * 2.1;
  g.translate(x, y); g.scale(0.55 + 0.45 * k, 0.55 + 0.45 * k); g.globalAlpha = clamp(a * 2.5);
  const cx = dir * w * 0.34, cy = -78 - h / 2, tl = dir > 0 ? [[-0.1, 0], [-0.34, 1], [-0.25, 0]] : [[0.25, 0], [0.34, 1], [0.1, 0]];
  const pts = [[-w / 2, -h / 2 + 14], [-w / 2 + 14, -h / 2], [w / 2 - 14, -h / 2], [w / 2, -h / 2 + 14], [w / 2, h / 2 - 14], [w / 2 - 14, h / 2]].concat(tl.map(([u, v]) => [u * w, h / 2 + v * 66]), [[-w / 2 + 14, h / 2], [-w / 2, h / 2 - 14]]);
  cels(g, rough(catmull(pts.map(p => [p[0] + cx, p[1] + cy]), true, 4), 1.2, 9, 10), { base: WD.cream, sh: WD.creamSh, sw: 6, L: LIGHT, line: P.ink, lw: 3, seed: 4 });
  txt(g, text, cx, cy + 3, size, o.col || '#2a1610', 1, { italic: o.italic }); g.restore();
}
// handwriting that writes itself from left to right
function penText(g, text, x, y, size, prog, col = '#2b2a3c', o = {}) {
  if (prog <= 0) return 0; g.save(); g.font = `${o.plain ? '' : 'italic '}${o.weight || 500} ${size}px Georgia, "Times New Roman", serif`; g.textAlign = 'left'; g.textBaseline = 'alphabetic';
  const wd = g.measureText(text).width; g.beginPath(); g.rect(x - 10, y - size * 1.1, (wd + 20) * clamp(prog), size * 1.6); g.clip();
  g.fillStyle = css(col, o.a ?? 0.92); g.fillText(text, x, y); g.restore(); return wd;
}
function textW(g, text, size, plain) { g.save(); g.font = `${plain ? '' : 'italic '}500 ${size}px Georgia, "Times New Roman", serif`; const w = g.measureText(text).width; g.restore(); return w; }
// a leaf held up by its stalk at (x, y): its veins branch the way a tree does. vein 0..1 lights them
function leafP(g, x, y, s, rot = 0, vein = 0) {
  const T = p => xf(p, mat(x, y, rot, s));
  cels(g, T(catmull([[0, 0], [-30, -30], [-36, -72], [-18, -108], [0, -128], [18, -108], [36, -72], [30, -30]], true, 6)), { base: '#7fae52', sh: '#5a8a3e', sw: 8 * s, L: LIGHT, line: P.ink, lw: 2.4 * s, seed: 5 });
  const V = [[[0, 14], [0, -40], [1, -84], [0, -120]], [[0, -34], [-14, -50], [-25, -70]], [[0, -48], [14, -62], [26, -80]], [[0, -70], [-10, -84], [-15, -100]], [[0, -82], [9, -94], [13, -108]]];
  V.forEach((v, i) => seam(g, T(catmull(v, false, 5)), (i ? 1.8 : 2.6) * s, '#3f6a34', 20 + i, 0.9));
  if (vein > 0) V.forEach((v, i) => goldLine(g, T(catmull(v, false, 5)), (i ? 2.2 : 3) * s, seg(vein, i * 0.12, 0.5 + i * 0.12), 1, GOLD, 30 + i));
}
// a small fire: three flames redrawn on twos, logs and a glow
function fireP(g, x, y, s, tt) {
  glowDot(g, x, y - 40 * s, 330 * s, '#ffb060', 0.32 + 0.05 * n1(tt * 5, 4));
  for (const [a, b, sd] of [[[-70, 4], [58, -16], 3], [[70, 6], [-56, -14], 5]]) cels(g, xf(capsule(a, b, 24, 20), mat(x, y, 0, s)), { base: '#6a4630', sh: '#3e2618', sw: 5 * s, L: LIGHT, line: P.ink, lw: 2.2 * s, seed: sd });
  for (const [k, col, w, h] of [[0, '#e8793a', 44, 118], [1, '#ffb347', 30, 84], [2, '#fff0b0', 15, 46]]) {
    const sway = 14 * n1(tt * 3.1 + k * 7, 8 + k), hh = h * (0.88 + 0.2 * n1(tt * 4.3 + k * 3, 9 + k));
    fillPts(g, xf(catmull([[-w, -6], [-w * 0.8, -hh * 0.4], [sway * 0.6 - w * 0.2, -hh * 0.78], [sway, -hh], [sway * 0.4 + w * 0.3, -hh * 0.6], [w * 0.9, -hh * 0.32], [w, -6], [0, 4]], true, 6), mat(x, y - 8 * s, 0, s)), css(col));
  }
}
// a paper lantern hanging from (x, y) on a cord; lit 0..1. Returns the centre of its face.
function lantern(g, x, y, s, lit, sway, seed, draw) {
  const m = mat(x, y, sway, s), T = p => xf(p, m), c = T([[0, 150]])[0];
  ink(g, T([[0, 0], [0, 46]]), 3 * s, { col: '#2a1c18', t0: 0.02, t1: 0.02, min: 0.9 });
  glowDot(g, c[0], c[1], 230 * s * (0.5 + 0.5 * lit), '#ffcf7a', 0.5 * lit);
  cels(g, T(rough(catmull([[-70, 46], [70, 46], [96, 100], [96, 200], [70, 254], [-70, 254], [-96, 200], [-96, 100]], true, 5), 1.2, seed, 9)), { base: mixv('#8a7458', '#ffe9b8', lit), sh: mixv('#5e4c3a', '#f0c47a', lit), sw: 12 * s, L: LIGHT, line: P.ink, lw: 2.8 * s, seed,
    after: gg => { for (const k of [-1, 1]) seam(gg, T([[k * 46, 50], [k * 60, 150], [k * 46, 250]]), 2 * s, css(mixv('#5e4c3a', '#d9a55a', lit)), seed + k, 0.7); } });
  for (const yy of [40, 256]) cels(g, T(rough(rectP(-56, yy - 8, 56, yy + 8), 0.8, seed + yy, 8)), { base: '#5a3a2a', sh: '#3a241a', sw: 3 * s, L: LIGHT, line: P.ink, lw: 2 * s, seed: seed + 2 });
  g.save(); g.globalAlpha = 0.45 + 0.55 * lit; draw(c[0], c[1], s); g.restore();
  return c;
}
// three marks for what the paper says this matters for: a book, tools, people together. 100-unit box.
function useIcon(g, i, x, y, s) {
  const T = p => xf(p, mat(x, y, 0, s)), dk = '#2a1610', st = (pts, w, col = dk, seed = 3) => ink(g, T(pts.length < 6 ? catmull(pts, false, 6) : pts), w * s, { col, t0: 0.1, t1: 0.1, min: 0.5, seed });
  if (i === 0) { for (const k of [-1, 1]) cels(g, T(catmull([[0, -22], [k * 22, -30], [k * 46, -24], [k * 46, 24], [k * 22, 18], [0, 28]], true, 4)), { base: '#fffaf0', sh: '#e0d3b6', sw: 4 * s, L: LIGHT, line: dk, lw: 2.4 * s, seed: 4 + k }); for (const k of [-1, 1]) for (let j = 0; j < 3; j++) st([[k * 10, -12 + j * 11], [k * 38, -15 + j * 11]], 2.2, '#8a7458', 6 + j); }
  if (i === 1) { cels(g, xf(capsule([0, -6], [0, 40], 10, 10), mat(x, y, -0.6, s)), { base: '#b98a58', sh: '#86603a', sw: 3 * s, L: LIGHT, line: dk, lw: 2.2 * s, seed: 4 }); cels(g, xf(rough(rectP(-24, -26, 24, -6), 0.8, 3, 8), mat(x, y, -0.6, s)), { base: '#7f8a94', sh: '#56606a', sw: 4 * s, L: LIGHT, line: dk, lw: 2.2 * s, seed: 5 });
    cels(g, xf(capsule([0, -34], [0, 38], 9, 9), mat(x + 4 * s, y, 0.65, s)), { base: '#9aa6b0', sh: '#6a7680', sw: 3 * s, L: LIGHT, line: dk, lw: 2.2 * s, seed: 6 }); }
  if (i === 2) for (const [px, sc, c] of [[-30, 0.85, '#c8553a'], [30, 0.85, '#4f8f8a'], [0, 1.05, '#e8b13a']]) { cels(g, T(catmull([[px - 17 * sc, 38], [px - 15 * sc, 2], [px, -8 * sc], [px + 15 * sc, 2], [px + 17 * sc, 38]], true, 5)), { base: c, sh: mixv(c, '#000000', 0.25), sw: 3 * s, L: LIGHT, line: dk, lw: 2.2 * s, seed: px + 40 }); cels(g, T(ring(px, -20 * sc - 2, 11 * sc, 11 * sc, 14)), { base: '#eec3a0', sh: '#cf9c7a', sw: 2 * s, L: LIGHT, line: dk, lw: 2.2 * s, seed: px + 44 }); }
}
// three marks for ways to practise: match the following (lines join like to like, by prog), mathematics, curiosity
function practiseIcon(g, i, x, y, s, prog = 1) {
  const T = p => xf(p, mat(x, y, 0, s)), dk = '#2a1610';
  if (i === 0) { const shp = (k, px, py) => k === 0 ? ring(px, py, 11, 11, 14) : k === 1 ? [[px - 12, py + 10], [px, py - 13], [px + 12, py + 10]] : rectP(px - 10, py - 10, px + 10, py + 10), cols = ['#d9553f', '#4f8f8a', '#e8b13a'], right = [2, 0, 1];
    for (let k = 0; k < 3; k++) { cels(g, T(shp(k, -44, -30 + k * 30)), { base: cols[k], sh: mixv(cols[k], '#000000', 0.25), sw: 2 * s, L: LIGHT, line: dk, lw: 2 * s, seed: 3 + k }); cels(g, T(shp(right[k], 44, -30 + k * 30)), { base: cols[right[k]], sh: mixv(cols[right[k]], '#000000', 0.25), sw: 2 * s, L: LIGHT, line: dk, lw: 2 * s, seed: 6 + k }); }
    for (let k = 0; k < 3; k++) { const j = right.indexOf(k), d = upTo([[-28, -30 + k * 30], [0, -30 + (k + j) * 15], [28, -30 + j * 30]], seg(prog, k * 0.3, 0.4 + k * 0.3), 3); if (seg(prog, k * 0.3, 0.4 + k * 0.3) > 0) ink(g, T(d), 3.4 * s, { col: dk, t0: 0.05, t1: 0.1, min: 0.5, seed: 9 + k }); } }
  if (i === 1) { txt(g, 'log 12', x, y - 20 * s, 38 * s, dk, 1); txt(g, '2x + y', x, y + 24 * s, 38 * s, '#a53c2c', 1, { italic: true }); }
  if (i === 2) { cels(g, T(ring(-8, -8, 30, 30, 24)), { base: '#dfeee6', sh: '#b9d2c6', sw: 5 * s, L: LIGHT, line: dk, lw: 4.5 * s, seed: 4 }); ink(g, T([[14, 14], [30, 30], [44, 44]]), 9 * s, { col: dk, t0: 0.02, t1: 0.05, min: 0.8 }); txt(g, '?', x - 8 * s, y - 6 * s, 40 * s, '#a53c2c', 1); }
}
