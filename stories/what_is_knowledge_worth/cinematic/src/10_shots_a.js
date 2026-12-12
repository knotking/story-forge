// ================= What Is Knowledge Worth? Shots 1 to 6: the title, the question, two extremes, connections, money over time, the money machine =================
const PAPER_TITLE = 'The Economics of Enlightenment: Time Value of Knowledge and the Net Present Value (NPV) of Knowledge Machines, A Proposed Approach Adapted from Finance';
const ENDT = said('closing', 2, 1, 0.9);                       // the end card comes up after the last line
// the paper's citation, as the paper prints it; y = the baseline of the author line
function cite(g, y, a) {
  caption(g, 'Ravi Kashyap (2019)', { y, size: 46, weight: 600, a });
  caption(g, PAPER_TITLE, { y: y + 96, size: 31, italic: true, maxW: 1320, a: a * 0.96 });
  caption(g, 'B.E. Journal of Economic Analysis and Policy, 20(2)', { y: y + 146, size: 28, a: a * 0.92 });
}
// a quotation or a label at the top of the frame with where it is in the paper
function topNote(g, text, ref, a, o = {}) {
  if (a <= 0) return; caption(g, text, { x: o.x ?? W / 2, y: o.y ?? 104, size: o.size ?? 40, italic: o.italic ?? true, maxW: o.maxW ?? 1500, a, align: o.align });
  if (ref) caption(g, ref, { x: o.x ?? W / 2, y: (o.y ?? 104) + 40, size: 25, a: a * 0.85, align: o.align });
}
const fadeIO = (t, a, b, d = 0.4) => Math.min(seg(t, a, a + d), 1 - seg(t, b - d, b));
function overlay(g, t) {
  const s3 = CUE['title-s3'];
  const a = Math.min(seg(t, 0.4, 1.2), 1 - seg(t, s3 - 0.9, s3 - 0.3));         // the title: large, first thing on screen
  if (a > 0) { caption(g, B.title, { y: 190, size: 116, weight: 700, maxW: 1840, a }); caption(g, B.hook, { y: 262, size: 42, italic: true, a: a * 0.96 }); }
  const c = fadeIO(t, s3 - 0.1, CUE.question - 0.2, 0.5); if (c > 0) cite(g, 110, c);      // then the paper, smaller
  const e = seg(t, ENDT, ENDT + 1.2);
  if (e > 0) { g.fillStyle = css('#0c1020', 0.62 * e); g.fillRect(0, 0, W, H); caption(g, B.title, { y: 330, size: 112, weight: 700, maxW: 1840, a: e }); caption(g, B.hook, { y: 394, size: 40, italic: true, a: e * 0.96 }); cite(g, 540, e); }
}
const BOOKS = ['#7c3c34', '#3d5570', '#5f7c3a', '#c9a24c', '#6d5b4b', '#d9cdb0', '#8a3f4c', '#2f7f86'];

// a brass balance; x, y = the foot of its post. tilt > 0 puts the right pan down. onL / onR draw what sits in each pan.
function balance(g, x, y, s, tilt, onL, onR) {
  const br = { base: EI.brass, sh: EI.brassSh, sw: 4 * s, rim: EI.brassLt, rw: 2 * s, L: LIGHT, line: P.ink, lw: 2.2 * s }, piv = [x, y - 285 * s], arm = 235 * s;
  cels(g, ring(x, y - 9 * s, 96 * s, 12 * s, 24), Object.assign({ seed: 2 }, br)); cels(g, rectP(x - 8 * s, y - 285 * s, x + 8 * s, y - 14 * s), Object.assign({ seed: 3 }, br));
  const ends = [[piv[0] - Math.cos(tilt) * arm, piv[1] - Math.sin(tilt) * arm], [piv[0] + Math.cos(tilt) * arm, piv[1] + Math.sin(tilt) * arm]];
  cels(g, capsule(ends[0], ends[1], 13 * s, 13 * s), Object.assign({ seed: 4 }, br)); cels(g, ring(piv[0], piv[1], 17 * s, 17 * s, 16), Object.assign({ seed: 5 }, br));
  ends.forEach((e, i) => {
    const py = e[1] + 150 * s;
    for (const k of [-1, 1]) ink(g, [e, [e[0] + k * 66 * s, py]], 2.6 * s, { col: css(EI.brassSh), t0: 0, t1: 0, min: 0.8, seed: i + k });
    cels(g, ring(e[0], py + 5 * s, 82 * s, 11 * s, 24), Object.assign({ seed: 6 + i }, br)); (i ? onR : onL)(e[0], py);
  });
}

