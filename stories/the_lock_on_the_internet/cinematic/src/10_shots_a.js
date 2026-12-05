// ================= The Lock on the Internet: shots 1 to 5 (the courier, 1976, the city of locks, Shor's machine, the stored secrets) =================
const ORDER = ['letter', 'pubkey', 'web', 'shor', 'harvest', 'nist', 'rumor', 'papers', 'nsa', 'now'];
const until = id => { const n = ORDER[ORDER.indexOf(id) + 1]; return n ? CUE[n] : DUR; };
const LABELS = [['letter', 'A secret needs a key', 'for thousands of years'], ['pubkey', 'Public key cryptography', '1976 · Diffie and Hellman     1977 · Rivest, Shamir and Adleman'], ['web', 'The lock on the internet', 'RSA and its cousins'],
  ['shor', 'Shor’s algorithm', '1994 · Peter Shor'], ['harvest', 'Harvest now, decrypt later', ''], ['nist', 'Post-quantum cryptography', 'ML-KEM and ML-DSA · standards since August 2024'],
  ['rumor', 'The rumor', 'November 2026'], ['papers', 'What was published', '30 November 2026 · four papers from Anthropic'], ['nsa', 'The response', '2 and 3 December 2026'], ['now', 'As of 5 December 2026', 'no broken key has been shown']];
function overlay(g, t) {
  const fin = said(9, 1) + 0.6;
  for (const [id, title, sub] of LABELS) {
    const a = Math.min(seg(t, CUE[id] + 0.5, CUE[id] + 1.1), 1 - seg(t, Math.min(until(id), id === 'now' ? fin : 1e9) - 0.9, Math.min(until(id), id === 'now' ? fin : 1e9) - 0.4)); if (a <= 0) continue;
    caption(g, title, { x: 96, y: 124, align: 'left', size: 56, weight: 600, a }); if (sub) caption(g, sub, { x: 99, y: 170, align: 'left', size: 30, italic: true, a: a * 0.92 });
  }
  const e = seg(t, fin, fin + 1.2);
  if (e > 0) { caption(g, 'The Lock on the Internet', { y: 300, size: 92, weight: 600, a: e }); caption(g, 'from 1976 to the first week of December 2026', { y: 362, size: 34, italic: true, a: e * 0.9 }); }
}

