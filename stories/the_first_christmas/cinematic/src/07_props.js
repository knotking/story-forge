// ---------- helpers, animals, things and painted places for "The First Christmas" ----------
function slab(g, x0, y0, x1, y1, base, sh, o = {}) { cels(g, rough(rectP(x0, y0, x1, y1), o.rough ?? 1.3, o.seed ?? 5, 10), Object.assign({ base, sh, sw: o.sw ?? 7, L: LIGHT, line: P.ink, lw: o.lw ?? 2.6, seed: o.seed ?? 5 }, o)); }
const LINE = id => B.narration.find(n => Math.abs(n.t - CUE[id]) < 0.03) || { t: CUE[id], d: 4 };
const IDS = B.scenes.map(s => s.id);
const until = id => { const n = IDS[IDS.indexOf(id) + 1]; return n ? CUE[n] : DUR; };
const LN = (id, k = 1) => LINE(id + '-s' + k);                              // { t, d } of a scene's k-th line
const at = (id, k, f) => { const l = LN(id, k); return l.t + l.d * f; };    // the moment a fraction f of the way through that line
const walk = (t, rate = 1.7) => ({ stride: Math.sin(t * rate * Math.PI), bob: -4 * Math.abs(Math.sin(t * rate * Math.PI)) });
function glow(g, x, y, R, col, a) { if (a <= 0) return; const gr = g.createRadialGradient(x, y, 0, x, y, R); gr.addColorStop(0, css(col, a)); gr.addColorStop(0.35, css(col, a * 0.45)); gr.addColorStop(1, css(col, 0)); g.fillStyle = gr; g.fillRect(x - R, y - R, 2 * R, 2 * R); }
function tint(g, col, a) { if (a <= 0) return; g.fillStyle = css(col, a); g.fillRect(-600, -900, W + 1200, H + 1800); }
const gcels = (g, pts, base, sh, s, seed, ex) => cels(g, pts, Object.assign({ base, sh, sw: 8 * s, L: LIGHT, line: P.ink, lw: Math.max(1.2, 2.6 * s), seed }, ex));
const PLATES = {};
const plate = (key, fn) => PLATES[key] || (PLATES[key] = fn());
const NIGHTC = '#2a3a78';   // what the night does to colours

// ---------- the star: the film's recurring sign ----------
function greatStar(g, x, y, R, t, a = 1, o = {}) {
  if (a <= 0) return; const tw = 1 + 0.07 * Math.sin(t * 2.3) + 0.04 * Math.sin(t * 3.7 + 1);
  g.save(); g.globalCompositeOperation = 'screen';
  glow(g, x, y, R * 6 * tw, '#ffeebb', 0.42 * a); glow(g, x, y, R * 2.2, '#ffffff', 0.9 * a);
  if (o.beam) { const gr = g.createLinearGradient(0, y, 0, y + o.beam); gr.addColorStop(0, css('#fff6d8', 0.5 * a)); gr.addColorStop(1, css('#fff6d8', 0)); g.fillStyle = gr; path(g, [[x - R * 0.12, y], [x + R * 0.12, y], [x + R * (o.beamW ?? 1.6), y + o.beam], [x - R * (o.beamW ?? 1.6), y + o.beam]]); g.fill(); }
  const ray = (ang, len, w, al) => { const c = Math.cos(ang), s = Math.sin(ang); fillPts(g, [[x + c * len, y + s * len], [x - s * w, y + c * w], [x - c * len, y - s * len], [x + s * w, y - c * w]], css('#fffbe6', al * a)); };
  ray(Math.PI / 2, R * 3.4 * tw, R * 0.13, 0.95); ray(0, R * 2.3 * tw, R * 0.12, 0.95); ray(Math.PI / 4, R * 1.15, R * 0.09, 0.7); ray(-Math.PI / 4, R * 1.15, R * 0.09, 0.7);
  fillPts(g, ring(x, y, R * 0.26, R * 0.26, 16), css('#ffffff', a));
  g.restore();
}
function starField(g, r, n, x0, y0, w, h, a = 1) { for (let i = 0; i < n; i++) { const big = r() < 0.08; fillPts(g, ring(x0 + r() * w, y0 + r() * h, big ? 2.4 + r() * 1.4 : 0.8 + r() * 1.5, undefined, 8), css(r() < 0.3 ? '#ffe9c8' : '#f2f1ff', a * (0.3 + 0.7 * r()))); } }
// ---------- fire and small lights ----------
function fire(g, x, y, s, t, o = {}) {
  const tt = on2(t), fl = 0.5 + 0.5 * n1(tt * 7, 3);
  glow(g, x, y - 50 * s, 520 * s, '#ff9c3c', 0.34 + 0.08 * fl);
  for (const [a, b, sd] of [[[-70, 0], [50, -18], 1], [[70, 2], [-46, -20], 2], [[-30, 6], [34, 4], 3]]) gcels(g, xf(capsule(a, b, 22, 20), mat(x, y, 0, s)), '#5a3a26', '#32201a', s, sd);
  for (const [w, h, col, sd] of [[58, 150, '#e8622a', 1], [40, 108, '#f6a23a', 2], [22, 64, '#ffe9a0', 3]]) {
    const k = 0.8 + 0.35 * n1(tt * 8 + sd, sd), sw = 14 * n1(tt * 5 + sd * 3, sd + 4);
    fillPts(g, xf(catmull([[-w, -8], [-w * 0.8, -h * 0.42 * k], [sw - 6, -h * k], [sw + w * 0.28, -h * 0.6 * k], [w * 0.92, -h * 0.34 * k], [w, -8], [0, 4]], true, 5), mat(x, y - 10 * s, 0, s)), css(col));
  }
  for (let i = 0; i < 7; i++) { const u = (t * (0.35 + 0.2 * hash(i, 3)) + hash(i, 4)) % 1; fillPts(g, ring(x + (hash(i, 5) - 0.5) * 90 * s + 30 * s * Math.sin(u * 5 + i), y - (70 + 330 * u) * s, 2.6 * s * (1 - u) + 0.6), css('#ffd27a', 0.9 * (1 - u))); }
}
function flame(g, x, y, s, t, seed = 1) { const tt = on2(t), k = 1 + 0.16 * n1(tt * 9, seed), sw = 2.5 * s * n1(tt * 6, seed + 3);
  fillPts(g, catmull([[x - 7 * s, y], [x - 5 * s + sw, y - 16 * s * k], [x + sw * 2, y - 34 * s * k], [x + 5 * s + sw, y - 14 * s * k], [x + 7 * s, y], [x, y + 5 * s]], true, 5), css('#ffb84a'));
  fillPts(g, catmull([[x - 3.6 * s, y], [x + sw, y - 18 * s * k], [x + 3.6 * s, y], [x, y + 3 * s]], true, 5), css('#fff4c8')); }
