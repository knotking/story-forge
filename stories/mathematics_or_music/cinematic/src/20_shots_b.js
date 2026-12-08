// ================= Mathematics or Music?: shots 6 to 11 (the string, the swap, the building blocks, one language, the school, the village) =================
// ---------- 6. The string, close. Every pluck leaves a chalk mark: a rhythm counted, a wave drawn, a string tuned, a tune written down. ----------
const PS = beatsIn(CUE.string + 0.9, CUE.swap - 0.2, TEMPO.tune);
const ST = { rhythm: said(13, 0.12), wave: said(13, 0.52), tune: said(14, 0.05), compose: said(14, 0.62) };
const SCELL = [455, 840, 1225, 1610], SLAB = ['rhythm', 'sound wave', 'tuning', 'composing'];
shot('string', CUE.string, CUE.swap, () => {
  const r = RNG(121);
  return { bg: makePlate(-80, -60, 2080, 1200, 1.1, g => {
    paintRegion(g, rectP(-80, -60, 2000, 1140), '#6f9a5c', r, { size: 150, dens: 2.2, a: 0.3, stretch: 1.6, angVar: 3, colAt: (x, y, rr) => jit(mixv(mixv('#a8c878', '#4c7a4c', clamp(y / 1000)), '#f2dfa0', 0.55 * Math.max(0, 1 - Math.hypot((x - 520) / 700, (y - 120) / 360))), rr, 16) });
    for (let i = 0; i < 40; i++) dab(g, r() * 1920, r() * 520, 90 + r() * 120, 60 + r() * 60, r() * 3, r() < 0.5 ? '#fff2c8' : '#d8e8a0', 0.08, r);
    slab(g, 232, 548, 1830, 872, '#a87a4c', '#7a5632', { sw: 9, lw: 3.2, seed: 3, rough: 1.4 });
    cels(g, rough(rectP(252, 566, 1810, 854), 1, 7, 14), { base: '#2c3d40', sh: '#213032', sw: 0, line: P.ink, lw: 2.2, seed: 4, after: gg => { for (let i = 0; i < 50; i++) dab(gg, 252 + r() * 1560, 566 + r() * 288, 80 + r() * 160, 8 + r() * 12, (r() - 0.5) * 0.4, '#5a7074', 0.1, r); } });
    paperOver(g, 2080, 1200, 0.3);
  }) };
}, (g, local, t, S) => {
  const tt = on2(t), u = seg(t, CUE.string, CUE.swap);
  g.save(); cam(g, 960, 540, lerp(1.0, 1.035, u)); plateDraw(g, S.bg);
  const LX = 40, LY = 276, LS = 4.6, LR = 0.012, pl = pulse(PS, tt, 9), ring_ = pulse(PS, t, 2.4), turn = E.io2(seg(tt, ST.tune + 0.5, ST.tune + 2.0));
  lute(g, LX, LY, LS, LR, { vib: ring_, ph: t });
  // the plucking hand
  { const sp = lutePt(LX, LY, LS, LR, 0.2), tip = [sp[0] + 6 * pl, sp[1] - 4 - 34 * pl], palm = [tip[0] - 60, tip[1] - 150], c = (pts, base, sh, seed, sw = 9) => cels(g, pts, { base, sh, sw, L: LIGHT, line: P.ink, lw: 3.4, seed });
    c(capsule([palm[0] - 250, palm[1] - 300], [palm[0] - 30, palm[1] - 36], 150, 120), NILO.top, NILO.topSh, 3, 16); c(capsule([palm[0] + 40, palm[1] + 10], [palm[0] + 110, palm[1] + 92], 44, 36), NILO.skin, NILO.skinSh, 4);
    c(ring(palm[0], palm[1], 78, 70, 26), NILO.skin, NILO.skinSh, 5, 12); c(capsule([palm[0] + 16, palm[1] + 40], tip, 46, 36), NILO.skin, NILO.skinSh, 6); }
  // a peg being turned as the string is tuned
  { const pg = xf([[284, 30]], mat(LX, LY, LR, LS))[0]; for (let i = 0; i < 2; i++) { const a0 = -0.6 + i * Math.PI + turn * 2.4, a = Math.min(seg(tt, ST.tune + 0.4, ST.tune + 0.7), 1 - seg(tt, ST.tune + 2.0, ST.tune + 2.5)); if (a > 0) { const arc = []; for (let k = 0; k <= 10; k++) arc.push(pol(pg, a0 + k * 0.11, 92)); ink(g, arc, 9, { col: '#fff2c8', a: 0.9 * a, t0: 0.5, t1: 0.05, min: 0.2 }); } } }
  // the four chalk pictures
  SCELL.forEach((cx, i) => { const t0 = [ST.rhythm, ST.wave, ST.tune, ST.compose][i]; chalkText(g, SLAB[i], cx, 628, 46, seg(tt, t0 - 0.2, t0 + 0.6), CHALK, 0.95, { align: 'center' }); if (i) chalk(g, [[cx - 192, 590], [cx - 194, 710], [cx - 192, 832]], 3, seg(tt, t0 - 0.3, t0 + 0.3), CHALK, i, 0.35); });
  { const n = Math.min(8, count(PS.filter(p => p >= ST.rhythm), tt)), last = pulse(PS, tt, 5);
    for (let k = 0; k < n; k++) { const x = SCELL[0] - 161 + k * 46 + (k > 3 ? 8 : 0), acc = k % 4 === 0, big = k === n - 1 ? 1 + 0.5 * last : 1; fillPts(g, ring(x, 716, (acc ? 15 : 11) * big, (acc ? 15 : 11) * big, 14), css(acc ? GOLD : CHALK, 0.95)); txt(g, String(k % 4 + 1), x, 786, 40, CHALK, 0.9, { italic: true, weight: 500 }); }
    if (n > 4) chalk(g, [[SCELL[0] + 4, 690], [SCELL[0] + 3, 750], [SCELL[0] + 4, 806]], 3.5, 1, CHALK, 8, 0.7); }
  { const pts = []; for (let k = 0; k <= 80; k++) pts.push([SCELL[1] - 160 + k * 4, 742 - 58 * Math.sin(k / 80 * TAU * 3)]); chalk(g, pts, 6, seg(tt, ST.wave, ST.wave + 1.5)); }
  { const ap = seg(tt, ST.tune + 0.2, ST.tune + 0.7), cyc = lerp(2.25, 3, turn); if (ap > 0) { for (let k = 0; k <= 26; k++) { const x = SCELL[2] - 160 + k * 12.3; fillPts(g, ring(x, 742 - 54 * Math.sin(k / 26 * TAU * 3), 4, 4, 8), css(GOLD, 0.85 * ap)); }
      const pts = []; for (let k = 0; k <= 80; k++) pts.push([SCELL[2] - 160 + k * 4, 742 - 54 * Math.sin(k / 80 * TAU * cyc)]); chalk(g, pts, 5.5, ap); tick(g, SCELL[2] + 130, 640, 1.2, seg(tt, ST.tune + 2.1, ST.tune + 2.5)); } }
  { const lp = seg(tt, ST.compose, ST.compose + 0.9); for (let k = 0; k < 5; k++) chalk(g, [[SCELL[3] - 165, 700 + k * 22], [SCELL[3], 701 + k * 22], [SCELL[3] + 165, 700 + k * 22]], 3, lp, CHALK, k + 2, 0.85);
    const n = count(PS.filter(p => p >= ST.compose + 0.7), tt); [[-110, 3], [-40, 1], [30, 2], [100, 0]].forEach(([dx, row], k) => { if (k < n) noteP(g, SCELL[3] + dx, 700 + row * 22 + 11, 0.95, GOLD, 0.95, -0.05, 1); }); }
  g.restore();
});

