// Bar chart race of estimated all-time app downloads, month by month (lib/app_race_data.js). Canvas 2D, time-only render.
// AppRaceRun({ store: 'play'|'ios', end: { big, l1, l2 } }) sets window.seek / DURATION / SFX / CONFIG / READY.
window.AppRaceRun = async function (opt) {
const CFG = JSON.parse(document.getElementById('config').textContent), SFX = [];
const sfx = (type, t, gain = 1, extra = {}) => SFX.push(Object.assign({ type, t: +Math.max(0, t).toFixed(3), gain }, extra));
await document.fonts.load('900 80px Inter', 'GOOGLE PLAY APP STORE 0123456789 BMK'); await document.fonts.load('700 40px Inter', 'abc');
await document.fonts.load('60px "Noto Color Emoji"', '👑');
const clamp = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v)), lerp = (a, b, u) => a + (b - a) * u, sm = u => { u = clamp(u); return u * u * (3 - 2 * u); };
const B = AppRace.build(opt.store), N = B.N, A = B.apps;
const MON = ['JAN', 'FEB', 'MAR', 'APR', 'MAY', 'JUN', 'JUL', 'AUG', 'SEP', 'OCT', 'NOV', 'DEC'];
const cv = document.getElementById('c'), g = cv.getContext('2d');
// ---------------- time map: month position p in [0, N]
const T0 = 0, T1 = T0 + 3.2, T2 = 38.5, HOLD = 44.5, DUR = HOLD;
const pA = Math.max(1, AppRace.mi('2011-01') - B.m0);
const P = t => {
  if (t <= T0) return 1;
  if (t <= T1) return 1 + (pA - 1) * (t - T0) / (T1 - T0);
  if (t <= T2) { const u = (t - T1) / (T2 - T1); return pA + (N - pA) * u * (1.3 - .3 * u); }
  return N;
};
const val = (a, p) => { if (p <= 0) return 0; const i = Math.min(N, p), k = Math.floor(i), f = i - k; const c0 = k === 0 ? 0 : a.cum[k - 1], c1 = k >= N ? a.cum[N - 1] : a.cum[k]; return lerp(c0, c1, f); };
const order = p => A.map((a, i) => [i, val(a, p)]).sort((x, y) => y[1] - x[1] || x[0] - y[0]);
const rankAt = t => { const o = order(P(t)), r = new Array(A.length); o.forEach(([i], k) => r[i] = k); return r; };
// smoothed rank: mean of the rank over the last 0.36 s (deterministic, gives sliding swaps)
const sRank = t => { const acc = new Array(A.length).fill(0), K = 12; for (let k = 0; k < K; k++) { const r = rankAt(Math.max(0, t - k * .03)); r.forEach((v, i) => acc[i] += v); } return acc.map(v => v / K); };
const fmt = v => v >= 1000 ? (v / 1000).toFixed(2) + 'B' : v >= 1 ? Math.round(v) + 'M' : (v * 1000 >= 1 ? Math.round(v * 1000) + 'K' : '0');
// ---------------- events from the data: leader changes, billion milestones, year ticks
const EV = { lead: [], mile: [] }; let prevL = -1; const mileDone = new Set();
for (let t = T0; t <= T2 + .001; t += 1 / 60) {
  const o = order(P(t)), L = o[0][0];
  if (o[0][1] > 0 && L !== prevL) { if (prevL >= 0) EV.lead.push({ t, i: L }); prevL = L; }
  const lv = o[0][1], b = Math.floor(lv / 1000);
  if (b >= 1 && !mileDone.has(b)) { mileDone.add(b); EV.mile.push({ t, b, i: L }); }
}
for (let y = 0; y < 30; y++) { const m = (Math.floor(B.m0 / 12) + y + 1) * 12 - B.m0; if (m <= 0 || m > N) continue; let lo = T0, hi = T2; for (let k = 0; k < 40; k++) { const mid = (lo + hi) / 2; if (P(mid) < m) lo = mid; else hi = mid; } sfx('tick', hi, .32); }
EV.lead.forEach(e => { sfx('whoosh', e.t - .12, .8); sfx('sting', e.t, .85); });
EV.mile.forEach(e => sfx('chime', e.t, .5));
// overtakes inside the top 5 (not leader changes): soft pops, at most one per 0.5 s
{ let last = -9, prev = rankAt(T0); for (let t = T0; t <= T2; t += 1 / 30) { const r = rankAt(t); let sw = false; r.forEach((v, i) => { if (v < 5 && v < prev[i] && v > 0) sw = true; }); if (sw && t - last > .5) { sfx('pop', t, .35); last = t; } prev = r; } }
 sfx('riser', T2 - 2.4, .6); sfx('boom', T2 + .05, .9); sfx('shimmer', T2 + .4, .6); sfx('chime', T2 + 1.1, .55);