// ---------- 1. Title. A study at dusk: coins in one pan, a lantern in the other. On "infinity" the lantern's side drops. ----------
shot('title', 0, CUE.question, () => {
  const back = roomPlate(101, { wall: '#b39c78', wallCols: ['#b39c78', '#c2ab86', '#a38b68'], wains: '#7a5f48', floor: '#6a5240', floorCols: ['#6a5240', '#7a604a', '#584434'], floorY: 830,
    win: { x: 150, y: 320, w: 300, h: 290, sky: [[0, '#3c4478'], [130, '#b9788a'], [230, '#f3c98a'], [290, '#f6dca8']], frame: '#d8c9a6' },
    extra: (g, r) => { for (const yy of [470, 640]) shelf(g, r, 1360, yy, 440, BOOKS, 14); tableP(g, 560, 660, 800, 190, { col: '#8f6c4a' }); bookFlat(g, 610, 660, 150, 30, '#3d5570', 3); bookFlat(g, 622, 630, 130, 26, '#7c3c34', 4); } });
  return { back };
}, (g, local, t, S) => {
  const tt = on2(t), u = local / CUE.question, drop = said('title', 2, 0.82);
  g.save(); cam(g, lerp(960, 975, E.io2(u)), lerp(540, 520, E.io2(u)), lerp(1.0, 1.08, E.io2(u)));
  plateDraw(g, S.back);
  const k = seg(tt, drop, drop + 0.5), tilt = tt < drop ? 0.035 * Math.sin(tt * 1.4) + 0.05 * Math.sin(Math.PI * seg(tt, said('title', 1, 0.55), said('title', 1, 0.95))) * Math.sin(tt * 6)
    : kf(tt, [[drop, 0.02], [drop + 0.16, -0.05, E.out2], [drop + 0.42, 0.33, E.in3], [drop + 0.6, 0.27, E.out2], [drop + 0.8, 0.31, E.io2]]);
  const glow = lerp(0.35, 1, E.out3(k)) + 0.04 * Math.sin(tt * 5);
  balance(g, 960, 660, 1, tilt, (x, y) => { coinStack(g, x - 26, y, 5, 56, 2); coinStack(g, x + 30, y, 3, 56, 5); }, (x, y) => lantern(g, x, y, 0.66, glow));
  const wow = E.out3(seg(tt, drop + 0.25, drop + 0.6));
  person(g, 1570, 852, 0.9, { who: 'seeker', bob: -5 * wow, armL: kf(tt, [[drop + 0.2, [1.74, 1.64]], [drop + 0.6, [2.5, -2.2], E.out3]]), tilt: -0.05 - 0.05 * wow, look: [-1, lerp(0.1, 0.4, wow)], brow: wow, smile: lerp(0.2, 0.7, wow), mouth: 0.5 * wow * (1 - seg(tt, drop + 1.6, drop + 2.0)), blink: wow < 0.5 && blinkAt(tt, 1) });
  if (k > 0.5) sparks(g, 960 + 226, 660 - 285 + 150 - 20, 80, tt, 7, css(KW.glow), 9, 1 - seg(tt, drop + 0.5, drop + 1.2));
  g.restore();
  motes(g, t, 22, 5, [100, 200, 900, 560], '#fff2d4', 0.3);
});

