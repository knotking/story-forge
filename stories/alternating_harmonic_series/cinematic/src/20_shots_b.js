// ================= shots 5 to 8: the paper's proof (pairs, the comparison, the Basel problem, the wall) =================
const GAIN = k => 1 / ((2 * k - 1) * (2 * k));                       // what pair k adds: 1/2, 1/12, 1/30, 1/56 ...
// the page from shot 4, at rest against the flag pole
function pageP(g, x, y, rot, s = 1, tint) {
  const c = (col, am = 1) => tint ? mixv(col, tint[0], tint[1] * am) : col;
  g.save(); g.translate(x, y); g.rotate(rot); g.scale(s, s);
  cels(g, rough(rectP(-92, -118, 92, 118), 1.4, 6, 12), { base: c('#fbf4e2'), sh: c('#dccfae'), sw: 8, L: LIGHT, line: P.ink, lw: 2.6, seed: 6 });
  for (let i = 0; i < 4; i++) seam(g, [[-64, -84 + i * 18], [64 - 30 * (i === 3), -84 + i * 18]], i ? 2.4 : 4.5, css(c('#6a5440')), i, 0.8);
  ink(g, [[-66, 40], [58, 40]], 3, { col: css(c('#6a5440')), t0: 0.05, t1: 0.05, min: 0.6 }); let zx = -66; [1, -0.5, 0.333, -0.25, 0.2, -0.167].forEach(d => { const nx = zx + d * 124; hopArc(g, zx, nx, 40, Math.abs(d) * 30, 1, d > 0 ? WARM : COOL, { w: 2.4, down: d < 0 }); zx = nx; });
  for (let i = 0; i < 3; i++) seam(g, [[-64, 76 + i * 14], [50 - 24 * (i === 2), 76 + i * 14]], 2.2, css(c('#6a5440')), 9 + i, 0.7);
  g.restore();
}
// a gold bar along the top of the log for each pair's gain, from the total before the pair to the total after it
function gainBar(g, k, a, pulse = 0) {
  if (a <= 0) return; const x0 = ax(An(2 * k - 2)), x1 = ax(An(2 * k)), y = ALT.y - 3;
  g.save(); g.globalAlpha = a; cels(g, rough(rectP(x0 + 1, y - 13 - 3 * pulse, x1 - 1, y + 11 + 3 * pulse), 0.8, k, 8), { base: GOLD, sh: '#e0a84a', sw: 4, L: LIGHT, line: P.ink, lw: 2, seed: k }); g.restore();
  if (pulse > 0) glowDot(g, (x0 + x1) / 2, y, 60 + (x1 - x0) * 0.5, GOLD, 0.35 * pulse);
}

