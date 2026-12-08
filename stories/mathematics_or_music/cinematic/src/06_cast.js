// ---------- the cast of "Mathematics or Music?": Asha (a girl with chalk), Nilo (a boy with a gourd lute), villagers, a baby, a cockatoo ----------
// All original designs. Every figure is one drawing driven by a pose, so proportions never drift between shots.
// Local units: feet at (0, 0), y up is negative; a child stands about 310 units tall.
const CUE = B.cues;
const LIGHT = { lx: -0.55, ly: -0.83 };
const NAR = i => (B.narration || [])[i] || { t: 0, d: 1 };
const said = (i, f) => NAR(i).t + NAR(i).d * f;                         // the moment a fraction of the way through spoken line i
const lerp3 = (a, b, t) => a.map((v, i) => lerp(v, b[i], t));
const rectP = (x0, y0, x1, y1) => [[x0, y0], [x1, y0], [x1, y1], [x0, y1]];
function ring(cx, cy, rx, ry = rx, n = 22) { const q = []; for (let i = 0; i < n; i++) { const a = i / n * TAU; q.push([cx + Math.cos(a) * rx, cy + Math.sin(a) * ry]); } return q; }
// two-bone reach: angles for upper and lower arm so the hand lands on tg
function ik(sh, tg, l1, l2, bend) {
  const dx = tg[0] - sh[0], dy = tg[1] - sh[1], d = clamp(Math.hypot(dx, dy), Math.abs(l1 - l2) + 1, l1 + l2 - 1), a = Math.atan2(dy, dx);
  const a1 = a + bend * Math.acos(clamp((l1 * l1 + d * d - l2 * l2) / (2 * l1 * d), -1, 1)), el = pol(sh, a1, l1);
  return [a1, Math.atan2(sh[1] + Math.sin(a) * d - el[1], sh[0] + Math.cos(a) * d - el[0])];
}
const blinkAt = (t, seed = 0) => ((t + hash(seed, 5) * 3) % 3.7) < 0.17;
function txt(g, s, x, y, size, col, a = 1, o = {}) {
  if (a <= 0) return; g.save(); g.font = `${o.italic ? 'italic ' : ''}${o.weight || 600} ${size}px ${o.font || 'Georgia, "Times New Roman", serif'}`; g.textAlign = o.align || 'center'; g.textBaseline = 'middle';
  if (o.rot) { g.translate(x, y); g.rotate(o.rot); x = 0; y = 0; }
  g.fillStyle = css(col, a); g.fillText(s, x, y); g.restore();
}
function glowDot(g, x, y, R, col, a) { if (a <= 0 || R <= 0) return; const k = g.createRadialGradient(x, y, 0, x, y, R); k.addColorStop(0, css(col, a)); k.addColorStop(1, css(col, 0)); g.fillStyle = k; g.beginPath(); g.arc(x, y, R, 0, TAU); g.fill(); }

