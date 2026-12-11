// ================= महाभारत: the title, and the Adi Parva (the Kuru house, the cousins, Drona's school, Karna, the house of lac, the swayamvara, Indraprastha) =================
const DISS = { in: { type: 'dissolve', dur: 0.6 } }, DIP = { in: { type: 'dip', dur: 0.9, color: '#0a0a14' } };
// a slow camera move over a shot of length D, from [cx, cy, zoom] to [cx, cy, zoom]; returns how far along it is
const push = (g, local, D, a, b) => { const u = E.io2(clamp(local / D)); cam(g, lerp(a[0], b[0], u), lerp(a[1], b[1], u), lerp(a[2], b[2], u)); return u; };
// an archer: the forward hand holds the bow out along `aim` (radians; 0 is level, negative is up), the other draws the string by `pull`
function archer(g, w, x, y, s, o = {}) { const f = o.flip ? -1 : 1, aim = o.aim || 0, pull = o.pull || 0, sh = [x + f * 40 * s, y - 310 * s], d = [f * Math.cos(aim), Math.sin(aim)], bp = [sh[0] + d[0] * 104 * s, sh[1] + d[1] * 104 * s], sp = [bp[0] - d[0] * (12 + pull * 52) * s, bp[1] - d[1] * (12 + pull * 52) * s], rot = f > 0 ? aim : Math.PI - aim;
  const Pn = person(g, x, y, s, Object.assign({ who: w, reachR: bp, reachL: sp, bendR: -1, bendL: 1, look: [0.8, Math.sin(aim)] }, o));
  bow(g, bp[0], bp[1], 0.82 * s, rot, pull * 0.85); if (pull > 0.05 && o.arrow !== false) arrow(g, sp[0] + d[0] * 70 * 0.8 * s, sp[1] + d[1] * 70 * 0.8 * s, 0.8 * s, rot, o.tip);
  Pn.bow = bp; Pn.dir = d; Pn.rot = rot; return Pn; }
// someone standing with a bow held at the side
function withBow(g, w, x, y, s, o = {}) { const Pn = who(g, w, x, y, s, Object.assign({ armR: [1.3, 0.2] }, o)); bow(g, Pn.R[0] + (o.flip ? -4 : 4), Pn.R[1] - 10 * s, 0.8 * s, o.flip ? Math.PI : 0); return Pn; }
// Vyasa at his writing, under the tree
function vyasaAt(g, tt, x, gy, s) { const y = sitY(gy, s), wr = Math.sin(tt * 5) * 7 * s;
  slab(g, x + 50 * s, gy - 60 * s, x + 190 * s, gy - 44 * s, '#7a4a2a', '#4f2e18', { seed: 9, lw: 2 }); for (const k of [70, 170]) slab(g, x + k * s - 6, gy - 44 * s, x + k * s + 6, gy, '#6a4226', '#44281a', { seed: k, lw: 1.6 });
  leaves(g, x + 120 * s, gy - 60 * s, s * 0.55);
  return who(g, 'vyasa', x, y, s, { sit: 'floor', look: [0.5, 0.9], tilt: 0.1, smile: 0.4, blink: blinkAt(tt, 4), reachR: [x + 112 * s + wr, gy - 84 * s], bendR: -1, armL: [1.9, 1.3] }); }

// ---------- the title: the river bank at dawn, Hastinapura across the water, and Vyasa who tells the tale ----------
shot('title', 0, CUE.kuru, () => ({ back: P_bank() }), (g, local, t, S) => {
  const tt = on2(t);
  g.save(); push(g, local, CUE.kuru, [960, 540, 1.0], [900, 590, 1.12]); plateDraw(g, S.back);
  const V = vyasaAt(g, tt, 520, 990, 0.82);
  for (let i = 0; i < 5; i++) bird(g, 1300 + i * 70 + t * 22, 300 + 30 * Math.sin(i * 2.1) - t * 4, 22, Math.sin(t * 7 + i), css('#3a2a3a', 0.8));
  tag(g, t, at('title', 1, 0.34), 800, 900, 'महर्षि व्यास', 'जिन्होंने यह कथा कही');
  g.restore(); motes(g, t, 24, 5, [0, 300, 1920, 600], '#fff2d4', 0.3);
});