// ---------- 1. The courier. A locked chest carried along a road to a far town: the key has to travel. ----------
shot('letter', CUE.letter, CUE.pubkey, () => {
  const r = RNG(11), cloud = { sh: '#a9b6c8', mid: '#e4e6e4', lit: '#fdf5e4', hi: '#ffffff', base: '#98a8bc' }, road = x => 940 + 30 * Math.sin(x / 500);
  const back = makePlate(-120, -80, 2500, 1300, 1.2, g => {
    g.save(); g.translate(-120, -80); paintSky(g, 2500, 800, [[0, '#6d9fc6'], [360, '#a9cbdc'], [640, '#ecdcb8'], [800, '#f6e6c2']], r, { n: 1600, var: 6 }); g.restore();
    cumulus(g, 500, 260, 620, 150, cloud, r, { n: 7, front: 0 }); cumulus(g, 1500, 340, 420, 90, cloud, r, { n: 5 }); cumulus(g, 2100, 220, 360, 80, cloud, r, { n: 4 });
    const far = [[-120, 800]]; for (let x = -120; x <= 2380; x += 20) far.push([x, 660 - 70 * Math.max(0, Math.sin(x / 400 + 1)) * (0.6 + 0.4 * fbm(x / 140, 2, 5, 2))]); far.push([2380, 800]);
    paintRegion(g, far, '#93a7bb', r, { size: 14, dens: 2, stretch: 3, a: 0.3, cols: ['#93a7bb', '#a5b6c6', '#8899ad'] }); hazeBand(g, -120, 2380, 690, 40, '#e8e2d2', 0.25, r);
    for (const [i, [bx, bw, bh]] of [[1960, 70, 150], [2030, 110, 100], [2140, 60, 190], [2200, 120, 90]].entries()) { paintRegion(g, rectP(bx, 720 - bh, bx + bw, 730), '#d9c7a8', r, { size: 12, dens: 2, a: 0.3, cols: ['#d9c7a8', '#c9b592'] }); fillPts(g, [[bx - 8, 720 - bh], [bx + bw / 2, 720 - bh - 40], [bx + bw + 8, 720 - bh]], css(i % 2 ? '#a8584a' : '#96483c')); }       // the far town
    paintRegion(g, rectP(-120, 720, 2380, 1220), '#8aa35e', r, { size: 18, dens: 2.2, stretch: 2.6, a: 0.3, colAt: (x, y, rr) => jit(stopsAt([[720, '#a9bd72'], [900, '#8aa35e'], [1200, '#6b8946']], y), rr, 12) });
    const rd = [[-120, 1000]]; for (let x = -120; x <= 1500; x += 30) rd.push([x, road(x) + 46]); for (let x = 1500; x <= 2100; x += 30) rd.push([x, lerp(road(1500) + 46, 728, (x - 1500) / 600)]);
    for (let x = 2100; x >= 1500; x -= 30) rd.push([x - 30 * (1 - (x - 1500) / 600), lerp(road(1500) - 30, 722, (x - 1500) / 600)]); for (let x = 1500; x >= -120; x -= 30) rd.push([x, road(x) - 30]);
    paintRegion(g, rd, '#d9c39a', r, { size: 22, dens: 2, stretch: 4, angVar: 0.15, a: 0.3, cols: ['#d9c39a', '#e6d2aa', '#c4ac80'] });
    blades(g, -120, 2380, x => 1040, 700, r, ['#5e7f3a', '#7a9a48', '#93ad58', '#4c6a30'], 22, { depth: 170, a: 0.7 });
    tree(g, 230, 900, 430, 32, ['#26401f', '#3f5f2e', '#62843f', '#9bb866'], r, { crownR: 170, lumps: 9, line: P.ink });
    for (let i = 0; i < 7; i++) { const x = 700 + i * 150 + r() * 40; slab(g, x, 850 + r() * 8, x + 12, 905, '#8f6c4a', '#614831', { sw: 3, seed: i, rough: 2 }); }                    // a leaning fence
    paperOver(g, 2500, 1300, 0.3);
  });
  return { back, road };
}, (g, local, t, S) => {
  const tt = on2(t), D = CUE.pubkey - CUE.letter, u = local / D, px = lerp(380, 1150, (tt - CUE.letter) / D), ph = tt * 5.2;
  g.save(); cam(g, lerp(900, 1250, E.io2(u)), 560, 1.04);
  plateDraw(g, S.back);
  const py = S.road(px) + 20;
  g.fillStyle = css('#4c6a30', 0.35); g.beginPath(); g.ellipse(px + 20, py + 2, 90, 12, 0, 0, TAU); g.fill();
  const bob = -7 * Math.abs(Math.sin(ph)), cx = px + 92, cy = py - 232 * 0.9 + bob;
  const h = person(g, px, py, 0.9, { who: 'courier', lean: 0.04, bob, stride: 0.6 * Math.sin(ph), reachL: [cx - 40, cy + 8], reachR: [cx + 34, cy + 10], bendR: -1, look: [0.9, 0.1], smile: 0.3, blink: blinkAt(tt, 1) });
  slab(g, cx - 62, cy - 52, cx + 62, cy + 30, '#8f6c4a', '#614831', { sw: 9, lw: 2.8, seed: 5, after: gg => { seam(gg, [[cx - 60, cy - 22], [cx + 60, cy - 24]], 3, css('#3a2c1c'), 3, 0.9); for (const k of [-36, 36]) seam(gg, [[cx + k, cy - 50], [cx + k, cy + 28]], 5, css('#565a60'), k, 0.8); } });
  padlock(g, cx, cy + 22, 0.2, 0);
  for (const hd of [h.L, h.R]) fillPts(g, ring(hd[0], hd[1], 11), css('#dcae86'));
  g.restore();
});

