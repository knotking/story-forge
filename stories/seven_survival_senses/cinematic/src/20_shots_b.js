// ================= Seven Survival Senses: shots 5 to 9 (the jungle, the notebook, the meadow, the hill at dusk, the fire at night) =================

// ---------- 5. The second experiment: "imagine you are a wildlife photographer". Over her shoulder into a dark jungle; the bird is there all along. ----------
const BRD = { x: 1332, y: 503, s: 1.3 }, PH = { x: 410, y: 1290, s: 2.3 };
const BT = (() => { const o = { click: said(NL.took, 0.45), c1: said(NL.minority, 0.56) }; o.c2 = Math.max(said(NL.minority, 0.78), o.c1 + 1.0); o.see = said(NL.prompt, 0.76); return o; })();
shot('bird', CUE.bird, CUE.notes, () => {
  const r = RNG(505);
  return { bg: makePlate(0, 0, W, H, 1.3, g => {
    paintRegion(g, rectP(0, 0, W, H), '#12241a', r, { size: 60, dens: 1.3, a: 0.3, cols: ['#12241a', '#18301f', '#0d1a13'], angVar: 3 });
    paintRegion(g, rough(ring(1190, 470, 410, 320, 30), 34, 5, 24), '#8fc84a', r, { size: 26, dens: 3, a: 0.6, cols: ['#9fd24a', '#c8e86a', '#6fae3a', '#e4f08a', '#4f8f30'], angVar: 3, max: 5000 });
    for (let i = 0; i < 46; i++) dab(g, 1190 + gauss(r) * 260, 470 + gauss(r) * 200, 14 + r() * 12, 9 + r() * 6, r() * 3, jit('#d9453a', r, 20), 0.8, r);
    for (let i = 0; i < 620; i++) { const a = r() * TAU, d = 0.82 + r() * 1.3, x = 1190 + Math.cos(a) * 410 * d, y = 470 + Math.sin(a) * 320 * d; dab(g, x, y, 50 + r() * 80, 18 + r() * 22, r() * 3, jit(['#0e1c14', '#183024', '#21402c', '#0a140e'][Math.floor(r() * 4)], r, 8), 0.95, r); }
    for (let i = 0; i < 190; i++) { const x = r() * 760, y = r() * 760; dab(g, x, y, 44 + r() * 60, 14 + r() * 16, r() * 3, jit(['#3f7a34', '#5a9a40', '#2f5a2a', '#78b04a'][Math.floor(r() * 4)], r, 12), 0.5 + 0.4 * r(), r); }
    for (let i = 0; i < 120; i++) { const x = r() * W, y = r() * H; dab(g, x, y, 60 + r() * 90, 20 + r() * 26, r() * 3, jit('#0c1811', r, 6), 0.9, r); }
    for (const [c, w0, w1] of [[[[1980, 372], [1640, 440], [1332, 506], [1100, 584], [900, 704], [740, 880]], 40, 16], [[[1120, -20], [1080, 260], [1010, 560], [1040, 1100]], 22, 30], [[[1500, -20], [1560, 300], [1620, 470]], 12, 18], [[[820, -20], [880, 300], [840, 560], [900, 704]], 10, 16], [[[1620, 446], [1760, 620], [1800, 900]], 18, 10]])
      cels(g, rib(catmull(c, false, 8), 1, 0, 1, s => lerp(w0, w1, s)), { base: '#17120f', sh: '#0a0807', sw: 5, L: LIGHT, line: '#060504', lw: 2, seed: w0, rim: '#3a3428', rw: 3, rimA: 0.7 });
    for (const [cx, cy] of [[1250, 400], [1420, 560], [1390, 390], [1230, 560], [1480, 470]]) for (let i = 0; i < 9; i++) dab(g, cx + gauss(r) * 50, cy + gauss(r) * 40, 50 + r() * 60, 18 + r() * 18, r() * 3, jit('#0e1c14', r, 8), 0.95, r);
    g.save(); g.globalCompositeOperation = 'screen'; g.globalAlpha = 0.16; g.drawImage(rayFan(900, 14, 9), 1190 - 900, 430 - 900); g.restore();
    paperOver(g, W, H, 0.3);
  }) };
}, (g, local, t, S) => {
  const tt = on2(t), push = E.io2(seg(t, BT.see - 0.4, BT.see + 3.2));
  g.save(); cam(g, lerp(960, 1140, push), lerp(540, 505, push), 1 + 0.02 * seg(t, CUE.bird, BT.see) + 0.24 * push); plateDraw(g, S.bg);
  const fl = seg(tt, BT.see + 0.5, BT.see + 0.6) * (1 - seg(tt, BT.see + 1.4, BT.see + 1.6)), nod = n1(Math.floor(tt * 0.7), 8) > 0.2 ? 1 : 0;
  bird(g, BRD.x, BRD.y, BRD.s, { wing: fl * Math.abs(Math.sin(tt * 16)), hop: 10 * fl * Math.abs(Math.sin(tt * 8)), turn: nod, lean: 0.03 * Math.sin(tt * 1.3) });
  attn(g, BRD.x - 10, BRD.y - 52, 112, 100, seg(t, BT.see, BT.see + 0.55), 1, 5);
  // what was photographed
  const vf = seg(t, BT.click, BT.click + 0.12) * (1 - seg(t, BT.c1 - 0.6, BT.c1));
  if (vf > 0) for (const [cx, cy, sx, sy] of [[790, 170, 1, 1], [1650, 170, -1, 1], [790, 800, 1, -1], [1650, 800, -1, -1]]) ink(g, [[cx, cy + sy * 90], [cx, cy], [cx + sx * 90, cy]], 6, { col: '#fff6e2', a: 0.85 * vf, t0: 0.05, t1: 0.05, min: 0.7, seed: cx });
  for (const [c, w, sd] of [[[[-40, 120], [160, 190], [330, 330]], 110, 3], [[[200, -40], [330, 90], [380, 250]], 90, 4], [[[1960, 80], [1790, 170], [1680, 330]], 110, 5]]) {
    const sw = 22 * windAt(tt, sd * 300), q = c.map((p, i) => [p[0] + sw * i * 0.5, p[1] + sw * i * 0.3]);
    fillPts(g, rib(catmull(q, false, 8), w, 0.25, 0.75), '#0a140e'); ink(g, catmull(q, false, 8), 3, { col: '#1c3022', a: 0.9 }); }
  const up = kf(tt, [[NAR(NL.took).t - 1.3, 0], [NAR(NL.took).t - 1.1, -0.08, E.out2], [NAR(NL.took).t - 0.4, 1, E.out3], [NAR(NL.minority).t + 0.4, 1], [NAR(NL.minority).t + 1.2, 0.12, E.io2], [BT.see + 0.2, 0.12], [BT.see + 0.7, 1, E.out3]]);
  walkerBack(g, PH.x, PH.y + 4 * Math.sin(tt * 1.4), PH.s, { raise: up, tilt: 0.06 * (1 - up) + 0.04 * Math.sin(tt * 0.6), wind: 0.2 * windAt(tt, 400), t: tt });
  g.restore();
  cardP(g, 520, 190, 'peaceful', seg(t, BT.c1, BT.c1 + 0.4) * (1 - seg(t, NAR(NL.prompt).t - 0.7, NAR(NL.prompt).t - 0.3)), { size: 52, rot: -0.04, italic: true, seed: 4 });
  cardP(g, 600, 312, 'I liked the scenery', seg(t, BT.c2, BT.c2 + 0.4) * (1 - seg(t, NAR(NL.prompt).t - 0.6, NAR(NL.prompt).t - 0.2)), { size: 52, rot: 0.03, italic: true, seed: 6 });
  const flash = t >= BT.click ? 1 - seg(t, BT.click, BT.click + 0.32) : 0; if (flash > 0) { g.fillStyle = css('#ffffff', 0.6 * flash); g.fillRect(0, 0, W, H); }
}, { in: { type: 'dissolve', dur: 0.9 } });

