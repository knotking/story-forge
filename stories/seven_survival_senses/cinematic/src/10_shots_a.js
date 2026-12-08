// ================= Seven Survival Senses: shots 1 to 4 (the forest edge, the seven senses, the forest floor, the picture on the screen) =================
const NL = { why: LN('Why do we'), idea: LN('This paper starts'), lists: LN('It lists seven'), s1: LN('Sight, and'), s2: LN('Smell, and'), s3: LN('And touch'), s4: LN('Then two more'), s5: LN('And body awareness'),
  change: LN('For a living thing'), same: LN('What looks the same'), prop: LN('So the paper proposes'), pred: LN('Predators'), two: LN('The paper reports'), first: LN('In the first'), asked: LN('Then they are asked'),
  some: LN('Some see it'), nobody: LN('And so far'), second: LN('In the second'), took: LN('You took'), minority: LN('A small minority'), prompt: LN('Then comes a prompt'), prelim: LN('The paper calls these'),
  eyes: LN('Eyesight'), reading: LN('Its reading'), matter: LN('Why does it matter'), ready: LN('We are ready'), thrive: LN('To thrive'), years: LN('That means'), practise: LN('The paper suggests'),
  ends: LN('It ends'), argues: LN('The paper argues'), check: LN('What we can check'), calls: LN('The paper calls this'), concl: LN('It concludes'), last: LN('Differences are easy') };
const GRN = ['#2f5a3c', '#4a7a48', '#6f9e56', '#9cc470'], GRNd = ['#1f3f2e', '#2f5a3c', '#4a7a48', '#78a85a'], GRNw = ['#3f5f3a', '#5f8446', '#8aa85a', '#b9cf7a'];
function overlay(g, t) {
  // the opening title
  const oe = Math.min(7.6, said(NL.idea, 0.1) - 0.2), o = Math.min(seg(t, 0.3, 1.1), 1 - seg(t, oe - 0.8, oe));
  if (o > 0) { caption(g, 'Seven Survival Senses', { y: 230, size: 104, weight: 600, a: o }); caption(g, 'Why differences are easier to see than similarities', { y: 304, size: 42, italic: true, a: o * 0.95 }); }
  const c0 = said(NL.idea, 0.1), a = Math.min(seg(t, c0, c0 + 0.6), 1 - seg(t, CUE.seven - 1.0, CUE.seven - 0.4));
  if (a > 0) { caption(g, 'Ravi Kashyap, “Seven Survival Senses”', { x: 96, y: 118, align: 'left', size: 46, weight: 600, a }); caption(g, 'World Futures, 2021', { x: 99, y: 162, align: 'left', size: 30, italic: true, a: a * 0.92 }); }
  const e = seg(t, said(NL.last, 1) + 1.3, said(NL.last, 1) + 2.5);
  if (e > 0) { caption(g, 'Seven Survival Senses', { y: 566, size: 88, weight: 600, a: e }); caption(g, 'after the paper by Ravi Kashyap · World Futures, 2021', { y: 620, size: 32, italic: true, a: e * 0.92 }); }
}

