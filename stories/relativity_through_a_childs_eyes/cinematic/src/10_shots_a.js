// ================= Racing a Sunbeam: the train (title, the ball, the farmer, the idea, the daydream, the torch) =================
const MIRA_IN = (g, w, tt, o = {}) => person(g, lerp(w.x0, w.x1, o.u ?? 0.3), w.floor, 0.72 * w.s, Object.assign({ who: 'mira', look: [1, 0], smile: 0.7, blink: blinkAt(tt, 2) }, o));
const TWIPAL = { sky: [[0, '#232a5a'], [450, '#3f4488'], [850, '#7a609c'], [1150, '#d9947a'], [1320, '#f3c48a'], [1400, '#f6d6a0']], stars: 260, far: '#5c5f8c', hill: ['#4f7468', '#365650', '#263f3e'], grass: ['#4f7468', '#5f8474', '#365650'],
  tree: ['#16262e', '#22383e', '#2f4f50', '#4a7068'], bark: ['#2a2a34', '#16161e', '#44485a'], treeX: 1760 };

// ---------- 1. The title. A little train crosses the fields; Mira is at the window with her ball. ----------
shot('title', 0, CUE.ball, () => countryPlates(), (g, local, t, S) => {
  const tt = on2(t), D = CUE.ball, u = local / D;
  g.save(); cam(g, lerp(960, 985, E.io2(u)), lerp(548, 540, E.io2(u)), lerp(1.0, 1.05, E.io2(u)));
  plateDraw(g, S.back);
  const xf_ = lerp(380, 2360, local / D);
  train(g, xf_, RAILY + 0.8 * n1(tt * 7, 3), 0.62, (gg, w) => { const h = MIRA_IN(gg, w, tt, { armR: [-0.7, -1.3], look: [0.6, -0.3] }); ball(gg, h.R[0] + 2, h.R[1] - 12 * w.s, 15 * w.s, tt * 2); });
  plateDraw(g, S.near);
  g.restore();
});

// ---------- 2. Inside. She rolls the ball along the aisle: to her it trundles at a walking pace. ----------
shot('ball', CUE.ball, CUE.farmer, () => ({ back: interiorPlate() }), (g, local, t, S) => {
  const tt = on2(t), L = LN('ball'), D = CUE.farmer - CUE.ball, r0 = L.t + L.d * 0.1, rel = r0 + 0.55, mx = 560, my = FLOOR + 4;
  g.save(); cam(g, lerp(960, 1010, E.io2(local / D)), 560 + 1.2 * n1(t * 9, 4), lerp(1.0, 1.05, E.io2(local / D)));
  windowsBehind(g, t * 520); plateDraw(g, S.back);
  const down = kf(tt, [[r0 - 0.1, 0], [r0 + 0.4, 1, E.out3], [rel + 0.25, 1], [rel + 0.8, 0, E.io2]]);
  const bx = tt < rel ? lerp(mx + 20, mx + 96, E.io2(seg(tt, r0, rel))) : mx + 96 + 150 * (tt - rel), by = tt < rel ? lerp(my - 196, FLOOR - 24, E.in2(seg(tt, r0, r0 + 0.42))) : FLOOR - 24;
  const held = tt < rel, watch = seg(tt, rel + 0.3, rel + 0.9);
  const h = person(g, mx, my, 1.05, Object.assign({ who: 'mira', bob: 36 * down, lean: 0.1 * down, tilt: 0.08 * down - 0.05 * watch, look: [1, lerp(0.2, 0.6, down)], smile: 0.5 + 0.4 * watch, brow: 0.3 * watch, blink: blinkAt(tt, 1), sway: -down },
    held ? { reachR: [bx + 4, by - 16], reachL: [bx - 22, by - 6], bendL: -1 } : { armR: kf(tt, [[rel, [0.5, 0.3]], [rel + 0.7, [1.4, 1.5], E.io2]]) }));
  ball(g, bx, by, 24, (bx - mx) / 24);
  const la = seg(tt, rel + 0.7, rel + 1.1) * (1 - seg(t, CUE.farmer - 0.6, CUE.farmer - 0.2));
  if (la > 0) { arrow(g, [bx - 46, FLOOR - 78], [bx + 46, FLOOR - 78], 9, css(CY), la); tagText(g, 'Mira sees: a walking pace', bx, FLOOR - 112, 34, la); }
  g.restore();
});

