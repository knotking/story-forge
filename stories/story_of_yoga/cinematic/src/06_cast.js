// ---------- the people of "योग की कहानी": one jointed figure, posed by a set of joints, so any asana is just a pose ----------
// A pose J holds joints in local units (feet on y = 0, y up is negative, a standing figure is about 410 tall):
// head, neck, hip, shL/shR, elL/elR, haL/haR, knL/knR, ftL/ftR, and side: true for a profile pose (facing +x; flip to face left).
const CUE = B.cues;
const LIGHT = { lx: -0.55, ly: -0.83 };
const NAR = i => (B.narration || [])[i] || { t: 0, d: 1 };
const said = (i, f) => NAR(i).t + NAR(i).d * f;                         // the moment a fraction of the way through spoken line i
const lerp3 = (a, b, t) => a.map((v, i) => lerp(v, b[i], t));
const rectP = (x0, y0, x1, y1) => [[x0, y0], [x1, y0], [x1, y1], [x0, y1]];
function ring(cx, cy, rx, ry = rx, n = 22) { const q = []; for (let i = 0; i < n; i++) { const a = i / n * TAU; q.push([cx + Math.cos(a) * rx, cy + Math.sin(a) * ry]); } return q; }
const HI = '"Noto Serif Devanagari", "Noto Sans Devanagari", Georgia, serif';
function txt(g, s, x, y, size, col, a = 1, o = {}) {
  if (a <= 0) return; g.save(); g.font = `${o.weight || 600} ${size}px ${o.font || HI}`; g.textAlign = o.align || 'center'; g.textBaseline = 'middle';
  if (o.rot) { g.translate(x, y); g.rotate(o.rot); x = 0; y = 0; }
  if (o.edge) { g.lineJoin = 'round'; g.strokeStyle = css(o.edge, 0.6 * a); g.lineWidth = size * 0.14; g.strokeText(s, x, y); }
  g.fillStyle = css(col, a); g.fillText(s, x, y); g.restore();
}
function glowDot(g, x, y, R, col, a) { if (a <= 0 || R <= 0) return; const k = g.createRadialGradient(x, y, 0, x, y, R); k.addColorStop(0, css(col, a)); k.addColorStop(1, css(col, 0)); g.fillStyle = k; g.beginPath(); g.arc(x, y, R, 0, TAU); g.fill(); }

const sidePose = (o) => Object.assign({ side: true }, o, { shL: o.neck, shR: o.neck, elL: o.el, elR: [o.el[0] - 5, o.el[1] + 3], haL: o.ha, haR: [o.ha[0] - 6, o.ha[1] + 3], knL: o.kn, knR: [o.kn[0] - 6, o.kn[1]], ftL: o.ft, ftR: [o.ft[0] - 10, o.ft[1]] });
const POSE = {
  // seen from the front
  lotus: { head: [0, -214], neck: [0, -170], hip: [0, -44], shL: [-44, -160], shR: [44, -160], elL: [-66, -104], elR: [66, -104], haL: [-84, -52], haR: [84, -52], knL: [-92, -30], knR: [92, -30], ftL: [34, -22], ftR: [-34, -22] },
  stand: { head: [0, -374], neck: [0, -330], hip: [0, -200], shL: [-40, -320], shR: [40, -320], elL: [-52, -258], elR: [52, -258], haL: [-56, -200], haR: [56, -200], knL: [-20, -100], knR: [20, -100], ftL: [-22, 0], ftR: [22, 0] },
  tree: { head: [0, -374], neck: [0, -330], hip: [0, -200], shL: [-40, -320], shR: [40, -320], elL: [-50, -392], elR: [50, -392], haL: [-5, -452], haR: [5, -452], knL: [-12, -100], knR: [86, -150], ftL: [-10, 0], ftR: [2, -128] },
  warrior: { head: [0, -330], neck: [0, -286], hip: [0, -156], shL: [-40, -276], shR: [40, -276], elL: [-104, -278], elR: [104, -278], haL: [-172, -280], haR: [172, -280], knL: [-104, -112], knR: [76, -78], ftL: [-116, 0], ftR: [150, 0] },
  reach: { head: [0, -374], neck: [0, -330], hip: [0, -200], shL: [-40, -320], shR: [40, -320], elL: [-70, -386], elR: [70, -386], haL: [-86, -450], haR: [86, -450], knL: [-20, -100], knR: [20, -100], ftL: [-22, 0], ftR: [22, 0] },
  // in profile, facing right: the twelve-step salute to the sun, shortened
  mountain: sidePose({ head: [4, -374], neck: [0, -330], hip: [0, -200], el: [2, -264], ha: [8, -204], kn: [2, -100], ft: [8, 0] }),
  namaste: sidePose({ head: [4, -374], neck: [0, -330], hip: [0, -200], el: [10, -268], ha: [30, -300], kn: [2, -100], ft: [8, 0] }),
  up: sidePose({ head: [-10, -372], neck: [-6, -330], hip: [4, -200], el: [-4, -394], ha: [-12, -458], kn: [4, -100], ft: [8, 0] }),
  fold: sidePose({ head: [60, -50], neck: [46, -92], hip: [-12, -200], el: [58, -46], ha: [46, -6], kn: [-4, -100], ft: [8, 0] }),
  plank: sidePose({ head: [158, -118], neck: [116, -104], hip: [-24, -74], el: [126, -52], ha: [134, 0], kn: [-92, -50], ft: [-164, -4] }),
  cobra: sidePose({ head: [86, -158], neck: [64, -116], hip: [-40, -18], el: [78, -58], ha: [96, 0], kn: [-120, -10], ft: [-200, -6] }),
  dog: sidePose({ head: [108, -56], neck: [90, -92], hip: [-6, -196], el: [124, -46], ha: [156, 0], kn: [-62, -94], ft: [-112, 0] }),
};
function lerpPose(A, Bq, k) { const o = { side: A.side }; for (const key in A) if (Array.isArray(A[key])) o[key] = [lerp(A[key][0], Bq[key][0], k), lerp(A[key][1], Bq[key][1], k)]; return o; }
// keys: [[t, 'pose'], ...]; each pose is held, then reached in the last `move` seconds before its time
function poseAt(t, keys, move = 0.55) { let cur = POSE[keys[0][1]]; for (let i = 1; i < keys.length; i++) { const [ti, name] = keys[i]; if (t >= ti) cur = POSE[name]; else { const k = seg(t, ti - move, ti); return k > 0 ? lerpPose(POSE[keys[i - 1][1]], POSE[name], E.io2(k)) : cur; } } return cur; }

