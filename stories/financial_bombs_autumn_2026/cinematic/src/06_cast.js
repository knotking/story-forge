// ---------- the cast of "The Financial Bombs of Autumn 2026": Mara the saver, her basket of eggs, the bombs and the paper cards. All original designs. ----------
// Every character and prop is one drawing driven by a pose, so proportions never drift between shots. Local units, feet at (0, 0), y up is negative.
const CUE = B.cues;
const LIGHT = { lx: -0.55, ly: -0.83 };
const NAR = i => (B.narration || [])[i] || { t: 0, d: 1 };
const said = (i, f) => NAR(i).t + NAR(i).d * f;                         // the moment a fraction of the way through spoken line i
const SEQ = Object.keys(CUE).filter(k => k.startsWith('s-')).map(k => k.slice(2)).sort((a, b) => CUE['s-' + a] - CUE['s-' + b]);
const ST = name => CUE['s-' + name];                                    // a shot's start
const EN = name => { const i = SEQ.indexOf(name); return i < SEQ.length - 1 ? CUE['s-' + SEQ[i + 1]] : DUR; };   // and its end
const LN = name => { const i = (B.narration || []).findIndex(n => n.t >= ST(name) - 1e-6); return i < 0 ? 0 : i; };   // the first line spoken in a shot
const sd = (name, k, f) => said(LN(name) + k, f);                       // a moment in the k-th line of a shot
const rectP = (x0, y0, x1, y1) => [[x0, y0], [x1, y0], [x1, y1], [x0, y1]];
function ring(cx, cy, rx, ry = rx, n = 22) { const q = []; for (let i = 0; i < n; i++) { const a = i / n * TAU; q.push([cx + Math.cos(a) * rx, cy + Math.sin(a) * ry]); } return q; }
// two-bone reach: angles for upper and lower arm so the hand lands on tg
function ik(sh, tg, l1, l2, bend) {
  const dx = tg[0] - sh[0], dy = tg[1] - sh[1], d = clamp(Math.hypot(dx, dy), Math.abs(l1 - l2) + 1, l1 + l2 - 1), a = Math.atan2(dy, dx);
  const a1 = a + bend * Math.acos(clamp((l1 * l1 + d * d - l2 * l2) / (2 * l1 * d), -1, 1)), el = pol(sh, a1, l1);
  return [a1, Math.atan2(sh[1] + Math.sin(a) * d - el[1], sh[0] + Math.cos(a) * d - el[0])];
}
const blinkAt = (t, seed = 0) => ((t + hash(seed, 5) * 3) % 3.4) < 0.17;
const SERIF = 'Georgia, "Times New Roman", serif';
function txt(g, s, x, y, size, col, a = 1, o = {}) {
  if (a <= 0) return; g.save(); g.font = `${o.italic ? 'italic ' : ''}${o.weight || 600} ${size}px ${o.font || SERIF}`; g.textAlign = o.align || 'center'; g.textBaseline = 'middle';
  if (o.rot) { g.translate(x, y); g.rotate(o.rot); x = 0; y = 0; }
  g.fillStyle = css(col, a); g.fillText(s, x, y); g.restore();
}
function glowDot(g, x, y, R, col, a) { if (a <= 0 || R <= 0) return; const k = g.createRadialGradient(x, y, 0, x, y, R); k.addColorStop(0, css(col, a)); k.addColorStop(1, css(col, 0)); g.fillStyle = k; g.beginPath(); g.arc(x, y, R, 0, TAU); g.fill(); }
const windAt = t => 0.4 + 0.3 * n1(t * 0.45, 5) + 0.12 * n1(t * 1.7, 6);

