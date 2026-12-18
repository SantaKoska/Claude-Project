// ================================================================= GLUTATHIONE TABLET (split EP20, a content split: what's inside the ₹50 tablet from the ads, and what the research says)
// facts + sources: growth/split_20_glutathione_script.md. Generic bottle, no brand. Example label = a typical Indian 500 mg tablet.
const D = $('defs');
const grad = (tag, id, at, stops) => { el(tag, Object.assign({ id }, at), D).innerHTML = stops.map(([o, c, op]) => `<stop offset="${o}" stop-color="${c}"${op != null ? ` stop-opacity="${op}"` : ''}/>`).join(''); };
grad('linearGradient', 'bottleG', { x1: 0, y1: 0, x2: 1, y2: 0 }, [[0, '#C9CED6'], [.18, '#FFFFFF'], [.5, '#F4F6F8'], [.82, '#E3E7EC'], [1, '#AEB6C1']]);
grad('linearGradient', 'capG', { x1: 0, y1: 0, x2: 1, y2: 0 }, [[0, '#0E1430'], [.3, '#2E3C82'], [.7, '#1B2350'], [1, '#0B1026']]);
grad('radialGradient', 'tabG', { cx: .38, cy: .32, r: .8 }, [[0, '#FFFFFF'], [.55, '#F3F1EA'], [1, '#CFC9BA']]);
grad('linearGradient', 'barShine', { x1: 0, y1: 0, x2: 1, y2: 0 }, [[0, '#FFFFFF', .3], [.5, '#FFFFFF', 0], [1, '#000000', .14]]);
const CR = JSON.parse(document.getElementById('credits').textContent);
const PH = n => 'assets/split20g/' + n + '.jpg';
const RED = '#E5383B', GREEN = '#2E9E5B', ORANGE = '#F28C28', INK = '#14182B';

// ---------------------------------------------------------------- props
function bottle(parent, x, y, s = 1) { const W = el('g', {}, parent); const g = el('g', { transform: `translate(${x} ${y}) scale(${s})` }, W);
  el('ellipse', { cx: 0, cy: 250, rx: 190, ry: 24, fill: 'url(#softShadow)' }, g);
  el('rect', { x: -150, y: -170, width: 300, height: 420, rx: 46, fill: 'url(#bottleG)', stroke: '#9AA4B2', 'stroke-width': 2 }, g);
  el('rect', { x: -110, y: -250, width: 220, height: 100, rx: 18, fill: 'url(#capG)' }, g);
  for (let k = 0; k < 9; k++) el('rect', { x: -100 + k * 24, y: -244, width: 6, height: 88, rx: 3, fill: '#FFFFFF', opacity: .12 }, g);
  el('rect', { x: -150, y: -70, width: 300, height: 230, fill: C.lime }, g);
  el('rect', { x: -150, y: -70, width: 300, height: 26, fill: '#1B2350' }, g);
  text(g, 0, -57, 'DIETARY SUPPLEMENT', 16, '#FFFFFF', 'middle', { 'letter-spacing': 2 });
  text(g, 0, 0, 'GLUTATHIONE', 40, INK, 'middle', { 'font-weight': 900 });
  text(g, 0, 50, '500 mg', 46, INK, 'middle', { 'font-weight': 900 });
  text(g, 0, 110, '30 TABLETS', 22, '#3A4150', 'middle', { 'letter-spacing': 2 });
  el('rect', { x: -120, y: -160, width: 30, height: 390, rx: 15, fill: '#FFFFFF', opacity: .45 }, g);
  return W; }
function tablet(parent, x, y, r = 60) { const W = el('g', {}, parent); const g = el('g', { transform: `translate(${x} ${y})` }, W);
  el('ellipse', { cx: 6, cy: r * .62, rx: r * 1.5, ry: r * .2, fill: '#000', opacity: .14 }, g);
  el('rect', { x: -r * 1.5, y: -r * .62, width: r * 3, height: r * 1.24, rx: r * .62, fill: 'url(#tabG)', stroke: '#BDB6A4', 'stroke-width': 2 }, g);
  el('line', { x1: 0, y1: -r * .5, x2: 0, y2: r * .5, stroke: '#C9C2B0', 'stroke-width': 3 }, g);
  return W; }

