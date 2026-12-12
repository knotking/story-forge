// ================= the blackboard: the one fact, the light clock, the flown clocks, the speed limit, E = mc²; then the Sun =================
// Every board scene shares one painted board; the chalk is drawn fresh for each.
function boardShot(name, t0, t1, draw, o) {
  shot(name, t0, t1, () => ({ back: boardPlate() }), (g, local, t, S) => {
    const u = local / (t1 - t0); g.save(); cam(g, 960, lerp(548, 540, E.io2(u)), lerp(1.0, 1.03, E.io2(u)));
    plateDraw(g, S.back); draw(g, on2(t), t, local); g.restore();
    motes(g, t, 18, 8, [0, 150, 1920, 600], '#fff6e2', 0.2);
  }, o || { in: { type: 'dissolve', dur: 0.6 } });
}
const GY = FLOOR + 12;                                    // where people stand in front of the board
function chalkEarth(g, x, y, R, prog, seed = 1) {
  chalk(g, circ(x, y, R, 48), 7, prog, CB, seed);
  if (prog > 0.6) { const a = seg(prog, 0.6, 1) * 0.8; for (const [dx, dy, rx, ry, sd] of [[-0.35, -0.3, 0.3, 0.22, 3], [0.3, 0.05, 0.26, 0.36, 4], [-0.25, 0.45, 0.2, 0.16, 5]]) { const b = rough(ring(x + dx * R, y + dy * R, rx * R, ry * R, 14), R * 0.05, sd, 8); g.fillStyle = css(CG, 0.22 * a); path(g, b); g.fill(); chalk(g, b.concat([b[0]]), 4, 1, CG, sd, a); } }
}
function chalkDial(g, x, y, R, ang, prog, col = EI.chalk) {
  chalk(g, circ(x, y, R, 40), 6, prog, col, x | 0); if (prog < 1) return;
  for (let k = 0; k < 12; k++) chalk(g, [pol([x, y], k * TAU / 12, R * 0.8), pol([x, y], k * TAU / 12, R * 0.92)], 3.5, 1, col, k, 0.8);
  chalk(g, [[x, y], pol([x, y], ang - Math.PI / 2, R * 0.72)], 5.5, 1, CY, 3); chalk(g, [[x, y], pol([x, y], -0.6, R * 0.42)], 6, 1, col, 4);
}
function chalkPlane(g, x, y, rot, s, a = 1) {
  const T = p => xf(p, mat(x, y, rot, s));
  chalk(g, T(catmull([[-60, 0], [-40, -11], [30, -12], [62, -2], [30, 10], [-40, 9]], true, 5).concat([[-60, 0]])), 5, 1, EI.chalk, 3, a);
  chalk(g, T([[6, -4], [-22, -48], [-36, -48], [-18, -6]]), 4.5, 1, EI.chalk, 4, a); chalk(g, T([[6, 4], [-22, 48], [-36, 48], [-18, 6]]), 4.5, 1, EI.chalk, 5, a); chalk(g, T([[-44, -6], [-60, -26], [-68, -26], [-58, -2]]), 4, 1, EI.chalk, 6, a);
}