// ---------- 6. The limits. A notebook on a desk; a hand writes down what the paper says about its own results. ----------
const NB = { x: 960, y: 505, rot: -0.025 };
shot('notes', CUE.notes, CUE.meadow, () => {
  const r = RNG(606);
  return { bg: makePlate(0, 0, W, H, 1.25, g => {
    paintRegion(g, rectP(0, 0, W, H), '#8a6240', r, { size: 50, dens: 1.6, a: 0.3, cols: ['#8a6240', '#9a7048', '#7a5436', '#a47a50'], stretch: 6, angVar: 0.06 });
    for (let i = 0; i < 40; i++) seam(g, [[-20, 30 + i * 27 + r() * 12], [900 + r() * 200, 34 + i * 27 + r() * 16], [1940, 30 + i * 27 + r() * 12]], 1.6, '#5e3e26', i, 0.35);
    for (let i = 0; i < 80; i++) dab(g, 380 + gauss(r) * 330, 300 + gauss(r) * 230, 200 + r() * 200, 50 + r() * 40, (r() - 0.5) * 0.4, '#ffe2a8', 0.06, r);
    cels(g, ring(1752, 196, 84, 84, 30), { base: '#e9e1cf', sh: '#bdb39c', sw: 12, L: LIGHT, line: P.ink, lw: 3, seed: 3 }); cels(g, ring(1752, 196, 64, 64, 26), { base: '#5a3a24', sh: '#3a2416', sw: 8, L: { lx: 0.55, ly: 0.83 }, line: P.ink, lw: 2, seed: 4 });
    cels(g, capsule([1820, 250], [1868, 296], 26, 26), { base: '#e9e1cf', sh: '#bdb39c', sw: 5, L: LIGHT, line: P.ink, lw: 2.6, seed: 5 });
    leafP(g, 170, 330, 1.2, -0.5, 0); shroom(g, 130, 960, 0.9, '#b08a5e', '#7d5e3c', false, 4, 1.2);
    g.save(); g.translate(NB.x, NB.y); g.rotate(NB.rot);
    fillPts(g, rectP(-626, -372, 646, 400), css('#2a1a10', 0.35));
    for (const sd of [-1, 1]) { const x0 = sd < 0 ? -636 : 8, x1 = sd < 0 ? -8 : 636; slab(g, x0, -384, x1, 384, '#f6eeda', '#ddd0b2', { sw: 9, lw: 2.6, seed: 7 + sd }); for (let yy = -300; yy <= 340; yy += 64) seam(g, [[x0 + 26, yy], [(x0 + x1) / 2, yy + 1], [x1 - 26, yy]], 1.6, '#a8b8c8', yy + 400, 0.55); }
    seam(g, [[0, -384], [1, 0], [0, 384]], 5, '#8a7a5e', 3, 0.8); cels(g, rib(catmull([[40, -384], [44, -200], [36, 20]], false, 5), 16, 0, 0.2), { base: '#c8553a', sh: '#983a28', sw: 3, L: LIGHT, line: P.ink, lw: 1.8, seed: 5 });
    g.restore();
    paperOver(g, W, H, 0.3);
  }) };
}, (g, local, t, S) => {
  const tt = on2(t), pan = E.io2(seg(t, NAR(NL.reading).t - 1.3, NAR(NL.reading).t + 0.6));
  g.save(); cam(g, lerp(908, 1006, pan), 574, 1.06 + 0.02 * seg(t, CUE.notes, CUE.meadow)); plateDraw(g, S.bg);
  g.translate(NB.x, NB.y); g.rotate(NB.rot);
  const ink0 = '#2b2a3c', rust = '#a53c2c', P1 = said(NL.prelim, 0.45), fe = f => said(NL.eyes, f), fr = f => said(NL.reading, f);
  // the left page: each line is [text, x, baseline, size, colour, from, to]
  const LNS = [['preliminary', -590, -208, 104, ink0, P1, said(NL.prelim, 1) + 0.25], ['eyesight, colour blindness:', -590, -74, 44, ink0, fe(0.0), fe(0.3)], ['not checked', -590, -6, 58, rust, fe(0.32), fe(0.46)], ['full results:', -590, 122, 44, ink0, fe(0.52), fe(0.66)], ['in a later paper', -590, 190, 58, rust, fe(0.7), fe(0.98)],
    ['the same information', 118, -318, 42, ink0, fr(0.16), fr(0.44)], ['a tree', 92, 262, 54, ink0, fr(0.62), fr(0.72)], ['a snake!', 380, 262, 54, rust, fr(0.84), fr(0.98)]];
  const keys = [[CUE.notes, [-420, 60]]];
  for (const [s, x, y, size, col, a, b] of LNS) { const w = penText(g, s, x, y, size, seg(t, a, b), col); if (t < a) { keys.push([a, [x, y], E.io2]); keys.push([b, [x + textW(g, s, size), y], v => v]); } else { keys.push([a, [x, y], E.io2]); keys.push([b, [x + (w || textW(g, s, size)), y], v => v]); } }
  ink(g, upTo([[-592, -176], [-300, -170], [-40, -178]], seg(t, said(NL.prelim, 1) + 0.3, said(NL.prelim, 1) + 0.8), 8), 6, { col: rust, t0: 0.05, t1: 0.3, min: 0.4, seed: 4 });
  // the right page: one picture, two people, two answers
  const pa = seg(t, fr(0.02), fr(0.02) + 0.4);
  if (pa > 0) { g.save(); g.globalAlpha = pa; slab(g, 208, -270, 428, -126, '#cfd8b8', '#a8b490', { sw: 4, lw: 2.4, seed: 9 }); cels(g, rough(rectP(282, -268, 356, -128), 1.5, 4, 8), { base: '#8a8274', sh: '#5c564f', sw: 8, L: LIGHT, line: P.ink, lw: 1.8, seed: 5 }); g.restore(); }
  for (const k of [-1, 1]) { ink(g, upTo(catmull([[318 + k * 50, -112], [318 + k * 120, -70], [318 + k * 150, -4]], false, 6), seg(t, fr(0.46), fr(0.58))), 4.5, { col: ink0, t0: 0.05, t1: 0.15, min: 0.5, seed: 4 + k });
    const ha = seg(t, fr(0.52), fr(0.52) + 0.35), hx0 = 318 + k * 160; if (ha > 0) { inkLoop(g, ring(hx0, 62, 40, 44, 24), 3.4, { col: ink0, a: ha, seed: 5 + k }); ink(g, catmull([[hx0 - 74, 190], [hx0 - 60, 132], [hx0, 112], [hx0 + 60, 132], [hx0 + 74, 190]], false, 6), 4, { col: ink0, a: ha, seed: 7 + k });
      for (const e of [-1, 1]) fillPts(g, ring(hx0 + e * 14, 56, 3.6, 4.4, 8), css(ink0, ha)); ink(g, catmull([[hx0 - 12, 80], [hx0, 84 + 3 * k], [hx0 + 12, 80]], false, 4), 2.6, { col: ink0, a: ha }); } }
  // the hand and its pencil
  keys.push([fr(1) + 0.9, [560, 330], E.io2]);
  const tip = kf(t, keys), wr = LNS.some(l => t > l[5] && t < l[6]) ? 1 : 0, tp = [tip[0] + wr * 3 * Math.sin(tt * 31), tip[1] - 8 + wr * 5 * Math.sin(tt * 23)];
  const at = (dx, dy) => [tp[0] + dx, tp[1] + dy], sk = { base: WK.skin, sh: WK.skinSh, sw: 7, L: LIGHT, line: P.ink, lw: 3, seed: 4 };
  cels(g, capsule(at(150, 170), at(480, 700), 120, 170), { base: WK.coat, sh: WK.coatSh, sw: 16, L: LIGHT, line: P.ink, lw: 3.4, seed: 3 });
  cels(g, ring(tp[0] + 96, tp[1] + 104, 62, 54, 24), sk);
  cels(g, capsule(at(2, 2), at(118, 150), 6, 17), { base: '#e8b13a', sh: '#c18626', sw: 4, L: LIGHT, line: P.ink, lw: 2.4, seed: 5 }); fillPts(g, [at(0, 0), at(12, 6), at(4, 12)], '#2a2a3a');
  cels(g, capsule(at(92, 62), at(30, 34), 26, 20), sk); cels(g, capsule(at(60, 104), at(22, 46), 26, 19), Object.assign({}, sk, { seed: 6 }));
  g.restore();
}, { in: { type: 'dissolve', dur: 1.0 } });

