// ================= scenes 7 to 12 =================
// ---------- 7. One long page. The first shapes walk off; new ones walk on; the years run by. ----------
shot('changing', CUE.changing, CUE.hard, () => ({ back: wallPlate(71, '#7a5a8a') }), (g, local, t, S) => {
  const tt = on2(t), D = CUE.hard - CUE.changing, u = local / D, k = E.io2(seg(tt, CUE.changing + 1.6, CUE.changing + 6)), k2 = E.io2(seg(tt, CUE.changing + 6.5, CUE.hard - 1));
  g.save(); cam(g, 960, 540, lerp(1.0, 1.05, u)); plateDraw(g, S.back);
  fillPts(g, rectP(126, 268, 1806, 868), css('#000000', 0.2)); fillPts(g, rectP(120, 260, 1800, 860), css('#f6efd8')); inkLoop(g, rectP(120, 260, 1800, 860), 3, { col: P.ink, seed: 3 });
  g.save(); g.beginPath(); g.rect(120, 260, 1680, 600); g.clip();
  [['armor', 520], ['thunder', 800], ['giant', 1100], ['tiny', 1330], ['wings', 1520]].forEach(([kd, x], i) => silo(g, x + 1500 * k * (1 + i * 0.1), 800, 1.7, kd, i === 2 ? '#2f5a34' : '#22202a'));
  [['man', 560], ['archer', 860], ['runner', 1180], ['caster', 1480]].forEach(([kd, x], i) => silo(g, x - 1700 * (1 - k) * (1 + i * 0.1) - 1800 * k2, 800, 1.7, kd, ['#22202a', '#5a2a6a', '#2f4a7a', '#8a2a3a'][i]));
  ['man', 'wings', 'giant', 'caster', 'archer', 'man', 'runner'].forEach((kd, i) => silo(g, 300 + i * 230 + 1900 * (1 - k2), 800, 1.5 + 0.2 * (i % 2), kd, COVERS[(i * 3 + 1) % COVERS.length]));
  g.restore(); g.restore();
  const yr = Math.round(lerp(1965, 1995, seg(t, CUE.changing + 1.6, CUE.hard - 1))), a = seg(t, CUE.changing + 1.2, CUE.changing + 1.7) * (1 - seg(t, CUE.hard - 0.9, CUE.hard - 0.4)); caption(g, String(yr), { x: 1790, y: 150, align: 'right', size: 88, weight: 600, a });
}, { in: { type: 'dissolve', dur: 0.8 } });

// ---------- 8. The office, dim. A line on the wall falls off the chart; someone carries a box to the door. ----------
shot('hard', CUE.hard, CUE.cinema, () => ({ back: officePlate(21) }), (g, local, t, S) => {
  const tt = on2(t), D = CUE.cinema - CUE.hard, u = local / D, L = LINE('hard-say1'), p = seg(tt, CUE.hard + 1, L.t + L.d * 0.6), a = seg(tt, L.t + L.d * 0.5, CUE.cinema - 0.5), w = a < 1 ? walk(tt, 1.8) : { stride: 0, bob: 0 };
  g.save(); cam(g, lerp(1000, 900, E.io2(u)), 540, lerp(1.08, 1.0, E.io2(u))); plateDraw(g, S.back);
  g.fillStyle = css('#1a2230', 0.45); g.fillRect(-200, -200, 2400, 1500);
  fillPts(g, rectP(1452, 410, 1828, 730), css('#f6efd8')); fillPts(g, rectP(1240, 300, 1260, 320), css('#00000000'));
  slab(g, 1180, 250, 1380, 400, '#f6efd8', '#cfc6b0', { sw: 3, lw: 2, seed: 9 }); sketch(g, [[1196, 330], [1230, 290], [1262, 300], [1290, 276], [1316, 330], [1340, 370], [1366, 388]], 5, p, '#c8372c');
  for (const [x, y] of [[560, 840], [640, 840], [600, 780]]) slab(g, x, y, x + 76, y + 60, '#b08a5a', '#7a5a34', { sw: 5, lw: 2, seed: x + y });
  const x = lerp(900, 2100, a), h = person(g, x, 1030, 1.05, Object.assign({ who: 'young', armR: [0.7, -0.2], armL: [2.4, 3.4], look: [0.8, 0.6], smile: -0.5, worry: 0.8, blink: blinkAt(tt, 3) }, w)); slab(g, x - 20, 1030 - 330, x + 70, 1030 - 262, '#b08a5a', '#7a5a34', { sw: 5, lw: 2, seed: 77 });
  g.restore();
}, { in: { type: 'dissolve', dur: 1.0 } });

