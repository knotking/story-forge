// ================= shots 9 to 14: what else falls out, the names, the computer check, the monster, lost and found, the end =================
function pondScene(tod, seed, far = {}) { return once('pond' + tod + seed, () => ({ far: farPlate(tod, -500, 2920, seed, far), water: waterPlate(tod, -400, 2720, seed + 1, { pads: far.pads ?? 12 }) })); }
function drawPond(g, S, cx, cy, z) { g.save(); layer(g, cx, cy, z, 0.45); plateDraw(g, S.far); g.restore(); g.save(); layer(g, cx, cy, z, 1); plateDraw(g, S.water); }

// ---------- 9. The method gives more: split a gain another way and new sums fall out; the same trick on a series for pi. ----------
shot('more', CUE.more, CUE.names, () => ({ w: topWater('gold', 700) }), (g, local, t, S) => {
  const u = seg(t, CUE.more, CUE.names);
  g.save(); cam(g, 960 + 12 * u, 540 - 8 * u, 1.03); plateDraw(g, S.w);
  sitter(g, t, 'zig', 190, 560, 'gold', { look: [0.9, -0.3] }); sitter(g, t, 'hob', 1740, 640, 'gold', { flip: true, look: [0.9, -0.4] });
  g.restore();
  const a1 = seg(t, T0('i1') + 0.1, T0('i1') + 0.6), a2 = seg(t, said('i1', 0.46), said('i1', 0.46) + 0.5), a3 = seg(t, said('i2', 0.2), said('i2', 0.2) + 0.5);
  note(g, 'split a gain another way', 960, 92, 38, a1, { col: INKC, edge: '#fff6e2' });
  sumRow(g, [F(1, 12), '=', F(1, 9), '−', F(1, 36)], 206, 80, { a: a1, cols: i => i === 0 ? '#a8701c' : INKC, seed: 4 });
  note(g, 'a new sum, with an exact answer', 960, 372, 38, a2, { col: INKC, edge: '#fff6e2' });
  sumRow(g, [F(1, '1·1²'), '+', F(1, '2·3²'), '+', F(1, '3·5²'), '+', '⋯', '=', F('π²', 4), '−', 'ln 4'], 484, 80, { a: a2, cols: i => i > 7 ? '#a8401c' : INKC, seed: 5 });
  note(g, 'the same trick on a series for π', 960, 652, 38, a3, { col: INKC, edge: '#fff6e2' });
  sumRow(g, [F(1, '1²·3²'), '+', F(1, '5²·7²'), '+', F(1, '9²·11²'), '+', '⋯', '=', F('(π − 1)² − 1', 32)], 764, 80, { a: a3, cols: i => i > 7 ? '#a8401c' : INKC, seed: 6 });
}, { in: { type: 'dip', dur: 1.0, color: '#f6c888' } });

