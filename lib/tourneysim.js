// tourneysim.js - deterministic "escape match": two balls bounce inside a rotating ring with one gap; the first ball whose centre
// leaves through the gap wins. Every wall bounce makes the ball a little bigger (up to RMAX), so the gap gets harder to hit. Normalised units (ring radius 1). Same code in node (seed search, tools/sim_tourney.js) and the page.
(function (root) {
  const BR = .11, RMAX = .23, GROW = 1.06, HG = .34, DT = 1 / 720, SAMPLE = 240;
  const wrap = a => { while (a > Math.PI) a -= 2 * Math.PI; while (a < -Math.PI) a += 2 * Math.PI; return a; };
  function match(seed, tmax = 12) {
    let s = seed; const rnd = () => { s = (s * 16807) % 2147483647; return (s - 1) / 2147483646; };
    const th0 = rnd() * 6.283, om = (rnd() < .5 ? -1 : 1) * (1 + rnd() * .5);
    const B = [0, 1].map(i => { const a = rnd() * 6.283, sp = .85 + rnd() * .2; return { x: (i ? .38 : -.38) + (rnd() - .5) * .2, y: (rnd() - .5) * .5, vx: Math.cos(a) * sp, vy: Math.sin(a) * sp, out: false, r: BR }; });
    const ev = [], pos = [[], []], rad = [[], []]; let win = -1, flag = -1, tw = null, t = 0, step = 0; const per = Math.round(1 / DT / SAMPLE);
    while (t < tmax && !(tw !== null && t > tw + 3)) {
      if (step % per === 0) B.forEach((b, i) => { pos[i].push(b.x, b.y); rad[i].push(b.r); });
      B.forEach(b => { b.x += b.vx * DT; b.y += b.vy * DT; });
      // ball-ball (equal mass, elastic) while both are inside
      const [a, b] = B, dx = b.x - a.x, dy = b.y - a.y, d = Math.hypot(dx, dy);
      if (d < a.r + b.r && !a.out && !b.out) { const nx = dx / d, ny = dy / d, rv = (b.vx - a.vx) * nx + (b.vy - a.vy) * ny;
        if (rv < 0) { a.vx += rv * nx; a.vy += rv * ny; b.vx -= rv * nx; b.vy -= rv * ny; ev.push({ t, type: 'hit' }); }
        const o = (a.r + b.r - d) / 2; a.x -= nx * o; a.y -= ny * o; b.x += nx * o; b.y += ny * o; }
      const th = th0 + om * t;
      B.forEach((q, i) => { const r = Math.hypot(q.x, q.y);
        if (q.out) { if (win === i && tw === null && r > 1 + q.r) tw = t; return; }
        if (r > 1 - q.r) { const ang = Math.atan2(q.y, q.x), diff = Math.abs(wrap(ang - th));
          if (flag < 0 && diff < HG - q.r * .95) { q.out = true; flag = i; win = i; ev.push({ t, type: 'flag', i }); return; }
          const nx = q.x / r, ny = q.y / r, vn = q.vx * nx + q.vy * ny; if (vn > 0) { q.vx -= 2 * vn * nx; q.vy -= 2 * vn * ny; const sp = Math.hypot(q.vx, q.vy), k = Math.min(2.4, sp * 1.025) / sp; q.vx *= k; q.vy *= k; if (flag < 0) q.r = Math.min(RMAX, q.r * GROW);
            ev.push({ t, type: 'wall', i, near: flag < 0 && diff < HG + .2, diff, r: q.r }); }
          q.x = nx * (1 - q.r); q.y = ny * (1 - q.r); } });
      t += DT; step++;
    }
    const near = ev.filter(e => e.type === 'wall' && e.near);
    return { seed, th0, om, win, tw, ev, pos, rad, near, nearLast2: tw === null ? 0 : near.filter(e => e.t > tw - 2.2).length };
  }
  // position of ball i at sim time t (linear interpolation of the 240 Hz samples)
  function at(M, i, t) { const P = M.pos[i], n = P.length / 2 - 1, f = Math.max(0, Math.min(n, t * SAMPLE)), k = Math.floor(f), u = f - k, k2 = Math.min(n, k + 1);
    return [P[2 * k] + (P[2 * k2] - P[2 * k]) * u, P[2 * k + 1] + (P[2 * k2 + 1] - P[2 * k + 1]) * u]; }
  function radAt(M, i, t) { const P = M.rad[i], f = Math.max(0, Math.min(P.length - 1, t * SAMPLE)); return P[Math.floor(f)]; }
  const api = { match, at, radAt, BR, HG, SAMPLE };
  if (typeof module !== 'undefined') module.exports = api; else root.TourneySim = api;
})(this);
