/* Pose text in English, Hindi and Spanish, plus interface strings. */
window.YOGA_UI = {
  en: { guide: 'Play the guide', stop: 'Stop the guide', move: 'Show the movement', how: 'How to do it', ben: 'Benefits', hist: 'History', care: 'Take care',
    listen: 'Listen', poses: 'Poses', hold: 'Hold', sides: 'both sides', level: ['Gentle', 'Moderate', 'Strong'], drag: 'Drag to look around',
    groups: { stand: 'Standing', balance: 'Balance', floor: 'On hands and knees', back: 'Backbends', seat: 'Seated', rest: 'Inversion and rest' },
    breaths: n => n + ' slow breaths', minutes: '5 to 10 minutes',
    intro: (p, t) => `${p.rom}. ${t.name}. Move slowly, and let your breath lead.`,
    holdLine: h => `Stay here for ${h}. Let each breath be slow and even.`,
    sidesLine: 'Then release, and repeat on the other side.', outLine: 'When you are ready, come out slowly.',
    benLead: 'The benefits.', histLead: 'A little history.', careLead: 'Take care.',
    note: 'General guidance, not medical advice. Stay within a pain-free range, and check with a doctor or teacher if you are pregnant, injured or unwell.',
    noVoice: 'Spoken guidance is not available in this view. The full guide is written here.', noLang: 'This device has no voice for this language. The full guide is written here.',
    tagline: 'A calm, spoken guide to the sun salutation, 21 classic postures, hand mudras and breathing' },
  hi: { guide: 'मार्गदर्शन सुनें', stop: 'मार्गदर्शन रोकें', move: 'गति दिखाएँ', how: 'कैसे करें', ben: 'लाभ', hist: 'इतिहास', care: 'सावधानी',
    listen: 'सुनें', poses: 'आसन', hold: 'रुकें', sides: 'दोनों ओर', level: ['सरल', 'मध्यम', 'कठिन'], drag: 'घुमाकर देखने के लिए खींचें',
    groups: { stand: 'खड़े आसन', balance: 'संतुलन', floor: 'हाथों और घुटनों पर', back: 'पीछे झुकने वाले', seat: 'बैठे आसन', rest: 'उलटा आसन और विश्राम' },
    breaths: n => n + ' धीमी साँसें', minutes: '5 से 10 मिनट',
    intro: (p, t) => `${p.sa}। ${t.name}। धीरे-धीरे चलें, और साँस को राह दिखाने दें।`,
    holdLine: (h, n) => `यहाँ ${n ? n + ' धीमी साँसों' : h} तक रुकें। हर साँस धीमी और समान रहे।`,
    sidesLine: 'फिर छोड़ें, और दूसरी ओर से दोहराएँ।', outLine: 'जब तैयार हों, धीरे-धीरे बाहर आएँ।',
    benLead: 'इसके लाभ।', histLead: 'थोड़ा इतिहास।', careLead: 'सावधानी।',
    note: 'यह सामान्य मार्गदर्शन है, चिकित्सा सलाह नहीं। दर्द के बिना जितना हो उतना ही करें, और गर्भावस्था, चोट या बीमारी में डॉक्टर या शिक्षक से पूछ लें।',
    noVoice: 'इस दृश्य में आवाज़ उपलब्ध नहीं है। पूरा मार्गदर्शन यहाँ लिखा है।', noLang: 'इस उपकरण में इस भाषा की आवाज़ नहीं है। पूरा मार्गदर्शन यहाँ लिखा है।',
    tagline: 'सूर्य नमस्कार, 21 योगासन, हस्त मुद्राओं और प्राणायाम का शांत, बोलता मार्गदर्शन' },
  es: { guide: 'Escuchar la guía', stop: 'Detener la guía', move: 'Mostrar el movimiento', how: 'Cómo se hace', ben: 'Beneficios', hist: 'Historia', care: 'Con cuidado',
    listen: 'Escuchar', poses: 'Posturas', hold: 'Mantén', sides: 'ambos lados', level: ['Suave', 'Moderada', 'Intensa'], drag: 'Arrastra para mirar alrededor',
    groups: { stand: 'De pie', balance: 'Equilibrio', floor: 'Sobre manos y rodillas', back: 'Extensiones', seat: 'Sentadas', rest: 'Inversión y descanso' },
    breaths: n => n + ' respiraciones lentas', minutes: 'de 5 a 10 minutos',
    intro: (p, t) => `${p.rom}. ${t.name}. Muévete despacio y deja que la respiración te guíe.`,
    holdLine: h => `Quédate aquí durante ${h}. Que cada respiración sea lenta y pareja.`,
    sidesLine: 'Después suelta y repite hacia el otro lado.', outLine: 'Cuando quieras, sal de la postura lentamente.',
    benLead: 'Los beneficios.', histLead: 'Un poco de historia.', careLead: 'Con cuidado.',
    note: 'Orientación general, no consejo médico. Muévete sin dolor y consulta a un médico o profesor si estás embarazada, lesionado o enfermo.',
    noVoice: 'La guía hablada no está disponible en esta vista. La guía completa está escrita aquí.', noLang: 'Este dispositivo no tiene voz para este idioma. La guía completa está escrita aquí.',
    tagline: 'Una guía hablada y serena del saludo al sol, 21 posturas, mudras y respiración' }
};

