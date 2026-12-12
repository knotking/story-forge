// ================= Shots 13 to 17: the time traveler, Enlightenment, the random pick, the apple, and the close =================
// ---------- 13. The time traveler. Through the past, now and the future: the coin stays as it is, the lantern grows at every arch. ----------
const ARCH = [[420, 'the past'], [960, 'now'], [1500, 'the future']];
shot('traveler', CUE.traveler, CUE.enlight, () => hillPlate(1313, 'dusk', { clouds: [[250, 320, 420, 80, 5], [1230, 300, 460, 80, 6], [1850, 350, 280, 60, 4]], extra: (g, r, hillY) => {
  for (const [x] of ARCH) { const y = hillY(x) + 14, st = ['#a9a094', '#bdb4a6', '#8f867a'];
    for (const k of [-1, 1]) { const p = rough(rectP(x + k * 128 - 24, y - 290, x + k * 128 + 24, y), 2, x + k, 16); paintRegion(g, p, st[0], r, { size: 14, dens: 2, a: 0.35, cols: st }); for (let i = 1; i < 6; i++) seam(g, [[x + k * 128 - 22, y - i * 48], [x + k * 128 + 22, y - i * 48 + (r() - 0.5) * 6]], 1.8, css('#5a544c'), i, 0.6); inkLoop(g, p, 2.6, { col: css('#3a342e'), a: 0.8, seed: x + k }); }
    const c = []; for (let i = 0; i <= 24; i++) { const a = Math.PI + i / 24 * Math.PI; c.push([x + Math.cos(a) * 128, y - 290 + Math.sin(a) * 128]); }
    const top = rib(c, 1, 0, 1, () => 50); paintRegion(g, top, st[0], r, { size: 14, dens: 2, a: 0.35, cols: st }); for (let i = 2; i < 24; i += 3) seam(g, [[x + Math.cos(Math.PI + i / 24 * Math.PI) * 104, y - 290 + Math.sin(Math.PI + i / 24 * Math.PI) * 104], [x + Math.cos(Math.PI + i / 24 * Math.PI) * 152, y - 290 + Math.sin(Math.PI + i / 24 * Math.PI) * 152]], 1.8, css('#5a544c'), i, 0.6);
    inkLoop(g, top, 2.6, { col: css('#3a342e'), a: 0.8, seed: x }); for (let i = 0; i < 14; i++) dab(g, x + (r() - 0.5) * 300, y - 20 - r() * 90, 12 + r() * 14, 6, r() * 3, jit('#5a6a3c', r, 14), 0.6, r); }
} }), (g, local, t, S) => {
  const tt = on2(t), D = CUE.enlight - CUE.traveler, s1 = CUE['traveler-s1'], s2 = CUE['traveler-s2'], s3 = CUE['traveler-s3'];
  const X = [[CUE.traveler + 0.2, -90], [said('traveler', 1, 0.45), 190], [s2 - 0.2, 190], [said('traveler', 2, 0.42), 420], [said('traveler', 2, 1.0, 0.3), 960], [said('traveler', 3, 0.8), 1500], [said('traveler', 3, 1.0, 1.0), 1730]];
  const xAt = q => kf(q, X, E.io2), x = xAt(tt), mv = Math.abs(xAt(tt + 0.08) - x) > 1.2;
  g.save(); cam(g, lerp(930, 990, E.io2(local / D)), 540, 1.04);
  plateDraw(g, S.back);
  const open = E.out3(seg(tt, said('traveler', 1, 0.78), said('traveler', 1, 0.78) + 0.6));
  ARCH.forEach(([ax, name], i) => { const y = S.hillY(ax) + 14, pass = X[3 + i][0], fl = 1 - seg(tt, pass, pass + 0.8); halo(g, ax, y - 200, 150 * open, (0.5 + 0.5 * (tt >= pass - 0.2 ? fl : 0)) * open, ['#cfe0ff', '#fff0b8', '#ffd9c0'][i], 30 + i); if (tt >= pass - 0.1 && fl > 0) sparks(g, ax, y - 200, 150, tt, 8, css('#fff6d2'), 5 + i, fl); });
  const got = ARCH.reduce((n, _, i) => n + E.out3(seg(tt, X[3 + i][0], X[3 + i][0] + 0.5)), 0), y = S.hillY(clamp(x, 0, 1920)) + 6;
  const h = person(g, x, y, 0.8, { who: 'traveler', stride: mv ? Math.sin(tt * 9) * 0.55 : 0, bob: mv ? -3 * Math.abs(Math.sin(tt * 9)) : 0, armL: [1.9, 2.6], armR: [1.2, 1.1], look: [0.8, -0.1], smile: 0.4 + 0.15 * got, brow: 0.2 * got, blink: blinkAt(tt, 13) });
  coin(g, h.L[0] - 6, h.L[1] - 22, 21); const ls = 0.42 + 0.1 * got; lantern(g, h.R[0] + 6, h.R[1] + 160 * ls, ls, 0.2 + 0.26 * got + 0.03 * Math.sin(tt * 5));
  g.restore();
  ARCH.forEach(([ax, name], i) => caption(g, name, { x: (ax - lerp(930, 990, E.io2(local / D))) * 1.04 + 960, y: 392, size: 38, italic: true, a: 0.95 * fadeIO(t, CUE.traveler + 0.6 + i * 0.2, CUE.enlight - 0.2) }));
  topNote(g, 'Money has a time value because we cannot travel across time', 'p. 26', fadeIO(t, said('traveler', 1, 0.5), s2 - 0.2), { y: 110 });
  topNote(g, 'money: “the same value at any point in time”', 'p. 27', fadeIO(t, s2, CUE.enlight - 0.2), { x: 520, y: 110, size: 36 });
  topNote(g, 'knowledge from different time periods: “more value”', 'p. 27', fadeIO(t, s3, CUE.enlight - 0.2), { x: 1380, y: 110, size: 36 });
}, { in: { type: 'dissolve', dur: 0.7 } });