// ---------- 2. The question, on a board. Then the paper's own picture: knowledge under "the umbrella of assets". ----------
function chalkIcons(g, tt, t0) {
  const p = k => seg(tt, t0 + k * 0.35, t0 + k * 0.35 + 0.5);
  for (let i = 0; i < 4; i++) chalk(g, ring(430, 846 - i * 16, 40, 11, 22).concat([[470, 846 - i * 16]]), 4, p(0), KW.chalkGold, 30 + i);                                    // coins
  chalk(g, catmull([[560, 852], [560, 770], [572, 748], [574, 700], [590, 700], [592, 748], [604, 770], [604, 852], [560, 852]], false, 4), 4, p(1), KW.chalkRed, 35);   // a wine bottle
  chalk(g, [[660, 852], [660, 730], [780, 730], [780, 852], [660, 852]], 4, p(2), KW.chalkBlue, 36); chalk(g, catmull([[672, 838], [700, 790], [722, 812], [746, 770], [770, 838]], false, 5), 3, p(2), KW.chalkBlue, 37);   // a painting
}
shot('question', CUE.question, CUE.people, () => ({ back: boardPlate(202, { col: '#2f4a40' }) }), (g, local, t, S) => {
  const tt = on2(t), D = CUE.people - CUE.question, q0 = said('question', 1, 0.14), q1 = said('question', 1, 1.0), qm = lerp(q0, q1, 0.56), u0 = said('question', 2, 0.02), kn = said('question', 2, 0.72);
  g.save(); cam(g, lerp(960, 930, E.io2(local / D)), 540, lerp(1.0, 1.05, E.io2(local / D)));
  plateDraw(g, S.back);
  chalkWord(g, 'Question 1  (p. 5)', 190, 168, 40, seg(tt, CUE.question + 0.3, CUE.question + 0.9), KW.chalkBlue);
  chalkWord(g, '“What is the value of knowledge', 190, 262, 76, seg(tt, q0, qm)); chalkWord(g, 'in any field?”', 190, 352, 76, seg(tt, qm, q1));
  // the umbrella
  const can = []; for (let i = 0; i <= 40; i++) { const a = Math.PI + i / 40 * Math.PI; can.push([640 + Math.cos(a) * 350, 650 + Math.sin(a) * 200]); }
  chalk(g, can, 6, seg(tt, u0, u0 + 0.8), EI.chalk, 11);
  for (let i = 0; i < 4; i++) chalk(g, catmull([[290 + i * 175, 650], [377 + i * 175, 618], [465 + i * 175, 650]], false, 6), 5, seg(tt, u0 + 0.6 + i * 0.12, u0 + 0.9 + i * 0.12), EI.chalk, 12 + i);
  chalk(g, catmull([[640, 652], [640, 850], [636, 872], [614, 880], [598, 866]], false, 8), 6, seg(tt, u0 + 0.9, u0 + 1.5), EI.chalk, 17);
  chalkWord(g, 'assets', 640, 580, 70, seg(tt, u0 + 1.2, u0 + 1.9), EI.chalk, 'center');
  chalkIcons(g, tt, u0 + 1.6);
  const lx = kf(tt, [[kn, 1320], [kn + 0.7, 880, E.out3]]), ly = 852 - 46 * Math.sin(Math.PI * seg(tt, kn, kn + 0.7)), on = seg(tt, kn + 0.6, kn + 1.0);
  if (tt >= kn) { lantern(g, lx, ly, 0.72, 0.25 + 0.75 * on); if (on > 0 && on < 1) sparks(g, lx, ly - 60, 70, tt, 6, css(KW.glow), 4, 1); }
  chalkWord(g, 'knowledge', 880, 716, 40, seg(tt, kn + 0.9, kn + 1.5), KW.chalkGold, 'center');
  const pt = E.out3(seg(tt, u0 + 0.2, u0 + 0.7));
  person(g, 1590, 1330, 1.5, { who: 'clerk', reachL: [lerp(1420, 1380, pt), lerp(840, 700, pt)], tilt: -0.06, look: [-0.9, lerp(-0.5, 0.1, pt)], brow: 0.3, smile: 0.4, mouth: 0, blink: blinkAt(tt, 2) });
  g.restore();
}, { in: { type: 'dissolve', dur: 0.7 } });

