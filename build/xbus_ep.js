// ================================================================= CHRISTMAS BUS (split EP25: the ₹4,000 Bengaluru-Kochi Christmas sleeper ticket)
// facts + sources: growth/split_25_xbus_script.md. Generic sleeper coach, no operator name.
const D = $('defs');
const grad = (tag, id, at, stops) => { el(tag, Object.assign({ id }, at), D).innerHTML = stops.map(([o, c, op]) => `<stop offset="${o}" stop-color="${c}"${op != null ? ` stop-opacity="${op}"` : ''}/>`).join(''); };
grad('linearGradient', 'barShine', { x1: 0, y1: 0, x2: 1, y2: 0 }, [[0, '#FFFFFF', .3], [.5, '#FFFFFF', 0], [1, '#000000', .14]]);
grad('linearGradient', 'busG', { x1: 0, y1: 0, x2: 0, y2: 1 }, [[0, '#FFFFFF'], [.55, '#EEF1F5'], [1, '#C9CFD8']]);
grad('linearGradient', 'winG', { x1: 0, y1: 0, x2: 0, y2: 1 }, [[0, '#2A3550'], [1, '#121A2E']]);
grad('linearGradient', 'starG', { x1: 0, y1: 0, x2: 0, y2: 1 }, [[0, '#FFE680'], [1, '#F2A900']]);
const CR = JSON.parse(document.getElementById('credits').textContent);
const PH = n => 'assets/split25/' + n + '.jpg';
const RED = '#D7262E', GREEN = '#2E9E5B', ORANGE = '#F28C28', BLUE = '#4F8DF5', INK = '#14182B', GOLD = '#F2A900', GREY = '#8A93A3';

// ---------------------------------------------------------------- props
function bus(parent, x, y, s = 1) { const W = el('g', {}, parent); const g = el('g', { transform: `translate(${x} ${y}) scale(${s})` }, W);
  el('ellipse', { cx: 0, cy: 150, rx: 430, ry: 26, fill: 'url(#softShadow)' }, g);
  el('path', { d: 'M -420 120 L -420 -110 Q -420 -150 -380 -150 L 360 -150 Q 410 -150 420 -100 L 430 120 Z', fill: 'url(#busG)', stroke: '#9AA4B2', 'stroke-width': 3 }, g);
  el('rect', { x: -420, y: 30, width: 850, height: 26, fill: C.navy }, g); el('rect', { x: -420, y: 60, width: 850, height: 10, fill: GOLD }, g);
  for (let k = 0; k < 6; k++) el('rect', { x: -395 + k * 118, y: -125, width: 104, height: 60, rx: 8, fill: 'url(#winG)' }, g);
  for (let k = 0; k < 6; k++) el('rect', { x: -395 + k * 118, y: -50, width: 104, height: 62, rx: 8, fill: 'url(#winG)' }, g);
  el('path', { d: 'M 330 -125 L 395 -125 Q 412 -110 414 -60 L 414 10 L 330 10 Z', fill: 'url(#winG)' }, g);
  [-280, 250].forEach(wx => { el('circle', { cx: wx, cy: 120, r: 52, fill: '#22262E' }, g); el('circle', { cx: wx, cy: 120, r: 22, fill: '#B9C0CA' }, g); });
  text(g, -40, 48, 'SLEEPER · A/C', 20, '#FFFFFF', 'middle', { 'letter-spacing': 4 });
  return W; }
function star(parent, x, y, s = 1) { const W = el('g', {}, parent); const g = el('g', { transform: `translate(${x} ${y}) scale(${s})` }, W);
  el('line', { x1: 0, y1: -400, x2: 0, y2: -90, stroke: '#8A7A5A', 'stroke-width': 3 }, g);
  const pts = []; for (let k = 0; k < 10; k++) { const r = k % 2 ? 40 : 95, a = -Math.PI / 2 + k * Math.PI / 5; pts.push((r * Math.cos(a)).toFixed(1) + ',' + (r * Math.sin(a)).toFixed(1)); }
  el('polygon', { points: pts.join(' '), fill: 'url(#starG)', stroke: '#C98A00', 'stroke-width': 3 }, g);
  el('circle', { cx: 0, cy: 0, r: 16, fill: '#FFF6C8' }, g); return W; }
