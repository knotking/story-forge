// ================= महाभारत: Kurukshetra (Bhishma, Drona, Karna and Shalya Parvas), the grief and the crowning, the last journey, and the end card =================
const PFLAG = '#f08a2a';
// Arjuna's chariot with Krishna driving, standing or running, at cx on ground gy. o.a = what Arjuna does (person options), o.k = Krishna's
function arjunaCar(g, cx, gy, s, t, tt, run, o = {}) { let Kp, Ap; const rein = team(g, cx, gy + 1, t, run, undefined, s * 0.95 / 0.92);
  chariot(g, cx, gy, s, t, run ? t * 7 : 0.6, (x, fy) => { const ps = s * 0.86 / 0.92;
    if (o.archer) Ap = archer(g, 'arjuna', x - 86 * s / 0.92, fy + 6, ps, Object.assign({ blink: false }, o.a)); else { Ap = who(g, 'arjuna', x - 86 * s / 0.92, fy + 6, ps, Object.assign({ look: [0.8, -0.1], smile: 0.2, blink: blinkAt(tt, 2), armL: [1.3, 0.2], bob: -3 * Math.abs(Math.sin(tt * 9)) * run }, o.a)); if (o.bow !== false) bow(g, Ap.L[0] + 4, Ap.L[1] - 10, 0.8 * s / 0.92, 0); }
    Kp = krishna(g, x + 70 * s / 0.92, fy + 6, ps, Object.assign({ look: [0.8, 0], blink: blinkAt(tt, 1), reachL: [x + 176 * s / 0.92, fy - 232 * s / 0.92], reachR: [x + 190 * s / 0.92, fy - 214 * s / 0.92], bendL: -1, bendR: -1, bob: -3 * Math.abs(Math.sin(tt * 9 + 1)) * run }, o.k));
  }, { flag: PFLAG });
  if (!(o.k && o.k.armL)) for (const h of [Kp.L, Kp.R]) ink(g, [h, [lerp(h[0], rein[0], 0.5), lerp(h[1], rein[1], 0.5) + 16], rein], 3, { col: css('#8f2f28'), t0: 0, t1: 0, min: 0.9 });
  return { K: Kp, A: Ap }; }

// ---------- Bhishma Parva 1. the two armies; Krishna the charioteer; Arjuna's doubt; the teaching ----------
shot('field', CUE.field, CUE.gita, () => ({ back: P_field() }), (g, local, t, S) => {
  const tt = on2(t), D = CUE.gita - CUE.field, u = local / D, cx = lerp(300, 860, u);
  g.save(); cam(g, lerp(800, 1160, u), 590, 1.1); plateDraw(g, S.back); dust(g, t, cx - 120, 950);
  const C = arjunaCar(g, cx, 965, 0.92, t, tt, 1);
  tag(g, t, at('field', 1, 0.62), C.K.top[0] + 60, C.K.top[1] - 10, 'कृष्ण', 'सारथी, बिना शस्त्र के'); tag(g, t, at('field', 1, 0.86), C.A.top[0] - 90, C.A.top[1] - 10, 'अर्जुन');
  g.restore(); motes(g, t, 26, 7, [0, 400, 1920, 500], '#fff2d4', 0.35);
}, DIP);
shot('doubt', CUE.gita, CUE['gita-s2'] - 0.4, () => ({ back: P_field() }), (g, local, t, S) => {
  const tt = on2(t), u = E.io2(local / (CUE['gita-s2'] - 0.4 - CUE.gita)), cx = 860, tb = at('gita', 1, 0.7), sad = E.io2(seg(tt, tb - 1.6, tb + 0.4)), drop = kf(tt, [[tb, 0], [tb + 0.5, 1, E.in2]]);
  g.save(); cam(g, lerp(1160, 1060, u), lerp(590, 550, u), lerp(1.1, 1.22, u)); plateDraw(g, S.back);
  who(g, 'drona', 1990, 905, 0.5, { flip: true, look: [0.8, 0], smile: 0, blink: blinkAt(tt, 3) }); const Bh = who(g, 'bhishma', 1890, 915, 0.54, { flip: true, look: [0.8, 0], smile: 0, blink: blinkAt(tt, 4), armL: [1.3, 0.2] }); bow(g, Bh.L[0] - 2, Bh.L[1] - 6, 0.46, Math.PI);
  arjunaCar(g, cx, 965, 0.92, t, tt, 0, { bow: drop <= 0, a: { look: [0.6, 0.6 * sad], tilt: -0.2 * sad, lean: -0.04 * sad, smile: -0.5 * sad, worry: sad, blink: sad > 0.9, armL: sad > 0.6 ? [1.7, 1.6] : [1.3, 0.2], bob: 8 * sad }, k: { flip: true, look: [0.9, 0.2], smile: 0.4, armL: [-0.7, -1.4], armR: [1.5, 1.4] } });
  if (drop > 0) bow(g, cx - 300 - 30 * drop, lerp(700, 940, drop), 0.8, -1.4 * drop);
  tag(g, t, at('gita', 1, 0.14), 1900, 600, 'पितामह और गुरु', 'सामने की सेना में', { until: tb });
  g.restore(); motes(g, t, 26, 7, [0, 400, 1920, 500], '#fff2d4', 0.35);
});
shot('teach', CUE['gita-s2'] - 0.4, CUE.bhishma, () => ({ back: P_field(), rays: rayFan(900, 26, 5) }), (g, local, t, S) => {
  const tt = on2(t), u = E.io2(local / (CUE.bhishma - CUE['gita-s2'] + 0.4)), tc = at('gita', 2, 0.5), ca = seg(t, tc, tc + 0.6), rise = seg(tt, at('gita', 2, 0.95), at('gita', 2, 0.95) + 0.5);
  g.save(); cam(g, lerp(940, 960, u), lerp(610, 590, u), lerp(1.16, 1.1, u)); plateDraw(g, S.back);
  g.save(); g.globalCompositeOperation = 'screen'; g.globalAlpha = 0.5; g.translate(640, 560); g.rotate(t * 0.03); g.drawImage(S.rays, -900, -900); g.restore(); glow(g, 640, 560, 520, '#fff2c8', 0.6);
  bow(g, 1330, 1000, 0.9, -1.45);
  krishna(g, 640, 1000, 1.3, { look: [0.8, 0.5], blink: blinkAt(tt, 1), armR: [0.5, -1.4 + 0.08 * Math.sin(tt * 2.5)], armL: [1.8, 1.65], tilt: 0.05 });
  const ay = sitY(1000, 1.15); who(g, 'arjuna', 1180, ay, 1.15, Object.assign({ sit: 'floor', flip: true, look: [0.8, -0.9], tilt: 0.14, smile: 0.1 + 0.4 * rise, worry: 0.8 * (1 - rise), blink: blinkAt(tt, 2) }, fold(1180, ay + 30, 1.15)));
  g.restore();
  if (ca > 0) { plaque(g, 1010, 150, 820, 190, 0.62 * ca, '#141028'); g.fillStyle = css(GOLD, 0.9 * ca); g.fillRect(1010, 150, 820, 5);
    hi(g, 'कर्म करो, फल की चिंता मत करो', 1420, 236, 56, { weight: 700, a: ca, col: '#ffe9b0', edge: false }); hi(g, 'भगवद्गीता, अध्याय दो, श्लोक सैंतालीस का भावार्थ', 1420, 300, 28, { a: ca * 0.95, edge: false }); }
  motes(g, t, 30, 7, [0, 200, 1920, 700], '#fff2d4', 0.4);
}, DISS);

