// ================= scenes 21 to 30 (Yuddha Kand, the return, Uttar Kand, the closing thought) =================
// ---------- 21. The bridge to Lanka. ----------
shot('bridge', CUE.bridge, CUE.lanka, () => ({ back: P_shore() }), (g, local, t, S) => {
  const tt = on2(t), D = CUE.lanka - CUE.bridge, u = local / D, L1 = LN('bridge', 1), k = seg(t, CUE.bridge + 1.2, L1.t + L1.d + 0.6), N = 30, A = [470, 905], Bp = [1640, 668];
  g.save(); cam(g, lerp(940, 1000, E.io2(u)), 545, lerp(1.04, 1.0, u)); plateDraw(g, S.back); seaLines(g, t);
  const pos = uu => [lerp(A[0], Bp[0], uu), lerp(A[1], Bp[1], Math.pow(uu, 0.8))], sz = uu => lerp(1, 0.2, Math.pow(uu, 0.7));
  for (let i = N - 1; i >= 0; i--) { const uu = i / N; if (uu > k) continue; const p = pos(uu), r = RNG(i + 40), R = 50 * sz(uu); for (const dx of [-0.9, 0, 0.9]) boulder(g, p[0] + dx * R + (r() - 0.5) * R * 0.4, p[1] + (r() - 0.5) * R * 0.3, R * (0.7 + 0.3 * r()), r, ['#b8b0a0', '#a8a090', '#c8c0b0', '#9a9488']); }
  [0.3, 0.55, 0.78, 0.97].forEach((fr, j) => { const uu = clamp(k * fr + 0.02 * Math.sin(tt * 2 + j), 0, 1), p = pos(uu), s = 0.6 * sz(uu) + 0.08, w = walk(tt + j, 2.6);
    const V = who(g, j % 2 ? 'vanara' : 'nala', p[0], p[1] - 30 * sz(uu), s, Object.assign({ look: [0.8, 0], smile: 0.6, tail: Math.sin(tt * 3 + j), armR: [-1.2, -1.6], armL: [4.3, 4.7] }, w, j % 2 ? {} : { col: WHO.vanara }));
    boulder(g, V.head[0], V.head[1] - 150 * s, 62 * s, RNG(j + 3), ['#b8b0a0', '#a8a090', '#c8c0b0']); });
  const Lk = who(g, 'lakshmanaV', 110, 985, 0.84, { look: [0.8, -0.2], smile: 0.5, blink: blinkAt(tt, 3), armL: [2.2, 1.0] }); bow(g, Lk.L[0] - 8, Lk.L[1] - 30, 0.82, 0.1);
  const Rm = who(g, 'ramaV', 270, 985, 0.9, { look: [0.8, -0.2], smile: 0.6, blink: blinkAt(tt, 1), armL: [2.2, 1.0] }); bow(g, Rm.L[0] - 8, Rm.L[1] - 30, 0.88, 0.1);
  const Nl = who(g, 'nala', 700, 990, 0.86, { look: [0.8, -0.3], smile: 0.6, armR: [-0.3, -0.5], tail: Math.sin(tt * 2), blink: blinkAt(tt, 7) });
  const Ni = who(g, 'nila', 930, 990, 0.86, { flip: true, look: [0.3, -0.3], smile: 0.6, armL: [3.4, 3.8], tail: Math.sin(tt * 2 + 1), blink: blinkAt(tt, 8) });
  topTag(g, t, at('bridge', 1, 0.02), Nl, 'नल', 'पुल के शिल्पी'); topTag(g, t, at('bridge', 1, 0.12), Ni, 'नील', 'वानर सेनापति');
  g.restore(); heading(g, t, at('bridge', 1, 0.55), CUE.lanka - 0.2, 'रामसेतु', 'समुद्र पर बना पुल');
}, DISS);

