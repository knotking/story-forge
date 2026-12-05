// ================= The Ramayana: scenes 1 to 10 (Valmiki, Bal Kand, Ayodhya Kand) =================
WHO.king2 = Rb('#5a3a7a', '#3e2858', '#33363e', '#22242a', { hat: 'crown', moustache: '#1e1a1c', neck: GOLD });
const DISS = { in: { type: 'dissolve', dur: 0.6 } };
const who = (g, w, x, y, s, o) => person(g, x, y, s, Object.assign({ who: w }, o));
const speak = (tt, on) => on ? 0.35 * Math.max(0, Math.sin(tt * 9)) : 0;
const hop = (tt, a) => -16 * Math.sin(Math.PI * seg(tt, a, a + 0.45));
const fold = (x, y, s, dx = 0) => ({ reachL: [x - 4 + dx, y - 250 * s], reachR: [x + 4 + dx, y - 250 * s], bendL: -1, bendR: -1 });   // hands joined at the chest
const topTag = (g, t, a, Pn, name, note, o) => tag(g, t, a, Pn.top[0], Pn.top[1] - 14, name, note, o);
const sitY = (ground, s) => ground + SITF * s, seatY = (ground, s) => ground + SITC * s;
const crownP = (g, x, y, s) => { gcels(g, xf([[-46, 0], [-51, -25], [-34, -20], [-27, -54], [-10, -64], [0, -94], [10, -64], [27, -54], [34, -20], [51, -25], [46, 0]], mat(x, y, 0, s)), GOLD, GOLDSH, s, 87); fillPts(g, ring(x, y - 14 * s, 6.5 * s, 6.5 * s, 10), css(RED)); };

// ---------- 1. Valmiki by the Tamasa. Two cranes, then one; the first verse; the poem's name. ----------
shot('valmiki', CUE.valmiki, CUE.ayodhya, () => ({ back: P_ashram() }), (g, local, t, S) => {
  const tt = on2(t), D = CUE.ayodhya - CUE.valmiki, u = local / D, L2 = LN('valmiki', 2), sad = seg(tt, L2.t + 0.2, L2.t + 1.8), wr = tt > at('valmiki', 2, 0.42), ttl = seg(t, at('valmiki', 2, 0.86), at('valmiki', 2, 0.86) + 0.8);
  g.save(); cam(g, lerp(900, 960, E.io2(u)), lerp(570, 540, E.io2(u)), lerp(1.1, 1.0, E.io2(u))); plateDraw(g, S.back);
  hut(g, 1640, 870, 0.9);
  crane(g, 1230 + 150 * Math.sin(t * 0.45), 330 + 40 * Math.cos(t * 0.6) + 80 * sad, 0.8, Math.sin(tt * 5), false);
  if (sad < 1) crane(g, 1100 + 150 * Math.sin(t * 0.45 - 0.5) - 500 * sad, 380 + 40 * Math.cos(t * 0.6 - 0.4) - 260 * sad, 0.8 * (1 - 0.6 * sad), Math.sin(tt * 5 + 1), false);
  const V = who(g, 'valmiki', 640, sitY(940, 1), 1.0, { sit: 'floor', look: wr ? [0.5, 0.8] : [0.8, -0.7 * (1 - sad * 0.3)], tilt: wr ? 0.1 : -0.06, worry: sad * (wr ? 0 : 1), smile: wr ? 0.4 : 0.2 - 0.5 * sad, blink: blinkAt(tt, 2), armL: [1.3, 0.35], reachR: wr ? [730 + 16 * Math.sin(tt * 5), 852 + 4 * Math.sin(tt * 9)] : undefined, armR: [1.2, 0.9] });
  slab(g, 668, 856, 810, 872, '#e6d8a8', '#b8a878', { sw: 3, seed: 7 }); if (wr) for (let i = 0; i < 3; i++) seam(g, [[680, 861 + i * 3.4], [680 + 110 * seg(tt, at('valmiki', 2, 0.42) + i * 1.2, at('valmiki', 2, 0.42) + 1.2 + i * 1.2), 861 + i * 3.4]], 1.6, css('#5a3a2a'), i, 0.8);
  topTag(g, t, at('valmiki', 1, 0.6), V, 'वाल्मीकि', 'आदिकवि, रामायण के रचयिता');
  g.restore(); motes(g, t, 26, 5, [0, 300, 1920, 600], '#fff2d4', 0.4);
  const sh = Math.min(seg(t, at('valmiki', 2, 0.44), at('valmiki', 2, 0.44) + 0.8), 1 - ttl);
  if (sh > 0) { plaque(g, 560, 176, 1010, 150, 0.5 * sh); hi(g, 'मा निषाद प्रतिष्ठां त्वमगमः शाश्वतीः समाः।', 1065, 236, 40, { a: sh, col: '#ffe9b8' }); hi(g, 'यत्क्रौञ्चमिथुनादेकमवधीः काममोहितम्॥', 1065, 298, 40, { a: sh, col: '#ffe9b8' }); }
  if (ttl > 0) { glow(g, 1100, 250, 620, '#fff2c8', 0.5 * ttl); hi(g, 'रामायण', 1100, 300, 170, { weight: 600, a: ttl, col: '#fff0c8' }); hi(g, 'महर्षि वाल्मीकि की रची राम की कथा', 1100, 372, 38, { a: ttl * 0.95 }); }
});

