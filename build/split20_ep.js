// ================================================================= ONE APP BIRYANI (split EP20: what you pay vs what the hotel gets)
// model (growth/split_20_delivery_script.md): you pay 258 = app price 200 + GST 5% 10 + platform fee ≈18 + delivery fee ≈30 (example);
// hotel side of the 200: commission ≈25% = 50, GST 18% on it = 9, payment charge ≈2% = 4 -> hotel gets 137. At the counter ≈180 + 5% = 189.
const BANDS = [   // bottom -> top
  { k: 'comm', v: 50, col: '#E5383B' },
  { k: 'gst', v: 9, col: '#F28C28' },
  { k: 'pay', v: 4, col: '#4F8DF5' },
  { k: 'keep', v: 137, col: '#C8F53A' }];
const BI = {}; BANDS.forEach((b, i) => BI[b.k] = i);
const hx = h => [1, 3, 5].map(i => parseInt(h.slice(i, i + 2), 16));
const mix = (a, b, t) => { const A = hx(a), B = hx(b); return '#' + A.map((v, i) => Math.round(v + (B[i] - v) * t).toString(16).padStart(2, '0')).join(''); };
const GREY = '#DCDFE4';
const TK = { x: 240, y: 1180, s: 1.0, E: 0, vis: 0, gap: 22 };
const BS = BANDS.map(b => ({ c: 0, dim: 0, glow: 0 }));
const TW = 340, TH = 480, KP = TH / 200;
const LABS = [
  { id: 'comm', name: 'ആപ്പ് കമ്മീഷൻ', price: '₹50' },
  { id: 'gst', name: 'കമ്മീഷന്റെ GST', price: '₹9' },
  { id: 'pay', name: 'പേയ്മെന്റ് ചാർജ്', price: '₹4' },
  { id: 'keep', name: 'ഹോട്ടലിന്', price: '₹137', hi: true }];
const LS = {}; LABS.forEach(l => LS[l.id] = { on: 0 });
const D = $('defs');
const grad = (tag, id, at, stops) => { el(tag, Object.assign({ id }, at), D).innerHTML = stops.map(([o, c, op]) => `<stop offset="${o}" stop-color="${c}"${op != null ? ` stop-opacity="${op}"` : ''}/>`).join(''); };
grad('radialGradient', 'coinG', { cx: .35, cy: .35, r: .8 }, [[0, '#FFF1B8'], [.5, '#E8B53A'], [1, '#A8771A']]);
grad('linearGradient', 'barShine', { x1: 0, y1: 0, x2: 1, y2: 0 }, [[0, '#FFFFFF', .28], [.5, '#FFFFFF', 0], [1, '#000000', .12]]);
grad('linearGradient', 'screenG', { x1: 0, y1: 0, x2: 0, y2: 1 }, [[0, '#FFFFFF'], [1, '#F3F5F8']]);
const PH = n => 'assets/split20/' + n + '.jpg';
const CR = JSON.parse(document.getElementById('credits').textContent);
const RED = '#E5383B', BLUE = '#3D7DD8';
// the dish thumbnail on the order line: the owner's photo when present, else a plain plate glyph (UI icon size only)
function dishThumb(parent, x, y, r) { const g = el('g', { transform: `translate(${x} ${y})` }, parent);
  const id = 'dt' + Math.random().toString(36).slice(2, 7); el('clipPath', { id }, D).innerHTML = `<rect x="${-r}" y="${-r}" width="${2 * r}" height="${2 * r}" rx="${r * .3}"/>`;
  if (CR.biryani) el('image', { href: PH('biryani'), x: -r, y: -r, width: 2 * r, height: 2 * r, preserveAspectRatio: 'xMidYMid slice', 'clip-path': `url(#${id})` }, g);
  else { el('rect', { x: -r, y: -r, width: 2 * r, height: 2 * r, rx: r * .3, fill: '#FFF1D6' }, g); el('circle', { r: r * .62, fill: '#FFFFFF', stroke: '#E0C089', 'stroke-width': 4 }, g);
    el('path', { d: `M ${-r * .4} ${r * .05} Q 0 ${-r * .45} ${r * .4} ${r * .05} Z`, fill: '#E9B865' }, g); }
  return g; }

