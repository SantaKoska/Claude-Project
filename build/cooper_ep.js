// ================================================================= D.B. COOPER (story reel): the $18 ticket, the $200,000 jump, the 1980 cash, the name that was a mistake
// facts + sources: growth/cooper_script.md. Photos load from assets/cooper/<key>.jpg when listed in assets/cooper/credits_short.json (sketch, loki, cash); otherwise a labelled placeholder.
const D = $('defs');
const grad = (tag, id, at, stops) => { el(tag, Object.assign({ id }, at), D).innerHTML = stops.map(([o, c, op]) => `<stop offset="${o}" stop-color="${c}"${op != null ? ` stop-opacity="${op}"` : ''}/>`).join(''); };
grad('linearGradient', 'night', { x1: 0, y1: 0, x2: 0, y2: 1 }, [[0, '#0A1230'], [.55, '#1B2C5E'], [1, '#3B4C7E']]);
grad('linearGradient', 'dusk', { x1: 0, y1: 0, x2: 0, y2: 1 }, [[0, '#6FA8DC'], [.6, '#F3C9A0'], [1, '#F7E3C8']]);
grad('linearGradient', 'fuse', { x1: 0, y1: 0, x2: 0, y2: 1 }, [[0, '#FFFFFF'], [.45, '#EEF1F5'], [.8, '#C7CED8'], [1, '#9AA4B2']]);
grad('linearGradient', 'finG', { x1: 0, y1: 0, x2: 1, y2: 0 }, [[0, '#1B2350'], [1, '#2E3C82']]);
grad('linearGradient', 'engG', { x1: 0, y1: 0, x2: 0, y2: 1 }, [[0, '#F4F6F8'], [.5, '#B9C0C8'], [1, '#7E8892']]);
grad('radialGradient', 'moonG', { cx: .5, cy: .5, r: .5 }, [[0, '#FFF8E0', .9], [.35, '#FFF1C2', .35], [1, '#FFF1C2', 0]]);
grad('linearGradient', 'sand', { x1: 0, y1: 0, x2: 0, y2: 1 }, [[0, '#E8D2A4'], [1, '#C9AE7A']]);
grad('linearGradient', 'river', { x1: 0, y1: 0, x2: 0, y2: 1 }, [[0, '#4C7FA8'], [1, '#2D5A80']]);
grad('linearGradient', 'bill', { x1: 0, y1: 0, x2: 1, y2: 1 }, [[0, '#DDE8D0'], [.5, '#C3D6B0'], [1, '#A9BF94']]);
grad('linearGradient', 'paper', { x1: 0, y1: 0, x2: 0, y2: 1 }, [[0, '#FFFDF6'], [1, '#EFE9DA']]);
grad('linearGradient', 'canopy', { x1: 0, y1: 0, x2: 1, y2: 0 }, [[0, '#C8F53A'], [.5, '#F4FFD0'], [1, '#9CC92A']]);
const PH = n => 'assets/cooper/' + n + '.jpg';
const CR = JSON.parse(document.getElementById('credits').textContent);
const RED = '#E5383B';
const INK = '#14182B';

// ---------------------------------------------------------------- the sky (replaces the tile wall)
$('bg').style.display = 'none';
const camG = $('cam');
const sky = el('g', {}, null); camG.insertBefore(sky, camG.firstChild);
const skyDusk = el('rect', { x: -300, y: -300, width: 1680, height: 2520, fill: 'url(#dusk)' }, sky);
const skyNight = el('rect', { x: -300, y: -300, width: 1680, height: 2520, fill: 'url(#night)', opacity: 0 }, sky);
const stars = el('g', { opacity: 0 }, sky);
for (let k = 0; k < 120; k++) { const x = (k * 197) % 1480 - 200, y = (k * 389) % 1500 - 100, r = .8 + (k % 5) * .45; el('circle', { cx: x, cy: y, r, fill: '#FFFFFF', opacity: .35 + (k % 7) * .09 }, stars); }
const moon = el('g', { transform: 'translate(860 640)', opacity: 0 }, sky); el('circle', { r: 220, fill: 'url(#moonG)' }, moon); el('circle', { r: 62, fill: '#FFF6DA' }, moon); el('circle', { cx: -18, cy: -12, r: 12, fill: '#EDE0B8' }, moon); el('circle', { cx: 20, cy: 18, r: 8, fill: '#EDE0B8' }, moon);
const cloudsFar = el('g', {}, sky), cloudsNear = el('g', {}, sky);
const cloud = (g, x, y, s, op, col) => { const c = el('g', { transform: `translate(${x} ${y}) scale(${s})`, opacity: op, filter: 'url(#blur6)' }, g);
  [[0, 0, 160, 50], [-110, 14, 110, 38], [120, 18, 120, 36], [40, -34, 100, 44]].forEach(([cx, cy, rx, ry]) => el('ellipse', { cx, cy, rx, ry, fill: col }, c)); return c; };
