// ---------- The Lock on the Internet: the cast's colours, lettering, rooms, locks, the city and the machine ----------
// Everyone is an original caricature; nobody is drawn as a likeness.
Object.assign(WHO, {
  courier: { coat: '#b8774a', coatSh: '#8a5430', shoe: '#6a4a30', shirt: '#f1e4c8', tie: '#b8774a', skin: '#dcae86', skinSh: '#b98862', hair: '#3a2c24', hairSh: '#221812', wild: 0, dress: true },
  diffie: { coat: '#8a6a48', coatSh: '#614830', trousers: '#5a5348', trSh: '#3e3932', shoe: '#2a2420', shirt: '#f3ecdc', tie: '#a8443c', skin: '#f1cba6', skinSh: '#d8a380', hair: '#d9c9a0', hairSh: '#a8986e', wild: 0.8 },
  hellman: { coat: '#4a5a6c', coatSh: '#333f4e', trousers: '#44464e', trSh: '#2e3038', shoe: '#2a2624', shirt: '#eef0ee', tie: '#3d5570', skin: '#efc8a4', skinSh: '#d5a07e', hair: '#3a2c24', hairSh: '#221812', wild: 0, glasses: true },
  shor: { coat: '#5f6f5a', coatSh: '#424f3e', trousers: '#4c4a44', trSh: '#34332f', shoe: '#2a2624', shirt: '#eef0ee', tie: '#5f6f5a', skin: '#f0caa8', skinSh: '#d6a482', hair: '#6a5a4a', hairSh: '#463a2e', wild: 0.3, glasses: true },
  keeper: { coat: '#2c2f3a', coatSh: '#1c1e28', trousers: '#262832', trSh: '#181a22', shoe: '#121218', shirt: '#4a4e5c', tie: '#2c2f3a', skin: '#a89488', skinSh: '#7c6c66', hair: '#1c1c22', hairSh: '#0e0e12', wild: 0, plain: true },
  reader: { coat: '#3f6f8a', coatSh: '#2b4f66', shoe: '#3a2a24', shirt: '#f3e9d6', tie: '#f3e9d6', skin: '#c9966c', skinSh: '#a4744e', hair: '#2a1c16', hairSh: '#140c08', wild: 0, bun: true, plain: true, dress: true, glasses: true },
  smith: { coat: '#c9703c', coatSh: '#96502a', trousers: '#4a4c54', trSh: '#33353c', shoe: '#2a2624', shirt: '#f3e9d6', tie: '#c9703c', skin: '#e9c09a', skinSh: '#c99872', hair: '#4a3a30', hairSh: '#2c211b', wild: 0.2, plain: true },
});
const NAR = i => (B.narration || [])[i] || { t: 0, d: 1 };
const said = (i, f) => NAR(i).t + NAR(i).d * f;                         // the moment a fraction of the way through spoken line i
const PRIME = n => { if (n < 2) return false; for (let d = 2; d * d <= n; d++) if (n % d === 0) return false; return true; };
function txt(g, s, x, y, size, col, a = 1, o = {}) {
  if (a <= 0) return; g.save(); g.font = `${o.italic === false ? '' : 'italic '}${o.weight || 500} ${size}px Georgia, "Times New Roman", serif`; g.textAlign = o.align || 'center'; g.textBaseline = 'middle';
  if (o.rot) { g.translate(x, y); g.rotate(o.rot); x = 0; y = 0; }
  g.fillStyle = css(col, a); g.fillText(s, x, y); g.restore();
}
// a schoolroom wall with a big blackboard (the board is 150..1570 across, 130..880 down)
function boardPlate(seed, wall, cols, floor) {
  const r = RNG(seed);
  return makePlate(-80, -60, 2080, 1200, 1.2, g => {
    paintRegion(g, rectP(-80, -60, 2000, 960), wall, r, { size: 54, dens: 1.1, a: 0.22, cols, ang: 1.3, angVar: 1.4 });
    paintRegion(g, rectP(-80, 960, 2000, 1140), floor, r, { size: 44, dens: 1.4, a: 0.3, cols: [floor, mixv(floor, '#ffffff', 0.1), mixv(floor, '#000000', 0.15)], stretch: 4.5, angVar: 0.08 });
    paintRegion(g, rough(rectP(150, 130, 1570, 880), 2, 5, 30), '#2f4a40', r, { size: 60, dens: 1.5, a: 0.2, cols: ['#2f4a40', '#375448', '#28403a'], stretch: 3, angVar: 0.5 });
    for (let i = 0; i < 110; i++) bristle(g, 190 + r() * 1340, 170 + r() * 670, 80 + r() * 260, 14 + r() * 30, (r() - 0.5) * 0.5, '#d9e2da', 0.04 + 0.04 * r(), r, 6);
    for (const [a, b, c, d] of [[130, 110, 1590, 132], [130, 878, 1590, 904], [130, 110, 154, 904], [1566, 110, 1590, 904]]) slab(g, a, b, c, d, EI.wood, EI.woodSh, { sw: 6, seed: a + b });
    slab(g, 130, 904, 1590, 924, EI.woodLt, EI.woodSh, { sw: 4, seed: 7 });
    for (let i = 0; i < 4; i++) slab(g, 300 + i * 330 + r() * 100, 894, 340 + i * 330 + r() * 100, 904, '#f1eee2', '#c9c6ba', { sw: 2, lw: 1.2, seed: 20 + i, rough: 0.4 });
    paperOver(g, 2080, 1200, 0.3);
  });
}
function glowDot(g, x, y, R, col, a) { const k = g.createRadialGradient(x, y, 0, x, y, R); k.addColorStop(0, css(col, a)); k.addColorStop(1, css(col, 0)); g.fillStyle = k; g.beginPath(); g.arc(x, y, R, 0, TAU); g.fill(); }
const OLD = { base: EI.brass, sh: EI.brassSh, rim: EI.brassLt }, NEW = { base: '#5a9ac4', sh: '#3a6f96', rim: '#a9d6f0' };
// a padlock; open 1 = shackle up, 0 = shut. col: OLD (brass, today's public-key locks) or NEW (blue, post-quantum)
function padlock(g, x, y, s, open, col = OLD, a = 1) {
  if (a <= 0.5) return; g.save(); g.globalAlpha *= a;
  const sh = xf(catmull([[-46, 0], [-46, -70], [-30, -112], [0, -124], [30, -112], [46, -70], [46, 0]], false, 5), mat(x, y - 150 * s - 44 * s * open, 0, s));
  ink(g, sh, 30 * s, { col: css(EI.ironSh), t0: 0.01, t1: 0.01, min: 0.9 }); ink(g, sh, 20 * s, { col: css('#9aa2aa'), t0: 0.01, t1: 0.01, min: 0.9 });
  cels(g, xf(rough(catmull([[-82, -160], [82, -160], [90, -150], [90, -10], [80, 0], [-80, 0], [-90, -10], [-90, -150]], true, 3), 1.2, 3, 12), mat(x, y, 0, s)), { base: col.base, sh: col.sh, sw: 12 * s, rim: col.rim, rw: 4 * s, L: LIGHT, line: P.ink, lw: Math.max(1.2, 3.2 * s), seed: 4 });
  fillPts(g, ring(x, y - 92 * s, 15 * s), css('#2c2218')); fillPts(g, [[x - 7 * s, y - 86 * s], [x + 7 * s, y - 86 * s], [x + 11 * s, y - 44 * s], [x - 11 * s, y - 44 * s]], css('#2c2218'));
  g.restore();
}
// a small glowing lock for a far window
function lockIcon(g, x, y, s, col, a) {
  if (a <= 0) return; glowDot(g, x, y, 34 * s, col, 0.5 * a); g.save(); g.globalAlpha = a; g.strokeStyle = css(col); g.lineWidth = 3 * s; g.beginPath(); g.arc(x, y - 5 * s, 6 * s, Math.PI, 0); g.stroke();
  g.fillStyle = css(col); g.fillRect(x - 9 * s, y - 5 * s, 18 * s, 14 * s); g.restore();
}
function bubble(g, x, y, text, size, pop, tail = 1) {
  if (pop <= 0) return; g.save(); g.translate(x, y); g.scale(pop, pop); g.font = `600 ${size}px Georgia, "Times New Roman", serif`; const w = g.measureText(text).width + size * 1.1, h = size * 1.9;
  g.beginPath(); g.roundRect(-w / 2, -h, w, h, size * 0.6); g.moveTo(tail * w * 0.1, -2); g.lineTo(tail * w * 0.22, size * 0.7); g.lineTo(tail * w * 0.28, -2);
  g.fillStyle = css('#fbf6e6'); g.fill(); g.strokeStyle = css(P.ink); g.lineWidth = 3; g.lineJoin = 'round'; g.stroke(); g.fillStyle = css('#fbf6e6'); g.fillRect(tail * w * 0.1 - 2 * tail, -6, tail * w * 0.18 + 2 * tail, 5);
  g.fillStyle = css(P.ink); g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(text, 0, -h / 2 + 2); g.restore();
}
// a painted skyline; returns the plate and the lit windows [x, y] so locks can be drawn on them
function cityPlate(seed, sky, o = {}) {
  const r = RNG(seed), wins = [], night = o.night !== false, body = o.body || ['#1c2440', '#232c4c', '#161c34'], lit = o.lit || ['#ffd98a', '#ffe9b8', '#f6b86a'];
  const plate = makePlate(-120, -80, 2300, 1300, 1.2, g => {
    g.save(); g.translate(-120, -80); paintSky(g, 2300, 1000, sky, r, { n: 1700, var: 7 }); g.restore();
    if (night) for (let i = 0; i < 420; i++) { g.fillStyle = css('#f4f6ff', 0.4 + 0.6 * r()); g.beginPath(); g.arc(-120 + r() * 2300, -80 + Math.pow(r(), 1.3) * 700, 0.8 + r() * 1.8, 0, TAU); g.fill(); }
    if (o.clouds) o.clouds(g, r);
    let x = -120; while (x < 2180) { const w = 70 + r() * 110, h = 150 + r() * 260; paintRegion(g, rectP(x, 800 - h, x + w, 1000), o.far || '#2f3a62', r, { size: 16, dens: 1.6, a: 0.25, ang: 1.57, angVar: 0.2 }); x += w + r() * 30; }
    hazeBand(g, -120, 2180, 790, 60, o.haze || '#5a6a9a', 0.22, r);
    x = -120; let k = 0; while (x < 2180) {
      const w = 130 + r() * 150, h = 300 + r() * 420 * (k % 3 === 1 ? 1 : 0.6), top = 1010 - h, c = body[k % body.length];
      paintRegion(g, rough(rectP(x, top, x + w, 1230), 1.5, k + 3, 30), c, r, { size: 26, dens: 1.6, a: 0.28, ang: 1.57, angVar: 0.25, cols: [c, mixv(c, '#ffffff', 0.06), mixv(c, '#000000', 0.15)] });
      if (r() < 0.4) paintRegion(g, rectP(x + w * 0.3, top - 30 - r() * 40, x + w * 0.55, top + 4), c, r, { size: 14, dens: 1.5, a: 0.25 });
      const cols = Math.max(2, Math.floor(w / 46)), gx = (w - 20) / cols;
      for (let j = 0; j < Math.floor((h - 40) / 62); j++) for (let i = 0; i < cols; i++) {
        const wx = x + 14 + i * gx + gx * 0.2, wy = top + 26 + j * 62, on = r() < (o.litRate ?? 0.5);
        fillPts(g, rough(rectP(wx, wy, wx + gx * 0.56, wy + 34), 0.8, i + j * 7, 10), on ? css(jit(lit[Math.floor(r() * lit.length)], r, 16)) : css(mixv(c, '#000000', 0.35)));
        if (on && wy < 900 && wx > 0 && wx < 1920) wins.push([wx + gx * 0.28, wy + 17]);
      }
      x += w + 6 + r() * 26; k++;
    }
    paintRegion(g, rectP(-120, 1010, 2180, 1230), o.ground || '#10162a', r, { size: 40, dens: 1.5, a: 0.3, stretch: 4, angVar: 0.08 });
    paperOver(g, 2300, 1300, 0.3);
  });
  return { plate, wins };
}
// a quantum computer as people picture it: gold tiers hanging from the ceiling. a: how solid it is (it does not exist yet)
function qmachine(g, x, y, s, a) {
  g.save(); g.globalAlpha *= a;
  for (const k of [-1, 1]) ink(g, [[x + k * 70 * s, y], [x + k * 30 * s, y + 520 * s]], 6 * s, { col: css('#c9a24c'), t0: 0.02, t1: 0.02, min: 0.8, seed: k + 3 });
  for (let i = 0; i < 5; i++) { const w = (190 - i * 30) * s, yy = y + (40 + i * 110) * s;
    cels(g, rough(catmull([[x - w, yy], [x - w * 0.9, yy - 16 * s], [x + w * 0.9, yy - 16 * s], [x + w, yy], [x + w * 0.9, yy + 16 * s], [x - w * 0.9, yy + 16 * s]], true, 4), 1, i, 12), { base: EI.brass, sh: EI.brassSh, sw: 8 * s, rim: EI.brassLt, rw: 3 * s, L: LIGHT, line: P.ink, lw: 2.4 * s, seed: i });
    for (let j = -2; j <= 2; j++) if (i < 4) seam(g, [[x + j * w * 0.36, yy + 14 * s], [x + j * (w - 30 * s) * 0.36, yy + 96 * s]], 2.4 * s, css('#94702c'), i * 7 + j, 0.9); }
  slab(g, x - 26 * s, y + 500 * s, x + 26 * s, y + 590 * s, '#d9dce2', '#9aa2aa', { sw: 5 * s, lw: 2.2 * s, seed: 9 });
  g.restore();
}
