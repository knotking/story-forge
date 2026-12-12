// ================= part two, gravity: the trampoline, the jump, the 1919 eclipse, the two clocks, the black hole, the next question =================
const TR = { cx: 1010, cy: 655, rx: 420, ry: 118 }, GARY = 852;
const MARB = [['#5fae6a', '#3a7a44'], ['#f0a03c', '#b06c1c'], ['#e07aa0', '#a84870']];
function marble(g, x, y, r, k) { ball(g, x, y, r, 0.6 + k, { col: MARB[k % 3][0], sh: MARB[k % 3][1], rim: '#ffffff', stripe: '#ffffff' }); }
// where a marble is, tau seconds after it was let go at the rim: it circles the dip, a little faster as it comes in
function marbleAt(tau, i) {
  let th = Math.PI + 0.2 * i, q = 0.92; const dt = 1 / 30;
  for (let s = 0; s < tau; s += dt) { q = 0.36 + 0.56 * Math.exp(-s / 8); th += dt * 1.15 / Math.pow(q, 1.3); }
  return [q * (1 + 0.1 * Math.cos(th - i * 2.1)), th];
}

// ---------- 15. The trampoline. A heavy ball makes a dip; marbles curve round it. A picture of the idea, not the real thing. ----------
shot('trampoline', CUE.trampoline, CUE.jump, () => ({ back: gardenPlate() }), (g, local, t, S) => {
  const tt = on2(t), L1 = LN('trampoline', 1), L2 = LN('trampoline', 2), L3 = LN('trampoline', 3), D = CUE.jump - CUE.trampoline, tb = L1.t + L1.d * 0.42, tl = tb + 0.6, mx = 420;
  g.save(); cam(g, lerp(960, 985, E.io2(local / D)), 544, lerp(1.0, 1.04, E.io2(local / D)));
  plateDraw(g, S.back);
  const tau = t - tl, sag = tau < 0 ? 0 : 56 * (1 - Math.exp(-5 * tau) * Math.cos(13 * tau));
  const tm = [0, 1, 2].map(i => L2.t + 0.2 + i * 1.3), drop = tm.map(x => Math.sin(Math.PI * seg(tt, x - 0.45, x + 0.25)));
  const dropping = Math.max(...drop), fly = seg(t, tb, tl), held = t < tb;
  const bp = held ? [mx + 86, GARY - 214 - 14 * Math.sin(Math.PI * seg(tt, tb - 0.4, tb))] : null;
  const h = person(g, mx, GARY, 1.05, Object.assign({ who: 'mira', look: [1, 0.2], smile: 0.6, brow: 0.3, tilt: 0.06, blink: blinkAt(tt, 3) },
    held ? { reachR: [bp[0] + 30, bp[1] + 26], reachL: [bp[0] - 34, bp[1] + 22], bendL: -1 } : dropping > 0.1 ? { reachR: [lerp(mx + 70, 596, dropping), lerp(GARY - 150, 628, dropping)], lean: 0.05 * dropping } : fly < 1 ? { armR: [-0.3, -0.2], armL: [1.9, 1.5] } : { armR: [1.2, 0.4] }));
  dreamy(g, 1670, GARY + 2, 1.0, 1, tt, Object.assign({ look: [-0.9, 0.1], smile: 0.8, tilt: -0.04 + 0.06 * Math.sin(Math.PI * seg(tt, L3.t + L3.d * 0.5, L3.t + L3.d * 0.6)) }, L3.t + L3.d * 0.62 < tt ? { armL: [Math.PI - 0.5, Math.PI - 0.9], armR: [1.85, 2.25] } : HANDS_BEHIND));
  const heavy = (gg, x, y) => ball(gg, x, y, 46, 0.5, { col: '#56679c', sh: '#36456e', rim: '#a9b8dc', stripe: '#c9d4ee' });
  trampoline(g, TR.cx, TR.cy, TR.rx, TR.ry, sag, (gg, pos) => {
    const ms = tm.map((x, i) => t > x ? marbleAt(t - x, i) : null);
    ms.forEach((m, i) => { if (m && Math.sin(m[1]) < 0) { const p = pos(m[0], m[1]); marble(gg, p[0], p[1] - 11, 14, i); } });
    if (!held) { const c = pos(0, 0), a = [mx + 86, GARY - 214], e = [c[0], c[1] - 36], p = fly < 1 ? [lerp(a[0], e[0], fly), lerp(a[1], e[1], fly) - 170 * Math.sin(Math.PI * fly)] : e; heavy(gg, p[0], p[1]); }
    ms.forEach((m, i) => { if (m && Math.sin(m[1]) >= 0) { const p = pos(m[0], m[1]); marble(gg, p[0], p[1] - 11, 14, i); } });
  });
  if (held) heavy(g, bp[0], bp[1]);
  tm.forEach((x, i) => { if (tt < x && tt > x - 0.45) marble(g, h.R[0] + 4, h.R[1] + 4, 14, i); });
  g.restore();
  tagText(g, 'Only a picture of the idea, not the real thing', 960, 190, 36, fadeIO(tt, L3.t + 0.1, L3.t + L3.d * 0.34), { weight: 500 });
  tagText(g, '1915 · Heavy things bend space and time. That bend is gravity.', 960, 190, 36, fadeIO(tt, L3.t + L3.d * 0.4, CUE.jump - 0.3));
}, { in: { type: 'dip', dur: 1.0, color: '#f6ecd2' } });