// ---------- 7. To thrive. Midday in a meadow: nothing to fear, time to look closely. A leaf and a tree turn out to be built the same way. ----------
const MD = { x: 650, y: 886, s: 1.45, lapL: [606, 764], lapR: [700, 764], mouth: [650, 548], leafLog: [776, 742], leafUp: [806, 600], appleLog: [528, 730] };
const BRN = [[[1500, 850], [1490, 700], [1510, 560], [1500, 430]], [[1495, 650], [1400, 566], [1326, 470]], [[1505, 596], [1604, 512], [1688, 430]], [[1502, 524], [1440, 430], [1404, 336]], [[1504, 476], [1562, 398], [1596, 306]]];
const CLD = { sh: '#b9c6d8', mid: '#e9ece8', lit: '#fffaf0', hi: '#ffffff', base: '#a8b8cc' };
function pcard(g, x, y, i, label, a, prog, rot) {
  if (a <= 0) return; const k = E.out3(clamp(a)); g.save(); g.translate(x, y); g.rotate(rot); g.scale(0.5 + 0.5 * k, 0.5 + 0.5 * k); g.globalAlpha = clamp(a * 2.5);
  cels(g, rough(rectP(-192, -132, 192, 132), 1.6, 3 + i, 12), { base: WD.cream, sh: WD.creamSh, sw: 7, L: LIGHT, line: P.ink, lw: 3, seed: 3 + i });
  practiseIcon(g, i, 0, -34, 1.45, prog); txt(g, label, 0, 92, 36, '#2a1610', 1); g.restore();
}
shot('meadow', CUE.meadow, CUE.iq, () => {
  const r = RNG(707);
  return { bg: makePlate(0, 0, W, H, 1.3, g => {
    paintSky(g, W, H, [[0, '#5f9fd0'], [380, '#a8d0e4'], [680, '#e2efdc'], [1080, '#e2efdc']], r, {});
    cumulus(g, 1130, 196, 400, 110, CLD, r, { n: 5 }); cumulus(g, 1790, 520, 300, 80, CLD, r, { n: 4 }); cumulus(g, 130, 560, 280, 70, CLD, r, { n: 4 });
    paintRegion(g, catmull([[-60, 700], [340, 650], [700, 676], [1100, 640], [1980, 668], [1980, 1140], [-60, 1140]], true, 6), '#8fb0b8', r, { size: 50, dens: 1.2, a: 0.25, cols: ['#8fb0b8', '#a0c0c4', '#80a2ac'], stretch: 3 });
    paintRegion(g, catmull([[-60, 760], [300, 742], [800, 724], [1300, 744], [1980, 730], [1980, 1140], [-60, 1140]], true, 6), '#86ac74', r, { size: 44, dens: 1.3, a: 0.28, cols: ['#86ac74', '#98bc80', '#76a068'], stretch: 3 });
    for (let i = 0; i < 8; i++) tree(g, 40 + i * 150 + r() * 70, 748 + r() * 10, 80 + r() * 70, 8, GRN, r, { haze: '#a8d0e4', hazeAmt: 0.35, limbs: 3, roots: false });
    paintRegion(g, catmull([[-60, 800], [400, 812], [900, 796], [1400, 818], [1980, 800], [1980, 1140], [-60, 1140]], true, 6), '#7fae52', r, { size: 36, dens: 1.6, a: 0.3, cols: ['#7fae52', '#94c060', '#6a9a48', '#a4cc6c'], stretch: 3 });
    crown(g, 1500, 350, 410, 250, GRN, r, { lumps: 12 });
    BRN.forEach((c, i) => { const shp = rib(catmull(c, false, 8), 1, 0, 1, s => i ? lerp(30, 9, s) : lerp(84, 34, s)); cels(g, shp, { base: '#7a5638', sh: '#4a3222', sw: i ? 6 : 16, L: LIGHT, line: P.ink, lw: 3, seed: 3 + i, after: gg => { for (let k = 0; k < (i ? 6 : 26); k++) { const p = c[Math.floor(r() * (c.length - 1))]; bristle(gg, p[0] + (r() - 0.5) * 50, p[1] - r() * 120, 30 + r() * 40, 5, 1.5 + (r() - 0.5) * 0.4, r() < 0.5 ? '#a07a5a' : '#3e2a1c', 0.4, r, 3); } } }); });
    for (const k of [-1, 1]) cels(g, rib(catmull([[1500 + k * 20, 800], [1500 + k * 60, 846], [1500 + k * 110, 858]], false, 5), 1, 0, 1, s => lerp(40, 4, s)), { base: '#7a5638', sh: '#4a3222', sw: 6, L: LIGHT, line: P.ink, lw: 2.6, seed: 9 + k });
    for (const [x, y, R] of [[1310, 450, 80], [1700, 410, 86], [1390, 310, 76], [1610, 280, 84], [1500, 240, 70], [1230, 520, 54], [1780, 500, 56]]) clump(g, x, y, R, k => hx(GRN[k]), r, {});
    cels(g, capsule([470, 794], [852, 790], 92, 88), { base: '#8a6240', sh: '#5e4028', sw: 16, L: LIGHT, line: P.ink, lw: 3.2, seed: 5, after: gg => { for (let i = 0; i < 16; i++) seam(gg, [[450 + r() * 380, 760 + r() * 70], [520 + r() * 380, 762 + r() * 70]], 2, '#4a301c', i, 0.6); } });
    cels(g, ring(466, 794, 30, 45, 22), { base: '#d9b384', sh: '#b98a58', sw: 6, L: LIGHT, line: P.ink, lw: 2.8, seed: 6, after: gg => { for (const q of [0.7, 0.4]) inkLoop(gg, ring(466, 794, 30 * q, 45 * q, 18), 1.6, { col: '#86603a', a: 0.8 }); } });
    for (let i = 0; i < 220; i++) { const x = r() * W, y = 830 + r() * 240; dab(g, x, y, 8 + r() * 7, 5 + r() * 4, r() * 3, r() < 0.4 ? '#f4e6a0' : r() < 0.6 ? '#f6f2e6' : '#e88a8a', 0.85, r); }
    blades(g, 0, W, x => 1000 + 30 * Math.sin(x / 260), 280, r, ['#4a7a36', '#5c8c44', '#6a9a48'], 60);
    paperOver(g, W, H, 0.3);
  }) };
}, (g, local, t, S) => {
  const tt = on2(t), u = seg(t, CUE.meadow, CUE.iq);
  g.save(); cam(g, 960 - 30 * u, 540 + 14 * u, 1 + 0.05 * E.io2(u)); plateDraw(g, S.bg);
  const bite = said(NL.matter, 0.78), put = NAR(NL.ready).t - 0.5, str = said(NL.ready, 0.55), pick = NAR(NL.thrive).t - 0.4, look2 = said(NL.thrive, 0.5), tp = NAR(NL.practise).t;
  const hl = kf(tt, [[bite - 0.5, MD.lapL], [bite - 0.1, [640, 566], E.out3], [bite + 0.9, [640, 566]], [bite + 1.3, MD.lapL, E.io2], [put, MD.lapL], [put + 0.4, [540, 716], E.out3], [put + 0.7, [540, 716]], [put + 1.0, MD.lapL, E.io2], [str - 0.25, MD.lapL], [str - 0.1, [600, 790], E.in2], [str + 0.3, [520, 420], E.out3], [str + 1.7, [520, 420]], [str + 2.2, MD.lapL, E.io2]]);
  const hr = kf(tt, [[str - 0.25, MD.lapR], [str - 0.1, [706, 790], E.in2], [str + 0.3, [780, 420], E.out3], [str + 1.7, [780, 420]], [str + 2.2, MD.lapR, E.io2], [pick, MD.lapR], [pick + 0.4, [770, 730], E.out3], [pick + 0.6, [770, 730]], [pick + 1.1, MD.leafUp, E.out3], [tp - 0.2, MD.leafUp], [tp + 0.5, [740, 700], E.io2]]);
  const sOn = seg(tt, str, str + 0.3) * (1 - seg(tt, str + 1.7, str + 2.1)), held = tt > pick + 0.5, ap = tt < put + 0.5;
  if (!ap) cels(g, ring(MD.appleLog[0], MD.appleLog[1], 17, 16, 16), { base: '#c8453a', sh: '#982c2a', sw: 4, L: LIGHT, line: P.ink, lw: 2.2, seed: 3 });
  if (!held) leafP(g, MD.leafLog[0], MD.leafLog[1] + 4, 0.8, 1.35, 0);
  const lk = tt < bite - 0.6 ? [0.3 * Math.sin(tt * 0.8), -0.2] : tt < pick ? [0, 0] : tt < look2 ? [0.9, -0.5] : tt < look2 + 2.6 ? [1, -0.2] : tt < tp ? [0.8, -0.6] : [0.2, -1];
  const Hd = walker(g, MD.x, MD.y, MD.s, { sit: 1, reachL: hl, reachR: hr, bendL: 1, bendR: 1, look: lk, blink: blinkAt(tt, 4), eyes: sOn > 0.5 ? 'closed' : '', smile: 0.5 + 0.4 * sOn, mouth: seg(tt, bite - 0.15, bite) * (1 - seg(tt, bite + 0.1, bite + 0.25)) + 0.3 * seg(tt, bite + 0.25, bite + 0.3) * (1 - seg(tt, bite + 0.9, bite + 1)) * (0.5 + 0.5 * Math.sin(tt * 11)),
    bob: 1.6 * Math.sin(tt * 1.5) - 7 * sOn, tilt: 0.05 * Math.sin(tt * 0.5) - 0.08 * sOn + (tt > look2 && tt < tp ? 0.07 : 0), wind: 0.3 + 0.3 * windAt(tt, 600), t: tt, brow: tt > look2 ? 0.5 : 0 });
  if (ap) cels(g, ring(Hd.L[0], Hd.L[1] - 20, 17, 16, 16), { base: '#c8453a', sh: '#982c2a', sw: 4, L: LIGHT, line: P.ink, lw: 2.2, seed: 3 });
  const vn = seg(t, look2 - 0.2, look2 + 2.4), va = 1 - seg(t, tp - 0.6, tp);
  if (held) leafP(g, Hd.R[0], Hd.R[1] - 6, 0.95, 0.08 + 0.03 * Math.sin(tt * 1.2), vn * va);
  if (va > 0) { BRN.forEach((c, i) => goldLine(g, catmull(c, false, 8), i ? 7 : 11, seg(vn, i * 0.12, 0.5 + i * 0.12), va, GOLD, 30 + i));
    for (let k = 0; k < 11; k++) { const q = k / 10, a = va * seg(vn, 0.55 + q * 0.3, 0.62 + q * 0.3), bx = (1 - q) * (1 - q) * 830 + 2 * q * (1 - q) * 1130 + q * q * 1440, by = (1 - q) * (1 - q) * 500 + 2 * q * (1 - q) * 380 + q * q * 620; spark(g, bx, by + 4 * Math.sin(t * 2 + k), 6, GOLD, a, 0.4); } }
  for (let i = 0; i < 2; i++) { const bx = 960 + 520 * n1(t * 0.11 + i * 9, 21 + i) + i * 200, by = 660 + 130 * n1(t * 0.17 + i * 5, 31 + i), fp = Math.abs(Math.sin(tt * 13 + i)), col = i ? '#f6e6a0' : '#f0a8a0';
    for (const k of [-1, 1]) fillPts(g, [[bx, by], [bx + k * 16 * fp, by - 14], [bx + k * 18 * fp, by + 8]], css(col)); ink(g, [[bx, by - 7], [bx, by], [bx, by + 8]], 2.6, { col: '#3a2a22' }); }
  grass(g, tt, 200, 1900, x => 892 + 0.01 * x, 60, 23, ['#4a7a36', '#6a9a48', '#94c060'], 40);
  g.restore();
  const ya = seg(t, said(NL.years, 0.28), said(NL.years, 0.28) + 0.5) * (1 - seg(t, tp - 0.7, tp - 0.2));
  caption(g, '4.5 billion years', { x: 560, y: 250, size: 124, weight: 600, a: ya }); caption(g, 'of training', { x: 560, y: 330, size: 58, italic: true, a: ya * 0.95 });
  const pc = [said(NL.practise, 0.3), 0, 0]; pc[1] = Math.max(said(NL.practise, 0.58), pc[0] + 1.3); pc[2] = Math.max(said(NL.practise, 0.72), pc[1] + 1.1);
  ['match the following', 'mathematics', 'curiosity'].forEach((lb, i) => pcard(g, 300 + i * 440, 262 + (i % 2) * 22, i, lb, seg(t, pc[i], pc[i] + 0.45), seg(t, pc[i] + 0.4, pc[i] + 2.4), [-0.03, 0.02, -0.02][i]));
}, { in: { type: 'dissolve', dur: 1.0 } });