// ---------- 5. Step one: the hops two at a time. Each pair leaves her a little ahead: 1/2, then 1/12, then 1/30. ----------
const PAIRHOPS = (() => {
  const t2 = said('e2', 0.02), t3 = said('e3', 0.02), t5 = said('e3', 0.4), t7 = said('e3', 0.82), ts = [t2, said('e2', 0.34), t3, t3 + 0.65, t5, t5 + 0.6];
  for (let n = 7; n <= 12; n++) ts.push(t7 + (n - 7) * 0.42);
  const hops = [mkHop(CUE.pairs + 0.25, ax(An(22)), ax(0), 0.3, 200)];
  ts.forEach((tm, i) => hops.push(mkHop(tm, ax(An(i)), ax(An(i + 1)), 0.42, 250)));
  return hops;
})();
const PAIRTOK = ['(', '1', '−', F(1, 2), ')', '+', '(', F(1, 3), '−', F(1, 4), ')', '+', '(', F(1, 5), '−', F(1, 6), ')', '+', '⋯'];
shot('pairs', CUE.pairs, CUE.bound, ALTSCENE, (g, local, t, S) => {
  const tt = on2(t), hp = hopSeq(tt, PAIRHOPS, { flip0: false });
  drawLine(g, S, 960, 540, 1);
  altTicks(g);
  const landed = k => PAIRHOPS[2 * k].t + PAIRHOPS[2 * k].du + 0.1, up = seg(tt, T0('e4'), T0('e4') + 0.5);
  for (let n = 1; n <= 12; n++) { const h = PAIRHOPS[n]; altArc(g, n, seg(tt, h.t, h.t + h.du), 0.55 * (1 - 0.6 * seg(tt, landed(Math.ceil(n / 2)) + 0.6, landed(Math.ceil(n / 2)) + 1.4)), false); }
  for (let k = 1; k <= 6; k++) gainBar(g, k, seg(tt, landed(k), landed(k) + 0.3), up * Math.max(0, Math.sin((tt - T0('e4')) * 3 - k * 0.5)));
  lnFlag(g, 1, t); pageP(g, ax(1) + 200, ALT.y - 78, -0.12, 1);
  hobWatching(g, t, 'day', { look: [0.7, hp.air ? -0.8 : -0.3] });
  if (hp.i >= 0 && !hp.air) ripple(g, hp.x, ALT.y + ALT.th + 30, t, PAIRHOPS[hp.i].t + PAIRHOPS[hp.i].du, TOD.day.glint, 2);
  const rest = hp.i === 0 && !hp.air && tt > PAIRHOPS[0].t + PAIRHOPS[0].du + 0.4 || (hp.i > 0 && hp.i % 2 === 0 && !hp.air && tt > PAIRHOPS[hp.i].t + PAIRHOPS[hp.i].du + 0.25);
  frog(g, hp.x, ALT.y + 6 + hp.y, 1.15, { who: 'zig', flip: hp.flip && !rest, sq: hp.sq, ext: hp.ext, lean: hp.lean, look: [0.7, hp.air ? -0.3 : 0.1], blink: blinkAt(tt, 2) && !hp.air, smile: 0.5 + 0.3 * up });
  g.restore();
  g.save(); layer(g, 960, 540, 1, 1.25); reeds(g, t, -140, 110, 1060, 9, 25, 'day', { h: 520 }); g.restore();
  // the sum, bracketed in pairs; under each bracket, what the pair comes to
  const t0 = said('e1', 0.45), grp = i => i <= 5 ? 0 : i <= 11 ? 1 : i <= 17 ? 2 : 3, on = i => t0 + grp(i) * 0.4;
  const pos = sumRow(g, PAIRTOK, 112, 66, { cols: i => [2, 3, 8, 9, 14, 15].includes(i) ? COOL : [0, 4, 6, 10, 12, 16, 5, 11, 17, 18].includes(i) ? INKC : WARM, as: i => seg(t, on(i), on(i) + 0.3), bandA: seg(t, t0, t0 + 0.4) });
  if (pos.length && tt > landed(1)) {
    const mid = k => (pos[(k - 1) * 6].x + pos[(k - 1) * 6 + 4].x) / 2, a1 = seg(tt, landed(1), landed(1) + 0.3);
    band(g, pos[0].x - 110, 196, pos[18].x + 70, 318, '#fff6e2', 0.62 * a1, 5);
    mathRow(g, ['='], pos[0].x - 50, 256, 66, { col: INKC, edge: '#fff6e2', a: a1 });
    [F(1, 2), F(1, 12), F(1, 30)].forEach((tk, i) => { const a = seg(tt, landed(i + 1), landed(i + 1) + 0.3); mathRow(g, [tk], mid(i + 1), 256, 66, { col: '#a8701c', edge: '#fff6e2', a, scale: () => pop(seg(tt, landed(i + 1), landed(i + 1) + 0.5)) }); if (i < 2) mathRow(g, ['+'], pos[5 + i * 6].x, 256, 66, { col: INKC, edge: '#fff6e2', a: seg(tt, landed(i + 2), landed(i + 2) + 0.3) }); });
    const a4 = seg(tt, landed(4), landed(4) + 0.3); mathRow(g, ['+'], pos[17].x, 256, 66, { col: INKC, edge: '#fff6e2', a: a4 }); mathRow(g, ['⋯'], pos[18].x, 256, 66, { col: INKC, edge: '#fff6e2', a: a4 });
  }
  note(g, 'pair by pair, the total only goes up', 960, 800, 50, seg(t, said('e4', 0.3), said('e4', 0.3) + 0.5), { col: GOLD });
}, { in: { type: 'dissolve', dur: 0.8 } });

