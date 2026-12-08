// ---------- the world of "Mathematics or Music?": the hill with its old tree and the village below, slates and chalk, lanterns, beats ----------
const TEMPO = B.tempo || { slow: 0.84, fast: 0.56, tune: 0.7 };
const beatsIn = (t0, t1, step) => { const o = []; for (let t = t0; t < t1 - 1e-6; t += step) o.push(t); return o; };
// how hard the latest beat in a list is still ringing at time t (1 on the beat, falling away), and how many beats have passed
const pulse = (list, t, fall = 4) => { let p = 0; for (const b of list) if (b <= t) p = Math.exp(-(t - b) * fall); else break; return p; };
const count = (list, t) => { let n = 0; for (const b of list) if (b <= t) n++; else break; return n; };
function slab(g, x0, y0, x1, y1, base, sh, o = {}) { cels(g, rough(rectP(x0, y0, x1, y1), o.rough ?? 1.3, o.seed ?? 5, 10), Object.assign({ base, sh, sw: o.sw ?? 7, L: LIGHT, line: P.ink, lw: o.lw ?? 2.6, seed: o.seed ?? 5 }, o)); }
const CHALK = '#f3efe2', GOLD = '#ffd36a';
function chalk(g, pts, w, prog = 1, col = CHALK, seed = 5, a = 0.92) {
  if (prog <= 0) return; const d = pts.length < 8 ? densify(pts, false, 7) : pts, n = Math.max(2, Math.round(d.length * clamp(prog)));
  ink(g, d.slice(0, n), w, { col: css(col), seed, t0: 0.04, t1: 0.04, min: 0.6, jit: 0.5, jl: 9, a });
}
// chalk lettering that writes itself from left to right
function chalkText(g, text, x, y, size, prog = 1, col = CHALK, a = 0.94, o = {}) {
  if (prog <= 0 || a <= 0) return; g.save(); g.font = `${o.upright ? '' : 'italic '}${o.weight || 500} ${size}px Georgia, "Times New Roman", serif`; g.textAlign = 'left'; g.textBaseline = 'alphabetic';
  const wd = g.measureText(text).width, x0 = o.align === 'center' ? x - wd / 2 : x; g.beginPath(); g.rect(x0 - 10, y - size * 1.1, (wd + 20) * clamp(prog), size * 1.6); g.clip();
  g.fillStyle = css(col, a); g.fillText(text, x0, y); g.restore();
}
function tick(g, x, y, s, prog, col = '#a8e08a') { if (prog <= 0) return; chalk(g, densify([[x - 16 * s, y - 2 * s], [x - 2 * s, y + 14 * s], [x + 26 * s, y - 24 * s]], false, 4), 7 * s, prog, col, 3, 1); }
// a slate on an easel: the board is the rectangle given; the legs reach down to ground level gy
function slateP(g, x0, y0, w, h, gy, o = {}) {
  const k = o.k ?? Math.max(0.5, w / 600), fr = 14 * k;
  if (gy) { for (const [a, b] of [[x0 + w * 0.12, x0 - w * 0.04], [x0 + w * 0.88, x0 + w * 1.04]]) cels(g, capsule([a, y0 - fr], [b, gy], 16 * k, 13 * k), { base: '#8a6240', sh: '#5e4028', sw: 4 * k, L: LIGHT, line: P.ink, lw: Math.max(1.1, 2.6 * k), seed: a | 0 });
    cels(g, capsule([x0 + w * 0.5, y0 - fr], [x0 + w * 0.56, gy - 10 * k], 14 * k, 11 * k), { base: '#6e4c30', sh: '#4a3020', sw: 0, line: P.ink, lw: Math.max(1.1, 2.2 * k), seed: 9 }); }
  slab(g, x0 - fr, y0 - fr, x0 + w + fr, y0 + h + fr, '#a87a4c', '#7a5632', { sw: 6 * k, lw: Math.max(1.2, 3 * k), seed: 3, rough: 1.2 * k });
  cels(g, rough(rectP(x0, y0, x0 + w, y0 + h), 0.8 * k, 7, 12), { base: o.night ? '#1c2a34' : '#2c3d40', sh: o.night ? '#141e28' : '#213032', sw: 0, line: P.ink, lw: Math.max(1, 2 * k), seed: 4,
    after: gg => { const r = RNG(41); for (let i = 0; i < 26; i++) dab(gg, x0 + r() * w, y0 + r() * h, w * (0.1 + 0.2 * r()), h * 0.05 * (0.5 + r()), (r() - 0.5) * 0.5, '#5a7074', 0.1, r); } });
}
function lanternP(g, x, y, s, col, on = 1, i = 0) {
  if (on > 0) glowDot(g, x, y + 20 * s, 120 * s, '#ffcf80', 0.42 * on);
  cels(g, rough(catmull([[x - 14 * s, y], [x + 14 * s, y], [x + 22 * s, y + 20 * s], [x + 14 * s, y + 42 * s], [x - 14 * s, y + 42 * s], [x - 22 * s, y + 20 * s]], true, 5), 0.6 * s, i + 2, 6), { base: mixv(mixv(col, '#3a2a3a', 0.45), mixv(col, '#fff2c8', 0.45), on), sh: mixv(col, '#2a1a2a', 0.3), sw: 5 * s * (1 - on * 0.6), L: LIGHT, line: P.inkCool, lw: Math.max(1, 2 * s), seed: i });
  g.fillStyle = css('#3a2418'); g.fillRect(x - 9 * s, y - 5 * s, 18 * s, 6 * s); g.fillRect(x - 7 * s, y + 41 * s, 14 * s, 5 * s);
}
// a lantern string hanging between two points; returns where each lantern hangs
function stringOf(g, a, b, sag, n, t, o = {}) {
  const pts = []; for (let i = 0; i <= 30; i++) { const u = i / 30; pts.push([lerp(a[0], b[0], u) + 4 * Math.sin(u * Math.PI) * Math.sin(t * 0.9 + (o.ph ?? 0)), lerp(a[1], b[1], u) + sag * 4 * u * (1 - u)]); }
  ink(g, pts, o.w ?? 2.4, { col: o.col || '#241a1e', t0: 0.01, t1: 0.01, min: 0.9, jit: 0.1 });
  const out = []; for (let i = 0; i < n; i++) out.push(pts[Math.round((i + 0.7) / (n + 0.4) * 30)]); return out;
}
const LCOLS = ['#e2674a', '#e8b13a', '#5fa6a0', '#c96a8a', '#e9dcc0', '#7f9ad0'];

