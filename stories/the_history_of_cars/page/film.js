/* The History of Cars: a puppet cartoon (.claude/skills/puppet-stage). Cast, sets and shots; the words are in script.json and
   every time here is a line id from it. Facts and sources: ../research.md. The cast are original generic figures, not likenesses;
   no maker's badge is drawn anywhere. */
(function () {
  // ------------------------------------------------------------------ the cast
  const cast = {
    max: { name: 'Max', role: 'the host, a mechanic of today', skin: '#e9b98a', head: 'round', hat: { type: 'cap', color: '#e4572e' }, hair: { style: 'short', color: '#4a3526' },
      outfit: { type: 'overalls', top: '#f6d55c', bottom: '#3f5d8a', shoes: '#5b3a29' }, prop: 'wrench' },
    officer: { name: 'The army engineer', role: 'France, 1769', skin: '#f0cfae', head: 'wide', hat: { type: 'tricorne', color: '#2b2d42', band: '#d9a441' }, hair: { style: 'wig', color: '#f1ece0' },
      face: { brows: true, brow: '#8d99ae' }, outfit: { type: 'coat', top: '#2f5d9b', bottom: '#f1ece0', accent: '#d9a441', shirt: '#f6efd9', shoes: '#1f1b24' } },
    inventor: { name: 'The inventor', role: 'Germany, 1886', skin: '#f2c9a0', head: 'box', hat: { type: 'bowler', color: '#3b3a45', band: '#22212b' }, hair: { style: 'short', color: '#5b4636' },
      face: { moustache: '#5b4636', beard: '#5b4636' }, outfit: { type: 'vest', top: '#f6efd9', vest: '#6b4a3a', bottom: '#4a4a5a', accent: '#c8452f', shoes: '#2b2230' }, prop: 'paper' },
    traveller: { name: 'The traveller', role: 'the long drive, 1888', skin: '#f6d3b3', head: 'round', hat: { type: 'sunhat', color: '#f3e3b3', band: '#b5466b' }, hair: { style: 'bun', color: '#7a4a2b' },
      face: { cheeks: true }, outfit: { type: 'dress', top: '#7b4f9d', accent: '#f6efd9', legs: '#3a2f2a', shoes: '#2b2230' } },
    worker: { name: 'The line worker', role: 'a car factory, 1913', skin: '#c68e5f', head: 'box', hat: { type: 'flatcap', color: '#6b705c' }, hair: { style: 'short', color: '#2b2230' },
      face: { brows: true }, outfit: { type: 'shirt', top: '#b7c9d6', bottom: '#5b4a3a', accent: '#3a2f2a', shoes: '#2b2230' }, prop: 'stopwatch' },
    driver: { name: 'The driver', role: 'today', skin: '#8d5a3b', head: 'round', hair: { style: 'curly', color: '#2b2230' }, face: { glasses: true },
      outfit: { type: 'hoodie', top: '#2a9d8f', bottom: '#33415c', shoes: '#f2f2f2' }, prop: 'plug' },
  };

  // ------------------------------------------------------------------ the props: cars of four eras, from simple shapes
  const done = (c, W, x0, seat, more) => { c.g.userData = Object.assign({ wheels: W, x0, seat }, more); return c.g; };
  /* The steam wagon of 1769: timber frame, one fat front wheel, the boiler hung out in front. Front reaches x + 3.22. */
  function fardier(K, at) {
    const c = K.group({ at }), W = [], oak = 0x9a6b3f, iron = 0x4a4a52, copper = 0xc9783a;
    for (const z of [0.8, -0.8]) W.push(c.wheel(0.8, 0.14, { at: [-1.3, 0.8, z], spokes: 10, rim: oak, tire: iron, tube: 0.06 }));
    W.push(c.wheel(0.62, 0.3, { at: [1.55, 0.62, 0], spokes: 8, rim: oak, tire: iron, tube: 0.07 }));
    for (const z of [0.45, -0.45]) c.box(4.2, 0.16, 0.14, oak, { at: [-0.1, 0.95, z] });
    c.box(2.2, 0.06, 1.1, 0xb98654, { at: [-0.95, 1.11, 0] }); c.box(0.1, 0.1, 1.7, iron, { at: [-1.3, 0.75, 0] });
    c.box(0.5, 0.55, 0.5, iron, { at: [1.55, 1.05, 0] }); for (const z of [0.2, -0.2]) c.cyl(0.1, 0.5, 0xd9a441, { at: [1.55, 1.6, z] });
    for (const z of [0.25, -0.25]) c.box(1.0, 0.1, 0.1, iron, { at: [2.0, 1.0, z] });
    c.cyl(0.45, 0.3, iron, { at: [2.5, 0.12, 0] }); c.ball(0.72, copper, { at: [2.5, 1.08, 0], scale: [1, 1.05, 1] }); c.cyl(0.36, 0.12, 0xa85f2a, { at: [2.5, 1.78, 0] });
    c.cyl(0.09, 0.6, iron, { at: [2.5, 1.88, 0] }); c.torus(0.73, 0.03, 0xd9a441, { at: [2.5, 1.08, 0], rot: [90, 0, 0], ink: 0.008 });
    c.box(0.5, 0.1, 1.0, 0x6b3b2a, { at: [0.45, 1.4, 0] }); c.box(0.08, 0.4, 1.0, 0x6b3b2a, { at: [0.18, 1.45, 0] }); for (const z of [0.4, -0.4]) c.box(0.07, 0.4, 0.07, oak, { at: [0.45, 1.03, z] });
    c.box(0.06, 0.55, 0.06, iron, { at: [1.05, 1.03, 0] }); c.box(0.06, 0.06, 0.7, iron, { at: [1.05, 1.58, 0] });
    return done(c, W, at[0], [0.5, 1.24, 0], { chimney: [2.5, 2.5, 0] });
  }
  /* The three-wheeled motor carriage of 1886: wire wheels, a bench, a tiller, the engine and its flat flywheel at the back. */
  function motorwagen(K, at) {
    const c = K.group({ at }), W = [], dark = 0x2f4a3c, brass = 0xd9a441, leather = 0x6b3b2a, red = 0x9c3b2b;
    for (const z of [0.62, -0.62]) W.push(c.wheel(0.58, 0.07, { at: [-0.55, 0.58, z], spokes: 12, rim: red, tire: 0x3a3a40, tube: 0.035, hub: brass }));
    W.push(c.wheel(0.36, 0.07, { at: [1.15, 0.36, 0], spokes: 10, rim: red, tire: 0x3a3a40, tube: 0.035, hub: brass }));
    for (const z of [0.36, -0.36]) c.box(1.9, 0.06, 0.06, dark, { at: [0.1, 0.55, z] });
    c.box(0.06, 0.06, 1.3, dark, { at: [-0.55, 0.55, 0] }); c.box(0.75, 0.05, 0.05, dark, { at: [0.85, 0.5, 0], rot: [0, 0, -14] });
    for (const z of [0.1, -0.1]) c.box(0.05, 0.62, 0.05, dark, { at: [1.15, 0.36, z] });
    c.box(0.9, 0.04, 0.8, 0xb98654, { at: [0.45, 0.61, 0] }); c.box(0.55, 0.1, 1.0, leather, { at: [-0.2, 0.98, 0] }); c.box(0.08, 0.42, 1.0, leather, { at: [-0.5, 1.04, 0] });
    for (const [x, z] of [[0.0, 0.42], [0.0, -0.42], [-0.45, 0.42], [-0.45, -0.42]]) c.box(0.05, 0.4, 0.05, dark, { at: [x, 0.6, z] });
    const fly = c.cyl(0.4, 0.05, brass, { at: [-1.0, 0.44, 0] }); c.box(0.7, 0.05, 0.06, dark, { at: [0, 0.045, 0], parent: fly, ink: 0.006 });
    c.cyl(0.12, 0.5, 0x6a6f7a, { at: [-0.95, 0.74, 0], axis: 'x' }); c.box(0.26, 0.24, 0.26, brass, { at: [-0.8, 0.86, -0.3] });
    c.cyl(0.02, 0.72, dark, { at: [0.55, 0.63, 0.12] }); c.box(0.3, 0.04, 0.04, brass, { at: [0.55, 1.35, 0.12] });
    return done(c, W, at[0], [-0.12, 0.83, 0.02], { fly });
  }
  /* The black touring car of the assembly line, in three stages: chassis; bonnet, radiator and body; seats, screen and roof. */
  function touring(K, at) {
    const c = K.group({ at }), W = [], blk = 0x2a2a33, brass = 0xd9a441, wood = 0xd9b98a, s0 = c.group(), s1 = c.group(), s2 = c.group();
    for (const [x, z] of [[1.25, 0.72], [1.25, -0.72], [-1.25, 0.72], [-1.25, -0.72]]) W.push(s0.wheel(0.4, 0.09, { at: [x, 0.4, z], spokes: 12, rim: wood, tire: 0x3a3a40, tube: 0.05 }));
    s0.box(3.3, 0.08, 0.5, blk, { at: [0, 0.42, 0] }); for (const x of [1.25, -1.25]) s0.box(0.07, 0.07, 1.5, blk, { at: [x, 0.37, 0] }); s0.box(0.5, 0.36, 0.42, 0x6a6f7a, { at: [0.95, 0.5, 0] });
    s1.box(0.95, 0.5, 0.72, blk, { at: [0.95, 0.52, 0] }); s1.box(0.09, 0.62, 0.76, brass, { at: [1.47, 0.5, 0] }); s1.box(1.75, 0.55, 1.15, blk, { at: [-0.45, 0.52, 0] });
    for (const z of [0.78, -0.78]) { s1.box(0.95, 0.05, 0.3, blk, { at: [1.25, 0.86, z] }); s1.box(0.95, 0.05, 0.3, blk, { at: [-1.25, 0.86, z] }); s1.box(1.6, 0.05, 0.28, blk, { at: [0, 0.5, z] }); }
    for (const z of [0.5, -0.5]) s1.cyl(0.11, 0.14, brass, { at: [1.5, 0.95, z], axis: 'x' });
    for (const x of [-0.3, -1.2]) s2.box(0.12, 0.42, 1.05, 0x6b3b2a, { at: [x, 1.07, 0] });
    for (const z of [0.56, -0.56]) { s2.box(0.05, 1.1, 0.05, blk, { at: [0.45, 1.07, z] }); s2.box(0.05, 1.12, 0.05, blk, { at: [-1.3, 1.07, z] }); }
    s2.box(0.05, 0.05, 1.17, blk, { at: [0.45, 2.15, 0] }); s2.box(2.0, 0.07, 1.22, blk, { at: [-0.45, 2.19, 0] }); s2.torus(0.17, 0.022, blk, { at: [0.22, 1.32, 0.3], rot: [0, 90, 0] });
    return done(c, W, at[0], [0.02, 0.82, 0], { stages: [s0.g, s1.g, s2.g] });
  }
  /* An electric runabout of about 1900: a carriage with a battery box where the horse is not. */
  function runabout(K, at) {
    const c = K.group({ at }), W = [], body = 0x7a2e3a, brass = 0xd9a441;
    for (const [x, z] of [[0.85, 0.62], [0.85, -0.62], [-0.85, 0.62], [-0.85, -0.62]]) W.push(c.wheel(0.42, 0.07, { at: [x, 0.42, z], spokes: 12, rim: 0xe6d6b4, tire: 0x3a3a40, tube: 0.035, hub: brass }));
    c.box(2.0, 0.42, 1.0, body, { at: [0, 0.48, 0] }); c.box(0.08, 0.55, 1.0, body, { at: [1.0, 0.7, 0], rot: [0, 0, -14] });
    c.box(0.6, 0.12, 1.0, 0x3a2f2a, { at: [-0.35, 0.9, 0] }); c.box(0.1, 0.5, 1.0, 0x3a2f2a, { at: [-0.68, 0.95, 0] });
    c.cyl(0.02, 0.5, 0x2a2a33, { at: [0.35, 0.9, 0.15] }); c.box(0.32, 0.04, 0.04, brass, { at: [0.35, 1.4, 0.15] });
    for (const z of [0.42, -0.42]) c.cyl(0.09, 0.12, brass, { at: [1.12, 0.85, z], axis: 'x' });
    return done(c, W, at[0], [-0.28, 0.76, 0.02]);
  }
  /* A car of today (battery or not: the shape is the same; the colour and the smoke tell them apart). */
  function modern(K, at, color) {
    const c = K.group({ at }), W = [], glass = 0x9fd0e0;
    for (const [x, z] of [[1.3, 0.8], [1.3, -0.8], [-1.3, 0.8], [-1.3, -0.8]]) W.push(c.wheel(0.36, 0.22, { at: [x, 0.36, z], spokes: 0, rim: 0xc9ced6, tire: 0x2b2a33, hub: 0x8a8f99, tube: 0.1 }));
    c.box(3.7, 0.62, 1.7, color, { at: [0, 0.28, 0] }); for (const x of [1.85, -1.85]) c.cyl(0.31, 1.7, color, { at: [x, 0.59, 0], axis: 'z' });
    c.box(2.4, 0.5, 1.55, glass, { at: [-0.2, 0.9, 0] }); c.box(2.3, 0.07, 1.5, color, { at: [-0.2, 1.4, 0] }); c.box(0.1, 0.5, 1.57, color, { at: [-0.25, 0.9, 0] });
    for (const z of [0.55, -0.55]) { c.box(0.06, 0.12, 0.4, 0xfff3b0, { at: [2.14, 0.6, z], flat: true, ink: 0.01 }); c.box(0.06, 0.12, 0.4, 0xd7263d, { at: [-2.14, 0.6, z], flat: true, ink: 0.01 }); }
    return done(c, W, at[0], [0.1, 0.62, 0]);
  }
  const drive = (car, x) => { car.position.x = x; for (const w of car.userData.wheels) Stage.roll(w, x - car.userData.x0); };
  /* The wall of the legend coming down: q seconds after the wagon meets it. Later shots in the yard call it with a large q, so the wall stays down. */
  const tumble = (bricks, q0) => { const q = Math.min(q0, 1.5); for (const b of bricks) { const i = b.userData.i, r = (i * 37 % 11) / 11, vy = 1.5 + 3 * r; b.position.x += (1.2 + 2.6 * ((i * 53 % 7) / 7)) * q; b.position.y = Math.max(0.15, b.position.y + vy * q - 4.9 * q * q); b.position.z += (r - 0.5) * 1.6 * q; b.rotation.z = -3 * r * Math.min(q, 1.2); b.rotation.x = 2 * (r - 0.4) * Math.min(q, 1.2); } };
  const ride = (s, id, car, st) => { const q = car.userData.seat; return s.actor(id, Object.assign({ x: car.position.x + q[0], y: car.position.y + q[1], z: car.position.z + q[2], ride: true, shadow: false, pose: 'drive' }, st)); };
  /* Puffs of smoke or steam rising from a point: where each ball is depends only on the time. */
  const smoke = (list, t, at, o) => { o = o || {}; const n = o.n || list.length; for (let i = 0; i < n; i++) { const m = list[i + (o.skip || 0)]; if (!m) break; const a = ((t * (o.rate || 0.5) + i / n) % 1 + 1) % 1, r = (o.size || 0.22) * (0.5 + 1.4 * a);
    m.visible = true; m.position.set(at[0] + (o.drift || 0.5) * a + 0.12 * Math.sin(i * 5 + a * 6), at[1] + (o.rise || 1.8) * a, at[2] + 0.1 * Math.cos(i * 3)); m.scale.set(r, r, r); } };
  const puffs = (K, n, color) => { const L = []; for (let i = 0; i < n; i++) { const m = K.ball(1, color, { flat: true, ink: 0.06, shadow: false }); m.visible = false; L.push(m); } return L; };
  const tree = (K, x, z, h, c) => { K.cyl(0.26, h, 0x7a5a3a, { at: [x, 0, z] }); K.ball(h * 0.75, c || 0x5fa55a, { at: [x, h + h * 0.45, z] }); K.ball(h * 0.5, c || 0x5fa55a, { at: [x + h * 0.55, h + h * 0.15, z + 0.2] }); };

  // ------------------------------------------------------------------ the sets
  const sets = {
    /* A country road in 1888 (and 1900). The road runs along x; cars drive at z 0.7, people walk at z 2.2. The pharmacy is at x 22. */
    road: {
      view: { pos: [19, 2.5, 16], look: [19.5, 1.9, 0] }, mark: [17.2, 2.2],
      build(K) {
        K.sky('#9fd8f5', '#fdebc8'); K.light({ sun: [8, 12, 9], reach: 30 }); K.ground(0xa6cf6e);
        K.box(120, 0.01, 3.8, 0xd8bf94, { at: [0, 0, 1.0], ink: 0, shadow: false });
        for (let x = -40; x <= 17; x += 1.5) K.box(0.16, 1.1, 0.1, 0x8a6a45, { at: [x, 0, -1.5] }); K.box(57.4, 0.12, 0.06, 0x8a6a45, { at: [-11.5, 0.72, -1.46] });
        [[-30, -6, 2.3], [-24, -8, 1.9], [-19, -5, 2.4], [-11, -7, 2.0], [-6, -5.5, 2.5], [1.5, -7, 2.1], [8, -5.2, 2.4], [14, -8, 2.0], [29, -6, 2.4], [34, -8, 2]].forEach(([x, z, h], i) => tree(K, x, z, h, i % 2 ? 0x6bb06a : 0x5fa55a));
        for (const [x, r, c] of [[-38, 20, 0x93c46f], [-8, 26, 0x8fc072], [28, 22, 0x93c46f], [58, 24, 0x8fc072]]) K.ball(r, c, { at: [x, -r * 0.55, -60], scale: [1.6, 1, 0.5], ink: 0.12, shadow: false });
        for (const [x, y, k] of [[-26, 15, 1], [-9, 18, 1.3], [9, 14, 0.9], [30, 17, 1.2]]) { K.ball(2.2 * k, 0xffffff, { at: [x, y, -50], scale: [2, 0.55, 0.4], flat: true, ink: 0.1 }); K.ball(1.6 * k, 0xffffff, { at: [x + 2.6 * k, y + 0.5, -50], scale: [1.6, 0.6, 0.4], flat: true, ink: 0.1 }); }
        const post = K.group({ at: [11.2, 0, -0.95] }); post.cyl(0.07, 2.0, 0x7a5a3a, { at: [0, 0, 0] }); K.sign('NACH PFORZHEIM', 2.7, 0.42, { at: [0.6, 1.85, 0.14], bg: '#f6efd9', parent: post.g });
        // the pharmacy: a door about twice a person, a window of bottles, its sign
        const ph = K.group({ at: [22, 0, -4] });
        ph.box(6.6, 4.4, 4, 0xf1e3c4, { at: [0, 0, 0] }); ph.box(7.2, 0.35, 4.6, 0xb5533c, { at: [0, 4.4, 0] }); ph.box(5.2, 0.7, 3.4, 0xb5533c, { at: [0, 4.75, 0] }); ph.box(6.7, 0.5, 4.1, 0xc9b78f, { at: [0, 0, 0] });
        ph.box(1.4, 3.0, 0.12, 0x4f7a5b, { at: [-1.6, 0, 2.0] }); ph.box(1.6, 0.16, 0.2, 0x3a5a44, { at: [-1.6, 3.0, 2.0] }); ph.ball(0.08, 0xd9a441, { at: [-1.1, 1.45, 2.1] });
        ph.box(2.3, 1.7, 0.1, 0x6b4a2b, { at: [1.3, 1.2, 2.0] }); ph.box(2.0, 1.4, 0.06, 0xcfeaf2, { at: [1.3, 1.35, 2.04], flat: true, ink: 0 });
        [0x9fd3c7, 0xc8452f, 0xf6d55c, 0x7b4f9d, 0x9fd3c7].forEach((c, i) => { ph.cyl(0.11, 0.42, c, { at: [0.55 + i * 0.38, 1.38, 2.1], ink: 0.012 }); ph.cyl(0.05, 0.14, 0x8a5a2b, { at: [0.55 + i * 0.38, 1.8, 2.1], ink: 0.01 }); });
        K.sign('APOTHEKE', 3.8, 0.75, { at: [0.1, 3.72, 2.03], parent: ph.g, bg: '#2f5d4a', fg: '#f6efd9' });
        const car = motorwagen(K, [0, 0, 0.7]), ev = runabout(K, [-20, 0, 1.7]), t = touring(K, [-24, 0, -0.1]); ev.visible = t.visible = false;
        return { car, runabout: ev, touring: t, post: post.g, puffs: puffs(K, 5, 0xe9e4da) };
      },
    },
    /* The arsenal yard, 1769: a stone wall with a gate, a cannon, and a brick wall the wagon is said to have met. */
    yard: {
      view: { pos: [0.5, 2.6, 17], look: [0.5, 1.8, 0] }, mark: [4.6, 1.8],
      build(K) {
        K.sky('#f3e2bd', '#f9d7a2'); K.light({ sun: [-7, 12, 9], reach: 24, warm: 0xffd9a0 }); K.ground(0xd3c4a2);
        K.box(60, 5, 0.8, 0xb9a988, { at: [0, 0, -6.5] }); K.box(60, 0.35, 1.1, 0x9c8c6c, { at: [0, 5, -6.5] }); for (let x = -28; x <= 28; x += 2.4) K.box(1.1, 0.6, 0.8, 0xb9a988, { at: [x, 5.35, -6.5] });
        K.box(3.2, 3.4, 0.2, 0x4a3a2c, { at: [-6, 0, -6.05] }); K.cyl(1.6, 0.2, 0x4a3a2c, { at: [-6, 3.4, -6.05], axis: 'z' });
        for (const x of [-17, 14]) { K.cyl(1.9, 7.5, 0xc2b291, { at: [x, 0, -6.6] }); K.cone(2.3, 2.6, 0x5d6b7a, { at: [x, 7.5, -6.6] }); }
        for (const [x, z] of [[-10.5, -4.6], [-9.5, -4.9], [-10, -3.8]]) { K.cyl(0.42, 0.95, 0x9a6b3f, { at: [x, 0, z] }); K.cyl(0.44, 0.08, 0x4a4a52, { at: [x, 0.3, z], ink: 0.008 }); }
        const cn = K.group({ at: [8.6, 0, -3.6] }); for (const z of [0.6, -0.6]) cn.wheel(0.55, 0.12, { at: [0, 0.55, z], spokes: 8, rim: 0x9a6b3f, tire: 0x4a4a52 });
        cn.box(1.5, 0.22, 0.8, 0x7a5a3a, { at: [-0.3, 0.5, 0] }); cn.cyl(0.21, 2.1, 0x3d4048, { at: [0.3, 0.95, 0], axis: 'x', r2: 0.15, rot: [0, 0, 10] });
        for (const [x, y, z] of [[1.7, 0.16, 0.2], [2.05, 0.16, 0.2], [1.88, 0.16, -0.1], [1.88, 0.42, 0.1]]) cn.ball(0.16, 0x3d4048, { at: [x, y, z], ink: 0.012 });
        const bricks = []; for (let r = 0; r < 5; r++) for (let i = 0; i < 6; i++) { const m = K.box(0.32, 0.3, 0.6, (r + i) % 2 ? 0xb5533c : 0xc4654a, { at: [6.3, r * 0.3, -1.45 + i * 0.6 + (r % 2 ? 0.15 : 0)], ink: 0.012 }); m.userData.i = r * 6 + i; bricks.push(m); }
        return { wagon: fardier(K, [-1, 0, 0.3]), bricks, puffs: puffs(K, 6, 0xf4efe6) };
      },
    },
    /* The workshop, 1886: a bench, a tool board, a window, and the three-wheeler in the middle of the floor. */
    workshop: {
      view: { pos: [0, 2.4, 15.5], look: [0, 1.7, 0] }, mark: [3.4, 1.4],
      build(K) {
        K.sky('#e8d9b8'); K.light({ sun: [5, 11, 10], reach: 16, amb: 0.7, power: 0.5 }); K.ground(0xb88a5c);
        K.box(19, 5.5, 0.3, 0xe6d6b4, { at: [0, 0, -4.2] }); K.box(19, 1.1, 0.08, 0xa87c52, { at: [0, 0, -4.0] }); for (const x of [-9.4, 9.4]) K.box(0.3, 5.5, 9.5, 0xdccba6, { at: [x, 0, 0.4] });
        K.box(2.6, 2.1, 0.12, 0x7a5a3a, { at: [-4.6, 1.6, -4.0] }); K.box(2.2, 1.7, 0.06, 0xbfe6f5, { at: [-4.6, 1.8, -3.95], flat: true, ink: 0 }); K.box(0.08, 1.7, 0.1, 0x7a5a3a, { at: [-4.6, 1.8, -3.93], ink: 0 }); K.box(2.2, 0.08, 0.1, 0x7a5a3a, { at: [-4.6, 2.6, -3.93], ink: 0 });
        K.box(3.2, 1.6, 0.08, 0x9a7a55, { at: [4.4, 1.9, -4.0] });
        [[3.3, 2.5, 0.12, 0.8], [3.8, 2.6, 0.5, 0.14], [4.5, 2.4, 0.1, 0.9], [5.0, 2.7, 0.45, 0.12], [5.5, 2.4, 0.14, 0.7]].forEach(([x, y, w, h]) => K.box(w, h, 0.06, 0x4a4a52, { at: [x, y, -3.93], ink: 0.012 }));
        K.box(3.4, 0.14, 1.2, 0x8a5a2b, { at: [4.6, 1.0, -3.0] }); for (const [x, z] of [[3.1, -2.5], [6.1, -2.5], [3.1, -3.5], [6.1, -3.5]]) K.box(0.14, 1.0, 0.14, 0x7a4a2b, { at: [x, 0, z] });
        K.box(0.4, 0.32, 0.3, 0x4a4a52, { at: [3.6, 1.14, -2.8] }); K.cyl(0.16, 0.4, 0xc8452f, { at: [5.6, 1.14, -3.0] });
        K.cyl(0.02, 1.6, 0x2a2a33, { at: [-0.5, 3.9, -1.2], ink: 0.008 }); K.cone(0.55, 0.4, 0x3f5d4a, { at: [-0.5, 3.5, -1.2] }); K.ball(0.14, 0xfff3b0, { at: [-0.5, 3.5, -1.2], flat: true });
        K.box(1.2, 1.0, 1.0, 0xc9a36b, { at: [-7, 0, -3] }); K.cyl(0.45, 1.1, 0x9a6b3f, { at: [-5.6, 0, -3.1] });
        const sale = K.group({ at: [3.6, 0, 1.2] }); sale.box(0.08, 1.2, 0.08, 0x7a5a3a, { at: [0, 0, 0] }); K.sign('FOR SALE', 1.7, 0.62, { at: [0, 1.5, 0.06], parent: sale.g, bg: '#fffaf0', fg: '#c8452f' }); sale.g.visible = false;
        return { car: motorwagen(K, [0.2, 0, 0.2]), sale: sale.g };
      },
    },
    /* The factory, 1913: a moving line along x (z -1.1 to 1.1, 0.3 high), tall windows, a wall clock. */
    factory: {
      view: { pos: [0, 3.2, 18.5], look: [0, 2.0, 0] }, mark: [5.5, 2.2],
      build(K) {
        K.sky('#d9d2c4'); K.light({ sun: [5, 12, 10], reach: 26, warm: 0xfff0d2, amb: 0.68, power: 0.52 }); K.ground(0xbdb7a8);
        K.box(60, 7.5, 0.4, 0xa9634a, { at: [0, 0, -5.6] }); K.box(60, 1.0, 0.1, 0x8a4f3b, { at: [0, 0, -5.38] });
        for (let x = -27; x <= 27; x += 6) { K.box(2.4, 3.4, 0.08, 0x5f666f, { at: [x, 2.2, -5.38] }); K.box(2.1, 3.1, 0.06, 0xe3f2f7, { at: [x, 2.35, -5.34], flat: true, ink: 0 }); K.box(0.07, 3.1, 0.08, 0x5f666f, { at: [x, 2.35, -5.32], ink: 0 }); for (const y of [3.3, 4.3]) K.box(2.1, 0.07, 0.08, 0x5f666f, { at: [x, y, -5.32], ink: 0 }); }
        for (let x = -24; x <= 24; x += 6) { if (x) K.box(0.45, 7.5, 0.45, 0x5f666f, { at: [x, 0, -5.1] }); K.cyl(0.015, 1.3, 0x2a2a33, { at: [x + 3, 6.2, -1.5], ink: 0.006 }); K.cone(0.5, 0.35, 0x3f5d4a, { at: [x + 3, 5.85, -1.5] }); }
        K.box(60, 0.28, 2.3, 0x6f757d, { at: [0, 0, 0] }); for (const z of [1.2, -1.2]) K.box(60, 0.1, 0.1, 0xd9a441, { at: [0, 0.28, z], ink: 0.01 });
        const slats = []; for (let i = 0; i < 28; i++) slats.push(K.box(0.14, 0.03, 2.1, 0x3d4048, { at: [0, 0.28, 0], ink: 0 }));
        const ck = K.group({ at: [0, 5.0, -5.3] }); ck.cyl(0.95, 0.14, 0x3a2f2a, { at: [0, 0, 0], axis: 'z' }); ck.cyl(0.82, 0.16, 0xfaf3df, { at: [0, 0, 0.02], axis: 'z', ink: 0 });
        for (let i = 0; i < 12; i++) ck.box(0.05, 0.14, 0.02, 0x2a2a33, { at: [0.7 * Math.sin(i * Math.PI / 6), 0.7 * Math.cos(i * Math.PI / 6) - 0.07, 0.11], rot: [0, 0, -i * 30], ink: 0 });
        const hand = (len, w) => { const g = ck.group({ at: [0, 0, 0.13] }); g.box(w, len, 0.03, 0x2a2a33, { at: [0, 0, 0], ink: 0 }); return g.g; }, minute = hand(0.68, 0.06), hour = hand(0.45, 0.09);
        ck.cyl(0.07, 0.06, 0xc8452f, { at: [0, 0, 0.16], axis: 'z', ink: 0 });
        for (const [x, n] of [[-13, 4], [-11.6, 3]]) for (let i = 0; i < n; i++) K.torus(0.34, 0.08, 0x3a3a40, { at: [x, 0.1 + i * 0.2, 3.2], rot: [90, 0, 0] });
        K.box(1.3, 0.9, 1.0, 0xc9a36b, { at: [13.5, 0, 3.0] }); K.box(1.0, 0.7, 0.9, 0xc9a36b, { at: [13.6, 0.9, 3.0] });
        const cars = []; for (let i = 0; i < 4; i++) cars.push(touring(K, [0, 0.3, 0]));
        return { cars, slats, minute, hour };
      },
    },
    /* A street of today: the road along x (lanes at z 1.2 and -1.2), a pavement in front (people at z 3.6), a charging post. */
    street: {
      view: { pos: [2.5, 2.6, 16], look: [2.5, 1.8, 0] }, mark: [6.4, 3.6],
      build(K) {
        K.sky('#bfe3f7', '#f4f1e6'); K.light({ sun: [7, 13, 9], reach: 30 }); K.ground(0xd2cdc2);
        K.box(140, 0.01, 5.2, 0x666a75, { at: [0, 0, 0], ink: 0, shadow: false }); for (let x = -60; x <= 60; x += 3) K.box(1.3, 0.012, 0.14, 0xf2efe6, { at: [x, 0, 0], ink: 0, shadow: false });
        for (const z of [2.7, -2.7]) K.box(140, 0.1, 0.22, 0xb5b0a5, { at: [0, 0, z], ink: 0.01 });
        const cols = [0xe8b9a0, 0xa8c8d8, 0xf0dca0, 0xc9d8b0, 0xd9b8d0, 0xa8c8d8, 0xe8b9a0, 0xf0dca0, 0xc9d8b0];
        for (let i = 0; i < 9; i++) { const x = -34 + i * 8.5, h = 7 + (i * 5 % 4) * 1.6, w = 7.6; K.box(w, h, 5, cols[i], { at: [x, 0, -8.5] }); K.box(w + 0.3, 0.3, 5.3, 0x6f757d, { at: [x, h, -8.5] });
          for (let r = 0; r < Math.floor((h - 2.6) / 1.7); r++) for (let c = 0; c < 3; c++) K.box(1.3, 1.0, 0.06, 0xe9f6fb, { at: [x - 2.3 + c * 2.3, 3.2 + r * 1.7, -5.98], flat: true, ink: 0.02 });
          K.box(1.5, 2.6, 0.08, 0x6b4a3a, { at: [x - 2.3, 0, -5.98] }); K.box(3.4, 1.7, 0.08, 0xe9f6fb, { at: [x + 1.3, 0.8, -5.98], flat: true, ink: 0.02 }); }
        for (const x of [-21, -8.5, 4, 17, 30]) { K.cyl(0.16, 2.2, 0x7a5a3a, { at: [x, 0, -3.9] }); K.ball(1.3, 0x6bb06a, { at: [x, 3.2, -3.9] }); }
        const post = K.group({ at: [4.3, 0, 3.0] }); post.box(0.5, 1.75, 0.34, 0xf2f2f2, { at: [0, 0, 0] }); post.box(0.52, 0.2, 0.36, 0x2a9d8f, { at: [0, 1.75, 0] }); K.sign('EV', 0.34, 0.26, { at: [0, 1.38, 0.18], parent: post.g, bg: '#2a9d8f', fg: '#ffffff', ink: 0.008 });
        const ev = modern(K, [1.4, 0, 1.25], 0x2a9d8f), gas = [modern(K, [-4, 0, 1.25], 0xc8452f), modern(K, [2.5, 0, 1.25], 0x8d99ae), modern(K, [-1, 0, -1.25], 0xf6d55c)]; gas.forEach(g => { g.visible = false; });
        const old = [fardier(K, [-8.6, 0, 1.0]), motorwagen(K, [-3.3, 0, 1.2]), touring(K, [1.1, 0, 1.2])]; old.forEach(g => { g.visible = false; });
        const my = K.group({ at: [13.2, 0, 1.3] }); my.ball(1, 0xcfc4ea, { at: [0, 0.5, 0], scale: [2.05, 0.72, 0.95] }); my.ball(1, 0xcfc4ea, { at: [-0.25, 1.0, 0], scale: [1.15, 0.62, 0.86] }); my.box(4.3, 0.16, 2.0, 0xb9acd9, { at: [0, 0, 0] }); K.sign('?', 0.8, 0.8, { at: [0, 0.75, 1.02], parent: my.g, bg: '#ffffff', fg: '#7b4f9d' }); my.g.visible = false;
        const cable = K.cyl(0.035, 1.45, 0x22222a, { at: [3.65, 0.95, 2.5], axis: 'x', rot: [0, -38, 0], ink: 0 }); cable.visible = false;
        return { ev, gas, old, post: post.g, cable, mystery: my.g, puffs: puffs(K, 12, 0x6a6460) };
      },
    },
  };

  // ------------------------------------------------------------------ the shots
  const Y = '#ffd23f';
  const label = (s, str, x, y, t0, t1, size) => s.text(str, { x, y, size: size || 54, cls: 'label', t0, t1 });
  const big = (s, str, x, y, t0, t1, size, more) => s.text(str, Object.assign({ x, y, size: size || 150, color: Y, t0, t1 }, more));
  /* The moving line: everything on it is placed from the film's clock. */
  function lineAt(s, speed) {
    const S = s.set, d = s.t * (speed || 1.2);
    S.slats.forEach((m, i) => { m.position.x = ((i * 1.5 + d) % 42 + 42) % 42 - 21; });
    S.cars.forEach((c, i) => { const x = ((i * 7.5 + d) % 30 + 30) % 30 - 15; c.position.x = x; c.userData.stages[1].visible = x > -4.2; c.userData.stages[2].visible = x > 3.2; });
    S.minute.rotation.z = -s.t * 5; S.hour.rotation.z = -s.t * 5 / 12;
  }
  const nearCar = (s, x) => s.set.cars.some(c => Math.abs(c.position.x - x) < 2.1);

  const shots = [
    // ---- 1888: the drive (the most dramatic moment first), ending on the question
    { id: 'open_wide', at: 0, set: 'road', draw(s) {
        s.push([-4.6, 2.6, 17], [-3.6, 2.4, 14.6], [-4.2, 2.5, 0]);
        s.title(TIMING.title.toUpperCase(), TIMING.hook, 0.15);
        drive(s.set.car, s.mix(-9.5, -2.6, s.u / s.dur)); s.set.car.userData.fly.rotation.y = s.t * 9;
        ride(s, 'traveller', s.set.car, { pose: s.pose([[0, 'drive'], [1.5, 'wave', 2], [2.9, 'drive']]), face: s.key([[0, 'neutral'], [1.5, 'happy'], [s.word('drive', 'takes'), 'surprised'], [s.word('drive', 'takes') + 0.9, 'happy']]) });
        smoke(s.set.puffs, s.t, [s.set.car.position.x - 1.2, 0.7, 0.7], { drift: -0.9, rise: 0.9, size: 0.13, rate: 1.1 });
      } },
    { id: 'open_close', at: 'drive@0.5', set: 'road', draw(s) {
        const x = s.mix(-2.6, 3.6, s.u / s.dur); drive(s.set.car, x); s.set.car.userData.fly.rotation.y = s.t * 9;
        s.cam([x + 1.5, 1.75, 6.9], [x + 0.35, 1.3, 0.7], 32);
        ride(s, 'traveller', s.set.car, { pose: s.pose([[0, 'drive'], [s.word('drive', 'drives'), 'wave', 2], [s.word('drive', 'hundred'), 'drive']]), face: s.key([[0, 'happy'], [s.word('drive', 'without'), 'surprised'], [s.word('drive', 'drives'), 'happy']]) });
        smoke(s.set.puffs, s.t, [x - 1.2, 0.7, 0.7], { drift: -0.9, rise: 0.9, size: 0.13, rate: 1.1 });
        s.stamp('1888', 0.15); s.note('About 100 km, without telling her husband', s.word('drive', 'drives'));
      } },
    { id: 'open_alone', at: 'how', set: 'road', draw(s) {
        s.push([4.4, 3.0, 21], [4.6, 2.8, 19], [4.5, 2.6, 0]);
        const stop = s.word('how', 'no mechanics'), x = 3.6 + 3.4 * s.ease(s.u / stop); drive(s.set.car, x); s.set.car.userData.fly.rotation.y = s.u < stop ? s.t * 9 : stop * 9;
        ride(s, 'traveller', s.set.car, { pose: s.pose([[0, 'drive'], [stop + 0.1, 'surprised']]), face: s.key([[0, 'happy'], [stop, 'surprised']]) });
        if (s.u > stop) smoke(s.set.puffs, s.t, [x - 1.0, 0.9, 0.7], { drift: -0.2, rise: 1.6, size: 0.2, rate: 0.9 });
        s.stamp('1888'); label(s, 'No filling stations', 560, 300, 0.25, undefined, 64); label(s, 'No mechanics', 1400, 390, stop, undefined, 64);
      } },
    { id: 'open_host', at: 'how@0.44', set: 'road', draw(s) {
        s.push([5.0, 1.75, 10.2], [5.2, 1.7, 9.4], [5.2, 1.3, 1.2]); s.set.post.visible = false;
        drive(s.set.car, 7.0); const ask = s.word('how', 'take over');
        ride(s, 'traveller', s.set.car, { pose: s.pose([[0, 'surprised'], [0.7, 'think']]), face: s.key([[0, 'surprised'], [0.7, 'sad']]), dir: -1 });
        smoke(s.set.puffs, s.t, [6.0, 0.9, 0.7], { drift: -0.2, rise: 1.6, size: 0.2, rate: 0.9 });
        s.walk('max', { from: [0.2, 2.6], to: [2.9, 2.6], t0: 0, t1: 1.9, talk: s.says('how'), after: s.pose([[0, 'stand'], [2.0, 'point'], [ask, 'shrug']]), face: s.key([[0, 'neutral'], [2.0, 'happy'], [ask, 'surprised']]) });
        big(s, '?', 960, 250, ask, undefined, 300);
      } },

    // ---- 1769: steam
    { id: 'yard_wide', at: 'steam-0.12', set: 'yard', draw(s) {
        s.push([0.2, 2.9, 18.5], [0.5, 2.6, 16], [0.4, 2.5, 0]);
        const W = s.set.wagon; smoke(s.set.puffs, s.t, [W.position.x + 2.5, 2.5, 0.3], { rise: 2.4, drift: 0.7, size: 0.3 });
        s.stamp('1769', 0.2); s.note('A steam wagon for the French army', s.word('steam', 'engineer'));
        s.actor('officer', { x: 4.4, z: 1.8, dir: -1, pose: s.pose([[0, 'hips'], [s.word('steam', 'In seventeen'), 'show'], [s.word('steam', 'built'), 'cheer']]), face: s.key([[0, 'neutral'], [s.word('steam', 'built'), 'happy']]) });
        s.walk('max', { from: [-9.6, 2.2], to: [-5.4, 2.2], t0: 0.1, t1: 3.1, talk: s.says('steam') });
      } },
    { id: 'yard_proud', at: 'steam@0.56', set: 'yard', draw(s) {
        s.push([3.3, 1.85, 9.6], [3.6, 1.75, 8.8], [3.1, 1.45, 0.8]);
        smoke(s.set.puffs, s.t, [1.5, 2.5, 0.3], { rise: 2.4, drift: 0.7, size: 0.3 });
        const haul = s.word('steam', 'haul');
        s.actor('officer', { x: 4.4, z: 1.8, dir: -1, pose: s.pose([[0, 'cheer'], [0.8, 'show'], [haul + 0.5, 'hips']]), face: s.key([[0, 'happy'], [haul + 0.5, 'neutral']]) });
        label(s, 'Built to haul cannons', 1280, 200, haul - 0.2); s.stamp('1769');
      } },
    { id: 'yard_crawl', at: 'legend', set: 'yard', draw(s) {
        s.push([-0.6, 2.5, 15.5], [-0.2, 2.4, 15], [-0.2, 2.2, 0]);
        const W = s.set.wagon; drive(W, -1 + 1.1 * s.u); smoke(s.set.puffs, s.t, [W.position.x + 2.5, 2.5, 0.3], { rise: 2.4, drift: -0.6, size: 0.3 });
        ride(s, 'officer', W, { face: 'happy' });
        s.walk('max', { from: [-4.6, 2.6], to: [1.6, 2.6], t0: 0, t1: s.dur + 0.5, run: true, face: 'happy' });
        label(s, 'Walking pace: about 4 km/h', 960, 170, 0.15, undefined, 64); s.stamp('1769');
      } },
    { id: 'yard_legend', at: 'legend@0.5', set: 'yard', draw(s) {
        s.cam([1.0, 2.9, 13.5], [4.3, 1.3, 0.2], 32);
        const W = s.set.wagon, hit = 1.05, x = Math.min(2.93, 1.78 + 1.1 * s.u); drive(W, x); smoke(s.set.puffs, s.t, [x + 2.5, 2.5, 0.3], { rise: 2.4, drift: -0.6, size: 0.3 });
        if (s.u > hit) tumble(s.set.bricks, s.u - hit);
        ride(s, 'officer', W, { pose: s.pose([[0, 'drive'], [hit - 0.35, 'cower']], 0.15), face: s.key([[0, 'neutral'], [hit - 0.5, 'scared']]) });
        s.beat = s.u > hit ? 'crash' : 'roll';
        s.tag('LEGEND', 0.1, undefined, { x: 420, y: 190, size: 120 }); s.note('Told for centuries, but historians cannot confirm this crash', 0.5);
      } },
    { id: 'yard_boiler', at: 'boiler', set: 'yard', draw(s) {
        s.push([1.0, 1.8, 9.8], [1.4, 1.7, 8.9], [1.3, 1.4, 0.8]);
        const so = s.word('boiler', 'Therefore'), small = s.word('boiler', 'smaller'); tumble(s.set.bricks, 9);
        smoke(s.set.puffs, s.t, [1.5, 2.5, 0.3], { rise: 2.0, drift: 0.5, size: 0.3 });
        s.actor('max', { x: -0.9, z: 2.3, dir: 1, talk: s.says('boiler'), pose: s.pose([[0, 'point'], [so - 0.4, 'shrug'], [so + 0.5, 'think'], [small, 'pointup']]), face: s.key([[0, 'neutral'], [so - 0.4, 'sad'], [small, 'happy']]) });
        s.actor('officer', { x: 3.75, z: 1.9, dir: -1, pose: s.pose([[0, 'hips'], [so - 0.2, 'shrug']]), face: s.key([[0, 'neutral'], [1.0, 'sad']]) });
        label(s, 'A heavy boiler', 1090, 170, 0.3, so); label(s, 'Wanted: a smaller engine', 960, 170, so, undefined, 60);
      } },

    // ---- 1886: the gasoline three-wheeler
    { id: 'shop_wide', at: 'patent-0.12', set: 'workshop', draw(s) {
        s.push([-0.3, 2.0, 11.6], [-0.3, 1.9, 10.4], [-0.3, 1.55, 0]);
        const pat = s.word('patent', 'patented'); s.set.car.userData.fly.rotation.y = s.t * 6;
        s.actor('inventor', { x: 2.7, z: 1.3, dir: -1, prop: s.u < pat ? 'wrench' : 'paper', pose: s.pose([[0, 'work', 2], [pat, 'cheer']]), face: s.key([[0, 'neutral'], [pat, 'happy']]) });
        s.walk('max', { from: [-7.6, 1.8], to: [-3.6, 1.8], t0: 0, t1: 3.0, talk: s.says('patent') });
        s.stamp('1886', 0.2);
      } },
    { id: 'shop_patent', at: 'patent@0.5', set: 'workshop', draw(s) {
        s.push([1.3, 1.8, 8.8], [1.6, 1.7, 8.0], [1.4, 1.35, 0.6]);
        const three = s.word('patent', 'three'), eng = s.word('patent', 'small'); s.set.car.userData.fly.rotation.y = s.t * 6;
        s.actor('inventor', { x: 2.9, z: 1.3, dir: s.key([[0, 0], [eng, -1]]), prop: 'paper', pose: s.pose([[0, 'hold'], [three, 'show'], [eng, 'point']]), face: s.key([[0, 'happy'], [eng, 'neutral']]) });
        label(s, 'Patent no. 37435', 1420, 200, 0.25, three + 0.2); label(s, 'Three wheels', 1420, 200, three + 0.2, eng); label(s, 'One small gasoline engine', 600, 200, eng); s.stamp('1886');
      } },
    { id: 'shop_sale', at: 'bertha', set: 'workshop', draw(s) {
        s.push([1.2, 2.3, 13.2], [1.2, 2.2, 12.6], [1.2, 2.0, 0.3]); s.set.sale.visible = true;
        s.actor('max', { x: -3.4, z: 1.8, dir: 1, talk: s.says('bertha'), pose: s.pose([[0, 'think'], [1.1, 'shrug']]), face: s.key([[0, 'neutral'], [1.1, 'sad']]) });
        s.actor('inventor', { x: 5.4, z: 1.3, dir: -1, prop: null, pose: s.pose([[0, 'hips'], [0.6, 'shrug']]), face: 'sad' });
        s.note('Almost nobody bought one', 0.2); s.stamp('1886');
      } },
    { id: 'road_fuel', at: 'bertha@0.3', set: 'road', draw(s) {
        s.push([18.6, 2.7, 17.5], [19, 2.5, 16.5], [19, 2.5, 0]);
        s.set.post.visible = false; const k = s.ease(s.k(0, 2.3)), x = 11.5 + 6.3 * (0.6 * k + 0.4 * s.k(0, 2.3)); drive(s.set.car, x); s.set.car.userData.fly.rotation.y = s.t * 9;
        ride(s, 'traveller', s.set.car, { pose: s.pose([[0, 'drive'], [2.3, 'pointup']]), face: s.key([[0, 'neutral'], [2.0, 'happy']]) });
        smoke(s.set.puffs, s.t, [x - 1.2, 0.7, 0.7], { drift: -0.7, rise: 0.9, size: 0.13, rate: 1.1 });
        s.stamp('1888', 0.15); label(s, "Bertha's drive", 620, 300, s.word('bertha', 'Bertha') , undefined, 64);
      } },
    { id: 'road_pharmacy', at: 'bertha@0.68', set: 'road', draw(s) {
        s.push([19.9, 1.8, 12.2], [20.1, 1.75, 11.4], [20.0, 1.5, 0.6]); drive(s.set.car, 17.8); s.set.post.visible = false;
        s.walk('traveller', { from: [20.45, -0.9], to: [20.0, 1.3], t0: 0, t1: 1.3, dir: -1, prop: 'bottle', pose: 'hold', after: s.pose([[0, 'hold'], [1.2, 'cheer']]), face: 'happy' });
        s.stamp('1888'); s.note('Fuel from a pharmacy: the first filling station', s.word('bertha', 'buying') );
      } },
    { id: 'road_arrive', at: 'proven', set: 'road', draw(s) {
        s.push([-14, 2.5, 15.5], [-14, 2.4, 14.8], [-14, 2.4, 0]);
        const x = -19.5 + 4.5 * s.ease(s.k(0, 1.3)); drive(s.set.car, x);
        ride(s, 'traveller', s.set.car, { pose: s.pose([[0, 'drive'], [0.9, 'cheer']]), face: 'happy' });
        big(s, 'PROVEN!', 960, 200, 0.5, undefined, 150);
      } },
    { id: 'shop_hand', at: 'proven@0.36', set: 'workshop', draw(s) {
        s.push([0.5, 2.0, 10.8], [0.5, 1.9, 10], [0.5, 1.45, 0.3]);
        const rich = s.word('proven', 'for the rich');
        s.actor('inventor', { x: 2.7, z: 1.3, dir: -1, prop: 'wrench', pose: s.pose([[0, 'work', 2.2]]), face: 'neutral' });
        s.actor('max', { x: -2.9, z: 1.8, dir: 1, talk: s.says('proven'), pose: s.pose([[0, 'hips'], [1.0, 'point'], [rich, 'shrug']]), face: s.key([[0, 'neutral'], [rich, 'sad']]) });
        label(s, 'Built by hand, one at a time', 1330, 170, 0.2, rich, 60); label(s, 'Only the rich could buy one', 1330, 170, rich, undefined, 60);
      } },

    // ---- 1913: the moving line
    { id: 'line_wide', at: 'line-0.12', set: 'factory', draw(s) {
        s.push([0, 3.6, 20.5], [0, 3.2, 18], [0, 2.8, 0]); lineAt(s);
        s.actor('worker', { x: -4.2, z: 2.0, dir: 1, prop: 'wrench', pose: nearCar(s, -3.2) ? s.pose([[0, 'work', 2.5]]) : 'hips', face: 'neutral' });
        s.walk('max', { from: [10.4, 2.4], to: [6.4, 2.4], t0: 0.1, t1: 3.0, talk: s.says('line'), dir: -1 });
        s.stamp('1913', 0.2); s.note('The moving assembly line', s.word('line', 'factory'));
      } },
    { id: 'line_worker', at: 'line@0.55', set: 'factory', draw(s) {
        s.push([-3.5, 2.0, 9.6], [-3.3, 1.95, 9.0], [-3.3, 1.5, 0.8]); lineAt(s);
        const busy = nearCar(s, -3.2);
        s.actor('worker', { x: -4.2, z: 2.0, dir: 1, prop: 'wrench', pose: busy ? s.pose([[0, 'work', 2.5]]) : s.pose([[0, 'hips']]), face: busy ? 'neutral' : 'happy' });
        label(s, 'The car comes to the worker', 960, 170, 0.25, undefined, 64); s.stamp('1913');
      } },
    { id: 'line_clock', at: 'hours', set: 'factory', draw(s) {
        s.push([-1.2, 1.6, 12.6], [-1.0, 1.6, 11.8], [-0.5, 2.45, -2]); lineAt(s); s.set.minute.rotation.z = -s.u * 14; s.set.hour.rotation.z = -s.u * 14 / 12;
        s.actor('worker', { x: -2.6, z: 2.2, dir: 1, prop: 'stopwatch', pose: s.pose([[0, 'hold'], [1.2, 'think']]), face: s.key([[0, 'neutral'], [1.2, 'sad']]) });
        big(s, '12½ hours', 1340, 520, s.word('hours', 'twelve') - 0.3, undefined, 140); label(s, 'to assemble one chassis', 1340, 650, s.word('hours', 'twelve') + 0.3);
      } },
    { id: 'line_fast', at: 'hours@0.47', set: 'factory', draw(s) {
        s.push([0.2, 2.0, 11.4], [0.2, 1.95, 10.6], [0.2, 1.75, 0.6]); lineAt(s, 1.2);
        const t = s.word('hours', 'about');
        s.actor('worker', { x: -2.6, z: 2.2, dir: 1, prop: 'stopwatch', pose: s.pose([[0, 'hold'], [t, 'surprised']]), face: s.key([[0, 'neutral'], [t, 'surprised']]) });
        s.actor('max', { x: 2.9, z: 2.3, dir: -1, talk: s.says('hours'), pose: s.pose([[0, 'stand'], [0.5, 'point'], [t + 0.5, 'cheer']]), face: s.key([[0, 'neutral'], [t + 0.5, 'happy']]) });
        s.text('12½ hours', { x: 400, y: 330, size: 92, cls: 'plain strike', t0: 0 }); big(s, '93 minutes', 1420, 310, t, undefined, 140); s.text('within a year', { x: 1420, y: 430, size: 54, cls: 'label', t0: t + 0.5 });
      } },
    { id: 'line_price', at: 'price', set: 'factory', draw(s) {
        s.push([7.5, 2.9, 17], [7.5, 2.7, 15.6], [7.5, 2.6, 0]); lineAt(s, 1.6);
        const under = s.word('price', 'under');
        s.actor('worker', { x: 3.6, z: 2.2, dir: 1, prop: 'wrench', pose: nearCar(s, 4.6) ? s.pose([[0, 'work', 2.5]]) : 'hips', face: 'happy' });
        s.actor('max', { x: 10.6, z: 2.3, dir: -1, talk: s.says('price'), pose: s.pose([[0, 'think'], [under, 'pointup']]), face: s.key([[0, 'neutral'], [under, 'happy']]) });
        if (s.u < under) big(s, '$850', 960, 190, 0.4, undefined, 170); else s.text('$850', { x: 560, y: 190, size: 120, cls: 'plain strike' });
        big(s, 'under $300', 1250, 190, under, undefined, 150);
      } },
    { id: 'line_million', at: 'price@0.66', set: 'factory', draw(s) {
        s.push([8.5, 6.6, 20], [9, 6.2, 18.6], [8.5, 1.9, -1]); lineAt(s, 1.6);
        s.actor('worker', { x: 3.6, z: 2.2, dir: 1, prop: 'wrench', pose: s.pose([[0, 'hips'], [0.9, 'cheer']]), face: 'happy' });
        s.actor('max', { x: 10.6, z: 2.3, dir: -1, pose: s.pose([[0, 'pointup'], [0.5, 'wave', 2]]), face: 'happy' });
        big(s, '15 million+', 960, 190, 0.2, undefined, 170); s.note('built between 1908 and 1927', 0.9);
      } },

    // ---- today: smoke, the old idea, the return of the electric car
    { id: 'street_smog', at: 'smoke-0.12', set: 'street', draw(s) {
        s.push([-1, 2.9, 18], [-1, 2.6, 16.4], [-1, 2.6, 0]); s.tint('rgba(168,150,120,0.55)'); s.set.ev.visible = false; s.set.post.visible = false;
        const G = s.set.gas; G.forEach((g, i) => { g.visible = true; drive(g, g.userData.x0 + [0.5, 0.42, 0.6][i] * s.u); smoke(s.set.puffs, s.t + i * 0.3, [g.position.x - 2.3, 0.4, g.position.z], { n: 4, skip: i * 4, drift: -1.2, rise: 1.9, size: 0.34, rate: 0.8 }); });
        s.walk('max', { from: [-8.6, 3.8], to: [-6.0, 3.8], t0: 0, t1: 1.9, prop: null, after: s.pose([[0, 'stand'], [2.0, 'cower']]), face: s.key([[0, 'neutral'], [1.2, 'angry'], [2.0, 'scared']]) });
        s.note('So many engines: burnt oil, dirty air', s.word('smoke', 'burn'));
      } },
    { id: 'street_idea', at: 'smoke@0.5', set: 'street', draw(s) {
        s.push([-5.0, 1.85, 10.6], [-5.2, 1.8, 10], [-5.3, 1.45, 3.5]); s.tint('rgba(168,150,120,0.55)'); s.set.ev.visible = false; s.set.post.visible = false;
        const G = s.set.gas, u0 = s.shot.start - PuppetStage.when('smoke-0.12') + s.u, old = s.word('smoke', 'old idea'), el = s.word('smoke', 'electricity');
        G.forEach((g, i) => { g.visible = true; drive(g, g.userData.x0 + [0.5, 0.42, 0.6][i] * u0); smoke(s.set.puffs, s.t + i * 0.3, [g.position.x - 2.3, 0.4, g.position.z], { n: 4, skip: i * 4, drift: -1.2, rise: 1.9, size: 0.34, rate: 0.8 }); });
        s.actor('max', { x: -6.0, z: 3.8, prop: s.key([[0, null], [el, 'wrench']]), dir: s.key([[0, 1], [old, 0]]), talk: s.says('smoke'), pose: s.pose([[0, 'cower'], [0.7, 'hips'], [old - 0.6, 'think'], [el, 'pointup']]), face: s.key([[0, 'scared'], [0.7, 'angry'], [old - 0.6, 'neutral'], [el, 'happy']]) });
        big(s, 'Electricity!', 1330, 260, el, undefined, 140);
      } },
    { id: 'road_1900', at: 'early', set: 'road', draw(s) {
        s.push([-15.5, 2.6, 16.6], [-14.5, 2.4, 15.2], [-15, 2.4, 0]);
        const R = s.set.runabout; R.visible = true; s.set.car.visible = false; drive(R, -21.5 + 2.1 * s.u);
        ride(s, 'max', R, { prop: null, pose: s.pose([[0, 'drive'], [s.word('early', 'third'), 'wave', 2], [s.word('early', 'American'), 'drive']]), face: 'happy' });
        s.stamp('1900', 0.2); label(s, 'An electric runabout', 960, 300, 0.5, s.word('early', 'third') - 0.1, 60); s.note('About 1 in 3 cars on US roads was electric', s.word('early', 'third') - 0.1);
      } },
    { id: 'road_overtaken', at: 'early@0.64', set: 'road', draw(s) {
        s.push([-9.5, 2.6, 16], [-9, 2.5, 15.2], [-9.2, 2.4, 0]);
        const R = s.set.runabout, T = s.set.touring; R.visible = T.visible = true; s.set.car.visible = false;
        drive(R, -12.6 + 2.1 * s.u - 0.33 * s.u * s.u * Math.min(1, s.u / 3.2 + 0.4)); drive(T, -22 + 7.2 * s.u);
        ride(s, 'max', R, { prop: null, pose: s.pose([[0, 'drive'], [1.3, 'shrug']]), face: s.key([[0, 'happy'], [0.9, 'surprised'], [1.6, 'sad']]) });
        ride(s, 'worker', T, { prop: null, face: 'happy' });
        smoke(s.set.puffs, s.t, [T.position.x - 1.9, 0.5, -0.1], { drift: -1.4, rise: 1.2, size: 0.22, rate: 1.2 });
        s.note('Cheap gasoline cars won', s.word('early', 'cheap'));
      } },
    { id: 'street_plug', at: 'back', set: 'street', draw(s) {
        s.push([2.6, 2.3, 13.6], [2.8, 2.2, 12.8], [2.8, 1.6, 1.6]);
        s.actor('max', { x: -0.9, z: 3.8, dir: 1, talk: s.says('back'), pose: s.pose([[0, 'stand'], [0.5, 'point']]), face: 'happy' });
        const in_ = 2.7; s.set.cable.visible = s.u > in_;
        s.walk('driver', { from: [8.2, 3.5], to: [5.3, 3.5], t0: 0, t1: 1.9, dir: -1, prop: s.u > in_ ? null : 'plug', after: s.pose([[0, 'stand'], [2.0, 'point'], [in_ + 0.3, 'hips']]), face: 'happy' });
        label(s, 'Better batteries', 960, 170, s.word('back', 'better'), undefined, 64); s.stamp('TODAY', 0.15);
      } },
    { id: 'street_million', at: 'back@0.45', set: 'street', draw(s) {
        s.push([4.4, 1.85, 9.4], [4.7, 1.8, 8.8], [4.8, 1.45, 3.2]);
        const n = s.word('back', 'seventeen') - 0.15;
        s.set.cable.visible = true; s.actor('driver', { x: 5.3, z: 3.5, prop: null, dir: s.key([[0, -1], [n, 0]]), pose: s.pose([[0, 'show'], [n, 'cheer'], [n + 1.7, 'wave', 2]]), face: 'happy' });
        big(s, '17 million+', 620, 200, n, undefined, 150); label(s, 'electric cars sold worldwide in 2024', 620, 330, n + 0.6, undefined, 50);
      } },

    // ---- the closing: every answer in a row, and the next question
    { id: 'end_row', at: 'next', set: 'street', draw(s) {
        s.push([-0.6, 3.2, 24.5], [-0.6, 3.0, 22.5], [-0.6, 2.7, 0]); s.set.ev.position.x = 7.2; s.set.old.forEach(g => { g.visible = true; });
        const a = s.word('next', 'Steam') , b = s.word('next', 'gasoline'), c = s.word('next', 'batteries'), d = s.word('next', 'each car');
        label(s, 'Steam', 330, 240, a, undefined, 64); label(s, 'Gasoline', 930, 240, b, undefined, 64); label(s, 'Batteries', 1640, 240, c, undefined, 64);
        s.walk('max', { from: [-4.5, 8], to: [0.8, 8], t0: 0.1, t1: d + 0.6, talk: s.says('next'), after: s.pose([[0, 'stand'], [d + 0.8, 'show']]), face: 'happy' });
        s.note('Each car answered the trouble with the one before', d);
      } },
    { id: 'end_next', at: 'next@0.64', set: 'street', draw(s) {
        s.push([11, 1.9, 11.2], [11.2, 1.85, 10.4], [11.3, 1.45, 2.4]); s.set.ev.position.x = 7.2; s.set.mystery.visible = true;
        const q = s.word('next', 'So what'), fin = s.at('next.end');
        s.walk('max', { from: [7.0, 3.8], to: [9.4, 3.8], t0: 0, t1: q, talk: s.says('next'), after: s.pose([[0, 'stand'], [q + 0.1, 'point'], [q + 1.3, 'shrug'], [fin + 0.3, 'wave', 2]]), face: s.key([[0, 'neutral'], [q + 0.1, 'happy'], [q + 1.3, 'surprised'], [fin + 0.3, 'happy']]) });
        big(s, 'What comes next?', 960, 190, q + 0.2, undefined, 140); s.text(TIMING.title, { x: 960, y: 330, size: 56, cls: 'hook', t0: fin + 0.3 });
      } },
  ];

  PuppetStage.film({ cast, lead: 'max', sets, shots });
})();