// ---------- 10. The names: one lemma, two propositions, twelve corollaries. A lone pad, two cattails, a dozen small pads. ----------
const DOZEN = (() => { const o = [], r = RNG(12); for (let i = 0; i < 12; i++) { const row = Math.floor(i / 4), c = i % 4; o.push([1250 + c * 140 + row * 40 + (r() - 0.5) * 30, 600 + row * 92 + (r() - 0.5) * 16, 52 + row * 8 + r() * 8, r() * TAU]); } return o; })();
shot('names', CUE.names, CUE.numbers, () => pondScene('gold', 800, { sun: [520, 250], pads: 0 }), (g, local, t, S) => {
  const tt = on2(t), u = seg(t, CUE.names, CUE.numbers);
  drawPond(g, S, 960, 540 - 10 * u, 1 + 0.03 * u);
  const k1 = seg(tt, said('i3', 0.1), said('i3', 0.1) + 0.5), k2 = seg(tt, said('i3', 0.36), said('i3', 0.36) + 0.5), k3 = seg(tt, said('i3', 0.6), said('i3', 0.6) + 0.9);
  // the lone pad, with its one flower
  const b1 = 4 * Math.sin(t * 1.1);
  bigPad(g, 340, 760 + b1, 190 * E.out3(k1), 0.6, 'gold', { sq: 0.36, seed: 3, a: k1 });
  if (k1 > 0.5) { for (let k = 0; k < 9; k++) cels(g, xf(catmull([[-9, 0], [-16, -30], [0, -58], [16, -30], [9, 0]], true, 4), mat(340, 748 + b1, -1.4 + k * 0.35, seg(k1, 0.5, 1))), { base: k % 2 ? '#fbe6ea' : '#f7c6cf', sh: '#d98ea0', sw: 4, L: LIGHT, line: P.ink, lw: 1.8, seed: k }); fillPts(g, ring(340, 742 + b1, 12, 8, 10), '#f2c94c'); }
  // the two cattails, their seed fluff drifting off like smoke
  for (const [i, x] of [[0, 880], [1, 1030]]) { const sway = windAt(t, x) * 12, top = [x + sway, 800 - (430 + i * 50) * E.out3(k2)];
    ink(g, catmull([[x, 830], [x + sway * 0.3, (830 + top[1]) / 2], top], false, 6), 12, { col: css('#7f8a44'), t0: 0, t1: 0.3, min: 0.4, seed: i });
    if (k2 > 0.7) { const p = [top[0] - sway * 0.08, top[1] + 150], q = [top[0], top[1] + 20]; cels(g, capsule(p, q, 46, 42), { base: '#7a4a28', sh: '#4a2a14', sw: 12, L: LIGHT, line: P.ink, lw: 2.8, seed: i + 3 }); ink(g, [q, [q[0] + sway * 0.05, q[1] - 44]], 5, { col: css('#7f8a44') });
      for (let m = 0; m < 14; m++) { const ph = ((t * 0.22 + hash(m, i + 5)) % 1), a = Math.sin(ph * Math.PI) * 0.75 * seg(k2, 0.7, 1), fx = q[0] + 150 * ph + 30 * n1(t * 0.5 + m, i) + 40 * ph * windAt(t, m * 50), fy = q[1] - 30 - 210 * ph; g.fillStyle = css('#fff8e6', a); g.beginPath(); g.ellipse(fx, fy, 7 + 12 * ph, 5 + 8 * ph, m, 0, TAU); g.fill(); } } }
  // the dozen
  DOZEN.forEach(([x, y, R, rot], i) => { const a = seg(tt, said('i3', 0.6) + i * 0.07, said('i3', 0.6) + i * 0.07 + 0.3); bigPad(g, x + 3 * n1(t * 0.3 + i, 2), y + 3 * Math.sin(t * 1.2 + i), R * E.out3(a), rot, 'gold', { sq: 0.36, seed: 40 + i, a, base: i % 3 ? '#8a8a48' : '#7a7a3c', sh: '#5a5a2a' });
    if (a >= 1) for (let m = 0; m < 4; m++) fillPts(g, ring(x + (hash(i, m) - 0.5) * R * 1.2, y + (hash(i, m + 9) - 0.5) * R * 0.34, 4 + 4 * hash(m, i), 2.2, 7), css('#5a4424', 0.6)); });
  const z = DOZEN[6]; if (k3 >= 1) frog(g, z[0], z[1] - 4 + 3 * Math.sin(t * 1.2 + 6), 0.62, { who: 'zig', flip: true, look: [0.9, -0.4], blink: blinkAt(tt, 2), tint: TOD.gold.tint });
  reeds(g, t, -80, 120, 900, 8, 45, 'gold', { h: 520 }); reeds(g, t, 1830, 2000, 880, 6, 46, 'gold', { h: 460, cat: 0 });
  g.restore();
  const cols = [[340, k1, '1 helper result', '(a lemma)', '“The Lone Ranger”', 0.2], [955, k2, '2 main results', '(propositions)', '“Two Smoking Barrels”', 0.5], [1560, k3, '12 that follow', '(corollaries)', '“The Dirty Dozen”', 0.82]];
  cols.forEach(([x, k, a, b, nm, f]) => { const nk = seg(t, said('i4', f - 0.12), said('i4', f - 0.12) + 0.45);
    txt(g, a, x, 120, 50, INKC, k, { edge: '#fff6e2', edgeA: 0.9 }); txt(g, b, x, 172, 32, '#4a3424', k, { italic: true, weight: 500, edge: '#fff6e2', edgeA: 0.9 });
    if (nk > 0) { g.save(); g.translate(x, 250); g.scale(pop(nk), pop(nk)); txt(g, nm, 0, 0, 48, '#a8401c', nk, { italic: true, edge: '#fff6e2', edgeA: 0.95 }); g.restore(); } });
}, { in: { type: 'dissolve', dur: 1.0 } });

