// ================= The First Christmas: the wise men, the gifts, the gathering, tonight, and the monk again =================
const WISE = [['wise1', '#7a2a3a', '#d9b07a'], ['wise2', '#2a4f8a', '#c9a06c'], ['wise3', '#3a6a4a', '#e2bc8a']];
// the wise men's gifts. glint 0..1 makes one shine
function gift(g, kind, x, y, s, glint = 0) {
  const T = p => xf(p, mat(x, y, 0, s));
  if (kind === 0) { gcels(g, T(rough(rectP(-34, -40, 34, 0), 1, 3, 8)), GOLD, GOLDSH, s, 3, { after: gg => fillPts(gg, T(rectP(-6, -40, 6, 0)), css('#8a5a1a', 0.6)) }); gcels(g, T(catmull([[-38, -40], [-30, -62], [30, -62], [38, -40]], true, 4)), '#f2cc5a', GOLDSH, s, 4); }
  if (kind === 1) { gcels(g, T(catmull([[-10, -66], [10, -66], [14, -52], [30, -30], [24, -4], [0, 2], [-24, -4], [-30, -30], [-14, -52]], true, 5)), '#d9d2c0', '#a8a08a', s, 5, { after: gg => fillPts(gg, T(rectP(-32, -36, 32, -28)), css(GOLD)) }); fillPts(g, T(ring(0, -72, 7, 7, 10)), css(GOLD)); }
  if (kind === 2) { gcels(g, T(catmull([[-8, -80], [8, -80], [9, -50], [24, -30], [20, -2], [0, 2], [-20, -2], [-24, -30], [-9, -50]], true, 5)), '#4a7a8a', '#2e525e', s, 6, { after: gg => fillPts(gg, T(rectP(-26, -24, 26, -16)), css(GOLD)) }); fillPts(g, T(rectP(-9, -90, 9, -78)), css('#8a5a34')); }
  if (glint > 0) { g.save(); g.globalCompositeOperation = 'screen'; glow(g, x, y - 36 * s, 150 * s, '#fff2b0', 0.8 * glint); g.restore(); greatStar(g, x + 10 * s, y - 50 * s, 7 * s, 0, glint); }
}
function caravan(g, tt, x0, yAt, s, o = {}) {
  WISE.forEach(([w, cloth, base], i) => { const x = x0 - i * (o.gap ?? 330) * s / 0.5, y = yAt(x) + 14;
    camel(g, x, y, s, tt + i * 0.6, { walk: o.walk ?? 1, cloth, base, sh: mixv(base, '#5a3a2a', 0.4), riderS: 0.92, rider: (rx, ry, rs) => who(g, w, rx, ry, rs, { sit: 'chair', look: [0.8, -0.7], smile: 0.4, blink: blinkAt(tt, i + 20), fade: NF(0.12), armL: [1.5, 1.0], armR: i === 0 && o.point ? [lerp(1.4, -0.5, o.point), lerp(1.5, -0.7, o.point)] : [1.5, 1.9] }) }); });
}

// ---------- far away in the east: wise men, a new star ----------
const MAGISTAR = [1500, 60];
shot('magi', CUE.magi, CUE.star, () => ({ back: P_dunes() }), (g, local, t, S) => {
  const u = local / span('magi'), tt = on2(t), l = LN('magi'), down = E.io2(seg(t, CUE.magi + 0.6, l.t + 1.8)), rise = E.out2(seg(t, CUE.magi, l.t + l.d));
  g.save(); cam(g, lerp(1160, 1040, down), lerp(120, 540, down), lerp(1.0, 1.06, u)); plateDraw(g, S.back);
  greatStar(g, MAGISTAR[0], MAGISTAR[1] + 110 * (1 - rise), 30, t, 1);
  caravan(g, tt, lerp(820, 1220, u), duneY, 0.5, { point: seg(tt, l.t + l.d * 0.3, l.t + l.d * 0.45) * (1 - seg(tt, l.t + l.d * 0.8, l.t + l.d)) });
  g.restore(); tint(g, '#0c1440', 0.04);
}, DIP);

