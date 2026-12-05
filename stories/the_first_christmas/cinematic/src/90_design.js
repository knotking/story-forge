// ---------- design sheet (python3 -m storyforge cine the_first_christmas design, or open the page with ?design=1) ----------
window.renderDesign = function () {
  const g = CTX; g.setTransform(SC, 0, 0, SC, 0, 0);
  g.fillStyle = '#e9e1cf'; g.fillRect(0, 0, W, H);
  const label = (x, y, name, note) => { g.fillStyle = css(P.ink); g.font = '600 24px Georgia, "Times New Roman", serif'; g.textAlign = 'center'; g.fillText(name, x, y); if (note) { g.font = '16px Georgia, "Times New Roman", serif'; g.fillStyle = css(P.ink, 0.7); g.fillText(note, x, y + 22); } };
  g.fillStyle = css(P.ink); g.font = '600 40px Georgia, "Times New Roman", serif'; g.textAlign = 'left'; g.fillText(B.title + ': the cast', 60, 58);
  const cast = [['monk', 'The storyteller', 'an old monk; invented'], ['mary', 'Mary', 'blue robe, white veil'], ['joseph', 'Joseph', 'carpenter; staff'], ['herald', 'The herald', 'reads the order'], ['innkeeper', 'The innkeeper', 'no room'],
    ['shepherdOld', 'Old shepherd', 'crook'], ['shepherd', 'Shepherd', ''], ['shepherdBoy', 'Shepherd boy', 'carries a lamb'], ['wise1', 'Wise man', 'gold'], ['wise2', 'Wise man', 'frankincense'], ['wise3', 'Wise man', 'myrrh'],
    ['woman1', 'Townswoman', ''], ['man1', 'Townsman', ''], ['man2', 'Traveller', ''], ['mother', 'Mother', 'today'], ['girl', 'Girl', 'today'], ['father', 'Father', 'today']];
  cast.forEach(([w, nm, note], i) => { const x = 100 + (i % 11) * 172, y = i < 11 ? 300 : 580; person(g, x, y, w === 'shepherdBoy' || w === 'girl' ? 0.36 : 0.46, { who: w, look: [0.2, 0], smile: 0.5 }); label(x, y + 30, nm, note); });
  // poses, the angel, the child, animals and things
  person(g, 1180, 580, 0.46, { who: 'mary', sit: 'kneel', smile: 0.6 }); label(1180, 610, 'kneeling', '');
  person(g, 1330, 580, 0.46, { who: 'wise1', sit: 'kneel', flip: true }); label(1330, 610, 'kneeling', '');
  person(g, 1470, 580, 0.46, { who: 'shepherdOld', sit: 'floor' }); label(1470, 610, 'sitting', '');
  person(g, 1610, 580, 0.46, { who: 'mary', shut: true, smile: 0.7 }); label(1610, 610, 'at peace', '');
  person(g, 1760, 580, 0.46, { who: 'mary', brow: 0.9, mouth: 0.4, worry: 0.5 }); label(1760, 610, 'startled', '');
  angel(g, 190, 960, 0.6, 0, { who: 'gabriel' }); label(190, 1000, 'Gabriel', 'a figure of light'); angel(g, 440, 960, 0.44, 1, { who: 'angel2', armL: [3.7, 4.4], armR: [-0.6, -1.3], mouth: 0.5 }); angel(g, 600, 960, 0.4, 2, { who: 'angel3', shut: true }); label(520, 1000, 'the host', 'singing');
  manger(g, 800, 960, 0.8); babe(g, 796, 960 - 136 * 0.8, 0.74, { glow: 0.8 }); label(800, 1000, 'The child', 'swaddled, in the manger');
  donkey(g, 1000, 960, 0.5, 0, { blanket: '#b8473c' }); label(1020, 1000, 'Donkey', ''); ox(g, 1210, 960, 0.48, 0, {}); label(1230, 1000, 'Ox', '');
  sheep(g, 1400, 960, 0.6, 0, {}); sheep(g, 1480, 960, 0.5, 0, { lie: true, seed: 3 }); label(1440, 1000, 'Sheep', '');
  camel(g, 1640, 960, 0.4, 0, { cloth: '#7a2a3a', rider: (x, y, s) => person(g, x, y, s, { who: 'wise1', sit: 'chair' }) }); label(1650, 1000, 'Camel', '');
  for (let i = 0; i < 3; i++) gift(g, i, 1790 + i * 44, 900, 0.7, 0); label(1834, 930, 'the gifts', '');
  g.fillStyle = '#1a2250'; g.fillRect(1760, 650, 130, 170); greatStar(g, 1825, 720, 14, 0, 1); label(1825, 846, 'the star', '');
  finish(g, DUR / 2);
  return document.getElementById('c').toDataURL('image/png');
};