// ---------- 8. A sensible measure. Dusk on a hill: a light in every creature, and all seven senses turned to the moment. ----------
const WQ = { x: 560, y: 905, s: 1.5, c: [560, 560], R: 350 };
const QP = i => { const a = (205 - i * 230 / 6) * Math.PI / 180; return [WQ.c[0] + WQ.R * Math.cos(a), WQ.c[1] - WQ.R * Math.sin(a)]; };
shot('iq', CUE.iq, CUE.end, () => {
  const r = RNG(808);
  return { bg: makePlate(0, 0, W, H, 1.25, g => {
    paintSky(g, W, H, [[0, '#474a7c'], [340, '#a06a8c'], [590, '#f0a070'], [740, '#f9cf8a'], [1080, '#f9cf8a']], r, {});
    for (let i = 0; i < 70; i++) dab(g, 330 + gauss(r) * 200, 730 + gauss(r) * 40, 200 + r() * 240, 20 + r() * 26, 0, '#fff0c0', 0.12, r);
    stratus(g, 500, 300, 800, 50, '#5e4a7a', '#ffb07a', r); stratus(g, 1450, 180, 760, 44, '#58487a', '#f6a078', r); stratus(g, 1300, 520, 620, 34, '#8a5a80', '#ffc88a', r);
    paintRegion(g, catmull([[-60, 760], [300, 720], [700, 742], [1100, 700], [1500, 736], [1980, 706], [1980, 1140], [-60, 1140]], true, 6), '#7a6a8c', r, { size: 50, dens: 1.2, a: 0.25, cols: ['#7a6a8c', '#8a7898', '#6a5c80'], stretch: 3 });
    hazeBand(g, 0, W, 760, 40, '#ffc88a', 0.2, r);
    paintRegion(g, catmull([[-60, 870], [380, 824], [760, 800], [1200, 822], [1980, 884], [1980, 1140], [-60, 1140]], true, 6), '#46523c', r, { size: 36, dens: 1.6, a: 0.3, cols: ['#46523c', '#566446', '#3a4634', '#6a6e48'], stretch: 3, edge: 3, edgeCol: '#ffd9a0', edgeA: 0.35 });
    for (const [c, w0] of [[[[1150, 836], [1170, 760], [1210, 700], [1236, 628]], 26], [[[1196, 720], [1250, 676], [1320, 660]], 12], [[[1180, 770], [1130, 720], [1100, 660]], 10]]) cels(g, rib(catmull(c, false, 6), 1, 0, 1, s => lerp(w0, 4, s)), { base: '#4a3828', sh: '#2a1e16', sw: 5, L: LIGHT, line: P.ink, lw: 2.4, seed: w0, rim: '#ffb07a', rw: 2.5, rimA: 0.7 });
    cels(g, rough(catmull([[930, 872], [950, 828], [1010, 816], [1056, 840], [1066, 874]], true, 5), 2, 5, 9), { base: '#6e6a72', sh: '#48444e', sw: 9, L: LIGHT, line: P.ink, lw: 2.4, seed: 4, rim: '#ffc89a', rw: 3 });
    cels(g, rib(catmull([[952, 818], [980, 812], [1016, 814]], false, 5), 12, 0.1, 0.5), { base: '#d9c49c', sh: '#b9a07a', sw: 3, L: LIGHT, line: P.ink, lw: 1.8, seed: 6 }); cels(g, ring(986, 800, 17, 16, 16), { base: '#b9873e', sh: '#8f5a32', sw: 4, L: LIGHT, line: P.ink, lw: 2, seed: 7, after: gg => inkLoop(gg, ring(987, 801, 8, 8, 12), 1.6, { col: '#5a3a22' }) });
    for (let i = 0; i < 90; i++) { const x = r() * W, y = 850 + r() * 220; dab(g, x, y, 7 + r() * 6, 5 + r() * 3, r() * 3, r() < 0.5 ? '#f4d6a0' : '#e8a8b8', 0.7, r); }
    blades(g, 0, W, x => 1010 + 26 * Math.sin(x / 280), 240, r, ['#2f3a2c', '#3a4634', '#46523c'], 60);
    paperOver(g, W, H, 0.3);
  }) };
}, (g, local, t, S) => {
  const tt = on2(t), u = seg(t, CUE.iq, CUE.end);
  g.save(); cam(g, 960 + 20 * u, 540, 1 + 0.03 * E.io2(u)); plateDraw(g, S.bg);
  bird(g, 1318, 663, 0.72, { turn: n1(Math.floor(tt * 0.5), 3) > 0 ? 1 : 0, wing: 0, pal: { body: '#3a3248', bodySh: '#221c2c', rim: '#ffb07a', bill: '#d9553f' } });
  grass(g, tt, 200, 1500, x => 838 - 0.02 * Math.abs(x - 760), 50, 29, ['#3a4634', '#566446', '#6a6e48'], 34);
  const mo = [1010 + 180 * n1(t * 0.13, 41), 600 + 90 * n1(t * 0.17, 42)]; for (const k of [-1, 1]) fillPts(g, [[mo[0], mo[1]], [mo[0] + k * 13 * Math.abs(Math.sin(tt * 14)), mo[1] - 10], [mo[0] + k * 12 * Math.abs(Math.sin(tt * 14)), mo[1] + 7]], '#f3e6c4');
  const ta = said(NL.argues, 0.2), tc = said(NL.check, 0.42), tl = NAR(NL.calls).t, open = seg(tt, NAR(NL.check).t, NAR(NL.check).t + 0.5);
  const lk = tt < ta ? [0.2, 0] : tt < NAR(NL.check).t ? [0.9, -0.1] : tt < said(NL.calls, 0.3) ? [0, -0.2] : [1, -0.6];
  const Hd = walker(g, WQ.x, WQ.y, WQ.s, { look: lk, blink: blinkAt(tt, 5), eyes: tt > tc - 0.2 && tt < tc + 1.6 ? 'closed' : '', armL: [lerp(1.72, 2.15, open), lerp(1.62, 1.95, open)], armR: [lerp(1.42, 0.98, open), lerp(1.52, 1.2, open)], smile: 0.4 + 0.4 * open, bob: 1.8 * Math.sin(tt * 1.4), wind: 0.4 + 0.3 * windAt(tt, 500), t: tt, tilt: -0.04 * open });
  // a light in every creature
  [[1300, 596], [988, 768], mo, [Hd.chest[0], Hd.chest[1] - 4]].forEach((p, i) => { const a = seg(t, ta + i * 0.55, ta + i * 0.55 + 0.4); spark(g, p[0], p[1] - 6 * E.out3(a), 10 + 2 * Math.sin(t * 2 + i), '#fff0c4', a * (0.75 + 0.25 * Math.sin(t * 2.4 + i * 2)), 0.4); });
  // the senses, all turned to the moment
  for (let i = 0; i < 7; i++) { const p = QP(i), pop = seg(t, tc + i * 0.3, tc + i * 0.3 + 0.45), th = seg(t, tc + i * 0.3 + 0.3, tc + i * 0.3 + 1.0);
    if (th > 0) goldLine(g, [p, [lerp(p[0], Hd.chest[0], 0.5), lerp(p[1], Hd.chest[1], 0.5) - 14], [Hd.chest[0], Hd.chest[1] - 60]], 3, th, 0.7, GOLD, 7 + i);
    medal(g, i, p[0], p[1] + 4 * Math.sin(t * 0.9 + i), 54, pop, 0.5 + 0.4 * Math.sin(t * 1.8 - i * 0.6) * th); }
  g.restore();
  const q0 = said(NL.argues, 0.68), sw = E.io2(seg(t, said(NL.calls, 0.22), said(NL.calls, 0.22) + 0.8)), qa = seg(t, q0, q0 + 0.6);
  caption(g, 'IQ', { x: 1420, y: 330, size: 250, weight: 600, a: qa });
  caption(g, 'Intelligence Quotient?', { x: 1420, y: 420, size: 58, italic: true, a: qa * (1 - sw) });
  caption(g, 'Involvement Quotient', { x: 1420, y: 422, size: 66, weight: 600, col: '#ffe9a8', a: sw });
}, { in: { type: 'dissolve', dur: 1.0 } });

