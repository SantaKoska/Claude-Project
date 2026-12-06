// duelsim.js - deterministic "Ball Duel": two balls with 10 hearts bounce inside a ring; items spawn and change the fight.
//   SPIKE  3.5 s: contact deals 2 and takes nothing        SHIELD: blocks the next 2 hits
//   HEART  +1 heart (max 10)                               BOLT 3 s: 1.6x speed
//   DART   fires 5 darts at the other ball (1 each)
// opts.throws = [n0, n1] and opts.ricochet = [b0, b1]: per ball, how many projectiles a DART pickup gives and how many times each
// bounces off the ring before it is spent (#12: the soldier throws 3 shields that ricochet twice). Defaults keep #10/#11 identical.
// Plain contact: the ball driving into the other (bigger closing velocity) deals 1. Normalised units, ring radius 1.
// Same code in node (seed search: tools/sim_duel.js) and in the page (satis10.html).
(function (root) {
  const BR = .14, IR = .085, DT = 1 / 240, MAXHP = 10, SPEED = 1.0;
  const TYPES = ['spike', 'shield', 'heart', 'bolt', 'dart'], WEIGHT = [.24, .2, .18, .16, .22];
  function duel(seed, tmax = 40, opts = {}) {
    const THROWS = opts.throws || [5, 5], RIC = opts.ricochet || [0, 0];
    let s = seed; const rnd = () => { s = (s * 16807) % 2147483647; return (s - 1) / 2147483646; };
    const B = [0, 1].map(i => { const a = rnd() * 6.283; return { x: i ? .45 : -.45, y: (rnd() - .5) * .4, vx: Math.cos(a) * SPEED, vy: Math.sin(a) * SPEED, hp: MAXHP, spike: -1, bolt: -1, shield: 0, dart: 0, dartT: 0, minHp: MAXHP }; });
    const pos = [[], []], ev = [], items = [], darts = []; let t = 0, nextSpawn = 1.0, lastHit = -9, lead = 0, changes = 0, end = null, winner = -1, lastBlow = null;
    const pick = () => { let u = rnd(), k = 0; while (u > WEIGHT[k] && k < 4) { u -= WEIGHT[k]; k++; } return TYPES[k]; };
    function damage(ti, n, kind, by) {
      const b = B[ti]; if (b.shield > 0) { b.shield--; ev.push({ t, type: 'block', i: ti, kind }); return; }
      const before = b.hp; b.hp = Math.max(0, b.hp - n); b.minHp = Math.min(b.minHp, b.hp); ev.push({ t, type: 'dmg', i: ti, n: before - b.hp, hp: b.hp, kind, by }); lastBlow = { t, kind, by };
      const l = Math.sign(B[0].hp - B[1].hp); if (l && lead && l !== lead) { changes++; ev.push({ t, type: 'lead', to: l > 0 ? 0 : 1 }); } if (l) lead = l;
      if (b.hp === 0 && end === null) { end = t; winner = 1 - ti; }
    }
    while (t < tmax && (end === null || t < end + 2.5)) {
      B.forEach((b, i) => pos[i].push(b.x, b.y));
      const live = end === null;
      // spawn items
      if (live && t >= nextSpawn) { nextSpawn += 1.9 + rnd() * .5; if (items.filter(it => it.got === null && t < it.t + 6).length < 2) {
        let x, y, ok = false; for (let k = 0; k < 20 && !ok; k++) { const a = rnd() * 6.283, r = Math.sqrt(rnd()) * .62; x = Math.cos(a) * r; y = Math.sin(a) * r; ok = B.every(b => Math.hypot(b.x - x, b.y - y) > .35); }
        items.push({ t, x, y, type: pick(), got: null, by: -1 }); } }
      // move
      B.forEach(b => { const k = t < b.bolt ? 1.6 : 1; b.x += b.vx * k * DT; b.y += b.vy * k * DT; });
      // walls
      B.forEach((b, i) => { const r = Math.hypot(b.x, b.y); if (r > 1 - BR) { const nx = b.x / r, ny = b.y / r, vn = b.vx * nx + b.vy * ny;
        if (vn > 0) { b.vx -= 2 * vn * nx; b.vy -= 2 * vn * ny; const j = (rnd() - .5) * .3, c = Math.cos(j), sn = Math.sin(j); [b.vx, b.vy] = [b.vx * c - b.vy * sn, b.vx * sn + b.vy * c]; ev.push({ t, type: 'wall', i }); }
        b.x = nx * (1 - BR); b.y = ny * (1 - BR); } });
      // ball vs ball
      { const [a, b] = B, dx = b.x - a.x, dy = b.y - a.y, d = Math.hypot(dx, dy);
        if (d < 2 * BR) { const nx = dx / d, ny = dy / d, ka = t < a.bolt ? 1.6 : 1, kb = t < b.bolt ? 1.6 : 1, va = (a.vx * nx + a.vy * ny) * ka, vb = -(b.vx * nx + b.vy * ny) * kb;
          if (va + vb > 0) { const rv = (b.vx - a.vx) * nx + (b.vy - a.vy) * ny; a.vx += rv * nx; a.vy += rv * ny; b.vx -= rv * nx; b.vy -= rv * ny;
            ev.push({ t, type: 'bump', x: (a.x + b.x) / 2, y: (a.y + b.y) / 2 });
            if (live && t - lastHit > .3) { lastHit = t; const sa = t < a.spike, sb = t < b.spike;
              if (sa || sb) { if (sa) damage(1, 2, 'spike', 0); if (sb) damage(0, 2, 'spike', 1); }
              else if (va > vb) damage(1, 1, 'bump', 0); else damage(0, 1, 'bump', 1); } }
          const o = (2 * BR - d) / 2; a.x -= nx * o; a.y -= ny * o; b.x += nx * o; b.y += ny * o; } }
      // items
      if (live) items.forEach(it => { if (it.got !== null || t > it.t + 6) return; B.forEach((b, i) => { if (it.got !== null || Math.hypot(b.x - it.x, b.y - it.y) > BR + IR) return; it.got = t; it.by = i;
        if (it.type === 'spike') b.spike = t + 3.5; else if (it.type === 'bolt') b.bolt = t + 3; else if (it.type === 'shield') b.shield = 2;
        else if (it.type === 'heart') b.hp = Math.min(MAXHP, b.hp + 1); else { b.dart = THROWS[i]; b.dartT = t + .2; }
        ev.push({ t, type: 'pick', i, item: it.type, hp: b.hp }); }); });
      // darts
      if (live) B.forEach((b, i) => { if (b.dart > 0 && t >= b.dartT) { const o = B[1 - i], dx = o.x - b.x, dy = o.y - b.y, d = Math.hypot(dx, dy); b.dart--; b.dartT = t + (RIC[i] ? .55 : .35);
        darts.push({ t, x: b.x + dx / d * BR, y: b.y + dy / d * BR, vx: dx / d * 2.3, vy: dy / d * 2.3, by: i, end: null, hit: false, ric: RIC[i], segs: null }); if (RIC[i]) { const q = darts[darts.length - 1]; q.cx = q.x; q.cy = q.y; q.cvx = q.vx; q.cvy = q.vy; q.segs = [{ t, x: q.x, y: q.y, vx: q.vx, vy: q.vy }]; } ev.push({ t, type: 'shoot', i }); } });
      darts.forEach(dt => { if (dt.end !== null || !dt.ric) return; dt.cx += dt.cvx * DT; dt.cy += dt.cvy * DT; const o = B[1 - dt.by], r = Math.hypot(dt.cx, dt.cy);
        if (Math.hypot(o.x - dt.cx, o.y - dt.cy) < BR + .05 && end === null) { dt.end = t; dt.hit = true; damage(1 - dt.by, 1, 'dart', dt.by); }
        else if (r > .95) { if (dt.segs.length > dt.ric) { dt.end = t; return; } const nx = dt.cx / r, ny = dt.cy / r, vn = dt.cvx * nx + dt.cvy * ny; dt.cvx -= 2 * vn * nx; dt.cvy -= 2 * vn * ny; dt.cx = nx * .95; dt.cy = ny * .95;
          dt.segs.push({ t, x: dt.cx, y: dt.cy, vx: dt.cvx, vy: dt.cvy }); ev.push({ t, type: 'ricochet', i: dt.by, x: dt.cx, y: dt.cy }); } });
      darts.forEach(dt => { if (dt.end !== null || dt.ric) return; const T = t - dt.t, x = dt.x + dt.vx * T, y = dt.y + dt.vy * T, o = B[1 - dt.by];
        if (Math.hypot(o.x - x, o.y - y) < BR + .02 && end === null) { dt.end = t; dt.hit = true; damage(1 - dt.by, 1, 'dart', dt.by); } else if (Math.hypot(x, y) > .99) dt.end = t; });
      t += DT;
    }
    return { seed, pos, ev, items, darts, end, winner, changes, minHp: winner >= 0 ? B[winner].minHp : 0, finalHp: winner >= 0 ? B[winner].hp : 0, lastBlow, T: t };
  }
  function at(D, i, t) { const P = D.pos[i], n = P.length / 2 - 1, f = Math.max(0, Math.min(n, t / DT)), k = Math.floor(f), u = f - k, k2 = Math.min(n, k + 1);
    return [P[2 * k] + (P[2 * k2] - P[2 * k]) * u, P[2 * k + 1] + (P[2 * k2 + 1] - P[2 * k + 1]) * u]; }
  function dartAt(dt, t) { if (!dt.segs) return [dt.x + dt.vx * (t - dt.t), dt.y + dt.vy * (t - dt.t)]; let g = dt.segs[0]; for (const q of dt.segs) if (q.t <= t) g = q; return [g.x + g.vx * (t - g.t), g.y + g.vy * (t - g.t)]; }
  const api = { duel, at, dartAt, BR, IR, MAXHP };
  if (typeof module !== 'undefined') module.exports = api; else root.DuelSim = api;
})(this);
