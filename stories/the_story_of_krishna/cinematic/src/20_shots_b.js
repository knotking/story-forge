// ================= कृष्ण की कथा: chapters 5 to 9 (Radha and the flute, the return to Mathura, Dwarka, Kurukshetra, the forest and the festival) and the end card =================

// ---------- 5. Radha and the flute; the round dance under the full moon, seen from far off ----------
shot('radha', CUE.radha, CUE['radha-s2'] - 0.4, () => ({ back: P_grove() }), (g, local, t, S) => {
  const tt = on2(t), u = E.io2(local / (CUE['radha-s2'] - 0.4 - CUE.radha));
  g.save(); cam(g, lerp(1000, 1060, u), lerp(620, 600, u), lerp(1.2, 1.3, u)); plateDraw(g, S.back);
  fluting(g, 'Y', 900, 950, 1.0, tt, { lean: 0.02 * Math.sin(tt * 1.2) });
  const R = who(g, 'radha', 1190, 950, 0.88, { flip: true, look: [0.9, 0], smile: 0.7, tilt: 0.08 + 0.03 * Math.sin(tt * 1.1), blink: blinkAt(tt, 2), armL: [1.2, 0.1], armR: [1.7, 1.6] });
  flower(g, R.L[0], R.L[1] - 14, 15, '#f6a8c8');
  tag(g, t, at('radha', 1, 0.42), R.top[0] + 10, R.top[1] - 14, 'राधा', null);
  fireflies(g, t, 20, 13, [300, 420, 1500, 420]);
  g.restore(); petals(g, t, 18, 31, ['#f6e9b0', '#f2c84a', '#f1ece0'], 0.7);
}, DIP);
shot('rasa', CUE['radha-s2'] - 0.4, CUE.arena, () => ({ back: P_grove() }), (g, local, t, S) => {
  const tt = on2(t), u = E.io2(local / (CUE.arena - CUE['radha-s2'] + 0.4)), cx = 1000, cy = 932, n = 10, ring2 = [];
  g.save(); cam(g, lerp(980, 960, u), lerp(580, 540, u), lerp(1.12, 1.0, u)); plateDraw(g, S.back);
  glow(g, cx, cy - 40, 620, '#dfe6ff', 0.3);
  for (let i = 0; i < n; i++) { const a = i / n * TAU + t * 0.3; ring2.push({ x: cx + 450 * Math.cos(a), y: cy + 44 * Math.sin(a), i }); }
  const draw = d => who(g, 'gopi' + (1 + d.i % 4), d.x, d.y, 0.44, { bob: -5 * Math.abs(Math.sin(tt * 2.4 + d.i)), look: [Math.sign(cx - d.x) * 0.8, 0], smile: 0.7, tilt: 0.1 * Math.sin(tt * 2.4 + d.i), armL: [2.9 + 0.2 * Math.sin(tt * 2.4 + d.i), 3.3], armR: [0.24 - 0.2 * Math.sin(tt * 2.4 + d.i), -0.16] });
  ring2.filter(d => d.y < cy).sort((a, b) => a.y - b.y).forEach(draw);
  fluting(g, 'Y', cx, cy + 6, 0.62, tt, { lean: 0.04 * Math.sin(tt * 1.2) });
  ring2.filter(d => d.y >= cy).sort((a, b) => a.y - b.y).forEach(draw);
  fireflies(g, t, 26, 17, [100, 380, 1800, 440]);
  g.restore(); petals(g, t, 22, 31, ['#f6e9b0', '#f2c84a', '#f1ece0'], 0.7);
}, DISS);

