// ================= scenes 11 to 20 (Aranya Kand, Kishkindha Kand, Sundar Kand) =================
const DISS8 = { in: { type: 'dissolve', dur: 0.8 } };
// the three at their hut in Panchavati. o.rama / o.sita / o.lak override poses; pass null to leave someone out
function kutiya(g, tt, o = {}) {
  hut(g, 400, 900, 1.05); const out = {};
  if (o.sita !== null) out.St = who(g, 'sitaV', 700, 960, 0.86, Object.assign({ look: [0.8, 0], smile: 0.5, blink: blinkAt(tt, 4) }, o.sita));
  if (o.rama !== null) out.Rm = who(g, 'ramaV', (o.rx ?? 900), 960, 0.92, Object.assign({ look: [0.8, 0], smile: 0.6, blink: blinkAt(tt, 1) }, o.rama));
  if (o.lak !== null) out.Lk = who(g, 'lakshmanaV', (o.lx ?? 1150), 960, 0.88, Object.assign({ look: [0.8, 0], smile: 0.4, blink: blinkAt(tt, 3), armL: [2.2, 1.0] }, o.lak));
  if (out.Lk) bow(g, out.Lk.L[0] - 8, out.Lk.L[1] - 30, 0.85, 0.1);
  return out;
}
// ---------- 11. Panchavati; Shurpanakha comes, and is driven off. ----------
shot('panchavati', CUE.panchavati, CUE.deer, () => ({ back: P_forest() }), (g, local, t, S) => {
  const tt = on2(t), D = CUE.deer - CUE.panchavati, u = local / D, L2 = LN('panchavati', 2), come = E.out3(seg(tt, L2.t, at('panchavati', 2, 0.22))), lunge = E.in2(seg(tt, at('panchavati', 2, 0.46), at('panchavati', 2, 0.58))), stop = seg(tt, at('panchavati', 2, 0.56), at('panchavati', 2, 0.64)), flee = E.in2(seg(tt, at('panchavati', 2, 0.8), L2.t + L2.d + 0.3));
  g.save(); cam(g, lerp(880, 1000, E.io2(u)), 570, 1.06); plateDraw(g, S.back);
  const K = kutiya(g, tt, { sita: { worry: lunge, smile: 0.5 - lunge, look: [0.8, 0], bob: 0 }, rama: { armR: stop > 0 ? [0.1, -0.2] : undefined, look: [0.9, 0] }, lx: lerp(1150, 1060, stop), lak: { brow: -0.6 * stop, smile: 0.4 - 0.6 * stop, armR: stop > 0 ? [-0.2, -0.5] : undefined } });
  const sx = lerp(lerp(2150, 1560, come), 1300, lunge) + 900 * flee;
  if (tt > L2.t) { const Sp = who(g, 'shurpanakha', sx, 960, 0.95, Object.assign({ flip: flee <= 0, lean: flee > 0 ? 0.15 : -0.16 * lunge, look: [0.8, 0], smile: lunge > 0 ? -0.8 : 0.3, brow: -0.7 * lunge, armR: lunge > 0 && flee <= 0 ? [-0.5, -0.9] : undefined, armL: lunge > 0 && flee <= 0 ? [3.6, 4.0] : undefined, blink: blinkAt(tt, 9) }, (come < 1 || flee > 0) ? walk(tt, 3) : {}));
    topTag(g, t, at('panchavati', 2, 0.24), Sp, 'शूर्पणखा', 'रावण की बहन', { until: at('panchavati', 2, 0.86) }); }
  g.restore(); motes(g, t, 30, 5, [0, 200, 1920, 700], '#fff2d4', 0.35);
}, DISS);

