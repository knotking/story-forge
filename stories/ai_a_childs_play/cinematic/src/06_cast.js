// ---------- the cast of "A Child's Play": a toddler, a small robot, a chihuahua and a koala. All original designs. ----------
// Every character is one drawing driven by a pose, so proportions never drift between shots. Local units, feet at (0, 0), y up is negative.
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
const blinkAt = (t, seed = 0) => ((t + hash(seed, 5) * 3) % 3.4) < 0.17;
function txt(g, s, x, y, size, col, a = 1, o = {}) {
  if (a <= 0) return; g.save(); g.font = `${o.italic ? 'italic ' : ''}${o.weight || 600} ${size}px ${o.font || 'Georgia, "Times New Roman", serif'}`; g.textAlign = o.align || 'center'; g.textBaseline = 'middle';
  if (o.rot) { g.translate(x, y); g.rotate(o.rot); x = 0; y = 0; }
  g.fillStyle = css(col, a); g.fillText(s, x, y); g.restore();
}
function glowDot(g, x, y, R, col, a) { if (a <= 0 || R <= 0) return; const k = g.createRadialGradient(x, y, 0, x, y, R); k.addColorStop(0, css(col, a)); k.addColorStop(1, css(col, 0)); g.fillStyle = k; g.beginPath(); g.arc(x, y, R, 0, TAU); g.fill(); }