// ---------- 2. ten days of Bhishma; the bed of arrows ----------
function battle(g, t, S, a = 0.8) { plateDraw(g, S.back); host(g, t, -60, 620, 850, 1.0, '#6a4a3a', 6, 1); host(g, t, 1300, 2100, 850, 1.0, '#3a2c44', 5, -1); arrowsSky(g, t, 9, 3, 1, '#fff6d0', a); arrowsSky(g, t, 9, 9, -1, '#e8d8e8', a); }
shot('bhishmaA', CUE.bhishma, CUE['bhishma-s2'] - 0.4, () => ({ back: P_battle() }), (g, local, t, S) => {
  const tt = on2(t), D = CUE['bhishma-s2'] - 0.4 - CUE.bhishma, cyc = 1.1, ph = (tt / cyc) % 1, pull = kf(ph, [[0, 0], [0.55, 1, E.out3], [0.7, 1], [0.74, 0]]), day = clamp(Math.floor(lerp(1, 11, seg(t, at('bhishma', 1, 0.3), at('bhishma', 1, 0.98)))), 1, 10); let Bp;
  g.save(); push(g, local, D, [1060, 580, 1.04], [960, 570, 1.1]); battle(g, t, S);
  const cx = 1180, rein = team(g, cx, 966, t, 0.25, ['#f6f4ee', '#eceae4', '#f6f4ee'], 0.95, true);
  chariot(g, cx, 965, 0.92, t, t * 1.5, (x, fy) => { Bp = archer(g, 'bhishma', x + 20, fy + 6, 0.9, { flip: true, aim: -0.22, pull, smile: 0, brow: -0.3, blink: false }); }, { flip: true, col: '#d9dce0', sh: '#9a9ea8', flag: '#f1ece0' });
  if (ph > 0.74) streak(g, Bp.bow, [Bp.bow[0] - 900 * seg(ph, 0.74, 1), Bp.bow[1] - 200 * seg(ph, 0.74, 1)], 6, '#fff6d8', 1 - seg(ph, 0.9, 1));
  tag(g, t, at('bhishma', 1, 0.42), Bp.top[0] + 30, Bp.top[1] - 12, 'भीष्म', 'कौरवों के पहले सेनापति');
  g.restore(); banner(g, t, CUE.bhishma + 2.7, CUE['bhishma-s2'] - 0.6, 'अठारह दिन का युद्ध', 'दिन ' + HN(day), { x: 420, y: 140 });
}, DISS);
// Bhishma on the bed of arrows (two shots use it)
function bhishmaBed(g, tt, o = {}) { arrowBed(g, 800, 1290, 980, 852); for (const x of [800, 824, 848]) ink(g, [[x - 14, 978], [x + 4, 822]], 5.5, { col: css('#a8743f'), t0: 0, t1: 0, min: 0.9, seed: x });
  return who(g, 'bhishma', 1290, 806, 1.0, Object.assign({ lean: -Math.PI / 2, blink: true, smile: 0.2 }, o)); }
