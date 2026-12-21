// ================================================================= അന്നും ഇന്നും EP1: the 1967 lottery vs today, measured in gold
const W = new GoldWorld($('gl')), ST = W.ST;
const THREE = await import('three');
const STTW = [];
const v3 = (t, o) => { t = Math.max(0, t); STTW.forEach(([w, keys]) => { const st = w.startTime(); if (st < t && st + w.duration() > t - .03 && keys.some(k => k in o)) w.duration(Math.max(.05, t - .03 - st)); }); return tl.set(ST, o, t); };
const CAMTW = [];
const c3 = (t, cam) => { t = Math.max(0, t); cam = Object.assign({ roll: 0 }, cam); CAMTW.forEach(w => { const st = w.startTime(); if (st < t && st + w.duration() > t - .03) w.duration(Math.max(.05, t - .03 - st)); }); return tl.set(ST.cam, cam, t); };
const m3 = (t, cam, d, ease = 'sine.inOut') => { const nx = CUTS.find(c => c > t + .02) ?? DUR; const dd = Math.max(.05, Math.min(d, nx - .08 - t)); tl.to(ST.cam, Object.assign({ duration: dd, ease }, cam), Math.max(0, t)); CAMTW.push(tl.recent()); return tl; };
const go3 = (t, o, d, ease = 'power2.inOut') => { tl.to(ST, Object.assign({ duration: d, ease }, o), Math.max(0, t)); STTW.push([tl.recent(), Object.keys(o)]); return tl; };
function pill(parent, cx, cy, str, size, fg = '#FFFFFF', bg = '#12161A', pad = 40) { const g = el('g', {}, parent), tx = text(g, cx, cy, str, size, fg, 'middle', { 'letter-spacing': 1 }); const w = tx.getBBox().width + pad * 2; g.insertBefore(el('rect', { x: cx - w / 2, y: cy - size * .9, width: w, height: size * 1.8, rx: size * .9, fill: bg, opacity: .94 }), tx); return g; }
function pop(e, t, d = .35) { tl.set(e, { opacity: 0, scale: .6, transformOrigin: '50% 50%' }, 0); tl.to(e, { opacity: 1, scale: 1, duration: d, ease: 'back.out(2)' }, Math.max(0, t)); sfx('pop', t, .45); }
function slam(e, t) { tl.set(e, { opacity: 0, scale: 2.4, transformOrigin: '50% 50%' }, 0); tl.to(e, { opacity: 1, scale: 1, duration: .26, ease: 'power4.out' }, Math.max(0, t)); sfx('thud', t + .18, .8); }
const overlay = si => { const g = el('g', {}, $('front')); tl.set(g, { opacity: 0 }, 0); tl.set(g, { opacity: 1 }, Math.max(0, sStart(si) - .05)); tl.set(g, { opacity: 0 }, sEnd(si) - .03); return g; };
const live = e => { for (let n = e; n && n.style; n = n.parentNode) { if (n.id === 'stage') break; if (n.style.opacity !== '' && +n.style.opacity < .01) return false; } return true; };
// the word in sentence si whose text contains sub (Malayalam-safe); fallback: sentence start + fb
const wm = (si, sub, fb = 0) => { const w = sentences[si].words; const k = w.findIndex(x => x.w.includes(sub)); return k >= 0 ? w[k].t : sStart(si) + fb; };
const fitW = (e, w) => { const bw = e.getBBox().width; if (bw > w) e.setAttribute('font-size', (+e.getAttribute('font-size') * w / bw).toFixed(1)); return e; };
const STUDIO = { riseA: 0, riseB: 0, cutB: 0, tilt: 0, swing: 0, barrel: 0, tags: 0, coins: 0, usd: 0, soldL: 0, board: 0, rate: .3, alm: 0, chart: 0, crash: 0, crack: 0, flip: 0, chipGlow: 0, sweep: 0, aperture: .00003, exposure: 1.0 };

