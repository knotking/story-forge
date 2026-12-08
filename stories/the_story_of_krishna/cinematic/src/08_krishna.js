// ---------- "कृष्ण की कथा": lettering, the title and chapter labels, Krishna at every age, creatures, things and painted places ----------
const HF = '"Noto Serif Devanagari", "Noto Sans Devanagari", Georgia, serif';   // the browser shapes the Devanagari
function hi(g, text, x, y, size, o = {}) {
  const a = o.a ?? 1; if (a <= 0) return; g.save(); g.font = `${o.weight ?? 500} ${size}px ${HF}`; g.textAlign = o.align || 'center'; g.textBaseline = 'alphabetic'; g.lineJoin = 'round'; g.globalAlpha = a;
  if (o.edge !== false) { g.strokeStyle = css(o.edgeCol || '#1a1210', 0.6); g.lineWidth = size * 0.16; g.strokeText(text, x, y); }
  g.fillStyle = css(o.col || '#fff6e2'); g.fillText(text, x, y); g.restore();
}
function hiW(g, text, size, weight = 500) { g.save(); g.font = `${weight} ${size}px ${HF}`; const w = g.measureText(text).width; g.restore(); return w; }
function plaque(g, x, y, w, h, a, col = '#1a1210') { const r = 14; g.save(); g.globalAlpha = a; g.fillStyle = css(col); g.beginPath(); g.moveTo(x + r, y); g.arcTo(x + w, y, x + w, y + h, r); g.arcTo(x + w, y + h, x, y + h, r); g.arcTo(x, y + h, x, y, r); g.arcTo(x, y, x + w, y, r); g.closePath(); g.fill(); g.restore(); }
// a name card: the name, and a line saying who they are. (x, y) is the middle of its bottom edge. It comes in at `at` and stays to o.until.
function tag(g, t, at, x, y, name, note, o = {}) {
  const end = o.until ?? 1e9, a = Math.min(seg(t, at, at + 0.35), 1 - seg(t, end - 0.4, end)); if (a <= 0) return;
  const w = Math.max(hiW(g, name, 38, 600), note ? hiW(g, note, 25) : 0) + 44, h = note ? 100 : 62, yy = y - 10 * (1 - E.out3(a));
  plaque(g, x - w / 2, yy - h, w, h, 0.66 * a);
  hi(g, name, x, yy - h + 45, 38, { weight: 600, a, col: '#ffe2a0', edge: false });
  if (note) hi(g, note, x, yy - 18, 25, { a: a * 0.96, edge: false });
}
const LN = (id, k = 1) => LINE(id + '-s' + k);                       // { t, d } of a shot's k-th line
const at = (id, k, f) => { const l = LN(id, k); return l.t + l.d * f; };   // the moment a fraction f of the way through that line
// the nine chapters and the cue each starts on
const CHAPS = [['kamsa', '१', 'आकाशवाणी और कारागार'], ['birth', '२', 'जन्म की रात'], ['butter', '३', 'गोकुल का माखनचोर'], ['kaliya', '४', 'नन्हा रक्षक'], ['radha', '५', 'राधा और बाँसुरी'],
  ['arena', '६', 'मथुरा वापसी'], ['dwarka', '७', 'द्वारका'], ['chariot', '८', 'कुरुक्षेत्र'], ['forest', '९', 'विदा और स्मृति']];
const T_END = LN('festival', 2).t + LN('festival', 2).d + 0.5;      // the end card comes up here
function overlay(g, t) {
  // the opening title: large, with its hook, gone before the first chapter label
  const ta = Math.min(seg(t, 0.5, 1.5), 1 - seg(t, CUE.kamsa - 1.4, CUE.kamsa - 0.5));
  if (ta > 0) { glow(g, 960, 410, 700, '#2a3a8a', 0.5 * ta); hi(g, B.title, 960, 440, 176, { weight: 700, a: ta, col: '#ffe9b0' });
    g.fillStyle = css(GOLD, 0.85 * ta); g.fillRect(960 - 260 * E.out3(ta), 486, 520 * E.out3(ta), 4);
    hi(g, B.hook, 960, 560, 50, { a: ta * seg(t, 1.2, 2.0) }); }
  let ch = null, nx = T_END - 2.5; for (let i = 0; i < CHAPS.length; i++) if (CUE[CHAPS[i][0]] <= t) { ch = CHAPS[i]; nx = i + 1 < CHAPS.length ? CUE[CHAPS[i + 1][0]] : T_END - 2.5; }
  if (ch) { const c = CUE[ch[0]], a = Math.min(seg(t, c + 0.6, c + 1.1), 1 - seg(t, nx - 0.7, nx - 0.25)); if (a > 0) {
    const w = hiW(g, ch[2], 36, 600); plaque(g, 56, 52, w + 118, 68, 0.5 * a, '#141028');
    g.fillStyle = css(GOLD, a); g.beginPath(); g.arc(94, 86, 24, 0, TAU); g.fill(); hi(g, ch[1], 94, 99, 32, { weight: 700, a, col: '#2a1610', edge: false });
    hi(g, ch[2], 134, 99, 36, { weight: 600, a, align: 'left', col: '#ffe9b8', edge: false }); } }
  // the end card
  const ea = seg(t, T_END, T_END + 1.2);
  if (ea > 0) { glow(g, 960, 400, 700, '#2a3a8a', 0.5 * ea); hi(g, B.title, 960, 420, 150, { weight: 700, a: ea, col: '#ffe9b0' }); g.fillStyle = css(GOLD, 0.85 * ea); g.fillRect(700, 462, 520, 4);
    hi(g, 'श्रीमद्भागवत, हरिवंश और महाभारत की परंपरा से', 960, 532, 40, { a: ea * seg(t, T_END + 0.6, T_END + 1.5) });
    hi(g, 'यह आस्था और परंपरा की कथा है; अलग-अलग ग्रंथों में इसके प्रसंग कुछ अलग मिलते हैं।', 960, 596, 28, { a: 0.9 * ea * seg(t, T_END + 1.0, T_END + 1.9) }); }
}
const gcels = (g, pts, base, sh, s, seed, ex) => cels(g, pts, Object.assign({ base, sh, sw: 8 * s, L: LIGHT, line: P.ink, lw: Math.max(1.3, 2.6 * s), seed }, ex));
const who = (g, w, x, y, s, o) => person(g, x, y, s, Object.assign({ who: w }, o));
const sitY = (ground, s) => ground + SITF * s, seatY = (ground, s) => ground + SITC * s;
const fold = (x, y, s, dx = 0) => ({ reachL: [x - 4 + dx, y - 250 * s], reachR: [x + 4 + dx, y - 250 * s], bendL: -1, bendR: -1 });   // hands joined at the chest
const hop = (tt, a, h = 16) => -h * Math.sin(Math.PI * seg(tt, a, a + 0.45));

// ---------- Krishna: one design at every age ----------
// age: 'baby' (swaddled; x, y = the middle of the bundle), 'T' the toddler, 'B' the cowherd boy, 'Y' the youth, 'K' the king and charioteer.
// The same blue-dark skin, yellow cloth, curls and peacock feather at every age; only the size and the head-to-body proportion change.
const KS = { T: 0.56, B: 0.72, Y: 0.9, K: 1.0 }, KHK = { T: 1.42, B: 1.24, Y: 1.08, K: 1.0 };
function krishna(g, age, x, y, s, o = {}) { if (age === 'baby') return baby(g, x, y, s, o); return person(g, x, y, s * KS[age], Object.assign({ who: 'krishna' + age, smile: 0.6 }, o)); }
// Krishna playing the flute: both hands at the mouth on his left, the flute across
function fluting(g, age, x, y, s, t, o = {}) { const S = s * KS[age], f = o.flip ? -1 : 1, my = y - (332 + 24 * KHK[age]) * S, sw = Math.sin(t * 2.2) * 3 * S;
  const Pn = krishna(g, age, x, y, s, Object.assign({ reachR: [x + f * 62 * S, my + 8 * S + sw], reachL: [x + f * 22 * S, my + 4 * S + sw], bendR: -1, bendL: 1, blink: true, smile: 0.2, tilt: f * 0.08 }, o));
  flute(g, x + f * 66 * S, my + 2 * S + sw, S * 0.82, f * 0.1); return Pn; }