// ---------- 3. Two extremes. Type A among everything already known, reaching for one more page; Type Z with nothing, wanting nothing. ----------
shot('people', CUE.people, CUE.connect, () => {
  const back = roomPlate(303, { wall: '#8fa39a', wallCols: ['#8fa39a', '#9db0a6', '#7f948b'], floor: '#75604c', floorCols: ['#75604c', '#856e58', '#63503e'], floorY: 830,
    extra: (g, r) => {
      for (const yy of [300, 470, 640]) shelf(g, r, 40, yy, 700, BOOKS, 22);
      for (const [x, n] of [[70, 12], [232, 7], [600, 9], [742, 5]]) for (let i = 0; i < n; i++) bookFlat(g, x + (r() - 0.5) * 16, 846 - i * 30, 118 + r() * 30, 30, BOOKS[Math.floor(r() * BOOKS.length)], x + i);
      seam(g, [[1500, 838], [1640, 842], [1800, 838]], 2, css('#4a3a2c'), 4, 0.5);
    } });
  return { back };
}, (g, local, t, S) => {
  const tt = on2(t), a0 = said('people', 2, 0.42), z0 = said('people', 3, 0.0), mid = said('people', 3, 0.62);
  g.save(); cam(g, 960, lerp(548, 532, E.io2(local / (CUE.connect - CUE.people))), 1.03);
  plateDraw(g, S.back);
  // the middle: an ordinary seeker, who looks from one to the other
  const mk_ = E.out3(seg(tt, mid, mid + 0.5));
  if (mk_ > 0) halo(g, 960, 640, 300 * mk_, 0.7 * mk_, KW.glow, 21);
  person(g, 960, 846, 0.8, { who: 'seeker', look: [kf(tt, [[CUE['people-s2'], 0], [CUE['people-s2'] + 0.4, -1, E.out3], [z0 - 0.2, -1], [z0 + 0.3, 1, E.out3], [mid - 0.2, 1], [mid + 0.2, 0, E.out3]]), 0], smile: lerp(0.2, 0.9, mk_), brow: 0.3 * mk_, bob: -4 * Math.sin(Math.PI * seg(tt, mid, mid + 0.4)), blink: blinkAt(tt, 3) });
  // Type A: the new page hovers just out of reach
  const pa = E.out2(seg(tt, a0, a0 + 1.0)), px = 440 + 26 * Math.sin(tt * 1.3), py = lerp(-80, 330, pa) + 12 * Math.sin(tt * 2.1), want = E.out3(seg(tt, a0 + 0.5, a0 + 0.9));
  person(g, 430, 850, 0.92, { who: 'typeA', bob: -9 * want - 3 * want * Math.abs(Math.sin(tt * 5)), reachL: want > 0 ? [px - 24, py + 70] : null, reachR: want > 0 ? [px + 28, py + 70] : null, tilt: 0.05 * want, look: [0.1, -want], brow: want, smile: 0.2, mouth: 0.4 * want, blink: want < 0.5 && blinkAt(tt, 4) });
  if (pa > 0) { halo(g, px, py, 110, 0.9, KW.glow, 5); sheet(g, px, py, 62, 80, 0.12 * Math.sin(tt * 1.7), 6, 4); }
  // Type Z: the same kind of page drifts past and lies unnoticed
  const pz = seg(tt, z0, said('people', 3, 0.45)), zx = lerp(1700, 1650, pz) + 40 * Math.sin(pz * 7) * (1 - pz), zy = lerp(-80, 836, E.in2(pz));
  person(g, 1490, 850, 0.92, { who: 'typeZ', shrug: 0.4 * Math.sin(Math.PI * seg(tt, z0 + 1.2, z0 + 2.2)), blink: true, smile: 0.8, tilt: 0.03 });
  if (pz > 0) { if (pz < 1) halo(g, zx, zy, 100, 0.8, KW.glow, 5); sheet(g, zx, zy, 62, pz >= 1 ? 16 : 80, pz >= 1 ? 0.04 : 1.2 * Math.sin(pz * 6), 7, pz >= 1 ? 0 : 4); }
  g.restore();
  const la = fadeIO(t, CUE['people-s2'] - 0.2, CUE.connect - 0.2), lz = fadeIO(t, z0 - 0.2, CUE.connect - 0.2), lm = fadeIO(t, mid, CUE.connect - 0.2);
  caption(g, 'Type A', { x: 1000, y: 150, size: 54, weight: 600, a: la, align: 'right' }); caption(g, 'has all the known knowledge', { x: 1000, y: 192, size: 30, italic: true, a: la * 0.95, align: 'right' });
  caption(g, 'Type Z', { x: 1490, y: 300, size: 54, weight: 600, a: lz }); caption(g, 'has none · values it at zero', { x: 1490, y: 342, size: 30, italic: true, a: lz * 0.95 });
  caption(g, 'everyone in between', { x: 960, y: 452, size: 34, italic: true, a: lm, col: '#fff0b8' });
  caption(g, 'Definitions 1 and 2, p. 8', { x: 1860, y: 70, size: 25, a: 0.85 * fadeIO(t, CUE.people + 0.5, CUE.connect - 0.2), align: 'right' });
}, { in: { type: 'dissolve', dur: 0.7 } });

