// ---------- the people of "The First Christmas": one jointed drawing for everyone, so proportions never drift between shots ----------
// Local units: feet at (0, 0), about 440 tall, y up is negative. Robes and head cloths of first-century Judea; all designs are original.
const CUE = B.cues;
const LIGHT = { lx: -0.55, ly: -0.83 };
const GOLD = '#e9b83a', GOLDSH = '#b8862a', RED = '#b8382c';
const BASE = { shoe: '#7a5234', skin: '#d9a274', skinSh: '#b47e52', hair: '#2a1e1a', hairSh: '#140e0c' };
const Rb = (coat, coatSh, o) => Object.assign({}, BASE, { robe: true, coat, coatSh }, o);                        // a long robe to the ankles
const Tr = (coat, coatSh, tr, trSh, o) => Object.assign({}, BASE, { coat, coatSh, trousers: tr, trSh }, o);      // a top and trousers (the present day)
const WHITE = { hair: '#efeee8', hairSh: '#c6c4bc' }, GREY = { hair: '#8e8a86', hairSh: '#66625e' }, DARK = { skin: '#8a5a3a', skinSh: '#683e26' }, TAN = { skin: '#c08a5e', skinSh: '#9a6842' };
const WHO = {
  mary: Rb('#4a78b4', '#33568a', { veil: '#f3ecdc', veilSh: '#cfc4ac', hem: '#f3ecdc', lips: true, skin: '#e0ac80', skinSh: '#bb875c', hair: '#3a261c' }),
  joseph: Rb('#9a6a42', '#70482a', { sash: '#d9c391', beard: '#3a2a22', beardLen: 10, hair: '#3a2a22', hairSh: '#1e1410', belt: '#5a3a24' }),
  gabriel: Rb('#fff8e4', '#f2dba6', { angel: true, hair: '#f4d47c', hairSh: '#d4a84c', skin: '#ffeed2', skinSh: '#f0cfa2', sash: '#f6dc8e', longHair: true }),
  angel2: Rb('#fff8e4', '#f2dba6', { angel: true, hair: '#c98a4a', hairSh: '#9a6230', skin: '#f6dcb8', skinSh: '#deb88a', sash: '#bcd8f0', longHair: true }),
  angel3: Rb('#fdf3e6', '#ecd2b0', { angel: true, hair: '#4a3226', hairSh: '#2c1c14', skin: '#d9a274', skinSh: '#b47e52', sash: '#f2b8a0' }),
  herald: Object.assign({}, BASE, { coat: '#b8382c', coatSh: '#84241c', kilt: true, trousers: '#d9a274', trSh: '#b47e52', helmet: '#c9a646', helmetSh: '#94762a', cloak: '#8a2620', cloakSh: '#5e1814', belt: '#6a4a2a', shoe: '#6a4a2a' }),
  innkeeper: Rb('#7a8a5a', '#56643c', Object.assign({ cloth: '#e6d2a8', clothSh: '#bca67c', band: '#8a3a2a', beard: '#8e8a86', beardLen: 14, belt: '#8a3a2a', wide: 1.16 }, GREY)),
  shepherdOld: Rb('#a88a5a', '#7c6238', Object.assign({ cloth: '#e9dcc0', clothSh: '#c2b292', band: '#5a4632', beard: '#efeee8', beardLen: 30, sash: '#7c6238' }, WHITE)),
  shepherd: Rb('#8a5a3a', '#643c22', Object.assign({ cloth: '#c8704a', clothSh: '#96482a', band: '#3a2a22', beard: '#2a1e1a', beardLen: 4, sash: '#c8b48a' }, TAN)),
  shepherdBoy: Rb('#cdb98c', '#a08c60', { sash: '#8a5a3a', hair: '#3a2a22', hairSh: '#1e1410' }),
  wise1: Rb('#6a3e8e', '#482864', Object.assign({ turban: '#f1e6c8', turbanSh: '#c8b88e', jewel: '#b8382c', beard: '#efeee8', beardLen: 34, cloak: '#3a2456', cloakSh: '#281840', hem: GOLD, neck: GOLD, belt: GOLD }, WHITE)),
  wise2: Rb('#2f7a5c', '#1e563e', Object.assign({ turban: '#c8473c', turbanSh: '#8f2f28', jewel: GOLD, beard: '#1e1614', beardLen: 14, cloak: '#d9a23a', cloakSh: '#a8782a', hem: GOLD, neck: GOLD, belt: GOLD, hair: '#1e1614' }, DARK)),
  wise3: Rb('#a8323a', '#7a2028', Object.assign({ turban: '#3f6fb8', turbanSh: '#2a4f8a', jewel: '#f1e6c8', beard: '#4a3226', beardLen: 6, cloak: '#f1e6c8', cloakSh: '#c8b88e', hem: GOLD, neck: GOLD, belt: GOLD }, TAN)),
  monk: Rb('#6e563e', '#4c3a28', Object.assign({ cowl: true, bald: true, beard: '#efeee8', beardLen: 40, belt: '#d9cdb0', skin: '#dcae8a', skinSh: '#b88866' }, WHITE)),
  // the people of the towns
  woman1: Rb('#b8605a', '#8a403c', { veil: '#e6c88a', veilSh: '#bca064', lips: true }),
  woman2: Rb('#7a6a9a', '#56486e', Object.assign({ veil: '#d9d2c0', veilSh: '#b0a892', lips: true }, TAN)),
  man1: Rb('#c8a05a', '#9a7638', Object.assign({ cloth: '#f1e6c8', clothSh: '#c8b88e', band: '#3a2a22', beard: '#2a1e1a', beardLen: 12, sash: '#8a3a2a' }, TAN)),
  man2: Rb('#5a7a8a', '#3e5864', { cloth: '#b8605a', clothSh: '#8a403c', band: '#3a2a22', beard: '#5a4a42', beardLen: 8, hair: '#5a4a42' }),
  man3: Rb('#d9d2c0', '#b0a892', Object.assign({ beard: '#1e1614', beardLen: 16, sash: '#5a7a8a', hair: '#1e1614' }, DARK)),
  child1: Rb('#d98a4a', '#a8622a', { hair: '#3a2a22', sash: '#f1e6c8' }),
  // the present day
  mother: Tr('#b8473c', '#8a2f28', '#4a5a7a', '#34405a', { longHair: true, hair: '#5a3a26', hairSh: '#3a2416', lips: true, skin: '#e6b88e', skinSh: '#c08e64' }),
  father: Tr('#3f6a5a', '#2a4c40', '#5a4a3e', '#3e322a', Object.assign({ beard: '#2a1e1a', beardLen: 4 }, DARK)),
  girl: Tr('#e6b83a', '#b88a22', '#7a5a8a', '#56406a', { longHair: true, hair: '#2a1e1a', lips: true, skin: '#c08a5e', skinSh: '#9a6842' }),
};
function ring(cx, cy, rx, ry = rx, n = 22) { const q = []; for (let i = 0; i < n; i++) { const a = i / n * TAU; q.push([cx + Math.cos(a) * rx, cy + Math.sin(a) * ry]); } return q; }
const rectP = (x0, y0, x1, y1) => [[x0, y0], [x1, y0], [x1, y1], [x0, y1]];
// two-bone reach: angles for upper and lower arm so the hand lands on tg
function ik(sh, tg, l1, l2, bend) {
  const dx = tg[0] - sh[0], dy = tg[1] - sh[1], d = clamp(Math.hypot(dx, dy), Math.abs(l1 - l2) + 1, l1 + l2 - 1), a = Math.atan2(dy, dx);
  const a1 = a + bend * Math.acos(clamp((l1 * l1 + d * d - l2 * l2) / (2 * l1 * d), -1, 1)), el = pol(sh, a1, l1);
  return [a1, Math.atan2(sh[1] + Math.sin(a) * d - el[1], sh[0] + Math.cos(a) * d - el[0])];
}
const blinkAt = (t, seed = 0) => ((t + hash(seed, 5) * 3) % 3.4) < 0.17;
// a palette pulled toward one colour (night blue, firelight): k = 0 is as drawn
const _fc = {};
function fadeCol(C, to, k, key) {
  if (key && _fc[key]) return _fc[key];
  const o = {}; for (const [n, v] of Object.entries(C)) o[n] = (typeof v === 'string' && v[0] === '#') ? mixv(v, to, k) : v;
  if (key) _fc[key] = o; return o;
}
// person(g, x, y, s, o): x, y = the ground under them, whatever the pose. o: who, flip, lean, bob, tilt, look [x, y], blink, shut (eyes closed, at peace),
// brow, worry, smile, mouth, stride, sit ('floor' | 'kneel' | 'chair'), fade [colour, amount], line (ink colour),
// armL / armR = [upper, lower] angles (PI/2 hangs down), or reachL / reachR = a point on screen for the hand. Returns the hands, head and top on screen.
function person(g, x, y, s, o = {}) {
  const who = o.who || 'mary', C0 = o.col ? Object.assign({}, WHO[who], o.col) : WHO[who], C = o.fade ? fadeCol(C0, o.fade[0], o.fade[1], o.col ? null : who + o.fade[0] + o.fade[1]) : C0;
  const drop = o.sit === 'floor' ? 134 : o.sit === 'kneel' ? 84 : o.sit === 'chair' ? 66 : 0, y0 = y + drop * s;
  const f = o.flip ? -1 : 1, m = mat(x, y0, o.lean ?? 0, s * f, s), T = p => xf(p, m), LW = Math.max(1.3, 2.8 * s);
  const L = o.L || LIGHT, wd = C.wide || 1, INK = o.line || P.ink;
  const body = C.skin, bodySh = C.skinSh, coat = C.coat, coatSh = C.coatSh;
  const low = C.robe ? C.coat : C.trousers, lowSh = C.robe ? C.coatSh : C.trSh;
  const part = (pts, base, sh, seed, ex) => cels(g, T(pts), Object.assign({ base, sh, sw: 8 * s, L, line: INK, lw: LW, seed }, ex));
  const bob = o.bob ?? 0, hipY = -188 + bob, shY = -318 + bob, out = {};
  // what hangs behind: a cloak, a veil, long hair, a monk's hood
  if (C.cloak) part(catmull([[-56 * wd, shY - 4], [56 * wd, shY - 4], [78 * wd, shY + 120], [72 * wd, o.sit ? hipY + 60 : -60], [-72 * wd, o.sit ? hipY + 60 : -60], [-78 * wd, shY + 120]], true, 5), C.cloak, C.cloakSh, 13, { sw: 10 * s });
  if (C.veil) part(catmull([[-50, shY - 80], [50, shY - 80], [64, shY + 60], [54, shY + 150], [-54, shY + 150], [-64, shY + 60]], true, 5), C.veil, C.veilSh, 14, { sw: 7 * s });
  else if (C.cloth) part(catmull([[-50, shY - 80], [50, shY - 80], [60, shY + 20], [50, shY + 62], [-50, shY + 62], [-60, shY + 20]], true, 5), C.cloth, C.clothSh, 14, { sw: 6 * s });
  else if (C.longHair) part(catmull([[-46, shY - 76], [46, shY - 76], [55, shY + 40], [34, shY + 100], [-34, shY + 100], [-55, shY + 40]], true, 5), C.hair, C.hairSh, 14, { sw: 6 * s });
  if (C.cowl) part(ring(0, shY - 30, 54, 50, 18), mixv(coat, '#000000', 0.12), coatSh, 15, { sw: 6 * s });
  // legs, a robe, or a lap
  const hem = gg => { if (C.hem) fillPts(gg, T([[-90, -44], [90, -44], [90, -22], [-90, -22]]), css(C.hem)); };
  if (o.sit === 'floor') part(catmull([[-84, hipY + 36], [-48, hipY], [48, hipY], [84, hipY + 36], [48, hipY + 54], [-48, hipY + 54]], true, 5), low, lowSh, 21, { sw: 9 * s });
  else if (o.sit === 'kneel') part(catmull([[-46, hipY - 30], [46, hipY - 30], [58, hipY + 50], [62, hipY + 104], [-118, hipY + 104], [-112, hipY + 66], [-52, hipY + 40]], true, 5), low, lowSh, 21, { sw: 10 * s });
  else if (o.sit === 'chair') {
    if (C.robe) part(catmull([[-52, hipY], [52, hipY], [60, hipY + 112], [-60, hipY + 112]], true, 4), low, lowSh, 21, { sw: 10 * s });
    else for (const k of [-1, 1]) part(capsule([k * 24, hipY + 14], [k * 24, hipY + 110], 38, 28), low, lowSh, 20 + k);
    if (!C.angel) for (const k of [-1, 1]) part(ring(k * 24 + 8, hipY + 116, 23, 10), C.shoe, C.shoe, 24 + k, { sw: 0 });
  } else if (C.robe) {
    if (!C.angel) for (const k of [-1, 1]) part(ring(k * 18 + 6 + k * (o.stride ?? 0) * 10, -6, 20, 10), C.shoe, C.shoe, 24 + k, { sw: 0 });
    const sw = (o.stride ?? 0) * 8;
    part(C.angel ? catmull([[-36, hipY - 40], [36, hipY - 40], [54, -130], [40, -30], [8 + sw, 26], [-22, -6], [-52, -24], [-56, -130]], true, 5)
      : catmull([[-36 * wd, hipY - 40], [36 * wd, hipY - 40], [58 * wd, -120], [66 * wd + sw, -30], [0, -22], [-66 * wd + sw, -30], [-58 * wd, -120]], true, 5), low, lowSh, 21, { sw: 12 * s, after: hem });
  } else for (const k of [-1, 1]) {
    const foot = [k * 22 * wd + k * (o.stride ?? 0) * 45, -10];
    part(capsule([k * 18 * wd, hipY], foot, 42 * wd, 28), low, lowSh, 20 + k);
    part(ring(foot[0] + 10, -7, 25, 11), C.shoe, C.shoe, 24 + k, { sw: 0 });
  }
  if (C.kilt) part(catmull([[-46, hipY - 10], [46, hipY - 10], [58, hipY + 70], [-58, hipY + 70]], true, 4), coat, coatSh, 23, { sw: 9 * s });
  part(capsule([0, shY - 22], [0, shY + 8], 24, 24), body, bodySh, 28, { sw: 5 * s });
  const torso = catmull([[-42 * wd, shY], [42 * wd, shY], [49 * wd, shY + 70], [45 * wd, hipY + 16], [-45 * wd, hipY + 16], [-49 * wd, shY + 70]], true, 5);
  part(torso, coat, coatSh, 40, { sw: 11 * s, after: gg => {
    fillPts(gg, T([[-13, shY - 4], [13, shY - 4], [0, shY + 22]]), css(body));
    if (C.sash) fillPts(gg, T([[-50 * wd, shY - 6], [-16, shY - 6], [52 * wd, hipY - 10], [52 * wd, hipY + 20], [22, hipY + 20]]), css(C.sash));
    if (C.neck) seam(gg, T(catmull([[-20, shY - 2], [-11, shY + 20], [0, shY + 27], [11, shY + 20], [20, shY - 2]], false, 4)), 5.5 * s, css(C.neck), 42);
    if (C.belt) fillPts(gg, T(rectP(-60 * wd, hipY - 8, 60 * wd, hipY + 6)), css(C.belt));
  } });
  const lean = o.lean ?? 0, toLocal = p => { const dx = p[0] - x, dy = p[1] - y0, c = Math.cos(-lean), sn = Math.sin(-lean); return [(dx * c - dy * sn) / (s * f), (dx * sn + dy * c) / s]; };
  for (const side of [-1, 1]) {
    const key = side < 0 ? 'L' : 'R', sh = [side * 40 * wd, shY + 8], reach = o['reach' + key];
    const a = reach ? ik(sh, toLocal(reach), 64, 58, side * (o['bend' + key] ?? 1)) : (o['arm' + key] || (side < 0 ? [1.74, 1.64] : [1.4, 1.5]));
    const el = pol(sh, a[0], 64), hd = pol(el, a[1], 58);
    part(capsule(sh, el, 33, 28), coat, coatSh, 30 + side); part(capsule(el, hd, 28, 24), coat, coatSh, 33 + side);
    part(ring(hd[0], hd[1], 12.5), C.skin, C.skinSh, 36 + side, { sw: 3 * s });
    out[key] = T([hd])[0];
  }
  if (C.cowl) part(catmull([[-62, shY - 10], [0, shY - 26], [62, shY - 10], [70, shY + 30], [0, shY + 58], [-70, shY + 30]], true, 5), coat, coatSh, 45, { sw: 7 * s });
  // head: its own little frame so it can tilt on the neck
  const mh = mmul(m, mat(0, shY - 14, o.tilt ?? 0)), TH = p => xf(p, mh);
  const hp = (pts, base, sh, seed, ex) => cels(g, TH(pts), Object.assign({ base, sh, sw: 7 * s, L, line: INK, lw: LW, seed }, ex));
  for (const k of [-1, 1]) hp(ring(k * 44, -50, 9, 13, 12), body, bodySh, 62 + k, { sw: 2 * s });
  hp(ring(0, -52, 44, 50, 30), body, bodySh, 64, { sw: 9 * s });
  if (C.bald) { for (const k of [-1, 1]) hp(catmull([[k * 47, -44], [k * 49, -82], [k * 34, -98], [k * 37, -72], [k * 41, -50]], true, 4), C.hair, C.hairSh, 66 + k, { sw: 3 * s }); }
  else hp(rough(catmull([[-47, -56], [-45, -92], [-18, -108], [14, -108], [43, -94], [47, -56], [36, -80], [8, -89], [-22, -85], [-39, -70]], true, 4), 1.4, 7, 6), C.hair, C.hairSh, 66, { sw: 5 * s });
  if (C.beard) hp(catmull([[-42, -44], [-34, -6], [-12, 8 + (C.beardLen || 0)], [12, 8 + (C.beardLen || 0)], [34, -6], [42, -44], [22, -30], [0, -27], [-22, -30]], true, 5), C.beard, mixv(C.beard, '#000000', 0.22), 86, { sw: 5 * s });
  let top = -106;
  if (C.veil) hp(catmull([[-60, 24], [-57, -90], [-22, -117], [22, -117], [57, -90], [60, 24], [44, 12], [43, -68], [8, -91], [-24, -87], [-43, -70], [-44, 12]], true, 4), C.veil, C.veilSh, 67, { sw: 5 * s });
  if (C.cloth) { hp(catmull([[-56, -4], [-55, -90], [-22, -116], [22, -116], [55, -90], [56, -4], [44, -14], [43, -70], [8, -90], [-24, -87], [-43, -72], [-44, -14]], true, 4), C.cloth, C.clothSh, 67, { sw: 5 * s });
    if (C.band) seam(g, TH(catmull([[-50, -88], [-22, -100], [20, -100], [50, -88]], false, 4)), 7 * s, css(C.band), 68); top = -118; }
  if (C.turban) { top = -146; hp(catmull([[-52, -80], [-56, -110], [-32, -136], [0, -146], [32, -136], [56, -110], [52, -80], [20, -92], [-20, -92]], true, 5), C.turban, C.turbanSh, 87, { sw: 7 * s, after: gg => { for (let i = 0; i < 3; i++) seam(gg, TH(catmull([[-50, -92 - i * 14], [0, -112 - i * 13], [50, -96 - i * 12]], false, 4)), 2.4 * s, css(C.turbanSh), 88 + i, 0.9); } });
    fillPts(g, TH(ring(0, -100, 7, 8, 10)), css(C.jewel)); }
  if (C.helmet) { top = -146; hp(rib(catmull([[-44, -106], [-22, -130], [0, -136], [22, -130], [44, -106]], false, 5), 22, 0.15, 0.15), RED, '#84241c', 85, { sw: 3 * s });
    hp(catmull([[-49, -64], [-49, -98], [-24, -116], [24, -116], [49, -98], [49, -64], [38, -40], [34, -78], [-34, -78], [-38, -40]], true, 4), C.helmet, C.helmetSh, 87, { sw: 6 * s }); }
  if (C.angel && o.ring !== false) { g.save(); g.globalAlpha = 0.9; inkLoop(g, TH(ring(0, -132, 40, 11, 26)), 5 * s, { col: css('#ffe9a0'), seed: 5, bias: 0.1 }); g.restore(); top = -146; }
  const lk = o.look || [0, 0], ex = lk[0] * 4.5, ey = lk[1] * 3.5, by = -(o.brow ?? 0) * 6;
  for (const k of [-1, 1]) {
    if (o.blink || o.shut) seam(g, TH([[k * 17 - 7 + ex, -54 + ey], [k * 17 + ex, o.shut ? -50 + ey : -51 + ey], [k * 17 + 7 + ex, -54 + ey]]), 2.6 * s, INK, 70 + k);
    else fillPts(g, TH(ring(k * 17 + ex, -54 + ey, 4.8, 6.4 + (o.brow ?? 0), 12)), css(INK));
    seam(g, TH([[k * 17 - 10, -68 + by + k * (o.worry ?? 0) * 4], [k * 17, -72 + by], [k * 17 + 10, -68 + by - k * (o.worry ?? 0) * 4]]), 2.8 * s, css(C.bald || C.cloth || C.veil || C.turban ? mixv(C.hair, C.skinSh, 0.25) : C.hair), 72 + k);
  }
  seam(g, TH([[3, -48], [9, -38], [2, -35]]), 2.2 * s, css(C.skinSh), 77);
  const sm = o.smile ?? 0.4, op = o.mouth ?? 0, myy = -22;
  if (op > 0.05) fillPts(g, TH(ring(0, myy, 7.5, 2 + 6 * op, 12)), '#5a2a26');
  else seam(g, TH([[-10, myy - 1 - 4 * sm], [0, myy + 1], [10, myy - 1 - 4 * sm]]), 2.6 * s, C.lips ? '#a8484a' : INK, 78);
  out.head = TH([[0, -52]])[0]; out.top = TH([[0, top]])[0]; out.chest = T([[0, shY + 60]])[0]; out.lap = T([[0, hipY + 20]])[0];
  return out;
}
// great feathered wings, drawn behind an angel. spread 0..1, flap -1..1
function wings(g, x, y, s, spread = 1, flap = 0, o = {}) {
  const base = o.base || '#fffaf0', sh = o.sh || '#eed9aa', ln = o.line || '#b8935a';
  for (const k of [-1, 1]) {
    const T = p => xf(p, mmul(mat(x, y - 300 * s, 0, s * k, s), mat(0, 0, -0.25 * flap - 0.5 * (1 - spread))));
    const w = catmull([[0, -20], [34, -150], [104, -236], [186, -250], [244, -196], [262, -80], [246, 60], [214, 180], [180, 296], [150, 214], [122, 330], [96, 226], [66, 300], [46, 176], [14, 90]], true, 4);
    cels(g, T(w), { base, sh, sw: 14 * s, L: LIGHT, line: ln, lw: Math.max(1.2, 2.6 * s), seed: 4 + k, after: gg => {
      for (const [x0, x1, y1] of [[70, 62, 250], [110, 118, 280], [150, 172, 250], [190, 214, 150], [222, 240, 40]]) seam(gg, T(catmull([[x0 - 10, -150], [x0 + 6, 20], [x1, y1]], false, 4)), 2.6 * s, css(sh), x0, 0.9);
      seam(gg, T(catmull([[20, -40], [70, -130], [150, -176], [226, -150]], false, 5)), 4 * s, css(sh), 12, 0.9);
      seam(gg, T(catmull([[30, 10], [90, -60], [170, -90], [236, -70]], false, 5)), 3 * s, css(sh), 13, 0.8); } });
  }
}
// an angel: a figure of light. o as for person, plus spread, flap, glow
function angel(g, x, y, s, t, o = {}) {
  const hov = (o.hover ?? 1) * 8 * s * Math.sin(t * 1.3 + (o.ph || 0));
  if (o.glow !== 0) glow(g, x, y - 260 * s + hov, 520 * s, '#fff2c0', 0.55 * (o.glow ?? 1));
  wings(g, x, y + hov, s, o.spread ?? 1, o.flap ?? 0.25 * Math.sin(t * 1.3 + (o.ph || 0)));
  const r = person(g, x, y + hov, s, Object.assign({ who: 'gabriel', line: '#8a6238', smile: 0.5 }, o));
  if (o.glow !== 0) { g.save(); g.globalCompositeOperation = 'screen'; glow(g, x, y - 250 * s + hov, 300 * s, '#fff0c0', 0.3 * (o.glow ?? 1)); g.restore(); }
  return r;
}
// the child, swaddled: head to the left. (x, y) is the middle of the bundle
function babe(g, x, y, s, o = {}) {
  const T = p => xf(p, mat(x, y, o.rot ?? -0.06, s * (o.flip ? -1 : 1), s)), lw = Math.max(1.2, 2.4 * s);
  if (o.glow) { glow(g, x, y, (o.glowR ?? 260) * s * (1 + 0.4 * o.glow), '#fff0b8', 0.75 * o.glow); }
  cels(g, T(capsule([-8, 0], [74, 6], 50, 30)), { base: '#fbf6ea', sh: '#d9ceb4', sw: 7 * s, L: LIGHT, line: P.ink, lw, seed: 3, after: gg => { for (let i = 0; i < 3; i++) seam(gg, T([[6 + i * 22, -26 + i * 3], [20 + i * 22, 24 - i * 2]]), 2.4 * s, css('#c6b894'), i + 2, 0.9); } });
  cels(g, T(ring(-34, -4, 21, 20, 18)), { base: '#f0c8a0', sh: '#d4a47a', sw: 4 * s, L: LIGHT, line: P.ink, lw, seed: 4 });
  cels(g, T(catmull([[-54, -8], [-48, -24], [-30, -27], [-16, -18], [-30, -20], [-44, -14]], true, 4)), { base: '#fbf6ea', sh: '#d9ceb4', sw: 2 * s, L: LIGHT, line: P.ink, lw: lw * 0.8, seed: 5 });
  for (const k of [-1, 1]) seam(g, T([[-34 + k * 8 - 4, -3], [-34 + k * 8, -1], [-34 + k * 8 + 4, -3]]), 1.8 * s, P.ink, 6 + k);
  seam(g, T([[-37, 7], [-34, 9], [-31, 7]]), 1.6 * s, '#a8484a', 8);
}