// ---------- 7. The swap. Their two lines turn out to be one line; then he takes the chalk and she takes the lute. ----------
const SW = { asha: [1680, 884], nilo: [2010, 884], s: 1.2, t: said(16, 0.14) };
const PW1 = beatsIn(CUE.swap + 0.6, SW.t - 0.3, TEMPO.tune), PW2 = beatsIn(SW.t + 1.7, CUE.blocks - 0.2, TEMPO.tune);
function handSlate(g, c, rot, n, t) {
  const T = p => xf(p, mat(c[0], c[1], rot, 1));
  cels(g, T(rough(rectP(-96, -70, 96, 70), 1.2, 3, 10)), { base: '#a87a4c', sh: '#7a5632', sw: 6, L: LIGHT, line: P.ink, lw: 2.8, seed: 3 }); cels(g, T(rough(rectP(-82, -56, 82, 56), 0.8, 5, 10)), { base: '#2c3d40', sh: '#213032', sw: 0, line: P.ink, lw: 1.8, seed: 4 });
  const pts = []; for (let k = 0; k <= 40; k++) pts.push([-68 + k * 3.4, -22 - 18 * Math.sin(k / 40 * TAU * 2)]); chalk(g, T(pts), 4.5, 1);
  for (let k = 0; k < Math.min(4, n); k++) fillPts(g, T(ring(-54 + k * 36, 30, 9, 9, 12)), css(k === 0 ? GOLD : CHALK, 0.95));
}
shot('swap', CUE.swap, CUE.blocks, () => ({ bg: closePlate() }), (g, local, t, S) => {
  const tt = on2(t), u = seg(t, CUE.swap, CUE.blocks), s = SW.s, k = E.io2(seg(tt, SW.t, SW.t + 1.2)), arc = Math.sin(Math.PI * k);
  g.save(); cam(g, lerp(1835, 1850, u), lerp(548, 536, u), lerp(1.0, 1.06, u)); plateDraw(g, S.bg);
  const lapY = 884 - 154 * s, LN = [SW.nilo[0] + 2, lapY], LA = [SW.asha[0] + 2, lapY], SA = [SW.asha[0], lapY + 22], SN = [SW.nilo[0], lapY + 22];
  const lp = [lerp(LN[0], LA[0], k), lerp(LN[1], LA[1], k) - 120 * arc], sp = [lerp(SA[0], SN[0], k), lerp(SA[1], SN[1], k) + 26 * arc], rot = lerp(-0.42, -0.98, k) - 0.2 * arc, srot = lerp(-0.06, 0.06, k), ls = s * 0.9;
  const pl1 = pulse(PW1, tt, 9), pl2 = pulse(PW2, tt, 9), n2 = count(PW2, tt), ringing = Math.max(pulse(PW1, t, 3), pulse(PW2, t, 3));
  const luteD = () => lute(g, lp[0], lp[1], ls, rot, { vib: ringing, ph: t }), slateD = () => handSlate(g, sp, srot, n2, tt);
  const lh = (pl) => { const p = lutePt(lp[0], lp[1], ls, rot, 0.13); return [p[0] + 5 * pl * s, p[1] - 9 * pl * s]; }, nk = lutePt(lp[0], lp[1], ls, rot, 0.62);
  const same = E.io2(seg(tt, said(15, 0.6), said(15, 0.94))), glad = E.out3(seg(tt, SW.t + 1.3, SW.t + 1.8));
  // the two lines in the air: his in gold, hers in chalk
  { const pr = seg(t, said(15, 0.12), said(15, 0.55)), a = 1 - seg(t, SW.t - 0.7, SW.t - 0.1), M = [1845, 470];
    if (pr > 0 && a > 0) for (const [src, col, ph, w] of [[[SA[0] + 20, SA[1] - 80], CHALK, Math.PI * (1 - same), 7], [[LN[0] - 30, LN[1] - 70], GOLD, 0, 7]]) {
      const pts = []; for (let i = 0; i <= 90 * pr; i++) { const v = i / 90, y = lerp(src[1], 60, v), join = sstep(clamp(v / 0.42)), x = lerp(src[0], M[0], join) + 30 * Math.sin(v * 15 - t * 2.2 + ph) * (0.25 + 0.75 * join); pts.push([x, y]); }
      if (pts.length > 2) { ink(g, pts, w * 3, { col: css(col), a: 0.14 * a * (1 + same), t0: 0.05, t1: 0.2, min: 0.5 }); ink(g, pts, w, { col: css(col), a: 0.92 * a, t0: 0.05, t1: 0.2, min: 0.4, seed: ph + 3 | 0 }); } } }
  person(g, SW.asha[0], SW.asha[1], s, ASHA, { sit: 1, seat: 80, mid: k < 0.5 ? slateD : luteD, reachL: k < 0.5 ? [sp[0] - 100, sp[1] + 52] : lh(pl2), reachR: k < 0.5 ? [sp[0] + 100, sp[1] + 44] : nk, bendL: 1,
    look: k < 0.5 ? [0.7 * (1 - same), -0.6 * same] : [0.2, 0.5 * (1 - glad)], tilt: 0.05 * Math.sin(tt * 1.2) + 0.05 * pl2, smile: 0.5 + 0.4 * glad, happy: glad > 0.5 && pl2 > 0.3, brow: 0.5 * same, bob: -3 * pl2, blink: blinkAt(tt, 1), sway: 0.3 * Math.sin(t * 0.8) });
  person(g, SW.nilo[0], SW.nilo[1], s, NILO, { sit: 1, seat: 80, mid: k < 0.5 ? luteD : slateD, reachL: k < 0.5 ? lh(pl1) : [sp[0] - 100, sp[1] + 50], reachR: k < 0.5 ? nk : [sp[0] - 40 + Math.min(3, n2) * 36, sp[1] + 34 - 14 * pl2], bendR: -1,
    look: k < 0.5 ? [-0.6 * (1 - same), -0.6 * same] : [-0.2, 0.7], tilt: 0.05 * Math.sin(tt * 1.4 + 1), smile: 0.6, happy: k < 0.5 && pl1 > 0.3, brow: 0.5 * same + 0.4 * glad, bob: -3 * pl1, blink: blinkAt(tt, 2) });
  notesRise(g, t, PW1, lutePt(LN[0], LN[1], ls, -0.42, 0.1), 1.1, { dx: 30, dy: 60, a: 0.55 }); notesRise(g, t, PW2, lutePt(LA[0], LA[1], ls, -0.98, 0.1), 1.2, { dx: -26, dy: 74 });
  g.restore();
});

