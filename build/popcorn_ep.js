// ================================================================= MULTIPLEX POPCORN (split EP21: where a ₹300 popcorn goes)
// facts + sources: growth/split_21_popcorn_script.md. Generic striped tub, no brand, no drawn food (owner rule): the tub only.
const D = $('defs');
const grad = (tag, id, at, stops) => { el(tag, Object.assign({ id }, at), D).innerHTML = stops.map(([o, c, op]) => `<stop offset="${o}" stop-color="${c}"${op != null ? ` stop-opacity="${op}"` : ''}/>`).join(''); };
grad('linearGradient', 'tubShade', { x1: 0, y1: 0, x2: 1, y2: 0 }, [[0, '#000000', .28], [.22, '#FFFFFF', .18], [.45, '#FFFFFF', 0], [.8, '#000000', .1], [1, '#000000', .32]]);
grad('linearGradient', 'tubIn', { x1: 0, y1: 0, x2: 0, y2: 1 }, [[0, '#7A1418'], [1, '#3A080B']]);
grad('linearGradient', 'barShine', { x1: 0, y1: 0, x2: 1, y2: 0 }, [[0, '#FFFFFF', .3], [.5, '#FFFFFF', 0], [1, '#000000', .14]]);
grad('linearGradient', 'hbarShine', { x1: 0, y1: 0, x2: 0, y2: 1 }, [[0, '#FFFFFF', .28], [.5, '#FFFFFF', 0], [1, '#000000', .16]]);
const CR = JSON.parse(document.getElementById('credits').textContent);
const PH = n => 'assets/split21/' + n + '.jpg';
const RED = '#D7262E', GREEN = '#2E9E5B', ORANGE = '#F28C28', BLUE = '#4F8DF5', INK = '#14182B';

// ---------------------------------------------------------------- prop: an empty striped cinema tub (no food drawn)
let TUBN = 0;
function tub(parent, x, y, s = 1) { const W = el('g', {}, parent); const g = el('g', { transform: `translate(${x} ${y}) scale(${s})` }, W);
  const id = 'tubClip' + (TUBN++); const cp = el('clipPath', { id }, D); el('path', { d: 'M -180 -220 L 180 -220 L 130 220 Q 0 236 -130 220 Z' }, cp);
  el('ellipse', { cx: 0, cy: 236, rx: 200, ry: 26, fill: 'url(#softShadow)' }, g);
  const body = el('g', { 'clip-path': `url(#${id})` }, g);
  el('rect', { x: -200, y: -240, width: 400, height: 500, fill: '#FFFFFF' }, body);
  for (let k = -4; k <= 4; k += 2) el('path', { d: `M ${k * 40 - 20} -230 L ${k * 40 + 20} -230 L ${k * 29 + 14} 240 L ${k * 29 - 14} 240 Z`, fill: RED }, body);
  el('rect', { x: -200, y: -240, width: 400, height: 500, fill: 'url(#tubShade)' }, body);
  el('rect', { x: -200, y: -60, width: 400, height: 96, fill: C.navy }, body);
  text(body, 0, -12, 'POPCORN', 50, '#FFFFFF', 'middle', { 'font-weight': 900, 'letter-spacing': 6 });
  el('ellipse', { cx: 0, cy: -220, rx: 180, ry: 30, fill: 'url(#tubIn)' }, g);
  el('ellipse', { cx: 0, cy: -220, rx: 180, ry: 30, fill: 'none', stroke: '#F3EFE6', 'stroke-width': 10 }, g);
  return W; }

// ================================================================= SETS
const SETS2 = $('sets');
// hook: the tub, ₹300, then ₹61
const hSet = el('g', {}, SETS2);
const hTub = tub(hSet, 540, 860, 1.05);
const hIng = pill(hSet, 540, 1200, 'ചോളം + എണ്ണ + ടബ്ബ് = ₹61', { size: 44, bg: C.lime, fg: INK });
const hOurs = pill(hSet, 540, 1330, 'ഓൺലൈൻ കണക്കുകൾ · ഞങ്ങളുടെ കൂട്ടൽ', { size: 30, bg: '#FFFFFF', fg: '#5A6070', pad: 24 });
const hEx = pill(hSet, 540, 1420, 'EXAMPLE · APPROX.', { size: 22, bg: '#FFFFFF', fg: '#5A6070', pad: 20 });

