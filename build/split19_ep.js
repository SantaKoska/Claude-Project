// ================================================================= EMPURAAN ₹268 CRORE (split EP19: a face, a VS duel, sticker icons)
// model (growth/split_19_empuraan_script.md): worldwide ≈ ₹268 cr (India gross 126, of which Kerala ≈ 86; India tax ≈ 19; overseas 142, UAE ≈ 54);
// Mohanlal and Prithviraj took no upfront fee (a share of profits instead); budget reported ₹150-180 cr.
const D = $('defs');
const grad = (tag, id, at, stops) => { el(tag, Object.assign({ id }, at), D).innerHTML = stops.map(([o, c, op]) => `<stop offset="${o}" stop-color="${c}"${op != null ? ` stop-opacity="${op}"` : ''}/>`).join(''); };
grad('linearGradient', 'barShine', { x1: 0, y1: 0, x2: 0, y2: 1 }, [[0, '#FFFFFF', .35], [.5, '#FFFFFF', 0], [1, '#000000', .12]]);
grad('linearGradient', 'cardPaper', { x1: 0, y1: 0, x2: 0, y2: 1 }, [[0, '#FFFFFF'], [1, '#EEF0F3']]);
const PH = n => 'assets/split19/' + n + '.jpg';
const CR = JSON.parse(document.getElementById('credits').textContent);   // keys of the face photos that exist
const RED = '#E5383B', BLUE = '#3D7DD8', GREEN = '#2E9E5B', GREYB = '#C9CED6';

