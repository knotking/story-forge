// ================= scenes 7 to 12 (the airliner, the jet and the sound barrier, the jumbo, drones, Mars, and the sky full of all of them) =================
const airfield = (seed, o = {}) => simplePlate(seed, DAY, ['#a6b87a', '#8a9a66', '#6f7f52'], { clouds: FAIR, gy: 800, top: () => 800, back: o.back,
  front: (g, r) => { paintRegion(g, [[-80, 900], [2160, 900], [2160, 1140], [-80, 1140]], '#8a8a86', r, { size: 18, dens: 2, stretch: 6, a: 0.3, cols: ['#8a8a86', '#9a9a94', '#7a7a76'] }); for (let i = 0; i < 12; i++) fillPts(g, rectP(-40 + i * 200, 1010, 60 + i * 200, 1022), css('#f1ece0', 0.8)); } });
// ---------- 7. An airfield in the thirties. Passengers walk out to a twin-engined airliner; the propellers start. ----------
shot('airliner', CUE.airliner, CUE.jet, () => ({ back: airfield(71, { back: (g, r) => { slab(g, 60, 620, 520, 800, '#d9cdb0', '#a89c80', { sw: 10, seed: 3 }); fillPts(g, rectP(60, 600, 520, 624), css('#a04c40')); for (let i = 0; i < 5; i++) fillPts(g, rectP(100 + i * 84, 670, 150 + i * 84, 740), css('#8fc0de')); slab(g, 250, 500, 330, 620, '#d9cdb0', '#a89c80', { sw: 6, seed: 4 }); fillPts(g, rectP(236, 470, 344, 504), css('#8fc0de')); } }) }), (g, local, t, S) => {
  const tt = on2(t), D = CUE.jet - CUE.airliner, u = local / D, start = CUE['airliner-say1'] + 3.2;
  g.save(); cam(g, lerp(900, 1040, E.io2(u)), lerp(600, 580, u), lerp(1.12, 1.04, E.io2(u))); plateDraw(g, S.back);
  aircraft(g, 1200, 800, 2.3, -0.07, tt > start ? tt : 0.04, { L: 190, F: 50, col: '#d9dce0', sh: '#9a9ea6', stripe: '#a8382a', windows: 7, wingProps: 1, wheels: true });
  slab(g, 1050, 880, 1130, 960, '#7a7a76', '#55554f', { sw: 5, seed: 6 }); slab(g, 1090, 840, 1150, 960, '#8a8a86', '#5f5f5a', { sw: 5, seed: 7 });
  person(g, 1190, 838, 0.5, { who: 'pilot', armR: [-0.9 + 0.2 * Math.sin(tt * 6), -1.6], look: [-0.8, 0.2], smile: 0.8, blink: blinkAt(tt, 9) });
  for (const [i, who, sc] of [[0, 'singer', 0.82], [1, 'young', 0.88], [2, 'child', 0.6], [3, 'mid', 0.86]]) { const a = seg(tt, CUE.airliner + 0.3 + i * 0.9, CUE.airliner + 6.5 + i * 0.9), x = lerp(-120 - i * 40, 980 - i * 150, a), w = a < 1 ? walk(tt + i * 0.31) : { stride: 0, bob: 0 };
    person(g, x, 1010 + (i % 2) * 14, sc, Object.assign({ who, look: [0.9, -0.3], smile: 0.6, armR: a >= 1 && i === 2 ? [-0.9, -1.6 + 0.3 * Math.sin(tt * 7)] : undefined, blink: blinkAt(tt, i + 1) }, w));
    if (who !== 'child') slab(g, x + 30 * sc, 1010 - 150 * sc + w.bob, x + 78 * sc, 1010 - 96 * sc + w.bob, '#7a4a2a', '#52301a', { sw: 3, lw: 1.6, seed: 20 + i }); }
  g.restore();
}, { in: { type: 'dissolve', dur: 0.8 } });

