// sim_squeeze.js - offline physics for Satisfying #04 "the squeeze": every wall hit spawns a new ball while the arena shrinks.
// Real ball-ball collisions (spatial grid), fixed substeps, seeded -> identical every run. Writes build/satis04/sim.js:
//   window.SIM = { fps, n, frames: base64 Int16 [count, x0, y0, x1, y1, ...] per frame (x, y in 0.25 px), events: [[t, kind, i]], R: [radius per frame], vEnd }
// Usage: node tools/sim_squeeze.js
const fs = require('fs'), path = require('path');
const FPS = 30, SUB = 6, dt = 1 / (FPS * SUB), CX = 540, CY = 880, R0 = 470, R1 = 300, BR = 12.5, G = 700, CAP = 420, TMAX = 34;
let seed = 4242; const rnd = () => { seed = (seed * 16807) % 2147483647; return (seed - 1) / 2147483646; };
const X = [0], Y = [-150], VX = [380], VY = [-120], CD = [0], BORN = [0];    // ball 0 starts above centre (relative coords)
const frames = [], events = [], Rs = []; let t = 0, f = 0, done = -1;
const Rat = tt => R0 + (R1 - R0) * Math.min(1, Math.pow(tt / 28, 1.25));
function step() {
  const n = X.length, R = Rat(t), lim = R - BR;
  for (let i = 0; i < n; i++) { VY[i] += G * dt; X[i] += VX[i] * dt; Y[i] += VY[i] * dt; CD[i] -= dt; }
  // ball-ball (grid)
  const cell = BR * 2, grid = new Map(), key = (a, b) => a * 4096 + b;
  for (let i = 0; i < n; i++) { const k = key(Math.floor((X[i] + 600) / cell), Math.floor((Y[i] + 600) / cell)); let l = grid.get(k); if (!l) grid.set(k, l = []); l.push(i); }
  for (let i = 0; i < n; i++) { const gx = Math.floor((X[i] + 600) / cell), gy = Math.floor((Y[i] + 600) / cell);
    for (let a = -1; a <= 1; a++) for (let b = -1; b <= 1; b++) { const l = grid.get(key(gx + a, gy + b)); if (!l) continue;
      for (const j of l) { if (j <= i) continue; const dx = X[j] - X[i], dy = Y[j] - Y[i], d2 = dx * dx + dy * dy, m = BR * 2; if (d2 >= m * m || d2 === 0) continue;
        const d = Math.sqrt(d2), nx = dx / d, ny = dy / d, ov = (m - d) / 2; X[i] -= nx * ov; Y[i] -= ny * ov; X[j] += nx * ov; Y[j] += ny * ov;
        const rv = (VX[j] - VX[i]) * nx + (VY[j] - VY[i]) * ny; if (rv < 0) { const imp = -rv * .96; VX[i] -= imp * nx; VY[i] -= imp * ny; VX[j] += imp * nx; VY[j] += imp * ny; } } } }
  // wall: bounce with a lively kick, and spawn a new ball on a hit (per-ball cooldown)
  for (let i = 0; i < n; i++) { const d = Math.hypot(X[i], Y[i]); if (d <= lim) continue;
    const nx = X[i] / d, ny = Y[i] / d; X[i] = nx * lim; Y[i] = ny * lim; const vn = VX[i] * nx + VY[i] * ny;
    if (vn > 0) { VX[i] -= 2 * vn * nx; VY[i] -= 2 * vn * ny; const sp = Math.hypot(VX[i], VY[i]), want = Math.max(sp, 520); VX[i] *= want / sp; VY[i] *= want / sp;
      if (CD[i] <= 0 && X.length < CAP && vn > 120) { CD[i] = X.length < 12 ? 1.0 : 1.9; const a = Math.atan2(-ny, -nx) + (rnd() - .5) * 1.2, s = 420 + rnd() * 200;
        X.push(nx * (lim - BR * 2.2)); Y.push(ny * (lim - BR * 2.2)); VX.push(Math.cos(a) * s); VY.push(Math.sin(a) * s); CD.push(1.4); BORN.push(t); events.push([+t.toFixed(3), 's', X.length - 1]); } } }
}
while (t < TMAX) {
  for (let s = 0; s < SUB; s++) { step(); t += dt; }
  const n = X.length, buf = new Int16Array(1 + n * 2); buf[0] = n; for (let i = 0; i < n; i++) { buf[1 + i * 2] = Math.round(X[i] * 4); buf[2 + i * 2] = Math.round(Y[i] * 4); }
  frames.push(Buffer.from(buf.buffer).toString('base64')); Rs.push(+Rat(t).toFixed(2)); f++;
  if (done < 0 && n >= CAP) done = t;
  if (done > 0 && t > done + 1.6) break;                     // hold the packed arena for a beat, then the page plays the finale
}
const vEnd = []; for (let i = 0; i < X.length; i++) vEnd.push([Math.round(VX[i]), Math.round(VY[i])]);
const out = { fps: FPS, cx: CX, cy: CY, br: BR, n: X.length, frames, events, R: Rs, born: BORN.map(b => +b.toFixed(3)), vEnd, tFull: done };
fs.mkdirSync(path.join(__dirname, '..', 'build', 'satis04'), { recursive: true });
fs.writeFileSync(path.join(__dirname, '..', 'build', 'satis04', 'sim.js'), 'window.SIM=' + JSON.stringify(out) + ';');
console.log('frames', frames.length, 'sim s', (frames.length / FPS).toFixed(1), 'balls', X.length, 'full at', done.toFixed ? done.toFixed(1) : done, 'spawns', events.length);
const counts = []; for (let s = 0; s < frames.length; s += FPS * 3) counts.push(Buffer.from(frames[s], 'base64').readInt16LE(0)); console.log('count every 3 s', counts.join(' '));
