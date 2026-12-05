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
const D = window.DECK || {title: 'No deck', slides: [{type: 'title', title: 'deck.js did not load', sub: 'Check deck.js for a typing mistake.'}]};
const GIVEN = Array.isArray(D.slides) ? D.slides.filter(s => s && typeof s === 'object') : [];
const SLIDES = GIVEN.length ? GIVEN : [{type: 'title', title: D.title || 'An empty deck'}];
const Q = new URLSearchParams(location.search);
const MODE = Q.has('print') ? 'print' : Q.has('presenter') ? 'presenter' : Q.has('render') ? 'render' : 'view';
const isStyle = s => STYLES.some(x => x[0] === s);
let DEFAULT_STYLE = isStyle(D.style) ? D.style : 'corporate';
const KEY = 'sf-deck:' + location.pathname;
const store = {                                                   // storage can be refused (file pages, private windows); the deck works without it
  get(s, k) { try { return JSON.parse(window[s].getItem(KEY + k)); } catch (e) { return null; } },
  set(s, k, v) { try { window[s].setItem(KEY + k, JSON.stringify(v)); } catch (e) {} }
};
let style = DEFAULT_STYLE, at = 0, step = 0;
{ const saved = store.get('localStorage', ':style');               // a viewer's pick holds only while the deck's own default is the one it was picked against
  if (saved && saved.base === DEFAULT_STYLE && isStyle(saved.style)) style = saved.style;
  if (isStyle(Q.get('style'))) style = Q.get('style');
  const n = parseInt(location.hash.slice(1), 10), was = store.get('sessionStorage', ':at');
  at = Math.max(0, Math.min(SLIDES.length - 1, n ? n - 1 : was || 0)); }