// ---------- 6. Mathura again: the wrestling ground; a fallen crown; the prison opened ----------
shot('arena', CUE.arena, at('arena', 2, 0.36), () => ({ back: P_arena() }), (g, local, t, S) => {
  const tt = on2(t), tin = at('arena', 1, 0.46), come = seg(tt, tin, tin + 3.2), mv = come > 0 && come < 1, ts = CUE['arena-s2'] + 0.25, down = seg(tt, ts, ts + 0.3), tk = ts + 0.9, kup = seg(tt, tk, tk + 0.25);
  const u = E.io2(local / (at('arena', 2, 0.36) - CUE.arena));
  g.save(); cam(g, lerp(1040, 940, u), lerp(540, 570, u), lerp(1.0, 1.1, u)); plateDraw(g, S.back);
  // the royal stand
  slab(g, 1440, 500, 1840, 812, '#8f4a5a', '#5a2a3a', { sw: 12, seed: 3 }); slab(g, 1420, 486, 1860, 512, GOLD, GOLDSH, { sw: 4, seed: 4 }); for (let x = 1470; x < 1840; x += 60) fillPts(g, ring(x, 660, 14, 14, 10), css(GOLD, 0.9));
  throne(g, 1640, 490, 0.56);
  who(g, 'kamsa', 1640, kup ? 486 : seatY(490, 0.56), 0.56, kup ? { look: [-0.9, 0.6], brow: 0.8, worry: 0.8, smile: -0.6, mouth: 0.4, armL: [2.6, 3.4], armR: [0.5, -0.3], bob: hop(tt, tk, 10) } : { sit: 'chair', look: [-0.8, 0.5], smile: come > 0.2 ? -0.3 : 0.4, brow: -0.6, worry: -0.7, blink: blinkAt(tt, 1), armR: [1.0, 0.5], armL: [2.1, 2.6] });
  // the two wrestlers: standing, then sitting beaten on the sand
  for (const [w, x, k] of [['wrestler', 1010, 0], ['wrestler2', 1230, 1]]) {
    if (down < 1) who(g, w, x, 950, 1.0, { flip: true, look: [0.8, 0], smile: -0.2, brow: -0.6, worry: -0.6, blink: blinkAt(tt, 6 + k), armL: [1.0, 2.6], armR: [2.1, 0.5], bob: 3 * Math.sin(tt * 2 + k) });
    else { who(g, w, x + 30, sitY(956, 1), 1.0, { sit: 'floor', flip: true, lean: -0.1 - 0.06 * k, tilt: 0.3, look: [0, 1], smile: -0.5, worry: 0.9, blink: true, armL: [1.5, 1.2], armR: [1.6, 1.9] }); const d = seg(tt, ts + 0.3, ts + 1.5); if (d < 1) for (let i = 0; i < 5; i++) { g.fillStyle = css('#ecd8a8', 0.5 * (1 - d)); g.beginPath(); g.ellipse(x - 80 + i * 44, 950 - 30 * d - 10 * (i % 2), 30 + 40 * d, 18 + 20 * d, 0, 0, TAU); g.fill(); } } }
  const wk = k => mv ? walk(tt + k, 1.9) : { stride: 0, bob: 0 };
  who(g, 'balaramaY', lerp(-260, 400, come), 944, 0.94, Object.assign({ look: [0.8, 0], smile: 0.4, brow: -0.2, blink: blinkAt(tt, 2) }, wk(0.3)));
  const K = krishna(g, 'Y', lerp(-80, 600, come), 956, 1.0, Object.assign({ look: [0.8, down ? 0.2 : 0], smile: 0.6, blink: blinkAt(tt, 1) }, wk(0)));
  if (come >= 1 && down < 1) tag(g, t, tin + 3.3, 1120, 470, 'मल्लयुद्ध', null, { until: ts });
  g.restore(); motes(g, t, 26, 7, [0, 500, 1920, 500], '#fff2d4', 0.35);
}, DIP);
shot('crown', at('arena', 2, 0.36), CUE.freed, () => ({ back: P_hall() }), (g, local, t, S) => {
  const tc = at('arena', 2, 0.36) + 0.5, p = kf(t, [[tc, [960, 590, 0]], [tc + 0.45, [1040, 640, 0.5], E.in2], [tc + 0.95, [1130, 895, 1.5], E.in2], [tc + 1.25, [1190, 840, 1.9], E.out2], [tc + 1.55, [1240, 900, 2.2], E.in2], [tc + 2.4, [1256, 902, 2.05], E.out3]]), u = E.io2(local / (CUE.freed - at('arena', 2, 0.36)));
  g.save(); cam(g, lerp(1000, 1040, u), lerp(630, 610, u), lerp(1.24, 1.32, u)); plateDraw(g, S.back); throne(g, 960, 870, 1.0);
  g.save(); g.globalCompositeOperation = 'screen'; fillPts(g, [[900, -60], [1100, -60], [1500, 1000], [760, 1000]], css('#fff6d8', 0.22)); g.restore();
  g.fillStyle = css('#201018', 0.3); g.beginPath(); g.ellipse(p[0] + 10, 910, 60, 10, 0, 0, TAU); g.fill();
  crownP(g, p[0], p[1], 1.25, p[2]);
  g.restore(); motes(g, t, 30, 5, [300, 100, 1300, 800], '#fff2d4', 0.4);
}, { in: { type: 'dip', dur: 0.7, color: '#0a0a14' } });
shot('freed', CUE.freed, CUE.dwarka, () => ({ back: P_cell() }), (g, local, t, S) => {
  const tt = on2(t), u = E.io2(local / (CUE.dwarka - CUE.freed)), tb = at('freed', 1, 0.5), bowd = E.io2(seg(tt, tb, tb + 0.9));
  g.save(); cam(g, lerp(1160, 1100, u), lerp(600, 620, u), lerp(1.12, 1.22, u));
  cell(g, t, tt, S, { door: 1, day: 1, lamp: () => 0 });
  chain(g, [700, 950], [800, 962], 8); chain(g, [1330, 990], [1430, 978], 8);
  const Dv = who(g, 'devakiP', 860, 936, 0.95, { look: [0.8, 0.5 * bowd], smile: 0.8, worry: 0.6, tilt: 0.1, blink: blinkAt(tt, 2), reachL: bowd > 0.6 ? [1085, 650] : undefined, armL: [0.9, 0.3], bendL: 1 });
  who(g, 'vasudevaP', 1020, 930, 1.0, { look: [0.8, 0.5 * bowd], smile: 0.8, worry: 0.5, blink: blinkAt(tt, 3), armL: [1.0, 0.4] });
  who(g, 'balaramaY', 1500, 940, 0.94, Object.assign({ flip: true, look: [0.8, 0.2], smile: 0.6, blink: blinkAt(tt, 5) }, fold(1500, 940, 0.94)));
  if (bowd < 0.5) krishna(g, 'Y', 1300, 944, 1.0, Object.assign({ flip: true, look: [0.8, 0], smile: 0.7, blink: blinkAt(tt, 1), bob: 10 * bowd * 2 }, fold(1300, 944, 0.9)));
  else krishna(g, 'Y', 1250, sitY(950, 0.9), 1.0, { sit: 'floor', flip: true, lean: -0.34, tilt: -0.3, look: [0.6, 1], blink: true, smile: 0.6, reachL: [1090, 930], reachR: [1130, 936], bendL: 1, bendR: 1 });
  g.restore(); motes(g, t, 24, 3, [1100, 300, 800, 600], '#fff2d4', 0.5);
}, DIP);

