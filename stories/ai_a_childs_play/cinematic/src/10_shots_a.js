// ================= A Child's Play: shots 1 to 4 (the machine hall, the playroom, the constellation, the lesson) =================
function overlay(g, t) {
  const c0 = said(1, 0.5), a = Math.min(seg(t, c0, c0 + 0.6), 1 - seg(t, CUE.play - 0.9, CUE.play - 0.3));
  if (a > 0) { caption(g, 'Ravi Kashyap, “Artificial Intelligence: A Child’s Play”', { x: 96, y: 118, align: 'left', size: 44, weight: 600, a }); caption(g, 'Technological Forecasting & Social Change, 2021', { x: 99, y: 160, align: 'left', size: 28, italic: true, a: a * 0.92 }); }
  const e = seg(t, said(9, 1) + 1.6, said(9, 1) + 2.8);
  if (e > 0) { caption(g, 'Artificial Intelligence: A Child’s Play', { y: 250, size: 88, weight: 600, a: e }); caption(g, 'after the paper by Ravi Kashyap · Technological Forecasting & Social Change, 2021', { y: 312, size: 32, italic: true, a: e * 0.92 }); }
}

// ---------- 1. The machine hall. A real 3D aisle of server towers; the camera pulls back and down from the great machine to a child on the floor. ----------
shot('lab', CUE.lab, CUE.play, () => {
  const r = RNG(11);
  return { back: makePlate(0, 0, W, H, 1, g => { paintRegion(g, rectP(0, 0, W, H), '#0f1b22', r, { size: 70, dens: 1.3, a: 0.25, cols: ['#0f1b22', '#152630', '#0b141a'], ang: 1.57, angVar: 0.5, stretch: 3 }); paperOver(g, W, H, 0.3); }) };
}, (g, local, t, S) => {
  const tt = on2(t), k = E.io3(seg(t, 1.0, 4.6)), k2 = E.io2(seg(t, 4.6, CUE.play));
  const pos = lerp3(lerp3([0, 3.3, 3.0], [1.25, 1.05, -1.5], k), [0.6, 0.82, 0.9], k2), at = lerp3([0, 2.7, 14], [0.12, 0.6, 3.2], k);
  const Pj = cam3(pos, at, 1150), col = P.inkCool;
  plateDraw(g, S.back);
  const hz = Pj([pos[0], 0, pos[2] + 400]); g.fillStyle = '#15242c'; g.fillRect(0, hz[1], W, H - hz[1]);
  // the far wall and the great machine's eye
  const wall = proj(Pj, [[-12, 0, 26], [12, 0, 26], [12, 12, 26], [-12, 12, 26]]); if (wall) fillPts(g, wall, '#0b1318');
  const eye = Pj([0, 5.6, 26]);
  if (eye) { const R = eye[2] * 2.9, pu = 0.75 + 0.25 * Math.sin(t * 1.7); glowDot(g, eye[0], eye[1], R * 2.3, '#ff9a5a', 0.22 * pu); fillPts(g, ring(eye[0], eye[1], R, R, 40), '#1c2a33'); inkLoop(g, ring(eye[0], eye[1], R, R, 40), R * 0.05, { col });
    fillPts(g, ring(eye[0], eye[1], R * 0.62, R * 0.62, 36), css(mixv('#c8553a', '#ffb070', pu))); fillPts(g, ring(eye[0], eye[1], R * 0.3, R * 0.3, 24), '#160d0c');
    for (let i = 0; i < 12; i++) { const an = i / 12 * TAU + 0.1; ink(g, [[eye[0] + Math.cos(an) * R * 1.05, eye[1] + Math.sin(an) * R * 1.05], [eye[0] + Math.cos(an) * R * 1.3, eye[1] + Math.sin(an) * R * 1.3], [eye[0] + Math.cos(an) * R * 1.55, eye[1] + Math.sin(an) * R * 1.6]], R * 0.05, { col: '#22343e', seed: i }); } }
  // floor grid
  for (let x = -9; x <= 9; x += 1.5) { const a = Pj([x, 0, pos[2] + 0.6]), b = Pj([x, 0, 26]); if (a && b) ink(g, [a, [(a[0] + b[0]) / 2, (a[1] + b[1]) / 2], b], 2.2, { col: '#3d6470', a: 0.4, seed: x * 2 | 0 }); }
  for (let z = 0; z <= 26; z += 2) { if (z < pos[2] + 0.6) continue; const a = Pj([-9, 0, z]), b = Pj([9, 0, z]); if (a && b) ink(g, [a, [(a[0] + b[0]) / 2, (a[1] + b[1]) / 2], b], Math.max(1, a[2] * 0.012), { col: '#3d6470', a: 0.4, seed: z }); }
  // two rows of towers, far to near
  const tower = (i, sd) => {
    const z0 = 1 + i * 2.7, z1 = z0 + 1.7, xi = sd * 2.9, xo = sd * 4.3, h = 3.5 + 0.9 * hash(i, 3 + sd);
    const side = proj(Pj, [[xi, 0, z0], [xi, 0, z1], [xi, h, z1], [xi, h, z0]]), front = proj(Pj, [[xi, 0, z0], [xo, 0, z0], [xo, h, z0], [xi, h, z0]]);
    const lw = side ? clamp(side[0][2] * 0.014, 1, 3.2) : 1;
    if (side) { cels(g, side, { base: '#1d3038', sh: '#1d3038', sw: 0, line: col, lw, seed: i + 3 });
      for (let rw = 0; rw < 9; rw++) for (let cc = 0; cc < 3; cc++) { const hsh = hash(i * 31 + rw * 7 + cc, 9 + sd + Math.floor(t * 2.5 + hash(rw + cc * 5 + i, 4) * 3)), y0 = 0.35 + rw * 0.33, zz = z0 + 0.25 + cc * 0.45;
        const q = proj(Pj, [[xi, y0, zz], [xi, y0, zz + 0.28], [xi, y0 + 0.12, zz + 0.28], [xi, y0 + 0.12, zz]]); if (q) fillPts(g, q, hsh > 0.82 ? '#ffb46a' : hsh > 0.45 ? '#6fd0d8' : '#2b4a54'); } }
    if (front) cels(g, front, { base: '#2a4450', sh: '#22384a', sw: lw * 3, L: LIGHT, line: col, lw, seed: i + 9 });
  };
  for (let i = 8; i >= 0; i--) { tower(i, -1); tower(i, 1); }
  // the robot on test, wired to the machine, under a board of failed tests
  const rp = Pj([0, 0, 8.5]), pan = proj(Pj, [[-1.5, 1.9, 8.5], [1.5, 1.9, 8.5], [1.5, 3.1, 8.5], [-1.5, 3.1, 8.5]]);
  if (rp && pan) {
    const bl = (u, v) => [lerp(lerp(pan[3][0], pan[2][0], u), lerp(pan[0][0], pan[1][0], u), v), lerp(lerp(pan[3][1], pan[2][1], u), lerp(pan[0][1], pan[1][1], u), v)], kk = rp[2];
    for (const sx of [-1.3, 0, 1.3]) { const c = proj(Pj, [[sx * 0.15, 1.15, 8.5], [sx * 1.9, 2.4, 8.5], [sx * 2.4, 7.5, 8.5]]); if (c) ink(g, catmull(c, false, 6), kk * 0.035, { col: '#22343e', t0: 0.02, t1: 0.02, min: 0.8, seed: sx + 3 | 0 }); }
    cels(g, pan, { base: '#0d171d', sh: '#0d171d', sw: 0, line: col, lw: clamp(kk * 0.02, 1, 3) });
    for (let i = 0; i < 4; i++) { const v = 0.2 + i * 0.2, on = seg(tt, 0.5 + i * 0.7, 0.7 + i * 0.7); ink(g, [bl(0.1, v), bl(0.4, v), bl(0.68, v)], kk * 0.05, { col: '#4f8f9a', a: 0.8, seed: i });
      if (on > 0) { const c = bl(0.84, v), d = kk * 0.09; ink(g, [[c[0] - d, c[1] - d], c, [c[0] + d, c[1] + d]], kk * 0.045, { col: '#e2553f', seed: i + 4 }); ink(g, [[c[0] + d, c[1] - d], c, [c[0] - d, c[1] + d]], kk * 0.045, { col: '#e2553f', seed: i + 8 }); } }
    const pl = proj(Pj, ring(0, 8.5, 0.9, 0.9, 20).map(p => [p[0], 0.02, p[1]])); if (pl) cels(g, pl, { base: '#22363f', sh: '#22363f', sw: 0, line: col, lw: 1.4 });
    robot(g, rp[0], rp[1], kk / 316, { line: col, eyeCol: '#8fc4d4', droop: 0.75, look: [0, 0.8], worry: 0.8, smile: -0.6, tilt: 0.05, blink: blinkAt(tt, 3) });
    g.fillStyle = css('#0f1b22', 0.38); g.fillRect(rp[0] - kk * 1.2, rp[1] - kk * 1.5, kk * 2.4, kk * 1.7);       // the hall's cold haze over the far figure
  }
  // the child, in a pool of warm light, building a tower of blocks
  const kp = Pj([0.3, 0, 3.2]);
  if (kp && kp[3] > 0.9) {
    for (const [R, a] of [[1.7, 0.1], [1.15, 0.12], [0.7, 0.12]]) { const pool = proj(Pj, ring(0.2, 3.15, R, R, 28).map(p => [p[0], 0, p[1]])); if (pool) fillPts(g, pool, css('#ffc57a', a)); }
    const kk = kp[2], s = kk / 316, tP = CUE['lab-say2'] + 2.2, up = E.out3(seg(tt, tP - 1.0, tP - 0.5)), down = E.io2(seg(tt, tP - 0.4, tP)), lookUp = E.out3(seg(tt, tP + 1.6, tP + 2.1));
    const bp = i => Pj([-0.04, 0.08 + i * 0.16, 3.08]), top = bp(2), sz = kk * 0.16;
    for (let i = 0; i < 2; i++) { const b = bp(i); blockP(g, b[0], b[1], sz, i, i ? -0.05 : 0.03); }
    const lap = [kp[0] - 34 * s, kp[1] - 52 * s], hold = [top[0] + 6 * s, top[1] - 150 * s * up * (1 - down) - 6 * s * (1 - up)], held = tt < tP;
    const hand = held ? (up > 0 ? [lerp(lap[0], hold[0], up), lerp(lap[1], hold[1], up)] : lap) : kf(tt, [[tP, [top[0], top[1]]], [tP + 0.5, [top[0] + 10 * s, top[1] - 30 * s], E.out3], [tP + 1.2, lap, E.io2]]);
    if (!held) blockP(g, top[0], top[1], sz, 2, 0.04);
    kid(g, kp[0], kp[1], s, { sit: 1, reachL: hand, armR: [1.05, 1.5], tilt: lerp(0.1, -0.04, lookUp), look: [lerp(-0.8, 0.5, lookUp), lerp(0.7, -0.5, lookUp)], brow: lookUp * 0.6, smile: 0.3 + 0.6 * lookUp, mouth: lookUp > 0.5 ? 0.5 : 0, blink: blinkAt(tt, 1) });
    if (held) blockP(g, hand[0] - 2 * s, hand[1] + 2 * s, sz, 2, 0.2 * (1 - down));
  }
  motes(g, t, 26, 4, [0, 100, W, 800], '#a8d8e8', 0.22);
});