// ---------------------------------------------------------------- a face badge (real credited photo when present; else a neutral placeholder)
let FID = 0;
function face(parent, key, r, ring = '#FFFFFF') {
  const g = el('g', {}, parent);
  el('circle', { r: r + 10, fill: ring, filter: 'url(#shadowS)' }, g);
  const id = 'fc' + (FID++); el('clipPath', { id }, D).innerHTML = `<circle r="${r}"/>`;
  if (CR[key]) el('image', { href: PH(key), x: -r, y: -r, width: 2 * r, height: 2 * r, preserveAspectRatio: 'xMidYMid slice', 'clip-path': `url(#${id})` }, g);
  else { el('circle', { r, fill: '#B9C0C8' }, g); text(g, 0, 4, key === 'mohanlal' ? 'ML' : 'PR', r * .7, '#FFFFFF', 'middle', { 'font-weight': 900 }); }
  return g;
}
// ---------------------------------------------------------------- a stick man with a face badge as the head
function stickman(parent, key, x, base, o = {}) {
  const w = el('g', { transform: `translate(${x} ${base})` }, parent);
  const body = el('g', {}, w); const g = el('g', { transform: `scale(${o.s || 1.5})` }, body);
  el('ellipse', { cx: 0, cy: 6, rx: 110, ry: 14, fill: 'url(#softShadow)' }, g);
  const L = { stroke: '#1B1B1B', 'stroke-width': 13, 'stroke-linecap': 'round', fill: 'none' };
  el('path', Object.assign({ d: 'M 0 -250 L 0 -110' }, L), g);
  el('path', Object.assign({ d: 'M 0 -110 L -42 0 M 0 -110 L 42 0' }, L), g);
  const armR = el('path', Object.assign({ d: o.point ? 'M 0 -230 L 120 -232' : 'M 0 -230 L 50 -160 L 52 -110' }, L), g);
  el('path', Object.assign({ d: 'M 0 -230 L -50 -160 L -52 -110' }, L), g);
  [[-42, 0], [42, 0], [-52, -110], o.point ? [120, -232] : [52, -110]].forEach(([a, b]) => el('circle', { cx: a, cy: b, r: 10, fill: '#1B1B1B' }, g));
  const head = el('g', { transform: 'translate(0 -318)' }, g); face(head, key, 66);
  if (o.name) pill(g, 0, 46, o.name, { size: 26, bg: o.nameBg || C.navy, fg: '#FFFFFF' });
  w.body = body; w.head = head; return w;
}
// ---------------------------------------------------------------- sticker icons (flat, white die-cut border)
function sticker(parent, kind, x, y, s = 1) {
  const o = el('g', { transform: `translate(${x} ${y})` }, parent); const g = el('g', { transform: `scale(${s})` }, o);
  const cut = d => { el('path', { d, fill: '#FFFFFF', stroke: '#FFFFFF', 'stroke-width': 22, 'stroke-linejoin': 'round', filter: 'url(#shadowS)' }, g); };
  if (kind === 'theatre') { cut('M -90 -70 L 90 -70 L 90 70 L -90 70 Z');
    el('rect', { x: -90, y: -70, width: 180, height: 140, rx: 6, fill: '#7A1E22' }, g); el('rect', { x: -66, y: -50, width: 132, height: 82, fill: '#F7F1DE' }, g);
    el('path', { d: 'M -90 -70 Q -60 0 -84 70 L -90 70 Z M 90 -70 Q 60 0 84 70 L 90 70 Z', fill: '#C8402B' }, g);
    [-40, 0, 40].forEach(a => el('circle', { cx: a, cy: 54, r: 12, fill: '#2B2118' }, g)); }
  if (kind === 'govt') { cut('M -90 -40 L 0 -90 L 90 -40 L 90 70 L -90 70 Z');
    el('path', { d: 'M -90 -40 L 0 -90 L 90 -40 Z', fill: '#8A93A0' }, g); el('rect', { x: -90, y: 50, width: 180, height: 20, fill: '#6E7882' }, g);
    [-66, -33, 0, 33, 66].forEach(a => el('rect', { x: a - 8, y: -36, width: 16, height: 86, fill: '#D5DAE0' }, g));
    text(g, 0, -56, '₹', 28, '#FFFFFF', 'middle', { 'font-weight': 900 }); }
  if (kind === 'kerala') { cut('M -70 -80 L 70 -80 L 70 80 L -70 80 Z');
    el('rect', { x: -70, y: -80, width: 140, height: 160, rx: 8, fill: '#DFF2D2' }, g);
    el('path', { d: 'M -10 -66 C 4 -40 14 -10 26 20 C 36 44 46 60 52 70 L 40 72 C 30 56 18 36 6 14 C -6 -14 -16 -40 -24 -62 Z', fill: GREEN }, g);
    [[-30, 30], [-44, 50]].forEach(([a, b]) => { el('rect', { x: a - 3, y: b - 30, width: 6, height: 34, fill: '#7A5236' }, g); el('path', { d: `M ${a} ${b - 30} l -20 6 M ${a} ${b - 30} l 20 6 M ${a} ${b - 30} l -14 -10 M ${a} ${b - 30} l 14 -10`, stroke: GREEN, 'stroke-width': 5 }, g); }); }
  if (kind === 'globe') { cut('M -80 0 A 80 80 0 1 0 80 0 A 80 80 0 1 0 -80 0 Z');
    el('circle', { r: 80, fill: '#4F8DF5' }, g);
    el('path', { d: 'M -40 -60 C -10 -50 -20 -20 -46 -10 C -60 0 -50 30 -30 40 M 20 -70 C 40 -40 60 -40 70 -10 C 50 0 40 30 50 60 C 30 70 10 50 14 20 C 18 0 0 -30 20 -70 Z', fill: '#5FB86A' }, g);
    el('ellipse', { rx: 80, ry: 28, fill: 'none', stroke: '#FFFFFF', 'stroke-width': 3, opacity: .6 }, g); el('path', { d: 'M 0 -80 C 30 -40 30 40 0 80 C -30 40 -30 -40 0 -80', fill: 'none', stroke: '#FFFFFF', 'stroke-width': 3, opacity: .6 }, g); }
  if (kind === 'camera') { cut('M -100 -60 L 70 -60 L 70 -30 L 110 -50 L 110 50 L 70 30 L 70 60 L -100 60 Z');
    el('rect', { x: -100, y: -60, width: 170, height: 120, rx: 14, fill: '#2B2D33' }, g); el('path', { d: 'M 70 -30 L 110 -50 L 110 50 L 70 30 Z', fill: '#4A4F58' }, g);
    [[-56, -96], [10, -96]].forEach(([a, b]) => { el('circle', { cx: a, cy: b, r: 38, fill: '#2B2D33', stroke: '#FFFFFF', 'stroke-width': 8 }, g); for (let k = 0; k < 5; k++) el('circle', { cx: a + Math.cos(k * 1.257) * 20, cy: b + Math.sin(k * 1.257) * 20, r: 7, fill: '#8A93A0' }, g); });
    el('rect', { x: -84, y: -40, width: 50, height: 22, rx: 4, fill: RED }, g); }
  if (kind === 'uae') { cut('M -90 -55 L 90 -55 L 90 55 L -90 55 Z');
    el('rect', { x: -90, y: -55, width: 180, height: 37, fill: '#00732F' }, g); el('rect', { x: -90, y: -18, width: 180, height: 36, fill: '#FFFFFF' }, g); el('rect', { x: -90, y: 18, width: 180, height: 37, fill: '#000000' }, g); el('rect', { x: -90, y: -55, width: 46, height: 110, fill: '#FF0000' }, g); }
  return o;
}
// a payslip card: "മുൻകൂർ ശമ്പളം" with a value that gets stamped ₹0
function payslip(parent, x, y) {
  const o = el('g', { transform: `translate(${x} ${y})` }, parent); const g = el('g', { transform: 'rotate(4)' }, o);
  el('rect', { x: -200, y: -150, width: 400, height: 300, rx: 18, fill: 'url(#cardPaper)', stroke: '#D5DAE0', 'stroke-width': 3, filter: 'url(#shadow)' }, g);
  el('rect', { x: -200, y: -150, width: 400, height: 70, rx: 18, fill: C.navy }, g); el('rect', { x: -200, y: -96, width: 400, height: 16, fill: C.navy }, g);
  text(g, 0, -114, 'മുൻകൂർ ശമ്പളം', 36, '#FFFFFF', 'middle');
  [-40, -6, 28].forEach(yy => el('rect', { x: -160, y: yy, width: 200, height: 12, rx: 6, fill: '#D5DAE0' }, g));
  const q = text(g, 110, 0, '₹ ?', 64, C.ink, 'middle', { 'font-weight': 900 });
  const st = el('g', { transform: 'translate(40 60) rotate(-10)' }, g);
  el('rect', { x: -130, y: -64, width: 260, height: 128, rx: 16, fill: 'none', stroke: RED, 'stroke-width': 10 }, st);
  text(st, 0, 4, '₹0', 104, RED, 'middle', { 'font-weight': 900 });
  o.q = q; o.stamp = st; return o;
}

