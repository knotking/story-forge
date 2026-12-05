// ================= shots 6 to 10 (the lattice, the rumor, the papers, the week of the advisory, dawn) =================
// ---------- 6. The new puzzle: a lattice of points, and the nearest one to a point that is off the grid. Drawn in two dimensions; the real ones have hundreds. ----------
const LAT = (i, j) => [960 + i * 132 + j * 52, 560 + i * 20 - j * 104];
shot('nist', CUE.nist, CUE.rumor, () => {
  const r = RNG(66);
  const back = makePlate(-80, -60, 2080, 1200, 1.2, g => {
    g.save(); g.translate(-80, -60); paintSky(g, 2080, 1200, [[0, '#101a3a'], [600, '#1c2c5c'], [1200, '#2c4078']], r, { n: 2200, var: 8 }); g.restore();
    for (let i = 0; i < 160; i++) dab(g, -80 + r() * 2080, -60 + r() * 1200, 200 + r() * 400, 40 + r() * 80, (r() - 0.5) * 0.6, jit('#3a5aa0', r, 20), 0.05, r);
    paperOver(g, 2080, 1200, 0.3);
  });
  return { back };
}, (g, local, t, S) => {
  const tt = on2(t), D = CUE.rumor - CUE.nist, u = local / D, puz = said(5, 0.3), near = said(5, 0.42), dims = said(5, 0.58), snap = CUE['nist-snap'], shut = E.out3(seg(tt, snap - 0.12, snap));
  g.save(); cam(g, lerp(960, 1000, E.io2(u)), lerp(560, 540, E.io2(u)), lerp(0.94, 1.06, E.io2(u)));
  plateDraw(g, S.back);
  const tg = [LAT(1, 1)[0] + 44, LAT(1, 1)[1] + 34], la0 = seg(tt, CUE.nist + 1.5, CUE.nist + 3) * 0.16;
  for (let i = -8; i <= 8; i++) ink(g, [LAT(i, -6), LAT(i, 6)], 2, { col: css('#a9d6f0'), a: la0, t0: 0.01, t1: 0.01, min: 0.9 });
  for (let j = -6; j <= 6; j++) ink(g, [LAT(-8, j), LAT(8, j)], 2, { col: css('#a9d6f0'), a: la0, t0: 0.01, t1: 0.01, min: 0.9 });
  for (let i = -8; i <= 8; i++) for (let j = -6; j <= 6; j++) {
    const [x, y] = LAT(i, j), d = Math.hypot(i, j), a = seg(tt, CUE.nist + 0.5 + d * 0.16, CUE.nist + 0.8 + d * 0.16) * (0.55 + 0.45 * Math.sin(t * 1.4 + i * 2 + j) ** 2); if (a <= 0) continue;
    glowDot(g, x, y, 22, '#a9d6f0', 0.35 * a); g.fillStyle = css('#e6f2ff', a); g.beginPath(); g.arc(x, y, 5, 0, TAU); g.fill();
  }
  const pa = seg(tt, puz, puz + 0.4); glowDot(g, tg[0], tg[1], 40, '#ffb347', 0.6 * pa); g.fillStyle = css('#ffc66a', pa); g.beginPath(); g.arc(tg[0], tg[1], 9, 0, TAU); g.fill();
  const np = LAT(1, 1), na = seg(tt, near, near + 0.5); chalk(g, ring(np[0], np[1], 26, 26, 22).concat([[np[0] + 26, np[1]]]), 4, na, '#f3dc8a', 3); chalk(g, [tg, np], 4, seg(tt, near + 0.3, near + 0.7), '#f3dc8a', 4);
  caption(g, 'which point of the lattice is nearest?', { x: 960, y: 250, size: 50, italic: true, a: Math.min(seg(tt, near, near + 0.5), 1 - seg(tt, snap - 2.2, snap - 1.7)) });
  caption(g, 'drawn in 2 dimensions · the real ones have hundreds', { x: 960, y: 800, size: 32, italic: true, a: Math.min(seg(tt, dims - 0.3, dims + 0.2), 1 - seg(tt, CUE.rumor - 1.0, CUE.rumor - 0.5)) * 0.9 });
  const la = seg(tt, snap - 1.4, snap - 0.9); padlock(g, 960, 500, 1.2, 1 - shut, NEW, la);
  if (tt > snap && tt < snap + 0.5) sparks(g, 960, 290, 90, tt, 7, css('#dff2ff'), 4, 1 - seg(tt, snap + 0.3, snap + 0.5));
  caption(g, 'ML-KEM  ·  ML-DSA', { x: 960, y: 610, size: 60, weight: 600, a: seg(tt, snap + 0.1, snap + 0.6) });
  g.restore();
}, { in: { type: 'dip', dur: 1.0, color: '#0b1226' } });