// ---- the hill. hillY(x) is the ground line; the tree stands at TREE; the village peeps over the brow on the left.
const hillY = x => 742 + 0.00011 * (x - 1180) * (x - 1180) + 5 * n1(x * 0.006, 3);
const TREE = [1330, hillY(1330) + 6];
const HOUSES = (() => { const r = RNG(57), out = []; let x = -40; for (let i = 0; i < 9; i++) { const w = 74 + r() * 50, h = 64 + r() * 44; out.push({ x, w, h, by: hillY(x + w / 2) + 26 + r() * 10, wall: ['#ecd9b4', '#e4c08c', '#f0e4cc', '#e2b49a', '#d8cba8'][i % 5], roof: ['#b9553c', '#8a4a3a', '#6f7f96', '#c98a4a', '#a8604a'][(i * 2) % 5], gab: r() < 0.6, wx: 0.25 + r() * 0.4 }); x += w * (0.62 + r() * 0.5); } return out; })();
const winOf = h => [h.x + h.w * h.wx, h.by - h.h * 0.62, h.w * 0.2, h.h * 0.24];
const STARS = (() => { const r = RNG(91), o = []; for (let i = 0; i < 150; i++) o.push([-240 + r() * 2400, -240 + r() * 900, 0.8 + r() * 2.2, r()]); return o; })();
const TIMES = {
  dawn: { sky: [[0, '#7fa6cc'], [430, '#c8d6da'], [700, '#f7ddb6'], [880, '#f3c398']], tint: '#f4c08a', amt: 0.1, far: '#a9bccb', cloud: { sh: '#bfa9b6', mid: '#f0d8c8', lit: '#fff2dc', hi: '#fffaf0', base: '#ae9cb2' } },
  morning: { sky: [[0, '#63a8de'], [480, '#b4d8ec'], [880, '#eef2de']], tint: '#ffffff', amt: 0, far: '#9cc0d8', cloud: { sh: '#b9c6d8', mid: '#e9ece8', lit: '#fffaf0', hi: '#ffffff', base: '#a8b8cc' } },
  dusk: { sky: [[0, '#34386e'], [360, '#7d5a92'], [620, '#e58c6a'], [880, '#f7c47c']], tint: '#6a3f6a', amt: 0.34, far: '#75608e', cloud: { sh: '#5a4a7a', mid: '#a8688a', lit: '#f0a070', hi: '#ffd0a0', base: '#4a3f6e' } },
  night: { sky: [[0, '#0d1736'], [480, '#1b2c58'], [880, '#33507c']], tint: '#14244c', amt: 0.6, far: '#263a62', cloud: { sh: '#1a2648', mid: '#26365e', lit: '#3a4c78', hi: '#52648e', base: '#141e3c' } },
};
function hillPlate(time, seed = 31) {
  const Tm = TIMES[time], r = RNG(seed), X0 = -260, Y0 = -260, PW = 2440, PH = 1620, tn = (c, k = 1) => mixv(c, Tm.tint, Tm.amt * k), dark = time === 'night' || time === 'dusk';
  const greens = ['#3d6a44', '#588a50', '#7dae60', '#a8cf7a'].map(c => tn(c));
  return makePlate(X0, Y0, PW, PH, 1.25, g => {
    g.save(); g.translate(X0, Y0); paintSky(g, PW, 1200, Tm.sky.map(([y, c]) => [y + 260, c]), r, { n: 1500, var: 7 }); g.restore();
    if (dark) for (const [sx, sy, sr, sb] of STARS) { if (time === 'dusk' && (sy > 330 || sb < 0.45)) continue; g.fillStyle = css('#fff6dc', 0.35 + 0.6 * sb); g.beginPath(); g.arc(sx, sy, sr * (0.6 + 0.5 * sb), 0, TAU); g.fill(); }
    if (time === 'night') { glowDot(g, 300, 150, 260, '#cfe0ff', 0.2); fillPts(g, ring(300, 150, 54, 54, 40), css('#f4f0dc')); fillPts(g, ring(322, 138, 46, 46, 40), css(stopsAt(Tm.sky, 150))); }
    cumulus(g, 520, 330, 560, 150, Tm.cloud, r, { n: 6 }); cumulus(g, 1130, 120, 300, 80, Tm.cloud, r, { n: 4, extra: 2 }); cumulus(g, 1830, 400, 460, 120, Tm.cloud, r, { n: 5 }); cumulus(g, -60, 110, 360, 90, Tm.cloud, r, { n: 4 });
    // far hills, hazier with distance
    paintRegion(g, catmull([[X0, 690], [80, 636], [420, 600], [760, 652], [1100, 612], [1500, 640], [1800, 588], [2180, 640], [2180, 960], [X0, 960]], true, 6), mixv(tn('#8fa8a6'), Tm.far, 0.6), r, { size: 54, dens: 1.2, a: 0.22, stretch: 3, cols: [mixv(tn('#8fa8a6'), Tm.far, 0.6), mixv(tn('#a3b8ae'), Tm.far, 0.5)] });
    paintRegion(g, catmull([[X0, 760], [160, 716], [520, 690], [900, 724], [1300, 700], [1700, 716], [2180, 690], [2180, 980], [X0, 980]], true, 6), mixv(tn('#6f9a72'), Tm.far, 0.35), r, { size: 46, dens: 1.3, a: 0.25, stretch: 3, cols: [mixv(tn('#6f9a72'), Tm.far, 0.35), mixv(tn('#86ae7c'), Tm.far, 0.3)] });
    for (let i = 0; i < 9; i++) crown(g, -200 + i * 290 + r() * 120, 716 + r() * 20, 60 + r() * 50, 30 + r() * 16, greens, r, { lumps: 4, haze: Tm.far, hazeAmt: 0.45 });
    hazeBand(g, X0, X0 + PW, 742, 60, tn('#f6ead2'), dark ? 0.05 : 0.14, r);
    // the village just beyond the brow
    for (const h of HOUSES) {
      const wall = tn(h.wall, 1.3), roof = tn(h.roof, 1.3), x0 = h.x, x1 = h.x + h.w, y0 = h.by - h.h;
      paintRegion(g, rough(rectP(x0, y0, x1, h.by + 30), 1.5, x0 | 0, 14), wall, r, { size: 16, dens: 1.5, a: 0.25, cols: [wall, mixv(wall, '#6a5a4a', 0.15)], ang: 1.5 });
      fillPts(g, rectP(x1 - h.w * 0.26, y0, x1, h.by + 30), css(mixv(wall, '#3a3046', 0.3), 0.5));
      const rp = h.gab ? [[x0 - 9, y0 + 4], [x0 + h.w * 0.5, y0 - h.h * 0.46], [x1 + 9, y0 + 4]] : [[x0 - 9, y0 + 4], [x0 + 8, y0 - h.h * 0.34], [x1 - 8, y0 - h.h * 0.34], [x1 + 9, y0 + 4]];
      paintRegion(g, rough(rp, 1.6, x1 | 0, 12), roof, r, { size: 12, dens: 2, a: 0.3, cols: [roof, mixv(roof, '#2a1a1a', 0.25), mixv(roof, '#f0c8a0', 0.2)], stretch: 2.5 });
      const w = winOf(h); fillPts(g, rectP(w[0], w[1], w[0] + w[2], w[1] + w[3]), css(dark ? '#2a2438' : '#5a4a46'));
      if (r() < 0.5) { fillPts(g, rectP(x0 + h.w * 0.7, y0 - h.h * 0.5, x0 + h.w * 0.8, y0 - h.h * 0.1), css(mixv(wall, '#5a4a4a', 0.4))); }
    }
    for (let i = 0; i < 5; i++) crown(g, 20 + i * 150 + r() * 60, hillY(60 + i * 150) + 4, 46 + r() * 26, 30 + r() * 12, greens, r, { lumps: 4, haze: Tm.far, hazeAmt: 0.18 });
    // the hill itself
    const top = []; for (let x = X0; x <= X0 + PW; x += 40) top.push([x, hillY(x)]);
    const hill = top.concat([[X0 + PW, Y0 + PH], [X0, Y0 + PH]]), gb = tn('#6c9c56');
    paintRegion(g, hill, gb, r, { size: 46, dens: 1.7, a: 0.3, cols: [gb, tn('#7aa85e'), tn('#5c8c4c'), tn('#88b468')], stretch: 3.2, angVar: 0.35, ang: -0.04,
      colAt: (x, y, rr) => jit(mixv(mixv(tn('#8cb866'), tn('#4c7a44'), clamp((y - hillY(x)) / 420)), tn('#d8cf8a'), 0.5 * Math.max(0, 1 - Math.abs(x - (640 + (y - 760) * -1.5)) / 90) * clamp((y - 760) / 60)), rr, 12) });
    // a worn path winding down toward the village, stones, small flowers
    for (let i = 0; i < 70; i++) { const u = r(), y = 772 + u * 420, x = 660 - u * 620 + gauss(r) * (26 + u * 40); dab(g, x, y, 40 + r() * 60, 8 + r() * 10, -0.5 + (r() - 0.5) * 0.3, tn(r() < 0.5 ? '#d9c890' : '#c4b078'), 0.35, r); }
    for (let i = 0; i < 16; i++) { const x = X0 + r() * PW, y = hillY(x) + 30 + r() * 300, s = 8 + r() * 16; paintRegion(g, scallop(x, y, s, i, 5, 0.6), tn('#a8a296'), r, { size: 8, dens: 2, a: 0.3, cols: [tn('#a8a296'), tn('#c4beb0'), tn('#86807a')] }); }
    for (let i = 0; i < 140; i++) { const x = X0 + r() * PW, y = hillY(x) + 14 + r() * 380; dab(g, x, y, 5 + r() * 4, 4 + r() * 3, r() * 3, tn(['#f6f0d8', '#f2c94c', '#e88a8a', '#c8b4e8'][i % 4], 0.8), 0.85, r); }
    blades(g, X0, X0 + PW, hillY, 900, r, [tn('#7aa85e'), tn('#9cc474'), tn('#588a50')], 22, { depth: 14 });
    // the old tree
    tree(g, TREE[0], TREE[1], 540, 64, greens, r, { lean: 0.04, limbs: 6, lumps: 10, bark: tn('#6a4630'), barkDk: tn('#33221a'), barkLt: tn('#a8845e') });
    g.save(); g.globalCompositeOperation = 'multiply'; fillPts(g, ring(TREE[0] + 90, TREE[1] + 26, 300, 34, 30), css(tn('#5a7a5a'), 0.5)); g.restore();
    blades(g, X0, X0 + PW, x => hillY(x) + 120 + 60 * n1(x * 0.01, 4), 500, r, [tn('#6a9a52'), tn('#88b468'), tn('#4c7a44')], 34, { depth: 240 });
    paperOver(g, PW, PH, 0.3);
  });
}
// windows of the village, lit one after another: on(i) gives 0..1 for house i
function windowsLit(g, on) { HOUSES.forEach((h, i) => { const a = on(i); if (a <= 0) return; const w = winOf(h); glowDot(g, w[0] + w[2] / 2, w[1] + w[3] / 2, 46, '#ffc878', 0.4 * a); fillPts(g, rectP(w[0], w[1], w[0] + w[2], w[1] + w[3]), css('#ffd98a', a)); }); }