// ---------- 12. The golden deer. Rama goes after it, then Lakshmana; Sita is alone. ----------
shot('deer', CUE.deer, CUE.abduct, () => ({ back: P_forest() }), (g, local, t, S) => {
  const tt = on2(t), D = CUE.abduct - CUE.deer, u = local / D, L1 = LN('deer', 1), L2 = LN('deer', 2), point = seg(tt, L2.t, L2.t + 0.5), run = E.in2(seg(tt, at('deer', 2, 0.18), at('deer', 2, 0.5))), rgo = E.in2(seg(tt, at('deer', 2, 0.3), at('deer', 2, 0.66))), lgo = E.in2(seg(tt, at('deer', 2, 0.74), L2.t + L2.d + 0.6));
  g.save(); cam(g, lerp(1000, 940, E.io2(u)), 570, 1.06); plateDraw(g, S.back);
  kutiya(g, tt, { sita: { armR: point > 0 && rgo < 0.6 ? [-0.2, -0.3] : undefined, smile: 0.7, brow: 0.5 * point, worry: lgo }, rama: rgo < 1 ? Object.assign({ armL: [2.2, 1.0] }, rgo > 0 ? walk(tt, 3) : {}) : null, rx: 900 + 1300 * rgo, lak: lgo < 1 ? (lgo > 0 ? walk(tt, 3) : { look: [0.9, 0], worry: 0.5 }) : null, lx: 1150 + 1100 * lgo });
  const dxx = 1520 + 60 * Math.sin(tt * 0.9) + 900 * run, in0 = E.out3(seg(tt, L1.t - 0.4, L1.t + 0.8));
  deer(g, dxx + 500 * (1 - in0), 950, 0.8, tt, { run: run > 0 ? 1 : 0.25 + 0.75 * (1 - in0), glow: 1, head: run > 0 ? 0 : 10 * Math.sin(tt * 1.3), flip: run <= 0 && Math.sin(tt * 0.9) < -0.3 });
  tag(g, t, at('deer', 1, 0.4), 1540, 620, 'मारीच', 'मायावी राक्षस, सोने के हिरण के रूप में', { until: at('deer', 2, 0.2) });
  g.restore(); motes(g, t, 30, 5, [0, 200, 1920, 700], '#fff2d4', 0.35);
}, DISS);

// ---------- 13. Ravana comes as a holy man, and carries Sita away through the sky. ----------
const cutA = () => at('abduct', 1, 0.44);
shot('abduct', CUE.abduct, cutA(), () => ({ back: P_forest() }), (g, local, t, S) => {
  const tt = on2(t), u = local / (cutA() - CUE.abduct), come = E.out3(seg(tt, CUE.abduct, CUE.abduct + 2.2)), x = lerp(1700, 1080, come), show = seg(tt, CUE.abduct + 1.6, cutA());
  g.save(); cam(g, lerp(940, 900, u), 570, lerp(1.06, 1.14, u)); plateDraw(g, S.back);
  who(g, 'ravana', x + 150, 975, 1.25, { col: faded('ravana', 0.86 - 0.2 * show, '#55745a'), flip: true, look: [0.8, 0.2], smile: -0.3, brow: -0.6 });
  kutiya(g, tt, { rama: null, lak: null, sita: { look: [0.8, 0], smile: 0.2, worry: show, armR: [0.6, 0.1] } });
  const Sd = who(g, 'sadhu', x, 960, 0.96, Object.assign({ flip: true, look: [0.8, 0], smile: 0.3, brow: -0.3 * show, armR: [0.5, 0.0], blink: blinkAt(tt, 9) }, come < 1 ? walk(tt) : {}));
  gcels(g, catmull([[Sd.R[0] - 26, Sd.R[1] - 10], [Sd.R[0] + 26, Sd.R[1] - 10], [Sd.R[0] + 16, Sd.R[1] + 14], [Sd.R[0] - 16, Sd.R[1] + 14]], true, 4), '#7a5a3a', '#57402a', 1, 3);
  topTag(g, t, at('abduct', 1, 0.1), Sd, 'रावण', 'लंका का राजा, साधु के वेश में');
  g.restore();
}, DISS);
// Ravana's chariot of the air, with Ravana and Sita in it
function skyChariot(g, x, y, s, tt, o = {}) {
  for (let i = 0; i < 6; i++) { const uu = (tt * 0.8 + i / 6) % 1; g.fillStyle = css('#3a3448', 0.35 * (1 - uu)); g.beginPath(); g.ellipse(x - (120 + uu * 300) * s, y - 60 * s + 30 * s * Math.sin(i * 2), (40 + 70 * uu) * s, (22 + 30 * uu) * s, 0, 0, TAU); g.fill(); }
  chariot(g, x, y, s, tt, -tt * 6, (fx, fy) => {
    if (o.sita !== false) who(g, 'sitaV', fx - 96 * s, fy, s * 0.92, { flip: true, look: [0.8, -0.4], worry: 1, smile: -0.8, brow: 0.6, reachR: [fx - 250 * s, fy - 300 * s + 20 * s * Math.sin(tt * 3)], blink: blinkAt(tt, 4) });
    who(g, 'ravana', fx + 64 * s, fy + (o.sink || 0) * s, s, Object.assign({ look: [0.9, 0], smile: -0.2, brow: -0.6, armR: [0.2, -0.3], blink: blinkAt(tt, 9) }, o.ravana)); }, { col: '#3a2a4a', sh: '#261a34', flag: '#7a1e2a', canopy: o.canopy === false ? null : '#7a1e2a', fall: o.fall, flip: o.flip });
}
shot('carry', cutA(), CUE.jatayu, () => ({ back: P_sky() }), (g, local, t, S) => {
  const tt = on2(t), u = local / (CUE.jatayu - cutA()), x = lerp(420, 1120, u), y = lerp(900, 640, E.out2(u));
  g.save(); cam(g, 960 + 60 * u, 540, 1.05); plateDraw(g, S.back);
  skyChariot(g, x, y, 0.8, tt);
  for (let i = 0; i < 3; i++) { const k = seg(u, 0.3 + i * 0.18, 0.75 + i * 0.18); if (k > 0 && k < 1) { const px = lerp(420, 1120, 0.3 + i * 0.18) - 220, py = lerp(900, 640, E.out2(0.3 + i * 0.18)) - 300 + 700 * k * k; glow(g, px, py, 40, '#fff2b0', 0.8); fillPts(g, ring(px, py, 7, 7, 10), css(GOLD)); } }
  g.restore(); wisps(g, t, 1);
}, DISS);
// thin cloud going by, to show speed. dir 1 = the clouds go left (we fly right)
function wisps(g, t, dir, n = 9, a = 0.5) { for (let i = 0; i < n; i++) { const h = hash(i, 21), xx = ((h * 2600 - dir * t * (260 + 300 * hash(i, 22))) % 2600 + 2600) % 2600 - 340, yy = 80 + hash(i, 23) * 900; ink(g, [[xx, yy], [xx + 160 + 200 * h, yy + 4]], 10 + 14 * h, { col: css('#ffffff'), a: a * (0.3 + 0.5 * h), t0: 0.5, t1: 0.5, min: 0.1, seed: i }); } }

