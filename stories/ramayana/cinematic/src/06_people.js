// ---------- the cast of the Ramayana: one jointed drawing for everyone, so proportions never drift between shots ----------
// Local units: feet at (0, 0), about 440 tall, y up is negative. All designs are original, drawn with respect.
const CUE = B.cues;
const LIGHT = { lx: -0.55, ly: -0.83 };
const GOLD = '#e9b83a', GOLDSH = '#b8862a', RED = '#c8372c';
const BASE = { shoe: '#8a5a34', skin: '#c98f62', skinSh: '#a56f48', hair: '#1e1a1c', hairSh: '#0e0c0e', hatCol: GOLD, hatSh: GOLDSH };
const M = (dh, dhSh, o) => Object.assign({}, BASE, { bare: true, trousers: dh, trSh: dhSh }, o);                                 // a man in a dhoti
const Rb = (coat, coatSh, dh, dhSh, o) => Object.assign({}, BASE, { coat, coatSh, trousers: dh, trSh: dhSh }, o);              // a man in a robe
const Wm = (sari, sariSh, border, o) => Object.assign({}, BASE, { dress: true, coat: sari, coatSh: sariSh, sash: border, longHair: true, bindi: true, lips: true }, o);
const Vn = (fur, furSh, dh, dhSh, o) => Object.assign({}, BASE, { vanara: true, bare: true, fur, furSh, skin: '#e9bd92', skinSh: '#c4926a', trousers: dh, trSh: dhSh, shoe: furSh }, o);
const BLUE = { skin: '#5f8fd0', skinSh: '#3f6aa8' }, DUSK = { skin: '#b98056', skinSh: '#98643e' }, WHITE = { hair: '#f1f1ee', hairSh: '#c9c9c6' };
const WHO = {
  // the house of Ayodhya
  rama: M('#f2c230', '#c9962a', Object.assign({ sash: '#e8743a', neck: GOLD, hat: 'mukut', armlet: GOLD, tilak: RED }, BLUE)),
  ramaV: M('#f2c230', '#c9962a', Object.assign({ sash: '#b8763a', neck: '#8a5a34', hat: 'jata', tilak: RED, shoe: '#3f6aa8' }, BLUE)),
  lakshmana: M('#3f6fb8', '#2a4f8a', { skin: '#e3b081', skinSh: '#bd8a5c', sash: '#f1ece0', neck: GOLD, hat: 'mukut', armlet: GOLD }),
  lakshmanaV: M('#3f6fb8', '#2a4f8a', { skin: '#e3b081', skinSh: '#bd8a5c', sash: '#b8763a', neck: '#8a5a34', hat: 'jata', shoe: '#bd8a5c' }),
  bharata: M('#3f8a5a', '#2a643f', { sash: '#f2c230', neck: GOLD, hat: 'mukut', armlet: GOLD }),
  bharataV: M('#3f8a5a', '#2a643f', { sash: '#b8763a', neck: '#8a5a34', hat: 'jata', shoe: '#a56f48' }),
  shatrughna: M('#c8473c', '#8f2f28', { skin: '#d6a172', skinSh: '#b07c50', sash: '#f1ece0', neck: GOLD, hat: 'mukut', armlet: GOLD }),
  dasharatha: Rb('#8f2c3a', '#661e28', '#e9c46a', '#b8962a', Object.assign({ hat: 'mukut', beard: '#f1f1ee', beardLen: 30, neck: GOLD, belt: GOLD }, WHITE)),
  kaushalya: Wm('#f3e7c6', '#cfbf98', '#d9a23a', { hat: 'tiara', neck: GOLD }),
  kaikeyi: Wm('#a03a7a', '#742858', '#e9b83a', { hat: 'tiara', neck: GOLD }),
  sumitra: Wm('#4f9a6a', '#356e4a', '#e9d27a', { hat: 'tiara', neck: GOLD }),
  manthara: Wm('#6a5a6a', '#4a3e4c', '#3a3040', { hair: '#b8b8b6', hairSh: '#8a8a88', veil: '#5a4a5c', veilSh: '#3e3240', bindi: false, longHair: false, lips: false }),
  // Mithila
  janaka: Rb('#f1ece0', '#cfc6b0', '#f1ece0', '#cfc6b0', { hat: 'mukut', hair: '#9a9a9c', hairSh: '#6f6f72', beard: '#9a9a9c', beardLen: 14, neck: GOLD, sash: '#5f8fd0', belt: GOLD }),
  sita: Wm('#d9402c', '#a02a1e', '#f2c230', { hat: 'tiara', neck: GOLD, skin: '#e3b081', skinSh: '#bd8a5c' }),
  sitaV: Wm('#d9402c', '#a02a1e', '#f2c230', { hairFlower: '#f6f1e2', skin: '#e3b081', skinSh: '#bd8a5c', shoe: '#bd8a5c' }),
  // sages and friends
  valmiki: M('#b8763a', '#8a5424', Object.assign({ hat: 'jata', beard: '#f1f1ee', beardLen: 44, sash: '#d9a86a', neck: '#8a5a34', tilak: '#f6f1e2', shoe: '#a56f48' }, WHITE)),
  vishwamitra: M('#e8843a', '#b85f1f', { hat: 'jata', hair: '#4a4442', hairSh: '#2e2a28', beard: '#4a4442', beardLen: 36, sash: '#e8843a', neck: '#8a5a34', tilak: '#f6f1e2', shoe: '#a56f48' }),
  guha: M('#7a5a3a', '#57402a', { skin: '#a8703f', skinSh: '#85562e', hat: 'band', hatCol: RED, hatSh: '#8f2f28', sash: '#c8a05a', neck: '#f1ece0', shoe: '#85562e' }),
  luv: M('#e8a03a', '#b8741f', { skin: '#d6a172', skinSh: '#b07c50', hat: 'jata', sash: '#b8763a', shoe: '#b07c50' }),
  kush: M('#d9c05a', '#a8923a', { skin: '#d6a172', skinSh: '#b07c50', hat: 'jata', sash: '#b8763a', shoe: '#b07c50' }),
  // the vanaras of Kishkindha
  hanuman: Vn('#e07a2c', '#ac551c', '#c8323c', '#8f2028', { hat: 'tiara', neck: GOLD, armlet: GOLD }),
  sugriva: Vn('#d2aa62', '#a07c3e', '#3f6fb8', '#2a4f8a', { neck: GOLD }),
  sugrivaK: Vn('#d2aa62', '#a07c3e', '#3f6fb8', '#2a4f8a', { neck: GOLD, hat: 'mukut' }),
  bali: Vn('#7a5234', '#573822', '#8f2c3a', '#661e28', { hat: 'mukut', neck: GOLD, armlet: GOLD, wide: 1.15 }),
  angada: Vn('#b8763a', '#8a5424', '#5f9a6a', '#42704a', { hat: 'tiara' }),
  jambavan: Vn('#3a2c26', '#241a16', '#6a5a3a', '#4a3e28', { bear: true, skin: '#8a6a52', skinSh: '#6a4e3a', beard: '#e6e6e2', beardLen: 22, wide: 1.12 }),
  nala: Vn('#a88a6a', '#7a6248', '#e8a03a', '#b8741f', { sash: '#e8a03a' }),
  nila: Vn('#5f7396', '#42526e', '#e9d27a', '#b8a04a', { sash: '#e9d27a' }),
  sushena: Vn('#b8a08a', '#8a7460', '#f1ece0', '#cfc6b0', { beard: '#f1f1ee', beardLen: 16, sash: '#f1ece0' }),
  vanara: Vn('#a87a4a', '#7a5632', '#8a6a4a', '#5f4830', {}),
  // the house of Lanka
  ravana: Rb('#7a1e2a', '#541420', '#2a2a3a', '#1c1c28', Object.assign({ heads: true, hat: 'mukut', moustache: '#1e1a1c', neck: GOLD, belt: GOLD, sash: '#e9b83a' }, DUSK)),
  sadhu: M('#e8843a', '#b85f1f', Object.assign({ hat: 'jata', moustache: '#1e1a1c', beard: '#1e1a1c', beardLen: 22, sash: '#e8843a', neck: '#8a5a34', shoe: '#98643e' }, DUSK)),
  kumbhakarna: M('#4a5a7a', '#34405a', Object.assign({ wide: 1.38, moustache: '#1e1a1c', hat: 'crown', sash: '#7a1e2a', neck: GOLD, armlet: GOLD }, DUSK)),
  meghnad: Rb('#33363e', '#22242a', '#7a1e2a', '#541420', Object.assign({ hat: 'mukut', hatCol: '#c9ccd2', hatSh: '#8e9198', moustache: '#1e1a1c', neck: GOLD, belt: '#c9ccd2' }, DUSK)),
  vibhishana: Rb('#f1ece0', '#cfc6b0', '#e9c46a', '#b8962a', Object.assign({ hat: 'tiara', tilak: RED, sash: '#e8a03a', neck: GOLD }, DUSK)),
  vibhishanaK: Rb('#f1ece0', '#cfc6b0', '#e9c46a', '#b8962a', Object.assign({ hat: 'mukut', tilak: RED, sash: '#e8a03a', neck: GOLD }, DUSK)),
  mandodari: Wm('#2f8a7a', '#1f6458', '#e9b83a', { hat: 'tiara', neck: GOLD, skin: '#c08a5e', skinSh: '#9c6a42' }),
  shurpanakha: Wm('#6a3a8a', '#4a2862', '#c8473c', Object.assign({ wild: 0.9, hair: '#3a1e1e', hairSh: '#241010', bindi: false, longHair: false }, DUSK)),
};
function ring(cx, cy, rx, ry = rx, n = 22) { const q = []; for (let i = 0; i < n; i++) { const a = i / n * TAU; q.push([cx + Math.cos(a) * rx, cy + Math.sin(a) * ry]); } return q; }
// two-bone reach: angles for upper and lower arm so the hand lands on tg
function ik(sh, tg, l1, l2, bend) {
  const dx = tg[0] - sh[0], dy = tg[1] - sh[1], d = clamp(Math.hypot(dx, dy), Math.abs(l1 - l2) + 1, l1 + l2 - 1), a = Math.atan2(dy, dx);
  const a1 = a + bend * Math.acos(clamp((l1 * l1 + d * d - l2 * l2) / (2 * l1 * d), -1, 1)), el = pol(sh, a1, l1);
  return [a1, Math.atan2(sh[1] + Math.sin(a) * d - el[1], sh[0] + Math.cos(a) * d - el[0])];
}
const blinkAt = (t, seed = 0) => ((t + hash(seed, 5) * 3) % 3.4) < 0.17;
const SITF = 134, SITC = 66;   // put y = ground + SITF * s for someone sitting on the ground, ground + SITC * s for a seat 120 high
// person(g, x, y, s, o): x, y = feet. o: who, flip, lean, bob, tilt, look [x, y], blink, brow, worry, smile, mouth, stride, sit ('floor' | 'chair'), tail,
// armL / armR = [upper, lower] angles (PI/2 hangs down), or reachL / reachR = a point on screen for the hand. Returns the hands, head and crown top on screen.
function person(g, x, y, s, o = {}) {
  const f = o.flip ? -1 : 1, m = mat(x, y, o.lean ?? 0, s * f, s), T = p => xf(p, m), LW = Math.max(1.3, 2.8 * s);
  const C = Object.assign({}, WHO[o.who || 'rama'], o.col), L = o.L || LIGHT, wd = C.wide || 1;
  const body = C.vanara ? C.fur : C.skin, bodySh = C.vanara ? C.furSh : C.skinSh;
  const coat = C.bare ? body : C.coat, coatSh = C.bare ? bodySh : C.coatSh, slv = (C.bare || C.dress) ? body : coat, slvSh = (C.bare || C.dress) ? bodySh : coatSh;
  const low = C.dress ? C.coat : C.trousers, lowSh = C.dress ? C.coatSh : C.trSh;
  const part = (pts, base, sh, seed, ex) => cels(g, T(pts), Object.assign({ base, sh, sw: 8 * s, L, line: P.ink, lw: LW, seed }, ex));
  const bob = o.bob ?? 0, hipY = -188 + bob, shY = -318 + bob, out = {};
  if (C.vanara && !C.bear) { const sw = o.tail ?? 0, tip = [-84 + sw * 46, hipY - 176];
    part(rib(catmull([[-14, hipY + 4], [-78, hipY + 30], [-124, hipY - 26], [-116 + sw * 22, hipY - 118], tip], false, 6), 26, 0.03, 0.55), C.fur, C.furSh, 12, { sw: 4 * s }); out.tail = T([tip])[0]; }
  if (C.longHair) part(catmull([[-46, shY - 76], [46, shY - 76], [55, shY + 40], [34, shY + 100], [-34, shY + 100], [-55, shY + 40]], true, 5), C.hair, C.hairSh, 14, { sw: 6 * s });
  // legs, a sari, or a lap
  if (o.sit === 'floor') part(catmull([[-80, hipY + 36], [-46, hipY], [46, hipY], [80, hipY + 36], [46, hipY + 54], [-46, hipY + 54]], true, 5), low, lowSh, 21, { sw: 9 * s });
  else if (o.sit === 'chair') {
    if (C.dress) part(catmull([[-50, hipY], [50, hipY], [58, hipY + 112], [-58, hipY + 112]], true, 4), low, lowSh, 21, { sw: 10 * s });
    else for (const k of [-1, 1]) part(capsule([k * 24, hipY + 14], [k * 24, hipY + 110], 38, 28), low, lowSh, 20 + k);
    for (const k of [-1, 1]) part(ring(k * 24 + 8, hipY + 116, 23, 10), C.shoe, C.shoe, 24 + k, { sw: 0 });
    if (!C.dress) part(ring(0, hipY + 10, 54 * wd, 22), low, lowSh, 22);
  } else if (C.dress) {
    for (const k of [-1, 1]) part(ring(k * 16 + 6, -6, 20, 10), C.shoe, C.shoe, 24 + k, { sw: 0 });
    part(catmull([[-36, hipY - 40], [36, hipY - 40], [58, -120], [66, -34], [0, -26], [-66, -34], [-58, -120]], true, 5), low, lowSh, 21, { sw: 12 * s, after: gg => { if (C.sash) fillPts(gg, T([[-70, -44], [70, -44], [70, -20], [-70, -20]]), css(C.sash)); } });
  } else for (const k of [-1, 1]) {
    const foot = [k * 22 * wd + k * (o.stride ?? 0) * 45, -10];
    part(capsule([k * 18 * wd, hipY], foot, 42 * wd, 28), low, lowSh, 20 + k);
    part(ring(foot[0] + 10, -7, 25, 11), C.shoe, C.shoe, 24 + k, { sw: 0 });
  }
  part(capsule([0, shY - 22], [0, shY + 8], 24, 24), body, bodySh, 28, { sw: 5 * s });
  const torso = catmull([[-42 * wd, shY], [42 * wd, shY], [49 * wd, shY + 70], [45 * wd, hipY + 16], [-45 * wd, hipY + 16], [-49 * wd, shY + 70]], true, 5);
  part(torso, coat, coatSh, 40, { sw: 11 * s, after: gg => {
    if (!C.bare) fillPts(gg, T([[-14, shY - 4], [14, shY - 4], [0, shY + (C.dress ? 24 : 40)]]), css(body));
    if (C.sash) fillPts(gg, T([[-50 * wd, shY - 6], [-16, shY - 6], [52 * wd, hipY - 10], [52 * wd, hipY + 20], [22, hipY + 20]]), css(C.sash));
    if (C.neck) { seam(gg, T(catmull([[-22, shY - 2], [-12, shY + 24], [0, shY + 31], [12, shY + 24], [22, shY - 2]], false, 4)), 5.5 * s, css(C.neck), 42); fillPts(gg, T(ring(0, shY + 33, 5.5, 5.5, 10)), css(C.neck)); }
    if (C.belt) fillPts(gg, T(rectP(-60 * wd, hipY - 6, 60 * wd, hipY + 12)), css(C.belt));
  } });
  const toLocal = p => { const dx = p[0] - x, dy = p[1] - y, c = Math.cos(-(o.lean ?? 0)), sn = Math.sin(-(o.lean ?? 0)); return [(dx * c - dy * sn) / (s * f), (dx * sn + dy * c) / s]; };
  for (const side of [-1, 1]) {
    const key = side < 0 ? 'L' : 'R', sh = [side * 40 * wd, shY + 8], reach = o['reach' + key];
    const a = reach ? ik(sh, toLocal(reach), 64, 58, side * (o['bend' + key] ?? 1)) : (o['arm' + key] || (side < 0 ? [1.74, 1.64] : [1.4, 1.5]));
    const el = pol(sh, a[0], 64), hd = pol(el, a[1], 58);
    part(capsule(sh, el, 31, 25), slv, slvSh, 30 + side); part(capsule(el, hd, 25, 19), slv, slvSh, 33 + side);
    if (C.armlet) fillPts(g, T(capsule(pol(sh, a[0], 26), pol(sh, a[0], 36), 31, 30, 0, 3)), css(C.armlet));
    part(ring(hd[0], hd[1], 12.5), C.skin, C.skinSh, 36 + side, { sw: 3 * s });
    out[key] = T([hd])[0];
  }
  // head: its own little frame so it can tilt on the neck
  const mh = mmul(m, mat(0, shY - 14, o.tilt ?? 0)), TH = p => xf(p, mh);
  const hp = (pts, base, sh, seed, ex) => cels(g, TH(pts), Object.assign({ base, sh, sw: 7 * s, L, line: P.ink, lw: LW, seed }, ex));
  const wild = C.wild || 0;
  if (C.heads) for (const k of [-1, 1]) for (let i = (k < 0 ? 4 : 5); i >= 1; i--) {   // Ravana's other nine heads, the farthest first
    const r = 31 * Math.pow(0.91, i), cx = k * (36 + 37 * i), cy = -50 + 4 * i;
    hp([[cx - r, cy - r * 0.6], [cx - r * 0.9, cy - r * 1.75], [cx - r * 0.3, cy - r * 1.3], [cx, cy - r * 2.05], [cx + r * 0.3, cy - r * 1.3], [cx + r * 0.9, cy - r * 1.75], [cx + r, cy - r * 0.6]], C.hatCol, C.hatSh, 50 + i, { sw: 3 * s });
    hp(ring(cx, cy, r, r * 1.12, 18), C.skin, C.skinSh, 55 + i + k, { sw: 5 * s });
    for (const e of [-1, 1]) fillPts(g, TH(ring(cx + e * r * 0.38, cy - 2, 2.6, 3.4, 8)), css(P.ink));
    seam(g, TH([[cx - r * 0.42, cy + r * 0.52], [cx, cy + r * 0.38], [cx + r * 0.42, cy + r * 0.52]]), 3.4 * s, css(C.hair), 57);
  }
  if (wild) hp(scallop(0, -66, 54 + 15 * wild, 91, 9, 0.96), C.hair, C.hairSh, 60, { sw: 10 * s });
  if (C.bear) for (const k of [-1, 1]) hp(ring(k * 34, -96, 16, 15, 12), C.fur, C.furSh, 61 + k, { sw: 3 * s });
  for (const k of [-1, 1]) hp(ring(k * (C.vanara && !C.bear ? 47 : 44), -50, C.vanara && !C.bear ? 13 : 9, C.vanara && !C.bear ? 17 : 13, 12), C.vanara ? C.skin : body, C.vanara ? C.skinSh : bodySh, 62 + k, { sw: 2 * s });
  hp(ring(0, -52, 44, 50, 30), body, bodySh, 64, { sw: 9 * s });
  if (C.vanara) hp(catmull([[-31, -66], [-14, -76], [0, -68], [14, -76], [31, -66], [35, -38], [22, -12], [0, -5], [-22, -12], [-35, -38]], true, 5), C.skin, C.skinSh, 65, { sw: 5 * s, lw: LW * 0.6 });
  else if (wild < 0.5) hp(rough(catmull([[-47, -56], [-45, -92], [-18, -108], [14, -108], [43, -94], [47, -56], [36, -80], [8, -89], [-22, -85], [-39, -70]], true, 4), 1.4, 7, 6), C.hair, C.hairSh, 66, { sw: 5 * s });
  if (C.veil) hp(catmull([[-52, -34], [-52, -92], [-20, -115], [20, -115], [52, -92], [52, -34], [41, -76], [8, -92], [-24, -88], [-43, -72]], true, 4), C.veil, C.veilSh, 67, { sw: 5 * s });
  if (C.beard) hp(catmull([[-42, -44], [-34, -6], [-12, 8 + (C.beardLen || 0)], [12, 8 + (C.beardLen || 0)], [34, -6], [42, -44], [22, -30], [0, -27], [-22, -30]], true, 5), C.beard, mixv(C.beard, '#000000', 0.25), 86, { sw: 5 * s });
  let top = -106;
  if (C.hat === 'mukut') { top = -180; hp([[-46, -86], [-51, -111], [-34, -106], [-27, -140], [-10, -150], [0, -180], [10, -150], [27, -140], [34, -106], [51, -111], [46, -86]], C.hatCol, C.hatSh, 87, { sw: 5 * s }); fillPts(g, TH(ring(0, -100, 6.5, 6.5, 10)), css(RED)); fillPts(g, TH(ring(0, -134, 4.5, 4.5, 10)), css('#3f9a6a')); }
  if (C.hat === 'crown') { top = -134; hp([[-46, -88], [-50, -118], [-30, -104], [-16, -134], [0, -106], [16, -134], [30, -104], [50, -118], [46, -88]], C.hatCol, C.hatSh, 87, { sw: 5 * s }); fillPts(g, TH(ring(0, -98, 6, 6, 10)), css(RED)); }
  if (C.hat === 'tiara') { top = -124; hp([[-45, -89], [-43, -105], [-22, -101], [0, -124], [22, -101], [43, -105], [45, -89]], C.hatCol, C.hatSh, 87, { sw: 4 * s }); fillPts(g, TH(ring(0, -102, 5, 5, 10)), css(RED)); }
  if (C.hat === 'jata') { top = -140; hp(ring(0, -117, 21, 23, 14), C.hair, C.hairSh, 87, { sw: 4 * s }); seam(g, TH([[-17, -103], [0, -99], [17, -103]]), 3.5 * s, css('#b8763a'), 88); }
  if (C.hat === 'band') hp(catmull([[-47, -78], [-45, -92], [0, -100], [45, -92], [47, -78], [0, -86]], true, 4), C.hatCol, C.hatSh, 87, { sw: 3 * s });
  if (C.hairFlower) for (let i = 0; i < 5; i++) fillPts(g, TH(ring(34 + 7 * Math.cos(i * 1.26), -92 + 7 * Math.sin(i * 1.26), 5, 5, 8)), css(C.hairFlower));
  const lk = o.look || [0, 0], ex = lk[0] * 4.5, ey = lk[1] * 3.5, by = -(o.brow ?? 0) * 6;
  for (const k of [-1, 1]) {
    if (o.blink) seam(g, TH([[k * 17 - 7 + ex, -54 + ey], [k * 17 + ex, -51 + ey], [k * 17 + 7 + ex, -54 + ey]]), 2.6 * s, P.ink, 70 + k);
    else fillPts(g, TH(ring(k * 17 + ex, -54 + ey, 4.8, 6.4 + (o.brow ?? 0), 12)), css(P.ink));
    seam(g, TH([[k * 17 - 10, -68 + by + k * (o.worry ?? 0) * 4], [k * 17, -72 + by], [k * 17 + 10, -68 + by - k * (o.worry ?? 0) * 4]]), 2.8 * s, css(C.vanara ? C.furSh : C.hair), 72 + k);
  }
  if (C.bindi) fillPts(g, TH(ring(0, -76, 3.6, 3.6, 10)), css(RED));
  if (C.tilak) seam(g, TH([[0, -86], [0, -72]]), 4 * s, css(C.tilak), 75);
  seam(g, TH([[3, -48], [9, -38], [2, -35]]), 2.2 * s, css(C.skinSh), 77);
  const sm = o.smile ?? 0.4, op = o.mouth ?? 0, myy = -22;
  if (C.moustache) hp(rib(catmull([[-27, -22], [-12, -32], [0, -30], [12, -32], [27, -22]], false, 4), 13, 0.3, 0.3), C.moustache, C.moustache, 80, { sw: 0, lw: LW * 0.5 });
  if (op > 0.05) fillPts(g, TH(ring(0, myy, 7.5, 2 + 6 * op, 12)), '#5a2a26');
  else seam(g, TH([[-10, myy - 1 - 4 * sm], [0, myy + 1], [10, myy - 1 - 4 * sm]]), 2.6 * s, C.lips ? '#a8484a' : P.ink, 78);
  out.head = TH([[0, -52]])[0]; out.top = TH([[0, top]])[0];
  return out;
}
