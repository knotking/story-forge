// ---------- design sheet (python3 -m storyforge cine story_of_yoga design, or open the page with ?design=1) ----------
window.renderDesign = function () {
  const g = CTX; g.setTransform(SC, 0, 0, SC, 0, 0); g.fillStyle = '#e9e1cf'; g.fillRect(0, 0, W, H);
  const lab = (x, y, name, note) => { caption(g, name, { x, y, size: 30, weight: 600, col: P.ink, edge: '#e9e1cf' }); caption(g, note, { x, y: y + 30, size: 20, col: '#5a4a3a', edge: '#e9e1cf' }); };
  caption(g, B.title + ': design sheet', { x: 70, y: 80, align: 'left', size: 46, weight: 600, col: P.ink, edge: '#e9e1cf' });
  fig(g, 200, 480, 0.9, POSE.lotus, { col: PAL.sage }); lab(200, 520, 'ऋषि', 'पद्मासन'); fig(g, 500, 480, 0.9, POSE.lotus, { col: PAL.pat, eyes: 'open' }); lab(500, 520, 'पतंजलि', '');
  fig(g, 800, 480, 0.85, POSE.tree, { col: modern(0) }); lab(800, 520, 'आज', 'वृक्षासन'); fig(g, 1160, 480, 0.85, POSE.warrior, { col: modern(1) }); lab(1160, 520, 'आज', 'वीरभद्रासन'); fig(g, 1560, 480, 0.85, POSE.reach, { col: modern(3) }); lab(1560, 520, 'आज', '');
  ['mountain', 'up', 'fold', 'plank', 'cobra', 'dog'].forEach((p, i) => { fig(g, 170 + i * 310, 960, 0.8, POSE[p], { col: PAL.nath }); lab(190 + i * 310, 1000, 'नाथ योगी', p); });
  finish(g, 50);
  return document.getElementById('c').toDataURL('image/png');
};