const tSet = set('bill');
const hall = el('rect', { x: -400, y: -400, width: 1880, height: 2800, fill: '#0B0D18', opacity: 0 }, tSet);
const tShadow = el('ellipse', { rx: 230, ry: 22, fill: 'url(#softShadow)' }, tSet);
const tRoot = el('g', {}, tSet);
const BV = BANDS.map(b => { const g = el('g', {}, tRoot); return { g, glow: el('rect', { fill: 'url(#limeGlow)', opacity: 0 }, g), depth: el('rect', { rx: 8 }, g), face: el('rect', { rx: 8 }, g), perf: el('line', { stroke: '#FFFFFF', 'stroke-width': 4, 'stroke-dasharray': '10 10', opacity: 0 }, g) }; });
const tLab = el('g', {}, tSet);
const LBT = LABS.map(b => { const g = el('g', { opacity: 0 }, tLab); const line = el('polyline', { fill: 'none', stroke: C.navy, 'stroke-width': 4, 'stroke-linejoin': 'round' }, g); const dot = el('circle', { r: 8, fill: C.lime, stroke: C.navy, 'stroke-width': 3 }, g);
  const p = el('g', {}, g); const hi = b.hi; const sz = 42;
  const r = el('rect', { rx: sz * .85, fill: hi ? C.lime : C.navy, filter: 'url(#shadowS)' }, p);
  const n = text(p, 0, 2, b.name, sz, hi ? C.ink : '#FFFFFF', 'start'); const pr = text(p, 0, 2, b.price, sz, hi ? C.ink : C.lime, 'start', { 'font-weight': 900 });
  const nw = n.getBBox().width, pw = pr.getBBox().width, w = nw + pw + 26 + 60, h = sz * 1.7;
  r.setAttribute('x', 0); r.setAttribute('y', -h / 2); r.setAttribute('width', w); r.setAttribute('height', h); n.setAttribute('x', 30); pr.setAttribute('x', 30 + nw + 26);
  return { g, line, dot, p, w, draw: 0 }; });
