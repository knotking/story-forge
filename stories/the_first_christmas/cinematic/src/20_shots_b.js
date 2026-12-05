// ================= The First Christmas: the birth, the shepherds, the angels =================
// who is in the stable, seen from far off (the wide plate). o: born (0..1 the child's glow), extra(g) draws visitors
function stableWide(g, t, S, o = {}) {
  const tt = on2(t), { x, y, s } = STB, k = 0.6 * s / 0.92, born = o.born ?? 1;
  plateDraw(g, S.back);
  const st = o.star || STB.star; greatStar(g, st[0], st[1], o.starR ?? 24, t, o.starA ?? 1, { beam: (o.beam ?? 1) * (y - 520 * s - st[1]), beamW: 4 });
  ox(g, x - 250 * s, y - 14, k * 0.86, tt, { lie: true, blink: blinkAt(tt, 11), fade: 0 });
  donkey(g, x + 270 * s, y - 6, k * 0.8, tt, { flip: true, ear: Math.sin(tt * 1.1) > 0.92 ? 1 : 0, blink: blinkAt(tt, 12) });
  manger(g, x + 10, y + 8, k);
  if (born > 0) babe(g, x + 4, y + 8 - 136 * k, k * 0.9, { glow: born });
  who(g, 'mary', x - 120 * s, y + 12, k, Object.assign({ sit: 'kneel', look: [0.9, 0.4], smile: 0.6, blink: blinkAt(tt, 1), shut: born > 0.9 && blinkAt(tt * 0.4, 5), reachL: [x - 70 * s, y - 120 * k], reachR: [x - 50 * s, y - 130 * k], bendL: -1 }, o.mary));
  const J = who(g, 'joseph', x + 150 * s, y + 12, k * 1.02, Object.assign({ look: [-0.9, 0.5], smile: 0.5, blink: blinkAt(tt, 2), armR: [1.0, 0.2], tilt: -0.06 }, o.joseph));
  staff(g, J.R, 250 * k, k);
  if (o.extra) o.extra(g, tt, k);
  g.save(); g.globalCompositeOperation = 'screen'; glow(g, x, y - 120 * s, 420 * s, '#ffcf80', 0.2 + 0.14 * born); g.restore();
}
// the stable from inside. o: born, mary / joseph (pose), front(g, tt) draws visitors
function stableIn(g, t, S, o = {}) {
  const tt = on2(t), born = o.born ?? 1, mgx = o.mgx ?? 1010;
  plateDraw(g, S.back); greatStar(g, 400, 200, 15, t, 1);
  ox(g, o.oxX ?? 330, 916, 1.0, tt, { lie: true, blink: blinkAt(tt, 11), head: 4 * Math.sin(tt * 0.7) });
  donkey(g, 1700, 930, 0.98, tt, { flip: true, ear: Math.sin(tt * 1.1) > 0.92 ? 1 : 0, blink: blinkAt(tt, 12), head: 20 });
  slab(g, 1500, 640, 1880, 664, '#6a4226', '#3e2414', { sw: 5, seed: 12, rough: 2 });
  if (o.back) o.back(g, tt);
  if (!o.held) { manger(g, mgx, 960, 1.42); if (born > 0) babe(g, mgx - 6, 960 - 136 * 1.42, 1.3, { glow: born }); }
  if (o.front) o.front(g, tt);
  g.save(); g.globalCompositeOperation = 'screen'; glow(g, mgx, 760, 760, '#ffc870', o.held ? 0.08 : 0.16 + 0.1 * born); g.restore();
}

