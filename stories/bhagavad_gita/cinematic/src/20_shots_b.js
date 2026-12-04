// ================= scenes 7 to 13 (the four teachings, the universal form, Arjuna stands, the palace again) =================
function simplePlate(seed, sky, ground, o = {}) {
  const r = RNG(seed);
  return makePlate(-80, -60, 2240, 1200, 1.25, g => {
    g.save(); g.translate(-80, -60); paintSky(g, 2240, 900, sky, r, { n: 1500, var: 6 }); g.restore();
    if (o.stars) for (let i = 0; i < 260; i++) fillPts(g, ring(-80 + r() * 2240, -60 + r() * 800, 0.8 + r() * 2.2), css('#f6f1dc', 0.3 + 0.7 * r()));
    if (o.clouds) { cumulus(g, 420, 250, 520, 110, o.clouds, r, { n: 6, front: 0 }); cumulus(g, 1620, 200, 440, 90, o.clouds, r, { n: 5 }); }
    if (o.back) o.back(g, r);
    const gy = o.gy || 820, top = x => gy + 12 * Math.sin(x / 280 + seed), pts = [[-80, 1140]]; for (let x = -80; x <= 2160; x += 20) pts.push([x, top(x)]); pts.push([2160, 1140]);
    paintRegion(g, pts, ground[1], r, { size: 16, dens: 2.2, stretch: 2.6, a: 0.3, colAt: (x, y, rr) => jit(stopsAt([[gy, ground[0]], [gy + 140, ground[1]], [1140, ground[2]]], y), rr, 10) });
    if (o.grass) blades(g, -80, 2160, top, 700, r, o.grass, 16, { depth: 280, a: 0.7 });
    if (o.front) o.front(g, r);
    paperOver(g, 2240, 1200, 0.3);
  });
}
// Krishna at the left of each teaching, speaking to us
const teacher = (g, tt, o = {}) => person(g, 330, 1010, 1.12, Object.assign({ who: 'krishna', armR: [0.2 + 0.1 * Math.sin(tt * 1.7), -0.9 + 0.15 * Math.sin(tt * 2.3)], look: [0.7, 0], smile: 0.8, tilt: 0.04 * Math.sin(tt * 1.1), blink: blinkAt(tt, 4) }, o));

// ---------- 7. The soul. An old man and a child; the light that was in one goes on into the other. ----------
shot('soul', CUE.soul, CUE.duty, () => ({ back: simplePlate(71, [[0, '#1c2048'], [500, '#3a3a78'], [900, '#6a5a98']], ['#5a5488', '#3f3c6a', '#2a2850'], { stars: true }) }), (g, local, t, S) => {
  const tt = on2(t), D = CUE.duty - CUE.soul, u = local / D, go = CUE['soul-say2'] + 1.6, k = E.io2(seg(tt, go, go + 3.2)), A = [1080, 700], Bp = [1560, 800];
  g.save(); cam(g, 960, 540, lerp(1.0, 1.06, u)); plateDraw(g, S.back);
  teacher(g, tt);
  person(g, 1080, 1000, 1.05, { who: 'elder', col: faded('elder', 0.75 * k, '#4a4878'), blink: k > 0.3, tilt: 0.1 * k, look: [0.5, 0.4 * k], smile: 0.4 });
  person(g, 1560, 1000, 0.66, { who: 'child', col: faded('child', 0.75 * (1 - k), '#4a4878'), blink: k < 0.75 || blinkAt(tt, 2), smile: 0.2 + 0.7 * k, brow: k * 0.5, armR: k > 0.9 ? [-1.1, -1.5] : undefined });
  const p = [lerp(A[0], Bp[0], k), lerp(A[1], Bp[1], k) - 300 * Math.sin(Math.PI * k)], R = 150 + 20 * Math.sin(tt * 5);
  glow(g, p[0], p[1], R * 2.2, '#ffe9a8', 0.85); fillPts(g, ring(p[0], p[1], 20, 20, 16), css('#fffbe6'));
  if (k > 0 && k < 1) for (let i = 1; i < 9; i++) { const kk = Math.max(0, k - i * 0.02); fillPts(g, ring(lerp(A[0], Bp[0], kk), lerp(A[1], Bp[1], kk) - 300 * Math.sin(Math.PI * kk), 9 - i, 9 - i, 10), css('#ffe9a8', 0.6 - i * 0.06)); }
  g.restore();
}, { in: { type: 'dissolve', dur: 1.0 } });