// ---------- 2. Ayodhya on the Sarayu, then the court: King Dasharatha and his three queens. ----------
shot('city', CUE.ayodhya, at('ayodhya', 1, 0.42), () => ({ back: P_city() }), (g, local, t, S) => {
  const u = local / (at('ayodhya', 1, 0.42) - CUE.ayodhya);
  g.save(); cam(g, lerp(820, 1040, u), lerp(600, 580, u), 1.18); plateDraw(g, S.back);
  for (let i = 0; i < 5; i++) bird(g, 500 + i * 70 + t * 40, 260 + 30 * Math.sin(i * 2 + t), 22, Math.sin(t * 7 + i), css('#5a4a52'));
  g.restore(); motes(g, t, 30, 9, [0, 400, 1920, 500], '#fff2d4', 0.35);
}, DISS);
function court(g, t, tt, S, o = {}) {   // the hall of Ayodhya with its throne
  plateDraw(g, S.back); glow(g, 960, 520, 520, '#fff2c8', o.glow ?? 0.25); throne(g, 960, 870, 1.0, o.wide || 1);
}
shot('court', at('ayodhya', 1, 0.42), CUE.brothers, () => ({ back: P_hall() }), (g, local, t, S) => {
  const tt = on2(t), u = local / (CUE.brothers - at('ayodhya', 1, 0.42)), a1 = at('ayodhya', 2, 0.4), a2 = at('ayodhya', 2, 0.6), a3 = at('ayodhya', 2, 0.84);
  g.save(); cam(g, 960, lerp(560, 540, E.io2(u)), lerp(1.06, 1.0, E.io2(u))); court(g, t, tt, S);
  const Dn = who(g, 'dasharatha', 960, seatY(870, 1), 1.0, { sit: 'chair', smile: 0.6, look: [0, 0], blink: blinkAt(tt, 1), armR: [1.0, 0.5], armL: [2.1, 2.6] });
  const K1 = who(g, 'kaushalya', 590, 930 , 0.92, { bob: hop(tt, a1), look: [0.6, 0], smile: 0.6, blink: blinkAt(tt, 2) });
  const K2 = who(g, 'kaikeyi', 1320, 930, 0.92, { flip: true, bob: hop(tt, a2), look: [0.6, 0], smile: 0.6, blink: blinkAt(tt, 3) });
  const K3 = who(g, 'sumitra', 1610, 930, 0.92, { flip: true, bob: hop(tt, a3), look: [0.6, 0], smile: 0.6, blink: blinkAt(tt, 4) });
  tag(g, t, at('ayodhya', 1, 0.6), 960, 318, 'दशरथ', 'अयोध्या के राजा');
  topTag(g, t, a1, K1, 'कौशल्या', 'बड़ी रानी, राम की माता'); topTag(g, t, a2, K2, 'कैकेयी', 'भरत की माता'); topTag(g, t, a3, K3, 'सुमित्रा', 'लक्ष्मण और शत्रुघ्न की माता');
  g.restore(); motes(g, t, 20, 5, [300, 150, 1300, 600], '#fff2d4', 0.3);
}, DISS);

