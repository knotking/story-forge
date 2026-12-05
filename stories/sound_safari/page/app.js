"use strict";
/* Sound Safari: the games, the recorded voices, the microphone, the rewards and the progress.
   The child's recordings stay in this page's memory only: nothing is uploaded and nothing listens to or scores the speech.
   A grown-up judges every try. Progress is kept in this browser's localStorage under KEY. */
(function () {
const $ = id => document.getElementById(id), D = window.SAFARI, AUD = window.SAFARI_AUDIO || null, W = window.WORLD, T = window.THREE;
if (!D || !W || !T) { $("fail").style.display = "grid"; if (!T) $("fail").textContent = "Sound Safari could not load its 3D library (three.js). Check the internet connection and open the page again."; return; }
const RM = window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches;
const SND = {}; D.sounds.forEach(s => SND[s.id] = s);
const WORDS = D.words.map(a => ({ w: a[0], s: a[1], p: a[2], n: a[3], e: a[4], a: a[5], b: a[6] })), BYW = {}; WORDS.forEach(o => BYW[o.w] = o);
const POSN = { I: "Start", M: "Middle", F: "End" }, POSI = { I: "●○○", M: "○●○", F: "○○●" }, RES = { got: "⭐", nearly: "👍", later: "⏭" };
const esc = s => String(s).replace(/[&<>"]/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
const wait = ms => new Promise(r => setTimeout(r, ms)), shuffle = a => { a = a.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
function marked(text, spans) { let out = "", i = 0; for (const [a, b] of spans) { out += esc(text.slice(i, a)) + "<mark>" + esc(text.slice(a, b)) + "</mark>"; i = b; } return out + esc(text.slice(i)); }
const markWord = o => marked(o.w, [[o.a, o.b]]);

/* ------------------------------------------------------------------ progress (this browser only) */
const KEY = "sound-safari-v1";
function fresh() { return { w: {}, sent: {}, met: {}, stars: 0, listen: { find: [0, 0], pairs: [0, 0] }, set: { round: 10, today: [], pos: [], mic: true, sfx: true }, last: null }; }
let S = fresh();
try { const j = JSON.parse(localStorage.getItem(KEY) || "null"); if (j && j.w) { S = Object.assign(fresh(), j); S.set = Object.assign(fresh().set, j.set || {}); S.listen = Object.assign(fresh().listen, j.listen || {}); } } catch (e) {}
function save() { try { localStorage.setItem(KEY, JSON.stringify(S)); } catch (e) {} }
const wordsOf = (sid, pos) => WORDS.filter(o => o.s === sid && (!pos || o.p === pos));
const gotOf = (sid, pos) => wordsOf(sid, pos).filter(o => S.w[o.w] && S.w[o.w].r === "got").length;
const positions = sid => ["I", "M", "F"].filter(p => wordsOf(sid, p).length);
const todayPos = sid => { const all = positions(sid), pick = all.filter(p => S.set.pos.includes(p)); return pick.length ? pick : all; };
const isToday = sid => !S.set.today.length || S.set.today.includes(sid);

/* ------------------------------------------------------------------ pictures: is this emoji drawn on this device? */
const EMO = {}, probe = document.createElement("canvas"); probe.width = probe.height = 24; const pctx = probe.getContext("2d", { willReadFrequently: true });
function inkOf(ch) { pctx.clearRect(0, 0, 24, 24); pctx.font = '18px "Apple Color Emoji","Segoe UI Emoji","Noto Color Emoji",sans-serif'; pctx.textBaseline = "middle"; pctx.textAlign = "center"; pctx.fillStyle = "#000"; pctx.fillText(ch, 12, 13); const d = pctx.getImageData(0, 0, 24, 24).data; let s = "", n = 0, col = 0; for (let i = 0; i < d.length; i += 4) { s += d[i + 3] > 40 ? "1" : "0"; if (d[i + 3] > 40) { n++; if (Math.abs(d[i] - d[i + 1]) + Math.abs(d[i + 1] - d[i + 2]) > 30) col++; } } return { s, n, col }; }
const TOFU = inkOf("\u{10FFFE}");
function hasEmoji(e) { if (!e) return false; if (e in EMO) return EMO[e]; const k = inkOf(e); return EMO[e] = k.n > 12 && (k.col > 3 || k.s !== TOFU.s); }

/* ------------------------------------------------------------------ recorded voices (sound sprites) and small sound effects */
const A = { ctx: null, sprites: new Map(), cur: null, curEl: null, timer: 0, token: 0, done: null, last: null, played: 0 };
function actx() { if (!A.ctx) { const C = window.AudioContext || window.webkitAudioContext; if (C) { try { A.ctx = new C({ sampleRate: (AUD && AUD.rate) || 22050 }); } catch (e) { try { A.ctx = new C(); } catch (e2) {} } } } if (A.ctx && A.ctx.state === "suspended") A.ctx.resume().catch(() => {}); return A.ctx; }
function sprite(name) {
  if (A.sprites.has(name)) { const p = A.sprites.get(name); A.sprites.delete(name); A.sprites.set(name, p); return p; }
  const p = (async () => {
    const c = actx();
    if (c && location.protocol !== "file:") try { const r = await fetch(name + ".mp3"); if (!r.ok) throw 0; const ab = await r.arrayBuffer(); return { buf: await new Promise((res, rej) => c.decodeAudioData(ab, res, rej)) }; } catch (e) {}
    return await new Promise(res => { const el = new Audio(); el.preload = "auto"; el.addEventListener("loadedmetadata", () => res({ el }), { once: true }); el.addEventListener("error", () => res(null), { once: true }); el.src = name + ".mp3"; setTimeout(() => res(el.readyState ? { el } : null), 8000); });
  })();
  A.sprites.set(name, p); if (A.sprites.size > 5) A.sprites.delete(A.sprites.keys().next().value);       // decoded sound is big: keep only the last few islands
  return p;
}
function hush() { A.token++; if (A.cur) { try { A.cur.onended = null; A.cur.stop(); } catch (e) {} A.cur = null; } if (A.curEl) { A.curEl.pause(); A.curEl = null; } clearTimeout(A.timer); if (A.done) { const d = A.done; A.done = null; d(); } if (window.speechSynthesis) speechSynthesis.cancel(); if (mineEl) mineEl.pause(); talk(false); }
async function playClip(name, clip, text) {
  hush(); const tok = A.token, sp = AUD && clip ? await sprite(name) : null; if (tok !== A.token) return false;
  A.last = { name, clip, text, how: sp ? (sp.buf ? "webaudio" : "element") : "none", at: Date.now() }; A.played++;
  return new Promise(res => {
    A.done = () => res(false); const end = () => { if (tok === A.token) { A.done = null; res(true); } };
    if (!sp) {                                                          // no recording: the browser's own voice if it has one, else just the caption
      if (window.speechSynthesis && window.SpeechSynthesisUtterance && text) { const u = new SpeechSynthesisUtterance(text); u.rate = .85; u.lang = "en-US"; u.onend = u.onerror = end; speechSynthesis.speak(u); A.timer = setTimeout(end, 1500 + text.length * 90); }
      else A.timer = setTimeout(end, 900 + (text || "").length * 60);
    } else if (sp.buf) { const src = A.ctx.createBufferSource(); src.buffer = sp.buf; src.connect(A.ctx.destination); src.onended = end; src.start(0, Math.max(0, clip[0] - .03), clip[1] + .08); A.cur = src; }
    else { const el = sp.el; try { el.currentTime = Math.max(0, clip[0] - .03); } catch (e) {} el.play().catch(() => {}); A.curEl = el; A.timer = setTimeout(() => { el.pause(); end(); }, (clip[1] + .1) * 1000); }
  });
}
function tone(f, t0, dur, type, vol, f2) { const c = actx(); if (!c || !S.set.sfx) return; const o = c.createOscillator(), g = c.createGain(), t = c.currentTime + t0; o.type = type || "sine"; o.frequency.setValueAtTime(f, t); if (f2) o.frequency.exponentialRampToValueAtTime(f2, t + dur); g.gain.setValueAtTime(.0001, t); g.gain.linearRampToValueAtTime(vol || .1, t + .012); g.gain.exponentialRampToValueAtTime(.0008, t + dur); o.connect(g); g.connect(c.destination); o.start(t); o.stop(t + dur + .03); }
const sfx = { tap() { tone(620, 0, .06, "sine", .05); }, pop() { tone(540, 0, .13, "triangle", .16, 170); }, ding() { tone(880, 0, .25, "sine", .09); tone(1320, .1, .35, "sine", .08); }, star() { [660, 880, 1100, 1320].forEach((f, i) => tone(f, i * .07, .22, "triangle", .09)); },
              soft() { tone(340, 0, .28, "sine", .07, 260); }, sail() { tone(300, 0, .7, "sine", .04, 520); }, fanfare() { [523, 659, 784, 1047, 784, 1047].forEach((f, i) => tone(f, i * .14, .32, "triangle", .1)); } };

function setCap(who, html) { $("capWho").textContent = who || ""; $("capText").innerHTML = html; $("cap").hidden = !html; }
function talk(on) { const I = cur && isl[cur]; if (I) I.who.talking = !!on; }
function wordClip(o, kind) { if (!AUD) return [null, null]; if (kind === "c") return ["c_" + o.s, (AUD.cast_words[o.s] || {})[o.w]]; const c = (AUD.words[o.s] || {})[o.w]; return ["w_" + o.s, c && (kind === "slow" ? c.slice(2, 4) : c.slice(0, 2))]; }
async function sayWord(w, kind, quiet) {
  const o = BYW[w], who = SND[o.s].who; if (!quiet) setCap(kind === "c" ? who.name + " says" : kind === "slow" ? "Slowly" : "The word", markWord(o));
  const [n, c] = wordClip(o, kind); const p = playClip(n, c, w); if (kind === "c") talk(true); const r = await p; if (kind === "c") talk(false); return r;
}
function lineOf(sid, key) { const who = SND[sid].who; if (key === "intro") return [who.intro, []]; if (key === "catch") return [who.catch, who.catch_hi]; if (key[0] === "s" && key.length === 2) { const x = who.sentences[+key[1]]; return [x.t, x.h]; } if (key === "p0" || key === "p1") return [who.praise[+key[1]], []]; return [D.shared[key], []]; }
async function sayLine(sid, key) { const [t, h] = lineOf(sid, key); setCap(SND[sid].who.name, marked(t, h)); const p = playClip("c_" + sid, AUD && (AUD.lines[sid] || {})[key], t); talk(true); const r = await p; talk(false); return r; }
async function sayGuide(key, html) { setCap("Guide", html || esc(D.guide[key])); return playClip("guide", AUD && AUD.guide[key], D.guide[key]); }

/* ------------------------------------------------------------------ the 3D world */
let renderer, scene, camera; const isl = {}, clouds = []; let boat, V = "start", cur = null, R = null;
try { renderer = new T.WebGLRenderer({ canvas: $("gl"), antialias: true }); } catch (e) { $("fail").style.display = "grid"; return; }
renderer.setPixelRatio(Math.min(2, window.devicePixelRatio || 1));
scene = new T.Scene(); scene.background = new T.Color(0xaee4ff); scene.fog = new T.Fog(0xaee4ff, 150, 520); camera = new T.PerspectiveCamera(45, 1, .5, 1500);
scene.add(new T.HemisphereLight(0xffffff, 0x6fa8cf, .72)); const sunL = new T.DirectionalLight(0xfff4d6, .5); sunL.position.set(40, 80, 60); scene.add(sunL);
const sea = new T.Mesh(new T.PlaneGeometry(3000, 3000), new T.MeshLambertMaterial({ color: 0x2aa3dc })); sea.rotation.x = -Math.PI / 2; sea.position.y = -.55; scene.add(sea);
D.sounds.forEach(s => { const I = W.buildIsland(s); I.sound = s; isl[s.id] = I; scene.add(I.group); });
boat = W.buildBoat(); scene.add(boat);
for (let i = 0; i < 9; i++) { const c = W.buildCloud(); c.scale.setScalar(4 + (i % 3) * 2); c.userData.v = .6 + (i % 4) * .3; clouds.push(c); scene.add(c); }

const cam = { p: new T.Vector3(0, 60, 80), l: new T.Vector3(), fp: new T.Vector3(), fl: new T.Vector3(), tp: new T.Vector3(), tl: new T.Vector3(), t0: 0, dur: 0 };
function goCam(to, dur) { cam.fp.copy(cam.p); cam.fl.copy(cam.l); cam.tp.copy(to.p); cam.tl.copy(to.l); cam.t0 = performance.now(); cam.dur = RM ? 0 : (dur || 1200); if (!cam.dur) { cam.p.copy(to.p); cam.l.copy(to.l); } }
const tanv = () => Math.tan(camera.fov * Math.PI / 360);
let grid = { cols: 7, rows: 4, hw: 60, hd: 40 };
function layout() {
  const w = innerWidth, h = innerHeight, asp = w / h; renderer.setSize(w, h, false); camera.aspect = asp; camera.updateProjectionMatrix();
  const n = D.sounds.length, cols = asp > 1.25 ? 7 : asp > .95 ? 6 : asp > .68 ? 5 : 4, rows = Math.ceil(n / cols), SX = asp < .68 ? 17 : 19, SZ = asp < .68 ? 24 : asp < 1 ? 24 : 22;
  D.sounds.forEach((s, i) => { const c = i % cols, r = Math.floor(i / cols); isl[s.id].group.position.set((c - (cols - 1) / 2) * SX + ((i * 7) % 3 - 1) * .8, 0, (r - (rows - 1) / 2) * SZ + ((i * 5) % 3 - 1) * .8); });
  grid = { cols, rows, hw: (cols - 1) * SX / 2 + 9, hd: (rows - 1) * SZ / 2 + 9 };
  clouds.forEach((c, i) => c.position.set(-grid.hw * 2 + (i * 53) % (grid.hw * 4), 26 + (i % 3) * 7, -grid.hd - 60 - (i % 4) * 30));
  if (!cur) boat.position.set(0, 0, grid.hd + 4);
}
const probeCam = new T.PerspectiveCamera(45, 1, .5, 1500);
function mapCam() {                                   // back far enough that every island and its label is on screen, clear of the bars at the top and bottom
  const asp = camera.aspect, a = (asp < 1 ? 68 : 56) * Math.PI / 180, top = 1 - 2 * 160 / innerHeight, bot = -1 + 2 * 96 / innerHeight, side = 1 - 2 * 46 / innerWidth, l = new T.Vector3();
  probeCam.fov = camera.fov; probeCam.aspect = asp; probeCam.updateProjectionMatrix(); let d = Math.max(grid.hd, grid.hw) * 2.2;
  const corners = [[-1, -1], [1, -1], [-1, 1], [1, 1]].map(([sx, sz]) => new T.Vector3(sx * grid.hw, sz < 0 ? 4 : 0, sz < 0 ? -grid.hd : grid.hd + 4));
  for (let pass = 0; pass < 160; pass++) {
    probeCam.position.set(0, d * Math.sin(a), l.z + d * Math.cos(a)); probeCam.lookAt(l); probeCam.updateMatrixWorld(true);
    let x = 0, y0 = 9, y1 = -9; for (const c of corners) { v3.copy(c).project(probeCam); x = Math.max(x, Math.abs(v3.x)); y0 = Math.min(y0, v3.y); y1 = Math.max(y1, v3.y); }
    const fits = x <= side && y1 - y0 <= top - bot; if (fits && Math.abs((y0 + y1) / 2 - (top + bot) / 2) < .02) break;
    if (!fits) d *= 1.04; l.z = Math.max(-grid.hd, Math.min(grid.hd, l.z + Math.max(-.3, Math.min(.3, (top + bot) / 2 - (y0 + y1) / 2)) * d * tanv() * .8));
  }
  scene.fog.near = d * 1.2; scene.fog.far = d * 3.4; return { p: new T.Vector3(0, d * Math.sin(a), l.z + d * Math.cos(a)), l };
}
/* a camera in front of an island that shows a box hw wide and from y 0 to top, leaving `low` of the screen height free at the bottom for buttons */
function isleCam(sid, hw, top, m) {                  // m: parts of the screen kept free for bars and panels, as fractions: low, high, right
  m = m || {}; const low = m.low || 0, high = m.high || 0, right = m.right || 0, o = isl[sid].group.position, asp = camera.aspect;
  const H = Math.max((top + 1.4) / (2 * (1 - low - high)), hw / (asp * (1 - right))) * 1.05, d = H / tanv(), cy = top / 2 + (high - low) * H, cx = o.x + right * H * asp; scene.fog.near = 150; scene.fog.far = 520;
  return { p: new T.Vector3(cx, cy + d * .2 + 1, o.z + d), l: new T.Vector3(cx, cy, o.z) };
}
const portrait = () => camera.aspect < .8, wide = () => innerWidth / innerHeight >= 1.2, panelW = () => (Math.min(innerWidth * .48, 560) + 24) / innerWidth;
function viewCam(v) {
  v = v || V; const h = innerHeight, hi = 158 / h;
  if (v === "start" || v === "map" || !cur) return mapCam();
  if (v === "reward") return isleCam(cur, 7, 6.2, {});
  if (v === "sent") return wide() ? isleCam(cur, 5.4, 6.4, { high: hi, right: panelW(), low: .02 }) : isleCam(cur, 5.2, 6.4, { high: hi, low: Math.min(.55, 350 / h) });
  if (R && R.balloons && R.balloons.length) return isleCam(cur, R.gridW, R.gridTop, { high: hi, low: (V === "round" || V === "word" ? 64 : 124) / h });
  return isleCam(cur, portrait() ? 5.4 : 8, 6.4, { high: hi, low: Math.min(.4, 200 / h) });
}

/* small moves: {o: object, pos, scale, dur, then} */
const tweens = [];
function tween(o, to, dur, then) { if (RM || !dur) { if (to.pos) o.position.copy(to.pos); if (to.scale !== undefined) o.scale.setScalar(to.scale); if (then) then(); return; } tweens.push({ o, fp: o.position.clone(), fs: o.scale.x, to, t0: performance.now(), dur, then }); }
const ease = k => k < .5 ? 2 * k * k : 1 - Math.pow(-2 * k + 2, 2) / 2;
const bits = [];                                                                 // stars and confetti
function burst(at, n, colors, spread) { if (RM) return; for (let i = 0; i < n; i++) { const m = W.P(scene, i % 2 ? "sph" : "box", colors[i % colors.length], .16, .16, .16, at.x, at.y, at.z); m.userData = { v: new T.Vector3((Math.random() - .5) * spread, Math.random() * spread * .9 + 2, (Math.random() - .5) * spread), t0: performance.now(), life: 1100 + Math.random() * 900 }; bits.push(m); } }

/* ------------------------------------------------------------------ buttons that sit on things in the 3D picture */
const hot = $("hot"), v3 = new T.Vector3();
function place(btn, world, size) { v3.copy(world).project(camera); const on = v3.z < 1 && v3.z > -1; btn.style.display = on ? "" : "none"; if (!on) return; btn.style.left = ((v3.x + 1) / 2 * innerWidth).toFixed(1) + "px"; btn.style.top = ((1 - v3.y) / 2 * innerHeight).toFixed(1) + "px"; if (size) { btn.style.width = btn.style.height = size + "px"; } }
function pxPerUnit(world) { const a = v3.copy(world).project(camera).x; const b = v3.copy(world).add(new T.Vector3(1, 0, 0)).project(camera).x; return Math.abs(b - a) / 2 * innerWidth; }
D.sounds.forEach(s => { const b = document.createElement("button"); b.className = "isle"; b.dataset.sid = s.id; b.addEventListener("click", () => { sfx.tap(); sailTo(s.id); }); hot.appendChild(b); isl[s.id].btn = b; });
const whoBtn = document.createElement("button"); whoBtn.className = "hs"; hot.appendChild(whoBtn); whoBtn.addEventListener("click", () => { if (V === "island") hello(); });
function refreshIsle(sid) {
  const I = isl[sid], s = I.sound, all = wordsOf(sid), got = all.filter(o => S.w[o.w] && S.w[o.w].r === "got").length, tried = all.filter(o => S.w[o.w]).length;
  I.btn.innerHTML = `<b><u class="lg">${esc(s.label)}</u><u class="sh">${esc(s.short)}</u>${hasEmoji(s.pic) ? ` <span>${s.pic}</span>` : ""}</b><i>⭐ ${got}/${all.length}</i>`; I.btn.setAttribute("aria-label", `${s.who.title}. Sound ${s.say}. ${got} of ${all.length} words collected.`);
  I.btn.classList.toggle("rest", !isToday(sid)); I.btn.classList.toggle("today", S.set.today.length > 0 && isToday(sid));
  const nf = got ? Math.max(1, Math.round(I.flowers.length * got / all.length)) : 0;
  I.flowers.forEach((f, i) => { const on = i < nf; if (on && !f.visible) { f.visible = true; tween(f, { scale: 1 }, 700); } else if (!on) { f.visible = false; f.scale.setScalar(.01); } });
  const nl = Math.round(I.lanterns.length * tried / all.length + (tried ? .49 : 0)); I.lanterns.forEach((l, i) => { l.material.emissive.setHex(i < nl ? 0xffc93c : 0); l.material.color.setHex(i < nl ? 0xffe9a0 : 0xb9b3a4); });
  I.rainbow.visible = got * 2 >= all.length;
}

/* ------------------------------------------------------------------ what is on screen */
function ui() {
  const inMap = V === "map" || V === "sail", s = cur && SND[cur];
  $("start").hidden = V !== "start"; $("top").hidden = V === "start"; $("stars").textContent = "⭐ " + S.stars;
  $("bBack").hidden = V === "map" || V === "sail"; $("bBack").innerHTML = V === "island" ? "◀<span> Map</span>" : V === "word" ? "◀<span> Balloons</span>" : "◀<span> Island</span>";
  $("bBack").setAttribute("aria-label", V === "island" ? "Back to the map" : V === "word" ? "Back to the balloons" : "Back to the island");
  $("where").textContent = inMap || !s ? "Sound Safari" : V === "island" ? s.who.title : `${s.who.name} · ${R ? { say: POSN[R.pos] + " words", find: "Find it", pairs: "Which one?", sent: "Sentences" }[R.mode] : ""}`;
  D.sounds.forEach(x => isl[x.id].btn.hidden = !inMap); D.sounds.forEach(x => isl[x.id].btn.disabled = V === "sail"); whoBtn.hidden = V !== "island";
  if (s) whoBtn.setAttribute("aria-label", "Say hello to " + s.who.title);
  if (R && R.balloons) R.balloons.forEach(b => b.hot.hidden = !(V === "round" || V === "find" || V === "pairs") || b.gone);
  $("wp").hidden = !(V === "word" || V === "sent"); document.body.classList.toggle("paneled", V === "word" || V === "sent"); $("dots").hidden = !(R && R.dots && (V === "round" || V === "find" || V === "pairs"));
  const dock = $("dock"); dock.hidden = !(V === "map" || V === "island" || V === "find" || V === "pairs"); dock.classList.toggle("up", V === "find" || V === "pairs");
  if (V === "map") dock.innerHTML = `<button class="go" id="bNext">Next island ▶</button>`;
  else if (V === "island") {
    const ps = todayPos(cur);
    dock.innerHTML = `<div class="row">` + ps.map(p => `<button class="gate" data-p="${p}" aria-label="${POSN[p]} words: the sound at the ${POSN[p].toLowerCase()} of the word. ${gotOf(cur, p)} of ${wordsOf(cur, p).length} collected."><span class="pi" aria-hidden="true">${POSI[p]}</span><b>${POSN[p]}</b><small>⭐ ${gotOf(cur, p)}/${wordsOf(cur, p).length}</small></button>`).join("") + `</div>
      <div class="row"><button class="game" data-g="find">🔎 Find it</button>${s.pairs.length ? `<button class="game" data-g="pairs">👂 Which one?</button>` : ""}<button class="game" data-g="sent">💬 Sentences</button></div>`;
  } else if (V === "find" || V === "pairs") dock.innerHTML = `<button id="bAgain">🔊 Hear it again</button>`;
  if (R && R.dots) $("dots").innerHTML = R.dots.map(d => `<span>${d}</span>`).join("");
}
$("dock").addEventListener("click", e => {
  const b = e.target.closest("button"); if (!b) return; sfx.tap();
  if (b.id === "bNext") { const ids = D.sounds.map(s => s.id).filter(isToday), i = ids.indexOf(S.last); sailTo(ids[(i + 1) % ids.length]); }
  else if (b.dataset.p) startSay(cur, b.dataset.p); else if (b.dataset.g === "find") startFind(cur); else if (b.dataset.g === "pairs") startPairs(cur); else if (b.dataset.g === "sent") startSent(cur, true);
  else if (b.id === "bAgain" && R && R.q) askAgain();
});

/* ------------------------------------------------------------------ map and islands */
let sailing = 0;
function goMap() { hush(); clearRound(); V = "map"; cur = null; ui(); goCam(mapCam(), 1400); setCap("Guide", esc(D.guide.map)); }
async function sailTo(sid) {
  if (V === "sail") return; hush(); clearRound(); const I = isl[sid], my = ++sailing; V = "sail"; ui(); sfx.sail();
  const to = I.group.position.clone().add(new T.Vector3(7.2, 0, 4.2)); boat.lookAt(to.x, boat.position.y, to.z); tween(boat, { pos: to }, 1300);
  setCap("Guide", "⛵ " + esc(I.sound.who.title)); cur = sid; S.last = sid; save(); V = "sail"; goCam(viewCam("island"), 1900); await wait(RM ? 50 : 1900); if (my !== sailing) return;
  V = "island"; ui(); refreshIsle(sid); W.act(I.who, "wave"); boat.rotation.set(0, Math.PI / 2, 0);
  if (!S.met[sid]) { S.met[sid] = 1; save(); if (await sayLine(sid, "intro") && V === "island" && cur === sid) hello(); } else hello();
}
function hello() { const I = isl[cur]; W.act(I.who, W.quirkOf(I.who)); sayLine(cur, "catch"); }
function backToIsland() { hush(); clearRound(); V = "island"; ui(); goCam(viewCam(), 900); refreshIsle(cur); setCap(SND[cur].who.name, "Pick a gate, or a game."); }

/* ------------------------------------------------------------------ balloons */
const BCOL = [0xff6b6b, 0xffd43b, 0x69db7c, 0x4dabf7, 0xda77f2, 0xffa94d, 0x38d9a9, 0xf783ac];
function cardTexture(o, pictureOnly) {
  const c = document.createElement("canvas"); c.width = c.height = 256; const g = c.getContext("2d"), pic = hasEmoji(o.e);
  g.fillStyle = "rgba(255,255,255,.96)"; g.strokeStyle = "#1f3440"; g.lineWidth = 6; const r = 34; g.beginPath(); g.moveTo(8 + r, 8); g.arcTo(248, 8, 248, 248, r); g.arcTo(248, 248, 8, 248, r); g.arcTo(8, 248, 8, 8, r); g.arcTo(8, 8, 248, 8, r); g.closePath(); g.fill(); g.stroke();
  g.textAlign = "center"; g.textBaseline = "middle";
  if (pic) { g.font = `${pictureOnly ? 150 : 112}px "Apple Color Emoji","Segoe UI Emoji","Noto Color Emoji",sans-serif`; g.fillStyle = "#000"; g.fillText(o.e, 128, pictureOnly ? 136 : 100); }
  if (!(pic && pictureOnly)) {
    let px = pic ? 50 : 84; const f = () => `900 ${px}px ui-rounded, "Trebuchet MS", system-ui, sans-serif`; g.font = f(); while (g.measureText(o.w).width > 218 && px > 20) { px -= 2; g.font = f(); }
    const pre = o.w.slice(0, o.a), mid = o.w.slice(o.a, o.b), post = o.w.slice(o.b), wAll = g.measureText(o.w).width, y = pic ? 204 : 132; let x = 128 - wAll / 2; g.textAlign = "left";
    g.fillStyle = "#1f3440"; g.fillText(pre, x, y); x += g.measureText(pre).width; g.fillStyle = "#c2255c"; g.fillText(mid, x, y); const mw = g.measureText(mid).width; g.fillRect(x, y + px * .5, mw, Math.max(4, px * .1)); x += mw; g.fillStyle = "#1f3440"; g.fillText(post, x, y);
  }
  const t = new T.CanvasTexture(c); t.anisotropy = 4; return t;
}
function makeBalloon(o, i, pictureOnly) {
  const g = new T.Group(), col = BCOL[i % BCOL.length]; W.P(g, "sph", col, 1.28, 1.42, 1.28); W.P(g, "cone", col, .16, .22, .16, 0, -1.48, 0); W.P(g, "cyl", 0xffffff, .015, 1.6, .015, 0, -2.3, 0);
  W.P(g, "sph", 0xffffff, .13, .22, .05, -.62, .78, .92, 0, 0, .5);
  const tex = cardTexture(o, pictureOnly), sp = new T.Sprite(new T.SpriteMaterial({ map: tex, depthTest: false })); sp.scale.set(2.05, 2.05, 1); sp.position.z = .2; sp.renderOrder = 10; g.add(sp);
  const b = document.createElement("button"); b.className = "hs"; b.setAttribute("aria-label", o.w); hot.appendChild(b);
  return { o, g, tex, sp, hot: b, home: new T.Vector3(), gone: false, seed: Math.random() * 6 };
}
function setBalloons(list, pictureOnly, onTap) {
  dropBalloons(); const n = list.length, asp = camera.aspect, cols = Math.min(n, n <= 3 ? 3 : asp > 1.25 ? 5 : asp > .7 ? 4 : 3), rows = Math.ceil(n / cols), big = n <= 3 ? 1.45 : 1, dx = 2.95 * big, dy = 3.5, y0 = n <= 3 ? 8.2 : 7.0, o = isl[cur].group.position;
  R.balloons = list.map((w, i) => { const b = makeBalloon(w, i, pictureOnly), c = i % cols, r = Math.floor(i / cols), inRow = r === rows - 1 ? n - r * cols : cols;
    b.home.set(o.x + (c - (inRow - 1) / 2) * dx, y0 + (rows - 1 - r) * dy, o.z + 1.2); b.g.position.copy(b.home); b.g.position.y -= 3; b.g.scale.setScalar(.01); scene.add(b.g); b.size = big; tween(b.g, { pos: b.home, scale: big }, 500 + i * 60);
    b.hot.addEventListener("click", () => onTap(i)); return b; });
  R.gridW = Math.max(cols * dx / 2 + .5, 4.6); R.gridTop = y0 + (rows - 1) * dy + 1.9 * big;
}
function dropBalloons() { if (R && R.balloons) R.balloons.forEach(b => { scene.remove(b.g); b.tex.dispose(); b.sp.material.dispose(); b.hot.remove(); }); if (R) R.balloons = null; }
function clearRound() { dropBalloons(); stopRec(); R = null; $("dots").hidden = true; $("reward").hidden = true; }
function awayBalloon(b, how) { b.gone = true; b.hot.hidden = true; const p = b.g.position.clone(); if (how === "pop") { burst(p, 14, [0xffd43b, 0xffffff, 0xff8787], 7); tween(b.g, { scale: .01 }, 220, () => b.g.visible = false); } else if (how === "up") tween(b.g, { pos: p.add(new T.Vector3(0, 16, -4)), scale: .5 }, 1500, () => b.g.visible = false); else tween(b.g, { pos: new T.Vector3(b.home.x, 1.2, b.home.z + 2.5), scale: .01 }, 900, () => b.g.visible = false); }

/* ------------------------------------------------------------------ game 1: pop a balloon, hear the word, say it; a grown-up judges */
function pickWords(sid, pos, n) { const rank = o => { const st = S.w[o.w]; return !st ? 0 : st.r === "later" ? 1 : st.r === "nearly" ? 2 : 3; }; return shuffle(wordsOf(sid, pos)).sort((a, b) => rank(a) - rank(b) || (S.w[a.w] ? S.w[a.w].t : 0) - (S.w[b.w] ? S.w[b.w].t : 0)).slice(0, n); }
function startSay(sid, pos, only) {
  hush(); clearRound(); const list = only || pickWords(sid, pos, S.set.round); R = { mode: "say", sid, pos, items: list, stars: 0, fresh: [], dots: list.map(() => "🎈"), left: list.length };
  V = "round"; setBalloons(list, false, openWord); ui(); goCam(viewCam(), 1000); sayGuide(pos === "I" ? "start" : pos === "M" ? "middle" : "end", `${POSI[pos]} ${esc(D.guide[pos === "I" ? "start" : pos === "M" ? "middle" : "end"])} Tap a balloon.`);
}
let mine = null, mineEl = null, rec = null;
function panel(o, sentence) {
  $("wpWord").className = sentence ? "sent" : ""; $("wpWord").innerHTML = sentence ? marked(sentence.t, sentence.h) : markWord(o);
  $("wpMeta").textContent = sentence ? `Sentence ${R.qi + 1} of ${R.items.length} · ${SND[R.sid].who.name} says it first` : `${SND[o.s].label} sound · at the ${POSN[o.p].toLowerCase()} · ${o.n} ${o.n === 1 ? "beat" : "beats"}`;
  $("wpSlow").hidden = !!sentence; $("wpWho").hidden = !!sentence || !(AUD && AUD.cast_words[o.s] && AUD.cast_words[o.s][o.w]); $("wpWhoName").textContent = SND[R.sid].who.name; $("wpJudge").hidden = true; $("wpBoth").hidden = true; $("wpRec").hidden = true; $("wpNote").hidden = true; $("wpTurn").hidden = false;
  $("wpMic").hidden = !S.set.mic || noMic; $("wpClose").textContent = sentence ? "✕ Stop sentences" : "✕ Not this one now"; if (mine) { URL.revokeObjectURL(mine); mine = null; }
}
function openWord(i) {
  if (V !== "round") return; const b = R.balloons[i]; if (b.gone) return; sfx.pop(); R.cur = i; V = "word"; R.balloons.forEach((x, j) => { if (j !== i) x.g.visible = false; });
  panel(b.o); ui(); setCap("The word", markWord(b.o));
  const pr = $("wp").getBoundingClientRect(), cb = $("cap").getBoundingClientRect(), dist = 7.5, ppu = innerHeight / (2 * dist * tanv());       // the free part of the screen: beside the panel when wide, above it when tall
  const x0 = 8, x1 = wide() ? pr.left - 8 : innerWidth - 8, y0 = Math.max(70, cb.bottom) + 6, y1 = wide() ? innerHeight - 8 : pr.top - 118;
  const sc = Math.max(.35, Math.min(1.7, (x1 - x0) / (3.05 * ppu), (y1 - y0) / (3.3 * ppu))), cx = (x0 + x1) / 2, cy = (y0 + y1) / 2 - .12 * sc * ppu;
  const fwd = camera.getWorldDirection(new T.Vector3()), dir = new T.Vector3(cx / innerWidth * 2 - 1, 1 - cy / innerHeight * 2, .5).unproject(camera).sub(camera.position).normalize();
  tween(b.g, { pos: camera.position.clone().add(dir.multiplyScalar(dist / dir.dot(fwd))), scale: sc }, 450);
  $("wpHear").focus({ preventScroll: true }); sayWord(b.o.w);
}
function closeWord(judged) { const b = R.balloons[R.cur]; stopRec(); R.balloons.forEach(x => { if (!x.gone) x.g.visible = true; }); if (!judged) tween(b.g, { pos: b.home, scale: b.size }, 400); V = "round"; ui(); }
function judge(res) {
  hush(); stopRec(); const I = isl[R.sid];
  if (R.mode === "sent") {
    (S.sent[R.sid] = S.sent[R.sid] || [])[R.qi] = res; R.dots[R.qi] = RES[res]; if (res === "got") { R.stars++; S.stars++; sfx.star(); W.act(I.who, "cheer"); } else { sfx.ding(); W.act(I.who, "nod"); } save();
    R.qi++; if (R.qi >= R.items.length) return finishRound(); ui(); return showSentence();
  }
  const b = R.balloons[R.cur], o = b.o, prev = S.w[o.w]; S.w[o.w] = { r: res, n: (prev ? prev.n : 0) + 1, t: Date.now() };
  if (res === "got") { if (!prev || prev.r !== "got") { S.stars++; R.fresh.push(o); } R.stars++; sfx.pop(); sfx.star(); awayBalloon(b, "pop"); W.act(I.who, "cheer"); sayLine(R.sid, "p" + Math.floor(Math.random() * 4)); }
  else if (res === "nearly") { sfx.ding(); awayBalloon(b, "down"); W.act(I.who, "nod"); sayLine(R.sid, "nearly"); }
  else { sfx.soft(); awayBalloon(b, "up"); W.act(I.who, I.who.k.idle === "shy" ? "peek" : "wave"); sayLine(R.sid, "later"); }
  save(); R.dots[R.cur] = RES[res]; R.left--; closeWord(true); refreshIsle(R.sid); goCam(viewCam(), 700);
  if (R.left <= 0) { const r = R; setTimeout(() => { if (R === r) finishRound(); }, RM ? 600 : 1900); }
}

/* the microphone: asked for only when "My turn" is pressed; the recording is a Blob in memory, played back, then thrown away */
let noMic = false;
function note(t) { $("wpNote").textContent = t; $("wpNote").hidden = !t; }
function stopRec() { if (rec) { clearTimeout(rec.timer); cancelAnimationFrame(rec.raf); try { if (rec.mr.state !== "inactive") rec.mr.stop(); } catch (e) {} } $("wpRec").hidden = true; }
async function myTurn() {
  const sentence = R.mode === "sent", max = sentence ? 8000 : 4000; hush();
  if (!navigator.mediaDevices || !navigator.mediaDevices.getUserMedia || !window.MediaRecorder) { noMic = true; $("wpMic").hidden = true; note("No microphone here, and that is fine. Say it out loud, then tap “I said it”."); return; }
  let stream; try { stream = await navigator.mediaDevices.getUserMedia({ audio: true }); } catch (e) { noMic = true; $("wpMic").hidden = true; note("The microphone is off, and that is fine. Say it out loud, then tap “I said it”."); return; }
  const mr = new MediaRecorder(stream), chunks = [], t0 = performance.now(), my = rec = { mr }; note(""); $("wpTurn").hidden = true; $("wpRec").hidden = false; setCap("Your turn", "🎤 Say it now!");
  const tick = () => { $("wpBar").style.width = Math.min(100, (performance.now() - t0) / max * 100) + "%"; my.raf = requestAnimationFrame(tick); }; tick();
  mr.ondataavailable = e => { if (e.data && e.data.size) chunks.push(e.data); };
  mr.onstop = async () => {
    stream.getTracks().forEach(t => t.stop()); cancelAnimationFrame(my.raf); clearTimeout(my.timer); if (rec === my) rec = null; $("wpRec").hidden = true; $("wpTurn").hidden = false;
    if (!(V === "word" || V === "sent") || !chunks.length) return; if (mine) URL.revokeObjectURL(mine); mine = URL.createObjectURL(new Blob(chunks, { type: mr.mimeType || "audio/webm" }));
    $("wpBoth").hidden = false; $("wpJudge").hidden = false; await both();
  };
  mr.start(); my.timer = setTimeout(() => { if (mr.state !== "inactive") mr.stop(); }, max);
}
function playMine() { return new Promise(res => { if (!mine) return res(); setCap("You", "▶ Listen to you"); mineEl = new Audio(mine); mineEl.onended = mineEl.onerror = () => res(); mineEl.play().catch(() => res()); setTimeout(res, 9000); }); }
async function both() { const ok = R.mode === "sent" ? await sayLine(R.sid, "s" + R.qi) : await sayWord(R.balloons[R.cur].o.w); if (ok && (V === "word" || V === "sent")) { await wait(250); await playMine(); } }
$("wpHear").onclick = () => R.mode === "sent" ? sayLine(R.sid, "s" + R.qi) : sayWord(R.balloons[R.cur].o.w);
$("wpSlow").onclick = () => sayWord(R.balloons[R.cur].o.w, "slow");
$("wpWho").onclick = () => { W.act(isl[R.sid].who, "nod"); sayWord(R.balloons[R.cur].o.w, "c"); };
$("wpMic").onclick = myTurn; $("wpStop").onclick = stopRec; $("wpBoth").onclick = both;
$("wpSaid").onclick = () => { sfx.tap(); $("wpJudge").hidden = false; $("wpJudge").querySelector("button").focus({ preventScroll: true }); setCap("Grown-up", "How was that try?"); };
$("wpJudge").addEventListener("click", e => { const b = e.target.closest("button[data-r]"); if (b) judge(b.dataset.r); });
$("wpClose").onclick = () => { hush(); if (R.mode === "sent") return R.qi ? finishRound() : backToIsland(); closeWord(false); goCam(viewCam(), 500); };

/* ------------------------------------------------------------------ game 2: Find it. Hear a word, tap its picture among three. Listening only. */
function startFind(sid) {
  hush(); clearRound(); const ps = todayPos(sid), all = wordsOf(sid).filter(o => ps.includes(o.p)); let pool = all.filter(o => hasEmoji(o.e)); const pics = pool.length >= 4; if (!pics) pool = all;
  const qs = shuffle(pool).slice(0, Math.min(S.set.round, pool.length)).map(t => { const others = []; for (const o of shuffle(pool)) { if (o.w !== t.w && (!pics || (o.e !== t.e && !others.some(x => x.e === o.e)))) others.push(o); if (others.length === 2) break; } return { t, opts: shuffle([t, ...others]) }; });
  R = { mode: "find", sid, pos: null, qs, qi: 0, stars: 0, fresh: [], dots: qs.map(() => "○"), pics }; V = "find"; nextQ(true);
}
/* game 3: Which one? Two words that differ by one sound; hear one, tap it. Listening only. */
function startPairs(sid) {
  hush(); clearRound(); const qs = shuffle(SND[sid].pairs).slice(0, S.set.round).map(p => { const a = BYW[p[0]], b = BYW[p[1]]; return { t: Math.random() < .5 ? a : b, opts: shuffle([a, b]), what: p[2] }; });
  R = { mode: "pairs", sid, pos: null, qs, qi: 0, stars: 0, fresh: [], dots: qs.map(() => "○"), pics: false }; V = "pairs"; qs.forEach(q => q.opts.forEach(o => AUD && sprite("w_" + o.s))); nextQ(true);
}
async function nextQ(first) {
  const r = R, q = R.q = R.qs[R.qi]; if (!q) return finishRound(); q.tries = 0; q.open = false; setBalloons(q.opts, R.mode === "find" && R.pics, answer); ui(); goCam(viewCam(), first ? 1000 : 500);
  if (first) await sayGuide(R.mode === "find" ? "find" : "which"); if (R !== r || R.q !== q) return; q.open = true; askAgain();
}
function askAgain() { const q = R.q; setCap("Guide", R.mode === "find" ? "🔊 Listen… then tap the picture." : "🔊 Listen… which word did you hear?"); sayWord(q.t.w, "n", true); }
async function answer(i) {
  const r = R, q = R.q, b = R.balloons[i]; if (!q || !q.open || b.gone) return; const key = R.mode, I = isl[R.sid];
  if (b.o.w === q.t.w) {
    q.open = false; hush(); sfx.pop(); sfx.star(); awayBalloon(b, "pop"); W.act(I.who, "cheer"); R.dots[R.qi] = q.tries ? "✔️" : "⭐"; if (!q.tries) { R.stars++; S.stars++; S.listen[key][0]++; } S.listen[key][1]++; save();
    setCap("Yes!", (hasEmoji(q.t.e) ? q.t.e + " " : "") + markWord(q.t)); ui(); await sayGuide("yes", (hasEmoji(q.t.e) ? q.t.e + " " : "") + markWord(q.t)); if (R !== r) return; await sayWord(q.t.w); if (R !== r) return; await wait(350); if (R !== r) return; R.qi++; nextQ(false);
  } else { q.tries++; q.open = false; sfx.soft(); awayBalloon(b, "up"); W.act(I.who, "think"); await sayGuide("tryother"); if (R !== r || R.q !== q) return; q.open = true; askAgain(); }
}

/* ------------------------------------------------------------------ sentences: the character says one, the child tries it */
async function startSent(sid, intro) {
  hush(); clearRound(); const who = SND[sid].who; R = { mode: "sent", sid, pos: null, items: who.sentences, qi: 0, stars: 0, fresh: [], dots: who.sentences.map(() => "💬") }; const r = R; V = "sent"; panel(null, who.sentences[0]); ui(); goCam(viewCam(), 900);
  if (intro) { if (!(await sayLine(sid, "sent")) || R !== r || R.qi) return; } W.act(isl[sid].who, "nod"); sayLine(sid, "s0");
}
function showSentence() { panel(null, R.items[R.qi]); W.act(isl[R.sid].who, "nod"); sayLine(R.sid, "s" + R.qi); }

/* ------------------------------------------------------------------ the end of a round */
function finishRound() {
  hush(); const r = R, I = isl[r.sid], who = SND[r.sid].who; dropBalloons(); V = "reward"; ui(); goCam(viewCam("reward"), 900); sfx.fanfare(); W.act(I.who, "dance", 3.2); refreshIsle(r.sid);
  burst(I.group.position.clone().add(new T.Vector3(0, 9, 2)), 70, BCOL, 11);
  $("rwTitle").textContent = r.mode === "sent" ? "Sentences done!" : "Round done!"; $("rwStars").textContent = "⭐".repeat(Math.min(15, r.stars)) || "🎈";
  $("rwText").textContent = r.mode === "say" ? `${r.items.length} words tried with ${who.name}. Every try helps!` : r.mode === "sent" ? `You tried ${who.name}'s sentences.` : `Great listening with ${who.name}!`;
  $("rwNew").innerHTML = r.fresh.length ? `<div style="font-size:16px;font-weight:800">New stickers</div>` + r.fresh.map(o => hasEmoji(o.e) ? o.e : `<span style="font-size:20px;font-weight:900"> ${esc(o.w)} </span>`).join(" ") : "";
  $("rwBtns").innerHTML = `<button class="go" data-a="more">▶ ${r.mode === "say" ? "More words" : "Again"}</button>` + (r.mode === "say" ? `<button data-a="sent">💬 ${esc(who.name)}'s sentences</button>` : "") + `<button data-a="isle">🏝️ Island</button><button data-a="map">🗺️ Map</button><button data-a="stop">👋 All done</button>`;
  $("reward").hidden = false; $("rwBtns").querySelector("button").focus({ preventScroll: true }); sayLine(r.sid, r.mode === "say" || r.mode === "sent" ? "p2" : "p3");
}
$("rwBtns").addEventListener("click", e => {
  const b = e.target.closest("button"); if (!b) return; const r = R, a = b.dataset.a; $("reward").hidden = true; sfx.tap();
  if (a === "more") r.mode === "say" ? startSay(r.sid, r.pos) : r.mode === "find" ? startFind(r.sid) : r.mode === "pairs" ? startPairs(r.sid) : startSent(r.sid, false);
  else if (a === "sent") startSent(r.sid, true); else if (a === "isle") backToIsland(); else if (a === "map") goMap();
  else { clearRound(); V = "start"; cur = null; ui(); goCam(mapCam(), 1200); sayGuide("bye"); $("bStart").focus({ preventScroll: true }); }
});

/* ------------------------------------------------------------------ sticker book */
function openBook() {
  hush(); let h = ""; const n = WORDS.filter(o => S.w[o.w] && S.w[o.w].r === "got").length;
  h += `<p><b>${n}</b> of 1000 stickers. Tap a sticker to hear its word.</p>`;
  for (const s of D.sounds) { const got = wordsOf(s.id).filter(o => S.w[o.w] && S.w[o.w].r === "got"); if (!got.length) continue; h += `<h3>${esc(s.who.title)} · ${esc(s.label)}</h3><div class="chips">` + got.map(o => `<button class="chip" data-w="${esc(o.w)}">${hasEmoji(o.e) ? `<span class="e">${o.e}</span>` : ""}<span>${markWord(o)}</span></button>`).join("") + `</div>`; }
  if (!n) h += `<p>No stickers yet. Pop a balloon, say the word, and a grown-up taps ⭐ Got it.</p>`;
  $("bookIn").innerHTML = h; $("book").hidden = false; $("bookX").focus({ preventScroll: true });
}
$("bookIn").addEventListener("click", e => { const b = e.target.closest("[data-w]"); if (b) sayWord(b.dataset.w); });

/* ------------------------------------------------------------------ the grown-ups' page */
function openGrown() {
  hush(); const st = S.set, chk = (on) => on ? " checked" : ""; let h = "";
  h += `<div class="note"><b>Please read.</b> ${esc(D.note)} The words are sorted by target sound and by where the sound sits in the word (${esc(D.accent)} pronunciation). The voices are computer voices made on a computer with Piper, not recordings of a person; listen to a word yourself before using it as a model, and say it yourself if it sounds wrong.
    <b>The app never judges speech.</b> You decide: ⭐ Got it, 👍 Nearly or ⏭ Later. “My turn” records the child only to play it straight back; the recording stays in this page's memory, is never saved or sent anywhere, and is gone when the next word opens. Progress is stored only in this browser.</div>`;
  h += `<h3>Today</h3><div class="opt"><span>Words in a round:</span>` + [5, 10, 15].map(n => `<label><input type="radio" name="rnd" value="${n}"${chk(st.round === n)}> ${n}</label>`).join("") + `</div>`;
  h += `<div class="opt"><span>Positions:</span>` + ["I", "M", "F"].map(p => `<label><input type="checkbox" data-pos="${p}"${chk(st.pos.includes(p))}> ${POSI[p]} ${POSN[p]}</label>`).join("") + `<span style="font-size:14px;color:var(--soft)">none ticked = all</span></div>`;
  h += `<div class="opt"><label><input type="checkbox" id="gMic"${chk(st.mic)}> 🎤 Offer “My turn” recording</label><label><input type="checkbox" id="gSfx"${chk(st.sfx)}> 🔔 Sound effects</label></div>`;
  h += `<h3>Today's sounds <span style="font-weight:400;font-size:14px">(none ticked = every island is open; ticked islands get a flag and “Next island” visits only those)</span></h3><div class="opt"><button class="sm" id="gNone">Untick all</button></div>`;
  for (const g of D.groups) h += `<div style="font-weight:800;font-size:15px">${esc(g.name)}</div><div class="picks">` + D.sounds.filter(s => s.group === g.id).map(s => `<label><input type="checkbox" data-sid="${s.id}"${chk(st.today.includes(s.id))}> <b>${esc(s.label)}</b> <span style="font-weight:400">${esc(s.say.replace(/^.* as in /, "as in "))}</span></label>`).join("") + `</div>`;
  h += `<h3>Find a word</h3><input type="search" id="gFind" placeholder="Type a word or part of one (all 1000 are searched)" aria-label="Find a word"><div id="found"></div>`;
  const near = WORDS.filter(o => S.w[o.w] && S.w[o.w].r === "nearly"), later = WORDS.filter(o => S.w[o.w] && S.w[o.w].r === "later"), chips = l => l.length ? `<div class="chips">` + l.map(o => `<button class="chip" data-w="${esc(o.w)}"><span>${markWord(o)}</span><span style="font-size:13px;color:var(--soft)">${esc(SND[o.s].label)} ${POSN[o.p].toLowerCase()}</span></button>`).join("") + `</div>` : `<p style="color:var(--soft)">None.</p>`;
  h += `<h3>👍 Marked “Nearly” (${near.length})</h3>${chips(near)}<h3>⏭ Saved for later (${later.length})</h3>${chips(later)}`;
  h += `<h3>Progress by sound</h3><table><tr><th>Sound</th><th>Character</th><th class="n">Start</th><th class="n">Middle</th><th class="n">End</th><th class="n">Got / all</th><th class="n">Sentences</th></tr>`;
  for (const s of D.sounds) { const all = wordsOf(s.id).length, got = gotOf(s.id), cell = p => wordsOf(s.id, p).length ? `${gotOf(s.id, p)}/${wordsOf(s.id, p).length}` : "–", se = (S.sent[s.id] || []).filter(x => x === "got").length;
    h += `<tr><td><b>${esc(s.label)}</b> <span style="color:var(--soft)">${esc(s.say.replace(/^.* as in /, ""))}</span></td><td>${esc(s.who.name)}</td><td class="n">${cell("I")}</td><td class="n">${cell("M")}</td><td class="n">${cell("F")}</td><td class="n"><span class="meter"><i style="width:${Math.round(got / all * 100)}%"></i></span>${got}/${all}</td><td class="n">${se}/3</td></tr>`; }
  const tried = Object.keys(S.w).length; h += `</table><p>Words tried: <b>${tried}</b> of 1000. Listening games, right first time: Find it ${S.listen.find[0]} of ${S.listen.find[1]}, Which one? ${S.listen.pairs[0]} of ${S.listen.pairs[1]}.</p>`;
  h += `<h3>The characters and their voices</h3><table><tr><th>Sound</th><th>Character</th><th>What they are like</th><th>Catchphrase</th></tr>` + D.sounds.map(s => `<tr><td><b>${esc(s.label)}</b></td><td>${esc(s.who.title)}</td><td>${esc(s.who.look)}; ${esc(s.who.quirk)}</td><td>${marked(s.who.catch, s.who.catch_hi)}</td></tr>`).join("") + `</table>`;
  h += `<h3>Start again</h3><div class="opt"><button class="sm" id="gReset">🗑 Reset all progress on this device</button><span id="gResetNote" style="font-size:14px"></span></div>`;
  $("grownIn").innerHTML = h; $("grown").hidden = false; $("grownX").focus({ preventScroll: true });
}
$("grownIn").addEventListener("change", e => {
  const t = e.target; if (t.name === "rnd") S.set.round = +t.value; else if (t.dataset.pos) S.set.pos = [...$("grownIn").querySelectorAll("[data-pos]:checked")].map(x => x.dataset.pos);
  else if (t.dataset.sid) S.set.today = [...$("grownIn").querySelectorAll("[data-sid]:checked")].map(x => x.dataset.sid); else if (t.id === "gMic") S.set.mic = t.checked; else if (t.id === "gSfx") S.set.sfx = t.checked; save();
});
$("grownIn").addEventListener("input", e => {
  if (e.target.id !== "gFind") return; const q = e.target.value.trim().toLowerCase(), out = $("found"); if (!q) { out.innerHTML = ""; return; }
  const hits = WORDS.filter(o => o.w.toLowerCase().includes(q)).sort((a, b) => (a.w.toLowerCase().indexOf(q) - b.w.toLowerCase().indexOf(q)) || a.w.localeCompare(b.w));
  out.innerHTML = `<p style="font-size:14px;color:var(--soft)">${hits.length} found${hits.length > 40 ? ", showing 40" : ""}</p>` + hits.slice(0, 40).map(o => `<div class="r"><b>${hasEmoji(o.e) ? o.e + " " : ""}${markWord(o)}</b><span>${esc(SND[o.s].label)} sound (${esc(SND[o.s].who.name)}) · ${POSN[o.p].toLowerCase()} · ${o.n} ${o.n === 1 ? "beat" : "beats"}${S.w[o.w] ? " · " + RES[S.w[o.w].r] + " " + S.w[o.w].r : ""}</span><button class="sm" data-w="${esc(o.w)}">🔊 Hear</button><button class="sm" data-go="${esc(o.w)}">▶ Practise</button></div>`).join("");
});
let resetArmed = 0;
$("grownIn").addEventListener("click", e => {
  const b = e.target.closest("button"); if (!b) return;
  if (b.dataset.w) return sayWord(b.dataset.w);
  if (b.dataset.go) { const o = BYW[b.dataset.go]; $("grown").hidden = true; if (V === "start") { V = "map"; } (async () => { await sailTo(o.s); hush(); startSay(o.s, o.p, [o]); })(); return; }
  if (b.id === "gNone") { S.set.today = []; save(); openGrown(); }
  if (b.id === "gReset") { if (Date.now() - resetArmed < 6000) { const keep = S.set; S = fresh(); S.set = keep; save(); D.sounds.forEach(s => refreshIsle(s.id)); ui(); openGrown(); } else { resetArmed = Date.now(); $("gResetNote").textContent = "Tap again to erase all stars, stickers and results."; } }
});
function closeSheets() { const was = !$("book").hidden || !$("grown").hidden; $("book").hidden = true; $("grown").hidden = true; if (was) { hush(); D.sounds.forEach(s => refreshIsle(s.id)); ui(); } return was; }
$("bookX").onclick = $("grownX").onclick = closeSheets; $("bBook").onclick = openBook; $("bGrown").onclick = $("bStartGrown").onclick = openGrown;
$("bBack").onclick = () => { sfx.tap(); if (V === "word") { hush(); closeWord(false); goCam(viewCam(), 500); } else if (V === "island") goMap(); else if (V !== "map" && V !== "sail" && cur) backToIsland(); };
addEventListener("keydown", e => { if (e.key !== "Escape" || closeSheets()) return; if ($("reward").hidden && V !== "start" && !$("bBack").hidden) $("bBack").click(); });
$("bStart").onclick = () => { actx(); V = "map"; ui(); goCam(mapCam(), 1600); if (AUD) sprite("guide"); sayGuide(Object.keys(S.met).length ? "map" : "welcome"); const b = document.getElementById("bNext"); if (b) b.focus({ preventScroll: true }); };

/* ------------------------------------------------------------------ every frame */
addEventListener("resize", () => { layout(); goCam(viewCam(), 0); cam.p.copy(cam.tp); cam.l.copy(cam.tl); if (R && R.balloons && (V === "round" || V === "find" || V === "pairs")) { const list = R.balloons.map(b => b.o), gone = R.balloons.map(b => b.gone), po = R.mode === "find" && R.pics, tap = R.mode === "say" ? openWord : answer; setBalloons(list, po, tap); R.balloons.forEach((b, i) => { if (gone[i]) { b.gone = true; b.g.visible = false; } }); ui(); goCam(viewCam(), 0); } });
layout(); D.sounds.forEach(s => refreshIsle(s.id)); { const m = mapCam(); cam.p.copy(m.p); cam.l.copy(m.l); cam.tp.copy(m.p); cam.tl.copy(m.l); } ui();
const t00 = performance.now(), wv = new T.Vector3(), FRONT = new T.Vector3(0, 0, 7.4);
function frame(now) {
  requestAnimationFrame(frame); const t = (now - t00) / 1000;
  if (cam.dur) { const k = Math.min(1, (now - cam.t0) / cam.dur), e = ease(k); cam.p.lerpVectors(cam.fp, cam.tp, e); cam.l.lerpVectors(cam.fl, cam.tl, e); if (k >= 1) cam.dur = 0; }
  camera.position.copy(cam.p); camera.lookAt(cam.l); camera.updateMatrixWorld();
  for (let i = tweens.length - 1; i >= 0; i--) { const w = tweens[i], k = Math.min(1, (now - w.t0) / w.dur), e = ease(k); if (w.to.pos) w.o.position.lerpVectors(w.fp, w.to.pos, e); if (w.to.scale !== undefined) w.o.scale.setScalar(w.fs + (w.to.scale - w.fs) * e); if (k >= 1) { tweens.splice(i, 1); if (w.then) w.then(); } }
  for (let i = bits.length - 1; i >= 0; i--) { const m = bits[i], u = m.userData, age = now - u.t0; u.v.y -= .22; m.position.addScaledVector(u.v, .016); m.rotation.x += .2; m.rotation.y += .13; if (age > u.life) { scene.remove(m); bits.splice(i, 1); } }
  const near = V === "map" || V === "sail" || V === "start";
  for (const s of D.sounds) { const I = isl[s.id]; if (near || s.id === cur) W.animate(I.who, t, RM); if (I.land.spin && !RM) I.land.spin.rotation.z = t * .8; }
  if (!RM) { boat.position.y = Math.sin(t * 1.6) * .08; boat.rotation.z = Math.sin(t * 1.3) * .04; clouds.forEach(c => { c.position.x += c.userData.v * .01; if (c.position.x > grid.hw * 2.2) c.position.x = -grid.hw * 2.2; }); }
  if (R && R.balloons && !RM) R.balloons.forEach(b => { if (!b.gone && !(V === "word" && R.balloons[R.cur] === b)) b.g.rotation.z = Math.sin(t * 1.1 + b.seed) * .05; });
  renderer.render(scene, camera);
  if (near) { const small = innerWidth / grid.cols < 112; for (const s of D.sounds) { const I = isl[s.id]; if (I.btn.hidden) continue; I.btn.classList.toggle("small", small); place(I.btn, wv.copy(I.group.position).add(FRONT)); } }
  if (V === "island" && cur) { const I = isl[cur]; wv.copy(I.group.position).add(new T.Vector3(0, I.who.top * .5 + 1.0, .4)); place(whoBtn, wv, Math.max(72, pxPerUnit(wv) * 3.2)); }
  if (R && R.balloons && (V === "round" || V === "find" || V === "pairs")) for (const b of R.balloons) if (!b.gone) place(b.hot, b.g.position, Math.max(64, pxPerUnit(b.g.position) * 2.5 * b.size));
}
requestAnimationFrame(frame);
window.__safari = { get view() { return V; }, get sound() { return cur; }, get round() { return R; }, get state() { return S; }, audio: A, hasEmoji, WORDS, sailTo, isl };
})();
