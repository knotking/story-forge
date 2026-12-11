// ---------- "महाभारत": lettering, the title and the parva cards, creatures, things and painted places ----------
// Much of this is the kit of the Ramayana, Gita and Krishna films (lettering, horse, army rows, halls, the field), copied here so this story stands alone.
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
  const ns = o.size ?? 38, w = Math.max(hiW(g, name, ns, 600), note ? hiW(g, note, 25) : 0) + 44, h = note ? 100 : 62, yy = y - 10 * (1 - E.out3(a));
  plaque(g, x - w / 2, yy - h, w, h, 0.66 * a);
  hi(g, name, x, yy - h + 45, ns, { weight: 600, a, col: '#ffe2a0', edge: false });
  if (note) hi(g, note, x, yy - 18, 25, { a: a * 0.96, edge: false });
}
// a card of words across the top of the picture (a place, a vow, a count)
function banner(g, t, t0, t1, text, sub, o = {}) { const a = Math.min(seg(t, t0, t0 + 0.4), 1 - seg(t, t1 - 0.4, t1)); if (a <= 0) return;
  const size = o.size ?? 46, w = Math.max(hiW(g, text, size, 600), sub ? hiW(g, sub, 28) : 0) + 80, h = sub ? 132 : 86, x = o.x ?? 960, y = o.y ?? 150;
  plaque(g, x - w / 2, y, w, h, 0.62 * a, '#141028'); g.fillStyle = css(GOLD, 0.9 * a); g.fillRect(x - w / 2 + 14, y, w - 28, 4);
  hi(g, text, x, y + 60, size, { weight: 600, a, col: '#ffe9b0', edge: false }); if (sub) hi(g, sub, x, y + 106, 28, { a: a * 0.95, edge: false }); }
const LN = (id, k = 1) => LINE(id + '-s' + k);                       // { t, d } of a scene's k-th line
const at = (id, k, f) => { const l = LN(id, k); return l.t + l.d * f; };   // the moment a fraction f of the way through that line
// the parvas the film walks through: the scene each starts on, which of the eighteen it is, its name, what it holds
const CHAPS = [['kuru', 'पर्व १', 'आदि पर्व', 'कुरुवंश, पांडव और कौरव'], ['dice', 'पर्व २', 'सभा पर्व', 'जुए का खेल'], ['forest', 'पर्व ३ और ४', 'वन पर्व · विराट पर्व', 'वनवास और अज्ञातवास'],
  ['peace', 'पर्व ५', 'उद्योग पर्व', 'शांति का अंतिम प्रयास'], ['field', 'पर्व ६', 'भीष्म पर्व', 'कुरुक्षेत्र'], ['abhimanyu', 'पर्व ७', 'द्रोण पर्व', 'चक्रव्यूह'], ['kunti', 'पर्व ८', 'कर्ण पर्व', 'कर्ण और अर्जुन'],
  ['gada', 'पर्व ९', 'शल्य पर्व', 'अठारहवाँ दिन'], ['grief', 'पर्व ११ और १२', 'स्त्री पर्व · शांति पर्व', 'शोक और राजधर्म'], ['journey', 'पर्व १७ और १८', 'महाप्रस्थानिक पर्व · स्वर्गारोहण पर्व', 'अंतिम यात्रा']];
const T_END = LN('closing', 1).t + LN('closing', 1).d + 0.6;      // the end card comes up here
function overlay(g, t) {
  // the opening title: large, with its hook, gone before the first parva card
  const ta = Math.min(seg(t, 0.5, 1.5), 1 - seg(t, CUE.kuru - 1.4, CUE.kuru - 0.5));
  if (ta > 0) { glow(g, 960, 400, 720, '#3a1a10', 0.55 * ta); hi(g, B.title, 960, 440, 190, { weight: 700, a: ta, col: '#ffe9b0' });
    g.fillStyle = css(GOLD, 0.85 * ta); g.fillRect(960 - 300 * E.out3(ta), 490, 600 * E.out3(ta), 4);
    hi(g, B.hook, 960, 566, 52, { a: ta * seg(t, 1.2, 2.0) }); }
  let ch = null, nx = T_END - 1.5; for (let i = 0; i < CHAPS.length; i++) if (CUE[CHAPS[i][0]] <= t) { ch = CHAPS[i]; nx = i + 1 < CHAPS.length ? CUE[CHAPS[i + 1][0]] : T_END - 1.5; }
  if (ch) { const c = CUE[ch[0]];
    const b = Math.min(seg(t, c + 0.15, c + 0.6), 1 - seg(t, c + 2.1, c + 2.5));      // the card that opens a parva
    if (b > 0) { g.fillStyle = css('#1a1024', 0.66 * b); g.fillRect(0, 360, W, 330); for (const y of [360, 690]) { g.fillStyle = css(GOLD, 0.8 * b); g.fillRect(0, y - 3, W, 6); }
      const sz = Math.min(120, 120 * 1640 / hiW(g, ch[2], 120, 600));
      hi(g, ch[1], W / 2, 432, 34, { a: b, col: '#ffe2a0' }); hi(g, ch[2], W / 2, 520 + sz * 0.42, sz, { weight: 600, a: b }); hi(g, ch[3], W / 2, 650, 40, { a: b * 0.95 }); }
    const a = Math.min(seg(t, c + 2.5, c + 3.0), 1 - seg(t, nx - 0.7, nx - 0.25));     // then its name stays in the corner
    if (a > 0) { const w = hiW(g, ch[2], 34, 600); plaque(g, 56, 50, w + 48, 64, 0.5 * a, '#141028'); g.fillStyle = css(GOLD, a); g.fillRect(56, 50, 6, 64); hi(g, ch[2], 82, 94, 34, { weight: 600, a, align: 'left', col: '#ffe9b8', edge: false }); } }
  // the end card
  const ea = seg(t, T_END, T_END + 1.2);
  if (ea > 0) { glow(g, 960, 400, 720, '#3a1a10', 0.6 * ea); hi(g, B.title, 960, 400, 160, { weight: 700, a: ea, col: '#ffe9b0' }); g.fillStyle = css(GOLD, 0.85 * ea); g.fillRect(660, 444, 600, 4);
    hi(g, 'यतो धर्मस्ततो जयः', 960, 530, 60, { weight: 600, a: ea * seg(t, T_END + 0.5, T_END + 1.4), col: '#ffe2a0' });
    hi(g, 'जहाँ धर्म है, वहीं विजय है', 960, 590, 36, { a: ea * seg(t, T_END + 0.8, T_END + 1.7) });
    const na = ea * seg(t, T_END + 1.2, T_END + 2.1); plaque(g, 330, 628, 1260, 54, 0.55 * na, '#141028'); hi(g, 'महर्षि व्यास के महाभारत की परंपरागत कथा; अलग-अलग पाठों में इसके प्रसंग कुछ अलग मिलते हैं।', 960, 665, 28, { a: 0.95 * na, edge: false }); }
}
const gcels = (g, pts, base, sh, s, seed, ex) => cels(g, pts, Object.assign({ base, sh, sw: 8 * s, L: LIGHT, line: P.ink, lw: Math.max(1.3, 2.6 * s), seed }, ex));
const who = (g, w, x, y, s, o) => person(g, x, y, s, Object.assign({ who: w }, o));
const sitY = (ground, s) => ground + SITF * s, seatY = (ground, s) => ground + SITC * s;
const fold = (x, y, s, dx = 0) => ({ reachL: [x - 4 + dx, y - 250 * s], reachR: [x + 4 + dx, y - 250 * s], bendL: -1, bendR: -1 });   // hands joined at the chest (y = the feet of someone standing)
const hop = (tt, a, h = 16) => -h * Math.sin(Math.PI * seg(tt, a, a + 0.45));
// draw a group at one opacity (the ink helpers set their own alpha, so a group has to be drawn aside and laid in whole)
let LAY = null;
function layer(g, a, fn) { if (a <= 0) return null; if (a >= 1) return fn(g); if (!LAY) LAY = mk(W * SC, H * SC); const c = LAY.getContext('2d'); c.setTransform(1, 0, 0, 1, 0, 0); c.clearRect(0, 0, LAY.width, LAY.height); c.globalAlpha = 1; c.setTransform(g.getTransform());
  const out = fn(c); g.save(); g.setTransform(1, 0, 0, 1, 0, 0); g.globalAlpha = a; g.drawImage(LAY, 0, 0); g.restore(); return out; }
const krishna = (g, x, y, s, o) => person(g, x, y, s, Object.assign({ who: 'krishnaK', smile: 0.6 }, o));