// ---------- 14. Enlightenment. One seeker under the night sky; the links spread from star to star until everything is joined. ----------
const STARS = Array.from({ length: 36 }, (_, i) => [110 + ((i % 9) + 0.2 + 0.6 * hash(i, 21)) * 190, 310 + Math.floor(i / 9) * 115 + (hash(i, 22) - 0.5) * 80 - 50 * Math.sin((i % 9) / 8 * Math.PI) - (Math.floor(i / 9) > 1 && Math.abs((i % 9) - 4) < 2 ? 190 : 0)]);
const SLINKS = (() => { const L = []; STARS.forEach((a, i) => { const d = STARS.map((b, j) => [Math.hypot(a[0] - b[0], a[1] - b[1]), j]).filter(q => q[1] !== i).sort((p, q) => p[0] - q[0]); for (const [, j] of d.slice(0, 3)) if (!L.some(l => (l[0] === j && l[1] === i) || (l[0] === i && l[1] === j))) L.push([i, j]); });
  const dist = l => Math.min(Math.hypot(STARS[l[0]][0] - 960, STARS[l[0]][1] - 700), Math.hypot(STARS[l[1]][0] - 960, STARS[l[1]][1] - 700)); return L.sort((a, b) => dist(a) - dist(b)); })();
shot('enlight', CUE.enlight, CUE.select, () => hillPlate(1414, 'night', { hillY: x => 870 - 60 * Math.exp(-Math.pow((x - 960) / 420, 2)) + 0.00002 * Math.pow(x - 960, 2) }), (g, local, t, S) => {
  const tt = on2(t), D = CUE.select - CUE.enlight, l0 = CUE['enlight-s1'] + 0.3, l1 = said('enlight', 2, 0.5), en = said('enlight', 2, 0.62), step = (l1 - l0) / SLINKS.length;
  g.save(); cam(g, 960, lerp(600, 500, E.io2(local / D)), lerp(1.12, 1.0, E.io2(local / D)));
  plateDraw(g, S.back);
  const fl = E.out3(seg(tt, en, en + 0.6)), gy = S.hillY(960) + 4;
  SLINKS.forEach(([a, b], i) => { const da = Math.hypot(STARS[a][0] - 960, STARS[a][1] - 700), db = Math.hypot(STARS[b][0] - 960, STARS[b][1] - 700); link(g, da < db ? STARS[a] : STARS[b], da < db ? STARS[b] : STARS[a], 3.6 + 1.6 * fl, seg(tt, l0 + i * step, l0 + i * step + 0.6), fl > 0.5 ? '#fff0b8' : KW.chalkGold, 0.75 + 0.2 * fl, i + 1); });
  link(g, [1012, gy - 96], STARS[SLINKS[0][0]], 4, seg(tt, l0 - 0.2, l0 + 0.4), KW.chalkGold, 0.85, 99);
  STARS.forEach((s, i) => starNode(g, s[0], s[1], (9 + 5 * hash(i, 7)) * (1 + 0.5 * fl) * (0.9 + 0.1 * Math.sin(tt * 2 + i)), 0.9));
  if (fl > 0) halo(g, 960, 420, 900 * fl, 0.35 * fl, KW.glow, 15);
  person(g, 960, gy, 0.62, { who: 'seeker', tilt: -0.06, look: [0.2, -1], brow: 0.4 + 0.6 * fl, smile: 0.4 + 0.5 * fl, armL: kf(tt, [[en, [1.74, 1.64]], [en + 0.6, [2.6, -2.4], E.out3]]), armR: kf(tt, [[en, [1.4, 1.5]], [en + 0.6, [0.5, -0.7], E.out3]]), mouth: 0.3 * fl, blink: fl < 0.2 && blinkAt(tt, 14) });
  lantern(g, 1012, gy + 2, 0.4, 0.8 + 0.05 * Math.sin(tt * 5));
  g.restore();
  const a = fadeIO(t, en, CUE.select - 0.2, 0.6); caption(g, '“Enlightenment”', { y: 180, size: 104, weight: 600, a, col: '#fff0b8' }); caption(g, 'the paper’s name for a state of complete knowledge · Remark 8, p. 27', { y: 232, size: 30, italic: true, a: a * 0.92 });
}, { in: { type: 'dissolve', dur: 0.8 } });