window.YOGA_POSES = [
{ id:'tada', sa:'ताड़ासन', iast:'tāḍāsana', rom:'Tadasana', group:'stand', level:1, hold:5, t:{
 en:{ name:'Mountain Pose', how:['Stand with your feet together or hip-width apart, weight spread evenly across both feet.','Firm your thighs gently and lengthen your tailbone toward the floor.','Roll your shoulders back and down, arms resting by your sides with palms facing forward.','Lift the crown of your head toward the sky and soften your gaze.'],
  ben:'Improves posture and balance, wakes up the legs and core, and teaches the alignment that every other standing pose builds on.',
  hist:'Standing poses were rare in medieval hatha yoga texts. Tadasana became the foundation of standing practice in the twentieth century, through the Mysore school of Tirumalai Krishnamacharya and his students.',
  care:'If you feel dizzy or unsteady, stand with your feet wider or near a wall.' },
 hi:{ name:'पर्वत मुद्रा', how:['दोनों पैर मिलाकर या कूल्हों जितनी दूरी पर खड़े हों, और वज़न दोनों पैरों पर बराबर रखें।','जाँघों को हल्का कसें और रीढ़ के निचले सिरे को ज़मीन की ओर लंबा करें।','कंधों को पीछे और नीचे ले जाएँ, हाथ बगल में रहें और हथेलियाँ सामने की ओर हों।','सिर के शीर्ष को आकाश की ओर उठाएँ और दृष्टि को कोमल रखें।'],
  ben:'यह शरीर की मुद्रा और संतुलन सुधारता है, पैरों और पेट की मांसपेशियों को जगाता है, और वह सीध सिखाता है जिस पर हर खड़ा आसन टिका है।',
  hist:'मध्यकालीन हठयोग ग्रंथों में खड़े आसन कम मिलते हैं। बीसवीं सदी में तिरुमलाई कृष्णमाचार्य और उनके शिष्यों की मैसूर परंपरा से ताड़ासन खड़े आसनों की नींव बना।',
  care:'चक्कर या अस्थिरता लगे तो पैरों को थोड़ा खोल लें या दीवार के पास खड़े हों।' },
 es:{ name:'Postura de la Montaña', how:['Ponte de pie con los pies juntos o separados al ancho de las caderas, con el peso repartido por igual.','Activa suavemente los muslos y alarga el coxis hacia el suelo.','Lleva los hombros hacia atrás y hacia abajo, con los brazos a los lados y las palmas al frente.','Eleva la coronilla hacia el cielo y suaviza la mirada.'],
  ben:'Mejora la postura y el equilibrio, despierta las piernas y el abdomen, y enseña la alineación en la que se apoyan todas las posturas de pie.',
  hist:'Las posturas de pie eran raras en los textos medievales de hatha yoga. Tadasana se convirtió en la base de la práctica de pie en el siglo veinte, gracias a la escuela de Mysore de Tirumalai Krishnamacharya y sus alumnos.',
  care:'Si sientes mareo o inestabilidad, separa más los pies o colócate cerca de una pared.' } } },

{ id:'chair', sa:'उत्कटासन', iast:'utkaṭāsana', rom:'Utkatasana', group:'stand', level:2, hold:5, t:{
 en:{ name:'Chair Pose', how:['Stand in Mountain Pose with your feet together or hip-width apart.','Inhale and raise your arms overhead, alongside your ears.','Exhale, bend your knees and sink your hips back, as if sitting on a chair.','Keep your weight in your heels and your chest lifted.'],
  ben:'Strengthens the thighs, glutes and ankles, tones the core, and builds heat and stamina.',
  hist:'Utkata means fierce or powerful. The Gheranda Samhita describes an older Utkatasana as a deep squat on the heels; the chair-like shape practised today took form in the twentieth century.',
  care:'Go less deep if your knees complain, and keep the knees behind the toes.' },
 hi:{ name:'कुर्सी मुद्रा', how:['ताड़ासन में खड़े हों, पैर मिले हुए या कूल्हों जितनी दूरी पर।','साँस लेते हुए दोनों हाथ कानों के पास से ऊपर उठाएँ।','साँस छोड़ते हुए घुटने मोड़ें और कूल्हों को पीछे ले जाएँ, जैसे कुर्सी पर बैठ रहे हों।','वज़न एड़ियों पर रखें और छाती उठी रहे।'],
  ben:'यह जाँघों, नितंबों और टखनों को मज़बूत करता है, पेट को कसता है, और शरीर में ऊष्मा और सहनशक्ति बढ़ाता है।',
  hist:'उत्कट का अर्थ है उग्र या शक्तिशाली। घेरंड संहिता में उत्कटासन एड़ियों पर गहरी बैठक के रूप में मिलता है; आज का कुर्सी जैसा रूप बीसवीं सदी में बना।',
  care:'घुटनों में तकलीफ़ हो तो कम झुकें, और घुटनों को पंजों से आगे न जाने दें।' },
 es:{ name:'Postura de la Silla', how:['Ponte en la Postura de la Montaña, con los pies juntos o al ancho de las caderas.','Inhala y sube los brazos por encima de la cabeza, junto a las orejas.','Exhala, dobla las rodillas y lleva las caderas hacia atrás, como si te sentaras en una silla.','Mantén el peso en los talones y el pecho elevado.'],
  ben:'Fortalece los muslos, los glúteos y los tobillos, tonifica el abdomen y genera calor y resistencia.',
  hist:'Utkata significa feroz o poderoso. El Gheranda Samhita describe un Utkatasana más antiguo como una sentadilla profunda sobre los talones; la forma de silla que se practica hoy surgió en el siglo veinte.',
  care:'Baja menos si te molestan las rodillas y mantenlas detrás de los dedos de los pies.' } } },

{ id:'w1', sa:'वीरभद्रासन १', iast:'vīrabhadrāsana I', rom:'Virabhadrasana one', group:'stand', level:2, hold:5, sides:true, t:{
 en:{ name:'Warrior One', how:['From standing, step your right foot a long stride back and turn it slightly outward.','Bend your left knee until it stacks over the ankle.','Turn your hips and chest to face forward.','Inhale and sweep both arms overhead, lifting through the ribs.'],
  ben:'Strengthens the legs, opens the hips and chest, and builds steadiness and stamina.',
  hist:'Named after Virabhadra, the fierce warrior who, in Hindu legend, rose from a lock of Shiva\'s hair. The warrior poses themselves are modern, shaped in the twentieth-century Krishnamacharya tradition.',
  care:'Shorten your stance if the lower back pinches. Keep the front knee over the ankle, not past it.' },
 hi:{ name:'योद्धा मुद्रा एक', how:['खड़े होकर दायाँ पैर एक लंबा क़दम पीछे ले जाएँ और उसे थोड़ा बाहर घुमाएँ।','बायाँ घुटना तब तक मोड़ें जब तक वह टखने के ठीक ऊपर न आ जाए।','कूल्हों और छाती को सामने की ओर घुमाएँ।','साँस लेते हुए दोनों हाथ ऊपर उठाएँ और पसलियों से ऊपर की ओर खिंचें।'],
  ben:'यह पैरों को मज़बूत करता है, कूल्हों और छाती को खोलता है, और स्थिरता और सहनशक्ति देता है।',
  hist:'इसका नाम वीरभद्र पर है, वह पराक्रमी योद्धा जो कथा के अनुसार शिव की जटा से प्रकट हुआ। ये आसन स्वयं आधुनिक हैं और बीसवीं सदी की कृष्णमाचार्य परंपरा में ढले।',
  care:'कमर में चुभन हो तो क़दम छोटा करें। आगे का घुटना टखने के ऊपर रहे, उससे आगे नहीं।' },
 es:{ name:'Guerrero Uno', how:['Desde de pie, da un paso largo hacia atrás con el pie derecho y gíralo un poco hacia fuera.','Dobla la rodilla izquierda hasta que quede sobre el tobillo.','Gira las caderas y el pecho hacia el frente.','Inhala y eleva ambos brazos por encima de la cabeza, alargando las costillas.'],
  ben:'Fortalece las piernas, abre las caderas y el pecho, y desarrolla estabilidad y resistencia.',
  hist:'Lleva el nombre de Virabhadra, el feroz guerrero que, según la leyenda hindú, surgió de un mechón del cabello de Shiva. Las posturas del guerrero son modernas y tomaron forma en la tradición de Krishnamacharya en el siglo veinte.',
  care:'Acorta el paso si notas presión en la zona lumbar. La rodilla delantera queda sobre el tobillo, sin sobrepasarlo.' } } },

{ id:'w2', sa:'वीरभद्रासन २', iast:'vīrabhadrāsana II', rom:'Virabhadrasana two', group:'stand', level:2, hold:5, sides:true, t:{
 en:{ name:'Warrior Two', how:['Stand with your feet wide apart. Turn your left foot out and your right foot slightly in.','Stretch your arms out to the sides at shoulder height, palms down.','Bend your left knee over the ankle, keeping your torso upright.','Turn your head and gaze over your left fingertips.'],
  ben:'Builds strength in the legs and shoulders, opens the hips, and trains calm concentration.',
  hist:'The second form of Virabhadra\'s pose is said to show the warrior sighting his opponent. It became a signature of modern yoga through the teaching of B. K. S. Iyengar and Pattabhi Jois.',
  care:'Keep the bent knee pointing over the second toe so it does not fall inward.' },
 hi:{ name:'योद्धा मुद्रा दो', how:['पैरों को चौड़ा खोलकर खड़े हों। बायाँ पंजा बाहर और दायाँ थोड़ा भीतर घुमाएँ।','दोनों हाथ कंधों की ऊँचाई पर बगल में फैलाएँ, हथेलियाँ नीचे की ओर।','धड़ सीधा रखते हुए बायाँ घुटना टखने के ऊपर तक मोड़ें।','सिर घुमाकर बाएँ हाथ की उँगलियों के पार देखें।'],
  ben:'यह पैरों और कंधों में ताक़त बढ़ाता है, कूल्हों को खोलता है, और शांत एकाग्रता सिखाता है।',
  hist:'वीरभद्रासन का दूसरा रूप उस क्षण को दर्शाता माना जाता है जब योद्धा अपने प्रतिद्वंद्वी पर दृष्टि साधता है। बी. के. एस. अयंगर और पट्टाभि जोइस की शिक्षा से यह आधुनिक योग की पहचान बना।',
  care:'मुड़ा हुआ घुटना पैर की दूसरी उँगली की सीध में रहे, भीतर की ओर न गिरे।' },
 es:{ name:'Guerrero Dos', how:['Ponte de pie con las piernas bien separadas. Gira el pie izquierdo hacia fuera y el derecho un poco hacia dentro.','Extiende los brazos a los lados a la altura de los hombros, con las palmas hacia abajo.','Dobla la rodilla izquierda sobre el tobillo, con el torso erguido.','Gira la cabeza y mira más allá de los dedos de tu mano izquierda.'],
  ben:'Da fuerza a las piernas y los hombros, abre las caderas y entrena una concentración serena.',
  hist:'Se dice que la segunda forma de la postura de Virabhadra muestra al guerrero fijando la vista en su oponente. Se volvió un emblema del yoga moderno gracias a la enseñanza de B. K. S. Iyengar y Pattabhi Jois.',
  care:'Mantén la rodilla doblada en línea con el segundo dedo del pie para que no caiga hacia dentro.' } } },

{ id:'tri', sa:'त्रिकोणासन', iast:'trikoṇāsana', rom:'Trikonasana', group:'stand', level:2, hold:5, sides:true, t:{
 en:{ name:'Triangle Pose', how:['Stand with your feet wide apart. Turn your left foot out and your right foot slightly in.','Stretch your arms out at shoulder height.','Reach to the left, then lower your left hand to your shin, your ankle or a block.','Raise your right arm straight up and open your chest toward the sky.'],
  ben:'Stretches the hamstrings, hips and side body, strengthens the legs, and opens the chest.',
  hist:'Trikonasana first appears in print in the twentieth century, in Krishnamacharya\'s Yoga Makaranda of 1934, and it is central to Iyengar yoga.',
  care:'Do not lock the front knee. Rest the hand higher on the leg rather than rounding the spine.' },
 hi:{ name:'त्रिकोण मुद्रा', how:['पैरों को चौड़ा खोलकर खड़े हों। बायाँ पंजा बाहर और दायाँ थोड़ा भीतर घुमाएँ।','दोनों हाथ कंधों की ऊँचाई पर फैलाएँ।','बाईं ओर खिंचें, फिर बायाँ हाथ पिंडली, टखने या किसी ब्लॉक पर टिकाएँ।','दायाँ हाथ सीधा ऊपर उठाएँ और छाती को आकाश की ओर खोलें।'],
  ben:'यह जाँघों के पिछले हिस्से, कूल्हों और बगल को खींचता है, पैरों को मज़बूत करता है, और छाती खोलता है।',
  hist:'त्रिकोणासन का पहला लिखित वर्णन बीसवीं सदी में, कृष्णमाचार्य की 1934 की पुस्तक योग मकरंद में मिलता है। अयंगर योग में इसका केंद्रीय स्थान है।',
  care:'आगे के घुटने को अकड़ाएँ नहीं। रीढ़ गोल करने के बजाय हाथ को पैर पर ऊँचा टिकाएँ।' },
 es:{ name:'Postura del Triángulo', how:['Ponte de pie con las piernas bien separadas. Gira el pie izquierdo hacia fuera y el derecho un poco hacia dentro.','Extiende los brazos a la altura de los hombros.','Estírate hacia la izquierda y baja la mano izquierda a la espinilla, al tobillo o a un bloque.','Sube el brazo derecho en vertical y abre el pecho hacia el cielo.'],
  ben:'Estira los isquiotibiales, las caderas y el costado, fortalece las piernas y abre el pecho.',
  hist:'Trikonasana aparece por primera vez en un texto en el siglo veinte, en el Yoga Makaranda de Krishnamacharya, de 1934, y es central en el yoga Iyengar.',
  care:'No bloquees la rodilla delantera. Apoya la mano más arriba en la pierna antes que redondear la columna.' } } },

{ id:'utt', sa:'उत्तानासन', iast:'uttānāsana', rom:'Uttanasana', group:'stand', level:1, hold:5, t:{
 en:{ name:'Standing Forward Fold', how:['Stand in Mountain Pose with your hands on your hips.','Exhale and fold forward from the hips, keeping your spine long.','Let your hands come to the floor, or hold your shins.','Relax your neck and let the crown of your head hang heavy.'],
  ben:'Stretches the hamstrings, calves and back, and calms the nervous system.',
  hist:'Uttana means intense stretch. This fold is part of Surya Namaskar, the sun salutation, which became popular in India in the early twentieth century.',
  care:'Bend your knees generously if your hamstrings or lower back are tight. Come up slowly to avoid dizziness.' },
 hi:{ name:'खड़े होकर आगे झुकना', how:['ताड़ासन में खड़े हों, हाथ कमर पर।','साँस छोड़ते हुए रीढ़ लंबी रखकर कूल्हों से आगे झुकें।','हाथों को ज़मीन पर आने दें, या पिंडलियों को पकड़ लें।','गर्दन ढीली छोड़ें और सिर को भारी होकर लटकने दें।'],
  ben:'यह जाँघों के पिछले हिस्से, पिंडलियों और पीठ को खींचता है, और तंत्रिका तंत्र को शांत करता है।',
  hist:'उत्तान का अर्थ है गहरा खिंचाव। यह झुकाव सूर्य नमस्कार का हिस्सा है, जो बीसवीं सदी की शुरुआत में भारत में लोकप्रिय हुआ।',
  care:'जाँघें या कमर कसी हों तो घुटने खुलकर मोड़ें। चक्कर से बचने के लिए धीरे-धीरे ऊपर आएँ।' },
 es:{ name:'Pinza de pie', how:['Ponte en la Postura de la Montaña con las manos en las caderas.','Exhala e inclínate hacia delante desde las caderas, con la columna larga.','Deja que las manos lleguen al suelo o sujeta las espinillas.','Relaja el cuello y deja que la cabeza cuelgue con todo su peso.'],
  ben:'Estira los isquiotibiales, las pantorrillas y la espalda, y calma el sistema nervioso.',
  hist:'Uttana significa estiramiento intenso. Esta flexión forma parte de Surya Namaskar, el saludo al sol, que se popularizó en la India a comienzos del siglo veinte.',
  care:'Dobla bien las rodillas si tienes tensos los isquiotibiales o la zona lumbar. Sube despacio para evitar mareos.' } } },

{ id:'tree', sa:'वृक्षासन', iast:'vṛkṣāsana', rom:'Vrikshasana', group:'balance', level:2, hold:5, sides:true, t:{
 en:{ name:'Tree Pose', how:['Begin in Mountain Pose and shift your weight onto your right foot.','Place the sole of your left foot on your inner calf or inner thigh, never on the knee.','Press foot and leg into each other, and turn the bent knee out to the side.','Bring your palms together and raise them overhead. Fix your gaze on one still point.'],
  ben:'Builds balance and focus, strengthens the ankles, legs and hips, and steadies the mind.',
  hist:'One of the oldest standing postures. A figure balancing on one leg appears in the seventh-century rock carvings at Mahabalipuram, and the pose is described in the Gheranda Samhita of the seventeenth century.',
  care:'Keep a wall or chair within reach if balance is difficult. Avoid pressing the foot against the knee joint.' },
 hi:{ name:'वृक्ष मुद्रा', how:['ताड़ासन में खड़े होकर वज़न दाएँ पैर पर ले आएँ।','बाएँ पैर का तलवा दाईं पिंडली या जाँघ के भीतरी हिस्से पर रखें, घुटने पर कभी नहीं।','पैर और जाँघ को एक-दूसरे में दबाएँ और मुड़े घुटने को बाहर की ओर खोलें।','हथेलियाँ जोड़कर सिर के ऊपर उठाएँ और दृष्टि एक स्थिर बिंदु पर टिकाएँ।'],
  ben:'यह संतुलन और एकाग्रता बढ़ाता है, टखनों, पैरों और कूल्हों को मज़बूत करता है, और मन को स्थिर करता है।',
  hist:'यह सबसे पुराने खड़े आसनों में से है। सातवीं सदी की महाबलीपुरम की शिला-नक्काशी में एक पैर पर खड़ी आकृति दिखती है, और सत्रहवीं सदी की घेरंड संहिता में इसका वर्णन है।',
  care:'संतुलन कठिन लगे तो दीवार या कुर्सी का सहारा लें। पैर को घुटने के जोड़ पर न दबाएँ।' },
 es:{ name:'Postura del Árbol', how:['Empieza en la Postura de la Montaña y lleva el peso al pie derecho.','Apoya la planta del pie izquierdo en la cara interna de la pantorrilla o del muslo, nunca en la rodilla.','Presiona el pie y la pierna entre sí y abre la rodilla doblada hacia un lado.','Junta las palmas y súbelas por encima de la cabeza. Fija la mirada en un punto quieto.'],
  ben:'Desarrolla el equilibrio y la atención, fortalece tobillos, piernas y caderas, y serena la mente.',
  hist:'Es una de las posturas de pie más antiguas. Una figura en equilibrio sobre una pierna aparece en los relieves de roca de Mahabalipuram, del siglo siete, y la postura se describe en el Gheranda Samhita, del siglo diecisiete.',
  care:'Ten cerca una pared o una silla si te cuesta el equilibrio. No apoyes el pie contra la articulación de la rodilla.' } } },

{ id:'w3', sa:'वीरभद्रासन ३', iast:'vīrabhadrāsana III', rom:'Virabhadrasana three', group:'balance', level:3, hold:3, sides:true, t:{
 en:{ name:'Warrior Three', how:['From Mountain Pose, shift your weight onto your left foot.','Hinge forward at the hips as you lift your right leg straight behind you.','Bring your torso and lifted leg parallel to the floor, hips level.','Reach your arms forward, and breathe steadily.'],
  ben:'Strengthens the standing leg, back and core, and sharpens balance and coordination.',
  hist:'The third warrior completes the story: Virabhadra moving in to strike. Like the other warrior poses, it comes from twentieth-century teaching and is not found in the medieval texts.',
  care:'Rest your hands on a chair or a wall until you can balance. Keep a small bend in the standing knee.' },
 hi:{ name:'योद्धा मुद्रा तीन', how:['ताड़ासन से वज़न बाएँ पैर पर ले आएँ।','कूल्हों से आगे झुकते हुए दायाँ पैर सीधा पीछे उठाएँ।','धड़ और उठे पैर को ज़मीन के समानांतर लाएँ, कूल्हे बराबर रहें।','हाथों को आगे फैलाएँ और स्थिर साँस लेते रहें।'],
  ben:'यह खड़े पैर, पीठ और पेट को मज़बूत करता है, और संतुलन तथा तालमेल को निखारता है।',
  hist:'तीसरा रूप कथा को पूरा करता है: वीरभद्र प्रहार के लिए आगे बढ़ता है। बाक़ी योद्धा आसनों की तरह यह भी बीसवीं सदी की देन है और मध्यकालीन ग्रंथों में नहीं मिलता।',
  care:'संतुलन आने तक हाथ कुर्सी या दीवार पर रखें। खड़े घुटने में हल्का मोड़ रखें।' },
 es:{ name:'Guerrero Tres', how:['Desde la Postura de la Montaña, lleva el peso al pie izquierdo.','Inclínate hacia delante desde las caderas mientras elevas la pierna derecha recta hacia atrás.','Lleva el torso y la pierna elevada paralelos al suelo, con las caderas niveladas.','Extiende los brazos hacia delante y respira con calma.'],
  ben:'Fortalece la pierna de apoyo, la espalda y el abdomen, y afina el equilibrio y la coordinación.',
  hist:'El tercer guerrero completa la historia: Virabhadra avanza para atacar. Como las otras posturas del guerrero, procede de la enseñanza del siglo veinte y no figura en los textos medievales.',
  care:'Apoya las manos en una silla o en la pared hasta lograr el equilibrio. Mantén una ligera flexión en la rodilla de apoyo.' } } },

{ id:'dancer', sa:'नटराजासन', iast:'naṭarājāsana', rom:'Natarajasana', group:'balance', level:3, hold:3, sides:true, t:{
 en:{ name:'Lord of the Dance Pose', how:['Stand in Mountain Pose and shift your weight onto your left foot.','Bend your right knee and hold the foot or ankle with your right hand.','Kick the foot back and up into your hand as you lean your chest forward.','Reach your left arm forward and gaze past your fingertips.'],
  ben:'Develops balance and grace, strengthens the standing leg, and opens the shoulders, chest and hips.',
  hist:'Named for Nataraja, Shiva as Lord of the Dance. The shape echoes dance postures carved on the Nataraja temple at Chidambaram, and it entered yoga practice in the twentieth century.',
  care:'Use a wall for support. Move slowly into the backbend to protect your lower back.' },
 hi:{ name:'नटराज मुद्रा', how:['ताड़ासन में खड़े होकर वज़न बाएँ पैर पर ले आएँ।','दायाँ घुटना मोड़ें और दाएँ हाथ से पैर या टखना पकड़ें।','छाती को आगे झुकाते हुए पैर को हाथ में पीछे और ऊपर की ओर धकेलें।','बायाँ हाथ आगे फैलाएँ और उँगलियों के पार देखें।'],
  ben:'यह संतुलन और लालित्य विकसित करता है, खड़े पैर को मज़बूत करता है, और कंधों, छाती और कूल्हों को खोलता है।',
  hist:'इसका नाम नटराज पर है, यानी नृत्य के स्वामी शिव। इसका आकार चिदंबरम के नटराज मंदिर में उकेरी नृत्य मुद्राओं की याद दिलाता है, और यह बीसवीं सदी में योगाभ्यास में आया।',
  care:'दीवार का सहारा लें। कमर को बचाने के लिए पीछे की ओर धीरे-धीरे झुकें।' },
 es:{ name:'Postura del Señor de la Danza', how:['Ponte en la Postura de la Montaña y lleva el peso al pie izquierdo.','Dobla la rodilla derecha y sujeta el pie o el tobillo con la mano derecha.','Empuja el pie hacia atrás y hacia arriba contra la mano mientras inclinas el pecho hacia delante.','Extiende el brazo izquierdo al frente y mira más allá de tus dedos.'],
  ben:'Desarrolla equilibrio y gracia, fortalece la pierna de apoyo y abre los hombros, el pecho y las caderas.',
  hist:'Lleva el nombre de Nataraja, Shiva como Señor de la Danza. Su forma recuerda las posturas de danza talladas en el templo de Nataraja en Chidambaram, y entró en la práctica del yoga en el siglo veinte.',
  care:'Usa una pared como apoyo. Entra despacio en la extensión para proteger la zona lumbar.' } } },

{ id:'dog', sa:'अधोमुख श्वानासन', iast:'adho mukha śvānāsana', rom:'Adho Mukha Shvanasana', group:'floor', level:2, hold:5, t:{
 en:{ name:'Downward-Facing Dog', how:['Start on your hands and knees, hands shoulder-width apart, toes tucked under.','Exhale and lift your knees, sending your hips up and back.','Press the floor away with your hands and lengthen your spine.','Let your heels sink toward the floor and your head hang between your arms.'],
  ben:'Stretches the whole back of the body, strengthens the arms and shoulders, and refreshes the mind.',
  hist:'A similar shape appears in an eighteenth-century hatha manual and in the dand exercises of Indian wrestlers. It became the heart of modern flowing yoga through Krishnamacharya\'s teaching in Mysore in the 1930s.',
  care:'Bend your knees if your hamstrings are tight. Skip it if you have a wrist injury or uncontrolled high blood pressure.' },
 hi:{ name:'अधोमुख श्वान मुद्रा', how:['हाथों और घुटनों के बल आएँ, हाथ कंधों जितनी दूरी पर और पंजे मुड़े हुए।','साँस छोड़ते हुए घुटने उठाएँ और कूल्हों को ऊपर और पीछे ले जाएँ।','हथेलियों से ज़मीन को दबाएँ और रीढ़ को लंबा करें।','एड़ियों को ज़मीन की ओर जाने दें और सिर को बाँहों के बीच ढीला छोड़ें।'],
  ben:'यह शरीर के पूरे पिछले हिस्से को खींचता है, बाँहों और कंधों को मज़बूत करता है, और मन को तरोताज़ा करता है।',
  hist:'ऐसा ही आकार अठारहवीं सदी की एक हठयोग पुस्तिका में और भारतीय पहलवानों के दंड में मिलता है। 1930 के दशक में मैसूर में कृष्णमाचार्य की शिक्षा से यह आधुनिक प्रवाही योग का केंद्र बना।',
  care:'जाँघें कसी हों तो घुटने मोड़ लें। कलाई की चोट या अनियंत्रित उच्च रक्तचाप में इसे न करें।' },
 es:{ name:'Perro boca abajo', how:['Empieza sobre manos y rodillas, con las manos al ancho de los hombros y los dedos de los pies apoyados.','Exhala y levanta las rodillas, llevando las caderas hacia arriba y hacia atrás.','Empuja el suelo con las manos y alarga la columna.','Deja que los talones bajen hacia el suelo y que la cabeza cuelgue entre los brazos.'],
  ben:'Estira toda la parte posterior del cuerpo, fortalece brazos y hombros, y refresca la mente.',
  hist:'Una forma parecida aparece en un manual de hatha del siglo dieciocho y en los ejercicios dand de los luchadores indios. Se convirtió en el corazón del yoga fluido moderno con la enseñanza de Krishnamacharya en Mysore en los años treinta.',
  care:'Dobla las rodillas si tienes tensos los isquiotibiales. Evítala con lesiones de muñeca o hipertensión no controlada.' } } },

{ id:'plank', sa:'फलकासन', iast:'phalakāsana', rom:'Phalakasana', group:'floor', level:2, hold:5, t:{
 en:{ name:'Plank Pose', how:['Start on your hands and knees, wrists under your shoulders.','Step your feet back one at a time until your legs are straight.','Draw your navel in and make one long line from head to heels.','Press the floor away and keep your gaze slightly ahead of your hands.'],
  ben:'Strengthens the core, arms, wrists and shoulders, and builds whole-body endurance.',
  hist:'Phalaka means plank or board. The pose is a modern one, best known as a link in the sun salutation and in flowing vinyasa practice.',
  care:'Lower your knees to the floor if your lower back sags or your wrists hurt.' },
 hi:{ name:'तख़्ता मुद्रा', how:['हाथों और घुटनों के बल आएँ, कलाइयाँ कंधों के नीचे।','एक-एक करके पैर पीछे ले जाएँ जब तक टाँगें सीधी न हो जाएँ।','नाभि को भीतर खींचें और सिर से एड़ी तक एक सीधी रेखा बनाएँ।','ज़मीन को दबाएँ और दृष्टि हाथों से थोड़ा आगे रखें।'],
  ben:'यह पेट, बाँहों, कलाइयों और कंधों को मज़बूत करता है और पूरे शरीर की सहनशक्ति बढ़ाता है।',
  hist:'फलक का अर्थ है तख़्ता। यह आधुनिक आसन है, जिसे सूर्य नमस्कार और विन्यास के प्रवाह की एक कड़ी के रूप में जाना जाता है।',
  care:'कमर नीचे धँसे या कलाइयों में दर्द हो तो घुटने ज़मीन पर टिका लें।' },
 es:{ name:'Plancha', how:['Empieza sobre manos y rodillas, con las muñecas bajo los hombros.','Lleva los pies hacia atrás, uno a uno, hasta estirar las piernas.','Recoge el ombligo y forma una sola línea larga de la cabeza a los talones.','Empuja el suelo y mantén la mirada un poco por delante de las manos.'],
  ben:'Fortalece el abdomen, los brazos, las muñecas y los hombros, y desarrolla la resistencia de todo el cuerpo.',
  hist:'Phalaka significa tabla. Es una postura moderna, conocida sobre todo como eslabón del saludo al sol y de la práctica fluida de vinyasa.',
  care:'Apoya las rodillas en el suelo si la zona lumbar se hunde o te duelen las muñecas.' } } },

{ id:'child', sa:'बालासन', iast:'bālāsana', rom:'Balasana', group:'floor', level:1, hold:8, t:{
 en:{ name:'Child\'s Pose', how:['Kneel on the floor with your big toes touching, and sit back on your heels.','Separate your knees about hip-width apart.','Exhale and fold forward, resting your forehead on the floor.','Stretch your arms forward, or rest them alongside your body, and breathe into your back.'],
  ben:'Gently stretches the hips, thighs and lower back, and quiets the mind. It is a resting place you can return to at any time.',
  hist:'Bala means child. The name is modern, dating from the twentieth century, though kneeling folds like it have long been used for rest and prayer.',
  care:'Place a cushion between your hips and heels if your knees are tender.' },
 hi:{ name:'शिशु मुद्रा', how:['घुटनों के बल बैठें, पैरों के अँगूठे मिलाएँ और एड़ियों पर बैठ जाएँ।','घुटनों को कूल्हों जितनी दूरी पर खोलें।','साँस छोड़ते हुए आगे झुकें और माथा ज़मीन पर टिकाएँ।','हाथों को आगे फैलाएँ या शरीर के पास रखें, और साँस को पीठ में महसूस करें।'],
  ben:'यह कूल्हों, जाँघों और कमर को हल्का खिंचाव देता है और मन को शांत करता है। यह विश्राम की वह जगह है जहाँ आप कभी भी लौट सकते हैं।',
  hist:'बाल का अर्थ है शिशु। यह नाम आधुनिक है और बीसवीं सदी का है, हालाँकि घुटनों के बल ऐसा झुकना विश्राम और प्रार्थना में सदियों से होता आया है।',
  care:'घुटनों में तकलीफ़ हो तो कूल्हों और एड़ियों के बीच तकिया रखें।' },
 es:{ name:'Postura del Niño', how:['Arrodíllate con los dedos gordos de los pies juntos y siéntate sobre los talones.','Separa las rodillas al ancho de las caderas.','Exhala e inclínate hacia delante hasta apoyar la frente en el suelo.','Estira los brazos hacia delante o déjalos junto al cuerpo, y respira hacia la espalda.'],
  ben:'Estira con suavidad las caderas, los muslos y la zona lumbar, y aquieta la mente. Es un lugar de descanso al que puedes volver en cualquier momento.',
  hist:'Bala significa niño. El nombre es moderno, del siglo veinte, aunque las flexiones de rodillas como esta se usan desde hace mucho para el descanso y la oración.',
  care:'Pon un cojín entre las caderas y los talones si tienes las rodillas sensibles.' } } },

{ id:'cobra', sa:'भुजंगासन', iast:'bhujaṅgāsana', rom:'Bhujangasana', group:'back', level:1, hold:3, t:{
 en:{ name:'Cobra Pose', how:['Lie on your belly with your legs extended and the tops of your feet on the floor.','Place your palms beside your lower ribs, elbows close to your body.','Inhale and lift your chest, using your back muscles more than your hands.','Keep your shoulders away from your ears and your gaze soft.'],
  ben:'Strengthens the spine, opens the chest and shoulders, and counters long hours of sitting.',
  hist:'Bhujanga means serpent. The pose is described in the seventeenth-century Gheranda Samhita, which says it kindles the body\'s inner fire and awakens the serpent energy, kundalini.',
  care:'Keep the lift low if your lower back is sensitive. Avoid it during pregnancy.' },
 hi:{ name:'सर्प मुद्रा', how:['पेट के बल लेटें, टाँगें सीधी और पैरों का ऊपरी हिस्सा ज़मीन पर।','हथेलियाँ निचली पसलियों के पास रखें, कोहनियाँ शरीर से सटी हुई।','साँस लेते हुए छाती उठाएँ, हाथों से ज़्यादा पीठ की मांसपेशियों का सहारा लें।','कंधों को कानों से दूर रखें और दृष्टि कोमल रहे।'],
  ben:'यह रीढ़ को मज़बूत करता है, छाती और कंधों को खोलता है, और देर तक बैठने के असर को कम करता है।',
  hist:'भुजंग का अर्थ है सर्प। सत्रहवीं सदी की घेरंड संहिता में इसका वर्णन है, जहाँ कहा गया है कि यह जठराग्नि को बढ़ाता और कुंडलिनी को जगाता है।',
  care:'कमर संवेदनशील हो तो कम ऊपर उठें। गर्भावस्था में इसे न करें।' },
 es:{ name:'Postura de la Cobra', how:['Túmbate boca abajo con las piernas estiradas y los empeines en el suelo.','Coloca las palmas junto a las costillas inferiores, con los codos pegados al cuerpo.','Inhala y eleva el pecho usando más los músculos de la espalda que las manos.','Aleja los hombros de las orejas y mantén la mirada suave.'],
  ben:'Fortalece la columna, abre el pecho y los hombros, y compensa las largas horas sentado.',
  hist:'Bhujanga significa serpiente. La postura se describe en el Gheranda Samhita, del siglo diecisiete, que afirma que aviva el fuego interior del cuerpo y despierta la energía serpentina, kundalini.',
  care:'Sube poco si tienes sensible la zona lumbar. Evítala durante el embarazo.' } } },

{ id:'bow', sa:'धनुरासन', iast:'dhanurāsana', rom:'Dhanurasana', group:'back', level:3, hold:3, t:{
 en:{ name:'Bow Pose', how:['Lie on your belly and bend your knees, bringing your heels toward your hips.','Reach back and take hold of your ankles.','Inhale, kick your feet into your hands and lift your chest and thighs.','Look forward and breathe, balancing on your belly.'],
  ben:'Strengthens the back, opens the chest, shoulders and hip flexors, and stimulates digestion.',
  hist:'Dhanu means bow: the body is the bow and the arms are the string. The pose is named in both the Hatha Yoga Pradipika and the Gheranda Samhita.',
  care:'Avoid it with back injuries, recent abdominal surgery or during pregnancy.' },
 hi:{ name:'धनुष मुद्रा', how:['पेट के बल लेटें और घुटने मोड़कर एड़ियों को कूल्हों की ओर लाएँ।','हाथ पीछे ले जाकर टखनों को पकड़ें।','साँस लेते हुए पैरों को हाथों में पीछे की ओर धकेलें और छाती तथा जाँघें उठाएँ।','सामने देखें और पेट पर संतुलन बनाकर साँस लेते रहें।'],
  ben:'यह पीठ को मज़बूत करता है, छाती, कंधों और जाँघों के अगले हिस्से को खोलता है, और पाचन को सक्रिय करता है।',
  hist:'धनु का अर्थ है धनुष: शरीर धनुष है और बाँहें उसकी डोरी। इस आसन का नाम हठयोग प्रदीपिका और घेरंड संहिता, दोनों में आता है।',
  care:'पीठ की चोट, हाल की पेट की सर्जरी या गर्भावस्था में इसे न करें।' },
 es:{ name:'Postura del Arco', how:['Túmbate boca abajo y dobla las rodillas, acercando los talones a las caderas.','Lleva las manos hacia atrás y sujeta los tobillos.','Inhala, empuja los pies contra las manos y eleva el pecho y los muslos.','Mira al frente y respira, en equilibrio sobre el vientre.'],
  ben:'Fortalece la espalda, abre el pecho, los hombros y la parte delantera de las caderas, y estimula la digestión.',
  hist:'Dhanu significa arco: el cuerpo es el arco y los brazos son la cuerda. La postura se nombra tanto en el Hatha Yoga Pradipika como en el Gheranda Samhita.',
  care:'Evítala con lesiones de espalda, cirugía abdominal reciente o durante el embarazo.' } } },

{ id:'bridge', sa:'सेतु बंधासन', iast:'setu bandhāsana', rom:'Setu Bandhasana', group:'back', level:1, hold:5, t:{
 en:{ name:'Bridge Pose', how:['Lie on your back with your knees bent and your feet flat, hip-width apart.','Rest your arms beside your body, palms down.','Inhale, press into your feet and lift your hips.','Keep your thighs parallel and your chin slightly away from your chest.'],
  ben:'Strengthens the back, glutes and legs, opens the chest, and can ease a tired lower back.',
  hist:'Setu means bridge and bandha means bond or lock. A related shape appears in the nineteenth-century Sritattvanidhi of Mysore; today it is taught as a gentle preparation for deeper backbends.',
  care:'Do not turn your head while your hips are lifted. Go gently with any neck injury.' },
 hi:{ name:'सेतु मुद्रा', how:['पीठ के बल लेटें, घुटने मोड़ें, पैर ज़मीन पर और कूल्हों जितनी दूरी पर।','हाथ शरीर के पास रखें, हथेलियाँ नीचे।','साँस लेते हुए पैरों से ज़मीन को दबाएँ और कूल्हे उठाएँ।','जाँघें समानांतर रहें और ठुड्डी छाती से थोड़ी दूर।'],
  ben:'यह पीठ, नितंबों और पैरों को मज़बूत करता है, छाती खोलता है, और थकी हुई कमर को आराम दे सकता है।',
  hist:'सेतु का अर्थ है पुल और बंध का अर्थ है बंधन। इससे मिलता-जुलता आकार उन्नीसवीं सदी के मैसूर के श्रीतत्त्वनिधि में मिलता है; आज इसे गहरे पीछे झुकने वाले आसनों की कोमल तैयारी के रूप में सिखाया जाता है।',
  care:'कूल्हे उठे हों तो सिर न घुमाएँ। गर्दन की चोट हो तो बहुत सँभलकर करें।' },
 es:{ name:'Postura del Puente', how:['Túmbate boca arriba con las rodillas dobladas y los pies apoyados, al ancho de las caderas.','Deja los brazos junto al cuerpo, con las palmas hacia abajo.','Inhala, presiona los pies contra el suelo y eleva las caderas.','Mantén los muslos paralelos y la barbilla un poco separada del pecho.'],
  ben:'Fortalece la espalda, los glúteos y las piernas, abre el pecho y puede aliviar una zona lumbar cansada.',
  hist:'Setu significa puente y bandha, lazo o cierre. Una forma emparentada aparece en el Sritattvanidhi de Mysore, del siglo diecinueve; hoy se enseña como preparación suave para extensiones más profundas.',
  care:'No gires la cabeza mientras las caderas están elevadas. Ve con cuidado si tienes alguna lesión de cuello.' } } },

{ id:'camel', sa:'उष्ट्रासन', iast:'uṣṭrāsana', rom:'Ushtrasana', group:'back', level:3, hold:3, t:{
 en:{ name:'Camel Pose', how:['Kneel with your knees hip-width apart and your thighs upright.','Place your hands on your lower back and lift your chest.','Lean back and reach your hands down to your heels, one at a time.','Press your hips forward and, if your neck allows, let your head ease back.'],
  ben:'Opens the whole front of the body, from thighs to throat, strengthens the back, and improves posture.',
  hist:'Ushtra means camel. The Gheranda Samhita describes an older camel pose done lying face down; the kneeling backbend practised today developed in the twentieth century.',
  care:'Keep your hands on your lower back if reaching the heels strains you. Avoid it with a serious back or neck injury.' },
 hi:{ name:'ऊँट मुद्रा', how:['घुटनों के बल खड़े हों, घुटने कूल्हों जितनी दूरी पर और जाँघें सीधी।','हाथ कमर के निचले हिस्से पर रखें और छाती उठाएँ।','पीछे झुकें और एक-एक करके हाथों को एड़ियों तक ले जाएँ।','कूल्हों को आगे दबाएँ और गर्दन साथ दे तो सिर को धीरे से पीछे जाने दें।'],
  ben:'यह जाँघों से गले तक शरीर के पूरे अगले हिस्से को खोलता है, पीठ को मज़बूत करता है, और शरीर की मुद्रा सुधारता है।',
  hist:'उष्ट्र का अर्थ है ऊँट। घेरंड संहिता में पेट के बल लेटकर किया जाने वाला एक पुराना उष्ट्रासन मिलता है; घुटनों के बल पीछे झुकने वाला आज का रूप बीसवीं सदी में विकसित हुआ।',
  care:'एड़ियों तक पहुँचने में खिंचाव लगे तो हाथ कमर पर ही रखें। पीठ या गर्दन की गंभीर चोट में इसे न करें।' },
 es:{ name:'Postura del Camello', how:['Arrodíllate con las rodillas al ancho de las caderas y los muslos verticales.','Coloca las manos en la zona lumbar y eleva el pecho.','Inclínate hacia atrás y lleva las manos a los talones, una cada vez.','Empuja las caderas hacia delante y, si tu cuello lo permite, deja que la cabeza caiga suavemente hacia atrás.'],
  ben:'Abre toda la parte frontal del cuerpo, de los muslos a la garganta, fortalece la espalda y mejora la postura.',
  hist:'Ushtra significa camello. El Gheranda Samhita describe una postura del camello más antigua, tumbado boca abajo; la extensión de rodillas que se practica hoy se desarrolló en el siglo veinte.',
  care:'Deja las manos en la zona lumbar si alcanzar los talones te fuerza. Evítala con lesiones graves de espalda o cuello.' } } },

{ id:'pas', sa:'पश्चिमोत्तानासन', iast:'paścimottānāsana', rom:'Paschimottanasana', group:'seat', level:2, hold:8, t:{
 en:{ name:'Seated Forward Fold', how:['Sit with your legs stretched straight in front of you, feet flexed.','Inhale and lengthen your spine, reaching your arms up.','Exhale and fold forward from the hips, leading with your chest.','Hold your shins, ankles or feet, and soften with each out-breath.'],
  ben:'Stretches the entire back of the body, from heels to neck, and soothes the mind.',
  hist:'Paschima means west, the traditional name for the back of the body. The fifteenth-century Hatha Yoga Pradipika calls this pose foremost among asanas and says it kindles the digestive fire.',
  care:'Bend your knees or sit on a folded blanket if your back rounds. Never pull yourself down by force.' },
 hi:{ name:'बैठकर आगे झुकना', how:['टाँगों को सामने सीधा फैलाकर बैठें, पंजे अपनी ओर खिंचे हुए।','साँस लेते हुए रीढ़ लंबी करें और हाथ ऊपर उठाएँ।','साँस छोड़ते हुए कूल्हों से आगे झुकें, छाती आगे रहे।','पिंडलियों, टखनों या पैरों को पकड़ें और हर छोड़ी साँस के साथ ढीले होते जाएँ।'],
  ben:'यह एड़ी से गर्दन तक शरीर के पूरे पिछले हिस्से को खींचता है और मन को शांत करता है।',
  hist:'पश्चिम शरीर के पिछले हिस्से का पारंपरिक नाम है। पंद्रहवीं सदी की हठयोग प्रदीपिका इसे आसनों में अग्रणी कहती है और बताती है कि यह जठराग्नि को प्रज्वलित करता है।',
  care:'पीठ गोल हो तो घुटने मोड़ लें या तह किए कंबल पर बैठें। ज़ोर लगाकर ख़ुद को नीचे न खींचें।' },
 es:{ name:'Pinza sentada', how:['Siéntate con las piernas estiradas al frente y los pies flexionados.','Inhala y alarga la columna, subiendo los brazos.','Exhala e inclínate hacia delante desde las caderas, guiando con el pecho.','Sujeta las espinillas, los tobillos o los pies, y afloja con cada exhalación.'],
  ben:'Estira toda la parte posterior del cuerpo, de los talones al cuello, y serena la mente.',
  hist:'Paschima significa oeste, el nombre tradicional de la parte posterior del cuerpo. El Hatha Yoga Pradipika, del siglo quince, la llama la primera entre las asanas y dice que aviva el fuego digestivo.',
  care:'Dobla las rodillas o siéntate sobre una manta doblada si se te redondea la espalda. Nunca tires de ti a la fuerza.' } } },

{ id:'lotus', sa:'पद्मासन', iast:'padmāsana', rom:'Padmasana', group:'seat', level:3, hold:10, t:{
 en:{ name:'Lotus Pose', how:['Sit tall with your legs stretched forward.','Bend your right knee and place the foot on your left thigh, sole facing up.','Bend your left knee and place that foot on your right thigh.','Rest your hands on your knees, lengthen your spine and close your eyes.'],
  ben:'Offers a stable seat for breathing and meditation, opens the hips, and encourages an upright spine.',
  hist:'Among the oldest of all asanas. Padmasana is named in early commentaries on Patanjali\'s Yoga Sutras, and for well over a thousand years the Buddha and Hindu deities have been depicted seated in it.',
  care:'The lotus asks a lot of the knees. If you feel any knee strain, sit in a simple cross-legged position instead.' },
 hi:{ name:'कमल मुद्रा', how:['टाँगें सामने फैलाकर सीधे बैठें।','दायाँ घुटना मोड़कर पैर को बाईं जाँघ पर रखें, तलवा ऊपर की ओर।','बायाँ घुटना मोड़कर उस पैर को दाईं जाँघ पर रखें।','हाथ घुटनों पर टिकाएँ, रीढ़ लंबी करें और आँखें बंद कर लें।'],
  ben:'यह प्राणायाम और ध्यान के लिए स्थिर आसन देता है, कूल्हों को खोलता है, और रीढ़ को सीधा रखने में मदद करता है।',
  hist:'यह सबसे प्राचीन आसनों में से है। पतंजलि के योगसूत्रों की आरंभिक टीकाओं में पद्मासन का नाम आता है, और एक हज़ार से अधिक वर्षों से बुद्ध और हिंदू देवताओं को इसी में बैठे दिखाया जाता रहा है।',
  care:'पद्मासन घुटनों से बहुत माँगता है। घुटनों में ज़रा भी खिंचाव लगे तो साधारण पालथी में बैठें।' },
 es:{ name:'Postura del Loto', how:['Siéntate erguido con las piernas estiradas al frente.','Dobla la rodilla derecha y coloca el pie sobre el muslo izquierdo, con la planta hacia arriba.','Dobla la rodilla izquierda y coloca ese pie sobre el muslo derecho.','Apoya las manos en las rodillas, alarga la columna y cierra los ojos.'],
  ben:'Ofrece un asiento estable para la respiración y la meditación, abre las caderas y favorece una columna erguida.',
  hist:'Es una de las asanas más antiguas. Padmasana se nombra en los primeros comentarios a los Yoga Sutras de Patanjali, y desde hace mucho más de mil años se representa a Buda y a las deidades hindúes sentados en ella.',
  care:'El loto exige mucho a las rodillas. Si notas cualquier tensión en ellas, siéntate con las piernas cruzadas de forma sencilla.' } } },

{ id:'boat', sa:'नावासन', iast:'nāvāsana', rom:'Navasana', group:'seat', level:3, hold:3, t:{
 en:{ name:'Boat Pose', how:['Sit with your knees bent and your feet on the floor.','Lean back slightly, keeping your spine straight, and lift your feet.','Straighten your legs if you can, so your body makes a V shape.','Reach your arms forward, parallel to the floor, and lift your chest.'],
  ben:'Strengthens the abdominals, hip flexors and spine, and builds balance and determination.',
  hist:'Nava means boat. A boat pose appears in the nineteenth-century Sritattvanidhi, and the full form was popularised by B. K. S. Iyengar\'s Light on Yoga in 1966.',
  care:'Keep your knees bent if your back rounds. Avoid it during pregnancy.' },
 hi:{ name:'नौका मुद्रा', how:['घुटने मोड़कर बैठें, पैर ज़मीन पर।','रीढ़ सीधी रखते हुए थोड़ा पीछे झुकें और पैर ज़मीन से उठाएँ।','हो सके तो टाँगें सीधी करें, ताकि शरीर अंग्रेज़ी के वी अक्षर जैसा बने।','हाथों को ज़मीन के समानांतर आगे फैलाएँ और छाती उठाएँ।'],
  ben:'यह पेट की मांसपेशियों, कूल्हों और रीढ़ को मज़बूत करता है, और संतुलन तथा संकल्प बढ़ाता है।',
  hist:'नाव का अर्थ है नौका। उन्नीसवीं सदी के श्रीतत्त्वनिधि में नौका जैसा एक आसन मिलता है, और इसका पूरा रूप 1966 में बी. के. एस. अयंगर की पुस्तक लाइट ऑन योगा से लोकप्रिय हुआ।',
  care:'पीठ गोल हो तो घुटने मुड़े रखें। गर्भावस्था में इसे न करें।' },
 es:{ name:'Postura del Barco', how:['Siéntate con las rodillas dobladas y los pies en el suelo.','Inclínate un poco hacia atrás, con la columna recta, y levanta los pies.','Estira las piernas si puedes, para que tu cuerpo forme una V.','Extiende los brazos al frente, paralelos al suelo, y eleva el pecho.'],
  ben:'Fortalece los abdominales, los flexores de la cadera y la columna, y desarrolla equilibrio y determinación.',
  hist:'Nava significa barco. Una postura del barco aparece en el Sritattvanidhi, del siglo diecinueve, y la forma completa se popularizó con Luz sobre el yoga, de B. K. S. Iyengar, en 1966.',
  care:'Mantén las rodillas dobladas si se te redondea la espalda. Evítala durante el embarazo.' } } },

{ id:'sarv', sa:'सर्वांगासन', iast:'sarvāṅgāsana', rom:'Sarvangasana', group:'rest', level:3, hold:8, t:{
 en:{ name:'Shoulder Stand', how:['Lie on your back with your arms beside you.','Bend your knees, then lift your hips and legs up over your head.','Support your back with your hands, elbows shoulder-width apart.','Straighten your legs toward the sky, with the weight on your shoulders, not your neck.'],
  ben:'Traditionally said to benefit the whole body. It strengthens the shoulders and core and has a calming, cooling effect.',
  hist:'Sarvanga means all the limbs. The pose grew from Viparita Karani, the inversion described in the Hatha Yoga Pradipika, and it is often called the queen of asanas.',
  care:'Never turn your head in this pose. Avoid it with neck problems, high blood pressure or glaucoma, and learn it with a teacher.' },
 hi:{ name:'कंधों के बल खड़ा होना', how:['पीठ के बल लेटें, हाथ शरीर के पास।','घुटने मोड़ें, फिर कूल्हों और टाँगों को सिर के ऊपर की ओर उठाएँ।','हाथों से पीठ को सहारा दें, कोहनियाँ कंधों जितनी दूरी पर।','टाँगों को आकाश की ओर सीधा करें; वज़न कंधों पर रहे, गर्दन पर नहीं।'],
  ben:'परंपरा में इसे पूरे शरीर के लिए लाभकारी माना गया है। यह कंधों और पेट को मज़बूत करता है और मन को शांत और शीतल करता है।',
  hist:'सर्वांग का अर्थ है सभी अंग। यह हठयोग प्रदीपिका में वर्णित विपरीत करणी से विकसित हुआ और इसे अक्सर आसनों की रानी कहा जाता है।',
  care:'इस आसन में सिर कभी न घुमाएँ। गर्दन की समस्या, उच्च रक्तचाप या ग्लूकोमा में इसे न करें, और इसे शिक्षक से सीखें।' },
 es:{ name:'Postura sobre los hombros', how:['Túmbate boca arriba con los brazos junto al cuerpo.','Dobla las rodillas y después eleva las caderas y las piernas por encima de la cabeza.','Sostén la espalda con las manos, con los codos al ancho de los hombros.','Estira las piernas hacia el cielo, con el peso en los hombros y no en el cuello.'],
  ben:'La tradición dice que beneficia a todo el cuerpo. Fortalece los hombros y el abdomen, y tiene un efecto calmante y refrescante.',
  hist:'Sarvanga significa todos los miembros. La postura nació de Viparita Karani, la inversión descrita en el Hatha Yoga Pradipika, y a menudo se la llama la reina de las asanas.',
  care:'Nunca gires la cabeza en esta postura. Evítala con problemas de cuello, hipertensión o glaucoma, y apréndela con un profesor.' } } },

{ id:'shava', sa:'शवासन', iast:'śavāsana', rom:'Shavasana', group:'rest', level:1, hold:0, t:{
 en:{ name:'Corpse Pose', how:['Lie on your back with your legs comfortably apart and your feet falling outward.','Rest your arms a little away from your body, palms facing up.','Close your eyes and let your whole body grow heavy.','Let your breath be natural. Simply rest and observe.'],
  ben:'Releases tension, lowers stress, and lets the body absorb the practice.',
  hist:'Shava means corpse. The Hatha Yoga Pradipika says that lying like this removes fatigue and brings rest to the mind. Most classes still end with it.',
  care:'Place a cushion under your knees if your lower back is uncomfortable.' },
 hi:{ name:'शव मुद्रा', how:['पीठ के बल लेटें, टाँगें आराम से खुली हों और पंजे बाहर की ओर ढीले हों।','हाथों को शरीर से थोड़ा दूर रखें, हथेलियाँ ऊपर की ओर।','आँखें बंद करें और पूरे शरीर को भारी होने दें।','साँस को सहज रहने दें। बस विश्राम करें और देखते रहें।'],
  ben:'यह तनाव को छोड़ता है, मन का बोझ हल्का करता है, और शरीर को अभ्यास का लाभ सोखने देता है।',
  hist:'शव का अर्थ है मृत शरीर। हठयोग प्रदीपिका कहती है कि इस तरह लेटने से थकान दूर होती है और चित्त को विश्राम मिलता है। आज भी अधिकतर कक्षाएँ इसी से समाप्त होती हैं।',
  care:'कमर में असुविधा हो तो घुटनों के नीचे तकिया रखें।' },
 es:{ name:'Postura del Cadáver', how:['Túmbate boca arriba con las piernas cómodamente separadas y los pies cayendo hacia fuera.','Deja los brazos un poco separados del cuerpo, con las palmas hacia arriba.','Cierra los ojos y deja que todo el cuerpo se vuelva pesado.','Deja que la respiración sea natural. Solo descansa y observa.'],
  ben:'Libera la tensión, reduce el estrés y permite que el cuerpo asimile la práctica.',
  hist:'Shava significa cadáver. El Hatha Yoga Pradipika dice que tumbarse así elimina la fatiga y da descanso a la mente. La mayoría de las clases todavía terminan con ella.',
  care:'Pon un cojín bajo las rodillas si te molesta la zona lumbar.' } } }
];