// ---------- 3. The four brothers, each beside his mother. ----------
shot('brothers', CUE.brothers, CUE.vishwamitra, () => ({ back: P_hall() }), (g, local, t, S) => {
  const tt = on2(t), u = local / (CUE.vishwamitra - CUE.brothers), f = [0.36, 0.52, 0.84, 0.95].map(x => at('brothers', 1, x));
  g.save(); cam(g, 960, 560, lerp(1.0, 1.04, u)); plateDraw(g, S.back);
  who(g, 'dasharatha', 170, 880, 0.66, { smile: 0.7, look: [0.8, 0], blink: blinkAt(tt, 1) });
  for (const [w, x] of [['kaushalya', 610], ['kaikeyi', 965], ['sumitra', 1320]]) who(g, w, x, 880, 0.66, { smile: 0.7, look: [0, 0.4], blink: blinkAt(tt, x) });
  const cast = [['rama', 430, 'राम', 'कौशल्या के पुत्र, सबसे बड़े'], ['bharata', 790, 'भरत', 'कैकेयी के पुत्र'], ['lakshmana', 1140, 'लक्ष्मण', 'सुमित्रा के पुत्र'], ['shatrughna', 1500, 'शत्रुघ्न', 'सुमित्रा के पुत्र']];
  cast.forEach(([w, x, nm, note], i) => { const on = seg(tt, f[i], f[i] + 0.3), Pn = who(g, w, x, 970, 0.86, { bob: hop(tt, f[i]), smile: 0.3 + 0.5 * on, brow: on * 0.4, look: [0, 0], blink: blinkAt(tt, i * 3 + 1), armL: w === 'rama' ? [2.2, 1.0] : undefined });
    if (w === 'rama') bow(g, Pn.L[0] - 8, Pn.L[1] - 30, 0.9, 0.1); topTag(g, t, f[i], Pn, nm, note); });
  g.restore(); heading(g, t, CUE.brothers + 0.5, CUE.vishwamitra - 0.2, 'अयोध्या का राजपरिवार', 'राजा दशरथ, तीन रानियाँ और चार पुत्र');
}, DISS);

// ---------- 4. Vishwamitra leads Rama and Lakshmana through the forest. ----------
shot('vishwamitra', CUE.vishwamitra, CUE.mithila, () => ({ back: P_forest() }), (g, local, t, S) => {
  const tt = on2(t), D = CUE.mithila - CUE.vishwamitra, u = local / D, x0 = lerp(420, 1180, u), w = walk(tt);
  g.save(); cam(g, x0 + 160, 590, 1.1); plateDraw(g, S.back);
  slab(g, 1700, 930, 1840, 960, '#b8683a', '#7f4424', { seed: 3 }); fire(g, 1770, 930, 0.9, t, 4);
  const Lk = who(g, 'lakshmana', x0 - 230, 960, 0.86, Object.assign({ look: [0.8, 0], smile: 0.5, blink: blinkAt(tt, 3), armL: [2.2, 1.0] }, w)); bow(g, Lk.L[0] - 8, Lk.L[1] - 30, 0.85, 0.1);
  const Rm = who(g, 'rama', x0, 960, 0.88, Object.assign({ look: [0.8, 0], smile: 0.6, blink: blinkAt(tt, 1), armL: [2.2, 1.0] }, { stride: -w.stride, bob: w.bob })); bow(g, Rm.L[0] - 8, Rm.L[1] - 30, 0.9, 0.1);
  const Vm = who(g, 'vishwamitra', x0 + 270, 960, 0.95, Object.assign({ look: [0.8, 0], smile: 0.3, blink: blinkAt(tt, 5), armR: [0.5, 0.2] }, w)); ink(g, [[Vm.R[0], Vm.R[1] - 150], [Vm.R[0] + 6, 960]], 8, { col: css('#7a4a2a'), t0: 0, t1: 0.05, min: 0.8 });
  topTag(g, t, at('vishwamitra', 1, 0.1), Vm, 'विश्वामित्र', 'महर्षि, राम और लक्ष्मण के गुरु'); topTag(g, t, at('vishwamitra', 1, 0.24), Rm, 'राम'); topTag(g, t, at('vishwamitra', 1, 0.36), Lk, 'लक्ष्मण');
  g.restore(); motes(g, t, 30, 5, [0, 200, 1920, 700], '#fff2d4', 0.35);
}, DISS);