// ---------- 16. The jump. In the air she is falling freely: no weight, and her marble floats beside her. ----------
const JUMP = { T: 2.4, c: 0.4, air: 1.6, H: 290 };
shot('jump', CUE.jump, CUE.eclipse, () => ({ back: gardenPlate() }), (g, local, t, S) => {
  const tt = on2(t), L1 = LN('jump', 1), L2 = LN('jump', 2), j0 = L1.t + 0.1, n = Math.floor((CUE.eclipse - 0.8 - j0) / JUMP.T), k = Math.floor((tt - j0) / JUMP.T), p = tt - j0 - k * JUMP.T;
  let jy = 0, sag = 34, bobv = 0, u = -1;
  if (tt >= j0 && k < n) {
    if (p < JUMP.c) { const q = p / JUMP.c; sag = lerp(34, 70, E.out2(q)); bobv = 30 * E.out2(q); }
    else if (p < JUMP.c + JUMP.air) { u = (p - JUMP.c) / JUMP.air; jy = JUMP.H * 4 * u * (1 - u); sag = 8 * Math.exp(-u * 8) * Math.cos(u * 40); }
    else { const q = (p - JUMP.c - JUMP.air) / (JUMP.T - JUMP.c - JUMP.air); sag = lerp(72, 34, E.out2(q)); bobv = 30 * (1 - E.out2(q)); }
  }
  g.save(); cam(g, 985, 520, 1.04);
  plateDraw(g, S.back);
  const inAir = u >= 0, fl = inAir ? Math.pow(Math.sin(Math.PI * u), 0.5) : 0, lookY = inAir ? -1 + jy / JUMP.H * 0.4 : 0;
  const think = seg(tt, L2.t - 0.2, L2.t + 0.3);
  dreamy(g, 1670, GARY + 2, 1.0, 1, tt, Object.assign({ look: [-0.9, lerp(0.2, -0.9, jy / JUMP.H)], smile: 0.9, tilt: -0.05 - 0.05 * jy / JUMP.H }, think > 0.5 ? { armR: [-1.2, -2.0], armL: [1.8, 1.6] } : HANDS_BEHIND));
  if (think > 0) layer(g, think, gg => {          // what he once imagined: someone falling freely, in a falling lift, feels no weight
    for (const [x, y, r] of [[1634, 398, 12], [1606, 366, 19]]) cels(gg, ring(x, y, r, r * 0.9, 14), { base: '#fbf6e6', sh: '#d9d2bc', sw: 3, L: LIGHT, line: P.ink, lw: 2, seed: x });
    cels(gg, scallop(1530, 220, 150, 7, 12, 0.9), { base: '#fbf6e6', sh: '#d9d2bc', sw: 9, L: LIGHT, line: P.ink, lw: 2.6, seed: 5, after: g2 => {
      const dy = ((tt * 46) % 70) - 35, bx = 1530, by = 214 + dy;
      for (let i = 0; i < 4; i++) seam(g2, [[bx - 52 + i * 34, by - 122 - (i % 2) * 14], [bx - 52 + i * 34, by - 92]], 3, P.ink, i, 0.5);
      cels(g2, rectP(bx - 62, by - 84, bx + 62, by + 84), { base: '#cfdbe6', sh: '#9fb0c2', sw: 8, L: LIGHT, line: P.ink, lw: 2.4, seed: 6 });
      const fx = bx - 8, fy = by + 6 + 5 * Math.sin(tt * 2);
      fillPts(g2, ring(fx, fy - 40, 13), css('#eec6a2')); inkLoop(g2, ring(fx, fy - 40, 13), 2, { col: P.ink });
      for (const q of [[[fx, fy - 27], [fx, fy + 14]], [[fx, fy - 16], [fx - 24, fy - 30]], [[fx, fy - 16], [fx + 24, fy - 26]], [[fx, fy + 14], [fx - 16, fy + 42]], [[fx, fy + 14], [fx + 18, fy + 40]]]) ink(g2, q, 5, { col: P.ink, t0: 0.05, t1: 0.2, min: 0.6 });
      ball(g2, bx + 38, by - 34 + 4 * Math.sin(tt * 2 + 1), 9, 0.3, { col: '#c8473c', sh: '#8f2f28', stripe: false });
    } });
    tagText(gg, '1907', 1530, 62, 30, 1);
  });
  let hands = null;
  trampoline(g, TR.cx, TR.cy, TR.rx, TR.ry, sag, (gg, pos) => {
    const c = pos(0, 0);
    if (jy > 20) { gg.fillStyle = css('#0c1220', 0.3 * (1 - 0.5 * jy / JUMP.H)); gg.beginPath(); gg.ellipse(c[0], c[1], 70 - 30 * jy / JUMP.H, 16 - 6 * jy / JUMP.H, 0, 0, TAU); gg.fill(); }
    hands = person(gg, c[0], c[1] + 4 - jy, 1.0, Object.assign({ who: 'mira', bob: bobv, look: [0.3, lookY], smile: 0.8 + 0.2 * fl, mouth: 0.5 * fl, brow: 0.3 + 0.7 * fl, blink: !inAir && blinkAt(tt, 3), float: fl, sway: 0, lift: 0.7 * fl, tilt: 0.04 * Math.sin(tt * 3) },
      inAir ? { armL: [Math.PI + 0.5 - 0.3 * fl, Math.PI + 0.9 - 0.2 * fl], armR: [-0.35 + 0.2 * fl, -0.2] } : { armL: [2.2, 1.2], armR: [0.95, 1.9] }));
  }, { wide: 0.3 });
  const fp = [TR.cx + 132, TR.cy + sag + 4 - jy - 226], kk = inAir ? seg(u, 0.06, 0.24) * (1 - seg(u, 0.82, 0.97)) : 0, mp = [lerp(hands.R[0] + 4, fp[0], kk), lerp(hands.R[1] + 2, fp[1], kk)];
  if (kk > 0.5) { glow(g, mp[0], mp[1], 44, '#ffffff', 0.5); sparks(g, mp[0], mp[1], 34, tt, 4, css('#ffffff'), 5, 0.8); }
  marble(g, mp[0], mp[1], 15, 1);
  g.restore();
  tagText(g, 'In the air, falling freely: no weight', 400, 468, 34, fadeIO(tt, L1.t + L1.d * 0.3, L2.t - 0.2));
}, { in: { type: 'dissolve', dur: 0.6 } });