// ---------- 2. The playroom. She pokes, drops, tastes and asks why; each try throws off a little light, and the lights begin to join. ----------
const PLAY = { kid: [820, 934], s: 1.25, ball: [992, 886], blockHold: [704, 742], blockLand: [668, 912], spoon: [902, 946] };
const playT = f => said(2, f);
// the acting follows the words but never crowds: each try gets at least a second to itself, whatever the voice's pace
const PT = (() => { const o = { poke: playT(0.335) }; o.drop = Math.max(playT(0.44), o.poke + 1.1); o.taste = Math.max(playT(0.535), o.drop + 1.2); o.why = Math.max(playT(0.64), o.taste + 1.3); o.play = Math.max(playT(0.74), o.why + 1.0); o.learn = Math.max(playT(0.88), o.play + 1.6); return o; })();
const PDOT = (() => {                                                // where each light is born, and when
  const src = [[PLAY.ball, PT.poke], [PLAY.blockLand, PT.drop], [[826, 770], PT.taste], [[820, 520], PT.why]], out = src.map(([p, tb]) => ({ p, t: tb + 0.15 }));
  const more = [[1300, 880], [520, 300], [1450, 320], [300, 880], [1100, 420], [640, 620], [1560, 760], [980, 240], [420, 520], [1240, 620]];
  more.forEach((p, i) => out.push({ p, t: i < 3 ? PT.play + i * 0.4 : Math.max(CUE['play-say2'], PT.learn) + 0.4 + (i - 3) * 0.6 }));
  out.forEach((d, i) => { const a = i * 2.4 + 0.5, rr = 70 + 150 * hash(i, 7); d.c = [850 + Math.cos(a) * rr * 1.7, 330 + Math.sin(a) * rr * 0.8]; });
  return out;
})();
const pdotAt = (i, t) => { const d = PDOT[i], k = E.out3(seg(t, d.t, d.t + 1.5)); return [lerp(d.p[0], d.c[0], k) + 9 * n1(t * 0.35 + i * 3, 5), lerp(d.p[1], d.c[1], k) - 40 * Math.sin(k * Math.PI) + 9 * n1(t * 0.3 + i * 5, 6)]; };
shot('play', CUE.play, CUE.stars, () => {
  const r = RNG(21);
  const far = makePlate(-260, -360, 2440, 1260, 1.2, g => {
    paintRegion(g, rectP(-260, -360, 2180, 900), '#efd9b0', r, { size: 56, dens: 1.2, a: 0.22, cols: ['#efd9b0', '#f5e3c0', '#e4c898'], ang: 1.3, angVar: 1.4, stretch: 2.6 });
    for (let i = 0; i < 130; i++) { const x = -240 + r() * 2400, y = -340 + r() * 1040; dab(g, x, y, 16 + r() * 10, 9 + r() * 5, r() * 3, r() < 0.5 ? '#e2a98a' : '#b9cfa8', 0.3, r); }
    windowP(g, r, { x: 1290, y: 110, w: 400, h: 430, sky: [[0, '#8fc2e0'], [430, '#e9f0dc']], paint: (gg, rr) => { cumulus(gg, 1560, 250, 240, 70, { sh: '#b9c6d8', mid: '#e9ece8', lit: '#fffaf0', hi: '#ffffff', base: '#a8b8cc' }, rr, { n: 4 }); crown(gg, 1350, 500, 150, 110, ['#3f6a44', '#5a8a52', '#7fae62', '#a8cf7a'], rr, {}); } });
    shelf(g, r, 250, 330, 560, ['#c9553f', '#5f9f9a', '#e8b13a', '#7f9ad0', '#9a6a8a'], 16);
    slab(g, 930, 150, 1160, 330, '#fbf4e2', '#e0d3b6', { sw: 5, seed: 12 }); for (const [cx, cy, c] of [[1000, 250, '#e8b13a'], [1080, 230, '#d9553f'], [1045, 285, '#5f9f9a']]) dab(g, cx, cy, 70, 40, r() * 3, c, 0.75, r);
    g.save(); g.globalCompositeOperation = 'soft-light'; fillPts(g, [[1180, 560], [1700, 560], [1500, 900], [900, 900]], css(P.sun, 0.5)); g.restore();
    paperOver(g, 2440, 1260, 0.3);
  });
  const mid = makePlate(-260, 742, 2440, 520, 1.2, g => {
    paintRegion(g, rectP(-260, 742, 2180, 1262), '#c99a62', r, { size: 46, dens: 1.5, a: 0.3, cols: ['#c99a62', '#d6aa72', '#b5854e'], stretch: 4.5, angVar: 0.08 });
    for (let i = 1; i < 6; i++) seam(g, [[-260, 770 + i * i * 13], [900, 772 + i * i * 13], [2180, 770 + i * i * 13]], 1.8, '#7a5632', 50 + i, 0.5);
    slab(g, -260, 742, 2180, 772, '#f6ecd6', '#cdbf9f', { sw: 4, lw: 2, seed: 7, rough: 0.7 });
    paintRegion(g, ring(880, 950, 640, 104, 60), '#7fa6a0', r, { size: 30, dens: 2, a: 0.3, cols: ['#7fa6a0', '#8fb6ae', '#6a928c'], stretch: 3, edge: 5, edgeCol: '#f3e6c8', edgeA: 0.9 });
    paintRegion(g, ring(880, 950, 520, 78, 60), '#e9d9b4', r, { size: 24, dens: 1.2, a: 0.25, cols: ['#e9d9b4', '#f3e6c8'] }); paintRegion(g, ring(880, 950, 470, 66, 60), '#7fa6a0', r, { size: 30, dens: 2, a: 0.3, cols: ['#7fa6a0', '#8fb6ae', '#6a928c'], stretch: 3 });
    g.save(); g.globalCompositeOperation = 'soft-light'; fillPts(g, [[900, 772], [1500, 772], [1250, 1262], [450, 1262]], css(P.sun, 0.45)); g.restore();
    paperOver(g, 2440, 520, 0.3);
  });
  const fg = makePlate(-400, 620, 2720, 620, 1, g => {
    slab(g, -330, 800, 150, 1240, '#8a6240', '#5e4028', { sw: 14, lw: 4, seed: 3 }); for (let i = 0; i < 3; i++) seam(g, [[-320, 880 + i * 110], [140, 884 + i * 110]], 3, '#4a301c', i, 0.7);
    blockP(g, 40, 742, 120, 3, 0.2); blockP(g, -110, 760, 100, 0, -0.15);
    cels(g, catmull([[1900, 1240], [1930, 900], [2050, 820], [2200, 880], [2260, 1240]], true, 6), { base: '#c9553f', sh: '#96392a', sw: 16, L: LIGHT, line: P.ink, lw: 4, seed: 5 });
    paperOver(g, 2720, 620, 0.3);
  });
  return { far, mid, fg };
}, (g, local, t, S) => {
  const tt = on2(t), s2 = CUE['play-say2'], r0 = PT.learn - 0.8, rise = E.io2(seg(t, r0, r0 + 3.2)), u = seg(t, CUE.play, r0), drift = seg(t, r0 + 3.2, CUE.stars);
  const cx = lerp(lerp(950, 910, E.io2(u)), 870, rise), cy = lerp(lerp(730, 705, u), 610 - 50 * drift, rise), z = lerp(lerp(1.36, 1.46, E.io2(u)), 1.02 + 0.05 * drift, rise);
  g.save(); layer(g, cx, cy, z, 0.86); plateDraw(g, S.far); g.restore();
  g.save(); layer(g, cx, cy, z, 1); plateDraw(g, S.mid);
  const [kx, ky] = PLAY.kid, s = PLAY.s, tPoke = PT.poke, tDrop = PT.drop, tTaste = PT.taste, tWhy = PT.why, tPlay = PT.play, tLearn = PT.learn;
  const restR = [kx + 62, ky - 66], restL = [kx - 62, ky - 66], mouthP = [kx + 14, ky - 150];
  // the ball: poked, it rolls off and comes to rest
  const roll = kf(tt, [[tPoke, 0], [tPoke + 0.9, 250, E.out3], [tPoke + 1.6, 232]]), bx = PLAY.ball[0] + roll;
  g.fillStyle = css('#3a4a48', 0.22); g.beginPath(); g.ellipse(bx, 934, 46, 9, 0, 0, TAU); g.fill(); ballP(g, bx, PLAY.ball[1], 46, roll / 46);
  duckP(g, 1330, 940, 0.9);
  // the block: lifted high, let go, a bounce, at rest
  const lift = E.out3(seg(tt, tDrop - 1.1, tDrop - 0.5)), fell = tt >= tDrop, fy = kf(tt, [[tDrop, PLAY.blockHold[1]], [tDrop + 0.33, PLAY.blockLand[1], E.in2], [tDrop + 0.5, PLAY.blockLand[1] - 46, E.out2], [tDrop + 0.68, PLAY.blockLand[1], E.in2], [tDrop + 0.78, PLAY.blockLand[1] - 10, E.out2], [tDrop + 0.88, PLAY.blockLand[1], E.in2]]);
  const handL = fell ? kf(tt, [[tDrop, PLAY.blockHold], [tDrop + 0.25, [PLAY.blockHold[0] - 8, PLAY.blockHold[1] - 16], E.out3], [tDrop + 1.3, [PLAY.blockHold[0] - 8, PLAY.blockHold[1] - 16]], [tDrop + 1.9, restL]]) : [lerp(restL[0], PLAY.blockHold[0], lift), lerp(restL[1], PLAY.blockHold[1], lift)];
  if (fell) { g.fillStyle = css('#3a4a48', 0.2); g.beginPath(); g.ellipse(lerp(PLAY.blockHold[0], PLAY.blockLand[0], seg(tt, tDrop, tDrop + 0.33)), 938, 34, 7, 0, 0, TAU); g.fill(); blockP(g, lerp(PLAY.blockHold[0], PLAY.blockLand[0], seg(tt, tDrop, tDrop + 0.33)), fy, 56, 0, kf(tt, [[tDrop, 0.1], [tDrop + 0.33, 0.5], [tDrop + 0.68, 1.45], [tDrop + 0.88, 1.5708]])); }
  // right hand: a wind-up and a poke, then the spoon to the mouth
  const pk = [PLAY.ball[0] - 50, PLAY.ball[1] - 30];
  const handR = kf(tt, [[tPoke - 0.75, restR], [tPoke - 0.3, [restR[0] - 16, restR[1] - 26], E.io2], [tPoke, pk, E.out3], [tPoke + 0.5, [pk[0] + 12, pk[1]]], [tPoke + 1.0, restR, E.io2], [tTaste - 1.0, restR], [tTaste - 0.55, [PLAY.spoon[0] - 4, PLAY.spoon[1] - 44], E.out3], [tTaste - 0.4, [PLAY.spoon[0] - 4, PLAY.spoon[1] - 44]], [tTaste, mouthP, E.out3], [tTaste + 1.0, mouthP], [tWhy + 0.2, [kx + 96, ky - 120], E.io2], [tPlay - 0.2, [kx + 96, ky - 120]]]);
  const spoonHeld = tt > tTaste - 0.45, clap = tt > tPlay && tt < tLearn ? Math.sin((tt - tPlay) * 13) : 0, joy = seg(tt, tPlay, tPlay + 0.3) * (1 - seg(tt, tLearn - 0.3, tLearn)), why = seg(tt, tWhy - 0.15, tWhy + 0.1), up = E.io2(seg(tt, tLearn - 0.2, tLearn + 0.6));
  if (!spoonHeld) spoonP(g, PLAY.spoon[0] - 50, PLAY.spoon[1], 0.8, -0.1);
  const tasting = tt > tTaste && tt < tTaste + 1.0;
  const o = { sit: 1, bob: -6 * Math.abs(clap) * joy, tilt: 0.08 * Math.sin(tt * 0.9) * (1 - up) - 0.07 * up + (tasting ? 0.1 : 0), look: tt < tPoke + 1 ? [0.9, 0.5] : tt < tDrop + 1 ? [-0.9, tt < tDrop ? -0.4 : 0.9] : tt < tTaste + 1 ? [0.4, 0.6] : tt < tPlay ? [0, -0.9] : [0.1 * up, -0.9 * up],
    brow: Math.max(why, 0.5 * up), smile: 0.5 + 0.4 * joy, mouth: tasting ? 0 : joy > 0.5 ? 0.7 : fell && tt < tDrop + 0.9 ? 0.6 : why > 0.5 && tt < tPlay ? 0.45 : up > 0.5 ? 0.4 : 0, blink: blinkAt(tt, 1) && !tasting };
  if (joy > 0.3) { o.reachL = [kx - 30 - 46 * Math.max(0, clap), ky - 190]; o.reachR = [kx + 30 + 46 * Math.max(0, clap), ky - 190]; }
  else { o.reachL = up > 0 && tt > tLearn - 0.2 ? [lerp(restL[0], kx - 84, up), lerp(restL[1], ky - 250, up)] : handL; o.reachR = tt >= tPlay ? restR : handR; }
  g.fillStyle = css('#3a4a48', 0.2); g.beginPath(); g.ellipse(kx, ky + 4, 130, 16, 0, 0, TAU); g.fill();
  const h = kid(g, kx, ky, s, o);
  if (!fell && lift > 0) blockP(g, h.L[0], h.L[1] - 34, 56, 0, 0.1);
  if (spoonHeld && tt < tPlay) spoonP(g, h.R[0], h.R[1], 0.8, tasting || tt < tTaste ? lerp(-0.3, -2.5, seg(tt, tTaste - 0.4, tTaste)) : -1.2);
  if (why > 0 && tt < tLearn + 2) txt(g, '?', kx + 6, ky - 420 - 14 * E.out3(why), 120 * E.out3(why), '#e2674a', why * (1 - seg(tt, tPlay + 0.4, tPlay + 1)), { rot: 0.12 });
  g.restore();
  // the lights: one for each thing tried, drifting up to gather; then they join
  g.save(); layer(g, cx, cy, z, 1);
  const link = seg(tt, tLearn, tLearn + 1.5), born = i => tt >= PDOT[i].t;
  for (let i = 1; i < PDOT.length; i++) { const j = i < 4 ? i - 1 : i % 2 ? i - 1 : i - 3; if (!born(i)) continue; const lk = i < 4 ? clamp(link * 3 - (i - 1)) : seg(tt, PDOT[i].t + 1.2, PDOT[i].t + 1.9); if (lk <= 0) continue;
    const a = pdotAt(j, tt), b = pdotAt(i, tt); ink(g, [a, [lerp(a[0], b[0], lk * 0.5), lerp(a[1], b[1], lk * 0.5)], [lerp(a[0], b[0], lk), lerp(a[1], b[1], lk)]], 7, { col: '#e39a2e', a: 0.9, t0: 0.05, t1: 0.05, min: 0.6, seed: i }); }
  for (let i = 0; i < PDOT.length; i++) if (born(i)) { const p = pdotAt(i, tt), pop = E.out3(seg(tt, PDOT[i].t, PDOT[i].t + 0.3)); spark(g, p[0], p[1], 24 * pop * (1 + 0.5 * (1 - seg(tt, PDOT[i].t, PDOT[i].t + 0.5))), SPK[i % 6], 1, tt * 0.6 + i); }
  g.restore();
  g.save(); layer(g, cx, cy, z, 1.3); plateDraw(g, S.fg); g.restore();
  motes(g, t, 24, 6, [800, 100, 1000, 700], '#fff2d4', 0.3);
}, { in: { type: 'dip', dur: 1.0, color: '#fff2d4' } });