// ---------- the night of the birth: the stable under the star, then inside ----------
shot('stable-wide', CUE.stable, at('stable', 1, 0.5), () => ({ back: P_stableW() }), (g, local, t, S) => {
  const l = LN('stable'), u = seg(t, CUE.stable, l.t + l.d * 0.5), born = E.io2(seg(t, l.t + 1.6, l.t + 3.4)), k = E.io2(u);
  g.save(); cam(g, 960, lerp(250, 690, k), lerp(1.0, 1.36, k));
  stableWide(g, t, S, { born, starA: 0.75 + 0.25 * born, beam: 0.3 + 0.7 * born, mary: born < 0.5 ? { look: [0.6, 0.6], reachL: undefined, reachR: undefined } : {} });
  g.restore(); tint(g, '#0c1440', 0.05);
}, DIP);
shot('stable-in', at('stable', 1, 0.5), CUE.shepherds, () => ({ back: P_stableIn() }), (g, local, t, S) => {
  const l = LN('stable'), t0 = l.t + l.d * 0.5, u = seg(t, t0, CUE.shepherds), lay = seg(on2(t), t0, l.t + l.d * 0.74), k = E.io2(u);
  g.save(); cam(g, lerp(1010, 1010, k), lerp(560, 640, k), lerp(1.0, 1.3, k));
  stableIn(g, t, S, { front: (gg, tt) => {
    who(gg, 'mary', 760, 985, 1.22, { sit: 'kneel', look: [0.9, 0.3], smile: 0.7, blink: blinkAt(tt, 1), tilt: 0.1, reachL: [900, 770 - 16 * (1 - lay)], reachR: [930, 742 - 24 * (1 - lay)], bendL: -1 });
    const J = who(gg, 'joseph', 1330, 990, 1.24, { look: [-0.9, 0.6], smile: 0.6, blink: blinkAt(tt, 2), tilt: -0.1, armR: [1.0, 0.2] }); staff(gg, J.R, 300, 1.24);
  } });
  g.restore(); motes(g, t, 22, 6, [500, 300, 1000, 500], '#ffe2a0', 0.4);
}, { in: { type: 'dissolve', dur: 1.2 } });

// ---------- shepherds in the fields ----------
// o: light (0..1 the angel's light), poses for the three shepherds, heads up for the sheep
function fieldScene(g, t, S, o = {}) {
  const tt = on2(t), li = o.light || 0, nf = 0.3 * (1 - li), F = FIELD.fire;
  plateDraw(g, S.back); greatStar(g, FIELD.star[0], FIELD.star[1], 15, t, 1, { beam: 380, beamW: 2.4 });
  const flock = [[330, 880, 0.62, 1, 0, 1], [470, 930, 0.8, 0, 1, 2], [220, 990, 0.9, 1, 1, 3], [1340, 900, 0.66, 1, 0, 4], [1500, 950, 0.82, 0, 1, 5], [1660, 900, 0.6, 1, 1, 6], [1760, 1000, 0.95, 0, 0, 7], [1220, 860, 0.5, 0, 0, 8], [80, 900, 0.6, 0, 0, 9]];
  for (const [x, y, s, lie, flip, sd] of flock) sheep(g, x, y, s, tt, { lie: lie && !o.up, flip, seed: sd, head: (o.up ? -8 : 0) + 3 * Math.sin(tt * 0.9 + sd), wool: mixv('#f1ead8', NIGHTC, 0.22 * (1 - li)), sh: mixv('#c4baa2', NIGHTC, 0.4 * (1 - li)) });
  const A = who(g, 'shepherdOld', 610, 960, 0.9, Object.assign({ sit: 'floor', look: [0.7, 0.3], smile: 0.3, blink: blinkAt(tt, 3), fade: NF(nf * 0.7), armR: [0.9, 0.3] }, o.old));
  staff(g, A.R, 280, 0.9, true);
  fire(g, F[0], F[1], 1.0, t);
  who(g, 'shepherdBoy', 990, 990, 0.66, Object.assign({ sit: 'floor', look: [-0.8, 0.4], smile: 0.5, blink: blinkAt(tt, 5), fade: NF(nf * 0.6), reachL: [950, 900], reachR: [970, 896], bendL: -1 }, o.boy));
  const Bq = who(g, 'shepherd', 1150, 966, 0.92, Object.assign({ look: [0.9, -0.3], smile: 0.2, blink: blinkAt(tt, 4), fade: NF(nf), armR: [1.0, 0.2] }, o.young));
  staff(g, Bq.R, 290, 0.92, true);
  return { li };
}
shot('shepherds', CUE.shepherds, CUE.angel, () => ({ back: P_field() }), (g, local, t, S) => {
  const u = local / span('shepherds'), k = E.io2(u);
  g.save(); cam(g, lerp(1160, 920, k), lerp(520, 590, k), lerp(1.06, 1.16, k)); fieldScene(g, t, S, {}); g.restore(); tint(g, '#0c1440', 0.06);
}, { in: { type: 'dissolve', dur: 1.4 } });

