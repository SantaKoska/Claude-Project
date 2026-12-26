// ================================================================= WATER BOTTLE (split EP26: where ₹20 of a 1 L bottle of water goes)
// facts + sources: growth/split_26_water_script.md. Generic bottle, no brand.
const D = $('defs');
const grad = (tag, id, at, stops) => { el(tag, Object.assign({ id }, at), D).innerHTML = stops.map(([o, c, op]) => `<stop offset="${o}" stop-color="${c}"${op != null ? ` stop-opacity="${op}"` : ''}/>`).join(''); };
grad('linearGradient', 'barShine', { x1: 0, y1: 0, x2: 1, y2: 0 }, [[0, '#FFFFFF', .3], [.5, '#FFFFFF', 0], [1, '#000000', .14]]);
grad('linearGradient', 'petG', { x1: 0, y1: 0, x2: 1, y2: 0 }, [[0, '#9CC9E8', .55], [.18, '#E8F5FF', .35], [.5, '#BFE0F5', .25], [.82, '#8EC0E2', .4], [1, '#5E9CC8', .6]]);
grad('linearGradient', 'h2oG', { x1: 0, y1: 0, x2: 1, y2: 0 }, [[0, '#5FB2E8', .75], [.35, '#A9DBFA', .55], [.7, '#7CC3F0', .6], [1, '#3E8FCB', .8]]);
grad('linearGradient', 'capG', { x1: 0, y1: 0, x2: 1, y2: 0 }, [[0, '#0F4C9C'], [.4, '#2E7BE0'], [1, '#0B3C7E']]);
const CR = JSON.parse(document.getElementById('credits').textContent);
const PH = n => 'assets/split26/' + n + '.jpg';
const RED = '#D7262E', GREEN = '#2E9E5B', ORANGE = '#F28C28', BLUE = '#4F8DF5', INK = '#14182B', AQUA = '#1E88E5';

// ---------------------------------------------------------------- props
let BOTN = 0;
function bottle(parent, x, y, s = 1) { const W = el('g', {}, parent); const g = el('g', { transform: `translate(${x} ${y}) scale(${s})` }, W);
  const shape = 'M -34 -330 L 34 -330 L 34 -280 Q 34 -240 90 -200 Q 120 -175 120 -130 L 120 -60 Q 108 -40 120 -20 L 120 100 Q 108 120 120 140 L 120 280 Q 120 310 90 310 L -90 310 Q -120 310 -120 280 L -120 140 Q -108 120 -120 100 L -120 -20 Q -108 -40 -120 -60 L -120 -130 Q -120 -175 -90 -200 Q -34 -240 -34 -280 Z';
  const id = 'pet' + (BOTN++); const cp = el('clipPath', { id }, D); el('path', { d: shape }, cp);
  el('ellipse', { cx: 0, cy: 320, rx: 150, ry: 18, fill: 'url(#softShadow)' }, g);
  const inner = el('g', { 'clip-path': `url(#${id})` }, g);
  el('rect', { x: -130, y: -190, width: 260, height: 520, fill: 'url(#h2oG)' }, inner);
  el('ellipse', { cx: 0, cy: -190, rx: 130, ry: 10, fill: '#FFFFFF', opacity: .5 }, inner);
  el('path', { d: shape, fill: 'url(#petG)', stroke: '#6FA8D4', 'stroke-width': 3 }, g);
  el('rect', { x: -92, y: -170, width: 20, height: 420, rx: 10, fill: '#FFFFFF', opacity: .45 }, g);
  el('rect', { x: -40, y: -372, width: 80, height: 48, rx: 8, fill: 'url(#capG)' }, g);
  for (let k = 0; k < 7; k++) el('line', { x1: -32 + k * 10.6, y1: -368, x2: -32 + k * 10.6, y2: -328, stroke: '#0A2F63', 'stroke-width': 2, opacity: .5 }, g);
  el('rect', { x: -121, y: -10, width: 242, height: 120, fill: '#FFFFFF', opacity: .95 }, g); el('rect', { x: -121, y: -10, width: 242, height: 14, fill: AQUA }, g);
  text(g, 0, 50, 'DRINKING WATER', 26, AQUA, 'middle', { 'font-weight': 900, 'letter-spacing': 2 }); text(g, 0, 90, '1 LITRE', 28, '#5A6070', 'middle', { 'font-weight': 900 });
  return W; }
