// ================= योग की कहानी: shots 1 to 4 (dawn in the mountains, the seal, the word, the first yogi of tradition) =================
function overlay(g, t) {
  label(g, t, CUE.seal + 0.8, CUE.word - 0.4, 'मोहनजोदड़ो, सिंधु घाटी', 'मुहर: लगभग 2350 से 2000 ईसा पूर्व');
  label(g, t, said(3, 0.6), CUE.adi - 0.4, 'कठ उपनिषद', 'इंद्रियों की स्थिरता ही योग है');
  label(g, t, CUE.adi + 0.8, CUE.sutra - 0.4, 'आदियोगी', 'परंपरा के अनुसार');
  label(g, t, CUE.sutra + 0.8, CUE.hatha - 0.4, 'महर्षि पतंजलि · योगसूत्र', 'लगभग दो हज़ार साल पहले');
  label(g, t, said(6, 0.3), CUE.ship - 0.4, 'हठयोग प्रदीपिका', 'स्वात्माराम · पंद्रहवीं सदी');
  label(g, t, CUE.ship + 0.8, CUE.kinds - 0.4, 'स्वामी विवेकानंद', 'राजयोग · 1896');
  label(g, t, CUE['world-say1'] + 0.6, CUE['world-say2'] - 0.3, '21 जून', 'अंतरराष्ट्रीय योग दिवस');
  const e = seg(t, said(10, 1) + 0.6, said(10, 1) + 1.8);
  if (e > 0) { caption(g, 'योग की कहानी', { y: 250, size: 120, weight: 600, a: e }); caption(g, 'हज़ारों साल की साधना', { y: 326, size: 42, a: e * 0.92 }); }
}
const SNOW = { lit: '#c9cfe0', sh: '#7f8ab0', snow: '#fdf6ea' };