function candle(g, x, y, s, t, o = {}) {   // (x, y) is the foot of the candle
  const h = (o.h ?? 90) * s; glow(g, x, y - h - 20 * s, (o.R ?? 420) * s, '#ffc46a', (o.a ?? 0.42) + 0.04 * n1(on2(t) * 8, 5));
  gcels(g, rough(rectP(x - 11 * s, y - h, x + 11 * s, y), 0.8, 3, 8), '#f6edd4', '#d4c49c', s, 3); gcels(g, ring(x, y, 26 * s, 7 * s, 14), '#9a7a3a', '#6a5020', s, 4);
  seam(g, [[x, y - h], [x, y - h - 8 * s]], 2 * s, P.ink, 2); flame(g, x, y - h - 8 * s, s, t, o.seed ?? 1);
}
function oilLamp(g, x, y, s, t) { glow(g, x, y - 20 * s, 300 * s, '#ffc46a', 0.4 + 0.04 * n1(on2(t) * 8, 9)); gcels(g, catmull([[x - 22 * s, y - 12 * s], [x + 16 * s, y - 14 * s], [x + 34 * s, y - 8 * s], [x + 16 * s, y], [x - 20 * s, y]], true, 4), '#b8743a', '#84501f', s, 3); flame(g, x + 32 * s, y - 10 * s, s * 0.8, t, 4); }
// ---------- a great book on a table; open 1 = lying open, 0 = shut ----------
function book(g, x, y, s, open = 1) {
  const T = p => xf(p, mat(x, y, 0, s));
  if (open <= 0.02) { gcels(g, T(rough([[-150, -52], [8, -58], [12, -6], [-146, 0]], 1, 3, 10)), '#7a3226', '#501c16', s, 2, { after: gg => { fillPts(gg, T([[-150, -16], [12, -22], [12, -6], [-146, 0]]), css('#efe6cc')); fillPts(gg, T(ring(-70, -36, 16, 10, 12)), css(GOLD)); } }); return; }
  gcels(g, T(rough([[-162, -18], [162, -18], [170, 8], [-170, 8]], 1, 3, 10)), '#7a3226', '#501c16', s, 2);
  gcels(g, T(catmull([[-154, -8], [-150, -34], [-70, -46], [0, -26], [0, 0], [-80, -12]], true, 5)), '#f3ead0', '#d2c6a2', s, 4, { after: gg => { for (let i = 0; i < 5; i++) seam(gg, T([[-136, -28 + i * 4.6], [-78, -36 + i * 5.4], [-14, -22 + i * 3.6]]), 1.4 * s, css('#6a5a48'), i, 0.7); fillPts(gg, T(rectP(-140, -36, -122, -22)), css(RED)); } });
  const a = (1 - open) * Math.PI, c = Math.cos(a), lift = 90 * Math.sin(a);
  const pg = [[0, -26 - lift * 0.2], [70 * c, -46 - lift], [150 * c, -34 - lift], [154 * c, -8 - lift * 0.9], [80 * c, -12 - lift * 0.5], [0, 0]];
  gcels(g, T(catmull(pg, true, 5)), c > 0 ? '#f3ead0' : '#7a3226', c > 0 ? '#d2c6a2' : '#501c16', s, 5, { after: gg => { if (c > 0.3) for (let i = 0; i < 5; i++) seam(gg, T([[14 * c, -22 + i * 3.6 - lift * 0.2], [78 * c, -36 + i * 5.4 - lift], [136 * c, -28 + i * 4.6 - lift]]), 1.4 * s, css('#6a5a48'), i + 9, 0.7); } });
}
// ---------- the manger: a feeding trough on crossed legs, full of straw. (x, y) is the ground under it; the child lies at y - 132 * s ----------
function manger(g, x, y, s) {
  const T = p => xf(p, mat(x, y, 0, s));
  for (const k of [-1, 1]) for (const d of [-1, 1]) gcels(g, T(capsule([k * 84 + d * 34, 0], [k * 84 - d * 30, -118], 16, 14)), '#8a5a34', '#5a3820', s, 3 + k + d);
  for (let i = 0; i < 26; i++) { const u = hash(i, 3) * 2 - 1; ink(g, T(catmull([[u * 100, -100], [u * 112 + 8 * Math.sin(i), -128 - 14 * hash(i, 4)], [u * 128 + 14 * Math.sin(i * 2), -138 - 26 * hash(i, 5)]], false, 3)), 4.2 * s, { col: css(i % 3 ? '#e6c66a' : '#c9a23e'), t0: 0.05, t1: 0.6, min: 0.3, seed: i }); }
  gcels(g, T(rough([[-128, -124], [128, -124], [104, -56], [-104, -56]], 1.4, 5, 10)), '#a8703e', '#74481f', s, 5, { sw: 10 * s, after: gg => { for (let i = 0; i < 3; i++) seam(gg, T([[-120 + i * 6, -106 + i * 18], [0, -104 + i * 18], [120 - i * 6, -106 + i * 18]]), 2.2 * s, css('#5a3820'), i + 2, 0.7); } });
  for (let i = 0; i < 12; i++) { const u = hash(i, 13) * 2 - 1; ink(g, T([[u * 110, -122], [u * 118 + 6, -104 + 16 * hash(i, 14)]]), 3.6 * s, { col: css('#e6c66a'), t0: 0.1, t1: 0.6, min: 0.3, seed: i + 30 }); }
}
// ---------- animals. Each faces right unless flipped; (x, y) is the ground under it ----------
function legs4(g, T, s, t, run, hips, hipY, len, base, sh, up, w = 22) {
  for (const [hx, k] of hips) { const sw = len * 0.2 * Math.sin(t * 5 + k) * run, knee = [hx + sw * 0.5, hipY + len * 0.5 + up], foot = [hx + sw, -4];
    gcels(g, T(capsule([hx, hipY + up], knee, w, w * 0.7)), base, sh, s, 5); gcels(g, T(capsule(knee, foot, w * 0.62, w * 0.5)), base, sh, s, 6); fillPts(g, T(ring(foot[0] + 2, -3, w * 0.42, w * 0.26, 8)), css('#3a2a24')); }
}
function donkey(g, x, y, s, t, o = {}) {
  const f = o.flip ? -1 : 1, lie = o.lie ? 104 : 0, T = p => xf(p, mat(x, y + lie * s, 0, s * f, s)), base = o.base || '#9c918a', sh = o.sh || '#6f6660', run = o.walk || 0, up = -4 * Math.abs(Math.sin(t * 5)) * run, hd = (o.head || 0) + up;
  ink(g, T(catmull([[-104, -196 + up], [-128, -150 + up], [-120, -96 + up]], false, 4)), 10 * s, { col: css(sh), t0: 0.05, t1: 0.3, min: 0.4 });
  if (!lie) legs4(g, T, s, t, run, [[-78, 0], [72, 1.6], [-58, 3.1], [88, 4.7]], -160, 160, base, sh, up);
  gcels(g, T(ring(0, -184 + up, 114, 54, 24)), base, sh, s, 7, { sw: 14 * s, after: gg => fillPts(gg, T(ring(10, -150 + up, 80, 26, 14)), css('#e6ddd0', 0.55)) });
  if (o.blanket) gcels(g, T(catmull([[-56, -240 + up], [50, -240 + up], [58, -160 + up], [-64, -160 + up]], true, 4)), o.blanket, mixv(o.blanket, '#000000', 0.3), s, 8);
  gcels(g, T(capsule([84, -196 + up], [138, -288 + hd], 54, 36)), base, sh, s, 9);
  for (const k of [0, 1]) gcels(g, T(catmull([[122 + k * 16, -312 + hd], [104 + k * 20 + (o.ear || 0) * 10, -390 + hd], [128 + k * 20 + (o.ear || 0) * 10, -394 + hd], [142 + k * 16, -318 + hd]], true, 4)), k ? base : sh, sh, s, 10 + k);
  gcels(g, T(catmull([[116, -316 + hd], [152, -324 + hd], [204, -266 + hd], [200, -238 + hd], [162, -240 + hd], [124, -268 + hd]], true, 5)), base, sh, s, 12);
  gcels(g, T(ring(192, -252 + hd, 21, 18, 14)), '#ebe2d4', '#c4b8a6', s, 13); fillPts(g, T(ring(200, -250 + hd, 2.6, 3.4, 8)), css(P.ink));
  if (o.blink) seam(g, T([[146, -292 + hd], [152, -289 + hd], [158, -292 + hd]]), 2.4 * s, P.ink, 14); else fillPts(g, T(ring(152, -292 + hd, 4.4, 5.4, 10)), css(P.ink));
  seam(g, T(catmull([[96, -230 + up], [112, -280 + hd], [124, -314 + hd]], false, 4)), 7 * s, css('#3a322e'), 15);
}
function ox(g, x, y, s, t, o = {}) {
  const f = o.flip ? -1 : 1, lie = o.lie ? 116 : 0, T = p => xf(p, mat(x, y + lie * s, 0, s * f, s)), base = o.base || '#a8744a', sh = o.sh || '#784e2e', hd = o.head || 0;
  ink(g, T(catmull([[-128, -220], [-150, -160], [-144, -90]], false, 4)), 9 * s, { col: css(sh), t0: 0.05, t1: 0.2, min: 0.5 });
  if (!lie) legs4(g, T, s, t, 0, [[-92, 0], [84, 1.6], [-70, 3.1], [102, 4.7]], -170, 170, base, sh, 0, 28);
  gcels(g, T(ring(0, -200, 136, 68, 26)), base, sh, s, 7, { sw: 16 * s, after: gg => fillPts(gg, T(ring(-30, -230, 50, 30, 14)), css('#e9dcc4', 0.5)) });
  gcels(g, T(capsule([96, -214], [142, -236 + hd], 84, 70)), base, sh, s, 8);
  for (const k of [0, 1]) ink(g, T(catmull([[128 + k * 44, -282 + hd], [112 + k * 78, -318 + hd], [126 + k * 60, -350 + hd]], false, 4)), 12 * s, { col: css('#efe6cc'), t0: 0.02, t1: 0.6, min: 0.3, seed: k });
  gcels(g, T(catmull([[116, -278 + hd], [178, -280 + hd], [204, -224 + hd], [192, -176 + hd], [148, -168 + hd], [118, -208 + hd]], true, 5)), base, sh, s, 9, { sw: 10 * s });
  gcels(g, T(ring(104, -262 + hd, 20, 11, 10)), base, sh, s, 10);
  gcels(g, T(ring(174, -192 + hd, 28, 22, 14)), '#ead0b8', '#c4a48a', s, 11); for (const k of [-1, 1]) fillPts(g, T(ring(174 + k * 10, -192 + hd, 3, 4, 8)), css(P.ink));
  if (o.blink) seam(g, T([[146, -238 + hd], [153, -235 + hd], [160, -238 + hd]]), 2.4 * s, P.ink, 14); else fillPts(g, T(ring(153, -238 + hd, 4.6, 5.6, 10)), css(P.ink));
}
function sheep(g, x, y, s, t, o = {}) {
  const f = o.flip ? -1 : 1, lie = o.lie ? 44 : 0, T = p => xf(p, mat(x, y + lie * s, 0, s * f, s)), wool = o.wool || '#f1ead8', sh = o.sh || '#c4baa2', face = o.face || '#4a3a34', hd = o.head || 0;
  if (!lie) for (const hx of [-36, -20, 26, 42]) ink(g, T([[hx, -50], [hx + (o.walk || 0) * 9 * Math.sin(t * 7 + hx), 0]]), 9 * s, { col: css(face), t0: 0, t1: 0.1, min: 0.7 });
  gcels(g, T(scallop(0, -84, 64, o.seed || 5, 9, 0.74)), wool, sh, s, 3, { sw: 12 * s });
  gcels(g, T(ring(34, -116 + hd, 12, 7, 10)), face, face, s, 4); gcels(g, T(ring(62, -104 + hd, 21, 25, 14)), face, mixv(face, '#000000', 0.3), s, 5);
  gcels(g, T(scallop(52, -128 + hd, 20, 9, 6, 0.8)), wool, sh, s, 6, { sw: 4 * s }); fillPts(g, T(ring(68, -108 + hd, 3, 3.6, 8)), css('#f6f1e2'));
}
// a camel: o.walk, o.cloth (saddle cloth colour), o.rider(x, y, s) draws who rides, given the ground point to pass to person(..., { sit: 'chair' })
function camel(g, x, y, s, t, o = {}) {
  const f = o.flip ? -1 : 1, T = p => xf(p, mat(x, y, 0, s * f, s)), base = o.base || '#d9b07a', sh = o.sh || '#a67e4c', run = o.walk || 0, up = -6 * Math.abs(Math.sin(t * 3.4)) * run, hd = up + 5 * Math.sin(t * 3.4) * run;
  const LG = (hx, k) => { const sw = 54 * Math.sin(t * 3.4 + k) * run, knee = [hx + sw * 0.45, -128 + up * 0.5], foot = [hx + sw, -4]; gcels(g, T(capsule([hx, -250 + up], knee, 28, 18)), k > 2 ? sh : base, sh, s, 5); gcels(g, T(capsule(knee, foot, 16, 13)), k > 2 ? sh : base, sh, s, 6); gcels(g, T(ring(foot[0] + 6, -4, 16, 8, 10)), sh, sh, s, 7); };
  LG(-70, 3.1); LG(104, 4.7);
  ink(g, T(catmull([[-136, -290 + up], [-160, -230 + up], [-152, -170 + up]], false, 4)), 8 * s, { col: css(sh), t0: 0.05, t1: 0.3, min: 0.4 });
  gcels(g, T(catmull([[-140, -280 + up], [-90, -330 + up], [-40, -400 + up], [30, -400 + up], [84, -326 + up], [136, -300 + up], [140, -244 + up], [60, -214 + up], [-70, -212 + up], [-134, -236 + up]], true, 5)), base, sh, s, 8, { sw: 16 * s });
  if (o.rider) { const p = T([[-6, -388 + up]])[0]; o.rider(p[0], p[1] + 122 * s * (o.riderS ?? 1), s * (o.riderS ?? 1)); }
  if (o.cloth) gcels(g, T(catmull([[-84, -372 + up], [0, -396 + up], [78, -366 + up], [92, -250 + up], [-98, -250 + up]], true, 4)), o.cloth, mixv(o.cloth, '#000000', 0.3), s, 9, { sw: 10 * s, after: gg => { fillPts(gg, T(rectP(-110, -272 + up, 100, -258 + up)), css(GOLD)); } });
  LG(-96, 0); LG(82, 1.6);
  gcels(g, T(rib(catmull([[104, -262 + up], [176, -280 + up], [208, -360 + hd], [214, -452 + hd]], false, 6), 1, 0, 1, u => lerp(64, 34, u))), base, sh, s, 10, { sw: 10 * s });
  gcels(g, T(ring(196, -486 + hd, 8, 12, 8)), base, sh, s, 11);
  gcels(g, T(catmull([[190, -474 + hd], [230, -482 + hd], [282, -452 + hd], [282, -428 + hd], [238, -420 + hd], [196, -432 + hd]], true, 5)), base, sh, s, 12);
  fillPts(g, T(ring(232, -458 + hd, 4, 5, 10)), css(P.ink)); seam(g, T([[262, -434 + hd], [280, -436 + hd]]), 2.2 * s, P.ink, 13);
  if (o.cloth) seam(g, T(catmull([[272, -430 + hd], [200, -380 + hd], [60, -372 + up]], false, 5)), 3 * s, css(RED), 14, 0.9);
}
// ---------- buildings and trees of Galilee and Judea ----------
const STONE = ['#ecd9b4', '#e2c89c', '#f2e2c2', '#d9bc8e'], STONEN = ['#5a6296', '#4e5688', '#646ca0', '#48507e'], OLIVE = ['#3e4c34', '#5e7048', '#8a9c68', '#b6c394'], OLIVEN = ['#1e2a48', '#2a3a5c', '#3e5074', '#56688c'];
// a flat-roofed stone house. (x, y) is its ground-left corner. o: col, night, lit (0..1 windows glow), door [u] (0..1 along the wall), stair, k (detail scale), awning
function house(g, x, y, w, h, r, o = {}) {
  const pal = o.night ? STONEN : STONE, c = o.col || pal[Math.floor(r() * pal.length)], sh = mixv(c, o.night ? '#1a1e44' : '#8a6444', 0.5), k = o.k || 1, dark = o.night ? '#161a36' : '#4a3226', lit = '#ffcf7a';
  slab(g, x, y - h, x + w, y + 6, c, sh, { sw: 12 * k, lw: 2.2 * k, seed: (x | 0) + 3 });
  for (let i = 0; i < w * h / 5200; i++) dab(g, x + r() * w, y - r() * h, 30 + r() * 60, 8 + r() * 12, (r() - 0.5) * 0.3, mixv(c, sh, 0.5 + 0.4 * r()), 0.16, r);
  for (let i = 0; i < 3; i++) { const cx = x + 10 + r() * (w - 20), cy = y - h * (0.15 + 0.7 * r()); seam(g, [[cx, cy], [cx + 8 * k, cy + 14 * k], [cx + 4 * k, cy + 30 * k]], 1.6 * k, css(sh), i, 0.6); }
  slab(g, x - 7 * k, y - h - 16 * k, x + w + 7 * k, y - h + 5 * k, mixv(c, '#ffffff', o.night ? 0.06 : 0.14), sh, { sw: 4 * k, lw: 2 * k, seed: (x | 0) + 9 });
  for (let i = 0; i < Math.floor(w / (46 * k)); i++) fillPts(g, rectP(x + 14 * k + i * 46 * k, y - h + 12 * k, x + 26 * k + i * 46 * k, y - h + 20 * k), css(dark, 0.7));
  const arch = (cx, by, aw, ah, col, al = 1) => { const p = [[cx - aw / 2, by]]; for (let i = 0; i <= 8; i++) { const a = Math.PI - i / 8 * Math.PI; p.push([cx + Math.cos(a) * aw / 2, by - ah + aw / 2 - Math.sin(a) * aw / 2]); } p.push([cx + aw / 2, by]); fillPts(g, p, css(col, al)); return p; };
  const nwin = Math.max(1, Math.floor(w / (90 * k)));
  for (let i = 0; i < nwin; i++) { const wx = x + w * (i + 0.5) / nwin + (r() - 0.5) * 16 * k, on = o.lit && r() < o.lit; if (on) glow(g, wx, y - h * 0.6, 60 * k, lit, 0.5); arch(wx, y - h * 0.6 + 16 * k, 20 * k, 34 * k, on ? lit : dark, on ? 1 : 0.85); }
  if (o.door !== false) { const dx = x + w * (o.door ?? (0.25 + 0.5 * r())), dl = o.doorLit; if (dl) glow(g, dx, y - 50 * k, 150 * k, lit, 0.6); const p = arch(dx, y + 4, 48 * k, 104 * k, dl ? lit : dark); if (!dl) inkLoop(g, densify(p, true, 8), 3 * k, { col: css(mixv(c, sh, 0.8)), seed: 2 }); }
  if (o.stair) { const sx = x + w, n = 6; for (let i = 0; i < n; i++) slab(g, sx - 4, y - (i + 1) * h / n * 0.8, sx + (n - i) * 17 * k, y - i * h / n * 0.8 + 2, mixv(c, sh, 0.25), sh, { sw: 3 * k, lw: 1.6 * k, seed: i + 11 }); }
  if (o.awning) { const ax = x + w * 0.5, ay = y - h * 0.42; for (const d of [-1, 1]) seam(g, [[ax + d * 62 * k, ay + 8 * k], [ax + d * 70 * k, y]], 4 * k, css('#5a3a24'), 3 + d); cels(g, [[ax - 70 * k, ay - 6 * k], [ax + 70 * k, ay - 6 * k], [ax + 78 * k, ay + 20 * k], [ax - 78 * k, ay + 20 * k]], { base: o.awning, sh: mixv(o.awning, '#000000', 0.25), sw: 5 * k, L: LIGHT, line: P.ink, lw: 2 * k, seed: 6, after: gg => { for (let i = -2; i <= 2; i++) fillPts(gg, rectP(ax + i * 30 * k - 6 * k, ay - 8 * k, ax + i * 30 * k + 6 * k, ay + 22 * k), css('#f3ead0', 0.8)); } }); }
}
function olive(g, x, y, h, r, o = {}) { tree(g, x, y, h, h * 0.085, o.night ? OLIVEN : OLIVE, r, Object.assign({ crownR: h * 0.46, lumps: 9, lean: (r() - 0.5) * 0.3, bark: o.night ? '#3a3a58' : '#7a6a58', barkDk: o.night ? '#1e1e36' : '#4a3e34', barkLt: o.night ? '#5a5a7c' : '#b0a08c', crownY: 0.84, limbs: 4 }, o)); }
function palm(g, x, y, h, r, o = {}) {
  const lean = (o.lean ?? 0.12) * h, top = [x + lean, y - h], bark = o.night ? '#3a3654' : '#8a6a48', dk = o.night ? '#1e1c34' : '#5a3e28', pal = o.night ? OLIVEN : ['#2e4a2a', '#48682e', '#6e8c3c', '#a6ba62'];
  const tr = rib(catmull([[x, y], [x + lean * 0.3, y - h * 0.4], [x + lean * 0.8, y - h * 0.8], top], false, 6), 1, 0, 1, u => lerp(h * 0.07, h * 0.04, u));
  cels(g, tr, { base: bark, sh: dk, sw: h * 0.02, L: LIGHT, line: P.ink, lw: 1.8, seed: 3 });
  for (let i = 0; i < 9; i++) { const a = -Math.PI / 2 + (i - 4) * 0.42 + (r() - 0.5) * 0.2, len = h * (0.34 + 0.12 * r()), mid = [top[0] + Math.cos(a) * len * 0.55, top[1] + Math.sin(a) * len * 0.55 - len * 0.12], end = [top[0] + Math.cos(a) * len, top[1] + Math.sin(a) * len * 0.6 + len * 0.3];
    fillPts(g, rib(catmull([top, mid, end], false, 6), h * 0.075, 0.1, 0.7), css(pal[i % 3]));
    for (let k = 0; k < 6; k++) { const u = 0.2 + k * 0.13, p = [lerp(top[0], end[0], u) + (mid[0] - (top[0] + end[0]) / 2) * 4 * u * (1 - u), lerp(top[1], end[1], u) + (mid[1] - (top[1] + end[1]) / 2) * 4 * u * (1 - u)]; ink(g, [p, [p[0] + (r() - 0.5) * 10, p[1] + h * 0.07]], 3, { col: css(pal[(i + k) % 4]), t0: 0.05, t1: 0.7, min: 0.2, seed: k + i * 7, a: 0.9 }); } }
}
function well(g, x, y, s) {
  const T = p => xf(p, mat(x, y, 0, s));
  for (const k of [-1, 1]) gcels(g, T(rough(rectP(k * 86 - 9, -250, k * 86 + 9, -60), 1, 3 + k, 10)), '#8a6240', '#5a3c24', s, 3 + k);
  gcels(g, T(rough(rectP(-106, -262, 106, -244), 1, 5, 10)), '#8a6240', '#5a3c24', s, 5); seam(g, T([[0, -244], [2, -150]]), 3 * s, css('#d9c8a0'), 4);
  gcels(g, T(catmull([[-22, -150], [22, -150], [18, -112], [-18, -112]], true, 3)), '#a87a4a', '#74502a', s, 6);
  gcels(g, T(rough(catmull([[-110, -84], [110, -84], [118, 0], [-118, 0]], true, 4), 2, 7, 10)), '#d9c8ac', '#a8947a', s, 7, { sw: 14 * s, after: gg => { for (let i = 0; i < 3; i++) seam(gg, T([[-112, -62 + i * 22], [0, -58 + i * 22], [112, -62 + i * 22]]), 2 * s, css('#8a765e'), i, 0.7); for (let i = 0; i < 7; i++) seam(gg, T([[-96 + i * 32 + (i % 2) * 10, -84 + (i % 3) * 22], [-96 + i * 32 + (i % 2) * 10, -62 + (i % 3) * 22]]), 2 * s, css('#8a765e'), i + 5, 0.7); } });
  gcels(g, T(ring(0, -84, 110, 20, 22)), '#e9dcc4', '#b4a288', s, 8, { after: gg => fillPts(gg, T(ring(0, -82, 84, 12, 20)), css('#3a4a5a')) });
}
function jar(g, x, y, s, col = '#c8804a') { gcels(g, xf(catmull([[-14, -64], [14, -64], [18, -52], [30, -30], [24, -4], [0, 2], [-24, -4], [-30, -30], [-18, -52]], true, 5), mat(x, y, 0, s)), col, mixv(col, '#000000', 0.3), s, 3, { after: gg => seam(gg, xf([[-28, -34], [0, -30], [28, -34]], mat(x, y, 0, s)), 2.4 * s, css('#f3ead0'), 2, 0.8) }); }
function bird(g, x, y, s, flap, col) { ink(g, catmull([[x - s, y - s * 0.5 * flap], [x - s * 0.4, y - s * 0.2], [x, y], [x + s * 0.4, y - s * 0.2], [x + s, y - s * 0.5 * flap]], false, 4), s * 0.16, { col, t0: 0.3, t1: 0.3, min: 0.2 }); }
function snow(g, t, n, seed, a = 0.9) { for (let i = 0; i < n; i++) { const h1 = hash(i, seed), h2 = hash(i, seed + 1), h3 = hash(i, seed + 2), sp = 60 + 80 * h3; const x = ((h1 * 2200 + 40 * Math.sin(t * 0.6 + i) + t * 14) % 2200 + 2200) % 2200 - 140, y = ((h2 * 1300 + t * sp) % 1300) - 110; fillPts(g, ring(x, y, 1.6 + 3.4 * h3, undefined, 8), css('#ffffff', a * (0.45 + 0.55 * h3))); } }