// ---------- 8. Duty. A farmer plants a seed and tends it. He does the work; the tree and its fruit come by themselves. ----------
const FRUITS = [[-90, -40], [60, -80], [110, 10], [-30, 40], [20, -10], [-120, 30]];
shot('duty', CUE.duty, CUE.mind, () => ({ back: simplePlate(81, [[0, '#5f96c8'], [420, '#a6c8dc'], [760, '#e9e4c8']], ['#9ab366', '#7f9a5c', '#6b8946'], { clouds: { sh: '#98a9c2', mid: '#dde1e4', lit: '#fbf3e4', hi: '#ffffff', base: '#8c9db6' }, grass: ['#5e7f3a', '#7a9a48', '#93ad58', '#4c6a30'] }) }), (g, local, t, S) => {
  const tt = on2(t), D = CUE.mind - CUE.duty, u = local / D, plant = seg(tt, CUE.duty + 0.8, CUE.duty + 2.2), dig = Math.sin(Math.PI * plant), grow = E.io2(seg(tt, CUE.duty + 2.4, CUE['duty-say2'] + 1.0)), fr = seg(tt, CUE['duty-say2'] + 2.2, CUE['duty-say2'] + 4.2);
  g.save(); cam(g, 960, 540, lerp(1.0, 1.06, u)); plateDraw(g, S.back);
  teacher(g, tt);
  const tx = 1420, ty = 900;
  fillPts(g, ring(tx, ty + 4, 60, 14, 14), css('#7a5a3a', 0.9));
  if (grow > 0.01) { tree(g, tx, ty, 40 + 400 * grow, 6 + 30 * grow, ['#26401f', '#3f5f2e', '#62843f', '#9bb866'], RNG(5), { crownR: 14 + 170 * grow, lumps: 8, line: P.ink });
    FRUITS.forEach(([dx, dy], i) => { const a = E.out3(seg(fr, i * 0.14, i * 0.14 + 0.3)); if (a > 0) fruit(g, tx + dx, ty - 40 - 400 * grow + dy - 10, 20 * a); }); }
  person(g, 1040, 1010, 1.08, { who: 'farmer', lean: 0.5 * dig, reachR: dig > 0.1 ? [1040 + 250 * dig, 1010 - 330 + 260 * dig] : undefined, armR: fr > 0.5 ? [-0.9, -1.4] : [0.9, 0.3], look: [0.9, lerp(0.5, -0.8, grow)], smile: 0.3 + 0.6 * fr, brow: fr * 0.6, blink: blinkAt(tt, 3) });
  g.restore();
}, { in: { type: 'dissolve', dur: 0.8 } });

