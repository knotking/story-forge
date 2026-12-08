// ---------- the cast of the alternating harmonic series film: two frog siblings and a shaggy "monster". All original designs. ----------
// Every character is one drawing driven by a pose, so proportions never drift between shots. Local units, feet at (0, 0), y up is negative.
const CUE = B.cues;
const LIGHT = { lx: -0.55, ly: -0.83 };
// spoken lines by name: B.ids (written with the cues) names each narration line, so the picture can follow the voice
const LID = {}; (B.ids || []).forEach((k, i) => { LID[k] = i; });
const NAR = k => (B.narration || [])[LID[k]] || { t: 0, d: 1 };
const T0 = k => NAR(k).t, T1 = k => NAR(k).t + NAR(k).d;
const said = (k, f) => NAR(k).t + NAR(k).d * f;                        // the moment a fraction of the way through spoken line k
const rectP = (x0, y0, x1, y1) => [[x0, y0], [x1, y0], [x1, y1], [x0, y1]];
function ring(cx, cy, rx, ry = rx, n = 22) { const q = []; for (let i = 0; i < n; i++) { const a = i / n * TAU; q.push([cx + Math.cos(a) * rx, cy + Math.sin(a) * ry]); } return q; }
const blinkAt = (t, seed = 0) => ((t + hash(seed, 5) * 3) % 3.4) < 0.17;
function txt(g, s, x, y, size, col, a = 1, o = {}) {
  if (a <= 0) return; g.save(); g.font = `${o.italic ? 'italic ' : ''}${o.weight || 600} ${size}px ${o.font || 'Georgia, "Times New Roman", serif'}`; g.textAlign = o.align || 'center'; g.textBaseline = 'middle';
  if (o.rot) { g.translate(x, y); g.rotate(o.rot); x = 0; y = 0; }
  if (o.edge) { g.lineJoin = 'round'; g.strokeStyle = css(o.edge, (o.edgeA ?? 0.6) * a); g.lineWidth = size * 0.16; g.strokeText(s, x, y); }
  g.fillStyle = css(col, a); g.fillText(s, x, y); g.restore();
}
function glowDot(g, x, y, R, col, a) { if (a <= 0 || R <= 0) return; const k = g.createRadialGradient(x, y, 0, x, y, R); k.addColorStop(0, css(col, a)); k.addColorStop(1, css(col, 0)); g.fillStyle = k; g.beginPath(); g.arc(x, y, R, 0, TAU); g.fill(); }

