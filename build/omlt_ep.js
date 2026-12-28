// ================================================================= OMELETTE (split EP29: where ₹20 of a thattukada omelette goes)
// First episode with a real three.js 3D layer (lib/puttu3d.js): puttu that separates into its rice/coconut layers, a kadala curry
// bowl, a ₹1 coin stack whose coins fly into each cost, and a split coconut for the twist. Facts: growth/split_27_puttu_script.md.
const D = $('defs');
const CR = JSON.parse(document.getElementById('credits').textContent);
const PH = n => 'assets/split29/' + n + '.jpg';
const RED = '#D7262E', GREEN = '#2E9E5B', ORANGE = '#F28C28', BLUE = '#4F8DF5', INK = '#14182B';

// ---------------------------------------------------------------- layers: SVG world (wall, counter) < 3D canvas < SVG overlay (titles, labels)
const STAGE = $('stage');
const CV = document.createElement('canvas'); CV.width = 1080; CV.height = 1920; Object.assign(CV.style, { position: 'absolute', left: '0', top: '0', width: '1080px', height: '1920px' }); STAGE.appendChild(CV);
const OV = document.createElementNS('http://www.w3.org/2000/svg', 'svg'); OV.setAttribute('width', 1080); OV.setAttribute('height', 1920); OV.setAttribute('viewBox', '0 0 1080 1920'); Object.assign(OV.style, { position: 'absolute', left: '0', top: '0' }); STAGE.appendChild(OV);
const WORLD = $('world'); [...WORLD.children].filter(n => n.id === 'front' || n.id === 'flash' || (n.tagName === 'rect' && n.getAttribute('fill') === 'url(#vig)')).forEach(n => OV.appendChild(n));
const P3 = await import('./lib/omelette3d.js');
const PW = new P3.OmeletteWorld(CV);
const S3 = { explode: 0, plateShow: 1, coinsShow: 1, coconut: 0, cocoOpen: 0, glow: 0, camA: -30, camR: 100, camH: 38, camTY: 4, camTX: -2.5, events: [] };

// ---------------------------------------------------------------- 2D labels tied to 3D anchors (in the overlay)
const LABS = $('front');
function tag(str, x, y, o = {}) { const g = el('g', {}, LABS); const ln = el('polyline', { points: '', stroke: C.navy, 'stroke-width': 4, fill: 'none' }, g); const dot = el('circle', { r: 8, fill: C.lime, stroke: C.navy, 'stroke-width': 3 }, g);
  const p = pill(g, x, y, str, Object.assign({ size: 42, bg: C.navy, fg: '#FFFFFF', anchor: o.anchor || 'start', pad: 22 }, o)); return { g, ln, dot, x, y, W: p.W || 300, anchor: o.anchor || 'start', key: o.key }; }
const TAGS = [
  Object.assign(tag('മുട്ട ₹7', 70, 1300, { bg: C.lime, fg: INK }), { key: 'rice' }),
  Object.assign(tag('ഉള്ളി · മുളക് ₹2', 70, 1385), { key: 'coco' }),
  Object.assign(tag('എണ്ണ ₹2', 640, 1300), { key: 'bowl' }),
  Object.assign(tag('ഗ്യാസ് ₹1', 640, 1385), { key: 'gas' })];
const coinPill = el('g', {}, LABS); const coinBg = el('rect', { x: -95, y: -46, width: 190, height: 92, rx: 46, fill: C.navy }, coinPill); const coinTxt = text(coinPill, 0, 4, '₹20', 54, '#FFFFFF', 'middle', { 'font-weight': 900 });

// ================================================================= SCENES
function front() { const g = el('g', {}, $('front')); tl.set(g, { opacity: 0 }, 0); return g; }
const CAMS = { s: 1, ox: 540, oy: 900 };
const CAMTW = []; const camTo = () => {};
const WX = { v: 0 };
const wAt = (si, word, from = 0) => { const ws = sentences[si].words; for (const w of ws) if (w.t >= from && w.w.includes(word)) return w.t; console.warn('word not found', si, word); return Math.max(from, sStart(si)); };
const ttl = (small, big, o = {}) => { const g = front(); titleBar(g, 540, 296, small, big, Object.assign({ bigSize: 120, gap: 128 }, o)); return g; };
const swapT = (a, b, t) => { tl.to(a, { opacity: 0, duration: .25 }, t - .05); tl.to(b, { opacity: 1, duration: .25 }, t); };
let T_CUR = null; const showT = (g, t) => { if (T_CUR) swapT(T_CUR, g, t); else tl.to(g, { opacity: 1, duration: .25 }, t); T_CUR = g; };