// ================================================================= SETS
const SETS2 = $('sets');
// hook: body (free) vs tablet (₹50)
const hSet = el('g', {}, SETS2);
const hBody = el('g', {}, hSet);
const hb = el('g', { transform: 'translate(290 860)' }, hBody);
el('circle', { cx: 0, cy: -170, r: 70, fill: '#1B2350' }, hb);
el('path', { d: 'M -120 220 L -120 -20 Q -120 -80 -60 -80 L 60 -80 Q 120 -80 120 -20 L 120 220 Z', fill: '#1B2350' }, hb);
const hCell = el('g', {}, hb); for (let k = 0; k < 7; k++) el('circle', { cx: -60 + (k % 3) * 60, cy: 0 + Math.floor(k / 3) * 60, r: 16, fill: C.lime, opacity: .9 }, hCell);
const hFree = pill(hSet, 290, 1160, 'ശരീരം ഉണ്ടാക്കും · ₹0', { size: 36, bg: GREEN, fg: '#FFFFFF' });
const hBot = bottle(hSet, 780, 850, .9);
const hPrice = pill(hSet, 780, 1160, 'ഒന്നിന് ≈ ₹50', { size: 44, bg: RED, fg: '#FFFFFF' });
const hVs = text(hSet, 535, 860, 'VS', 90, RED, 'middle', { 'font-weight': 900 });
const hQ = pill(hSet, 540, 1300, 'അകത്ത് എന്ത്?', { size: 54, bg: C.lime, fg: INK });
const hOurs = pill(hSet, 540, 1420, 'ഓൺലൈൻ പഠനങ്ങൾ · ഞങ്ങളുടെ നോട്ടം', { size: 30, bg: C.navy, fg: '#FFFFFF', pad: 24 });

// inside: one tablet, split by mg
const iSet = el('g', { opacity: 0 }, SETS2);
titleBar(iSet, 540, 296, 'ഒരു ഗുളികയിൽ', 'എന്തൊക്കെ?', { bigSize: 110, gap: 124 });
const ITAB = tablet(iSet, 180, 590, 50);
const BARS = [ // bottom -> top, height by mg (vitamin C varies by brand: shown as a small band)
  { k: 'gsh', mg: 500, col: C.lime, name: 'ഗ്ലൂട്ടാത്തയോൺ', v: '500 mg', w: 'ഗ്ലൂട്ടാത്തയോൺ' },
  { k: 'ala', mg: 100, col: ORANGE, name: 'ആൽഫ ലിപോയിക് ആസിഡ്', v: '100 mg', w: 'ആൽഫ' },
  { k: 'gse', mg: 100, col: '#9B6BD6', name: 'ഗ്രേപ്പ് സീഡ് സത്ത്', v: '100 mg', w: 'ഗ്രേപ്പ്' },
  { k: 'vc', mg: 60, col: '#4F8DF5', name: 'വിറ്റാമിൻ സി', v: 'കുറച്ച്', w: 'വിറ്റാമിൻ' }];
