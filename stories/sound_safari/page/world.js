"use strict";
/* Sound Safari: everything that is built out of 3D shapes. Islands, landmarks, the 27 characters and how they move.
   Loaded after three.js and before app.js. Nothing here knows about words, sound or progress. */
(function () {
const T = THREE;
const GEO = { sph: new T.SphereGeometry(1, 18, 14), cyl: new T.CylinderGeometry(1, 1, 1, 18), cone: new T.ConeGeometry(1, 1, 16), box: new T.BoxGeometry(1, 1, 1),
              tor: new T.TorusGeometry(1, .12, 8, 28), disc: new T.CylinderGeometry(1, 1, .08, 24), half: new T.SphereGeometry(1, 18, 10, 0, Math.PI * 2, 0, Math.PI / 2) };
const MATS = {};
function mat(c, o) { const k = c + (o ? JSON.stringify(o) : ""); return MATS[k] || (MATS[k] = new T.MeshLambertMaterial(Object.assign({ color: c }, o || {}))); }
/* one shape: parent, geometry name, colour, scale xyz, place xyz, turn xyz */
function P(par, g, c, sx, sy, sz, x, y, z, rx, ry, rz) {
  const m = new T.Mesh(GEO[g], typeof c === "number" ? mat(c) : c); m.scale.set(sx, sy, sz); m.position.set(x || 0, y || 0, z || 0); m.rotation.set(rx || 0, ry || 0, rz || 0); par.add(m); return m;
}
function G(par, x, y, z) { const g = new T.Group(); g.position.set(x || 0, y || 0, z || 0); if (par) par.add(g); return g; }
const DARK = 0x2a2422, WHITE = 0xffffff, PINK = 0xff9db0, GOLD = 0xf2c230;

/* ------------------------------------------------------------------ the characters
   One chubby body plan, shaped by a recipe per animal, plus a snake. Feet at y 0, facing +z. About 3 units tall. */
const KINDS = {
  penguin:  { body: 0x2f3f5f, belly: WHITE, ears: "none", snout: "beak", arms: "wing", feet: 0xff9f1c, extra: ["bandana"], idle: "pop" },
  bear:     { body: 0x9b6a3c, belly: 0xdcb98f, ears: "round", snout: "muzzle", tail: "ball", extra: ["bowtie"], fat: 1.15, idle: "bounce" },
  monkey:   { body: 0x8a5a3b, belly: 0xf1cfa5, face: 0xf1cfa5, ears: "side", snout: "muzzle", tail: "long", extra: ["mango"], size: .9, idle: "sway" },
  hippo:    { body: 0xa99bc4, belly: 0xcfc6e4, ears: "small", snout: "wide", extra: ["bighat"], fat: 1.25, idle: "laugh" },
  walrus:   { body: 0x9a7b63, belly: 0xcbb09a, ears: "none", snout: "wide", tusks: true, arms: "wing", tail: "ball", extra: ["scarf"], fat: 1.2, idle: "wobble" },
  owl:      { body: 0x8d6e53, belly: 0xecdcbd, ears: "tuft", snout: "beak", arms: "wing", feet: 0xf2a03d, bigEyes: true, extra: ["nightcap"], idle: "sleepy" },
  dino:     { body: 0x58b368, belly: 0xdaf2b4, ears: "none", snout: "long", tail: "cone", spikes: 0xff8c42, spots: 0x3f8f52, idle: "dance" },
  tiger:    { body: 0xff9f43, belly: 0xfff1d6, ears: "pointy", snout: "muzzle", tail: "long", stripes: 0x3b2a1a, extra: ["tutu"], size: .82, idle: "tiptoe" },
  cat:      { body: 0x8c8fa3, belly: 0xf4f4f4, ears: "pointy", snout: "muzzle", tail: "long", extra: ["crown", "cape"], idle: "sway" },
  goat:     { body: 0xf3efe6, belly: WHITE, ears: "floppy", snout: "muzzle", snoutColor: 0xf7c9b8, horns: 0x8f6f45, beard: true, tail: "ball", extra: ["bell"], idle: "giggle" },
  fox:      { body: 0xf07b3f, belly: WHITE, ears: "pointy", snout: "long", tail: "bushy", tailTip: WHITE, extra: ["fishhat"], idle: "flick" },
  yak:      { body: 0xd9a441, belly: 0xedcf82, ears: "floppy", snout: "wide", horns: 0xfff3d1, shaggy: 0xb9862b, tail: "ball", extra: ["yoyo"], fat: 1.15, idle: "bounce" },
  panda:    { body: WHITE, belly: WHITE, limbs: DARK, ears: "round", earColor: DARK, snout: "muzzle", patches: true, tail: "ball", extra: ["gong"], idle: "sway" },
  snake:    { body: 0x4fc38a, belly: 0xf4e285, snake: true, extra: ["nightcap"], idle: "sleepy" },
  zebra:    { body: WHITE, belly: WHITE, ears: "pointy", snout: "long", snoutColor: 0x444444, stripes: DARK, mohawk: DARK, tail: "tuft", extra: ["goggles"], idle: "zoom" },
  lion:     { body: 0xe9b44c, belly: 0xf7e2ad, ears: "round", snout: "muzzle", mane: 0xb5651d, tail: "tuft", extra: ["lollipop"], idle: "sway" },
  raccoon:  { body: 0x8d8d99, belly: 0xdedee6, ears: "pointy", snout: "long", mask: true, tail: "ringed", extra: ["helmet"], idle: "zoom" },
  sheep:    { body: 0xfafafa, belly: 0xfafafa, face: 0x5a4a4a, limbs: 0x5a4a4a, wool: true, ears: "floppy", snout: "muzzle", snoutColor: 0x6b5a5a, tail: "ball", extra: ["shell"], idle: "shy" },
  chipmunk: { body: 0xc58b5a, belly: 0xfff1d6, ears: "small", snout: "muzzle", cheeks: true, stripes: 0x5a3a22, tail: "bushy", teeth: true, size: .85, idle: "sneeze" },
  giraffe:  { body: 0xf5c542, belly: 0xfbe9a8, neck: 1.25, ears: "floppy", horns: 0x9a6a2a, knobs: true, spots: 0xb5651d, snout: "long", tail: "tuft", extra: ["jars"], size: .88, idle: "bounce" },
  beaver:   { body: 0x8b5e3c, belly: 0xcda070, ears: "small", snout: "muzzle", teeth: true, tail: "flat", extra: ["vest"], idle: "zoom" },
  sloth:    { body: 0xa89078, belly: 0xdccbb5, face: 0xf1e3cf, ears: "none", snout: "muzzle", patches: 0x6b5443, longArms: true, extra: ["glasses"], idle: "think" },
  goose:    { body: WHITE, belly: 0xf3f3f3, neck: .7, ears: "none", snout: "bill", arms: "wing", feet: 0xff9f1c, extra: ["bonnet"], idle: "sway" },
  squirrel: { body: 0xb5651d, belly: 0xfff1d6, ears: "pointy", snout: "muzzle", tail: "bushy", tailBig: true, extra: ["scarf"], size: .9, idle: "spin" },
  flamingo: { body: 0xff8fb1, belly: 0xffb9cd, neck: .95, legs: 1.15, ears: "none", snout: "beakdown", arms: "wing", feet: 0x4f9de0, size: .8, idle: "flop" },
  frog:     { body: 0x5cb85c, belly: 0xdaf2b4, ears: "none", snout: "smile", eyesTop: true, extra: ["crown", "drum"], fat: 1.1, idle: "bounce" },
  turtle:   { body: 0x7fb069, belly: 0xe6d690, ears: "none", snout: "smile", shell: 0x8e5bb5, extra: ["glasses"], idle: "slow" }
};

function head(k, par, y) {
  const h = G(par, 0, y, 0), fc = k.face || k.body, rig = { eyes: [] };
  P(h, "sph", fc === k.body ? k.body : k.body, .78, .74, .74);
  if (k.face) P(h, "sph", k.face, .62, .58, .3, 0, -.04, .5);
  const ey = k.eyesTop ? .62 : .14, ex = k.eyesTop ? .36 : .29, ez = k.eyesTop ? .25 : .64, er = k.bigEyes ? .27 : k.eyesTop ? .26 : .19;
  if (k.eyesTop) { P(h, "sph", k.body, .33, .33, .33, -ex, ey - .05, ez - .12); P(h, "sph", k.body, .33, .33, .33, ex, ey - .05, ez - .12); }
  if (k.mask) { P(h, "sph", DARK, .3, .22, .14, -ex, ey, ez - .1); P(h, "sph", DARK, .3, .22, .14, ex, ey, ez - .1); }
  if (k.patches) { const c = k.patches === true ? DARK : k.patches; P(h, "sph", c, .24, .3, .14, -ex - .02, ey - .03, ez - .1, 0, 0, .35); P(h, "sph", c, .24, .3, .14, ex + .02, ey - .03, ez - .1, 0, 0, -.35); }
  for (const s of [-1, 1]) {
    const e = G(h, s * ex, ey, ez); P(e, "sph", WHITE, er, er, er * .7); P(e, "sph", DARK, er * .52, er * .52, er * .4, 0, 0, er * .5); P(e, "sph", WHITE, er * .16, er * .16, er * .1, er * .2, er * .22, er * .82); rig.eyes.push(e);
  }
  const sc = k.snoutColor || k.belly; let my = -.34, mz = .7, mw = .15;
  if (k.snout === "muzzle") { P(h, "sph", sc, .34, .26, .26, 0, -.18, .6); P(h, "sph", DARK, .1, .075, .07, 0, -.06, .86); my = -.3; mz = .8; }
  else if (k.snout === "long") { P(h, "sph", sc, .3, .25, .48, 0, -.16, .72); P(h, "sph", DARK, .1, .08, .08, 0, -.08, 1.17); my = -.3; mz = 1.0; }
  else if (k.snout === "wide") { P(h, "sph", sc, .56, .36, .4, 0, -.24, .52); P(h, "sph", DARK, .06, .05, .04, -.2, -.1, .9); P(h, "sph", DARK, .06, .05, .04, .2, -.1, .9); my = -.42; mz = .86; mw = .2; }
  else if (k.snout === "beak") { P(h, "cone", 0xff9f1c, .2, .42, .2, 0, -.1, .86, Math.PI / 2); my = 9; }
  else if (k.snout === "bill") { P(h, "sph", 0xff9f1c, .26, .1, .4, 0, -.12, .9); my = 9; }
  else if (k.snout === "beakdown") { P(h, "cone", 0xfff1d6, .2, .4, .2, 0, -.12, .8, Math.PI / 2 + .5); P(h, "cone", DARK, .13, .26, .13, 0, -.3, 1.02, Math.PI / 2 + 1.0); my = 9; }
  else if (k.snout === "smile") { my = -.24; mz = .7; mw = .26; }
  rig.mouth = P(h, "sph", 0x5a1f2a, mw, .06, .05, 0, my, mz); rig.mouthW = mw;
  if (k.cheeks) { P(h, "sph", k.belly, .3, .27, .26, -.5, -.2, .42); P(h, "sph", k.belly, .3, .27, .26, .5, -.2, .42); }
  else if (k.snout !== "beak" && k.snout !== "bill" && k.snout !== "beakdown") { P(h, "sph", PINK, .12, .08, .05, -.5, -.12, .52); P(h, "sph", PINK, .12, .08, .05, .5, -.12, .52); }
  if (k.teeth) P(h, "box", WHITE, .14, .13, .05, 0, -.42, .8);
  if (k.tusks) { P(h, "cone", WHITE, .08, .5, .08, -.22, -.62, .72, Math.PI); P(h, "cone", WHITE, .08, .5, .08, .22, -.62, .72, Math.PI); }
  if (k.beard) P(h, "cone", k.belly, .13, .34, .13, 0, -.78, .42, Math.PI);
  const ec = k.earColor || k.body;
  if (k.ears === "round") for (const s of [-1, 1]) { P(h, "sph", ec, .27, .27, .14, s * .56, .6, 0); if (!k.earColor) P(h, "sph", k.belly, .15, .15, .08, s * .56, .6, .09); }
  if (k.ears === "side") for (const s of [-1, 1]) { P(h, "sph", ec, .28, .28, .12, s * .8, .08, 0); P(h, "sph", k.belly, .17, .17, .08, s * .8, .08, .07); }
  if (k.ears === "small") for (const s of [-1, 1]) P(h, "sph", ec, .15, .16, .1, s * .5, .64, 0);
  if (k.ears === "pointy") for (const s of [-1, 1]) { P(h, "cone", ec, .24, .5, .16, s * .44, .78, 0, 0, 0, -s * .22); P(h, "cone", PINK, .12, .28, .08, s * .44, .74, .08, 0, 0, -s * .22); }
  if (k.ears === "floppy") for (const s of [-1, 1]) P(h, "sph", k.limbs || ec, .15, .36, .1, s * .82, .12, 0, 0, 0, s * .5);
  if (k.ears === "tuft") for (const s of [-1, 1]) P(h, "cone", ec, .16, .4, .12, s * .46, .78, 0, 0, 0, -s * .5);
  if (k.horns) for (const s of [-1, 1]) { if (k.knobs) { P(h, "cyl", k.body, .06, .32, .06, s * .24, .86, 0); P(h, "sph", k.horns, .1, .1, .1, s * .24, 1.04, 0); } else P(h, "cone", k.horns, .14, .62, .14, s * .36, .98, 0, 0, 0, -s * .45); }
  if (k.mane) for (let i = 0; i < 11; i++) { const a = i / 11 * Math.PI * 2; P(h, "sph", k.mane, .34, .34, .3, Math.cos(a) * .82, Math.sin(a) * .8 + .02, -.2); }
  if (k.mohawk) for (let i = 0; i < 4; i++) P(h, "box", k.mohawk, .1, .3, .2, 0, .78 - i * .12, -.1 - i * .24, -i * .35);
  if (k.wool) for (let i = 0; i < 7; i++) { const a = i / 7 * Math.PI * 2; P(h, "sph", WHITE, .3, .28, .3, Math.cos(a) * .42, .62 + (i % 2) * .08, Math.sin(a) * .36 - .12); }
  if (k.shaggy) for (let i = 0; i < 5; i++) P(h, "sph", k.shaggy, .2, .3, .16, (i - 2) * .2, .6, .5, .5);
  if (k.spikes) for (let i = 0; i < 3; i++) P(h, "cone", k.spikes, .14, .36, .14, 0, .82 - i * .1, .25 - i * .32, -.3 - i * .35);
  if (k.stripes && !k.cheeks) for (let i = 0; i < 3; i++) P(h, "box", k.stripes, .07, .26 - Math.abs(i - 1) * .06, .08, (i - 1) * .2, .52, .5, -.5);
  rig.h = h; return rig;
}

function extras(k, rig, body, by, R) {
  const h = rig.head, ex = k.extra || [];
  for (const e of ex) {
    if (e === "bandana") { P(h, "half", 0xe0403a, .8, .62, .78, 0, .22, 0); P(h, "sph", 0xe0403a, .14, .14, .14, .66, .28, -.3); P(h, "sph", WHITE, .06, .06, .03, -.2, .62, .5); P(h, "sph", WHITE, .06, .06, .03, .25, .55, .56); }
    if (e === "bowtie") { P(body, "cone", 0x3f7fe0, .18, .34, .1, -.2, by + 1.72, R * .78, 0, 0, -Math.PI / 2); P(body, "cone", 0x3f7fe0, .18, .34, .1, .2, by + 1.72, R * .78, 0, 0, Math.PI / 2); P(body, "sph", 0x2b5fd9, .09, .09, .09, 0, by + 1.72, R * .8); }
    if (e === "bighat") { const g = G(h, 0, .62, 0); P(g, "disc", 0xf7d046, 1.25, 1, 1.25); P(g, "cyl", 0xf7d046, .58, .6, .58, 0, .3, 0); P(g, "cyl", 0xe0403a, .6, .14, .6, 0, .12, 0); P(g, "sph", 0xff7eb6, .16, .16, .16, .5, .28, .3); rig.hat = g; }
    if (e === "scarf") { P(body, "tor", 0xe0403a, .56, .56, 1.6, 0, by + 1.75, 0, Math.PI / 2); P(body, "box", 0xe0403a, .2, .6, .08, .34, by + 1.4, R * .75, 0, 0, .15); P(body, "box", GOLD, .2, .1, .09, .37, by + 1.2, R * .75, 0, 0, .15); }
    if (e === "nightcap") { const g = G(h, 0, .5, 0); g.rotation.z = -.35; P(g, "cone", 0x5b7be0, .56, 1.0, .56, 0, .42, 0); P(g, "tor", WHITE, .52, .52, 1.4, 0, -.02, 0, Math.PI / 2); P(g, "sph", WHITE, .15, .15, .15, 0, .94, 0); rig.hat = g; }
    if (e === "crown") { const g = G(h, 0, k.eyesTop ? .95 : .72, 0); P(g, "cyl", GOLD, .4, .2, .4); for (let i = 0; i < 6; i++) { const a = i / 6 * Math.PI * 2; P(g, "cone", GOLD, .09, .26, .09, Math.cos(a) * .34, .2, Math.sin(a) * .34); } P(g, "sph", 0xe0403a, .07, .07, .05, 0, 0, .4); rig.hat = g; }
    if (e === "cape") P(body, "box", 0xb0303a, 1.5, 1.7, .08, 0, by + .95, -R * .85, .14);
    if (e === "bell") { P(body, "tor", 0x4caf50, .5, .5, 1.2, 0, by + 1.72, 0, Math.PI / 2); P(body, "sph", GOLD, .14, .14, .14, 0, by + 1.55, R * .7); }
    if (e === "fishhat") { const g = G(h, 0, .5, 0); P(g, "cyl", 0x6b8e4e, .62, .36, .62, 0, .18, 0); P(g, "disc", 0x6b8e4e, .95, 1, .95); P(g, "sph", 0xff7b6b, .07, .07, .07, .5, .22, .34); rig.hat = g; }
    if (e === "goggles") { for (const s of [-1, 1]) P(h, "tor", 0xe0403a, .25, .25, 1.3, s * .29, .14, .72); P(h, "tor", DARK, .77, .77, .7, 0, .14, 0, Math.PI / 2); }
    if (e === "helmet") { P(h, "half", 0xe0403a, .86, .8, .84, 0, .1, -.04); P(h, "box", WHITE, .16, .06, 1.2, 0, .9, -.04); P(h, "box", DARK, .9, .14, .1, 0, .2, .74); }
    if (e === "glasses") { for (const s of [-1, 1]) P(h, "tor", DARK, .24, .24, 1.2, s * .29, .14, .76); P(h, "box", DARK, .14, .04, .04, 0, .16, .8); }
    if (e === "bonnet") { P(h, "half", 0xa8c8f0, .8, .62, .8, 0, .3, -.14, -.3); P(h, "tor", WHITE, .74, .74, 1.6, 0, .34, -.1, Math.PI / 2 - .3); P(h, "sph", 0xff8fc7, .13, .1, .08, -.16, .8, .3); P(h, "sph", 0xff8fc7, .13, .1, .08, .16, .8, .3); }
    if (e === "tutu") P(body, "cone", 0xff8fc7, R * 1.55, .5, R * 1.5, 0, by + .62, 0);
    if (e === "vest") { P(body, "sph", 0xff8c42, R * 1.03, .78, R * .92, 0, by + 1.1, -.03); P(body, "box", 0xf7d046, .1, .9, .06, -.2, by + 1.1, R * .9); P(body, "box", 0xf7d046, .1, .9, .06, .2, by + 1.1, R * .9); }
    const hand = rig.armR.children[0] ? rig.armR : null;
    if (e === "mango" && hand) P(hand, "sph", 0xffb000, .22, .27, .2, 0, -.95, .12);
    if (e === "yoyo" && hand) { P(hand, "cyl", WHITE, .012, .6, .012, 0, -1.2, .1); rig.toy = P(hand, "disc", 0xe0403a, .2, 2, .2, 0, -1.5, .1, Math.PI / 2); }
    if (e === "lollipop" && hand) { P(hand, "cyl", WHITE, .03, .6, .03, 0, -1.0, .2, .6); P(hand, "sph", 0xff5fa2, .26, .26, .1, 0, -1.3, .42); P(hand, "tor", WHITE, .15, .15, .5, 0, -1.3, .5); }
    if (e === "shell" && hand) { P(hand, "sph", 0xffc9de, .24, .2, .14, 0, -.95, .14); P(hand, "sph", 0xffe9f2, .1, .08, .08, 0, -.95, .26); }
    if (e === "gong") { const g = G(body, -R - .75, by + 1.0, .2); P(g, "cyl", 0x7a5230, .05, 1.9, .05, -.5, 0, 0); P(g, "cyl", 0x7a5230, .05, 1.9, .05, .5, 0, 0); P(g, "cyl", 0x7a5230, .05, 1.1, .05, 0, .95, 0, 0, 0, Math.PI / 2); rig.toy = P(g, "disc", GOLD, .4, 1, .4, 0, .3, 0, Math.PI / 2); }
    if (e === "drum") { const g = G(body, 0, by + .75, R + .25); P(g, "cyl", 0xe0403a, .42, .4, .42); P(g, "disc", 0xfff1d6, .43, 1, .43, 0, .21, 0); P(g, "tor", GOLD, .43, .43, .5, 0, .2, 0, Math.PI / 2); }
    if (e === "jars") { rig.jars = []; [0xe0403a, 0x8e5bb5, 0x4caf50].forEach((c, i) => rig.jars.push(P(body, "sph", c, .16, .19, .16, (i - 1) * .7, by + 3.6, .7))); rig.jarY = by + (k.neck || 0) + 3.5; }
  }
}

function buildMascot(kind) {
  const k = KINDS[kind] || KINDS.bear, root = new T.Group(), body = G(root), rig = { root, body, kind, k, act: null, talking: false, seed: Math.random() * 10 };
  const fat = k.fat || 1, R = .92 * fat, lc = k.limbs || k.body;
  if (k.snake) {
    [[1.05, .3, .28, k.body], [.85, .78, .26, k.belly], [.62, 1.22, .24, k.body]].forEach(([r, y, tb, c]) => { const t = P(body, "tor", c, r, r, tb / .12, 0, y, 0, Math.PI / 2); t.scale.z = tb / .12; });
    P(body, "cyl", k.body, .26, 1.0, .26, 0, 1.85, .2, .2); P(body, "cone", k.body, .2, .7, .2, 1.1, .3, .7, 0, 0, -Math.PI / 2);
    const hr = head({ body: k.body, belly: k.belly, ears: "none", snout: "smile" }, body, 2.6); hr.h.position.z = .32; rig.head = hr.h; rig.eyes = hr.eyes; rig.mouth = hr.mouth; rig.mouthW = hr.mouthW;
    P(rig.head, "box", 0xe0403a, .05, .02, .3, 0, -.28, .86);
    for (let i = 0; i < 3; i++) P(body, "tor", k.belly, .27, .27, .9, 0, 1.6 + i * .25, .14 + i * .05, Math.PI / 2 + .2);
    rig.armL = G(body); rig.armR = G(body); rig.tail = G(body); rig.headY = 2.6; extras(k, rig, body, 0, R); root.scale.setScalar(1.05); rig.size = 1.05; rig.top = 3.9; return rig;
  }
  const by = k.legs || 0, neck = k.neck || 0;
  rig.torso = P(body, "sph", k.body, R, 1.05, R * .9, 0, by + 1.0, 0);
  if (k.belly !== k.body || k.wool) P(body, "sph", k.belly, R * .7, .78, R * .5, 0, by + .92, R * .5);
  if (k.wool) for (let i = 0; i < 16; i++) { const a = i / 16 * Math.PI * 2, r2 = i % 2; P(body, "sph", WHITE, .42, .4, .42, Math.cos(a) * R * .8, by + .7 + r2 * .7, Math.sin(a) * R * .72); }
  if (k.shaggy) for (let i = 0; i < 12; i++) { const a = i / 12 * Math.PI * 2; P(body, "sph", k.shaggy, .26, .5, .26, Math.cos(a) * R * .9, by + .7, Math.sin(a) * R * .82); }
  if (k.stripes) for (let i = 0; i < 3; i++) { const yy = by + .6 + i * .38, rr = R * Math.sqrt(Math.max(.1, 1 - Math.pow((yy - by - 1.0) / 1.05, 2))) * 1.0; for (const s of [-1, 1]) P(body, "box", k.stripes, .1, .1, rr * 1.1, s * rr * .93, yy, -.1, 0, 0, s * .2); P(body, "box", k.stripes, rr * 1.2, .1, .1, 0, yy, -rr * .86); }
  if (k.spots) for (let i = 0; i < 9; i++) { const a = 1.2 + i * .52, yy = by + .5 + (i % 3) * .45, rr = R * Math.sqrt(Math.max(.1, 1 - Math.pow((yy - by - 1.0) / 1.05, 2))); P(body, "sph", k.spots, .14, .14, .06, Math.cos(a) * rr * .97, yy, Math.sin(a) * rr * .87, 0, -a + Math.PI / 2, 0); }
  if (k.shell) { P(body, "sph", k.shell, R * 1.32, 1.22, R * .8, 0, by + 1.05, -.42); for (let i = 0; i < 5; i++) { const a = i / 5 * Math.PI * 2; P(body, "sph", 0xc9a5e6, .2, .2, .08, Math.cos(a) * .55, by + 1.1 + Math.sin(a) * .5, -1.1); } }
  if (k.spikes) for (let i = 0; i < 4; i++) P(body, "cone", k.spikes, .16, .4, .16, 0, by + 1.9 - i * .42, -R * (.5 + i * .14), -1.0);
  if (neck) { P(body, "cyl", k.body, .26, neck + .5, .26, 0, by + 1.9 + neck / 2, .05); if (k.spots) for (let i = 0; i < 3; i++) P(body, "sph", k.spots, .12, .14, .05, (i % 2 ? .1 : -.1), by + 2.0 + i * .38, .3); }
  const hy = by + 2.3 + neck; const hr = head(k, body, hy); rig.head = hr.h; rig.eyes = hr.eyes; rig.mouth = hr.mouth; rig.mouthW = hr.mouthW; rig.headY = hy;
  for (const s of [-1, 1]) {
    const a = G(body, s * (R * .93), by + 1.5, .05); a.rotation.z = s * .3;
    if (k.arms === "wing") P(a, "sph", lc, .13, .58, .4, 0, -.5, 0); else { P(a, "sph", lc, .22, k.longArms ? .72 : .5, .22, 0, k.longArms ? -.62 : -.42, 0); P(a, "sph", k.limbs ? lc : k.belly, .16, .16, .16, 0, k.longArms ? -1.25 : -.86, .04); }
    if (s < 0) rig.armL = a; else rig.armR = a;
    if (by) P(body, "cyl", 0xff9db0, .06, by + .2, .06, s * .3, by / 2 + .15, 0);
    P(body, "sph", k.feet || lc, .3, .16, .44, s * (by ? .3 : .42), .15, .22);
  }
  const tl = G(body, 0, by + .7, -R * .82); rig.tail = tl;
  if (k.tail === "ball") P(tl, "sph", k.limbs || k.belly, .22, .22, .22);
  if (k.tail === "long") for (let i = 0; i < 6; i++) P(tl, "sph", i === 5 && k.stripes ? k.stripes : k.body, .13, .13, .13, 0, i * i * .06, -.15 - i * .17);
  if (k.tail === "tuft") { P(tl, "cyl", k.body, .05, .9, .05, 0, .2, -.35, -1.0); P(tl, "sph", k.mane || k.mohawk || k.spots || DARK, .17, .22, .17, 0, .45, -.75); }
  if (k.tail === "bushy") { const b = k.tailBig ? 1.3 : 1; P(tl, "sph", k.body, .42 * b, .8 * b, .42 * b, .75, .7 * b, -.3, -.35, 0, -.35); P(tl, "sph", k.tailTip || k.belly, .3 * b, .34 * b, .3 * b, 1.02, 1.4 * b, -.5); }
  if (k.tail === "cone") P(tl, "cone", k.body, .42, 1.5, .42, 0, -.1, -.7, -Math.PI / 2 - .25);
  if (k.tail === "flat") { P(tl, "sph", 0x4a3323, .45, .09, .75, 0, -.42, -.6); }
  if (k.tail === "ringed") for (let i = 0; i < 5; i++) P(tl, "sph", i % 2 ? DARK : k.body, .26 - i * .02, .24, .24, 0, i * .22, -.2 - i * .3);
  extras(k, rig, body, by, R);
  rig.size = (k.size || 1) * 1.0; root.scale.setScalar(rig.size); rig.top = (hy + 1.3) * rig.size; return rig;
}

/* Move one character. t seconds, calm = reduced motion. Actions: cheer, dance, nod, peek, sneeze, wave, think. */
function act(rig, name, dur) { rig.act = { name, t0: -1, dur: dur || { cheer: 1.6, dance: 2.4, nod: 1.0, peek: 2.2, sneeze: 1.3, wave: 1.6, quirk: 2.2 }[name] || 1.5 }; }
function quirkOf(rig) { return ({ pop: "cheer", bounce: "cheer", laugh: "laugh", sleepy: "nodoff", sneeze: "sneeze", shy: "peek", giggle: "laugh", spin: "spin", zoom: "spin", dance: "dance", tiptoe: "tiptoe", wobble: "wobble", flop: "wobble", think: "think", slow: "nod", sway: "dance", flick: "dance" })[rig.k.idle] || "dance"; }
function animate(rig, t, calm) {
  const b = rig.body, h = rig.head, s = rig.seed, idle = rig.k.idle; let a = rig.act;
  if (a && a.t0 < 0) a.t0 = t; if (a && t - a.t0 > a.dur) a = rig.act = null;
  let y = 0, rz = 0, ry = 0, sq = 1, hx = 0, hz = 0, hyaw = 0, al = .3, ar = .3, alx = 0, arx = 0, hatY = 0, blink = (t + s) % 3.7 < .13 ? .1 : 1, hide = 0;
  if (!calm) {
    sq = 1 + Math.sin(t * 2.1 + s) * .025; hz = Math.sin(t * .9 + s) * .06;
    if (idle === "sleepy" || idle === "slow" || idle === "think") { hx = .14 + Math.sin(t * .7 + s) * .12; blink = (t + s) % 5 < 1.6 ? .12 : 1; rz = Math.sin(t * .6) * .03; }
    else if (idle === "pop" || idle === "bounce" || idle === "tiptoe") y = Math.abs(Math.sin(t * (idle === "tiptoe" ? 5 : 2.6) + s)) * (idle === "tiptoe" ? .06 : .12);
    else if (idle === "wobble" || idle === "flop") rz = Math.sin(t * 1.8 + s) * .09;
    else if (idle === "giggle" || idle === "laugh") { const g = (t + s) % 4 < 1.2 ? 1 : 0; y = g * Math.abs(Math.sin(t * 14)) * .05; hatY = g * Math.abs(Math.sin(t * 7)) * .12; }
    else if (idle === "shy") { hyaw = Math.sin(t * .8 + s) * .3; hx = .1; }
    else if (idle === "sneeze") { const g = (t + s) % 6; if (g < .6) hx = -.3 * (g / .6); else if (g < .8) { hx = .45; y = .08; } }
    else rz = Math.sin(t * 1.3 + s) * .04;
    if (rig.tail) rig.tail.rotation.y = Math.sin(t * (idle === "flick" ? 6 : 3) + s) * .35;
    if (rig.jars) rig.jars.forEach((j, i) => { const p = t * 2.2 + i * 2.09; j.position.y = rig.jarY + Math.abs(Math.sin(p)) * .8; j.position.x = Math.cos(p) * 1.0; });
    if (rig.toy) rig.toy.rotation.z = t * 3;
  }
  if (a) {
    const p = (t - a.t0) / a.dur, e = Math.sin(p * Math.PI), n = a.name;
    if (n === "cheer") { y = calm ? 0 : Math.abs(Math.sin(p * Math.PI * 3)) * .7; al = ar = 2.6 * e + .3; ry = calm ? 0 : p * Math.PI * 2; blink = 1; }
    else if (n === "dance" || n === "wobble") { rz = calm ? 0 : Math.sin(p * Math.PI * 6) * .22; y = calm ? 0 : Math.abs(Math.sin(p * Math.PI * 6)) * .18; al = .3 + e * 1.4 * (Math.sin(p * 20) > 0 ? 1 : .3); ar = .3 + e * 1.4 * (Math.sin(p * 20) > 0 ? .3 : 1); }
    else if (n === "spin") { ry = calm ? 0 : p * Math.PI * 4; al = ar = 1.3 * e + .3; }
    else if (n === "nod") { hx = Math.sin(p * Math.PI * 4) * .28 * e; ar = .3 + e * 1.6; }
    else if (n === "peek") { hide = calm ? 0 : Math.sin(Math.min(1, p * 1.6) * Math.PI); hyaw = .3 * e; al = ar = .3 + e * 1.0; alx = arx = -1.3 * e; }
    else if (n === "sneeze") { if (p < .5) hx = -.5 * (p / .5); else if (p < .65) { hx = .6; y = calm ? 0 : .25; } else hx = .6 * (1 - p) / .35; alx = arx = -1.2 * e; }
    else if (n === "wave") { ar = 2.4; arx = 0; rig.armR.rotation.x = 0; ar += Math.sin(p * Math.PI * 8) * .35; }
    else if (n === "laugh") { y = calm ? 0 : Math.abs(Math.sin(p * 40)) * .08; hx = -.2 * e; hatY = Math.abs(Math.sin(p * 20)) * .25 * e; al = ar = .3 + e * .6; }
    else if (n === "nodoff") { hx = .5 * e; blink = .1; }
    else if (n === "tiptoe") { y = .12 * e; rz = Math.sin(p * Math.PI * 8) * .05; al = ar = .3 + e * 1.2; }
    else if (n === "think") { hz = .25 * e; ar = .3 + e * 2.0; arx = -.8 * e; }
  }
  if (rig.talking) { hx += Math.sin(t * 9) * .05; }
  b.position.y = y - hide * 1.2; b.rotation.z = rz; b.rotation.y = ry; b.scale.set(1 / Math.sqrt(sq), sq * (1 - hide * .25), 1 / Math.sqrt(sq));
  h.rotation.set(hx, hyaw, hz); rig.armL.rotation.z = -al; rig.armR.rotation.z = ar; rig.armL.rotation.x = alx; rig.armR.rotation.x = arx;
  rig.eyes.forEach(e => e.scale.y = blink); if (rig.hat) rig.hat.position.y = (rig.hat.userData.y0 === undefined ? (rig.hat.userData.y0 = rig.hat.position.y) : rig.hat.userData.y0) + hatY;
  rig.mouth.scale.y = rig.talking ? .05 + Math.abs(Math.sin(t * 11)) * .09 : .05;
}

/* ------------------------------------------------------------------ islands */
function shade(hex, f) { const c = new T.Color(hex); return c.lerp(new T.Color(f > 0 ? 0xffffff : 0x000000), Math.abs(f)).getHex(); }
const LAND = {
  lighthouse(g, c) { P(g, "cyl", WHITE, .55, 3.2, .55, 0, 1.6, 0); P(g, "cyl", 0xe0403a, .57, .6, .57, 0, 1.0, 0); P(g, "cyl", 0xe0403a, .57, .6, .57, 0, 2.3, 0); P(g, "cyl", DARK, .7, .12, .7, 0, 3.25, 0); const l = P(g, "sph", new T.MeshBasicMaterial({ color: 0xfff3a0 }), .36, .36, .36, 0, 3.6, 0); P(g, "cone", 0xe0403a, .6, .6, .6, 0, 4.2, 0); return { light: l }; },
  hut(g, c) { P(g, "cyl", 0xe9c98f, 1.1, 1.3, 1.1, 0, .65, 0); P(g, "cone", 0xb5651d, 1.5, 1.2, 1.5, 0, 1.9, 0); P(g, "box", 0x7a5230, .5, .8, .1, 0, .4, 1.08); },
  palms(g, c) { for (const [x, z, hgt] of [[0, 0, 3.2], [1.3, .5, 2.4]]) { P(g, "cyl", 0x9a6a3a, .16, hgt, .16, x, hgt / 2, z, 0, 0, x ? -.12 : .1); for (let i = 0; i < 6; i++) { const a = i / 6 * Math.PI * 2; P(g, "sph", 0x3fa35a, .9, .1, .3, x + Math.cos(a) * .7 + (x ? .18 : -.16), hgt, z + Math.sin(a) * .7, 0, -a, -.35); } P(g, "sph", 0x7a5230, .16, .16, .16, x + (x ? .3 : -.05), hgt - .15, z + .15); } },
  tent(g, c) { P(g, "cone", c, 1.5, 2.2, 1.5, 0, 1.1, 0); P(g, "cone", WHITE, .5, .75, .5, 0, 2.05, 0); P(g, "box", DARK, .5, .9, .1, 0, .45, 1.15, -.55); P(g, "cyl", 0x7a5230, .03, .7, .03, 0, 2.7, 0); P(g, "box", 0xe0403a, .4, .25, .03, .2, 2.9, 0); },
  windmill(g, c) { P(g, "cyl", 0xf4ead2, .6, 2.6, .8, 0, 1.3, 0); P(g, "cone", 0xb0303a, .8, .8, .8, 0, 3.0, 0); const w = G(g, 0, 2.5, .8); for (let i = 0; i < 4; i++) { const b = G(w); b.rotation.z = i * Math.PI / 2; P(b, "box", WHITE, .28, 1.5, .05, 0, .8, 0); } P(w, "sph", DARK, .12, .12, .12); return { spin: w }; },
  tower(g, c) { P(g, "cyl", 0xcfd3dc, .7, 3.0, .7, 0, 1.5, 0); P(g, "cyl", 0xb9bec9, .9, .4, .9, 0, 3.1, 0); P(g, "cone", c, .95, 1.1, .95, 0, 3.85, 0); P(g, "box", DARK, .3, .45, .1, 0, 2.1, .68); },
  volcano(g, c) { P(g, "cone", 0x8f8a80, 2.0, 2.6, 2.0, 0, 1.3, 0); P(g, "cone", WHITE, .78, 1.0, .78, 0, 2.12, 0); for (const [x, z] of [[1.9, .6], [-1.7, .9]]) { P(g, "cyl", 0x7a5230, .1, .6, .1, x, .3, z); P(g, "cone", 0x2f8f4f, .5, 1.2, .5, x, 1.1, z); } },
  castle(g, c) { P(g, "box", 0xd9d3c4, 2.2, 1.5, 1.4, 0, .75, 0); for (const x of [-1.2, 1.2]) { P(g, "cyl", 0xe6e0d0, .45, 2.4, .45, x, 1.2, 0); P(g, "cone", c, .6, .9, .6, x, 2.85, 0); } P(g, "box", 0x7a5230, .6, .9, .1, 0, .45, .72); for (let i = 0; i < 4; i++) P(g, "box", 0xd9d3c4, .3, .3, .3, -.75 + i * .5, 1.65, .5); },
  mushroom(g, c) { P(g, "cyl", 0xfff1d6, .5, 1.6, .5, 0, .8, 0); P(g, "half", c, 1.6, 1.2, 1.6, 0, 1.5, 0); for (let i = 0; i < 6; i++) { const a = i * 1.05; P(g, "sph", WHITE, .2, .1, .2, Math.cos(a) * 1.0, 2.2 - (i % 2) * .15, Math.sin(a) * 1.0); } P(g, "box", 0x7a5230, .3, .5, .1, 0, .3, .5); }
};
const FLOWER = [0xff5fa2, 0xffd23f, 0xffffff, 0xff8c42, 0xb388ff, 0x4fc3f7];

function buildIsland(sound) {
  const g = new T.Group(), col = new T.Color(sound.color).getHex(), out = { group: g, flowers: [], lanterns: [], gates: {} };
  P(g, "cyl", 0xf1dfa9, 7.2, .7, 7.2, 0, -.2, 0); P(g, "cyl", 0xe6cf8f, 7.6, .3, 7.6, 0, -.45, 0);
  P(g, "cyl", shade(new T.Color(0x7ccf6b).lerp(new T.Color(col), .28).getHex(), 0), 5.9, .5, 5.9, 0, .25, 0);
  P(g, "cyl", shade(col, .35), 2.5, .5, 2.5, 0, .7, .4); P(g, "cyl", shade(col, .55), 2.1, .1, 2.1, 0, .97, .4);                                                       // the character's mat
  const lm = G(g, -3.4, .5, -2.6); out.land = (LAND[sound.landmark] || LAND.hut)(lm, col) || {}; lm.scale.setScalar(1.15);
  const p2 = G(g, 3.9, .5, -2.9); LAND.palms(p2, col); p2.scale.setScalar(.8);
  P(g, "sph", 0x9aa0a6, .6, .4, .5, 5.6, .2, 3.2); P(g, "sph", 0xb0b6bc, .35, .25, .3, 6.2, .15, 2.6);
  for (let i = 0; i < 22; i++) {                                                                                   // flowers, hidden until earned
    const a = -.5 + i / 22 * (Math.PI + 1.0) + Math.PI, r = 4.1 + (i * 7 % 5) * .32, f = G(g, Math.cos(a) * r * (i % 2 ? 1 : .86), .5, -Math.sin(a) * r * .9 * (i % 3 ? -1 : 1));
    if (Math.abs(f.position.x) < 2.6 && f.position.z > 0) f.position.x += f.position.x < 0 ? -2.6 : 2.6;
    P(f, "cyl", 0x2f8f4f, .04, .6, .04, 0, .3, 0); P(f, "sph", FLOWER[i % 6], .2, .12, .2, 0, .62, 0); P(f, "sph", 0xffd23f, .09, .1, .09, 0, .68, 0); f.visible = false; f.scale.setScalar(.01); out.flowers.push(f);
  }
  for (let i = 0; i < 8; i++) {                                                                                    // lanterns round the shore
    const a = Math.PI - .35 + i / 7 * (Math.PI + .7), x = Math.cos(a) * 6.5, z = Math.sin(a) * 6.5; P(g, "cyl", 0x7a5230, .06, 1.3, .06, x, .75, z);
    out.lanterns.push(P(g, "sph", new T.MeshLambertMaterial({ color: 0xb9b3a4, emissive: 0x000000 }), .22, .26, .22, x, 1.5, z));
  }
  out.rainbow = G(g, 0, .2, -5.2); [0xff5a5a, 0xffd23f, 0x4fc3f7].forEach((c, i) => { const t = new T.Mesh(new T.TorusGeometry(5.6 - i * .42, .2, 8, 30, Math.PI), mat(c)); out.rainbow.add(t); }); out.rainbow.visible = false;
  [["I", -3.6], ["M", 0], ["F", 3.6]].forEach(([p, x], i) => {                                                    // three gates: start, middle, end
    const gt = G(g, x * 1.12, .5, 5.2), c = [0x4caf50, 0xffb300, 0xe0403a][i]; P(gt, "cyl", c, .12, 1.5, .12, -.6, .75, 0); P(gt, "cyl", c, .12, 1.5, .12, .6, .75, 0);
    const arch = new T.Mesh(new T.TorusGeometry(.6, .12, 8, 16, Math.PI), mat(c)); arch.position.y = 1.5; gt.add(arch);
    for (let j = 0; j < 3; j++) P(gt, j === i ? "sph" : "tor", j === i ? WHITE : WHITE, j === i ? .13 : .1, j === i ? .13 : .1, j === i ? .13 : .6, (j - 1) * .34, 2.35, 0);
    gt.scale.setScalar(.66); out.gates[p] = gt;
  });
  const who = buildMascot(sound.who.kind); who.root.position.set(0, 1.0, .4); g.add(who.root); out.who = who;
  return out;
}

function buildBoat() {
  const g = new T.Group(); P(g, "sph", 0xb5651d, .9, .4, 1.7, 0, .15, 0); P(g, "box", 0xe9c98f, 1.2, .1, 2.2, 0, .32, 0); P(g, "cyl", 0x7a5230, .06, 2.4, .06, 0, 1.5, 0);
  const sail = new T.Mesh(new T.ConeGeometry(1.1, 1.9, 3), mat(WHITE)); sail.position.set(0, 1.7, .25); sail.scale.x = .12; g.add(sail); g.scale.setScalar(.85); P(g, "box", 0xe0403a, .4, .22, .03, .2, 2.8, 0); return g;
}
function buildCloud() { const g = new T.Group(), m = new T.MeshBasicMaterial({ color: 0xffffff }); for (const [x, y, s] of [[0, 0, 1.6], [1.6, .2, 1.2], [-1.5, .1, 1.1], [.6, .7, 1.0]]) P(g, "sph", m, s * 1.3, s * .8, s, x, y, 0); return g; }

window.WORLD = { P, G, mat, GEO, buildMascot, buildIsland, buildBoat, buildCloud, animate, act, quirkOf, KINDS };
})();