// ---------- painted places ----------
const DAY = [[0, '#6aa2cc'], [420, '#b4d2dc'], [760, '#f4e6c2']], DUSK = [[0, '#3e4488'], [260, '#8a66a0'], [500, '#e6957a'], [700, '#f8cf96']], NIGHT = [[0, '#121840'], [420, '#222e68'], [840, '#46488a']];
const CLOUDW = { sh: '#b08a94', mid: '#e6c4b0', lit: '#fbe6c8', hi: '#fff6e0', base: '#9a8098' }, CLOUD = { sh: '#a8b4c8', mid: '#e2e4e2', lit: '#fbf3e4', hi: '#ffffff', base: '#98a6ba' };
// open land under a painted sky. o: gy (ground line), stars, clouds, back(g, r) behind the ground, front(g, r) on it, grass, top (extra sky above the frame)
function landPlate(seed, sky, ground, o = {}) {
  const r = RNG(seed), top = o.top || 0;
  return makePlate(-80, -60 - top, 2240, 1200 + top, 1.25, g => {
    g.save(); g.translate(-80, -60 - top); paintSky(g, 2240, 900 + top, sky.map(([y, c]) => [y * (900 + top) / 900, c]), r, { n: 1500 + top * 2, var: 6 }); g.restore();
    if (o.stars) starField(g, r, o.stars === true ? 260 : o.stars, -80, -60 - top, 2240, 800 + top);
    if (o.clouds) { cumulus(g, 420, 250, 520, 110, o.clouds, r, { n: 6, front: 0 }); cumulus(g, 1620, 200, 440, 90, o.clouds, r, { n: 5 }); cumulus(g, 1020, 120, 300, 60, o.clouds, r, { n: 4 }); }
    if (o.back) o.back(g, r);
    const gy = o.gy || 820, gtop = o.gtop || (x => gy + 12 * Math.sin(x / 280 + seed)), pts = [[-80, 1140]]; for (let x = -80; x <= 2160; x += 20) pts.push([x, gtop(x)]); pts.push([2160, 1140]);
    paintRegion(g, pts, ground[1], r, { size: 16, dens: 2.2, stretch: 2.6, a: 0.3, colAt: (x, y, rr) => jit(stopsAt([[gy, ground[0]], [gy + 140, ground[1]], [1140, ground[2]]], y), rr, 10) });
    if (o.grass) blades(g, -80, 2160, gtop, o.grassN || 500, r, o.grass, 14, { depth: 280, a: 0.6 });
    if (o.front) o.front(g, r);
    paperOver(g, 2240, 1200 + top, 0.3);
  });
}
function ridge(g, r, y, amp, wl, cols, ph = 0, bottom = 1140) {
  const pts = [[-80, bottom]]; for (let x = -80; x <= 2160; x += 20) pts.push([x, y - amp * (0.5 + 0.5 * Math.sin(x / wl + ph)) * (0.7 + 0.3 * fbm(x / 160, ph, 5, 2)) - amp * 0.25 * Math.sin(x / (wl * 0.31) + ph * 3)]); pts.push([2160, bottom]);
  paintRegion(g, pts, cols[0], r, { size: 16, dens: 1.8, stretch: 3, a: 0.3, cols });
}
function pathRegion(g, r, pts, col, cols) { paintRegion(g, catmull(pts, true, 6), col, r, { size: 14, dens: 2, stretch: 3.4, a: 0.3, cols }); }
// a row of houses stepping along a line; returns nothing. o as for house
function town(g, r, x0, x1, y, o = {}) { for (let x = x0; x < x1;) { const w = (90 + r() * 120) * (o.k || 1), h = (90 + r() * 110) * (o.k || 1) * (o.hk || 1); house(g, x, y + r() * 6, w, h, r, Object.assign({ stair: r() < 0.2, door: r() < 0.7 ? undefined : false }, o)); x += w + (r() < 0.3 ? 10 + r() * 30 * (o.k || 1) : -6); } }