function priceTag(parent, x, y, str, col = C.lime, fg = INK) { const W = el('g', {}, parent); const g = el('g', { transform: `translate(${x} ${y}) rotate(-8)` }, W);
  el('path', { d: 'M -90 -54 L 70 -54 L 110 0 L 70 54 L -90 54 Q -104 54 -104 40 L -104 -40 Q -104 -54 -90 -54 Z', fill: col, filter: 'url(#shadowS)' }, g);
  el('circle', { cx: 78, cy: 0, r: 9, fill: '#FFFFFF' }, g); const t = text(g, -10, 4, str, 64, fg, 'middle', { 'font-weight': 900 }); W.t = t; return W; }

// ================================================================= SETS
const SETS2 = $('sets');
const hSet = el('g', {}, SETS2);
const hBot = bottle(hSet, 540, 920, .95);
const hTag = priceTag(hSet, 790, 640, '₹20');
const hDrop = pill(hSet, 540, 1290, 'വെള്ളത്തിന് < 2 പൈസ', { size: 50, bg: AQUA, fg: '#FFFFFF' });
const hKwa = pill(hSet, 540, 1368, 'KWA: 5,000 ലിറ്റർ ₹72 → 1 ലിറ്റർ ≈ 1.4 പൈസ', { size: 26, bg: '#FFFFFF', fg: '#5A6070', pad: 22 });
const hOurs = pill(hSet, 540, 1428, 'ഓൺലൈൻ കണക്കുകൾ · ഞങ്ങളുടെ കൂട്ടൽ · EXAMPLE · APPROX.', { size: 22, bg: '#FFFFFF', fg: '#5A6070', pad: 20 });

// split: ₹20 stacked
const iSet = el('g', { opacity: 0 }, SETS2);
const iT1 = el('g', {}, iSet); titleBar(iT1, 540, 296, '₹20 കുപ്പിവെള്ളം', 'എവിടെ പോകുന്നു?', { bigSize: 100, gap: 118 });
const iT2 = el('g', { opacity: 0 }, iSet); titleBar(iT2, 540, 296, 'ഫാക്ടറി ₹6 · കട ₹12', 'കടയ്ക്ക് ഇരട്ടി', { bigSize: 110, gap: 124 });
const BARS = [ // bottom -> top
  { v: 6, col: C.navy, name: 'ഫാക്ടറി ₹6' },
  { v: 2, col: BLUE, name: 'ലോറി, വിതരണം ₹2' },
  { v: 12, col: GREEN, name: 'കട ₹12' }];
const BK = 38, BX = 230, BBASE = 1360, BW = 220;
let cum = 0, prevLy = 1e9; const GROW = [];
BARS.forEach((b, i) => { const h = b.v * BK; const y1 = BBASE - cum - h - i * 8; cum += h; b.y1 = y1; b.h = h; b.base = y1 + h;
  const W0 = el('g', {}, iSet); const g = el('g', {}, W0);
  el('rect', { x: BX - BW / 2 + 10, y: y1 + 10, width: BW, height: h, rx: 8, fill: '#000', opacity: .14 }, g);
  el('rect', { x: BX - BW / 2, y: y1, width: BW, height: h, rx: 8, fill: b.col }, g); el('rect', { x: BX - BW / 2, y: y1, width: BW, height: h, rx: 8, fill: 'url(#barShine)' }, g);
  b.ring = el('rect', { x: BX - BW / 2 - 7, y: y1 - 7, width: BW + 14, height: h + 14, rx: 12, fill: 'none', stroke: C.lime, 'stroke-width': 8, opacity: 0 }, W0);
  b.W = W0; b.g = g;
  const cy = y1 + h / 2; const ly = Math.min(cy, prevLy - 90); prevLy = ly; b.lab = el('g', {}, iSet);
  el('polyline', { points: `${BX + BW / 2},${cy} ${BX + BW / 2 + 24},${cy} ${BX + BW / 2 + 48},${ly} ${BX + BW / 2 + 60},${ly}`, stroke: C.navy, 'stroke-width': 4, fill: 'none' }, b.lab);
  el('circle', { cx: BX + BW / 2, cy, r: 8, fill: C.lime, stroke: C.navy, 'stroke-width': 3 }, b.lab);
  pill(b.lab, BX + BW / 2 + 64, ly, b.name, { size: 46, bg: i === 2 ? C.lime : C.navy, fg: i === 2 ? INK : '#FFFFFF', anchor: 'start', pad: 22 });
});
const iFac = pill(iSet, BX + BW / 2 + 64, BARS[0].y1 + BARS[0].h / 2 + 62, 'കുപ്പി · അടപ്പ് · ശുദ്ധീകരണം · GST', { size: 24, bg: '#FFFFFF', fg: INK, anchor: 'start', pad: 18 });
const iHilly = pill(iSet, BX + BW / 2 + 64, BARS[0].y1 + BARS[0].h / 2 + 118, 'ഹില്ലി അക്വാ ഫാക്ടറി നിരക്ക് ₹5.98', { size: 26, bg: AQUA, fg: '#FFFFFF', anchor: 'start', pad: 18 });
const i2x = pill(iSet, 700, BARS[2].y1 + BARS[2].h / 2 + 80, '2× ഫാക്ടറി', { size: 40, bg: RED, fg: '#FFFFFF' });
const iOps = pill(iSet, 700, BARS[2].y1 + BARS[2].h / 2 + 160, 'ഫ്രിഡ്ജ് · കറന്റ് · വാടക', { size: 30, bg: '#FFFFFF', fg: INK, pad: 22 });
const iEx = pill(iSet, 540, 1440, 'EXAMPLE · APPROX. · OUR CALCULATION', { size: 22, bg: '#FFFFFF', fg: '#5A6070', pad: 20 });