// ---------- 15. The random pick. Five papers, each worth infinity; one is drawn by chance, and then improved together. ----------
const SHX = i => 600 + i * 180, PICK = 3;
shot('select', CUE.select, CUE.apple, () => {
  const back = roomPlate(1515, { wall: '#b9a88f', wallCols: ['#b9a88f', '#c7b69c', '#a8977e'], wains: '#7a6a5c', floor: '#6a5a4c', floorCols: ['#6a5a4c', '#7a6858', '#5a4a3e'], floorY: 830,
    win: { x: 110, y: 180, w: 260, h: 330, sky: [[0, '#86b0d2'], [220, '#cfdfe0'], [330, '#efe2c4']], frame: '#ece2cc' },
    extra: (g, r) => { paintRegion(g, rough(rectP(500, 190, 1420, 410), 2, 7, 20), '#b9895a', r, { size: 18, dens: 2, a: 0.3, cols: ['#b9895a', '#c79a6a', '#a8784c'] }); for (const [a, b, c, d] of [[486, 176, 1434, 194], [486, 406, 1434, 424], [486, 176, 504, 424], [1416, 176, 1434, 424]]) slab(g, a, b, c, d, EI.wood, EI.woodSh, { sw: 4, seed: a + b }); shelf(g, r, 1500, 470, 330, BOOKS, 9); } });
  return { back };
}, (g, local, t, S) => {
  const tt = on2(t), D = CUE.apple - CUE.select, i0 = said('select', 1, 0.2), hop0 = said('select', 1, 0.72), hop1 = said('select', 1, 1.0, 0.2), dn = said('select', 2, 0.55), co = CUE['select-s3'] + 0.2;
  g.save(); cam(g, lerp(960, 975, E.io2(local / D)), lerp(520, 545, E.io2(local / D)), lerp(1.0, 1.06, E.io2(local / D)));
  plateDraw(g, S.back);
  const hopping = tt >= hop0 && tt < hop1, hopI = hopping ? [0, 3, 1, 4, 2, 0, 4, 1, 3][Math.floor((tt - hop0) / 0.17) % 9] : (tt >= hop1 ? PICK : -1), down = E.io3(seg(tt, dn, dn + 1.1)), coach = E.out3(seg(tt, co, co + 0.6));
  for (let i = 0; i < 5; i++) {
    if (i === PICK && down > 0) continue; const x = SHX(i), k = pop(tt, CUE.select + 0.3 + i * 0.1);
    if (i === hopI) halo(g, x, 300, 150, 1, KW.glow, 3 + i);
    if (k > 0) { sheet(g, x, 300, 112 * k, 146 * k, (hash(i, 5) - 0.5) * 0.08, 50 + i, 3); fillPts(g, ring(x, 238, 6, 6, 10), css(KW.red)); infinity(g, x, 340, 30, 6, seg(tt, i0 + i * 0.22, i0 + i * 0.22 + 0.4), KW.goldSh); }
  }
  // the reviewer and the author stand behind the desk
  person(g, 800, 852, 0.9, { who: 'reviewer', lean: 0.05 * coach, look: [lerp(0.2, 0.9, coach), lerp(-0.9, 0.9, down)], tilt: 0.05 * coach, smile: 0.3 + 0.4 * coach, brow: 0.2, reachR: coach > 0 ? [lerp(900, 930, coach), lerp(700, 640, coach) - 6 * Math.sin(tt * 6) * coach] : null, blink: blinkAt(tt, 15) });
  person(g, 1130, 852, 0.9, { who: 'author', lean: -0.05 * coach, look: [lerp(-0.2, -0.9, coach), lerp(-0.9, 0.9, down)], tilt: -0.05 * coach + 0.04 * Math.sin(tt * 7) * coach, bob: 3 * Math.sin(tt * 7) * coach, smile: lerp(0.1, 1, coach), brow: 0.5 * coach, worry: 0.6 * (1 - coach) * (tt >= hop0 ? 1 : 0), blink: blinkAt(tt, 16) });
  desk(g, 520, 650, 880, 210, '#8f6c4a');
  if (down > 0) { const x = lerp(SHX(PICK), 965, down), y = lerp(300, 640, down); if (down < 1) halo(g, x, y, 130, 0.9, KW.glow, 8); sheet(g, x, y, lerp(112, 150, down), lerp(146, 22, down), 0.5 * Math.sin(down * Math.PI), 50 + PICK, down > 0.8 ? 0 : 3);
    if (coach > 0.3) { starNode(g, 965, 606, 14 * pop(tt, co + 0.5), 1); sparks(g, 965, 606, 60, tt, 6, css(KW.gold), 6, 0.8); } }
  // the editor draws one with her eyes shut
  const pk = E.out3(seg(tt, hop0 - 0.4, hop0));
  person(g, 1640, 852, 0.9, { who: 'editor', armL: kf(tt, [[hop0 - 0.4, [1.74, 1.64]], [hop0, [3.5, 3.9], E.out3], [hop1 + 0.6, [3.5, 3.9]], [hop1 + 1.1, [1.74, 1.64], E.io2]]), blink: hopping || blinkAt(tt, 17), look: [-0.9, -0.3], smile: 0.4 + 0.4 * coach, tilt: -0.04 * pk, brow: 0.3 * pk });
  g.restore();
  topNote(g, '“a random selection from the options available would suffice”', 'Remark 7, p. 26', fadeIO(t, said('select', 1, 0.5), CUE['select-s2'] - 0.1), { y: 96 });
  topNote(g, '“randomly from a pool of papers meeting certain basic quality criteria”', 'the paper’s Conclusion, p. 28', fadeIO(t, CUE['select-s2'] + 0.2, CUE.apple - 0.2), { y: 96 });
}, { in: { type: 'dissolve', dur: 0.7 } });