// ---------- 5. Mithila. King Janaka's vow, Shiva's bow, and Rama. ----------
function mithilaFolk(g, tt, o = {}) {
  const Jn = who(g, 'janaka', 300, 950, 0.95, { look: [0.8, 0], smile: o.joy ? 0.9 : 0.4, brow: o.joy ? 0.5 : 0, blink: blinkAt(tt, 2), armR: o.vow ? [0.2, -0.6] : undefined, mouth: speak(tt, o.vow) });
  return Jn;
}
shot('mithila', CUE.mithila, CUE.wedding, () => ({ back: P_mithila() }), (g, local, t, S) => {
  const tt = on2(t), D = CUE.wedding - CUE.mithila, u = local / D, L1 = LN('mithila', 1), L2 = LN('mithila', 2);
  const tryK = seg(tt, L2.t, L2.t + 0.6) * (1 - seg(tt, at('mithila', 2, 0.36), at('mithila', 2, 0.46))), come = E.io2(seg(tt, at('mithila', 2, 0.36), at('mithila', 2, 0.56))), lift = E.io2(seg(tt, at('mithila', 2, 0.6), at('mithila', 2, 0.8))), brk = E.out3(seg(t, at('mithila', 2, 0.9), at('mithila', 2, 0.9) + 0.25));
  g.save(); cam(g, lerp(900, 1020, E.io2(u)), lerp(560, 540, E.io2(u)), lerp(1.0, 1.1, E.io2(u))); plateDraw(g, S.back);
  const Jn = mithilaFolk(g, tt, { vow: tt > L1.t + 1.5 && tt < L1.t + L1.d, joy: brk > 0 });
  const St = who(g, 'sita', 520, 950, 0.9, { look: [0.8, brk > 0 ? -0.2 : 0.2], smile: 0.3 + 0.6 * brk, brow: brk * 0.5, blink: blinkAt(tt, 4) });
  who(g, 'vishwamitra', 1790, 950, 0.9, { flip: true, look: [0.8, 0], smile: 0.4, blink: blinkAt(tt, 5) }); who(g, 'lakshmana', 1640, 950, 0.86, { flip: true, look: [0.8, 0], smile: 0.4 + 0.5 * brk, brow: brk * 0.5, blink: blinkAt(tt, 3) });
  slab(g, 880, 800, 1300, 830, '#d9b44a', '#a8842a', { seed: 2 }); for (const x of [900, 1250]) slab(g, x, 830, x + 30, 950, '#b8bcc0', '#8a8e92', { seed: x });
  if (tryK > 0) who(g, 'king2', 820, 950, 0.92, { lean: 0.2 * tryK, reachR: [1000, 790], reachL: [960, 790], look: [0.8, 0.6], worry: 1, smile: -0.6, bob: 3 * Math.sin(tt * 20) * tryK, blink: blinkAt(tt, 7) });
  const rx = lerp(1470, 1290, come), by = lerp(776, 560, lift), bx = lerp(1090, 1180, lift), rot = lerp(Math.PI / 2, 0.12, lift);
  const Rm = who(g, 'rama', rx, 950, 0.9, Object.assign({ flip: true, look: [0.8, lift > 0 ? -0.2 : 0.3], smile: 0.5, blink: blinkAt(tt, 1) }, come > 0 && come < 1 ? walk(tt) : {}, come >= 1 ? { reachR: [bx + 20, by + (lift > 0.5 ? 0 : 10)], reachL: [bx + 40, by + 60 * lift] } : {}));
  shivBow(g, bx, by, 0.72, rot, brk);
  if (brk > 0 && brk < 1) for (let i = 0; i < 10; i++) streak(g, [bx, by], pol([bx, by], i * 0.63 + 0.2, 80 + 200 * brk), 5, '#fff6d0', 1 - brk);
  topTag(g, t, at('mithila', 1, 0.14), Jn, 'जनक', 'मिथिला के राजा'); topTag(g, t, at('mithila', 1, 0.78), St, 'सीता', 'जनक की पुत्री');
  tag(g, t, at('mithila', 1, 0.44), 1090, 730, 'शिव धनुष', null, { until: at('mithila', 2, 0.58) }); topTag(g, t, at('mithila', 2, 0.5), Rm, 'राम');
  g.restore();
  const fl = seg(t, at('mithila', 2, 0.9), at('mithila', 2, 0.9) + 0.08) * (1 - seg(t, at('mithila', 2, 0.9) + 0.08, at('mithila', 2, 0.9) + 0.6)); if (fl > 0) { g.fillStyle = css('#fffbe6', 0.6 * fl); g.fillRect(0, 0, W, H); }
}, DISS);

