// ================= chapter 6 (Einstein and Grossmann, Schrödinger); chapter 7 (the verdict) =================
const GR = (u, v, m) => { const d = m * 0.25 / (Math.hypot(u, v) + 0.25); return [1000 + 340 * u + 80 * v, 390 + 165 * v + 150 * d]; };   // a sheet of space, dented by a mass
shot('einstein', CUE.einstein, CUE.quantum, () => ({ back: P_room(71, '#a8a08c', '#6a5c48') }), (g, local, t, S) => {
  const tt = on2(t), D = CUE.quantum - CUE.einstein, L1 = f => at('einstein', 1, f), L2 = f => at('einstein', 2, f), L3 = f => at('einstein', 3, f);
  g.save(); push(g, local, D, [960, 540, 1.0], [1000, 500, 1.1]); plateDraw(g, S.back);
  const ga = seg(t, CUE.einstein + 2.2, L1(0.3)), m = E.io2(seg(t, L1(0.42), L1(0.72)));
  if (ga > 0) { for (let i = 0; i <= 12; i++) { const w = -1 + i / 6, a = [], b = []; for (let k = 0; k <= 40; k++) { const s = -1 + k / 20; a.push(GR(s, w, m)); b.push(GR(w, s, m)); } chalk(g, a, 2.6, ga, CH_B, i, 0.75); chalk(g, b, 2.6, ga, CH_B, i + 20, 0.75); }
    const c = GR(0, 0, m), ma = seg(t, L1(0.38), L1(0.44)); glow(g, c[0], c[1] - 26, 90, '#ffd86a', 0.4 * ma); fillPts(g, ring(c[0], c[1] - 26, 34), css('#f6d878', ma)); inkLoop(g, ring(c[0], c[1] - 26, 34), 2.6, { col: css('#8a6a1c'), a: ma });
    if (t > L3(0.5)) { const an = (t - L3(0.5)) * 1.6, p = GR(0.62 * Math.cos(an), 0.62 * Math.sin(an), m), a = seg(t, L3(0.5), L3(0.6)); fillPts(g, ring(p[0], p[1] - 10, 13), css('#8fd0e8', a)); inkLoop(g, ring(p[0], p[1] - 10, 13), 2, { col: css('#1c2a44'), a }); } }
  chalkText(g, 'matter curves space and time', 1000, 170, 38, seg(t, L1(0.5), L1(0.74)), { align: 'center', col: CH_Y, a: 0.94 * (1 - seg(t, L2(0.4), L2(0.5))) });
  chalkText(g, 'tensor calculus', 1000, 690, 44, seg(t, L2(0.72), L2(0.98)), { align: 'center', col: CH_G });
  const ra = seg(t, L3(0.62), L3(0.8)); if (ra > 0) { tx(g, 'general relativity, 1915', 1000, 176, 46, { a: ra, col: CH_Y, italic: true, weight: 600 }); }
  const gx = lerp(-120, 218, E.out2(seg(tt, L2(0.0) - 0.4, L2(0.25))) ), walking = tt > L2(0) - 0.4 && tt < L2(0.25);
  if (tt > L2(0) - 0.4) person(g, gx, FY, 0.9, { who: 'grossmann', look: [0.8, -0.2], blink: blinkAt(tt, 9), stride: walking ? Math.sin(tt * 9) * 0.7 : 0, bob: walking ? Math.abs(Math.sin(tt * 9)) * -4 : 0, reachR: !walking && t > L2(0.3) ? [330, 570] : null, bendR: -1, smile: 0.6 });
  const lost = t > L1(0.78) && t < L2(0.3);
  const Ei = person(g, 392, FY, 0.92, Object.assign({ who: 'einstein', look: lost ? [0.2, 0.6] : [0.7, -0.2], blink: blinkAt(tt, 4), worry: lost ? 1 : 0, smile: lost ? -0.3 : t > L3(0.5) ? 0.9 : 0.4, tilt: lost ? 0.1 : 0.03 }, lost ? { reachL: [372, 470], bendL: -1 } : { reachR: [500, 540], bendR: -1 }));
  const hu = E.io2(seg(tt, L3(0.05), L3(0.3))), sp = [lerp(1745, 1690, hu), 650], has = t > L2(0.6);
  duo(g, tt, 'grown', { c: Object.assign({ smile: 0.9, look: [-0.9, 0] }, has && hu < 1 ? { reachR: [sp[0] + 22, sp[1]], bendR: 1 } : {}), p: Object.assign({ smile: hu >= 1 ? 1 : 0.4 }, has && hu > 0.7 ? { reachL: [sp[0] - 14, sp[1]], bendL: 1, look: [0.8, 0.3] } : {}) });
  if (has) scroll(g, sp[0], sp[1] - 12, 0.8, 0.25, '#cfe6f0');
  tag(g, t, L1(0.18), 400, Ei.top[1] - 12, 'Albert Einstein', '1879 to 1955', { until: L1(0.9) });
  tag(g, t, L2(0.2), 290, 440, 'Marcel Grossmann', '1878 to 1936', { until: L2(0.62) });
  tag(g, t, L2(0.55), 1000, 210, 'Bernhard Riemann, 1826 to 1866', 'his geometry of curved space: 1854', { until: L3(0.5) });
  g.restore();
}, DIP);