// ---------- 16. The apple. Leaves have been falling all along; it takes an apple on the head to notice. ----------
const APPLE_PAL = ['#3f6a34', '#5a8a44', '#7aa856', '#a9cc78'];
function appleTree(g, r, x, y, pal, o = {}) {
  tree(g, x, y, 640, 50, pal, r, Object.assign({ crownR: 250, lumps: 11, crownY: 0.76 }, o));
  for (let i = 0; i < 16; i++) { const a = r() * TAU, d = Math.sqrt(r()); const ax = x + 30 + Math.cos(a) * d * 280, ay = y - 500 + Math.sin(a) * d * 130; g.fillStyle = css(o.apple || '#c8473c'); g.beginPath(); g.ellipse(ax, ay, 10, 11, 0, 0, TAU); g.fill(); g.fillStyle = css(o.appleLt || '#f08a70', 0.8); g.beginPath(); g.ellipse(ax - 3, ay - 3, 3.5, 4, 0, 0, TAU); g.fill(); }
}
const HILL16 = x => 856 - 30 * Math.exp(-Math.pow((x - 700) / 600, 2)) + 0.00002 * Math.pow(x - 960, 2);
shot('apple', CUE.apple, CUE.closing, () => hillPlate(1616, 'day', { hillY: HILL16, clouds: [[1560, 540, 480, 100, 6], [140, 180, 300, 70, 4]], extra: (g, r, hy) => appleTree(g, r, 620, hy(620) + 10, APPLE_PAL) }), (g, local, t, S) => {
  const tt = on2(t), D = CUE.closing - CUE.apple, hit = said('apple', 3, 0.72), fall0 = hit - 0.34, sx = 800, gy = S.hillY(sx) + 6, s = 0.76, headY = gy - 434 * s;
  g.save(); cam(g, lerp(1000, 880, E.io2(local / D)), lerp(540, 560, E.io2(local / D)), lerp(1.0, 1.1, E.io2(local / D)));
  plateDraw(g, S.back);
  // leaves, falling the whole time
  for (let i = 0; i < 8; i++) { const u = ((tt * (0.16 + 0.05 * hash(i, 3)) + hash(i, 4)) % 1), x = 420 + hash(i, 5) * 520 + 40 * Math.sin(u * 9 + i), y = lerp(470, HILL16(x) + 10, u); cels(g, xf(catmull([[-11, 3], [-2, -7], [11, -5], [3, 6]], true, 5), mat(x, y, u * 9 + i)), { base: hash(i, 6) < 0.4 ? '#c9a24c' : '#7aa856', lw: 1.4, line: P.ink, L: LIGHT, seed: i, la: 0.8 }); }
  const dz = seg(tt, hit, hit + 0.28), up = E.out3(seg(tt, hit + 0.7, hit + 1.1)), got = E.out3(seg(tt, hit + 1.3, hit + 1.8));
  // the connection that was there all along: drawn in once it has been noticed
  if (got > 0) { link(g, [sx + 6, 372], [sx + 150, gy - 6], 5, got, KW.chalkGold, 0.9, 5); for (let i = 0; i < 3; i++) chalkArrow(g, [sx + 230 + i * 70, 430], [sx + 230 + i * 70, lerp(430, 620, got)], 5, got, '#fff0b8'); }
  person(g, sx, gy + 7 * Math.sin(Math.PI * dz), s, { who: 'seeker', tilt: 0.1 * Math.sin(Math.PI * dz) - 0.06 * up, look: [lerp(0.8, 0.2, up), lerp(0.1, -1, up)], blink: (dz > 0 && dz < 1) || (tt < hit && blinkAt(tt, 18)), brow: lerp(0, 0.9, up), worry: Math.sin(Math.PI * seg(tt, hit, hit + 0.7)), smile: lerp(0.3, 1, got), mouth: 0.6 * Math.sin(Math.PI * seg(tt, hit, hit + 0.6)), armR: kf(tt, [[hit + 0.1, [1.4, 1.5]], [hit + 0.4, [-0.6, -2.2], E.out3], [hit + 1.2, [-0.6, -2.2]], [hit + 1.7, [-1.2, -1.5], E.out3]]) });
  // the apple: hangs, drops, bounces off her head and rolls to a stop
  const ap = tt < fall0 ? [sx + 6, 372 + 3 * Math.sin(tt * 2), 0] : tt < hit ? [sx + 6, lerp(372, headY - 14, E.in2(seg(tt, fall0, hit))), 0]
    : (() => { const u = seg(tt, hit, hit + 0.9), x = sx + 6 + 150 * u, b = Math.abs(Math.sin(u * Math.PI * 2.0)) * (1 - u) * 190; return [x, lerp(headY - 14, gy - 14, E.out2(Math.min(1, u * 1.6))) - b * (u > 0.62 ? 0.4 : 1) * (u < 0.0 ? 0 : 1), u * 5]; })();
  apple(g, ap[0], ap[1], 17, ap[2]);
  if (dz > 0 && dz < 1) sparks(g, sx + 4, headY - 6, 60, tt, 7, css('#fff6d2'), 8, 1);
  if (got > 0.2) sparks(g, sx + 4, headY - 60, 70, tt, 6, css(KW.gold), 9, 0.9 * (1 - seg(tt, hit + 2.8, hit + 3.4)));
  g.restore();
  topNote(g, '“Just because we do not see a connection does not mean that there is no connection.”', 'the paper’s Conclusion, p. 28', fadeIO(t, said('apple', 1, 0.3), CUE['apple-s2'] + 1.2), { x: 1340, y: 150, maxW: 980, size: 40 });
  topNote(g, '“we sometimes only notice things that hit us”', 'p. 28', fadeIO(t, hit + 0.9, CUE.closing - 0.2), { x: 1340, y: 190, maxW: 980, size: 42 });
}, { in: { type: 'dissolve', dur: 0.7 } });

