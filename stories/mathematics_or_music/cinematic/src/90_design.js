// ---------- design sheet (python3 -m storyforge cine mathematics_or_music design, or open the page with ?design=1) ----------
window.renderDesign = function () {
  const g = CTX; g.setTransform(SC, 0, 0, SC, 0, 0); g.fillStyle = '#e9e1cf'; g.fillRect(0, 0, W, H);
  const label = (x, y, name, note) => { caption(g, name, { x, y, size: 30, weight: 600, col: P.ink, edge: '#e9e1cf' }); caption(g, note, { x, y: y + 28, size: 19, col: '#5a4a3a', edge: '#e9e1cf' }); };
  caption(g, B.title + ' design sheet', { x: 70, y: 80, align: 'left', size: 46, weight: 600, col: P.ink, edge: '#e9e1cf' });
  person(g, 170, 500, 1.0, ASHA, { look: [0.6, 0] }); label(170, 540, 'Asha', 'Chalk and numbers');
  person(g, 420, 500, 1.0, ASHA, { back: true, reachR: [520, 260] }); label(420, 540, 'Asha', 'Writing, from behind');
  { const x = 700, y = 500, lp = [x + 6, y - 92]; const h = person(g, x, y, 1.0, NILO, { sit: 1, happy: true, mid: () => lute(g, lp[0], lp[1], 1.0, -0.5), reachL: lutePt(lp[0], lp[1], 1, -0.5, 0.12), reachR: lutePt(lp[0], lp[1], 1, -0.5, 0.62) }); label(x, 540, 'Nilo', 'Playing the gourd lute'); }
  person(g, 980, 500, 1.0, NILO, { mouth: 0.6, brow: 0.8, armR: [-0.9, -1.4] }); label(980, 540, 'Nilo', 'Standing');
  lute(g, 1180, 330, 1.1, -0.2); label(1260, 540, 'The gourd lute', 'Two strings');
  cradle(g, 1650, 500, 0.9, { awake: 1 }); label(1650, 540, 'The baby', 'Awake to the music');
  for (let i = 0; i < 7; i++) person(g, 130 + i * 170, 990, 0.72, FOLK[i], i === 1 ? { worry: 1, smile: -0.6, look: [-0.8, -0.3] } : { back: i > 4 });
  label(600, 1030, 'Villagers', 'Front, and from behind for the audience');
  for (let i = 0; i < 2; i++) person(g, 1330 + i * 130, 990, 0.62, KIDS[i * 2], { sit: 1 });
  cockatoo(g, 1640, 960, 1.0, { crest: 0 }); cockatoo(g, 1800, 960, 1.0, { crest: 1, bob: 1, lift: 1 }); label(1720, 1030, 'The cockatoo', 'Still, and on the beat');
  finish(g, 50);
  return document.getElementById('c').toDataURL('image/png');
};
