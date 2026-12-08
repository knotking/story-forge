// ================= The Frog That Settles: shots 1 to 4 (the pond at dawn, the harmonic series, the alternating series, the paper) =================
const ONCE = {}; const once = (key, fn) => ONCE[key] || (ONCE[key] = fn());
// a number-line scene: a stretch of pond with the log across it. Value v sits at world x = X0 + v * U; the log's top is at y.
function lineScene(tod, seed, o) {
  return once(tod + seed, () => ({
    far: farPlate(tod, o.xa - 300, o.xb - o.xa + 600, seed, Object.assign({ S: o.S }, o.far)),
    water: waterPlate(tod, o.xa - 200, o.xb - o.xa + 400, seed + 1, { S: o.S, keep: (x, y, R) => y > o.y - 60 && y < o.y + o.th + 70 + R * 0.4 }),
    log: logPlate(tod, o.X0 + o.v0 * o.U, o.X0 + o.v1 * o.U, o.y, o.th, seed + 2, o.S ?? 1),
  }));
}
// draws the far layer, then leaves the canvas in the world's own transform with the water and the log painted (the caller restores)
function drawLine(g, S, cx, cy, z) { g.save(); layer(g, cx, cy, z, 0.45); plateDraw(g, S.far); g.restore(); g.save(); layer(g, cx, cy, z, 1); plateDraw(g, S.water); plateDraw(g, S.log); }
// a sum across the top of the frame, on a soft band so it reads on any sky. dark: cream letters for dusk and night.
function sumRow(g, toks, y, size, o = {}) {
  g.save(); const lay = mathLayout(g, toks, size); g.restore();
  const a = o.a ?? 1, cxm = o.x ?? W / 2; if (a <= 0) return [];
  if (o.band !== false) band(g, cxm - lay.w / 2 - 50, y - size * 0.95, cxm + lay.w / 2 + 50, y + size * 0.98, o.dark ? '#0e1430' : '#fff6e2', (o.dark ? 0.5 : 0.62) * a * (o.bandA ?? 1), o.seed ?? 3);
  return mathRow(g, toks, cxm, y, size, Object.assign({ col: o.dark ? CREAM : INKC, edge: o.dark ? '#0b1026' : '#fff6e2', edgeA: o.dark ? 0.7 : 0.85 }, o, { a }));
}
const pop = k => 1 + 0.35 * Math.sin(clamp(k) * Math.PI) * (1 - clamp(k));     // a term pops as it arrives
const note = (g, s, x, y, size, a, o = {}) => caption(g, s, Object.assign({ x, y, size, a, italic: true }, o));

function overlay(g, t) {
  // the opening title
  const o = Math.min(seg(t, 0.3, 1.1), 1 - seg(t, CUE['pond-a2'] - 0.8, CUE['pond-a2'] - 0.1));
  if (o > 0) { caption(g, 'The Frog That Settles', { y: 200, size: 104, weight: 600, a: o }); caption(g, 'How an endless sum lands on one number', { y: 274, size: 42, italic: true, a: o * 0.95 }); }
  // the paper's name, when it is first mentioned
  const c0 = T0('d2') + 0.3, a = Math.min(seg(t, c0, c0 + 0.6), 1 - seg(t, CUE.pairs - 0.9, CUE.pairs - 0.3));
  if (a > 0) { band(g, 60, 52, 1500, 196, '#fff6e2', 0.6 * a, 8); txt(g, 'Ravi Kashyap, “A Lone Ranger, Two Smoking Barrels and the Dirty Dozen”', 96, 102, 40, INKC, a, { align: 'left' }); txt(g, 'Mathematics Teaching Research Journal, Vol 18 no 4, 2026', 98, 154, 29, '#4a3424', a, { align: 'left', italic: true, weight: 500 }); }
  // the end title
  const e = seg(t, T1('m1') + 0.8, T1('m1') + 2.0);
  if (e > 0) { caption(g, 'The Frog That Settles', { y: 200, size: 92, weight: 600, a: e }); caption(g, 'after “A Lone Ranger, Two Smoking Barrels and the Dirty Dozen” by Ravi Kashyap', { y: 266, size: 36, italic: true, a: e * 0.95, maxW: 1700 }); caption(g, 'Mathematics Teaching Research Journal, Vol 18 no 4, 2026', { y: 312, size: 30, italic: true, a: e * 0.9 }); }
}