// Nazareth in warm daylight: hills, flat-roofed stone houses climbing a slope, olive trees, a well in the square
const P_naz = () => plate('naz', () => landPlate(11, DAY, ['#e9d6a6', '#dcc48c', '#c4a66e'], { gy: 800, clouds: CLOUD,
  back: (g, r) => { glow(g, 1500, 520, 600, '#fff2c8', 0.7); ridge(g, r, 600, 150, 420, ['#b8b4a0', '#c4c0a8', '#a8a694'], 1); ridge(g, r, 680, 90, 260, ['#b4b07e', '#c2bc88', '#a29e6e'], 4);
    for (let i = 0; i < 9; i++) olive(g, -40 + i * 250 + r() * 80, 700 + r() * 40, 110 + r() * 50, r);
    town(g, r, -60, 760, 742, { k: 0.62 }); town(g, r, 1240, 2200, 748, { k: 0.66 }); town(g, r, -80, 520, 810, { k: 0.95, awning: undefined }); house(g, 1500, 812, 300, 250, r, { stair: true, door: 0.3, awning: '#b8473c' }); house(g, 1830, 816, 260, 200, r, { door: 0.6 }); },
  front: (g, r) => { pathRegion(g, r, [[700, 820], [1220, 820], [1500, 1140], [520, 1140]], '#ecdcb4', ['#ecdcb4', '#e2d0a2', '#f2e4c2']);
    olive(g, 1310, 850, 330, r, { line: P.ink }); olive(g, 330, 880, 420, r, { line: P.ink }); for (let i = 0; i < 40; i++) dab(g, -40 + r() * 2200, 860 + r() * 260, 20 + r() * 40, 5 + r() * 6, (r() - 0.5) * 0.3, r() < 0.5 ? '#b89a62' : '#f2e4c2', 0.4, r);
    for (let i = 0; i < 14; i++) { const x = -40 + r() * 2200, y = 880 + r() * 220; for (let k = 0; k < 5; k++) ink(g, [[x + k * 5, y], [x + k * 7 - 10, y - 16 - r() * 16]], 3, { col: css('#8a9a52'), t0: 0, t1: 0.8, min: 0.2, seed: k + i }); } } }));