// ================================================================= SETS
const front = $('front');
const ov = (visible = false) => { const g = el('g', {}, front); if (!visible) tl.set(g, { opacity: 0 }, 0); return g; };
const hidden = name => { const g = set(name); tl.set(g, { opacity: 0 }, 0); return g; };
const hSet = set('hook');
const iSet = hidden('india');
const vSet = hidden('vs');
const fSet = hidden('fee');
const card = (name, h) => { const g = hidden(name); el('rect', { x: 90, y: 280, width: 900, height: h, rx: 36, fill: 'url(#navyCard)', filter: 'url(#shadow)' }, g); return g; };
const pSet = card('payoff', 1060);
const cSet = hidden('callback');
const approx = pill(front, 540, 1488, 'EXAMPLE · APPROX.', { size: 24, bg: '#FFFFFF', fg: '#5A6070', pad: 22 }); tl.set(approx, { opacity: 0 }, 0);

// bars: grow from the left (horizontal) or from the base (vertical)
function hbar(parent, x, y, w, h, col) { const g = el('g', {}, parent); el('rect', { x: x + 8, y: y + 10, width: w, height: h, rx: 14, fill: '#000', opacity: .14 }, g);
  el('rect', { x, y, width: w, height: h, rx: 14, fill: col }, g); el('rect', { x, y, width: w, height: h, rx: 14, fill: 'url(#barShine)' }, g); return g; }