const BK = .78, BX = 180, BBASE = 1340, BW = 220;
let cum = 0; const GROW = [];
BARS.forEach((b, i) => { const h = b.mg * BK; const y1 = BBASE - cum - h - i * 14; cum += h; b.y1 = y1; b.h = h;
  const W0 = el('g', {}, iSet); const g = el('g', {}, W0);
  el('rect', { x: BX - BW / 2 + 10, y: y1 + 10, width: BW, height: h, rx: 10, fill: '#000', opacity: .14 }, g);
  el('rect', { x: BX - BW / 2, y: y1, width: BW, height: h, rx: 10, fill: b.col }, g); el('rect', { x: BX - BW / 2, y: y1, width: BW, height: h, rx: 10, fill: 'url(#barShine)' }, g);
  b.W = W0; b.g = g;
  const ly = y1 + h / 2; b.lab = el('g', {}, iSet);
  el('polyline', { points: `${BX + BW / 2},${ly} ${BX + BW / 2 + 40},${ly}`, stroke: C.navy, 'stroke-width': 4, fill: 'none' }, b.lab);
  el('circle', { cx: BX + BW / 2, cy: ly, r: 8, fill: C.lime, stroke: C.navy, 'stroke-width': 3 }, b.lab);
  const p = pill(b.lab, BX + BW / 2 + 44, ly, b.name + '  ' + b.v, { size: 36, bg: i === 0 ? C.lime : C.navy, fg: i === 0 ? INK : '#FFFFFF', anchor: 'start', pad: 22 });
  if (p.W > 940 - (BX + BW / 2 + 44)) p.setAttribute('transform', `translate(${BX + BW / 2 + 44} ${ly}) scale(${((940 - BX - BW / 2 - 44) / p.W).toFixed(3)})`);
});
const iEx = pill(iSet, 540, 1440, 'EXAMPLE · TYPICAL LABEL · BRANDS VARY', { size: 22, bg: '#FFFFFF', fg: '#5A6070', pad: 20 });

// works: +30% while you take it, back to baseline a month after stopping
const wSet = el('g', { opacity: 0 }, SETS2);
const wT1 = el('g', {}, wSet); titleBar(wT1, 540, 296, 'ഫലിക്കുമോ?', '+30%', { bigSize: 140, gap: 132 });
const wCard = el('g', {}, wSet); el('rect', { x: 90, y: 520, width: 900, height: 760, rx: 36, fill: 'url(#navyCard)', filter: 'url(#shadow)' }, wCard);
text(wCard, 150, 590, 'ശരീരത്തിലെ ഗ്ലൂട്ടാത്തയോൺ', 36, '#FFFFFF', 'start');
text(wCard, 150, 640, '1,000 mg / ദിവസം · 6 മാസം', 28, '#8F98C8', 'start');
const GX0 = 170, GX1 = 910, GY0 = 1120, GY1 = 760;   // axes: x 0..7 months, y baseline..+35%
el('line', { x1: GX0, x2: GX1, y1: GY0, y2: GY0, stroke: '#4A5590', 'stroke-width': 3 }, wCard);
el('line', { x1: GX0, x2: GX1, y1: GY0 - 0.30 * (GY0 - GY1) / .35, y2: GY0 - 0.30 * (GY0 - GY1) / .35, stroke: '#4A5590', 'stroke-width': 2, 'stroke-dasharray': '8 10' }, wCard);
text(wCard, GX0, GY0 + 40, '0', 26, '#8F98C8', 'middle'); text(wCard, GX0 + (GX1 - GX0) * 6 / 7, GY0 + 40, '6 മാസം', 26, '#8F98C8', 'middle'); text(wCard, GX1, GY0 + 40, '+1', 26, '#8F98C8', 'middle');
const gpt = m => { const v = m <= 6 ? .30 * (1 - Math.exp(-m * .9)) / (1 - Math.exp(-5.4)) : .30 * (1 - (m - 6)); return [GX0 + (GX1 - GX0) * m / 7, GY0 - Math.max(0, v) * (GY0 - GY1) / .35]; };
const gLine = el('polyline', { fill: 'none', stroke: C.lime, 'stroke-width': 10, 'stroke-linecap': 'round', 'stroke-linejoin': 'round' }, wCard);
const gDot = el('circle', { r: 14, fill: C.lime, stroke: '#FFFFFF', 'stroke-width': 4 }, wCard);
const gStop = el('g', { opacity: 0 }, wCard); el('line', { x1: GX0 + (GX1 - GX0) * 6 / 7, x2: GX0 + (GX1 - GX0) * 6 / 7, y1: GY1 - 20, y2: GY0, stroke: RED, 'stroke-width': 4, 'stroke-dasharray': '10 8' }, gStop);
const gStopP = pill(wCard, GX0 + (GX1 - GX0) * 6 / 7 - 10, GY1 - 50, 'നിർത്തി', { size: 30, bg: RED, fg: '#FFFFFF' });
const gPlus = pill(wCard, GX0 + (GX1 - GX0) * 4 / 7, GY1 + 30, '+30%', { size: 40, bg: C.lime, fg: INK });
const gBack = pill(wCard, GX1 - 70, GY0 - 70, 'പഴയപടി', { size: 34, bg: '#FFFFFF', fg: INK });
const wSrc = text(wCard, 540, 1240, 'RANDOMISED TRIAL · 54 ADULTS · RICHIE ET AL., EUR J NUTR 2015', 20, '#8F98C8', 'middle', { 'letter-spacing': 1 });
const GL = { m: 0 };