// ---------- the pond seen from above: still water that carries lily pads with numbers on them ----------
function topWater(tod, seed) {
  return once('top' + tod + seed, () => { const Tm = TOD[tod], r = RNG(seed);
    return makePlate(-160, -120, 2240, 1320, 1.15, g => {
      paintRegion(g, rectP(-160, -120, 2080, 1200), stopsAt(Tm.water, 780), r, { size: 64, dens: 1.5, a: 0.4, stretch: 5, ang: 0.12, angVar: 0.2, cols: [stopsAt(Tm.water, 640), stopsAt(Tm.water, 800), stopsAt(Tm.water, 960)], var: 8 });
      for (let i = 0; i < 150; i++) bristle(g, -160 + r() * 2240, -120 + r() * 1320, 80 + r() * 260, 4 + r() * 6, 0.12 + (r() - 0.5) * 0.2, Tm.glint, 0.1 + 0.12 * r(), r, 4);
      for (let i = 0; i < 16; i++) { const e = Math.floor(r() * 4), x = e === 0 ? -140 + r() * 180 : e === 1 ? 1890 + r() * 180 : -160 + r() * 2240, y = e === 2 ? -110 + r() * 90 : e === 3 ? 1120 + r() * 70 : -120 + r() * 1320, R = 40 + r() * 60;
        const pp = padPts(x, y, R, r() * TAU, 0.9, i); fillPts(g, offsetPts(pp, 5, 8), css(stopsAt(Tm.water, 1080), 0.45)); cels(g, pp, { base: jit(Tm.pad[0], r, 16), sh: Tm.pad[1], sw: R * 0.12, rim: Tm.pad[2], rw: 2.5, rimA: 0.7, L: LIGHT, line: Tm.ink, lw: 2, la: 0.8, seed: i }); }
      for (let i = 0; i < 5; i++) { const x = r() * 1920, y = r() * 1080; for (const k of [1, 0.6]) inkLoop(g, ring(x, y, 70 * k + r() * 30, 60 * k + r() * 20, 30), 2, { col: css(Tm.glint), a: 0.18, seed: i }); }
      paperOver(g, 2240, 1320, 0.28);
    }); });
}
// a pad with lettering on it; bob makes it ride the water
function numPad(g, t, x, y, R, tk, tod, o = {}) {
  const a = o.a ?? 1; if (a <= 0) return; const i = o.seed ?? ((x + y) | 0), bx = x + 4 * n1(t * 0.3 + i, 3), by = y + 5 * n1(t * 0.35 + i, 4), k = o.k ?? 1;
  bigPad(g, bx, by, R * k, 0.5 + (i % 7) + 0.05 * n1(t * 0.2 + i, 5), tod, { a, seed: i, base: o.base, sh: o.sh });
  if (tk) mathRow(g, Array.isArray(tk) ? tk : [tk], bx, by + 2, (o.size ?? R * 0.62) * k, { col: o.col || CREAM, edge: o.edge || '#10281a', edgeA: 0.75, a });
  return [bx, by];
}
function sitter(g, t, who, x, y, tod, o = {}) { const tt = on2(t), bob = 3 * Math.sin(t * 1.2 + x); bigPad(g, x - 8, y + 8 + bob, 150, 0.4, tod, { sq: 0.42, seed: x | 0 }); frog(g, x, y + bob, 1.2, Object.assign({ who, look: [0.8, -0.2], blink: blinkAt(tt, x | 0), tint: TOD[tod].tint, smile: 0.5 }, o)); }

