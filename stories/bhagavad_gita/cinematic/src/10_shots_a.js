// ================= The Bhagavad Gita: scenes 1 to 6 (the blind king, the field, the two sides, the chariot, Arjuna's doubt) =================
const IDS = ['palace', 'field', 'pandavas', 'kauravas', 'chariot', 'doubt', 'soul', 'duty', 'mind', 'love', 'form', 'rise', 'end'];
const until = id => { const n = IDS[IDS.indexOf(id) + 1]; return n ? CUE[n] : DUR; };
function overlay(g, t) {
  const lab = (id, title, sub) => { const a = Math.min(seg(t, CUE[id] + 0.5, CUE[id] + 1.1), 1 - seg(t, until(id) - 0.9, until(id) - 0.4)); if (a <= 0) return;
    caption(g, title, { x: 96, y: 124, align: 'left', size: 56, weight: 600, a }); caption(g, sub, { x: 99, y: 170, align: 'left', size: 32, italic: true, a: a * 0.92 }); };
  lab('field', 'कुरुक्षेत्र', 'दो सेनाएँ, एक परिवार'); lab('pandavas', 'पांडव', 'पाँच भाई'); lab('kauravas', 'कौरव', 'उनके भाई और बड़े');
  lab('chariot', 'अर्जुन और कृष्ण', 'धनुर्धर और उसका मित्र'); lab('form', 'विराट रूप', 'कृष्ण का असली रूप');
  for (const [id, n, text] of LESSONS) lab(id, n, text);
  const e = seg(t, CUE['end-say2'] + 0.3, CUE['end-say2'] + 1.3);
  if (e > 0) { g.fillStyle = css('#1a1430', 0.62 * e); g.fillRect(0, 0, W, H); caption(g, 'भगवद् गीता', { y: 250, size: 96, weight: 600, a: e }); caption(g, 'भगवान का गीत', { y: 322, size: 38, italic: true, a: e * 0.9 });
    LESSONS.forEach(([, n, text], i) => caption(g, `${i + 1}.  ${text}`, { y: 440 + i * 66, size: 42, a: seg(t, CUE['end-say2'] + 2.0 + i * 0.7, CUE['end-say2'] + 2.6 + i * 0.7) })); }
}
// a name under someone's feet... over their head, popping in at its moment
const nameTag = (g, t, at, x, y, name, note) => { const a = seg(t, at, at + 0.35); if (a <= 0) return; caption(g, name, { x, y: y - 36 - 10 * (1 - E.out3(a)), size: 40, weight: 600, a }); if (note) caption(g, note, { x, y: y - 4, size: 26, italic: true, a: a * 0.9 }); };

// ---------- 1. The palace. The blind king cannot see the field; Sanjaya, who has been given far sight, tells him. ----------
function palaceScene(g, t, tt, S, o) {
  plateDraw(g, S.back);
  const v = o.vision; if (v > 0) { const c = [400, 400], R = 190 * E.out3(v);
    glow(g, c[0], c[1], R * 1.9, '#fff2c8', 0.5 * v);
    g.save(); g.beginPath(); g.arc(c[0], c[1], R, 0, TAU); g.clip(); g.drawImage(S.field.c, 500 * S.field.S, 480 * S.field.S, 1100 * S.field.S, 620 * S.field.S, c[0] - R * 1.5, c[1] - R, R * 3.2, R * 2); g.restore();
    inkLoop(g, ring(c[0], c[1], R, R, 40), 7, { col: css('#e9c46a'), seed: 3 }); }
  person(g, 1090, 912, 1.0, { who: 'king', blink: true, tilt: -0.08 + 0.03 * Math.sin(tt * 0.8) + (o.nod || 0), armR: [1.2, 0.4], armL: [1.9, 2.7], smile: o.smile ?? -0.1, mouth: o.ask ? 0.35 * Math.max(0, Math.sin(tt * 9)) : 0 });
  slab(g, 960, 880, 1220, 950, '#e9c46a', '#b8962a', { sw: 6, lw: 2.4, seed: 9 });
  person(g, 640, 1010, 1.1, Object.assign({ who: 'sanjaya', blink: blinkAt(tt, 2) }, o.sanjaya));
}
shot('palace', CUE.palace, CUE.field, () => ({ back: palacePlate(), field: fieldPlate(7) }), (g, local, t, S) => {
  const tt = on2(t), D = CUE.field - CUE.palace, u = local / D, L = LINE('palace-say1'), ask = tt > L.t + L.d * 0.55 && tt < L.t + L.d, v = seg(tt, L.t + L.d * 0.6, L.t + L.d * 0.85);
  g.save(); cam(g, lerp(1000, 900, E.io2(u)), lerp(540, 520, E.io2(u)), lerp(1.12, 1.0, E.io2(u)));
  palaceScene(g, t, tt, S, { vision: v, ask, sanjaya: { armL: [lerp(1.74, -2.5, v), lerp(1.64, -2.3, v)], look: [lerp(0.8, -0.8, v), lerp(0, -0.9, v)], tilt: lerp(0.04, -0.08, v), brow: v * 0.6, smile: 0.3 } });
  g.restore(); motes(g, t, 24, 5, [1100, 150, 700, 600], '#fff2d4', 0.35);
});

