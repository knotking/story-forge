// ---------- props and painted rooms. Everything is inked like a cel; rooms are painted once into plates. ----------
const EI = { wood: '#8f6c4a', woodSh: '#614831', woodLt: '#b8946c', brass: '#c9a24c', brassSh: '#94702c', brassLt: '#ecd28a', iron: '#565a60', ironSh: '#383b40', white: '#efe9dc', whiteSh: '#c2bdb2', chalk: '#f1eee2' };
const rectP = (x0, y0, x1, y1) => [[x0, y0], [x1, y0], [x1, y1], [x0, y1]];
function slab(g, x0, y0, x1, y1, base, sh, o = {}) { cels(g, rough(rectP(x0, y0, x1, y1), o.rough ?? 1.3, o.seed ?? 5, 10), Object.assign({ base, sh, sw: o.sw ?? 7, L: LIGHT, line: P.ink, lw: o.lw ?? 2.6, seed: o.seed ?? 5 }, o)); }
function tableP(g, x, y, w, h, o = {}) {
  const col = o.col || EI.wood, sh = o.sh || EI.woodSh;
  for (const lx of [x + w * 0.07, x + w * 0.88]) slab(g, lx, y + 14, lx + w * 0.05, y + h, sh, sh, { sw: 0, seed: lx | 0 });
  slab(g, x, y, x + w, y + 30, col, sh, { sw: 9, lw: 3, seed: 8, after: gg => { for (let i = 0; i < 5; i++) seam(gg, [[x + w * (0.08 + 0.18 * i), y + 8 + i % 2 * 6], [x + w * (0.2 + 0.18 * i), y + 10 + i % 3 * 4]], 1.6, css(sh), 30 + i, 0.6); } });
}
function windowP(g, r, w) {
  g.save(); g.beginPath(); g.rect(w.x, w.y, w.w, w.h); g.clip();
  g.save(); g.translate(w.x, w.y); paintSky(g, w.w, w.h, w.sky, r, { n: 240, var: 6 }); g.restore();
  if (w.paint) w.paint(g, r);
  g.restore();
  const fr = w.frame || '#ece2cc', sh = mixv(fr, '#5a4a3a', 0.4), k = 16;
  const bar = (a, b, c, d, sd) => slab(g, a, b, c, d, fr, sh, { sw: 4, lw: 2.2, seed: sd, rough: 0.9 });
  bar(w.x + w.w / 2 - 6, w.y, w.x + w.w / 2 + 6, w.y + w.h, 1); bar(w.x, w.y + w.h * 0.38 - 6, w.x + w.w, w.y + w.h * 0.38 + 6, 2);
  bar(w.x - k, w.y - k, w.x + w.w + k, w.y, 3); bar(w.x - k, w.y, w.x, w.y + w.h, 4); bar(w.x + w.w, w.y, w.x + w.w + k, w.y + w.h, 5);
  bar(w.x - k - 14, w.y + w.h, w.x + w.w + k + 14, w.y + w.h + 24, 6);
}
// a painted room: wall wash, optional window and dado, floor, skirting, a little wear. o.extra(g, r) paints the furniture.
function roomPlate(seed, o) {
  const r = RNG(seed), fy = o.floorY ?? 860;
  return makePlate(-80, -60, 2080, 1200, 1.25, g => {
    paintRegion(g, rectP(-80, -60, 2000, fy), o.wall, r, { size: 52, dens: 1.2, a: 0.22, cols: o.wallCols, ang: 1.3, angVar: 1.4, stretch: 2.6 });
    for (let i = 0; i < 46; i++) dab(g, -80 + r() * 2080, -60 + r() * 170, 260 + r() * 320, 50 + r() * 70, (r() - 0.5) * 0.2, mixv(o.wall, '#2e2420', 0.55), 0.07, r);
    for (let i = 0; i < 9; i++) { const x = r() * 1900, y = 60 + r() * (fy - 260); seam(g, [[x, y], [x + 14 + r() * 30, y + 22 + r() * 30], [x + 8 + r() * 40, y + 60 + r() * 50]], 1.5, mixc(o.wall, '#3a2a20', 0.5), 40 + i, 0.5); }
    if (o.wains) { paintRegion(g, rectP(-80, fy - 200, 2000, fy), o.wains, r, { size: 40, dens: 1.3, a: 0.25, cols: [o.wains, mixv(o.wains, '#000000', 0.1), mixv(o.wains, '#ffffff', 0.1)], ang: 1.57, angVar: 0.2, stretch: 3 }); seam(g, [[-80, fy - 200], [960, fy - 202], [2000, fy - 200]], 3, mixc(o.wains, '#20140e', 0.6), 3, 0.8); }
    if (o.win) windowP(g, r, o.win);
    paintRegion(g, rectP(-80, fy, 2000, 1140), o.floor, r, { size: 44, dens: 1.5, a: 0.3, cols: o.floorCols, stretch: 4.5, angVar: 0.08 });
    for (let i = 1; i < 5; i++) seam(g, [[-80, fy + i * i * 14], [900, fy + i * i * 14 + 2], [2000, fy + i * i * 14]], 1.6, mixc(o.floor, '#20140e', 0.5), 50 + i, 0.45);
    paintRegion(g, rectP(-80, fy - 24, 2000, fy), mixv(o.wains || o.wall, '#3a2a20', 0.4), r, { size: 30, dens: 1, a: 0.2 });
    if (o.win) { const w = o.win; g.save(); g.globalCompositeOperation = 'soft-light'; fillPts(g, [[w.x - 120, fy + 30], [w.x + w.w - 80, fy + 30], [w.x + w.w - 260, 1140], [w.x - 420, 1140]], css(P.sun, 0.55)); g.restore(); }
    if (o.extra) o.extra(g, r);
    paperOver(g, 2080, 1200, 0.3);
  });
}
// books or files on a shelf: every spine a different size, color and lean
function shelf(g, r, x, y, w, cols, n = 12) {
  slab(g, x - 14, y, x + w + 14, y + 16, EI.wood, EI.woodSh, { sw: 4, seed: x | 0 });
  let px = x;
  for (let i = 0; i < n && px < x + w - 20; i++) {
    const bw = 16 + r() * 24, bh = 70 + r() * 60, lean = r() < 0.15 ? 0.12 : (r() - 0.5) * 0.03, c = cols[Math.floor(r() * cols.length)];
    cels(g, xf(rectP(0, -bh, bw, 0), mat(px, y, lean)), { base: jit(c, r, 16), sh: mixv(c, '#20140e', 0.35), sw: 4, L: LIGHT, line: P.ink, lw: 1.8, seed: i });
    px += bw + (r() < 0.2 ? 26 * r() : 1);
  }
}
// the Maschinchen (after the 1908 idea): a hand-cranked pair of discs that multiplies a tiny charge; a leaf electroscope shows it
function sparks(g, x, y, R, t, n, col, seed, a = 1) {
  const k = Math.floor(t * 12);
  for (let i = 0; i < n; i++) { const an = hash(i + k * 13, seed) * TAU, r0 = R * (0.25 + 0.3 * hash(i, seed + k)), r1 = R * (0.7 + 0.5 * hash(i + 7, seed + k)); ink(g, [[x + Math.cos(an) * r0, y + Math.sin(an) * r0], [x + Math.cos(an + 0.2) * (r0 + r1) / 2, y + Math.sin(an + 0.2) * (r0 + r1) / 2], [x + Math.cos(an) * r1, y + Math.sin(an) * r1]], R * 0.09, { col, a, seed: i, t0: 0.4, t1: 0.5 }); }
}
// a 1916 biplane in profile, with the humped "cat's back" wing section exaggerated so it reads
function chalk(g, pts, w, prog = 1, col = EI.chalk, seed = 5, a = 0.92) {
  if (prog <= 0) return; const d = pts.length < 8 ? densify(pts, false, 7) : pts, n = Math.max(2, Math.round(d.length * clamp(prog)));
  ink(g, d.slice(0, n), w, { col, seed, t0: 0.04, t1: 0.04, min: 0.6, jit: 0.5, jl: 9, a });
}
function chalkText(g, text, x, y, size, prog, col = EI.chalk, a = 0.92) {
  if (prog <= 0) return; g.save(); g.font = `italic ${size}px Georgia, "Times New Roman", serif`; g.textAlign = 'left';
  const wd = g.measureText(text).width; g.beginPath(); g.rect(x - 10, y - size * 1.1, (wd + 20) * clamp(prog), size * 1.6); g.clip();
  g.fillStyle = css(col, a); g.fillText(text, x, y); g.restore(); return wd;
}
