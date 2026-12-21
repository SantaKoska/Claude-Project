// ================================================================= ONE CHICKEN SHAWARMA ROLL (bands = what makes up ₹100)
// model (growth/split_18_shawarma_script.md): chicken 30 (120 g boneless at ₹220/kg + masala), kuboos + salad 10, mayo 6, gas + paper 6, maker's wage 8 -> costs 60; shop keeps 40.
const BANDS = [   // bottom -> top
  { k: 'chicken', v: 30, col: '#D9822B' },
  { k: 'kuboos', v: 10, col: '#F2C14E' },
  { k: 'mayo', v: 6, col: '#F4EFE0' },
  { k: 'gas', v: 6, col: '#4F8DF5' },
  { k: 'maker', v: 8, col: '#9B6BD6' },
  { k: 'keep', v: 40, col: '#C8F53A' }];
const BI = {}; BANDS.forEach((b, i) => BI[b.k] = i);
const hx = h => [1, 3, 5].map(i => parseInt(h.slice(i, i + 2), 16));
const mix = (a, b, t) => { const A = hx(a), B = hx(b); return '#' + A.map((v, i) => Math.round(v + (B[i] - v) * t).toString(16).padStart(2, '0')).join(''); };
const GREY = '#DCDFE4';
const TK = { x: 240, y: 1150, s: 1.05, E: 0, vis: 0, gap: 22 };
const BS = BANDS.map(b => ({ c: 0, dim: 0, glow: 0 }));
const TW = 340, TH = 440, KP = TH / 100;
const LABS = [
  { id: 'chicken', name: 'ചിക്കൻ', price: '₹30' },
  { id: 'kuboos', name: 'കുബ്ബൂസ്, സാലഡ്', price: '₹10' },
  { id: 'mayo', name: 'മയോണൈസ്', price: '₹6' },
  { id: 'gas', name: 'ഗ്യാസ്, പേപ്പർ', price: '₹6' },
  { id: 'maker', name: 'കൂലി', price: '₹8' },
  { id: 'keep', name: 'കടയ്ക്ക്', price: '₹40', hi: true }];
const LS = {}; LABS.forEach(l => LS[l.id] = { on: 0 });
const D = $('defs');
const grad = (tag, id, at, stops) => { el(tag, Object.assign({ id }, at), D).innerHTML = stops.map(([o, c, op]) => `<stop offset="${o}" stop-color="${c}"${op != null ? ` stop-opacity="${op}"` : ''}/>`).join(''); };
grad('radialGradient', 'coinG', { cx: .35, cy: .35, r: .8 }, [[0, '#FFF1B8'], [.5, '#E8B53A'], [1, '#A8771A']]);
grad('linearGradient', 'lcd', { x1: 0, y1: 0, x2: 0, y2: 1 }, [[0, '#C9E7C2'], [1, '#A8D39E']]);
grad('linearGradient', 'coneG', { x1: 0, y1: 0, x2: 1, y2: 0 }, [[0, '#4E220A'], [.18, '#9A4A18'], [.42, '#E0954A'], [.55, '#D07E36'], [.8, '#8A3F14'], [1, '#3E1A07']]);
grad('linearGradient', 'kubG', { x1: 0, y1: 0, x2: 0, y2: 1 }, [[0, '#F6E2B3'], [.6, '#E6C17E'], [1, '#C79A55']]);
grad('linearGradient', 'paperG', { x1: 0, y1: 0, x2: 0, y2: 1 }, [[0, '#FFFFFF'], [.55, '#EEF0F3'], [1, '#C9CED6']]);
grad('linearGradient', 'foilG', { x1: 0, y1: 0, x2: 1, y2: 1 }, [[0, '#F4F6F8'], [.35, '#B9C0C8'], [.6, '#F7F8FA'], [1, '#9AA3AD']]);
grad('radialGradient', 'shopBg', { cx: .5, cy: .35, r: .9 }, [[0, '#5A3622'], [.55, '#2E1B11'], [1, '#170D08']]);
grad('radialGradient', 'heatGlow', { cx: .5, cy: .5, r: .5 }, [[0, '#FF9A3C', .75], [.5, '#FF6A1A', .25], [1, '#FF6A1A', 0]]);
grad('radialGradient', 'bokeh', { cx: .5, cy: .5, r: .5 }, [[0, '#FFD9A0', .55], [1, '#FFD9A0', 0]]);
grad('radialGradient', 'mayoG', { cx: .4, cy: .3, r: .8 }, [[0, '#FFFFFF'], [.6, '#F7F1DE'], [1, '#DCD2B4']]);
grad('linearGradient', 'meatStrip', { x1: 0, y1: 0, x2: 0, y2: 1 }, [[0, '#E29A52'], [.5, '#B8662A'], [1, '#6E3410']]);
grad('radialGradient', 'flameG', { cx: .5, cy: .8, r: .8 }, [[0, '#FFFFFF'], [.25, '#9FD3FF'], [.6, '#3A7BFF'], [1, '#3A7BFF', 0]]);