shot('bhishmaB', CUE['bhishma-s2'] - 0.4, CUE.abhimanyu, () => ({ back: P_sunset() }), (g, local, t, S) => {
  const tt = on2(t), D = CUE.abhimanyu - CUE['bhishma-s2'] + 0.4;
  g.save(); push(g, local, D, [960, 590, 1.12], [1000, 570, 1.0]); plateDraw(g, S.back);
  krishna(g, 330, 960, 1.0, bowed(0.6, { blink: blinkAt(tt, 1) })); who(g, 'yudhi', 510, 960, 0.98, bowed(1, { blink: true }));
  who(g, 'duryodhana', 1500, 960, 1.04, bowed(1, { flip: true, blink: true })); who(g, 'drona', 1680, 960, 1.0, bowed(1, { flip: true, blink: true }));
  bhishmaBed(g, tt); const ay = sitY(968, 0.95); who(g, 'arjuna', 650, ay, 0.95, Object.assign(bowed(1, { sit: 'floor', blink: true }), fold(650, ay + 30, 0.95))); bow(g, 520, 1000, 0.8, -1.5);
  tag(g, t, at('bhishma', 2, 0.6), 1060, 720, 'बाणों की शय्या');
  g.restore(); motes(g, t, 20, 7, [0, 300, 1920, 600], '#ffd8a0', 0.3);
}, DISS);

// ---------- Drona Parva: the chakravyuha, and Abhimanyu ----------
shot('abhiA', CUE.abhimanyu, CUE['abhimanyu-s2'] - 0.4, () => ({ back: P_ground() }), (g, local, t, S) => {
  const tt = on2(t), D = CUE['abhimanyu-s2'] - 0.4 - CUE.abhimanyu, tv = at('abhimanyu', 1, 0.5);
  g.save(); push(g, local, D, [960, 540, 1.0], [960, 540, 1.05]); plateDraw(g, S.back); vyuha(g, t, 6.5 * seg(tt, tv - 0.6, tv + 2.2));
  const Dr = who(g, 'drona', 250, 1010, 1.15, { look: [0.8, -0.2], smile: 0, brow: -0.3, blink: blinkAt(tt, 3), armR: [-0.3, -0.5] });
  tag(g, t, at('abhimanyu', 1, 0.1), Dr.top[0] + 40, Dr.top[1] - 14, 'द्रोण', 'अब कौरवों के सेनापति');
  g.restore(); banner(g, t, tv, CUE['abhimanyu-s2'] - 0.5, 'चक्रव्यूह', 'ऊपर से देखने पर', { x: 1560, y: 140 });
}, DIP);
shot('abhiB', CUE['abhimanyu-s2'] - 0.4, CUE['abhimanyu-s3'] - 0.4, () => ({ back: P_ground() }), (g, local, t, S) => {
  const tt = on2(t), D = CUE['abhimanyu-s3'] - CUE['abhimanyu-s2'], u = seg(t, at('abhimanyu', 2, 0.4), CUE['abhimanyu-s3'] - 0.5), p = vyPath(u * 0.97);
  g.save(); push(g, local, D, [960, 540, 1.05], [960, 540, 1.1]); plateDraw(g, S.back); vyuha(g, t, 7, u * 6 - 0.4);
  if (u > 0) { glow(g, p[0], p[1], 70, '#ffe9a0', 0.9); fillPts(g, ring(p[0], p[1], 15, 15, 12), css('#e8743a')); fillPts(g, ring(p[0], p[1], 8, 8, 10), css('#fff2c8')); }
  const A = who(g, 'abhimanyu', 1650, 1270, 1.45, { flip: true, look: [0.8, -0.2], smile: 0.4, brow: -0.3, blink: blinkAt(tt, 2) });
  tag(g, t, at('abhimanyu', 2, 0.3), A.top[0] - 10, A.top[1] - 14, 'अभिमन्यु', 'अर्जुन के किशोर पुत्र');
  g.restore();
});
shot('abhiC', CUE['abhimanyu-s3'] - 0.4, CUE.kunti, () => ({ back: P_battle() }), (g, local, t, S) => {
  const tt = on2(t), D = CUE.kunti - CUE['abhimanyu-s3'] + 0.4, tf = at('abhimanyu', 3, 0.62), gone = E.io2(seg(t, tf, tf + 1.4)), close = seg(tt, CUE['abhimanyu-s3'] - 0.4, tf);
  g.save(); push(g, local, D, [960, 570, 1.0], [960, 600, 1.14]); plateDraw(g, S.back);
  layer(g, 1 - gone, g => { arrowsSky(g, t, 9, 3, 1, '#e8d8e8', 0.8); arrowsSky(g, t, 9, 9, -1, '#e8d8e8', 0.8);
  host(g, t, -60, 520 + 160 * close, 870, 1.15, '#3a2c44', 6, 1); host(g, t, 1400 - 160 * close, 2100, 870, 1.15, '#3a2c44', 5, -1);
  wheel(g, 960, 480 + 6 * Math.sin(tt * 6), 120, tt * 0.8, false);
  who(g, 'abhimanyu', 960, 965, 1.02, { look: [Math.sin(tt * 3) * 0.8, -0.2], smile: 0, brow: -0.6, blink: false, reachL: [890, 560], reachR: [1030, 560], bendL: 1, bendR: -1, stride: 0.4 });
  host(g, t, -60, 400 + 200 * close, 930, 1.45, '#2a1e30', 8, 1); host(g, t, 1520 - 200 * close, 2100, 930, 1.45, '#2a1e30', 9, -1); });
  tint(g, '#1a1030', 0.5 * gone);
  layer(g, gone, g => { g.save(); g.translate(1010, 970); g.scale(1, 0.32); wheel(g, 0, 0, 120, 0.3, false); g.restore(); crownP(g, 880, 985, 0.9, -0.35); diya(g, 760, 990, 0.42, t, 0.15); });
  g.restore();
});