function baby(g, x, y, s, o = {}) {
  const T = p => xf(p, mat(x, y, o.rot || 0, s * (o.flip ? -1 : 1), s)), cl = o.cloth || '#f2c230', clS = mixv(cl, '#6a3a10', 0.3), sk = o.skin || '#4f7fc8', skS = o.skinSh || '#345a9c';
  if (o.glow) glow(g, x, y, 260 * s, '#fff2c0', 0.55 * o.glow);
  gcels(g, T(catmull([[-18, -34], [60, -30], [120, -10], [124, 12], [60, 34], [-18, 36], [-40, 0]], true, 6)), cl, clS, s, 3, { after: gg => { seam(gg, T([[10, -32], [40, 0], [14, 34]]), 3 * s, css(clS), 4); seam(gg, T([[60, -30], [84, 2], [62, 33]]), 3 * s, css(clS), 5); } });
  gcels(g, T(ring(-52, -6, 36, 34, 22)), sk, skS, s, 6);
  fillPts(g, T(catmull([[-88, -10], [-80, -38], [-52, -44], [-26, -34], [-40, -30], [-60, -30], [-76, -18]], true, 4)), css('#1e1a1c'));
  for (const k of [-1, 1]) { if (o.awake) fillPts(g, T(ring(-52 + k * 13, -4, 3.6, 4.6, 8)), css(P.ink)); else seam(g, T([[-52 + k * 13 - 6, -5], [-52 + k * 13, -2], [-52 + k * 13 + 6, -5]]), 2.4 * s, P.ink, 7 + k); }
  seam(g, T([[-60, 12], [-52, 16], [-44, 12]]), 2.4 * s, P.ink, 9);
  if (!o.plain) { seam(g, T([[-66, -38], [-76, -64]]), 2.6 * s, css('#6a8a4a'), 10); fillPts(g, T(ring(-78, -74, 10, 14, 10)), css('#3f9a6a')); fillPts(g, T(ring(-78, -74, 6, 9, 10)), css('#2f4fb0')); fillPts(g, T(ring(-78, -72, 2.6, 4, 8)), css('#1a2a5a')); }
}
// ---------- things ----------
function feather(g, x, y, s, rot = 0, sway = 0) { const T = p => xf(p, mat(x, y, rot, s)), tip = [sway * 60, -300];
  const stem = catmull([[0, 0], [sway * 10, -120], [sway * 30, -220], tip], false, 6);
  for (let i = 0; i < 30; i++) { const u = 0.2 + 0.72 * i / 29, p = stem[Math.floor(u * (stem.length - 1))], sd = i % 2 ? 1 : -1, L = 26 + 50 * u; ink(g, T([p, [p[0] + sd * L * 0.8, p[1] - L]]), 2.4 * s, { col: css(i % 3 ? '#4f8a5a' : '#7aa84a'), a: 0.9, t0: 0.05, t1: 0.7, min: 0.2, seed: i }); }
  ink(g, T(stem), 5 * s, { col: css('#e6dcc0'), t0: 0.1, t1: 0.5, min: 0.4, seed: 2 });
  const e = p => T(xf(p, mat(tip[0], tip[1] + 6, sway * 0.3)));
  cels(g, e(catmull([[0, -78], [46, -40], [40, 16], [0, 44], [-40, 16], [-46, -40]], true, 6)), { base: '#3f9a6a', sh: '#2a6a4a', sw: 8 * s, L: LIGHT, line: P.ink, lw: Math.max(1.2, 2 * s), seed: 5 });
  fillPts(g, e(ring(0, -10, 28, 36, 20)), css('#d9a83a')); fillPts(g, e(ring(0, -8, 20, 27, 18)), css('#2f6fd0')); fillPts(g, e(ring(0, -2, 11, 15, 14)), css('#1a2a5a')); }
function flute(g, x, y, s, rot = 0) { const T = p => xf(p, mat(x, y, rot, s));
  cels(g, T(capsule([-90, 0], [90, 0], 13, 12)), { base: '#c9a060', sh: '#8f6a34', sw: 4 * s, L: LIGHT, line: P.ink, lw: Math.max(1.2, 2 * s), seed: 3 });
  for (let i = 0; i < 6; i++) fillPts(g, T(ring(-30 + i * 20, 0, 3, 2.6, 8)), css('#4a2e1a')); for (const u of [-78, 78]) fillPts(g, T(rectP(u - 4, -7, u + 4, 7)), css('#b8322c'));
  ink(g, T(catmull([[78, 6], [86, 30], [78, 52]], false, 4)), 3.4 * s, { col: css('#f2c230'), t0: 0.1, t1: 0.3, min: 0.5 }); }
function basket(g, x, y, s) { const T = p => xf(p, mat(x, y, 0, s));
  gcels(g, T(catmull([[-120, -40], [120, -40], [96, 30], [-96, 30]], true, 4)), '#b88a4a', '#86602c', s, 3, { after: gg => { for (let i = -5; i <= 5; i++) seam(gg, T([[i * 22, -40], [i * 19, 30]]), 2.4 * s, css('#7a5424'), i + 9, 0.7); for (const yy of [-18, 6]) seam(gg, T([[-112, yy], [112, yy]]), 2.4 * s, css('#d9b070'), 3, 0.8); } });
  gcels(g, T(capsule([-126, -42], [126, -42], 14, 14)), '#c99a58', '#86602c', s, 4); }
function pot(g, x, y, s, o = {}) { const T = p => xf(p, mat(x, y, o.rot || 0, s)), c = o.col || '#b8683a';
  if (o.hang) for (const k of [-1, 0, 1]) ink(g, [T([[k * 56, -70]])[0], [x + (o.hx || 0), y - o.hang]], 2.8, { col: css('#8a6a3a'), t0: 0, t1: 0, min: 0.9, seed: k + 2 });
  if (o.butter) gcels(g, T(catmull([[-40, -92], [-22, -122], [8, -130], [40, -96]], true, 5)), '#fbf3dc', '#d9cfae', s, 2);
  gcels(g, T(catmull([[-44, -96], [44, -96], [80, -50], [70, 0], [0, 16], [-70, 0], [-80, -50]], true, 6)), c, mixv(c, '#3a1a10', 0.4), s, 3, { sw: 12 * s, rim: mixv(c, '#ffffff', 0.3), rw: 3 * s, after: gg => { seam(gg, T(catmull([[-74, -42], [0, -30], [74, -42]], false, 4)), 4 * s, css('#f1ece0'), 4, 0.8); } });
  gcels(g, T(capsule([-50, -98], [50, -98], 16, 16)), mixv(c, '#ffffff', 0.12), mixv(c, '#3a1a10', 0.3), s, 5); }
function mortar(g, x, y, s) { const T = p => xf(p, mat(x, y, 0, s)); gcels(g, T(catmull([[-84, -160], [84, -160], [62, -96], [46, -74], [74, 0], [-74, 0], [-46, -74], [-62, -96]], true, 5)), '#a8a094', '#6e675e', s, 3, { sw: 14 * s }); fillPts(g, T(ring(0, -160, 72, 12, 16)), css('#5a544c')); }
// a rope between two points, with the knots where pieces were joined
function rope(g, a, b, sag, knots = 0, w = 10) { const pts = []; for (let i = 0; i <= 14; i++) { const u = i / 14; pts.push([lerp(a[0], b[0], u), lerp(a[1], b[1], u) + sag * Math.sin(Math.PI * u)]); }
  ink(g, pts, w + 3, { col: css('#4a2e1a'), t0: 0, t1: 0, min: 0.9, seed: 2 }); ink(g, pts, w, { col: css('#d9b070'), t0: 0, t1: 0, min: 0.9, seed: 3 }); ink(g, pts, w * 0.3, { col: css('#8f6a34'), a: 0.7, t0: 0, t1: 0, min: 0.9, seed: 4 });
  for (let k = 1; k <= knots; k++) { const p = pts[Math.round(14 * k / (knots + 1))]; fillPts(g, ring(p[0], p[1], w * 1.1, w * 0.9, 8), css('#a8803f')); } return pts; }
function chain(g, a, b, sag, col = '#8a8d94') { const n = Math.max(4, Math.round(Math.hypot(b[0] - a[0], b[1] - a[1] + sag) / 18)); for (let i = 0; i <= n; i++) { const u = i / n, p = [lerp(a[0], b[0], u), lerp(a[1], b[1], u) + sag * Math.sin(Math.PI * u)]; inkLoop(g, ring(p[0], p[1], i % 2 ? 9 : 6, i % 2 ? 6 : 9, 10), 2.6, { col: css(col), seed: i }); } }
function cot(g, x, y, s) { const T = p => xf(p, mat(x, y, 0, s)); for (const k of [-1, 1]) gcels(g, T(rectP(k * 300 - 14, -120, k * 300 + 14, 0)), '#7a4a2a', '#4f2e18', s, 3 + k);
  gcels(g, T(rectP(-330, -150, 330, -104)), '#8a5a34', '#5f3c20', s, 5); gcels(g, T(catmull([[-320, -150], [320, -150], [316, -176], [-316, -178]], true, 4)), '#e9dcc0', '#bfae8a', s, 6); }