// ---------- 14. Jatayu fights for Sita and falls; he tells Rama where she was taken. ----------
shot('jatayu', CUE.jatayu, CUE['jatayu-s2'] - 0.4, () => ({ back: P_sky() }), (g, local, t, S) => {
  const tt = on2(t), L1 = LN('jatayu', 1), come = E.out3(seg(tt, CUE.jatayu, at('jatayu', 1, 0.3))), fight = seg(tt, at('jatayu', 1, 0.3), at('jatayu', 1, 0.62)), fall = E.in2(seg(tt, at('jatayu', 1, 0.64), L1.t + L1.d + 0.5)), u = local / (CUE['jatayu-s2'] - 0.4 - CUE.jatayu);
  g.save(); cam(g, 960, 540, lerp(1.0, 1.06, u)); plateDraw(g, S.back);
  const cx = 640 + 500 * fall, cy = 720 - 260 * fall + 10 * Math.sin(tt * 3);
  skyChariot(g, cx, cy, 0.72, tt, { ravana: { flip: false, armR: fight > 0 && fall <= 0 ? [-0.6 + 0.5 * Math.sin(tt * 8), -1.0] : undefined } });
  const jx = lerp(2300, 1250, come) - 170 * Math.sin(Math.PI * ((fight * 3) % 1)) * (fight > 0 && fight < 1 ? 1 : 0) - 150 * fall, jy = 470 + 30 * Math.sin(tt * 2) + 900 * fall;
  jatayu(g, jx, jy, 0.85, fall > 0 ? 0.9 : Math.sin(tt * 7), -1.2 * fall, { flip: true, shut: fall > 0.3 });
  if (fight > 0 && fight < 1) for (let i = 0; i < 6; i++) streak(g, [1000, 560], pol([1000, 560], i * 1.05 + tt, 50 + 60 * ((fight * 3) % 1)), 4, '#fff6d0', 0.8);
  for (let i = 0; i < 8; i++) { const k = seg(tt, at('jatayu', 1, 0.4) + i * 0.3, at('jatayu', 1, 0.4) + i * 0.3 + 3); if (k > 0 && k < 1) fillPts(g, xf(catmull([[-20, 0], [0, -6], [22, 0], [0, 6]], true, 4), mat(1050 + 60 * Math.sin(i * 2.3) + 40 * Math.sin(k * 6 + i), 540 + k * 520, k * 4 + i)), css(i % 2 ? '#8a5a3a' : '#c9a070', 1 - k)); }
  tag(g, t, at('jatayu', 1, 0.16), clamp(jx, 300, 1620), jy - 150, 'जटायु', 'गिद्धराज, दशरथ के मित्र', { until: at('jatayu', 1, 0.66) });
  g.restore(); wisps(g, t, 1, 7, 0.4);
}, DISS);
shot('jatayu2', CUE['jatayu-s2'] - 0.4, CUE.kishkindha, () => ({ back: P_forest() }), (g, local, t, S) => {
  const tt = on2(t), L2 = LN('jatayu', 2), u = local / (CUE.kishkindha - CUE['jatayu-s2'] + 0.4), end = seg(tt, L2.t + L2.d, L2.t + L2.d + 0.8);
  g.save(); cam(g, lerp(980, 1040, E.io2(u)), lerp(600, 620, u), lerp(1.1, 1.2, E.io2(u))); plateDraw(g, S.back);
  who(g, 'lakshmanaV', 620, 960, 0.9, { look: [0.8, 0.7], tilt: 0.14, smile: -0.5, worry: 1, blink: blinkAt(tt, 3) });
  jatayu(g, 1220, 930, 0.9, 0.25, 0.06, { flip: true, fold: 0.8, shut: end > 0.5 });
  who(g, 'ramaV', 840, sitY(960, 0.95), 0.95, { sit: 'floor', look: [0.8, 0.5], tilt: 0.12, smile: -0.5, worry: 1, blink: blinkAt(tt, 1), reachR: [1010, 880] });
  glow(g, 1100, 860, 300, '#fff2c8', 0.25 + 0.3 * end);
  tag(g, t, CUE['jatayu-s2'] + 0.4, 1260, 760, 'जटायु', null, { until: L2.t + L2.d });
  g.restore(); motes(g, t, 30, 5, [0, 200, 1920, 700], '#fff2d4', 0.35);
}, DISS8);