// ---------- an angel appears to them ----------
shot('angel', CUE.angel, CUE.host, () => ({ back: P_field() }), (g, local, t, S) => {
  const u = local / span('angel'), tt = on2(t), l1 = LN('angel', 1), l2 = LN('angel', 2), come = l1.t - 0.9, a = seg(t, come, come + 1.0), fl = Math.sin(Math.PI * seg(t, come - 0.2, come + 1.3));
  const fear = seg(tt, come + 0.1, come + 0.5) * (1 - seg(tt, l1.t + l1.d * 0.8, l1.t + l1.d + 0.5)), calm = seg(tt, l1.t + l1.d * 0.8, l1.t + l1.d + 0.6), pt = seg(tt, l2.t + l2.d * 0.4, l2.t + l2.d * 0.52), k = E.io2(u);
  g.save(); cam(g, lerp(920, 960, k), lerp(590, 470, E.out3(seg(t, come - 0.3, come + 1.6))), lerp(1.16, 1.0, E.out3(seg(t, come - 0.3, come + 1.6))));
  fieldScene(g, t, S, { light: a * 0.9, up: a > 0.3,
    old: a > 0.2 ? { look: [0.3, -1], brow: 0.8 * fear + 0.3, mouth: 0.4 * fear, smile: 0.2 + 0.5 * calm, lean: -0.1 * fear, armL: fear > 0.3 ? [3.6, 4.4] : [1.9, 1.2], armR: [0.9, 0.3] } : {},
    boy: a > 0.2 ? { look: [0, -1], brow: 0.8, mouth: 0.5 * fear, smile: 0.3 + 0.6 * calm, reachL: fear > 0.3 ? [960, 850] : [950, 900], reachR: fear > 0.3 ? [1010, 846] : [970, 896] } : {},
    young: a > 0.2 ? { look: [-0.3, -1], brow: 0.7, mouth: 0.4 * fear, smile: 0.2 + 0.5 * calm, lean: 0.08 * fear, sit: calm > 0.6 ? 'kneel' : undefined, flip: calm > 0.6, armL: fear > 0.3 ? [3.9, 4.6] : [1.74, 1.64], armR: [1.0, 0.2] } : {} });
  if (a > 0.4) angel(g, 850, 530 - 50 * (1 - E.out3(seg(t, come + 0.3, come + 1.8))), 0.92, t, { who: 'gabriel', look: [0, 0.9], blink: blinkAt(tt, 4), smile: 0.6, mouth: Math.max(speak(tt, l1) * (tt > l1.t + l1.d * 0.6 ? 1 : 0), speak(tt, l2)), armL: [2.6, 2.2], armR: pt > 0 ? [lerp(0.6, -0.1, pt), lerp(1.0, -0.2, pt)] : [0.6, 1.0], glow: 1.3 });
  g.save(); g.globalCompositeOperation = 'screen'; glow(g, 850, 290, 1500, '#fff2c8', 0.9 * fl); glow(g, 850, 310, 900, '#ffe9a8', 0.25 * a); g.restore();
  g.restore(); motes(g, t, Math.round(46 * a), 8, [300, 0, 1300, 800], '#fff2c0', 0.7);
});

// ---------- the whole sky fills with angels ----------
const HOST = (() => { const r = RNG(77), A = []; for (let row = 0; row < 4; row++) { const n = [6, 5, 5, 4][row], s = [0.2, 0.27, 0.36, 0.46][row], y = [-250, -90, 100, 330][row]; for (let i = 0; i < n; i++) A.push({ x: 960 + (i - (n - 1) / 2) * [300, 370, 400, 500][row] + (r() - 0.5) * 60, y: y + 90 * Math.abs(i - (n - 1) / 2) / n * (row < 2 ? -1 : 1) + (r() - 0.5) * 40, s: s * (0.92 + 0.16 * r()), who: ['gabriel', 'angel2', 'angel3'][(i + row) % 3], ph: r() * 6, d: r(), row, arms: Math.floor(r() * 3) }); } return A; })();
shot('host', CUE.host, CUE.visit, () => ({ back: P_heaven() }), (g, local, t, S) => {
  const u = local / span('host'), tt = on2(t), l = LN('host'), k = E.io2(seg(t, CUE.host, l.t + l.d * 0.6)), sing = tt > l.t + l.d * 0.42, swell = seg(t, CUE.host + 0.4, l.t + 2);
  g.save(); cam(g, 960, lerp(600, 250, k), lerp(1.12, 1.0, k)); plateDraw(g, S.back);
  g.save(); g.globalCompositeOperation = 'screen'; glow(g, 960, 150, 1300, '#ffe2a0', 0.4 * swell); g.restore();
  for (const A of HOST) { const on = seg(t, CUE.host + 0.5 + A.d * 2.6 + (3 - A.row) * 0.25, CUE.host + 1.3 + A.d * 2.6 + (3 - A.row) * 0.25); if (on <= 0) continue; const sc = A.s * E.out3(on), far = 3 - A.row;
    angel(g, A.x, A.y + 300 * A.s + 40 * (1 - E.out3(on)), sc, t, { who: A.who, ph: A.ph, glow: 0.5 + 0.5 * (1 - on), look: [0, A.arms === 1 ? -0.6 : 0.5], shut: A.arms === 2, blink: blinkAt(tt, A.ph * 9 | 0), smile: 0.7, mouth: sing ? 0.3 + 0.3 * Math.max(0, Math.sin(tt * 2.6 + A.ph)) : 0,
      armL: A.arms === 1 ? [3.7, 4.4] : A.arms === 2 ? [1.2, -0.6] : [2.5, 2.2], armR: A.arms === 1 ? [-0.6, -1.3] : A.arms === 2 ? [1.94, 3.7] : [0.64, 0.94], fade: far ? ['#ffe9b0', 0.12 * far] : undefined }); }
  // the shepherds, small on their hill, looking up
  for (const [w, x, y, s, kn] of [['shepherdOld', 800, 1008, 0.34, 1], ['shepherdBoy', 900, 1004, 0.26, 0], ['shepherd', 990, 1000, 0.36, 0]]) who(g, w, x, y, s, { sit: kn ? 'kneel' : undefined, look: [0, -1], brow: 0.6, smile: 0.7, fade: NF(0.3), armL: [3.6, 4.3], armR: [-0.5, -1.2] });
  for (const [x, y, sd] of [[620, 1020, 1], [700, 1004, 2], [1120, 1004, 3], [1240, 1022, 4], [1330, 1010, 5]]) sheep(g, x, y, 0.3, tt, { seed: sd, flip: sd % 2, head: -8, wool: mixv('#f1ead8', NIGHTC, 0.2), sh: mixv('#c4baa2', NIGHTC, 0.4) });
  g.restore(); motes(g, t, Math.round(60 * swell), 12, [0, 0, 1920, 1000], '#fff2c0', 0.7, 2.8);
}, { in: { type: 'dissolve', dur: 1.2 } });

