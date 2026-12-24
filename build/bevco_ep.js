// ================================================================= BEVCO BOTTLE (split EP24, Christmas: where ₹1,000 of a liquor bottle goes)
// facts + sources: growth/split_24_bevco_script.md. Generic bottle, no brand. Statutory health warning on screen throughout. No promotion.
const D = $('defs');
const grad = (tag, id, at, stops) => { el(tag, Object.assign({ id }, at), D).innerHTML = stops.map(([o, c, op]) => `<stop offset="${o}" stop-color="${c}"${op != null ? ` stop-opacity="${op}"` : ''}/>`).join(''); };
grad('linearGradient', 'barShine', { x1: 0, y1: 0, x2: 1, y2: 0 }, [[0, '#FFFFFF', .3], [.5, '#FFFFFF', 0], [1, '#000000', .14]]);
grad('linearGradient', 'glassG', { x1: 0, y1: 0, x2: 1, y2: 0 }, [[0, '#3B2A12', .95], [.2, '#7A5A26', .9], [.5, '#5C4219', .9], [.85, '#3E2C12', .95], [1, '#24190A', .98]]);
grad('linearGradient', 'liqG', { x1: 0, y1: 0, x2: 1, y2: 0 }, [[0, '#8A4E10'], [.3, '#D08A2A'], [.6, '#B8721C'], [1, '#6E3C0A']]);
grad('linearGradient', 'taxG', { x1: 0, y1: 0, x2: 1, y2: 0 }, [[0, '#8E1218'], [.3, '#E2333B'], [.6, '#C3232A'], [1, '#6E0D12']]);
grad('linearGradient', 'starG', { x1: 0, y1: 0, x2: 0, y2: 1 }, [[0, '#FFE680'], [1, '#F2A900']]);
const CR = JSON.parse(document.getElementById('credits').textContent);
const PH = n => 'assets/split24/' + n + '.jpg';
const RED = '#D7262E', GREEN = '#2E9E5B', ORANGE = '#F28C28', BLUE = '#4F8DF5', INK = '#14182B', GOLD = '#F2A900';

// ---------------------------------------------------------------- props
let BOTN = 0;
function bottle(parent, x, y, s = 1) { const W = el('g', {}, parent); const g = el('g', { transform: `translate(${x} ${y}) scale(${s})` }, W);
  const shape = 'M -26 -330 L 26 -330 L 26 -200 Q 26 -170 70 -140 Q 110 -110 110 -60 L 110 270 Q 110 300 80 300 L -80 300 Q -110 300 -110 270 L -110 -60 Q -110 -110 -70 -140 Q -26 -170 -26 -200 Z';
  const id = 'bot' + (BOTN++); const cp = el('clipPath', { id }, D); el('path', { d: shape }, cp);
  el('ellipse', { cx: 0, cy: 310, rx: 150, ry: 20, fill: 'url(#softShadow)' }, g);
  el('path', { d: shape, fill: 'url(#glassG)' }, g);
  const inner = el('g', { 'clip-path': `url(#${id})` }, g);
  el('rect', { x: -120, y: -110, width: 240, height: 420, fill: 'url(#liqG)', opacity: .9 }, inner);
  const tax = el('rect', { x: -120, y: 300, width: 240, height: 0, fill: 'url(#taxG)' }, inner);   // the tax share, filled from the bottom
  el('rect', { x: -90, y: -100, width: 22, height: 380, rx: 11, fill: '#FFFFFF', opacity: .22 }, inner);
  el('rect', { x: -30, y: -370, width: 60, height: 50, rx: 8, fill: '#B8892E' }, g);
  el('rect', { x: -110, y: 10, width: 220, height: 150, fill: '#F4EEDF' }, g); el('rect', { x: -110, y: 10, width: 220, height: 150, fill: 'none', stroke: GOLD, 'stroke-width': 4 }, g);
  text(g, 0, 60, 'IMFL', 40, INK, 'middle', { 'font-weight': 900, 'letter-spacing': 6 }); text(g, 0, 115, '750 ml', 30, '#5A6070', 'middle');
  W.tax = tax; W.TOP = -110; W.BOT = 300; return W; }
