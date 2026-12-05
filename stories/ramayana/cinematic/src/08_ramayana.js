// ---------- the Ramayana's own lettering, name cards, creatures and things ----------
const HF = '"Noto Serif Devanagari", "Noto Sans Devanagari", Georgia, serif';   // the browser shapes the Devanagari
function hi(g, text, x, y, size, o = {}) {
  const a = o.a ?? 1; if (a <= 0) return; g.save(); g.font = `${o.weight ?? 500} ${size}px ${HF}`; g.textAlign = o.align || 'center'; g.textBaseline = 'alphabetic'; g.lineJoin = 'round'; g.globalAlpha = a;
  if (o.edge !== false) { g.strokeStyle = css(o.edgeCol || '#1a1210', 0.6); g.lineWidth = size * 0.16; g.strokeText(text, x, y); }
  g.fillStyle = css(o.col || '#fff6e2'); g.fillText(text, x, y); g.restore();
}
function hiW(g, text, size, weight = 500) { g.save(); g.font = `${weight} ${size}px ${HF}`; const w = g.measureText(text).width; g.restore(); return w; }
function plaque(g, x, y, w, h, a, col = '#1a1210') { const r = 14; g.save(); g.globalAlpha = a; g.fillStyle = css(col); g.beginPath(); g.moveTo(x + r, y); g.arcTo(x + w, y, x + w, y + h, r); g.arcTo(x + w, y + h, x, y + h, r); g.arcTo(x, y + h, x, y, r); g.arcTo(x, y, x + w, y, r); g.closePath(); g.fill(); g.restore(); }
// a name card: the name, and a line saying who they are. (x, y) is the middle of its bottom edge. It pops in at `at` and stays to o.until.
function tag(g, t, at, x, y, name, note, o = {}) {
  const end = o.until ?? 1e9, a = Math.min(seg(t, at, at + 0.35), 1 - seg(t, end - 0.4, end)); if (a <= 0) return;
  const w = Math.max(hiW(g, name, 38, 600), note ? hiW(g, note, 25) : 0) + 40, h = note ? 96 : 58, yy = y - 10 * (1 - E.out3(a));
  plaque(g, x - w / 2, yy - h, w, h, 0.66 * a);
  hi(g, name, x, yy - h + 43, 38, { weight: 600, a, col: '#ffe2a0', edge: false });
  if (note) hi(g, note, x, yy - 16, 25, { a: a * 0.96, edge: false });
}
// a heading across the top of a scene
function heading(g, t, at, until, text, sub) { const a = Math.min(seg(t, at, at + 0.5), 1 - seg(t, until - 0.5, until)); if (a <= 0) return; hi(g, text, W / 2, 112, 54, { weight: 600, a, col: '#ffe9b8' }); if (sub) hi(g, sub, W / 2, 158, 30, { a: a * 0.95 }); }
const IDS = ['valmiki', 'ayodhya', 'brothers', 'vishwamitra', 'mithila', 'wedding', 'manthara', 'exile', 'ganga', 'bharat', 'panchavati', 'deer', 'abduct', 'jatayu', 'kishkindha', 'search', 'shore', 'leap', 'ashoka', 'burn', 'bridge', 'lanka', 'war', 'sanjeevani', 'ravana', 'return', 'diwali', 'coronation', 'uttar', 'closing'];
const until = id => { const n = IDS[IDS.indexOf(id) + 1]; return n ? CUE[n] : DUR; };
const LN = (id, k = 1) => LINE(id + '-s' + k);                       // { t, d } of a scene's k-th line
const at = (id, k, f) => { const l = LN(id, k); return l.t + l.d * f; };   // the moment a fraction f of the way through that line
// the seven books, and where each scene is
const KANDAS = [['ayodhya', 'बालकांड', 'पहला कांड', 'राम का जन्म और विवाह'], ['manthara', 'अयोध्याकांड', 'दूसरा कांड', 'वनवास'], ['panchavati', 'अरण्यकांड', 'तीसरा कांड', 'वन में'], ['kishkindha', 'किष्किंधाकांड', 'चौथा कांड', 'वानरों से मित्रता'],
  ['leap', 'सुंदरकांड', 'पाँचवाँ कांड', 'हनुमान लंका में'], ['bridge', 'युद्धकांड', 'छठा कांड', 'लंका का युद्ध'], ['uttar', 'उत्तरकांड', 'सातवाँ कांड', 'आगे की कथा']];