const CLD = [];
for (let k = 0; k < 6; k++) CLD.push({ g: cloud(cloudsFar, (k * 330) % 1500 - 200, 300 + (k * 211) % 1100, .8 + (k % 3) * .2, .55, '#FFFFFF'), x: (k * 330) % 1500 - 200, y: 300 + (k * 211) % 1100, s: .8 + (k % 3) * .2, sp: 18 + k * 3 });
for (let k = 0; k < 4; k++) CLD.push({ g: cloud(cloudsNear, (k * 470) % 1500 - 100, 1250 + (k * 137) % 350, 1.4, .8, '#FFFFFF'), x: (k * 470) % 1500 - 100, y: 1250 + (k * 137) % 350, s: 1.4, sp: 60 + k * 8 });
const forest = el('g', { opacity: 0 }, sky);   // dark tree line far below for the jump
el('rect', { x: -300, y: 1640, width: 1680, height: 600, fill: '#070B1C' }, forest);
for (let k = 0; k < 70; k++) { const x = -260 + k * 24, h = 60 + (k * 53) % 70; el('path', { d: `M ${x - 18} 1650 L ${x} ${1650 - h} L ${x + 18} 1650 Z`, fill: '#070B1C' }, forest); }
const SKY = { night: 0, drift: 1 };

// ---------------------------------------------------------------- the 727 (side view, flying right; generic livery, no airline marks)
function plane(parent) {
  const g = el('g', {}, parent);
  el('ellipse', { cx: 0, cy: 150, rx: 380, ry: 22, fill: '#000', opacity: .12, filter: 'url(#blur14)' }, g);
  const wingFar = el('path', { d: 'M 40 6 L -150 -70 L -100 -70 L 120 4 Z', fill: '#AEB6C1' }, g);
  // tail fin (T-tail) + centre engine intake
  el('path', { d: 'M -280 -36 L -392 -250 L -330 -250 L -200 -36 Z', fill: 'url(#finG)' }, g);
  el('path', { d: 'M -430 -258 L -300 -258 Q -292 -250 -300 -242 L -430 -242 Z', fill: '#2E3C82' }, g);
  el('rect', { x: -282, y: -78, width: 110, height: 40, rx: 20, fill: 'url(#engG)', stroke: '#7E8892', 'stroke-width': 2 }, g);
  // fuselage
  el('path', { d: 'M -420 -6 C -420 -30 -400 -40 -360 -40 L 330 -40 C 392 -40 432 -18 444 6 C 432 28 400 40 340 40 L -330 40 C -385 40 -415 22 -420 -6 Z', fill: 'url(#fuse)', stroke: '#8E98A6', 'stroke-width': 2 }, g);
  el('rect', { x: -400, y: 6, width: 790, height: 9, fill: '#1B2350' }, g); el('rect', { x: -400, y: 18, width: 790, height: 4, fill: RED }, g);
  for (let x = -300; x <= 300; x += 26) el('rect', { x, y: -18, width: 13, height: 15, rx: 6, fill: '#2A3450' }, g);
  el('path', { d: 'M 372 -26 C 400 -24 420 -12 428 -2 L 380 -2 Z', fill: '#2A3450' }, g);   // cockpit glass
  el('rect', { x: 300, y: -30, width: 22, height: 50, rx: 4, fill: 'none', stroke: '#9AA4B2', 'stroke-width': 2 }, g);  // front door
  // side engine pods on the rear fuselage
  el('rect', { x: -310, y: -70, width: 140, height: 44, rx: 22, fill: 'url(#engG)', stroke: '#7E8892', 'stroke-width': 2 }, g);
  el('ellipse', { cx: -172, cy: -48, rx: 8, ry: 20, fill: '#3A4150' }, g);
  // near wing
  el('path', { d: 'M 90 22 L -110 150 L -48 150 L 150 26 Z', fill: '#C7CED8', stroke: '#8E98A6', 'stroke-width': 2 }, g);
  // aft airstair (hinged under the tail; rotates down)
  const stairW = el('g', { transform: 'translate(-300 38)' }, g); const stair = el('g', {}, stairW);
  el('rect', { x: -110, y: -6, width: 110, height: 14, rx: 3, fill: '#5A6476' }, stair);
  for (let k = 0; k < 6; k++) el('rect', { x: -104 + k * 18, y: -4, width: 10, height: 10, fill: '#8E98A6' }, stair);
  return { g, stair };
}

