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
  person(g, 220, 560, 0.9, { who: 'stan', smile: 0.6 }); label(220, 610, 'Stan Lee', 'The writer');
  person(g, 520, 560, 0.84, { who: 'jack', smile: 0.4 }); label(520, 610, 'Jack Kirby', 'The artist');
  person(g, 800, 560, 0.6, { who: 'child', smile: 0.8 }); label(800, 610, 'The reader', '');
  bigCover(g, 1500, 400, 380); label(1500, 740, 'The first issue', 'Plain lettering, five plain shapes');
  ['armor', 'thunder', 'giant', 'tiny', 'wings', 'man', 'archer', 'runner', 'caster'].forEach((k, i) => silo(g, 180 + i * 130, 980, 1.0, k, i === 2 ? '#2f5a34' : '#22202a'));
  label(700, 1030, 'The heroes: shapes only, never drawn in costume', '');
  finish(g, DUR / 2);
  return document.getElementById('c').toDataURL('image/png');
};