const GROW = [];
const grow = (g, axis, o, t, d) => { const w = { g, axis, o, u: 0 }; GROW.push(w); tl.fromTo(w, { u: 0 }, { u: 1, duration: d, ease: 'power3.out', immediateRender: false }, t); };
const growX = (g, x, t, d = .7) => grow(g, 'x', x, t, d);
const growY = (g, yb, t, d = .8) => grow(g, 'y', yb, t, d);
const DL = {};
function countTo(tEl, key, to, t, d, fmt) { DL[key] = { v: 0, el: tEl, fmt }; tl.fromTo(DL[key], { v: 0 }, { v: to, duration: d, ease: 'power2.out', immediateRender: false }, t); }

// ---------------------------------------------------------------- hook
const hTitle = titleBar(hSet, 540, 296, 'എമ്പുരാൻ', '₹268 കോടി', { bigSize: 120, gap: 124 });
const hMan = stickman(hSet, 'mohanlal', 290, 1160, { name: 'MOHANLAL' });
const hSlip = payslip(hSet, 735, 860);
const hQ = pill(hSet, 540, 1335, 'അപ്പോൾ ₹268 കോടി എവിടെ?', { size: 46, bg: RED, fg: '#FFFFFF' });
const hOurs = pill(hSet, 540, 1418, 'ഓൺലൈൻ റിപ്പോർട്ടുകൾ · ഞങ്ങളുടെ കണക്ക്', { size: 30, bg: C.navy, fg: '#FFFFFF' });

// ---------------------------------------------------------------- India (scale: ₹126 cr = 700 px)
const IK = 700 / 126, IX = 150;
titleBar(iSet, 540, 296, 'ഇന്ത്യയിലെ തിയേറ്ററുകളിൽ', '₹126 കോടി', { bigSize: 110, gap: 120, smallSize: 54 });
const rows = [
  { k: 'kerala', y: 600, v: 86, col: GREEN, name: 'കേരളത്തിൽ നിന്ന്', val: '₹86 cr' },
  { k: 'govt', y: 840, v: 19, col: RED, name: 'നികുതി (GST)', val: '₹19 cr' },
  { k: 'theatre', y: 1080, v: 107, col: BLUE, name: 'തിയേറ്ററുകൾ + വിതരണക്കാർ', val: '₹107 cr' }];
const IR = rows.map(r => { const g = el('g', {}, iSet);
  text(g, IX, r.y - 56, r.name, 40, C.ink, 'start', { 'font-family': 'Anek' });
  const b = hbar(g, IX, r.y, r.v * IK, 96, r.col);
  const vx = IX + r.v * IK + 24; const vt = text(g, Math.min(vx, 760), r.y + 50, r.val, 46, r.v * IK > 560 ? '#FFFFFF' : C.ink, 'start', { 'font-weight': 900 });
  if (r.v * IK > 560) vt.setAttribute('x', IX + r.v * IK - 24), vt.setAttribute('text-anchor', 'end');
  const st = r.k === 'kerala' ? el('g', {}, g) : sticker(g, r.k, 860, r.y - 20, .62);
  return { g, b, st }; });
const iNote = text(iSet, 540, 1250, 'INDIA GROSS 125.8 − NET 106.6 ≈ TAX 19 · KOIMOI', 22, '#5A6070', 'middle', { 'letter-spacing': 1.2 });

// ---------------------------------------------------------------- VS (scale: ₹1 cr = 3.9 px), bars on base y 1180
const VK = 3.9, VB = 1180;
titleBar(vSet, 540, 296, 'ഒരു കൗതുകം', 'ഇന്ത്യ vs പുറത്ത്', { bigSize: 100, gap: 118 });
const colAt = (x, v, col) => { const g = el('g', {}, vSet); el('rect', { x: x - 110 + 10, y: VB - v * VK + 10, width: 220, height: v * VK, rx: 16, fill: '#000', opacity: .14 }, g);
  el('rect', { x: x - 110, y: VB - v * VK, width: 220, height: v * VK, rx: 16, fill: col }, g); el('rect', { x: x - 110, y: VB - v * VK, width: 220, height: v * VK, rx: 16, fill: 'url(#barShine)' }, g); return g; };
