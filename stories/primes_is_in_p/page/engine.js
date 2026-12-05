/* storyforge deck engine 2 */
/* The presentation engine: draws window.DECK (deck.js) as slides, in any of the styles in styles.css.
   Content belongs in deck.js; this file should not need changing for a new deck. No libraries, nothing from the web.
   Slides are laid out on a fixed 1280x720 sheet (720x1280 on a phone held upright) and scaled to the window,
   so a laptop, a projector and the PDF all show the same line breaks. */
(() => {
'use strict';
const STYLES = [
  ['corporate', 'Clean corporate'], ['keynote', 'Dark keynote'], ['poster', 'Bold poster'], ['editorial', 'Editorial magazine'],
  ['sketch', 'Hand-drawn sketchbook'], ['blueprint', 'Blueprint'], ['classroom', 'Playful classroom'], ['immersive', '3D immersive'], ['minimal', 'Minimal Japanese']
];
const MIN_FIT = 0.3, SVG = 'http://www.w3.org/2000/svg';
const TRANSITIONS = ['auto', 'none', 'fade', 'slide', 'zoom', 'flip', 'cube', 'morph'];
const ANIMS = ['fade', 'rise', 'drop', 'left', 'right', 'zoom', 'pop', 'spin', 'flip', 'draw'], LOOPS = ['float', 'pulse', 'sway', 'turn', 'blink'];
const SHAPES = ['rect', 'round', 'circle', 'line', 'arrow', 'star', 'bubble'];
const EMBED = !!window.DECK_EMBED;                                 // the studio's slide editor uses this file as a library and starts no viewer
const BASE = window.DECK_BASE || '', FILES = window.DECK_FILES || {};      // where the deck's files are; a one-file copy carries them inside itself
const Q = new URLSearchParams(location.search);
const MODE = EMBED ? 'embed' : Q.has('print') ? 'print' : Q.has('presenter') ? 'presenter' : Q.has('render') ? 'render' : 'view';
const RECORD = MODE === 'view' && Q.has('record');                 // the video export films the deck playing itself: no controls, sound written down, not played
const isStyle = s => STYLES.some(x => x[0] === s);
let D, SLIDES, DEFAULT_STYLE, EDIT = false;
function load(deck) {
  D = deck && typeof deck === 'object' ? deck : {title: 'No deck', slides: [{type: 'title', title: 'deck.js did not load', sub: 'Check deck.js for a typing mistake.'}]};
  const given = Array.isArray(D.slides) ? D.slides.filter(s => s && typeof s === 'object') : [];
  SLIDES = given.length ? given : [{type: 'title', title: D.title || 'An empty deck'}];
  DEFAULT_STYLE = isStyle(D.style) ? D.style : 'corporate';
  let css = document.getElementById('deckcss');                   // a deck's own extra CSS ("css" in deck.js)
  if (!css) { css = document.createElement('style'); css.id = 'deckcss'; document.head.appendChild(css); }
  css.textContent = typeof D.css === 'string' && !/@import|url\(\s*['"]?\s*(https?:)?\/\//i.test(D.css) ? D.css : '';
}
load(window.DECK);
const KEY = 'sf-deck:' + location.pathname;
const store = {                                                   // storage can be refused (file pages, private windows); the deck works without it
  get(s, k) { try { return JSON.parse(window[s].getItem(KEY + k)); } catch (e) { return null; } },
  set(s, k, v) { try { window[s].setItem(KEY + k, JSON.stringify(v)); } catch (e) {} }
};
/* ---------- small helpers ---------- */
const el = (tag, cls, html) => { const e = document.createElement(tag); if (cls) e.className = cls; if (html != null) e.innerHTML = html; return e; };
const svg = (tag, attrs, text) => { const e = document.createElementNS(SVG, tag); for (const k in attrs) e.setAttribute(k, attrs[k]); if (text != null) e.textContent = text; return e; };
const esc = s => String(s == null ? '' : s).replace(/[&<>"]/g, c => ({'&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;'}[c]));
const md = s => esc(s).replace(/\*\*(.+?)\*\*/g, '<b>$1</b>').replace(/`([^`]+)`/g, '<code>$1</code>');
const add = (to, tag, cls, text, path) => { if (text == null || text === '') return null; const e = el(tag, cls, md(text)); if (path && EDIT) { e.dataset.k = path; e._raw = String(text); } to.appendChild(e); return e; };
const ip = (base, i, x) => base + '.' + i + (x && typeof x === 'object' ? '.text' : '');          // where a list item's words are kept
const list = a => Array.isArray(a) ? a : [];
const item = x => typeof x === 'string' || typeof x === 'number' ? {text: String(x)} : x || {};
const fmt = (v, unit) => { const n = Number(v); if (!isFinite(n)) return String(v); const s = n.toLocaleString('en-US', {maximumFractionDigits: 2}); return !unit ? s : /^[$£€₹¥]$/.test(unit) ? unit + s : unit === '%' ? s + '%' : s + ' ' + unit; };
const localFile = src => typeof src === 'string' && !!src && !/^([a-z]+:|\/\/)/i.test(src);           // the deck never fetches anything from the web
const url = src => FILES[src] || BASE + src;
const fileOf = x => typeof x === 'string' ? x : x && typeof x === 'object' ? x.file || x.src || '' : '';
const colour = c => /^(accent|ink|muted|bg|line|c[1-6])$/.test(c) ? `var(--${c})` : /^#[0-9a-f]{3,8}$/i.test(c || '') ? c : '';
const num = (v, d) => isFinite(+v) && v !== '' && v != null ? +v : d;
const hash = t => { let h = 0x811c9dc5; for (const b of new TextEncoder().encode(t)) { h ^= b; h = Math.imul(h, 0x01000193) >>> 0; } return h.toString(16).padStart(8, '0'); };
const spoken = s => String(s.say != null ? s.say : s.notes || '').replace(/\*\*|`/g, '').replace(/\s+/g, ' ').trim();       // what the narrator reads: "say", else the notes
const sayOf = s => { const t = spoken(s), m = t && (window.DECK_SAY || {})[hash(t)]; return m && m.file ? m : null; };

/* ---------- one slide ---------- */
function picture(src, alt) {
  const box = el('div', 'picbox');
  if (!src || !localFile(src)) { box.appendChild(el('div', 'missing', esc(src ? 'Pictures must be files beside the deck: ' + src : 'No picture named'))); return box; }
  const img = el('img'); img.alt = alt || ''; img.src = url(src); img.decoding = 'sync'; img.draggable = false;
  img.onerror = () => { box.innerHTML = ''; box.appendChild(el('div', 'missing', esc('Picture not found: ' + src))); };
  box.appendChild(img); return box;
}
function column(c, cls, at) {
  const d = el('div', 'col card ' + (cls || '')); c = c || {};
  add(d, 'h3', '', c.heading, at + '.heading'); add(d, 'p', '', c.text, at + '.text');
  if (list(c.items).length) { const ul = el('ul', 'plain'); c.items.forEach((x, i) => add(ul, 'li', '', item(x).text, ip(at + '.items', i, x))); d.appendChild(ul); }
  add(d, 'p', 'verdict', c.verdict, at + '.verdict');
  return d;
}
const LAYOUT = {
  title(s, body, head) { const m = [s.by || D.author, s.date || D.date].filter(Boolean).join('  ·  '); add(head, 'p', 'meta', m); },
  section(s, body, head, n) {
    const num = s.number != null ? s.number : SLIDES.slice(0, n + 1).filter(x => x.type === 'section').length;
    head.insertBefore(el('div', 'secnum', esc(String(num).padStart(2, '0'))), head.firstChild);
  },
  bullets(s, body) {
    const ul = el('ol', 'bullets' + (list(s.items).length > 4 ? ' many' : ''));
    list(s.items).forEach((x, i) => { x = item(x); const li = el('li', 'card frag'); li.appendChild(el('span', 'n', String(i + 1)));
      const t = el('div', 't'); add(t, 'p', 'lead', x.text, ip('items', i, s.items[i])); add(t, 'p', 'detail', x.detail, 'items.' + i + '.detail'); li.appendChild(t); ul.appendChild(li); });
    body.appendChild(ul);
  },
  columns(s, body) {
    const cols = list(s.columns).length ? s.columns : [s.left, s.right];
    const g = el('div', 'cols n' + cols.length); cols.forEach((c, i) => g.appendChild(column(c, 'frag', list(s.columns).length ? 'columns.' + i : i ? 'right' : 'left'))); body.appendChild(g);
  },
  compare(s, body) {
    const g = el('div', 'cols n2 compare');
    ['left', 'right'].forEach(k => g.appendChild(column(s[k], 'frag ' + k + (s.highlight === k ? ' pick' : ''), k)));
    body.appendChild(g);
  },
  stat(s, body) {
    const stats = list(s.stats).length ? s.stats : [{value: s.value, label: s.label}];
    const g = el('div', 'stats n' + stats.length);
    stats.forEach((x, i) => { const d = el('div', 'stat card frag'), at = list(s.stats).length ? 'stats.' + i + '.' : ''; add(d, 'div', 'val', x.value, at + 'value'); add(d, 'p', 'lbl', x.label, at + 'label'); g.appendChild(d); });
    body.appendChild(g); add(body, 'p', 'under', s.text, 'text');
  },
  quote(s, body) {
    const q = el('figure', 'quote'); add(q, 'blockquote', '', s.text || ' ', 'text');
    const c = el('figcaption'); const who = add(c, 'span', 'who' + (s.by ? '' : ' missing'), s.by || 'Who said this? A quote needs a real name.', 'by'); if (who && !s.by) who._raw = ''; add(c, 'span', 'where', s.where, 'where'); q.appendChild(c); body.appendChild(q);
  },
  image(s, body, head) {
    if (list(s.images).length) {
      const g = el('div', 'gallery n' + s.images.length);
      s.images.forEach((x, i) => { const f = el('figure', 'card frag'); f.appendChild(picture(x.src, x.alt || x.caption)); add(f, 'figcaption', '', x.caption, 'images.' + i + '.caption'); g.appendChild(f); });
      body.appendChild(g); add(body, 'p', 'under', s.caption, 'caption'); return;
    }
    const w = el('div', 'withpic' + (s.side === 'left' ? ' picleft' : '') + (list(s.items).length || s.text ? '' : ' alone'));
    if (list(s.items).length || s.text) { const t = el('div', 'words'); add(t, 'p', '', s.text, 'text');
      if (list(s.items).length) { const ul = el('ul', 'plain'); s.items.forEach((x, i) => add(ul, 'li', 'frag', item(x).text, ip('items', i, x))); t.appendChild(ul); } w.appendChild(t); }
    const f = el('figure', 'card main'); f.appendChild(picture(s.image, s.alt || s.caption)); add(f, 'figcaption', '', s.caption, 'caption'); w.appendChild(f); body.appendChild(w);
  },
  timeline(s, body) {
    const ev = list(s.events), g = el('ol', 'timeline n' + ev.length);
    ev.forEach((x, i) => { const li = el('li', 'frag'), at = 'events.' + i + '.'; add(li, 'div', 'when', x.when, at + 'when'); li.appendChild(el('i', 'dot')); const c = el('div', 'card'); add(c, 'p', 'lead', x.what, at + 'what'); add(c, 'p', 'detail', x.detail, at + 'detail'); li.appendChild(c); g.appendChild(li); });
    g.style.setProperty('--count', ev.length); body.appendChild(g);
  },
  process(s, body) {
    const st = list(s.steps), g = el('ol', 'process n' + st.length);
    st.forEach((x, i) => { const one = typeof x === 'string'; x = one ? {name: x} : x || {}; const li = el('li', 'card frag'); li.appendChild(el('span', 'n', String(i + 1))); add(li, 'p', 'lead', x.name, 'steps.' + i + (one ? '' : '.name')); add(li, 'p', 'detail', x.detail, 'steps.' + i + '.detail'); g.appendChild(li); });
    g.style.setProperty('--count', st.length); body.appendChild(g);
  },
  table(s, body) {
    const w = el('div', 'tablewrap card'), t = el('table');
    if (list(s.head).length) { const tr = el('tr'); s.head.forEach((h, i) => add(tr, 'th', '', h == null || h === '' ? ' ' : h, 'head.' + i)); const th = el('thead'); th.appendChild(tr); t.appendChild(th); }
    const tb = el('tbody'); list(s.rows).forEach((r, j) => { const tr = el('tr', 'frag'); list(r).forEach((c, i) => add(tr, i ? 'td' : 'th', /^[\s$£€₹]*-?[\d,.]+%?$/.test(String(c)) ? 'num' : '', c == null || c === '' ? ' ' : c, 'rows.' + j + '.' + i)); tb.appendChild(tr); });
    t.appendChild(tb); w.appendChild(t); body.appendChild(w); add(body, 'p', 'under', s.caption, 'caption');
  },
  chart(s, body) { body.appendChild(chart(s)); add(body, 'p', 'under', s.caption, 'caption'); },
  code(s, body) {
    const w = el('div', 'codewrap card'); add(w, 'div', 'lang', s.language);
    const pre = el('pre'); pre.appendChild(el('code', '', esc(Array.isArray(s.code) ? s.code.join('\n') : s.code || ''))); w.appendChild(pre); body.appendChild(w); add(body, 'p', 'under', s.caption, 'caption');
  },
  closing(s, body) {
    if (list(s.items).length) { const ul = el('ul', 'next'); s.items.forEach((x, i) => add(ul, 'li', 'card frag', item(x).text, ip('items', i, x))); body.appendChild(ul); }
    add(body, 'div', 'cta', s.cta, 'cta'); add(body, 'p', 'under', s.text, 'text');
  },
  video(s, body) {
    const f = el('figure', 'card main vidbox'); f.appendChild(film(s.video, s)); add(f, 'figcaption', '', s.caption, 'caption'); body.appendChild(f);
  },
  quiz(s, body, head, n) {                    // one question; a tap shows whether it was right
    const ol = el('ol', 'options'), right = typeof s.answer === 'number' ? s.answer : list(s.options).findIndex(o => item(o).text === s.answer);
    list(s.options).forEach((o, i) => { const li = el('li', 'card frag opt'); li.appendChild(el('span', 'n', 'ABCDEFGH'[i] || String(i + 1))); add(li, 'p', 'lead', item(o).text, ip('options', i, o));
      li.onclick = e => { if (EDIT) return; e.stopPropagation(); QUIZ[n] = i; ol.querySelectorAll('.opt').forEach((x, k) => { x.classList.toggle('right', k === right); x.classList.toggle('wrong', k === i && i !== right); }); if (ex) ex.classList.remove('hidden'); };
      ol.appendChild(li); });
    body.appendChild(ol); const ex = add(body, 'p', 'under explain' + (EDIT || MODE === 'print' ? '' : ' hidden'), s.explain, 'explain');
    if (MODE === 'print' || (QUIZ[n] != null && !EDIT)) { const li = ol.children[QUIZ[n] != null ? QUIZ[n] : -1]; if (li) li.onclick({stopPropagation() {}}); else if (ol.children[right]) ol.children[right].classList.add('right'); }
  },
  poll(s, body, head, n) {                    // a show of hands counted on this screen: tap an answer, or press its number
    const votes = pollVotes(n, list(s.options).length), total = votes.reduce((a, b) => a + b, 0), ol = el('ol', 'options poll');
    list(s.options).forEach((o, i) => { const li = el('li', 'card frag opt'); li.appendChild(el('span', 'n', String(i + 1))); add(li, 'p', 'lead', item(o).text, ip('options', i, o));
      const bar = el('i', 'share'); bar.style.width = (total ? votes[i] / total * 100 : 0) + '%'; li.appendChild(bar); li.appendChild(el('b', 'votes', total ? String(votes[i]) : ''));
      li.onclick = e => { if (EDIT) return; e.stopPropagation(); vote(n, i); }; ol.appendChild(li); });
    body.appendChild(ol); add(body, 'p', 'under', s.text || (EDIT || MODE !== 'view' ? '' : total ? total + (total === 1 ? ' vote' : ' votes') + '  ·  press 0 to start again' : 'Tap an answer or press its number to count a vote'), s.text ? 'text' : '');
  }
};
const QUIZ = {};
function pollVotes(n, k) { const v = store.get('sessionStorage', ':poll:' + n); return Array.from({length: k}, (_, i) => (Array.isArray(v) && +v[i]) || 0); }
function vote(n, i) {
  const k = list(SLIDES[n].options).length, v = i < 0 ? Array(k).fill(0) : pollVotes(n, k); if (i >= k) return; if (i >= 0) v[i]++;
  store.set('sessionStorage', ':poll:' + n, v); if (current && +current.dataset.n === n) { current = null; paint(); }
}
function film(src, o) {                      // a video file beside the deck
  const box = el('div', 'picbox');
  if (!localFile(src)) { box.appendChild(el('div', 'missing', esc(src ? 'Videos must be files beside the deck: ' + src : 'No video named'))); return box; }
  const v = el('video'); v.src = url(src); v.playsInline = true; v.preload = 'metadata'; v.controls = o.controls !== false && !EDIT; v.loop = !!o.loop; v.muted = !!o.muted;
  if (localFile(o.poster)) v.poster = url(o.poster);
  if (num(o.from, 0) > 0) v.addEventListener('loadedmetadata', () => { v.currentTime = num(o.from, 0); }, {once: true});
  v._auto = o.autoplay !== false; v.onerror = () => { box.innerHTML = ''; box.appendChild(el('div', 'missing', esc('Video not found or not playable: ' + src))); };
  v.onclick = e => e.stopPropagation(); box.appendChild(v); return box;
}

/* ---------- ready-made animated drawings: "art" on an element. They take the style's colours and loop by themselves ---------- */
const gear = (cx, cy, r, n, cls) => `<g class="${cls}" style="transform-origin:${cx}px ${cy}px"><circle cx="${cx}" cy="${cy}" r="${r}" class="f1"/>` + Array.from({length: n}, (_, i) => `<rect x="${cx - r * .16}" y="${cy - r * 1.3}" width="${r * .32}" height="${r * .5}" rx="2" class="f1" transform="rotate(${i * 360 / n} ${cx} ${cy})"/>`).join('') + `<circle cx="${cx}" cy="${cy}" r="${r * .38}" class="fb"/></g>`;
const ART = {
  rocket: () => `<g class="a-bob"><path class="f2 a-flame" d="M88 142h24l-12 38z"/><path class="f1" d="M100 22c22 22 28 60 20 104H80c-8-44-2-82 20-104z"/><circle cx="100" cy="74" r="13" class="fb"/><path class="f2" d="M80 104l-22 30 22-8zM120 104l22 30-22-8z"/></g><g class="a-streak"><rect x="34" y="20" width="4" height="26" rx="2" class="f3"/><rect x="160" y="60" width="4" height="34" rx="2" class="f3"/><rect x="48" y="110" width="4" height="22" rx="2" class="f3"/><rect x="148" y="140" width="4" height="26" rx="2" class="f3"/></g>`,
  gears: () => gear(76, 84, 44, 10, 'a-cw') + gear(142, 138, 28, 8, 'a-ccw'),
  growth: () => `<path class="s3" d="M24 172h156"/>` + [[36, 46], [72, 70], [108, 96], [144, 128]].map(([x, h], i) => `<rect x="${x}" y="${172 - h}" width="24" height="${h}" rx="3" class="f1 a-grow" style="--d:${i * .18}s"/>`).join('') + `<path class="s2 a-draw" pathLength="1" style="--d:.7s" d="M30 124l40-26 34 10 62-62"/><path class="s2 a-draw" pathLength="1" style="--d:1.3s" d="M140 44h28v28"/>`,
  check: () => `<circle cx="100" cy="100" r="74" class="s1 a-draw" pathLength="1"/><path class="s2 a-draw" pathLength="1" style="--d:.6s" d="M64 102l26 26 48-56"/>`,
  bulb: () => `<g class="a-rays">` + [-80, -52, -26, 0, 26, 52, 80].map(r => `<path class="s2" d="M100 8v16" transform="rotate(${r} 100 88)"/>`).join('') + `</g><path class="f2 a-glow" d="M100 40a46 46 0 0 1 28 82c-6 6-8 12-8 20H80c0-8-2-14-8-20a46 46 0 0 1 28-82z"/><rect x="80" y="148" width="40" height="12" rx="5" class="f1"/><rect x="86" y="164" width="28" height="10" rx="5" class="f1"/>`,
  orbit: () => `<circle cx="100" cy="100" r="24" class="f2 a-glow"/><circle cx="100" cy="100" r="52" class="s3"/><circle cx="100" cy="100" r="82" class="s3"/><g class="a-cw" style="transform-origin:100px 100px"><circle cx="152" cy="100" r="9" class="f1"/></g><g class="a-ccw slow" style="transform-origin:100px 100px"><circle cx="100" cy="18" r="13" class="f1"/><circle cx="118" cy="10" r="4" class="f3"/></g>`,
  wave: () => [0, 1, 2].map(i => `<path class="s${i + 1} a-wave" style="--d:${-i * .7}s" d="M-200 ${78 + i * 24}q25-30 50 0t50 0 50 0 50 0 50 0 50 0 50 0 50 0 50 0 50 0 50 0 50 0"/>`).join(''),
  confetti: () => Array.from({length: 26}, (_, i) => `<rect x="${(i * 53) % 190 + 4}" y="${-14 - (i * 29) % 40}" width="${6 + i % 3 * 2}" height="${10 + i % 4 * 2}" rx="1.5" class="f${i % 3 + 1} a-fall" style="--d:${-(i * .37 % 3.2).toFixed(2)}s;--r:${i * 47 % 360}deg;--t:${(2.6 + i % 5 * .35).toFixed(2)}s"/>`).join(''),
  target: () => `<circle cx="92" cy="108" r="72" class="s3"/><circle cx="92" cy="108" r="72" class="f1" opacity=".16"/><circle cx="92" cy="108" r="48" class="s1"/><circle cx="92" cy="108" r="24" class="f1"/><g class="a-dart"><path class="s2" d="M92 108l72-72"/><path class="f2" d="M150 26l26-10-10 26-18 2z"/></g>`,
  pulse: () => `<path class="s3" d="M10 100h180"/><path class="s2 a-beat" pathLength="1" d="M10 100h44l12-34 18 72 16-96 16 80 10-22h54"/>`,
  clock: () => `<circle cx="100" cy="100" r="78" class="s1"/>` + Array.from({length: 12}, (_, i) => `<path class="s3" d="M100 30v${i % 3 ? 8 : 16}" transform="rotate(${i * 30} 100 100)"/>`).join('') + `<path class="s2 a-ccw slow rev" style="transform-origin:100px 100px" d="M100 100V58"/><path class="s1 a-cw" style="transform-origin:100px 100px" d="M100 100V38"/><circle cx="100" cy="100" r="7" class="f2"/>`,
  people: () => [[52, 0], [100, .15], [148, .3]].map(([x, d], i) => `<g class="a-hop" style="--d:${d}s"><circle cx="${x}" cy="${i === 1 ? 62 : 78}" r="${i === 1 ? 20 : 16}" class="f${i === 1 ? 2 : 1}"/><path class="f${i === 1 ? 2 : 1}" d="M${x - (i === 1 ? 30 : 24)} 172c0-${i === 1 ? 52 : 40} ${i === 1 ? 60 : 48}-${i === 1 ? 52 : 40} ${i === 1 ? 60 : 48} 0z"/></g>`).join('')
};
const artSvg = name => `<svg viewBox="0 0 200 200" class="art art-${name}" aria-hidden="true">${ART[name]()}</svg>`;

/* ---------- a drawing kept as a file or written into the deck: scripts and anything that reaches outside are removed ---------- */
function cleanSvg(text) {
  text = String(text || ''); if (!/<svg[^>]*\sxmlns=/.test(text)) text = text.replace(/<svg/, '<svg xmlns="http://www.w3.org/2000/svg"');
  const doc = new DOMParser().parseFromString(text, 'image/svg+xml'), root = doc.documentElement;
  if (!root || root.nodeName.toLowerCase() !== 'svg' || doc.querySelector('parsererror')) return null;
  root.querySelectorAll('script, foreignObject, iframe, object, embed, audio, video, link, meta').forEach(e => e.remove());
  [root, ...root.querySelectorAll('*')].forEach(e => { for (const a of [...e.attributes]) { const n = a.name.toLowerCase(), v = a.value.trim();
    if (n.startsWith('on') || ((n === 'href' || n === 'xlink:href' || n === 'src') && !/^(#|data:image\/(png|jpeg|gif|webp);)/i.test(v)) || (/url\(/i.test(v) && !/url\(\s*['"]?#/i.test(v)) || /javascript:/i.test(v)) e.removeAttribute(a.name); }
    if (e.nodeName.toLowerCase() === 'style' && /@import|url\(\s*['"]?\s*(?!#)/i.test(e.textContent)) e.remove(); });
  if (!root.getAttribute('viewBox') && root.getAttribute('width') && root.getAttribute('height')) root.setAttribute('viewBox', `0 0 ${parseFloat(root.getAttribute('width'))} ${parseFloat(root.getAttribute('height'))}`);
  root.removeAttribute('width'); root.removeAttribute('height');
  return document.importNode(root, true);
}
const SVG_TEXT = {};                                               // drawings already fetched, by file name
function drawing(e, box) {
  const put = text => { const g = cleanSvg(text); box.innerHTML = ''; if (g) { box.appendChild(g); if (box._drawn) box._drawn(); } else box.appendChild(el('div', 'missing', 'This drawing is not a valid SVG')); };
  if (e.code) return put(e.code);
  if (!localFile(e.src)) return box.appendChild(el('div', 'missing', esc(e.src ? 'Drawings must be files beside the deck: ' + e.src : 'No drawing named')));
  if (SVG_TEXT[e.src]) return put(SVG_TEXT[e.src]);
  const img = el('img'); img.alt = e.alt || ''; img.src = url(e.src); img.draggable = false; box.appendChild(img);      // shown at once; replaced by the real drawing when it can be read (a page opened from a folder cannot)
  fetch(url(e.src)).then(r => r.ok ? r.text() : Promise.reject()).then(t => { SVG_TEXT[e.src] = t; if (box.isConnected || EDIT) put(t); }).catch(() => {});
}
function shape(e) {
  const kind = SHAPES.includes(e.shape) ? e.shape : 'rect', fill = colour(e.fill) || 'var(--accent)', d = el('div', 'shape sh-' + kind);
  if (kind === 'line' || kind === 'arrow') d.innerHTML = `<svg viewBox="0 0 100 20" preserveAspectRatio="none" aria-hidden="true"><path d="M0 10H${kind === 'arrow' ? 90 : 100}" stroke="${fill}" stroke-width="5" vector-effect="non-scaling-stroke" fill="none"/></svg>` + (kind === 'arrow' ? `<i style="border-left-color:${fill}"></i>` : '');
  else if (kind === 'star') d.innerHTML = `<svg viewBox="0 0 100 100" aria-hidden="true"><path fill="${fill}" d="M50 4l13 31 34 3-26 22 8 33-29-18-29 18 8-33L4 38l34-3z"/></svg>`;
  else d.style.background = fill;
  return d;
}

/* ---------- things placed freely on a slide: "elements". Positions and sizes are percentages of the slide ---------- */
function element(e, i) {
  e = e && typeof e === 'object' ? e : {}; const kind = ['text', 'image', 'video', 'svg', 'art', 'shape'].includes(e.kind) ? e.kind : e.art ? 'art' : e.shape ? 'shape' : e.code ? 'svg' : 'text';
  const w = el('div', 'el k-' + kind); w.dataset.i = i; if (e.id) w.dataset.mid = 'el:' + e.id;
  const x = num(e.x, 35), y = num(e.y, 35), wd = num(e.w, 30), ht = num(e.h, kind === 'text' ? 0 : 30);
  w.style.cssText = `left:${x}%;top:${y}%;width:${wd}%;` + (ht ? `height:${ht}%;` : '') + (num(e.rot, 0) ? `rotate:${num(e.rot, 0)}deg;` : '') + (num(e.opacity, 1) < 1 ? `opacity:${num(e.opacity, 1)};` : '') + (e.back ? 'z-index:0;' : '');
  const inner = el('div', 'in'); w.appendChild(inner);
  if (kind === 'text') { const t = add(inner, 'div', 'tx', e.text || ' ', 'elements.' + i + '.text'); t.style.fontSize = num(e.size, 1) + 'em'; if (colour(e.color)) t.style.color = colour(e.color); if (['center', 'right'].includes(e.align)) t.style.textAlign = e.align; if (e.bold) t.style.fontWeight = 700; if (e.display) t.style.fontFamily = 'var(--display)'; }
  else if (kind === 'image') { const p = picture(e.src, e.alt); if (e.cover) p.classList.add('cover'); if (e.round) p.classList.add('round'); inner.appendChild(p); }
  else if (kind === 'video') inner.appendChild(film(e.src, {...e, autoplay: e.autoplay === true}));
  else if (kind === 'art') { inner.innerHTML = ART[e.art] ? artSvg(e.art) : `<div class="missing">No drawing called ${esc(e.art)}</div>`; if (colour(e.color)) inner.style.setProperty('--accent', colour(e.color)); }
  else if (kind === 'svg') { if (colour(e.color)) inner.style.color = colour(e.color); if (e.anim === 'draw') inner._drawn = () => prepareDraw(inner); drawing(e, inner); }
  else { inner.appendChild(shape(e)); const t = add(inner, 'div', 'tx on', e.text, 'elements.' + i + '.text'); if (t) { t.style.fontSize = num(e.size, 1) + 'em'; if (colour(e.color)) t.style.color = colour(e.color); } }
  if (ANIMS.includes(e.anim)) w.classList.add('a-' + e.anim); if (LOOPS.includes(e.loop)) inner.classList.add('l-' + e.loop);
  if (num(e.delay, 0)) w.style.setProperty('--delay', num(e.delay, 0) + 's');
  w._e = e; w._step = Math.max(0, Math.round(num(e.step, 0)));
  if (e.anim === 'draw' && kind === 'art') prepareDraw(inner);
  return w;
}
function prepareDraw(box) {                   // "draw": every line of the drawing is traced, one after another, then the fills come in
  [...box.querySelectorAll('path, line, polyline, polygon, circle, ellipse, rect')].forEach((p, i) => { p.setAttribute('pathLength', '1'); p.classList.add('trace'); p.style.setProperty('--i', i); });
}

/* ---------- charts: HTML for bars and legends (so words wrap and auto-fit), SVG for lines and rings ---------- */
function seriesOf(s) {
  const series = list(s.series).length ? s.series : [{name: s.name || '', values: list(s.values)}];
  return {labels: list(s.labels).map(String), series: series.map(x => ({name: x.name || '', values: list(x.values).map(Number)}))};
}
function chart(s) {
  const kind = ['line', 'donut'].includes(s.chart) ? s.chart : 'bar', {labels, series} = seriesOf(s), unit = s.unit || '';
  const box = el('div', 'chart kind-' + kind);
  box.setAttribute('role', 'img');
  box.setAttribute('aria-label', (s.title ? s.title + '. ' : '') + series.map(x => (x.name ? x.name + ': ' : '') + labels.map((l, i) => l + ' ' + fmt(x.values[i], unit)).join(', ')).join('; '));
  const legend = () => { const l = el('div', 'legend'); series.forEach((x, k) => { const e = el('span', 'key'); e.appendChild(el('i', 'sw c' + (k + 1))); e.appendChild(el('span', '', esc(x.name))); l.appendChild(e); }); return l; };
  const all = series.flatMap(x => x.values).filter(isFinite);
  if (!all.length) { box.appendChild(el('div', 'missing', 'This chart has no numbers')); return box; }
  if (kind === 'donut') {
    const v = series[0].values.map(n => Math.max(0, n || 0)), total = v.reduce((a, b) => a + b, 0) || 1;
    const g = svg('svg', {viewBox: '0 0 200 200', class: 'ring', 'aria-hidden': 'true'}), R = 76, C = 2 * Math.PI * R; let off = 0;
    v.forEach((n, i) => { const len = n / total * C, gap = v.length > 1 ? 2 : 0;
      const c = svg('circle', {cx: 100, cy: 100, r: R, class: 'seg c' + (i % 6 + 1), 'stroke-dasharray': Math.max(0.5, len - gap) + ' ' + (C - Math.max(0.5, len - gap)), 'stroke-dashoffset': -off, transform: 'rotate(-90 100 100)'});
      c.appendChild(svg('title', {}, labels[i] + ': ' + fmt(n, unit))); g.appendChild(c); off += len; });
    if (s.center !== false) { g.appendChild(svg('text', {x: 100, y: 103, class: 'big'}, s.center || fmt(total, unit === '%' ? '%' : ''))); g.appendChild(svg('text', {x: 100, y: 126, class: 'small'}, s.centerLabel || 'total')); }
    box.appendChild(g);
    const l = el('ul', 'dlegend'); v.forEach((n, i) => { const li = el('li', 'frag'); li.appendChild(el('i', 'sw c' + (i % 6 + 1))); li.appendChild(el('span', 'name', md(labels[i]))); li.appendChild(el('b', '', esc(fmt(n, unit)) + (unit === '%' ? '' : ' <small>' + Math.round(n / total * 100) + '%</small>'))); l.appendChild(li); });
    box.appendChild(l); return box;
  }
  if (series.length > 1) box.appendChild(legend());
  if (kind === 'line') { box.appendChild(el('div', 'plot')); box._draw = () => drawLine(box.querySelector('.plot'), labels, series, unit, s); return box; }
  const lo = Math.min(0, ...all), hi = Math.max(0, ...all), span = hi - lo || 1;
  const across = s.horizontal != null ? s.horizontal : labels.length * series.length > 8 || labels.some(l => l.length > 14);
  const g = el('div', across ? 'hbars' : 'vbars'); if (series.length > 1) g.classList.add('multi');
  labels.forEach((label, i) => {
    const row = el('div', 'group frag'), bars = el('div', 'bars');
    series.forEach((x, k) => { const n = x.values[i] || 0, one = el('div', 'one'), bar = el('i', 'bar c' + (k + 1) + (s.highlight != null && series.length === 1 && s.highlight !== i && s.highlight !== label ? ' dim' : ''));
      bar.style[across ? 'width' : 'height'] = (Math.abs(n) / span * 100) + '%'; bar.title = (x.name ? x.name + ', ' : '') + label + ': ' + fmt(n, unit);
      const track = el('div', 'track'); track.appendChild(bar); const val = el('span', 'v', esc(fmt(n, unit)));
      if (across) { one.appendChild(track); one.appendChild(val); } else { one.appendChild(val); one.appendChild(track); }
      bars.appendChild(one); });
    const lab = el('div', 'x', md(label));
    if (across) { row.appendChild(lab); row.appendChild(bars); } else { row.appendChild(bars); row.appendChild(lab); }
    g.appendChild(row);
  });
  box.appendChild(g); return box;
}
function drawLine(plot, labels, series, unit, s) {
  const W = plot.clientWidth, H = plot.clientHeight; if (!W || !H) return;
  const fs = parseFloat(getComputedStyle(plot).fontSize), n = labels.length;
  const all = series.flatMap(x => x.values).filter(isFinite);
  let lo = Math.min(...all), hi = Math.max(...all); if (s.zero !== false) lo = Math.min(0, lo); if (hi === lo) hi = lo + 1;
  const rough = (hi - lo) / 4, p = Math.pow(10, Math.floor(Math.log10(rough))), tick = [1, 2, 2.5, 5, 10].map(m => m * p).find(m => m >= rough);
  lo = Math.floor(lo / tick) * tick; hi = Math.ceil(hi / tick) * tick;
  const ticks = []; for (let v = lo; v <= hi + tick / 2; v += tick) ticks.push(+v.toFixed(8));
  const g = svg('svg', {viewBox: `0 0 ${W} ${H}`, width: W, height: H, 'aria-hidden': 'true'}); plot.innerHTML = ''; plot.appendChild(g);
  const measure = t => { const e = svg('text', {x: 0, y: 0}, t); g.appendChild(e); const w = e.getBBox().width; e.remove(); return w; };
  const left = Math.max(...ticks.map(v => measure(fmt(v, unit)))) + fs * 0.7;
  const last = measure(labels[n - 1] || ''), right = Math.max(fs, last / 2 + 4, ...series.map(x => measure(fmt(x.values[n - 1], unit)) / 2 + 4));
  const slot = n > 1 ? (W - left - right) / (n - 1) : W - left - right;
  const every = Math.max(1, Math.ceil((Math.max(...labels.map(measure)) + fs * 0.8) / Math.max(1, slot)));      // too many names for the width: show every nth
  const top = fs * 1.5, bottom = fs * 2, x = i => left + (n > 1 ? i * slot : slot / 2), y = v => top + (H - top - bottom) * (1 - (v - lo) / (hi - lo));
  ticks.forEach(v => { g.appendChild(svg('line', {x1: left, x2: W - right, y1: y(v), y2: y(v), class: 'grid'})); g.appendChild(svg('text', {x: left - fs * 0.5, y: y(v) + fs * 0.33, class: 'ytick'}, fmt(v, unit))); });
  labels.forEach((l, i) => { if ((n - 1 - i) % every === 0) g.appendChild(svg('text', {x: x(i), y: H - fs * 0.45, class: 'xtick' + (i === 0 && x(i) - measure(l) / 2 < 0 ? ' start' : '')}, l)); });
  const placed = [];
  series.forEach((sr, k) => {
    g.appendChild(svg('path', {d: sr.values.map((v, i) => (i ? 'L' : 'M') + x(i) + ' ' + y(v)).join(' '), class: 'line c' + (k + 1)}));
    sr.values.forEach((v, i) => { const r = fs * 0.24;
      const m = k % 3 === 0 ? svg('circle', {cx: x(i), cy: y(v), r, class: 'pt c' + (k + 1)}) : k % 3 === 1 ? svg('rect', {x: x(i) - r, y: y(v) - r, width: 2 * r, height: 2 * r, class: 'pt c' + (k + 1)}) : svg('path', {d: `M${x(i)} ${y(v) - r * 1.3}l${r * 1.2} ${r * 2.2}h${-r * 2.4}z`, class: 'pt c' + (k + 1)});
      m.appendChild(svg('title', {}, (sr.name ? sr.name + ', ' : '') + labels[i] + ': ' + fmt(v, unit))); g.appendChild(m); });
    const peak = sr.values.indexOf(Math.max(...sr.values));
    [...new Set(series.length === 1 && n <= 8 ? sr.values.map((v, i) => i) : [n - 1, peak])].forEach(i => {      // selective direct labels, never on top of one another
      const t = fmt(sr.values[i], unit), w = measure(t), cx = x(i), cy = y(sr.values[i]) - fs * 0.6;
      if (placed.some(q => Math.abs(q.x - cx) < (q.w + w) / 2 + 4 && Math.abs(q.y - cy) < fs * 1.1)) return;
      placed.push({x: cx, y: cy, w}); g.appendChild(svg('text', {x: cx, y: cy, class: 'val'}, t)); });
  });
}

function backdrop(sec, s) {                  // "background": a colour, a picture or a video behind the whole slide
  const b = s.background, o = typeof b === 'string' ? (colour(b) ? {color: b} : {image: b}) : b && typeof b === 'object' ? b : null; if (!o) return;
  const lay = el('div', 'bgl'); lay.setAttribute('aria-hidden', 'true');
  if (colour(o.color)) sec.style.setProperty('--bg', colour(o.color));
  if (localFile(o.video)) { const v = el('video'); v.src = url(o.video); v.muted = true; v.loop = true; v.playsInline = true; v.preload = 'auto'; v._auto = true; v._bg = true; lay.appendChild(v); }
  else if (localFile(o.image)) { const i = el('img'); i.src = url(o.image); i.alt = ''; i.draggable = false; lay.appendChild(i); }
  if (lay.firstChild) { const veil = el('i', 'veil'); veil.style.opacity = Math.max(0, Math.min(1, num(o.dim, 0.72))); lay.appendChild(veil); sec.classList.add('has-bg'); sec.appendChild(lay); }
}
function branding(sec) {                     // the deck's own colours, lettering and logo over whichever style is on
  const b = D.brand; if (!b || typeof b !== 'object') return;
  const lum = c => { const m = /^#([0-9a-f]{6})/i.exec(c.length === 4 ? '#' + [...c.slice(1)].map(x => x + x).join('') : c); if (!m) return 0.5; const n = parseInt(m[1], 16); return (0.299 * (n >> 16) + 0.587 * (n >> 8 & 255) + 0.114 * (n & 255)) / 255; };
  const hex = c => /^#[0-9a-f]{3,8}$/i.test(c || '') ? c : '';
  if (hex(b.accent)) { sec.style.setProperty('--accent', b.accent); sec.style.setProperty('--c1', b.accent); sec.style.setProperty('--on-accent', lum(b.accent) > 0.6 ? '#111' : '#fff'); }
  if (hex(b.bg) && hex(b.ink)) { sec.style.setProperty('--bg', b.bg); sec.style.setProperty('--ink', b.ink); sec.style.setProperty('--muted', b.ink); sec.classList.add('branded'); }
  if (typeof b.font === 'string' && /^[\w ,"'-]{1,120}$/.test(b.font)) { sec.style.setProperty('--font', b.font + ', sans-serif'); sec.style.setProperty('--display', b.font + ', sans-serif'); }
  if (localFile(b.logo)) { const i = el('img', 'brandlogo at-' + (['top-left', 'top-right', 'bottom-left', 'bottom-right'].includes(b.logoAt) ? b.logoAt : 'top-right')); i.src = url(b.logo); i.alt = b.name || 'Logo'; i.draggable = false; i.onerror = () => i.remove(); sec.appendChild(i); }
}
function renderSlide(n, st, tall, opts) {
  EDIT = !!(opts && opts.edit);
  const s = SLIDES[n], type = LAYOUT[s.type] ? s.type : 'bullets';
  const sec = el('section', `slide st-${st} t-${type}${tall ? ' tall' : ''}`); sec.dataset.n = n;
  sec.setAttribute('aria-label', `Slide ${n + 1} of ${SLIDES.length}`);
  backdrop(sec, s);
  const deco = el('div', 'deco'); deco.setAttribute('aria-hidden', 'true');
  for (let i = 1; i <= 6; i++) deco.appendChild(el('i', 'd d' + i));
  if (st === 'immersive') for (let i = 1; i <= 3; i++) deco.appendChild(el('b', 'cube k' + i, '<s></s><s></s><s></s><s></s><s></s><s></s>'));
  sec.appendChild(deco);
  const frame = el('div', 'frame'), fit = el('div', 'fit'), head = el('header', 'head'), body = el('div', 'content');
  add(head, 'p', 'kicker', s.kicker, 'kicker');
  if (type !== 'quote') { const h = add(head, type === 'title' ? 'h1' : 'h2', 'h' + (String(s.title || '').length > 48 ? ' long' : ''), s.title, 'title'); if (h) h.dataset.mid = 'title'; }
  add(head, 'p', 'sub', s.sub, 'sub');
  LAYOUT[type](s, body, head, n);
  if (type === 'quote') add(head, 'h2', 'h label', s.title, 'title');
  if (head.childNodes.length) fit.appendChild(head);
  if (body.childNodes.length) fit.appendChild(body);
  if (s.source) { const p = el('p', 'source', 'Source: '); add(p, 'span', '', s.source, 'source'); fit.appendChild(p); }
  frame.appendChild(fit); sec.appendChild(frame);
  const els = list(s.elements).map(element);
  if (els.length) { const layer = el('div', 'els'); els.forEach(w => layer.appendChild(w)); sec.appendChild(layer); }
  branding(sec);
  const foot = el('footer', 'foot'); foot.appendChild(el('span', 'ft', md(D.footer || D.title || ''))); foot.appendChild(el('span', 'pn', `${n + 1} / ${SLIDES.length}`)); sec.appendChild(foot);
  if (['fade', 'rise', 'pop', 'left', 'zoom'].includes(s.anim)) sec.classList.add('fa-' + s.anim);
  const stepping = !EDIT && (s.build != null ? s.build : !!D.build);                        // step-by-step reveals
  const frags = stepping ? [...sec.querySelectorAll('.frag')] : [];
  sec.querySelectorAll('.frag').forEach(f => { if (!stepping) f.classList.remove('frag'); });
  const later = EDIT ? [] : els.filter(w => w._step > 0).sort((a, b) => a._step - b._step);    // elements that wait for a step come after the slide's own items
  sec._frags = [...frags, ...later]; sec._els = els; EDIT = false;
  return sec;
}
function reveal(sec, k, live) {
  sec._frags.forEach((f, i) => { const was = f.classList.contains('hidden'); f.classList.toggle('hidden', i >= k);
    if (live && was && i < k) { if (f.classList.contains('el')) startEl(f); else { f.classList.remove('fx'); void f.offsetWidth; f.classList.add('fx'); } } });
}
function startEl(w) {                         // an element comes on: its animation runs, its video plays, its sound is heard
  w.classList.remove('go'); void w.offsetWidth; w.classList.add('go');
  const v = w.querySelector('video'); if (v && w._e.autoplay) play(v);
  if (w._e.sound) Sound.effect(w._e.sound);
}
function play(v) { try { v.currentTime = num(v._from, v.currentTime); const p = v.play(); if (p) p.catch(() => { v.muted = true; v.play().catch(() => {}); }); } catch (e) {} }
function enter(sec) {                         // the slide is now the one on screen
  sec.classList.add('live');
  sec._els.forEach(w => { if (!w._step) startEl(w); });
  sec.querySelectorAll('.bgl video, .vidbox video').forEach(v => { if (v._auto && (v._bg || auto.on || RECORD)) play(v); });
  Sound.slide(+sec.dataset.n);
}

/* ---------- auto-fit: shrink the type until every word is inside the slide's safe area ---------- */
function overflowing(box) {
  if (box.scrollHeight > box.clientHeight + 1 || box.scrollWidth > box.clientWidth + 1) return true;
  const R = box.getBoundingClientRect(), z = R.width / box.offsetWidth || 1;
  for (const e of box.querySelectorAll('h1,h2,h3,p,th,td,pre,figcaption,blockquote,.x,.val,.when,.cta,.name'))     // words wider than their own box
    if (e.clientWidth && e.scrollWidth > e.clientWidth + 2) return true;
  const walk = document.createTreeWalker(box, NodeFilter.SHOW_TEXT), range = document.createRange();
  for (let t = walk.nextNode(); t; t = walk.nextNode()) {
    if (!t.textContent.trim() || t.parentNode.closest('svg')) continue;
    range.selectNodeContents(t); const tol = (parseFloat(getComputedStyle(t.parentNode).fontSize) * 0.28 + 3) * z;
    for (const r of range.getClientRects()) if (r.left < R.left - tol || r.right > R.right + tol || r.top < R.top - tol || r.bottom > R.bottom + tol) return true;
  }
  return false;
}
function fitSlide(sec) {                    // the slide must be in the document
  const box = sec.querySelector('.fit'), drawn = sec.querySelector('.chart');
  const set = f => sec.style.setProperty('--fit', f);
  set(1); let f = 1;
  if (overflowing(box)) {
    let lo = MIN_FIT, hi = 1;
    for (let i = 0; i < 9; i++) { const mid = (lo + hi) / 2; set(mid); if (overflowing(box)) hi = mid; else lo = mid; }
    f = lo; set(f);
  }
  if (drawn && drawn._draw) drawn._draw();
  sec.dataset.fit = f.toFixed(3); sec.dataset.over = overflowing(box) ? '1' : '';
  return f;
}

/* ---------- a scaled-down copy, for the overview, the style picker and the presenter view ---------- */
function thumb(n, st, k) {
  const wrap = el('div', 'thumb'), sec = renderSlide(n, st, false);
  wrap.appendChild(sec); if (k != null) reveal(sec, k);
  wrap._fit = () => { sec.style.transform = `scale(${wrap.clientWidth / 1280})`; fitSlide(sec); };
  return wrap;
}

/* ---------- print: every slide on its own landscape page ---------- */
function buildPrint() {
  let p = document.getElementById('print'); if (p) p.remove();
  p = el('div'); p.id = 'print'; document.body.appendChild(p);
  SLIDES.forEach((s, n) => { const page = el('div', 'page'), sec = renderSlide(n, style, false); page.appendChild(sec); p.appendChild(page); fitSlide(sec); });
}

/* ---------- the report the command line check reads ---------- */
function report(n, st) {
  const probe = el('div', 'probe'), sec = renderSlide(n, st, false); probe.appendChild(sec); document.body.appendChild(probe); fitSlide(sec);
  const s = SLIDES[n], issues = [], warn = [];
  if (sec.dataset.over) issues.push('text does not fit even at the smallest size');
  if (+sec.dataset.fit < 0.72) warn.push(`type shrunk to ${Math.round(sec.dataset.fit * 100)}%: say less or split the slide`);
  if (!LAYOUT[s.type]) issues.push(`unknown slide type "${s.type}"`);
  if (s.type === 'quote' && !s.by) issues.push('a quote with no "by": give who really said it, or remove the slide');
  sec.querySelectorAll('.missing').forEach(m => { if (!m.classList.contains('who')) issues.push(m.textContent); });
  sec.querySelectorAll('.picbox img').forEach(i => { if (!i.getAttribute('alt') && !i.closest('.el')) warn.push(`picture ${i.getAttribute('src')} has no "alt" or "caption"`); if (i.complete && !i.naturalWidth) issues.push('picture not found: ' + i.getAttribute('src')); });
  if (s.type === 'chart' && !s.source) warn.push('chart with no "source": say where the numbers come from');
  if (s.type === 'chart') { const d = seriesOf(s); if (d.series.some(x => x.values.length !== d.labels.length || x.values.some(v => !isFinite(v)))) issues.push('chart: every series needs one number per label');
    if (d.series.length > 4 || (s.chart === 'donut' && d.labels.length > 6)) warn.push('chart has too many series or slices to tell apart'); }
  if (s.type === 'quiz' && !(typeof s.answer === 'number' ? list(s.options)[s.answer] != null : list(s.options).some(o => item(o).text === s.answer))) issues.push('quiz: "answer" must be the number (from 0) or the words of one of the options');
  if (['quiz', 'poll'].includes(s.type) && (list(s.options).length < 2 || list(s.options).length > 6)) issues.push(s.type + ': give 2 to 6 options');
  if (s.transition && !TRANSITIONS.includes(s.transition)) warn.push(`unknown transition "${s.transition}"`);
  list(s.elements).forEach((e, i) => { e = e || {};
    if (e.anim && !ANIMS.includes(e.anim)) warn.push(`element ${i + 1}: unknown "anim" ${e.anim}`); if (e.loop && !LOOPS.includes(e.loop)) warn.push(`element ${i + 1}: unknown "loop" ${e.loop}`);
    if (num(e.x, 35) < -5 || num(e.y, 35) < -5 || num(e.x, 35) + num(e.w, 30) > 105 || num(e.y, 35) + num(e.h, 0) > 105) warn.push(`element ${i + 1} hangs off the slide`); });
  const inked = e => { if (e instanceof SVGElement) return e.getBoundingClientRect(); const r = document.createRange(); r.selectNodeContents(e); return r.getBoundingClientRect(); };   // the words, not their boxes
  const labels = [...sec.querySelectorAll('.chart svg text, .chart .v, .chart .x')].filter(e => e.textContent.trim()).map(inked);
  if (labels.some((a, i) => labels.slice(i + 1).some(b => Math.min(a.right, b.right) - Math.max(a.left, b.left) > 2 && Math.min(a.bottom, b.bottom) - Math.max(a.top, b.top) > 3))) issues.push('chart labels run into each other');
  const words = [...sec.querySelectorAll('.head, .content')].filter(e => !e.querySelector('pre, table, .chart')).map(e => e.textContent).join(' ').split(/\s+/).filter(w => /\w/.test(w)).length;
  if (words > 60) warn.push(`${words} words on one slide (aim for 40 or fewer)`);
  const out = {slide: n + 1, type: s.type, style: st, fit: +sec.dataset.fit, issues, warnings: warn, words};
  probe.remove(); return out;
}

let style, at = 0, step = 0;
window.deck = {
  styles: STYLES, transitions: TRANSITIONS, anims: ANIMS, loops: LOOPS, shapes: SHAPES, art: Object.keys(ART), layouts: Object.keys(LAYOUT), version: 2,
  get count() { return SLIDES.length; }, get defaultStyle() { return DEFAULT_STYLE; }, get title() { return D.title || ''; }, report, hash, spoken,
  show(n, st) { style = st || style; at = n; step = 1e9; paint(); },
  print(st) { style = st || style; buildPrint(); },
  load, render: (n, st, opts) => renderSlide(n, isStyle(st) ? st : DEFAULT_STYLE, false, opts), fit: fitSlide, thumb: (n, st, k) => thumb(n, isStyle(st) ? st : DEFAULT_STYLE, k), artSvg,      // for the slide editor
  timeline: () => SLIDES.map((s, n) => ({seconds: seconds(n), say: (sayOf(s) || {}).file || ''}))
};
style = DEFAULT_STYLE;
if (!EMBED) { const saved = store.get('localStorage', ':style');               // a viewer's pick holds only while the deck's own default is the one it was picked against
  if (saved && saved.base === DEFAULT_STYLE && isStyle(saved.style)) style = saved.style;
  if (isStyle(Q.get('style'))) style = Q.get('style');
  const n = parseInt(location.hash.slice(1), 10), was = store.get('sessionStorage', ':at');
  at = Math.max(0, Math.min(SLIDES.length - 1, n ? n - 1 : RECORD ? 0 : was || 0)); }

/* ---------- sound: music under the deck, a narrator reading each slide's notes, and effects ---------- */
const LOG = window.__log = [];                                    // what would have been heard, and when, for the video export
const Sound = {
  on: RECORD || Q.has('sound') || store.get('sessionStorage', ':sound') === true, music: null, musicFile: '', say: null, level: 0.25,
  tell(kind, file, volume) { LOG.push({t: performance.now() / 1000, kind, file, volume}); },
  audio(file, volume, loop) { const a = new Audio(url(file)); a.volume = Math.max(0, Math.min(1, volume)); a.loop = !!loop; return a; },
  effect(x) { const f = fileOf(x); if (!localFile(f) || !this.on) return; const v = num(x && x.volume, 0.8); this.tell('effect', f, v); if (!RECORD) this.audio(f, v).play().catch(() => {}); },
  slide(n) {                                                        // called when a slide comes on screen
    const s = SLIDES[n]; this.hush();
    const m = s.music === 'none' || s.music === false ? null : s.music || D.music, f = fileOf(m); this.level = num(m && m.volume, 0.25);
    if (f !== this.musicFile) { if (this.music) this.music.pause(); this.music = null; this.musicFile = f; if (localFile(f)) { this.tell('music', f, this.level); if (!RECORD) this.music = this.audio(f, this.level, true); } else this.tell('music', '', 0); }
    if (this.music) { this.music.volume = this.level; if (this.on) this.music.play().catch(() => {}); else this.music.pause(); }
    if (!this.on) return;
    if (s.sound) this.effect(s.sound);
    const say = sayOf(s); if (!say) return;
    this.tell('say', say.file, 1);
    if (RECORD) return;
    this.say = this.audio(say.file, 1); if (this.music) this.music.volume = this.level * 0.4;
    this.say.onended = () => { if (this.music) this.music.volume = this.level; };
    this.say.play().catch(() => {});
  },
  hush() { if (this.say) { this.say.pause(); this.say = null; } if (this.music) this.music.volume = this.level; },
  set(on) { this.on = on; store.set('sessionStorage', ':sound', on); if (!on) { this.hush(); if (this.music) this.music.pause(); } else if (current) this.slide(at); mark(); }
};

/* ---------- playing by itself: each slide stays for its narration (or its "seconds"), revealing its steps on the way ---------- */
const auto = {on: false, timers: [], loop: Q.has('loop') || !!(D.autoplay && D.autoplay.loop)};
function seconds(n) {
  const s = SLIDES[n], say = sayOf(s), base = num(D.autoplay && D.autoplay.seconds, 6);
  return Math.max(1, num(s.seconds, Math.max(base, say && Sound.on ? num(say.seconds, 0) + 0.9 : 0)));
}
function schedule() {
  auto.timers.forEach(clearTimeout); auto.timers = []; if (!auto.on || !current) return;
  const T = seconds(at) * 1000, K = current._frags.length, from = step, mine = at;
  for (let k = from + 1; k <= K; k++) auto.timers.push(setTimeout(() => { if (auto.on && at === mine) { step = k; reveal(current, step, true); sync(); } }, T * 0.82 * (k - from) / (K - from + 1)));
  const onward = () => { if (!auto.on || at !== mine) return; if (at < SLIDES.length - 1) go(at + 1, 0, 1); else if (auto.loop) go(0, 0, 1); else { setAuto(false); window.__end = performance.timeOrigin + performance.now(); window.__done = true; } };
  const v = current.querySelector('.vidbox video'), s = SLIDES[at];
  if (v && s.seconds == null && !v.loop && !v.error) { v.addEventListener('ended', onward, {once: true}); auto.timers.push(setTimeout(onward, 600000)); }      // a video slide stays until its video ends
  else auto.timers.push(setTimeout(onward, T));
}
function setAuto(on) {
  auto.on = on; if (on && !Sound.on && Object.keys(window.DECK_SAY || {}).length) Sound.set(true);
  if (on && at === SLIDES.length - 1 && step >= current._frags.length && !auto.loop) go(0, 0, 1); else if (on && current) { current.querySelectorAll('.vidbox video').forEach(v => { if (v._auto) play(v); }); schedule(); } else schedule();
  mark();
}
function mark() { if (!bar) return; const a = bar.querySelector('.b-auto'), s = bar.querySelector('.b-snd'); if (a) { a.textContent = auto.on ? '⏸' : '▶'; a.classList.toggle('on', auto.on); } if (s) { s.textContent = Sound.on ? '🔊' : '🔇'; s.classList.toggle('on', Sound.on); } }

/* ---------- the viewer ---------- */
document.title = D.title || 'Presentation';
let stage, current, panel, bar, tallNow = false, presenter = null, idle = 0, typed = '', ink = null, laser = null;
const media = () => [...new Set(SLIDES.flatMap(s => [s.image, ...list(s.images).map(i => i.src), s.background && (typeof s.background === 'string' ? s.background : s.background.image), ...list(s.elements).filter(e => e && e.kind === 'image').map(e => e.src)]).concat(D.brand && D.brand.logo).filter(localFile))];
const ready = () => Promise.all([document.fonts ? document.fonts.ready : 0, ...media().map(src => new Promise(done => { const i = new Image(); i.onload = i.onerror = done; i.src = url(src); }))]);

const isTall = () => MODE === 'view' && innerWidth / innerHeight < 0.8;
function scaleStage() {
  if (!stage) return;
  const touch = matchMedia('(pointer: coarse)').matches || innerWidth < 700, room = MODE === 'view' && !RECORD && touch && !document.fullscreenElement ? 60 : 0;
  const w = tallNow ? 720 : 1280, h = tallNow ? 1280 : 720, k = Math.min(innerWidth / w, (innerHeight - room) / h);
  stage.style.width = w + 'px'; stage.style.height = h + 'px';
  stage.style.transform = `translate(${(innerWidth - w * k) / 2}px, ${(innerHeight - room - h * k) / 2}px) scale(${k})`;
}
const transitionOf = n => { const t = SLIDES[n].transition || D.transition; return TRANSITIONS.includes(t) ? t : 'auto'; };
function morph(before, sec) {                 // things with the same "id" (and the headline) glide from where they were; the rest fades in
  const moved = new Set();
  sec.querySelectorAll('[data-mid]').forEach(e => { const a = before[e.dataset.mid]; if (!a) return; const b = e.getBoundingClientRect(); if (!b.width || !a.width) return; moved.add(e);
    const k = stage.getBoundingClientRect().width / stage.offsetWidth || 1;
    e.animate([{transformOrigin: '0 0', transform: `translate(${(a.left - b.left) / k}px, ${(a.top - b.top) / k}px) scale(${a.width / b.width}, ${a.height / b.height})`}, {transformOrigin: '0 0', transform: 'none'}], {duration: 650, easing: 'cubic-bezier(.3,.1,.2,1)'}); });
  sec.querySelectorAll('.head > *, .content, .el, .source').forEach(e => { if (!moved.has(e) && ![...moved].some(m => e.contains(m))) e.animate([{opacity: 0}, {opacity: 1}], {duration: 500, delay: 150, fill: 'backwards'}); });
}
function paint(dir) {
  const old = current, changed = !old || +old.dataset.n !== at || old.dataset.st !== style || tallNow !== isTall();
  tallNow = isTall(); scaleStage();
  document.body.dataset.style = style;
  if (changed || MODE === 'render') {
    const tr = dir && MODE === 'view' ? transitionOf(at) : 'none', before = {};
    if (tr === 'morph' && old) old.querySelectorAll('[data-mid]').forEach(e => { before[e.dataset.mid] = e.getBoundingClientRect(); });
    const leaving = old && old.isConnected && !['auto', 'none', 'morph'].includes(tr);
    [...stage.children].forEach(c => { if (c !== old || !leaving) c.remove(); });
    if (leaving) { old.querySelectorAll('video').forEach(v => v.pause()); old.className = old.className.replace(/\b(entering|leaving|fwd|back|live|tr-\w+)\b/g, '') + ` leaving tr-${tr} ${dir > 0 ? 'fwd' : 'back'}`; setTimeout(() => old.remove(), 750); }
    current = renderSlide(at, style, tallNow); current.dataset.st = style; stage.appendChild(current); fitSlide(current);
    if (dir && MODE === 'view') { if (tr === 'auto') current.classList.add('entering', dir > 0 ? 'fwd' : 'back'); else if (tr === 'morph') morph(before, current); else if (tr !== 'none') current.classList.add('entering', 'tr-' + tr, dir > 0 ? 'fwd' : 'back'); }
    if (ink) wipe();
    step = Math.max(0, Math.min(step, current._frags.length)); reveal(current, step);
    if (MODE === 'view') enter(current);
  } else { step = Math.max(0, Math.min(step, current._frags.length)); reveal(current, step); }
  if (bar) { bar.querySelector('.count').textContent = `${at + 1} / ${SLIDES.length}`; document.getElementById('progress').style.width = (SLIDES.length > 1 ? at / (SLIDES.length - 1) * 100 : 100) + '%'; }
  if (MODE === 'view') { store.set('sessionStorage', ':at', at); try { history.replaceState(null, '', location.pathname + location.search + '#' + (at + 1)); } catch (e) {} sync(); if (changed) schedule(); }
}
function go(n, k, dir) { n = Math.max(0, Math.min(SLIDES.length - 1, n)); dir = dir || Math.sign(n - at) || 1; at = n; step = k || 0; paint(dir); }
function next() { if (step < current._frags.length) { step++; reveal(current, step, true); sync(); } else if (at < SLIDES.length - 1) go(at + 1, 0, 1); }
function prev() { if (step > 0) { step--; reveal(current, step); sync(); } else if (at > 0) go(at - 1, 1e9, -1); }
function setStyle(s) { if (!isStyle(s)) return; style = s; store.set('localStorage', ':style', {style: s, base: DEFAULT_STYLE}); paint(); }

function closePanel() { if (panel) { panel.remove(); panel = null; return true; } return false; }
function openPanel(cls, label) {
  closePanel(); panel = el('div', 'panel ' + cls); panel.setAttribute('role', 'dialog'); panel.setAttribute('aria-label', label);
  const top = el('div', 'phead', `<b>${esc(label)}</b>`), x = el('button', 'close', '✕'); x.title = 'Close (Esc)'; x.setAttribute('aria-label', 'Close'); x.onclick = closePanel; top.appendChild(x);
  panel.appendChild(top); document.body.appendChild(panel); return panel;
}
function grid(p, items) {                    // thumbnails in a grid, drawn once the grid has its width
  const g = el('div', 'grid'); p.appendChild(g);
  const made = items.map(it => { const b = el('button', 'cell' + (it.on ? ' on' : '')), t = thumb(it.n, it.style); b.appendChild(t); b.appendChild(el('span', '', esc(it.label))); b.onclick = it.pick; b.setAttribute('aria-label', it.label); g.appendChild(b); return t; });
  made.forEach(t => t._fit());
  const on = g.querySelector('.on'); if (on) { on.scrollIntoView({block: 'nearest'}); on.focus(); }
}
function overview() {
  if (panel && panel.classList.contains('overview')) return closePanel();
  grid(openPanel('overview', 'All slides'), SLIDES.map((s, n) => ({n, style, on: n === at, label: `${n + 1}. ${s.title || s.text || s.type}`.replace(/\*\*|`/g, ''), pick: () => { closePanel(); go(n); }})));
}
function picker() {
  if (panel && panel.classList.contains('styles')) return closePanel();
  const p = openPanel('styles', 'Style of the whole deck');
  const draw = () => {
    p.querySelectorAll('.grid, .keep').forEach(e => e.remove());
    const keep = el('div', 'keep'), b = el('button', '', "Make this the deck's default"), note = el('span', 'note'); note.setAttribute('role', 'status');
    note.textContent = style === DEFAULT_STYLE ? 'This is the deck’s default style.' : 'Your pick is remembered in this browser.'; b.disabled = style === DEFAULT_STYLE;
    b.onclick = () => saveDefault(note, () => { draw(); p.querySelector('.keep .note').textContent = 'Saved as the deck’s default style.'; }); keep.appendChild(b); keep.appendChild(note); p.appendChild(keep);
    grid(p, STYLES.map(([id, name]) => ({n: at, style: id, on: id === style, label: name + (id === DEFAULT_STYLE ? ' (default)' : ''), pick: () => { setStyle(id); draw(); }})));
  };
  draw();
}
function saveDefault(note, saved) {                 // a page cannot write its own files: the studio does it when asked, otherwise say how
  const how = `To keep it, tell the chat “make ${STYLES.find(x => x[0] === style)[1]} the default style”, or change "style" to "${style}" in deck.js.`;
  if (window.parent === window) { note.textContent = how; return; }
  const asked = style; note.textContent = 'Saving…'; const timer = setTimeout(() => { removeEventListener('message', hear); note.textContent = how; }, 4000);
  function hear(e) { if (e.source !== window.parent || !e.data || e.data.sfDeck !== 'saved') return; clearTimeout(timer); removeEventListener('message', hear); if (e.data.ok) { DEFAULT_STYLE = asked; store.set('localStorage', ':style', {style: asked, base: asked}); saved(); } else note.textContent = 'Not saved: ' + (e.data.error || how); }
  addEventListener('message', hear); window.parent.postMessage({sfDeck: 'style', style}, '*');
}
function full() {
  if (document.fullscreenElement) document.exitFullscreen();
  else if (document.documentElement.requestFullscreen) document.documentElement.requestFullscreen().catch(() => {});
}
function print_() { closePanel(); buildPrint(); window.print(); }
function help() {
  if (panel && panel.classList.contains('help')) return closePanel();
  const p = openPanel('help', 'Keys'), rows = [['→  Space  click', 'Next step or slide'], ['←  Backspace', 'Back'], ['A', 'Play by itself, or pause'], ['M', 'Sound on or off: music and the narrator'], ['G', 'All slides'], ['S', 'Styles'], ['P', 'Presenter view: notes, next slide, timer and rehearsal times'], ['F', 'Full screen'], ['D', 'Pen: draw on the slide (C clears it)'], ['L', 'Laser pointer'], ['B', 'Black screen'], ['a number, then Enter', 'Go to that slide'], ['1 to 9 on a poll', 'Count a vote (0 starts again)'], ['Esc', 'Close a panel, put the pen down']];
  p.appendChild(el('table', 'keys', rows.map(r => `<tr><th>${esc(r[0])}</th><td>${esc(r[1])}</td></tr>`).join('')));
}

/* ---------- pen, laser pointer and black screen ---------- */
function wipe() { if (ink) ink.getContext('2d').clearRect(0, 0, ink.width, ink.height); }
function pen(on) {
  if (on == null) on = !document.body.classList.contains('pen');
  document.body.classList.toggle('pen', on); if (bar) bar.querySelector('.b-pen').classList.toggle('on', on);
  if (!ink) { ink = el('canvas'); ink.id = 'ink'; document.body.appendChild(ink); const size = () => { ink.width = innerWidth; ink.height = innerHeight; }; size(); addEventListener('resize', size);
    let last = null; const c = ink.getContext('2d');
    ink.addEventListener('pointerdown', e => { last = [e.clientX, e.clientY]; ink.setPointerCapture(e.pointerId); e.stopPropagation(); });
    ink.addEventListener('pointermove', e => { if (!last) return; c.strokeStyle = '#ff3b30'; c.lineWidth = Math.max(3, innerWidth / 320); c.lineCap = c.lineJoin = 'round'; c.beginPath(); c.moveTo(...last); c.lineTo(e.clientX, e.clientY); c.stroke(); last = [e.clientX, e.clientY]; });
    ['pointerup', 'pointercancel'].forEach(t => ink.addEventListener(t, e => { last = null; e.stopPropagation(); })); }
}
function point(on) {
  if (on == null) on = !document.body.classList.contains('laser');
  document.body.classList.toggle('laser', on);
  if (!laser) { laser = el('div'); laser.id = 'laser'; document.body.appendChild(laser); addEventListener('pointermove', e => { laser.style.transform = `translate(${e.clientX}px, ${e.clientY}px)`; }); }
}

/* ---------- presenter view: a second window, or this one if the browser will not open another ---------- */
function sync() { if (presenter && !presenter.closed) presenter.postMessage({sfDeckState: 1, at, step, style}, '*'); }
function present() {
  let w = null; try { w = window.open(location.pathname + '?presenter=1&style=' + style + '#' + (at + 1), 'sf-presenter', 'width=1100,height=700'); } catch (e) {}
  if (w) { presenter = w; w.focus(); }
  else { const p = openPanel('inline-presenter', 'Presenter view (the browser would not open a second window)'); presenterUI(p, {next: () => { next(); p._update(); }, prev: () => { prev(); p._update(); }, state: () => ({at, step, style})}); }
}
const clock = s => `${s < 0 ? '-' : ''}${Math.floor(Math.abs(s) / 60)}:${String(Math.floor(Math.abs(s)) % 60).padStart(2, '0')}`;
function presenterUI(root, ctl) {
  const wrap = el('div', 'pv'); wrap.innerHTML = '<div class="now"><div class="lab">On screen</div><div class="slot"></div></div><div class="side"><div class="lab">Next</div><div class="slot nx"></div><div class="lab">Notes</div><div class="notes"></div></div>' +
    '<div class="ctl"><button class="pb">‹ Back</button><button class="nb">Next ›</button><span class="count"></span><span class="pace" role="status"></span><span class="timer" role="timer">0:00</span><button class="tb">Pause</button><button class="rb">Reset</button><button class="lb">Times</button><span class="clock"></span></div><div class="laps" hidden></div>';
  root.appendChild(wrap);
  const q = s => wrap.querySelector(s); let t0 = Date.now(), held = 0, running = true, spent = SLIDES.map(() => 0), on = -1, since = 0;
  const secs = () => (held + (running ? Date.now() - t0 : 0)) / 1000;
  const budget = n => num(SLIDES[n].minutes, num(D.minutes, 0) / SLIDES.length) * 60;       // the talk's "minutes", shared out evenly unless a slide says its own
  const lap = () => { const now = secs(); if (on >= 0) spent[on] += now - since; since = now; };
  const laps = () => { lap(); q('.laps').innerHTML = '<table>' + SLIDES.map((s, n) => { const b = budget(n); return `<tr class="${b && spent[n] > b * 1.15 ? 'over' : ''}${n === on ? ' cur' : ''}"><th>${n + 1}</th><td>${esc(String(s.title || s.text || s.type).replace(/\*\*|`/g, '').slice(0, 60))}</td><td>${clock(spent[n])}</td><td>${b ? 'of ' + clock(b) : ''}</td></tr>`; }).join('') + '</table>'; };
  const tick = () => { if (!wrap.isConnected) return clearInterval(timer); const s = secs(); q('.timer').textContent = clock(s); q('.clock').textContent = new Date().toLocaleTimeString([], {hour: '2-digit', minute: '2-digit'});
    if (num(D.minutes, 0) && on >= 0) { const due = SLIDES.slice(0, on).reduce((a, _, n) => a + budget(n), 0), here = s - since + spent[on], b = budget(on), late = s - (due + Math.min(here, b));
      q('.pace').textContent = `This slide ${clock(here)} of ${clock(b)}` + (Math.abs(late) < 10 ? ' · on time' : late > 0 ? ` · ${clock(late)} behind` : ` · ${clock(-late)} ahead`); q('.pace').classList.toggle('over', here > b * 1.15 || late > 30); }
    if (!q('.laps').hidden) laps(); };
  const timer = setInterval(tick, 500);
  q('.tb').onclick = () => { if (running) held += Date.now() - t0; else t0 = Date.now(); running = !running; q('.tb').textContent = running ? 'Pause' : 'Start'; tick(); };
  q('.rb').onclick = () => { held = 0; t0 = Date.now(); spent = SLIDES.map(() => 0); since = 0; tick(); };
  q('.lb').onclick = () => { q('.laps').hidden = !q('.laps').hidden; tick(); };
  q('.pb').onclick = ctl.prev; q('.nb').onclick = ctl.next;
  let seen = '';
  root._update = () => {
    const c = ctl.state(), key = [c.at, c.step, c.style].join(); if (key === seen) return; seen = key;
    if (c.at !== on) { lap(); on = c.at; }
    const put = (slot, n, k) => { slot.innerHTML = ''; if (n >= SLIDES.length) { slot.appendChild(el('div', 'end', 'End of the deck')); return; } const t = thumb(n, c.style, k); slot.appendChild(t); t._fit(); return t; };
    const now = put(q('.now .slot'), c.at, c.step), more = now.firstChild._frags.length - Math.min(c.step, now.firstChild._frags.length);
    put(q('.nx'), c.at + 1, null);
    q('.notes').innerHTML = md(SLIDES[c.at].notes || 'No notes for this slide.').replace(/\n/g, '<br>');
    q('.count').textContent = `Slide ${c.at + 1} of ${SLIDES.length}` + (more ? ` · ${more} more to reveal` : '');
  };
  root._update(); tick();
}
function presenterWindow() {                 // the second window: it follows the main one and can drive it
  document.body.classList.add('presenting'); document.title = 'Presenter: ' + (D.title || '');
  let state = {at, step: 0, style};
  const main = window.opener, send = cmd => { if (main && !main.closed) main.postMessage({sfDeckCmd: cmd}, '*'); else { state = {...state, at: Math.max(0, Math.min(SLIDES.length - 1, state.at + (cmd === 'next' ? 1 : -1)))}; document.body._update(); } };
  presenterUI(document.body, {next: () => send('next'), prev: () => send('prev'), state: () => state});
  addEventListener('message', e => { if (e.source === main && e.data && e.data.sfDeckState) { state = e.data; document.body._update(); } });
  addEventListener('keydown', e => { if (e.target.tagName === 'BUTTON' && (e.key === ' ' || e.key === 'Enter')) return;
    if (['ArrowRight', 'ArrowDown', 'PageDown', ' ', 'Enter'].includes(e.key)) { e.preventDefault(); send('next'); } else if (['ArrowLeft', 'ArrowUp', 'PageUp', 'Backspace'].includes(e.key)) { e.preventDefault(); send('prev'); } });
  addEventListener('resize', () => { const c = state; state = {...c, step: c.step + 0.0001}; document.body._update(); state = c; });
  if (main) main.postMessage({sfDeckCmd: 'hello'}, '*');
}

function viewer() {
  stage = el('div'); stage.id = 'stage'; document.body.appendChild(stage);
  if (MODE === 'render') { document.body.classList.add('rendering'); step = 1e9; paint(); return; }
  if (RECORD) {                               // filmed for the video export: it starts by itself and says when it has finished
    document.body.classList.add('recording'); paint();
    requestAnimationFrame(() => requestAnimationFrame(() => { window.__t0 = performance.timeOrigin + performance.now(); LOG.length = 0; auto.on = true; auto.loop = false; current = null; step = 0; paint(); }));
    return;
  }
  const line = el('div'); line.id = 'progresswrap'; line.innerHTML = '<div id="progress"></div>'; document.body.appendChild(line);
  bar = el('nav'); bar.id = 'bar'; bar.setAttribute('aria-label', 'Presentation controls');
  [['‹', 'Back (left arrow)', prev, 'prev'], [null], ['›', 'Next (right arrow or space)', next, 'next'], ['▶', 'Play by itself, or pause (A)', () => setAuto(!auto.on), 'auto'], ['🔇', 'Sound: music and the narrator (M)', () => Sound.set(!Sound.on), 'snd'], ['▦', 'All slides (G)', overview, 'ov'], ['🎨', 'Style (S)', picker, 'sty'], ['✎', 'Pen: draw on the slide (D)', () => pen(), 'pen'], ['🗒', 'Presenter view with notes and times (P)', present, 'pres'], ['⛶', 'Full screen (F)', full, 'fs'], ['⎙', 'Print or save as PDF', print_, 'pr'], ['?', 'Keys', help, 'help']]
    .forEach(([label, title, fn, id]) => { if (label == null) { bar.appendChild(el('span', 'count')); return; } const b = el('button', 'b-' + id, label); b.title = title; b.setAttribute('aria-label', title); b.onclick = e => { e.stopPropagation(); fn(); b.blur(); }; bar.appendChild(b); });
  document.body.appendChild(bar);
  paint(); mark();
  if (Q.has('autoplay') || (D.autoplay && D.autoplay.start)) {             // a deck set to start by itself; a browser may hold the sound back until the first click
    setAuto(true); const wake1 = () => { if (Sound.on && current) Sound.slide(at); removeEventListener('pointerdown', wake1, true); }; addEventListener('pointerdown', wake1, true);
  }
  const wake = () => { document.body.classList.remove('idle'); clearTimeout(idle); idle = setTimeout(() => document.body.classList.add('idle'), 2600); };
  ['mousemove', 'pointerdown', 'keydown'].forEach(t => addEventListener(t, wake)); wake();
  addEventListener('keydown', e => {
    if (e.ctrlKey || e.metaKey || e.altKey) return;
    if (e.key === 'Escape') { if (!closePanel()) { pen(false); point(false); document.body.classList.remove('black'); } return; }
    const k = e.key.toLowerCase();
    if (k === 'g' || k === 'o') return overview(); if (k === 's') return picker(); if (e.key === '?') return help();
    if (panel && !panel.classList.contains('inline-presenter')) return;
    if (e.target.tagName === 'BUTTON' && (e.key === ' ' || e.key === 'Enter')) return;
    if (SLIDES[at].type === 'poll' && /^\d$/.test(e.key) && !typed) { vote(at, +e.key - 1); return; }
    if (['ArrowRight', 'ArrowDown', 'PageDown', ' ', 'Enter'].includes(e.key)) { e.preventDefault(); if (e.key === 'Enter' && typed) { go(+typed - 1); typed = ''; } else next(); }
    else if (['ArrowLeft', 'ArrowUp', 'PageUp', 'Backspace'].includes(e.key)) { e.preventDefault(); prev(); }
    else if (e.key === 'Home') go(0); else if (e.key === 'End') go(SLIDES.length - 1);
    else if (k === 'f') full(); else if (k === 'p') present(); else if (k === 'a') setAuto(!auto.on); else if (k === 'm') Sound.set(!Sound.on);
    else if (k === 'd') pen(); else if (k === 'c') wipe(); else if (k === 'l') point(); else if (k === 'b') document.body.classList.toggle('black');
    if (/^\d$/.test(e.key)) typed += e.key; else typed = '';
    if (panel && panel._update) panel._update();
  });
  let down = null;
  stage.addEventListener('pointerdown', e => { down = e.target.closest('video, .opt, a') ? null : {x: e.clientX, y: e.clientY}; });
  addEventListener('pointerup', e => {
    if (!down) return; const dx = e.clientX - down.x, dy = e.clientY - down.y; down = null;
    if (Math.abs(dx) > 45 && Math.abs(dx) > Math.abs(dy) * 1.3) { dx < 0 ? next() : prev(); return; }
    if (Math.abs(dx) < 10 && Math.abs(dy) < 10 && !String(getSelection())) { e.clientX < innerWidth * 0.25 ? prev() : next(); }
  });
  addEventListener('pointermove', e => { if (style !== 'immersive' || e.pointerType === 'touch') return; stage.style.setProperty('--mx', (e.clientX / innerWidth - 0.5).toFixed(3)); stage.style.setProperty('--my', (e.clientY / innerHeight - 0.5).toFixed(3)); });
  addEventListener('resize', () => { if (isTall() !== tallNow) { current = null; paint(); } else scaleStage(); });
  addEventListener('hashchange', () => { const n = parseInt(location.hash.slice(1), 10) - 1; if (n >= 0 && n !== at) go(n); });
  addEventListener('message', e => { if (!presenter || e.source !== presenter || !e.data) return; const c = e.data.sfDeckCmd; if (c === 'next') next(); else if (c === 'prev') prev(); else if (c === 'hello') sync(); });
  addEventListener('beforeprint', buildPrint);
}

if (EMBED) window.__ready = true;
else ready().then(() => {
  if (MODE === 'print') { document.body.classList.add('printing'); buildPrint(); }
  else if (MODE === 'presenter') presenterWindow();
  else viewer();
  window.__ready = true;
});
})();