let GEO = [];
function drawTicket(t) {
  const { x: X, y: Y, s, E } = TK; tRoot.setAttribute('transform', `translate(${X} ${Y}) scale(${s})`); tRoot.setAttribute('opacity', TK.vis.toFixed(3)); tShadow.setAttribute('opacity', TK.vis.toFixed(3));
  tShadow.setAttribute('cx', X); tShadow.setAttribute('cy', Y + 6); tShadow.setAttribute('rx', 220 * s);
  let cum = 0, gp = 0; const geo = [];
  BANDS.forEach((b, i) => { const h = b.v * KP; if (i > 0) gp += TK.gap * E;
    const y1 = -(cum + h) - gp, y0 = y1 + h; cum += h; const v = BV[i];
    const fill = mix(GREY, b.col, BS[i].c), op = (1 - .72 * BS[i].dim);
    v.face.setAttribute('x', -TW / 2); v.face.setAttribute('y', y1); v.face.setAttribute('width', TW); v.face.setAttribute('height', h); v.face.setAttribute('fill', fill);
    v.depth.setAttribute('x', -TW / 2 + 10 * E); v.depth.setAttribute('y', y1 + 12 * E); v.depth.setAttribute('width', TW); v.depth.setAttribute('height', h); v.depth.setAttribute('fill', mix(fill, '#000000', .25)); v.depth.setAttribute('opacity', E);
    v.perf.setAttribute('x1', -TW / 2 + 16); v.perf.setAttribute('x2', TW / 2 - 16); v.perf.setAttribute('y1', y1 + 2); v.perf.setAttribute('y2', y1 + 2); v.perf.setAttribute('opacity', (E * .8 * (h > 20 ? 1 : 0)).toFixed(2));
    v.glow.setAttribute('x', -TW / 2 - 60); v.glow.setAttribute('y', y1 - 60); v.glow.setAttribute('width', TW + 120); v.glow.setAttribute('height', h + 120); v.glow.setAttribute('opacity', BS[i].glow);
    v.g.setAttribute('opacity', op.toFixed(3)); geo.push({ y0, y1, ym: (y0 + y1) / 2 }); });
  GEO = geo;
  const LX = X + (TW / 2 + 40) * s + 20;
  const rows = LABS.map((l, i) => ({ i, ym: geo[i].ym, y: Y + geo[i].ym * s, on: LS[l.id].on, dim: BS[i].dim })).filter(r => r.on > .001);
  for (let k = 1; k < rows.length; k++) if (rows[k].y > rows[k - 1].y - 84) rows[k].y = rows[k - 1].y - 84;
  LBT.forEach(b => b.g.setAttribute('opacity', 0));
  rows.forEach(r => { const b = LBT[r.i]; const ax = X + (TW / 2 + 10 * E) * s, ay = Y + r.ym * s; const fit = Math.min(1, (930 - LX) / b.w);
    const u = Math.min(1, r.on * 1.6);
    const mx = ax + (LX - 26 - ax) * u, my = ay + (r.y - ay) * u, ex = LX - 26 + 26 * Math.max(0, (r.on * 1.6 - 1) / .6);
    b.g.setAttribute('opacity', (Math.min(1, r.on * 3) * (1 - .75 * r.dim)).toFixed(3)); b.dot.setAttribute('cx', ax); b.dot.setAttribute('cy', ay);
    b.line.setAttribute('points', `${ax.toFixed(1)},${ay.toFixed(1)} ${mx.toFixed(1)},${my.toFixed(1)}` + (u >= 1 ? ` ${Math.min(LX, ex).toFixed(1)},${r.y.toFixed(1)}` : ''));
    const ps = Math.max(0, Math.min(1, (r.on - .55) / .45)); b.p.setAttribute('opacity', ps.toFixed(3));
    b.p.setAttribute('transform', `translate(${LX.toFixed(1)} ${r.y.toFixed(1)}) scale(${(fit * (.6 + .4 * ps)).toFixed(3)})`); });
}
// ---- the money card: twenty ₹5 coins (two rows); each cost takes its coins
const NC = 20;
const money = el('g', { transform: 'translate(540 1380)' }, tSet);
el('rect', { x: -400, y: -58, width: 800, height: 116, rx: 30, fill: 'url(#navyCard)', filter: 'url(#shadow)' }, money);
const mVal = text(money, 370, 2, '₹200', 64, C.lime, 'end', { 'font-weight': 900 });
const mLab = text(money, 370, -84, 'ഹോട്ടലിന് ബാക്കി', 30, '#FFFFFF', 'end');
const coinLayer = el('g', {}, tSet);
const COINS = [];
for (let k = 0; k < NC; k++) { const sx = 186 + (k % 10) * 38, sy = 1380 + (k < 10 ? -20 : 20); const g = el('g', {}, coinLayer);
  el('circle', { cx: 0, cy: 3, r: 17, fill: '#7E5A12' }, g); el('circle', { r: 17, fill: 'url(#coinG)', stroke: '#8E6414', 'stroke-width': 2 }, g); text(g, 0, 0, '10', 14, '#6E4E10', 'middle', { 'font-weight': 900 });
  COINS.push({ g, sx, sy, band: -1, u: 0, glow: 0 }); }
const MONEY = { o: 0 };
function coinsAt() { COINS.forEach((c, k) => { let x = c.sx, y = c.sy, sc = 1, op = 1;
  if (c.band >= 0 && c.u > 0) { const tx = TK.x + (k % 5 - 2) * 34 * TK.s, ty = TK.y + GEO[c.band].ym * TK.s, u = c.u, cx = (x + tx) / 2, cy = Math.min(y, ty) - 260;
    x = (1 - u) * (1 - u) * c.sx + 2 * u * (1 - u) * cx + u * u * tx; y = (1 - u) * (1 - u) * c.sy + 2 * u * (1 - u) * cy + u * u * ty; sc = 1 - .35 * u; op = u > .85 ? (1 - u) / .15 : 1; }
  c.g.setAttribute('transform', `translate(${x.toFixed(1)} ${y.toFixed(1)}) scale(${(sc * (1 + .25 * c.glow)).toFixed(3)})`); c.g.setAttribute('opacity', (op * MONEY.o).toFixed(3)); }); }