// ---------- 9. Stepping forward. Night, a fire, friends on two logs; three lanterns for what the paper says this is for. ----------
const NIGHT = '#25345c', npal = p => grade(Object.assign({}, WK, p), NIGHT, 0.26);
const FOLK = [
  { x: 548, s: 1.1, hair: 'long', pal: npal({ coat: '#7a4a7a', coatSh: '#583458', scarf: '#e8c46a', scarfSh: '#c49a48', trs: '#3a3a52', trsSh: '#28283c', hair: '#5a3a22', hairSh: '#3a2414', skin: '#d9a67e', skinSh: '#b9825e' }) },
  { x: 722, s: 1.1, hair: 'bun', pal: npal({}), bag: true },
  { x: 862, s: 0.84, hair: 'short', pal: npal({ coat: '#e8b13a', coatSh: '#c18626', scarf: '#d9553f', scarfSh: '#a53c2c', trs: '#4a5a7a', trsSh: '#34405a', hair: '#2a1c18', hairSh: '#18100c', skin: '#c98e66', skinSh: '#a66e4a' }) },
  { x: 1118, s: 1.16, hair: 'short', beard: true, pal: npal({ coat: '#3f7772', coatSh: '#2a5450', scarf: '#c8553a', scarfSh: '#983a28', trs: '#4a3a30', trsSh: '#32261e', hair: '#2a2422', hairSh: '#161210', skin: '#8a5a3e', skinSh: '#6a4028' }) },
  { x: 1300, s: 1.06, hair: 'bun', pal: npal({ coat: '#5a7a4a', coatSh: '#3e5a32', scarf: '#e8dcc4', scarfSh: '#c4b89c', trs: '#5a4a4a', trsSh: '#3e3232', hair: '#c8c4bc', hairSh: '#98948c' }) }];
