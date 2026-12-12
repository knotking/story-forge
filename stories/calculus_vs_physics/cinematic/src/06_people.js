// ---------- the cast: one jointed drawing for everyone, so proportions never drift between shots ----------
// Local units: feet at (0, 0), about 440 tall, y up is negative. All designs are original stylised figures, not likenesses.
// (The jointed figure is the one from stories/einstein_inventions, copied here and given robes, beards, wigs, ruffs and child proportions.)
const CUE = B.cues;
const LIGHT = { lx: -0.55, ly: -0.83 };
const SKIN = { skin: '#f1cba6', skinSh: '#d8a380', shoe: '#2c2420', shirt: '#f3ecdc' };
const mk_ = o => Object.assign({}, SKIN, { plain: true, wild: 0 }, o);
const WHO = {
  // the two leads. Physics: orange coat, tousled brown hair, green tie. Calculus: teal dress, dark bun, round glasses.
  phys: mk_({ coat: '#d9772e', coatSh: '#a8561c', trousers: '#5a4a3c', trSh: '#3e322a', tie: '#3f7a4c', hair: '#4a2e1e', hairSh: '#2c1a10', wild: 0.25 }),
  calc: mk_({ coat: '#2f8f96', coatSh: '#1f666c', tie: '#f3ecdc', skin: '#eec39c', skinSh: '#d39c78', hair: '#2a2233', hairSh: '#15101c', bun: true, dress: true, glasses: true }),
  zeno: mk_({ coat: '#e9e2d0', coatSh: '#bdb4a0', shirt: '#e9e2d0', tie: '#e9e2d0', hair: '#5a5048', hairSh: '#3a322c', dress: true, beard: 0.7, sash: '#8a4a3a', skin: '#e8bd94', skinSh: '#cc9870' }),
  achilles: mk_({ coat: '#b8483a', coatSh: '#8a3026', trousers: '#e8bd94', trSh: '#cc9870', shoe: '#7a5a3a', shirt: '#b8483a', tie: '#b8483a', hair: '#3a2a1e', hairSh: '#22160e', skin: '#e8bd94', skinSh: '#cc9870' }),
  archimedes: mk_({ coat: '#ece6d6', coatSh: '#c2baa6', shirt: '#ece6d6', tie: '#ece6d6', hair: '#e6e2da', hairSh: '#b8b4ae', dress: true, beard: 1.0, bald: true, wild: 0.5, sash: '#3f6a8a', skin: '#e8bd94', skinSh: '#cc9870' }),
  galileo: mk_({ coat: '#3c3440', coatSh: '#26202a', shirt: '#efe9dc', tie: '#efe9dc', hair: '#8a8078', hairSh: '#5e5650', dress: true, beard: 1.0, bald: true, wild: 0.5 }),
  kepler: mk_({ coat: '#2c3550', coatSh: '#1c2238', trousers: '#2a2c38', trSh: '#1a1c26', tie: '#2c3550', hair: '#2e241e', hairSh: '#18120e', beard: 0.45, ruff: true }),
  newton: mk_({ coat: '#7a2f3a', coatSh: '#561e28', trousers: '#4a3a34', trSh: '#322622', tie: '#f3ecdc', hair: '#d8d4cc', hairSh: '#a8a49e', wig: 1.0 }),
  leibniz: mk_({ coat: '#3f5a3a', coatSh: '#2a3e26', trousers: '#3a3430', trSh: '#26221e', tie: '#f3ecdc', hair: '#2a201c', hairSh: '#140e0c', wig: 1.25 }),
  euler: mk_({ coat: '#5a6a8a', coatSh: '#3e4a66', trousers: '#3c3a40', trSh: '#28262c', tie: '#f3ecdc', hair: '#e6e2da', hairSh: '#b8b4ae', cap: '#e9e4d6' }),
  lagrange: mk_({ coat: '#6a4a6e', coatSh: '#4a3250', trousers: '#3c3a40', trSh: '#28262c', tie: '#f3ecdc', hair: '#cfcac2', hairSh: '#a09c96', wig: 0.8 }),
  berkeley: mk_({ coat: '#26242a', coatSh: '#141216', shirt: '#26242a', tie: '#26242a', hair: '#d8d4cc', hairSh: '#a8a49e', dress: true, wig: 0.9, bands: true }),
  cauchy: mk_({ coat: '#3a3e52', coatSh: '#262a3a', trousers: '#4a4a50', trSh: '#323238', tie: '#1c1c22', hair: '#6a5a4c', hairSh: '#46392e', bald: true, wild: 0.5 }),
  weierstrass: mk_({ coat: '#4e4640', coatSh: '#342e2a', trousers: '#3a3836', trSh: '#262422', tie: '#6a2a2a', hair: '#e8e4dc', hairSh: '#bab6b0', wild: 0.35, beard: 0.35 }),
  fourier: mk_({ coat: '#8a6a2c', coatSh: '#624a1c', trousers: '#44403c', trSh: '#2e2a28', tie: '#f3ecdc', hair: '#7a5a3c', hairSh: '#523a26', wild: 0.2, scarf: '#f3ecdc' }),
  maxwell: mk_({ coat: '#3a4438', coatSh: '#262e24', trousers: '#44423e', trSh: '#2e2c2a', tie: '#2a2a30', hair: '#4a3626', hairSh: '#2c1e14', beard: 1.35 }),
  einstein: mk_({ coat: '#6d6258', coatSh: '#4b423a', trousers: '#50545c', trSh: '#373a42', tie: '#3d5570', hair: '#3a302a', hairSh: '#221a16', wild: 0.75, plain: false }),
  grossmann: mk_({ coat: '#3f4c47', coatSh: '#2b3531', trousers: '#3a3d40', trSh: '#27292c', tie: '#8a6a2c', hair: '#2b2320', hairSh: '#18120f', glasses: true, plain: false }),
  schrodinger: mk_({ coat: '#77705e', coatSh: '#544e40', trousers: '#4a4844', trSh: '#32302e', tie: '#7a3a2a', bow: true, hair: '#5a4a3e', hairSh: '#3a2e26', glasses: true }),
};
// the leads at three ages: children (big heads), grown, and grey
const AGE = { kid: { hs: 1.3 }, grown: {}, old: { hair: '#d6d2ca', hairSh: '#a6a29c' } };
const lead = (who, age) => Object.assign({}, WHO[who], AGE[age], age === 'old' && who === 'calc' ? { hair: '#cfcbd2', hairSh: '#9e9aa4' } : null);
const CROSS = { armR: [1.85, 3.35], armL: [1.3, -0.2] }, HIPS = { armR: [0.95, 2.5], armL: [2.2, 0.64] };
function ring(cx, cy, rx, ry = rx, n = 22) { const q = []; for (let i = 0; i < n; i++) { const a = i / n * TAU; q.push([cx + Math.cos(a) * rx, cy + Math.sin(a) * ry]); } return q; }
// two-bone reach: angles for upper and lower arm so the hand lands on tg
function ik(sh, tg, l1, l2, bend) {
  const dx = tg[0] - sh[0], dy = tg[1] - sh[1], d = clamp(Math.hypot(dx, dy), Math.abs(l1 - l2) + 1, l1 + l2 - 1), a = Math.atan2(dy, dx);
  const a1 = a + bend * Math.acos(clamp((l1 * l1 + d * d - l2 * l2) / (2 * l1 * d), -1, 1)), el = pol(sh, a1, l1);
  return [a1, Math.atan2(sh[1] + Math.sin(a) * d - el[1], sh[0] + Math.cos(a) * d - el[0])];
}
const blinkAt = (t, seed = 0) => ((t + hash(seed, 5) * 3) % 3.4) < 0.17;
// person(g, x, y, s, o): x, y = feet. o: who (a WHO key) or col (a full palette), flip, lean, bob, tilt, look [x, y], blink, brow, smile, mouth,
// stride, worry, armL / armR = [upper, lower] angles (PI/2 hangs down), or reachL / reachR = a point on screen for the hand.
function person(g, x, y, s, o = {}) {
  const f = o.flip ? -1 : 1, m = mat(x, y, o.lean ?? 0, s * f, s), T = p => xf(p, m), LW = Math.max(1.3, 2.8 * s);
  const C = Object.assign({}, WHO[o.who || 'phys'], o.col), L = o.L || LIGHT;
  const part = (pts, base, sh, seed, ex) => cels(g, T(pts), Object.assign({ base, sh, sw: 8 * s, L, line: P.ink, lw: LW, seed }, ex));
  const bob = o.bob ?? 0, hipY = -188 + bob, shY = -318 + bob + (o.shrug ?? 0) * -12;
  if (C.dress) {
    for (const k of [-1, 1]) part(ring(k * 16 + 6, -6, 20, 10), C.shoe, C.shoe, 24 + k, { sw: 0 });
    part(catmull([[-36, hipY - 40], [36, hipY - 40], [58, -120], [66, -34], [0, -26], [-66, -34], [-58, -120]], true, 5), C.coat, C.coatSh, 21, { sw: 12 * s });
  } else for (const k of [-1, 1]) {
    const foot = [k * 22 + k * (o.stride ?? 0) * 45, -10 - Math.max(0, -k * (o.stride ?? 0)) * 26];
    part(capsule([k * 18, hipY], foot, 42, 28), C.trousers, C.trSh, 20 + k);
    part(ring(foot[0] + 10, foot[1] + 3, 25, 11), C.shoe, C.shoe, 24 + k, { sw: 0 });
  }
  part(capsule([0, shY - 22], [0, shY + 8], 24, 24), C.skin, C.skinSh, 28, { sw: 5 * s });
  const torso = catmull([[-42, shY], [42, shY], [49, shY + 70], [43, hipY + 16], [-43, hipY + 16], [-49, shY + 70]], true, 5);
  part(torso, C.coat, C.coatSh, 40, { sw: 11 * s, after: gg => {
    fillPts(gg, T([[-15, shY - 4], [15, shY - 4], [0, shY + 50]]), css(C.shirt));
    if (C.sash) fillPts(gg, T([[-44, shY - 2], [-22, shY - 2], [48, hipY + 18], [30, hipY + 18]]), css(C.sash));
    if (!C.dress && !C.bow) { fillPts(gg, T([[-5, shY + 4], [5, shY + 4], [7, shY + 40], [0, shY + 50], [-7, shY + 40]]), css(C.tie)); seam(gg, T([[0, shY + 52], [1, hipY + 14]]), 2 * s, css(C.coatSh), 41); }
    if (C.bow) fillPts(gg, T([[-14, shY - 2], [0, shY + 6], [14, shY - 2], [14, shY + 16], [0, shY + 8], [-14, shY + 16]]), css(C.tie));
    if (C.bands) for (const k of [-1, 1]) fillPts(gg, T([[k * 1, shY - 2], [k * 10, shY - 2], [k * 11, shY + 36], [k * 2, shY + 36]]), css('#f3ecdc'));
  } });
  if (C.ruff) part(scallop(0, shY - 8, 44, 12, 13, 0.36), '#f3efe4', '#c9c4b8', 44, { sw: 4 * s });
  if (C.scarf) part(scallop(0, shY - 2, 30, 14, 7, 0.5), C.scarf, '#c9c4b8', 45, { sw: 3 * s });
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
  // head: its own little frame so it can tilt on the neck; children have bigger heads (hs)
  const hs = C.hs || 1, mh = mmul(m, mat(0, shY - 14, o.tilt ?? 0, hs)), TH = p => xf(p, mh);
  const hp = (pts, base, sh, seed, ex) => cels(g, TH(pts), Object.assign({ base, sh, sw: 7 * s, L, line: P.ink, lw: LW, seed }, ex));
  const wild = C.wild || 0, wg = C.wig || 0;
  if (wg) { hp(scallop(0, -70, 58 + 6 * wg, 96, 10, 0.92), C.hair, C.hairSh, 59, { sw: 9 * s }); for (const k of [-1, 1]) for (const [yy, rr] of [[-22, 25], [8, 24], [36, 21]]) hp(scallop(k * (50 + 3 * wg), yy, rr * (0.8 + 0.25 * wg), 97 + yy + k, 7), C.hair, C.hairSh, 58 + k + yy, { sw: 5 * s }); }
  if (wild && !C.bald) hp(scallop(0, -66, 54 + 15 * wild, 91, 9, 0.96), C.hair, C.hairSh, 60, { sw: 10 * s });
  if (C.bun) hp(ring(-4, -116, 23, 20), C.hair, C.hairSh, 61);
  for (const k of [-1, 1]) hp(ring(k * 44, -47, 9, 13, 12), C.skin, C.skinSh, 62 + k, { sw: 2 * s });
  hp(ring(0, -52, 44, 50, 30), C.skin, C.skinSh, 64, { sw: 9 * s });
  if (C.cap) hp(catmull([[-46, -74], [-40, -104], [0, -116], [40, -104], [46, -74], [0, -84]], true, 5), C.cap, mixv(C.cap, '#6a6258', 0.35), 65, { sw: 5 * s });
  else if (wild < 0.5) hp(rough(catmull([[-47, -56], [-45, -92], [-18, -108], [14, -108], [43, -94], [47, -56], [36, -80], [8, -89], [-22, -85], [-39, -70]], true, 4), 1.4, 7, 6), C.hair, C.hairSh, 66, { sw: 5 * s });
  else { hp(scallop(-52, -84 + (C.bald ? 36 : 0), 20 + 8 * wild, 93, 7), C.hair, C.hairSh, 67, { sw: 5 * s }); hp(scallop(52, -84 + (C.bald ? 36 : 0), 20 + 8 * wild, 94, 7), C.hair, C.hairSh, 68, { sw: 5 * s }); if (!C.bald) hp(scallop(2, -103, 26 + 5 * wild, 95, 8, 0.55), C.hair, C.hairSh, 69, { sw: 4 * s }); }
  const lk = o.look || [0, 0], ex = lk[0] * 4.5, ey = lk[1] * 3.5, by = -(o.brow ?? 0) * 6;
  if (C.beard) { const b = C.beard; hp(catmull([[-45, -44], [-38, -14], [-20, 2 + 16 * b], [0, 6 + 26 * b], [20, 2 + 16 * b], [38, -14], [45, -44], [30, -30], [12, -31], [0, -29], [-12, -31], [-30, -30]], true, 4), C.hair, C.hairSh, 81, { sw: 5 * s }); }
  for (const k of [-1, 1]) {
    if (o.blink) seam(g, TH([[k * 17 - 7 + ex, -54 + ey], [k * 17 + ex, -51 + ey], [k * 17 + 7 + ex, -54 + ey]]), 2.6 * s, P.ink, 70 + k);
    else fillPts(g, TH(ring(k * 17 + ex, -54 + ey, 4.8, 6.4 + (o.brow ?? 0), 12)), css(P.ink));
    seam(g, TH([[k * 17 - 10, -68 + by + k * (o.worry ?? 0) * 4], [k * 17, -72 + by], [k * 17 + 10, -68 + by - k * (o.worry ?? 0) * 4]]), 2.8 * s, css(C.hairSh), 72 + k);
    if (C.glasses) inkLoop(g, TH(ring(k * 17, -54, 13, 13, 18)), 2.2 * s, { col: P.ink, seed: 74 + k });
  }
  if (C.glasses) seam(g, TH([[-4, -56], [0, -58], [4, -56]]), 2.2 * s, P.ink, 76);
  seam(g, TH([[3, -48], [9, -38], [2, -35]]), 2.2 * s, css(C.skinSh), 77);
  const sm = o.smile ?? 0.4, op = o.mouth ?? 0, myy = C.plain ? -22 : -15, mcol = C.beard ? css(C.hairSh) : (C.dress && C.bun ? '#a8484a' : P.ink);
  if (op > 0.05) fillPts(g, TH(ring(0, myy, 7.5, 2 + 6 * op, 12)), '#5a2a26');
  else seam(g, TH([[-10, myy - 1 - 4 * sm], [0, myy + 1], [10, myy - 1 - 4 * sm]]), 2.6 * s, mcol, 78);
  if (!C.plain) hp(rib(catmull([[-25, -23], [-11, -31], [0, -30], [11, -31], [25, -23]], false, 4), 15 + 3 * wild, 0.3, 0.3), C.hair, C.hairSh, 80, { sw: 3 * s });
  hands.head = TH([[0, -52]])[0]; hands.top = TH([[0, -(C.bun ? 140 : 118)]])[0];
  return hands;
}
// the two leads. age: 'kid' | 'grown' | 'old'. Children are drawn at 0.62 of the grown size.
function leadP(g, who, age, x, y, s, o = {}) { return person(g, x, y, s * (age === 'kid' ? 0.66 : 1), Object.assign({ col: lead(who, age) }, o)); }