// ---------- 2. Kurukshetra at sunrise. A slow look from one army across to the other. ----------
shot('field', CUE.field, CUE.pandavas, () => ({ back: fieldPlate(7) }), (g, local, t, S) => {
  const D = CUE.pandavas - CUE.field, u = local / D;
  g.save(); cam(g, lerp(620, 1340, E.io2(u)), 600, 1.3); plateDraw(g, S.back); g.restore();
  motes(g, t, 40, 9, [0, 500, 1920, 500], '#f6e6c4', 0.4, 3);
}, { in: { type: 'dissolve', dur: 0.8 } });

// ---------- 3 and 4. The two sides, each named as the narrator says the name. ----------
function lineup(id, cast, fr, flagCol) {
  shot(id, CUE[id], until(id), () => ({ back: fieldPlate(8, { empty: true }) }), (g, local, t, S) => {
    const tt = on2(t), L = LINE(id + '-say1'), D = until(id) - CUE[id], u = local / D;
    g.save(); cam(g, 960, 560, lerp(1.0, 1.05, u)); plateDraw(g, S.back);
    for (const x of [140, 1780]) pennant(g, x, 900, 520, tt, flagCol, mixv(flagCol, '#000000', 0.3));
    cast.forEach(([who, name, note, sc], i) => { const x = 960 + (i - (cast.length - 1) / 2) * (1500 / cast.length), at = L.t + L.d * fr[i], hop = Math.sin(Math.PI * seg(tt, at, at + 0.45)), on = seg(tt, at, at + 0.3);
      person(g, x, 960, sc, { who, bob: -16 * hop, brow: on * 0.4, smile: 0.2 + 0.5 * on, look: [0, 0], armR: who === 'arjuna' ? [0.9, -0.6] : undefined, blink: blinkAt(tt, i * 3 + 1) });
      if (who === 'arjuna') bow(g, x + 86 * sc, 960 - 330 * sc, sc * 1.1, 0.1);
      nameTag(g, t, at, x, 960 - 480 * sc - (who === 'krishna' ? 40 : 0), name, note); });
    g.restore();
  }, { in: { type: 'dissolve', dur: 0.6 } });
}
lineup('pandavas', [['yudhi', 'युधिष्ठिर', 'सबसे बड़े', 0.95], ['bhima', 'भीम', 'सबसे बलवान', 1.1], ['arjuna', 'अर्जुन', 'धनुर्धर', 0.98], ['nakula', 'नकुल', '', 0.92], ['sahadeva', 'सहदेव', '', 0.92]], [0.42, 0.56, 0.67, 0.78, 0.92], '#f08a2a');
lineup('kauravas', [['duryodhana', 'दुर्योधन', 'चचेरा भाई', 1.0], ['bhishma', 'भीष्म', 'पितामह', 1.02], ['drona', 'द्रोण', 'गुरु', 0.96], ['karna', 'कर्ण', 'वीर योद्धा', 1.0]], [0.36, 0.60, 0.76, 0.90], '#5a3a7a');

