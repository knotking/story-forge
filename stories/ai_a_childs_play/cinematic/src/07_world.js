// ---------- the world: a small 3D camera (so shots can fly through real depth), layered plates, props and lettering ----------
// cam3(pos, at, F) returns a projector: p3 -> [screen x, screen y, pixels per metre, depth] or null behind the lens. x right, y up, z into the screen.
function cam3(pos, at, F = 1150) {
  let fx = at[0] - pos[0], fy = at[1] - pos[1], fz = at[2] - pos[2]; const fl = Math.hypot(fx, fy, fz); fx /= fl; fy /= fl; fz /= fl;
  let rx = fz, rz = -fx; const rl = Math.hypot(rx, rz) || 1; rx /= rl; rz /= rl;
  const ux = fy * rz, uy = fz * rx - fx * rz, uz = -fy * rx;
  return p => { const dx = p[0] - pos[0], dy = p[1] - pos[1], dz = p[2] - pos[2], cz = dx * fx + dy * fy + dz * fz; if (cz < 0.2) return null; const k = F / cz; return [W / 2 + (dx * rx + dz * rz) * k, H / 2 - (dx * ux + dy * uy + dz * uz) * k, k, cz]; };
}
const proj = (Pj, pts) => { const o = []; for (const p of pts) { const q = Pj(p); if (!q) return null; o.push(q); } return o; };
// a plate layer at a depth: 1 moves with the camera, less than 1 lags behind (far), more than 1 runs ahead (near)
function layer(g, cx, cy, z, d) { cam(g, 960 + (cx - 960) * d, 540 + (cy - 540) * d, 1 + (z - 1) * d); }
const WD = { wood: '#b98a58', woodSh: '#86603a', woodLt: '#d9b384', cream: '#fbf4e2', creamSh: '#e0d3b6', red: '#d9553f', redSh: '#a53c2c', teal: '#5f9f9a', tealSh: '#3f7772', gold: '#ffd36a' };
function slab(g, x0, y0, x1, y1, base, sh, o = {}) { cels(g, rough(rectP(x0, y0, x1, y1), o.rough ?? 1.3, o.seed ?? 5, 10), Object.assign({ base, sh, sw: o.sw ?? 7, L: LIGHT, line: P.ink, lw: o.lw ?? 2.6, seed: o.seed ?? 5 }, o)); }
const BLOCKS = [['#d9553f', '#a53c2c', 'A'], ['#5f9f9a', '#3f7772', 'B'], ['#e8b13a', '#c18626', 'C'], ['#7f9ad0', '#5a70a8', 'D']];
function blockP(g, x, y, sz, i, rot = 0, o = {}) {
  const [c, sh, ch] = BLOCKS[i % 4], h = sz / 2;
  cels(g, xf(rough(catmull([[-h, -h + 3], [-h + 3, -h], [h - 3, -h], [h, -h + 3], [h, h - 3], [h - 3, h], [-h + 3, h], [-h, h - 3]], true, 2), sz * 0.012, 3 + i, 8), mat(x, y, rot)), { base: c, sh, sw: sz * 0.12, L: LIGHT, line: o.line || P.ink, lw: Math.max(1.1, sz * 0.05), seed: 7 + i });
  if (sz > 16) txt(g, ch, x, y + sz * 0.03, sz * 0.62, '#fbf4e2', 0.95, { rot });
}
function ballP(g, x, y, R, rot = 0) {
  cels(g, ring(x, y, R, R, 26), { base: WD.red, sh: WD.redSh, sw: R * 0.22, L: LIGHT, line: P.ink, lw: Math.max(1.4, R * 0.07), seed: 3, after: gg => { gg.save(); gg.translate(x, y); gg.rotate(rot); fillPts(gg, catmull([[-R, -R * 0.2], [0, -R * 0.42], [R, -R * 0.2], [R, R * 0.2], [0, R * 0.02], [-R, R * 0.2]], true, 5), css(WD.cream)); gg.restore(); } });
}
function duckP(g, x, y, s) {
  const T = p => xf(p, mat(x, y, 0, s)), c = (pts, base, sh, seed, sw = 7) => cels(g, T(pts), { base, sh, sw: sw * s, L: LIGHT, line: P.ink, lw: Math.max(1.2, 2.6 * s), seed });
  c(catmull([[-62, -18], [-70, -52], [-30, -44], [10, -56], [52, -40], [56, -10], [20, 0], [-36, 0]], true, 5), '#f2c94c', '#cf9f2c', 3);
  c(catmull([[58, -66], [84, -62], [58, -52]], true, 5), '#e8793a', '#b9562a', 4, 3); c(ring(34, -74, 30, 28, 20), '#f2c94c', '#cf9f2c', 5);
  fillPts(g, T(ring(42, -80, 4.5, 5.5, 10)), '#2a1a14');
}
function spoonP(g, x, y, s, rot) {
  const T = p => xf(p, mat(x, y, rot, s));
  cels(g, T(rib(catmull([[0, 0], [40, -2], [84, 0]], false, 5), 1, 0, 1, () => 9)), { base: WD.woodLt, sh: WD.wood, sw: 3 * s, L: LIGHT, line: P.ink, lw: Math.max(1.1, 2 * s), seed: 3 });
  cels(g, T(ring(100, 0, 22, 15, 16)), { base: WD.woodLt, sh: WD.wood, sw: 4 * s, L: LIGHT, line: P.ink, lw: Math.max(1.1, 2.2 * s), seed: 4 });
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
// one piece of information: a small four-pointed light
function spark(g, x, y, R, col, a = 1, rot = 0) {
  if (a <= 0 || R <= 0.3) return; glowDot(g, x, y, R * 4.2, col, 0.45 * a);
  const p = []; for (let i = 0; i < 8; i++) { const an = rot + i / 8 * TAU, rr = i % 2 ? R * 0.42 : R * 1.25; p.push([x + Math.cos(an) * rr, y + Math.sin(an) * rr]); }
  fillPts(g, p, css(mixv(col, '#ffffff', 0.25), a)); fillPts(g, ring(x, y, R * 0.42, R * 0.42, 10), css('#fffdf2', a));
}
const SPK = ['#ffd36a', '#ffb58a', '#a8d8e8', '#f4a8b8', '#c8e6a0', '#fff0c4'];
// a paper card with lettering (the Korean puzzles); tick 0..1 draws a green tick beside it
const KR = '"Noto Serif CJK KR", "Noto Sans CJK KR", "NanumMyeongjo", serif';
function cardP(g, x, y, text, a, o = {}) {
  if (a <= 0) return; const size = o.size ?? 60; g.save(); g.font = `600 ${size}px ${o.font || KR}`; const w = g.measureText(text).width + size * 1.1, h = size * 1.7, k = E.out3(clamp(a));
  g.translate(x, y); g.rotate(o.rot ?? 0); g.scale(0.5 + 0.5 * k, 0.5 + 0.5 * k); g.globalAlpha = clamp(a * 2.5);
  cels(g, rough(rectP(-w / 2, -h / 2, w / 2, h / 2), 1.4, o.seed ?? 3, 12), { base: o.base || WD.cream, sh: WD.creamSh, sw: 6, L: LIGHT, line: P.ink, lw: 2.8, seed: o.seed ?? 3 });
  txt(g, text, 0, 4, size, '#2a1610', 1, { font: o.font || KR });
  if (o.tick > 0) { const d = densify([[w / 2 + 16, -4], [w / 2 + 34, 20], [w / 2 + 76, -36]], false, 5); ink(g, d.slice(0, Math.max(2, Math.round(d.length * clamp(o.tick)))), 12, { col: '#3f9f5a', t0: 0.05, t1: 0.2, min: 0.5, seed: 5 }); }
  g.restore();
}
function shelf(g, r, x, y, w, cols, n = 12) {
  slab(g, x - 14, y, x + w + 14, y + 16, WD.wood, WD.woodSh, { sw: 4, seed: x | 0 });
  let px = x;
  for (let i = 0; i < n && px < x + w - 20; i++) {
    const bw = 16 + r() * 24, bh = 70 + r() * 60, lean = r() < 0.15 ? 0.12 : (r() - 0.5) * 0.03, c = cols[Math.floor(r() * cols.length)];
    cels(g, xf(rectP(0, -bh, bw, 0), mat(px, y, lean)), { base: jit(c, r, 16), sh: mixv(c, '#20140e', 0.35), sw: 4, L: LIGHT, line: P.ink, lw: 1.8, seed: i });
    px += bw + (r() < 0.2 ? 26 * r() : 1);
  }
}
function windowP(g, r, w) {
  g.save(); g.beginPath(); g.rect(w.x, w.y, w.w, w.h); g.clip();
  g.save(); g.translate(w.x, w.y); paintSky(g, w.w, w.h, w.sky, r, { n: 260, var: 6 }); g.restore();
  if (w.paint) w.paint(g, r);
  g.restore();
  const fr = w.frame || '#f6ecd6', sh = mixv(fr, '#5a4a3a', 0.4), k = 16;
  const bar = (a, b, c, d, sd) => slab(g, a, b, c, d, fr, sh, { sw: 4, lw: 2.2, seed: sd, rough: 0.9 });
  bar(w.x + w.w / 2 - 6, w.y, w.x + w.w / 2 + 6, w.y + w.h, 1); bar(w.x, w.y + w.h * 0.4 - 6, w.x + w.w, w.y + w.h * 0.4 + 6, 2);
  bar(w.x - k, w.y - k, w.x + w.w + k, w.y, 3); bar(w.x - k, w.y, w.x, w.y + w.h, 4); bar(w.x + w.w, w.y, w.x + w.w + k, w.y + w.h, 5);
  bar(w.x - k - 14, w.y + w.h, w.x + w.w + k + 14, w.y + w.h + 24, 6);
}
function chalk(g, pts, w, prog = 1, col = '#f1eee2', seed = 5, a = 0.92) {
  if (prog <= 0) return; const d = pts.length < 8 ? densify(pts, false, 7) : pts, n = Math.max(2, Math.round(d.length * clamp(prog)));
  ink(g, d.slice(0, n), w, { col: css(col), seed, t0: 0.04, t1: 0.04, min: 0.6, jit: 0.5, jl: 9, a });
}
function chalkText(g, text, x, y, size, prog, col = '#f1eee2', a = 0.92) {
  if (prog <= 0) return; g.save(); g.font = `italic ${size}px Georgia, "Times New Roman", serif`; g.textAlign = 'left';
  const wd = g.measureText(text).width; g.beginPath(); g.rect(x - 10, y - size * 1.1, (wd + 20) * clamp(prog), size * 1.6); g.clip();
  g.fillStyle = css(col, a); g.fillText(text, x, y); g.restore();
}
// the giant mushroom: red cap with cream spots, pale gills, a stout stem. Base of the stem at (x, y).
function mushroomP(g, x, y, s) {
  const T = p => xf(p, mat(x, y, 0, s));
  cels(g, T(rough(catmull([[-96, 0], [-70, -120], [-56, -330], [56, -330], [72, -120], [100, 0], [0, 14]], true, 6), 2, 4, 14)), { base: '#f1e4c6', sh: '#cdbb94', sw: 26 * s, L: LIGHT, line: P.ink, lw: 3.4 * s, seed: 5,
    after: gg => { for (let i = 0; i < 9; i++) seam(gg, T([[-60 + i * 15, -20 - (i % 3) * 14], [-50 + i * 13, -300]]), 2 * s, '#b9a57c', 20 + i, 0.5); } });
  cels(g, T(catmull([[-380, -300], [-190, -262], [0, -252], [190, -262], [380, -300], [200, -330], [-200, -330]], true, 6)), { base: '#ead9b4', sh: '#bfa97c', sw: 16 * s, L: { lx: 0, ly: 1 }, line: P.ink, lw: 3 * s, seed: 6,
    after: gg => { for (let i = -11; i <= 11; i++) seam(gg, T([[i * 9, -258], [i * 32, -306]]), 2 * s, '#a8915e', 40 + i, 0.6); } });
  cels(g, T(rough(catmull([[-390, -300], [-360, -420], [-250, -540], [-90, -612], [70, -618], [240, -556], [356, -430], [392, -300], [200, -322], [0, -330], [-200, -322]], true, 6), 2.4, 8, 16)), { base: '#d9553f', sh: '#a53c2c', sw: 34 * s, rim: '#f08a6c', rw: 6 * s, L: LIGHT, line: P.ink, lw: 3.8 * s, seed: 7,
    after: gg => { for (const [sx, sy, sr] of [[-250, -430, 44], [-120, -540, 34], [40, -470, 52], [190, -520, 30], [270, -400, 40], [-40, -380, 28], [-330, -340, 22], [130, -370, 24]]) fillPts(gg, T(scallop(sx, sy, sr, sx | 0, 7, 0.8)), css('#f7ecd2')); } });
}
// icons for the seven steps of the paper's road map, drawn in a 100-unit box centred on (0, 0)
function stepIcon(g, i, x, y, s, a = 1) {
  const T = p => xf(p, mat(x, y, 0, s)), dk = '#2a1610', dot = (px, py, r, c) => fillPts(g, T(ring(px, py, r, r, 14)), css(c, a));
  g.save(); g.globalAlpha = a;
  if (i === 0) txt(g, 'Aa', x, y, 70 * s, dk, 1);
  if (i === 1) { for (const [px, py, c] of [[-22, -34, 0], [6, -44, 1], [24, -20, 2], [-4, -14, 3]]) dot(px, py, 8, SPK[c]); ink(g, T(catmull([[-40, 6], [-28, 38], [0, 46], [28, 38], [40, 6]], false, 6)), 8 * s, { col: dk, t0: 0.1, t1: 0.1, min: 0.5 }); }
  if (i === 2) for (const [px, py, c] of [[-30, 14, BOT.body], [30, 14, '#e8b13a'], [0, -22, '#e2674a']]) { cels(g, T(rough(rectP(px - 20, py - 16, px + 20, py + 16), 0.6, 3, 8)), { base: c, sh: mixv(c, '#000000', 0.25), sw: 3 * s, L: LIGHT, line: dk, lw: 2 * s, seed: px + 40 }); dot(px - 8, py - 2, 3.4, dk); dot(px + 8, py - 2, 3.4, dk); }
  if (i === 3) { const p = []; for (let k = 0; k < 10; k++) { const an = -Math.PI / 2 + k / 10 * TAU, rr = k % 2 ? 19 : 44; p.push([Math.cos(an) * rr, Math.sin(an) * rr]); } cels(g, T(p), { base: WD.gold, sh: '#e0a84a', sw: 5 * s, L: LIGHT, line: dk, lw: 2.4 * s, seed: 4 }); }
  if (i === 4) { g.globalAlpha = a * 0.85; fillPts(g, T(ring(-16, 0, 28)), css('#7f9ad0')); fillPts(g, T(ring(16, 0, 28)), css('#e8b13a', 0.8)); g.globalAlpha = a; inkLoop(g, T(ring(-16, 0, 28, 28, 24)), 2.4 * s, { col: dk }); inkLoop(g, T(ring(16, 0, 28, 28, 24)), 2.4 * s, { col: dk, seed: 5 }); }
  if (i === 5) { for (const [px, py, c] of [[-30, -36, 0], [-8, -40, 1], [14, -36, 2], [32, -40, 3], [-18, -22, 4], [8, -22, 5]]) dot(px, py, 6, SPK[c]); ink(g, T([[-40, -8], [-6, 18], [-6, 30]]), 6 * s, { col: dk, t0: 0.05, t1: 0.05, min: 0.7 }); ink(g, T([[40, -8], [6, 18], [6, 30]]), 6 * s, { col: dk, t0: 0.05, t1: 0.05, min: 0.7, seed: 4 }); dot(0, 42, 8, SPK[0]); }
  if (i === 6) { fillPts(g, T(ring(-4, 0, 34)), css('#f3e7b8')); fillPts(g, T(ring(12, -8, 30)), css(WD.cream)); inkLoop(g, T(catmull([[-4, -34], [-30, -22], [-38, 4], [-24, 28], [-2, 34], [20, 26], [2, 18], [-12, 0], [-8, -20]], true, 5)), 2.4 * s, { col: dk }); txt(g, 'z', x + 30 * s, y - 26 * s, 26 * s, dk, 1, { italic: true }); }
  g.restore();
}
const STEPS = ['language', 'collect', 'many learners', 'belief', 'compare', 'compress', 'sleep'];