// ---------- the star goes ahead of them and stops ----------
shot('star', CUE.star, CUE.gifts, () => ({ back: P_stableW() }), (g, local, t, S) => {
  const u = local / span('star'), tt = on2(t), l = LN('star'), go = E.out3(seg(t, CUE.star, l.t + l.d * 0.62)), stop = seg(t, l.t + l.d * 0.6, l.t + l.d * 0.95), k = E.io2(u);
  g.save(); cam(g, lerp(900, 960, k), lerp(380, 520, k), lerp(1.0, 1.06, k));
  stableWide(g, t, S, { star: [lerp(250, STB.star[0], go), lerp(-10, STB.star[1], go)], beam: stop, starR: 26 });
  caravan(g, tt, lerp(280, 560, E.out2(seg(t, CUE.star, l.t + l.d))), () => 978, 0.52, { walk: 1 - seg(t, l.t + l.d - 0.6, l.t + l.d), gap: 250 });
  g.restore(); tint(g, '#0c1440', 0.04);
}, DISS);

// ---------- gold, frankincense and myrrh ----------
shot('gifts', CUE.gifts, CUE.gathering, () => ({ back: P_stableIn() }), (g, local, t, S) => {
  const u = local / span('gifts'), l = LN('gifts'), k = E.io2(u);
  g.save(); cam(g, lerp(880, 1000, k), 600, lerp(1.04, 1.1, k));
  stableIn(g, t, S, { held: true, mgx: 1380, oxX: 100, front: (gg, tt) => {
    const J = who(gg, 'joseph', 1640, 990, 1.18, { look: [-0.9, 0.3], smile: 0.6, blink: blinkAt(tt, 2), armR: [1.0, 0.2] }); staff(gg, J.R, 290, 1.18);
    gcels(gg, rough(rectP(1290, 880, 1470, 1000), 3, 4, 10), '#c8a658', '#8a6c34', 1, 31);
    const M = who(gg, 'mary', 1380, 1002, 1.16, { sit: 'chair', look: [-0.7, 0.4], smile: 0.7, blink: blinkAt(tt, 1), tilt: -0.06, reachL: [1330, 800], reachR: [1440, 790], bendL: -1 });
    babe(gg, 1372, 786, 1.15, { glow: 0.7, glowR: 100, rot: -0.22 });
    const kn = seg(tt, l.t + 0.1, l.t + l.d * 0.24), words = [0.62, 0.74, 0.9];
    [['wise1', 1010, 0], ['wise2', 720, 1], ['wise3', 440, 2]].forEach(([w, x, i]) => {
      const down = kn > 0.25 + i * 0.25, gl = Math.sin(Math.PI * seg(tt, l.t + l.d * words[i] - 0.2, l.t + l.d * words[i] + 1.3)), gx = x + 120, gy = down ? 880 - 24 * gl : 800;
      who(gg, w, x, 996, 1.1, { sit: down ? 'kneel' : undefined, look: [0.9, down ? -0.1 : 0.3], brow: 0.3, smile: 0.6, blink: blinkAt(tt, 20 + i), tilt: down ? 0.08 : 0, reachL: [gx - 34, gy - 10], reachR: [gx + 30, gy - 14], bendL: -1 });
      gift(gg, i, gx, gy + 20, 1.25, gl);
    });
  } });
  g.restore(); motes(g, t, 22, 6, [500, 300, 1000, 500], '#ffe2a0', 0.4);
}, DISS);

