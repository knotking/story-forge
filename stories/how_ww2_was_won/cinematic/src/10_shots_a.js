// ================= How the Second World War Was Won: shots 1 to 5 (radar, the codebreakers, the convoys, Stalingrad, the factories) =================
const IDS = ['radar', 'codes', 'convoy', 'east', 'factory', 'midway', 'dday', 'elbe', 'tokyo', 'dawn'];
const until = id => { const n = IDS[IDS.indexOf(id) + 1]; return n ? CUE[n] : DUR; };
const LABELS = [['radar', 'Britain, 1940', 'The Battle of Britain'], ['codes', 'Bletchley Park', 'Breaking the Enigma cipher'], ['convoy', 'The Atlantic', '1939 to 1945'],
  ['east', 'Stalingrad', 'Winter, 1942 to 1943'], ['factory', 'The factories', 'United States, 1940 to 1945'], ['midway', 'Midway', 'June 1942'],
  ['dday', 'Normandy', '6 June 1944'], ['elbe', 'The Elbe', '25 April 1945'], ['tokyo', 'Tokyo Bay', '2 September 1945']];
function overlay(g, t) {
  for (const [id, title, sub] of LABELS) {
    const a = Math.min(seg(t, CUE[id] + 0.5, CUE[id] + 1.1), 1 - seg(t, until(id) - 0.9, until(id) - 0.4)); if (a <= 0) continue;
    caption(g, title, { x: 96, y: 124, align: 'left', size: 56, weight: 600, a }); caption(g, sub, { x: 99, y: 170, align: 'left', size: 30, italic: true, a: a * 0.92 });
  }
  const e = seg(t, CUE['dawn-say2'] + 4.4, CUE['dawn-say2'] + 5.4);
  if (e > 0) { caption(g, 'How the Second World War Was Won', { y: 300, size: 84, weight: 600, a: e }); caption(g, '1939 to 1945', { y: 362, size: 36, italic: true, a: e * 0.9 }); }
}
const GREY_CLOUD = { sh: '#6f7a88', mid: '#aab2ba', lit: '#d9dcd8', hi: '#eef0ec', base: '#626c7a' }, FAIR_CLOUD = { sh: '#98a9c2', mid: '#dde1e4', lit: '#fbf3e4', hi: '#ffffff', base: '#8c9db6' };