const vInd = colAt(300, 126, BLUE), vOut = colAt(780, 142, '#F2B632');
const vUae = el('g', {}, vSet); { const h = 54 * VK, y = VB - h; const cid = 'uaeclip'; el('clipPath', { id: cid }, D).innerHTML = `<rect x="670" y="${y}" width="220" height="${h}" rx="16"/>`;
  const f = el('g', { 'clip-path': `url(#${cid})` }, vUae); el('rect', { x: 670, y, width: 220, height: h / 3, fill: '#00732F' }, f); el('rect', { x: 670, y: y + h / 3, width: 220, height: h / 3, fill: '#FFFFFF' }, f); el('rect', { x: 670, y: y + 2 * h / 3, width: 220, height: h / 3, fill: '#000000' }, f); el('rect', { x: 670, y, width: 56, height: h, fill: '#FF0000' }, f);
  el('rect', { x: 670, y, width: 220, height: h, rx: 16, fill: 'none', stroke: '#FFFFFF', 'stroke-width': 4 }, vUae); }
const vUaeP = pill(vSet, 780, VB - 54 * VK - 50, 'UAE ≈ ₹54 cr', { size: 36, bg: '#1B1B1B', fg: '#FFFFFF' });
const vIndV = pill(vSet, 300, VB - 126 * VK - 56, '₹126 cr', { size: 44, bg: BLUE, fg: '#FFFFFF' });
const vOutV = pill(vSet, 780, VB - 142 * VK - 56, '₹142 cr', { size: 48, bg: C.lime, fg: C.ink });
const vIndL = pill(vSet, 300, VB + 56, 'ഇന്ത്യ', { size: 40, bg: '#FFFFFF', fg: C.ink });
const vOutL = pill(vSet, 780, VB + 56, 'ഇന്ത്യക്ക് പുറത്ത്', { size: 40, bg: '#FFFFFF', fg: C.ink });
const vVs = text(vSet, 540, 860, 'VS', 120, RED, 'middle', { 'font-weight': 900 });
const vGlobe = sticker(vSet, 'globe', 560, 680, .5);

// ---------------------------------------------------------------- fee: two stick men, ₹0 each, money goes into the film
titleBar(fSet, 540, 296, 'അപ്പോൾ ലാലേട്ടനോ?', '₹0 മുൻകൂർ', { bigSize: 110, gap: 120 });
const fML = stickman(fSet, 'mohanlal', 250, 1160, { name: 'MOHANLAL' });
const fPR = stickman(fSet, 'prithviraj', 830, 1160, { name: 'PRITHVIRAJ' });
const fZ1 = pill(fSet, 250, 930, '₹0', { size: 56, bg: RED, fg: '#FFFFFF' }), fZ2 = pill(fSet, 830, 930, '₹0', { size: 56, bg: RED, fg: '#FFFFFF' });
const fCam = sticker(fSet, 'camera', 540, 820, .9);
const fCamP = pill(fSet, 540, 960, 'സിനിമയ്ക്ക് തന്നെ', { size: 34, bg: C.navy, fg: '#FFFFFF' });
const fShare = pill(fSet, 540, 1330, 'പകരം: ലാഭത്തിൽ ഒരു പങ്ക്', { size: 48, bg: C.lime, fg: C.ink });
const fCoins = []; for (let k = 0; k < 10; k++) { const g = el('g', {}, fSet); el('circle', { r: 18, fill: 'url(#coinGold)', stroke: '#8E6414', 'stroke-width': 2 }, g); text(g, 0, 1, '₹', 18, '#6E4E10', 'middle', { 'font-weight': 900 }); fCoins.push({ g, from: k % 2 ? 830 : 250, u: 0 }); }
grad('radialGradient', 'coinGold', { cx: .35, cy: .35, r: .8 }, [[0, '#FFF1B8'], [.5, '#E8B53A'], [1, '#A8771A']]);