// ---------- 9. The calm mind. Wind tears at a lamp; then the air is still and the flame stands straight. ----------
shot('mind', CUE.mind, CUE.love, () => ({ back: simplePlate(91, [[0, '#2c2a58'], [460, '#6a4a88'], [820, '#d98a6a']], ['#6a5a78', '#4a4062', '#33304e'], { stars: true, gy: 860 }) }), (g, local, t, S) => {
  const tt = on2(t), D = CUE.love - CUE.mind, u = local / D, L = LINE('mind-say1'), wind = 1 - E.io2(seg(t, L.t + L.d * 0.42, L.t + L.d * 0.62));
  g.save(); cam(g, lerp(960, 1060, E.io2(u)), lerp(540, 560, E.io2(u)), lerp(1.0, 1.16, E.io2(u))); plateDraw(g, S.back);
  teacher(g, tt);
  slab(g, 1020, 860, 1520, 900, '#8a7a9a', '#5f5272', { sw: 8, seed: 4 });
  diya(g, 1230, 862, 1.5, t, wind);
  for (let i = 0; i < 14; i++) { const h = hash(i, 7), a = (t * (0.5 + h * 0.5) + h * 9) % 1, x = lerp(2100, 500, a), y = 300 + hash(i, 8) * 560 + 30 * Math.sin(a * 12 + i);
    ink(g, [[x, y], [x + 90 + 60 * h, y - 6]], 3, { col: css('#e6dcf0'), a: 0.45 * wind * Math.sin(Math.PI * a), t0: 0.4, t1: 0.6, min: 0.2, seed: i }); }
  g.restore();
}, { in: { type: 'dissolve', dur: 0.8 } });

// ---------- 10. Love. A child holds out a flower; Krishna takes it gladly. A leaf, a flower, a fruit, water. ----------
shot('love', CUE.love, CUE.form, () => ({ back: simplePlate(101, [[0, '#6aa6d8'], [420, '#b6d6e4'], [760, '#f0e8c8']], ['#a6c070', '#86a65c', '#6b8f46'], { clouds: { sh: '#98a9c2', mid: '#dde1e4', lit: '#fbf3e4', hi: '#ffffff', base: '#8c9db6' }, grass: ['#5e7f3a', '#7a9a48', '#93ad58', '#4c6a30'],
  back: (g, r) => { for (let i = 0; i < 8; i++) tree(g, 40 + i * 290 + r() * 80, 830, 260 + r() * 120, 18, ['#26401f', '#3f5f2e', '#62843f', '#9bb866'], r, { crownR: 110 + r() * 40, lumps: 7 }); },
  front: (g, r) => { for (let i = 0; i < 40; i++) flower(g, -40 + r() * 2200, 900 + r() * 220, 8 + r() * 8, ['#e8527a', '#f6d24a', '#f1ece0', '#c86ad8'][i % 4]); } }) }), (g, local, t, S) => {
  const tt = on2(t), D = CUE.form - CUE.love, u = local / D, give = E.io2(seg(tt, CUE['love-say1'] + 1.2, CUE['love-say1'] + 2.6)), L = LINE('love-say2');
  g.save(); cam(g, 960, lerp(560, 540, u), lerp(1.08, 1.0, E.io2(u))); plateDraw(g, S.back);
  const hand = [lerp(900, 1010, give), lerp(900, 800, give)];
  const K = person(g, 1240, 1010, 1.12, { who: 'krishna', flip: true, reachR: give > 0.7 ? [1050, 790] : undefined, tilt: 0.08 * give, look: [0.8, 0.5], smile: 0.6 + 0.4 * give, brow: 0.3 * give, blink: blinkAt(tt, 4) });
  person(g, 800, 1010, 0.7, { who: 'child', reachR: hand, look: [0.8, -0.8], smile: 0.9, brow: 0.5, bob: -6 * Math.abs(Math.sin(tt * 3)) * (1 - give), blink: blinkAt(tt, 2) });
  flower(g, hand[0] + 14, hand[1] - 18, 26);
  for (const [who, x, sc, fl] of [['farmer', 250, 0.8, false], ['elder', 1640, 0.8, true]]) person(g, x, 1000, sc, { who, flip: fl, look: [0.8, 0], smile: 0.7, blink: blinkAt(tt, x) });
  glow(g, 1240, 560, 420, '#fff2c8', 0.3 + 0.25 * give);
  [[leaf, 0.04], [flower, 0.17], [fruit, 0.30], [drop, 0.46]].forEach(([fn, f], i) => { const a = E.out3(seg(tt, L.t + L.d * f, L.t + L.d * f + 0.4)); if (a <= 0) return; const x = 640 + i * 215, y = 330 - 20 * (1 - a);
    glow(g, x, y, 130, '#fff6d8', 0.7 * a); fn(g, x, y, 46 * a); });
  g.restore();
}, { in: { type: 'dissolve', dur: 0.8 } });