// ---------- 17. The eclipse of 29 May 1919. Starlight passing the Sun is bent, so the star seems to have moved. ----------
const eclY = x => 868 - 46 * Math.exp(-Math.pow((x - 420) / 560, 2));
shot('eclipse', CUE.eclipse, CUE.stairs, () => {
  const r = RNG(1919);
  const back = makePlate(-60, -60, 2040, 1200, 1.2, g => {
    g.save(); g.translate(-60, -60); paintSky(g, 2040, 860, [[0, '#10163a'], [300, '#222a62'], [560, '#4f4686'], [720, '#b8705e'], [800, '#f0b070'], [860, '#f6cf90']], r, { n: 1600, var: 7 }); g.restore();
    for (let i = 0; i < 320; i++) { const x = -60 + r() * 2040, y = -60 + Math.pow(r(), 1.3) * 600, s = r() < 0.06 ? 2.8 + r() * 1.6 : 0.8 + r() * 1.4; g.fillStyle = css(r() < 0.3 ? '#ffe9c4' : '#f4f6ff', 0.45 + 0.5 * r()); g.beginPath(); g.arc(x, y, s, 0, TAU); g.fill(); }
    paintRegion(g, rectP(-60, 770, 1980, 900), '#3f5a80', r, { size: 26, dens: 2.2, stretch: 5, a: 0.34, angVar: 0.06, colAt: (x, y, rr) => jit(stopsAt([[770, '#c98a70'], [800, '#6a6a92'], [900, '#2f4468']], y), rr, 10) });
    for (let i = 0; i < 50; i++) bristle(g, -60 + r() * 2040, 776 + r() * 90, 60 + r() * 140, 3 + r() * 5, (r() - 0.5) * 0.04, '#f6cf90', 0.25 + 0.3 * r(), r, 4);
    const hill = [[-60, 1180]]; for (let x = -60; x <= 1980; x += 16) hill.push([x, eclY(x)]); hill.push([1980, 1180]);
    paintRegion(g, hill, '#22383e', r, { size: 16, dens: 2.2, stretch: 2.4, a: 0.3, colAt: (x, y, rr) => jit(stopsAt([[820, '#34564e'], [960, '#22383e'], [1100, '#16262c']], y), rr, 10) });
    blades(g, -60, 1980, eclY, 700, r, ['#34564e', '#44685c', '#22383e'], 18, { depth: 240, a: 0.7 });
    const tx = 1420, ty = eclY(tx) + 10; cels(g, [[tx - 120, ty], [tx, ty - 150], [tx + 120, ty]], { base: '#c9b894', sh: '#8f8266', sw: 16, L: NIGHT, line: P.inkCool, lw: 2.6, seed: 4, after: gg => fillPts(gg, [[tx - 26, ty], [tx, ty - 96], [tx + 26, ty]], css('#3a2c22')) });
    glow(g, tx, ty - 40, 120, '#ffcf8a', 0.25);
    paperOver(g, 2040, 1200, 0.3);
  });
  return { back, rays: rayFan(360, 34, 19, '#fff6e2') };
}, (g, local, t, S) => {
  const tt = on2(t), L1 = LN('eclipse', 1), L2 = LN('eclipse', 2), f1 = x => L1.t + L1.d * x, f2 = x => L2.t + L2.d * x, D = CUE.stairs - CUE.eclipse;
  g.save(); cam(g, 960, lerp(548, 536, E.io2(local / D)), lerp(1.0, 1.03, E.io2(local / D)));
  plateDraw(g, S.back);
  const C = [960, 330], R = 92, sx = 900, sy = eclY(900) + 14, ang = -0.69, O = [sx + Math.cos(ang) * 112, sy - 156 + Math.sin(ang) * 112], Sr = [1290, 64], K = [1195, 330];
  const Sa = [O[0] + (K[0] - O[0]) * (O[1] - Sr[1]) / (O[1] - K[1]), Sr[1]];                 // where the star seems to be: straight back along the way the light arrives
  // the eclipsed Sun: the Moon's dark disc and the pale corona round it
  g.save(); g.globalCompositeOperation = 'screen'; g.translate(C[0], C[1]); g.rotate(0.3 + t * 0.015); g.globalAlpha = 0.6; g.drawImage(S.rays, -360, -360); g.restore();
  glow(g, C[0], C[1], 300, '#fff6e2', 0.75);
  cels(g, ring(C[0], C[1], R, R, 44), { base: '#0e1230', sh: '#070a1c', sw: 10, L: NIGHT, line: '#fff6e2', lw: 3, seed: 2 });
  // the true star, the bent ray, and the place the star seems to be
  const ray = seg(tt, f1(0.42), f1(0.8)), ap = seg(tt, f1(0.82), f1(0.95)), curve = []; for (let i = 0; i <= 40; i++) { const q = i / 40, a = (1 - q) * (1 - q), b = 2 * q * (1 - q), c = q * q; curve.push([a * Sr[0] + b * K[0] + c * O[0], a * Sr[1] + b * K[1] + c * O[1]]); }
  const tw = 0.6 + 0.4 * Math.sin(t * 3);
  glow(g, Sr[0], Sr[1], 26, '#ffffff', 0.5 * tw); inkLoop(g, ring(Sr[0], Sr[1], 11, 11, 16), 3, { col: '#f4f6ff' });
  chalk(g, curve, 6, ray, CY, 5, 0.95);
  if (ray >= 1) for (let k = 0; k < 3; k++) { const q = ((t * 0.5 + k / 3) % 1), i = Math.floor(q * 40), p = curve[i]; glow(g, p[0], p[1], 24, '#fffbe0', 0.9 * Math.sin(Math.PI * q)); }
  if (ap > 0) { for (let k = 0; k < 9; k++) { const a = lerp(0, 1, k / 9), b = a + 0.06; chalk(g, [[lerp(O[0], Sa[0], a), lerp(O[1], Sa[1], a)], [lerp(O[0], Sa[0], b), lerp(O[1], Sa[1], b)]], 4, seg(ap, k / 9, (k + 1) / 9), EI.chalk, 20 + k, 0.7); }
    const pulse = 1 + 0.25 * Math.sin(tt * 5) * seg(tt, f2(0.7), f2(0.75)); glow(g, Sa[0], Sa[1], 50 * pulse, '#fff6c0', 0.8 * ap); fillPts(g, starP(Sa[0], Sa[1], 17 * pulse * ap, 7 * pulse * ap, 4), css('#fffbe0')); }
  caption(g, 'where the star really is', { x: Sr[0] - 24, y: Sr[1] + 10, align: 'right', size: 28, italic: true, a: seg(tt, f1(0.5), f1(0.6)) });
  caption(g, 'where it seems to be', { x: Sa[0] + 30, y: Sa[1] + 10, align: 'left', size: 28, italic: true, a: ap, col: '#ffe9a8' });
  const sh = seg(tt, f2(0.7), f2(0.78)); if (sh > 0) arrow(g, [Sr[0] + 16, Sr[1] + 34], [Sa[0] - 16, Sa[1] + 34], 6, css('#ffe9a8'), sh, sh);
  // on the island: the telescope and its camera, Mira and Einstein watching the sky (nobody looks at the Sun through it)
  telescope(g, sx, sy, 1.0, ang);
  const click = f2(0.52); if (tt >= click && tt < click + 0.4) sparks(g, sx - 76, sy - 100, 50, tt, 7, css('#fffbe0'), 4, 1 - seg(tt, click + 0.2, click + 0.4));
  dreamy(g, 330, eclY(330) + 12, 0.9, 1, tt, Object.assign({ L: NIGHT, col: NIGHTCOL.old, look: [0.7, -0.9], smile: 0.8, tilt: 0.1 }, HANDS_BEHIND));
  const pt = seg(tt, f2(0.68), f2(0.74));
  person(g, 600, eclY(600) + 10, 0.98, Object.assign({ who: 'mira', L: NIGHT, col: NIGHTCOL.mira, look: [0.6, -1], brow: 0.5 + 0.5 * pt, mouth: 0.4 * pt, smile: 0.6, tilt: 0.12, blink: blinkAt(tt, 3) }, pt > 0.3 ? { armR: [-0.8, -0.9], armL: [1.9, 1.5] } : {}));
  g.restore();
  tagText(g, '29 May 1919 · Príncipe, off Africa, and Sobral, Brazil', 500, 196, 34, fadeIO(tt, L2.t + 0.2, CUE.stairs - 0.3));
}, { in: { type: 'dissolve', dur: 0.7 } });