// ---------- Adi Parva 1. Hastinapura: the blind elder brother, the younger made king; then Dhritarashtra on the throne, and Bhishma ----------
shot('kuruA', CUE.kuru, CUE['kuru-s2'] - 0.4, () => ({ back: P_hall() }), (g, local, t, S) => {
  const tt = on2(t), D = CUE['kuru-s2'] - 0.4 - CUE.kuru, tc = at('kuru', 1, 0.8), v = E.io2(seg(tt, tc, tc + 0.9));
  g.save(); push(g, local, D, [960, 560, 1.0], [1000, 530, 1.12]); plateDraw(g, S.back);
  const Dh = who(g, 'dhritarashtra', 600, 930, 1.0, { look: [0.3, 0.4], tilt: -0.06, smile: 0.0, armR: [1.2, 0.9], armL: [1.9, 1.7] });
  const Pa0 = { top: [1150, 930 - 438 * 0.98] }, cy = lerp(Pa0.top[1] - 60, Pa0.top[1] + 18, v);
  who(g, 'bhishma', 1000, 930, 1.04, { look: [0.7, -0.2], smile: 0.3, blink: blinkAt(tt, 3), reachR: [1108, cy - 30], bendR: -1 });
  const Pa = who(g, 'pandu', 1150, 930, 0.98, { col: v >= 1 ? { hat: 'mukut' } : null, look: [-0.3, v < 1 ? -0.5 : 0], smile: 0.5, blink: blinkAt(tt, 2), tilt: -0.04 * (1 - v) });
  if (v < 1) crownP(g, 1150, cy, 0.98);
  tag(g, t, at('kuru', 1, 0.3), Dh.top[0], Dh.top[1] - 16, 'धृतराष्ट्र', 'बड़े भाई, नेत्रहीन'); tag(g, t, at('kuru', 1, 0.66), 1400, 640, 'पांडु', 'छोटे भाई, जो राजा बने');
  g.restore(); motes(g, t, 24, 5, [0, 200, 1920, 600], '#fff2d4', 0.3); if (v > 0 && v < 1) petals(g, t, 0, 1, ['#f6d24a']);
}, DIP);
shot('kuruB', CUE['kuru-s2'] - 0.4, CUE.cousins, () => ({ back: P_hall() }), (g, local, t, S) => {
  const tt = on2(t), D = CUE.cousins - CUE['kuru-s2'] + 0.4;
  g.save(); push(g, local, D, [960, 540, 1.06], [1010, 520, 1.16]); plateDraw(g, S.back); throne(g, 960, 870, 1.0);
  const Dh = who(g, 'dhritarashtra', 960, seatY(870, 1), 1.0, { sit: 'chair', look: [0, 0.2], smile: 0.1, armR: [1.0, 0.5], armL: [2.1, 2.6] });
  const Ga = who(g, 'gandhari', 640, 930, 0.95, { look: [0.4, 0], smile: 0.2, armR: [1.0, 0.4] });
  const Bh = who(g, 'bhishma', 1330, 930, 1.06, { flip: true, look: [0.5, 0], smile: 0.2, blink: blinkAt(tt, 3), armL: [1.3, 0.2] }); bow(g, Bh.L[0] - 4, Bh.L[1] - 10, 0.9, Math.PI);
  tag(g, t, at('kuru', 2, 0.12), Ga.top[0] - 30, Ga.top[1] - 16, 'गांधारी', 'धृतराष्ट्र की रानी'); tag(g, t, at('kuru', 2, 0.6), Bh.top[0] + 40, Bh.top[1] - 16, 'भीष्म', 'पितामह, कुल के रक्षक');
  g.restore(); motes(g, t, 24, 5, [0, 200, 1920, 600], '#fff2d4', 0.3);
}, DISS);