// ---------------------------------------------------------------- the jumper (canopy opens)
function jumper(parent) { const g = el('g', {}, parent);
  const can = el('g', { opacity: 0 }, g);
  el('path', { d: 'M -70 -120 Q 0 -190 70 -120 Q 35 -132 0 -128 Q -35 -132 -70 -120 Z', fill: 'url(#canopy)', stroke: '#6E8A1E', 'stroke-width': 2 }, can);
  [-66, -30, 30, 66].forEach(x => el('line', { x1: x, y1: -122, x2: 0, y2: -26, stroke: '#DDE3EA', 'stroke-width': 1.5 }, can));
  const man = el('g', {}, g);
  el('circle', { cx: 0, cy: -20, r: 9, fill: '#11141E' }, man); el('rect', { x: -8, y: -12, width: 16, height: 30, rx: 6, fill: '#11141E' }, man);
  el('rect', { x: 6, y: -6, width: 14, height: 18, rx: 3, fill: '#2B2F3C' }, man);   // the money bag strapped on
  el('path', { d: 'M -6 16 L -12 38 M 6 16 L 12 38 M -8 -6 L -22 6 M 8 -6 L 22 -12', stroke: '#11141E', 'stroke-width': 5, 'stroke-linecap': 'round' }, man);
  return { g, can, man }; }

// ---------------------------------------------------------------- a photo frame: owner's photo when listed, else a labelled placeholder
function frame(parent, x, y, w, h, key, label, rot = 0) { const W0 = el('g', {}, parent); const g = el('g', { transform: `translate(${x} ${y}) rotate(${rot})` }, W0);
  el('rect', { x: -w / 2 - 14, y: -h / 2 - 14, width: w + 28, height: h + 28 + 44, rx: 10, fill: '#FFFFFF', filter: 'url(#shadow)' }, g);
  const id = 'fr' + key + Math.random().toString(36).slice(2, 6); el('clipPath', { id }, D).innerHTML = `<rect x="${-w / 2}" y="${-h / 2}" width="${w}" height="${h}" rx="4"/>`;
  if (CR[key]) el('image', { href: PH(key), x: -w / 2, y: -h / 2, width: w, height: h, preserveAspectRatio: 'xMidYMid slice', 'clip-path': `url(#${id})` }, g);
  else { el('rect', { x: -w / 2, y: -h / 2, width: w, height: h, rx: 4, fill: '#DDE1E7' }, g); text(g, 0, 0, label, 30, '#7A8292', 'middle', { 'letter-spacing': 2 }); }
  fitW(text(g, 0, h / 2 + 36, CR[key] ? CR[key] : 'PHOTO', 17, '#7A8292', 'middle', { 'letter-spacing': 1.2 }), w - 20);
  return W0; }

// ================================================================= SETS
const SETS2 = $('sets');
const world = el('g', {}, SETS2);       // plane + jumper live here (under the cards)
const P = plane(world); const PL = { x: 540, y: 1000, s: .95, r: 0 }; const ST = { a: 0 };
const J = jumper(world); const JP = { x: 0, y: 0, o: 0, c: 0 };

// hook: the ticket
const hSet = el('g', {}, SETS2);
const tkW = el('g', {}, hSet); const tk = el('g', { transform: 'translate(540 880) rotate(-3)' }, tkW);
el('rect', { x: -390, y: -170, width: 780, height: 340, rx: 26, fill: '#FFFFFF', filter: 'url(#shadow)' }, tk);
el('rect', { x: -390, y: -170, width: 780, height: 70, rx: 26, fill: '#1B2350' }, tk); el('rect', { x: -390, y: -126, width: 780, height: 26, fill: '#1B2350' }, tk);
text(tk, -350, -135, 'BOARDING PASS · 24 NOV 1971', 26, '#FFFFFF', 'start', { 'letter-spacing': 2 });
text(tk, -350, -40, 'PORTLAND', 50, INK, 'start', { 'font-weight': 900 }); text(tk, 340, -40, 'SEATTLE', 50, INK, 'end', { 'font-weight': 900 });
el('path', { d: 'M -40 -40 L 40 -40 M 22 -54 L 42 -40 L 22 -26', stroke: '#7A8292', 'stroke-width': 5, fill: 'none', 'stroke-linecap': 'round' }, tk);
text(tk, -350, 40, 'PASSENGER', 20, '#7A8292', 'start', { 'letter-spacing': 2 }); text(tk, -350, 82, 'DAN COOPER', 42, INK, 'start', { 'font-weight': 900 });
el('line', { x1: 150, x2: 150, y1: -10, y2: 150, stroke: '#C9CED6', 'stroke-width': 3, 'stroke-dasharray': '8 8' }, tk);
text(tk, 270, 40, 'FARE', 20, '#7A8292', 'middle', { 'letter-spacing': 2 }); text(tk, 270, 90, '$18.52', 50, INK, 'middle', { 'font-weight': 900 });
const hT1 = el('g', {}, $('front')); titleBar(hT1, 540, 296, 'ഒരു വിമാന ടിക്കറ്റ്', '$18', { bigSize: 140, gap: 132 });
const hT2 = front(); titleBar(hT2, 540, 296, 'ഇറങ്ങിയത് ആകാശത്ത്', '$200,000', { bigSize: 130, gap: 128 });
const lokiW = el('g', {}, SETS2); const lokiF = frame(lokiW, 540, 900, 680, 460, 'loki', 'LOKI · 2021', -2);
const lokiP = pill(lokiW, 540, 1290, 'മാർവൽ: അത് ലോകി', { size: 50, bg: '#2E7D4F', fg: '#FFFFFF' });
const whoW = el('g', {}, SETS2); const whoF = frame(whoW, 540, 900, 480, 580, 'sketch', 'FBI SKETCH', 2);
const whoQ = text(whoW, 800, 680, '?', 260, RED, 'middle', { 'font-weight': 900 });
const whoP = pill(whoW, 540, 1340, '55 വർഷം · ഇന്നും അജ്ഞാതൻ', { size: 46, bg: C.lime, fg: INK });

