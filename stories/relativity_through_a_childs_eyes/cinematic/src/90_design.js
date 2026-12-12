// ---------- design sheet (python3 -m storyforge cine relativity_through_a_childs_eyes design, or open the page with ?design=1) ----------
window.renderDesign = function () {
  const g = CTX; g.setTransform(SC, 0, 0, SC, 0, 0); g.fillStyle = '#e9e1cf'; g.fillRect(0, 0, W, H);
  const label = (x, y, name, note) => { caption(g, name, { x, y, size: 30, weight: 600, col: P.ink, edge: '#e9e1cf' }); caption(g, note, { x, y: y + 28, size: 19, col: '#5a4a3a', edge: '#e9e1cf' }); };
  caption(g, TITLE[0] + ': design sheet', { x: 60, y: 70, align: 'left', size: 44, weight: 600, col: P.ink, edge: '#e9e1cf' });
  person(g, 150, 540, 1.0, { who: 'mira' }); label(150, 580, 'Mira, ten', 'Yellow jumper with a star');
  person(g, 400, 540, 1.0, { who: 'mira', armL: [Math.PI + 0.9, Math.PI + 1.2], armR: [-0.9, -1.2], smile: 1, mouth: 0.5, brow: 1, float: 0.5 }); label(400, 580, 'Mira: “I’ve got it!”', 'Arms up, bunches flying');
  person(g, 650, 540, 1.0, { who: 'mira', bob: 36, lean: 0.1, reachR: [740, 510], look: [1, 0.6], sway: -1 }); label(650, 580, 'Mira: crouch', 'Rolling the ball');
  person(g, 650 + 250, 540, 1.0, { who: 'mira', brow: -0.6, worry: 1, smile: -0.5, tilt: -0.12, look: [-0.5, -0.9] }); label(900, 580, 'Mira: puzzled', 'The frown before the idea');
  person(g, 1150, 540, 0.95, { who: 'old', armL: [1.3, 0.9], armR: [1.85, 2.25], smile: 0.9, look: [-0.6, 0] }); label(1150, 580, 'Einstein, imagined', 'White hair, cardigan (as in Einstein’s Inventions)');
  person(g, 1420, 540, 0.95, { who: 'teen', lean: 0.12, stride: 0.6, armL: [2.3, 1.4], armR: [0.8, -0.4], look: [0.8, -1] }); label(1420, 580, 'Einstein at sixteen', 'Dark curls, school jacket');
  person(g, 1700, 540, 0.95, { who: 'farmer', armR: [-0.5, -0.9], brow: 1, mouth: 0.5 }); label(1700, 580, 'The farmer', 'Straw hat, moustache');
  carriage(g, 60, 900, 0.56, 0.4, 'pano', (gg, w) => MIRA_IN(gg, w, 0, {})); label(270, 940, 'Mira’s carriage', 'One long window');
  carriage(g, 500, 900, 0.56, 0.4, 'lead'); label(710, 940, 'The front of the train', 'Red and cream');
  ball(g, 990, 860, 34, 0.5); const l = torch(g, 1090, 860, 1.3, -0.3); beam(g, l, [l[0] + 120, l[1] - 40], 10, 40, 0.8); label(1050, 940, 'Ball and torch', 'Her two experiments');
  alarmClock(g, 1250, 850, 40, 1.2); label(1250, 940, 'Alarm clock', 'One upstairs, one down');
  trampoline(g, 1560, 800, 200, 56, 28, (gg, pos) => { const c = pos(0, 0); ball(gg, c[0], c[1] - 18, 22, 0.5, { col: '#56679c', sh: '#36456e', rim: '#a9b8dc', stripe: '#c9d4ee' }); const p = pos(0.6, 0.6); marble(gg, p[0], p[1] - 8, 9, 0); });
  label(1560, 940, 'Trampoline', 'A picture of bent space'); telescope(g, 1840, 900, 0.7, -0.7); label(1830, 940, 'Telescope', '1919');
  finish(g, DUR / 2);
  return document.getElementById('c').toDataURL('image/png');
};
