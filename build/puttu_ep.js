// ================================================================= PUTTU + KADALA (split EP27: where ₹50 of a hotel puttu-kadala goes)
// First episode with a real three.js 3D layer (lib/puttu3d.js): puttu that separates into its rice/coconut layers, a kadala curry
// bowl, a ₹1 coin stack whose coins fly into each cost, and a split coconut for the twist. Facts: growth/split_27_puttu_script.md.
const D = $('defs');
const CR = JSON.parse(document.getElementById('credits').textContent);
const PH = n => 'assets/split27/' + n + '.jpg';
const RED = '#D7262E', GREEN = '#2E9E5B', ORANGE = '#F28C28', BLUE = '#4F8DF5', INK = '#14182B';

// ---------------------------------------------------------------- layers: SVG world (wall, counter) < 3D canvas < SVG overlay (titles, labels)
const STAGE = $('stage');
const CV = document.createElement('canvas'); CV.width = 1080; CV.height = 1920; Object.assign(CV.style, { position: 'absolute', left: '0', top: '0', width: '1080px', height: '1920px' }); STAGE.appendChild(CV);
const OV = document.createElementNS('http://www.w3.org/2000/svg', 'svg'); OV.setAttribute('width', 1080); OV.setAttribute('height', 1920); OV.setAttribute('viewBox', '0 0 1080 1920'); Object.assign(OV.style, { position: 'absolute', left: '0', top: '0' }); STAGE.appendChild(OV);
const WORLD = $('world'); [...WORLD.children].filter(n => n.id === 'front' || n.id === 'flash' || (n.tagName === 'rect' && n.getAttribute('fill') === 'url(#vig)')).forEach(n => OV.appendChild(n));
const P3 = await import('./lib/puttu3d.js');
const PW = new P3.PuttuWorld(CV);
const S3 = { explode: 0, plateShow: 1, coinsShow: 1, coconut: 0, cocoOpen: 0, glow: 0, camA: -14, camR: 88, camH: 40, camTY: 5, camTX: -2.5, events: [] };

// ---------------------------------------------------------------- 2D labels tied to 3D anchors (in the overlay)
const LABS = $('front');
function tag(str, x, y, o = {}) { const g = el('g', {}, LABS); const ln = el('polyline', { points: '', stroke: C.navy, 'stroke-width': 4, fill: 'none' }, g); const dot = el('circle', { r: 8, fill: C.lime, stroke: C.navy, 'stroke-width': 3 }, g);
  const p = pill(g, x, y, str, Object.assign({ size: 42, bg: C.navy, fg: '#FFFFFF', anchor: o.anchor || 'start', pad: 22 }, o)); return { g, ln, dot, x, y, W: p.W || 300, anchor: o.anchor || 'start', key: o.key }; }
const TAGS = [
  Object.assign(tag('അരിപ്പൊടി ₹6', 70, 1300, { key: 'rice' }), { key: 'rice' }),
  Object.assign(tag('തേങ്ങ ₹7', 70, 1385, { key: 'coco', bg: C.lime, fg: INK }), { key: 'coco' }),
  Object.assign(tag('കടല ₹5', 600, 1300, { key: 'bowl' }), { key: 'bowl' }),
  Object.assign(tag('എണ്ണ · ഉള്ളി · മസാല ₹6', 470, 1385, { key: 'bowl', size: 34 }), { key: 'bowl2' }),
  Object.assign(tag('ഗ്യാസ് ₹2', 70, 1465, { key: 'puttuTop', size: 36 }), { key: 'gas' })];
const coinPill = el('g', {}, LABS); const coinBg = el('rect', { x: -95, y: -46, width: 190, height: 92, rx: 46, fill: C.navy }, coinPill); const coinTxt = text(coinPill, 0, 4, '₹50', 54, '#FFFFFF', 'middle', { 'font-weight': 900 });

// ================================================================= SCENES
function front() { const g = el('g', {}, $('front')); tl.set(g, { opacity: 0 }, 0); return g; }
const CAMS = { s: 1, ox: 540, oy: 900 };
const CAMTW = []; const camTo = () => {};
const WX = { v: 0 };
const wAt = (si, word, from = 0) => { const ws = sentences[si].words; for (const w of ws) if (w.t >= from && w.w.includes(word)) return w.t; console.warn('word not found', si, word); return Math.max(from, sStart(si)); };
const ttl = (small, big, o = {}) => { const g = front(); titleBar(g, 540, 296, small, big, Object.assign({ bigSize: 120, gap: 128 }, o)); return g; };
const swapT = (a, b, t) => { tl.to(a, { opacity: 0, duration: .25 }, t - .05); tl.to(b, { opacity: 1, duration: .25 }, t); };
let T_CUR = null; const showT = (g, t) => { if (T_CUR) swapT(T_CUR, g, t); else tl.to(g, { opacity: 1, duration: .25 }, t); T_CUR = g; };
let T_STAGE = 'hook';