// a cradle on its stand; swing in radians. Returns where the cradle's bed is.
function cradle(g, x, y, s, swing = 0) { const T = p => xf(p, mat(x, y, 0, s)), piv = [0, -430], C = p => T(xf(p, mmul(mat(piv[0], piv[1], swing), mat(-piv[0], -piv[1]))));
  for (const k of [-1, 1]) { ink(g, T([[k * 210, 0], [k * 170, -440]]), 14 * s, { col: css('#8a5a34'), t0: 0, t1: 0, min: 0.9, seed: k + 2 }); fillPts(g, T(ring(k * 170, -446, 14, 14, 10)), css(GOLD)); }
  ink(g, T([[-180, -436], [180, -436]]), 12 * s, { col: css('#7a4a2a'), t0: 0, t1: 0, min: 0.9 });
  for (const k of [-1, 1]) ink(g, C([[k * 120, -430], [k * 130, -190]]), 3.4 * s, { col: css('#e9c46a'), t0: 0, t1: 0, min: 0.9, seed: k + 5 });
  garland(g, T([[-170, -430]])[0], T([[170, -430]])[0], 46 * s);
  gcels(g, C(catmull([[-150, -196], [150, -196], [130, -110], [0, -96], [-130, -110]], true, 5)), '#c8473c', '#8f2f28', s, 7, { sw: 12 * s, after: gg => { fillPts(gg, C(rectP(-160, -200, 160, -180)), css(GOLD)); for (let i = 0; i < 6; i++) fillPts(gg, C(ring(-110 + i * 44, -146, 9, 9, 10)), css(GOLD)); } });
  return C([[0, -206]])[0]; }
function garland(g, a, b, sag, col = '#f08a2a') { const n = 12; for (let i = 0; i <= n; i++) { const u = i / n, p = [lerp(a[0], b[0], u), lerp(a[1], b[1], u) + sag * Math.sin(Math.PI * u)]; fillPts(g, ring(p[0], p[1], 8, 8, 8), css(i % 2 ? col : '#f6d24a')); } }
function crownP(g, x, y, s, rot = 0) { const T = p => xf(p, mat(x, y, rot, s)); gcels(g, T([[-46, 0], [-51, -25], [-34, -20], [-27, -54], [-10, -64], [0, -94], [10, -64], [27, -54], [34, -20], [51, -25], [46, 0]]), '#d9a83a', '#96701e', s, 87); fillPts(g, T(ring(0, -14, 6.5, 6.5, 10)), css(RED)); fillPts(g, T(ring(0, -48, 4.5, 4.5, 10)), css('#3f9a6a')); }
function throne(g, x, y, s, wide = 1, col = '#9a2c2c', sh = '#661c1c') { const T = p => xf(p, mat(x, y, 0, s)), w = 120 * wide, back = catmull([[-w, -120], [-w, -430], [-w * 0.5, -470], [0, -540], [w * 0.5, -470], [w, -430], [w, -120]], true, 4);
  gcels(g, T(back), col, sh, s, 2, { sw: 14 * s, after: gg => { fillPts(gg, T(ring(0, -470, 26, 26, 14)), css(GOLD)); } }); inkLoop(g, T(densify(back, true, 10)), 9 * s, { col: css(GOLD), seed: 3 });
  gcels(g, T(rectP(-w - 30, -130, w + 30, -96)), GOLD, GOLDSH, s, 4); gcels(g, T(rectP(-w - 10, -98, w + 10, 0)), col, sh, s, 5, { after: gg => fillPts(gg, T(rectP(-w - 10, -20, w + 10, 0)), css(GOLD)) });
  for (const k of [-1, 1]) gcels(g, T(rectP(k * (w + 6) - 22, -230, k * (w + 6) + 22, -120)), GOLD, GOLDSH, s, 6 + k); }
function hut(g, x, y, s) { const T = p => xf(p, mat(x, y, 0, s));
  gcels(g, T(rectP(-150, -190, 150, 0)), '#d9b888', '#a8845a', s, 3, { after: gg => { fillPts(gg, T(rectP(-150, -40, 150, 0)), css('#b8563a')); for (let i = -4; i <= 4; i++) fillPts(gg, T(ring(i * 32, -20, 5, 5, 8)), css('#f6f1e2')); } });
  fillPts(g, T(rectP(-44, -140, 44, 0)), css('#3a2a20'));
  gcels(g, T([[-210, -176], [0, -360], [210, -176], [170, -160], [-170, -160]]), '#b8a45a', '#8a7a3c', s, 4, { sw: 16 * s, after: gg => { for (let i = -8; i <= 8; i++) seam(gg, T([[i * 6, -350], [i * 25, -166]]), 2.6 * s, css('#7a6a30'), i + 20, 0.7); } }); }
function spear(g, x, y, h) { ink(g, [[x, y], [x, y - h]], 6, { col: css('#6a4a2a'), t0: 0, t1: 0, min: 0.9 }); fillPts(g, [[x - 10, y - h], [x, y - h - 44], [x + 10, y - h]], css('#c9ccd2')); }
function moon(g, x, y, R, a = 1) { glow(g, x, y, R * 5, '#dfe6ff', 0.5 * a); fillPts(g, ring(x, y, R, R, 44), css('#f6f1dc', a)); fillPts(g, ring(x - R * 0.28, y - R * 0.2, R * 0.18, R * 0.14, 12), css('#dcd6c0', 0.6 * a)); fillPts(g, ring(x + R * 0.3, y + R * 0.32, R * 0.25, R * 0.18, 12), css('#dcd6c0', 0.5 * a)); fillPts(g, ring(x + R * 0.1, y - R * 0.5, R * 0.1, R * 0.08, 10), css('#dcd6c0', 0.5 * a)); }
function rain(g, t, n, seed, a = 0.5, box) {
  for (let i = 0; i < n; i++) { const h1 = hash(i, seed), h2 = hash(i, seed + 1), u = (t * (1.6 + h2) + h1 * 7) % 1, x = ((h1 * 2600 - u * 300) % 2300) - 150, y = -100 + u * 1300, L = 40 + 50 * h2;
    if (box && x > box[0] && x < box[1] && y > box[2]) continue;
    ink(g, [[x, y], [x - L * 0.25, y + L]], 2.2, { col: css('#dfe8ec'), a: a * (0.4 + 0.6 * h2), t0: 0.3, t1: 0.6, min: 0.2, seed: i }); } }
// lightning: how bright the flash is at t for a strike at t0, and the bolt itself
const flashAt = (t, t0) => t >= t0 && t < t0 + 0.55 ? (t - t0 < 0.09 ? 1 : (1 - (t - t0 - 0.09) / 0.46) * (t - t0 > 0.2 && t - t0 < 0.29 ? 1.0 : 0.6)) : 0;
function bolt(g, x, seed, a) { if (a <= 0.3) return; const r = RNG(seed), pts = [[x, -20]]; let px = x, py = -20; while (py < 600) { px += (r() - 0.5) * 150; py += 50 + r() * 70; pts.push([px, py]); }
  ink(g, pts, 26, { col: css('#bcd0ff'), a: 0.35 * a, t0: 0.02, t1: 0.3, min: 0.4, seed }); ink(g, pts, 10, { col: css('#fff8e0'), a, t0: 0.02, t1: 0.3, min: 0.4, seed }); }
// ---------- creatures ----------
// a many-hooded serpent rising from (x, y). o: n hoods, col, belly, rise 0..1, bow 0..1 (hoods lowered), lean (how far the hoods arch to its right). Returns the hood centres on screen.
function naga(g, x, y, s, t, o = {}) { const n = o.n || 5, col = o.col || '#4a6a5a', sh = o.sh || mixv(col, '#101820', 0.45), belly = o.belly || '#d9cf9a', rise = o.rise ?? 1, bow = o.bow || 0, f = o.flip ? -1 : 1, lean = o.lean ?? 0.2;
  const H = (o.h || 520) * rise * (1 - bow * 0.45), sway = Math.sin(t * 1.3 + x) * 14, T = p => xf(p, mat(x, y, 0, s * f, s));
  const body = catmull([[0, 60], [-40 + sway * 0.3, -H * 0.35], [-10 + sway * 0.6, -H * 0.7], [H * lean + sway, -H]], false, 8);
  gcels(g, T(rib(body, 1, 0, 1, u => lerp(130, 160, u))), col, sh, s, 3, { sw: 20 * s, after: gg => { fillPts(gg, T(rib(body.map(p => [p[0] + 24, p[1]]), 1, 0, 1, () => 60)), css(belly, 0.9)); for (let i = 1; i < 10; i++) { const p = body[Math.floor(i / 10 * (body.length - 1))]; seam(gg, T([[p[0] - 4, p[1]], [p[0] + 54, p[1] + 4]]), 2.4 * s, css(mixv(belly, '#5a4a2a', 0.4)), i, 0.7); } } });
  const top = body[body.length - 1], out = [], ord = []; for (let i = 0; i < n; i++) ord.push(i); ord.sort((a, b) => Math.abs(b - (n - 1) / 2) - Math.abs(a - (n - 1) / 2));
  for (const i of ord) { const u = n === 1 ? 0 : (i / (n - 1)) * 2 - 1, a = -Math.PI / 2 + u * (0.5 + 0.11 * n) + lean * 0.9 + bow * 0.5, d = (150 + 46 * (1 - Math.abs(u))) * rise, c = pol(top, a, d); c[0] += Math.sin(t * 1.7 + i) * 6; c[1] += Math.cos(t * 1.4 + i * 2) * 4;
    const TH = p => T(xf(p, mat(c[0], c[1], (a + Math.PI / 2) * 0.7 + bow * 0.5, 1)));
    gcels(g, T(rib(catmull([top, [lerp(top[0], c[0], 0.5), lerp(top[1], c[1], 0.5) + 12], c], false, 5), 1, 0, 1, () => 50)), col, sh, s, 10 + i);
    gcels(g, TH(catmull([[0, -78], [58, -46], [70, 8], [34, 74], [-34, 74], [-70, 8], [-58, -46]], true, 6)), col, sh, s, 20 + i, { sw: 12 * s, after: gg => { fillPts(gg, TH(catmull([[0, -20], [34, 6], [22, 66], [-22, 66], [-34, 6]], true, 5)), css(belly, 0.92)); for (let k = 0; k < 3; k++) seam(gg, TH([[-22, 30 + k * 14], [22, 30 + k * 14]]), 2.2 * s, css(mixv(belly, '#5a4a2a', 0.4)), k, 0.7); } });
    for (const k of [-1, 1]) { fillPts(g, TH(ring(k * 20, -34, 6.5, 5, 10)), css(o.eye || '#f6d24a')); fillPts(g, TH(ring(k * 20, -34, 2.4, 4.4, 8)), css(P.ink)); }
    seam(g, TH([[-10, -8], [0, -4], [10, -8]]), 2.4 * s, P.ink, 30 + i); out[i] = TH([[0, -80]])[0]; }
  return out; }