// ---------- 1. The Channel coast at first light. Radar masts on the white cliffs sweep the sky; the fighters go up. ----------
shot('radar', CUE.radar, CUE.codes, () => {
  const r = RNG(101), sky = [[0, '#5f86ae'], [380, '#a9c2d2'], [600, '#ecd9b6'], [720, '#f3dfbc']];
  const top = x => 640 - 90 * seg(x, 1000, 2100) - 14 * Math.sin(x / 130);
  const back = makePlate(-80, -60, 2240, 1200, 1.25, g => {
    g.save(); g.translate(-80, -60); paintSky(g, 2240, 900, sky, r, { n: 1500, var: 6 }); g.restore();
    cumulus(g, 420, 300, 560, 120, FAIR_CLOUD, r, { n: 6, front: 0 }); cumulus(g, 1500, 190, 420, 90, FAIR_CLOUD, r, { n: 5 });
    paintRegion(g, [[-80, 720], [2160, 720], [2160, 1140], [-80, 1140]], '#4f7890', r, { size: 18, dens: 2, stretch: 4, a: 0.3, colAt: (x, y, rr) => jit(stopsAt([[720, '#8fb0b8'], [860, '#4f7890'], [1140, '#2f5068']], y), rr, 10) });
    hazeBand(g, -80, 2160, 726, 30, '#f0e6d0', 0.3, r);
    const face = [[980, 1140]]; for (let x = 980; x <= 2160; x += 20) face.push([x - 60 * seg(x, 980, 1100) + 60, top(x)]); face.push([2160, 1140]);
    paintRegion(g, face, '#ece6d6', r, { size: 20, dens: 2.2, a: 0.3, colAt: (x, y, rr) => jit(stopsAt([[560, '#f6f1e4'], [900, '#d9d2c0'], [1140, '#b9b2a0']], y), rr, 10) });
    for (let i = 0; i < 26; i++) { const x = 1040 + r() * 1100, y0 = top(x) + 40 + r() * 80; ink(g, [[x, y0], [x + (r() - 0.5) * 30, y0 + 120 + r() * 260]], 3 + r() * 4, { col: css('#a8a08c'), a: 0.35, t0: 0.2, t1: 0.6, min: 0.3, seed: i }); }
    const grass = []; for (let x = 1040; x <= 2160; x += 20) grass.push([x, top(x) - 6]); for (let x = 2160; x >= 1040; x -= 20) grass.push([x, top(x) + 26 + 8 * Math.sin(x / 40)]);
    paintRegion(g, grass, '#7f9a5c', r, { size: 12, dens: 2.2, stretch: 2.4, a: 0.3, cols: ['#7f9a5c', '#93ad62', '#6b8946'] });
    blades(g, 1040, 2160, x => top(x) - 4, 260, r, ['#5e7f3a', '#7a9a48', '#93ad58'], 12, { depth: 14, a: 0.7 });
    for (const [x, h] of [[1300, 400], [1540, 360], [1790, 330], [2010, 300]]) mast(g, x, top(x) + 4, h, x);
    slab(g, 1400, top(1400) - 34, 1480, top(1400) + 4, '#b9b3a2', '#8a8576', { sw: 6, seed: 4 });
    paperOver(g, 2240, 1200, 0.3);
  });
  return { back, top };
}, (g, local, t, S) => {
  const tt = on2(t), D = CUE.codes - CUE.radar, u = local / D, go = CUE['radar-say2'] - 0.6;
  g.save(); cam(g, lerp(1010, 930, E.io2(u)), lerp(560, 520, E.io2(u)), lerp(1.08, 1.0, E.io2(u)));
  plateDraw(g, S.back);
  for (let i = 0; i < 5; i++) wave(g, tt, 790 + i * 70, 4 + i * 2, 150 + i * 40, null, '#dfeef0', i * 3.1, 0.7);
  // what is coming: a dark scatter over the far horizon, growing
  const far = seg(tt, CUE.radar + 2.5, CUE.radar + 6);
  for (let i = 0; i < 22; i++) { const h1 = hash(i, 7), h2 = hash(i, 8); bird(g, 120 + h1 * 520 + (tt - CUE.radar) * 9, 430 + h2 * 150 - 10 * Math.sin(i), (9 + 9 * h2) * (0.6 + 0.4 * far), 0.2, css('#2c3440', far * 0.8)); }
  // the masts listen: arcs go out over the sea
  const m = [1300, S.top(1300) - 396];
  for (let k = 0; k < 5; k++) { const rr = ((tt - CUE.radar) * 190 + k * 190) % 950, a = (1 - rr / 950) * 0.7 * seg(tt, CUE.radar + 0.8, CUE.radar + 1.6); if (rr < 30) continue;
    const arc = []; for (let i = 0; i <= 16; i++) { const an = Math.PI * (0.82 + 0.4 * i / 16); arc.push([m[0] + Math.cos(an) * rr, m[1] + Math.sin(an) * rr * 0.8]); }
    ink(g, arc, 5, { col: css('#fff6d8'), a, t0: 0.3, t1: 0.3, min: 0.3, seed: k }); }
  // and the few go up to meet them
  for (let i = 0; i < 5; i++) { const st = go + i * 0.5, v = (tt - st) / 5.2; if (v < 0 || v > 1.3) continue;
    fighter(g, lerp(2300, -200, v), 600 - 330 * E.out2(clamp(v * 1.5)) + i * 34 + 12 * Math.sin(tt * 2 + i), 0.5 + i * 0.06, 0.16 * (1 - clamp(v * 2)), tt, { flip: true }); }
  g.restore();
});