// ---------- 22. The court of Lanka; then Vibhishana comes over to Rama. ----------
const cutL = () => CUE['lanka-s3'] - 0.3;
shot('lanka', CUE.lanka, cutL(), () => ({ back: P_lanka() }), (g, local, t, S) => {
  const tt = on2(t), u = local / (cutL() - CUE.lanka), L1 = LN('lanka', 1), L2 = LN('lanka', 2), a1 = at('lanka', 1, 0.52), a2 = at('lanka', 1, 0.8), m1 = at('lanka', 2, 0.06), m2 = at('lanka', 2, 0.3), plead = tt > at('lanka', 2, 0.36) && tt < at('lanka', 2, 0.66), no = seg(tt, at('lanka', 2, 0.72), at('lanka', 2, 0.82));
  g.save(); cam(g, 960, lerp(560, 540, E.io2(u)), lerp(1.05, 1.0, E.io2(u))); plateDraw(g, S.back); glow(g, 960, 520, 520, '#ffd98a', 0.2); throne(g, 960, 870, 1.0, 1.1, '#1f6458', '#123f38');
  const Kb = who(g, 'kumbhakarna', 330, 950, 1.22, { look: [0.6, 0.3], smile: 0.1, blink: ((tt + 1) % 2.4) < 1.5, tilt: 0.08 + 0.05 * Math.sin(tt * 1.2), bob: hop(tt, a1), mouth: ((tt + 1) % 2.4) < 1.2 ? 0.5 * Math.sin(Math.PI * (((tt + 1) % 2.4) / 1.2)) : 0 });
  const Mg = who(g, 'meghnad', 1590, 950, 0.95, { flip: true, look: [0.8, 0], smile: 0.1, brow: -0.4, bob: hop(tt, a2), blink: blinkAt(tt, 9), armL: [2.2, 1.0] }); bow(g, Mg.L[0] + 8, Mg.L[1] - 30, 0.9, Math.PI - 0.1);
  const Rv = who(g, 'ravana', 960, seatY(870, 1.05), 1.05, { sit: 'chair', look: [no > 0 ? 0.9 : 0, no > 0 ? -0.4 : 0], tilt: -0.08 * no, smile: -0.3 - 0.4 * no, brow: -0.5 - 0.4 * no, blink: blinkAt(tt, 11), armR: no > 0 ? [-0.2, -0.9] : [1.0, 0.5], armL: [2.1, 2.6] });
  if (tt > L2.t - 0.6) { const e = E.out3(seg(tt, L2.t - 0.6, L2.t + 0.5));
    const Md = who(g, 'mandodari', lerp(100, 650, e), 945, 0.9, Object.assign({ look: [0.8, -0.4], smile: -0.3, worry: 1, blink: blinkAt(tt, 13), mouth: speak(tt, plead) }, e < 1 ? {} : fold(650, 945, 0.9, 20)));
    const Vb = who(g, 'vibhishana', lerp(1900, 1270, e), 945, 0.92, Object.assign({ flip: true, look: [0.8, -0.4], smile: -0.2, worry: 1, blink: blinkAt(tt, 14), mouth: speak(tt, plead) }, e < 1 ? walk(tt) : fold(1270, 945, 0.92, -20)));
    topTag(g, t, m1, Md, 'मंदोदरी', 'रावण की पत्नी'); topTag(g, t, m2, Vb, 'विभीषण', 'रावण के छोटे भाई'); }
  tag(g, t, at('lanka', 1, 0.1), 960, 322, 'रावण', 'लंका का राजा, दस सिरों वाला');
  topTag(g, t, a1, Kb, 'कुंभकर्ण', 'रावण का भाई'); topTag(g, t, a2, Mg, 'मेघनाद (इंद्रजीत)', 'रावण का पुत्र');
  g.restore(); heading(g, t, CUE.lanka + 0.5, cutL() - 0.3, 'लंका का राजपरिवार');
}, DISS);
shot('refuge', cutL(), CUE.war, () => ({ back: P_shore() }), (g, local, t, S) => {
  const tt = on2(t), u = local / (CUE.war - cutL()), e = E.out3(seg(tt, cutL(), cutL() + 1.6)), bless = seg(tt, at('lanka', 3, 0.6), at('lanka', 3, 0.8));
  g.save(); cam(g, 940, lerp(580, 560, u), lerp(1.12, 1.06, u)); plateDraw(g, S.back); seaLines(g, t);
  who(g, 'hanuman', 330, 985, 0.9, { look: [0.8, 0], smile: 0.7, tail: Math.sin(tt * 2), blink: blinkAt(tt, 5) }); gada(g, 250, 980, 0.6, -0.12);
  const Lk = who(g, 'lakshmanaV', 540, 985, 0.88, { look: [0.8, 0], smile: 0.4, blink: blinkAt(tt, 3), armL: [2.2, 1.0] }); bow(g, Lk.L[0] - 8, Lk.L[1] - 30, 0.85, 0.1);
  const Rm = who(g, 'ramaV', 760, 985, 0.94, { look: [0.8, 0], smile: 0.7, blink: blinkAt(tt, 1), armR: bless > 0 ? [lerp(1.4, -0.3, bless), lerp(1.5, -1.3, bless)] : undefined });
  const vx = lerp(1700, 1130, e), Vb = who(g, 'vibhishana', vx, 985, 0.92, Object.assign({ flip: true, lean: -0.14 * (e >= 1 ? 1 : 0), look: [0.8, -0.3], smile: 0.3 + 0.4 * bless, blink: blinkAt(tt, 14) }, e < 1 ? walk(tt) : fold(vx, 985, 0.92, -44)));
  topTag(g, t, at('lanka', 3, 0.1), Vb, 'विभीषण', 'धर्म के साथी'); topTag(g, t, at('lanka', 3, 0.5), Rm, 'राम');
  g.restore();
}, DISS8);

