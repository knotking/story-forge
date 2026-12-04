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
  const cast = [['krishna', 'Krishna', 'Friend, driver, teacher'], ['arjuna', 'Arjuna', 'The archer'], ['yudhi', 'Yudhishthira', 'Eldest Pandava'], ['bhima', 'Bhima', 'The strongest'], ['nakula', 'Nakula', 'Pandava twin'], ['sahadeva', 'Sahadeva', 'Pandava twin'],
    ['duryodhana', 'Duryodhana', 'The cousin'], ['bhishma', 'Bhishma', 'The grandfather'], ['drona', 'Drona', 'The teacher'], ['karna', 'Karna', 'The warrior'], ['king', 'Dhritarashtra', 'The blind king'], ['sanjaya', 'Sanjaya', 'The teller']];
  cast.forEach(([who, nm, note], i) => { const x = 190 + (i % 6) * 308, y = 500 + Math.floor(i / 6) * 480; person(g, x, y, 0.8, { who, look: [0.2, 0], smile: 0.5, blink: who === 'king' }); label(x, y + 44, nm, note); });
  finish(g, DUR / 2);
  return document.getElementById('c').toDataURL('image/png');
};