// ---------- things ----------
function conch(g, x, y, s, rot = 0) { const T = p => xf(p, mat(x, y, rot, s)); gcels(g, T(catmull([[-34, 0], [-10, -22], [26, -16], [44, 0], [26, 16], [-10, 20]], true, 5)), '#f6f1e6', '#cfc6b4', s, 2); seam(g, T([[-6, -14], [6, 0], [-6, 14]]), 2 * s, css('#b8a890'), 3); }
function garland(g, a, b, sag, col = '#f08a2a') { const n = 12; for (let i = 0; i <= n; i++) { const u = i / n, p = [lerp(a[0], b[0], u), lerp(a[1], b[1], u) + sag * Math.sin(Math.PI * u)]; fillPts(g, ring(p[0], p[1], 8, 8, 8), css(i % 2 ? col : '#f6d24a')); } }
function crownP(g, x, y, s, rot = 0, col = '#d9a83a', sh = '#96701e') { const T = p => xf(p, mat(x, y, rot, s)); gcels(g, T([[-46, 0], [-51, -25], [-34, -20], [-27, -54], [-10, -64], [0, -94], [10, -64], [27, -54], [34, -20], [51, -25], [46, 0]]), col, sh, s, 87); fillPts(g, T(ring(0, -14, 6.5, 6.5, 10)), css(RED)); fillPts(g, T(ring(0, -48, 4.5, 4.5, 10)), css('#3f9a6a')); }
function throne(g, x, y, s, wide = 1, col = '#9a2c2c', sh = '#661c1c') { const T = p => xf(p, mat(x, y, 0, s)), w = 120 * wide, back = catmull([[-w, -120], [-w, -430], [-w * 0.5, -470], [0, -540], [w * 0.5, -470], [w, -430], [w, -120]], true, 4);
  gcels(g, T(back), col, sh, s, 2, { sw: 14 * s, after: gg => { fillPts(gg, T(ring(0, -470, 26, 26, 14)), css(GOLD)); } }); inkLoop(g, T(densify(back, true, 10)), 9 * s, { col: css(GOLD), seed: 3 });
  gcels(g, T(rectP(-w - 30, -130, w + 30, -96)), GOLD, GOLDSH, s, 4); gcels(g, T(rectP(-w - 10, -98, w + 10, 0)), col, sh, s, 5, { after: gg => fillPts(gg, T(rectP(-w - 10, -20, w + 10, 0)), css(GOLD)) });
  for (const k of [-1, 1]) gcels(g, T(rectP(k * (w + 6) - 22, -230, k * (w + 6) + 22, -120)), GOLD, GOLDSH, s, 6 + k); }
function hut(g, x, y, s) { const T = p => xf(p, mat(x, y, 0, s));
  gcels(g, T(rectP(-150, -190, 150, 0)), '#d9b888', '#a8845a', s, 3, { after: gg => { fillPts(gg, T(rectP(-150, -40, 150, 0)), css('#b8563a')); } });
  fillPts(g, T(rectP(-44, -140, 44, 0)), css('#3a2a20'));
  gcels(g, T([[-210, -176], [0, -360], [210, -176], [170, -160], [-170, -160]]), '#b8a45a', '#8a7a3c', s, 4, { sw: 16 * s, after: gg => { for (let i = -8; i <= 8; i++) seam(gg, T([[i * 6, -350], [i * 25, -166]]), 2.6 * s, css('#7a6a30'), i + 20, 0.7); } }); }
function spear(g, x, y, h) { ink(g, [[x, y], [x, y - h]], 6, { col: css('#6a4a2a'), t0: 0, t1: 0, min: 0.9 }); fillPts(g, [[x - 10, y - h], [x, y - h - 44], [x + 10, y - h]], css('#c9ccd2')); }
function moon(g, x, y, R, a = 1) { glow(g, x, y, R * 5, '#dfe6ff', 0.5 * a); fillPts(g, ring(x, y, R, R, 44), css('#f6f1dc', a)); fillPts(g, ring(x - R * 0.28, y - R * 0.2, R * 0.18, R * 0.14, 12), css('#dcd6c0', 0.6 * a)); fillPts(g, ring(x + R * 0.3, y + R * 0.32, R * 0.25, R * 0.18, 12), css('#dcd6c0', 0.5 * a)); }
function sunDisc(g, x, y, R, col = '#fff2c8', a = 1) { glow(g, x, y, R * 6, col, 0.7 * a); fillPts(g, ring(x, y, R, R, 44), css(mixv(col, '#ffffff', 0.4), a)); }
// a palm-leaf book and a stylus
function leaves(g, x, y, s) { const T = p => xf(p, mat(x, y, -0.05, s)); for (let i = 2; i >= 0; i--) gcels(g, T(rectP(-110, -14 - i * 9, 110, -i * 9)), '#e6d49a', '#b8a468', s, 3 + i, { lw: 1.6 }); for (let i = 0; i < 4; i++) seam(g, T([[-90, -30 + i * 4 - 2], [80 - i * 22, -30 + i * 4 - 2]]), 1.6, css('#5a4a2a'), i, 0.6); }
// a pair of long dice, tumbling when roll > 0
function dicePair(g, x, y, s, roll = 0, seed = 1) { for (const k of [0, 1]) { const a = (k ? 0.5 : -0.3) + roll * (5 + 3 * k) * (k ? 1 : -1), px = x + (k ? 34 : -30) * s, py = y - Math.abs(Math.sin(roll * Math.PI * (2 + k))) * 46 * s * (roll > 0 && roll < 1 ? 1 : 0), T = p => xf(p, mat(px, py, a, s));
  gcels(g, T(rectP(-30, -11, 30, 11)), '#f6f1e2', '#cfc6b0', s, 3 + k, { lw: 1.8 }); for (const dx of [-18, -6, 6, 18]) if ((dx + seed * 7 + k * 5) % 3) fillPts(g, T(ring(dx, 0, 3, 3, 8)), css(RED)); } }
// the cross-shaped cloth board of the dice game, lying on the floor
function diceBoard(g, x, y, s) { const T = p => xf(p, [s, 0, 0.5 * s, 0.34 * s, x, y]);
  gcels(g, T(rectP(-70, -230, 70, 230)), '#d9c490', '#a8945e', s, 2, { sw: 0 }); gcels(g, T(rectP(-230, -70, 230, 70)), '#d9c490', '#a8945e', s, 3, { sw: 0 });
  for (let i = -3; i <= 3; i++) { seam(g, T([[i * 46 + 23, -70], [i * 46 + 23, 70]]), 1.6, css('#7a5a2a'), i, 0.7); seam(g, T([[-70, i * 46 + 23], [70, i * 46 + 23]]), 1.6, css('#7a5a2a'), i + 9, 0.7); }
  fillPts(g, T(rectP(-70, -70, 70, 70)), css('#b8472c')); for (const [px, py, c] of [[-150, 20, '#3f6fb8'], [-120, -30, '#3f6fb8'], [140, 10, '#e9b83a'], [30, 150, '#3f8a5a'], [-20, -160, '#1e1a1c']]) fillPts(g, T(ring(px, py, 13, 13, 10)), css(c)); }
// the swayamvara's target: a pole with a turning wheel and a fish on it, and a wide bowl of water at its foot. Returns where the fish's eye is.
function fishPole(g, x, y, t, hit = 0) { const top = [x, y - 560];
  gcels(g, catmull([[x - 130, y - 46], [x + 130, y - 46], [x + 100, y + 6], [x - 100, y + 6]], true, 5), '#c9a04a', '#8f6a24', 1, 3); fillPts(g, ring(x, y - 44, 116, 15, 22), css('#6fa8c8')); fillPts(g, ring(x + 20, y - 46, 50, 5, 14), css('#dff0f6', 0.8));
  ink(g, [[x, y - 40], top], 14, { col: css('#7a4a2a'), t0: 0, t1: 0, min: 0.9 }); fillPts(g, rectP(x - 14, y - 330, x + 14, y - 316), css(GOLD));
  const a = hit ? 2.2 : t * 2.6; inkLoop(g, ring(top[0], top[1], 92, 30, 28), 6, { col: css(GOLD), seed: 4 }); for (let i = 0; i < 6; i++) { const p = [top[0] + Math.cos(a + i * TAU / 6) * 92, top[1] + Math.sin(a + i * TAU / 6) * 30]; ink(g, [top, p], 3, { col: css(GOLDSH), t0: 0, t1: 0, min: 0.9, seed: i }); }
  const fx = top[0] + Math.cos(a) * 92, fy = top[1] + Math.sin(a) * 30 - 34;
  gcels(g, catmull([[fx - 44, fy], [fx - 14, fy - 19], [fx + 26, fy - 12], [fx + 40, fy], [fx + 26, fy + 12], [fx - 14, fy + 19]], true, 5), '#e8843a', '#b0501f', 1, 6); fillPts(g, [[fx - 40, fy], [fx - 66, fy - 20], [fx - 58, fy], [fx - 66, fy + 20]], css('#e8843a')); fillPts(g, ring(fx + 22, fy - 3, 5, 5, 8), css('#fff6e2')); fillPts(g, ring(fx + 22, fy - 3, 2.2, 2.2, 6), css(P.ink));
  return [fx + 22, fy - 3]; }
