/* puppet stage: the player. The whole film is a function of the frame number: renderAt(frame) asks the shot that owns that
   frame where the camera, the puppets, the props and the words are, and draws exactly that. Nothing is remembered from one frame
   to the next, so a frame always renders the same, in any order, and the page can also play live with its sound.

   film.js describes the film:  PuppetStage.film({cast: {id: spec}, lead: id, sets: {name: {build(K), view, mark}}, shots: [...]})
   A shot:  {id, at: 'l3' | 'l3+0.5' | 'l3@0.5' (half way through the line) | 'l3.end-0.4' | 0, set: 'name', draw(s)}   it runs until the next shot starts (a hard cut).
   Times come from timing.js (written by make.py voice from script.json), so pictures follow the words.

   Inside draw(s):
     s.u seconds into the shot, s.dur its length, s.t film seconds, s.at('l4+0.3') that moment in shot seconds
     s.k(t0, t1) 0..1 between two shot times, s.ease(k), s.mix(a, b, k) for numbers and lists
     s.cam(pos, look, fov)                 the camera; s.push(pos0, pos1, look0, look1, fov) moves it slowly over the whole shot
     s.actor(id, {x, z, y, dir, pose, phase, face, talk, prop, ride})    a puppet (dir 1 faces right, -1 left, 0 the camera)
     s.walk(id, {from: [x, z], to: [x, z], t0, t1, run, ...state})       walks or runs; the leg cycle is tied to the distance covered
     s.pose([[0, 'stand'], [1.2, 'point'], [3, 'wave', 2]])              a pose that changes at those shot times (third: cycles a second)
     s.key([[0, 'neutral'], [1.2, 'happy']])                             a value that switches at those times (faces, props, dir)
     s.word('l4', 'engine') about when that word of the line is spoken, in shot seconds; s.tint('rgba(255,150,80,.3)') a colour wash
     s.says('l4') how far the mouth is open if that line is being spoken now; s.voice() for any line
     s.title(title, hook), s.stamp('1888', t0), s.note('words', t0, t1), s.tag('LEGEND', t0), s.text(str, {x, y, size, ...})
     s.set the handles the set's build() returned; Stage.roll(wheel, metres) turns a wheel */