// ---- the set: only the counter, the brass scale, the bangle tray and the bar towers
[W.boardG, W.gaugeG, W.almG, W.chipG, W.flipG].forEach(g => g.visible = false);
// a 780 g bar ("today's ₹1 crore"), stamped 780 g, for tower B and the scale's right pan
const stampTex = txt => { const c = document.createElement('canvas'); c.width = 512; c.height = 224; const x = c.getContext('2d'); x.fillStyle = '#9a9a9a'; x.fillRect(0, 0, 512, 224); x.strokeStyle = '#5a5a5a'; x.lineWidth = 8; x.strokeRect(10, 10, 492, 204); x.fillStyle = '#4a4a4a'; x.textAlign = 'center'; x.textBaseline = 'middle'; x.font = 'bold 46px Inter'; x.fillText('FINE GOLD', 256, 60); x.font = 'bold 64px Inter'; x.fillText('999.9', 256, 124); x.font = 'bold 34px Inter'; x.fillText(txt, 256, 180); return new THREE.CanvasTexture(c); };
const ST780 = W.STAMP.clone(); ST780.bumpMap = stampTex('780 g');
const bar780 = () => { const b = W.makeBar(); b.children[1].material = ST780; b.scale.set(.78, 1, .92); return b; };
const SB = bar780(); W.towers[1].g.add(SB); SB.rotation.y = -.03;
const PB = bar780(); PB.scale.multiplyScalar(.7); PB.position.set(0, 0, 0); W.pans[1].load.add(PB);
const X = { small: 0, pan: 0 };
const anchorOrig = W.anchor.bind(W);
W.anchor = name => {
  W.scene.updateMatrixWorld(true); const wp = o => o.getWorldPosition(new THREE.Vector3());
  if (name === 'tA') return wp(W.towers[0].g).add(new THREE.Vector3(0, 3 * .0262 + .012, 0));
  if (name === 'tB') return wp(W.towers[1].g).add(new THREE.Vector3(0, .0262 + .012, 0));
  return anchorOrig(name);
};
const renderOrig = W.render.bind(W);
W.render = t => { const u = Math.min(1, Math.max(0, X.small)); SB.visible = u > 0; SB.position.set(0, (1 - u * u * (3 - 2 * u)) * .18, 0); PB.visible = X.pan > .5; renderOrig(t); };

// ---- callouts that follow a 3D point
const CALL = [];
function callout(parent, name, label, t, side = 1, dy = -150, col = '#14110C') {
  const g = el('g', {}, parent); const line = el('polyline', { fill: 'none', stroke: '#14110C', 'stroke-width': 4, opacity: .9 }, g);
  const dot = el('circle', { r: 9, fill: C.accent, stroke: '#14110C', 'stroke-width': 3 }, g);
  const box = el('rect', { rx: 16, fill: col, opacity: .94 }, g); const tx = text(g, 0, 0, label, 40, '#FFFFFF', 'start', { 'letter-spacing': .5 });
  tl.set(g, { opacity: 0 }, 0); tl.to(g, { opacity: 1, duration: .3 }, Math.max(0, t)); sfx('pop', t, .35);
  CALL.push({ g, name, side, dy, line, dot, box, tx }); return g;
}
function placeCallouts() {
  CALL.forEach(c => { if (!live(c.g)) return; const [x, y] = W.screen(c.name); const w = c.tx.getComputedTextLength() + 40;
    const ly = Math.max(300, Math.min(1400, y + c.dy)), bx = c.side > 0 ? Math.min(930 - w, Math.max(60, x + 40)) : Math.max(60, Math.min(930 - w, x - 40 - w)), end = c.side > 0 ? bx : bx + w;
    c.line.setAttribute('points', `${x.toFixed(1)},${y.toFixed(1)} ${end.toFixed(1)},${ly.toFixed(1)}`); c.dot.setAttribute('cx', x.toFixed(1)); c.dot.setAttribute('cy', y.toFixed(1));
    c.box.setAttribute('x', bx); c.box.setAttribute('y', ly - 36); c.box.setAttribute('width', w); c.box.setAttribute('height', 72); c.tx.setAttribute('x', bx + 20); c.tx.setAttribute('y', ly + 2); });
}

