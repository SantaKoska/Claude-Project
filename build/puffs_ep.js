// ================================================================= EGG PUFFS (split EP23: where a ₹25 egg puff goes, and why only half an egg)
// facts + sources: growth/split_23_puffs_script.md. No drawn food (owner rule): a bakery price card and a plain egg shell (split in halves).
const D = $('defs');
const grad = (tag, id, at, stops) => { el(tag, Object.assign({ id }, at), D).innerHTML = stops.map(([o, c, op]) => `<stop offset="${o}" stop-color="${c}"${op != null ? ` stop-opacity="${op}"` : ''}/>`).join(''); };
grad('linearGradient', 'barShine', { x1: 0, y1: 0, x2: 1, y2: 0 }, [[0, '#FFFFFF', .3], [.5, '#FFFFFF', 0], [1, '#000000', .14]]);
grad('radialGradient', 'eggG', { cx: .38, cy: .3, r: .8 }, [[0, '#FFFFFF'], [.55, '#F6F1E8'], [1, '#D9CDB8']]);
const CR = JSON.parse(document.getElementById('credits').textContent);
const PH = n => 'assets/split23/' + n + '.jpg';
const RED = '#D7262E', GREEN = '#2E9E5B', ORANGE = '#F28C28', BLUE = '#4F8DF5', PURPLE = '#8A63D2', INK = '#14182B', EGG = '#F6D365', PASTRY = '#E0A458';

// ---------------------------------------------------------------- props
let EGGN = 0;
function egg(parent, x, y, s = 1) { const W = el('g', {}, parent); const g = el('g', { transform: `translate(${x} ${y}) scale(${s})` }, W);
  const path = 'M 0 -130 C 70 -130 105 -30 105 30 C 105 95 60 135 0 135 C -60 135 -105 95 -105 30 C -105 -30 -70 -130 0 -130 Z';
  el('ellipse', { cx: 0, cy: 145, rx: 120, ry: 18, fill: 'url(#softShadow)' }, g);
  const id = 'egg' + (EGGN++); const cl = el('clipPath', { id: id + 'L' }, D); el('rect', { x: -130, y: -150, width: 130, height: 300 }, cl);
  const cr = el('clipPath', { id: id + 'R' }, D); el('rect', { x: 0, y: -150, width: 130, height: 300 }, cr);
  const L = el('g', {}, g); const L2 = el('g', { 'clip-path': `url(#${id}L)` }, L); el('path', { d: path, fill: 'url(#eggG)', stroke: '#C9BCA3', 'stroke-width': 3 }, L2);
  const R = el('g', {}, g); const R2 = el('g', { 'clip-path': `url(#${id}R)` }, R); el('path', { d: path, fill: 'url(#eggG)', stroke: '#C9BCA3', 'stroke-width': 3 }, R2);
  const cut = el('line', { x1: 0, y1: -140, x2: 0, y2: 145, stroke: RED, 'stroke-width': 5, 'stroke-dasharray': '12 10', opacity: 0 }, g);
  W.L = L; W.R = R; W.cut = cut; return W; }
function priceCard(parent, x, y, s = 1) { const W = el('g', {}, parent); const g = el('g', { transform: `translate(${x} ${y}) scale(${s})` }, W);
  el('rect', { x: -230, y: -150, width: 460, height: 300, rx: 28, fill: '#FFFFFF', filter: 'url(#shadow)' }, g);
  el('path', { d: 'M -230 -100 L -230 -122 Q -230 -150 -202 -150 L 202 -150 Q 230 -150 230 -122 L 230 -100 Z', fill: RED }, g);
  text(g, 0, -124, 'BAKERY', 26, '#FFFFFF', 'middle', { 'letter-spacing': 6 });
  text(g, 0, -30, 'മുട്ട പഫ്സ്', 60, INK, 'middle', { 'font-family': 'Anek' });
  text(g, 0, 70, '₹25', 100, RED, 'middle', { 'font-weight': 900 });
  return W; }

// ================================================================= SETS
const SETS2 = $('sets');
const hSet = el('g', {}, SETS2);
const hCard = priceCard(hSet, 540, 770);
const hEgg = egg(hSet, 540, 1080, .8);
const hHalf = pill(hSet, 540, 1260, '½ മുട്ട മാത്രം', { size: 48, bg: C.lime, fg: INK });
const hOurs = pill(hSet, 540, 1370, 'ഓൺലൈൻ വിലകൾ · ഞങ്ങളുടെ കൂട്ടൽ', { size: 30, bg: '#FFFFFF', fg: '#5A6070', pad: 24 });
const hEx = pill(hSet, 540, 1450, 'EXAMPLE · APPROX.', { size: 22, bg: '#FFFFFF', fg: '#5A6070', pad: 20 });