// ---------- 2. 1976 and 1977. The idea of a lock anyone can close; then the lock made from two primes. ----------
shot('pubkey', CUE.pubkey, CUE.web, () => ({ back: boardPlate(22, '#c9b592', ['#c9b592', '#d6c4a2', '#b8a27e'], '#6f5540') }), (g, local, t, S) => {
  const tt = on2(t), D = CUE.web - CUE.pubkey, u = local / D, snap = CUE['pubkey-snap'], shut = E.out3(seg(tt, snap - 0.12, snap)), a1 = said(1, 0.24), a2 = said(1, 0.5), a3 = said(1, 0.62), a4 = said(1, 0.78), a5 = said(1, 0.9);
  g.save(); cam(g, lerp(1010, 1030, E.io2(u)), lerp(545, 530, E.io2(u)), lerp(1.0, 1.04, E.io2(u)));
  plateDraw(g, S.back);
  chalkText(g, 'anyone can close it', 250, 300, 62, seg(tt, a1, a1 + 1.2)); chalkText(g, 'only one key opens it', 250, 390, 62, seg(tt, snap + 0.5, snap + 1.7), '#f3dc8a');
  const kx = 330, ky = 500, kp = seg(tt, snap + 1.0, snap + 2.2);                                    // the one key, in yellow chalk
  chalk(g, ring(kx, ky, 34, 34, 22).concat([[kx + 34, ky]]), 6, kp * 2, '#f3dc8a', 5); chalk(g, [[kx + 34, ky], [kx + 200, ky], [kx + 200, ky + 34], [kx + 176, ky + 34], [kx + 176, ky + 6], [kx + 150, ky + 6], [kx + 150, ky + 28]], 6, kp * 2 - 1, '#f3dc8a', 6);
  padlock(g, 1250, 520, 1.25, 1 - shut, OLD, seg(tt, a1 - 0.8, a1 - 0.3));
  if (tt > snap && tt < snap + 0.5) sparks(g, 1250, 300, 80, tt, 7, css('#fff4c2'), 4, 1 - seg(tt, snap + 0.3, snap + 0.5));
  chalk(g, [[250, 590], [1500, 584]], 3, seg(tt, a2 - 0.6, a2), EI.chalk, 8, 0.5);
  chalkText(g, 'p × q = N', 560, 700, 104, seg(tt, a3, a3 + 1.4), '#f3dc8a');
  chalk(g, [[560, 752], [1010, 752], [985, 738], [1010, 752], [985, 766]], 5, seg(tt, a4, a4 + 0.5), '#a9e08a', 9); chalkText(g, 'multiplying: easy', 1050, 766, 46, seg(tt, a4 + 0.2, a4 + 0.9), '#a9e08a');
  chalk(g, [[1010, 826], [560, 826], [585, 812], [560, 826], [585, 840]], 5, seg(tt, a5, a5 + 0.5), '#f0907c', 10); chalkText(g, 'undoing it: hard', 1050, 840, 46, seg(tt, a5 + 0.2, a5 + 0.9), '#f0907c');
  const two = tt < a2 - 0.3, idea = E.out3(seg(tt, snap, snap + 0.4));
  person(g, 1670, 1045, 1.05, { who: 'diffie', reachL: two ? [1590, 560 - 30 * idea] : undefined, armR: [1.5, 1.45], tilt: -0.05 + 0.08 * idea, look: [-0.9, -0.3], brow: 0.3 + 0.6 * idea, smile: 0.3 + 0.6 * idea, blink: blinkAt(tt, 2) });
  person(g, 1840, 1055, 1.0, { who: 'hellman', armL: [1.74, 1.64], armR: idea > 0 && two ? [0.4, -0.9] : [1.4, 1.5], tilt: 0.04, look: [-0.9, -0.2], brow: idea, smile: 0.4 + 0.5 * idea, blink: blinkAt(tt, 3) });
  g.restore();
  motes(g, t, 18, 7, [200, 150, 1400, 600], '#fff2d4', 0.25);
}, { in: { type: 'dissolve', dur: 0.8 } });