// a humped cow. o: flip, col, patch, head 0 (up) .. 1 (grazing), walk 0..1, bell
function cow(g, x, y, s, t, o = {}) { const f = o.flip ? -1 : 1, T = p => xf(p, mat(x, y, 0, s * f, s)), base = o.col || '#f6f1e6', sh = o.sh || '#c9c0b0', hd = o.head || 0, wk = o.walk || 0, ph = x * 0.01;
  const tl = 10 * Math.sin(t * 2 + ph); ink(g, T(catmull([[-128, -196], [-152, -150], [-146 + tl, -84]], false, 5)), 7 * s, { col: css(sh), t0: 0.1, t1: 0.3, min: 0.4, seed: 2 }); fillPts(g, T(ring(-146 + tl, -76, 8, 14, 8)), css('#5a4a3a'));
  for (const [hx, k] of [[-92, 0], [78, 1.6], [-70, 3.1], [98, 4.7]]) { const sw = 30 * Math.sin(t * 5 + k + ph) * wk, knee = [hx + sw * 0.5, -78], foot = [hx + sw, -6];
    gcels(g, T(capsule([hx, -150], knee, 34, 24)), base, sh, s, 5); gcels(g, T(capsule(knee, foot, 22, 18)), base, sh, s, 6); fillPts(g, T(rectP(foot[0] - 11, foot[1] - 4, foot[0] + 11, foot[1] + 8)), css('#4a3a2a')); }
  gcels(g, T(catmull([[-130, -200], [-100, -252], [0, -262], [70, -276], [112, -250], [130, -190], [110, -130], [0, -112], [-110, -128]], true, 6)), base, sh, s, 7, { sw: 16 * s, after: gg => { if (o.patch) for (const [px, py, r] of [[-40, -210, 40], [56, -168, 28]]) fillPts(gg, T(rough(ring(px, py, r, r * 0.7, 12), 4, px, 8)), css(o.patch, 0.9)); } });
  gcels(g, T(ring(70, -270, 32, 22, 14)), base, sh, s, 8);
  const na = lerp(-0.62, 0.8, hd) + 0.03 * Math.sin(t * 1.1 + ph), nk = pol([112, -214], na, 84), ha = na + 0.55, hp = pol(nk, ha, 62), nx = [-Math.sin(ha), Math.cos(ha)];
  gcels(g, T(capsule([104, -208], nk, 74, 50)), base, sh, s, 9);
  for (const k of [0, 1]) ink(g, T(catmull([[nk[0] - nx[0] * 22 - k * 8, nk[1] - nx[1] * 22], [nk[0] - nx[0] * 50 - k * 12, nk[1] - nx[1] * 50 - 10], [nk[0] - nx[0] * 62 + 12 - k * 12, nk[1] - nx[1] * 62 - 30]], false, 4)), 8 * s, { col: css('#8a7a62'), t0: 0.05, t1: 0.6, min: 0.3, seed: k });
  gcels(g, T(catmull([[nk[0] - nx[0] * 14 - 8, nk[1] - nx[1] * 14], [nk[0] - nx[0] * 16 - 44, nk[1] - nx[1] * 16 + 4], [nk[0] - 12, nk[1] + 10]], true, 4)), base, sh, s, 11);
  gcels(g, T(capsule(nk, hp, 54, 36)), base, sh, s, 10, { after: gg => fillPts(gg, T(ring(hp[0], hp[1], 20, 18, 10)), css('#e6b8a8', 0.9)) });
  const ey = [lerp(nk[0], hp[0], 0.25) - nx[0] * 10, lerp(nk[1], hp[1], 0.25) - nx[1] * 10]; fillPts(g, T(ring(ey[0], ey[1], 4.6, 5.6, 10)), css(P.ink));
  if (o.bell !== false) { const b = [lerp(104, nk[0], 0.6) + nx[0] * 34, lerp(-208, nk[1], 0.6) + nx[1] * 34]; ink(g, T([[b[0] - 26, b[1] - 34], b]), 4 * s, { col: css(RED), t0: 0, t1: 0, min: 0.9 }); fillPts(g, T(ring(b[0], b[1] + 6, 9, 10, 10)), css(GOLD)); } }
function peacock(g, x, y, s, t, o = {}) { const f = o.flip ? -1 : 1, T = p => xf(p, mat(x, y, 0, s * f, s));
  gcels(g, T(catmull([[-20, -96], [-120, -76], [-300, -14], [-336, 8], [-200, 6], [-40, -44]], true, 5)), '#3f8a5a', '#2a6240', s, 3, { after: gg => { for (let i = 0; i < 7; i++) { const p = [-90 - i * 34, -56 + i * 8 + 6 * (i % 2)]; fillPts(gg, T(ring(p[0], p[1], 11, 8, 10)), css('#d9a83a')); fillPts(gg, T(ring(p[0], p[1], 6, 5, 8)), css('#2f4fb0')); } } });
  for (const k of [-10, 14]) ink(g, T([[k, -64], [k + 2, 0]]), 4 * s, { col: css('#8a7a5a'), t0: 0, t1: 0.2, min: 0.6 });
  gcels(g, T(ring(0, -92, 46, 34, 18)), '#2f5fc0', '#1f3f8a', s, 4);
  const nb = 4 * Math.sin(t * 2 + x); gcels(g, T(capsule([30, -106], [52 + nb, -190], 30, 16)), '#2f5fc0', '#1f3f8a', s, 5); gcels(g, T(ring(56 + nb, -200, 16, 14, 12)), '#2f5fc0', '#1f3f8a', s, 6);
  fillPts(g, T([[70 + nb, -204], [92 + nb, -198], [70 + nb, -194]]), css('#d9c8a0')); fillPts(g, T(ring(60 + nb, -203, 2.6, 3, 8)), css(P.ink));
  for (let i = -1; i <= 1; i++) { seam(g, T([[54 + nb, -212], [50 + nb + i * 10, -236]]), 1.8 * s, css('#1f3f8a'), i + 3); fillPts(g, T(ring(50 + nb + i * 10, -238, 3.4, 3.4, 8)), css('#2f6fd0')); } }
function deer(g, x, y, s, t, o = {}) { const f = o.flip ? -1 : 1, T = p => xf(p, mat(x, y, 0, s * f, s)), base = o.col || '#c99a5a', sh = o.sh || '#96703a', hy = o.head || 0;
  for (const hx of [-70, 64, -52, 80]) { gcels(g, T(capsule([hx, -130], [hx, -70], 20, 13)), base, sh, s, 5); gcels(g, T(capsule([hx, -70], [hx, -4], 12, 9)), base, sh, s, 6); }
  gcels(g, T(ring(0, -160, 96, 44, 24)), base, sh, s, 7, { after: gg => { for (let i = 0; i < 9; i++) fillPts(gg, T(ring(-60 + i * 15 + 6 * Math.sin(i * 2.1), -176 + 12 * Math.cos(i * 1.7), 6, 5, 8)), css('#fff6d0', 0.9)); } });
  gcels(g, T(capsule([70, -176], [116, -262 + hy], 44, 28)), base, sh, s, 8); gcels(g, T(catmull([[96, -286 + hy], [130, -300 + hy], [176, -262 + hy], [128, -246 + hy]], true, 5)), base, sh, s, 9);
  gcels(g, T([[100, -292 + hy], [84, -322 + hy], [112, -300 + hy]]), base, sh, s, 10);
  for (const k of [0, 1]) ink(g, T(catmull([[112 + k * 10, -300 + hy], [108 + k * 22, -350 + hy], [126 + k * 26, -392 + hy]], false, 4)), 5 * s, { col: css('#8a5a34'), t0: 0.05, t1: 0.6, min: 0.3, seed: k });
  fillPts(g, T(ring(140, -280 + hy, 4, 5, 10)), css(P.ink)); gcels(g, T(ring(-98, -176, 12, 10, 10)), '#fff6d0', '#d9c8a0', s, 11); }
