// ================= महाभारत: the Sabha Parva (the dice, Draupadi's prayer, the sentence of exile), the forest and Virata's court, and the Udyoga Parva (Krishna's embassy) =================
const HN = n => String(n).replace(/\d/g, d => '०१२३४५६७८९'[d]);
const bowed = (k, o) => Object.assign({ look: [0, 0.9 * k], tilt: 0.12 * k, smile: 0.2 - 0.6 * k, worry: 0.8 * k }, o);

// ---------- Sabha Parva 1. Shakuni's dice; Yudhishthira loses stake after stake ----------
shot('diceA', CUE.dice, CUE['dice-s2'] - 0.4, () => ({ back: P_hall() }), (g, local, t, S) => {
  const tt = on2(t), D = CUE['dice-s2'] - 0.4 - CUE.dice, th = at('dice', 1, 0.4), up = E.out3(seg(tt, th, th + 0.6)), toss = 6 * Math.abs(Math.sin(tt * 3)) * up;
  g.save(); push(g, local, D, [960, 520, 1.0], [1010, 500, 1.1]); plateDraw(g, S.back);
  who(g, 'duryodhana', 560, 1290, 1.6, { look: [0.8, 0], smile: 0.5, brow: -0.5, blink: blinkAt(tt, 5) });
  const Sh = who(g, 'shakuni', 1120, 1270, 1.6, { look: [0.6 * up, 0.2 * up], smile: 0.6, brow: -0.4, tilt: 0.06, blink: blinkAt(tt, 8), reachR: [1380, lerp(900, 640, up)], bendR: -1 });
  if (up > 0) dicePair(g, Sh.R[0] + 6, Sh.R[1] - 34 - toss * 5, 1.3, 0, 2);
  tag(g, t, at('dice', 1, 0.3), Sh.top[0] - 20, Sh.top[1] - 16, 'शकुनि', 'दुर्योधन के मामा');
  g.restore(); tint(g, '#1a2a10', 0.12);
}, DIP);
const STAKES = [['राज्य', 0.52], ['भाई', 0.64], ['स्वयं', 0.74], ['द्रौपदी', 0.9]];
shot('diceB', CUE['dice-s2'] - 0.4, CUE.sari, () => ({ back: P_hall() }), (g, local, t, S) => {
  const tt = on2(t), D = CUE.sari - CUE['dice-s2'] + 0.4, ts = STAKES.map(s => at('dice', 2, s[1])), lost = ts.filter(x => tt > x + 0.5).length, k = lost / 4;
  let roll = 0; for (const x of [CUE['dice-s2'] + 0.3, ...ts]) if (tt > x - 0.1 && tt < x + 0.5) roll = (tt - x + 0.1) / 0.6;
  g.save(); push(g, local, D, [960, 560, 1.0], [960, 580, 1.08]); plateDraw(g, S.back);
  [['sahadeva', 110], ['nakula', 235], ['arjuna', 365], ['bhima', 505]].forEach(([w, x], i) => who(g, w, x, 925, 0.86, bowed(seg(lost, 1, 3), { col: lost >= 2 ? NOHAT : null, blink: blinkAt(tt, i) })));
  who(g, 'dushasana', 1790, 925, 0.9, { flip: true, look: [0.8, 0.3], smile: 0.3 + 0.5 * k, blink: blinkAt(tt, 6) });
  who(g, 'duryodhana', 1630, 925, 0.96, { flip: true, look: [0.8, 0.3], smile: 0.3 + 0.6 * k, brow: -0.4, blink: blinkAt(tt, 5), armR: lost >= 4 ? [-1.0, -1.4] : undefined });
  diceBoard(g, 960, 965, 1.0);
  const ys = sitY(945, 1.0), Yu = who(g, 'yudhi', 640, ys, 1.0, bowed(k, { sit: 'floor', col: lost >= 3 ? NOHAT : null, look: [0.6, 0.6], blink: blinkAt(tt, 1), reachR: roll > 0 && roll < 0.4 ? [820, 880] : undefined }));
  const Sh = who(g, 'shakuni', 1290, ys, 1.0, { sit: 'floor', flip: true, look: [0.6, 0.5], smile: 0.5 + 0.3 * k, brow: -0.4, blink: blinkAt(tt, 8), reachR: roll > 0 && roll < 0.5 ? [1100, 860] : undefined });
  dicePair(g, 960, 962, 0.9, roll, lost + 1);
  STAKES.forEach(([n], i) => { const go = E.io2(seg(tt, ts[i] + 0.5, ts[i] + 1.1)); tag(g, t, ts[i] - 0.15, lerp(960, 1460, go), lerp(700, 330 + i * 74, go), n, null, { size: 34 }); });
  g.restore(); tint(g, '#1a1030', 0.22 * k);
});

