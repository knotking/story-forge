// ================= कृष्ण की कथा: the title, and chapters 1 to 4 (the prophecy, the night of the birth, Gokul and Vrindavan, the young protector) =================
const DISS = { in: { type: 'dissolve', dur: 0.6 } }, DIP = { in: { type: 'dip', dur: 0.9, color: '#0a0a14' } };
const fireflies = (g, t, n, seed, box) => { for (let i = 0; i < n; i++) { const h1 = hash(i, seed), h2 = hash(i, seed + 1), x = box[0] + h1 * box[2] + 40 * Math.sin(t * 0.5 + i * 2.1), y = box[1] + h2 * box[3] + 26 * Math.cos(t * 0.4 + i * 1.3), a = 0.5 + 0.5 * Math.sin(t * 1.6 + i * 2.7); if (a > 0.1) { glow(g, x, y, 22, '#e6ffb0', 0.5 * a); fillPts(g, ring(x, y, 2.6, 2.6, 6), css('#f6ffd0', a)); } } };

// ---------- the title: the Yamuna at night; a flute and a peacock feather on a rock ----------
shot('title', 0, CUE.kamsa, () => ({ back: P_night() }), (g, local, t, S) => {
  const u = E.io2(local / CUE.kamsa);
  g.save(); cam(g, lerp(960, 1100, u), lerp(540, 600, u), lerp(1.0, 1.16, u)); plateDraw(g, S.back);
  flute(g, 1150, 792, 1.5, -0.06); feather(g, 1330, 905, 0.62, 0.5, 0.4 + 0.25 * Math.sin(t * 0.9));
  fireflies(g, t, 22, 3, [100, 420, 1700, 480]);
  g.restore();
});