// ---------- 3. Outside. The farmer sees the train's speed and the ball's speed together. ----------
shot('farmer', CUE.farmer, CUE.aha, () => countryPlates(), (g, local, t, S) => {
  const tt = on2(t), L = LN('farmer'), s = 0.95, xf_ = 1240 + 180 * local;
  g.save(); cam(g, 960, 548, 1.0);
  plateDraw(g, S.back);
  const w = train(g, xf_, RAILY + 0.8 * n1(tt * 7, 3), s, (gg, w) => {
    MIRA_IN(gg, w, tt, { u: 0.22, armR: [0.3, 0.1], look: [1, 0.5] });
    const bx = lerp(w.x0, w.x1, 0.36) + 34 * local * s; ball(gg, Math.min(bx, w.x1 - 20), w.floor - 15 * s, 15 * s, bx / 15);
    arrow(gg, [bx - 30, w.floor - 60 * s], [bx + 30, w.floor - 60 * s], 6, css(CY), seg(tt, L.t + 0.3, L.t + 0.7));
  });
  const pcx = (w.x0 + w.x1) / 2, aa = seg(tt, L.t + L.d * 0.3, L.t + L.d * 0.42);
  arrow(g, [pcx - 250, 330], [pcx + 300, 330], 16, css('#f08a4a'), aa, E.out3(aa));
  tagText(g, 'The farmer sees: train + ball', pcx + 20, 292, 36, aa);
  plateDraw(g, S.near);
  const wow = seg(tt, L.t + L.d * 0.72, L.t + L.d * 0.8), track = clamp((pcx - 190) / 900, -1, 1);
  person(g, 190, 968, 0.95, { who: 'farmer', armR: kf(tt, [[L.t + L.d * 0.3, [1.4, 1.5]], [L.t + L.d * 0.45, [-0.5, -0.9], E.out3]]), armL: [1.8, 1.5], tilt: track * 0.1, look: [track, -0.5], brow: 0.4 + 0.6 * wow, mouth: 0.6 * wow, smile: 0.5, bob: hop(tt, L.t + L.d * 0.72, 8), blink: blinkAt(tt, 5) });
  g.restore();
});