// split: ₹300 stacked by rupees (ingredients at the base, GST, then the theatre's share)
const iSet = el('g', { opacity: 0 }, SETS2);
const iT1 = el('g', {}, iSet); titleBar(iT1, 540, 296, '₹300 പോപ്കോൺ', 'എവിടെ പോകുന്നു?', { bigSize: 100, gap: 118 });
const BARS = [ // bottom -> top
  { k: 'ing', v: 61, col: BLUE, name: 'ചേരുവകൾ ₹61', w: 'അറുപത്തിയൊന്ന്' },
  { k: 'gst', v: 14, col: ORANGE, name: 'GST 5% ₹14', w: 'ജി' },
  { k: 'th', v: 225, col: GREEN, name: 'തിയേറ്റർ ₹225', w: 'ഇരുനൂറ്റി' }];
const BK = 2.35, BX = 220, BBASE = 1360, BW = 240;
let cum = 0; const GROW = [];
BARS.forEach((b, i) => { const h = Math.max(30, b.v * BK); const y1 = BBASE - cum - h - i * 12; cum += h; b.y1 = y1; b.h = h;
  const W0 = el('g', {}, iSet); const g = el('g', {}, W0);
  el('rect', { x: BX - BW / 2 + 10, y: y1 + 10, width: BW, height: h, rx: 10, fill: '#000', opacity: .14 }, g);
  el('rect', { x: BX - BW / 2, y: y1, width: BW, height: h, rx: 10, fill: b.col }, g); el('rect', { x: BX - BW / 2, y: y1, width: BW, height: h, rx: 10, fill: 'url(#barShine)' }, g);
  b.W = W0; b.g = g; b.base = BBASE - (cum - h) - i * 12;
  const ly = y1 + h / 2; b.lab = el('g', {}, iSet);
  el('polyline', { points: `${BX + BW / 2},${ly} ${BX + BW / 2 + 40},${ly}`, stroke: C.navy, 'stroke-width': 4, fill: 'none' }, b.lab);
  el('circle', { cx: BX + BW / 2, cy: ly, r: 8, fill: C.lime, stroke: C.navy, 'stroke-width': 3 }, b.lab);
  pill(b.lab, BX + BW / 2 + 44, ly, b.name, { size: 44, bg: i === 2 ? C.lime : C.navy, fg: i === 2 ? INK : '#FFFFFF', anchor: 'start', pad: 24 });
});
const iPvr = pill(iSet, 640, BARS[0].y1 + BARS[0].h / 2 + 96, 'PVR INOX · ഭക്ഷണച്ചെലവ് 21.5%', { size: 28, bg: '#FFFFFF', fg: INK, pad: 22 });
const iOps = pill(iSet, 640, BARS[2].y1 + BARS[2].h / 2 + 100, 'ശമ്പളം · വാടക · കറന്റ്', { size: 34, bg: '#FFFFFF', fg: INK, pad: 24 });
const iEx = pill(iSet, 540, 1470, 'EXAMPLE · APPROX. · OUR CALCULATION', { size: 22, bg: '#FFFFFF', fg: '#5A6070', pad: 20 });

// twist: every ₹100 of a ticket vs every ₹100 of popcorn
const tSet = el('g', { opacity: 0 }, SETS2);
const tT1 = el('g', {}, tSet); titleBar(tT1, 540, 296, 'ഓരോ ₹100-ലും', 'ഒരു കൗതുകം', { bigSize: 120, gap: 128, barFill: '#FFD23F' });
const HX0 = 120, HW = 820, HH = 150;
function hbar(y, label, segs) { const g = el('g', {}, tSet); text(g, HX0, y - 60, label, 46, INK, 'start', { 'font-family': 'Anek' });
  const parts = []; let x = HX0;
  segs.forEach(([v, col, big, small]) => { const w = HW * v / 100; const s = el('g', {}, g);
    el('rect', { x, y, width: w - 6, height: HH, rx: 14, fill: col }, s); el('rect', { x, y, width: w - 6, height: HH, rx: 14, fill: 'url(#hbarShine)' }, s);
    text(s, x + (w - 6) / 2, y + 58, big, 60, '#FFFFFF', 'middle', { 'font-weight': 900 }); text(s, x + (w - 6) / 2, y + 114, small, 30, '#FFFFFF', 'middle');
    parts.push({ s, x0: x }); x += w; });
  return { g, parts }; }
const tTick = hbar(640, 'ടിക്കറ്റ് ₹100', [[45, ORANGE, '₹45', 'വിതരണക്കാർക്ക്'], [55, C.navy, '₹55', 'തിയേറ്റർ']]);
const tPop = hbar(1010, 'പോപ്കോൺ ₹100', [[22, BLUE, '₹22', 'ചെലവ്'], [78, GREEN, '₹78', 'തിയേറ്റർ']]);
const tSrc = pill(tSet, 540, 1300, 'APPROX. · FILM HIRE ≈ 45% · FOOD COST ≈ 22%', { size: 22, bg: '#FFFFFF', fg: '#5A6070', pad: 20 });