// ---------------------------------------------------------------- payoff card: budget, then the unknown profit above it
text(pSet, 540, 350, 'ലാലേട്ടന്റെ ശമ്പളം ഇവിടെ', 50, '#FFFFFF', 'middle');
const pBud = el('g', {}, pSet); el('rect', { x: 330, y: 880, width: 420, height: 380, rx: 20, fill: '#8F98C8' }, pBud);
el('rect', { x: 330, y: 880, width: 420, height: 64, fill: '#B8BEDD', opacity: .7 }, pBud);
for (let k = 0; k < 9; k++) el('line', { x1: 330 + k * 50, y1: 944, x2: 380 + k * 50, y2: 880, stroke: '#FFFFFF', 'stroke-width': 3, opacity: .5 }, pBud);
text(pBud, 540, 1060, 'ബജറ്റ്', 52, '#FFFFFF', 'middle'); text(pBud, 540, 1140, '₹150–180 cr', 56, '#FFFFFF', 'middle', { 'font-weight': 900 });
text(pBud, 540, 1210, 'REPORTED', 22, '#E6E9F5', 'middle', { 'letter-spacing': 2 });
const pPro = el('g', {}, pSet); el('rect', { x: 330, y: 600, width: 420, height: 264, rx: 20, fill: C.lime }, pPro);
text(pPro, 540, 690, 'ലാഭം', 58, C.ink, 'middle'); text(pPro, 540, 780, '?', 96, C.ink, 'middle', { 'font-weight': 900 });
const pFace = el('g', { transform: 'translate(860 720)' }, pSet); face(pFace, 'mohanlal', 74, C.lime);
const pArrow = el('path', { d: 'M 780 720 L 760 720', stroke: C.lime, 'stroke-width': 10, 'stroke-linecap': 'round' }, pSet);
const pFace2 = el('g', { transform: 'translate(220 720)' }, pSet); face(pFace2, 'prithviraj', 74, C.lime);
const pNote = text(pSet, 540, 1300, 'PROFIT NOT PUBLISHED · THEATRE COLLECTIONS ONLY', 22, '#8F98C8', 'middle', { 'letter-spacing': 1.2 });

// ---------------------------------------------------------------- callback (the hook again)
titleBar(cSet, 540, 296, 'എമ്പുരാൻ', '₹268 കോടി', { bigSize: 120, gap: 124 });
const cMan = stickman(cSet, 'mohanlal', 290, 1160, { name: 'MOHANLAL' });
const cSlip = payslip(cSet, 735, 860);
cSlip.q.setAttribute('opacity', 0);
const cTag = pill(cSet, 540, 1420, 'ഒരു രൂപയുടെ കണക്ക് · EP 19', { size: 40, bg: C.navy, fg: '#FFFFFF' });

// ================================================================= SCENES
const CAMS = { s: 1, ox: 540, oy: 900 };
const CAMTW = [];
const clipCam = t => CAMTW.forEach(w => { const st = w.startTime(); if (st < t && st + w.duration() > t - .02) w.duration(Math.max(.03, t - .02 - st)); });
const camTo = (t, v, d, ease = 'sine.inOut') => { clipCam(t); tl.to(CAMS, Object.assign({ duration: d, ease }, v), t); CAMTW.push(tl.recent()); };
const WX = { v: 0 };
function slide(from, to, t) { sfx('whoosh', t, .8); tl.set(to, { opacity: 1 }, t); tl.fromTo(to, { x: 1080 }, { x: 0, duration: .62, ease: 'power3.inOut', immediateRender: false }, t);
  tl.to(from, { x: -1080, duration: .62, ease: 'power3.inOut' }, t); tl.set(from, { opacity: 0, x: 0 }, t + .64); tl.to(WX, { v: WX.v - 1080, duration: .62, ease: 'power3.inOut' }, t); WX.v -= 1080; }