// ---------- 2. the cousins: five Pandavas, a hundred Kauravas ----------
const PANDAVAS = [['yudhi', 'युधिष्ठिर', 0.5], ['bhima', 'भीम', 0.64], ['arjuna', 'अर्जुन', 0.73], ['nakula', 'नकुल', 0.82], ['sahadeva', 'सहदेव', 0.93]];
shot('cousinsA', CUE.cousins, CUE['cousins-s2'] - 0.4, () => ({ back: P_garden() }), (g, local, t, S) => {
  const tt = on2(t), D = CUE['cousins-s2'] - 0.4 - CUE.cousins;
  g.save(); push(g, local, D, [900, 560, 1.0], [960, 560, 1.08]); plateDraw(g, S.back);
  const Ku = who(g, 'kunti', 230, 950, 0.96, { look: [0.6, 0.1], smile: 0.7, blink: blinkAt(tt, 9), armR: [0.9, 0.3] });
  PANDAVAS.forEach(([w, n, f], i) => { const x = 520 + i * 250, ta = at('cousins', 1, f), on = tt > ta && tt < ta + 1.3, s = w === 'bhima' ? 0.9 : (i > 2 ? 0.78 : 0.84);
    const Pn = who(g, w, x, 950 + hop(tt, ta, 22), s, { col: YOUNG, look: [(2 - i) * 0.2, 0], smile: on ? 0.9 : 0.5, blink: blinkAt(tt, i), armR: on ? [-0.9, -1.4] : undefined });
    tag(g, t, ta, x, Pn.top[1] - 14 - hop(tt, ta, 22), n); });
  tag(g, t, at('cousins', 1, 0.12), Ku.top[0], Ku.top[1] - 14, 'कुंती', 'पांडवों की माता', { until: at('cousins', 1, 0.46) });
  g.restore(); banner(g, t, at('cousins', 1, 0.3), CUE['cousins-s2'] - 0.5, 'पाँच पांडव', null, { y: 130 });
}, DISS);
shot('cousinsB', CUE['cousins-s2'] - 0.4, CUE.training, () => ({ back: P_garden(), crowd: makePlate(300, 300, 1700, 600, 1.2, g => { const r = RNG(5), V = ['#7a2c4a', '#3f4f7a', '#5a3a7a', '#4a5a6a', '#6a4a86'];
  for (let row = 0; row < 3; row++) { const n = 9 + row * 2, s = 0.5 + row * 0.07, y = 790 + row * 34; for (let i = 0; i < n; i++) { const c = mixv('#6a4a86', V[(i + row) % 5], 0.3 + 0.6 * r()); who(g, 'kaurava', 640 + (i + (row % 2) * 0.5) * (1280 / n) + r() * 14, y, s, { col: Object.assign({ coat: c, coatSh: mixv(c, '#000000', 0.3) }, YOUNG, { hatCol: SILVER, hatSh: SILVERSH }), look: [-0.5, 0], smile: 0.1 }); } } }) }), (g, local, t, S) => {
  const tt = on2(t), D = CUE.training - CUE['cousins-s2'] + 0.4, td = at('cousins', 2, 0.68);
  g.save(); push(g, local, D, [1020, 560, 1.0], [900, 570, 1.1]); plateDraw(g, S.back); plateDraw(g, S.crowd);
  who(g, 'dushasana', 880, 955, 0.9, { col: YOUNG, look: [-0.5, 0], smile: 0.2, blink: blinkAt(tt, 6) });
  const Du = who(g, 'duryodhana', 640, 965, 1.0, { col: YOUNG, look: [-0.6, 0], smile: -0.2 - 0.2 * seg(tt, td, td + 0.5), brow: -0.5, blink: blinkAt(tt, 5), armL: [2.0, 0.9], armR: [1.1, 2.2] });
  tag(g, t, td, Du.top[0] - 60, Du.top[1] - 14, 'दुर्योधन', 'सौ भाइयों में सबसे बड़ा');
  g.restore(); banner(g, t, at('cousins', 2, 0.3), CUE.training - 0.5, 'सौ कौरव', null, { x: 1400, y: 130 });
});