const scenes = {
  hook(si) {
    const T = el('g', {}, $('front')); titleBar(T, 540, 296, 'തട്ടുകടയിലെ ഓംലെറ്റ്', '₹20', { bigSize: 170, gap: 144 }); T_CUR = T;
    sfx('thud', .05, .7);
    tl.set([...TAGS.map(t => t.g)], { opacity: 0 }, 0);
    tl.fromTo(S3, { camA: -30, camR: 100 }, { camA: -8, camR: 90, duration: sEnd(si) + .3, ease: 'sine.inOut', immediateRender: false }, 0);
    const tn = wAt(si, 'പന്ത്രണ്ട്', pS(si, 1)) - .25; showT(ttl('ഉള്ളിലെ എല്ലാം കൂടി', 'വെറും ₹12', { bigSize: 150, gap: 136 }), tn); flash(tn + .05, .25); sfx('coin', tn + .1, .6);
    const ours = front(); pill(ours, 540, 1440, 'ഓൺലൈൻ കണക്കുകൾ · ഞങ്ങളുടെ കൂട്ടൽ · EXAMPLE · APPROX.', { size: 22, bg: '#FFFFFF', fg: '#5A6070', pad: 20 }); tl.to(ours, { opacity: 1, duration: .3 }, pS(si, 2)); tl.to(ours, { opacity: 0, duration: .3 }, sEnd(si) + .2); },
  split(si) { const t0 = sStart(si) - .2;
    showT(ttl('₹20 ഓംലെറ്റ്', 'എവിടെ പോകുന്നു?', { bigSize: 100, gap: 118 }), t0);
    tl.to(S3, { explode: 1, duration: 2.0, ease: 'power2.inOut' }, t0 + .1);
    tl.to(S3, { camA: 2, camR: 88, camH: 34, camTY: 7, camTX: -1, duration: sEnd(si) - t0, ease: 'sine.inOut' }, t0);
    const cue = [['rice', wAt(si, 'ഏഴ്', t0), 7, 'puttu'], ['coco', wAt(si, 'രണ്ട്', pS(si, 1)), 2, 'puttu'], ['bowl', wAt(si, 'രണ്ട്', pS(si, 2)), 2, 'bowl'], ['gas', wAt(si, 'ഒരു', pS(si, 3)), 1, 'off']];
    cue.forEach(([k, ta, n, to]) => { const tg = TAGS.find(x => x.key === k); tl.fromTo(tg.g, { opacity: 0 }, { opacity: 1, duration: .3, immediateRender: false }, ta - .15); S3.events.push({ t: ta - .1, n, to }); sfx('coin', ta, .5); });
    const tt = wAt(si, 'പന്ത്രണ്ട്', pS(si, 4)) - .2; const tot = front(); pill(tot, 540, 1475, 'ആകെ ≈ ₹12', { size: 44, bg: C.navy, fg: '#FFFFFF' }); tl.to(tot, { opacity: 1, duration: .3 }, tt); tl.to(tot, { opacity: 0, duration: .3 }, pS(si, 5) - .1);
    const t8 = wAt(si, 'എട്ട്', pS(si, 5)) - .2; const k8 = front(); pill(k8, 540, 1475, 'കടക്കാരന് ≈ ₹8', { size: 44, bg: C.lime, fg: INK }); tl.to(k8, { opacity: 1, duration: .3 }, t8); tl.to(S3, { glow: 1, duration: .5 }, t8); sfx('chime', t8 + .1, .5); tl.to(k8, { opacity: 0, duration: .3 }, sEnd(si) + .3); tl.to(S3, { glow: 0, duration: .4 }, sEnd(si) + .2);
    tl.to(S3, { explode: 0, duration: 1.0, ease: 'power2.inOut' }, sEnd(si) - .7);
    const ex = front(); pill(ex, 540, 560, 'EXAMPLE · APPROX. · OUR CALCULATION', { size: 22, bg: '#FFFFFF', fg: '#5A6070', pad: 20 }); tl.to(ex, { opacity: 1, duration: .3 }, t0 + 1); tl.to(ex, { opacity: 0, duration: .3 }, sEnd(si) + .3); },
  twist(si) { const t0 = sStart(si) - .2; sfx('heartbeat', t0 + .3, .45); sfx('whoosh', t0, .7);
    showT(ttl('ഒരു കൗതുകം', 'നാമക്കൽ', { bigSize: 150, gap: 136, barFill: '#FFD23F' }), t0);
    tl.to(TAGS.map(t => t.g), { opacity: 0, duration: .3 }, t0); tl.to(coinPill, { opacity: 0, duration: .3 }, t0);
    tl.to(S3, { plateShow: 0, coinsShow: 0, duration: .6, ease: 'power2.in' }, t0);
    tl.to(S3, { coconut: 1, duration: .7, ease: 'back.out(1.5)' }, t0 + .5); tl.fromTo(S3, { camA: -20, camR: 118, camH: 48, camTY: 1, camTX: 2 }, { camA: 10, camR: 104, camH: 44, camTY: 1, camTX: 2.5, duration: sEnd(si) - t0, ease: 'sine.inOut', immediateRender: false }, t0 + .3);
    const t6 = wAt(si, 'ആറ്', pS(si, 2)) - .2; const a = front(); el('rect', { x: 90, y: 1300, width: 400, height: 170, rx: 28, fill: 'url(#navyCard)', filter: 'url(#shadow)' }, a); text(a, 290, 1352, 'കർഷകന് കിട്ടുന്നത്', 30, '#8F98C8', 'middle', { 'font-family': 'Anek' }); text(a, 290, 1430, '₹6.00', 70, '#FFFFFF', 'middle', { 'font-weight': 900 });
    tl.fromTo(a, { opacity: 0, y: 30 }, { opacity: 1, y: 0, duration: .35, immediateRender: false }, t6); sfx('pop', t6 + .1, .5);
    const tc = wAt(si, 'ചോള', pS(si, 3)) - .2; tl.to(S3, { cocoOpen: 1, duration: .8, ease: 'back.out(1.4)' }, tc);
    const m = front(); pill(m, 790, 1240, 'ചോളം +50%', { size: 44, bg: '#FFD23F', fg: INK }); tl.fromTo(m, { opacity: 0 }, { opacity: 1, duration: .3, immediateRender: false }, tc + .2); sfx('thud', tc + .3, .5);
    const t61 = wAt(si, 'പത്ത്', pS(si, 4)) - .3; const b = front(); el('rect', { x: 590, y: 1300, width: 400, height: 170, rx: 28, fill: RED, filter: 'url(#shadow)' }, b); text(b, 790, 1352, 'ഒരു മുട്ടയ്ക്ക് ചെലവ്', 30, '#FFE0E0', 'middle', { 'font-family': 'Anek' }); text(b, 790, 1430, '₹6.10', 70, '#FFFFFF', 'middle', { 'font-weight': 900 });
    tl.fromTo(b, { opacity: 0, scale: 1.3, transformOrigin: '790px 1385px' }, { opacity: 1, scale: 1, duration: .3, ease: 'power3.out', immediateRender: false }, t61); sfx('thud', t61 + .2, .7); flash(t61 + .2, .2);
    [a, b, m].forEach(g => tl.to(g, { opacity: 0, duration: .3 }, sEnd(si) + .25)); },
  payoff(si) { const t0 = sStart(si) - .25; sfx('whoosh', t0, .7);
    showT(ttl('ഓരോ മുട്ടയിലും', 'കർഷകന് −10 പൈസ', { bigSize: 120, gap: 128, barFill: '#FF8A8A' }), t0);
    const lo = front(); pill(lo, 540, 1300, '₹6.00 − ₹6.10 = −10 പൈസ', { size: 42, bg: RED, fg: '#FFFFFF' }); tl.to(lo, { opacity: 1, duration: .3 }, wAt(si, 'നഷ്ട', t0) - .3); tl.to(lo, { opacity: 0, duration: .3 }, pS(si, 1) - .2);
    tl.to(S3, { cocoOpen: 0, duration: .4 }, t0); tl.to(S3, { coconut: 0, duration: .5, ease: 'power2.in' }, pS(si, 1) - .6); tl.to(S3, { plateShow: 1, coinsShow: 1, duration: .7, ease: 'back.out(1.4)' }, pS(si, 1) - .2); tl.to(coinPill, { opacity: 1, duration: .3 }, pS(si, 1));
    tl.to(S3, { camA: -6, camR: 92, camH: 38, camTY: 4, camTX: -2.5, duration: 1.2, ease: 'power2.inOut' }, pS(si, 1) - .4);
    const t8 = wAt(si, 'എട്ട്', pS(si, 1)) - .2; tl.to(S3, { glow: 1, duration: .6 }, t8); sfx('chime', t8 + .2, .6);
    const ops = front(); pill(ops, 540, 1440, 'കടക്കാരന് ≈ ₹8 · കൂലി · വാടക · കറന്റ്', { size: 34, bg: '#FFFFFF', fg: INK, pad: 24 }); tl.to(ops, { opacity: 1, duration: .3 }, t8); tl.to(ops, { opacity: 0, duration: .3 }, pS(si, 3) - .2);
    const t1 = pS(si, 3) - .2; showT(ttl('₹20 ഓംലെറ്റ്', 'കർഷകന് ഒന്നുമില്ല', { bigSize: 110, gap: 124 }), t1);
    tl.to(S3, { camA: 8, camR: 90, duration: DUR - t1, ease: 'sine.inOut' }, t1 + .1);
    const cl = front(); pill(cl, 300, 1330, 'ഓംലെറ്റ് ₹20', { size: 50, bg: C.navy, fg: '#FFFFFF' }); pill(cl, 780, 1330, 'കർഷകന് ≈ ₹0', { size: 50, bg: RED, fg: '#FFFFFF' }); tl.to(cl, { opacity: 1, duration: .3 }, t1 + .3); sfx('coin', wAt(si, 'ഒന്നു', pS(si, 4)), .6);
    const sr = front(); pill(sr, 540, 1440, 'ഒരു രൂപയുടെ കണക്ക് · EP 29', { size: 40, bg: C.navy, fg: '#FFFFFF' }); tl.to(sr, { opacity: 1, duration: .3 }, pE(si, 4) + .1); }
};