// ---------- 8. Building blocks. A rich pattern from three kinds of bead; three particles; zero and one; addition. ----------
const BK = { p: '#e2674a', n: '#7f9ad0', e: GOLD };
function bead(g, x, y, R, col, a = 1) { if (a <= 0 || R <= 0.4) return; g.globalAlpha = a; fillPts(g, ring(x, y, R, R, R > 30 ? 30 : 14), css(mixv(col, '#1a1430', 0.38))); fillPts(g, ring(x - R * 0.12, y - R * 0.16, R * 0.84, R * 0.84, R > 30 ? 30 : 14), css(col)); if (R > 30) { inkLoop(g, ring(x, y, R, R, 34), R * 0.07, { col: P.inkCool }); fillPts(g, ring(x - R * 0.34, y - R * 0.4, R * 0.2, R * 0.14, 12), css(mixv(col, '#ffffff', 0.5))); } g.globalAlpha = 1; }
const BT = { b: said(18, 0) - 0.3, c: said(19, 0) - 0.4, d: said(20, 0) - 0.4, e: said(21, 0) - 0.3 };
const NOTEBITS = ['00000111100', '00000111110', '00000100110', '00000100010', '00000100010', '00111100010', '01111100000', '01111100000', '00111000000'];
const ADDT = beatsIn(said(20, 0.16), said(20, 0.16) + 21 * 0.24, 0.24);
function atomP(g, x, y, s, t, a) { if (a <= 0) return; g.globalAlpha = a; const orb = ring(x, y, 150 * s, 56 * s, 50).map(p => [x + (p[0] - x) * Math.cos(-0.4) - (p[1] - y) * Math.sin(-0.4), y + (p[0] - x) * Math.sin(-0.4) + (p[1] - y) * Math.cos(-0.4)]); inkLoop(g, orb, 3.5 * s + 1, { col: css('#cfe0ff'), a: 0.7 * a, bias: 0 }); g.globalAlpha = 1;
  bead(g, x - 22 * s, y + 4 * s, 34 * s, BK.p, a); bead(g, x + 24 * s, y - 4 * s, 34 * s, BK.n, a); const e = orb[Math.floor(((t * 0.35) % 1) * 50)]; bead(g, e[0], e[1], 15 * s, BK.e, a); }