// ---------- 11. The computer check: add more terms and the gap to the exact answer shrinks, but is never nothing. ----------
shot('numbers', CUE.numbers, CUE.monster, () => pondScene('dusk', 900, { pads: 10 }), (g, local, t, S) => {
  const tt = on2(t), u = seg(t, CUE.numbers, CUE.monster);
  drawPond(g, S, 960, 540, 1 + 0.03 * u);
  bigPad(g, 330, 880, 230, 0.5, 'dusk', { sq: 0.3, seed: 5 });
  frog(g, 250, 868, 1.1, { who: 'hob', look: [0.6, -0.9], blink: blinkAt(tt, 1), tint: TOD.dusk.tint, line: P.inkCool }); frog(g, 420, 876, 1.1, { who: 'zig', look: [0.5, -0.9], blink: blinkAt(tt, 2), tint: TOD.dusk.tint, line: P.inkCool });
  reeds(g, t, 1700, 1980, 900, 9, 55, 'dusk', { h: 560 });
  g.restore();
  const h0 = seg(t, T0('j1') + 0.2, T0('j1') + 0.8), rows = [['j2', '1', '0.0811…', 0.1], ['j3', '100', '0.0000124…', 0.1], ['j4', '143,000,000', '0.000000000000000055…', 0.1]];
  band(g, 210, 52, 1710, 250, '#0e1430', 0.55 * h0, 3); band(g, 300, 290, 1700, 760, '#0e1430', 0.5 * h0, 4);
  mathRow(g, [F(1, '1·1²'), '+', F(1, '2·3²'), '+', F(1, '3·5²'), '+', '⋯', '=', F('π²', 4), '−', 'ln 4', '=', '1.0811067391…'], 960, 150, 64, { a: h0, cols: i => i > 7 ? GOLD : CREAM, edge: '#0b1026', edgeA: 0.7 });
  txt(g, 'terms added', 620, 346, 36, '#d9d2f0', h0, { italic: true, weight: 500 }); txt(g, 'gap left to the exact answer', 1210, 346, 36, '#d9d2f0', h0, { italic: true, weight: 500 });
  rows.forEach(([id, n, gap, f], i) => { const a = seg(t, said(id, f), said(id, f) + 0.4), a2 = seg(t, said(id, 0.5), said(id, 0.5) + 0.4), y = 440 + i * 100;
    txt(g, n, 620, y, 60, CREAM, a, { edge: '#0b1026' }); g.save(); g.translate(1210, y); g.scale(pop(a2), pop(a2)); txt(g, gap, 0, 0, i === 2 ? 52 : 60, GOLD, a2, { edge: '#0b1026' }); g.restore(); });
  note(g, 'closer and closer to zero, but never zero', 1000, 724, 44, seg(t, T0('j5') + 0.2, T0('j5') + 0.8), { col: CREAM });
  fireflies(g, t, 14, 3, [60, 300, 1800, 560], seg(t, CUE.numbers, CUE.numbers + 2));
}, { in: { type: 'dissolve', dur: 1.2 } });