// ---------- 7. November 2026. The same city; now the windows are talking. ----------
const SAYS = ['RSA is broken?', 'an AI did it?', 'is it true?', 'who said so?', 'which lab?', '2048 bits!?', 'I heard it too', 'source?', 'is my bank safe?', 'no proof yet', 'is it true?', 'RSA-2048?', '???', 'who knows?'];
shot('rumor', CUE.rumor, CUE.papers, () => cityPlate(77, [[0, '#141a3c'], [400, '#2a2c5e'], [800, '#5a4a84'], [1000, '#9a6a8a']], { far: '#3a3a6a', haze: '#7a6a9a' }), (g, local, t, S) => {
  const tt = on2(t), D = CUE.papers - CUE.rumor, u = local / D, r0 = CUE['rumor-say'] + 3.6;
  g.save(); cam(g, lerp(1040, 900, E.io2(u)), lerp(540, 560, E.io2(u)), lerp(1.0, 1.1, E.io2(u)));
  plateDraw(g, S.plate);
  S.wins.forEach(([x, y], i) => { if (i % 3 === 0) lockIcon(g, x, y - 34, 1, '#ffd36a', 0.8 + 0.2 * Math.sin(t * 9 + i) * seg(tt, r0, r0 + 2)); });      // the locks flicker with worry; none goes out
  for (let k = 0; k < 14; k++) {                                       // the same times as the pops in the sound
    const ti = r0 + k * 0.42 * Math.pow(0.93, k), p = kf(tt, [[ti, 0], [ti + 0.12, 1.15, E.out3], [ti + 0.25, 1]]); if (tt < ti) continue;
    const w = S.wins[(k * 37 + 5) % S.wins.length]; bubble(g, clamp(w[0], 260, 1660), clamp(w[1] - 50, 240, 800), SAYS[k], 34 + (k % 3) * 6, p, k % 2 ? 1 : -1);
  }
  g.restore();
}, { in: { type: 'dissolve', dur: 0.8 } });