// ---------- 8. High above the clouds. A jet with no propeller goes by; then the orange rocket plane outruns its own sound. ----------
shot('jet', CUE.jet, CUE.jumbo, () => { const r = RNG(81); return { back: makePlate(-80, -60, 2240, 1200, 1.25, g => { g.save(); g.translate(-80, -60); paintSky(g, 2240, 1200, [[0, '#16306a'], [500, '#3f7ac0'], [900, '#a6cce4'], [1200, '#e9eef0']], r, { n: 1500, var: 6 }); g.restore();
  for (let k = 0; k < 3; k++) for (let i = 0; i < 6; i++) cumulus(g, -40 + i * 420 + r() * 120 + k * 90, 900 + k * 80, 520, 120 + k * 20, FAIR, r, { n: 6, front: 0 }); paperOver(g, 2240, 1200, 0.3); }) }; }, (g, local, t, S) => {
  const tt = on2(t), D = CUE.jumbo - CUE.jet, u = local / D, a = (t - CUE.jet - 0.5) / (CUE['jet-say2'] - CUE.jet - 0.3), b0 = CUE['jet-say2'] - 0.2, b = clamp((t - b0) / (CUE.jumbo - b0 - 0.3)), boom = b0 + (CUE.jumbo - b0) * 0.52;
  g.save(); cam(g, 960, 540 + 8 * Math.sin(t * 0.8), 1.04); plateDraw(g, S.back);
  if (a > 0 && a < 1.15) { const x = lerp(-300, 2300, a), y = 420 - 60 * a; for (let i = 0; i < 12; i++) fillPts(g, ring(x - 190 - i * 34, y - 6 + 3 * Math.sin(i + t * 9), 8 + i * 2.2, 5 + i * 1.2, 10), css('#f6f6f2', 0.3 - i * 0.022)); aircraft(g, x, y, 1.2, -0.04, tt, { L: 170, F: 40, col: '#8a9a8a', sh: '#5f6c60', sweep: 0.2 }); }
  if (t > b0) { const mach = lerp(0.7, 1.06, E.io2(seg(t, b0, boom + 0.6))), x = lerp(300, 1150, E.io2(b)) + 500 * E.in2(seg(t, boom, CUE.jumbo)), y = 560 + 5 * Math.sin(t * 30) * seg(mach, 0.9, 1) * (t < boom ? 1 : 0);
    for (let i = 0; i < 16; i++) fillPts(g, ring(x - 210 - i * 44, y - 6 + 4 * Math.sin(i * 1.3 + t * 9), 9 + i * 2.6, 6 + i * 1.4, 10), css('#fbfbf6', 0.34 - i * 0.02));
    if (t > boom) { const rr = (t - boom) * 520; for (let k = 0; k < 2; k++) inkLoop(g, ring(x - 60, y, 30 + rr * (0.3 + k * 0.12), 60 + rr * (1 + k * 0.3), 30), 7 - k * 3, { col: css('#ffffff'), a: Math.max(0, 0.8 - (t - boom) * 0.6), seed: k }); for (const k of [-1, 1]) ink(g, [[x + 200, y], [x - 300, y + k * 260]], 4, { col: css('#ffffff'), a: Math.max(0, 0.7 - (t - boom) * 0.4), t0: 0, t1: 0.8, min: 0.2 }); }
    aircraft(g, x, y, 1.3, 0, tt, { L: 160, F: 36, col: '#f08a2a', sh: '#b85f1a', flame: 0.6 + seg(mach, 0.8, 1.05) });
    const al = seg(t, b0, b0 + 0.4) * (1 - seg(t, CUE.jumbo - 0.9, CUE.jumbo - 0.4)); g.restore(); caption(g, `Mach ${mach.toFixed(2)}`, { x: 1760, y: 150, align: 'right', size: 88, weight: 600, a: al }); caption(g, mach >= 1 ? 'faster than sound' : 'the speed of sound is Mach 1', { x: 1760, y: 194, align: 'right', size: 32, italic: true, a: al * 0.92 }); return; }
  g.restore();
}, { in: { type: 'dissolve', dur: 0.8 } });