// ---------- the shepherds find the child ----------
shot('visit', CUE.visit, CUE.magi, () => ({ back: P_stableIn() }), (g, local, t, S) => {
  const u = local / span('visit'), l = LN('visit'), k = E.io2(u), inn = E.out2(seg(on2(t), CUE.visit + 0.2, l.t + l.d * 0.34)), kn = seg(on2(t), l.t + l.d * 0.36, l.t + l.d * 0.44) > 0.5;
  g.save(); cam(g, lerp(900, 1000, k), lerp(580, 600, k), lerp(1.0, 1.1, k));
  stableIn(g, t, S, { mgx: 1090, oxX: 170, front: (gg, tt) => {
    who(gg, 'mary', 1370, 985, 1.16, { sit: 'kneel', flip: true, look: [-0.8, 0.2], smile: 0.7, blink: blinkAt(tt, 1), reachL: [1392, 760], reachR: [1376, 756], bendR: -1 });
    const J = who(gg, 'joseph', 1610, 990, 1.18, { look: [-0.9, 0.3], smile: 0.6, blink: blinkAt(tt, 2), armR: [1.0, 0.2] }); staff(gg, J.R, 290, 1.18);
    const wk = inn < 1 ? walk(tt, 1.6) : { stride: 0, bob: 0 }, dx = -620 * (1 - inn);
    const A = who(gg, 'shepherd', 380 + dx, 995, 1.1, Object.assign({ sit: kn ? 'kneel' : undefined, look: [0.9, 0.3], brow: 0.5, smile: 0.6, blink: blinkAt(tt, 4), armR: [1.0, 0.2] }, kn ? { reachL: [392, 800], bendL: -1 } : wk)); staff(gg, A.R, 330, 1.1, true);
    who(gg, 'shepherdOld', 650 + dx, 990, 1.08, Object.assign({ sit: kn ? 'kneel' : undefined, look: [0.9, 0.4], brow: 0.5, smile: 0.7, blink: blinkAt(tt, 3) }, kn ? { reachL: [690, 782], reachR: [712, 776], bendL: -1 } : wk));
    const bx = 850 + dx; const Bp = who(gg, 'shepherdBoy', bx, 1000, 0.78, Object.assign({ look: [0.9, 0.2], brow: 0.7, smile: 0.8, blink: blinkAt(tt, 5), reachL: [bx - 16, 860], reachR: [bx + 40, 856], bendL: -1 }, wk));
    sheep(gg, bx - 4, 890 + (wk.bob || 0), 0.5, tt, { seed: 7, lie: true, head: -4 });
  } });
  g.restore(); motes(g, t, 22, 6, [500, 300, 1000, 500], '#ffe2a0', 0.4);
}, DIP);