// ---------- 1. Dawn. A sage sits by a mountain river as the sun comes up behind the snow peaks. ----------
shot('dawn', CUE.dawn, CUE.seal, () => {
  const r = RNG(11);
  const far = makePlate(-300, -300, 2520, 1500, 1, g => {
    g.save(); g.translate(-300, -300); paintSky(g, 2520, 1200, [[0, '#3f4f8a'], [380, '#8a86b8'], [700, '#f0a488'], [900, '#ffd9a0'], [1100, '#fff0c8']], r, { n: 2600, var: 7 }); g.restore();
    stratus(g, 700, 300, 1100, 26, '#c98a9a', '#ffd0a8', r); stratus(g, 1600, 420, 800, 22, '#b88aa8', '#ffc8a0', r);
    for (const [x, w, h, sk] of [[260, 760, 520, 0.1], [1650, 900, 600, -0.05], [960, 1000, 760, 0.04], [-100, 600, 400, 0], [2150, 600, 440, 0.08]]) peak(g, r, x, 840, w, h, { lit: '#e8b8a8', sh: '#7a7aa8', snow: '#fff2e0' }, { skew: sk });
    paperOver(g, 2520, 1500, 0.3);
  });
  const mid = makePlate(-300, 500, 2520, 800, 1, g => {
    hills(g, r, 800, 120, '#7a8f8a', 1); hills(g, r, 860, 90, '#5f8068', 2);
    for (let i = 0; i < 14; i++) { const x = -260 + i * 180 + r() * 80; crown(g, x, 830 + r() * 30, 70 + r() * 40, 50 + r() * 26, ['#3f6a52', '#56845c', '#78a46a', '#a0c480'], r, { haze: '#f0c8a8', hazeAmt: 0.25 }); }
    paintRegion(g, [[-300, 1300], [-300, 950], [500, 905], [1100, 915], [2220, 960], [2220, 1300]], '#7fb0c0', r, { size: 30, dens: 2.2, stretch: 6, angVar: 0.05, a: 0.3, colAt: (x, y, rr) => jit(stopsAt([[900, '#ffd9b0'], [980, '#9cc4cc'], [1200, '#4f8fa8']], y), rr, 10) });
    paperOver(g, 2520, 800, 0.3);
  });
  const near = makePlate(-300, -200, 2520, 1500, 1.1, g => {
    const bank = [[-300, 1300]]; for (let x = -300; x <= 2220; x += 30) bank.push([x, 1010 + 26 * Math.sin(x / 300) - (x > 800 ? 60 * sstep(seg(x, 800, 1400)) : 0)]); bank.push([2220, 1300]);
    paintRegion(g, bank, '#6f9a58', r, { size: 30, dens: 2, a: 0.3, stretch: 3, cols: ['#6f9a58', '#8ab468', '#567f4a'] });
    tree(g, 330, 1030, 900, 110, ['#2f5a3a', '#467a46', '#6a9e56', '#96c470'], r, { crownR: 420, lumps: 12 });
    cels(g, rough(catmull([[1010, 950], [1060, 880], [1200, 850], [1360, 872], [1420, 950], [1220, 975]], true, 5), 3, 4, 14), { base: '#a8a094', sh: '#6f6a66', sw: 22, L: LIGHT, line: P.ink, lw: 3, seed: 5 });
    blades(g, -300, 2220, x => 1000, 700, r, ['#567f4a', '#6f9a58', '#a0c470'], 30, { depth: 260 });
    paperOver(g, 2520, 1500, 0.3);
  });
  return { far, mid, near };
}, (g, local, t, S) => {
  const tt = on2(t), u = local / (CUE.seal - CUE.dawn), cx = lerp(900, 1100, E.io2(u)), cy = lerp(520, 600, E.io2(u)), z = lerp(1.0, 1.28, E.io2(u));
  g.save(); layer(g, cx, cy, z, 0.3); plateDraw(g, S.far); glowDot(g, 960, lerp(760, 560, u), 700, '#fff2c4', 0.35 + 0.25 * u); g.restore();
  g.save(); layer(g, cx, cy, z, 0.6); plateDraw(g, S.mid);
  for (let i = 0; i < 12; i++) { const x = (i * 197 + t * 22 * (1 + i % 3)) % 2500 - 280, y = 960 + i * 22; ink(g, [[x, y], [x + 60, y - 2], [x + 130, y]], 2.6, { col: css('#fff6e2'), a: 0.5, seed: i }); }
  for (let i = 0; i < 5; i++) { const bx = (300 + i * 230 + t * 40) % 2400 - 200, by = 300 + 40 * Math.sin(t * 0.6 + i) + i * 14, fl = Math.sin(t * 9 + i * 2) * 10; ink(g, [[bx - 16, by - fl], [bx, by], [bx + 16, by - fl]], 3, { col: css('#3a3048'), a: 0.7, seed: i }); }
  g.restore();
  g.save(); layer(g, cx, cy, z, 1); plateDraw(g, S.near);
  const br = Math.sin(tt * 1.4);
  g.fillStyle = css('#3a3a48', 0.25); g.beginPath(); g.ellipse(1215, 872, 130, 14, 0, 0, TAU); g.fill();
  fig(g, 1215, 876 - 2 * br, 1.0, POSE.lotus, { col: PAL.sage, breath: br });
  g.restore();
  motes(g, t, 26, 5, [0, 200, W, 700], '#fff6d8', 0.35, 2.6);
});