// ---- people. C is the costume: { top, topSh, legs, legsSh, sash, skin, skinSh, hair, hairSh, style, tall 0..1, skirt, cloth, beard }
// styles: 'braid' (Asha), 'tuft' (Nilo), 'bun', 'long', 'wrap' (a head cloth), 'hat' (a straw hat), 'bald', 'crop'
// o: sit (0 stand, 1 sit), seat (0 = cross-legged on the ground, else the seat's height), bob, lean, tilt, look [x, y], blink, brow, worry, smile, mouth,
//    armL/armR [upper, lower] or reachL/reachR (a screen point), bendL/bendR, back (seen from behind), sway (hair), mid() drawn between body and arms
const ASHA = { top: '#3f9c96', topSh: '#2c736f', legs: '#e9dcc0', legsSh: '#c4b594', sash: '#e8b13a', skin: '#c98f62', skinSh: '#a56f48', hair: '#2a1b1e', hairSh: '#170e11', style: 'braid', skirt: 1, cloth: '#e2674a' };
const NILO = { top: '#d9683f', topSh: '#a8472a', legs: '#4d5f86', legsSh: '#354366', sash: '#f3e6c4', skin: '#e9bd94', skinSh: '#c99670', hair: '#5a3420', hairSh: '#3a1f12', style: 'tuft' };
const FOLK = [
  { top: '#8a6fae', topSh: '#63508a', legs: '#5a4a3e', legsSh: '#3e322a', sash: '#e8c56a', skin: '#8d5a3b', skinSh: '#6b4029', hair: '#1c1416', hairSh: '#0e0a0b', style: 'wrap', cloth: '#e8b13a', tall: 1, skirt: 1 },
  { top: '#c9b48a', topSh: '#9c8a64', legs: '#6a5a48', legsSh: '#4a3e30', sash: '#7a4a3a', skin: '#f0c9a4', skinSh: '#d6a47e', hair: '#d8d4cc', hairSh: '#aaa69e', style: 'bald', beard: 1, tall: 1 },
  { top: '#5f8f5a', topSh: '#436a40', legs: '#3f4a5a', legsSh: '#2c3442', sash: '#d9d0b8', skin: '#b97a4e', skinSh: '#935a36', hair: '#2c1c14', hairSh: '#180e0a', style: 'hat', cloth: '#e3c780', tall: 1 },
  { top: '#c95a6a', topSh: '#9a3f4e', legs: '#e6dccb', legsSh: '#bfb49f', sash: '#3f6f8a', skin: '#f6d7b8', skinSh: '#dcb08e', hair: '#a8552a', hairSh: '#7c3a18', style: 'bun', tall: 1, skirt: 1 },
  { top: '#4f7fb0', topSh: '#375e88', legs: '#3a3a44', legsSh: '#26262e', sash: '#e2674a', skin: '#c98f62', skinSh: '#a56f48', hair: '#20181a', hairSh: '#100c0d', style: 'long', tall: 1, skirt: 1 },
  { top: '#e0a84a', topSh: '#b07e2c', legs: '#5a6a4a', legsSh: '#3e4a32', sash: '#7a3a4a', skin: '#8d5a3b', skinSh: '#6b4029', hair: '#1a1214', hairSh: '#0c0809', style: 'crop', tall: 1 },
  { top: '#e9e2d0', topSh: '#bfb8a4', legs: '#7a4a3a', legsSh: '#57342a', sash: '#3f9c96', skin: '#e9bd94', skinSh: '#c99670', hair: '#3a2a22', hairSh: '#221812', style: 'wrap', cloth: '#c95a6a', tall: 1 },
];
const KIDS = [
  { top: '#e8b13a', topSh: '#b98622', legs: '#5a6a8a', legsSh: '#3e4a66', sash: '#c95a6a', skin: '#8d5a3b', skinSh: '#6b4029', hair: '#1a1214', hairSh: '#0c0809', style: 'crop' },
  { top: '#c95a6a', topSh: '#9a3f4e', legs: '#e6dccb', legsSh: '#bfb49f', sash: '#f3e6c4', skin: '#f6d7b8', skinSh: '#dcb08e', hair: '#a8552a', hairSh: '#7c3a18', style: 'bun', skirt: 1 },
  { top: '#6f9fd0', topSh: '#4d78a6', legs: '#6a5a48', legsSh: '#4a3e30', sash: '#e8c56a', skin: '#c98f62', skinSh: '#a56f48', hair: '#20181a', hairSh: '#100c0d', style: 'long', skirt: 1 },
  { top: '#7fae62', topSh: '#5a8444', legs: '#4a4452', legsSh: '#322e3a', sash: '#e2674a', skin: '#e9bd94', skinSh: '#c99670', hair: '#3a2a22', hairSh: '#221812', style: 'hat', cloth: '#e3c780' },
  { top: '#a884c4', topSh: '#7d5f9a', legs: '#e9dcc0', legsSh: '#c4b594', sash: '#3f9c96', skin: '#b97a4e', skinSh: '#935a36', hair: '#2c1c14', hairSh: '#180e0a', style: 'wrap', cloth: '#f0c0a0' },
];
function person(g, x, y, s, C, o = {}) {
  const f = o.flip ? -1 : 1, m = mat(x, y, o.lean ?? 0, s * f, s), T = p => xf(p, m), LW = Math.max(1.1, 2.5 * s), L = o.L || LIGHT, line = o.line || P.ink;
  const part = (pts, base, sh, seed, ex) => cels(g, T(pts), Object.assign({ base, sh, sw: 7 * s, L, line, lw: LW, seed }, ex));
  const tall = C.tall ?? 0, legL = lerp(122, 176, tall), tor = lerp(98, 122, tall), sit = o.sit ?? 0, seat = o.seat ?? 0, bob = o.bob ?? 0, back = !!o.back;
  const hipY = (sit ? (seat ? -(seat + 12) : -30) : -legL) + bob, shY = hipY - tor;
  // legs
  for (const k of [-1, 1]) {
    if (!sit) { const foot = [k * 24 + k * (o.stride ?? 0) * 26, -9]; part(capsule([k * 20, hipY + 6], foot, 38, 28), C.legs, C.legsSh, 20 + k); part(ring(foot[0] + k * 4, -6, 19, 10, 14), '#5a3a2a', '#3a2418', 24 + k, { sw: 3 * s }); }
    else if (seat) { const knee = [k * 38, hipY + 26 - bob], foot = [k * 36, -9]; part(capsule(knee, foot, 34, 26), C.legs, C.legsSh, 20 + k); part(capsule([k * 22, hipY + 4], knee, 40, 36), C.legs, C.legsSh, 22 + k); part(ring(foot[0] + k * 4, -6, 19, 10, 14), '#5a3a2a', '#3a2418', 24 + k, { sw: 3 * s }); }
  }
  if (sit && !seat) { // cross-legged on the ground
    for (const k of [1, -1]) { const knee = [k * 84, -22], foot = [-k * 30, -10]; part(capsule(knee, foot, 32, 26), C.legs, C.legsSh, 20 + k); part(capsule([k * 22, hipY + 4], knee, 42, 34), C.legs, C.legsSh, 22 + k); part(ring(foot[0], foot[1] - 2, 16, 11, 14), C.skin, C.skinSh, 24 + k, { sw: 3 * s }); }
  }
  // tunic
  const hem = C.skirt ? (sit ? 26 : 64) : 14, fl = C.skirt ? (sit ? 10 : 16) : 0;
  part(catmull([[-37, shY], [37, shY], [45, hipY - 34], [44 + fl, hipY + hem], [-44 - fl, hipY + hem], [-45, hipY - 34]], true, 5), C.top, C.topSh, 40, { sw: 10 * s,
    after: gg => { fillPts(gg, T(rectP(-70, hipY - 34, 70, hipY - 18)), css(C.sash)); if (!back) seam(gg, T([[0, shY + 4], [-3, shY + 30]]), 2 * s, css(C.topSh), 41); } });
  if (o.mid) o.mid();
  // arms
  const toLocal = p => [(p[0] - x) / (s * f), (p[1] - y) / s], out = {}, l1 = 50 + 10 * tall, l2 = 46 + 10 * tall;
  for (const side of [-1, 1]) {
    const key = side < 0 ? 'L' : 'R', sh = [side * 39, shY + 14], reach = o['reach' + key];
    const a = reach ? ik(sh, toLocal(reach), l1, l2, side * (o['bend' + key] ?? 1)) : (o['arm' + key] || (side < 0 ? [1.86, 1.72] : [1.28, 1.42]));
    const el = pol(sh, a[0], l1), hd = pol(el, a[1], l2);
    part(capsule(sh, el, 28, 23), C.top, C.topSh, 30 + side); part(capsule(el, hd, 23, 19), C.top, C.topSh, 33 + side);
    part(ring(hd[0], hd[1], 12.5), C.skin, C.skinSh, 36 + side, { sw: 3 * s });
    out[key] = T([hd])[0];
  }
  // head
  part(capsule([0, shY + 6], [0, shY - 14], 24, 22), C.skinSh, C.skinSh, 28, { sw: 0 });
  const mh = mmul(m, mat(0, shY - 4, o.tilt ?? 0)), TH = p => xf(p, mh), hp = (pts, base, sh, seed, ex) => cels(g, TH(pts), Object.assign({ base, sh, sw: 8 * s, L, line, lw: LW, seed }, ex));
  const st = C.style, sway = o.sway ?? 0;
  if (st === 'long') hp(catmull([[-52, -70], [-58, -20], [-50 + sway * 8, 34], [0, 44], [50 + sway * 8, 34], [58, -20], [52, -70]], true, 5), C.hair, C.hairSh, 59, { sw: 6 * s });
  if (st === 'bun') hp(ring(0, -104, 22, 20, 16), C.hair, C.hairSh, 58, { sw: 4 * s });
  if (!back) for (const k of [-1, 1]) hp(ring(k * 46, -42, 8, 12, 12), C.skin, C.skinSh, 62 + k, { sw: 2 * s });
  hp(ring(0, -48, 47, 45, 30), back ? C.hair : C.skin, back ? C.hairSh : C.skinSh, 64, { sw: 9 * s });
  if (st !== 'bald' && !back) hp(rough(catmull(st === 'crop' ? [[-48, -52], [-46, -80], [-24, -97], [6, -99], [34, -91], [48, -56], [40, -74], [14, -84], [-12, -84], [-36, -74]]
    : [[-48, -46], [-47, -80], [-24, -98], [6, -100], [34, -92], [48, -52], [40, -72], [16, -82], [-6, -74], [-28, -80], [-40, -62]], true, 4), 1.1, 7, 6), C.hair, C.hairSh, 66, { sw: 5 * s });
  if (st === 'bald' && !back) for (const k of [-1, 1]) hp(scallop(k * 44, -58, 13, 80 + k, 6, 1.1), C.hair, C.hairSh, 66 + k, { sw: 2 * s });
  if (st === 'tuft') { hp(rib(catmull([[2, -92], [10, -116], [26 + sway * 10, -128]], false, 5), 16, 0.05, 0.9), C.hair, C.hairSh, 67, { sw: 3 * s }); hp(rib(catmull([[-10, -94], [-12, -112], [-2 + sway * 8, -124]], false, 5), 13, 0.05, 0.9), C.hair, C.hairSh, 68, { sw: 3 * s }); }
  if (st === 'braid') {
    const bx = back ? 0 : 40, c = catmull([[bx, back ? -20 : -34], [bx + (back ? 0 : 14) + sway * 6, 20], [bx + (back ? 0 : 10) + sway * 14, 70], [bx + (back ? 0 : 2) + sway * 24, 112]], false, 6);
    hp(rib(c, 22, 0.02, 0.5, u => 1 - 0.35 * u + 0.12 * Math.sin(u * 22)), C.hair, C.hairSh, 69, { sw: 4 * s });
    const e = c[c.length - 4]; hp(ring(e[0], e[1], 9, 7, 10), C.cloth, mixv(C.cloth, '#000000', 0.25), 70, { sw: 2 * s });
  }
  if (st === 'wrap') { hp(rough(catmull([[-50, -50], [-50, -84], [-26, -104], [8, -106], [38, -96], [51, -54], [30, -68], [0, -72], [-30, -66]], true, 4), 1, 9, 6), C.cloth, mixv(C.cloth, '#000000', 0.25), 66, { sw: 6 * s }); hp(ring(44, -70, 13, 10, 12), C.cloth, mixv(C.cloth, '#000000', 0.25), 67, { sw: 3 * s }); }
  if (st === 'hat') hp(rough(catmull([[-84, -70], [-30, -92], [0, -122], [30, -92], [84, -70], [40, -64], [0, -62], [-40, -64]], true, 4), 1, 11, 7), C.cloth, mixv(C.cloth, '#000000', 0.25), 66, { sw: 7 * s, after: gg => { for (let i = -2; i <= 2; i++) seam(gg, TH([[i * 4, -118], [i * 26, -68]]), 1.6 * s, css(mixv(C.cloth, '#000000', 0.3)), 90 + i, 0.6); } });
  if (!back) {
    const lk = o.look || [0, 0], ex = lk[0] * 4.5, ey = lk[1] * 3.5, by = -(o.brow ?? 0) * 6, wr = o.worry ?? 0;
    for (const k of [-1, 1]) {
      const c = TH([[k * 29, -30]])[0]; g.fillStyle = css('#e8806a', 0.32); g.beginPath(); g.ellipse(c[0], c[1], 10 * s, 6 * s, 0, 0, TAU); g.fill();
      if (o.blink) seam(g, TH([[k * 18 - 8 + ex, -46 + ey], [k * 18 + ex, -42 + ey], [k * 18 + 8 + ex, -46 + ey]]), 2.6 * s, line, 70 + k);
      else if (o.happy) seam(g, TH([[k * 18 - 8, -43], [k * 18, -50], [k * 18 + 8, -43]]), 2.8 * s, line, 70 + k);
      else { fillPts(g, TH(ring(k * 18 + ex, -45 + ey, 5.6, 7.6 + (o.brow ?? 0) * 1.2, 14)), '#2a1a14'); fillPts(g, TH(ring(k * 18 + ex - 1.8, -47.5 + ey, 1.8, 2, 8)), '#fff8ec'); }
      seam(g, TH([[k * 18 - 9, -61 + by + k * wr * 5], [k * 18, -64 + by], [k * 18 + 9, -61 + by - k * wr * 5]]), 2.4 * s, css(st === 'bald' ? '#8a8680' : C.hair), 72 + k);
    }
    const sm = o.smile ?? 0.5, op = o.mouth ?? 0;
    if (C.beard) hp(catmull([[-30, -24], [-12, -18], [0, -20], [12, -18], [30, -24], [22, 4], [0, 14], [-22, 4]], true, 5), C.hair, C.hairSh, 76, { sw: 4 * s });
    if (op > 0.05) fillPts(g, TH(ring(0, -20, 7 + 3 * sm, 2 + 7 * op, 12)), '#7a2f2a');
    else seam(g, TH([[-10, -22 - 4 * sm], [0, -19 + 2 * sm], [10, -22 - 4 * sm]]), 2.5 * s, C.beard ? '#6a5a52' : line, 78);
  }
  out.head = TH([[0, -48]])[0]; out.top = TH([[0, -108]])[0]; out.lap = T([[0, hipY - 10]])[0]; out.sh = T([[0, shY]])[0];
  return out;
}