// ---- the basket: wicker, with a hoop handle and a heap of eggs. Origin is the middle of the rim; the rim is 200 units wide.
// o: mode 'cap' (ten big eggs among many small) | 'equal' (every egg the same), fill 0..1 (how many eggs are in), big 0..1 (the big eggs grown), hl 0..1 (big eggs lit), sink, tilt, handle
const BSK = { wick: '#c9975a', wickSh: '#9a6c38', wickLt: '#e6c088', wickLtSh: '#c09456', inside: '#553a22' };
const EGGCOL = [['#f6eedb', '#d6c9ae'], ['#ecdfc4', '#cbb995'], ['#e3e9e1', '#bdc7c1'], ['#f2dcc8', '#d2b49a']];
const EGGS = (() => {
  const r = RNG(5), dome = x => 128 * Math.sqrt(Math.max(0, 1 - (x / 104) * (x / 104)));
  const big = [[-56, -26, 31], [-6, -40, 37], [48, -30, 32], [-34, -80, 27], [20, -88, 30], [70, -68, 22], [-78, -60, 21], [-6, -120, 22], [42, -122, 19], [-46, -118, 18]].map(([x, y, R], i) => ({ x, y, R, big: true, rot: (hash(i, 3) - 0.5) * 0.5, ci: i, ord: hash(i, 7) * 0.5 }));
  const cap = big.slice(); let n = 0;
  for (let i = 0; i < 900 && n < 74; i++) {
    const x = (r() * 2 - 1) * 96, y = 8 - r() * (dome(x) + 4), R = 7 + r() * 3.2; let free = true, fillr = false;
    for (const b of big) { const d = Math.hypot(x - b.x, y - b.y); if (d < b.R * 0.62) { free = false; fillr = d > 6; break; } if (d < b.R + R * 0.2) free = free && true; }
    for (const e of cap) if (!e.big && Math.hypot(x - e.x, y - e.y) < (R + e.R) * 0.62) { free = false; fillr = false; break; }
    if (free || fillr) { cap.push({ x, y, R, rot: (r() - 0.5) * 0.9, ci: Math.floor(r() * 4), ord: r(), filler: !free }); if (free) n++; }
  }
  const eq = [];
  for (let j = 0; j < 6; j++) { const y = -2 - j * 21.5, hw = 94 * Math.sqrt(Math.max(0, 1 - Math.pow(j * 21.5 / 138, 2))), k = Math.max(1, Math.floor(2 * hw / 23.5)); for (let i = 0; i < k; i++) eq.push({ x: (i - (k - 1) / 2) * 23.5 + (r() - 0.5) * 3, y: y + (r() - 0.5) * 4, R: 12, rot: (r() - 0.5) * 0.7, ci: Math.floor(r() * 4), ord: r() }); }
  const srt = L => L.sort((a, b) => (a.y + (a.big ? a.R * 0.5 : a.R)) - (b.y + (b.big ? b.R * 0.5 : b.R)));
  return { cap: srt(cap), equal: srt(eq) };
})();
function basketP(g, x, y, s, o = {}) {
  const m = mat(x, y, o.tilt ?? 0, s), T = p => xf(p, m), LW = Math.max(0.9, 2.6 * s), simple = s < 0.55, L = LIGHT, fill = o.fill ?? 1, bg = o.big ?? 1, hl = o.hl ?? 0, sink = o.sink ?? 0;
  if (o.handle !== false) cels(g, T(rib(catmull([[-95, 6], [-84, -104], [0, -188], [84, -104], [95, 6]], false, 8), 1, 0, 1, () => 15)), { base: BSK.wick, sh: BSK.wickSh, sw: 5 * s, L, line: P.ink, lw: LW, seed: 2 });
  fillPts(g, T(ring(0, 0, 100, 17, 28)), css(BSK.inside));
  for (const e of EGGS[o.mode === 'equal' ? 'equal' : 'cap']) {
    if (simple && !e.big && e.R < 8.5) continue;
    let R = e.big ? lerp(9, e.R, bg) : e.filler ? e.R * (1 - bg) : e.R; R *= E.out3(clamp((fill - e.ord * 0.8) * 9)); if (R < 1.2) continue;
    const ey = e.y + (e.big ? sink * 9 : sink * 4), pts = T(xf(ring(0, 0, R * 0.8, R, simple ? 10 : 18), mat(e.x, ey, e.rot)));
    if (e.big && hl > 0) { const c = T([[e.x, ey]])[0]; glowDot(g, c[0], c[1], R * 1.9 * s, '#ffe9a8', 0.55 * hl); }
    const col = e.big ? [mixv('#ecc67c', '#ffd15e', hl), mixv('#c79a48', '#d99a2e', hl)] : EGGCOL[e.ci];
    cels(g, pts, { base: col[0], sh: col[1], sw: R * 0.3 * s, L, line: P.ink, lw: Math.max(0.7, (e.big ? 2.3 : 1.5) * s), seed: 3 + e.ci });
  }
  const body = catmull([[-100, 0], [-60, 13], [0, 18], [60, 13], [100, 0], [93, 50], [75, 97], [0, 105], [-75, 97], [-93, 50]], true, 5);
  cels(g, T(body), { base: BSK.wick, sh: BSK.wickSh, sw: 13 * s, L, line: P.ink, lw: LW, seed: 5, after: gg => {
    if (simple) return;
    for (let v = 1; v <= 4; v++) { const yv = 14 + v * 19, hw = 100 - v * 6; seam(gg, T(catmull([[-hw, yv - 14], [-hw * 0.5, yv], [0, yv + 4], [hw * 0.5, yv], [hw, yv - 14]], false, 5)), 2.2 * s, css(BSK.wickSh), 20 + v, 0.85);
      for (let i = -5; i <= 5; i++) { const xx = (i + (v % 2) * 0.5) * 17, yy = yv - 12 + 4 * (1 - Math.pow(xx / hw, 2)) * 4; seam(gg, T([[xx, yy - 5], [xx + 1, yy + 3], [xx, yy + 9]]), 1.7 * s, css(BSK.wickSh), 30 + i + v * 13, 0.6); } }
  } });
  cels(g, T(rib(catmull([[-103, -2], [-60, 12], [0, 17], [60, 12], [103, -2]], false, 6), 1, 0, 1, () => 14)), { base: BSK.wickLt, sh: BSK.wickLtSh, sw: 4 * s, L, line: P.ink, lw: LW, seed: 7 });
}