// ---------- Schrödinger: a wave that changes in time ----------
shot('quantum', CUE.quantum, CUE.verdict, () => ({ back: P_room(72, '#8a8298', '#4e4860') }), (g, local, t, S) => {
  const tt = on2(t), D = CUE.verdict - CUE.quantum, L1 = f => at('quantum', 1, f);
  g.save(); push(g, local, D, [960, 540, 1.0], [1000, 500, 1.1]); plateDraw(g, S.back);
  const aa = seg(t, L1(0.22), L1(0.36)); if (aa > 0) { const c = [745, 400], ring_ = [], base = []; for (let i = 0; i <= 120; i++) { const th = TAU * i / 120, r = 150 + 26 * Math.sin(4 * th) * Math.cos(t * 3); ring_.push([c[0] + Math.cos(th) * r, c[1] + Math.sin(th) * r]); base.push([c[0] + Math.cos(th) * 150, c[1] + Math.sin(th) * 150]); }
    chalk(g, base, 2.4, 1, CHALK, 2, 0.3 * aa); chalk(g, ring_, 5, 1, CH_Y, 3, aa); glow(g, c[0], c[1], 60, '#f09a84', 0.5 * aa); fillPts(g, ring(c[0], c[1], 16), css(CH_R, aa)); chalkText(g, 'the atom', c[0], 640, 36, aa, { align: 'center' }); }
  const wa = seg(t, L1(0.62), L1(0.74)); if (wa > 0) { const x0 = 1010, x1 = 1440, Y0 = 560, cv = [[x0, Y0]]; for (let i = 0; i <= 80; i++) { const u = i / 80, p1 = Math.sin(Math.PI * u), p2 = Math.sin(2 * Math.PI * u), d = (p1 * p1 + p2 * p2 + 2 * p1 * p2 * Math.cos(t * 2.4)) / 2; cv.push([lerp(x0, x1, u), Y0 - d * 190]); } cv.push([x1, Y0]);
    fillPts(g, cv, css(CH_B, 0.4 * wa)); chalk(g, cv.slice(1, -1), 5, 1, CH_B, 5, wa); chalk(g, [[x0, 250], [x0, Y0], [x1, Y0], [x1, 250]], 4.5, 1, CHALK, 6, wa); chalkText(g, 'a wave that changes in time', (x0 + x1) / 2, 640, 36, seg(t, L1(0.8), L1(1.0)), { align: 'center', col: CH_B }); }
  chalkText(g, 'Schrödinger\'s equation, 1926', 1000, 170, 40, seg(t, L1(0.4), L1(0.6)), { align: 'center', col: CH_G });
  teacher(g, tt, 'schrodinger', { point: t > L1(0.3) ? [400, 520] : null });
  duo(g, tt, 'grown', { p: { smile: 0.9, armR: t > L1(0.62) ? [0.4, -1.2] : undefined }, c: { smile: 0.9 } });
  tag(g, t, L1(0.14), 310, 470, 'Erwin Schrödinger', '1887 to 1961', { until: L1(0.9) });
  g.restore();
}, DISS);

// ---------- the verdict: the same hill, many years on ----------
shot('verdict', CUE.verdict, B.duration, () => ({ back: P_hill(11, SKY_DUSK) }), (g, local, t, S) => {
  const tt = on2(t), D = B.duration - CUE.verdict, L1 = f => at('verdict', 1, f), xp = 840, xc = 1080;
  g.save(); push(g, local, D, [960, 590, 1.1], [960, 540, 1.0]); plateDraw(g, S.back); glow(g, 1500, 760, 420, '#ffd88a', 0.5);
  const ua = E.io2(seg(tt, L1(0.2), L1(0.38))), ub = E.io2(seg(tt, L1(0.62), L1(0.82)));
  const A = [lerp(xp + 96, xc - 100, ua), 650 - 30 * Math.sin(Math.PI * ua)], Bq = [lerp(xc + 70, xp + 100, ub), lerp(700, 640, ub) - 40 * Math.sin(Math.PI * ub)];
  const pHasB = ub >= 1, cGivesB = ub > 0 && ub < 1;
  const Pp = leadP(g, 'phys', 'old', xp, FY, 1.0, Object.assign({ look: [0.8, 0], smile: 0.9, blink: blinkAt(tt, 1), tilt: 0.03 }, ua < 1 ? { reachR: [A[0] - 22, A[1] + 10], bendR: -1 } : ub > 0.6 ? { reachR: [Bq[0] - 22, Bq[1] + 10], bendR: -1 } : {}));
  if (ub < 0.5) scroll(g, Bq[0], Bq[1], 0.9, 0.3, '#cfe6f0');
  const Pc = leadP(g, 'calc', 'old', xc, FY, 1.0, Object.assign({ flip: true, look: [0.8, 0], smile: 0.9, blink: blinkAt(tt, 2), tilt: 0.03 }, ua > 0.6 && !cGivesB ? { reachR: [A[0] + 22, A[1] + 10], bendR: -1 } : {}, ub < 0.5 ? { reachL: [Bq[0] - 16, Bq[1] + 8], bendL: 1 } : ub < 1 ? { reachR: [Bq[0] + 22, Bq[1] + 10], bendR: -1 } : {}));
  scroll(g, cGivesB || ub >= 1 ? xc - 6 : A[0], cGivesB || ub >= 1 ? 668 : A[1], 0.9, cGivesB || ub >= 1 ? 1.2 : -0.25);
  if (ub >= 0.5) scroll(g, Bq[0], Bq[1], 0.9, 0.3, '#cfe6f0');
  tag(g, t, L1(0.14), xp - 40, Pp.top[1] - 16, 'a new question', null, { col: '#ffb46a', until: L1(0.5) }); tag(g, t, L1(0.58), xc + 40, Pc.top[1] - 16, 'a new tool', null, { col: '#8fe0e6', until: L1(1.0) });
  g.restore(); motes(g, t, 20, 5, [0, 300, 1920, 600], '#fff2d4', 0.3);
}, DIP);