// ---------- 9. A cinema. The credits roll up the screen; then the screen goes dark and five shapes glow on it. ----------
shot('cinema', CUE.cinema, CUE.premiere, () => ({ back: cinemaPlate(91) }), (g, local, t, S) => {
  const tt = on2(t), D = CUE.premiere - CUE.cinema, u = local / D, L = LINE('cinema-say1'), hint = seg(t, L.t + L.d * 0.72, L.t + L.d * 0.9), cr = 1 - seg(t, L.t + L.d * 0.62, L.t + L.d * 0.72);
  g.save(); cam(g, 960, lerp(500, 540, E.io2(u)), lerp(1.1, 1.0, E.io2(u))); plateDraw(g, S.back);
  fillPts(g, rectP(340, 120, 1580, 720), css(mixv('#101018', '#2a3a5a', 0.5 * cr + 0.3 * hint))); glow(g, 960, 420, 900, '#8fb0e0', 0.25 * cr + 0.3 * hint);
  g.save(); g.beginPath(); g.rect(340, 120, 1240, 600); g.clip();
  for (let i = 0; i < 26; i++) { const y = 760 + i * 46 - (t - CUE.cinema) * 90, w = 120 + 260 * hash(i, 3); if (y > 100 && y < 740) fillPts(g, rectP(960 - w / 2, y, 960 + w / 2, y + 12), css('#e6e6ec', 0.7 * cr)); }
  if (hint > 0) FIVE.forEach((kd, i) => { glow(g, 620 + i * 170, 480, 150, '#ffe9a8', 0.5 * hint); silo(g, 620 + i * 170, 640, 1.5, kd, '#0a0a10', hint); });
  g.restore(); audience(g, tt, hint, 1); g.restore();
}, { in: { type: 'dissolve', dur: 0.8 } });

// ---------- 10. Opening night. A lit marquee, a queue along the pavement, and the takings counting up. ----------
shot('premiere', CUE.premiere, CUE.endgame, () => { const r = RNG(101); return { back: makePlate(-80, -60, 2240, 1200, 1.2, g => { g.save(); g.translate(-80, -60); paintSky(g, 2240, 900, [[0, '#141a3a'], [500, '#2c2f5f'], [860, '#5a4a78']], r, { n: 1500, var: 6 }); g.restore();
  for (let i = 0; i < 12; i++) { const x = -80 + i * 190, h = 300 + r() * 320; paintRegion(g, [[x, 880], [x, 880 - h], [x + 170, 880 - h], [x + 170, 880]], '#2a2c4a', r, { size: 14, dens: 2, a: 0.3, cols: ['#2a2c4a', '#34365a', '#22243e'] }); for (let k = 0; k < 14; k++) if (r() < 0.5) fillPts(g, rectP(x + 20 + (k % 4) * 36, 880 - h + 30 + Math.floor(k / 4) * 70, x + 40 + (k % 4) * 36, 880 - h + 60 + Math.floor(k / 4) * 70), css('#ffd98a', 0.7)); }
  slab(g, 520, 260, 1400, 900, '#7a2030', '#4f1220', { sw: 14, seed: 3 }); slab(g, 460, 300, 1460, 520, '#f6efd8', '#cfc6b0', { sw: 8, lw: 4, seed: 4 }); fillPts(g, rectP(760, 640, 1160, 900), css('#1a1420')); for (const x of [600, 1210]) comic(g, x, 620, 110, 170, x);
  paintRegion(g, [[-80, 900], [2160, 900], [2160, 1140], [-80, 1140]], '#3a3a44', r, { size: 18, dens: 2, stretch: 6, a: 0.3, cols: ['#3a3a44', '#44444e', '#30303a'] }); paperOver(g, 2240, 1200, 0.3); }) }; }, (g, local, t, S) => {
  const tt = on2(t), D = CUE.endgame - CUE.premiere, u = local / D, L = LINE('premiere-say1');
  g.save(); cam(g, lerp(900, 1000, E.io2(u)), lerp(520, 580, E.io2(u)), lerp(1.0, 1.1, E.io2(u))); plateDraw(g, S.back);
  glow(g, 960, 410, 900, '#ffd98a', 0.35 + 0.05 * Math.sin(t * 6));
  g.fillStyle = css('#a8281e'); g.textAlign = 'center'; g.font = '700 92px Georgia, "Times New Roman", serif'; g.fillText('THE AVENGERS', 960, 420); g.fillStyle = css('#3a3632'); g.font = '600 40px Georgia, "Times New Roman", serif'; g.fillText('OPENING TONIGHT', 960, 484);
  for (let i = 0; i < 26; i++) { const on = (Math.floor(tt * 4) + i) % 3 === 0, px = 480 + i * 38.4; for (const y of [312, 508]) { if (on) glow(g, px, y, 26, '#fff2b0', 0.8); fillPts(g, ring(px, y, 7, 7, 8), css(on ? '#fff6c8' : '#b89a4a')); } }
  [['young', 0.9], ['singer', 0.86], ['child', 0.6], ['jack', 0.9], ['wilbur', 0.88], ['coder', 0.84], ['child', 0.56], ['worker', 0.9]].forEach(([who, sc], i) => { const a = seg(tt, CUE.premiere + i * 0.3, CUE.premiere + 4 + i * 0.5), x = lerp(-150 - i * 120, 700 - i * 175 + 1100 * 0, a) + (i < 4 ? 0 : 0), w = a < 1 ? walk(tt + i * 0.3) : { stride: 0, bob: -5 * Math.abs(Math.sin(tt * 2 + i)) };
    person(g, 1680 - i * 185 - 1900 * (1 - a), 1030 + (i % 2) * 16, sc, Object.assign({ who, flip: true, look: [0.8, -0.4], smile: 0.8, brow: 0.4, blink: blinkAt(tt, i + 1) }, w)); });
  g.restore();
  const n = 1.5 * E.io2(seg(t, L.t + L.d * 0.5, L.t + L.d)), a = seg(t, L.t + L.d * 0.45, L.t + L.d * 0.55) * (1 - seg(t, CUE.endgame - 0.9, CUE.endgame - 0.4)); caption(g, `$${n.toFixed(2)} billion`, { x: 1790, y: 150, align: 'right', size: 80, weight: 600, a }); caption(g, 'at cinemas around the world', { x: 1790, y: 194, align: 'right', size: 32, italic: true, a: a * 0.92 });
}, { in: { type: 'dissolve', dur: 0.8 } });