// payoff: average spend per person (ticket vs food), then the callback
const pSet = el('g', { opacity: 0 }, SETS2);
const pT1 = el('g', {}, pSet); titleBar(pT1, 540, 296, 'ഒരാൾ ശരാശരി', 'ഭക്ഷണം ₹147', { bigSize: 120, gap: 128 });
const PB = [{ v: 280, col: C.navy, name: 'ടിക്കറ്റ്', x: 340 }, { v: 147, col: GREEN, name: 'ഭക്ഷണം', x: 740 }];
const PBASE = 1150, PK = 1.9, PW = 260; const PGROW = [];
PB.forEach(b => { const h = b.v * PK; const W0 = el('g', {}, pSet); const g = el('g', {}, W0);
  el('rect', { x: b.x - PW / 2 + 10, y: PBASE - h + 10, width: PW, height: h, rx: 14, fill: '#000', opacity: .14 }, g);
  el('rect', { x: b.x - PW / 2, y: PBASE - h, width: PW, height: h, rx: 14, fill: b.col }, g); el('rect', { x: b.x - PW / 2, y: PBASE - h, width: PW, height: h, rx: 14, fill: 'url(#barShine)' }, g);
  b.g = g; b.W = W0; b.num = text(pSet, b.x, PBASE - h - 50, '₹' + b.v, 64, INK, 'middle', { 'font-weight': 900 });
  b.lab = pill(pSet, b.x, PBASE + 60, b.name, { size: 40, bg: '#FFFFFF', fg: INK }); });