// ---------- 2. Draupadi in the hall; the silent elders; her prayer, and the cloth that had no end ----------
shot('sariA', CUE.sari, CUE['sari-s2'] - 0.3, () => ({ back: P_hall() }), (g, local, t, S) => {
  const tt = on2(t), D = CUE['sari-s2'] - 0.3 - CUE.sari, tp = at('sari', 1, 0.62), grab = E.out3(seg(tt, tp, tp + 0.5)), tug = grab * Math.sin(tt * 5) * 8;
  g.save(); push(g, local, D, [960, 560, 1.0], [1000, 540, 1.1]); plateDraw(g, S.back);
  [['sahadeva', 130], ['nakula', 280], ['arjuna', 430], ['bhima', 590], ['yudhi', 750]].forEach(([w, x], i) => who(g, w, x - 40, sitY(930, 0.8), 0.8, bowed(1, { sit: 'floor', col: NOHAT, blink: true })));
  who(g, 'shakuni', 1790, 925, 0.9, { flip: true, look: [0.8, 0], smile: 0.5, blink: blinkAt(tt, 8) }); who(g, 'duryodhana', 1630, 925, 0.98, { flip: true, look: [0.8, 0], smile: 0.6, brow: -0.5, blink: blinkAt(tt, 5), armR: [0.4, -0.4] });
  const dx = 1010, Dr = who(g, 'draupadi', dx, 930, 0.98, Object.assign({ look: [0.5 * (1 - grab), 0.3], smile: -0.5, worry: 1, blink: blinkAt(tt, 4), tilt: -0.05 }, fold(dx, 930, 0.98)));
  const Du = who(g, 'dushasana', 1330 + tug, 930, 1.0, { flip: true, look: [0.8, 0], smile: 0.3, brow: -0.6, blink: blinkAt(tt, 6), lean: 0.05 * grab, reachR: grab > 0 ? [lerp(1290, 1200, grab) + tug, 700] : undefined, bendR: 1 });
  if (grab > 0) clothBand(g, t, [dx + 44, 640], [Du.R[0], Du.R[1]], 40, 22 - tug, '#c2334e', '#e9b83a');
  tag(g, t, at('sari', 1, 0.5), Du.top[0] + 60, Du.top[1] - 16, 'दुःशासन', 'दुर्योधन का भाई');
  g.restore(); tint(g, '#1a1030', 0.26);
});
shot('sariB', CUE['sari-s2'] - 0.3, CUE['sari-s3'] - 0.4, () => ({ back: P_hall() }), (g, local, t, S) => {
  const tt = on2(t), D = CUE['sari-s3'] - 0.4 - CUE['sari-s2'] + 0.3;
  g.save(); push(g, local, D, [900, 540, 1.12], [1020, 540, 1.16]); plateDraw(g, S.back); throne(g, 960, 870, 1.0);
  who(g, 'dhritarashtra', 960, seatY(870, 1), 1.0, bowed(1, { sit: 'chair', armR: [1.0, 0.5], armL: [2.1, 2.6] }));
  who(g, 'bhishma', 560, 930, 1.04, bowed(1, { blink: true })); who(g, 'vidura', 330, 930, 0.96, bowed(1, { blink: true, reachR: [352, 500], bendR: -1 }));
  who(g, 'drona', 1340, 930, 1.0, bowed(1, { flip: true, blink: true })); who(g, 'gandhari', 1560, 930, 0.95, bowed(1, { flip: true }));
  g.restore(); tint(g, '#1a1030', 0.34);
}, DISS);
shot('sariC', CUE['sari-s3'] - 0.4, CUE.exile, () => ({ back: P_hall(), rays: rayFan(900, 22, 9) }), (g, local, t, S) => {
  const tt = on2(t), D = CUE.exile - CUE['sari-s3'] + 0.4, tl = at('sari', 3, 0.3), lit = E.io2(seg(t, at('sari', 3, 0.1), tl + 0.6)), tq = at('sari', 3, 0.86), tired = E.io2(seg(tt, tq, tq + 0.7)), n = 26 * seg(tt, tl, tq + 1.2), pullx = (1 - tired) * (12 + 10 * Math.sin(tt * 6));
  g.save(); push(g, local, D, [960, 560, 1.0], [900, 530, 1.1]); plateDraw(g, S.back); tint(g, '#1a1030', 0.3 * (1 - 0.5 * lit));
  g.save(); g.globalCompositeOperation = 'screen'; g.globalAlpha = 0.6 * lit; g.translate(640, 120); g.rotate(t * 0.03); g.drawImage(S.rays, -900, -900); g.restore(); glow(g, 640, 380, 620, '#fff2c8', 0.75 * lit);
  who(g, 'duryodhana', 1790, 925, 0.96, { flip: true, look: [0.8, 0], smile: 0.5 - 1.0 * lit, brow: 0.5 * lit, blink: blinkAt(tt, 5) });
  const dx = 640, Dr = who(g, 'draupadi', dx, 930, 1.04, Object.assign({ look: [0, -0.6], tilt: -0.04, smile: 0.1 + 0.3 * lit, worry: 0.6 * (1 - lit), blink: true }, fold(dx, 930, 1.04)));
  clothHeap(g, 1120, 950, n);
  const sy = tired > 0.5 ? sitY(930, 1.0) : 930, hx = 1470 + pullx, Du = who(g, 'dushasana', hx + 60, sy, 1.0, Object.assign({ flip: true, look: [0.8, 0.4 * tired], smile: -0.3 - 0.4 * tired, worry: tired, brow: 0.3, blink: tired > 0.5, lean: 0.1 * (1 - tired) }, tired > 0.5 ? { sit: 'floor', armR: [1.2, 1.0], armL: [1.9, 2.1] } : { reachR: [hx - 60, 700], reachL: [hx - 10, 720], bendR: 1, bendL: 1 }));
  clothBand(g, t, [dx + 46, 640], tired > 0.5 ? [1190, 880] : [hx - 60, 700], 46, 60, '#c2334e', '#e9b83a');
  g.restore(); petals(g, t, 16, 31, ['#fff2c8', '#f6d24a'], 0.5 * lit, -1);
});