// ---------- 15. Kishkindha. Hanuman; Sugriva and Vali; the friendship; Sugriva is king. ----------
shot('kishkindha', CUE.kishkindha, CUE.search, () => ({ back: P_rocks() }), (g, local, t, S) => {
  const tt = on2(t), D = CUE.search - CUE.kishkindha, u = local / D, L1 = LN('kishkindha', 1), L2 = LN('kishkindha', 2), L3 = LN('kishkindha', 3);
  const hin = E.out3(seg(tt, L1.t - 0.8, at('kishkindha', 1, 0.3))), bowH = seg(tt, at('kishkindha', 1, 0.34), at('kishkindha', 1, 0.5)), sgIn = E.out3(seg(tt, L2.t - 0.5, L2.t + 0.8)), friend = E.io2(seg(tt, at('kishkindha', 2, 0.66), at('kishkindha', 2, 0.9)));
  const pull = seg(tt, at('kishkindha', 3, 0.02), at('kishkindha', 3, 0.2)), shotT = at('kishkindha', 3, 0.24), fly = seg(t, shotT, shotT + 0.3), gone = seg(tt, shotT + 0.3, shotT + 1.6), king = seg(tt, at('kishkindha', 3, 0.62), at('kishkindha', 3, 0.72));
  g.save(); cam(g, lerp(860, 1040, E.io2(seg(t, L2.t - 1, L2.t + 1))), 570, 1.05); plateDraw(g, S.back);
  // Vali on his rock, far right, sending his brother away
  if (tt > L2.t - 0.5 && gone < 1) { boulder(g, 1760, 940, 120, RNG(4));
    const Vl = who(g, 'bali', 1760, 850, 0.98, { col: gone > 0 ? faded('bali', gone * 0.9, '#d9b890') : undefined, flip: true, look: [0.8, 0], smile: -0.5, brow: -0.7, armR: gone > 0 ? undefined : [0.0, -0.1], blink: blinkAt(tt, 12) });
    topTag(g, t, at('kishkindha', 2, 0.26), Vl, 'बाली', 'सुग्रीव के बड़े भाई', { until: shotT + 0.4 }); }
  const Lk = who(g, 'lakshmanaV', 330, 960, 0.88, { look: [0.8, 0], smile: 0.4 + 0.5 * king, blink: blinkAt(tt, 3), armL: [2.2, 1.0], armR: king > 0 ? [-0.9, -1.5] : undefined }); bow(g, Lk.L[0] - 8, Lk.L[1] - 30, 0.85, 0.1);
  const aim = pull > 0 && fly < 1;
  const Rm = who(g, 'ramaV', 540, 960, 0.92, Object.assign({ look: [0.9, 0], smile: 0.6, blink: blinkAt(tt, 1) }, aim ? { armL: [0.0, 0.0], armR: [0.3 + 2.6 * pull * 0, 2.9] } : friend > 0 && pull <= 0 ? { reachR: [690, 720] } : { armL: [2.2, 1.0] }));
  if (aim) { bow(g, Rm.L[0] + 4, Rm.L[1], 0.9, 0, pull * (1 - fly)); if (fly <= 0) arrow(g, Rm.L[0] - 30 - 30 * pull, Rm.L[1], 0.8, 0); } else bow(g, friend > 0 && pull <= 0 ? 470 : Rm.L[0] - 8, friend > 0 && pull <= 0 ? 700 : Rm.L[1] - 30, 0.9, 0.1);
  if (fly > 0 && fly < 1) streak(g, [lerp(640, 1640, fly) - 200, 640], [lerp(640, 1640, fly), 640], 7, '#fff2b0');
  const hx = lerp(lerp(1700, 980, hin), 1180, friend);
  const Hn = who(g, 'hanuman', hx, 960, 0.92, Object.assign({ flip: true, lean: -0.1 * bowH * (1 - sgIn), look: [0.8, 0], smile: 0.7, tail: Math.sin(tt * 2), blink: blinkAt(tt, 5) }, hin < 1 ? walk(tt) : king > 0 ? { armR: [-0.9, -1.5], armL: [4.0, 4.6] } : fold(hx, 960, 0.92, -20 * bowH)));
  gada(g, hx + 80, 955, 0.62, 0.12);
  if (tt > L2.t - 0.5) { const sx = lerp(lerp(1900, 1420, sgIn), 800, friend);
    const Sg = who(g, king > 0 ? 'sugrivaK' : 'sugriva', sx, 960, 0.92, Object.assign({ flip: true, look: [0.8, 0], smile: lerp(-0.6, 0.7, Math.max(friend, king)), worry: 1 - friend, tail: Math.sin(tt * 2 + 1), bob: hop(tt, at('kishkindha', 3, 0.62)), blink: blinkAt(tt, 6) }, (sgIn < 1 || (friend > 0 && friend < 1)) ? walk(tt) : friend >= 1 && pull <= 0 ? { reachR: [700, 720] } : {}));
    if (king > 0) glow(g, Sg.top[0], Sg.top[1] + 40, 200, '#fff2b0', 0.6 * king * (1 - seg(tt, at('kishkindha', 3, 0.72), at('kishkindha', 3, 0.95))));
    topTag(g, t, at('kishkindha', 2, 0.06), Sg, 'सुग्रीव', king > 0 ? 'किष्किंधा के राजा' : 'वानरराज, राम के मित्र'); }
  topTag(g, t, at('kishkindha', 1, 0.4), Hn, 'हनुमान', 'पवनपुत्र, राम के परम भक्त', { until: L2.t + 0.6 });
  g.restore();
}, DISS);