// ---------- 1. Mathura: King Kamsa; the wedding and the voice from the sky; the prison ----------
function guardsAt(g, tt) { for (const [x, fl] of [[420, false], [1500, true]]) { spear(g, x + (fl ? -52 : 52), 930, 520); who(g, 'guard', x, 930, 0.95, { flip: fl, look: [0.4, 0], smile: 0, blink: blinkAt(tt, x) }); } }
shot('kamsa', CUE.kamsa, CUE['kamsa-s2'] - 0.4, () => ({ back: P_hall() }), (g, local, t, S) => {
  const tt = on2(t), u = E.io2(local / (CUE['kamsa-s2'] - 0.4 - CUE.kamsa));
  g.save(); cam(g, 960, lerp(560, 520, u), lerp(1.0, 1.14, u)); plateDraw(g, S.back); throne(g, 960, 870, 1.0);
  const K = who(g, 'kamsa', 960, seatY(870, 1), 1.0, { sit: 'chair', smile: -0.5, brow: -0.6, worry: -0.8, look: [0.3 * Math.sin(tt * 0.7), 0], blink: blinkAt(tt, 1), armR: [1.0, 0.5], armL: [2.1, 2.6] });
  guardsAt(g, tt);
  tag(g, t, at('kamsa', 1, 0.3), K.top[0], K.top[1] - 16, 'कंस', 'मथुरा का राजा');
  g.restore(); motes(g, t, 24, 5, [0, 200, 1920, 600], '#fff2d4', 0.3);
}, DIP);
shot('wedding', CUE['kamsa-s2'] - 0.4, CUE.prison, () => ({ back: P_hall() }), (g, local, t, S) => {
  const tt = on2(t), tv = at('kamsa', 2, 0.42), v = seg(tt, tv, tv + 0.5), fear = seg(tt, tv + 1.2, tv + 2.6), up = v * (1 - 0.3 * fear);
  g.save(); cam(g, 960, lerp(550, 520, E.io2(seg(t, tv, tv + 3))), lerp(1.04, 1.1, E.io2(seg(t, tv, tv + 3)))); plateDraw(g, S.back);
  if (v > 0) { g.save(); g.globalCompositeOperation = 'screen'; fillPts(g, [[860, -60], [1060, -60], [1420, 960], [500, 960]], css('#fff6d8', 0.3 * v * (0.85 + 0.15 * Math.sin(t * 3)))); g.restore(); glow(g, 960, 150, 620, '#fff6d8', 0.75 * v); }
  const Dv = who(g, 'devaki', 700, 930, 0.95, { look: v ? [0.3, -1] : [0.8, 0], tilt: -0.1 * up, smile: 0.6 - 0.9 * fear, worry: fear, blink: !v && blinkAt(tt, 2), armR: [0.9, 0.2], armL: [1.9, 2.6] });
  const Vs = who(g, 'vasudeva', 930, 930, 1.0, { flip: true, look: v ? [-0.3, -1] : [0.8, 0], tilt: 0.1 * up, smile: 0.6 - 0.8 * fear, worry: fear, blink: !v && blinkAt(tt, 3), armL: [0.9, 0.2] });
  garland(g, [Dv.R[0] - 6, Dv.R[1] - 4], [Vs.L[0] + 6, Vs.L[1] - 4], 50, '#e8527a');
  const K = who(g, 'kamsa', 1420, 930, 1.04, { flip: true, look: v ? [0.4, -1] : [0.8, 0], tilt: 0.12 * up, smile: 0.5 - 1.2 * v, brow: -0.8 * fear, worry: -fear, blink: !v && blinkAt(tt, 1), armR: fear ? [0.6, -0.4] : undefined });
  tag(g, t, at('kamsa', 2, 0.1), Dv.top[0] - 30, Dv.top[1] - 16, 'देवकी', 'कंस की बहन', { until: tv + 0.2 }); tag(g, t, at('kamsa', 2, 0.24), Vs.top[0] + 30, Vs.top[1] - 16, 'वसुदेव', 'देवकी के पति', { until: tv + 0.2 });
  tag(g, t, tv + 0.5, 960, 250, 'आकाशवाणी', 'आठवीं संतान कंस का अंत करेगी');
  g.restore(); if (v < 1) petals(g, t, 26, 11, ['#e8527a', '#f6d24a', '#f08a2a'], 0.8 * (1 - v)); tint(g, '#3a0a1a', 0.16 * fear);
});
// the cell, as three shots use it. door: 0 shut .. 1 open; lit: how many of the eight lamps burn
function cell(g, t, tt, S, o) {
  plateDraw(g, S.back); const [x0, y0, x1, y1] = CELL_DOOR, dz = o.door || 0;
  if (o.day) { fillPts(g, rectP(x0 + 10, y0 + 10, x1 - 10, y1), css('#ffe9b8', o.day)); glow(g, (x0 + x1) / 2, 620, 620, '#fff2c8', 0.6 * o.day); }
  const w = (x1 - x0 - 20) * (1 - 0.86 * E.io2(dz)); g.save(); g.beginPath(); g.rect(x0 + 10, y0 + 10, w, y1 - y0 - 10); g.clip();
  for (let i = 0; i < 5; i++) { const bx = x0 + 10 + (i + 0.5) * w / 5; slab(g, bx - 7 * (1 - 0.6 * dz), y0, bx + 7 * (1 - 0.6 * dz), y1, '#3a3640', '#1e1a24', { sw: 3, lw: 1.6, seed: i + 20 }); }
  for (const yy of [y0 + 120, y1 - 150]) slab(g, x0, yy, x0 + 10 + w, yy + 18, '#3a3640', '#1e1a24', { sw: 3, lw: 1.6, seed: yy }); g.restore();
  for (let i = 0; i < 8; i++) diya(g, 236 + i * 70, 600, 0.26, t + i, 0.1, o.lamp(i));
}
const lampsOut = (tt, n, a, b) => i => i < n ? seg(tt, lerp(a, b, i / n), lerp(a, b, i / n) + 0.5) : i === 6 ? 0.55 + 0.45 * seg(tt, b, b + 0.8) : 1;   // six go out one by one, the seventh fades, the eighth is not yet lit
shot('prison', CUE.prison, CUE.birth, () => ({ back: P_cell() }), (g, local, t, S) => {
  const tt = on2(t), u = E.io2(local / (CUE.birth - CUE.prison)), a = at('prison', 1, 0.62), b = CUE.birth - 1.4;
  g.save(); cam(g, lerp(960, 900, u), lerp(540, 600, u), lerp(1.0, 1.18, u));
  cell(g, t, tt, S, { door: 0, lamp: lampsOut(tt, 6, a, b) });
  chain(g, [820, 560], [905, sitY(930, 0.95) - 215], 90); chain(g, [1250, 600], [1150, sitY(930, 1) - 215], 80);
  who(g, 'devakiP', 900, sitY(930, 0.95), 0.95, { sit: 'floor', look: [-0.9, -0.3], tilt: -0.14, smile: -0.5, worry: 1, blink: blinkAt(tt, 2), armL: [1.4, 0.5], armR: [1.7, 2.6] });
  who(g, 'vasudevaP', 1140, sitY(930, 1), 1.0, { sit: 'floor', flip: true, look: [0.7, 0.3], tilt: 0.1, smile: -0.4, worry: 1, blink: blinkAt(tt, 3), armL: [1.4, 0.5], armR: [1.7, 2.6] });
  spear(g, 1552, 930, 500); who(g, 'guard', 1500, 930, 0.95, { flip: true, look: [0.5, 0], smile: 0, blink: blinkAt(tt, 5) });
  g.restore();
}, DIP);

