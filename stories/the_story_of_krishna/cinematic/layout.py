# Lays the narration out in time from the measured line lengths and writes src/beats.json.
# Cues: <shot> is where a shot starts, <shot>-s<k> where its k-th line starts. Run `cine the_story_of_krishna audio` first (it measures
# the lines into build/voice/manifest.json), then this, then `cine ... audio` again.
import json, os
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LEAD, GAP, TAIL = 0.8, 0.95, 1.0          # silence before a shot's first line, between its lines, and after its last
SHOTS = [
 ('title', [
  "यह कृष्ण की कथा है: आस्था की कथा, जो सदियों से कही और गाई जाती है।"]),
 ('kamsa', [
  "मथुरा नगरी में कंस नाम का एक क्रूर राजा राज करता था।",
  "कहते हैं कि उसकी बहन देवकी के विवाह के दिन आकाशवाणी हुई: देवकी की आठवीं संतान कंस का अंत करेगी।"]),
 ('prison', [
  "कंस ने देवकी और उनके पति वसुदेव को कारागार में डाल दिया, और उनकी संतानें छीन लीं।"]),
 ('birth', [
  "फिर घनघोर बरसात की एक आधी रात को आठवीं संतान ने जन्म लिया। नाम था कृष्ण।",
  "बेड़ियाँ खुल गईं, पहरेदार सो गए, और द्वार अपने आप खुल गए।"]),
 ('river', [
  "वसुदेव नन्हे कृष्ण को टोकरी में रखकर उफनती यमुना पार करने लगे।",
  "पीछे से शेषनाग ने फन फैलाकर बालक को वर्षा से बचाया।"]),
 ('gokul', [
  "गोकुल गाँव में उन्होंने बालक को नंद की पत्नी यशोदा के पास लिटा दिया।",
  "और यशोदा की नवजात बेटी को लेकर कारागार लौट आए।"]),
 ('butter', [
  "कृष्ण बड़े नटखट निकले। गाँव की कोई माखन की मटकी उनसे बचती नहीं थी।",
  "एक बार यशोदा ने उन्हें ऊखल से बाँधना चाहा, पर हर रस्सी ज़रा सी छोटी पड़ जाती।"]),
 ('meadow', [
  "वृंदावन के मैदानों में वे अपने बड़े भाई बलराम के साथ गायें चराते थे।",
  "कहते हैं कि जब वे बाँसुरी बजाते, तो सारा वन ठहरकर सुनने लगता।"]),
 ('kaliya', [
  "कालिया नाम के नाग ने यमुना का जल विषैला कर दिया था।",
  "बालक कृष्ण नदी में कूद पड़े, और उसके फनों पर नाचे, जब तक वह नदी छोड़कर चला नहीं गया।"]),
 ('govardhan', [
  "जब इंद्र ने गाँव पर मूसलाधार वर्षा की, तो कृष्ण ने गोवर्धन पर्वत को एक उँगली पर उठा लिया।",
  "सात दिन तक लोग और गायें उसके नीचे सुरक्षित रहे।"]),
 ('radha', [
  "वृंदावन के ही गीतों में राधा का नाम आता है, जिनसे कृष्ण को प्रेम था।",
  "कहते हैं कि पूर्णिमा की रात गोपियाँ उनकी बाँसुरी पर घेरा बनाकर नाचती थीं।"]),
 ('arena', [
  "कंस आकाशवाणी भूला नहीं था। उसने कृष्ण को मथुरा बुलाया, एक मल्लयुद्ध में, जो उनके लिए जाल था।",
  "पहलवान हार गए। फिर कंस भी गिरा। आकाशवाणी सच हुई।"]),
 ('freed', [
  "कृष्ण ने कारागार खोला, और अपने माता-पिता के चरण छुए।"]),
 ('dwarka', [
  "आगे चलकर वे अपने लोगों को पश्चिम के समुद्र तट पर ले गए, सोने की नगरी द्वारका में।"]),
 ('sudama', [
  "बचपन के निर्धन मित्र सुदामा उनसे मिलने आए। भेंट में बस मुट्ठी भर चावल थे।",
  "कृष्ण ने उन्हें बड़े प्रेम से खाया।"]),
 ('chariot', [
  "जब एक ही राजकुल में महायुद्ध छिड़ा, तो कृष्ण ने शस्त्र नहीं उठाया।",
  "वे अपने मित्र, धनुर्धर अर्जुन के सारथी बने।"]),
 ('gita', [
  "कुरुक्षेत्र में अर्जुन का मन डगमगा गया। वहाँ कृष्ण ने जो कहा, वही भगवद्गीता कहलाई।",
  "उसकी एक सीख, सरल शब्दों में: अपना कर्म करो, फल की चिंता मत करो।"]),
 ('forest', [
  "कहते हैं कि बहुत वर्षों बाद, एक वन में, एक शिकारी ने उनके चरण को हिरण समझकर बाण चला दिया।",
  "कृष्ण ने उसे क्षमा किया, और संसार से विदा ली।"]),
 ('festival', [
  "हर वर्ष जन्माष्टमी की आधी रात को उनका जन्म मनाया जाता है, और माखन की मटकियाँ ऊँची टाँगी जाती हैं।",
  "और कहीं न कहीं, एक बाँसुरी बजती रहती है।"]),
]
FIRST = 4.2                                                        # the title holds alone before the first line
EXTRA = {'festival': 6.0, 'birth': 0.5, 'govardhan': 0.6, 'arena': 0.6, 'gita': 1.0, 'forest': 1.4}   # extra hold at the end of a shot
man = os.path.join(D, 'build', 'voice', 'manifest.json')
have = {n['text']: n['d'] for n in json.load(open(man))} if os.path.exists(man) else {}
cues, nar, t, missing = {}, [], 0.0, 0
for name, lines in SHOTS:
    cues[name] = round(t, 2); t += FIRST if name == 'title' else LEAD
    for k, text in enumerate(lines):
        d = have.get(text)
        if d is None: missing += 1; d = len(text) / 12.5 + 0.4
        cues['%s-s%d' % (name, k + 1)] = round(t, 2); nar.append({'at': '%s-s%d' % (name, k + 1), 'text': text})
        t += d + (GAP if k < len(lines) - 1 else TAIL + EXTRA.get(name, 0))
dur = round(t, 1)
b = {'title': 'कृष्ण की कथा', 'hook': 'माखनचोर, जो अर्जुन का सारथी बना', 'duration': dur, 'fps': 24, 'cues': cues, 'narration': nar,
     'fadeOut': 2.5, 'subtitles': True, 'style': 'painted', 'poster': round(cues['meadow-s2'] + 2.0, 1),
     'voice': {'engine': 'piper', 'voice': 'hi_IN-priyamvada-medium', 'stretch': 1.1, 'pitch': 0.97}, 'mix': {'voice': 1.0, 'music': 0.8, 'effects': 0.7}}
json.dump(b, open(os.path.join(D, 'cinematic', 'src', 'beats.json'), 'w'), indent=2, ensure_ascii=False)
print('duration', dur, 'lines', len(nar), 'guessed', missing, 'words', sum(len(x.split()) for _, l in SHOTS for x in l))
for name, lines in SHOTS: print('%-10s %7.2f' % (name, cues[name]))