// ---------------- drawing helpers
const rr = (x, y, w, h, r) => { r = Math.min(r, h / 2, w / 2); g.beginPath(); g.moveTo(x + r, y); g.arcTo(x + w, y, x + w, y + h, r); g.arcTo(x + w, y + h, x, y + h, r); g.arcTo(x, y + h, x, y, r); g.arcTo(x, y, x + w, y, r); g.closePath(); };
const hex = (c, a) => { const n = parseInt(c.slice(1), 16); return `rgba(${n >> 16},${(n >> 8) & 255},${n & 255},${a})`; };
const light = c => { const n = parseInt(c.slice(1), 16); return ((n >> 16) * .299 + ((n >> 8) & 255) * .587 + (n & 255) * .114) > 170; };
const shade = (c, k) => { const n = parseInt(c.slice(1), 16); const f = v => Math.round(clamp(v * k, 0, 255)); return `rgb(${f(n >> 16)},${f((n >> 8) & 255)},${f(n & 255)})`; };
const ROW0 = 372, ROWH = 88, BH = 70, BX = 168, BMAX = 600, SHOW = 10;
const LOGO = {}; for (const [k, d] of Object.entries(window.APP_LOGOS || {})) LOGO[k] = new Path2D(d);
// tile look per app, close to each real app icon: [tile fill, glyph fill, extra]
const LOOK = {
  Facebook: ['#fff', '#0866FF'], WhatsApp: ['#25D366', '#fff'], Instagram: ['ig', '#fff'], TikTok: ['#000', 'tt'],
  Messenger: ['#fff', 'msg'], Snapchat: ['#FFFC00', 'snap'], Telegram: ['#fff', '#26A5E4'], YouTube: ['#fff', '#FF0000'],
  'Google Maps': ['#fff', '#EA4335'], Zoom: ['#0B5CFF', '#fff', .9], ChatGPT: ['#000', '#fff']
};
function icon(a, x, y, s) {
  const L = LOOK[a.name], P2 = LOGO[a.name];
  g.save(); rr(x, y, s, s, s * .25);
  if (!L || !P2) {
    const ig = g.createLinearGradient(x, y, x + s, y + s); ig.addColorStop(0, shade(a.color, 1.12)); ig.addColorStop(1, shade(a.color, .72)); g.fillStyle = ig; g.fill();
    g.fillStyle = light(a.color) ? '#111' : '#fff'; g.font = `900 ${s * .56}px Inter`; g.textAlign = 'center'; g.fillText(a.name[0], x + s / 2, y + s * .7); g.restore(); return;
  }
  if (L[0] === 'ig') { const gr = g.createLinearGradient(x, y + s, x + s, y); gr.addColorStop(0, '#FEDA75'); gr.addColorStop(.3, '#FA7E1E'); gr.addColorStop(.6, '#D62976'); gr.addColorStop(1, '#4F5BD5'); g.fillStyle = gr; }
  else g.fillStyle = L[0];
  g.fill(); g.clip();
  const k = s * (L[2] || .62) / 24, ox = x + (s - 24 * k) / 2, oy = y + (s - 24 * k) / 2;
  const glyph = (fill, dx = 0, dy = 0) => { g.save(); g.translate(ox + dx, oy + dy); g.scale(k, k); g.fillStyle = fill; g.fill(P2); g.restore(); };
  if (L[1] === 'tt') { glyph('#25F4EE', -s * .025, -s * .02); glyph('#FE2C55', s * .025, s * .02); glyph('#fff'); }
  else if (L[1] === 'msg') { const gr = g.createLinearGradient(x, y + s, x + s, y); gr.addColorStop(0, '#0099FF'); gr.addColorStop(.6, '#A033FF'); gr.addColorStop(1, '#FF5280'); glyph(gr); }
  else if (L[1] === 'snap') { g.save(); g.translate(ox, oy); g.scale(k, k); g.fillStyle = '#fff'; g.fill(P2); g.lineWidth = 1.3; g.strokeStyle = '#000'; g.stroke(P2); g.restore(); }
  else glyph(L[1]);
  g.restore();
  g.save(); rr(x, y, s, s, s * .25); g.strokeStyle = 'rgba(255,255,255,.18)'; g.lineWidth = 1.5; g.stroke(); g.restore();
}
function bg(t) {
  const gr = g.createLinearGradient(0, 0, 0, 1920); gr.addColorStop(0, '#0B1024'); gr.addColorStop(.55, '#0A0E1E'); gr.addColorStop(1, '#05070F');
  g.fillStyle = gr; g.fillRect(0, 0, 1080, 1920);
  const rg = g.createRadialGradient(540, 760, 50, 540, 760, 900); rg.addColorStop(0, 'rgba(70,90,200,.16)'); rg.addColorStop(1, 'rgba(0,0,0,0)'); g.fillStyle = rg; g.fillRect(0, 0, 1080, 1920);
}
function header(t) {
  const a = 1, dy = 0;
  g.save(); g.globalAlpha = a; g.translate(0, dy);
  g.font = '900 54px Inter'; g.textBaseline = 'alphabetic'; g.textAlign = 'left';
  const lab = B.label, w = g.measureText(lab).width;
  rr(60, 246, w + 100, 82, 22); g.fillStyle = 'rgba(255,255,255,.07)'; g.fill(); g.strokeStyle = 'rgba(255,255,255,.16)'; g.lineWidth = 2; g.stroke();
  g.fillStyle = opt.store === 'play' ? '#34D17A' : '#4FA3FF'; g.beginPath(); g.arc(98, 287, 13, 0, 7); g.fill();
  g.fillStyle = '#fff'; g.fillText(lab, 128, 306);
  g.font = '700 30px Inter'; g.fillStyle = 'rgba(220,228,255,.62)'; g.fillText('ALL-TIME DOWNLOADS', 60 + w + 124, 299);
  g.restore();
}
function row(a, i, y, v, scale, alpha, isLead, t, pulse) {
  if (alpha <= .01) return;
  g.save(); g.globalAlpha = alpha;
  const w = Math.max(10, BMAX * v / scale);
  // icon tile: real app glyph (lib/app_logos.js) on its app-icon style tile, else a letter tile
  icon(a, 64, y + 3, 64);
  // bar
  rr(BX, y, w, BH, 14); const bgd = g.createLinearGradient(0, y, 0, y + BH); bgd.addColorStop(0, shade(a.color, 1.15)); bgd.addColorStop(1, shade(a.color, .78)); g.fillStyle = bgd; g.fill();
  g.save(); rr(BX, y, w, BH, 14); g.clip(); g.fillStyle = 'rgba(255,255,255,.18)'; g.fillRect(BX, y, w, BH * .38);
  if (pulse > 0) { g.fillStyle = `rgba(255,255,255,${.5 * pulse})`; g.fillRect(BX, y, w, BH); }
  g.restore();
  if (isLead) { g.save(); g.shadowColor = hex(a.color, .9); g.shadowBlur = 28; rr(BX, y, w, BH, 14); g.strokeStyle = 'rgba(255,255,255,.75)'; g.lineWidth = 3; g.stroke(); g.restore(); }
  // name inside bar (or after it when the bar is short)
  g.font = '800 34px Inter'; g.textAlign = 'left'; const nw = g.measureText(a.name).width;
  const inside = w > nw + 40;
  g.fillStyle = inside ? (light(a.color) ? '#141414' : '#fff') : '#fff';
  const nx = inside ? BX + 20 : BX + w + 16; g.fillText(a.name, nx, y + 47);
  g.font = '800 32px Inter'; g.fillStyle = 'rgba(235,240,255,.92)';
  const vx = inside ? BX + w + 16 : nx + nw + 18; g.fillText(fmt(v), vx, y + 47);
  if (isLead) { g.font = '40px "Noto Color Emoji"'; const vw = g.measureText('').width; g.font = '800 32px Inter'; const tw = g.measureText(fmt(v)).width; g.font = '38px "Noto Color Emoji"'; if (vx + tw + 60 < 940) g.fillText('👑', vx + tw + 12, y + 49); }
  g.restore();
}
function render(t) {
  bg(t); header(t);
  const p = P(t), sr = sRank(t), vals = A.map(a => val(a, p));
  const top = Math.max(...vals), scale = Math.max(60, top * 1.0);
  const r0 = rankAt(t), lead = r0.indexOf(0);
  // gridlines with value ticks
  const step = [10, 20, 50, 100, 200, 500, 1000, 2000, 5000].find(s => scale / s <= 4.5) || 5000;
  g.save(); g.font = '600 22px Inter'; g.textAlign = 'center';
  for (let v = step; v < scale * 1.02; v += step) { const x = BX + BMAX * v / scale; g.strokeStyle = 'rgba(255,255,255,.07)'; g.lineWidth = 2; g.beginPath(); g.moveTo(x, ROW0 - 18); g.lineTo(x, ROW0 + SHOW * ROWH - 10); g.stroke(); g.fillStyle = 'rgba(200,210,255,.38)'; g.fillText(fmt(v), x, ROW0 - 26); }
  g.restore();
  const endU = sm((t - T2 - .6) / .8);
  const order2 = A.map((a, i) => i).sort((x, y) => sr[y] - sr[x]);
  order2.forEach(i => {
    const rk = sr[i]; if (rk > SHOW) return;
    const y = ROW0 + rk * ROWH, al = clamp(SHOW - rk) * (vals[i] > 0 ? 1 : 0);
    const fade = r0[i] >= 2 ? lerp(1, .22, endU) : 1;
    let pulse = 0; EV.lead.forEach(e => { if (e.i === i) pulse = Math.max(pulse, 1 - clamp((t - e.t) / .5)) * (t >= e.t ? 1 : 0); });
    row(A[i], i, y, vals[i], scale, al * fade, i === lead && vals[i] > 0, t, pulse);
  });
  // date counter
  const mi = Math.min(N - 1, Math.floor(p)), abs = B.m0 + mi, yr = Math.floor(abs / 12), mo = abs % 12;
  g.save(); g.textAlign = 'right';
  g.font = '800 46px Inter'; g.fillStyle = 'rgba(220,228,255,.7)'; g.fillText(MON[mo], 930, 1360);
  g.font = '900 168px Inter'; g.fillStyle = '#fff'; g.shadowColor = 'rgba(120,150,255,.35)'; g.shadowBlur = 24; g.fillText(String(yr), 936, 1486);
  g.restore();
  // leader panel
  if (vals[lead] > 0) {
    g.save(); const la = A[lead]; let fl = 0; EV.lead.forEach(e => { if (t >= e.t) fl = Math.max(fl, 1 - clamp((t - e.t) / .7)); });
    const sc = 1 + .12 * fl; g.translate(64, 1326); g.scale(sc, sc);
    g.font = '700 26px Inter'; g.fillStyle = 'rgba(220,228,255,.6)'; g.fillText('No. 1 RIGHT NOW', 0, 24);
    g.font = '900 64px Inter'; g.fillStyle = la.color === '#FFE600' ? '#FFE600' : shade(la.color, 1.25); g.fillText(la.name, 0, 96);
    g.font = '800 40px Inter'; g.fillStyle = '#fff'; g.fillText(fmt(vals[lead]) + ' downloads', 0, 148);
    g.restore();
  }
  // milestone pop
  EV.mile.forEach(e => { const u = (t - e.t) / 1.1; if (u < 0 || u > 1) return; g.save(); g.globalAlpha = 1 - u; g.font = '900 56px Inter'; g.textAlign = 'center'; g.fillStyle = '#FFD84D'; g.fillText(e.b + ' BILLION', 540, 1296 - 20 * u); g.restore(); });
  // footnote
  g.save(); g.font = '600 23px Inter'; g.fillStyle = 'rgba(200,210,240,.5)'; g.fillText('ESTIMATES · based on Sensor Tower / AppMagic reports', 64, 1512); g.restore();
  // ending card
  if (t > T2 + .6) {
    const u = sm((t - T2 - .9) / .7), E = opt.end;
    g.save(); g.globalAlpha = u; g.translate(0, (1 - u) * 40);
    rr(64, 610 + 2 * ROWH, 876, 470, 34); g.fillStyle = 'rgba(8,12,30,.88)'; g.fill(); g.strokeStyle = 'rgba(255,216,77,.55)'; g.lineWidth = 3; g.stroke();
    g.textAlign = 'center'; g.font = '700 32px Inter'; g.fillStyle = 'rgba(220,228,255,.7)'; g.fillText('DECEMBER 2026', 502, 860);
    g.font = '900 78px Inter'; g.fillStyle = '#FFD84D'; E.big.forEach((s, k) => g.fillText(s, 502, 950 + k * 86));
    g.font = '800 40px Inter'; g.fillStyle = '#fff'; g.fillText(E.l1, 502, 950 + E.big.length * 86 + 20);
    g.font = '600 32px Inter'; g.fillStyle = 'rgba(220,228,255,.75)'; g.fillText(E.l2, 502, 950 + E.big.length * 86 + 74);
    g.restore();
  }
  // fade from black at start? bright first frame wanted: no fade
}
const tl = gsap.timeline({ paused: true }); tl.to({}, { duration: DUR });
window.seek = tt => { tt = Math.max(0, Math.min(DUR, tt)); tl.seek(tt, false); render(tt); };
render(0); window.DURATION = DUR; window.SFX = SFX.sort((a, b) => a.t - b.t); window.CONFIG = CFG; window.EV = EV; window.READY = true;
const q = new URLSearchParams(location.search); if (q.has('t')) window.seek(parseFloat(q.get('t')));
};