// ---------------------------------------------------------------- our own vector art (no photo reachable; a real photo in assets/split18 replaces it)
function meatStrips(g, n, w, h, seed = 1) {   // a heap of thin shaved chicken strips
  for (let k = 0; k < n; k++) { const r = Math.sqrt((k + .5) / n), a = k * 2.39996 + seed; const x = Math.cos(a) * w * r, y = -h * (1 - r) + Math.sin(a) * h * .25 * r;
    el('rect', { x: (x - 22).toFixed(1), y: (y - 6).toFixed(1), width: 44, height: 12, rx: 6, fill: 'url(#meatStrip)', stroke: '#5E2A0C', 'stroke-width': 1.2, transform: `rotate(${(k * 53 + seed * 7) % 180 - 90} ${x.toFixed(1)} ${y.toFixed(1)})` }, g); }
}
function lettuce(g, x, y, s = 1, rot = 0) { el('path', { d: 'M -40 0 C -30 -22 -12 -10 -6 -26 C 4 -12 18 -28 26 -12 C 34 -20 44 -4 40 6 C 20 14 -20 14 -40 0 Z', fill: '#6DBE45', stroke: '#3E8A2A', 'stroke-width': 2, transform: `translate(${x} ${y}) rotate(${rot}) scale(${s})` }, g); }
function tomato(g, x, y, r = 18) { el('circle', { cx: x, cy: y, r, fill: '#E5383B', stroke: '#A81E22', 'stroke-width': 2 }, g); el('circle', { cx: x, cy: y, r: r * .55, fill: '#F27B6E', opacity: .8 }, g); }
function onion(g, x, y, r = 16) { el('ellipse', { cx: x, cy: y, rx: r, ry: r * .7, fill: 'none', stroke: '#E9D8F2', 'stroke-width': 4 }, g); el('ellipse', { cx: x, cy: y, rx: r * .6, ry: r * .42, fill: 'none', stroke: '#D6B8E8', 'stroke-width': 3 }, g); }
function spit(parent, o = {}) {   // the vertical shawarma spit: a cone of stacked chicken in front of a glowing heater
  const g = el('g', {}, parent);
  if (o.heater !== false) { el('ellipse', { cx: -150, cy: 0, rx: 230, ry: 300, fill: 'url(#heatGlow)' }, g);
    el('rect', { x: -280, y: -230, width: 80, height: 430, rx: 10, fill: '#2A2D33', stroke: '#14161A', 'stroke-width': 3 }, g);
    for (let k = 0; k < 9; k++) el('rect', { x: -268, y: -212 + k * 46, width: 56, height: 30, rx: 5, fill: '#FF7A2A', opacity: .55 + .4 * ((k * 37) % 7) / 7 }, g); }
  el('rect', { x: -6, y: -270, width: 12, height: 520, rx: 4, fill: 'url(#steel)', stroke: '#6E7882', 'stroke-width': 2 }, g);
  el('ellipse', { cx: 0, cy: 230, rx: 120, ry: 20, fill: 'url(#steel)', stroke: '#6E7882', 'stroke-width': 3 }, g);
  const cone = 'M -120 -200 C -124 -100 -86 80 -44 196 L 44 196 C 86 80 124 -100 120 -200 Z';
  el('path', { d: cone, fill: 'url(#coneG)', stroke: '#3A1806', 'stroke-width': 3 }, g);
  for (let y = -182; y < 190; y += 20) { const hw = 120 - (y + 200) * .2 - Math.max(0, y - 60) * .12; el('path', { d: `M ${-hw} ${y} Q 0 ${y + 12} ${hw} ${y}`, fill: 'none', stroke: '#4A1F07', 'stroke-width': 2.5, opacity: .35 }, g); }
  for (let k = 0; k < 26; k++) { const y = -180 + (k * 67) % 360, hw = 110 - (y + 200) * .2; const x = ((k * 41) % 100 / 100 - .5) * hw * 1.6; el('ellipse', { cx: x.toFixed(1), cy: y, rx: 7 + k % 4, ry: 4, fill: '#3A1505', opacity: .55 }, g); }
  el('path', { d: 'M -54 -190 C -58 -100 -40 60 -18 186', fill: 'none', stroke: '#FFE2B8', 'stroke-width': 14, 'stroke-linecap': 'round', opacity: .22 }, g);
  el('ellipse', { cx: 0, cy: -200, rx: 120, ry: 20, fill: '#8A4418', stroke: '#3A1806', 'stroke-width': 3 }, g);
  tomato(g, 0, -214, 34); el('path', { d: 'M -8 -248 L 0 -236 L 8 -248', fill: '#3E8A2A' }, g);
  if (o.knife) { const kn = el('g', { transform: 'translate(150 30) rotate(-72)' }, g); el('path', { d: 'M -10 -150 L 10 -150 L 14 120 Q 0 150 -14 120 Z', fill: 'url(#foilG)', stroke: '#6E7882', 'stroke-width': 2 }, kn);
    el('rect', { x: -16, y: -260, width: 32, height: 112, rx: 10, fill: '#2B2118' }, kn);
    for (let k = 0; k < 7; k++) el('rect', { x: 70 + (k % 3) * 14, y: 90 + k * 26, width: 34, height: 9, rx: 4, fill: 'url(#meatStrip)', transform: `rotate(${k * 40} ${87 + (k % 3) * 14} ${94 + k * 26})` }, g); }
  return g;
}
function roll(parent, s = 1) {   // a kuboos shawarma roll in white paper, open end showing the filling
  const g = el('g', { transform: `scale(${s})` }, parent);
  el('ellipse', { cx: 0, cy: 92, rx: 230, ry: 22, fill: 'url(#softShadow)' }, g);
  const r = el('g', { transform: 'rotate(-14)' }, g);
  el('path', { d: 'M -200 -60 Q -232 0 -200 60 L 150 64 L 150 -64 Z', fill: 'url(#kubG)', stroke: '#9A6A2A', 'stroke-width': 3 }, r);
  for (let k = 0; k < 9; k++) el('ellipse', { cx: -150 + k * 34, cy: -40 + (k * 29) % 60, rx: 9, ry: 5, fill: '#9A5A1E', opacity: .5 }, r);
  el('path', { d: 'M -204 -62 Q -236 0 -204 62 L 20 66 L 6 46 L 24 26 L 8 6 L 26 -14 L 8 -34 L 24 -54 L 12 -66 Z', fill: 'url(#paperG)', stroke: '#AEB5BF', 'stroke-width': 2.5 }, r);
  for (let k = 0; k < 5; k++) el('path', { d: `M ${-170 + k * 40} -58 Q ${-160 + k * 40} 0 ${-172 + k * 40} 58`, fill: 'none', stroke: '#C5CBD3', 'stroke-width': 2, opacity: .7 }, r);
  el('ellipse', { cx: 150, cy: 0, rx: 40, ry: 64, fill: '#E9C98C', stroke: '#9A6A2A', 'stroke-width': 3 }, r);
  el('ellipse', { cx: 154, cy: 0, rx: 30, ry: 54, fill: '#5A2A10' }, r);
  const fill = el('g', { transform: 'translate(160 0)' }, r);
  [[-6, -34, 20], [8, -12, -30], [-4, 12, 40], [10, 34, -10], [16, -2, 70]].forEach(([x, y, a]) => el('rect', { x: x - 26, y: y - 7, width: 52, height: 14, rx: 7, fill: 'url(#meatStrip)', stroke: '#5E2A0C', 'stroke-width': 1.2, transform: `rotate(${a} ${x} ${y})` }, fill));
  lettuce(fill, 10, -52, .7, -70); lettuce(fill, 18, 46, .6, 80); tomato(fill, 22, 20, 12); onion(fill, 26, -26, 11);
  el('path', { d: 'M -14 -44 C 20 -30 -6 -10 26 4 C 0 18 24 30 4 48', fill: 'none', stroke: '#FFFDF2', 'stroke-width': 7, 'stroke-linecap': 'round', opacity: .95 }, fill);
  el('path', { d: 'M -180 -50 Q 0 -70 140 -58', fill: 'none', stroke: '#FFFFFF', 'stroke-width': 6, opacity: .6, 'stroke-linecap': 'round' }, r);
  return g;
}
function kuboosSalad(parent) {
  const g = el('g', {}, parent);
  el('ellipse', { cx: 0, cy: 70, rx: 240, ry: 30, fill: 'url(#softShadow)' }, g);
  el('ellipse', { cx: 0, cy: 30, rx: 220, ry: 70, fill: 'url(#kubG)', stroke: '#9A6A2A', 'stroke-width': 3 }, g);
  for (let k = 0; k < 18; k++) { const a = k * 2.39, r = .25 + (k * 37 % 70) / 100; el('ellipse', { cx: (Math.cos(a) * 190 * r).toFixed(1), cy: (30 + Math.sin(a) * 58 * r).toFixed(1), rx: 12, ry: 6, fill: '#A0601F', opacity: .45 }, g); }
  [[-90, 6, -20], [-40, -8, 15], [20, -4, -10], [80, 8, 25], [-10, 18, 5]].forEach(([x, y, a]) => lettuce(g, x, y, 1.1, a));
  tomato(g, -60, 10, 24); tomato(g, 50, 16, 22); onion(g, 0, -4, 22); onion(g, 100, 0, 18);
  [[-120, 20], [120, 26], [-20, 28]].forEach(([x, y]) => { el('circle', { cx: x, cy: y, r: 18, fill: '#7CC05A', stroke: '#3E7A2E', 'stroke-width': 3 }, g); el('circle', { cx: x, cy: y, r: 10, fill: '#DDF2C8' }, g); });
  return g;
}
function mayoBowl(parent) {
  const g = el('g', {}, parent);
  el('ellipse', { cx: 0, cy: 110, rx: 210, ry: 26, fill: 'url(#softShadow)' }, g);
  el('path', { d: 'M -180 0 Q -170 110 0 112 Q 170 110 180 0 Z', fill: 'url(#steel)', stroke: '#6E7882', 'stroke-width': 3 }, g);
  el('path', { d: 'M -150 -6 C -120 -70 -40 -90 0 -120 C 40 -90 120 -70 150 -6 Z', fill: 'url(#mayoG)', stroke: '#CFC4A2', 'stroke-width': 2 }, g);
  el('path', { d: 'M -90 -30 C -40 -60 30 -50 70 -36 M -40 -70 C -10 -88 20 -84 30 -96', fill: 'none', stroke: '#E4DAB8', 'stroke-width': 4, 'stroke-linecap': 'round' }, g);
  el('ellipse', { cx: 0, cy: 0, rx: 180, ry: 20, fill: 'none', stroke: '#E8ECF0', 'stroke-width': 6 }, g);
  el('path', { d: 'M 60 -60 L 230 -190', stroke: 'url(#foilG)', 'stroke-width': 16, 'stroke-linecap': 'round' }, g);
  el('ellipse', { cx: 50, cy: -50, rx: 40, ry: 22, fill: 'url(#foilG)', stroke: '#8A939D', 'stroke-width': 2, transform: 'rotate(-38 50 -50)' }, g);
  return g;
}
function burnerPaper(parent) {
  const g = el('g', {}, parent);
  const b = el('g', { transform: 'translate(-110 40)' }, g);
  el('ellipse', { cx: 0, cy: 60, rx: 130, ry: 22, fill: 'url(#softShadow)' }, b);
  el('ellipse', { cx: 0, cy: 30, rx: 110, ry: 30, fill: '#2A2D33', stroke: '#14161A', 'stroke-width': 3 }, b);
  el('ellipse', { cx: 0, cy: 22, rx: 70, ry: 18, fill: '#4A4F58' }, b);
  for (let k = 0; k < 14; k++) { const a = k / 14 * Math.PI * 2, x = Math.cos(a) * 64, y = 20 + Math.sin(a) * 16; el('path', { d: `M ${x - 9} ${y} Q ${x} ${y - 70 - (k % 3) * 14} ${x + 9} ${y} Z`, fill: 'url(#flameG)' }, b); }
  const p = el('g', { transform: 'translate(130 20) rotate(8)' }, g);
  el('rect', { x: -110, y: -120, width: 220, height: 220, rx: 6, fill: '#000', opacity: .12, transform: 'translate(10 12)' }, p);
  el('rect', { x: -110, y: -120, width: 220, height: 220, rx: 6, fill: 'url(#paperG)', stroke: '#AEB5BF', 'stroke-width': 3 }, p);
  el('path', { d: 'M -110 -120 L 110 100 M -110 100 L 110 -120', stroke: '#D5DAE0', 'stroke-width': 3 }, p);
  el('rect', { x: -60, y: -30, width: 120, height: 34, rx: 6, fill: '#E5383B', opacity: .85 }, p);
  return g;
}
const PH = n => 'assets/split18/' + n + '.jpg';
const CR = JSON.parse(document.getElementById('credits').textContent);   // only keys whose photo exists
// a white photo frame that holds our art; a real photo (if present) sits on top of the art
let PFID = 0;
function artFrame(parent, x, y, w, h, arts, rot = 0) {
  const o = el('g', {}, parent); const g = el('g', { transform: `translate(${x} ${y}) rotate(${rot})` }, o);
  el('rect', { x: -w / 2 - 14, y: -h / 2 - 14, width: w + 28, height: h + 28, rx: 10, fill: '#FFFFFF', filter: 'url(#shadow)' }, g);
  const id = 'pf' + (PFID++); el('clipPath', { id }, D).innerHTML = `<rect x="${-w / 2}" y="${-h / 2}" width="${w}" height="${h}" rx="4"/>`;
  const inner = el('g', { 'clip-path': `url(#${id})` }, g);
  const zoom = el('g', {}, inner);
  el('rect', { x: -w / 2, y: -h / 2, width: w, height: h, fill: 'url(#shopBg)' }, zoom);
  for (let k = 0; k < 9; k++) el('circle', { cx: -w / 2 + ((k * 137) % 100) / 100 * w, cy: -h / 2 + ((k * 61) % 40) / 100 * h, r: 18 + (k % 4) * 12, fill: 'url(#bokeh)' }, zoom);
  el('rect', { x: -w / 2, y: h * .22, width: w, height: h * .3, fill: '#3B2416' }, zoom);
  el('rect', { x: -w / 2, y: h * .22, width: w, height: 6, fill: '#7A5236', opacity: .8 }, zoom);
  const items = {};
  Object.entries(arts).forEach(([k, fn]) => { const a = el('g', {}, zoom); fn(a, w, h); items[k] = a;
    if (CR[k]) el('image', { href: PH(k), x: -w / 2, y: -h / 2, width: w, height: h, preserveAspectRatio: 'xMidYMid slice' }, a); });
  o.items = items; o.zoom = zoom; o.inner = inner; return o;
}
const ART = {
  hero: (a, w, h) => { const sp = el('g', { transform: `translate(${-w * .28} ${-h * .02}) scale(${h / 620})`, filter: 'url(#blur6)', opacity: .9 }, a); spit(sp);
    const r = el('g', { transform: `translate(${w * .1} ${h * .2}) scale(${h / 420})` }, a); roll(r); },
  chicken: (a, w, h) => { const sp = el('g', { transform: `translate(${w * .06} ${-h * .02}) scale(${h / 600})` }, a); spit(sp); },
  kuboos: (a, w, h) => { const k = el('g', { transform: `translate(0 ${h * .1}) scale(${h / 330})` }, a); kuboosSalad(k); },
  mayo: (a, w, h) => { const k = el('g', { transform: `translate(${-w * .04} ${h * .14}) scale(${h / 360})` }, a); mayoBowl(k); },
  gas: (a, w, h) => { const k = el('g', { transform: `translate(0 ${h * .08}) scale(${h / 340})` }, a); burnerPaper(k); },
  maker: (a, w, h) => { const sp = el('g', { transform: `translate(${-w * .08} ${-h * .02}) scale(${h / 600})` }, a); spit(sp, { knife: true }); }
};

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
const money = el('g', { transform: 'translate(540 1330)' }, tSet);
el('rect', { x: -400, y: -58, width: 800, height: 116, rx: 30, fill: 'url(#navyCard)', filter: 'url(#shadow)' }, money);
const mVal = text(money, 370, 2, '₹100', 64, C.lime, 'end', { 'font-weight': 900 });
const mLab = text(money, 370, -84, 'കടയ്ക്ക് ബാക്കി', 30, '#FFFFFF', 'end');
const coinLayer = el('g', {}, tSet);
const COINS = [];
for (let k = 0; k < NC; k++) { const sx = 186 + (k % 10) * 38, sy = 1330 + (k < 10 ? -20 : 20); const g = el('g', {}, coinLayer);
  el('circle', { cx: 0, cy: 3, r: 17, fill: '#7E5A12' }, g); el('circle', { r: 17, fill: 'url(#coinG)', stroke: '#8E6414', 'stroke-width': 2 }, g); text(g, 0, 0, '5', 17, '#6E4E10', 'middle', { 'font-weight': 900 });
  COINS.push({ g, sx, sy, band: -1, u: 0, glow: 0 }); }