// ---------- 1. The forest edge at dawn. A walker stops and takes the morning in. A slow push in. ----------
const DW = { x: 770, y: 894, s: 0.95 };
shot('dawn', CUE.dawn, CUE.seven, () => {
  const r = RNG(101);
  return { bg: makePlate(0, 0, W, H, 1.3, g => {
    paintSky(g, W, H, [[0, '#7e9fc4'], [330, '#b9cdd2'], [560, '#f3dfbc'], [720, '#f8cfa0'], [1080, '#f8cfa0']], r, {});
    for (let i = 0; i < 70; i++) dab(g, 300 + gauss(r) * 170, 650 + gauss(r) * 50, 200 + r() * 220, 20 + r() * 30, 0, '#fff3d0', 0.11, r);
    stratus(g, 640, 330, 900, 54, '#a99ab4', '#ffd9a8', r); stratus(g, 1380, 200, 700, 40, '#b4a8c0', '#ffe2b8', r); stratus(g, 250, 180, 420, 30, '#b9b0c6', '#ffe2b8', r);
    paintRegion(g, catmull([[-60, 700], [300, 640], [640, 668], [980, 622], [1300, 660], [1980, 630], [1980, 1140], [-60, 1140]], true, 6), '#98acb6', r, { size: 50, dens: 1.2, a: 0.25, cols: ['#98acb6', '#a8bac0', '#8a9eac'], stretch: 3 });
    hazeBand(g, 0, W, 700, 50, '#f6e2c0', 0.2, r);
    paintRegion(g, catmull([[-60, 770], [400, 716], [820, 748], [1200, 716], [1980, 760], [1980, 1140], [-60, 1140]], true, 6), '#7f9c86', r, { size: 44, dens: 1.3, a: 0.28, cols: ['#7f9c86', '#8fac8e', '#6f8c78'], stretch: 3 });
    for (let i = 0; i < 9; i++) tree(g, 60 + i * 110 + r() * 50, 760 + r() * 14, 70 + r() * 50, 7, GRN, r, { haze: '#b9cdd2', hazeAmt: 0.5, limbs: 3, roots: false });
    paintRegion(g, catmull([[-60, 812], [300, 792], [700, 814], [1100, 800], [1500, 828], [1980, 850], [1980, 1140], [-60, 1140]], true, 6), '#6f9150', r, { size: 36, dens: 1.6, a: 0.3, cols: ['#6f9150', '#86a85c', '#5c7c44', '#94b266'], stretch: 3 });
    paintRegion(g, catmull([[170, 1110], [430, 962], [770, 884], [1090, 826], [1150, 834], [910, 906], [700, 1000], [640, 1110]], true, 5), '#cfbb8c', r, { size: 26, dens: 1.6, a: 0.3, cols: ['#cfbb8c', '#dccb9e', '#b9a474'], stretch: 3, edge: 3, edgeCol: '#8a9a5a', edgeA: 0.4 });
    tree(g, 1215, 818, 400, 34, GRNw, r, { haze: '#c8d4d0', hazeAmt: 0.22 }); tree(g, 1440, 846, 580, 52, GRN, r, {}); tree(g, 1905, 900, 760, 74, GRNd, r, { lean: -0.03 }); tree(g, 1690, 868, 660, 62, GRNd, r, { lean: -0.05 });
    for (let i = 0; i < 150; i++) { const x = r() * W, y = 830 + r() * 240; dab(g, x, y, 7 + r() * 6, 5 + r() * 3, r() * 3, r() < 0.5 ? '#f4e6a0' : r() < 0.5 ? '#f0f0e0' : '#e8a8a0', 0.8, r); }
    cels(g, rough(catmull([[1010, 912], [1030, 872], [1080, 862], [1120, 884], [1128, 914]], true, 5), 2, 5, 9), { base: '#9a968c', sh: '#6e6a62', sw: 9, L: LIGHT, line: P.ink, lw: 2.4, seed: 4 });
    blades(g, 0, W, x => 1010 + 30 * Math.sin(x / 300), 260, r, ['#4a6a36', '#5c7c44', '#3f5a30'], 60);
    paperOver(g, W, H, 0.3);
  }) };
}, (g, local, t, S) => {
  const tt = on2(t), k = E.io2(seg(t, 0, CUE.seven));
  g.save(); cam(g, lerp(960, 850, k), lerp(540, 620, k), lerp(1.0, 1.24, k)); plateDraw(g, S.bg);
  for (let i = 0; i < 5; i++) { const bx = ((260 + i * 330 + t * (16 + 5 * hash(i, 2))) % 2100) - 90, by = 250 + 110 * hash(i, 3) + 12 * Math.sin(t * 0.7 + i), fl = Math.sin(tt * 9 + i * 2) * 7, sz = 12 + 6 * hash(i, 4);
    ink(g, catmull([[bx - sz, by - fl], [bx - sz * 0.4, by - 3], [bx, by + 2], [bx + sz * 0.4, by - 3], [bx + sz, by - fl]], false, 4), 3.2, { col: '#3a3a4a', a: 0.8, seed: i }); }
  grass(g, tt, 380, 1250, x => 884 + 0.02 * (x - 700), 46, 11, ['#4a6a36', '#6f9150', '#86a85c'], 34);
  const t0 = NAR(NL.why).t, t1 = NAR(NL.idea).t, look = kf(tt, [[t0 - 0.6, [-0.2, 0]], [t0 + 0.2, [-1, -0.3], E.out3], [t0 + 1.5, [-1, -0.3]], [t0 + 1.9, [1, -0.4], E.out3], [t1 - 0.3, [1, -0.4]], [t1 + 0.2, [0, 0], E.out3]]);
  const up = E.out3(seg(tt, t1 + 1.6, t1 + 2.2));
  walker(g, DW.x, DW.y, DW.s, { look, blink: blinkAt(tt, 1), bob: 1.6 * Math.sin(tt * 1.6), tilt: 0.05 * look[0] - 0.05 * up, wind: 0.5 + 0.4 * windAt(tt, DW.x), t: tt, smile: 0.4 + 0.4 * up, brow: 0.3 * up, eyes: up > 0.5 && tt < t1 + 3.6 ? 'closed' : '' });
  grass(g, tt, 300, 1300, x => 910 + 0.03 * (x - 700), 40, 17, ['#3f5a30', '#5c7c44', '#6f9150'], 44);
  g.restore();
  motes(g, t, 30, 5, [0, 200, W, 700], '#fff3d0', 0.35);
});

