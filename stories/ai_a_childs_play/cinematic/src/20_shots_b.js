// ================= A Child's Play: shots 5 to 8 (the chihuahua under the mushroom, the merry-go-round, the koala's tree, dawn) =================

// ---------- 5. Searle's room, and the paper's answer to it: a chihuahua under a giant mushroom, solving puzzles set in Korean. ----------
const HAN = [['가  나  다  ?', '라'], ['하나  둘  셋  ?', '넷']];        // ga na da ? -> ra (the next letter of the alphabet); one two three ? -> four
shot('dog', CUE.dog, CUE.loop, () => {
  const r = RNG(51), gy = x => 880 + 18 * Math.sin(x / 420 + 1) + 10 * Math.sin(x / 150);
  const sky = [[0, '#6fa8cf'], [380, '#b5d3d8'], [640, '#f3e2b4'], [760, '#f8ecc8']], cloud = { sh: '#aab8cc', mid: '#e6e8e4', lit: '#fff6e2', hi: '#ffffff', base: '#98a8bc' };
  const far = makePlate(-300, -160, 3300, 1300, 1, g => {
    g.save(); g.translate(-300, -160); paintSky(g, 3300, 960, sky, r, { n: 2400, var: 6 }); g.restore();
    cumulus(g, 500, 250, 620, 150, cloud, r, { n: 7 }); cumulus(g, 1500, 330, 420, 90, cloud, r, { n: 5 }); cumulus(g, 2350, 220, 560, 140, cloud, r, { n: 6 });
    for (const [yy, c, amp, sd] of [[690, '#a9c4c0', 60, 1], [750, '#8fb49a', 46, 2], [800, '#7aa678', 34, 3]]) { const h = [[-300, 1140]]; for (let x = -300; x <= 3000; x += 30) h.push([x, yy - amp * (0.5 + 0.5 * fbm(x / 500, sd, 3, 3))]); h.push([3000, 1140]); paintRegion(g, h, c, r, { size: 30, dens: 1.6, a: 0.28, cols: [c, mixv(c, '#ffffff', 0.12), mixv(c, '#2a4a3a', 0.12)], stretch: 3 }); }
    for (let i = 0; i < 16; i++) { const x = -250 + i * 205 + r() * 90; crown(g, x, 790 - r() * 30, 70 + r() * 50, 50 + r() * 30, ['#4a7a5a', '#629468', '#84b078', '#a8cc8a'], r, { haze: '#b5d3d8', hazeAmt: 0.3 }); }
    paperOver(g, 3300, 1300, 0.3);
  });
  const mid = makePlate(-300, 0, 3900, 1240, 1.1, g => {
    const gr = [[-300, 1240]]; for (let x = -300; x <= 3600; x += 24) gr.push([x, gy(x)]); gr.push([3600, 1240]);
    paintRegion(g, gr, '#7fae5c', r, { size: 30, dens: 2, a: 0.3, stretch: 3, colAt: (x, y, rr) => jit(stopsAt([[850, '#a4cc6e'], [980, '#7fae5c'], [1200, '#5a8a48']], y), rr, 12) });
    for (let i = 0; i < 260; i++) { const x = -300 + r() * 3900; dab(g, x, gy(x) + 30 + r() * 280, 8 + r() * 8, 6 + r() * 5, r() * 3, ['#fff6d8', '#f4a8b8', '#ffd36a', '#ffffff'][i % 4], 0.8, r); }
    tree(g, 150, gy(150) + 10, 620, 70, ['#33603c', '#4c8048', '#72a658', '#9cc870'], r, {}); tree(g, 1330, gy(1330) + 6, 520, 56, ['#33603c', '#4c8048', '#72a658', '#9cc870'], r, { lean: -0.04 }); tree(g, 2960, gy(2960) + 10, 660, 76, ['#33603c', '#4c8048', '#72a658', '#9cc870'], r, {});
    // the closed room: a plank shed with a slot in its door
    const hx0 = 520, hy = gy(700) + 8;
    for (let i = 0; i < 7; i++) slab(g, hx0 + i * 52, hy - 330 + (i % 2) * 4, hx0 + i * 52 + 54, hy, i % 3 ? '#b08a62' : '#a07c56', '#7a5a3a', { sw: 7, lw: 2.2, seed: 30 + i, rough: 2 });
    cels(g, rough([[hx0 - 40, hy - 320], [hx0 + 182, hy - 450], [hx0 + 404, hy - 320], [hx0 + 404, hy - 296], [hx0 - 40, hy - 296]], 2, 6, 14), { base: '#8a4a3c', sh: '#62302a', sw: 14, L: LIGHT, line: P.ink, lw: 3.2, seed: 8 });
    slab(g, hx0 + 120, hy - 230, hx0 + 250, hy, '#7a5a3a', '#54391f', { sw: 8, lw: 2.6, seed: 9 }); slab(g, hx0 + 150, hy - 150, hx0 + 220, hy - 136, '#1c1410', '#1c1410', { sw: 0, lw: 1.6, seed: 10, rough: 0.4 });
    for (let i = 0; i < 12; i++) dab(g, hx0 - 20 + r() * 400, hy - 6 + r() * 14, 40, 14, 0, '#5a8a48', 0.5, r);
    mushroomP(g, 2180, gy(2180) + 12, 1.12);
    for (const [mx, ms] of [[1760, 0.16], [2560, 0.22], [2660, 0.13], [1600, 0.1]]) mushroomP(g, mx, gy(mx) + 40, ms);
    blades(g, -300, 3600, x => gy(x) + 10, 900, r, ['#5a8a48', '#7fae5c', '#a4cc6e'], 30, { depth: 260 });
    paperOver(g, 3900, 1240, 0.3);
  });
  const fg = makePlate(-700, 760, 5600, 460, 1, g => { blades(g, -700, 4900, () => 1180, 520, r, ['#33603c', '#3f7046', '#2a5234'], 230, { depth: 40, a: 1 }); });
  return { far, mid, fg, gy };
}, (g, local, t, S) => {
  const tt = on2(t), f = x => said(6, x), tPan = f(0.2), tArr = f(0.42), tQ1 = f(0.54), tA1 = Math.max(f(0.63), tQ1 + 1.0), tQ2 = Math.max(f(0.71), tA1 + 1.1), tA2 = Math.max(f(0.8), tQ2 + 1.0), tBark = Math.max(f(0.93), tA2 + 1.2);
  const pan = E.io2(seg(t, tPan - 0.8, tArr + 0.6)), u = local / (CUE.loop - CUE.dog), cx = lerp(740, 1900, pan) + 40 * u, cy = lerp(560, 640, pan), z = lerp(1.0, 1.22, pan) + 0.08 * seg(t, tArr, CUE.loop);
  g.save(); layer(g, cx, cy, z, 0.45); g.translate(0, 60); plateDraw(g, S.far); g.restore();
  g.save(); layer(g, cx, cy, z, 1); plateDraw(g, S.mid);
  // slips of paper go into the room and come back out
  const hy = S.gy(700) + 8;
  for (let i = 0; i < 3; i++) { const t0 = CUE.dog + 0.5 + i * 1.5, k = seg(tt, t0, t0 + 1.4); if (k <= 0 || k >= 1) continue; const inn = k < 0.5, kk = inn ? k * 2 : (k - 0.5) * 2;
    cardP(g, inn ? lerp(380, 690, E.in2(kk)) : lerp(720, 1000, E.out2(kk)), hy - 143 - 30 * Math.sin(kk * Math.PI), inn ? '問' : '答', Math.min(1, inn ? (1 - kk) * 4 : kk * 4) * Math.min(1, (inn ? kk : 1 - kk) * 6 + 0.2), { size: 34, rot: 0.1 - 0.2 * kk, seed: i }); }
  // the chihuahua under the mushroom
  const dx = 1930, dy = S.gy(1930) + 34, q = tt >= tQ2 ? 1 : 0, tQ = q ? tQ2 : tQ1, tA = q ? tA2 : tA1, think = seg(tt, tQ, tQ + 0.3) * (1 - seg(tt, tA - 0.1, tA)), ans = seg(tt, tA, tA + 0.25), bark = tt > tBark ? Math.max(0, Math.sin((tt - tBark) * 14)) * (1 - seg(tt, tBark + 1.0, tBark + 1.2)) : 0;
  g.fillStyle = css('#2a4a2a', 0.25); g.beginPath(); g.ellipse(dx - 10, dy + 2, 130, 16, 0, 0, TAU); g.fill();
  const d = chi(g, dx, dy, 1.25, { flip: true, wag: Math.sin(tt * (ans > 0 ? 16 : 5)) * (ans > 0 ? 1 : 0.4), perk: Math.max(think, ans, bark), tilt: 0.16 * think - 0.05 * ans, look: [0.5, -0.4 * think], bark, blink: blinkAt(tt, 5) && !think });
  for (let k = 0; k < 2; k++) { const tq = k ? tQ2 : tQ1, ta = k ? tA2 : tA1, gone = 1 - seg(tt, k ? tBark + 1.6 : tQ2 - 0.5, k ? tBark + 2.0 : tQ2 - 0.2), ain = seg(tt, tq - 0.1, tq + 0.3);
    cardP(g, lerp(1300, 1520, E.out3(ain)), 560 + 8 * Math.sin(tt * 1.5 + k), HAN[k][0], Math.min(ain, gone), { size: 62, rot: -0.04, seed: 11 + k });
    const an = seg(tt, ta, ta + 0.35); cardP(g, lerp(d.nose[0] - 30, 1640, E.out3(an)), lerp(d.nose[1], 720, E.out3(an)) - 60 * Math.sin(an * Math.PI), HAN[k][1], Math.min(an, gone), { size: 70, rot: 0.06, seed: 15 + k, tick: seg(tt, ta + 0.45, ta + 0.8), base: '#fff3c4' }); }
  if (bark > 0.2) txt(g, 'woof!', d.top[0] - 150, d.top[1] - 10, 54, '#fff6e2', 0.95, { italic: true, rot: -0.14 });
  for (let i = 0; i < 16; i++) { const a = t * 0.5 + i * 2.1, x = 2180 + Math.cos(a * 0.7 + i) * (260 + 90 * hash(i, 3)), y = 560 + Math.sin(a + i * 3) * 130 + 60 * hash(i, 4); glowDot(g, x, y, 16, '#fff0a8', 0.5 + 0.4 * Math.sin(t * 3 + i * 2)); }
  g.restore();
  g.save(); layer(g, cx, cy, z, 1.5); plateDraw(g, S.fg); g.restore();
}, { in: { type: 'dip', dur: 1.0, color: '#fff2d4' } });