// a small wooden bird on a branch. Returns where its eye is.
function woodBird(g, x, y, s) { const T = p => xf(p, mat(x, y, 0, s)); gcels(g, T(catmull([[-40, -10], [-10, -34], [26, -30], [40, -10], [20, 6], [-20, 8]], true, 5)), '#c8884a', '#8f5a2a', s, 3); gcels(g, T(ring(38, -34, 17, 16, 12)), '#c8884a', '#8f5a2a', s, 4);
  fillPts(g, T([[52, -36], [72, -31], [52, -27]]), css('#e9b83a')); fillPts(g, T([[-36, -8], [-70, -22], [-64, 2]]), css('#8f5a2a')); fillPts(g, T(ring(42, -37, 4.4, 4.4, 8)), css('#fff6e2')); fillPts(g, T(ring(42, -37, 2, 2, 6)), css(P.ink)); return T([[42, -37]])[0]; }
// a round straw target on legs
function butt(g, x, y, s) { for (const k of [-1, 1]) ink(g, [[x + k * 50 * s, y], [x, y - 150 * s]], 9 * s, { col: css('#6a4a2a'), t0: 0, t1: 0, min: 0.9, seed: k + 2 }); for (const [R, c] of [[100, '#f1ece0'], [72, '#c8473c'], [44, '#f1ece0'], [18, '#c8473c']]) gcels(g, ring(x, y - 190 * s, R * s * 0.7, R * s, 22), c, mixv(c, '#3a2010', 0.25), s, R, { sw: R > 90 ? 8 * s : 0, lw: R > 90 ? 2.4 : 1 }); }
// a bed of arrows: shafts standing in the ground from x0 to x1, their tops along the line y; three more make a pillow at the head
function arrowBed(g, x0, x1, ground, y) { const n = Math.round((x1 - x0) / 26); for (let i = 0; i <= n; i++) { const x = lerp(x0, x1, i / n), lean = (hash(i, 9) - 0.5) * 26; ink(g, [[x + lean, ground + 6 * hash(i, 3)], [x, y + 8 * hash(i, 5)]], 5.5, { col: css(i % 3 ? '#a8743f' : '#7a4a2a'), t0: 0, t1: 0, min: 0.9, seed: i }); } }
// the house of lac: a pleasure palace of timber and resin. burn 0..1
function lacHouse(g, x, y, s, t, burn = 0) { const T = p => xf(p, mat(x, y, 0, s)), wall = mixv('#c9783a', '#3a1a10', 0.5 * burn), wsh = mixv('#8f4a1c', '#1a0c08', 0.5 * burn);
  if (burn > 0) glow(g, x, y - 200 * s, 900 * s, '#ff9a3a', 0.55 * burn);
  gcels(g, T(rectP(-300, -210, 300, 0)), wall, wsh, s, 3, { sw: 14 * s, after: gg => { for (let i = -3; i <= 3; i++) if (i) fillPts(gg, T(rectP(i * 80 - 20, -150, i * 80 + 20, -70)), css(burn > 0.15 ? '#ffd070' : '#ffe2a0', 0.9)); fillPts(gg, T(rectP(-34, -130, 34, 0)), css(burn > 0.15 ? '#ffb040' : '#4a2a16')); } });
  gcels(g, T([[-350, -200], [-200, -330], [200, -330], [350, -200]]), mixv('#a8482c', '#2a100a', 0.5 * burn), mixv('#6e2a1a', '#140806', 0.5 * burn), s, 4, { sw: 12 * s });
  gcels(g, T(rectP(-130, -420, 130, -326)), wall, wsh, s, 5, { after: gg => fillPts(gg, T(rectP(-24, -400, 24, -340)), css(burn > 0.3 ? '#ffd070' : '#ffe2a0', 0.9)) }); gcels(g, T([[-170, -414], [0, -520], [170, -414]]), mixv('#a8482c', '#2a100a', 0.5 * burn), mixv('#6e2a1a', '#140806', 0.5 * burn), s, 6);
  if (burn > 0) { for (const [dx, dy, k, sd] of [[-220, -200, 1.5, 1], [-60, -330, 1.9, 2], [120, -330, 1.6, 3], [250, -200, 1.4, 4], [0, -500, 1.7, 5], [-140, -60, 1.2, 6], [170, -60, 1.3, 7]]) fire(g, x + dx * s, y + dy * s, k * s * burn * (0.6 + 0.4 * seg(burn, sd * 0.1, 1)), t, sd, burn); smoke(g, x, y - 480 * s, t, 0.5 * burn, 2.2 * s, 5, '#2a2228'); } }
// the endless sari: a band of cloth from a to b that ripples toward b, drawn in her colours
function clothBand(g, t, a, b, w, sag, col, border) { const c = []; for (let i = 0; i <= 22; i++) { const u = i / 22; c.push([lerp(a[0], b[0], u), lerp(a[1], b[1], u) + sag * Math.sin(Math.PI * u) + Math.sin(u * 9 - t * 7) * w * 0.22 * Math.sin(Math.PI * u)]); }
  const band = rib(c, w, 0, 1, () => 1); gcels(g, band, col, mixv(col, '#2a0a14', 0.35), 1, 4, { sw: 6, after: gg => { fillPts(gg, rib(c.map(p => [p[0], p[1] + w * 0.4]), w * 0.2, 0, 1, () => 1), css(border)); for (let i = 0; i < 9; i++) { const u = ((i / 9 + t * 0.5) % 1), p = c[Math.floor(u * 22)]; seam(gg, [[p[0] - 4, p[1] - w * 0.45], [p[0] + 6, p[1] + w * 0.3]], 2.4, css(mixv(col, '#2a0a14', 0.4)), i, 0.6); } } }); }
// a heap of cloth on the floor, n folds high (n may be fractional: the top fold is still arriving)
const CLOTHS = ['#c2334e', '#e9b83a', '#3f8a5a', '#e8743a', '#5f8fd0', '#a03a7a', '#f1ece0', '#c2334e', '#f2c230', '#2f8a8a', '#d9406a', '#e8843a'];
function clothHeap(g, x, y, n) { for (let i = 0; i < Math.ceil(n); i++) { const row = Math.floor(Math.sqrt(i * 0.9)), k = Math.min(1, n - i), w = 150 - row * 8, dx = (hash(i, 3) - 0.5) * (300 - row * 34), yy = y - row * 30 - 6 * hash(i, 5), c = CLOTHS[i % CLOTHS.length];
  gcels(g, catmull([[x + dx - w * 0.5 * k, yy], [x + dx - w * 0.3 * k, yy - 34 * k], [x + dx + w * 0.2 * k, yy - 40 * k], [x + dx + w * 0.5 * k, yy - 8], [x + dx + w * 0.3 * k, yy + 6]], true, 5), c, mixv(c, '#2a0a14', 0.35), 1, 10 + i, { sw: 7, lw: 2 }); } }
// the chakravyuha seen from above: rings of soldiers, each with one gap, the gaps on opposite sides so the way in winds. show = how many rings are formed (from the outside), shut = rings closed behind
const VY = { cx: 960, cy: 545, n: 6, r0: 70, dr: 54 };
const vyGap = k => (k % 2 ? -Math.PI / 2 : Math.PI / 2);
function vyuha(g, t, show = 6, shut = 0) { for (let k = VY.n - 1; k >= 0; k--) { const vis = clamp(show - (VY.n - 1 - k)); if (vis <= 0) continue; const R = VY.r0 + k * VY.dr, n = Math.round(R * 0.26), ga = vyGap(k), closed = shut > (VY.n - 1 - k);
  for (let i = 0; i < n; i++) { const a = i / n * TAU + k * 0.4, da = Math.atan2(Math.sin(a - ga), Math.cos(a - ga)); if (!closed && Math.abs(da) < 34 / R) continue; if (i / n > vis) continue;
    const x = VY.cx + Math.cos(a) * R, y = VY.cy + Math.sin(a) * R, c = closed && Math.abs(da) < 34 / R ? '#c8372c' : (i % 5 === 0 ? '#7a2c4a' : (k % 2 ? '#5a3a7a' : '#4f4a6a'));
    fillPts(g, ring(x, y, 12, 12, 10), css(c)); fillPts(g, ring(x - 2, y - 3, 6, 6, 8), css('#b98056')); ink(g, [[x, y], [x + Math.cos(a) * 18, y + Math.sin(a) * 18]], 2.4, { col: css('#c9ccd2'), t0: 0, t1: 0.3, min: 0.5, seed: i }); } }
  if (show >= VY.n) { fillPts(g, ring(VY.cx, VY.cy, 26, 26, 14), css('#f1ece0')); fillPts(g, ring(VY.cx, VY.cy, 15, 15, 12), css('#d98a3a')); } }