// ---------- 9. A modern airport. The jumbo jet gathers speed along the runway, lifts its nose and climbs away. ----------
shot('jumbo', CUE.jumbo, CUE.drone, () => ({ back: airfield(91, { back: (g, r) => { slab(g, 1000, 660, 2100, 800, '#c9d2d8', '#8f9aa2', { sw: 10, seed: 3 }); for (let i = 0; i < 12; i++) fillPts(g, rectP(1030 + i * 88, 690, 1100 + i * 88, 770), css('#6fa6c8')); slab(g, 760, 420, 800, 800, '#c9d2d8', '#8f9aa2', { sw: 6, seed: 4 }); slab(g, 720, 380, 840, 440, '#8fc0de', '#5f90ae', { sw: 6, seed: 5 }); fillPts(g, [[716, 382], [780, 350], [844, 382]], css('#5a6a7a')); } }) }), (g, local, t, S) => {
  const tt = on2(t), D = CUE.drone - CUE.jumbo, k = (t - CUE.jumbo) / D, run = E.in2(clamp(k * 1.25)), rot = E.io2(seg(k, 0.5, 0.68)), climb = E.in2(seg(k, 0.58, 1)), x = lerp(-200, 1500, run), y = 930 - 420 * climb;
  g.save(); cam(g, lerp(800, 1200, E.io2(k)), lerp(600, 500, E.io2(seg(k, 0.5, 1))), 1.0); plateDraw(g, S.back);
  aircraft(g, 1780, 842, 0.8, 0, 0.04, { L: 180, F: 44, col: '#f4f4f0', sh: '#c2c2be', stripe: '#d9523c', windows: 12, jets: 1, sweep: 0.5, wheels: true });
  for (let i = 0; i < 10; i++) fillPts(g, ring(x - 470 - i * 46, y + 40 + 60 * rot + i * 3, 16 + i * 5, 10 + i * 3, 10), css('#f1f1ec', (0.26 - i * 0.022) * seg(run, 0.1, 0.4)));
  aircraft(g, x, y, 2.4, -0.26 * rot, tt, { L: 210, F: 56, col: '#f4f4f0', sh: '#c2c2be', tail: '#2f5f9a', stripe: '#2f5f9a', windows: 26, jets: 2, sweep: 0.7, hump: true, wheels: climb < 0.25 });
  g.restore();
}, { in: { type: 'dissolve', dur: 0.8 } });

// ---------- 10. A village among green hills. A drone with a red-cross box flies in and sets it down for the nurse; another films from above. ----------
shot('drone', CUE.drone, CUE.mars, () => ({ back: simplePlate(101, DAY, ['#a6c070', '#86a65c', '#6b8f46'], { clouds: FAIR, gy: 860, grass: GRASS,
  back: (g, r) => { const far = [[-80, 900]]; for (let x = -80; x <= 2160; x += 20) far.push([x, 640 - 120 * Math.max(0, Math.sin(x / 420 + 1)) * (0.7 + 0.3 * fbm(x / 160, 2, 5, 2))]); far.push([2160, 900]); paintRegion(g, far, '#7fa08a', r, { size: 14, dens: 2, stretch: 3, a: 0.3, cols: ['#7fa08a', '#90b098', '#6f9078'] });
    for (let i = 0; i < 6; i++) { const y = 760 + i * 16; paintRegion(g, [[900, y], [2160, y - 20], [2160, y - 8], [900, y + 12]], i % 2 ? '#c9c06a' : '#9ab85a', r, { size: 10, dens: 2, stretch: 5, a: 0.3 }); }
    for (const [x, w] of [[1500, 170], [1720, 150], [1900, 180]]) { slab(g, x, 760, x + w, 870, '#d9b88a', '#a8845c', { sw: 8, seed: x }); fillPts(g, [[x - 20, 764], [x + w / 2, 690], [x + w + 20, 764]], css('#a8743f')); fillPts(g, rectP(x + w / 2 - 16, 810, x + w / 2 + 16, 870), css('#5a3a22')); }
    for (let i = 0; i < 4; i++) tree(g, 80 + i * 240 + r() * 60, 870, 240 + r() * 100, 16, ['#26401f', '#3f5f2e', '#62843f', '#9bb866'], r, { crownR: 100 + r() * 30, lumps: 7 }); } }) }), (g, local, t, S) => {
  const tt = on2(t), D = CUE.mars - CUE.drone, u = local / D, k = seg(t, CUE.drone + 0.6, CUE.mars - 2.6), land = E.io2(seg(k, 0.6, 1)), x = lerp(-200, 1180, E.out2(k)), y = lerp(300, 720, land) + 10 * Math.sin(t * 2.4) * (1 - land * 0.7), got = k >= 1;
  g.save(); cam(g, lerp(900, 1040, E.io2(u)), lerp(520, 580, E.io2(u)), lerp(1.0, 1.1, E.io2(u))); plateDraw(g, S.back);
  quad(g, 1560 + 60 * Math.sin(t * 0.5), 250 + 14 * Math.sin(t * 1.9), 0.6, t, { col: '#3a3d46' });
  person(g, 1400, 1010, 1.0, { who: 'nurse', reachL: land > 0.5 ? [1200, lerp(700, y + 110, land)] : undefined, reachR: land > 0.5 ? [1250, lerp(700, y + 110, land)] : undefined, flip: true, look: [0.8, -0.8 + 0.6 * land], brow: 0.5, smile: 0.5 + 0.4 * land, blink: blinkAt(tt, 3) });
  person(g, 1620, 1020, 0.62, { who: 'child', flip: true, armR: got ? [-0.9, -1.6 + 0.3 * Math.sin(tt * 7)] : [-0.6, -2.2], look: [0.8, -0.8], smile: 0.9, brow: 0.6, blink: blinkAt(tt, 5) });
  g.fillStyle = css('#1e2a1a', 0.2 * land); g.beginPath(); g.ellipse(x, 930, 110 * land, 14 * land, 0, 0, TAU); g.fill();
  quad(g, x, y, 1.15, t, { box: true, tilt: 0.1 * (1 - k) });
  g.restore();
}, { in: { type: 'dissolve', dur: 0.8 } });