// ---------- 23. The war. Kumbhakarna rises and falls; Meghnad's weapon strikes Lakshmana. ----------
function battle(g, t, tt, o = {}) {
  host(g, t, 1180, 2100, 842, 1.0, 'rakshasa', '#3a2434', 5); host(g, t, -60, 760, 842, 1.0, 'vanara', '#4a3426', 6);
  for (const x of [80, 420]) pennant(g, x, 850, 250, tt, '#f08a2a', '#b85f1a'); for (const x of [1500, 1860]) pennant(g, x, 850, 250, tt, '#7a1e2a', '#541420', o.fall || 0);
  arrowsSky(g, t, 9, 3, 1, '#fff2b0', o.arrows ?? 0.8); arrowsSky(g, t, 7, 9, -1, '#e0c8d8', (o.arrows ?? 0.8) * 0.8);
  host(g, t, 1240, 2100, 880, 1.25, 'rakshasa', '#2e1c2a', 7); host(g, t, -60, 700, 880, 1.25, 'vanara', '#3c2a1e', 8);
}
shot('war', CUE.war, CUE.sanjeevani, () => ({ back: P_field() }), (g, local, t, S) => {
  const tt = on2(t), D = CUE.sanjeevani - CUE.war, u = local / D, L1 = LN('war', 1), L2 = LN('war', 2), up = E.io2(seg(tt, at('war', 1, 0.3), at('war', 1, 0.55))), hit = at('war', 1, 0.8), down = E.in2(seg(tt, hit, L1.t + L1.d + 0.6)), ms = at('war', 2, 0.3), fly = seg(t, ms, ms + 0.35), drop = E.io2(seg(tt, ms + 0.35, ms + 1.3));
  g.save(); cam(g, lerp(920, 1000, E.io2(u)), 550, 1.04); plateDraw(g, S.back);
  if (up > 0 && down < 1) { const ky = 1560 - 560 * up + 700 * down, Kb = who(g, 'kumbhakarna', 1560, ky, 2.3, { col: faded('kumbhakarna', 0.7, '#3a2434'), flip: true, lean: 0.25 * down, look: [0.8, 0.3], smile: -0.4, brow: -0.6, blink: down > 0.3, armR: [-0.6 - 0.2 * Math.sin(tt * 2), -1.2], armL: [3.8, 4.4] });
    topTag(g, t, at('war', 1, 0.42), Kb, 'कुंभकर्ण', null, { until: hit + 0.6 });
    for (let i = 0; i < 4; i++) { const f = seg(t, hit - 0.5 + i * 0.12, hit - 0.2 + i * 0.12); if (f > 0 && f < 1) streak(g, [lerp(500, 1480, f) - 220, 640 - 40 * i], [lerp(500, 1480, f), 560 - 30 * i], 6, '#fff2b0'); } }
  battle(g, t, tt, { fall: down });
  const Rm = who(g, 'ramaV', 330, 985, 0.9, { look: [0.9, -0.3], smile: 0.2, brow: 0.3, blink: blinkAt(tt, 1), armL: [0.0, -0.1], armR: [0.4, 2.8] }); bow(g, Rm.L[0] + 4, Rm.L[1], 0.88, -0.15, 0.4 + 0.4 * Math.sin(tt * 3));
  if (tt > L2.t - 0.8) { const e = E.out3(seg(tt, L2.t - 0.8, L2.t + 0.3));
    chariot(g, lerp(2300, 1560, e), 990, 0.74, tt, -tt * 4 * (1 - e), (fx, fy) => { const Mg = who(g, 'meghnad', fx, fy, 0.78, { flip: true, look: [0.9, 0], smile: -0.2, brow: -0.6, armL: [3.1, 3.2], blink: blinkAt(tt, 9) }); bow(g, Mg.L[0] - 4, Mg.L[1], 0.8, Math.PI, fly > 0 ? 0 : 0.8); topTag(g, t, L2.t, Mg, 'मेघनाद', null, { until: ms + 1.5 }); }, { col: '#33363e', sh: '#22242a', flag: '#7a1e2a', flip: true }); }
  const Lk = who(g, 'lakshmanaV', 700, 985 - 30 * drop, 0.9, { lean: -1.5 * drop, look: [0.9, 0], smile: 0.2 - 0.5 * drop, brow: 0.4, blink: drop > 0.3 || blinkAt(tt, 3), armL: drop > 0 ? undefined : [0.0, -0.1], armR: drop > 0 ? undefined : [0.4, 2.8] });
  if (drop <= 0) bow(g, Lk.L[0] + 4, Lk.L[1], 0.86, -0.1, 0.5); else bow(g, 760, 985 - 20 * (1 - drop), 0.86, 1.4 * drop + 0.1);
  if (fly > 0 && fly < 1) { const p = [lerp(1380, 740, fly), lerp(700, 760, fly)]; glow(g, p[0], p[1], 150, '#d8b0ff', 0.9); ink(g, [[p[0] + 260, p[1] - 30 + 16 * Math.sin(fly * 30)], [p[0] + 130, p[1] - 12 - 16 * Math.sin(fly * 30)], p], 9, { col: css('#f0e0ff'), t0: 0.8, t1: 0.05, min: 0.1 }); }
  if (drop > 0) topTag(g, t, ms + 0.5, { top: [560, 880] }, 'लक्ष्मण');
  g.restore();
  const fl = seg(t, ms + 0.33, ms + 0.4) * (1 - seg(t, ms + 0.4, ms + 0.9)); if (fl > 0) { g.fillStyle = css('#e8d8ff', 0.5 * fl); g.fillRect(0, 0, W, H); }
}, DISS);