function horse(g, x, y, s, t, run, o = {}) {
  const T = p => xf(p, mat(x, y, 0, s)), base = o.col || '#f6f4ee', sh = o.sh || '#c4c4cc', C = { sw: 9 * s, L: LIGHT, line: P.ink, lw: 2.6 * s }, ph = o.ph || 0, up = -8 * Math.abs(Math.sin(t * 9 + ph)) * run;
  ink(g, T(catmull([[-118, -226 + up], [-170, -190 + up], [-176 - 30 * run, -110 + up]], false, 5)), 12 * s, { col: css('#d9d6d0'), t0: 0.1, t1: 0.7, min: 0.3, seed: 2 });
  for (const [hx, k] of [[-80, 0], [70, 1.6], [-62, 3.1], [88, 4.7]]) { const sw = 46 * Math.sin(t * 9 + k + ph) * run, knee = [hx + sw * 0.5, -86 + up], foot = [hx + sw, -4 - 14 * Math.max(0, Math.cos(t * 9 + k + ph)) * run];
    cels(g, T(capsule([hx, -160 + up], knee, 30, 20)), Object.assign({ base, sh, seed: 5 }, C)); cels(g, T(capsule(knee, foot, 18, 13)), Object.assign({ base, sh, seed: 6 }, C)); fillPts(g, T(rectP(foot[0] - 9, foot[1] - 4, foot[0] + 11, foot[1] + 8)), css('#4a3a2a')); }
  cels(g, T(ring(0, -200 + up, 122, 58, 26)), Object.assign({ base, sh, seed: 7 }, C));
  cels(g, T(capsule([86, -214 + up], [150, -322 + up], 74, 46)), Object.assign({ base, sh, seed: 8 }, C));
  cels(g, T(capsule([146, -328 + up], [222, -292 + up], 50, 30)), Object.assign({ base, sh, seed: 9 }, C));
  cels(g, T([[138, -348 + up], [150, -384 + up], [164, -346 + up]]), Object.assign({ base, sh, seed: 10 }, C));
  fillPts(g, T(ring(176, -318 + up, 4.5, 5.5, 10)), css(P.ink));
  ink(g, T(catmull([[136, -356 + up], [100, -310 + up], [70, -250 + up]], false, 5)), 16 * s, { col: css('#d9d6d0'), t0: 0.2, t1: 0.6, min: 0.3, seed: 11 });
  ink(g, T([[214, -296 + up], [160, -300 + up], [96, -262 + up]]), 3 * s, { col: css('#8f2f28'), t0: 0, t1: 0, min: 0.9 });
  return T([[96, -262 + up]])[0];
}
// someone asleep under a blanket, head to the left; (x, y) is the top of the bed under the head
function sleeper(g, x, y, s, C) { const T = p => xf(p, mat(x, y, 0, s));
  gcels(g, T(catmull([[-70, -34], [60, -38], [70, -4], [-76, 0]], true, 5)), '#f1ece0', '#cfc6b0', s, 2);
  gcels(g, T(catmull([[30, -40], [120, -78], [300, -70], [470, -40], [480, 0], [30, 0]], true, 6)), C.coat, C.coatSh, s, 3, { sw: 12 * s, after: gg => { fillPts(gg, T(rectP(30, -14, 480, 0)), css(C.sash)); seam(gg, T(catmull([[150, -70], [200, -30], [180, 0]], false, 4)), 3 * s, css(C.coatSh), 4); } });
  gcels(g, T(ring(-4, -46, 42, 40, 22)), C.skin, C.skinSh, s, 5);
  fillPts(g, T(catmull([[-48, -40], [-44, -78], [-10, -92], [30, -80], [40, -50], [20, -70], [-10, -76], [-34, -60]], true, 5)), css(C.hair));
  for (const k of [-1, 1]) seam(g, T([[-4 + k * 15 - 6, -44], [-4 + k * 15, -41], [-4 + k * 15 + 6, -44]]), 2.4 * s, P.ink, 7 + k);
  fillPts(g, T(ring(-4, -62, 3.2, 3.2, 8)), css(RED)); seam(g, T([[-12, -22], [-4, -19], [4, -22]]), 2.4 * s, css('#a8484a'), 9); }
// far-off rows of soldiers or spectators for a painted plate
function armyRow(g, r, x0, x1, y, s, cols, flagCol) {
  for (let x = x0; x < x1; x += 15 * s) { const c = cols[Math.floor(r() * cols.length)], yy = y + r() * 5 * s;
    if (flagCol) seam(g, [[x + 6 * s, yy], [x + 8 * s, yy - 44 * s - r() * 8 * s]], 1.4 * s, css('#4a3a2a'), 1);
    fillPts(g, rectP(x - 5 * s, yy - 24 * s, x + 5 * s, yy), css(c)); fillPts(g, ring(x, yy - 29 * s, 5 * s, 5 * s, 8), css('#b98056'));
    if (flagCol && r() < 0.08) { seam(g, [[x, yy], [x, yy - 74 * s]], 2 * s, css('#4a3a2a'), 2); fillPts(g, [[x, yy - 74 * s], [x + 26 * s, yy - 66 * s], [x, yy - 56 * s]], css(flagCol)); } } }

// ---------- the painted places ----------
const DAWN = [[0, '#6f8fc0'], [300, '#e6b890'], [560, '#f6dca8'], [720, '#f8e6c0']], DAY = [[0, '#4f8ec8'], [420, '#a0c8dc'], [760, '#e9e8c8']], NIGHTK = [[0, '#0e1030'], [420, '#1c2256'], [800, '#3a3a78']], STORM = [[0, '#12141e'], [400, '#232838'], [800, '#3a4050']];
const NLEAF = ['#141e30', '#1e2e44', '#2c4258', '#44607a'], VLEAF = ['#1f4424', '#356a30', '#5a9440', '#9ccc62'], SCLOUD = { sh: '#1c2030', mid: '#343a4c', lit: '#4c5468', hi: '#6a7288', base: '#161924' };
const forestBack = (g, r, y, n, pal, hmin = 300, hvar = 160) => { for (let i = 0; i < n; i++) tree(g, -40 + i * (2240 / n) + r() * 90, y + r() * 16, hmin + r() * hvar, 18 + r() * 10, pal, r, { crownR: 120 + r() * 60, lumps: 7 }); };
function boulder(g, x, y, R, r, cols = ['#8a8a94', '#7a7a86', '#9a9aa2']) { const c = cols[Math.floor(r() * cols.length)]; cels(g, rough(ring(x, y, R, R * (0.62 + 0.25 * r()), 16), R * 0.07, (x * 3 + y) | 0, 14), { base: c, sh: mixv(c, '#1a1a2a', 0.5), sw: R * 0.22, L: LIGHT, line: P.ink, lw: 2, la: 0.7, seed: x | 0 }); }
// the Yamuna at night under the moon: the title, Radha's grove, the end
const P_night = () => plate('night', () => landPlate(201, NIGHTK, ['#2e3c56', '#263248', '#1c2438'], { gy: 880, stars: true, grass: ['#2a3a4a', '#34485a', '#22303e'],
  back: (g, r) => { moon(g, 1500, 240, 96); ridge(g, r, 700, 90, 360, ['#232a55', '#2a3260', '#1e244c'], 2); water(g, r, 740, 890, ['#2e3a7a', '#1c2450'], '#cfd8ff'); forestBack(g, r, 770, 5, NLEAF, 200, 90);
    for (let i = 0; i < 46; i++) { const y = 746 + r() * 130, w = 30 + (y - 740) * 0.9 * r(), x = 1500 + (r() - 0.5) * (60 + (y - 740) * 1.6); ink(g, [[x - w, y], [x + w, y + (r() - 0.5) * 2]], 3 + r() * 3, { col: css('#f6f1dc'), a: 0.35 + 0.4 * r(), t0: 0.4, t1: 0.4, min: 0.2, seed: i }); } },
  front: (g, r) => { tree(g, 250, 950, 720, 52, NLEAF, r, { crownR: 310, lumps: 11, line: P.inkCool }); const rr = RNG(7); boulder(g, 1150, 930, 190, rr); boulder(g, 1330, 960, 90, rr); boulder(g, 960, 970, 70, rr);
    for (let i = 0; i < 30; i++) flower(g, -40 + r() * 2200, 960 + r() * 170, 5 + r() * 5, ['#cfd8ff', '#f1ece0', '#a8b8e8'][i % 3]); } }));