// ---------- 9. The one stubborn fact: light goes at the same speed for everyone. Round the Earth more than seven times a second. ----------
boardShot('fact', CUE.fact, CUE.clock, (g, tt, t) => {
  const L1 = LN('fact', 1), L2 = LN('fact', 2), f = x => L1.t + L1.d * x, ec = [430, 480], R = 160, tl = f(0.5), u = seg(t, tl, tl + 3.4);
  chalkEarth(g, ec[0], ec[1], R, seg(tt, L1.t + 0.2, L1.t + 1.3));
  if (u > 0 && u < 1) { const a0 = -Math.PI / 2 + u * 7.5 * TAU, tr = []; for (let i = 0; i <= 16; i++) tr.push(pol(ec, a0 - 1.5 * (1 - i / 16), R + 48)); chalk(g, tr, 9, 1, CY, 6, 0.9); const p = pol(ec, a0, R + 48); glow(g, p[0], p[1], 46, '#fff6c0', 0.9); }
  if (u >= 1 || u <= 0) chalk(g, circ(ec[0], ec[1], R + 48, 48), 4, u >= 1 ? 1 : 0, CY, 6, 0.55);
  const n = Math.min(7, Math.floor(u * 7.5 + 0.02));
  if (n >= 1) chalkText(g, u >= 1 ? '7½' : String(n), 730, 560, 210, 1, CY);
  chalkText(g, 'times round the Earth', 1010, 470, 46, seg(tt, tl + 0.3, tl + 1.2)); chalkText(g, 'in one second', 1010, 532, 46, seg(tt, tl + 1.2, tl + 2.0));
  const y5 = seg(tt, L2.t + 0.1, L2.t + 0.9);
  chalkText(g, '1905', 730, 300, 120, y5); chalk(g, [[730, 318], [860, 324], [1000, 318]], 6, seg(tt, L2.t + 0.9, L2.t + 1.2), EI.chalk, 9);
  chalkText(g, 'the speed of light is', 1050, 256, 42, seg(tt, L2.t + 1.4, L2.t + 2.3), CY); chalkText(g, 'the same for everyone', 1050, 308, 42, seg(tt, L2.t + 2.3, L2.t + 3.2), CY);
  const pt = seg(tt, tl - 0.4, tl) * (1 - seg(tt, tl + 3.6, tl + 4.0)), nod = Math.sin(Math.PI * seg(tt, L2.t + 2.4, L2.t + 2.9)) * 0.07;
  dreamy(g, 1770, GY + 4, 1.0, 1, tt, Object.assign({ look: [-0.9, -0.2], smile: 0.8, tilt: -0.04 + nod }, HANDS_BEHIND));
  person(g, 1590, GY, 1.1, { who: 'mira', armL: pt > 0.3 ? [Math.PI + 0.45, Math.PI + 0.3] : [1.74, 1.64], look: [-1, -0.2 - 0.3 * pt], brow: 0.6 * pt, mouth: 0.4 * seg(t, tl + 0.6, tl + 0.9) * (1 - seg(t, tl + 3.2, tl + 3.6)), smile: 0.6, tilt: -0.05, blink: blinkAt(tt, 3) });
});