const SK = [['#c98f62', '#a56f48'], ['#e0b088', '#bd8862'], ['#9a6a48', '#7a4e32'], ['#f0cba8', '#d4a380']];
const PAL = {
  sage: { skin: SK[0][0], skinSh: SK[0][1], cloth: '#e2873a', clothSh: '#b5622a', hair: '#ece7da', hairSh: '#bdb7a8', bun: true, beard: true },
  student: { skin: SK[1][0], skinSh: SK[1][1], cloth: '#f1e7cf', clothSh: '#cdbf9f', hair: '#2a1c16', hairSh: '#140c08', bun: true, beard: false },
  nath: { skin: SK[2][0], skinSh: SK[2][1], cloth: '#b5532f', clothSh: '#823a20', hair: '#2a1c16', hairSh: '#140c08', bun: true, beard: true, ring: true },
  pat: { skin: SK[0][0], skinSh: SK[0][1], cloth: '#f1e7cf', clothSh: '#cdbf9f', hair: '#3a2a22', hairSh: '#1e1410', bun: true, beard: true, sash: '#e2873a' },
};
const modern = i => ({ beard: false, skin: SK[i % 4][0], skinSh: SK[i % 4][1], top: ['#e2674a', '#5f9f9a', '#e8b13a', '#7f9ad0', '#c56a9a', '#6aa86a'][i % 6], topSh: ['#b34a32', '#3f7772', '#c18626', '#5a70a8', '#9a4a76', '#4a8050'][i % 6], cloth: ['#3a4660', '#4a3a52', '#2f4f4a', '#5a4638'][i % 4], clothSh: ['#262f44', '#32263a', '#1f3632', '#3e2f24'][i % 4], long: true, hair: ['#2a1c16', '#5a3a24', '#1a1414', '#b08a4a', '#d9d4c8'][i % 5], hairSh: '#140c08', bun: i % 2 === 0 });
// fig(g, x, y, s, J, o): o.col palette, flip, lean, sil (a flat silhouette colour), eyes 'closed' | 'open', breath
function fig(g, x, y, s, J, o = {}) {
  const f = o.flip ? -1 : 1, m = mat(x, y, o.lean ?? 0, s * f, s), T = p => xf(p, m), LW = Math.max(1.1, 2.4 * s), L = o.L || LIGHT, line = o.line || P.ink, side = !!J.side, sil = o.sil;
  const C = Object.assign({}, PAL.sage, o.col), col = (a, b) => sil ? [sil, sil] : [a, b];
  const part = (pts, base, sh, seed, ex) => { const [a, b] = col(base, sh); cels(g, T(pts), Object.assign({ base: a, sh: b, sw: sil ? 0 : 6 * s, L, line: sil || line, lw: sil ? 0 : LW, seed }, ex)); };
  const up = C.top || C.skin, upSh = C.top ? C.topSh : C.skinSh, br = (o.breath ?? 0) * 2;
  const leg = k => { const hip = side ? J.hip : [J.hip[0] + (k === 'L' ? -20 : 20), J.hip[1]], kn = J['kn' + k], ft = J['ft' + k], d = Math.atan2(ft[1] - kn[1], ft[0] - kn[0]);
    part(capsule(hip, kn, 46, 36), C.cloth, C.clothSh, k === 'L' ? 20 : 21); part(capsule(kn, ft, 31, 23), C.long ? C.cloth : C.skin, C.long ? C.clothSh : C.skinSh, k === 'L' ? 22 : 23);
    part(ring(ft[0] + Math.cos(d) * 6 + (side ? 12 : 0), ft[1] + Math.sin(d) * 6 - 4, 17, 10, 12), C.skin, C.skinSh, k === 'L' ? 24 : 25, { sw: sil ? 0 : 2 * s }); };
  const arm = k => { const sh = J['sh' + k], el = J['el' + k], ha = J['ha' + k]; part(capsule(sh, el, 27, 23), up, upSh, k === 'L' ? 30 : 31); part(capsule(el, ha, 22, 17), C.skin, C.skinSh, k === 'L' ? 32 : 33); part(ring(ha[0], ha[1], 11.5), C.skin, C.skinSh, k === 'L' ? 34 : 35, { sw: sil ? 0 : 2 * s }); };
  const torso = () => { part(capsule([J.neck[0], J.neck[1] + 8], J.hip, (side ? 54 : 88) + br, side ? 50 : 74, 0, 10), up, upSh, 40, { sw: sil ? 0 : 9 * s, after: sil || C.top || !C.sash ? null : gg => { gg.save(); gg.lineWidth = 12 * s; gg.strokeStyle = css(C.sash); const a = T([[J.neck[0] - 40, J.neck[1] + 14]])[0], b = T([[J.hip[0] + 40, J.hip[1] - 20]])[0]; gg.beginPath(); gg.moveTo(a[0], a[1]); gg.lineTo(b[0], b[1]); gg.stroke(); gg.restore(); } });
    part(ring(J.hip[0], J.hip[1] - 4, side ? 30 : 48, 28, 16), C.cloth, C.clothSh, 41, { sw: sil ? 0 : 4 * s }); };
  if (side) { leg('R'); arm('R'); torso(); leg('L'); arm('L'); } else { torso(); leg('R'); leg('L'); arm('R'); arm('L'); }
  // head
  const hd = J.head, nk = Math.atan2(hd[1] - J.neck[1], hd[0] - J.neck[0]) + Math.PI / 2 + (o.headRot ?? 0), mh = mmul(m, mat(hd[0], hd[1], side ? nk * 0.6 : nk)), TH = p => xf(p, mh);
  const hp = (pts, base, sh, seed, ex) => { const [a, b] = col(base, sh); cels(g, TH(pts), Object.assign({ base: a, sh: b, sw: sil ? 0 : 6 * s, L, line: sil || line, lw: sil ? 0 : LW, seed }, ex)); };
  part(capsule(J.neck, [lerp(J.neck[0], hd[0], 0.6), lerp(J.neck[1], hd[1], 0.6)], 22, 22), C.skin, C.skinSh, 50, { sw: sil ? 0 : 3 * s });
  if (C.bun) hp(ring(side ? -10 : 0, -44, 19, 17, 14), C.hair, C.hairSh, 60, { sw: sil ? 0 : 3 * s });
  if (C.beard && !side) hp(catmull([[-30, 2], [-30, 34], [-12, 60], [0, 66], [12, 60], [30, 34], [30, 2]], true, 5), C.hair, C.hairSh, 61);
  hp(ring(0, 0, 36, 38, 26), C.skin, C.skinSh, 62, { sw: sil ? 0 : 7 * s });
  if (C.beard && side) hp(catmull([[-4, 12], [30, 8], [40, 30], [26, 58], [6, 44]], true, 5), C.hair, C.hairSh, 63);
  hp(rough(side ? catmull([[-38, 8], [-40, -22], [-18, -40], [14, -40], [34, -22], [22, -24], [0, -26], [-14, -8]], true, 4) : catmull([[-38, 0], [-36, -26], [-16, -40], [16, -40], [36, -26], [38, 0], [26, -20], [0, -26], [-26, -20]], true, 4), 1, 7, 6), C.hair, C.hairSh, 64, { sw: sil ? 0 : 3 * s });
  if (!sil && s > 0.22) {
    const eye = (ex) => o.eyes === 'open' ? fillPts(g, TH(ring(ex, -1, 4.2, 5.4, 10)), '#2a1a14') : seam(g, TH([[ex - 7, -3], [ex, 1], [ex + 7, -3]]), 2.4 * s, line, 70);
    if (side) { eye(18); fillPts(g, TH([[33, -4], [44, 6], [33, 10]]), css(C.skin)); seam(g, TH([[34, -4], [44, 6], [35, 10]]), 2 * s, line, 71); if (!C.beard) seam(g, TH([[20, 19], [29, 18]]), 2 * s, line, 72); }
    else { eye(-13); eye(13); if (!C.beard) seam(g, TH([[-8, 16], [0, 19], [8, 16]]), 2.2 * s, line, 72); else seam(g, TH([[-7, 17], [0, 19], [7, 17]]), 2 * s, css(C.hairSh), 72); if (C.tilak) fillPts(g, TH(ring(0, -17, 2.6, 5, 8)), css(C.tilak)); }
    if (C.ring) for (const k of side ? [-12] : [-37, 37]) inkLoop(g, TH(ring(k, 14, 7, 7, 10)), 2 * s, { col: '#c9a24c' });
  }
  return { head: TH([[0, 0]])[0], top: TH([[0, -64]])[0], haL: T([J.haL])[0], haR: T([J.haR])[0], nose: TH([[46, 6]])[0] };
}