// ---------- 24. The Sanjeevani: the physician's word, Hanuman and the mountain, Lakshmana rises. ----------
const cutS1 = () => CUE['sanjeevani-s2'] - 0.3, cutS2 = () => CUE['sanjeevani-s3'] - 0.3;
function camp(g, t, tt, o) {   // Lakshmana lying with his head by Rama; up 0..1 raises him
  const up = o.up || 0;
  who(g, 'ramaV', 600, up > 0.6 ? 985 : sitY(985, 0.92), 0.92, Object.assign({ sit: up > 0.6 ? undefined : 'floor', look: [0.8, 0.5 * (1 - up)], tilt: 0.1 * (1 - up), smile: lerp(-0.6, 0.9, up), worry: 1 - up, blink: blinkAt(tt, 1) }, up > 0.6 ? { reachR: [800, 700] } : { reachR: [760, 900] }));
  const Lk = who(g, 'lakshmanaV', lerp(1090, 900, up), 985 - 30 * (1 - up), 0.9, { lean: -1.5 * (1 - up), look: [0.6, 0], smile: 0.2 + 0.6 * up, blink: up < 0.5, armL: up >= 1 && o.cheer ? [3.6, 4.3] : undefined });
  if (up >= 1 && o.cheer) bow(g, Lk.L[0], Lk.L[1] - 20, 0.86, 0.1);
  return Lk;
}
shot('vaidya', CUE.sanjeevani, cutS1(), () => ({ back: P_field() }), (g, local, t, S) => {
  const tt = on2(t), u = local / (cutS1() - CUE.sanjeevani), L1 = LN('sanjeevani', 1), go = seg(tt, L1.t + L1.d - 0.3, cutS1());
  g.save(); cam(g, lerp(1000, 960, u), 590, lerp(1.14, 1.08, u)); plateDraw(g, S.back); tint(g, '#141a40', 0.5);
  camp(g, t, tt, {});
  const Su = who(g, 'sushena', 1300, 985, 0.9, { flip: true, look: [0.8, 0.3], smile: 0.0, tail: 0, armR: [-0.9, -1.3], mouth: speak(tt, tt > L1.t + 1 && tt < L1.t + L1.d), blink: blinkAt(tt, 15) });
  const Hn = who(g, 'hanuman', 1560, 985 - 60 * E.in2(go), 0.92, Object.assign({ flip: go <= 0, look: [0.8, go > 0 ? -0.6 : 0], smile: 0.2 + 0.4 * go, brow: 0.5, tail: Math.sin(tt * 2), blink: blinkAt(tt, 5) }, go > 0 ? { armR: [-1.0, -1.5] } : fold(1560, 985, 0.92, -20)));
  slab(g, 250, 940, 280, 990, '#b8683a', '#7f4424', { seed: 3 }); fire(g, 265, 940, 0.5, t, 4);
  topTag(g, t, at('sanjeevani', 1, 0.05), Su, 'सुषेण', 'वैद्य');
  g.restore();
}, DISS);
shot('mountain', cutS1(), cutS2(), () => ({ back: P_skyN() }), (g, local, t, S) => {
  const tt = on2(t), L2 = LN('sanjeevani', 2), D = cutS2() - cutS1(), u = local / D, back = at('sanjeevani', 2, 0.55), k1 = E.io2(seg(t, cutS1(), back)), k2 = E.io2(seg(t, back, cutS2() + 0.3));
  g.save(); cam(g, 960, 540, 1.0); plateDraw(g, S.back);
  if (t < back) { mountain(g, 1560, 1100, 1.9, t); const Hn = flyingHanuman(g, lerp(-100, 1020, k1), lerp(700, 560, k1), 0.9, tt); if (k1 > 0.8) topTag(g, t, back - 1.4, { top: [1500, 640] }, 'संजीवनी', 'हिमालय की बूटी'); }
  else { const x = lerp(1750, 760, k2), y = 700 - 60 * Math.sin(Math.PI * k2); glow(g, x - 200, y - 380, 420, '#c8ffb0', 0.35);
    mountain(g, x - 190, y - 236, 0.8, t); flyingHanuman(g, x, y, 0.9, tt, { flip: true, pose: { reachR: [x - 150, y - 232], reachL: [x - 250, y - 232] } }); }
  g.restore(); wisps(g, t, t < back ? 1 : -1, 7, 0.25);
}, DISS);
shot('healed', cutS2(), CUE.ravana, () => ({ back: P_field() }), (g, local, t, S) => {
  const tt = on2(t), L3 = LN('sanjeevani', 3), u = local / (CUE.ravana - cutS2()), up = E.io2(seg(tt, L3.t - 0.1, at('sanjeevani', 3, 0.3)));
  g.save(); cam(g, lerp(960, 1000, u), 590, lerp(1.08, 1.12, u)); plateDraw(g, S.back); tint(g, '#141a40', 0.3 * (1 - up));
  mountain(g, 1620, 1000, 1.25, t); glow(g, 900, 760, 420, '#c8ffb0', 0.4 * Math.sin(Math.PI * up));
  camp(g, t, tt, { up, cheer: tt > at('sanjeevani', 3, 0.55) });
  who(g, 'sushena', 1180, 985, 0.9, { flip: true, look: [0.8, 0], smile: 0.8, blink: blinkAt(tt, 15) });
  who(g, 'hanuman', 1400, 985, 0.92, Object.assign({ flip: true, look: [0.8, 0], smile: 0.9, tail: Math.sin(tt * 2), blink: blinkAt(tt, 5) }, fold(1400, 985, 0.92, -20)));
  g.restore();
}, DISS);

