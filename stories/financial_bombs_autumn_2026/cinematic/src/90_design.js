// ---------- design sheet (python3 -m storyforge cine financial_bombs_autumn_2026 design, or open the page with ?design=1) ----------
window.renderDesign = function () {
  const g = CTX; g.setTransform(SC, 0, 0, SC, 0, 0); g.fillStyle = '#e9e1cf'; g.fillRect(0, 0, W, H);
  const label = (x, y, name, note) => { caption(g, name, { x, y, size: 30, weight: 600, col: P.ink, edge: '#e9e1cf' }); caption(g, note, { x, y: y + 28, size: 19, col: '#5a4a3a', edge: '#e9e1cf' }); };
  caption(g, B.title + ': design sheet', { x: 70, y: 80, align: 'left', size: 46, weight: 600, col: P.ink, edge: '#e9e1cf' });
  mara(g, 190, 520, 1.05, { basket: true }); label(190, 560, 'Mara', 'A saver, with her basket');
  mara(g, 500, 520, 1.05, { basket: true, walk: 1.2, move: 1, wind: 0.8, look: [0.7, 0] }); label(500, 560, 'Mara', 'Walking the path');
  mara(g, 800, 520, 1.05, { basket: true, look: [0.8, -0.9], brow: 0.9, mouth: 0.7, worry: 0.6 }); label(800, 560, 'Mara', 'A shock lands');
  bombP(g, 1080, 500, 110, { label: 'RATES', t: 0.2 }); label(1080, 560, 'A shock', 'A bomb that never goes off');
  bombP(g, 1330, 500, 110, { label: 'NVIDIA', t: 0.6, sq: 0.9 }); label(1330, 560, 'A shock', 'Landing');
  cairnP(g, 1560, 510, 1.6); signP(g, 1740, 510, 1.5, '6 OCT'); label(1650, 560, 'The summit', 'Cairn and signpost');
  basketP(g, 330, 880, 1.25, { mode: 'cap' }); label(330, 1030, 'The index fund', 'Ten eggs far bigger than the rest');
  basketP(g, 760, 880, 1.25, { mode: 'cap', hl: 1 }); label(760, 1030, 'The ten largest', 'Lit');
  basketP(g, 1190, 880, 1.25, { mode: 'equal' }); label(1190, 1030, 'Equal-weight', 'Every egg the same');
  card(g, 1440, 720, [cDate('20 NOVEMBER'), cHead('The low'), cNum('6,910', 1, null, 100), cSub('a paper card')], {});
  finish(g, 50);
  return document.getElementById('c').toDataURL('image/png');
};