// ---------- everyone gathered under the star; Mary keeps it all in her heart ----------
function gathered(g, t, S, o) {
  stableWide(g, t, S, { mary: { look: [0.9, 0.4] }, extra: (gg, tt, k) => {
    const { x, y } = STB;
    camel(gg, 1640, 900, 0.5, tt, { flip: true, cloth: WISE[0][1], base: mixv(WISE[0][2], NIGHTC, 0.2), sh: mixv('#8a6a4a', NIGHTC, 0.3) }); camel(gg, 1790, 930, 0.54, tt + 1, { flip: true, cloth: WISE[1][1], base: mixv(WISE[1][2], NIGHTC, 0.2), sh: mixv('#8a6a4a', NIGHTC, 0.3) });
    [['shepherdOld', -520, 20, 1], ['shepherd', -640, 36, 1], ['shepherdBoy', -420, 44, 0]].forEach(([w, dx, dy, kn], i) => { const P1 = who(gg, w, x + dx, y + dy, k * (i === 2 ? 0.72 : 1), { sit: kn ? 'kneel' : undefined, look: [0.9, -0.1], smile: 0.7, blink: blinkAt(tt, 3 + i), fade: NF(0.16), armR: i === 1 ? [1.0, 0.2] : undefined }); if (i === 1) staff(gg, P1.R, 250 * k, k, true); });
    for (const [dx, dy, s, sd, fl] of [[-760, 60, 0.5, 1, 0], [-850, 30, 0.42, 2, 0], [-560, 90, 0.52, 3, 0], [-700, 110, 0.56, 4, 1]]) sheep(gg, x + dx, y + dy, s, tt, { seed: sd, lie: sd % 2, flip: fl, wool: mixv('#f1ead8', NIGHTC, 0.16), sh: mixv('#c4baa2', NIGHTC, 0.34) });
    [['wise1', 440, 24], ['wise2', 550, 40], ['wise3', 660, 22]].forEach(([w, dx, dy], i) => { who(gg, w, x + dx, y + dy, k, { sit: 'kneel', flip: true, look: [-0.9, -0.1], smile: 0.6, blink: blinkAt(tt, 20 + i), fade: NF(0.14) }); });
    for (let i = 0; i < 3; i++) gift(gg, i, x + 250 + i * 46, y + 40, 0.62, 0.25 + 0.2 * Math.sin(tt * 1.4 + i));
  } });
}
shot('gathering', CUE.gathering, LN('gathering').t - 0.4, () => ({ back: P_stableW() }), (g, local, t, S) => {
  const u = seg(t, CUE.gathering, LN('gathering').t - 0.4), k = E.io2(u);
  g.save(); cam(g, lerp(960, 960, k), lerp(600, 560, k), lerp(1.3, 1.08, k)); gathered(g, t, S); g.restore(); tint(g, '#0c1440', 0.04);
}, DISS);
shot('mary', LN('gathering').t - 0.4, at('gathering', 1, 1) + 0.5, () => ({ back: P_stableIn() }), (g, local, t, S) => {
  const l = LN('gathering'), u = seg(t, l.t - 0.4, l.t + l.d + 0.5), k = E.io2(u), tt0 = on2(t), tr = seg(tt0, l.t + l.d * 0.5, l.t + l.d * 0.66);
  g.save(); cam(g, lerp(1340, 1370, k), lerp(700, 680, k), lerp(1.7, 1.95, k));
  stableIn(g, t, S, { held: true, mgx: 1380, oxX: 100, front: (gg, tt) => {
    gcels(gg, rough(rectP(1290, 880, 1470, 1000), 3, 4, 10), '#c8a658', '#8a6c34', 1, 31);
    who(gg, 'mary', 1380, 1002, 1.16, { sit: 'chair', look: [-0.3, 0.9], smile: 0.75, blink: blinkAt(tt, 1), shut: tr > 0.5, tilt: -0.1 - 0.04 * tr, reachL: [1330, 800], reachR: tr > 0.5 ? [1392, 742] : [1440, 790], bendL: -1 });
    babe(gg, 1366, 790, 1.15, { glow: 0.7, glowR: 100, rot: -0.22 });
  } });
  g.restore(); motes(g, t, 16, 6, [400, 200, 1100, 600], '#ffe2a0', 0.4);
}, DISS);
shot('gathering-up', at('gathering', 1, 1) + 0.5, CUE.window, () => ({ back: P_stableW() }), (g, local, t, S) => {
  const u = seg(t, at('gathering', 1, 1) + 0.5, CUE.window), k = E.io2(u);
  g.save(); cam(g, 960, lerp(540, 250, k), lerp(1.06, 1.0, k)); gathered(g, t, S); g.restore(); tint(g, '#0c1440', 0.04);
}, DISS);