// ---------- 11. The universal form. Light, and form on form to either side, with suns turning about him. Arjuna folds his hands. ----------
shot('form', CUE.form, CUE.rise, () => ({ back: simplePlate(111, [[0, '#0e1030'], [500, '#1c1c58'], [900, '#3a2a78']], ['#2a2458', '#1c1840', '#12102c'], { stars: true, gy: 960 }) }), (g, local, t, S) => {
  const tt = on2(t), D = CUE.rise - CUE.form, u = local / D, L = LINE('form-say1'), a = E.io2(seg(t, L.t + L.d * 0.42, L.t + L.d * 0.7)), bowed = E.io2(seg(tt, CUE['form-say2'] - 0.2, CUE['form-say2'] + 0.8)), c = [960, 420];
  g.save(); cam(g, 960, lerp(500, 530, E.io2(u)), lerp(1.08, 1.0, E.io2(u))); plateDraw(g, S.back);
  glow(g, c[0], c[1], 1300, '#ffe9a8', 0.75 * a); glow(g, c[0], c[1], 520, '#fffbe6', 0.9 * a);
  g.save(); g.globalCompositeOperation = 'lighter';
  for (let i = 0; i < 28; i++) { const an = i * TAU / 28 + t * 0.07, w = 0.035 + 0.02 * hash(i, 3); fillPts(g, [c, pol(c, an - w, 1500), pol(c, an + w, 1500)], css('#ffe9a8', 0.1 * a * (0.5 + 0.5 * hash(i, 5)))); }
  g.restore();
  for (let i = 0; i < 12; i++) { const an = i * TAU / 12 + t * 0.25, p = [c[0] + Math.cos(an) * 720, c[1] + Math.sin(an) * 330]; glow(g, p[0], p[1], 110, '#fff2c0', 0.9 * a); fillPts(g, ring(p[0], p[1], 15 * a, 15 * a, 14), css('#fffbe6')); }
  for (let k = 4; k >= 1; k--) for (const sgn of [-1, 1]) { const sp = E.out3(clamp(a * 1.3 - k * 0.07)); if (sp <= 0.02) continue;
    person(g, 960 + sgn * k * 185 * sp, 740 + k * 6, 1.45 - k * 0.14, { who: 'krishna', col: faded('krishna', 0.3 + 0.13 * k, '#ffe9b0'), flip: sgn < 0, look: [0.4, 0], smile: 0.6, armR: [-0.4 - 0.2 * k, -1.2], armL: [1.74, 1.64] }); }
  person(g, 960, 750, 1.5, { who: 'krishna', armR: [lerp(1.4, -0.5, a), lerp(1.5, -1.3, a)], armL: [lerp(1.74, 3.6, a), lerp(1.64, 4.4, a)], look: [0, 0.3], smile: 0.8, blink: blinkAt(tt, 4) });
  const ay = 960, as = 0.6, ch = [960, ay - 270 * as + 10 * bowed];
  person(g, 960, ay, as, { who: 'arjuna', reachL: [ch[0] - 5, ch[1]], reachR: [ch[0] + 5, ch[1]], look: [0, lerp(-0.9, 0.9, bowed)], brow: 0.8 * (1 - bowed), bob: 16 * bowed, blink: bowed > 0.6, smile: 0.3, mouth: 0.4 * a * (1 - bowed) });
  g.restore();
  const fl = seg(t, L.t + L.d * 0.42, L.t + L.d * 0.47) * (1 - seg(t, L.t + L.d * 0.47, L.t + L.d * 0.62)); if (fl > 0) { g.fillStyle = css('#fffbe6', 0.6 * fl); g.fillRect(0, 0, W, H); }
}, { in: { type: 'dissolve', dur: 1.0 } });

