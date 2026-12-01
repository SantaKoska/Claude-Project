// ringsim.js - deterministic "ball escapes spinning rings" simulation (satisfying-physics series).
// Pure function: same parameters -> identical result in node (for tuning) and in the page (for rendering).
//   const S = ringSim(P);  S.frames[i] = { x, y, active, rot[] } at 30 fps;  S.events = [{ t, type: 'bounce'|'break', ring, x, y }]
(function (root) {
  function ringSim(P) {
    const N = P.rings, dt = 1 / 600, fps = P.fps || 30, cx = P.cx, cy = P.cy;
    const R = i => P.r0 + i * P.dr;                                    // ring i radius (0 = innermost)
    const gap = i => P.gap0 + (P.gap1 - P.gap0) * i / (N - 1);         // gap width (rad)
    const om = i => (i % 2 ? -1 : 1) * (P.w0 + P.w1 * i / (N - 1));    // angular speed (rad/s), alternating
    const ph = i => (i * 2.399963) % (Math.PI * 2);                    // golden-angle start phase
    let x = cx + P.vx0 * 0, y = cy, vx = P.vx0, vy = P.vy0, t = 0, active = 0, f = 0, lastBounce = -1;
    const frames = [], events = [], br = new Array(N).fill(-1);
    const rotAt = (i, tt) => ph(i) + om(i) * tt;
    const wrap = a => { a %= Math.PI * 2; return a < 0 ? a + Math.PI * 2 : a; };
    const push = () => { const rot = []; for (let i = 0; i < N; i++) rot.push(rotAt(i, t)); frames.push({ x, y, active, rot, t }); };
    push(); f = 1;
    const tMax = P.tMax || 90;
    while (t < tMax && active <= N) {
      vy += P.g * dt; x += vx * dt; y += vy * dt; t += dt;
      if (active < N) {
        const dx = x - cx, dy = y - cy, d = Math.hypot(dx, dy), Rr = R(active) - P.ball;
        if (d >= Rr) {
          const a = Math.atan2(dy, dx), rel = wrap(a - rotAt(active, t));        // the gap is centred at angle 0 of the ring's frame
          const half = gap(active) / 2;
          if (rel < half || rel > Math.PI * 2 - half) {                          // through the gap: the ring breaks
            if (br[active] < 0) { br[active] = t; events.push({ t, type: 'break', ring: active, x, y }); active++; }
          } else {                                                               // bounce: reflect, keep the energy lively
            const nx = dx / d, ny = dy / d, vn = vx * nx + vy * ny;
            if (vn > 0) { vx -= 2 * vn * nx; vy -= 2 * vn * ny;
              const sp = Math.hypot(vx, vy), want = Math.min(P.vmax, Math.max(P.vmin, sp * P.boost)); vx *= want / sp; vy *= want / sp;
              // a small tangential kick from the spinning ring
              const tx = -ny, ty = nx, k = om(active) * R(active) * P.drag; vx += tx * k; vy += ty * k;
              x = cx + nx * Rr * .999; y = cy + ny * Rr * .999;
              if (t - lastBounce > .03) { events.push({ t, type: 'bounce', ring: active, x, y }); lastBounce = t; }
            }
          }
        }
      } else if (t > br[N - 1] + (P.outro || 3)) break;
      while (t >= f / fps) { push(); f++; }
    }
    return { frames, events, br, R, gap, om, rotAt, duration: frames.length / fps, P };
  }
  if (typeof module !== 'undefined') module.exports = { ringSim }; else root.ringSim = ringSim;
})(this);