// ---------- 11. Mars. Thin air, red dust. The little helicopter spins up, lifts off and hangs there, its shadow under it. ----------
shot('mars', CUE.mars, CUE.end, () => ({ back: simplePlate(111, [[0, '#b98a60'], [400, '#d9b088'], [760, '#eccba0']], ['#c9764a', '#b05f38', '#8a4628'], { gy: 800, skyH: 900,
  back: (g, r) => { glow(g, 1500, 300, 160, '#f6f1e6', 0.8); fillPts(g, ring(1500, 300, 22, 22, 18), css('#fbf8ee')); const far = [[-80, 900]]; for (let x = -80; x <= 2160; x += 20) far.push([x, 720 - 60 * Math.max(0, Math.sin(x / 500 + 2)) - 30 * fbm(x / 120, 3, 5, 2)]); far.push([2160, 900]); paintRegion(g, far, '#b8805a', r, { size: 14, dens: 2, stretch: 3, a: 0.3, cols: ['#b8805a', '#c8906a', '#a8704c'] }); },
  front: (g, r) => { for (let i = 0; i < 60; i++) { const x = -80 + r() * 2240, y = 830 + r() * 300, s = (y - 780) / 60; cels(g, rough(ring(x, y, 6 * s + r() * 8, 4 * s + r() * 5, 8), 1.5, i, 6), { base: jit('#8a4a2c', r, 14), sh: '#5a2c1a', sw: 3, L: LIGHT, line: P.ink, lw: 1.2, seed: i }); }
    slab(g, 300, 760, 420, 810, '#e9e6de', '#a8a59c', { sw: 5, seed: 3 }); for (const x of [310, 360, 410]) cels(g, ring(x, 818, 15, 15, 12), { base: '#3a3632', lw: 1.6, line: P.ink, L: LIGHT, seed: x }); ink(g, [[380, 760], [384, 690]], 5, { col: css('#8a8d94'), t0: 0, t1: 0, min: 0.9 }); fillPts(g, rectP(364, 672, 404, 694), css('#e9e6de')); } }) }), (g, local, t, S) => {
  const D = CUE.end - CUE.mars, u = local / D, spin = seg(t, CUE.mars + 1.2, CUE.mars + 2.2), up = E.io2(seg(t, CUE.mars + 2.6, CUE.mars + 5.4)), y = 930 - 300 * up + 8 * Math.sin(t * 2.2) * up;
  g.save(); cam(g, lerp(1000, 960, E.io2(u)), lerp(640, 560, E.io2(u)), lerp(1.3, 1.08, E.io2(u))); plateDraw(g, S.back);
  g.fillStyle = css('#3a1c10', 0.35 - 0.15 * up); g.beginPath(); g.ellipse(1010 + 40 * up, 1022, 130 - 40 * up, 16 - 5 * up, 0, 0, TAU); g.fill();
  for (let i = 0; i < 10; i++) { const a = ((t * 0.7 + hash(i, 3)) % 1); g.fillStyle = css('#d9a07a', 0.3 * spin * (1 - up) * (1 - a)); g.beginPath(); g.ellipse(1000 + (hash(i, 4) - 0.5) * 500 * a, 1010 - a * 60, 30 + a * 60, 16 + a * 30, 0, 0, TAU); g.fill(); }
  marsCopter(g, 1000, y, 1.5, t, spin);
  g.restore();
}, { in: { type: 'dissolve', dur: 1.0 } });