const pHalf = pill(pSet, 540, 1330, 'ടിക്കറ്റിന്റെ പകുതിയോളം', { size: 44, bg: C.lime, fg: INK });
const pSrc = pill(pSet, 540, 1440, 'PVR INOX FY26 · AVG TICKET ₹280 · F&B PER HEAD ₹147', { size: 20, bg: '#FFFFFF', fg: '#5A6070', pad: 20 });
const cSet = el('g', { opacity: 0 }, SETS2);
titleBar(cSet, 540, 296, 'മുന്നൂറ് രൂപയുടെ പോപ്കോൺ', 'ചേരുവകൾ ₹61', { bigSize: 110, gap: 124 });
const cTub = tub(cSet, 540, 820, .95);
const cL = pill(cSet, 300, 1120, 'വില ₹300', { size: 50, bg: C.navy, fg: '#FFFFFF' });
const cR = pill(cSet, 780, 1120, 'ചേരുവകൾ ₹61', { size: 50, bg: C.lime, fg: INK });
const cNote = pill(cSet, 540, 1260, 'EXAMPLE · APPROX. · OUR CALCULATION', { size: 22, bg: '#FFFFFF', fg: '#5A6070', pad: 20 });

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
    // frame 0: the title + the tub + ₹300 already on screen
    const T = el('g', {}, $('front')); titleBar(T, 540, 296, 'മൾട്ടിപ്ലക്സ് പോപ്കോൺ', '≈ ₹300', { bigSize: 150, gap: 136 });
    sfx('thud', .05, .7);
    tl.fromTo(hTub, { y: 40 }, { y: 0, duration: .7, ease: 'power3.out', immediateRender: false }, 0);
    const t1 = pS(si, 1); const T2 = front(); titleBar(T2, 540, 296, 'അകത്തുള്ളതിന്', 'വെറും ₹61', { bigSize: 150, gap: 136 });
    const tn = wAt(si, 'അറുപത്', t1) - .1;
    tl.to(T, { opacity: 0, duration: .25 }, tn - .05); tl.to(T2, { opacity: 1, duration: .25 }, tn);
    tl.set([hIng, hOurs, hEx], { opacity: 0 }, 0); slam(hIng, tn); flash(tn + .05, .25);
    pop(hOurs, pS(si, 2), .4, null); pop(hEx, pS(si, 2) + .3, .4, null);
    tl.to(T2, { opacity: 0, duration: .25 }, sEnd(si) - .2);
    camTo(0, { s: 1.05, oy: 880 }, sEnd(si)); },
  split(si) { const t0 = sStart(si) - .2; slide(hSet, iSet, t0);
    tl.set([...BARS.map(b => b.lab), iPvr, iOps, iEx], { opacity: 0 }, 0);
    const tAt = [wAt(si, 'അറുപത്', pS(si, 3)), wAt(si, 'പതിനാല്', t0), wAt(si, 'ഇരുനൂറ്', pS(si, 4))];
    BARS.forEach((b, i) => { b.g.setAttribute('transform', `translate(0 ${b.base}) scale(1 0.0001)`); const t = tAt[i] - .15; growY(b, t); tl.to(b.lab, { opacity: 1, duration: .3 }, t + .25); sfx('pop', t + .3, .45); });
    pop(iPvr, pS(si, 2) + .2, .4, null); pop(iOps, pS(si, 5), .4, 'pop'); tl.to(iEx, { opacity: 1, duration: .3 }, pS(si, 1));
    camTo(t0, { s: 1.03, oy: 920 }, sEnd(si) - t0); },
  twist(si) { const t0 = sStart(si) - .2; slide(iSet, tSet, t0); sfx('heartbeat', t0 + .3, .45);
    tl.set([tTick.g, tPop.g, tSrc], { opacity: 0 }, 0);
    const ta = pS(si, 1) - .1; tl.to(tTick.g, { opacity: 1, duration: .3 }, ta);
    tTick.parts.forEach((p, k) => tl.fromTo(p.s, { opacity: 0, x: -60 }, { opacity: 1, x: 0, duration: .45, ease: 'power3.out', immediateRender: false }, k ? ta + .6 : wAt(si, 'നാൽപ്പ', ta) - .1));
    sfx('pop', wAt(si, 'നാൽപ്പ', ta), .45);
    const tb = pS(si, 2) - .1; tl.to(tPop.g, { opacity: 1, duration: .3 }, tb);
    tl.fromTo(tPop.parts[0].s, { opacity: 0, x: -60 }, { opacity: 1, x: 0, duration: .45, ease: 'power3.out', immediateRender: false }, tb + .3);
    const t78 = wAt(si, 'എഴുപ', tb) - .1; slam(tPop.parts[1].s, t78); flash(t78 + .05, .25);
    tl.to(tSrc, { opacity: 1, duration: .3 }, t78 + .8);
    camTo(t0, { s: 1.03, oy: 900 }, sEnd(si) - t0); },
  payoff(si) { const t0 = sStart(si) - .2; slide(tSet, pSet, t0);
    tl.set([...PB.map(b => b.num), ...PB.map(b => b.lab), pHalf, pSrc], { opacity: 0 }, 0);
    PB.forEach((b, i) => { b.g.setAttribute('transform', `translate(0 ${PBASE}) scale(1 0.0001)`); const t = i ? wAt(si, 'നൂറ്റി', t0) - .2 : t0 + .5; const w = { b, u: 0, base: PBASE }; PGROW.push(w);
      tl.fromTo(w, { u: 0 }, { u: 1, duration: .6, ease: 'power3.out', immediateRender: false }, t); tl.to([b.num, b.lab], { opacity: 1, duration: .3 }, t + .3); sfx('pop', t + .3, .45); });
    pop(pHalf, pS(si, 1), .45, 'chime'); tl.to(pSrc, { opacity: 1, duration: .3 }, pS(si, 1) + .5);
    const t1 = pS(si, 2) - .25; slide(pSet, cSet, t1);
    tl.set([cL, cR, cNote], { opacity: 0 }, 0); pop(cL, t1 + .5, .45, 'coin'); slam(cR, wAt(si, 'അറുപത്', pS(si, 3)) - .1); tl.to(cNote, { opacity: 1, duration: .3 }, pS(si, 3) + .4);
    const sr = front(); const sp = pill(sr, 540, 1420, 'ഒരു രൂപയുടെ കണക്ക് · EP 21', { size: 40, bg: C.navy, fg: '#FFFFFF' }); tl.set(sr, { opacity: 1 }, pE(si, 3) + .1); pop(sp, pE(si, 3) + .2);
    camTo(t0, { s: 1.04 }, DUR - t0); }
};

// ---------------------------------------------------------------- per-frame drawing (called from render)
function drawTicket(t) {
  GROW.forEach(w => { const u = Math.max(.0001, w.u); w.b.g.setAttribute('transform', `translate(0 ${(w.b.base * (1 - u)).toFixed(2)}) scale(1 ${u.toFixed(4)})`); });
  PGROW.forEach(w => { const u = Math.max(.0001, w.u); w.b.g.setAttribute('transform', `translate(0 ${(w.base * (1 - u)).toFixed(2)}) scale(1 ${u.toFixed(4)})`); });
}
function moneyAt(t) {}
function counters(t) {}
