// ---------- this film's own pieces: timing from the voice, coins, the lantern (knowledge drawn as light), chalk pictures, boards, skies ----------
const KW = { gold: '#e9b94a', goldSh: '#b07f24', goldLt: '#fff0b8', glow: '#ffe9a8', chalkGold: '#f3d57a', chalkRed: '#f0a090', chalkBlue: '#a9d0e6', red: '#b5433a', paper: '#f3ecdc', paperSh: '#cfc6b0' };
const SCENES = ['title', 'question', 'people', 'connect', 'money', 'machine', 'lantern', 'old', 'city', 'axiom', 'theorem', 'limits', 'traveler', 'enlight', 'select', 'apple', 'closing'];
const sceneEnd = id => { const n = SCENES[SCENES.indexOf(id) + 1]; return n ? CUE[n] : DUR; };
// where line k of a scene is at fraction f of its spoken length (so the pictures follow the voice when the words change)
function said(sc, k, f = 0, dt = 0) {
  const t0 = CUE[sc + '-s' + k]; let d = 4; for (const n of B.narration || []) if (Math.abs(n.t - t0) < 0.06) d = n.d;
  return t0 + d * f + dt;
}
const pop = (t, t0, d = 0.35) => { const u = seg(t, t0, t0 + d); return u <= 0 ? 0 : u >= 1 ? 1 : 1 + 0.18 * Math.sin(u * Math.PI) * (1 - u) + (E.out3(u) - 1); };   // 0 -> 1 with a small overshoot
// a painted glow: a few rough discs laid over each other, never a smooth gradient
function halo(g, x, y, R, a, col = KW.glow, seed = 7) {
  if (a <= 0.01 || R < 2) return; g.save(); g.globalCompositeOperation = 'screen';
  for (let i = 0; i < 4; i++) { g.globalAlpha = clamp(0.11 * a * (1 + i * 0.5)); fillPts(g, scallop(x, y, R * (1 - i * 0.22), seed + i, 9, 1), css(col)); }
  g.restore(); g.globalAlpha = 1;
}
function coin(g, x, y, R, o = {}) {
  cels(g, ring(x, y, R, R, 26), { base: KW.gold, sh: KW.goldSh, sw: R * 0.16, rim: KW.goldLt, rw: R * 0.09, L: LIGHT, line: P.ink, lw: Math.max(1.3, R * 0.08), seed: o.seed ?? 3,
    after: gg => inkLoop(gg, ring(x, y, R * 0.66, R * 0.66, 20), Math.max(1, R * 0.06), { col: css(KW.goldSh), seed: 5 }) });
}
// a stack of coins seen from the side, standing on y
function coinStack(g, x, y, n, w, seed = 1) {
  for (let i = 0; i < n; i++) { const yy = y - i * w * 0.2, dx = (hash(i, seed) - 0.5) * w * 0.1; cels(g, ring(x + dx, yy - w * 0.11, w / 2, w * 0.13, 20), { base: KW.gold, sh: KW.goldSh, sw: w * 0.06, rim: KW.goldLt, rw: w * 0.03, L: LIGHT, line: P.ink, lw: Math.max(1.2, w * 0.035), seed: i + 2 }); }
}
// the lantern: knowledge drawn as light (the paper: "Knowledge is synonymous to light in many cultures", foot-note 38). x, y = middle of its base; 150 tall at s 1
function lantern(g, x, y, s, glow, o = {}) {
  const T = p => xf(p, mat(x, y, o.rot ?? 0, s)), iron = { base: '#4a4440', sh: '#2c2826', sw: 3 * s, L: LIGHT, line: P.ink, lw: Math.max(1.2, 2.2 * s) };
  halo(g, x, y - 66 * s, (70 + 150 * glow) * s, glow, KW.glow, o.seed ?? 7);
  inkLoop(g, T(ring(0, -146, 13, 13, 16)), Math.max(1.4, 3 * s), { col: css('#2c2826'), seed: 3 });
  cels(g, T(catmull([[-30, -20], [-36, -70], [-24, -112], [24, -112], [36, -70], [30, -20]], true, 5)), { base: mixv('#5b6a66', '#fff0b8', clamp(glow * 1.2)), sh: mixv('#3f4c48', '#f3d57a', clamp(glow * 1.2)), sw: 7 * s, L: LIGHT, line: P.ink, lw: Math.max(1.2, 2.2 * s), seed: 4,
    after: gg => { if (glow > 0.05) { fillPts(gg, T(catmull([[0, -30], [-12, -52], [-4, -74], [0, -98], [6, -72], [13, -52]], true, 5)), css('#f08a2c')); fillPts(gg, T(catmull([[0, -34], [-6, -52], [0, -76], [6, -52]], true, 5)), css('#fff6d2')); } seam(gg, T([[-20, -100], [-26, -66], [-22, -30]]), 2.4 * s, '#ffffff', 5, 0.35); } });
  cels(g, T(rectP(-38, -22, 38, 0)), Object.assign({ seed: 5 }, iron)); cels(g, T([[-30, -112], [30, -112], [16, -134], [-16, -134]]), Object.assign({ seed: 6 }, iron));
}
// a closed book lying flat, spine to the left; x, y = bottom left
function bookFlat(g, x, y, w, h, col, seed = 4) {
  cels(g, rough(rectP(x, y - h, x + w, y), 0.9, seed, 10), { base: col, sh: mixv(col, '#20140e', 0.38), sw: 4, L: LIGHT, line: P.ink, lw: 2, seed,
    after: gg => { fillPts(gg, rectP(x + w * 0.1, y - h * 0.78, x + w + 2, y - h * 0.22), css('#efe6d0')); seam(gg, [[x + w * 0.14, y - h * 0.5], [x + w, y - h * 0.5]], 1.2, css('#b9ad8c'), seed, 0.8); } });
}
function sheet(g, x, y, w, h, rot = 0, seed = 3, lines = 5) {      // a sheet of paper, x, y = its middle
  const T = p => xf(p, mat(x, y, rot));
  cels(g, T(rough(rectP(-w / 2, -h / 2, w / 2, h / 2), 0.8, seed, 10)), { base: KW.paper, sh: KW.paperSh, sw: 4, L: LIGHT, line: P.ink, lw: 1.8, seed,
    after: gg => { for (let i = 0; i < lines; i++) seam(gg, T([[-w * 0.34, -h * 0.3 + i * h * 0.6 / lines], [w * (0.1 + 0.24 * hash(i, seed)), -h * 0.3 + i * h * 0.6 / lines]]), 1.6, css('#9a8f7c'), seed + i, 0.8); } });
}
function lemniscate(cx, cy, a, n = 90) { const o = []; for (let i = 0; i <= n; i++) { const u = i / n * TAU + Math.PI / 2, d = 1 + Math.sin(u) * Math.sin(u); o.push([cx + a * Math.cos(u) / d, cy + a * Math.sin(u) * Math.cos(u) / d]); } return o; }
// the infinity sign as one brush stroke that can be drawn on
function infinity(g, cx, cy, a, w, prog = 1, col = KW.chalkGold, al = 1) { if (prog <= 0) return; const p = lemniscate(cx, cy, a), n = Math.max(2, Math.round(p.length * clamp(prog))); ink(g, p.slice(0, n), w, { col: css(col), seed: 4, t0: 0.03, t1: 0.03, min: 0.75, jit: 0.3, jl: 30, a: al }); }
function chalkArrow(g, a, b, w, prog, col = EI.chalk) {
  chalk(g, [a, b], w, prog, col, 3); if (prog < 0.95) return; const an = Math.atan2(b[1] - a[1], b[0] - a[0]);
  chalk(g, [pol(b, an + 2.6, w * 4.5), b, pol(b, an - 2.6, w * 4.5)], w, 1, col, 4);
}
function chalkRing(g, x, y, R, w, prog, col = EI.chalk, seed = 5) { const p = []; for (let i = 0; i <= 80; i++) { const a = -Math.PI / 2 + i / 80 * TAU; p.push([x + Math.cos(a) * R * (1 + 0.012 * n1(i * 0.3, seed)), y + Math.sin(a) * R * (1 + 0.012 * n1(i * 0.3 + 9, seed))]); } chalk(g, p, w, prog, col, seed); }
// chalk lettering that may be centred; returns its width
function chalkWord(g, text, x, y, size, prog, col = EI.chalk, align = 'left', a = 0.94) {
  if (prog <= 0) return 0; g.save(); g.font = `italic ${size}px Georgia, "Times New Roman", serif`; const wd = g.measureText(text).width; g.restore();
  chalkText(g, text, align === 'center' ? x - wd / 2 : align === 'right' ? x - wd : x, y, size, prog, col, a); return wd;
}
// a full-frame chalkboard, painted once: slate, old wiped chalk, a wooden frame and a tray
function boardPlate(seed, o = {}) {
  const r = RNG(seed), c = o.col || '#2f4a40';
  return makePlate(-80, -60, 2080, 1200, 1.2, g => {
    paintRegion(g, rectP(-80, -60, 2000, 1140), o.wall || '#cdbb98', r, { size: 54, dens: 1.1, a: 0.22, cols: [o.wall || '#cdbb98', mixv(o.wall || '#cdbb98', '#ffffff', 0.12), mixv(o.wall || '#cdbb98', '#3a2a20', 0.12)], ang: 1.3, angVar: 1.4 });
    paintRegion(g, rough(rectP(70, 50, 1850, 1050), 2, seed, 30), c, r, { size: 60, dens: 1.5, a: 0.2, cols: [c, mixv(c, '#ffffff', 0.07), mixv(c, '#000000', 0.12)], stretch: 3, angVar: 0.5, max: 6000 });
    for (let i = 0; i < 130; i++) bristle(g, 110 + r() * 1700, 90 + r() * 920, 80 + r() * 260, 14 + r() * 30, (r() - 0.5) * 0.5, '#d9e2da', 0.04 + 0.05 * r(), r, 6);
    for (const [a, b, cc, d] of [[50, 30, 1870, 54], [50, 1046, 1870, 1074], [50, 30, 74, 1074], [1846, 30, 1870, 1074]]) slab(g, a, b, cc, d, EI.wood, EI.woodSh, { sw: 6, seed: a + b });
    slab(g, 50, 1074, 1870, 1094, EI.woodLt, EI.woodSh, { sw: 4, seed: 7 });
    for (let i = 0; i < 4; i++) slab(g, 240 + i * 420 + r() * 120, 1064, 280 + i * 420 + r() * 120, 1074, i % 2 ? '#f3d57a' : '#f1eee2', '#c9c6ba', { sw: 2, lw: 1.2, seed: 20 + i, rough: 0.4 });
    paperOver(g, 2080, 1200, 0.3);
  });
}
// a sky with a hill and painted grass. kind: 'day', 'dusk' or 'night'. Returns { back, hillY }.
function hillPlate(seed, kind, o = {}) {
  const r = RNG(seed), hillY = o.hillY || (x => 852 - 26 * Math.sin(x / 520 + 0.6) + 0.000022 * Math.pow(x - 960, 2));
  const SK = { day: [[0, '#5f93c4'], [380, '#a3c6dc'], [700, '#e6e0c6'], [860, '#f2e6c8']], dusk: [[0, '#2c3566'], [300, '#6a5a8c'], [560, '#d98a6a'], [760, '#f3c98a'], [860, '#f6dca8']], night: [[0, '#0f1a38'], [420, '#1c2f5a'], [760, '#35508a'], [900, '#6a7fae']] }[kind];
  const G = { day: ['#9ab366', '#7f9a5c', '#6b8946', ['#5e7f3a', '#7a9a48', '#93ad58', '#4c6a30']], dusk: ['#6f7f52', '#56683f', '#42522f', ['#42522f', '#5a6a3c', '#7a7a48', '#35422a']], night: ['#2c4a52', '#1f3340', '#16262f', ['#2c4a52', '#3a5a5c', '#1f3340']] }[kind];
  const back = makePlate(-80, -60, 2080, 1200, 1.2, g => {
    g.save(); g.translate(-80, -60); paintSky(g, 2080, 960, SK, r, { n: 1500, var: 6 }); g.restore();
    if (kind === 'night') { for (let i = 0; i < 300; i++) dab(g, lerp(-200, 2100, r()) , 60 + gauss(r) * 260 + 200, 40 + r() * 120, 10 + r() * 26, -0.4, jit('#8fa2d6', r, 20), 0.04 + 0.05 * r(), r);
      for (let i = 0; i < 420; i++) { const x = -80 + r() * 2080, y = -60 + Math.pow(r(), 1.2) * 860, s = r() < 0.05 ? 2.6 + r() * 1.6 : 0.8 + r() * 1.5; g.fillStyle = css(r() < 0.3 ? '#ffe9c4' : '#f4f6ff', 0.45 + 0.5 * r()); g.beginPath(); g.ellipse(x, y, s, s * (0.8 + 0.3 * r()), r() * 3, 0, TAU); g.fill(); } }
    else { const cl = kind === 'day' ? { sh: '#98a9c2', mid: '#dde1e4', lit: '#fbf3e4', hi: '#ffffff', base: '#8c9db6' } : { sh: '#6a5a84', mid: '#b98a94', lit: '#f6c9a0', hi: '#ffe6c0', base: '#5a4c78' };
      for (const [cx, cy, w, h, n] of (o.clouds || [[420, 250, 560, 130, 6], [1500, 180, 420, 90, 5], [1880, 430, 300, 70, 4]])) cumulus(g, cx, cy, w, h, cl, r, { n, front: 0 });
      if (kind === 'dusk') stratus(g, 900, 610, 1500, 46, '#7a5a84', '#f6cfa0', r); }
    const far = [[-80, 1140]]; for (let x = -80; x <= 2000; x += 20) far.push([x, 800 - 44 * Math.max(0, Math.sin(x / 330 + 2 + seed)) * (0.6 + 0.4 * fbm(x / 140, 2, 5, 2))]); far.push([2000, 1140]);
    paintRegion(g, far, mixv(G[1], SK[2][1], 0.55), r, { size: 14, dens: 2, stretch: 3, a: 0.3 }); hazeBand(g, -80, 2000, 812, 36, SK[3][1], 0.2, r);
    const hill = [[-80, 1140]]; for (let x = -80; x <= 2000; x += 16) hill.push([x, hillY(x)]); hill.push([2000, 1140]);
    paintRegion(g, hill, G[1], r, { size: 16, dens: 2.2, stretch: 2.4, a: 0.3, colAt: (x, y, rr) => jit(stopsAt([[800, G[0]], [960, G[1]], [1100, G[2]]], y), rr, 12) });
    blades(g, -80, 2000, hillY, 700, r, G[3], 17, { depth: 240, a: 0.7 });
    if (o.extra) o.extra(g, r, hillY);
    paperOver(g, 2080, 1200, 0.3);
  });
  return { back, hillY };
}
// a solid desk seen from the front (people behind it are hidden below the waist)
function desk(g, x, y, w, h, col = EI.wood) {
  slab(g, x + 16, y + 20, x + w - 16, y + h, mixv(col, '#20140e', 0.22), mixv(col, '#20140e', 0.5), { sw: 10, seed: 11, after: gg => { for (let i = 1; i < 4; i++) seam(gg, [[x + 16 + (w - 32) * i / 4, y + 34], [x + 18 + (w - 32) * i / 4, y + h - 10]], 2, css(mixv(col, '#20140e', 0.6)), 20 + i, 0.6); } });
  slab(g, x, y, x + w, y + 26, col, EI.woodSh, { sw: 8, lw: 3, seed: 8 });
}
// a small robot, one of the paper's "knowledge machines"; x, y = feet, 150 tall at s 1
function robot(g, x, y, s, t) {
  const T = p => xf(p, mat(x, y, 0, s)), M = { base: '#9fb3b8', sh: '#6f858c', sw: 6 * s, rim: '#dfeaec', rw: 2 * s, L: LIGHT, line: P.ink, lw: Math.max(1.2, 2.4 * s) };
  for (const k of [-1, 1]) { cels(g, T(rectP(k * 20 - 8, -34, k * 20 + 8, 0)), Object.assign({ seed: 2 + k }, M)); cels(g, T(capsule([k * 36, -86], [k * 52, -46 + 6 * Math.sin(t * 3 + k)], 13, 11)), Object.assign({ seed: 6 + k }, M)); }
  cels(g, T(rough(rectP(-36, -100, 36, -32), 0.8, 3, 10)), Object.assign({ seed: 4 }, M, { after: gg => fillPts(gg, T(ring(0, -66, 10, 10, 12)), css(KW.gold)) }));
  ink(g, T([[0, -150], [0, -168]]), 3.4 * s, { col: css('#3a3632'), t0: 0, t1: 0, min: 0.8 }); fillPts(g, T(ring(0, -172, 6, 6, 10)), css(KW.red));
  cels(g, T(rough(rectP(-30, -150, 30, -106), 0.8, 5, 10)), Object.assign({ seed: 5 }, M, { after: gg => { for (const k of [-1, 1]) fillPts(gg, T(ring(k * 13, -130, 6, (Math.floor(t * 12) % 40 < 2) ? 1.2 : 6, 10)), css('#1d2230')); seam(gg, T([[-10, -114], [10, -114]]), 2 * s, css('#1d2230'), 6); } }));
}
function noteP(g, x, y, s, col) { const T = p => xf(p, mat(x, y, -0.1, s)); fillPts(g, T(ring(0, 0, 13, 10, 12)), css(col)); fillPts(g, T(ring(44, -8, 13, 10, 12)), css(col)); ink(g, T([[11, 0], [11, -62], [55, -72], [55, -8]]), 5 * s, { col: css(col), t0: 0, t1: 0, min: 0.8 }); ink(g, T([[11, -58], [55, -68]]), 9 * s, { col: css(col), t0: 0, t1: 0, min: 0.9 }); }
function apple(g, x, y, R, rot = 0) {
  const T = p => xf(p, mat(x, y, rot));
  cels(g, T(catmull([[0, -R * 0.82], [R * 0.6, -R], [R, -R * 0.2], [R * 0.6, R * 0.9], [0, R * 0.78], [-R * 0.6, R * 0.9], [-R, -R * 0.2], [-R * 0.6, -R]], true, 5)), { base: '#c8473c', sh: '#8f2f28', sw: R * 0.3, rim: '#f08a70', rw: R * 0.12, L: LIGHT, line: P.ink, lw: Math.max(1.2, R * 0.12), seed: 3 });
  ink(g, T([[0, -R * 0.8], [R * 0.16, -R * 1.4]]), Math.max(1.6, R * 0.16), { col: css('#4a3020'), t0: 0, t1: 0.3, min: 0.6 });
}
// gold links between points: tapered ink that can be drawn on
function link(g, a, b, w, prog, col = KW.chalkGold, al = 0.9, seed = 3) {
  if (prog <= 0) return; const mx = (a[0] + b[0]) / 2 + (b[1] - a[1]) * 0.08 * (hash(seed, 2) - 0.5) * 2, my = (a[1] + b[1]) / 2 - (b[0] - a[0]) * 0.08 * (hash(seed, 3) - 0.5) * 2;
  const p = catmull([a, [mx, my], b], false, 10), n = Math.max(2, Math.round(p.length * clamp(prog))); ink(g, p.slice(0, n), w, { col: css(col), seed, t0: 0.1, t1: 0.1, min: 0.5, a: al });
}
function starNode(g, x, y, R, a = 1, col = '#fff6d2') { if (a <= 0) return; halo(g, x, y, R * 3.2, 0.8 * a); const p = []; for (let i = 0; i < 8; i++) p.push(pol([x, y], i * TAU / 8 - Math.PI / 2, i % 2 ? R * 0.45 : R)); g.globalAlpha = clamp(a); fillPts(g, p, css(col)); g.globalAlpha = 1; }
// people who walk in: x from x0 to x1 between t0 and t1, striding while they move
function walker(g, tt, who, x0, x1, t0, t1, y, s, o = {}) {
  const u = seg(tt, t0, t1), mv = u > 0 && u < 1, x = lerp(x0, x1, E.out2(u));
  return Object.assign(person(g, x, y, s, Object.assign({ who, flip: x1 < x0 ? !o.keep : false, stride: mv ? Math.sin(tt * 9 + x0) * 0.5 : 0, bob: mv ? -3 * Math.abs(Math.sin(tt * 9 + x0)) : 0, blink: blinkAt(tt, x0 | 0) }, o)), { x, arrived: u >= 1 });
}

function chalkW(g, text, size) { g.save(); g.font = `italic ${size}px Georgia, "Times New Roman", serif`; const w = g.measureText(text).width; g.restore(); return w; }