// ---------- 4. Knowledge as connections. Elements of the universe hang in a night sky; lines join them. Then the "knowledge machines". ----------
const ELEMS = [[300, 300, 'moon'], [560, 210, 'star'], [820, 340, 'apple'], [1080, 220, 'leaf'], [1340, 330, 'drop'], [1620, 230, 'coin'], [470, 540, 'tree'], [980, 560, 'flame'], [1480, 550, 'stone']];
const LINKS = [[0, 1], [1, 2], [2, 3], [3, 4], [4, 5], [0, 6], [6, 7], [2, 7], [7, 8], [4, 8]];
function elem(g, kind, x, y, s) {
  const T = p => xf(p, mat(x, y, 0, s)), C = (pts, base, sh, seed) => cels(g, T(pts), { base, sh, sw: 5 * s, L: LIGHT, line: P.inkCool, lw: 2 * s, seed });
  halo(g, x, y, 62 * s, 0.55, '#cfe0ff', 3);
  if (kind === 'moon') C(catmull([[6, -30], [-22, -20], [-30, 4], [-16, 26], [10, 30], [-4, 14], [-8, -6]], true, 5), '#f6efc8', '#cfc79a', 2);
  else if (kind === 'star') { const p = []; for (let i = 0; i < 10; i++) p.push(pol([0, 0], i * TAU / 10 - Math.PI / 2, i % 2 ? 13 : 30)); C(p, '#fff0b8', '#e9b94a', 3); }
  else if (kind === 'apple') apple(g, x, y + 4 * s, 24 * s);
  else if (kind === 'leaf') C(catmull([[-30, 14], [-8, -22], [30, -18], [10, 18]], true, 6), '#8fbf6a', '#5f8f46', 4);
  else if (kind === 'drop') C(catmull([[0, -32], [18, 2], [12, 24], [-12, 24], [-18, 2]], true, 6), '#8fc4e6', '#5f96be', 5);
  else if (kind === 'coin') coin(g, x, y, 26 * s);
  else if (kind === 'tree') { C(rectP(-5, 0, 5, 30), '#7a5a3c', '#523a26', 6); C(scallop(0, -8, 28, 41, 7), '#6fa05a', '#4a7a40', 7); }
  else if (kind === 'flame') C(catmull([[0, -34], [16, -4], [14, 22], [-14, 22], [-18, 0], [-6, -10]], true, 6), '#f39a4a', '#c8602c', 8);
  else C(scallop(0, 4, 26, 77, 6, 0.75), '#a9a6a0', '#77746f', 9);
}
const MACH = [[420, 'person'], [690, 'journal'], [960, 'book'], [1230, 'music'], [1500, 'robot']], MLINK = [6, 6, 7, 8, 8], NEWL = [[1, 6], [3, 7], [0, 2], [5, 8], [1, 3]];
shot('connect', CUE.connect, CUE.money, () => hillPlate(404, 'night', { hillY: x => 852 + 0.00002 * Math.pow(x - 960, 2) }), (g, local, t, S) => {
  const tt = on2(t), l0 = said('connect', 1, 0.42), m0 = CUE['connect-s3'], D = CUE.money - CUE.connect;
  g.save(); cam(g, 960, lerp(520, 545, E.io2(local / D)), lerp(1.06, 1.0, E.io2(local / D)));
  plateDraw(g, S.back);
  LINKS.forEach(([a, b], i) => link(g, ELEMS[a], ELEMS[b], 5, seg(tt, l0 + i * 0.42, l0 + i * 0.42 + 0.5), KW.chalkGold, 0.9, i + 1));
  const lp_ = seg(tt, l0 + 4.4, l0 + 5.0); if (lp_ > 0) { const c = ring(1688, 196, 42, 34, 40), n = Math.max(2, Math.round(c.length * lp_)); ink(g, c.slice(0, n), 4.5, { col: css(KW.chalkGold), t0: 0.05, t1: 0.05, min: 0.5, a: 0.9 }); }   // "a link from one element to the same element"
  MACH.forEach(([x, kind], i) => {
    const w = said('connect', 3, [0.02, 0.24, 0.46, 0.66, 0.84][i]), k = pop(tt, w); if (k <= 0) return;
    link(g, [x, 690], ELEMS[MLINK[i]], 4.5, seg(tt, w + 0.35, w + 0.9), '#fff0b8', 0.85, 20 + i); link(g, ELEMS[NEWL[i][0]], ELEMS[NEWL[i][1]], 5, seg(tt, w + 0.8, w + 1.4), KW.chalkGold, 0.9, 30 + i);
    const y = S.hillY(x) + 4;
    if (kind === 'person') person(g, x, y, 0.42 * k, { who: 'author', look: [0.3, -1], armR: [-1.0, -1.4], smile: 0.8, blink: blinkAt(tt, 7) });
    else if (kind === 'journal') for (let j = 0; j < 4; j++) sheet(g, x + (j % 2 ? 5 : -4), y - 8 - j * 9 * k, 110 * k, 14 * k, 0.03 * (j % 2 ? 1 : -1), 40 + j, 0);
    else if (kind === 'book') { bookFlat(g, x - 62 * k, y, 124 * k, 30 * k, '#7c3c34', 5); bookFlat(g, x - 52 * k, y - 30 * k, 108 * k, 28 * k, '#3d5570', 6); bookFlat(g, x - 58 * k, y - 58 * k, 112 * k, 26 * k, '#c9a24c', 7); }
    else if (kind === 'music') noteP(g, x - 20, y - 60 - 8 * Math.sin(tt * 3), 1.2 * k, '#fff0b8');
    else robot(g, x, y, 0.95 * k, tt);
  });
  ELEMS.forEach(([x, y, kind], i) => elem(g, kind, x, y + 5 * Math.sin(tt * 0.9 + i * 1.7), 1.05 * pop(tt, CUE.connect + 0.25 + i * 0.12)));
  g.restore();
  topNote(g, '“Knowledge is a connection between elements of this universe.”', 'Definition 3, p. 10', fadeIO(t, said('connect', 1, 0.3), CUE['connect-s2'] - 0.2), { y: 92 });
  topNote(g, 'Knowledge machines: whatever creates, discovers or records the connections', 'Definition 4, p. 11', fadeIO(t, CUE['connect-s2'] + 0.1, CUE.money - 0.2), { y: 92, size: 36 });
}, { in: { type: 'dissolve', dur: 0.7 } });

