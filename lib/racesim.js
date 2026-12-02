// racesim.js - deterministic "layer race": two balls bounce down through N layers each; every impact damages the layer;
// a broken layer drops the ball to the next. Same function in node (seed search) and in the page.
(function (root) {
  function lane(seed, N, opts) {
    let s = seed; const rnd = () => { s = (s * 16807) % 2147483647; return (s - 1) / 2147483646; };
    const hpOf = i => (opts.hpCurve ? opts.hpCurve(i) : 1) * (2 + Math.floor(rnd() * 4));
    const ev = []; let t = opts.t0 || .25, hp = hpOf(0), i = 0;
    while (i < N) { const dt = .26 + rnd() * .12; t += dt; const dmg = 1 + Math.floor(rnd() * 3); hp -= dmg;
      if (hp <= 0) { ev.push({ t, type: 'break', layer: i }); i++; t += .1; if (i < N) hp = hpOf(i); }
      else ev.push({ t, type: 'hit', layer: i, hp }); }
    return { ev, finish: ev[ev.length - 1].t };
  }
  function depthAt(L, t) { let d = 0; for (const e of L.ev) { if (e.t > t) break; if (e.type === 'break') d = e.layer + 1; } return d; }
  function race(seedA, seedB, N, opts = {}) { const A = lane(seedA, N, opts), B = lane(seedB, N, opts); return { A, B, N }; }
  function stats(R) { let lead = 0, changes = 0; const T = Math.max(R.A.finish, R.B.finish);
    for (let t = 1; t < T; t += .1) { const a = depthAt(R.A, t), b = depthAt(R.B, t), l = a > b ? 1 : b > a ? -1 : 0; if (l && lead && l !== lead) changes++; if (l) lead = l; }
    return { changes, gap: Math.abs(R.A.finish - R.B.finish), finish: Math.min(R.A.finish, R.B.finish), winner: R.A.finish < R.B.finish ? 'A' : 'B' }; }
  const api = { lane, race, stats, depthAt };
  if (typeof module !== 'undefined') module.exports = api; else root.RaceSim = api;
})(this);