// ---- the gourd lute: a round amber gourd, a long dark neck, two strings and two pegs. Origin at the centre of the gourd, neck along +x.
// lutePt(x, y, s, rot, u) gives the screen point a fraction u of the way along the strings (0 = bridge, 1 = nut).
const LUTE = { body: '#e0a040', bodySh: '#ad7224', neck: '#6b3f26', neckSh: '#44261a', str: '#fbf1d8', peg: '#3a2418', band: '#c9553f' };
const lutePt = (x, y, s, rot, u, dy = 0) => xf([[lerp(-36, 268, u), dy]], mat(x, y, rot, s))[0];
function lute(g, x, y, s, rot, o = {}) {
  const T = p => xf(p, mat(x, y, rot, s)), LW = Math.max(1.1, 2.5 * s), C = LUTE, vib = o.vib ?? 0;
  cels(g, T(rib([[40, 0], [150, 0], [262, 0]], 1, 0, 1, u => lerp(17, 12, u))), { base: C.neck, sh: C.neckSh, sw: 4 * s, L: LIGHT, line: P.ink, lw: LW, seed: 5 });
  cels(g, T(catmull([[258, -10], [300, -13], [308, 0], [300, 13], [258, 10]], true, 5)), { base: C.neck, sh: C.neckSh, sw: 4 * s, L: LIGHT, line: P.ink, lw: LW, seed: 6 });
  for (const [px, k] of [[276, -1], [292, 1]]) cels(g, T(capsule([px, k * 10], [px + 3, k * 30], 8, 11)), { base: C.peg, sh: C.peg, sw: 0, line: P.ink, lw: LW * 0.8, seed: 7 + k });
  cels(g, T(rough(catmull([[58, -14], [30, -44], [-16, -58], [-58, -44], [-74, 0], [-58, 44], [-16, 58], [30, 44], [58, 14]], true, 6), 1, 4, 8)), { base: C.body, sh: C.bodySh, sw: 13 * s, rim: '#f6cf86', rw: 3 * s, L: LIGHT, line: P.ink, lw: LW * 1.1, seed: 8,
    after: gg => { fillPts(gg, T(ring(-4, 0, 13, 13, 16)), css('#3a2014')); fillPts(gg, T(rectP(38, -40, 50, 40)), css(C.band)); seam(gg, T([[-40, -16], [-40, 16]]), 5 * s, css(C.neckSh), 9); } });
  for (const k of [-1, 1]) {
    const pts = []; for (let i = 0; i <= 24; i++) { const u = i / 24; pts.push([lerp(-38, 268, u), k * 3.5 + vib * Math.sin(Math.PI * u) * Math.sin((o.ph ?? 0) * 40 + k) * 5]); }
    ink(g, T(pts), Math.max(1, 1.8 * s), { col: C.str, t0: 0.01, t1: 0.01, min: 0.9, jit: 0.05 });
  }
}
// a note in the air: a slanted head, a stem and a flag (kind 1) or a beamed pair (kind 2)
function noteP(g, x, y, s, col, a = 1, rot = 0, kind = 1) {
  if (a <= 0 || s <= 0) return; g.save(); g.globalAlpha = a; g.translate(x, y); g.rotate(rot); g.scale(s, s); g.fillStyle = css(col);
  const head = cx => { g.beginPath(); g.ellipse(cx, 0, 11, 8, -0.4, 0, TAU); g.fill(); g.fillRect(cx + 8, -44, 3.2, 44); };
  head(0);
  if (kind === 2) { head(30); g.beginPath(); g.moveTo(8, -44); g.lineTo(41.2, -50); g.lineTo(41.2, -41); g.lineTo(8, -35); g.closePath(); g.fill(); }
  else { g.beginPath(); g.moveTo(9, -44); g.quadraticCurveTo(26, -34, 22, -16); g.quadraticCurveTo(22, -30, 9, -34); g.closePath(); g.fill(); }
  g.restore();
}