// ---------- 3. The constellation. The camera flies through the pieces she has gathered; lines join them, and one path lights up: a decision. ----------
shot('stars', CUE.stars, CUE.school, () => {
  const r = RNG(31), N = 84, nodes = [];
  const back = makePlate(0, 0, W, H, 1, g => { paintSky(g, W, H, [[0, '#141a3c'], [520, '#2a2a5c'], [900, '#5a3f6c'], [1080, '#8a5a6a']], r, { n: 2200, var: 7 }); for (let i = 0; i < 260; i++) { g.fillStyle = css('#f4f0ff', 0.2 + 0.5 * r()); g.beginPath(); g.arc(r() * W, r() * H, 0.6 + r() * 1.5, 0, TAU); g.fill(); } paperOver(g, W, H, 0.3); });
  for (let i = 0; i < N; i++) { const a = r() * TAU, e = Math.acos(2 * r() - 1), rad = 2 + 4.6 * Math.cbrt(r()); nodes.push({ p: [rad * Math.sin(e) * Math.cos(a), rad * Math.cos(e) * 0.7, rad * Math.sin(e) * Math.sin(a)], col: SPK[i % 6], size: 0.07 + 0.07 * r() }); }
  const d2 = (a, b) => (a.p[0] - b.p[0]) ** 2 + (a.p[1] - b.p[1]) ** 2 + (a.p[2] - b.p[2]) ** 2, edges = [], seen = new Set(), adj = nodes.map(() => []);
  nodes.forEach((n, i) => { nodes.map((m, j) => [d2(n, m), j]).filter(e => e[1] !== i).sort((a, b) => a[0] - b[0]).slice(0, 2).forEach(([, j]) => { const key = Math.min(i, j) + '-' + Math.max(i, j); if (!seen.has(key)) { seen.add(key); edges.push([i, j]); adj[i].push(j); adj[j].push(i); } }); });
  // the decision: the longest shortest path from node 0 through its own cluster
  const prev = { 0: -1 }, q = [0]; let last = 0; while (q.length) { const c = q.shift(); last = c; for (const n of adj[c]) if (!(n in prev)) { prev[n] = c; q.push(n); } }
  const pathN = []; for (let c = last; c !== -1; c = prev[c]) pathN.unshift(c);
  return { back, nodes, edges, pathN };
}, (g, local, t, S) => {
  const tt = on2(t), D = CUE.school - CUE.stars, u = local / D, an = lerp(-2.0, -0.75, E.io2(u)), rad = lerp(15, 8.6, E.io2(u));
  const pos = [Math.cos(an) * rad, lerp(3.2, 1.0, u), Math.sin(an) * rad], Pj = cam3(pos, [0, 0.2 * Math.sin(u * 3), 0], 1100);
  plateDraw(g, S.back);
  const tJoin = said(4, 0.2), tDec = said(4, 0.52), tCol = said(4, 0.72), N = S.nodes.length;
  const arrive = i => i < 14 ? CUE.stars - 2 : i < 56 ? CUE.stars + 0.2 + (i - 14) * 0.07 : tCol + (i - 56) * 0.09;
  const where = i => { const n = S.nodes[i], k = E.out3(seg(t, arrive(i), arrive(i) + 1.3)); return k <= 0 ? null : [n.p[0] * lerp(3.4, 1, k), n.p[1] * lerp(3.4, 1, k) + 0.12 * Math.sin(t * 0.7 + i), n.p[2] * lerp(3.4, 1, k)]; };
  const sp = S.nodes.map((n, i) => { const w = where(i); return w ? Pj(w) : null; });
  for (let i = 0; i < 140; i++) { const q = Pj([(hash(i, 1) - 0.5) * 30, (hash(i, 2) - 0.5) * 16, (hash(i, 3) - 0.5) * 30]); if (q) { g.fillStyle = css('#cfd8ff', clamp(0.05 * q[2] / 30, 0.08, 0.5)); g.beginPath(); g.arc(q[0], q[1], clamp(q[2] * 0.012, 0.6, 5), 0, TAU); g.fill(); } }
  S.edges.forEach(([a, b], j) => { const k = seg(tt, Math.max(tJoin + j * 0.03, arrive(a) + 1.2, arrive(b) + 1.2), Math.max(tJoin + j * 0.03, arrive(a) + 1.2, arrive(b) + 1.2) + 0.5); if (k <= 0 || !sp[a] || !sp[b]) return;
    const A = sp[a], Bq = sp[b], e = [lerp(A[0], Bq[0], k), lerp(A[1], Bq[1], k)]; ink(g, [A, [(A[0] + e[0]) / 2, (A[1] + e[1]) / 2], e], clamp((A[2] + Bq[2]) * 0.012, 1.2, 7), { col: '#e8e2ff', a: clamp((A[2] + Bq[2]) / 500, 0.25, 0.7), t0: 0.05, t1: 0.05, min: 0.6, seed: j }); });
  const pn = S.pathN, step = 2.0 / Math.max(1, pn.length - 1);
  for (let i = 1; i < pn.length; i++) { const k = seg(tt, tDec + (i - 1) * step, tDec + i * step), A = sp[pn[i - 1]], Bq = sp[pn[i]]; if (k <= 0 || !A || !Bq) continue; const e = [lerp(A[0], Bq[0], k), lerp(A[1], Bq[1], k)];
    glowDot(g, e[0], e[1], 40, '#ffd36a', 0.5); ink(g, [A, [(A[0] + e[0]) / 2, (A[1] + e[1]) / 2], e], clamp((A[2] + Bq[2]) * 0.03, 4, 16), { col: '#ffd36a', t0: 0.03, t1: 0.03, min: 0.75, seed: i + 50 }); }
  const order = sp.map((q, i) => [q, i]).filter(e => e[0]).sort((a, b) => b[0][3] - a[0][3]), endN = pn[pn.length - 1], done = E.out3(seg(tt, tDec + 2.0, tDec + 2.5));
  for (const [q, i] of order) { const n = S.nodes[i], onP = pn.includes(i) && tt > tDec + pn.indexOf(i) * step; spark(g, q[0], q[1], q[2] * n.size * (onP ? 1.5 : 1) * (i === endN ? 1 + 1.6 * done : 1), onP ? '#ffd36a' : n.col, clamp(q[2] / 60, 0.45, 1), t * 0.4 + i); }
  const E2 = sp[endN]; if (E2 && done > 0) { glowDot(g, E2[0], E2[1], 220 * done, '#ffe6a0', 0.45 * done); caption(g, 'a decision', { x: E2[0], y: E2[1] - 70 - 20 * done, size: 44, italic: true, a: done * (1 - seg(t, CUE.school - 1.2, CUE.school - 0.5)) }); }
}, { in: { type: 'dissolve', dur: 1.4 } });

