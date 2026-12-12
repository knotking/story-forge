// ---------- design sheet (python3 -m storyforge cine calculus_vs_physics design) ----------
window.renderDesign = function () {
  const g = CTX; g.setTransform(SC, 0, 0, SC, 0, 0);
  g.fillStyle = '#e9e1cf'; g.fillRect(0, 0, W, H);
  const label = (x, y, name, note) => { tx(g, name, x, y, 24, { col: P.ink, weight: 600 }); if (note) tx(g, note, x, y + 24, 17, { col: '#5a4a40' }); };
  tx(g, 'Calculus vs Physics: design sheet', 60, 60, 40, { col: P.ink, weight: 600, align: 'left' });
  [['phys', 'kid'], ['calc', 'kid'], ['phys', 'grown'], ['calc', 'grown'], ['phys', 'old'], ['calc', 'old']].forEach(([w, a], i) => { leadP(g, w, a, 110 + i * 150, 470, 0.8, i === 3 ? HIPS : i === 2 ? CROSS : {}); label(110 + i * 150, 510, (w === 'phys' ? 'Physics' : 'Calculus'), a); });
  const cast = ['zeno', 'achilles', 'archimedes', 'galileo', 'kepler', 'newton', 'leibniz', 'euler', 'lagrange', 'berkeley', 'cauchy', 'weierstrass', 'fourier', 'maxwell', 'einstein', 'grossmann', 'schrodinger'];
  cast.forEach((w, i) => { const x = 1000 + (i % 6) * 152, y = 330 + Math.floor(i / 6) * 330; person(g, x, y, 0.55, { who: w }); label(x, y + 34, w); });
  tortoise(g, 130, 800, 0.8, 0, 0); label(130, 830, 'tortoise'); ghost(g, 300, 740, 1.2, 0, 'dx', 1); label(300, 830, 'ghost'); scroll(g, 450, 760, 1.2, -0.3); label(450, 830, 'the next problem');
  lectern(g, 660, 800, 0.7, [['PRINCIPIA', 30], ['1687', 26]]); label(660, 830, 'book');
  integralSign(g, 130, 950, 150, 1, P.ink); chalkFrac(g, 'ds', 'dt', 300, 940, 60, 1, { col: P.ink }); label(220, 1050, 'symbols');
  finish(g, DUR / 2);
  return document.getElementById('c').toDataURL('image/png');
};