// ---------- 6. The wedding. ----------
shot('wedding', CUE.wedding, CUE.manthara, () => ({ back: P_mithila() }), (g, local, t, S) => {
  const tt = on2(t), u = local / (CUE.manthara - CUE.wedding);
  g.save(); cam(g, 960, lerp(560, 540, u), lerp(1.12, 1.04, E.out3(u))); plateDraw(g, S.back); glow(g, 960, 600, 560, '#fff2c8', 0.35);
  mithilaFolk(g, tt, { joy: true }); who(g, 'lakshmana', 520, 950, 0.86, { look: [0.8, 0], smile: 0.9, blink: blinkAt(tt, 3) });
  who(g, 'dasharatha', 1500, 950, 0.95, { flip: true, look: [0.8, 0], smile: 0.9, blink: blinkAt(tt, 6) }); who(g, 'vishwamitra', 1720, 950, 0.9, { flip: true, look: [0.8, 0], smile: 0.6, armR: [-0.6, -1.3], blink: blinkAt(tt, 5) });
  const Rm = who(g, 'rama', 830, 960, 0.95, { look: [0.8, 0], smile: 0.8, blink: blinkAt(tt, 1), reachR: [960, 690] });
  const St = who(g, 'sita', 1090, 960, 0.92, { flip: true, look: [0.8, 0.3], smile: 0.8, blink: blinkAt(tt, 4), reachR: [960, 700] });
  for (const [x, s] of [[830, 0.95], [1090, 0.92]]) garland(g, [x - 40 * s, 960 - 316 * s], [x + 40 * s, 960 - 316 * s], 96 * s, x < 900 ? '#f08a2a' : '#e8527a');
  slab(g, 900, 968, 1020, 990, '#b8683a', '#7f4424', { seed: 3 }); fire(g, 960, 968, 0.7, t, 6);
  g.restore(); petals(g, t, 46, 11, ['#f08a2a', '#f6d24a', '#e8527a', '#fff6e2']); heading(g, t, CUE.wedding + 0.4, CUE.manthara - 0.2, 'राम-सीता विवाह');
}, DISS);

