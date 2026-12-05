// ---------- the cast: one jointed drawing for everyone, so proportions never drift between shots ----------
// Local units: feet at (0, 0), about 440 tall, y up is negative. All designs are original caricatures.
const CUE = B.cues;
const LIGHT = { lx: -0.55, ly: -0.83 };
const WHO = {
  young: { coat: '#6d5b4b', coatSh: '#4b3e34', trousers: '#5a524b', trSh: '#3c3733', shoe: '#2c2420', shirt: '#f3ecdc', tie: '#7c3c34', skin: '#f1cba6', skinSh: '#d8a380', hair: '#3b2a22', hairSh: '#241813', wild: 0 },
  mid: { coat: '#5c6672', coatSh: '#414a56', trousers: '#50545c', trSh: '#373a42', shoe: '#2a2624', shirt: '#f1ece0', tie: '#3d5570', skin: '#efc8a4', skinSh: '#d5a07e', hair: '#9a9693', hairSh: '#6f6c6b', wild: 0.6 },
  old: { coat: '#8d8073', coatSh: '#665b52', trousers: '#5d5a5e', trSh: '#424045', shoe: '#2a2624', shirt: '#efe9dc', tie: '#8d8073', skin: '#eec6a2', skinSh: '#d39e7c', hair: '#f1ede4', hairSh: '#c4c0c0', wild: 1 },
  szilard: { coat: '#3f4c47', coatSh: '#2b3531', trousers: '#3a3d40', trSh: '#27292c', shoe: '#221e1c', shirt: '#f1ece0', tie: '#8a6a2c', skin: '#f0caa8', skinSh: '#d6a482', hair: '#2b2320', hairSh: '#18120f', wild: 0, glasses: true, plain: true },
  singer: { coat: '#9a4f5e', coatSh: '#6f3644', shoe: '#3a2424', shirt: '#f3e6dc', tie: '#f3e6dc', skin: '#f3d0b0', skinSh: '#dba98a', hair: '#5a3424', hairSh: '#3a2016', wild: 0, bun: true, plain: true, dress: true },
};
function ring(cx, cy, rx, ry = rx, n = 22) { const q = []; for (let i = 0; i < n; i++) { const a = i / n * TAU; q.push([cx + Math.cos(a) * rx, cy + Math.sin(a) * ry]); } return q; }
// two-bone reach: angles for upper and lower arm so the hand lands on tg
function ik(sh, tg, l1, l2, bend) {
  const dx = tg[0] - sh[0], dy = tg[1] - sh[1], d = clamp(Math.hypot(dx, dy), Math.abs(l1 - l2) + 1, l1 + l2 - 1), a = Math.atan2(dy, dx);
  const a1 = a + bend * Math.acos(clamp((l1 * l1 + d * d - l2 * l2) / (2 * l1 * d), -1, 1)), el = pol(sh, a1, l1);
  return [a1, Math.atan2(sh[1] + Math.sin(a) * d - el[1], sh[0] + Math.cos(a) * d - el[0])];
}
const blinkAt = (t, seed = 0) => ((t + hash(seed, 5) * 3) % 3.4) < 0.17;
// person(g, x, y, s, o): x, y = feet. o: who, flip, lean, bob, tilt, look [x, y], blink, brow, smile, mouth, stride,
// armL / armR = [upper, lower] angles (PI/2 hangs down), or reachL / reachR = a point on screen for the hand.
function person(g, x, y, s, o = {}) {
  const f = o.flip ? -1 : 1, m = mat(x, y, o.lean ?? 0, s * f, s), T = p => xf(p, m), LW = Math.max(1.3, 2.8 * s);
  const C = Object.assign({}, WHO[o.who || 'young'], o.col), L = o.L || LIGHT;
  const part = (pts, base, sh, seed, ex) => cels(g, T(pts), Object.assign({ base, sh, sw: 8 * s, L, line: P.ink, lw: LW, seed }, ex));
  const bob = o.bob ?? 0, hipY = -188 + bob, shY = -318 + bob + (o.shrug ?? 0) * -12;
  // legs or dress
  if (C.dress) {
    for (const k of [-1, 1]) part(ring(k * 16 + 6, -6, 20, 10), C.shoe, C.shoe, 24 + k, { sw: 0 });
    part(catmull([[-36, hipY - 40], [36, hipY - 40], [58, -120], [66, -34], [0, -26], [-66, -34], [-58, -120]], true, 5), C.coat, C.coatSh, 21, { sw: 12 * s });
  } else for (const k of [-1, 1]) {
    const foot = [k * 22 + k * (o.stride ?? 0) * 45, -10];
    part(capsule([k * 18, hipY], foot, 42, 28), C.trousers, C.trSh, 20 + k);
    part(ring(foot[0] + 10, -7, 25, 11), C.shoe, C.shoe, 24 + k, { sw: 0 });
  }
  part(capsule([0, shY - 22], [0, shY + 8], 24, 24), C.skin, C.skinSh, 28, { sw: 5 * s });
  const torso = catmull([[-42, shY], [42, shY], [49, shY + 70], [43, hipY + 16], [-43, hipY + 16], [-49, shY + 70]], true, 5);
  part(torso, C.coat, C.coatSh, 40, { sw: 11 * s, after: gg => {
    fillPts(gg, T([[-15, shY - 4], [15, shY - 4], [0, shY + 50]]), css(C.shirt));
    if (!C.dress) { fillPts(gg, T([[-5, shY + 4], [5, shY + 4], [7, shY + 40], [0, shY + 50], [-7, shY + 40]]), css(C.tie)); seam(gg, T([[0, shY + 52], [1, hipY + 14]]), 2 * s, css(C.coatSh), 41); }
  } });
  const toLocal = p => [(p[0] - x) / (s * f), (p[1] - y) / s];
  const hands = {};
  for (const side of [-1, 1]) {
    const key = side < 0 ? 'L' : 'R', sh = [side * 40, shY + 8], reach = o['reach' + key];
    const a = reach ? ik(sh, toLocal(reach), 64, 58, side * (o['bend' + key] ?? 1)) : (o['arm' + key] || (side < 0 ? [1.74, 1.64] : [1.4, 1.5]));
    const el = pol(sh, a[0], 64), hd = pol(el, a[1], 58);
    part(capsule(sh, el, 31, 25), C.coat, C.coatSh, 30 + side); part(capsule(el, hd, 25, 19), C.coat, C.coatSh, 33 + side);
    part(ring(hd[0], hd[1], 12.5), C.skin, C.skinSh, 36 + side, { sw: 3 * s });
    hands[key] = T([hd])[0];
  }
  // head: its own little frame so it can tilt on the neck
  const mh = mmul(m, mat(0, shY - 14, o.tilt ?? 0)), TH = p => xf(p, mh);
  const hp = (pts, base, sh, seed, ex) => cels(g, TH(pts), Object.assign({ base, sh, sw: 7 * s, L, line: P.ink, lw: LW, seed }, ex));
  const wild = C.wild || 0;
  if (wild) hp(scallop(0, -66, 54 + 15 * wild, 91, 9, 0.96), C.hair, C.hairSh, 60, { sw: 10 * s });
  if (C.bun) hp(ring(-4, -116, 23, 20), C.hair, C.hairSh, 61);
  for (const k of [-1, 1]) hp(ring(k * 44, -47, 9, 13, 12), C.skin, C.skinSh, 62 + k, { sw: 2 * s });
  hp(ring(0, -52, 44, 50, 30), C.skin, C.skinSh, 64, { sw: 9 * s });
  if (wild < 0.5) hp(rough(catmull([[-47, -56], [-45, -92], [-18, -108], [14, -108], [43, -94], [47, -56], [36, -80], [8, -89], [-22, -85], [-39, -70]], true, 4), 1.4, 7, 6), C.hair, C.hairSh, 66, { sw: 5 * s });
  else { hp(scallop(-52, -84, 20 + 8 * wild, 93, 7), C.hair, C.hairSh, 67, { sw: 5 * s }); hp(scallop(52, -84, 20 + 8 * wild, 94, 7), C.hair, C.hairSh, 68, { sw: 5 * s }); hp(scallop(2, -103, 26 + 5 * wild, 95, 8, 0.55), C.hair, C.hairSh, 69, { sw: 4 * s }); }
  const lk = o.look || [0, 0], ex = lk[0] * 4.5, ey = lk[1] * 3.5, by = -(o.brow ?? 0) * 6;
  for (const k of [-1, 1]) {
    if (o.blink) seam(g, TH([[k * 17 - 7 + ex, -54 + ey], [k * 17 + ex, -51 + ey], [k * 17 + 7 + ex, -54 + ey]]), 2.6 * s, P.ink, 70 + k);
    else fillPts(g, TH(ring(k * 17 + ex, -54 + ey, 4.8, 6.4 + (o.brow ?? 0), 12)), css(P.ink));
    seam(g, TH([[k * 17 - 10, -68 + by + k * (o.worry ?? 0) * 4], [k * 17, -72 + by], [k * 17 + 10, -68 + by - k * (o.worry ?? 0) * 4]]), 2.8 * s, css(wild ? C.hairSh : C.hair), 72 + k);
    if (C.glasses) inkLoop(g, TH(ring(k * 17, -54, 13, 13, 18)), 2.2 * s, { col: P.ink, seed: 74 + k });
  }
  if (C.glasses) seam(g, TH([[-4, -56], [0, -58], [4, -56]]), 2.2 * s, P.ink, 76);
  seam(g, TH([[3, -48], [9, -38], [2, -35]]), 2.2 * s, css(C.skinSh), 77);
  const sm = o.smile ?? 0.4, op = o.mouth ?? 0, myy = C.plain ? -22 : -15;
  if (op > 0.05) fillPts(g, TH(ring(0, myy, 7.5, 2 + 6 * op, 12)), '#5a2a26');
  else seam(g, TH([[-10, myy - 1 - 4 * sm], [0, myy + 1], [10, myy - 1 - 4 * sm]]), 2.6 * s, C.plain && C.dress ? '#a8484a' : P.ink, 78);
  if (!C.plain) hp(rib(catmull([[-25, -23], [-11, -31], [0, -30], [11, -31], [25, -23]], false, 4), 15 + 3 * wild, 0.3, 0.3), C.hair, C.hairSh, 80, { sw: 3 * s });
  hands.head = TH([[0, -52]])[0];
  return hands;
}