// ---- the child: a toddler in a mustard romper with two small pigtails. o: sit 0..1, bob, lean, tilt, look, blink, brow, worry, smile, mouth, armL/armR or reachL/reachR
const KID = { suit: '#e8b13a', suitSh: '#c18626', patch: '#e2674a', skin: '#f4d0b0', skinSh: '#dca988', hair: '#4a2f24', hairSh: '#2c1a13', cheek: '#ee9c8a', sock: '#f6f0e2', sockSh: '#cfc6b2' };
function kid(g, x, y, s, o = {}) {
  const f = o.flip ? -1 : 1, m = mat(x, y, o.lean ?? 0, s * f, s), T = p => xf(p, m), LW = Math.max(1.2, 2.6 * s), L = o.L || LIGHT, C = KID, line = o.line || P.ink;
  const part = (pts, base, sh, seed, ex) => cels(g, T(pts), Object.assign({ base, sh, sw: 7 * s, L, line, lw: LW, seed }, ex));
  const sit = o.sit ?? 0, bob = o.bob ?? 0, hipY = lerp(-80, -34, sit) + bob, shY = hipY - 74;
  for (const k of [-1, 1]) {
    const foot = [lerp(k * 22 + k * (o.stride ?? 0) * 24, k * 70, sit), lerp(-10, -16, sit)];
    part(capsule([k * 22, hipY], foot, 44, 32), C.suit, C.suitSh, 20 + k);
    part(ring(foot[0] + lerp(5, k * 10, sit), foot[1] + lerp(3, -6, sit), lerp(20, 17, sit), lerp(11, 21, sit), 16), C.sock, C.sockSh, 24 + k, { sw: 3 * s });
  }
  part(catmull([[-34, shY], [34, shY], [50, hipY - 24], [46, hipY + 14], [-46, hipY + 14], [-50, hipY - 24]], true, 5), C.suit, C.suitSh, 40, { sw: 10 * s, after: gg => fillPts(gg, T(scallop(0, shY + 46, 17, 5, 5, 1)), css(C.patch)) });
  const toLocal = p => [(p[0] - x) / (s * f), (p[1] - y) / s], hands = {};
  for (const side of [-1, 1]) {
    const key = side < 0 ? 'L' : 'R', sh = [side * 36, shY + 12], reach = o['reach' + key];
    const a = reach ? ik(sh, toLocal(reach), 44, 40, side * (o['bend' + key] ?? 1)) : (o['arm' + key] || (side < 0 ? [1.95, 1.8] : [1.2, 1.35]));
    const el = pol(sh, a[0], 44), hd = pol(el, a[1], 40);
    part(capsule(sh, el, 30, 25), C.suit, C.suitSh, 30 + side); part(capsule(el, hd, 25, 21), C.suit, C.suitSh, 33 + side);
    part(ring(hd[0], hd[1], 13), C.skin, C.skinSh, 36 + side, { sw: 3 * s });
    hands[key] = T([hd])[0];
  }
  const mh = mmul(m, mat(0, shY + 4, o.tilt ?? 0)), TH = p => xf(p, mh), hp = (pts, base, sh, seed, ex) => cels(g, TH(pts), Object.assign({ base, sh, sw: 8 * s, L, line, lw: LW, seed }, ex));
  for (const k of [-1, 1]) hp(scallop(k * 66, -106, 24, 60 + k, 6, 1), C.hair, C.hairSh, 60 + k, { sw: 5 * s });
  for (const k of [-1, 1]) hp(ring(k * 62, -52, 10, 14, 12), C.skin, C.skinSh, 62 + k, { sw: 2 * s });
  hp(ring(0, -60, 64, 60, 30), C.skin, C.skinSh, 64, { sw: 10 * s });
  hp(rough(catmull([[-65, -62], [-62, -100], [-32, -122], [8, -124], [44, -112], [65, -66], [50, -90], [22, -100], [-4, -92], [-30, -98], [-52, -84]], true, 4), 1.2, 7, 6), C.hair, C.hairSh, 66, { sw: 5 * s });
  const lk = o.look || [0, 0], ex = lk[0] * 5, ey = lk[1] * 4, by = -(o.brow ?? 0) * 6;
  for (const k of [-1, 1]) {
    const c = TH([[k * 40, -36]])[0]; g.fillStyle = css(C.cheek, 0.5); g.beginPath(); g.ellipse(c[0], c[1], 13 * s, 8 * s, 0, 0, TAU); g.fill();
    if (o.blink) seam(g, TH([[k * 24 - 9 + ex, -58 + ey], [k * 24 + ex, -54 + ey], [k * 24 + 9 + ex, -58 + ey]]), 2.8 * s, line, 70 + k);
    else { fillPts(g, TH(ring(k * 24 + ex, -58 + ey, 7.5, 9.5 + (o.brow ?? 0) * 1.5, 14)), '#2a1a14'); fillPts(g, TH(ring(k * 24 + ex - 2.5, -61 + ey, 2.3, 2.6, 8)), '#fff8ec'); }
    seam(g, TH([[k * 24 - 10, -77 + by + k * (o.worry ?? 0) * 4], [k * 24, -81 + by], [k * 24 + 10, -77 + by - k * (o.worry ?? 0) * 4]]), 2.6 * s, css(C.hair), 72 + k);
  }
  const sm = o.smile ?? 0.5, op = o.mouth ?? 0;
  if (op > 0.05) fillPts(g, TH(ring(0, -26, 8 + 3 * sm, 2 + 8 * op, 12)), '#7a2f2a');
  else seam(g, TH([[-11, -29 - 4 * sm], [0, -25 + 2 * sm], [11, -29 - 4 * sm]]), 2.6 * s, line, 78);
  hands.head = TH([[0, -60]])[0]; hands.top = TH([[0, -135]])[0]; hands.mouth = TH([[0, -26]])[0];
  return hands;
}