// ---------- 12. He stands. The bow is back in his hand; Krishna sounds the conch and they ride on. ----------
shot('rise', CUE.rise, CUE.end, () => ({ back: fieldPlate(7) }), (g, local, t, S) => {
  const tt = on2(t), D = CUE.end - CUE.rise, u = local / D, up = E.io2(seg(tt, CUE['rise-say1'] + 0.6, CUE['rise-say1'] + 2.2)), lift = E.out3(seg(tt, CUE['rise-say2'] + 0.8, CUE['rise-say2'] + 1.5)), go = E.in2(seg(tt, CUE['rise-say2'] + 2.4, CUE.end)), s = 0.92, x = 760 + 700 * go, blow = seg(tt, CUE['rise-say2'] + 1.6, CUE['rise-say2'] + 2.0);
  g.save(); cam(g, lerp(960, 1080, E.io2(u)) + 300 * go, lerp(640, 590, E.io2(u)), lerp(1.3, 1.08, E.io2(u))); plateDraw(g, S.back);
  const o = { s, sink: 150 * (1 - up), bow: up > 0.5, bowRot: 0.12 - 0.2 * lift, conch: blow > 0, arjuna: { armL: up > 0.5 ? [lerp(1.9, -2.2, lift), lerp(1.1, -1.7, lift)] : undefined, tilt: 0.16 * (1 - up), look: [0.9, lerp(0.9, -0.3, up)], brow: up * 0.5, smile: lerp(-0.4, 0.8, up), blink: up < 0.2 },
    krishna: { flip: up < 0.6, armR: blow > 0 ? [lerp(1.4, -0.6, blow), lerp(1.5, -2.2, blow)] : undefined, look: [0.8, 0], smile: 0.9, tilt: -0.08 * blow } };
  team(g, x, 940, s, tt, go > 0 ? 1 : 0);
  chariot(g, x, 940, s, tt, -go * 30, riders(g, tt, o));
  if (blow > 0) for (let i = 0; i < 3; i++) { const rr = ((tt * 260 + i * 120) % 360) + 30, arc = []; for (let j = 0; j <= 10; j++) { const an = -1.1 + 0.9 * j / 10; arc.push([o.K.R[0] + 20 + Math.cos(an) * rr, o.K.R[1] - 20 + Math.sin(an) * rr]); } ink(g, arc, 5, { col: css('#fff6d8'), a: 0.7 * (1 - rr / 390), t0: 0.3, t1: 0.3, min: 0.3, seed: i }); }
  g.restore();
}, { in: { type: 'dissolve', dur: 1.0 } });

// ---------- 13. The palace again. Sanjaya finishes his telling; the old king bows his head. Then the title and the four teachings. ----------
shot('end', CUE.end, DUR, () => ({ back: palacePlate(), field: fieldPlate(7) }), (g, local, t, S) => {
  const tt = on2(t), u = local / (DUR - CUE.end), nod = seg(tt, CUE['end-say1'] + 5.5, CUE['end-say1'] + 6.5);
  g.save(); cam(g, lerp(900, 960, E.io2(u)), 530, lerp(1.0, 1.08, E.io2(u)));
  palaceScene(g, t, tt, S, { vision: 1 - seg(tt, CUE['end-say1'] + 5, CUE['end-say1'] + 6.5), nod: 0.14 * nod, smile: 0.2 * nod, sanjaya: { reachL: [690, 700], reachR: [700, 700], look: [0.9, 0], smile: 0.7, brow: 0.3 } });
  g.restore(); motes(g, t, 24, 5, [1100, 150, 700, 600], '#fff2d4', 0.35);
}, { in: { type: 'dissolve', dur: 1.0 } });