// ---------- 2. A hut at night. The machine's drums turn through every setting; then they stop, and the message reads clear. ----------
const CRACK = CUE['codes-say1'] + 5.2, CLEAR = 'ATTACK CONVOY AT DAWN';
shot('codes', CUE.codes, CUE.convoy, () => {
  const back = roomPlate(202, { wall: '#566a5c', wallCols: ['#566a5c', '#637868', '#48594e'], wains: '#3e4a40', floor: '#5a4a3a', floorCols: ['#5a4a3a', '#6a5846', '#4a3c2e'], floorY: 905,
    win: { x: 150, y: 170, w: 300, h: 380, sky: [[0, '#1c2438'], [380, '#34405a']], frame: '#a8a48c', paint: (g, r) => { for (let i = 0; i < 30; i++) fillPts(g, ring(150 + r() * 300, 170 + r() * 300, 1 + r() * 1.6), css('#f6f1dc', 0.8)); } },
    extra: (g, r) => { shelf(g, r, 1560, 330, 300, ['#7c3c34', '#3d5570', '#8a6f52', '#d9cdb0'], 9);
      ink(g, [[1000, -40], [1000, 150]], 4, { col: css('#2c2a28'), t0: 0, t1: 0, min: 0.9 }); fillPts(g, [[950, 190], [1000, 140], [1050, 190]], css('#3a4a40')); fillPts(g, ring(1000, 196, 16, 12), css('#ffe9a8')); } });
  return { back };
}, (g, local, t, S) => {
  const tt = on2(t), D = CUE.convoy - CUE.codes, u = local / D, done = seg(tt, CRACK, CRACK + 0.25), run = 1 - done, joy = E.out3(seg(tt, CRACK + 0.3, CRACK + 0.8));
  g.save(); cam(g, lerp(960, 1010, E.io2(u)), lerp(540, 520, E.io2(u)), lerp(1.0, 1.1, E.io2(u)));
  plateDraw(g, S.back);
  g.save(); const gl = g.createRadialGradient(1000, 200, 20, 1000, 420, 760); gl.addColorStop(0, css('#ffe9a8', 0.28)); gl.addColorStop(1, css('#ffe9a8', 0)); g.fillStyle = gl; g.fillRect(0, -100, 1920, 1200); g.restore();
  bombe(g, 1130, 905, 1.0, tt, run);
  // the tape above the machine: nonsense until the setting is found, then plain words, left to right
  slab(g, 640, 250, 1620, 350, '#f3ecdc', '#cfc6b0', { sw: 4, lw: 2, seed: 31, rough: 0.6 });
  const p = seg(tt, CRACK, CRACK + 1.8); g.font = '600 54px "Courier New", monospace'; g.textAlign = 'left'; g.textBaseline = 'alphabetic';
  for (let i = 0; i < CLEAR.length; i++) { const ok = i / CLEAR.length < p, ch = CLEAR[i] === ' ' ? ' ' : ok ? CLEAR[i] : String.fromCharCode(65 + Math.floor(hash(i, Math.floor(tt * 12)) * 26));
    g.fillStyle = css(ok ? '#7c2c26' : '#3a3632', ok ? 1 : 0.75); g.fillText(ch, 676 + i * 43, 320); }
  person(g, 560, 1015, 1.15, { who: 'coder', reachR: joy > 0 ? undefined : [806, 640 + 30 * Math.sin(tt * 3)], armR: [lerp(0.6, -1.0, joy), lerp(0.2, -1.5, joy)], armL: [lerp(1.74, 4.2, joy), lerp(1.64, 4.6, joy)],
    tilt: lerp(0.06, -0.06, joy), look: [0.9, lerp(-0.1, -0.8, joy)], brow: joy, smile: lerp(0.1, 1, joy), mouth: joy * 0.6 * (1 - seg(tt, CRACK + 2.4, CRACK + 3)), bob: -10 * Math.sin(Math.PI * seg(tt, CRACK + 0.3, CRACK + 0.7)), blink: blinkAt(tt, 2) });
  person(g, 1700, 1015, 1.12, { who: 'boffin', flip: true, armR: [0.5, -0.4], armL: [1.74, 1.64], tilt: lerp(0.1, -0.05, joy), look: [0.8, lerp(0.6, -0.6, joy)], brow: joy * 0.8, smile: lerp(0, 0.9, joy), blink: blinkAt(tt, 5) });
  if (done > 0) sparks(g, 1130, 300, 70, tt, 8, css('#ffe9a8'), 4, seg(tt, CRACK, CRACK + 0.3) * (1 - seg(tt, CRACK + 1.6, CRACK + 2.4)));
  g.restore();
  motes(g, t, 22, 5, [600, 150, 900, 500], '#fff2d4', 0.3);
}, { in: { type: 'dissolve', dur: 0.6 } });