// ---------- 2. The night of the birth: the cell, the river, Gokul ----------
shot('birth', CUE.birth, CUE.river, () => ({ back: P_cell() }), (g, local, t, S) => {
  const tt = on2(t), tb = at('birth', 1, 0.6), born = seg(tt, tb, tb + 0.8), tc = at('birth', 2, 0.08), free = E.in2(seg(tt, tc, tc + 0.5)), tg = at('birth', 2, 0.42), nod = E.io2(seg(tt, tg, tg + 0.9)), td = at('birth', 2, 0.72), dz = seg(t, td, td + 1.6);
  const fl = Math.max(flashAt(t, CUE.birth + 0.9), flashAt(t, tb - 0.25), flashAt(t, tc + 3.4)), give = E.io2(seg(tt, td + 0.6, td + 1.8));
  g.save(); cam(g, lerp(900, 1000, E.io2(seg(t, td - 1, CUE.river))), lerp(600, 580, born), lerp(1.18, 1.08, E.io2(seg(t, td - 1, CUE.river))));
  cell(g, t, tt, S, { door: dz, lamp: i => i < 7 ? 1 : 1 - born });
  if (fl > 0) fillPts(g, rectP(1068, 138, 1372, 412), css('#e6eeff', 0.8 * fl));
  // the chains: on the wrists, then fallen open on the floor
  if (free < 1) { chain(g, [820, 560], [905, 730], 90); chain(g, [1250, 600], [1180, 700], 60); } else { chain(g, [760, 950], [860, 962], 8); chain(g, [1230, 960], [1330, 950], 8); }
  const bx = lerp(905, 1110, give), by = lerp(790, 640, give);
  if (born > 0) glow(g, bx, by, 520, '#fff2c0', 0.55 * born * (0.9 + 0.1 * Math.sin(t * 2)));
  const Dv = who(g, 'devakiP', 900, sitY(930, 0.95), 0.95, { sit: 'floor', look: born ? [0.2 + 0.6 * give, 0.9 - 1.4 * give] : [0.6, -0.6], tilt: born ? 0.1 - 0.2 * give : -0.1, smile: born ? 0.8 : -0.3, worry: 1 - born, blink: blinkAt(tt, 2), reachL: [bx - 60 * (1 - give), by + 26], reachR: [bx + 40 * (1 - give) - 60 * give, by + 30 + 60 * give], bendL: -1, bendR: 1 });
  const Vs = who(g, 'vasudevaP', 1150, 930, 1.0, { flip: true, look: born ? [0.5 - 0.5 * give, 0.9] : [0.4, -0.7], tilt: born ? 0.14 : 0, smile: born ? 0.7 : -0.3, worry: 1 - born, blink: blinkAt(tt, 3), reachL: give > 0.3 ? [bx + 44, by + 30] : undefined, reachR: give > 0.3 ? [bx - 44, by + 34] : undefined, bendL: -1, bendR: 1 });
  if (born > 0) krishna(g, 'baby', bx, by, 0.82 * E.out3(born), { glow: 0, awake: true });
  // the guard: nods off
  spear(g, 1552 + 30 * nod, 930, 500); who(g, 'guard', 1500, 930 + 4 * nod, 0.95, { flip: true, lean: -0.05 * nod, tilt: -0.42 * nod, look: [0.5, 0.6 * nod], smile: 0.1, blink: nod > 0.4 || blinkAt(tt, 5) });
  tag(g, t, at('birth', 1, 0.86), bx, by - 110, 'कृष्ण', 'देवकी और वसुदेव की आठवीं संतान', { until: tc + 0.6 });
  g.restore(); tint(g, '#e6eeff', 0.22 * fl);
}, DISS);
shot('river', CUE.river, CUE.gokul, () => ({ back: plate('stormsky', () => landPlate(141, STORM, ['#000000', '#000000', '#000000'], { gy: 1300, clouds: SCLOUD, back: (g, r) => { cumulus(g, 960, 170, 900, 130, SCLOUD, r, { n: 9 }); ridge(g, r, 600, 60, 300, ['#1e2630', '#263038', '#182028'], 2, 660); forestBack(g, r, 640, 8, ['#101a1c', '#182628', '#223436', '#30484a'], 150, 70); } })) }), (g, local, t, S) => {
  const tt = on2(t), D = CUE.gokul - CUE.river, u = local / D, x = lerp(620, 1120, u), bobv = 8 * Math.sin(tt * 2.4), ts = at('river', 2, 0.12), rise = E.out3(seg(tt, ts, ts + 1.6));
  const fl = Math.max(flashAt(t, CUE.river + 1.2), flashAt(t, ts - 0.5), flashAt(t, ts + 4.2)), fx = fl === flashAt(t, ts - 0.5) ? 420 : 1500;
  g.save(); cam(g, lerp(900, 1020, u), 560, 1.06); plateDraw(g, S.back); bolt(g, fx, 5 + fx, fl);
  wave(g, t, 660, 8, 150, '#27384a', '#5a7088', 1, 1.2); wave(g, t, 720, 12, 190, '#223244', '#5a7088', 2, 1.4);
  const yb = 1085 + bobv, hy = yb - 440;       // the top of his head
  if (rise > 0) naga(g, x - 230, 990, 1.0, t, { n: 5, rise, col: '#3f6a62', belly: '#e6dca8', lean: 0.46, h: 640 });
  wave(g, t, 800, 14, 220, '#1e2e40', '#6a8098', 3, 1.5);
  glow(g, x, hy - 60, 300, '#fff2c0', 0.5);
  krishna(g, 'baby', x + 14, hy - 58, 0.8, { awake: false }); basket(g, x, hy - 34, 0.95);
  who(g, 'vasudevaP', x, yb, 1.0, { look: [0.8, 0], smile: 0, worry: 0.6, blink: blinkAt(tt, 3), reachL: [x - 74, hy + 12], reachR: [x + 74, hy + 12], bendL: 1, bendR: -1 });
  wave(g, t, 895 + bobv * 0.3, 18, 260, '#1a2a3c', '#7a90a8', 4, 1.7); wave(g, t, 1000, 20, 300, '#142234', '#5a7088', 5, 1.9);
  if (rise > 0.5) tag(g, t, at('river', 2, 0.2), x + 420, 420, 'शेषनाग', null);
  rain(g, t, 240, 7, 0.55, rise > 0.6 ? [x - 240, x + 330, hy - 250] : null);
  g.restore(); tint(g, '#e6eeff', 0.25 * fl);
}, DISS);
shot('gokul', CUE.gokul, CUE.butter, () => ({ back: P_hutN() }), (g, local, t, S) => {
  const tt = on2(t), tp = at('gokul', 1, 0.45), put = E.io2(seg(tt, tp, tp + 1.3)), tk = CUE['gokul-s2'] + 0.2, take = E.io2(seg(tt, tk, tk + 1.2)), tw = tk + 1.5, go = seg(tt, tw, CUE.butter - 0.2);
  const vx = lerp(1130, 1700, E.in2(go)), wk = go > 0 && go < 1 ? walk(tt, 1.8) : { stride: 0, bob: 0 };
  g.save(); cam(g, lerp(900, 980, E.io2(seg(t, tw, CUE.butter))), 560, lerp(1.16, 1.06, E.io2(seg(t, tw, CUE.butter)))); plateDraw(g, S.back);
  diya(g, 300, 880, 0.5, t, 0.05); glow(g, 370, 800, 700, '#ffc878', 0.35);
  cot(g, 760, 900, 1.0); sleeper(g, 520, 722, 1.0, WHO.yashoda);
  // the two babies: Krishna comes down to the cot, the girl goes up into his arms
  const kx = lerp(1050, 880, put), ky = lerp(600, 690, put), gx = lerp(700, vx - 76, take), gy = lerp(694, 610 + wk.bob, take), lean = 0.3 * Math.sin(Math.PI * put) + 0.3 * Math.sin(Math.PI * take);
  if (take < 0.5) krishna(g, 'baby', gx, gy, 0.66, { cloth: '#e8a0b8', skin: '#e3b081', skinSh: '#bd8a5c', plain: true });
  if (put >= 0.99) krishna(g, 'baby', kx, ky, 0.74, { glow: 0.7, awake: true });
  const hold = put < 0.99 ? [kx, ky] : take > 0 ? [gx, gy] : null;
  const Vs = who(g, 'vasudevaP', vx, 930, 1.0, Object.assign({ flip: go <= 0, lean: (go <= 0 ? -1 : 1) * lean * 0.8, look: [0.5, go > 0 ? 0 : 0.8], smile: 0.3, worry: 0.4, blink: blinkAt(tt, 3) }, wk,
    hold ? { reachL: [hold[0] + (go > 0 ? 40 : -44), hold[1] + 28], reachR: [hold[0] + (go > 0 ? -30 : 44), hold[1] + 30], bendL: go > 0 ? 1 : -1, bendR: go > 0 ? -1 : 1 } : {}));
  if (put < 0.99) krishna(g, 'baby', kx, ky, 0.74, { glow: 0.7, awake: false });
  if (take >= 0.5) krishna(g, 'baby', gx, gy, 0.66, { cloth: '#e8a0b8', skin: '#e3b081', skinSh: '#bd8a5c', plain: true, flip: go > 0 });
  tag(g, t, at('gokul', 1, 0.62), 560, 590, 'यशोदा', 'नंद की पत्नी', { until: CUE['gokul-s2'] });
  g.restore();
}, DISS);