// note: 1971, the note
const nSet = el('g', { opacity: 0 }, SETS2);
titleBar(nSet, 540, 296, 'നവംബർ 24, 1971', 'USA', { bigSize: 120, gap: 128 });
const nFace = frame(nSet, 290, 880, 320, 380, 'sketch', 'FBI SKETCH', -3);
const nName = pill(nSet, 290, 1150, 'DAN COOPER', { size: 36, bg: '#1B2350', fg: '#FFFFFF' });
const note = el('g', {}, nSet); const noteI = el('g', { transform: 'translate(730 900) rotate(4)' }, note);
el('rect', { x: -200, y: -150, width: 400, height: 300, rx: 6, fill: 'url(#paper)', filter: 'url(#shadow)' }, noteI);
for (let k = 0; k < 6; k++) el('line', { x1: -180, x2: 180, y1: -100 + k * 44, y2: -100 + k * 44, stroke: '#C9D6E8', 'stroke-width': 2 }, noteI);
const nTxt = el('g', {}, noteI);
text(nTxt, 0, -60, 'I HAVE A BOMB', 40, INK, 'middle', { 'font-family': 'Inter', 'font-weight': 800, transform: 'skewX(-8)' });
text(nTxt, 0, -10, 'IN MY BRIEFCASE', 36, INK, 'middle', { 'font-family': 'Inter', 'font-weight': 800, transform: 'skewX(-8)' });
const nPill = pill(nSet, 730, 1150, 'ഒരു കുറിപ്പ്', { size: 34, bg: '#FFFFFF', fg: INK });
const nQuote = pill(nSet, 540, 1320, 'എന്റെ ബ്രീഫ്കേസിൽ ബോംബുണ്ട്', { size: 46, bg: RED, fg: '#FFFFFF' });

// jump: the demand, then the night
const dSet = el('g', { opacity: 0 }, SETS2);
titleBar(dSet, 540, 296, 'ആവശ്യം', '$200,000', { bigSize: 130, gap: 120 });
const cash = el('g', { transform: 'translate(320 940)' }, dSet);
const BND = [];
for (let r = 0; r < 4; r++) for (let c = 0; c < 3; c++) { const b = el('g', { transform: `translate(${(c - 1) * 30 + r * 6} ${-r * 44})` }, cash);
  el('rect', { x: -130, y: -22, width: 260, height: 44, rx: 4, fill: 'url(#bill)', stroke: '#6E8A5E', 'stroke-width': 2 }, b); el('rect', { x: -16, y: -22, width: 32, height: 44, fill: '#F4F1E6' }, b); BND.push(b); }
const chutes = el('g', { transform: 'translate(760 880)' }, dSet); const CH = [];
for (let k = 0; k < 4; k++) { const g = el('g', { transform: `translate(${(k % 2) * 180 - 90} ${Math.floor(k / 2) * 190 - 90})` }, chutes);
  el('path', { d: 'M -70 0 Q 0 -90 70 0 Q 35 -12 0 -8 Q -35 -12 -70 0 Z', fill: 'url(#canopy)', stroke: '#6E8A1E', 'stroke-width': 2 }, g);
  [-66, -22, 22, 66].forEach(x => el('line', { x1: x, y1: -2, x2: 0, y2: 70, stroke: '#9AA4B2', 'stroke-width': 2 }, g)); el('rect', { x: -14, y: 64, width: 28, height: 24, rx: 5, fill: '#3A4150' }, g); CH.push(g); }
const dL1 = pill(dSet, 320, 1200, '2 ലക്ഷം ഡോളർ', { size: 40, bg: '#1B2350', fg: C.lime });
const dL2 = pill(dSet, 760, 1200, '4 പാരച്യൂട്ട്', { size: 40, bg: '#1B2350', fg: C.lime });
const dOk = pill(dSet, 540, 1330, '✓ എല്ലാം കിട്ടി', { size: 50, bg: '#2E9E5B', fg: '#FFFFFF' });
const jT = front(); titleBar(jT, 540, 296, 'രാത്രി · പിന്നിലെ പടികൾ', 'ചാടി', { bigSize: 130, gap: 128, barFill: '#C8F53A' }); jT.firstChild.firstChild.setAttribute('fill', '#FFFFFF');
const jNever = pill($('front'), 540, 560, 'NEVER FOUND', { size: 44, bg: RED, fg: '#FFFFFF', ls: 3 });