// split: ₹25 stacked by rupees
const iSet = el('g', { opacity: 0 }, SETS2);
const iT1 = el('g', {}, iSet); titleBar(iT1, 540, 296, '₹25 പഫ്സ്', 'എവിടെ പോകുന്നു?', { bigSize: 100, gap: 118 });
const iT2 = el('g', { opacity: 0 }, iSet); titleBar(iT2, 540, 296, 'ചെലവ് ≈ ₹15', 'ബേക്കറിക്ക് ₹10', { bigSize: 110, gap: 124 });
const BARS = [ // bottom -> top
  { v: 4, col: EGG, name: '½ മുട്ട ₹4', fg: INK },
  { v: 6, col: PASTRY, name: 'മൈദ + വനസ്പതി ₹6' },
  { v: 2, col: ORANGE, name: 'ഉള്ളി, മസാല ₹2' },
  { v: 1, col: BLUE, name: 'ഓവൻ, ഗ്യാസ് ₹1' },
  { v: 2, col: PURPLE, name: 'ശമ്പളം ₹2' },
  { v: 10, col: GREEN, name: 'ബേക്കറിക്ക് ₹10' }];
const BK = 27, BX = 200, BBASE = 1370, BW = 200;
let cum = 0, prevLy = 1e9; const GROW = [];
BARS.forEach((b, i) => { const h = b.v * BK; const y1 = BBASE - cum - h - i * 8; cum += h; b.y1 = y1; b.h = h; b.base = y1 + h;
  const W0 = el('g', {}, iSet); const g = el('g', {}, W0);
  el('rect', { x: BX - BW / 2 + 10, y: y1 + 10, width: BW, height: h, rx: 8, fill: '#000', opacity: .14 }, g);
  el('rect', { x: BX - BW / 2, y: y1, width: BW, height: h, rx: 8, fill: b.col }, g); el('rect', { x: BX - BW / 2, y: y1, width: BW, height: h, rx: 8, fill: 'url(#barShine)' }, g);
  b.W = W0; b.g = g;
  const cy = y1 + h / 2; const ly = Math.min(cy, prevLy - 78); prevLy = ly; b.lab = el('g', {}, iSet);
  el('polyline', { points: `${BX + BW / 2},${cy} ${BX + BW / 2 + 24},${cy} ${BX + BW / 2 + 48},${ly} ${BX + BW / 2 + 60},${ly}`, stroke: C.navy, 'stroke-width': 4, fill: 'none' }, b.lab);
  el('circle', { cx: BX + BW / 2, cy, r: 8, fill: C.lime, stroke: C.navy, 'stroke-width': 3 }, b.lab);
  pill(b.lab, BX + BW / 2 + 64, ly, b.name, { size: 40, bg: i === 5 ? C.lime : C.navy, fg: i === 5 ? INK : '#FFFFFF', anchor: 'start', pad: 22 });
});
const iMore = pill(iSet, 760, BARS[1].y1 - 70, 'പേസ്ട്രി > മുട്ട', { size: 38, bg: '#FFD23F', fg: INK });
const iOps = pill(iSet, 330, BARS[5].y1 - 46, 'വാടക · കറന്റ്', { size: 30, bg: '#FFFFFF', fg: INK, pad: 24 });
const iEx = pill(iSet, 540, 1480, 'EXAMPLE · APPROX. · OUR CALCULATION', { size: 22, bg: '#FFFFFF', fg: '#5A6070', pad: 20 });

// twist: half egg vs a whole egg -> the bakery's ₹10 becomes ₹6
const tSet = el('g', { opacity: 0 }, SETS2);
const tT1 = el('g', {}, tSet); titleBar(tT1, 540, 296, 'ഒരു കൗതുകം', 'മുട്ട മുഴുവൻ?', { bigSize: 130, gap: 128, barFill: '#FFD23F' });
const TC = [{ x: 290, lab: '½ മുട്ട', keep: 10 }, { x: 790, lab: '1 മുട്ട', keep: 6 }];
const TBASE = 1320, TK = 26, TW = 180;
TC.forEach((c, i) => { c.g = el('g', {}, tSet);
  el('rect', { x: c.x - 220, y: 545, width: 440, height: 860, rx: 34, fill: i ? '#FFF3F0' : '#FFFFFF', filter: 'url(#shadow)' }, c.g);
  c.egg = egg(c.g, c.x, 690, .58); if (!i) { c.egg.R.setAttribute('opacity', .12); c.egg.cut.setAttribute('opacity', 1); }
  text(c.g, c.x, 840, c.lab, 48, INK, 'middle', { 'font-family': 'Anek' });
  c.bar = el('rect', { x: c.x - TW / 2, y: TBASE - 10 * TK, width: TW, height: 10 * TK, rx: 12, fill: GREEN }, c.g);
  c.num = text(c.g, c.x, TBASE - 10 * TK - 46, '₹10', 70, GREEN, 'middle', { 'font-weight': 900 });
  text(c.g, c.x, TBASE + 44, 'ബേക്കറിക്ക്', 34, '#5A6070', 'middle', { 'font-family': 'Anek' }); });