const P_grove = () => plate('grove', () => landPlate(211, NIGHTK, ['#30405a', '#28364c', '#1e283c'], { gy: 870, stars: true, grass: ['#2a3a4a', '#34485a', '#22303e'],
  back: (g, r) => { moon(g, 620, 250, 130); ridge(g, r, 690, 80, 400, ['#232a55', '#2a3260', '#1e244c'], 5); water(g, r, 730, 880, ['#2e3a7a', '#1c2450'], '#cfd8ff'); forestBack(g, r, 800, 6, NLEAF, 260, 120);
    for (let i = 0; i < 46; i++) { const y = 746 + r() * 130, w = 30 + (y - 740) * 0.9 * r(), x = 620 + (r() - 0.5) * (60 + (y - 740) * 1.6); ink(g, [[x - w, y], [x + w, y + (r() - 0.5) * 2]], 3 + r() * 3, { col: css('#f6f1dc'), a: 0.35 + 0.4 * r(), t0: 0.4, t1: 0.4, min: 0.2, seed: i }); } },
  front: (g, r) => { tree(g, 1660, 950, 760, 54, NLEAF, r, { crownR: 330, lumps: 12, line: P.inkCool }); const rr = RNG(31); for (let i = 0; i < 80; i++) { const a = rr() * TAU, d = Math.sqrt(rr()); flower(g, 1700 + Math.cos(a) * d * 400, 380 + Math.sin(a) * d * 210, 7 + rr() * 7, i % 3 ? '#f6e9b0' : '#f2c84a'); }
    for (let i = 0; i < 36; i++) flower(g, -40 + r() * 2200, 950 + r() * 170, 5 + r() * 5, ['#cfd8ff', '#f6e9b0', '#e8a8c8'][i % 3]); } }));
// the halls: Mathura's court, and Krishna's palace in Dwarka with the sea outside
const P_hall = () => plate('hall', () => hallPlate(21, { wall: '#a8665a', wallCols: ['#a8665a', '#b87668', '#96564c'], dado: '#5a2a34', floor: '#9a7464', floorCols: ['#9a7464', '#aa8472', '#8a6454'], carpet: '#6a1e3a', pillar: '#d9b88a', pillarSh: '#a8845c', trim: '#e9c46a', drape: '#4a2a5a',
  sky: [[0, '#7fa8d0'], [500, '#f6dcb0']], view: (g, r, ax) => skyline(g, r, ax - 240, ax + 240, 760, { h: 0.5, w: 0.6, cols: ['#d9a888', '#c9987a', '#e6b898'], sh: '#8a5a4c' }) }));
const P_hallD = () => plate('hallD', () => hallPlate(31, { wall: '#d9dcd6', wallCols: ['#d9dcd6', '#e6e8e0', '#c6ccca'], dado: '#3f7f9a', floor: '#c9cfd2', floorCols: ['#c9cfd2', '#d9dee0', '#b4bcc2'], carpet: '#2f6f9a', pillar: '#f2d68a', pillarSh: '#b8963a', trim: '#e9b83a', drape: '#f2c230',
  sky: [[0, '#6fb0e0'], [500, '#e6f0e8']], view: (g, r) => { water(g, r, 600, 800, ['#7fc0d8', '#3f8eb0'], '#eef6f0'); } }));
// the prison cell: stone, a barred window with the moon's light, a shelf of lamps on the left, the doorway on the right (the door is drawn by the shot)
const CELL_DOOR = [1640, 330, 1890, 880];
const P_cell = () => plate('cell', () => { const r = RNG(301); return makePlate(-80, -60, 2240, 1200, 1.25, g => {
  paintRegion(g, rectP(-80, -60, 2160, 880), '#4a4658', r, { size: 50, dens: 1.3, a: 0.25, cols: ['#4a4658', '#565266', '#3e3a4c'], stretch: 2.4, angVar: 0.3 });
  for (let y = 40, k = 0; y < 880; y += 105, k++) { seam(g, [[-80, y], [1000, y + 3], [2160, y]], 3, css('#2a2634'), y, 0.55); for (let x = -80 + (k % 2) * 120; x < 2160; x += 240) seam(g, [[x, y], [x + 3, y + 105]], 3, css('#2a2634'), x + y, 0.5); }
  for (let i = 0; i < 40; i++) dab(g, -80 + r() * 2240, -60 + r() * 200, 260 + r() * 320, 50 + r() * 70, (r() - 0.5) * 0.2, '#14121c', 0.1, r);
  g.save(); g.beginPath(); g.rect(1060, 130, 320, 290); g.clip(); g.translate(1060, 130); paintSky(g, 320, 290, [[0, '#141a44'], [290, '#34407a']], r, { n: 90, var: 6 }); g.restore();
  for (let i = 0; i < 5; i++) slab(g, 1092 + i * 62, 122, 1106 + i * 62, 428, '#2a2630', '#16141a', { sw: 3, lw: 1.6, seed: i });
  inkLoop(g, densify(rectP(1060, 130, 1380, 420), true, 14), 16, { col: css('#2e2a38'), seed: 4 });
  g.save(); g.globalCompositeOperation = 'soft-light'; fillPts(g, [[1060, 420], [1380, 420], [1240, 1140], [560, 1140]], css('#bcd0ff', 0.55)); g.restore();
  const [dx0, dy0, dx1, dy1] = CELL_DOOR; fillPts(g, rectP(dx0, dy0, dx1, dy1), css('#0e0c14')); inkLoop(g, densify(rectP(dx0, dy0, dx1, dy1), true, 14), 22, { col: css('#2e2a38'), seed: 5 });
  paintRegion(g, rectP(-80, 880, 2160, 1140), '#3a3644', r, { size: 44, dens: 1.5, a: 0.3, cols: ['#3a3644', '#464252', '#2e2a38'], stretch: 4.5, angVar: 0.08 });
  for (let i = 1; i < 5; i++) seam(g, [[-80, 880 + i * i * 14], [2160, 880 + i * i * 14]], 2, css('#201c28'), i, 0.4);
  for (let i = 0; i < 60; i++) { const x = 500 + r() * 900, y = 900 + r() * 120; ink(g, [[x, y], [x + 20 + r() * 40, y + (r() - 0.5) * 10]], 2.4, { col: css('#b8a460'), a: 0.5, t0: 0.3, t1: 0.3, min: 0.3, seed: i }); }
  slab(g, 170, 600, 800, 628, '#5a5468', '#3a3646', { seed: 8 }); for (const x of [220, 750]) slab(g, x, 628, x + 16, 680, '#3a3646', '#2a2634', { seed: x, lw: 1.6 });
  paperOver(g, 2240, 1200, 0.3); }); });
// inside a village house: mud walls, a doorway to the sky outside, a thatch roof, a shelf of pots
function hutPlate(seed, o) { const r = RNG(seed), fy = 860, dx = o.doorX; return makePlate(-80, -60, 2240, 1200, 1.25, g => {
  paintRegion(g, rectP(-80, -60, 2160, fy), o.wall, r, { size: 52, dens: 1.2, a: 0.22, cols: [o.wall, mixv(o.wall, '#ffffff', 0.08), mixv(o.wall, '#3a2010', 0.12)], ang: 1.3, angVar: 1.4, stretch: 2.6 });
  const door = [[dx - 150, fy], [dx - 150, 360], [dx - 100, 290], [dx, 262], [dx + 100, 290], [dx + 150, 360], [dx + 150, fy]];
  g.save(); path(g, door); g.clip(); g.save(); g.translate(dx - 150, 250); paintSky(g, 300, fy - 250, o.sky, r, { n: 140, var: 6 }); g.restore(); if (o.view) o.view(g, r, dx); g.restore();
  ink(g, densify(door, false, 12), 20, { col: css(o.wood || '#6a4226'), t0: 0, t1: 0, min: 0.9, seed: 3 });
  paintRegion(g, rectP(-80, -60, 2160, 70), '#a8904a', r, { size: 30, dens: 2, a: 0.3, cols: ['#a8904a', '#8a7438', '#c2aa5e'], stretch: 5, ang: 1.5, angVar: 0.3 });
  for (let x = -40; x < 2160; x += 330) slab(g, x, 40, x + 300, 74, '#6a4226', '#44281a', { seed: x, lw: 2 });
  fillPts(g, rectP(-80, fy - 84, dx - 160, fy), css(o.dado)); fillPts(g, rectP(dx + 160, fy - 84, 2160, fy), css(o.dado));
  for (let x = -60; x < 2160; x += 46) if (Math.abs(x - dx) > 180) { fillPts(g, ring(x, fy - 42, 5, 5, 8), css('#f6f1e2', 0.9)); fillPts(g, ring(x + 23, fy - 62, 3, 3, 8), css('#f6f1e2', 0.8)); }
  for (const [mx, my] of o.motifs || []) { for (let i = 0; i < 8; i++) { const p = pol([mx, my], i * TAU / 8, 34); fillPts(g, ring(p[0], p[1], 6, 6, 8), css('#f6f1e2', 0.85)); } fillPts(g, ring(mx, my, 10, 10, 10), css('#b8563a', 0.9)); }
  paintRegion(g, rectP(-80, fy, 2160, 1140), o.floor, r, { size: 44, dens: 1.5, a: 0.3, cols: [o.floor, mixv(o.floor, '#ffffff', 0.08), mixv(o.floor, '#2a1a10', 0.14)], stretch: 4.5, angVar: 0.08 });
  if (o.extra) o.extra(g, r);
  if (o.dark) { g.fillStyle = css('#141a3a', o.dark); g.fillRect(-80, -60, 2240, 1200); }
  paperOver(g, 2240, 1200, 0.3); }); }