// ---------- 7. Dwarka, and Sudama's handful of rice ----------
shot('dwarka', CUE.dwarka, CUE.sudama, () => ({ back: P_sea() }), (g, local, t, S) => {
  const u = E.io2(local / (CUE.sudama - CUE.dwarka));
  g.save(); cam(g, lerp(900, 1100, u), lerp(580, 540, u), lerp(1.02, 1.2, u)); plateDraw(g, S.back);
  for (let i = 0; i < 6; i++) bird(g, 300 + i * 90 + t * 30, 300 + 40 * Math.sin(i * 2 + t * 0.8), 20, Math.sin(t * 6 + i), css('#f6f4ee'));
  wave(g, t, 700, 6, 150, null, '#eef6f0', 1, 0.9); wave(g, t, 770, 10, 200, '#4f9ab8', '#eef6f0', 2, 1.0); wave(g, t, 860, 14, 250, '#3f86a8', '#dfeef0', 3, 1.1); wave(g, t, 960, 18, 300, '#2f7298', '#cfe6ea', 4, 1.3); wave(g, t, 1060, 20, 340, '#256488', '#cfe6ea', 5, 1.5);
  tag(g, t, at('dwarka', 1, 0.66), 1270, 330, 'द्वारका', 'समुद्र के किनारे सोने की नगरी');
  g.restore();
}, DIP);
shot('sudama', CUE.sudama, CUE.chariot, () => ({ back: P_hallD() }), (g, local, t, S) => {
  const tt = on2(t), ta = at('sudama', 1, 0.42), come = seg(tt, CUE.sudama + 0.3, ta), tk = at('sudama', 1, 0.5), meet = E.io2(seg(tt, tk, tk + 1.1)), tgv = at('sudama', 1, 0.8), give = E.io2(seg(tt, tgv, tgv + 0.8)), eats = tt > CUE['sudama-s2'], eat = eats ? Math.max(0, Math.sin((tt - CUE['sudama-s2']) * 2.6)) : 0;
  const u = E.io2(local / (CUE.chariot - CUE.sudama)), sx = lerp(1760, 1210, come), kx = lerp(700, 930, meet), ky = 936, sy = 940;
  g.save(); cam(g, lerp(1000, 1060, u), lerp(560, 580, u), lerp(1.06, 1.24, u)); plateDraw(g, S.back);
  const bx = lerp(sx - 44, kx + 78, give), by = lerp(sy - 236, ky - 262, give);
  const Sd = who(g, 'sudama', sx, sy, 0.94, Object.assign({ flip: true, look: [0.8, give ? 0 : 0.5], smile: 0.2 + 0.6 * give, worry: 0.7 * (1 - give), tilt: 0.1 * (1 - give), blink: eats ? (tt % 3 > 2.2) : blinkAt(tt, 4) }, come < 1 ? walk(tt, 1.6) : {},
    give < 0.5 ? { reachL: [bx + 26, by + 8], reachR: [bx - 22, by + 10], bendL: -1, bendR: 1 } : fold(sx, sy, 0.94)));
  const K = krishna(g, 'K', kx, ky, 1.0, Object.assign({ look: [0.8, eats ? 0.3 : 0], smile: 0.9, mouth: eats ? 0.4 * eat : 0, blink: blinkAt(tt, 1) }, meet > 0 && meet < 1 ? walk(tt, 1.8) : {},
    give < 0.5 ? { armL: [0.5 - 0.3 * meet, -0.2], armR: [2.6 + 0.3 * meet, 3.3] } : { reachL: [bx - 4, by + 20], bendL: -1, reachR: eats ? [lerp(bx - 10, kx + 14, eat), lerp(by - 10, ky - 352, eat)] : [bx - 40, by + 6], bendR: 1 }));
  // the little bundle of rice
  gcels(g, catmull([[bx - 34, by + 14], [bx - 26, by - 12], [bx, by - 20 - 10 * (1 - give)], [bx + 26, by - 12], [bx + 34, by + 14], [bx, by + 24]], true, 5), '#e6dcc0', '#b8ae90', 1, 4);
  if (give > 0.9) { fillPts(g, catmull([[bx - 22, by - 8], [bx, by - 24], [bx + 22, by - 8]], true, 4), css('#fbf7e6')); for (let i = 0; i < 6; i++) fillPts(g, ring(bx - 16 + i * 6.5, by - 12 - 3 * (i % 2), 2.2, 1.4, 6), css('#d9d0b0')); }
  tag(g, t, at('sudama', 1, 0.2), Sd.top[0], Sd.top[1] - 14, 'सुदामा', 'बचपन के मित्र', { until: tgv });
  g.restore(); motes(g, t, 22, 5, [0, 200, 1920, 600], '#fff2d4', 0.3);
});

