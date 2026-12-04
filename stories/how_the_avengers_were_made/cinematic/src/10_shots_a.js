// ================= How the Avengers Were Made: scenes 1 to 6 =================
const IDS = ['newsstand', 'office', 'heroes', 'deadline', 'issue1', 'ice', 'changing', 'hard', 'cinema', 'premiere', 'endgame', 'end'];
const until = id => { const n = IDS[IDS.indexOf(id) + 1]; return n ? CUE[n] : DUR; };
const LABELS = [['newsstand', 'New York, 1961', 'Twelve cents a comic'], ['office', 'Stan Lee and Jack Kirby', 'A writer and an artist'], ['heroes', '1962 and 1963', 'Five new heroes'], ['deadline', '1963', 'A late comic and a waiting printer'],
  ['issue1', 'Summer 1963', 'The first issue'], ['ice', '1964', 'A hero from 1941 comes back'], ['changing', '1965 onwards', 'The team that always changes'], ['hard', '1996', 'Marvel goes bankrupt'], ['cinema', '2008', 'Marvel makes its own films'], ['premiere', '2012', 'The film'], ['endgame', '2019', 'The biggest film in the world']];
function overlay(g, t) {
  for (const [id, title, sub] of LABELS) { const a = Math.min(seg(t, CUE[id] + 0.5, CUE[id] + 1.1), 1 - seg(t, until(id) - 0.9, until(id) - 0.4)); if (a <= 0) continue;
    caption(g, title, { x: 96, y: 124, align: 'left', size: 56, weight: 600, a }); caption(g, sub, { x: 99, y: 170, align: 'left', size: 30, italic: true, a: a * 0.92 }); }
  const e = seg(t, CUE['end-say1'] + 4.6, CUE['end-say1'] + 5.6);
  if (e > 0) { g.fillStyle = css('#14121a', 0.55 * e); g.fillRect(0, 0, W, H); caption(g, 'How the Avengers Were Made', { y: 420, size: 88, weight: 600, a: e }); caption(g, 'a true story of comics and films', { y: 482, size: 36, italic: true, a: e * 0.9 });
    caption(g, 'An unofficial history. The Avengers and their characters belong to Marvel.', { y: 640, size: 32, a: e }); }
}
const big = (g, t, id, text, sub, from = 0.4) => { const a = seg(t, CUE[id] + from, CUE[id] + from + 0.5) * (1 - seg(t, until(id) - 0.9, until(id) - 0.4)); caption(g, text, { x: 1790, y: 150, align: 'right', size: 88, weight: 600, a }); if (sub) caption(g, sub, { x: 1790, y: 194, align: 'right', size: 32, italic: true, a: a * 0.92 }); };

// ---------- 1. A street newsstand. Rows of bright covers; a child comes up with a coin and picks one. ----------
shot('newsstand', CUE.newsstand, CUE.office, () => { const r = RNG(11); return { back: makePlate(-80, -60, 2240, 1200, 1.2, g => {
  paintRegion(g, [[-80, -60], [2160, -60], [2160, 900], [-80, 900]], '#a8644a', r, { size: 18, dens: 2, stretch: 3, a: 0.3, cols: ['#a8644a', '#b87458', '#98563e'] });
  for (let y = -40; y < 900; y += 44) ink(g, [[-80, y], [2160, y]], 2, { col: css('#7a4632'), a: 0.4, t0: 0, t1: 0, min: 0.9, seed: y });
  for (const x of [80, 1640]) { slab(g, x, 100, x + 240, 520, '#3f4f5f', '#2a3642', { sw: 8, seed: x }); fillPts(g, rectP(x + 16, 116, x + 224, 504), css('#8fb0c4', 0.8)); }
  paintRegion(g, [[-80, 900], [2160, 900], [2160, 1140], [-80, 1140]], '#8a8a86', r, { size: 18, dens: 2, stretch: 6, a: 0.3, cols: ['#8a8a86', '#9a9a94', '#7a7a76'] });
  slab(g, 620, 300, 1560, 900, '#3f6a4f', '#2a4a36', { sw: 14, seed: 3 }); for (let i = 0; i < 12; i++) fillPts(g, [[590 + i * 84, 300], [674 + i * 84, 300], [660 + i * 84, 372], [576 + i * 84, 372]], css(i % 2 ? '#f6efd8' : '#c8473c'));
  fillPts(g, rectP(660, 400, 1520, 860), css('#2a2a26')); for (let k = 0; k < 3; k++) for (let i = 0; i < 9; i++) comic(g, 676 + i * 93, 416 + k * 146, 80, 126, k * 9 + i + 1);
  paperOver(g, 2240, 1200, 0.3); }) }; }, (g, local, t, S) => {
  const tt = on2(t), D = CUE.office - CUE.newsstand, u = local / D, a = seg(tt, CUE.newsstand + 0.4, CUE.newsstand + 5), pick = E.io2(seg(tt, CUE.newsstand + 6, CUE.newsstand + 7.2)), w = a < 1 ? walk(tt) : { stride: 0, bob: 0 };
  g.save(); cam(g, lerp(900, 1040, E.io2(u)), lerp(560, 600, E.io2(u)), lerp(1.0, 1.14, E.io2(u))); plateDraw(g, S.back);
  const x = lerp(-120, 560, a), h = person(g, x, 1030, 0.72, Object.assign({ who: 'child', reachR: a >= 1 ? [lerp(640, 716, Math.sin(Math.PI * Math.min(1, pick * 1.3)) ), lerp(800, 760, pick)] : undefined, look: [0.9, -0.5], brow: 0.6, smile: 0.5 + 0.4 * pick, blink: blinkAt(tt, 2) }, w));
  if (pick > 0.6) comic(g, h.R[0] - 10, h.R[1] - 100, 80, 126, 19);
  g.restore(); big(g, t, 'newsstand', '12¢', 'the price of a comic', 2.0);
});