// ---------- the harmonic world: the long log. One unit is 560 pixels; 0 sits at x = 260. ----------
const HAR = { U: 560, X0: 260, y: 610, th: 100, xa: -100, xb: 4100, v0: -0.3, v1: 6.6 };
const hx_ = v => HAR.X0 + v * HAR.U;
const Hn = n => { let s = 0; for (let k = 1; k <= n; k++) s += 1 / k; return s; };
const HARTOK = ['1', '+', F(1, 2), '+', F(1, 3), '+', F(1, 4), '+', F(1, 5), '+', F(1, 6), '+', '⋯'];
function harTicks(g, a = 1) { for (let v = 0; v <= 6; v++) tick(g, hx_(v), HAR.y, HAR.th, String(v), a); }

// ---------- 1. The pond at dawn. The camera tilts down from the sky to the log; the sum is written in the air, term by term. ----------
shot('pond', CUE.pond, CUE.harmonic, () => lineScene('dawn', 100, Object.assign({ far: { sun: [1500, 330] } }, HAR)), (g, local, t, S) => {
  const tt = on2(t), u = E.io2(seg(t, 0.2, T0('a2') - 0.2)), cy = lerp(330, 540, u), push = seg(t, T0('a2'), CUE.harmonic);
  drawLine(g, S, 960 + 30 * push, cy, 1 + 0.03 * push);
  harTicks(g);
  reeds(g, t, -60, 180, 760, 9, 5, 'dawn', { h: 420 });
  // Zig on a lily pad in front, Hob on the log at nought
  const bob = 3 * Math.sin(t * 1.3);
  bigPad(g, 720, 800 + bob, 150, 2.6, 'dawn', { sq: 0.3, seed: 4 });
  const look = tt > T0('a2') ? [0.2, -0.9] : [0.6, 0];
  frog(g, 700, 792 + bob, 1.2, { who: 'zig', look, blink: blinkAt(tt, 2), tint: TOD.dawn.tint, smile: 0.5 });
  const croak = Math.max(0, Math.sin((tt - T0('a3')) * 5)) * seg(tt, said('a3', 0.55), said('a3', 0.6)) * (1 - seg(tt, T1('a3'), T1('a3') + 0.4));
  frog(g, hx_(0), HAR.y + 6, 1.15, { who: 'hob', look: tt > T0('a2') ? [0.5, -0.8] : [0.8, 0.1], blink: blinkAt(tt, 1), tint: TOD.dawn.tint, puff: croak, smile: 0.5 });
  g.restore();
  motes(g, t, 22, 6, [900, 200, 900, 500], '#fff2d4', 0.35);
  dragonfly(g, t, 6.5, 11.5, 470, 3);
  // the sum, a term on each word
  const fr = [0.02, 0.27, 0.27, 0.47, 0.47, 0.66, 0.66, 0.86, 0.86], on = i => i < 9 ? said('a2', fr[i]) : 1e9, hold = seg(t, CUE.harmonic - 0.1, CUE.harmonic + 0.5);
  const toks = ['1', '+', F(1, 2), '+', F(1, 3), '+', F(1, 4), '+', '⋯'];
  if (t > on(0) - 0.1) sumRow(g, toks, 190, 96, { as: i => seg(t, on(i), on(i) + 0.25), scale: i => pop(seg(t, on(i), on(i) + 0.45)), bandA: seg(t, on(0), on(0) + 0.5) });
  const sa = seg(t, T0('a3') + 0.3, T0('a3') + 0.9), sb = seg(t, said('a3', 0.6), said('a3', 0.6) + 0.6);
  note(g, 'a series: a sum that goes on for ever', W / 2, 322, 44, sa * (1 - sb), { col: INKC, edge: '#fff6e2' });
  note(g, 'the harmonic series', W / 2, 322, 50, sb, { col: INKC, edge: '#fff6e2' });
});