function ticket(parent, x, y, price, s = 1) { const W = el('g', {}, parent); const g = el('g', { transform: `translate(${x} ${y}) scale(${s})` }, W);
  el('rect', { x: -280, y: -110, width: 560, height: 220, rx: 24, fill: '#FFFFFF', filter: 'url(#shadow)' }, g);
  el('rect', { x: -280, y: -110, width: 150, height: 220, rx: 24, fill: RED }, g); el('rect', { x: -160, y: -110, width: 30, height: 220, fill: RED }, g);
  for (let k = 0; k < 7; k++) el('circle', { cx: -130, cy: -90 + k * 30, r: 6, fill: '#F4EEDF' }, g);
  text(g, -205, -30, 'BLR', 34, '#FFFFFF', 'middle', { 'font-weight': 900 }); text(g, -205, 10, '↓', 34, '#FFFFFF', 'middle'); text(g, -205, 52, 'COK', 34, '#FFFFFF', 'middle', { 'font-weight': 900 });
  text(g, 70, -50, 'SLEEPER · 24 DEC', 24, '#5A6070', 'middle', { 'letter-spacing': 2 });
  const p = text(g, 70, 30, price, 96, INK, 'middle', { 'font-weight': 900 }); W.p = p; return W; }

// ================================================================= SETS
const SETS2 = $('sets');
const hSet = el('g', {}, SETS2);
star(hSet, 900, 600, .6); star(hSet, 180, 640, .45);
const hTk = ticket(hSet, 540, 680, '₹4,000');
const hBus = bus(hSet, 560, 1020, .95);
const hCost = pill(hSet, 540, 1260, 'ബസിന് ചെലവ് ₹950', { size: 48, bg: C.lime, fg: INK });
const hOurs = pill(hSet, 540, 1370, 'ഓൺലൈൻ കണക്കുകൾ · ഞങ്ങളുടെ കൂട്ടൽ', { size: 30, bg: '#FFFFFF', fg: '#5A6070', pad: 24 });
const hEx = pill(hSet, 540, 1440, 'EXAMPLE · APPROX.', { size: 22, bg: '#FFFFFF', fg: '#5A6070', pad: 20 });

// split: one trip's costs, then ÷ 30 seats
const iSet = el('g', { opacity: 0 }, SETS2);
titleBar(iSet, 540, 296, 'ഒരു ട്രിപ്പ് · 560 km', 'ചെലവ്', { bigSize: 120, gap: 128 });
const ROWS = [['ഡീസൽ', '₹19,000', ORANGE, 'ഡീസൽ'], ['ടോൾ', '₹3,000', BLUE, 'ടോൾ'], ['ഡ്രൈവർ, ക്ലീനർ', '₹3,000', '#8A63D2', 'ഡ്രൈവർ'], ['പെർമിറ്റ്, നികുതി', '₹3,000', RED, 'പെർമിറ്റ']].map(([a, b, col, w], i) => {
  const g = el('g', {}, iSet); const y = 540 + i * 118;
  el('rect', { x: 110, y: y - 48, width: 860, height: 96, rx: 22, fill: '#FFFFFF', filter: 'url(#shadowS)' }, g);
  el('rect', { x: 110, y: y - 48, width: 20, height: 96, rx: 8, fill: col }, g);
  text(g, 160, y + 2, a, 44, INK, 'start', { 'font-family': 'Anek' }); text(g, 930, y + 2, b, 50, INK, 'end', { 'font-weight': 900 }); return { g, w }; });
const iSum = pill(iSet, 540, 1030, 'ആകെ ≈ ₹28,500 ÷ 30 സീറ്റ്', { size: 40, bg: C.navy, fg: '#FFFFFF' });
const SEATS = []; for (let k = 0; k < 30; k++) { const c = k % 10, r = Math.floor(k / 10); const s = el('rect', { x: 205 + c * 70, y: 1110 + r * 62, width: 56, height: 48, rx: 10, fill: '#C9CED6' }, iSet); SEATS.push(s); }
const iSeat = pill(iSet, 540, 1330, 'ഒരു സീറ്റിന് ≈ ₹950', { size: 52, bg: C.lime, fg: INK });
const iEx = pill(iSet, 540, 1430, 'EXAMPLE · APPROX. · OUR CALCULATION', { size: 22, bg: '#FFFFFF', fg: '#5A6070', pad: 20 });

// twist: normal day vs Christmas, same cost
const tSet = el('g', { opacity: 0 }, SETS2);
titleBar(tSet, 540, 296, 'ഒരു കൗതുകം · ഒരു സീറ്റ്', 'ചെലവ് ഒന്നുതന്നെ', { bigSize: 110, gap: 124, barFill: '#FFD23F' });
const TBASE = 1330, TK = .19, TW = 230;
const TCOL = [{ x: 300, lab: 'സാധാരണ ദിവസം', segs: [[950, GREY, '₹950'], [140, BLUE, ''], [310, GREEN, '₹310']], price: '₹1,400' },
  { x: 780, lab: 'ക്രിസ്മസ്', segs: [[950, GREY, '₹950'], [400, BLUE, '₹400'], [2650, GREEN, '₹2,650']], price: '₹4,000' }];