// ---------- 4. The lesson. The child is the teacher. "I don't know" earns a lesson; with confidence it becomes "Let me try!" ----------
shot('school', CUE.school, CUE.dog, () => {
  const r = RNG(41);
  const back = makePlate(-160, -100, 2240, 1280, 1.2, g => {
    paintRegion(g, rectP(-160, -100, 2080, 900), '#e6d3ac', r, { size: 54, dens: 1.1, a: 0.22, cols: ['#e6d3ac', '#eedcb8', '#d8c296'], ang: 1.3, angVar: 1.4 });
    paintRegion(g, rectP(-160, 900, 2080, 1180), '#b88a5a', r, { size: 44, dens: 1.4, a: 0.3, cols: ['#b88a5a', '#c69a68', '#a47848'], stretch: 4.5, angVar: 0.08 });
    for (let i = 1; i < 5; i++) seam(g, [[-160, 900 + i * i * 15], [900, 902 + i * i * 15], [2080, 900 + i * i * 15]], 1.7, '#6f4c2c', 50 + i, 0.45);
    paintRegion(g, rough(rectP(190, 170, 1170, 740), 2, 5, 30), '#2f4a40', r, { size: 60, dens: 1.5, a: 0.2, cols: ['#2f4a40', '#375448', '#28403a'], stretch: 3, angVar: 0.5 });
    for (let i = 0; i < 90; i++) bristle(g, 230 + r() * 900, 210 + r() * 490, 80 + r() * 260, 14 + r() * 30, (r() - 0.5) * 0.5, '#d9e2da', 0.04 + 0.04 * r(), r, 6);
    for (const [a, b, c, d] of [[170, 150, 1190, 172], [170, 738, 1190, 764], [170, 150, 194, 764], [1166, 150, 1190, 764]]) slab(g, a, b, c, d, WD.wood, WD.woodSh, { sw: 6, seed: a + b });
    slab(g, 170, 764, 1190, 784, WD.woodLt, WD.woodSh, { sw: 4, seed: 7 });
    'ABCDEFGH'.split('').forEach((ch, i) => { const x = 250 + i * 122, c = BLOCKS[i % 4]; slab(g, x - 40, 34, x + 40, 118, c[0], c[1], { sw: 5, seed: 20 + i, rough: 1 }); txt(g, ch, x, 80, 56, '#fbf4e2'); });
    windowP(g, r, { x: 1640, y: 250, w: 300, h: 380, sky: [[0, '#8fc2e0'], [420, '#f0ead0']], paint: (gg, rr) => crown(gg, 1880, 600, 160, 120, ['#3f6a44', '#5a8a52', '#7fae62', '#a8cf7a'], rr, {}) });
    g.save(); g.globalCompositeOperation = 'soft-light'; fillPts(g, [[1400, 900], [1900, 900], [1700, 1180], [1000, 1180]], css(P.sun, 0.5)); g.restore();
    paperOver(g, 2240, 1280, 0.3);
  });
  return { back };
}, (g, local, t, S) => {
  const tt = on2(t), D = CUE.dog - CUE.school, u = local / D, f = x => said(5, x), tIDK = f(0.24), tTeach = f(0.5), tConf = f(0.72), tTry = f(0.88);
  const cx = lerp(950, 1030, E.io2(u)), cy = lerp(545, 575, u), z = lerp(1.02, 1.12, E.io2(u));
  g.save(); layer(g, cx, cy, z, 1); plateDraw(g, S.back);
  chalkText(g, 'Why is the sky blue?', 260, 290, 74, 1);
  const dr = seg(tt, tTeach, tConf - 0.3);                                                       // the lesson: a sun, its light, and the scatter
  chalk(g, ring(470, 520, 62, 62, 30).concat([[532, 520]]), 6, clamp(dr * 4), '#f3dc8a', 3);
  for (let i = 0; i < 7; i++) { const an = -0.9 + i * 0.3; chalk(g, [[470 + Math.cos(an) * 84, 520 + Math.sin(an) * 84], [470 + Math.cos(an) * 130, 520 + Math.sin(an) * 130]], 5, clamp(dr * 4 - 1 - i * 0.1), '#f3dc8a', 10 + i); }
  chalk(g, catmull([[630, 500], [690, 470], [740, 520], [790, 480], [840, 530], [885, 500]], false, 8), 6, clamp(dr * 4 - 2), '#a8d8e8', 20);
  for (let i = 0; i < 5; i++) chalk(g, [[670 + i * 48, 560], [658 + i * 48, 640]], 5, clamp(dr * 4 - 2.8 - i * 0.1), '#a8d8e8', 30 + i);
  // the child on her stool, chalk in hand
  slab(g, 920, 800, 1090, 824, WD.woodLt, WD.woodSh, { sw: 5, seed: 3 }); for (const lx of [934, 1060]) slab(g, lx, 824, lx + 18, 960, WD.wood, WD.woodSh, { sw: 4, seed: lx });
  const teach = dr > 0 && dr < 1, turn = seg(tt, tIDK + 0.4, tIDK + 0.8), cheer = seg(tt, tTry + 0.3, tTry + 0.6), hop = cheer * Math.abs(Math.sin((tt - tTry) * 9));
  const kd = kid(g, 1005, 800 - 22 * hop, 1.5, { reachL: teach ? [905, 540 + 36 * Math.sin(tt * 8)] : cheer > 0 ? [930, 420] : [900, 620], reachR: cheer > 0 ? [1080, 420] : null, armR: [1.1, 0.4 * turn + 1.0], bendL: -1, tilt: lerp(-0.08, 0.1, turn) * (1 - cheer), look: teach ? [-0.9, -0.2] : [0.9 * turn - 0.9 * (1 - turn), 0.1], brow: 0.5 * turn, smile: 0.5 + 0.4 * turn, mouth: cheer > 0.5 ? 0.7 : teach && Math.sin(tt * 7) > 0.2 ? 0.35 : 0, blink: blinkAt(tt, 1), stride: 0.3 });
  if (cheer <= 0) slab(g, kd.L[0] - 16, kd.L[1] - 7, kd.L[0] + 14, kd.L[1] + 5, '#f6f2e6', '#cfc9b8', { sw: 2, lw: 1.4, seed: 4, rough: 0.4 });
  // the robot at its little desk
  const idk = seg(tt, tIDK - 0.2, tIDK + 0.15), learn = E.io2(seg(tt, tTeach, tConf)), conf = E.out3(seg(tt, tConf, tConf + 0.6)), go = E.out3(seg(tt, tTry - 0.15, tTry + 0.2));
  const rb = robot(g, 1400, 1010, 1.6, { droop: lerp(0.3, 0.85, idk) * (1 - conf), glow: Math.max(conf * 0.6, go), look: [-0.9, lerp(0.1, 0.8, idk) * (1 - learn) - 0.2 * learn], worry: idk * (1 - learn), eye: go > 0.5 ? 'happy' : 'open', tilt: lerp(0, 0.1, idk) * (1 - learn) - 0.05 * go, bob: -8 * go,
    reachL: go > 0 ? [1260, lerp(820, 380, go)] : null, mouth: go > 0.5 ? 0.8 : 0, smile: lerp(-0.4, 0.8, Math.max(learn, go)), blink: blinkAt(tt, 2) && go < 0.5 });
  slab(g, 1180, 880, 1630, 912, WD.woodLt, WD.woodSh, { sw: 6, lw: 3, seed: 8 }); for (const lx of [1202, 1586]) slab(g, lx, 912, lx + 22, 1040, WD.wood, WD.woodSh, { sw: 5, seed: lx });
  slab(g, 1490, 856, 1610, 880, '#fbf4e2', '#e0d3b6', { sw: 3, lw: 1.8, seed: 9 }); blockP(g, 1230, 852, 54, 2, 0.08);
  bubble(g, rb.head[0] + 40, rb.head[1] - 150, 'I don’t know.', idk * (1 - seg(tt, tTeach - 0.2, tTeach + 0.1)), { dir: 1, size: 52 });
  bubble(g, rb.head[0] + 40, rb.head[1] - 150, 'Let me try!', go, { dir: 1, size: 58, col: '#b3402a' });
  g.restore();
  motes(g, t, 20, 7, [1100, 150, 800, 600], '#fff2d4', 0.28);
}, { in: { type: 'dip', dur: 1.0, color: '#141a3c' } });