// ---------- 7. Manthara whispers; Kaikeyi asks for her two boons. ----------
shot('manthara', CUE.manthara, CUE.exile, () => ({ back: P_hall() }), (g, local, t, S) => {
  const tt = on2(t), D = CUE.exile - CUE.manthara, u = local / D, L1 = LN('manthara', 1), L2 = LN('manthara', 2), wh = seg(tt, at('manthara', 1, 0.5), at('manthara', 1, 0.62)), turn = seg(tt, at('manthara', 1, 0.7), L1.t + L1.d), ask = tt > L2.t, b1 = at('manthara', 2, 0.36), b2 = at('manthara', 2, 0.62), grief = E.io2(seg(tt, at('manthara', 2, 0.7), at('manthara', 2, 0.95)));
  g.save(); cam(g, lerp(900, 1040, E.io2(u)), 550, lerp(1.06, 1.12, E.io2(u))); plateDraw(g, S.back); tint(g, '#2a1c48', 0.34);
  const mx = lerp(lerp(420, 800, E.io2(wh)), 480, E.io2(seg(tt, L2.t, L2.t + 1.2)));
  const Mn = who(g, 'manthara', mx, 950, 0.8, Object.assign({ lean: 0.2, look: [0.9, -0.3], smile: 0.1, brow: -0.4, blink: blinkAt(tt, 8), reachR: wh >= 1 && !ask ? [mx + 110, 950 - 300 * 0.8] : undefined, mouth: speak(tt, wh >= 1 && !ask) }, wh > 0 && wh < 1 ? walk(tt) : {}));
  ink(g, [[Mn.L[0], Mn.L[1] - 80], [Mn.L[0] + 4, 950]], 7, { col: css('#5a3a22'), t0: 0, t1: 0.05, min: 0.8 });
  const Kk = who(g, 'kaikeyi', 1000, 950, 0.96, { flip: !ask, look: [0.8, 0], smile: lerp(0.6, -0.5, turn), brow: -0.6 * turn, worry: 0, blink: blinkAt(tt, 3), armR: ask ? [-0.5, -1.4] : undefined, mouth: speak(tt, ask && tt < L2.t + L2.d) });
  const dx = lerp(2050, 1400, E.out3(seg(tt, L2.t - 0.6, L2.t + 0.8)));
  const Dn = who(g, 'dasharatha', dx, 950, 0.98, Object.assign({ flip: true, lean: -0.1 * grief, tilt: -0.2 * grief, look: [0.8, 0.6 * grief], smile: lerp(0.5, -0.9, seg(tt, b1, b1 + 0.6)), worry: seg(tt, b1, b2), blink: grief > 0.7, reachR: grief > 0.3 ? [dx - 16, 950 - 390 * 0.98] : undefined }, dx > 1410 ? walk(tt) : {}));
  topTag(g, t, at('manthara', 1, 0.56), Mn, 'मंथरा', 'कैकेयी की दासी', { until: L2.t }); topTag(g, t, at('manthara', 1, 0.74), Kk, 'कैकेयी', null, { until: L2.t + 1 });
  tag(g, t, b1, 760, 330, 'पहला वरदान', 'भरत को राजगद्दी'); tag(g, t, b2, 1210, 330, 'दूसरा वरदान', 'राम को चौदह वर्ष का वनवास');
  g.restore();
}, DISS);

// ---------- 8. Rama, Sita and Lakshmana leave Ayodhya. ----------
shot('exile', CUE.exile, CUE.ganga, () => ({ back: P_city() }), (g, local, t, S) => {
  const tt = on2(t), D = CUE.ganga - CUE.exile, u = local / D, x0 = lerp(560, 1250, u), w = walk(tt, 1.8);
  g.save(); cam(g, lerp(900, 1060, u), 600, 1.08); plateDraw(g, S.back);
  who(g, 'dasharatha', 150, 950, 0.8, { look: [0.8, 0.2], smile: -0.8, worry: 1, reachR: [270, 700], blink: blinkAt(tt, 6) });
  who(g, 'kaushalya', 300, 960, 0.78, { look: [0.8, 0.2], smile: -0.7, worry: 1, blink: blinkAt(tt, 2) }); who(g, 'sumitra', 30, 960, 0.78, { look: [0.8, 0.2], smile: -0.7, worry: 1, blink: blinkAt(tt, 4) });
  const Lk = who(g, 'lakshmanaV', x0 - 250, 970, 0.88, Object.assign({ look: [0.8, 0], smile: 0.1, blink: blinkAt(tt, 3), armL: [2.2, 1.0] }, w)); bow(g, Lk.L[0] - 8, Lk.L[1] - 30, 0.85, 0.1);
  const St = who(g, 'sitaV', x0 - 30, 970, 0.86, { look: [0.8, 0], smile: 0.3, blink: blinkAt(tt, 4), bob: w.bob });
  const Rm = who(g, 'ramaV', x0 + 190, 970, 0.9, Object.assign({ look: [0.8, 0], smile: 0.6, blink: blinkAt(tt, 1), armL: [2.2, 1.0] }, { stride: -w.stride, bob: w.bob })); bow(g, Rm.L[0] - 8, Rm.L[1] - 30, 0.9, 0.1);
  topTag(g, t, CUE.exile + 0.9, Rm, 'राम'); topTag(g, t, CUE.exile + 1.2, St, 'सीता'); topTag(g, t, CUE.exile + 1.5, Lk, 'लक्ष्मण');
  g.restore(); heading(g, t, at('exile', 1, 0.45), CUE.ganga - 0.2, 'वनवास', 'चौदह वर्ष');
}, DISS);