// a room of plaster and beams with a window and a door. kind: 'home' (Mary's house, by day) or 'shop' (Joseph's workshop)
function roomPlate(seed, kind) {
  const r = RNG(seed), fy = 850, wall = kind === 'shop' ? '#d9bf92' : '#ead6ae';
  return makePlate(-80, -60, 2240, 1200, 1.25, g => {
    paintRegion(g, rectP(-80, -60, 2160, fy), wall, r, { size: 54, dens: 1.2, a: 0.2, cols: [wall, mixv(wall, '#ffffff', 0.12), mixv(wall, '#a8784a', 0.14)], ang: 1.2, angVar: 1.6, stretch: 2.4 });
    for (let i = 0; i < 40; i++) dab(g, -80 + r() * 2240, -60 + r() * 200, 240 + r() * 300, 50 + r() * 60, (r() - 0.5) * 0.2, '#6a4a34', 0.06, r);
    // window on the left wall, door on the right
    const win = kind === 'shop' ? [1380, 250, 250, 300] : [300, 220, 260, 320], arch = [[win[0], win[1] + win[3]]]; for (let i = 0; i <= 12; i++) { const a = Math.PI - i / 12 * Math.PI; arch.push([win[0] + win[2] / 2 + Math.cos(a) * win[2] / 2, win[1] + win[2] / 2 - Math.sin(a) * win[2] / 2]); } arch.push([win[0] + win[2], win[1] + win[3]]);
    g.save(); path(g, arch); g.clip(); g.save(); g.translate(win[0], win[1] - 20); paintSky(g, win[2], win[3] + 40, [[0, '#7fb0d8'], [200, '#c4dce0'], [340, '#f4e6c2']], r, { n: 120, var: 6 }); g.restore(); ridge(g, r, win[1] + win[3] - 30, 60, 90, ['#b4b07e', '#c2bc88'], 3, win[1] + win[3] + 10); olive(g, win[0] + win[2] * 0.7, win[1] + win[3] + 6, 150, r); g.restore();
    inkLoop(g, densify(arch, true, 12), 14, { col: css(mixv(wall, '#7a5434', 0.5)), seed: 3 }); slab(g, win[0] - 26, win[1] + win[3] - 6, win[0] + win[2] + 26, win[1] + win[3] + 22, mixv(wall, '#ffffff', 0.15), mixv(wall, '#7a5434', 0.4), { sw: 5, seed: 4 });
    g.save(); g.globalCompositeOperation = 'soft-light'; const sx = kind === 'shop' ? -1 : 1; fillPts(g, [[win[0], win[1] + 60], [win[0] + win[2], win[1] + 60], [win[0] + win[2] + sx * 620, 1140], [win[0] + sx * 380, 1140]], css(P.sun, 0.5)); g.restore();
    for (let i = 0; i < 6; i++) slab(g, -80 + i * 400 + r() * 30, -60, 0 + i * 400 + r() * 30, -4, '#7a5434', '#4e321e', { sw: 6, seed: i + 20 });
    paintRegion(g, rectP(-80, fy, 2160, 1140), '#c8a678', r, { size: 44, dens: 1.5, a: 0.3, cols: ['#c8a678', '#d6b688', '#b89668'], stretch: 4.5, angVar: 0.08 });
    seam(g, [[-80, fy], [900, fy + 2], [2160, fy]], 4, css('#8a6444'), 3, 0.7);
    if (kind === 'home') {
      const dp = [[1560, fy]]; for (let i = 0; i <= 10; i++) { const a = Math.PI - i / 10 * Math.PI; dp.push([1690 + Math.cos(a) * 130, 420 - Math.sin(a) * 110]); } dp.push([1820, fy]);
      g.save(); path(g, dp); g.clip(); g.save(); g.translate(1560, 300); paintSky(g, 260, 560, [[0, '#8fb8d8'], [300, '#f4e6c2'], [560, '#ecdcb4']], r, { n: 120, var: 6 }); g.restore(); house(g, 1600, 760, 150, 130, r, { k: 0.6 }); paintRegion(g, rectP(1560, 760, 1820, fy), '#e2d0a2', r, { size: 14, a: 0.3 }); g.restore();
      inkLoop(g, densify(dp, true, 12), 16, { col: css('#9a7450'), seed: 5 });
      slab(g, 640, 700, 1010, 726, '#9a6e44', '#6a4628', { sw: 6, seed: 7 }); for (const x of [660, 980]) slab(g, x - 9, 724, x + 9, fy + 10, '#8a6038', '#5e3e22', { sw: 4, seed: x });
      jar(g, 1300, fy + 24, 1.7, '#c8804a'); jar(g, 1400, fy + 40, 1.2, '#b86a3a'); jar(g, 720, 700, 0.9, '#d9a060'); gcels(g, ring(880, 690, 54, 12, 16), '#d9c08a', '#a88e5a', 1, 9); for (let i = 0; i < 4; i++) gcels(g, ring(850 + i * 20, 680 - (i % 2) * 6, 15, 11, 12), '#c88a3a', '#96601f', 1, 10 + i);
      slab(g, 60, 560, 220, fy + 6, '#a87a4c', '#74502c', { sw: 8, seed: 31 }); for (let i = 0; i < 9; i++) seam(g, [[74 + i * 16, 570], [74 + i * 16, fy]], 2, css('#f3ead0'), i, 0.8);      // a loom
    } else {
      for (const [x, y, k] of [[250, 300, 0], [370, 280, 1], [480, 310, 2]]) { seam(g, [[x, y], [x + 4, y + 150]], 9, css('#7a5434'), k + 3); if (k === 0) gcels(g, rectP(x - 34, y - 14, x + 38, y + 30), '#8e9298', '#5e6268', 1, 5); if (k === 1) gcels(g, [[x - 50, y + 4], [x + 60, y - 6], [x + 60, y + 20], [x - 50, y + 40]], '#8e9298', '#5e6268', 1, 6); if (k === 2) gcels(g, ring(x + 2, y, 26, 20, 12), '#7a5434', '#4e321e', 1, 7); }
      slab(g, 210, 244, 540, 262, '#7a5434', '#4e321e', { sw: 4, seed: 9 });
      for (let i = 0; i < 6; i++) slab(g, 1700 + i * 34, 300 - i * 16 + r() * 20, 1728 + i * 34, fy + 8, i % 2 ? '#d9b07a' : '#c89a5e', '#96703c', { sw: 6, seed: i + 40, rough: 2 });
      for (let i = 0; i < 60; i++) { const x = 500 + r() * 900, y = fy + 20 + r() * 150; ink(g, catmull([[x, y], [x + 10, y - 9], [x + 22, y - 2], [x + 16, y + 6]], false, 4), 3.4, { col: css(r() < 0.5 ? '#f0d8a4' : '#d9b87a'), t0: 0.1, t1: 0.4, min: 0.3, seed: i }); }
      gcels(g, rough(rectP(60, 600, 200, fy + 8), 2, 3, 10), '#a87a4c', '#74502c', 1, 44); gcels(g, ring(130, 600, 74, 16, 16), '#b88a54', '#84582c', 1, 45);
    }
    paperOver(g, 2240, 1200, 0.3);
  });
}
const P_home = () => plate('home', () => roomPlate(21, 'home')), P_shop = () => plate('shop', () => roomPlate(31, 'shop'));
// the long road south at dusk
const roadY = x => 842 + 26 * Math.sin(x / 360 + 0.6);
const P_road = () => plate('road', () => landPlate(41, DUSK, ['#c89a74', '#a87a62', '#7a5a5a'], { gy: 800, clouds: CLOUDW, stars: 40,
  back: (g, r) => { glow(g, 420, 640, 640, '#ffd9a0', 0.85); ridge(g, r, 560, 190, 520, ['#8a6a92', '#9a78a0', '#7a5e86'], 2); ridge(g, r, 660, 120, 330, ['#9a6e7e', '#aa7c86', '#8a6272'], 5);
    town(g, r, 1500, 1900, 640, { k: 0.3, lit: 0.6, col: '#b08a8a' }); for (let i = 0; i < 7; i++) { const x = 60 + i * 310 + r() * 100; palm(g, x, 760 + r() * 30, 150 + r() * 90, r, { lean: (r() - 0.5) * 0.3 }); } },
  front: (g, r) => { const p = [[-80, 1010]]; for (let x = -80; x <= 2160; x += 40) p.push([x, roadY(x) - 6 - (x > 1500 ? (x - 1500) * 0.12 : 0)]); for (let x = 2160; x >= -80; x -= 40) p.push([x, roadY(x) + 90 + (x < 600 ? (600 - x) * 0.1 : 0)]);
    paintRegion(g, p, '#e2b88e', r, { size: 14, dens: 2.2, stretch: 4, a: 0.3, cols: ['#e2b88e', '#d4a67e', '#eec89c'] });
    for (let i = 0; i < 40; i++) { const x = -40 + r() * 2200; fillPts(g, ring(x, roadY(x) + 100 + r() * 180, 6 + r() * 12, 4 + r() * 5, 8), css(r() < 0.5 ? '#8a6258' : '#b88a70', 0.8)); }
    for (let i = 0; i < 18; i++) { const x = -40 + r() * 2200, y = roadY(x) + 110 + r() * 170; for (let k = 0; k < 5; k++) ink(g, [[x + k * 5, y], [x + k * 7 - 10, y - 16 - r() * 22]], 3, { col: css('#7a6a4a'), t0: 0, t1: 0.8, min: 0.2, seed: k + i }); } } }));