// ---------- 4. So how fast is it really? Mira frowns, then she has it. ----------
shot('aha', CUE.aha, CUE.dream, () => ({ back: interiorPlate() }), (g, local, t, S) => {
  const tt = on2(t), L = LN('aha'), f = x => L.t + L.d * x, mx = 960, my = FLOOR + 4;
  g.save(); cam(g, 960, 596 + 1.2 * n1(t * 9, 4), 1.15);
  windowsBehind(g, t * 520); plateDraw(g, S.back);
  const frown = seg(tt, f(0.3), f(0.4)) * (1 - seg(tt, f(0.55), f(0.6))), got = E.out3(seg(tt, f(0.58), f(0.66)));
  const b1 = seg(tt, f(0.02), f(0.12)), b2 = seg(tt, f(0.12), f(0.24)), out = 1 - seg(tt, f(0.64), f(0.72));
  tagText(g, 'Mira sees', 640, 300, 32, b1 * out); arrow(g, [585, 345], [695, 345], 9, css(CY), b1 * out, b1);
  tagText(g, 'The farmer sees', 1290, 300, 32, b2 * out); arrow(g, [1090, 345], [1490, 345], 14, css('#f08a4a'), b2 * out, b2);
  const dip = Math.sin(Math.PI * seg(tt, f(0.53), f(0.6))) * 16, up = hop(tt, f(0.6), 44, 0.5);
  const h = person(g, mx, my + up, 1.1, Object.assign({ who: 'mira', bob: dip, tilt: lerp(0, -0.12, frown) + 0.05 * got, look: [lerp(0, -0.5, frown), lerp(-0.6, -0.9, frown)], brow: lerp(0.2, -0.6, frown) + got, worry: frown, smile: lerp(0.2, -0.5, frown) + got, mouth: 0.5 * got * (1 - seg(tt, f(0.9), f(1))), blink: blinkAt(tt, 3), sway: up / 30, float: -up / 90 },
    got > 0.2 ? { armL: [Math.PI + 0.45, Math.PI + 1.0], armR: [-0.45, -1.0] } : { reachR: frown > 0.3 ? [mx + 12, my - 252] : null, armR: [1.2, 0.2], reachL: [mx - 52, my - 150], bendR: -1 }));
  if (got <= 0.2) ball(g, h.L[0] - 6, h.L[1] + 12, 25, 0.4);
  else ball(g, mx - 150, FLOOR - 25 - Math.abs(Math.sin(Math.PI * seg(tt, f(0.62), f(0.95)) * 2)) * 60 * (1 - seg(tt, f(0.62), f(0.95))), 25, tt * 3);
  g.restore();
  const ca = seg(tt, f(0.7), f(0.78));
  if (ca > 0) { plaque(g, 440, 150, 1040, 112, 0.6 * ca, '#141a2c'); caption(g, 'It depends on who is watching.', { y: 226, size: 64, weight: 600, a: ca, col: '#ffe9a8', maxW: 1800 }); }
});

// ---------- 5. The daydream: a kindly old man with wild white hair appears beside her. ----------
const DREAMCUT = CUE['dream-s2'] - 0.5;
shot('dream', CUE.dream, DREAMCUT, () => ({ back: interiorPlate() }), (g, local, t, S) => {
  const tt = on2(t), L = LN('dream', 1), f = x => L.t + L.d * x, mx = 760, my = FLOOR + 4;
  g.save(); cam(g, lerp(990, 1010, E.io2(local / (DREAMCUT - CUE.dream))), 596 + 1.2 * n1(t * 9, 4), 1.15);
  windowsBehind(g, t * 520); plateDraw(g, S.back);
  const ap = seg(tt, f(0.12), f(0.42)), see = E.out3(seg(tt, f(0.4), f(0.5))), hi_ = seg(tt, f(0.6), f(0.7));
  dreamy(g, 1240, FLOOR + 6, 1.04, ap, tt, { armR: kf(tt, [[f(0.6), [1.4, 1.5]], [f(0.72), [-0.6, -1.5 + 0.3 * Math.sin(tt * 9)], E.out3]]), armL: [1.8, 1.6], look: [-0.9, 0.3], smile: 0.9, tilt: -0.05 + 0.03 * Math.sin(tt * 1.4), brow: 0.4 });
  const h = person(g, mx, my + hop(tt, f(0.42), 14, 0.35), 1.1, { who: 'mira', look: [lerp(0, 1, see), lerp(-0.3, -0.5, see)], brow: see, mouth: 0.5 * see * (1 - hi_), smile: 0.3 + 0.6 * hi_, tilt: 0.06 * see, blink: blinkAt(tt, 3), reachL: [mx - 50, my - 150], armR: see > 0.5 ? [0.9, 0.2] : [1.4, 1.5] });
  ball(g, h.L[0] - 6, h.L[1] + 12, 25, 0.4);
  g.restore();
  const na = fadeIO(tt, f(0.78), DREAMCUT + 0.3, 0.35);
  tagText(g, 'Albert Einstein, in Mira’s imagination', 1150, 186, 34, na);
}, { in: { type: 'dissolve', dur: 0.5 } });