// ---------- 2. The seven senses. She tries each one as it is named; a paper disc for each hangs in the air above her. ----------
const SV = { x: 960, y: 1150, s: 2.0, mx: i => 225 + i * 245, my: 192, R: 80 };
const TS = (() => { const o = [said(NL.s1, 0.02), said(NL.s1, 0.62), said(NL.s2, 0.02), said(NL.s2, 0.62), said(NL.s3, 0.35), said(NL.s4, 0.52), said(NL.s5, 0.06)]; for (let i = 1; i < 7; i++) o[i] = Math.max(o[i], o[i - 1] + 0.9); return o; })();
shot('seven', CUE.seven, CUE.floor, () => {
  const r = RNG(202);
  return { bg: makePlate(0, 0, W, H, 1.2, g => {
    paintRegion(g, rectP(0, 0, W, H), '#a9c4a4', r, { size: 70, dens: 1.3, a: 0.25, cols: ['#a9c4a4', '#b9d0ae', '#98b698', '#c4d8b4'], ang: 1.57, angVar: 0.6, stretch: 3 });
    for (let i = 0; i < 9; i++) { const x = 40 + i * 228 + r() * 90, w = 28 + r() * 46, ln = (r() - 0.5) * 80; fillPts(g, rib(catmull([[x, -20], [x + ln * 0.4, 400], [x + ln, 980]], false, 6), 1, 0, 1, s => w * (0.8 + 0.5 * s)), css(i % 3 ? '#8faa92' : '#7f9c86', 0.75)); }
    for (let i = 0; i < 60; i++) dab(g, r() * W, 420 + r() * 420, 60 + r() * 90, 26 + r() * 30, r() * 3, jit(r() < 0.5 ? '#8fb088' : '#b4cc9c', r, 10), 0.3, r);
    crown(g, 150, 800, 330, 170, GRN, r, { haze: '#a9c4a4', hazeAmt: 0.25 }); crown(g, 1790, 780, 340, 190, GRNw, r, { haze: '#a9c4a4', hazeAmt: 0.2 }); crown(g, 520, 900, 200, 90, GRNw, r, { haze: '#a9c4a4', hazeAmt: 0.35, lumps: 6 }); crown(g, 1400, 905, 220, 90, GRN, r, { haze: '#a9c4a4', hazeAmt: 0.35, lumps: 6 });
    paintRegion(g, catmull([[-60, 930], [500, 950], [1000, 938], [1500, 955], [1980, 935], [1980, 1140], [-60, 1140]], true, 6), '#6f9150', r, { size: 36, dens: 1.6, a: 0.3, cols: ['#6f9150', '#86a85c', '#5c7c44'], stretch: 3 });
    g.save(); g.globalCompositeOperation = 'screen'; g.globalAlpha = 0.32; g.drawImage(rayFan(1500, 16, 5), -1700, -1800); g.restore();
    paperOver(g, W, H, 0.3);
  }) };
}, (g, local, t, S) => {
  const tt = on2(t), k = E.io2(seg(t, CUE.seven, CUE.floor));
  g.save(); cam(g, 960, 540 - 6 * k, 1 + 0.025 * k); plateDraw(g, S.bg);
  const idx = TS.reduce((a, ts, i) => tt >= ts - 0.1 ? i : a, -1), bl = i => E.out3(seg(tt, TS[i] - 0.2, TS[i] + 0.22));
  const POSE = [{ R: [1014, 482] }, { L: [876, 534] }, {}, { R: [980, 588] }, { R: [1236, 606] }, { L: [736, 660], R: [1184, 652] }, { R: [973, 552] }];
  let hl = [868, 884], hr = [1052, 884]; for (let i = 0; i < 7; i++) { hl = lerp3(hl, POSE[i].L || [868, 884], bl(i)); hr = lerp3(hr, POSE[i].R || [1052, 884], bl(i)); }
  const on = i => bl(i) * (i < 6 ? 1 - bl(i + 1) : 1), t0 = NAR(NL.lists).t;
  const look = idx < 0 ? kf(tt, [[t0, [0, 0]], [t0 + 0.4, [-1, -0.5], E.out3], [t0 + 1.3, [-1, -0.5]], [t0 + 1.7, [1, -0.6], E.out3]]) : idx === 0 ? [0.8, -0.6] : idx === 1 ? [-0.9, 0] : idx === 4 ? [1, -0.2] : [0, 0];
  // the leaf she touches
  const lf = seg(tt, TS[4] - 1.0, TS[4] + 0.1), gone = E.in2(seg(tt, TS[5] - 0.2, TS[5] + 0.9));
  if (lf > 0 && gone < 1) leafP(g, 1262 + 60 * Math.sin(lf * 5) * (1 - lf) + 80 * gone, lerp(330, 612, E.out2(lf)) + 620 * gone, 0.42, 0.7 + 0.6 * Math.sin(lf * 6) * (1 - lf) + gone * 2, 0);
  const H0 = walker(g, SV.x + 10 * on(5) * Math.sin(tt * 2.2), SV.y, SV.s, { reachL: hl, reachR: hr, bendR: idx === 4 ? -1 : 1, front: idx === 0 || idx === 1 || idx === 3 || idx === 6, look, blink: blinkAt(tt, 2), eyes: on(2) > 0.5 || on(6) > 0.5 ? 'closed' : '', tilt: -0.12 * on(1) - 0.07 * on(2) + 0.04 * on(5) * Math.sin(tt * 2.2), lean: 0.03 * on(5) * Math.sin(tt * 2.2),
    lift: on(5), brow: 0.6 * on(0) + 0.4 * on(4), mouth: 0.5 * on(3) * (0.5 + 0.5 * Math.sin(tt * 9)), smile: 0.5, wind: 0.3 + 0.3 * windAt(tt, 900), t: tt, bob: 2 * Math.sin(tt * 1.5) - 5 * on(2) * Math.max(0, Math.sin(tt * 5)) });
  if (on(3) > 0.3) cels(g, ring(H0.R[0] - 6, H0.R[1] - 16, 11, 11, 14), { base: '#c8553a', sh: '#983a28', sw: 3, L: LIGHT, line: P.ink, lw: 2, seed: 3 });
  // the seven discs
  for (let i = 0; i < 7; i++) {
    const x = SV.mx(i), y = SV.my + 5 * Math.sin(t * 0.8 + i * 1.3), pop = seg(t, TS[i] - 0.12, TS[i] + 0.4);
    inkLoop(g, ring(x, SV.my, SV.R, SV.R, 40), 2.2, { col: '#fff6e2', a: 0.4 * seg(t, t0 + 0.3 + i * 0.12, t0 + 0.8 + i * 0.12) * (1 - pop), seed: i });
    medal(g, i, x, y, SV.R, pop, on(i) * 0.9 + 0.1);
    SENSES[i].forEach((w, j) => caption(g, w, { x, y: 330 + j * 46, size: 40, weight: 600, a: seg(t, TS[i] + 0.1, TS[i] + 0.5) }));
  }
  g.restore();
  motes(g, t, 26, 9, [0, 380, W, 560], '#fff3d0', 0.3);
});