// ---------- 2. The harmonic series. Hob hops 1, then 1/2, then 1/3 ... each hop shorter, yet he passes every mark. The camera follows. ----------
const HARHOPS = (() => {
  const ts = [said('b1', 0.3), said('b1', 0.66), T1('b1') + 0.25, said('b3', 0.2)], st = said('b3', 0.4), hops = [];
  for (let n = 5; n <= 11; n++) ts.push(st + (n - 5) * 0.36);
  for (let n = 12; n <= 44; n++) ts.push(ts[ts.length - 1] + 0.34);
  ts.forEach((tm, i) => hops.push(mkHop(tm, hx_(Hn(i)), hx_(Hn(i + 1)), 0.42, 240)));
  return hops;
})();
shot('harmonic', CUE.harmonic, CUE.alternating, () => lineScene('day', 200, HAR), (g, local, t, S) => {
  const tt = on2(t), hp = hopSeq(tt, HARHOPS);
  // the camera eases along after each landing
  const tgt = q => { let x = 960; for (const h of HARHOPS) if (q >= h.t + h.du) x = Math.max(x, h.x1 + 260); return x; };
  let cx = 0; for (let k = 0; k < 16; k++) cx += tgt(t - 0.3 - k * 0.1) / 16; const z = 1.0;
  drawLine(g, S, cx, 540, z);
  harTicks(g);
  // marks that have been passed light up
  for (const v of [1, 2, 3, 4]) { const hi = HARHOPS.find(h => h.x1 >= hx_(v)); if (!hi) continue; const k = seg(tt, hi.t + hi.du, hi.t + hi.du + 0.5); if (k > 0) { glowDot(g, hx_(v), HAR.y + HAR.th * 0.6, 90, GOLD, 0.6 * (1 - 0.6 * seg(tt, hi.t + hi.du + 0.5, hi.t + hi.du + 2.5))); tick(g, hx_(v), HAR.y, HAR.th, String(v), 1, { size: HAR.th * 0.5 * (1 + 0.5 * Math.sin(k * Math.PI)) }); } }
  // the hops' traces, the first six named
  HARHOPS.forEach((h, i) => { const pr = seg(tt, h.t, h.t + h.du); if (pr <= 0) return; const ap = hopArc(g, h.x0, h.x1, HAR.y + 2, h.h, pr, WARM, { w: i < 6 ? 6 : 4 });
    if (i < 6 && pr >= 1) { const a = seg(tt, h.t + h.du, h.t + h.du + 0.3); mathRow(g, [i ? F(1, i + 1) : '1'], ap[0], ap[1] - (i ? 44 : 40), i ? 40 : 52, { col: INKC, edge: '#fff6e2', edgeA: 0.9, a }); } });
  const fy = HAR.y + 6 + hp.y, ask = seg(tt, T0('b2'), T0('b2') + 0.3) * (1 - seg(tt, T0('b3') - 0.2, T0('b3')));
  if (hp.i >= 0 && !hp.air) ripple(g, hp.x, HAR.y + HAR.th + 26, t, HARHOPS[hp.i].t + HARHOPS[hp.i].du, TOD.day.glint, 2);
  frog(g, hp.x, fy, 1.12, { who: 'hob', sq: hp.sq, ext: hp.ext, lean: hp.lean, look: ask > 0.5 ? [-0.9, 0.2] : [0.8, hp.air ? -0.3 : 0.1], blink: blinkAt(tt, 1) && !hp.air, mouth: hp.air && hp.i < 4 ? 0.5 : 0, smile: 0.5 });
  g.restore();
  g.save(); layer(g, cx, 540, z, 1.25); reeds(g, t, -300, 80, 1040, 10, 15, 'day', { h: 460 }); reeds(g, t, 1900, 2150, 1060, 7, 16, 'day', { h: 360 }); reeds(g, t, 3900, 4200, 1050, 9, 17, 'day', { h: 420 }); g.restore();
  dragonfly(g, t, CUE.harmonic + 3, CUE.harmonic + 8, 430, 7);
  // the sum across the top: each term arrives with its hop
  const hopOf = i => Math.floor((i + 1) / 2), on = i => i < 12 ? HARHOPS[hopOf(i)].t + (i % 2 ? 0 : 0.1) : HARHOPS[6].t;
  sumRow(g, HARTOK, 150, 84, { as: i => seg(t, on(i), on(i) + 0.25), scale: i => pop(seg(t, on(i), on(i) + 0.45)), bandA: seg(t, on(0), on(0) + 0.4) });
  const d = seg(t, said('b4', 0.45), said('b4', 0.45) + 0.5);
  note(g, 'it diverges: the total passes every mark', W / 2, 292, 46, d, { col: INKC, edge: '#fff6e2' });
  note(g, 'first proved by Nicole Oresme, around 1350', W / 2, 348, 32, seg(t, T1('b4') - 0.3, T1('b4') + 0.3), { col: '#4a3424', edge: '#fff6e2' });
}, { in: { type: 'dissolve', dur: 1.2 } });