// ---------- 2. The seal. The brick city of Mohenjo-daro, and a small carved seal with a figure seated like a yogi: perhaps. ----------
shot('seal', CUE.seal, CUE.word, () => {
  const r = RNG(21);
  const back = makePlate(-300, -200, 2520, 1500, 1, g => {
    g.save(); g.translate(-300, -200); paintSky(g, 2520, 900, [[0, '#7fb0d0'], [500, '#d9dcc0'], [800, '#f3e2b4']], r, { n: 1800, var: 6 }); g.restore();
    cumulus(g, 1500, 180, 520, 110, { sh: '#b9c0c8', mid: '#eceae0', lit: '#fff8e8', hi: '#ffffff', base: '#a8b0b8' }, r, { n: 6 });
    hills(g, r, 640, 60, '#d9c49a', 1);
    paintRegion(g, rectP(-300, 640, 2220, 1300), '#d2b384', r, { size: 40, dens: 1.6, a: 0.3, cols: ['#d2b384', '#dfc296', '#c0a070'], stretch: 4 });
    // the mound and its round tower, then rows of brick walls, nearer and larger
    cels(g, rough(catmull([[1180, 640], [1260, 520], [1380, 440], [1500, 430], [1620, 520], [1700, 640]], true, 5), 3, 4, 14), { base: '#c08a5a', sh: '#8f5f3a', sw: 26, L: LIGHT, line: P.ink, lw: 2.6, seed: 5 });
    slab(g, 1370, 360, 1510, 440, '#c08a5a', '#8f5f3a', { sw: 14, seed: 6, rough: 2 });
    const wall = (x0, x1, y, h, bs) => { for (let yy = y - h; yy < y; yy += bs * 0.5) for (let x = x0 + ((Math.round((yy - y) / (bs * 0.5)) % 2) ? bs * 0.5 : 0); x < x1; x += bs) { if (yy < y - h + bs && r() < 0.35) continue; const c = jit(['#b9774a', '#c98a58', '#a8683e'][Math.floor(r() * 3)], r, 14); cels(g, rough(rectP(x, yy, Math.min(x + bs - 2, x1), yy + bs * 0.5 - 2), 0.8, x | 0, 8), { base: c, sh: mixv(c, '#3a2014', 0.3), sw: bs * 0.06, L: LIGHT, line: P.ink, lw: 1.2, seed: (x + yy) | 0 }); } };
    wall(-200, 700, 720, 110, 46); wall(900, 1300, 700, 70, 40); wall(1500, 2200, 760, 130, 54); wall(-300, 420, 900, 190, 76); wall(1250, 2220, 980, 220, 86); wall(520, 1000, 1010, 120, 80);
    paperOver(g, 2520, 1500, 0.3);
  });
  return { back };
}, (g, local, t, S) => {
  const tt = on2(t), f = x => said(2, x), u = local / (CUE.word - CUE.seal), tSeal = f(0.2), tFig = f(0.4), tDoubt = f(0.86), up = E.out3(seg(tt, tSeal, tSeal + 0.8));
  g.save(); layer(g, lerp(820, 1100, E.io2(u)), lerp(520, 560, u), lerp(1.0, 1.14, E.io2(u)), 1); plateDraw(g, S.back); g.restore();
  motes(g, t, 20, 4, [0, 300, W, 600], '#fff2d4', 0.3);
  if (up <= 0) return;
  g.fillStyle = css('#2a1c14', 0.5 * up); g.fillRect(0, 0, W, H);
  const cx = 960, cy = lerp(1300, 520, up), R = 300, wob = 0.03 * Math.sin(t * 0.8), carve = seg(tt, tFig, tFig + 1.2), sc = 1 + 0.05 * seg(t, tSeal, CUE.word);
  g.save(); g.translate(cx, cy); g.rotate(wob); g.scale(sc * (1 - 0.04 * Math.abs(Math.sin(t * 0.5))), sc);
  glowDot(g, 0, 0, 620, '#ffe6b0', 0.3 * up);
  cels(g, rough(rectP(-R, -R, R, R), 5, 7, 16), { base: '#d6c8a8', sh: '#a3957a', sw: 26, rim: '#efe6cc', rw: 6, L: LIGHT, line: P.ink, lw: 4.5, seed: 8 });
  inkLoop(g, rough(rectP(-R + 34, -R + 34, R - 34, R - 34), 3, 9, 16), 4, { col: '#8a7a5c', seed: 9 });
  const cut = '#6f5f44';
  if (carve > 0) {
    g.save(); g.globalAlpha = clamp(carve * 1.5);
    for (let i = 0; i < 6; i++) { const x = -150 + i * 60, y = -R + 78; ink(g, [[x, y - 18], [x + (i % 2 ? 10 : -6), y], [x + (i % 3 ? 0 : 12), y + 20]], 9, { col: cut, seed: i, min: 0.5 }); if (i % 2) ink(g, [[x - 10, y], [x + 12, y - 4]], 7, { col: cut, seed: i + 9, min: 0.5 }); }   // a row of signs: marks only, not real Indus signs
    slab(g, -120, 150, 120, 186, '#bcae8e', '#8f8166', { sw: 6, lw: 3, seed: 3 });                                           // a low seat
    fig(g, 0, 156, 1.02, POSE.lotus, { sil: cut });
    for (const k of [-1, 1]) ink(g, catmull([[k * 22, -92], [k * 70, -110], [k * 86, -160]], false, 6), 16, { col: cut, t0: 0.05, t1: 0.6, min: 0.3, seed: 5 + k });   // the horned headdress
    for (const [x, y, w] of [[-212, -60, 54], [212, -70, 60], [-214, 110, 50], [214, 110, 52]]) { fillPts(g, catmull([[x - w, y + 20], [x - w * 0.6, y - 18], [x + w * 0.5, y - 22], [x + w, y - 6], [x + w * 0.8, y + 22]], true, 5), css(cut, 0.85)); for (const lx of [-0.6, 0.6]) ink(g, [[x + lx * w, y + 18], [x + lx * w, y + 46]], 9, { col: cut, min: 0.6 }); }   // animals around it, as blocks
    g.restore();
  }
  g.restore();
  const dq = seg(tt, tDoubt, tDoubt + 0.3) * (1 - seg(t, CUE.word - 0.9, CUE.word - 0.4)); if (dq > 0) txt(g, '?', 1420, 380 - 16 * E.out3(dq), 240 * (0.7 + 0.3 * E.out3(dq)), '#ffd98a', dq, { rot: 0.14, edge: '#2a1c14', font: 'Georgia, serif' });
}, { in: { type: 'dip', dur: 1.2, color: '#fff0c8' } });