// ---- Mara: a saver out walking in a teal coat and a mustard scarf, her hair in a bun, a basket on her arm. About 355 units tall.
// o: walk (phase), move 0..1, flip, lean, tilt, look [x, y], blink, brow, worry, smile, mouth, wind, t, basket (true carries it in her left hand), armL/armR or reachL/reachR
const MARA = { coat: '#2f7377', coatSh: '#1f5258', scarf: '#e3aa3c', scarfSh: '#b57f24', leg: '#3d3448', legSh: '#2a2333', boot: '#6a4630', bootSh: '#472c1e', skin: '#f1cba6', skinSh: '#d9a682', hair: '#5e3726', hairSh: '#3c2217', cheek: '#e89a84' };
function mara(g, x, y, s, o = {}) {
  const f = o.flip ? -1 : 1, m = mat(x, y, o.lean ?? 0, s * f, s), T = p => xf(p, m), LW = Math.max(1.1, 2.5 * s), L = o.L || LIGHT, C = MARA, line = o.line || P.ink;
  const part = (pts, base, sh, seed, ex) => cels(g, T(pts), Object.assign({ base, sh, sw: 7 * s, L, line, lw: LW, seed }, ex));
  const ph = o.walk ?? 0, mv = o.move ?? 0, st = Math.sin(ph) * mv, bob = -Math.abs(Math.cos(ph)) * 5 * mv + (o.bob ?? 0), hipY = -150 + bob, shY = -258 + bob, wind = o.wind ?? 0.3, t = o.t ?? 0;
  const tail = []; for (let i = 0; i <= 7; i++) tail.push([-20 - i * (8 + 9 * wind + 5 * mv), shY - 2 + i * (8 - 6 * wind) + Math.sin(t * 5 - i * 0.8) * (2 + 5 * wind) * (i / 7)]);
  part(rib(catmull(tail, false, 4), 22, 0.05, 0.5), C.scarf, C.scarfSh, 12, { sw: 4 * s });
  for (const k of [-1, 1]) {
    const lift = Math.max(0, k * Math.cos(ph)) * 12 * mv, foot = [k * 13 + k * st * 36, -8 - lift];
    part(capsule([k * 14, hipY], foot, 34, 24), k < 0 ? C.legSh : C.leg, C.legSh, 20 + k);
    part(catmull([[-13, 8], [-14, -12], [6, -15], [27, -4], [29, 8]].map(p => [p[0] + foot[0], p[1] + foot[1]]), true, 4), C.boot, C.bootSh, 24 + k, { sw: 3 * s });
  }
  part(catmull([[-34, shY], [34, shY], [45, shY + 70], [52, hipY + 46], [-52, hipY + 46], [-45, shY + 70]], true, 5), C.coat, C.coatSh, 40, { sw: 10 * s, after: gg => {
    seam(gg, T([[7, shY + 22], [8, shY + 90], [9, hipY + 42]]), 2.2 * s, css(C.coatSh), 41); for (let i = 0; i < 3; i++) fillPts(gg, T(ring(17, shY + 46 + i * 32, 4.2, 4.2, 8)), css(C.scarf));
  } });
  const toLocal = p => [(p[0] - x) / (s * f), (p[1] - y) / s], out = {}, arms = [];
  for (const side of [-1, 1]) {
    const key = side < 0 ? 'L' : 'R', sh = [side * 38, shY + 14], reach = o['reach' + key];
    const rest = side < 0 && o.basket ? [1.74, 1.56] : [Math.PI / 2 + side * (-0.12 + st * 0.42), Math.PI / 2 + side * (-0.12 + st * 0.42) - 0.28];
    const a = reach ? ik(sh, toLocal(reach), 60, 56, side * (o['bend' + key] ?? 1)) : (o['arm' + key] || rest), el = pol(sh, a[0], 60), hd = pol(el, a[1], 56);
    arms.push({ side, sh, el, hd }); out[key] = T([hd])[0];
  }
  if (o.basket) { const hd = arms[0].hd, bs = 0.5, c = T([[hd[0], hd[1] + 94]])[0]; basketP(g, c[0], c[1], s * bs, { mode: 'cap', fill: o.eggs ?? 1 }); out.basket = c; out.bs = s * bs; }
  for (const { side, sh, el, hd } of arms) { part(capsule(sh, el, 27, 23), C.coat, C.coatSh, 30 + side); part(capsule(el, hd, 23, 19), C.coat, C.coatSh, 33 + side); part(ring(hd[0], hd[1], 11.5), C.skin, C.skinSh, 36 + side, { sw: 3 * s }); }
  part(ring(0, shY + 3, 38, 18, 20), C.scarf, C.scarfSh, 44, { sw: 6 * s });
  const mh = mmul(m, mat(3, shY - 6, o.tilt ?? 0)), TH = p => xf(p, mh), hp = (pts, base, sh, seed, ex) => cels(g, TH(pts), Object.assign({ base, sh, sw: 7 * s, L, line, lw: LW, seed }, ex));
  hp(ring(-7, -58, 43, 38, 24), C.hair, C.hairSh, 60, { sw: 6 * s });
  hp(scallop(-36, -86, 18, 61, 5, 1), C.hair, C.hairSh, 61, { sw: 4 * s });
  hp(ring(2, -46, 37, 41, 28), C.skin, C.skinSh, 64, { sw: 8 * s });
  hp(rough(catmull([[-37, -46], [-35, -76], [-8, -91], [22, -86], [41, -54], [31, -69], [12, -76], [-8, -70], [-26, -60]], true, 4), 1, 7, 6), C.hair, C.hairSh, 66, { sw: 4 * s });
  const lk = o.look || [0, 0], fo = 6, by = -(o.brow ?? 0) * 5, w = o.worry ?? 0;
  for (const k of [-1, 1]) {
    const ex = fo + k * 15 + lk[0] * 4, ey = -47 + lk[1] * 3, c = TH([[fo + k * 23, -31]])[0];
    g.fillStyle = css(C.cheek, 0.45); g.beginPath(); g.ellipse(c[0], c[1], 9 * s, 5.5 * s, 0, 0, TAU); g.fill();
    if (o.blink) seam(g, TH([[ex - 6, ey - 1], [ex, ey + 2], [ex + 6, ey - 1]]), 2.6 * s, line, 70 + k);
    else { fillPts(g, TH(ring(ex, ey, 4.6, 6.2 + (o.brow ?? 0) * 1.2, 12)), '#2a1a14'); fillPts(g, TH(ring(ex - 1.5, ey - 2, 1.5, 1.7, 8)), '#fff8ec'); }
    seam(g, TH([[fo + k * 15 - 8, -62 + by - k * w * 3], [fo + k * 15, -64 + by], [fo + k * 15 + 8, -62 + by + k * w * 3]]), 2.5 * s, css(C.hair), 72 + k);
  }
  seam(g, TH([[fo + 3, -40], [fo + 6, -35], [fo + 3, -33]]), 1.8 * s, css(C.skinSh), 76);
  const sm = o.smile ?? 0.4, op = o.mouth ?? 0;
  if (op > 0.05) fillPts(g, TH(ring(fo + 1, -22, 5 + 2 * sm, 2 + 6 * op, 12)), '#7a2f2a');
  else seam(g, TH([[fo - 8, -23 - 3.5 * sm], [fo + 1, -21 + 2.5 * sm], [fo + 10, -23 - 3.5 * sm]]), 2.5 * s, line, 78);
  out.head = TH([[2, -46]])[0]; out.top = TH([[0, -92]])[0];
  return out;
}