// ---------- 10. The light clock. Left: what Mira sees, straight up and down. Right: what the farmer sees, a long zigzag. ----------
const LC = { x: 560, y0: 300, y1: 630, hw: 110, To: 0.6, rx: 900, dx: 250, TR: 0.75 };      // dx / diagonal = 0.6, so the moving clock runs 1.25 times slow
function mirrorBar(g, x, y, hw, up, prog, a = 1, seed = 1) { chalk(g, [[x - hw, y], [x + hw, y]], 8, prog, EI.chalk, seed, 0.95 * a); if (prog >= 1) for (let k = 0; k < 7; k++) { const px = x - hw + (k + 0.5) * hw * 2 / 7; chalk(g, [[px, y + up * 5], [px + 12, y + up * 20]], 3, 1, CB, seed + k, 0.7 * a); } }
const tri = v => { const m = ((v % 2) + 2) % 2; return m < 1 ? m : 2 - m; };
boardShot('clock', CUE.clock, CUE.planes, (g, tt, t) => {
  const L1 = LN('clock', 1), L2 = LN('clock', 2), L3 = LN('clock', 3), L4 = LN('clock', 4), d0 = L1.t + L1.d * 0.62, tS = L1.t + L1.d * 0.86, tR = L3.t + 0.3, T4 = L4.t + 0.2;
  // left: the clock as Mira sees it on the train
  mirrorBar(g, LC.x, LC.y0, LC.hw, -1, seg(tt, d0, d0 + 0.5), 1, 11); mirrorBar(g, LC.x, LC.y1, LC.hw, 1, seg(tt, d0 + 0.5, d0 + 1.0), 1, 21);
  const tauL = t >= T4 ? t - T4 : t - tS;
  if (tauL >= 0) { const v = tauL / LC.To, py = lerp(LC.y1, LC.y0, tri(v)), fl = (v % 1) < 0.2 && v > 0.9 ? 1 - (v % 1) / 0.2 : 0;
    chalk(g, [[LC.x, LC.y1], [LC.x, LC.y0]], 4, 1, CY, 5, 0.3); glow(g, LC.x, py, 44, '#fff6c0', 0.95); fillPts(g, ring(LC.x, py, 9), css('#fffdf0'));
    if (fl > 0) sparks(g, LC.x, Math.floor(v) % 2 ? LC.y0 : LC.y1, 46, tt, 6, css(CY), 3, fl); }
  chalkText(g, 'What Mira sees', LC.x, 722, 46, seg(tt, L2.t, L2.t + 0.9), EI.chalk, 0.92, 'center');
  // right: the same clock as the farmer sees it go by
  const tauR = t >= T4 ? t - T4 : t - tR, rc = LC.rx + 1.5 * LC.dx;
  if (t >= tR - 0.6) {
    chalkText(g, 'What the farmer sees', rc, 722, 46, seg(tt, tR - 0.5, tR + 0.5), EI.chalk, 0.92, 'center');
    for (let i = 0; i < 4; i++) { const a = 0.3 * seg(tt, tR - 0.4 + i * 0.1, tR + i * 0.1); mirrorBar(g, LC.rx + i * LC.dx, LC.y0, 56, -1, 1, a, 31 + i); mirrorBar(g, LC.rx + i * LC.dx, LC.y1, 56, 1, 1, a, 41 + i); }
  }
  if (tauR >= 0 && t >= tR) { const v = tauR / LC.TR, lap = v % 3, xm = LC.rx + lap * LC.dx, py = lerp(LC.y1, LC.y0, tri(lap)), pts = [[LC.rx, LC.y1]];
    for (let k = 1; k <= Math.floor(lap); k++) pts.push([LC.rx + k * LC.dx, k % 2 ? LC.y0 : LC.y1]); pts.push([xm, py]);
    chalk(g, densify(pts, false, 10), 5.5, 1, CY, 7, 0.9);
    mirrorBar(g, xm, LC.y0, 56, -1, 1, 1, 51); mirrorBar(g, xm, LC.y1, 56, 1, 1, 1, 61); arrow(g, [xm - 40, LC.y0 - 46], [xm + 46, LC.y0 - 46], 6, css(CB), 0.9);
    glow(g, xm, py, 44, '#fff6c0', 0.95); fillPts(g, ring(xm, py, 9), css('#fffdf0'));
    const fl = (v % 1) < 0.2 && v > 0.9 ? 1 - (v % 1) / 0.2 : 0; if (fl > 0) sparks(g, xm, Math.floor(lap) % 2 ? LC.y0 : LC.y1, 46, tt, 6, css(CY), 4, fl); }
  // the last line: both start together, and the ticks are counted
  if (t >= T4) { const nL = Math.floor((t - T4) / LC.To), nR = Math.floor((t - T4) / LC.TR), a = seg(t, T4, T4 + 0.4);
    chalkText(g, 'ticks: ' + nL, LC.x, 232, 54, 1, EI.chalk, 0.92 * a, 'center'); chalkText(g, 'ticks: ' + nR, rc, 232, 54, 1, CY, 0.92 * a, 'center'); }
  chalkText(g, 'a longer path, at the same speed', rc, 782, 36, seg(tt, L3.t + L3.d * 0.62, L3.t + L3.d * 0.85), CB, 0.9, 'center');
  // Mira draws it; Einstein watches from the other end
  const drawing = seg(tt, d0 - 0.4, d0) * (1 - seg(tt, d0 + 1.1, d0 + 1.5)), got = E.out3(seg(tt, L4.t + L4.d * 0.2, L4.t + L4.d * 0.28)), up = hop(tt, L4.t + L4.d * 0.2, 36, 0.5);
  const hx_ = lerp(LC.x - LC.hw, LC.x - 40, seg(tt, d0, d0 + 0.5) - seg(tt, d0 + 0.5, d0 + 0.52) + seg(tt, d0 + 0.52, d0 + 1.0)), hy_ = tt < d0 + 0.5 ? LC.y0 + 30 : LC.y1 - 20;
  person(g, 300, GY + up, 1.1, Object.assign({ who: 'mira', look: [1, lerp(-0.4, -0.8, got)], tilt: 0.05, brow: 0.4 + 0.6 * got, smile: 0.5 + 0.5 * got, mouth: 0.4 * got * (1 - seg(tt, L4.t + L4.d * 0.9, L4.t + L4.d)), blink: blinkAt(tt, 3), sway: up / 30, float: -up / 80 },
    drawing > 0.3 ? { reachR: [Math.min(hx_, 430), Math.max(hy_, 420)], armL: [1.74, 1.64] } : got > 0.2 ? { armL: [Math.PI + 0.45, Math.PI + 1.0], armR: [-0.45, -1.0] } : { armR: [0.3, -0.9], armL: [1.74, 1.64] }));
  dreamy(g, 1790, GY + 4, 1.0, 1, tt, Object.assign({ look: [-0.9, -0.3], smile: 0.6 + 0.4 * got, brow: 0.5 * got, tilt: -0.04 }, HANDS_BEHIND));
});