// ---------- 3. The word. A teacher and two students by a fire in a forest hermitage; the root "yuj" (to join) glows above the flames. ----------
shot('word', CUE.word, CUE.adi, () => {
  const r = RNG(31);
  const far = makePlate(-300, -300, 2520, 1500, 1, g => {
    g.save(); g.translate(-300, -300); paintSky(g, 2520, 1300, [[0, '#101838'], [600, '#22305e'], [1100, '#3a4a78']], r, { n: 2200, var: 6 }); g.restore();
    for (let i = 0; i < 260; i++) { g.fillStyle = css('#f4f6ff', 0.3 + 0.6 * r()); g.beginPath(); g.arc(-300 + r() * 2520, -300 + r() * 900, 0.8 + r() * 1.8, 0, TAU); g.fill(); }
    hills(g, r, 760, 120, '#1c2a4a', 1);
    for (let i = 0; i < 12; i++) tree(g, -250 + i * 215 + r() * 90, 860 + r() * 40, 520 + r() * 260, 46 + r() * 20, ['#122430', '#1a3640', '#24484c', '#325a58'], r, { bark: '#1c1a24', barkDk: '#0c0c14', barkLt: '#3a3440' });
    paperOver(g, 2520, 1500, 0.3);
  });
  const mid = makePlate(-300, 300, 2520, 1000, 1.1, g => {
    paintRegion(g, [[-300, 1300], [-300, 880], [900, 850], [2220, 890], [2220, 1300]], '#3a4438', r, { size: 34, dens: 2, a: 0.3, stretch: 3.5, cols: ['#3a4438', '#4a5444', '#2c362e'] });
    // a thatched hut
    slab(g, 180, 640, 470, 880, '#8a6a48', '#5a4028', { sw: 12, seed: 4 }); slab(g, 290, 730, 370, 880, '#2a1c14', '#2a1c14', { sw: 0, seed: 5 });
    cels(g, rough(catmull([[120, 660], [200, 520], [325, 450], [450, 520], [530, 660]], true, 4), 4, 6, 12), { base: '#b89a5a', sh: '#7a6238', sw: 20, L: LIGHT, line: P.ink, lw: 3, seed: 6, after: gg => { for (let i = 0; i < 16; i++) seam(gg, [[150 + i * 24, 650], [240 + i * 12, 480]], 2, '#6a5430', i, 0.6); } });
    blades(g, -300, 2220, () => 880, 500, r, ['#2c362e', '#3a4438', '#56604a'], 28, { depth: 300 });
    paperOver(g, 2520, 1000, 0.3);
  });
  return { far, mid };
}, (g, local, t, S) => {
  const tt = on2(t), f = x => said(3, x), u = local / (CUE.adi - CUE.word), cx = lerp(900, 990, E.io2(u)), cy = lerp(640, 600, u), z = lerp(1.04, 1.16, E.io2(u));
  g.save(); layer(g, cx, cy, z, 0.5); plateDraw(g, S.far); g.restore();
  g.save(); layer(g, cx, cy, z, 1); plateDraw(g, S.mid);
  const warm = { lx: 0, ly: 0.2 }, br = Math.sin(tt * 1.4), talk = tt > NAR(3).t && tt < NAR(3).t + NAR(3).d;
  glowDot(g, 960, 880, 760, '#ffb45a', 0.22 + 0.03 * hash(Math.floor(tt * 12), 3));
  fig(g, 610, 950, 0.9, POSE.lotus, { col: PAL.student, breath: br, eyes: 'open', L: { lx: 0.7, ly: -0.5 } }); fig(g, 800, 990, 0.92, POSE.lotus, { col: Object.assign({}, PAL.student, { skin: SK[2][0], skinSh: SK[2][1] }), breath: -br, eyes: 'open', L: { lx: 0.5, ly: -0.6 } });
  const J = Object.assign({}, POSE.lotus, talk ? { elL: [-74, -130], haL: [-96, -176 + 10 * Math.sin(tt * 3)] } : {});
  fig(g, 1300, 960, 1.08, J, { col: PAL.sage, breath: br, eyes: 'open', L: { lx: -0.8, ly: -0.4 } });
  fire(g, 990, 940, 1.1, tt);
  for (let i = 0; i < 14; i++) { const k = (t * 0.25 + hash(i, 3)) % 1; glowDot(g, 990 + 60 * n1(t * 0.4 + i * 3, 2) + (hash(i, 5) - 0.5) * 80, 880 - 520 * k, 9, '#ffcf7a', (1 - k) * 0.8); }
  // the word in the firelight
  const a1 = seg(tt, f(0.24), f(0.24) + 0.6), a2 = seg(tt, f(0.5), f(0.5) + 0.5), a3 = seg(tt, f(0.66), f(0.66) + 0.6), gold = '#ffe2a0';
  const out = 1 - seg(tt, f(0.66) - 0.45, f(0.66));
  if (a1 > 0 && out > 0) { glowDot(g, 960, 380, 420, '#ffcf7a', 0.25 * a1 * out); txt(g, 'युज्', lerp(960, 760, E.io2(a2)), 380 - 20 * E.out3(a1), 190, gold, a1 * out, { edge: '#2a1408' }); txt(g, '= जोड़ना', 1130, 372, 130, '#fff3d4', a2 * out, { edge: '#2a1408' }); }
  if (a3 > 0) { glowDot(g, 960, 380, 460, '#ffcf7a', 0.3 * a3); txt(g, 'योग', 960, 370 - 16 * E.out3(a3), 230, gold, a3, { edge: '#2a1408' }); }
  g.restore();
}, { in: { type: 'dip', dur: 1.2, color: '#101838' } });