// ---------- 6. Step two: each gain is smaller than one over an odd number squared. Three pairs of pads, side by side. ----------
shot('bound', CUE.bound, CUE.basel, () => ({ w: topWater('day', 500) }), (g, local, t, S) => {
  const tt = on2(t), u = seg(t, CUE.bound, CUE.basel);
  g.save(); cam(g, 960 + 16 * u, 540, 1.03); plateDraw(g, S.w);
  const rows = [[F(1, 2), F(1, '1²'), '1', 0.0], [F(1, 12), F(1, '3²'), F(1, 9), 0.33], [F(1, 30), F(1, '5²'), F(1, 25), 0.67]], ys = [318, 540, 762];
  const hd = seg(t, T0('f1') + 0.2, T0('f1') + 0.7), hd2 = seg(t, said('f1', 0.5), said('f1', 0.5) + 0.5);
  rows.forEach(([gn, sq, val, f], i) => {
    const aL = seg(tt, T0('f1') + 0.3 + i * 0.25, T0('f1') + 0.7 + i * 0.25), aR = seg(tt, said('f1', 0.55) + i * 0.3, said('f1', 0.55) + i * 0.3 + 0.4), cmp = seg(tt, said('f2', f + 0.12), said('f2', f + 0.12) + 0.35);
    numPad(g, t, 640, ys[i], 96 - i * 5, gn, 'day', { a: aL, seed: 11 + i, base: '#d9b23a', sh: '#a8801c', col: INKC, edge: '#fff2c4', k: 1 + 0.12 * Math.sin(cmp * Math.PI) });
    numPad(g, t, 1220, ys[i], 112 - i * 5, sq, 'day', { a: aR, seed: 21 + i, k: 1 + 0.12 * Math.sin(cmp * Math.PI) });
    mathRow(g, ['<'], 930, ys[i], 110, { col: CREAM, edge: '#10283a', edgeA: 0.8, a: cmp, scale: () => pop(cmp) });
    mathRow(g, ['=', val], 1440, ys[i], 62, { col: CREAM, edge: '#10283a', edgeA: 0.8, a: aR, align: 'left' });
  });
  const dots = seg(tt, T1('f2') - 0.4, T1('f2'));
  txt(g, '⋮', 640, 884, 60, CREAM, dots * 0.9, { edge: '#10283a' }); txt(g, '⋮', 1220, 884, 60, CREAM, dots * 0.9, { edge: '#10283a' });
  sitter(g, t, 'zig', 250, 640, 'day', { look: [0.9, -0.1 + 0.5 * Math.sin(t * 0.5)] });
  g.restore();
  note(g, 'each pair’s gain', 640, 150, 46, hd, { col: INKC, edge: '#fff6e2' });
  note(g, '1 over an odd number, squared', 1290, 150, 46, hd2, { col: INKC, edge: '#fff6e2' });
}, { in: { type: 'dip', dur: 0.9, color: '#dcebe4' } });

