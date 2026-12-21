// ================================================================= KERALA HOTEL MEALS (split EP22: where a ₹100 ഊണ് goes)
// facts + sources: growth/split_22_meals_script.md. No drawn food (owner rule): a menu board, an empty banana leaf with steel bowls, the gas cylinder.
const D = $('defs');
const grad = (tag, id, at, stops) => { el(tag, Object.assign({ id }, at), D).innerHTML = stops.map(([o, c, op]) => `<stop offset="${o}" stop-color="${c}"${op != null ? ` stop-opacity="${op}"` : ''}/>`).join(''); };
grad('linearGradient', 'barShine', { x1: 0, y1: 0, x2: 1, y2: 0 }, [[0, '#FFFFFF', .3], [.5, '#FFFFFF', 0], [1, '#000000', .14]]);
grad('linearGradient', 'leafG', { x1: 0, y1: 0, x2: 1, y2: 1 }, [[0, '#4FA34A'], [.5, '#3B8E3A'], [1, '#2C6E2C']]);
grad('linearGradient', 'steelG', { x1: 0, y1: 0, x2: 1, y2: 0 }, [[0, '#8E96A0'], [.25, '#F2F4F6'], [.5, '#C9CED5'], [.8, '#E6E9ED'], [1, '#7D858F']]);
grad('linearGradient', 'boardG', { x1: 0, y1: 0, x2: 0, y2: 1 }, [[0, '#2A3A33'], [1, '#1C2924']]);
grad('linearGradient', 'cylG', { x1: 0, y1: 0, x2: 1, y2: 0 }, [[0, '#8E1218'], [.25, '#E2333B'], [.5, '#C3232A'], [.85, '#A0171E'], [1, '#6E0D12']]);
grad('linearGradient', 'shutG', { x1: 0, y1: 0, x2: 0, y2: 1 }, [[0, '#B8BEC6'], [1, '#8D949D']]);
const CR = JSON.parse(document.getElementById('credits').textContent);
const PH = n => 'assets/split22/' + n + '.jpg';
const RED = '#D7262E', GREEN = '#2E9E5B', ORANGE = '#F28C28', BLUE = '#4F8DF5', PURPLE = '#8A63D2', INK = '#14182B', RICE = '#EFE6D2';

// ---------------------------------------------------------------- props
function board(parent, x, y, s = 1) { const W = el('g', {}, parent); const g = el('g', { transform: `translate(${x} ${y}) scale(${s})` }, W);
  el('rect', { x: -290, y: -150, width: 580, height: 300, rx: 18, fill: '#8A5A33' }, g);
  el('rect', { x: -268, y: -128, width: 536, height: 256, rx: 10, fill: 'url(#boardG)' }, g);
  text(g, 0, -62, 'ഇന്ന്', 38, '#D9E4DC', 'middle', { 'font-family': 'Anek', opacity: .85 });
  fitW(text(g, 0, 30, 'ഊണ് ₹100', 80, '#FFFFFF', 'middle', { 'font-family': 'Anek', 'font-weight': 800 }), 480);
  el('line', { x1: -150, x2: 150, y1: 96, y2: 96, stroke: '#FFFFFF', 'stroke-width': 4, opacity: .5, 'stroke-dasharray': '14 10' }, g);
  return W; }