// ---------- 11. Is that real? 1971: atomic clocks flown round the world on airliners. And satellites allow for it daily. ----------
boardShot('planes', CUE.planes, CUE.limit, (g, tt, t) => {
  const L1 = LN('planes', 1), Lb = LN('planes', 2), L2 = LN('planes', 3), f = x => x < 0.5 ? L1.t + L1.d * x / 0.5 : Lb.t + Lb.d * (x - 0.5) / 0.5, ec = [500, 470], R = 165;
  chalkEarth(g, ec[0], ec[1], R, seg(tt, L1.t + 0.1, L1.t + 1.1), 2);
  chalkText(g, '1971', 1010, 226, 96, seg(tt, f(0.07), f(0.16)));
  const u = E.io2(seg(t, f(0.26), f(0.56))), pa = -Math.PI / 2 + u * TAU, landed = seg(tt, f(0.58), f(0.62));
  if (u > 0 && u < 1) { const tr = []; for (let i = 0; i <= 30; i++) { const a = -Math.PI / 2 + u * TAU * i / 30; tr.push(pol(ec, a, R + 62)); } chalk(g, tr, 3, 1, EI.chalk, 8, 0.45); }
  if (tt >= f(0.2)) { const p = pol(ec, pa, R + 62 - 50 * landed); chalkPlane(g, p[0], p[1], pa + Math.PI / 2, 0.9, 1 - 0.0 * landed); }
  chalk(g, [[ec[0] - 16, ec[1] - R], [ec[0] - 16, ec[1] - R - 22], [ec[0], ec[1] - R - 36], [ec[0] + 16, ec[1] - R - 22], [ec[0] + 16, ec[1] - R]], 4, seg(tt, f(0.1), f(0.18)), CR, 12);      // home
  const dp = seg(tt, f(0.12), f(0.22)), hand = tt * 1.1;
  chalkDial(g, 1000, 360, 84, hand - 0.5 * landed, dp); chalkDial(g, 1000, 590, 84, hand, seg(tt, f(0.18), f(0.28)));
  chalkText(g, 'flew round the world', 1110, 372, 40, seg(tt, f(0.26), f(0.38))); chalkText(g, 'stayed at home', 1110, 602, 40, seg(tt, f(0.38), f(0.46)));
  chalkText(g, 'they disagree, by', 1110, 462, 40, seg(tt, f(0.62), f(0.72)), CY); chalkText(g, 'billionths of a second', 1110, 510, 40, seg(tt, f(0.72), f(0.84)), CY);
  // the satellites
  const s2 = tt - L2.t;
  if (s2 > 0) { const sa = -2.75 + 1.5 * seg(t, L2.t, CUE.limit), sp = pol(ec, sa, R + 150), T = p => xf(p, mat(sp[0], sp[1], sa + Math.PI / 2)), st = seg(s2, 0.1, 0.5);
    chalk(g, T(rectP(-20, -14, 20, 14).concat([[-20, -14]])), 5, st, EI.chalk, 80); for (const k of [-1, 1]) chalk(g, T([[k * 20, 0], [k * 34, 0], [k * 34, -12], [k * 76, -12], [k * 76, 12], [k * 34, 12], [k * 34, 0]]), 4.5, st, CB, 81 + k);
    for (let i = 0; i < 3; i++) { const q = ((s2 * 0.8 + i / 3) % 1); chalk(g, [pol(sp, sa + Math.PI, 40 + q * 90), pol(sp, sa + Math.PI, 62 + q * 90)], 5, 1, CY, 85 + i, st * (1 - q)); }
    chalkText(g, 'satellite clocks: about 38 millionths of a second a day', 180, 772, 38, seg(s2, 0.6, 2.4), CB); }
  const sur = seg(tt, f(0.6), f(0.66));
  person(g, 1650, GY, 1.1, { who: 'mira', look: [-1, -0.3], brow: 0.3 + 0.7 * sur, mouth: 0.4 * sur * (1 - seg(tt, f(0.8), f(0.86))), smile: 0.5, tilt: -0.05, armR: [1.4, 1.5], armL: sur > 0.5 ? [Math.PI + 0.5, Math.PI + 0.2] : [1.74, 1.64], blink: blinkAt(tt, 3) });
  dreamy(g, 1810, GY + 4, 1.0, 1, tt, Object.assign({ look: [-0.9, -0.2], smile: 0.8, tilt: -0.04 + 0.06 * Math.sin(Math.PI * seg(tt, f(0.86), f(0.94))) }, HANDS_BEHIND));
});