// ---------- 3. The forest floor. A wood mouse among mushrooms: the one that is different catches the eye; the ones that are the same feel safe. ----------
const FL = { sh: [[628, 742, 1.0], [806, 762, 0.82], [966, 748, 1.12], [1138, 758, 1.0], [1310, 744, 0.9], [1478, 764, 1.08]], odd: 3, eyes: [1500, 292] };
const FT = (() => { const o = { in: NAR(NL.change).t - 0.6, a: said(NL.change, 0.53) }; o.b = Math.max(said(NL.change, 0.79), o.a + 1.3); o.same = NAR(NL.same).t; o.d = said(NL.prop, 0.6); o.e = Math.max(said(NL.prop, 0.86), o.d + 1.4); return o; })();
shot('floor', CUE.floor, CUE.trunk, () => {
  const r = RNG(303);
  return { bg: makePlate(0, 0, W, H, 1.25, g => {
    paintRegion(g, rectP(0, 0, W, H), '#22362a', r, { size: 60, dens: 1.3, a: 0.3, cols: ['#22362a', '#2c4634', '#1a2a22', '#33503a'], angVar: 3 });
    for (let i = 0; i < 40; i++) dab(g, r() * W, r() * 420, 30 + r() * 50, 14 + r() * 14, r() * 3, jit('#7fa860', r, 20), 0.25, r);
    crown(g, 280, 300, 420, 230, GRNd, r, {}); crown(g, 900, 200, 460, 200, GRNd, r, { lumps: 10 }); crown(g, 1800, 420, 260, 220, GRNd, r, {});
    paintRegion(g, rough(ring(FL.eyes[0], FL.eyes[1], 250, 150, 30), 14, 5, 20), '#0d1713', r, { size: 40, dens: 1.5, a: 0.3, cols: ['#0d1713', '#14221b', '#0a120f'] });
    for (const [x, y, R] of [[1240, 220, 80], [1330, 420, 70], [1700, 200, 90], [1560, 450, 60], [1760, 390, 70], [1420, 140, 66]]) clump(g, x, y, R, k => hx(GRNd[k]), r, {});
    crown(g, 560, 520, 330, 120, GRN, r, { lumps: 7 }); crown(g, 1180, 560, 300, 100, GRNd, r, { lumps: 6 });
    paintRegion(g, catmull([[-60, 664], [300, 640], [700, 668], [1100, 646], [1500, 672], [1980, 646], [1980, 1140], [-60, 1140]], true, 6), '#6b5238', r, { size: 30, dens: 1.8, a: 0.3, cols: ['#6b5238', '#7d6244', '#59432e', '#86704e'], stretch: 3, edge: 4, edgeCol: '#2a2018', edgeA: 0.5 });
    for (const [x, y, rx, ry] of [[250, 720, 200, 40], [1700, 730, 240, 46], [1020, 880, 300, 50], [400, 980, 260, 50]]) paintRegion(g, rough(ring(x, y, rx, ry, 30), 8, x | 0, 16), '#5a7a3a', r, { size: 18, dens: 2.2, a: 0.4, cols: ['#5a7a3a', '#6f9150', '#4a6a36'], angVar: 3 });
    for (let i = 0; i < 300; i++) { const x = r() * W, y = 690 + r() * 390; dab(g, x, y, 22 + r() * 26, 10 + r() * 9, r() * 3, jit(['#b9873e', '#8f5a32', '#c9a44e', '#7a6a3a', '#a8472e'][Math.floor(r() * 5)], r, 16), 0.7, r); }
    for (let i = 0; i < 24; i++) dab(g, 500 + r() * 1100, 700 + r() * 300, 120 + r() * 160, 40 + r() * 30, (r() - 0.5) * 0.3, '#ffe9a8', 0.1, r);
    for (const [c, w0] of [[[[-30, 560], [150, 640], [330, 702], [500, 724]], 70], [[[-30, 700], [120, 720], [240, 760], [300, 800]], 50]]) cels(g, rib(catmull(c, false, 6), 1, 0, 1, s => lerp(w0, 8, s)), { base: '#5a4030', sh: '#38261c', sw: 10, L: LIGHT, line: P.ink, lw: 2.6, seed: w0 });
    FL.sh.forEach(([x, y, s], i) => i === FL.odd ? shroom(g, x, y, s * 1.5, '#d9453a', '#a52c2a', true, 9 + i, 0.03) : shroom(g, x, y, s * 1.5, jit('#b08a5e', r, 12), '#7d5e3c', false, 9 + i, (r() - 0.5) * 0.12));
    for (let i = 0; i < 6; i++) { const x = FL.sh[i][0]; blades(g, x - 60, x + 60, () => FL.sh[i][1] - 4, 9, r, ['#4a6a36', '#5c7c44'], 26, { depth: 10 }); }
    paperOver(g, W, H, 0.3);
  }) };
}, (g, local, t, S) => {
  const tt = on2(t), u = seg(t, CUE.floor, CUE.trunk);
  g.save(); cam(g, 960 + 40 * u, 540, 1 + 0.07 * E.io2(u)); plateDraw(g, S.bg);
  const cap = i => [FL.sh[i][0], FL.sh[i][1] - 150 * FL.sh[i][2]], odd = cap(FL.odd);
  // the eyes in the dark
  const again = seg(tt, FT.d + 0.9, FT.d + 1.1), open = Math.max(seg(tt, FT.b, FT.b + 0.18) * (1 - seg(tt, FT.same + 0.2, FT.same + 0.5)), again) * (blinkAt(tt, 7) ? 0.1 : 1);
  if (open > 0.02) for (const k of [-1, 1]) { const ex = FL.eyes[0] + k * 52, ey = FL.eyes[1]; glowDot(g, ex, ey, 60, '#e8b13a', 0.3 * open);
    fillPts(g, xf(catmull([[-34, 0], [-10, -17 * open], [14, -15 * open], [34, -3], [12, 12 * open], [-12, 13 * open]], true, 5), mat(ex, ey, k * 0.14, k, 1)), '#f0c040'); fillPts(g, ring(ex + 2 * k, ey - 1, 4.5, 13 * open, 12), '#14100c'); }
  // what is the same: a quiet thread from cap to cap, passing over the odd one
  const same = [0, 1, 2, 4, 5].map(cap), thr = catmull([same[0], same[1], same[2], [odd[0], odd[1] - 110], same[3], same[4]], false, 10);
  const sa = Math.max(seg(tt, FT.same + 0.4, FT.same + 0.8) * (1 - seg(tt, FT.d - 0.6, FT.d - 0.1)), 0.75 * seg(tt, FT.e, FT.e + 0.4)), sp = tt < FT.d - 0.1 ? seg(t, FT.same + 0.4, FT.same + 3.0) : seg(t, FT.e, FT.e + 1.6);
  goldLine(g, thr, 4, sp, sa, '#d8f0a8', 4);
  same.forEach((c, i) => { const a = sa * seg(sp, i * 0.22, i * 0.22 + 0.08); spark(g, c[0], c[1], 9, '#d8f0a8', a, 0.4); });
  // the mouse
  const mx = kf(tt, [[FT.in, 150], [FT.in + 1.7, 440, E.out2], [FT.b + 0.14, 440], [FT.b + 0.42, 352, E.out3], [FT.same + 0.5, 352], [FT.same + 1.9, 520, E.io2], [FT.d, 520]]);
  const moving = (tt > FT.in && tt < FT.in + 1.7) || (tt > FT.same + 0.5 && tt < FT.same + 1.9), jump = seg(tt, FT.b + 0.14, FT.b + 0.42);
  const alert = Math.max(seg(tt, FT.a, FT.a + 0.15) * (1 - seg(tt, FT.same + 0.3, FT.same + 0.8)), seg(tt, FT.d, FT.d + 0.15)), nib = seg(tt, FT.same + 2.0, FT.same + 2.3) * (1 - seg(tt, FT.d - 0.1, FT.d + 0.1));
  mouse(g, mx, 806, 1.7, { ear: 0.4 + 0.6 * alert, crouch: seg(tt, FT.b, FT.b + 0.12) * (1 - jump) + 0.5 * seg(tt, FT.b + 0.42, FT.b + 0.5) * (1 - seg(tt, FT.same, FT.same + 0.5)), hop: (moving ? Math.abs(Math.sin(tt * 10)) * 12 : 0) + 46 * Math.sin(jump * Math.PI),
    nib: nib * (0.6 + 0.4 * Math.sin(tt * 12)), tail: 0.5 * Math.sin(tt * 2) + alert, blink: blinkAt(tt, 3) && !alert });
  // what is different catches the eye
  const r1 = Math.max(seg(t, FT.a, FT.a + 0.5) * (1 - seg(t, FT.same + 0.1, FT.same + 0.5)), 0), r1b = seg(t, FT.d, FT.d + 0.5);
  attn(g, odd[0], odd[1] + 60, 118, 124, tt < FT.d ? seg(t, FT.a, FT.a + 0.5) : r1b, tt < FT.d ? 1 - seg(t, FT.same + 0.1, FT.same + 0.5) : 1, 3);
  attn(g, FL.eyes[0], FL.eyes[1], 130, 78, tt < FT.d ? seg(t, FT.b + 0.15, FT.b + 0.65) : seg(t, FT.d + 1.0, FT.d + 1.5), tt < FT.d ? 1 - seg(t, FT.same + 0.1, FT.same + 0.5) : 1, 8);
  g.restore();
  motes(g, t, 22, 12, [0, 100, W, 600], '#d8e8b0', 0.25);
});