// ---------- 3. Drona's school: Arjuna the best archer; the test of the bird's eye ----------
shot('trainA', CUE.training, CUE['training-s2'] - 0.4, () => ({ back: P_range() }), (g, local, t, S) => {
  const tt = on2(t), D = CUE['training-s2'] - 0.4 - CUE.training, t0 = at('training', 1, 0.5), cyc = 1.5, k = Math.floor((tt - t0) / cyc), ph = tt < t0 ? 0 : (tt - t0) / cyc - k, pull = tt < t0 ? 0 : kf(ph, [[0, 0], [0.5, 1, E.out3], [0.62, 1], [0.66, 0]]), fly = seg(ph, 0.64, 0.8), hits = tt < t0 ? 0 : k + (ph > 0.8 ? 1 : 0);
  g.save(); push(g, local, D, [900, 560, 1.0], [1020, 560, 1.1]); plateDraw(g, S.back); butt(g, 1690, 950, 1.0);
  who(g, 'duryodhana', 130, 955, 0.8, { col: YOUNG, look: [0.8, 0], smile: -0.3, brow: -0.4, blink: blinkAt(tt, 5) });
  const Bm = who(g, 'bhima', 290, 955, 0.84, { col: YOUNG, look: [0.8, 0], smile: 0.5, blink: blinkAt(tt, 2), armR: [1.2, 0.6] }); gada(g, Bm.R[0], Bm.R[1] + 60, 0.5, 0.25);
  who(g, 'yudhi', 440, 955, 0.8, { col: YOUNG, look: [0.8, 0], smile: 0.5, blink: blinkAt(tt, 1) });
  const Dr = who(g, 'drona', 660, 955, 1.0, { look: [0.8, 0], smile: 0.4, blink: blinkAt(tt, 3), armR: [-0.1, -0.1 + 0.06 * Math.sin(tt * 2)] });
  const A = archer(g, 'arjuna', 980, 955, 0.84, { col: YOUNG, pull, smile: 0.2, brow: -0.2, blink: false });
  for (let i = 0; i < Math.min(hits, 4); i++) arrow(g, 1650 - 30, 950 - 190 + [0, -14, 12, -4][i], 0.6, [0, -0.05, 0.04, 0.02][i]);
  if (tt >= t0 && fly > 0 && fly < 1) arrow(g, lerp(A.bow[0] + 60, 1600, fly), lerp(A.bow[1], 950 - 190, fly), 0.66, 0);
  tag(g, t, at('training', 1, 0.08), Dr.top[0] - 20, Dr.top[1] - 16, 'द्रोणाचार्य', 'राजकुमारों के गुरु', { until: t0 + 0.4 }); tag(g, t, at('training', 1, 0.66), A.top[0], A.top[1] - 16, 'अर्जुन');
  g.restore();
}, DISS);
shot('trainB', CUE['training-s2'] - 0.4, CUE.karna, () => ({ back: P_tree() }), (g, local, t, S) => {
  const tt = on2(t), D = CUE.karna - CUE['training-s2'] + 0.4, tf = at('training', 2, 0.5), foc = E.io2(seg(t, tf, tf + 1.2)), tr = at('training', 2, 0.96), pull = kf(tt, [[CUE['training-s2'], 0], [CUE['training-s2'] + 0.9, 1, E.out3], [tr, 1], [tr + 0.06, 0]]), fly = seg(tt, tr, tr + 0.2), fall = E.in2(seg(tt, tr + 0.2, tr + 0.9));
  g.save(); push(g, local, D, [960, 560, 1.0], [1010, 520, 1.1]); plateDraw(g, S.back);
  const eye = woodBird(g, 1140, 330 + fall * 500, 1.0), aim = Math.atan2(326 - (1000 - 372), 1140 - 608);
  who(g, 'drona', 250, 1000, 1.16, { look: [0.7, -0.6], smile: 0.3, blink: blinkAt(tt, 3), armR: [-0.5, -0.6] });
  const A = archer(g, 'arjuna', 560, 1000, 1.2, { col: YOUNG, aim, pull, smile: 0.1, brow: -0.3, tilt: -0.06 });
  if (fly > 0 && fly < 1) streak(g, A.bow, [lerp(A.bow[0], 1182, fly), lerp(A.bow[1], 293, fly)], 7, '#fff6d8');
  if (foc > 0 && fall <= 0) { const R = lerp(1500, 54, foc); g.save(); g.beginPath(); g.rect(-400, -400, 2800, 2000); g.arc(eye[0], eye[1], R, 0, TAU, true); g.fillStyle = css('#141a10', 0.72 * foc); g.fill('evenodd'); g.restore(); inkLoop(g, ring(eye[0], eye[1], R, R, 40), 4, { col: css('#fff2c8'), a: foc, seed: 3 }); }
  g.restore();
});