shot('blocks', CUE.blocks, CUE.one, () => {
  const r = RNG(133);
  return { bg: makePlate(0, 0, W, H, 1, g => { paintRegion(g, rectP(0, 0, W, H), '#1a2248', r, { size: 170, dens: 3, a: 0.1, stretch: 2, angVar: 3, colAt: (x, y, rr) => jit(mixv('#2a3468', '#141a3c', clamp(Math.hypot((x - 960) / 1100, (y - 460) / 640))), rr, 10) }); for (let i = 0; i < 90; i++) { g.fillStyle = css('#cfd8ff', 0.1 + 0.25 * r()); g.beginPath(); g.arc(r() * W, r() * H, 0.8 + r() * 1.8, 0, TAU); g.fill(); } paperOver(g, W, H, 0.34); }) };
}, (g, local, t, S) => {
  const tt = on2(t); plateDraw(g, S.bg);
  // A. one rich pattern, and the three kinds of bead it is made of
  { const a = Math.min(seg(t, CUE.blocks + 0.2, CUE.blocks + 1.2), 1 - seg(t, said(18, 0.3), said(18, 0.42))); if (a > 0) { const z = lerp(1, 2.7, E.io2(seg(t, said(17, 0.5), said(17, 1) + 0.6))), spin = t * 0.05, grow = seg(t, CUE.blocks + 0.2, said(17, 0.45));
      for (let i = 0; i < 430 * E.out2(grow); i++) { const rr = 14.6 * Math.sqrt(i + 0.5) * z, th = i * 2.39996 + spin, x = 960 + Math.cos(th) * rr, y = 470 + Math.sin(th) * rr * 0.96; if (x < -40 || x > W + 40 || y < -40 || y > H + 40) continue; bead(g, x, y, (i % 3 === 2 ? 5.4 : 7.6) * z, [BK.p, BK.n, BK.e][i % 3], a); } } }
  // B. protons, neutrons, electrons
  { const a = Math.min(seg(t, said(18, 0.36), said(18, 0.44)), 1 - seg(t, BT.c - 0.3, BT.c + 0.3)); if (a > 0) { const join = E.io3(seg(t, said(18, 1) + 0.35, said(18, 1) + 1.5));
      [['proton', BK.p, 520, 82, 0.4, 0.66], ['neutron', BK.n, 960, 82, 0.49, 0.79], ['electron', BK.e, 1400, 44, 0.58, 0.92]].forEach(([name, col, x, R, f0, f1], i) => { const pop = E.out3(seg(tt, said(18, f0), said(18, f0) + 0.35)), wob = 6 * Math.sin(t * 1.4 + i * 2);
        bead(g, lerp(x, 960 + (i - 0.5) * 46 * (i < 2 ? 1 : 0), join), lerp(420 + wob, 420, join), R * pop * (1 - join), col, a * (1 - seg(join, 0.7, 1)));
        chalkText(g, name, x, 610, 76, seg(tt, said(18, f1) - 0.15, said(18, f1) + 0.45), CHALK, 0.95 * a * (1 - seg(join, 0, 0.4)), { align: 'center' }); });
      atomP(g, 960, 420, 2.1, t, a * seg(join, 0.55, 1)); } }
  // C. zero and one
  { const a = Math.min(seg(t, BT.c, BT.c + 0.4), 1 - seg(t, said(20, 0) - 0.1, said(20, 0) + 0.5)); if (a > 0) { const sweep = seg(tt, BT.c + 0.1, said(19, 0.6)) * 13;
      NOTEBITS.forEach((row, j) => { for (let i = 0; i < 11; i++) { const p = clamp(sweep - i - j * 0.15), on = row[i] === '1', x = 330 + i * 50, y = 240 + j * 50; if (p <= 0) continue; if (on) { g.fillStyle = css(GOLD, 0.3 * p * a); g.fillRect(x - 23, y - 23, 46, 46); } txt(g, row[i], x, y + 2, 36, on ? GOLD : '#8f9ac8', (on ? 1 : 0.6) * p * a, { weight: on ? 700 : 500 }); } });
      const z0 = E.out3(seg(tt, said(19, 0.76), said(19, 0.76) + 0.4)), z1 = E.out3(seg(tt, said(19, 0.92), said(19, 0.92) + 0.4));
      txt(g, '0', 1210, 450, 330 * (0.7 + 0.3 * z0), CHALK, z0 * a); txt(g, '1', 1530, 450, 330 * (0.7 + 0.3 * z1), GOLD, z1 * a); } }
  // D. addition: one more, and one more, and one more
  { const a = Math.min(seg(t, said(20, 0.1), said(20, 0.1) + 0.4), 1 - seg(t, BT.e - 0.6, BT.e)); if (a > 0) { const n = count(ADDT, tt), pl = pulse(ADDT, tt, 8), pz = E.out3(seg(tt, said(20, 0.84), said(20, 0.84) + 0.45)); let k = 0;
      for (let row = 1; row <= 6; row++) for (let i = 0; i < row; i++) { if (k < n) bead(g, 1230 + (i - (row - 1) / 2) * 76, 150 + row * 84, 27 * (k === n - 1 ? 1 + 0.35 * pl : 1), k === n - 1 ? '#fff2c8' : GOLD, a); k++; }
      txt(g, '+', 600, 440, 420 * (0.7 + 0.3 * pz), CHALK, pz * a, { weight: 500 }); } }
  // E. three simple alphabets, and the hope of one for our own world
  { const a = seg(t, BT.e, BT.e + 0.5); if (a > 0) { const ap = i => a * E.out3(seg(tt, BT.e + 0.3 + i * 0.4, BT.e + 0.8 + i * 0.4)), gl = E.out3(seg(tt, said(21, 0.5), said(21, 0.5) + 0.8)), G = [960, 650];
      [520, 960, 1400].forEach((x, i) => { const p = seg(tt, said(21, 0.55) + i * 0.2, said(21, 0.55) + 0.9 + i * 0.2); chalk(g, bez([x, 400], [x, 500], [lerp(x, G[0], 0.6), 560], [G[0] + (i - 1) * 70, G[1] - 80], 24), 4, p, CHALK, i + 3, 0.55 * a); });
      atomP(g, 520, 300, 0.72, t, ap(0)); txt(g, '0 1', 960, 302, 120, CHALK, ap(1)); txt(g, '+', 1400, 296, 190, CHALK, ap(2), { weight: 500 });
      if (gl > 0) { glowDot(g, G[0], G[1], 250, GOLD, 0.3 * gl * (0.8 + 0.2 * Math.sin(t * 2))); cels(g, ring(G[0], G[1], 104 * gl, 104 * gl, 40), { base: '#4f8fb8', sh: '#346a92', sw: 16, L: LIGHT, line: P.inkCool, lw: 3, seed: 3,
        after: gg => { for (const [dx, dy, R, sd] of [[-34, -30, 46, 3], [44, 26, 40, 8], [-50, 52, 24, 5], [40, -62, 20, 9]]) fillPts(gg, scallop(G[0] + dx * gl, G[1] + dy * gl, R * gl, sd, 6, 0.8), css('#7fb468')); } }); }
      txt(g, '?', G[0] + 190, G[1] - 20, 150, GOLD, E.out3(seg(tt, said(21, 0.82), said(21, 0.82) + 0.4)) * a, { italic: true, rot: 0.12 }); } }
}, { in: { type: 'dissolve', dur: 0.8 } });