const PLACES = { valmiki: 'तमसा नदी का तट', ayodhya: 'अयोध्या', brothers: 'अयोध्या', vishwamitra: 'वन का मार्ग', mithila: 'मिथिला', wedding: 'मिथिला', manthara: 'अयोध्या', exile: 'अयोध्या', ganga: 'गंगा तट', bharat: 'चित्रकूट', panchavati: 'पंचवटी', deer: 'पंचवटी', abduct: 'पंचवटी', jatayu: 'दंडक वन',
  kishkindha: 'किष्किंधा', search: 'किष्किंधा', shore: 'दक्षिण का समुद्र तट', leap: 'समुद्र के ऊपर', ashoka: 'लंका · अशोक वाटिका', burn: 'लंका', bridge: 'समुद्र तट', lanka: 'लंका', war: 'लंका की रणभूमि', sanjeevani: 'लंका की रणभूमि', ravana: 'लंका की रणभूमि', return: 'अयोध्या की ओर', diwali: 'अयोध्या', coronation: 'अयोध्या', uttar: 'वाल्मीकि आश्रम', closing: '' };
function overlay(g, t) {
  let id = IDS[0]; for (const s of IDS) if (CUE[s] <= t) id = s;
  let kd = null; for (const k of KANDAS) if (CUE[k[0]] <= t) kd = k;
  if (id === 'closing') return;
  const a = Math.min(seg(t, CUE[id] + 0.5, CUE[id] + 1.0), 1 - seg(t, until(id) - 0.7, until(id) - 0.3));
  if (kd) hi(g, kd[1], 84, 104, 44, { align: 'left', weight: 600, col: '#ffe2a0', a: Math.min(seg(t, CUE[kd[0]] + 2.0, CUE[kd[0]] + 2.5), id === 'uttar' || kd[0] !== 'uttar' ? 1 : 0) });
  if (PLACES[id]) hi(g, PLACES[id], 86, kd ? 148 : 104, 30, { align: 'left', a: a * (kd && t < CUE[kd[0]] + 2.3 ? 0 : 1) });
  if (kd) { const c = CUE[kd[0]], b = Math.min(seg(t, c + 0.15, c + 0.6), 1 - seg(t, c + 1.9, c + 2.3)); if (b > 0) {      // the card that opens a book
    g.fillStyle = css('#1a1024', 0.62 * b); g.fillRect(0, 360, W, 330); for (const y of [360, 690]) { g.fillStyle = css(GOLD, 0.8 * b); g.fillRect(0, y - 3, W, 6); }
    hi(g, kd[2], W / 2, 432, 34, { a: b, col: '#ffe2a0' }); hi(g, kd[1], W / 2, 570, 120, { weight: 600, a: b }); hi(g, kd[3], W / 2, 650, 40, { a: b * 0.95 }); } }
}
const gcels = (g, pts, base, sh, s, seed, ex) => cels(g, pts, Object.assign({ base, sh, sw: 8 * s, L: LIGHT, line: P.ink, lw: Math.max(1.3, 2.6 * s), seed }, ex));
// a leaf hut
function hut(g, x, y, s) { const T = p => xf(p, mat(x, y, 0, s));
  gcels(g, T(rectP(-150, -190, 150, 0)), '#c9a070', '#9a744a', s, 3, { after: gg => { for (let i = -5; i <= 5; i++) seam(gg, T([[i * 28, -190], [i * 28 + 4, 0]]), 3 * s, css('#8a6440'), i + 9, 0.7); } });
  fillPts(g, T(rectP(-44, -140, 44, 0)), css('#3a2a20'));
  gcels(g, T([[-210, -176], [0, -360], [210, -176], [170, -160], [-170, -160]]), '#b8a45a', '#8a7a3c', s, 4, { sw: 16 * s, after: gg => { for (let i = -8; i <= 8; i++) seam(gg, T([[i * 6, -350], [i * 25, -166]]), 2.6 * s, css('#7a6a30'), i + 20, 0.7); } }); }