// ---------- 4. the arena: Karna, Arjuna's equal; Duryodhana makes him king of Anga ----------
shot('karnaA', CUE.karna, CUE['karna-s2'] - 0.4, () => ({ back: P_arena() }), (g, local, t, S) => {
  const tt = on2(t), D = CUE['karna-s2'] - 0.4 - CUE.karna, ta = at('karna', 1, 0.28), tb = at('karna', 1, 0.6), wk = seg(tt, ta, tb), kx = lerp(2080, 1340, E.out2(wk)), up = E.out3(seg(tt, tb + 0.2, tb + 0.7));
  g.save(); push(g, local, D, [960, 560, 1.0], [1040, 550, 1.08]); plateDraw(g, S.back);
  who(g, 'drona', 220, 950, 0.98, { look: [0.9, 0], smile: 0.1, blink: blinkAt(tt, 3) });
  withBow(g, 'arjuna', 520, 955, 0.98, { look: [0.9, 0], smile: 0.3 - 0.4 * wk, brow: -0.4 * wk, blink: blinkAt(tt, 2) });
  const Ka = who(g, 'karnaY', kx, 955, 1.02, Object.assign({ flip: true, look: [0.8, 0], smile: 0.3, blink: blinkAt(tt, 7), armR: [lerp(1.3, -1.2, up), lerp(0.2, -1.5, up)] }, wk < 1 ? walk(tt) : {}));
  bow(g, Ka.R[0] - 4, Ka.R[1] - 10, 0.84, Math.PI + 0.9 * up);
  tag(g, t, at('karna', 1, 0.62), Ka.top[0] + 20, Ka.top[1] - 16 - 60 * up, 'कर्ण', 'अर्जुन की बराबरी का धनुर्धर');
  g.restore(); motes(g, t, 20, 7, [0, 400, 1920, 500], '#fff2d4', 0.3);
}, DISS);
shot('karnaB', CUE['karna-s2'] - 0.4, CUE.lac, () => ({ back: P_arena() }), (g, local, t, S) => {
  const tt = on2(t), D = CUE.lac - CUE['karna-s2'] + 0.4, tc = at('karna', 2, 0.42), v = E.io2(seg(tt, tc, tc + 0.9)), asked = 1 - seg(tt, tc - 1.2, tc - 0.4), tf = at('karna', 2, 0.78), fr = E.out3(seg(tt, tf, tf + 0.5));
  g.save(); push(g, local, D, [1000, 560, 1.06], [1040, 540, 1.2]); plateDraw(g, S.back);
  who(g, 'drona', 330, 950, 0.96, { look: [0.9, 0], smile: -0.1, brow: -0.2 * asked, blink: blinkAt(tt, 3), armR: asked > 0.5 ? [0.0, -0.3] : undefined });
  withBow(g, 'arjuna', 560, 955, 0.96, { look: [0.9, 0], smile: 0, brow: -0.3, blink: blinkAt(tt, 2) });
  const kt = [1190, 955 - 438 * 1.0], cy = lerp(kt[1] - 64, kt[1] + 18, v);
  who(g, 'duryodhana', 1010, 955, 1.08, { look: [0.7, -0.1], smile: 0.5, blink: blinkAt(tt, 5), reachR: fr > 0 && v >= 1 ? [1130, 720] : [1146, cy - 28], bendR: -1 });
  const Ka = who(g, v >= 1 ? 'karna' : 'karnaY', 1190, 955, 1.0, Object.assign({ flip: true, look: [0.7, 0.6 * asked], tilt: 0.1 * asked, smile: 0.1 + 0.6 * v, worry: 0.7 * asked, blink: blinkAt(tt, 7) }, fr > 0 ? { reachR: [1136, 724], bendR: 1 } : {}));
  if (v < 1) crownP(g, 1190, cy, 1.0, 0);
  tag(g, t, tc + 1.0, 1420, 640, 'अंगराज कर्ण', 'अब दुर्योधन का मित्र');
  g.restore(); if (v >= 1) petals(g, t, 18, 21, ['#f6d24a', '#e8527a', '#f08a2a'], 0.7 * seg(t, tc + 0.9, tc + 1.6));
});