// ---------- 12. Could she ever catch her sunbeam? The gauge: closer and closer, never there. ----------
boardShot('limit', CUE.limit, CUE.emc, (g, tt, t) => {
  const L = LN('limit'), f = x => L.t + L.d * x, x0 = 380, x1 = 1440, gy = 590, go = f(0.2), tau = Math.max(0, t - go);
  chalk(g, [[x0, gy], [x1, gy]], 6, seg(tt, L.t, L.t + 0.8), EI.chalk, 3); for (let k = 0; k <= 10; k++) chalk(g, [[lerp(x0, x1, k / 10), gy - 12], [lerp(x0, x1, k / 10), gy + 12]], 4, seg(tt, L.t + 0.3 + k * 0.05, L.t + 0.5 + k * 0.05), EI.chalk, 10 + k, 0.8);
  chalk(g, [[x1, 300], [x1, gy + 40]], 9, seg(tt, L.t + 0.6, L.t + 1.1), CY, 5); chalkText(g, 'the speed of light', x1 - 380, 280, 46, seg(tt, L.t + 0.9, L.t + 1.7), CY);
  chalkText(g, 'standing still', x0 - 40, gy + 70, 34, seg(tt, L.t + 0.6, L.t + 1.2));
  const rx = x0 + (x1 - x0) * 0.975 * (1 - Math.exp(-tau / 1.9)), ry = gy - 62, push = Math.min(1, tau / 5);
  if (tt >= L.t + 0.5) { const T = p => xf(p, mat(rx, ry + 3 * n1(tt * 8, 2) * push, 0, 1));
    chalk(g, T(catmull([[-70, 0], [-50, -24], [20, -26], [70, 0], [20, 26], [-50, 24]], true, 5).concat([[-70, 0]])), 6, 1, EI.chalk, 20); chalk(g, T(circ(8, 0, 13, 16)), 4, 1, CB, 21);
    chalk(g, T([[-50, -24], [-84, -46], [-66, -10]]), 5, 1, CR, 22); chalk(g, T([[-50, 24], [-84, 46], [-66, 10]]), 5, 1, CR, 23);
    if (tau > 0) sparks(g, rx - 96 - 30 * push, ry, 26 + 46 * push, tt, 5 + Math.round(6 * push), css('#f6b070'), 7, 0.9); }
  for (let k = 0; k < 6; k++) { const q = (t - go - k * 1.5) / 0.55; if (q > 0 && q < 1.25) { const bx = lerp(x0, x1 + 260, q), pts = []; for (let i = 0; i <= 14; i++) pts.push([bx - 90 + i * 9, gy - 170 + 12 * Math.sin(i * 0.9)]); chalk(g, pts, 7, 1, CY, 30 + k, 0.95); glow(g, bx + 40, gy - 170, 40, '#fff6c0', 0.8); } }
  chalkText(g, 'closer and closer… but never there', x0, gy + 150, 46, seg(tt, f(0.66), f(0.9)), CB);
  const no = seg(tt, f(0.1), f(0.16)), shr = seg(tt, f(0.7), f(0.78));
  person(g, 1650, GY, 1.1, { who: 'mira', look: [-1, -0.2], brow: lerp(0.5, -0.2, shr), worry: 0.6 * shr, smile: lerp(0.5, 0.1, shr), shrug: shr, tilt: -0.05 - 0.05 * shr, armL: shr > 0.5 ? [2.5, 3.6] : [1.74, 1.64], armR: shr > 0.5 ? [0.64, -0.5] : [1.4, 1.5], blink: blinkAt(tt, 3) });
  dreamy(g, 180, GY + 4, 1.0, 1, tt, Object.assign({ look: [0.9, -0.2], smile: 0.7, tilt: 0.04 + 0.07 * Math.sin(Math.PI * seg(tt, f(0.1), f(0.2)) * 2) * no }, HANDS_BEHIND));
});