// a royal seat. wide = 1 for one, 1.7 for two
function throne(g, x, y, s, wide = 1, col = '#9a2c2c', sh = '#661c1c') { const T = p => xf(p, mat(x, y, 0, s)), w = 120 * wide;
  gcels(g, T(catmull([[-w, -120], [-w, -430], [-w * 0.5, -470], [0, -540], [w * 0.5, -470], [w, -430], [w, -120]], true, 4)), col, sh, s, 2, { sw: 14 * s, after: gg => { fillPts(gg, T(ring(0, -470, 26, 26, 14)), css(GOLD)); } });
  inkLoop(g, T(densify(catmull([[-w, -120], [-w, -430], [-w * 0.5, -470], [0, -540], [w * 0.5, -470], [w, -430], [w, -120]], true, 4), true, 10)), 9 * s, { col: css(GOLD), seed: 3 });
  gcels(g, T(rectP(-w - 30, -130, w + 30, -96)), GOLD, GOLDSH, s, 4); gcels(g, T(rectP(-w - 10, -98, w + 10, 0)), col, sh, s, 5, { after: gg => fillPts(gg, T(rectP(-w - 10, -20, w + 10, 0)), css(GOLD)) });
  for (const k of [-1, 1]) gcels(g, T(rectP(k * (w + 6) - 22, -230, k * (w + 6) + 22, -120)), GOLD, GOLDSH, s, 6 + k); }
// a river boat; riders(x, deckY) draws who is in it, cut off at the gunwale
function boat(g, x, y, s, riders) { const T = p => xf(p, mat(x, y, 0, s));
  g.save(); g.beginPath(); g.rect(x - 600 * s, y - 900 * s, 1200 * s, 900 * s - 50 * s); g.clip(); if (riders) riders(x, y - 30 * s); g.restore();
  gcels(g, T(catmull([[-330, -92], [-250, -62], [250, -62], [350, -110], [300, -10], [200, 12], [-200, 12], [-290, -10]], true, 5)), '#8a5a34', '#5f3c20', s, 2, { sw: 14 * s, after: gg => { seam(gg, T([[-280, -40], [0, -30], [290, -44]]), 4 * s, css('#5f3c20'), 3); fillPts(gg, T(rectP(-330, -70, 350, -56)), css('#b8844a')); } }); }
// a deer, golden when it is Maricha's disguise
function deer(g, x, y, s, t, o = {}) { const f = o.flip ? -1 : 1, T = p => xf(p, mat(x, y, 0, s * f, s)), base = o.col || '#f2c230', sh = o.sh || '#c9962a', run = o.run || 0, up = -10 * Math.abs(Math.sin(t * 8)) * run;
  if (o.glow) glow(g, x, y - 150 * s, 340 * s, '#fff2b0', 0.55 * o.glow);
  for (const [hx, k] of [[-70, 0], [64, 1.6], [-52, 3.1], [80, 4.7]]) { const sw = 40 * Math.sin(t * 8 + k) * run, knee = [hx + sw * 0.5, -70 + up], foot = [hx + sw, -4];
    gcels(g, T(capsule([hx, -130 + up], knee, 20, 13)), base, sh, s, 5); gcels(g, T(capsule(knee, foot, 12, 9)), base, sh, s, 6); }
  gcels(g, T(ring(0, -160 + up, 96, 44, 24)), base, sh, s, 7, { after: gg => { for (let i = 0; i < 9; i++) fillPts(gg, T(ring(-60 + i * 15 + 6 * Math.sin(i * 2.1), -176 + up + 12 * Math.cos(i * 1.7), 6, 5, 8)), css('#fff6d0', 0.9)); } });
  gcels(g, T(capsule([70, -176 + up], [116, -262 + up + (o.head || 0)], 44, 28)), base, sh, s, 8);
  gcels(g, T(catmull([[96, -286 + up + (o.head || 0)], [130, -300 + up + (o.head || 0)], [176, -262 + up + (o.head || 0)], [128, -246 + up + (o.head || 0)]], true, 5)), base, sh, s, 9);
  const hy = up + (o.head || 0); gcels(g, T([[100, -292 + hy], [84, -322 + hy], [112, -300 + hy]]), base, sh, s, 10);
  for (const k of [0, 1]) ink(g, T(catmull([[112 + k * 10, -300 + hy], [108 + k * 22, -350 + hy], [126 + k * 26, -392 + hy]], false, 4)), 5 * s, { col: css('#8a5a34'), t0: 0.05, t1: 0.6, min: 0.3, seed: k });
  fillPts(g, T(ring(140, -280 + hy, 4, 5, 10)), css(P.ink)); gcels(g, T(ring(-98, -176 + up, 12, 10, 10)), '#fff6d0', '#d9c8a0', s, 11); }