// money: 1980, the river bank
const mSet = el('g', { opacity: 0 }, SETS2);
titleBar(mSet, 540, 296, '9 വർഷം കഴിഞ്ഞ് · 1980', '$5,800', { bigSize: 130, gap: 128 });
const bank = el('g', {}, mSet);
el('rect', { x: -300, y: 1180, width: 1680, height: 240, fill: 'url(#river)' }, bank);
for (let k = 0; k < 8; k++) el('path', { d: `M ${-200 + k * 190} ${1240 + (k % 3) * 40} q 40 -12 80 0`, stroke: '#9CC3E0', 'stroke-width': 4, fill: 'none', opacity: .6 }, bank);
el('path', { d: 'M -300 1060 Q 300 1020 1380 1080 L 1380 1200 L -300 1200 Z', fill: 'url(#sand)' }, bank);
const mF = frame(mSet, 540, 780, 660, 420, 'cash', '1980 · RANSOM BILLS', -2);
const BILLS = []; for (let k = 0; k < 5; k++) { const bw = el('g', {}, mSet); const b = el('g', { transform: `translate(${340 + k * 100} ${1110 + (k % 2) * 16}) rotate(${(k * 23) % 40 - 20})` }, bw);
  el('rect', { x: -60, y: -26, width: 120, height: 52, rx: 3, fill: 'url(#bill)', stroke: '#6E8A5E', 'stroke-width': 2 }, b); el('circle', { r: 14, fill: '#F4F1E6' }, b); BILLS.push(bw); }
const mKid = pill(mSet, 300, 1300, '8 വയസ്സുകാരൻ', { size: 38, bg: '#FFFFFF', fg: INK });
const mMatch = pill(mSet, 740, 1300, 'SERIAL NUMBERS ✓', { size: 34, bg: '#2E9E5B', fg: '#FFFFFF' });

// name: D.B. was a reporter's mistake
const nmSet = el('g', { opacity: 0 }, SETS2);
titleBar(nmSet, 540, 296, 'ഒരു കൗതുകം', 'പേര് പോലും തെറ്റ്', { bigSize: 100, gap: 118 });
const nmCard = el('g', { transform: 'translate(540 860)' }, nmSet);
el('rect', { x: -430, y: -150, width: 860, height: 300, rx: 30, fill: 'url(#navyCard)', filter: 'url(#shadow)' }, nmCard);
const nmDB = text(nmCard, -140, 0, 'D.B.', 100, '#FFFFFF', 'end', { 'font-weight': 900 });
text(nmCard, -100, 0, 'COOPER', 100, '#FFFFFF', 'start', { 'font-weight': 900 });
const nmStrike = el('line', { x1: -390, x2: -130, y1: 4, y2: 4, stroke: RED, 'stroke-width': 18, 'stroke-linecap': 'round' }, nmCard);
const nmDan = pill(nmSet, 275, 1110, 'DAN', { size: 90, bg: C.lime, fg: INK });
const nmWhy = pill(nmSet, 540, 1290, 'റിപ്പോർട്ടറുടെ തെറ്റ്', { size: 48, bg: RED, fg: '#FFFFFF' });