// ---------- 9. One language. At night the lines of Asha's slate rise over the village as a staff of light, carrying notes and numbers alike. ----------
const ONE = { asha: [992, hillY(992) + 12], nilo: [1108, hillY(1108) + 12], s: 0.6 };
const P9 = beatsIn(CUE.one + 0.8, CUE.school - 0.3, TEMPO.tune);
const N9 = P9.filter(p => p >= said(23, 0.1)).slice(0, 4);                           // the four notes that fly to the slate
const hillFolk = (C, time) => time === 'night' ? tintC(C, '#14244c', 0.36) : time === 'dusk' ? tintC(C, '#6a3f6a', 0.16) : C;
shot('one', CUE.one, CUE.school, () => ({ bg: hillPlate('night') }), (g, local, t, S) => {
  const tt = on2(t), s = ONE.s, [sx, sy, sw, sh] = HILL.slate, t23 = said(23, 0), t24 = said(24, 0);
  const cm = kf(t, [[CUE.one, [930, 512, 1.12]], [t23 - 0.6, [925, 500, 1.15]], [t23 + 1.5, [960, 628, 1.8]], [t24 - 0.7, [960, 626, 1.84]], [t24 + 1.6, [690, 556, 1.12]], [CUE.school, [670, 540, 1.1]]]);
  g.save(); cam(g, cm[0], cm[1], cm[2]); plateDraw(g, S.bg);
  windowsLit(g, i => 0.25 * (i % 3 === 0 ? 1 : 0) + E.out3(seg(tt, t24 + 1.2 + (8 - i) * 0.38, t24 + 1.8 + (8 - i) * 0.38)));
  staffOfLight(g, t, seg(t, said(22, 0.26), said(22, 0.26) + 3.2), i => seg(tt, said(22, 0.4) + i * 0.56, said(22, 0.4) + i * 0.56 + 0.5));
  slateP(g, sx, sy, sw, sh, hillY(sx + sw / 2) + 8, { night: true });
  for (let k = 0; k < 5; k++) chalk(g, [[sx + 8, sy + 14 + k * 5], [sx + 70, sy + 13 + k * 5], [sx + sw - 8, sy + 14 + k * 5]], 1.6, seg(tt, said(22, 0.1), said(22, 0.1) + 1.0), '#fff2c8', k, 0.85);
  chalkText(g, '1  2  3', sx + 20, sy + 66, 30, 1, CHALK, 0.94, { upright: true });
  N9.forEach((tp, j) => { if (tt >= tp + 0.9) noteP(g, sx + 26 + j * 32, sy + 98, 0.36, GOLD, 1, -0.05, 1); });
  lanternP(g, sx + sw + 18, sy - 30, 0.7, LCOLS[1], 1, 3);
  const wr = seg(tt, said(22, 0.1), said(22, 0.1) + 1.0), look = E.io2(seg(tt, said(22, 0.45), said(22, 0.45) + 0.8));
  person(g, ONE.asha[0], ONE.asha[1], s, hillFolk(ASHA, 'night'), { sit: 1, line: P.inkCool, reachL: wr > 0 && wr < 1 ? [sx + sw - 10, sy + 20 + wr * 20] : null, look: [lerp(-0.8, -1, look), lerp(0, -0.9, look)], tilt: -0.1 * look, brow: 0.7 * look, smile: 0.7, blink: blinkAt(tt, 1), sway: 0.3 * Math.sin(t * 0.8) });
  const h = niloPlays(g, ONE.nilo[0], ONE.nilo[1], s, t, P9, { C: hillFolk(NILO, 'night'), line: P.inkCool, look: [-0.8, -0.6] });
  notesRise(g, t, P9.filter(p => !N9.includes(p)), h.src, s * 1.4, { dx: 14, dy: 70, a: 0.7 });
  N9.forEach((tp, j) => { const f = seg(t, tp, tp + 0.9); if (f <= 0 || f >= 1) return; const a = h.src, b = [sx + 26 + j * 32, sy + 98], e = E.io2(f), p = [lerp(a[0], b[0], e), lerp(a[1], b[1], e) - 70 * Math.sin(Math.PI * e)]; glowDot(g, p[0], p[1], 26, GOLD, 0.5); noteP(g, p[0], p[1], lerp(0.6, 0.36, e), '#fff2c8', 1, 0.4 * (1 - e), 1); });
  g.restore();
}, { in: { type: 'dissolve', dur: 1.0 } });