// ---------- 6. The road map: a merry-go-round of seven steps, in real 3D, turning each step to the front as it is named. ----------
shot('loop', CUE.loop, CUE.sleep, () => {
  const r = RNG(61);
  const back = makePlate(-100, -100, 2120, 1280, 1, g => {
    g.save(); g.translate(-100, -100); paintSky(g, 2120, 900, [[0, '#3a3a78'], [300, '#7a5a98'], [560, '#e89a7a'], [760, '#ffd9a0']], r, { n: 2000, var: 7 }); g.restore();
    stratus(g, 500, 470, 900, 26, '#c97a8a', '#ffd0a0', r); stratus(g, 1500, 380, 700, 22, '#a86a98', '#ffc0a0', r); cumulus(g, 1560, 560, 520, 110, { sh: '#8a6a98', mid: '#d99a98', lit: '#ffd9b0', hi: '#fff0d0', base: '#7a5a8a' }, r, { n: 6 });
    for (let i = 0; i < 60; i++) { g.fillStyle = css('#fff6e2', 0.3 + 0.5 * r()); g.beginPath(); g.arc(r() * 2000, -80 + r() * 380, 0.8 + r() * 1.6, 0, TAU); g.fill(); }
    const h = [[-100, 1180]]; for (let x = -100; x <= 2020; x += 30) h.push([x, 720 - 40 * fbm(x / 500, 2, 3, 3)]); h.push([2020, 1180]); paintRegion(g, h, '#6a6a8a', r, { size: 30, dens: 1.5, a: 0.28, cols: ['#6a6a8a', '#7a7098', '#5a5a7c'], stretch: 3 });
    const gr = [[-100, 1180]]; for (let x = -100; x <= 2020; x += 30) gr.push([x, 800 - 26 * Math.sin((x - 100) / 2000 * Math.PI)]); gr.push([2020, 1180]);
    paintRegion(g, gr, '#5a7a5c', r, { size: 34, dens: 2, a: 0.3, stretch: 3.5, colAt: (x, y, rr) => jit(stopsAt([[780, '#8a9a6a'], [900, '#5a7a5c'], [1180, '#3a5a4a']], y), rr, 12) });
    blades(g, -100, 2020, () => 880, 500, r, ['#3a5a4a', '#5a7a5c', '#8a9a6a'], 34, { depth: 280 });
    paperOver(g, 2120, 1280, 0.3);
  });
  return { back };
}, (g, local, t, S) => {
  const tt = on2(t), D = CUE.sleep - CUE.loop, u = local / D, f = x => said(7, x), STEP = TAU / 7, tn = [f(0.245), f(0.37), f(0.5), f(0.645), f(0.765), f(0.89), CUE.sleep - 1.0];
  const keys = [[CUE.loop, TAU * 1.0], [tn[0], 0, E.out3]]; for (let i = 1; i < 7; i++) { keys.push([tn[i] - 0.7, -(i - 1) * STEP]); keys.push([tn[i], -i * STEP, E.io3]); }
  const rot = kf(t, keys), front = tn.filter(x => t >= x - 0.2).length - 1;
  const pos = [lerp(-1.2, 1.0, E.io2(u)), lerp(2.7, 2.2, u), lerp(-10.4, -8.4, E.io2(u))], Pj = cam3(pos, [0, 2.35, 0], 1150);
  g.save(); layer(g, 960 + 120 * (u - 0.5), 540, 1.04, 0.5); plateDraw(g, S.back); g.restore();
  const R = 3.3, P3 = (a, rr, y) => [Math.sin(a) * rr, y, -Math.cos(a) * rr], c0 = Pj([0, 0, 0]), near = a => Math.cos(a) > 0;
  const sh = proj(Pj, ring(0, 0, 4.0, 4.0, 40).map(p => [p[0], 0.01, p[1]])); if (sh) fillPts(g, sh, css('#24303a', 0.35));
  const top = proj(Pj, ring(0, 0, 3.6, 3.6, 48).map(p => [p[0], 0.35, p[1]])), bot = proj(Pj, ring(0, 0, 3.6, 3.6, 48).map(p => [p[0], 0, p[1]]));
  if (top && bot) { const fr = []; for (let i = 0; i <= 24; i++) fr.push(bot[(i + 0) % 48]); cels(g, bot, { base: '#7a4a3c', sh: '#5a342a', sw: 0, line: P.ink, lw: 3 }); cels(g, top, { base: '#d9b384', sh: '#b98a58', sw: 14, L: { lx: 0, ly: -1 }, line: P.ink, lw: 3, seed: 4, after: gg => { for (let i = 0; i < 12; i++) { const a = rot + i / 12 * TAU, p = Pj(P3(a, 3.6, 0.35)), q = Pj(P3(a, 0.3, 0.35)); if (p && q) seam(gg, [p, q], 2.4, '#86603a', i, 0.6); } } }); }
  const lantern = i => {
    const a = rot + i * STEP, hang = Pj(P3(a, R, 4.0)), c = Pj(P3(a, R, 2.15)), base = Pj(P3(a, R, 0.35)); if (!c || !hang || !base) return;
    const k = c[2], isF = i === front, lit = isF ? E.out3(seg(tt, tn[i] - 0.2, tn[i] + 0.3)) : 0, w = k * (0.78 + 0.12 * lit), h = k * (1.0 + 0.14 * lit), sway = 0.05 * Math.sin(t * 1.3 + i * 2);
    ink(g, [base, [(base[0] + hang[0]) / 2, (base[1] + hang[1]) / 2], hang], Math.max(2, k * 0.05), { col: '#c9a24c', t0: 0.02, t1: 0.02, min: 0.85, seed: i });
    g.save(); g.translate(c[0], c[1]); g.rotate(sway);
    if (lit > 0) glowDot(g, 0, 0, w * 1.6, '#ffe6a0', 0.6 * lit);
    const dim = near(a) ? 0 : 0.35;
    cels(g, rough(catmull([[-w / 2, -h / 2 + 8], [-w / 2 + 8, -h / 2], [w / 2 - 8, -h / 2], [w / 2, -h / 2 + 8], [w / 2, h / 2 - 8], [w / 2 - 8, h / 2], [-w / 2 + 8, h / 2], [-w / 2, h / 2 - 8]], true, 3), 1, 3 + i, 10), { base: mixv(mixv('#f1e4c6', '#fff6d8', lit), '#4a4468', dim), sh: mixv('#d3c29c', '#4a4468', dim), sw: w * 0.05, L: LIGHT, line: P.ink, lw: Math.max(1.4, k * 0.016), seed: 5 + i });
    stepIcon(g, i, 0, -h * 0.12, w / 150, 1 - dim * 0.6);
    txt(g, STEPS[i], 0, h * 0.34, w * (STEPS[i].length > 9 ? 0.125 : 0.17), '#2a1610', 1 - dim * 0.5, { italic: true });
    txt(g, String(i + 1), -w * 0.36, -h * 0.38, w * 0.13, '#b3402a', 1 - dim * 0.5);
    g.restore();
  };
  const idx = [0, 1, 2, 3, 4, 5, 6], ang = i => rot + i * STEP;
  const canopy = nearSide => { const ap = Pj([0, 5.4, 0]); if (!ap) return; for (let j = 0; j < 14; j++) { const a0 = rot + j / 14 * TAU, a1 = a0 + TAU / 14, am = a0 + TAU / 28; if (near(am) !== nearSide) continue; const p0 = Pj(P3(a0, 3.9, 4.0)), p1 = Pj(P3(a1, 3.9, 4.0)), pm = Pj(P3(am, 3.95, 3.72)); if (!p0 || !p1 || !pm) continue;
    const red = j % 2 === 0, c = nearSide ? (red ? '#d9553f' : '#f3e6c8') : (red ? '#8a3a34' : '#a89a8a'); cels(g, [ap, p0, p1], { base: c, sh: mixv(c, '#3a2a40', 0.25), sw: nearSide ? 10 : 0, L: LIGHT, line: P.ink, lw: 2.4, seed: j }); cels(g, [p0, pm, p1], { base: nearSide ? (red ? '#f3e6c8' : '#d9553f') : '#6a5a6a', sh: '#6a5a6a', sw: 0, line: P.ink, lw: 2, seed: j + 20 }); } };
  canopy(false);
  idx.filter(i => !near(ang(i))).sort((a, b) => Math.cos(ang(a)) - Math.cos(ang(b))).forEach(lantern);
  const p0 = Pj([0, 0.35, 0]), p1 = Pj([0, 5.4, 0]); if (p0 && p1) { cels(g, capsule(p0, p1, c0[2] * 0.42, c0[2] * 0.3), { base: '#e8b13a', sh: '#b9822a', sw: c0[2] * 0.12, L: LIGHT, line: P.ink, lw: 3, seed: 6, after: gg => { for (let i = 0; i < 9; i++) { const y = lerp(p0[1], p1[1], (i + ((t * 0.15) % 1)) / 9); seam(gg, [[p0[0] - 60, y + 26], [p0[0] + 60, y - 26]], 7, '#d9553f', i, 0.8); } } }); }
  idx.filter(i => near(ang(i))).sort((a, b) => Math.cos(ang(a)) - Math.cos(ang(b))).forEach(lantern);
  canopy(true);
  const fin = Pj([0, 5.75, 0]); if (fin) { cels(g, ring(fin[0], fin[1], fin[2] * 0.22, fin[2] * 0.22, 16), { base: WD.gold, sh: '#e0a84a', sw: 4, L: LIGHT, line: P.ink, lw: 2.4 }); }
  // the robot, presenting each step as it comes round
  const rp = Pj([-4.3, 0, -2.2]), fl = Pj(P3(0, R, 2.6));
  if (rp && fl) { const pt = front >= 0 ? E.out3(seg(tt, tn[front] - 0.25, tn[front] + 0.15)) * (1 - seg(tt, tn[front] + 0.9, tn[front] + 1.2)) : 0, sc = rp[2] / 316;
    g.fillStyle = css('#24303a', 0.3); g.beginPath(); g.ellipse(rp[0], rp[1] + 3, 110 * sc, 9, 0, 0, TAU); g.fill();
    robot(g, rp[0], rp[1], sc, { reachR: pt > 0 ? [lerp(rp[0] + 70 * sc, rp[0] + 130 * sc, pt), lerp(rp[1] - 120 * sc, rp[1] - 250 * sc, pt)] : null, bendR: -1, look: [0.9, -0.5], tilt: 0.06 + 0.05 * pt, glow: 0.4 + 0.5 * pt, eye: front >= 3 && pt > 0.5 ? 'happy' : 'open', bob: -5 * pt, smile: 0.7, blink: blinkAt(tt, 2) }); }
  for (let i = 0; i < 14; i++) { const q = Pj([Math.sin(i * 2.4 + t * 0.2) * 5.5, 1 + 3.5 * hash(i, 2) + 0.3 * Math.sin(t + i), Math.cos(i * 2.4 + t * 0.2) * 5.5]); if (q) glowDot(g, q[0], q[1], q[2] * 0.12, '#ffe6a0', 0.55); }
}, { in: { type: 'dissolve', dur: 1.0 } });