TCOL.forEach((c, i) => { c.g = el('g', {}, tSet); let y = TBASE; c.parts = [];
  c.segs.forEach(([v, col, lab], j) => { const h = v * TK; y -= h; const p = el('g', {}, c.g);
    el('rect', { x: c.x - TW / 2, y, width: TW, height: h - 4, rx: 10, fill: col }, p); el('rect', { x: c.x - TW / 2, y, width: TW, height: h - 4, rx: 10, fill: 'url(#barShine)' }, p);
    if (lab) text(p, c.x, y + h / 2, lab, j === 2 && i ? 64 : 34, '#FFFFFF', 'middle', { 'font-weight': 900 });
    c.parts.push({ p, base: y + h }); });
  c.top = y; text(c.g, c.x, y - 50, c.price, 60, INK, 'middle', { 'font-weight': 900 });
  text(c.g, c.x, TBASE + 44, c.lab, 36, INK, 'middle', { 'font-family': 'Anek' }); });
const tKey = el('g', {}, tSet); [[GREY, 'ബസ് ചെലവ്'], [BLUE, 'ആപ്പ് 10%'], [GREEN, 'ഉടമയ്ക്ക്']].forEach(([col, t], k) => { el('rect', { x: 140 + k * 280, y: 1420, width: 34, height: 34, rx: 8, fill: col }, tKey); text(tKey, 186 + k * 280, 1438, t, 30, INK, 'start', { 'font-family': 'Anek' }); });

// payoff: one Christmas trip = 9 normal trips
const pSet = el('g', { opacity: 0 }, SETS2);
titleBar(pSet, 540, 296, 'ഒരു ക്രിസ്മസ് രാത്രി', '≈ ₹80,000', { bigSize: 140, gap: 132 });
const MINI = []; for (let k = 0; k < 9; k++) { const c = k % 3, r = Math.floor(k / 3); const b = bus(pSet, 240 + c * 300, 620 + r * 170, .3); MINI.push(b); }
const pEq = pill(pSet, 540, 1150, '≈ 9 സാധാരണ ട്രിപ്പ് = 1 ക്രിസ്മസ് ട്രിപ്പ്', { size: 40, bg: C.navy, fg: '#FFFFFF' });
const pOps = pill(pSet, 540, 1260, 'ബസ് ലോൺ · അറ്റകുറ്റപ്പണി · ഇതിൽ നിന്ന്', { size: 30, bg: '#FFFFFF', fg: INK, pad: 24 });
const pNum = { v: 0 };

// callback
const cSet = el('g', { opacity: 0 }, SETS2);
titleBar(cSet, 540, 296, '₹4,000 ടിക്കറ്റ്', 'ബസിന് ചെലവ് ₹950', { bigSize: 110, gap: 124 });
const cTk = ticket(cSet, 540, 680, '₹4,000');
const cBus = bus(cSet, 560, 1010, .9);
const cL = pill(cSet, 300, 1250, 'ടിക്കറ്റ് ₹4,000', { size: 46, bg: C.navy, fg: '#FFFFFF' });
const cR = pill(cSet, 790, 1250, 'ചെലവ് ₹950', { size: 46, bg: C.lime, fg: INK });
const cNote = pill(cSet, 540, 1360, 'EXAMPLE · APPROX. · OUR CALCULATION', { size: 22, bg: '#FFFFFF', fg: '#5A6070', pad: 20 });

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
const GROW = []; const growY = (part, t, d = .6) => { const w = { part, u: 0 }; GROW.push(w); tl.fromTo(w, { u: 0 }, { u: 1, duration: d, ease: 'power3.out', immediateRender: false }, t); };