// ---------- 9. Guha's boat across the Ganga; and in Ayodhya the old king's lamp goes out. ----------
shot('ganga', CUE.ganga, CUE['ganga-s2'] - 0.3, () => ({ back: P_river() }), (g, local, t, S) => {
  const tt = on2(t), D = CUE['ganga-s2'] - 0.3 - CUE.ganga, u = local / D, x = lerp(560, 1240, u), y = 880 + 5 * Math.sin(t * 1.7);
  g.save(); cam(g, lerp(900, 1020, u), 570, 1.06); plateDraw(g, S.back);
  wave(g, t, 760, 3, 120, null, '#eef6f0', 2, 0.8); let Gh;
  boat(g, x, y, 1.0, (bx, by) => { Gh = who(g, 'guha', bx - 250, by, 0.82, { look: [0.8, 0], smile: 0.6, blink: blinkAt(tt, 7), armR: [0.4, 1.2 + 0.25 * Math.sin(tt * 2)], armL: [1.0, 1.6 + 0.25 * Math.sin(tt * 2)] });
    who(g, 'lakshmanaV', bx - 80, by, 0.8, { look: [0.8, 0], smile: 0.3, blink: blinkAt(tt, 3) }); who(g, 'sitaV', bx + 70, by, 0.78, { look: [0.8, 0.2], smile: 0.4, blink: blinkAt(tt, 4) }); who(g, 'ramaV', bx + 220, by, 0.82, { look: [0.8, -0.1], smile: 0.6, blink: blinkAt(tt, 1) }); });
  ink(g, [[Gh.R[0] + 30, Gh.R[1] - 190], [Gh.R[0] - 60, y + 110]], 7, { col: css('#7a5a34'), t0: 0, t1: 0.05, min: 0.8 });
  wave(g, t, y + 6, 5, 70, '#6fa4c4', '#eef6f0', 4, 1.6); wave(g, t, 1010, 6, 110, null, '#eef6f0', 6, 1.2);
  topTag(g, t, at('ganga', 1, 0.2), Gh, 'गुह', 'निषादराज, राम के मित्र');
  g.restore();
}, DISS);
shot('lamp', CUE['ganga-s2'] - 0.3, CUE.bharat, () => ({ back: P_hall() }), (g, local, t, S) => {
  const tt = on2(t), u = local / (CUE.bharat - CUE['ganga-s2'] + 0.3), out = E.io2(seg(t, at('ganga', 2, 0.55), at('ganga', 2, 0.98)));
  g.save(); cam(g, 960, 550, lerp(1.04, 1.12, E.io2(u))); court(g, t, tt, S, { glow: 0.1 }); tint(g, '#1c1838', 0.42 + 0.14 * out);
  crownP(g, 960, 742, 1.0);
  for (const [w, x, fl] of [['kaushalya', 560, false], ['sumitra', 1370, true], ['kaikeyi', 1620, true]]) who(g, w, x, 940, 0.9, { flip: fl, tilt: 0.24, look: [0.5, 0.9], smile: -0.7, worry: 1, blink: true });
  slab(g, 1160, 760, 1190, 940, GOLD, GOLDSH, { seed: 4 }); diya(g, 1140, 760, 0.42, t, 0.3 * out, out); if (out > 0.6) smoke(g, 1200, 730, t, (out - 0.6) * 1.2, 0.5, 3, '#c8c0d8');
  g.restore();
}, { in: { type: 'dissolve', dur: 0.8 } });