// twist: 2020, the ₹13 cap and the stay
const tSet = el('g', { opacity: 0 }, SETS2);
titleBar(tSet, 540, 296, 'ഒരു കൗതുകം', '2020', { bigSize: 150, gap: 136, barFill: '#FFD23F' });
const tBot = bottle(tSet, 300, 980, .75);
const tCap = el('g', {}, tSet); el('rect', { x: 500, y: 640, width: 470, height: 300, rx: 34, fill: 'url(#navyCard)', filter: 'url(#shadow)' }, tCap);
text(tCap, 735, 710, 'കേരളം · പരമാവധി വില', 34, '#8F98C8', 'middle', { 'font-family': 'Anek' });
text(tCap, 735, 830, '₹13', 140, C.lime, 'middle', { 'font-weight': 900 });
text(tCap, 735, 905, 'MARCH 2020 · 1 LITRE', 22, '#8F98C8', 'middle', { 'letter-spacing': 2 });
const tStamp = el('g', {}, tSet); const tsg = el('g', { transform: 'translate(735 790) rotate(-14)' }, tStamp);
el('rect', { x: -190, y: -60, width: 380, height: 120, rx: 14, fill: 'none', stroke: RED, 'stroke-width': 10 }, tsg); text(tsg, 0, 18, 'HC STAY', 72, RED, 'middle', { 'font-weight': 900, 'letter-spacing': 4 });
const tTag = priceTag(tSet, 735, 1110, '₹20', RED, '#FFFFFF');