const approx = pill(tSet, 540, 1488, 'EXAMPLE · APPROX.', { size: 24, bg: '#FFFFFF', fg: '#5A6070', pad: 22 });
const tTitle = titleBar(tSet, 540, 296, 'ആപ്പ് വില ₹200-ൽ നിന്ന്', 'ഹോട്ടലിന്റെ ഭാഗം', { bigSize: 92, gap: 114 });
const before = pill(tSet, 700, 620, 'ഇതിൽ നിന്നാണ് ചെലവെല്ലാം', { size: 30, bg: '#FFFFFF', fg: C.ink });

// ================================================================= THE PHONE BILL (what you pay)
const phSet = set('phone');
const PHN = { x: 540, y: 960, w: 560, h: 840 };
const phone = el('g', { transform: `translate(${PHN.x} ${PHN.y})` }, phSet);
const phIn = el('g', {}, phone);
el('rect', { x: -PHN.w / 2 - 20, y: -PHN.h / 2 - 20, width: PHN.w + 40, height: PHN.h + 40, rx: 66, fill: '#16181D', filter: 'url(#shadow)' }, phIn);
el('rect', { x: -PHN.w / 2, y: -PHN.h / 2, width: PHN.w, height: PHN.h, rx: 48, fill: 'url(#screenG)' }, phIn);
el('rect', { x: -70, y: -PHN.h / 2 + 14, width: 140, height: 28, rx: 14, fill: '#16181D' }, phIn);
const LX0 = -PHN.w / 2 + 40, LX1 = PHN.w / 2 - 40;
text(phIn, LX0, -PHN.h / 2 + 96, 'ORDER SUMMARY', 26, '#8A93A0', 'start', { 'letter-spacing': 2, 'font-family': 'Inter', 'font-weight': 800 });
el('line', { x1: LX0, x2: LX1, y1: -PHN.h / 2 + 130, y2: -PHN.h / 2 + 130, stroke: '#E3E6EA', 'stroke-width': 3 }, phIn);
const item = el('g', { transform: `translate(0 ${-PHN.h / 2 + 220})` }, phIn);
dishThumb(item, LX0 + 50, 0, 50);
text(item, LX0 + 122, -18, 'ചിക്കൻ ബിരിയാണി', 34, C.ink, 'start', { 'font-family': 'Anek' }); text(item, LX0 + 122, 30, 'APP PRICE', 20, '#8A93A0', 'start', { 'letter-spacing': 1.5, 'font-family': 'Inter', 'font-weight': 800 });
text(item, LX1, 30, '₹200', 40, C.ink, 'end', { 'font-weight': 900 });
const BL = [['GST 5%', '₹10'], ['പ്ലാറ്റ്ഫോം ഫീ', '₹18'], ['ഡെലിവറി ഫീ', '≈ ₹30']].map(([n, v], i) => { const g = el('g', { transform: `translate(0 ${-PHN.h / 2 + 345 + i * 82})` }, phIn);
  text(g, LX0, 0, n, 36, '#3A4150', 'start'); text(g, LX1, 0, v, 38, C.ink, 'end', { 'font-weight': 800 }); return g; });
el('line', { x1: LX0, x2: LX1, y1: PHN.h / 2 - 180, y2: PHN.h / 2 - 180, stroke: '#D3D8DE', 'stroke-width': 3, 'stroke-dasharray': '12 9' }, phIn);
const tot = el('g', { transform: `translate(0 ${PHN.h / 2 - 100})` }, phIn);
el('rect', { x: LX0 - 10, y: -56, width: LX1 - LX0 + 20, height: 112, rx: 26, fill: C.navy }, tot);
text(tot, LX0 + 24, 2, 'ആകെ', 40, '#FFFFFF', 'start', { 'font-family': 'Anek' });
const totV = text(tot, LX1 - 18, 2, '₹258', 56, C.lime, 'end', { 'font-weight': 900 });
const hookHotel = pill(phSet, 540, 1440, 'ഹോട്ടലിന് ₹137 മാത്രം!', { size: 56, bg: RED, fg: '#FFFFFF' });
const ours = pill(phSet, 540, 1440, 'ഓൺലൈൻ കണക്കുകൾ · ഞങ്ങളുടെ കണക്ക്', { size: 30, bg: C.navy, fg: '#FFFFFF', pad: 24 });
const approxP = pill(phSet, 540, 1488, 'EXAMPLE · APPROX.', { size: 24, bg: '#FFFFFF', fg: '#5A6070', pad: 22 });