const scenes = {
  hook(si) {
    const T = el('g', {}, $('front')); titleBar(T, 540, 296, 'പുട്ടും കടലയും', '₹50', { bigSize: 170, gap: 144 }); T_CUR = T;
    sfx('thud', .05, .7);
    tl.set([...TAGS.map(t => t.g)], { opacity: 0 }, 0);
    tl.fromTo(S3, { camA: -26, camR: 100 }, { camA: -10, camR: 86, duration: sEnd(si) + .3, ease: 'sine.inOut', immediateRender: false }, 0);
    const tn = wAt(si, 'ആറ്', pS(si, 1)) - .25; const T2 = ttl('അതിലെ അരിക്ക്', 'വെറും ₹6', { bigSize: 150, gap: 136 }); showT(T2, tn); flash(tn + .05, .25); sfx('coin', tn + .1, .6);
    const ours = front(); pill(ours, 540, 1440, 'ഓൺലൈൻ കണക്കുകൾ · ഞങ്ങളുടെ കൂട്ടൽ · EXAMPLE · APPROX.', { size: 22, bg: '#FFFFFF', fg: '#5A6070', pad: 20 }); tl.to(ours, { opacity: 1, duration: .3 }, pS(si, 2)); tl.to(ours, { opacity: 0, duration: .3 }, sEnd(si) + .2); },
  split(si) { const t0 = sStart(si) - .2;
    showT(ttl('₹50 പ്ലേറ്റ്', 'എവിടെ പോകുന്നു?', { bigSize: 100, gap: 118 }), t0);
    tl.to(S3, { explode: 1, duration: 2.2, ease: 'power2.inOut' }, t0 + .2);
    tl.to(S3, { camA: 2, camR: 90, camH: 36, camTY: 8, camTX: -1.5, duration: sEnd(si) - t0, ease: 'sine.inOut' }, t0);
    const cue = [['rice', wAt(si, 'ആറ്', t0), 6, 'puttu'], ['bowl', wAt(si, 'അഞ്ച്', pS(si, 1)), 5, 'bowl'], ['bowl2', wAt(si, 'ആറ്', pS(si, 2)), 6, 'bowl'], ['gas', wAt(si, 'രണ്ട്', pS(si, 3)), 2, 'off'], ['coco', wAt(si, 'ഏഴ്', pS(si, 4)), 7, 'puttu']];
    cue.forEach(([k, ta, n, to]) => { const tg = TAGS.find(x => x.key === k); tl.fromTo(tg.g, { opacity: 0 }, { opacity: 1, duration: .3, immediateRender: false }, ta - .15); S3.events.push({ t: ta - .1, n, to }); sfx('coin', ta, .5); });
    const ex = front(); pill(ex, 540, 560, 'EXAMPLE · APPROX. · OUR CALCULATION', { size: 22, bg: '#FFFFFF', fg: '#5A6070', pad: 20 }); tl.to(ex, { opacity: 1, duration: .3 }, t0 + 1); tl.to(ex, { opacity: 0, duration: .3 }, sEnd(si) + .3); },
  twist(si) { const t0 = sStart(si) - .2; sfx('heartbeat', t0 + .3, .45); sfx('whoosh', t0, .7);
    showT(ttl('ഒരു കൗതുകം', 'ഏറ്റവും വില: തേങ്ങ', { bigSize: 104, gap: 120, barFill: '#FFD23F' }), t0);
    tl.to(TAGS.map(t => t.g), { opacity: 0, duration: .3 }, t0); tl.to(coinPill, { opacity: 0, duration: .3 }, t0);
    tl.to(S3, { plateShow: 0, coinsShow: 0, duration: .6, ease: 'power2.in' }, t0); tl.set(S3, { explode: 0 }, t0 + .7);
    tl.to(S3, { coconut: 1, duration: .7, ease: 'back.out(1.6)' }, t0 + .5); tl.to(S3, { camA: 0, camR: 128, camH: 32, camTY: 7, camTX: 0, duration: 1.2, ease: 'power2.inOut' }, t0 + .3);
    tl.to(S3, { cocoOpen: 1, duration: .8, ease: 'power3.out' }, wAt(si, 'തേങ്ങ', pS(si, 1)) - .2); sfx('thud', wAt(si, 'തേങ്ങ', pS(si, 1)) + .3, .6);
    const vs = front(); pill(vs, 540, 1300, 'തേങ്ങ ₹7  >  അരി ₹6', { size: 50, bg: C.lime, fg: INK }); tl.to(vs, { opacity: 1, duration: .3 }, wAt(si, 'തേങ്ങ', pS(si, 1)));
    const a = front(); el('rect', { x: 90, y: 1360, width: 400, height: 150, rx: 28, fill: 'url(#navyCard)', filter: 'url(#shadow)' }, a); text(a, 290, 1410, '2024 · തേങ്ങ', 30, '#8F98C8', 'middle', { 'font-family': 'Anek' }); text(a, 290, 1478, '₹28/kg', 64, '#FFFFFF', 'middle', { 'font-weight': 900 });
    const b = front(); el('rect', { x: 590, y: 1360, width: 400, height: 150, rx: 28, fill: RED, filter: 'url(#shadow)' }, b); text(b, 790, 1410, 'ഇപ്പോൾ · 2×', 30, '#FFE0E0', 'middle', { 'font-family': 'Anek' }); text(b, 790, 1478, '₹56/kg', 64, '#FFFFFF', 'middle', { 'font-weight': 900 });
    const t28 = wAt(si, 'ഇരുപത്തിയെട്ട്', pS(si, 2)) - .2; tl.fromTo(a, { opacity: 0, y: 30 }, { opacity: 1, y: 0, duration: .35, immediateRender: false }, t28); sfx('pop', t28 + .1, .5);
    const t2x = wAt(si, 'ഇരട്ടി', pS(si, 2)) - .2; tl.fromTo(b, { opacity: 0, scale: 1.3, transformOrigin: '790px 1435px' }, { opacity: 1, scale: 1, duration: .3, ease: 'power3.out', immediateRender: false }, t2x); sfx('thud', t2x + .2, .7); flash(t2x + .2, .2);
    [vs, a, b].forEach(g => tl.to(g, { opacity: 0, duration: .3 }, sEnd(si) + .25)); },
  payoff(si) { const t0 = sStart(si) - .25; sfx('whoosh', t0, .7);
    showT(ttl('ചെലവ് ≈ ₹26', 'ബാക്കി ₹24', { bigSize: 140, gap: 132 }), t0);
    tl.to(S3, { coconut: 0, duration: .5, ease: 'power2.in' }, t0); tl.to(S3, { plateShow: 1, coinsShow: 1, duration: .7, ease: 'back.out(1.4)' }, t0 + .35); tl.to(coinPill, { opacity: 1, duration: .3 }, t0 + .6);
    tl.to(S3, { camA: -6, camR: 86, camH: 40, camTY: 5, camTX: -2.5, duration: 1.2, ease: 'power2.inOut' }, t0 + .2);
    tl.to(S3, { glow: 1, duration: .6 }, wAt(si, 'ഇരുപത്തിനാല്', pS(si, 1)) - .2); sfx('chime', wAt(si, 'ഇരുപത്തിനാല്', pS(si, 1)), .6);
    const ops = front(); pill(ops, 540, 1440, 'പാചകക്കാരന്റെ കൂലി · വാടക · കറന്റ്', { size: 36, bg: '#FFFFFF', fg: INK, pad: 24 }); tl.to(ops, { opacity: 1, duration: .3 }, wAt(si, 'പാചക', pS(si, 1)) - .2); tl.to(ops, { opacity: 0, duration: .3 }, pS(si, 2) - .2);
    const t1 = pS(si, 2) - .2; showT(ttl('₹50 പുട്ടും കടലയും', 'അരി ₹6 · തേങ്ങ ₹7', { bigSize: 104, gap: 120 }), t1);
    tl.to(S3, { camA: 14, camR: 82, duration: DUR - t1, ease: 'sine.inOut' }, t1 + .1);
    const cl = front(); pill(cl, 300, 1330, 'അരി ₹6', { size: 50, bg: C.navy, fg: '#FFFFFF' }); pill(cl, 780, 1330, 'തേങ്ങ ₹7', { size: 50, bg: C.lime, fg: INK }); tl.to(cl, { opacity: 1, duration: .3 }, wAt(si, 'അരി', t1) - .1); sfx('coin', wAt(si, 'തേങ്ങ', t1), .6);
    const sr = front(); pill(sr, 540, 1440, 'ഒരു രൂപയുടെ കണക്ക് · EP 27', { size: 40, bg: C.navy, fg: '#FFFFFF' }); tl.to(sr, { opacity: 1, duration: .3 }, pE(si, 3) + .1); }
};