// skin: what the studies show
const sSet = el('g', { opacity: 0 }, SETS2);
titleBar(sSet, 540, 296, 'നിറം വെക്കുമോ?', 'ഉറപ്പില്ല', { bigSize: 130, gap: 128, barFill: '#FFD23F' });
const sRows = [['~', ORANGE, 'വെയിലേൽക്കുന്ന ഭാഗത്ത്', 'ചെറിയ മാറ്റം · ചില പഠനങ്ങൾ'], ['✗', RED, 'കാര്യമായ വ്യത്യാസം', 'ഇല്ലാത്ത പഠനങ്ങളും'], ['↓', '#4F8DF5', 'വയറ്റിൽ നിന്ന്', 'ആഗിരണം കുറവ്']].map(([ic, col, a, b], i) => {
  const W0 = el('g', {}, sSet); const g = el('g', { transform: `translate(540 ${620 + i * 230})` }, W0);
  el('rect', { x: -430, y: -95, width: 860, height: 190, rx: 30, fill: '#FFFFFF', filter: 'url(#shadow)' }, g);
  el('circle', { cx: -330, cy: 0, r: 62, fill: col }, g); text(g, -330, 4, ic, 70, '#FFFFFF', 'middle', { 'font-family': 'Inter', 'font-weight': 900 });
  text(g, -230, -30, a, 40, INK, 'start'); text(g, -230, 34, b, 34, '#5A6070', 'start'); return W0; });
const sSrc = pill(sSet, 540, 1330, 'SYSTEMATIC REVIEW 2019 · RCT 2021 · SONTHALIA 2018', { size: 20, bg: '#FFFFFF', fg: '#5A6070', pad: 20 });

// twist: 60 of 61 supplement ads broke the code
const aSet = el('g', { opacity: 0 }, SETS2);
titleBar(aSet, 540, 296, 'സപ്ലിമെന്റ് പരസ്യങ്ങൾ', '60 / 61', { bigSize: 140, gap: 132, barFill: '#FFD23F' });
const ADS = []; const AX0 = 150, AY0 = 560, AS = 112;
for (let k = 0; k < 61; k++) { const c = k % 8, r = Math.floor(k / 8); const W0 = el('g', {}, aSet); const g = el('g', { transform: `translate(${AX0 + c * AS} ${AY0 + r * 92})` }, W0);
  el('rect', { x: -44, y: -36, width: 88, height: 72, rx: 10, fill: '#FFFFFF', stroke: '#C9CED6', 'stroke-width': 2 }, g);
  el('rect', { x: -32, y: -24, width: 30, height: 30, rx: 5, fill: '#DCE1E8' }, g); el('rect', { x: 4, y: -22, width: 30, height: 7, rx: 3, fill: '#C9CED6' }, g); el('rect', { x: 4, y: -8, width: 22, height: 7, rx: 3, fill: '#C9CED6' }, g);
  const x = el('g', { opacity: 0 }, g); el('rect', { x: -44, y: -36, width: 88, height: 72, rx: 10, fill: RED, opacity: .92 }, x); text(x, 0, 2, '✗', 44, '#FFFFFF', 'middle', { 'font-family': 'Inter', 'font-weight': 900 });
  ADS.push({ W0, x }); }