// where someone who has gone a fraction u of the way in is
function vyPath(u) { const segs = VY.n, f = clamp(u) * segs, i = Math.min(segs - 1, Math.floor(f)), v = f - i, k = VY.n - 1 - i, R = VY.r0 + k * VY.dr, ga = vyGap(k);
  if (v < 0.25) { const rr = lerp(R + VY.dr * 0.5, R - VY.dr * 0.5, v / 0.25); return [VY.cx + Math.cos(ga) * rr, VY.cy + Math.sin(ga) * rr]; }
  if (k === 0) { const rr = lerp(R - VY.dr * 0.5, 0, (v - 0.25) / 0.75); return [VY.cx + Math.cos(ga) * rr, VY.cy + Math.sin(ga) * rr]; }
  const a = ga + (i % 2 ? 1 : -1) * Math.PI * (v - 0.25) / 0.75, rr = R - VY.dr * 0.5; return [VY.cx + Math.cos(a) * rr, VY.cy + Math.sin(a) * rr]; }
// ---------- creatures ----------
function horse(g, x, y, s, t, run, o = {}) {
  const T = p => xf(p, mat(x, y, 0, s * (o.flip ? -1 : 1), s)), base = o.col || '#f6f4ee', sh = o.sh || '#c4c4cc', C = { sw: 9 * s, L: LIGHT, line: P.ink, lw: 2.6 * s }, ph = o.ph || 0, up = -8 * Math.abs(Math.sin(t * 9 + ph)) * run, mane = o.mane || '#d9d6d0';
  ink(g, T(catmull([[-118, -226 + up], [-170, -190 + up], [-176 - 30 * run, -110 + up]], false, 5)), 12 * s, { col: css(mane), t0: 0.1, t1: 0.7, min: 0.3, seed: 2 });
  for (const [hx, k] of [[-80, 0], [70, 1.6], [-62, 3.1], [88, 4.7]]) { const sw = 46 * Math.sin(t * 9 + k + ph) * run, knee = [hx + sw * 0.5, -86 + up], foot = [hx + sw, -4 - 14 * Math.max(0, Math.cos(t * 9 + k + ph)) * run];
    cels(g, T(capsule([hx, -160 + up], knee, 30, 20)), Object.assign({ base, sh, seed: 5 }, C)); cels(g, T(capsule(knee, foot, 18, 13)), Object.assign({ base, sh, seed: 6 }, C)); fillPts(g, T(rectP(foot[0] - 9, foot[1] - 4, foot[0] + 11, foot[1] + 8)), css('#4a3a2a')); }
  cels(g, T(ring(0, -200 + up, 122, 58, 26)), Object.assign({ base, sh, seed: 7 }, C));
  cels(g, T(capsule([86, -214 + up], [150, -322 + up], 74, 46)), Object.assign({ base, sh, seed: 8 }, C));
  cels(g, T(capsule([146, -328 + up], [222, -292 + up], 50, 30)), Object.assign({ base, sh, seed: 9 }, C));
  cels(g, T([[138, -348 + up], [150, -384 + up], [164, -346 + up]]), Object.assign({ base, sh, seed: 10 }, C));
  fillPts(g, T(ring(176, -318 + up, 4.5, 5.5, 10)), css(P.ink));
  ink(g, T(catmull([[136, -356 + up], [100, -310 + up], [70, -250 + up]], false, 5)), 16 * s, { col: css(mane), t0: 0.2, t1: 0.6, min: 0.3, seed: 11 });
  ink(g, T([[214, -296 + up], [160, -300 + up], [96, -262 + up]]), 3 * s, { col: css('#8f2f28'), t0: 0, t1: 0, min: 0.9 });
  return T([[96, -262 + up]])[0];
}
// the dog of the last journey: a plain village dog, sandy, one ear folded. o: flip, walk 0..1, sit, wag, shine 0..1
function dog(g, x, y, s, t, o = {}) { const f = o.flip ? -1 : 1, T = p => xf(p, mat(x, y, 0, s * f, s)), base = mixv('#c9a070', '#fff6d0', 0.7 * (o.shine || 0)), sh = mixv('#96703a', '#f0d890', 0.7 * (o.shine || 0)), wk = o.walk || 0, wag = Math.sin(t * 9) * (o.wag ?? 0.5);
  if (o.shine) glow(g, x, y - 90 * s, 300 * s, '#fff2c0', 0.7 * o.shine);
  if (o.sit) { ink(g, T(catmull([[-70, -20], [-108, -30], [-120 + wag * 14, -70]], false, 5)), 13 * s, { col: css(sh), t0: 0.1, t1: 0.6, min: 0.4, seed: 2 });
    gcels(g, T(catmull([[-80, 0], [-76, -70], [-30, -150], [26, -160], [46, -110], [20, -30], [10, 0]], true, 6)), base, sh, s, 3, { sw: 12 * s }); gcels(g, T(ring(-44, -22, 46, 28, 14)), base, sh, s, 4);
    for (const hx of [22, 44]) { gcels(g, T(capsule([hx, -120], [hx + 4, -10], 24, 17)), base, sh, s, 5 + hx); fillPts(g, T(ring(hx + 10, -5, 15, 8, 8)), css(sh)); }
    return dogHead(g, T, 44, -190, s, base, sh, o); }
  ink(g, T(catmull([[-98, -132], [-130, -170], [-118 + wag * 16, -214]], false, 5)), 13 * s, { col: css(sh), t0: 0.1, t1: 0.6, min: 0.4, seed: 2 });
  for (const [hx, k] of [[-74, 0], [62, 1.6], [-56, 3.1], [80, 4.7]]) { const sw = 26 * Math.sin(t * 8 + k) * wk, knee = [hx + sw * 0.5, -56], foot = [hx + sw, -4];
    gcels(g, T(capsule([hx, -104], knee, 34, 25)), base, sh, s, 5); gcels(g, T(capsule(knee, foot, 24, 20)), base, sh, s, 6); fillPts(g, T(ring(foot[0] + 6, foot[1], 13, 7, 8)), css(sh)); }
  gcels(g, T(catmull([[-108, -132], [-70, -172], [40, -176], [100, -160], [108, -112], [60, -80], [-60, -76], [-104, -96]], true, 6)), base, sh, s, 7, { sw: 12 * s });
  gcels(g, T(capsule([84, -136], [118, -176], 46, 36)), base, sh, s, 8);
  return dogHead(g, T, 128, -196 - 3 * Math.abs(Math.sin(t * 8)) * wk, s, base, sh, o); }
function dogHead(g, T, hx, hy, s, base, sh, o) { const up = o.lookUp ? -0.35 : 0, H = p => T(xf(p, mat(hx, hy, up, 1)));
  gcels(g, H(ring(0, 0, 36, 32, 16)), base, sh, s, 9); gcels(g, H(catmull([[18, -12], [62, -6], [70, 8], [56, 20], [18, 20]], true, 5)), base, sh, s, 10); fillPts(g, H(ring(66, 4, 7, 6, 8)), css(P.ink));
  gcels(g, H(catmull([[-22, -22], [-10, -46], [8, -26], [-6, -4]], true, 4)), sh, mixv(sh, '#000000', 0.2), s, 11); fillPts(g, H(ring(14, -6, 4.2, 5, 8)), css(P.ink)); seam(g, H([[30, 16], [44, 20], [58, 16]]), 2.2 * s, P.ink, 12); return H([[0, -40]])[0]; }
function deer(g, x, y, s, t, o = {}) { const f = o.flip ? -1 : 1, T = p => xf(p, mat(x, y, 0, s * f, s)), base = o.col || '#c99a5a', sh = o.sh || '#96703a', hy = o.head || 0;
  for (const hx of [-70, 64, -52, 80]) { gcels(g, T(capsule([hx, -130], [hx, -70], 20, 13)), base, sh, s, 5); gcels(g, T(capsule([hx, -70], [hx, -4], 12, 9)), base, sh, s, 6); }
  gcels(g, T(ring(0, -160, 96, 44, 24)), base, sh, s, 7, { after: gg => { for (let i = 0; i < 9; i++) fillPts(gg, T(ring(-60 + i * 15 + 6 * Math.sin(i * 2.1), -176 + 12 * Math.cos(i * 1.7), 6, 5, 8)), css('#fff6d0', 0.9)); } });
  gcels(g, T(capsule([70, -176], [116, -262 + hy], 44, 28)), base, sh, s, 8); gcels(g, T(catmull([[96, -286 + hy], [130, -300 + hy], [176, -262 + hy], [128, -246 + hy]], true, 5)), base, sh, s, 9);
  gcels(g, T([[100, -292 + hy], [84, -322 + hy], [112, -300 + hy]]), base, sh, s, 10);
  for (const k of [0, 1]) ink(g, T(catmull([[112 + k * 10, -300 + hy], [108 + k * 22, -350 + hy], [126 + k * 26, -392 + hy]], false, 4)), 5 * s, { col: css('#8a5a34'), t0: 0.05, t1: 0.6, min: 0.3, seed: k });
  fillPts(g, T(ring(140, -280 + hy, 4, 5, 10)), css(P.ink)); gcels(g, T(ring(-98, -176, 12, 10, 10)), '#fff6d0', '#d9c8a0', s, 11); }