// ---- the baby in a rocking basket. Origin on the floor under the basket's middle. o: awake 0..1, rock (radians), wave -1..1
function cradle(g, x, y, s, o = {}) {
  const T = p => xf(p, mat(x, y, o.rock ?? 0, s)), LW = Math.max(1.1, 2.5 * s), aw = o.awake ?? 0, line = P.ink;
  const c = (pts, base, sh, seed, ex) => cels(g, T(pts), Object.assign({ base, sh, sw: 8 * s, L: LIGHT, line, lw: LW, seed }, ex));
  for (const k of [-1, 1]) c(rib(catmull([[k * 150 - 24, -34], [k * 150 - 10, -6], [k * 150 + 6, 0], [k * 150 + 26, -30]], false, 6), 13, 0, 0.02, () => 1), '#8a6240', '#5e4028', 3 + k, { sw: 3 * s });
  c(rib(catmull([[-190, -20], [-100, -2], [0, 2], [100, -2], [190, -20]], false, 8), 14, 0, 0.02, () => 1), '#8a6240', '#5e4028', 5, { sw: 3 * s });
  // pillow, baby and blanket sit inside the basket
  c(catmull([[-150, -150], [-60, -166], [-30, -128], [-70, -104], [-150, -112]], true, 5), '#f6efdc', '#d6ccb2', 8, { sw: 5 * s });
  const hx0 = -92, hy0 = -150 - 8 * aw;
  if (aw > 0.3) for (const k of [-1, 1]) { const u = E.out3(seg(aw, 0.3, 1)), sh = [hx0 + 34 + k * 20, -120], hd = [sh[0] + k * 22 + (o.wave ?? 0) * 8, sh[1] - 58 * u - k * 4]; c(capsule(sh, hd, 20, 16), '#f6efdc', '#d6ccb2', 12 + k, { sw: 3 * s }); c(ring(hd[0], hd[1] - 6, 10, 10, 12), '#f0c9a4', '#d6a47e', 14 + k, { sw: 2 * s }); }
  c(ring(hx0, hy0, 36, 34, 24), '#f0c9a4', '#d6a47e', 16, { sw: 7 * s });
  c(rib(catmull([[hx0 - 6, hy0 - 32], [hx0 + 4, hy0 - 46], [hx0 + 18, hy0 - 44]], false, 5), 10, 0.05, 0.9), '#5a3420', '#3a1f12', 17, { sw: 2 * s });
  for (const k of [-1, 1]) {
    const cc = T([[hx0 + k * 22, hy0 + 12]])[0]; g.fillStyle = css('#e8806a', 0.4); g.beginPath(); g.ellipse(cc[0], cc[1], 8 * s, 5 * s, 0, 0, TAU); g.fill();
    if (aw < 0.5) seam(g, T([[hx0 + k * 14 - 7, hy0 - 2], [hx0 + k * 14, hy0 + 2], [hx0 + k * 14 + 7, hy0 - 2]]), 2.4 * s, line, 20 + k);
    else if (o.blink) seam(g, T([[hx0 + k * 14 - 7, hy0], [hx0 + k * 14, hy0 + 3], [hx0 + k * 14 + 7, hy0]]), 2.4 * s, line, 20 + k);
    else { fillPts(g, T(ring(hx0 + k * 14 - 2, hy0 - 1, 5, 6.5, 12)), '#2a1a14'); fillPts(g, T(ring(hx0 + k * 14 - 3.5, hy0 - 3, 1.6, 1.8, 8)), '#fff8ec'); }
  }
  if (aw > 0.6) fillPts(g, T(ring(hx0, hy0 + 16, 8, 6 * seg(aw, 0.6, 1), 12)), '#7a2f2a'); else seam(g, T([[hx0 - 6, hy0 + 15], [hx0, hy0 + 17], [hx0 + 6, hy0 + 15]]), 2.2 * s, line, 24);
  c(catmull([[-64, -134], [20, -150], [130, -140], [168, -116], [150, -96], [-70, -98]], true, 5), '#7fb8b0', '#5a918a', 26, { sw: 9 * s, after: gg => { for (let i = 0; i < 5; i++) fillPts(gg, T(scallop(-30 + i * 44, -124 + (i % 2) * 8, 9, i, 6, 1)), css('#f6efdc', 0.9)); } });
  // the woven basket
  c(rough(catmull([[-176, -112], [176, -112], [160, -40], [120, -16], [-120, -16], [-160, -40]], true, 5), 1.4, 6, 9), '#d2aa6c', '#a67e46', 30, { sw: 12 * s,
    after: gg => { for (let i = 0; i < 4; i++) seam(gg, T(catmull([[-172, -98 + i * 22], [-60, -94 + i * 22], [60, -94 + i * 22], [172, -98 + i * 22]], false, 6)), 2.2 * s, css('#8a6436'), 40 + i, 0.7); for (let i = -7; i <= 7; i++) seam(gg, T([[i * 22, -110], [i * 20, -18]]), 1.8 * s, css('#8a6436'), 50 + i, 0.45); } });
  c(rib(catmull([[-180, -112], [0, -106], [180, -112]], false, 8), 16, 0, 0.02, () => 1), '#e0bc80', '#b08a50', 31, { sw: 4 * s });
  return { head: T([[hx0, hy0]])[0] };
}