// ---------- 7. Sleep. The robot dozes under a gum tree, tidying the day's pieces in a dream; the camera climbs to a koala who knows how. ----------
shot('sleep', CUE.sleep, CUE.dawn, () => {
  const r = RNG(71);
  const far = makePlate(-200, -1500, 2320, 2900, 0.8, g => {
    g.save(); g.translate(-200, -1500); paintSky(g, 2320, 2500, [[0, '#0c1230'], [1100, '#1c2a5a'], [2000, '#3a4a80'], [2500, '#5a6a98']], r, { n: 3000, var: 6 }); g.restore();
    for (let i = 0; i < 420; i++) { g.fillStyle = css('#f4f6ff', 0.3 + 0.6 * r()); g.beginPath(); g.arc(-200 + r() * 2320, -1500 + r() * 2300, 0.8 + r() * 2, 0, TAU); g.fill(); }
    glowDot(g, 560, -520, 420, '#dfe6ff', 0.25); fillPts(g, ring(560, -520, 130, 130, 50), '#f3ecd0'); for (const [mx, my, mr] of [[520, -560, 30], [610, -480, 22], [590, -570, 14]]) fillPts(g, scallop(mx, my, mr, mx, 6, 0.9), css('#d9d0b0', 0.8));
    for (const [yy, c, sd] of [[900, '#2a3a68', 1], [980, '#22305a', 2]]) { const h = [[-200, 1400]]; for (let x = -200; x <= 2120; x += 30) h.push([x, yy - 70 * fbm(x / 500, sd, 3, 3)]); h.push([2120, 1400]); paintRegion(g, h, c, r, { size: 30, dens: 1.4, a: 0.25, cols: [c, mixv(c, '#ffffff', 0.08)], stretch: 3 }); }
    paperOver(g, 2320, 2900, 0.3);
  });
  const bark = ['#8f96a8', '#a4aaba', '#7a8298'], pal = ['#1f3a44', '#2c5058', '#3f6a6a', '#5f8a80'];
  const mid = makePlate(-200, -1400, 2320, 2700, 1, g => {
    const gr = [[-200, 1300]]; for (let x = -200; x <= 2120; x += 30) gr.push([x, 985 - 16 * Math.sin(x / 300)]); gr.push([2120, 1300]);
    paintRegion(g, gr, '#2c4a50', r, { size: 34, dens: 2, a: 0.3, stretch: 3.5, cols: ['#2c4a50', '#365a5a', '#223c44'] }); blades(g, -200, 2120, () => 985, 420, r, ['#223c44', '#365a5a', '#4a7068'], 30, { depth: 240 });
    const limb = (c, w0, w1, sd) => { const shape = rib(catmull(c, false, 8), 1, 0, 1, s => lerp(w0, w1, s)); paintRegion(g, shape, bark[0], r, { size: 26, dens: 2.2, a: 0.3, cols: bark, ang: 1.5, angVar: 0.3, stretch: 3.5 }); g.save(); path(g, shape); g.clip(); path(g, offsetPts(shape, w0 * 0.3, 0)); g.fillStyle = css('#3a4466', 0.45); g.fill(); g.restore(); inkLoop(g, shape, 3.4, { col: P.inkCool, seed: sd, lx: -0.8, ly: -0.4 }); };
    limb([[1330, -300], [1150, -300], [900, -400], [640, -560], [470, -600]], 96, 30, 2); limb([[1400, -640], [1560, -820], [1800, -900], [2000, -1040]], 80, 26, 3);
    limb([[1440, 1040], [1400, 500], [1380, -100], [1400, -700], [1360, -1400]], 250, 130, 1);
    for (let i = 0; i < 26; i++) { const x = 1300 + r() * 220, y = -1200 + r() * 2100; seam(g, [[x, y], [x + 6 * (r() - 0.5), y + 60 + r() * 80]], 2.4, '#5a6280', i, 0.6); }
    for (const [x, y, rx, ry] of [[520, -700, 300, 150], [820, -900, 340, 170], [1850, -1080, 320, 170], [1500, -1180, 380, 160], [250, -520, 220, 120]]) crown(g, x, y, rx, ry, pal, r, { lumps: 10 });
    paperOver(g, 2320, 2700, 0.3);
  });
  const fg = makePlate(-500, -2200, 2920, 1500, 1, g => { for (const [x, y, rx, ry] of [[-150, -1150, 420, 240], [2150, -1000, 380, 260], [900, -1900, 500, 200]]) crown(g, x, y, rx, ry, ['#101e2c', '#162a36', '#1f3a44', '#2c5058'], r, { lumps: 11 }); });
  return { far, mid, fg };
}, (g, local, t, S) => {
  const tt = on2(t), f = x => said(8, x), tUp = f(0.27), up = E.io3(seg(t, tUp - 0.5, tUp + 2.3)), cx = lerp(1010, 1120, up), cy = lerp(600, -330, up), z = lerp(1.12, 1.3, up) + 0.04 * seg(t, tUp + 2.3, CUE.dawn);
  g.save(); layer(g, cx, cy, z, 0.4); plateDraw(g, S.far); g.restore();
  g.save(); layer(g, cx, cy, z, 1); plateDraw(g, S.mid);
  const br = Math.sin(tt * 1.6);
  // the robot asleep against the trunk; its dream sorts many pieces into a few
  g.fillStyle = css('#101a2a', 0.35); g.beginPath(); g.ellipse(1060, 1000, 200, 20, 0, 0, TAU); g.fill();
  const rb = robot(g, 1060, 1000, 1.25, { line: P.inkCool, sit: 1, eye: 'closed', droop: 0.9, glow: 0.25 + 0.2 * Math.sin(tt * 1.6), tilt: 0.16, lean: 0.05, bob: 3 * br, armL: [1.75, 1.3], armR: [1.4, 1.85], eyeCol: '#ffd36a', smile: 0.6 });
  const dk = (tt * 0.28) % 1, dc = [rb.head[0] - 250, rb.head[1] - 260], mg = E.io2(seg(dk, 0.25, 0.75));
  for (const [bx, by, rr] of [[rb.head[0] - 96, rb.head[1] - 118, 12], [rb.head[0] - 140, rb.head[1] - 164, 20]]) cels(g, ring(bx, by, rr, rr * 0.85, 14), { base: '#e8ecf8', sh: '#b8c0dc', sw: 3, L: LIGHT, line: P.inkCool, lw: 2 });
  cels(g, scallop(dc[0], dc[1], 150, 5, 9, 0.72), { base: '#e8ecf8', sh: '#b8c0dc', sw: 10, L: LIGHT, line: P.inkCool, lw: 2.8, seed: 5 });
  for (let i = 0; i < 12; i++) { const a = i * 2.4, home = [dc[0] + Math.cos(a) * (40 + 60 * hash(i, 3)), dc[1] + Math.sin(a) * (26 + 36 * hash(i, 4))], tg = [dc[0] + (i % 3 - 1) * 56, dc[1] + 4]; spark(g, lerp(home[0], tg[0], mg), lerp(home[1], tg[1], mg), 9 + 4 * mg, SPK[i % 3], Math.min(1, dk * 6, (1 - dk) * 6), i); }
  for (let i = 0; i < 3; i++) { const k = (tt * 0.33 + i / 3) % 1; txt(g, 'z', rb.head[0] + 96 + 70 * k + 14 * Math.sin(k * 6), rb.head[1] - 100 - 170 * k, 34 + 40 * k, '#dfe6ff', Math.min(1, k * 5) * (1 - k), { italic: true, rot: 0.2 }); }
  // the koala in the fork
  const kc = { fur: '#8f96aa', furSh: '#626a84', belly: '#c4c8d8', fluff: '#dfe2ee', fluffSh: '#aab0c8', nose: '#232030' };
  koala(g, 1228, -412, 1.35, { line: P.inkCool, breath: br, col: kc, tilt: 0.22 + 0.01 * br });
  for (let i = 0; i < 3; i++) { const k = (tt * 0.3 + i / 3) % 1; txt(g, 'z', 1150 - 60 * k, -560 - 150 * k, 30 + 36 * k, '#dfe6ff', Math.min(1, k * 5) * (1 - k) * up, { italic: true, rot: -0.2 }); }
  g.restore();
  g.save(); layer(g, cx, cy, z, 1.4); plateDraw(g, S.fg); g.restore();
  const ca = seg(t, f(0.55), f(0.55) + 0.5) * (1 - seg(t, CUE.dawn - 1.0, CUE.dawn - 0.5));
  caption(g, '14.5 hours of sleep a day', { x: 520, y: 470, size: 62, weight: 600, a: ca }); caption(g, 'the figure the paper quotes for koalas', { x: 520, y: 520, size: 28, italic: true, a: ca * 0.9 });
}, { in: { type: 'dissolve', dur: 1.2 } });

