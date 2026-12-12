// ---------- words over the pictures: the opening title and its hook, the two part names in the corner, the end card ----------
const TITLE = B.title.split(': '), GOLD = '#f3c95a';
const T_END = LN('closing', 2).t + LN('closing', 2).d + 1.0;      // the end card comes up here
const PARTS = [['ball', 'trampoline', 'Part one', 'Light and time'], ['trampoline', 'closing', 'Part two', 'Gravity']];
function overlay(g, t) {
  // the opening title: large, with its hook, gone before the first scene inside the train
  const ta = Math.min(seg(t, 0.5, 1.4), 1 - seg(t, CUE.ball - 1.3, CUE.ball - 0.5));
  if (ta > 0) {
    glow(g, 960, 290, 900, '#14233c', 0.6 * ta);
    caption(g, TITLE[0], { y: 290, size: 158, weight: 700, a: ta, col: '#fff0c4', maxW: 1800 });
    g.fillStyle = css(GOLD, 0.9 * ta); g.fillRect(960 - 380 * E.out3(ta), 322, 760 * E.out3(ta), 5);
    caption(g, TITLE[1] || '', { y: 398, size: 60, weight: 600, a: ta * seg(t, 0.9, 1.7), maxW: 1800 });
    caption(g, B.hook, { y: 462, size: 40, italic: true, a: ta * seg(t, 1.5, 2.3), col: '#ffe9a8', maxW: 1800 });
  }
  for (const [a0, a1, n, name] of PARTS) {
    const c = CUE[a0], e = a1 === 'closing' ? T_END - 0.5 : CUE[a1], a = Math.min(seg(t, c + 0.3, c + 0.8), 1 - seg(t, e - 0.7, e - 0.25)); if (a <= 0) continue;
    g.save(); g.font = '600 32px Georgia, "Times New Roman", serif'; const w = g.measureText(name).width + g.measureText(n + '  ·  ').width; g.restore();
    plaque(g, 48, 44, w + 52, 58, 0.55 * a, '#141a2c'); g.fillStyle = css(GOLD, a); g.fillRect(48, 44, 6, 58);
    caption(g, n + '  ·  ' + name, { x: 74, y: 84, align: 'left', size: 32, weight: 600, a, col: '#fff3d6', maxW: 1800 });
  }
  // the end card
  const ea = seg(t, T_END, T_END + 1.2);
  if (ea > 0) {
    glow(g, 960, 330, 900, '#0c1226', 0.7 * ea);
    caption(g, TITLE[0], { y: 300, size: 132, weight: 700, a: ea, col: '#fff0c4', maxW: 1800 });
    g.fillStyle = css(GOLD, 0.9 * ea); g.fillRect(660, 330, 600, 4);
    caption(g, TITLE[1] || '', { y: 398, size: 50, weight: 600, a: ea * seg(t, T_END + 0.4, T_END + 1.3), maxW: 1800 });
    caption(g, 'What will you ask next?', { y: 478, size: 46, italic: true, a: ea * seg(t, T_END + 1.0, T_END + 2.0), col: '#ffe9a8' });
  }
}
// small helpers the shots share
const hop = (tt, a, h = 18, d = 0.45) => -h * Math.sin(Math.PI * seg(tt, a, a + d));
const fadeIO = (t, a, b, d = 0.4) => Math.min(seg(t, a, a + d), 1 - seg(t, b - d, b));
const HANDS_BEHIND = { armL: [1.3, 0.9], armR: [1.85, 2.25] };
// the Einstein of Mira's imagination: a soft glow and a few sparks say that he is a daydream
function dreamy(g, x, y, s, a, tt, o) {
  if (a <= 0) return null;
  glow(g, x, y - 250 * s, 330 * s, '#fff1c4', 0.3 * a);
  const h = layer(g, a, gg => person(gg, x, y, s, Object.assign({ who: 'old', blink: blinkAt(tt, 9) }, o)));
  sparks(g, x - 120 * s, y - 380 * s, 26 * s, tt, 3, css('#fff4c2'), 31, 0.7 * a * (0.5 + 0.5 * Math.sin(tt * 2.1)));
  sparks(g, x + 130 * s, y - 250 * s, 22 * s, tt, 3, css('#fff4c2'), 37, 0.7 * a * (0.5 + 0.5 * Math.sin(tt * 1.7 + 2)));
  return h;
}