// ---------- 18. Two clocks: one upstairs, one downstairs. Upstairs, time runs a tiny bit faster. ----------
const HS = { x0: 380, x1: 1540, top: 150, mid: 500, floor: 870, sx0: 760, sx1: 1160, n: 8 };
const stepY = x => x <= HS.sx0 ? HS.floor : x >= HS.sx1 ? HS.mid : HS.floor - (Math.floor((x - HS.sx0) / ((HS.sx1 - HS.sx0) / HS.n)) + 1) * (HS.floor - HS.mid) / HS.n;
shot('stairs', CUE.stairs, CUE.hole, () => {
  const r = RNG(2010);
  const back = makePlate(-60, -100, 2040, 1260, 1.2, g => {
    g.save(); g.translate(-60, -100); paintSky(g, 2040, 1000, [[0, '#4a6aa8'], [400, '#8a9cc8'], [700, '#e3b8a0'], [900, '#f6d6a0']], r, { n: 1500, var: 6 }); g.restore();
    stratus(g, 1600, 190, 700, 40, '#8a86a8', '#ffd9a8', r); stratus(g, 180, 420, 520, 34, '#8a86a8', '#ffd9a8', r);
    crown(g, 150, 640, 240, 170, GREENS, r, { lumps: 9 }); crown(g, 1800, 600, 220, 200, GREENS, r, { lumps: 9 });
    paintRegion(g, rectP(-60, HS.floor, 1980, 1160), '#6f8f4a', r, { size: 22, dens: 2, stretch: 3, a: 0.32, cols: ['#6f8f4a', '#82a654', '#5f7f3c'] });
    fillPts(g, [[HS.x0 - 90, HS.top + 6], [960, -60], [HS.x1 + 90, HS.top + 6]], css('#9a5a48')); paintRegion(g, [[HS.x0 - 90, HS.top + 6], [960, -60], [HS.x1 + 90, HS.top + 6]], '#9a5a48', r, { size: 20, dens: 2, a: 0.3, cols: ['#9a5a48', '#b06a54', '#84493a'], stretch: 3 });
    paintRegion(g, rectP(HS.x0, HS.top, HS.x1, HS.mid), '#ecd0a6', r, { size: 44, dens: 1.3, a: 0.22, cols: ['#ecd0a6', '#f3dcb6', '#dfc092'], ang: 1.3, angVar: 1.4 });
    paintRegion(g, rectP(HS.x0, HS.mid, HS.x1, HS.floor), '#bccdb0', r, { size: 44, dens: 1.3, a: 0.22, cols: ['#bccdb0', '#c9d8be', '#a9bc9c'], ang: 1.3, angVar: 1.4 });
    slab(g, 520, 230, 720, 400, '#9fc4d6', '#6f97ac', { sw: 8, seed: 5 }); for (const [a, b, c, d] of [[516, 310, 724, 320], [615, 230, 625, 400]]) slab(g, a, b, c, d, '#f3ecdc', '#c9c2b0', { sw: 2, lw: 1.6, seed: a + b });
    slab(g, 1310, 396, 1470, 412, EI.wood, EI.woodSh, { sw: 4, seed: 6 }); for (const x of [1330, 1444]) slab(g, x, 412, x + 10, 440, EI.woodSh, EI.woodSh, { sw: 0, lw: 1.8, seed: x });       // the shelf upstairs
    slab(g, 880, 250, 1010, 420, '#7c9ab0', '#56728a', { sw: 8, seed: 8, after: gg => fillPts(gg, starP(945, 335, 34, 15), css('#f3dc8a')) });                                     // her star poster
    slab(g, 500, 760, 670, 780, EI.wood, EI.woodSh, { sw: 5, seed: 9 }); for (const x of [514, 644]) slab(g, x, 780, x + 12, HS.floor, EI.woodSh, EI.woodSh, { sw: 0, lw: 1.8, seed: x });         // the table downstairs
    slab(g, 1240, 610, 1480, HS.floor, '#b5564a', '#843a32', { sw: 12, seed: 10 }); slab(g, 1220, 700, 1500, 740, '#c96a5a', '#843a32', { sw: 6, seed: 11 });                       // an armchair
    const sw = (HS.sx1 - HS.sx0) / HS.n, sh = (HS.floor - HS.mid) / HS.n, st = [[HS.sx0, HS.floor]]; for (let i = 0; i < HS.n; i++) { st.push([HS.sx0 + i * sw, HS.floor - (i + 1) * sh]); st.push([HS.sx0 + (i + 1) * sw, HS.floor - (i + 1) * sh]); } st.push([HS.sx1, HS.floor]);
    cels(g, st, { base: EI.wood, sh: EI.woodSh, sw: 10, L: LIGHT, line: P.ink, lw: 2.6, seed: 12 }); for (let i = 0; i < HS.n; i++) fillPts(g, rectP(HS.sx0 + i * sw - 4, HS.floor - (i + 1) * sh - 5, HS.sx0 + (i + 1) * sw + 2, HS.floor - (i + 1) * sh + 5), css(EI.woodLt));
    for (const [a, b] of [[HS.x0, HS.sx0 + 60], [HS.sx1, HS.x1]]) slab(g, a, HS.mid, b, HS.mid + 22, '#8f6c4a', '#614831', { sw: 5, seed: a });
    for (const [a, b, c, d] of [[HS.x0 - 22, HS.top - 4, HS.x0, HS.floor], [HS.x1, HS.top - 4, HS.x1 + 22, HS.floor], [HS.x0 - 22, HS.floor, HS.x1 + 22, HS.floor + 16]]) slab(g, a, b, c, d, '#d9c3a0', '#a8926c', { sw: 6, seed: a + b });
    paperOver(g, 2040, 1260, 0.3);
  });
  return { back };
}, (g, local, t, S) => {
  const tt = on2(t), L1 = LN('stairs', 1), L2 = LN('stairs', 2), f = x => L1.t + L1.d * x, f2 = x => L2.t + L2.d * x, D = CUE.hole - CUE.stairs, w0 = f(0.2), w1 = f(0.6);
  g.save(); cam(g, lerp(960, 975, E.io2(local / D)), 532, lerp(1.0, 1.03, E.io2(local / D)));
  plateDraw(g, S.back);
  const u = seg(tt, w0, w1), mx = lerp(710, 1290, u), my = stepY(mx), walking = u > 0 && u < 1, ph = tt * 9, put = seg(tt, w1 + 0.1, w1 + 0.5), sec = t * 0.9, ahead = 0.5 * seg(t, w1 + 0.5, CUE.hole - 0.5);
  alarmClock(g, 585, 728, 28, sec, { col: '#3d6a9a' });                                           // the one that stays downstairs
  dreamy(g, 450, HS.floor + 2, 0.74, 1, tt, Object.assign({ look: [lerp(0.6, 0.9, u), lerp(0.3, -0.8, u)], smile: 0.8, tilt: 0.04 + 0.08 * u }, HANDS_BEHIND));
  if (put >= 1) alarmClock(g, 1392, 366, 28, sec + ahead);
  const cp = [mx + 44, my - 158];
  const h = person(g, mx, my - (walking ? 5 * Math.abs(Math.sin(ph)) : 0), 0.78, Object.assign({ who: 'mira', stride: walking ? 0.5 * Math.sin(ph) : 0, lean: walking ? 0.06 : 0, look: [1, walking ? -0.5 : 0.2], smile: 0.7, brow: 0.3, blink: blinkAt(tt, 3), sway: walking ? -0.6 : 0 },
    put < 1 ? { reachR: put > 0 ? [lerp(cp[0] + 18, 1380, put), lerp(cp[1] + 16, 392, put)] : [cp[0] + 18, cp[1] + 16], reachL: put > 0 ? null : [cp[0] - 20, cp[1] + 18], bendL: -1 } : { armR: [-0.4, -0.9] }));
  if (put < 1) alarmClock(g, lerp(cp[0], 1392, put), lerp(cp[1], 366, put), 28, sec);
  // the two faces, large, at the side: the upstairs hand creeps ahead (far more than it really would)
  const da = seg(tt, f(0.62), f(0.74));
  if (da > 0) layer(g, da, gg => {
    for (const [y, a, lab, col] of [[300, sec + ahead, 'upstairs', '#c8473c'], [690, sec, 'downstairs', '#3d6a9a']]) { clockDial(gg, 1730, y, 104, a, { rim: col }); caption(gg, lab, { x: 1730, y: y + 150, size: 32, weight: 600, col: '#fff3d6' }); }
    seam(gg, [[1640, 320], [1560, 350], [1430, 362]], 3, '#fff3d6', 3, 0.6); seam(gg, [[1640, 700], [1100, 760], [625, 730]], 3, '#fff3d6', 4, 0.5);
  });
  caption(g, 'a tiny bit faster', { x: 1730, y: 492, size: 30, italic: true, col: '#ffe9a8', a: seg(tt, f(0.84), f(0.94)) });
  // 2010: two atomic clocks, a ruler's length apart in height
  const ra = fadeIO(tt, f2(0.34), CUE.hole - 0.3);
  if (ra > 0) layer(g, ra, gg => { gg.translate(34, 0);
    plaque(gg, 28, 150, 324, 330, 0.62, '#141a2c'); caption(gg, '2010', { x: 190, y: 214, size: 56, weight: 700, col: '#ffe9a8' }); caption(gg, 'two atomic clocks,', { x: 190, y: 262, size: 28 }); caption(gg, '33 cm apart in height', { x: 190, y: 298, size: 28 });
    slab(gg, 120, 330, 142, 456, '#f3dc8a', '#c9a84c', { sw: 3, lw: 2, seed: 3, after: g2 => { for (let k = 1; k < 9; k++) fillPts(g2, rectP(120, 330 + k * 14, k % 2 ? 130 : 134, 331.5 + k * 14), css(P.ink)); } });
    clockDial(gg, 220, 346, 26, sec + ahead, {}); clockDial(gg, 220, 440, 26, sec, {});
  });
  g.restore();
}, { in: { type: 'dissolve', dur: 0.7 } });

