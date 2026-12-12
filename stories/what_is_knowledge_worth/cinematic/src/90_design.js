// ---------- design sheet (python3 -m storyforge cine what_is_knowledge_worth design, or open the page with ?design=1) ----------
window.renderDesign = function () {
  const g = CTX; g.setTransform(SC, 0, 0, SC, 0, 0); g.fillStyle = '#e9e1cf'; g.fillRect(0, 0, W, H);
  const label = (x, y, name, note) => { caption(g, name, { x, y, size: 30, weight: 600, col: P.ink, edge: '#e9e1cf' }); caption(g, note, { x, y: y + 28, size: 19, col: '#5a4a3a', edge: '#e9e1cf' }); };
  caption(g, B.title + ' design sheet', { x: 70, y: 76, align: 'left', size: 44, weight: 600, col: P.ink, edge: '#e9e1cf' });
  [['seeker', 'The seeker', 'someone in between'], ['clerk', 'The finance clerk', 'explains the tool'], ['typeA', 'Type A', 'has all known knowledge'], ['typeZ', 'Type Z', 'has none, wants none'],
    ['traveler', 'The time traveler', 'coin and lantern'], ['editor', 'The editor', 'picks at random'], ['reviewer', 'The reviewer', 'coaches'], ['author', 'The author of a paper', 'is coached']]
    .forEach(([who, name, note], i) => { person(g, 150 + i * 232, 540, 0.82, { who, smile: 0.5, blink: who === 'typeZ', armR: who === 'seeker' ? [0.5, -0.6] : null, look: [0.2, 0] }); label(150 + i * 232, 582, name, note); });
  lantern(g, 170, 930, 1.3, 0.9); label(170, 985, 'The lantern', 'knowledge, drawn as light');
  coinStack(g, 400, 930, 6, 90, 3); coin(g, 500, 880, 34); label(440, 985, 'Coins', 'money');
  moneyMachine(g, 760, 932, 0.6, 1, 0.3); label(760, 985, 'The money machine', 'off when people step in');
  balance(g, 1100, 930, 0.7, 0.18, (x, y) => coinStack(g, x, y, 4, 40, 2), (x, y) => lantern(g, x, y, 0.45, 0.9)); label(1100, 985, 'The balance', 'title shot');
  robot(g, 1330, 930, 1.0, 0.2); label(1330, 985, 'A robot', 'a knowledge machine');
  apple(g, 1500, 890, 34, 0.1); label(1500, 985, 'The apple', '');
  sheet(g, 1650, 850, 112, 146, 0.05, 53, 3); infinity(g, 1650, 890, 30, 6, 1, KW.goldSh); label(1650, 985, 'A paper', 'each worth infinity');
  priceTag(g, 1810, 880, 1.1, -0.2); label(1810, 985, 'The price tag', 'put down');
  finish(g, 50);
  return document.getElementById('c').toDataURL('image/png');
};