// far-off rows of soldiers or spectators for a painted plate
function armyRow(g, r, x0, x1, y, s, cols, flagCol) {
  for (let x = x0; x < x1; x += 15 * s) { const c = cols[Math.floor(r() * cols.length)], yy = y + r() * 5 * s;
    if (flagCol) seam(g, [[x + 6 * s, yy], [x + 8 * s, yy - 44 * s - r() * 8 * s]], 1.4 * s, css('#4a3a2a'), 1);
    fillPts(g, rectP(x - 5 * s, yy - 24 * s, x + 5 * s, yy), css(c)); fillPts(g, ring(x, yy - 29 * s, 5 * s, 5 * s, 8), css('#b98056'));
    if (flagCol && r() < 0.08) { seam(g, [[x, yy], [x, yy - 74 * s]], 2 * s, css('#4a3a2a'), 2); fillPts(g, [[x, yy - 74 * s], [x + 26 * s, yy - 66 * s], [x, yy - 56 * s]], css(flagCol)); } } }
// a moving line of warriors in silhouette, spears up (from the Ramayana film's battle)
function host(g, t, x0, x1, y, s, col, seed, dir = 1) { const r = RNG(seed);
  for (let x = x0; x < x1; x += 34 * s) { const h = (60 + r() * 26) * s, bob = 4 * s * Math.sin(t * 5 + x), yy = y + r() * 14 * s + bob, lean = 0.12 * dir, hx = x + lean * h * 1.3;
    fillPts(g, capsule([x, yy], [x + lean * h, yy - h * 0.72], 20 * s, 22 * s), css(col)); fillPts(g, ring(hx, yy - h * 0.9, 11 * s, 12 * s, 10), css(col)); fillPts(g, [[hx - 10 * s, yy - h * 0.98], [hx, yy - h * 1.22], [hx + 10 * s, yy - h * 0.98]], css(col));
    ink(g, [[x - 16 * s * dir, yy], [x - 10 * s * dir, yy - h * 1.6]], 3 * s, { col: css(col), t0: 0, t1: 0.2, min: 0.6 }); if (r() < 0.12) fillPts(g, [[x - 10 * s * dir, yy - h * 1.6], [x - 10 * s * dir - 30 * s * dir, yy - h * 1.5], [x - 10 * s * dir, yy - h * 1.4]], css(col)); } }
// arrows crossing the sky: thin streaks, each a function of time
function arrowsSky(g, t, n, seed, dir, col, a = 0.8) { for (let i = 0; i < n; i++) { const h = hash(i, seed), u = (t * (0.35 + 0.25 * h) + hash(i, seed + 1)) % 1, x0 = dir > 0 ? 200 + h * 500 : 1720 - h * 500, x = x0 + dir * u * 1100, y = 620 - 380 * Math.sin(Math.PI * u) - 120 * hash(i, seed + 2), sl = -Math.cos(Math.PI * u) * 0.45;
  ink(g, [[x - dir * 46, y - sl * 46], [x, y]], 3.2, { col: css(col), a: a * Math.sin(Math.PI * u), t0: 0.8, t1: 0.05, min: 0.1, seed: i }); } }
// three horses in harness in front of a chariot at cx; returns where the reins meet
function team(g, cx, gy, t, run, cols = ['#e6e2d8', '#f0ede4', '#f6f4ee'], s = 0.95, flip = false) { let rein = null; const f = flip ? -1 : 1; [[520, -26, 2.1], [480, -12, 1.0], [440, 4, 0]].forEach(([dx, dy, ph], i) => { rein = horse(g, cx + f * dx * s / 0.95, gy + dy * s / 0.95, s, t, run, { ph, col: cols[i], sh: mixv(cols[i], '#3a3a4a', 0.25), flip }); });
  ink(g, [[cx + f * 150 * s / 0.95, gy - 150 * s / 0.95], [cx + f * 300 * s / 0.95, gy - 190 * s / 0.95], [cx + f * 470 * s / 0.95, gy - 215 * s / 0.95]], 9 * s, { col: css('#7a4a2a'), t0: 0, t1: 0.2, min: 0.7 }); return rein; }
// dust behind wheels and hooves
function dust(g, t, x, y, a = 0.4, col = '#e6cc98') { for (let i = 0; i < 6; i++) { const ph = (t * 0.8 + i * 0.17) % 1; g.fillStyle = css(col, a * (1 - ph)); g.beginPath(); g.ellipse(x - ph * 330, y - ph * 70, 40 + 80 * ph, 24 + 40 * ph, 0, 0, TAU); g.fill(); } }
function snow(g, t, n, seed, a = 0.8) { for (let i = 0; i < n; i++) { const h1 = hash(i, seed), h2 = hash(i, seed + 1), u = (t * (0.12 + 0.1 * h2) + h1) % 1, x = ((h2 * 2300 - u * 260 + 60 * Math.sin(t * 0.7 + i)) % 2100 + 2100) % 2100 - 90, y = -30 + u * 1140; g.fillStyle = css('#ffffff', a * (0.5 + 0.5 * h1)); g.beginPath(); g.arc(x, y, 2 + 3.4 * h2, 0, TAU); g.fill(); } }

// ---------- the painted places ----------
const DAWN = [[0, '#6f8fc0'], [300, '#e6b890'], [560, '#f6dca8'], [720, '#f8e6c0']], DAY = [[0, '#4f8ec8'], [420, '#a0c8dc'], [760, '#e9e8c8']], NIGHT = [[0, '#0e1030'], [420, '#1c2256'], [800, '#3a3a78']];
const DUSKY = [[0, '#3a3a70'], [300, '#a8607a'], [560, '#e89a6a'], [720, '#f6cc8a']], RED_EVE = [[0, '#4a2a58'], [260, '#b84a4a'], [520, '#f08a4a'], [700, '#f8c878']];
const NLEAF = ['#141e30', '#1e2e44', '#2c4258', '#44607a'], VLEAF = ['#1f4424', '#356a30', '#5a9440', '#9ccc62'], DLEAF = ['#1e3024', '#2e4a30', '#466a3e', '#6a9052'];
const forestBack = (g, r, y, n, pal, hmin = 300, hvar = 160, x0 = -40, x1 = 2200) => { for (let i = 0; i < n; i++) tree(g, x0 + i * ((x1 - x0) / n) + r() * 90, y + r() * 16, hmin + r() * hvar, 18 + r() * 10, pal, r, { crownR: 120 + r() * 60, lumps: 7 }); };
function boulder(g, x, y, R, r, cols = ['#8a8a94', '#7a7a86', '#9a9aa2']) { const c = cols[Math.floor(r() * cols.length)]; cels(g, rough(ring(x, y, R, R * (0.62 + 0.25 * r()), 16), R * 0.07, (x * 3 + y) | 0, 14), { base: c, sh: mixv(c, '#1a1a2a', 0.5), sw: R * 0.22, L: LIGHT, line: P.ink, lw: 2, la: 0.7, seed: x | 0 }); }
// snow peaks along a line: [x, height, half-width]
function peaks(g, r, y, list, rock = '#7a86a8', far = 0) { for (const [x, h, w] of list) { const pts = [[x - w, y], [x - w * 0.55, y - h * 0.45], [x - w * 0.2, y - h * 0.8], [x, y - h], [x + w * 0.25, y - h * 0.72], [x + w * 0.6, y - h * 0.38], [x + w, y]];
  const c = mixv(rock, '#c8d4e8', far); paintRegion(g, rough(pts, 6, x | 0, 16), c, r, { size: 18, dens: 2, stretch: 2.4, a: 0.3, cols: [c, mixv(c, '#ffffff', 0.12), mixv(c, '#2a3050', 0.15)], ang: 1.1, angVar: 0.4 });
  paintRegion(g, rough([[x - w * 0.36, y - h * 0.62], [x - w * 0.2, y - h * 0.8], [x, y - h], [x + w * 0.25, y - h * 0.72], [x + w * 0.4, y - h * 0.55], [x + w * 0.2, y - h * 0.5], [x + w * 0.08, y - h * 0.62], [x - w * 0.1, y - h * 0.48], [x - w * 0.22, y - h * 0.6]], 5, x | 0, 12), '#f6f8fc', r, { size: 14, dens: 2, a: 0.25, cols: ['#f6f8fc', '#e4ecf6', '#ffffff'] });
  fillPts(g, [[x, y - h], [x + w * 0.25, y - h * 0.72], [x + w * 0.6, y - h * 0.38], [x + w, y], [x + w * 0.3, y]], css('#2a3050', 0.14)); } }