// ---------- 3. The city at night. A lock lights up on window after window. ----------
shot('web', CUE.web, CUE.shor, () => cityPlate(33, [[0, '#0d1634'], [400, '#1a2a56'], [800, '#3a4c84'], [1000, '#6a6c9a']]), (g, local, t, S) => {
  const D = CUE.shor - CUE.web, u = local / D;
  g.save(); cam(g, lerp(880, 1040, E.io2(u)), lerp(560, 520, E.io2(u)), lerp(1.08, 1.0, E.io2(u)));
  plateDraw(g, S.plate);
  S.wins.forEach(([x, y], i) => { if (i % 3) return; const a = seg(t, CUE.web + 0.8 + (i % 41) * 0.12, CUE.web + 1.2 + (i % 41) * 0.12); lockIcon(g, x, y - 34, 1, '#ffd36a', a * (0.8 + 0.2 * Math.sin(t * 2 + i))); });
  for (const [i, [w, f]] of [['messages', 0.52], ['bank', 0.7], ['updates', 0.86]].entries()) { const ti = said(2, f), a = Math.min(seg(t, ti, ti + 0.3), 1 - seg(t, CUE.shor - 1.0, CUE.shor - 0.5)); caption(g, w, { x: 520 + i * 440, y: 330 + (i % 2) * 60, size: 64, italic: true, a }); }
  g.restore();
}, { in: { type: 'dip', dur: 1.0, color: '#0b1226' } });

// ---------- 4. 1994. A man at a blackboard, and above him a machine that is not there yet. ----------
shot('shor', CUE.shor, CUE.harvest, () => {
  const back = roomPlate(44, { wall: '#8a98a4', wallCols: ['#8a98a4', '#98a6b0', '#7a8894'], floor: '#5a5048', floorCols: ['#5a5048', '#6a5e54'], floorY: 960,
    win: { x: 150, y: 170, w: 330, h: 420, sky: [[0, '#8fb8d8'], [420, '#e6e2cc']], frame: '#e6dcc2' },
    extra: (g, r) => { paintRegion(g, rough(rectP(1240, 250, 1800, 700), 2, 5, 30), '#2f4a40', r, { size: 50, dens: 1.5, a: 0.2, cols: ['#2f4a40', '#375448', '#28403a'], stretch: 3, angVar: 0.5 });
      for (const [a, b, c, d] of [[1224, 234, 1816, 252], [1224, 698, 1816, 716], [1224, 234, 1242, 716], [1798, 234, 1816, 716]]) slab(g, a, b, c, d, EI.wood, EI.woodSh, { sw: 5, seed: a + b }); } });
  return { back };
}, (g, local, t, S) => {
  const tt = on2(t), D = CUE.harvest - CUE.shor, u = local / D, q = said(3, 0.32), not = said(3, 0.66), clock = said(3, 0.84);
  g.save(); cam(g, lerp(1000, 960, E.io2(u)), lerp(560, 520, E.io2(u)), lerp(1.0, 1.06, E.io2(u)));
  plateDraw(g, S.back);
  chalkText(g, 'N', 1290, 380, 96, seg(tt, q - 1.6, q - 1.2)); chalk(g, [[1380, 356], [1500, 356], [1478, 342], [1500, 356], [1478, 370]], 5, seg(tt, q, q + 0.4), '#f3dc8a', 3); chalkText(g, 'p × q', 1530, 380, 96, seg(tt, q + 0.3, q + 1.0), '#f3dc8a');
  chalkText(g, 'quickly', 1420, 500, 60, seg(tt, q + 1.2, q + 1.8), '#a9e08a'); chalkText(g, 'on a quantum computer', 1290, 610, 44, seg(tt, q + 1.9, q + 2.9));
  const solid = seg(tt, q - 0.4, q + 0.6), ghost = 1 - 0.55 * seg(tt, not - 0.2, not + 0.5);
  qmachine(g, 800, -40, 1.25, solid * ghost * (0.72 + 0.06 * Math.sin(tt * 7)));
  if (tt > not) { g.save(); g.setLineDash([16, 14]); g.strokeStyle = css('#f1eee2', 0.7 * seg(tt, not, not + 0.5)); g.lineWidth = 4; g.strokeRect(540, -30, 520, 760); g.restore(); caption(g, 'not built yet', { x: 800, y: 790, size: 44, italic: true, a: seg(tt, not + 0.2, not + 0.7) }); }
  const up = E.out3(seg(tt, q - 0.4, q + 0.1));
  person(g, 1140, 1040, 1.08, { who: 'shor', reachR: [1230, 520 + 20 * Math.sin(tt * 8) * (tt > q && tt < q + 2.9 ? 1 : 0)], bendR: -1, armL: [1.74, 1.64], tilt: -0.1 * up + 0.06, look: [lerp(0.9, -0.9, seg(tt, not - 0.3, not)), -0.6 * up], brow: 0.3 + 0.5 * up, smile: 0.3, blink: blinkAt(tt, 4) });
  // the clock: a pendulum that starts swinging
  const sw = seg(tt, clock, clock + 0.6) * 0.5 * Math.sin((tt - clock) * Math.PI * 2);
  slab(g, 330, 660, 450, 700, EI.wood, EI.woodSh, { sw: 4, seed: 8 }); fillPts(g, ring(390, 720, 46), css('#f3ecd8')); inkLoop(g, ring(390, 720, 46, 46, 26), 3.4, { col: P.ink, seed: 3 }); seam(g, [[390, 720], [390, 690]], 4, P.ink, 4); seam(g, [[390, 720], [412, 728]], 4, P.ink, 5);
  const bobp = [390 + Math.sin(sw) * 170, 770 + Math.cos(sw) * 170]; ink(g, [[390, 770], bobp], 5, { col: css(EI.ironSh), t0: 0.02, t1: 0.02, min: 0.9 }); cels(g, ring(bobp[0], bobp[1], 26, 26, 18), { base: EI.brass, sh: EI.brassSh, sw: 5, L: LIGHT, line: P.ink, lw: 2.4, seed: 6 });
  g.restore();
}, { in: { type: 'dip', dur: 1.0, color: '#0b1226' } });