// ---------- 5. The time value of money. A sum now, the same sum later; brought back to today, the later one shrinks. ----------
shot('money', CUE.money, CUE.machine, () => ({ back: boardPlate(505, { col: '#34465a', wall: '#c9b99c' }) }), (g, local, t, S) => {
  const tt = on2(t), D = CUE.machine - CUE.money, a0 = said('money', 1, 0.14), b0 = said('money', 1, 0.5), q0 = said('money', 1, 0.78), s2 = CUE['money-s2'], mv = said('money', 2, 0.42);
  g.save(); cam(g, lerp(940, 960, E.io2(local / D)), 540, lerp(1.05, 1.0, E.io2(local / D)));
  plateDraw(g, S.back);
  chalkWord(g, 'The time value of money', 190, 168, 44, seg(tt, CUE.money + 0.3, CUE.money + 1.1), KW.chalkBlue); chalkWord(g, 'pp. 12 to 14', 190, 214, 28, seg(tt, CUE.money + 0.9, CUE.money + 1.4), KW.chalkBlue);
  chalkArrow(g, [200, 760], [1300, 760], 6, seg(tt, CUE.money + 0.5, CUE.money + 1.5));
  for (const [x, w, t0] of [[380, 'now', a0 - 0.3], [1120, 'later', b0 - 0.3]]) { chalk(g, [[x, 742], [x, 780]], 5, seg(tt, t0, t0 + 0.3)); chalkWord(g, w, x, 836, 50, seg(tt, t0 + 0.1, t0 + 0.6), EI.chalk, 'center'); }
  const kA = pop(tt, a0), kB = pop(tt, b0), sl = E.io3(seg(tt, mv, mv + 1.3));
  if (kA > 0) coinStack(g, 380, 742, 6, 92 * kA, 3);
  if (kB > 0) { const bx = lerp(1120, 600, sl), sc = lerp(1, 0.62, sl); coinStack(g, bx, 742, 6, 92 * kB * sc, 6);
    const q = fadeIO(tt, q0, mv + 0.2, 0.3); if (q > 0) for (let i = 0; i < 3; i++) chalkWord(g, '?', 1050 + i * 70 + 6 * Math.sin(tt * 3 + i), 540 - 26 * (i % 2) + 5 * Math.sin(tt * 2.2 + i * 2), 76, q, KW.chalkRed, 'center');
    if (sl > 0 && sl < 1) for (let i = 0; i < 4; i++) ink(g, [[bx + 70 + i * 40, 690 - i * 22], [bx + 150 + i * 46, 690 - i * 22]], 4, { col: css(EI.chalk), a: 0.6, seed: i }); }
  const f0 = said('money', 2, 0.05);
  chalkWord(g, 'PV  =  FV / (1 + i)', 620, 420, 70, seg(tt, f0, f0 + 1.1)); chalkWord(g, 'n', 620 + chalkW(g, 'PV  =  FV / (1 + i)', 70) + 6, 384, 44, seg(tt, f0 + 1.0, f0 + 1.3));
  chalkWord(g, 'value today  =  value later, discounted   (Eq. 1, p. 14)', 620, 478, 30, seg(tt, f0 + 1.1, f0 + 2.0), KW.chalkBlue);
  const pt = E.out3(seg(tt, a0, a0 + 0.5)), pt2 = E.io2(seg(tt, mv, mv + 1.0));
  person(g, 1600, 1330, 1.5, { who: 'clerk', reachL: [lerp(1440, 1400, pt) - 20 * pt2, lerp(860, 730, pt)], tilt: -0.05, look: [-1, 0.1], brow: 0.2 + 0.4 * pt2, smile: 0.4, blink: blinkAt(tt, 5) });
  g.restore();
}, { in: { type: 'dissolve', dur: 0.7 } });

