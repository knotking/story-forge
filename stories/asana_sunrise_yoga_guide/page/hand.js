/* A posable hand for mudras. Palm in the XY plane facing +Z, fingers along +Y, thumb on the +X side.
   Angles are one flat array of 20: 4 fingers x 3 curls, 4 spreads, then thumb yaw, pitch, yaw-bend, pitch-bend. */
(function () {
  const F = [
    { b: [.033, .088, 0], L: [.042, .026, .02], r: .0095 },
    { b: [.011, .093, 0], L: [.046, .03, .021], r: .01 },
    { b: [-.011, .088, 0], L: [.042, .028, .02], r: .0095 },
    { b: [-.032, .077, 0], L: [.033, .02, .018], r: .0085 }
  ];
  const TH = { b: [.042, .022, .008], L: [.04, .032, .026], r: .0115 };
  const OPEN = [.06, .06, .04, .05, .05, .03, .06, .06, .04, .08, .08, .05, .12, .03, -.06, -.16, .95, .15, -.1, .05];

  function fk(a) {
    const fingers = F.map((f, i) => {
      let p = f.b.slice(), th = 0; const s = a[12 + i], pts = [p];
      for (let k = 0; k < 3; k++) {
        th += a[i * 3 + k];
        p = [p[0] + Math.sin(s) * Math.cos(th) * f.L[k], p[1] + Math.cos(s) * Math.cos(th) * f.L[k], p[2] + Math.sin(th) * f.L[k]];
        pts.push(p);
      }
      return pts;
    });
    let p = TH.b.slice(); const thumb = [p];
    for (let k = 0; k < 3; k++) {
      const yaw = a[16] + k * a[18], pitch = a[17] + k * a[19];
      p = [p[0] + Math.cos(pitch) * Math.sin(yaw) * TH.L[k], p[1] + Math.cos(pitch) * Math.cos(yaw) * TH.L[k], p[2] + Math.sin(pitch) * TH.L[k]];
      thumb.push(p);
    }
    return { fingers, thumb };
  }
  const dist = (p, q) => Math.hypot(p[0] - q[0], p[1] - q[1], p[2] - q[2]);

  // spec: { touch: [finger indexes whose tips meet the thumb tip], fold: [fingers folded under the thumb] }
  function solve(spec) {
    const touch = spec.touch || [], fold = spec.fold || [];
    const a = OPEN.slice();
    fold.forEach(i => { a[i * 3] = 1.45; a[i * 3 + 1] = 1.7; a[i * 3 + 2] = .5; });
    const vars = [16, 17, 18, 19], lo = { 16: -1, 17: 0, 18: -.75, 19: -.1 }, hi = { 16: 1.2, 17: 1.35, 18: .2, 19: .65 };
    touch.forEach(i => { vars.push(i * 3, i * 3 + 1); lo[i * 3] = 0; hi[i * 3] = 1.5; lo[i * 3 + 1] = 0; hi[i * 3 + 1] = 1.7; a[i * 3] = .6; a[i * 3 + 1] = .7; a[12 + i] *= .3; });
    a[16] = .3; a[17] = .6; a[18] = -.3; a[19] = .25;
    const cost = x => {
      touch.forEach(i => { x[i * 3 + 2] = .65 * x[i * 3 + 1]; });
      const h = fk(x), tip = h.thumb[3]; let c = 0;
      touch.forEach(i => { const d = dist(tip, h.fingers[i][3]) - .017; c += d * d * 1e4; c += .02 * Math.pow(x[i * 3] - .8 * x[i * 3 + 1], 2); });
      for (let m = 0; m < touch.length; m++) for (let n = m + 1; n < touch.length; n++) { const d = dist(h.fingers[touch[m]][3], h.fingers[touch[n]][3]) - .018; c += d * d * 4e3; }
      fold.forEach(i => { const f = h.fingers[i], t = [(f[1][0] + f[2][0]) / 2, (f[1][1] + f[2][1]) / 2, (f[1][2] + f[2][2]) / 2 + .02]; const d = dist(tip, t); c += d * d * 1e4; });
      if (tip[2] < .012) c += Math.pow(.012 - tip[2], 2) * 1e4;
      return c;
    };
    let seed = 7; const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647 - .5;
    let best = cost(a);
    for (let it = 0; it < 6000; it++) {
      const sig = .5 * Math.pow(1 - it / 6000, 2) + .01, b = a.slice();
      const v = vars[Math.floor((rnd() + .5) * vars.length) % vars.length];
      b[v] = Math.min(hi[v], Math.max(lo[v], b[v] + rnd() * 2 * sig));
      const c = cost(b);
      if (c < best) { best = c; for (let k = 0; k < 20; k++) a[k] = b[k]; }
    }
    return a;
  }
  window.YOGA_HAND = { F, TH, OPEN, fk, solve };
})();