// a crane on the wing or standing
function crane(g, x, y, s, flap, flip) { const f = flip ? -1 : 1, T = p => xf(p, mat(x, y, 0, s * f, s));
  gcels(g, T(ring(0, 0, 44, 18, 16)), '#f6f4ee', '#c4c4cc', s, 2); ink(g, T(catmull([[36, -6], [70, -22], [96, -18]], false, 4)), 9 * s, { col: css('#f6f4ee'), t0: 0.1, t1: 0.2, min: 0.5 }); fillPts(g, T(ring(96, -20, 7, 7, 10)), css(RED)); ink(g, T([[100, -19], [128, -16]]), 4 * s, { col: css('#5a4a3a'), t0: 0, t1: 0.6, min: 0.3 });
  ink(g, T([[-40, 4], [-92, 14]]), 4 * s, { col: css('#5a4a3a'), t0: 0, t1: 0.5, min: 0.3 });
  gcels(g, T(catmull([[-20, -4], [0, -70 * flap - 16], [-50, -110 * flap - 10], [-36, -50 * flap], [24, -2]], true, 5)), '#f6f4ee', '#b4b4bc', s, 3); }
// Jatayu, the great vulture: wings spread wide; flap -1..1, fold 0..1 for lying
function jatayu(g, x, y, s, flap, rot = 0, o = {}) { const f = o.flip ? -1 : 1, T = p => xf(p, mat(x, y, rot, s * f, s)), base = '#8a5a3a', sh = '#5f3c24', lt = '#c9a070';
  for (const k of [1, -1]) { const wy = -150 * flap * (1 - (o.fold || 0) * 0.9), wx = k * 300 * (1 - (o.fold || 0) * 0.35);
    gcels(g, T(catmull([[k * 30, -30], [k * 150, -60 + wy * 0.5], [wx, -40 + wy], [wx + k * 40, 10 + wy], [wx - k * 40, 40 + wy * 0.9], [wx - k * 110, 60 + wy * 0.7], [k * 150, 70 + wy * 0.35], [k * 40, 40]], true, 5)), k > 0 ? base : sh, sh, s, 3 + k, { sw: 12 * s, after: gg => { for (let i = 0; i < 6; i++) seam(gg, T([[k * (60 + i * 40), -30 + wy * (0.2 + i * 0.13)], [k * (50 + i * 40), 66 + wy * (0.1 + i * 0.13)]]), 3 * s, css(lt), i + 5, 0.7); } }); }
  gcels(g, T(catmull([[-70, 10], [-150, 30], [-190, 60], [-140, 70], [-60, 44]], true, 5)), sh, sh, s, 8);
  gcels(g, T(ring(0, 4, 96, 50, 22)), base, sh, s, 9, { sw: 14 * s }); gcels(g, T(ring(66, -10, 40, 34, 16)), '#f1ece0', '#cfc6b0', s, 10);
  gcels(g, T(capsule([84, -24], [130, -64], 34, 28)), '#e9d8c0', '#c4b094', s, 11); gcels(g, T(ring(146, -76, 30, 27, 16)), '#e9d8c0', '#c4b094', s, 12);
  gcels(g, T(catmull([[166, -86], [212, -72], [204, -52], [168, -62]], true, 5)), '#e8a03a', '#b8741f', s, 13);
  if (o.shut) seam(g, T([[146, -82], [154, -79], [162, -82]]), 3 * s, P.ink, 14); else fillPts(g, T(ring(154, -82, 4.5, 5.5, 10)), css(P.ink)); seam(g, T([[142, -92], [154, -95], [166, -90]]), 3 * s, css(sh), 15); }