// ================================================================= TWIST: the same biryani at the counter vs on the app
const vSet = set('vs'); tl.set(vSet, { opacity: 0 }, 0);
titleBar(vSet, 540, 296, 'അതേ ബിരിയാണി', 'ഹോട്ടൽ vs ആപ്പ്', { bigSize: 96, gap: 116 });
const VK = 2.4, VB = 1210;
const GROW = [];
const growY = (g, t, d = .8) => { const w = { g, u: 0 }; GROW.push(w); tl.fromTo(w, { u: 0 }, { u: 1, duration: d, ease: 'power3.out', immediateRender: false }, t); };
const colAt = (x, v, col) => { const o = el('g', {}, vSet); const g = el('g', {}, o);
  el('rect', { x: x - 120 + 10, y: VB - v * VK + 10, width: 240, height: v * VK, rx: 18, fill: '#000', opacity: .14 }, g);
  el('rect', { x: x - 120, y: VB - v * VK, width: 240, height: v * VK, rx: 18, fill: col }, g); el('rect', { x: x - 120, y: VB - v * VK, width: 240, height: v * VK, rx: 18, fill: 'url(#barShine)' }, g); return { o, g }; };
const vHot = colAt(300, 189, BLUE), vApp = colAt(780, 258, '#F28C28');
vHot.g.setAttribute('transform', 'translate(0 ' + VB + ') scale(1 0.0001)'); vApp.g.setAttribute('transform', 'translate(0 ' + VB + ') scale(1 0.0001)');
const vHotV = pill(vSet, 300, VB - 189 * VK - 56, '₹189', { size: 52, bg: BLUE, fg: '#FFFFFF' });
const vAppV = pill(vSet, 780, VB - 258 * VK - 56, '₹258', { size: 52, bg: C.lime, fg: C.ink });
const vHotL = pill(vSet, 300, VB + 58, 'ഹോട്ടലിൽ പോയാൽ', { size: 36, bg: '#FFFFFF', fg: C.ink });
const vAppL = pill(vSet, 780, VB + 58, 'ആപ്പിൽ', { size: 36, bg: '#FFFFFF', fg: C.ink });
const vNote1 = text(vSet, 300, VB - 189 * VK / 2, '₹180 + GST', 34, '#FFFFFF', 'middle', { 'font-weight': 900 });
const vMark = pill(vSet, 780, VB - 258 * VK + 80, 'വില ≈ +10%', { size: 36, bg: RED, fg: '#FFFFFF' });
const vSrc = pill(vSet, 540, 1360, 'APPS ≈10% DEARER · JEFFERIES 2022 · JM FINANCIAL 2023', { size: 20, bg: '#FFFFFF', fg: '#5A6070', pad: 20 });
const vYou = pill(vSet, 540, 1440, 'കമ്മീഷൻ, നിങ്ങൾ തന്നെ', { size: 44, bg: C.navy, fg: C.lime });

// ================================================================= PAYOFF CARD
const dSet = set('payoff'); tl.set(dSet, { opacity: 0 }, 0);
el('rect', { x: 90, y: 280, width: 900, height: 1030, rx: 36, fill: 'url(#navyCard)', filter: 'url(#shadow)' }, dSet);
text(dSet, 540, 380, 'വീട്ടിലിരുന്ന് കഴിക്കാൻ', 56, '#FFFFFF', 'middle', { 'font-family': 'Anek' });
const dBig = el('g', {}, dSet); el('rect', { x: 230, y: 440, width: 620, height: 210, rx: 40, fill: C.lime }, dBig);
const dCount = text(dBig, 540, 548, '+₹0', 124, C.ink, 'middle', { 'font-weight': 900 });
text(dSet, 540, 712, 'ഏകദേശം അധികം', 44, '#8F98C8', 'middle');
el('line', { x1: 180, x2: 900, y1: 760, y2: 760, stroke: '#2C3566', 'stroke-width': 3 }, dSet);
const dRows = [['ആപ്പിലെ കൂടിയ വില (+GST)', '₹21'], ['പ്ലാറ്റ്ഫോം ഫീ', '₹18'], ['ഡെലിവറി ഫീ', '≈ ₹30']].map(([n, v], i) => { const g = el('g', {}, dSet);
  text(g, 180, 840 + i * 100, n, 40, '#FFFFFF', 'start'); text(g, 900, 840 + i * 100, v, 44, C.lime, 'end', { 'font-weight': 900 }); return g; });