// ---- a bomb: the old cartoon kind, a slate ball with a cap and a fuse, a word painted on it. It never goes off. (x, y) is where it rests on the ground.
function bombP(g, x, y, R, o = {}) {
  const sq = o.sq ?? 0, rx = R * (1 + 0.16 * sq), ry = R * (1 - 0.2 * sq), cy = y - ry, t = o.t ?? 0, L = LIGHT, lw = Math.max(1.3, R * 0.055);
  const cap = xf(rectP(-R * 0.2, -R * 0.2, R * 0.2, R * 0.12), mat(x + rx * 0.42, cy - ry * 0.9, 0.42)), tip = [x + rx * 0.98, cy - ry * 1.52];
  ink(g, catmull([[x + rx * 0.47, cy - ry * 1.02], [x + rx * 0.62, cy - ry * 1.38], [x + rx * 0.84, cy - ry * 1.36], tip], false, 6), R * 0.1, { col: '#b89f76', t0: 0.02, t1: 0.05, min: 0.8, seed: 4 });
  const fl = 0.7 + 0.5 * hash(Math.floor(t * 12), 31); glowDot(g, tip[0], tip[1], R * 0.42 * fl, '#ffc56a', 0.6);
  { const p = []; for (let i = 0; i < 8; i++) { const an = i / 8 * TAU + hash(Math.floor(t * 12), 9), rr = (i % 2 ? 0.05 : 0.14) * R * fl; p.push([tip[0] + Math.cos(an) * rr, tip[1] + Math.sin(an) * rr]); } fillPts(g, p, '#fff1c4'); }
  cels(g, rough(cap, R * 0.012, 3, 6), { base: '#4a5460', sh: '#2c333d', sw: R * 0.07, L, line: P.ink, lw, seed: 6 });
  cels(g, ring(x, cy, rx, ry, 34), { base: '#3f4955', sh: '#272d38', sw: R * 0.24, rim: '#93a4b1', rw: R * 0.045, rimA: 0.8, L, line: P.ink, lw: lw * 1.15, seed: 8 });
  if (o.label && R > 14) txt(g, o.label, x, cy + R * 0.06, Math.min(R * 0.46, R * 1.6 / (o.label.length * 0.68)), '#f3ead8', 0.96, { weight: 700 });
}