// ---------------------------------------------------------------- per-frame drawing (called from render)
const _v = (P, k) => PW.project(PW.anchor(k));
function drawTicket(t) {
  PW.update(t, S3);
  TAGS.forEach(tg => { const [ax, ay] = _v(PW, tg.key === 'bowl2' ? 'bowl' : tg.key === 'gas' ? 'puttuTop' : tg.key); const px = tg.anchor === 'start' ? tg.x : tg.x;
    const ex = tg.x + (tg.x < ax ? (tg.W || 0) : 0), ey = tg.y; tg.dot.setAttribute('cx', ax.toFixed(1)); tg.dot.setAttribute('cy', ay.toFixed(1));
    const sx = tg.x < ax ? Math.min(ex, ax - 20) : tg.x; tg.ln.setAttribute('points', `${sx.toFixed(1)},${ey} ${(sx + (ax - sx) * .6).toFixed(1)},${ey} ${ax.toFixed(1)},${ay.toFixed(1)}`); });
  let left = 50; S3.events.forEach(e => { for (let k = 0; k < e.n; k++) if (t >= e.t + k * .07 + .3) left--; }); PW.left = left;
  const [cx, cy] = _v(PW, 'stack'); coinPill.setAttribute('transform', `translate(${Math.min(880, cx).toFixed(1)} ${Math.max(630, cy - 80).toFixed(1)})`);
  coinTxt.textContent = '₹' + left;
  coinBg.setAttribute('fill', S3.glow > .3 ? GREEN : C.navy);
}
function moneyAt(t) {}
function counters(t) {}