// ---------- 19 and 20. Night on the hill: a black hole, very far away; then Einstein fades, and Mira asks her own next question. ----------
const BH = [1570, 40];
function nightHill(g, t, S, camY, o) {
  const tt = on2(t);
  g.save(); cam(g, 960, camY, 1.0);
  plateDraw(g, S.back);
  for (const [x, y, s, ph] of S.tw) { const k = 0.5 + 0.5 * Math.sin(t * 1.3 + ph); g.fillStyle = css('#ffffff', 0.25 + 0.6 * k); g.beginPath(); g.arc(x, y, s * (0.7 + 0.5 * k), 0, TAU); g.fill(); ink(g, [[x - s * 5 * k, y], [x + s * 5 * k, y]], 1.6, { col: css('#ffffff'), a: 0.5 * k }); ink(g, [[x, y - s * 5 * k], [x, y + s * 5 * k]], 1.6, { col: css('#ffffff'), a: 0.5 * k }); }
  if (o.hole > 0) layer(g, o.hole, gg => {          // a gentle one: a dark disc, a thin ring of light bent round it, the stars beside it drawn into arcs
    glow(gg, BH[0], BH[1], 210, '#ffc880', 0.4);
    for (let k = 0; k < 7; k++) { const a0 = k * 0.9 + 0.3, r = 104 + 16 * (k % 3), arc = []; for (let i = 0; i <= 8; i++) arc.push(pol(BH, a0 + i * 0.05, r)); ink(gg, arc, 3, { col: css('#f4f6ff'), a: 0.8, t0: 0.4, t1: 0.4 }); }
    const rr = ring(BH[0], BH[1], 70, 66, 44); ink(gg, rr.concat([rr[0]]), 13, { col: css('#ffd9a0'), t0: 0, t1: 0, min: 0.6, jit: 0.4, jl: 40, seed: 4 }); ink(gg, rr.concat([rr[0]]), 5, { col: css('#fff6e2'), t0: 0, t1: 0, min: 0.6, jit: 0.4, jl: 30, seed: 6 });
    const band = []; for (let i = 0; i <= 30; i++) { const q = i / 30 * 2 - 1; band.push([BH[0] + q * 128, BH[1] + 10 * q + 12 * (1 - q * q)]); } ink(gg, band, 9, { col: css('#ffcf8a'), t0: 0.3, t1: 0.3, min: 0.2, a: 0.9 });
    fillPts(gg, ring(BH[0], BH[1], 60, 57, 40), css('#070a18'));
  });
  if (o.ripple > 0) for (let k = 0; k < 5; k++) { const q = ((t - o.rt) * 0.22 - k * 0.16); if (q <= 0 || q > 1) continue; const c = ring(1010, 190, 60 + q * 900, (60 + q * 900) * 0.62, 72); ink(g, c.concat([c[0]]), 5 + 6 * q, { col: css('#cfe0ff'), a: 0.5 * o.ripple * (1 - q), t0: 0, t1: 0, min: 0.7, jit: 0.2, jl: 120, seed: k }); }
  const ex = 800, mx = 560;
  g.fillStyle = css('#0c1620', 0.35); g.beginPath(); g.ellipse(mx + 20, hillY(mx) + 12, 70, 10, 0, 0, TAU); g.fill();
  if (o.ein > 0) dreamy(g, ex, hillY(ex) + 12, 0.8, o.ein, tt, Object.assign({ L: NIGHT, col: NIGHTCOL.old }, o.einPose));
  person(g, mx, hillY(mx) + 10 + (o.hop || 0), 0.9, Object.assign({ who: 'mira', L: NIGHT, col: NIGHTCOL.mira, blink: blinkAt(tt, 3) }, o.miraPose));
  g.restore();
}
const nightPrep = () => ({ back: hillPlate(1010, Object.assign({}, NIGHTPAL, { treeX: 1700 })), tw: Array.from({ length: 26 }, (_, i) => [hash(i, 1) * 1900, -380 + hash(i, 2) * 1000, 2 + hash(i, 3) * 2.5, hash(i, 4) * 6]) });
shot('hole', CUE.hole, CUE.closing, nightPrep, (g, local, t, S) => {
  const tt = on2(t), L = LN('hole'), f = x => L.t + L.d * x, D = CUE.closing - CUE.hole, hl = seg(t, f(0.22), f(0.4)), pt = seg(tt, f(0.3), f(0.38));
  nightHill(g, t, S, lerp(470, 440, E.io2(local / D)), { hole: hl, ein: 1,
    einPose: Object.assign({ look: [0.8, -0.9], smile: 0.7, tilt: 0.1 }, pt > 0.5 ? { armR: [-0.75, -0.85], armL: [1.8, 1.6] } : HANDS_BEHIND),
    miraPose: { look: [0.8, -1], brow: 0.4 + 0.5 * pt, mouth: 0.3 * pt * (1 - seg(tt, f(0.6), f(0.7))), smile: 0.5, tilt: 0.12 } });
  tagText(g, 'A black hole: very, very far away', 1500, 306, 32, fadeIO(tt, f(0.4), CUE.closing - 0.2));
}, { in: { type: 'dip', dur: 1.0, color: '#0b1226' } });
shot('closing', CUE.closing, DUR, nightPrep, (g, local, t, S) => {
  const tt = on2(t), L1 = LN('closing', 1), L2 = LN('closing', 2), f = x => L1.t + L1.d * x, f2 = x => L2.t + L2.d * x, fade = 1 - seg(t, f(0.25), f(0.75)), ask = E.out3(seg(tt, f2(0.3), f2(0.42))), rt = f2(0.62);
  nightHill(g, t, S, lerp(440, 380, E.io3(seg(t, L2.t, DUR - 1))), { hole: 1, ein: fade, ripple: seg(t, rt, rt + 0.6) * (1 - seg(t, DUR - 2.5, DUR - 0.5)), rt,
    einPose: { look: [-0.9, 0.2], smile: 1, tilt: -0.06, armR: [-0.6, -1.5 + 0.3 * Math.sin(tt * 8)], armL: [1.8, 1.6] }, hop: hop(tt, f2(0.3), 14, 0.4),
    miraPose: Object.assign({ look: [lerp(0.9, 0.5, seg(tt, f(0.7), f(0.9))), lerp(0.1, -1, seg(tt, f(0.7), f(0.9)))], brow: 0.3 + 0.7 * ask, smile: 0.6 + 0.3 * ask, mouth: 0.3 * ask * (1 - seg(tt, f2(0.9), f2(1))), tilt: 0.1 }, ask > 0.3 ? { armR: [-0.9, -1.0], armL: [1.9, 1.5] } : {}) });
});