// ---------- 6. The money machine. It pays out while nobody is looking; when people step in, it goes dark. ----------
function moneyMachine(g, x, y, s, on, t) {
  const T = p => xf(p, mat(x, y, 0, s)), M = { base: '#6f8a80', sh: '#4c6259', sw: 9 * s, rim: '#a9c2b6', rw: 3 * s, L: LIGHT, line: P.ink, lw: 2.8 * s }, br = { base: EI.brass, sh: EI.brassSh, sw: 4 * s, rim: EI.brassLt, rw: 2 * s, L: LIGHT, line: P.ink, lw: 2.2 * s };
  for (const px of [-130, 110]) cels(g, T(rectP(px - 12, -44, px + 12, 0)), { base: EI.ironSh, lw: 2 * s, line: P.ink, L: LIGHT, seed: 1 });
  cels(g, T([[150, -190], [262, -118], [262, -92], [150, -140]]), Object.assign({ seed: 2 }, br));                                           // the chute
  cels(g, T([[-110, -300], [-150, -372], [70, -372], [30, -300]]), Object.assign({ seed: 3 }, br));                                          // the hopper
  cels(g, T(rough(rectP(-170, -300, 150, -40), 1.3, 4, 12)), Object.assign({ seed: 4 }, M, { after: gg => { for (let i = 0; i < 3; i++) seam(gg, T([[-150, -110 - i * 60], [130, -108 - i * 60]]), 2 * s, css('#4c6259'), 8 + i, 0.5); } }));
  const ga = t * 4 * on; cels(g, T(ring(60, -210, 46, 46, 24)), Object.assign({ seed: 5 }, br)); for (let k = 0; k < 6; k++) seam(g, T([[60, -210], pol([60, -210], ga + k * TAU / 6, 40)]), 3 * s, css(EI.brassSh), k);
  cels(g, T(ring(-70, -200, 34, 34, 20)), { base: '#f3ecdc', sh: '#cfc6b0', sw: 4 * s, L: LIGHT, line: P.ink, lw: 2 * s, seed: 6 }); seam(g, T([[-70, -200], pol([-70, -200], -2.4 + 1.9 * on + 0.1 * Math.sin(t * 9) * on, 26)]), 3 * s, css(KW.red), 7);
  const lampXY = T([[-40, -412]])[0]; if (on > 0.05) halo(g, lampXY[0], lampXY[1], 120 * s * on, on, '#ffe07a', 9);
  cels(g, T(rectP(-52, -386, -28, -372)), Object.assign({ seed: 8 }, br)); cels(g, T(ring(-40, -412, 26, 28, 18)), { base: mixv('#5a5650', '#ffe07a', on), sh: mixv('#3a3632', '#e9b94a', on), sw: 5 * s, L: LIGHT, line: P.ink, lw: 2.2 * s, seed: 9 });
  const ca = t * 5 * on; ink(g, T([[-170, -150], [-210, -150], [-210 + Math.cos(ca) * 6, -150 + Math.sin(ca) * 44]]), 7 * s, { col: css(EI.ironSh), t0: 0, t1: 0, min: 0.8, seed: 3 });
  cels(g, T(ring(-210 + Math.cos(ca) * 6, -150 + Math.sin(ca) * 50, 10, 12, 10)), { base: EI.wood, sh: EI.woodSh, sw: 2, L: LIGHT, line: P.ink, lw: 1.8 * s, seed: 5 });
  cels(g, T(rectP(200, -26, 360, 0)), Object.assign({ seed: 11 }, br));
}
shot('machine', CUE.machine, CUE.lantern, () => {
  const back = roomPlate(606, { wall: '#a8937a', wallCols: ['#a8937a', '#b8a388', '#98826a'], wains: '#6a5a50', floor: '#5a4a40', floorCols: ['#5a4a40', '#6a584c', '#4a3c34'], floorY: 830,
    win: { x: 1380, y: 150, w: 360, h: 330, sky: [[0, '#86b0d2'], [220, '#cfdfe0'], [330, '#efe2c4']], frame: '#d8c9a6' },
    extra: (g, r) => { shelf(g, r, 90, 330, 420, ['#c9834a', '#c9a24c', '#3d5570', '#8a6f52', '#d9cdb0'], 11); for (let i = 0; i < 4; i++) ink(g, [[1010 + i * 70, 250 - (i % 2) * 24], [1014 + i * 70, 400 + (i % 3) * 30]], 6, { col: css(EI.ironSh), t0: 0, t1: 0.4, min: 0.5, seed: i, a: 0.7 }); } });
  return { back };
}, (g, local, t, S) => {
  const tt = on2(t), D = CUE.lantern - CUE.machine, w0 = said('machine', 1, 0.3), off = said('machine', 1, 0.68), T0 = CUE.machine + 0.4;
  g.save(); cam(g, lerp(900, 990, E.io2(local / D)), lerp(560, 540, E.io2(local / D)), lerp(1.1, 1.0, E.io2(local / D)));
  plateDraw(g, S.back);
  const on = 1 - E.out3(seg(tt, off, off + 0.25)), run = Math.min(tt, off);
  moneyMachine(g, 560, 848, 1.15, on, run);
  const mx_ = 560, s = 1.15, n = Math.max(0, Math.floor((run - T0) * 1.6));
  for (let i = 0; i < Math.min(n, 12); i++) coinStack(g, mx_ + (236 + (i % 4) * 34) * s, 848 - 26 * s - Math.floor(i / 4) * 0, 1 + Math.floor(i / 4), 30 * s, i);
  if (tt < off + 0.4) for (let i = 0; i < 3; i++) { const u = ((run - T0) * 1.6 + i / 3) % 1, e = (tt - T0) * 1.6 - u; if (tt > T0 && (tt < off || u > ((off - T0) * 1.6 % 1))) coin(g, mx_ + (262 + 30 * u) * s, 848 - (105 - 80 * u * u) * s, 13 * s, { seed: i }); }
  const sad = E.out3(seg(tt, off + 0.2, off + 0.7));
  [['author', 1130, 0.0], ['reviewer', 1350, 0.35], ['traveler', 1570, 0.7]].forEach(([who, x1, dl], i) => {
    walker(g, tt, who, 2150 + i * 60, x1, w0 + dl, off - 0.15 + dl * 0.9, 852, 0.9, { look: [-1, 0.2 * sad], smile: lerp(0.8, -0.5, sad), brow: lerp(0.4, -0.3, sad), worry: sad, armL: i === 0 ? kf(tt, [[off - 0.4, [1.74, 1.64]], [off, [2.9, 3.0], E.out3], [off + 1.0, [2.9, 3.0]], [off + 1.5, [1.9, 1.7], E.io2]]) : null, shrug: i === 2 ? sad : 0, keep: true });
  });
  if (tt >= off && tt < off + 0.45) sparks(g, 560 - 46, 848 - 474, 60, tt, 6, css('#3a3632'), 3, 1 - seg(tt, off + 0.2, off + 0.45));
  g.restore();
  topNote(g, '“Money Machine”', 'the paper, p. 12', fadeIO(t, said('machine', 1, 0.25), CUE.lantern - 0.2), { x: 1180, y: 120, size: 58, italic: false });
}, { in: { type: 'dissolve', dur: 0.7 } });