const shelfPots = (g, x, y) => { slab(g, x - 190, y, x + 190, y + 22, '#7a4a2a', '#4f2e18', { seed: 9 }); pot(g, x - 120, y - 2, 0.62, {}); pot(g, x - 10, y - 2, 0.74, { col: '#a85a34' }); pot(g, x + 110, y - 2, 0.56, { col: '#c87a44' }); };
const P_hutN = () => plate('hutN', () => hutPlate(41, { wall: '#b88a62', dado: '#8a4a34', floor: '#8a6a4c', doorX: 1560, sky: [[0, '#10143a'], [600, '#2a3260']], motifs: [[420, 300], [1080, 280]], dark: 0.3, extra: (g) => shelfPots(g, 1090, 470) }));
const P_hutD = () => plate('hutD', () => hutPlate(42, { wall: '#d9a878', dado: '#b8563a', floor: '#b08a62', doorX: 1560, sky: [[0, '#6fb0e0'], [600, '#e6f0d0']], motifs: [[330, 330], [1220, 300]],
  view: (g, r, dx) => { fillPts(g, rectP(dx - 150, 700, dx + 150, 860), css('#9cc070')); tree(g, dx + 60, 760, 300, 16, VLEAF, r, { crownR: 110, lumps: 6 }); }, extra: (g) => shelfPots(g, 500, 520) }));
// Vrindavan by day: far hills, the Yamuna, a great tree, flowers
const meadowBack = (g, r) => { glow(g, 500, 560, 520, '#fff6d0', 0.6); ridge(g, r, 620, 120, 340, ['#8aa8b8', '#9ab4c0', '#7a9aae'], 1); ridge(g, r, 690, 70, 220, ['#6f9a70', '#80aa7c', '#5f8a62'], 4); water(g, r, 716, 812, ['#a8d0e0', '#6fa8c8'], '#f6f6e6'); forestBack(g, r, 735, 6, VLEAF, 170, 80); };
const P_meadow = () => plate('meadow', () => landPlate(51, DAY, ['#a8cc70', '#86b058', '#689444'], { gy: 800, clouds: CLOUD, grass: ['#4e8a32', '#6aa840', '#8cc458', '#3c7228'], back: meadowBack,
  front: (g, r) => { tree(g, 1540, 900, 700, 50, VLEAF, r, { crownR: 300, lumps: 11, line: P.ink }); for (let i = 0; i < 40; i++) flower(g, -40 + r() * 2200, 930 + r() * 190, 6 + r() * 6, ['#f6d24a', '#f1ece0', '#e8527a'][i % 3]); } }));
const P_yard = () => plate('yard', () => landPlate(52, DAY, ['#d9c08a', '#c6a870', '#a88a56'], { gy: 800, clouds: CLOUD,
  back: (g, r) => { ridge(g, r, 690, 70, 260, ['#6f9a70', '#80aa7c', '#5f8a62'], 2); forestBack(g, r, 760, 5, VLEAF, 220, 90); hut(g, 420, 830, 1.5); hut(g, 1650, 800, 1.1); },
  front: (g, r) => { tree(g, 1900, 960, 760, 50, VLEAF, r, { crownR: 300, lumps: 10, line: P.ink }); for (let i = 0; i < 30; i++) { const x = -80 + r() * 2240, y = 880 + r() * 240; ink(g, [[x, y], [x + 30 + r() * 60, y + (r() - 0.5) * 6]], 3, { col: css('#a8844a'), a: 0.3, t0: 0.4, t1: 0.4, min: 0.2, seed: i }); } } }));
// the poisoned pool of the Yamuna (the water itself is drawn moving)
const P_pool = () => plate('pool', () => landPlate(61, [[0, '#4a5a6a'], [400, '#8a9a80'], [760, '#c2c090']], ['#000000', '#000000', '#000000'], { gy: 1300, clouds: { sh: '#5a6470', mid: '#8a9490', lit: '#b8bea8', hi: '#d0d4bc', base: '#4a545e' },
  back: (g, r) => { ridge(g, r, 560, 90, 300, ['#5a7068', '#66807a', '#4e625c'], 2, 640); forestBack(g, r, 610, 8, ['#2a3a30', '#3a4e40', '#4e6652', '#6a826a'], 170, 80); paintRegion(g, rectP(-80, 600, 2160, 650), '#8a8a6a', r, { size: 14, dens: 2, stretch: 4, a: 0.3 }); water(g, r, 640, 1140, ['#5a7a6a', '#34503f'], '#c8d8b8');
    // the rock ledge Krishna leaps from, and a leafless tree on it
    for (const [px, py, R] of [[160, 760, 260], [380, 800, 150], [40, 900, 240]]) boulder(g, px, py, R, r, ['#7a7a72', '#6a6a64', '#8a8a80']);
    ink(g, catmull([[120, 560], [140, 400], [110, 250], [60, 130]], false, 6), 34, { col: css('#3a3028'), t0: 0, t1: 0.7, min: 0.3, seed: 3 }); ink(g, catmull([[128, 380], [230, 300], [330, 280]], false, 5), 16, { col: css('#3a3028'), t0: 0, t1: 0.8, min: 0.2, seed: 4 }); ink(g, catmull([[114, 280], [40, 200], [-30, 190]], false, 5), 13, { col: css('#3a3028'), t0: 0, t1: 0.8, min: 0.2, seed: 5 }); } }));
// the pasture under Indra's storm (the hill itself is a separate painting, lifted by the shot)
const P_storm = () => plate('storm', () => landPlate(71, STORM, ['#5a7450', '#48603e', '#364a2e'], { gy: 880, clouds: SCLOUD, grass: ['#3a5a32', '#4a6e3c', '#2c4826'],
  back: (g, r) => { cumulus(g, 960, 150, 900, 130, SCLOUD, r, { n: 9 }); cumulus(g, 200, 330, 500, 90, SCLOUD, r, { n: 6 }); cumulus(g, 1800, 320, 520, 90, SCLOUD, r, { n: 6 }); ridge(g, r, 720, 80, 380, ['#2e3a40', '#38464c', '#263034'], 3); forestBack(g, r, 800, 6, ['#1a2a24', '#263a30', '#34503e', '#4a6a52'], 200, 90); hut(g, 180, 850, 0.8); hut(g, 1820, 846, 0.7); } }));
const P_hill = () => plate('hill', () => { const r = RNG(81); return makePlate(-700, -470, 1400, 560, 1.25, g => {
  const top = [[-660, 0]]; for (let x = -660; x <= 660; x += 30) { const u = x / 660; top.push([x, -430 * Math.pow(1 - u * u, 0.7) * (0.82 + 0.18 * fbm(x / 170, 1, 9, 3)) - 6]); } top.push([660, 0]);
  for (let x = 640; x >= -640; x -= 40) top.push([x, 26 + 22 * n1(x / 60, 5)]);
  paintRegion(g, top, '#5a8a48', r, { size: 22, dens: 2.4, stretch: 2.4, a: 0.32, colAt: (x, y, rr) => jit(stopsAt([[-440, '#86b060'], [-200, '#5a8a48'], [-40, '#4a6a3c'], [10, '#6a5238'], [60, '#4a3626']], y), rr, 12) });
  const rr = RNG(83); for (let i = 0; i < 16; i++) { const x = -560 + rr() * 1120, u = x / 660, y = -380 * Math.pow(1 - u * u, 0.7) * rr() * 0.8 - 30; boulder(g, x, y, 22 + rr() * 34, rr, ['#9a9a8a', '#8a8a7c', '#aaa898']); }
  for (const [x, h] of [[-380, 150], [-150, 190], [120, 170], [360, 140], [-10, 120]]) { const u = x / 660; tree(g, x, -400 * Math.pow(1 - u * u, 0.7) * 0.86, h, 10, VLEAF, r, { crownR: h * 0.42, lumps: 6 }); }
  for (let i = 0; i < 26; i++) { const x = -620 + rr() * 1240; ink(g, [[x, 20 + 20 * n1(x / 60, 5)], [x + (rr() - 0.5) * 20, 50 + rr() * 34]], 4, { col: css('#4a3626'), a: 0.8, t0: 0, t1: 0.8, min: 0.2, seed: i }); }
  inkLoop(g, densify(top, true, 16), 4, { col: css('#2a3a22'), a: 0.5, seed: 6 }); paperOver(g, 1400, 560, 0.3); }); });
