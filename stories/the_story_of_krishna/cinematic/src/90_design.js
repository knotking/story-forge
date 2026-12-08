// ---------- design sheet (python3 -m storyforge cine the_story_of_krishna design, or open the page with ?design=1) ----------
window.renderDesign = function () {
  const g = CTX; g.setTransform(SC, 0, 0, SC, 0, 0);
  g.fillStyle = '#e9e1cf'; g.fillRect(0, 0, W, H);
  const label = (x, y, name, note) => { hi(g, name, x, y, 30, { weight: 600, col: P.ink, edge: false }); if (note) hi(g, note, x, y + 30, 20, { col: '#5a4a40', edge: false }); };
  hi(g, B.title + ': पात्र', 40, 70, 38, { weight: 700, col: P.ink, edge: false, align: 'left' });
  // Krishna at every age, on one ground line, so the design can be compared
  krishna(g, 'baby', 150, 440, 0.8, { awake: true }); label(150, 520, 'शिशु', 'जन्म की रात');
  krishna(g, 'T', 350, 480, 1.25, { look: [0.3, 0] }); label(350, 520, 'बालक', 'माखनचोर');
  fluting(g, 'B', 560, 480, 1.2, 0, {}); label(560, 520, 'ग्वाला', 'बाँसुरी');
  krishna(g, 'Y', 800, 480, 1.0, { look: [0.3, 0], armR: [0.4, -1.2] }); label(800, 520, 'किशोर', 'मथुरा');
  krishna(g, 'K', 1040, 480, 1.0, { look: [-0.3, 0] }); label(1040, 520, 'द्वारकाधीश', 'राजा और सारथी');
  const row1 = [['balaramaY', 'बलराम'], ['yashoda', 'यशोदा'], ['radha', 'राधा']];
  row1.forEach(([w, n], i) => { who(g, w, 1290 + i * 220, 480, 0.9, { look: [0.2, 0], smile: 0.5 }); label(1290 + i * 220, 520, n); });
  const row2 = [['kamsa', 'कंस'], ['devaki', 'देवकी'], ['vasudeva', 'वसुदेव'], ['sudama', 'सुदामा'], ['arjuna', 'अर्जुन'], ['wrestler', 'मल्ल'], ['cowherd', 'ग्वाला'], ['hunter', 'शिकारी']];
  row2.forEach(([w, n], i) => { who(g, w, 130 + i * 180, 990, 0.8, { look: [0.2, 0], smile: w === 'kamsa' ? -0.4 : 0.5, brow: w === 'kamsa' ? -0.5 : 0 }); label(130 + i * 180, 1030, n); });
  cow(g, 1580, 990, 0.55, 0, { patch: '#b88a62' }); peacock(g, 1840, 990, 0.5, 0, {}); naga(g, 1720, 880, 0.36, 0, { n: 5 }); label(1700, 1030, 'गाय, शेषनाग, मोर');
  finish(g, DUR / 2);
  return document.getElementById('c').toDataURL('image/png');
};