// ---------------------------------------------------------------- per-frame drawing (called from render)
const _v = (P, k) => PW.project(PW.anchor(k));
function drawTicket(t) {
  PW.update(t, S3);
  TAGS.forEach(tg => { const [ax, ay] = _v(PW, tg.key === 'gas' ? 'puttuTop' : tg.key); const px = tg.anchor === 'start' ? tg.x : tg.x;
    const ex = tg.x + (tg.x < ax ? (tg.W || 0) : 0), ey = tg.y; tg.dot.setAttribute('cx', ax.toFixed(1)); tg.dot.setAttribute('cy', ay.toFixed(1));
    const sx = tg.x < ax ? Math.min(ex, ax - 20) : tg.x; tg.ln.setAttribute('points', `${sx.toFixed(1)},${ey} ${(sx + (ax - sx) * .6).toFixed(1)},${ey} ${ax.toFixed(1)},${ay.toFixed(1)}`); });
  let left = 20; S3.events.forEach(e => { for (let k = 0; k < e.n; k++) if (t >= e.t + k * .07 + .3) left--; }); PW.left = left;
  const [cx, cy] = _v(PW, 'stack'); coinPill.setAttribute('transform', `translate(${Math.min(880, cx).toFixed(1)} ${Math.max(630, cy - 80).toFixed(1)})`);
  coinTxt.textContent = '₹' + left;
  coinBg.setAttribute('fill', S3.glow > .3 ? GREEN : C.navy);
}
function moneyAt(t) {}
function counters(t) {}