function leaf(parent, x, y, s = 1) { const W = el('g', {}, parent); const g = el('g', { transform: `translate(${x} ${y}) scale(${s})` }, W);
  el('ellipse', { cx: 0, cy: 70, rx: 400, ry: 40, fill: 'url(#softShadow)' }, g);
  el('path', { d: 'M -390 30 Q -300 -70 0 -80 Q 320 -86 400 10 Q 330 70 0 76 Q -300 80 -390 30 Z', fill: 'url(#leafG)' }, g);
  el('path', { d: 'M -380 28 Q 0 -6 395 10', stroke: '#BFE3A8', 'stroke-width': 5, fill: 'none', opacity: .8 }, g);
  for (let k = -6; k <= 6; k++) el('path', { d: `M ${k * 55} ${-2 + k * .4} l ${-30} -60`, stroke: '#2C6E2C', 'stroke-width': 2, opacity: .45 }, g);
  [[-230, -20], [-110, -34], [10, -40]].forEach(([bx, by]) => { const b = el('g', { transform: `translate(${bx} ${by})` }, g);
    el('path', { d: 'M -46 0 L -36 40 Q 0 50 36 40 L 46 0 Z', fill: 'url(#steelG)' }, b); el('ellipse', { cx: 0, cy: 0, rx: 46, ry: 11, fill: '#DDE1E6', stroke: '#9AA1AA', 'stroke-width': 2 }, b); });
  const tm = el('g', { transform: 'translate(260 -70)' }, g);
  el('path', { d: 'M -42 -90 L 42 -90 L 34 40 Q 0 48 -34 40 Z', fill: 'url(#steelG)' }, tm); el('ellipse', { cx: 0, cy: -90, rx: 42, ry: 10, fill: '#E9ECEF', stroke: '#9AA1AA', 'stroke-width': 2 }, tm);
  return W; }
function cylinder(parent, x, y, s = 1) { const W = el('g', {}, parent); const g = el('g', { transform: `translate(${x} ${y}) scale(${s})` }, W);
  el('ellipse', { cx: 0, cy: 250, rx: 170, ry: 22, fill: 'url(#softShadow)' }, g);
  el('rect', { x: -120, y: 200, width: 240, height: 46, rx: 8, fill: '#7A0E13' }, g);
  el('rect', { x: -140, y: -170, width: 280, height: 400, rx: 120, fill: 'url(#cylG)' }, g);
  el('rect', { x: -70, y: -260, width: 140, height: 110, rx: 22, fill: 'none', stroke: '#B51E25', 'stroke-width': 18 }, g);
  el('rect', { x: -22, y: -230, width: 44, height: 64, rx: 6, fill: 'url(#steelG)' }, g);
  el('rect', { x: -140, y: 0, width: 280, height: 90, fill: '#FFFFFF', opacity: .92 }, g);
  text(g, 0, 26, 'COMMERCIAL', 30, RED, 'middle', { 'font-weight': 900, 'letter-spacing': 3 }); text(g, 0, 66, '19 kg', 30, INK, 'middle', { 'font-weight': 900 });
  el('rect', { x: -110, y: -150, width: 28, height: 360, rx: 14, fill: '#FFFFFF', opacity: .22 }, g);
  return W; }

// ================================================================= SETS
const SETS2 = $('sets');
// hook: menu board + empty leaf
const hSet = el('g', {}, SETS2);
const hBoard = board(hSet, 540, 700, 1.0);
const hLeaf = leaf(hSet, 540, 1060, 1.0);
const hRice = pill(hSet, 540, 880, 'ചോറ് എത്ര വേണമെങ്കിലും', { size: 40, bg: '#FFFFFF', fg: INK });
const hTwelve = pill(hSet, 540, 1260, 'ചോറിന് ഹോട്ടലിന് ചെലവ് ₹12', { size: 44, bg: C.lime, fg: INK });
const hOurs = pill(hSet, 540, 1380, 'ഓൺലൈൻ വിലകൾ · ഞങ്ങളുടെ കൂട്ടൽ', { size: 30, bg: '#FFFFFF', fg: '#5A6070', pad: 24 });
const hEx = pill(hSet, 540, 1460, 'EXAMPLE · APPROX.', { size: 22, bg: '#FFFFFF', fg: '#5A6070', pad: 20 });