// ---------- 16. The vanaras of Kishkindha; the search party for the south. ----------
shot('search', CUE.search, CUE.shore, () => ({ back: P_rocks() }), (g, local, t, S) => {
  const tt = on2(t), u = local / (CUE.shore - CUE.search), L1 = LN('search', 1), f = [0.44, 0.76, 0.95].map(x => at('search', 2, x));
  g.save(); cam(g, lerp(1060, 1000, E.io2(u)), 560, 1.02); plateDraw(g, S.back);
  boulder(g, 330, 1010, 130, RNG(8));
  const Sg = who(g, 'sugrivaK', 330, 900, 0.95, { look: [0.9, 0], smile: 0.4, brow: 0.3, armR: [0.0, -0.1], tail: Math.sin(tt * 2), mouth: speak(tt, tt > L1.t && tt < L1.t + L1.d), blink: blinkAt(tt, 6) });
  for (const [x, s, sd] of [[1700, 0.74, 3], [1840, 0.7, 5], [1590, 0.66, 7]]) who(g, 'vanara', x, 900 + sd * 4, s, { flip: true, look: [0.8, 0], smile: 0.5, tail: Math.sin(tt * 2 + sd), blink: blinkAt(tt, sd) });
  const cast = [['angada', 760, 0.86, 'अंगद', 'बाली के पुत्र, युवराज'], ['jambavan', 1090, 0.98, 'जामवंत', 'रीछराज, बूढ़े और बुद्धिमान'], ['hanuman', 1410, 0.92, 'हनुमान', 'सुग्रीव के मंत्री']];
  cast.forEach(([w, x, s, nm, note], i) => { const on = seg(tt, f[i], f[i] + 0.3), Pn = who(g, w, x, 970, s, { flip: true, bob: hop(tt, f[i]), look: [0.8, 0], smile: 0.4 + 0.4 * on, brow: on * 0.4, tail: Math.sin(tt * 2 + i), blink: blinkAt(tt, i * 3 + 2) });
    if (w === 'hanuman') gada(g, x + 84, 965, 0.62, 0.12); topTag(g, t, f[i], Pn, nm, note); });
  topTag(g, t, at('search', 1, 0.04), Sg, 'सुग्रीव', 'वानरराज');
  g.restore(); heading(g, t, CUE.search + 0.5, CUE.shore - 0.2, 'किष्किंधा के वानर वीर');
}, DISS);

