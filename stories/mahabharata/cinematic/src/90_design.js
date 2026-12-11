// ---------- design sheet (python3 -m storyforge cine mahabharata design, or open the page with ?design=1) ----------
window.renderDesign = function () {
  const g = CTX; g.setTransform(SC, 0, 0, SC, 0, 0);
  g.fillStyle = '#e9e1cf'; g.fillRect(0, 0, W, H);
  const label = (x, y, name, note) => { hi(g, name, x, y, 24, { weight: 600, col: P.ink, edge: false }); if (note) hi(g, note, x, y + 24, 17, { col: '#5a4a40', edge: false }); };
  hi(g, B.title + ': पात्र', 40, 56, 34, { weight: 700, col: P.ink, edge: false, align: 'left' });
  const row = (list, y, s, x0, dx) => list.forEach(([w, n, note, o], i) => { who(g, w, x0 + i * dx, y, s, Object.assign({ look: [0.2, 0], smile: 0.4 }, o)); label(x0 + i * dx, y + 30, n, note); });
  row([['yudhi', 'युधिष्ठिर', 'सबसे बड़े पांडव'], ['bhima', 'भीम', 'गदाधारी'], ['arjuna', 'अर्जुन', 'धनुर्धर'], ['nakula', 'नकुल'], ['sahadeva', 'सहदेव'], ['draupadi', 'द्रौपदी', 'पांचाली'], ['kunti', 'कुंती', 'पांडवों की माता'], ['krishnaK', 'कृष्ण', 'मित्र और सारथी'], ['abhimanyu', 'अभिमन्यु', 'अर्जुन के पुत्र', { }], ['vyasa', 'व्यास', 'कथा के रचयिता'], ['drupada', 'द्रुपद'], ['indra', 'इंद्र'], ['dharma', 'धर्मराज']], 330, 0.56, 90, 145);
  row([['dhritarashtra', 'धृतराष्ट्र', 'नेत्रहीन राजा'], ['gandhari', 'गांधारी', 'आँखों पर पट्टी'], ['pandu', 'पांडु', null, { col: { hat: 'mukut' } }], ['bhishma', 'भीष्म', 'पितामह'], ['drona', 'द्रोण', 'गुरु'], ['vidura', 'विदुर'], ['duryodhana', 'दुर्योधन', 'सबसे बड़े कौरव', { smile: -0.4, brow: -0.5 }], ['dushasana', 'दुःशासन', null, { smile: -0.2 }], ['kaurava', 'कौरव'], ['shakuni', 'शकुनि', 'मामा', { smile: 0.3, brow: -0.3 }], ['karna', 'कर्ण', 'अंगराज'], ['karnaY', 'कर्ण', 'रंगभूमि में']], 680, 0.56, 90, 145);
  row([['yudhiV', 'युधिष्ठिर', 'वनवास'], ['bhimaV', 'भीम', 'वनवास'], ['arjunaV', 'अर्जुन', 'वनवास'], ['nakulaV', 'नकुल', 'वनवास'], ['sahadevaV', 'सहदेव', 'वनवास'], ['draupadiV', 'द्रौपदी', 'वनवास'], ['arjunaB', 'अर्जुन', 'स्वयंवर में'], ['kanka', 'कंक', 'युधिष्ठिर'], ['ballava', 'बल्लव', 'भीम'], ['brihannala', 'बृहन्नला', 'अर्जुन'], ['granthika', 'ग्रंथिक', 'नकुल'], ['tantipala', 'तंतिपाल', 'सहदेव'], ['sairandhri', 'सैरंध्री', 'द्रौपदी']], 1010, 0.5, 80, 128);
  dog(g, 1760, 990, 0.62, 0, {}); label(1770, 1040, 'कुत्ता', 'अंतिम यात्रा का साथी');
  horse(g, 1810, 655, 0.42, 0, 0, {}); label(1820, 710, 'रथ का घोड़ा');
  finish(g, DUR / 2);
  return document.getElementById('c').toDataURL('image/png');
};
