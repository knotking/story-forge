// ---------- design sheet (python3 -m storyforge cine ramayana design, or open the page with ?design=1) ----------
window.renderDesign = function () {
  const g = CTX; g.setTransform(SC, 0, 0, SC, 0, 0);
  g.fillStyle = '#e9e1cf'; g.fillRect(0, 0, W, H);
  hi(g, 'रामायण · पात्र', 70, 56, 40, { align: 'left', weight: 600, col: P.ink, edge: false });
  const cast = [['rama', 'राम', 'Rama'], ['ramaV', 'राम (वन में)', 'in exile'], ['sita', 'सीता', 'Sita'], ['sitaV', 'सीता (वन में)', 'in exile'], ['lakshmana', 'लक्ष्मण', 'Lakshmana'], ['lakshmanaV', 'लक्ष्मण (वन में)', 'in exile'], ['bharata', 'भरत', 'Bharata'], ['shatrughna', 'शत्रुघ्न', 'Shatrughna'], ['dasharatha', 'दशरथ', 'Dasharatha'], ['kaushalya', 'कौशल्या', 'Kaushalya'],
    ['kaikeyi', 'कैकेयी', 'Kaikeyi'], ['sumitra', 'सुमित्रा', 'Sumitra'], ['manthara', 'मंथरा', 'Manthara'], ['janaka', 'जनक', 'Janaka'], ['vishwamitra', 'विश्वामित्र', 'Vishwamitra'], ['valmiki', 'वाल्मीकि', 'Valmiki'], ['guha', 'गुह', 'Guha'], ['luv', 'लव', 'Luv'], ['kush', 'कुश', 'Kush'], ['bharataV', 'भरत (तपस्वी)', 'at Nandigram'],
    ['hanuman', 'हनुमान', 'Hanuman'], ['sugrivaK', 'सुग्रीव', 'Sugriva'], ['bali', 'बाली', 'Vali'], ['angada', 'अंगद', 'Angada'], ['jambavan', 'जामवंत', 'Jambavan'], ['nala', 'नल', 'Nala'], ['nila', 'नील', 'Nila'], ['sushena', 'सुषेण', 'Sushena'], ['vanara', 'वानर', 'a vanara'], ['shurpanakha', 'शूर्पणखा', 'Shurpanakha'],
    ['ravana', 'रावण', 'Ravana'], ['sadhu', 'रावण (साधु वेश)', 'disguised'], ['mandodari', 'मंदोदरी', 'Mandodari'], ['vibhishana', 'विभीषण', 'Vibhishana'], ['kumbhakarna', 'कुंभकर्ण', 'Kumbhakarna'], ['meghnad', 'मेघनाद', 'Meghnad / Indrajit']];
  cast.forEach(([who, nm, note], i) => { const big = who === 'ravana', col = i % 10, row = Math.floor(i / 10), x = 110 + col * 189 + (i >= 31 ? 110 : 0) + (i >= 32 ? 60 : 0), y = 268 + row * 238;
    person(g, x, y, who === 'kumbhakarna' ? 0.44 : who === 'luv' || who === 'kush' ? 0.3 : 0.38, { who, look: [0.2, 0], smile: 0.5 });
    hi(g, nm, x, y + 30, 24, { weight: 600, col: P.ink, edge: false }); hi(g, note, x, y + 54, 17, { col: '#5a4a40', edge: false }); });
  gada(g, 1640, 975, 0.5, 0.2); bow(g, 1740, 870, 0.9, 0.1); jatayu(g, 1500, 900, 0.32, 0.6); deer(g, 1830, 980, 0.4, 0, {}); hi(g, 'जटायु', 1500, 1012, 24, { weight: 600, col: P.ink, edge: false }); hi(g, 'मारीच', 1840, 1012, 24, { weight: 600, col: P.ink, edge: false });
  finish(g, DUR / 2);
  return document.getElementById('c').toDataURL('image/png');
};