// split: ₹100 stacked (rice at the base, curries, gas, staff, then the hotel's share in the payoff)
const iSet = el('g', { opacity: 0 }, SETS2);
const iT1 = el('g', {}, iSet); titleBar(iT1, 540, 296, '₹100 ഊണ്', 'എവിടെ പോകുന്നു?', { bigSize: 100, gap: 118 });
const iT2 = el('g', { opacity: 0 }, iSet); titleBar(iT2, 540, 296, 'ചെലവ് ≈ ₹56', 'ഹോട്ടലിന് ₹44', { bigSize: 110, gap: 124 });
const BARS = [ // bottom -> top
  { k: 'rice', v: 12, col: RICE, name: 'ചോറ് ₹12', fg: INK },
  { k: 'cur', v: 22, col: ORANGE, name: 'കറികൾ ₹22' },
  { k: 'gas', v: 9, col: BLUE, name: 'ഗ്യാസ് ₹9' },
  { k: 'staff', v: 13, col: PURPLE, name: 'ശമ്പളം ₹13' },
  { k: 'hotel', v: 44, col: GREEN, name: 'ഹോട്ടലിന് ₹44' }];
const BK = 7.2, BX = 210, BBASE = 1370, BW = 220;
let cum = 0; const GROW = [];
BARS.forEach((b, i) => { const h = b.v * BK; const y1 = BBASE - cum - h - i * 10; cum += h; b.y1 = y1; b.h = h; b.base = y1 + h;
  const W0 = el('g', {}, iSet); const g = el('g', {}, W0);
  el('rect', { x: BX - BW / 2 + 10, y: y1 + 10, width: BW, height: h, rx: 10, fill: '#000', opacity: .14 }, g);
  el('rect', { x: BX - BW / 2, y: y1, width: BW, height: h, rx: 10, fill: b.col, stroke: i === 0 ? '#C9BFA6' : 'none', 'stroke-width': 3 }, g); el('rect', { x: BX - BW / 2, y: y1, width: BW, height: h, rx: 10, fill: 'url(#barShine)' }, g);
  b.W = W0; b.g = g;
  const ly = y1 + h / 2; b.lab = el('g', {}, iSet);
  el('polyline', { points: `${BX + BW / 2},${ly} ${BX + BW / 2 + 40},${ly}`, stroke: C.navy, 'stroke-width': 4, fill: 'none' }, b.lab);
  el('circle', { cx: BX + BW / 2, cy: ly, r: 8, fill: C.lime, stroke: C.navy, 'stroke-width': 3 }, b.lab);
  pill(b.lab, BX + BW / 2 + 44, ly, b.name, { size: 44, bg: i === 4 ? C.lime : C.navy, fg: i === 4 ? INK : '#FFFFFF', anchor: 'start', pad: 24 });
});
const iCur = pill(iSet, 540, 1425, 'സാമ്പാർ · പരിപ്പ് · തോരൻ · മോര് · അച്ചാർ · പപ്പടം', { size: 22, bg: '#FFFFFF', fg: INK, pad: 18 });
const iMore = pill(iSet, 760, BARS[1].y1 - 40, 'കറികൾ > ചോറ്', { size: 38, bg: '#FFD23F', fg: INK });
const iOps = pill(iSet, 700, BARS[4].y1 + BARS[4].h / 2 + 100, 'വാടക · കറന്റ് · വെള്ളം', { size: 36, bg: '#FFFFFF', fg: INK, pad: 24 });
const iEx = pill(iSet, 540, 1500, 'EXAMPLE · APPROX. · OUR CALCULATION', { size: 22, bg: '#FFFFFF', fg: '#5A6070', pad: 20 });