// ---------- 2. The office. Stan acts the story out with his arms; Jack is already drawing it. ----------
const BOARD = [[[1560, 700], [1600, 600], [1640, 520], [1650, 470]], [[1650, 470], [1700, 520], [1720, 600], [1740, 700]], [[1610, 540], [1560, 500], [1530, 440]], [[1690, 540], [1750, 500], [1790, 450]], [[1630, 460], [1650, 430], [1672, 460], [1650, 480], [1630, 460]], [[1500, 690], [1560, 660], [1640, 690], [1740, 664], [1800, 690]]];
function office(g, t, tt, S, o = {}) {
  plateDraw(g, S.back);
  const pr = (o.draw ?? 1) * BOARD.length; BOARD.forEach((ln, i) => sketch(g, ln, 5, pr - i));
  const cur = Math.min(BOARD.length - 1, Math.floor(pr)), d = densify(BOARD[cur], false, 8), tip = pr >= BOARD.length ? [1560, 640] : d[Math.min(d.length - 1, Math.floor(d.length * (pr - cur)))];
  person(g, o.sx ?? 660, 1020, 1.1, Object.assign({ who: 'stan', armR: [-0.5 + 0.5 * Math.sin(tt * 3.1), -1.2 + 0.5 * Math.sin(tt * 4.3)], armL: [3.6 + 0.4 * Math.sin(tt * 2.7), 4.2 + 0.4 * Math.sin(tt * 3.9)], look: [0.8, -0.2], brow: 0.6, smile: 0.8, mouth: 0.4 * Math.max(0, Math.sin(tt * 9)), bob: -5 * Math.abs(Math.sin(tt * 2.5)), blink: blinkAt(tt, 2) }, o.stan));
  person(g, 1330, 1020, 1.02, { who: 'jack', reachR: [tip[0] - 10, tip[1] + 8], armL: [1.9, 1.5], tilt: 0.06, look: [0.9, -0.2], brow: 0.2, smile: 0.3, blink: blinkAt(tt, 5) });
}
shot('office', CUE.office, CUE.heroes, () => ({ back: officePlate(21) }), (g, local, t, S) => {
  const tt = on2(t), D = CUE.heroes - CUE.office, u = local / D;
  g.save(); cam(g, lerp(900, 1060, E.io2(u)), lerp(540, 560, E.io2(u)), lerp(1.0, 1.1, E.io2(u))); office(g, t, tt, S, { draw: seg(tt, CUE.office + 1.5, CUE.heroes - 1.5) }); g.restore();
  motes(g, t, 20, 5, [700, 150, 600, 500], '#fff2d4', 0.3);
}, { in: { type: 'dissolve', dur: 0.8 } });

// ---------- 3. The wall of new pages. Five heroes, each only a shape, pinned up as the narrator names them. ----------
const HERO_NOTE = ['an iron suit', 'a god of thunder', 'a green giant', 'ant-sized', 'wings'], HERO_AT = [0.30, 0.44, 0.57, 0.70, 0.88];
shot('heroes', CUE.heroes, CUE.deadline, () => ({ back: wallPlate(31) }), (g, local, t, S) => {
  const tt = on2(t), D = CUE.deadline - CUE.heroes, u = local / D, L = LINE('heroes-say1');
  g.save(); cam(g, 960, 540, lerp(1.0, 1.05, u)); plateDraw(g, S.back);
  FIVE.forEach((kd, i) => { const at = L.t + L.d * HERO_AT[i], a = E.out3(seg(tt, at - 0.3, at + 0.2)); if (a <= 0) return; const x = 260 + i * 350, y = 520 - 60 * (1 - a);
    page(g, x, y, 290, 420, (i - 2) * 0.02, i + 3); silo(g, x, y + 170, 1.45, kd, i === 2 ? '#2f5a34' : '#22202a', seg(tt, at, at + 0.4)); caption(g, HERO_NOTE[i], { x, y: 820, size: 34, italic: true, a: seg(tt, at + 0.1, at + 0.5) }); });
  g.restore();
}, { in: { type: 'dissolve', dur: 0.8 } });

