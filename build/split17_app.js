(async function () {
const CFG = JSON.parse(document.getElementById('config').textContent);
const TIM = JSON.parse(document.getElementById('timings').textContent);
const C = CFG.palette;
const NS = 'http://www.w3.org/2000/svg';
const DUR = TIM.duration;
const SFX = [];
const $ = id => document.getElementById(id);
const sfx = (type, t, gain = 1, extra = {}) => SFX.push(Object.assign({ type, t: +Math.max(0, t).toFixed(3), gain }, extra));

for (const f of ['800 80px Anek', '800 80px Baloo']) await document.fonts.load(f, 'മലയാളം ₹15 ABC');
await document.fonts.load('900 80px Inter', '₹15 ABC'); await document.fonts.load('800 80px Inter', '₹15 ABC');

function el(tag, attrs = {}, parent) { const e = document.createElementNS(NS, tag); for (const k in attrs) e.setAttribute(k, attrs[k]); if (parent) parent.appendChild(e); return e; }
const ML = s => /[ഀ-ൿ]/.test(s);
function text(parent, x, y, str, size, fill, anchor = 'middle', extra = {}) { const t = el('text', Object.assign({ x, y, 'font-size': size, fill, 'text-anchor': anchor, 'font-family': ML(str) ? 'Baloo' : 'Inter', 'font-weight': 800, 'dominant-baseline': 'central' }, extra), parent); t.textContent = str; return t; }
const fitW = (e, w) => { const bw = e.getBBox().width; if (bw > w) e.setAttribute('font-size', (+e.getAttribute('font-size') * w / bw).toFixed(1)); return e; };

// ---------------------------------------------------------------- timing
const sentences = CFG.sentences.map((s, si) => { const ph = TIM.phrases.filter(p => p.sentence === si); return Object.assign({}, s, { ph, words: ph.flatMap(p => p.words) }); });
const sStart = si => sentences[si].ph[0].start;
const sEnd = si => si + 1 < sentences.length ? sStart(si + 1) : DUR;
const pS = (si, j) => sentences[si].ph[Math.min(j, sentences[si].ph.length - 1)].start;
const pE = (si, j) => sentences[si].ph[Math.min(j, sentences[si].ph.length - 1)].end;

const tl = gsap.timeline({ paused: true });
tl.to({}, { duration: DUR }, 0);
function pop(e, t, d = .4, sound = 'pop') { tl.set(e, { opacity: 0, scale: .55, transformOrigin: '50% 50%' }, 0); tl.to(e, { opacity: 1, scale: 1, duration: d, ease: 'back.out(2.2)' }, Math.max(0, t)); if (sound) sfx(sound, t, .5); }
function slam(e, t) { tl.set(e, { opacity: 0, scale: 2.0, transformOrigin: '50% 50%' }, 0); tl.to(e, { opacity: 1, scale: 1, duration: .28, ease: 'power4.out' }, Math.max(0, t)); sfx('thud', t + .18, .8); }
const flash = (t, a = .5) => { tl.set($('flash'), { opacity: a }, t); tl.to($('flash'), { opacity: 0, duration: .45 }, t + .03); };

// ---------------------------------------------------------------- pills + title bars (the series look)
function pill(parent, x, y, str, o = {}) {
  const size = o.size || 42, fg = o.fg || '#FFFFFF', bg = o.bg || C.navy, pad = o.pad || 34, anchor = o.anchor || 'middle';
  const g = el('g', { transform: `translate(${x} ${y})` }, parent);
  const r = el('rect', { rx: size * .9, fill: bg, filter: o.shadow === false ? '' : 'url(#shadowS)' }, g);
  const t = text(g, 0, 2, str, size, fg, 'start', { 'letter-spacing': o.ls ?? .5 });
  const w = t.getBBox().width + pad * 2, h = size * 1.8;
  const x0 = anchor === 'middle' ? -w / 2 : anchor === 'end' ? -w : 0;
  r.setAttribute('x', x0); r.setAttribute('y', -h / 2); r.setAttribute('width', w); r.setAttribute('height', h); t.setAttribute('x', x0 + pad);
  g.W = w; return g;
}
function titleBar(parent, x, y, small, big, o = {}) {
  const g = el('g', {}, parent);
  if (small) fitW(text(g, x, y, small, o.smallSize || 64, C.ink, 'middle', { 'font-family': 'Anek' }), 860);
  const by = y + (small ? (o.gap || 112) : 0);
  const bar = el('rect', { fill: o.barFill || C.lime, rx: 8 }, g);
  const bt = fitW(text(g, x, by + 4, big, o.bigSize || 120, o.bigFill || C.ink, 'middle', { 'font-family': ML(big) ? 'Anek' : 'Inter', 'font-weight': 900 }), o.maxW || 820);
  const bb = bt.getBBox(); bar.setAttribute('x', bb.x - 28); bar.setAttribute('y', bb.y + bb.height * .1); bar.setAttribute('width', bb.width + 56); bar.setAttribute('height', bb.height * .86);
  g.bar = bar; return g;
}

// ---------------------------------------------------------------- the set: cinema-foyer tile wall, wall cap, wooden counter
(function buildSet() {
  const top = $('top');
  el('rect', { x: -200, y: 0, width: 1480, height: 150, fill: 'url(#sky)' }, top);
  const lg = el('g', { id: 'leaves' }, top);
  const leaf = (x, y, rot, s, col) => { for (const ox of [-1080, 0, 1080]) el('path', { d: 'M0 0 C 30 -60 90 -110 160 -130 C 110 -90 60 -40 0 0 Z', fill: col, transform: `translate(${x + ox} ${y}) rotate(${rot}) scale(${s})` }, lg); };
  [[-40, 150, -150, 1.4, '#2F6B3F'], [60, 150, -110, 1.2, '#3E8A4F'], [120, 150, -60, 1.3, '#2F6B3F'], [150, 150, -20, 1.0, '#3E8A4F'],
   [880, 150, -160, 1.2, '#3E8A4F'], [930, 150, -120, 1.4, '#2F6B3F'], [990, 150, -70, 1.3, '#3E8A4F'], [1040, 150, -30, 1.1, '#2F6B3F'],
   [470, 150, -140, .8, '#3E8A4F'], [520, 150, -40, .8, '#2F6B3F']].forEach(a => leaf(...a));
  el('rect', { x: -200, y: 140, width: 1480, height: 34, fill: '#E9E5DB' }, top);
  el('rect', { x: -200, y: 170, width: 1480, height: 10, fill: '#CFC9BC' }, top);
  el('rect', { x: -200, y: 180, width: 1480, height: 40, fill: '#000', opacity: .06 }, top);
  const ct = $('counter');
  el('rect', { x: -200, y: 1180, width: 1480, height: 740, fill: 'url(#woodFront)' }, ct);
  for (let k = 0; k < 9; k++) el('rect', { x: -200, y: 1262 + k * 80, width: 1480, height: 3, fill: '#000', opacity: .12 }, ct);
  el('rect', { x: -200, y: 1166, width: 1480, height: 40, rx: 6, fill: 'url(#woodTop)' }, ct);
  el('rect', { x: -200, y: 1166, width: 1480, height: 6, fill: '#E2B07F', opacity: .8 }, ct);
  el('rect', { x: -200, y: 1206, width: 1480, height: 18, fill: '#000', opacity: .18 }, ct);
})();
const SETS = $('sets');
const set = name => el('g', { id: 'set_' + name }, SETS);

// ================================================================= THE WORLD-GROSS TICKET (bands drawn to scale)
// model: growth/split_17_dangal_script.md (₹2,000 cr: China 1,227 · rest of world 238 · India tax 148 · India theatres 217 · India distributor 170)
const BANDS = [   // bottom -> top
  { k: 'dist', v: 170, col: C.lime, name: 'വിതരണക്കാർ', price: '≈ ₹170 cr' },
  { k: 'theatre', v: 217, col: '#F5A47C', name: 'തിയേറ്ററുകൾ', price: '≈ ₹215 cr' },
  { k: 'tax', v: 148, col: '#6EA6FF', name: 'നികുതി', price: '≈ ₹150 cr' },
  { k: 'world', v: 238, col: '#B9A6F2', name: 'മറ്റു രാജ്യങ്ങൾ', price: '≈ ₹240 cr' },
  { k: 'china', v: 1227, col: '#E5534B', name: 'ചൈന', price: '≈ ₹1,227 cr' }];
const BI = {}; BANDS.forEach((b, i) => BI[b.k] = i);
const hx = h => [1, 3, 5].map(i => parseInt(h.slice(i, i + 2), 16));
const mix = (a, b, t) => { const A = hx(a), B = hx(b); return '#' + A.map((v, i) => Math.round(v + (B[i] - v) * t).toString(16).padStart(2, '0')).join(''); };
const PAPER = '#FFF1C9', GREY = '#DCDFE4', STONE = '#9AA0AA';
const TK = { x: 540, y: 1150, s: 1, E: 0, paper: 1, gap: 26 };
const BS = BANDS.map(() => ({ c: 0, lab: 0, dim: 0, glow: 0, grey: 0 }));
const Q = { q: 0, lab: 0, lab2: 0 };        // China quarter line
const IND = { o: 0 };                        // "India ≈ ₹535 cr" bracket
const TW = 300, KP = .45, TH = 2000 * KP;    // ₹1 crore = 0.45 px (₹2,000 crore = 900 px)
function ticketFace(parent, h = TH, big = '₹2,000', small = 'കോടി', tag = 'WORLDWIDE') {
  const f = el('g', {}, parent);
  el('rect', { x: -TW / 2, y: -h, width: TW, height: h, rx: 16, fill: PAPER, stroke: '#E2B95A', 'stroke-width': 4 }, f);
  for (let k = 0; k < Math.floor((h - 200) / 52); k++) { el('rect', { x: -TW / 2 + 10, y: -h + 120 + k * 52, width: 16, height: 30, rx: 4, fill: '#E9CF8E' }, f); el('rect', { x: TW / 2 - 26, y: -h + 120 + k * 52, width: 16, height: 30, rx: 4, fill: '#E9CF8E' }, f); }
  el('rect', { x: -TW / 2, y: -h, width: TW, height: 96, rx: 16, fill: C.navy }, f); el('rect', { x: -TW / 2, y: -h + 70, width: TW, height: 26, fill: C.navy }, f);
  text(f, 0, -h + 34, 'DANGAL · 2016', 25, '#FFFFFF', 'middle', { 'letter-spacing': 3, 'font-weight': 900 });
  text(f, 0, -h + 68, 'BOX OFFICE · ' + tag, 20, C.lime, 'middle', { 'letter-spacing': 2.5, 'font-weight': 900 });
  text(f, 0, -h * .58, big, 96, C.ink, 'middle', { 'font-weight': 900 });
  text(f, 0, -h * .58 + 86, small, 62, C.ink, 'middle', { 'font-family': 'Anek', 'font-weight': 900 });
  const g = el('g', {}, f); el('rect', { x: -86, y: -h * .58 + 150, width: 172, height: 52, rx: 26, fill: '#FFFFFF', stroke: C.navy, 'stroke-width': 3 }, g); text(g, 0, -h * .58 + 177, 'GROSS', 30, C.navy, 'middle', { 'font-weight': 900, 'letter-spacing': 4 });
  for (let k = 0; k < 14; k++) el('rect', { x: -96 + k * 14, y: -96, width: k % 3 ? 5 : 9, height: 40, fill: '#3A2E1A' }, f);
  text(f, 0, -30, 'EXAMPLE · OUR DESIGN', 17, '#9A7A3A', 'middle', { 'letter-spacing': 3 });
  return f;
}
const tSet = set('ticket');
const tShadow = el('ellipse', { rx: 220, ry: 22, fill: 'url(#softShadow)' }, tSet);
const tRoot = el('g', {}, tSet);
const BV = BANDS.map(b => { const g = el('g', {}, tRoot); return { g, glow: el('rect', { fill: 'url(#limeGlow)', opacity: 0 }, g), depth: el('rect', { rx: 10 }, g), face: el('rect', { rx: 10 }, g), perf: el('line', { stroke: '#FFFFFF', 'stroke-width': 4, 'stroke-dasharray': '10 9', opacity: .8 }, g) }; });
const qRect = el('rect', { rx: 8, fill: C.lime, opacity: 0 }, tRoot);       // the quarter of China's band that reaches the film
const qLine = el('line', { stroke: C.ink, 'stroke-width': 5, 'stroke-dasharray': '14 10', opacity: 0 }, tRoot);
const tFace = ticketFace(tRoot);
const tLab = el('g', {}, tSet);
function mkLabel(name, price, hi) { const g = el('g', { opacity: 0 }, tLab); const line = el('polyline', { fill: 'none', stroke: C.navy, 'stroke-width': 4, 'stroke-linejoin': 'round' }, g); const dot = el('circle', { r: 8, fill: C.lime, stroke: C.navy, 'stroke-width': 4 }, g);
  const p = el('g', {}, g); const sz = 42;
  const r = el('rect', { rx: sz * .85, fill: hi ? C.lime : C.navy, filter: 'url(#shadowS)' }, p);
  const n = text(p, 0, 2, name, sz, hi ? C.ink : '#FFFFFF', 'start'); const pr = text(p, 0, 2, price, sz, hi ? C.ink : C.lime, 'start', { 'font-weight': 900 });
  const nw = n.getBBox().width, pw = pr.getBBox().width, w = nw + (price ? pw + 26 : 0) + 60, h = sz * 1.7;
  r.setAttribute('x', 0); r.setAttribute('y', -h / 2); r.setAttribute('width', w); r.setAttribute('height', h); n.setAttribute('x', 30); pr.setAttribute('x', 30 + nw + 26);
  return { g, line, dot, p, w }; }
const LBT = BANDS.map(b => mkLabel(b.name, b.price, b.k === 'dist'));
const LQ = mkLabel('¼-ൽ താഴെ → ദംഗലിന്', '', true);
const LQ2 = mkLabel('ബാക്കി ചൈനയിൽ തന്നെ', '', false);
const LIND = mkLabel('ഇന്ത്യ', '≈ ₹535 cr', false);
function placeLabel(b, on, ax, ay, LX, ly) { const fit = Math.min(1, (930 - LX) / b.w);
  b.g.setAttribute('opacity', on.toFixed(3)); b.dot.setAttribute('cx', ax); b.dot.setAttribute('cy', ay);
  b.line.setAttribute('points', `${ax.toFixed(1)},${ay.toFixed(1)} ${(LX - 26).toFixed(1)},${ly.toFixed(1)} ${LX.toFixed(1)},${ly.toFixed(1)}`);
  b.p.setAttribute('transform', `translate(${LX.toFixed(1)} ${ly.toFixed(1)}) scale(${(fit * (.6 + .4 * Math.min(1, on * 1.4))).toFixed(3)})`); }
function drawTicket() {
  const { x: X, y: Y, s, E } = TK; tRoot.setAttribute('transform', `translate(${X} ${Y}) scale(${s})`);
  tShadow.setAttribute('cx', X); tShadow.setAttribute('cy', Y + 6); tShadow.setAttribute('rx', 210 * s);
  let cum = 0; const geo = [];
  BANDS.forEach((b, i) => { const h = b.v * KP, y1 = -(cum + b.v) * KP - i * TK.gap * E, y0 = y1 + h; cum += b.v; const v = BV[i];
    const base = mix(mix(mix(GREY, b.col, BS[i].c), STONE, BS[i].grey), PAPER, TK.paper), op = 1 - .72 * BS[i].dim;
    v.face.setAttribute('x', -TW / 2); v.face.setAttribute('y', y1); v.face.setAttribute('width', TW); v.face.setAttribute('height', h); v.face.setAttribute('fill', base);
    v.depth.setAttribute('x', -TW / 2 + 10 * E); v.depth.setAttribute('y', y1 + 12 * E); v.depth.setAttribute('width', TW); v.depth.setAttribute('height', h); v.depth.setAttribute('fill', mix(base, '#000000', .25)); v.depth.setAttribute('opacity', E);
    v.perf.setAttribute('x1', -TW / 2 + 16); v.perf.setAttribute('x2', TW / 2 - 16); v.perf.setAttribute('y1', y1 + 2); v.perf.setAttribute('y2', y1 + 2); v.perf.setAttribute('opacity', (E * .8).toFixed(2));
    v.glow.setAttribute('x', -TW / 2 - 60); v.glow.setAttribute('y', y1 - 60); v.glow.setAttribute('width', TW + 120); v.glow.setAttribute('height', h + 120); v.glow.setAttribute('opacity', BS[i].glow);
    v.g.setAttribute('opacity', op); geo.push({ y0, y1, ym: (y0 + y1) / 2 }); });
  // China quarter: the bottom 24% of the China band
  const cg = geo[BI.china], qh = (cg.y0 - cg.y1) * .24;
  qRect.setAttribute('x', -TW / 2); qRect.setAttribute('y', cg.y0 - qh); qRect.setAttribute('width', TW); qRect.setAttribute('height', qh * Math.min(1, Q.q * 1.0)); qRect.setAttribute('opacity', Math.min(1, Q.q * 3).toFixed(3));
  qLine.setAttribute('x1', -TW / 2 - 14); qLine.setAttribute('x2', TW / 2 + 14); qLine.setAttribute('y1', cg.y0 - qh); qLine.setAttribute('y2', cg.y0 - qh); qLine.setAttribute('opacity', Math.min(1, Q.q * 3).toFixed(3));
  tFace.setAttribute('opacity', TK.paper.toFixed(3));
  const LX = X + (TW / 2 + 40) * s + 20, ax = X + (TW / 2 + 10 * E) * s;
  const rows = geo.map((g, i) => ({ i, y: Y + g.ym * s, ay: Y + g.ym * s, on: BS[i].lab * (1 - .75 * BS[i].dim) })).filter(r => r.on > .001);
  for (let k = 1; k < rows.length; k++) if (rows[k].y > rows[k - 1].y - 84) rows[k].y = rows[k - 1].y - 84;
  LBT.forEach(b => b.g.setAttribute('opacity', 0));
  rows.forEach(r => placeLabel(LBT[r.i], r.on, ax, r.ay, LX, r.y));
  const qy = Y + (cg.y0 - qh / 2) * s; placeLabel(LQ, Q.lab, ax, qy, LX, qy);
  const q2y = Y + (cg.y1 + (cg.y0 - cg.y1) * .35) * s; placeLabel(LQ2, Q.lab2, ax, q2y, LX, q2y);
  const iy = Y + ((geo[0].y0 + geo[2].y1) / 2) * s; placeLabel(LIND, IND.o, ax, iy, LX, iy);
}
const approx = pill(tSet, 920, 262, 'EXAMPLE · APPROX.', { size: 26, bg: '#FFFFFF', fg: '#5A6070', anchor: 'end', pad: 22 });
const hall = el('rect', { x: -400, y: -400, width: 1880, height: 2800, fill: '#0B0D18', opacity: 0 }, tSet);
// one real credited photo in a white frame (Commons; the page works without it)
const photoG = el('g', { transform: 'translate(800 840) rotate(3)' }, tSet);
const PH = CFG.photo ? await new Promise(r => { const i = new Image(); i.onload = () => r(true); i.onerror = () => r(false); i.src = CFG.photo; }) : false;
if (PH) { el('rect', { x: -150, y: -190, width: 300, height: 400, fill: '#FFFFFF', filter: 'url(#shadow)' }, photoG);
  el('image', { href: CFG.photo, x: -132, y: -172, width: 264, height: 320, preserveAspectRatio: 'xMidYMid slice' }, photoG);
  (CFG.photoCredit || '').split('|').forEach((l, k) => text(photoG, 0, 176 + k * 20, l.trim(), 15, '#6A6F80', 'middle')); }

// ================================================================= CARDS
const card = (name, h = 700) => { const g = set(name); tl.set(g, { opacity: 0 }, 0); el('rect', { x: 90, y: 280, width: 900, height: h, rx: 36, fill: 'url(#navyCard)', filter: 'url(#shadow)' }, g); return g; };
// cost: ₹2,000 cr collection vs ₹75 cr to make and market (to scale)
const kCost = card('cost', 860);
text(kCost, 540, 360, 'കളക്ഷൻ vs ചെലവ്', 58, '#FFFFFF', 'middle');
const BW = 760;
const gBar = el('rect', { x: 160, y: 470, width: 0, height: 150, rx: 18, fill: '#F2C14E' }, kCost);
const gLab = text(kCost, 160, 680, 'കളക്ഷൻ ≈ ₹2,000 cr', 46, '#FFFFFF', 'start');
const cBar = el('rect', { x: 160, y: 790, width: 0, height: 150, rx: 6, fill: C.lime }, kCost);
const cLab = text(kCost, 160, 1000, 'സിനിമ + പരസ്യം ≈ ₹75 cr', 46, '#FFFFFF', 'start');
const cNote = text(kCost, 540, 1085, 'PRODUCTION ₹60 cr + P&A ₹15 cr · REPORTED', 22, '#8F98C8', 'middle', { 'letter-spacing': 1.5 });
const cPct = el('g', { transform: 'translate(700 880)' }, kCost); el('rect', { x: -130, y: -56, width: 260, height: 112, rx: 56, fill: C.lime }, cPct); text(cPct, 0, 3, '≈ 4%', 64, C.ink, 'middle', { 'font-weight': 900 });
// people: who got how much (to scale against ₹200 cr)
const kPeople = card('people', 1000);
text(kPeople, 540, 350, 'ആർക്ക് എത്ര?', 62, '#FFFFFF', 'middle');
text(kPeople, 540, 418, 'REPORTED · OUR SCALE', 24, '#8F98C8', 'middle', { 'letter-spacing': 3 });
const PW = 720, P0 = 180;
text(kPeople, P0, 520, 'ആമിർ ഖാൻ · ലാഭവിഹിതം', 46, '#FFFFFF', 'start');
const aBar = el('rect', { x: P0, y: 575, width: 0, height: 120, rx: 14, fill: C.lime }, kPeople);
const aVal = text(kPeople, P0 + PW - 20, 635, '≈ ₹200 cr+', 52, C.ink, 'end', { 'font-weight': 900 });
const fName = text(kPeople, P0, 790, 'ഫോഗട്ട് കുടുംബം', 46, '#FFFFFF', 'start');
const fBar = el('rect', { x: P0, y: 890, width: 0, height: 120, rx: 1, fill: '#FF6B5E' }, kPeople);
const fVal = text(kPeople, P0 + 130, 945, '₹1 cr', 52, '#FF6B5E', 'start', { 'font-weight': 900 });
const fSrc = text(kPeople, P0, 842, 'BABITA PHOGAT, NEWS24 INTERVIEW · OCT 2024', 20, '#8F98C8', 'start', { 'letter-spacing': 1.5 });
const mag = el('g', { transform: `translate(${P0 + 2} 945)` }, kPeople);
el('circle', { r: 92, fill: 'rgba(255,255,255,.07)', stroke: '#FFFFFF', 'stroke-width': 8 }, mag); el('line', { x1: 66, y1: 66, x2: 130, y2: 130, stroke: '#FFFFFF', 'stroke-width': 18, 'stroke-linecap': 'round' }, mag);
const fPct = el('g', { transform: 'translate(700 1170)' }, kPeople); el('rect', { x: -190, y: -66, width: 380, height: 132, rx: 66, fill: '#FF6B5E', filter: 'url(#shadow)' }, fPct); text(fPct, 0, 4, '0.05%', 80, '#FFFFFF', 'middle', { 'font-weight': 900 });
// callback: your ₹100 ticket -> 5 paise
const cSet = set('callback'); tl.set(cSet, { opacity: 0 }, 0);
const cTitle = titleBar(cSet, 540, 300, 'നിങ്ങളുടെ ₹100 ടിക്കറ്റിൽ', 'കുടുംബത്തിന് 5 പൈസ', { bigSize: 110, gap: 124 });
const smallT = el('g', { transform: 'translate(360 1150)' }, cSet); el('ellipse', { cx: 0, cy: 6, rx: 200, ry: 20, fill: 'url(#softShadow)' }, smallT); ticketFace(smallT, 560, '₹100', 'ടിക്കറ്റ്', 'YOUR SEAT');
const coin = el('g', { transform: 'translate(760 1080)' }, cSet);
el('ellipse', { cx: 0, cy: 70, rx: 70, ry: 12, fill: 'url(#softShadow)' }, coin);
el('circle', { r: 58, fill: 'url(#brass)', stroke: '#8E5E17', 'stroke-width': 4 }, coin); el('circle', { r: 44, fill: 'none', stroke: '#F7DD94', 'stroke-width': 3, opacity: .8 }, coin);
text(coin, 0, 2, '5p', 46, '#5A3A0A', 'middle', { 'font-weight': 900 });
const arrow = el('path', { d: 'M520 900 C 600 860, 660 900, 700 1000', fill: 'none', stroke: C.navy, 'stroke-width': 8, 'stroke-linecap': 'round' }, cSet);
const arrowH = el('path', { d: 'M676 984 L 702 1008 L 714 974', fill: 'none', stroke: C.navy, 'stroke-width': 8, 'stroke-linecap': 'round', 'stroke-linejoin': 'round' }, cSet);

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
const lab = (k, t) => { tl.to(BS[BI[k]], { lab: 1, duration: .45, ease: 'back.out(1.6)' }, t); sfx('pop', t, .45); };
const reveal = (k, t) => { tl.to(BS[BI[k]], { c: 1, duration: .4, ease: 'power2.out' }, t); sfx('coin', t, .45); };
const wAt = (si, word, n = 0) => { let k = 0; for (const w of sentences[si].words) if (w.w.includes(word) && k++ === n) return w.t; return sStart(si); };
const SI = {}; sentences.forEach((s, i) => SI[s.scene] = i);
const scenes = {
  hook(si) {
    tl.set(approx, { opacity: 0 }, 0);
    const T = ov(true); titleBar(T, 540, 296, 'ഇന്ത്യൻ സിനിമയിലെ No. 1', '₹2,000 കോടി', { bigSize: 136, gap: 128 });
    tl.set(TK, { x: 330, y: 1150, s: .62, E: 0, paper: 1 }, 0); tl.to(TK, { s: .66, duration: pS(si, 2), ease: 'none' }, 0);
    if (PH) tl.to(photoG, { opacity: 0, duration: .3 }, pE(si, 1)); else tl.set(photoG, { opacity: 0 }, 0);
    const q = ov(); const qp = pill(q, 760, 760, 'എങ്ങോട്ട്?', { size: 60, bg: C.lime, fg: C.ink }); tl.set(q, { opacity: 1 }, pS(si, 2)); pop(qp, wAt(si, 'എങ്ങോട്ടാണ്'));
    const t3 = pE(si, 2) + .1;
    tl.to(T, { opacity: 0, y: -40, duration: .3 }, t3 - .1); tl.to(q, { opacity: 0, duration: .25 }, t3 - .1);
    tl.to(TK, { x: 250, y: 1140, s: .9, duration: .8, ease: 'power3.inOut' }, t3);
    flash(t3 + .4, .35); sfx('hit', t3 + .4, .9); sfx('whoosh', t3 + .3, .5);
    tl.to(TK, { E: 1, paper: 0, duration: .9, ease: 'power3.out' }, t3 + .4);
  },
  disclaimer(si) {
    tl.to(approx, { opacity: 1, duration: .3 }, sStart(si));
    const d = ov(); tl.set(d, { opacity: 1 }, sStart(si)); const p1 = pill(d, 430, 340, 'ഞങ്ങളുടെ കണക്ക്', { size: 38, bg: C.navy, fg: '#FFFFFF', anchor: 'start' }); pop(p1, sStart(si) + .1);
    const p2 = pill(d, 430, 440, 'NOT EXACT · PUBLIC REPORTS', { size: 28, bg: '#FFFFFF', fg: '#5A6070', anchor: 'start' }); pop(p2, pS(si, 1), .4, 'tick');
    tl.to(d, { opacity: 0, duration: .3 }, sEnd(si) - .2);
  },
  india(si) { ['dist', 'theatre', 'tax'].forEach((k, j) => reveal(k, pS(si, 0) + .15 + j * .12)); tl.to(IND, { o: 1, duration: .45, ease: 'back.out(1.6)' }, wAt(si, 'അഞ്ഞൂറ്റി')); sfx('pop', wAt(si, 'അഞ്ഞൂറ്റി'), .45);
    tl.to(IND, { o: 0, duration: .3 }, sEnd(si) - .2); camTo(sStart(si), { s: 1.06, oy: 1100 }, sEnd(si) - sStart(si)); },
  tax(si) { lab('tax', wAt(si, 'നൂറ്റമ്പത്')); tl.to(BS[BI.tax], { glow: .8, duration: .3 }, wAt(si, 'നികുതിയായി')); tl.to(BS[BI.tax], { glow: 0, duration: .4 }, sEnd(si) - .3); },
  theatre(si) { lab('theatre', wAt(si, 'തിയേറ്ററുകൾ')); lab('dist', pE(si, 0) + .15); },
  cost(si) {
    const t0 = sStart(si) - .25; slide(tSet, kCost, t0); camTo(t0, { s: 1, oy: 900 }, .6);
    tl.set([gLab, cLab, cNote], { opacity: 0 }, 0); tl.set(cPct, { opacity: 0 }, 0);
    tl.to(gBar, { attr: { width: BW }, duration: .9, ease: 'power2.out' }, t0 + .6); tl.to(gLab, { opacity: 1, duration: .3 }, t0 + .9); sfx('riser', t0 + .6, .4, { dur: 1 });
    const tc = wAt(si, 'എഴുപത്തഞ്ച്'); tl.to(cBar, { attr: { width: BW * 75 / 2000 }, duration: .4, ease: 'power2.out' }, tc); tl.to(cLab, { opacity: 1, duration: .3 }, tc + .1); tl.to(cNote, { opacity: 1, duration: .3 }, tc + .4); sfx('tick', tc, .6);
    slam(cPct, tc + .6);
  },
  beat(si) {
    const t0 = sStart(si) - .3; slide(kCost, tSet, t0); sfx('heartbeat', sStart(si) + .1, .8);
    tl.to(hall, { opacity: .55, duration: .5 }, t0 + .5); tl.to(BS.slice(0, 3), { dim: .5, duration: .5 }, t0 + .5);
    const b = ov(); tl.set(b, { opacity: 1 }, sStart(si)); const bp = pill(b, 540, 420, 'TWIST', { size: 64, bg: C.lime, fg: C.ink, ls: 8 }); slam(bp, wAt(si, 'ട്വിസ്റ്റ്')); tl.to(b, { opacity: 0, duration: .3 }, sEnd(si) - .1);
  },
  china(si) {
    tl.to(hall, { opacity: 0, duration: .4 }, sStart(si));
    reveal('world', sStart(si) + .1); lab('world', sStart(si) + .3);
    const tc = wAt(si, 'ചൈനയിൽ'); reveal('china', wAt(si, 'ആയിരത്തി')); tl.to(BS[BI.china], { glow: .9, duration: .4 }, tc); lab('china', tc); sfx('hit', tc, .8); flash(tc, .25);
    const c = ov(); tl.set(c, { opacity: 1 }, wAt(si, 'പകുതിയിലേറെ')); const cp = pill(c, 760, 330, 'പകുതിയിലേറെ!', { size: 54, bg: '#E5534B', fg: '#FFFFFF' }); slam(cp, wAt(si, 'പകുതിയിലേറെ')); tl.to(c, { opacity: 0, duration: .3 }, sEnd(si) - .1);
    camTo(sStart(si), { s: .98, oy: 760 }, sEnd(si) - sStart(si));
  },
  quarter(si) {
    const tq = wAt(si, 'നാലിലൊന്നിലും'); tl.to(BS[BI.china], { glow: 0, grey: 1, duration: .6 }, tq - .2); tl.to(BS[BI.china], { lab: 0, duration: .3 }, tq - .2);
    tl.to(BS.filter((b, i) => i !== BI.china), { dim: .6, duration: .4 }, tq - .2);
    tl.to(Q, { q: 1, duration: .6, ease: 'power2.out' }, tq); tl.to(Q, { lab: 1, duration: .45, ease: 'back.out(1.6)' }, tq + .3); sfx('chime', tq + .3, .5);
    tl.to(Q, { lab2: 1, duration: .45, ease: 'back.out(1.6)' }, wAt(si, 'ചൈനയിൽ', 1)); sfx('thud', wAt(si, 'ചൈനയിൽ', 1), .6);
  },
  aamir(si) {
    const t0 = sStart(si) - .25; slide(tSet, kPeople, t0); camTo(t0, { s: 1, oy: 900 }, .6);
    tl.set([aVal, fName, fVal, fSrc, mag], { opacity: 0 }, 0); tl.set(fPct, { opacity: 0 }, 0);
    const ta = wAt(si, 'ഇരുനൂറ്'); tl.to(aBar, { attr: { width: PW }, duration: .9, ease: 'power2.out' }, ta - .3); tl.to(aVal, { opacity: 1, duration: .3 }, ta + .3); sfx('riser', ta - .3, .4, { dur: 1 }); sfx('coin', ta + .3, .6);
  },
  family(si) {
    tl.to(fName, { opacity: 1, duration: .3 }, sStart(si));
    const tf = wAt(si, 'ഒരു'); tl.to(fBar, { attr: { width: PW / 200 }, duration: .3 }, tf); tl.to(fVal, { opacity: 1, duration: .3 }, tf + .1); tl.to(fSrc, { opacity: 1, duration: .3 }, tf + .3); sfx('tick', tf, .7);
    pop(mag, tf + .4, .45, 'shutter');
    slam(fPct, pS(si, 2) + .3);
  },
  callback(si) {
    const t0 = sStart(si) - .2; slide(kPeople, cSet, t0);
    tl.set([coin, arrow, arrowH], { opacity: 0 }, 0); tl.set(cTitle, { opacity: 0 }, 0);
    tl.to(cTitle, { opacity: 1, duration: .3 }, pS(si, 1));
    const la = el('path', {}); const L1 = arrow.getTotalLength();
    tl.set(arrow, { opacity: 1, strokeDasharray: L1, strokeDashoffset: L1 }, pS(si, 1) + .2); tl.to(arrow, { strokeDashoffset: 0, duration: .5 }, pS(si, 1) + .2); tl.to(arrowH, { opacity: 1, duration: .1 }, pS(si, 1) + .7);
    pop(coin, wAt(si, 'അഞ്ച്'), .5, 'coin'); sfx('chime', wAt(si, 'അഞ്ച്') + .2, .5);
    const sr = ov(); const sp = pill(sr, 540, 1300, 'ഒരു രൂപയുടെ കണക്ക് · EP 17', { size: 40, bg: C.navy, fg: '#FFFFFF' }); tl.set(sr, { opacity: 1 }, pE(si, 2) + .2); pop(sp, pE(si, 2) + .3);
    camTo(t0, { s: 1.04 }, DUR - t0);
  }
};
sentences.forEach((s, si) => scenes[s.scene](si));

// ---------------------------------------------------------------- time-only render
const tiles = $('tiles'), leaves = $('leaves'), cam = $('cam');
function render(t) {
  drawTicket();
  const wx = WX.v; tiles.setAttribute('patternTransform', `translate(${(wx % 120).toFixed(2)} 0)`); const lw = ((wx % 1080) + 1080) % 1080; leaves.setAttribute('transform', `translate(${(lw > 540 ? lw - 1080 : lw).toFixed(2)} 0)`);
  cam.setAttribute('transform', `translate(${CAMS.ox} ${CAMS.oy}) scale(${CAMS.s.toFixed(4)}) translate(${-CAMS.ox} ${-CAMS.oy})`);
}
tl.seek(DUR, false); tl.seek(0, false); render(0);
window.seek = t => { tl.seek(Math.max(0, Math.min(DUR, t)), false); render(t); };
window.DURATION = DUR; window.SFX = SFX.sort((a, b) => a.t - b.t); window.CONFIG = CFG; window.READY = true;
const q = new URLSearchParams(location.search);
if (q.has('guides')) { const st = $('stage'); [['0', '0', '1080px', '230px'], ['0', '1520px', '1080px', '400px'], ['940px', '0', '140px', '1920px']].forEach(([l, tp, w, h]) => { const d = document.createElement('div'); d.className = 'guide'; Object.assign(d.style, { left: l, top: tp, width: w, height: h }); st.appendChild(d); }); }
if (q.has('t')) window.seek(parseFloat(q.get('t')));
})();