// callback
const cSet = el('g', { opacity: 0 }, SETS2);
titleBar(cSet, 540, 296, '₹20 കുപ്പി', 'വെള്ളത്തിന് < 2 പൈസ', { bigSize: 106, gap: 122 });
const cBot = bottle(cSet, 540, 900, .85);
const cL = pill(cSet, 300, 1250, 'കുപ്പി ₹20', { size: 48, bg: C.navy, fg: '#FFFFFF' });
const cR = pill(cSet, 780, 1250, 'വെള്ളം < 2 പൈസ', { size: 48, bg: C.lime, fg: INK });
const cNote = pill(cSet, 540, 1350, 'EXAMPLE · APPROX. · OUR CALCULATION', { size: 22, bg: '#FFFFFF', fg: '#5A6070', pad: 20 });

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
    const T = el('g', {}, $('front')); titleBar(T, 540, 296, 'ഒരു കുപ്പിവെള്ളം', '₹20', { bigSize: 170, gap: 144 });
    sfx('thud', .05, .7);
    tl.fromTo(hBot, { y: 30 }, { y: 0, duration: .7, ease: 'power3.out', immediateRender: false }, 0);
    tl.set([hDrop, hKwa, hOurs], { opacity: 0 }, 0);
    const tn = wAt(si, 'പൈസ', pS(si, 1)) - .5; const T2 = front(); titleBar(T2, 540, 296, 'അതിലെ വെള്ളത്തിന്', '< 2 പൈസ', { bigSize: 160, gap: 140, barFill: '#9FD4FF' });
    tl.to(T, { opacity: 0, duration: .25 }, tn - .05); tl.to(T2, { opacity: 1, duration: .25 }, tn); slam(hDrop, tn + .1); flash(tn + .05, .25);
    pop(hKwa, tn + .7, .4, null); pop(hOurs, pS(si, 2), .4, null);
    tl.to(T2, { opacity: 0, duration: .25 }, sEnd(si) - .2);
    camTo(0, { s: 1.05, oy: 880 }, sEnd(si)); },
  split(si) { const t0 = sStart(si) - .2; slide(hSet, iSet, t0);
    tl.set([...BARS.map(b => b.lab), iFac, iHilly, i2x, iOps, iEx], { opacity: 0 }, 0);
    BARS.forEach(b => b.g.setAttribute('transform', `translate(0 ${b.base}) scale(1 0.0001)`));
    const tAt = [wAt(si, 'ആറ്', t0), wAt(si, 'രണ്ട്', pS(si, 2)), wAt(si, 'പന്ത്രണ്ട്', pS(si, 3))];
    tAt.forEach((ta, i) => { const b = BARS[i], t = ta - .2; growY(b, t, i === 2 ? .9 : .6); tl.to(b.lab, { opacity: 1, duration: .3 }, t + .25); sfx(i === 2 ? 'coin' : 'pop', t + .3, .5); });
    pop(iFac, tAt[0] + .3, .4, null); pop(iHilly, wAt(si, 'ഹില്ലി', pS(si, 1)) - .1, .45, 'chime');
    tl.to(iEx, { opacity: 1, duration: .3 }, t0 + 1.2);
    camTo(t0, { s: 1.03, oy: 920 }, sEnd(si) - t0); },
  twist(si) { const t0 = sStart(si) - .2; slide(iSet, tSet, t0); sfx('heartbeat', t0 + .3, .45);
    tl.set([tCap, tStamp, tTag], { opacity: 0 }, 0);
    const tc = wAt(si, 'പതിമൂന്ന്', pS(si, 1)) - .4; tl.fromTo(tCap, { opacity: 0, y: 40 }, { opacity: 1, y: 0, duration: .45, ease: 'power3.out', immediateRender: false }, tc); sfx('pop', tc + .2, .5);
    const ts = wAt(si, 'സ്റ്റേ', pS(si, 2)) - .2; tl.fromTo(tStamp, { opacity: 0, scale: 1.6, transformOrigin: '735px 790px' }, { opacity: 1, scale: 1, duration: .25, ease: 'power4.in', immediateRender: false }, ts); sfx('thud', ts + .25, .8); flash(ts + .25, .2);
    slam(tTag, wAt(si, 'ഇരുപത', pS(si, 3)) - .1);
    camTo(t0, { s: 1.03, oy: 900 }, sEnd(si) - t0); },
  payoff(si) { const t0 = sStart(si) - .25; slide(tSet, iSet, t0);
    tl.set(iT1, { opacity: 0 }, t0); tl.set(iT2, { opacity: 1 }, t0);
    tl.to(BARS[2].ring, { opacity: 1, duration: .3 }, wAt(si, 'ഇരട്ടി', t0) - .2); pop(i2x, wAt(si, 'ഇരട്ടി', t0) - .1, .45, 'coin');
    pop(iOps, pS(si, 1), .4, null);
    const t1 = pS(si, 2) - .25; slide(iSet, cSet, t1);
    tl.set([cL, cR, cNote], { opacity: 0 }, 0); pop(cL, t1 + .5, .45, 'coin'); slam(cR, wAt(si, 'പൈസ', pS(si, 3)) - .3); tl.to(cNote, { opacity: 1, duration: .3 }, pS(si, 3) + .4);
    const sr = front(); const sp = pill(sr, 540, 1430, 'ഒരു രൂപയുടെ കണക്ക് · EP 26', { size: 40, bg: C.navy, fg: '#FFFFFF' }); tl.set(sr, { opacity: 1 }, pE(si, 3) + .1); pop(sp, pE(si, 3) + .2);
    camTo(t0, { s: 1.04 }, DUR - t0); }
};

// ---------------------------------------------------------------- per-frame drawing (called from render)
function drawTicket(t) {
  GROW.forEach(w => { const u = Math.max(.0001, w.u); w.b.g.setAttribute('transform', `translate(0 ${(w.b.base * (1 - u)).toFixed(2)}) scale(1 ${u.toFixed(4)})`); });
}
function moneyAt(t) {}
function counters(t) {}
