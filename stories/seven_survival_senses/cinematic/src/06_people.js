// ---------- the cast of "Seven Survival Senses": a walker in a rust coat, her friends, a wood mouse, a dark bird and an audience. All original designs. ----------
// Every figure is one drawing driven by a pose, so proportions never drift between shots. Local units, feet at (0, 0), y up is negative.
const CUE = B.cues;
const LIGHT = { lx: -0.55, ly: -0.83 };
const LN = s => Math.max(0, (B.narration || []).findIndex(n => n.text.startsWith(s)));     // a spoken line, found by how it starts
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
const windAt = (t, x = 0) => 0.5 * Math.sin(t * 0.9 - x * 0.004) + 0.3 * n1(t * 0.5 + x * 0.002, 3);
function txt(g, s, x, y, size, col, a = 1, o = {}) {
  if (a <= 0) return; g.save(); g.font = `${o.italic ? 'italic ' : ''}${o.weight || 600} ${size}px ${o.font || 'Georgia, "Times New Roman", serif'}`; g.textAlign = o.align || 'center'; g.textBaseline = 'middle';
  if (o.rot) { g.translate(x, y); g.rotate(o.rot); x = 0; y = 0; }
  g.fillStyle = css(col, a); g.fillText(s, x, y); g.restore();
}
function glowDot(g, x, y, R, col, a) { if (a <= 0 || R <= 0) return; const k = g.createRadialGradient(x, y, 0, x, y, R); k.addColorStop(0, css(col, a)); k.addColorStop(1, css(col, 0)); g.fillStyle = k; g.beginPath(); g.arc(x, y, R, 0, TAU); g.fill(); }