const dNote = text(dSet, 540, 1250, '₹258 − ₹189 = ₹69 · FEES VARY BY CITY & DISTANCE', 24, '#8F98C8', 'middle', { 'letter-spacing': 1.2, 'font-family': 'Inter', 'font-weight': 800 });
const DC = { v: 0 };

// ================================================================= CALLBACK
const cSet = set('callback'); tl.set(cSet, { opacity: 0 }, 0);
titleBar(cSet, 540, 296, 'ആപ്പിൽ ഒരു ബിരിയാണി', '₹258', { bigSize: 130, gap: 128 });
const cArrow = el('g', {}, cSet);
const cYou = el('g', { transform: 'translate(540 720)' }, cArrow); el('rect', { x: -330, y: -110, width: 660, height: 220, rx: 40, fill: 'url(#navyCard)', filter: 'url(#shadow)' }, cYou);
text(cYou, 0, -40, 'നിങ്ങൾ കൊടുക്കുന്നത്', 40, '#FFFFFF', 'middle'); text(cYou, 0, 52, '₹258', 96, C.lime, 'middle', { 'font-weight': 900 });
const cDown = el('path', { d: 'M 540 860 L 540 960 M 505 925 L 540 962 L 575 925', fill: 'none', stroke: C.navy, 'stroke-width': 12, 'stroke-linecap': 'round', 'stroke-linejoin': 'round' }, cArrow);
const cHot = el('g', { transform: 'translate(540 1100)' }, cArrow); el('rect', { x: -330, y: -110, width: 660, height: 220, rx: 40, fill: C.lime, filter: 'url(#shadow)' }, cHot);
text(cHot, 0, -40, 'ഹോട്ടലിന് കിട്ടുന്നത്', 40, C.ink, 'middle'); text(cHot, 0, 52, '₹137', 96, C.ink, 'middle', { 'font-weight': 900 });

// ================================================================= SCENES
const front = $('front');
const ov = (visible = false) => { const g = el('g', {}, front); if (!visible) tl.set(g, { opacity: 0 }, 0); return g; };
const CAMS = { s: 1, ox: 540, oy: 900 };
const CAMTW = [];
const clipCam = t => CAMTW.forEach(w => { const st = w.startTime(); if (st < t && st + w.duration() > t - .02) w.duration(Math.max(.03, t - .02 - st)); });
const camTo = (t, v, d, ease = 'sine.inOut') => { clipCam(t); tl.to(CAMS, Object.assign({ duration: d, ease }, v), t); CAMTW.push(tl.recent()); };
const WX = { v: 0 };
function slide(from, to, t) { sfx('whoosh', t, .8); tl.set(to, { opacity: 1 }, t); tl.fromTo(to, { x: 1080 }, { x: 0, duration: .62, ease: 'power3.inOut', immediateRender: false }, t);
  tl.to(from, { x: -1080, duration: .62, ease: 'power3.inOut' }, t); tl.set(from, { opacity: 0, x: 0 }, t + .64); tl.to(WX, { v: WX.v - 1080, duration: .62, ease: 'power3.inOut' }, t); WX.v -= 1080; }
