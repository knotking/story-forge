// ---------- the cast of the Mahabharata: one jointed drawing for everyone (the figure shared with the Ramayana and Krishna films), so proportions never drift ----------
// Local units: feet at (0, 0), about 440 tall, y up is negative. All designs are original, drawn with respect. Krishna and Arjuna look as they do in "कृष्ण की कथा".
const CUE = B.cues;
const LIGHT = { lx: -0.55, ly: -0.83 };
const GOLD = '#e9b83a', GOLDSH = '#b8862a', RED = '#c8372c';
const BASE = { shoe: '#8a5a34', skin: '#c98f62', skinSh: '#a56f48', hair: '#1e1a1c', hairSh: '#0e0c0e', hatCol: GOLD, hatSh: GOLDSH };
const M = (dh, dhSh, o) => Object.assign({}, BASE, { bare: true, trousers: dh, trSh: dhSh }, o);                                 // a man in a dhoti
const Rb = (coat, coatSh, dh, dhSh, o) => Object.assign({}, BASE, { coat, coatSh, trousers: dh, trSh: dhSh }, o);              // a man in a robe
const Wm = (sari, sariSh, border, o) => Object.assign({}, BASE, { dress: true, coat: sari, coatSh: sariSh, sash: border, longHair: true, bindi: true, lips: true }, o);
const Vn = (fur, furSh, dh, dhSh, o) => Object.assign({}, BASE, { vanara: true, bare: true, fur, furSh, skin: '#e9bd92', skinSh: '#c4926a', trousers: dh, trSh: dhSh, shoe: furSh }, o);
const BLUE = { skin: '#5f8fd0', skinSh: '#3f6aa8' }, DUSK = { skin: '#b98056', skinSh: '#98643e' }, WHITE = { hair: '#f1f1ee', hairSh: '#c9c9c6' };
const KB = { skin: '#4f7fc8', skinSh: '#345a9c', feather: true, curl: true, ear: GOLD, neck: '#f6f1e2', tilak: '#f6e9b0' };     // Krishna at every age: blue-dark skin, yellow cloth, a peacock feather
const FAIR = { skin: '#e3b081', skinSh: '#bd8a5c' };
const MOU = '#1e1a1c', GREY = { hair: '#b0b0b0', hairSh: '#84848a' }, BEAD = '#8a5a34', SILVER = '#c9ccd2', SILVERSH = '#8e9198';
const PRINCE = { neck: GOLD, belt: GOLD, hat: 'crown' }, FOREST = { hat: 'jata', neck: BEAD };
const WHO = {
  // Krishna, as in "कृष्ण की कथा": the king of Dwarka and Arjuna's charioteer
  krishnaK: M('#f2c230', '#c9962a', Object.assign({ hat: 'mukut', sash: '#d9502c', armlet: GOLD, belt: GOLD }, KB, { neck: GOLD })),
  // the five Pandavas. Each keeps one colour in court, in the forest and in disguise: white and gold, orange, red, green, teal
  yudhi: Rb('#f1ece0', '#cfc6b0', '#e9c46a', '#b8962a', Object.assign({ sash: '#e9c46a' }, PRINCE)),
  bhima: Rb('#d98a3a', '#a5621f', '#7a3c2c', '#562a1e', Object.assign({ wide: 1.26, moustache: MOU }, PRINCE)),
  arjuna: Rb('#c8473c', '#8f2f28', '#f1ece0', '#cfc6b0', Object.assign({ hat: 'crown', neck: GOLD, belt: GOLD, sash: '#e9c46a' }, FAIR)),
  nakula: Rb('#5f9a6a', '#42704a', '#f1ece0', '#cfc6b0', Object.assign({ sash: '#f1ece0' }, PRINCE)),
  sahadeva: Rb('#4f8a9a', '#36626e', '#f1ece0', '#cfc6b0', Object.assign({ sash: '#f6dc8a' }, PRINCE)),
  yudhiV: M('#efe6cc', '#c2b894', Object.assign({ sash: '#e9c46a', shoe: '#a56f48' }, FOREST)),
  bhimaV: M('#d98a3a', '#a5621f', Object.assign({ wide: 1.26, moustache: MOU, sash: '#7a3c2c', shoe: '#a56f48' }, FOREST)),
  arjunaV: M('#c8473c', '#8f2f28', Object.assign({ sash: '#e9c46a', shoe: '#bd8a5c' }, FOREST, FAIR)),
  nakulaV: M('#5f9a6a', '#42704a', Object.assign({ sash: '#f1ece0', shoe: '#a56f48' }, FOREST)),
  sahadevaV: M('#4f8a9a', '#36626e', Object.assign({ sash: '#f6dc8a', shoe: '#a56f48' }, FOREST)),
  arjunaB: M('#f1ece0', '#cfc6b0', Object.assign({ hat: 'jata', thread: '#f6f1e2', sash: '#c8473c', shoe: '#bd8a5c' }, FAIR)),          // Arjuna dressed as a brahmin at the swayamvara
  // the year in hiding at Virata's court
  kanka: Rb('#efe6cc', '#c2b894', '#e9c46a', '#b8962a', { hat: 'turban', hatCol: '#e9c46a', hatSh: '#b8962a', sash: '#e9c46a', neck: BEAD }),
  ballava: M('#d98a3a', '#a5621f', { wide: 1.26, moustache: MOU, hat: 'band', hatCol: '#f1ece0', hatSh: '#cfc6b0', sash: '#f1ece0', shoe: '#a56f48' }),
  brihannala: Wm('#c8473c', '#8f2f28', '#e9c46a', Object.assign({ hairFlower: '#f6f1e2', neck: GOLD, lips: false }, FAIR)),
  granthika: Rb('#5f9a6a', '#42704a', '#e6dcc0', '#b8ae90', { hat: 'turban', hatCol: '#8a5a34', hatSh: '#5f3c20', sash: '#f1ece0' }),
  tantipala: Rb('#4f8a9a', '#36626e', '#e6dcc0', '#b8ae90', { hat: 'turban', hatCol: '#f6dc8a', hatSh: '#c2a84e', sash: '#f6dc8a' }),
  sairandhri: Wm('#a8485a', '#7a3040', '#d9c490', DUSK),
  // the elders of Hastinapura
  vyasa: M('#b8763a', '#8a5424', Object.assign({ hat: 'jata', beard: '#f1f1ee', beardLen: 44, sash: '#d9a86a', neck: BEAD, tilak: '#f6f1e2', shoe: '#98643e' }, DUSK, WHITE)),
  dhritarashtra: Rb('#3f4f7a', '#2a3658', '#8a7a5a', '#62563e', Object.assign({ hat: 'mukut', beard: '#b0b0b0', beardLen: 18, neck: GOLD, belt: GOLD, sash: '#e9c46a', blind: true }, GREY)),
  pandu: Rb('#8fb0d8', '#6688b0', '#f1ece0', '#cfc6b0', { neck: GOLD, belt: GOLD, sash: '#f1ece0', skin: '#efd2b0', skinSh: '#cfa880' }),
  gandhari: Wm('#3a3f7a', '#282c58', '#e9b83a', { hat: 'tiara', neck: GOLD, blindfold: '#f6f1e2' }),
  kunti: Wm('#f1ece0', '#cfc6b0', '#d9a23a', { veil: '#f1ece0', veilSh: '#cfc6b0', hair: '#6a6466', hairSh: '#4a4446', longHair: false, neck: BEAD }),
  bhishma: Rb('#f6f4ee', '#cfcdc6', '#f6f4ee', '#cfcdc6', Object.assign({ hat: 'crown', hatCol: SILVER, hatSh: SILVERSH, beard: '#f1f1ee', beardLen: 46, sash: '#b8bcc4', belt: '#b8bcc4', neck: SILVER }, WHITE)),
  drona: Rb('#f1ece0', '#cfc6b0', '#d98a3a', '#a5621f', { hat: 'jata', hair: '#d9d6d0', hairSh: '#a8a6a0', beard: '#d9d6d0', beardLen: 22, sash: '#d98a3a', thread: '#8a5a34', tilak: '#c8372c' }),
  vidura: Rb('#c9b88a', '#9a8a62', '#e6dcc0', '#b8ae90', Object.assign({ hat: 'turban', hatCol: '#f1ece0', hatSh: '#cfc6b0', beard: '#b0b0b0', beardLen: 12, sash: '#8a7a52' }, GREY)),
  // the Kauravas and their friends
  duryodhana: Rb('#5a3a7a', '#3e2858', '#33363e', '#22242a', Object.assign({ hat: 'crown', moustache: MOU, neck: GOLD, belt: GOLD, wide: 1.14 }, DUSK)),
  dushasana: Rb('#7a2c4a', '#561e34', '#33363e', '#22242a', Object.assign({ hat: 'crown', hatCol: SILVER, hatSh: SILVERSH, moustache: MOU, belt: SILVER, wide: 1.1 }, DUSK)),
  kaurava: Rb('#6a4a86', '#4a3262', '#3a3c46', '#26282e', Object.assign({ hat: 'band', hatCol: SILVER, hatSh: SILVERSH, moustache: MOU }, DUSK)),
  shakuni: Rb('#3a5a4a', '#283f34', '#2e2a3a', '#1e1c28', { hat: 'turban', hatCol: '#2e2a3a', hatSh: '#1e1c28', moustache: MOU, beard: MOU, beardLen: 16, wide: 0.9, sash: '#8a8d94', skin: '#d0a078', skinSh: '#aa7c56' }),
  karna: Rb('#e9b83a', '#b8862a', '#b8472c', '#82301e', { hat: 'crown', ear: GOLD, neck: '#f6dc8a', belt: '#b8472c', sash: '#f6dc8a' }),
  karnaY: Rb('#e9b83a', '#b8862a', '#b8472c', '#82301e', { hat: 'band', hatCol: '#b8472c', hatSh: '#82301e', ear: GOLD, neck: '#f6dc8a', belt: '#b8472c', sash: '#f6dc8a' }),   // before the crown of Anga
  // Panchala, and those who come later
  draupadi: Wm('#c2334e', '#8f2238', '#e9b83a', Object.assign({ hat: 'tiara', neck: GOLD }, DUSK)),
  draupadiV: Wm('#c2334e', '#8f2238', '#d9a86a', Object.assign({ neck: BEAD, shoe: '#98643e' }, DUSK)),
  drupada: Rb('#3f8a5a', '#2a643f', '#e9c46a', '#b8962a', Object.assign({ hat: 'mukut', moustache: '#b0b0b0', neck: GOLD, belt: GOLD }, GREY)),
  abhimanyu: Rb('#e8743a', '#b0501f', '#f1ece0', '#cfc6b0', Object.assign({ hat: 'tiara', neck: GOLD, belt: GOLD, sash: '#e9c46a', headK: 1.1 }, FAIR)),
  indra: Rb('#f6f1e2', '#d9cfae', '#5f8fd0', '#3f6aa8', Object.assign({ hat: 'mukut', neck: GOLD, belt: GOLD, armlet: GOLD, sash: '#e9b83a' }, FAIR)),
  dharma: Rb('#f6e9b0', '#d9c47a', '#f6f1e2', '#d9cfae', Object.assign({ hat: 'mukut', neck: GOLD, belt: GOLD, sash: '#e8843a', tilak: '#c8372c' }, FAIR)),
};
const YOUNG = { hat: 'band', headK: 1.14 }, NOHAT = { hat: null };   // the princes as boys; a crown taken off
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
  const C = Object.assign({}, WHO[o.who || 'krishnaK'], o.col), L = o.L || LIGHT, wd = C.wide || 1;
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
    if (C.thread) seam(gg, T(catmull([[-30 * wd, shY], [10, shY + 70], [40 * wd, hipY + 4]], false, 4)), 3 * s, css(C.thread), 43);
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
  const mh = mmul(m, mat(0, shY - 14, o.tilt ?? 0, o.headK ?? C.headK ?? 1)), TH = p => xf(p, mh);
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
  if (C.hat === 'turban') { top = -150; hp(scallop(0, -112, 50, 31, 7, 0.9), C.hatCol, C.hatSh, 87, { sw: 8 * s }); hp(ring(0, -92, 49, 10, 16), C.hatCol, C.hatSh, 88, { sw: 3 * s }); }
  if (C.hat === 'band') hp(catmull([[-47, -78], [-45, -92], [0, -100], [45, -92], [47, -78], [0, -86]], true, 4), C.hatCol, C.hatSh, 87, { sw: 3 * s });
  if (C.curl) for (const k of [-1, 1]) { hp(ring(k * 47, -34, 8, 11, 10), C.hair, C.hairSh, 90 + k, { sw: 2 * s }); hp(ring(k * 44, -18, 6, 8, 10), C.hair, C.hairSh, 92 + k, { sw: 2 * s }); }
  if (C.ear) for (const k of [-1, 1]) fillPts(g, TH(ring(k * 50, -40, 4.5, 4.5, 8)), css(C.ear));
  if (C.feather) { const mk = C.hat === 'mukut', fy = mk ? -96 : -100; if (!mk) top = fy - 104;      // the peacock feather, always on the same side
    const FT = p => TH(mk ? xf(p, mat(7, -28, 0.3, 0.85)) : p);
    seam(g, FT(catmull([[12, fy + 4], [22, fy - 40], [30, fy - 76]], false, 4)), 3.2 * s, css('#6a8a4a'), 94);
    cels(g, FT(catmull([[30, fy - 104], [48, fy - 84], [44, fy - 56], [30, fy - 44], [15, fy - 58], [12, fy - 86]], true, 5)), { base: '#3f9a6a', sh: '#2a6a4a', sw: 3 * s, L, line: P.ink, lw: LW * 0.7, seed: 95 });
    fillPts(g, FT(ring(30, fy - 76, 10, 14, 12)), css('#d9a83a')); fillPts(g, FT(ring(30, fy - 75, 7, 10, 12)), css('#2f4fb0')); fillPts(g, FT(ring(30, fy - 72, 3.4, 5, 10)), css('#1a2a5a')); }
  if (C.hairFlower) for (let i = 0; i < 5; i++) fillPts(g, TH(ring(34 + 7 * Math.cos(i * 1.26), -92 + 7 * Math.sin(i * 1.26), 5, 5, 8)), css(C.hairFlower));
  const lk = o.look || [0, 0], ex = lk[0] * 4.5, ey = lk[1] * 3.5, by = -(o.brow ?? 0) * 6;
  for (const k of [-1, 1]) {
    if (C.blindfold) continue;
    if (o.blink || C.blind) seam(g, TH([[k * 17 - 7 + ex, -54 + ey], [k * 17 + ex, -51 + ey], [k * 17 + 7 + ex, -54 + ey]]), 2.6 * s, P.ink, 70 + k);
    else fillPts(g, TH(ring(k * 17 + ex, -54 + ey, 4.8, 6.4 + (o.brow ?? 0), 12)), css(P.ink));
    seam(g, TH([[k * 17 - 10, -68 + by - k * (o.worry ?? 0) * 4], [k * 17, -72 + by], [k * 17 + 10, -68 + by + k * (o.worry ?? 0) * 4]]), 2.8 * s, css(C.vanara ? C.furSh : C.hair), 72 + k);
  }
  if (C.blindfold) hp(catmull([[-46, -62], [0, -65], [46, -62], [46, -45], [0, -47], [-46, -45]], true, 4), C.blindfold, mixv(C.blindfold, '#6a6a80', 0.3), 74, { sw: 3 * s, lw: LW * 0.6 });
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