// ---------- 3. Gokul and Vrindavan: the butter thief, the rope, the cows, the flute ----------
shot('butter', CUE.butter, CUE['butter-s2'] - 0.3, () => ({ back: P_hutD() }), (g, local, t, S) => {
  const tt = on2(t), ty = at('butter', 1, 0.62), seen = seg(tt, ty, ty + 0.3), yx = lerp(1700, 1500, E.out3(seg(tt, ty - 0.9, ty + 0.2))), eat = seen ? 0 : Math.max(0, Math.sin(tt * 2.6)), u = E.io2(local / (CUE['butter-s2'] - 0.3 - CUE.butter));
  g.save(); cam(g, lerp(1040, 1000, u), lerp(600, 580, u), lerp(1.22, 1.12, u)); plateDraw(g, S.back);
  pot(g, 800 + 12 * Math.sin(t * 1.6), 380, 0.9, { hang: 320, hx: -12 * Math.sin(t * 1.6), rot: 0.3 + 0.05 * Math.sin(t * 1.6) });
  if (tt > ty - 0.9) who(g, 'yashoda', yx, 930, 0.98, Object.assign({ flip: true, look: [0.8, 0.5], smile: 0.1 + 0.4 * seg(tt, ty + 1.4, ty + 2.0), brow: -0.5 * (1 - seg(tt, ty + 1.4, ty + 2.0)), armL: [2.5, 1.0], armR: [0.64, 2.1], blink: blinkAt(tt, 4) }, tt < ty ? walk(tt, 2) : {}));
  const ky = sitY(940, KS.T * 1.25), hy = ky - 360 * KS.T * 1.25;
  pot(g, 1010, 946, 0.8, { butter: true, rot: 0.12 });
  const K = krishna(g, 'T', 900, ky, 1.25, { sit: 'floor', look: seen ? [0.9, -0.3] : [0.4, 0.5], brow: seen * 0.8, smile: 0.8, mouth: seen ? 0 : 0.5 * eat, blink: !seen && blinkAt(tt, 1), tilt: seen ? 0.12 : 0.04 * Math.sin(tt * 2.6),
    reachR: seen ? [985, 850] : [lerp(990, 918, eat), lerp(868, hy + 30, eat)], reachL: [840, 900], bendR: -1 });
  fillPts(g, ring(K.R[0], K.R[1] - 6, 9, 7, 8), css('#fbf3dc')); fillPts(g, ring(K.head[0] + 12, K.head[1] + 26, 6, 4, 8), css('#fbf3dc')); fillPts(g, ring(K.head[0] - 16, K.head[1] + 22, 4, 3, 8), css('#fbf3dc'));
  for (const [sx, sy, sr] of [[1100, 968, 12], [760, 960, 9], [1150, 990, 7]]) fillPts(g, ring(sx, sy, sr, sr * 0.5, 10), css('#fbf3dc', 0.95));
  tag(g, t, at('butter', 1, 0.2), K.top[0], K.top[1] - 14, 'माखनचोर', null, { until: ty - 0.6 });
  g.restore(); motes(g, t, 20, 9, [0, 200, 1920, 600], '#fff2d4', 0.35);
}, DIP);
shot('rope', CUE['butter-s2'] - 0.3, CUE.meadow, () => ({ back: P_yard() }), (g, local, t, S) => {
  const tt = on2(t), tr = at('butter', 2, 0.5), tug = seg(tt, tr, tr + 0.4) * (0.5 + 0.5 * Math.sin(tt * 3.2)), gap = lerp(96, 34, tug), u = E.io2(local / (CUE.meadow - CUE['butter-s2'] + 0.3));
  g.save(); cam(g, lerp(960, 1000, u), lerp(590, 610, u), lerp(1.1, 1.24, u)); plateDraw(g, S.back);
  mortar(g, 760, 940, 1.0);
  const ky = 940, wy = ky - 196 * KS.T * 1.3, K = krishna(g, 'T', 1010, ky, 1.3, { look: [0.7, -0.4], smile: 0.9, blink: blinkAt(tt, 1), tilt: 0.06 * Math.sin(tt * 1.4), armL: [1.9, 1.5], armR: [1.2, 1.5] });
  rope(g, [800, 862], [958, wy], 34, 2); rope(g, [958, wy], [1066, wy + 2], 5, 0);                    // round the mortar, round his waist
  const e1 = [1076 + 10, wy + 2], e2 = [e1[0] + gap, wy - 2];
  const Y = who(g, 'yashoda', 1330, 946, 1.0, { flip: true, lean: -0.16, look: [0.7, 0.9], smile: -0.1, worry: 0.7 * seg(tt, tr, tr + 1), brow: 0.4, blink: blinkAt(tt, 4), reachL: [e2[0] + 62, e2[1] - 6], reachR: [e2[0] + 8, e2[1] + 2], bendL: 1, bendR: 1 });
  rope(g, e2, [e2[0] + 62, e2[1] - 6], 4, 1); rope(g, [e2[0] + 62, e2[1] - 6], [1290, 950], 60, 2); rope(g, [1290, 950], [1420, 962], 6, 1);
  for (const e of [e1, e2]) for (const k of [-1, 0, 1]) ink(g, [e, [e[0] + (e === e1 ? 12 : -12), e[1] + k * 6]], 2, { col: css('#c9a060'), t0: 0, t1: 0.6, min: 0.3, seed: k + 2 });
  tag(g, t, at('butter', 2, 0.16), 760, 760, 'ऊखल', null, { until: tr });
  g.restore();
});
function herd(g, t, x0, wk, hd) { cow(g, x0 + 420, 905, 0.78, t, { walk: wk, head: hd * 0.9, patch: '#b88a62' }); cow(g, x0 + 150, 930, 0.9, t + 1, { walk: wk, head: hd * 0.2 }); cow(g, x0 + 640, 962, 0.56, t + 2, { walk: wk, head: hd * 0.5, col: '#e6d2b0', sh: '#b89a72', bell: false }); }
shot('meadow', CUE.meadow, CUE['meadow-s2'] - 0.3, () => ({ back: P_meadow() }), (g, local, t, S) => {
  const tt = on2(t), D = CUE['meadow-s2'] - 0.3 - CUE.meadow, u = local / D, x0 = lerp(60, 420, u), wk = walk(tt, 1.9);
  g.save(); cam(g, lerp(860, 1040, u), 570, 1.1); plateDraw(g, S.back);
  herd(g, tt, x0 + 330, 1, 0);
  const Bl = who(g, 'balaramaB', x0 + 40, 952, 0.86, Object.assign({ look: [0.8, 0], smile: 0.6, blink: blinkAt(tt, 2), armR: [1.0, 0.3] }, wk)); ink(g, [[Bl.R[0], Bl.R[1] + 60], [Bl.R[0] + 6, Bl.R[1] - 170]], 6, { col: css('#8a5a34'), t0: 0, t1: 0.1, min: 0.8 });
  const K = krishna(g, 'B', x0 + 230, 966, 1.16, Object.assign({ look: [0.8, -0.1], blink: blinkAt(tt, 1), armR: [1.0, 0.3] }, walk(tt + 0.25, 1.9))); ink(g, [[K.R[0], K.R[1] + 50], [K.R[0] + 6, K.R[1] - 150]], 6, { col: css('#8a5a34'), t0: 0, t1: 0.1, min: 0.8 }); flute(g, x0 + 222, 966 - 190 * KS.B * 1.16, 0.5, 1.2);
  tag(g, t, at('meadow', 1, 0.55), Bl.top[0], Bl.top[1] - 14, 'बलराम', 'बड़े भाई');
  for (let i = 0; i < 4; i++) bird(g, 500 + i * 80 + t * 36, 250 + 30 * Math.sin(i * 2 + t), 20, Math.sin(t * 7 + i), css('#4a5a6a'));
  g.restore(); motes(g, t, 26, 5, [0, 300, 1920, 600], '#fff2d4', 0.4);
}, DIP);
shot('flute', CUE['meadow-s2'] - 0.3, CUE.kaliya, () => ({ back: P_meadow() }), (g, local, t, S) => {
  const tt = on2(t), u = E.io2(local / (CUE.kaliya - CUE['meadow-s2'] + 0.3)), still = seg(tt, at('meadow', 2, 0.45), at('meadow', 2, 0.7));
  g.save(); cam(g, lerp(1240, 1280, u), lerp(640, 620, u), lerp(1.3, 1.42, u)); plateDraw(g, S.back);
  cow(g, 560, 900, 0.5, tt + 2, { head: 0.8 * (1 - still), col: '#e6d2b0', sh: '#b89a72', bell: false }); deer(g, 800, 905, 0.62, tt, { head: -8 * still }); cow(g, 1040, 925, 0.86, tt, { head: 0.55 * (1 - still), patch: '#b88a62' });
  peacock(g, 1640, 950, 0.8, tt, { flip: true });
  fluting(g, 'B', 1350, 950, 1.2, tt, { flip: true, lean: 0.03 * Math.sin(tt * 1.3) });
  for (let i = 0; i < 3; i++) bird(g, 1100 + i * 130, 330 + 16 * i + 6 * Math.sin(t + i), 18, 0.2 + 0.2 * Math.sin(t * 2 + i) * (1 - still), css('#4a5a6a'));
  g.restore(); petals(g, t, 22, 21, ['#f6d24a', '#f1ece0', '#e8527a'], 0.8); motes(g, t, 24, 5, [0, 300, 1920, 600], '#fff2d4', 0.4);
});