const lab = (k, t) => { tl.to(LS[k], { on: 1, duration: .7, ease: 'power2.out' }, t); sfx('pop', t + .4, .45); };
const reveal = (k, t) => tl.to(BS[BI[k]], { c: 1, duration: .4, ease: 'power2.out' }, t);
const wAt = (si, word, from = 0) => { const ws = sentences[si].words; for (const w of ws) if (w.t >= from && w.w.includes(word)) return w.t; console.warn('word not found', si, word); return Math.max(from, sStart(si)); };
let nextCoin = 0; const STEPS = []; let left = 200;
function pay(k, n, v, t) { const b = BI[k]; for (let j = 0; j < n; j++) { const c = COINS[NC - 1 - nextCoin++]; tl.set(c, { band: b }, 0); tl.to(c, { u: 1, duration: .6, ease: 'power2.in' }, t + j * .09); sfx('coin', t + j * .09 + .55, .3); }
  STEPS.push([t + .2, left, left - v]); left -= v; }
const ease2 = u => 1 - (1 - u) * (1 - u);
function moneyAt(t) { let v = 200; for (const [t0, a, b] of STEPS) { if (t >= t0 + .6) v = b; else if (t > t0) v = a + (b - a) * ease2((t - t0) / .6); } mVal.textContent = '₹' + Math.round(v); }
const TOT = { v: 258 };
function counters(t) {
  GROW.forEach(w => { const u = Math.max(.0001, w.u); w.g.setAttribute('transform', `translate(0 ${(VB * (1 - u)).toFixed(2)}) scale(1 ${u.toFixed(4)})`); });
  totV.textContent = '₹' + Math.round(TOT.v); dCount.textContent = '+₹' + Math.round(DC.v); coinsAt(); }
