// ---------- The Long Hunt for Primes: the cast's colours, lettering, the blackboard room and small props ----------
Object.assign(WHO, {
  euclid: { coat: '#efe6d2', coatSh: '#c9bca0', shoe: '#8a6a48', shirt: '#f6f0e2', tie: '#efe6d2', skin: '#e2b48c', skinSh: '#c08e68', hair: '#d9d6d0', hairSh: '#a9a6a2', wild: 0.35, dress: true },
  erat: { coat: '#c98a4a', coatSh: '#97602e', shoe: '#7a5a3c', shirt: '#f3e6cc', tie: '#c98a4a', skin: '#dcae86', skinSh: '#b98862', hair: '#4a3a30', hairSh: '#2c211b', wild: 0, dress: true },
  fermat: { coat: '#3b3340', coatSh: '#26202b', trousers: '#34303a', trSh: '#221f27', shoe: '#1e1a1c', shirt: '#f4efe4', tie: '#f4efe4', skin: '#f0caa6', skinSh: '#d4a17e', hair: '#4b362a', hairSh: '#2e2019', wild: 0.75 },
  gauss: { coat: '#3f5a4c', coatSh: '#2a3f35', trousers: '#5a5348', trSh: '#3e3932', shoe: '#2a2420', shirt: '#f3ecdc', tie: '#a8443c', skin: '#f1cba6', skinSh: '#d8a380', hair: '#6a4a30', hairSh: '#46301e', wild: 0 },
  riemann: { coat: '#3a3f52', coatSh: '#262a3a', trousers: '#33364a', trSh: '#222436', shoe: '#1c1c24', shirt: '#d9d6e0', tie: '#3a3f52', skin: '#d9b6a4', skinSh: '#b48e84', hair: '#3a2c2a', hairSh: '#221918', wild: 0, glasses: true },
  coder: { coat: '#c9703c', coatSh: '#96502a', shoe: '#3a2a24', shirt: '#f3e9d6', tie: '#f3e9d6', skin: '#e9c09a', skinSh: '#c99872', hair: '#3a2a22', hairSh: '#22160f', wild: 0, bun: true, plain: true, dress: true, glasses: true },
  prof: { coat: '#6a7684', coatSh: '#4a5562', trousers: '#4a4c54', trSh: '#33353c', shoe: '#2a2624', shirt: '#eef0ee', tie: '#6a7684', skin: '#b98660', skinSh: '#946646', hair: '#2a2422', hairSh: '#151110', wild: 0, glasses: true },
  kayal: { coat: '#3f6f8a', coatSh: '#2b4f66', trousers: '#4c4a44', trSh: '#34332f', shoe: '#2a2624', shirt: '#f1ece0', tie: '#3f6f8a', skin: '#b07c56', skinSh: '#8c5e3e', hair: '#1c1614', hairSh: '#0c0908', wild: 0, plain: true },
  saxena: { coat: '#9a5a3c', coatSh: '#6f3e28', trousers: '#44464e', trSh: '#2e3038', shoe: '#2a2624', shirt: '#f1ece0', tie: '#9a5a3c', skin: '#c08e66', skinSh: '#9a6c4a', hair: '#1c1614', hairSh: '#0c0908', wild: 0, plain: true, glasses: true },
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
// a brass padlock; open 1 = shackle up and swung aside, 0 = shut
function padlock(g, x, y, s, open) {
  const sh = xf(catmull([[-46, 0], [-46, -70], [-30, -112], [0, -124], [30, -112], [46, -70], [46, 0]], false, 5), mat(x - 46 * s * 0, y - 150 * s - 44 * s * open, 0, s));
  ink(g, sh, 30 * s, { col: css(EI.ironSh), t0: 0.01, t1: 0.01, min: 0.9 }); ink(g, sh, 20 * s, { col: css('#9aa2aa'), t0: 0.01, t1: 0.01, min: 0.9 });
  cels(g, xf(rough(catmull([[-82, -160], [82, -160], [90, -150], [90, -10], [80, 0], [-80, 0], [-90, -10], [-90, -150]], true, 3), 1.2, 3, 12), mat(x, y, 0, s)), { base: EI.brass, sh: EI.brassSh, sw: 12 * s, rim: EI.brassLt, rw: 4 * s, L: LIGHT, line: P.ink, lw: 3.2 * s, seed: 4 });
  fillPts(g, ring(x, y - 92 * s, 15 * s), css('#3a2c1c')); fillPts(g, [[x - 7 * s, y - 86 * s], [x + 7 * s, y - 86 * s], [x + 11 * s, y - 44 * s], [x - 11 * s, y - 44 * s]], css('#3a2c1c'));
}
function candle(g, x, y, t, lit) {
  slab(g, x - 34, y - 10, x + 34, y, EI.brass, EI.brassSh, { sw: 3, seed: 3 }); slab(g, x - 11, y - 96, x + 11, y - 10, '#efe6cc', '#c9bc9a', { sw: 4, lw: 2, seed: 4 });
  seam(g, [[x, y - 96], [x + 1, y - 108]], 2.2, P.ink, 5);
  if (lit <= 0) return; const k = Math.floor(t * 12), w = 1 + 0.12 * (hash(k, 3) - 0.5), lean = 5 * (hash(k, 7) - 0.5);
  glowDot(g, x, y - 128, 150 * lit, '#ffd98a', 0.4 * lit);
  fillPts(g, catmull([[x - 12 * w, y - 112], [x - 8, y - 134], [x + lean, y - 166 * (0.9 + 0.1 * w)], [x + 9, y - 134], [x + 12 * w, y - 112], [x, y - 104]], true, 5), css('#ffb347', lit));
  fillPts(g, catmull([[x - 6, y - 112], [x + lean * 0.5, y - 142], [x + 6, y - 112], [x, y - 107]], true, 5), css('#fff3c4', lit));
}