function star(parent, x, y, s = 1) { const W = el('g', {}, parent); const g = el('g', { transform: `translate(${x} ${y}) scale(${s})` }, W);
  el('line', { x1: 0, y1: -400, x2: 0, y2: -90, stroke: '#8A7A5A', 'stroke-width': 3 }, g);
  const pts = []; for (let k = 0; k < 10; k++) { const r = k % 2 ? 40 : 95, a = -Math.PI / 2 + k * Math.PI / 5; pts.push((r * Math.cos(a)).toFixed(1) + ',' + (r * Math.sin(a)).toFixed(1)); }
  el('polygon', { points: pts.join(' '), fill: 'url(#starG)', stroke: '#C98A00', 'stroke-width': 3 }, g);
  for (let k = 0; k < 5; k++) { const a = Math.PI / 2 + (k - 2) * .22; el('line', { x1: 0, y1: 40, x2: 160 * Math.cos(a) * .4, y2: 40 + 120 * Math.sin(a), stroke: GOLD, 'stroke-width': 4, opacity: .8 }, g); }
  el('circle', { cx: 0, cy: 0, r: 16, fill: '#FFF6C8' }, g); return W; }

// ================================================================= SETS
const SETS2 = $('sets');
const hSet = el('g', {}, SETS2);
const hStar = star(hSet, 900, 640, .8);
const hStar2 = star(hSet, 170, 700, .55);
const hBot = bottle(hSet, 540, 960, .9);
const hTax = pill(hSet, 540, 1285, 'നികുതി ₹726', { size: 50, bg: RED, fg: '#FFFFFF' });
const hOurs = pill(hSet, 540, 1368, 'ഓൺലൈൻ കണക്കുകൾ · ഞങ്ങളുടെ കൂട്ടൽ', { size: 30, bg: '#FFFFFF', fg: '#5A6070', pad: 24 });
const hEx = pill(hSet, 540, 1428, 'EXAMPLE · APPROX.', { size: 22, bg: '#FFFFFF', fg: '#5A6070', pad: 20 });
const TAXF = { v: 0 };

// split: ₹1,000 stacked
const iSet = el('g', { opacity: 0 }, SETS2);
const iT1 = el('g', {}, iSet); titleBar(iT1, 540, 296, '₹1,000 കുപ്പി', 'എവിടെ പോകുന്നു?', { bigSize: 100, gap: 118 });
const iT2 = el('g', { opacity: 0 }, iSet); titleBar(iT2, 540, 296, 'ബെവ്കോ + നികുതി', 'സർക്കാരിന് ₹788', { bigSize: 110, gap: 124 });
const BARS = [ // bottom -> top
  { v: 212, col: C.navy, name: 'കമ്പനി ₹212' },
  { v: 62, col: BLUE, name: 'ബെവ്കോ ₹62' },
  { v: 686, col: RED, name: 'വിൽപ്പന നികുതി ₹686' },
  { v: 40, col: ORANGE, name: 'സെസ് ₹40' }];
const BK = .74, BX = 220, BBASE = 1380, BW = 220;
let cum = 0, prevLy = 1e9; const GROW = [];
BARS.forEach((b, i) => { const h = b.v * BK; const y1 = BBASE - cum - h - i * 8; cum += h; b.y1 = y1; b.h = h; b.base = y1 + h;
  const W0 = el('g', {}, iSet); const g = el('g', {}, W0);
  el('rect', { x: BX - BW / 2 + 10, y: y1 + 10, width: BW, height: h, rx: 8, fill: '#000', opacity: .14 }, g);
  el('rect', { x: BX - BW / 2, y: y1, width: BW, height: h, rx: 8, fill: b.col }, g); el('rect', { x: BX - BW / 2, y: y1, width: BW, height: h, rx: 8, fill: 'url(#barShine)' }, g);
  b.ring = el('rect', { x: BX - BW / 2 - 7, y: y1 - 7, width: BW + 14, height: h + 14, rx: 12, fill: 'none', stroke: C.lime, 'stroke-width': 8, opacity: 0 }, W0);
  b.W = W0; b.g = g;
  const cy = y1 + h / 2; const ly = Math.min(cy, prevLy - 80); prevLy = ly; b.lab = el('g', {}, iSet);
  el('polyline', { points: `${BX + BW / 2},${cy} ${BX + BW / 2 + 24},${cy} ${BX + BW / 2 + 48},${ly} ${BX + BW / 2 + 60},${ly}`, stroke: C.navy, 'stroke-width': 4, fill: 'none' }, b.lab);
  el('circle', { cx: BX + BW / 2, cy, r: 8, fill: C.lime, stroke: C.navy, 'stroke-width': 3 }, b.lab);
  pill(b.lab, BX + BW / 2 + 64, ly, b.name, { size: 42, bg: i === 0 ? C.lime : C.navy, fg: i === 0 ? INK : '#FFFFFF', anchor: 'start', pad: 22 });
});
const iPct = pill(iSet, 690, BARS[2].y1 + BARS[2].h / 2 + 90, '251% വിൽപ്പന നികുതി', { size: 32, bg: '#FFFFFF', fg: RED, pad: 22 });
const iEx = pill(iSet, 540, 1442, 'EXAMPLE · APPROX. · OUR CALCULATION', { size: 22, bg: '#FFFFFF', fg: '#5A6070', pad: 20 });