// ---------- 12. The meadow again at sunset. Everything that ever flew goes over in a line, oldest first, above the child and the kite. ----------
shot('end', CUE.end, DUR, () => ({ back: simplePlate(121, [[0, '#3f5a8a'], [360, '#c9889a'], [620, '#f2b478'], [820, '#f8dca4']], ['#8aa05c', '#6f8a4e', '#566e3c'], { clouds: { sh: '#6a6a8c', mid: '#b08a94', lit: '#f6c8a0', hi: '#ffe9c8', base: '#5a5c80' }, grass: GRASS, gy: 860,
  back: (g, r) => { glow(g, 1300, 800, 600, '#fff2c8', 0.9); for (let i = 0; i < 5; i++) tree(g, 1500 + i * 150 + r() * 60, 870, 200 + r() * 100, 14, ['#1f3326', '#2f4a34', '#486a44', '#7a9a5a'], r, { crownR: 80 + r() * 30, lumps: 7 }); } }) }), (g, local, t, S) => {
  const tt = on2(t), D = DUR - CUE.end, u = local / D, span = D - 3;
  g.save(); cam(g, 960, lerp(520, 560, E.io2(u)), 1.0); plateDraw(g, S.back);
  const fly = (i, fn) => { const v = (t - CUE.end - 0.3 - i * 0.95) / 7.5; if (v > 0 && v < 1) fn(lerp(-260, 2180, v), 150 + (i % 4) * 95 + 14 * Math.sin(t * 1.3 + i), v); };
  fly(0, (x, y) => hotBalloon(g, x, y - 30, 0.42, tt)); fly(1, (x, y) => glider(g, x, y, 0.7, 0.05, tt)); fly(2, (x, y) => flyer(g, x, y, 0.5, -0.03, tt, true));
  fly(3, (x, y) => aircraft(g, x, y, 0.6, 0, tt, { L: 170, F: 40, col: '#c9ced6', sh: '#8a909a', prop: true }));
  fly(4, (x, y) => aircraft(g, x, y, 0.7, -0.03, tt, { L: 190, F: 50, col: '#d9dce0', sh: '#9a9ea6', stripe: '#a8382a', windows: 7, wingProps: 1 }));
  fly(5, (x, y) => aircraft(g, x, y, 0.6, 0, tt, { L: 160, F: 36, col: '#f08a2a', sh: '#b85f1a', flame: 1 }));
  fly(6, (x, y) => aircraft(g, x, y, 0.8, -0.04, tt, { L: 210, F: 56, col: '#f4f4f0', sh: '#c2c2be', tail: '#2f5f9a', stripe: '#2f5f9a', windows: 26, jets: 2, sweep: 0.7, hump: true }));
  fly(7, (x, y) => quad(g, x, y, 0.55, t, {}));
  for (let i = 0; i < 6; i++) { const v = ((tt - CUE.end) / 11 + i * 0.04) % 1.3; bird(g, lerp(2100, -150, v), 560 + 40 * Math.sin(i * 2.1) - v * 60, 18, Math.sin(tt * 11 + i), css('#2a2c3c', 0.85)); }
  const kp = [1100 + 30 * Math.sin(tt * 0.9), 620 + 16 * Math.sin(tt * 1.4)];
  const c = person(g, 620, 1010, 0.8, { who: 'child', armR: [-0.7, -1.1], armL: [1.9, 1.6], tilt: -0.1, look: [0.6, -0.9], brow: 0.6, smile: 0.9, blink: blinkAt(tt, 2) });
  kite(g, kp[0], kp[1], 1.0, 0.25 + 0.1 * Math.sin(tt * 1.7), tt, c.R);
  g.restore();
}, { in: { type: 'dissolve', dur: 1.0 } });