const MONEY = { o: 0 };
function coinsAt() { COINS.forEach((c, k) => { let x = c.sx, y = c.sy, sc = 1, op = 1;
  if (c.band >= 0 && c.u > 0) { const tx = TK.x + (k % 5 - 2) * 34 * TK.s, ty = TK.y + GEO[c.band].ym * TK.s, u = c.u, cx = (x + tx) / 2, cy = Math.min(y, ty) - 260;
    x = (1 - u) * (1 - u) * c.sx + 2 * u * (1 - u) * cx + u * u * tx; y = (1 - u) * (1 - u) * c.sy + 2 * u * (1 - u) * cy + u * u * ty; sc = 1 - .35 * u; op = u > .85 ? (1 - u) / .15 : 1; }
  c.g.setAttribute('transform', `translate(${x.toFixed(1)} ${y.toFixed(1)}) scale(${(sc * (1 + .25 * c.glow)).toFixed(3)})`); c.g.setAttribute('opacity', (op * MONEY.o).toFixed(3)); }); }
const approx = pill(tSet, 80, 262, 'EXAMPLE · APPROX.', { size: 26, bg: '#FFFFFF', fg: '#5A6070', anchor: 'start', pad: 22 });
const ours = pill(tSet, 540, 345, 'ഓൺലൈൻ വിലകൾ · ഞങ്ങളുടെ കണക്ക്', { size: 28, bg: C.navy, fg: '#FFFFFF', pad: 22 });
const before = pill(tSet, 640, 1450, 'BEFORE RENT · POWER', { size: 28, bg: '#FFFFFF', fg: C.ink });