// the river bank at dawn, Hastinapura far across the water: the title and the close
const P_bank = () => plate('bank', () => landPlate(11, DAWN, ['#a8b872', '#8a9e5c', '#6f8648'], { gy: 850, clouds: CLOUDW, grass: ['#5e7f3a', '#7a9a48', '#93ad58', '#4c6a30'],
  back: (g, r) => { sunDisc(g, 1180, 600, 60); ridge(g, r, 690, 80, 380, ['#a89ab8', '#b4a8c0', '#9a8cac'], 2); const r1 = RNG(13); skyline(g, r1, 780, 1900, 716, { h: 0.6, w: 0.6, cols: ['#d9a888', '#c9987a', '#e6b898'], sh: '#8a5a4c', flag: '#f08a2a' }); water(g, r, 716, 860, ['#e6c8a8', '#8fa8c0'], '#fff2d8'); },
  front: (g, r) => { tree(g, 210, 990, 800, 60, DLEAF, r, { crownR: 330, lumps: 12, line: P.ink }); for (let i = 0; i < 30; i++) flower(g, -40 + r() * 2200, 960 + r() * 170, 5 + r() * 5, ['#f6d24a', '#f1ece0', '#e8527a'][i % 3]); } }));
// the court of Hastinapura
const P_hall = () => plate('hall', () => hallPlate(21, { wall: '#c08a5a', wallCols: ['#c08a5a', '#cc986a', '#b07a4c'], dado: '#7a3a2c', floor: '#b08a6a', floorCols: ['#b08a6a', '#be9a7a', '#a07a5c'], carpet: '#8a2430', pillar: '#e6c898', pillarSh: '#b0905e', trim: '#e9c46a', drape: '#5a3a7a',
  sky: [[0, '#7fa8d0'], [500, '#f6dcb0']], view: (g, r, ax) => skyline(g, r, ax - 240, ax + 240, 760, { h: 0.5, w: 0.6, cols: ['#d9a888', '#c9987a', '#e6b898'], sh: '#8a5a4c' }) }));
// Drupada's hall in Panchala, and Virata's
const P_hallP = () => plate('hallP', () => hallPlate(31, { wall: '#d9dcd6', wallCols: ['#d9dcd6', '#e6e8e0', '#c6ccca'], dado: '#3f7a5a', floor: '#c9cfd2', floorCols: ['#c9cfd2', '#d9dee0', '#b4bcc2'], carpet: '#2f7a5a', pillar: '#f2d68a', pillarSh: '#b8963a', trim: '#e9b83a', drape: '#3f8a5a',
  sky: [[0, '#6fb0e0'], [500, '#e6f0e8']], view: (g, r, ax) => { const rr = RNG(ax); armyRow(g, rr, ax - 220, ax + 220, 790, 2.2, ['#c8473c', '#e9c46a', '#5f8fd0', '#f1ece0', '#a03a7a', '#e8843a'], null); } }));
const P_hallV = () => plate('hallV', () => hallPlate(41, { wall: '#cdb47c', wallCols: ['#cdb47c', '#d8c08c', '#bea46c'], dado: '#2f7a72', floor: '#b8a07a', floorCols: ['#b8a07a', '#c6ae8a', '#a8906a'], carpet: '#2f7a72', pillar: '#e6d0a0', pillarSh: '#b09860', trim: '#e9b83a', drape: '#e8843a',
  sky: [[0, '#6fa8d8'], [500, '#f0e6c0']], view: (g, r, ax) => { tree(g, ax, 800, 420, 22, VLEAF, r, { crownR: 150, lumps: 7 }); } }));
// the palace gardens, the practice ground, the arena
const P_garden = () => plate('garden', () => landPlate(51, DAY, ['#c9d48a', '#a8bc6a', '#88a050'], { gy: 800, clouds: CLOUD,
  back: (g, r) => { const r1 = RNG(53); skyline(g, r1, -60, 2200, 800, { h: 1.5, w: 1.2, cols: ['#e6c9a0', '#d9b488', '#eed9b4', '#cfa678'], sh: '#a8845c', flag: '#f08a2a' }); for (let x = -40; x < 2200; x += 150) tree(g, x + r() * 60, 830, 150 + r() * 50, 9, VLEAF, r, { crownR: 62, lumps: 5 }); },
  front: (g, r) => { for (let i = 0; i < 40; i++) flower(g, -40 + r() * 2200, 960 + r() * 170, 6 + r() * 6, ['#f6d24a', '#f1ece0', '#e8527a'][i % 3]); } }));
const P_range = () => plate('range', () => landPlate(61, DAY, ['#a8cc70', '#86b058', '#689444'], { gy: 810, clouds: CLOUD, grass: ['#4e8a32', '#6aa840', '#8cc458', '#3c7228'],
  back: (g, r) => { ridge(g, r, 640, 110, 340, ['#8aa8b8', '#9ab4c0', '#7a9aae'], 1); ridge(g, r, 710, 70, 220, ['#6f9a70', '#80aa7c', '#5f8a62'], 4); forestBack(g, r, 770, 7, VLEAF, 190, 90); hut(g, 300, 812, 0.8); },
  front: (g, r) => { for (let i = 0; i < 30; i++) flower(g, -40 + r() * 2200, 950 + r() * 170, 6 + r() * 6, ['#f6d24a', '#f1ece0'][i % 2]); } }));
// one great tree against the sky, for the test of the bird's eye (the branch the bird sits on reaches to about 1180, 330)
const P_tree = () => plate('tree', () => landPlate(62, DAY, ['#a8cc70', '#86b058', '#689444'], { gy: 880, clouds: CLOUD, grass: ['#4e8a32', '#6aa840', '#8cc458', '#3c7228'],
  back: (g, r) => { ridge(g, r, 760, 90, 300, ['#6f9a70', '#80aa7c', '#5f8a62'], 3); },
  front: (g, r) => { tree(g, 1560, 1000, 900, 70, VLEAF, r, { crownR: 360, lumps: 12, line: P.ink }); ink(g, catmull([[1500, 470], [1380, 390], [1260, 352], [1130, 348]], false, 6), 26, { col: css('#4a3626'), t0: 0, t1: 0.7, min: 0.3, seed: 3 }); for (const [x, y] of [[1330, 340], [1230, 380], [1150, 322]]) clump(g, x, y, 34, i => VLEAF[i], r); } }));
const P_arena = () => plate('arena', () => landPlate(71, [[0, '#6f9cc8'], [400, '#c8d0c0'], [760, '#f0dcb0']], ['#e6cc98', '#d6b880', '#b89860'], { gy: 810, clouds: CLOUD,
  back: (g, r) => { for (let k = 0; k < 3; k++) { const y = 560 + k * 86; slab(g, -80, y, 2160, y + 96, ['#c9987a', '#b88668', '#a8765a'][k], '#7a4a3c', { sw: 8, seed: k, lw: 2 }); armyRow(g, r, -70, 2150, y + 8, 1.5 + k * 0.25, ['#c8473c', '#d98a3a', '#e9c46a', '#f1ece0', '#5f9a6a', '#5a3a7a', '#3f6fb8']); }
    for (let x = 60; x < 2160; x += 260) { seam(g, [[x, 560], [x, 420]], 5, css('#6a4a2a'), x); fillPts(g, [[x, 420], [x + 70, 440], [x, 462]], css(x % 520 < 260 ? '#c8473c' : '#e9b83a')); } },
  front: (g, r) => { paintRegion(g, [[300, 850], [1620, 850], [1900, 1120], [20, 1120]], '#ecd8a8', r, { size: 30, dens: 1.6, a: 0.26, cols: ['#ecd8a8', '#e0c890', '#f2e2b8'], stretch: 3 }); } }));
// a wood at night (the house of lac is drawn by the shot)
const P_nightwood = () => plate('nightwood', () => landPlate(81, NIGHT, ['#2e3c46', '#26323c', '#1c2430'], { gy: 860, stars: true, grass: ['#2a3a4a', '#34485a', '#22303e'],
  back: (g, r) => { moon(g, 420, 200, 60); ridge(g, r, 720, 90, 360, ['#232a55', '#2a3260', '#1e244c'], 2); forestBack(g, r, 800, 8, NLEAF, 260, 140); } }));
