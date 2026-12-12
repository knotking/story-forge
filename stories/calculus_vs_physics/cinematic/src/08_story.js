// ---------- the title, the chapter cards, the end card; shared staging for the two leads ----------
const CHAPS = [['zeno', 'Chapter 1', 'A Puzzle About Motion'], ['galileo', 'Chapter 2', 'Physics Asks the Question'], ['newton', 'Chapter 3', 'Calculus Is Born'], ['principia', 'Chapter 4', 'The Partnership'],
  ['quarrel', 'Chapter 5', 'The Quarrel'], ['einstein', 'Chapter 6', 'The Twist'], ['verdict', 'Chapter 7', 'The Verdict']];
const T_END = LN('verdict', 2).t + LN('verdict', 2).d + 0.7;      // the end card comes up here
function overlay(g, t) {
  // the opening title: large, with its hook, gone before the first chapter card
  const ta = Math.min(seg(t, 0.4, 1.3), 1 - seg(t, CUE.zeno - 1.3, CUE.zeno - 0.5));
  if (ta > 0) { glow(g, 960, 300, 760, '#2a1830', 0.5 * ta);
    tx(g, 'Calculus', 930 - txW(g, ' vs ', 90, 500, true) / 2, 330, 168, { weight: 700, a: ta, col: '#8fe0e6', align: 'right', edge: true });
    tx(g, 'vs', 960, 322, 90, { italic: true, a: ta, col: '#fff6e2', edge: true });
    tx(g, 'Physics', 990 + txW(g, ' vs ', 90, 500, true) / 2, 330, 168, { weight: 700, a: ta, col: '#ffb46a', align: 'left', edge: true });
    g.fillStyle = css(GOLD, 0.85 * ta); g.fillRect(960 - 420 * E.out3(ta), 372, 840 * E.out3(ta), 4);
    plaque(g, 330, 392, 1260, 70, 0.45 * ta * seg(t, 1.1, 1.9), '#14101e'); tx(g, B.title.split(': ')[1] + ' ' + B.hook, 960, 440, 50, { a: ta * seg(t, 1.1, 1.9), edge: true, italic: true }); }
  let ch = null, nx = T_END - 1.2; for (let i = 0; i < CHAPS.length; i++) if (CUE[CHAPS[i][0]] <= t) { ch = CHAPS[i]; nx = i + 1 < CHAPS.length ? CUE[CHAPS[i + 1][0]] : T_END - 1.2; }
  if (ch) { const c = CUE[ch[0]];
    const b = Math.min(seg(t, c + 0.1, c + 0.5), 1 - seg(t, c + 1.75, c + 2.1));      // the card that opens a chapter
    if (b > 0) { g.fillStyle = css('#14101e', 0.7 * b); g.fillRect(0, 380, W, 280); for (const y of [380, 660]) { g.fillStyle = css(GOLD, 0.8 * b); g.fillRect(0, y - 3, W, 6); }
      tx(g, ch[1].toUpperCase(), W / 2, 446, 34, { a: b, col: '#ffe2a0', weight: 600 }); tx(g, ch[2], W / 2, 572, 104, { weight: 600, a: b }); }
    const a = Math.min(seg(t, c + 2.1, c + 2.6), 1 - seg(t, nx - 0.7, nx - 0.25));     // then its name stays in the corner
    if (a > 0) { const w = txW(g, ch[2], 30, 600); plaque(g, 40, 30, w + 44, 54, 0.5 * a, '#141028'); g.fillStyle = css(GOLD, a); g.fillRect(40, 30, 6, 54); tx(g, ch[2], 62, 67, 30, { weight: 600, a, align: 'left', col: '#ffe9b8' }); } }
  // the end card
  const ea = seg(t, T_END, T_END + 1.2);
  if (ea > 0) { glow(g, 960, 300, 760, '#2a1830', 0.55 * ea);
    tx(g, 'Calculus', 930 - txW(g, ' & ', 90, 500, true) / 2, 310, 150, { weight: 700, a: ea, col: '#8fe0e6', align: 'right', edge: true });
    tx(g, '&', 960, 304, 90, { italic: true, a: ea, col: '#fff6e2', edge: true });
    tx(g, 'Physics', 990 + txW(g, ' & ', 90, 500, true) / 2, 310, 150, { weight: 700, a: ea, col: '#ffb46a', align: 'left', edge: true });
    g.fillStyle = css(GOLD, 0.85 * ea); g.fillRect(540, 350, 840, 4);
    plaque(g, 400, 374, 1120, 70, 0.5 * ea * seg(t, T_END + 0.6, T_END + 1.5), '#14101e');
    tx(g, 'Each keeps handing the other its next problem.', 960, 418, 50, { a: ea * seg(t, T_END + 0.6, T_END + 1.5), italic: true, edge: true }); }
}
const DISS = { in: { type: 'dissolve', dur: 0.6 } }, DIP = { in: { type: 'dip', dur: 0.9, color: '#0a0a14' } };
const IN = id => CHAPS.some(c => c[0] === id) ? DIP : DISS;
// a slow camera move over a shot of length D, from [cx, cy, zoom] to [cx, cy, zoom]
const push = (g, local, D, a, b) => { const u = E.io2(clamp(local / D)); cam(g, lerp(a[0], b[0], u), lerp(a[1], b[1], u), lerp(a[2], b[2], u)); return u; };
const FY = 900;                                                 // where feet stand in every scene
// the two leads standing at the right of a scene, watching the board. o.p / o.c are extra pose options for Physics / Calculus.
function duo(g, tt, age, o = {}) {
  const xs = o.x || [1650, 1790], s = o.s ?? 0.8, lookX = o.look ?? -0.8;
  const Pp = leadP(g, 'phys', age, xs[0], FY, s, Object.assign({ look: [lookX, -0.3], blink: blinkAt(tt, 11), tilt: -0.04, bob: Math.sin(tt * 1.7) * 1.5 }, o.p));
  const Pc = leadP(g, 'calc', age, xs[1], FY, s, Object.assign({ look: [lookX, -0.3], blink: blinkAt(tt, 12), tilt: -0.05, bob: Math.sin(tt * 1.5 + 1) * 1.5 }, o.c));
  return { p: Pp, c: Pc };
}
// a historical figure at the left, one hand out toward the board
function teacher(g, tt, who, o = {}) {
  const x = o.x ?? 250, s = o.s ?? 0.92, pt = o.point;
  return person(g, x, FY, s, Object.assign({ who, look: [0.7, -0.2], blink: blinkAt(tt, x), tilt: 0.04, bob: Math.sin(tt * 1.3 + x) * 1.2, smile: 0.4 }, pt ? { reachR: [pt[0] + Math.sin(tt * 3) * 4, pt[1]], bendR: -1 } : null, o));
}
const P_room = (seed, wall, wains, o = {}) => stagePlate(seed, Object.assign({ wall, wains, floor: ['#8a6a4a', '#6e5238'], board: true }, o));
const SKY_DAY = [[0, '#6fa6cf'], [420, '#a9cfe2'], [800, '#e9e6cf'], [960, '#f1e2b8']];
const SKY_DUSK = [[0, '#3a3566'], [300, '#7a5a8a'], [620, '#e08a6a'], [860, '#f6c878'], [960, '#f6d898']];
const SKY_STORM = [[0, '#2c3040'], [400, '#4a4e60'], [800, '#7a7680'], [960, '#8a8488']];
const SKY_NIGHT = [[0, '#0c1028'], [500, '#16204a'], [900, '#2a3566']];
const CLOUD = { sh: '#b8c4d4', mid: '#dfe6ec', lit: '#f6f4ea', hi: '#fffdf4', base: '#a8b6c8' };