// ---------- 8. 30 November. What was actually on the desk: four papers, and what they do and do not say. ----------
shot('papers', CUE.papers, CUE.nsa, () => {
  const back = roomPlate(88, { wall: '#d9c9a4', wallCols: ['#d9c9a4', '#e3d6b4', '#c9b790'], wains: '#8a6f52', floor: '#7d6046', floorCols: ['#7d6046', '#8d6f52', '#6a5039'], floorY: 990,
    win: { x: 1420, y: 140, w: 360, h: 440, sky: [[0, '#f0b890'], [300, '#f6d8a8'], [440, '#f9e6c0']], frame: '#ece2cc' }, extra: (g, r) => { shelf(g, r, 1380, 760, 420, ['#7c3c34', '#3d5570', '#5f7c3a', '#c9a24c'], 12); } });
  return { back };
}, (g, local, t, S) => {
  const tt = on2(t), D = CUE.nsa - CUE.papers, u = local / D, f = x => said(7, x);
  g.save(); cam(g, lerp(960, 930, E.io2(u)), lerp(540, 560, E.io2(u)), lerp(1.0, 1.07, E.io2(u)));
  plateDraw(g, S.back);
  const rd = E.out3(seg(tt, f(0.66), f(0.66) + 0.4));
  person(g, 1180, 1400, 1.8, { who: 'reader', reachL: [1010, 800], reachR: [1340, 806], tilt: 0.1 - 0.16 * rd, look: [-0.6, 0.9 - 1.5 * rd], brow: 0.4 + 0.5 * rd, smile: 0.2 + 0.3 * rd, blink: blinkAt(tt, 8) });
  tableP(g, 240, 830, 1500, 320, { col: '#9a7650' });
  for (let i = 0; i < 34; i++) slab(g, 420 + hash(i, 3) * 10, 822 - i * 6.4, 700 + hash(i, 4) * 10, 830 - i * 6.4, '#f6f0e0', '#cfc6b0', { sw: 2, lw: 1.2, seed: 60 + i, rough: 0.5 });       // the long one
  for (let k = 0; k < 3; k++) for (let i = 0; i < 4 + k * 2; i++) slab(g, 760 + k * 8 + hash(i + k * 9, 5) * 8, 822 - i * 6.4 - k * 0, 960 + hash(i, 6) * 8, 830 - i * 6.4, '#f1ead6', '#c9c0a8', { sw: 2, lw: 1.2, seed: 90 + i + k * 10, rough: 0.5 });
  cels(g, xf(rough(rectP(-150, -12, 150, 12), 1, 4, 12), mat(1170, 824, 0.03)), { base: '#f6f0e0', sh: '#cfc6b0', sw: 3, L: LIGHT, line: P.ink, lw: 2, seed: 8 });
  caption(g, '283 pages', { x: 560, y: 590, size: 40, italic: true, a: Math.min(seg(tt, CUE.papers + 1.2, CUE.papers + 1.7), 1 - seg(tt, f(0.2), f(0.2) + 0.5)) });
  const Y = '#fff3d4', rows = [['RSA: not broken', f(0.02), '#a9e08a'], ['a new quantum attack, found by an AI model', f(0.3), Y], ['on the lattices behind ML-KEM and ML-DSA', f(0.52), '#a9d6f0'], ['“galactic”: only wins for keys far larger than any in use', f(0.8), '#f3dc8a']];
  g.fillStyle = css('#2a2218', 0.5 * seg(tt, f(0.02) - 0.4, f(0.02))); g.beginPath(); g.roundRect(170, 200, 1190, 330, 18); g.fill();
  rows.forEach(([s, ti, col], i) => chalkText(g, s, 210, 270 + i * 74, i === 3 ? 44 : 50, seg(tt, ti, ti + 1.1), col));
  g.restore();
  motes(g, t, 20, 8, [1100, 150, 700, 600], '#fff2d4', 0.3);
}, { in: { type: 'dip', dur: 1.0, color: '#f6e6c2' } });