// ---- the robot: small, rounded, sea-green tin with coral mittens and an aerial. o: sit, bob, lean, tilt, look, eye 'open' | 'closed' | 'happy', eyeCol, droop 0..1, glow 0..1, worry, mouth, arms as for kid
const BOT = { body: '#9cc0c4', bodySh: '#6b9298', dark: '#46555e', darkSh: '#2f3a42', face: '#27343c', eye: '#ffd36a', hand: '#e2674a', handSh: '#b34a32', rim: '#e4f4f2' };
function robot(g, x, y, s, o = {}) {
  const f = o.flip ? -1 : 1, m = mat(x, y, o.lean ?? 0, s * f, s), T = p => xf(p, m), LW = Math.max(1.2, 2.6 * s), L = o.L || LIGHT, C = BOT, line = o.line || P.ink;
  const part = (pts, base, sh, seed, ex) => cels(g, T(pts), Object.assign({ base, sh, sw: 7 * s, L, line, lw: LW, seed }, ex));
  const sit = o.sit ?? 0, bob = o.bob ?? 0, hipY = lerp(-72, -30, sit) + bob, shY = hipY - 118;
  for (const k of [-1, 1]) {
    const fx = lerp(k * 30, k * 80, sit);
    part(capsule([k * 28, hipY], [fx, -14], 26, 24), C.dark, C.darkSh, 20 + k);
    part(rough(catmull([[fx - 27, 0], [fx - 24, -22], [fx + 24, -22], [fx + 27, 0]], true, 4), 0.8, 3, 8), C.body, C.bodySh, 24 + k, { sw: 4 * s });
  }
  part(catmull([[-56, shY], [56, shY], [66, shY + 60], [58, hipY + 4], [-58, hipY + 4], [-66, shY + 60]], true, 5), C.body, C.bodySh, 40, { sw: 12 * s, rim: C.rim, rw: 3 * s, after: gg => {
    fillPts(gg, T(ring(-22, shY + 52, 18)), css(C.face)); fillPts(gg, T(ring(-22, shY + 52, 10)), css(mixv(C.hand, '#ffd36a', o.glow ?? 0)));
    for (let i = 0; i < 3; i++) fillPts(gg, T(ring(16 + i * 14, shY + 44, 4.2, 4.2, 8)), css(C.dark));
    seam(gg, T([[8, shY + 64], [48, shY + 64]]), 2.4 * s, css(C.bodySh), 41);
  } });
  const toLocal = p => [(p[0] - x) / (s * f), (p[1] - y) / s], hands = {};
  for (const side of [-1, 1]) {
    const key = side < 0 ? 'L' : 'R', sh = [side * 62, shY + 18], reach = o['reach' + key];
    const a = reach ? ik(sh, toLocal(reach), 58, 52, side * (o['bend' + key] ?? 1)) : (o['arm' + key] || (side < 0 ? [1.8, 1.7] : [1.34, 1.44]));
    const el = pol(sh, a[0], 58), hd = pol(el, a[1], 52);
    part(capsule(sh, el, 22, 20), C.dark, C.darkSh, 30 + side); part(capsule(el, hd, 20, 18), C.dark, C.darkSh, 33 + side);
    part(ring(hd[0], hd[1], 17), C.hand, C.handSh, 36 + side, { sw: 4 * s });
    hands[key] = T([hd])[0];
  }
  part(capsule([0, shY - 14], [0, shY + 4], 28, 28), C.dark, C.darkSh, 28, { sw: 3 * s });
  const mh = mmul(m, mat(0, shY - 8, o.tilt ?? 0)), TH = p => xf(p, mh), hp = (pts, base, sh, seed, ex) => cels(g, TH(pts), Object.assign({ base, sh, sw: 8 * s, L, line, lw: LW, seed }, ex));
  const dr = o.droop ?? 0, gl = o.glow ?? 0, tip = [dr * 34, -100 - 50 * (1 - 0.45 * dr)];
  ink(g, TH(catmull([[0, -96], [dr * 6, -124], tip], false, 6)), 7 * s, { col: css(C.dark), t0: 0.02, t1: 0.02, min: 0.85 });
  const tp = TH([tip])[0]; glowDot(g, tp[0], tp[1], 70 * s * gl, '#ffd98a', 0.7 * gl);
  hp(ring(tip[0], tip[1], 11), mixv(C.hand, '#ffe08a', gl), mixv(C.handSh, '#e0a84a', gl), 58, { sw: 3 * s });
  for (const k of [-1, 1]) hp(ring(k * 79, -52, 10, 19, 12), C.dark, C.darkSh, 62 + k, { sw: 2 * s });
  const ec = o.eyeCol || C.eye, lk = o.look || [0, 0], ex = lk[0] * 7, ey = lk[1] * 5, mode = o.blink ? 'closed' : (o.eye || 'open');
  hp(rough(catmull([[-70, -100], [70, -100], [78, -90], [78, -16], [70, -6], [-70, -6], [-78, -16], [-78, -90]], true, 3), 0.8, 5, 10), C.body, C.bodySh, 64, { sw: 10 * s, rim: C.rim, rw: 3 * s, after: gg => {
    fillPts(gg, TH(catmull([[-56, -86], [56, -86], [62, -78], [62, -28], [56, -20], [-56, -20], [-62, -28], [-62, -78]], true, 3)), css(C.face));
  } });
  for (const k of [-1, 1]) {
    const c = TH([[k * 28 + ex, -58 + ey]])[0], wy = k * (o.worry ?? 0) * 5;
    if (mode === 'open') { glowDot(g, c[0], c[1], 30 * s, ec, 0.45); fillPts(g, TH(ring(k * 28 + ex, -58 + ey, 13.5, 13.5 - Math.abs(wy) * 0.4, 18)), css(ec)); fillPts(g, TH(ring(k * 28 + ex * 1.3, -58 + ey * 1.3, 5.5, 5.5, 10)), css(mixv(ec, '#5a3a10', 0.75))); }
    else if (mode === 'happy') ink(g, TH(catmull([[k * 28 - 14, -52], [k * 28, -66], [k * 28 + 14, -52]], false, 6)), 7 * s, { col: css(ec), t0: 0.2, t1: 0.2, min: 0.4 });
    else ink(g, TH(catmull([[k * 28 - 14, -60], [k * 28, -53], [k * 28 + 14, -60]], false, 6)), 5.5 * s, { col: css(ec, 1), t0: 0.2, t1: 0.2, min: 0.4, a: 0.8 });
    if (o.worry) seam(g, TH([[k * 28 - 13, -80 - wy], [k * 28 + 13, -80 + wy]]), 3 * s, css(ec), 72 + k, 0.7);
  }
  const op = o.mouth ?? 0;
  if (op > 0.05) fillPts(g, TH(ring(0, -34, 9, 2 + 5 * op, 12)), css(ec)); else seam(g, TH([[-9, -34 - 3 * (o.smile ?? 0.3)], [0, -33 + 2 * (o.smile ?? 0.3)], [9, -34 - 3 * (o.smile ?? 0.3)]]), 3 * s, css(ec), 78, 0.85);
  hands.head = TH([[0, -52]])[0]; hands.top = tp;
  return hands;
}