// ---------- 8. Kurukshetra: the charioteer; Arjuna loses heart; the teaching ----------
function team(g, cx, t, run) { let rein = null; for (const [dx, dy, ph, c] of [[520, -26, 2.1, '#e6e2d8'], [480, -12, 1.0, '#f0ede4'], [440, 4, 0, '#f6f4ee']]) rein = horse(g, cx + dx, 966 + dy, 0.95, t, run, { ph, col: c });
  ink(g, [[cx + 150, 965 - 150], [cx + 300, 965 - 190], [cx + 470, 965 - 215]], 9, { col: css('#7a4a2a'), t0: 0, t1: 0.2, min: 0.7 }); return rein; }
shot('chariot', CUE.chariot, CUE.gita, () => ({ back: P_field() }), (g, local, t, S) => {
  const tt = on2(t), D = CUE.gita - CUE.chariot, u = local / D, cx = lerp(300, 860, u); let Kp, Ap;
  g.save(); cam(g, lerp(800, 1160, u), 590, 1.1); plateDraw(g, S.back);
  for (let i = 0; i < 6; i++) { const ph = (t * 0.8 + i * 0.17) % 1; g.fillStyle = css('#e6cc98', 0.4 * (1 - ph)); g.beginPath(); g.ellipse(cx - 120 - ph * 330, 950 - ph * 70, 40 + 80 * ph, 24 + 40 * ph, 0, 0, TAU); g.fill(); }
  const rein = team(g, cx, t, 1);
  chariot(g, cx, 965, 0.92, t, t * 7, (x, fy) => {
    Ap = who(g, 'arjuna', x - 86, fy + 6, 0.86, { look: [0.8, -0.1], smile: 0.2, brow: -0.2, blink: blinkAt(tt, 2), armL: [1.3, 0.2], bob: -3 * Math.abs(Math.sin(tt * 9)) }); bow(g, Ap.L[0] + 4, Ap.L[1] - 10, 0.8, 0);
    Kp = krishna(g, 'K', x + 70, fy + 6, 0.86, { look: [0.8, 0], blink: blinkAt(tt, 1), reachL: [x + 176, fy - 232], reachR: [x + 190, fy - 214], bendL: -1, bendR: -1, bob: -3 * Math.abs(Math.sin(tt * 9 + 1)) });
  }, { flag: '#f08a2a' });
  for (const h of [Kp.L, Kp.R]) ink(g, [h, [lerp(h[0], rein[0], 0.5), lerp(h[1], rein[1], 0.5) + 16], rein], 3, { col: css('#8f2f28'), t0: 0, t1: 0, min: 0.9 });
  tag(g, t, at('chariot', 2, 0.42), Kp.top[0] + 60, Kp.top[1] - 10, 'कृष्ण', 'सारथी'); tag(g, t, at('chariot', 2, 0.16), Ap.top[0] - 90, Ap.top[1] - 10, 'अर्जुन', 'धनुर्धर');
  g.restore(); motes(g, t, 26, 7, [0, 400, 1920, 500], '#fff2d4', 0.35);
}, DIP);
shot('doubt', CUE.gita, CUE['gita-s2'] - 0.4, () => ({ back: P_field() }), (g, local, t, S) => {
  const tt = on2(t), u = E.io2(local / (CUE['gita-s2'] - 0.4 - CUE.gita)), cx = 860, tb = at('gita', 1, 0.2), sad = E.io2(seg(tt, tb - 0.8, tb + 0.4)), drop = kf(tt, [[tb, 0], [tb + 0.5, 1, E.in2]]), tsp = at('gita', 1, 0.52), spk = seg(tt, tsp, tsp + 0.5); let Kp, Ap;
  g.save(); cam(g, lerp(1160, 1000, u), lerp(590, 540, u), lerp(1.1, 1.36, u)); plateDraw(g, S.back);
  const rein = team(g, cx, t, 0);
  chariot(g, cx, 965, 0.92, t, 0.6, (x, fy) => {
    Ap = who(g, 'arjuna', x - 86, fy + 6, 0.86, { look: [0.2, 1], tilt: -0.26 * sad, lean: -0.05 * sad, smile: -0.5 * sad, worry: sad, blink: sad > 0.8, armL: sad > 0.5 ? [1.7, 1.6] : [1.3, 0.2], reachR: sad > 0.9 ? [x - 96, fy - 372] : undefined, bendR: 1, bob: 8 * sad });
    if (drop <= 0) bow(g, Ap.L[0] + 4, Ap.L[1] - 10, 0.8, 0);
    Kp = krishna(g, 'K', x + 70, fy + 6, 0.86, { flip: true, look: [0.9, 0.2], smile: 0.5, blink: blinkAt(tt, 1), armL: [-0.7 - 0.2 * spk, -1.4], armR: [1.5, 1.4], tilt: 0.06 * spk });
  }, { flag: '#f08a2a' });
  if (drop > 0) bow(g, cx - 300 - 30 * drop, lerp(700, 940, drop), 0.8, -1.4 * drop);
  g.restore(); motes(g, t, 26, 7, [0, 400, 1920, 500], '#fff2d4', 0.35);
});
shot('teach', CUE['gita-s2'] - 0.4, CUE.forest, () => ({ back: P_field(), rays: rayFan(900, 26, 5) }), (g, local, t, S) => {
  const tt = on2(t), u = E.io2(local / (CUE.forest - CUE['gita-s2'] + 0.4)), tc = at('gita', 2, 0.42), ca = seg(t, tc, tc + 0.6), rise = seg(tt, at('gita', 2, 0.9), at('gita', 2, 0.9) + 0.4);
  g.save(); cam(g, lerp(940, 960, u), lerp(610, 590, u), lerp(1.16, 1.1, u)); plateDraw(g, S.back);
  g.save(); g.globalCompositeOperation = 'screen'; g.globalAlpha = 0.5; g.translate(640, 560); g.rotate(t * 0.03); g.drawImage(S.rays, -900, -900); g.restore(); glow(g, 640, 560, 520, '#fff2c8', 0.6);
  bow(g, 1330, 1000, 0.9, -1.45);
  const K = krishna(g, 'K', 640, 1000, 1.3, { look: [0.8, 0.5], smile: 0.6, blink: blinkAt(tt, 1), armR: [0.5, -1.4 + 0.08 * Math.sin(tt * 2.5)], armL: [1.8, 1.65], tilt: 0.05 });
  const ay = sitY(1000, 1.15); who(g, 'arjuna', 1180, ay, 1.15, Object.assign({ sit: 'floor', flip: true, look: [0.8, -0.9], tilt: 0.14, smile: 0.1 + 0.4 * rise, worry: 0.8 * (1 - rise), blink: blinkAt(tt, 2) }, fold(1180, ay + 30, 1.15)));
  g.restore();
  if (ca > 0) { plaque(g, 1010, 150, 820, 190, 0.62 * ca, '#141028'); g.fillStyle = css(GOLD, 0.9 * ca); g.fillRect(1010, 150, 820, 5);
    hi(g, 'कर्म करो, फल की चिंता मत करो', 1420, 236, 56, { weight: 700, a: ca, col: '#ffe9b0', edge: false }); hi(g, 'भगवद्गीता, अध्याय दो, श्लोक सैंतालीस का भावार्थ', 1420, 300, 28, { a: ca * 0.95, edge: false }); }
  motes(g, t, 30, 7, [0, 200, 1920, 700], '#fff2d4', 0.4);
}, DISS);