// ---------- 10. The school under the tree. Numbers and notes on one slate; the children clap what Asha counts. ----------
const SCH = { slate: [796, 536, 230, 156], back: [1085, 1195, 1300, 1408], front: [1140, 1268, 1392] };
const PB = beatsIn(CUE.school + 0.7, CUE.village - 0.2, TEMPO.tune);
shot('school', CUE.school, CUE.village, () => ({ bg: hillPlate('morning', 47) }), (g, local, t, S) => {
  const tt = on2(t), u = seg(t, CUE.school, CUE.village), [sx, sy, sw, sh] = SCH.slate, nb = count(PB, tt), col = (nb + 3) % 4, cl = pulse(PB, tt, 7), started = nb > 0;
  g.save(); cam(g, lerp(1130, 1150, u), lerp(628, 610, u), lerp(1.42, 1.52, E.io2(u))); plateDraw(g, S.bg);
  slateP(g, sx, sy, sw, sh, hillY(sx + sw / 2) + 8);
  for (let k = 0; k < 4; k++) { const hot = started && k === col, x = sx + 40 + k * 50; if (hot) glowDot(g, x, sy + 78, 46, GOLD, 0.35 * (0.4 + 0.6 * cl)); txt(g, String(k + 1), x, sy + 44, 44, hot ? GOLD : CHALK, 0.95, { weight: 500 }); noteP(g, x - 6, sy + 126, 0.62, hot ? GOLD : CHALK, 0.95, -0.05, 1); }
  chalk(g, [[sx + 14, sy + 78], [sx + sw / 2, sy + 80], [sx + sw - 14, sy + 78]], 2.4, 1, CHALK, 4, 0.5);
  const tip = [sx + 40 + col * 50, sy + 84], hand = [sx - 26, sy + 104 - 6 * cl];
  ink(g, [hand, [(hand[0] + tip[0]) / 2, (hand[1] + tip[1]) / 2 - 2], tip], 5, { col: '#8a6240', t0: 0.02, t1: 0.35, min: 0.5, seed: 4 });
  person(g, 736, hillY(736) + 8, 0.62, ASHA, { reachR: hand, bendR: -1, look: [0.9, 0.1], smile: 0.8, mouth: cl > 0.5 ? 0.5 : 0, bob: -2 * cl, blink: blinkAt(tt, 1), sway: 0.3 * Math.sin(t * 0.8) });
  const clapper = (C, x, y, s, i, back) => { const c = [x, y - 112 * s], gap = 30 * s * (1 - cl) + 3; person(g, x, y, s, C, { sit: 1, back, reachL: back ? null : [c[0] - gap, c[1] - 4 * s], reachR: back ? null : [c[0] + gap, c[1] - 4 * s], armL: [1.75 - 0.25 * cl, 1.2 - 0.5 * cl], armR: [1.39 + 0.25 * cl, 1.94 + 0.5 * cl], bendL: 1, bendR: -1, bob: -3 * cl, tilt: 0.06 * Math.sin(tt * 1.3 + i * 2), happy: cl > 0.4, smile: 0.7, look: [-0.7, -0.2], blink: blinkAt(tt, 10 + i), sway: Math.sin(tt + i) }); };
  SCH.back.forEach((x, i) => clapper(KIDS[i], x, hillY(x) + 14, 0.5, i, false));
  const h = niloPlays(g, 1545, hillY(1545) + 30, 0.62, t, PB, { look: [-0.9, 0] });
  notesRise(g, t, PB, h.src, 0.8, { dx: -8, dy: 60, a: 0.7 });
  SCH.front.forEach((x, i) => clapper(KIDS[(i * 2 + 4) % 5], x, hillY(x) + 112, 0.62, i + 4, true));
  g.restore();
}, { in: { type: 'dissolve', dur: 1.0 } });