// ---- the walker: a grown woman in a rust coat and a cream scarf, dark hair in a bun, a teal satchel. Front view.
// o: sit 0..1, bob, lean, tilt, look [x, y], blink, eyes 'closed', brow, smile, mouth, lift 0..1 (one foot off the ground), wind, t, armL/armR angles or reachL/reachR points,
//    front (arms drawn over the head, for a hand at the face), pal (other colours make other people), hair 'bun' | 'short' | 'long', bag, scarf
const WK = { coat: '#c8553a', coatSh: '#983a28', scarf: '#f3e6c4', scarfSh: '#d2c097', trs: '#3d5a58', trsSh: '#2a403f', boot: '#5a3a2a', bootSh: '#3a241a', skin: '#eec3a0', skinSh: '#cf9c7a', hair: '#33221c', hairSh: '#1e1310', bag: '#4f8f8a', bagSh: '#346662', cheek: '#e89a84' };
function walker(g, x, y, s, o = {}) {
  const f = o.flip ? -1 : 1, m = mat(x, y, o.lean ?? 0, s * f, s), T = p => xf(p, m), LW = Math.max(1.1, 2.4 * s), L = o.L || LIGHT, C = o.pal ? Object.assign({}, WK, o.pal) : WK, line = o.line || P.ink;
  const part = (pts, base, sh, seed, ex) => cels(g, T(pts), Object.assign({ base, sh, sw: 6 * s, L, line, lw: LW, seed }, ex));
  const sit = o.sit ?? 0, bob = o.bob ?? 0, hipY = lerp(-150, -96, sit) + bob, shY = hipY - 112, lift = o.lift ?? 0;
  for (const k of [-1, 1]) {
    const up = k > 0 ? lift : 0;
    const knee = [lerp(k * 19, k * 30, sit) + up * 22, lerp(hipY + 72, hipY + 12, sit) - up * 14], foot = [lerp(k * 21, k * 33, sit) + up * 4, -8 - up * 64];
    part(capsule([k * 17, hipY + 4], knee, 34, 28), C.trs, C.trsSh, 20 + k);
    part(capsule(knee, foot, 27, 21), C.trs, C.trsSh, 22 + k);
    part(ring(foot[0] + k * 5, foot[1] + 4, 18, 11, 14), C.boot, C.bootSh, 24 + k, { sw: 3 * s });
  }
  const hem = lerp(hipY + 38, hipY + 22, sit);
  part(catmull([[-37, shY + 2], [37, shY + 2], [45, shY + 62], [42, hem], [-42, hem], [-45, shY + 62]], true, 5), C.coat, C.coatSh, 40, { sw: 9 * s, after: gg => {
    seam(gg, T([[0, shY + 30], [1, hem - 4]]), 2.2 * s, css(C.coatSh), 41); for (let i = 0; i < 3; i++) fillPts(gg, T(ring(8, shY + 52 + i * 26, 3.2, 3.2, 8)), css(C.coatSh));
    if (o.bag !== false) ink(gg, T([[-34, shY + 6], [0, shY + 60], [40, hipY + 4]]), 7 * s, { col: css(C.bagSh), t0: 0.02, t1: 0.02, min: 0.9 });
  } });
  if (o.bag !== false) part(rough(rectP(28, hipY - 6, 62, hipY + 30), 1, 4, 8), C.bag, C.bagSh, 44, { sw: 4 * s });
  const toLocal = p => [(p[0] - x) / (s * f), (p[1] - y) / s], out = {};
  const arms = () => {
  for (const side of [-1, 1]) {
    const key = side < 0 ? 'L' : 'R', sh = [side * 40, shY + 14], reach = o['reach' + key];
    const a = reach ? ik(sh, toLocal(reach), 62, 58, side * (o['bend' + key] ?? 1)) : (o['arm' + key] || (side < 0 ? [1.72, 1.62] : [1.42, 1.52]));
    const el = pol(sh, a[0], 62), hd = pol(el, a[1], 58);
    part(capsule(sh, el, 25, 21), C.coat, C.coatSh, 30 + side); part(capsule(el, hd, 21, 17), C.coat, C.coatSh, 33 + side);
    part(ring(hd[0], hd[1], 10.5), C.skin, C.skinSh, 36 + side, { sw: 3 * s });
    out[key] = T([hd])[0];
  }
  };
  if (!o.front) arms();
  part(capsule([0, shY - 16], [0, shY + 6], 19, 19), C.skin, C.skinSh, 28, { sw: 3 * s });
  if (o.scarf !== false) {
    const w = o.wind ?? 0.3, wt = o.t ?? 0, tail = []; for (let i = 0; i <= 6; i++) tail.push([14 + i * (5 + 13 * w) + i * 1.6 * Math.sin(wt * 3.1 - i * 0.9), shY + 6 + i * (15 - 5 * Math.abs(w)) + i * 0.8 * Math.cos(wt * 2.3 - i * 0.7)]);
    part(rib(catmull(tail, false, 4), 17, 0.05, 0.25), C.scarf, C.scarfSh, 46, { sw: 3 * s }); part(ring(0, shY + 3, 29, 14, 18), C.scarf, C.scarfSh, 47, { sw: 4 * s });
  }
  const mh = mmul(m, mat(0, shY - 16, o.tilt ?? 0)), TH = p => xf(p, mh), hp = (pts, base, sh, seed, ex) => cels(g, TH(pts), Object.assign({ base, sh, sw: 6 * s, L, line, lw: LW, seed }, ex));
  const hs = o.hair || 'bun';
  if (hs === 'long') hp(catmull([[-38, -60], [-45, -10], [-40, 24], [-20, 28], [20, 28], [40, 24], [45, -10], [38, -60], [0, -82]], true, 5), C.hair, C.hairSh, 58);
  if (hs === 'bun') hp(ring(4, -88, 17, 15, 16), C.hair, C.hairSh, 59, { sw: 3 * s });
  hp(ring(0, -44, 38, 40, 26), C.hair, C.hairSh, 60);
  for (const k of [-1, 1]) hp(ring(k * 33, -34, 6, 9, 10), C.skin, C.skinSh, 62 + k, { sw: 2 * s });
  hp(ring(0, -38, 32, 36, 28), C.skin, C.skinSh, 64, { sw: 7 * s });
  hp(rough(catmull([[-33, -40], [-33, -66], [-14, -79], [12, -78], [32, -64], [33, -38], [24, -58], [6, -65], [-12, -59], [-25, -54]], true, 4), 0.8, 7, 5), C.hair, C.hairSh, 66, { sw: 3 * s });
  if (o.beard) hp(catmull([[-30, -24], [-22, -2], [0, 6], [22, -2], [30, -24], [14, -10], [0, -8], [-14, -10]], true, 4), C.hair, C.hairSh, 67, { sw: 3 * s });
  const lk = o.look || [0, 0], ex = lk[0] * 3.5, ey = lk[1] * 2.5, by = -(o.brow ?? 0) * 4, closed = o.blink || o.eyes === 'closed';
  for (const k of [-1, 1]) {
    const c = TH([[k * 19, -22]])[0]; g.fillStyle = css(C.cheek, 0.4); g.beginPath(); g.ellipse(c[0], c[1], 8 * s, 5 * s, 0, 0, TAU); g.fill();
    if (closed) seam(g, TH([[k * 13 - 6, -38], [k * 13, -35], [k * 13 + 6, -38]]), 2.4 * s, line, 70 + k);
    else { fillPts(g, TH(ring(k * 13 + ex, -38 + ey, 4.2, 5.4 + (o.brow ?? 0), 12)), '#2a1a14'); fillPts(g, TH(ring(k * 13 + ex - 1.3, -39.6 + ey, 1.3, 1.5, 6)), '#fff8ec'); }
    seam(g, TH([[k * 13 - 7, -49 + by], [k * 13, -51.5 + by], [k * 13 + 7, -49 + by]]), 2.2 * s, css(C.hair), 72 + k);
  }
  seam(g, TH([[1, -33], [4, -26], [0, -24]]), 1.8 * s, css(C.skinSh), 76);
  const sm = o.smile ?? 0.4, op = o.mouth ?? 0;
  if (op > 0.05) fillPts(g, TH(ring(0, -14, 6 + 2 * sm, 1.5 + 5 * op, 12)), '#7a2f2a'); else if (!o.beard) seam(g, TH([[-8, -15 - 3 * sm], [0, -12.5 + 1.5 * sm], [8, -15 - 3 * sm]]), 2.2 * s, line, 78);
  if (o.front) arms();
  return Object.assign(out, { head: TH([[0, -38]])[0], top: TH([[0, -100]])[0], earL: TH([[-37, -34]])[0], nose: TH([[4, -26]])[0], mouthP: TH([[0, -14]])[0], brow: TH([[22, -58]])[0], chest: T([[0, shY + 44]])[0] });
}
// the walker from behind, for looking over her shoulder. o: raise 0..1 (camera up to her eye), tilt, wind, t
function walkerBack(g, x, y, s, o = {}) {
  const m = mat(x, y, o.lean ?? 0, s, s), T = p => xf(p, m), LW = Math.max(1.1, 2.4 * s), L = o.L || LIGHT, C = WK, line = o.line || P.ink, up = o.raise ?? 0, hipY = -150, shY = -262;
  const part = (pts, base, sh, seed, ex) => cels(g, T(pts), Object.assign({ base, sh, sw: 6 * s, L, line, lw: LW, seed }, ex));
  part(catmull([[-39, shY + 2], [39, shY + 2], [47, shY + 62], [44, hipY + 60], [-44, hipY + 60], [-47, shY + 62]], true, 5), C.coat, C.coatSh, 40, { sw: 9 * s, after: gg => {
    seam(gg, T([[0, shY + 40], [0, hipY + 56]]), 2.2 * s, css(C.coatSh), 41); ink(gg, T([[34, shY + 6], [0, shY + 60], [-40, hipY + 4]]), 7 * s, { col: css(C.bagSh), t0: 0.02, t1: 0.02, min: 0.9 }); } });
  part(rough(rectP(-64, hipY - 6, -30, hipY + 30), 1, 4, 8), C.bag, C.bagSh, 44, { sw: 4 * s });
  for (const side of [-1, 1]) {
    const sh = [side * 42, shY + 14], el = lerp3([side * 54, shY + 76], [side * 72, shY + 22], up), hd = lerp3([side * 46, shY + 132], [side * 26, shY - 34], up);
    part(capsule(sh, el, 25, 21), C.coat, C.coatSh, 30 + side); part(capsule(el, hd, 21, 17), C.coat, C.coatSh, 33 + side);
    part(ring(hd[0], hd[1], 10.5), C.skin, C.skinSh, 36 + side, { sw: 3 * s });
  }
  part(capsule([0, shY - 16], [0, shY + 6], 19, 19), C.skin, C.skinSh, 28, { sw: 3 * s });
  const w = o.wind ?? 0.2, wt = o.t ?? 0, tail = []; for (let i = 0; i <= 6; i++) tail.push([-8 + i * 7 * w + i * 1.4 * Math.sin(wt * 3.1 - i * 0.9), shY + 6 + i * 15]);
  part(rib(catmull(tail, false, 4), 18, 0.05, 0.25), C.scarf, C.scarfSh, 46, { sw: 3 * s }); part(ring(0, shY + 3, 30, 14, 18), C.scarf, C.scarfSh, 47, { sw: 4 * s });
  const mh = mmul(m, mat(0, shY - 16, o.tilt ?? 0)), TH = p => xf(p, mh), hp = (pts, base, sh, seed, ex) => cels(g, TH(pts), Object.assign({ base, sh, sw: 6 * s, L, line, lw: LW, seed }, ex));
  if (up > 0.6) hp(rough(rectP(-54, -62, 54, -22), 0.8, 3, 6), '#3a3a40', '#22222a', 57, { sw: 3 * s });
  for (const k of [-1, 1]) hp(ring(k * 34, -32, 6, 9, 10), C.skin, C.skinSh, 62 + k, { sw: 2 * s });
  hp(ring(4, -88, 17, 15, 16), C.hair, C.hairSh, 59, { sw: 3 * s });
  hp(ring(0, -42, 37, 40, 26), C.hair, C.hairSh, 60, { sw: 8 * s, after: gg => { for (let i = -2; i <= 2; i++) seam(gg, TH([[i * 12, -8], [i * 9, -44], [4 + i * 3, -76]]), 1.8 * s, css(C.hairSh), 80 + i, 0.8); } });
  return { head: TH([[0, -42]])[0] };
}
// a seat in the dark from behind: shoulders and a head, lit along the top by the screen
const AUD = [['#3a2c34', '#241a22'], ['#2c3440', '#1a2028'], ['#40342c', '#28201a'], ['#34383a', '#1e2224']];
function backHead(g, x, y, s, i, o = {}) {
  const T = p => xf(p, mat(x, y, o.lean ?? 0, s)), [c, sh] = AUD[i % 4], L = { lx: 0.1, ly: -1 }, rim = '#c9c2b0', kind = i % 3, hair = ['#1c1416', '#3a2a22', '#55504c', '#241c26'][(i * 7 + 1) % 4];
  const part = (pts, base, shd, seed, ex) => cels(g, T(pts), Object.assign({ base, sh: shd, sw: 5 * s, L, line: P.inkCool, lw: 2.2 * s, seed, rim, rw: 3.5 * s, rimA: 0.55 }, ex));
  part(catmull([[-92, 10], [-84, -52], [-40, -80], [40, -80], [84, -52], [92, 10]], true, 6), c, sh, 3 + i);
  part(capsule([0, -96], [0, -70], 30, 34), '#7a5e50', '#5a4238', 5, { rw: 0 });
  if (kind === 2) part(catmull([[-44, -150], [-50, -96], [-40, -62], [40, -62], [50, -96], [44, -150], [0, -172]], true, 5), hair, mixv(hair, '#000000', 0.4), 6 + i);
  part(ring(0, -128, 37, 41, 24), kind === 1 ? '#7a5e50' : hair, kind === 1 ? '#5a4238' : mixv(hair, '#000000', 0.4), 7 + i);
  if (kind === 1) part(catmull([[-38, -124], [-36, -158], [0, -172], [36, -158], [38, -124], [0, -134]], true, 5), hair, mixv(hair, '#000000', 0.4), 8 + i);
  if (kind === 0 && i % 2) part(ring(0, -176, 16, 14, 14), hair, mixv(hair, '#000000', 0.4), 9 + i);
  return T([[0, -178]])[0];
}