// ---------- 3. The North Atlantic in a gale. Freighters in line, an escort on the flank, and something watching from the water. ----------
shot('convoy', CUE.convoy, CUE.east, () => {
  const r = RNG(303), sky = [[0, '#3f4a56'], [420, '#75818a'], [640, '#a9adaa']];
  const back = makePlate(-80, -60, 2240, 800, 1.2, g => {
    g.save(); g.translate(-80, -60); paintSky(g, 2240, 800, sky, r, { n: 1500, var: 8 }); g.restore();
    cumulus(g, 380, 250, 760, 190, GREY_CLOUD, r, { n: 8, front: 0 }); cumulus(g, 1500, 180, 820, 170, GREY_CLOUD, r, { n: 8 }); cumulus(g, 2000, 420, 420, 90, GREY_CLOUD, r, { n: 5 });
    hazeBand(g, -80, 2160, 600, 60, '#c9ccc6', 0.3, r); paperOver(g, 2240, 800, 0.3);
  });
  return { back };
}, (g, local, t, S) => {
  const tt = on2(t), D = CUE.east - CUE.convoy, u = local / D, k = tt - CUE.convoy;
  g.save(); cam(g, lerp(920, 1000, u), 540 + 10 * Math.sin(t * 0.9), 1.06);
  plateDraw(g, S.back);
  const sea = ['#6f8088', '#5a6c76', '#485a66', '#3a4c58', '#2e3e4a', '#23323e'], ys = [600, 660, 730, 810, 900, 1000], amp = [6, 10, 16, 24, 34, 46], wl = [260, 230, 210, 190, 180, 170];
  const band = i => wave(g, tt, ys[i], amp[i], wl[i], sea[i], '#c9d6d8', i * 2.3, 1.1);
  const ride = (x, i, dy = 0) => [waveY(x, tt, ys[i], amp[i], wl[i], i * 2.3, 1.1) + dy, 0.035 * amp[i] / 10 * Math.cos(x / wl[i] + tt * 1.1 + i * 2.3)];
  band(0);
  for (const x0 of [300, 760, 1240, 1700]) { const x = x0 + k * 6, [y, ro] = ride(x, 0, 2); destroyer(g, x, y, 0.2, ro); }
  band(1);
  { const x = 1500 + k * 12, [y, ro] = ride(x, 1, 6); steamship(g, x, y, 0.42, ro * 1.2, tt); }
  band(2);
  { const x = 700 + k * 16, [y, ro] = ride(x, 2, 10); steamship(g, x, y, 0.62, ro * 1.4, tt); }
  band(3);
  { const x = 1300 + k * 24, [y, ro] = ride(x, 3, 12); destroyer(g, x, y, 1.0, ro * 1.5); }
  band(4);
  // the periscope: up, a look, and under again
  const up = kf(tt, [[CUE.convoy + 1.2, 0], [CUE.convoy + 2.0, 1, E.out2], [CUE.convoy + 5.2, 1], [CUE.convoy + 6.0, 0, E.in2]]), px = 430 + k * 10, py = waveY(px, tt, ys[5], amp[5], wl[5], 5 * 2.3, 1.1) + 10;
  if (up > 0.02) { ink(g, [[px, py + 20], [px, py - 78 * up]], 9, { col: css('#1e242a'), t0: 0, t1: 0.05, min: 0.8 }); fillPts(g, rectP(px - 4, py - 78 * up - 12, px + 20, py - 78 * up + 2), css('#1e242a'));
    ink(g, [[px - 20, py + 2], [px - 110, py + 14]], 5, { col: css('#e6eef0'), a: 0.7 * up, t0: 0.1, t1: 0.8, min: 0.2 }); }
  band(5);
  g.restore();
  rain(g, t, 150, 9, 0.5);
}, { in: { type: 'dissolve', dur: 0.6 } });