/* Why each pose is practised, and the sun salutation flow. */
(function () {
  const WHY = {
    tada: { en: 'It is the reference posture. It teaches how to stand with attention, and every standing pose begins from it and returns to it.', hi: 'यह आधार मुद्रा है। यह ध्यान के साथ खड़ा होना सिखाती है, और हर खड़ा आसन इसी से शुरू होकर इसी पर लौटता है।', es: 'Es la postura de referencia. Enseña a estar de pie con atención, y toda postura de pie parte de ella y vuelve a ella.' },
    chair: { en: 'It exists to build heat and strength in the legs with the simplest possible shape, training you to stay steady while the effort rises.', hi: 'इसका उद्देश्य सबसे सरल आकार में पैरों में ऊष्मा और ताक़त जगाना है, ताकि मेहनत बढ़ने पर भी आप स्थिर रहना सीखें।', es: 'Existe para generar calor y fuerza en las piernas con la forma más sencilla posible, y entrena la calma mientras el esfuerzo aumenta.' },
    w1: { en: 'It trains the strength and stability of a deep lunge together with an open, lifted chest, preparing the body for backbends.', hi: 'यह गहरे क़दम की ताक़त और स्थिरता को खुली, उठी हुई छाती के साथ जोड़ता है, और शरीर को पीछे झुकने वाले आसनों के लिए तैयार करता है।', es: 'Entrena la fuerza y la estabilidad de una zancada profunda junto con un pecho abierto y elevado, y prepara el cuerpo para las extensiones.' },
    w2: { en: 'It teaches endurance: holding a strong, wide stance while the upper body and the gaze stay relaxed.', hi: 'यह सहनशक्ति सिखाता है: मज़बूत, चौड़ी मुद्रा को थामे रखना, जबकि ऊपरी शरीर और दृष्टि शांत रहें।', es: 'Enseña resistencia: sostener una postura amplia y firme mientras el torso y la mirada permanecen relajados.' },
    tri: { en: 'It teaches you to lengthen the sides of the body and rotate the chest while the legs stay firm, a base for every standing twist and side bend.', hi: 'यह सिखाता है कि पैर दृढ़ रखते हुए शरीर के बगल को लंबा कैसे करें और छाती को कैसे घुमाएँ। यह हर खड़े मोड़ और बगल के झुकाव की नींव है।', es: 'Enseña a alargar los costados y a girar el pecho mientras las piernas siguen firmes; es la base de todas las torsiones e inclinaciones laterales de pie.' },
    utt: { en: 'It lets the spine hang and the head drop below the heart, a release that links standing poses together and settles the mind between efforts.', hi: 'इसमें रीढ़ ढीली होकर लटकती है और सिर हृदय से नीचे आता है। यह विश्राम खड़े आसनों को आपस में जोड़ता है और प्रयासों के बीच मन को शांत करता है।', es: 'Deja que la columna cuelgue y que la cabeza baje por debajo del corazón, un descanso que enlaza las posturas de pie y aquieta la mente entre esfuerzos.' },
    tree: { en: 'It is a concentration exercise in physical form: balance is only possible when attention stops wandering.', hi: 'यह शरीर के रूप में एकाग्रता का अभ्यास है: संतुलन तभी बनता है जब ध्यान भटकना बंद कर दे।', es: 'Es un ejercicio de concentración hecho cuerpo: el equilibrio solo es posible cuando la atención deja de dispersarse.' },
    w3: { en: 'It joins strength and balance, teaching the whole body to work as one line from fingertips to heel.', hi: 'यह ताक़त और संतुलन को जोड़ता है, और पूरे शरीर को उँगलियों से एड़ी तक एक रेखा की तरह काम करना सिखाता है।', es: 'Une fuerza y equilibrio, y enseña a todo el cuerpo a trabajar como una sola línea, de los dedos de las manos al talón.' },
    dancer: { en: 'It combines a balance with a backbend, so it tests steadiness and openness together and rewards patience more than force.', hi: 'यह संतुलन और पीछे के झुकाव को साथ लाता है, इसलिए स्थिरता और खुलेपन दोनों की परीक्षा लेता है, और बल से अधिक धैर्य का फल देता है।', es: 'Combina un equilibrio con una extensión, así que pone a prueba a la vez la estabilidad y la apertura, y premia la paciencia más que la fuerza.' },
    dog: { en: 'It is both a stretch and a resting point. Flowing sequences return to it to lengthen the spine and steady the breath.', hi: 'यह खिंचाव भी है और विश्राम का पड़ाव भी। प्रवाही क्रम रीढ़ को लंबा करने और साँस को स्थिर करने के लिए बार-बार इसी पर लौटते हैं।', es: 'Es a la vez un estiramiento y un punto de descanso. Las secuencias fluidas vuelven a ella para alargar la columna y calmar la respiración.' },
    plank: { en: 'It builds the arm and trunk strength that arm balances and the transitions of the sun salutation depend on.', hi: 'यह बाँहों और धड़ की वह ताक़त बनाता है जिस पर हाथों के संतुलन वाले आसन और सूर्य नमस्कार के बदलाव टिके हैं।', es: 'Desarrolla la fuerza de brazos y tronco de la que dependen los equilibrios sobre las manos y las transiciones del saludo al sol.' },
    child: { en: 'It is the rest pose of the practice, a way to recover, turn inward and let the breath slow down at any moment.', hi: 'यह अभ्यास की विश्राम मुद्रा है: किसी भी क्षण थकान उतारने, भीतर मुड़ने और साँस को धीमा होने देने का तरीक़ा।', es: 'Es la postura de descanso de la práctica: una forma de recuperarse, volverse hacia dentro y dejar que la respiración se calme en cualquier momento.' },
    cobra: { en: 'It is the basic backbend. It strengthens the muscles along the spine so that deeper backbends can be done safely.', hi: 'यह पीछे झुकने का मूल आसन है। यह रीढ़ के साथ की मांसपेशियों को मज़बूत करता है ताकि गहरे झुकाव सुरक्षित रूप से किए जा सकें।', es: 'Es la extensión básica. Fortalece los músculos que recorren la columna para que las extensiones más profundas se hagan con seguridad.' },
    bow: { en: 'It turns the whole body into one backbend, opening the entire front of the body while the back does the work.', hi: 'यह पूरे शरीर को एक ही पिछले झुकाव में बदल देता है: शरीर का पूरा अगला हिस्सा खुलता है और पीठ काम करती है।', es: 'Convierte todo el cuerpo en una sola extensión: abre toda la parte frontal mientras la espalda hace el trabajo.' },
    bridge: { en: 'It is a supported backbend that opens the chest safely and prepares the neck and shoulders for shoulder stand.', hi: 'यह सहारे वाला पिछला झुकाव है जो छाती को सुरक्षित ढंग से खोलता है और गर्दन तथा कंधों को सर्वांगासन के लिए तैयार करता है।', es: 'Es una extensión con apoyo que abre el pecho con seguridad y prepara el cuello y los hombros para la postura sobre los hombros.' },
    camel: { en: 'It opens the front of the body deeply, the opposite of the forward slump of daily life, and is said to build courage and openness.', hi: 'यह शरीर के अगले हिस्से को गहराई से खोलता है, जो रोज़ के आगे झुके रहने का उलटा है, और माना जाता है कि यह साहस और खुलापन बढ़ाता है।', es: 'Abre profundamente la parte frontal del cuerpo, lo contrario del encorvamiento de la vida diaria, y se dice que cultiva el valor y la apertura.' },
    pas: { en: 'It is the classic inward-turning pose: a long, quiet stretch that draws attention away from the senses and prepares for stillness.', hi: 'यह भीतर की ओर मुड़ने का प्रमुख आसन है: एक लंबा, शांत खिंचाव जो ध्यान को इंद्रियों से हटाकर स्थिरता के लिए तैयार करता है।', es: 'Es la postura clásica de interiorización: un estiramiento largo y tranquilo que aparta la atención de los sentidos y prepara para la quietud.' },
    lotus: { en: 'It exists for sitting still. The locked legs make a broad, stable base so the spine can stay upright through long meditation and breathing practice.', hi: 'यह स्थिर बैठने के लिए बना है। बँधी हुई टाँगें चौड़ा और स्थिर आधार देती हैं, ताकि लंबे ध्यान और प्राणायाम में रीढ़ सीधी रह सके।', es: 'Existe para sentarse en quietud. Las piernas entrelazadas forman una base amplia y estable para que la columna siga erguida durante largas meditaciones y prácticas de respiración.' },
    boat: { en: 'It trains the deep abdominal strength that supports the lower back and almost every other pose.', hi: 'यह पेट की गहरी मांसपेशियों की वह ताक़त बनाता है जो कमर को और लगभग हर दूसरे आसन को सहारा देती है।', es: 'Entrena la fuerza abdominal profunda que sostiene la zona lumbar y casi todas las demás posturas.' },
    sarv: { en: 'It reverses the body\'s usual relation to gravity. Traditional yoga valued inversions for calming the mind and, in the old texts, for preserving vitality.', hi: 'यह गुरुत्वाकर्षण से शरीर के सामान्य संबंध को उलट देता है। पारंपरिक योग में उलटे आसनों को मन को शांत करने और, पुराने ग्रंथों के अनुसार, जीवन-शक्ति को बचाए रखने के लिए महत्व दिया गया।', es: 'Invierte la relación habitual del cuerpo con la gravedad. El yoga tradicional valoraba las inversiones para calmar la mente y, según los textos antiguos, para conservar la vitalidad.' },
    shava: { en: 'It is where the practice is absorbed. Lying completely still, awake but effortless, is the conscious relaxation the other poses lead up to.', hi: 'यहीं अभ्यास शरीर में उतरता है। पूरी तरह स्थिर, जागते हुए पर बिना प्रयास के लेटना वह सचेत विश्राम है जिसकी ओर बाक़ी आसन ले जाते हैं।', es: 'Aquí se asimila la práctica. Tumbarse completamente quieto, despierto pero sin esfuerzo, es la relajación consciente a la que conducen las demás posturas.' }
  };
  window.YOGA_POSES.forEach(p => ['en', 'hi', 'es'].forEach(l => p.t[l].why = WHY[p.id][l]));

  window.YOGA_POSES.unshift({ id: 'surya', sa: 'सूर्य नमस्कार', iast: 'sūrya namaskāra', rom: 'Surya Namaskar', group: 'flow', level: 2, hold: 0, flow: 'surya', t: {
    en: { name: 'Sun Salutation', how: [
      'Pranamasana, prayer pose. Stand tall, palms together at your heart. Breathe out.',
      'Hasta Uttanasana. Breathe in, sweep your arms up and arch gently back.',
      'Padahastasana. Breathe out and fold forward, hands beside your feet.',
      'Ashwa Sanchalanasana. Breathe in, step your right leg far back, lower the knee and lift your chest.',
      'Plank. Hold the breath a moment, step the left leg back and make one straight line.',
      'Ashtanga Namaskara. Breathe out, lower your knees, chest and chin to the floor, hips raised.',
      'Bhujangasana, the cobra. Breathe in, slide forward and lift your chest.',
      'Downward dog. Breathe out, lift your hips high and press your heels down.',
      'Breathe in, step your right foot forward between your hands, and lift your chest.',
      'Breathe out, bring the left foot forward and fold over your legs.',
      'Breathe in, rise up with a long spine, arms overhead, arching gently back.',
      'Breathe out, and bring your palms back to your heart.'],
      why: 'It is a complete practice in miniature. Twelve linked movements bend the spine forward and back in turn, warm every major muscle and tie movement to breath. Traditionally it is done at sunrise as a salutation to the sun.',
      ben: 'Warms up the whole body, builds strength and flexibility together, raises the heart rate gently, and trains breath and movement to work as one.',
      hist: 'Honouring the sun is ancient in India, but the flowing exercise sequence is modern. It was popularised in the 1920s by Bhawanrao Pant Pratinidhi, the Raja of Aundh, and was later woven into yoga by Krishnamacharya and his students.',
      care: 'Move slowly at first. Go gently with back, wrist or heart conditions, high blood pressure, or during pregnancy.' },
    hi: { name: 'सूर्य को नमस्कार', how: [
      'प्रणामासन। सीधे खड़े हों, हथेलियाँ हृदय के सामने जोड़ें। साँस छोड़ें।',
      'हस्त उत्तानासन। साँस लेते हुए हाथ ऊपर ले जाएँ और धीरे से पीछे झुकें।',
      'पादहस्तासन। साँस छोड़ते हुए आगे झुकें, हाथ पैरों के पास रखें।',
      'अश्व संचालनासन। साँस लेते हुए दायाँ पैर दूर पीछे ले जाएँ, घुटना टिकाएँ और छाती उठाएँ।',
      'फलकासन। साँस को पल भर रोकें, बायाँ पैर पीछे ले जाएँ और शरीर को एक सीधी रेखा में लाएँ।',
      'अष्टांग नमस्कार। साँस छोड़ते हुए घुटने, छाती और ठुड्डी ज़मीन पर टिकाएँ, कूल्हे उठे रहें।',
      'भुजंगासन। साँस लेते हुए आगे सरकें और छाती उठाएँ।',
      'अधोमुख श्वानासन। साँस छोड़ते हुए कूल्हों को ऊँचा उठाएँ और एड़ियों को नीचे दबाएँ।',
      'साँस लेते हुए दायाँ पैर हाथों के बीच आगे लाएँ और छाती उठाएँ।',
      'साँस छोड़ते हुए बायाँ पैर आगे लाएँ और टाँगों पर झुक जाएँ।',
      'साँस लेते हुए लंबी रीढ़ के साथ ऊपर उठें, हाथ सिर के ऊपर, और धीरे से पीछे झुकें।',
      'साँस छोड़ते हुए हथेलियों को वापस हृदय के सामने ले आएँ।'],
      why: 'यह अपने आप में एक छोटा, संपूर्ण अभ्यास है। बारह जुड़ी हुई गतियाँ रीढ़ को बारी-बारी से आगे और पीछे मोड़ती हैं, हर बड़ी मांसपेशी को गरम करती हैं और गति को साँस से बाँधती हैं। परंपरा में इसे सूर्योदय के समय सूर्य को नमन के रूप में किया जाता है।',
      ben: 'यह पूरे शरीर को गरम करता है, ताक़त और लचीलापन साथ-साथ बढ़ाता है, हृदय गति को धीरे से बढ़ाता है, और साँस तथा गति को एक साथ चलना सिखाता है।',
      hist: 'भारत में सूर्य की उपासना प्राचीन है, पर यह प्रवाही व्यायाम क्रम आधुनिक है। 1920 के दशक में औंध के राजा भवानराव पंत प्रतिनिधि ने इसे लोकप्रिय बनाया, और बाद में कृष्णमाचार्य और उनके शिष्यों ने इसे योग में पिरोया।',
      care: 'शुरू में धीरे चलें। पीठ, कलाई या हृदय की समस्या, उच्च रक्तचाप या गर्भावस्था में बहुत सँभलकर करें।' },
    es: { name: 'Saludo al Sol', how: [
      'Pranamasana, postura de la oración. Ponte de pie, erguido, con las palmas juntas frente al corazón. Exhala.',
      'Hasta Uttanasana. Inhala, sube los brazos y arquéate suavemente hacia atrás.',
      'Padahastasana. Exhala e inclínate hacia delante, con las manos junto a los pies.',
      'Ashwa Sanchalanasana. Inhala, lleva la pierna derecha muy atrás, apoya la rodilla y eleva el pecho.',
      'Plancha. Retén el aire un momento, lleva atrás la pierna izquierda y forma una línea recta.',
      'Ashtanga Namaskara. Exhala y baja las rodillas, el pecho y la barbilla al suelo, con las caderas elevadas.',
      'Bhujangasana, la cobra. Inhala, deslízate hacia delante y eleva el pecho.',
      'Perro boca abajo. Exhala, sube las caderas y empuja los talones hacia el suelo.',
      'Inhala, lleva el pie derecho hacia delante entre las manos y eleva el pecho.',
      'Exhala, trae el pie izquierdo hacia delante e inclínate sobre las piernas.',
      'Inhala, sube con la columna larga, los brazos por encima de la cabeza, arqueándote suavemente.',
      'Exhala y lleva las palmas de nuevo frente al corazón.'],
      why: 'Es una práctica completa en miniatura. Doce movimientos enlazados flexionan la columna hacia delante y hacia atrás por turnos, calientan todos los músculos principales y unen el movimiento a la respiración. Por tradición se hace al amanecer como saludo al sol.',
      ben: 'Calienta todo el cuerpo, desarrolla fuerza y flexibilidad a la vez, eleva suavemente el pulso y enseña a la respiración y al movimiento a ir juntos.',
      hist: 'Honrar al sol es antiguo en la India, pero la secuencia fluida de ejercicios es moderna. La popularizó en los años veinte Bhawanrao Pant Pratinidhi, rajá de Aundh, y más tarde Krishnamacharya y sus alumnos la integraron en el yoga.',
      care: 'Muévete despacio al principio. Ve con cuidado si tienes problemas de espalda, muñecas o corazón, hipertensión, o durante el embarazo.' } } });
})();