// ---- the wood mouse, in profile facing right. o: ear 0..1 (pricked), crouch 0..1, hop (pixels off the ground), nib 0..1 (head down to eat), tail, flip, blink
const MS = { fur: '#a88a6a', furSh: '#7d6249', belly: '#eadcc4', ear: '#e3a898', nose: '#d9806e', eye: '#1c1412' };
function mouse(g, x, y, s, o = {}) {
  const f = o.flip ? -1 : 1, cr = o.crouch ?? 0, m = mat(x, y - (o.hop ?? 0), 0, s * f, s * (1 - 0.16 * cr)), T = p => xf(p, m), L = o.L || LIGHT, C = MS, LW = Math.max(1.1, 2.4 * s);
  const part = (pts, base, sh, seed, ex) => cels(g, T(pts), Object.assign({ base, sh, sw: 5 * s, L, line: P.ink, lw: LW, seed }, ex));
  const tw = o.tail ?? 0; part(rib(catmull([[-40, -16], [-72, -8], [-100, -22 - 10 * tw], [-122, -52 - 22 * tw]], false, 6), 9, 0.02, 0.9), C.ear, '#c08878', 10, { sw: 2 * s });
  for (const fx of [-22, 26]) part(ring(fx, -3, 11, 5, 10), C.belly, '#cdbfa4', 12 + fx, { sw: 2 * s });
  part(ring(0, -28, 46, 27, 24), C.fur, C.furSh, 14, { sw: 8 * s, after: gg => fillPts(gg, T(ring(6, -10, 34, 12, 16)), css(C.belly)) });
  const nib = o.nib ?? 0, mh = mmul(m, mat(40, -34, 0.5 * nib - 0.12 * (o.ear ?? 0))), TH = p => xf(p, mh), hp = (pts, base, sh, seed, ex) => cels(g, TH(pts), Object.assign({ base, sh, sw: 5 * s, L, line: P.ink, lw: LW, seed }, ex));
  const e = o.ear ?? 0.5;
  hp(ring(-6, -22 - 6 * e, 12, 14 + 4 * e, 14), C.furSh, C.furSh, 28, { sw: 0 });
  hp(catmull([[-14, -14], [0, -24], [24, -18], [48, -4], [26, 12], [0, 14], [-12, 6]], true, 6), C.fur, C.furSh, 30, { sw: 5 * s });
  hp(ring(6, -24 - 8 * e, 13, 15 + 5 * e, 16), C.fur, C.furSh, 32, { sw: 3 * s, after: gg => fillPts(gg, TH(ring(7, -24 - 8 * e, 8, 10 + 4 * e, 12)), css(C.ear)) });
  fillPts(g, TH(ring(47, -4, 4.5, 4, 8)), C.nose);
  if (o.blink) seam(g, TH([[16, -8], [21, -5], [26, -8]]), 2.2 * s, P.ink, 70); else { fillPts(g, TH(ring(21, -7, 4.6, 5.2, 10)), C.eye); fillPts(g, TH(ring(19.6, -8.6, 1.4, 1.5, 6)), '#fff8ec'); }
  for (let i = 0; i < 3; i++) seam(g, TH([[40, 0], [54, 4 + i * 5], [66, 2 + i * 9]]), 1.3 * s, css('#4a3a30'), 80 + i, 0.6);
  return { head: TH([[14, -4]])[0], nose: TH([[48, -4]])[0] };
}
// ---- the bird: a dark thrush with a red bill, perched, in profile facing left. o: wing 0..1 (lifted), hop, turn (head tips up), flip
const BD = { body: '#1d1a24', bodySh: '#0e0c12', rim: '#4a4658', bill: '#d9553f' };
function bird(g, x, y, s, o = {}) {
  const f = o.flip ? -1 : 1, m = mat(x, y - (o.hop ?? 0), o.lean ?? 0, s * f, s), T = p => xf(p, m), L = o.L || LIGHT, C = o.pal || BD, line = o.line || '#0a090d', LW = Math.max(1, 2.2 * s);
  const part = (pts, base, sh, seed, ex) => cels(g, T(pts), Object.assign({ base, sh, sw: 4 * s, L, line, lw: LW, seed, rim: C.rim, rw: 2.5 * s, rimA: 0.8 }, ex));
  for (const fx of [-12, 2]) ink(g, T([[fx, -18], [fx - 2, -4], [fx - 8, 2]]), 3.5 * s, { col: '#3a2a22', t0: 0.05, t1: 0.2 });
  part(catmull([[-12, -10], [-40, -30], [-46, -62], [-30, -84], [-8, -80], [14, -56], [40, -22], [74, 8], [62, 16], [22, 0]], true, 6), C.body, C.bodySh, 10);
  const w = o.wing ?? 0; part(xf(catmull([[-6, -6], [22, 6], [54, 40], [22, 34], [0, 18]], true, 6), mat(-18, -56, -1.3 * w, 1, 1 + 0.5 * w)), C.body, C.bodySh, 12);
  const mh = mmul(m, mat(-30, -70, -(o.turn ?? 0) * 0.35)), TH = p => xf(p, mh);
  cels(g, TH([[-16, -14], [-46, -5], [-16, 2]]), { base: C.bill, sh: '#a53c2c', sw: 2 * s, L, line, lw: LW * 0.8, seed: 5 });
  cels(g, TH(ring(-4, -8, 20, 19, 18)), { base: C.body, sh: C.bodySh, sw: 4 * s, L, line, lw: LW, seed: 14, rim: C.rim, rw: 2.5 * s, rimA: 0.8 });
  fillPts(g, TH(ring(-11, -12, 3.6, 3.6, 10)), '#e8b13a'); fillPts(g, TH(ring(-11, -12, 1.8, 1.8, 8)), '#0a090d');
  return { head: TH([[-4, -8]])[0] };
}