// ---------- 9. The forest; and how he is remembered ----------
const bushes = () => plate('bushes', () => { const r = RNG(151); return makePlate(-80, 640, 800, 500, 1.25, g => { crown(g, 250, 930, 300, 130, ['#16261c', '#223a26', '#345234', '#4e7244'], r, { lumps: 12, spread: 0.9 }); crown(g, 560, 1010, 200, 90, ['#16261c', '#223a26', '#345234', '#4e7244'], r, { lumps: 8, spread: 0.9 }); }); });
const KOLD = { hat: 'band' };       // in the forest he has laid the crown aside
shot('forest', CUE.forest, CUE['forest-s2'] - 0.5, () => ({ back: P_woods(), bush: bushes() }), (g, local, t, S) => {
  const tt = on2(t), u = E.io2(local / (CUE['forest-s2'] - 0.5 - CUE.forest)), tah = at('forest', 1, 0.5), aim = E.io2(seg(tt, tah, tah + 0.9)), tr = at('forest', 1, 0.9), fly = seg(t, tr, tr + 0.4), peek = E.out3(seg(tt, tah - 1.6, tah - 0.8));
  g.save(); cam(g, lerp(1060, 940, u), 570, lerp(1.14, 1.04, u)); plateDraw(g, S.back);
  const ky = sitY(952, 1.0); krishna(g, 'K', 1200, ky, 1.0, { col: KOLD, sit: 'floor', lean: 0.1, tilt: 0.1, look: [0, 0.4], blink: true, smile: 0.5, armL: [1.5, 1.2], armR: [1.5, 1.9], bob: 2 * Math.sin(tt * 1.2) });
  flute(g, 1080, 946, 0.9, 0.06);
  for (let i = 0; i < 3; i++) bird(g, 700 + i * 110 + t * 22, 240 + 20 * Math.sin(i * 2 + t), 18, Math.sin(t * 6 + i), css('#3a3a52'));
  // the hunter, dark among the leaves at the edge of the frame
  const hx = 330, hy2 = 1010 + 120 * (1 - peek), hand = [hx + 150, hy2 - 330 + 20 * (1 - aim)];
  const Hn = who(g, 'hunter', hx, hy2, 1.0, { col: faded('hunter', 0.55, '#141a24'), look: [0.9, 0], brow: -0.4, lean: 0.12, blink: false, smile: 0, reachL: aim > 0 ? hand : undefined, bendL: -1, reachR: aim > 0 ? [hx + 150 - 96 * aim * (1 - seg(t, tr, tr + 0.08)), hand[1] + 4] : undefined, bendR: 1 });
  if (aim > 0) { g.save(); g.globalAlpha = 0.9; bow(g, hand[0], hand[1], 0.95, 0, aim * (1 - seg(t, tr, tr + 0.08))); g.restore(); if (fly <= 0) ink(g, [[hand[0] - 70 * aim, hand[1]], [hand[0] + 60, hand[1]]], 4, { col: css('#3a2a1a'), t0: 0, t1: 0.2, min: 0.6 }); }
  if (fly > 0 && fly < 1) streak(g, [hand[0] + 420 * fly - 140, hand[1] + 30 * fly], [hand[0] + 420 * fly + 60, hand[1] + 40 * fly], 5, '#fff2d4', 0.9 * (1 - fly));
  plateDraw(g, S.bush);
  g.restore(); motes(g, t, 26, 7, [600, 200, 1300, 700], '#ffe2a8', 0.4);
}, DIP);
shot('leave', CUE['forest-s2'] - 0.5, CUE.festival, () => ({ back: P_woods(), rays: rayFan(900, 22, 9) }), (g, local, t, S) => {
  const tt = on2(t), u = E.io2(local / (CUE.festival - CUE['forest-s2'] + 0.5)), tg = at('forest', 2, 0.55), go = seg(t, tg, tg + 2.6), ky = sitY(952, 1.0);
  g.save(); cam(g, lerp(1040, 1100, u), lerp(660, 600, u), lerp(1.3, 1.2, u)); plateDraw(g, S.back);
  bow(g, 700, 1000, 0.9, 1.5);
  const hy2 = sitY(970, 0.95); who(g, 'hunter', 840, hy2, 0.95, Object.assign({ sit: 'floor', lean: 0.12, tilt: 0.3, look: [0.6, 0.8], worry: 1, smile: -0.4, blink: go > 0.3 }, fold(840, hy2 + 20, 0.95, 6)));
  if (go > 0) { g.save(); g.globalCompositeOperation = 'screen'; g.globalAlpha = 0.7 * Math.sin(Math.PI * Math.min(1, go * 0.9)) + 0.25 * go; g.translate(1200, 640 - 260 * go); g.rotate(t * 0.04); g.drawImage(S.rays, -900, -900); g.restore(); glow(g, 1200, 700 - 300 * go, 620, '#fff2c8', 0.8 * Math.sin(Math.PI * Math.min(1, go))); }
  if (go < 1) { g.save(); g.globalAlpha = 1 - E.io2(go); krishna(g, 'K', 1200, ky, 1.0, { col: KOLD, sit: 'floor', lean: 0.1, look: [-0.8, 0.3], smile: 0.7, blink: blinkAt(tt, 1), armL: [-0.5, -1.3], armR: [1.5, 1.9] }); g.restore(); }
  flute(g, 1090, 948, 0.9, 0.06); if (go > 0.5) feather(g, 1250, 960, 0.5, 0.9, 0.3);
  g.restore(); if (go > 0) petals(g, t, 26, 41, ['#fff2c8', '#f6d24a', '#ffe9b0'], 0.8 * Math.min(1, go * 2), -1); motes(g, t, 26, 7, [600, 200, 1300, 700], '#ffe2a8', 0.4);
}, DISS);
shot('festival', CUE.festival, CUE['festival-s2'] - 0.3, () => ({ back: P_fest() }), (g, local, t, S) => {
  const tt = on2(t), u = E.io2(local / (CUE['festival-s2'] - 0.3 - CUE.festival)), sw = 0.16 * Math.sin(tt * 1.7), tp = at('festival', 1, 0.62), pt = seg(tt, tp, tp + 0.4);
  g.save(); cam(g, 960, lerp(600, 520, u), lerp(1.16, 1.0, u)); plateDraw(g, S.back);
  // the pot hung high between two poles, garlands and lamps
  for (const x of [470, 1450]) { ink(g, [[x, 900], [x, 250]], 12, { col: css('#6a4a2a'), t0: 0, t1: 0, min: 0.9, seed: x }); fillPts(g, [[x, 250], [x + (x < 900 ? 70 : -70), 270], [x, 292]], css('#f08a2a')); }
  rope(g, [470, 290], [1450, 290], 70, 0, 6); garland(g, [470, 300], [960, 372], 60); garland(g, [960, 372], [1450, 300], 60, '#e8527a');
  const px = 960 + 14 * Math.sin(t * 1.1); pot(g, px, 520, 0.95, { butter: true, hang: 152, hx: -14 * Math.sin(t * 1.1) }); glow(g, px, 470, 260, '#ffe9b0', 0.3);
  for (let i = 0; i < 9; i++) { const lx = 520 + i * 110, ly = 300 + 70 * Math.sin(Math.PI * (i + 0.5) / 9.6) + 22; glow(g, lx, ly, 46, '#ffd98a', 0.5 + 0.2 * Math.sin(t * 3 + i)); fillPts(g, ring(lx, ly, 6, 7, 8), css('#fff0b0')); }
  // the cradle, rocked
  const bed = cradle(g, 700, 950, 0.72, sw); krishna(g, 'baby', bed[0] + 8, bed[1] - 8, 0.5, { glow: 0.9, awake: true, rot: sw });
  who(g, 'gopi2', 440, 950, 0.92, { look: [0.8, 0.3], smile: 0.8, blink: blinkAt(tt, 2), reachR: [bed[0] - 100, bed[1] + 10], bendR: -1, armL: [1.8, 1.7] });
  who(g, 'cowherd2', 1230, 950, 0.94, Object.assign({ flip: true, look: [0.8, 0.2], smile: 0.7, blink: blinkAt(tt, 3) }, fold(1230, 950, 0.94)));
  who(g, 'child', 980, 975, 0.62, { look: [0, -1], smile: 0.9, tilt: -0.1, blink: blinkAt(tt, 5), armR: pt ? [-1.2, -1.5] : undefined, bob: hop(tt, tp, 14) });
  who(g, 'girl', 1090, 985, 0.6, Object.assign({ look: [-0.4, -1], smile: 0.9, blink: blinkAt(tt, 6), bob: hop(tt, tp + 0.5, 14) }, pt ? { armL: [-1.9, -1.6], armR: [-1.2, -1.5] } : {}));
  who(g, 'yashoda', 1560, 955, 0.9, Object.assign({ flip: true, look: [0.8, 0], smile: 0.7, blink: blinkAt(tt, 4) }, fold(1560, 955, 0.9)));
  for (let i = 0; i < 9; i++) diya(g, 170 + i * 200 + (i % 2) * 30, 1040 + (i % 2) * 16, 0.3, t + i * 0.7, 0.1);
  g.restore(); petals(g, t, 26, 51, ['#f08a2a', '#f6d24a', '#e8527a'], 0.8);
}, DIP);
shot('endcard', CUE['festival-s2'] - 0.3, DUR, () => ({ back: P_night() }), (g, local, t, S) => {
  const u = E.io2(seg(t, CUE['festival-s2'] - 0.3, DUR));
  g.save(); cam(g, lerp(1150, 960, u), lerp(700, 560, u), lerp(1.5, 1.0, u)); plateDraw(g, S.back);
  flute(g, 1150, 792, 1.5, -0.06); feather(g, 1330, 905, 0.62, 0.5, 0.4 + 0.25 * Math.sin(t * 0.9));
  fireflies(g, t, 22, 3, [100, 420, 1700, 480]);
  g.restore();
}, { in: { type: 'dissolve', dur: 1.0 } });