// ---------- 4. The deadline. The clock races; then the five pages slide together into one cover. ----------
shot('deadline', CUE.deadline, CUE.issue1, () => ({ back: wallPlate(31) }), (g, local, t, S) => {
  const tt = on2(t), D = CUE.issue1 - CUE.deadline, u = local / D, k = E.io2(seg(tt, CUE['deadline-say2'] + 1.6, CUE['deadline-say2'] + 3.4)), done = seg(k, 0.92, 1), sp = 1 - seg(tt, CUE['deadline-say2'] + 1.6, CUE['deadline-say2'] + 3);
  g.save(); cam(g, 960, lerp(500, 540, E.io2(u)), lerp(1.05, 1.0, u)); plateDraw(g, S.back);
  const c = [960, 150], R = 92; fillPts(g, ring(c[0] + 6, c[1] + 8, R, R, 30), css('#000000', 0.2 * (1 - done))); if (done < 1) { cels(g, ring(c[0], c[1], R, R, 30), { base: '#f6efd8', sh: '#cfc6b0', sw: 8, rim: '#ffffff', rw: 3, L: LIGHT, line: P.ink, lw: 4, seed: 2 });
    for (let i = 0; i < 12; i++) fillPts(g, ring(c[0] + Math.cos(i * TAU / 12) * R * 0.82, c[1] + Math.sin(i * TAU / 12) * R * 0.82, 4, 4, 6), css(P.ink)); const ang = tt * 5 * sp + (tt - CUE.deadline) * 0.3;
    ink(g, [c, pol(c, ang, R * 0.72)], 5, { col: P.ink, t0: 0, t1: 0.3, min: 0.6 }); ink(g, [c, pol(c, ang / 12 - 1, R * 0.5)], 7, { col: P.ink, t0: 0, t1: 0.3, min: 0.6 }); }
  FIVE.forEach((kd, i) => { const x = lerp(260 + i * 350, 960 + (i - 2) * 14, k), y = lerp(560, 600, k) + 10 * Math.sin(tt * 9 + i) * sp * (1 - k); if (done < 1) { page(g, x, y, 290, 420, lerp((i - 2) * 0.02, (i - 2) * 0.05, k), i + 3); silo(g, x, y + 170, 1.45, kd, i === 2 ? '#2f5a34' : '#22202a'); } });
  if (done > 0) { glow(g, 960, 600, 700, '#fff6d8', 0.6 * done * (1 - seg(tt, CUE['deadline-say2'] + 4.2, CUE.issue1))); bigCover(g, 960, 600, 420 * (0.9 + 0.1 * E.out3(done))); }
  g.restore();
}, { in: { type: 'dissolve', dur: 0.6 } });

// ---------- 5. The first issue, big, with the child from the newsstand reading it. The winged shape lights up when she names the team. ----------
shot('issue1', CUE.issue1, CUE.ice, () => ({ back: wallPlate(51, '#3f5f7a') }), (g, local, t, S) => {
  const tt = on2(t), D = CUE.ice - CUE.issue1, u = local / D, L = LINE('issue1-say2'), nm = tt > L.t + L.d * 0.62;
  g.save(); cam(g, lerp(960, 1000, E.io2(u)), 540, lerp(1.0, 1.08, E.io2(u))); plateDraw(g, S.back);
  glow(g, 1180, 540, 760, '#fff6d8', 0.35); bigCover(g, 1180, 540, 520, { pulse: nm ? 4 : -1, t: tt });
  for (let i = 0; i < 10; i++) { const a = (tt * 0.5 + hash(i, 3)) % 1, an = hash(i, 4) * TAU; fillPts(g, ring(1180 + Math.cos(an) * (300 + a * 260), 540 + Math.sin(an) * (380 + a * 200), 5 * (1 - a), 5 * (1 - a), 6), css('#fff6d8', 0.8 * (1 - a))); }
  const h = person(g, 520, 1020, 0.9, { who: 'child', armR: [0.2, -0.9], armL: [2.9, 4.0], look: [0.3, 0.6], brow: 0.7, smile: 0.9, mouth: nm ? 0.4 : 0, bob: -8 * Math.abs(Math.sin(tt * 2.2)) * (nm ? 1 : 0.3), blink: blinkAt(tt, 2) });
  comic(g, 480, 690, 110, 160, 21);
  g.restore();
}, { in: { type: 'dissolve', dur: 0.8 } });