// ---------- 5. the house of lac: set alight by night; the tunnel ----------
const ESCAPE = [['bhima', 0.66], ['yudhi', 0.6], ['kunti', 0.6], ['arjuna', 0.6], ['nakula', 0.57], ['sahadeva', 0.57]];
shot('lacA', CUE.lac, CUE['lac-s2'] - 0.4, () => ({ back: P_nightwood() }), (g, local, t, S) => {
  const tt = on2(t), D = CUE['lac-s2'] - 0.4 - CUE.lac, tb = at('lac', 1, 0.8), burn = seg(t, tb, tb + 2.6), ti = at('lac', 1, 0.36), tin = at('lac', 1, 0.7);
  g.save(); push(g, local, D, [900, 560, 1.0], [1040, 540, 1.1]); plateDraw(g, S.back);
  lacHouse(g, 1250, 900, 1.2, t, burn);
  ESCAPE.forEach(([w, s], i) => { const u = seg(tt, ti + i * 0.25, tin + i * 0.25), a = 1 - seg(u, 0.86, 1); if (u <= 0 || a <= 0) return; layer(g, a, c => who(c, w, lerp(560 - i * 70, 1250, u), 950 - 30 * u, s * 0.84, Object.assign({ col: w === 'kunti' ? null : NOHAT, look: [0.8, 0], blink: false }, walk(tt + i * 0.3)))); });
  who(g, 'shakuni', 60, 1260, 1.45, { col: faded('shakuni', 0.6, '#141428'), look: [0.8, -0.1], smile: 0.3, blink: blinkAt(tt, 8) });
  who(g, 'duryodhana', 300, 1290, 1.55, { col: faded('duryodhana', 0.55, '#141428'), look: [0.8, -0.1], smile: -0.3 + 0.7 * burn, brow: -0.6, blink: blinkAt(tt, 5) });
  g.restore(); tint(g, '#ff7a2a', 0.1 * burn * (0.8 + 0.2 * Math.sin(t * 9)));
  banner(g, t, at('lac', 1, 0.5), tb + 0.3, 'लाक्षागृह', 'लाख का बना महल', { x: 1500, y: 130 });
}, DISS);
shot('lacB', CUE['lac-s2'] - 0.4, CUE.swayamvara, () => ({ back: P_nightwood() }), (g, local, t, S) => {
  const tt = on2(t), D = CUE.swayamvara - CUE['lac-s2'] + 0.4, t0 = CUE['lac-s2'] - 0.2;
  g.save(); push(g, local, D, [1000, 580, 1.08], [860, 590, 1.14]); plateDraw(g, S.back);
  lacHouse(g, 1700, 870, 0.8, t, 1);
  const r = RNG(9); boulder(g, 1040, 930, 190, r, ['#3a4250', '#343c4a', '#424a58']); fillPts(g, catmull([[930, 962], [950, 860], [1040, 820], [1120, 870], [1130, 962]], true, 5), css('#0a0c14'));
  let torch = null; ESCAPE.forEach(([w, s], i) => { const ts = t0 + i * 0.75, u = seg(tt, ts, ts + 3.4), a = seg(tt, ts, ts + 0.35); if (a <= 0) return; const x = lerp(1010, 250 + i * 104, E.out2(u)), going = u < 1;
    const Pn = layer(g, a, c => who(c, w, x, 975, s * 1.25, Object.assign({ flip: going, col: w === 'kunti' ? null : NOHAT, look: going ? [0.8, 0] : [0.9, -0.1], smile: 0.1, worry: 0.5, blink: blinkAt(tt, i) }, going ? walk(tt + i * 0.3) : {}, i === 0 ? { armR: [-1.0, -1.4] } : {}))); if (i === 0) torch = Pn.R; });
  if (torch) { ink(g, [[torch[0], torch[1] + 26], [torch[0], torch[1] - 40]], 8, { col: css('#5a3a22'), t0: 0, t1: 0, min: 0.9 }); fire(g, torch[0], torch[1] - 38, 0.4, t, 3); }
  g.restore(); tint(g, '#ff7a2a', 0.06 * (0.8 + 0.2 * Math.sin(t * 9)));
  tag(g, t, at('lac', 2, 0.5), 1150, 800, 'सुरंग', 'विदुर की चेतावनी से बनी', { until: CUE.swayamvara - 0.3 });
});

