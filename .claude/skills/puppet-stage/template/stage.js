/* puppet stage: the set and prop kit, and the cards the puppets stand on. three.js (r128, the file beside this one), no network.

   The world: x to the right, y up, z toward the camera; metres. The camera always stays on the +z side of the action.
   A set is a function build(K) that makes simple 3D shapes with the kit K and returns handles to the things a shot moves:

     K.box(w, h, d, color, {at: [x, y, z]})         `at` is the middle of the BOTTOM face for box, cone and an upright cyl
     K.cyl(r, h, color, {at, axis: 'x'|'z', r2})    lying down (axis x or z) `at` is its centre; r2 is the top radius
     K.cone(r, h, color, {at})   K.ball(r, color, {at, scale: [x, y, z]})   K.torus(R, r, color, {at})   (centre)
     K.group({at, rot})                             a kit of its own: build a car in one, move it as one (g.g is the THREE.Group)
     K.wheel(R, width, {at, spokes, tire, rim})     rolls with Stage.roll(wheel, distance)
     K.ground(color), K.sky(top, bottom), K.light({sun: [x, y, z], warm, sky, floor, amb, power}), K.sign(text, w, h, {at, bg, fg})
   Options on every shape: rot: [x, y, z] degrees, ink: outline thickness in metres (0 for none), flat: true (unlit colour),
   shadow: false, parent. Every shape is flat toon shaded (three tones) with an ink outline (a slightly larger dark shell seen from inside). */