// ---------- 4. Stalingrad in the snow. Soldiers come through the ruins; a red flag goes up on the rubble. ----------
shot('east', CUE.east, CUE.factory, () => {
  const r = RNG(404), sky = [[0, '#7f8a98'], [500, '#bcc2c8'], [780, '#dedad2']];
  const back = makePlate(-80, -60, 2240, 1200, 1.25, g => {
    g.save(); g.translate(-80, -60); paintSky(g, 2240, 1060, sky, r, { n: 1500, var: 6 }); g.restore();
    for (let i = 0; i < 9; i++) ruin(g, r, -60 + i * 250 + r() * 60, 800, 170 + r() * 90, 260 + r() * 200, '#a9adb4');
    hazeBand(g, -80, 2160, 760, 80, '#e6e6e2', 0.4, r);
    for (const [x, w, h] of [[-40, 330, 520], [420, 240, 380], [1560, 300, 460], [1900, 280, 560]]) ruin(g, r, x, 850, w, h, '#6f6a68');
    const ground = [[-80, 1140]]; for (let x = -80; x <= 2160; x += 20) ground.push([x, 850 - 16 * Math.sin(x / 210) - 70 * Math.exp(-Math.pow((x - 1320) / 190, 2))]); ground.push([2160, 1140]);
    paintRegion(g, ground, '#e9edf0', r, { size: 18, dens: 2, stretch: 3, a: 0.3, colAt: (x, y, rr) => jit(stopsAt([[760, '#f6f8f8'], [950, '#dde4ea'], [1140, '#b9c6d2']], y), rr, 6) });
    for (let i = 0; i < 40; i++) { const x = 1120 + r() * 400, y = 800 + r() * 70; fillPts(g, rough(rectP(x, y, x + 20 + r() * 40, y + 10 + r() * 16), 3, i, 6), css(jit('#5f5a58', r, 16), 0.9)); }
    for (let i = 0; i < 5; i++) ink(g, [[200 + i * 420 + r() * 80, 900 + r() * 160], [320 + i * 420 + r() * 80, 890 + r() * 160]], 4, { col: css('#9aa8b6'), a: 0.5, t0: 0.5, t1: 0.5, min: 0.2, seed: i });
    paperOver(g, 2240, 1200, 0.3);
  });
  return { back };
}, (g, local, t, S) => {
  const tt = on2(t), D = CUE.factory - CUE.east, u = local / D, turn = CUE['east-say2'] + 1.6, up = E.out2(seg(tt, turn, turn + 1.6)), cheer = E.out3(seg(tt, turn + 1.2, turn + 1.7));
  g.save(); cam(g, lerp(900, 1040, E.io2(u)), lerp(560, 520, E.io2(u)), lerp(1.0, 1.1, E.io2(u)));
  plateDraw(g, S.back);
  snow(g, t, 60, 3, 0.6);
  flag(g, 1392, 772, 360, tt, '#b8322c', '#822220', 1, Math.max(0.02, up));
  person(g, 1320, 776, 0.82, { who: 'soviet', reachR: [1392, 600], armL: [1.9, 1.7], look: [0.6, -0.8], brow: 0.3, smile: 0.2 + 0.6 * up, blink: blinkAt(tt, 2) });
  for (const [i, x1] of [[0, 760], [1, 520], [2, 300]]) { const a = seg(tt, CUE.east + 0.3, CUE.east + 6.5 - i * 0.4), w = a < 1 ? walk(tt + i * 0.3) : { stride: 0, bob: 0 };
    person(g, lerp(-160 - i * 150, x1, a), 1020 + i * 22, 1.0 + i * 0.06, Object.assign({ who: 'soviet', look: [0.9, -0.5 * cheer], armR: cheer > 0 ? [lerp(1.4, -1.2, cheer), lerp(1.5, -1.5, cheer)] : undefined, smile: 0.1 + 0.8 * cheer, mouth: cheer * 0.5, brow: cheer, blink: blinkAt(tt, 6 + i) }, w)); }
  g.restore();
  snow(g, t, 120, 11, 0.9);
}, { in: { type: 'dissolve', dur: 0.8 } });