// ---------- Karna Parva: Kunti and her eldest son; the wheel in the earth ----------
shot('kunti', CUE.kunti, CUE.wheel, () => ({ back: P_river() }), (g, local, t, S) => {
  const tt = on2(t), D = CUE.wheel - CUE.kunti, tk = at('kunti', 1, 0.3), kin = E.out2(seg(tt, tk, tk + 2.2)), told = seg(tt, at('kunti', 1, 0.72), at('kunti', 1, 0.95)), no = seg(tt, CUE['kunti-s2'], CUE['kunti-s2'] + 0.5), turn = kin >= 1;
  g.save(); push(g, local, D, [1000, 580, 1.04], [940, 560, 1.16]); plateDraw(g, S.back);
  const kx = lerp(-80, 700, kin), Ku = who(g, 'kunti', kx, 968, 0.95, Object.assign({ look: [0.8, 0], smile: 0.1, worry: 0.8, blink: blinkAt(tt, 9) }, kin < 1 ? walk(tt, 1.8) : { armR: [0.3 - 0.2 * no, -0.3] }));
  const Ka = who(g, 'karna', 1080, 968, 1.02, Object.assign({ flip: turn, look: turn ? [0.7, 0.5 * told] : [0.6, -0.4], tilt: no ? 0.09 * Math.sin(tt * 4) * (1 - seg(tt, CUE['kunti-s2'] + 1.6, CUE['kunti-s2'] + 2)) : 0, smile: 0.1, worry: 0.9 * told, blink: blinkAt(tt, 7) }, (!turn || no >= 1) ? fold(1080, 968, 1.02) : {}));
  tag(g, t, tk + 2.0, Ku.top[0] - 10, Ku.top[1] - 14, 'कुंती', 'पांडवों की माता', { until: CUE['kunti-s2'] - 0.3 }); tag(g, t, at('kunti', 1, 0.05), Ka.top[0] + 30, Ka.top[1] - 14, 'कर्ण', 'अब कौरवों के सेनापति', { until: tk + 1.6 });
  g.restore(); g.save(); const v = g.createRadialGradient(960, 540, 400, 960, 540, 1100); v.addColorStop(0, 'rgba(60,30,10,0)'); v.addColorStop(1, 'rgba(60,30,10,0.4)'); g.fillStyle = v; g.fillRect(0, 0, W, H); g.restore();
  banner(g, t, at('kunti', 1, 0.36), at('kunti', 1, 0.7), 'युद्ध से पहले', null, { y: 130 });
}, DIP);
shot('wheel', CUE.wheel, CUE.gada, () => ({ back: P_battle() }), (g, local, t, S) => {
  const tt = on2(t), D = CUE.gada - CUE.wheel, tr = at('wheel', 1, 0.78), pull = kf(tt, [[tr - 2.2, 0], [tr - 1.2, 1, E.out3], [tr, 1], [tr + 0.06, 0]]), fly = seg(tt, tr, tr + 0.2), gone = E.io2(seg(t, tr + 0.2, tr + 1.3)), push2 = Math.sin(tt * 5) * 5;
  g.save(); push(g, local, D, [960, 580, 1.0], [1040, 580, 1.1]); battle(g, t, S, 0.5 * (1 - gone));
  const C = arjunaCar(g, 330, 975, 0.74, t, tt, 0, { archer: true, a: { aim: -0.05, pull } });
  team(g, 1560, 961, t, 0, ['#c9a070', '#b88a5a', '#d2aa7a'], 0.9);
  chariot(g, 1560, 1010, 0.9, t, 0.3, null, { rot: -0.11, col: '#d9a83a', sh: '#96701e', flag: '#b8472c' });
  cels(g, catmull([[1400, 1016], [1470, 948], [1570, 930], [1670, 950], [1740, 1016], [1560, 1040]], true, 5), { base: '#9a7040', sh: '#6e4c28', sw: 10, L: LIGHT, line: P.ink, lw: 2.4, seed: 4 }); for (let i = 0; i < 6; i++) ink(g, [[1430 + i * 50, 985 + (i % 2) * 14], [1470 + i * 50, 980 + (i % 2) * 14]], 3, { col: css('#7a5a34'), a: 0.6, t0: 0.3, t1: 0.3, min: 0.3, seed: i });
  layer(g, 1 - gone, g => who(g, 'karna', 1370 + push2, 990, 1.0, { look: [0.6, 0.7], lean: 0.24, smile: -0.3, worry: 0.8, brow: -0.3, blink: false, reachL: [1490, 870], reachR: [1500, 930], bendL: 1, bendR: -1, stride: -0.7 }));
  if (fly > 0 && fly < 1) streak(g, C.A.bow, [lerp(C.A.bow[0], 1380, fly), lerp(C.A.bow[1], 700, fly)], 8, '#fff6d8');
  layer(g, gone, g => { bow(g, 1300, 1000, 0.9, -1.5); crownP(g, 1200, 1002, 0.9, 0.3); });
  tag(g, t, at('wheel', 1, 0.3), 1700, 1090, 'धँसा हुआ पहिया', null, { until: tr - 0.3, size: 32 });
  g.restore(); tint(g, '#fff6e0', 0.7 * seg(t, tr + 0.14, tr + 0.26) * (1 - seg(t, tr + 0.26, tr + 0.9))); tint(g, '#2a1a3a', 0.3 * gone);
}, DISS);