// ---------- 3. the sentence: twelve years in the forest, a thirteenth unknown ----------
const WALKERS = ['yudhiV', 'draupadiV', 'bhimaV', 'arjunaV', 'nakulaV', 'sahadevaV'];
shot('exile', CUE.exile, CUE.forest, () => ({ back: P_road() }), (g, local, t, S) => {
  const tt = on2(t), D = CUE.forest - CUE.exile, u = clamp(local / D);
  g.save(); push(g, local, D, [1060, 570, 1.04], [860, 570, 1.08]); plateDraw(g, S.back);
  for (let i = 0; i < 9; i++) who(g, i % 3 ? 'vidura' : 'kunti', 1680 + i * 52 + (i % 2) * 14, 900 + (i % 3) * 10, 0.5, { col: faded(i % 3 ? 'vidura' : 'kunti', 0.45, '#5a4a5a'), flip: true, look: [0.8, 0.3], smile: -0.4, worry: 1, blink: true });
  WALKERS.forEach((w, i) => who(g, w, lerp(1500, 420, u) + i * 124, 985 - (i % 2) * 8, w === 'bhimaV' ? 0.88 : 0.8, Object.assign({ flip: true, look: [0.7, 0.4], smile: -0.2, worry: 0.6, blink: blinkAt(tt, i) }, walk(tt + i * 0.37, 1.7))));
  g.restore(); banner(g, t, at('exile', 1, 0.42), CUE.forest - 0.4, 'बारह वर्ष का वनवास', 'और तेरहवाँ वर्ष अज्ञातवास');
}, DISS);