// ---------- 25. Rama and Ravana. The last arrow; dharma wins; Vibhishana is king of Lanka. ----------
shot('ravana', CUE.ravana, CUE.return, () => ({ back: P_field() }), (g, local, t, S) => {
  const tt = on2(t), D = CUE.return - CUE.ravana, u = local / D, L1 = LN('ravana', 1), L2 = LN('ravana', 2), pull = seg(tt, L2.t - 0.6, at('ravana', 2, 0.1)), rel = at('ravana', 2, 0.13), fly = seg(t, rel, rel + 0.3), sink = E.in2(seg(tt, rel + 0.3, rel + 1.8)), win = seg(tt, at('ravana', 2, 0.42), at('ravana', 2, 0.55)), vb = E.out3(seg(tt, at('ravana', 2, 0.66), at('ravana', 2, 0.82)));
  g.save(); cam(g, lerp(900, 980, E.io2(u)), lerp(560, 545, u), lerp(1.0, 1.06, E.io2(seg(t, CUE.ravana, rel)))); plateDraw(g, S.back);
  if (win > 0) { glow(g, 420, 520, 900, '#fff2c8', 0.5 * win); g.save(); g.globalCompositeOperation = 'lighter'; for (let i = 0; i < 14; i++) { const an = -1.5 + i * 0.22 + t * 0.03; fillPts(g, [[420, 640], pol([420, 640], an - 0.04, 1700), pol([420, 640], an + 0.04, 1700)], css('#ffe9a8', 0.08 * win)); } g.restore(); }
  battle(g, t, tt, { fall: sink, arrows: 0.7 * (1 - win) });
  who(g, 'hanuman', 150, 985, 0.86, { look: [0.8, 0], smile: 0.4 + 0.5 * win, tail: Math.sin(tt * 2), armR: win > 0 ? [-0.9, -1.5] : undefined, blink: blinkAt(tt, 5) });
  const aim = fly < 1, Rm = who(g, 'ramaV', 440, 985, 0.96, Object.assign({ look: [0.9, 0], smile: 0.3 + 0.4 * win, brow: 0.4 * (1 - win), blink: blinkAt(tt, 1) }, aim ? { armL: [0.0, -0.05], armR: [0.4, 2.85] } : { armL: [2.2, 1.0] }));
  if (aim) { bow(g, Rm.L[0] + 4, Rm.L[1], 0.94, -0.05, 0.3 + 0.7 * pull * (1 - fly)); if (fly <= 0) { arrow(g, Rm.L[0] - 20 - 40 * pull, Rm.L[1] - 2, 0.9, -0.05, '#fff2b0'); glow(g, Rm.L[0] + 70, Rm.L[1] - 4, 120 * pull, '#fff2b0', 0.8 * pull); } } else bow(g, Rm.L[0] - 8, Rm.L[1] - 30, 0.94, 0.1);
  if (fly > 0 && fly < 1) { const p = [lerp(560, 1420, fly), lerp(690, 640, fly)]; glow(g, p[0], p[1], 220, '#fff2b0', 0.9); streak(g, [p[0] - 360, p[1] + 20], p, 12, '#fffbe6'); }
  let Rv; chariot(g, 1500, 990, 0.86, tt, 0, (fx, fy) => { Rv = who(g, 'ravana', fx + 20, fy + 560 * sink, 0.92, { flip: true, lean: 0.2 * sink, look: [0.9, 0.3 * sink], smile: -0.4, brow: -0.7 * (1 - sink), blink: sink > 0.2, armR: sink > 0 ? undefined : [-0.7, -1.3], armL: [3.2, 3.3] }); if (sink <= 0) bow(g, Rv.L[0] - 4, Rv.L[1], 0.86, Math.PI, 0.3); }, { col: '#3a2a4a', sh: '#261a34', flag: '#7a1e2a', fall: sink, flip: true });
  topTag(g, t, L1.t + 0.4, Rm, 'राम', null, { until: rel }); if (sink <= 0) tag(g, t, L1.t + 1.2, 1480, 330, 'रावण', null, { until: rel });
  if (vb > 0) { const Vb = who(g, 'vibhishanaK', lerp(1300, 1010, vb), 985, 0.94, Object.assign({ flip: true, look: [0.8, 0], smile: 0.5, blink: blinkAt(tt, 14) }, vb < 1 ? walk(tt) : fold(1010, 985, 0.94, -20))); topTag(g, t, at('ravana', 2, 0.82), Vb, 'विभीषण', 'लंका के नए राजा'); }
  g.restore();
  const fl = seg(t, rel + 0.28, rel + 0.36) * (1 - seg(t, rel + 0.36, rel + 1.4)); if (fl > 0) { g.fillStyle = css('#fffbe6', 0.85 * fl); g.fillRect(0, 0, W, H); }
  if (win > 0) petals(g, t, 40, 23, ['#f08a2a', '#f6d24a', '#e8527a', '#fff6e2'], win);
  heading(g, t, at('ravana', 2, 0.42), at('ravana', 2, 0.68), 'धर्म की विजय');
}, DISS);

