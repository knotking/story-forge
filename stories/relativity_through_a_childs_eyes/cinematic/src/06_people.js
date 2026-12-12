// ---------- the cast: one jointed drawing for everyone, so proportions never drift between shots ----------
// Local units: feet at (0, 0), an adult about 440 tall, y up is negative. All designs are original caricatures.
// (The figure and the old Einstein's look are copied from stories/einstein_inventions so he is the same man; the child's proportions are added here.)
const CUE = B.cues;
const LIGHT = { lx: -0.55, ly: -0.83 };
const WHO = {
  // the Einstein of the child's imagination: white hair escaping, a soft cardigan (the "later" Einstein of Einstein's Inventions)
  old: { coat: '#8d8073', coatSh: '#665b52', trousers: '#5d5a5e', trSh: '#424045', shoe: '#2a2624', shirt: '#efe9dc', tie: '#8d8073', skin: '#eec6a2', skinSh: '#d39e7c', hair: '#f1ede4', hairSh: '#c4c0c0', wild: 1 },
  // Einstein at sixteen, in his own daydream: dark curls, a school jacket, no moustache yet
  teen: { coat: '#4a5670', coatSh: '#343d52', trousers: '#5a524b', trSh: '#3c3733', shoe: '#2c2420', shirt: '#f3ecdc', tie: '#7c3c34', skin: '#f1cba6', skinSh: '#d8a380', hair: '#3b2a22', hairSh: '#241813', wild: 0, plain: true, curls: true, k: 0.9 },
  // Mira, ten: a sun-yellow jumper with a star, teal trousers, red shoes, two bunches tied with red bobbles
  mira: { coat: '#e9b23a', coatSh: '#bf8a26', trousers: '#3f7f86', trSh: '#2c5d64', shoe: '#c8473c', shirt: '#e9b23a', tie: '#e9b23a', skin: '#d9a57c', skinSh: '#b98258', hair: '#2a1c18', hairSh: '#150d0b', wild: 0,
    plain: true, kid: true, k: 0.85, hip: -140, sh: -236, headS: 1.22, tw: 35, arm: [52, 48], leg: [36, 26] },
  // the farmer in the field: straw hat, green jacket, a brown moustache
  farmer: { coat: '#5f7c4a', coatSh: '#415a32', trousers: '#6a5540', trSh: '#4a3a2a', shoe: '#3a2c22', shirt: '#e6dcc4', tie: '#b5564a', skin: '#e8b890', skinSh: '#c9946c', hair: '#8a5a34', hairSh: '#5f3c20', wild: 0, hat: true },
};
function ring(cx, cy, rx, ry = rx, n = 22) { const q = []; for (let i = 0; i < n; i++) { const a = i / n * TAU; q.push([cx + Math.cos(a) * rx, cy + Math.sin(a) * ry]); } return q; }
function starP(cx, cy, R, r = R * 0.45, n = 5, rot = -Math.PI / 2) { const q = []; for (let i = 0; i < n * 2; i++) { const a = rot + i * Math.PI / n, rr = i % 2 ? r : R; q.push([cx + Math.cos(a) * rr, cy + Math.sin(a) * rr]); } return q; }
// two-bone reach: angles for upper and lower arm so the hand lands on tg
function ik(sh, tg, l1, l2, bend) {
  const dx = tg[0] - sh[0], dy = tg[1] - sh[1], d = clamp(Math.hypot(dx, dy), Math.abs(l1 - l2) + 1, l1 + l2 - 1), a = Math.atan2(dy, dx);
  const a1 = a + bend * Math.acos(clamp((l1 * l1 + d * d - l2 * l2) / (2 * l1 * d), -1, 1)), el = pol(sh, a1, l1);
  return [a1, Math.atan2(sh[1] + Math.sin(a) * d - el[1], sh[0] + Math.cos(a) * d - el[0])];
}
const blinkAt = (t, seed = 0) => ((t + hash(seed, 5) * 3) % 3.4) < 0.17;
// person(g, x, y, s, o): x, y = feet. o: who, flip, lean, bob, tilt, look [x, y], blink, brow, worry, smile, mouth, stride, lift (feet pulled up, 0..1),
// armL / armR = [upper, lower] angles (PI/2 hangs down), or reachL / reachR = a point on screen for the hand; sway and float move a child's bunches.
function person(g, x, y, s, o = {}) {
  const C = Object.assign({}, WHO[o.who || 'old'], o.col), L = o.L || LIGHT; s *= C.k ?? 1;
  const f = o.flip ? -1 : 1, m = mat(x, y, o.lean ?? 0, s * f, s), T = p => xf(p, m), LW = Math.max(1.3, 2.8 * s);
  const part = (pts, base, sh, seed, ex) => cels(g, T(pts), Object.assign({ base, sh, sw: 8 * s, L, line: P.ink, lw: LW, seed }, ex));
  const bob = o.bob ?? 0, hipY = (C.hip ?? -188) + bob, shY = (C.sh ?? -318) + bob + (o.shrug ?? 0) * -12, tw = C.tw ?? 42, AL = C.arm || [64, 58], LG = C.leg || [42, 28];
  for (const k of [-1, 1]) {
    const foot = [k * (C.kid ? 17 : 22) + k * (o.stride ?? 0) * 45, -10 - (o.lift ?? 0) * 46 * (k < 0 ? 1 : 0.7)];
    part(capsule([k * (C.kid ? 14 : 18), hipY], foot, LG[0], LG[1]), C.trousers, C.trSh, 20 + k);
    part(ring(foot[0] + 10, foot[1] + 3, C.kid ? 23 : 25, 11), C.shoe, mixv(C.shoe, '#20140e', 0.3), 24 + k, { sw: C.kid ? 3 * s : 0 });
  }
  part(capsule([0, shY - 22], [0, shY + 8], 24, 24), C.skin, C.skinSh, 28, { sw: 5 * s });
  const torso = catmull([[-tw, shY], [tw, shY], [tw + 7, shY + 70 * (C.kid ? 0.7 : 1)], [tw + 1, hipY + 16], [-tw - 1, hipY + 16], [-tw - 7, shY + 70 * (C.kid ? 0.7 : 1)]], true, 5);
  part(torso, C.coat, C.coatSh, 40, { sw: 11 * s, after: gg => {
    if (C.kid) { fillPts(gg, T(ring(0, shY - 2, 15, 9, 12)), css(C.skin)); fillPts(gg, T(starP(0, shY + 46, 15)), css('#fff6e2')); seam(gg, T([[-tw, hipY + 4], [0, hipY + 7], [tw, hipY + 4]]), 2.4 * s, css(C.coatSh), 41); }
    else { fillPts(gg, T([[-15, shY - 4], [15, shY - 4], [0, shY + 50]]), css(C.shirt)); fillPts(gg, T([[-5, shY + 4], [5, shY + 4], [7, shY + 40], [0, shY + 50], [-7, shY + 40]]), css(C.tie)); seam(gg, T([[0, shY + 52], [1, hipY + 14]]), 2 * s, css(C.coatSh), 41); }
  } });
  const toLocal = p => { const dx = p[0] - x, dy = p[1] - y, c = Math.cos(-(o.lean ?? 0)), sn = Math.sin(-(o.lean ?? 0)); return [(dx * c - dy * sn) / (s * f), (dx * sn + dy * c) / s]; };
  const hands = {};
  for (const side of [-1, 1]) {
    const key = side < 0 ? 'L' : 'R', sh = [side * (tw - 2), shY + 8], reach = o['reach' + key];
    const a = reach ? ik(sh, toLocal(reach), AL[0], AL[1], side * (o['bend' + key] ?? 1)) : (o['arm' + key] || (side < 0 ? [1.74, 1.64] : [1.4, 1.5]));
    const el = pol(sh, a[0], AL[0]), hd = pol(el, a[1], AL[1]), aw = C.kid ? 0.86 : 1;
    part(capsule(sh, el, 31 * aw, 25 * aw), C.coat, C.coatSh, 30 + side); part(capsule(el, hd, 25 * aw, 19 * aw), C.coat, C.coatSh, 33 + side);
    part(ring(hd[0], hd[1], C.kid ? 11.5 : 12.5), C.skin, C.skinSh, 36 + side, { sw: 3 * s });
    hands[key] = T([hd])[0];
  }
  // head: its own little frame so it can tilt on the neck (a child's head is larger for her body)
  const hs = C.headS ?? 1, mh = mmul(m, mat(0, shY - 14, o.tilt ?? 0, hs, hs)), TH = p => xf(p, mh), sH = s * hs;
  const hp = (pts, base, sh, seed, ex) => cels(g, TH(pts), Object.assign({ base, sh, sw: 7 * sH, L, line: P.ink, lw: LW, seed }, ex));
  const wild = C.wild || 0;
  if (wild) hp(scallop(0, -66, 54 + 15 * wild, 91, 9, 0.96), C.hair, C.hairSh, 60, { sw: 10 * s });
  if (C.kid) for (const k of [-1, 1]) {            // two bunches that swing after her and float when she falls
    const sw = (o.sway ?? 0) * 14, fl = o.float ?? 0, tip = [k * (62 + 10 * fl) + sw, lerp(-2, -118, fl)], midp = [k * (66 + 6 * fl) + sw * 0.5, lerp(-38, -92, fl)];
    hp(rib(catmull([[k * 45, -68], midp, tip], false, 6), 25, 0.15, 0.5), C.hair, C.hairSh, 56 + k, { sw: 4 * s });
    hp(ring(k * 47, -68, 7.5, 7.5, 10), '#c8473c', '#8f2f28', 58 + k, { sw: 2 * s });
  }
  for (const k of [-1, 1]) hp(ring(k * 44, -47, 9, 13, 12), C.skin, C.skinSh, 62 + k, { sw: 2 * s });
  hp(ring(0, -52, 44, 50, 30), C.skin, C.skinSh, 64, { sw: 9 * sH });
  if (wild < 0.5) hp(rough(catmull([[-47, -56], [-45, -92], [-18, -108], [14, -108], [43, -94], [47, -56], [36, -80], [8, -89], [-22, -85], [-39, -70]], true, 4), 1.4, 7, 6), C.hair, C.hairSh, 66, { sw: 5 * s });
  else { hp(scallop(-52, -84, 20 + 8 * wild, 93, 7), C.hair, C.hairSh, 67, { sw: 5 * s }); hp(scallop(52, -84, 20 + 8 * wild, 94, 7), C.hair, C.hairSh, 68, { sw: 5 * s }); hp(scallop(2, -103, 26 + 5 * wild, 95, 8, 0.55), C.hair, C.hairSh, 69, { sw: 4 * s }); }
  if (C.curls) { hp(scallop(-20, -103, 19, 96, 6, 0.8), C.hair, C.hairSh, 81, { sw: 3 * s }); hp(scallop(16, -106, 21, 97, 6, 0.8), C.hair, C.hairSh, 82, { sw: 3 * s }); }
  if (C.hat) {
    hp(catmull([[-40, -92], [-36, -134], [0, -144], [36, -134], [40, -92]], true, 5), '#e3c877', '#b89a4c', 83, { sw: 6 * s, after: gg => fillPts(gg, TH(rectP_(-42, -104, 42, -92)), css('#8a4a3a')) });
    hp(ring(0, -92, 76, 13, 26), '#ead489', '#b89a4c', 84, { sw: 4 * s });
  }
  const lk = o.look || [0, 0], ex = lk[0] * 4.5, ey = lk[1] * 3.5, by = -(o.brow ?? 0) * 6;
  if (C.kid) for (const k of [-1, 1]) { g.fillStyle = css('#d9705e', 0.3); const c = TH([[k * 27, -34]])[0]; g.beginPath(); g.arc(c[0], c[1], 8 * sH, 0, TAU); g.fill(); }
  for (const k of [-1, 1]) {
    if (o.blink) seam(g, TH([[k * 17 - 7 + ex, -54 + ey], [k * 17 + ex, -51 + ey], [k * 17 + 7 + ex, -54 + ey]]), 2.6 * sH, P.ink, 70 + k);
    else { fillPts(g, TH(ring(k * 17 + ex, -54 + ey, C.kid ? 5.6 : 4.8, (C.kid ? 7.4 : 6.4) + (o.brow ?? 0), 12)), css(P.ink)); if (C.kid) fillPts(g, TH(ring(k * 17 + ex - 1.6, -56.5 + ey, 1.7, 1.7, 8)), '#ffffff'); }
    seam(g, TH([[k * 17 - 10, -68 + by + k * (o.worry ?? 0) * 4], [k * 17, -72 + by], [k * 17 + 10, -68 + by - k * (o.worry ?? 0) * 4]]), 2.8 * sH, css(wild ? C.hairSh : C.hair), 72 + k);
  }
  seam(g, TH([[3, -48], [9, -38], [2, -35]]), 2.2 * sH, css(C.skinSh), 77);
  const sm = o.smile ?? 0.4, op = o.mouth ?? 0, myy = C.plain ? -22 : -15;
  if (op > 0.05) fillPts(g, TH(ring(0, myy, 7.5, 2 + 6 * op, 12)), '#5a2a26');
  else seam(g, TH([[-10, myy - 1 - 4 * sm], [0, myy + 1], [10, myy - 1 - 4 * sm]]), 2.6 * sH, P.ink, 78);
  if (!C.plain) hp(rib(catmull([[-25, -23], [-11, -31], [0, -30], [11, -31], [25, -23]], false, 4), 15 + 3 * wild, 0.3, 0.3), C.hair, C.hairSh, 80, { sw: 3 * s });
  hands.head = TH([[0, -52]])[0]; hands.s = s;
  return hands;
}
const rectP_ = (x0, y0, x1, y1) => [[x0, y0], [x1, y0], [x1, y1], [x0, y1]];