// ---------- Vana and Virata Parvas: the forest years, Arjuna's weapons; the year in disguise ----------
shot('forest', CUE.forest, CUE.virata, () => ({ back: P_woods(), rays: rayFan(700, 20, 4) }), (g, local, t, S) => {
  const tt = on2(t), D = CUE.virata - CUE.forest, tw = at('forest', 1, 0.62), got = E.io2(seg(t, tw, tw + 1.6));
  g.save(); push(g, local, D, [900, 560, 1.0], [1080, 540, 1.14]); plateDraw(g, S.back);
  who(g, 'draupadiV', 250, 965, 0.8, { look: [0.6, 0.2], smile: 0.3, blink: blinkAt(tt, 4) }); who(g, 'bhimaV', 660, 970, 0.88, { look: [0.6, 0], smile: 0.3, blink: blinkAt(tt, 2) });
  who(g, 'yudhiV', 830, sitY(975, 0.8), 0.8, { sit: 'floor', look: [0.6, 0], smile: 0.3, blink: blinkAt(tt, 1) }); fire(g, 1010, 985, 0.5, t, 4); deer(g, 1180, 900, 0.36, t, { flip: true });
  g.save(); g.globalCompositeOperation = 'screen'; g.globalAlpha = 0.5 * got; g.translate(1500, 300); g.rotate(t * 0.04); g.drawImage(S.rays, -700, -700); g.restore();
  const ax = 1500, ay = sitY(862, 0.9); who(g, 'arjunaV', ax, ay, 0.9, Object.assign({ sit: 'floor', look: [0, -0.7 * got], blink: got < 0.6, smile: 0.2 + 0.4 * got }, got > 0.9 ? { reachL: [ax - 70, 600], reachR: [ax + 70, 600], bendL: 1, bendR: -1 } : fold(ax, ay, 0.9)));
  if (got > 0) { const by = lerp(160, 560, got); glow(g, ax, by, 300, '#fff2c8', 0.8 * got); layer(g, got, c => { bow(c, ax - 10, by, 1.1, -Math.PI / 2, 0); arrow(c, ax, by + 30, 0.9, 0, '#fff2b0'); }); }
  tag(g, t, tw + 1.2, ax, 440, 'दिव्य अस्त्र', 'तप का फल');
  g.restore(); motes(g, t, 26, 7, [0, 200, 1920, 700], '#fff2d4', 0.4);
}, DIP);
const HIDDEN = [['kanka', 'कंक', 'युधिष्ठिर · सभासद', 0.36], ['ballava', 'बल्लव', 'भीम · रसोइया', 0.56], ['brihannala', 'बृहन्नला', 'अर्जुन · नृत्य-गुरु', 0.72], ['granthika', 'ग्रंथिक', 'नकुल · अश्वपाल', 0.9], ['tantipala', 'तंतिपाल', 'सहदेव · गोपाल', 0.95], ['sairandhri', 'सैरंध्री', 'द्रौपदी · दासी', 1.0]];
shot('virata', CUE.virata, CUE.peace, () => ({ back: P_hallV() }), (g, local, t, S) => {
  const tt = on2(t), D = CUE.peace - CUE.virata;
  g.save(); push(g, local, D, [960, 560, 1.0], [960, 545, 1.06]); plateDraw(g, S.back);
  HIDDEN.forEach(([w, n, note, f], i) => { const x = 235 + i * 290, ta = at('virata', 1, f), on = tt > ta && tt < ta + 1.2;
    const Pn = who(g, w, x, 935 + hop(tt, ta, 14), w === 'ballava' ? 0.96 : 0.9, { look: [(2.5 - i) * 0.15, 0], smile: on ? 0.8 : 0.4, blink: blinkAt(tt, i), armR: w === 'ballava' ? [1.0, -0.6] : (w === 'brihannala' ? [0.3, -1.2] : undefined), armL: w === 'brihannala' ? [2.6, 4.2] : undefined });
    if (w === 'ballava') { ink(g, [[Pn.R[0], Pn.R[1] + 20], [Pn.R[0] + 16, Pn.R[1] - 110]], 8, { col: css('#7a4a2a'), t0: 0, t1: 0, min: 0.9 }); gcels(g, ring(Pn.R[0] + 18, Pn.R[1] - 124, 26, 18, 12), '#b8683a', '#7f4424', 1, 3); }
    if (w === 'kanka') dicePair(g, Pn.R[0], Pn.R[1] + 8, 0.6, 0, 3);
    tag(g, t, ta, x, Pn.top[1] - 12, n, note, { size: 34 }); });
  g.restore(); banner(g, t, CUE.virata + 2.6, at('virata', 1, 0.3), 'राजा विराट की सभा', 'अज्ञातवास का वर्ष', { y: 120 });
}, DISS);