// the dry land the Pandavas were given, and the city they raised on it
const P_barren = () => plate('barren', () => landPlate(91, [[0, '#7f9ab8'], [420, '#d0c8b0'], [760, '#ecdcb4']], ['#d9c08a', '#c6a870', '#a88a56'], { gy: 800,
  back: (g, r) => { ridge(g, r, 700, 110, 330, ['#b8a088', '#c4ae96', '#a89078'], 3); const rr = RNG(93); for (let i = 0; i < 9; i++) boulder(g, 700 + rr() * 1300, 790 + rr() * 30, 30 + rr() * 50, rr, ['#b89a78', '#a88a68', '#c8aa88']);
    for (const x of [900, 1250, 1640, 1900]) { ink(g, catmull([[x, 810], [x + 10, 700], [x - 10, 610]], false, 5), 14, { col: css('#5a4634'), t0: 0, t1: 0.7, min: 0.3, seed: x }); ink(g, catmull([[x + 6, 690], [x + 60, 640], [x + 90, 600]], false, 4), 7, { col: css('#5a4634'), t0: 0, t1: 0.8, min: 0.2, seed: x + 1 }); ink(g, catmull([[x, 660], [x - 50, 620], [x - 70, 570]], false, 4), 6, { col: css('#5a4634'), t0: 0, t1: 0.8, min: 0.2, seed: x + 2 }); } } }));
const P_city = () => plate('city', () => landPlate(92, DAY, ['#b8cc7a', '#98b060', '#78944a'], { gy: 800, clouds: CLOUD,
  back: (g, r) => { ridge(g, r, 700, 110, 330, ['#8aa8b8', '#9ab4c0', '#7a9aae'], 3); glow(g, 1300, 560, 700, '#fff2c8', 0.6);
    const r1 = RNG(95); skyline(g, r1, 760, 2060, 700, { h: 1.0, w: 0.7, cols: ['#c9962a', '#b8862a', '#d9a83a'], sh: '#6a4a1a', dome: '#e9c46a', flag: '#c8473c', win: '#6a3a1a' });
    const r2 = RNG(96); skyline(g, r2, 700, 2140, 770, { h: 1.5, w: 1.05, cols: ['#e9bc4a', '#d9a83a', '#f2cc5a', '#f1e2c4'], sh: '#7a5214', dome: '#f6dc7a', flag: '#c8473c', win: '#7a4a1a', trim: '#b8472c' });
    slab(g, 680, 764, 2160, 806, '#e6c88a', '#a8884a', { sw: 6, seed: 4, lw: 2 }); for (let x = 700; x < 2150; x += 44) fillPts(g, rectP(x, 752, x + 22, 766), css('#e6c88a')); for (let x = 620; x < 2200; x += 170) tree(g, x + r() * 50, 836, 130, 8, VLEAF, r, { crownR: 54, lumps: 5 }); } }));
// the road out of the city at dusk: the gate on the right, the forest on the left
const P_road = () => plate('road', () => landPlate(101, DUSKY, ['#c8a878', '#a88a60', '#886c48'], { gy: 830,
  back: (g, r) => { sunDisc(g, 520, 640, 54, '#ffd8a0'); ridge(g, r, 720, 90, 380, ['#7a6a90', '#86769a', '#6e5e84'], 1); forestBack(g, r, 800, 4, DLEAF, 300, 160, -40, 900);
    const r1 = RNG(103); skyline(g, r1, 1250, 2200, 760, { h: 1.1, w: 0.9, cols: ['#c9987a', '#b88668', '#d9a888'], sh: '#6a4a4c', flag: '#f08a2a' });
    slab(g, 1180, 560, 2200, 850, '#b8906a', '#7a5a44', { sw: 12, seed: 7 }); for (let x = 1190; x < 2200; x += 60) fillPts(g, rectP(x, 536, x + 34, 562), css('#b8906a')); fillPts(g, catmull([[1420, 850], [1420, 640], [1520, 590], [1620, 640], [1620, 850]], true, 5), css('#3a2a30')); inkLoop(g, densify(catmull([[1420, 850], [1420, 640], [1520, 590], [1620, 640], [1620, 850]], true, 5), true, 12), 10, { col: css('#e9c46a'), seed: 3 }); },
  front: (g, r) => { paintRegion(g, [[1400, 850], [1640, 850], [900, 1140], [-80, 1140], [-80, 980]], '#d9bc8a', r, { size: 26, dens: 1.6, a: 0.26, cols: ['#d9bc8a', '#c8a878', '#e6cc9a'], stretch: 4 }); tree(g, 110, 1000, 760, 56, DLEAF, r, { crownR: 300, lumps: 11, line: P.ink }); } }));
// the forest of the exile, late in the day
const P_woods = () => plate('woods', () => landPlate(121, [[0, '#4a4a78'], [380, '#b87a6a'], [760, '#f0c890']], ['#7a9058', '#607846', '#485e36'], { gy: 840, grass: ['#3e5a30', '#567240', '#6e8a4e', '#2e4826'],
  back: (g, r) => { glow(g, 1500, 560, 560, '#ffe2a8', 0.7); ridge(g, r, 600, 180, 420, ['#6a6a88', '#767690', '#5e5e7c'], 5); forestBack(g, r, 800, 7, ['#22342c', '#30483a', '#44624a', '#628260'], 420, 200); forestBack(g, r, 840, 5, DLEAF, 360, 220); hut(g, 420, 880, 1.0); },
  front: (g, r) => { const rr = RNG(7); boulder(g, 1500, 960, 210, rr, ['#8a8478', '#7a7468', '#9a9488']); boulder(g, 1720, 990, 110, rr, ['#8a8478', '#7a7468']); g.save(); g.globalCompositeOperation = 'soft-light'; for (let i = 0; i < 3; i++) fillPts(g, [[1350 + i * 140, -60], [1470 + i * 140, -60], [1420 + i * 100, 1140], [1240 + i * 100, 1140]], css(P.sun, 0.3)); g.restore();
    for (let i = 0; i < 26; i++) flower(g, -40 + r() * 2200, 960 + r() * 170, 5 + r() * 5, ['#f6d24a', '#f1ece0', '#c86ad8'][i % 3]); } }));
// Kurukshetra. o: sky, sun [x, y, R, col], armies (far rows on both sides), earth [3], haze, lamps (rows of small lights on the plain)
function fieldPlate(seed, o) { const r = RNG(seed); return makePlate(-80, -60, 2240, 1200, 1.25, g => {
  g.save(); g.translate(-80, -60); paintSky(g, 2240, 860, o.sky, r, { n: 1500, var: 6 }); g.restore(); if (o.sun) sunDisc(g, o.sun[0], o.sun[1], o.sun[2], o.sun[3]);
  const cl = o.clouds || CLOUDW; cumulus(g, 380, 250, 520, 100, cl, r, { n: 6, front: 0 }); cumulus(g, 1640, 200, 460, 90, cl, r, { n: 5 });
  const far = [[-80, 800]]; for (let x = -80; x <= 2160; x += 20) far.push([x, 690 - 40 * Math.max(0, Math.sin(x / 360 + 2)) * (0.6 + 0.4 * fbm(x / 140, 2, 5, 2))]); far.push([2160, 800]);
  paintRegion(g, far, o.far || '#b8a0a0', r, { size: 14, dens: 2, stretch: 3, a: 0.3, cols: [o.far || '#b8a0a0', mixv(o.far || '#b8a0a0', '#ffffff', 0.1), mixv(o.far || '#b8a0a0', '#3a2a4a', 0.12)] });
  const e = o.earth || ['#ecd09a', '#d9b070', '#b88a50'];
  paintRegion(g, [[-80, 710], [2160, 710], [2160, 1140], [-80, 1140]], e[1], r, { size: 18, dens: 2, stretch: 4, a: 0.3, colAt: (x, y, rr) => jit(stopsAt([[710, e[0]], [860, e[1]], [1140, e[2]]], y), rr, 10) });
  if (o.armies) for (let k = 0; k < 4; k++) { const y = 726 + k * 20, s = 0.8 + k * 0.28; armyRow(g, r, -80, 640 - k * 50, y, s, ['#c8473c', '#d98a3a', '#e9c46a', '#f1ece0'], '#f08a2a'); armyRow(g, r, 1360 + k * 50, 2160, y, s, ['#5a3a7a', '#33363e', '#4f5a7a', '#7a2c3a'], '#5a3a7a'); }
  if (o.lamps) for (let i = 0; i < 150; i++) { const y = 730 + Math.pow(r(), 1.6) * 250, x = -60 + r() * 2200, s = 0.4 + (y - 730) / 250; glow(g, x, y, 26 * s, '#ffd98a', 0.5); fillPts(g, ring(x, y, 3.2 * s, 4.4 * s, 8), css('#fff2b0')); }
  hazeBand(g, -80, 2160, 800, 50, o.haze || '#f6e6c4', 0.35, r);
  for (let i = 0; i < 40; i++) { const x = -80 + r() * 2240, y = 880 + r() * 240; ink(g, [[x, y], [x + 30 + r() * 60, y + (r() - 0.5) * 6]], 3, { col: css(mixv(e[2], '#3a2010', 0.25)), a: 0.35, t0: 0.4, t1: 0.4, min: 0.2, seed: i }); }
  if (o.extra) o.extra(g, r);
  paperOver(g, 2240, 1200, 0.3); }); }