window.Stage = (function () {
  const INK = 0x231f2e, W = 1920, H = 1080, R = Math.PI / 180;
  let renderer, scene, camera, ramp;
  const mats = {}, inkMat = () => mats.ink || (mats.ink = new THREE.MeshBasicMaterial({ color: INK, side: THREE.BackSide }));

  function init(canvas) {
    renderer = new THREE.WebGLRenderer({ canvas, antialias: true, preserveDrawingBuffer: true });
    renderer.setPixelRatio(1); renderer.setSize(W, H, false); renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFShadowMap;
    scene = new THREE.Scene(); camera = new THREE.PerspectiveCamera(32, W / H, 0.2, 600);
    ramp = new THREE.DataTexture(new Uint8Array([120, 120, 190, 255, 255]), 5, 1, THREE.LuminanceFormat); ramp.minFilter = ramp.magFilter = THREE.NearestFilter; ramp.needsUpdate = true;
    return { renderer, scene, camera };
  }
  const toon = (c) => mats['t' + c] || (mats['t' + c] = new THREE.MeshToonMaterial({ color: c, gradientMap: ramp }));
  const flat = (c) => mats['f' + c] || (mats['f' + c] = new THREE.MeshBasicMaterial({ color: c }));

  function Kit(group, ink) { this.g = group; this.ink = ink === undefined ? 0.022 : ink; }
  Kit.prototype._add = function (geo, inkGeo, color, o, lift) {
    o = o || {}; const m = new THREE.Mesh(geo, o.flat ? flat(color) : toon(color)); m.castShadow = o.shadow !== false && !o.flat; m.receiveShadow = !o.flat;
    if (inkGeo) m.add(new THREE.Mesh(inkGeo, inkMat()));
    const at = o.at || [0, 0, 0]; m.position.set(at[0], at[1] + (lift || 0), at[2]);
    if (o.rot) m.rotation.set(o.rot[0] * R, o.rot[1] * R, o.rot[2] * R);
    if (o.scale) m.scale.set(o.scale[0], o.scale[1], o.scale[2]);
    (o.parent || this.g).add(m); return m;
  };
  Kit.prototype._t = function (o) { return o && o.ink !== undefined ? o.ink : this.ink; };
  Kit.prototype.box = function (w, h, d, color, o) { const t = this._t(o); return this._add(new THREE.BoxGeometry(w, h, d), t && new THREE.BoxGeometry(w + 2 * t, h + 2 * t, d + 2 * t), color, o, h / 2); };
  Kit.prototype.cyl = function (r, h, color, o) {
    o = o || {}; const t = this._t(o), r2 = o.r2 === undefined ? r : o.r2, turn = (g) => { if (o.axis === 'x') g.rotateZ(Math.PI / 2); if (o.axis === 'z') g.rotateX(Math.PI / 2); return g; };
    return this._add(turn(new THREE.CylinderGeometry(r2, r, h, o.seg || 28)), t && turn(new THREE.CylinderGeometry(r2 + t, r + t, h + 2 * t, o.seg || 28)), color, o, o.axis ? 0 : h / 2);
  };
  Kit.prototype.cone = function (r, h, color, o) { const t = this._t(o); return this._add(new THREE.ConeGeometry(r, h, (o && o.seg) || 24), t && new THREE.ConeGeometry(r + t * 1.6, h + 3 * t, (o && o.seg) || 24), color, o, h / 2); };
  Kit.prototype.ball = function (r, color, o) { const t = this._t(o); return this._add(new THREE.SphereGeometry(r, 24, 16), t && new THREE.SphereGeometry(r + t, 24, 16), color, o); };
  Kit.prototype.torus = function (Rr, r, color, o) { const t = this._t(o); return this._add(new THREE.TorusGeometry(Rr, r, 10, 32), t && new THREE.TorusGeometry(Rr, r + t, 10, 32), color, o); };
  Kit.prototype.group = function (o) {
    o = o || {}; const g = new THREE.Group(), at = o.at || [0, 0, 0]; g.position.set(at[0], at[1], at[2]); if (o.rot) g.rotation.set(o.rot[0] * R, o.rot[1] * R, o.rot[2] * R);
    (o.parent || this.g).add(g); return new Kit(g, o.ink === undefined ? this.ink : o.ink);
  };
  /* A wheel standing in the x-y plane (a car that drives along x). spokes: 0 for a solid disc. */
  Kit.prototype.wheel = function (Rr, width, o) {
    o = o || {}; const k = this.group({ at: o.at, parent: o.parent }), tube = o.tube || Math.min(width / 2, Rr * 0.16), tire = o.tire === undefined ? 0x2b2a33 : o.tire, rim = o.rim === undefined ? 0xc9a36b : o.rim;
    k.torus(Rr - tube, tube, tire, { scale: [1, 1, Math.max(1, width / (2 * tube))] });
    if (o.spokes === 0) k.cyl(Rr - tube * 1.6, width * 0.7, rim, { axis: 'z' });
    else for (let i = 0; i < (o.spokes || 8) / 2; i++) k.box((Rr - tube) * 2, Rr * 0.07, width * 0.3, rim, { at: [0, -Rr * 0.035, 0], rot: [0, 0, i * 360 / (o.spokes || 8)], ink: 0.008 });
    k.cyl(Rr * 0.16, width * 1.1, o.hub === undefined ? 0x6b4a2b : o.hub, { axis: 'z', ink: 0.01 });
    k.g.userData.R = Rr; return k.g;
  };
  Kit.prototype.ground = function (color, size) {
    const m = new THREE.Mesh(new THREE.PlaneGeometry(size || 400, size || 400), toon(color)); m.rotation.x = -Math.PI / 2; m.receiveShadow = true; this.g.add(m); return m;
  };
  Kit.prototype.sky = function (top, bottom) {
    const c = document.createElement('canvas'); c.width = 4; c.height = 256; const x = c.getContext('2d'), g = x.createLinearGradient(0, 0, 0, 256);
    g.addColorStop(0, top); g.addColorStop(1, bottom || top); x.fillStyle = g; x.fillRect(0, 0, 4, 256); this.g.userData.sky = new THREE.CanvasTexture(c);
  };
  Kit.prototype.light = function (o) {
    o = o || {}; const hemi = new THREE.HemisphereLight(o.sky || 0xfff3dc, o.floor || 0x9a8f86, o.amb === undefined ? 0.62 : o.amb); this.g.add(hemi);
    const sun = new THREE.DirectionalLight(o.warm || 0xffe2b0, o.power === undefined ? 0.62 : o.power), p = o.sun || [6, 12, 9]; sun.position.set(p[0], p[1], p[2]);
    sun.castShadow = true; const s = sun.shadow, e = o.reach || 16; s.mapSize.set(2048, 2048); s.camera.left = -e; s.camera.right = e; s.camera.top = e; s.camera.bottom = -e; s.camera.near = 0.5; s.camera.far = 80; s.bias = -0.0008; s.normalBias = 0.03;
    this.g.add(sun); this.g.add(sun.target); return sun;
  };
  /* Painted words on a board (a shop sign, a poster). Text is drawn in the page's own bold font. */
  Kit.prototype.sign = function (text, w, h, o) {
    o = o || {}; const c = document.createElement('canvas'); c.height = 256; c.width = Math.round(256 * w / h); const x = c.getContext('2d');
    x.fillStyle = o.bg || '#f6efd9'; x.fillRect(0, 0, c.width, c.height); x.fillStyle = o.fg || '#231f2e'; x.textAlign = 'center'; x.textBaseline = 'middle';
    let px = 170; x.font = '800 ' + px + 'px Ubuntu, "DejaVu Sans", "Arial Black", sans-serif'; const tw = x.measureText(text).width; if (tw > c.width * 0.86) { px *= c.width * 0.86 / tw; x.font = '800 ' + px + 'px Ubuntu, "DejaVu Sans", "Arial Black", sans-serif'; }
    x.fillText(text, c.width / 2, c.height / 2 + px * 0.04);
    const t = this._t(o), m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({ map: new THREE.CanvasTexture(c) }));
    const back = new THREE.Mesh(new THREE.PlaneGeometry(w + 3 * t, h + 3 * t), flat(INK)); back.position.z = -0.004; m.add(back);
    const at = o.at || [0, 0, 0]; m.position.set(at[0], at[1], at[2]); if (o.rot) m.rotation.set(o.rot[0] * R, o.rot[1] * R, o.rot[2] * R); (o.parent || this.g).add(m); return m;
  };
  const roll = (wheel, dist) => { wheel.rotation.z = -dist / wheel.userData.R; };

  // ---- the cards: a puppet drawing on a flat card that turns to the camera about its feet, with a shadow on the ground ----
  const cache = new Map(), KEEP = 64;
  function texture(svg) {
    if (cache.has(svg)) { const p = cache.get(svg); cache.delete(svg); cache.set(svg, p); return p; }
    const p = new Promise((ok, bad) => {
      const img = new Image(); img.onload = () => { const t = new THREE.Texture(img); t.generateMipmaps = false; t.minFilter = t.magFilter = THREE.LinearFilter; t.needsUpdate = true; ok(t); };
      img.onerror = () => bad(new Error('a puppet drawing did not load')); img.src = 'data:image/svg+xml;charset=utf-8,' + encodeURIComponent(svg);
    });
    cache.set(svg, p);
    if (cache.size > KEEP) { const k = cache.keys().next().value, old = cache.get(k); cache.delete(k); old.then(t => t.dispose()); }
    return p;
  }
  const SIZES = [192, 256, 384, 512, 768, 1024, 1536, 2048, 3072];
  function Card(spec) {
    const V = Puppet.VIEW, u = Puppet.unit(spec); this.spec = spec; this.unit = u; this.size = V.w * u;
    const geo = new THREE.PlaneGeometry(V.w * u, V.h * u); geo.translate(0, (-V.y - V.h / 2) * u, 0);
    this.mesh = new THREE.Mesh(geo, new THREE.MeshBasicMaterial({ transparent: true, depthWrite: false, side: THREE.DoubleSide, alphaTest: 0.02 })); this.mesh.renderOrder = 2;
    this.blob = new THREE.Mesh(new THREE.CircleGeometry(1, 28), new THREE.MeshBasicMaterial({ color: 0x1a1520, transparent: true, opacity: 0.3, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -2, polygonOffsetUnits: -2 }));
    this.blob.rotation.x = -Math.PI / 2; this.blob.renderOrder = 1; this.mesh.visible = this.blob.visible = false; scene.add(this.mesh); scene.add(this.blob);
  }
  /* Put the card at a place with a drawing state. Returns a promise that ends when its picture is ready. */
  Card.prototype.show = function (st) {
    const m = this.mesh, x = st.x || 0, y = st.y || 0, z = st.z || 0; m.position.set(x, y, z); m.rotation.y = Math.atan2(camera.position.x - x, camera.position.z - z);
    const d = camera.position.distanceTo(m.position), px = this.size / (2 * d * Math.tan(camera.fov * R / 2)) * H, size = SIZES.find(s => s >= px * 1.2) || SIZES[SIZES.length - 1];
    const b = this.blob, w = (st.pose && /sit|drive/.test(st.pose._n || st.pose) ? 0.3 : 0.36) * (this.spec.scale || 1); b.position.set(x, (st.floor === undefined ? y : st.floor) + 0.015, z); b.scale.set(w, w * 0.62, 1);
    b.visible = st.shadow !== false; m.visible = true; if (st.tint !== undefined) m.material.color.set(st.tint); else m.material.color.set(0xffffff);
    const dr = Puppet.svg(this.spec, st, size); this.out = dr.out; this.headTop = dr.headTop;
    return texture(dr.svg).then(t => { if (m.material.map !== t) { m.material.map = t; m.material.needsUpdate = true; } });
  };
  Card.prototype.hide = function () { this.mesh.visible = this.blob.visible = false; };

  function useSet(group) { scene.background = group.userData.sky || new THREE.Color(0xf3ead8); }
  function render() { renderer.render(scene, camera); }
  return { init, Kit, Card, roll, useSet, render, toon, flat, W, H, INK, get scene() { return scene; }, get camera() { return camera; } };
})();