// ---------- 6. His own daydream at sixteen: running beside a beam of light. Beside him the wave seems to stand still. ----------
shot('beam', DREAMCUT, CUE.torch, () => ({ back: hillPlate(404, TWIPAL) }), (g, local, t, S) => {
  const tt = on2(t), D = CUE.torch - DREAMCUT, u = local / D;
  g.save(); cam(g, lerp(900, 1020, E.io2(u)), 520, 1.0);
  plateDraw(g, S.back);
  const ex = lerp(330, 1300, tt > DREAMCUT ? (tt - DREAMCUT) / D : 0), ey = hillY(ex) + 12, ph = tt * 9, yb = ey - 600;
  // the beam: its front is far ahead, and the part beside him keeps step with him
  const front = Math.min(2100, 300 + 1500 * local), pts = [];
  for (let x = -80; x <= front; x += 8) pts.push([x, yb - 0.02 * (x - ex) + 26 * Math.sin((x - ex) / 46) * Math.min(1, (front - x) / 120)]);
  beam(g, [-80, yb + 0.02 * (ex + 80)], [front, yb - 0.02 * (front - ex)], 44, 44, 0.5);
  if (pts.length > 2) { ink(g, pts, 9, { col: css('#fff1b0'), t0: 0, t1: 0.02, min: 0.7, jit: 0.1, a: 0.95 }); ink(g, pts, 3.5, { col: css('#fffdf0'), t0: 0, t1: 0.02, min: 0.7, jit: 0.1 }); }
  glow(g, front, yb - 0.02 * (front - ex), 90, '#fff6d0', 0.8);
  const st = Math.sin(ph), h = person(g, ex, ey - 8 * Math.abs(Math.cos(ph)), 1.25, { who: 'teen', L: NIGHT, col: NIGHTCOL.teen, lean: 0.17, stride: 0.75 * st, lift: 0.35 * Math.max(0, -st), bob: 0, armL: [1.57 + 0.9 * st, 0.6 + 0.9 * st], armR: [1.57 - 0.9 * st, 0.3 - 0.9 * st], tilt: -0.12, look: [0.8, -1], brow: 0.8, smile: 0.7, mouth: 0.3, blink: blinkAt(tt, 6) });
  g.restore();
  const L = LN('dream', 2), a = fadeIO(t, L.t - 0.2, CUE.torch - 0.2);
  tagText(g, 'Einstein at sixteen: racing a beam of light, in a daydream', 1000, 96, 34, a);
}, { in: { type: 'dissolve', dur: 0.6 } });

// ---------- 7. Mira's own test: she shines her torch forward, along the speeding train. ----------
const TORCHCUT = CUE['torch-s2'] - 0.4;
shot('torch', CUE.torch, TORCHCUT, () => ({ back: interiorPlate() }), (g, local, t, S) => {
  const tt = on2(t), L = LN('torch', 1), f = x => L.t + L.d * x, mx = 640, my = FLOOR + 4, on = seg(tt, f(0.5), f(0.5) + 0.09);
  g.save(); cam(g, lerp(940, 990, E.io2(local / (TORCHCUT - CUE.torch))), 566 + 1.2 * n1(t * 9, 4), 1.05);
  windowsBehind(g, t * 520); plateDraw(g, S.back);
  dreamy(g, 300, FLOOR + 6, 1.04, 1, tt, Object.assign({ look: [1, 0.2], smile: 0.8, tilt: 0.05 }, HANDS_BEHIND));
  const up = E.out3(seg(tt, f(0.08), f(0.3))), hy = lerp(my - 120, my - 205, up);
  const h = person(g, mx, my, 1.1, { who: 'mira', reachR: [mx + 92, hy], armL: [1.9, 1.5], look: [1, 0], brow: 0.5 * on, smile: 0.5 + 0.4 * on, lean: 0.03 * up, blink: blinkAt(tt, 3) });
  const lens = torch(g, h.R[0] + 14, h.R[1] - 2, 1.25, 0);
  if (on > 0) { beam(g, lens, [2100, lens[1] - 10], 12, 150, 0.85 * on); glow(g, lens[0], lens[1], 46, '#fffbe6', 0.9 * on); motes(g, t, 30, 5, [lens[0], lens[1] - 70, 1300, 140], '#fffbe6', 0.7 * on); }
  g.restore();
}, { in: { type: 'dissolve', dur: 0.6 } });