// ---- the kitchen strip (y 300-700): a kitchen scale on the left, the art frame on the right
const kit = el('g', {}, tSet);
const scW = el('g', {}, kit); const sc = el('g', { transform: 'translate(250 520)' }, scW);
el('ellipse', { cx: 0, cy: 96, rx: 170, ry: 18, fill: 'url(#softShadow)' }, sc);
el('path', { d: 'M -150 20 L 150 20 L 130 92 L -130 92 Z', fill: 'url(#steel)', stroke: '#6E7882', 'stroke-width': 3 }, sc);
el('rect', { x: -70, y: 36, width: 140, height: 44, rx: 8, fill: '#1C2230' }, sc);
el('rect', { x: -62, y: 42, width: 124, height: 32, rx: 5, fill: 'url(#lcd)' }, sc);
const scRead = text(sc, 50, 59, '0 g', 26, '#1C2A1C', 'end', { 'font-family': 'Inter', 'font-weight': 900 });
el('ellipse', { cx: 0, cy: 14, rx: 160, ry: 22, fill: '#C9D1D9', stroke: '#7E8892', 'stroke-width': 3 }, sc);
el('ellipse', { cx: 0, cy: 8, rx: 150, ry: 18, fill: '#F2F5F8' }, sc);
const onScale = el('g', { transform: 'translate(0 -4)' }, sc);
meatStrips(onScale, 34, 100, 46, 2);
const SCL = { g: 0 };
const kfW = el('g', {}, kit);
const KF = artFrame(kfW, 690, 470, 440, 290, ART, 0);
const KEYS = Object.keys(ART);
KEYS.forEach(k => { if (k !== 'chicken') KF.items[k].style.opacity = .001; });
const kshow = (n, t) => { KEYS.forEach(k => tl.to(KF.items[k], { opacity: k === n ? 1 : .001, duration: .35 }, t)); sfx('shutter', t, .3); };
const pKg = pill(kit, 690, 690, 'ബോൺലെസ് ചിക്കൻ ₹220 / KG', { size: 34, bg: C.navy, fg: C.lime });
const dCardW = el('g', {}, kit); const dCard = el('g', { transform: 'translate(690 690)' }, dCardW);
el('rect', { x: -260, y: -44, width: 520, height: 88, rx: 24, fill: C.lime, filter: 'url(#shadowS)' }, dCard); text(dCard, 0, 2, '120 g × ₹220 + മസാല ≈ ₹30', 36, C.ink, 'middle', { 'font-weight': 900 });

