/* The story: its cast, its sets and its shots. This starter is a fifteen-second film, "Do Not Shake"; replace all three parts.
   The words are in script.json; every time here is a line id from it (plus or minus a little), never a typed-in second.
   Read the top of puppet.js (specs, poses, faces), stage.js (the kit K) and player.js (what a shot's draw(s) can do). */
(function () {
  // ---- the cast: each character is a spec with swappable parts ----
  const cast = {
    mo: { name: 'Mo', role: 'wants to open it', skin: '#e9b98a', head: 'round', hat: { type: 'cap', color: '#e4572e' }, hair: { style: 'short', color: '#4a3526' },
      outfit: { type: 'overalls', top: '#f6d55c', bottom: '#3f5d8a', shoes: '#5b3a29' }, prop: 'wrench' },
    bea: { name: 'Bea', role: 'reads labels', skin: '#a8714a', head: 'wide', hair: { style: 'bun', color: '#2b2230' }, face: { glasses: true },
      outfit: { type: 'dress', top: '#3aa6a0', accent: '#f6efd9', shoes: '#3a2f2a' }, prop: 'clipboard' },
  };

  // ---- the sets: simple 3D shapes at true scale (a puppet stands about 1.6 m; a door is about twice that here) ----
  const sets = {
    yard: {
      view: { pos: [0, 2.4, 15], look: [0, 1.5, 0], fov: 32 }, mark: [-2.2, 1.2],           // for `make.py sets`: where the camera and the character stand
      build(K) {
        K.sky('#8fd3f4', '#fdf1d0'); K.light({ sun: [7, 12, 8] }); K.ground(0x9ccc65);
        K.box(60, 0.02, 3.2, 0xd9c7a0, { at: [0, 0, 1.4], ink: 0, shadow: false });            // a path
        for (let x = -12; x <= 12; x += 1.2) K.box(0.22, 1.3, 0.08, 0xf6efd9, { at: [x, 0, -2.4] });      // a fence
        K.box(25, 0.14, 0.06, 0xf6efd9, { at: [0, 0.75, -2.36] });
        const shed = K.group({ at: [4.6, 0, -4.2] });
        shed.box(4.4, 3.4, 3, 0xc8553d, { at: [0, 0, 0] }); shed.box(4.9, 0.3, 3.5, 0x5b4636, { at: [0, 3.4, 0], rot: [0, 0, 0] });
        shed.box(1.5, 2.9, 0.1, 0x7a4a2b, { at: [-0.6, 0, 1.52] }); shed.ball(0.07, 0xf6d55c, { at: [-0.05, 1.4, 1.62] });
        K.cyl(0.28, 2.2, 0x7a5a3a, { at: [-6.5, 0, -4] }); K.ball(1.7, 0x5fa55a, { at: [-6.5, 3.4, -4] }); K.ball(1.1, 0x5fa55a, { at: [-5.3, 2.7, -3.8] });
        const crate = K.group({ at: [0, 0, 1.0] });
        crate.box(1.1, 0.9, 0.9, 0xd9a15b, { at: [0, 0, 0] }); crate.box(1.16, 0.12, 0.96, 0xa8743c, { at: [0, 0.2, 0] }); crate.box(1.16, 0.12, 0.96, 0xa8743c, { at: [0, 0.62, 0] });
        K.sign('DO NOT SHAKE', 0.9, 0.3, { at: [0, 0.48, 0.47], bg: '#fffaf0', fg: '#d7263d', parent: crate.g });
        return { crate: crate.g };
      },
    },
  };

  // ---- the shots: wide, close-up reaction, two-shot, wide. Hard cuts; the camera stays on the +z side ----
  const shots = [
    { id: 'wide', at: 0, set: 'yard', draw(s) {
        s.push([0, 2.6, 17], [0, 2.3, 14.5], [0, 1.5, 0], [0, 1.4, 0]);
        s.title(TIMING.title, TIMING.hook, 0.15, s.at('crate+1.6'));
        s.walk('mo', { from: [-7.5, 1.3], to: [-1.6, 1.3], t0: s.at('crate'), t1: s.at('crate.end-0.6'), after: s.pose([[0, 'stand'], [s.at('crate.end-0.5'), 'point']]), face: s.key([[0, 'neutral'], [s.at('crate.end-0.5'), 'surprised']]) });
      } },
    { id: 'close', at: 'crate.end+0.1', set: 'yard', draw(s) {
        s.push([-0.6, 1.5, 6.2], [-0.8, 1.45, 5.6], [-1.3, 1.15, 1.3]);
        s.actor('mo', { x: -1.6, z: 1.3, pose: s.pose([[0, 'point'], [0.9, 'think'], [s.at('label+1.0'), 'cheer']]), face: s.key([[0, 'surprised'], [0.9, 'neutral'], [s.at('label+1.0'), 'happy']]) });
        s.note('Mo wants to open it', s.at('label+0.2'), s.at('label+2.6'));
      } },
    { id: 'two', at: 'label+2.7', set: 'yard', draw(s) {
        s.push([0.2, 1.7, 9.2], [0.2, 1.6, 8.6], [0.1, 1.05, 1.2]);
        s.actor('mo', { x: -1.6, z: 1.3, pose: s.pose([[0, 'cheer'], [1.4, 'shrug']]), face: s.key([[0, 'happy'], [1.4, 'neutral']]) });
        s.walk('bea', { from: [4.6, 1.2], to: [1.7, 1.2], t0: 0, t1: 1.3, prop: 'clipboard', after: s.pose([[0, 'stand'], [1.4, 'point'], [3.2, 'hips']]), face: s.key([[0, 'neutral'], [1.4, 'angry']]), talk: 0 });
        s.tag('DO NOT SHAKE', 1.6, undefined, { x: 960, y: 150, rot: -4 });
      } },
    { id: 'shake', at: 'shake+0.2', set: 'yard', draw(s) {
        s.push([0, 2.2, 12], [0, 2.1, 11], [0, 1.3, 1]);
        const go = s.at('shake+2.0'), k = s.u > go ? Math.sin((s.u - go) * 26) : 0;
        s.actor('mo', { x: -0.95, z: 1.25, pose: s.pose([[0, 'stand'], [go - 0.4, 'work', 4]]), face: s.key([[0, 'neutral'], [go, 'happy']]), prop: null });
        s.actor('bea', { x: 0.95, z: 1.25, dir: -1, pose: s.pose([[0, 'hips'], [1.0, 'shrug'], [go - 0.4, 'work', 4]]), face: s.key([[0, 'angry'], [1.0, 'neutral'], [go, 'happy']]), prop: null });
        s.set.crate.position.y = 0.55 * s.ease(s.k(go - 0.4, go)) + 0.05 * k; s.set.crate.rotation.z = 0.12 * k;
        s.note('Therefore: shake it anyway', go, undefined);
      } },
  ];

  PuppetStage.film({ cast, lead: 'mo', sets, shots });
})();
