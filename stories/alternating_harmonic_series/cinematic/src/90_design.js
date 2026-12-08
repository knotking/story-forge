// ---------- design sheet (python3 -m storyforge cine alternating_harmonic_series design, or open the page with ?design=1) ----------
window.renderDesign = function () {
  const g = CTX; g.setTransform(SC, 0, 0, SC, 0, 0); g.fillStyle = '#e9e1cf'; g.fillRect(0, 0, W, H);
  const label = (x, y, name, nt) => { caption(g, name, { x, y, size: 30, weight: 600, col: P.ink, edge: '#e9e1cf' }); caption(g, nt, { x, y: y + 28, size: 19, col: '#5a4a3a', edge: '#e9e1cf' }); };
  caption(g, B.title + ': design sheet', { x: 70, y: 80, align: 'left', size: 46, weight: 600, col: P.ink, edge: '#e9e1cf' });
  frog(g, 200, 440, 1.7, { who: 'hob' }); label(220, 490, 'Hob', 'The brother: only ever hops forward');
  frog(g, 560, 440, 1.7, { who: 'hob', sq: 0.9 }); label(580, 490, 'Hob', 'Crouched to jump');
  frog(g, 1040, 330, 1.7, { who: 'hob', sq: -0.5, ext: 1, lean: -0.3, mouth: 0.5 }); label(960, 490, 'Hob', 'In the air');
  frog(g, 1420, 440, 1.7, { who: 'hob', puff: 1, look: [0.2, -0.9] }); label(1440, 490, 'Hob', 'Croaking');
  frog(g, 1760, 440, 1.7, { who: 'hob', flip: true, blink: true, tint: TOD.night.tint }); label(1740, 490, 'Hob', 'At night, eyes shut');
  frog(g, 200, 900, 1.7, { who: 'zig' }); label(220, 950, 'Zig', 'The sister: forward, then back');
  frog(g, 600, 900, 1.7, { who: 'zig', flip: true, look: [0.9, -0.6], smile: 0.9 }); label(580, 950, 'Zig', 'Turned to hop back');
  frog(g, 940, 900, 1.7, { who: 'zig', arm: 1, look: [0.2, -0.8], tint: TOD.dusk.tint }); label(960, 950, 'Zig', 'Reaching, at dusk');
  monster(g, 1330, 930, 0.62, { calm: 0 }); label(1330, 950, 'The monster', 'Anything we do not know well');
  monster(g, 1700, 930, 0.42, { calm: 1 }); label(1700, 950, 'The monster', 'Once the steps are shown');
  finish(g, 50);
  return document.getElementById('c').toDataURL('image/png');
};