// ---------- 6. The ice. A shape is frozen in a great block; light grows inside it and the ice cracks. ----------
const CRACKS = [[[960, 300], [930, 420], [980, 520], [940, 640]], [[980, 520], [1060, 560], [1100, 660]], [[930, 420], [840, 460], [800, 560]], [[940, 640], [900, 740], [930, 820]], [[1060, 560], [1130, 520], [1180, 430]]];
shot('ice', CUE.ice, CUE.changing, () => { const r = RNG(61); return { back: makePlate(-80, -60, 2240, 1200, 1.2, g => { g.save(); g.translate(-80, -60); paintSky(g, 2240, 1000, [[0, '#0e1838'], [500, '#1f3a6a'], [900, '#5f8ab0']], r, { n: 1500, var: 6 }); g.restore();
  for (let i = 0; i < 200; i++) fillPts(g, ring(-80 + r() * 2240, -60 + r() * 600, 0.8 + r() * 2, 0.8 + r() * 2, 6), css('#f6f1dc', 0.3 + 0.7 * r()));
  for (let i = 0; i < 9; i++) { const x = -80 + i * 260 + r() * 80, h = 120 + r() * 200; paintRegion(g, [[x, 860], [x + 60 + r() * 60, 860 - h], [x + 200, 860 - h * 0.6], [x + 300, 860]], '#b9d2e4', r, { size: 14, dens: 2, a: 0.3, cols: ['#b9d2e4', '#d9e8f2', '#8fb0cc'] }); }
  paintRegion(g, [[-80, 850], [2160, 850], [2160, 1140], [-80, 1140]], '#d9e8f2', r, { size: 18, dens: 2, stretch: 5, a: 0.3, colAt: (x, y, rr) => jit(stopsAt([[850, '#eef4f8'], [1140, '#9fbcd4']], y), rr, 8) }); paperOver(g, 2240, 1200, 0.3); }) }; }, (g, local, t, S) => {
  const tt = on2(t), D = CUE.changing - CUE.ice, u = local / D, L = LINE('ice-say1'), wake = seg(tt, L.t + L.d * 0.45, L.t + L.d * 0.95);
  g.save(); cam(g, 960, lerp(600, 560, E.io2(u)), lerp(1.0, 1.2, E.io2(u))); plateDraw(g, S.back);
  for (let i = 0; i < 3; i++) { const band = []; for (let x = -100; x <= 2100; x += 60) band.push([x, 180 + i * 60 + 50 * Math.sin(x / 300 + t * 0.4 + i * 2)]); ink(g, band, 40, { col: css(['#6fe0b0', '#7fc4e8', '#b08ae0'][i]), a: 0.14, t0: 0.3, t1: 0.3, min: 0.3, seed: i }); }
  glow(g, 970, 600, 520, '#dff6ff', 0.25 + 0.6 * wake);
  const block = rough(catmull([[720, 900], [700, 520], [790, 290], [960, 240], [1150, 300], [1230, 540], [1210, 900]], true, 5), 2, 7, 30);
  silo(g, 965, 850, 2.2, 'man', '#1c2a44', 0.9);
  cels(g, block, { base: '#bfe0f2', sh: '#8fbcd8', sw: 26, rim: '#f2fbff', rw: 8, L: LIGHT, line: P.ink, lw: 4, seed: 3, a: 0.5 }); g.save(); g.globalAlpha = 0.5; fillPts(g, block, css('#cfe8f6')); g.restore(); silo(g, 965, 850, 2.2, 'man', '#1c2a44', 0.55);
  for (const [a, b] of [[[780, 420], [820, 760]], [[1100, 360], [1150, 700]]]) ink(g, [a, b], 14, { col: css('#ffffff'), a: 0.5, t0: 0.3, t1: 0.6, min: 0.3 });
  CRACKS.forEach((c, i) => sketch(g, c, 5, wake * CRACKS.length - i, '#ffffff'));
  g.restore(); const a = seg(t, CUE.ice + 0.5, CUE.ice + 1) * (1 - seg(t, CUE.changing - 0.9, CUE.changing - 0.4)); caption(g, wake > 0.5 ? '1964' : '1941', { x: 1790, y: 150, align: 'right', size: 88, weight: 600, a }); caption(g, wake > 0.5 ? 'found again' : 'first drawn', { x: 1790, y: 194, align: 'right', size: 32, italic: true, a: a * 0.92 });
}, { in: { type: 'dissolve', dur: 1.0 } });