// ---------- 5. Harvest now, decrypt later. Locked boxes pile up on dark shelves, waiting. ----------
shot('harvest', CUE.harvest, CUE.nist, () => {
  const r = RNG(55);
  const back = makePlate(-80, -60, 2080, 1200, 1.2, g => {
    paintRegion(g, rectP(-80, -60, 2000, 1140), '#2c3040', r, { size: 54, dens: 1.2, a: 0.22, cols: ['#2c3040', '#343a4c', '#242836'], ang: 1.3, angVar: 1.4, stretch: 2.6 });
    paintRegion(g, rectP(-80, 980, 2000, 1140), '#1c1e28', r, { size: 44, dens: 1.5, a: 0.3, cols: ['#1c1e28', '#262832'], stretch: 4.5, angVar: 0.08 });
    for (const y of [330, 560, 790]) slab(g, 120, y, 1560, y + 22, '#4a4038', '#2c2620', { sw: 6, seed: y });
    for (const x of [120, 600, 1080, 1540]) slab(g, x, 120, x + 20, 990, '#3e362e', '#26201a', { sw: 5, seed: x });
    paperOver(g, 2080, 1200, 0.3);
  });
  const boxes = []; for (let row = 0; row < 3; row++) for (let i = 0; i < 9; i++) boxes.push([190 + i * 150 + r() * 16, 330 + row * 230, 96 + r() * 26, 70 + r() * 40, r()]);
  return { back, boxes };
}, (g, local, t, S) => {
  const tt = on2(t), D = CUE.nist - CUE.harvest, u = local / D;
  g.save(); cam(g, lerp(900, 980, E.io2(u)), lerp(560, 540, E.io2(u)), lerp(1.0, 1.08, E.io2(u)));
  plateDraw(g, S.back);
  let last = null;
  S.boxes.forEach(([x, y, w, h, c], i) => { const ti = CUE.harvest + 0.3 + i * (D - 2.2) / 27, p = E.out3(seg(tt, ti, ti + 0.25)); if (p <= 0) return; last = [x + w / 2, y - h / 2];
    slab(g, x, y - h * p, x + w, y, mixv('#a08a68', '#6a86a4', c), '#4a4038', { sw: 6, lw: 2.2, seed: i }); padlock(g, x + w / 2, y - h * p * 0.25, 0.16, 0); });
  person(g, 1750, 1050, 1.1, { who: 'keeper', L: { lx: -0.7, ly: -0.5 }, reachL: last ? [1640, clamp(last[1], 500, 800)] : undefined, armR: [1.5, 1.45], look: [-1, -0.2], smile: 0.1, brow: -0.3, blink: blinkAt(tt, 5) });
  const lamp = g.createRadialGradient(1500, 300, 80, 1500, 300, 1500); lamp.addColorStop(0, css('#0a0c18', 0)); lamp.addColorStop(1, css('#0a0c18', 0.35)); g.fillStyle = lamp; g.fillRect(-200, -200, 2400, 1600);
  g.restore();
}, { in: { type: 'dissolve', dur: 0.8 } });