// ---------- 6. Panchala: Draupadi's swayamvara; the eye of the turning fish ----------
shot('swayA', CUE.swayamvara, CUE['swayamvara-s2'] - 0.4, () => ({ back: P_hallP() }), (g, local, t, S) => {
  const tt = on2(t), D = CUE['swayamvara-s2'] - 0.4 - CUE.swayamvara, tw = at('swayamvara', 1, 0.1), u = E.out2(seg(tt, tw, tw + 3.0));
  g.save(); push(g, local, D, [900, 560, 1.0], [1060, 540, 1.14]); plateDraw(g, S.back); fishPole(g, 620, 900, t);
  [['bhimaV', 0.84], ['yudhiV', 0.8], ['arjunaB', 0.82]].forEach(([w, s], i) => who(g, w, lerp(-260, 150, u) + i * 120, 940, s, Object.assign({ look: [0.9, -0.2], smile: 0.3, blink: blinkAt(tt, i) }, u < 1 ? walk(tt + i * 0.3) : {})));
  const Dp = who(g, 'drupada', 1420, 930, 1.0, { flip: true, look: [0.8, 0], smile: 0.4, blink: blinkAt(tt, 6), armR: [0.2, -0.2] });
  const Dr = who(g, 'draupadi', 1130, 930, 0.95, { look: [-0.4, 0.2], smile: 0.4, blink: blinkAt(tt, 4), armL: [1.9, 0.4], armR: [1.2, 2.6] }); garland(g, Dr.L, Dr.R, 70, '#e8527a');
  tag(g, t, at('swayamvara', 1, 0.6), Dr.top[0] - 20, Dr.top[1] - 16, 'द्रौपदी', 'पांचाल की राजकुमारी'); tag(g, t, at('swayamvara', 1, 0.7), Dp.top[0] + 70, Dp.top[1] - 16, 'द्रुपद', 'पांचाल के राजा');
  g.restore(); motes(g, t, 24, 5, [0, 200, 1920, 600], '#fff2d4', 0.3);
}, DISS);
shot('swayB', CUE['swayamvara-s2'] - 0.4, CUE.indraprastha, () => ({ back: P_hallP() }), (g, local, t, S) => {
  const tt = on2(t), D = CUE.indraprastha - CUE['swayamvara-s2'] + 0.4, tr = at('swayamvara', 2, 0.62), pull = kf(tt, [[CUE['swayamvara-s2'] + 0.3, 0], [CUE['swayamvara-s2'] + 1.4, 1, E.out3], [tr, 1], [tr + 0.06, 0]]), fly = seg(tt, tr, tr + 0.18), hit = tt >= tr + 0.18, tg = at('swayamvara', 2, 0.84), come = E.io2(seg(tt, tr + 0.7, tg)), won = seg(tt, tg, tg + 0.4);
  g.save(); push(g, local, D, [900, 520, 1.06], [960, 540, 1.12]); plateDraw(g, S.back);
  who(g, 'bhimaV', 150, 940, 0.84, { look: [0.9, -0.3], smile: hit ? 0.9 : 0.3, blink: blinkAt(tt, 1), armR: hit ? [-1.0, -1.4] : undefined }); who(g, 'yudhiV', 300, 940, 0.8, { look: [0.9, -0.3], smile: hit ? 0.8 : 0.3, blink: blinkAt(tt, 2) });
  const eye = fishPole(g, 620, 900, t, hit ? 1 : 0), wa = hit ? 2.2 : t * 2.6; fillPts(g, ring(620 + Math.cos(wa) * 60, 856 + Math.sin(wa) * 5, 15, 4, 10), css('#e8843a', 0.75));
  who(g, 'drupada', 1640, 930, 1.0, { flip: true, look: [0.8, -0.2], smile: hit ? 0.8 : 0.2, blink: blinkAt(tt, 6) });
  const dx = lerp(1400, 1100, come), Dr = who(g, 'draupadi', dx, 930, 0.95, Object.assign({ flip: true, look: [0.8, hit ? 0 : -0.5], smile: hit ? 0.8 : 0.3, blink: blinkAt(tt, 4) }, won > 0 ? { armR: [0.3, -0.5] } : { armL: [1.2, 2.6], armR: [1.9, 0.4] }, come > 0 && come < 1 ? walk(tt) : {}));
  if (won <= 0) garland(g, Dr.L, Dr.R, 70, '#e8527a');
  let A; const aim = Math.atan2(346 - (930 - 310), -(620 - 880));
  if (!hit || tt < tr + 0.6) { A = archer(g, 'arjunaB', 920, 930, 1.0, { flip: true, aim, pull, look: [0.5, 1], tilt: 0.14, smile: 0.1, brow: -0.2 }); if (fly > 0 && fly < 1) streak(g, A.bow, [lerp(A.bow[0], eye[0], fly), lerp(A.bow[1], eye[1], fly)], 7, '#fff6d8'); }
  else { A = withBow(g, 'arjunaB', 920, 930, 1.0, { look: [0.6, 0], smile: 0.6, blink: blinkAt(tt, 3), tilt: -0.08 * won }); if (won > 0) garland(g, [920 - 34, 930 - 316], [920 + 34, 930 - 316], 86, '#e8527a'); }
  if (hit) { glow(g, eye[0], eye[1], 160, '#fff6d8', 0.8 * (1 - seg(tt, tr + 0.18, tr + 1.0))); arrow(g, eye[0] + 26, eye[1] + 30, 0.6, aim + Math.PI + 0.9); }
  tag(g, t, CUE['swayamvara-s2'] + 0.5, 920, 930 - 480, 'अर्जुन', 'ब्राह्मण के वेश में', { until: tr - 0.2 });
  g.restore(); if (hit) petals(g, t, 22, 11, ['#e8527a', '#f6d24a', '#f08a2a'], 0.8 * seg(t, tr + 0.3, tr + 1.2));
});