// the wrestling ground of Mathura: tiers of spectators, pennants, sand
const P_arena = () => plate('arena', () => landPlate(91, [[0, '#6f9cc8'], [400, '#c8d0c0'], [760, '#f0dcb0']], ['#e6cc98', '#d6b880', '#b89860'], { gy: 810, clouds: CLOUD,
  back: (g, r) => { for (let k = 0; k < 3; k++) { const y = 560 + k * 86; slab(g, -80, y, 2160, y + 96, ['#c9987a', '#b88668', '#a8765a'][k], '#7a4a3c', { sw: 8, seed: k, lw: 2 }); armyRow(g, r, -70, 2150, y + 8, 1.5 + k * 0.25, ['#c8473c', '#d98a3a', '#e9c46a', '#f1ece0', '#5f9a6a', '#5a3a7a', '#3f6fb8']); }
    for (let x = 60; x < 2160; x += 260) { seam(g, [[x, 560], [x, 420]], 5, css('#6a4a2a'), x); fillPts(g, [[x, 420], [x + 70, 440], [x, 462]], css(x % 520 < 260 ? '#c8473c' : '#e9b83a')); } },
  front: (g, r) => { paintRegion(g, [[300, 850], [1620, 850], [1900, 1120], [20, 1120]], '#ecd8a8', r, { size: 30, dens: 1.6, a: 0.26, cols: ['#ecd8a8', '#e0c890', '#f2e2b8'], stretch: 3 }); } }));
// Dwarka: sky and a golden city on its rock (the sea is drawn moving)
const P_sea = () => plate('sea', () => landPlate(101, [[0, '#4f86c8'], [330, '#f0c090'], [560, '#fbe2a8'], [700, '#fdf0c8']], ['#000000', '#000000', '#000000'], { gy: 1300, clouds: CLOUDW,
  back: (g, r) => { glow(g, 420, 600, 620, '#fff2c8', 0.9); water(g, r, 650, 1140, ['#8fc8d8', '#2f7ea8'], '#fff2d0');
    paintRegion(g, catmull([[620, 668], [700, 610], [900, 590], [1500, 588], [1800, 610], [1900, 668]], true, 5), '#a88a6a', r, { size: 16, dens: 2, stretch: 3, a: 0.3, cols: ['#a88a6a', '#98785a', '#b89a7a'] });
    const r1 = RNG(13); skyline(g, r1, 760, 1780, 560, { h: 0.9, w: 0.7, cols: ['#c9962a', '#b8862a', '#d9a83a'], sh: '#6a4a1a', dome: '#e9c46a', flag: '#c8473c', win: '#6a3a1a' });
    const r2 = RNG(14); skyline(g, r2, 700, 1840, 612, { h: 1.3, w: 1.0, cols: ['#e9bc4a', '#d9a83a', '#f2cc5a', '#c9962a'], sh: '#7a5214', dome: '#f6dc7a', flag: '#c8473c', win: '#7a4a1a', trim: '#b8472c' });
    slab(g, 680, 606, 1860, 640, '#d9a83a', '#96701e', { sw: 6, seed: 4, lw: 2 }); for (let x = 700; x < 1850; x += 44) fillPts(g, rectP(x, 594, x + 22, 608), css('#d9a83a')); } }));
// Kurukshetra at dawn, the two armies far off on either side
const P_field = () => plate('field', () => { const r = RNG(111); return makePlate(-80, -60, 2240, 1200, 1.25, g => {
  g.save(); g.translate(-80, -60); paintSky(g, 2240, 860, DAWN, r, { n: 1500, var: 6 }); g.restore(); glow(g, 1000, 680, 620, '#fff2c8', 0.9);
  cumulus(g, 380, 250, 520, 100, CLOUDW, r, { n: 6, front: 0 }); cumulus(g, 1640, 200, 460, 90, CLOUDW, r, { n: 5 });
  const far = [[-80, 800]]; for (let x = -80; x <= 2160; x += 20) far.push([x, 690 - 40 * Math.max(0, Math.sin(x / 360 + 2)) * (0.6 + 0.4 * fbm(x / 140, 2, 5, 2))]); far.push([2160, 800]);
  paintRegion(g, far, '#b8a0a0', r, { size: 14, dens: 2, stretch: 3, a: 0.3, cols: ['#b8a0a0', '#c8b0a8', '#a89098'] });
  paintRegion(g, [[-80, 710], [2160, 710], [2160, 1140], [-80, 1140]], '#d9b070', r, { size: 18, dens: 2, stretch: 4, a: 0.3, colAt: (x, y, rr) => jit(stopsAt([[710, '#ecd09a'], [860, '#d9b070'], [1140, '#b88a50']], y), rr, 10) });
  for (let k = 0; k < 4; k++) { const y = 726 + k * 20, s = 0.8 + k * 0.28; armyRow(g, r, -80, 640 - k * 50, y, s, ['#c8473c', '#d98a3a', '#e9c46a', '#f1ece0'], '#f08a2a'); armyRow(g, r, 1360 + k * 50, 2160, y, s, ['#5a3a7a', '#33363e', '#4f5a7a', '#7a2c3a'], '#5a3a7a'); }
  hazeBand(g, -80, 2160, 800, 50, '#f6e6c4', 0.35, r);
  for (let i = 0; i < 40; i++) { const x = -80 + r() * 2240, y = 880 + r() * 240; ink(g, [[x, y], [x + 30 + r() * 60, y + (r() - 0.5) * 6]], 3, { col: css('#a87a44'), a: 0.35, t0: 0.4, t1: 0.4, min: 0.2, seed: i }); }
  paperOver(g, 2240, 1200, 0.3); }); });
// the forest at dusk, a great tree to rest under
const P_woods = () => plate('woods', () => landPlate(121, [[0, '#4a4a78'], [380, '#b87a6a'], [760, '#f0c890']], ['#7a9058', '#607846', '#485e36'], { gy: 840, grass: ['#3e5a30', '#567240', '#6e8a4e', '#2e4826'],
  back: (g, r) => { glow(g, 1500, 640, 560, '#ffe2a8', 0.7); ridge(g, r, 600, 180, 420, ['#6a6a88', '#767690', '#5e5e7c'], 5); forestBack(g, r, 800, 7, ['#22342c', '#30483a', '#44624a', '#628260'], 420, 200); forestBack(g, r, 840, 5, ['#1e3024', '#2e4a30', '#466a3e', '#6a9052'], 360, 220); },
  front: (g, r) => { tree(g, 1380, 950, 820, 70, ['#1e3024', '#2e4a30', '#466a3e', '#6a9052'], r, { crownR: 350, lumps: 12, line: P.ink }); g.save(); g.globalCompositeOperation = 'soft-light'; for (let i = 0; i < 4; i++) fillPts(g, [[1100 + i * 260, -60], [1220 + i * 260, -60], [900 + i * 260, 1140], [700 + i * 260, 1140]], css(P.sun, 0.25)); g.restore();
    for (let i = 0; i < 26; i++) flower(g, -40 + r() * 2200, 960 + r() * 170, 5 + r() * 5, ['#f6d24a', '#f1ece0', '#c86ad8'][i % 3]); } }));
// the night of Janmashtami: a lane of houses with lit windows
const P_fest = () => plate('fest', () => landPlate(131, NIGHTK, ['#5a4a5a', '#4a3c4c', '#382c3c'], { gy: 806, stars: true,
  back: (g, r) => { moon(g, 1640, 150, 70); const rr = RNG(77); skyline(g, rr, -60, 2200, 800, { h: 1.2, cols: ['#6a5270', '#5a4664', '#7a607e', '#624c6e'], sh: '#2a2440', dome: '#8a729a', win: '#ffd98a', trim: '#8a4a5a', flag: '#e8843a' });
    const r2 = RNG(78); skyline(g, r2, -60, 500, 900, { h: 1.7, w: 1.3, cols: ['#8a6a70', '#7a5c66'], sh: '#3a2a40', dome: '#a88a9a', win: '#ffe2a0', trim: '#b8563a' }); const r3 = RNG(79); skyline(g, r3, 1500, 2200, 900, { h: 1.7, w: 1.3, cols: ['#8a6a70', '#7a5c66'], sh: '#3a2a40', dome: '#a88a9a', win: '#ffe2a0', trim: '#b8563a' }); } }));