// ---- a paper card with lettering. (x, y) is its top-left corner (or top centre with o.center). lines: [{ s, size, col, w, it, a, gap }]
const CARD = { paper: '#f7efdc', paperSh: '#ddd0b4', date: '#a53c2c', ink: '#2a1610', soft: '#5d4a3c', down: '#b0402c', up: '#2f7a52' };
function card(g, x, y, lines, o = {}) {
  const a = o.a ?? 1; if (a <= 0.01) return; const pad = o.pad ?? 30, seed = o.seed ?? 3;
  g.save(); let w = o.minW ?? 0, h = pad * 0.85; const ys = [];
  for (const l of lines) { g.font = `${l.it ? 'italic ' : ''}${l.w || 600} ${l.size}px ${SERIF}`; const gr = E.out3(clamp((l.a ?? 1) * 2.5)); if (gr > 0.02) w = Math.max(w, g.measureText(l.s).width); h += (l.gap ?? 0) * gr; ys.push(h + l.size * 0.5); h += l.size * 1.24 * gr; }
  h += pad * 0.6; w += pad * 2 + (o.iconW ?? 0); const k = E.out3(clamp(a * 1.5)), A = clamp(a * 2.2), box = rough(rectP(-w / 2, -h / 2, w / 2, h / 2), 1.5, seed, 14);
  g.translate(x + (o.center ? 0 : w / 2), y + h / 2); g.rotate(o.rot ?? -0.012); g.scale(0.92 + 0.08 * k, 0.92 + 0.08 * k);
  g.globalAlpha = A * 0.22; fillPts(g, offsetPts(box, 7, 10), '#2a2028');
  g.globalAlpha = A; cels(g, box, { base: CARD.paper, sh: CARD.paperSh, sw: 5, L: LIGHT, line: P.ink, lw: 2.6, la: A, seed });
  g.globalAlpha = A;
  if (o.icon) { g.save(); g.translate(-w / 2 + pad + (o.iconW ?? 0) / 2 - 8, 0); o.icon(g); g.restore(); g.globalAlpha = A; }
  lines.forEach((l, i) => txt(g, l.s, o.center ? 0 : -w / 2 + pad + (o.iconW ?? 0), -h / 2 + ys[i], l.size, l.col || CARD.ink, l.a ?? 1, { align: o.center ? 'center' : 'left', weight: l.w, italic: l.it }));
  g.restore();
}
// the lines every card is made of
const cDate = (s, a) => ({ s, size: 38, col: CARD.date, w: 700, a });
const cHead = (s, a, size = 60) => ({ s, size, a });
const cSub = (s, a, o = {}) => Object.assign({ s, size: 33, col: CARD.soft, w: 500, a }, o);
const cNum = (s, a, col, size = 124) => ({ s, size, col: col || CARD.ink, w: 700, a, gap: 4 });
const fin = (t, a, d = 0.35) => seg(t, a, a + d);                       // fade in at a
const span = (t, a, b) => Math.min(seg(t, a, a + 0.35), 1 - seg(t, b - 0.3, b));   // on from a to b