// ---------- 26. Home in the Pushpaka vimana. ----------
shot('return', CUE.return, CUE.diwali, () => ({ back: P_sky() }), (g, local, t, S) => {
  const tt = on2(t), u = local / (CUE.diwali - CUE.return), x = lerp(1500, 760, u), y = 700 + 14 * Math.sin(t * 1.6);
  g.save(); cam(g, 960, 540, 1.0); plateDraw(g, S.back);
  for (let i = 0; i < 5; i++) bird(g, x - 520 - i * 60, y - 420 + 40 * Math.sin(i * 2) + 10 * Math.sin(t * 2 + i), 22, Math.sin(t * 8 + i), css('#f6f4ee'));
  vimana(g, x, y, 0.82, t, (dx, dy) => { who(g, 'hanuman', dx - 210, dy, 0.62, Object.assign({ flip: true, look: [0.8, 0], smile: 0.9, tail: Math.sin(tt * 2), blink: blinkAt(tt, 5) }));
    who(g, 'lakshmanaV', dx + 190, dy, 0.64, { flip: true, look: [0.8, 0.2], smile: 0.8, blink: blinkAt(tt, 3) }); who(g, 'sitaV', dx + 60, dy, 0.62, { flip: true, look: [0.8, 0.3], smile: 0.9, blink: blinkAt(tt, 4) }); who(g, 'ramaV', dx - 70, dy, 0.66, { flip: true, look: [0.8, 0.3], smile: 0.9, blink: blinkAt(tt, 1), armR: [-0.4, -0.2] }); });
  tag(g, t, at('return', 1, 0.6), x, y - 560, 'पुष्पक विमान');
  g.restore(); wisps(g, t, -1, 9, 0.45);
}, DISS);

// ---------- 27. The lamps of Ayodhya. ----------
shot('diwali', CUE.diwali, CUE.coronation, () => ({ back: P_cityN() }), (g, local, t, S) => {
  const tt = on2(t), u = local / (CUE.coronation - CUE.diwali), roofs = PLATES.roofs || [];
  g.save(); cam(g, lerp(900, 1000, u), lerp(600, 570, E.io2(u)), lerp(1.16, 1.04, E.io2(u))); plateDraw(g, S.back);
  roofs.forEach(([x, y], i) => { const a = seg(t, CUE.diwali + 0.3 + hash(i, 2) * 2.2, CUE.diwali + 0.8 + hash(i, 2) * 2.2), fk = 0.75 + 0.25 * Math.sin(t * (7 + 5 * hash(i, 3)) + i); if (a <= 0) return; glow(g, x, y - 6, 46, '#ffd98a', 0.75 * a * fk); fillPts(g, ring(x, y - 6, 4, 6, 8), css('#fff2b0', a));
    g.fillStyle = css('#ffd98a', 0.35 * a * fk); g.fillRect(x - 3, 800 + (i % 7) * 11, 6, 3); });
  for (let i = 0; i < 9; i++) { const a = seg(t, CUE.diwali + 0.4 + i * 0.25, CUE.diwali + 0.9 + i * 0.25); diya(g, 180 + i * 200 + 30 * Math.sin(i * 3), 965 + 16 * Math.sin(i * 2), 0.34, t + i, 0.05, 1 - a); }
  who(g, 'kaushalya', 520, 960, 0.6, { look: [0.8, 0.6], smile: 0.9, lean: 0.12, armR: [0.7, 0.6], col: faded('kaushalya', 0.25, '#4a4468') }); who(g, 'shatrughna', 1420, 960, 0.62, { flip: true, look: [0.8, 0.6], smile: 0.9, lean: -0.12, armR: [0.7, 0.6], col: faded('shatrughna', 0.25, '#4a4468') });
  g.restore(); petals(g, t, 34, 29, ['#ffd98a', '#ffb04a', '#fff2b0'], 0.7, -1); heading(g, t, at('diwali', 1, 0.5), CUE.coronation - 0.2, 'दीपावली', 'दीयों की रात');
}, DISS);

// ---------- 28. The coronation: Rama and Sita on the throne of Ayodhya. ----------
function darbar(g, t, tt, S, o = {}) {
  court(g, t, tt, S, { glow: 0.5, wide: 1.75 });
  who(g, 'kaushalya', 250, 930, 0.74, { look: [0.8, 0], smile: 0.9, blink: blinkAt(tt, 2) }); who(g, 'sumitra', 1700, 930, 0.74, { flip: true, look: [0.8, 0], smile: 0.9, blink: blinkAt(tt, 4) }); who(g, 'kaikeyi', 1840, 930, 0.74, { flip: true, look: [0.8, 0], smile: 0.7, blink: blinkAt(tt, 3) });
  const Lk = who(g, 'lakshmana', 600, 945, 0.92, { look: [0.8, 0], smile: 0.8, blink: blinkAt(tt, 3), armL: [2.2, 1.0] }); bow(g, Lk.L[0] - 8, Lk.L[1] - 30, 0.88, 0.1);
  who(g, 'bharata', 1330, 945, 0.92, Object.assign({ flip: true, look: [0.8, 0], smile: 0.9, blink: blinkAt(tt, 6) }, fold(1330, 945, 0.92, -20))); who(g, 'shatrughna', 1500, 945, 0.88, { flip: true, look: [0.8, 0], smile: 0.8, blink: blinkAt(tt, 7) });
  const Rm = who(g, 'rama', 870, seatY(870, 1), 1.0, { sit: 'chair', look: [0, 0], smile: 0.8, blink: blinkAt(tt, 1), armR: [-0.2, -1.2], armL: [2.1, 2.5] });
  who(g, 'sita', 1060, seatY(870, 0.96), 0.96, { sit: 'chair', look: [-0.3, 0], smile: 0.8, blink: blinkAt(tt, 4) });
  who(g, 'hanuman', 400, sitY(990, 0.9), 0.9, Object.assign({ sit: 'floor', look: [0.9, -0.5], smile: 0.9, tail: Math.sin(tt * 2), blink: blinkAt(tt, 5) }, fold(400, sitY(990, 0.9), 0.9, 20)));
  return Rm;
}
shot('coronation', CUE.coronation, CUE.uttar, () => ({ back: P_hall() }), (g, local, t, S) => {
  const tt = on2(t), u = local / (CUE.uttar - CUE.coronation), L2 = LN('coronation', 2), cr = seg(t, at('coronation', 1, 0.6), at('coronation', 1, 0.6) + 1.2);
  g.save(); cam(g, 960, lerp(570, 545, E.io2(u)), lerp(1.12, 1.0, E.io2(u))); const Rm = darbar(g, t, tt, S);
  glow(g, Rm.top[0], Rm.top[1] + 50, 260, '#fff2b0', 0.8 * Math.sin(Math.PI * cr));
  g.restore(); petals(g, t, 50, 31, ['#f08a2a', '#f6d24a', '#e8527a', '#fff6e2']);
  heading(g, t, at('coronation', 1, 0.5), L2.t, 'राज्याभिषेक', 'राम दरबार'); heading(g, t, L2.t + 0.3, CUE.uttar - 0.2, 'रामराज्य', 'जहाँ सब सुखी थे');
}, DISS);