// ---------- 8. Does the farmer see her light go faster, the way the ball did? No: the same. ----------
shot('torch2', TORCHCUT, CUE.fact, () => countryPlates(), (g, local, t, S) => {
  const tt = on2(t), L = LN('torch', 2), f = x => L.t + L.d * x, s = 0.95, xf_ = 500 + 300 * local;
  g.save(); cam(g, 960, 548, 1.0);
  plateDraw(g, S.back);
  const w = train(g, xf_, RAILY + 0.8 * n1(tt * 7, 3), s, (gg, w) => { const h = MIRA_IN(gg, w, tt, { u: 0.4, reachR: [lerp(w.x0, w.x1, 0.4) + 66 * s, w.floor - 150 * s], look: [1, 0] }); const l = torch(gg, h.R[0] + 8, h.R[1], 0.6 * s, 0); beam(gg, l, [w.x1 + 40, l[1]], 6, 30, 0.9); });
  const ny = RAILY - 104 * s; beam(g, [xf_ - 8, ny], [xf_ + 1500, ny - 30], 10, 120, 1); beam(g, [xf_ - 8, ny], [xf_ + 1500, ny - 30], 8, 60, 1, '#ffe27a'); glow(g, xf_ - 4, ny, 40, '#fffbe6', 0.9);
  plateDraw(g, S.near);
  const no = seg(tt, f(0.6), f(0.66));
  person(g, 190, 968, 0.95, { who: 'farmer', reachR: no > 0 ? [205, 968 - 400] : null, armR: [1.4, 1.5], armL: [1.8, 1.5], bendR: -1, tilt: 0.08 - 0.14 * no, look: [0.9, -0.5], brow: 0.3 + 0.7 * no, worry: 0.6 * no, smile: 0.3, mouth: 0.3 * no, blink: blinkAt(tt, 5) });
  g.restore();
  // the comparison, in two rows
  const pa = fadeIO(t, TORCHCUT + 0.5, CUE.fact - 0.1), r1 = seg(tt, L.t - 0.1, L.t + 0.5), r2 = seg(tt, f(0.5), f(0.62)), same = seg(tt, f(0.74), f(0.82));
  if (pa > 0) {
    plaque(g, 330, 56, 1300, 300, 0.66 * pa, '#141a2c');
    const row = (y, name, a, l1, l2, col) => { if (a <= 0) return; caption(g, name, { x: 370, y: y + 12, align: 'left', size: 40, weight: 600, a: a * pa, col: '#fff3d6' });
      caption(g, 'Mira sees', { x: 640, y: y - 22, align: 'left', size: 28, italic: true, a: a * pa }); arrow(g, [820, y - 32], [820 + l1, y - 32], 9, css(col), a * pa, a);
      caption(g, 'The farmer sees', { x: 640, y: y + 34, align: 'left', size: 28, italic: true, a: a * pa }); arrow(g, [880, y + 24], [880 + l2, y + 24], 9, css(col), a * pa, a); };
    row(140, 'The ball', r1, 70, 300, '#f08a4a'); row(270, 'The light', r2, 560, 560, CY);
    caption(g, 'the same!', { x: 1480, y: 300, align: 'left', size: 34, weight: 600, italic: true, a: same * pa, col: '#ffe9a8' });
  }
});