// ---- 2D pieces
const D = $('defs');
D.insertAdjacentHTML('beforeend', `
  <linearGradient id="sepiaBG" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#E9D9B6"/><stop offset=".6" stop-color="#D8C298"/><stop offset="1" stop-color="#B89C6C"/></linearGradient>
  <radialGradient id="sepiaVig" cx=".5" cy=".45" r=".75"><stop offset=".55" stop-color="#3A2A12" stop-opacity="0"/><stop offset="1" stop-color="#3A2A12" stop-opacity=".55"/></radialGradient>
  <linearGradient id="nowBG" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFF9EC"/><stop offset=".55" stop-color="#F6EEDD"/><stop offset="1" stop-color="#E9DCC4"/></linearGradient>
  <linearGradient id="oldPaper" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#F3E6C6"/><stop offset=".5" stop-color="#E8D6AE"/><stop offset="1" stop-color="#D9C192"/></linearGradient>
  <linearGradient id="newTk" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#FFFFFF"/><stop offset=".55" stop-color="#FFF6DA"/><stop offset="1" stop-color="#FFE7A6"/></linearGradient>
  <linearGradient id="rainbow" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#E0313A"/><stop offset=".33" stop-color="#FF9F1C"/><stop offset=".66" stop-color="#2FA36B"/><stop offset="1" stop-color="#2B5BD6"/></linearGradient>
  <filter id="grain" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" seed="7" result="n"/><feColorMatrix in="n" type="matrix" values="0 0 0 0 .35  0 0 0 0 .25  0 0 0 0 .1  0 0 0 .22 0"/><feComposite in2="SourceGraphic" operator="in"/></filter>
  <filter id="tkShadow" x="-20%" y="-20%" width="140%" height="160%"><feDropShadow dx="0" dy="22" stdDeviation="20" flood-color="#2A1C08" flood-opacity=".45"/></filter>`);