// ---------- 12. The monster: anything we do not know well. Show every step, and it is only a small shaggy heap. ----------
const STONES = [[700, 866, 'addition'], [880, 846, 'fractions'], [1060, 866, 'algebra'], [1240, 846, 'infinity']];
const MONHOPS = (() => { const pts = [[470, 852]].concat(STONES.map(s => [s[0], s[1] - 16])), hops = []; for (let i = 0; i < 4; i++) { const h = mkHop(said('k3', 0.12) + i * 0.95, pts[i][0], pts[i + 1][0], 0.5, 120); h.y0 = pts[i][1]; h.y1 = pts[i + 1][1]; hops.push(h); } return hops; })();
shot('monster', CUE.monster, CUE.lost, () => pondScene('dusk', 1000, { pads: 6 }), (g, local, t, S) => {
  const tt = on2(t), u = seg(t, CUE.monster, CUE.lost);
  drawPond(g, S, 960 + 20 * u, 540, 1.02);
  const rise = E.out3(seg(tt, said('k1', 0.5), said('k1', 0.5) + 1.2)), calm = E.io2(seg(tt, said('k2', 0.62), T0('k3') + 2.2)), sc = lerp(1.55, 0.8, calm);
  reeds(g, t, 1300, 1900, 880, 16, 65, 'dusk', { h: 620 });
  g.save(); g.beginPath(); g.rect(900, -200, 1300, 1092); g.clip(); monster(g, 1560, 890 + 620 * (1 - rise), sc, { calm, t, blink: blinkAt(tt, 7) && calm > 0.8, look: -1, sym: 1 }); g.restore();
  reeds(g, t, 1250, 1950, 960, 12, 66, 'dusk', { h: 300, cat: 0 });
  // the stepping stones, each a thing already known
  STONES.forEach(([x, y, nm], i) => { const a = seg(tt, said('k2', 0.62) + i * 0.32, said('k2', 0.62) + i * 0.32 + 0.35); if (a <= 0) return; g.save(); g.globalAlpha = a;
    cels(g, rough(catmull([[x - 78, y], [x - 50, y - 26], [x + 44, y - 28], [x + 80, y - 4], [x + 50, y + 16], [x - 48, y + 16]], true, 5), 2, i + 3, 10), { base: '#8a86a8', sh: '#4f4c74', sw: 9, rim: '#d9c8e8', rw: 3, rimA: 0.7, L: LIGHT, line: P.inkCool, lw: 2.8, seed: i }); g.restore();
    txt(g, nm, x, y - 150 - (i % 2) * 46, 38, CREAM, a, { italic: true, edge: '#0b1026', edgeA: 0.8 }); });
  bigPad(g, 380, 866, 240, 0.5, 'dusk', { sq: 0.3, seed: 6 });
  const fear = rise * (1 - calm), hp = hopSeq(tt, MONHOPS), hh = MONHOPS[Math.max(0, hp.i)], zy = hp.i < 0 ? 852 : hp.air ? lerp(hh.y0, hh.y1, (hp.x - hh.x0) / (hh.x1 - hh.x0)) : hh.y1;
  frog(g, 290, 858, 1.05, { who: 'hob', look: [0.9, -0.5], sq: 0.5 * fear, blink: blinkAt(tt, 1), tint: TOD.dusk.tint, line: P.inkCool, mouth: fear > 0.6 ? 0.4 : 0, smile: 0.2 + 0.5 * calm });
  frog(g, hp.x, zy + hp.y, 1.05, { who: 'zig', look: [0.9, -0.6 + 0.4 * calm], sq: Math.max(hp.sq, 0.5 * fear * (hp.i < 0 ? 1 : 0)), ext: hp.ext, lean: hp.lean, blink: blinkAt(tt, 2) && !hp.air, tint: TOD.dusk.tint, line: P.inkCool, smile: 0.2 + 0.6 * calm });
  g.restore();
  fireflies(g, t, 8, 5, [100, 250, 1100, 500], calm);
  note(g, 'a monster: anything we do not know well', 700, 180, 48, seg(t, said('k1', 0.5), said('k1', 0.5) + 0.5) * (1 - seg(t, T0('k2') + 1.2, T0('k2') + 1.7)), {});
  note(g, 'show every step', 700, 180, 52, seg(t, said('k2', 0.62), said('k2', 0.62) + 0.5) * (1 - seg(t, T0('k4') - 0.5, T0('k4'))), { col: GOLD });
  const p = seg(t, T0('k4'), T0('k4') + 0.4);
  caption(g, 'Get confused. Get frustrated.', { x: 700, y: 170, size: 58, weight: 600, a: p }); caption(g, 'But please, don’t panic.', { x: 700, y: 250, size: 58, weight: 600, col: GOLD, a: seg(t, said('k4', 0.55), said('k4', 0.55) + 0.4) });
}, { in: { type: 'dissolve', dur: 1.2 } });