// ---------- 9. 2 and 3 December. Three leaves on the wall, and a locksmith swapping the old lock for the new one. ----------
const LEAVES = [['NOV 30', 'the papers are published', 'nsa-leaf1'], ['DEC 2', 'NSA: speed up, immediately', 'nsa-leaf2'], ['DEC 3', 'Cloudflare: 2029 → 2027', 'nsa-leaf3']];
shot('nsa', CUE.nsa, CUE.now, () => {
  const back = roomPlate(99, { wall: '#7f9aa3', wallCols: ['#7f9aa3', '#8fa8b0', '#6f8a92'], floor: '#5a4a3c', floorCols: ['#5a4a3c', '#6a5848'], floorY: 1000 });
  return { back };
}, (g, local, t, S) => {
  const tt = on2(t), D = CUE.now - CUE.nsa, u = local / D, snap = CUE['nsa-snap'], shut = E.out3(seg(tt, snap - 0.12, snap)), swap = E.io2(seg(tt, snap - 3.2, snap - 1.2));
  g.save(); cam(g, lerp(960, 980, E.io2(u)), lerp(540, 560, E.io2(u)), lerp(1.0, 1.06, E.io2(u)));
  plateDraw(g, S.back);
  LEAVES.forEach(([day, note, cue], i) => {
    const ti = CUE[cue], p = kf(tt, [[ti, 0], [ti + 0.15, 1.08, E.out3], [ti + 0.3, 1]]); if (tt < ti) return; const x = 330 + i * 470, y = 250;
    g.save(); g.translate(x, y); g.rotate((i - 1) * 0.025); g.scale(p, p);
    slab(g, -190, 0, 190, 300, '#f6f0e0', '#cfc6b0', { sw: 8, lw: 2.8, seed: 20 + i }); slab(g, -190, 0, 190, 70, i ? '#a8443c' : '#6a7684', i ? '#7c3028' : '#4a5562', { sw: 0, lw: 2.4, seed: 30 + i });
    txt(g, day, 0, 37, 46, '#fbf6e6', 1, { italic: false, weight: 700 }); g.save(); g.font = 'italic 500 34px Georgia, serif'; g.fillStyle = css(P.ink); g.textAlign = 'center'; wrapText(g, note, 320).forEach((l, k) => g.fillText(l, 0, 150 + k * 46)); g.restore();
    fillPts(g, ring(0, -6, 9), css('#a8443c')); g.restore();
  });
  const say = said(8, 0.56), q = Math.min(seg(tt, say, say + 0.4), 1 - seg(tt, CUE['nsa-leaf3'] - 0.8, CUE['nsa-leaf3'] - 0.3));
  caption(g, 'it did not say exactly what worried it', { x: 960, y: 640, size: 40, italic: true, a: q });
  person(g, 960, 1420, 1.75, { who: 'smith', reachL: [lerp(800, 760, swap), 820], reachR: [lerp(1100, 1180, swap), 815], tilt: 0.06 - 0.1 * shut, look: [0.3, 0.8 - shut], brow: shut, smile: 0.3 + 0.5 * shut, bob: 2 * Math.sin(tt * 16) * (swap > 0 && swap < 1 ? 1 : 0), blink: blinkAt(tt, 9) });
  tableP(g, 300, 840, 1320, 320, { col: '#8a6646' });
  padlock(g, lerp(700, 480, swap), 842, 0.95, 1, OLD, 1 - 0.45 * swap); padlock(g, lerp(1500, 1260, swap), 842, 0.95, 1 - shut, NEW, seg(tt, snap - 3.6, snap - 3.2));
  if (tt > snap && tt < snap + 0.5) sparks(g, 1260, 660, 70, tt, 7, css('#dff2ff'), 4, 1 - seg(tt, snap + 0.3, snap + 0.5));
  g.restore();
}, { in: { type: 'dissolve', dur: 0.8 } });

// ---------- 10. Dawn. Every lock still holds; one after another they turn from gold to blue. ----------
shot('now', CUE.now, DUR, () => cityPlate(33, [[0, '#6a7fb0'], [380, '#c9a8b8'], [700, '#f6c8a0'], [1000, '#f9dcb0']], { night: false, body: ['#3a4468', '#444e74', '#2f3858'], far: '#8a8fb4', haze: '#f0c8b0', ground: '#2a3050', litRate: 0.5, lit: ['#ffe2a0', '#fff0c8', '#f6c88a'],
  clouds: (g, r) => { stratus(g, 500, 300, 900, 18, '#b8a0c0', '#fbd8b8', r); stratus(g, 1500, 420, 800, 14, '#c9a8b8', '#fde2c0', r); } }), (g, local, t, S) => {
  const D = DUR - CUE.now, u = local / D, run = said(9, 0.72);
  g.save(); cam(g, lerp(1040, 960, E.io2(u)), lerp(520, 500, E.io2(u)), lerp(1.08, 1.0, E.io2(u)));
  plateDraw(g, S.plate);
  const picked = S.wins.filter((w, i) => i % 3 === 0);
  picked.forEach(([x, y], i) => { const ti = run + (i * 7 % picked.length) * (9.5 / picked.length) * 0.6, b = seg(t, ti, ti + 0.4), on = i * 7 % picked.length < picked.length * 0.75 ? b : 0; lockIcon(g, x, y - 34, 1.05, mixv('#ffd36a', '#8fd0ff', on), 0.9); });
  g.restore();
}, { in: { type: 'dip', dur: 1.4, color: '#f6e6c2' } });