// Bethlehem at night: a crowded street, and the inn with its lit doorway (the door is at x 1290, the ground at y 850)
const P_beth = () => plate('beth', () => landPlate(51, NIGHT, ['#565a8e', '#484c7e', '#363a66'], { gy: 846, stars: 200, gtop: () => 846,
  back: (g, r) => { ridge(g, r, 700, 90, 400, ['#2a3266', '#323a70', '#262e5e'], 3); town(g, r, -80, 2200, 770, { k: 0.6, night: true, lit: 0.55 }); palm(g, 520, 800, 330, r, { night: true }); palm(g, 1820, 790, 280, r, { night: true, lean: -0.1 });
    house(g, -60, 850, 420, 330, r, { night: true, lit: 0.7, door: 0.62, stair: true }); house(g, 400, 850, 330, 250, r, { night: true, lit: 0.8, door: 0.3, awning: '#8a4a5a' });
    house(g, 1040, 852, 560, 400, r, { night: true, lit: 1, door: false, col: '#6a6696' }); house(g, 1650, 850, 420, 300, r, { night: true, lit: 0.6, door: 0.4 });
    glow(g, 1290, 720, 420, '#ffcf7a', 0.75); const dp = [[1200, 852]]; for (let i = 0; i <= 10; i++) { const a = Math.PI - i / 10 * Math.PI; dp.push([1290 + Math.cos(a) * 90, 650 - Math.sin(a) * 84]); } dp.push([1380, 852]);
    g.save(); path(g, dp); g.fillStyle = css('#ffd88a'); g.fill(); g.clip(); fillPts(g, rectP(1200, 560, 1380, 700), css('#f2b85e')); for (let i = 0; i < 12; i++) dab(g, 1200 + r() * 180, 570 + r() * 280, 60, 20, 0, '#fff0c0', 0.25, r); g.restore();
    inkLoop(g, densify(dp, true, 10), 14, { col: css('#8a7aa8'), seed: 3 }); for (const d of [-1, 1]) { seam(g, [[1290 + d * 132, 540], [1290 + d * 132, 566]], 3, P.ink, 3 + d); gcels(g, ring(1290 + d * 132, 580, 13, 16, 10), '#ffd88a', '#e6a84a', 1, 5 + d); glow(g, 1290 + d * 132, 580, 90, '#ffcf7a', 0.6); } },
  front: (g, r) => { for (let i = 0; i < 70; i++) { const x = -60 + r() * 2200, y = 866 + r() * 250; seam(g, [[x, y], [x + 50 + r() * 60, y + 2]], 2, css('#2a2e58'), i, 0.5); }
    g.save(); g.globalCompositeOperation = 'soft-light'; fillPts(g, [[1200, 852], [1380, 852], [1560, 1140], [1020, 1140]], css('#ffcf7a', 0.7)); g.restore(); } }));
// the stable: a rough shelter, lit amber from inside. stableAt = where it stands in the wide plate
function stableBack(g, r, x, y, s) {
  const wall = rectP(x - 400 * s, y - 420 * s, x + 400 * s, y + 6 * s);
  paintRegion(g, wall, '#7a4a26', r, { size: 30 * s, dens: 1.6, a: 0.34, stretch: 2.2, ang: 1.57, angVar: 0.2, colAt: (px, py, rr) => jit(mixv('#f0a850', '#5e3620', clamp(Math.hypot(px - x, (py - (y - 170 * s)) * 1.3) / (430 * s))), rr, 12) });
  for (let i = -5; i <= 5; i++) seam(g, [[x + i * 76 * s, y - 420 * s], [x + i * 76 * s + 3, y]], 2.6 * s, css('#4a2a16'), i + 9, 0.5);
  paintRegion(g, catmull([[x - 430 * s, y - 20 * s], [x, y - 36 * s], [x + 430 * s, y - 20 * s], [x + 470 * s, y + 50 * s], [x, y + 64 * s], [x - 470 * s, y + 50 * s]], true, 5), '#d9b45a', r, { size: 14 * s, dens: 2.4, a: 0.4, stretch: 3, cols: ['#d9b45a', '#e6c66a', '#c09a42', '#f0d88a'] });
  for (let i = 0; i < 90; i++) { const px = x + (r() * 2 - 1) * 440 * s, py = y - 20 * s + r() * 70 * s; ink(g, [[px, py], [px + (r() - 0.5) * 50 * s, py - (6 + r() * 16) * s]], 3 * s, { col: css(r() < 0.5 ? '#f0d88a' : '#b08a3a'), t0: 0.1, t1: 0.6, min: 0.3, seed: i }); }
}
function stableFront(g, r, x, y, s) {
  for (const k of [-1, 1]) slab(g, x + k * 400 * s - 20 * s, y - 440 * s, x + k * 400 * s + 20 * s, y + 10 * s, '#7a5232', '#4a2e1a', { sw: 8 * s, lw: 2.6 * s, seed: 5 + k, rough: 2.4 });
  for (const k of [-1, 1]) gcels(g, capsule([x + k * 398 * s, y - 330 * s], [x + k * 300 * s, y - 432 * s], 22 * s, 20 * s), '#6e4a2c', '#42281a', s, 8 + k);
  slab(g, x - 450 * s, y - 452 * s, x + 450 * s, y - 420 * s, '#7a5232', '#4a2e1a', { sw: 6 * s, lw: 2.6 * s, seed: 9, rough: 2 });
  const roof = [[x - 500 * s, y - 440 * s], [x - 380 * s, y - 540 * s], [x + 60 * s, y - 610 * s], [x + 420 * s, y - 548 * s], [x + 510 * s, y - 440 * s]];
  cels(g, rough(catmull(roof, true, 5), 5 * s, 3, 10), { base: '#b89a56', sh: '#806a36', sw: 18 * s, L: LIGHT, line: P.ink, lw: 2.6 * s, seed: 3, after: gg => { for (let i = 0; i < 46; i++) { const px = x + (r() * 2 - 1) * 470 * s, py = y - (450 + r() * 130) * s; ink(gg, [[px, py], [px + (r() - 0.5) * 20 * s, py + (30 + r() * 30) * s]], 3.4 * s, { col: css(r() < 0.5 ? '#d9c078' : '#6e5a2e'), t0: 0.1, t1: 0.6, min: 0.3, seed: i, a: 0.8 }); } } });
  for (let i = 0; i < 30; i++) { const px = x + (r() * 2 - 1) * 480 * s; ink(g, [[px, y - 444 * s], [px + (r() - 0.5) * 12 * s, y - (410 - r() * 24) * s]], 3.4 * s, { col: css('#c8ae66'), t0: 0.05, t1: 0.7, min: 0.3, seed: i + 60 }); }
}
const STB = { x: 960, y: 880, s: 0.92, star: [960, 130] };
const P_stableW = () => plate('stableW', () => landPlate(61, NIGHT, ['#4e5488', '#42487a', '#323664'], { gy: 850, stars: 300, top: 300,
  back: (g, r) => { ridge(g, r, 700, 120, 460, ['#283064', '#30386e', '#242c5c'], 2); ridge(g, r, 770, 70, 300, ['#2e3668', '#363e72', '#2a3260'], 6); town(g, r, -80, 500, 790, { k: 0.5, night: true, lit: 0.6 }); town(g, r, 1500, 2200, 800, { k: 0.56, night: true, lit: 0.6 });
    palm(g, 330, 860, 430, r, { night: true }); palm(g, 1640, 850, 380, r, { night: true, lean: -0.12 }); olive(g, 1810, 880, 300, r, { night: true }); },
  front: (g, r) => { glow(g, STB.x, STB.y - 150, 820, '#ffb860', 0.4); stableBack(g, r, STB.x, STB.y, STB.s); stableFront(g, r, STB.x, STB.y, STB.s);
    g.save(); g.globalCompositeOperation = 'soft-light'; fillPts(g, catmull([[STB.x - 420, STB.y + 20], [STB.x + 420, STB.y + 20], [STB.x + 640, 1140], [STB.x - 640, 1140]], true, 5), css('#ffc46a', 0.75)); g.restore();
    for (let i = 0; i < 30; i++) { const x = -40 + r() * 2200; if (Math.abs(x - 960) < 520) continue; const y = 900 + r() * 200; for (let k = 0; k < 5; k++) ink(g, [[x + k * 5, y], [x + k * 7 - 10, y - 14 - r() * 20]], 3, { col: css('#56689a'), t0: 0, t1: 0.8, min: 0.2, seed: k + i }); } } }));