// ---------- 8. Dawn. The robot and the child build a tower together; it falls; they laugh and start again. ----------
shot('dawn', CUE.dawn, DUR, () => {
  const r = RNG(81), hill = x => 850 - 60 * Math.sin((x + 200) / 2400 * Math.PI) + 8 * Math.sin(x / 130);
  const far = makePlate(-300, -500, 2520, 1700, 1, g => {
    g.save(); g.translate(-300, -500); paintSky(g, 2520, 1400, [[0, '#4a5a9a'], [450, '#8a8ac0'], [800, '#f0a890'], [1050, '#ffd9a0'], [1250, '#fff0c8']], r, { n: 3000, var: 7 }); g.restore();
    glowDot(g, 1330, 720, 520, '#fff2c4', 0.6); fillPts(g, ring(1330, 720, 90, 90, 40), '#fff8e0');
    const cl = { sh: '#b08aa8', mid: '#f0b8a8', lit: '#ffe6c0', hi: '#fff8e8', base: '#9a7a9c' }; cumulus(g, 520, 380, 700, 170, cl, r, { n: 8 }); cumulus(g, 1750, 300, 520, 130, cl, r, { n: 6 }); stratus(g, 1000, 600, 1300, 24, '#e8a898', '#fff0d0', r);
    for (const [yy, c, sd] of [[760, '#b9a8c0', 1], [810, '#9aa8a0', 2]]) { const h = [[-300, 1200]]; for (let x = -300; x <= 2220; x += 30) h.push([x, yy - 60 * fbm(x / 520, sd, 3, 3)]); h.push([2220, 1200]); paintRegion(g, h, c, r, { size: 30, dens: 1.5, a: 0.28, cols: [c, mixv(c, '#ffffff', 0.12)], stretch: 3 }); }
    paperOver(g, 2520, 1700, 0.3);
  });
  const mid = makePlate(-300, 600, 2520, 760, 1.2, g => {
    const gr = [[-300, 1360]]; for (let x = -300; x <= 2220; x += 24) gr.push([x, hill(x)]); gr.push([2220, 1360]);
    paintRegion(g, gr, '#8fb86a', r, { size: 30, dens: 2, a: 0.3, stretch: 3, colAt: (x, y, rr) => jit(stopsAt([[790, '#c4d87a'], [920, '#8fb86a'], [1300, '#5f8f52']], y), rr, 12) });
    for (let i = 0; i < 200; i++) { const x = -300 + r() * 2520; dab(g, x, hill(x) + 30 + r() * 300, 8 + r() * 8, 6 + r() * 5, r() * 3, ['#fff6d8', '#f4a8b8', '#ffd36a'][i % 3], 0.8, r); }
    blades(g, -300, 2220, x => hill(x) + 8, 800, r, ['#5f8f52', '#8fb86a', '#c4d87a'], 30, { depth: 300 });
    paperOver(g, 2520, 760, 0.3);
  });
  const fg = makePlate(-700, 820, 3320, 520, 1, g => { blades(g, -700, 2620, () => 1300, 380, r, ['#3f6a44', '#4f7a4a', '#33583c'], 230, { depth: 40, a: 1 }); });
  return { far, mid, fg, hill };
}, (g, local, t, S) => {
  const tt = on2(t), f = x => said(9, x), tPut = f(0.9), tFall = tPut + 1.0, tLaugh = tFall + 0.75, wide = E.io2(seg(t, tFall + 0.6, tFall + 4.2));
  const cx = 960, cy = lerp(700, 505, wide), z = lerp(1.5, 1.0, wide) + 0.05 * seg(t, CUE.dawn, tPut);
  g.save(); layer(g, cx, cy, z, 0.35); plateDraw(g, S.far); g.restore();
  g.save(); layer(g, cx, cy, z, 1); plateDraw(g, S.mid);
  const gyy = 900, tx = 968, sz = 50, fall = seg(tt, tFall, tFall + 0.5), wob = seg(tt, tPut, tFall) * Math.sin((tt - tPut) * 16) * 0.07 * (1 - fall), laugh = seg(tt, tLaugh, tLaugh + 0.3), again = seg(tt, tLaugh + 2.2, tLaugh + 2.8);
  for (const px of [810, 1140, tx]) { g.fillStyle = css('#3a5a3a', 0.22); g.beginPath(); g.ellipse(px, gyy + 4, px === tx ? 50 : 130, 14, 0, 0, TAU); g.fill(); }
  const land = [[tx - 110, gyy - 22, 0.9], [tx + 70, gyy - 24, -1.2], [tx - 30, gyy - 22, 2.6], [tx + 150, gyy - 20, 0.5]], placed = tt >= tPut;
  for (let i = 0; i < 4; i++) { if (i === 3 && !placed) continue; const sx = tx + (i - 1.5) * wob * 60, sy = gyy - sz / 2 - i * sz, k = E.in2(fall), b = fall >= 1 ? 0 : 0;
    blockP(g, lerp(sx, land[i][0], E.out2(fall)), lerp(sy, land[i][1], k) - (fall > 0 && fall < 1 ? 40 * Math.sin(fall * Math.PI) * (i / 3) : 0), sz, i, wob * (i + 1) + land[i][2] * fall); }
  const topY = gyy - sz / 2 - 3 * sz, reach = E.out3(seg(tt, tPut - 0.9, tPut - 0.1)), back = seg(tt, tPut, tPut + 0.4);
  const shake = laugh * (1 - again) * Math.sin(tt * 18);
  const kd = kid(g, 810, gyy, 1.15, { sit: 1, reachR: laugh > 0 ? [856 + 20 * shake, gyy - 232] : [880, gyy - 70], reachL: laugh > 0 ? [764 - 20 * shake, gyy - 232] : null, bob: -5 * Math.abs(shake), tilt: 0.06 + 0.05 * shake, look: laugh > 0 ? [0.8, 0] : [0.9, lerp(0.2, -0.6, reach)], brow: fall > 0 && !laugh ? 1 : 0.3, smile: 0.5 + 0.5 * laugh, mouth: laugh > 0.4 ? 0.8 : fall > 0 ? 0.5 : 0, blink: (blinkAt(tt, 1) && !fall) || (laugh > 0.5 && again < 0.5) });
  const hand = placed ? [lerp(tx + 20, 1080, back), lerp(topY - 4, gyy - 80, back)] : [lerp(1080, tx + 22, reach), lerp(gyy - 80, topY - 6, reach) - 50 * Math.sin(reach * Math.PI)];
  const rb = robot(g, 1140, gyy, 1.1, { sit: 1, reachL: hand, bendL: -1, look: laugh > 0 ? [-0.8, 0] : [-0.8, lerp(0.3, -0.5, reach)], eye: laugh > 0.4 ? 'happy' : 'open', worry: fall > 0 && !laugh ? 0.9 : 0, glow: 0.3 + 0.7 * laugh, droop: 0.15, tilt: -0.05 - 0.05 * shake, bob: -4 * Math.abs(shake), mouth: laugh > 0.4 ? 0.8 : 0, smile: 0.7, blink: blinkAt(tt, 2) && !laugh });
  if (!placed) blockP(g, rb.L[0] - 6, rb.L[1] - 6, sz, 3, 0.1);
  g.restore();
  g.save(); layer(g, cx, cy, z, 1.45); plateDraw(g, S.fg); g.restore();
  motes(g, t, 30, 9, [0, 100, W, 800], '#fff6d8', 0.4, 3);
}, { in: { type: 'dip', dur: 1.4, color: '#fff0c8' } });