// ---- the frogs. Hob (the brother, moss green, the one who only hops forward) and Zig (the sister, teal with a water-lily bud, who hops forward and back).
const FROGS = {
  hob: { skin: '#7fa64a', skinSh: '#557a34', belly: '#e9dc9a', bellySh: '#c4b46e', spot: '#4f7030', eye: '#f6e7a0', rim: '#b9d27a' },
  zig: { skin: '#3fa39a', skinSh: '#2a756f', belly: '#f6d9b0', bellySh: '#d9b184', spot: '#e2795a', eye: '#fbe9c0', rim: '#8fd6c6', bud: '#f7c6cf', budSh: '#d98ea0' },
};
// o: who ('hob' | 'zig'), flip, sq (squash 0..1, negative stretches), ext (hind legs extended 0..1), lean (radians), look [x, y], blink, smile, mouth 0..1,
//    puff (throat 0..1), arm (front leg reach 0..1), tint [colour, amount], line
function frog(g, x, y, s, o = {}) {
  let C = FROGS[o.who || 'hob']; if (o.tint) { const c2 = {}; for (const k in C) c2[k] = mixv(C[k], o.tint[0], o.tint[1]); C = c2; }
  const f = o.flip ? -1 : 1, sq = o.sq ?? 0, ext = clamp(o.ext ?? 0), L = o.L || LIGHT, line = o.line || P.ink, LW = Math.max(1.2, 2.8 * s);
  const m = mmul(mat(x, y, (o.lean ?? 0) * f, s * f * (1 + 0.16 * sq), s * (1 - 0.26 * sq)), mat(0, 0)), T = p => xf(p, m);
  const part = (pts, base, sh, seed, ex) => cels(g, T(pts), Object.assign({ base, sh, sw: 8 * s, L, line, lw: LW, seed }, ex));
  const J = (a, b) => [lerp(a[0], b[0], ext), lerp(a[1], b[1], ext)];
  const hip = [-26, -34], knee = J([-56, -64], [-70, -26]), ank = J([-44, -10], [-112, -12]), toe = J([10, -5], [-150, -2]);
  const farK = J([-46, -66], [-62, -34]), farA = J([-34, -10], [-104, -22]), farT = J([16, -5], [-140, -14]);
  // far hind leg and far front leg
  part(capsule(hip, farK, 26, 20), C.skinSh, C.skinSh, 11, { sw: 0 }); part(capsule(farK, farA, 18, 12), C.skinSh, C.skinSh, 12, { sw: 0 }); part(capsule(farA, farT, 11, 7), C.skinSh, C.skinSh, 13, { sw: 0 });
  const arm = o.arm ?? 0, sh = [36, -40], el = [lerp(44, 62, arm) - 20 * ext, lerp(-18, -48, arm) + 6 * ext], hd = [lerp(56, 92, arm) - 50 * ext, lerp(-3, -58, arm) + 14 * ext];
  part(capsule([sh[0] + 8, sh[1]], [el[0] + 10, el[1]], 16, 12), C.skinSh, C.skinSh, 14, { sw: 0 }); part(capsule([el[0] + 10, el[1]], [hd[0] + 12, hd[1]], 12, 9), C.skinSh, C.skinSh, 15, { sw: 0 });
  // far eye bump
  part(ring(26, -98, 15, 15, 16), C.skin, C.skinSh, 16, { sw: 4 * s });
  // throat
  const puff = o.puff ?? 0; if (puff > 0.05) part(ring(52, -40, 14 + 16 * puff, 12 + 14 * puff, 18), C.belly, C.bellySh, 17, { sw: 5 * s });
  // body
  const body = catmull([[-54, -30], [-44, -62], [-12, -84], [28, -94], [60, -84], [76, -64], [66, -44], [40, -24], [6, -10], [-34, -10]], true, 6);
  part(body, C.skin, C.skinSh, 20, { sw: 12 * s, rim: C.rim, rw: 3.5 * s, rimA: 0.8, after: gg => {
    fillPts(gg, T(catmull([[-40, -8], [-10, -30], [30, -34], [62, -46], [80, -60], [84, -30], [40, -6], [0, 0]], true, 6)), css(C.belly));
    fillPts(gg, T(catmull([[-30, -4], [10, -16], [50, -24], [76, -40], [84, -20], [30, 2]], true, 6)), css(C.bellySh, 0.8));
    for (const [sx, sy, sr] of [[-22, -66, 8], [2, -78, 6], [-36, -48, 6], [-8, -58, 4.5]]) fillPts(gg, T(scallop(sx, sy, sr, sx | 0, 5, 0.9)), css(C.spot, 0.85));
  } });
  // near hind leg
  part(capsule(hip, knee, 34, 26, 4), C.skin, C.skinSh, 30, { sw: 9 * s }); part(capsule(knee, ank, 22, 15), C.skin, C.skinSh, 31, { sw: 6 * s }); part(capsule(ank, toe, 13, 8), C.skin, C.skinSh, 32, { sw: 3 * s });
  // near front leg
  part(capsule(sh, el, 17, 13), C.skin, C.skinSh, 33, { sw: 5 * s }); part(capsule(el, hd, 13, 9), C.skin, C.skinSh, 34, { sw: 4 * s });
  part(catmull([[hd[0] - 6, hd[1] - 5], [hd[0] + 12, hd[1] - 6], [hd[0] + 18, hd[1] + 2], [hd[0] + 8, hd[1] + 5], [hd[0] - 6, hd[1] + 4]], true, 4), C.skin, C.skinSh, 35, { sw: 2 * s });
  // near eye
  const lk = o.look || [0.4, 0], ex = 44 + lk[0] * 4, ey = -98 + lk[1] * 3.5;
  part(ring(42, -96, 19, 19, 20), C.skin, C.skinSh, 40, { sw: 5 * s });
  if (o.blink) seam(g, T([[30, -96], [42, -91], [54, -96]]), 3 * s, line, 41);
  else { fillPts(g, T(ring(43, -97, 12.5, 12.5, 18)), css(C.eye)); inkLoop(g, T(ring(43, -97, 12.5, 12.5, 18)), 1.6 * s, { col: line, seed: 5 }); fillPts(g, T(ring(ex, ey, 6.5, 8, 12)), '#1f1410'); fillPts(g, T(ring(ex - 2.4, ey - 3, 2.2, 2.4, 8)), '#fffaf0'); }
  // mouth and nostril
  const sm = o.smile ?? 0.4, op = o.mouth ?? 0;
  if (op > 0.05) part(catmull([[28, -62 - 2 * sm], [52, -58], [74, -62], [56, -58 + 16 * op], [36, -56 + 10 * op]], true, 5), '#8a3a34', '#6a2622', 44, { sw: 3 * s, lw: LW * 0.8 });
  else seam(g, T(catmull([[26, -64 - 5 * sm], [44, -58 + 2 * sm], [62, -58 + 2 * sm], [75, -63]], false, 5)), 2.8 * s, line, 45);
  fillPts(g, T(ring(70, -72, 1.8, 1.4, 6)), css(line));
  // Zig's water-lily bud
  if (C.bud) { for (const a of [-0.9, -0.3, 0.3, 0.9]) part(xf(catmull([[-5, 0], [-8, -14], [0, -26], [8, -14], [5, 0]], true, 4), mat(8, -104, a)), C.bud, C.budSh, 50 + a * 10 | 0, { sw: 3 * s, lw: LW * 0.7 }); fillPts(g, T(ring(8, -105, 5, 4, 10)), '#f2c94c'); }
  return { head: T([[40, -96]])[0], top: T([[30, -120]])[0], hand: T([hd])[0], mouth: T([[70, -60]])[0] };
}
// a row of hops: hops = [{ t, du, x0, x1, h }] in time order (t is take-off). Returns where the frog is and how it is posed.
function hopSeq(t, hops, o = {}) {
  let i = -1; for (let k = 0; k < hops.length; k++) if (t >= hops[k].t - 0.25) i = k;
  if (i < 0) return { x: hops[0].x0, y: 0, sq: 0, ext: 0, lean: 0, flip: !!o.flip0, n: 0, air: 0, i: -1 };
  const h = hops[i], dir = h.x1 >= h.x0 ? 1 : -1, flip = dir < 0;
  if (t < h.t) { const k = E.out2(seg(t, h.t - 0.25, h.t)); return { x: h.x0, y: 0, sq: 0.9 * k, ext: 0, lean: 0, flip, n: i, air: 0, i }; }
  if (t < h.t + h.du) { const u = (t - h.t) / h.du; return { x: lerp(h.x0, h.x1, u), y: -h.h * 4 * u * (1 - u), sq: -0.5 * Math.sin(u * Math.PI), ext: Math.pow(Math.sin(Math.min(1, u * 1.25) * Math.PI), 0.6), lean: (u - 0.5) * 0.9 * Math.min(1, h.h / 120), flip, n: i + u, air: 1, i }; }
  const k = seg(t, h.t + h.du, h.t + h.du + 0.3);
  return { x: h.x1, y: 0, sq: 0.8 * (1 - E.out3(k)) * Math.min(1, 0.4 + h.h / 150), ext: 0, lean: 0, flip, n: i + 1, air: 0, i };
}
const mkHop = (t, x0, x1, hk = 0.42, hmax = 300) => { const w = Math.abs(x1 - x0); return { t, x0, x1, h: clamp(w * hk, 14, hmax), du: clamp(0.24 + w / 1500, 0.22, 0.62) }; };