// inside the stable: warm boards and straw, a gap in the wall at upper left where the night and the star look in (the gap's middle is 330, 250)
const P_stableIn = () => plate('stableIn', () => { const r = RNG(71); return makePlate(-80, -60, 2240, 1200, 1.25, g => {
  paintRegion(g, rectP(-80, -60, 2160, 900), '#7a4a26', r, { size: 44, dens: 1.5, a: 0.34, stretch: 2.6, ang: 1.57, angVar: 0.14, colAt: (px, py, rr) => jit(mixv('#eaa24e', '#4e2c1a', clamp(Math.hypot(px - 1040, (py - 640) * 1.25) / 1050)), rr, 12) });
  for (let i = 0; i < 24; i++) seam(g, [[-70 + i * 96 + r() * 12, -60], [-70 + i * 96 + r() * 12, 900]], 3, css('#3e2212'), i, 0.5);
  const gap = catmull([[190, 110], [470, 96], [492, 380], [180, 396]], true, 5); g.save(); path(g, gap); g.clip(); g.save(); g.translate(150, 60); paintSky(g, 380, 380, [[0, '#121840'], [380, '#2e3a7a']], r, { n: 140, var: 6 }); g.restore(); starField(g, r, 26, 180, 96, 320, 300); ridge(g, r, 400, 50, 80, ['#262e5e', '#2e3668'], 2, 420); g.restore();
  inkLoop(g, densify(gap, true, 10), 16, { col: css('#5a3620'), seed: 5 }); slab(g, 320, 80, 344, 400, '#6a4226', '#3e2414', { sw: 5, seed: 6, rough: 2 }); slab(g, 170, 236, 500, 258, '#6a4226', '#3e2414', { sw: 5, seed: 7, rough: 2 });
  for (const x of [-30, 1880]) slab(g, x, -60, x + 90, 960, '#6a4226', '#3a2214', { sw: 14, seed: x + 100, rough: 3 });
  slab(g, -80, -60, 2160, 20, '#5a3620', '#341e12', { sw: 10, seed: 8, rough: 3 }); for (const [x0, x1] of [[60, 420], [1880, 1500]]) gcels(g, capsule([x0, 330], [x1, 16], 44, 40), '#5e3a22', '#361f12', 1, x0);
  for (let i = 0; i < 110; i++) { const px = -60 + r() * 2200; ink(g, [[px, 20], [px + (r() - 0.5) * 18, 40 + r() * 46]], 4, { col: css(r() < 0.5 ? '#c8a658' : '#8a6c34'), t0: 0.05, t1: 0.7, min: 0.3, seed: i + 60 }); }
  paintRegion(g, rectP(-80, 880, 2160, 1140), '#d2ac54', r, { size: 20, dens: 2.4, a: 0.4, stretch: 3.4, colAt: (px, py, rr) => jit(mixv('#ecc868', '#8a6630', clamp(Math.hypot(px - 1040, (py - 820) * 2.2) / 1200)), rr, 14) });
  for (let i = 0; i < 300; i++) { const px = -60 + r() * 2200, py = 876 + r() * 250; ink(g, [[px, py], [px + (r() - 0.5) * 70, py - 6 - r() * 22]], 3.4, { col: css(r() < 0.5 ? '#f4dc92' : '#a8842e'), t0: 0.1, t1: 0.6, min: 0.3, seed: i, a: 0.85 }); }
  slab(g, 1500, 520, 1860, 546, '#6a4226', '#3e2414', { sw: 5, seed: 12, rough: 2 }); for (const x of [1520, 1840]) slab(g, x - 12, 540, x + 12, 900, '#6a4226', '#3e2414', { sw: 5, seed: x, rough: 2 });      // a stall rail
  paperOver(g, 2240, 1200, 0.3); }); });
// the fields above Bethlehem at night: far hills, the little town with its lights, grass. The fire is lit in the shot. Bethlehem's star hangs at FIELD.star
const FIELD = { star: [1560, 250], fire: [840, 930] };
const P_field = () => plate('field', () => landPlate(81, NIGHT, ['#3e5a7a', '#32486c', '#243458'], { gy: 800, stars: 320, top: 700, grass: ['#3a587a', '#2e4a6c', '#4a6a86', '#263e60'], grassN: 700, gtop: x => 800 + 30 * Math.sin(x / 420 + 2) + 10 * Math.sin(x / 130),
  back: (g, r) => { ridge(g, r, 640, 110, 500, ['#222a5c', '#2a3266', '#1e2654'], 1); ridge(g, r, 720, 70, 280, ['#283866', '#30406e', '#24325c'], 4); glow(g, 1560, 690, 330, '#ffcf7a', 0.3); town(g, r, 1330, 1800, 716, { k: 0.3, night: true, lit: 0.8 }); town(g, r, 1400, 1740, 690, { k: 0.24, night: true, lit: 0.8 }); olive(g, 200, 800, 260, r, { night: true }); olive(g, 1960, 820, 200, r, { night: true }); },
  front: (g, r) => { for (let i = 0; i < 9; i++) fillPts(g, rough(ring(-40 + r() * 2200, 960 + r() * 160, 20 + r() * 34, 12 + r() * 14, 12), 3, i, 8), css(r() < 0.5 ? '#4a5a84' : '#3a4870')); } }));
// dunes under the night: the wise men's road. duneY is the crest the camels walk
const duneY = x => 790 + 56 * Math.sin(x / 430 + 1.2) + 18 * Math.sin(x / 160 + 0.4);
const P_dunes = () => plate('dunes', () => landPlate(91, [[0, '#101638'], [400, '#1e2c66'], [840, '#4a5290']], ['#8a86b4', '#6a6aa0', '#484a82'], { gy: 800, stars: 380, top: 500, gtop: duneY,
  back: (g, r) => { for (const [y, amp, wl, ph, c] of [[640, 130, 560, 0.6, ['#3a3e7a', '#444888', '#32366e']], [700, 110, 400, 2.4, ['#4a4c88', '#565896', '#40427c']], [750, 90, 300, 4.1, ['#5a5c98', '#6668a6', '#4e508c']]]) ridge(g, r, y, amp, wl, c, ph); palm(g, 250, 742, 190, r, { night: true }); palm(g, 320, 752, 150, r, { night: true, lean: -0.1 }); },
  front: (g, r) => { for (let i = 0; i < 26; i++) { const x0 = -80 + r() * 2200, y = duneY(x0) + 30 + r() * 300; ink(g, catmull([[x0, y], [x0 + 120, y + 10 * Math.sin(i)], [x0 + 260, y + 6]], false, 5), 5, { col: css(r() < 0.5 ? '#a8a4cc' : '#3e407a'), a: 0.4, t0: 0.4, t1: 0.4, min: 0.1, seed: i }); }
    const lit = [[-80, 0]]; lit.length = 0; for (let x = -80; x <= 2160; x += 20) lit.push([x, duneY(x)]); for (let x = 2160; x >= -80; x -= 20) lit.push([x, duneY(x) + 10 + 8 * Math.sin(x / 90)]); fillPts(g, lit, css('#c4c0e0', 0.5)); } }));
// the night the angels came: sky only, glowing gold at its heart; a dark hill along the bottom
const P_heaven = () => plate('heaven', () => landPlate(101, [[0, '#0e1436'], [300, '#1e2a66'], [620, '#4e4c8c'], [900, '#8a6a8a']], ['#34447a', '#2a3868', '#1e2a54'], { gy: 836, stars: 380, top: 500, gtop: x => 836 + 26 * Math.sin(x / 380 + 1),
  back: (g, r) => { g.save(); g.globalCompositeOperation = 'screen'; glow(g, 960, 260, 1300, '#ffd98a', 0.5); glow(g, 960, 200, 620, '#fff2c8', 0.6); g.globalAlpha = 0.5; g.drawImage(rayFan(1100, 46, 5, '#ffe9b0'), 960 - 1100, 160 - 1100); g.restore();
    for (let i = 0; i < 9; i++) stratus(g, 200 + r() * 1500, 520 + r() * 380, 500 + r() * 500, 50 + r() * 40, '#5a5490', '#f0c890', r, { litA: 0.4 }); } }));