const scenes = {
  hook(si) {
    tl.set([money, approx, before, mLab, tTitle], { opacity: 0 }, 0); tl.set(tSet, { opacity: 0 }, 0);
    tl.set([ours, approxP], { opacity: 0 }, 0);
    const T = ov(true); titleBar(T, 540, 296, 'ആപ്പിൽ ഒരു ബിരിയാണി', 'നിങ്ങൾ ₹258', { bigSize: 112, gap: 124 });
    sfx('thud', .05, .7);
    tl.fromTo(phIn, { y: 30 }, { y: 0, duration: .7, ease: 'power3.out', immediateRender: false }, 0);
    const th = wAt(si, 'നൂറ്റി', pS(si, 2)); slam(hookHotel, th - .12); flash(th, .25);
    tl.to(hookHotel, { opacity: 0, duration: .25 }, pS(si, 4) - .2);
    pop(ours, pS(si, 4), .4, null); tl.to(approxP, { opacity: 1, duration: .3 }, pS(si, 4));
    tl.to(T, { opacity: 0, duration: .3 }, sEnd(si) - .1);
    camTo(0, { s: 1.03, oy: 920 }, sEnd(si)); },
  bill(si) { const t0 = sStart(si) - .1;
    tl.to(ours, { opacity: 0, duration: .25 }, t0);
    const T = ov(); titleBar(T, 540, 296, 'നിങ്ങളുടെ ബിൽ', 'എങ്ങനെ ₹258?', { bigSize: 100, gap: 118 }); tl.to(T, { opacity: 1, duration: .3 }, t0); tl.to(T, { opacity: 0, duration: .25 }, sEnd(si) + .1);
    tl.set(TOT, { v: 200 }, t0); tl.set(BL, { opacity: .12 }, t0);
    [[1, 'പത്ത്', 210], [2, 'പതിനെട്ട്', 228], [3, 'മുപ്പത്', 258]].forEach(([j, w, v], i) => { const t = wAt(si, w, pS(si, j)) - .2;
      tl.to(BL[i], { opacity: 1, duration: .3 }, t); tl.fromTo(BL[i], { x: 30 }, { x: 0, duration: .4, ease: 'back.out(2)', immediateRender: false }, t); sfx('pop', t, .4);
      tl.to(TOT, { v, duration: .5, ease: 'power2.out' }, t + .1); sfx('coin', t + .4, .3); });
    camTo(t0, { s: 1.07, oy: 1000 }, sEnd(si) - t0); },
  hotel(si) { const t0 = sStart(si) - .2; slide(phSet, tSet, t0); tl.to(approxP, { opacity: 0, duration: .2 }, t0);
    tl.to([tTitle, approx, money], { opacity: 1, duration: .3 }, t0 + .4);
    tl.to(TK, { vis: 1, duration: .3 }, t0 + .3); tl.fromTo(TK, { E: 0 }, { E: 1, duration: .9, ease: 'power3.out', immediateRender: false }, t0 + .4);
    tl.to(MONEY, { o: 1, duration: .3 }, t0 + .6); COINS.forEach((c, k) => sfx('tick', t0 + .7 + k * .025, .1));
    [['comm', 'അൻപത്', 1, 5, 50], ['gst', 'ഒൻപത്', 2, 1, 9], ['pay', 'നാല്', 3, 0, 4]].forEach(([k, w, j, n, v]) => { const t = wAt(si, w, pS(si, j));
      reveal(k, t - .3); lab(k, t - .2); pay(k, n, v, t); });
    const tk = pS(si, 4); ['comm', 'gst', 'pay'].forEach(k => tl.to(BS[BI[k]], { dim: .45, duration: .4 }, tk));
    reveal('keep', tk); lab('keep', tk + .1); tl.to(BS[BI.keep], { glow: .6, duration: .4 }, tk); sfx('shimmer', tk + .2, .5); tl.to(mLab, { opacity: 1, duration: .3 }, tk);
    tl.to(before, { opacity: 1, duration: .3 }, tk + .5);
    camTo(t0, { s: 1.03, oy: 940 }, sEnd(si) - t0); },
  twist(si) { const t0 = sStart(si) - .2;
    tl.to(hall, { opacity: .45, duration: .3 }, t0); sfx('heartbeat', t0 + .2, .45);
    const t1 = pS(si, 1) - .2; slide(tSet, vSet, t1); tl.to(MONEY, { o: 0, duration: .2 }, t1); tl.set(hall, { opacity: 0 }, t1 + .7);
    tl.set([vHotV, vHotL, vNote1, vAppV, vAppL, vMark, vSrc, vYou], { opacity: 0 }, 0);
    const th = t1 + .7; growY(vHot.g, th, 1.0); tl.to([vHotL, vNote1], { opacity: 1, duration: .3 }, th); pop(vHotV, wAt(si, 'നൂറ്റിയെൺപത്', t1) - .1, .45, 'pop');
    const ta = pS(si, 2); growY(vApp.g, ta, 1.0); tl.to(vAppL, { opacity: 1, duration: .3 }, ta); pop(vAppV, ta + .7, .45, 'chime');
    pop(vMark, wAt(si, 'പത്ത്', ta) - .1, .4, 'pop'); tl.to(vSrc, { opacity: 1, duration: .3 }, ta + 1.0);
    pop(vYou, pS(si, 3), .45, 'hit');
    camTo(t1, { s: 1.03, oy: 900 }, sEnd(si) - t1); },
  payoff(si) { const t0 = sStart(si) - .2; slide(vSet, dSet, t0);
    tl.set(dRows, { opacity: 0 }, 0); tl.set(dNote, { opacity: 0 }, 0);
    dRows.forEach((r, i) => { tl.to(r, { opacity: 1, duration: .3 }, t0 + .6 + i * .4); sfx('tick', t0 + .6 + i * .4, .35); });
    const te = wAt(si, 'എഴുപത്'); tl.to(DC, { v: 69, duration: 1.3, ease: 'power2.out' }, te - 1.1); sfx('chime', te + .2, .5);
    tl.to(dNote, { opacity: 1, duration: .3 }, te + .3);
    camTo(t0, { s: 1.02, oy: 840 }, sEnd(si) - t0); },
  callback(si) { const t0 = sStart(si) - .2; slide(dSet, cSet, t0);
    tl.set([cDown, cHot], { opacity: 0 }, 0);
    tl.to(cDown, { opacity: 1, duration: .3 }, pS(si, 1) - .3); pop(cHot, pS(si, 1), .45, 'chime');
    const sr = ov(); const sp = pill(sr, 540, 1420, 'ഒരു രൂപയുടെ കണക്ക് · EP 20', { size: 40, bg: C.navy, fg: '#FFFFFF' }); tl.set(sr, { opacity: 1 }, pE(si, 1) + .2); pop(sp, pE(si, 1) + .3);
    camTo(t0, { s: 1.04 }, DUR - t0); }
};