// ---------- Shalya Parva: the lake; the duel of maces ----------
shot('gadaA', CUE.gada, CUE['gada-s2'] - 0.4, () => ({ back: P_lake() }), (g, local, t, S) => {
  const tt = on2(t), D = CUE['gada-s2'] - 0.4 - CUE.gada, tu = at('gada', 1, 0.62), up = E.out2(seg(tt, tu, tu + 1.6));
  g.save(); push(g, local, D, [960, 560, 1.0], [1080, 580, 1.14]); plateDraw(g, S.back);
  krishna(g, 110, 965, 0.96, { look: [0.9, 0], blink: blinkAt(tt, 1) }); who(g, 'yudhi', 280, 965, 0.94, { look: [0.9, 0], smile: 0, blink: blinkAt(tt, 2), armR: up > 0 ? [0.1, -0.2] : undefined });
  const Bm = who(g, 'bhima', 460, 968, 1.0, { look: [0.9, 0], smile: -0.2, brow: -0.6, blink: blinkAt(tt, 3), armR: [1.0, 0.3] }); gada(g, Bm.R[0], Bm.R[1] + 40, 0.72, 0.3);
  const wy = 930, dx = 1330; g.save(); g.beginPath(); g.rect(dx - 400, 0, 800, wy); g.clip(); who(g, 'duryodhana', dx, lerp(wy + 470, wy + 190, up), 1.04, { flip: true, look: [0.8, 0], smile: -0.5, brow: -0.7, blink: blinkAt(tt, 5) }); g.restore();
  for (let i = 0; i < 3; i++) { const ph = (t * 0.5 + i / 3) % 1; inkLoop(g, ring(dx, wy, 80 + ph * 220, (80 + ph * 220) * 0.16, 30), 3, { col: css('#eef6f6'), a: 0.7 * (1 - ph) * (0.3 + 0.7 * up), seed: i }); }
  tag(g, t, tu + 1.2, dx, wy - 330, 'दुर्योधन', 'सरोवर में छिपा हुआ');
  g.restore();
}, DIP);
shot('gadaB', CUE['gada-s2'] - 0.4, CUE.grief, () => ({ back: P_lake() }), (g, local, t, S) => {
  const tt = on2(t), D = CUE.grief - CUE['gada-s2'] + 0.4, tfall = at('gada', 2, 0.5), fell = E.io2(seg(tt, tfall, tfall + 0.6)), beat = 0.9, ph = ((tt - CUE['gada-s2'] + 0.4) / beat) % 1, sw = tt < tfall ? kf(ph, [[0, 0], [0.45, -0.3, E.in2], [0.6, 1, E.out3], [1, 0]]) : 0, hit = tt < tfall + 0.1 && ph > 0.58 && ph < 0.8;
  g.save(); push(g, local, D, [960, 640, 1.06], [960, 650, 1.14]); plateDraw(g, S.back);
  const gy = 1070, Bm = who(g, 'bhima', 730, gy, 1.08, { look: [0.9, 0], smile: -0.2, brow: -0.7, blink: false, lean: 0.08 * sw, stride: 0.5, armR: [lerp(-1.3, -0.5, sw) + 0.9 * fell, lerp(-1.6, -0.6, sw) + 1.2 * fell] }); gada(g, Bm.R[0], Bm.R[1], 0.8, lerp(0.1, 0.95, sw) * (1 - fell) + 0.2 * fell);
  if (fell < 0.5) { const Du = who(g, 'duryodhana', 1190, gy, 1.08, { flip: true, look: [0.9, 0], smile: -0.4, brow: -0.8, blink: false, lean: -0.08 * sw, stride: 0.5, armR: [lerp(-1.3, -0.5, sw), lerp(-1.6, -0.6, sw)] }); gada(g, Du.R[0], Du.R[1], 0.8, -lerp(0.1, 0.95, sw)); }
  else { who(g, 'duryodhana', 1230, sitY(gy, 1.08), 1.08, bowed(1, { sit: 'floor', flip: true, blink: true, armR: [1.2, 1.0], armL: [2.0, 2.2] })); gada(g, 1010, gy + 14, 0.8, -1.45); }
  if (hit) { glow(g, 960, 640, 260, '#fff6d8', 0.9 * (1 - seg(ph, 0.58, 0.8))); for (let i = 0; i < 8; i++) streak(g, [960, 640], pol([960, 640], i * TAU / 8 + 0.3, 60 + 240 * seg(ph, 0.58, 0.8)), 5, '#fff2b0', 1 - seg(ph, 0.58, 0.8)); }
  g.restore();
});