// ---------- 4. Tradition. On a snow peak under a crescent moon the first yogi sits, seven sages before him; seven stars answer above. ----------
const DIPPER = [[250, 250], [395, 205], [520, 232], [640, 300], [660, 420], [820, 450], [850, 318]];
shot('adi', CUE.adi, CUE.sutra, () => {
  const r = RNG(41);
  const far = makePlate(-300, -400, 2520, 1700, 1, g => {
    g.save(); g.translate(-300, -400); paintSky(g, 2520, 1500, [[0, '#0a1030'], [700, '#1a2658'], [1300, '#34447c']], r, { n: 2600, var: 6 }); g.restore();
    for (let i = 0; i < 420; i++) { g.fillStyle = css('#f4f6ff', 0.25 + 0.6 * r()); g.beginPath(); g.arc(-300 + r() * 2520, -400 + r() * 1200, 0.7 + r() * 1.8, 0, TAU); g.fill(); }
    glowDot(g, 1560, 150, 300, '#dfe6ff', 0.3); fillPts(g, ring(1560, 150, 78, 78, 40), '#f6efd4'); fillPts(g, ring(1594, 132, 72, 72, 40), '#131c48');
    paperOver(g, 2520, 1700, 0.3);
  });
  const mid = makePlate(-300, -300, 2520, 1700, 1, g => {
    for (const [x, w, h] of [[150, 900, 560], [1850, 900, 520]]) peak(g, r, x, 1000, w, h, { lit: '#8a94c0', sh: '#3a4478', snow: '#dfe6ff' });
    peak(g, r, 960, 1060, 1500, 900, { lit: '#a8b2d8', sh: '#44508a', snow: '#f4f6ff' }, { snow: 0.5, skew: 0.02 });
    paintRegion(g, [[-300, 1400], [-300, 930], [500, 880], [960, 866], [1420, 880], [2220, 930], [2220, 1400]], '#c8d0ec', r, { size: 34, dens: 1.8, a: 0.28, cols: ['#c8d0ec', '#dfe6ff', '#a8b2d8'], stretch: 4 });
    cels(g, rough(catmull([[800, 640], [860, 590], [960, 574], [1060, 590], [1120, 640], [960, 664]], true, 5), 3, 4, 14), { base: '#dfe6ff', sh: '#8a94c0', sw: 16, L: LIGHT, line: P.inkCool, lw: 2.6, seed: 5 });
    paperOver(g, 2520, 1700, 0.3);
  });
  return { far, mid };
}, (g, local, t, S) => {
  const tt = on2(t), f = x => said(4, x), u = local / (CUE.sutra - CUE.adi), cx = 960, cy = lerp(720, 610, E.io2(u)), z = lerp(1.0, 1.2, E.io2(u));
  g.save(); layer(g, cx, cy, z, 0.25); plateDraw(g, S.far);
  const t7 = f(0.62);
  for (let i = 1; i < 7; i++) { const k = seg(tt, t7 + i * 0.3 + 0.2, t7 + i * 0.3 + 0.6), a = DIPPER[i - 1], b = DIPPER[i]; if (k > 0) ink(g, [a, [lerp(a[0], b[0], k / 2), lerp(a[1], b[1], k / 2)], [lerp(a[0], b[0], k), lerp(a[1], b[1], k)]], 4, { col: '#dfe6ff', a: 0.7, t0: 0.05, t1: 0.05, min: 0.6, seed: i }); }
  DIPPER.forEach((p, i) => { const k = E.out3(seg(tt, t7 + i * 0.3, t7 + i * 0.3 + 0.4)); spark(g, p[0], p[1], 6 + 12 * k, '#fff0c4', 0.5 + 0.5 * k, i); });
  g.restore();
  g.save(); layer(g, cx, cy, z, 1); plateDraw(g, S.mid);
  const br = Math.sin(tt * 1.2), dark = '#141a3a';
  glowDot(g, 960, 470, 330, '#cfd8ff', 0.4 + 0.08 * br);
  fig(g, 960, 598, 0.95, POSE.lotus, { sil: dark, breath: br });
  for (let i = 0; i < 7; i++) { const a = Math.PI * (0.12 + 0.76 * i / 6), x = 960 - Math.cos(a) * 520, y = 900 + Math.sin(a) * 80, k = E.out3(seg(tt, f(0.62) + i * 0.3, f(0.62) + i * 0.3 + 0.5));
    glowDot(g, x, y - 60, 90, '#fff0c4', 0.35 * k); fig(g, x, y, 0.5, POSE.lotus, { sil: dark }); }
  for (let i = 0; i < 60; i++) { const x = (hash(i, 1) * 2400 + t * (20 + 30 * hash(i, 2))) % 2400 - 240, y = (hash(i, 3) * 1300 + t * (30 + 40 * hash(i, 4))) % 1300 - 100; g.fillStyle = css('#f4f6ff', 0.5); g.beginPath(); g.arc(x, y, 1.5 + 2 * hash(i, 5), 0, TAU); g.fill(); }
  g.restore();
}, { in: { type: 'dissolve', dur: 1.2 } });