const HS = { 'font-weight': 800, stroke: '#FFFFFF', 'stroke-width': 14, 'paint-order': 'stroke', 'stroke-linejoin': 'round' };
// an illustrated ticket (our own design: no real ticket artwork, emblem or logo)
function ticket(parent, cx, cy, old, rot = 0) {
  const base = el('g', { transform: `translate(${cx} ${cy})` }, parent); const o = el('g', {}, base); const g = el('g', { transform: `rotate(${rot})` }, o);
  const Wd = 780, Hd = 390;
  el('rect', { x: -Wd / 2, y: -Hd / 2, width: Wd, height: Hd, rx: old ? 6 : 22, fill: old ? 'url(#oldPaper)' : 'url(#newTk)', filter: 'url(#tkShadow)' }, g);
  if (old) { el('rect', { x: -Wd / 2, y: -Hd / 2, width: Wd, height: Hd, rx: 6, fill: '#000', filter: 'url(#grain)', opacity: .9 }, g);
    el('rect', { x: -Wd / 2 + 16, y: -Hd / 2 + 16, width: Wd - 32, height: Hd - 32, fill: 'none', stroke: '#6B4A1E', 'stroke-width': 4 }, g);
    el('rect', { x: -Wd / 2 + 26, y: -Hd / 2 + 26, width: Wd - 52, height: Hd - 52, fill: 'none', stroke: '#6B4A1E', 'stroke-width': 1.5 }, g);
  } else { el('rect', { x: -Wd / 2, y: -Hd / 2, width: Wd, height: 26, rx: 0, fill: 'url(#rainbow)' }, g); el('rect', { x: -Wd / 2, y: Hd / 2 - 26, width: Wd, height: 26, fill: 'url(#rainbow)' }, g); }
  // stub + perforation
  el('line', { x1: -Wd / 2 + 190, y1: -Hd / 2 + (old ? 30 : 40), x2: -Wd / 2 + 190, y2: Hd / 2 - (old ? 30 : 40), stroke: old ? '#6B4A1E' : '#9AA0AA', 'stroke-width': 4, 'stroke-dasharray': '4 12', 'stroke-linecap': 'round' }, g);
  const ink = old ? '#4A2F0E' : '#14110C', acc = old ? '#8A2A12' : '#E0313A';
  const yr = text(g, -Wd / 2 + 95, -70, old ? '1967' : '2026', 40, ink, 'middle', { 'font-weight': 800 });
  const price = text(g, -Wd / 2 + 95, 20, old ? '₹1' : '₹50', old ? 96 : 84, acc, 'middle', { 'font-weight': 900, 'font-family': 'Inter' });
  text(g, -Wd / 2 + 95, 100, old ? 'Nº 04217' : 'XK 482913', 24, ink, 'middle', { 'font-family': 'Inter', 'font-weight': 700, 'letter-spacing': 2, opacity: .75 });
  text(g, 95, -112, old ? 'ലോട്ടറി ടിക്കറ്റ്' : 'ലോട്ടറി ടിക്കറ്റ്', 50, ink, 'middle');
  text(g, 95, -30, 'ഒന്നാം സമ്മാനം', 44, ink, 'middle', { opacity: .85 });
  const prize = text(g, 95, 62, old ? '₹50,000' : '₹1 കോടി', old ? 104 : 100, acc, 'middle', { 'font-weight': 900 });
  text(g, 95, 150, 'ILLUSTRATION · ചിത്രീകരണം', 20, ink, 'middle', { 'font-family': 'Inter', 'font-weight': 700, 'letter-spacing': 2, opacity: .55 });
  return { o, g, price, prize };
}
// a full-screen backdrop that hides the 3D set (sepia for 1967, warm cream for today)
function backdrop(parent, old) { const g = el('g', {}, parent); el('rect', { width: 1080, height: 1920, fill: old ? 'url(#sepiaBG)' : 'url(#nowBG)' }, g); if (old) { el('rect', { width: 1080, height: 1920, fill: '#000', filter: 'url(#grain)' }, g); el('rect', { width: 1080, height: 1920, fill: 'url(#sepiaVig)' }, g); } return g; }
// a year that rolls from a to b
function yearRoll(parent, x, y, a, b, t, d, col, size = 170) { const e = text(parent, x, y, String(a), size, col, 'middle', { 'font-family': 'Inter', 'font-weight': 900, 'letter-spacing': 4 }); counter(e, a, b, t, d, v => String(Math.round(v)), 18); return e; }
const TITLE = (parent, y, s, col = C.ink) => fitW(text(parent, 470, y, s, 70, col, 'middle', HS), 860);