// ---------- the alternating world: one unit is 1100 pixels, so the whole zig-zag between 0 and 1 fills the frame ----------
const ALT = { U: 1100, X0: 330, y: 566, th: 100, xa: -200, xb: 2200, v0: -0.4, v1: 1.75, S: 1.35 };
const ax = v => ALT.X0 + v * ALT.U, LN2 = Math.LN2, WALL = Math.PI * Math.PI / 8;
const An = n => { let s = 0; for (let k = 1; k <= n; k++) s += (k % 2 ? 1 : -1) / k; return s; };
const ALTTOK = ['1', '−', F(1, 2), '+', F(1, 3), '−', F(1, 4), '+', F(1, 5), '−', F(1, 6), '+', '⋯'];
const altCol = i => (i === 1 || i === 2 || i === 5 || i === 6 || i === 9 || i === 10) ? COOL : (i === 12 ? INKC : WARM);
function altTicks(g, a = 1) { tick(g, ax(0), ALT.y, ALT.th, '0', a); tick(g, ax(0.5), ALT.y, ALT.th, '½', a); tick(g, ax(1), ALT.y, ALT.th, '1', a); }
// the trace of alternating hop n (1-based): forward hops arc above the log in orange, backward hops below it in blue
function altArc(g, n, prog, a = 1, label = true) {
  const x0 = ax(An(n - 1)), x1 = ax(An(n)), w = Math.abs(x1 - x0), fwd = n % 2 === 1;
  const ap = fwd ? hopArc(g, x0, x1, ALT.y + 2, clamp(w * 0.42, 14, 250), prog, WARM, { a: 0.95 * a, w: n < 7 ? 6 : 4 }) : hopArc(g, x0, x1, ALT.y + ALT.th + 10, clamp(w * 0.3, 8, 170), prog, '#c4e6f8', { a: 0.95 * a, w: n < 7 ? 6 : 4, down: true });
  if (label && n <= 4 && prog >= 1 && ap) mathRow(g, n === 1 ? ['+', '1'] : [fwd ? '+' : '−', F(1, n)], ap[0], ap[1] + (n === 1 ? 54 : fwd ? -46 : n === 2 ? 52 : 44), n === 1 ? 52 : n === 4 ? 40 : 46, { col: fwd ? '#a8401c' : CREAM, edge: fwd ? '#fff6e2' : '#10283a', edgeA: 0.9, a });
}
// the flag at the spot the zig-zag closes in on
function lnFlag(g, k, t, o = {}) {
  if (k <= 0) return; const x = ax(LN2), y0 = ALT.y + 4, y1 = ALT.y - 196 * E.out3(k), wv = 5 * Math.sin(t * 2.2);
  ink(g, [[x, y0], [x + 1, (y0 + y1) / 2], [x, y1]], 6, { col: o.dark ? '#d9c9a8' : '#4a3424', t0: 0.02, t1: 0.05, min: 0.7 });
  if (k > 0.6) { const a = seg(k, 0.6, 1); g.save(); g.globalAlpha = a; cels(g, catmull([[x, y1], [x + 70, y1 + 6 + wv * 0.4], [x + 150, y1 + 2 + wv], [x + 136, y1 + 34 + wv * 0.7], [x + 150, y1 + 64 + wv], [x + 70, y1 + 60 + wv * 0.4], [x, y1 + 58]], true, 5), { base: GOLD, sh: '#e0a84a', sw: 7, L: LIGHT, line: P.ink, lw: 2.6, seed: 4 }); g.restore(); txt(g, 'ln 2', x + 66, y1 + 31 + wv * 0.4, 42, INKC, a, { italic: true }); }
  glowDot(g, x, ALT.y + 6, 70, GOLD, 0.5 * k);
}
const ALTSCENE = () => lineScene('day', 300, ALT);
const ALTHOPS = (() => {
  const ts = [said('c2', 0.03), said('c2', 0.29), said('c2', 0.55), said('c2', 0.8)], hops = [];
  for (let n = 5; n <= 12; n++) ts.push(said('c3', 0.42) + (n - 5) * 0.52);
  for (let n = 13; n <= 22; n++) ts.push(Math.max(ts[ts.length - 1] + 0.3, T0('c4') - 0.4 + (n - 13) * 0.3));
  ts.forEach((tm, i) => hops.push(mkHop(tm, ax(An(i)), ax(An(i + 1)), 0.42, 250)));
  return hops;
})();
// Hob watching from a lily pad at the right of the frame
function hobWatching(g, t, tod, o = {}) { const tt = on2(t), bob = 3 * Math.sin(t * 1.2 + 1); bigPad(g, 1790, 792 + bob, 140, 0.4, tod, { sq: 0.3, seed: 8 }); frog(g, 1800, 784 + bob, 1.1, Object.assign({ who: 'hob', flip: true, look: [0.7, -0.4], blink: blinkAt(tt, 4), tint: TOD[tod].tint, smile: 0.5 }, o)); }