// ---------- Stri and Shanti Parvas: the lamps on the field; the mothers; Bhishma's teaching; the crowning ----------
shot('griefA', CUE.grief, CUE['grief-s2'] - 0.4, () => ({ back: P_dusk() }), (g, local, t, S) => {
  const tt = on2(t), D = CUE['grief-s2'] - 0.4 - CUE.grief;
  g.save(); push(g, local, D, [1100, 590, 1.12], [900, 580, 1.04]); plateDraw(g, S.back);
  g.save(); g.beginPath(); g.rect(1300, 0, 700, 1000); g.clip(); wheel(g, 1560, 1000, 130, 0.5, true); g.restore(); pennant(g, 1200, 990, 300, t * 0.2, '#5a3a7a', '#3e2858', 0.85); pennant(g, 1010, 1000, 260, t * 0.2, '#f08a2a', '#b05f1a', -0.8); bow(g, 1330, 1010, 0.9, -1.5);
  [['krishnaK', 150, 0.6], ['yudhi', 290, 1], ['bhima', 420, 1], ['arjuna', 550, 1], ['nakula', 670, 1], ['sahadeva', 780, 1]].forEach(([w, x, k], i) => who(g, w, x, 968, w === 'bhima' ? 0.8 : 0.74, bowed(k, { blink: k >= 1 || blinkAt(tt, i), smile: 0 })));
  for (const [x, y, s] of [[960, 1010, 0.34], [1120, 1040, 0.4], [860, 1050, 0.4], [1420, 1050, 0.36]]) diya(g, x, y, s, t, 0.15);
  g.restore();
}, DIP);
shot('griefB', CUE['grief-s2'] - 0.4, CUE.rajdharma, () => ({ back: P_dusk() }), (g, local, t, S) => {
  const tt = on2(t), D = CUE.rajdharma - CUE['grief-s2'] + 0.4, ty = at('grief', 2, 0.72), sink = E.io2(seg(tt, ty, ty + 0.8));
  g.save(); push(g, local, D, [900, 590, 1.14], [1040, 580, 1.2]); plateDraw(g, S.back);
  const Ga = who(g, 'gandhari', 560, 975, 1.0, bowed(1, { armR: [1.2, 0.2] })); const Ku = who(g, 'kunti', 800, 975, 0.97, bowed(1, { blink: true, reachR: [822, 560], bendR: -1 })); who(g, 'draupadi', 1010, 975, 0.97, bowed(0.8, { col: NOHAT, blink: true }));
  const yy = sitY(985, 1.0); who(g, 'yudhi', 1400, yy, 1.0, bowed(sink, Object.assign({ sit: 'floor', col: NOHAT, flip: true, blink: sink > 0.5 || blinkAt(tt, 1) }, sink > 0.6 ? { reachR: [1390, yy - 392], bendR: 1 } : {})));
  diya(g, 1160, 1010, 0.45, t, 0.15);
  tag(g, t, at('grief', 2, 0.04), Ga.top[0], Ga.top[1] - 14, 'गांधारी', null, { until: ty }); tag(g, t, at('grief', 2, 0.42), Ku.top[0], Ku.top[1] - 14, 'कुंती', null, { until: ty + 1 });
  g.restore();
});
shot('rajdharma', CUE.rajdharma, CUE.crown, () => ({ back: P_sunset() }), (g, local, t, S) => {
  const tt = on2(t), D = CUE.crown - CUE.rajdharma;
  g.save(); push(g, local, D, [940, 600, 1.16], [980, 590, 1.24]); plateDraw(g, S.back);
  krishna(g, 400, 962, 1.0, { look: [0.8, 0.3], blink: blinkAt(tt, 1) });
  bhishmaBed(g, tt, { blink: blinkAt(tt, 4), armR: [0.5, -0.5 + 0.08 * Math.sin(tt * 2.4)], mouth: 0.3 * (0.5 + 0.5 * Math.sin(tt * 8)) });
  const ay = sitY(968, 0.98); who(g, 'yudhi', 640, ay, 0.98, Object.assign({ sit: 'floor', look: [0.8, 0.1], smile: 0.2, blink: blinkAt(tt, 2) }, fold(640, ay + 30, 0.98)));
  tag(g, t, at('rajdharma', 1, 0.6), 1060, 700, 'राजधर्म', 'राजा का कर्तव्य');
  g.restore(); motes(g, t, 20, 7, [0, 300, 1920, 600], '#ffd8a0', 0.3);
}, DISS);
shot('crown', CUE.crown, CUE.journey, () => ({ back: P_hall() }), (g, local, t, S) => {
  const tt = on2(t), D = CUE.journey - CUE.crown, tc = at('crown', 1, 0.44), v = E.io2(seg(tt, tc, tc + 0.9)), sy = seatY(870, 1), top = sy - 438, cy = lerp(top - 110, top + 18, v);
  g.save(); push(g, local, D, [960, 560, 1.0], [960, 530, 1.14]); plateDraw(g, S.back); throne(g, 960, 870, 1.0);
  who(g, 'nakula', 250, 930, 0.92, { look: [0.8, 0], smile: 0.6, blink: blinkAt(tt, 4) }); who(g, 'bhima', 430, 930, 1.0, { look: [0.8, 0], smile: 0.6, blink: blinkAt(tt, 3) });
  who(g, 'draupadi', 690, 930, 0.95, { look: [0.6, 0], smile: 0.6, blink: blinkAt(tt, 5) });
  who(g, 'sahadeva', 1670, 930, 0.92, { flip: true, look: [0.8, 0], smile: 0.6, blink: blinkAt(tt, 6) }); who(g, 'arjuna', 1480, 930, 0.98, { flip: true, look: [0.8, 0], smile: 0.6, blink: blinkAt(tt, 2) });
  const Yu = who(g, 'yudhi', 960, sy, 1.0, { sit: 'chair', col: { hat: v >= 1 ? 'mukut' : null }, look: [0, 0], smile: 0.3 + 0.3 * v, blink: blinkAt(tt, 1), armR: [1.0, 0.5], armL: [2.1, 2.6] });
  krishna(g, 1200, 930, 1.02, { flip: true, look: [0.8, -0.2], blink: blinkAt(tt, 7), reachR: v < 1 ? [1010, cy - 30] : undefined, bendR: 1 });
  if (v < 1) crownP(g, 960, cy, 1.0);
  tag(g, t, tc + 1.3, 960, top - 100, 'धर्मराज युधिष्ठिर', 'हस्तिनापुर के राजा');
  g.restore(); petals(g, t, 30, 11, ['#e8527a', '#f6d24a', '#f08a2a'], 0.85 * seg(t, tc + 0.8, tc + 1.6));
}, DIP);