// ---------- 17. The shore. Jambavan reminds Hanuman of his strength. ----------
function seaLines(g, t) { for (let i = 0; i < 6; i++) wave(g, t, 670 + i * 36, 2 + i * 0.8, 80 + i * 20, null, '#eef6f0', i * 3, 0.8 + 0.1 * i); wave(g, t, 884, 4, 120, null, '#ffffff', 31, 1.2); }
shot('shore', CUE.shore, CUE.leap, () => ({ back: P_shore() }), (g, local, t, S) => {
  const tt = on2(t), u = local / (CUE.leap - CUE.shore), L1 = LN('shore', 1), rise = E.io2(seg(tt, at('shore', 1, 0.6), at('shore', 1, 0.85))), grow = E.io2(seg(tt, at('shore', 1, 0.8), L1.t + L1.d + 0.9));
  g.save(); cam(g, lerp(900, 1000, E.io2(u)), lerp(580, 540, grow), lerp(1.1, 1.0, grow)); plateDraw(g, S.back); seaLines(g, t);
  who(g, 'vanara', 200, 970, 0.72, { look: [0.8, -0.3 * grow], smile: 0.5, brow: grow, tail: Math.sin(tt * 2), blink: blinkAt(tt, 3) }); who(g, 'angada', 400, 975, 0.8, { look: [0.8, -0.4 * grow], smile: 0.5 + 0.4 * grow, brow: grow, tail: Math.sin(tt * 2 + 1), blink: blinkAt(tt, 5) });
  const Jm = who(g, 'jambavan', 700, 975, 0.98, { look: [0.8, -0.3 * grow], smile: 0.6, armR: [0.0 - 0.5 * rise, -0.6 - 0.6 * rise], mouth: speak(tt, tt > L1.t && tt < L1.t + L1.d && rise < 1), blink: blinkAt(tt, 7) });
  const s = 0.9 + 0.5 * grow; boulder(g, 1180, 990, 90, RNG(6));
  if (grow > 0) glow(g, 1180, 700 - 200 * grow, 420 + 300 * grow, '#fff2b0', 0.6 * grow);
  const Hn = who(g, 'hanuman', 1180, lerp(sitY(920, 0.9), 960, rise), s, { sit: rise < 0.5 ? 'floor' : undefined, flip: rise < 0.7, look: [0.8 * (1 - grow), lerp(0.8, -0.5, rise)], smile: lerp(0.0, 0.8, rise), brow: rise, worry: 1 - rise, tail: Math.sin(tt * 2), blink: blinkAt(tt, 5), armR: grow > 0 ? [lerp(1.4, -0.4, grow), lerp(1.5, -1.4, grow)] : undefined, armL: grow > 0 ? [lerp(1.74, 3.5, grow), lerp(1.64, 4.5, grow)] : undefined });
  topTag(g, t, at('shore', 1, 0.3), Jm, 'जामवंत'); topTag(g, t, at('shore', 1, 0.5), Hn, 'हनुमान');
  g.restore();
}, DISS);