// ---- the staff of light: five lines that leave the slate and sweep over the village into the sky. u runs 0..1 along it.
const STAFF = bez([826, 600], [660, 380], [420, 250], [-120, 150], 60);
function staffAt(u, k) { const f = clamp(u) * 60, i = Math.min(59, Math.floor(f)), a = STAFF[i], b = STAFF[i + 1], w = f - i, dx = b[0] - a[0], dy = b[1] - a[1], l = Math.hypot(dx, dy) || 1, sp = lerp(5, 30, clamp(u)); return [lerp(a[0], b[0], w) - dy / l * k * sp, lerp(a[1], b[1], w) + dx / l * k * sp, sp]; }
const RIDERS = [[0.2, 1, 'n'], [0.29, -1, '1'], [0.38, 0, 'n'], [0.46, 2, '+'], [0.54, -1, 'n'], [0.62, 1, 'π'], [0.7, -2, 'n'], [0.78, 0, '0'], [0.86, 1, 'n'], [0.93, -1, '∞']];
// prog draws the lines; shown(i) is how far rider i (a note or a symbol) has appeared
function staffOfLight(g, t, prog, shown, a = 1) {
  if (prog <= 0 || a <= 0) return;
  for (let k = -2; k <= 2; k++) { const pts = []; for (let i = 0; i <= 60 * clamp(prog); i++) pts.push(staffAt(i / 60, k)); if (pts.length > 2) { ink(g, pts, 7, { col: css(GOLD), t0: 0.02, t1: 0.3, min: 0.3, a: 0.16 * a, wf: s => 0.5 + 1.6 * s }); ink(g, pts, 2.6, { col: css('#fff2c8'), t0: 0.02, t1: 0.3, min: 0.3, a: 0.85 * a, wf: s => 0.5 + 1.4 * s, seed: k + 4 }); } }
  RIDERS.forEach(([u, k, kind], i) => { const s = shown(i); if (s <= 0 || u > prog) return; const p = staffAt(u, k), sc = p[2] / 16 * (0.6 + 0.4 * E.out3(clamp(s))), tw = 0.75 + 0.25 * Math.sin(t * 1.3 + i * 2);
    glowDot(g, p[0], p[1], 46 * sc, kind === 'n' ? GOLD : '#cfe6ff', 0.5 * a * tw * clamp(s));
    if (kind === 'n') noteP(g, p[0], p[1], sc * 1.1, '#fff2c8', a * clamp(s), -0.12, i % 4 === 0 ? 2 : 1); else txt(g, kind, p[0], p[1], 44 * sc, '#eaf4ff', a * clamp(s), { italic: kind === 'π' }); });
}