// ---------- 4. The first experiment. The trunk fills the frame; the camera pulls back and it is a picture on a screen, in front of rows of people. ----------
const PIC = { x: 480, y: 150, w: 960, h: 540 };
const SNK = catmull([[452, 150], [463, 186], [447, 222], [463, 260], [448, 298], [464, 336], [451, 372], [465, 406], [461, 440]], false, 8);
const SNKP = s => Math.min(1, 0.72 + s * 6) * (s > 0.62 ? Math.pow((1 - s) / 0.38, 0.7) : 1);
const SEATS = (() => { const o = []; for (let i = 0; i < 9; i++) o.push({ x: 150 + i * 204 + 40 * (hash(i, 21) - 0.5), y: 938 + 14 * hash(i, 22), s: 0.9 + 0.08 * hash(i, 23), i }); for (let i = 0; i < 8; i++) o.push({ x: 50 + i * 262 + 50 * (hash(i, 31) - 0.5), y: 1108 + 14 * hash(i, 32), s: 1.22 + 0.1 * hash(i, 33), i: i + 9 }); return o; })();
const SEEN = (() => { const ord = SEATS.map((s, i) => i).sort((a, b) => hash(a, 77) - hash(b, 77)), o = []; ord.forEach((si, k) => { o[si] = k < 2 ? said(NL.some, 0.08 + k * 0.14) : k < 8 ? said(NL.some, 0.44 + (k - 2) * 0.07) : lerp(said(NL.some, 0.96), said(NL.nobody, 0.9), (k - 8) / 8); }); return o; })();
shot('trunk', CUE.trunk, CUE.bird, () => {
  const r = RNG(404);
  const pic = makePlate(0, 0, 960, 540, 2, g => {
    paintRegion(g, rectP(0, 0, 960, 540), '#7f9a6a', r, { size: 44, dens: 1.5, a: 0.35, cols: ['#7f9a6a', '#9ab87c', '#5f7f52', '#b4cc94'], angVar: 3 });
    paintRegion(g, [[690, 540], [690, 330], [830, 300], [960, 286], [960, 540]], '#a89270', r, { size: 20, dens: 2.2, a: 0.5, cols: ['#a89270', '#c4ae86', '#8a7454', '#b99a6a'], angVar: 3 });
    paintRegion(g, [[0, 540], [0, 440], [120, 420], [250, 450], [250, 540]], '#7a8454', r, { size: 20, dens: 2.2, a: 0.5, cols: ['#7a8454', '#94a068', '#a89270'], angVar: 3 });
    for (let i = 0; i < 7; i++) { const x = i < 4 ? 20 + r() * 170 : 790 + r() * 160; ink(g, catmull([[x, 540 * r()], [x + (r() - 0.5) * 30, 250], [x + (r() - 0.5) * 50, -10]], false, 5), 4 + r() * 5, { col: '#4a5a40', a: 0.6, seed: i }); }
    const tr = rough([[212, -12], [742, -12], [752, 200], [772, 552], [184, 552], [204, 260]], 5, 7, 14);
    paintRegion(g, tr, '#6f6962', r, { size: 26, dens: 2.6, a: 0.5, cols: ['#7d776f', '#5c564f', '#8f887c', '#4a4540', '#6a625a'], ang: 1.57, angVar: 0.25, stretch: 3.5, max: 6000, edge: 5, edgeCol: '#2a2622', edgeA: 0.6 });
    g.save(); path(g, tr); g.clip();
    for (let i = 0; i < 420; i++) dab(g, 190 + r() * 590, r() * 540, 22 + r() * 46, 9 + r() * 12, 1.57 + (r() - 0.5) * 0.3, jit(r() < 0.3 ? '#a39c8e' : '#807a70', r, 14), 0.5 + 0.3 * r(), r);
    for (let i = 0; i < 170; i++) { const x = 196 + r() * 570, y0 = r() * 560 - 20, len = 40 + r() * 150; ink(g, catmull([[x, y0], [x + (r() - 0.5) * 14, y0 + len * 0.33], [x + (r() - 0.5) * 14, y0 + len * 0.66], [x + (r() - 0.5) * 10, y0 + len]], false, 5), 3 + r() * 6, { col: '#262220', a: 0.55 + 0.35 * r(), seed: i }); }
    for (let i = 0; i < 28; i++) { const cx = 210 + r() * 540, cy = r() * 540; for (let k = 0; k < 8; k++) dab(g, cx + gauss(r) * 14, cy + gauss(r) * 18, 10 + r() * 14, 6 + r() * 8, r() * 3, jit('#b4b8a6', r, 10), 0.55, r); }
    for (let i = 0; i < 90; i++) dab(g, 640 + r() * 130, r() * 540, 60 + r() * 80, 30, 1.57, '#2a2622', 0.12, r);
    fillPts(g, rib(SNK, 17, 0, 1, SNKP), css('#8a8274'));
    for (let i = 5; i < SNK.length - 8; i += 4) { const p = SNK[i], q = SNK[i + 1]; dab(g, p[0], p[1], 15, 7, Math.atan2(q[1] - p[1], q[0] - p[0]) + 1.57, '#57504a', 0.75, r); }
    ink(g, offsetPts(SNK, 6, 1), 2.6, { col: '#262220', a: 0.5 }); ink(g, offsetPts(SNK, -5, 0), 1.6, { col: '#b8b0a0', a: 0.5 });
    fillPts(g, ring(SNK[1][0] - 3, SNK[1][1] + 2, 1.8, 1.8, 8), '#1a1614');
    g.restore();
    paperOver(g, 960, 540, 0.3);
  });
  const hall = makePlate(0, 0, W, H, 1.2, g => {
    paintRegion(g, rectP(0, 0, W, H), '#33262e', r, { size: 80, dens: 1.2, a: 0.25, cols: ['#33262e', '#3d2e36', '#2a1f26'], ang: 1.57, angVar: 0.5, stretch: 3 });
    for (let i = 0; i < 160; i++) { const a = r() * TAU, d = 0.9 + r() * 0.5; dab(g, 960 + Math.cos(a) * 560 * d, 420 + Math.sin(a) * 330 * d, 120 + r() * 120, 40 + r() * 30, a + 1.57, '#8f9484', 0.06, r); }
    for (const sd of [0, 1]) { const x0 = sd ? 1600 : -20, x1 = sd ? 1940 : 320; paintRegion(g, [[x0, 40], [x1, 40], [x1 + (sd ? 0 : 14), 1100], [x0 - (sd ? 14 : 0), 1100]], '#6e2a30', r, { size: 40, dens: 1.6, a: 0.3, cols: ['#6e2a30', '#7f343a', '#56202a'], ang: 1.57, angVar: 0.1, stretch: 6 });
      for (let i = 0; i < 6; i++) { const x = x0 + 30 + i * 54 + r() * 14; seam(g, catmull([[x, 50], [x + 8, 400], [x - 6, 800], [x + 4, 1090]], false, 6), 7, i % 2 ? '#3e141c' : '#93444a', i, 0.6); } }
    slab(g, -20, -20, 1940, 54, '#5a2228', '#3a141a', { sw: 8, seed: 3 });
    slab(g, PIC.x - 26, PIC.y - 26, PIC.x + PIC.w + 26, PIC.y + PIC.h + 26, '#4a3628', '#2a1c14', { sw: 8, lw: 3, seed: 6 });
    g.fillStyle = '#14100e'; g.fillRect(PIC.x - 4, PIC.y - 4, PIC.w + 8, PIC.h + 8);
    paintRegion(g, [[-20, 860], [1940, 860], [1940, 1100], [-20, 1100]], '#1f171c', r, { size: 60, dens: 1, a: 0.3, cols: ['#1f171c', '#281e24'], stretch: 4 });
    g.save(); g.globalCompositeOperation = 'soft-light'; fillPts(g, [[PIC.x, PIC.y + PIC.h + 26], [PIC.x + PIC.w, PIC.y + PIC.h + 26], [1900, 1100], [20, 1100]], css('#c8d0b8', 0.4)); g.restore();
    paperOver(g, W, H, 0.3);
  });
  return { pic, hall };
}, (g, local, t, S) => {
  const tt = on2(t), t2 = NAR(NL.two).t, back = E.io3(seg(t, t2 - 0.4, t2 + 3.4)), inn = E.io2(seg(t, NAR(NL.some).t - 0.5, NAR(NL.some).t + 3)), z = lerp(lerp(2.06 - 0.06 * seg(t, CUE.trunk, t2), 1, back), 1.1, inn);
  g.save(); cam(g, 960, lerp(lerp(420, 540, back), 505, inn), z);
  plateDraw(g, S.hall); g.drawImage(S.pic.c, PIC.x, PIC.y, PIC.w, PIC.h);
  // on the picture: the question, and the snake's outline once it has been pointed out
  g.save(); g.beginPath(); g.rect(PIC.x, PIC.y, PIC.w, PIC.h); g.clip(); g.translate(PIC.x, PIC.y);
  const ta = NAR(NL.asked).t, tn = NAR(NL.nobody).t, qa = seg(t, ta + 0.2, ta + 0.7) * (1 - seg(t, CUE.bird - 1.2, CUE.bird - 0.5));
  caption(g, 'Can you see the snake?', { x: 480, y: 84, size: 50, weight: 600, a: qa });
  const loop = rib(SNK, 27, 0, 1, SNKP); loop.push(loop[0]);
  const hide = seg(t, said(NL.nobody, 0.42), said(NL.nobody, 0.56)) * (1 - seg(t, said(NL.nobody, 1) + 0.3, said(NL.nobody, 1) + 0.9));
  goldLine(g, densify(loop, false, 4), 3.4, seg(t, NAR(NL.some).t + 0.3, NAR(NL.some).t + 2.6), (0.85 + 0.15 * Math.sin(t * 3)) * (1 - 0.92 * hide), '#fff0a0', 6);
  g.restore();
  // the people
  SEATS.forEach((p, k) => {
    const top = backHead(g, p.x, p.y + 2 * n1(tt * 0.5 + k * 3, 6), p.s, p.i, { lean: 0.02 * n1(tt * 0.3 + k, 9) }), a = seg(t, SEEN[k], SEEN[k] + 0.3);
    if (a > 0) spark(g, top[0], top[1] - 30 - 10 * E.out3(a), 15 * (1 + 0.6 * (1 - a)) * p.s, GOLD, a * (1 - 0.9 * hide), 0.4);
  });
  const tf = NAR(NL.first).t, ba = (f) => seg(t, said(NL.first, f), said(NL.first, f) + 0.35) * (1 - seg(t, ta - 0.5, ta - 0.1));
  bubble(g, SEATS[0].x + 10, SEATS[0].y - 176, 'a tree', ba(0.56), { dir: 1, size: 44 }); bubble(g, SEATS[8].x - 10, SEATS[8].y - 176, 'grass', ba(0.72), { dir: -1, size: 44 });
  g.restore();
}, { });