// tonight: a house in the snow, its window lit. The window's glass is x 640..1280, y 360..800; the star hangs at SNOWSTAR
const SNOWSTAR = [1480, -250];
const P_snow = () => plate('snow', () => { const r = RNG(111); return makePlate(-80, -660, 2240, 1800, 1.25, g => {
  g.save(); g.translate(-80, -660); paintSky(g, 2240, 1500, [[0, '#0c1230'], [600, '#1a2658'], [1300, '#3a4680']], r, { n: 2600, var: 6 }); g.restore(); starField(g, r, 420, -80, -660, 2240, 800);
  for (let i = 0; i < 7; i++) { const x = -60 + i * 340 + r() * 80, h = 260 + r() * 200; fillPts(g, rough([[x, 60], [x + 70, 60 - h], [x + 140, 60]], 10, i, 14), css('#16204a')); fillPts(g, rough([[x + 30, 60 - h * 0.5], [x + 70, 60 - h], [x + 100, 60 - h * 0.55], [x + 70, 60 - h * 0.7]], 4, i + 9, 10), css('#aab4d8', 0.7)); }
  const roof = [[-80, 130], [960, -150], [2160, 130], [2160, 250], [-80, 250]]; paintRegion(g, roof, '#dfe6f4', r, { size: 30, dens: 1.8, a: 0.3, cols: ['#dfe6f4', '#c6d0ea', '#f4f7fc', '#aab6d8'], stretch: 4 });
  gcels(g, rough(rectP(380, -230, 500, 20), 2, 4, 10), '#6a4a44', '#42302e', 1, 4); fillPts(g, rough(rectP(366, -262, 514, -222), 4, 5, 8), css('#eef2fa'));
  paintRegion(g, rectP(-80, 230, 2160, 1000), '#5a4650', r, { size: 40, dens: 1.5, a: 0.3, cols: ['#5a4650', '#66505a', '#4e3c48'], stretch: 5, angVar: 0.04 });
  for (let i = 0; i < 16; i++) seam(g, [[-80, 250 + i * 48], [960, 252 + i * 48], [2160, 250 + i * 48]], 2.4, css('#3a2a36'), i, 0.6);
  for (let i = 0; i < 40; i++) { const x = -80 + r() * 2240; fillPts(g, rough(ring(x, 236 + r() * 10, 30 + r() * 50, 9 + r() * 8, 12), 3, i, 8), css('#eef2fa')); ink(g, [[x, 240], [x + (r() - 0.5) * 6, 262 + r() * 40]], 5, { col: css('#dfe8f8'), t0: 0.05, t1: 0.9, min: 0.1, seed: i, a: 0.9 }); }
  glow(g, 960, 600, 760, '#ffc46a', 0.5);
  const WX0 = 640, WX1 = 1280, WY0 = 360, WY1 = 800;
  paintRegion(g, rectP(WX0, WY0, WX1, WY1), '#e9b66a', r, { size: 40, dens: 1.5, a: 0.3, colAt: (px, py, rr) => jit(mixv('#ffe2a0', '#c8823e', clamp(Math.hypot(px - 900, py - 560) / 520)), rr, 10) });
  paintRegion(g, rectP(-80, 990, 2160, 1140), '#dfe6f4', r, { size: 30, dens: 1.8, a: 0.3, cols: ['#dfe6f4', '#c6d0ea', '#f4f7fc', '#b4c0e0'], stretch: 5 });
  for (const [x, w, h] of [[150, 300, 170], [1700, 360, 200], [520, 150, 80]]) { paintRegion(g, rough(catmull([[x - w / 2, 1010], [x - w * 0.3, 1010 - h * 0.8], [x, 1010 - h], [x + w * 0.3, 1010 - h * 0.75], [x + w / 2, 1010]], true, 5), 6, x, 12), '#24385a', r, { size: 16, a: 0.3, cols: ['#24385a', '#2e4668', '#1c2e4c'] }); paintRegion(g, rough(catmull([[x - w * 0.42, 1010 - h * 0.6], [x - w * 0.2, 1010 - h * 0.95], [x + w * 0.1, 1010 - h * 1.04], [x + w * 0.36, 1010 - h * 0.7], [x, 1010 - h * 0.74]], true, 5), 4, x + 1, 10), '#eef2fa', r, { size: 14, a: 0.3, cols: ['#eef2fa', '#cdd8f0'] }); }
  g.save(); g.globalCompositeOperation = 'soft-light'; fillPts(g, [[WX0, 1000], [WX1, 1000], [WX1 + 260, 1140], [WX0 - 260, 1140]], css('#ffc46a', 0.8)); g.restore();
  paperOver(g, 2240, 1800, 0.3); }); });
// the window's frame, drawn over whoever is inside
function windowFrame(g) {
  const fr = '#efe6d6', sh = '#b8a890';
  for (const [x0, y0, x1, y1] of [[610, 330, 1310, 366], [610, 330, 646, 830], [1274, 330, 1310, 830], [944, 360, 976, 800], [640, 560, 1280, 584]]) slab(g, x0, y0, x1, y1, fr, sh, { sw: 5, seed: x0 + y0, lw: 2.2 });
  slab(g, 580, 800, 1340, 846, fr, sh, { sw: 7, seed: 9 }); fillPts(g, rough(catmull([[584, 806], [700, 786], [960, 792], [1220, 784], [1336, 806], [1336, 814], [584, 814]], true, 4), 2, 5, 10), css('#f4f7fc'));
}
// the old monk's cell: stone walls, an arched window on the night (its middle is CELL.win), a shelf, a heavy table across the front
const CELL = { win: [1500, 300], table: 806 };
const P_cell = () => plate('cell', () => { const r = RNG(121); return makePlate(-80, -60, 2240, 1200, 1.25, g => {
  paintRegion(g, rectP(-80, -60, 2160, 1140), '#6a5e58', r, { size: 50, dens: 1.5, a: 0.3, stretch: 2.4, colAt: (px, py, rr) => jit(mixv('#b8926a', '#3e3840', clamp(Math.hypot(px - 620, (py - 620) * 1.2) / 1250)), rr, 12) });
  for (let row = 0; row < 11; row++) { const y = -60 + row * 100; seam(g, [[-80, y], [900, y + 3], [2160, y]], 3, css('#2e2a30'), row, 0.5); for (let x = -80 + (row % 2) * 110; x < 2160; x += 220) seam(g, [[x + r() * 16, y], [x + r() * 16, y + 100]], 3, css('#2e2a30'), row * 31 + x, 0.45); }
  const [wx, wy] = CELL.win, arch = [[wx - 130, wy + 200]]; for (let i = 0; i <= 12; i++) { const a = Math.PI - i / 12 * Math.PI; arch.push([wx + Math.cos(a) * 130, wy - 60 - Math.sin(a) * 130]); } arch.push([wx + 130, wy + 200]);
  const outer = arch.map(([x, y]) => [wx + (x - wx) * 1.22, wy + 200 + (y - wy - 200) * 1.14]); fillPts(g, outer, css('#4a4248')); inkLoop(g, densify(outer, true, 12), 5, { col: css('#2a2428'), seed: 3 });
  g.save(); path(g, arch); g.clip(); g.save(); g.translate(wx - 130, wy - 200); paintSky(g, 260, 410, [[0, '#101638'], [410, '#34428a']], r, { n: 120, var: 6 }); g.restore(); starField(g, r, 30, wx - 130, wy - 190, 260, 330); ridge(g, r, wy + 190, 40, 70, ['#1e2654', '#262e5e'], 2, wy + 210); g.restore();
  inkLoop(g, densify(arch, true, 12), 6, { col: css('#2a2428'), seed: 4 }); seam(g, [[wx, wy - 186], [wx, wy + 200]], 7, css('#2e282c'), 5); seam(g, [[wx - 130, wy + 20], [wx + 130, wy + 20]], 7, css('#2e282c'), 6);
  g.save(); g.globalCompositeOperation = 'soft-light'; fillPts(g, [[wx - 130, wy + 200], [wx + 130, wy + 200], [wx - 100, 1140], [wx - 620, 1140]], css('#9ab0ff', 0.35)); g.restore();
  slab(g, 150, 330, 560, 352, '#6a4a30', '#3e2a1c', { sw: 5, seed: 8, rough: 2 }); for (let i = 0; i < 7; i++) { const c = ['#7a3226', '#3e5a4a', '#8a6a3a', '#4a4a6a'][i % 4], x = 180 + i * 46, h = 76 + (i * 37 % 30); slab(g, x, 330 - h, x + 36, 331, c, mixv(c, '#000000', 0.4), { sw: 4, seed: i + 50, lw: 2 }); } jar(g, 520, 330, 0.9, '#8a6a4a');
  paperOver(g, 2240, 1200, 0.3); }); });
// the table is its own plate, so the monk can sit behind it
const P_cellTable = () => plate('cellTable', () => { const r = RNG(122); return makePlate(-80, CELL.table - 40, 2240, 420, 1.25, g => {
  paintRegion(g, [[-80, CELL.table + 30], [2160, CELL.table + 30], [2160, 1140], [-80, 1140]], '#6a4424', r, { size: 40, dens: 1.6, a: 0.3, cols: ['#6a4424', '#7a5230', '#5a381c'], stretch: 6, angVar: 0.05 });
  slab(g, -80, CELL.table, 2160, CELL.table + 44, '#8a5e36', '#54361e', { sw: 10, seed: 9, rough: 2 });
  for (let i = 0; i < 5; i++) seam(g, [[-80, CELL.table + 12 + i * 7], [900, CELL.table + 10 + i * 7], [2160, CELL.table + 13 + i * 7]], 1.6, css('#54361e'), i, 0.5);
  paperOver(g, 2240, 420, 0.3); }); });