// ---------- 7. The Basel problem. One over every square adds up to pi squared over six; take out the even ones and pi squared over eight is left. ----------
shot('basel', CUE.basel, CUE.wall, () => ({ w: topWater('day', 600) }), (g, local, t, S) => {
  const tt = on2(t), u = seg(t, CUE.basel, CUE.wall);
  g.save(); cam(g, 960 - 14 * u, 540 + 6 * u, 1.03); plateDraw(g, S.w);
  const den = [1, 4, 9, 16, 25, 36, 49], tOut = said('g2', 0.08), tJoin = said('g2', 0.5);
  den.forEach((d, i) => {
    const even = i % 2 === 1, a0 = seg(tt, T0('g1') - 0.2 + i * 0.3, T0('g1') + 0.2 + i * 0.3), x0 = 230 + i * 222, sink = even ? seg(tt, tOut + (i - 1) * 0.12, tOut + (i - 1) * 0.12 + 0.9) : 0;
    const x1 = 400 + (i / 2) * 330, x = even ? x0 : lerp(x0, x1, E.io2(seg(tt, tJoin, tJoin + 1.2))), gold = even ? 0 : seg(tt, tJoin + 0.6, tJoin + 1.4);
    if (even && sink > 0) ripple(g, x0, 350, t, tOut + (i - 1) * 0.12 + 0.3, TOD.day.glint, 3);
    numPad(g, t, x, 350 + (even ? 26 * sink : 0), 96, d === 1 ? '1' : F(1, d), 'day', { a: a0 * (1 - sink), seed: 31 + i, k: 1 - 0.3 * sink, base: gold > 0 ? mixv(TOD.day.pad[0], '#d9b23a', gold) : even ? '#4f9a84' : null, sh: gold > 0 ? mixv(TOD.day.pad[1], '#a8801c', gold) : null });
  });
  const ad = seg(tt, T0('g1') + 2.0, T0('g1') + 2.4), gone = seg(tt, tJoin, tJoin + 0.6);
  txt(g, '⋯', lerp(1790, 1740, gone), 350, 80, CREAM, ad, { edge: '#10283a' });
  g.restore();
  note(g, 'one over every square', 960, 150, 50, seg(t, said('g1', 0.24), said('g1', 0.24) + 0.5) * (1 - seg(t, tOut - 0.4, tOut)), { col: INKC, edge: '#fff6e2' });
  note(g, 'only the odd squares are left', 960, 150, 50, seg(t, tJoin + 0.4, tJoin + 0.9), { col: INKC, edge: '#fff6e2' });
  // the totals
  const s6 = seg(t, said('g1', 0.6), said('g1', 0.6) + 0.4), bas = seg(t, said('g1', 0.84), said('g1', 0.84) + 0.4), q = seg(t, said('g2', 0.3), said('g2', 0.3) + 0.4), e8 = seg(t, said('g2', 0.82), said('g2', 0.82) + 0.4);
  const toks = [F('π²', 6), '−', F('π²', 24), '=', F('π²', 8)];
  const ps = sumRow(g, toks, 660, 110, { dark: true, bandA: s6, as: i => i === 0 ? s6 : i < 3 ? q : e8, scale: i => pop(i === 0 ? s6 : i < 3 ? q : e8), cols: i => i === 4 ? GOLD : i === 2 ? '#bfe2f6' : CREAM });
  if (ps.length) { note(g, 'the Basel problem', ps[0].x + 330, 660, 46, bas * (1 - q), {}); note(g, 'all the squares', ps[0].x - 30, 516, 42, q, {}); note(g, 'the even ones: a quarter of it', ps[2].x, 826, 42, q, { col: '#bfe2f6' }); note(g, 'the odd ones', ps[4].x + 30, 516, 42, e8, { col: GOLD }); }
}, { in: { type: 'dissolve', dur: 1.0 } });