// ---------- 13. One more secret: E = mc², written large. A tiny bit of stuff holds a huge amount of energy. ----------
boardShot('emc', CUE.emc, CUE.sun, (g, tt, t) => {
  const L = LN('emc'), f = x => L.t + L.d * x, w0 = f(0.28), w1 = f(0.58), wr = seg(tt, w0, w1), wd = chalkText(g, 'E = mc²', 250, 500, 236, wr) || 0;
  chalk(g, [[250, 548], [600, 560], [250 + Math.max(wd, 700), 548]], 7, seg(tt, w1 + 0.1, w1 + 0.5), EI.chalk, 3);
  const p1 = seg(tt, f(0.66), f(0.74)), p2 = seg(tt, f(0.8), f(0.9));
  if (p1 > 0) { g.fillStyle = css(EI.chalk, 0.9 * p1); g.beginPath(); g.arc(300, 690, 11, 0, TAU); g.fill(); }
  chalkText(g, 'a tiny bit of stuff', 334, 704, 42, p1); arrow(g, [720, 690], [800, 690], 7, css(EI.chalk), p2, p2);
  if (p2 > 0) { for (let k = 0; k < 14; k++) { const a = k * TAU / 14 + 0.1; chalk(g, [pol([900, 688], a, 26), pol([900, 688], a, 62 + 16 * (k % 2))], 6, p2, CY, 40 + k); } glow(g, 900, 688, 80, '#fff1b0', 0.5 * p2); sparks(g, 900, 688, 100, tt, 6, css(CY), 9, 0.8 * p2); }
  chalkText(g, 'a LOT of energy', 990, 704, 42, seg(tt, f(0.88), f(0.98)), CY);
  const hxw = 250 + wd * wr, turn = seg(tt, w1 + 0.4, w1 + 0.7), ex = 1400;
  const hr = turn > 0 ? { armR: [0.2, -0.3], armL: [1.8, 1.6], look: [0.8, 0], smile: 1, brow: 0.5 } : wr > 0 ? { reachL: [Math.min(hxw + 30, 1240), 430 + 24 * Math.sin(tt * 9)], armR: [1.4, 1.5], look: [-0.9, -0.2], smile: 0.5 } : Object.assign({ look: [-0.6, 0], smile: 0.6 }, HANDS_BEHIND);
  dreamy(g, ex, GY + 4, 1.0, 1, tt, Object.assign({ tilt: turn * 0.06 }, hr));
  const wow = seg(tt, f(0.9), f(0.96));
  person(g, 1680, GY + hop(tt, f(0.9), 16), 1.1, { who: 'mira', look: [-1, -0.2], brow: 0.4 + 0.6 * wow, mouth: 0.5 * wow, smile: 0.6, tilt: -0.05, blink: blinkAt(tt, 3) });
});

