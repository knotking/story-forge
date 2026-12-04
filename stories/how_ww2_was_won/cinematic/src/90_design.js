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
  [['coder', 'Codebreaker'], ['boffin', 'Mathematician'], ['worker', 'Factory worker'], ['soviet', 'Soviet soldier'], ['gi', 'American soldier'], ['officer', 'Allied officer'], ['envoy', 'Envoy']].forEach(([who, nm], i) => {
    person(g, 170 + i * 262, 560, 0.95, { who, look: [0.3, 0], smile: 0.4 }); label(170 + i * 262, 610, nm, ''); });
  fighter(g, 260, 800, 0.9, 0, 0, { wheels: true }); label(260, 930, 'Fighter', 'Generic single-engine');
  bombe(g, 760, 900, 0.5, 0.4, 1); label(760, 950, 'The machine', 'Rows of turning drums');
  landingCraft(g, 1180, 880, 1.0, 0.6, 0, true); label(1180, 950, 'Landing craft', 'Ramp drops at the bow');
  destroyer(g, 1620, 850, 0.8, 0); label(1620, 950, 'Warship', 'Escort and horizon fleet');
  poppy(g, 1850, 900, 190, 0.1, 3);
  finish(g, DUR / 2);
  return document.getElementById('c').toDataURL('image/png');
};