// ---- the monster: "anything we do not know well". A shaggy heap of shadow with two lamp eyes; calm 0..1 turns it into a small, friendly heap.
function monster(g, x, y, s, o = {}) {
  const calm = o.calm ?? 0, t = o.t ?? 0, T = p => xf(p, mat(x, y, 0.03 * Math.sin(t * 1.3) * (1 - calm), s));
  const base = mixv('#1c1a36', '#6a5a9a', calm), sh = mixv('#100f24', '#4a3f78', calm), rim = mixv('#5a4f9a', '#c9b8f0', calm);
  const pts = []; const N = 54;
  for (let i = 0; i < N; i++) { const a = Math.PI + i / (N - 1) * Math.PI, sp = (i % 2 ? 1 : 0.84 + 0.1 * calm) * (1 + 0.1 * n1(i * 0.9, 4)), rx = 210 * sp, ry = 330 * sp * (0.82 + 0.18 * Math.abs(Math.sin(a * 1.5))); pts.push([Math.cos(a) * rx, Math.sin(a) * ry]); }
  pts.push([190, 0], [-190, 0]);
  cels(g, T(pts), { base, sh, sw: 30 * s, rim, rw: 6 * s, rimA: 0.7, L: LIGHT, line: '#0c0b1c', lw: 4 * s, seed: 7 });
  const sy = o.sym ?? 1; if (sy > 0) { const S = ['∑', '∞', 'π', '√', '∫', '≠', 'x²', '∂']; S.forEach((c, i) => { const p = T([[-130 + (i % 4) * 86 + 16 * hash(i, 3), -70 - Math.floor(i / 4) * 64 - 12 * hash(i, 4)]])[0]; txt(g, c, p[0], p[1], 46 * s, mixv('#8f86c8', '#efe6ff', calm), sy * 0.7, { rot: (hash(i, 5) - 0.5) * 0.5, weight: 500 }); }); }
  for (const k of [-1, 1]) { const e = T([[k * 62, -236]])[0], R = 30 * s; glowDot(g, e[0], e[1], R * 3, mixv('#ff8a4a', '#fff0b0', calm), 0.5 * (1 - 0.5 * calm));
    fillPts(g, ring(e[0], e[1], R, R * lerp(0.62, 1, calm), 20), css(mixv('#ffb060', '#fff6d8', calm)));
    if (o.blink) { fillPts(g, ring(e[0], e[1], R, R, 20), css(base)); seam(g, [[e[0] - R, e[1]], [e[0], e[1] + 4 * s], [e[0] + R, e[1]]], 4 * s, '#0c0b1c', 3); }
    else fillPts(g, ring(e[0] + (o.look ?? 0) * 8 * s, e[1] + 4 * s, R * 0.36, R * 0.44, 12), '#140d0c');
    if (calm < 0.5) seam(g, T([[k * 30, -282], [k * 64, -262 - 10 * (1 - calm)], [k * 100, -268]]), 7 * s, '#0c0b1c', 9 + k); }
  const mo = T(catmull([[-70, -150], [-30, lerp(-168, -126, calm)], [30, lerp(-168, -126, calm)], [70, -150]], false, 6));
  ink(g, mo, 8 * s, { col: '#0c0b1c', t0: 0.15, t1: 0.15, min: 0.4, seed: 5 });
  if (calm < 0.4) for (let i = 0; i < 5; i++) { const p = T([[-48 + i * 24, -160 - 5 * Math.sin(i * 1.6)]])[0]; fillPts(g, [[p[0] - 8 * s, p[1]], [p[0] + 8 * s, p[1]], [p[0], p[1] + 20 * s]], css('#efe6d8', 0.9 * (1 - calm * 2.5))); }
}