// ---------- 29. Uttar Kand, gently: Luv and Kush at Valmiki's ashram; the song; Sita returns to the earth. ----------
shot('uttar', CUE.uttar, CUE.closing, () => ({ back: P_ashram(), hall: P_hall() }), (g, local, t, S) => {
  const tt = on2(t), D = CUE.closing - CUE.uttar, u = local / D, L1 = LN('uttar', 1), L2 = LN('uttar', 2), L3 = LN('uttar', 3), sing = tt > L2.t + 0.4 && tt < L2.t + L2.d, v = Math.min(seg(tt, at('uttar', 2, 0.45), at('uttar', 2, 0.6)), 1 - seg(tt, L3.t - 0.8, L3.t - 0.2)), walkS = E.io2(seg(tt, L3.t - 1.2, L3.t + 0.4)), open = E.io2(seg(tt, at('uttar', 3, 0.3), at('uttar', 3, 0.55))), down = E.io2(seg(tt, at('uttar', 3, 0.5), L3.t + L3.d + 1.2));
  g.save(); cam(g, lerp(940, 1000, E.io2(u)), 545, lerp(1.04, 1.0, u)); plateDraw(g, S.back); hut(g, 1640, 870, 0.9);
  who(g, 'valmiki', 480, sitY(940, 1), 1.0, { sit: 'floor', look: [0.8, 0.3 * open], tilt: 0.12 * open, smile: 0.6 - 0.6 * open, blink: open > 0.5 || blinkAt(tt, 2), armR: sing ? [0.6, -0.4] : undefined });
  const kids = [['luv', 800, 'लव'], ['kush', 960, 'कुश']].map(([w, x, nm], i) => { const Pn = who(g, w, x, 960, 0.66, { look: [open > 0 ? 0.8 : 0.2, 0.4 * open], tilt: 0.1 * open, smile: 0.7 - 0.9 * open, worry: open, bob: hop(tt, at('uttar', 1, 0.86 + i * 0.08)), mouth: sing ? 0.4 * Math.max(0, Math.sin(tt * 7 + i * 1.6)) : 0, blink: blinkAt(tt, i + 20), reachR: i === 0 && sing ? [x + 60, 960 - 190] : undefined });
    if (i === 0) veena(g, x + 8, 960 - 170, 0.62, -0.5); return Pn; });
  tag(g, t, at('uttar', 1, 0.82), 880, kids[0].top[1] - 14, 'लव और कुश', 'राम और सीता के पुत्र', { until: L3.t });
  if (sing) for (let i = 0; i < 6; i++) { const k = ((tt * 0.35 + i / 6) % 1), x = 900 + 240 * k + 30 * Math.sin(k * 9 + i), y = 760 - 330 * k; fillPts(g, ring(x, y, 9, 7, 10), css('#ffe9a8', 1 - k)); ink(g, [[x + 8, y], [x + 8, y - 30], [x + 22, y - 24]], 3.4, { col: css('#ffe9a8'), a: 1 - k, t0: 0, t1: 0.3, min: 0.6 }); }
  const sx = lerp(1380, 1250, walkS), gy = 965;
  if (open > 0) { glow(g, sx, gy, 300 + 260 * open, '#fff2b0', 0.7 * open); fillPts(g, ring(sx, gy + 6, 190 * open, 30 * open, 26), css('#fff6d0', 0.9)); }
  g.save(); g.beginPath(); g.rect(-200, -200, 2400, gy + 200 + 4); g.clip();
  const St = who(g, 'sitaV', sx, 960 + 470 * down, 0.9, Object.assign({ flip: true, look: [0.8, 0], smile: 0.5, blink: open > 0.4 || blinkAt(tt, 4) }, walkS > 0 && walkS < 1 ? { bob: walk(tt).bob } : {}, open > 0 ? fold(sx, 960 + 470 * down, 0.9, -20) : {})); g.restore();
  if (open > 0) for (let i = 0; i < 14; i++) flower(g, sx - 180 + i * 28 + 8 * Math.sin(i * 3), gy + 8 + 10 * Math.sin(i * 1.7), (7 + 3 * Math.sin(i)) * open, ['#f6d24a', '#e8527a', '#f1ece0'][i % 3]);
  if (down < 0.5) topTag(g, t, at('uttar', 1, 0.28), St, 'सीता', null, { until: at('uttar', 3, 0.5) });
  if (v > 0) { const c = [1330, 360], R = 200 * E.out3(v); glow(g, c[0], c[1], R * 1.8, '#fff2c8', 0.5 * v);   // far away, Rama hears the song in his court
    g.save(); g.beginPath(); g.arc(c[0], c[1], R, 0, TAU); g.clip(); const pl = S.hall; g.drawImage(pl.c, (560 - pl.ox) * pl.S, (300 - pl.oy) * pl.S, 800 * pl.S, 640 * pl.S, c[0] - R * 1.25, c[1] - R, R * 2.5, R * 2); throne(g, c[0], c[1] + R * 0.86, 0.5 * v, 1); who(g, 'rama', c[0], c[1] + R * 0.86 + SITC * 0.5 * v, 0.5 * v, { sit: 'chair', look: [-0.6, 0.3], tilt: -0.08, smile: 0.2, worry: 0.5 }); g.restore();
    inkLoop(g, ring(c[0], c[1], R, R, 40), 7, { col: css(GOLD), seed: 3 }); tag(g, t, at('uttar', 2, 0.62), c[0], c[1] - R - 8, 'राम की सभा', null, { until: L3.t - 0.6 }); }
  g.restore(); motes(g, t, 26, 5, [0, 300, 1920, 600], '#fff2d4', 0.4); if (open > 0) petals(g, t, 36, 37, ['#f6d24a', '#e8527a', '#fff6e2'], open);
}, DISS8);