// ---------- 5. The factory floor. Aircraft roll down the line one after another, and the count climbs. ----------
shot('factory', CUE.factory, CUE.midway, () => {
  const back = roomPlate(505, { wall: '#c9b48a', wallCols: ['#c9b48a', '#d6c39a', '#b9a47a'], wains: '#8a7a5c', floor: '#7a7468', floorCols: ['#7a7468', '#8a8478', '#6a655a'], floorY: 880,
    win: { x: 1180, y: 110, w: 620, h: 360, sky: [[0, '#8fc0de'], [360, '#e6ecd8']], frame: '#6a6458' },
    extra: (g, r) => { for (let i = 0; i < 6; i++) { ink(g, [[-40 + i * 400, -40], [-40 + i * 400, 880]], 14, { col: css('#5a5a58'), a: 0.8, t0: 0, t1: 0, min: 0.9, seed: i }); ink(g, [[-40 + i * 400, 90], [360 + i * 400, -30]], 8, { col: css('#5a5a58'), a: 0.7, t0: 0, t1: 0, min: 0.9, seed: 9 + i }); }
      ink(g, [[-80, 96], [2000, 96]], 12, { col: css('#4a4a48'), t0: 0, t1: 0, min: 0.9 });
      for (let i = 0; i < 4; i++) { const x = 250 + i * 300; ink(g, [[x, 96], [x, 210]], 3, { col: css('#2c2a28'), t0: 0, t1: 0, min: 0.9 }); fillPts(g, [[x - 40, 250], [x, 205], [x + 40, 250]], css('#4d5a48')); fillPts(g, ring(x, 254, 14, 9), css('#fff2c4')); }
      slab(g, -80, 850, 2000, 884, '#5a564e', '#3e3b36', { sw: 6, seed: 12 }); } });
  return { back };
}, (g, local, t, S) => {
  const tt = on2(t), D = CUE.midway - CUE.factory, u = local / D, k = t - CUE.factory;
  g.save(); cam(g, lerp(930, 990, E.io2(u)), 540, lerp(1.0, 1.06, E.io2(u)));
  plateDraw(g, S.back);
  person(g, 1560, 880, 0.8, { who: 'worker', flip: true, col: { coat: '#6a7a5a', coatSh: '#4a5840', trousers: '#6a7a5a', trSh: '#4a5840', hatCol: '#d9a441', hatSh: '#a87a2c' }, armR: [0.3, -0.6 + 0.3 * Math.sin(tt * 6)], look: [0.8, 0], blink: blinkAt(tt, 4) });
  for (let i = 0; i < 4; i++) { const x = ((i * 760 + k * 150) % 3040) - 420; fighter(g, x, 770, 1.35, 0, tt, { still: true, wheels: true, col: i % 2 ? '#8a947a' : '#7d8a70', sh: '#5a6450' }); }
  const hit = Math.floor(tt * 6) % 3 === 0, near = ((k * 150 + 380) % 760) / 760;
  person(g, 430, 1020, 1.2, { who: 'worker', reachR: [560, 690 + (hit ? 6 : 0)], armL: [1.9, 1.2], tilt: 0.05, look: [0.8, -0.5], smile: 0.5, blink: blinkAt(tt, 1) });
  if (near > 0.15 && near < 0.85) sparks(g, 566, 684, 34, tt, 7, css('#ffe9a8'), 3, 0.9);
  g.restore();
  const say = CUE['factory-say1'], n = Math.round(300000 * E.io2(seg(t, say + 2.2, say + 6.2)) / 100) * 100, a = seg(t, say + 1.8, say + 2.4) * (1 - seg(t, CUE.midway - 0.9, CUE.midway - 0.4));
  caption(g, n.toLocaleString('en-US'), { x: 1760, y: 150, align: 'right', size: 96, weight: 600, a }); caption(g, 'aircraft', { x: 1760, y: 194, align: 'right', size: 32, italic: true, a: a * 0.92 });
}, { in: { type: 'dissolve', dur: 0.6 } });