// end: FBI 2016, Marvel vs real
const eSet = el('g', { opacity: 0 }, SETS2);
const folder = el('g', { transform: 'translate(540 880) rotate(-2)' }, eSet);
el('path', { d: 'M -380 -230 L -120 -230 L -90 -200 L 380 -200 L 380 240 L -380 240 Z', fill: '#E9C98A', filter: 'url(#shadow)' }, folder);
text(folder, -340, -150, 'FBI · NORJAK', 44, '#6B4E1E', 'start', { 'font-weight': 900, 'letter-spacing': 2 });
text(folder, -340, -90, 'NORTHWEST ORIENT 305 · 1971', 28, '#6B4E1E', 'start', { 'letter-spacing': 1.5 });
const stamp = el('g', { transform: 'translate(0 60) rotate(-10)' }, folder);
el('rect', { x: -300, y: -80, width: 600, height: 160, rx: 14, fill: 'none', stroke: RED, 'stroke-width': 10 }, stamp);
text(stamp, 0, -18, 'CASE CLOSED', 80, RED, 'middle', { 'font-weight': 900 }); text(stamp, 0, 50, 'JULY 2016', 36, RED, 'middle', { 'font-weight': 900, 'letter-spacing': 4 });
const eT = front(); titleBar(eT, 540, 296, '2016', 'അന്വേഷണം നിർത്തി', { bigSize: 100, gap: 118 });
const vsSet = el('g', { opacity: 0 }, SETS2);
titleBar(vsSet, 540, 296, 'D.B. COOPER', 'ആരായിരുന്നു?', { bigSize: 110, gap: 124 }).firstChild.setAttribute('fill', '#FFFFFF');
const vM = el('g', { transform: 'translate(290 900)' }, vsSet); el('rect', { x: -220, y: -200, width: 440, height: 400, rx: 30, fill: '#2E7D4F', filter: 'url(#shadow)' }, vM);
text(vM, 0, -110, 'MARVEL', 40, '#CFE8D8', 'middle', { 'letter-spacing': 4 }); text(vM, 0, 20, 'ലോകി', 110, '#FFFFFF', 'middle', { 'font-family': 'Anek' });
const vR = el('g', { transform: 'translate(790 900)' }, vsSet); el('rect', { x: -220, y: -200, width: 440, height: 400, rx: 30, fill: 'url(#navyCard)', filter: 'url(#shadow)' }, vR);
text(vR, 0, -110, 'REAL', 40, '#8F98C8', 'middle', { 'letter-spacing': 4 }); text(vR, 0, 30, '?', 220, C.lime, 'middle', { 'font-weight': 900 });
const vTag = pill(vsSet, 540, 1280, 'ഇന്നും ആകാശത്ത്', { size: 50, bg: C.lime, fg: INK });

// ================================================================= SCENES
function front() { const g = el('g', {}, $('front')); tl.set(g, { opacity: 0 }, 0); return g; }
const CAMS = { s: 1, ox: 540, oy: 900 };
const CAMTW = [];
const clipCam = t => CAMTW.forEach(w => { const st = w.startTime(); if (st < t && st + w.duration() > t - .02) w.duration(Math.max(.03, t - .02 - st)); });
const camTo = (t, v, d, ease = 'sine.inOut') => { clipCam(t); tl.to(CAMS, Object.assign({ duration: d, ease }, v), t); CAMTW.push(tl.recent()); };
const WX = { v: 0 };
function slide(from, to, t) { sfx('whoosh', t, .8); tl.set(to, { opacity: 1 }, t); tl.fromTo(to, { x: 1080 }, { x: 0, duration: .62, ease: 'power3.inOut', immediateRender: false }, t);
  tl.to(from, { x: -1080, duration: .62, ease: 'power3.inOut' }, t); tl.set(from, { opacity: 0, x: 0 }, t + .64); }
const wAt = (si, word, from = 0) => { const ws = sentences[si].words; for (const w of ws) if (w.t >= from && w.w.includes(word)) return w.t; console.warn('word not found', si, word); return Math.max(from, sStart(si)); };
const titleIn = (g, t) => { tl.to(g, { opacity: 1, duration: .25 }, t); };
const titleOut = (g, t) => { tl.to(g, { opacity: 0, duration: .25 }, t); };
tl.set([P.g], { opacity: 0 }, 0);