// twist: the ₹3,000 cylinder and the day hotels shut
const tSet = el('g', { opacity: 0 }, SETS2);
const tT1 = el('g', {}, tSet); titleBar(tT1, 540, 296, 'ഒരു കൗതുകം', 'മെയ് 2026', { bigSize: 130, gap: 128, barFill: '#FFD23F' });
const tCyl = cylinder(tSet, 300, 860, .95);
const tPriceG = el('g', {}, tSet); const tPriceBg = el('rect', { x: 520, y: 700, width: 440, height: 150, rx: 30, fill: C.navy, filter: 'url(#shadow)' }, tPriceG);
const tPrice = text(tPriceG, 740, 778, '₹2,000', 92, '#FFFFFF', 'middle', { 'font-weight': 900 });
const tShut = el('g', {}, tSet); const ts = el('g', { transform: 'translate(740 1060)' }, tShut);
el('rect', { x: -210, y: -150, width: 420, height: 300, rx: 12, fill: '#5A606A' }, ts); el('rect', { x: -190, y: -130, width: 380, height: 280, fill: 'url(#shutG)' }, ts);
for (let k = 0; k < 13; k++) el('rect', { x: -190, y: -126 + k * 21, width: 380, height: 4, fill: '#6F7680', opacity: .6 }, ts);
el('rect', { x: -120, y: -40, width: 240, height: 90, rx: 10, fill: '#FFFFFF', transform: 'rotate(-4)' }, ts);
text(ts, 0, -4, 'അടച്ചു', 52, RED, 'middle', { 'font-family': 'Anek', 'font-weight': 800, transform: 'rotate(-4)' });
const tDay = pill(tSet, 740, 1270, '6 മെയ് · കേരളമാകെ ഹോട്ടലുകൾ', { size: 30, bg: RED, fg: '#FFFFFF' });
const tSrc = pill(tSet, 540, 1400, 'KHRA STRIKE · COMMERCIAL LPG +₹993 · MAY 2026', { size: 20, bg: '#FFFFFF', fg: '#5A6070', pad: 20 });
const PRICE = { v: 2000 };