// ---- the chihuahua, sitting, in profile facing right (flip to face left). o: wag -1..1, perk 0..1, bark 0..1, tilt, look, blink
const CHI = { fur: '#dcaa6c', furSh: '#b27f48', cream: '#f5e6c8', creamSh: '#d9c49c', ear: '#eaa898', nose: '#2e2220', collar: '#3f8f8a' };
function chi(g, x, y, s, o = {}) {
  const f = o.flip ? -1 : 1, m = mat(x, y, o.lean ?? 0, s * f, s), T = p => xf(p, m), LW = Math.max(1.2, 2.6 * s), L = o.L || LIGHT, C = CHI, line = o.line || P.ink;
  const part = (pts, base, sh, seed, ex) => cels(g, T(pts), Object.assign({ base, sh, sw: 6 * s, L, line, lw: LW, seed }, ex));
  const wag = o.wag ?? 0, perk = o.perk ?? 0, bark = o.bark ?? 0;
  part(rib(catmull([[-68, -36], [-98, -66], [-106 + wag * 16, -108], [-90 + wag * 32, -138]], false, 6), 17, 0.05, 0.9), C.fur, C.furSh, 10, { sw: 3 * s });
  part(capsule([38, -84], [46, -8], 17, 13), C.furSh, C.furSh, 12, { sw: 0 });
  part(catmull([[-80, -22], [-76, -78], [-36, -118], [22, -126], [48, -92], [40, -40], [-10, -8], [-50, -4]], true, 5), C.fur, C.furSh, 14, { sw: 9 * s, after: gg => fillPts(gg, T(catmull([[14, -122], [52, -98], [42, -44], [18, -62]], true, 5)), css(C.cream)) });
  part(ring(-46, -42, 38, 36, 20), C.fur, C.furSh, 16, { sw: 6 * s }); part(ring(-22, -9, 24, 10, 14), C.cream, C.creamSh, 17, { sw: 2 * s });
  part(capsule([24, -84], [30, -10], 18, 14), C.fur, C.furSh, 18); part(ring(34, -8, 15, 9, 12), C.cream, C.creamSh, 19, { sw: 2 * s });
  part(capsule([6, -124], [44, -104], 10, 10), C.collar, '#2c6662', 20, { sw: 2 * s });
  const mh = mmul(m, mat(26, -118, (o.tilt ?? 0) - 0.14 * bark)), TH = p => xf(p, mh), hp = (pts, base, sh, seed, ex) => cels(g, TH(pts), Object.assign({ base, sh, sw: 6 * s, L, line, lw: LW, seed }, ex));
  hp(catmull([[16, -56], [32, -128 - 12 * perk], [52, -60]], true, 6), C.furSh, C.furSh, 30, { sw: 0 });
  hp(catmull([[-24, -48], [-40 + 14 * perk, -124 - 12 * perk], [12, -64]], true, 6), C.fur, C.furSh, 31, { sw: 4 * s, after: gg => fillPts(gg, TH(catmull([[-16, -56], [-30 + 12 * perk, -106 - 10 * perk], [2, -66]], true, 6)), css(C.ear)) });
  if (bark > 0.05) fillPts(g, TH([[28, -16], [60, -18], [52, -14 + 16 * bark], [34, -8 + 10 * bark]]), '#7a2f2a');
  hp(ring(10, -36, 40, 36, 24), C.fur, C.furSh, 32, { sw: 7 * s });
  hp(ring(44, -25, 21, 15, 16), C.cream, C.creamSh, 33, { sw: 3 * s });
  fillPts(g, TH(ring(63, -30, 7, 5.5, 10)), C.nose);
  const lk = o.look || [0, 0];
  if (o.blink) seam(g, TH([[14, -46], [23, -42], [32, -46]]), 2.8 * s, line, 70);
  else { fillPts(g, TH(ring(24 + lk[0] * 3, -45 + lk[1] * 3, 8.5, 9.5, 14)), C.nose); fillPts(g, TH(ring(21 + lk[0] * 3, -48 + lk[1] * 3, 2.6, 2.8, 8)), '#fff8ec'); }
  fillPts(g, TH(ring(22, -60, 7, 3, 8)), css(C.cream, 0.9));
  return { head: TH([[10, -36]])[0], nose: TH([[66, -30]])[0], top: TH([[10, -130]])[0] };
}