// ---------- 18. The leap across the sea. ----------
function flyingHanuman(g, x, y, s, tt, o = {}) { const f = o.flip ? -1 : 1;
  const Hn = who(g, 'hanuman', x, y, s, Object.assign({ flip: o.flip, lean: f * 1.22, look: [0.9, -0.3], smile: 0.8, brow: 0.5, tail: Math.sin(tt * 5), armR: [-1.35, -1.5], armL: o.carry ? [-2.3, -1.7] : [1.9, 1.75], stride: 0.25 * Math.sin(tt * 3) }, o.pose)); return Hn; }
shot('leap', CUE.leap, CUE.ashoka, () => ({ back: P_sky() }), (g, local, t, S) => {
  const tt = on2(t), D = CUE.ashoka - CUE.leap, u = local / D, x = lerp(380, 1050, E.io2(u)), y = 600 - 90 * Math.sin(Math.PI * u) + 12 * Math.sin(tt * 3), lx = lerp(2900, 1560, E.io2(u));
  g.save(); cam(g, 960, 540, 1.0); plateDraw(g, S.back);
  wave(g, t, 850, 6, 150, '#5f9cc0', '#eef6f0', 1, 0.8);
  { const r = RNG(19); g.save(); g.translate(lx, 0); fillPts(g, catmull([[-60, 880], [60, 800], [200, 770], [360, 800], [470, 880]], true, 5), css('#6a8a6a')); g.beginPath(); g.rect(0, 500, 430, 300); g.clip(); skyline(g, r, 60, 380, 800, { h: 0.55, w: 0.45, cols: ['#d9b85a', '#c9a64a', '#e9c86a'], sh: '#8a6a2a', dome: '#f2d87a', flag: '#7a1e2a' }); g.restore(); tag(g, t, CUE.leap + D * 0.62, lx + 210, 640, 'लंका', 'रावण की सोने की नगरी'); }
  wave(g, t, 900, 9, 120, '#4a88b0', '#eef6f0', 2, 1.1);
  glow(g, x + 150, y - 120, 460, '#fff2b0', 0.4); const Hn = flyingHanuman(g, x, y, 1.25, tt); gada(g, Hn.L[0], Hn.L[1], 0.7, 1.75);
  wave(g, t, 960, 12, 100, '#3a749c', '#eef6f0', 3, 1.4); wave(g, t, 1030, 14, 90, '#2f6488', '#dfeef0', 4, 1.7);
  g.restore(); wisps(g, t, 1, 10, 0.5);
}, DISS);

// ---------- 19. The Ashoka grove. Sita; Hanuman brings Rama's ring. ----------
shot('ashoka', CUE.ashoka, CUE.burn, () => ({ back: P_grove() }), (g, local, t, S) => {
  const tt = on2(t), D = CUE.burn - CUE.ashoka, u = local / D, L2 = LN('ashoka', 2), drop = E.in2(seg(tt, L2.t - 1.0, L2.t - 0.2)), kneel = seg(tt, L2.t - 0.2, L2.t + 0.5), offer = E.io2(seg(tt, L2.t + 0.4, at('ashoka', 2, 0.3))), take = E.io2(seg(tt, at('ashoka', 2, 0.4), at('ashoka', 2, 0.6))), hope = seg(tt, at('ashoka', 2, 0.35), at('ashoka', 2, 0.9));
  g.save(); cam(g, lerp(1000, 960, E.io2(u)), lerp(600, 620, E.io2(u)), lerp(1.06, 1.22, E.io2(u))); plateDraw(g, S.back);
  const sy = sitY(965, 1), ring0 = [lerp(820, 930, offer), lerp(760, 790, offer)], ringP = [lerp(ring0[0], 985, take), lerp(ring0[1], 800, take)];
  const St = who(g, 'sitaV', 1060, sy, 1.0, { sit: 'floor', flip: true, look: [0.8, lerp(0.9, 0.2, hope)], tilt: lerp(0.16, 0.02, hope), smile: lerp(-0.7, 0.6, hope), worry: 1 - hope, blink: hope < 0.1 && blinkAt(tt, 4), reachR: take > 0 ? ringP : undefined });
  if (tt > L2.t - 1.0) { const hy = lerp(440, 965, drop); const Hn = who(g, 'hanuman', 760, hy, 0.62, Object.assign({ lean: 0.2 * kneel, bob: 12 * kneel, look: [0.9, -0.4], smile: 0.7, tail: Math.sin(tt * 2), blink: blinkAt(tt, 5), mouth: speak(tt, tt > at('ashoka', 2, 0.42) && tt < L2.t + L2.d) }, offer > 0 ? { reachR: take < 1 ? ringP : [900, 800], armL: [2.0, 1.2] } : {}));
    if (offer > 0) { glow(g, ringP[0], ringP[1] - 6, 90, '#fff2b0', 0.9); inkLoop(g, ring(ringP[0], ringP[1] - 6, 9, 9, 14), 4, { col: css(GOLD) }); fillPts(g, ring(ringP[0], ringP[1] - 16, 4, 4, 8), css(RED)); }
    topTag(g, t, L2.t + 0.3, Hn, 'हनुमान'); }
  topTag(g, t, at('ashoka', 1, 0.3), St, 'सीता');
  g.restore(); motes(g, t, 24, 15, [0, 300, 1920, 600], '#e8ffb0', 0.6, 2.6);
}, DISS8);

