/* puppet stage: the puppet builder. A character is a spec with swappable parts (head, hair or hat, face, outfit, hand prop);
   Puppet.svg(spec, state) returns it as one SVG drawing, flat 2D, big head, simple face, thick ink outline. Nothing here keeps
   state between calls: the same spec and state always give the same drawing.

   Units: the drawing is 320 x 320 (VIEW), feet at (0, 0), up is negative y, a standard character about 190 tall.
   A spec:   {name, role, skin, scale, head: round|box|wide,
              hair: {style: short|side|long|bun|curly|pony|balding|wig|bald, color},
              hat:  {type: cap|flatcap|bowler|tophat|tricorne|sunhat|hardhat, color, band},
              face: {moustache, beard, glasses, cheeks, brow},
              outfit: {type: shirt|overalls|coat|dress|vest|hoodie, top, bottom, accent, shoes},
              prop: wrench|bottle|paper|plug|clipboard|spanner... (see PROPS)}
   A state:  {pose: a name or a pose from Puppet.pose()/mix(), phase (walk, run, wave, work: turns of the cycle), face: neutral|happy|
              angry|scared|surprised|sad, blink: true, talk: 0..1 (how far the mouth is open), dir: 1 right, -1 left, 0 to the camera,
              prop: overrides the spec's (null for an empty hand), air: lift off the ground in drawing units}
   Angles are degrees: 0 hangs straight down, positive swings toward the way the character faces, 180 is straight up. */