/* Hand mudras and breathing exercises. */
(function () {
  const L = ['en', 'hi', 'es'];
  const S1 = { en: `Sit comfortably and rest the backs of your hands on your knees.`, hi: `आराम से बैठें और हाथों का पिछला हिस्सा घुटनों पर टिकाएँ।`, es: `Siéntate con comodidad y apoya el dorso de las manos sobre las rodillas.` };
  const S3 = { en: `Keep the other fingers long but relaxed, and let your shoulders drop.`, hi: `बाक़ी उँगलियाँ सीधी पर ढीली रखें, और कंधों को ढीला छोड़ दें।`, es: `Mantén los demás dedos estirados pero relajados y deja caer los hombros.` };
  const HOLD = { en: `Hold for five to fifteen minutes while you breathe quietly.`, hi: `शांत साँस लेते हुए पाँच से पंद्रह मिनट तक बनाए रखें।`, es: `Mantén el gesto de cinco a quince minutos mientras respiras en calma.` };
  const EH = { en: `The five-element finger gestures belong to the later hatha and tantric traditions, which link each finger to one of the five elements of Indian philosophy.`, hi: `पंचतत्व की ये हस्त मुद्राएँ बाद की हठ और तांत्रिक परंपराओं की देन हैं, जो हर उँगली को भारतीय दर्शन के पाँच तत्वों में से एक से जोड़ती हैं।`, es: `Los gestos de los cinco elementos pertenecen a las tradiciones tardías del hatha y del tantra, que asocian cada dedo con uno de los cinco elementos de la filosofía india.` };
  const EC = { en: `These effects are traditional beliefs, not medical claims. Keep the touch light and the hands relaxed.`, hi: `ये प्रभाव पारंपरिक मान्यताएँ हैं, चिकित्सा के दावे नहीं। स्पर्श हल्का रखें और हाथ ढीले रहें।`, es: `Estos efectos son creencias tradicionales, no afirmaciones médicas. Mantén el contacto ligero y las manos relajadas.` };
  const out = [];
  // m: { name, s2, why, ben, hist? } per language
  const mudra = (id, sa, iast, rom, m) => {
    const t = {}; L.forEach(l => t[l] = { name: m[l].name, how: [S1[l], m[l].s2, S3[l]], hold: HOLD[l], why: m[l].why, ben: m[l].ben, hist: m[l].hist || EH[l], care: EC[l] });
    out.push({ id, sa, iast, rom, group: 'mudra', kind: 'mudra', level: 1, hold: 0, t });
  };
  mudra('gyan', 'ज्ञान मुद्रा', 'jñāna mudrā', 'Gyan Mudra', {
    en: { name: `Gesture of Knowledge`, s2: `Touch the tip of each index finger to the tip of the thumb, making a soft circle.`, why: `It is the classic gesture for meditation. The index finger stands for the individual self and the thumb for universal consciousness, so joining them is a reminder of what the practice is for.`, ben: `Traditionally said to sharpen concentration and memory and to calm a restless mind. It also simply gives the hands a still place to rest.`, hist: `It is the gesture most often seen in images of meditating yogis, and a closely related teaching gesture appears in Buddhist art from the early centuries of the common era.` },
    hi: { name: `ज्ञान की मुद्रा`, s2: `हर हाथ की तर्जनी के सिरे को अँगूठे के सिरे से मिलाकर एक कोमल घेरा बनाएँ।`, why: `यह ध्यान की प्रमुख मुद्रा है। तर्जनी व्यक्ति की आत्मा और अँगूठा परम चेतना का प्रतीक है, इसलिए इन्हें मिलाना अभ्यास के उद्देश्य की याद दिलाता है।`, ben: `परंपरा में माना जाता है कि यह एकाग्रता और स्मृति को तेज़ करती है और चंचल मन को शांत करती है। यह हाथों को टिकने की एक स्थिर जगह भी देती है।`, hist: `ध्यान करते योगियों के चित्रों में यही मुद्रा सबसे अधिक दिखती है, और इससे मिलती-जुलती उपदेश मुद्रा ईसवी सन् की आरंभिक सदियों की बौद्ध कला में मिलती है।` },
    es: { name: `Gesto del Conocimiento`, s2: `Une la punta de cada dedo índice con la punta del pulgar, formando un círculo suave.`, why: `Es el gesto clásico de la meditación. El índice representa el yo individual y el pulgar la conciencia universal, así que unirlos recuerda para qué sirve la práctica.`, ben: `La tradición dice que afina la concentración y la memoria y calma la mente inquieta. Además, da a las manos un lugar quieto donde descansar.`, hist: `Es el gesto que más se ve en las imágenes de yoguis meditando, y un gesto de enseñanza muy parecido aparece en el arte budista de los primeros siglos de nuestra era.` } });
  mudra('prithvi', 'पृथ्वी मुद्रा', 'pṛthvī mudrā', 'Prithvi Mudra', {
    en: { name: `Gesture of Earth`, s2: `Touch the tip of each ring finger to the tip of the thumb.`, why: `In the yogic five-element scheme the ring finger stands for earth and the thumb for fire. Joining them is meant to strengthen the earth element: stability and steadiness.`, ben: `Traditionally said to build strength and patience and to steady you when you feel scattered.` },
    hi: { name: `पृथ्वी की मुद्रा`, s2: `हर हाथ की अनामिका के सिरे को अँगूठे के सिरे से मिलाएँ।`, why: `योग की पंचतत्व व्यवस्था में अनामिका पृथ्वी और अँगूठा अग्नि का प्रतीक है। इन्हें मिलाने का उद्देश्य पृथ्वी तत्व, यानी स्थिरता और दृढ़ता, को बढ़ाना है।`, ben: `परंपरा में माना जाता है कि यह शक्ति और धैर्य बढ़ाती है और बिखरे हुए मन को स्थिर करती है।` },
    es: { name: `Gesto de la Tierra`, s2: `Une la punta de cada dedo anular con la punta del pulgar.`, why: `En el esquema yóguico de los cinco elementos, el anular representa la tierra y el pulgar el fuego. Unirlos busca reforzar el elemento tierra: estabilidad y firmeza.`, ben: `La tradición dice que da fuerza y paciencia y que centra cuando te sientes disperso.` } });
  mudra('varun', 'वरुण मुद्रा', 'varuṇa mudrā', 'Varun Mudra', {
    en: { name: `Gesture of Water`, s2: `Touch the tip of each little finger to the tip of the thumb.`, why: `The little finger stands for water. This gesture is meant to balance the water element, which tradition links with fluidity and with moisture in the body.`, ben: `Traditionally said to ease dryness and to encourage a sense of flow.` },
    hi: { name: `जल की मुद्रा`, s2: `हर हाथ की छोटी उँगली के सिरे को अँगूठे के सिरे से मिलाएँ।`, why: `छोटी उँगली जल का प्रतीक है। इस मुद्रा का उद्देश्य जल तत्व को संतुलित करना है, जिसे परंपरा तरलता और शरीर की नमी से जोड़ती है।`, ben: `परंपरा में माना जाता है कि यह रूखेपन को कम करती है और प्रवाह का भाव जगाती है।` },
    es: { name: `Gesto del Agua`, s2: `Une la punta de cada dedo meñique con la punta del pulgar.`, why: `El meñique representa el agua. Este gesto busca equilibrar el elemento agua, que la tradición asocia con la fluidez y con la humedad del cuerpo.`, ben: `La tradición dice que alivia la sequedad y favorece una sensación de fluidez.` } });
  mudra('akash', 'आकाश मुद्रा', 'ākāśa mudrā', 'Akash Mudra', {
    en: { name: `Gesture of Space`, s2: `Touch the tip of each middle finger to the tip of the thumb.`, why: `The middle finger stands for space, or ether. The gesture is meant to open a sense of inner spaciousness, and it is often used for listening and patience.`, ben: `Traditionally said to bring lightness, patience and a clear head.` },
    hi: { name: `आकाश की मुद्रा`, s2: `हर हाथ की मध्यमा के सिरे को अँगूठे के सिरे से मिलाएँ।`, why: `मध्यमा आकाश तत्व का प्रतीक है। इस मुद्रा का उद्देश्य भीतर खुलेपन का भाव जगाना है, और इसे अक्सर सुनने और धैर्य के अभ्यास में अपनाया जाता है।`, ben: `परंपरा में माना जाता है कि यह हल्कापन, धैर्य और स्पष्ट सोच लाती है।` },
    es: { name: `Gesto del Espacio`, s2: `Une la punta de cada dedo medio con la punta del pulgar.`, why: `El dedo medio representa el espacio, o éter. El gesto busca abrir una sensación de amplitud interior y se usa a menudo para la escucha y la paciencia.`, ben: `La tradición dice que aporta ligereza, paciencia y claridad mental.` } });
  mudra('prana', 'प्राण मुद्रा', 'prāṇa mudrā', 'Prana Mudra', {
    en: { name: `Gesture of Life Force`, s2: `Touch the tips of the ring finger and the little finger to the tip of the thumb on each hand.`, why: `Prana is the life force carried by the breath. Joining the earth and water fingers to the fire of the thumb is meant to awaken and circulate that energy.`, ben: `Traditionally said to lift tiredness and to build vitality and confidence.` },
    hi: { name: `प्राण की मुद्रा`, s2: `हर हाथ की अनामिका और छोटी उँगली के सिरों को अँगूठे के सिरे से मिलाएँ।`, why: `प्राण वह जीवन-शक्ति है जो साँस के साथ चलती है। पृथ्वी और जल की उँगलियों को अँगूठे की अग्नि से मिलाने का उद्देश्य इस ऊर्जा को जगाना और प्रवाहित करना है।`, ben: `परंपरा में माना जाता है कि यह थकान दूर करती है और स्फूर्ति तथा आत्मविश्वास बढ़ाती है।` },
    es: { name: `Gesto de la Fuerza Vital`, s2: `Une las puntas del anular y del meñique con la punta del pulgar en cada mano.`, why: `Prana es la fuerza vital que viaja con la respiración. Unir los dedos de la tierra y del agua con el fuego del pulgar busca despertar esa energía y hacerla circular.`, ben: `La tradición dice que disipa el cansancio y aumenta la vitalidad y la confianza.` } });
  mudra('apana', 'अपान मुद्रा', 'apāna mudrā', 'Apana Mudra', {
    en: { name: `Gesture of Downward Energy`, s2: `Touch the tips of the middle finger and the ring finger to the tip of the thumb on each hand.`, why: `Apana is the downward-moving energy that governs elimination and letting go. The gesture is meant to support that release.`, ben: `Traditionally said to aid digestion and elimination and to help you let go of what is not needed.` },
    hi: { name: `अपान की मुद्रा`, s2: `हर हाथ की मध्यमा और अनामिका के सिरों को अँगूठे के सिरे से मिलाएँ।`, why: `अपान नीचे की ओर चलने वाली वह ऊर्जा है जो निष्कासन और छोड़ने को सँभालती है। इस मुद्रा का उद्देश्य उसी को सहारा देना है।`, ben: `परंपरा में माना जाता है कि यह पाचन और निष्कासन में मदद करती है और जो ज़रूरी नहीं उसे छोड़ने में सहायक है।` },
    es: { name: `Gesto de la Energía Descendente`, s2: `Une las puntas del dedo medio y del anular con la punta del pulgar en cada mano.`, why: `Apana es la energía descendente que rige la eliminación y el soltar. El gesto busca apoyar esa liberación.`, ben: `La tradición dice que ayuda a la digestión y a la eliminación, y a soltar lo que no hace falta.` } });
  mudra('vayu', 'वायु मुद्रा', 'vāyu mudrā', 'Vayu Mudra', {
    en: { name: `Gesture of Air`, s2: `Fold each index finger down so its tip rests at the base of the thumb, then press the thumb gently over the folded finger.`, why: `The index finger stands for air. Folding it under the thumb is meant to quieten an excess of the air element, which tradition links with restlessness.`, ben: `Traditionally said to settle nervousness and a fidgety mind.` },
    hi: { name: `वायु की मुद्रा`, s2: `हर हाथ की तर्जनी को मोड़कर उसका सिरा अँगूठे की जड़ पर टिकाएँ, फिर अँगूठे से मुड़ी उँगली को हल्का दबाएँ।`, why: `तर्जनी वायु का प्रतीक है। इसे अँगूठे के नीचे मोड़ने का उद्देश्य बढ़े हुए वायु तत्व को शांत करना है, जिसे परंपरा बेचैनी से जोड़ती है।`, ben: `परंपरा में माना जाता है कि यह घबराहट और चंचल मन को शांत करती है।` },
    es: { name: `Gesto del Aire`, s2: `Dobla cada dedo índice hasta que su punta toque la base del pulgar y presiona suavemente el pulgar sobre el dedo doblado.`, why: `El índice representa el aire. Doblarlo bajo el pulgar busca calmar un exceso del elemento aire, que la tradición asocia con la inquietud.`, ben: `La tradición dice que calma el nerviosismo y la mente agitada.` } });
  mudra('surya', 'सूर्य मुद्रा', 'sūrya mudrā', 'Surya Mudra', {
    en: { name: `Gesture of the Sun`, s2: `Fold each ring finger down to the base of the thumb, then press the thumb gently over the folded finger.`, why: `Folding the earth finger under the fire of the thumb is meant to reduce heaviness and raise the fire element: warmth and energy.`, ben: `Traditionally said to warm the body and stir sluggish energy.` },
    hi: { name: `सूर्य की मुद्रा`, s2: `हर हाथ की अनामिका को मोड़कर अँगूठे की जड़ तक लाएँ, फिर अँगूठे से मुड़ी उँगली को हल्का दबाएँ।`, why: `पृथ्वी की उँगली को अँगूठे की अग्नि के नीचे मोड़ने का उद्देश्य भारीपन घटाना और अग्नि तत्व, यानी ऊष्मा और ऊर्जा, को बढ़ाना है।`, ben: `परंपरा में माना जाता है कि यह शरीर को गरम करती है और सुस्त ऊर्जा को जगाती है।` },
    es: { name: `Gesto del Sol`, s2: `Dobla cada dedo anular hasta la base del pulgar y presiona suavemente el pulgar sobre el dedo doblado.`, why: `Doblar el dedo de la tierra bajo el fuego del pulgar busca reducir la pesadez y avivar el elemento fuego: calor y energía.`, ben: `La tradición dice que calienta el cuerpo y despierta la energía perezosa.` } });
  out.push({ id: 'anjali', sa: 'अंजलि मुद्रा', iast: 'añjali mudrā', rom: 'Anjali Mudra', group: 'mudra', kind: 'body', level: 1, hold: 5, t: {
    en: { name: `Gesture of Reverence`, how: [`Sit or stand tall.`, `Bring your palms together in front of your heart, fingers pointing up.`, `Press the hands evenly, leave a little hollow between the palms, and bow your head slightly.`], why: `It is the gesture of greeting and respect, the namaste. Joining the two hands stands for bringing the two sides of yourself together at the heart.`, ben: `Centres attention, evens out the two sides of the body, and marks the beginning and end of practice.`, hist: `One of the oldest gestures in Indian culture, shown in sculpture for more than two thousand years and still used every day as a greeting across South Asia.`, care: `Keep the shoulders soft and the elbows relaxed.` },
    hi: { name: `नमस्कार की मुद्रा`, how: [`सीधे बैठें या खड़े हों।`, `हथेलियों को हृदय के सामने जोड़ें, उँगलियाँ ऊपर की ओर।`, `दोनों हाथों को बराबर दबाएँ, हथेलियों के बीच थोड़ी जगह रहने दें, और सिर को हल्का झुकाएँ।`], why: `यह अभिवादन और सम्मान की मुद्रा है, यानी नमस्ते। दोनों हाथों को जोड़ना अपने दोनों पक्षों को हृदय पर एक करने का प्रतीक है।`, ben: `यह ध्यान को केंद्र में लाती है, शरीर के दोनों ओर को संतुलित करती है, और अभ्यास के आरंभ और अंत को चिह्नित करती है।`, hist: `यह भारतीय संस्कृति की सबसे पुरानी मुद्राओं में से है, जो दो हज़ार से अधिक वर्षों से मूर्तियों में दिखती है और आज भी पूरे दक्षिण एशिया में रोज़ के अभिवादन में प्रयुक्त होती है।`, care: `कंधों को ढीला और कोहनियों को सहज रखें।` },
    es: { name: `Gesto de Reverencia`, how: [`Siéntate o ponte de pie, erguido.`, `Junta las palmas frente al corazón, con los dedos hacia arriba.`, `Presiona las manos por igual, deja un pequeño hueco entre las palmas e inclina un poco la cabeza.`], why: `Es el gesto de saludo y respeto, el namasté. Unir las dos manos simboliza reunir los dos lados de uno mismo en el corazón.`, ben: `Centra la atención, equilibra los dos lados del cuerpo y marca el comienzo y el final de la práctica.`, hist: `Es uno de los gestos más antiguos de la cultura india: aparece en la escultura desde hace más de dos mil años y se sigue usando a diario como saludo en todo el sur de Asia.`, care: `Mantén los hombros sueltos y los codos relajados.` } } });

  const breath = (id, sa, iast, rom, level, t) => out.push({ id, sa, iast, rom, group: 'breath', kind: 'breath', level, hold: 0, t });
  breath('belly', 'दीर्घ श्वास', 'dīrgha śvāsa', 'Dirgha Shvasa', 1, {
    en: { name: `Deep Belly Breathing`, how: [`Sit tall, or lie on your back. Rest one hand on your belly and the other on your chest.`, `Breathe in through your nose for a count of four. Let the belly swell first, then the ribs, then the upper chest.`, `Breathe out through your nose for a count of six. Let the chest fall, then the ribs, and draw the belly gently in.`, `Keep the breath smooth and silent, with no strain.`], hold: `Continue for ten rounds, or about three minutes.`, why: `It is the foundation of all breath work. It teaches you to use the diaphragm and the full capacity of the lungs instead of shallow chest breathing.`, ben: `Slows the heart rate, eases tension, and prepares the mind for meditation or sleep.`, hist: `Control of the breath, pranayama, is the fourth of the eight limbs of yoga set out in Patanjali's Yoga Sutras.`, care: `If you feel light-headed, return to normal breathing.` },
    hi: { name: `गहरी उदर श्वास`, how: [`सीधे बैठें या पीठ के बल लेटें। एक हाथ पेट पर और दूसरा छाती पर रखें।`, `चार की गिनती तक नाक से साँस लें। पहले पेट फूले, फिर पसलियाँ, फिर छाती का ऊपरी हिस्सा।`, `छह की गिनती तक नाक से साँस छोड़ें। पहले छाती नीचे आए, फिर पसलियाँ, और पेट हल्के से भीतर जाए।`, `साँस को सहज और बिना आवाज़ के रखें, कोई ज़ोर न लगाएँ।`], hold: `दस चक्र, यानी लगभग तीन मिनट तक जारी रखें।`, why: `यह सारे श्वास अभ्यास की नींव है। यह उथली छाती की साँस के बजाय डायाफ्राम और फेफड़ों की पूरी क्षमता का उपयोग करना सिखाती है।`, ben: `यह हृदय गति को धीमा करती है, तनाव घटाती है, और मन को ध्यान या नींद के लिए तैयार करती है।`, hist: `श्वास का नियंत्रण, यानी प्राणायाम, पतंजलि के योगसूत्रों में बताए गए योग के आठ अंगों में चौथा है।`, care: `सिर हल्का लगे तो सामान्य साँस पर लौट आएँ।` },
    es: { name: `Respiración abdominal profunda`, how: [`Siéntate erguido o túmbate boca arriba. Apoya una mano en el vientre y la otra en el pecho.`, `Inhala por la nariz contando hasta cuatro. Deja que se llene primero el vientre, luego las costillas y después la parte alta del pecho.`, `Exhala por la nariz contando hasta seis. Deja que baje el pecho, luego las costillas, y recoge suavemente el vientre.`, `Mantén la respiración suave y silenciosa, sin forzar.`], hold: `Continúa diez rondas, unos tres minutos.`, why: `Es la base de todo el trabajo de respiración. Enseña a usar el diafragma y toda la capacidad de los pulmones en lugar de la respiración superficial del pecho.`, ben: `Baja el ritmo del corazón, alivia la tensión y prepara la mente para la meditación o el sueño.`, hist: `El control de la respiración, pranayama, es el cuarto de los ocho miembros del yoga expuestos en los Yoga Sutras de Patanjali.`, care: `Si te mareas, vuelve a la respiración normal.` } });
  breath('nadi', 'नाड़ी शोधन', 'nāḍī śodhana', 'Nadi Shodhana', 1, {
    en: { name: `Alternate Nostril Breathing`, how: [`Sit tall. Fold the index and middle fingers of your right hand toward the palm.`, `Close your right nostril with your thumb and breathe in slowly through the left.`, `Close the left nostril with your ring finger, release the thumb, and breathe out through the right.`, `Breathe in through the right, close it, and breathe out through the left. That is one round.`], hold: `Continue for five to ten rounds, keeping the breath slow and even.`, why: `Nadi shodhana means cleansing the channels. It is meant to balance the two sides of the body and mind before meditation.`, ben: `Calms the nervous system, steadies attention, and evens out the breath.`, hist: `It is described in the Hatha Yoga Pradipika as the first breath practice to learn, used to purify the energy channels.`, care: `Never force the breath. Skip it when your nose is blocked.` },
    hi: { name: `अनुलोम-विलोम`, how: [`सीधे बैठें। दाएँ हाथ की तर्जनी और मध्यमा को हथेली की ओर मोड़ लें।`, `अँगूठे से दायाँ नथुना बंद करें और बाएँ से धीरे-धीरे साँस लें।`, `अनामिका से बायाँ नथुना बंद करें, अँगूठा हटाएँ, और दाएँ से साँस छोड़ें।`, `दाएँ से साँस लें, उसे बंद करें, और बाएँ से छोड़ें। यह एक चक्र हुआ।`], hold: `साँस को धीमा और समान रखते हुए पाँच से दस चक्र करें।`, why: `नाड़ी शोधन का अर्थ है नाड़ियों की शुद्धि। इसका उद्देश्य ध्यान से पहले शरीर और मन के दोनों पक्षों को संतुलित करना है।`, ben: `यह तंत्रिका तंत्र को शांत करता है, ध्यान को स्थिर करता है, और साँस को समान बनाता है।`, hist: `हठयोग प्रदीपिका में इसे सबसे पहले सीखा जाने वाला श्वास अभ्यास बताया गया है, जो नाड़ियों को शुद्ध करता है।`, care: `साँस पर कभी ज़ोर न लगाएँ। नाक बंद हो तो इसे न करें।` },
    es: { name: `Respiración alterna`, how: [`Siéntate erguido. Dobla los dedos índice y medio de la mano derecha hacia la palma.`, `Cierra la fosa nasal derecha con el pulgar e inhala despacio por la izquierda.`, `Cierra la fosa izquierda con el anular, suelta el pulgar y exhala por la derecha.`, `Inhala por la derecha, ciérrala y exhala por la izquierda. Eso es una ronda.`], hold: `Continúa de cinco a diez rondas, con la respiración lenta y pareja.`, why: `Nadi shodhana significa limpieza de los canales. Busca equilibrar los dos lados del cuerpo y de la mente antes de meditar.`, ben: `Calma el sistema nervioso, estabiliza la atención y empareja la respiración.`, hist: `El Hatha Yoga Pradipika la describe como la primera práctica de respiración que se aprende, usada para purificar los canales de energía.`, care: `Nunca fuerces la respiración. No la hagas con la nariz tapada.` } });
  breath('ujjayi', 'उज्जायी प्राणायाम', 'ujjāyī prāṇāyāma', 'Ujjayi Pranayama', 2, {
    en: { name: `Ocean Breath`, how: [`Sit tall with your mouth closed.`, `Gently narrow the back of your throat, as if fogging a mirror with your mouth shut.`, `Breathe in slowly through the nose with a soft ocean sound.`, `Breathe out just as slowly, keeping the same sound and the same length.`], hold: `Continue for ten breaths.`, why: `The slight narrowing of the throat slows the breath and makes it audible, giving the mind a sound to rest on. It is the breath used throughout flowing yoga.`, ben: `Lengthens the breath, builds gentle warmth, and keeps attention anchored.`, hist: `Ujjayi, the victorious breath, is one of the eight classical breath techniques listed in the Hatha Yoga Pradipika.`, care: `Keep the sound soft. If your throat feels tight or scratchy, relax it.` },
    hi: { name: `सागर श्वास`, how: [`मुँह बंद रखकर सीधे बैठें।`, `गले के पिछले हिस्से को हल्का सिकोड़ें, जैसे बंद मुँह से शीशे पर भाप छोड़ रहे हों।`, `नाक से धीरे-धीरे साँस लें, सागर जैसी धीमी आवाज़ के साथ।`, `उतनी ही धीमी गति से साँस छोड़ें, वही आवाज़ और वही लंबाई बनाए रखें।`], hold: `दस साँसों तक जारी रखें।`, why: `गले को हल्का सिकोड़ने से साँस धीमी और सुनाई देने वाली हो जाती है, जिससे मन को टिकने के लिए एक ध्वनि मिलती है। प्रवाही योग में पूरे समय यही साँस चलती है।`, ben: `यह साँस को लंबा करता है, हल्की ऊष्मा पैदा करता है, और ध्यान को टिकाए रखता है।`, hist: `उज्जायी, यानी विजयी श्वास, हठयोग प्रदीपिका में बताए गए आठ शास्त्रीय प्राणायामों में से एक है।`, care: `आवाज़ धीमी रखें। गला कसा या खुरदरा लगे तो उसे ढीला छोड़ दें।` },
    es: { name: `Respiración oceánica`, how: [`Siéntate erguido con la boca cerrada.`, `Estrecha suavemente el fondo de la garganta, como si empañaras un espejo con la boca cerrada.`, `Inhala despacio por la nariz con un suave sonido de océano.`, `Exhala igual de despacio, con el mismo sonido y la misma duración.`], hold: `Continúa durante diez respiraciones.`, why: `El leve estrechamiento de la garganta hace la respiración más lenta y audible, y da a la mente un sonido en el que descansar. Es la respiración que acompaña todo el yoga fluido.`, ben: `Alarga la respiración, genera un calor suave y mantiene anclada la atención.`, hist: `Ujjayi, la respiración victoriosa, es una de las ocho técnicas clásicas de respiración que enumera el Hatha Yoga Pradipika.`, care: `Mantén el sonido suave. Si notas la garganta tensa o irritada, relájala.` } });
  breath('bhramari', 'भ्रामरी प्राणायाम', 'bhrāmarī prāṇāyāma', 'Bhramari Pranayama', 1, {
    en: { name: `Humming Bee Breath`, how: [`Sit tall and close your eyes.`, `Close your ears gently with your thumbs or index fingers.`, `Breathe in through your nose.`, `As you breathe out, hum steadily like a bee with your lips closed, until the breath is finished.`], hold: `Repeat five to seven times.`, why: `Bhramari is named after the black bee. The humming draws the senses inward and fills the head with one steady sound.`, ben: `Soothes agitation and anger, relieves tension in the face and jaw, and prepares the mind for sleep or meditation.`, hist: `It is described in both the Hatha Yoga Pradipika and the Gheranda Samhita.`, care: `Press the ears only lightly. Avoid it with an ear infection.` },
    hi: { name: `भौंरे की गुंजन श्वास`, how: [`सीधे बैठें और आँखें बंद करें।`, `अँगूठों या तर्जनी से कानों को हल्के से बंद करें।`, `नाक से साँस लें।`, `साँस छोड़ते हुए होंठ बंद रखकर भौंरे की तरह लगातार गुंजन करें, जब तक साँस पूरी न हो जाए।`], hold: `पाँच से सात बार दोहराएँ।`, why: `भ्रामरी का नाम काले भौंरे पर है। गुंजन इंद्रियों को भीतर खींचता है और सिर को एक स्थिर ध्वनि से भर देता है।`, ben: `यह बेचैनी और क्रोध को शांत करता है, चेहरे और जबड़े का तनाव घटाता है, और मन को नींद या ध्यान के लिए तैयार करता है।`, hist: `इसका वर्णन हठयोग प्रदीपिका और घेरंड संहिता, दोनों में मिलता है।`, care: `कानों को बहुत हल्का दबाएँ। कान में संक्रमण हो तो इसे न करें।` },
    es: { name: `Respiración de la abeja`, how: [`Siéntate erguido y cierra los ojos.`, `Tápate los oídos suavemente con los pulgares o los índices.`, `Inhala por la nariz.`, `Al exhalar, zumba de forma continua como una abeja, con los labios cerrados, hasta terminar el aire.`], hold: `Repite de cinco a siete veces.`, why: `Bhramari toma su nombre de la abeja negra. El zumbido lleva los sentidos hacia dentro y llena la cabeza de un solo sonido constante.`, ben: `Calma la agitación y el enfado, alivia la tensión de la cara y la mandíbula, y prepara la mente para dormir o meditar.`, hist: `Se describe tanto en el Hatha Yoga Pradipika como en el Gheranda Samhita.`, care: `Presiona los oídos muy poco. Evítala si tienes una infección de oído.` } });
  breath('kapal', 'कपालभाति', 'kapālabhāti', 'Kapalabhati', 3, {
    en: { name: `Skull-Shining Breath`, how: [`Sit tall with your hands on your knees, and take one full breath in.`, `Breathe out sharply through the nose by snapping your belly in.`, `Let the breath in happen by itself as the belly releases.`, `Repeat at a steady rhythm, about one breath a second.`], hold: `Do twenty pumps, then breathe normally. Repeat for up to three rounds.`, why: `Kapalabhati is a cleansing practice. The quick, active out-breaths are meant to clear the airways and wake up the mind.`, ben: `Energises, strengthens the abdominal muscles, and clears stale air from the lungs.`, hist: `It is one of the six cleansing acts, the shatkarmas, described in the Hatha Yoga Pradipika.`, care: `Avoid it during pregnancy, and with high blood pressure, heart disease, a hernia or recent abdominal surgery. Stop if you feel dizzy.` },
    hi: { name: `कपाल को चमकाने वाली श्वास`, how: [`हाथ घुटनों पर रखकर सीधे बैठें और एक पूरी साँस भीतर लें।`, `पेट को झटके से भीतर खींचते हुए नाक से तेज़ी से साँस छोड़ें।`, `पेट ढीला होते ही साँस को अपने आप भीतर आने दें।`, `स्थिर लय में दोहराएँ, लगभग एक सेकंड में एक साँस।`], hold: `बीस बार करें, फिर सामान्य साँस लें। अधिकतम तीन चक्र दोहराएँ।`, why: `कपालभाति एक शुद्धि क्रिया है। तेज़, सक्रिय रूप से छोड़ी गई साँसों का उद्देश्य श्वास मार्ग को साफ़ करना और मन को जगाना है।`, ben: `यह स्फूर्ति देती है, पेट की मांसपेशियों को मज़बूत करती है, और फेफड़ों से बासी हवा निकालती है।`, hist: `यह हठयोग प्रदीपिका में बताई गई छह शुद्धि क्रियाओं, यानी षट्कर्मों, में से एक है।`, care: `गर्भावस्था, उच्च रक्तचाप, हृदय रोग, हर्निया या हाल की पेट की सर्जरी में इसे न करें। चक्कर आए तो रुक जाएँ।` },
    es: { name: `Respiración del cráneo brillante`, how: [`Siéntate erguido con las manos en las rodillas y haz una inhalación completa.`, `Exhala con fuerza por la nariz metiendo el vientre de golpe.`, `Deja que la inhalación ocurra sola cuando el vientre se suelta.`, `Repite a un ritmo constante, más o menos una respiración por segundo.`], hold: `Haz veinte bombeos y después respira con normalidad. Repite hasta tres rondas.`, why: `Kapalabhati es una práctica de limpieza. Las exhalaciones rápidas y activas buscan despejar las vías respiratorias y despertar la mente.`, ben: `Da energía, fortalece los músculos abdominales y expulsa el aire viciado de los pulmones.`, hist: `Es uno de los seis actos de limpieza, los shatkarmas, descritos en el Hatha Yoga Pradipika.`, care: `Evítala durante el embarazo y con hipertensión, enfermedad cardíaca, hernia o cirugía abdominal reciente. Para si te mareas.` } });
  window.YOGA_POSES.push(...out);
})();