const scenes = {
  hook(si) {
    const T = el('g', {}, $('front')); titleBar(T, 540, 296, 'ക്രിസ്മസ് ബസ് ടിക്കറ്റ്', '₹4,000', { bigSize: 160, gap: 140 });
    sfx('thud', .05, .7);
    tl.fromTo(hBus, { x: 120 }, { x: 0, duration: 1.0, ease: 'power3.out', immediateRender: false }, 0);
    tl.set([hCost, hOurs, hEx], { opacity: 0 }, 0);
    const tn = wAt(si, 'തൊള്ളായി', pS(si, 1)) - .1; const T2 = front(); titleBar(T2, 540, 296, 'ബസിന് ചെലവ്', 'വെറും ₹950', { bigSize: 150, gap: 136 });
    tl.to(T, { opacity: 0, duration: .25 }, tn - .05); tl.to(T2, { opacity: 1, duration: .25 }, tn); slam(hCost, tn + .1); flash(tn + .05, .25);
    pop(hOurs, pS(si, 2), .4, null); pop(hEx, pS(si, 2) + .3, .4, null);
    tl.to(T2, { opacity: 0, duration: .25 }, sEnd(si) - .2);
    camTo(0, { s: 1.05, oy: 880 }, sEnd(si)); },
  split(si) { const t0 = sStart(si) - .2; slide(hSet, iSet, t0);
    tl.set([...ROWS.map(r => r.g), iSum, iSeat, iEx, ...SEATS], { opacity: 0 }, 0);
    ROWS.forEach((r, i) => { const t = wAt(si, r.w, i ? pS(si, i) : t0) - .2; tl.fromTo(r.g, { opacity: 0, x: 60 }, { opacity: 1, x: 0, duration: .4, ease: 'power3.out', immediateRender: false }, t); sfx('pop', t + .1, .45); });
    const ts = pS(si, 4); pop(iSum, ts, .4, null); SEATS.forEach((s, k) => tl.to(s, { opacity: 1, duration: .1 }, ts + .3 + k * .03)); SEATS.forEach((s, k) => tl.to(s, { attr: { fill: C.lime }, duration: .1 }, ts + 1.4 + k * .02));
    slam(iSeat, wAt(si, 'തൊള്ളായി', ts) - .1); tl.to(iEx, { opacity: 1, duration: .3 }, ts + 1);
    camTo(t0, { s: 1.03, oy: 900 }, sEnd(si) - t0); },
  twist(si) { const t0 = sStart(si) - .2; slide(iSet, tSet, t0); sfx('heartbeat', t0 + .3, .45);
    TCOL.forEach(c => c.parts.forEach(p => p.p.setAttribute('transform', `translate(0 ${p.base}) scale(1 0.0001)`)));
    tl.set([TCOL[0].g, TCOL[1].g, tKey], { opacity: 0 }, 0);
    const ta = pS(si, 1) - .1; tl.to([TCOL[0].g, tKey], { opacity: 1, duration: .3 }, ta); TCOL[0].parts.forEach((p, j) => growY(p, ta + j * .35));
    const tb = pS(si, 2); tl.to(TCOL[1].g, { opacity: 1, duration: .3 }, tb); growY(TCOL[1].parts[0], tb);
    growY(TCOL[1].parts[1], pS(si, 3)); const t26 = wAt(si, 'രണ്ടായി', pS(si, 4)) - .3; growY(TCOL[1].parts[2], t26, .9); sfx('coin', t26 + .5, .6); flash(t26 + .6, .2);
    camTo(t0, { s: 1.03, oy: 900 }, sEnd(si) - t0); },
  payoff(si) { const t0 = sStart(si) - .2; slide(tSet, pSet, t0);
    tl.set([...MINI, pEq, pOps], { opacity: 0 }, 0);
    MINI.forEach((b, k) => tl.fromTo(b, { opacity: 0, y: 30 }, { opacity: 1, y: 0, duration: .25, immediateRender: false }, t0 + .6 + k * .12));
    const te = pS(si, 1); pop(pEq, te, .45, 'chime'); MINI.forEach((b, k) => { if (k !== 4) tl.to(b, { opacity: .25, duration: .4 }, te + .6); });
    pop(pOps, pS(si, 2), .4, null);
    const t1 = pS(si, 3) - .25; slide(pSet, cSet, t1);
    tl.set([cL, cR, cNote], { opacity: 0 }, 0); pop(cL, t1 + .5, .45, 'coin'); slam(cR, wAt(si, 'തൊള്ളായി', pS(si, 4)) - .1); tl.to(cNote, { opacity: 1, duration: .3 }, pS(si, 4) + .4);
    const sr = front(); const sp = pill(sr, 540, 1450, 'ഒരു രൂപയുടെ കണക്ക് · EP 25', { size: 40, bg: C.navy, fg: '#FFFFFF' }); tl.set(sr, { opacity: 1 }, pE(si, 4) + .1); pop(sp, pE(si, 4) + .2);
    camTo(t0, { s: 1.04 }, DUR - t0); }
};

// ---------------------------------------------------------------- per-frame drawing (called from render)
function drawTicket(t) {
  GROW.forEach(w => { const u = Math.max(.0001, w.u); w.part.p.setAttribute('transform', `translate(0 ${(w.part.base * (1 - u)).toFixed(2)}) scale(1 ${u.toFixed(4)})`); });
}
function moneyAt(t) {}
function counters(t) {}