// ---------- 13. Lost and found. Pages drift down and bury a pearl; a few well-chosen words on a tag bring it back. ----------
const PAGES = (() => { const r = RNG(131), o = [], t0 = said('l1', 0.45), t1 = T1('l2') - 0.6; for (let i = 0; i < 30; i++) { const k = i / 29; o.push({ t: lerp(t0, t1, k * k * 0.5 + k * 0.5), x: i > 6 && i % 3 === 0 ? 960 + (r() - 0.5) * 60 : 960 + (r() - 0.5) * 520 * (1 - 0.3 * k), y: i > 6 && i % 3 === 0 ? 770 - r() * 30 - k * 40 : 806 - k * 150 - r() * 26, rot: (r() - 0.5) * 1.3, from: 960 + (r() - 0.5) * 1700, s: 0.62 + r() * 0.2 }); } return o; })();
shot('lost', CUE.lost, CUE.end, () => pondScene('night', 1100, { stars: true, moon: [1560, 120], pads: 8 }), (g, local, t, S) => {
  const tt = on2(t), u = seg(t, CUE.lost, CUE.end), found = E.io2(seg(tt, said('l3', 0.5), said('l3', 0.5) + 1.4));
  drawPond(g, S, 960, 540 + 10 * u, 1.02 + 0.03 * u);
  reeds(g, t, -60, 260, 900, 9, 75, 'night', { h: 560 }); reeds(g, t, 1700, 2000, 900, 8, 76, 'night', { h: 500 });
  // a flat rock, and on it an open shell with its pearl
  cels(g, rough(catmull([[560, 850], [640, 800], [960, 786], [1290, 800], [1370, 850], [1250, 884], [680, 884]], true, 6), 3, 5, 14), { base: '#3a4670', sh: '#1c2444', sw: 16, rim: '#8a9ad0', rw: 4, rimA: 0.6, L: LIGHT, line: P.inkCool, lw: 3.2, seed: 5 });
  const landed = PAGES.filter(p => tt > p.t + 1.6).length, bury = landed / PAGES.length, py = lerp(770, 560, found), glow = Math.max(1 - bury * 0.95, found);
  const pearl = yy => { glowDot(g, 960, yy, 300, '#fff4d0', 0.5 * glow); cels(g, catmull([[900, yy + 22], [912, yy + 6], [960, yy + 14], [1008, yy + 6], [1020, yy + 22], [960, yy + 40]], true, 5), { base: '#c9b8d8', sh: '#7a6a9a', sw: 6, L: LIGHT, line: P.inkCool, lw: 2.4, seed: 3 }); cels(g, ring(960, yy, 22, 22, 22), { base: '#fffaf0', sh: '#e6d6c4', sw: 6, L: LIGHT, line: P.inkCool, lw: 2, seed: 4 }); fillPts(g, ring(953, yy - 8, 6, 5, 8), '#ffffff'); };
  if (found <= 0) pearl(770);
  // the pages
  PAGES.forEach((p, i) => { const k = seg(tt, p.t, p.t + 1.6); if (k <= 0) return; const fl = 1 - k, x = lerp(p.from, p.x, E.out2(k)) + 60 * Math.sin(k * 8 + i) * fl, y = lerp(-160 - 40 * (i % 3), p.y, E.in2(k) * 0.5 + k * 0.5), slide = found * (i % 2 ? 1 : -1) * (140 + 12 * (i % 5)) * (p.y < 760 ? 1 : 0.2);
    g.save(); g.translate(x + slide, y + found * 30 * (p.y < 760 ? 1 : 0)); g.scale(1, 0.4 + 0.6 * fl); pageP(g, 0, 0, p.rot + 0.5 * Math.sin(k * 8 + i) * fl, p.s, ['#24346c', 0.42]); g.restore(); });
  if (found > 0) pearl(py);
  // the tag: a few well-chosen words tied to the pearl
  const tg = seg(tt, said('l3', 0.12), said('l3', 0.12) + 0.6);
  if (tg > 0) { const tx = 1150, ty = lerp(640, 470, E.out3(tg)) - 60 * found; ink(g, catmull([[980, py - 6], [1040, (py + ty) / 2 + 30], [tx - 150, ty + 20]], false, 6), 3.5, { col: css('#d9c9a8'), t0: 0.05, t1: 0.05, min: 0.6 });
    g.save(); g.globalAlpha = tg; cels(g, rough(catmull([[tx - 170, ty], [tx - 140, ty - 44], [tx + 330, ty - 44], [tx + 330, ty + 44], [tx - 140, ty + 44]], true, 3), 1.2, 4, 12), { base: '#f6ecd0', sh: '#cdbf9a', sw: 6, L: LIGHT, line: P.inkCool, lw: 2.6, seed: 8 }); g.restore();
    txt(g, 'a title that says it all', tx + 96, ty, 36, INKC, tg, { italic: true }); }
  const zx = 640, hx2 = 1290;
  frog(g, zx, 800, 1.1, { who: 'zig', look: [0.9, found > 0.3 ? -0.7 : 0.4 - 0.9 * seg(tt, PAGES[0].t, PAGES[0].t + 1)], arm: found, blink: blinkAt(tt, 2), tint: TOD.night.tint, line: P.inkCool, smile: 0.1 + 0.8 * found, sq: 0.2 * bury * (1 - found) });
  frog(g, hx2, 806, 1.1, { who: 'hob', flip: true, look: [0.9, found > 0.3 ? -0.7 : -0.6 * seg(tt, PAGES[0].t, PAGES[0].t + 1)], blink: blinkAt(tt, 1), tint: TOD.night.tint, line: P.inkCool, smile: 0.1 + 0.8 * found, mouth: found > 0.6 ? 0.4 : 0 });
  g.restore();
  fireflies(g, t, 10, 9, [100, 250, 1700, 500], 0.4 + 0.6 * found);
  note(g, 'lost, or just too hard to find', 960, 170, 48, seg(t, said('l2', 0.45), said('l2', 0.45) + 0.5) * (1 - seg(t, T0('l3') - 0.2, T0('l3') + 0.3)), {});
  note(g, 'fewer, carefully chosen words', 960, 170, 50, seg(t, said('l3', 0.12), said('l3', 0.12) + 0.5), { col: GOLD });
}, { in: { type: 'dissolve', dur: 1.2 } });

