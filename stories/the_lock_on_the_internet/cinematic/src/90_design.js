// ---------- design sheet (python3 -m storyforge cine the_lock_on_the_internet design, or open the page with ?design=1) ----------
window.renderDesign = function () {
  const g = CTX; g.setTransform(SC, 0, 0, SC, 0, 0); g.fillStyle = '#e9e1cf'; g.fillRect(0, 0, W, H);
  const label = (x, y, name, note) => { caption(g, name, { x, y, size: 30, weight: 600, col: P.ink, edge: '#e9e1cf' }); caption(g, note, { x, y: y + 28, size: 19, col: '#5a4a3a', edge: '#e9e1cf' }); };
  caption(g, B.title + ': design sheet', { x: 70, y: 80, align: 'left', size: 46, weight: 600, col: P.ink, edge: '#e9e1cf' });
  [['courier', 'The courier', 'Carries the key'], ['diffie', 'Diffie', '1976'], ['hellman', 'Hellman', '1976'], ['shor', 'Shor', '1994'], ['keeper', 'The keeper', 'Stores what he cannot read'], ['reader', 'The reader', 'Not a real person'], ['smith', 'The locksmith', 'Not a real person']]
    .forEach(([who, name, note], i) => { const x = 150 + (i % 4) * 330, y = i > 3 ? 990 : 520; person(g, x, y, 0.78, { who, smile: 0.6 }); label(x, y + 36, name, note); });
  padlock(g, 1560, 480, 0.9, 1, OLD); label(1560, 536, 'The old lock', 'RSA and its cousins'); padlock(g, 1780, 480, 0.9, 0, NEW); label(1780, 536, 'The new lock', 'Lattices');
  qmachine(g, 1660, 620, 0.5, 0.8); label(1660, 1010, 'The machine', 'Not built yet');
  finish(g, 50);
  return document.getElementById('c').toDataURL('image/png');
};