(function () {
  const INK = '#231f2e', VIEW = { x: -160, y: -295, w: 320, h: 320 };
  const HIP = -51, SH = -105, NECK = -109, HC = -147, UA = 25, FA = 23, TH = 23, SN = 23;
  const R = Math.PI / 180, f = v => Math.round(v * 10) / 10;
  const dirv = a => [Math.sin(a * R), Math.cos(a * R)];

  // ---- poses: every pose is numbers, so any two can be mixed ----
  const BASE = { armA: [8, 6], armB: [-8, -6], legA: [0, 0], legB: [0, 0], lean: 0, head: 0, lift: 0, shrug: 0, air: 0 };
  const P = (o) => Object.assign({}, BASE, o);
  const POSES = {
    stand: () => P({}),
    walk: (p) => { const s = Math.sin(2 * Math.PI * p), c = Math.cos(2 * Math.PI * p);
      return P({ legA: [26 * s, 34 * Math.max(0, -c)], legB: [-26 * s, 34 * Math.max(0, c)], armA: [-30 * s, 16], armB: [30 * s, 16], lean: 3, head: 0 }); },
    run: (p) => { const s = Math.sin(2 * Math.PI * p), c = Math.cos(2 * Math.PI * p);
      return P({ legA: [40 * s + 8, 30 + 55 * Math.max(0, -c)], legB: [-40 * s + 8, 30 + 55 * Math.max(0, c)], armA: [-52 * s + 10, 85], armB: [52 * s + 10, 85], lean: 13, air: 7 * Math.abs(s) }); },
    point: () => P({ armA: [88, 4], lean: 4, head: -3 }),
    pointup: () => P({ armA: [150, 6], lean: 0, head: -4 }),
    shrug: () => P({ armA: [38, 88], armB: [-38, -88], shrug: 5, head: 7 }),
    surprised: () => P({ armA: [138, 22], armB: [-138, -22], legA: [9, 0], legB: [-9, 0], lean: -7, head: -5 }),
    cheer: () => P({ armA: [165, 8], armB: [-165, -8], lean: -2, head: -4 }),
    wave: (p) => P({ armA: [150, 25 + 28 * Math.sin(2 * Math.PI * p)], head: 3 }),
    think: () => P({ armA: [28, 128], armB: [20, 70], head: 8, lean: 2 }),
    hips: () => P({ armA: [-42, 100], armB: [42, -100] }),
    hold: () => P({ armA: [52, 62] }),
    show: () => P({ armA: [70, 40], armB: [-20, -30], lean: 2 }),
    work: (p) => P({ armA: [62 + 14 * Math.sin(2 * Math.PI * p), 38], armB: [54 - 14 * Math.sin(2 * Math.PI * p), 46], lean: 12, head: 6 }),
    push: () => P({ armA: [78, 6], armB: [70, 10], legA: [18, 0], legB: [-24, 14], lean: 20 }),
    sit: () => P({ legA: [84, 84], legB: [78, 82], armA: [20, 40], armB: [-6, 30] }),
    drive: () => P({ legA: [84, 84], legB: [78, 82], armA: [58, 34], armB: [50, 44], lean: 3 }),
    cower: () => P({ armA: [150, 95], armB: [-150, -95], legA: [14, 30], legB: [-14, 30], lean: -4, head: 10 }),
  };
  const LERP = (a, b, k) => a + (b - a) * k;
  function pose(name, phase) { if (name && typeof name === 'object') return name; const fn = POSES[name] || POSES.stand; return fn(phase || 0); }
  function mix(a, b, k) {
    a = pose(a); b = pose(b); k = Math.max(0, Math.min(1, k)); const o = {};
    for (const key in BASE) o[key] = Array.isArray(BASE[key]) ? [LERP(a[key][0], b[key][0], k), LERP(a[key][1], b[key][1], k)] : LERP(a[key], b[key], k);
    return o;
  }
  /* How far one turn of the leg cycle carries a character, in drawing units: walk and run speed must match it or feet slide.
     Multiply by the card's metres per unit (Puppet.unit(spec)) for metres. */
  const STRIDE = { walk: 4 * (TH + SN) * Math.sin(26 * R), run: 4 * (TH + SN) * Math.sin(40 * R) * 1.25 };
  const unit = (spec) => 1.62 * ((spec && spec.scale) || 1) / 190;            // metres per drawing unit: a standard character stands 1.62 m

  // ---- small SVG helpers ----
  const el = (tag, a, inner) => '<' + tag + Object.keys(a).map(k => a[k] === undefined ? '' : ' ' + k + '="' + a[k] + '"').join('') + (inner === undefined ? '/>' : '>' + inner + '</' + tag + '>');
  const shape = (tag, a, fill, sw) => el(tag, Object.assign({ fill: fill, stroke: INK, 'stroke-width': sw === undefined ? 4 : sw, 'stroke-linejoin': 'round', 'stroke-linecap': 'round' }, a));
  const path = (d, fill, sw) => shape('path', { d: d }, fill, sw);
  const line = (d, sw, col) => el('path', { d: d, fill: 'none', stroke: col || INK, 'stroke-width': sw || 3.5, 'stroke-linecap': 'round', 'stroke-linejoin': 'round' });
  const limb = (pts, w, col) => { const d = 'M' + pts.map(p => f(p[0]) + ',' + f(p[1])).join(' L'); return line(d, w + 8, INK) + line(d, w, col); };
  const shade = (hex, k) => { const n = parseInt(hex.slice(1), 16), c = [n >> 16, (n >> 8) & 255, n & 255].map(v => Math.max(0, Math.min(255, Math.round(v * k)))); return '#' + c.map(v => v.toString(16).padStart(2, '0')).join(''); };

  // ---- hand props: drawn at the leading hand. `up`: stays upright whatever the arm does ----
  const PROPS = {
    wrench: { len: 36, draw: () => path('M-3,2 L-3,24 Q-9,27 -8,34 L-3,31 L3,31 L8,34 Q9,27 3,24 L3,2 Z', '#b9bec9', 3) },
    bottle: { up: 1, len: 26, draw: () => path('M-7,-4 L-7,-20 Q-7,-25 -3,-27 L-3,-34 L3,-34 L3,-27 Q7,-25 7,-20 L7,-4 Z', '#9fd3c7', 3) + shape('rect', { x: -4.5, y: -39, width: 9, height: 5, rx: 1 }, '#8a5a2b', 3) + shape('rect', { x: -7, y: -19, width: 14, height: 9 }, '#f6efd9', 2) },
    paper: { up: 1, len: 34, draw: () => shape('rect', { x: -13, y: -36, width: 26, height: 34, rx: 2 }, '#fbf3dc', 3) + line('M-7,-28 H7 M-7,-21 H7 M-7,-14 H3', 2) + shape('circle', { cx: 6, cy: -9, r: 3.5 }, '#c8452f', 1.5) },
    plug: { up: 1, len: 26, draw: () => line('M0,6 Q-6,40 -30,58', 9, INK) + line('M0,6 Q-6,40 -30,58', 4, '#3c4250') + shape('rect', { x: -7, y: -12, width: 14, height: 20, rx: 4 }, '#f2f2f2', 3) + shape('rect', { x: -4, y: -22, width: 8, height: 11, rx: 2 }, '#3c4250', 3) },
    clipboard: { up: 1, len: 34, draw: () => shape('rect', { x: -14, y: -36, width: 28, height: 36, rx: 3 }, '#a8743c', 3) + shape('rect', { x: -10, y: -31, width: 20, height: 27 }, '#fbf7ea', 2) + shape('rect', { x: -5, y: -40, width: 10, height: 6, rx: 2 }, '#b9bec9', 2) + line('M-6,-24 H6 M-6,-18 H6 M-6,-12 H2', 2) },
    stopwatch: { up: 1, len: 22, draw: () => shape('rect', { x: -2.5, y: -31, width: 5, height: 6 }, '#b9bec9', 2.5) + shape('circle', { cx: 0, cy: -14, r: 12 }, '#fdfbf1', 3) + line('M0,-14 L0,-22 M0,-14 L5,-11', 2.5) },
    flag: { len: 60, draw: () => line('M0,-4 L0,58', 8, INK) + line('M0,-4 L0,58', 3.5, '#a8743c') + path('M2,30 L30,37 L2,56 Z', '#e4572e', 3) },
    cane: { up: 1, len: 6, draw: () => line('M0,-6 L0,50', 8, INK) + line('M0,-6 L0,50', 3.5, '#6b4a2b') },
    oilcan: { up: 1, len: 26, draw: () => path('M-10,-2 L-8,-18 L8,-18 L10,-2 Z', '#c8452f', 3) + line('M6,-16 L22,-28', 7, INK) + line('M6,-16 L22,-28', 3, '#b9bec9') + shape('rect', { x: -4, y: -23, width: 8, height: 5 }, '#b9bec9', 2.5) },
  };

  function hairBack(h, c) {
    if (!h) return '';
    if (h.style === 'long') return shape('rect', { x: -49, y: -186, width: 98, height: 92, rx: 30 }, c);
    if (h.style === 'bun') return shape('circle', { cx: 0, cy: -196, r: 15 }, c);
    if (h.style === 'pony') return path('M-38,-170 Q-72,-168 -66,-128 Q-63,-112 -54,-118 Q-58,-140 -40,-150 Z', c);
    if (h.style === 'wig') return [-126, -140].map(y => shape('circle', { cx: -45, cy: y, r: 10 }, c) + shape('circle', { cx: 45, cy: y, r: 10 }, c)).join('') + path('M-10,-112 Q-34,-100 -44,-84 L-30,-84 Q-22,-98 -6,-104 Z', c, 3);
    return '';
  }
  function hairFront(h, c, hat) {
    if (!h || h.style === 'bald') return '';
    const cap = 'M-45,-150 Q-48,-194 0,-192 Q48,-194 45,-150 Q', top = cap;
    if (hat) return h.style === 'balding' ? '' : path('M-45,-158 Q-47,-140 -41,-132 L-37,-160 Z M45,-158 Q47,-140 41,-132 L37,-160 Z', c, 3);     // under a hat only the sides show
    switch (h.style) {
      case 'side': return path(top + '34,-176 8,-178 Q-18,-168 -36,-150 Z', c);
      case 'curly': return [-40, -24, -6, 12, 28, 42].map((x, i) => shape('circle', { cx: x, cy: -176 - 9 * Math.sin((i + .5) * Math.PI / 6), r: 13 }, c)).join('') + [-44, 44].map(x => shape('circle', { cx: x, cy: -160, r: 10 }, c)).join('');
      case 'balding': return path('M-45,-150 Q-50,-170 -40,-176 Q-36,-160 -38,-142 Z M45,-150 Q50,-170 40,-176 Q36,-160 38,-142 Z', c, 3);
      case 'wig': return path(top + '26,-174 0,-176 Q-26,-174 -45,-150 Z', c);
      case 'long': case 'bun': case 'pony': return path(top + '30,-172 4,-180 Q-22,-172 -45,-150 Z', c);
      default: return path(top + '28,-172 0,-170 Q-28,-172 -45,-150 Z', c);
    }
  }
  function hat(h) {
    if (!h) return ['', -192];
    const c = h.color || '#3c4250', b = h.band || shade(c, .7);
    switch (h.type) {
      case 'cap': return [path('M10,-165 L62,-161 Q70,-157 62,-153 L10,-156 Z', shade(c, .8)) + path('M-45,-158 Q-48,-200 0,-198 Q48,-200 45,-158 Z', c) + shape('circle', { cx: 0, cy: -199, r: 3.5 }, b, 2.5), -204];
      case 'flatcap': return [path('M-46,-162 Q-50,-192 -6,-194 Q40,-196 58,-170 Q62,-160 50,-160 Z', c) + line('M30,-163 Q52,-166 58,-170', 3), -198];
      case 'bowler': return [path('M-40,-166 Q-42,-212 0,-212 Q42,-212 40,-166 Z', c) + shape('rect', { x: -40, y: -176, width: 80, height: 9 }, b, 3) + shape('rect', { x: -58, y: -168, width: 116, height: 9, rx: 4.5 }, c), -216];
      case 'tophat': return [shape('rect', { x: -33, y: -244, width: 66, height: 80, rx: 4 }, c) + shape('rect', { x: -33, y: -182, width: 66, height: 12 }, b, 3) + shape('rect', { x: -56, y: -168, width: 112, height: 9, rx: 4.5 }, c), -248];
      case 'tricorne': return [path('M-66,-170 Q-34,-178 0,-212 Q34,-178 66,-170 Q34,-156 0,-160 Q-34,-156 -66,-170 Z', c) + line('M-58,-170 Q-30,-174 0,-203 Q30,-174 58,-170', 3, b), -216];
      case 'sunhat': return [path('M-36,-170 Q-38,-208 0,-208 Q38,-208 36,-170 Z', c) + shape('ellipse', { cx: 0, cy: -169, rx: 68, ry: 11 }, c) + path('M-36,-174 Q0,-166 36,-174 L36,-183 Q0,-175 -36,-183 Z', b, 3) + shape('circle', { cx: 26, cy: -181, r: 7 }, '#f6d55c', 3), -212];
      case 'hardhat': return [path('M-46,-162 Q-48,-206 0,-206 Q48,-206 46,-162 Z', c) + shape('rect', { x: -52, y: -168, width: 112, height: 9, rx: 4.5 }, c) + line('M0,-205 L0,-170', 3), -210];
    }
    return ['', -192];
  }

  function face(sp, st, sx) {
    const F = sp.face || {}, name = st.face || 'neutral', brow = F.brow || INK, ey = HC - 3, my = HC + 19 + (F.moustache ? 4 : 0);
    let o = '';
    if (F.cheeks || name === 'happy') o += [-1, 1].map(s => el('ellipse', { cx: f(sx + s * 27), cy: HC + 9, rx: 7, ry: 4.5, fill: '#f08a7b', opacity: .55 })).join('');
    if (F.beard) o += path('M-41,' + (HC + 2) + ' Q-42,' + (HC + 44) + ' ' + sx + ',' + (HC + 50) + ' Q42,' + (HC + 44) + ' 41,' + (HC + 2) + ' Q' + (sx + 24) + ',' + (HC + 14) + ' ' + sx + ',' + (HC + 10) + ' Q' + (sx - 24) + ',' + (HC + 14) + ' -41,' + (HC + 2) + ' Z', F.beard, 3);
    // eyes
    const wide = name === 'scared' || name === 'surprised';
    for (const s of [-1, 1]) {
      const x = sx + s * 15;
      if (st.blink) o += line('M' + f(x - 6) + ',' + ey + ' Q' + f(x) + ',' + (ey + 4) + ' ' + f(x + 6) + ',' + ey, 3.5);
      else if (wide) o += shape('circle', { cx: f(x), cy: ey, r: 9.5 }, '#fff', 3) + el('circle', { cx: f(x + (name === 'scared' ? -s : 0)), cy: ey, r: 3.2, fill: INK });
      else if (name === 'happy') o += line('M' + f(x - 6) + ',' + (ey + 2) + ' Q' + f(x) + ',' + (ey - 7) + ' ' + f(x + 6) + ',' + (ey + 2), 3.8);
      else o += el('ellipse', { cx: f(x), cy: ey, rx: 4.6, ry: name === 'angry' ? 5 : 6.4, fill: INK }) + el('circle', { cx: f(x + 1.5), cy: ey - 2.4, r: 1.5, fill: '#fff' });
      const by = ey - (wide ? 17 : 13), a = { neutral: [0, 0], happy: [-2, -2], angry: [-4, 4], scared: [3, -4], surprised: [-3, -3], sad: [3, -3] }[name] || [0, 0];
      const outer = by + a[0], inner = by + a[1];
      if (name !== 'neutral' || F.brows) o += line('M' + f(x + s * 8) + ',' + f(outer) + ' L' + f(x - s * 7) + ',' + f(inner), 3.6, brow);
    }
    if (F.glasses) o += [-1, 1].map(s => el('circle', { cx: f(sx + s * 15), cy: ey, r: 11.5, fill: '#fff', 'fill-opacity': .22, stroke: INK, 'stroke-width': 3 })).join('') + line('M' + f(sx - 4) + ',' + ey + ' H' + f(sx + 4), 3);
    if (sx) o += line('M' + f(sx + 3) + ',' + (HC + 3) + ' q6,4 0,8', 2.8);
    // mouth
    const talk = st.talk || 0, red = '#7a2130';
    if (talk > 0.12) o += shape('ellipse', { cx: sx, cy: my, rx: f(9 - 2 * talk), ry: f(2 + 8 * talk) }, red, 3) + (talk > .5 ? el('ellipse', { cx: sx, cy: f(my + 5 * talk), rx: 4.5, ry: 2.5, fill: '#e8798a' }) : '');
    else if (name === 'happy') o += path('M' + (sx - 13) + ',' + (my - 4) + ' Q' + sx + ',' + (my + 16) + ' ' + (sx + 13) + ',' + (my - 4) + ' Z', red, 3) + el('ellipse', { cx: sx, cy: my + 4, rx: 5, ry: 2.6, fill: '#e8798a' });
    else if (name === 'angry') o += line('M' + (sx - 10) + ',' + (my + 4) + ' Q' + sx + ',' + (my - 5) + ' ' + (sx + 10) + ',' + (my + 4), 3.8);
    else if (name === 'sad') o += line('M' + (sx - 8) + ',' + (my + 3) + ' Q' + sx + ',' + (my - 3) + ' ' + (sx + 8) + ',' + (my + 3), 3.5);
    else if (name === 'scared') o += path('M' + (sx - 11) + ',' + my + ' q3.7,-7 7.3,0 t7.3,0 t7.3,0 q-3,12 -11,12 t-11,-12 Z', red, 3);
    else if (name === 'surprised') o += shape('ellipse', { cx: sx, cy: my + 1, rx: 5.5, ry: 7 }, red, 3);
    else o += line('M' + (sx - 9) + ',' + (my - 1) + ' Q' + sx + ',' + (my + 5) + ' ' + (sx + 9) + ',' + (my - 1), 3.5);
    if (F.moustache) o += path('M' + sx + ',' + (HC + 12) + ' q-9,-6 -18,3 q9,4 18,1 q9,3 18,-1 q-9,-9 -18,-3 Z', F.moustache, 2.5);
    return o;
  }

  function outfit(sp) {
    const O = sp.outfit || {}, top = O.top || '#4f86c6', acc = O.accent || '#f6d55c', t = O.type || 'shirt';
    let back = '', o = '';
    if (t === 'dress') back = path('M-23,-74 L-33,-20 Q0,-12 33,-20 L23,-74 Z', top);
    if (t === 'coat') back = path('M-25,-60 L-29,-30 Q0,-24 29,-30 L25,-60 Z', top);
    o += shape('rect', { x: -25, y: -111, width: 50, height: t === 'dress' ? 46 : 66, rx: 13 }, top);
    if (t === 'overalls') o += path('M-25,-78 L-14,-78 L-14,-100 L-8,-100 L-8,-84 L8,-84 L8,-100 L14,-100 L14,-78 L25,-78 L25,-58 Q25,-45 12,-45 L-12,-45 Q-25,-45 -25,-58 Z', O.bottom || '#3f5d8a', 3.5) + shape('rect', { x: -7, y: -74, width: 14, height: 10, rx: 2 }, shade(O.bottom || '#3f5d8a', 1.2), 2.5) + [-11, 11].map(x => el('circle', { cx: x, cy: -92, r: 2.4, fill: acc })).join('');
    if (t === 'coat') o += line('M0,-104 L0,-34', 3) + [-92, -78, -64].map(y => el('circle', { cx: 6, cy: y, r: 2.6, fill: acc })).join('') + path('M-12,-110 L0,-92 L12,-110 Z', O.shirt || '#f6efd9', 3);
    if (t === 'vest') o += path('M-25,-104 L-9,-106 L0,-86 L9,-106 L25,-104 L25,-58 Q25,-46 12,-46 L-12,-46 Q-25,-46 -25,-58 Z', O.vest || '#5b4636', 3.5) + [-78, -66, -54].map(y => el('circle', { cx: 0, cy: y, r: 2.4, fill: acc })).join('') + path('M-9,-107 L0,-101 L9,-107 L9,-98 L0,-103 L-9,-98 Z', acc, 2.5);
    if (t === 'dress') o += shape('rect', { x: -25, y: -76, width: 50, height: 8, rx: 3 }, acc, 3) + path('M-10,-110 Q0,-98 10,-110', 'none', 3);
    if (t === 'hoodie') o += path('M-17,-70 L17,-70 L21,-52 L-21,-52 Z', shade(top, .85), 3) + line('M-6,-106 L-6,-92 M6,-106 L6,-92', 2.5, '#f6efd9');
    if (t === 'shirt') o += path('M-11,-110 L0,-98 L11,-110', 'none', 3) + (O.accent ? shape('rect', { x: -25, y: -56, width: 50, height: 7 }, acc, 3) : '');
    return [back, o];
  }

  /* The drawing. Returns {svg, out}: out lists parts that reach past the card's edge (a hand, a prop, a hat). */
  function build(spec, st) {
    st = st || {}; const O = spec.outfit || {}, skin = spec.skin || '#f2c9a0', p = pose(st.pose || 'stand', st.phase), dir = st.dir === undefined ? 1 : st.dir;
    const sx = dir ? 9 : 0, legc = O.type === 'dress' ? (O.legs || skin) : (O.bottom || '#3c4250'), sleeve = O.sleeve || O.top || '#4f86c6';
    const propName = st.prop === undefined ? spec.prop : st.prop, prop = propName && PROPS[propName];
    // legs, in the page's own space; the body drops so the lower shoe stands on the ground
    const legs = [['legB', -11], ['legA', 11]].map(([k, x]) => { const [h, kn] = p[k], a = dirv(h), b = dirv(h - kn), knee = [x + TH * a[0], HIP + TH * a[1]];
      return { hip: [x, HIP], knee, foot: [knee[0] + SN * b[0], knee[1] + SN * b[1]] }; });
    const dy = -(Math.max(legs[0].foot[1], legs[1].foot[1]) + 5) - (p.air || 0) - (st.air || 0);
    const ext = { x0: -50, x1: 50, y0: 0 }; const reach = (x, y) => { ext.x0 = Math.min(ext.x0, x); ext.x1 = Math.max(ext.x1, x); ext.y0 = Math.min(ext.y0, y); };
    let lower = '';
    for (const L of legs) { lower += limb([L.hip, L.knee, L.foot], 15, legc) + shape('ellipse', { cx: f(L.foot[0] + 4), cy: f(L.foot[1] - 1.5), rx: 11.5, ry: 6.5 }, O.shoes || '#3a2f2a'); reach(L.foot[0] - 12, 0); reach(L.foot[0] + 16, 0); }
    // arms, in the torso's space (it leans about the hips)
    const lr = p.lean * R, tor = (x, y) => { const X = x, Y = y - HIP; return [X * Math.cos(lr) - Y * Math.sin(lr), HIP + X * Math.sin(lr) + Y * Math.cos(lr) + dy]; };
    const arm = (k, x) => { const [a, b] = p[k], u = dirv(a), v = dirv(a + b), s = [x, SH + 9 - p.shrug], e = [s[0] + UA * u[0], s[1] + UA * u[1]], h = [e[0] + FA * v[0], e[1] + FA * v[1]];
      const w = tor(h[0], h[1]); reach(w[0] - 9, w[1] - 9); reach(w[0] + 9, w[1] - 9); return { s, e, h, fa: a + b }; };
    const A = arm('armA', 24), B = arm('armB', -24);
    const hand = (m) => shape('circle', { cx: f(m.h[0]), cy: f(m.h[1]), r: 7.5 }, skin, 3.5);
    let held = '';
    if (prop) { const v = prop.up ? [0, -1] : dirv(A.fa), w = tor(A.h[0] + v[0] * prop.len, A.h[1] + v[1] * prop.len); reach(w[0] - 14, w[1] - 6); reach(w[0] + 14, w[1] - 6);
      held = '<g transform="translate(' + f(A.h[0]) + ',' + f(A.h[1]) + ') rotate(' + f(prop.up ? -p.lean : -A.fa) + ')">' + prop.draw() + '</g>'; }
    const armB = limb([B.s, B.e, B.h], 13, sleeve) + hand(B), armA = limb([A.s, A.e, A.h], 13, sleeve) + held + hand(A);
    const [oBack, oFront] = outfit(spec), hc = (spec.hair && spec.hair.color) || '#4a3526', [hatS, hatTop] = hat(spec.hat);
    const headShape = spec.head === 'box' ? shape('rect', { x: -43, y: HC - 42, width: 86, height: 84, rx: 24 }, skin) : shape('ellipse', { cx: 0, cy: HC, rx: spec.head === 'wide' ? 47 : 44, ry: spec.head === 'wide' ? 40 : 42 }, skin);
    const ears = (dir ? [-1] : [-1, 1]).map(s => shape('circle', { cx: s * 43, cy: HC + 3, r: 7.5 }, skin, 3.5)).join('');
    const head = '<g transform="rotate(' + f(p.head) + ' 0 ' + NECK + ')">' + hairBack(spec.hair, hc) + ears + headShape + face(spec, st, sx) + hairFront(spec.hair, hc, !!spec.hat) + hatS + '</g>';
    const top = tor(0, hatTop - 4), wide = spec.hat && /sunhat|tricorne|bowler|tophat/.test(spec.hat.type) ? 70 : 52; reach(top[0] - wide, top[1]); reach(top[0] + wide, top[1]);
    const upper = '<g transform="rotate(' + f(p.lean) + ' 0 ' + HIP + ')">' + armB + oFront + head + armA + '</g>';
    const body = '<g transform="translate(0,' + f(dy) + ')">' + lower + '<g transform="rotate(' + f(p.lean) + ' 0 ' + HIP + ')">' + oBack + '</g>' + upper + '</g>';
    const out = []; if (ext.x0 < VIEW.x + 2 || ext.x1 > VIEW.x + VIEW.w - 2) out.push('side'); if (ext.y0 < VIEW.y + 2) out.push('top');
    return { inner: dir < 0 ? '<g transform="scale(-1,1)">' + body + '</g>' : body, out, headTop: -top[1], lift: -dy };
  }
  function svg(spec, st, px) {
    const b = build(spec, st), h = px || 640;
    return { svg: '<svg xmlns="http://www.w3.org/2000/svg" width="' + h + '" height="' + h + '" viewBox="' + [VIEW.x, VIEW.y, VIEW.w, VIEW.h].join(' ') + '">' + b.inner + '</svg>', out: b.out, headTop: b.headTop };
  }

  window.Puppet = { INK, VIEW, POSES, PROPS, STRIDE, pose, mix, unit, svg, shade,
    FACES: ['neutral', 'happy', 'angry', 'scared', 'surprised', 'sad'], REQUIRED: ['stand', 'walk', 'run', 'point', 'shrug', 'surprised'] };
})();