// ---------- Udyoga Parva: the kingdom refused; Krishna asks for five villages; not a needle's point ----------
shot('peaceA', CUE.peace, CUE['peace-s2'] - 0.4, () => ({ back: P_hall() }), (g, local, t, S) => {
  const tt = on2(t), D = CUE['peace-s2'] - 0.4 - CUE.peace, tn = at('peace', 1, 0.5), no = seg(tt, tn, tn + 0.3) * (1 - seg(tt, tn + 2.0, tn + 2.4));
  g.save(); push(g, local, D, [960, 540, 1.04], [960, 520, 1.14]); plateDraw(g, S.back); throne(g, 960, 870, 1.0, 1, '#4a2a6a', '#301a48');
  who(g, 'duryodhana', 960, seatY(870, 1.02), 1.02, { sit: 'chair', look: [0.5 * Math.sin(tt * 5) * no, 0], tilt: 0.1 * Math.sin(tt * 5) * no, smile: -0.5, brow: -0.7, blink: blinkAt(tt, 5), armR: [1.0, 0.5 - 1.2 * no], armL: [2.1, 2.6] });
  who(g, 'shakuni', 640, 930, 0.94, { look: [0.6, 0], smile: 0.4, blink: blinkAt(tt, 8) }); who(g, 'karna', 1300, 930, 1.0, { flip: true, look: [0.6, 0], smile: 0, blink: blinkAt(tt, 7) }); who(g, 'dushasana', 1500, 930, 0.98, { flip: true, look: [0.6, 0], smile: 0.3, blink: blinkAt(tt, 6) });
  g.restore(); banner(g, t, CUE.peace + 2.7, tn + 0.3, 'तेरह वर्ष पूरे हुए', null, { y: 150 });
}, DIP);
shot('peaceB', CUE['peace-s2'] - 0.4, CUE['peace-s3'] - 0.4, () => ({ back: P_hall() }), (g, local, t, S) => {
  const tt = on2(t), D = CUE['peace-s3'] - CUE['peace-s2'], tv = at('peace', 2, 0.66), kin = E.out2(seg(tt, CUE['peace-s2'] - 0.4, CUE['peace-s2'] + 1.6)), kx = lerp(120, 520, kin);
  g.save(); push(g, local, D, [900, 550, 1.0], [960, 540, 1.08]); plateDraw(g, S.back); throne(g, 1060, 870, 1.0);
  who(g, 'dhritarashtra', 1060, seatY(870, 1), 1.0, { sit: 'chair', look: [-0.4, 0.2], smile: 0, worry: 0.6, armR: [1.0, 0.5], armL: [2.1, 2.6] });
  who(g, 'bhishma', 1400, 930, 1.04, { flip: true, look: [0.8, 0], smile: 0.2, blink: blinkAt(tt, 3) }); who(g, 'vidura', 1590, 930, 0.96, { flip: true, look: [0.8, 0], smile: 0.3, blink: blinkAt(tt, 9) }); who(g, 'duryodhana', 1790, 930, 1.0, { flip: true, look: [0.8, 0], smile: -0.5, brow: -0.7, blink: blinkAt(tt, 5) });
  const K = krishna(g, kx, 930, 1.04, Object.assign({ look: [0.8, 0], blink: blinkAt(tt, 1), armR: kin >= 1 ? [0.1, -0.5 + 0.08 * Math.sin(tt * 2.4)] : undefined }, kin < 1 ? walk(tt) : {}));
  tag(g, t, at('peace', 2, 0.12), K.top[0] - 10, K.top[1] - 10, 'कृष्ण', 'शांतिदूत', { until: tv - 0.2 });
  g.restore();
  const va = Math.min(seg(t, tv, tv + 0.4), 1); if (va > 0) { plaque(g, 250, 120, 560, 230, 0.62 * va, '#141028'); g.fillStyle = css(GOLD, 0.9 * va); g.fillRect(264, 120, 532, 4); g.save(); g.globalAlpha = va; for (let i = 0; i < 5; i++) if (t > tv + 0.2 + i * 0.22) hut(g, 320 + i * 105, 250, 0.2); g.restore(); hi(g, 'केवल पाँच गाँव', 530, 320, 44, { weight: 600, a: va, col: '#ffe9b0', edge: false }); }
}, DISS);
shot('peaceC', CUE['peace-s3'] - 0.4, CUE.field, () => ({ back: P_hall() }), (g, local, t, S) => {
  const tt = on2(t), D = CUE.field - CUE['peace-s3'] + 0.4, tp = CUE['peace-s3'] + 0.2, pt = E.out3(seg(tt, tp, tp + 0.4)), tl = at('peace', 3, 0.66), lv = seg(tt, tl, tl + 3.2), kx = lerp(620, 250, E.io2(lv));
  g.save(); push(g, local, D, [1000, 540, 1.1], [940, 540, 1.04]); plateDraw(g, S.back);
  who(g, 'shakuni', 1620, 930, 0.94, { flip: true, look: [0.8, 0], smile: 0.5, blink: blinkAt(tt, 8) }); who(g, 'bhishma', 1820, 930, 1.04, bowed(lv > 0 ? 1 : 0.3, { flip: true, blink: blinkAt(tt, 3) }));
  const K = krishna(g, kx, 930, 1.04, Object.assign({ flip: lv > 0, look: lv > 0 ? [0.8, 0.2] : [0.8, 0], smile: 0.2, blink: blinkAt(tt, 1) }, lv > 0 && lv < 1 ? walk(tt, 1.8) : {}));
  who(g, 'duryodhana', 1290, 930, 1.1, { flip: true, look: [0.8, 0], smile: -0.8, brow: -1, worry: -0.6, mouth: 0.5 * pt * (0.5 + 0.5 * Math.sin(tt * 9)) * (1 - seg(tt, tl, tl + 0.3)), lean: -0.05 * pt, blink: false, armR: [lerp(1.4, 0.05, pt), lerp(1.5, -0.1, pt)] });
  g.restore(); tint(g, '#5a0a10', 0.2 * pt);
  banner(g, t, at('peace', 3, 0.2), tl, '"सुई की नोक बराबर भूमि भी नहीं"', null, { x: 1180, y: 130, size: 40 });
});