/* ---------- small helpers ---------- */
const el = (tag, cls, html) => { const e = document.createElement(tag); if (cls) e.className = cls; if (html != null) e.innerHTML = html; return e; };
const svg = (tag, attrs, text) => { const e = document.createElementNS(SVG, tag); for (const k in attrs) e.setAttribute(k, attrs[k]); if (text != null) e.textContent = text; return e; };
const esc = s => String(s == null ? '' : s).replace(/[&<>"]/g, c => ({'&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;'}[c]));
const md = s => esc(s).replace(/\*\*(.+?)\*\*/g, '<b>$1</b>').replace(/`([^`]+)`/g, '<code>$1</code>');
const add = (to, tag, cls, text) => { if (text == null || text === '') return null; const e = el(tag, cls, md(text)); to.appendChild(e); return e; };
const list = a => Array.isArray(a) ? a : [];
const item = x => typeof x === 'string' || typeof x === 'number' ? {text: String(x)} : x || {};
const fmt = (v, unit) => { const n = Number(v); if (!isFinite(n)) return String(v); const s = n.toLocaleString('en-US', {maximumFractionDigits: 2}); return !unit ? s : /^[$£€₹¥]$/.test(unit) ? unit + s : unit === '%' ? s + '%' : s + ' ' + unit; };
const localFile = src => typeof src === 'string' && !/^([a-z]+:|\/\/)/i.test(src);           // the deck never fetches anything from the web

/* ---------- one slide ---------- */
function picture(src, alt) {
  const box = el('div', 'picbox');
  if (!src || !localFile(src)) { box.appendChild(el('div', 'missing', esc(src ? 'Pictures must be files beside the deck: ' + src : 'No picture named'))); return box; }
  const img = el('img'); img.alt = alt || ''; img.src = src; img.decoding = 'sync';
  img.onerror = () => { box.innerHTML = ''; box.appendChild(el('div', 'missing', esc('Picture not found: ' + src))); };
  box.appendChild(img); return box;
}
function column(c, cls) {
  const d = el('div', 'col card ' + (cls || '')); c = c || {};
  add(d, 'h3', '', c.heading); add(d, 'p', '', c.text);
  if (list(c.items).length) { const ul = el('ul', 'plain'); c.items.forEach(x => ul.appendChild(el('li', '', md(item(x).text)))); d.appendChild(ul); }
  add(d, 'p', 'verdict', c.verdict);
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
      const t = el('div', 't'); add(t, 'p', 'lead', x.text); add(t, 'p', 'detail', x.detail); li.appendChild(t); ul.appendChild(li); });
    body.appendChild(ul);
  },
  columns(s, body) {
    const cols = list(s.columns).length ? s.columns : [s.left, s.right];
    const g = el('div', 'cols n' + cols.length); cols.forEach(c => g.appendChild(column(c, 'frag'))); body.appendChild(g);
  },
  compare(s, body) {
    const g = el('div', 'cols n2 compare');
    ['left', 'right'].forEach(k => g.appendChild(column(s[k], 'frag ' + k + (s.highlight === k ? ' pick' : ''))));
    body.appendChild(g);
  },
  stat(s, body) {
    const stats = list(s.stats).length ? s.stats : [{value: s.value, label: s.label}];
    const g = el('div', 'stats n' + stats.length);
    stats.forEach(x => { const d = el('div', 'stat card frag'); add(d, 'div', 'val', x.value); add(d, 'p', 'lbl', x.label); g.appendChild(d); });
    body.appendChild(g); add(body, 'p', 'under', s.text);
  },
  quote(s, body) {
    const q = el('figure', 'quote'); q.appendChild(el('blockquote', '', md(s.text || '')));
    const c = el('figcaption'); c.appendChild(el('span', 'who' + (s.by ? '' : ' missing'), md(s.by || 'Who said this? A quote needs a real name.'))); add(c, 'span', 'where', s.where); q.appendChild(c); body.appendChild(q);
  },
  image(s, body, head) {
    if (list(s.images).length) {
      const g = el('div', 'gallery n' + s.images.length);
      s.images.forEach(x => { const f = el('figure', 'card frag'); f.appendChild(picture(x.src, x.alt || x.caption)); add(f, 'figcaption', '', x.caption); g.appendChild(f); });
      body.appendChild(g); add(body, 'p', 'under', s.caption); return;
    }
    const w = el('div', 'withpic' + (s.side === 'left' ? ' picleft' : '') + (list(s.items).length || s.text ? '' : ' alone'));
    if (list(s.items).length || s.text) { const t = el('div', 'words'); add(t, 'p', '', s.text);
      if (list(s.items).length) { const ul = el('ul', 'plain'); s.items.forEach(x => ul.appendChild(el('li', 'frag', md(item(x).text)))); t.appendChild(ul); } w.appendChild(t); }
    const f = el('figure', 'card main'); f.appendChild(picture(s.image, s.alt || s.caption)); add(f, 'figcaption', '', s.caption); w.appendChild(f); body.appendChild(w);
  },
  timeline(s, body) {
    const ev = list(s.events), g = el('ol', 'timeline n' + ev.length);
    ev.forEach(x => { const li = el('li', 'frag'); add(li, 'div', 'when', x.when); li.appendChild(el('i', 'dot')); const c = el('div', 'card'); add(c, 'p', 'lead', x.what); add(c, 'p', 'detail', x.detail); li.appendChild(c); g.appendChild(li); });
    g.style.setProperty('--count', ev.length); body.appendChild(g);
  },
  process(s, body) {
    const st = list(s.steps), g = el('ol', 'process n' + st.length);
    st.forEach((x, i) => { x = typeof x === 'string' ? {name: x} : x; const li = el('li', 'card frag'); li.appendChild(el('span', 'n', String(i + 1))); add(li, 'p', 'lead', x.name); add(li, 'p', 'detail', x.detail); g.appendChild(li); });
    g.style.setProperty('--count', st.length); body.appendChild(g);
  },
  table(s, body) {
    const w = el('div', 'tablewrap card'), t = el('table');
    if (list(s.head).length) { const tr = el('tr'); s.head.forEach(h => tr.appendChild(el('th', '', md(h)))); const th = el('thead'); th.appendChild(tr); t.appendChild(th); }
    const tb = el('tbody'); list(s.rows).forEach(r => { const tr = el('tr', 'frag'); r.forEach((c, i) => tr.appendChild(el(i ? 'td' : 'th', /^[\s$£€₹]*-?[\d,.]+%?$/.test(String(c)) ? 'num' : '', md(c)))); tb.appendChild(tr); });
    t.appendChild(tb); w.appendChild(t); body.appendChild(w); add(body, 'p', 'under', s.caption);
  },
  chart(s, body) { body.appendChild(chart(s)); add(body, 'p', 'under', s.caption); },
  code(s, body) {
    const w = el('div', 'codewrap card'); add(w, 'div', 'lang', s.language);
    const pre = el('pre'); pre.appendChild(el('code', '', esc(Array.isArray(s.code) ? s.code.join('\n') : s.code || ''))); w.appendChild(pre); body.appendChild(w); add(body, 'p', 'under', s.caption);
  },
  closing(s, body) {
    if (list(s.items).length) { const ul = el('ul', 'next'); s.items.forEach(x => ul.appendChild(el('li', 'card frag', md(item(x).text)))); body.appendChild(ul); }
    add(body, 'div', 'cta', s.cta); add(body, 'p', 'under', s.text);
  }
};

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

function renderSlide(n, st, tall) {
  const s = SLIDES[n], type = LAYOUT[s.type] ? s.type : 'bullets';
  const sec = el('section', `slide st-${st} t-${type}${tall ? ' tall' : ''}`); sec.dataset.n = n;
  sec.setAttribute('aria-label', `Slide ${n + 1} of ${SLIDES.length}`);
  const deco = el('div', 'deco'); deco.setAttribute('aria-hidden', 'true');
  for (let i = 1; i <= 6; i++) deco.appendChild(el('i', 'd d' + i));
  if (st === 'immersive') for (let i = 1; i <= 3; i++) deco.appendChild(el('b', 'cube k' + i, '<s></s><s></s><s></s><s></s><s></s><s></s>'));
  sec.appendChild(deco);
  const frame = el('div', 'frame'), fit = el('div', 'fit'), head = el('header', 'head'), body = el('div', 'content');
  add(head, 'p', 'kicker', s.kicker);
  if (type !== 'quote') add(head, type === 'title' ? 'h1' : 'h2', 'h' + (String(s.title || '').length > 48 ? ' long' : ''), s.title);
  add(head, 'p', 'sub', s.sub);
  LAYOUT[type](s, body, head, n);
  if (type === 'quote') add(head, 'h2', 'h label', s.title);
  if (head.childNodes.length) fit.appendChild(head);
  if (body.childNodes.length) fit.appendChild(body);
  add(fit, 'p', 'source', s.source ? 'Source: ' + s.source : '');
  frame.appendChild(fit); sec.appendChild(frame);
  const foot = el('footer', 'foot'); foot.appendChild(el('span', 'ft', md(D.footer || D.title || ''))); foot.appendChild(el('span', 'pn', `${n + 1} / ${SLIDES.length}`)); sec.appendChild(foot);
  const stepping = s.build != null ? s.build : !!D.build;                                  // step-by-step reveals
  const frags = stepping ? [...sec.querySelectorAll('.frag')] : [];
  sec.querySelectorAll('.frag').forEach(f => { if (!stepping) f.classList.remove('frag'); });
  sec._frags = frags;
  return sec;
}
const reveal = (sec, k) => sec._frags.forEach((f, i) => f.classList.toggle('hidden', i >= k));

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
  sec.querySelectorAll('.picbox .missing, .chart > .missing').forEach(m => issues.push(m.textContent));
  sec.querySelectorAll('.picbox img').forEach(i => { if (!i.getAttribute('alt')) warn.push(`picture ${i.getAttribute('src')} has no "alt" or "caption"`); if (i.complete && !i.naturalWidth) issues.push('picture not found: ' + i.getAttribute('src')); });
  if (s.type === 'chart' && !s.source) warn.push('chart with no "source": say where the numbers come from');
  if (s.type === 'chart') { const d = seriesOf(s); if (d.series.some(x => x.values.length !== d.labels.length || x.values.some(v => !isFinite(v)))) issues.push('chart: every series needs one number per label');
    if (d.series.length > 4 || (s.chart === 'donut' && d.labels.length > 6)) warn.push('chart has too many series or slices to tell apart'); }
  const inked = e => { if (e instanceof SVGElement) return e.getBoundingClientRect(); const r = document.createRange(); r.selectNodeContents(e); return r.getBoundingClientRect(); };   // the words, not their boxes
  const labels = [...sec.querySelectorAll('.chart svg text, .chart .v, .chart .x')].filter(e => e.textContent.trim()).map(inked);
  if (labels.some((a, i) => labels.slice(i + 1).some(b => Math.min(a.right, b.right) - Math.max(a.left, b.left) > 2 && Math.min(a.bottom, b.bottom) - Math.max(a.top, b.top) > 3))) issues.push('chart labels run into each other');
  const words = [...sec.querySelectorAll('.head, .content')].filter(e => !e.querySelector('pre, table, .chart')).map(e => e.innerText).join(' ').split(/\s+/).filter(w => /\w/.test(w)).length;
  if (words > 60) warn.push(`${words} words on one slide (aim for 40 or fewer)`);
  const out = {slide: n + 1, type: s.type, style: st, fit: +sec.dataset.fit, issues, warnings: warn, words};
  probe.remove(); return out;
}

window.deck = {
  styles: STYLES, count: SLIDES.length, defaultStyle: DEFAULT_STYLE, title: D.title || '', report,
  show(n, st) { style = st || style; at = n; step = 1e9; paint(); },
  print(st) { style = st || style; buildPrint(); }
};

/* ---------- the viewer ---------- */
document.title = D.title || 'Presentation';
let stage, current, panel, bar, tallNow = false, presenter = null, idle = 0, typed = '';
const ready = () => Promise.all([document.fonts ? document.fonts.ready : 0, ...[...new Set(SLIDES.flatMap(s => [s.image, ...list(s.images).map(i => i.src)]).filter(localFile))]
  .map(src => new Promise(done => { const i = new Image(); i.onload = i.onerror = done; i.src = src; }))]);

const isTall = () => MODE === 'view' && innerWidth / innerHeight < 0.8;
function scaleStage() {
  if (!stage) return;
  const touch = matchMedia('(pointer: coarse)').matches || innerWidth < 700, room = MODE === 'view' && touch && !document.fullscreenElement ? 60 : 0;
  const w = tallNow ? 720 : 1280, h = tallNow ? 1280 : 720, k = Math.min(innerWidth / w, (innerHeight - room) / h);
  stage.style.width = w + 'px'; stage.style.height = h + 'px';
  stage.style.transform = `translate(${(innerWidth - w * k) / 2}px, ${(innerHeight - room - h * k) / 2}px) scale(${k})`;
}
function paint(dir) {
  const old = current, changed = !old || +old.dataset.n !== at || old.dataset.st !== style || tallNow !== isTall();
  tallNow = isTall(); scaleStage();
  document.body.dataset.style = style;
  if (changed || MODE === 'render') {
    stage.innerHTML = '';
    current = renderSlide(at, style, tallNow); current.dataset.st = style; stage.appendChild(current); fitSlide(current);
    if (dir && MODE === 'view') current.classList.add('entering', dir > 0 ? 'fwd' : 'back');
  }
  step = Math.max(0, Math.min(step, current._frags.length)); reveal(current, step);
  if (bar) { bar.querySelector('.count').textContent = `${at + 1} / ${SLIDES.length}`; document.getElementById('progress').style.width = (SLIDES.length > 1 ? at / (SLIDES.length - 1) * 100 : 100) + '%'; }
  if (MODE === 'view') { store.set('sessionStorage', ':at', at); try { history.replaceState(null, '', '#' + (at + 1)); } catch (e) {} sync(); }
}
function go(n, k, dir) { n = Math.max(0, Math.min(SLIDES.length - 1, n)); dir = dir || Math.sign(n - at); at = n; step = k || 0; paint(dir); }
function next() { if (step < current._frags.length) { step++; reveal(current, step); sync(); } else if (at < SLIDES.length - 1) go(at + 1, 0, 1); }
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

/* ---------- presenter view: a second window, or this one if the browser will not open another ---------- */
function sync() { if (presenter && !presenter.closed) presenter.postMessage({sfDeckState: 1, at, step, style}, '*'); }
function present() {
  let w = null; try { w = window.open(location.pathname + '?presenter=1&style=' + style + '#' + (at + 1), 'sf-presenter', 'width=1100,height=700'); } catch (e) {}
  if (w) { presenter = w; w.focus(); }
  else { const p = openPanel('inline-presenter', 'Presenter view (the browser would not open a second window)'); presenterUI(p, {next: () => { next(); p._update(); }, prev: () => { prev(); p._update(); }, state: () => ({at, step, style})}); }
}
function presenterUI(root, ctl) {
  const wrap = el('div', 'pv'); wrap.innerHTML = '<div class="now"><div class="lab">On screen</div><div class="slot"></div></div><div class="side"><div class="lab">Next</div><div class="slot nx"></div><div class="lab">Notes</div><div class="notes"></div></div>' +
    '<div class="ctl"><button class="pb">‹ Back</button><button class="nb">Next ›</button><span class="count"></span><span class="timer" role="timer">0:00</span><button class="tb">Pause</button><button class="rb">Reset</button><span class="clock"></span></div>';
  root.appendChild(wrap);
  const q = s => wrap.querySelector(s); let t0 = Date.now(), held = 0, running = true;
  const secs = () => Math.floor((held + (running ? Date.now() - t0 : 0)) / 1000);
  const tick = () => { if (!wrap.isConnected) return clearInterval(timer); const s = secs(); q('.timer').textContent = `${Math.floor(s / 60)}:${String(s % 60).padStart(2, '0')}`; q('.clock').textContent = new Date().toLocaleTimeString([], {hour: '2-digit', minute: '2-digit'}); };
  const timer = setInterval(tick, 500); tick();
  q('.tb').onclick = () => { if (running) held += Date.now() - t0; else t0 = Date.now(); running = !running; q('.tb').textContent = running ? 'Pause' : 'Start'; tick(); };
  q('.rb').onclick = () => { held = 0; t0 = Date.now(); tick(); };
  q('.pb').onclick = ctl.prev; q('.nb').onclick = ctl.next;
  let seen = '';
  root._update = () => {
    const c = ctl.state(), key = [c.at, c.step, c.style].join(); if (key === seen) return; seen = key;
    const put = (slot, n, k) => { slot.innerHTML = ''; if (n >= SLIDES.length) { slot.appendChild(el('div', 'end', 'End of the deck')); return; } const t = thumb(n, c.style, k); slot.appendChild(t); t._fit(); return t; };
    const now = put(q('.now .slot'), c.at, c.step), more = now.firstChild._frags.length - Math.min(c.step, now.firstChild._frags.length);
    put(q('.nx'), c.at + 1, null);
    q('.notes').innerHTML = md(SLIDES[c.at].notes || 'No notes for this slide.').replace(/\n/g, '<br>');
    q('.count').textContent = `Slide ${c.at + 1} of ${SLIDES.length}` + (more ? ` · ${more} more to reveal` : '');
  };
  root._update();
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
  const line = el('div'); line.id = 'progresswrap'; line.innerHTML = '<div id="progress"></div>'; document.body.appendChild(line);
  bar = el('nav'); bar.id = 'bar'; bar.setAttribute('aria-label', 'Presentation controls');
  [['‹', 'Back (left arrow)', prev, 'prev'], [null], ['›', 'Next (right arrow or space)', next, 'next'], ['▦', 'All slides (G)', overview, 'ov'], ['🎨', 'Style (S)', picker, 'sty'], ['🗒', 'Presenter view with notes (P)', present, 'pres'], ['⛶', 'Full screen (F)', full, 'fs'], ['⎙', 'Print or save as PDF', print_, 'pr']]
    .forEach(([label, title, fn, id]) => { if (label == null) { bar.appendChild(el('span', 'count')); return; } const b = el('button', 'b-' + id, label); b.title = title; b.setAttribute('aria-label', title); b.onclick = e => { e.stopPropagation(); fn(); b.blur(); }; bar.appendChild(b); });
  document.body.appendChild(bar);
  paint();
  const wake = () => { document.body.classList.remove('idle'); clearTimeout(idle); idle = setTimeout(() => document.body.classList.add('idle'), 2600); };
  ['mousemove', 'pointerdown', 'keydown'].forEach(t => addEventListener(t, wake)); wake();
  addEventListener('keydown', e => {
    if (e.ctrlKey || e.metaKey || e.altKey) return;
    if (e.key === 'Escape') { closePanel(); return; }
    const k = e.key.toLowerCase();
    if (k === 'g' || k === 'o') return overview(); if (k === 's') return picker();
    if (panel && !panel.classList.contains('inline-presenter')) return;
    if (e.target.tagName === 'BUTTON' && (e.key === ' ' || e.key === 'Enter')) return;
    if (['ArrowRight', 'ArrowDown', 'PageDown', ' ', 'Enter'].includes(e.key)) { e.preventDefault(); if (e.key === 'Enter' && typed) { go(+typed - 1); typed = ''; } else next(); }
    else if (['ArrowLeft', 'ArrowUp', 'PageUp', 'Backspace'].includes(e.key)) { e.preventDefault(); prev(); }
    else if (e.key === 'Home') go(0); else if (e.key === 'End') go(SLIDES.length - 1);
    else if (k === 'f') full(); else if (k === 'p') present();
    if (/^\d$/.test(e.key)) typed += e.key; else typed = '';
    if (panel && panel._update) panel._update();
  });
  let down = null;
  stage.addEventListener('pointerdown', e => { down = {x: e.clientX, y: e.clientY}; });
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

ready().then(() => {
  if (MODE === 'print') { document.body.classList.add('printing'); buildPrint(); }
  else if (MODE === 'presenter') presenterWindow();
  else viewer();
  window.__ready = true;
});
})();