const HOOKCAM = { px: -.08, py: .5, pz: 1.95, tx: 0, ty: .28, tz: -.15, fov: 40 };
const TOWERS = { px: 1.0, py: .2, pz: .66, tx: .71, ty: .08, tz: .05, fov: 34 };
const scenes = {
  hook(si) {
    // bright first frame: the brass scale, gold heavy on the left ("1967"), a small 780 g bar on the right ("2026")
    v3(0, Object.assign({}, STUDIO, { tilt: -.16, aperture: .00004 })); tl.set(X, { pan: 1 }, 0);
    c3(0, HOOKCAM); m3(.02, { px: .06, py: .46, pz: 1.7, ty: .27 }, sEnd(si) - .1); go3(.1, { sweep: 1 }, 2.2, 'sine.inOut');
    const o = overlay(si);
    const a = fitW(text(o, 470, 330, '₹1 കോടി അടിച്ചാലും...', 92, C.ink, 'middle', HS), 860);
    const b = fitW(text(o, 470, 450, 'നിങ്ങൾ തോൽക്കും!', 104, C.red, 'middle', HS), 860);
    tl.set(a, { opacity: 1 }, 0); slam(b, wm(si, 'തോൽ') - .05);
    callout(o, 'panL', '1967 · ₹1 ടിക്കറ്റ്', pS(si, 1) + .1, -1, -260, '#6B4A1E');
    callout(o, 'panR', '2026 · ₹1 കോടി', pS(si, 1) + .55, 1, -300, C.ink);
    sfx('shimmer', .2, .5);
  },
  then(si) {
    const T0 = sStart(si); const o = overlay(si); backdrop(o, true); sfx('whoosh', T0 - .05, .7);
    const y = yearRoll(o, 470, 420, 2026, 1967, T0, Math.max(.6, pS(si, 1) - T0 - .2), '#4A2F0E');
    const tk = ticket(o, 470, 960, true, -3); tl.set(tk.o, { opacity: 0, y: 260 }, 0); tl.to(tk.o, { opacity: 1, y: 0, duration: .6, ease: 'power3.out' }, pS(si, 1) - .1); sfx('shutter', pS(si, 1), .6);
    tl.fromTo(tk.g, { scale: 1 }, { scale: 1.06, duration: sEnd(si) - pS(si, 1), ease: 'none', immediateRender: false }, pS(si, 1));
    const p1 = pill(o, 470, 1300, 'കേരള സർക്കാർ · ആദ്യ ലോട്ടറി', 46, '#F3E6C6', '#4A2F0E', 34); pop(p1, wm(si, 'സർക്കാർ'));
    // the price, then the prize, pulse
    [[tk.price, pS(si, 2)], [tk.prize, pS(si, 3)]].forEach(([e, t]) => { tl.fromTo(e, { scale: 1, transformOrigin: '50% 50%' }, { scale: 1.25, duration: .25, ease: 'power2.out', yoyo: true, repeat: 1, immediateRender: false }, t + .15); sfx('thud', t + .2, .6); });
    const d = pill(o, 470, 1400, 'ആദ്യ നറുക്കെടുപ്പ് · 26 JAN 1968', 38, '#4A2F0E', '#F3E6C6', 28); pop(d, pS(si, 3) + .4);
  },
  now(si) {
    const T0 = sStart(si); const o = overlay(si); backdrop(o, false); flash(T0 - .02, .25); sfx('whoosh', T0 - .05, .7);
    yearRoll(o, 470, 380, 1967, 2026, T0, .7, C.ink, 150);
    const tk = ticket(o, 470, 800, false, 2); tl.set(tk.o, { opacity: 0, x: 600 }, 0); tl.to(tk.o, { opacity: 1, x: 0, duration: .5, ease: 'power3.out' }, T0 + .2);
    [[tk.price, pS(si, 0) + .5], [tk.prize, pS(si, 1)]].forEach(([e, t]) => { tl.fromTo(e, { scale: 1, transformOrigin: '50% 50%' }, { scale: 1.2, duration: .25, ease: 'power2.out', yoyo: true, repeat: 1, immediateRender: false }, t + .15); sfx('thud', t + .2, .6); });
    // two bars: ₹50,000 vs ₹1 crore (200×)
    const tc = pS(si, 2), gB = el('g', {}, o); tl.set(gB, { opacity: 0 }, 0); tl.to(gB, { opacity: 1, duration: .3 }, tc);
    const base = 1420, Hmax = 380;
    el('line', { x1: 200, x2: 760, y1: base, y2: base, stroke: C.ink, 'stroke-width': 4 }, gB);
    const bA = el('rect', { x: 260, y: base - 3, width: 150, height: 3, fill: '#8A2A12' }, gB);
    const bB = el('rect', { x: 540, y: base, width: 150, height: 0, fill: C.red, rx: 6 }, gB);
    tl.to(bB, { attr: { y: base - Hmax, height: Hmax }, duration: .9, ease: 'power3.out' }, tc + .2); sfx('whoosh', tc + .2, .5);
    text(gB, 335, base + 46, '₹50,000', 40, '#4A2F0E', 'middle', { 'font-weight': 900 }); text(gB, 615, base + 46, '₹1 കോടി', 40, C.red, 'middle', { 'font-weight': 900 });
    const x200 = pill(o, 335, base - 120, '200×', 64, C.ink, C.accent, 34); slam(x200, tc + 1.1);
    const q = pill(o, 470, 1560 - 80, 'ഇതിലെന്ത് മത്സരം?', 46, '#FFFFFF', C.ink, 32); pop(q, wm(si, 'മത്സരം') - .1);
  },
  beat(si) {
    const T0 = sStart(si);
    v3(T0 - .05, Object.assign({}, STUDIO, { tilt: 0, exposure: .78, aperture: .00005 })); tl.set(X, { pan: 0, small: 0 }, T0 - .05);
    c3(T0 - .05, { px: .0, py: .62, pz: 1.4, tx: 0, ty: .36, tz: -.15, fov: 34 }); m3(T0, { px: 0, py: .55, pz: 1.05, ty: .34 }, sEnd(si) - T0, 'sine.inOut');
    go3(T0 + .2, { sweep: 1 }, sEnd(si) - T0, 'sine.inOut');
    const o = overlay(si); const p = pill(o, 470, 360, 'സ്വർണ്ണത്തിൽ അളന്നാൽ?', 66, C.ink, C.accent, 40); pop(p, wm(si, 'സ്വർണ്ണ') - .1);
    sfx('heartbeat', T0 + .1, .5);
  },
  gold68(si) {
    const T0 = sStart(si), tr = pS(si, 1);
    v3(T0 - .05, Object.assign({}, STUDIO, { riseA: 0, riseB: 0, aperture: .00004 })); tl.set(X, { small: 0, pan: 0 }, T0 - .05);
    c3(T0 - .05, { px: .86, py: .18, pz: .5, tx: .62, ty: .07, tz: .05, fov: 32 }); m3(T0, { px: .82, py: .22, pz: .58, ty: .08 }, sEnd(si) - T0);
    go3(tr + .3, { riseA: 3 / 11 }, 1.3, 'none'); [0, 1, 2].forEach(k => sfx('thud', tr + .3 + (k + .9) * 1.3 / 3, .7));
    const o = overlay(si);
    const p = pill(o, 470, 340, '1968 · 10 g = ₹162', 64, '#F3E6C6', '#4A2F0E', 40); pop(p, wm(si, 'പത്ത്') - .05);
    const k = pill(o, 470, 450, '₹50,000 ÷ ₹162 × 10 g', 44, C.ink, '#FFFFFF', 30); pop(k, tr);
    callout(o, 'tA', '≈ 3 kg', wm(si, 'മൂന്ന്'), -1, -220, '#4A2F0E');
    const f = text(o, 470, 1500, 'GOLD 24K · 1968 AVERAGE (MUMBAI) · OUR CALCULATION', 22, C.ink, 'middle', { 'font-family': 'Inter', 'font-weight': 700, 'letter-spacing': 1.5, opacity: .7 }); show(f, T0 + .3);
  },
  gold26(si) {
    const T0 = sStart(si), tb = pS(si, 1);
    v3(T0 - .05, Object.assign({}, STUDIO, { riseA: 3 / 11, riseB: 0, aperture: .00004 })); tl.set(X, { small: 0 }, T0 - .05);
    c3(T0 - .05, { px: 1.06, py: .18, pz: .52, tx: .8, ty: .06, tz: .05, fov: 32 }); m3(T0, { px: 1.1, py: .22, pz: .6, ty: .07 }, sEnd(si) - T0);
    tl.to(X, { small: 1, duration: .6, ease: 'none' }, tb + .2); sfx('thud', tb + .75, .7);
    const o = overlay(si);
    const p = pill(o, 470, 340, '2026 · 1 g ≈ ₹12,800', 64, '#FFFFFF', C.ink, 40); pop(p, wm(si, 'ഗ്രാമി') - .05);
    const k = pill(o, 470, 450, '₹1 കോടി ÷ ₹12,800', 44, C.ink, '#FFFFFF', 30); pop(k, tb);
    callout(o, 'tB', '780 g', pS(si, 2), 1, -230, C.red);
    const n = pill(o, 470, 560, '1 kg പോലുമില്ല', 52, '#FFFFFF', C.red, 34); slam(n, wm(si, 'പോലും'));
    const f = text(o, 470, 1500, 'GOLD 24K · KERALA · 14 DEC 2026 · OUR CALCULATION', 22, C.ink, 'middle', { 'font-family': 'Inter', 'font-weight': 700, 'letter-spacing': 1.5, opacity: .7 }); show(f, T0 + .3);
  },
  twist(si) {
    const T0 = sStart(si), tx = wm(si, 'നാലിരട്ടി') - .05;
    flash(T0 - .02, .2);
    v3(T0 - .05, Object.assign({}, STUDIO, { riseA: 3 / 11, aperture: .00003, exposure: .8 })); tl.set(X, { small: 1 }, T0 - .05);
    c3(T0 - .05, { px: .78, py: .22, pz: .66, tx: .71, ty: .06, tz: .05, fov: 50 }); m3(T0, { px: .76, py: .21, pz: .62 }, sEnd(si) - T0);
    const o = overlay(si);
    callout(o, 'tA', '1967 · ₹1 ടിക്കറ്റ്', T0 + .3, -1, -260, '#4A2F0E');
    callout(o, 'tB', '2026 · ₹1 കോടി', T0 + .7, 1, -330, C.ink);
    const x4 = pill(o, 470, 380, '4×', 150, C.ink, C.accent, 70); slam(x4, tx); hit(tx + .1);
  },
  payoff(si) {
    const T0 = sStart(si), tb = pS(si, 1);
    v3(T0 - .05, Object.assign({}, STUDIO, { riseA: 3 / 11, aperture: .00004 })); tl.set(X, { small: 1 }, T0 - .05);
    c3(T0 - .05, { px: .45, py: .2, pz: .55, tx: .62, ty: .06, tz: .05, fov: 30 }); m3(T0, { px: .5, py: .24, pz: .62 }, sEnd(si) - T0);
    const o = overlay(si);
    const a = pill(o, 470, 340, '3 kg ഇന്ന് ≈ ₹4 കോടി', 64, C.ink, C.accent, 40); pop(a, wm(si, 'നാല്') - .05);
    const w = pill(o, 470, 1240, 'ആഴ്ച ലോട്ടറി · ₹1 കോടി  ✕', 46, '#FFFFFF', '#6E7480', 32); pop(w, tb);
    const bp = pill(o, 470, 1350, 'തിരുവോണം ബമ്പർ · ₹30 കോടി  ✓', 50, C.ink, C.accent, 34); slam(bp, wm(si, 'ബമ്പ'));
  },
  callback(si) {
    const T0 = sStart(si);
    const o = overlay(si); backdrop(o, true); flash(T0 - .02, .25);
    const tk = ticket(o, 470, 760, true, -3); tl.set(tk.o, { opacity: 0, y: -200 }, 0); tl.to(tk.o, { opacity: 1, y: 0, duration: .5, ease: 'power3.out' }, T0); sfx('shutter', T0 + .1, .3);
    const eq = text(o, 470, 1040, '=', 120, '#4A2F0E', 'middle', { 'font-family': 'Inter', 'font-weight': 900 }); show(eq, pS(si, 1) - .1, .3);
    const kg = pill(o, 470, 1180, '3 kg സ്വർണ്ണം', 86, C.ink, C.accent, 50); slam(kg, pS(si, 1));
    const t3 = el('g', {}, o); const bar = el('rect', { x: 170, y: 1330, width: 600, height: 110, rx: 12, fill: C.accent }, t3); text(t3, 470, 1386, 'അന്നും ഇന്നും', 76, C.ink, 'middle', { 'font-weight': 800 }); pop(t3, pS(si, 2));
  },
};
sentences.forEach((s, si) => scenes[s.scene](si));

// ---------------------------------------------------------------- time-only render
function render(t) { W.render(t); placeCallouts(); }
tl.seek(DUR, false); tl.seek(0, false); render(0);
window.seek = t => { tl.seek(Math.max(0, Math.min(DUR, t)), false); render(t); };
window.DURATION = DUR; window.SFX = SFX.sort((a, b) => a.t - b.t); window.CONFIG = CFG; window.READY = true;
const q = new URLSearchParams(location.search);
if (q.has('t')) window.seek(parseFloat(q.get('t')));
})();
</script>
</body>
</html>