// ---------- 20. Hanuman's tail is set alight; golden Lanka burns. ----------
shot('burn', CUE.burn, CUE.bridge, () => ({ back: P_lankaN() }), (g, local, t, S) => {
  const tt = on2(t), D = CUE.bridge - CUE.burn, u = local / D, L1 = LN('burn', 1), L2 = LN('burn', 2), lit = seg(tt, at('burn', 1, 0.55), at('burn', 1, 0.75)), go = seg(tt, L2.t - 0.3, L2.t + 0.2), k = seg(t, L2.t + 0.2, L2.t + L2.d + 0.6), roofs = PLATES.lankaRoofs || [];
  g.save(); cam(g, 960, lerp(560, 520, E.io2(u)), lerp(1.08, 1.0, E.io2(u))); plateDraw(g, S.back);
  const hx = lerp(260, 1760, k), hy = 560 - 110 * Math.abs(Math.sin(k * Math.PI * 5)) + 80 * Math.sin(k * 7);
  roofs.forEach(([x, y], i) => { if (i % 2 || y > 860) return; const a = seg(t, L2.t + 0.2 + (x - 260) / 1500 * (L2.d + 0.4), L2.t + 0.2 + (x - 260) / 1500 * (L2.d + 0.4) + 1.2); if (a > 0) { fire(g, x, y + 10, 0.9 + 0.5 * hash(i, 3), t, i, a); smoke(g, x, y - 80, t, 0.5 * a, 1.2, i, '#3a2c3a'); } });
  tint(g, '#ff7a2a', 0.16 * k);
  if (go < 1) { for (const [x, fl] of [[430, false], [1010, true]]) { const G = who(g, 'meghnad', x, 985, 0.9, { col: faded('meghnad', 0.35, '#2a2440'), flip: fl, look: [0.8, 0], smile: -0.2, brow: -0.5, armR: [-0.4, -1.2] }); ink(g, [[G.R[0], G.R[1] + 30], [G.R[0], G.R[1] - 90]], 7, { col: css('#5a3a22'), t0: 0, t1: 0, min: 0.9 }); fire(g, G.R[0], G.R[1] - 90, 0.4, t, x); }
    const Hn = who(g, 'hanuman', 720, 985 - 300 * E.in2(go), 0.95, { look: [0.3, 0], smile: 0.5, brow: 0.4, tail: Math.sin(tt * 3), blink: blinkAt(tt, 5), armR: go > 0 ? [-1.0, -1.5] : undefined });
    if (lit > 0) fire(g, Hn.tail[0], Hn.tail[1] + 6, 0.5 * lit, t, 9); topTag(g, t, CUE.burn + 0.7, Hn, 'हनुमान', null, { until: L2.t - 0.3 }); }
  if (k > 0 && k < 1) { const Hn = who(g, 'hanuman', hx, hy, 0.5, { lean: 0.5, look: [0.9, 0], smile: 0.7, tail: Math.sin(tt * 6), armR: [-0.8, -1.2], armL: [2.6, 2.2], stride: Math.sin(tt * 9) }); fire(g, Hn.tail[0], Hn.tail[1] + 4, 0.34, t, 9); }
  g.restore(); petals(g, t, 40, 17, ['#ffb04a', '#ff7a2a', '#ffe08a'], 0.8 * k, -1);
}, DISS);