// ---------- 10. Bharata at Chitrakoot; then the sandals on the throne. ----------
shot('bharat', CUE.bharat, CUE['bharat-s2'] - 0.3, () => ({ back: P_forest() }), (g, local, t, S) => {
  const tt = on2(t), u = local / (CUE['bharat-s2'] - 0.3 - CUE.bharat), plead = seg(tt, at('bharat', 1, 0.3), at('bharat', 1, 0.5)), no = seg(tt, at('bharat', 1, 0.72), at('bharat', 1, 0.8)), give = seg(tt, at('bharat', 1, 0.92), at('bharat', 1, 0.92) + 0.5);
  g.save(); cam(g, 960, 570, lerp(1.04, 1.1, E.io2(u))); plateDraw(g, S.back);
  who(g, 'lakshmanaV', 1600, 950, 0.86, { flip: true, look: [0.8, 0], smile: 0.1, blink: blinkAt(tt, 3) }); who(g, 'sitaV', 1420, 950, 0.84, { flip: true, look: [0.8, 0], smile: 0.2, worry: 0.4, blink: blinkAt(tt, 4) });
  who(g, 'shatrughna', 520, 950, 0.86, Object.assign({ look: [0.8, 0], smile: -0.2, worry: 0.6, blink: blinkAt(tt, 6) }, fold(520, 950, 0.86)));
  const Rm = who(g, 'ramaV', 1200, 950, 0.92, { flip: true, look: [0.8, 0.3], smile: 0.5, tilt: no > 0 && no < 1 ? 0.08 * Math.sin(tt * 9) : 0, blink: blinkAt(tt, 1), armR: no > 0 ? [-0.3, -1.3] : undefined });
  const Bh = who(g, 'bharata', 830, 950, 0.9, Object.assign({ lean: 0.22 * plead, look: [0.8, -0.5], smile: -0.4, worry: 1, blink: blinkAt(tt, 2), mouth: speak(tt, plead > 0.9 && no <= 0) }, give > 0 ? { reachR: [960, 700], reachL: [940, 710] } : fold(830 + 50 * plead, 950, 0.9)));
  if (give > 0) { glow(g, 950, 690, 150, '#fff2b0', 0.6 * give); paduka(g, 950, 690, 0.9); }
  topTag(g, t, at('bharat', 1, 0.05), Bh, 'भरत'); topTag(g, t, at('bharat', 1, 0.5), Rm, 'राम');
  g.restore(); motes(g, t, 30, 5, [0, 200, 1920, 700], '#fff2d4', 0.35);
}, DISS);
shot('sandals', CUE['bharat-s2'] - 0.3, CUE.panchavati, () => ({ back: P_hall() }), (g, local, t, S) => {
  const tt = on2(t), u = local / (CUE.panchavati - CUE['bharat-s2'] + 0.3);
  g.save(); cam(g, 960, lerp(600, 560, E.io2(u)), lerp(1.22, 1.06, E.io2(u))); court(g, t, tt, S, { glow: 0.5 });
  glow(g, 960, 730, 220, '#fff2b0', 0.7 + 0.1 * Math.sin(t * 2)); paduka(g, 960, 742, 1.0);
  const Bh = who(g, 'bharataV', 640, sitY(950, 0.95), 0.95, Object.assign({ sit: 'floor', look: [0.8, -0.5], smile: 0.4, blink: blinkAt(tt, 2) }, fold(640, sitY(950, 0.95), 0.95, 20)));
  who(g, 'shatrughna', 1320, 950, 0.88, Object.assign({ flip: true, look: [0.8, 0], smile: 0.3, blink: blinkAt(tt, 6) }, fold(1320, 950, 0.88)));
  tag(g, t, at('bharat', 2, 0.25), 960, 318, 'राम की खड़ाऊँ', 'सिंहासन पर'); topTag(g, t, at('bharat', 2, 0.62), Bh, 'भरत', 'सेवक बनकर राज सँभाला');
  g.restore(); motes(g, t, 20, 5, [300, 150, 1300, 600], '#fff2d4', 0.3);
}, { in: { type: 'dissolve', dur: 0.8 } });