// ---------- 8. The wall. The total climbs pair by pair and can never pass pi squared over eight: so it settles. ----------
function wallP(g, x, y, k = 1, sign = 1) {
  if (k <= 0) return; const r = RNG(77), hgt = 226 * E.out3(k); g.save(); g.beginPath(); g.rect(x - 200, y - hgt - 140, 400, hgt + 144); g.clip();
  let yy = y + 2 - (330 - hgt) * 0; const courses = 4;
  for (let c = 0; c < courses; c++) { const h = 50 + r() * 12, off = (c % 2) * 36 - 18; let xx = x - 78 + off * 0.4; const yb = y + 4 - c * 54 + (226 - hgt);
    while (xx < x + 70) { const w = 52 + r() * 46, col = jit('#9aa39a', r, 22); cels(g, rough(catmull([[xx + 6, yb - h], [xx + w - 6, yb - h + 2], [xx + w, yb - 8], [xx + w - 8, yb], [xx + 8, yb], [xx, yb - 10]], true, 4), 1.4, c * 9 + (xx | 0), 8), { base: col, sh: '#5f6a6a', sw: 9, L: LIGHT, line: P.ink, lw: 2.6, seed: c + (xx | 0) }); if (r() < 0.5) dab(g, xx + w / 2, yb - h + 4, w * 0.7, 10, 0, jit('#6fa050', r, 16), 0.85, r); xx += w - 4; } }
  g.restore();
  if (k > 0.8 && sign > 0) { const a = seg(k, 0.8, 1) * sign, py = y - hgt - 66; g.save(); g.globalAlpha = a; slab(g, x - 74, py - 56, x + 74, py + 56, '#fbf4e2', '#dccfae', { sw: 6, seed: 9 }); ink(g, [[x, py + 56], [x, py + 74]], 6, { col: '#4a3424' }); g.restore(); mathRow(g, [F('π²', 8)], x, py, 62, { col: INKC, edge: '#fbf4e2', edgeA: 0.5, a }); }
}
const WALLHOPS = (() => { const hops = [], t0 = said('h1', 0.3); for (let k = 2; k <= 40; k++) hops.push(mkHop(t0 + (k - 2) * 0.42, ax(An(2 * k - 2)), ax(An(2 * k)), 0.9, 60)); return hops; })();
shot('wall', CUE.wall, CUE.more, ALTSCENE, (g, local, t, S) => {
  const tt = on2(t), u = E.io2(seg(t, CUE.wall, CUE.more)), hp = hopSeq(tt, WALLHOPS), cx = lerp(1180, 1140, u), z = lerp(1.0, 1.06, u);
  drawLine(g, S, cx, 530, z);
  altTicks(g);
  gainBar(g, 1, 1); WALLHOPS.forEach((h, i) => gainBar(g, i + 2, seg(tt, h.t + h.du, h.t + h.du + 0.25)));
  const wk = seg(tt, T0('h1') - 0.4, T0('h1') + 0.6), set = seg(tt, said('h2', 0.62), said('h2', 0.62) + 0.6);
  lnFlag(g, set, t); wallP(g, ax(WALL), ALT.y + 4, wk);
  // the gap that is always left before the wall
  const gp = seg(tt, said('h1', 0.7), said('h1', 0.7) + 0.5) * (1 - 0.5 * set);
  if (gp > 0) { const xa_ = hp.x + 110, xb_ = ax(WALL) - 100, yy = ALT.y - 60; ink(g, [[xa_, yy], [(xa_ + xb_) / 2, yy - 4], [xb_, yy]], 5, { col: css(CREAM), a: 0.9 * gp, t0: 0.05, t1: 0.05, min: 0.6 }); for (const [xe, d] of [[xa_, 1], [xb_, -1]]) fillPts(g, [[xe, yy], [xe + d * 22, yy - 12], [xe + d * 22, yy + 12]], css(CREAM, 0.9 * gp)); note(g, 'never reached', (xa_ + xb_) / 2, yy - 24, 38, gp, {}); }
  frog(g, hp.x, ALT.y + 6 + hp.y, 1.15, { who: 'zig', sq: hp.sq, ext: hp.ext * 0.4, lean: hp.lean * 0.4, look: [0.9, -0.2], blink: blinkAt(tt, 2) && !hp.air, smile: 0.5 + 0.4 * set });
  g.restore();
  g.save(); layer(g, cx, 530, z, 1.25); reeds(g, t, 2060, 2330, 1060, 9, 35, 'day', { h: 520 }); g.restore();
  const toks = [F(1, 2), '+', F(1, 12), '+', F(1, 30), '+', '⋯', '<', '1', '+', F(1, 9), '+', F(1, 25), '+', '⋯', '=', F('π²', 8)];
  sumRow(g, toks, 112, 66, { x: 900, cols: i => i < 7 ? '#a8701c' : i === 7 ? '#b3301c' : INKC, as: i => seg(t, CUE.wall + 0.3 + (i > 6 ? 0.5 : 0) + (i > 14 ? 0.5 : 0), CUE.wall + 0.8 + (i > 6 ? 0.5 : 0) + (i > 14 ? 0.5 : 0)) });
  note(g, 'always up  +  never past the wall  =  it settles', 800, 262, 46, seg(t, said('h2', 0.5), said('h2', 0.5) + 0.6), { col: INKC, edge: '#fff6e2' });
}, { in: { type: 'dissolve', dur: 1.0 } });