// ---------- 11. The village at dusk. Lanterns, dancing, windows lit; the staff of light over it all. ----------
const PV = beatsIn(CUE.village + 0.6, DUR - 3.0, TEMPO.tune);
const DANCE = [[FOLK[0], 300, 0.46], [KIDS[0], 392, 0.36], [FOLK[3], 486, 0.46], [KIDS[3], 580, 0.36], [FOLK[4], 1560, 0.46], [KIDS[1], 1650, 0.36], [FOLK[5], 1745, 0.46]];
shot('village', CUE.village, DUR, () => ({ bg: hillPlate('dusk', 53) }), (g, local, t, S) => {
  const tt = on2(t), u = E.io2(seg(t, CUE.village, DUR)), bp = pulse(PV, tt, 5), s = 0.6, [sx, sy, sw, sh] = HILL.slate;
  g.save(); cam(g, lerp(985, 960, u), lerp(585, 528, u), lerp(1.2, 1.0, u)); plateDraw(g, S.bg);
  windowsLit(g, i => E.out3(seg(tt, CUE.village + 0.4 + i * 0.3, CUE.village + 1.0 + i * 0.3)));
  staffOfLight(g, t, 1, () => 1, 0.5 + 0.3 * seg(t, said(28, 0), said(28, 1)));
  cels(g, capsule([604, 500], [610, hillY(610) + 8], 9, 12), { base: '#6a4a3a', sh: '#4a3228', sw: 3, L: LIGHT, line: P.ink, lw: 2, seed: 3 });
  stringOf(g, [606, 506], [1228, 424], 70, 6, t, { w: 2 }).forEach((p, i) => lanternP(g, p[0], p[1], 0.8, LCOLS[i % 6], E.out3(seg(tt, said(27, 0.08) + i * 0.42, said(27, 0.08) + i * 0.42 + 0.5)) * (0.9 + 0.1 * Math.sin(t * 1.3 + i)), i));
  slateP(g, sx, sy, sw, sh, hillY(sx + sw / 2) + 8); chalkText(g, '1  2  3', sx + 20, sy + 52, 30, 1, CHALK, 0.94, { upright: true }); for (let j = 0; j < 4; j++) noteP(g, sx + 26 + j * 32, sy + 94, 0.36, GOLD, 1, -0.05, 1);
  DANCE.forEach(([C, x, sc], i) => { const sw_ = Math.sin((tt - PV[0]) * Math.PI / TEMPO.tune + i * 1.3), wv = 0.2 * sw_; person(g, x + 6 * sw_, hillY(x) + 10 + (sc > 0.4 ? 6 : 0), sc, hillFolk(C, 'dusk'), { lean: 0.06 * sw_, bob: -5 * bp, stride: 0.3 * sw_, happy: true, smile: 0.8, sway: sw_, armL: [4.0 + wv, 4.5 + wv], armR: [-0.86 + wv, -1.36 + wv] }); });
  const cl = bp, c = [742, hillY(742) + 6 - 190 * s];
  person(g, 742, hillY(742) + 6, s, hillFolk(ASHA, 'dusk'), { reachL: [c[0] - 4 - 16 * (1 - cl), c[1]], reachR: [c[0] + 4 + 16 * (1 - cl), c[1]], bendL: 1, bendR: -1, bob: -3 * cl, happy: true, smile: 0.8, look: [0.8, 0], sway: Math.sin(tt * 1.2) });
  const h = niloPlays(g, HILL.nilo[0], HILL.nilo[1], s, t, PV, { C: hillFolk(NILO, 'dusk') });
  notesRise(g, t, PV, h.src, s * 1.5, { dx: -16, dy: 74, a: 0.8 });
  g.restore();
}, { in: { type: 'dissolve', dur: 1.0 } });