// ---- the cockatoo, facing left, feet at (0, 0) on its perch. o: bob 0..1 (head down), crest 0..1, lift 0..1 (a foot), flap 0..1, blink
const BIRD = { w: '#fbf7ec', wSh: '#d6d0c0', crest: '#f4d23a', crestSh: '#d0a31c', beak: '#4a4a56', beakSh: '#2e2e38', foot: '#77747e' };
function cockatoo(g, x, y, s, o = {}) {
  const bob = o.bob ?? 0, cr = o.crest ?? 0, T = p => xf(p, mat(x, y + bob * 6 * s, -bob * 0.05, s)), LW = Math.max(1.1, 2.5 * s), C = BIRD, line = P.ink;
  const c = (pts, base, sh, seed, ex) => cels(g, T(pts), Object.assign({ base, sh, sw: 8 * s, L: LIGHT, line, lw: LW, seed }, ex));
  c(rib(catmull([[30, -46], [58, 6], [74, 70]], false, 6), 34, 0.05, 0.5), C.w, C.wSh, 3, { sw: 5 * s });
  c(rib(catmull([[20, -40], [40, 10], [48, 60]], false, 6), 28, 0.05, 0.5), C.w, C.wSh, 4, { sw: 5 * s });
  for (const k of [0, 1]) { const up = k === 0 ? (o.lift ?? 0) : 0, fx = -14 + k * 26; c(capsule([fx, -22 - up * 4], [fx - 2, -4 - up * 20], 10, 9), C.foot, C.foot, 6 + k, { sw: 0 }); c(ring(fx - 4, -2 - up * 20, 13, 6, 10), C.foot, '#55525c', 8 + k, { sw: 2 * s }); }
  c(catmull([[-34, -128], [-46, -70], [-26, -22], [14, -12], [46, -40], [44, -100], [10, -140]], true, 6), C.w, C.wSh, 10, { sw: 12 * s });
  const fl = o.flap ?? 0;
  c(catmull([[4, -118], [40 + fl * 30, -96 - fl * 30], [50 + fl * 44, -40 - fl * 40], [30, -16], [8, -50]], true, 6), mixv(C.w, C.wSh, 0.35), C.wSh, 12, { sw: 6 * s, after: gg => { for (let i = 0; i < 3; i++) seam(gg, T([[14 + i * 10, -90 + i * 14], [34 + i * 4 + fl * 20, -46 + i * 8 - fl * 20]]), 1.8 * s, css('#b8b2a0'), 30 + i, 0.7); } });
  const hd = [-22 - bob * 10, -152 + bob * 30];
  for (let i = 0; i < 5; i++) { const a = lerp(-0.25, -1.75, cr) + (i - 2) * lerp(0.07, 0.3, cr), len = 66 + (2 - Math.abs(i - 2)) * 14, b0 = [hd[0] + 8, hd[1] - 24], tip = pol(b0, a, len), mid = pol(b0, a + 0.25, len * 0.55); c(rib(catmull([b0, mid, tip], false, 6), 15, 0.1, 0.7), C.crest, C.crestSh, 14 + i, { sw: 3 * s }); }
  c(ring(hd[0], hd[1], 35, 33, 24), C.w, C.wSh, 20, { sw: 8 * s });
  c(catmull([[hd[0] - 28, hd[1] - 10], [hd[0] - 52, hd[1] - 4], [hd[0] - 54, hd[1] + 16], [hd[0] - 40, hd[1] + 28], [hd[0] - 34, hd[1] + 12], [hd[0] - 22, hd[1] + 10]], true, 5), C.beak, C.beakSh, 22, { sw: 4 * s });
  const e = [hd[0] - 12, hd[1] - 8];
  if (o.blink) seam(g, T([[e[0] - 7, e[1]], [e[0], e[1] + 3], [e[0] + 7, e[1]]]), 2.4 * s, line, 24);
  else { fillPts(g, T(ring(e[0], e[1], 6.5, 7, 12)), '#1e1618'); fillPts(g, T(ring(e[0] - 2, e[1] - 2.5, 2, 2.2, 8)), '#fff8ec'); }
  const ck = T([[hd[0] + 6, hd[1] + 12]])[0]; g.fillStyle = css('#f4d23a', 0.35); g.beginPath(); g.ellipse(ck[0], ck[1], 9 * s, 6 * s, 0, 0, TAU); g.fill();
  return { head: T([hd])[0] };
}
