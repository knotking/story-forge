// ---------- design sheet for the planning step (python3 -m storyforge cine <story> design, or open the page with ?design=1) ----------
// Show each character and key object in its key poses on a flat painted card, with a name and a one-line note.
window.renderDesign = function () {
  const g = CTX; g.setTransform(SC, 0, 0, SC, 0, 0);
  g.fillStyle = '#e9e1cf'; g.fillRect(0, 0, W, H);
  const label = (x, y, name, note) => {
    g.fillStyle = css(P.ink); g.font = '600 34px Georgia, "Times New Roman", serif'; g.textAlign = 'center'; g.fillText(name, x, y);
    g.font = '22px Georgia, "Times New Roman", serif'; g.fillStyle = css(P.ink, 0.7); g.fillText(note, x, y + 32);
  };
  g.fillStyle = css(P.ink); g.font = '600 48px Georgia, "Times New Roman", serif'; g.textAlign = 'left'; g.fillText(B.title + ': design sheet', 70, 90);
  kite(g, 150, 250, 1.0, 0.2, 0); label(150, 420, 'Kite', 'Long ago');
  hotBalloon(g, 470, 300, 0.55, 0); label(470, 470, 'Balloon', '1783');
  glider(g, 850, 300, 0.9, 0, 0); label(850, 470, 'Glider', '1890s');
  flyer(g, 1300, 320, 0.75, 0, 0, true); label(1300, 470, 'Flyer', '1903');
  aircraft(g, 1720, 310, 0.75, 0, 0, { L: 170, F: 40, col: '#c9ced6', sh: '#8a909a', prop: true, wheels: true }); label(1720, 470, 'Monoplane', '1927');
  aircraft(g, 330, 720, 1.1, 0, 0, { L: 190, F: 50, col: '#d9dce0', sh: '#9a9ea6', stripe: '#a8382a', windows: 7, wingProps: 1, wheels: true }); label(330, 880, 'Airliner', '1930s');
  aircraft(g, 800, 720, 0.9, 0, 0, { L: 160, F: 36, col: '#f08a2a', sh: '#b85f1a', flame: 1 }); label(800, 880, 'Rocket plane', '1947');
  aircraft(g, 1260, 720, 0.95, 0, 0, { L: 210, F: 56, col: '#f4f4f0', sh: '#c2c2be', tail: '#2f5f9a', stripe: '#2f5f9a', windows: 26, jets: 2, sweep: 0.7, hump: true, wheels: true }); label(1260, 880, 'Jumbo jet', '1970');
  quad(g, 1620, 700, 0.8, 0, { box: true }); label(1620, 880, 'Drone', 'Today');
  marsCopter(g, 1820, 760, 0.8, 0, 0); label(1820, 880, 'Ingenuity', '2021');
  finish(g, DUR / 2);
  return document.getElementById('c').toDataURL('image/png');
};