// ---------- 3. The alternating series. Zig hops forward 1, back 1/2, forward 1/3 ... and closes in on one spot. ----------
shot('alternating', CUE.alternating, CUE.paper, ALTSCENE, (g, local, t, S) => {
  const tt = on2(t), hp = hopSeq(tt, ALTHOPS), push = E.io2(seg(t, T0('c3'), CUE.paper));
  drawLine(g, S, lerp(960, 1000, push), lerp(540, 548, push), 1 + 0.05 * push);
  altTicks(g);
  const flag = seg(tt, said('c5', 0.3), said('c5', 0.3) + 0.8), dim = 1 - 0.6 * seg(tt, said('c5', 0.1), said('c5', 0.1) + 0.6);
  ALTHOPS.forEach((h, i) => altArc(g, i + 1, seg(tt, h.t, h.t + h.du), dim));
  lnFlag(g, flag, t);
  hobWatching(g, t, 'day', { look: [0.7, hp.air ? -0.8 : -0.3] });
  if (hp.i >= 0 && !hp.air) ripple(g, hp.x, ALT.y + ALT.th + 30, t, ALTHOPS[hp.i].t + ALTHOPS[hp.i].du, TOD.day.glint, 2);
  const settled = seg(tt, T0('c4') + 2.6, T0('c4') + 3.0);
  frog(g, hp.x, ALT.y + 6 + hp.y, 1.15, { who: 'zig', flip: hp.flip && settled < 0.5, sq: hp.sq, ext: hp.ext, lean: hp.lean, look: [0.7, hp.air ? -0.3 : 0.1 - 0.7 * flag], blink: blinkAt(tt, 2) && !hp.air, mouth: hp.air && hp.i < 4 ? 0.5 : 0, smile: 0.5 + 0.3 * settled });
  g.restore();
  g.save(); layer(g, 960, 540, 1 + 0.05 * push, 1.25); reeds(g, t, -140, 110, 1060, 9, 25, 'day', { h: 520 }); g.restore();
  dragonfly(g, t, CUE.alternating + 9, CUE.alternating + 15, 400, 11);
  const hopOf = i => Math.floor((i + 1) / 2), on = i => i < 12 ? ALTHOPS[hopOf(i)].t + (i % 2 ? 0 : 0.1) : ALTHOPS[6].t;
  sumRow(g, ALTTOK, 128, 84, { cols: altCol, as: i => seg(t, on(i), on(i) + 0.25), scale: i => pop(seg(t, on(i), on(i) + 0.45)), bandA: seg(t, on(0), on(0) + 0.4) });
  const n1a = seg(t, T0('c3') + 0.2, T0('c3') + 0.8) * (1 - seg(t, T0('c4') - 0.3, T0('c4')));
  note(g, 'the alternating harmonic series', W / 2, 246, 44, n1a, { col: INKC, edge: '#fff6e2' });
  note(g, 'it converges: the total settles on one number', W / 2, 246, 44, seg(t, said('c4', 0.4), said('c4', 0.4) + 0.5), { col: INKC, edge: '#fff6e2' });
}, { in: { type: 'dip', dur: 1.0, color: '#fff6e2' } });