// ================================================================= TWIST SET: the ₹6 mayo, banned in 2023 when made with raw egg
const mSet = set('twist'); tl.set(mSet, { opacity: 0 }, 0);
titleBar(mSet, 540, 296, 'ഒരു കൗതുകം', 'മയോണൈസ് ₹6', { bigSize: 104, gap: 118 });
const MF = artFrame(mSet, 540, 720, 760, 380, { mayo: ART.mayo }, -1.5);
const ban = el('g', {}, mSet);
const egg = el('g', { transform: 'translate(230 1060)' }, ban);
el('ellipse', { cx: 0, cy: 60, rx: 80, ry: 12, fill: 'url(#softShadow)' }, egg);
el('path', { d: 'M 0 -78 C 46 -78 66 -10 66 18 C 66 52 38 70 0 70 C -38 70 -66 52 -66 18 C -66 -10 -46 -78 0 -78 Z', fill: '#F6EBDD', stroke: '#C9B79E', 'stroke-width': 3 }, egg);
el('ellipse', { cx: -22, cy: -30, rx: 12, ry: 20, fill: '#FFFFFF', opacity: .8 }, egg);
el('circle', { r: 104, fill: 'none', stroke: '#E5383B', 'stroke-width': 14 }, egg); el('path', { d: 'M -74 -74 L 74 74', stroke: '#E5383B', 'stroke-width': 14, 'stroke-linecap': 'round' }, egg);
const banTxt = el('g', { transform: 'translate(670 1060)' }, ban);
text(banTxt, 0, -50, 'പച്ചമുട്ട മയോണൈസ്', 46, C.ink, 'middle', { 'font-family': 'Anek' });
const stamp = el('g', { transform: 'translate(0 30) rotate(-6)' }, banTxt);
el('rect', { x: -170, y: -46, width: 340, height: 92, rx: 12, fill: 'none', stroke: '#E5383B', 'stroke-width': 7 }, stamp);
text(stamp, 0, 2, '2023 · നിരോധനം', 46, '#E5383B', 'middle', { 'font-weight': 900 });
const src = pill(mSet, 540, 1212, 'KERALA FOOD SAFETY · JAN 2023', { size: 22, bg: '#FFFFFF', fg: '#5A6070', pad: 20 });
const okV = pill(mSet, 540, 1300, '✓ വെജ് മയോണൈസ്', { size: 42, bg: '#2E9E5B', fg: '#FFFFFF' });
const okP = pill(mSet, 540, 1410, '✓ പാസ്ചറൈസ് ചെയ്ത മുട്ട', { size: 42, bg: '#2E9E5B', fg: '#FFFFFF' });