window.PuppetStage = (function () {
  let F = null, TM = null, fps = 30, total = 0, shots = [], sets = {}, cards = {}, mode = 'play', overlay, ready = false;
  const Q = new URLSearchParams(location.search), clamp = (v, a, b) => Math.max(a, Math.min(b, v));
  const ease = (k) => { k = clamp(k, 0, 1); return k * k * (3 - 2 * k); };
  const mixv = (a, b, k) => Array.isArray(a) ? a.map((v, i) => v + (b[i] - v) * k) : a + (b - a) * k;
  const hash = (s) => { let h = 7; for (const c of String(s)) h = (h * 31 + c.charCodeAt(0)) % 9973; return h / 9973; };

  function film(def) { F = def; }
  function when(expr) {
    if (typeof expr === 'number') return expr;
    const m = /^([A-Za-z_][\w]*)(\.end|@[\d.]+)?\s*([+-]\s*[\d.]+)?$/.exec(String(expr).trim()); if (!m) throw new Error('bad time: ' + expr);
    let base; if (m[1] === 'end') base = TM.seconds; else { const l = TM.lines.find(x => x.id === m[1]); if (!l) throw new Error('script.json has no line called ' + m[1]); base = l.t + (m[2] === '.end' ? l.d : m[2] ? l.d * parseFloat(m[2].slice(1)) : 0); }
    return base + (m[3] ? parseFloat(m[3].replace(/\s/g, '')) : 0);
  }
  function env(frame) { const e = TM.env || ''; return frame >= 0 && frame < e.length ? (+e[frame]) / 9 : 0; }

  // ---- what a shot's draw() is given ----
  function Ctx(shot, frame) {
    this.shot = shot; this.f = frame; this.t = frame / fps; this.u = this.t - shot.start; this.dur = shot.end - shot.start; this.set = sets[shot.set].handles;
    this.camera = null; this.actors = {}; this.texts = [];
  }
  const C = Ctx.prototype;
  C.at = function (e) { return when(e) - this.shot.start; };
  C.k = function (t0, t1) { return clamp((this.u - t0) / Math.max(1e-6, t1 - t0), 0, 1); };
  C.ease = ease; C.mix = mixv;
  C.cam = function (pos, look, fov) { this.camera = { pos, look, fov: fov || 32 }; };
  C.push = function (p0, p1, l0, l1, fov) { const k = ease(this.u / this.dur) * 0.5 + 0.5 * this.u / this.dur; this.cam(mixv(p0, p1, k), mixv(l0, l1 || l0, k), fov); };
  C.key = function (keys) { let v = keys[0][1]; for (const [t, x] of keys) if (this.u >= t) v = x; return v; };
  C.pose = function (keys, blend) {
    blend = blend || 0.22; let i = 0; for (let j = 0; j < keys.length; j++) if (this.u >= keys[j][0]) i = j;
    const get = (kk) => Puppet.pose(kk[1], kk[2] ? (this.u - kk[0]) * kk[2] : 0), cur = keys[i];
    const p = i > 0 ? Puppet.mix(get(keys[i - 1]), get(cur), ease((this.u - cur[0]) / blend)) : Object.assign({}, get(cur));
    p._n = cur[1]; return p;
  };
  /* About when a word of a line is spoken, in shot seconds: its place among the line's letters (good to a few tenths of a second). */
  C.word = function (id, w, back) { const l = TM.lines.find(x => x.id === id); if (!l) throw new Error('no line called ' + id); const i = l.text.toLowerCase().indexOf(String(w).toLowerCase()); if (i < 0) throw new Error('line ' + id + ' never says "' + w + '"'); return l.t + l.d * i / l.text.length - this.shot.start - (back || 0); };
  C.tint = function (css) { this.grade = css; };               // a wash of colour over the whole picture (dusk, smog), multiplied in
  C.voice = function () { return env(this.f); };
  C.says = function (id) { const l = TM.lines.find(x => x.id === id); return l && this.t >= l.t && this.t <= l.t + l.d ? env(this.f) : 0; };
  C.actor = function (id, st) {
    if (!cards[id]) throw new Error('no character called ' + id);
    st = Object.assign({ x: 0, y: 0, z: 0, dir: 1, pose: 'stand', face: 'neutral' }, st);
    if (st.blink === undefined) { const per = 2.6 + 1.7 * hash(id), ph = (this.t + 5 * hash(id + 'b')) % per; st.blink = ph < 0.11; }
    if (st.talk > 0.12 && typeof st.pose === 'string' && st.nod !== false) { const p = Object.assign({}, Puppet.pose(st.pose, st.phase)); p.head = p.head - 3 * st.talk; p._n = st.pose; st.pose = p; }
    this.actors[id] = st; return st;
  };
  C.walk = function (id, o) {
    const from = o.from, to = o.to, len = Math.hypot(to[0] - from[0], to[1] - from[1]), kind = o.run ? 'run' : 'walk', spec = F.cast[id];
    const t0 = o.t0 || 0, t1 = o.t1 === undefined ? t0 + len / (o.run ? 3.4 : 1.15) : o.t1, k = clamp((this.u - t0) / (t1 - t0), 0, 1);
    const cyc = Puppet.STRIDE[kind] * Puppet.unit(spec), halves = Math.max(1, Math.round(len / (cyc / 2))), phase = k * halves / 2;      // whole half-turns, so it stops with feet together
    const st = Object.assign({}, o, { x: from[0] + (to[0] - from[0]) * k, z: from[1] + (to[1] - from[1]) * k });
    if (o.dir === undefined) st.dir = Math.abs(to[0] - from[0]) < 0.05 ? 0 : (to[0] > from[0] ? 1 : -1);
    if (k > 0 && k < 1) { st.pose = Object.assign({}, Puppet.pose(kind, phase)); st.pose._n = kind; st.speed = len / (t1 - t0); st.stride = cyc; }
    else st.pose = (k >= 1 ? o.after : o.before) || o.pose || 'stand';
    delete st.from; delete st.to; delete st.t0; delete st.t1; delete st.run; delete st.before; delete st.after;
    return this.actor(id, st);
  };
  // words on the picture: a 1920 x 1080 layer over the stage
  C.text = function (str, o) { o = Object.assign({ x: 960, y: 540, size: 64 }, o); if (o.t0 !== undefined && this.u < o.t0) return; if (o.t1 !== undefined && this.u >= o.t1) return; o.str = str; o.age = o.t0 === undefined ? 9 : this.u - o.t0; this.texts.push(o); };
  C.title = function (title, hook, t0, t1) { this.text(title, { x: 960, y: 250, size: o_fit(title, 170, 1700), cls: 'title', t0: t0 || 0, t1 }); if (hook) this.text(hook, { x: 960, y: 250 + 150, size: o_fit(hook, 58, 1500), cls: 'hook', t0: (t0 || 0) + 0.5, t1 }); };
  C.stamp = function (str, t0, t1) { this.text(str, { x: 90, y: 110, size: 120, cls: 'stamp', align: 'left', t0: t0 || 0, t1 }); };
  C.note = function (str, t0, t1, o) { this.text(str, Object.assign({ x: 960, y: 960, size: o_fit(str, 58, 1640), cls: 'note', t0: t0 || 0, t1 }, o)); };
  C.tag = function (str, t0, t1, o) { this.text(str, Object.assign({ x: 1560, y: 170, size: 84, cls: 'tag', rot: -8, t0: t0 || 0, t1 }, o)); };
  function o_fit(str, size, width) { return Math.min(size, Math.floor(width / (0.6 * Math.max(4, str.length)))); }

  // ---- one frame ----
  function evalFrame(frame) {
    frame = clamp(Math.round(frame), 0, total - 1); const t = frame / fps; let sh = shots[0]; for (const x of shots) if (t >= x.start - 1e-6) sh = x;
    const S = sets[sh.set]; for (const r of S.rest) { r.o.position.copy(r.p); r.o.rotation.copy(r.r); r.o.scale.copy(r.s); r.o.visible = r.v; }
    const s = new Ctx(sh, frame); sh.draw(s); if (!s.camera) throw new Error('shot ' + sh.id + ' sets no camera'); return s;
  }
  function place(s) {
    for (const n in sets) sets[n].group.visible = n === s.shot.set; Stage.useSet(sets[s.shot.set].group);
    const cam = Stage.camera; cam.position.set(...s.camera.pos); cam.fov = s.camera.fov; cam.updateProjectionMatrix(); cam.lookAt(...s.camera.look); cam.updateMatrixWorld();
    const waits = []; for (const id in cards) { if (s.actors[id]) waits.push(cards[id].show(s.actors[id])); else cards[id].hide(); }
    return Promise.all(waits);
  }
  function words(s) {
    let h = '';
    for (const o of s.texts) {
      const pop = o.age < 0.3 ? 0.55 + 0.45 * (1 - Math.pow(1 - o.age / 0.3, 3)) * (1 + 0.25 * Math.sin(Math.PI * o.age / 0.3)) : 1, al = o.align || 'center';
      const tx = al === 'center' ? '-50%' : al === 'right' ? '-100%' : '0';
      h += '<div class="w ' + (o.cls || 'plain') + '" style="left:' + o.x + 'px;top:' + o.y + 'px;font-size:' + o.size + 'px;' + (o.color ? 'color:' + o.color + ';' : '') + 'transform-origin:' + (al === 'center' ? '50%' : al === 'right' ? '100%' : '0') + ' 50%;transform:translate(' + tx + ',-50%) rotate(' + (o.rot || 0) + 'deg) scale(' + pop.toFixed(3) + ');opacity:' + clamp(o.age / 0.1, 0, 1).toFixed(2) + '"><span>' + String(o.str).replace(/&/g, '&amp;').replace(/</g, '&lt;') + '</span></div>';
    }
    overlay.innerHTML = (s.grade ? '<div class="grade" style="background:' + s.grade + '"></div>' : '') + h;
  }
  let last = -1;
  async function renderAt(frame) { const s = evalFrame(frame); await place(s); words(s); Stage.render(); last = s.f; return s.shot.id; }

  // ---- checks: the rules a frame cannot show by itself (run by make.py check) ----
  function project(x, y, z) { const v = new THREE.Vector3(x, y, z).project(Stage.camera); return [v.x, v.y, v.z]; }
  function check() {
    const out = [], say = (t, sh, m) => out.push(t.toFixed(1).padStart(6) + ' s  ' + sh.padEnd(14) + ' ' + m), once = {};
    let prev = null, sig0 = null, tEvent = 0, quiet = true;
    for (let fr = 0; fr < total; fr += 3) {
      const s = evalFrame(fr), t = fr / fps, id = s.shot.id, cam = Stage.camera; cam.position.set(...s.camera.pos); cam.fov = s.camera.fov; cam.updateProjectionMatrix(); cam.lookAt(...s.camera.look); cam.updateMatrixWorld();
      const flag = (k, m) => { if (!once[id + k]) { once[id + k] = 1; say(t, id, m); } };
      const sx = {}; let zmax = -1e9;
      for (const a in s.actors) {
        const st = s.actors[a], c = cards[a], u = c.unit, d = Puppet.svg(c.spec, st, 64), rx = Math.cos(Math.atan2(cam.position.x - st.x, cam.position.z - st.z)), rz = -Math.sin(Math.atan2(cam.position.x - st.x, cam.position.z - st.z));
        if (d.out.length) flag('o' + a, a + ' reaches past the card edge (' + d.out.join(', ') + '): a hand, prop or hat is cut off');
        const hw = 50 * u, y0 = st.y + (d.headTop - 100) * u, y1 = st.y + d.headTop * u; let inside = 0;
        for (const [dx, y] of [[-hw, y0], [hw, y0], [-hw, y1], [hw, y1]]) { const p = project(st.x + dx * rx, y, st.z + dx * rz); if (Math.abs(p[0]) <= 1 && Math.abs(p[1]) <= 1 && p[2] < 1) inside++; }
        const nm = st.pose._n || st.pose; if (inside > 0 && inside < 4 && !st.offstage && nm !== 'walk' && nm !== 'run' && !st.ride) flag('h' + a, a + "'s head is cut by the frame");
        const mid = project(st.x, st.y + 100 * u, st.z); if (inside === 4) sx[a] = mid[0]; zmax = Math.max(zmax, st.z);
        if (prev && prev.shot === s.shot && prev.actors[a] && !st.ride) {
          const q = prev.actors[a], v = Math.hypot(st.x - q.x, st.z - q.z) / (3 / fps), n = st.pose._n || st.pose;
          const n0 = q.pose._n || q.pose; if (v > 0.25 && n !== 'walk' && n !== 'run' && n0 !== 'walk' && n0 !== 'run' && !q.ride) flag('s' + a, a + ' slides ' + v.toFixed(1) + ' m/s without walking (use s.walk, or ride: true on a vehicle)');
        }
        if (st.y !== 0 && !st.ride && !st.air && st.floor === undefined) flag('y' + a, a + ' stands at height ' + st.y + ' (feet off the ground? give ride: true or floor)');
      }
      if (cam.position.z <= zmax + 0.3) flag('z', 'the camera is not in front of the action (camera z ' + cam.position.z.toFixed(1) + ', a puppet at z ' + zmax.toFixed(1) + ')');
      if (prev && prev.shot !== s.shot && prev.shot.set === s.shot.set) {
        const ids = Object.keys(sx).filter(a => a in prev.sx);
        for (let i = 0; i < ids.length; i++) for (let j = i + 1; j < ids.length; j++) { const a = ids[i], b = ids[j]; if ((sx[a] - sx[b]) * (prev.sx[a] - prev.sx[b]) < 0) say(t, id, a + ' and ' + b + ' swap sides across the cut from ' + prev.shot.id); }
      }
      const sig = id + '|' + Object.keys(s.actors).map(a => { const st = s.actors[a]; return a + (st.pose._n || st.pose) + st.face + st.dir + (st.prop || '') + (st.talk > 0.12 ? 'T' : ''); }).join(',') + '|' + s.texts.map(o => o.str).join(',') + '|' + (s.beat || '');
      if (sig !== sig0) { if (t - tEvent > 2.05) say(tEvent, prev ? prev.shot.id : id, 'nothing new on screen for ' + (t - tEvent).toFixed(1) + ' s (a new pose, face, word, prop or cut is due every 1.5 to 2 s)'); sig0 = sig; tEvent = t; }
      prev = { shot: s.shot, actors: s.actors, sx };
    }
    for (const sh of shots) if (sh.end - sh.start < 0.7) out.push(sh.start.toFixed(1).padStart(6) + ' s  ' + sh.id.padEnd(14) + ' lasts only ' + (sh.end - sh.start).toFixed(2) + ' s');
    return out;
  }

  // ---- sheets (the cast, the lead's poses) and one still per set ----
  function sheet(kind) {
    document.body.className = 'sheet'; const el = document.getElementById('sheet'), fig = (spec, st, cap, px) => '<figure style="width:' + px + 'px"><div class="card" style="width:' + px + 'px;height:' + px + 'px">' + Puppet.svg(spec, st, px).svg.replace(/viewBox="[^"]*"/, 'viewBox="-135 -262 270 280"') + '</div><figcaption>' + cap + '</figcaption></figure>';
    if (kind === 'cast') {
      const ids = Object.keys(F.cast), px = Math.min(440, Math.floor(1840 / Math.min(ids.length, 6)));
      el.innerHTML = '<h1>The cast</h1><div class="row">' + ids.map(id => { const c = F.cast[id]; return fig(c, { dir: 0, pose: 'stand' }, '<b>' + (c.name || id) + '</b><br>' + (c.role || '') + '<br><i>' + [c.head || 'round', c.hat ? c.hat.type : (c.hair || {}).style || 'bald', (c.outfit || {}).type || 'shirt', c.prop || 'no prop'].join(' · ') + '</i>', px); }).join('') + '</div>';
    } else {
      const who = Q.get('who') || F.lead || Object.keys(F.cast)[0], c = F.cast[who], px = 290;
      const row = (title, items) => '<h2>' + title + '</h2><div class="row">' + items.map(([cap, st]) => fig(c, st, cap, px)).join('') + '</div>';
      el.innerHTML = '<h1>' + (c.name || who) + ': poses and faces</h1>' +
        row('Poses', [['stand', {}], ['walk', { pose: 'walk', phase: 0.25 }], ['run', { pose: 'run', phase: 0.25 }], ['point', { pose: 'point' }], ['shrug', { pose: 'shrug' }], ['surprised', { pose: 'surprised', face: 'surprised' }]]) +
        row('Faces', [['neutral', { dir: 0 }], ['happy', { dir: 0, face: 'happy' }], ['angry', { dir: 0, face: 'angry' }], ['scared', { dir: 0, face: 'scared' }], ['blink', { dir: 0, blink: true }], ['talking', { dir: 0, talk: 0.9 }]]) +
        row('More', [['walk, the other step, facing left', { pose: 'walk', phase: 0.75, dir: -1 }], ['wave', { pose: 'wave', phase: 0.2, face: 'happy' }], ['think', { pose: 'think' }], ['cheer', { pose: 'cheer', face: 'happy' }], ['sit', { pose: 'sit' }], ['work', { pose: 'work', phase: 0.2 }]]);
    }
  }
  async function setStill(name) {
    const S = sets[name], who = Q.get('who') || F.lead || Object.keys(F.cast)[0], v = S.def.view || { pos: [0, 2.2, 14], look: [0, 1.4, 0] }, mark = S.def.mark || [0, 0];
    const sh = { id: 'set:' + name, set: name, start: 0, end: 1 }, s = new Ctx(sh, 0); for (const r of S.rest) { r.o.position.copy(r.p); r.o.rotation.copy(r.r); r.o.scale.copy(r.s); r.o.visible = r.v; }
    s.cam(v.pos, v.look, v.fov); s.actor(who, { x: mark[0], z: mark[1], dir: 0, blink: false }); s.text('Set: ' + name + '   (' + (F.cast[who].name || who) + ' for scale)', { x: 960, y: 1010, size: 44, cls: 'note' });
    await place(s); words(s); Stage.render();
  }

  // ---- start ----
  function start() {
    if (!F) return fail('film.js did not call PuppetStage.film(...)');
    TM = window.TIMING; if (!TM) return fail('No timing.js yet: run  python3 make.py voice  in this folder.');
    fps = TM.fps || 30; total = Math.max(1, Math.round(TM.seconds * fps)); overlay = document.getElementById('words'); document.title = TM.title || document.title;
    const kind = Q.get('sheet'); if (kind) { sheet(kind); ready = true; return; }
    Stage.init(document.getElementById('c'));
    for (const n in F.sets) { const g = new THREE.Group(); Stage.scene.add(g); const K = new Stage.Kit(g), handles = F.sets[n].build(K) || {}, rest = []; g.traverse(o => rest.push({ o, p: o.position.clone(), r: o.rotation.clone(), s: o.scale.clone(), v: o.visible })); g.visible = false; sets[n] = { group: g, handles, rest, def: F.sets[n] }; }
    for (const id in F.cast) cards[id] = new Stage.Card(F.cast[id]);
    shots = F.shots.map(sh => Object.assign({}, sh, { start: when(sh.at) })).sort((a, b) => a.start - b.start);
    shots.forEach((sh, i) => { sh.end = i + 1 < shots.length ? shots[i + 1].start : TM.seconds; if (!sets[sh.set]) throw new Error('shot ' + sh.id + ' names a set that does not exist: ' + sh.set); });
    if (shots[0].start > 0) shots[0].start = 0;
    info.frames = total; info.fps = fps; info.seconds = TM.seconds; info.shots = shots.map(s => ({ id: s.id, set: s.set, start: s.start, end: s.end })); info.sets = Object.keys(sets); info.cast = Object.keys(cards); info.lines = TM.lines;
    if (Q.get('set')) { document.body.className = 'render'; return setStill(Q.get('set')).then(() => { ready = true; }); }
    if (Q.get('render')) { document.body.className = 'render'; mode = 'render'; ready = true; return; }
    live();
  }
  function fail(msg) { document.body.className = 'sheet'; document.getElementById('sheet').innerHTML = '<h1>Not ready</h1><p>' + msg + '</p>'; console.error(msg); }

  // ---- playing live, with the sound ----
  function live() {
    const $ = (id) => document.getElementById(id), stage = $('stage'), bar = $('bar'), seek = $('seek'), clock = $('clock'), big = $('big');
    const fit = () => { const k = Math.min(innerWidth / Stage.W, innerHeight / Stage.H); stage.style.transform = 'translate(-50%,-50%) scale(' + k + ')'; }; addEventListener('resize', fit); fit();
    const audio = TM.sound ? new Audio(TM.sound + '?v=' + (TM.made || 0)) : null; let playing = false, t0 = 0, at = 0, busy = false;
    const now = () => playing ? (audio && !audio.error ? audio.currentTime : (performance.now() - t0) / 1000) : at;
    const mm = (t) => Math.floor(t / 60) + ':' + String(Math.floor(t % 60)).padStart(2, '0');
    let fresh = false;                                                                  // until Play or the slider is touched, the page rests on its poster moment
    const draw = async () => { if (busy || !fresh) return; const fr = clamp(Math.floor(now() * fps), 0, total - 1); if (fr === last) return; busy = true; try { await renderAt(fr); } finally { busy = false; } seek.value = fr; clock.textContent = mm(fr / fps) + ' / ' + mm(TM.seconds); };
    const play = () => { fresh = true; if (at >= TM.seconds - 0.05) at = 0; playing = true; big.style.display = 'none'; if (audio && !audio.error) { audio.currentTime = at; audio.play().catch(() => { }); } t0 = performance.now() - at * 1000; $('pp').textContent = '❚❚'; };
    const pause = () => { at = now(); playing = false; if (audio) audio.pause(); $('pp').textContent = '▶'; };
    const loop = () => { if (playing && now() >= TM.seconds - 1 / fps) { pause(); at = TM.seconds; big.style.display = ''; } draw(); requestAnimationFrame(loop); };
    seek.max = total - 1; seek.oninput = () => { fresh = true; at = seek.value / fps; if (playing) { if (audio && !audio.error) audio.currentTime = at; t0 = performance.now() - at * 1000; } };
    $('pp').onclick = () => playing ? pause() : play(); big.onclick = play; $('c').onclick = () => playing ? pause() : play();
    addEventListener('keydown', e => { if (e.key === ' ') { e.preventDefault(); playing ? pause() : play(); } });
    const probe = document.createElement('video'); probe.preload = 'metadata'; probe.onloadedmetadata = () => { $('dl').style.display = ''; $('dl').download = (TM.name || 'film') + '.mp4'; }; probe.src = 'film.mp4';       // the MP4 is offered once it has been rendered
    bar.style.display = ''; clock.textContent = '0:00 / ' + mm(TM.seconds);
    renderAt(Math.round((Q.get('t') ? +Q.get('t') : Math.min(TM.poster || 1.5, TM.seconds - 0.1)) * fps)).then(() => { ready = true; loop(); });
  }

  const info = {};
  addEventListener('DOMContentLoaded', () => { try { const p = start(); if (p && p.catch) p.catch(e => fail(String(e))); } catch (e) { fail(String(e && e.message || e)); throw e; } });
  return { film, renderAt, check, info, when, get ready() { return ready; } };
})();
window.renderAt = (f) => PuppetStage.renderAt(f);