// ---------- 4. How can we be sure? A page drifts down: the paper. A close shot of Zig at her spot. ----------
shot('paper', CUE.paper, CUE.pairs, ALTSCENE, (g, local, t, S) => {
  const tt = on2(t), u = seg(t, CUE.paper, CUE.pairs), z = lerp(1.42, 1.5, u), cxm = ax(LN2) + 120, cym = 470;
  drawLine(g, S, cxm, cym, z);
  altTicks(g);
  ALTHOPS.forEach((h, i) => altArc(g, i + 1, 1, 0.35, false));
  lnFlag(g, 1, t);
  // the page: flutters down like a leaf and comes to rest against the flag pole
  const tp = T0('d2') - 0.5, k = seg(tt, tp, tp + 2.2), land = [ax(1) + 200, ALT.y - 78], px = lerp(land[0] + 260, land[0], E.out2(k)) + 70 * Math.sin(k * 9) * (1 - k), py = lerp(-140, land[1], E.in2(k) * 0.6 + k * 0.4), rot = 0.5 * Math.sin(k * 9 + 1) * (1 - k) - 0.12;
  if (k > 0) { g.save(); g.translate(px, py); g.rotate(rot); g.scale(1, 0.55 + 0.45 * k);
    cels(g, rough(rectP(-92, -118, 92, 118), 1.4, 6, 12), { base: '#fbf4e2', sh: '#dccfae', sw: 8, L: LIGHT, line: P.ink, lw: 2.6, seed: 6 });
    for (let i = 0; i < 4; i++) seam(g, [[-64, -84 + i * 18], [64 - 30 * (i === 3), -84 + i * 18]], i ? 2.4 : 4.5, '#6a5440', i, 0.8);
    ink(g, [[-66, 40], [58, 40]], 3, { col: '#6a5440', t0: 0.05, t1: 0.05, min: 0.6 }); let zx = -66; [1, -0.5, 0.333, -0.25, 0.2, -0.167].forEach((d, i) => { const nx = zx + d * 124; hopArc(g, zx, nx, 40, Math.abs(d) * 30, 1, d > 0 ? WARM : COOL, { w: 2.4, down: d < 0 }); zx = nx; });
    for (let i = 0; i < 3; i++) seam(g, [[-64, 76 + i * 14], [50 - 24 * (i === 2), 76 + i * 14]], 2.2, '#6a5440', 9 + i, 0.7);
    g.restore(); }
  const ask = seg(tt, T0('d1') + 0.1, T0('d1') + 0.4) * (1 - seg(tt, tp + 0.4, tp + 0.9)), seen = seg(tt, tp + 0.9, tp + 1.3);
  const fx = ax(An(22));
  frog(g, fx, ALT.y + 6, 1.15, { who: 'zig', look: seen > 0.5 ? [0.9, lerp(-0.9, -0.1, k)] : [0.2, -0.5 * ask], blink: blinkAt(tt, 2), smile: 0.2 + 0.6 * seg(tt, tp + 2.2, tp + 2.6), sq: 0.25 * ask * Math.sin(seg(tt, T0('d1') + 0.1, T0('d1') + 0.5) * Math.PI), arm: 0.5 * ask });
  if (ask > 0) txt(g, '?', fx + 14, ALT.y - 190 - 16 * E.out3(ask), 110 * E.out3(ask), '#e2674a', ask, { rot: 0.12, edge: '#fff6e2', edgeA: 0.9 });
  g.restore();
  motes(g, t, 16, 8, [200, 100, 1500, 600], '#fff2d4', 0.3);
});
