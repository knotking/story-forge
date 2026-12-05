/* The welcome: a short animated opening that says what story-forge is and what it can do, shown the first time the studio is opened.
   Seven scenes drawn in SVG, staged in depth (CSS 3D): the view flies from one scene into the next and leans with the pointer.
   It has music, made in the browser (it starts on the first click or key press; the Sound button turns it off).
   Skip (or Esc) closes it at any moment and opens the app; the arrow keys, a click or the dots move through it.
   It can be played again from the first step of the guide, or with sfWelcome.start(). Loaded by studio.html before guide.js. */
(() => {
  const SEEN = 'sf-welcome', P = 1100, NS = 'http://www.w3.org/2000/svg';
  const seen = () => { try { return localStorage.getItem(SEEN) === '1'; } catch (e) { return true; } };
  const calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const svg = (inner, cls = '', vb = '0 0 1200 700') => `<svg class="${cls}" xmlns="${NS}" viewBox="${vb}" preserveAspectRatio="xMidYMid slice" aria-hidden="true">${inner}</svg>`;
  const layer = (z, inner, cls = '') => `<div class="wl-l ${cls}" style="--z:${z}px;--s:${((P - z) / P * (z < 0 ? 1.14 : 1)).toFixed(3)}">${inner}</div>`;

  /* ---- drawings ---- */
  const girl = (x, y, s = 1) => `<g transform="translate(${x} ${y}) scale(${s})"><g class="wl-bob">
    <ellipse cx="0" cy="4" rx="34" ry="7" fill="#0003"/><rect x="-13" y="-34" width="10" height="36" rx="5" fill="#f2c9a5"/><rect x="3" y="-34" width="10" height="36" rx="5" fill="#f2c9a5"/>
    <path d="M-30-30 L0-112 L30-30Z" fill="#f4c430" stroke="#1a1410" stroke-width="4" stroke-linejoin="round"/>
    <circle cx="-34" cy="-128" r="13" fill="#6b3a1e"/><circle cx="34" cy="-128" r="13" fill="#6b3a1e"/>
    <circle cx="0" cy="-132" r="32" fill="#f2c9a5" stroke="#1a1410" stroke-width="4"/><path d="M-32-136 A32 32 0 0 1 32-136 Q0-150-32-136Z" fill="#6b3a1e"/>
    <circle cx="-11" cy="-130" r="4" fill="#1a1410"/><circle cx="11" cy="-130" r="4" fill="#1a1410"/><path d="M-9-118 Q0-110 9-118" fill="none" stroke="#1a1410" stroke-width="3" stroke-linecap="round"/></g></g>`;
  const kitten = (x, y, s = 1) => `<g transform="translate(${x} ${y}) scale(${s})"><g class="wl-bob" style="animation-delay:-.5s">
    <ellipse cx="0" cy="3" rx="26" ry="5" fill="#0003"/><path class="wl-tail" d="M22-14 Q48-20 42-48" fill="none" stroke="#8d93a6" stroke-width="8" stroke-linecap="round"/>
    <ellipse cx="0" cy="-16" rx="24" ry="17" fill="#9aa0b4" stroke="#1a1410" stroke-width="3.5"/><path d="M-30-48 L-26-70 L-12-56Z M-2-56 L10-70 L14-48Z" fill="#9aa0b4" stroke="#1a1410" stroke-width="3.5" stroke-linejoin="round"/>
    <circle cx="-8" cy="-42" r="19" fill="#9aa0b4" stroke="#1a1410" stroke-width="3.5"/><circle cx="-15" cy="-44" r="3" fill="#1a1410"/><circle cx="-1" cy="-44" r="3" fill="#1a1410"/><path d="M-11-36 l3 3 l3-3" fill="none" stroke="#1a1410" stroke-width="2.5"/></g></g>`;
  const tree = (x, y, s, c) => `<g transform="translate(${x} ${y}) scale(${s})"><rect x="-9" y="-70" width="18" height="74" rx="6" fill="#6a4a2c"/><circle cx="0" cy="-110" r="58" fill="${c}"/><circle cx="-38" cy="-84" r="38" fill="${c}"/><circle cx="38" cy="-84" r="40" fill="${c}"/><circle cx="-14" cy="-124" r="26" fill="#fff2" /></g>`;
  const ICON = {
    film: `<rect x="8" y="22" width="48" height="32" rx="4" fill="#2a2f3a" stroke="#fff" stroke-width="3"/><path d="M8 22 L52 8 L56 18 L12 30Z" fill="#fff"/><path d="M20 19 l8-3 M32 15 l8-3 M44 11 l6-2" stroke="#2a2f3a" stroke-width="5"/><path d="M27 31 L42 38 L27 46Z" fill="#fff"/>`,
    book: `<path d="M32 16 Q18 8 6 12 V50 Q18 46 32 54 Q46 46 58 50 V12 Q46 8 32 16Z" fill="#2a2f3a" stroke="#fff" stroke-width="3" stroke-linejoin="round"/><path d="M32 16 V54" stroke="#fff" stroke-width="3"/><circle cx="45" cy="28" r="5" fill="#fff"/>`,
    brush: `<path d="M50 6 L58 14 L30 44 L20 46 L22 36Z" fill="#fff"/><path d="M18 42 Q6 44 8 58 Q22 58 22 46Z" fill="#fff"/><path d="M6 20 q10-8 20 0 t20 0" fill="none" stroke="#fff" stroke-width="3" opacity=".6"/>`,
    pixel: `<g fill="#fff"><rect x="24" y="6" width="16" height="16"/><rect x="16" y="22" width="32" height="20"/><rect x="8" y="26" width="8" height="12"/><rect x="48" y="26" width="8" height="12"/><rect x="18" y="42" width="10" height="16"/><rect x="36" y="42" width="10" height="16"/></g><rect x="28" y="11" width="3" height="3" fill="#2a2f3a"/><rect x="34" y="11" width="3" height="3" fill="#2a2f3a"/>`,
    shadow: `<circle cx="44" cy="20" r="14" fill="#ffe9a8"/><circle cx="50" cy="16" r="12" fill="#2a2f3a" opacity=".55"/><circle cx="22" cy="24" r="7" fill="#fff"/><path d="M22 31 L12 56 H32Z" fill="#fff"/><path d="M22 36 L6 28 M22 36 L40 44" stroke="#fff" stroke-width="4" stroke-linecap="round"/><path d="M6 28 V60 M40 44 V60" stroke="#fff" stroke-width="1.5" opacity=".7"/>`,
    marker: `<rect x="6" y="8" width="52" height="40" rx="3" fill="#fff"/><path d="M13 36 q6-14 12-4 t10-8" fill="none" stroke="#2a2f3a" stroke-width="3" stroke-linecap="round"/><path d="M38 34 h12" stroke="#e23b3b" stroke-width="3" stroke-linecap="round"/><path d="M34 24 L52 42 L58 60 L46 52 L30 32Z" fill="#2a2f3a" stroke="#fff" stroke-width="2.5" stroke-linejoin="round"/>`,
    clay: `<ellipse cx="32" cy="40" rx="17" ry="18" fill="#fff"/><circle cx="32" cy="18" r="12" fill="#fff"/><ellipse cx="12" cy="38" rx="6" ry="9" fill="#fff"/><ellipse cx="52" cy="38" rx="6" ry="9" fill="#fff"/><circle cx="27" cy="17" r="2.6" fill="#2a2f3a"/><circle cx="37" cy="17" r="2.6" fill="#2a2f3a"/><path d="M27 23 q5 4 10 0" fill="none" stroke="#2a2f3a" stroke-width="2.4" stroke-linecap="round"/><path d="M24 44 q4-4 8 0 M33 50 q4-4 8 0" fill="none" stroke="#2a2f3a" stroke-width="1.6" opacity=".45"/>`,
    timeline: `<path d="M6 52 H58" stroke="#fff" stroke-width="4" stroke-linecap="round"/><rect x="9" y="34" width="12" height="14" rx="2" fill="#fff"/><rect x="26" y="22" width="12" height="26" rx="2" fill="#fff"/><rect x="43" y="8" width="12" height="40" rx="2" fill="#fff"/><circle cx="15" cy="52" r="4" fill="#2a2f3a" stroke="#fff" stroke-width="2.5"/><circle cx="32" cy="52" r="4" fill="#2a2f3a" stroke="#fff" stroke-width="2.5"/><circle cx="49" cy="52" r="4" fill="#2a2f3a" stroke="#fff" stroke-width="2.5"/>`,
    deck: `<rect x="7" y="10" width="50" height="34" rx="3" fill="#fff"/><path d="M14 19 H36 M14 26 H28" stroke="#2a2f3a" stroke-width="3" stroke-linecap="round"/><path d="M36 38 V30 M43 38 V24 M50 38 V18" stroke="#2a2f3a" stroke-width="4"/><path d="M32 44 V56 M20 58 H44" stroke="#fff" stroke-width="3.5" stroke-linecap="round"/>`,
    map: `<circle cx="32" cy="32" r="25" fill="#2a2f3a" stroke="#fff" stroke-width="3"/><path d="M14 24 q8-8 16-3 t6 12 q-6 8-12 3 t-10-12Z M40 18 q8 2 9 10 q-6 2-9-10Z M36 42 q8-2 10 4 q-5 5-10-4Z" fill="#fff" opacity=".85"/><path d="M44 6 a9 9 0 0 1 9 9 q0 7-9 17 q-9-10-9-17 a9 9 0 0 1 9-9Z" fill="#ff5a4e" stroke="#fff" stroke-width="2.5"/><circle cx="44" cy="15" r="3.2" fill="#fff"/>`,
    life: `<rect x="10" y="6" width="44" height="52" rx="3" fill="#2a2f3a" stroke="#fff" stroke-width="3"/><circle cx="32" cy="26" r="9" fill="#fff"/><path d="M16 52 Q32 30 48 52Z" fill="#fff"/><path d="M40 8 l-6 10 h7 l-6 10" fill="none" stroke="#ffd35a" stroke-width="3" stroke-linejoin="round"/>`,
  };
  const KINDS = [['film', 'Film', 'A narrated 3D animated film, with a cast that walks, talks and acts.', '#ff7a59'], ['book', 'Story book', 'An interactive 3D story to steer, tap and explore.', '#4c8dff'],
    ['brush', 'Cinematic', 'Hand-drawn 2D animation with painted backgrounds.', '#35c282'], ['pixel', 'Pixel story', 'Retro pixel art with chiptune music.', '#c77dff'], ['life', 'Life story', 'A dark, detailed cartoon biography, chapter by chapter.', '#e0a526'],
    ['clay', 'Claymation', 'Any 3D film as stop-motion clay.', '#e8734a'], ['shadow', 'Shadow puppet', 'Black silhouettes on a glowing paper screen.', '#b0703c'], ['marker', 'Whiteboard', 'A marker drawing that draws itself as it explains.', '#3aa0c8'], ['timeline', 'Tech timeline', 'Technology history as a 3D museum.', '#2fbcff'], ['map', 'Map story', 'A flying map where places light up as they are named.', '#2f9e8f'], ['deck', 'Presentation', 'Slides made by chat, edited by hand, narrated.', '#8d6bff']];
  const face = (x, skin, hair, top, extra = '') => `<g transform="translate(${x} 0)"><g class="wl-bob" style="animation-delay:${-x / 300}s"><path d="M-62 150 Q-60 78 0 78 Q60 78 62 150Z" fill="${top}" stroke="#1a1410" stroke-width="5"/>
    <circle cx="0" cy="20" r="56" fill="${skin}" stroke="#1a1410" stroke-width="5"/>${hair}<circle cx="-19" cy="22" r="6" fill="#1a1410"/><circle cx="19" cy="22" r="6" fill="#1a1410"/><circle cx="-17" cy="20" r="2" fill="#fff"/><circle cx="21" cy="20" r="2" fill="#fff"/>
    <ellipse class="wl-mouth" cx="0" cy="46" rx="11" ry="5" fill="#7a2a2a"/>${extra}</g></g>`;

  const SCENES = [
    {t: 4600, html: () =>
      layer(-520, svg(`<defs><radialGradient id="wlg1"><stop offset="0" stop-color="#ff7a59" stop-opacity=".55"/><stop offset="1" stop-color="#ff7a59" stop-opacity="0"/></radialGradient></defs><circle cx="600" cy="350" r="420" fill="url(#wlg1)"/>`)) +
      layer(-220, svg(`<g class="wl-float"><g transform="translate(190 190) rotate(-14)" opacity=".9"><g transform="scale(2.6)">${ICON.film}</g></g></g><g class="wl-float" style="animation-delay:-2s"><g transform="translate(900 120) rotate(10) scale(2.2)">${ICON.book}</g></g><g class="wl-float" style="animation-delay:-3.4s"><g transform="translate(960 430) rotate(-8) scale(2.4)">${ICON.pixel}</g></g><g class="wl-float" style="animation-delay:-1s"><g transform="translate(150 450) rotate(12) scale(2.2)">${ICON.brush}</g></g>`)) +
      layer(120, `<div class="wl-c"><div class="wl-mark wl-pop">story<span>-forge</span></div><div class="wl-big wl-rise" style="animation-delay:.5s">Say a story.<br><em>Watch it come alive.</em></div></div>`) +
      layer(260, svg(`<g class="wl-sparks">${Array.from({length: 14}, (_, i) => `<circle cx="600" cy="350" r="${3 + i % 3}" fill="${i % 2 ? '#ffd35a' : '#ff7a59'}" style="--a:${i * 26}deg;--d:${220 + (i * 53) % 190}px;animation-delay:${(i % 5) * .12}s"/>`).join('')}</g>`))},
    {t: 6200, html: () =>
      layer(-300, svg(`<circle cx="260" cy="200" r="260" fill="#4c8dff" opacity=".13"/><circle cx="980" cy="520" r="300" fill="#c77dff" opacity=".12"/>`)) +
      layer(0, `<div class="wl-c"><div class="wl-kick wl-rise">It starts with one sentence</div><div class="wl-bubble wl-pop" style="animation-delay:.3s"><span id="wlType"></span><i class="wl-caret"></i></div>
        <div class="wl-steps"><b data-i="0">✍ Script</b><b data-i="1">🎙 Voices</b><b data-i="2">🎵 Music</b><b data-i="3">🎬 Animation</b></div></div>`) +
      layer(200, `<div class="wl-c wl-low"><div class="wl-sub wl-rise" style="animation-delay:3.6s">No timeline. No keyframes. No code. <em>Just say it.</em></div></div>`),
     enter: root => { const el = root.querySelector('#wlType'), text = 'A girl called Luna finds a lost kitten in the park at sunset…'; let i = 0; el.textContent = '';
       const steps = [...root.querySelectorAll('.wl-steps b')]; steps.forEach(b => b.classList.remove('on'));
       const tick = setInterval(() => { el.textContent = text.slice(0, ++i); if (i >= text.length) { clearInterval(tick); steps.forEach((b, k) => timers.push(setTimeout(() => b.classList.add('on'), 250 + k * 380))); } }, calm ? 1 : 34); timers.push(tick); }},
    {t: 6400, html: () =>
      layer(-640, svg(`<defs><linearGradient id="wlsky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2b2a6e"/><stop offset=".55" stop-color="#e2617a"/><stop offset="1" stop-color="#ffc56b"/></linearGradient></defs><rect width="1200" height="700" fill="url(#wlsky)"/><circle cx="820" cy="430" r="90" fill="#ffe9a8"/><g fill="#fff" opacity=".8"><circle cx="150" cy="90" r="2.5"/><circle cx="340" cy="150" r="2"/><circle cx="520" cy="70" r="2.5"/><circle cx="1010" cy="110" r="2"/><circle cx="700" cy="170" r="1.8"/></g>`)) +
      layer(-380, svg(`<path d="M0 520 Q200 380 420 470 T820 440 T1200 480 V700 H0Z" fill="#5a3f7d"/>`)) +
      layer(-200, svg(`<path d="M0 560 Q300 470 600 540 T1200 520 V700 H0Z" fill="#3f7d5a"/>${tree(170, 548, 1.5, '#2f9a5c')}${tree(1040, 540, 1.7, '#278a50')}${tree(760, 530, 1, '#35a866')}`)) +
      layer(-40, svg(`<path d="M0 580 Q600 530 1200 580 V700 H0Z" fill="#2e6a48"/><ellipse cx="640" cy="606" rx="330" ry="30" fill="#6fc3e8" opacity=".75"/>${girl(470, 592, 1.2)}${kitten(680, 596, 1.2)}`)) +
      layer(150, svg(`<g fill="#1f5236"><path d="M-20 700 Q40 590 90 700Z"/><path d="M60 700 Q150 560 220 700Z"/><path d="M1000 700 Q1080 570 1150 700Z"/><path d="M1110 700 Q1180 600 1230 700Z"/></g>`)) +
      layer(230, `<div class="wl-c wl-top"><div class="wl-kick wl-rise">It builds the whole film</div><div class="wl-big sm wl-rise" style="animation-delay:.4s">A set. A cast. A camera.<br><em>Voices that speak your lines.</em></div></div>`)},
    {t: 7000, html: () =>
      layer(-300, svg(`<circle cx="600" cy="380" r="330" fill="#35c282" opacity=".1"/>`)) +
      layer(-330, `<div class="wl-ringbox"><div class="wl-ring" style="--n:${KINDS.length}">${KINDS.map(([ic, name, line, col], i) => `<div class="wl-card" style="--i:${i};--col:${col}"><svg viewBox="0 0 64 64" aria-hidden="true">${ICON[ic]}</svg><b>${name}</b><span>${line}</span></div>`).join('')}</div></div>`) +
      layer(240, `<div class="wl-c wl-top"><div class="wl-kick wl-rise">Eleven ways to tell it</div><div class="wl-big sm wl-rise" style="animation-delay:.3s">Pick a style. <em>Or add your own.</em></div></div>`)},
    {t: 6600, html: () =>
      layer(-320, svg(`<circle cx="260" cy="240" r="280" fill="#8d6bff" opacity=".14"/><circle cx="960" cy="520" r="280" fill="#2f9e8f" opacity=".13"/>`)) +
      layer(-60, svg(`<g transform="translate(241 236) scale(.92)"><rect width="780" height="400" rx="16" fill="#171a24" stroke="#ffffff38" stroke-width="2"/><rect width="780" height="40" rx="16" fill="#232838"/>
        ${['＋ Slide', 'Text', 'Picture', 'Video', 'Animation', '▶ Play'].map((w, i) => `<g transform="translate(${16 + i * 98} 9)"><rect width="88" height="22" rx="11" fill="${i === 5 ? '#8d6bff' : '#ffffff18'}"/><text x="44" y="15.5" font-size="11.5" font-weight="700" fill="#fff" text-anchor="middle" font-family="system-ui,sans-serif">${w}</text></g>`).join('')}
        ${[0, 1, 2, 3].map(i => `<rect x="14" y="${54 + i * 84}" width="112" height="70" rx="6" fill="${i === 1 ? '#fff' : '#ffffffb0'}" stroke="${i === 1 ? '#8d6bff' : 'none'}" stroke-width="4"/><path d="M26 ${72 + i * 84} h60 M26 ${86 + i * 84} h38" stroke="#2a2f3a" stroke-width="5" stroke-linecap="round" opacity=".7"/>`).join('')}
        <rect x="146" y="56" width="430" height="262" rx="8" fill="#fff"/><path d="M176 96 h220" stroke="#14161b" stroke-width="14" stroke-linecap="round"/><path d="M176 130 h150 M176 152 h180" stroke="#8a90a2" stroke-width="7" stroke-linecap="round"/>
        <g class="wl-bars">${[70, 112, 86, 150].map((h, i) => `<rect x="${196 + i * 52}" y="${290 - h}" width="34" height="${h}" rx="5" fill="${['#8d6bff', '#4c8dff', '#35c282', '#ff7a59'][i]}" style="animation-delay:${.5 + i * .18}s"/>`).join('')}</g>
        <g class="wl-float" style="animation-duration:3.4s"><g transform="translate(446 150) scale(1.5)"><path d="M32 6 q14 16 14 34 h-28 q0-18 14-34Z" fill="#4c8dff" stroke="#14161b" stroke-width="2.5"/><circle cx="32" cy="28" r="6" fill="#fff" stroke="#14161b" stroke-width="2.5"/><path d="M18 40 l-8 12 h10Z M46 40 l8 12 h-10Z" fill="#ff7a59" stroke="#14161b" stroke-width="2.5" stroke-linejoin="round"/><path class="wl-flame" d="M26 42 q6 20 12 0Z" fill="#ffd35a"/></g></g>
        <rect x="146" y="330" width="430" height="56" rx="8" fill="#ffffff14"/><text x="160" y="352" font-size="12" fill="#ffffff90" font-family="system-ui,sans-serif">Notes, read aloud by the narrator</text><path d="M160 368 h260" stroke="#ffffff50" stroke-width="5" stroke-linecap="round"/>
        <rect x="592" y="56" width="174" height="330" rx="8" fill="#ffffff10"/><rect x="604" y="70" width="150" height="46" rx="12" fill="#8d6bff"/><text x="616" y="89" font-size="11.5" fill="#fff" font-family="system-ui,sans-serif">Make slide 2 a chart</text><text x="616" y="105" font-size="11.5" fill="#fff" font-family="system-ui,sans-serif">of sales by month</text>
        <rect x="604" y="128" width="130" height="30" rx="12" fill="#ffffff26"/><text x="616" y="148" font-size="11.5" fill="#fff" font-family="system-ui,sans-serif">Done. Have a look.</text><rect x="604" y="344" width="150" height="30" rx="15" fill="#ffffff18" stroke="#ffffff40"/></g>`)) +
      layer(240, `<div class="wl-c wl-top"><div class="wl-kick wl-rise">Slides, too</div><div class="wl-big sm wl-rise" style="animation-delay:.3s">Ask for a deck. <em>Edit it like slides.</em><br>It narrates and plays itself.</div></div>`)},
    {t: 6200, html: () =>
      layer(-320, svg(`<circle cx="300" cy="500" r="280" fill="#e0a526" opacity=".12"/><circle cx="920" cy="220" r="260" fill="#ff7a59" opacity=".12"/>`)) +
      layer(-30, svg(`<g transform="translate(600 300)">${face(-330, '#f2c9a5', '<path d="M-56 12 A56 56 0 0 1 56 12 Q30-30 0-22 Q-30-30-56 12Z" fill="#2a1d14"/><path d="M-30 62 Q0 96 30 62 Q0 78-30 62Z" fill="#e8e8e8"/>', '#35507a')}${face(-110, '#c98e62', '<path d="M-58 20 A58 60 0 0 1 58 20 L58 70 Q44 20 0 4 Q-44 20-58 70Z" fill="#1a1410"/>', '#c7435a', '<g fill="none" stroke="#1a1410" stroke-width="4"><circle cx="-19" cy="22" r="14"/><circle cx="19" cy="22" r="14"/><path d="M-5 22h10"/></g>')}${face(110, '#b9c4d6', '<rect x="-6" y="-70" width="12" height="20" fill="#7d8798"/><circle cx="0" cy="-74" r="9" fill="#ff7a59"/>', '#7d8798')}${face(330, '#f6d7b8', '<circle cx="-50" cy="-22" r="20" fill="#c9732e"/><circle cx="50" cy="-22" r="20" fill="#c9732e"/><path d="M-56 12 A56 56 0 0 1 56 12 Q0-24-56 12Z" fill="#c9732e"/>', '#f4c430')}</g>
        <g class="wl-wave" transform="translate(600 520)">${Array.from({length: 41}, (_, i) => `<rect x="${(i - 20) * 16 - 4}" y="-30" width="8" height="60" rx="4" fill="${i % 2 ? '#ff7a59' : '#ffd35a'}" style="animation-delay:${-(i * 137 % 900) / 1000}s"/>`).join('')}</g>`)) +
      layer(240, `<div class="wl-c wl-top"><div class="wl-kick wl-rise">Characters you keep</div><div class="wl-big sm wl-rise" style="animation-delay:.3s">Make them from words, a photo or the web.<br><em>Give them a voice. Use them anywhere.</em></div></div>`)},
    {t: 0, html: () =>
      layer(-520, svg(`<defs><radialGradient id="wlg2"><stop offset="0" stop-color="#ffd35a" stop-opacity=".5"/><stop offset="1" stop-color="#ff7a59" stop-opacity="0"/></radialGradient></defs><circle cx="600" cy="350" r="460" fill="url(#wlg2)"/>`)) +
      layer(-160, svg(`<g class="wl-sparks slow">${Array.from({length: 18}, (_, i) => `<circle cx="600" cy="350" r="${3 + i % 4}" fill="${['#ffd35a', '#ff7a59', '#4c8dff', '#35c282'][i % 4]}" style="--a:${i * 20}deg;--d:${260 + (i * 71) % 240}px;animation-delay:${(i % 6) * .25}s"/>`).join('')}</g>`)) +
      layer(140, `<div class="wl-c"><div class="wl-kick wl-rise">Change anything by asking. Render. Share.</div><div class="wl-big wl-rise" style="animation-delay:.3s">Everyone has a story.<br><em>Now tell yours.</em></div>
        <button class="wl-go wl-pop" id="wlGo" style="animation-delay:.9s">Open the studio →</button><div class="wl-fine wl-rise" style="animation-delay:1.3s">A short guide will show you around.</div></div>`)},
  ];

  const CSS = `
  #wlRoot { position:fixed; inset:0; z-index:1000; overflow:hidden; perspective:${P}px; background:radial-gradient(120% 90% at 50% 40%, #1b1436 0%, #0b0d1a 60%, #05060c 100%); color:#fff; font:16px/1.4 system-ui,-apple-system,"Segoe UI",sans-serif; transition:opacity .55s, transform .55s; cursor:pointer; }
  #wlRoot.out { opacity:0; transform:scale(1.12); pointer-events:none; }
  #wlWorld, .wl-s, #wlStars { position:absolute; inset:0; transform-style:preserve-3d; }
  #wlWorld { transition:transform .35s ease-out; } #wlSway { position:absolute; inset:0; transform-style:preserve-3d; animation:wlSway 9s ease-in-out infinite; }
  .wl-s { transition:transform 1.15s cubic-bezier(.6,.05,.25,1), opacity .8s; } .wl-s.pre { transform:translateZ(-1500px); opacity:0; visibility:hidden; transition:none; } .wl-s.post { transform:translateZ(700px); opacity:0; pointer-events:none; visibility:hidden; transition:transform 1.15s cubic-bezier(.6,.05,.25,1), opacity .8s, visibility 0s 1.15s; }
  .wl-l { position:absolute; inset:0; transform-style:preserve-3d; transform:translateZ(var(--z)) scale(var(--s)); } .wl-l > svg { position:absolute; inset:0; width:100%; height:100%; overflow:visible; }
  #wlStars i { position:absolute; left:50%; top:50%; width:3px; height:3px; border-radius:50%; background:#fff; animation:wlFly linear infinite; opacity:0; }
  .wl-c { position:absolute; inset:0; display:flex; flex-direction:column; align-items:center; justify-content:center; gap:18px; text-align:center; padding:8vh 6vw; } .wl-c.wl-top { justify-content:flex-start; padding-top:11vh; gap:10px; } .wl-c.wl-low { justify-content:flex-end; padding-bottom:13vh; }
  .wl-mark { font-size:clamp(20px,2.6vw,34px); font-weight:800; letter-spacing:.02em; } .wl-mark span { color:#ff7a59; }
  .wl-big { font-size:clamp(34px,6.4vw,92px); font-weight:800; line-height:1.03; letter-spacing:-.02em; text-shadow:0 6px 40px #000a; } .wl-big.sm { font-size:clamp(26px,4.2vw,58px); }
  .wl-big em, .wl-sub em { font-style:normal; background:linear-gradient(90deg,#ffd35a,#ff7a59 55%,#ff5fa2); -webkit-background-clip:text; background-clip:text; color:transparent; }
  .wl-kick { font-size:clamp(12px,1.3vw,17px); font-weight:700; letter-spacing:.22em; text-transform:uppercase; color:#ffd35a; } .wl-sub { font-size:clamp(18px,2.4vw,32px); font-weight:700; text-shadow:0 4px 24px #000c; } .wl-fine { font-size:13px; color:#c9cbe0; }
  .wl-bubble { max-width:min(820px,84vw); min-height:2.6em; background:#fff; color:#14161b; border-radius:26px 26px 26px 6px; padding:20px 28px; font-size:clamp(18px,2.5vw,32px); font-weight:600; text-align:left; box-shadow:0 24px 70px #000a; }
  .wl-caret { display:inline-block; width:3px; height:1em; margin-left:3px; background:#ff7a59; vertical-align:-.12em; animation:wlBlink .8s steps(2) infinite; }
  .wl-steps { display:flex; gap:12px; flex-wrap:wrap; justify-content:center; } .wl-steps b { padding:9px 16px; border-radius:999px; background:#ffffff14; border:1px solid #ffffff2e; color:#ffffff80; font-size:clamp(13px,1.4vw,18px); transition:all .35s; transform:scale(.9); } .wl-steps b.on { background:#35c282; border-color:#35c282; color:#04210f; transform:scale(1.06); box-shadow:0 0 26px #35c28288; }
  .wl-ringbox { position:absolute; left:50%; top:60%; width:0; height:0; transform-style:preserve-3d; transform:translateZ(-230px); } .wl-ring { position:absolute; transform-style:preserve-3d; animation:wlSpin 17s linear infinite; }
  .wl-card { position:absolute; left:-125px; top:-150px; width:250px; height:300px; box-sizing:border-box; padding:22px 18px; border-radius:22px; background:linear-gradient(160deg, var(--col), #14161b 130%); border:1px solid #ffffff40; box-shadow:0 20px 60px #0009; display:flex; flex-direction:column; gap:8px; align-items:center; text-align:center; transform:rotateY(calc(var(--i) * 360deg / var(--n))) translateZ(540px); backface-visibility:hidden; }
  .wl-card svg { width:96px; height:96px; } .wl-card b { font-size:25px; } .wl-card span { font-size:14.5px; line-height:1.35; color:#fffffff0; }
  .wl-go { font:inherit; font-size:clamp(18px,2vw,26px); font-weight:800; padding:16px 34px; border-radius:999px; border:0; cursor:pointer; color:#231008; background:linear-gradient(90deg,#ffd35a,#ff7a59); box-shadow:0 12px 50px #ff7a5988; } .wl-go:hover { filter:brightness(1.08); } .wl-go:focus-visible, #wlSkip:focus-visible, #wlDots button:focus-visible { outline:3px solid #fff; outline-offset:3px; }
  #wlSkip { position:absolute; right:18px; top:16px; z-index:5; font:inherit; font-size:14px; padding:8px 16px; border-radius:999px; border:1px solid #ffffff55; background:#0008; color:#fff; cursor:pointer; } #wlSkip:hover { background:#fff; color:#14161b; }
  #wlSound { position:absolute; right:112px; top:16px; z-index:5; font:inherit; font-size:14px; padding:8px 16px; border-radius:999px; border:1px solid #ffffff55; background:#0008; color:#fff; cursor:pointer; } #wlSound:hover { background:#fff; color:#14161b; } #wlSound.wait { border-color:#ffd35a; color:#ffd35a; animation:wlPulse 1.4s ease-in-out infinite; } #wlSound:focus-visible { outline:3px solid #fff; outline-offset:3px; }
  #wlDots { position:absolute; left:0; right:0; bottom:20px; z-index:5; display:flex; gap:9px; justify-content:center; } #wlDots button { width:34px; height:6px; padding:0; border:0; border-radius:3px; background:#ffffff38; cursor:pointer; overflow:hidden; } #wlDots button.done { background:#ffffffb0; } #wlDots button i { display:block; height:100%; width:0; background:#ff7a59; } #wlDots button.on i { animation:wlFill var(--t) linear forwards; }
  #wlHint { position:absolute; left:18px; bottom:16px; z-index:5; font-size:12px; color:#ffffff80; }
  .wl-s.on .wl-pop { animation:wlPop .7s cubic-bezier(.2,1.4,.4,1) both; } .wl-s.on .wl-rise { animation:wlRise .8s ease-out both; } .wl-s:not(.on) .wl-pop, .wl-s:not(.on) .wl-rise { opacity:0; }
  .wl-bob { animation:wlBob 1.6s ease-in-out infinite; } .wl-tail { transform-origin:22px -14px; animation:wlTail 1.1s ease-in-out infinite alternate; } .wl-float { animation:wlFloat 6s ease-in-out infinite; } .wl-mouth { animation:wlTalk .34s ease-in-out infinite alternate; transform-box:fill-box; transform-origin:center; }
  .wl-bars rect { transform-box:fill-box; transform-origin:bottom; } .wl-s.on .wl-bars rect { animation:wlGrow .7s cubic-bezier(.2,1.3,.4,1) both; } .wl-flame { transform-box:fill-box; transform-origin:top; animation:wlTalk .18s ease-in-out infinite alternate; }
  .wl-wave rect { transform-box:fill-box; transform-origin:center; animation:wlWave .9s ease-in-out infinite alternate; }
  .wl-sparks circle { transform-box:fill-box; opacity:0; } .wl-s.on .wl-sparks circle { animation:wlSpark 1.5s ease-out .35s both; } .wl-s.on .wl-sparks.slow circle { animation:wlSpark 3.2s ease-out infinite; }
  @keyframes wlFly { 0% { transform:translate3d(var(--x),var(--y),-1700px); opacity:0; } 12% { opacity:.9; } 100% { transform:translate3d(var(--x),var(--y),900px); opacity:.9; } }
  @keyframes wlSway { 0%,100% { transform:rotateY(-2.2deg) rotateX(1deg); } 50% { transform:rotateY(2.2deg) rotateX(-1deg); } }
  @keyframes wlPop { from { opacity:0; transform:scale(.6); } to { opacity:1; transform:none; } } @keyframes wlRise { from { opacity:0; transform:translateY(34px); } to { opacity:1; transform:none; } }
  @keyframes wlPulse { 50% { box-shadow:0 0 0 7px #ffd35a33; } } @keyframes wlBob { 50% { transform:translateY(-7px); } } @keyframes wlTail { to { transform:rotate(22deg); } } @keyframes wlFloat { 50% { transform:translateY(-22px) rotate(3deg); } } @keyframes wlTalk { to { transform:scaleY(2.4); } }
  @keyframes wlWave { from { transform:scaleY(.18); } to { transform:scaleY(1.25); } } @keyframes wlBlink { 50% { opacity:0; } } @keyframes wlSpin { to { transform:rotateY(-360deg); } } @keyframes wlFill { to { width:100%; } } @keyframes wlGrow { from { transform:scaleY(0); } to { transform:none; } }
  @keyframes wlSpark { 0% { opacity:1; transform:rotate(var(--a)) translateX(0) scale(1.4); } 100% { opacity:0; transform:rotate(var(--a)) translateX(var(--d)) scale(.3); } }
  @media (prefers-reduced-motion: reduce) { #wlStars, .wl-sparks { display:none; } #wlSound.wait, #wlSway, .wl-bob, .wl-tail, .wl-float, .wl-mouth, .wl-wave rect, .wl-ring { animation:none; } .wl-s { transition:opacity .4s; } .wl-s.pre, .wl-s.post { transform:none; }
    .wl-s.on .wl-pop, .wl-s.on .wl-rise { animation:none; opacity:1; } .wl-ring { transform:rotateY(-20deg); } }`;

  /* ---- music: a small tune made in the browser (no sound file). Warm chords, a plucked melody and a soft beat, with a chime on every
     new scene. A browser only lets a page make sound after a click or a key press, so it starts on the first one; the Sound button turns it off. */
  const SOUND = 'sf-welcome-sound', wantSound = () => { try { return localStorage.getItem(SOUND) !== '0'; } catch (e) { return true; } };
  const hz = n => 440 * Math.pow(2, (n - 69) / 12), BEAT = 60 / 104;
  const CHORDS = [[48, 60, 64, 67, 72], [43, 59, 62, 67, 71], [45, 60, 64, 69, 72], [41, 60, 65, 69, 72]];          // C, G, A minor, F: bass note, then the chord
  const TUNE = [[0, 2, 4, 2, 3, 2, 4, 2], [0, 2, 3, 2, 4, 2, 3, 1], [0, 2, 4, 2, 3, 2, 4, 2], [0, 1, 2, 3, 4, 3, 2, 1]];
  let ac = null, master = null, wet = null, beatAt = 0, beatNo = 0, pump = 0;
  function note(f, t, len, vol, type = 'triangle', to = master, attack = .01) {
    const o = ac.createOscillator(), g = ac.createGain(); o.type = type; o.frequency.value = f;
    g.gain.setValueAtTime(0.0001, t); g.gain.linearRampToValueAtTime(vol, t + attack); g.gain.exponentialRampToValueAtTime(0.0001, t + len);
    o.connect(g); g.connect(to); o.start(t); o.stop(t + len + .05); }
  function bar(k, t) { const c = CHORDS[k % 4], tune = TUNE[k % 4];
    c.slice(1, 4).forEach((n, i) => { note(hz(n), t, BEAT * 4.2, .05, 'sawtooth', wet, .5); note(hz(n) * 1.004, t, BEAT * 4.2, .04, 'triangle', master, .5); });      // the pad
    note(hz(c[0]), t, BEAT * 1.8, .22, 'sine'); note(hz(c[0]), t + BEAT * 2, BEAT * 1.6, .18, 'sine');                                                             // bass
    tune.forEach((d, i) => note(hz(c[1 + d % 4] + (d > 3 ? 12 : 0) + 12), t + i * BEAT / 2, .34, .07, 'triangle', wet));                                           // plucked melody
    for (let b = 0; b < 4; b++) { const o = ac.createOscillator(), g = ac.createGain(), tt = t + b * BEAT; o.frequency.setValueAtTime(120, tt); o.frequency.exponentialRampToValueAtTime(42, tt + .12);
      g.gain.setValueAtTime(b % 2 ? .1 : .2, tt); g.gain.exponentialRampToValueAtTime(0.0001, tt + .16); o.connect(g); g.connect(master); o.start(tt); o.stop(tt + .2); } }                    // soft kick
  function chime(big) { if (!ac || ac.state !== 'running') return; const t = ac.currentTime + .02; (big ? [72, 76, 79, 84, 88, 91] : [79, 84, 91]).forEach((n, i) => note(hz(n), t + i * (big ? .09 : .06), big ? 1.6 : .9, .08, 'sine', wet)); }
  function musicOn() {
    if (!wantSound() || !root) return; const AC = window.AudioContext || window.webkitAudioContext; if (!AC) return;
    if (!ac) { ac = new AC(); master = ac.createGain(); master.gain.value = 0.0001; const lp = ac.createBiquadFilter(); lp.type = 'lowpass'; lp.frequency.value = 5200; master.connect(lp); lp.connect(ac.destination);
      wet = ac.createGain(); const dl = ac.createDelay(1), fb = ac.createGain(); dl.delayTime.value = BEAT * .75; fb.gain.value = .32; wet.connect(master); wet.connect(dl); dl.connect(fb); fb.connect(dl); dl.connect(master); }
    ac.resume().then(() => { if (!root || pump || ac.state !== 'running') return; master.gain.cancelScheduledValues(ac.currentTime); master.gain.setValueAtTime(0.0001, ac.currentTime); master.gain.exponentialRampToValueAtTime(.8, ac.currentTime + 1.2);
      beatAt = ac.currentTime + .08; beatNo = 0; const run = () => { while (beatAt < ac.currentTime + .6) { bar(beatNo++, beatAt); beatAt += BEAT * 4; } }; run(); pump = setInterval(run, 200); sayDraw(); }).catch(() => {}); }
  function musicOff(fast) { clearInterval(pump); pump = 0; if (!ac) return; const a = ac, m = master, t = a.currentTime; m.gain.cancelScheduledValues(t); m.gain.setValueAtTime(Math.max(m.gain.value, 0.0001), t); m.gain.exponentialRampToValueAtTime(0.0001, t + (fast ? .25 : .9));
    ac = null; setTimeout(() => a.close().catch(() => {}), fast ? 400 : 1100); }
  function sayDraw() { const b = root && root.querySelector('#wlSound'); if (!b) return; const on = wantSound(), live = !!pump;
    b.textContent = !on ? '🔇 Sound off' : live ? '🔊 Sound on' : '🔈 Click for sound'; b.setAttribute('aria-pressed', String(on)); b.classList.toggle('wait', on && !live); }

  let root = null, at = -1, timer = 0, timers = [], back = null;
  const clear = () => { clearTimeout(timer); timers.forEach(t => { clearTimeout(t); clearInterval(t); }); timers = []; };

  function go(i) {
    if (!root || i === at || i < 0 || i >= SCENES.length) return; clear(); at = i;
    root.querySelectorAll('.wl-s').forEach((s, k) => { s.className = 'wl-s ' + (k < i ? 'post' : k > i ? 'pre' : 'on'); s.setAttribute('aria-hidden', String(k !== i)); });
    root.querySelectorAll('#wlDots button').forEach((b, k) => { b.className = k < i ? 'done' : k === i && SCENES[i].t ? 'on' : k === i ? 'done' : ''; b.style.setProperty('--t', SCENES[k].t + 'ms'); b.setAttribute('aria-current', String(k === i)); });
    const sc = SCENES[i]; if (sc.enter) sc.enter(root); chime(i === SCENES.length - 1);
    const last = i === SCENES.length - 1; root.querySelector('#wlSkip').textContent = last ? 'Close ✕' : 'Skip ✕'; root.querySelector('#wlHint').hidden = last;
    if (last) setTimeout(() => root && root.querySelector('#wlGo').focus({preventScroll: true}), calm ? 0 : 1000);
    if (sc.t) timer = setTimeout(() => go(i + 1), sc.t);
  }

  function keys(e) {
    if (!root) return; if (!pump && e.key !== 'Escape') musicOn();
    if (e.key === 'Escape') { e.preventDefault(); e.stopPropagation(); stop(); }
    else if (e.key === 'ArrowRight' || (e.key === ' ' && e.target.tagName !== 'BUTTON')) { e.preventDefault(); at < SCENES.length - 1 ? go(at + 1) : stop(); }
    else if (e.key === 'ArrowLeft') { e.preventDefault(); go(at - 1); }
    else if (e.key === 'Tab') { const b = [...root.querySelectorAll('button')].filter(x => x.offsetParent && !x.closest('[aria-hidden=true]')), k = b.indexOf(document.activeElement); e.preventDefault(); b[(k + (e.shiftKey ? b.length - 1 : 1)) % b.length].focus(); }
  }
  function lean(e) { if (!root || calm) return; const k = at === SCENES.length - 1 ? .2 : 1, x = (e.clientX / innerWidth - .5) * k, y = (e.clientY / innerHeight - .5) * k;      /* the last scene holds nearly still, so its button is easy to press */ root.querySelector('#wlWorld').style.transform = `rotateY(${(x * 9).toFixed(2)}deg) rotateX(${(-y * 6).toFixed(2)}deg)`; }

  function start() {
    if (root) return; back = document.activeElement; if (window.sfGuide) window.sfGuide.stop();
    if (!document.getElementById('wlCss')) { const st = Object.assign(document.createElement('style'), {id: 'wlCss', textContent: CSS}); document.head.appendChild(st); }
    root = Object.assign(document.createElement('div'), {id: 'wlRoot'}); root.setAttribute('role', 'dialog'); root.setAttribute('aria-modal', 'true'); root.setAttribute('aria-label', 'Welcome to story-forge');
    const stars = calm ? '' : Array.from({length: 70}, (_, i) => { const a = i * 2.399, r = 180 + (i * 97) % 900; return `<i style="--x:${(Math.cos(a) * r).toFixed(0)}px;--y:${(Math.sin(a) * r * .62).toFixed(0)}px;animation-duration:${4 + (i % 7) * .6}s;animation-delay:${-(i * 0.37 % 6).toFixed(2)}s"></i>`; }).join('');
    root.innerHTML = `<div id="wlWorld"><div id="wlSway"><div id="wlStars">${stars}</div>${SCENES.map(s => `<div class="wl-s pre">${s.html()}</div>`).join('')}</div></div>
      <button id="wlSkip" title="Close the welcome and open the studio">Skip ✕</button><button id="wlSound" aria-pressed="true" title="Turn the welcome's music on or off"></button><div id="wlHint">Click or press → for the next scene · Esc to skip</div>
      <div id="wlDots" role="group" aria-label="Scenes">${SCENES.map((_, i) => `<button aria-label="Scene ${i + 1} of ${SCENES.length}"><i></i></button>`).join('')}</div>`;
    document.body.appendChild(root); at = -1;
    root.querySelector('#wlSound').onclick = e => { e.stopPropagation(); const on = !(wantSound() && pump); try { localStorage.setItem(SOUND, on ? '1' : '0'); } catch (x) {} on ? musicOn() : musicOff(true); sayDraw(); };
    root.addEventListener('pointerdown', () => { if (!pump) musicOn(); }, true); sayDraw(); if (!navigator.userActivation || navigator.userActivation.hasBeenActive) musicOn();                    // plays at once when a click opened the welcome; else on the first click or key
    root.querySelector('#wlSkip').onclick = e => { e.stopPropagation(); stop(); }; root.querySelector('#wlGo').onclick = e => { e.stopPropagation(); stop(); };
    root.querySelectorAll('#wlDots button').forEach((b, i) => b.onclick = e => { e.stopPropagation(); go(i); });
    root.onclick = e => { if (at < SCENES.length - 1) return go(at + 1);
      const g = root.querySelector('#wlGo').getBoundingClientRect();          // inside the tilted 3D scene the browser can hand the click to the layer behind the button, so it is caught here by position
      if (e.clientX >= g.left - 6 && e.clientX <= g.right + 6 && e.clientY >= g.top - 6 && e.clientY <= g.bottom + 6) stop(); };
    addEventListener('keydown', keys, true); addEventListener('pointermove', lean);
    root.querySelector('#wlSkip').focus({preventScroll: true}); requestAnimationFrame(() => requestAnimationFrame(() => go(0)));
  }

  function stop() {
    if (!root) return; clear(); musicOff(); try { localStorage.setItem(SEEN, '1'); } catch (e) {}
    removeEventListener('keydown', keys, true); removeEventListener('pointermove', lean);
    const r = root; root = null; r.classList.add('out'); setTimeout(() => r.remove(), 600); if (back && back.focus) back.focus();
    setTimeout(() => window.sfGuide && window.sfGuide.auto && window.sfGuide.auto(), 900);          // the guide follows the welcome
  }

  window.sfWelcome = {start, stop, open: () => !!root};
  if (!seen()) (document.body ? start() : addEventListener('DOMContentLoaded', start));
})();