const LANT = [[420, 197], [960, 178], [1500, 199]], USES = [['education'], ['workforce training'], ['a society with', 'greater well-being']];
shot('end', CUE.end, DUR, () => {
  const r = RNG(909), NG = ['#0e1a20', '#16282a', '#1f3a36', '#2f5246'];
  return { bg: makePlate(0, 0, W, H, 1.25, g => {
    paintSky(g, W, H, [[0, '#121a38'], [480, '#25345c'], [800, '#46527a'], [1080, '#46527a']], r, {});
    for (let i = 0; i < 190; i++) { const x = r() * W, y = r() * 780, sz = 0.8 + r() * r() * 2.4; fillPts(g, ring(x, y, sz, sz, 8), css(r() < 0.2 ? '#ffe9c0' : '#f0f2ff', 0.35 + 0.6 * r())); }
    fillPts(g, ring(1776, 640, 44, 44, 30), css('#f6efd6')); fillPts(g, ring(1794, 630, 40, 40, 30), css('#31406a'));
    paintRegion(g, catmull([[-60, 780], [300, 740], [700, 762], [1100, 724], [1500, 756], [1980, 730], [1980, 1140], [-60, 1140]], true, 6), '#1c2848', r, { size: 50, dens: 1.2, a: 0.25, cols: ['#1c2848', '#222f52', '#18223e'], stretch: 3 });
    paintRegion(g, catmull([[-60, 880], [500, 842], [960, 832], [1400, 846], [1980, 884], [1980, 1140], [-60, 1140]], true, 6), '#1f2e2c', r, { size: 36, dens: 1.6, a: 0.3, cols: ['#1f2e2c', '#283a34', '#182422'], stretch: 3 });
    for (let i = 0; i < 90; i++) dab(g, 960 + gauss(r) * 330, 980 + gauss(r) * 70, 90 + r() * 120, 24 + r() * 20, (r() - 0.5) * 0.2, '#c8843e', 0.09, r);
    tree(g, 70, 930, 640, 60, NG, r, { bark: '#2a221e', barkDk: '#14100e', barkLt: '#4a3a30', lean: 0.04 }); tree(g, 1860, 940, 700, 64, NG, r, { bark: '#2a221e', barkDk: '#14100e', barkLt: '#4a3a30', lean: -0.04 });
    for (const [a, b] of [[[452, 944], [944 - 110, 940]], [[1040, 942], [1400, 946]]]) cels(g, capsule(a, b, 76, 72), { base: '#4a3a34', sh: '#2a201e', sw: 12, L: LIGHT, line: P.inkCool, lw: 3, seed: a[0] | 0, rim: '#c8843e', rw: 3, rimA: 0.6 });
    blades(g, 0, W, x => 1030 + 20 * Math.sin(x / 280), 200, r, ['#141e1c', '#1c2a26', '#243430'], 50);
    paperOver(g, W, H, 0.3);
  }) };
}, (g, local, t, S) => {
  const tt = on2(t), u = seg(t, CUE.end, DUR);
  g.save(); cam(g, 960, 540 + 10 * u, 1 + 0.04 * E.io2(u)); plateDraw(g, S.bg);
  const tl = [said(NL.concl, 0.36), 0, 0]; tl[1] = Math.max(said(NL.concl, 0.52), tl[0] + 1.0); tl[2] = Math.max(said(NL.concl, 0.75), tl[1] + 1.0);
  const lit = i => seg(t, tl[i], tl[i] + 0.7), tend = said(NL.last, 1), la = 1 - seg(t, tend + 0.5, tend + 1.2), pt = said(NL.last, 0.45);
  // the people round the fire
  const logTop = 904, who = t < tl[0] - 0.5 ? -1 : t < tl[1] - 0.2 ? 0 : t < tl[2] - 0.2 ? 1 : t < NAR(NL.last).t - 0.4 ? 2 : -1;
  FOLK.forEach((p, i) => {
    const y = logTop + 96 * p.s, lx = who < 0 ? (960 - p.x) / 420 : (LANT[who][0] - p.x) / 700, ly = who < 0 ? 0.5 : -1, child = i === 2, point = child ? E.out3(seg(tt, pt, pt + 0.35)) * (1 - seg(tt, tend + 0.6, tend + 1.0)) : 0, nod = i === 1 ? Math.max(0, Math.sin((tt - pt - 0.6) * 7)) * seg(tt, pt + 0.6, pt + 0.7) * (1 - seg(tt, pt + 1.5, pt + 1.6)) : 0;
    walker(g, p.x, y, p.s, { sit: 1, bendL: -1, bendR: point ? 1 : -1, pal: p.pal, hair: p.hair, beard: p.beard, bag: !!p.bag, L: { lx: p.x < 960 ? 0.75 : -0.75, ly: -0.5 }, line: P.inkCool, look: point ? [0.6, -1] : [clamp(lx, -1, 1), ly], blink: blinkAt(tt, 10 + i), bob: 1.5 * Math.sin(tt * 1.3 + i * 1.7), tilt: 0.04 * Math.sin(tt * 0.4 + i) + 0.1 * nod,
      smile: 0.5 + (who >= 0 ? 0.2 : 0), reachL: [p.x - 30 * p.s, y - 84 * p.s], reachR: point ? lerp3([p.x + 30 * p.s, y - 84 * p.s], [p.x + 86, y - 330], point) : [p.x + 30 * p.s, y - 84 * p.s], wind: 0.2 + 0.2 * windAt(tt, p.x), t: tt + i });
  });
  fireP(g, 960, 1004, 1.0, tt);
  for (let i = 0; i < 9; i++) { const ph = (t * 0.45 + hash(i, 61)) % 1; spark(g, 960 + 60 * n1(t * 0.6 + i * 4, 62) + 50 * (hash(i, 63) - 0.5), 960 - ph * 330, 3.4 * (1 - ph), '#ffb060', 0.9 * (1 - ph), i); }
  // the cord and its three lanterns
  ink(g, catmull([[110, 150], [420, 197], [960, 178], [1500, 199], [1810, 150]], false, 12), 4, { col: '#0e0c10', t0: 0.02, t1: 0.02, min: 0.9 });
  LANT.forEach(([x, y], i) => { const k = lit(i); lantern(g, x, y, 0.78, k, 0.035 * Math.sin(t * 0.9 + i * 2.1), 5 + i * 3, (cx, cy, s) => useIcon(g, i, cx, cy, s * 1.5));
    USES[i].forEach((w, j) => caption(g, w, { x, y: 462 + j * 50, size: 44, weight: 600, a: k * la })); });
  g.restore();
}, { in: { type: 'dissolve', dur: 1.2 } });