// ---------- 7. Indraprastha rises on barren land; Duryodhana's envy ----------
shot('indraA', CUE.indraprastha, CUE['indraprastha-s2'] - 0.4, () => ({ back: P_barren(), city: P_city() }), (g, local, t, S) => {
  const tt = on2(t), D = CUE['indraprastha-s2'] - 0.4 - CUE.indraprastha, tk = at('indraprastha', 1, 0.52), k = E.io2(seg(t, tk, tk + 2.4)), ta = at('indraprastha', 1, 0.3), come = E.out2(seg(tt, ta, ta + 1.6));
  g.save(); push(g, local, D, [940, 560, 1.0], [1010, 545, 1.08]); plateDraw(g, S.back); if (k > 0) { g.save(); g.globalAlpha = k; plateDraw(g, S.city); g.restore(); }
  who(g, 'arjuna', 170, 960, 0.98, { look: [0.9, -0.2], smile: 0.2 + 0.6 * k, worry: 0.5 * (1 - k), blink: blinkAt(tt, 2) });
  who(g, 'yudhi', 600, 960, 1.0, { look: [0.9, -0.2], smile: 0.2 + 0.6 * k, worry: 0.6 * (1 - k), blink: blinkAt(tt, 1), armR: k > 0.3 ? [0.6, -0.4] : undefined });
  if (come > 0) { const K = layer(g, seg(tt, ta, ta + 0.4), c => krishna(c, lerp(250, 385, come), 960, 1.02, Object.assign({ look: [0.9, -0.2], blink: blinkAt(tt, 3), armR: come >= 1 ? [-0.2, -0.3 + 0.05 * Math.sin(tt * 2)] : undefined }, come < 1 ? walk(tt) : {})));
    if (K) tag(g, t, at('indraprastha', 1, 0.62), K.top[0], K.top[1] - 10, 'कृष्ण', 'द्वारका के राजा, पांडवों के मित्र', { until: CUE['indraprastha-s2'] - 0.6 }); }
  tag(g, t, tk + 2.0, 1420, 340, 'इंद्रप्रस्थ', 'पांडवों की नई राजधानी');
  g.restore();
}, DISS);
shot('indraB', CUE['indraprastha-s2'] - 0.4, CUE.dice, () => ({ back: P_city() }), (g, local, t, S) => {
  const tt = on2(t), D = CUE.dice - CUE['indraprastha-s2'] + 0.4, u = E.io2(clamp(local / D));
  g.save(); cam(g, lerp(1100, 1180, u), 560, lerp(1.1, 1.2, u)); plateDraw(g, S.back); g.restore();
  g.save(); cam(g, 960, 540, lerp(1.0, 1.06, u));
  who(g, 'shakuni', 1640, 1330, 1.5, { flip: true, look: [0.9, 0], smile: 0.4, brow: -0.3, tilt: 0.1, blink: blinkAt(tt, 8) });
  who(g, 'duryodhana', 1230, 1360, 1.7, { flip: true, look: [0.9, -0.1], smile: -0.7, brow: -0.9, worry: -0.6, blink: blinkAt(tt, 5), armR: [1.2, 0.1], armL: [1.95, 3.0] });
  g.restore(); tint(g, '#3a0a1a', 0.2 * u);
});