// ---- the koala, asleep in a fork, its arm round the trunk on its right. Centre of the body at (0, 0). o: breath -1..1, tilt
const KOA = { fur: '#a4a9ae', furSh: '#787e86', belly: '#e0dcd2', fluff: '#eeeae0', fluffSh: '#c9c4b8', nose: '#352f34' };
function koala(g, x, y, s, o = {}) {
  const m = mat(x, y, o.lean ?? 0, s, s), T = p => xf(p, m), LW = Math.max(1.2, 2.6 * s), L = o.L || LIGHT, C = Object.assign({}, KOA, o.col), line = o.line || P.ink, br = 1 + 0.035 * (o.breath ?? 0);
  const part = (pts, base, sh, seed, ex) => cels(g, T(pts), Object.assign({ base, sh, sw: 8 * s, L, line, lw: LW, seed }, ex));
  part(capsule([8, 62], [84, 70], 44, 34), C.fur, C.furSh, 12);
  part(ring(0, 10, 72 * br, 84, 26), C.fur, C.furSh, 10, { sw: 13 * s, after: gg => fillPts(gg, T(ring(8, 30, 40 * br, 52, 20)), css(C.belly)) });
  const mh = mmul(m, mat(8, -62, (o.tilt ?? 0.2))), TH = p => xf(p, mh), hp = (pts, base, sh, seed, ex) => cels(g, TH(pts), Object.assign({ base, sh, sw: 7 * s, L, line, lw: LW, seed }, ex));
  for (const k of [-1, 1]) { hp(scallop(k * 58, -40, 36, 90 + k, 8, 1), C.fur, C.furSh, 60 + k, { sw: 5 * s }); fillPts(g, TH(scallop(k * 58, -38, 21, 95 + k, 7, 1)), css(C.fluff)); }
  hp(ring(0, -10, 62, 52, 26), C.fur, C.furSh, 64, { sw: 9 * s });
  fillPts(g, TH(ring(0, 2, 15, 23, 14)), C.nose);
  for (const k of [-1, 1]) seam(g, TH([[k * 30 - 11, -16], [k * 30, -10], [k * 30 + 11, -16]]), 3 * s, C.nose, 70 + k);
  seam(g, TH([[-9, 31], [0, 34], [9, 31]]), 2.4 * s, C.nose, 78, 0.8);
  part(capsule([30, -18], [100, -32], 36, 30), C.fur, C.furSh, 14);
  return { head: TH([[0, -10]])[0] };
}