// ---------- 11. 2019. A full house on its feet in front of a bright screen. ----------
shot('endgame', CUE.endgame, CUE.end, () => ({ back: cinemaPlate(91) }), (g, local, t, S) => {
  const tt = on2(t), D = CUE.end - CUE.endgame, u = local / D, ch = seg(tt, CUE.endgame + 1.5, CUE.endgame + 3);
  g.save(); cam(g, 960, lerp(540, 500, E.io2(u)), lerp(1.0, 1.1, E.io2(u))); plateDraw(g, S.back);
  fillPts(g, rectP(340, 120, 1580, 720), css('#f6e6c0')); glow(g, 960, 420, 1100, '#ffe9a8', 0.6 + 0.1 * Math.sin(t * 5));
  g.save(); g.beginPath(); g.rect(340, 120, 1240, 600); g.clip(); g.globalCompositeOperation = 'multiply'; for (let i = 0; i < 20; i++) { const an = i * TAU / 20 + t * 0.1; fillPts(g, [[960, 420], pol([960, 420], an - 0.06, 900), pol([960, 420], an + 0.06, 900)], css('#f0c070', 0.5)); } g.restore();
  ['man', 'archer', 'armor', 'thunder', 'giant', 'wings', 'caster', 'runner', 'man'].forEach((kd, i) => silo(g, 470 + i * 122, 700, 1.25 + 0.25 * (i % 2), kd, '#3a2a1e'));
  audience(g, tt, ch, 2); g.restore();
  const a = seg(t, CUE.endgame + 3, CUE.endgame + 3.6) * (1 - seg(t, CUE.end - 0.9, CUE.end - 0.4)); caption(g, '$2.8 billion', { x: 1790, y: 150, align: 'right', size: 80, weight: 600, a }); caption(g, 'the record, for a while', { x: 1790, y: 194, align: 'right', size: 32, italic: true, a: a * 0.92 });
}, { in: { type: 'dissolve', dur: 0.8 } });

// ---------- 12. The office once more, in warm evening light: the two men, the clock and the drawing board. ----------
shot('end', CUE.end, DUR, () => ({ back: officePlate(21) }), (g, local, t, S) => {
  const tt = on2(t), u = local / (DUR - CUE.end);
  g.save(); cam(g, lerp(1100, 960, E.io2(u)), 540, lerp(1.14, 1.0, E.io2(u)));
  office(g, t, tt, S, { draw: 1, stan: { armR: [0.4, -0.6], armL: [1.74, 1.64], mouth: 0, bob: 0, look: [0.8, 0], smile: 0.9 } });
  g.fillStyle = css('#f0a050', 0.14); g.fillRect(-200, -200, 2400, 1500); glow(g, 960, 300, 900, '#ffd98a', 0.3);
  g.restore(); motes(g, t, 26, 5, [700, 150, 700, 600], '#fff2d4', 0.4);
}, { in: { type: 'dissolve', dur: 1.0 } });