// ================================================================= PAYOFF CARD
const card = (name, h = 700) => { const g = set(name); tl.set(g, { opacity: 0 }, 0); el('rect', { x: 90, y: 280, width: 900, height: h, rx: 36, fill: 'url(#navyCard)', filter: 'url(#shadow)' }, g); return g; };
const dSet = card('payoff', 1040);
text(dSet, 540, 350, 'ഒരു ദിവസം ₹2,000 ബാക്കി കിട്ടാൻ', 48, '#FFFFFF', 'middle');
const dBig = el('g', {}, dSet); el('rect', { x: 230, y: 410, width: 620, height: 190, rx: 36, fill: C.lime }, dBig);
const dCount = text(dBig, 540, 505, '0', 120, C.ink, 'middle', { 'font-weight': 900 });
text(dSet, 540, 640, 'ഷവർമ', 44, '#8F98C8', 'middle');
const DOTS = []; for (let k = 0; k < 50; k++) { const r = Math.floor(k / 5), c = k % 5; const g = el('g', { transform: `translate(${222 + c * 160} ${735 + r * 51})`, opacity: 0 }, dSet); roll(g, .26); DOTS.push(g); }
const dNote = text(dSet, 540, 1280, 'BEFORE RENT · POWER', 24, '#8F98C8', 'middle', { 'letter-spacing': 1.5 });

// ================================================================= CALLBACK
const cSet = set('callback'); tl.set(cSet, { opacity: 0 }, 0);
titleBar(cSet, 540, 296, 'ഒരു ഷവർമ', '₹100', { bigSize: 130, gap: 128 });
artFrame(cSet, 540, 1040, 860, 520, { hero: ART.hero }, 2);
const cDal = pill(cSet, 300, 600, 'ചിക്കന് ₹30', { size: 46, bg: C.navy, fg: '#FFFFFF' });
const cKeep = pill(cSet, 760, 600, 'കടയ്ക്ക് ₹40', { size: 46, bg: C.lime, fg: C.ink });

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
let nextCoin = 0; const STEPS = []; let left = 100;
function pay(k, n, v, t) { const b = BI[k]; for (let j = 0; j < n; j++) { const c = COINS[NC - 1 - nextCoin++]; tl.set(c, { band: b }, 0); tl.to(c, { u: 1, duration: .6, ease: 'power2.in' }, t + j * .09); sfx('coin', t + j * .09 + .55, .3); }
  STEPS.push([t + .2, left, left - v]); left -= v; }