// ---------- Mahaprasthanika and Svargarohana Parvas: the walk into the Himalaya; the dog at the gate of heaven ----------
const CLIMB = ['yudhiV', 'bhimaV', 'arjunaV', 'nakulaV', 'sahadevaV', 'draupadiV'];
shot('journeyA', CUE.journey, CUE['journey-s2'] - 0.4, () => ({ back: P_snow() }), (g, local, t, S) => {
  const tt = on2(t), D = CUE['journey-s2'] - 0.4 - CUE.journey, u = clamp(local / D), lead = lerp(860, 1380, u), td = at('journey', 1, 0.8);
  g.save(); push(g, local, D, [900, 610, 1.08], [1040, 620, 1.14]); plateDraw(g, S.back);
  dog(g, lerp(-200, lead - 6 * 138 - 20, E.out2(seg(tt, td - 2.5, td))), 985, 0.6, tt, { walk: 1 });
  for (let i = 5; i >= 0; i--) who(g, CLIMB[i], lead - i * 138, 985 - (i % 2) * 6, CLIMB[i] === 'bhimaV' ? 0.8 : 0.74, Object.assign({ look: [0.8, -0.1], smile: 0.2, blink: blinkAt(tt, i) }, walk(tt + i * 0.37, 1.6)));
  g.restore(); snow(g, t, 60, 5, 0.7);
}, DIP);
const FALLS = [[5, 0.06], [4, 0.2], [3, 0.33], [2, 0.46], [1, 0.6]];   // Draupadi first, then Sahadeva, Nakula, Arjuna and Bhima, as the tradition tells it
shot('journeyB', CUE['journey-s2'] - 0.4, CUE.heaven, () => ({ back: P_snow() }), (g, local, t, S) => {
  const tt = on2(t), D = CUE.heaven - CUE['journey-s2'] + 0.4, u = clamp(local / D), lead = 1300;
  g.save(); push(g, local, D, [1100, 610, 1.12], [1180, 630, 1.2]); plateDraw(g, S.back); tint(g, '#c8d8f0', 0.18);
  for (let i = 5; i >= 0; i--) { const f = FALLS.find(x => x[0] === i), tf = f ? at('journey', 2, f[1]) : 1e9, k = seg(tt, tf, tf + 1.6); if (k >= 1) continue;
    layer(g, 1 - E.in2(k), g => who(g, CLIMB[i], lead - i * 138 - 260 * k, 985 - (i % 2) * 6 + 14 * k, CLIMB[i] === 'bhimaV' ? 0.8 : 0.74, Object.assign({ look: [0.8, 0.5 * k], smile: 0.2 - 0.3 * k, blink: k > 0 || blinkAt(tt, i), lean: -0.16 * k }, k > 0 ? {} : walk(tt + i * 0.37, 1.6)))); }
  const gone = FALLS.filter(f => tt > at('journey', 2, f[1]) + 0.8).length; dog(g, lead - 6 * 138 - 20 + (6 * 138 - 150) * E.io2(seg(tt, at('journey', 2, 0.5), at('journey', 2, 0.95))), 985, 0.6, tt, { walk: 1 });
  g.restore(); snow(g, t, 150, 5, 0.85); tint(g, '#e8f0fa', 0.1 + 0.1 * u);
});
function indraCar(g, t, tt, o = {}) { const x = 1420, y = 730 + 8 * Math.sin(t * 0.8); glow(g, x, y - 150, 620, '#fff2c8', 0.75);
  for (const [dx, dy, r] of [[-250, 10, 110], [-90, 40, 140], [90, 40, 150], [260, 10, 120], [0, -10, 130]]) { fillPts(g, ring(x + dx, y + dy, r, r * 0.5, 22), css('#fff6e8', 0.95)); }
  let I; chariot(g, x, y, 0.7, t, 0.3, (px, fy) => { I = who(g, 'indra', px, fy + 6, 0.76, Object.assign({ flip: true, look: [0.8, 0.5], smile: 0.4, blink: blinkAt(tt, 6) }, o)); }, { flip: true, col: GOLD, sh: GOLDSH, canopy: '#f6f1e2' });
  for (const [dx, dy, r] of [[-170, 30, 120], [30, 50, 150], [220, 30, 120]]) fillPts(g, ring(x + dx, y + dy, r, r * 0.42, 22), css('#ffffff', 0.95)); return I; }