// ---------- 30. What each of them stands for; and the name of the poem. ----------
const P_close = () => plate('close', () => landPlate(151, [[0, '#1a1430'], [500, '#2c2256'], [900, '#5a3a70']], ['#4a3a62', '#3a2c52', '#2a2040'], { gy: 880, stars: true, back: (g, r) => { glow(g, 960, 760, 900, '#ffd98a', 0.35); ridge(g, r, 800, 90, 420, ['#3a2c58', '#443466', '#32264e'], 2); } }));
shot('closing', CUE.closing, DUR, () => ({ back: P_close() }), (g, local, t, S) => {
  const tt = on2(t), u = local / (DUR - CUE.closing), L4 = LN('closing', 4), end = seg(t, L4.t + 0.2, L4.t + 1.2);
  const cast = [['rama', 'राम', 'धर्म और वचन का पालन', at('closing', 1, 0.44)], ['sita', 'सीता', 'साहस और धैर्य', at('closing', 1, 0.78)], ['lakshmana', 'लक्ष्मण', 'भाई की सेवा', at('closing', 2, 0.02)], ['bharata', 'भरत', 'त्याग', at('closing', 2, 0.4)], ['hanuman', 'हनुमान', 'भक्ति में लगी शक्ति', at('closing', 2, 0.62)], ['ravana', 'रावण', 'घमंड से पतन', at('closing', 3, 0.1)]];
  g.save(); cam(g, 960, 540, lerp(1.0, 1.04, u)); plateDraw(g, S.back);
  cast.forEach(([w, nm, note, a], i) => { const x = 250 + i * 284, on = seg(tt, a, a + 0.4), s = w === 'ravana' ? 0.8 : 0.84;
    if (on > 0) glow(g, x, 640, 330, w === 'ravana' ? '#c8a0d8' : '#fff2b0', 0.35 * on);
    const Pn = who(g, w, x, 930, s, { col: on < 1 ? faded(w, 0.72 * (1 - on), '#3a2c58') : undefined, bob: hop(tt, a), look: [0, 0], smile: w === 'ravana' ? -0.1 : 0.4 + 0.4 * on, brow: w === 'ravana' ? -0.4 : 0.2 * on, tail: 0.3, blink: blinkAt(tt, i * 2 + 1), armL: w === 'rama' || w === 'lakshmana' ? [2.2, 1.0] : undefined });
    if (w === 'rama' || w === 'lakshmana') bow(g, Pn.L[0] - 8, Pn.L[1] - 30, 0.84, 0.1); if (w === 'hanuman') gada(g, x + 78, 925, 0.58, 0.12);
    topTag(g, t, a, Pn, nm, note, { until: L4.t + 0.4 }); });
  g.restore();
  if (end > 0) { g.fillStyle = css('#140e28', 0.5 * end); g.fillRect(0, 0, W, H); glow(g, 960, 300, 800, '#ffd98a', 0.4 * end); hi(g, 'रामायण', 960, 330, 200, { weight: 600, a: end, col: '#fff0c8' }); hi(g, 'आदिकवि वाल्मीकि की अमर कथा', 960, 420, 44, { a: end * 0.95 }); }
  petals(g, t, 26, 41, ['#ffd98a', '#fff2b0'], 0.5, -1);
});
