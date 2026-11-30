/* Skeleton and pose data. Units are metres. The figure's left is +x, up is +y, front is +z.
   Poses are authored as joint positions; solve() re-imposes fixed bone lengths and rests the figure on the floor. */
(function () {
  const N = ['P','S','C','H','shL','elL','wrL','shR','elR','wrR','hpL','knL','anL','toL','hpR','knR','anR','toR'];
  const I = {}; N.forEach((n, i) => I[n] = i);
  const side = s => [['sh'+s,'C',.19],['el'+s,'sh'+s,.29],['wr'+s,'el'+s,.28],['hp'+s,'P',.10],['kn'+s,'hp'+s,.44],['an'+s,'kn'+s,.44],['to'+s,'an'+s,.18]];
  const CHAIN = [['S','P',.25],['C','S',.27],['H','C',.25]].concat(side('L'), side('R')).map(c => [I[c[0]], I[c[1]], c[2]]);
  const RAD = {P:.12,S:.11,C:.13,H:.105,sh:.065,el:.042,wr:.05,hp:.08,kn:.056,an:.042,to:.035};
  const R = N.map(n => RAD[n] ?? RAD[n.slice(0, 2)]);
  const v3 = a => a.length === 2 ? [0, a[0], a[1]] : a;
  const K = ['sh','el','wr','hp','kn','an','to'];
  // core: [P,S,C,H] as [y,z] or [x,y,z]; L: left limb joints in K order; Rt: right side, mirrored from L when omitted
  function mk(core, L, Rt) {
    const o = [];
    ['P','S','C','H'].forEach((k, i) => o[I[k]] = v3(core[i]));
    K.forEach((k, i) => {
      o[I[k+'L']] = L[i];
      o[I[k+'R']] = Rt ? Rt[i] : [-L[i][0], L[i][1], L[i][2]];
    });
    return o;
  }
  function solve(raw) {
    const o = new Array(N.length);
    o[0] = raw[0].slice();
    for (const [c, p, len] of CHAIN) {
      let dx = raw[c][0]-raw[p][0], dy = raw[c][1]-raw[p][1], dz = raw[c][2]-raw[p][2];
      let l = Math.hypot(dx, dy, dz);
      if (l < 1e-5) { dx = 0; dy = 1; dz = 0; l = 1; }
      const k = len / l;
      o[c] = [o[p][0]+dx*k, o[p][1]+dy*k, o[p][2]+dz*k];
    }
    let min = Infinity;
    for (let i = 0; i < o.length; i++) min = Math.min(min, o[i][1] - R[i]);
    for (const p of o) p[1] -= min;
    return o;
  }
  // Blend two solved skeletons by rotating each bone from one direction to the other, so limbs swing in arcs
  // and keep their length, the way joints move, instead of sliding in straight lines.
  const unit = v => { const l = Math.hypot(v[0], v[1], v[2]) || 1; return [v[0] / l, v[1] / l, v[2] / l]; };
  function slerp(a, b, t) {
    const dot = Math.max(-1, Math.min(1, a[0]*b[0] + a[1]*b[1] + a[2]*b[2]));
    if (dot > .9995) return unit([a[0]+(b[0]-a[0])*t, a[1]+(b[1]-a[1])*t, a[2]+(b[2]-a[2])*t]);
    if (dot < -.985) { // opposite directions: swing through the front of the body
      const k = a[2]; let w = [-a[0]*k, -a[1]*k, 1 - a[2]*k];
      if (Math.hypot(w[0], w[1], w[2]) < .05) w = [1 - a[0]*a[0], -a[1]*a[0], -a[2]*a[0]];
      w = unit(w);
      return t < .5 ? slerp(a, w, t * 2) : slerp(w, b, t * 2 - 1);
    }
    const th = Math.acos(dot), s = Math.sin(th), p = Math.sin((1 - t) * th) / s, q = Math.sin(t * th) / s;
    return [a[0]*p + b[0]*q, a[1]*p + b[1]*q, a[2]*p + b[2]*q];
  }
  const cross = (a, b) => [a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0]];
  const dot3 = (a, b) => a[0]*b[0] + a[1]*b[1] + a[2]*b[2];
  const HINGE = {}; ['L', 'R'].forEach(s => { HINGE[I['an'+s]] = I['kn'+s]; HINGE[I['wr'+s]] = I['el'+s]; });
  const LIMBS = []; ['L', 'R'].forEach(s => { LIMBS.push([I['hp'+s], I['kn'+s], I['an'+s], I['to'+s], .44, .44, .2], [I['sh'+s], I['el'+s], I['wr'+s], null, .29, .28, .08]); });
  function blend(A, B, t) {
    if (t <= 0) return A; if (t >= 1) return B;
    const o = new Array(N.length), dA = [], dB = [], dT = [];
    o[0] = [A[0][0]+(B[0][0]-A[0][0])*t, A[0][1]+(B[0][1]-A[0][1])*t, A[0][2]+(B[0][2]-A[0][2])*t];
    for (const [c, p, len] of CHAIN) {
      const a = dA[c] = unit([A[c][0]-A[p][0], A[c][1]-A[p][1], A[c][2]-A[p][2]]), b = dB[c] = unit([B[c][0]-B[p][0], B[c][1]-B[p][1], B[c][2]-B[p][2]]);
      let d = null;
      if (HINGE[c] !== undefined) {
        // knees and elbows are hinges: blend the bend angle, so they never fold the wrong way in between
        const j = HINGE[c], xa = cross(dA[j], a), xb = cross(dB[j], b), la = Math.hypot(xa[0], xa[1], xa[2]), lb = Math.hypot(xb[0], xb[1], xb[2]);
        let ax = la > .05 && lb > .05 ? slerp(unit(xa), unit(xb), t) : la > .05 ? unit(xa) : lb > .05 ? unit(xb) : null;
        if (ax) {
          const tt = dT[j], k = dot3(ax, tt); ax = [ax[0]-tt[0]*k, ax[1]-tt[1]*k, ax[2]-tt[2]*k];
          if (Math.hypot(ax[0], ax[1], ax[2]) > .05) {
            ax = unit(ax);
            const fa = Math.acos(Math.max(-1, Math.min(1, dot3(dA[j], a)))), fb = Math.acos(Math.max(-1, Math.min(1, dot3(dB[j], b)))), f = fa + (fb - fa) * t, n = cross(ax, tt);
            d = [tt[0]*Math.cos(f) + n[0]*Math.sin(f), tt[1]*Math.cos(f) + n[1]*Math.sin(f), tt[2]*Math.cos(f) + n[2]*Math.sin(f)];
          }
        }
      }
      d = dT[c] = d || slerp(a, b, t);
      o[c] = [o[p][0]+d[0]*len, o[p][1]+d[1]*len, o[p][2]+d[2]*len];
    }
    // a hand or foot that rests on the floor in both poses slides along the floor; the elbow or knee follows
    for (const [r, m, e, tip, l1, l2, lim] of LIMBS) {
      if (A[e][1] - R[e] > lim || B[e][1] - R[e] > lim) continue;
      const tg = [A[e][0]+(B[e][0]-A[e][0])*t, A[e][1]+(B[e][1]-A[e][1])*t, A[e][2]+(B[e][2]-A[e][2])*t];
      const v = [tg[0]-o[r][0], tg[1]-o[r][1], tg[2]-o[r][2]], dv = unit(v);
      const dist = Math.max(Math.abs(l1 - l2) + .002, Math.min(l1 + l2 - .002, Math.hypot(v[0], v[1], v[2])));
      const a = (l1*l1 - l2*l2 + dist*dist) / (2 * dist), hgt = Math.sqrt(Math.max(0, l1*l1 - a*a));
      const hint = [o[m][0]-o[r][0], o[m][1]-o[r][1], o[m][2]-o[r][2]], k = dot3(hint, dv);
      let pole = [hint[0]-dv[0]*k, hint[1]-dv[1]*k, hint[2]-dv[2]*k];
      if (Math.hypot(pole[0], pole[1], pole[2]) < .01) { pole = [-dv[0]*dv[2], -dv[1]*dv[2], 1 - dv[2]*dv[2]]; if (Math.hypot(pole[0], pole[1], pole[2]) < .05) pole = [1 - dv[0]*dv[0], -dv[1]*dv[0], -dv[2]*dv[0]]; }
      pole = unit(pole);
      if (tip !== null) { // a knee only folds one way
        const hx = unit([o[I.hpL][0]-o[I.hpR][0], o[I.hpL][1]-o[I.hpR][1], o[I.hpL][2]-o[I.hpR][2]]);
        const th = unit([dv[0]*a+pole[0]*hgt, dv[1]*a+pole[1]*hgt, dv[2]*a+pole[2]*hgt]), sh = unit([dv[0]*(dist-a)-pole[0]*hgt, dv[1]*(dist-a)-pole[1]*hgt, dv[2]*(dist-a)-pole[2]*hgt]);
        if (dot3(cross(th, sh), hx) < -.1) pole = [-pole[0], -pole[1], -pole[2]];
      }
      o[m] = [o[r][0]+dv[0]*a+pole[0]*hgt, o[r][1]+dv[1]*a+pole[1]*hgt, o[r][2]+dv[2]*a+pole[2]*hgt];
      o[e] = [o[r][0]+dv[0]*dist, o[r][1]+dv[1]*dist, o[r][2]+dv[2]*dist];
      if (tip !== null) o[tip] = [o[e][0]+dT[tip][0]*.18, o[e][1]+dT[tip][1]*.18, o[e][2]+dT[tip][2]*.18];
    }
    let min = Infinity;
    for (let i = 0; i < o.length; i++) min = Math.min(min, o[i][1] - R[i]);
    for (const q of o) q[1] -= min;
    return o;
  }
  const lerpRaw = (a, b, t) => a.map((p, i) => [p[0]+(b[i][0]-p[0])*t, p[1]+(b[i][1]-p[1])*t, p[2]+(b[i][2]-p[2])*t]);

  const legsStand = [[.10,.96,0],[.10,.52,0],[.10,.08,0],[.11,.04,.17]];
  const BASES = {
    stand: mk([[.96,0],[1.21,0],[1.48,0],[1.73,0]], [[.19,1.48,0],[.23,1.19,0],[.26,.92,.03]].concat(legsStand)),
    sit: mk([[.12,0],[.37,0],[.64,0],[.89,0]], [[.19,.64,0],[.22,.36,-.03],[.22,.09,.03],[.10,.12,0],[.10,.09,.44],[.10,.07,.88],[.10,.24,.90]]),
    kneel: mk([[.51,0],[.76,0],[1.03,0],[1.28,0]], [[.19,1.03,0],[.23,.74,0],[.25,.47,.03],[.10,.51,0],[.10,.07,0],[.10,.07,-.44],[.10,.04,-.61]]),
    prone: mk([[.12,0],[.13,.25],[.14,.52],[.13,.77]], [[.19,.14,.52],[.25,.08,.24],[.25,.05,-.04],[.10,.12,0],[.10,.08,-.44],[.10,.06,-.88],[.10,.04,-1.05]]),
    supine: mk([[.12,0],[.12,-.25],[.12,-.52],[.11,-.77]], [[.19,.12,-.52],[.30,.06,-.25],[.40,.05,.01],[.10,.12,0],[.17,.08,.43],[.24,.06,.86],[.33,.14,.95]]),
    table: mk([[.51,0],[.56,.25],[.62,.51],[.63,.76]], [[.19,.62,.51],[.19,.335,.51],[.19,.05,.51],[.10,.51,0],[.10,.07,0],[.10,.06,-.44],[.10,.04,-.61]])
  };

  // az: camera angle in degrees, 0 = from the front, 90 = from the figure's left side
  const POSES = {
    tada: { base:'stand', az:25, raw: mk([[.96,0],[1.21,0],[1.48,0],[1.73,0]], [[.19,1.48,0],[.24,1.20,0],[.28,.93,.06]].concat(legsStand)) },
    tree: { base:'stand', az:12, raw: mk([[.96,0],[1.21,0],[1.48,0],[1.73,0]],
      [[.19,1.48,0],[.17,1.76,0],[.02,2.0,0],[.10,.96,0],[.47,.74,.07],[.03,.71,.04],[0,.54,.05]],
      [[-.19,1.48,0],[-.17,1.76,0],[-.02,2.0,0],[-.10,.96,0],[-.09,.52,0],[-.07,.08,0],[-.07,.04,.17]]) },
    chair: { base:'stand', az:68, raw: mk([[.66,-.19],[.887,-.085],[1.13,.03],[1.365,.115]],
      [[.19,1.13,.03],[.19,1.40,.13],[.19,1.66,.225],[.10,.66,-.19],[.09,.47,.2],[.09,.08,0],[.09,.04,.17]]) },
    w1: { base:'stand', az:68, raw: mk([[.60,0],[.85,0],[1.12,-.02],[1.37,-.03]],
      [[.19,1.12,-.02],[.18,1.41,-.02],[.12,1.68,-.02],[.10,.60,.02],[.10,.52,.45],[.10,.08,.45],[.10,.04,.62]],
      [[-.19,1.12,-.02],[-.18,1.41,-.02],[-.12,1.68,-.02],[-.10,.60,0],[-.10,.335,-.35],[-.10,.07,-.70],[-.20,.04,-.56]]) },
    w2: { base:'stand', az:10, raw: mk([[.58,0],[.83,0],[1.10,0],[1.35,0]],
      [[.19,1.10,0],[.48,1.10,0],[.76,1.10,0],[.10,.58,0],[.54,.54,0],[.54,.08,0],[.71,.04,0]],
      [[-.19,1.10,0],[-.48,1.10,0],[-.76,1.10,0],[-.10,.58,0],[-.46,.325,0],[-.82,.07,0],[-.82,.04,.17]]) },
    w3: { base:'stand', az:72, raw: mk([[.96,0],[.97,.25],[.98,.52],[.99,.77]],
      [[.19,.98,.52],[.17,.99,.81],[.12,1.0,1.08],[.10,.96,0],[.10,.52,0],[.10,.08,0],[.10,.04,.17]],
      [[-.19,.98,.52],[-.17,.99,.81],[-.12,1.0,1.08],[-.10,.96,0],[-.10,.96,-.44],[-.10,.96,-.88],[-.10,.79,-.90]]) },
    tri: { base:'stand', az:8, raw: mk([[0,.85,0],[.23,.945,0],[.48,1.05,0],[.71,1.12,0]],
      [[.55,.875,0],[.56,.585,0],[.57,.31,0],[.10,.83,0],[.31,.455,0],[.52,.08,0],[.69,.04,0]],
      [[.41,1.225,0],[.41,1.515,0],[.41,1.795,0],[-.10,.87,0],[-.31,.47,0],[-.52,.08,0],[-.50,.04,.17]]) },
    utt: { base:'stand', az:72, raw: mk([[.95,-.03],[.86,.2],[.62,.31],[.38,.30]],
      [[.19,.62,.31],[.2,.34,.33],[.18,.07,.36],[.10,.95,-.03],[.10,.52,-.01],[.10,.08,0],[.10,.04,.17]]) },
    dog: { base:'table', az:72, raw: mk([[.85,0],[.666,.17],[.468,.353],[.285,.52]],
      [[.19,.468,.353],[.19,.255,.55],[.19,.05,.74],[.10,.85,0],[.10,.465,-.215],[.10,.08,-.43],[.10,.04,-.27]]) },
    plank: { base:'table', az:72, raw: mk([[.464,.004],[.539,.242],[.62,.5],[.67,.745]],
      [[.19,.62,.5],[.19,.335,.5],[.19,.05,.5],[.10,.464,.004],[.10,.332,-.416],[.10,.20,-.836],[.10,.04,-.76]]) },
    cobra: { base:'prone', az:70, raw: mk([[.11,0],[.22,.22],[.42,.40],[.66,.44]],
      [[.19,.42,.40],[.24,.21,.22],[.2,.05,.44],[.10,.11,0],[.10,.07,-.44],[.10,.06,-.88],[.10,.04,-1.05]]) },
    child: { base:'kneel', az:70, raw: mk([[.21,-.40],[.29,-.165],[.27,.10],[.13,.31]],
      [[.19,.27,.10],[.2,.12,.35],[.2,.05,.62],[.10,.20,-.40],[.10,.07,0],[.10,.06,-.44],[.10,.04,-.62]]) },
    bridge: { base:'supine', az:110, raw: mk([[.52,-.10],[.34,-.27],[.12,-.42],[.11,-.67]],
      [[.19,.12,-.42],[.21,.06,-.14],[.2,.05,.14],[.10,.52,-.10],[.10,.52,.34],[.10,.08,.34],[.10,.04,.51]]) },
    pas: { base:'sit', az:70, raw: mk([[.12,0],[.27,.2],[.33,.46],[.27,.70]],
      [[.19,.33,.46],[.3,.2,.70],[.14,.2,.92],[.10,.12,0],[.10,.09,.44],[.10,.07,.88],[.10,.24,.90]]) },
    lotus: { base:'sit', az:22, raw: mk([[.13,0],[.38,0],[.65,0],[.90,0]],
      [[.19,.65,0],[.3,.4,.1],[.4,.19,.26],[.10,.13,0],[.42,.09,.28],[-.02,.2,.18],[-.18,.21,.13]],
      [[-.19,.65,0],[-.3,.4,.1],[-.4,.19,.26],[-.10,.13,0],[-.42,.09,.28],[.02,.11,.27],[.18,.1,.22]]) },
    boat: { base:'sit', az:72, raw: mk([[.12,0],[.31,-.16],[.52,-.33],[.74,-.44]],
      [[.19,.52,-.33],[.2,.50,-.04],[.2,.48,.24],[.10,.13,0],[.10,.41,.34],[.10,.69,.68],[.10,.80,.82]]) },
    bow: { base:'prone', az:70, raw: mk([[.13,0],[.26,.22],[.50,.36],[.74,.43]],
      [[.19,.50,.34],[.17,.61,.085],[.13,.72,-.17],[.10,.13,0],[.14,.33,-.37],[.12,.72,-.17],[.12,.89,-.13]]) },
    sarv: { base:'supine', az:110, raw: mk([[.65,.07],[.40,.05],[.14,0],[.11,-.25]],
      [[.19,.12,0],[.2,.07,.28],[.13,.33,.17],[.10,.65,.07],[.10,1.09,.04],[.10,1.53,0],[.10,1.71,0]]) },
    camel: { base:'kneel', az:70, raw: mk([[.51,.06],[.72,-.05],[.80,-.31],[.80,-.56]],
      [[.19,.80,-.31],[.17,.52,-.37],[.11,.24,-.42],[.10,.50,.06],[.10,.07,0],[.10,.07,-.44],[.10,.04,-.61]]) },
    dancer: { base:'stand', az:72, raw: mk([[.96,0],[1.17,.14],[1.40,.28],[1.64,.34]],
      [[.19,1.40,.28],[.19,1.53,.54],[.19,1.66,.79],[.10,.96,0],[.08,.52,0],[.08,.08,0],[.08,.04,.17]],
      [[-.19,1.40,.25],[-.16,1.32,-.01],[-.12,1.25,-.27],[-.10,.96,0],[-.12,.82,-.40],[-.11,1.24,-.27],[-.11,1.41,-.24]]) },
    shava: { base:'sit', az:115, raw: BASES.supine }
  };

  // Sun salutation: twelve linked positions, placed so hands and feet stay roughly where they land
  const mirror = raw => N.map((n, i) => { const m = n.endsWith('L') ? I[n.slice(0, -1) + 'R'] : n.endsWith('R') ? I[n.slice(0, -1) + 'L'] : i; return [-raw[m][0], raw[m][1], raw[m][2]]; });
  const shift = (raw, dz) => raw.map(p => [p[0], p[1], p[2] + dz]);
  const prayer = shift(mk([[.96,0],[1.21,0],[1.48,0],[1.73,0]], [[.19,1.48,0],[.24,1.22,.08],[.03,1.30,.2]].concat(legsStand)), .14);
  const raised = shift(mk([[.96,.03],[1.21,.02],[1.47,-.04],[1.70,-.13]], [[.19,1.47,-.04],[.18,1.75,-.12],[.14,2.01,-.23]].concat(legsStand)), .14);
  const lunge = mk([[.37,0],[.50,.21],[.61,.455],[.78,.63]],
    [[.19,.61,.455],[.2,.33,.47],[.2,.05,.49],[.10,.36,.02],[.10,.50,.42],[.10,.08,.36],[.10,.04,.53]],
    [[-.19,.61,.455],[-.2,.33,.47],[-.2,.05,.49],[-.10,.37,0],[-.10,.07,-.34],[-.10,.12,-.78],[-.10,.04,-.70]]);
  const knees = mk([[.42,.07],[.30,.29],[.15,.5],[.12,.74]],
    [[.19,.15,.5],[.24,.30,.28],[.22,.05,.42],[.10,.42,.07],[.10,.07,-.20],[.10,.10,-.63],[.10,.04,-.57]]);
  const fold = shift(POSES.utt.raw, .14);
  const FLOWS = { surya: [prayer, raised, fold, lunge, POSES.plank.raw, knees, POSES.cobra.raw, shift(POSES.dog.raw, -.24), mirror(lunge), fold, raised, prayer] };
  POSES.surya = { base: 'stand', az: 72, raw: prayer, cam: { y: .9, z: 0, dist: 1.12 } };

  // Seated variations for hand gestures and breathing
  const seatCore = [[.13,0],[.38,0],[.65,0],[.90,0]];
  const legL = [[.10,.13,0],[.42,.09,.28],[-.02,.2,.18],[-.18,.21,.13]], legR = [[-.10,.13,0],[-.42,.09,.28],[.02,.11,.27],[.18,.1,.22]];
  const seat = (aL, aR) => mk(seatCore, aL.concat(legL), (aR || aL.map(p => [-p[0], p[1], p[2]])).concat(legR));
  const onKnees = [[.19,.65,0],[.3,.4,.1],[.4,.19,.26]];
  const mir = a => a.map(p => [-p[0], p[1], p[2]]);
  const seated = {
    knees: seat(onKnees),
    anjali: seat([[.19,.65,0],[.24,.42,.1],[.03,.5,.2]]),
    belly: seat([[.19,.65,0],[.3,.4,.05],[.05,.36,.16]], [[-.19,.65,0],[-.3,.42,.06],[-.05,.56,.16]]),
    nadi: seat(onKnees, [[-.19,.65,0],[-.3,.62,.2],[-.05,.84,.14]]),
    ears: seat([[.19,.65,0],[.36,.72,.1],[.14,.9,.04]])
  };
  const handCam = { y: .7, z: 0, dist: 1 };
  [['gyan', { touch: [0] }], ['akash', { touch: [1] }], ['prithvi', { touch: [2] }], ['varun', { touch: [3] }], ['prana', { touch: [2, 3] }], ['apana', { touch: [1, 2] }], ['vayu', { fold: [0] }], ['surya', { fold: [2] }]]
    .forEach(([id, hand]) => POSES[id] = { base: 'sit', az: 0, raw: seated.knees, hand, cam: handCam });
  POSES.anjali = { base: 'sit', az: 20, raw: seated.anjali };
  // breath: seconds of [in, hold, out, hold], and how far the chest and belly move
  POSES.belly = { base: 'sit', az: 55, raw: seated.belly, breath: { p: [4, 0, 6, 0], chest: .1, belly: .2 } };
  POSES.nadi = { base: 'sit', az: 30, raw: seated.nadi, breath: { p: [4, 0, 4, 0], chest: .1, belly: .1 } };
  POSES.ujjayi = { base: 'sit', az: 55, raw: seated.knees, breath: { p: [5, 0, 5, 0], chest: .13, belly: .08 } };
  POSES.bhramari = { base: 'sit', az: 25, raw: seated.ears, breath: { p: [4, 0, 8, 0], chest: .11, belly: .08 } };
  POSES.kapal = { base: 'sit', az: 60, raw: seated.knees, breath: { p: [.6, 0, .4, 0], chest: .015, belly: -.16 } };

  window.YOGA = { N, I, R, CHAIN, BASES, POSES, FLOWS, solve, lerpRaw, blend };
})();