// ---------- 5. The chariot. Krishna drives; Arjuna stands behind him with his bow. They ride out between the armies. ----------
function team(g, x, y, s, tt, run) { horse(g, x + 520 * s, y - 14 * s, s * 0.98, tt, run, { col: '#e6e4de', sh: '#b4b4bc', ph: 1.3 }); return horse(g, x + 480 * s, y + 6 * s, s, tt, run); }
function riders(g, tt, o) { return (x, fy) => {
  const s = o.s, ax = x - 84 * s, kx = x + 70 * s;
  const A = person(g, ax, fy + (o.sink || 0) * s, s, Object.assign({ who: 'arjuna', blink: blinkAt(tt, 1) }, o.arjuna));
  if (o.bow) bow(g, A.L[0] - 6 * s, A.L[1] - 20 * s, s * 1.1, o.bowRot ?? 0.12);
  const K = person(g, kx, fy, s, Object.assign({ who: 'krishna', blink: blinkAt(tt, 4) }, o.krishna));
  if (o.conch) conch(g, K.R[0] + 6, K.R[1] - 6, s * 0.7, -0.6);
  o.K = K; }; }
shot('chariot', CUE.chariot, CUE.doubt, () => ({ back: fieldPlate(7) }), (g, local, t, S) => {
  const tt = on2(t), D = CUE.doubt - CUE.chariot, u = local / D, x = lerp(260, 900, u), ask = seg(tt, CUE['chariot-say2'], CUE['chariot-say2'] + 0.5), s = 0.92;
  g.save(); cam(g, x + 260, 600, 1.12); plateDraw(g, S.back);
  const o = { s, bow: true, arjuna: { armL: [1.9, 1.1], armR: [lerp(1.4, -0.15, ask), lerp(1.5, -0.3, ask)], look: [0.9, -0.2], smile: 0.3, mouth: ask * 0.4 * Math.max(0, Math.sin(tt * 9)) * (1 - seg(tt, CUE['chariot-say2'] + 4.5, CUE['chariot-say2'] + 5)) }, krishna: { reachR: [x + 230 * s, 940 - 360 * s], look: [0.9, 0], smile: 0.7 } };
  const bit = team(g, x, 940, s, tt, 1);
  chariot(g, x, 940, s, tt, -tt * 5, riders(g, tt, o));
  ink(g, [o.K.R, bit], 3, { col: css('#8f2f28'), t0: 0, t1: 0, min: 0.9 });
  for (let i = 0; i < 8; i++) { const h = hash(i, 3), a = ((tt * 1.2 + h) % 1); g.fillStyle = css('#e6c890', 0.4 * (1 - a)); g.beginPath(); g.ellipse(x - 120 - a * 260, 940 - a * 60 - h * 20, 20 + a * 50, 14 + a * 30, 0, 0, TAU); g.fill(); }
  g.restore();
}, { in: { type: 'dissolve', dur: 0.6 } });

// ---------- 6. The doubt. He sees who stands against him; the bow slips; he sinks down in the chariot. ----------
shot('doubt', CUE.doubt, CUE.soul, () => ({ back: fieldPlate(7) }), (g, local, t, S) => {
  const tt = on2(t), D = CUE.soul - CUE.doubt, u = local / D, x = 760, s = 0.92, slip = CUE['doubt-say2'] + 0.3, fall = E.in2(seg(tt, slip, slip + 0.7)), sink = E.io2(seg(tt, slip + 0.5, slip + 1.8)), w = seg(tt, CUE['doubt-say1'], CUE['doubt-say1'] + 3);
  g.save(); cam(g, lerp(1100, 900, E.io2(u)), lerp(600, 620, E.io2(u)), lerp(1.08, 1.3, E.io2(u))); plateDraw(g, S.back);
  for (const [who, px, sc] of [['drona', 1640, 0.5], ['bhishma', 1740, 0.54], ['duryodhana', 1850, 0.5]]) person(g, px, 850, sc, { who, flip: true, look: [0.8, 0], smile: -0.1 });
  const o = { s, sink: 150 * sink, bow: fall <= 0, arjuna: { armL: fall > 0 ? [1.74, 1.64] : [1.9, 1.1], tilt: 0.16 * sink, look: [lerp(0.9, 0.2, sink), lerp(-0.1, 0.9, sink)], worry: w, brow: -0.3 * sink, smile: lerp(0.2, -0.8, w), blink: sink > 0.8 }, krishna: { flip: sink > 0.3, look: [0.8, 0.3 * sink], smile: 0.5, tilt: 0.05 * sink } };
  team(g, x, 940, s, tt, 0);
  chariot(g, x, 940, s, tt, 0, riders(g, tt, o));
  if (fall > 0) bow(g, x - 210 * s - 30 * fall, lerp(940 - 480 * s, 930, fall), s * 1.1, 0.12 + fall * 1.5);
  g.restore();
}, { in: { type: 'dissolve', dur: 0.6 } });