// ---------- 4. The young protector: Kaliya, and the hill held up for seven days ----------
shot('kaliya', CUE.kaliya, CUE.govardhan, () => ({ back: P_pool() }), (g, local, t, S) => {
  const tt = on2(t), D = CUE.govardhan - CUE.kaliya, rise = E.out3(seg(tt, CUE.kaliya + 0.8, CUE.kaliya + 2.6)), tj = at('kaliya', 2, 0.1), jump = seg(tt, tj, tj + 0.9), tl = at('kaliya', 2, 0.62), bow = E.io2(seg(tt, tl, CUE.govardhan - 1.2)), clear = seg(t, tl + 0.5, CUE.govardhan - 0.3);
  g.save(); cam(g, lerp(880, 1060, E.io2(seg(t, tj - 0.5, tj + 2))), lerp(560, 540, bow), lerp(1.0, 1.1, E.io2(seg(t, tj - 0.5, tj + 2)))); plateDraw(g, S.back);
  wave(g, t, 680, 6, 150, mixv('#3a5248', '#6fa8c0', clear), '#8aa898', 1, 0.8); wave(g, t, 760, 9, 200, mixv('#2e4a3e', '#5f9ab8', clear), '#8aa898', 2, 0.9);
  const hoods = naga(g, 1180, 1060, 1.1, t, { n: 5, rise, bow: bow * 0.7, col: '#3a3848', belly: '#a8a47a', eye: '#e8523a', lean: 0.04, h: 330 });
  // Krishna: on the ledge, the leap, then the dance from hood to hood
  const beat = Math.floor((tt - tj - 0.9) * 2.2), hi2 = [2, 3, 1, 2, 4, 2, 0, 3][((beat % 8) + 8) % 8], hd = hoods[bow > 0.85 ? 2 : hi2] || [1180, 420], hopv = jump >= 1 && bow < 0.85 ? -26 * Math.abs(Math.sin((tt - tj - 0.9) * 2.2 * Math.PI)) : 0;
  const start = [330, 596], px = jump < 1 ? lerp(start[0], hd[0], jump) : hd[0], py = jump < 1 ? lerp(start[1], hd[1] + 6, jump) - 330 * Math.sin(Math.PI * jump) : hd[1] + 6 + hopv, crouch = seg(tt, tj - 0.4, tj) * (jump > 0 ? 0 : 1);
  const up = beat % 2 === 0;
  krishna(g, 'B', px, py + 10 * crouch, 1.0, jump <= 0 ? { look: [0.9, 0.2], brow: -0.3, smile: 0.2, lean: 0.12 * crouch, bob: 8 * crouch, armL: [2.2, 2.0], armR: [1.0, 1.2], blink: blinkAt(tt, 1) }
    : jump < 1 ? { look: [0.8, 0.6], smile: 0.4, lean: 0.3, armL: [3.6, 3.9], armR: [-0.5, -0.9], stride: 0.8 }
    : bow > 0.85 ? { look: [0, 0.4], smile: 0.7, armL: [2.4, 2.9], armR: [0.7, 0.2], blink: blinkAt(tt, 1) }
    : { look: [0, 0.5], smile: 0.8, tilt: up ? 0.12 : -0.12, stride: up ? 0.5 : -0.5, armL: up ? [3.5, 4.2] : [2.3, 3.3], armR: up ? [0.9, -0.2] : [-0.4, -1.1] });
  wave(g, t, 880, 14, 240, mixv('#263e34', '#4f8aa8', clear), '#9ab8a8', 3, 1.0); wave(g, t, 990, 18, 300, mixv('#1e3229', '#3f7a98', clear), '#8aa898', 4, 1.2);
  for (let i = 0; i < 5; i++) { const ph = (t * 0.5 + i * 0.2) % 1; g.strokeStyle = css('#c8d8c0', 0.5 * (1 - ph)); g.lineWidth = 3; g.beginPath(); g.ellipse(1180, 900 + i * 6, 180 + 260 * ph, 22 + 30 * ph, 0, 0, TAU); g.stroke(); }
  tag(g, t, at('kaliya', 1, 0.2), 1600, 420, 'कालिया नाग', null, { until: tj });
  g.restore(); tint(g, '#3a2a4a', 0.2 * (1 - clear)); tint(g, '#fff2c8', 0.08 * clear);
}, DIP);
shot('govardhan', CUE.govardhan, CUE.radha, () => ({ back: P_storm(), hill: P_hill() }), (g, local, t, S) => {
  const tt = on2(t), tl = at('govardhan', 1, 0.68), ant = seg(tt, tl - 0.5, tl), lift = E.out3(seg(tt, tl, tl + 1.3)), hy = 890 + 14 * ant * (1 - seg(tt, tl, tl + 0.2)) - 330 * lift, run = E.io2(seg(tt, tl + 0.9, tl + 3.0)), moving = run > 0 && run < 1;
  const tcl = at('govardhan', 2, 0.9), clr = seg(t, tcl, CUE.radha - 0.4), storm = 1 - clr, fl = storm * Math.max(flashAt(t, CUE.govardhan + 1.0), flashAt(t, tl - 1.8), flashAt(t, tl + 2.6), flashAt(t, CUE['govardhan-s2'] + 2.0)), fx = t < tl ? 300 : 1650;
  g.save(); cam(g, 960, lerp(560, 520, E.io2(lift)), lerp(1.02, 1.1, E.io2(seg(t, tl + 1, CUE.radha)))); plateDraw(g, S.back); bolt(g, fx, 9 + fx, fl);
  rain(g, t, 200, 3, 0.5 * storm);
  g.save(); g.translate(1020, hy); plateDraw(g, S.hill); g.restore();
  if (lift > 0.1) { g.fillStyle = css('#101820', 0.3 * lift); g.beginPath(); g.ellipse(1020, 935, 640, 46, 0, 0, TAU); g.fill(); }
  // the village comes in under the hill
  const wk = k => moving ? walk(tt + k, 2.1) : { stride: 0, bob: 0 }, X = (a, b) => lerp(a, b, run), cover = run < 0.2 ? { armL: [3.6, 4.6], armR: [-0.5, -1.4] } : {};
  cow(g, X(-260, 1330), 915, 0.8, tt, { walk: moving ? 1 : 0, head: 0.1, patch: '#b88a62' }); cow(g, X(2200, 1560), 940, 0.6, tt + 1, { flip: true, walk: moving ? 1 : 0, col: '#e6d2b0', sh: '#b89a72', bell: false });
  who(g, 'cowherd', X(120, 800), 925, 0.84, Object.assign({ look: [0.6, -0.7], smile: 0.2 + 0.5 * run, worry: 1 - run, blink: blinkAt(tt, 2) }, cover, wk(0)));
  who(g, 'gopi1', X(1840, 1190), 930, 0.82, Object.assign({ flip: true, look: [0.6, -0.7], smile: 0.2 + 0.5 * run, worry: 1 - run, blink: blinkAt(tt, 3) }, cover, wk(0.3)));
  who(g, 'yashoda', X(250, 930), 950, 0.88, Object.assign({ look: [-0.6, -0.6], smile: 0.3 + 0.5 * run, worry: 1 - run, blink: blinkAt(tt, 4) }, cover, wk(0.6)));
  who(g, 'cowherd2', X(1960, 1440), 955, 0.86, Object.assign({ flip: true, look: [0.7, -0.7], smile: 0.2 + 0.5 * run, worry: 1 - run, blink: blinkAt(tt, 5) }, run > 0.9 ? fold(1440, 955, 0.86, -4) : cover, wk(0.2)));
  who(g, 'child', X(40, 1060), 985, 0.6, Object.assign({ look: [-0.8, -0.9], smile: 0.8 * run, blink: blinkAt(tt, 6) }, wk(0.5)));
  // Krishna, one arm straight up, the hill on his little finger
  const ks = 1.22, S2 = ks * KS.B, kx = 620, ky = 950, hand = [kx - 36 * S2, ky - 434 * S2 - (hy - 560) * 0 ];
  const K = krishna(g, 'B', kx, ky, ks, lift > 0 ? { look: [0.5, -0.4], smile: 0.7, blink: blinkAt(tt, 1), armL: [-Math.PI / 2 - 0.8 + 0.5 * (1 - lift), -Math.PI / 2 + 0.1 + 0.6 * (1 - lift)], armR: [1.1, 1.3], bob: 6 * ant * (1 - lift) }
    : { look: [0.8, -0.5 * ant], smile: 0.4, brow: -0.2, blink: blinkAt(tt, 1), armL: ant ? [2.6, 3.2] : undefined, bob: 8 * ant });
  if (lift > 0.6) ink(g, [[K.L[0], K.L[1] - 4], [K.L[0] - 2, K.L[1] - 30 * S2]], 7 * S2, { col: css('#4f7fc8'), t0: 0, t1: 0.3, min: 0.5 });
  rain(g, t, 110, 13, 0.6 * storm, lift > 0.5 ? [380, 1680, hy] : null);
  tag(g, t, tl + 1.6, 1020, 200, 'गोवर्धन पर्वत', null, { until: CUE['govardhan-s2'] + 0.5 });
  tag(g, t, at('govardhan', 2, 0.05), 1500, 250, 'सात दिन', null, { until: tcl });
  g.restore(); tint(g, '#e6eeff', 0.22 * fl); tint(g, '#141a2a', 0.2 * storm); if (clr > 0) { glow(g, 1500, 120, 900, '#fff2c8', 0.5 * clr); }
}, DIP);