const P_field = () => plate('field', () => fieldPlate(111, { sky: DAWN, armies: true, sun: [1000, 680, 50, '#fff2c8'] }));
const DUSTC = { sh: '#b89a80', mid: '#e0c8a8', lit: '#f6e6c8', hi: '#fff6e0', base: '#a88a70' };
const P_battle = () => plate('battle', () => fieldPlate(112, { sky: [[0, '#8a9ab8'], [300, '#d8c8a8'], [560, '#f0d8a8'], [720, '#f6e2b8']], armies: true, clouds: DUSTC, far: '#c0a890', haze: '#f0dcb4', earth: ['#e6c890', '#d0a868', '#a88048'] }));
const P_sunset = () => plate('sunset', () => fieldPlate(113, { sky: RED_EVE, sun: [1420, 660, 64, '#ffc878'], clouds: { sh: '#7a4a6a', mid: '#c87a6a', lit: '#f6b880', hi: '#ffe0a8', base: '#6a3a5a' }, far: '#8a5a6a', haze: '#f0a870', earth: ['#d8a070', '#b87e50', '#8a5a38'] }));
const P_dusk = () => plate('dusk', () => fieldPlate(114, { sky: [[0, '#1c1c48'], [300, '#4a3a70'], [560, '#9a5a70'], [720, '#d88a6a']], clouds: { sh: '#2a2448', mid: '#4a3a62', lit: '#8a5a70', hi: '#b87a7a', base: '#221c3c' }, far: '#4a3a5a', haze: '#8a5a6a', earth: ['#7a5a5a', '#5e4448', '#42303a'], lamps: true }));
// the river at sunrise, where Kunti found Karna at his prayers
const P_river = () => plate('river', () => landPlate(131, DAWN, ['#c8b880', '#a89a66', '#887c4e'], { gy: 900, clouds: CLOUDW,
  back: (g, r) => { sunDisc(g, 1320, 620, 70, '#ffe2a0'); ridge(g, r, 690, 70, 400, ['#a89ab8', '#b4a8c0', '#9a8cac'], 4); water(g, r, 700, 910, ['#f0c8a0', '#7f9cc0'], '#fff2d8'); forestBack(g, r, 716, 4, ['#3a4a50', '#4a5e60', '#5e7672', '#7a9288'], 120, 60, -40, 700);
    for (let i = 0; i < 50; i++) { const y = 706 + r() * 190, w = 30 + (y - 700) * 0.9 * r(), x = 1320 + (r() - 0.5) * (60 + (y - 700) * 1.6); ink(g, [[x - w, y], [x + w, y + (r() - 0.5) * 2]], 3 + r() * 3, { col: css('#fff2c8'), a: 0.4 + 0.4 * r(), t0: 0.4, t1: 0.4, min: 0.2, seed: i }); } },
  front: (g, r) => { for (let i = 0; i < 26; i++) { const x = -80 + r() * 2240, y = 930 + r() * 200; ink(g, [[x, y], [x + 30 + r() * 60, y + (r() - 0.5) * 6]], 3, { col: css('#7a6a40'), a: 0.3, t0: 0.4, t1: 0.4, min: 0.2, seed: i }); } } }));
// the lake where Duryodhana hid, under a grey evening
const LAKE = [[560, 850], [900, 800], [1400, 790], [1880, 820], [2200, 880], [2200, 1010], [1700, 1040], [1100, 1050], [640, 990]];
const P_lake = () => plate('lake', () => landPlate(141, [[0, '#4a5a78'], [400, '#9aa0a8'], [760, '#e0c8a0']], ['#8a9a62', '#72844e', '#5a6c3c'], { gy: 770, clouds: { sh: '#5a6478', mid: '#8a94a0', lit: '#c0c4c0', hi: '#e0dcc8', base: '#4a5468' }, grass: ['#4a6a32', '#5e7e40', '#3c5a2a'],
  back: (g, r) => { ridge(g, r, 680, 90, 360, ['#6a7a8a', '#768696', '#5e6e7e'], 2); forestBack(g, r, 760, 8, ['#22342c', '#30483a', '#44624a', '#628260'], 240, 110); },
  front: (g, r) => { const lk = catmull(LAKE, true, 6); paintRegion(g, lk, '#6a8aa0', r, { size: 14, dens: 2, stretch: 6, a: 0.32, angVar: 0.04, colAt: (x, y, rr) => jit(stopsAt([[790, '#a8bcc0'], [1050, '#3f6080']], y), rr, 8) }); inkLoop(g, lk, 5, { col: css('#4a5a3a'), a: 0.6, seed: 3 });
    for (let i = 0; i < 60; i++) { const x = 700 + r() * 1400, y = 830 + r() * 190; ink(g, [[x, y], [x + 30 + r() * 90, y + (r() - 0.5) * 2]], 2 + r() * 2, { col: css('#e6f0f0'), a: 0.3 + 0.3 * r(), t0: 0.4, t1: 0.4, min: 0.2, seed: i }); }
    for (let i = 0; i < 14; i++) { const x = 600 + r() * 1500, y = (x > 1000 ? 800 : 850) + r() * 20; blades(g, x, x + 60, () => y, 14, r, ['#5e7e40', '#4a6a32', '#7a9450'], 60, { depth: 6 }); } } }));
// the Himalaya: the way up, and the last height above the clouds
const P_snow = () => plate('snow', () => landPlate(151, [[0, '#4f7ab8'], [460, '#b8d0e8'], [800, '#eef2f8']], ['#f6f8fc', '#e0e8f2', '#c4d2e4'], { gy: 840,
  back: (g, r) => { peaks(g, r, 800, [[200, 420, 380], [760, 560, 460], [1300, 480, 420], [1820, 600, 480]], '#8a96b8', 0.45); hazeBand(g, -80, 2160, 760, 60, '#eef2f8', 0.5, r); peaks(g, r, 860, [[-20, 300, 330], [520, 380, 360], [1060, 330, 380], [1600, 400, 400], [2120, 320, 300]], '#6a769a', 0.1); },
  front: (g, r) => { for (let i = 0; i < 40; i++) { const x = -80 + r() * 2240, y = 900 + r() * 230; ink(g, [[x, y], [x + 40 + r() * 100, y + (r() - 0.5) * 8]], 4, { col: css('#a8b8d4'), a: 0.35, t0: 0.4, t1: 0.4, min: 0.2, seed: i }); } const rr = RNG(5); for (let i = 0; i < 5; i++) boulder(g, rr() * 2000, 880 + rr() * 60, 26 + rr() * 30, rr, ['#8a96b0', '#7a86a0']); } }));
const P_summit = () => plate('summit', () => landPlate(161, [[0, '#141a4a'], [360, '#4a4a90'], [640, '#c88a9a'], [820, '#f8d8a8']], ['#fafbfe', '#e4eaf4', '#c8d4e6'], { gy: 832, stars: true,
  back: (g, r) => { glow(g, 1380, 420, 760, '#fff2c8', 0.8); peaks(g, r, 840, [[300, 260, 420], [1750, 220, 460]], '#8a8ab8', 0.5); for (const [x, y, w] of [[300, 760, 620], [1100, 790, 700], [1800, 770, 560], [700, 820, 500], [1500, 826, 560]]) cumulus(g, x, y, w, 90, CLOUDW, r, { n: 7 }); },
  front: (g, r) => { for (let i = 0; i < 30; i++) { const x = -80 + r() * 2240, y = 950 + r() * 180; ink(g, [[x, y], [x + 40 + r() * 100, y + (r() - 0.5) * 8]], 4, { col: css('#b8c4dc'), a: 0.35, t0: 0.4, t1: 0.4, min: 0.2, seed: i }); } } }));
// dark earth seen from above, for the plan of the chakravyuha
const P_ground = () => plate('ground', () => { const r = RNG(171); return makePlate(-80, -60, 2240, 1200, 1.0, g => { paintRegion(g, rectP(-80, -60, 2160, 1140), '#4a3830', r, { size: 46, dens: 1.4, a: 0.28, cols: ['#4a3830', '#564238', '#3e2e28', '#5a4a3a'], stretch: 2.4, angVar: 1.5 });
  for (let i = 0; i < 70; i++) { const x = -80 + r() * 2240, y = -60 + r() * 1200; ink(g, [[x, y], [x + 30 + r() * 70, y + (r() - 0.5) * 20]], 3, { col: css('#2a1e1a'), a: 0.35, t0: 0.4, t1: 0.4, min: 0.2, seed: i }); } paperOver(g, 2240, 1200, 0.35); }); });