// ---------- 14. The Sun. That is how it shines: about four million tonnes of itself into light, every second. ----------
const GOLDPAL = { sky: [[0, '#5f86b8'], [450, '#93aac8'], [850, '#e9c49a'], [1150, '#f6b478'], [1320, '#f3a468'], [1400, '#f0b880']], cloud: ['#b08a9a', '#ffe0a8'], far: '#b08a86', hill: ['#b9b060', '#8a9a4c', '#5f7a3c'], grass: ['#8a9a4c', '#a9a858', '#5f7a3c'],
  tree: ['#2c3a1c', '#4a5a2a', '#6f7a38', '#a9a858'], bark: ['#5a3a2a', '#2e1e18', '#a07a5a'], treeX: 1840 };
shot('sun', CUE.sun, CUE.trampoline, () => ({ back: hillPlate(505, GOLDPAL), rays: rayFan(620, 26, 12, '#fff0c0') }), (g, local, t, S) => {
  const tt = on2(t), L = LN('sun'), f = x => L.t + L.d * x, D = CUE.trampoline - CUE.sun, sx = 1290, sy = 330, R = 132;
  g.save(); cam(g, lerp(940, 990, E.io2(local / D)), 500, lerp(1.0, 1.04, E.io2(local / D)));
  plateDraw(g, S.back);
  g.save(); g.globalCompositeOperation = 'screen'; g.translate(sx, sy); g.rotate(t * 0.05); g.globalAlpha = 0.75; g.drawImage(S.rays, -620, -620); g.restore();
  glow(g, sx, sy, 420, '#fff0b0', 0.8);
  cels(g, ring(sx, sy, R, R, 48), { base: '#ffe27a', sh: '#f6b84a', sw: 16, rim: '#fff8d6', rw: 8, L: LIGHT, line: '#c9782c', lw: 3, seed: 3 });
  const st = f(0.42);                                        // little grains leave the Sun and turn into light
  for (let k = 0; k < 10; k++) { const q = ((t - st) * 0.45 + k / 10) % 1; if (t < st || q < 0) continue; const a = k * TAU / 10 + 0.4, p = pol([sx, sy], a, R + 10 + q * 300); if (q < 0.3) { g.fillStyle = css('#8a4a1c', 0.9 * (1 - q / 0.3)); g.beginPath(); g.arc(p[0], p[1], 6, 0, TAU); g.fill(); } else ink(g, [pol([sx, sy], a, R + 10 + q * 300 - 60), p], 9, { col: css('#fffbe0'), a: 0.9 * (1 - q), t0: 0.6, t1: 0.1 }); }
  const mx = 600, my = hillY(mx) + 10, got = E.out3(seg(tt, f(0.2), f(0.3))), up = hop(tt, f(0.2), 30, 0.5);
  dreamy(g, 370, hillY(370) + 12, 0.92, 1, tt, Object.assign({ look: [0.9, -0.5], smile: 0.9, tilt: 0.05 }, HANDS_BEHIND));
  person(g, mx, my + up, 1.0, Object.assign({ who: 'mira', look: [0.9, -0.8], brow: 0.4 + 0.6 * got, smile: 0.6 + 0.4 * got, mouth: 0.4 * got * (1 - seg(tt, f(0.4), f(0.46))), tilt: 0.08, blink: blinkAt(tt, 3), sway: up / 30, float: -up / 80 }, got > 0.2 ? { armR: [-0.55, -0.6], armL: [1.9, 1.5] } : {}));
  g.restore();
  tagText(g, 'About 4 million tonnes of the Sun become light, every second', 960, 150, 38, fadeIO(tt, f(0.5), CUE.trampoline - 0.3));
}, { in: { type: 'dissolve', dur: 0.7 } });
