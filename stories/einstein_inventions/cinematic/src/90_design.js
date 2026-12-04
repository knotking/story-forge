// ---------- design sheet (python3 -m storyforge cine einstein_inventions design, or open the page with ?design=1) ----------
window.renderDesign = function () {
  const g = CTX; g.setTransform(SC, 0, 0, SC, 0, 0); g.fillStyle = '#e9e1cf'; g.fillRect(0, 0, W, H);
  const label = (x, y, name, note) => { caption(g, name, { x, y, size: 32, weight: 600, col: P.ink, edge: '#e9e1cf' }); caption(g, note, { x, y: y + 30, size: 20, col: '#5a4a3a', edge: '#e9e1cf' }); };
  caption(g, B.title + ': design sheet', { x: 70, y: 80, align: 'left', size: 46, weight: 600, col: P.ink, edge: '#e9e1cf' });
  person(g, 170, 560, 0.85, { who: 'young' }); label(170, 600, 'Einstein, 1905', 'Patent clerk');
  person(g, 430, 560, 0.85, { who: 'mid', armR: [0.5, -0.6], smile: 1 }); label(430, 600, 'Einstein, 1930s', 'Greying, hair escaping');
  person(g, 690, 560, 0.85, { who: 'old', tilt: 0.12, look: [0.4, -1] }); label(690, 600, 'Einstein, later', 'White hair, cardigan');
  person(g, 950, 560, 0.85, { who: 'szilard' }); label(950, 600, 'Leo Szilard', 'Round glasses');
  person(g, 1210, 560, 0.85, { who: 'singer', smile: 1 }); label(1210, 600, 'The singer', 'Wears the hearing aid');
  maschinchen(g, 1610, 500, 1.1, 0.4, 0.6); label(1610, 600, 'The little machine', 'Discs, crank, gold leaves');
  biplane(g, 260, 800, 0.9, -0.06, 0.2); label(260, 1010, 'Cat’s-back wing', 'The hump is the point');
  gyro(g, 640, 840, 120, 0.3, 0.1); label(640, 1010, 'Gyrocompass', 'Card stays level');
  fridge(g, 960, 960, 0.62, 0.6, RNG(1)); label(960, 1010, 'Refrigerator', 'Flask and coil, no motor');
  boxCamera(g, 1260, 860, 0.36, 0.5); label(1260, 1010, 'Camera', 'Electric eye on top');
  blouseStand(g, 1540, 960, 0.62, 0); label(1540, 1010, 'The blouse', 'Side fastenings');
  violin(g, 1780, 860, 1.1, -0.4); label(1780, 1010, 'Violin', '');
  finish(g, 50);
  return document.getElementById('c').toDataURL('image/png');
};