const KEEP = { v: 10 };
const tCost = pill(tSet, 790, 916, 'ചെലവ് +₹4', { size: 38, bg: RED, fg: '#FFFFFF' });

// callback
const cSet = el('g', { opacity: 0 }, SETS2);
titleBar(cSet, 540, 296, '₹25 പഫ്സ്', 'മുട്ടയ്ക്ക് ₹4', { bigSize: 130, gap: 128 });
const cCard = priceCard(cSet, 540, 750, .9);
const cEgg = egg(cSet, 540, 1050, .7); cEgg.R.setAttribute('opacity', .12); cEgg.cut.setAttribute('opacity', 1);
const cL = pill(cSet, 300, 1220, 'പഫ്സ് ₹25', { size: 50, bg: C.navy, fg: '#FFFFFF' });
const cR = pill(cSet, 780, 1220, 'മുട്ട ₹4', { size: 50, bg: C.lime, fg: INK });
const cNote = pill(cSet, 540, 1340, 'EXAMPLE · APPROX. · OUR CALCULATION', { size: 22, bg: '#FFFFFF', fg: '#5A6070', pad: 20 });

// ================================================================= SCENES
function front() { const g = el('g', {}, $('front')); tl.set(g, { opacity: 0 }, 0); return g; }
const CAMS = { s: 1, ox: 540, oy: 900 };
const CAMTW = [];
const clipCam = t => CAMTW.forEach(w => { const st = w.startTime(); if (st < t && st + w.duration() > t - .02) w.duration(Math.max(.03, t - .02 - st)); });
const camTo = (t, v, d, ease = 'sine.inOut') => { clipCam(t); tl.to(CAMS, Object.assign({ duration: d, ease }, v), t); CAMTW.push(tl.recent()); };
const WX = { v: 0 };
function slide(from, to, t) { sfx('whoosh', t, .8); tl.set(to, { opacity: 1 }, t); tl.fromTo(to, { x: 1080 }, { x: 0, duration: .62, ease: 'power3.inOut', immediateRender: false }, t);
  tl.to(from, { x: -1080, duration: .62, ease: 'power3.inOut' }, t); tl.set(from, { opacity: 0, x: 0 }, t + .64); tl.to(WX, { v: WX.v - 1080, duration: .62, ease: 'power3.inOut' }, t); WX.v -= 1080; }
const wAt = (si, word, from = 0) => { const ws = sentences[si].words; for (const w of ws) if (w.t >= from && w.w.includes(word)) return w.t; console.warn('word not found', si, word); return Math.max(from, sStart(si)); };
const growY = (b, t, d = .6) => { const w = { b, u: 0 }; GROW.push(w); tl.fromTo(w, { u: 0 }, { u: 1, duration: d, ease: 'power3.out', immediateRender: false }, t); };