// ---------- and still, every year: a window in the snow ----------
function xmasTree(g, x, y, h, t) {
  const tt = on2(t), tiers = 5; gcels(g, rectP(x - h * 0.05, y - h * 0.12, x + h * 0.05, y), '#6a4628', '#42281a', 1, 3);
  for (let i = 0; i < tiers; i++) { const u = i / tiers, w = h * 0.44 * (1 - u * 0.78), y0 = y - h * (0.1 + u * 0.72), y1 = y0 - h * 0.3;
    gcels(g, rough(catmull([[x - w, y0], [x - w * 0.5, y0 - (y0 - y1) * 0.5], [x, y1], [x + w * 0.5, y0 - (y0 - y1) * 0.5], [x + w, y0], [x + w * 0.4, y0 + 10], [x, y0 + 2], [x - w * 0.4, y0 + 10]], true, 4), 3, i, 8), '#2e6a46', '#1c4a30', 1, 4 + i, { sw: 12 });
    for (let j = 0; j < 4 - (i > 2 ? 1 : 0); j++) { const lx = x - w * 0.7 + j * w * 0.46 + hash(i * 7 + j, 3) * 10, ly = y0 - 16 - hash(i * 7 + j, 4) * (y0 - y1) * 0.4, on = 0.55 + 0.45 * Math.sin(tt * 2.2 + (i * 7 + j) * 1.9), c = ['#ffd24a', '#ff7a5a', '#8ad0ff', '#fff2c0'][(i + j) % 4]; glow(g, lx, ly, 26, c, 0.6 * on); fillPts(g, ring(lx, ly, 5.4, 5.4, 10), css(c)); } }
  greatStar(g, x, y - h * 1.04, 9, t, 1);
}
shot('window', CUE.window, CUE.closing, () => ({ back: P_snow() }), (g, local, t, S) => {
  const u = local / span('window'), tt = on2(t), l = LN('window'), down = E.io2(seg(t, CUE.window + 0.5, l.t + 1.6)), lit = seg(tt, l.t + l.d * 0.34, l.t + l.d * 0.4), gf = E.out2(seg(tt, l.t + l.d * 0.5, l.t + l.d * 0.68)), k = E.io2(u);
  g.save(); cam(g, lerp(1030, 960, down), lerp(-110, 560, down), lerp(1.0, 1.12, seg(t, l.t + 1.6, until('window')))); plateDraw(g, S.back);
  greatStar(g, SNOWSTAR[0], SNOWSTAR[1], 30, t, 1);
  g.save(); g.beginPath(); g.rect(640, 360, 640, 440); g.clip();
  xmasTree(g, 1140, 812, 400, t);
  for (const [x, c] of [[1010, '#b8382c'], [1076, '#3f6fb8'], [1236, '#e9b83a']]) { gcels(g, rough(rectP(x - 28, 750, x + 28, 804), 1, x, 8), c, mixv(c, '#000000', 0.3), 1, x); fillPts(g, rectP(x - 5, 750, x + 5, 804), css('#f3ead0')); }
  const fx = lerp(560, 700, gf);
  if (gf > 0) { const Fp = who(g, 'father', fx, 1076, 1.0, Object.assign({ look: [0.8, 0.5], smile: 0.8, blink: blinkAt(tt, 30), reachL: [fx + 20, 760], reachR: [fx + 80, 756], bendL: -1 }, gf < 1 ? walk(tt) : {})); gcels(g, rough(rectP(fx + 14, 716, fx + 88, 776), 1, 5, 8), '#3f8a5a', '#2a643f', 1, 9); fillPts(g, rectP(fx + 46, 716, fx + 56, 776), css('#e9b83a')); }
  who(g, 'mother', 860, 1076, 1.0, { look: [-0.5, 0.8], smile: 0.8, blink: blinkAt(tt, 31), mouth: tt > l.t + l.d * 0.42 && tt < l.t + l.d * 0.5 ? 0.3 + 0.2 * Math.sin(tt * 3) : 0, armL: [2.0, 1.2] });
  who(g, 'girl', 770, 1040, 0.76, { look: [0.3, 0.9], smile: 0.9, brow: 0.5 * lit, blink: blinkAt(tt, 32), reachR: lit < 1 ? [800, 690] : [806, 750], mouth: tt > l.t + l.d * 0.42 && tt < l.t + l.d * 0.5 ? 0.3 + 0.2 * Math.sin(tt * 3 + 1) : 0 });
  g.restore();
  gcels(g, rough(rectP(796 - 12, 690, 796 + 12, 798), 0.8, 3, 8), '#f6edd4', '#d4c49c', 1, 3); gcels(g, ring(796, 798, 22, 6, 14), '#9a7a3a', '#6a5020', 1, 4);
  if (lit > 0) { glow(g, 796, 660, 420, '#ffd27a', 0.6 * lit); flame(g, 796, 684, 1.5, t, 2); }
  windowFrame(g);
  g.restore(); snow(g, t, 150, 5);
}, { in: { type: 'dissolve', dur: 1.6 } });