// ---------- 14. Night on the log. Both frogs at the spot, the zig-zag glowing, the wall beyond. ----------
shot('end', CUE.end, DUR, () => lineScene('night', 400, Object.assign({}, ALT, { far: { stars: true, moon: [1500, 110] } })), (g, local, t, S) => {
  const tt = on2(t), u = E.io2(seg(t, CUE.end, DUR)), title = seg(t, T1('m1') + 0.6, T1('m1') + 1.6);
  drawLine(g, S, lerp(1040, 1000, u), lerp(520, 540, u), lerp(1.12, 1.0, u));
  altTicks(g);
  const lit = seg(tt, T0('m1') - 0.2, T0('m1') + 2.5);
  for (let n = 1; n <= 22; n++) { const a = clamp(lit * 22 - (n - 1)) * (0.75 - 0.5 * title); if (a <= 0) continue; const x0 = ax(An(n - 1)), x1 = ax(An(n)), w = Math.abs(x1 - x0), fwd = n % 2 === 1;
    hopArc(g, x0, x1, fwd ? ALT.y + 2 : ALT.y + ALT.th + 10, fwd ? clamp(w * 0.42, 14, 250) : clamp(w * 0.3, 8, 170), 1, fwd ? '#ffb070' : '#a8dcf8', { a, w: n < 7 ? 5 : 3.5, down: !fwd }); }
  wallP(g, ax(WALL), ALT.y + 4, 1, 1 - title); g.fillStyle = css('#141e44', 0.45); g.fillRect(ax(WALL) - 100, ALT.y - 232, 200, 236);
  lnFlag(g, 1, t, { dark: true });
  const sway = Math.sin(t * 0.8) * 0.03;
  frog(g, ax(An(22)) - 20, ALT.y + 6, 1.15, { who: 'zig', look: [0.6, -0.7], blink: blinkAt(tt, 2), tint: TOD.night.tint, line: P.inkCool, smile: 0.8, lean: sway });
  frog(g, ax(LN2) + 250, ALT.y + 6, 1.15, { who: 'hob', flip: true, look: [0.6, -0.7], blink: blinkAt(tt, 1), tint: TOD.night.tint, line: P.inkCool, smile: 0.8, puff: 0.5 * Math.max(0, Math.sin(t * 2.4)) * seg(t, T1('m1'), T1('m1') + 0.5) });
  g.restore();
  g.save(); layer(g, 1000, 540, 1, 1.25); reeds(g, t, -160, 120, 1070, 9, 85, 'night', { h: 540 }); g.restore();
  fireflies(g, t, 16, 11, [100, 200, 1700, 600], 1);
  sumRow(g, ['1', '−', F(1, 2), '+', F(1, 3), '−', F(1, 4), '+', '⋯', '=', 'ln 2'], 130, 84, { dark: true, a: seg(t, T0('m1') + 0.3, T0('m1') + 1.0) * (1 - title), cols: i => i > 8 ? GOLD : CREAM });
}, { in: { type: 'dissolve', dur: 1.4 } });