const ease2 = u => 1 - (1 - u) * (1 - u);
function moneyAt(t) { let v = 100; for (const [t0, a, b] of STEPS) { if (t >= t0 + .6) v = b; else if (t > t0) v = a + (b - a) * ease2((t - t0) / .6); } mVal.textContent = '₹' + Math.round(v); }
const DL = { v: 0 };
function counters(t) {
  const n = Math.round(DL.v); dCount.textContent = n; DOTS.forEach((d, k) => d.setAttribute('opacity', k < n ? 1 : .1));
  scRead.textContent = Math.round(SCL.g) + ' g';
  coinsAt();
}
const scenes = {
  hook(si) {
    tl.set([money, approx, ours, before, kit, mLab], { opacity: 0 }, 0);
    const T = ov(true); const Tg = titleBar(T, 540, 296, 'ഒരു ഷവർമ', '₹100', { bigSize: 130, gap: 128 });
    const big = [...Tg.childNodes].slice(1); tl.set(big, { opacity: 0 }, 0); tl.to(big, { opacity: 1, duration: .25 }, pS(si, 1) - .1); slam(big[1], pS(si, 1) - .1);
    const hero = el('g', {}, front); const HF = artFrame(hero, 540, 1000, 900, 560, { hero: ART.hero }, -2);
    tl.fromTo(HF.zoom, { scale: 1 }, { scale: 1.08, svgOrigin: '0 0', duration: pS(si, 4), ease: 'none', immediateRender: false }, 0);
    const q = ov(); const qp = pill(q, 540, 570, 'ചിക്കൻ ≈ ₹30 മാത്രം', { size: 50, bg: C.lime, fg: C.ink }); tl.set(q, { opacity: 1 }, pS(si, 2)); slam(qp, wAt(si, 'മുപ്പത്', pS(si, 2)));
    const q2 = ov(); const qp2 = pill(q2, 540, 680, 'ബാക്കി ₹70 എവിടെ?', { size: 46, bg: '#E5383B', fg: '#FFFFFF' }); tl.set(q2, { opacity: 1 }, pS(si, 3)); pop(qp2, pS(si, 3));
    const t3 = pS(si, 4) + .1;
    tl.to(T, { opacity: 0, y: -40, duration: .3 }, t3 - .3); tl.to([q, q2], { opacity: 0, duration: .25 }, t3 - .3);
    tl.to(hero, { opacity: 0, scale: .7, svgOrigin: '540 1000', duration: .45, ease: 'power2.in' }, t3 - .1);
    flash(t3 + .3, .35); sfx('hit', t3 + .3, .9); sfx('whoosh', t3 + .2, .5);
    tl.to(TK, { vis: 1, duration: .3 }, t3 + .2); tl.fromTo(TK, { E: 0 }, { E: 1, duration: .9, ease: 'power3.out', immediateRender: false }, t3 + .3);
    tl.to(money, { opacity: 1, duration: .3 }, t3 + .6); tl.to(MONEY, { o: 1, duration: .3 }, t3 + .7); tl.to(approx, { opacity: 1, duration: .3 }, t3 + .9);
    pop(ours, t3 + 1.0, .4, null); tl.to(ours, { opacity: 0, duration: .3 }, sEnd(si) - .1);
    COINS.forEach((c, k) => sfx('tick', t3 + .75 + k * .025, .1));
  },
  chicken(si) { const t0 = sStart(si);
    tl.set([pKg, dCardW], { opacity: 0 }, 0);
    tl.fromTo(kit, { opacity: 0, y: 40 }, { opacity: 1, y: 0, duration: .5, ease: 'power3.out', immediateRender: false }, t0 - .2); sfx('whoosh', t0, .4);
    tl.fromTo(KF.zoom, { scale: 1 }, { scale: 1.1, svgOrigin: '0 0', duration: sEnd(si) - t0, ease: 'none', immediateRender: false }, t0);
    tl.fromTo(onScale, { y: -140, opacity: 0 }, { y: 0, opacity: 1, duration: .55, ease: 'bounce.out', immediateRender: false }, t0 + .1); sfx('thud', t0 + .45, .5);
    const tg = wAt(si, 'നൂറ്റിയിരുപത്'); tl.to(SCL, { g: 120, duration: .8, ease: 'power2.out' }, tg - .2); sfx('ping', tg + .6, .4);
    pop(pKg, wAt(si, 'ഇരുനൂറ്റി', pS(si, 1)) - .1);
    const t3 = pS(si, 2); tl.to(pKg, { opacity: 0, duration: .2 }, t3 - .1); pop(dCardW, t3, .45, 'chime');
    reveal('chicken', t3); tl.to(BS[BI.chicken], { glow: .5, duration: .3 }, wAt(si, 'മുപ്പത്', t3) - .2); tl.to(BS[BI.chicken], { glow: 0, duration: .4 }, sEnd(si) - .2);
    lab('chicken', t3 + .2); pay('chicken', 6, 30, wAt(si, 'മുപ്പത്', t3));
    camTo(t0, { s: 1.02, oy: 760 }, sEnd(si) - t0); },
  rest(si) { const t0 = sStart(si);
    tl.to([dCardW, scW], { opacity: 0, duration: .3 }, t0);
    tl.to(kfW, { x: -150, duration: .6, ease: 'power3.inOut' }, t0);
    tl.fromTo(KF.zoom, { scale: 1 }, { scale: 1.1, svgOrigin: '0 0', duration: sEnd(si) - t0, ease: 'none', immediateRender: false }, t0);
    const steps = [['kuboos', 2, 10, 'പത്ത്'], ['mayo', 1, 6, 'ആറ്'], ['gas', 1, 6, 'ആറ്'], ['maker', 2, 8, 'എട്ട്']];
    steps.forEach(([k, n, v, word], j) => { const tp = pS(si, j); kshow(k, tp - .2); if (k === 'gas') sfx('fire', tp, .3, { dur: 1.0 });
      const tw = wAt(si, word, tp); reveal(k, tw - .3); lab(k, tw - .2); pay(k, n, v, tw); });
    camTo(t0, { s: 1.0, oy: 800 }, sEnd(si) - t0); },
  twist(si) { const t0 = sStart(si);
    tl.to(hall, { opacity: .5, duration: .35 }, t0 - .1); sfx('heartbeat', t0 + .2, .5);
    tl.to(kit, { opacity: 0, duration: .3 }, t0 + .1);
    const t1 = pS(si, 1) - .2; slide(tSet, mSet, t1); tl.to(MONEY, { o: 0, duration: .2 }, t1);
    tl.fromTo(MF.zoom, { scale: 1 }, { scale: 1.1, svgOrigin: '0 0', duration: sEnd(si) - t1, ease: 'none', immediateRender: false }, t1);
    tl.set([ban, src, okV, okP], { opacity: 0 }, 0);
    const t2 = pS(si, 2); tl.to(ban, { opacity: 1, duration: .3 }, t2 - .1); pop(egg, t2); slam(stamp, wAt(si, 'നിരോധിച്ചു', t2) - .1); tl.to(src, { opacity: 1, duration: .3 }, t2 + .6);
    const t3 = pS(si, 3); pop(okV, wAt(si, 'വെജ്', t3) - .1, .4, 'chime'); pop(okP, wAt(si, 'പാസ്ചറൈസ്', t3) - .1, .4, 'chime');
    camTo(t1, { s: 1.03, oy: 860 }, sEnd(si) - t1); },
  split(si) { const t0 = sStart(si) - .2;
    slide(mSet, tSet, t0); tl.to(MONEY, { o: 1, duration: .2 }, t0 + .4); tl.to(hall, { opacity: 0, duration: .4 }, t0);
    ['chicken', 'kuboos', 'mayo', 'gas', 'maker'].forEach(k => tl.to(BS[BI[k]], { dim: .45, duration: .4 }, pS(si, 1)));
    reveal('keep', pS(si, 1)); lab('keep', pS(si, 1) + .1); tl.to(BS[BI.keep], { glow: .6, duration: .4 }, pS(si, 1)); sfx('shimmer', pS(si, 1) + .2, .5);
    COINS.slice(0, 8).forEach(c => tl.to(c, { glow: 1, duration: .3, yoyo: true, repeat: 1 }, wAt(si, 'നാൽപ്പത്', pS(si, 1))));
    tl.to(mLab, { opacity: 1, duration: .3 }, pS(si, 1));
    tl.to(before, { opacity: 1, duration: .3 }, pS(si, 2)); tl.to(before, { opacity: 0, duration: .3 }, sEnd(si) - .2);
    camTo(t0, { s: 1.04, oy: 940 }, sEnd(si) - t0); },
  payoff(si) { const t0 = sStart(si) - .2; slide(tSet, dSet, t0); tl.to(MONEY, { o: 0, duration: .2 }, t0);
    tl.set(dNote, { opacity: 0 }, 0);
    const te = wAt(si, 'അമ്പത്'); const tc = te - 1.4; tl.to(DL, { v: 50, duration: 1.6, ease: 'power2.out' }, tc); for (let k = 0; k < 8; k++) sfx('tick', tc + k * .2, .35); sfx('chime', tc + 1.6, .5);
    tl.to(dNote, { opacity: 1, duration: .3 }, tc + 1.4);
    camTo(t0, { s: 1.02, oy: 800 }, sEnd(si) - t0); },
  callback(si) {
    const t0 = sStart(si) - .2; slide(dSet, cSet, t0);
    tl.set([cDal, cKeep], { opacity: 0 }, 0);
    pop(cDal, pS(si, 2)); pop(cKeep, pS(si, 3), .45, 'chime');
    const sr = ov(); const sp = pill(sr, 540, 1420, 'ഒരു രൂപയുടെ കണക്ക് · EP 18', { size: 40, bg: C.navy, fg: '#FFFFFF' }); tl.set(sr, { opacity: 1 }, pE(si, 3) + .2); pop(sp, pE(si, 3) + .3);
    camTo(t0, { s: 1.04 }, DUR - t0);
  }
};