// ---------- the monk closes his book ----------
shot('closing', CUE.closing, CUE.endcard, () => ({ back: P_cell(), table: P_cellTable() }), (g, local, t, S) => {
  const u = local / span('closing'), tt = on2(t), l = LN('closing'), shut = E.io2(seg(tt, l.t + l.d * 0.5, l.t + l.d + 0.3)), away = seg(tt, l.t + l.d + 0.9, l.t + l.d + 1.5), k = E.io2(seg(t, l.t + l.d + 0.6, CUE.endcard + 1));
  g.save(); cam(g, lerp(960, 1300, k), lerp(590, 400, k), lerp(1.42, 1.9, k));
  cell(g, t, S, { line: l, open: 1 - shut, star: 13 + 6 * k, pose: { look: away > 0.5 ? [0.9, -0.8] : shut > 0.9 ? [0, 0.1] : [0.2, 0.8], tilt: away > 0.5 ? 0.12 : 0.04, smile: 0.7, reachR: shut > 0.02 && shut < 0.98 ? [944 + 150 * Math.cos(shut * Math.PI), 790 - 100 * Math.sin(shut * Math.PI)] : shut >= 0.98 ? [900, 776] : [1040, 790], reachL: shut >= 0.98 ? [850, 780] : [846, 790] } });
  g.restore(); motes(g, t, 14, 3, [200, 200, 900, 500], '#ffd9a0', 0.3);
}, { in: { type: 'dissolve', dur: 1.4 } });

// ---------- peace on earth ----------
shot('endcard', CUE.endcard, DUR, () => ({ back: P_field() }), (g, local, t, S) => {
  const u = local / span('endcard'), l = LN('endcard'), a1 = seg(t, l.t - 0.2, l.t + 1.0), a2 = seg(t, l.t + l.d + 0.3, l.t + l.d + 1.3);
  g.save(); cam(g, lerp(1160, 1200, u), lerp(470, 500, u), 1.0); plateDraw(g, S.back);
  greatStar(g, FIELD.star[0], FIELD.star[1], 30, t, 1, { beam: 400, beamW: 2 });
  for (const [x, y, s, sd] of [[700, 900, 0.6, 1], [860, 940, 0.7, 2], [1010, 890, 0.5, 3]]) sheep(g, x, y, s, on2(t), { lie: true, seed: sd, flip: sd === 2, wool: mixv('#f1ead8', NIGHTC, 0.24), sh: mixv('#c4baa2', NIGHTC, 0.42) });
  g.restore(); tint(g, '#0c1440', 0.08);
  caption(g, 'Peace on earth.', { x: 690, y: 430, size: 104, a: a1, col: '#fff2d0', weight: 500 });
  caption(g, 'Merry Christmas', { x: 690, y: 530, size: 52, a: a2, col: '#ffe2a0', italic: true });
}, { in: { type: 'dissolve', dur: 1.6 } });
// The last line is lettered large on the end card, so it is not also shown as a subtitle (this replaces the kit's subtitles()).
function subtitles(g, t) {
  if (B.subtitles === false) return;
  for (const n of B.narration || []) {
    if (n.t >= CUE.endcard) continue;
    const a = Math.min(seg(t, n.t - 0.15, n.t + 0.15), 1 - seg(t, n.t + n.d + 0.15, n.t + n.d + 0.5));
    if (a > 0) caption(g, n.text, { y: H - 78, size: 40, a });
  }
}
