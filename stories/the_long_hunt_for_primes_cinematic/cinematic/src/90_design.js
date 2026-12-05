// ---------- design sheet (python3 -m storyforge cine the_long_hunt_for_primes_cinematic design, or open the page with ?design=1) ----------
window.renderDesign = function () {
  const g = CTX; g.setTransform(SC, 0, 0, SC, 0, 0); g.fillStyle = '#e9e1cf'; g.fillRect(0, 0, W, H);
  const label = (x, y, name, note) => { caption(g, name, { x, y, size: 30, weight: 600, col: P.ink, edge: '#e9e1cf' }); caption(g, note, { x, y: y + 28, size: 19, col: '#5a4a3a', edge: '#e9e1cf' }); };
  caption(g, B.title + ': design sheet', { x: 70, y: 80, align: 'left', size: 46, weight: 600, col: P.ink, edge: '#e9e1cf' });
  const cast = [['euclid', 'Euclid', 'White robe'], ['erat', 'Eratosthenes', 'Ochre robe'], ['fermat', 'Fermat', 'Dark coat, long hair'], ['gauss', 'Gauss', 'Young, green coat'], ['riemann', 'Riemann', 'Glasses, dusk colours'],
    ['coder', 'The programmer, 1976', 'Not a real person'], ['prof', 'Agrawal', 'Grey jacket'], ['kayal', 'Kayal', 'Student'], ['saxena', 'Saxena', 'Student']];
  cast.forEach(([who, name, note], i) => { const x = 150 + (i % 5) * 330 + (i > 4 ? 160 : 0), y = i > 4 ? 990 : 520; person(g, x, y, 0.78, { who, smile: 0.6 }); label(x, y + 36, name, note); });
  padlock(g, 1740, 500, 0.9, 1); label(1740, 556, 'The lock', 'Shuts in 1976'); candle(g, 1740, 960, 0.2, 1); label(1740, 1026, 'The candle', '');
  finish(g, 50);
  return document.getElementById('c').toDataURL('image/png');
};