// twist: last Christmas, ₹332 crore in 4 days
const tSet = el('g', { opacity: 0 }, SETS2);
const tT1 = el('g', {}, tSet); titleBar(tT1, 540, 296, 'ഒരു കൗതുകം · ക്രിസ്മസ് 2025', '4 ദിവസം', { bigSize: 130, gap: 128, barFill: '#FFD23F' });
const tStar = star(tSet, 880, 640, .6);
const tCard = el('g', {}, tSet); el('rect', { x: 110, y: 560, width: 860, height: 330, rx: 34, fill: 'url(#navyCard)', filter: 'url(#shadow)' }, tCard);
text(tCard, 540, 630, 'ബെവ്കോ വിൽപ്പന', 40, '#8F98C8', 'middle', { 'font-family': 'Anek' });
const tNum = text(tCard, 540, 760, '₹0 കോടി', 120, '#FFFFFF', 'middle', { 'font-weight': 900 });
text(tCard, 540, 850, '22-25 DEC 2025 · KSBC', 24, '#8F98C8', 'middle', { 'letter-spacing': 2 });
const TB = { x: 140, y: 1000, w: 800, h: 140 };
const tBar = el('g', {}, tSet); el('rect', { x: TB.x, y: TB.y, width: TB.w, height: TB.h, rx: 18, fill: '#C9CED6' }, tBar);
const tRed = el('rect', { x: TB.x, y: TB.y, width: 0, height: TB.h, rx: 18, fill: RED }, tBar);
const tRedT = text(tBar, TB.x + 30, TB.y + TB.h / 2 + 2, 'നികുതി ≈ ₹240 കോടി', 52, '#FFFFFF', 'start', { 'font-family': 'Anek', opacity: 0 });
const tSrc = pill(tSet, 540, 1250, 'SAME 72.6% SHARE · OUR ESTIMATE', { size: 22, bg: '#FFFFFF', fg: '#5A6070', pad: 20 });
const SALES = { v: 0 }, REDW = { u: 0 };

// callback
const cSet = el('g', { opacity: 0 }, SETS2);
titleBar(cSet, 540, 296, '₹1,000 കുപ്പി', 'കമ്പനിക്ക് ₹212', { bigSize: 120, gap: 128 });
const cBot = bottle(cSet, 540, 910, .82);
const cL = pill(cSet, 290, 1240, 'കുപ്പി ₹1,000', { size: 48, bg: C.navy, fg: '#FFFFFF' });
const cR = pill(cSet, 790, 1240, 'കമ്പനി ₹212', { size: 48, bg: C.lime, fg: INK });
const cNote = pill(cSet, 540, 1340, 'EXAMPLE · APPROX. · OUR CALCULATION', { size: 22, bg: '#FFFFFF', fg: '#5A6070', pad: 20 });