// ---------- 17. The close. Dusk on the same hill: everyone in the film arrives with a lantern, and the lights join up. Then the title and the paper. ----------
const CROWD = [['traveler', -120, 770], ['author', -120, 510], ['clerk', -120, 370], ['typeA', -120, 220], ['editor', 2040, 1170], ['reviewer', 2040, 1340], ['typeZ', 2040, 1510]], RANK = [0, 2, 4, 6, 1, 3, 5];   // who arrives when: the ones who go furthest in come first, so nobody walks through anybody
shot('closing', CUE.closing, DUR, () => hillPlate(1717, 'dusk', { hillY: HILL16, clouds: [[1300, 250, 560, 120, 6], [300, 160, 360, 80, 4]], extra: (g, r, hy) => appleTree(g, r, 620, hy(620) + 10, ['#2c4430', '#3c5a3a', '#55744a', '#7a9458'], { bark: '#3a2c26', barkDk: '#1e1612', barkLt: '#6a5446', apple: '#8f3a34', appleLt: '#c86a5a' }) }), (g, local, t, S) => {
  const tt = on2(t), D = DUR - CUE.closing, a0 = CUE['closing-s1'] + 0.2, a1 = said('closing', 2, 0.95), cxm = lerp(900, 960, E.io2(local / D));
  g.save(); cam(g, cxm, lerp(560, 530, E.io2(local / D)), lerp(1.08, 1.0, E.io2(local / D)));
  plateDraw(g, S.back);
  const arr = CROWD.map((_, i) => lerp(a0 + 1.6, a1, RANK[i] / (CROWD.length - 1))), lit = arr.map(a => E.out3(seg(tt, a, a + 0.4)));
  const pts = [];
  // the far ones first, so that nobody is drawn through anybody
  CROWD.forEach(([who, x0, x1], i) => { const c = carrier(g, tt, who, x0, x1, arr[i] - 3.2, arr[i] - 0.1, S.hillY(x1) + 6, 0.66, 965, lit[i]); pts[i] = c.p; });
  const gy = S.hillY(965) + 8, hs = person(g, 965, gy, 0.7, { who: 'seeker', armR: [0.4, -0.9], smile: 0.8, brow: 0.3, look: [0.6 * Math.sin(tt * 0.7), -0.1], blink: blinkAt(tt, 19) });
  lantern(g, hs.R[0] + 4, hs.R[1] + 64, 0.42, 0.95 + 0.04 * Math.sin(tt * 5)); const me = [hs.R[0] + 4, hs.R[1] + 20];
  const order = [3, 2, 1, 0].map(i => pts[i]).concat([me], [4, 5, 6].map(i => pts[i])), on = [3, 2, 1, 0].map(i => lit[i]).concat([1], [4, 5, 6].map(i => lit[i]));
  for (let i = 0; i + 1 < order.length; i++) link(g, order[i], order[i + 1], 4.5, Math.min(on[i], on[i + 1]), KW.chalkGold, 0.9, 120 + i);
  const SK = [[240, 300], [520, 200], [820, 260], [1120, 190], [1400, 270], [1680, 210]], all = Math.min(...lit);
  SK.forEach((s, i) => { const w = a1 + 0.2 + i * 0.25; starNode(g, s[0], s[1], 14 * pop(tt, w), 1); link(g, order[Math.min(7, i + 1)], s, 3.6, seg(tt, w + 0.2, w + 0.9), '#fff0b8', 0.75, 130 + i); if (i) link(g, SK[i - 1], s, 3.6, seg(tt, w + 0.5, w + 1.1), KW.chalkGold, 0.8, 140 + i); });
  g.restore();
  topNote(g, '“by anyone from anywhere about anything”', 'the paper’s Conclusion, pp. 28 to 29', fadeIO(t, said('closing', 2, 0.55), ENDT + 0.2), { y: 110, size: 46 });
}, { in: { type: 'dissolve', dur: 0.8 } });