// callback
const cSet = el('g', { opacity: 0 }, SETS2);
titleBar(cSet, 540, 296, 'നൂറ് രൂപയുടെ ഊണ്', 'ചോറിന് ₹12', { bigSize: 120, gap: 128 });
const cBoard = board(cSet, 540, 700, .9);
const cLeaf = leaf(cSet, 540, 1030, .9);
const cL = pill(cSet, 300, 1220, 'ഊണ് ₹100', { size: 50, bg: C.navy, fg: '#FFFFFF' });
const cR = pill(cSet, 780, 1220, 'ചോറ് ₹12', { size: 50, bg: C.lime, fg: INK });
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
    // frame 0: title + the menu board (ഊണ് ₹100) + the leaf already on screen
    const T = el('g', {}, $('front')); titleBar(T, 540, 296, 'ഹോട്ടൽ ഊണ്', '₹100', { bigSize: 160, gap: 140 });
    sfx('thud', .05, .7);
    tl.fromTo(hBoard, { y: 30 }, { y: 0, duration: .7, ease: 'power3.out', immediateRender: false }, 0);
    tl.set([hRice, hTwelve, hOurs, hEx], { opacity: 0 }, 0);
    pop(hRice, pS(si, 1), .4, 'pop');
    const t2 = pS(si, 2); const tn = wAt(si, 'പന്ത്രണ്ട', t2) - .1; const T2 = front(); titleBar(T2, 540, 296, 'ചോറിന്', 'വെറും ₹12', { bigSize: 160, gap: 140 });
    tl.to(T, { opacity: 0, duration: .25 }, tn - .05); tl.to(T2, { opacity: 1, duration: .25 }, tn);
    slam(hTwelve, tn); flash(tn + .05, .25);
    pop(hOurs, pS(si, 3), .4, null); pop(hEx, pS(si, 3) + .3, .4, null);
    tl.to(T2, { opacity: 0, duration: .25 }, sEnd(si) - .2);
    camTo(0, { s: 1.05, oy: 880 }, sEnd(si)); },
  split(si) { const t0 = sStart(si) - .2; slide(hSet, iSet, t0);
    tl.set([...BARS.map(b => b.lab), iCur, iMore, iOps, iEx], { opacity: 0 }, 0);
    BARS.forEach(b => b.g.setAttribute('transform', `translate(0 ${b.base}) scale(1 0.0001)`));
    const tAt = [t0 + .6, wAt(si, 'ഇരുപത്തി', t0), wAt(si, 'ഒൻപത്', pS(si, 2)), wAt(si, 'പതിമൂന്ന', pS(si, 3))];
    tAt.forEach((ta, i) => { const b = BARS[i], t = ta - .15; growY(b, t); tl.to(b.lab, { opacity: 1, duration: .3 }, t + .25); sfx('pop', t + .3, .45); });
    tl.to(iCur, { opacity: 1, duration: .3 }, t0 + 1.0); pop(iMore, pS(si, 1), .45, 'chime'); tl.to(iMore, { opacity: 0, duration: .3 }, pE(si, 1) + .4);
    tl.to(iEx, { opacity: 1, duration: .3 }, t0 + 1.4);
    camTo(t0, { s: 1.03, oy: 920 }, sEnd(si) - t0); },
  twist(si) { const t0 = sStart(si) - .2; slide(iSet, tSet, t0); sfx('heartbeat', t0 + .3, .45);
    tl.set([tPriceG, tShut, tDay, tSrc], { opacity: 0 }, 0);
    const t1 = pS(si, 1); tl.to(tPriceG, { opacity: 1, duration: .3 }, t1);
    tl.to(PRICE, { v: 3000, duration: Math.max(1.2, wAt(si, 'കടന്നു', t1) - t1), ease: 'power2.in' }, t1 + .2);
    tl.to(tPriceBg, { attr: { fill: RED }, duration: .3 }, wAt(si, 'കടന്നു', t1) - .1); flash(wAt(si, 'കടന്നു', t1), .25); sfx('thud', wAt(si, 'കടന്നു', t1), .7);
    const t2 = pS(si, 2); tl.fromTo(tShut, { opacity: 0, y: -120 }, { opacity: 1, y: 0, duration: .5, ease: 'power3.out', immediateRender: false }, wAt(si, 'അടച്ച', t2) - .4); sfx('hit', wAt(si, 'അടച്ച', t2) - .1, .7);
    pop(tDay, wAt(si, 'അടച്ച', t2) + .2, .4, null); tl.to(tSrc, { opacity: 1, duration: .3 }, wAt(si, 'അടച്ച', t2) + .8);
    camTo(t0, { s: 1.03, oy: 900 }, sEnd(si) - t0); },
  payoff(si) { const t0 = sStart(si) - .25; slide(tSet, iSet, t0);
    tl.set(iT1, { opacity: 0 }, t0); tl.set(iT2, { opacity: 1 }, t0); tl.set(iMore, { opacity: 0 }, t0);
    const b = BARS[4], t = wAt(si, 'നാൽപ്പ', pS(si, 1)) - .2; growY(b, t, .8); tl.to(b.lab, { opacity: 1, duration: .3 }, t + .3); sfx('coin', t + .3, .6); flash(t + .3, .2);
    pop(iOps, pS(si, 2), .4, 'pop');
    const t1 = pS(si, 3) - .25; slide(iSet, cSet, t1);
    tl.set([cL, cR, cNote], { opacity: 0 }, 0); pop(cL, t1 + .5, .45, 'coin'); slam(cR, wAt(si, 'പന്ത്രണ്ട', pS(si, 4)) - .1); tl.to(cNote, { opacity: 1, duration: .3 }, pS(si, 4) + .4);
    const sr = front(); const sp = pill(sr, 540, 1460, 'ഒരു രൂപയുടെ കണക്ക് · EP 22', { size: 40, bg: C.navy, fg: '#FFFFFF' }); tl.set(sr, { opacity: 1 }, pE(si, 4) + .1); pop(sp, pE(si, 4) + .2);
    camTo(t0, { s: 1.04 }, DUR - t0); }
};

// ---------------------------------------------------------------- per-frame drawing (called from render)
function drawTicket(t) {
  GROW.forEach(w => { const u = Math.max(.0001, w.u); w.b.g.setAttribute('transform', `translate(0 ${(w.b.base * (1 - u)).toFixed(2)}) scale(1 ${u.toFixed(4)})`); });
  tPrice.textContent = '₹' + Math.round(PRICE.v).toLocaleString('en-IN') + (PRICE.v >= 2999.5 ? '+' : '');
}
function moneyAt(t) {}
function counters(t) {}