const wAt = (si, word, from = 0) => { const ws = sentences[si].words; for (const w of ws) if (w.t >= from && w.w.includes(word)) return w.t; console.warn('word not found', si, word); return Math.max(from, sStart(si)); };
const walkIn = (man, t, dx = -420) => { tl.fromTo(man.body, { x: dx }, { x: 0, duration: .9, ease: 'power2.out', immediateRender: false }, t);
  tl.fromTo(man.body, { y: 0 }, { y: -14, duration: .15, yoyo: true, repeat: 5, ease: 'sine.inOut', immediateRender: false }, t); sfx('whoosh', t, .35); };

const scenes = {
  hook(si) {
    const big = [...hTitle.childNodes].slice(1);
    sfx('thud', .1, .7);
    tl.fromTo(hTitle.bar, { fill: C.lime }, { fill: '#FFE14D', duration: .25, yoyo: true, repeat: 1, immediateRender: false }, wAt(si, 'ഇരുന്നൂറ്റി', pS(si, 1)));
    tl.set([hSlip, hQ, hOurs], { opacity: 0 }, 0);
    tl.fromTo(hMan.body, { y: 30 }, { y: 0, duration: .45, ease: 'back.out(2)', immediateRender: false }, 0);   // a face in frame 1
    pop(hSlip, pS(si, 2) - .1, .45, 'pop');
    const t0 = wAt(si, 'പൂജ്യം', pS(si, 3)); tl.set(hSlip.q, { opacity: 0 }, t0); slam(hSlip.stamp, t0 - .05); flash(t0 + .1, .3); sfx('hit', t0 + .1, .8);
    tl.fromTo(hMan.head, { rotation: 0 }, { rotation: -8, svgOrigin: '0 0', duration: .25, yoyo: true, repeat: 1, immediateRender: false }, t0 + .2);
    pop(hQ, pS(si, 4), .4, 'pop');
    pop(hOurs, pS(si, 5), .4, null); tl.to(approx, { opacity: 1, duration: .3 }, pS(si, 5));
    camTo(0, { s: 1.04, oy: 880 }, sEnd(si));
  },
  india(si) { const t0 = sStart(si) - .2; slide(hSet, iSet, t0);
    tl.set(IR.map(r => r.g), { opacity: 0 }, 0); tl.set(iNote, { opacity: 0 }, 0);
    [[1, 'എൺപത്തിയാറ്', 2], [2, 'പത്തൊൻപത്', 3], [3, 'ബാക്കി', 4]].forEach(([j, word, ph], i) => { const t = wAt(si, word, pS(si, ph)) - .15;
      tl.set(IR[i].g, { opacity: 1 }, t); growX(IR[i].b, IX, t); pop(IR[i].st, t + .2, .4, i === 1 ? 'coin' : 'pop'); });
    tl.to(iNote, { opacity: 1, duration: .3 }, pS(si, 3) + .4);
    camTo(t0, { s: 1.03, oy: 840 }, sEnd(si) - t0); },
  vs(si) { const t0 = sStart(si) - .2; slide(iSet, vSet, t0);
    tl.set([vOut, vUae, vUaeP, vOutV, vOutL, vGlobe, vVs], { opacity: 0 }, 0);
    tl.set([vInd, vIndV, vIndL], { opacity: 0 }, 0); tl.set([vInd, vIndV, vIndL], { opacity: 1 }, t0 + .3); growY(vInd, VB, t0 + .3);
    sfx('heartbeat', t0 + .3, .45);
    const t1 = wAt(si, 'നൂറ്റിനാൽപ്പത്തിരണ്ട്', pS(si, 1)) - .2; tl.set([vOut, vOutL], { opacity: 1 }, t1); growY(vOut, VB, t1, 1.0); pop(vOutV, t1 + .7, .45, 'chime'); pop(vGlobe, t1 + .4, .4, null);
    slam(vVs, pS(si, 2) - .05);
    const t3 = wAt(si, 'അമ്പത്തിനാല്', pS(si, 3)) - .3; tl.set(vUae, { opacity: 1 }, t3); growY(vUae, VB, t3, .6); pop(vUaeP, t3 + .4, .4, 'pop');
    camTo(t0, { s: 1.04, oy: 900 }, sEnd(si) - t0); },
  fee(si) { const t0 = sStart(si) - .2; slide(vSet, fSet, t0);
    tl.set([fZ1, fZ2, fCam, fCamP, fShare], { opacity: 0 }, 0);
    walkIn(fML, t0 + .3, -400); walkIn(fPR, t0 + .45, 400);
    const t1 = wAt(si, 'വാങ്ങിയില്ല', pS(si, 1)) - .2; pop(fZ1, t1, .4, 'pop'); pop(fZ2, t1 + .15, .4, 'pop');
    const t2 = pS(si, 2); pop(fCam, t2 - .1, .45, 'pop'); pop(fCamP, t2 + .3, .4, null);
    fCoins.forEach((c, k) => { tl.set(c.g, { opacity: 0 }, 0); tl.set(c.g, { opacity: 1 }, t2 + k * .1); tl.fromTo(c, { u: 0 }, { u: 1, duration: .7, ease: 'power2.in', immediateRender: false }, t2 + k * .1); tl.set(c.g, { opacity: 0 }, t2 + k * .1 + .72); sfx('coin', t2 + k * .1 + .65, .2); });
    pop(fShare, pS(si, 3), .45, 'chime');
    camTo(t0, { s: 1.03, oy: 900 }, sEnd(si) - t0); },
  payoff(si) { const t0 = sStart(si) - .2; slide(fSet, pSet, t0);
    tl.set([pBud, pPro, pFace, pFace2, pArrow, pNote], { opacity: 0 }, 0);
    tl.set(pBud, { opacity: 1 }, t0 + .4); growY(pBud, 1260, t0 + .4, .8);
    const t1 = pS(si, 1); tl.set(pPro, { opacity: 1 }, t1); growY(pPro, 864, t1, .6); sfx('shimmer', t1 + .3, .5);
    pop(pFace, wAt(si, 'ലാലേട്ടന്റെ', t1), .45, 'pop'); pop(pFace2, wAt(si, 'ലാലേട്ടന്റെ', t1) + .2, .45, null);
    tl.to(pNote, { opacity: 1, duration: .3 }, t1 + .8);
    camTo(t0, { s: 1.02, oy: 820 }, sEnd(si) - t0); },
  callback(si) { const t0 = sStart(si) - .2; slide(pSet, cSet, t0); tl.to(approx, { opacity: 0, duration: .2 }, t0);
    tl.set([cSlip.stamp, cTag], { opacity: 0 }, 0);
    const t1 = wAt(si, 'പൂജ്യം', pS(si, 1)); slam(cSlip.stamp, t1 - .05); sfx('hit', t1 + .1, .6);
    pop(cTag, pE(si, 1) + .3, .4, null);
    camTo(t0, { s: 1.05 }, DUR - t0); }
};
// render hooks used by the shared tail
function drawTicket(t) {}
function moneyAt(t) { for (const k in DL) DL[k].el.textContent = DL[k].fmt(DL[k].v); }
function counters(t) { GROW.forEach(w => { const u = Math.max(.0001, w.u); w.g.setAttribute('transform', w.axis === 'x' ? `translate(${(w.o * (1 - u)).toFixed(2)} 0) scale(${u.toFixed(4)} 1)` : `translate(0 ${(w.o * (1 - u)).toFixed(2)}) scale(1 ${u.toFixed(4)})`); }); fCoins.forEach(c => { if (c.u <= 0) return; const u = c.u, sx = c.from, sy = 930, tx = 540, ty = 820, cx = (sx + tx) / 2, cy = 640;
  const x = (1 - u) * (1 - u) * sx + 2 * u * (1 - u) * cx + u * u * tx, y = (1 - u) * (1 - u) * sy + 2 * u * (1 - u) * cy + u * u * ty;
  c.g.setAttribute('transform', `translate(${x.toFixed(1)} ${y.toFixed(1)}) scale(${(1 - .4 * u).toFixed(3)})`); }); }