shot('heavenA', CUE.heaven, CUE['heaven-s2'] - 0.4, () => ({ back: P_summit() }), (g, local, t, S) => {
  const tt = on2(t), D = CUE['heaven-s2'] - 0.4 - CUE.heaven, ti = at('heaven', 1, 0.2), ty = at('heaven', 1, 0.56), say = seg(tt, ty, ty + 0.4), no = say * (1 - seg(tt, ty + 1.8, ty + 2.2));
  g.save(); push(g, local, D, [960, 560, 1.0], [900, 570, 1.1]); plateDraw(g, S.back);
  const I = indraCar(g, t, tt, { armR: tt > ti && tt < ty ? [0.4, 0.9] : undefined });
  const Dg = dog(g, 760, 992, 0.72, tt, { sit: true, lookUp: true, wag: 0.3 + 0.5 * say });
  const Yu = who(g, 'yudhiV', 540, 992, 1.02, { look: [0.8, say ? 0.1 : -0.5], tilt: 0.08 * Math.sin(tt * 4.5) * no, smile: 0.2, blink: blinkAt(tt, 1), reachR: say > 0 ? [Dg[0] - 10, Dg[1] + 14] : undefined, bendR: -1 });
  tag(g, t, ti - 0.6, I.top[0], I.top[1] - 16, 'इंद्र', 'देवताओं के राजा', { until: ty });
  g.restore(); banner(g, t, ty + 0.3, CUE['heaven-s2'] - 0.5, '"जो मेरी शरण में आया है, उसे नहीं छोड़ूँगा"', null, { x: 700, y: 150, size: 38 });
}, DISS);
shot('heavenB', CUE['heaven-s2'] - 0.4, CUE.closing, () => ({ back: P_summit(), rays: rayFan(700, 22, 6) }), (g, local, t, S) => {
  const tt = on2(t), D = CUE.closing - CUE['heaven-s2'] + 0.4, tx = at('heaven', 2, 0.2), sh = E.io2(seg(t, tx - 1.2, tx)), ch = E.io2(seg(t, tx, tx + 1.2));
  g.save(); push(g, local, D, [900, 570, 1.1], [860, 560, 1.2]); plateDraw(g, S.back);
  indraCar(g, t, tt, { smile: 0.7 });
  if (sh > 0) { g.save(); g.globalCompositeOperation = 'screen'; g.globalAlpha = 0.55 * sh; g.translate(790, 640); g.rotate(t * 0.05); g.drawImage(S.rays, -700, -700); g.restore(); }
  layer(g, 1 - ch, g => dog(g, 760, 992, 0.72, tt, { sit: true, lookUp: true, shine: sh }));
  let Dh; if (ch > 0) { glow(g, 790, 700, 520, '#fff2c0', 0.8 * ch); Dh = layer(g, ch, g => who(g, 'dharma', 790, 992, 1.06, { flip: true, look: [0.8, 0.1], smile: 0.7, blink: blinkAt(tt, 3), armR: [0.5, -0.9] })); }
  const yy = ch > 0.5 ? sitY(992, 1.02) : 992; who(g, 'yudhiV', 540, yy, 1.02, Object.assign({ look: [0.8, ch > 0.5 ? -0.7 : 0.3], smile: 0.3 + 0.4 * ch, brow: 0.5 * sh * (1 - ch), blink: blinkAt(tt, 1) }, ch > 0.5 ? Object.assign({ sit: 'floor' }, fold(540, yy + 30, 1.02)) : {}));
  if (Dh) tag(g, t, tx + 1.3, Dh.top[0] + 10, Dh.top[1] - 16, 'धर्मराज', 'धर्म के देवता, युधिष्ठिर के पिता');
  g.restore(); banner(g, t, at('heaven', 2, 0.74), CUE.closing - 0.4, 'अंतिम परीक्षा', null, { x: 560, y: 170 });
});
// ---------- the close: Vyasa's bank again, and the end card ----------
shot('closing', CUE.closing, DUR, () => ({ back: P_bank() }), (g, local, t, S) => {
  const tt = on2(t);
  g.save(); push(g, local, DUR - CUE.closing, [760, 660, 1.4], [960, 540, 1.0]); plateDraw(g, S.back);
  vyasaAt(g, tt, 520, 990, 0.82);
  for (let i = 0; i < 5; i++) bird(g, 1100 + i * 70 + (t - CUE.closing) * 22, 320 + 30 * Math.sin(i * 2.1), 22, Math.sin(t * 7 + i), css('#3a2a3a', 0.8));
  g.restore(); motes(g, t, 24, 5, [0, 300, 1920, 600], '#fff2d4', 0.3);
}, { in: { type: 'dip', dur: 1.2, color: '#fff6e0' } });