// the Pushpaka vimana: a golden pavilion that flies. riders(x, deckY) draws who rides in it
function vimana(g, x, y, s, t, riders, o = {}) { const T = p => xf(p, mat(x, y, o.rot || 0, s * (o.flip ? -1 : 1), s)), col = o.col || GOLD, sh = o.sh || GOLDSH;
  glow(g, x, y + 40 * s, 520 * s, o.glow || '#fff2b0', 0.45);
  for (const px of [-250, -90, 90, 250]) ink(g, T([[px, -60], [px, -380]]), 12 * s, { col: css(sh), t0: 0, t1: 0, min: 0.9 });
  const dk = T([[0, -60]])[0]; if (riders) riders(dk[0], dk[1]);
  gcels(g, T(catmull([[-330, -380], [-200, -420], [-170, -500], [0, -600], [170, -500], [200, -420], [330, -380], [300, -350], [-300, -350]], true, 5)), col, sh, s, 2, { sw: 14 * s, after: gg => { fillPts(gg, T(rectP(-340, -372, 340, -350)), css(o.trim || RED)); } });
  seam(g, T([[0, -600], [0, -660]]), 5 * s, css(sh), 3); fillPts(g, T([[0, -660], [-60, -646 + 6 * Math.sin(t * 6)], [0, -630]]), css(o.flag || '#f08a2a'));
  gcels(g, T(catmull([[-380, -70], [380, -70], [470, -130], [430, -20], [330, 40], [-330, 40], [-430, -20], [-450, -110]], true, 5)), col, sh, s, 4, { sw: 16 * s, rim: '#fff0b0', rw: 4 * s, after: gg => { fillPts(gg, T(rectP(-460, -70, 480, -48)), css(o.trim || RED)); for (let i = 0; i < 9; i++) fillPts(gg, T(ring(-280 + i * 70, -10, 14, 14, 12)), css(o.trim || RED)); } });
  for (let i = 0; i < 5; i++) { const u = (t * 0.5 + i * 0.2) % 1; g.fillStyle = css('#ffffff', 0.5 * (1 - u)); const p = T([[-200 + i * 100, 60 + u * 90]])[0]; g.beginPath(); g.ellipse(p[0], p[1], (60 + 60 * u) * s, (16 + 14 * u) * s, 0, 0, TAU); g.fill(); } }
// a whole mountain with its healing herbs
function mountain(g, x, y, s, t) { const T = p => xf(p, mat(x, y, 0, s));
  gcels(g, T(rough(catmull([[-230, 0], [-190, -90], [-110, -150], [-40, -250], [30, -210], [90, -280], [170, -150], [230, -60], [240, 0], [0, 30]], true, 5), 5, 7, 12)), '#8a8f7a', '#5f6456', s, 2, { sw: 22 * s, after: gg => {
    fillPts(gg, T(catmull([[-60, -250], [-30, -200], [0, -215], [40, -200], [90, -280], [30, -300]], true, 4)), css('#f1f1ea')); for (let i = 0; i < 16; i++) fillPts(gg, T(ring(-190 + hash(i, 3) * 400, -20 - hash(i, 4) * 150, 16 + 14 * hash(i, 5), 10 + 8 * hash(i, 6), 10)), css('#4f7a44', 0.9)); } });
  for (let i = 0; i < 7; i++) { const p = T([[-170 + i * 56, -70 - 60 * hash(i, 9)]])[0], k = 0.6 + 0.4 * Math.sin(t * 3 + i * 1.3); glow(g, p[0], p[1], 46 * s, '#c8ffb0', 0.75 * k); fillPts(g, ring(p[0], p[1], 4 * s, 4 * s, 8), css('#f0ffe0')); } }
// Shiva's great bow. brk 0..1 snaps it in two
function shivBow(g, x, y, s, rot, brk = 0) { for (const k of [-1, 1]) { const T = p => xf(p, mmul(mat(x, y, rot, s), mat(0, 0, k * brk * 0.5)));
  ink(g, T(catmull([[0, 0], [22, k * 100], [60, k * 210], [20, k * 300]], false, 6)), 26 * s, { col: css('#3f6a8a'), t0: 0.0, t1: 0.3, min: 0.7, seed: 3 + k }); ink(g, T(catmull([[2, k * 6], [24, k * 100], [58, k * 200], [22, k * 290]], false, 6)), 9 * s, { col: css('#8fc0e0'), t0: 0.05, t1: 0.3, min: 0.4, seed: 5 + k });
  for (const u of [0.25, 0.6]) fillPts(g, T(ring(22 + (u > 0.5 ? 26 : 6), k * 300 * u, 13, 13, 10)), css(GOLD));
  if (brk <= 0) ink(g, T([[20, k * 300], [0, 0]]), 3 * s, { col: css('#f1ece0'), t0: 0, t1: 0, min: 0.9 }); else ink(g, T([[20, k * 300], [20 - 40 * brk, k * (300 - 150 * brk)]]), 3 * s, { col: css('#f1ece0'), t0: 0, t1: 0.5, min: 0.5 }); } }