// statutory warning, always on screen
const warnG = el('g', {}, $('front')); pill(warnG, 540, 1496, 'മദ്യപാനം ആരോഗ്യത്തിന് ഹാനികരം', { size: 24, bg: '#FFFFFF', fg: RED, pad: 20 });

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
    const T = el('g', {}, $('front')); titleBar(T, 540, 296, 'ബെവ്കോ കുപ്പി', '₹1,000', { bigSize: 160, gap: 140 });
    sfx('thud', .05, .7);
    tl.fromTo(hBot, { y: 30 }, { y: 0, duration: .7, ease: 'power3.out', immediateRender: false }, 0);
    tl.set([hTax, hOurs, hEx], { opacity: 0 }, 0);
    const tn = wAt(si, 'എഴുനൂറ്', pS(si, 1)) - .1; const T2 = front(); titleBar(T2, 540, 296, 'അതിൽ നികുതി', '₹726', { bigSize: 160, gap: 140, barFill: '#FFB3B3' });
    tl.to(T, { opacity: 0, duration: .25 }, tn - .05); tl.to(T2, { opacity: 1, duration: .25 }, tn);
    tl.to(TAXF, { v: .726, duration: 1.1, ease: 'power2.inOut' }, tn); slam(hTax, tn + .5); flash(tn + .05, .25);
    pop(hOurs, pS(si, 2), .4, null); pop(hEx, pS(si, 2) + .3, .4, null);
    tl.to(T2, { opacity: 0, duration: .25 }, sEnd(si) - .2);
    camTo(0, { s: 1.05, oy: 880 }, sEnd(si)); },
  split(si) { const t0 = sStart(si) - .2; slide(hSet, iSet, t0);
    tl.set([...BARS.map(b => b.lab), iPct, iEx], { opacity: 0 }, 0);
    BARS.forEach(b => b.g.setAttribute('transform', `translate(0 ${b.base}) scale(1 0.0001)`));
    const tAt = [wAt(si, 'ഇരുനൂറ്', t0), wAt(si, 'അറുപത്', pS(si, 1)), wAt(si, 'അറുനൂറ്', pS(si, 2)), wAt(si, 'നാൽപ്പത്', pS(si, 3))];
    tAt.forEach((ta, i) => { const b = BARS[i], t = ta - .15; growY(b, t, i === 2 ? .9 : .6); tl.to(b.lab, { opacity: 1, duration: .3 }, t + .25); sfx(i === 2 ? 'thud' : 'pop', t + .3, .5); });
    pop(iPct, wAt(si, 'ശതമാനം', pS(si, 2)) - .2, .45, null);
    tl.to(iEx, { opacity: 1, duration: .3 }, t0 + 1.2);
    camTo(t0, { s: 1.03, oy: 920 }, sEnd(si) - t0); },
  twist(si) { const t0 = sStart(si) - .2; slide(iSet, tSet, t0); sfx('heartbeat', t0 + .3, .45);
    tl.set([tBar, tSrc], { opacity: 0 }, 0);
    const tc = wAt(si, 'മുന്നൂറ്', pS(si, 1)) - .6; tl.to(SALES, { v: 332, duration: 1.4, ease: 'power2.out' }, tc); sfx('tick', tc + .3, .4);
    const tr = pS(si, 2) - .1; tl.to(tBar, { opacity: 1, duration: .3 }, tr);
    tl.to(REDW, { u: .726, duration: 1.0, ease: 'power2.inOut' }, wAt(si, 'ഇരുനൂറ്', tr) - .5); tl.to(tRedT, { opacity: 1, duration: .3 }, wAt(si, 'ഇരുനൂറ്', tr) + .3); sfx('thud', wAt(si, 'ഇരുനൂറ്', tr) + .3, .6);
    tl.to(tSrc, { opacity: 1, duration: .3 }, wAt(si, 'നികുതി', tr) + .4);
    camTo(t0, { s: 1.03, oy: 900 }, sEnd(si) - t0); },
  payoff(si) { const t0 = sStart(si) - .25; slide(tSet, iSet, t0);
    tl.set(iT1, { opacity: 0 }, t0); tl.set(iT2, { opacity: 1 }, t0);
    tl.to(BARS[1].ring, { opacity: 1, duration: .3 }, wAt(si, 'ബെവ്കോ', t0) + .2);
    tl.to([BARS[2].ring, BARS[3].ring], { opacity: 1, duration: .3 }, wAt(si, 'എഴുനൂറ്', pS(si, 1)) - .1); sfx('coin', wAt(si, 'എഴുനൂറ്', pS(si, 1)), .6); flash(wAt(si, 'എഴുനൂറ്', pS(si, 1)), .2);
    const t1 = pS(si, 2) - .25; slide(iSet, cSet, t1);
    tl.set([cL, cR, cNote], { opacity: 0 }, 0); pop(cL, t1 + .5, .45, 'coin'); slam(cR, wAt(si, 'ഇരുനൂറ്', pS(si, 3)) - .1); tl.to(cNote, { opacity: 1, duration: .3 }, pS(si, 3) + .4);
    const sr = front(); const sp = pill(sr, 540, 1420, 'ഒരു രൂപയുടെ കണക്ക് · EP 24', { size: 40, bg: C.navy, fg: '#FFFFFF' }); tl.set(sr, { opacity: 1 }, pE(si, 3) + .1); pop(sp, pE(si, 3) + .2);
    camTo(t0, { s: 1.04 }, DUR - t0); }
};

// ---------------------------------------------------------------- per-frame drawing (called from render)
function drawTicket(t) {
  GROW.forEach(w => { const u = Math.max(.0001, w.u); w.b.g.setAttribute('transform', `translate(0 ${(w.b.base * (1 - u)).toFixed(2)}) scale(1 ${u.toFixed(4)})`); });
  [hBot, cBot].forEach(b => { const f = b === cBot ? .726 : TAXF.v, H = (b.BOT - b.TOP) * f; b.tax.setAttribute('y', b.BOT - H); b.tax.setAttribute('height', H); });
  tNum.textContent = '₹' + Math.round(SALES.v) + ' കോടി';
  tRed.setAttribute('width', (TB.w * REDW.u).toFixed(1));
}
function moneyAt(t) {}
function counters(t) {}