const scenes = {
  hook(si) {
    // 0 s: the ticket and "$18" are on screen from frame 0
    sfx('thud', .05, .7);
    tl.fromTo(tkW, { scale: 1.08, transformOrigin: '50% 50%' }, { scale: 1, duration: .8, ease: 'power3.out', immediateRender: false }, 0);
    const t1 = pS(si, 1) - .1;
    titleOut(hT1, t1); titleIn(hT2, t1 + .05); flash(wAt(si, 'ലക്ഷം', t1) - .1, .3); sfx('thud', wAt(si, 'ലക്ഷം', t1), .7);
    tl.to(tkW, { y: 500, rotation: 12, opacity: 0, duration: .5, ease: 'power2.in' }, t1);
    tl.set(P.g, { opacity: 1 }, t1); const hFly = 4.2; tl.set(PL, { y: 1050, s: .95 }, t1); tl.fromTo(PL, { x: -500 }, { x: 1300, duration: hFly, ease: 'none', immediateRender: false }, t1); sfx('whoosh', t1 + .2, .6);
    tl.to(ST, { a: 32, duration: .5 }, t1 + .6);
    const tj = t1 + 2.7; tl.set(JP, { o: 1 }, tj); const hx = -500 + 1800 * (tj - t1) / hFly - 382; tl.fromTo(JP, { x: hx, y: 1100 }, { x: hx + 60, y: 1460, duration: 1.6, ease: 'power1.in', immediateRender: false }, tj); tl.to(JP, { c: 1, duration: .4 }, tj + .5); sfx('hiss', tj, .3);
    const t2 = pS(si, 2) - .1; titleOut(hT2, t2); tl.set(lokiW, { opacity: 0 }, 0); tl.to(P.g, { opacity: 0, duration: .3 }, t2); tl.to(JP, { o: 0, duration: .3 }, t2);
    tl.to(lokiW, { opacity: 1, duration: .3 }, t2); tl.fromTo(lokiF, { scale: .9, transformOrigin: '50% 50%' }, { scale: 1, duration: .5, ease: 'back.out(1.6)', immediateRender: false }, t2); sfx('shutter', t2, .4);
    tl.set(lokiP, { opacity: 0 }, 0); pop(lokiP, wAt(si, 'ലോകി', t2) - .1, .4, 'pop');
    const t3 = pS(si, 3) - .1; tl.set(whoW, { opacity: 0 }, 0); tl.to(lokiW, { opacity: 0, duration: .25 }, t3);
    tl.to(whoW, { opacity: 1, duration: .3 }, t3); sfx('sting', t3, .5); tl.set(whoQ, { opacity: 0 }, 0); slam(whoQ, t3 + .3);
    tl.set(whoP, { opacity: 0 }, 0); pop(whoP, pS(si, 4), .4, 'pop');
    tl.to(whoW, { opacity: 0, duration: .3 }, sEnd(si) - .25);
    camTo(0, { s: 1.04, oy: 900 }, sEnd(si)); },
  note(si) { const t0 = sStart(si) - .15;
    tl.to(nSet, { opacity: 1, duration: .35 }, t0); sfx('whoosh', t0, .5);
    tl.set([nName, note, nPill, nQuote], { opacity: 0 }, 0);
    tl.fromTo(nFace, { x: -60, opacity: 0 }, { x: 0, opacity: 1, duration: .5, ease: 'power3.out', immediateRender: false }, pS(si, 1) - .1); pop(nName, wAt(si, 'കൂപ്പർ', pS(si, 1)) - .1, .4, 'pop');
    const tn = wAt(si, 'കുറിപ്പ്', pS(si, 1)) - .3; tl.to(note, { opacity: 1, duration: .2 }, tn); tl.fromTo(note, { y: 160 }, { y: 0, duration: .6, ease: 'back.out(1.4)', immediateRender: false }, tn); sfx('shutter', tn, .3);
    tl.to(nPill, { opacity: 1, duration: .3 }, tn + .3);
    slam(nQuote, pS(si, 2)); sfx('heartbeat', pS(si, 2) + .3, .5);
    camTo(t0, { s: 1.05, oy: 860 }, sEnd(si) - t0); },
  jump(si) { const t0 = sStart(si) - .2; slide(nSet, dSet, t0);
    tl.set([dL1, dL2, dOk], { opacity: 0 }, 0); tl.set(BND, { opacity: 0 }, 0); tl.set(CH, { opacity: 0 }, 0);
    BND.forEach((b, k) => tl.to(b, { opacity: 1, duration: .15 }, t0 + .5 + k * .07)); pop(dL1, wAt(si, 'ലക്ഷം') - .1, .4, 'coin');
    CH.forEach((c, k) => pop(c, wAt(si, 'നാല്') + k * .12, .35, k ? null : 'pop')); pop(dL2, wAt(si, 'പാരച്യൂട്ട') , .4, null);
    pop(dOk, pS(si, 1) - .05, .4, 'chime');
    // the night: plane flying right, the aft stairs lower, he jumps
    const t2 = pS(si, 2) - .2; tl.to(dSet, { opacity: 0, duration: .4 }, t2);
    tl.to(SKY, { night: 1, duration: 1.0 }, t2); tl.to([stars, moon], { opacity: 1, duration: 1.0 }, t2); tl.to(forest, { opacity: 1, duration: .8 }, t2 + .4);
    titleIn(jT, t2 + .2);
    tl.set(ST, { a: 0 }, t2); tl.set(PL, { x: -560, y: 880, s: 1.1 }, t2); tl.to(P.g, { opacity: 1, duration: .3 }, t2);
    const tFly = pS(si, 4) + 1.0 - t2; tl.to(PL, { x: 1450, duration: tFly, ease: 'none' }, t2); sfx('whoosh', t2 + .3, .5);
    const tStair = wAt(si, 'പടികൾ', t2) - .3; tl.to(ST, { a: 38, duration: .9, ease: 'power2.out' }, tStair); sfx('hiss', tStair, .4);
    const tj = pS(si, 3) + .1; const jx = -560 + 2010 * (tj - t2) / tFly - 436; tl.set(JP, { o: 1, c: 0, x: jx }, tj); sfx('boom', tj, .4);
    tl.fromTo(JP, { y: 940 }, { y: 1560, x: jx + 50, duration: 2.6, ease: 'power1.in', immediateRender: false }, tj); tl.to(JP, { c: 1, duration: .4 }, tj + .9);
    tl.to(JP, { o: 0, duration: .8 }, tj + 3.0);
    titleOut(jT, pS(si, 4) - .2);
    pop(jNever, pS(si, 4) + .2, .4, null); sfx('heartbeat', pS(si, 4), .5);
    tl.to(P.g, { opacity: 0, duration: .4 }, sEnd(si) - .3); tl.to(jNever, { opacity: 0, duration: .3 }, sEnd(si) - .2);
    camTo(t0, { s: 1.03, oy: 900 }, t2 - t0); camTo(t2, { s: 1.1, oy: 1100 }, sEnd(si) - t2); },
  money(si) { const t0 = sStart(si) - .2;
    tl.to(SKY, { night: 0, duration: .8 }, t0); tl.to([stars, moon, forest], { opacity: 0, duration: .6 }, t0);
    tl.to(mSet, { opacity: 1, duration: .4 }, t0); sfx('whoosh', t0, .5);
    tl.set([mKid, mMatch], { opacity: 0 }, 0); pop(mKid, wAt(si, 'വയസ്സു') - .1, .4, 'pop');
    BILLS.forEach((b, k) => tl.fromTo(b, { opacity: 0, y: 30 }, { opacity: 1, y: 0, duration: .3, immediateRender: false }, wAt(si, 'മണലിൽ') + k * .1));
    pop(mMatch, wAt(si, 'അയ്യായിരത്തി') + .6, .4, 'chime');
    camTo(t0, { s: 1.04, oy: 880 }, sEnd(si) - t0); },
  name(si) { const t0 = sStart(si) - .2; slide(mSet, nmSet, t0);
    tl.set([nmDan, nmWhy], { opacity: 0 }, 0); tl.set(nmStrike, { attr: { x2: -390 }, opacity: 0 }, 0);
    const ts = wAt(si, 'റിപ്പോർട്ടറുടെ', pS(si, 1)) - .3; tl.set(nmStrike, { opacity: 1 }, ts); tl.to(nmStrike, { attr: { x2: -130 }, duration: .35, ease: 'power2.out' }, ts); sfx('hit', ts, .5); tl.to(nmDB, { opacity: .45, duration: .3 }, ts);
    pop(nmWhy, ts + .3, .4, null);
    pop(nmDan, wAt(si, 'ഡാൻ', pS(si, 2)) - .1, .45, 'chime');
    camTo(t0, { s: 1.04, oy: 860 }, sEnd(si) - t0); },
  end(si) { const t0 = sStart(si) - .2; slide(nmSet, eSet, t0); titleIn(eT, t0 + .3);
    tl.set(stamp, { opacity: 0 }, 0); slam(stamp, wAt(si, 'നിർത്തി') - .2);
    const t1 = pS(si, 1) - .2; titleOut(eT, t1); slide(eSet, vsSet, t1);
    tl.to(SKY, { night: 1, duration: 1.2 }, t1); tl.to([stars, moon], { opacity: 1, duration: 1.2 }, t1);
    tl.set([vM, vR, vTag], { opacity: 0 }, 0); pop(vM, t1 + .5, .45, 'pop'); pop(vR, pS(si, 2) - .1, .45, 'sting'); pop(vTag, wAt(si, 'ആകാശ', pS(si, 2)) - .1, .45, 'chime');
    tl.set(PL, { x: -560, y: 1460, s: .6 }, pS(si, 2)); tl.set(ST, { a: 0 }, pS(si, 2)); tl.to(P.g, { opacity: .9, duration: .4 }, pS(si, 2)); tl.to(PL, { x: 1600, duration: DUR - pS(si, 2) + 1.5, ease: 'none' }, pS(si, 2));
    camTo(t0, { s: 1.04 }, DUR - t0); }
};

// ---------------------------------------------------------------- per-frame drawing (called from render)
function drawTicket(t) {
  P.g.setAttribute('transform', `translate(${PL.x.toFixed(1)} ${PL.y.toFixed(1)}) scale(${PL.s})`);
  P.stair.setAttribute('transform', `rotate(${(-ST.a).toFixed(2)})`);
  const sx = PL.x - 360 * PL.s, sy = PL.y + 50 * PL.s;    // jump point under the tail
  const jy = JP.y || sy;
  J.g.setAttribute('transform', `translate(${(JP.x || sx - 40).toFixed(1)} ${jy.toFixed(1)}) scale(1.6)`); J.g.setAttribute('opacity', JP.o.toFixed(3)); J.can.setAttribute('opacity', JP.c.toFixed(3));
  skyNight.setAttribute('opacity', SKY.night.toFixed(3));
  CLD.forEach(c => { const x = ((c.x + 300 - t * c.sp) % 1700 + 1700) % 1700 - 300; c.g.setAttribute('transform', `translate(${x.toFixed(1)} ${c.y}) scale(${c.s})`); c.g.setAttribute('opacity', (.55 * (1 - .65 * SKY.night)).toFixed(3)); });
}
function moneyAt(t) {}
function counters(t) {}