const aLab = pill(aSet, 540, 1320, 'ചട്ടം ലംഘിച്ചു', { size: 52, bg: RED, fg: '#FFFFFF' });
const aSrc = pill(aSet, 540, 1430, 'ASCI · "A PILL FOR THOUGHT" · OCT 2026', { size: 22, bg: '#FFFFFF', fg: '#5A6070', pad: 20 });

// payoff: the injection warning, then the callback
const pSet = el('g', { opacity: 0 }, SETS2);
titleBar(pSet, 540, 296, 'ഇഞ്ചക്ഷൻ · ഡ്രിപ്പ്', 'മുന്നറിയിപ്പ്', { bigSize: 110, gap: 124, barFill: '#FFD23F' });
const pWarn = el('g', {}, pSet); const pw = el('g', { transform: 'translate(540 800)' }, pWarn);
el('rect', { x: -400, y: -220, width: 800, height: 440, rx: 36, fill: '#FFFFFF', filter: 'url(#shadow)' }, pw);
const syr = el('g', { transform: 'translate(-200 -20) rotate(-35)' }, pw);
el('rect', { x: -120, y: -26, width: 200, height: 52, rx: 8, fill: '#E9F2FB', stroke: '#7E8892', 'stroke-width': 3 }, syr); el('rect', { x: -60, y: -20, width: 120, height: 40, fill: '#9CC3E0' }, syr);
el('rect', { x: 80, y: -6, width: 70, height: 12, fill: '#7E8892' }, syr); el('rect', { x: -160, y: -34, width: 40, height: 68, rx: 6, fill: '#7E8892' }, syr);
el('circle', { cx: -200, cy: -20, r: 140, fill: 'none', stroke: RED, 'stroke-width': 14 }, pw); el('line', { x1: -300, y1: -120, x2: -100, y2: 80, stroke: RED, 'stroke-width': 14, 'stroke-linecap': 'round' }, pw);
text(pw, 40, -90, 'കരൾ', 52, INK, 'start'); text(pw, 40, -10, 'വൃക്ക', 52, INK, 'start'); text(pw, 40, 70, 'നാഡികൾ', 52, INK, 'start');
text(pw, 0, 170, 'PHILIPPINES FDA ADVISORY · 2019', 22, '#5A6070', 'middle', { 'letter-spacing': 1.5 });
const pOk = pill(pSet, 540, 1150, 'ഇന്ത്യയിൽ കിട്ടുന്നത് പ്രധാനമായും ഗുളിക', { size: 30, bg: C.navy, fg: '#FFFFFF' });
const cSet = el('g', { opacity: 0 }, SETS2);
titleBar(cSet, 540, 296, 'ഗ്ലൂട്ടാത്തയോൺ', 'ഗുളിക vs ശരീരം', { bigSize: 100, gap: 118 });
const cL = el('g', {}, cSet); const cl = el('g', { transform: 'translate(290 880)' }, cL);
el('rect', { x: -220, y: -260, width: 440, height: 520, rx: 34, fill: 'url(#navyCard)', filter: 'url(#shadow)' }, cl);
tablet(cl, 0, -120, 46); text(cl, 0, 20, 'ഗുളിക', 52, '#FFFFFF', 'middle'); text(cl, 0, 120, '₹1,500', 84, C.lime, 'middle', { 'font-weight': 900 }); text(cl, 0, 200, '/ മാസം', 34, '#8F98C8', 'middle');
const cR = el('g', {}, cSet); const cr = el('g', { transform: 'translate(790 880)' }, cR);
el('rect', { x: -220, y: -260, width: 440, height: 520, rx: 34, fill: GREEN, filter: 'url(#shadow)' }, cr);
el('circle', { cx: 0, cy: -150, r: 40, fill: '#FFFFFF' }, cr); el('path', { d: 'M -60 -40 L -60 -90 Q -60 -110 -40 -110 L 40 -110 Q 60 -110 60 -90 L 60 -40 Z', fill: '#FFFFFF' }, cr);
text(cr, 0, 20, 'ശരീരം', 52, '#FFFFFF', 'middle'); text(cr, 0, 120, '₹0', 96, '#FFFFFF', 'middle', { 'font-weight': 900 }); text(cr, 0, 200, 'സൗജന്യം', 34, '#D8F3E2', 'middle');
const cNote = pill(cSet, 540, 1250, 'നിർത്തിയാൽ പഴയപടി · EXAMPLE PRICE', { size: 26, bg: '#FFFFFF', fg: '#5A6070', pad: 22 });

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
    // frame 0: the title, the body (₹0) vs the bottle (≈₹50) already on screen
    const T = el('g', {}, $('front')); titleBar(T, 540, 296, 'ശരീരം ഉണ്ടാക്കുന്നത്', 'സൗജന്യം', { bigSize: 130, gap: 128 });
    sfx('thud', .05, .7);
    tl.fromTo(hBot, { y: 40 }, { y: 0, duration: .7, ease: 'power3.out', immediateRender: false }, 0);
    const t1 = pS(si, 1); const T2 = front(); titleBar(T2, 540, 296, 'പരസ്യത്തിലെ ഗുളിക', 'ഒന്നിന് ≈ ₹50', { bigSize: 120, gap: 128 });
    tl.to(T, { opacity: 0, duration: .25 }, t1 - .1); tl.to(T2, { opacity: 1, duration: .25 }, t1 - .05);
    tl.set([hPrice, hQ, hOurs], { opacity: 0 }, 0); slam(hPrice, wAt(si, 'അൻപത്', t1) - .1); flash(wAt(si, 'അൻപത്', t1), .25);
    pop(hQ, pS(si, 2), .45, 'pop'); pop(hOurs, pS(si, 3), .4, null);
    tl.to(T2, { opacity: 0, duration: .25 }, sEnd(si) - .2);
    camTo(0, { s: 1.04, oy: 900 }, sEnd(si)); },
  inside(si) { const t0 = sStart(si) - .2; slide(hSet, iSet, t0);
    tl.set(BARS.map(b => b.lab), { opacity: 0 }, 0); tl.set(iEx, { opacity: 0 }, 0);
    BARS.forEach((b, i) => { b.g.setAttribute('transform', `translate(0 ${BBASE}) scale(1 0.0001)`); const t = wAt(si, b.w, t0) - .15; growY(b, t); tl.to(b.lab, { opacity: 1, duration: .3 }, t + .25); sfx('pop', t + .3, .45); });
    tl.to(iEx, { opacity: 1, duration: .3 }, pS(si, 1));
    camTo(t0, { s: 1.03, oy: 920 }, sEnd(si) - t0); },
  works(si) { const t0 = sStart(si) - .2; slide(iSet, wSet, t0);
    tl.set([gPlus, gBack, gStopP], { opacity: 0 }, 0);
    const tg = pS(si, 1); tl.to(GL, { m: 6, duration: Math.max(1.5, pE(si, 1) - tg), ease: 'none' }, tg); pop(gPlus, wAt(si, 'മുപ്പത്', tg) - .1, .45, 'chime');
    const ts = pS(si, 2); tl.to(gStop, { opacity: 1, duration: .3 }, ts); pop(gStopP, ts, .4, 'hit');
    tl.to(GL, { m: 7, duration: 1.0, ease: 'power1.in' }, wAt(si, 'മാസത്തിൽ', ts) - .2); pop(gBack, wAt(si, 'പഴയ', ts), .45, 'pop');
    camTo(t0, { s: 1.03, oy: 900 }, sEnd(si) - t0); },
  skin(si) { const t0 = sStart(si) - .2; slide(wSet, sSet, t0);
    tl.set([...sRows, sSrc], { opacity: 0 }, 0);
    [[0, 2, 'വെയില'], [1, 3, 'കാര്യമായ'], [2, 4, 'വയറ്റിൽ']].forEach(([i, j, w]) => { const t = wAt(si, w, pS(si, j)) - .15; tl.to(sRows[i], { opacity: 1, duration: .25 }, t); tl.fromTo(sRows[i], { x: 80 }, { x: 0, duration: .45, ease: 'back.out(1.6)', immediateRender: false }, t); sfx('pop', t, .45); });
    tl.to(sSrc, { opacity: 1, duration: .3 }, pS(si, 2) + 1);
    camTo(t0, { s: 1.03, oy: 900 }, sEnd(si) - t0); },
  ads(si) { const t0 = sStart(si) - .2; slide(sSet, aSet, t0); sfx('heartbeat', t0 + .3, .45);
    tl.set([aLab, aSrc], { opacity: 0 }, 0);
    const ta = pS(si, 1); ADS.forEach((a, k) => tl.fromTo(a.W0, { opacity: 0 }, { opacity: 1, duration: .15, immediateRender: false }, ta + k * .025));
    const tx = pS(si, 2); ADS.forEach((a, k) => { if (k !== 37) tl.to(a.x, { opacity: 1, duration: .12 }, tx + (k % 61) * .022); }); for (let k = 0; k < 10; k++) sfx('tick', tx + k * .13, .3);
    slam(aLab, tx + .4); tl.to(aSrc, { opacity: 1, duration: .3 }, tx + 1.0);
    camTo(t0, { s: 1.03, oy: 880 }, sEnd(si) - t0); },
  payoff(si) { const t0 = sStart(si) - .2; slide(aSet, pSet, t0);
    tl.set(pOk, { opacity: 0 }, 0); tl.to(pOk, { opacity: 1, duration: .3 }, pE(si, 0) - .6);
    const t1 = pS(si, 1) - .2; slide(pSet, cSet, t1);
    tl.set([cL, cR, cNote], { opacity: 0 }, 0); pop(cL, t1 + .4, .45, 'coin'); pop(cR, pS(si, 2) - .1, .45, 'chime'); tl.to(cNote, { opacity: 1, duration: .3 }, pS(si, 2) + .4);
    const sr = front(); const sp = pill(sr, 540, 1420, 'ഒരു രൂപയുടെ കണക്ക് · EP 20', { size: 40, bg: C.navy, fg: '#FFFFFF' }); tl.set(sr, { opacity: 1 }, pE(si, 2) + .1); pop(sp, pE(si, 2) + .2);
    camTo(t0, { s: 1.04 }, DUR - t0); }
};

// ---------------------------------------------------------------- per-frame drawing (called from render)
function drawTicket(t) {
  GROW.forEach(w => { const u = Math.max(.0001, w.u); w.b.g.setAttribute('transform', `translate(0 ${(BBASE * (1 - u)).toFixed(2)}) scale(1 ${u.toFixed(4)})`); });
  const n = 40, pts = []; for (let k = 0; k <= n; k++) { const m = GL.m * k / n; pts.push(gpt(m).map(v => v.toFixed(1)).join(',')); }
  gLine.setAttribute('points', pts.join(' ')); const [dx, dy] = gpt(GL.m); gDot.setAttribute('cx', dx); gDot.setAttribute('cy', dy); gDot.setAttribute('opacity', GL.m > 0 ? 1 : 0);
}
function moneyAt(t) {}
function counters(t) {}