// Rama's wooden sandals
function paduka(g, x, y, s) { for (const k of [-1, 1]) { gcels(g, xf(catmull([[-20, -8], [0, -34], [20, -8], [14, 30], [-14, 30]], true, 5), mat(x + k * 30 * s, y, k * 0.08, s)), '#b8844a', '#7a5428', s, 3 + k); fillPts(g, ring(x + k * 30 * s, y - 14 * s, 6 * s, 6 * s, 10), css(GOLD)); } }
function veena(g, x, y, s, rot) { const T = p => xf(p, mat(x, y, rot, s)); ink(g, T([[-10, 0], [130, 0]]), 9 * s, { col: css('#7a4a2a'), t0: 0, t1: 0, min: 0.9 }); gcels(g, T(ring(-30, 6, 34, 30, 16)), '#b8763a', '#8a5424', s, 2); gcels(g, T(ring(120, 12, 18, 16, 12)), '#b8763a', '#8a5424', s, 3); ink(g, T([[-30, -2], [130, -4]]), 1.6 * s, { col: css('#f1ece0'), t0: 0, t1: 0, min: 0.9 }); }
function garland(g, a, b, sag, col = '#f08a2a') { const n = 12; for (let i = 0; i <= n; i++) { const u = i / n, p = [lerp(a[0], b[0], u), lerp(a[1], b[1], u) + sag * Math.sin(Math.PI * u)]; fillPts(g, ring(p[0], p[1], 8, 8, 8), css(i % 2 ? col : '#f6d24a')); } }
// a dark row of fighters seen far off: kind 'vanara' (tails, stones) or 'rakshasa' (spears, horned helms)
function host(g, t, x0, x1, y, s, kind, col, seed) { const r = RNG(seed);
  for (let x = x0; x < x1; x += 34 * s) { const h = (60 + r() * 26) * s, bob = 4 * s * Math.sin(t * 5 + x), yy = y + r() * 14 * s + bob, lean = kind === 'vanara' ? 0.12 : -0.12;
    fillPts(g, capsule([x, yy], [x + lean * h, yy - h * 0.72], 20 * s, 22 * s), css(col)); fillPts(g, ring(x + lean * h * 1.3, yy - h * 0.9, 11 * s, 12 * s, 10), css(col));
    if (kind === 'vanara') { ink(g, catmull([[x - 6 * s, yy - 10 * s], [x - 26 * s, yy - 4 * s], [x - 32 * s, yy - 34 * s]], false, 4), 5 * s, { col: css(col), t0: 0.05, t1: 0.5, min: 0.4 }); if (r() < 0.4) fillPts(g, ring(x + lean * h * 1.3 + 4 * s, yy - h * 1.25, 12 * s, 10 * s, 8), css(col)); }
    else { ink(g, [[x - 16 * s, yy], [x - 22 * s, yy - h * 1.5]], 3 * s, { col: css(col), t0: 0, t1: 0.2, min: 0.6 }); fillPts(g, [[x + lean * h * 1.3 - 12 * s, yy - h], [x + lean * h * 1.3 - 16 * s, yy - h * 1.2], [x + lean * h * 1.3 - 4 * s, yy - h * 1.02]], css(col)); fillPts(g, [[x + lean * h * 1.3 + 12 * s, yy - h], [x + lean * h * 1.3 + 16 * s, yy - h * 1.2], [x + lean * h * 1.3 + 4 * s, yy - h * 1.02]], css(col)); } } }
// arrows crossing the sky: thin streaks, each a function of time
function arrowsSky(g, t, n, seed, dir, col, a = 0.8) { for (let i = 0; i < n; i++) { const h = hash(i, seed), u = (t * (0.35 + 0.25 * h) + hash(i, seed + 1)) % 1, x0 = dir > 0 ? 200 + h * 500 : 1720 - h * 500, x = x0 + dir * u * 1100, y = 620 - 380 * Math.sin(Math.PI * u) - 120 * hash(i, seed + 2), sl = -Math.cos(Math.PI * u) * 0.45;
  ink(g, [[x - dir * 46, y - sl * 46], [x, y]], 3.2, { col: css(col), a: a * Math.sin(Math.PI * u), t0: 0.8, t1: 0.05, min: 0.1, seed: i }); } }
