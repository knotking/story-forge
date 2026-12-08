// ---------- design sheet (python3 -m storyforge cine seven_survival_senses design, or open the page with ?design=1) ----------
window.renderDesign = function () {
  const g = CTX; g.setTransform(SC, 0, 0, SC, 0, 0); g.fillStyle = '#e9e1cf'; g.fillRect(0, 0, W, H);
  const label = (x, y, name, note) => { caption(g, name, { x, y, size: 30, weight: 600, col: P.ink, edge: '#e9e1cf' }); caption(g, note, { x, y: y + 28, size: 19, col: '#5a4a3a', edge: '#e9e1cf' }); };
  caption(g, B.title + ': design sheet', { x: 70, y: 80, align: 'left', size: 46, weight: 600, col: P.ink, edge: '#e9e1cf' });
  walker(g, 200, 540, 1.15, {}); label(200, 580, 'The walker', 'Standing');
  walker(g, 480, 540, 1.15, { reachL: [420, 250], eyes: 'closed', tilt: -0.12 }); label(480, 580, 'The walker', 'Listening');
  walker(g, 800, 540, 1.15, { reachL: [640, 330], reachR: [960, 330], lift: 1 }); label(800, 580, 'The walker', 'Balance');
  walker(g, 1100, 540, 1.15, { sit: 1, smile: 0.8 }); label(1100, 580, 'The walker', 'Sitting');
  walkerBack(g, 1380, 640, 1.15, { raise: 1 }); label(1380, 580, 'The walker', 'Taking the picture');
  FOLK.forEach((p, i) => { if (i !== 1) walker(g, 1560 + (i > 1 ? i - 1 : i) * 100, 400 + (i % 2) * 150, 0.6 * p.s, { pal: Object.assign({}, WK, FOLK[i].pal), hair: p.hair, beard: p.beard, bag: false }); }); label(1720, 580, 'Friends', 'At the fire');
  mouse(g, 200, 760, 1.6, { ear: 1 }); label(200, 800, 'The wood mouse', 'Alert'); bird(g, 520, 760, 1.4, {}); label(500, 800, 'The bird', 'Perched');
  shroom(g, 760, 760, 1.1, '#b08a5e', '#7d5e3c', false, 4); shroom(g, 920, 760, 1.1, '#d9453a', '#a52c2a', true, 5); label(840, 800, 'Mushrooms', 'The same, and the different one');
  for (let i = 0; i < 7; i++) medal(g, i, 180 + i * 150, 930, 58, 1, 0.3); label(1420, 920, 'The seven senses', SENSES.map(s => s.join(' ')).join(', '));
  backHead(g, 1150, 800, 0.8, 0); backHead(g, 1320, 800, 0.8, 1); backHead(g, 1490, 800, 0.8, 2); label(1700, 760, 'The audience', 'From behind');
  finish(g, 50);
  return document.getElementById('c').toDataURL('image/png');
};