const scenes = {
  hook(si) {
    const T = el('g', {}, $('front')); titleBar(T, 540, 296, 'മുട്ട പഫ്സ്', '₹25', { bigSize: 160, gap: 140 });
    sfx('thud', .05, .7);
    tl.fromTo(hCard, { y: 30 }, { y: 0, duration: .7, ease: 'power3.out', immediateRender: false }, 0);
    const tn = wAt(si, 'നാല്', pS(si, 1)) - .1; const T2 = front(); titleBar(T2, 540, 296, 'മുട്ടയ്ക്ക്', 'വെറും ₹4', { bigSize: 160, gap: 140 });
    tl.to(T, { opacity: 0, duration: .25 }, tn - .05); tl.to(T2, { opacity: 1, duration: .25 }, tn); flash(tn + .05, .25); sfx('thud', tn + .1, .6);
    tl.set([hHalf, hOurs, hEx], { opacity: 0 }, 0);
    const th = wAt(si, 'പകുതി', pS(si, 2)) - .2;
    tl.to(hEgg.cut, { opacity: 1, duration: .2 }, th); tl.to(hEgg.R, { x: 90, opacity: .12, duration: .6, ease: 'power2.out' }, th + .2); sfx('pop', th + .2, .5);
    slam(hHalf, th + .35);
    pop(hOurs, pS(si, 3), .4, null); pop(hEx, pS(si, 3) + .3, .4, null);
    tl.to(T2, { opacity: 0, duration: .25 }, sEnd(si) - .2);
    camTo(0, { s: 1.05, oy: 880 }, sEnd(si)); },
  split(si) { const t0 = sStart(si) - .2; slide(hSet, iSet, t0);
    tl.set([...BARS.map(b => b.lab), iMore, iOps, iEx], { opacity: 0 }, 0);
    BARS.forEach(b => b.g.setAttribute('transform', `translate(0 ${b.base}) scale(1 0.0001)`));
    const tAt = [t0 + .6, wAt(si, 'ആറ്', pS(si, 1)), wAt(si, 'രണ്ട്', pS(si, 2)), wAt(si, 'ഒന്ന്', pS(si, 3)), wAt(si, 'രണ്ട്', pS(si, 4))];
    tAt.forEach((ta, i) => { const b = BARS[i], t = ta - .15; growY(b, t); tl.to(b.lab, { opacity: 1, duration: .3 }, t + .25); sfx('pop', t + .3, .45); });
    pop(iMore, pS(si, 1) - .1, .45, 'chime'); tl.to(iMore, { opacity: 0, duration: .3 }, pE(si, 1) + .3);
    tl.to(iEx, { opacity: 1, duration: .3 }, t0 + 1.2);
    camTo(t0, { s: 1.03, oy: 920 }, sEnd(si) - t0); },
  payoff(si) { const t0 = sStart(si) - .1;
    tl.to(iT1, { opacity: 0, duration: .25 }, t0); tl.to(iT2, { opacity: 1, duration: .25 }, t0 + .05);
    const b = BARS[5], t = wAt(si, 'പത്ത്', pS(si, 1)) - .2; growY(b, t, .8); tl.to(b.lab, { opacity: 1, duration: .3 }, t + .3); sfx('coin', t + .3, .6); flash(t + .3, .2);
    pop(iOps, pS(si, 2), .4, 'pop');
    camTo(t0, { s: 1.05, oy: 900 }, sEnd(si) - t0); },
  twist(si) { const t0 = sStart(si) - .2; slide(iSet, tSet, t0); sfx('heartbeat', t0 + .3, .45);
    tl.set([TC[1].g, tCost], { opacity: 0 }, 0);
    tl.fromTo(TC[1].g, { opacity: 0, x: 80 }, { opacity: 1, x: 0, duration: .45, ease: 'power3.out', immediateRender: false }, pS(si, 1) - .1); sfx('pop', pS(si, 1), .5);
    pop(tCost, wAt(si, 'നാല്', pS(si, 2)) - .1, .45, 'hit');
    const tk = wAt(si, 'ആറ', pS(si, 3)) - .5; tl.to(KEEP, { v: 6, duration: .8, ease: 'power2.inOut' }, tk); sfx('tick', tk + .3, .4); flash(tk + .8, .2);
    const t1 = pS(si, 4) - .25; slide(tSet, cSet, t1);
    tl.set([cL, cR, cNote], { opacity: 0 }, 0); pop(cL, t1 + .5, .45, 'coin'); slam(cR, wAt(si, 'നാല്', pS(si, 5)) - .1); tl.to(cNote, { opacity: 1, duration: .3 }, pS(si, 5) + .4);
    const sr = front(); const sp = pill(sr, 540, 1460, 'ഒരു രൂപയുടെ കണക്ക് · EP 23', { size: 40, bg: C.navy, fg: '#FFFFFF' }); tl.set(sr, { opacity: 1 }, pE(si, 5) + .1); pop(sp, pE(si, 5) + .2);
    camTo(t0, { s: 1.04 }, DUR - t0); }
};

// ---------------------------------------------------------------- per-frame drawing (called from render)
function drawTicket(t) {
  GROW.forEach(w => { const u = Math.max(.0001, w.u); w.b.g.setAttribute('transform', `translate(0 ${(w.b.base * (1 - u)).toFixed(2)}) scale(1 ${u.toFixed(4)})`); });
  const c = TC[1], h = KEEP.v * TK; c.bar.setAttribute('y', TBASE - h); c.bar.setAttribute('height', h); c.num.setAttribute('y', TBASE - h - 46);
  c.num.textContent = '₹' + Math.round(KEEP.v); const red = KEEP.v < 9.9; c.bar.setAttribute('fill', red ? RED : GREEN); c.num.setAttribute('fill', red ? RED : GREEN);
}
function moneyAt(t) {}
function counters(t) {}
