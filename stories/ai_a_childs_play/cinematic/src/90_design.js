// ---------- design sheet (python3 -m storyforge cine ai_a_childs_play design, or open the page with ?design=1) ----------
window.renderDesign = function () {
  const g = CTX; g.setTransform(SC, 0, 0, SC, 0, 0); g.fillStyle = '#e9e1cf'; g.fillRect(0, 0, W, H);
  const label = (x, y, name, note) => { caption(g, name, { x, y, size: 30, weight: 600, col: P.ink, edge: '#e9e1cf' }); caption(g, note, { x, y: y + 28, size: 19, col: '#5a4a3a', edge: '#e9e1cf' }); };
  caption(g, B.title + ': design sheet', { x: 70, y: 80, align: 'left', size: 46, weight: 600, col: P.ink, edge: '#e9e1cf' });
  kid(g, 200, 500, 1.1, {}); label(200, 540, 'The child', 'Standing'); kid(g, 520, 500, 1.1, { sit: 1, mouth: 0.6, reachL: [440, 290], reachR: [600, 290] }); label(520, 540, 'The child', 'Sitting, delighted');
  robot(g, 880, 500, 1.0, { droop: 0.8, worry: 0.8, look: [0, 0.8], eyeCol: '#8fc4d4' }); label(880, 540, 'The robot', 'On test: aerial down'); robot(g, 1200, 500, 1.0, { eye: 'happy', glow: 1, reachL: [1110, 180] }); label(1200, 540, 'The robot', '“Let me try!”');
  robot(g, 1560, 500, 1.0, { sit: 1, eye: 'closed', droop: 0.9 }); label(1560, 540, 'The robot', 'Asleep');
  chi(g, 240, 960, 1.3, { perk: 1 }); label(240, 1000, 'The chihuahua', 'Ears up: thinking'); chi(g, 560, 960, 1.3, { bark: 1, flip: true }); label(560, 1000, 'The chihuahua', 'Barking');
  koala(g, 900, 850, 1.1, {}); label(900, 1000, 'The koala', 'Asleep'); mushroomP(g, 1270, 960, 0.42); label(1270, 1000, 'The mushroom', 'Giant');
  for (let i = 0; i < 4; i++) blockP(g, 1560 + i * 80, 900, 64, i, 0); ballP(g, 1600, 800, 40, 0.3); duckP(g, 1760, 830, 0.8); label(1680, 1000, 'Toys', '');
  finish(g, 50);
  return document.getElementById('c').toDataURL('image/png');
};
